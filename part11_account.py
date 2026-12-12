"""Part 11: accounts by email. A Google login, or an email with a password (after the email OTP), gives one account.
The server checks the Firebase ID token and reads the email. If an account already exists for that email,
the same account is returned, so its chats stay. Otherwise a new account is made.
Only a hash of the email is stored, never the email itself.
When something fails, the exact reason is printed in the Render Logs with the [part11] tag."""
import hashlib
import json
import os
import threading
import time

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


def _firebase_admin():
    """Starts Firebase Admin once. Gives a clear message if something is missing."""
    try:
        import firebase_admin
        from firebase_admin import credentials
    except ImportError as e:
        raise RuntimeError("firebase-admin is not installed (add it to the Render build command)") from e
    if firebase_admin._apps:
        return firebase_admin
    raw = os.getenv("FIREBASE_SERVICE_ACCOUNT_JSON") or ""
    if not raw:
        raise RuntimeError("FIREBASE_SERVICE_ACCOUNT_JSON is not set in Render Environment")
    try:
        cert = json.loads(raw)
    except Exception as e:
        raise RuntimeError("FIREBASE_SERVICE_ACCOUNT_JSON is not valid JSON") from e
    firebase_admin.initialize_app(credentials.Certificate(cert))
    return firebase_admin


def account_id(email: str) -> str:
    """The same email always gives the same account id."""
    return "acc_" + hashlib.sha256(email.encode()).hexdigest()[:32]


def email_has_login(email: str) -> bool:
    """True if this email already has a Firebase login (Google or password)."""
    _firebase_admin()
    from firebase_admin import auth
    try:
        auth.get_user_by_email(email)
        return True
    except auth.UserNotFoundError:
        return False


def verify(id_token: str) -> dict:
    """Checks the Firebase ID token. Returns the account id and whether it already existed."""
    try:
        _firebase_admin()
        from firebase_admin import auth
        decoded = auth.verify_id_token(id_token)
    except Exception as e:
        print(f"[part11] token check failed: {type(e).__name__}: {e}", flush=True)
        raise

    email = (decoded.get("email") or "").strip().lower()
    if not email:
        print("[part11] the login has no email address", flush=True)
        raise ValueError("no email on this login")

    provider = (decoded.get("firebase") or {}).get("sign_in_provider", "")
    trusted = provider == "google.com" or bool(decoded.get("email_verified"))
    if not trusted:
        # a new password account: its email must have just passed the OTP
        if not email_otp.was_verified(email):
            print("[part11] email not verified by OTP", flush=True)
            raise ValueError("email not verified")
        try:
            auth.update_user(decoded["uid"], email_verified=True)
        except Exception as e:
            print(f"[part11] could not mark email verified: {e}", flush=True)
            raise

    uid = account_id(email)
    with _lock:
        data = _load()
        existing = uid in data
        if not existing:
            data[uid] = {"created": int(time.time() * 1000),
                         "email_hash": hashlib.sha256(email.encode()).hexdigest(),
                         "provider": provider}
            _save(data)
    print(f"[part11] login ok ({provider or 'unknown'}), existing={existing}", flush=True)
    return {"uid": uid, "existing": existing}
