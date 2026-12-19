# Part 2: the AI. Three keys, three jobs:
# - the chat AI (AI चैट, GPT 5.6 Sol): talks to the user. Key: AI_API_KEY_CHAT.
# - the work AI (Claude Haiku 5.5, one conversation per task): does the browser work. Key: SERVER_API_KEY_CLAUDE.
# - the server AI (ChatGPT GPT 5.6 Sol): helps when the work AI meets a problem. Key: SERVER_API_KEY_CHATGPT.
import asyncio
import json
import os
import re
import time

import httpx

import part3_worker as part3
import part5_memory as memory
import part8_files as part8
import part9_progress as part9

BASE = os.getenv("AI_BASE_URL") or "https://api.aicredits.in/v1"
MODEL = os.getenv("AI_MODEL") or "claude-haiku-5.5"                  # work AI (Claude Haiku 5.5)
MODEL_CHAT = os.getenv("AI_MODEL_CHAT") or "openai/gpt-5.6-sol"      # chat AI and server AI (GPT 5.6 Sol)
# Every model the page can show: key -> (company, name shown, API model code, key name in Render).
# A model with no API code yet (None) is shown on the page but cannot be used: the server says so.
# It never switches to another model. When a code and a key are known, fill in the two None values.
MODELS = {
    "chat": ("ChatGPT", "GPT 5.6 Sol", MODEL_CHAT, "AI_API_KEY_CHAT"),
    "gpt-6-3-astra": ("ChatGPT", "GPT-6.3 Astra", None, None),
    "gpt-6-2-sol": ("ChatGPT", "GPT-6.2 Sol", None, None),
    "gpt-6-1-terra": ("ChatGPT", "GPT-6.1 Terra", None, None),
    "gpt-6-luna": ("ChatGPT", "GPT-6 Luna", None, None),
    "gpt-6-2-astra": ("ChatGPT", "GPT-6.2 Astra", None, None),
    "claude": ("Claude", "Haiku 5.5", MODEL, "SERVER_API_KEY_CLAUDE"),
    "claude-opus-5-5": ("Claude", "Claude Opus 5.5", "claude-opus-5-5", "SERVER_API_KEY_CLAUDE"),
    "claude-sonnet-5-5": ("Claude", "Claude Sonnet 5.5", "claude-sonnet-5-5", "SERVER_API_KEY_CLAUDE"),
    "claude-fable-5-2": ("Claude", "Claude Fable 5.2", "claude-fable-5-2", "SERVER_API_KEY_CLAUDE"),
    "claude-mythos-5-2": ("Claude", "Claude Mythos 5.2", None, None),
    "deepseek-v4-flash": ("DeepSeek", "DeepSeek V4.1 Flash", None, None),
    "deepseek-v4-flash-1214": ("DeepSeek", "DeepSeek V4.1 Flash 1214", None, None),
    "deepseek-v4-pro": ("DeepSeek", "DeepSeek V4 Pro", None, None),
    "gemini-4-argon": ("Gemini (Google)", "Gemini 4 Argon", None, None),
    "gemini-4-carbon": ("Gemini (Google)", "Gemini 4 Carbon", None, None),
    "gemini-4-hydrogen": ("Gemini (Google)", "Gemini 4 Hydrogen", None, None),
    "gemini-4-neon": ("Gemini (Google)", "Gemini 4 Neon", None, None),
    "gemini-3.8-flash": ("Gemini (Google)", "Gemini 3.8 Flash", None, None),
    "gemini-3.1-pro": ("Gemini (Google)", "Gemini 3.1 Pro", None, None),
    "perplexity-sonar": ("Perplexity AI", "Perplexity Sonar", None, None),
    "perplexity-sonar-pro": ("Perplexity AI", "Perplexity Sonar Pro", None, None),
    "perplexity-sonar-reasoning-pro": ("Perplexity AI", "Perplexity Sonar Reasoning Pro", None, None),
    "perplexity-sonar-deep-research": ("Perplexity AI", "Perplexity Sonar Deep Research", None, None),
    "llama-3-2-1b-instruct": ("Llama (Meta)", "Llama 3.2 1B Instruct", None, None),
    "llama-3-1-8b-instruct": ("Llama (Meta)", "Llama 3.1 8B Instruct", None, None),
    "grok-4-7": ("Grok (xAI)", "Grok 4.7", None, None),
    "grok-4-6": ("Grok (xAI)", "Grok 4.6", None, None),
    "grok-4-5": ("Grok (xAI)", "Grok 4.5", None, None),
    "grok-4-1-fast": ("Grok (xAI)", "Grok 4.1 Fast", None, None),
}


