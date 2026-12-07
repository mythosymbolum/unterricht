"""Gemeinsame Bausteine für Wochen-Komplette (Präsentation + A4-Blätter) im Stil von gams/kl6-advent.
- LDeck: Deck aus build_advent6 ohne Adventstagebuch-Bezüge; Optionen: Lösung zeigen setzt Punkte auf 0,
  Arbeitsblatt-Schilder, Schreibaufgaben, Schleusen (nächste Folie erst nach der Aufgabe), Abgabe per Text/QR + Lehrkraft-Ansicht (#lk).
- sheet(): A4-Seiten (HTML) mit Comic Relief; pdf(): Playwright-PDF.
"""
import base64, html as H, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import build_advent6 as A
import illus as I
from illus import INK, RED, GOLD, BLUE, GREEN, VIOLET, WOOD, LIGHTWOOD, STONE
from build_advent34 import fig, star

FONTDIR = os.path.join(HERE, "fonts")
b64 = lambda p: base64.b64encode(open(p, "rb").read()).decode()


def place(svgstr, x, y, w, h):
    """Ein fertiges SVG an Position (x,y) mit Größe w×h in ein anderes SVG einsetzen."""
    return re.sub(r"^<svg ", f'<svg x="{x}" y="{y}" width="{w}" height="{h}" ', svgstr.strip(), count=1)


def obj(key, uid):
    return I.obj(key, uid, cls="")


def scene(inner, vb="0 0 400 300", uid="sc"):
    return A.sv(inner, vb, uid)


# ====================================================================== Präsentation
EXTRA = """<style>
.flipgrid.four{grid-template-columns:repeat(4,1fr);gap:16px}.flipgrid.four .flip{height:470px}.flipgrid.four .ff svg{width:100%;height:190px}
.flipgrid.four .ff{font-size:22px}.flipgrid.four .fbk,.flipgrid.four .fbk p{font-size:19px;line-height:1.36;padding:14px}
.gzgrid.four{grid-template-columns:repeat(4,1fr)}
.bq{font-size:24px;line-height:1.35;background:#fff;border-left:10px solid #c8553d;border-radius:8px;box-shadow:4px 4px 0 #2d2a26;padding:14px 20px;margin:0 0 16px}
.bq cite{display:block;font-size:17px;margin-top:6px;color:#7a6f62;font-style:normal}
.write{margin-top:6px}.write textarea{min-height:120px}
.model{display:none;margin-top:10px;background:#e7f0f8;border:3px solid #3d6e9e;border-radius:14px;padding:10px 16px;font-size:19px}.model.show{display:block;animation:fade .4s}
.chat{display:flex;flex-direction:column;gap:10px;margin-bottom:10px}
.bub{max-width:78%;background:#fff;border:3px solid #2d2a26;border-radius:18px;padding:8px 16px;font-size:20px;box-shadow:3px 3px 0 #2d2a26}
.bub b{display:block;font-size:15px;color:#c8553d}.bub.me{align-self:flex-end;background:#fff4cf}
.namebox{margin-top:14px;font-size:19px}.namebox input{font:inherit;font-size:19px;border:3px solid #2d2a26;border-radius:10px;padding:4px 10px;width:260px;-webkit-user-select:text;user-select:text}
.gate{position:absolute;left:50%;bottom:76px;transform:translateX(-50%);background:#2d2a26;color:#fff;border-radius:12px;padding:8px 18px;font-size:19px;display:none;z-index:60}
.gate.on{display:block}
#nav button.locked{opacity:.45}
.abg{display:flex;gap:24px}.abg .l{flex:1.1}.abg .r{flex:.9;text-align:center}
.abg pre{white-space:pre-wrap;background:#fff;border:3px solid #2d2a26;border-radius:12px;padding:10px;font:inherit;font-size:15px;height:330px;overflow:auto;margin:0;-webkit-user-select:text;user-select:text}
.qrbox{background:#fff;border:3px solid #2d2a26;border-radius:12px;padding:8px;width:380px;height:380px;margin:0 auto}
.qrbox svg{width:100%;height:100%}
#lk{display:none;position:fixed;inset:0;overflow:auto;background:#fbf6ec;z-index:999;padding:20px;font-size:17px;-webkit-user-select:text;user-select:text}
body.lkmode #lk{display:block}body.lkmode #wrap{display:none}body.lkmode{overflow:auto}
#lk table{border-collapse:collapse;width:100%;background:#fff;margin:10px 0}#lk th,#lk td{border:2px solid #2d2a26;padding:6px 8px;text-align:left;vertical-align:top}
#lk th{background:#f3e6cc}#lk .a{white-space:pre-wrap;background:#fff;border:2px solid #b8a98f;border-radius:8px;padding:6px 10px;margin:4px 0 10px}
@media print{#lk .noprint{display:none}body.lkmode{background:#fff}}
</style>"""

