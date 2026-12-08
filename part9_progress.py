"""Part 9: the work channel. Part 3 reports to it: a website that opened (with the model choice),
each browser step (running now / done), the page picture, and a request for an OTP.
It sends these to the page (page.py) through /api/work. It never goes to the AI, and not through Part 1."""
import asyncio
import itertools
import json
import time

from fastapi import Request
from fastapi.responses import StreamingResponse

_clients: set[asyncio.Queue] = set()      # one queue per open page that listens to the work channel
_recent: list[dict] = []                  # the last lines, so a page that reconnects sees them again
_RECENT_MAX = 200
_PICTURES_MAX = 10                        # only the last 10 pictures are kept
_ids = itertools.count(1)                 # every line gets its own id
_otp_waits: dict[str, asyncio.Future] = {}   # task id -> the OTP the page is waiting to send


def _push(m: dict) -> None:
    _recent.append(m)
    del _recent[:-_RECENT_MAX]
    with_pic = [x for x in _recent if x.get("picture")]
    for old in with_pic[:-_PICTURES_MAX]:
        old["picture"] = None
    for q in list(_clients):
        q.put_nowait(m)


def _line(job: dict, sid: int, text: str, done: bool, picture=None, where: str = "", kind: str = "step") -> dict:
    return {"role": "work", "kind": kind, "job": job["id"], "id": sid, "text": str(text), "done": done,
            "picture": picture, "where": str(where or ""), "ai": job.get("ai"), "ts": int(time.time() * 1000)}


def start(job: dict, text: str) -> int:
    """A browser step is starting: the panel shows it as 'running now'. Returns the step's id."""
    sid = next(_ids)
    if not job.get("watch"):
        _push(_line(job, sid, text, False))
    return sid


def done(job: dict, sid: int, text: str, picture=None, where: str = "") -> None:
    """The browser step is finished: the panel shows it with ✓, its picture and the page it is on."""
    if not job.get("watch"):
        _push(_line(job, sid, text, True, picture=picture, where=where))


def fail(job: dict, sid: int, text: str) -> None:
    """The browser step did not work: the panel shows it as finished, with the failure text."""
    if not job.get("watch"):
        _push(_line(job, sid, text, True))


def site(job: dict, url: str, title: str = "") -> None:
    """A website opened: the panel shows it, with the model buttons for this task."""
    _push(_line(job, next(_ids), "वेबसाइट खुला: " + (title or url)[:80], True, where=url, kind="site"))


def note(job: dict, text: str) -> None:
    """A plain line for the panel (for example: OTP sent)."""
    _push(_line(job, next(_ids), text, True, kind="note"))


def need_otp(job: dict, text: str) -> asyncio.Future:
    """The website asks for an OTP: the panel shows a box. Returns a future that gets the typed OTP."""
    fut = asyncio.get_running_loop().create_future()
    _otp_waits[job["id"]] = fut
    _push(_line(job, next(_ids), text, False, kind="otp"))
    return fut


def give_otp(job_id: str, code: str) -> bool:
    """The user typed the OTP in the panel: hand it to Part 3, which types it into the website."""
    fut = _otp_waits.pop(job_id, None)
    if fut is None or fut.done():
        return False
    fut.set_result(str(code).strip())
    return True


def clear() -> None:
    _recent.clear()


def attach(request: Request) -> StreamingResponse:
    """The page opens /api/work to get the lines (only from Part 9, never from the AI)."""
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
