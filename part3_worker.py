"""Part 3: the work on the website, for one task. Part 4 does the browser work. Part 3 tells Part 9:
the website that opened, each step (running now / done), its picture, and when the website asks for an OTP.
Part 3 never talks to the AI or to the user directly."""
import asyncio
import re

import part4_playwright
import part9_progress as part9

ADAPTERS = {"playwright": part4_playwright}
KNOWN = {"goto", "click", "type", "press", "scroll", "read"}
OTP_WORDS = re.compile(r"\botp\b|one[- ]time|verification code|enter (the )?code", re.I)

# JavaScript that runs inside the page: numbers clickable elements and returns a text snapshot.
SNAPSHOT = r"""() => {
  const out = []; let i = 0;
  document.querySelectorAll('a,button,input,textarea,select,[role=button]').forEach(e => {
    const r = e.getBoundingClientRect();
    if (!r.width || !r.height || i >= 40) return;
    e.setAttribute('data-aib', i);
    const label = (e.innerText || e.value || e.placeholder || e.getAttribute('aria-label') || e.name || '').trim().slice(0, 50);
    out.push('[' + i + '] ' + e.tagName.toLowerCase() + (e.type ? '(' + e.type + ')' : '') + ' "' + label + '"');
    i++;
  });
  return 'URL: ' + location.href + '\nTitle: ' + document.title + '\nElements:\n' + out.join('\n') +
    '\nText:\n' + document.body.innerText.slice(0, 2500);
}"""
SCROLL = "() => window.scrollBy(0, window.innerHeight)"

# JavaScript: finds the box where the OTP goes, marks it, and returns a selector for it
OTP_FIELD_JS = r"""() => {
  const el = document.querySelector('input[autocomplete="one-time-code"]')
    || document.querySelector('input[name*="otp" i], input[id*="otp" i]')
    || [...document.querySelectorAll('input')].find(i => /^(tel|number|text)$/.test(i.type) && (i.maxLength === 6 || i.inputMode === 'numeric'));
  if (!el) return null;
  el.setAttribute('data-aib-otp', '1');
  return '[data-aib-otp="1"]';
}"""


def sel(i):
    try:
        return f'[data-aib="{int(i)}"]'
    except (TypeError, ValueError):
        raise RuntimeError("This action needs a numeric id from the element list.")


def _starting(a: dict) -> str:
    """The line shown while the step is running now (plain language)."""
    t = a.get("type")
    if t == "goto":
        return f"पेज खोल रहा हूँ: {a.get('url', '')}"
    if t == "click":
        return f"बटन दबा रहा हूँ (नंबर {a.get('id')})"
    if t == "type":
        return f"लिख रहा हूँ (नंबर {a.get('id')})"
    if t == "press":
        return f"कुंजी दबा रहा हूँ: {a.get('key', 'Enter')}"
    if t == "scroll":
        return "पेज नीचे कर रहा हूँ"
    if t == "read":
        return "पेज पढ़ रहा हूँ"
    return "काम कर रहा हूँ"


def _page_line(url: str, title: str) -> str:
    name = (title or url or "").strip()[:60]
    return f"पेज: {name}" if name else ""


async def _do(b, a: dict) -> str:
    """Does the action in the browser (through Part 4). Returns the line shown when it is done."""
    t = a.get("type")
    if t == "goto":
        await b.goto(a.get("url", ""))
        return f"पेज खोला: {a.get('url', '')}"
    if t == "click":
        await b.click(sel(a.get("id")))
        return f"बटन दबाया (नंबर {a.get('id')})"
    if t == "type":
        await b.type(sel(a.get("id")), a.get("text", ""), bool(a.get("enter")))
        return f"लिखा (नंबर {a.get('id')})" + (" और Enter दबाया" if a.get("enter") else "")
    if t == "press":
        await b.press(a.get("key", "Enter"))
        return f"कुंजी दबाई: {a.get('key', 'Enter')}"
    if t == "scroll":
        await b.evaluate(SCROLL)
        return "पेज नीचे किया"
    return "पेज पढ़ा"                                  # read


async def _ask_otp(job, b):
    """The website asks for an OTP: Part 9 shows a box, the user types it, and it is typed into the website."""
    fut = part9.need_otp(job, "वेबसाइट OTP माँग रही है। कृपया OTP नीचे लिखकर भेजें।")
    try:
        code = await asyncio.wait_for(fut, 300)
    except asyncio.TimeoutError:
        part9.note(job, "OTP समय पर नहीं मिला, इसलिए यह कदम रुक गया।")
        raise RuntimeError("OTP not given in time")
    field = await b.evaluate(OTP_FIELD_JS)
    if not field:
        raise RuntimeError("OTP box not found on the website")
    await b.type(field, code, True)
    await asyncio.sleep(2)
    part9.note(job, "OTP वेबसाइट पर भेज दिया गया।")


