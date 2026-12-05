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

/* Page 1: Welcome: logo and title at the top, Create account at the bottom */
#welcome{min-height:100%;display:flex;flex-direction:column;justify-content:space-between;align-items:center;text-align:center;gap:24px;padding:48px 24px 32px;border-top:4px solid var(--blue)}
.wtop{display:grid;justify-items:center;gap:22px;margin-top:6vh}
.logo{width:120px;height:120px}
.logo svg{width:100%;height:100%;display:block}
h1{font-size:clamp(2rem,6vw,3.6rem);line-height:1.08;margin:0;letter-spacing:-.02em}
.wbottom{width:100%;max-width:420px}
.btn.wide{display:block;width:100%;text-align:center;padding:16px 24px;font-size:1.05rem}

.btn{display:inline-block;background:var(--blue);color:#fff;border:0;border-radius:10px;padding:12px 24px;font:600 1rem system-ui,sans-serif;cursor:pointer;text-decoration:none}
.btn:hover{filter:brightness(1.12)}
.btn:disabled{opacity:.4;cursor:not-allowed}
.btn.alt{background:transparent;color:var(--blue2);border:1px solid var(--blue)}
#chatstart,#task,#phone,#notify,#otp{max-width:640px;margin:0 auto;padding:24px 16px 48px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:20px;display:grid;gap:16px}
label,legend{font-weight:600}
fieldset{border:1px solid var(--line);border-radius:10px;padding:12px;margin:0;display:grid;gap:8px}
fieldset label{font-weight:400;display:flex;gap:10px;align-items:center;padding:6px 0}
input[type=radio]{accent-color:var(--blue);width:20px;height:20px}
input[type=checkbox]{accent-color:var(--blue);width:22px;height:22px}
input[type=url],input[type=tel],input[type=text],textarea,select{width:100%;padding:10px 12px;border:1px solid var(--line);border-radius:8px;background:var(--field);color:var(--ink);font:inherit}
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

/* The question box: a big card with the question, the choices, and a box to type the answer */
.askcard{margin:8px 12px 0;border:1px solid var(--blue);border-radius:16px;background:var(--panel);padding:14px;display:grid;gap:12px;max-height:70vh;overflow-y:auto}
.askhead{display:flex;justify-content:space-between;align-items:center;gap:8px;color:var(--blue2);font-weight:600}
.asktitle{margin:0;font-size:1.05rem;font-weight:600}
.askopt{display:flex;gap:10px;align-items:center;padding:8px 10px;border:1px solid var(--line);border-radius:10px;cursor:pointer}
.askopt:has(input:checked){border-color:var(--blue);background:var(--field)}
.askopt input{accent-color:var(--blue);width:18px;height:18px;flex:none}
.askother{width:100%;min-height:70px;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:var(--field);color:var(--ink);font:inherit;resize:vertical}
.askbtns{display:flex;gap:8px;justify-content:space-between;flex-wrap:wrap}

/* The composer: one rounded box, like the chat box in Claude */
.composer{margin:8px 12px 12px;border:1px solid var(--line);border-radius:20px;background:var(--panel);padding:10px 12px 8px;display:grid;gap:6px;position:relative}
.composer textarea{border:0;background:transparent;padding:6px 4px;min-height:40px;max-height:160px;resize:none;width:100%}
.composer textarea:focus{outline:none}
.tools{display:flex;align-items:center;gap:8px}
.tools select{width:auto;min-width:0;flex:1;border-radius:999px;padding:6px 12px;font-size:.92rem}
.round{width:40px;height:40px;border-radius:50%;padding:0;display:inline-flex;align-items:center;justify-content:center;font-size:1.3rem;line-height:1;border:1px solid var(--line);background:var(--field);color:var(--ink);cursor:pointer;flex:none}
.round.send{background:var(--blue);border-color:var(--blue);color:#fff;font-weight:700}
.round.mic.on{border-color:var(--bad);color:var(--bad)}
.round:disabled{opacity:.4;cursor:not-allowed}
#attach{font-size:.9rem;color:var(--muted);padding:0 4px}

/* The + sheet: slides up from the bottom, like "Add to chat" */
.sheetbg{position:fixed;inset:0;background:rgba(0,0,0,.55);z-index:20}
.sheet{position:fixed;left:0;right:0;bottom:0;background:var(--panel);border-top:1px solid var(--line);border-radius:22px 22px 0 0;padding:14px 16px 22px;z-index:21;box-shadow:0 -8px 30px rgba(0,0,0,.5)}
.sheethead{display:flex;justify-content:space-between;align-items:center;margin:0 0 14px;font-weight:600;font-size:1.05rem}
.sheetx{background:transparent;border:0;color:var(--ink);font-size:1.4rem;cursor:pointer;padding:4px 8px;border-radius:8px}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.tile{background:var(--field);border:1px solid var(--line);border-radius:18px;padding:16px 8px 14px;display:grid;justify-items:center;gap:10px;cursor:pointer;color:var(--ink);font:500 .95rem system-ui,sans-serif}
.tile:active{filter:brightness(1.2)}
.tile .ic{width:56px;height:56px;border-radius:50%;background:var(--line);display:flex;align-items:center;justify-content:center;font-size:1.6rem}

.newjob{display:grid;gap:8px;padding:12px;border-top:1px solid var(--line);background:var(--panel)}
.newjob textarea{width:100%}
</style></head>
<body>

<!-- Page 1: Welcome. Logo and title at the top, Create account at the bottom -->
<main id="welcome">
  <div class="wtop">
    <div class="logo" aria-label="AI Browser logo">
      <svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg">
        <circle cx="60" cy="60" r="56" fill="#0a1220" stroke="#2563eb" stroke-width="4"/>
        <circle cx="60" cy="60" r="36" fill="none" stroke="#6aa5ff" stroke-width="3"/>
        <circle cx="60" cy="24" r="6" fill="#6aa5ff"/>
        <text x="60" y="72" text-anchor="middle" font-size="30" font-weight="700" fill="#e8f0ff" font-family="system-ui,sans-serif">AI</text>
      </svg>
    </div>
    <h1>Welcome to AI Browser</h1>
  </div>
  <div class="wbottom"><a class="btn wide" href="#phone">Create account</a></div>
</main>

<!-- Page 2a: Mobile number (for the account). Skip = use the app without an account -->
<main id="phone" hidden><div class="card">
  <h2 class="ptitle">अपना मोबाइल नंबर दीजिए</h2>
  <p class="intro">इसी नंबर पर OTP आएगा। अकाउंट न बनाना हो तो Skip दबाइए।</p>
  <div><label for="mobile">मोबाइल नंबर</label><input id="mobile" type="tel" inputmode="tel" placeholder="+91 98765 43210" autocomplete="tel"></div>
  <p id="perr" class="err" role="alert"></p>
  <div class="row"><button class="btn alt" id="pskip" type="button">Skip</button><button class="btn" id="pnext" type="button">Next</button></div>
</div></main>

<!-- Page 2b: Notifications (Allow or Not now) -->
<main id="notify" hidden><div class="card">
  <h2 class="ptitle">नोटिफिकेशन की अनुमति दें</h2>
  <p class="intro">ताकि काम पूरा होने या किसी सवाल पर आपको खबर मिल सके।</p>
  <div class="row"><button class="btn alt" id="nnot" type="button">Not now</button><button class="btn" id="nallow" type="button">Allow</button></div>
</div></main>

<!-- Page 2c: OTP. Get OTP shows a box below for the code -->
<main id="otp" hidden><div class="card">
  <h2 class="ptitle">OTP भेजें</h2>
  <p class="intro">नंबर: <b id="onum"></b></p>
  <div class="row"><button class="btn" id="getotp" type="button">Get OTP</button></div>
  <div id="otpbox" class="card" style="padding:14px" hidden>
    <label for="otpin">OTP दर्ज करें</label>
    <input id="otpin" type="text" inputmode="numeric" maxlength="6" placeholder="6 अंकों का OTP" autocomplete="one-time-code">
    <div class="row"><button class="btn" id="otpgo" type="button">Verify</button></div>
  </div>
  <p id="oerr" class="err" role="alert"></p>
  <div class="row"><button class="btn alt" id="oskip" type="button">Skip</button></div>
</div></main>

<!-- Page 3a: AI चैट start: pick the AI, write the job -->
<main id="chatstart" hidden><div class="card">
  <h2 class="ptitle">AI चैट</h2>
  <div><label for="aistart">किस AI से काम करवाना है?</label>
    <select id="aistart"><option value="chat">AI चैट (GPT 5.6 Sol)</option><option value="claude">Claude (Haiku 5.5)</option></select></div>
  <p class="intro">बताइए क्या करवाना है। AI ज़रूरी सवाल एक-एक करके पूछेगा, आप जवाब देते जाइए।</p>
  <div><label for="cjob">आप क्या करवाना चाहते हैं?</label><textarea id="cjob"></textarea></div>
  <p id="cerr" class="err" role="alert"></p>
  <div class="row"><button class="btn alt" id="cback" type="button">Back</button><button class="btn" id="cgo" type="button">शुरू करें</button></div>
</div></main>

<!-- Page 3b: Task (Claude: the website address is needed) -->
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

<!-- The + sheet: Camera, Photos, Files (tap one; the sheet closes) -->
<div id="sheetbg" class="sheetbg" hidden></div>
<div id="sheet" class="sheet" hidden role="dialog" aria-label="Add to chat">
  <div class="sheethead"><span>Add to chat</span><button class="sheetx" id="sheetx" type="button" aria-label="Close">✕</button></div>
  <div class="tiles">
    <button class="tile" type="button" id="tcam"><span class="ic">📷</span><span>कैमरा</span></button>
    <button class="tile" type="button" id="tphoto"><span class="ic">🖼️</span><span>फ़ोटो</span></button>
    <button class="tile" type="button" id="tfile"><span class="ic">📁</span><span>फ़ाइल</span></button>
  </div>
</div>

<!-- Page 4: Chat -->
<main id="chat" hidden>
  <div id="live" class="live" hidden>
    <div><b>काम:</b> <span id="ltask"></span></div>
    <div><b>अभी:</b> <span id="lnow">—</span></div>
    <details><summary>पूरा ब्यौरा</summary><ol id="lsteps"></ol></details>
  </div>
  <div id="log" aria-live="polite"></div>

  <!-- The question box: shown when the AI asks the user something -->
  <div id="askcard" class="askcard" hidden>
    <div class="askhead"><span>AI पूछ रहा है</span><span id="askprog" class="hint"></span></div>
    <p id="asktitle" class="asktitle"></p>
    <div id="askbody"></div>
    <p id="askerr" class="err" role="alert"></p>
    <div class="askbtns">
      <button class="btn alt" type="button" id="askskip">Skip all</button>
      <div class="row">
        <button class="btn alt" type="button" id="askback">Back</button>
        <button class="btn" type="button" id="asknext">Next</button>
      </div>
    </div>
  </div>

  <!-- A new task is typed right here. Shown only when no task is running. -->
  <div id="newjob" class="newjob" hidden>
    <textarea id="njob" placeholder="नया काम लिखें…" aria-label="New task"></textarea>
    <p id="nerr" class="err" role="alert"></p>
    <button class="btn" type="button" id="ngo">नया काम शुरू करें</button>
  </div>

  <form class="composer" id="form">
    <div id="attach"></div>
    <textarea id="text" rows="1" placeholder="Reply to the AI…" autocomplete="off" aria-label="Reply"></textarea>
    <div class="tools">
      <button class="round" type="button" id="plus" title="फ़ाइल, फ़ोटो या कैमरा" aria-label="Add">+</button>
      <select id="aichat" aria-label="AI"><option value="chat">AI चैट (GPT 5.6 Sol)</option><option value="claude">Claude (Haiku 5.5)</option></select>
      <button class="round mic" type="button" id="mic" title="बोलकर लिखें" aria-label="Speak">🎤</button>
      <button class="round send" type="submit" id="send" title="भेजें" aria-label="Send">↑</button>
    </div>
    <input id="fileAny" type="file" multiple accept="image/*,video/*,text/*,.pdf,.doc,.docx" hidden>
    <input id="filePhoto" type="file" multiple accept="image/*" hidden>
    <input id="fileCam" type="file" accept="image/*" capture="environment" hidden>
  </form>
</main>

<script>
const $ = s => document.querySelector(s);
const post = (u, b) => fetch(u, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(b || {}) });

let chosenAI = 'chat';
let lastUrl = '';
let attached = [];
let mobile = '';
const PAGES = ['phone', 'notify', 'otp', 'chatstart', 'task', 'chat'];

let es = null;
function show() {
  const p = PAGES.includes(location.hash.slice(1)) ? location.hash.slice(1) : 'welcome';
  ['welcome', ...PAGES].forEach(n => { $('#' + n).hidden = n !== p; });
  if (p === 'otp') { $('#onum').textContent = mobile || '—'; $('#otpbox').hidden = true; $('#oerr').textContent = ''; }
  if (p === 'chat' && !es) listen();
}
addEventListener('hashchange', show);

// ---- Account: mobile number, notifications, OTP (all can be skipped) ----
$('#pnext').addEventListener('click', () => {
  const v = $('#mobile').value.trim();
  $('#perr').textContent = '';
  if (!/^\+?[0-9 ]{10,15}$/.test(v)) { $('#perr').textContent = 'सही मोबाइल नंबर लिखिए।'; return; }
  mobile = v;
  location.hash = 'notify';
});
$('#pskip').addEventListener('click', () => { location.hash = 'chatstart'; });
$('#nallow').addEventListener('click', async () => {
  try { if ('Notification' in window) await Notification.requestPermission(); } catch (e) {}
  location.hash = 'otp';
});
$('#nnot').addEventListener('click', () => { location.hash = 'otp'; });
$('#getotp').addEventListener('click', async () => {
  $('#oerr').textContent = '';
  try {
    const r = await post('/api/otp/send', { mobile });
    if (r.ok) { $('#otpbox').hidden = false; $('#otpin').focus(); return; }
  } catch (e) {}
  $('#oerr').textContent = 'OTP सेवा अभी चालू नहीं है। आप Skip करके ऐप इस्तेमाल कर सकते हैं।';
});
$('#otpgo').addEventListener('click', async () => {
  const code = $('#otpin').value.trim();
  $('#oerr').textContent = '';
  if (!/^[0-9]{6}$/.test(code)) { $('#oerr').textContent = '6 अंकों का OTP लिखिए।'; return; }
  try {
    const r = await post('/api/otp/verify', { mobile, code });
    if (r.ok) { location.hash = 'chatstart'; return; }
    $('#oerr').textContent = (await r.json()).error || 'OTP सही नहीं है।';
  } catch (e) {
    $('#oerr').textContent = 'OTP जाँच नहीं हो सकी। Skip करके आगे बढ़िए।';
  }
});
$('#oskip').addEventListener('click', () => { location.hash = 'chatstart'; });

// AI चैट start: the AI picked here starts the task
$('#cback').addEventListener('click', () => { location.hash = ''; });
$('#cgo').addEventListener('click', async () => {
  const task = $('#cjob').value.trim(), cerr = $('#cerr');
  cerr.textContent = '';
  if (!task) { cerr.textContent = 'पहले बताइए क्या करवाना है।'; return; }
  chosenAI = $('#aistart').value;
  if (chosenAI === 'claude') { $('#job').value = task; location.hash = 'task'; return; }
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

$('#aichat').addEventListener('change', async () => {
  chosenAI = $('#aichat').value;
  await post('/api/model', { ai: chosenAI });
});

// ---- The question box ----
// askQs: the questions of the current ask; askIdx: the one on screen; askAns: the answers so far
let askKey = '', askQs = [], askIdx = 0, askAns = [], askBusy = false;

function showAsk(a) {
  const card = $('#askcard');
  if (!a) { card.hidden = true; askKey = ''; askBusy = false; return; }
  const key = JSON.stringify(a);
  if (key !== askKey) {               // a new question from the AI: start from the first one
    askKey = key;
    askQs = (a.questions && a.questions.length) ? a.questions : [{ q: a.message, options: [] }];
    askIdx = 0; askAns = []; askBusy = false;
  }
  card.hidden = false;
  renderAskQ();
}

function renderAskQ() {
  const q = askQs[askIdx], n = askQs.length;
  $('#askprog').textContent = n > 1 ? (askIdx + 1) + ' of ' + n : '';
  $('#asktitle').textContent = q.q;
  const body = $('#askbody');
  body.innerHTML = '';
  const saved = askAns[askIdx] || { choice: '', other: '' };
  (q.options || []).forEach(opt => {
    const lab = document.createElement('label');
    lab.className = 'askopt';
    const rb = document.createElement('input');
    rb.type = 'radio'; rb.name = 'askopt'; rb.value = opt;
    if (saved.choice === opt) rb.checked = true;
    lab.appendChild(rb);
    lab.appendChild(document.createTextNode(opt));
    body.appendChild(lab);
  });
  const ta = document.createElement('textarea');
  ta.id = 'askother'; ta.className = 'askother';
  ta.placeholder = (q.options && q.options.length) ? 'या अपना जवाब लिखें (ऑप्शन न हो तो यहीं लिखें)' : 'अपना जवाब लिखें…';
  ta.value = saved.other || '';
  body.appendChild(ta);
  $('#askback').disabled = askIdx === 0 || askBusy;
  $('#asknext').textContent = askIdx === n - 1 ? 'भेजें' : 'Next';
  $('#asknext').disabled = askBusy;
  $('#askskip').disabled = askBusy;
  $('#askerr').textContent = '';
}

// Keep what is typed on this question before moving to another one
function saveAskQ() {
  const rb = document.querySelector('input[name=askopt]:checked');
  const other = ($('#askother') ? $('#askother').value : '').trim();
  askAns[askIdx] = { choice: rb ? rb.value : '', other };
}

function answerOf(i) {
  const a = askAns[i] || { choice: '', other: '' };
  const parts = [];
  if (a.choice) parts.push(a.choice);
  if (a.other) parts.push(a.other);
  return parts.length ? parts.join(' — ') : '(कोई जवाब नहीं)';
}

$('#asknext').addEventListener('click', async () => {
  if (askBusy) return;
  saveAskQ();
  const cur = askAns[askIdx];
  if (!cur.choice && !cur.other) { $('#askerr').textContent = 'कोई ऑप्शन चुनिए या जवाब लिखिए।'; return; }
  if (askIdx < askQs.length - 1) { askIdx++; renderAskQ(); return; }
  // last question: send all answers together
  askBusy = true; renderAskQ();
  const text = askQs.map((q, i) => q.q + ': ' + answerOf(i)).join('\n');
  await post('/api/reply', { text });
});
$('#askback').addEventListener('click', () => { if (askIdx > 0) { saveAskQ(); askIdx--; renderAskQ(); } });
$('#askskip').addEventListener('click', async () => {
  if (askBusy) return;
  askBusy = true; renderAskQ();
  await post('/api/reply', { text: '(user skipped the questions)' });
});

// ---- Live status ----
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
      $('#newjob').hidden = !!m.running;
      showAsk(m.ask || null);
      return;
    }
    const d = document.createElement('div');
    d.className = 'msg ' + m.role; d.textContent = m.text;
    log.appendChild(d); log.scrollTop = log.scrollHeight;
  };
}