PATCH_SOLVE = [
    ("tb.querySelector('.solve').onclick=()=>{", "tb.querySelector('.solve').onclick=()=>{tb.dataset.sol=1;scores[t]=0;setScore(t,0,all().length);"),
    ("setScore(t,ok,n);fb.className='fb '+(ok==n?'good':'mid');", "setScore(t,tb.dataset.sol?0:ok,n);fb.className='fb '+(ok==n?'good':'mid');"),
]


class LDeck(A.Deck):
    """Deck für eine Unterrichtsstunde (nicht Adventstagebuch)."""
    def __init__(self, slug, title, page_title, total_text="", solve_resets=True, gates=False, abgabe=None, ls_key=None):
        super().__init__(slug, title)
        self.page_title, self.total_text = page_title, total_text
        self.solve_resets, self.gates, self.abgabe = solve_resets, gates, abgabe
        self.ls_key = ls_key or slug
        self.writes = []  # (id, label)

    def titel(self, kicker, h1, sub, pic, howto=None, name=False):
        hw = howto or ['Blättere mit den Pfeilen unten selbst weiter.', 'Löse jede Aufgabe und tippe auf <span class="mini">Prüfen</span>.',
                       'Gelbes Schild <span class="mini y">Arbeitsblatt</span>: Jetzt arbeitest du auf Papier weiter.']
        nb = ('<label class="namebox">Dein Vorname (freiwillig): <input id="sname" maxlength="30" autocomplete="off"></label>' if name else "")
        return (f'<div class="title-wrap"><div class="title-l"><div class="kicker">{kicker}</div><h1>{h1}</h1><p class="sub">{sub}</p>'
                '<div class="howto"><b>So arbeitest du:</b><ol>' + "".join(f"<li>{x}</li>" for x in hw) + f'</ol></div>{nb}</div>'
                f'<div class="title-r">{pic}</div></div>')

    def add(self, head, body, ab=None, gate=False):
        n = len(self.slides) + 1
        badge = f'<div class="abbadge"><span>Arbeitsblatt {ab}</span></div>' if ab else ""
        g = ' data-gate="1"' if gate else ""
        self.slides.append(f'<section class="slide" id="s{n}"{g}><div class="shead"><span class="no">{n}</span>{head}</div>{body}{badge}</section>')

    def write(self, wid, label, lead, model="", rows=4, minlen=0, starters=None):
        self.writes.append((wid, label))
        st = ('<p class="hint" style="margin:4px 0">Satzanfänge: ' + " · ".join(starters) + "</p>") if starters else ""
        mb = (f'<button class="btn ghost showmodel">Mit dem Beispiel vergleichen</button><div class="model">{model}</div>' if model else "")
        return (f'<p class="lead">{lead}</p>{st}<div class="write"><textarea data-w="{wid}" data-min="{minlen}" rows="{rows}" placeholder="Schreibe hier …"></textarea></div>'
                f'<div class="taskbar">{mb}</div>')

    def chat(self, msgs):
        return '<div class="chat">' + "".join(f'<div class="bub{" me" if me else ""}"><b>{w}</b>{t}</div>' for w, t, me in msgs) + "</div>"

    def exit(self, qs, page=None, task=None):
        txt = self.total_text or "Weniger als die Hälfte richtig? Schau dir die Folien mit Fehlern noch einmal an."
        return (self.mc("quiz", qs) + '<div class="total"><button class="btn showtotal">Mein Ergebnis anzeigen</button><div class="totalout"></div></div>'
                f'<p class="hint" style="margin-top:14px;font-size:20px">{txt}</p>')

    def abgabe_slide(self):
        return ('<div class="abg"><div class="l"><p class="lead" style="margin-bottom:8px">Deine Abgabe. <b>A</b>: Text kopieren und in EduPage abgeben. '
                '<b>B</b>: QR-Code der Lehrkraft zeigen.</p><pre id="abgtext"></pre><div class="taskbar"><button class="btn" id="abgcopy">Text kopieren</button>'
                '<button class="btn ghost" id="abgnew">Aktualisieren</button><div class="fb" id="abgfb"></div></div></div>'
                '<div class="r"><div class="qrbox" id="abgqr"></div><p class="hint" style="margin-top:10px">Nur die Lehrkraft scannt. Nichts wird ins Internet geschickt.</p></div></div>')

    def html(self):
        js = A.JS.replace("const mx=34;", f"const mx={self.mx};").replace("'advent6'", f"'{self.ls_key}'")
        if self.solve_resets:
            for a, b in PATCH_SOLVE:
                assert a in js, a
                js = js.replace(a, b)
        js = f"const LSK='{self.ls_key}',H0=location.hash;" + js + EXTRA_JS
        if self.gates:
            js += GATE_JS
        if self.abgabe:
            qrjs = open(os.path.join(HERE, "qr_encoder.js"), encoding="utf-8").read()
            js += qrjs + ABGABE_JS.replace("__TITLE__", self.title).replace("__KEY__", self.ls_key).replace(
                "__WRITES__", repr([[w, l] for w, l in self.writes])).replace("__MAXES__", str(self.mx))
        return (f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8">\n'
                '<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">\n'
                f'<meta name="apple-mobile-web-app-capable" content="yes">\n<title>{self.page_title}</title>\n'
                f'{A.STYLE}{A.EXTRA_CSS}{EXTRA}</head>\n<body><div id="wrap"><div id="stage">{"".join(self.slides)}\n'
                '<div class="gate" id="gate">Erst die Aufgabe auf dieser Folie lösen – dann geht es weiter.</div>'
                '<div id="nav"><button id="prev">◀ Zurück</button><div id="dots"></div><div id="score">Punkte: <b>0</b></div><button id="next">Weiter ▶</button></div>\n'
                f'</div></div><div id="lk"></div>\n<script>{js}</script></body></html>')


