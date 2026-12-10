# Part 1: talks to the user. Keeps up to MAX_JOBS tasks at once. Each task has its own id, its browser number (slot),
# chat messages, questions and files. Every chat line is saved to Part 5 with the user's id.
import asyncio
import itertools
import json
import re
import time
from types import SimpleNamespace

from fastapi import Request
from fastapi.responses import StreamingResponse

import part5_memory as memory
import part8_files as part8
import part9_progress as part9
import part10_notify as notify

MAX_JOBS = 5                               # how many tasks (browsers) run at the same time
jobs: dict[str, dict] = {}
_clients: dict[str, set] = {}
_history: dict[str, list] = {}
_ids = itertools.count(1)
_used_slots: set[int] = set()              # browser numbers (1 to MAX_JOBS) in use now
default_ai = "chat"


def active() -> list[dict]:
    return [j for j in jobs.values() if not j["done"]]


def is_busy() -> bool:
    return len(active()) >= MAX_JOBS


def latest_id():
    return next(reversed(jobs), None)


def get(job_id=None):
    if job_id:
        return jobs.get(job_id)
    lid = latest_id()
    return jobs.get(lid) if lid else None


def started_text(job: dict) -> str:
    return time.strftime("%I:%M %p", time.localtime(job["asked_at"] / 1000))


def _take_slot() -> int:
    """The lowest free browser number (1 to MAX_JOBS)."""
    for i in range(1, MAX_JOBS + 1):
        if i not in _used_slots:
            _used_slots.add(i)
            return i
    return 0


def _send(q: asyncio.Queue, m: dict) -> None:
    q.put_nowait(m)


def emit(job_id: str, role: str, text: str) -> None:
    m = {"role": role, "text": text, "job": job_id}
    _history.setdefault(job_id, []).append(m)
    for q in list(_clients.get(job_id, ())):
        _send(q, m)
    job = jobs.get(job_id)
    if job and role in ("user", "ai", "step", "done"):
        memory.save_message(job.get("uid"), job_id, role, text, job.get("slot"))


def _state_msg(job) -> dict:
    if job is None:
        return {"role": "state", "job": None, "running": False, "waiting": False, "ask": None}
    return {"role": "state", "job": job["id"], "running": not job["done"],
            "waiting": job["waiter"] is not None, "ask": job["pending_ask"]}


def state(job: dict) -> None:
    m = _state_msg(job)
    for q in list(_clients.get(job["id"], ())):
        _send(q, m)


def attach(request: Request, job_id=None) -> StreamingResponse:
    job = get(job_id)
    jid = job["id"] if job else None
    q: asyncio.Queue = asyncio.Queue()
    for m in (_history.get(jid, []) if jid else []):
        _send(q, m)
    _send(q, _state_msg(job))
    if jid:
        _clients.setdefault(jid, set()).add(q)

    async def gen():
        try:
            while not await request.is_disconnected():
                try:
                    m = await asyncio.wait_for(q.get(), 15)
                    yield f"data: {json.dumps(m)}\n\n"
                except asyncio.TimeoutError:
                    yield ": ping\n\n"
        finally:
            if jid:
                _clients.get(jid, set()).discard(q)

    return StreamingResponse(gen(), media_type="text/event-stream",
                             headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})


def start(info: dict, run) -> str:
    """Starts a task: its user (uid), its browser number (slot), its name and the time it was asked."""
    jid = f"j{next(_ids)}"
    slot = _take_slot()
    job = {**info, "id": jid, "slot": slot, "uid": str(info.get("uid") or "anon"),
           "stopped": False, "pending": [], "br": None, "done": False,
           "waiter": None, "pending_ask": None, "tokens": 0,
           "name": (info.get("task") or "")[:80], "asked_at": int(time.time() * 1000)}
    jobs[jid] = job
    emit(jid, "user", f"{info['task']}\n{info['url']}")
    state(job)
    asyncio.create_task(_run(job, run))
    return jid


async def _run(job: dict, run) -> None:
    hub = SimpleNamespace(
        say=lambda t: say(job, t),
        step=lambda t: step(job, t),
        finish=lambda t: finish(job, t),
        ask=lambda q, questions=None: ask(job, q, questions),
    )
    try:
        await run(job, hub)
    except Exception as e:
        print(f"[part1] task {job['id']} failed: {e}", flush=True)
        hi = bool(re.search(r"[\u0900-\u097F]", str(job.get("task", ""))))
        finish(job, "कुछ गड़बड़ हो गई और काम रुक गया। कृपया फिर से कोशिश कीजिए।" if hi
               else "Something went wrong and the task stopped. Please try again.")
    finally:
        job["done"] = True
        job["waiter"] = None
        job["pending_ask"] = None
        _used_slots.discard(job.get("slot"))      # the browser number is free again
        state(job)


def set_ai(ai: str) -> None:
    global default_ai
    default_ai = ai


def set_job_ai(job_id, ai: str) -> bool:
    job = jobs.get(str(job_id or ""))
    if job is None or job["done"]:
        return False
    job["ai"] = ai
    emit(job["id"], "step", "AI बदल दिया गया: " + ("Claude (Haiku 5.5)" if ai == "claude" else "AI चैट (GPT 5.6 Sol)"))
    return True


def reply(text: str, file_ids=None, job_id=None) -> None:
    job = get(job_id)
    text = str(text or "").strip()
    files = part8.take(file_ids)
    if not text and not files:
        return
    if job is None:
        return
    shown = text + ("\n📎 " + ", ".join(f["name"] for f in files) if files else "")
    emit(job["id"], "user", shown)
    if job["done"]:
        say(job, "यह काम खत्म हो चुका है। नया काम शुरू करने के लिए नीचे लिखिए।")
        return
    if job["waiter"] is not None and not job["waiter"].done():
        job["answer_files"] = files
        w, job["waiter"] = job["waiter"], None
        w.set_result(text or "(file)")
        state(job)
    else:
        job["pending"].append({"text": text or "(file)", "files": files})
        step(job, "आपका संदेश नोट कर लिया है, अगले कदम में उसका ध्यान रखा जाएगा।")


def say(job: dict, t) -> None:
    emit(job["id"], "ai", str(t))


def step(job: dict, t) -> None:
    emit(job["id"], "step", str(t))


def finish(job: dict, t) -> None:
    """The task is done (or a 'tell me when' condition happened). The page shows it, and the user's phone gets a notification."""
    emit(job["id"], "done", str(t))
    notify.send(job.get("uid"), "AI Browser", str(t))


async def ask(job: dict, q, questions=None):
    """Asks the user in the chat. The question box appears ONLY when 'questions' are sent."""
    say(job, q)
    qs = []
    for x in (questions or [])[:5]:
        if isinstance(x, dict) and str(x.get("q", "")).strip():
            opts = [str(o).strip() for o in (x.get("options") or []) if str(o).strip()][:6]
            qs.append({"q": str(x["q"]).strip(), "options": opts})
    job["pending_ask"] = {"message": str(q), "questions": qs} if qs else None
    job["waiter"] = asyncio.get_running_loop().create_future()
    state(job)
    try:
        return await job["waiter"]
    finally:
        job["pending_ask"] = None


def set_plan(job_id, plan: dict) -> bool:
    job = get(job_id)
    if job is None or job["done"]:
        return False
    job["msg_plan"] = plan
    emit(job["id"], "user", plan["text"])
    return True

