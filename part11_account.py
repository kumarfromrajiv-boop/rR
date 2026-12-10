"""Part 11: accounts by phone number. The phone number is checked by Firebase Phone Auth (6-digit SMS code).
The server checks the Firebase ID token and reads the verified phone number.
If an account already exists for that number, the same account is returned, so its chats stay.
Otherwise a new account is made. Only a hash of the number is stored, never the number itself."""
import hashlib
import json
import os
import threading
import time

from part10_notify import _firebase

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


def account_id(phone: str) -> str:
    """The same phone number always gives the same account id."""
    return "acc_" + hashlib.sha256(phone.encode()).hexdigest()[:32]


def verify(id_token: str) -> dict:
    """Checks the Firebase ID token. Returns the account id and whether it already existed."""
    from firebase_admin import auth
    _firebase()
    decoded = auth.verify_id_token(id_token)
    phone = decoded.get("phone_number")
    if not phone:
        raise ValueError("no verified phone number")
    uid = account_id(phone)
    with _lock:
        data = _load()
        existing = uid in data
        if not existing:
            data[uid] = {"created": int(time.time() * 1000),
                         "phone_hash": hashlib.sha256(phone.encode()).hexdigest()}
            _save(data)
    return {"uid": uid, "existing": existing}
