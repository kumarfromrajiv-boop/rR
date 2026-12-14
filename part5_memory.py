"""Part 5: the memory. It keeps every chat message of every user, every problem a work AI met, and its solution.
Storage: a SQLite file in DATA_DIR (on Render: a Persistent Disk mounted at /var/data).
Later, to move to Firebase or AWS, only the code of this file changes. The other parts call the same functions.
Passwords, OTP codes and card numbers are removed before anything is saved."""
import os
import re
import sqlite3
import threading
import time

DATA_DIR = os.getenv("DATA_DIR") or "data"
DB_PATH = os.path.join(DATA_DIR, "memory.db")
_lock = threading.Lock()
_conn = None

SECRET_PATTERNS = [
    (re.compile(r"(password|passwd|पासवर्ड)\s*[:=]?\s*\S+", re.I), r"\1 [हटाया गया]"),
    (re.compile(r"\b(otp|ओटीपी)\D{0,12}\d{4,8}\b", re.I), r"\1 [हटाया गया]"),
    (re.compile(r"\b\d{13,19}\b"), "[कार्ड नंबर हटाया गया]"),
    (re.compile(r"\b(sk|api)[-_][A-Za-z0-9_\-]{12,}\b", re.I), "[key हटाई गई]"),
]


def redact(text) -> str:
    """Removes passwords, OTP codes, card numbers and API keys before saving."""
    t = str(text or "")
    for pat, rep in SECRET_PATTERNS:
        t = pat.sub(rep, t)
    return t[:4000]


def _db() -> sqlite3.Connection:
    global _conn
    if _conn is None:
        os.makedirs(DATA_DIR, exist_ok=True)
        _conn = sqlite3.connect(DB_PATH, check_same_thread=False)
        _conn.row_factory = sqlite3.Row
        _conn.executescript("""
        CREATE TABLE IF NOT EXISTS messages(
          id INTEGER PRIMARY KEY AUTOINCREMENT, uid TEXT, job TEXT, browser INTEGER,
          role TEXT, text TEXT, ts INTEGER);
        CREATE INDEX IF NOT EXISTS m_uid ON messages(uid, id);
        CREATE TABLE IF NOT EXISTS problems(
          id INTEGER PRIMARY KEY AUTOINCREMENT, uid TEXT, job TEXT, browser INTEGER,
          problem TEXT, solution TEXT, solved INTEGER DEFAULT 0, ts INTEGER);
        CREATE INDEX IF NOT EXISTS p_uid ON problems(uid, id);
        """)
    return _conn


def save_message(uid, job, role, text, browser=None) -> None:
    """Saves one chat line of this user (who said it, which task, which browser)."""
    if not uid:
        return
    try:
        with _lock:
            c = _db()
            c.execute("INSERT INTO messages(uid,job,browser,role,text,ts) VALUES(?,?,?,?,?,?)",
                      (uid, job, browser, role, redact(text), int(time.time() * 1000)))
            c.commit()
    except Exception as e:
        print(f"[part5] save message failed: {e}", flush=True)


def history(uid, limit=40) -> list[dict]:
    """The latest chat lines of this user, oldest first."""
    with _lock:
        rows = _db().execute("SELECT role,text,job,browser FROM messages WHERE uid=? ORDER BY id DESC LIMIT ?",
                             (uid, limit)).fetchall()
    return [dict(r) for r in reversed(rows)]


def save_problem(uid, job, browser, problem) -> int:
    """Saves a problem a work AI met (not solved yet). Returns its id."""
    with _lock:
        c = _db()
        cur = c.execute("INSERT INTO problems(uid,job,browser,problem,ts) VALUES(?,?,?,?,?)",
                        (uid, job, browser, redact(problem), int(time.time() * 1000)))
        c.commit()
        return cur.lastrowid


def save_solution(pid, solution) -> None:
    """Saves the solution (from memory, the chat AI or the user) and marks the problem as solved."""
    with _lock:
        c = _db()
        c.execute("UPDATE problems SET solution=?, solved=1 WHERE id=?", (redact(solution), pid))
        c.commit()


def _words(text) -> set:
    return set(re.findall(r"[a-zA-Z\u0900-\u097F]{3,}", str(text or "").lower()))


def find_similar(uid, problem, browser=None, limit=5) -> dict:
    """Searches only this user's own saved chat and solved problems, using the words of the new problem.
    Returns the best few matches, so the AI gets a short useful piece, not the whole history."""
    want = _words(problem)
    if not want:
        return {"solutions": [], "chat": []}
    with _lock:
        probs = [dict(r) for r in _db().execute(
            "SELECT id,problem,solution,browser FROM problems WHERE uid=? AND solved=1 ORDER BY id DESC LIMIT 300",
            (uid,)).fetchall()]
        msgs = [dict(r) for r in _db().execute(
            "SELECT role,text FROM messages WHERE uid=? ORDER BY id DESC LIMIT 300", (uid,)).fetchall()]

    def score(text):
        return len(want & _words(text))

    sols = [p for p in probs if score(p["problem"]) > 0]
    sols.sort(key=lambda p: score(p["problem"]) + (2 if p["browser"] == browser else 0), reverse=True)
    chat = [m for m in msgs if score(m["text"]) > 0]
    chat.sort(key=lambda m: score(m["text"]), reverse=True)
    return {"solutions": sols[:limit], "chat": chat[:limit]}


def as_text(found: dict) -> str:
    """The found pieces as plain text for the AI."""
    out = []
    for s in found.get("solutions", []):
        out.append(f"Earlier problem (browser {s['browser']}): {s['problem']}\nSolution that worked: {s['solution']}")
    for m in found.get("chat", []):
        out.append(f"Earlier chat ({m['role']}): {m['text']}")
    return "\n".join(out)[:3000] or "none"


def delete_user(uid) -> None:
    """Removes all chat lines and problems of this user (used when the account is deleted)."""
    with _lock:
        c = _db()
        c.execute("DELETE FROM messages WHERE uid=?", (uid,))
        c.execute("DELETE FROM problems WHERE uid=?", (uid,))
        c.commit()
