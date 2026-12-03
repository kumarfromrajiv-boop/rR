"""Part 7: keeps the status of the current task: what the user asked, and what the server is doing now."""
import time

STATE = {"task": "", "url": "", "running": False, "now": "", "steps": [], "started": 0.0}
MAX_STEPS = 60


def start(task: str, url: str) -> None:
    """A new task begins: the status of the old task is cleared."""
    STATE.update(task=task, url=url, running=True, now="", steps=[], started=time.time())


def add(role: str, text: str) -> None:
    """Called for each message part 1 shows: 'step' is what is happening now, 'ai' is a sentence for the user."""
    if role == "step":
        STATE["now"] = text
    STATE["steps"].append(text)
    del STATE["steps"][:-MAX_STEPS]


def finish() -> None:
    """The task has ended (done, stopped, or failed)."""
    STATE.update(running=False, now="")


def snapshot() -> dict:
    """What the page shows: the task, the current action, and the list of steps so far."""
    return {"task": STATE["task"], "url": STATE["url"], "running": STATE["running"],
            "now": STATE["now"], "steps": list(STATE["steps"])}
