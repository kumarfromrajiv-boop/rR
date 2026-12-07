"""Part 9: the work channel. It carries only what the browser did (Part 3) straight to the page (page.py),
through a small queue that the page reads. It never goes to the AI, and it does not go through Part 1."""
import asyncio
import json
import time

from fastapi import Request
from fastapi.responses import StreamingResponse

_clients: set[asyncio.Queue] = set()      # one queue per open page that listens to the work channel
_recent: list[dict] = []                  # the last lines, so a page that reconnects sees them again
_RECENT_MAX = 200
_watch_flag = False                       # set when the current task is a "tell me when" task: no work lines


def set_watch(on: bool) -> None:
    """Part 2 tells Part 9 whether the running task is a 'tell me when' task (then no work lines are shown)."""
    global _watch_flag
    _watch_flag = bool(on)


def work(job: dict, text: str) -> None:
    """Part 3 -> Part 9: one line about what the browser did. Goes straight to every open page."""
    if job.get("watch") or _watch_flag:
        return
    m = {"role": "work", "text": str(text), "ts": int(time.time() * 1000)}
    _recent.append(m)
    del _recent[:-_RECENT_MAX]
    for q in list(_clients):
        q.put_nowait(m)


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
