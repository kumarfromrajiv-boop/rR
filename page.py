"""The whole website (black + blue design) as one Python string."""
HTML = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Doerix AI</title>
<style>
:root{--bg:#04060b;--panel:#0a1220;--field:#060b15;--ink:#e8f0ff;--muted:#7f93b5;--line:#1c2d4d;--blue:#2563eb;--blue2:#6aa5ff;--userbg:#1a2b4a;--usertext:#e8f0ff;--bad:#ff6b6b;--warn:#ffb454;--good:#34d399}
*{box-sizing:border-box}
html,body{height:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 system-ui,-apple-system,"Segoe UI",sans-serif}
[hidden]{display:none!important}
a:focus-visible,button:focus-visible,input:focus-visible,textarea:focus-visible,select:focus-visible{outline:3px solid var(--blue2);outline-offset:2px}

/* Page 1: Welcome. Logo and title at the top, Create account at the bottom */
#welcome{min-height:100%;display:flex;flex-direction:column;justify-content:flex-start;align-items:center;text-align:center;gap:24px;padding:48px 24px 32px;border-top:4px solid var(--blue)}
.wtop{display:grid;justify-items:center;gap:22px;margin-top:6vh}
.logo{width:120px;height:120px}
.logo svg{width:100%;height:100%;display:block}
h1{font-size:clamp(2rem,6vw,3.6rem);line-height:1.08;margin:0;letter-spacing:-.02em}
.topword{font-size:1.6rem;font-weight:700;margin:0}
.about{max-width:640px;width:100%;margin:8px auto 0;text-align:left;display:grid;gap:14px;padding:0 4px 48px}
.about h2{margin:0;font-size:1.25rem}
.about p{margin:0;color:var(--ink)}
.about ul{margin:0;padding-left:20px;display:grid;gap:6px}
.about ul ul{margin-top:6px}
.wbottom{width:100%;max-width:420px}
.btn.wide{display:block;width:100%;text-align:center;padding:16px 24px;font-size:1.05rem}

.btn{display:inline-block;background:var(--blue);color:#fff;border:0;border-radius:10px;padding:12px 24px;font:600 1rem system-ui,sans-serif;cursor:pointer;text-decoration:none}
.btn:hover{filter:brightness(1.12)}
.btn:disabled{opacity:.4;cursor:not-allowed}
.btn.alt{background:transparent;color:var(--blue2);border:1px solid var(--blue)}
#phone,#otp,#email{max-width:640px;margin:0 auto;padding:24px 16px 48px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:20px;display:grid;gap:16px}
#settings,#account,#chgemail,#credits2,#stg,#stglist,#stgview2,#delacc{max-width:640px;margin:0 auto;padding:24px 16px 48px;display:grid;gap:14px}
.ptop{display:flex;align-items:center;gap:12px}
.back{background:transparent;border:0;color:var(--blue2);font:600 1.3rem system-ui,sans-serif;cursor:pointer;padding:4px 8px}
.srow{display:flex;justify-content:space-between;align-items:center;gap:10px;width:100%;background:transparent;border:0;border-bottom:1px solid var(--line);padding:14px 16px;font:inherit;color:var(--ink);text-align:left;cursor:pointer}
.srow:last-child{border-bottom:0}
.srow.danger{color:var(--bad)}
.srowl{display:flex;align-items:center;gap:12px}
.card2{background:var(--panel);border:1px solid var(--line);border-radius:14px;overflow:hidden}
.val{color:var(--muted);text-align:right;word-break:break-all}
.av{width:36px;height:36px;border-radius:50%;background:#22a05a;color:#fff;display:inline-flex;align-items:center;justify-content:center;font-weight:600;flex:none}
.av.big{width:110px;height:110px;font-size:2.2rem}
.hero{display:grid;justify-items:center;gap:10px;padding:16px 0}
.avwrap{position:relative;display:inline-block}
.pen{position:absolute;right:-4px;bottom:6px;width:34px;height:34px;border-radius:50%;background:var(--panel);border:1px solid var(--line);display:inline-flex;align-items:center;justify-content:center;cursor:pointer;padding:0;color:var(--ink)}
.pen svg{width:16px;height:16px}
.rowk{display:flex;justify-content:space-between;align-items:center;gap:10px;padding:14px 16px;border-bottom:1px solid var(--line)}
.rowk:last-child{border-bottom:0}
.bar{height:10px;background:var(--line);border-radius:6px;overflow:hidden}
.bar>div{height:100%;width:0;background:var(--blue);border-radius:6px}
.actbar{position:fixed;left:0;right:0;bottom:0;background:var(--panel);border-top:1px solid var(--line);padding:14px;display:grid;grid-template-columns:1fr 1fr;gap:10px;z-index:50;box-shadow:0 -6px 20px rgba(0,0,0,.15)}
.btn.bad{background:var(--bad)}
.stgview img,.stgview video{max-width:100%;border-radius:10px;display:block}
.stgview pre{white-space:pre-wrap;overflow-wrap:anywhere;background:var(--field);border:1px solid var(--line);border-radius:10px;padding:10px;margin:0}
label{font-weight:600}
input[type=tel],input[type=text],input[type=email],input[type=password],textarea,select{width:100%;padding:10px 12px;border:1px solid var(--line);border-radius:8px;background:var(--field);color:var(--ink);font:inherit}
textarea{min-height:76px;resize:vertical}
::placeholder{color:var(--muted);opacity:1}
.hint{color:var(--muted);font-weight:400;font-size:.9rem}
.err{color:var(--bad);min-height:1.4em;margin:0}
.credbar{margin:0 12px 8px;padding:8px 12px;border-radius:10px;color:#000;font-size:.9rem;font-weight:600;background:#d9a066}
.credbar.ok{background:#d1fae5}
.ptitle{margin:0;font-size:1.3rem}
.orline{margin:0;text-align:center;color:var(--muted);font-size:.9rem}
.intro{margin:0;color:var(--muted)}
.row{display:flex;gap:10px;flex-wrap:wrap;align-items:center}

/* Page 2: Chat. Starts empty: type in the box at the bottom (the keyboard opens) */
#chat{display:flex;flex-direction:column;height:100%;max-width:760px;margin:0 auto}
#log{flex:1;overflow-y:auto;padding:16px;display:flex;flex-direction:column;gap:10px}
.msg{max-width:82%;padding:10px 14px;border-radius:14px;white-space:pre-wrap;overflow-wrap:anywhere}
/* Your message: right side, light bubble */
.msg.user{align-self:flex-end;background:var(--userbg);color:var(--usertext);border:1px solid var(--line);border-bottom-right-radius:4px}
/* AI message: left side, no bubble, with a robot icon in front */
.msg.ai{align-self:flex-start;display:flex;gap:8px;align-items:flex-start;background:transparent;color:var(--ink);padding:10px 4px}
.msg.ai::before{content:"🤖";flex:none;font-size:1.1rem;line-height:1.5}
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
.modelbtn{flex:1;min-width:0;display:flex;justify-content:space-between;align-items:center;gap:8px;border:1px solid var(--line);border-radius:999px;padding:6px 14px;background:var(--field);color:var(--ink);font:inherit;font-size:.92rem;cursor:pointer}
#modelname{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}

/* The Select model sheet: black, slides up from the bottom */
#modelsheet{background:var(--panel);padding:16px 16px 28px}
.mhead{display:grid;grid-template-columns:44px 1fr 44px;align-items:center;margin-bottom:18px;text-align:center;font-weight:600;font-size:1.15rem}
.mlist{border-radius:18px;overflow:hidden;display:grid;gap:2px}
.mitem{display:flex;justify-content:space-between;align-items:center;gap:12px;width:100%;border:0;background:var(--field);color:var(--ink);padding:14px 18px;text-align:left;font:inherit;cursor:pointer}
.mitem b{display:block;font-weight:500;font-size:1.1rem}
.mitem small{display:block;color:var(--muted);font-size:.9rem}
.mgroup{color:var(--muted);font-size:.85rem;padding:12px 4px 4px}
.mitem .tick{color:var(--blue2);font-size:1.5rem;visibility:hidden}
.mitem[aria-checked=true] .tick{visibility:visible}
.round{width:40px;height:40px;border-radius:50%;padding:0;display:inline-flex;align-items:center;justify-content:center;font-size:1.3rem;line-height:1;border:1px solid var(--line);background:var(--field);color:var(--ink);cursor:pointer;flex:none}
.round.send{background:var(--blue);border-color:var(--blue);color:#fff;font-weight:700}
.round.mic.on{border-color:var(--bad);color:var(--bad)}
.round:disabled{opacity:.4;cursor:not-allowed}
#attach{font-size:.9rem;color:var(--muted);padding:0 4px}

/* The + sheet: slides up from the bottom, like "Add to chat" */
.sheetbg{position:fixed;inset:0;background:rgba(0,0,0,.55);z-index:20}
.sheet{position:fixed;left:0;right:0;bottom:0;background:var(--panel);border-top:1px solid var(--line);border-radius:22px 22px 0 0;padding:14px 16px 22px;z-index:21;box-shadow:0 -8px 30px rgba(0,0,0,.5);max-height:80vh;overflow-y:auto}
.sheethead{display:flex;justify-content:space-between;align-items:center;margin:0 0 14px;font-weight:600;font-size:1.05rem}
.sheetx{background:transparent;border:0;color:var(--ink);font-size:1.4rem;cursor:pointer;padding:4px 8px;border-radius:8px}
.tiles{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.tile{background:var(--field);border:1px solid var(--line);border-radius:18px;padding:16px 8px 14px;display:grid;justify-items:center;gap:10px;cursor:pointer;color:var(--ink);font:500 .95rem system-ui,sans-serif}
.tile:active{filter:brightness(1.2)}
.tile .ic{width:56px;height:56px;border-radius:50%;background:var(--line);display:flex;align-items:center;justify-content:center;font-size:1.6rem}

/* Chat header and side menu (old chats + New chat) */
.chathead{display:flex;align-items:center;gap:10px;padding:10px 12px;border-bottom:1px solid var(--line)}
#ctitle{font-weight:600;color:var(--muted);overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:0;flex:1}
.drawerbg{position:fixed;inset:0;background:rgba(0,0,0,.55);z-index:30}
.drawer{position:fixed;top:0;bottom:0;left:0;width:min(82vw,320px);background:var(--panel);border-right:1px solid var(--line);z-index:31;display:flex;flex-direction:column;padding:18px 14px 18px}
.drawer h3{margin:4px 6px 14px;font-size:1.3rem}
.drawer .sec{color:var(--muted);font-size:.9rem;margin:6px 6px 8px}
#chatlist{flex:1;overflow-y:auto;display:grid;gap:6px;align-content:start}
.chatitem{display:flex;justify-content:flex-start;gap:10px;align-items:center;background:var(--field);border:1px solid var(--line);border-radius:12px;padding:12px;color:var(--ink);font:500 .98rem system-ui,sans-serif;cursor:pointer;text-align:left;width:100%;min-width:0}
.chatitem:hover{border-color:var(--blue)}
.ctitle{flex:1 1 auto;display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:0;text-align:left}
.cdate{color:var(--muted);font-size:.8rem;flex:none}
#newchat{margin-top:12px;width:100%}
.bell{position:relative}
.dot{position:absolute;top:7px;right:7px;width:10px;height:10px;border-radius:50%;background:var(--bad);border:2px solid var(--bg)}
.drawer.right{left:auto;right:0;border-left:1px solid var(--line);border-right:0}
.nlist{flex:1;overflow-y:auto;display:grid;gap:6px;align-content:start}
.nitem{display:flex;justify-content:space-between;gap:10px;align-items:center;background:var(--field);border:1px solid var(--line);border-radius:12px;padding:12px;color:var(--ink);font:500 .98rem system-ui,sans-serif;cursor:pointer;text-align:left;width:100%;min-width:0}
.nitem.unread{border-color:var(--blue)}
.nitem:hover{border-color:var(--blue)}
.nfull{white-space:pre-wrap;overflow-wrap:anywhere;background:var(--field);border:1px solid var(--line);border-radius:12px;padding:12px}
.nreply{margin-top:6px;padding:8px 10px;border-left:2px solid var(--blue);color:var(--muted);white-space:pre-wrap;overflow-wrap:anywhere}
.ntime{color:var(--muted);font-size:.8rem}

/* The whole chat of a notification, with the notification's message highlighted */
#notechat{display:flex;flex-direction:column;gap:8px;max-height:45vh;overflow-y:auto;border:1px solid var(--line);border-radius:12px;padding:10px;background:var(--field)}
#notechat .msg{max-width:90%}
#notechat .msg.hl{outline:2px solid var(--warn);outline-offset:2px}

/* The ⋮ panel: a summary box on top, then one card per running task. Each card shows its name and the time it was asked. */
.sumlist{display:grid;gap:12px;align-content:start}
.psum{background:var(--field);border:1px solid var(--line);border-radius:14px;padding:12px 14px;display:grid;gap:8px}
.pline{display:flex;justify-content:space-between;align-items:center;gap:10px;font-weight:600}
.legend{display:grid;gap:6px;font-size:.9rem;color:var(--muted);padding-top:6px;border-top:1px solid var(--line)}
.lrow{display:flex;gap:8px;align-items:center}
.wtick{width:18px;height:18px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;color:#ffffff;flex:none}
.wtick.blue{background:var(--blue2)}
.wtick.yellow{background:var(--warn)}
.wtick.green{background:var(--good)}
.tcard{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:12px 14px;display:grid;gap:10px}
.thead{display:grid;gap:4px}
.trow{display:flex;justify-content:space-between;align-items:center;gap:10px}
.tname{font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:0}
.ttime{color:var(--muted);font-size:.85rem;flex:none}
.tsub{color:var(--muted);font-size:.9rem;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tstop{border:1px solid var(--line);background:var(--field);color:var(--ink);border-radius:999px;padding:6px 12px;font:inherit;font-size:.9rem;cursor:pointer;flex:none}
.wrow{display:grid;gap:8px;padding:10px;border:1px solid var(--line);border-radius:12px;background:var(--field)}
.wtop2{display:flex;justify-content:space-between;align-items:center;gap:10px}
.wleft{display:flex;align-items:center;gap:8px;min-width:0}
.wname{font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:0}
.wstate{display:flex;align-items:center;gap:6px;font-size:.9rem;flex:none;color:var(--muted)}
.spin{width:16px;height:16px;border-radius:50%;border:2px solid var(--line);border-top-color:var(--blue2);animation:spin .9s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
.wdone{color:var(--good);font-weight:600}
.smodel{position:relative}
.mpick{width:100%;display:flex;justify-content:space-between;align-items:center;border:1px solid var(--line);border-radius:10px;padding:10px 12px;background:var(--field);color:var(--ink);font:inherit;cursor:pointer}
.mdrop{position:absolute;left:0;right:0;top:calc(100% + 6px);background:var(--field);border:1px solid var(--line);border-radius:12px;overflow:hidden;z-index:5;box-shadow:0 8px 24px rgba(0,0,0,.5)}
.mdrop button{display:flex;justify-content:space-between;align-items:center;width:100%;border:0;background:transparent;color:var(--ink);padding:12px 14px;font:inherit;cursor:pointer;text-align:left}
.mdrop button+button{border-top:1px solid var(--line)}
.mdrop .tick{color:var(--blue2);visibility:hidden}
.mdrop button[aria-checked=true] .tick{visibility:visible}
.otpbox{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.otpbox input{width:140px}
.aimsg{font-size:.9rem;color:var(--muted)}

/* The work card: shows inside the chat, below the newest message, while the task is running */
.wcard{align-self:flex-start;width:min(92%,560px);background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:10px 12px;color:var(--ink)}
.wcard summary{cursor:pointer;display:flex;gap:10px;align-items:center;list-style:none;color:var(--muted)}
.wcard summary::-webkit-details-marker{display:none}
.wcard ol{margin:8px 0 0;padding:0;list-style:none;display:grid;gap:8px;color:var(--muted)}
.wcard li{display:flex;gap:10px;align-items:flex-start}
.wcard li::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--line);margin-top:8px;flex:none}
.wcard li.done{color:var(--muted)}
.wcard li.done::before{background:var(--blue2)}
.wcard li.cur{color:var(--ink)}
.wcard li.cur::before{background:var(--warn)}
#modelsheet{z-index:60}#modelbg{z-index:59}</style></head>
<body>

<!-- Page 1: Welcome. Logo and title at the top, Create account at the bottom -->
<main id="welcome">
  <div class="wtop">
    <p class="topword">साइन अप</p>
    <div class="logo" aria-label="Doerix AI logo">
      <svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg">
        <circle cx="60" cy="60" r="56" fill="#0a1220" stroke="#2563eb" stroke-width="4"/>
        <circle cx="60" cy="60" r="36" fill="none" stroke="#6aa5ff" stroke-width="3"/>
        <circle cx="60" cy="24" r="6" fill="#6aa5ff"/>
        <text x="60" y="72" text-anchor="middle" font-size="30" font-weight="700" fill="#e8f0ff" font-family="system-ui,sans-serif">AI</text>
      </svg>
    </div>
  </div>
  <div class="wbottom"><a class="btn wide" href="#otp">Create account</a></div>
  <section class="about" aria-label="Doerix AI के बारे में">
    <h2>Doerix AI के बारे में</h2>
    <ul>
      <li>एक बार में 5 ब्राउज़र खुलवाकर, 5 ब्राउज़र पर एक साथ काम करवा सकते हैं।</li>
      <li>आप अपना काम बताइए, हमारा सर्वर और AI दोनों मिलकर आपका वह काम पूरा करेंगे।</li>
      <li>अगर कोई एरर आएगा या दिक्कत आएगी, तो आपको बता दिया जाएगा।</li>
      <li>जो भी काम पूरा हो रहा है, और जो भी फ़ैसला लिया गया है, वह भी आपको बता दिया जाएगा।</li>
      <li>इस वेबसाइट पर ये AI कंपनियाँ और उनके मॉडल हैं:
        <ul>
          <li>ChatGPT
            <ul>
              <li>GPT 5.6 Sol</li>
              <li>GPT-6.3 Astra</li>
              <li>GPT-6.2 Sol</li>
              <li>GPT-6.1 Terra</li>
              <li>GPT-6 Luna</li>
              <li>GPT-6.2 Astra</li>
            </ul>
          </li>
          <li>Claude
            <ul>
              <li>Haiku 5.5</li>
              <li>Claude Opus 5.5</li>
              <li>Claude Sonnet 5.5</li>
              <li>Claude Fable 5.2</li>
              <li>Claude Mythos 5.2</li>
            </ul>
          </li>
          <li>DeepSeek
            <ul>
              <li>DeepSeek V4.1 Flash</li>
              <li>DeepSeek V4.1 Flash 1214</li>
              <li>DeepSeek V4 Pro</li>
            </ul>
          </li>
          <li>Gemini (Google)
            <ul>
              <li>Gemini 4 Argon</li>
              <li>Gemini 4 Carbon</li>
              <li>Gemini 4 Hydrogen</li>
              <li>Gemini 4 Neon</li>
              <li>Gemini 3.8 Flash</li>
              <li>Gemini 3.1 Pro</li>
            </ul>
          </li>
          <li>Perplexity AI
            <ul>
              <li>Perplexity Sonar</li>
              <li>Perplexity Sonar Pro</li>
              <li>Perplexity Sonar Reasoning Pro</li>
              <li>Perplexity Sonar Deep Research</li>
            </ul>
          </li>
          <li>Llama (Meta)
            <ul>
              <li>Llama 3.2 1B Instruct</li>
              <li>Llama 3.1 8B Instruct</li>
            </ul>
          </li>
          <li>Grok (xAI)
            <ul>
              <li>Grok 4.7</li>
              <li>Grok 4.6</li>
              <li>Grok 4.5</li>
              <li>Grok 4.1 Fast</li>
            </ul>
          </li>
        </ul>
      </li>
    </ul>
  </section>
</main>

<!-- Account step 1: mobile number. Skip = use the app without an account -->
<main id="phone" hidden><div class="card">
  <h2 class="ptitle">अपना मोबाइल नंबर दीजिए</h2>
  <p class="intro">इसी नंबर पर OTP आएगा। अकाउंट न बनाना हो तो Skip दबाइए।</p>
  <div><label for="country">देश</label><select id="country"></select></div>
  <div><label for="mobile">मोबाइल नंबर (बिना देश कोड के)</label><input id="mobile" type="tel" inputmode="tel" placeholder="98765 43210" autocomplete="tel"></div>
  <p id="perr" class="err" role="alert"></p>
  <div class="row"><button class="btn alt" id="pskip" type="button">Skip</button><button class="btn" id="pnext" type="button">Next</button></div>
</div></main>

<!-- Sign up: name, email and password, then Sign up. Below it, Continue with Google. -->
<main id="otp" hidden><div class="card">
  <h2 class="ptitle">Sign up with Doerix AI</h2>
  <div><label for="sname">नाम</label><input id="sname" type="text" autocomplete="name" placeholder="आपका नाम"></div>
  <div><label for="semail">ईमेल</label><input id="semail" type="email" inputmode="email" autocomplete="email" placeholder="name@gmail.com"></div>
  <div><label for="spass">पासवर्ड (कम से कम 6 अक्षर)</label><input id="spass" type="password" autocomplete="new-password"></div>
  <p id="serr" class="err" role="alert"></p>
  <div class="row"><button class="btn" id="ssubmit" type="button" style="width:100%">Send OTP</button></div>
  <div id="sotpbox" hidden style="display:grid;gap:10px">
    <label for="sotp">ईमेल पर आया 6 अंकों का OTP</label>
    <input id="sotp" type="text" inputmode="numeric" maxlength="6" placeholder="------" autocomplete="one-time-code">
    <p id="stimer" class="hint" role="status"></p>
    <div class="row"><button class="btn alt" id="sresend" type="button" disabled style="width:100%">OTP फिर से भेजें</button></div>
  </div>
  <p class="orline">या</p>
  <div class="row"><button class="btn alt" id="gbtn" type="button" style="width:100%;display:flex;align-items:center;justify-content:center;gap:8px"><svg width="18" height="18" viewBox="0 0 48 48" aria-hidden="true"><path fill="#EA4335" d="M24 9.5c3.5 0 6.6 1.2 9 3.5l6.7-6.7C35.6 2.5 30.2 0 24 0 14.6 0 6.5 5.4 2.6 13.2l7.8 6C12.3 13.5 17.7 9.5 24 9.5z"/><path fill="#4285F4" d="M46.5 24.5c0-1.6-.1-3.1-.4-4.5H24v9h12.7c-.6 3-2.3 5.5-4.8 7.2l7.5 5.8c4.4-4.1 7-10.1 7-17.5z"/><path fill="#FBBC05" d="M10.4 28.8c-.5-1.5-.8-3-.8-4.8s.3-3.3.8-4.8l-7.8-6C.9 16.5 0 20.1 0 24s.9 7.5 2.6 10.8l7.8-6z"/><path fill="#34A853" d="M24 48c6.5 0 11.9-2.1 15.9-5.8l-7.5-5.8c-2.1 1.4-4.8 2.3-8.4 2.3-6.3 0-11.7-4.1-13.6-9.8l-7.8 6C6.5 42.6 14.6 48 24 48z"/></svg> Continue with Google</button></div>
  <p id="ostatus" class="hint" role="status"></p>
  <p id="oerr" class="err" role="alert"></p>
  <div class="row"><button class="btn alt" id="oskip" type="button">Skip</button></div>
</div></main>

<!-- Account step 4: sign in with email. An existing email asks for its password. A new email gets a code first. -->
<main id="email" hidden><div class="card">
  <h2 class="ptitle">ईमेल से लॉगिन</h2>
  <div id="estep1">
    <div><label for="eaddr">ईमेल</label><input id="eaddr" type="email" inputmode="email" placeholder="name@gmail.com" autocomplete="email"></div>
    <div class="row"><button class="btn" id="enext" type="button">Next</button></div>
  </div>
  <div id="estep2" hidden>
    <p class="intro" id="epass_intro"></p>
    <div><label for="epass">पासवर्ड</label><input id="epass" type="password" autocomplete="current-password"></div>
    <div class="row"><button class="btn" id="elogin" type="button">Login</button></div>
  </div>
  <div id="estep3" hidden>
    <div><label for="eotp">ईमेल पर आया 6 अंकों का OTP</label><input id="eotp" type="text" inputmode="numeric" maxlength="6" placeholder="------" autocomplete="one-time-code"></div>
  </div>
  <div id="estep4" hidden>
    <div><label for="enewpass">नया पासवर्ड (कम से कम 6 अक्षर)</label><input id="enewpass" type="password" autocomplete="new-password"></div>
    <div class="row"><button class="btn" id="ecreate" type="button">अकाउंट बनाएँ</button></div>
  </div>
  <p id="estatus" class="hint" role="status"></p>
  <p id="eerr" class="err" role="alert"></p>
  <div class="row"><button class="btn alt" id="eback" type="button">वापस</button></div>
</div></main>

<!-- Settings: the main menu (arrow and title, then the choices) -->
<main id="settings" hidden>
  <div class="ptop"><button class="back" type="button" data-go="chat" aria-label="वापस">←</button><h1 class="ptitle">सेटिंग</h1></div>
  <div class="card2">
    <button class="srow" type="button" data-go="account"><span class="srowl"><span class="av" id="setAv">?</span><span>अकाउंट</span></span><span class="val" id="setName"></span></button>
  </div>
  <div class="card2">
    <button class="srow" type="button" data-go="credits2"><span>बचे हुए क्रेडिट</span><span class="val" id="setCredits"></span></button>
    <button class="srow" type="button" data-go="stg"><span>स्टोरेज</span><span class="val" id="setStg"></span></button>
  </div>
  <div class="card2">
    <button class="srow danger" type="button" data-go="delacc"><span>अकाउंट डिलीट</span></button>
  </div>
</main>

<!-- Account: the picture (pencil changes the email), the name, and the email -->
<main id="account" hidden>
  <div class="ptop"><button class="back" type="button" data-go="settings" aria-label="वापस">←</button></div>
  <div class="hero">
    <div class="avwrap"><span class="av big" id="accAv">?</span>
      <button class="pen" type="button" data-go="chgemail" aria-label="ईमेल बदलें"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z"/></svg></button>
    </div>
    <b id="accName" style="font-size:1.2rem"></b>
  </div>
  <div class="card2"><div class="rowk"><span>ईमेल</span><span class="val" id="accEmail"></span></div></div>
</main>

<!-- Change the email: the OTP goes to the NEW email -->
<main id="chgemail" hidden>
  <div class="ptop"><button class="back" type="button" data-go="account" aria-label="वापस">←</button><h1 class="ptitle">ईमेल बदलें</h1></div>
  <div class="card">
    <label for="ceNew">नया ईमेल</label>
    <input id="ceNew" type="email" inputmode="email" placeholder="new@example.com" autocomplete="email">
    <p id="ceErr" class="err" role="alert"></p>
    <div class="row"><button class="btn" id="ceSend" type="button" style="width:100%">OTP भेजें</button></div>
  </div>
  <div class="card" id="ceOtpBox" hidden>
    <label for="ceOtp">नए ईमेल पर आया 6 अंकों का OTP</label>
    <input id="ceOtp" type="text" inputmode="numeric" maxlength="6" placeholder="------" autocomplete="one-time-code">
    <p id="ceTimer" class="hint" role="status"></p>
    <div class="row"><button class="btn alt" id="ceResend" type="button" disabled style="width:100%">OTP फिर से भेजें</button></div>
    <p id="ceOtpErr" class="err" role="alert"></p>
  </div>
</main>

<!-- Credits: the whole number that is left -->
<main id="credits2" hidden>
  <div class="ptop"><button class="back" type="button" data-go="settings" aria-label="वापस">←</button><h1 class="ptitle">बचे हुए क्रेडिट</h1></div>
  <div class="card"><p class="intro">अभी बचे हुए क्रेडिट:</p>
    <div style="display:flex;justify-content:space-between;align-items:center;gap:10px"><p id="crBig" style="font-size:1.8rem;font-weight:700;margin:0"></p><button class="btn" id="addCreditBtn" type="button">ऐड क्रेडिट</button></div>
    <p id="crNote" class="hint"></p></div>
</main>

<!-- Storage: free 250 MB, how much is used, and the three kinds -->
<main id="stg" hidden>
  <div class="ptop"><button class="back" type="button" data-go="settings" aria-label="वापस">←</button><h1 class="ptitle">स्टोरेज</h1></div>
  <div class="card">
    <p id="stgUsed" style="font-weight:600;margin:0"></p>
    <div class="bar"><div id="stgBar"></div></div>
    <p class="hint" style="margin:0">मुफ़्त में 250 MB तक सेव कर सकते हैं।</p>
  </div>
  <div class="card2">
    <button class="srow" type="button" data-kind="file"><span>फ़ाइलें</span><span class="val" id="sz-file"></span></button>
    <button class="srow" type="button" data-kind="image"><span>इमेज</span><span class="val" id="sz-image"></span></button>
    <button class="srow" type="button" data-kind="video"><span>वीडियो</span><span class="val" id="sz-video"></span></button>
  </div>
</main>

<!-- The list of one kind: tap to open, hold to share or delete -->
<main id="stglist" hidden>
  <div class="ptop"><button class="back" type="button" data-go="stg" aria-label="वापस">←</button><h1 class="ptitle" id="stglTitle"></h1></div>
  <div id="stglBody" style="display:grid;gap:8px"></div>
  <p class="hint" style="margin:0">किसी आइटम को देर तक दबाए रखें, तो शेयर और डिलीट दिखेंगे।</p>
</main>

<!-- One item opened -->
<main id="stgview2" hidden>
  <div class="ptop"><button class="back" type="button" data-go="stglist" aria-label="वापस">←</button><h1 class="ptitle" id="svTitle" style="font-size:1rem"></h1></div>
  <div id="svBody" class="stgview"></div>
</main>

<!-- Add credits: choose how to pay (card, bank account or UPI) -->
<main id="addcredit" hidden style="max-width:none;padding:0;display:flex;flex-direction:column;min-height:100vh"><div class="ptop" style="padding:12px 16px"><button class="back" type="button" id="addBack" aria-label="वापस">←</button><h1 class="ptitle">क्रेडिट जोड़ें</h1></div><iframe id="payFrame" title="Buy Credits" style="flex:1;width:100%;border:0;min-height:90vh" srcdoc="&lt;!DOCTYPE html&gt;
&lt;html lang=&quot;en&quot;&gt;
&lt;head&gt;
&lt;meta charset=&quot;UTF-8&quot;&gt;
&lt;meta name=&quot;viewport&quot; content=&quot;width=device-width, initial-scale=1&quot;&gt;
&lt;title&gt;Doerix AI - Buy Credits&lt;/title&gt;
&lt;style&gt;
*{box-sizing:border-box}
body{margin:0;background:#05070c;color:white;font-family:Arial;padding:22px 15px}
main{max-width:440px;margin:auto}
.brand{color:#69a6ff;font-weight:bold;margin-bottom:30px}
h1{font-size:30px}
.muted,.hint{color:#a9b8ce}
.panel{background:#0d1725;border:1px solid #263650;border-radius:20px;padding:20px;margin:20px 0}
label{display:block;color:#c0cde0;margin:15px 0 10px}
input{width:100%;padding:17px;background:#090e19;border:1px solid #34445d;border-radius:13px;color:white;font-size:18px}
.rate{color:#a9c4ee;margin:15px 0}
.error{color:#ff626c;font-size:13px;margin-top:9px;min-height:18px}
.total{border-top:1px solid #263650;margin-top:25px;padding-top:20px;display:flex;justify-content:space-between;font-size:20px}
.total strong{font-size:27px}
.methods{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:15px}
.method{background:#090e19;color:white;border:1px solid #34445d;border-radius:14px;padding:17px 8px;min-height:135px;cursor:pointer}
.method.active{border:2px solid #287bff;background:#132b50}
.method b,.method small{display:block;margin-top:10px}
.method small{color:#a9b8ce}
.upi-logo{width:105px;height:42px;background:white;border-radius:5px}
.card-logo{width:62px;height:46px}
.hidden{display:none}
.pay{width:100%;padding:17px;margin-top:20px;border:0;border-radius:12px;background:#2169e8;color:white;font-size:17px;font-weight:bold}
.pay:disabled{opacity:.4}
.status{display:none;background:#142440;padding:14px;border-radius:10px;margin-top:15px;color:#d8e7ff;font-size:13px}
&lt;/style&gt;
&lt;/head&gt;
&lt;body&gt;
&lt;main&gt;
&lt;div class=&quot;brand&quot;&gt;◆ DOERIX AI&lt;/div&gt;
&lt;h1&gt;Buy Credits&lt;/h1&gt;
&lt;p class=&quot;muted&quot;&gt;Choose your credits and payment method.&lt;/p&gt;

&lt;section class=&quot;panel&quot;&gt;
&lt;label&gt;Credits&lt;/label&gt;
&lt;div class=&quot;rate&quot;&gt;1 Credit = ₹0.25 · Minimum 100 Credits&lt;/div&gt;
&lt;input id=&quot;credits&quot; type=&quot;number&quot; min=&quot;100&quot; step=&quot;1&quot; inputmode=&quot;numeric&quot; placeholder=&quot;Enter credits&quot;&gt;
&lt;div class=&quot;error&quot; id=&quot;error&quot;&gt;&lt;/div&gt;
&lt;div class=&quot;total&quot;&gt;&lt;span&gt;Total&lt;/span&gt;&lt;strong id=&quot;total&quot;&gt;₹0.00&lt;/strong&gt;&lt;/div&gt;
&lt;/section&gt;

&lt;section class=&quot;panel&quot;&gt;
&lt;label&gt;Select Payment Method&lt;/label&gt;
&lt;div class=&quot;methods&quot;&gt;
&lt;button class=&quot;method active&quot; data-method=&quot;upi&quot;&gt;
&lt;svg class=&quot;upi-logo&quot; viewBox=&quot;0 0 220 86&quot;&gt;
&lt;rect width=&quot;220&quot; height=&quot;86&quot; fill=&quot;#f4f4f4&quot;/&gt;
&lt;text x=&quot;10&quot; y=&quot;55&quot; font-size=&quot;58&quot; font-weight=&quot;bold&quot; font-style=&quot;italic&quot; fill=&quot;#555&quot;&gt;UPI&lt;/text&gt;
&lt;path d=&quot;M164 13L194 43L164 73L174 43Z&quot; fill=&quot;#f28c18&quot;/&gt;
&lt;path d=&quot;M177 13L207 43L177 73L187 43Z&quot; fill=&quot;#159447&quot;/&gt;
&lt;text x=&quot;110&quot; y=&quot;78&quot; text-anchor=&quot;middle&quot; font-size=&quot;9&quot; fill=&quot;#333&quot;&gt;UNIFIED PAYMENTS INTERFACE&lt;/text&gt;
&lt;/svg&gt;
&lt;b&gt;UPI&lt;/b&gt;&lt;small&gt;UPI Payment&lt;/small&gt;
&lt;/button&gt;

&lt;button class=&quot;method&quot; data-method=&quot;card&quot;&gt;
&lt;svg class=&quot;card-logo&quot; viewBox=&quot;0 0 64 48&quot;&gt;
&lt;rect x=&quot;5&quot; y=&quot;5&quot; width=&quot;54&quot; height=&quot;38&quot; rx=&quot;6&quot; fill=&quot;none&quot; stroke=&quot;white&quot; stroke-width=&quot;4&quot;/&gt;
&lt;path d=&quot;M7 16H57&quot; stroke=&quot;white&quot; stroke-width=&quot;4&quot;/&gt;
&lt;circle cx=&quot;43&quot; cy=&quot;32&quot; r=&quot;4&quot; fill=&quot;#287bff&quot;/&gt;
&lt;circle cx=&quot;51&quot; cy=&quot;32&quot; r=&quot;4&quot; fill=&quot;#29c5ff&quot;/&gt;
&lt;/svg&gt;
&lt;b&gt;Card&lt;/b&gt;&lt;small&gt;Credit / Debit Card&lt;/small&gt;
&lt;/button&gt;
&lt;/div&gt;

&lt;div id=&quot;upiFields&quot;&gt;
&lt;label&gt;UPI ID&lt;/label&gt;
&lt;input id=&quot;upi&quot; placeholder=&quot;example@upi&quot;&gt;
&lt;p class=&quot;hint&quot;&gt;Approve payment in your UPI app. Never share your UPI PIN here.&lt;/p&gt;
&lt;/div&gt;

&lt;div id=&quot;cardFields&quot; class=&quot;hidden&quot;&gt;
&lt;label&gt;Card Number&lt;/label&gt;
&lt;input placeholder=&quot;XXXX XXXX XXXX XXXX&quot; disabled&gt;
&lt;div style=&quot;display:flex;gap:12px&quot;&gt;
&lt;div style=&quot;flex:1&quot;&gt;&lt;label&gt;Expiry Date&lt;/label&gt;&lt;input placeholder=&quot;MM / YY&quot; disabled&gt;&lt;/div&gt;
&lt;div style=&quot;flex:1&quot;&gt;&lt;label&gt;CVV&lt;/label&gt;&lt;input placeholder=&quot;CVV&quot; disabled&gt;&lt;/div&gt;
&lt;/div&gt;
&lt;p class=&quot;hint&quot;&gt;Card details will be entered securely on the payment gateway checkout page.&lt;/p&gt;
&lt;/div&gt;

&lt;button class=&quot;pay&quot; id=&quot;pay&quot; disabled&gt;Continue to Payment&lt;/button&gt;
&lt;div class=&quot;status&quot; id=&quot;status&quot;&gt;&lt;/div&gt;
&lt;/section&gt;
&lt;p class=&quot;hint&quot;&gt;Secure Payment Preview · Real payment gateway integration required.&lt;/p&gt;
&lt;/main&gt;

&lt;script&gt;
const credits=document.getElementById(&#x27;credits&#x27;);
const total=document.getElementById(&#x27;total&#x27;);
const error=document.getElementById(&#x27;error&#x27;);
const pay=document.getElementById(&#x27;pay&#x27;);
const status=document.getElementById(&#x27;status&#x27;);
let method=&#x27;upi&#x27;;

function calculate(){
 const raw=credits.value.trim();
 const n=Number(raw);
 const valid=raw!==&#x27;&#x27; &amp;&amp; Number.isInteger(n) &amp;&amp; n&gt;=100;
 total.textContent=valid?&#x27;₹&#x27;+(n*.25).toFixed(2):&#x27;₹0.00&#x27;;
 error.textContent=raw!==&#x27;&#x27;&amp;&amp;!valid?&#x27;Minimum 100 whole credits are required.&#x27;:&#x27;&#x27;;
 pay.disabled=!valid;
 return valid;
}
credits.addEventListener(&#x27;input&#x27;,calculate);

document.querySelectorAll(&#x27;.method&#x27;).forEach(btn=&gt;{
 btn.addEventListener(&#x27;click&#x27;,()=&gt;{
  method=btn.dataset.method;
  document.querySelectorAll(&#x27;.method&#x27;).forEach(b=&gt;b.classList.toggle(&#x27;active&#x27;,b===btn));
  document.getElementById(&#x27;upiFields&#x27;).classList.toggle(&#x27;hidden&#x27;,method!==&#x27;upi&#x27;);
  document.getElementById(&#x27;cardFields&#x27;).classList.toggle(&#x27;hidden&#x27;,method!==&#x27;card&#x27;);
  status.style.display=&#x27;none&#x27;;
 });
});

pay.addEventListener(&#x27;click&#x27;,()=&gt;{
 if(!calculate())return;
 if(method===&#x27;upi&#x27;){
  const id=document.getElementById(&#x27;upi&#x27;).value.trim();
  status.textContent=/^[\w.-]{2,256}@[A-Za-z]{2,64}$/.test(id)
   ?&#x27;Demo: UPI gateway integration is required. No payment has been made.&#x27;
   :&#x27;Please enter a valid UPI ID.&#x27;;
 }else{
  status.textContent=&#x27;Demo: Secure card gateway integration is required. No payment has been made.&#x27;;
 }
 status.style.display=&#x27;block&#x27;;
});
calculate();
&lt;/script&gt;
&lt;/body&gt;
&lt;/html&gt;
"></iframe></main>

<!-- Delete the account: Yes or No -->
<main id="delacc" hidden>
  <div class="ptop"><button class="back" type="button" data-go="settings" aria-label="वापस">←</button><h1 class="ptitle">अकाउंट डिलीट</h1></div>
  <div class="card">
    <p style="color:var(--bad);font-weight:600;margin:0">क्या आप सच में अपना अकाउंट डिलीट करना चाहते हैं?</p>
    <p class="hint" style="margin:0">इसके बाद आपका अकाउंट, आपकी चैट और आपकी सारी फ़ाइलें मिट जाएँगी। यह वापस नहीं होगा।</p>
    <p id="delErr" class="err" role="alert"></p>
    <div class="row"><button class="btn bad" id="delYes" type="button">हाँ, डिलीट करें</button><button class="btn alt" type="button" data-go="settings">नहीं</button></div>
  </div>
</main>

<!-- Shown when an item is held: share and delete, side by side -->
<div id="actBar" class="actbar" hidden><button class="btn alt" id="actShare" type="button">शेयर</button><button class="btn bad" id="actDelete" type="button">डिलीट</button></div>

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

<!-- The Select model sheet -->
<div id="modelbg" class="sheetbg" hidden></div>
<div id="modelsheet" class="sheet" hidden role="dialog" aria-label="Select model">
  <div class="mhead"><button class="sheetx" id="modelx" type="button" aria-label="Close">✕</button><span>Select model</span></div>
  <div class="mlist" id="coList" role="radiogroup"></div>
  <div id="mList" hidden>
    <div class="mhead"><button class="sheetx" id="mBack" type="button" aria-label="वापस">←</button><span id="mTitle"></span></div>
    <div class="mlist" id="mItems" role="radiogroup"></div>
  </div>
</div>

<!-- The ⋮ panel: opens from the right side. A summary box, then one card per running task. -->
<div id="sumbg" class="drawerbg" hidden></div>
<aside id="sum" class="drawer right" hidden aria-label="चल रहे काम">
  <div class="sheethead"><span>चल रहे काम</span><button class="sheetx" id="sumx" type="button" aria-label="Close">✕</button></div>
  <div id="sumlist" class="sumlist"></div>
</aside>

<!-- Notifications: the list, and one notification with its whole chat and a text-only reply -->
<div id="notebg" class="drawerbg" hidden></div>
<aside id="notepanel" class="drawer right" hidden aria-label="नोटिफिकेशन">
  <div class="sheethead"><span id="notetitle">नोटिफिकेशन</span><button class="sheetx" id="notex" type="button" aria-label="Close">✕</button></div>
  <div id="notelist" class="nlist"></div>
  <div id="notedetail" hidden style="display:grid;gap:10px;overflow-y:auto">
    <button class="btn alt" type="button" id="noteback" style="justify-self:start">← वापस</button>
    <div id="notefull" class="nfull"></div>
    <p class="hint" style="margin:0">इस चैट की पूरी बातचीत:</p>
    <div id="notechat"></div>
    <div id="notereplies"></div>
    <textarea id="nreply" placeholder="जवाब लिखें…" aria-label="Reply"></textarea>
    <p id="nerr" class="err" role="alert"></p>
    <button class="btn" type="button" id="nsend">भेजें</button>
  </div>
</aside>

<!-- Side menu: old chats, and New chat at the bottom -->
<div id="drawerbg" class="drawerbg" hidden></div>
<aside id="drawer" class="drawer" hidden aria-label="Menu">
  <h3>Doerix AI</h3>
  <div class="sec">Chats</div>
  <div id="chatlist"></div>
  <button class="btn" type="button" id="newchat">+ New chat</button>
  <button class="btn alt" type="button" id="settingsbtn" style="margin-top:8px;width:100%;display:flex;align-items:center;justify-content:center;gap:8px"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 1 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 1 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 1 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 1 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 1 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 1 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 1 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 1 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg> सेटिंग</button>
</aside>

<!-- Chat: opens after the account step (created or skipped). Empty until the user types -->
<main id="chat" hidden>
  <div class="chathead">
    <button class="round" type="button" id="menubtn" aria-label="Menu" title="मेन्यू">☰</button>
    <span id="ctitle">Doerix AI</span>
    <button class="round bell" type="button" id="bell" aria-label="Notifications" title="नोटिफिकेशन">🔔<span id="bdot" class="dot" hidden></span></button>
    <button class="round" type="button" id="dots" aria-label="चल रहे काम" title="चल रहे काम">⋮</button>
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

  <p id="credits" class="credbar"></p>
  <form class="composer" id="form">
    <div id="attach"></div>
    <textarea id="text" rows="1" placeholder="Reply to the AI…" autocomplete="off" aria-label="Message"></textarea>
    <div class="tools">
      <button class="round" type="button" id="plus" title="फ़ाइल, फ़ोटो या कैमरा" aria-label="Add">+</button>
      <button class="modelbtn" type="button" id="aichat" aria-haspopup="dialog"><span id="modelname">AI चैट (GPT 5.6 Sol)</span><span aria-hidden="true">⌄</span></button>
      <button class="round mic" type="button" id="mic" title="बोलकर लिखें" aria-label="Speak">🎤</button>
      <button class="round send" type="submit" id="send" title="भेजें" aria-label="Send">↑</button>
    </div>
    <input id="fileAny" type="file" multiple accept="image/*,video/*,text/*,.pdf,.doc,.docx" hidden>
    <input id="filePhoto" type="file" multiple accept="image/*" hidden>
    <input id="fileCam" type="file" accept="image/*" capture="environment" hidden>
  </form>
</main>

<script>
// A random id for this phone (kept in localStorage). Every request carries it, so each user's data stays separate.
let UID = (() => {
  try {
    let u = localStorage.getItem('aib_uid');
    if (!u) { u = (crypto.randomUUID ? crypto.randomUUID() : Date.now() + '-' + Math.random().toString(36).slice(2)); localStorage.setItem('aib_uid', u); }
    return u;
  } catch (e) { return 'anon'; }
})();

// The Firebase settings come from the server (Render environment), not from this file.
let FIREBASE_CONFIG = null;
let cfgReady = null;
function loadConfig() {
  if (!cfgReady) cfgReady = fetch('/api/firebase_config').then(r => r.json())
    .then(j => { FIREBASE_CONFIG = j.config || null; }).catch(() => {});
  return cfgReady;
}
const $ = s => document.querySelector(s);

// The credits this user has left, shown above the chat box
async function loadCredits() {
  try {
    const j = await (await fetch('/api/credits?uid=' + encodeURIComponent(UID))).json();
    const el = $('#credits');
    if (!el) return;
    el.textContent = j.account ? ('बचे हुए क्रेडिट: ' + j.balance) : 'अकाउंट बनाने पर 25 फ़्री क्रेडिट मिलेंगे।';
    el.classList.toggle('ok', !!j.account && j.balance >= 25);
  } catch (e) {}
}
// The bell (notifications) shows only on an empty new chat, not while a chat has messages
function bellView() { $('#bell').hidden = $('#log').children.length > 0; }


const post = (u, b) => fetch(u, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ uid: UID, ...(b || {}) }) });

let chosenAI = 'chat';
let attached = [];
let mobile = '';
let country = '91';
const PAGES = ['phone', 'otp', 'email', 'chat', 'settings', 'account', 'chgemail', 'credits2', 'addcredit', 'stg', 'stglist', 'stgview2', 'delacc'];

// The task this chat page is showing (its id from the server). Every message, question and reply goes to it.
let jobId = null;        // the task on screen now (null = none yet)
let jobRunning = false;  // is that task running now (from the server)
let es = null;           // the chat stream of that task
let workES = null;       // the work stream (Part 9), open only while the ⋮ panel is open
let otpLines = new Map();   // OTP requests shown in the panel

let curId = null;        // the saved chat on this phone (localStorage) for this task
let curMsgs = [];        // the messages of this task
let baseMsgs = [];       // the messages of earlier tasks in the same saved chat
let viewOnly = null;     // id of an old saved chat on screen (not live)
let fresh = false;       // a new chat is on screen: nothing is listened to until a task starts
let cut = 0;             // how many messages of this saved chat came before the current task

function show() {
  const p = PAGES.includes(location.hash.slice(1)) ? location.hash.slice(1) : 'welcome';
  ['welcome', ...PAGES].forEach(n => { $('#' + n).hidden = n !== p; });
  bellView();
  if (p === 'otp') { $('#oerr').textContent = ''; setStatus(''); }
  if (p === 'email') { showEStep(1); eErr(''); }
  if (p === 'chat') loadCredits();
  onSettingsPage(p);
  if (p === 'chat' && !fresh && !viewOnly && !es) { if (!curId) restoreCur(); listen(); }
}
addEventListener('hashchange', show);

// ---- Account: mobile number, notifications, OTP. All can be skipped, and every way goes to the chat ----
$('#pnext').addEventListener('click', () => {
  const v = $('#mobile').value.trim();
  $('#perr').textContent = '';
  if (!v) { $('#perr').textContent = 'मोबाइल नंबर लिखिए।'; return; }
  mobile = v;
  country = $('#country').value || '91';
  location.hash = 'otp';
});
$('#pskip').addEventListener('click', () => { location.hash = 'chat'; });
// The top bar: Sign up and Login both open the Google / Email page (an existing account logs in there)
// ---- Sign in with Google (Firebase Auth). The Gmail decides the account. ----
const FB_SDK = ['https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js',
                'https://www.gstatic.com/firebasejs/10.12.2/firebase-auth-compat.js'];

function loadScript(src) {
  return new Promise((res, rej) => { const s = document.createElement('script'); s.src = src; s.onload = res; s.onerror = rej; document.head.appendChild(s); });
}
async function fbAuth() {
  await loadConfig();
  if (!FIREBASE_CONFIG) throw new Error('config-missing');
  if (!window.firebase) await loadScript(FB_SDK[0]);
  if (!firebase.auth) await loadScript(FB_SDK[1]);
  if (!firebase.apps.length) firebase.initializeApp(FIREBASE_CONFIG);
  return firebase.auth();
}
function setStatus(text, ok) {
  const s = !$('#email').hidden ? $('#estatus') : $('#ostatus');
  s.textContent = text;
  s.style.color = ok ? 'var(--good)' : '';
  s.style.fontWeight = ok ? '600' : '';
}
function fbErrorText(e) {
  const c = (e && e.code) || (e && e.message) || 'unknown';
  const map = {
    'config-missing': 'Render में FIREBASE_API_KEY नहीं पढ़ी गई। नाम और deploy जाँचें।',
    'auth/operation-not-allowed': 'Firebase में Google sign-in चालू नहीं है। Authentication → Sign-in method → Google → Enable करें।',
    'auth/unauthorized-domain': 'यह डोमेन Firebase की Authorized domains में नहीं है। quizsprint.shop जोड़ें।',
    'auth/invalid-api-key': 'API key गलत है। Render में FIREBASE_API_KEY जाँचें।',
    'auth/popup-closed-by-user': 'Google विंडो बंद हो गई। फिर से Continue with Google दबाएँ।',
    'auth/cancelled-popup-request': 'लॉगिन रद्द हुआ। फिर से Continue with Google दबाएँ।',
    'timeout': 'बहुत देर लगी। इंटरनेट जाँचें और फिर कोशिश करें।',
  };
  return map[c] || ('Google लॉगिन नहीं हो सका। कोड: ' + c);
}

// After Google says yes: the server finds or makes the account for this Gmail.
async function finishLogin(user) {
  setStatus('वेरिफिकेशन हो रहा है…');
  const idToken = await user.getIdToken();
  const r = await fetch('/api/account', { method: 'POST', headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ idToken }) });
  const j = await r.json();
  if (!r.ok) throw new Error(j.error || 'verify failed');
  UID = j.uid;
  try { localStorage.setItem('aib_uid', UID); } catch (e) {}
  try { await firebase.auth().signOut(); } catch (e) {}
  setStatus(j.existing
    ? '✓ वेरिफिकेशन हो गया। इस Gmail का पुराना अकाउंट खुल रहा है।'
    : '✓ वेरिफिकेशन हो गया। नया अकाउंट बन गया है।', true);
  setTimeout(() => { location.hash = 'chat'; }, 1500);
}

$('#gbtn').addEventListener('click', async () => {
  $('#oerr').textContent = '';
  setStatus('Google लॉगिन खुल रहा है…');
  try {
    const auth = await fbAuth();
    const provider = new firebase.auth.GoogleAuthProvider();
    provider.setCustomParameters({ prompt: 'select_account' });
    const cred = await auth.signInWithPopup(provider);
    await finishLogin(cred.user);
  } catch (e) {
    if (e && e.code === 'auth/popup-blocked') {
      // The phone blocked the popup: use a full-page Google login instead (finished on the next load)
      try {
        const auth = await fbAuth();
        const provider = new firebase.auth.GoogleAuthProvider();
        provider.setCustomParameters({ prompt: 'select_account' });
        localStorage.setItem('aib_redirect', '1');
        await auth.signInWithRedirect(provider);
        return;
      } catch (_) {}
    }
    setStatus('');
    $('#oerr').textContent = fbErrorText(e);
  }
});

// Back from the full-page Google login: finish the sign-in here
(async () => {
  if (localStorage.getItem('aib_redirect') !== '1') return;
  localStorage.removeItem('aib_redirect');
  try {
    const auth = await fbAuth();
    const res = await auth.getRedirectResult();
    if (res && res.user) { location.hash = 'otp'; await finishLogin(res.user); }
  } catch (e) { location.hash = 'otp'; $('#oerr').textContent = fbErrorText(e); }
})();

$('#oskip').addEventListener('click', () => { location.hash = 'chat'; });

// ---- Email login: an existing email asks for its password; a new email gets a code first, then a password ----
let eAddr = '';
function showEStep(n) { ['estep1', 'estep2', 'estep3', 'estep4'].forEach((id, i) => { $('#' + id).hidden = (i + 1) !== n; }); }
function eErr(t) { $('#eerr').textContent = t || ''; }
function emailErrorText(e) {
  const c = (e && e.code) || (e && e.message) || 'unknown';
  const map = {
    'config-missing': 'Render में FIREBASE_API_KEY नहीं पढ़ी गई। नाम और deploy जाँचें।',
    'auth/wrong-password': 'पासवर्ड गलत है।',
    'auth/invalid-credential': 'पासवर्ड गलत है।',
    'auth/user-not-found': 'इस ईमेल का अकाउंट नहीं मिला।',
    'auth/email-already-in-use': 'इस ईमेल से अकाउंट पहले से है। ऊपर से लॉगिन करें।',
    'auth/weak-password': 'पासवर्ड कमज़ोर है। कम से कम 6 अक्षर लिखें।',
    'auth/invalid-email': 'ईमेल सही नहीं है।',
    'auth/too-many-requests': 'बहुत कोशिशें हो गईं। कुछ देर बाद फिर करें।',
    'auth/operation-not-allowed': 'Firebase में Email/Password चालू नहीं है। Authentication → Sign-in method → Email/Password → Enable करें।',
  };
  return map[c] || ('लॉगिन नहीं हो सका। कोड: ' + c);
}

$('#eback').addEventListener('click', () => { sPending = null; location.hash = 'otp'; });

$('#enext').addEventListener('click', async () => {
  eErr('');
  eAddr = $('#eaddr').value.trim().toLowerCase();
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(eAddr)) { eErr('सही ईमेल लिखें (जैसे name@gmail.com)।'); return; }
  setStatus('जाँच हो रही है… (सर्वर पहली बार जागने में 30 से 60 सेकंड लग सकते हैं)');
  try {
    const j = await (await post('/api/email/exists', { email: eAddr })).json();
    if (j.exists) {
      setStatus('');
      $('#epass_intro').textContent = eAddr + ' का अकाउंट मिल गया। पासवर्ड लिखें।';
      showEStep(2); $('#epass').focus();
    } else {
      const s = await (await post('/api/email/send_otp', { email: eAddr })).json();
      if (!s.ok) { setStatus(''); eErr(s.error); return; }
      showEStep(3); $('#eotp').value = '';
      setStatus(eAddr + ' पर OTP भेजा गया है। 6 अंक लिखें।');
      $('#eotp').focus();
    }
  } catch (e) { setStatus(''); eErr('सर्वर से जवाब नहीं आया। फिर कोशिश करें।'); }
});

$('#elogin').addEventListener('click', async () => {
  eErr('');
  const pass = $('#epass').value;
  if (!pass) { eErr('पासवर्ड लिखें।'); return; }
  setStatus('लॉगिन हो रहा है…');
  try {
    const auth = await fbAuth();
    const cred = await auth.signInWithEmailAndPassword(eAddr, pass);
    await finishLogin(cred.user);
  } catch (e) { setStatus(''); eErr(emailErrorText(e)); }
});

$('#eotp').addEventListener('input', async () => {
  const code = $('#eotp').value.replace(/\D/g, '').slice(0, 6);
  $('#eotp').value = code;
  if (code.length !== 6) return;
  eErr('');
  try {
    const j = await (await post('/api/email/check_otp', { email: eAddr, code })).json();
    if (!j.ok) { eErr(j.error); $('#eotp').value = ''; return; }
    setStatus('');
    showEStep(4); $('#enewpass').focus();
  } catch (e) { eErr('सर्वर से जवाब नहीं आया। फिर कोशिश करें।'); }
});

$('#ecreate').addEventListener('click', async () => {
  eErr('');
  const pass = $('#enewpass').value;
  if (pass.length < 6) { eErr('पासवर्ड कम से कम 6 अक्षर का हो।'); return; }
  setStatus('अकाउंट बन रहा है…');
  try {
    const auth = await fbAuth();
    const cred = await auth.createUserWithEmailAndPassword(eAddr, pass);
    await finishLogin(cred.user);
  } catch (e) { setStatus(''); eErr(emailErrorText(e)); }
});


// ---- Settings: the account, changing the email (OTP), credits, storage (250 MB), deleting ----
const SETTINGS_PAGES = ['settings', 'account', 'chgemail', 'credits2', 'stg', 'stglist', 'stgview2', 'delacc'];
const STG_LABEL = { file: 'फ़ाइलें', image: 'इमेज', video: 'वीडियो' };
const STG_LIMIT_MB = 250;
let stgKind = 'file';
let stgItem = null;
let holdT = null, heldItem = null;

// Every button with data-go opens that page; a row with data-kind opens the list of that kind
document.querySelectorAll('[data-go]').forEach(b => b.addEventListener('click', () => { location.hash = b.dataset.go; }));
document.querySelectorAll('[data-kind]').forEach(b => b.addEventListener('click', () => { stgKind = b.dataset.kind; location.hash = 'stglist'; }));
$('#settingsbtn').addEventListener('click', () => { closeDrawer(); location.hash = 'settings'; });

function onSettingsPage(p) {
  if (p !== 'stglist') hideBar();
  if (p === 'settings') { loadAccount(); loadStgTotal(); }
  if (p === 'account') loadAccount();
  if (p === 'chgemail') resetChangeEmail();
  if (p === 'credits2') loadCredits2();
  if (p === 'stg') loadStg();
  if (p === 'stglist') loadStgList();
  if (p === 'stgview2') loadViewer();
  if (p === 'delacc') $('#delErr').textContent = '';
}

// ---- Add credits: the button opens the page where the way to pay is chosen ----
let creditsFrom = 'credits2';   // where the buy page was opened from
$('#addCreditBtn').addEventListener('click', () => { creditsFrom = 'credits2'; location.hash = 'addcredit'; });
$('#addBack').addEventListener('click', () => { location.hash = creditsFrom; });


async function fetchStorage(kind) {
  return (await fetch('/api/storage?uid=' + encodeURIComponent(UID) + (kind ? '&kind=' + kind : ''))).json();
}

// The name, the email and the first letter (for the picture)
async function loadAccount() {
  try {
    const j = await (await fetch('/api/account?uid=' + encodeURIComponent(UID))).json();
    const name = j.found ? (j.name || '') : '';
    const email = j.found ? (j.email || '') : '';
    const letter = (name || email || '?').charAt(0).toUpperCase();
    $('#setAv').textContent = letter;
    $('#accAv').textContent = letter;
    $('#setName').textContent = name || email;
    $('#accName').textContent = name;
    $('#accEmail').textContent = email;
    if (j.found) $('#setCredits').textContent = String(j.credits);
  } catch (e) {}
}

async function loadStgTotal() {
  try { const j = await fetchStorage(); $('#setStg').textContent = j.total_mb + ' MB'; } catch (e) {}
}

async function loadCredits2() {
  try {
    const j = await (await fetch('/api/credits?uid=' + encodeURIComponent(UID))).json();
    $('#crBig').textContent = j.account ? String(j.balance) : '0';
    $('#crNote').textContent = j.account ? 'क्रेडिट हमेशा पूरी संख्या में दिखते हैं।' : 'अकाउंट बनाने पर 25 फ़्री क्रेडिट मिलेंगे।';
  } catch (e) {}
}

// The storage page: the used part of the 250 MB, and the three kinds with their size
async function loadStg() {
  try {
    const j = await fetchStorage();
    $('#stgUsed').textContent = j.total_mb + ' MB of ' + STG_LIMIT_MB + ' MB used';
    $('#stgBar').style.width = Math.min(100, j.total_mb / STG_LIMIT_MB * 100) + '%';
    ['file', 'image', 'video'].forEach(k => { $('#sz-' + k).textContent = ((j.by_kind[k] || {}).mb || 0) + ' MB ›'; });
    $('#setStg').textContent = j.total_mb + ' MB';
  } catch (e) {}
}

// The list of one kind
async function loadStgList() {
  $('#stglTitle').textContent = STG_LABEL[stgKind];
  const body = $('#stglBody');
  body.innerHTML = '';
  try {
    const j = await fetchStorage(stgKind);
    if (!j.items.length) {
      const p = document.createElement('p'); p.className = 'hint'; p.style.margin = '0';
      p.textContent = 'अभी कोई ' + STG_LABEL[stgKind] + ' नहीं है।';
      body.appendChild(p); return;
    }
    j.items.forEach(it => {
      const row = document.createElement('button');
      row.type = 'button'; row.className = 'srow';
      const t = document.createElement('span'); t.textContent = it.name;
      const s = document.createElement('span'); s.className = 'val'; s.textContent = it.mb + ' MB';
      row.appendChild(t); row.appendChild(s);
      attachHold(row, it);
      row.addEventListener('click', () => {
        if (row.dataset.held === '1') { row.dataset.held = ''; return; }   // it was held: no opening
        stgItem = it; location.hash = 'stgview2';
      });
      body.appendChild(row);
    });
  } catch (e) { body.textContent = 'स्टोरेज नहीं खुला।'; }
}

// One item: an image, a video, a text file, or only its name
async function loadViewer() {
  const it = stgItem;
  if (!it) { location.hash = 'stglist'; return; }
  $('#svTitle').textContent = it.name + ' (' + it.mb + ' MB)';
  const body = $('#svBody');
  body.innerHTML = '';
  const src = '/api/storage/file?uid=' + encodeURIComponent(UID) + '&id=' + encodeURIComponent(it.id);
  if (it.kind === 'image') {
    const img = document.createElement('img'); img.src = src; img.alt = it.name; body.appendChild(img);
  } else if (it.kind === 'video') {
    const v = document.createElement('video'); v.src = src; v.controls = true; body.appendChild(v);
  } else if (/^text\/|json/.test(it.mime)) {
    const pre = document.createElement('pre');
    try { pre.textContent = await (await fetch(src)).text(); } catch (e) { pre.textContent = 'फ़ाइल नहीं खुली।'; }
    body.appendChild(pre);
  } else {
    const p = document.createElement('p'); p.className = 'intro';
    p.textContent = 'यह फ़ाइल यहाँ नहीं दिखाई जा सकती।';
    body.appendChild(p);
  }
}

// Hold an item for 0.6 seconds: the share and delete bar opens
function attachHold(el, it) {
  const start = () => {
    el.dataset.held = '';
    clearTimeout(holdT);
    holdT = setTimeout(() => { el.dataset.held = '1'; heldItem = it; $('#actBar').hidden = false; }, 600);
  };
  const stop = () => clearTimeout(holdT);
  el.addEventListener('pointerdown', start);
  ['pointerup', 'pointerleave', 'pointercancel'].forEach(ev => el.addEventListener(ev, stop));
}
function hideBar() { $('#actBar').hidden = true; heldItem = null; }
document.addEventListener('pointerdown', e => {
  if (!$('#actBar').hidden && !e.target.closest('#actBar')) hideBar();
});
$('#actShare').addEventListener('click', async () => {
  const it = heldItem; hideBar();
  if (!it) return;
  const url = location.origin + '/api/storage/file?uid=' + encodeURIComponent(UID) + '&id=' + encodeURIComponent(it.id);
  if (navigator.share) { try { await navigator.share({ title: it.name, url }); } catch (e) {} }
  else { prompt('यह लिंक शेयर करें:', url); }
});
$('#actDelete').addEventListener('click', async () => {
  const it = heldItem; hideBar();
  if (!it) return;
  await post('/api/storage/delete', { id: it.id });
  loadStgList();
});

// ---- Change the email: the OTP goes to the NEW email, then the email changes ----
let ceTimer = null;
let ceEmail = '';
function resetChangeEmail() {
  clearInterval(ceTimer);
  $('#ceNew').value = ''; $('#ceErr').textContent = '';
  $('#ceOtpBox').hidden = true; $('#ceOtp').value = ''; $('#ceOtpErr').textContent = '';
  $('#ceResend').disabled = true; $('#ceTimer').textContent = '';
}
function ceCountdown(sec) {
  clearInterval(ceTimer);
  $('#ceResend').disabled = true;
  let left = sec;
  const tick = () => {
    if (left <= 0) {
      clearInterval(ceTimer);
      $('#ceTimer').textContent = 'समय खत्म। नया OTP भेजें।';
      $('#ceResend').disabled = false;
      return;
    }
    $('#ceTimer').textContent = 'इतने सेकंड में OTP डालें: ' + left;
    left -= 1;
  };
  tick();
  ceTimer = setInterval(tick, 1000);
}
async function ceSendCode() {
  $('#ceErr').textContent = '';
  const j = await (await post('/api/account/email/send', { email: ceEmail })).json();
  if (!j.ok) { $('#ceErr').textContent = j.error || 'OTP नहीं भेजा जा सका।'; return false; }
  return true;
}
$('#ceSend').addEventListener('click', async () => {
  $('#ceErr').textContent = '';
  const v = $('#ceNew').value.trim().toLowerCase();
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v)) { $('#ceErr').textContent = 'सही ईमेल लिखें (जैसे name@gmail.com)।'; return; }
  ceEmail = v;
  if (!(await ceSendCode())) return;
  $('#ceOtpBox').hidden = false; $('#ceOtp').value = ''; $('#ceOtpErr').textContent = '';
  ceCountdown(60);
  $('#ceOtp').focus();
});
$('#ceResend').addEventListener('click', async () => {
  $('#ceResend').disabled = true;
  if (!(await ceSendCode())) { $('#ceResend').disabled = false; return; }
  $('#ceOtp').value = ''; $('#ceOtpErr').textContent = '';
  ceCountdown(60);
});
$('#ceOtp').addEventListener('input', async () => {
  const code = $('#ceOtp').value.replace(/\D/g, '').slice(0, 6);
  $('#ceOtp').value = code;
  if (code.length !== 6) return;
  $('#ceOtpErr').textContent = '';
  const j = await (await post('/api/account/email/confirm', { email: ceEmail, code })).json();
  if (!j.ok) { $('#ceOtpErr').textContent = j.error || 'OTP गलत है।'; $('#ceOtp').value = ''; return; }
  clearInterval(ceTimer);
  location.hash = 'account';
});

// ---- Delete the account: its login, credits, files and chats are removed ----
$('#delYes').addEventListener('click', async () => {
  $('#delErr').textContent = '';
  const r = await post('/api/account/delete', {});
  const j = await r.json().catch(() => ({}));
  if (!r.ok || !j.ok) { $('#delErr').textContent = j.error || 'डिलीट नहीं हो सका।'; return; }
  try { ['aib_chats', 'aib_cur', 'aib_notes'].forEach(k => localStorage.removeItem(k)); } catch (e) {}
  UID = (crypto.randomUUID ? crypto.randomUUID() : Date.now() + '-' + Math.random().toString(36).slice(2));
  try { localStorage.setItem('aib_uid', UID); } catch (e) {}
  location.hash = '';
});

// ---- Sign up on the first page: name, email, password -> Send OTP -> the OTP line opens with a 1-minute timer -> account ----
let sPending = null;   // { name, email, pass } while the code is being checked
let sTimer = null;

function sFreeze(on) { ['sname', 'semail', 'spass'].forEach(id => { $('#' + id).disabled = on; }); }

// Shows the seconds left to type the OTP (60 at first). At 0 the resend button opens.
function sCountdown(sec) {
  clearInterval(sTimer);
  $('#sresend').disabled = true;
  let left = sec;
  const show = () => {
    if (left <= 0) {
      clearInterval(sTimer);
      $('#stimer').textContent = 'समय खत्म। नया OTP भेजें।';
      $('#sresend').disabled = false;
      return;
    }
    $('#stimer').textContent = 'इतने सेकंड में OTP डालें: ' + left;
    left -= 1;
  };
  show();
  sTimer = setInterval(show, 1000);
}

$('#ssubmit').addEventListener('click', async () => {
  $('#serr').textContent = '';
  const name = $('#sname').value.trim();
  const email = $('#semail').value.trim().toLowerCase();
  const pass = $('#spass').value;
  if (!name) { $('#serr').textContent = 'नाम लिखिए।'; return; }
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) { $('#serr').textContent = 'सही ईमेल लिखें (जैसे name@gmail.com)।'; return; }
  if (pass.length < 6) { $('#serr').textContent = 'पासवर्ड कम से कम 6 अक्षर का हो।'; return; }
  setStatus('OTP भेजा जा रहा है… (सर्वर पहली बार जागने में 30 से 60 सेकंड लग सकते हैं)');
  try {
    const j = await (await post('/api/email/exists', { email })).json();
    if (j.exists) { setStatus(''); $('#serr').textContent = 'इस ईमेल से अकाउंट पहले से है। लॉगिन पेज से लॉगिन करें।'; return; }
    const s = await (await post('/api/email/send_otp', { email })).json();
    if (!s.ok) { setStatus(''); $('#serr').textContent = s.error; return; }
    sPending = { name, email, pass };
    eAddr = email;
    sFreeze(true);
    $('#ssubmit').hidden = true;
    $('#sotpbox').hidden = false;
    $('#sotp').value = '';
    setStatus(email + ' पर OTP भेजा गया है।');
    sCountdown(60);
    $('#sotp').focus();
  } catch (e) { setStatus(''); $('#serr').textContent = 'सर्वर से जवाब नहीं आया। फिर कोशिश करें।'; }
});

// A new code for the same email
$('#sresend').addEventListener('click', async () => {
  if (!sPending) return;
  $('#serr').textContent = '';
  $('#sresend').disabled = true;
  try {
    const s = await (await post('/api/email/send_otp', { email: sPending.email })).json();
    if (!s.ok) { $('#serr').textContent = s.error; $('#sresend').disabled = false; return; }
    $('#sotp').value = '';
    setStatus(sPending.email + ' पर नया OTP भेजा गया है।');
    sCountdown(60);
    $('#sotp').focus();
  } catch (e) { $('#serr').textContent = 'सर्वर से जवाब नहीं आया। फिर कोशिश करें।'; $('#sresend').disabled = false; }
});

// The 6 digits: when all 6 are typed, the code is checked; if right, the account is made
$('#sotp').addEventListener('input', async () => {
  const code = $('#sotp').value.replace(/\D/g, '').slice(0, 6);
  $('#sotp').value = code;
  if (code.length !== 6 || !sPending) return;
  $('#serr').textContent = '';
  try {
    const j = await (await post('/api/email/check_otp', { email: sPending.email, code })).json();
    if (!j.ok) { $('#serr').textContent = j.error; $('#sotp').value = ''; return; }
    clearInterval(sTimer);
    const sp = sPending;
    sPending = null;
    await createSignup(sp);
  } catch (e) { $('#serr').textContent = 'सर्वर से जवाब नहीं आया। फिर कोशिश करें।'; }
});

// The code is right: make the account with the name and password typed on the first page
async function createSignup(sp) {
  setStatus('अकाउंट बन रहा है…');
  try {
    const auth = await fbAuth();
    const cred = await auth.createUserWithEmailAndPassword(sp.email, sp.pass);
    try { await cred.user.updateProfile({ displayName: sp.name }); } catch (e) {}
    await finishLogin(cred.user);
  } catch (e) {
    setStatus('');
    $('#serr').textContent = emailErrorText(e);
    sFreeze(false);
    $('#ssubmit').hidden = false;
    $('#sotpbox').hidden = true;
    clearInterval(sTimer);
  }
}

// ---- The + sheet ----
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

// ---- Model choice in the chat ----
function openModels() { renderCompanies(); $('#modelsheet').hidden = false; $('#modelbg').hidden = false; }
function closeModels() { pickTarget = null; $('#modelsheet').hidden = true; $('#modelbg').hidden = true; }
$('#aichat').addEventListener('click', openModels);
$('#modelbg').addEventListener('click', closeModels);
$('#modelx').addEventListener('click', closeModels);
// ---- The model picker: companies first; tapping one shows its models; the one chosen shows under the company ----
const coChoice = {};   // company id -> the model chosen for it
function coDefault(co) { return coChoice[co.id] || co.models[0][0]; }
function renderCompanies() {
  $('#mList').hidden = true; $('#coList').hidden = false;
  const box = $('#coList'); box.innerHTML = '';
  COMPANIES.forEach(co => {
    const cur = coDefault(co);
    const name = (co.models.find(x => x[0] === cur) || co.models[0])[1];
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'mitem';
    b.innerHTML = '<span><b></b><small></small></span><span aria-hidden="true">›</span>';
    b.querySelector('b').textContent = co.name;
    b.querySelector('small').textContent = name;
    b.addEventListener('click', () => openCompany(co));
    box.appendChild(b);
  });
}
function openCompany(co) {
  $('#coList').hidden = true; $('#mList').hidden = false;
  $('#mTitle').textContent = co.name;
  const box = $('#mItems'); box.innerHTML = '';
  const cur = coDefault(co);
  co.models.forEach(([ai, name]) => {
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'mitem';
    b.setAttribute('role', 'radio'); b.setAttribute('aria-checked', String(ai === cur));
    b.innerHTML = '<span><b></b></span><span class="tick" aria-hidden="true">✓</span>';
    b.querySelector('b').textContent = name;
    b.addEventListener('click', () => pickModel(co, ai, name));
    box.appendChild(b);
  });
}
let pickTarget = null;   // the browser whose model is being chosen (null = the chat's model)
function pickModel(co, ai, name) {
  if (pickTarget) {
    const { t, w } = pickTarget;
    pickTarget = null;
    modelFor.set(t.id, ai);
    w.ai = ai;
    closeModels();
    renderPanel();
    post('/api/job_model', { job: t.id, ai });
    return;
  }
  coChoice[co.id] = ai;
  chosenAI = ai;
  $('#modelname').textContent = name;
  closeModels();
  post('/api/model', { ai: chosenAI });
}
$('#mBack').addEventListener('click', renderCompanies);

// ---- The question box (of the task on screen) ----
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
  // last question: send all answers together, to this task
  askBusy = true; renderAskQ();
  const text = askQs.map((q, i) => q.q + ': ' + answerOf(i)).join('\n');
  await post('/api/reply', { text, job: jobId });
});
$('#askback').addEventListener('click', () => { if (askIdx > 0) { saveAskQ(); askIdx--; renderAskQ(); } });
$('#askskip').addEventListener('click', async () => {
  if (askBusy) return;
  askBusy = true; renderAskQ();
  await post('/api/reply', { text: '(user skipped the questions)', job: jobId });
});

// ---- Saved chats: kept on this phone (localStorage), one record per chat ----
const CHATS_KEY = 'aib_chats';
function loadChats() { try { return JSON.parse(localStorage.getItem(CHATS_KEY) || '[]'); } catch (e) { return []; } }
function saveChats(a) { try { localStorage.setItem(CHATS_KEY, JSON.stringify(a.slice(0, 50))); } catch (e) {} }

// The short name of a chat in the menu: its first question, at most 30 letters
function shortTitle(all) {
  const first = ((all.find(m => m.role === 'user') || all[0]).text || '').split('\n')[0].trim();
  return first.length > 30 ? first.slice(0, 30) + '…' : first;
}

function saveCur() {
  const all = baseMsgs.concat(curMsgs);
  if (!all.length) return;
  if (!curId) curId = String(Date.now());
  const drop = Math.max(0, all.length - 300);
  const chats = loadChats().filter(c => c.id !== curId);
  chats.unshift({ id: curId, title: shortTitle(all), ts: Date.now(), msgs: all.slice(drop), cut: Math.max(0, cut - drop), job: jobId });
  saveChats(chats);
  try { localStorage.setItem('aib_cur', curId); } catch (e) {}
}

// After a reload: go back to the saved chat that was open (its earlier tasks stay)
function restoreCur() {
  let id = '';
  try { id = localStorage.getItem('aib_cur') || ''; } catch (e) {}
  const c = id ? loadChats().find(x => x.id === id) : null;
  if (!c) return;
  curId = id;
  baseMsgs = c.msgs.slice(0, c.cut || 0);
  cut = baseMsgs.length;
  jobId = c.job || null;
}

// ---- Notifications: a notification is made only when a task is finished, or for a "tell me when" request ----
const NOTES_KEY = 'aib_notes';
function loadNotes() { try { return JSON.parse(localStorage.getItem(NOTES_KEY) || '[]'); } catch (e) { return []; } }
function saveNotes(a) { try { localStorage.setItem(NOTES_KEY, JSON.stringify(a.slice(0, 100))); } catch (e) {} }

function addNote(text) {
  text = String(text || '').trim();
  if (!text) return;
  const notes = loadNotes();
  if (notes.some(n => n.text === text && n.chat === curId)) return;
  notes.unshift({ id: String(Date.now()) + Math.random().toString(36).slice(2, 6), chat: curId, job: jobId,
    title: text.split('\n')[0].slice(0, 40), text, ts: Date.now(), read: false, replies: [] });
  saveNotes(notes);
  updateBell();
}

function updateBell() {
  $('#bdot').hidden = !loadNotes().some(n => !n.read);
}

function openNotes() {
  showNoteList();
  $('#notepanel').hidden = false; $('#notebg').hidden = false;
}
function closeNotes() { $('#notepanel').hidden = true; $('#notebg').hidden = true; }

function showNoteList() {
  $('#notetitle').textContent = 'नोटिफिकेशन';
  $('#notedetail').hidden = true;
  $('#notelist').hidden = false;
  const list = $('#notelist');
  list.innerHTML = '';
  const notes = loadNotes();
  if (!notes.length) {
    const p = document.createElement('p'); p.className = 'hint';
    p.textContent = 'अभी कोई नोटिफिकेशन नहीं है।';
    list.appendChild(p); return;
  }
  notes.forEach(n => {
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'nitem' + (n.read ? '' : ' unread');
    const t = document.createElement('span'); t.className = 'ctitle'; t.textContent = n.title || 'संदेश';
    const d = document.createElement('span'); d.className = 'ntime';
    d.textContent = new Date(n.ts).toLocaleDateString('hi-IN', { day: 'numeric', month: 'short' });
    b.appendChild(t); b.appendChild(d);
    b.addEventListener('click', () => openNote(n.id));
    list.appendChild(b);
  });
}

// One notification: its text, the whole chat it came from (with this message highlighted), and a text-only reply
let openNoteId = null;
function openNote(id) {
  const notes = loadNotes();
  const n = notes.find(x => x.id === id);
  if (!n) return;
  n.read = true; saveNotes(notes); updateBell();
  openNoteId = id;
  $('#notetitle').textContent = n.title || 'नोटिफिकेशन';
  $('#notelist').hidden = true;
  $('#notedetail').hidden = false;
  $('#notefull').textContent = n.text;
  const box = $('#notechat');
  box.innerHTML = '';
  const c = n.chat ? loadChats().find(x => x.id === n.chat) : null;
  if (!c) {
    const p = document.createElement('p'); p.className = 'hint';
    p.textContent = 'इस नोटिफिकेशन की पूरी चैट इस फ़ोन में नहीं मिली।';
    box.appendChild(p);
  } else {
    let hl = null;
    c.msgs.forEach(m => {
      const d = document.createElement('div');
      d.className = 'msg ' + m.role;
      d.textContent = m.text;
      if (!hl && m.role === 'ai' && m.text === n.text) { d.classList.add('hl'); hl = d; }
      box.appendChild(d);
    });
    if (hl) box.scrollTop = Math.max(0, hl.offsetTop - box.offsetTop - 20);
    else box.scrollTop = box.scrollHeight;
  }
  const rs = $('#notereplies');
  rs.innerHTML = '';
  (n.replies || []).forEach(r => {
    const d = document.createElement('div'); d.className = 'nreply'; d.textContent = r.text;
    rs.appendChild(d);
  });
  $('#nreply').value = '';
  $('#nerr').textContent = '';
}

// A reply to a notification: only text. It goes to the task of that chat.
async function sendNoteReply() {
  const t = $('#nreply').value.trim();
  $('#nerr').textContent = '';
  if (!t) { $('#nerr').textContent = 'पहले कुछ लिखिए।'; return; }
  const notes = loadNotes();
  const n = notes.find(x => x.id === openNoteId);
  const job = (n && n.job) || jobId;
  const r = await post('/api/reply', { text: t, files: [], job });
  if (!r.ok) { $('#nerr').textContent = 'भेजा नहीं जा सका।'; return; }
  if (n) { (n.replies = n.replies || []).push({ text: t, ts: Date.now() }); saveNotes(notes); openNote(n.id); }
  addLocal('user', t);
}

// Shows a notice only on the screen (not saved)
function addLocal(role, text) {
  const d = document.createElement('div');
  d.className = 'msg ' + role; d.textContent = text;
  $('#log').appendChild(d); $('#log').scrollTop = $('#log').scrollHeight;
  bellView();
}
function renderMsgs(list) {
  $('#log').innerHTML = '';
  list.forEach(m => addLocal(m.role, m.text));
}

// The chat stream of the task on screen (/api/events?job=ID)
function listen() {
  if (es) es.close();
  if (!jobId) { es = null; return; }
  es = new EventSource('/api/events?job=' + encodeURIComponent(jobId));
  es.onopen = () => { curMsgs = []; renderMsgs(baseMsgs); };
  es.onmessage = e => {
    const m = JSON.parse(e.data);
    if (m.role === 'state') {
      jobRunning = !!m.running;
      showAsk(m.ask || null);
      return;
    }
    const isDone = m.role === 'done';          // a finished task: shown as the AI's message, and it makes a notification
    const role = isDone ? 'ai' : m.role;
    curMsgs.push({ role, text: m.text });
    addLocal(role, m.text);
    saveCur();
    if (isDone) addNote(m.text);
  };
}

// ---- The ⋮ panel: a summary box on top, then one card per running task. ----
// tasks: task id -> { id, name, asked_at, websites: Map(host -> {host, ai, done}), otps: Map(id -> line) }
const tasks = new Map();
const modelFor = new Map();   // task id -> the model picked in the panel
let runningIds = new Set();   // task ids that are still running (from /api/jobs)
let jobInfo = new Map();      // task id -> {name, asked_at} (from /api/jobs)
let maxSlots = 5;             // how many tasks the server can run at once (from /api/jobs)
let openPick = null;          // key (task id + host) of the website whose model menu is open (null = closed)
let panelTimer = null;
let openedAt = 0;             // when the panel was opened

async function loadRunning() {
  try {
    const r = await fetch('/api/jobs?uid=' + encodeURIComponent(UID));
    const j = await r.json();
    runningIds = new Set((j.jobs || []).map(x => x.id));
    jobInfo = new Map((j.jobs || []).map(x => [x.id, { name: x.name, asked_at: x.asked_at }]));
    if (j.max) maxSlots = j.max;
  } catch (e) { runningIds = new Set(); }
  return runningIds.size;
}

function taskOf(id) {
  if (!tasks.has(id)) tasks.set(id, { id, name: '', asked_at: 0, websites: new Map(), otps: new Map() });
  return tasks.get(id);
}

// The name and the time of a task, from the server (or from a Part 9 line that carries them)
function fillInfo(t) {
  const info = jobInfo.get(t.id);
  if (info) { t.name = info.name || t.name; t.asked_at = info.asked_at || t.asked_at; }
}

// The time the user asked for the task, as "3:16 PM"
function timeText(ms) {
  if (!ms) return '';
  return new Date(ms).toLocaleTimeString('en-IN', { hour: 'numeric', minute: '2-digit', hour12: true });
}

function hostOf(u) {
  try { return new URL(u).hostname; } catch (e) { return String(u || ''); }
}

const COMPANIES = [
  { id: 'chatgpt', name: 'ChatGPT', models: [['chat', 'GPT 5.6 Sol'], ['gpt-6-3-astra', 'GPT-6.3 Astra'], ['gpt-6-2-sol', 'GPT-6.2 Sol'], ['gpt-6-1-terra', 'GPT-6.1 Terra'], ['gpt-6-luna', 'GPT-6 Luna'], ['gpt-6-2-astra', 'GPT-6.2 Astra']] },
  { id: 'claude', name: 'Claude', models: [['claude', 'Haiku 5.5'], ['claude-opus-5-5', 'Claude Opus 5.5'], ['claude-sonnet-5-5', 'Claude Sonnet 5.5'], ['claude-fable-5-2', 'Claude Fable 5.2'], ['claude-mythos-5-2', 'Claude Mythos 5.2']] },
  { id: 'deepseek', name: 'DeepSeek', models: [['deepseek-v4-flash', 'DeepSeek V4.1 Flash'], ['deepseek-v4-flash-1214', 'DeepSeek V4.1 Flash 1214'], ['deepseek-v4-pro', 'DeepSeek V4 Pro']] },
  { id: 'gemini', name: 'Gemini (Google)', models: [['gemini-4-argon', 'Gemini 4 Argon'], ['gemini-4-carbon', 'Gemini 4 Carbon'], ['gemini-4-hydrogen', 'Gemini 4 Hydrogen'], ['gemini-4-neon', 'Gemini 4 Neon'], ['gemini-3.8-flash', 'Gemini 3.8 Flash'], ['gemini-3.1-pro', 'Gemini 3.1 Pro']] },
  { id: 'perplexity', name: 'Perplexity AI', models: [['perplexity-sonar', 'Perplexity Sonar'], ['perplexity-sonar-pro', 'Perplexity Sonar Pro'], ['perplexity-sonar-reasoning-pro', 'Perplexity Sonar Reasoning Pro'], ['perplexity-sonar-deep-research', 'Perplexity Sonar Deep Research']] },
  { id: 'llama', name: 'Llama (Meta)', models: [['llama-3-2-1b-instruct', 'Llama 3.2 1B Instruct'], ['llama-3-1-8b-instruct', 'Llama 3.1 8B Instruct']] },
  { id: 'grok', name: 'Grok (xAI)', models: [['grok-4-7', 'Grok 4.7'], ['grok-4-6', 'Grok 4.6'], ['grok-4-5', 'Grok 4.5'], ['grok-4-1-fast', 'Grok 4.1 Fast']] },
];
const MODEL_LIST = COMPANIES.flatMap(c => c.models);
function modelName(ai) {
  const f = MODEL_LIST.find(x => x[0] === ai);
  return f ? f[1] : 'Haiku 5.5';
}

// A website line from Part 9 (kind "site", or "complete" when it is finished)
function addWebsite(m) {
  const host = hostOf(m.where);
  if (!host) return;
  const t = taskOf(m.job);
  if (m.name) t.name = m.name;
  if (m.asked_at) t.asked_at = m.asked_at;
  if (!t.websites.has(host)) t.websites.set(host, { host, ai: m.ai || 'claude', done: false });
  if (m.kind === 'complete') t.websites.get(host).done = true;
}

// Which tick a website gets: green = finished, yellow = work running now, blue = open in the browser.
function tickOf(t, w) {
  if (w.done) return 'green';
  if (runningIds.has(t.id)) return 'yellow';
  return 'blue';
}

// The summary box: how many websites are open now, how many tasks can run, and what each tick means.
function summaryBox() {
  let open = 0;
  tasks.forEach(t => { open += t.websites.size; });

  const box = document.createElement('div');
  box.className = 'psum';

  const l1 = document.createElement('div'); l1.className = 'pline';
  const a = document.createElement('span'); a.textContent = 'कुल ब्राउज़र पर खुले वेबसाइट';
  const av = document.createElement('span'); av.textContent = String(open);
  l1.appendChild(a); l1.appendChild(av);
  box.appendChild(l1);

  const l2 = document.createElement('div'); l2.className = 'pline';
  const b = document.createElement('span'); b.textContent = 'कुल खुल सकते हैं';
  const bv = document.createElement('span'); bv.textContent = String(maxSlots);
  l2.appendChild(b); l2.appendChild(bv);
  box.appendChild(l2);

  const legend = document.createElement('div'); legend.className = 'legend';
  [
    ['blue', 'नीला ✓: वेबसाइट ब्राउज़र में खुला है'],
    ['yellow', 'पीला ✓: इस वेबसाइट पर अभी काम चल रहा है'],
    ['green', 'हरा ✓: काम पूरा हो गया (कंप्लीट)'],
    [null, 'बिना टिक: वेबसाइट बंद है'],
  ].forEach(([cls, text]) => {
    const row = document.createElement('div'); row.className = 'lrow';
    if (cls) {
      const tk = document.createElement('span'); tk.className = 'wtick ' + cls; tk.textContent = '✓';
      row.appendChild(tk);
    }
    const s = document.createElement('span'); s.textContent = text;
    row.appendChild(s);
    legend.appendChild(row);
  });
  box.appendChild(legend);
  return box;
}

function renderPanel() {
  const list = $('#sumlist');
  list.innerHTML = '';
  list.appendChild(summaryBox());
  tasks.forEach(t => fillInfo(t));
  const cards = [...tasks.values()].filter(t => runningIds.has(t.id) || t.websites.size || t.otps.size);
  if (!cards.length) {
    const p = document.createElement('p'); p.className = 'hint';
    p.textContent = 'अभी कोई काम नहीं चल रहा।';
    list.appendChild(p);
    return;
  }
  cards.forEach(t => list.appendChild(taskCard(t)));
}

function taskCard(t) {
  const card = document.createElement('div');
  card.className = 'tcard';
  const running = runningIds.has(t.id);

  const head = document.createElement('div');
  head.className = 'thead';

  const row = document.createElement('div'); row.className = 'trow';
  const name = document.createElement('span'); name.className = 'tname';
  name.textContent = t.name || (running ? 'काम चल रहा है' : 'काम खत्म हो चुका है');
  row.appendChild(name);
  if (t.asked_at) {
    const when = document.createElement('span'); when.className = 'ttime';
    when.textContent = timeText(t.asked_at);
    row.appendChild(when);
  }
  if (running) {
    const stop = document.createElement('button');
    stop.type = 'button'; stop.className = 'tstop'; stop.textContent = '■ रोकें';
    stop.addEventListener('click', async () => {
      await post('/api/stop', { job: t.id });
      openPick = null;
      await loadRunning();
      renderPanel();
    });
    row.appendChild(stop);
  }
  head.appendChild(row);

  const sub = document.createElement('div'); sub.className = 'tsub';
  sub.textContent = running ? 'काम चल रहा है' : 'काम खत्म हो चुका है';
  head.appendChild(sub);
  card.appendChild(head);

  if (!t.websites.size) {
    const p = document.createElement('p'); p.className = 'aimsg';
    p.textContent = 'अभी कोई वेबसाइट नहीं खुला है।';
    card.appendChild(p);
  }
  t.websites.forEach(w => card.appendChild(websiteRow(t, w, running)));

  t.otps.forEach(x => card.appendChild(otpBox(t, x)));
  return card;
}

function websiteRow(t, w, running) {
  const row = document.createElement('div');
  row.className = 'wrow';

  const top = document.createElement('div');
  top.className = 'wtop2';

  const left = document.createElement('div'); left.className = 'wleft';
  const kind = tickOf(t, w);
  const tk = document.createElement('span');
  tk.className = 'wtick ' + kind;
  tk.textContent = '✓';
  tk.setAttribute('aria-label', kind === 'green' ? 'कंप्लीट' : kind === 'yellow' ? 'काम चल रहा है' : 'वेबसाइट खुला है');
  const name = document.createElement('span'); name.className = 'wname';
  name.textContent = w.host;
  left.appendChild(tk); left.appendChild(name);

  const state = document.createElement('span');
  if (w.done) {
    state.className = 'wstate wdone';
    state.textContent = '✓ कंप्लीट';
  } else if (running) {
    state.className = 'wstate';
    const spin = document.createElement('span'); spin.className = 'spin';
    const s = document.createElement('span'); s.textContent = 'चल रहा है';
    state.appendChild(spin); state.appendChild(s);
  } else {
    state.className = 'wstate';
    state.textContent = 'खुला है';
  }
  top.appendChild(left); top.appendChild(state);
  row.appendChild(top);

  row.appendChild(modelRow(t, w));
  return row;
}

function modelRow(t, w) {
  // The same picker as the chat: company first, then its models. The choice is only for this browser.
  const cur = modelFor.get(t.id) || w.ai;
  const wrap = document.createElement('div');
  wrap.className = 'smodel';
  const pick = document.createElement('button');
  pick.type = 'button';
  pick.className = 'mpick';
  // the company's name on top, the model's name below it
  const co = COMPANIES.find(c => c.models.some(x => x[0] === cur));
  const label = document.createElement('span'); label.style.cssText = 'display:grid;text-align:left';
  const coName = document.createElement('b'); coName.style.fontWeight = '600'; coName.textContent = co ? co.name : '';
  const modelTxt = document.createElement('small'); modelTxt.style.color = 'var(--muted)'; modelTxt.textContent = modelName(cur);
  label.appendChild(coName); label.appendChild(modelTxt);
  const arrow = document.createElement('span'); arrow.textContent = '▾';
  pick.appendChild(label); pick.appendChild(arrow);
  pick.addEventListener('click', () => { pickTarget = { t, w }; openModels(); });
  wrap.appendChild(pick);
  return wrap;
}

function otpBox(t, x) {
  const card = document.createElement('div');
  card.className = 'wrow';
  const head = document.createElement('div');
  head.className = 'wname';
  head.textContent = '🔐 ' + x.text;
  card.appendChild(head);

  const box = document.createElement('div');
  box.className = 'otpbox';
  const inp = document.createElement('input');
  inp.type = 'text'; inp.inputMode = 'numeric'; inp.maxLength = 6; inp.placeholder = 'OTP';
  const go = document.createElement('button');
  go.type = 'button'; go.className = 'btn'; go.textContent = 'भेजें';
  go.addEventListener('click', async () => {
    const r = await post('/api/job_otp', { job: t.id, code: inp.value.trim() });
    if (r.ok) { t.otps.delete(x.id); renderPanel(); }
  });
  box.appendChild(inp); box.appendChild(go);
  card.appendChild(box);
  return card;
}

// The ⋮ button: opens the panel only when a task is running. It then listens to Part 9.
async function openSummary() {
  const running = await loadRunning();
  if (!running) return;
  closeSummary();
  openedAt = Date.now();
  tasks.clear(); openPick = null;
  $('#sum').hidden = false; $('#sumbg').hidden = false;
  renderPanel();
  workES = new EventSource('/api/work');
  workES.onopen = () => { tasks.clear(); renderPanel(); };
  workES.onmessage = e => {
    const m = JSON.parse(e.data);
    if (m.role !== 'work' || m.uid !== UID) return;
    if (m.ts < openedAt && !runningIds.has(m.job)) return;   // an old line of a task that is already finished
    if (m.kind === 'site' || m.kind === 'complete') addWebsite(m);
    else if (m.kind === 'otp') taskOf(m.job).otps.set(m.id, m);
    renderPanel();
  };
  panelTimer = setInterval(async () => {                    // keeps the state and the ticks up to date
    await loadRunning();
    renderPanel();
  }, 2000);
}

function closeSummary() {
  if (workES) { workES.close(); workES = null; }
  if (panelTimer) { clearInterval(panelTimer); panelTimer = null; }
  tasks.clear(); openPick = null;
  $('#sum').hidden = true; $('#sumbg').hidden = true;
}

// Tapping anywhere in the panel outside the model menu closes the model menu
$('#sum').addEventListener('click', e => {
  if (openPick && !e.target.closest('.smodel')) { openPick = null; renderPanel(); }
});

function stopListening() {
  if (es) { es.close(); es = null; }
  jobRunning = false; showAsk(null);
}

// ---- Side menu ----
function openDrawer() { renderChatList(); $('#drawer').hidden = false; $('#drawerbg').hidden = false; }
function closeDrawer() { $('#drawer').hidden = true; $('#drawerbg').hidden = true; }
$('#menubtn').addEventListener('click', openDrawer);
$('#drawerbg').addEventListener('click', closeDrawer);

function renderChatList() {
  const list = $('#chatlist');
  list.innerHTML = '';
  const chats = loadChats();
  if (!chats.length) {
    const p = document.createElement('p'); p.className = 'hint';
    p.textContent = 'अभी कोई पुराना चैट नहीं है।';
    list.appendChild(p); return;
  }
  chats.forEach(c => {
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'chatitem';
    const t = document.createElement('span'); t.className = 'ctitle'; t.textContent = c.title || 'चैट';
    const d = document.createElement('span'); d.className = 'cdate';
    d.textContent = new Date(c.ts).toLocaleDateString('hi-IN', { day: 'numeric', month: 'short' });
    b.appendChild(t); b.appendChild(d);
    b.addEventListener('click', () => viewChat(c.id));
    list.appendChild(b);
  });
}

// An old saved chat: shows its messages. Writing in it starts a new task (the old chat stays as it was).
function viewChat(id) {
  const c = loadChats().find(x => x.id === id);
  if (!c) return;
  stopListening();
  viewOnly = id; fresh = true; curId = null; curMsgs = []; baseMsgs = []; cut = 0; jobId = null;
  $('#ctitle').textContent = c.title || 'चैट';
  renderMsgs(c.msgs);
  closeDrawer();
}

// A new chat: an empty screen. The server's old messages are not shown.
function newChat() {
  stopListening();
  viewOnly = null; fresh = true; curId = null; curMsgs = []; baseMsgs = []; cut = 0; jobId = null;
  try { localStorage.setItem('aib_cur', ''); } catch (e) {}
  $('#ctitle').textContent = 'Doerix AI';
  $('#log').innerHTML = '';
  bellView();
  closeDrawer();
  location.hash = 'chat';
}
$('#newchat').addEventListener('click', newChat);
$('#bell').addEventListener('click', openNotes);
$('#notebg').addEventListener('click', closeNotes);
$('#notex').addEventListener('click', closeNotes);
$('#noteback').addEventListener('click', showNoteList);
$('#nsend').addEventListener('click', sendNoteReply);
updateBell();

// ---- Sending from the chat box ----
// A reply while the task on screen waits for an answer, or a new task when nothing runs.
// A website address is taken from the text (for Claude one is needed; for the chat AI it is optional).
function taskStarted(newJob, target) {
  $('#text').value = '';
  jobId = newJob;
  curId = target.curId; baseMsgs = target.baseMsgs; curMsgs = []; cut = baseMsgs.length;
  viewOnly = null; fresh = false;
  const c = curId ? loadChats().find(x => x.id === curId) : null;
  $('#ctitle').textContent = c ? (c.title || 'चैट') : 'Doerix AI';
  showAsk(null);
  listen();
}

$('#form').addEventListener('submit', async e => {
  e.preventDefault();
  const t = $('#text').value.trim();
  if (!t && !attached.length) return;
  if (jobRunning && jobId) {
    const ids = attached.map(a => a.id);
    attached = []; showAttached();
    $('#text').value = '';
    const rr = await post('/api/reply', { text: t, files: ids, job: jobId });
    if (!rr.ok) { const jj = await rr.json().catch(() => ({})); addLocal('ai', jj.error || 'संदेश नहीं भेजा जा सका।'); }
    return;
  }
  if (!t) { addLocal('ai', 'पहले बताइए क्या करवाना है।'); return; }
  const found = (t.match(/https?:\/\/[^\s]+/) || [''])[0];
  let target = { curId, baseMsgs: baseMsgs.concat(curMsgs) };
  if (viewOnly) {
    const c = loadChats().find(x => x.id === viewOnly);
    target = { curId: viewOnly, baseMsgs: c ? c.msgs.slice() : [] };
  } else if (fresh) {
    target = { curId: null, baseMsgs: [] };
  }
  const r = await post('/api/task', { url: found, task: t, how: '', step_by_step: false, steps: '',
    browser: 'playwright', ai: chosenAI });
  const j = await r.json();
  if (r.ok) taskStarted(j.job, target);
  else addLocal('ai', j.error || 'Could not start.');
});
$('#text').addEventListener('keydown', e => {
  if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); $('#form').requestSubmit(); }
});

$('#dots').addEventListener('click', openSummary);
$('#sumbg').addEventListener('click', closeSummary);
$('#sumx').addEventListener('click', closeSummary);

// ---- Voice ----
const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
if (!SR) { $('#mic').hidden =
