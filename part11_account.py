"""Part 11: accounts by email. A Google login, or an email with a password (after the email OTP), gives one account.
The server checks the Firebase ID token and reads the email. If an account already exists for that email,
the same account is returned, so its chats stay. Otherwise a new account is made.
Only a hash of the email is stored, never the email itself."""
import hashlib
import json
import os
import threading
import time

from part10_push import _firebase
import part12_email as email_otp

DATA_DIR = os.getenv("DATA_DIR") or "data"
ACCOUNTS_PATH = os.path.join(DATA_DIR, "accounts.json")
_lock = threading.Lock()


def _load() -> dict:
    try:
        with open(ACCOUNTS_PATH, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def _save(data: dict) -> None:
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(ACCOUNTS_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f)


def account_id(email: str) -> str:
    """The same email always gives the same account id."""
    return "acc_" + hashlib.sha256(email.encode()).hexdigest()[:32]


def email_has_login(email: str) -> bool:
    """True if this email already has a Firebase login (Google or password)."""
    from firebase_admin import auth
    _firebase()
    try:
        auth.get_user_by_email(email)
        return True
    except auth.UserNotFoundError:
        return False


def verify(id_token: str) -> dict:
    """Checks the Firebase ID token. Returns the account id and whether it already existed."""
    from firebase_admin import auth
    _firebase()
    decoded = auth.verify_id_token(id_token)
    email = (decoded.get("email") or "").strip().lower()
    if not email:
        raise ValueError("no email on this login")
    if not decoded.get("email_verified"):
        # a new password account: its email has just passed the OTP
        if not email_otp.was_verified(email):
            raise ValueError("email not verified")
        auth.update_user(decoded["uid"], email_verified=True)
    uid = account_id(email)
    with _lock:
        data = _load()
        existing = uid in data
        if not existing:
            data[uid] = {"created": int(time.time() * 1000),
                         "email_hash": hashlib.sha256(email.encode()).hexdigest()}
            _save(data)
    return {"uid": uid, "existing": existing}
