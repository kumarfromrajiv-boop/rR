"""Part 8: files the user sends in the chat (photos, videos, documents).
Every file is saved on disk for its user: DATA_DIR/files/<uid>/<file id>.bin, and listed in index.json
(name, type, kind: file / image / video, size, time). So the user can see his storage later.
A file is sent to the AI only with a message (take): the AI gets it once, then it stays in the storage."""
import base64
import json
import os
import re
import threading
import time
import uuid

MAX_BYTES = 8 * 1024 * 1024        # 8 MB per file
MAX_PENDING = 20                   # files uploaded but not yet sent with a message
MAX_TOTAL = 250 * 1024 * 1024      # free space per user: 250 MB
DATA_DIR = os.getenv("DATA_DIR") or "data"
ROOT = os.path.join(DATA_DIR, "files")
_lock = threading.Lock()
PENDING: dict[str, dict] = {}      # uploaded, waiting for the next message: id -> {name, mime, data}


def _safe_uid(uid) -> str:
    s = re.sub(r"[^A-Za-z0-9_-]", "", str(uid or ""))[:80]
    return s or "anon"


def _dir(uid) -> str:
    return os.path.join(ROOT, _safe_uid(uid))


def _kind(mime: str) -> str:
    m = str(mime or "")
    if m.startswith("image/"):
        return "image"
    if m.startswith("video/"):
        return "video"
    return "file"


def _mb(b) -> float:
    return round(int(b or 0) / (1024 * 1024), 2)


def _index(uid) -> list[dict]:
    try:
        with open(os.path.join(_dir(uid), "index.json"), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []


def _save_index(uid, items: list[dict]) -> None:
    os.makedirs(_dir(uid), exist_ok=True)
    with open(os.path.join(_dir(uid), "index.json"), "w", encoding="utf-8") as f:
        json.dump(items, f)


def add(name, mime, b64, uid="anon") -> dict:
    """Stores one file the page uploaded, for this user. Returns its id, to be sent with the next message."""
    try:
        data = base64.b64decode(b64 or "", validate=True)
    except Exception:
        raise ValueError("फ़ाइल ठीक से नहीं पहुँची, दोबारा चुनिए।")
    if not data:
        raise ValueError("फ़ाइल खाली है।")
    if len(data) > MAX_BYTES:
        raise ValueError("फ़ाइल 8 MB से बड़ी है।")
    fid = uuid.uuid4().hex
    nm = str(name or "file")[:120]
    mt = str(mime or "application/octet-stream")[:100]
    kind = _kind(mt)
    with _lock:
        used = sum(int(it.get("size", 0)) for it in _index(uid))
        if used + len(data) > MAX_TOTAL:
            raise ValueError("आपकी 250 MB की जगह भर गई है। कुछ फ़ाइलें हटाकर फिर कोशिश करें।")
        os.makedirs(_dir(uid), exist_ok=True)
        with open(os.path.join(_dir(uid), fid + ".bin"), "wb") as f:
            f.write(data)
        items = _index(uid)
        items.insert(0, {"id": fid, "name": nm, "mime": mt, "kind": kind,
                         "size": len(data), "ts": int(time.time() * 1000)})
        _save_index(uid, items)
        while len(PENDING) >= MAX_PENDING:
            PENDING.pop(next(iter(PENDING)))
        PENDING[fid] = {"name": nm, "mime": mt, "data": data}
    return {"id": fid, "name": nm, "kind": kind}


def take(ids) -> list[dict]:
    """Takes the files of one message, to send them to the AI. Each file is sent once.
    The copy in the storage stays."""
    out = []
    for i in (ids or [])[:5]:
        f = PENDING.pop(str(i), None)
        if f:
            out.append(f)
    return out


def overview(uid, kind: str = "") -> dict:
    """The storage of this user: the total, each kind (count and MB), and the list (of one kind if asked)."""
    items = _index(uid)
    by = {k: {"count": 0, "bytes": 0} for k in ("file", "image", "video")}
    for it in items:
        k = it.get("kind", "file")
        by.setdefault(k, {"count": 0, "bytes": 0})
        by[k]["count"] += 1
        by[k]["bytes"] += int(it.get("size", 0))
    total = sum(v["bytes"] for v in by.values())
    shown = [it for it in items if not kind or it.get("kind", "file") == kind]
    return {
        "total_mb": _mb(total),
        "by_kind": {k: {"count": v["count"], "mb": _mb(v["bytes"])} for k, v in by.items()},
        "items": [{"id": it["id"], "name": it["name"], "mime": it["mime"], "kind": it.get("kind", "file"),
                   "mb": _mb(it.get("size", 0)), "ts": it.get("ts", 0)} for it in shown],
    }


def read(uid, fid):
    """One stored file of this user: (its entry, its bytes). None if this user has no such file."""
    for it in _index(uid):
        if it["id"] == str(fid):
            try:
                with open(os.path.join(_dir(uid), it["id"] + ".bin"), "rb") as f:
                    return it, f.read()
            except Exception:
                return None
    return None


def to_content(text: str, files: list[dict]):
    """The message for the AI. Without files it is plain text. With files: images are sent as images,
    text files as text, and other files (video, PDF) are only named, since the AI cannot read them here."""
    if not files:
        return text
    parts = [{"type": "text", "text": text}]
    for f in files:
        mime = f["mime"]
        if mime.startswith("image/"):
            b64 = base64.b64encode(f["data"]).decode()
            parts.append({"type": "image_url", "image_url": {"url": f"data:{mime};base64,{b64}"}})
        elif mime.startswith("text/") or mime == "application/json":
            body = f["data"][:20000].decode("utf-8", "replace")
            parts.append({"type": "text", "text": f"File {f['name']}:\n{body}"})
        else:
            parts.append({"type": "text", "text": f"The user sent a file named {f['name']} ({mime}). "
                          "You cannot read its content here: ask the user what they need from it."})
    return parts


def delete_file(uid, fid) -> bool:
    """Deletes one saved file of this user (its bytes and its entry). False if this user has no such file."""
    with _lock:
        items = _index(uid)
        hit = next((it for it in items if it["id"] == str(fid)), None)
        if hit is None:
            return False
        try:
            os.remove(os.path.join(_dir(uid), hit["id"] + ".bin"))
        except OSError:
            pass
        _save_index(uid, [it for it in items if it["id"] != str(fid)])
    return True


def delete_user(uid) -> None:
    """Deletes ALL saved files of this user (used when the account is deleted)."""
    import shutil
    with _lock:
        shutil.rmtree(_dir(uid), ignore_errors=True)
