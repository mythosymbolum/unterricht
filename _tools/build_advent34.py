"""Adventstagebuch Klasse 3/4 (WEGS): Hub + 6 Mini-Präsentationen.
Aufruf: python3 _tools/build_advent34.py  →  wegs/kl34-advent/<tag>/index.html"""
import base64, html, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import illus as I
from illus import INK, RED, GOLD, BLUE, GREEN, VIOLET, WOOD, LIGHTWOOD, STONE

OUT = os.path.join(ROOT, "wegs", "kl34-advent")
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()
F = os.path.join(HERE, "fonts")
FONTS = (f'@font-face{{font-family:CR;src:url(data:font/ttf;base64,{b64(F+"/ComicRelief-Regular.ttf")}) format("truetype")}}'
         f'@font-face{{font-family:CR;src:url(data:font/ttf;base64,{b64(F+"/ComicRelief-Bold.ttf")}) format("truetype");font-weight:700}}')

CSS = """
:root{--ink:#2d2a26;--muted:#5d554c;--paper:#fbf6ec;--card:#fffdf8;--line:#2d2a26;--red:#c8553d;--gold:#e0a526;--blue:#3d6e9e;--ok:#3f7a3a;--okbg:#e3f0dc;--bad:#b0432f;--badbg:#f8e1da;--vio:#7a5c99}
*{box-sizing:border-box}html,body{margin:0}
body{font-family:CR,"Comic Sans MS",sans-serif;color:var(--ink);background:var(--paper);background-image:radial-gradient(#efe4cf 1px,transparent 1px);background-size:22px 22px;font-size:20px;line-height:1.5;-webkit-text-size-adjust:100%}
header{position:sticky;top:0;z-index:5;background:#f3e6cc;border-bottom:3px solid var(--ink);padding:10px 16px}
.top{max-width:900px;margin:0 auto;display:flex;align-items:center;gap:12px}
.top b{font-size:19px}.top small{display:block;font-size:13px;color:var(--muted)}
.dots{margin-left:auto;display:flex;gap:6px}.dots i{width:13px;height:13px;border-radius:50%;border:2px solid var(--ink);background:#fff}.dots i.on{background:var(--gold)}.dots i.done{background:var(--ink)}
main{max-width:900px;margin:0 auto;padding:18px 14px 110px}
.slide{display:none;background:var(--card);border:3px solid var(--ink);border-radius:20px;box-shadow:5px 5px 0 var(--ink);padding:20px 22px}.slide.on{display:block}
h1{font-size:clamp(30px,6vw,44px);line-height:1.1;margin:4px 0 10px}h2{font-size:clamp(25px,4.6vw,32px);line-height:1.15;margin:0 0 12px}
.kick{font-size:14px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--red)}
.ill{display:block;width:100%;max-width:420px;margin:6px auto}.ill.sm{max-width:260px}
.two{display:flex;gap:18px;align-items:center;flex-wrap:wrap}.two>*{flex:1 1 280px}
.box{background:#fbf3df;border:2px dashed var(--gold);border-radius:14px;padding:12px 16px;margin:12px 0}
.bible{font-style:italic;border-left:5px solid var(--gold);padding:4px 0 4px 14px;margin:10px 0}
.legend{font-size:15px;color:var(--muted)}
button{font:inherit;font-weight:700;cursor:pointer;border:3px solid var(--ink);border-radius:14px;background:#fff;color:var(--ink);padding:10px 16px;font-size:18px;touch-action:manipulation}
button:active{transform:translate(2px,2px)}
.main{background:var(--ink);color:#fff}
.speak{display:inline-flex;align-items:center;gap:8px;font-size:16px;padding:6px 14px;border-radius:999px;margin:4px 0 8px}
.speak svg{width:20px;height:20px}.speak.on{background:var(--gold)}
.reading{background:#fff1bf;border-radius:8px;box-shadow:0 0 0 6px #fff1bf}
.q{margin:16px 0;padding-top:12px;border-top:2px dashed #d8cbb2}.q:first-of-type{border-top:0;padding-top:0}
.q p{margin:0 0 8px;font-weight:700}
.opts{display:flex;flex-wrap:wrap;gap:10px}
.opts button.r,.chips button.r{background:var(--okbg);border-color:var(--ok);color:var(--ok)}
.opts button.w,.chips button.w{background:var(--badbg);border-color:var(--bad);color:var(--bad)}
.fb{margin-top:8px;font-size:17px;min-height:1px}.fb.ok{color:var(--ok)}.fb.bad{color:var(--bad)}
.slots{display:flex;flex-direction:column;gap:8px;margin:10px 0}
.slot{min-height:52px;border:3px dashed #b9a988;border-radius:12px;padding:10px 12px;display:flex;gap:10px;align-items:center;background:#fff}
.slot b{flex:none;width:32px;height:32px;border-radius:50%;background:var(--gold);display:flex;align-items:center;justify-content:center}
.slot.r{border-style:solid;border-color:var(--ok);background:var(--okbg)}.slot.w{border-style:solid;border-color:var(--bad);background:var(--badbg)}
.pool{display:flex;flex-direction:column;gap:8px}.pool button{text-align:left;font-weight:400}.pool button.used{visibility:hidden}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin:10px 0}.chips button{font-weight:400}.chips button.sel{background:#f3e6cc;outline:3px solid var(--gold)}
.row{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px;align-items:center}
.gap{display:inline-block;min-width:110px;border-bottom:3px solid var(--ink);text-align:center;font-weight:700;color:var(--blue)}
.end{text-align:center}.stars{display:flex;justify-content:center;gap:8px;margin:10px 0}.stars svg{width:54px;height:54px}
.diary{display:flex;gap:14px;align-items:center;background:#fff;border:3px solid var(--ink);border-radius:16px;padding:12px 16px;text-align:left;margin-top:14px}
.diary svg{width:56px;height:56px;flex:none}
nav{position:fixed;left:0;right:0;bottom:0;background:#f3e6cc;border-top:3px solid var(--ink);padding:10px 14px}
nav div{max-width:900px;margin:0 auto;display:flex;justify-content:space-between;gap:10px}
nav button{min-width:130px}nav button:disabled{opacity:.35}
a.back{color:var(--blue);font-size:16px}
"""

