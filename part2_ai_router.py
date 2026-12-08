# Part 2: talks to AI (aicredits.in) and sends the answer to the part the AI names.
# Every task has its own AI, key and model (taken from the task itself), so many tasks can run at the same time.
# The AI is told, on every call, which task this is (its name and the time it was asked), and how many websites it has opened.
import asyncio
import json
import os
import re
import time

import httpx

import part3_worker as part3
import part8_files as part8
import part9_progress as part9

BASE = os.getenv("AI_BASE_URL") or "https://api.aicredits.in/v1"
MODEL = os.getenv("AI_MODEL") or "claude-haiku-5.5"                  # Claude (Haiku 5.5)
MODEL_CHAT = os.getenv("AI_MODEL_CHAT") or "openai/gpt-5.6-sol"      # AI चैट (ChatGPT, GPT 5.6 Sol)
AI_MODELS = {"claude": MODEL, "chat": MODEL_CHAT}                    # only these two models are ever sent
AI_KEY_NAMES = {"claude": "AI_API_KEY_CLAUDE", "chat": "AI_API_KEY_CHAT"}   # the key of each AI, set in Render

SYSTEM = """You operate a real web browser on a server to finish the user's task.
Reply ONLY with JSON: {"to":"part3" or "part1","message":"short text","action":{...}}
- "to":"part3" = run the action in the browser. "message" = one short line saying what you do.
- "to":"part1" = ask the user a question (use when stuck, or a choice/login/secret is needed). "message" = the question.
- Every "message" is read by a human. Write it in plain, friendly language (the user's language: Hindi or English). No JSON, no element numbers, no code, no error text.
- If the URL in the user message is "-", the user has not given a website. First ask the user (to:"part1"), one question at a time,
  for what you need to do the job well: exactly what they want, the important details, any login or choice. Wait for each answer
  before the next question. Ask only what is needed. When you have enough, choose the right website yourself.
  If something goes wrong, tell the user in plain language (to:"part1").
- CHECK BEFORE YOU START (always, before the first goto): decide from your own knowledge whether the job can be done on the
  website (the user's URL, or the one you chose). Then tell the user in one message, with to:"part1":
  (a) if it CAN be done: say the website name, the steps you would take, and ask "should I start?". Do not start until the user says yes.
  (b) if it CANNOT be done there, or you are not sure: say so plainly, and suggest a website that can do it (or say you are not sure).
  If the user says no, ask what they want instead. Never say you checked a website live: you only know it from your own knowledge
  until the browser actually opens it.
- AFTER THE BROWSER OPENS THE WEBSITE (the page comes back to you): check that the page really has what the job needs (the right
  button, box or menu). If it does not match what you said, tell the user (to:"part1") and ask how to go on.
- A question box is RARE. Use "questions" ONLY when the job needs a private detail that the user types in, and a wrong or
  mistyped value would make the job fail: a Gmail or email login, a password, an API key, a phone number for an OTP, an account ID.
  In that case reply with "to":"part1", "message" = a short line saying why you need it, and "questions":
  [{"q": "what you need", "options": []}, ...] (1 to 5 items, all asked together in one box).
  For EVERY other question (what the user wants, which website, a yes or no, a choice of method) send only "message"
  with no "questions" field, so it is asked in the chat.
- If the user sends a file (a picture or a text file), it comes with their message. Use it to do the task. If a file cannot be read, ask the user.
- If the user message says "Step by step: ON", the user gave numbered steps: do them in order. When a step is finished, reply with "to":"part1", "step_done":N and
  "message" = what was done, then continue with the next step. Never use "step_done" when it says OFF.
- If the user's text asks to be told when something happens (e.g. "tell me when the login is done"), put "watch":true in your replies,
  check the page after every step, and as soon as it has happened reply with "to":"part1", "notify":true and "message" = what happened.
  Then keep working if the task is not finished. If the user did not ask for this, never use "watch" or "notify".
- If the user says "do not ask me any question", do the job without asking, and only tell the user the final result.
- If you get "MESSAGE PLAN", the user wants messages sent in this website's chat. Reply with {"to":"part3","action":{"type":"chat_setup","input_id":N,"send_id":M}}
  where N is the chat message box and M is the send button (null if pressing Enter sends). If you get "MESSAGE CHECK", the user wants to know whether a certain kind
  of message has arrived in the chat: reply {"to":"part1","notify":true,"message":"<what arrived, in plain language>"} if yes, otherwise {"to":"part3","action":{"type":"read"}}.
- TASK AND WEBSITES: the user message may say "TASK:" (what this task is and the time it was asked) and "WEBSITES: ..." (how many
  websites this task has opened, which are still running, which are finished). Use this to know where the task stands.
  Do not repeat this to the user unless they ask.
Actions: {"type":"goto","url":""} {"type":"click","id":N} {"type":"type","id":N,"text":"","enter":false}
{"type":"press","key":"Enter"} {"type":"scroll"} {"type":"read"} {"type":"done"} {"type":"chat_setup","input_id":N,"send_id":M}
The browser starts closed: your first action must be goto with the website address (the user's, or the one you chose), and only after the user said yes.
After each action you get DONE (what was done) and the page: numbered elements [N] and visible text. Use those numbers as id.
If you get ERROR, try another way, or ask the user via part1.
When the task is finished, reply with "to":"part1" and {"type":"done"}, and "message" = the final result for the user.
Write messages in the user's language."""