EXTRA_JS = r"""
// Schreibaufgaben + Beispiel
const WR={};try{Object.assign(WR,JSON.parse(localStorage.getItem(LSK+'-w')||'{}'))}catch(e){}
document.querySelectorAll('textarea[data-w]').forEach(t=>{t.value=WR[t.dataset.w]||'';t.addEventListener('input',()=>{WR[t.dataset.w]=t.value;try{localStorage.setItem(LSK+'-w',JSON.stringify(WR))}catch(e){}})});
document.querySelectorAll('.showmodel').forEach(b=>b.onclick=()=>{const t=b.closest('.slide').querySelector('textarea[data-w]');
 if(t&&t.value.trim().length<+(t.dataset.min||0)){b.textContent='Erst selbst schreiben!';setTimeout(()=>b.textContent='Mit dem Beispiel vergleichen',1800);return}
 b.parentElement.querySelector('.model').classList.add('show')});
"""

GATE_JS = r"""
// Schleusen: Weiter erst, wenn die Aufgabe der Folie bearbeitet ist
function gateOK(s){if(!s.dataset.gate)return true;
 for(const tb of s.querySelectorAll('.taskbar[data-task]')){if(!s.querySelector('.taskbar[data-task="'+tb.dataset.task+'"] .fb').textContent)return false}
 for(const g of s.querySelectorAll('.mcgrid')){if(g.querySelectorAll('.mc.done').length<g.children.length)return false}
 for(const t of s.querySelectorAll('textarea[data-w]')){if(t.value.trim().length<+(t.dataset.min||0))return false}
 return true}
const _go=go;let maxOpen=0;
go=function(i){if(i>cur){for(let k=cur;k<i;k++){if(!gateOK(slides[k])){const g=document.getElementById('gate');g.classList.add('on');setTimeout(()=>g.classList.remove('on'),2200);_go(k);return}}}_go(i)};
document.getElementById('next').onclick=()=>go(cur+1);document.getElementById('prev').onclick=()=>go(cur-1);
[...dots.children].forEach((d,j)=>d.onclick=()=>go(j));
"""