JS = r"""
const S=[...document.querySelectorAll('.slide')],D=document.querySelector('.dots');let cur=0;
S.forEach(()=>D.appendChild(document.createElement('i')));
function show(n){cur=Math.max(0,Math.min(S.length-1,n));S.forEach((s,i)=>s.classList.toggle('on',i===cur));
[...D.children].forEach((d,i)=>{d.className=i===cur?'on':(i<cur?'done':'')});
document.getElementById('prev').disabled=cur===0;const nx=document.getElementById('next');nx.textContent=cur===S.length-1?'Nochmal':'Weiter ›';
if(cur===S.length-1)fin();window.scrollTo(0,0);stopSpeak&&stopSpeak();}
document.getElementById('prev').onclick=()=>show(cur-1);
document.getElementById('next').onclick=()=>cur===S.length-1?location.reload():show(cur+1);
let pts=0,max=0;const got=new Set();
function point(id,ok){if(!got.has(id)){got.add(id);if(ok)pts++;}}
// Einzelwahl
document.querySelectorAll('.q[data-ans]').forEach((q,qi)=>{max++;const a=+q.dataset.ans,bs=[...q.querySelectorAll('.opts button')],fb=q.querySelector('.fb');
bs.forEach((b,i)=>b.onclick=()=>{if(q.dataset.done)return;if(i===a){b.classList.add('r');q.dataset.done=1;point('q'+qi,!q.dataset.miss);fb.className='fb ok';fb.innerHTML=q.dataset.ok||'Richtig!';}
else{b.classList.add('w');q.dataset.miss=1;fb.className='fb bad';fb.textContent='Versuch es noch einmal.';}});});
// Reihenfolge
document.querySelectorAll('.order').forEach((o,oi)=>{max++;const items=JSON.parse(o.dataset.items),slots=o.querySelector('.slots'),pool=o.querySelector('.pool'),fb=o.querySelector('.fb');
function build(){slots.innerHTML='';pool.innerHTML='';fb.textContent='';fb.className='fb';
items.forEach((t,i)=>{const s=document.createElement('div');s.className='slot';s.innerHTML='<b>'+(i+1)+'</b><span></span>';slots.appendChild(s);});
const idx=items.map((_,i)=>i).sort(()=>Math.random()-.5);if(idx.every((v,i)=>v===i))idx.reverse();
idx.forEach(i=>{const b=document.createElement('button');b.textContent=items[i];b.dataset.i=i;b.onclick=()=>{const s=[...slots.children].find(x=>!x.dataset.i);if(!s)return;s.dataset.i=i;s.querySelector('span').textContent=items[i];b.classList.add('used');};pool.appendChild(b);});
[...slots.children].forEach(s=>s.onclick=()=>{if(!s.dataset.i||o.dataset.done)return;pool.querySelector('[data-i="'+s.dataset.i+'"]').classList.remove('used');delete s.dataset.i;s.querySelector('span').textContent='';s.className='slot';});}
build();
o.querySelector('.chk').onclick=()=>{const ss=[...slots.children];if(ss.some(s=>!s.dataset.i)){fb.className='fb bad';fb.textContent='Lege zuerst alle Karten in die Felder.';return;}
let ok=0;ss.forEach((s,i)=>{const r=+s.dataset.i===i;s.className='slot '+(r?'r':'w');if(r)ok++;});
if(ok===ss.length){o.dataset.done=1;point('o'+oi,!o.dataset.miss);fb.className='fb ok';fb.textContent='Super! Alles in der richtigen Reihenfolge.';}
else{o.dataset.miss=1;fb.className='fb bad';fb.textContent=ok+' von '+ss.length+' richtig. Tippe auf eine rote Karte, um sie zurückzulegen.';}};
o.querySelector('.new').onclick=()=>{delete o.dataset.done;build();};});
// Mehrfachwahl
document.querySelectorAll('.multi').forEach((m,mi)=>{max++;const bs=[...m.querySelectorAll('.chips button')],fb=m.querySelector('.fb');
bs.forEach(b=>b.onclick=()=>{if(m.dataset.done)return;b.classList.toggle('sel');bs.forEach(x=>x.classList.remove('r','w'));});
m.querySelector('.chk').onclick=()=>{let wrong=0;bs.forEach(b=>{const y=b.dataset.y==='1',s=b.classList.contains('sel');b.classList.remove('r','w');if(s&&y)b.classList.add('r');else if(s!==y){wrong++;if(s)b.classList.add('w');}});
if(!wrong){m.dataset.done=1;point('m'+mi,!m.dataset.miss);fb.className='fb ok';fb.innerHTML=m.dataset.ok||'Genau!';}else{m.dataset.miss=1;fb.className='fb bad';fb.textContent='Noch nicht ganz. Es fehlt etwas oder etwas passt nicht.';}};
m.querySelector('.sol').onclick=()=>{bs.forEach(b=>{b.classList.toggle('sel',b.dataset.y==='1');b.classList.remove('w');if(b.dataset.y==='1')b.classList.add('r');});m.dataset.done=1;m.dataset.miss=1;point('m'+mi,false);fb.className='fb ok';fb.innerHTML=m.dataset.ok||'';};});
// Vorlesen: beste deutsche Stimme des Geräts, Absatz für Absatz, mit Markierung
let VOICE=null;
function pickVoice(){if(!window.speechSynthesis)return null;const vs=speechSynthesis.getVoices().filter(v=>/^de/i.test(v.lang));
const pri=[/natural/i,/premium/i,/erweitert|enhanced/i,/online/i,/google/i,/anna|petra|helena|katja|marlene|vicki|markus|yannick/i];
for(const re of pri){const v=vs.find(x=>re.test(x.name));if(v)return v;}return vs.find(x=>x.localService===false)||vs[0]||null;}
if(window.speechSynthesis){VOICE=pickVoice();speechSynthesis.onvoiceschanged=()=>{VOICE=pickVoice();};}
function clean(t){return t.replace(/\((vgl\.\s*)?[1-3]?\s?[A-ZÄÖÜ][a-zäöü]{1,4}\s\d+[^)]*\)/g,'').replace(/[»«„“"]/g,'').replace(/\s+/g,' ').trim();}
let speakingBtn=null;const PLAYER=new Audio();
function stopSpeak(){try{PLAYER.pause();}catch(e){}if(window.speechSynthesis)speechSynthesis.cancel();document.querySelectorAll('.reading').forEach(e=>e.classList.remove('reading'));
if(speakingBtn){speakingBtn.classList.remove('on');speakingBtn.lastChild.textContent=speakingBtn.dataset.lbl||'Vorlesen';speakingBtn=null;}}
document.querySelectorAll('.slide[data-aud] .speak').forEach(b=>{b.dataset.lbl='Anhören';b.lastChild.textContent='Anhören';});
document.querySelectorAll('.speak').forEach(b=>b.onclick=()=>{const sl=b.closest('.slide');
if(sl.dataset.aud&&window.AUD&&AUD[sl.dataset.aud]){if(speakingBtn===b){stopSpeak();return;}stopSpeak();speakingBtn=b;b.classList.add('on');b.lastChild.textContent='Stopp';
sl.querySelector('.read').classList.add('reading');PLAYER.src=AUD[sl.dataset.aud];PLAYER.onended=stopSpeak;PLAYER.play().catch(stopSpeak);return;}
if(!window.speechSynthesis){alert('Dein Gerät kann leider nicht vorlesen.');return;}
if(speakingBtn===b){stopSpeak();return;}stopSpeak();speakingBtn=b;b.classList.add('on');b.lastChild.textContent='Stopp';
const parts=[...b.closest('.slide').querySelectorAll('.read p, .read li')];const blocks=parts.length?parts:[b.closest('.slide').querySelector('.read')];
let i=0;const next=()=>{if(speakingBtn!==b)return;document.querySelectorAll('.reading').forEach(e=>e.classList.remove('reading'));
if(i>=blocks.length){stopSpeak();return;}const el=blocks[i++];const txt=clean(el.innerText);if(!txt){next();return;}el.classList.add('reading');
const u=new SpeechSynthesisUtterance(txt);u.lang='de-DE';if(VOICE)u.voice=VOICE;u.rate=.9;u.pitch=1.05;u.onend=next;u.onerror=next;speechSynthesis.speak(u);};next();});
function fin(){const e=document.getElementById('score');if(!e)return;e.textContent=pts+' von '+max;
const n=max?Math.round(pts/max*3):3;document.querySelectorAll('.stars svg').forEach((s,i)=>s.style.opacity=i<Math.max(1,n)?1:.2);}
show(0);
"""

