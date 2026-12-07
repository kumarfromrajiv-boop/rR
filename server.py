# Main file: serves the pages and connects all parts. Up to hub.MAX_JOBS tasks run at the same time, each with its own id.
import ipaddress
import os
import socket
from urllib.parse import urlparse

from dotenv import load_dotenv
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
import uvicorn

load_dotenv()

import part1_user as hub
import part2_ai_router as part2
import part6_checker as part6
import part8_files as part8
import part9_progress as part9
from page import HTML

app = FastAPI()


def url_ok(url: str) -> bool:
    """Only normal web addresses (http / https). No file:// and no addresses inside the server's own network."""
    p = urlparse(url)
    if p.scheme not in ("http", "https") or not p.hostname:
        return False
    host = p.hostname.lower()
    if host == "localhost" or host.endswith(".local"):
        return False
    try:
        raw = host
        try:
            raw = socket.inet_ntoa(socket.inet_aton(host))   # 127.1, 0x7f000001, 2130706433 -> 127.0.0.1
        except OSError:
            pass
        ip = ipaddress.ip_address(raw)
        return not (ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_unspecified)
    except ValueError:
        return True                               # a normal name like example.com


async def get_json(request: Request) -> dict:
    try:
        body = await request.json()
    except Exception:
        return {}
    return body if isinstance(body, dict) else {}


# The website (the pages) lives in page.py.
@app.get("/", response_class=HTMLResponse)
async def home():
    return HTML


# Part 6: is the chosen browser on the server, and is it Live or Busy?
@app.get("/api/check")
async def api_check(browser: str | None = None):
    return await part6.check(browser, hub.is_busy())


# Start a task. The website address is optional: the AI picks it when the user did not give one.
@app.post("/api/task")
async def api_task(request: Request):
    body = await get_json(request)
    url = (body.get("url") or "").strip()
    task = (body.get("task") or "").strip()
    browser = body.get("browser")
    ai = "chat" if str(body.get("ai") or hub.default_ai) == "chat" else "claude"
    if not task or browser != "playwright":
        return JSONResponse({"error": "Task and browser are required."}, status_code=400)
    if url and not url_ok(url):
        return JSONResponse({"error": "Enter a full web address that starts with http:// or https://"}, status_code=400)

    sbs = bool(body.get("step_by_step"))
    steps = (body.get("steps") or "").strip() if sbs else ""
    if sbs and not steps:
        return JSONResponse({"error": "Write the steps, or turn off Step by step."}, status_code=400)

    if hub.is_busy():
        return JSONResponse({"error": "Server is full: the maximum number of tasks is running. Try again soon."}, status_code=409)
    c = await part6.check(browser, False)
    if not c["exists"]:
        return JSONResponse({"error": c["detail"] or "Browser not found on server."}, status_code=400)
    if hub.is_busy():   # re-check: another request may have started while we were checking
        return JSONResponse({"error": "Server is full: the maximum number of tasks is running. Try again soon."}, status_code=409)

    choice = part6.selection(browser, sbs)
    jid = hub.start({"url": url, "task": task, "how": str(body.get("how") or ""), "steps": steps,
                     "step_by_step": sbs, "choice": choice, "browser": browser, "ai": ai}, part2.run)
    return {"ok": True, "job": jid}


# The list of tasks: which are running and which are finished.
@app.get("/api/jobs")
async def api_jobs():
    return {"jobs": [{"id": j["id"], "task": j["task"][:80], "running": not j["done"]} for j in hub.jobs.values()]}


# The AI picked in the chat (GPT or Claude). Used for the next task.
@app.post("/api/model")
async def api_model(request: Request):
    body = await get_json(request)
    ai = "chat" if str(body.get("ai") or "") == "chat" else "claude"
    hub.set_ai(ai)
    return {"ok": True, "ai": ai}


# A file the user picked with the + button. The page sends it as base64; it waits for the next message.
@app.post("/api/upload")
async def api_upload(request: Request):
    body = await get_json(request)
    try:
        f = part8.add(body.get("name"), body.get("mime"), body.get("data"))
    except ValueError as e:
        return JSONResponse({"error": str(e)}, status_code=400)
    return {"ok": True, **f}


# The Message page: messages to send (one per line) + what kind of message the user waits for, for one task.
@app.post("/api/message")
async def api_message(request: Request):
    body = await get_json(request)
    plan = part6.message_plan(body.get("send"), body.get("notify"))
    if not plan["has_plan"]:
        return JSONResponse({"error": "Write the messages to send, or what you want to be told about."}, status_code=400)
    if not hub.set_plan(body.get("job") or hub.latest_id(), plan):
        return JSONResponse({"error": "No task is running."}, status_code=409)
    return {"ok": True}


# A reply typed in the chat, with the files sent with it. Goes to the task named by "job" (or the newest one).
@app.post("/api/reply")
async def api_reply(request: Request):
    body = await get_json(request)
    hub.reply(str(body.get("text", "")), body.get("files") or [], body.get("job"))
    return {"ok": True}


# Live messages for one task's chat page (?job=ID). Without an id, the newest task is used.
@app.get("/api/events")
async def api_events(request: Request):
    return hub.attach(request, request.query_params.get("job"))


# The work channel of one task: what its browser did (?job=ID), straight from Part 9 (never from the AI).
@app.get("/api/work")
async def api_work(request: Request):
    jid = request.query_params.get("job") or hub.latest_id()
    return part9.attach(request, jid)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", "3000")))
