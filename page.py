"""The whole website (3 pages, black + blue design) as one Python string."""
HTML = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI Browser</title>
<style>
/* ===== Design for all pages: black + blue ===== */
:root{--bg:#04060b;--panel:#0a1220;--field:#060b15;--ink:#e8f0ff;--muted:#7f93b5;--line:#1c2d4d;--blue:#2563eb;--blue2:#6aa5ff;--userbg:#102548;--bad:#ff6b6b;--warn:#ffb454}
*{box-sizing:border-box}
html,body{height:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}
[hidden]{display:none!important}
a:focus-visible,button:focus-visible,input:focus-visible,textarea:focus-visible{outline:3px solid var(--blue2);outline-offset:2px}

/* Page 1: Welcome */
#welcome{min-height:100%;display:grid;place-content:center;text-align:center;gap:32px;padding:24px;border-top:4px solid var(--blue)}
h1{font-size:clamp(2.2rem,7vw,4.2rem);line-height:1.05;margin:0;letter-spacing:-.02em}
.btn{display:inline-block;background:var(--blue);color:#fff;border:0;border-radius:10px;padding:12px 30px;font:600 1rem system-ui,sans-serif;cursor:pointer;text-decoration:none}
.btn:hover{filter:brightness(1.12)}
.btn:disabled{opacity:.4;cursor:not-allowed}
.btn.stop{background:transparent;color:var(--bad);border:1px solid var(--bad)}
.btn.stop:disabled{border-color:var(--line);color:var(--muted)}

/* Pages 2: Choose AI, AI chat start, Task */
#choose,#chatstart,#task,#message{max-width:640px;margin:0 auto;padding:24px 16px 48px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:20px;display:grid;gap:16px}
label,legend{font-weight:600}
fieldset{border:1px solid var(--line);border-radius:10px;padding:12px;margin:0;display:grid;gap:8px}
fieldset label{font-weight:400;display:flex;gap:10px;align-items:center;padding:6px 0}
input[type=radio]{accent-color:var(--blue);width:20px;height:20px}
input[type=url],textarea,.bar input{width:100%;padding:10px 12px;border:1px solid var(--line);border-radius:8px;background:var(--field);color:var(--ink);font:inherit}
textarea{min-height:76px;resize:vertical}
::placeholder{color:var(--muted);opacity:1}
.hint{color:var(--muted);font-weight:400;font-size:.9rem}
.pill{display:inline-block;padding:4px 12px;border-radius:99px;font-size:.9rem;border:1px solid var(--line);color:var(--muted)}
.pill.live{color:var(--blue2);border-color:var(--blue)}
.pill.busy{color:var(--warn);border-color:var(--warn)}
.pill.no{color:var(--bad);border-color:var(--bad)}
.err{color:var(--bad);min-height:1.4em;margin:0}

.stepbox{border:1px solid var(--line);border-radius:10px;padding:12px;display:grid;gap:10px}
.check{font-weight:400;display:flex;gap:10px;align-items:center;padding:6px 0}
input[type=checkbox]{accent-color:var(--blue);width:22px;height:22px}

.btn.alt{background:transparent;color:var(--blue2);border:1px solid var(--blue)}
.btn.alt:disabled{border-color:var(--line);color:var(--muted)}
.ptitle{margin:0;font-size:1.3rem}
.intro{margin:0;color:var(--muted)}
.row{display:flex;gap:10px;flex-wrap:wrap}

/* Page 3: Chat */
#chat{display:flex;flex-direction:column;height:100%;max-width:760px;margin:0 auto}
.live{margin:12px 16px 0;border:1px solid var(--line);border-radius:12px;background:var(--panel);padding:10px 14px;font-size:.92rem}
.live b{color:var(--blue2)}
.live details{margin-top:6px}
.live summary{cursor:pointer;color:var(--muted)}
.live ol{margin:6px 0 0;padding-left:20px;max-height:40vh;overflow:auto;color:var(--muted)}
#log{flex:1;overflow-y:auto;padding:16px;display:flex;flex-direction:column;gap:10px}
.msg{max-width:82%;padding:10px 14px;border-radius:14px;white-space:pre-wrap;overflow-wrap:anywhere}
.msg.user{align-self:flex-start;background:var(--userbg);border:1px solid var(--line);border-bottom-left-radius:4px}
.msg.ai{align-self:flex-end;background:var(--blue);color:#fff;border-bottom-right-radius:4px}
.msg.step{align-self:flex-end;border:1px dashed var(--line);color:var(--muted);font-size:.9rem;padding:6px 12px}
.bar{display:flex;flex-wrap:wrap;gap:8px;padding:12px;border-top:1px solid var(--line);background:var(--panel)}
.bar input{flex:1 1 100%}
.bar .btn{padding:10px 14px;flex:1}
.newjob{display:grid;gap:8px;padding:12px;border-top:1px solid var(--line);background:var(--panel)}
.newjob textarea{width:100%}
</style></head>
<body>

<!-- Page 1: Welcome -->
<main id="welcome">
  <h1>Welcome to AI Browser</h1>
  <div><a class="btn" href="#choose">Start</a></div>
</main>

<!-- Page 2a: Choose the AI -->
<main id="choose" hidden><div class="card">
  <h2 class="ptitle">किस AI से काम करवाना है?</h2>
  <div class="row">
    <button class="btn" type="button" id="pickchat">AI चैट (GPT-6 Luna)</button>
    <button class="btn alt" type="button" id="pickclaude">Claude</button>
  </div>
  <p class="intro">AI चैट में आप सिर्फ़ काम बताते हैं। AI ज़रूरी सवाल पूछेगा और खुद वेबसाइट चुनेगा। Claude में वेबसाइट का पता खुद देना होता है।</p>
  <div class="row"><button class="btn alt" id="chback" type="button">Back</button></div>
</div></main>

<!-- Page 2b: AI चैट start: the user writes the job, then the AI asks what it needs -->
<main id="chatstart" hidden><div class="card">
  <h2 class="ptitle">AI चैट</h2>
  <p class="intro">बताइए क्या करवाना है। AI एक-एक करके ज़रूरी सवाल पूछेगा, आप जवाब देते जाइए।</p>
  <div><label for="cjob">आप क्या करवाना चाहते हैं?</label><textarea id="cjob"></textarea></div>
  <p id="cerr" class="err" role="alert"></p>
  <div class="row"><button class="btn alt" id="cback" type="button">Back</button><button class="btn" id="cgo" type="button">शुरू करें</button></div>
</div></main>

<!-- Page 2c: Task (Claude) -->
<main id="task" hidden><div class="card">
  <p class="intro">AI: <b>Claude</b></p>
  <fieldset><legend>Where should the website open?</legend>
    <label><input type="radio" name="browser" value="playwright"> Playwright</label>
    <div><span id="status" class="pill" hidden></span></div>
  </fieldset>
  <div><label for="url">Website URL</label><input id="url" type="url" placeholder="https://example.com"></div>
  <div class="stepbox">
    <label class="check"><input type="checkbox" id="sbs"> Step by step</label>
    <div id="stepsbox" hidden>
      <label for="steps">Write how the AI should do it, one step per line</label>
      <textarea id="steps" placeholder="1. Go to the website&#10;2. Open the chat&#10;3. Ask this question: ..."></textarea>
    </div>
  </div>
  <div><label for="job">What should be done? <span class="hint">(required)</span></label><textarea id="job"></textarea></div>
  <div><label for="how">How should it be done? <span class="hint">(optional)</span></label><textarea id="how"></textarea></div>
  <p id="err" class="err" role="alert"></p>
  <button id="go" class="btn" disabled>Run task</button>
</div></main>

<!-- Page 3: Chat -->
<main id="chat" hidden>
  <div id="live" class="live" hidden>
    <div><b>काम:</b> <span id="ltask"></span></div>
    <div><b>अभी:</b> <span id="lnow">—</span></div>
    <details><summary>पूरा ब्यौरा</summary><ol id="lsteps"></ol></details>
  </div>
  <div id="log" aria-live="polite"></div>
  <form class="bar" id="form">
    <input id="text" placeholder="Reply to the AI…" autocomplete="off" aria-label="Reply">
    <button class="btn" type="submit">Send</button>
    <button class="btn alt" type="button" id="msgbtn" disabled>Message</button>
    <button class="btn alt" type="button" id="startbtn" disabled>Start</button>
    <button class="btn stop" type="button" id="stop" disabled>Stop</button>
  </form>
  <!-- A new task is typed right here, in the same chat page: no new page opens. Shown only when no task runs. -->
  <div id="newjob" class="newjob" hidden>
    <textarea id="njob" placeholder="नया काम लिखें…" aria-label="New task"></textarea>
    <p id="nerr" class="err" role="alert"></p>
    <button class="btn" type="button" id="ngo">नया काम शुरू करें</button>
  </div>
</main>

<!-- Page 4: Message (opened from the Message button on the Chat page) -->
<main id="message" hidden><div class="card">
  <h2 class="ptitle">Messages</h2>
  <p class="intro">Write the messages you want sent in the chat, one per line. They are sent one by one, in this order. Below, you can also write what kind of message you want to be told about.</p>
  <div><label for="msend">Messages to send <span class="hint">(one per line, sent one by one)</span></label><textarea id="msend"></textarea></div>
  <div><label for="mnotify">Tell me when this kind of message comes <span class="hint">(optional)</span></label><textarea id="mnotify" placeholder="e.g. when he replies with a price"></textarea></div>
  <p id="merr" class="err" role="alert"></p>
  <div class="row"><button class="btn alt" id="mback" type="button">Back</button><button class="btn" id="mnext" type="button">Next</button></div>
</div></main>

<script>
const $ = s => document.querySelector(s);
const post = (u, b) => fetch(u, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(b || {}) });

// Which AI the user picked on the Choose page: 'claude' or 'chat'
let chosenAI = 'claude';
// The last task that was started, so Start can run it again right here (no page change)
let lastUrl = '';
let lastBody = null;
function startTask(body) { lastBody = body; return post('/api/task', body); }
const PAGES = ['choose', 'chatstart', 'task', 'chat', 'message'];

// Page switching
let es = null;
function show() {
  const p = PAGES.includes(location.hash.slice(1)) ? location.hash.slice(1) : 'welcome';
  ['welcome', ...PAGES].forEach(n => { $('#' + n).hidden = n !== p; });
  if (p === 'chat' && !es) listen();
}
addEventListener('hashchange', show);

// Choose page
$('#pickchat').addEventListener('click', () => { chosenAI = 'chat'; location.hash = 'chatstart'; });
$('#pickclaude').addEventListener('click', () => { chosenAI = 'claude'; location.hash = 'task'; });
$('#chback').addEventListener('click', () => { location.hash = ''; });

// AI चैट start: the user writes the job; the AI asks the rest, one question at a time
$('#cback').addEventListener('click', () => { location.hash = 'choose'; });
$('#cgo').addEventListener('click', async () => {
  const task = $('#cjob').value.trim(), cerr = $('#cerr');
  cerr.textContent = '';
  if (!task) { cerr.textContent = 'पहले बताइए क्या करवाना है।'; return; }
  const r = await startTask({ url: '', task, how: '', step_by_step: false, steps: '',
    browser: 'playwright', ai: 'chat' });
  if (r.ok) { lastUrl = ''; if (es) { es.close(); es = null; } $('#log').innerHTML = ''; $('#cjob').value = ''; location.hash = 'chat'; }
  else { cerr.textContent = (await r.json()).error || 'Could not start.'; }
});

// Task page (Claude)
const st = $('#status'), go = $('#go'), err = $('#err');
async function check() {
  const b = document.querySelector('input[name=browser]:checked');
  if (!b) return;
  st.hidden = false; st.className = 'pill'; st.textContent = 'Checking…'; go.disabled = true;
  const r = await (await fetch('/api/check?browser=' + b.value)).json();
  st.className = 'pill ' + (!r.exists ? 'no' : r.status === 'Live' ? 'live' : 'busy');
  st.textContent = !r.exists ? 'Not found on server' + (r.detail ? ': ' + r.detail : '')
    : 'Found on server · ' + r.status + (r.status === 'Busy' ? ' (one task at a time)' : '');
  go.disabled = !(r.exists && r.status === 'Live');
}
document.querySelectorAll('input[name=browser]').forEach(i => i.addEventListener('change', check));
$('#sbs').addEventListener('change', () => { $('#stepsbox').hidden = !$('#sbs').checked; });
go.addEventListener('click', async () => {
  err.textContent = '';
  const url = $('#url').value.trim(), task = $('#job').value.trim();
  if (!url || !task) { err.textContent = 'Enter a URL and what should be done.'; return; }
  const sbs = $('#sbs').checked, steps = $('#steps').value.trim();
  if (sbs && !steps) { err.textContent = 'Write the steps, or untick Step by step.'; return; }
  const r = await startTask({ url, task, how: $('#how').value.trim(), step_by_step: sbs, steps: sbs ? steps : '',
    browser: document.querySelector('input[name=browser]:checked').value, ai: 'claude' });
  if (r.ok) { lastUrl = url; if (es) { es.close(); es = null; } $('#log').innerHTML = ''; location.hash = 'chat'; }
  else { err.textContent = (await r.json()).error || 'Could not start.'; check(); }
});

// New task typed right in the chat: starts at once, no new page
$('#ngo').addEventListener('click', async () => {
  const task = $('#njob').value.trim(), nerr = $('#nerr');
  nerr.textContent = '';
  if (!task) { nerr.textContent = 'पहले नया काम लिखें।'; return; }
  if (chosenAI !== 'chat' && !lastUrl) { nerr.textContent = 'Claude के लिए पहले वेबसाइट का पता दीजिए (Start → Claude)।'; return; }
  const body = chosenAI === 'chat'
    ? { url: '', task, how: '', step_by_step: false, steps: '', browser: 'playwright', ai: 'chat' }
    : { url: lastUrl, task, how: '', step_by_step: false, steps: '', browser: 'playwright', ai: 'claude' };
  const r = await startTask(body);
  if (r.ok) { $('#njob').value = ''; $('#log').innerHTML = ''; }
  else { nerr.textContent = (await r.json()).error || 'Could not start.'; }
});

// Start: runs the last task again, right here. It never changes the page.
$('#startbtn').addEventListener('click', async () => {
  if (!lastBody) return;
  const r = await startTask(lastBody);
  if (r.ok) { $('#log').innerHTML = ''; }
  else { $('#nerr').textContent = (await r.json()).error || 'Could not start.'; }
});

// Live status box: what the task is, what the server is doing now, and the full list on tap
function renderLive(m) {
  $('#live').hidden = !m.task;
  $('#ltask').textContent = m.task || '';
  $('#lnow').textContent = m.running ? (m.now || 'शुरू हो रहा है…') : 'काम खत्म';
  const ol = $('#lsteps');
  ol.innerHTML = '';
  (m.steps || []).forEach(s => { const li = document.createElement('li'); li.textContent = s; ol.appendChild(li); });
}

// Chat page
function listen() {
  const log = $('#log'), stop = $('#stop');
  if (es) es.close();
  es = new EventSource('/api/events');
  // The server sends the whole history again on every (re)connect, so start from an empty log each time.
  es.onopen = () => { log.innerHTML = ''; };
  es.onmessage = e => {
    const m = JSON.parse(e.data);
    if (m.role === 'status') { renderLive(m); return; }
    if (m.role === 'state') {
      stop.disabled = !m.running;
      $('#msgbtn').disabled = !m.running;
      $('#startbtn').disabled = !!m.running || !lastBody;   // Start is on only when no task runs and one was run before
      $('#newjob').hidden = !!m.running;                     // the new-task box shows only when no task is running
      return;
    }
    const d = document.createElement('div');
    d.className = 'msg ' + m.role; d.textContent = m.text;
    log.appendChild(d); log.scrollTop = log.scrollHeight;
  };
}
$('#form').addEventListener('submit', e => {
  e.preventDefault();
  const t = $('#text').value.trim();
  if (t) { post('/api/reply', { text: t }); $('#text').value = ''; }
});
$('#stop').addEventListener('click', () => post('/api/stop'));

// Message page
$('#msgbtn').addEventListener('click', () => { location.hash = 'message'; });
$('#mback').addEventListener('click', () => { location.hash = 'chat'; });
$('#mnext').addEventListener('click', async () => {
  const send = $('#msend').value.trim(), notify = $('#mnotify').value.trim(), merr = $('#merr');
  merr.textContent = '';
  if (!send && !notify) { merr.textContent = 'Write the messages to send, or what you want to be told about.'; return; }
  const r = await post('/api/message', { send, notify });
  if (r.ok) { $('#msend').value = ''; $('#mnotify').value = ''; location.hash = 'chat'; }
  else { merr.textContent = (await r.json()).error || 'Could not save.'; }
});

show();
</script>
</body></html>
"""
