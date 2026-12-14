"""Part 6: the choices, the message plan, the reply-as-steps choice for the Chat page,
and the credit ledger.

Other parts report what they used:
- Part 4 (the browser) reports the data it moved, in MB: add_data_mb(job, mb).
- Part 2 (the AI) reports the tokens each AI call used: add_ai_tokens(job, tokens).

Part 6 turns that into credits and takes them from the user's balance.
The rates and the starting credits below are the first numbers only; they can be changed here, in one place.
Balances are kept in a small JSON file in DATA_DIR (on Render: the Persistent Disk)."""
import json
import math
import os
import re
import threading

# ---- the rates (change them here only) ----
# Rupees for AI tokens, and credits for browser data. Credits are paid for, not free.
MB_PER_CREDIT = 10                 # 10 MB of browser data = 1 credit
TOKENS_PER_CREDIT = 10000          # 10,000 AI tokens = 1 credit
STARTING_CREDITS = 25              # every new user gets this many free credits
# The AI's price, in rupees, for every 10 lakh (1,000,000) tokens, separately for input and output.
# Change a number here to change that model's cost.
MODEL_PRICE_RS = {
    "claude-haiku-5.5": {"input": 100, "output": 1000},   # 10 lakh input = ₹100, 10 lakh output = ₹1000
}
DEFAULT_PRICE_RS = {"input": 100, "output": 1000}          # for any model not listed above
TOKENS_PER_PRICE_UNIT = 1_000_000
RUPEE_PER_CREDIT = 0.25                                    # 1 credit = 25 paise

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


def is_account(uid) -> bool:
    """A real account is made by Part 11 (Google or email), so its id starts with 'acc_'.
    A user who skips the account has no account id, so no free credits and no buying."""
    return str(uid or "").startswith("acc_")


def balance(uid: str) -> float:
    """How many credits this user has left. An account gets STARTING_CREDITS (free) at first.
    A user without an account has 0 credits: he must make an account to use or buy credits."""
    if not is_account(uid):
        return 0.0
    with _lock:
        data = _load()
        acc = data.get(uid)
        if acc is None:
            return float(STARTING_CREDITS)
        return round(float(acc.get("balance", STARTING_CREDITS)), 2)


def display_balance(uid: str) -> int:
    """The balance to SHOW the user: a whole number of credits, rounded DOWN (10, 15, 20, 25).
    Never shows more than the user really has. The exact balance (with decimals) is still kept for the checks."""
    return int(math.floor(balance(uid)))


def has_credit(uid: str) -> bool:
    """True if this user can still use the AI and the browser (checked before a task starts)."""
    return balance(uid) > 0


def _take(uid: str, credits: float) -> float:
    """Takes these credits from the user. Returns what is left. The balance never goes below zero.
    Only an account has a balance, so nothing is taken from a user without an account."""
    if not is_account(uid):
        return 0.0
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
    """Adds these credits to what this task owes. They are taken from the user in settle(), once,
    when the task ends. Browser data (MB) and AI tokens are added together here."""
    if credits <= 0 or job is None:
        return
    job.setdefault("used", {"mb": 0.0, "tokens": 0, "credits": 0.0})
    job["used"]["credits"] = round(job["used"]["credits"] + credits, 4)
    job["used"]["owed"] = round(job["used"].get("owed", 0.0) + credits, 4)


def settle(job: dict) -> dict:
    """Called when the task ends (finished, stopped or failed). Takes the whole cost of this task
    from the user's balance in one step: browser data (MB) + AI tokens together.
    Returns what was taken and what is left."""
    if job is None:
        return {"taken": 0.0, "left": 0.0}
    owed = float(job.get("used", {}).get("owed", 0.0))
    uid = str(job.get("uid") or "anon")
    if owed > 0:
        left = _take(uid, owed)
        job["used"]["charged"] = round(job["used"].get("charged", 0.0) + owed, 4)
        job["used"]["owed"] = 0.0
    else:
        left = balance(uid)
    return {"taken": round(owed, 2), "left": left}


def add_data_mb(job: dict, mb: float) -> None:
    """Part 4 (the browser) reports the data it moved for this task, in MB."""
    mb = float(mb or 0)
    if mb <= 0 or job is None:
        return
    job.setdefault("used", {"mb": 0.0, "tokens": 0, "credits": 0.0})
    job["used"]["mb"] = round(job["used"]["mb"] + mb, 4)
    _charge(job, mb / MB_PER_CREDIT)


def add_ai_tokens(job: dict, tokens: int, model: str = "") -> None:
    """Part 2 (the AI) reports the tokens one AI call used, and which model used them.
    The cost depends on the model (MODEL_TOKENS_PER_CREDIT)."""
    tokens = int(tokens or 0)
    if tokens <= 0 or job is None:
        return
    model = str(model or "")
    job.setdefault("used", {"mb": 0.0, "tokens": 0, "credits": 0.0})
    job["used"]["tokens"] = job["used"]["tokens"] + tokens
    by = job["used"].setdefault("by_model", {})
    by[model] = by.get(model, 0) + tokens
    price = MODEL_PRICE_RS.get(model, DEFAULT_PRICE_RS)
    _charge(job, ((tokens / TOKENS_PER_PRICE_UNIT) * price["input"]) / RUPEE_PER_CREDIT)


def add_ai_usage(job: dict, model: str, input_tokens: int, output_tokens: int) -> None:
    """Part 2 (the AI) reports one AI call: which model, the input tokens and the output tokens."""
    if job is None:
        return
    model = str(model or "")
    inp = max(0, int(input_tokens or 0))
    out = max(0, int(output_tokens or 0))
    if inp + out <= 0:
        return
    price = MODEL_PRICE_RS.get(model, DEFAULT_PRICE_RS)
    rupees = (inp / TOKENS_PER_PRICE_UNIT) * price["input"] + (out / TOKENS_PER_PRICE_UNIT) * price["output"]
    job.setdefault("used", {"mb": 0.0, "tokens": 0, "credits": 0.0})
    job["used"]["tokens"] = job["used"]["tokens"] + inp + out
    by = job["used"].setdefault("by_model", {})
    by[model] = by.get(model, 0) + inp + out
    _charge(job, rupees / RUPEE_PER_CREDIT)


def job_usage(job: dict) -> dict:
    """What this task used so far: MB, tokens, credits (for the screen later)."""
    u = (job or {}).get("used") or {"mb": 0.0, "tokens": 0, "credits": 0.0}
    return {"mb": round(u.get("mb", 0.0), 2), "tokens": int(u.get("tokens", 0)),
            "credits": round(u.get("credits", 0.0), 2), "owed": round(u.get("owed", 0.0), 2),
            "charged": round(u.get("charged", 0.0), 2), "by_model": dict(u.get("by_model", {}))}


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


def delete_user(uid) -> None:
    """Removes this account's credit record (used when the account is deleted)."""
    with _lock:
        data = _load()
        data.pop(str(uid), None)
        _save(data)
