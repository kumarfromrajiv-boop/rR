"""The whole website (black + blue design) as one Python string."""
HTML = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>AI Browser</title>
<style>
:root{--bg:#04060b;--panel:#0a1220;--field:#060b15;--ink:#e8f0ff;--muted:#7f93b5;--line:#1c2d4d;--blue:#2563eb;--blue2:#6aa5ff;--userbg:#102548;--bad:#ff6b6b;--warn:#ffb454}
*{box-sizing:border-box}
html,body{height:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}
[hidden]{display:none!important}
a:focus-visible,button:focus-visible,input:focus-visible,textarea:focus-visible,select:focus-visible{outline:3px solid var(--blue2);outline-offset:2px}
#welcome{min-height:100%;display:grid;place-content:center;text-align:center;gap:32px;padding:24px;border-top:4px solid var(--blue)}
h1{font-size:clamp(2.2rem,7vw,4.2rem);line-height:1.05;margin:0;letter-spacing:-.02em}
.btn{display:inline-block;background:var(--blue);color:#fff;border:0;border-radius:10px;padding:12px 24px;font:600 1rem system-ui,sans-serif;cursor:pointer;text-decoration:none}
.btn:hover{filter:brightness(1.12)}
.btn:disabled{opacity:.4;cursor:not-allowed}
.btn.alt{background:transparent;color:var(--blue2);border:1px solid var(--blue)}
.btn.alt:disabled{border-color:var(--line);color:var(--muted)}
.btn.round{border-radius:50%;width:44px;height:44px;padding:0;font-size:1.4rem;line-height:1}
#chatstart,#task,#message{max-width:640px;margin:0 auto;padding:24px 16px 48px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:20px;display:grid;gap:16px}
label,legend{font-weight:600}
fieldset{border:1px solid var(--line);border-radius:10px;padding:12px;margin:0;display:grid;gap:8px}
fieldset label{font-weight:400;display:flex;gap:10px;align-items:center;padding:6px 0}
input[type=radio]{accent-color:var(--blue);width:20px;height:20px}
input[type=checkbox]{accent-color:var(--blue);width:22px;height:22px}
input[type=url],textarea,input.txt,select{width:100%;padding:10px 12px;border:1px solid var(--line);border-radius:8px;background:var(--field);color:var(--ink);font:inherit}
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
.ptitle{margin:0;font-size:1.3rem}
.intro{margin:0;color:var(--muted)}
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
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
.bar{display:grid;gap:8px;padding:12px;border-top:1px solid var(--line);background:var(--panel)}
.bar form{display:flex;gap:8px}
.bar form input{flex:1}
.newjob{display:grid;gap:8px;padding:12px;border-top:1px solid var(--line);background:var(--panel)}
.sel{width:auto;min-width:200px;flex:1}
</style></head>
<body>

<!-- Page 1: Welcome -->
<main id="welcome">
  <h1>Welcome to AI Browser</h1>
  <div><a class="btn" href="#chatstart">Start</a></div>
</main>

<!-- Page 2a: AI चैट start: pick the AI (GPT is the default), write the job -->
<main id="chatstart" hidden><div class="card">
  <h2 class="ptitle">AI चैट</h2>
  <div><label for="aistart">किस AI से काम करवाना है?</label>
    <select id="aistart" class="sel"><option value="chat">AI चैट (GPT 5.6 Sol)</option><option value="claude">Claude (Haiku 5.5)</option></select></div>
  <p class="intro">बताइए क्या करवाना है। AI ज़रूरी सवाल एक-एक करके पूछेगा, आप जवाब देते जाइए।</p>
  <div><label for="cjob">आप क्या करवाना चाहते हैं?</label><textarea id="cjob"></textarea></div>
  <p id="cerr" class="err" role="alert"></p>
  <div class="row"><button class="btn alt" id="cback" type="button">Back</button><button class="btn" id="cgo" type="button">शुरू करें</button></div>
</div></main>

<!-- Page 2b: Task (Claude: the website address is needed) -->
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
      <textarea id="steps"></textarea>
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
  <div class="bar">
    <div class="row">
      <button class="btn alt round" type="button" id="plus" title="फ़ोटो, वीडियो या फ़ाइल भेजें">+</button>
      <select id="aichat" class="sel" aria-label="AI"><option value="chat">AI चैट (GPT 5.6 Sol)</option><option value="claude">Claude (Haiku 5.5)</option></select>
      <button class="btn alt" type="button" id="msgbtn" disabled>Message</button>
    </div>
    <div id="attach" class="hint"></div>
    <form id="form">
      <input id="text" class="txt" placeholder="Reply to the AI…" autocomplete="off" aria-label="Reply">
      <button class="btn" type="submit">Send</button>
    </form>
    <input id="file" type="file" multiple accept="image/*,video/*,text/*,.pdf,.doc,.docx" hidden>
  </div>
  <!-- A new task is typed right here, in the same chat page. Shown only when no task is running. -->
  <div id="newjob" class="newjob" hidden>
    <textarea id="njob" placeholder="नया काम लिखें…" aria-label="New task"></textarea>
    <p id="nerr" class="err" role="alert"></p>
    <button class="btn" type="button" id="ngo">नया काम शुरू करें</button>
  </div>
</main>

<!-- Page 4: Message -->
<main id="message" hidden><div class="card">
  <h2 class="ptitle">Messages</h2>
  <p class="intro">Write the messages you want sent in the chat, one per line. They are sent one by one, in this order.</p>
  <div><label for="msend">Messages to send <span class="hint">(one per line)</span></label><textarea id="msend"></textarea></div>
  <div><label for="mnotify">Tell me when this kind of message comes <span class="hint">(optional)</span></label><textarea id="mnotify" placeholder="e.g. when he replies with a price"></textarea></div>
  <p id="merr" class="err" role="alert"></p>
  <div class="row"><button class="btn alt" id="mback" type="button">Back</button><button class="btn" id="mnext" type="button">Next</button></div>
</div></main>

<script>
const $ = s => document.querySelector(s);
const post = (u, b) => fetch(u, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(b || {}) });

let chosenAI = 'chat';          // the AI for the next task and for the chat (GPT by default)
let lastUrl = '';               // the website of the last Claude task
let attached = [];              // files waiting to go with the next message: [{id, name}]
const PAGES = ['chatstart', 'task', 'chat', 'message'];

let es = null;
function show() {
  const p = PAGES.includes(location.hash.slice(1)) ? location.hash.slice(1) : 'welcome';
  ['welcome', ...PAGES].forEach(n => { $('#' + n).hidden = n !== p; });
  if (p === 'chat' && !es) listen();
}
addEventListener('hashchange', show);

// AI चैट start: the AI picked here starts the task
$('#cback').addEventListener('click', () => { location.hash = ''; });
$('#cgo').addEventListener('click', async () => {
  const task = $('#cjob').value.trim(), cerr = $('#cerr');
  cerr.textContent = '';
  if (!task) { cerr.textContent = 'पहले बताइए क्या करवाना है।'; return; }
  chosenAI = $('#aistart').value;
  if (chosenAI === 'claude') { $('#job').value = task; location.hash = 'task'; return; }   // Claude needs the website address
  const r = await post('/api/task', { url: '', task, how: '', step_by_step: false, steps: '', browser: 'playwright', ai: 'chat' });
  if (r.ok) { lastUrl = ''; resetLog(); $('#cjob').value = ''; $('#aichat').value = 'chat'; location.hash = 'chat'; }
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
  const r = await post('/api/task', { url, task, how: $('#how').value.trim(), step_by_step: sbs, steps: sbs ? steps : '',
    browser: document.querySelector('input[name=browser]:checked').value, ai: 'claude' });
  if (r.ok) { lastUrl = url; chosenAI = 'claude'; resetLog(); $('#aichat').value = 'claude'; location.hash = 'chat'; }
  else { err.textContent = (await r.json()).error || 'Could not start.'; check(); }
});

// The AI picked in the chat: the server switches the model of the running task (or the next one)
$('#aichat').addEventListener('change', async () => {
  chosenAI = $('#aichat').value;
  await post('/api/model', { ai: chosenAI });
});

// Files: the + button opens the picker; each file is uploaded and waits for the next message
$('#plus').addEventListener('click', () => $('#file').click());
$('#file').addEventListener('change', async () => {
  for (const f of $('#file').files) {
    if (f.size > 8 * 1024 * 1024) { $('#attach').textContent = f.name + ': 8 MB से बड़ी है।'; continue; }
    const data = await new Promise(res => { const rd = new FileReader(); rd.onload = () => res(rd.result.split(',')[1]); rd.readAsDataURL(f); });
    const r = await post('/api/upload', { name: f.name, mime: f.type, data });
    const j = await r.json();
    if (r.ok) attached.push({ id: j.id, name: j.name });
    else $('#attach').textContent = f.name + ': ' + (j.error || 'upload failed');
  }
  $('#file').value = '';
  showAttached();
});
function showAttached() {
  $('#attach').textContent = attached.length ? '📎 ' + attached.map(a => a.name).join(', ') : '';
}

// New task typed right in the chat
$('#ngo').addEventListener('click', async () => {
  const task = $('#njob').value.trim(), nerr = $('#nerr');
  nerr.textContent = '';
  if (!task) { nerr.textContent = 'पहले नया काम लिखें।'; return; }
  if (chosenAI !== 'chat' && !lastUrl) { nerr.textContent = 'Claude के लिए पहले वेबसाइट का पता दीजिए (Start → Claude)।'; return; }
  const body = chosenAI === 'chat'
    ? { url: '', task, how: '', step_by_step: false, steps: '', browser: 'playwright', ai: 'chat' }
    : { url: lastUrl, task, how: '', step_by_step: false, steps: '', browser: 'playwright', ai: 'claude' };
  const r = await post('/api/task', body);
  if (r.ok) { $('#njob').value = ''; resetLog(); }
  else { nerr.textContent = (await r.json()).error || 'Could not start.'; }
});

function renderLive(m) {
  $('#live').hidden = !m.task;
  $('#ltask').textContent = m.task || '';
  $('#lnow').textContent = m.running ? (m.now || 'शुरू हो रहा है…') : 'काम खत्म';
  const ol = $('#lsteps');
  ol.innerHTML = '';
  (m.steps || []).forEach(s => { const li = document.createElement('li'); li.textContent = s; ol.appendChild(li); });
}

function resetLog() { $('#log').innerHTML = ''; if (es) { es.close(); es = null; } }

function listen() {
  const log = $('#log');
  if (es) es.close();
  es = new EventSource('/api/events');
  // The server sends the whole history again on every (re)connect, so start from an empty log each time.
  es.onopen = () => { log.innerHTML = ''; };
  es.onmessage = e => {
    const m = JSON.parse(e.data);
    if (m.role === 'status') { renderLive(m); return; }
    if (m.role === 'state') {
      $('#msgbtn').disabled = !m.running;
      $('#newjob').hidden = !!m.running;
      return;
    }
    const d = document.createElement('div');
    d.className = 'msg ' + m.role; d.textContent = m.text;
    log.appendChild(d); log.scrollTop = log.scrollHeight;
  };
}

// Send: the text and the files go together
$('#form').addEventListener('submit', async e => {
  e.preventDefault();
  const t = $('#text').value.trim();
  if (!t && !attached.length) return;
  const ids = attached.map(a => a.id);
  attached = []; showAttached();
  $('#text').value = '';
  await post('/api/reply', { text: t, files: ids });
});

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