SPEAK = '<button class="speak"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 9v6h4l5 4V5L8 9H4z"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/></svg>Vorlesen</button>'
STAR = f'<svg viewBox="0 0 60 60"><polygon points="30,4 37,22 56,23 41,35 46,54 30,43 14,54 19,35 4,23 23,22" fill="{GOLD}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/></svg>'
BOOK = f'<svg viewBox="0 0 60 60" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"><path d="M8 12h18c3 0 4 2 4 4v34c0-2-1-4-4-4H8z" fill="#fff"/><path d="M52 12H34c-3 0-4 2-4 4v34c0-2 1-4 4-4h18z" fill="#fff"/><path d="M14 22h9M14 30h9M37 22h9M37 30h9" stroke-width="2"/></svg>'

def ill(inner, vb="0 0 400 260", uid="a", cls="ill"):
    return I.svg(inner, vb=vb, uid=uid, cls=cls, extra='aria-hidden="true"')

# ------------------------------------------------------------ Figuren / Szenen
def fig(x, y, robe, veil=None, s=1.0, face="#f6dcc0", extra=""):
    """Krippenfigur: Gewand-Kegel, Kopf, optional Schleier."""
    def P(px, py): return f"{x+px*s:.1f} {y+py*s:.1f}"
    out = f'<path d="M{P(-26,0)} L{P(-14,-78)} Q{P(0,-86)} {P(14,-78)} L{P(26,0)} Z" fill="{robe}"/>'
    if veil:
        out += f'<path d="M{P(-20,-60)} Q{P(-22,-112)} {P(0,-114)} Q{P(22,-112)} {P(20,-60)} Q{P(0,-76)} {P(-20,-60)} Z" fill="{veil}"/>'
    out += f'<circle cx="{x:.1f}" cy="{y-92*s:.1f}" r="{14*s:.1f}" fill="{face}"/>' + extra
    return out

def star(cx, cy, r, fill=GOLD):
    import math
    pts = " ".join(f"{cx+(r if i%2==0 else r*.42)*math.cos(math.radians(-90+i*36)):.1f},{cy+(r if i%2==0 else r*.42)*math.sin(math.radians(-90+i*36)):.1f}" for i in range(10))
    return f'<polygon points="{pts}" fill="{fill}"/>'

def ground(y=232):
    return f'<path d="M10 {y} Q120 {y-12} 200 {y-4} T390 {y-6}" fill="none"/>'

IL = {}
IL["barbara"] = ill(
    f'<path d="M60 236 V70 L90 40 L120 70 V236 Z" fill="{STONE}"/><path d="M52 74 L90 34 L128 74" fill="none"/>'
    f'<rect x="72" y="96" width="10" height="22" rx="5" fill="{BLUE}"/><rect x="86" y="96" width="10" height="22" rx="5" fill="{BLUE}"/><rect x="100" y="96" width="10" height="22" rx="5" fill="{BLUE}"/>'
    f'<path d="M84 236 V200 Q90 192 96 200 V236" fill="{WOOD}"/>'
    f'<path d="M232 236 Q222 200 236 176 H296 Q310 200 300 236 Z" fill="{BLUE}" opacity=".85"/><path d="M234 186 H298" stroke="#fff" stroke-width="2"/>'
    f'<path d="M262 176 Q258 120 228 70 M266 176 Q276 120 312 60 M264 140 Q290 120 300 96 M248 120 Q232 110 220 112" fill="none" stroke="{WOOD}" stroke-width="4"/>'
    + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#fff"/><circle cx="{x}" cy="{y}" r="3" fill="{RED}" stroke="none"/>' for x, y in [(228,70),(312,60),(300,96),(220,112),(246,92),(288,80),(276,118)])
    + ground(), uid="ba")
