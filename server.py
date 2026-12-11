# Main file: serves the pages and connects all parts. Up to hub.MAX_JOBS tasks run at the same time (5 browsers).
# Every request carries the user's id (uid), so each user's tasks, chat and memory stay separate.
import ipaddress
import json
import os
import socket
from urllib.parse import urlparse

from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse, Response
import uvicorn

load_dotenv()

import part1_user as hub
import part2_ai_router as part2
import part6_checker as part6
import part8_files as part8
import part9_progress as part9
import part10_push as notify
import part11_account as account
from page import HTML

app = FastAPI()


def url_ok(url: str) -> bool:
    p = urlparse(url)
    if p.scheme not in ("http", "https") or not p.hostname:
        return False
    host = p.hostname.lower()
    if host == "localhost" or host.endswith(".local"):
        return False
    try:
        raw = host
        try:
            raw = socket.inet_ntoa(socket.inet_aton(host))
        except OSError:
            pass
        ip = ipaddress.ip_address(raw)
        return not (ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_unspecified)
    except ValueError:
        return True


async def get_json(request: Request) -> dict:
    try:
        body = await request.json()
    except Exception:
        return {}
    return body if isinstance(body, dict) else {}


@app.get("/", response_class=HTMLResponse)
async def home():
    return HTML


@app.get("/api/check")
async def api_check(browser: str | None = None):
    return await part6.check(browser, hub.is_busy())


@app.post("/api/task")
async def api_task(request: Request):
    body = await get_json(request)
    url = (body.get("url") or "").strip()
    task = (body.get("task") or "").strip()
    browser = body.get("browser")
    uid = str(body.get("uid") or "anon")[:80]
    ai = "chat" if str(body.get("ai") or hub.default_ai) == "chat" else "claude"
    if not task or browser != "playwright":
        return JSONResponse({"error": "Task and browser are required."}, status_code=400)
    if url and not url_ok(url):
        return JSONResponse({"error": "Enter a full web address that starts with http:// or https://"}, status_code=400)

    sbs = bool(body.get("step_by_step"))
    steps = (body.get("steps") or "").strip() if sbs else ""
    if sbs and not steps:
        return JSONResponse({"error": "Write the steps, or turn off Step by step."}, status_code=400)

    full = {"error": "Server is full: the maximum number of tasks is running. Try again soon."}
    if hub.is_busy():
        return JSONResponse(full, status_code=409)
    c = await part6.check(browser, False)
    if not c["exists"]:
        return JSONResponse({"error": c["detail"] or "Browser not found on server."}, status_code=400)
    if hub.is_busy():
        return JSONResponse(full, status_code=409)

    choice = part6.selection(browser, sbs)
    jid = hub.start({"url": url, "task": task, "how": str(body.get("how") or ""), "steps": steps,
                     "step_by_step": sbs, "choice": choice, "browser": browser, "ai": ai, "uid": uid}, part2.run)
    return {"ok": True, "job": jid}


# The tasks of this user that are running now (uid), with the most tasks the server can run (max).
@app.get("/api/jobs")
async def api_jobs(request: Request):
    uid = request.query_params.get("uid") or ""
    return {"max": hub.MAX_JOBS,
            "jobs": [{"id": j["id"], "task": j["task"][:80], "name": j.get("name", ""),
                      "asked_at": j.get("asked_at", 0), "slot": j.get("slot"), "running": True}
                     for j in hub.jobs.values() if not j["done"] and j.get("uid") == uid]}


@app.post("/api/model")
async def api_model(request: Request):
    body = await get_json(request)
    ai = "chat" if str(body.get("ai") or "") == "chat" else "claude"
    hub.set_ai(ai)
    return {"ok": True, "ai": ai}


@app.post("/api/job_model")
async def api_job_model(request: Request):
    body = await get_json(request)
    ai = "chat" if str(body.get("ai") or "") == "chat" else "claude"
    if not hub.set_job_ai(body.get("job"), ai):
        return JSONResponse({"error": "No such running task."}, status_code=404)
    return {"ok": True, "ai": ai}


@app.post("/api/job_otp")
async def api_job_otp(request: Request):
    body = await get_json(request)
    code = str(body.get("code") or "").strip()
    if not code:
        return JSONResponse({"error": "Type the OTP."}, status_code=400)
    if not part9.give_otp(str(body.get("job") or ""), code):
        return JSONResponse({"error": "No OTP is being asked for in this task."}, status_code=409)
    return {"ok": True}


@app.post("/api/stop")
async def api_stop(request: Request):
    body = await get_json(request)
    job = hub.get(body.get("job") or None)
    if job is None or job["done"]:
        return JSONResponse({"error": "No such running task."}, status_code=404)
    part9.stop(job)
    return {"ok": True}


@app.post("/api/upload")
async def api_upload(request: Request):
    body = await get_json(request)
    try:
        f = part8.add(body.get("name"), body.get("mime"), body.get("data"))
    except ValueError as e:
        return JSONResponse({"error": str(e)}, status_code=400)
    return {"ok": True, **f}


