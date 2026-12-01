"""Adventstagebuch Klasse 6 (GAMS) als Druck-Broschüre.
Aufruf: python3 _tools/build_advent6_heft.py [ausgabeordner]
Erzeugt: Adventstagebuch_Kl6_A5_Einzelseiten.pdf (28 Seiten A5)
         Adventstagebuch_Kl6_Druck_A4_Duplex.pdf (7 Blatt A4 hoch, Rückseiten 180° gedreht,
         beidseitig, Bindung lange Kante, 100 %)."""
import html, os, sys
from copy import deepcopy
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from advent6_texte import TAGE, WOCHEN, BASE
from qr import qr_svg

OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.getcwd(), "qr_out", "advent6"))
os.makedirs(OUT, exist_ok=True)
GF = "/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/"
IF = "/usr/share/fonts/opentype/inter/"
FARBE = {"violett": ("#5b3f7d", "Violett"), "rosa": ("#c0587e", "Rosa"), "weiss": ("#ffffff", "Weiß"), "gold": ("#b08a2e", "Violett · Weiß")}
TYP = {"detektiv": "Bibel-Detektiv", "meinung": "Deine Meinung", "challenge": "Challenge"}

def ico(kind, size=13):
    p = {
     "detektiv": '<circle cx="10" cy="10" r="6"/><path d="M14.5 14.5 20 20"/>',
     "meinung": '<path d="M4 5h16v10h-9l-4 4v-4H4z"/>',
     "challenge": '<circle cx="12" cy="12" r="8.5"/><path d="M8 12.2l2.8 2.8L16.5 9"/>',
     "qr": '<rect x="6" y="2.5" width="12" height="19" rx="2"/><path d="M10.5 18.5h3"/>',
    }[kind]
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{p}</svg>')