ABGABE_JS = r"""
// Abgabe (Text + QR) und Lehrkraft-Ansicht (#lk)
const AB_TITLE='__TITLE__',LKK='__KEY__-lk',WLIST=__WRITES__,MXALL=__MAXES__;
const nm=document.getElementById('sname');if(nm){try{nm.value=localStorage.getItem(LSK+'-n')||''}catch(e){}nm.addEventListener('input',()=>{try{localStorage.setItem(LSK+'-n',nm.value)}catch(e){}});
 ['pointerdown','keydown'].forEach(ev=>nm.addEventListener(ev,e=>e.stopPropagation()))}
function esc(s){return String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]))}
function payload(cut){const w={};WLIST.forEach(([id])=>{w[id]=(WR[id]||'').slice(0,cut)});
 const tot=Object.values(scores).reduce((a,b)=>a+b,0);return {n:(nm&&nm.value.trim())||'ohne Namen',e:Date.now(),p:tot,m:MXALL,s:scores,w}}
function b64u(b){let s='';for(let i=0;i<b.length;i++)s+=String.fromCharCode(b[i]);return btoa(s).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'')}
function unb64u(s){s=s.replace(/-/g,'+').replace(/_/g,'/');while(s.length%4)s+='=';const b=atob(s),u=new Uint8Array(b.length);for(let i=0;i<b.length;i++)u[i]=b.charCodeAt(i);return u}
function pipe(bytes,st){return new Response(new Blob([bytes]).stream().pipeThrough(st)).arrayBuffer().then(b=>new Uint8Array(b))}
function pack(o){const raw=new TextEncoder().encode(JSON.stringify(o));
 if(typeof CompressionStream!=='undefined')return pipe(raw,new CompressionStream('deflate-raw')).then(z=>'z'+b64u(z)).catch(()=>'j'+b64u(raw));return Promise.resolve('j'+b64u(raw))}
function unpack(str){const b=unb64u(str.slice(1));const p=str[0]==='z'?pipe(b,new DecompressionStream('deflate-raw')):Promise.resolve(b);return p.then(x=>JSON.parse(new TextDecoder().decode(x)))}
const base=()=>location.href.split('#')[0];
function abgText(){const o=payload(2000);let t=AB_TITLE+'\nName: '+o.n+'\nDatum: '+new Date().toLocaleString('de-DE')+'\nPunkte: '+o.p+' von '+o.m+'\n';
 WLIST.forEach(([id,l])=>{t+='\n'+l+':\n'+(o.w[id]||'(leer)')+'\n'});return t}
function renderAbgabe(){const pre=document.getElementById('abgtext');if(!pre)return;pre.textContent=abgText();
 const box=document.getElementById('abgqr');const cuts=[600,350,200,100];
 (function at(k){pack(payload(cuts[k])).then(code=>{const url=base()+'#r='+code;try{box.innerHTML=QR.svg(url)}catch(e){if(k+1<cuts.length)return at(k+1);box.textContent='Zu viel Text für den QR-Code – nutze Variante A.'}})})(0)}
const abs=document.getElementById('abgtext');if(abs){const sl=abs.closest('.slide');new MutationObserver(()=>{if(sl.classList.contains('on'))renderAbgabe()}).observe(sl,{attributes:true});
 document.getElementById('abgnew').onclick=renderAbgabe;
 document.getElementById('abgcopy').onclick=()=>{const t=abgText(),fb=document.getElementById('abgfb');
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(()=>{fb.className='fb good';fb.textContent='Kopiert! Jetzt in EduPage einfügen.'})
  .catch(()=>{const r=document.createRange();r.selectNodeContents(abs);const s=getSelection();s.removeAllRanges();s.addRange(r);fb.className='fb mid';fb.textContent='Text ist markiert – tippe auf „Kopieren“.'})}}
function lkLoad(){try{return JSON.parse(localStorage.getItem(LKK)||'[]')}catch(e){return []}}
function lkSave(l){try{localStorage.setItem(LKK,JSON.stringify(l))}catch(e){}}
function lkShow(h){document.body.classList.add('lkmode');document.getElementById('lk').innerHTML=h}
function lkList(){const l=lkLoad();let h='<h2>'+esc(AB_TITLE)+' · Lehrkraft-Ansicht</h2><p class="noprint">Abgaben werden nur auf diesem Gerät gespeichert. Neuen Code scannen = neuer Eintrag.</p>'+
 '<table><tr><th>Name</th><th>Zeit</th><th>Punkte</th>'+WLIST.map(([i,l])=>'<th>'+esc(l)+'</th>').join('')+'</tr>';
 l.forEach(r=>{h+='<tr><td>'+esc(r.n)+'</td><td>'+new Date(r.e).toLocaleString('de-DE')+'</td><td>'+r.p+' / '+r.m+'</td>'+WLIST.map(([i])=>'<td>'+esc(r.w[i]||'')+'</td>').join('')+'</tr>'});
 h+='</table><p class="noprint"><button class="btn" id="lkcsv">CSV exportieren</button> <button class="btn ghost" id="lkpr">Drucken / PDF</button> <button class="btn ghost" id="lkdel">Liste leeren</button> <button class="btn ghost" id="lkback">Zur Präsentation</button></p>';
 lkShow(h);
 document.getElementById('lkpr').onclick=()=>window.print();document.getElementById('lkback').onclick=()=>{location.hash='';document.body.classList.remove('lkmode')};
 document.getElementById('lkcsv').onclick=()=>{const q=s=>'"'+String(s).replace(/"/g,'""')+'"';let c=['Name','Zeit','Punkte','Max'].concat(WLIST.map(x=>x[1])).map(q).join(';')+'\n';
  l.forEach(r=>{c+=[r.n,new Date(r.e).toLocaleString('de-DE'),r.p,r.m].concat(WLIST.map(([i])=>r.w[i]||'')).map(q).join(';')+'\n'});
  const a=document.createElement('a');a.href=URL.createObjectURL(new Blob(['﻿'+c],{type:'text/csv'}));a.download='abgaben.csv';a.click()};
 const d=document.getElementById('lkdel');let armed=0;d.onclick=()=>{if(!armed){armed=1;d.textContent='Wirklich löschen? Noch einmal tippen.';setTimeout(()=>{armed=0;d.textContent='Liste leeren'},4000);return}lkSave([]);lkList()}}
function route(h0){const h=typeof h0==='string'?h0:location.hash;
 if(h.indexOf('#r=')===0){lkShow('<p>Abgabe wird geladen …</p>');unpack(h.slice(3)).then(r=>{const l=lkLoad();if(!l.find(x=>x.n===r.n&&x.e===r.e)){l.push(r);lkSave(l)}
  let s='<h2>Abgabe: '+esc(r.n)+'</h2><p>'+new Date(r.e).toLocaleString('de-DE')+' · Punkte: <b>'+r.p+' / '+r.m+'</b> (gespeichert)</p>';
  WLIST.forEach(([i,lb])=>{s+='<b>'+esc(lb)+'</b><div class="a">'+esc(r.w[i]||'(leer)')+'</div>'});
  s+='<p class="noprint"><button class="btn" id="lkall">Alle Abgaben</button></p>';lkShow(s);document.getElementById('lkall').onclick=()=>{location.hash='#lk'}})
  .catch(()=>lkShow('<p>Code konnte nicht gelesen werden.</p>'));return}
 if(h==='#lk')return lkList()}
addEventListener('hashchange',()=>route());route(H0);
"""


