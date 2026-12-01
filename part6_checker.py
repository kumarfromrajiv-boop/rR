"""Part 6: the choices, the message plan, and the reply-as-steps choice for the Chat page."""
import re


async def check(browser, busy):
    # No browser check here. Chromium is checked and installed by part 4 when a task starts.
    if browser != "playwright":
        return {"exists": False, "status": None, "detail": "Unknown browser."}
    return {"exists": True, "status": "Busy" if busy else "Live", "detail": ""}


def selection(browser: str, step_by_step: bool) -> dict:
    """What the user chose: which browser, and whether Step by step is on. Part 2 and Part 3 get this."""
    return {"browser": browser, "step_by_step": bool(step_by_step),
            "text": f"Browser: {browser}. Step by step: {'ON' if step_by_step else 'OFF'}."}


def message_plan(send_text, notify_text) -> dict:
    """The user's Message page: which messages to send (one per line) and what kind of message to be told about."""
    send = [re.sub(r"^\s*(?:\d+[.)]|[-*•])\s*", "", ln).strip() for ln in str(send_text or "").splitlines()]
    send = [x for x in send if x][:50]
    notify = str(notify_text or "").strip()[:300]
    text = "\n".join(send) + (("\n" if send else "") + "🔔 " + notify if notify else "")
    return {"has_plan": bool(send or notify), "send": send, "notify": notify, "text": text}


def reply_as_steps(text: str, step_by_step: bool) -> dict:
    """A reply typed in the Chat page. If the 'Step by step' option next to it is ticked, each line
    becomes its own step, in the same order. Otherwise the reply is sent as one plain message."""
    text = str(text or "").strip()
    if not step_by_step:
        return {"as_steps": False, "steps": [], "text": text}
    steps = [re.sub(r"^\s*(?:\d+[.)]|[-*•])\s*", "", ln).strip() for ln in text.splitlines()]
    steps = [s for s in steps if s][:50]
    return {"as_steps": bool(steps), "steps": steps, "text": text}