@app.post("/api/message")
async def api_message(request: Request):
    body = await get_json(request)
    plan = part6.message_plan(body.get("send"), body.get("notify"))
    if not plan["has_plan"]:
        return JSONResponse({"error": "Write the messages to send, or what you want to be told about."}, status_code=400)
    if not hub.set_plan(body.get("job") or hub.latest_id(), plan):
        return JSONResponse({"error": "No task is running."}, status_code=409)
    return {"ok": True}


@app.post("/api/reply")
async def api_reply(request: Request):
    body = await get_json(request)
    hub.reply(str(body.get("text", "")), body.get("files") or [], body.get("job"))
    return {"ok": True}


@app.post("/api/account")
async def api_account(request: Request):
    """The phone was verified by Firebase. This gives the account of that phone number (new or existing)."""
    body = await get_json(request)
    try:
        r = account.verify(str(body.get("idToken") or ""))
    except Exception:
        return JSONResponse({"error": "Verification failed. Try again."}, status_code=401)
    return {"ok": True, **r}


@app.post("/api/fcm_token")
async def api_fcm_token(request: Request):
    """A phone gives its notification token. It is saved for this user (uid) only."""
    body = await get_json(request)
    notify.save_token(str(body.get("uid") or ""), str(body.get("token") or ""))
    return {"ok": True}


@app.get("/api/events")
async def api_events(request: Request):
    return hub.attach(request, request.query_params.get("job"))


@app.get("/api/work")
async def api_work(request: Request):
    return part9.attach(request)


# Firebase web settings. Only the API key is secret-like, so it comes from Render's environment (FIREBASE_API_KEY).
# The other values are public identifiers of the project and are written here.
FIREBASE_PUBLIC = {
    "authDomain": "quizsprint-f3cc3.firebaseapp.com",
    "projectId": "quizsprint-f3cc3",
    "storageBucket": "quizsprint-f3cc3.firebasestorage.app",
    "messagingSenderId": "717826315570",
    "appId": "1:717826315570:web:bd11faad18803777cff32b",
    "measurementId": "G-4PD1GYTH0S",
}


def firebase_config() -> dict:
    # Remove spaces and quotes that can get copied along with the value in Render.
    api_key = (os.getenv("FIREBASE_API_KEY") or "").strip().strip('"').strip("'").strip()
    if not api_key:
        return {}
    return {"apiKey": api_key, **FIREBASE_PUBLIC}


@app.get("/api/firebase_config")
async def api_firebase_config():
    return {"config": firebase_config() or None, "vapid": os.getenv("FIREBASE_VAPID_KEY") or ""}


SW_TEMPLATE = """importScripts('https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js');
importScripts('https://www.gstatic.com/firebasejs/10.12.2/firebase-messaging-compat.js');
firebase.initializeApp(__CONFIG__);
const messaging = firebase.messaging();
messaging.onBackgroundMessage(payload => {
  const t = (payload.notification && payload.notification.title) || 'AI Browser';
  const b = (payload.notification && payload.notification.body) || '';
  self.registration.showNotification(t, { body: b });
});
"""


@app.get("/firebase-messaging-sw.js")
async def firebase_sw():
    return Response(SW_TEMPLATE.replace("__CONFIG__", json.dumps(firebase_config())),
                    media_type="application/javascript")


# Phone number rules, by country code: (country name, allowed number of digits after the code).
PHONE_RULES = {
    "91": ("भारत", [10]),
    "1": ("USA / Canada", [10]),
    "44": ("UK", [10]),
    "971": ("UAE", [9]),
    "977": ("Nepal", [10]),
    "92": ("Pakistan", [10]),
    "880": ("Bangladesh", [10]),
    "61": ("Australia", [9]),
    "65": ("Singapore", [8]),
    "49": ("Germany", [10, 11]),
}


@app.get("/api/countries")
async def api_countries():
    return [{"code": c, "name": n} for c, (n, _) in PHONE_RULES.items()]


@app.post("/api/phone_check")
async def api_phone_check(request: Request):
    """Checks the number for the chosen country. Returns the full number (+code...) or the missing/extra digits."""
    body = await get_json(request)
    code = str(body.get("country") or "91")
    rule = PHONE_RULES.get(code)
    if rule is None:
        return {"ok": False, "error": "यह देश सूची में नहीं है।"}
    name, lengths = rule
    digits = "".join(ch for ch in str(body.get("number") or "") if ch.isdigit())
    if digits.startswith("0") and len(digits) > lengths[0]:
        digits = digits[1:]
    if len(digits) in lengths:
        return {"ok": True, "e164": "+" + code + digits}
    need = " या ".join(str(x) for x in lengths)
    if len(digits) < min(lengths):
        return {"ok": False, "error": f"{name} के नंबर में {need} अंक चाहिए। अभी {len(digits)} अंक हैं। बाकी अंक पूरे करें।"}
    return {"ok": False, "error": f"{name} के नंबर में {need} अंक चाहिए। अभी {len(digits)} अंक हैं। ज़्यादा अंक हटाएँ।"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", "3000")))