# ====================================================================== A4-Blätter
SHEET_CSS = f"""
@font-face{{font-family:CR;src:url(file://{FONTDIR}/ComicRelief-Regular.ttf)}}
@font-face{{font-family:CR;src:url(file://{FONTDIR}/ComicRelief-Bold.ttf);font-weight:700}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}
body{{margin:0;font-family:CR,"Comic Sans MS",sans-serif;color:#2d2a26;font-size:11.5pt;line-height:1.38}}
.page{{width:210mm;height:297mm;padding:12mm 14mm 11mm;position:relative;overflow:hidden;page-break-after:always;display:flex;flex-direction:column}}
.page.land{{width:297mm;height:210mm}}
.page:last-child{{page-break-after:auto}}
.page>*{{flex-shrink:0}}
.hd{{display:flex;align-items:center;gap:6mm;border-bottom:2.5px solid #2d2a26;padding-bottom:3mm;margin-bottom:4mm}}
.hd .t{{flex:1}}.hd .k{{font-size:9pt;letter-spacing:.08em;text-transform:uppercase;color:#c8553d;font-weight:700}}
.hd h1{{font-size:20pt;margin:0;line-height:1.1}}.hd .ic{{width:20mm;height:20mm;flex:none}}.hd .ic svg{{width:100%;height:100%}}
.nm{{display:flex;gap:8mm;font-size:10.5pt;margin-bottom:4mm}}.nm span{{flex:1;border-bottom:1.5px solid #2d2a26;padding-bottom:1mm}}.nm span.s{{flex:.45}}
.task{{margin:0 0 4mm}}.task .q{{display:flex;gap:3mm;font-weight:700;margin-bottom:2mm}}
.task .n{{flex:none;width:7mm;height:7mm;border-radius:50%;background:#2d2a26;color:#fff;display:flex;align-items:center;justify-content:center;font-size:10pt}}
.ws{{border:2px solid #2d2a26;border-radius:4mm;padding:2mm 4mm;margin:2mm 0 3mm;font-size:10.5pt;background:#fff8e1}}
.ws b{{color:#a36a00}}.ws i{{font-style:normal;display:inline-block;margin:0 3mm 0 0}}
.dots{{border:1.5px solid #d6cab4;border-radius:3mm;background-image:radial-gradient(#bfb29a 0.6px,transparent 0.7px);background-size:5mm 5mm;background-position:2.5mm 2.5mm}}
.lines{{background-image:linear-gradient(transparent calc(100% - 1px),#bfb29a 1px);background-size:100% 8mm}}
table.t{{width:100%;border-collapse:collapse;font-size:10.5pt}}table.t th,table.t td{{border:1.5px solid #2d2a26;padding:1.8mm 2.5mm;vertical-align:top;text-align:left}}
table.t th{{background:#f3e6cc}}
.box{{border:2px solid #2d2a26;border-radius:3mm;padding:2.5mm 4mm;background:#fff}}
.merke{{border:2.5px solid #2d2a26;border-radius:3mm;padding:3mm 4mm;background:#ffe9a8}}
.sol{{color:#2d6a1f;font-weight:700}}
.cards{{display:grid;gap:2.5mm}}.card{{border:1.8px solid #2d2a26;border-radius:2.5mm;padding:1.8mm 3mm;display:flex;gap:3mm;align-items:center;background:#fff;font-size:10.5pt}}
.sq{{flex:none;width:9mm;height:9mm;border:1.8px solid #2d2a26;border-radius:2mm;display:flex;align-items:center;justify-content:center;font-weight:700}}
.gap{{display:inline-block;min-width:30mm;border-bottom:1.5px solid #2d2a26;text-align:center;padding:0 1mm}}
.foot{{margin-top:auto;font-size:8.5pt;color:#8a7c67;display:flex;justify-content:space-between;padding-top:2mm}}
.row{{display:flex;gap:5mm}}.row>*{{flex:1}}
.pic svg{{width:100%;height:100%}}
h2{{font-size:13pt;margin:2mm 0}}h3{{font-size:12pt;margin:1mm 0}}
.opt{{font-size:9.5pt;color:#6b6258;font-weight:400}}
.vp td,.vp th{{font-size:9.6pt;padding:1.4mm 2mm}}.vp{{margin-bottom:3mm}}
.small{{font-size:9.6pt}}
"""