// ---- Files and voice ----
// The + opens the sheet; a tile opens its picker and the sheet closes
function openSheet() { $('#sheet').hidden = false; $('#sheetbg').hidden = false; }
function closeSheet() { $('#sheet').hidden = true; $('#sheetbg').hidden = true; }
$('#plus').addEventListener('click', openSheet);
$('#sheetbg').addEventListener('click', closeSheet);
$('#sheetx').addEventListener('click', closeSheet);
$('#tcam').addEventListener('click', () => { closeSheet(); $('#fileCam').click(); });
$('#tphoto').addEventListener('click', () => { closeSheet(); $('#filePhoto').click(); });
$('#tfile').addEventListener('click', () => { closeSheet(); $('#fileAny').click(); });

async function takeFiles(input) {
  for (const f of input.files) {
    if (f.size > 8 * 1024 * 1024) { $('#attach').textContent = f.name + ': 8 MB से बड़ी है।'; continue; }
    const data = await new Promise(res => { const rd = new FileReader(); rd.onload = () => res(rd.result.split(',')[1]); rd.readAsDataURL(f); });
    const r = await post('/api/upload', { name: f.name, mime: f.type, data });
    const j = await r.json();
    if (r.ok) attached.push({ id: j.id, name: j.name });
    else $('#attach').textContent = f.name + ': ' + (j.error || 'upload failed');
  }
  input.value = '';
  showAttached();
}
['fileAny', 'filePhoto', 'fileCam'].forEach(id => $('#' + id).addEventListener('change', e => takeFiles(e.target)));
function showAttached() {
  $('#attach').textContent = attached.length ? '📎 ' + attached.map(a => a.name).join(', ') : '';
}

const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
if (!SR) { $('#mic').hidden = true; }
else {
  const rec = new SR();
  rec.lang = 'hi-IN';
  rec.interimResults = false;
  rec.continuous = false;
  let listening = false;
  rec.onresult = e => {
    const said = Array.from(e.results).map(r => r[0].transcript).join(' ').trim();
    const t = $('#text');
    t.value = (t.value ? t.value + ' ' : '') + said;
  };
  rec.onend = () => { listening = false; $('#mic').classList.remove('on'); };
  rec.onerror = () => { listening = false; $('#mic').classList.remove('on'); };
  $('#mic').addEventListener('click', () => {
    if (listening) { rec.stop(); return; }
    listening = true; $('#mic').classList.add('on');
    rec.start();
  });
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
$('#text').addEventListener('keydown', e => {
  if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); $('#form').requestSubmit(); }
});

show();
</script>
</body></html>
"""
