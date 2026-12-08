"""Part 9: the work channel. It carries what Part 3 reports (the step, its picture, the page) straight to the page
(page.py) through /api/work. Each step is sent twice: when it starts (running now) and when it is done or fails.
It never goes to the AI, and it does not go through Part 1."""
import asyncio
import itertools
import json
import time

from fastapi import Request
from fastapi.responses import StreamingResponse

_clients: set[asyncio.Queue] = set()      # one queue per open page that listens to the work channel
_recent: list[dict] = []                  # the last lines, so a page that reconnects sees them again
_RECENT_MAX = 200
_PICTURES_MAX = 10                        # only the last 10 pictures are kept, so memory does not fill up
_ids = itertools.count(1)                 # every browser step gets its own id


def _push(m: dict) -> None:
    _recent.append(m)
    del _recent[:-_RECENT_MAX]
    # keep only the last few pictures; older steps stay as text
    with_pic = [x for x in _recent if x.get("picture")]
    for old in with_pic[:-_PICTURES_MAX]:
        old["picture"] = None
    for q in list(_clients):
        q.put_nowait(m)


def start(job: dict, text: str) -> int:
    """A browser step is starting: the panel shows it as 'running now'. Returns the step's id."""
    sid = next(_ids)
    if not job.get("watch"):
        _push({"role": "work", "id": sid, "text": str(text), "done": False, "picture": None, "where": "",
               "ts": int(time.time() * 1000)})
    return sid


def done(job: dict, sid: int, text: str, picture=None, where: str = "") -> None:
    """The browser step is finished: the panel shows it with ✓, its picture (if any) and the page it is on."""
    if not job.get("watch"):
        _push({"role": "work", "id": sid, "text": str(text), "done": True, "picture": picture,
               "where": str(where or ""), "ts": int(time.time() * 1000)})


def fail(job: dict, sid: int, text: str) -> None:
    """The browser step did not work: the panel shows it as finished, with the failure text."""
    if not job.get("watch"):
        _push({"role": "work", "id": sid, "text": str(text), "done": True, "picture": None, "where": "",
               "ts": int(time.time() * 1000)})


def clear() -> None:
    """A new task starts: the work lines of the old task are removed from the channel."""
    _recent.clear()


def attach(request: Request) -> StreamingResponse:
    """The page opens /api/work to get the work lines (only from Part 9, never from the AI)."""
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