def page(kicker, title, body, icon="", name=True, foot="", land=False, nameline=True):
    ic = f'<div class="ic">{icon}</div>' if icon else ""
    nm = '<div class="nm"><span>Name:</span><span class="s">Klasse:</span><span class="s">Datum:</span></div>' if name else ""
    return (f'<div class="page{" land" if land else ""}"><div class="hd"><div class="t"><div class="k">{kicker}</div><h1>{title}</h1></div>{ic}</div>'
            f'{nm}{body}<div class="foot"><span>{foot}</span><span>Kath. Religionslehre · GAMS</span></div></div>')


def task(n, q, body="", opt=""):
    o = f' <span class="opt">{opt}</span>' if opt else ""
    return f'<div class="task"><div class="q"><span class="n">{n}</span><span>{q}{o}</span></div>{body}</div>'


def ws(words, label="Wortspeicher"):
    return f'<div class="ws"><b>{label}:</b> ' + " ".join(f"<i>{w}</i>" for w in words) + "</div>"


def dots(h_mm):
    return f'<div class="dots" style="height:{h_mm}mm"></div>'


def doc(pages, title="Blatt"):
    return f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>{title}</title><style>{SHEET_CSS}</style></head><body>{"".join(pages)}</body></html>'


def pdf(html_str, out_pdf, landscape=False):
    from playwright.sync_api import sync_playwright
    if landscape:
        html_str = html_str.replace("</style>", "@page{size:A4 landscape}</style>", 1)
    tmp = out_pdf[:-4] + ".html"
    open(tmp, "w", encoding="utf-8").write(html_str)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page()
        pg.goto("file://" + os.path.abspath(tmp)); pg.wait_for_timeout(400)
        # Überlauf-Kontrolle: Inhalt darf nicht über die Seite hinaus
        over = pg.evaluate("""()=>[...document.querySelectorAll('.page')].map((p,i)=>{const f=p.querySelector('.foot').getBoundingClientRect();
            return f.bottom>p.getBoundingClientRect().bottom+0.5?(i+1)+':'+Math.round((f.bottom-p.getBoundingClientRect().bottom)/3.78)+'mm':0}).filter(x=>x)""")
        pg.pdf(path=out_pdf, format="A4", print_background=True, prefer_css_page_size=True)
        b.close()
    if over:
        print("WARNUNG Überlauf auf Seite(n)", over, "in", out_pdf)
    return over