# Lines the user reads (Hindi or English). Technical text goes only to the AI.
MSG = {
    "hi": {
        "now": "अभी", "done": "हो गया", "step": "स्टेप",
        "problem": "कुछ दिक्कत आई, AI दूसरा तरीका आज़मा रहा है।",
        "step_done": "✓ स्टेप {n} पूरा हुआ: {m}",
        "finished": "काम पूरा हुआ।", "stopped": "काम रोक दिया गया।",
        "plan_ok": "मैसेज की योजना मिल गई: {n} मैसेज भेजे जाएँगे।", "msg": "मैसेज", "sent": "भेज दिया",
        "waiting": "इंतज़ार कर रहा हूँ कि ऐसा मैसेज आए: {c}", "found": "वह मैसेज आ गया।",
        "not_found": "ऐसा मैसेज अभी तक नहीं आया।", "no_box": "इस वेबसाइट पर मैसेज लिखने की जगह नहीं मिली।",
        "limit": "40 कदम में भी काम पूरा नहीं हुआ, इसलिए रोक दिया।",
        "open": "वेबसाइट खोल रहा हूँ", "click": "बटन दबा रहा हूँ", "type": "लिख रहा हूँ",
        "press": "कुंजी दबा रहा हूँ", "scroll": "पेज को नीचे ले जा रहा हूँ", "read": "पेज पढ़ रहा हूँ",
    },
    "en": {
        "now": "Now", "done": "Done", "step": "Step",
        "problem": "Something went wrong, the AI is trying another way.",
        "step_done": "✓ Step {n} done: {m}",
        "finished": "Task finished.", "stopped": "Task stopped.",
        "plan_ok": "Message plan received: {n} message(s) will be sent.", "msg": "Message", "sent": "sent",
        "waiting": "Waiting for a message like: {c}", "found": "That message has arrived.",
        "not_found": "That kind of message has not arrived.", "no_box": "Could not find a message box on this website.",
        "limit": "Stopped after 40 steps without finishing.",
        "open": "Opening the website", "click": "Clicking a button", "type": "Typing",
        "press": "Pressing a key", "scroll": "Scrolling down", "read": "Reading the page",
    },
}
WATCH_POLLS = 30
WATCH_EVERY = 3.0
ACTION_KEY = {"goto": "open", "click": "click", "type": "type", "press": "press", "scroll": "scroll"}


def chosen_ai(job: dict) -> str:
    ai = job.get("ai")
    return ai if ai in AI_MODELS else "claude"


def chosen_model(job: dict) -> str:
    return AI_MODELS[chosen_ai(job)]


def key_for_chosen(job: dict) -> str:
    name = AI_KEY_NAMES[chosen_ai(job)]
    key = os.getenv(name) or ""
    if not key:
        raise RuntimeError(f"{name} is not set in the server settings")
    return key


def task_line(job: dict) -> str:
    """What the AI is told about this task: its name and the time it was asked."""
    name = job.get("name") or job.get("task") or "-"
    when = time.strftime("%I:%M %p", time.localtime(job["asked_at"] / 1000)) if job.get("asked_at") else "-"
    return f"TASK: {name}. Asked at: {when}."


