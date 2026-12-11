"""Part 12: email OTP. A 6-digit code is sent to a new email address.
The code is valid for 10 minutes, can be used once, and only 5 wrong tries are allowed.
Mail goes through an SMTP server set in Render's environment:
EMAIL_HOST (for example smtp.gmail.com), EMAIL_PORT (587), EMAIL_USER, EMAIL_PASSWORD (App password), EMAIL_FROM.
Passwords are never handled here: they stay in Firebase Authentication.
Only a hash of each code is kept, in memory, for a few minutes."""
import hashlib
import hmac
import os
import random
import smtplib
import ssl
import threading
import time
from email.message import EmailMessage

CODE_TTL = 10 * 60          # seconds a code is valid
RESEND_WAIT = 60            # seconds before a new code can be asked for the same email
MAX_TRIES = 5               # wrong tries allowed for one code
_codes: dict[str, dict] = {}
_lock = threading.Lock()
_verified: dict[str, float] = {}     # emails whose OTP was right (kept 15 minutes)


def _clean(email) -> str:
    return str(email or "").strip().lower()


def _valid(email: str) -> bool:
    return len(email) <= 254 and "@" in email and "." in email.split("@")[-1]


def _hash(email: str, code: str) -> str:
    key = (os.getenv("EMAIL_SECRET") or "ai-browser").encode()
    return hmac.new(key, f"{email}:{code}".encode(), hashlib.sha256).hexdigest()


def _send_mail(to: str, code: str) -> None:
    host = os.getenv("EMAIL_HOST") or ""
    if not host:
        raise RuntimeError("EMAIL_HOST is not set in the server settings")
    user = os.getenv("EMAIL_USER") or ""
    msg = EmailMessage()
    msg["Subject"] = "AI Browser: आपका OTP"
    msg["From"] = os.getenv("EMAIL_FROM") or user
    msg["To"] = to
    msg.set_content(f"आपका OTP है: {code}\nयह 10 मिनट तक चलेगा। अगर यह आपने नहीं माँगा, तो इसे अनदेखा करें।")
    port = int(os.getenv("EMAIL_PORT") or 587)
    with smtplib.SMTP(host, port, timeout=30) as s:
        s.starttls(context=ssl.create_default_context())
        if user:
            s.login(user, os.getenv("EMAIL_PASSWORD") or "")
        s.send_message(msg)


def send_code(email) -> dict:
    """Makes a new code for this email and mails it. Returns {"ok": True} or {"ok": False, "error": text}."""
    email = _clean(email)
    if not _valid(email):
        return {"ok": False, "error": "सही ईमेल लिखें (जैसे name@gmail.com)।"}
    now = time.time()
    with _lock:
        old = _codes.get(email)
        if old and now - old["sent"] < RESEND_WAIT:
            wait = RESEND_WAIT - int(now - old["sent"])
            return {"ok": False, "error": f"{wait} सेकंड बाद फिर OTP माँगें।"}
        code = f"{random.SystemRandom().randint(0, 999999):06d}"
        _codes[email] = {"hash": _hash(email, code), "exp": now + CODE_TTL, "tries": 0, "sent": now}
    try:
        _send_mail(email, code)
    except Exception as e:
        with _lock:
            _codes.pop(email, None)
        print(f"[part12] mail not sent: {e}", flush=True)
        return {"ok": False, "error": "OTP ईमेल नहीं भेजा जा सका। थोड़ी देर बाद फिर कोशिश करें।"}
    return {"ok": True}


def check_code(email, code) -> dict:
    """Checks the code the user typed. A correct code is used up (it cannot be used twice)."""
    email = _clean(email)
    code = "".join(ch for ch in str(code or "") if ch.isdigit())
    with _lock:
        rec = _codes.get(email)
        if not rec:
            return {"ok": False, "error": "पहले OTP माँगें।"}
        if time.time() > rec["exp"]:
            _codes.pop(email, None)
            return {"ok": False, "error": "OTP की समय सीमा खत्म हो गई। नया OTP माँगें।"}
        rec["tries"] += 1
        if rec["tries"] > MAX_TRIES:
            _codes.pop(email, None)
            return {"ok": False, "error": "बहुत गलत कोशिशें हो गईं। नया OTP माँगें।"}
        if hmac.compare_digest(rec["hash"], _hash(email, code)):
            _codes.pop(email, None)
            _verified[email] = time.time()
            return {"ok": True}
    return {"ok": False, "error": "OTP सही नहीं है।"}


def was_verified(email) -> bool:
    """True if this email passed the OTP in the last 15 minutes (used when the account is created)."""
    t = _verified.get(_clean(email))
    return bool(t and time.time() - t < 900)
