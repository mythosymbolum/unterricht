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
import re as _re
import illus as I
from build_advent6 import scene, kranz, johannes_scene, ico as sk

def rolle(uid):
    from illus import INK, LIGHTWOOD, WOOD
    return I.svg(f'<path d="M52 40 H156 V150 H52 Z" fill="#fbf3df"/><path d="M70 70 H140 M70 90 H140 M70 110 H124" stroke-width="2.4"/>'
                 f'<rect x="36" y="30" width="22" height="130" rx="11" fill="{WOOD}"/><rect x="150" y="30" width="22" height="130" rx="11" fill="{WOOD}"/>',
                 vb="0 0 200 200", uid=uid, extra='aria-hidden="true"')

def tall(svg):
    return svg.replace('<svg ', '<svg style="height:100%;width:auto" ', 1)

def BILD(t):
    m = {1: lambda: kranz(1, "d1"), 2: lambda: rolle("d2"), 3: lambda: sk("kerze", "d3"), 4: lambda: scene("barbara"),
         5: lambda: sk("herz", "d5"), 6: lambda: scene("nikolaus"), 7: lambda: sk("fluss", "d7"), 8: lambda: sk("muschel", "d8"),
         9: lambda: I.obj("ambo", "d9"), 10: lambda: johannes_scene("d10"), 11: lambda: sk("korn", "d11"), 12: lambda: sk("kerze", "d12"),
         13: lambda: scene("lucia"), 14: lambda: scene("verkuendigung"), 15: lambda: sk("lilie", "d15"), 16: lambda: scene("maria"),
         17: lambda: sk("buch", "d17"), 18: lambda: sk("engel", "d18"), 19: lambda: sk("stern", "d19"), 20: lambda: kranz(4, "d20"),
         21: lambda: sk("krippe", "d21"), 22: lambda: sk("schaf", "d22"), 23: lambda: sk("geschenk", "d23"), 24: lambda: scene("heiligabend")}
    svg = m[t]()
    return _re.sub(r'<svg ', '<svg preserveAspectRatio="xMidYMid meet" ', svg, count=1)

OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.getcwd(), "qr_out", "advent6"))
os.makedirs(OUT, exist_ok=True)
GF = IF = os.path.join(HERE, "fonts") + "/"   # Crimson Text + Inter (TTF), SIL OFL
FARBE = {"violett": ("#5b3f7d", "Violett"), "rosa": ("#d27a9c", "Rosa"), "weiss": ("#ffffff", "Weiß"), "gold": ("#b08a2e", "Violett · Weiß")}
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
@font-face{{font-family:Inter;src:url(file://{IF}Inter-Regular.ttf)}}
@font-face{{font-family:Inter;font-weight:600;src:url(file://{IF}Inter-SemiBold.ttf)}}
@page{{size:148mm 210mm;margin:0}}
*{{box-sizing:border-box}}html,body{{margin:0}}
body{{font-family:Inter,sans-serif;color:#24211e;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:148mm;height:210mm;padding:11mm 12mm 9mm;display:flex;flex-direction:column;page-break-after:always;overflow:hidden;position:relative;--acc:#5b3f7d}}
.top{{display:flex;justify-content:space-between;align-items:center;font-size:7.4pt;color:#6b645c}}
.pill{{background:#f1eee9;border-radius:10mm;padding:1.2mm 3.2mm;font-weight:600;color:#24211e;letter-spacing:.02em}}
.sw{{display:inline-flex;align-items:center;gap:1.5mm}}.sw i{{width:3mm;height:3mm;border-radius:50%;border:.25mm solid #24211e;display:inline-block}}
.hero{{display:flex;justify-content:space-between;align-items:flex-start;margin-top:5mm}}
.num{{font-family:Crimson;font-size:66pt;line-height:.8;color:var(--acc)}}
.wi{{width:24mm;height:24mm;color:var(--acc);opacity:.85}}
.pic{{width:70mm;height:44mm;display:flex;justify-content:flex-end}}.pic svg{{width:100%;height:100%}}
.hero{{align-items:center!important;margin-top:3mm!important}}
.date{{font-size:8pt;color:#6b645c;margin-top:3mm}}
h1{{font-size:21pt;line-height:1.08;margin:1mm 0 0;font-weight:600;letter-spacing:-.01em}}
.fest{{display:inline-block;margin-top:2.4mm;font-size:7.6pt;font-weight:600;color:var(--acc)}}
.imp{{font-size:11pt;line-height:1.5;margin:3.5mm 0 0}}
.imp b{{font-weight:600}}
.cit{{margin:3.5mm 0 0;font-family:Crimson;font-style:italic;font-size:13.5pt;line-height:1.25;padding-left:3.5mm;border-left:.8mm solid var(--acc)}}
.cit small{{font-family:Inter;font-style:normal;font-size:7pt;color:#6b645c;margin-left:1.5mm}}
.badge{{display:inline-flex;align-items:center;gap:1.6mm;align-self:flex-start;margin-top:6mm;background:#24211e;color:#fff;border-radius:10mm;padding:1.4mm 3.4mm 1.4mm 2.6mm;font-size:7.2pt;font-weight:600;letter-spacing:.12em;text-transform:uppercase}}
.tt{{font-size:11.5pt;line-height:1.4;font-weight:600;margin:2.6mm 0 1mm}}
.fld{{display:flex;align-items:flex-end;height:9mm;border-bottom:.3mm solid #b9b2a8;font-size:8pt;color:#6b645c;padding-bottom:1mm}}
.dots{{flex:1;margin-top:3mm;min-height:10mm;background-image:radial-gradient(circle,#bdb6ac .32mm,transparent .4mm);background-size:5mm 5mm;background-position:-2.5mm -2.5mm}}
.qr{{display:flex;gap:3mm;align-items:center;margin-top:3mm;background:#f1eee9;border-radius:3mm;padding:2.5mm 3mm}}
.qr .code{{width:20mm;height:20mm;flex:none;background:#fff;padding:1mm;border-radius:1mm}}.qr .code svg{{width:100%;height:100%;display:block}}
.qr div{{font-size:8pt;line-height:1.4}}.qr b{{font-weight:600;display:block;font-size:9pt}}
.foot{{display:flex;justify-content:space-between;align-items:center;margin-top:3mm;font-size:7.6pt;color:#6b645c}}
.box{{display:inline-block;width:4mm;height:4mm;border:.35mm solid #24211e;border-radius:1mm;vertical-align:-1mm;margin-right:1.8mm}}
.sig{{font-weight:600;color:var(--acc)}}
/* Umschlag */
.cover{{padding:15mm 14mm 13mm;justify-content:space-between}}
.kick{{font-size:7.6pt;letter-spacing:.2em;text-transform:uppercase;color:#6b645c;font-weight:600}}
.ttl{{font-family:Crimson;font-size:50pt;line-height:.9;margin:4mm 0 0}}
.ttl em{{color:#5b3f7d}}
.weeks{{display:grid;grid-template-columns:repeat(4,1fr);gap:2mm;text-align:center;font-size:7.4pt;color:#6b645c}}
.wpic{{display:block;width:17mm;height:17mm;margin:0 auto 1.5mm}}.wpic svg{{width:100%;height:100%}}.weeks b{{display:block;color:#24211e;font-weight:600;font-size:8pt}}
.namef{{display:flex;gap:6mm;font-size:7.6pt;color:#6b645c}}
.namef div{{flex:1;border-bottom:.3mm solid #24211e;height:10mm;display:flex;align-items:flex-end;padding-bottom:1mm}}
/* Seite 2 */
h2{{font-size:20pt;margin:5mm 0 2mm;font-weight:600}}
.lead{{font-size:10.5pt;line-height:1.5;margin:0}}
.types{{display:flex;flex-direction:column;gap:3mm;margin:5mm 0}}
.types>div{{display:flex;gap:3.5mm;align-items:center;font-size:9.5pt;line-height:1.4}}
.types span{{width:10mm;height:10mm;flex:none;border-radius:50%;background:#24211e;color:#fff;display:flex;align-items:center;justify-content:center}}
.types b{{font-weight:600;display:block}}
.tip{{font-size:9pt;line-height:1.45;background:#f1eee9;border-radius:3mm;padding:3mm 3.5mm}}
.tip b{{font-weight:600}}
.trk{{margin-top:auto}}
.trk h3{{font-size:11pt;margin:0 0 1mm;font-weight:600}}
.lg{{font-size:8pt;color:#6b645c;margin:0 0 3mm}}
.grid{{display:grid;grid-template-columns:repeat(6,1fr);gap:2mm}}
.cell{{height:9.5mm;border:.35mm solid #24211e;border-radius:2mm;font-size:7pt;color:#6b645c;padding:1mm 1.4mm}}
.stamps{{display:grid;grid-template-columns:repeat(3,1fr);gap:2mm;margin-top:3mm}}
.stamp{{height:11mm;border:.35mm dashed #24211e;border-radius:2mm;font-size:6.8pt;color:#6b645c;padding:1.2mm 1.8mm}}
.stamp b{{display:block;color:#24211e;font-weight:600}}
/* Weihnachten / Rückseite */
.big{{font-family:Crimson;font-size:44pt;line-height:.95;margin:8mm 0 4mm}}
.back{{justify-content:center;align-items:center;text-align:center;padding:20mm 14mm 13mm}}
.imp2{{position:absolute;bottom:13mm;left:0;right:0;text-align:center;font-size:6.8pt;color:#6b645c}}
"""

ICON = {
 "schriftrolle": '<path d="M7 5h11a2 2 0 0 1 2 2v1H9"/><path d="M7 5a2 2 0 0 0-2 2v10a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V8"/><path d="M7 5a2 2 0 0 1 2 2v12"/><path d="M12 12h5M12 15h5"/>',
 "muschel": '<path d="M12 4C7 4 4 8 4 12c0 3 2 5 4 6h8c2-1 4-3 4-6 0-4-3-8-8-8z"/><path d="M12 18V4M9 18 7 6.5M15 18l2-11.5M6.2 17 4.6 10M17.8 17l1.6-7"/><path d="M10 18v2h4v-2"/>',
 "lilie": '<path d="M12 21V11"/><path d="M12 11c-3-1-5-4-4-8 2 1 4 3 4 6 0-3 2-5 4-6 1 4-1 7-4 8z"/><path d="M12 16c-2-2-5-2-6-1 1 2 4 3 6 2M12 16c2-2 5-2 6-1-1 2-4 3-6 2"/>',
 "stern": '<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.4 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>',
}
def wicon(name, cls="wi"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.1" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICON[name]}</svg>')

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
    wi = {1: rolle("cw1"), 2: sk("muschel", "cw2"), 3: sk("engel", "cw3"), 4: sk("stern", "cw4")}
    wk = "".join(f'<div><span class="wpic">{wi[k]}</span><b>{WOCHEN[k][1]}</b>{WOCHEN[k][2]}</div>' for k in WOCHEN)
    return (f'<section class="pg cover"><div><div class="kick">Religion · Klasse 6 · Advent 2026</div>'
            f'<div class="ttl">Mein<br><em>Advents&shy;tagebuch</em></div></div>'
            f'<div style="height:78mm;display:flex;justify-content:center">{scene("heiligabend").replace("<svg ","<svg style=\"height:100%;width:auto\" ",1)}</div>'
            f'<div><div class="weeks">{wk}</div>'
            f'<div class="namef" style="margin-top:9mm"><div>Name</div><div style="flex:.4">Klasse</div></div></div></section>')

def page2():
    cells = "".join(f'<div class="cell">{t}</div>' for t in range(1, 25))
    st = "".join(f'<div class="stamp"><b>{d}</b>{r}</div>' for d, r in [("10. Dez.", "Tag 1–9"), ("17. Dez.", "Tag 10–16"), ("14. Jan.", "Tag 17–24")])
    return (f'<section class="pg"><div class="top"><span class="pill">So geht’s</span><span></span></div>'
            f'<h2>Jeden Tag eine Seite</h2><p class="lead">Lies den kurzen Text und mach die Aufgabe. '
            f'Das dauert höchstens 5 Minuten. Tag verpasst? Einfach nachholen!</p>'
            f'<div class="types">'
            f'<div><span>{ico("detektiv",17)}</span><div><b>Bibel-Detektiv</b>Such die Bibelstelle und schreib die Antwort auf.</div></div>'
            f'<div><span>{ico("meinung",17)}</span><div><b>Deine Meinung</b>Kein Richtig oder Falsch – sei einfach ehrlich.</div></div>'
            f'<div><span>{ico("challenge",17)}</span><div><b>Challenge</b>Mach etwas Gutes – nicht nur schreiben, sondern tun!</div></div></div>'
            f'<div class="tip"><b>Bibelstelle finden:</b> „Lk 1,38“ = Lukas, Kapitel 1, Vers 38. '
            f'Auf dem iPad: <b>bibleserver.com</b> (Übersetzung „EU“).</div>'
            f'<div style="height:20mm;margin:3mm 0 0;display:flex;justify-content:center">{tall(kranz(2,"p2"))}</div>'
            f'<div class="trk"><h3>Mein Challenge-Tracker</h3><p class="lg">Aufgabe geschafft? Kreuz an! Donnerstags gibt es im Unterricht eine Unterschrift.</p>'
            f'<div class="grid">{cells}</div><div class="stamps">{st}</div></div></section>')

def day(d):
    col, cname = FARBE[d["farbe"]]
    acc = "#5b3f7d" if d["farbe"] == "weiss" else col
    wk = WOCHEN[d["w"]]
    sw = f'<span class="sw"><i style="background:{col}"></i>{cname}</span>'
    if d["farbe"] == "gold":
        sw = '<span class="sw"><i style="background:#5b3f7d"></i>Violett, abends <i style="background:#fff"></i>Weiß</span>'
    out = (f'<section class="pg" style="--acc:{acc}"><div class="top"><span class="pill">{wk[0]} · {wk[1]}</span>{sw}</div>'
           f'<div class="hero"><div class="num">{d["t"]}</div><div class="pic">{BILD(d["t"])}</div></div>'
           f'<div class="date">{d["wt"]}, {d["t"]}. Dezember</div><h1>{d["titel"]}</h1>')
    if d.get("fest"):
        out += f'<div class="fest">{d["fest"]}</div>'
    if d.get("zitat"):
        out += f'<div class="cit">„{d["zitat"][0]}“<small>{d["zitat"][1]}</small></div>'
    out += f'<p class="imp">{d["impuls"]}</p>'
    out += f'<div class="badge">{ico(d["typ"], 11)} {TYP[d["typ"]]}</div><div class="tt">{d["aufgabe"]}</div>'
    for f in d.get("felder", []):
        out += f'<div class="fld">{f}:</div>'
    out += '<div class="dots"></div>'
    if d.get("qr"):
        path, title = d["qr"]
        out += (f'<div class="qr"><div class="code">{qr_svg(BASE + path)}</div><div><b>Quiz: {title}</b>'
                f'Scanne den Code mit dem iPad.</div></div>')
    sig = f'<span class="sig">Unterschrift heute: {d["unterschrift"]}</span>' if d.get("unterschrift") else ""
    out += f'<div class="foot"><span><span class="box"></span>Geschafft!</span>{sig}<span>{d["t"] + 2}</span></div></section>'
    return out

def xmas():
    return (f'<section class="pg" style="--acc:#b08a2e"><div class="top"><span class="pill">25. Dezember</span>'
            f'<span class="sw"><i style="background:#fff"></i>Weiß</span></div>'
            f'<div style="display:flex;align-items:center;justify-content:space-between"><div class="big">Frohe<br><em style="color:#b08a2e">Weihnachten!</em></div>'
            f'<div style="width:40mm;height:30mm;overflow:hidden">{sk("stern","xs")}</div></div>'
            f'<p class="imp" style="margin-top:0">Viele orthodoxe Christen feiern Weihnachten erst am <b>7. Januar</b>.</p>'
            f'<div class="badge">{ico("meinung", 11)} Mein Rückblick</div>'
            f'<div class="fld">Mein Lieblingstag war Tag</div><div class="fld">Diese Challenge mache ich weiter:</div><div class="fld"></div>'
            f'<div class="dots"></div><div class="foot"><span></span><span>27</span></div></section>')

def back():
    return (f'<section class="pg back"><div style="width:60mm;height:46mm">{kranz(4,"bk")}</div><div class="big" style="font-size:30pt;margin:5mm 0 0">Advent 2026</div>'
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