def websites_line(job: dict) -> str:
    """What the AI is told about this task's websites: how many opened, how many running, how many finished."""
    sites = part9.websites_of(job["id"])
    if not sites:
        return "WEBSITES: none opened yet."
    running = [h for h, s in sites.items() if not s["done"]]
    finished = [h for h, s in sites.items() if s["done"]]
    return (f"WEBSITES: {len(sites)} opened. Still running: {', '.join(running) or 'none'}. "
            f"Finished: {', '.join(finished) or 'none'}.")


async def ask(messages: list[dict], job: dict) -> str:
    async with httpx.AsyncClient(timeout=60) as client:
        r = await client.post(
            BASE + "/chat/completions",
            headers={
                "Content-Type": "application/json",
                "Authorization": "Bearer " + key_for_chosen(job),
            },
            json={"model": chosen_model(job), "messages": messages, "max_tokens": 1000},
        )
    if r.status_code >= 400:
        raise RuntimeError(f"AI error {r.status_code}: {r.text[:200]}")
    data = r.json()
    usage = data.get("usage") or {}
    job["tokens"] = job.get("tokens", 0) + int(usage.get("total_tokens") or 0)
    return data["choices"][0]["message"]["content"]


def parse(t: str):
    try:
        return json.loads(re.search(r"\{.*\}", t, re.S).group(0))
    except Exception:
        return None


async def route(msgs: list[dict], job: dict) -> dict:
    """Asks the AI. The task line and the websites line are added, so the AI always knows the task and its state."""
    msgs.append({"role": "user", "content": task_line(job) + "\n" + websites_line(job)})
    for _ in range(3):
        raw = await ask(msgs, job)
        o = parse(raw)
        msgs.append({"role": "assistant", "content": raw})
        if isinstance(o, dict) and o.get("to") in ("part1", "part3"):
            return o
        msgs.append({"role": "user", "content": 'You did not say which part to send this to. '
                     'Reply again as JSON with "to": "part1" or "part3".'})
    raise RuntimeError("AI did not say which part to send to.")


def split_steps(text) -> list[str]:
    out = []
    for line in (text or "").splitlines():
        line = re.sub(r"^\s*(?:\d+[.)]|[-*•])\s*", "", line).strip()
        if line:
            out.append(line)
    return out


def lang_of(job: dict) -> str:
    text = " ".join(str(job.get(k) or "") for k in ("task", "how", "steps"))
    return "hi" if re.search(r"[\u0900-\u097F]", text) else "en"


def human(a: dict, T: dict) -> str:
    return T[ACTION_KEY.get(a.get("type"), "read")]


def _page_of(res, label: str):
    return (res["report"], res["page"]) if isinstance(res, dict) else (label, str(res))


async def handle_plan(job: dict, hub, msgs: list, T: dict) -> None:
    plan, job["msg_plan"] = job["msg_plan"], None
    n_send = len(plan["send"])
    if n_send:
        hub.say(T["plan_ok"].format(n=n_send))
    if n_send:
        job["chat"] = None
        for _ in range(5):
            if job["stopped"]:
                return
            msgs.append({"role": "user", "content": "MESSAGE PLAN: the user wants messages sent, one by one, in this website's chat. "
                         "Find the message box and how to send. Reply with a chat_setup action."})
            o = await route(msgs, job)
            a = o.get("action") or {}
            try:
                if a.get("type") == "chat_setup":
                    await part3.chat_setup(job, a)
                    break
                res = await part3.perform(job, a or {"type": "read"})
                report, page = _page_of(res, "step")
                msgs.append({"role": "user", "content": "DONE: " + report + "\nPAGE:\n" + page})
            except Exception as e:
                print(f"[part2] chat setup failed: {e}", flush=True)
                msgs.append({"role": "user", "content": "ERROR: " + str(e)})
        if not job.get("chat"):
            hub.say(T["no_box"])
            return
        for i, text in enumerate(plan["send"], 1):
            if job["stopped"]:
                return
            try:
                await part3.send_chat(job, text)
            except Exception as e:
                print(f"[part2] sending failed: {e}", flush=True)
                hub.step("✗ " + T["problem"])
                break
    if plan["notify"]:
        hub.step(T["waiting"].format(c=plan["notify"]))
        last = None
        for _ in range(WATCH_POLLS):
            if job["stopped"]:
                return
            try:
                res = await part3.perform(job, {"type": "read"})
                _, page = _page_of(res, "read")
            except Exception as e:
                print(f"[part2] watching failed: {e}", flush=True)
                break
            if page != last:
                last = page
                check = [{"role": "system", "content": SYSTEM},
                         {"role": "user", "content": f'MESSAGE CHECK: has a message like this arrived in the chat? "{plan["notify"]}"\nPAGE:\n{page}'}]
                o = await route(check, job)
                if o.get("notify"):
                    hub.finish(o.get("message") or T["found"])
                    return
            await asyncio.sleep(WATCH_EVERY)
        hub.say(T["not_found"])


