# Part 1: talks to the user. Keeps up to MAX_JOBS tasks at once. Each task has its own id, chat messages, questions and files.
import asyncio
import functools
import itertools
import json
import re
from types import SimpleNamespace

from fastapi import Request
from fastapi.responses import StreamingResponse

import part8_files as part8
import part9_progress as part9

MAX_JOBS = 25                              # how many tasks may run at the same time (each has its own browser)
jobs: dict[str, dict] = {}                 # every task, by its id
_clients: dict[str, set] = {}              # open chat pages, per task id
_history: dict[str, list] = {}             # the chat messages of each task
_ids = itertools.count(1)
default_ai = "chat"                        # the AI picked in the chat, used for the next task


def active() -> list[dict]:
    return [j for j in jobs.values() if not j["done"]]


def is_busy() -> bool:
    """True when MAX_JOBS tasks are already running (the server then refuses a new task)."""
    return len(active()) >= MAX_JOBS


def latest_id():
    """The newest task's id (used when a page does not say which task it means)."""
    return next(reversed(jobs), None)


def get(job_id=None):
    if job_id:
        return jobs.get(job_id)
    lid = latest_id()
    return jobs.get(lid) if lid else None


def _send(q: asyncio.Queue, m: dict) -> None:
    q.put_nowait(m)


def emit(job_id: str, role: str, text: str) -> None:
    m = {"role": role, "text": text, "job": job_id}
    _history.setdefault(job_id, []).append(m)
    for q in list(_clients.get(job_id, ())):
        _send(q, m)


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
    """The chat page listens to one task (job_id), or to the newest one when no id is given."""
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
    """Starts a new task next to the others. Returns its id."""
    jid = f"j{next(_ids)}"
    job = {**info, "id": jid, "stopped": False, "pending": [], "br": None, "done": False,
           "waiter": None, "pending_ask": None, "tokens": 0}
    jobs[jid] = job
    emit(jid, "user", f"{info['task']}\n{info['url']}")
    state(job)
    asyncio.create_task(_run(job, run))
    return jid


async def _run(job: dict, run) -> None:
    hub = SimpleNamespace(
        say=lambda t: say(job, t),
        step=lambda t: step(job, t),
        ask=lambda q, questions=None: ask(job, q, questions),
    )
    try:
        await run(job, hub)
    except Exception as e:
        print(f"[part1] task {job['id']} failed: {e}", flush=True)     # technical reason: server log only
        hi = bool(re.search(r"[\u0900-\u097F]", str(job.get("task", ""))))
        say(job, "कुछ गड़बड़ हो गई और काम रुक गया। कृपया फिर से कोशिश कीजिए।" if hi
            else "Something went wrong and the task stopped. Please try again.")
    finally:
        job["done"] = True
        job["waiter"] = None
        job["pending_ask"] = None
        state(job)


def set_ai(ai: str) -> None:
    """The AI picked in the chat: used for the next task. Running tasks keep the AI they started with."""
    global default_ai
    default_ai = ai


def reply(text: str, file_ids=None, job_id=None) -> None:
    """The user answered (the question box or the chat) and/or sent files, for one task."""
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


async def ask(job: dict, q, questions=None):
    """The AI asks the user. The question box appears ONLY when the AI sent 'questions'
    (a private detail such as a login, a password, an API key). Any other question goes to the chat only."""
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
    """The user filled in the Message page for one task: keep the plan for that task."""
    job = get(job_id)
    if job is None or job["done"]:
        return False
    job["msg_plan"] = plan
    emit(job["id"], "user", plan["text"])
    return True
