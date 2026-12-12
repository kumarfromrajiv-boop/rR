"""Part 6: the choices, the message plan, the reply-as-steps choice for the Chat page,
and the credit ledger.

Other parts report what they used:
- Part 4 (the browser) reports the data it moved, in MB: add_data_mb(job, mb).
- Part 2 (the AI) reports the tokens each AI call used: add_ai_tokens(job, tokens).

Part 6 turns that into credits and takes them from the user's balance.
The rates and the starting credits below are the first numbers only; they can be changed here, in one place.
Balances are kept in a small JSON file in DATA_DIR (on Render: the Persistent Disk)."""
import json
import os
import re
import threading

# ---- the rates (change them here only) ----
MB_PER_CREDIT = 25                 # 25 MB of browser data = 1 credit
TOKENS_PER_CREDIT = 10000          # 10,000 AI tokens = 1 credit
STARTING_CREDITS = 100             # every new user starts with this many credits

DATA_DIR = os.getenv("DATA_DIR") or "data"
LEDGER_PATH = os.path.join(DATA_DIR, "credits.json")
_lock = threading.Lock()


# ---- the ledger (per user balance) ----
def _load() -> dict:
    try:
        with open(LEDGER_PATH, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def _save(data: dict) -> None:
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(LEDGER_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f)


def balance(uid: str) -> float:
    """How many credits this user has left. A new user gets STARTING_CREDITS."""
    with _lock:
        data = _load()
        acc = data.get(uid)
        if acc is None:
            return float(STARTING_CREDITS)
        return round(float(acc.get("balance", STARTING_CREDITS)), 2)


def _take(uid: str, credits: float) -> float:
    """Takes these credits from the user. Returns what is left. The balance never goes below zero."""
    with _lock:
        data = _load()
        acc = data.get(uid) or {"balance": float(STARTING_CREDITS), "used": 0.0}
        left = max(0.0, float(acc.get("balance", STARTING_CREDITS)) - credits)
        acc["balance"] = round(left, 4)
        acc["used"] = round(float(acc.get("used", 0.0)) + credits, 4)
        data[uid] = acc
        _save(data)
        return round(left, 2)


# ---- the counting, called by the other parts ----
def _charge(job: dict, credits: float) -> None:
    """Records credits for this task (job) and takes them from the user's balance."""
    if credits <= 0 or job is None:
        return
    uid = str(job.get("uid") or "anon")
    job.setdefault("used", {"mb": 0.0, "tokens": 0, "credits": 0.0})
    job["used"]["credits"] = round(job["used"]["credits"] + credits, 4)
    _take(uid, credits)


def add_data_mb(job: dict, mb: float) -> None:
    """Part 4 (the browser) reports the data it moved for this task, in MB."""
    mb = float(mb or 0)
    if mb <= 0 or job is None:
        return
    job.setdefault("used", {"mb": 0.0, "tokens": 0, "credits": 0.0})
    job["used"]["mb"] = round(job["used"]["mb"] + mb, 4)
    _charge(job, mb / MB_PER_CREDIT)


def add_ai_tokens(job: dict, tokens: int) -> None:
    """Part 2 (the AI) reports the tokens one AI call used for this task."""
    tokens = int(tokens or 0)
    if tokens <= 0 or job is None:
        return
    job.setdefault("used", {"mb": 0.0, "tokens": 0, "credits": 0.0})
    job["used"]["tokens"] = job["used"]["tokens"] + tokens
    _charge(job, tokens / TOKENS_PER_CREDIT)


def job_usage(job: dict) -> dict:
    """What this task used so far: MB, tokens, credits (for the screen later)."""
    u = (job or {}).get("used") or {"mb": 0.0, "tokens": 0, "credits": 0.0}
    return {"mb": round(u.get("mb", 0.0), 2), "tokens": int(u.get("tokens", 0)),
            "credits": round(u.get("credits", 0.0), 2)}


# ---- the old parts of Part 6 (unchanged) ----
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