IL["nikolaus"] = ill(
    f'<path d="M150 230 L162 120 Q200 100 238 120 L250 230 Z" fill="{RED}"/>'
    f'<path d="M172 96 Q170 40 200 22 Q230 40 228 96 Q200 86 172 96 Z" fill="{RED}"/><path d="M200 34 V82 M188 54 H212" stroke="{GOLD}" stroke-width="5"/>'
    f'<circle cx="200" cy="112" r="17" fill="#f6dcc0"/><path d="M184 118 Q200 156 216 118" fill="#fff"/>'
    f'<path d="M130 236 V60 Q130 30 156 34 Q170 40 160 54 Q150 60 144 50" fill="none" stroke="{GOLD}" stroke-width="7"/><path d="M130 236 V60 Q130 30 156 34 Q170 40 160 54 Q150 60 144 50" fill="none" stroke-width="2"/>'
    + "".join(f'<circle cx="{x}" cy="206" r="16" fill="{GOLD}"/>' for x in (290, 326, 362))
    + ground(), uid="ni")
IL["maria"] = ill(
    fig(200, 232, "#f3ece0", BLUE, 1.6)
    + f'<path d="M168 70 Q200 52 232 70" fill="none" stroke="{GOLD}" stroke-width="3" opacity=".9"/>'
    + "".join(star(200 + dx, 52 + dy, 7) for dx, dy in [(-60,6),(-42,-14),(-18,-24),(18,-24),(42,-14),(60,6)])
    + f'<path d="M300 232 V150" stroke="{GREEN}" stroke-width="4"/><path d="M300 190 Q280 180 276 160 M300 176 Q318 168 324 150" fill="none" stroke="{GREEN}" stroke-width="3"/>'
    + f'<path d="M300 150 Q284 132 290 112 Q300 124 300 132 Q300 124 310 112 Q316 132 300 150 Z" fill="#fff"/>'
    + ground(), uid="ma")
IL["lucia"] = ill(
    fig(200, 234, "#ffffff", None, 1.7, extra=f'<path d="M162 150 L238 150" stroke="{RED}" stroke-width="8"/><path d="M162 150 L238 150" stroke-width="2" fill="none"/>')
    + f'<ellipse cx="200" cy="64" rx="34" ry="9" fill="{GREEN}"/>'
    + "".join(f'<rect x="{x-4}" y="36" width="8" height="24" fill="#fffaf0"/><path d="M{x} 18 Q{x+7} 28 {x} 33 Q{x-7} 28 {x} 18 Z" fill="{GOLD}"/>' for x in (176, 192, 208, 224))
    + "".join(f'<path d="M{x} {y} l6 0 M{x+3} {y-3} l0 6" stroke="{GOLD}" stroke-width="3"/>' for x, y in [(90,60),(320,80),(110,150),(300,170),(70,110),(340,40)])
    + ground(), uid="lu")
IL["verkuendigung"] = ill(
    fig(270, 232, "#f3ece0", BLUE, 1.45)
    + f'<path d="M110 120 Q60 80 70 30 Q100 70 130 96 Z" fill="#fff"/><path d="M150 120 Q190 70 176 26 Q150 66 132 96 Z" fill="#fff"/>'
    + fig(130, 232, "#fff7e3", None, 1.45, extra=f'<circle cx="130" cy="98" r="27" fill="none" stroke="{GOLD}" stroke-width="3"/>')
    + f'<path d="M160 160 L200 146" stroke-width="3"/><path d="M196 140 l8 6 -9 4" fill="none"/>'
    + star(340, 50, 14) + ground(), uid="ve")
IL["heiligabend"] = ill(
    f'<path d="M60 236 V120 L200 54 L340 120 V236" fill="{LIGHTWOOD}"/><path d="M44 126 L200 46 L356 126" fill="none" stroke-width="5"/>'
    f'<path d="M150 236 L160 206 H240 L250 236" fill="{WOOD}"/><path d="M156 210 Q200 190 244 210" fill="{GOLD}"/>'
    f'<ellipse cx="200" cy="198" rx="20" ry="11" fill="#fff"/><circle cx="186" cy="194" r="8" fill="#f6dcc0"/>'
    + fig(110, 236, "#f3ece0", BLUE, 1.1) + fig(292, 236, "#8a6a4a", None, 1.2, extra=f'<path d="M318 236 V110" stroke="{WOOD}" stroke-width="5"/>')
    + star(200, 26, 20) + f'<path d="M200 48 V80" stroke="{GOLD}" stroke-width="3"/>', uid="hi")

# ------------------------------------------------------------ Bausteine
def slide(kick, title, body, read=False):
    sp = SPEAK if read else ""
    return f'<section class="slide"><div class="kick">{kick}</div><h2>{title}</h2>{sp}{body}</section>'

def q(text, opts, ans, ok=""):
    bs = "".join(f"<button>{o}</button>" for o in opts)
    return f'<div class="q" data-ans="{ans}" data-ok="{html.escape(ok)}"><p>{text}</p><div class="opts">{bs}</div><div class="fb"></div></div>'

def order(items, intro="Tippe die Karten in der richtigen Reihenfolge an."):
    return (f'<div class="order" data-items="{html.escape(json.dumps(items, ensure_ascii=False))}"><p>{intro}</p>'
            '<div class="slots"></div><div class="pool"></div>'
            '<div class="row"><button class="main chk">Prüfen</button><button class="new">Neu</button></div><div class="fb"></div></div>')

def multi(text, yes, no, ok=""):
    import random
    items = [(t, 1) for t in yes] + [(t, 0) for t in no]
    random.Random(len(text)).shuffle(items)
    bs = "".join(f'<button data-y="{y}">{t}</button>' for t, y in items)
    return (f'<div class="multi" data-ok="{html.escape(ok)}"><p><b>{text}</b></p><div class="chips">{bs}</div>'
            '<div class="row"><button class="main chk">Prüfen</button><button class="sol">Lösung zeigen</button></div><div class="fb"></div></div>')

def end(page, task):
    return (f'<section class="slide end"><div class="kick">Geschafft!</div><h2>Toll gemacht!</h2>'
            f'<div class="stars">{STAR*3}</div><p>Du hast <b id="score"></b> Aufgaben gleich beim ersten Mal richtig gelöst.</p>'
            f'<div class="diary">{BOOK}<div><b>Jetzt dein Tagebuch:</b><br>{task} (Seite {page})</div></div>'
            f'<p style="margin-top:16px"><a class="back" href="../">Alle Adventsseiten ansehen</a></p></section>')

