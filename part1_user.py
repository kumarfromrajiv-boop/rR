# Part 1: talks to the user. Takes the task, shows steps, asks the user's questions, takes the files the user sends.
import asyncio
import json
import re
from types import SimpleNamespace

from fastapi import Request
from fastapi.responses import StreamingResponse

import part7_status as status
import part8_files as part8

clients: set[asyncio.Queue] = set()
history: list[dict] = []
job = None
waiter: asyncio.Future | None = None
default_ai = "chat"                       # the AI picked in the chat, used for the next task


def _send(q: asyncio.Queue, m: dict) -> None:
    q.put_nowait(m)


def emit_status() -> None:
    """Sends the current task status (part 7) to every open page. Not kept in history."""
    m = {"role": "status", **status.snapshot()}
    for c in list(clients):
        _send(c, m)


def emit(role: str, text: str) -> None:
    m = {"role": role, "text": text}
    history.append(m)
    if role in ("ai", "step"):
        status.add(role, text)
    for c in list(clients):
        _send(c, m)
    emit_status()


def state() -> None:
    m = {"role": "state", "running": job is not None, "waiting": waiter is not None}
    for c in list(clients):
        _send(c, m)
    emit_status()


def is_busy() -> bool:
    return job is not None


def attach(request: Request) -> StreamingResponse:
    q: asyncio.Queue = asyncio.Queue()
    for m in history:
        _send(q, m)
    _send(q, {"role": "state", "running": job is not None, "waiting": waiter is not None})
    _send(q, {"role": "status", **status.snapshot()})
    clients.add(q)

    async def gen():
        try:
            while not await request.is_disconnected():
                try:
                    m = await asyncio.wait_for(q.get(), 15)
                    yield f"data: {json.dumps(m)}\n\n"
                except asyncio.TimeoutError:
                    yield ": ping\n\n"
        finally:
            clients.discard(q)

    return StreamingResponse(gen(), media_type="text/event-stream",
                             headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})


def start(info: dict, run) -> None:
    global job
    history.clear()
    job = {**info, "stopped": False, "pending": [], "br": None}
    status.start(info["task"], info["url"])
    emit("user", f"{info['task']}\n{info['url']}")
    state()
    asyncio.create_task(_run(job, run))


async def _run(j: dict, run) -> None:
    global job, waiter
    try:
        await run(j, SimpleNamespace(say=say, step=step, ask=ask))
    except Exception as e:
        print(f"[part1] task failed: {e}", flush=True)           # technical reason: server log only
        hi = bool(re.search(r"[\u0900-\u097F]", str(j.get("task", ""))))
        emit("ai", "कुछ गड़बड़ हो गई और काम रुक गया। कृपया फिर से कोशिश कीजिए।" if hi
             else "Something went wrong and the task stopped. Please try again.")
    finally:
        job = None
        waiter = None
        status.finish()
        state()


def set_ai(ai: str) -> None:
    """The user picked another AI in the chat: the next task uses it, and a running task switches now."""
    global default_ai
    default_ai = ai
    if job is not None:
        job["ai"] = ai
        emit("step", "AI बदल दिया गया: " + ("Claude" if ai == "claude" else "AI चैट (GPT 5.6 Sol)"))


def reply(text: str, file_ids=None) -> None:
    """The user typed a reply and/or sent files: an answer to an AI question, or a message during the task."""
    global waiter
    text = str(text or "").strip()
    files = part8.take(file_ids)
    if not text and not files:
        return
    shown = text + ("\n📎 " + ", ".join(f["name"] for f in files) if files else "")
    emit("user", shown)
    if job is None:
        emit("ai", "अभी कोई काम नहीं चल रहा। नया काम शुरू करने के लिए नीचे लिखिए।")
        return
    if waiter is not None and not waiter.done():
        job["answer_files"] = files
        w, waiter = waiter, None
        w.set_result(text or "(file)")
        state()
    else:
        job["pending"].append({"text": text or "(file)", "files": files})
        emit("step", "आपका संदेश नोट कर लिया है, अगले कदम में उसका ध्यान रखा जाएगा।")


def say(t) -> None:
    emit("ai", str(t))


def step(t) -> None:
    emit("step", str(t))


async def ask(q):
    """The AI wants to ask the user something; the user's answer comes back (files go to job['answer_files'])."""
    global waiter
    emit("ai", str(q))
    waiter = asyncio.get_running_loop().create_future()
    state()
    return await waiter


def set_plan(plan: dict) -> bool:
    """The user filled in the Message page: keep the plan for the running task (Part 2 picks it up)."""
    if job is None:
        return False
    job["msg_plan"] = plan
    emit("user", plan["text"])
    return True