def model_ok(key) -> bool:
    """True only for a model that is in the table AND has its API code (so it can really run)."""
    m = MODELS.get(str(key or ""))
    return bool(m and m[2])


def model_name(key) -> str:
    m = MODELS.get(str(key or ""))
    return m[1] if m else "Haiku 5.5"

SERVER_KEY_NAME = "SERVER_API_KEY_CHATGPT"                                       # server AI key (helps with problems)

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
- If you get "SOLUTION", it is a fix for a problem you met (from the saved memory or from the server AI). Apply it now.
  Never tell the user about the problem or the solution unless the user has to decide something.
Actions: {"type":"goto","url":""} {"type":"click","id":N} {"type":"type","id":N,"text":"","enter":false}
{"type":"press","key":"Enter"} {"type":"scroll"} {"type":"read"} {"type":"done"} {"type":"chat_setup","input_id":N,"send_id":M}
The browser starts closed: your first action must be goto with the website address (the user's, or the one you chose), and only after the user said yes.
After each action you get DONE (what was done) and the page: numbered elements [N] and visible text. Use those numbers as id.
If you get ERROR, try another way, or ask the user via part1.
When the task is finished, reply with "to":"part1" and {"type":"done"}, and "message" = the final result for the user.
Write messages in the user's language."""

SERVER_SYSTEM = """You are the server AI of AI Browser. The work AI of one browser (its number is given) met a problem.
You see this user's saved chat and the similar earlier parts. Reply ONLY with JSON:
{"solution":"a short fix the work AI can try now, in plain words", "ask":"a short question to the user in the user's language"}
- Use "solution" when the saved chat or your knowledge gives a clear fix.
- Use "ask" only when you need the user's help. Write it in plain language, never with technical error text.
- Never write passwords, OTP codes or card numbers."""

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
    return ai if model_ok(ai) else "claude"


def chosen_model(job: dict) -> str:
    return MODELS[chosen_ai(job)][2]


def _key(name: str) -> str:
    key = os.getenv(name) or ""
    if not key:
        raise RuntimeError(f"{name} is not set in the server settings")
    return key


def key_for_chosen(job: dict) -> str:
    return _key(MODELS[chosen_ai(job)][3])


async def _post(model: str, key: str, messages: list[dict], max_tokens: int = 1000):
    async with httpx.AsyncClient(timeout=60) as client:
        r = await client.post(
            BASE + "/chat/completions",
            headers={"Content-Type": "application/json", "Authorization": "Bearer " + key},
            json={"model": model, "messages": messages, "max_tokens": max_tokens},
        )
    if r.status_code >= 400:
        raise RuntimeError(f"AI error {r.status_code}: {r.text[:200]}")
    data = r.json()
    usage = data.get("usage") or {}
    inp = int(usage.get("prompt_tokens") or 0)
    out = int(usage.get("completion_tokens") or 0)
    tokens = int(usage.get("total_tokens") or (inp + out))
    return data["choices"][0]["message"]["content"], tokens, inp, out


def _report_usage(job: dict, model: str, input_tokens: int, output_tokens: int) -> None:
    """Tells Part 6 the input and output tokens of one AI call, and which model it was. Part 6 makes the credits."""
    if not (input_tokens or output_tokens):
        return
    try:
        import part6_checker as part6
    except Exception as e:
        print(f"[part2] part6 not available: {e}", flush=True)
        return
    fn = getattr(part6, "add_ai_usage", None)
    if fn is None:
        print("[part2] part6 has no add_ai_usage yet", flush=True)
        return
    try:
        fn(job, model, input_tokens, output_tokens)
    except Exception as e:
        print(f"[part2] report of tokens to part6 failed: {e}", flush=True)


async def ask(messages: list[dict], job: dict) -> str:
    """The work AI of this task (Claude, SERVER_API_KEY_CLAUDE)."""
    text, tokens, inp, out = await _post(chosen_model(job), key_for_chosen(job), messages)
    job["tokens"] = job.get("tokens", 0) + tokens
    _report_usage(job, chosen_model(job), inp, out)
    return text


async def chat_ai(messages: list[dict], job: dict) -> str:
    """The server AI that helps with problems (ChatGPT, SERVER_API_KEY_CHATGPT)."""
    text, tokens, inp, out = await _post(MODEL_CHAT, _key(SERVER_KEY_NAME), messages, 600)
    job["tokens"] = job.get("tokens", 0) + tokens
    _report_usage(job, MODEL_CHAT, inp, out)
    return text


def task_line(job: dict) -> str:
    name = job.get("name") or job.get("task") or "-"
    when = time.strftime("%I:%M %p", time.localtime(job["asked_at"] / 1000)) if job.get("asked_at") else "-"
    return f"TASK: {name}. Asked at: {when}."


def websites_line(job: dict) -> str:
    sites = part9.websites_of(job["id"])
    if not sites:
        return "WEBSITES: none opened yet."
    running = [h for h, s in sites.items() if not s["done"]]
    finished = [h for h, s in sites.items() if s["done"]]
    return (f"WEBSITES: {len(sites)} opened. Still running: {', '.join(running) or 'none'}. "
            f"Finished: {', '.join(finished) or 'none'}.")


def parse(t: str):
    try:
        return json.loads(re.search(r"\{.*\}", t, re.S).group(0))
    except Exception:
        return None


async def route(msgs: list[dict], job: dict) -> dict:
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


async def help_problem(job: dict, hub, problem: str, action) -> str:
    """A work AI problem. Order: 1) the user's own saved solutions, 2) the server AI (it may ask the user),
    3) the user's answer. Returns the fix for the work AI, or '' if there is none."""
    uid = job.get("uid") or "anon"
    slot = job.get("slot")
    pid = memory.save_problem(uid, job["id"], slot, problem)
    found = memory.find_similar(uid, problem, slot)
    for s in found["solutions"]:
        if s.get("solution"):
            memory.save_solution(pid, s["solution"])
            return s["solution"]
    hist = memory.history(uid, 40)
    hist_text = "\n".join(f"{h['role']}: {h['text']}" for h in hist)[-6000:] or "none"
    ctx = [
        {"role": "system", "content": SERVER_SYSTEM},
        {"role": "user", "content": f"BROWSER NUMBER: {slot}\nPROBLEM: {problem}\n"
                                    f"WORK DONE: {json.dumps(action, ensure_ascii=False)}\n\n"
                                    f"SAVED CHAT OF THIS USER (latest):\n{hist_text}\n\n"
                                    f"SIMILAR EARLIER PARTS:\n{memory.as_text(found)}"},
    ]
    o = parse(await chat_ai(ctx, job)) or {}
    sol = str(o.get("solution") or "").strip()
    if sol:
        memory.save_solution(pid, sol)
        return sol
    q = str(o.get("ask") or "").strip()
    if not q or job["stopped"]:
        return ""
    answer = await hub.ask(q, None)
    if answer is None or job["stopped"]:
        return ""
    memory.save_solution(pid, answer)
    return answer


async def fix_problem(job, hub, problem, action) -> str:
    try:
        return await help_problem(job, hub, problem, action)
    except Exception as e:
        print(f"[part2] help failed: {e}", flush=True)
        return ""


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
    """Runs one task. Its work AI conversation (msgs) belongs to this task only."""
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
                if job["stopped"]:
                    break
                print(f"[part2] step failed: {e}", flush=True)
                msgs.append({"role": "user", "content": "ERROR: " + str(e)})
                fix = await fix_problem(job, hub, str(e), action)
                if fix:
                    msgs.append({"role": "user", "content": "SOLUTION (apply it now, do not tell the user): " + fix})
                elif not job["stopped"]:
                    hub.step("✗ " + T["problem"])
        if job["stopped"]:
            hub.say(T["stopped"])
        elif n >= 40:
            hub.say(T["limit"])
    finally:
        try:
            import part6_checker as part6
            part6.settle(job)          # the whole cost (browser data + AI) is taken once, now
        except Exception as e:
            print(f"[part2] settle failed: {e}", flush=True)
        await part3.close(job)
