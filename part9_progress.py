"""Part 9: the work channel. It carries what Part 3 and Part 4 report, straight to the page (page.py) through /api/work:
- a website that is open (its full domain) and the model that task uses (site),
- when that website's task is complete (complete), only after the task is finished,
- each browser step (running now / done), and pictures,
- an OTP request (otp),
- the stop request: it marks the task as stopped and tells Part 4 to close the browser at once.
Each line also carries the task's name and the time it was asked, so the panel can show them with the first website.
It also keeps, per task, the list of websites it opened, so Part 2 can tell the AI how many are running and finished.
It never goes to the AI directly, and not through Part 1 (except that a waiting question is released)."""
import asyncio
import itertools
import json
import time

from fastapi import Request
from fastapi.responses import StreamingResponse

_clients: set[asyncio.Queue] = set()
_recent: list[dict] = []
_RECENT_MAX = 200
_PICTURES_MAX = 10
_ids = itertools.count(1)
_otp_waits: dict[str, asyncio.Future] = {}
_finished: set[str] = set()
_sites: dict[str, dict[str, dict]] = {}    # task id -> { website host -> {"ai": model, "done": bool} }


def _push(m: dict) -> None:
    _recent.append(m)
    del _recent[:-_RECENT_MAX]
    with_pic = [x for x in _recent if x.get("picture")]
    for old in with_pic[:-_PICTURES_MAX]:
        old["picture"] = None
    for q in list(_clients):
        q.put_nowait(m)


def _line(job: dict, sid: int, text: str, done: bool, picture=None, where: str = "", kind: str = "step", ai=None) -> dict:
    return {"role": "work", "kind": kind, "job": job["id"], "id": sid, "text": str(text), "done": done,
            "picture": picture, "where": str(where or ""), "ai": ai or job.get("ai"), "ts": int(time.time() * 1000),
            "name": job.get("name", ""), "asked_at": job.get("asked_at", 0)}


def websites_of(job_id: str) -> dict[str, dict]:
    """The websites this task opened: { host: {"ai": model, "done": bool} }. Used by Part 2 to tell the AI."""
    return dict(_sites.get(job_id, {}))


def start(job: dict, text: str) -> int:
    sid = next(_ids)
    if not job.get("watch"):
        _push(_line(job, sid, text, False))
    return sid


def done(job: dict, sid: int, text: str, picture=None, where: str = "") -> None:
    if not job.get("watch"):
        _push(_line(job, sid, text, True, picture=picture, where=where))


def fail(job: dict, sid: int, text: str) -> None:
    if not job.get("watch"):
        _push(_line(job, sid, text, True))


def site(job: dict, host: str, title: str = "", ai=None) -> None:
    """A website is open for this task: the panel shows it, and the AI is told about it."""
    if job.get("watch"):
        return
    _sites.setdefault(job["id"], {}).setdefault(host, {"ai": ai or job.get("ai"), "done": False})
    _push(_line(job, next(_ids), host, False, where=host, kind="site", ai=ai))


def complete(job: dict, host: str) -> None:
    """The task that opened this website is finished: the panel marks it complete, and the AI is told."""
    if job.get("watch") or job["id"] in _finished:
        return
    _finished.add(job["id"])
    for info in _sites.get(job["id"], {}).values():
        info["done"] = True
    _push(_line(job, next(_ids), host, True, where=host, kind="complete"))


def note(job: dict, text: str) -> None:
    _push(_line(job, next(_ids), text, True, kind="note"))


def need_otp(job: dict, text: str) -> asyncio.Future:
    fut = asyncio.get_running_loop().create_future()
    _otp_waits[job["id"]] = fut
    _push(_line(job, next(_ids), text, False, kind="otp"))
    return fut


def give_otp(job_id: str, code: str) -> bool:
    fut = _otp_waits.pop(job_id, None)
    if fut is None or fut.done():
        return False
    fut.set_result(str(code).strip())
    return True


def stop(job: dict) -> None:
    """The user pressed stop: the task is marked stopped, a waiting question or OTP is released,
    and Part 4 closes the browser at once. The AI is not called again."""
    if job.get("stopped"):
        return
    job["stopped"] = True
    w = job.get("waiter")
    if w is not None and not w.done():
        w.set_result(None)
    fut = _otp_waits.pop(job["id"], None)
    if fut is not None and not fut.done():
        fut.set_result("")
    _push(_line(job, next(_ids), "काम रोक दिया गया।", True, kind="note"))
    br = job.get("br")
    if br is not None:
        asyncio.get_running_loop().create_task(br.stop())


def clear() -> None:
    _recent.clear()
    _finished.clear()
    _sites.clear()


def attach(request: Request) -> StreamingResponse:
    q: asyncio.Queue = asyncio.Queue()
    for m in _recent:
        q.put_nowait(m)
    _clients.add(q)

    async def gen():
        try:
            while not await request.is_disconnected():
                try:
                    m = await asyncio.wait_for(q.get(), 15)
                    yield f"data: {json.dumps(m)}\n\n"
                except asyncio.TimeoutError:
                    yield ": ping\n\n"
        finally:
            _clients.discard(q)

    return StreamingResponse(gen(), media_type="text/event-stream",
                             headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"})
