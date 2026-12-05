"""Part 8: files the user sends in the chat (photos, videos, documents). Kept in memory, then sent with the message."""
import base64
import uuid

MAX_BYTES = 8 * 1024 * 1024        # 8 MB per file
MAX_KEEP = 20                      # files waiting to be used
FILES: dict[str, dict] = {}


def add(name: str, mime: str, b64: str) -> dict:
    """Stores one file the page uploaded. Returns its id, to be sent with the next message."""
    try:
        data = base64.b64decode(b64 or "", validate=True)
    except Exception:
        raise ValueError("फ़ाइल ठीक से नहीं पहुँची, दोबारा चुनिए।")
    if not data:
        raise ValueError("फ़ाइल खाली है।")
    if len(data) > MAX_BYTES:
        raise ValueError("फ़ाइल 8 MB से बड़ी है।")
    while len(FILES) >= MAX_KEEP:
        FILES.pop(next(iter(FILES)))
    fid = uuid.uuid4().hex
    FILES[fid] = {"name": str(name or "file")[:120], "mime": str(mime or "application/octet-stream"), "data": data}
    return {"id": fid, "name": FILES[fid]["name"]}


def take(ids) -> list[dict]:
    """Takes the files of one message. Each file is used once."""
    out = []
    for i in (ids or [])[:5]:
        f = FILES.pop(str(i), None)
        if f:
            out.append(f)
    return out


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
