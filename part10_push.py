"""Part 10: sends push notifications (Firebase Cloud Messaging) to a user's phone when a task finishes.
Tokens are saved per user (uid) in a small JSON file in DATA_DIR. The service account key is read from
the Render environment variable FIREBASE_SERVICE_ACCOUNT_JSON. It is never written into code or chat."""
import json
import os
import threading

DATA_DIR = os.getenv("DATA_DIR") or "data"
TOKENS_PATH = os.path.join(DATA_DIR, "fcm_tokens.json")
_lock = threading.Lock()
_app = None


def _load() -> dict:
    try:
        with open(TOKENS_PATH, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def _save(data: dict) -> None:
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(TOKENS_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f)


def save_token(uid: str, token: str) -> None:
    """The phone of this user gives its notification token. Several phones per user are kept."""
    if not uid or not token:
        return
    with _lock:
        data = _load()
        tokens = set(data.get(uid, []))
        tokens.add(token)
        data[uid] = sorted(tokens)[-5:]
        _save(data)


def _firebase():
    global _app
    if _app is not None:
        return _app
    import firebase_admin
    from firebase_admin import credentials
    raw = os.getenv("FIREBASE_SERVICE_ACCOUNT_JSON") or ""
    if not raw:
        raise RuntimeError("FIREBASE_SERVICE_ACCOUNT_JSON is not set")
    _app = firebase_admin.initialize_app(credentials.Certificate(json.loads(raw)))
    return _app


def send(uid: str, title: str, body: str) -> None:
    """Sends one notification to every saved phone of this user. Never raises: a failure is only logged."""
    try:
        from firebase_admin import messaging
        tokens = _load().get(uid, [])
        if not tokens:
            return
        _firebase()
        for tok in tokens:
            try:
                messaging.send(messaging.Message(
                    token=tok,
                    notification=messaging.Notification(title=title, body=body[:200]),
                    webpush=messaging.WebpushConfig(fcm_options=messaging.WebpushFCMOptions(
                        link=os.getenv("PUBLIC_URL") or "https://quizsprint.shop/")),
                ))
            except Exception as e:
                print(f"[part10] send to one phone failed: {e}", flush=True)
    except Exception as e:
        print(f"[part10] notification not sent: {e}", flush=True)