CSS = f"""
@font-face{{font-family:Crimson;src:url(file://{GF}CrimsonText-Regular.ttf)}}
@font-face{{font-family:Crimson;font-style:italic;src:url(file://{GF}CrimsonText-Italic.ttf)}}
@font-face{{font-family:Crimson;font-weight:600;src:url(file://{GF}CrimsonText-SemiBold.ttf)}}
@font-face{{font-family:Crimson;font-weight:600;font-style:italic;src:url(file://{GF}CrimsonText-SemiBoldItalic.ttf)}}
@font-face{{font-family:Inter;src:url(file://{IF}Inter-Regular.otf)}}
@font-face{{font-family:Inter;font-weight:500;src:url(file://{IF}Inter-Medium.otf)}}
@font-face{{font-family:Inter;font-weight:600;src:url(file://{IF}Inter-SemiBold.otf)}}
@font-face{{font-family:Inter;font-weight:300;src:url(file://{IF}Inter-Light.otf)}}
@page{{size:148mm 210mm;margin:0}}
*{{box-sizing:border-box}}html,body{{margin:0}}
body{{font-family:Crimson,serif;color:#262320;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:148mm;height:210mm;padding:11mm 12mm 9mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden;position:relative;--acc:#5b3f7d}}
.sans{{font-family:Inter,sans-serif}}
.meta{{display:flex;justify-content:space-between;align-items:center;font-family:Inter;font-size:6.6pt;letter-spacing:.14em;text-transform:uppercase;color:#6b645c;padding-bottom:2.2mm;border-bottom:.3mm solid #262320}}
.meta b{{font-weight:600;color:#262320}}
.sw{{display:inline-flex;align-items:center;gap:1.6mm}}.sw i{{display:inline-block;width:3mm;height:3mm;border-radius:50%;border:.25mm solid #262320}}
.head{{display:flex;gap:4mm;align-items:flex-end;margin:4mm 0 1mm}}
.num{{font-size:50pt;line-height:.78;color:var(--acc);font-weight:400;min-width:17mm}}
.date{{font-family:Inter;font-size:7.6pt;color:#6b645c;letter-spacing:.04em;margin-bottom:1mm}}
h1{{font-size:20pt;line-height:1.02;margin:0;font-weight:600}}
.fest{{font-family:Inter;font-size:7pt;color:var(--acc);font-weight:600;margin:2.2mm 0 0;letter-spacing:.02em}}
.imp{{font-size:10.6pt;line-height:1.36;margin:3.2mm 0 0;hyphens:auto;text-align:left}}
.cit{{margin:3.4mm 0 0;padding:1mm 0 1mm 4mm;border-left:.9mm solid var(--acc);font-style:italic;font-size:11.4pt;line-height:1.3}}
.cit small{{font-style:normal;font-family:Inter;font-size:6.8pt;color:#6b645c;margin-left:1.5mm;letter-spacing:.05em}}
.task{{flex:1;display:flex;flex-direction:column;margin-top:4mm;border:.3mm solid #262320;border-radius:2.4mm;padding:3.2mm 4mm 3mm;min-height:0}}
.tl{{display:flex;align-items:center;gap:1.6mm;font-family:Inter;font-weight:600;font-size:6.8pt;letter-spacing:.14em;text-transform:uppercase;color:var(--acc)}}
.tt{{font-family:Inter;font-size:8.6pt;line-height:1.42;margin:1.6mm 0 1.2mm}}
.tt b{{font-weight:600}}
.fld{{display:flex;align-items:flex-end;gap:2mm;height:8mm;border-bottom:.25mm solid #9a948c;font-family:Inter;font-size:7pt;color:#6b645c;padding-bottom:.8mm}}
.fld span{{white-space:nowrap}}
.lines{{flex:1;background:repeating-linear-gradient(to bottom,transparent 0,transparent 7.6mm,#9a948c 7.6mm,#9a948c 7.85mm);min-height:8mm}}
.qr{{display:flex;gap:3mm;align-items:center;margin-top:2.6mm;padding-top:2.6mm;border-top:.25mm dashed #9a948c}}
.qr .code{{width:22mm;height:22mm;flex:none}}.qr .code svg{{width:100%;height:100%;display:block}}
.qr div{{font-family:Inter;font-size:7.4pt;line-height:1.4;color:#3d3833}}.qr b{{font-weight:600;display:block;font-size:8.2pt;color:#262320}}
.foot{{display:flex;justify-content:space-between;align-items:center;margin-top:2.6mm;font-family:Inter;font-size:6.8pt;color:#6b645c}}
.box{{display:inline-block;width:3.2mm;height:3.2mm;border:.3mm solid #262320;border-radius:.6mm;vertical-align:-.6mm;margin-right:1.4mm}}
.sig{{font-weight:600;color:var(--acc)}}
/* Umschlag */
.cover{{padding:14mm 14mm 12mm;justify-content:space-between}}
.kick{{font-family:Inter;font-size:7pt;letter-spacing:.24em;text-transform:uppercase;color:#6b645c}}
.ttl{{font-size:44pt;line-height:.92;font-weight:400;margin:4mm 0 0;letter-spacing:-.01em}}
.ttl em{{color:#5b3f7d;font-style:italic}}
.sub{{font-size:12.5pt;font-style:italic;color:#4a453f;margin-top:4mm;line-height:1.3}}
.namef{{font-family:Inter;font-size:7.4pt;color:#6b645c;display:flex;gap:6mm}}
.namef div{{flex:1;border-bottom:.3mm solid #262320;padding-bottom:1mm;height:9mm;display:flex;align-items:flex-end}}
.weeks{{font-family:Inter;font-size:7.4pt;line-height:1.75;color:#3d3833;border-top:.3mm solid #262320;padding-top:3mm}}
.weeks b{{font-weight:600;color:#262320;display:inline-block;width:16mm}}
/* Seite 2 */
h2{{font-size:17pt;margin:0 0 2.5mm;font-weight:600}}
.how{{font-family:Inter;font-size:8.5pt;line-height:1.5}}
.how p{{margin:0 0 2mm}}
.types{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:2.4mm;margin:2.6mm 0 3mm}}
.types div{{border:.3mm solid #262320;border-radius:2mm;padding:2.6mm 2.6mm;font-family:Inter;font-size:7.5pt;line-height:1.38}}
.types b{{display:flex;align-items:center;gap:1.2mm;font-weight:600;font-size:6.8pt;letter-spacing:.1em;text-transform:uppercase;color:#5b3f7d;margin-bottom:1mm}}
.trk{{margin-top:auto}}
.trk h3{{font-family:Inter;font-size:7pt;letter-spacing:.18em;text-transform:uppercase;margin:0 0 2.4mm;font-weight:600}}
.row{{display:flex;align-items:stretch;gap:1.4mm;margin-bottom:3.2mm}}
.cell{{width:10.2mm;height:13mm;border:.3mm solid #262320;border-radius:1.2mm;font-family:Inter;font-size:6.2pt;color:#6b645c;padding:.7mm 1mm;position:relative}}
.cell.q::after{{content:"";position:absolute;right:1mm;top:1mm;width:1.6mm;height:1.6mm;border-radius:50%;background:#5b3f7d}}
.stamp{{flex:1;border:.3mm dashed #262320;border-radius:1.2mm;font-family:Inter;font-size:6.4pt;line-height:1.3;color:#6b645c;padding:.8mm 1.4mm;min-width:22mm}}
.stamp b{{color:#262320;font-weight:600;display:block}}
.sun{{display:grid;grid-template-columns:repeat(4,1fr);gap:2mm;margin-top:3.5mm;border-top:.3mm solid #262320;padding-top:3mm;font-family:Inter;font-size:7pt;color:#6b645c;line-height:1.35}}
.sun b{{display:block;color:#262320;font-weight:600;font-size:7.6pt}}.sun i{{display:block;width:100%;height:1.4mm;border-radius:.7mm;margin-bottom:1.6mm}}
.lg{{font-family:Inter;font-size:6.4pt;color:#6b645c}}
/* Weihnachten / Rückseite */
.xmas{{padding:16mm 14mm 12mm}}
.big{{font-size:38pt;line-height:.95;margin:6mm 0 5mm;font-weight:400}}
.back{{justify-content:space-between;align-items:center;text-align:center;padding:20mm 14mm 13mm}}
.imp2{{font-family:Inter;font-size:6.6pt;color:#6b645c;letter-spacing:.03em}}
"""