async def run(job: dict, hub) -> None:
    """Runs one task. Everything it needs (AI, key, model, browser, chat) belongs to this task only."""
    T = MSG[lang_of(job)]
    steps = split_steps(job.get("steps")) if job.get("step_by_step") else []
    steps_text = "\n".join(f"{i}. {t}" for i, t in enumerate(steps, 1)) or "-"
    idx = 0
    msgs = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": f"URL: {job['url'] or '-'}\nTask: {job['task']}\n"
                                    f"How: {job['how'] or '-'}\n{(job.get('choice') or {}).get('text', '')}\nSteps:\n{steps_text}"},
    ]
    n = 0
    if steps:
        hub.step(f"→ {T['step']} 1/{len(steps)}: {steps[0]}")
    try:
        while n < 40 and not job["stopped"]:
            n += 1
            while job["pending"]:
                p = job["pending"].pop(0)
                msgs.append({"role": "user", "content": part8.to_content("User says: " + p["text"], p["files"])})
            if job.get("msg_plan") and job.get("br") is not None:
                await handle_plan(job, hub, msgs, T)
                msgs.append({"role": "user", "content": "The message plan is done. Continue the task, or reply done if it is finished."})
                continue
            o = await route(msgs, job)
            if job["stopped"]:
                break
            if o.get("watch"):
                job["watch"] = True
            action = o.get("action") or {}
            if action.get("type") == "done":
                hub.finish(o.get("message") or T["finished"])
                return
            if o.get("step_done"):
                if steps and idx < len(steps):
                    hub.say(T["step_done"].format(n=idx + 1, m=str(o.get("message") or steps[idx])))
                    idx += 1
                    if idx < len(steps):
                        hub.step(f"→ {T['step']} {idx + 1}/{len(steps)}: {steps[idx]}")
                        msgs.append({"role": "user", "content": f"Step {idx} is done. Now do step {idx + 1}: {steps[idx]}"})
                    else:
                        msgs.append({"role": "user", "content": "All steps are done. Reply with done and the final result."})
                else:
                    hub.say(o.get("message") or T["finished"])
                    msgs.append({"role": "user", "content": "The user was told. Continue the task."})
                continue
            if o.get("notify"):
                hub.finish(o.get("message") or T["finished"])
                msgs.append({"role": "user", "content": "The user was told. Continue the task."})
                continue
            if o["to"] == "part1":
                a = await hub.ask(o.get("message", ""), o.get("questions"))
                if a is None:
                    break
                files = job.pop("answer_files", [])
                msgs.append({"role": "user", "content": part8.to_content("User answered: " + a, files)})
                continue
            action = action or {"type": "read"}
            job["step_no"] = min(idx + 1, len(steps)) if steps else None
            job["step_total"] = len(steps)
            try:
                res = await part3.perform(job, action)
                if isinstance(res, dict):
                    report, page = res["report"], res["page"]
                else:
                    report, page = str(o.get("message") or human(action, T)), str(res)
                msgs.append({"role": "user", "content": "DONE: " + report + "\nPAGE:\n" + page})
            except Exception as e:
                print(f"[part2] step failed: {e}", flush=True)
                hub.step("✗ " + T["problem"])
                msgs.append({"role": "user", "content": "ERROR: " + str(e)})
        if job["stopped"]:
            hub.say(T["stopped"])
        elif n >= 40:
            hub.say(T["limit"])
    finally:
        await part3.close(job)