# ====================================================================== Szenen (Messe)
WHITE = "#fffdf6"


def altarraum(uid="ar", evangelium=False):
    """Altarraum: Kreuz, Altar mit Kerzen, Ambo mit Lektionar; optional Priester am Ambo."""
    o = f'<rect x="0" y="0" width="400" height="300" fill="#f7efe0" stroke="none"/>'
    o += f'<path d="M70 300 V120 Q70 40 200 30 Q330 40 330 120 V300" fill="#efe2c8"/>'
    o += f'<path d="M0 236 H400 V300 H0 Z" fill="{STONE}"/><path d="M40 222 H360 V236 H40 Z" fill="#e6d8bd"/>'
    o += place(obj("kreuz", uid + "k"), 160, 22, 80, 96)
    o += place(obj("altar", uid + "a"), 138, 118, 124, 118)
    o += place(obj("ambo", uid + "m"), 24, 120, 92, 112)
    o += place(obj("osterkerze", uid + "o"), 318, 102, 60, 130)
    if evangelium:
        o += fig(120, 222, WHITE, None, .95, extra=f'<path d="M108 186 L132 186" stroke="{GREEN}" stroke-width="6"/>')
    return A.sv(o, "0 0 400 300", uid)


def teil_icon(k, uid):
    return {"eroeffnung": obj("kreuz", uid), "wort": obj("lektionar", uid), "mahl": obj("kelch", uid), "sendung": obj("kirchturm", uid)}[k]