AUDIO = os.path.join(HERE, "audio", "advent34")
def with_audio(slug, slides):
    out, aud, k = [], {}, 0
    for sl in slides:
        if '<div class="read">' in sl:
            k += 1
            f = os.path.join(AUDIO, f"{slug}-{k}.mp3")
            if os.path.exists(f):
                aud[k] = "data:audio/mpeg;base64," + b64(f)
                sl = sl.replace('<section class="slide"', f'<section class="slide" data-aud="{k}"', 1)
        out.append(sl)
    return out, aud

def page(slug, date, title, sub, slides):
    slides, aud = with_audio(slug, slides)
    first = (f'<section class="slide"><div class="kick">{date}</div><h1>{title}</h1><p>{sub}</p>{IL[slug]}'
             '<p class="legend">Tippe unten auf <b>Weiter</b>. Mit <b>Vorlesen</b> liest dir das Gerät den Text vor.</p></section>')
    return f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Adventstagebuch</title><style>{FONTS}{CSS}</style></head><body>
<header><div class="top"><div><b>{title}</b><small>Mein Adventstagebuch · {date}</small></div><div class="dots"></div></div></header>
<main>{first}{"".join(slides)}</main>
<nav><div><button id="prev">‹ Zurück</button><button id="next" class="main">Weiter ›</button></div></nav>
<script>window.AUD={json.dumps({str(k): v for k, v in aud.items()})};</script><script>{JS}</script></body></html>'''

# ------------------------------------------------------------ Inhalte
IL_SM_BRANCH = (f'<path d="M70 190 Q62 160 72 140 H128 Q138 160 130 190 Z" fill="{BLUE}" opacity=".85"/>'
                f'<path d="M98 140 Q94 90 70 40 M102 140 Q112 96 140 52 M100 104 Q120 92 128 74" fill="none" stroke="{WOOD}" stroke-width="4"/>'
                + "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="#fff"/><circle cx="{x}" cy="{y}" r="2.6" fill="{RED}" stroke="none"/>' for x, y in [(70,40),(140,52),(128,74),(84,70),(118,64)]))

P = {}
P["barbara"] = ("4. Dezember · Barbaratag", "Die heilige Barbara", "Ein Zweig, der im Winter blüht", 6, [
 slide("Die Geschichte", "Barbara im Turm",
  '<div class="read"><p>Barbara lebte vor etwa 1700 Jahren in der Stadt Nikomedien. Heute liegt diese Stadt in der Türkei.</p>'
  '<p>Ihr Vater war reich. Die Legende erzählt: Er sperrte Barbara in einen Turm, weil er sie vor der Welt verstecken wollte.</p>'
  '<p>Barbara hörte von Jesus. Sie wollte Christin werden und ließ sich heimlich taufen. In ihren Turm ließ sie ein <b>drittes Fenster</b> bauen.</p></div>', True),
 slide("Aufgabe 1", "Drei Fenster – warum?",
  q("Warum hatte Barbaras Turm drei Fenster?", ["Damit es heller ist", "Für Gott: Vater, Sohn und Heiliger Geist", "Weil sie drei Freundinnen hatte"], 1,
    "Richtig! Die drei Fenster erinnern an den <b>dreieinigen Gott</b>: Vater, Sohn und Heiliger Geist.")
  + q("Was bedeutet: Barbara ließ sich taufen?", ["Sie wurde Christin.", "Sie zog in eine andere Stadt.", "Sie bekam einen neuen Turm."], 0,
    "Genau! Mit der Taufe gehört man zu Jesus und zur Kirche.")),
 slide("Die Geschichte geht weiter", "Der Zweig im Gefängnis",
  '<div class="read"><p>Barbaras Vater wurde sehr wütend, weil sie Christin geworden war. Barbara kam ins Gefängnis.</p>'
  '<p>Auf dem Weg dorthin blieb ein kleiner Zweig an ihrem Kleid hängen. Barbara stellte ihn in einen Becher mit Wasser.</p>'
  '<p>Barbara musste für ihren Glauben sterben. An diesem Tag <b>blühte der Zweig</b>. Für Christen ist das ein Zeichen: Bei Gott ist das Leben stärker als der Tod.</p></div>', True),
 slide("Aufgabe 2", "Erzähle nach",
  order(["Barbara lebt mit ihrem Vater in Nikomedien.", "Der Vater bringt Barbara in einen Turm.", "Barbara lässt sich taufen und baut ein drittes Fenster.",
         "Ein Zweig bleibt an ihrem Kleid hängen.", "Im Gefängnis blüht der Zweig."])),
 slide("Entdecke", "Der Barbarazweig heute",
  '<div class="two"><div class="read"><p>Am 4. Dezember schneiden viele Familien einen Zweig vom <b>Kirschbaum</b>, Apfelbaum oder von der Forsythie. Sie stellen ihn ins Wasser.</p>'
  '<p>Wenn er an Weihnachten blüht, ist das ein Zeichen: Mitten im kalten Winter kommt neues Leben – so wie Jesus als Licht in die Welt kommt.</p></div>'
  f'{ill(IL_SM_BRANCH, "0 0 200 200", "bs", "ill sm")}</div>'
  + multi("Was brauchst du für einen Barbarazweig? Wähle alles Passende.", ["einen Zweig von einem Obstbaum", "eine Vase mit Wasser", "Geduld bis Weihnachten"], ["einen Tannenzweig mit Kerze", "viel Sonnencreme"],
          "Genau! Wechsle das Wasser ab und zu – dann blüht er vielleicht an Heiligabend."), True),
 slide("Wusstest du?", "Barbara unter der Erde",
  '<div class="read"><p>Barbara war in einem dunklen Turm und im Gefängnis. Darum beten Menschen zu ihr, die im <b>Dunkeln</b> oder in Gefahr arbeiten.</p>'
  '<p>Sie ist die <b>Schutzpatronin der Bergleute</b>. Auch beim Bau von Tunneln steht oft eine kleine Barbara-Figur am Eingang.</p></div>'
  + q("Für wen ist Barbara die Schutzpatronin?", ["für Bäcker", "für Bergleute", "für Piloten"], 1, "Richtig! Bergleute arbeiten tief unter der Erde im Dunkeln."), True),
 end(6, "Hast du deinen Barbarazweig ins Wasser gestellt? Dann mach dein Kreuz!"),
])
P["nikolaus"] = ("6. Dezember · 2. Advent", "Der heilige Nikolaus", "Ein Bischof, der heimlich hilft", 8, [
 slide("Wer war Nikolaus?", "Bischof von Myra",
  '<div class="read"><p>Nikolaus lebte vor etwa 1700 Jahren. Er war <b>Bischof</b> in der Stadt Myra. Heute liegt sie in der Türkei.</p>'
  '<p>Ein Bischof leitet die Kirche in einem Gebiet, so wie ein Hirte seine Herde. Nikolaus kümmerte sich besonders um die Armen.</p></div>', True),
 slide("Eine Legende", "Gold durchs Fenster",
  '<div class="read"><p>In Myra lebte ein armer Mann mit drei Töchtern. Er hatte kein Geld mehr, und die Töchter konnten nicht heiraten.</p>'
  '<p>Nikolaus hörte davon. In der Nacht warf er <b>heimlich</b> einen Beutel mit Gold durch das Fenster – dreimal, für jede Tochter einen.</p>'
  '<p>Er wollte keinen Dank. Er wollte einfach helfen.</p></div>'
  + q("Warum half Nikolaus heimlich?", ["Weil er sich schämte", "Weil er nicht gelobt werden wollte", "Weil es verboten war"], 1,
      "Genau! Jesus sagt: Wenn du Gutes tust, soll deine linke Hand nicht wissen, was die rechte tut (vgl. Mt 6,3)."), True),
 slide("Aufgabe 1", "Woran erkennst du Nikolaus?",
  '<div class="two"><div>' + q("Die hohe Mütze des Bischofs heißt …", ["Krone", "Mitra", "Zipfelmütze"], 1, "Richtig: die <b>Mitra</b>.")
  + q("Der Stab mit dem runden Bogen erinnert an …", ["einen Hirten, der seine Schafe führt", "einen Zauberstab", "einen Spazierstock"], 0, "Genau! Der Bischof ist wie ein guter Hirte.")
  + q("Die drei goldenen Kugeln erinnern an …", ["Christbaumkugeln", "die drei Beutel Gold", "drei Orangen zum Essen"], 1, "Richtig! Sie erinnern an die Legende von den drei Töchtern.")
  + f'</div>{IL["nikolaus"]}</div>'),
 slide("Aufgabe 2", "Nikolaus oder Weihnachtsmann?",
  '<div class="read"><p>Der <b>Weihnachtsmann</b> mit rotem Mantel und Zipfelmütze ist eine erfundene Figur. Er wurde vor allem durch Werbung bekannt.</p>'
  '<p>Der <b>heilige Nikolaus</b> hat wirklich gelebt. Er war Bischof und hat Menschen aus Liebe zu Gott geholfen.</p></div>'
  + q("Er hat wirklich gelebt.", ["Nikolaus", "Weihnachtsmann"], 0)
  + q("Er trägt eine Mitra und einen Bischofsstab.", ["Nikolaus", "Weihnachtsmann"], 0)
  + q("Er wurde durch Werbung berühmt.", ["Nikolaus", "Weihnachtsmann"], 1), True),
 slide("Entdecke", "Nikolaus heute",
  multi("Was machen Menschen heute am Nikolaustag? Wähle alles Passende.", ["Stiefel putzen und vor die Tür stellen", "Geschichten vom heiligen Nikolaus erzählen", "anderen eine kleine Freude machen"], ["Ostereier suchen", "Laternen basteln"],
        "Genau! Ostereier gehören zu Ostern, Laternen zu St. Martin.")
  + '<div class="box"><b>Gut zu wissen:</b> Nikolaus wird von katholischen, evangelischen und orthodoxen Christen verehrt. In Russland und Griechenland ist er einer der beliebtesten Heiligen.</div>'),
 end(8, "Male, was in deinem Stiefel war – oder was du verschenken würdest."),
])
P["maria"] = ("8. Dezember · Marienfest", "Ein Fest für Maria", "Gott hat Maria von Anfang an bewahrt", 10, [
 slide("Das Fest heute", "Um wen geht es heute?",
  '<div class="read"><p>Heute feiert die katholische Kirche ein großes Fest: <b>Maria, die Mutter Jesu</b>.</p>'
  '<p>Wir glauben: Gott hat Maria schon ganz am Anfang ihres Lebens, noch vor ihrer Geburt, besonders beschützt. Sie war von Anfang an <b>ganz mit Gott verbunden</b>, ohne die Last der Sünde.</p>'
  '<p>So hat Gott Maria vorbereitet, die Mutter von Jesus zu werden.</p></div>'
  + q("Um wen geht es heute vor allem?", ["um die Geburt von Jesus", "um Maria selbst", "um den heiligen Nikolaus"], 1,
      "Richtig! Heute geht es um <b>Maria</b> – nicht um die Geburt Jesu."), True),
 slide("Rätsel", "Rechne nach!",
  '<p>Am 8. Dezember feiern wir: Maria ist im Bauch ihrer Mutter Anna entstanden. Wie viele Monate später feiert die Kirche Marias <b>Geburtstag</b>?</p>'
  + q("Ein Baby wächst etwa 9 Monate im Bauch. Wann ist Mariä Geburt?", ["am 24. Dezember", "am 8. September", "am 1. Januar"], 1,
      "Super gerechnet! <b>8. September</b> – genau 9 Monate nach dem 8. Dezember.")),
 slide("Aufgabe 1", "Das Ave Maria",
  '<div class="read"><p>Das bekannteste Gebet zu Maria beginnt mit den Worten, die der Engel Gabriel zu ihr gesagt hat (vgl. Lk 1,28):</p>'
  '<p class="bible">Gegrüßet seist du, Maria, voll der Gnade,<br>der Herr ist mit dir.</p></div>'
  + q("»Voll der Gnade« bedeutet:", ["Maria ist voll von Gottes Liebe und Geschenk.", "Maria ist sehr müde.", "Maria ist sehr reich."], 0, "Genau! <b>Gnade</b> ist Gottes Liebe, die er uns schenkt.")
  + q("Wer hat diese Worte zuerst zu Maria gesagt?", ["Josef", "der Engel Gabriel", "der Kaiser"], 1), True),
 slide("Aufgabe 2", "Zeichen für Maria",
  f'{IL["maria"]}'
  + multi("Auf Bildern sieht man Maria oft mit diesen Zeichen. Was passt?", ["ein blauer Mantel – Farbe des Himmels", "eine weiße Lilie – sie ist rein", "ein Kranz aus Sternen"], ["ein Bischofsstab", "ein Fußball"],
          "Richtig! Der Bischofsstab gehört zu Nikolaus.")),
 slide("Wusstest du?", "Maria in allen Kirchen",
  '<div class="read"><p>Katholische und orthodoxe Christen beten zu Maria und bitten sie: <i>Bitte für uns bei Gott!</i> Orthodoxe Christen nennen sie <b>Gottesgebärerin</b> und malen sie auf <b>Ikonen</b>.</p>'
  '<p>Auch evangelische Christen ehren Maria als Mutter Jesu und als Vorbild im Glauben.</p></div>'
  + q("Maria ist für uns ein Vorbild, weil …", ["sie Gott vertraut und »Ja« gesagt hat.", "sie eine Königin war.", "sie nie Angst hatte."], 0), True),
 end(10, "Wem vertraust du? Schreibe Namen auf."),
])
P["lucia"] = ("13. Dezember · 3. Advent", "Die heilige Lucia", "Ein Licht in der dunklen Zeit", 15, [
 slide("Die Geschichte", "Lucia aus Syrakus",
  '<div class="read"><p>Lucia lebte vor etwa 1700 Jahren in Syrakus auf der Insel Sizilien. Heute gehört Sizilien zu Italien.</p>'
  '<p>Damals wurden Christen verfolgt. Viele versteckten sich in dunklen Gängen unter der Erde, den <b>Katakomben</b>.</p>'
  '<p>Die Legende erzählt: Lucia brachte ihnen nachts heimlich Essen. Damit sie die Hände frei hatte, setzte sie sich einen <b>Kranz mit Kerzen</b> auf den Kopf.</p></div>', True),
 slide("Aufgabe 1", "Hast du gut zugehört?",
  q("Wo versteckten sich die Christen?", ["in einem Schloss", "in den Katakomben unter der Erde", "auf einem Schiff"], 1)
  + q("Warum trug Lucia den Kerzenkranz auf dem Kopf?", ["weil er schön aussah", "damit sie die Hände für das Essen frei hatte", "weil es Geburtstag war"], 1,
      "Genau! So konnte sie sehen <b>und</b> tragen.")
  + q("Der Name Lucia kommt vom lateinischen Wort <i>lux</i>. Was heißt das?", ["Licht", "Brot", "Stern"], 0, "Richtig! <b>Lux</b> heißt Licht – Lucia ist »die Leuchtende«.")),
 slide("Entdecke", "Luciafest in Schweden",
  '<div class="two"><div class="read"><p>In Schweden ist der 13. Dezember ein großes Fest. Früher war dieser Tag nach dem alten Kalender der <b>dunkelste Tag</b> des Jahres.</p>'
  '<p>Ein Mädchen spielt Lucia. Sie trägt ein weißes Kleid, ein rotes Band und einen Kranz mit Lichtern. Andere Kinder gehen mit Kerzen hinter ihr und singen.</p></div>'
  f'{IL["lucia"]}</div>'
  + multi("Was gehört zum Luciafest? Wähle alles Passende.", ["ein weißes Kleid", "ein Lichterkranz", "Lieder singen", "Safranbrötchen"], ["eine Bischofsmütze", "ein Osterhase"],
          "Genau! Die Safranbrötchen heißen in Schweden »Lussekatter«."), True),
 slide("3. Adventssonntag", "Freut euch!",
  '<div class="read"><p>Heute ist auch der <b>3. Advent</b>. Er heißt »Gaudete« – das ist Latein und bedeutet: <b>Freut euch!</b></p>'
  '<p class="bible">»Freut euch im Herrn zu jeder Zeit! Noch einmal sage ich: Freut euch!« (Phil 4,4)</p>'
  '<p>Darum ist an diesem Sonntag die Farbe im Gottesdienst manchmal <b>Rosa</b>: Das Violett der Wartezeit wird schon heller, weil Weihnachten nahe ist.</p></div>'
  + q("Welche Kerze zündest du heute am Adventskranz an?", ["die erste", "die dritte", "alle vier"], 1, "Richtig! Und auf Seite 2 deines Tagebuchs malst du sie an."), True),
 slide("Aufgabe 2", "Erzähle nach",
  order(["Christen verstecken sich in den Katakomben.", "Lucia setzt sich einen Kerzenkranz auf.", "Sie bringt den Menschen im Dunkeln Essen.", "Heute feiern Menschen das Luciafest mit Licht."])),
 end(15, "Wie kannst du für jemanden ein Licht sein?"),
])
P["verkuendigung"] = ("20. Dezember · 4. Advent", "Der Engel bei Maria", "Fürchte dich nicht!", 22, [
 slide("Die Bibel erzählt", "Besuch in Nazaret",
  '<div class="read"><p>Gott schickte den Engel <b>Gabriel</b> in die Stadt <b>Nazaret</b> zu einer jungen Frau. Sie hieß <b>Maria</b> und war mit <b>Josef</b> verlobt.</p>'
  '<p>Der Engel sagte: <i>»Sei gegrüßt, Maria! Der Herr ist mit dir.«</i> Maria erschrak.</p>'
  '<p>Der Engel sagte: <i>»Fürchte dich nicht, Maria! Du wirst einen Sohn bekommen. Ihm sollst du den Namen <b>Jesus</b> geben.«</i></p>'
  '<p>Maria antwortete: <i>»Ich bin die Magd des Herrn. Mir geschehe, wie du es gesagt hast.«</i></p>'
  '<p class="legend">nach Lukas 1,26–38</p></div>', True),
 slide("Aufgabe 1", "Wer sagt das?",
  q("»Fürchte dich nicht!«", ["Engel Gabriel", "Maria"], 0)
  + q("»Ich bin die Magd des Herrn.«", ["Engel Gabriel", "Maria"], 1)
  + q("»Ihm sollst du den Namen Jesus geben.«", ["Engel Gabriel", "Maria"], 0)
  + q("»Mir geschehe, wie du es gesagt hast.«", ["Engel Gabriel", "Maria"], 1)),
 slide("Aufgabe 2", "Erzähle nach",
  order(["Gott schickt den Engel Gabriel nach Nazaret.", "Der Engel grüßt Maria.", "Maria erschrickt.", "Der Engel sagt: »Fürchte dich nicht!«", "Maria sagt »Ja« zu Gott."])),
 slide("Entdecke", "Was bedeutet der Name Jesus?",
  '<div class="read"><p>Der Name <b>Jesus</b> kommt aus der hebräischen Sprache: <i>Jeschua</i>. Er bedeutet: <b>»Gott rettet«</b> oder »Gott hilft«.</p></div>'
  + q("Der Name Jesus bedeutet …", ["Gott rettet", "kleiner König", "Licht der Welt"], 0, "Richtig! Schon der Name sagt, wer Jesus für uns ist.")
  + '<div class="box"><b>Detektiv-Aufgabe:</b> »Fürchte dich nicht!« sagen Engel in der Weihnachtsgeschichte noch öfter: zu <b>Josef</b> im Traum (Mt 1,20) und zu den <b>Hirten</b> auf dem Feld (Lk 2,10). Gott will den Menschen die Angst nehmen.</div>', True),
 slide("Zum Nachdenken", "Mut zum Ja",
  '<div class="read"><p>Maria wusste nicht, was alles auf sie zukommt. Trotzdem hat sie Gott vertraut.</p></div>'
  + multi("Wann brauchst du Mut? Wähle aus, was zu dir passt. (Hier ist alles richtig!)", ["beim ersten Tag in einer neuen Klasse", "wenn ich mich entschuldigen will", "wenn ich etwas Neues ausprobiere", "wenn ich im Dunkeln allein bin"], [],
          "Du darfst wissen: Gott sagt auch zu dir: <b>Fürchte dich nicht!</b>"), True),
 end(22, "Male den Engel und Maria."),
])
P["heiligabend"] = ("24. Dezember · Heiligabend", "Jesus ist geboren", "Die Weihnachtsgeschichte nach Lukas", 26, [
 slide("Die Bibel erzählt", "Der Weg nach Betlehem",
  '<div class="read"><p>Kaiser Augustus befahl: Alle Menschen sollen gezählt werden. Jeder musste in die Stadt seiner Vorfahren gehen.</p>'
  '<p>So gingen Josef und Maria von Nazaret nach <b>Betlehem</b>. Dort kam die Zeit, dass Maria ihr Kind bekommen sollte.</p>'
  '<p>Sie gebar ihren Sohn, wickelte ihn in Windeln und legte ihn in eine <b>Krippe</b>, weil in der Herberge kein Platz für sie war.</p></div>', True),
 slide("Die Bibel erzählt", "Die Hirten auf dem Feld",
  '<div class="read"><p>In der Nähe waren Hirten auf dem Feld. Ein Engel kam zu ihnen und sagte:</p>'
  '<p class="bible">»Fürchtet euch nicht! Ich verkünde euch eine große Freude: Heute ist euch der Retter geboren; er ist der Christus, der Herr.« (vgl. Lk 2,10–11)</p>'
  '<p>Viele Engel lobten Gott: <i>»Ehre sei Gott in der Höhe und Friede auf Erden den Menschen!«</i> Die Hirten liefen schnell nach Betlehem und fanden das Kind in der Krippe.</p></div>', True),
 slide("Aufgabe 1", "Erzähle nach",
  order(["Kaiser Augustus will alle Menschen zählen lassen.", "Maria und Josef gehen nach Betlehem.", "Jesus wird geboren und in eine Krippe gelegt.", "Ein Engel erscheint den Hirten.", "Die Hirten finden das Kind in der Krippe."])),
 slide("Aufgabe 2", "Wer ist in Lukas’ Geschichte dabei?",
  f'{IL["heiligabend"]}'
  + multi("Wähle alle, die in der Weihnachtsgeschichte von Lukas vorkommen.", ["Maria", "Josef", "das Jesuskind", "die Hirten", "die Engel"], ["die drei Sterndeuter", "der Weihnachtsmann"],
          "Super! Die <b>Sterndeuter</b> kommen beim Evangelisten Matthäus vor. Wir feiern sie am 6. Januar.")),
 slide("Entdecke", "Weihnachten in aller Welt",
  q("»Christus« ist kein Nachname. Was bedeutet es?", ["der Gesalbte – der König, den Gott geschickt hat", "der Kleine", "der Hirte"], 0,
    "Richtig! <b>Christus</b> (hebräisch: Messias) heißt »der Gesalbte«: der Retter, auf den die Menschen gewartet haben.")
  + '<div class="box"><b>Gut zu wissen:</b> Viele orthodoxe Christen, zum Beispiel in Russland, Serbien oder der Ukraine, feiern Weihnachten erst am <b>7. Januar</b>. Sie benutzen einen älteren Kalender. Sie feiern aber dasselbe: <b>Gott wird Mensch.</b></div>'),
 end(26, "Schau nach deinem Barbarazweig! Und dann: Frohe Weihnachten!"),
])

def hub():
    tiles = ""
    for slug, (date, title, sub, pg, _) in P.items():
        tiles += (f'<a class="tile" href="{slug}/"><div class="ic">{IL[slug]}</div><div><div class="kick">{date}</div>'
                  f'<h2 style="margin:2px 0 4px">{title}</h2><p style="margin:0;color:#5d554c">{sub}</p></div></a>')
    return f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Mein Adventstagebuch · Klasse 3/4</title><style>{FONTS}{CSS}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px}}
.tile{{display:flex;gap:14px;align-items:center;background:#fff;border:3px solid var(--ink);border-radius:18px;padding:12px 16px;box-shadow:5px 5px 0 var(--ink);color:inherit;text-decoration:none}}
.ic{{width:120px;flex:none}}.ic svg{{width:100%;height:auto}}</style></head><body>
<header><div class="top"><div><b>Mein Adventstagebuch</b><small>Klasse 3/4 · Advent 2026</small></div></div></header>
<main><h1>Entdecke mehr!</h1><p>Zu diesen Tagen gibt es in deinem Tagebuch einen QR-Code. Hier findest du alle Seiten.</p><div class="grid">{tiles}</div></main></body></html>'''

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(hub())
    for slug, (date, title, sub, pg, slides) in P.items():
        d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(slug, date, title, sub, slides))
        print(slug, "ok")