def orn(w=70, col="#5b3f7d"):
    """Adventskranz als ruhige Linienzeichnung: Ring in Aufsicht, vier Kerzen, zwei brennen."""
    import math
    cx, cy, rx, ry = 50, 74, 38, 11
    def leaves(front):
        out = ""
        for i in range(40):
            a = math.radians(i * 9)
            if (math.sin(a) > 0) != front: continue
            x, y = cx + rx * math.cos(a), cy + ry * math.sin(a)
            ang = math.degrees(math.atan2(ry * math.cos(a), -rx * math.sin(a)))
            for off, sgn in ((0, 1), (4.5, -1)):
                xx, yy = x + off * math.cos(math.radians(ang)) * .2, y
                out += (f'<path d="M{xx:.1f} {yy:.1f} q3 {-2.6*sgn:.1f} 7 0 q-4 {1.8*sgn:.1f} -7 0z" '
                        f'transform="rotate({ang + 28*sgn:.0f} {xx:.1f} {yy:.1f})"/>')
        return out
    def candle(x, base, h, lit):
        c = f'<path d="M{x-3.4} {base} V{base-h} H{x+3.4} V{base}" fill="#fff"/><path d="M{x} {base-h} v-3"/>'
        if lit:
            c += f'<path d="M{x} {base-h-14} q4.6 5.6 0 9.6 q-4.6 -4 0 -9.6z" fill="{col}"/>'
        return c
    back = candle(36, cy - 6, 30, 0) + candle(64, cy - 6, 30, 0)
    front = candle(22, cy + 5, 30, 1) + candle(78, cy + 5, 30, 0)
    return (f'<svg width="{w}mm" viewBox="0 6 100 92" fill="none" stroke="{col}" stroke-width=".75" '
            f'stroke-linecap="round" stroke-linejoin="round">'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/>{leaves(False)}{back}{leaves(True)}{front}</svg>')

def cover():
    wk = "".join(f'<div><b>{WOCHEN[k][0]}</b>{WOCHEN[k][1]} – {WOCHEN[k][2]}</div>' for k in WOCHEN)
    return (f'<section class="pg cover"><div><div class="kick">Katholische Religion · Klasse 6 · Advent 2026</div>'
            f'<div class="ttl">Advents&shy;<br><em>tagebuch</em></div>'
            f'<div class="sub">24 Tage. 24 Fragen.<br>Fünf Minuten am Tag für das, was ankommt.</div></div>'
            f'<div style="text-align:center">{orn(78)}</div>'
            f'<div><div class="weeks">{wk}</div>'
            f'<div class="namef" style="margin-top:6mm"><div>Name</div><div style="flex:.45">Klasse</div></div></div></section>')

def page2():
    qd = {d["t"] for d in TAGE if d.get("qr")}
    def cells(a, b):
        return "".join(f'<div class="cell{" q" if t in qd else ""}">{t}</div>' for t in range(a, b + 1))
    rows = [(1, 9, "Do, 10.12."), (10, 16, "Do, 17.12."), (17, 24, "Do, 14.01.")]
    trk = "".join(f'<div class="row">{cells(a, b)}<div class="stamp"><b>{d}</b>Unterschrift</div></div>' for a, b, d in rows)
    return (f'<section class="pg"><div class="meta"><b>So funktioniert’s</b><span>Advent 2026</span></div>'
            f'<div style="margin-top:4.5mm"><h2>Jeden Tag eine Seite</h2><div class="how">'
            f'<p>Vom 1. bis 24. Dezember gibt es für jeden Tag einen kurzen Impuls und eine Aufgabe. '
            f'Mehr als fünf Minuten brauchst du dafür nicht. Hast du einen Tag verpasst, hol ihn einfach nach.</p></div>'
            f'<div class="types"><div><b>{ico("detektiv",11)} Bibel-Detektiv</b>Schlag die Stelle selbst nach und schreib die Antwort heraus.</div>'
            f'<div><b>{ico("meinung",11)} Deine Meinung</b>Hier gibt es kein Richtig oder Falsch – nur ehrlich soll es sein.</div>'
            f'<div><b>{ico("challenge",11)} Challenge</b>Nicht nur schreiben, sondern tun. Notiere danach kurz, wie es war.</div></div>'
            f'<div class="how"><p><b>Bibelstellen finden:</b> „Lk 1,38“ heißt: Lukas-Evangelium, Kapitel 1, Vers 38. '
            f'Auf dem iPad: <b>bibleserver.com</b>, Übersetzung <b>EU</b> (Einheitsübersetzung 2016).</p>'
            f'<p><b>QR-Codes:</b> An vier Tagen führt ein Code zu einer kurzen Seite mit Quiz auf dem iPad.</p>'
            f'<p><b>Farbe des Tages:</b> Oben rechts steht die liturgische Farbe – Violett für den Advent, '
            f'Rosa am 3. Advent, Weiß an Hochfesten und an Weihnachten.</p></div>'
            f'<div class="sun">' + "".join(f'<div><i style="background:{c}"></i><b>{n}</b>{d}</div>' for n, d, c in
              [("1. Advent", "29. November", "#5b3f7d"), ("2. Advent", "6. Dezember", "#5b3f7d"),
               ("3. Advent", "13. Dezember", "#c0587e"), ("4. Advent", "20. Dezember", "#5b3f7d")]) + '</div></div>'
            f'<div class="trk"><h3>Mein Challenge-Tracker</h3>'
            f'<div class="lg" style="margin:-1mm 0 2.4mm">Kreuz das Feld an, wenn du die Aufgabe des Tages erledigt hast. '
            f'Jeden Donnerstag im Unterricht gibt es eine Unterschrift. Punkt = Tag mit QR-Code.</div>{trk}</div></section>')

def day(d):
    col, cname = FARBE[d["farbe"]]
    acc = "#5b3f7d" if d["farbe"] == "weiss" else col
    wk = WOCHEN[d["w"]]
    sw = f'<span class="sw"><i style="background:{col}"></i>{cname}</span>'
    if d["farbe"] == "gold":
        sw = (f'<span class="sw"><i style="background:#5b3f7d"></i>Violett · '
              f'<i style="background:#fff"></i>abends Weiß</span>')
    out = f'<section class="pg" style="--acc:{acc}"><div class="meta"><span><b>{wk[0]}</b> · {wk[1]}</span>{sw}</div>'
    out += (f'<div class="head"><div class="num">{d["t"]}</div><div><div class="date">{d["wt"]}, {d["t"]}. Dezember 2026</div>'
            f'<h1>{d["titel"]}</h1></div></div>')
    if d.get("fest"):
        out += f'<div class="fest">{d["fest"]}</div>'
    if d.get("zitat"):
        out += f'<div class="cit">{d["zitat"][0]}<small>{d["zitat"][1]}</small></div>'
    out += f'<p class="imp">{d["impuls"]}</p>'
    out += f'<div class="task"><div class="tl">{ico(d["typ"])} {TYP[d["typ"]]}</div><div class="tt">{d["aufgabe"]}</div>'
    for f in d.get("felder", []):
        out += f'<div class="fld"><span>{f}:</span></div>'
    out += '<div class="lines"></div>'
    if d.get("qr"):
        path, title = d["qr"]
        out += (f'<div class="qr"><div class="code">{qr_svg(BASE + path)}</div><div><b>{title}</b>'
                f'Scanne den Code mit dem iPad: kurze Seite mit Quiz zum Weiterentdecken.</div></div>')
    out += '</div>'
    sig = f'<span class="sig">Heute im Unterricht: Unterschrift für {d["unterschrift"]}</span>' if d.get("unterschrift") and "Ferien" not in d["unterschrift"] else ""
    out += (f'<div class="foot"><span><span class="box"></span>Erledigt – Feld {d["t"]} im Tracker ankreuzen</span>'
            f'{sig}<span>{d["t"] + 2}</span></div></section>')
    return out

def xmas():
    return (f'<section class="pg xmas" style="--acc:#b08a2e"><div class="meta"><b>25. Dezember</b><span class="sw"><i style="background:#fff"></i>Weiß</span></div>'
            f'<div class="big">Frohe<br><em style="color:#b08a2e">Weihnachten!</em></div>'
            f'<p class="imp" style="margin-top:0">Weihnachten ist mehr als ein Abend. Die Weihnachtszeit dauert bis zum Fest der '
            f'Taufe des Herrn am 10. Januar 2027.</p>'
            f'<p class="imp">Viele orthodoxe Christen feiern Weihnachten am 7. Januar, weil sie für die Feste den älteren '
            f'julianischen Kalender verwenden.</p>'
            f'<div class="task" style="--acc:#b08a2e"><div class="tl">{ico("meinung")} Mein Rückblick</div>'
            f'<div class="fld"><span>Mein wichtigster Tag war Tag</span></div>'
            f'<div class="fld"><span>weil</span></div><div class="fld"></div>'
            f'<div class="fld"><span>Diese Challenge mache ich weiter:</span></div><div class="fld"></div>'
            f'<div class="fld"><span>Das nehme ich mit:</span></div><div class="lines"></div></div>'
            f'<div class="foot"><span></span><span>27</span></div></section>')

def back():
    return (f'<section class="pg back"><div></div><div>{orn(42)}<div class="big" style="font-size:30pt;margin:6mm 0 0">Advent 2026</div></div>'
            f'<div class="imp2">Impressum: © Hermann Roman Stumpf, Lic. phil., Mag. theol.</div></section>')

def build_html():
    pages = [cover(), page2()] + [day(d) for d in TAGE] + [xmas(), back()]
    assert len(pages) == 28
    return f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'

def impose(src, dst):
    """28 A5-Seiten → 7 Blatt A4 hoch. Vorderseite: Doppelseite 90° gegen Uhrzeigersinn,
    Rückseite: 90° im Uhrzeigersinn (= 180° zur Vorderseite) für Duplex über die lange Kante."""
    from pypdf import PdfReader, PdfWriter, Transformation, PageObject
    r = PdfReader(src); P = r.pages; n = len(P); assert n % 4 == 0
    W, H = 595.276, 841.89            # A4 hoch in pt
    a5w, a5h = 419.528, 595.276       # A5 hoch
    w = PdfWriter()
    def sheet(left, right, ccw):
        pg = PageObject.create_blank_page(width=W, height=H)
        # Doppelseite (Breite 2*a5w = H, Höhe a5h = W) zuerst in Querlage denken
        for idx, x0 in ((left, 0), (right, a5w)):
            if ccw:   # (x,y) -> (W - y, x)
                t = Transformation().translate(x0, 0).rotate(90).translate(W, 0)
            else:     # (x,y) -> (y, H - x)
                t = Transformation().translate(x0, 0).rotate(-90).translate(0, H)
            pg.merge_transformed_page(P[idx], t)
        w.add_page(pg)
    for k in range(n // 4):
        sheet(n - 1 - 2 * k, 2 * k, True)          # z. B. [28 | 1]
        sheet(2 * k + 1, n - 2 - 2 * k, False)     # z. B. [2 | 27]
    w.write(dst)

if __name__ == "__main__":
    from playwright.sync_api import sync_playwright
    hp = os.path.join(OUT, "heft.html"); open(hp, "w", encoding="utf-8").write(build_html())
    a5 = os.path.join(OUT, "Adventstagebuch_Kl6_A5_Einzelseiten.pdf")
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = b.new_page(); pg.goto("file://" + hp); pg.wait_for_timeout(600)
        pg.pdf(path=a5, width="148mm", height="210mm", print_background=True, prefer_css_page_size=True); b.close()
    a4 = os.path.join(OUT, "Adventstagebuch_Kl6_Druck_A4_Duplex.pdf")
    impose(a5, a4)
    print(a5); print(a4)