async def perform(job, a):
    """Do one step for this task. Returns a report for Part 2: what was done + the page now."""
    if job["stopped"]:
        raise RuntimeError("Stopped")
    if a.get("type") not in KNOWN:
        raise RuntimeError("Unknown action: " + str(a.get("type")))
    if job["br"] is None:
        job["br"] = await ADAPTERS[job["browser"]].open(job)    # this task's own browser (Part 4)
    b = job["br"]
    prefix = f"[स्टेप {job['step_no']}/{job.get('step_total')}] " if job.get("step_no") else ""
    sid = part9.start(job, prefix + _starting(a))      # the panel shows it as running now
    try:
        report = await _do(b, a)
    except Exception:
        part9.fail(job, sid, prefix + "नहीं हो पाया: " + _starting(a))
        raise
    if a.get("type") == "goto":                         # a website opened: tell the panel (with the model buttons)
        title = (await b.evaluate("() => document.title")) or ""
        part9.site(job, b.current_url(), title)
    await asyncio.sleep(1.2)
    if job["stopped"]:
        raise RuntimeError("Stopped")
    shot = await b.screenshot()                         # Part 4 takes the picture (None for private pages)
    part9.done(job, sid, prefix + report, picture=shot, where=_page_line(b.current_url(), ""))
    page = await b.evaluate(SNAPSHOT)
    if a.get("type") in ("goto", "click") and OTP_WORDS.search(page) and job.get("otp_at") != b.current_url():
        job["otp_at"] = b.current_url()                 # ask once per page, not again on every step
        await _ask_otp(job, b)
        page = await b.evaluate(SNAPSHOT)
    return {"report": prefix + report, "page": page}


def selector_js(i) -> str:
    """JavaScript (as text) that returns a stable CSS selector for element number i."""
    try:
        n = int(i)
    except (TypeError, ValueError):
        raise RuntimeError("This action needs a numeric id from the element list.")
    return r'''() => {
  const el = document.querySelector('[data-aib="%d"]');
  if (!el) return null;
  if (el.id) return '#' + CSS.escape(el.id);
  for (const a of ['name', 'aria-label', 'placeholder', 'data-testid']) {
    const v = el.getAttribute(a);
    if (v) {
      const s = el.tagName.toLowerCase() + '[' + a + '="' + v.replace(/"/g, '\\"') + '"]';
      if (document.querySelectorAll(s).length === 1) return s;
    }
  }
  const path = []; let e = el;
  while (e && e.nodeType === 1 && e !== document.body) {
    let n = 1, s = e;
    while ((s = s.previousElementSibling)) n++;
    path.unshift(e.tagName.toLowerCase() + ':nth-child(' + n + ')');
    e = e.parentElement;
  }
  return 'body > ' + path.join(' > ');
}''' % n


async def chat_setup(job, a):
    """The AI found the chat's message box (and send button): remember them as stable selectors."""
    if job["br"] is None:
        raise RuntimeError("The browser is not open.")
    b = job["br"]
    inp = await b.evaluate(selector_js(a.get("input_id")))
    if not inp:
        raise RuntimeError("Message box not found.")
    send = None
    if a.get("send_id") is not None:
        send = await b.evaluate(selector_js(a.get("send_id")))
    job["chat"] = {"input": inp, "send": send}


async def send_chat(job, text):
    """Type one message into the chat and send it. No AI is needed for this."""
    if job["stopped"]:
        raise RuntimeError("Stopped")
    short = str(text)[:60]
    sid = part9.start(job, f"संदेश लिख रहा हूँ: {short}")
    try:
        c, b = job["chat"], job["br"]
        await b.type(c["input"], text, c["send"] is None)
        if c["send"]:
            await b.click(c["send"])
        await asyncio.sleep(1.5)
    except Exception:
        part9.fail(job, sid, f"संदेश नहीं भेज पाया: {short}")
        raise
    shot = await job["br"].screenshot()
    part9.done(job, sid, f"संदेश भेजा: {short}", picture=shot, where=_page_line(job["br"].current_url(), ""))
    return await job["br"].evaluate(SNAPSHOT)


async def close(job):
    br = job.get("br")
    if br:
        try:
            await br.close()
        except Exception:
            pass
        job["br"] = None
