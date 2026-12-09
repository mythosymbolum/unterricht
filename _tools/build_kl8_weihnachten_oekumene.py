"""GAMS Kl. 8 · Do 10.12.2026 (Gruppe 1 + 2): Weihnachten – viele Bräuche, ein Glaube.
Referate Polen / Griechenland, Kern und Brauch, Kirchengeschichte (Nizäa, 1054, 1517, 1582), Kalender, Ökumene.
Aufruf: python3 _tools/build_kl8_weihnachten_oekumene.py [outdir_für_pdfs]"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import kit as K
from kit import A, I, INK, RED, GOLD, BLUE, GREEN, VIOLET, WOOD, LIGHTWOOD, STONE
from build_advent34 import star

SLUG = "kl8-weihnachten-oekumene"; OUT = os.path.join(ROOT, "gams", SLUG)
NIGHT = "#2e3f5c"; WHITE = "#fffdf6"; GBLUE = "#3f7fc0"; PAPERC = "#fffaf0"
# Bibel/Credo (EÜ 2016; Gotteslob Nr. 586,2)
LK2 = "„Heute ist euch in der Stadt Davids der Retter geboren; er ist der Christus, der Herr.“"
JOH17 = "„Alle sollen eins sein.“"
CREDO = ("„Für uns Menschen und zu unserem Heil ist er vom Himmel gekommen, hat Fleisch angenommen "
         "durch den Heiligen Geist von der Jungfrau Maria und ist Mensch geworden.“")
TL = [("325", "Konzil von Nizäa: ein gemeinsames Glaubensbekenntnis"),
      ("336", "Rom: erstes bekanntes Weihnachtsfest am 25. Dezember"),
      ("1054", "Ost- und Westkirche trennen sich"),
      ("1517", "Martin Luther: Beginn der Reformation"),
      ("1582", "Papst Gregor XIII.: ein neuer Kalender"),
      ("1965", "Papst und Patriarch heben den Bann auf"),
      ("2025", "Papst und Patriarch beten gemeinsam in Nizäa")]
LAND = [("Oblate teilen", "pl"), ("Leerer Teller für einen Gast", "pl"), ("Pasterka um Mitternacht", "pl"), ("Essen beginnt beim ersten Stern", "pl"),
        ("40 Tage Fasten vorher", "gr"), ("Kalanta mit Triangel", "gr"), ("Christopsomo – Christusbrot", "gr"), ("Geschenke am 1. Januar", "gr"),
        ("Adventskranz", "de"), ("Christkind und Bescherung am 24.12.", "de")]
KERN = [("Gott wird Mensch in Jesus", "k"), ("Jesus ist der Retter (Lk 2,11)", "k"), ("Christen feiern die Geburt Jesu", "k"), ("Gott liebt alle Menschen", "k"),
        ("Oblate teilen", "b"), ("Christopsomo backen", "b"), ("Christbaum schmücken", "b"), ("Kalanta singen", "b"), ("Karpfen essen", "b"), ("Geschenke am 24.12.", "b")]


def sv(inner, vb="0 0 200 200", uid="x"):
    return A.sv(inner, vb, uid)


# ====================================================================== Illustrationen
def churches(uid):
    """Drei Kirchen unter einem Stern: gotisch (Deutschland), barock mit Zwiebelhaube (Polen), weiß mit blauer Kuppel (Griechenland)."""
    o = f'<rect x="0" y="0" width="400" height="300" fill="#f7efe0" stroke="none"/>'
    o += "".join(f'<path d="M200 46 L{x} {y}" stroke="{GOLD}" stroke-width="3" opacity=".8"/>' for x, y in [(120, 120), (200, 130), (285, 120)])
    o += star(200, 42, 26)
    # Deutschland: gotisch
    o += f'<rect x="28" y="190" width="92" height="64" fill="{STONE}"/><path d="M28 190 L74 160 L120 190" fill="#b07a5a"/>'
    o += f'<rect x="50" y="120" width="34" height="134" fill="{STONE}"/><path d="M50 120 L67 64 L84 120Z" fill="#7a9cbc"/><path d="M67 64 V48 M60 54 H74"/>'
    o += f'<path d="M60 200 C60 186 74 186 74 200 V230 H60Z" fill="#5b4b3a"/><circle cx="67" cy="145" r="8" fill="{WHITE}" stroke-width="2.2"/>'
    # Polen: barock
    o += f'<rect x="150" y="186" width="100" height="68" fill="#f1e1c2"/><rect x="178" y="128" width="44" height="126" fill="#f1e1c2"/>'
    o += f'<path d="M178 128 C178 104 222 104 222 128Z" fill="{GREEN}"/><path d="M190 106 C190 92 210 92 210 106" fill="{GREEN}"/><path d="M200 92 V74 M193 80 H207"/>'
    o += f'<path d="M190 254 V226 C190 214 210 214 210 226 V254" fill="{WOOD}"/><circle cx="200" cy="150" r="8" fill="{WHITE}" stroke-width="2.2"/>'
    # Griechenland: weiße Kapelle, blaue Kuppel
    o += f'<rect x="280" y="176" width="96" height="78" fill="{WHITE}"/><rect x="300" y="146" width="56" height="34" fill="{WHITE}"/>'
    o += f'<path d="M300 146 C300 112 356 112 356 146Z" fill="{GBLUE}"/><path d="M328 116 V96 M320 104 H336"/>'
    o += f'<path d="M318 254 V222 C318 210 338 210 338 222 V254" fill="{GBLUE}"/><path d="M292 196 h14 v18 h-14z M350 196 h14 v18 h-14z" fill="{GBLUE}"/>'
    o += f'<path d="M0 254 H400 V300 H0Z" fill="#e6d8bd"/>'
    return sv(o, "0 0 400 300", uid)


def stern_fenster(uid):
    o = (f'<rect x="34" y="24" width="132" height="152" rx="8" fill="{LIGHTWOOD}"/><rect x="46" y="36" width="108" height="128" fill="{NIGHT}"/>'
         f'<path d="M100 36 V164 M46 100 H154" stroke-width="5" stroke="{LIGHTWOOD}"/><path d="M100 36 V164 M46 100 H154" stroke-width="1.4" opacity=".6"/>'
         + star(126, 66, 15) + "".join(f'<circle cx="{x}" cy="{y}" r="2" fill="#fff" stroke="none"/>' for x, y in [(60, 50), (82, 72), (64, 128), (138, 132), (116, 146)]) +
         f'<path d="M24 176 H176 V188 H24Z" fill="{WOOD}"/>')
    return sv(o, "0 0 200 200", uid)


def oplatek(uid):
    o = (f'<path d="M36 52 H164 V148 H120 L108 132 L96 150 H36Z" fill="{PAPERC}"/>'
         f'<rect x="46" y="62" width="108" height="78" rx="4" fill="none" stroke-width="1.6" stroke-dasharray="3 4" opacity=".6"/>'
         f'<path d="M70 128 L84 108 H116 L130 128Z" fill="none" stroke-width="2.2" opacity=".7"/><circle cx="100" cy="104" r="7" fill="none" stroke-width="2" opacity=".7"/>'
         + star(100, 80, 10, "#f3e6cc") +
         f'<path d="M150 156 L176 150 L168 172 L146 170Z" fill="{PAPERC}"/>')
    return sv(o, "0 0 200 200", uid)


def tisch(uid):
    o = (f'<path d="M14 110 H186 L176 170 H24Z" fill="#fffaf0"/><path d="M24 170 L18 186 M176 170 L182 186" stroke-width="2.4"/>'
         f'<path d="M30 112 l-6 8 M60 112 l-4 9 M150 112 l5 9 M174 112 l6 8" stroke="{GOLD}" stroke-width="3"/>'
         f'<ellipse cx="56" cy="134" rx="26" ry="11" fill="#fff"/><ellipse cx="56" cy="132" rx="14" ry="5" fill="{RED}"/>'
         f'<ellipse cx="144" cy="134" rx="26" ry="11" fill="#fff"/><path d="M134 132 q10 -8 20 0" fill="{LIGHTWOOD}"/>'
         f'<ellipse cx="100" cy="150" rx="28" ry="12" fill="#fff" stroke="{GOLD}" stroke-width="4"/>'
         f'<rect x="92" y="64" width="16" height="44" rx="3" fill="{WHITE}"/><path d="M100 64 q8 -10 0 -22 q-8 12 0 22Z" fill="{GOLD}"/>'
         f'<path d="M64 84 q-6 -12 6 -20 M136 84 q6 -12 -6 -20" fill="none" stroke="{GREEN}" stroke-width="3"/>')
    return sv(o, "0 0 200 200", uid)


def pasterka(uid):
    o = (f'<rect x="0" y="0" width="200" height="200" fill="{NIGHT}"/><circle cx="160" cy="40" r="16" fill="#f6e7b0"/><circle cx="168" cy="34" r="14" fill="{NIGHT}" stroke="none"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="2" fill="#fff" stroke="none"/>' for x, y in [(30, 30), (60, 56), (120, 24), (24, 90), (178, 96)]) +
         K.place(I.obj("kirchturm", uid + "t", cls=""), 40, 30, 120, 150) +
         f'<path d="M0 182 H200 V200 H0Z" fill="#3a4d6e"/>'
         f'<path d="M92 140 h16 v12 h-16z" fill="{GOLD}" stroke-width="2"/>')
    return sv(o, "0 0 200 200", uid)


def fasten(uid):
    o = (f'<ellipse cx="92" cy="136" rx="74" ry="30" fill="#fff"/><ellipse cx="92" cy="132" rx="54" ry="18" fill="#f3e6cc"/>'
         f'<path d="M50 126 q20 -24 46 -4" fill="{LIGHTWOOD}"/><circle cx="110" cy="126" r="7" fill="#4a5a2a"/><circle cx="124" cy="132" r="7" fill="#4a5a2a"/>'
         f'<path d="M70 140 q10 4 22 0 q10 -4 22 0" fill="none" stroke="{GREEN}" stroke-width="4"/>'
         f'<circle cx="152" cy="58" r="32" fill="{GOLD}"/><text x="152" y="70" text-anchor="middle" font-size="32" font-weight="700" stroke="none" fill="{INK}">40</text>')
    return sv(o, "0 0 200 200", uid)


def kalanta(uid):
    o = (f'<path d="M80 40 L30 150 H140 Z" fill="none" stroke="#9aa3ad" stroke-width="9"/><path d="M80 40 L30 150 H140" fill="none" stroke-width="2"/>'
         f'<path d="M86 34 C96 20 112 22 116 30" fill="none" stroke-width="2.4"/>'
         f'<path d="M120 64 L176 132" stroke="#9aa3ad" stroke-width="6"/>'
         f'<path d="M150 36 v34 M150 36 l20 -6 v30" fill="none" stroke-width="3"/><ellipse cx="144" cy="72" rx="8" ry="6" fill="{INK}"/><ellipse cx="164" cy="64" rx="8" ry="6" fill="{INK}"/>'
         f'<path d="M40 176 q16 -10 30 0" fill="none" stroke="{GOLD}" stroke-width="3"/>')
    return sv(o, "0 0 200 200", uid)


def christopsomo(uid):
    o = (f'<ellipse cx="100" cy="112" rx="78" ry="56" fill="#d9a466"/><ellipse cx="100" cy="106" rx="70" ry="48" fill="#e7bb7f"/>'
         f'<path d="M100 66 V146 M52 106 H148" stroke="#b9824a" stroke-width="12"/><path d="M100 66 V146 M52 106 H148" stroke-width="2"/>'
         + "".join(f'<path d="M{x} {y} c-8 -8 8 -16 0 -8" fill="none" stroke-width="2.4"/>' for x, y in [(100, 70), (100, 142), (56, 106), (144, 106)]) +
         f'<circle cx="100" cy="106" r="11" fill="#8a5a2b"/>')
    return sv(o, "0 0 200 200", uid)


def theophania(uid):
    o = (f'<path d="M0 120 q25 -12 50 0 t50 0 t50 0 t50 0 V200 H0Z" fill="#7fb0d8"/>'
         f'<path d="M0 150 q25 -12 50 0 t50 0 t50 0 t50 0" fill="none" stroke="#fff" stroke-width="3"/>'
         f'<path d="M100 28 V100 M80 50 H120" stroke="{GOLD}" stroke-width="10"/><path d="M100 28 V100 M80 50 H120" stroke-width="2"/>'
         f'<path d="M80 108 q-6 -10 0 -14 M120 108 q6 -10 0 -14" fill="none" stroke="#fff" stroke-width="3"/>'
         f'<circle cx="160" cy="44" r="14" fill="#f6e7b0"/>')
    return sv(o, "0 0 200 200", uid)


def krippe(uid):
    o = (f'<path d="M40 110 H160 L144 150 H56Z" fill="{LIGHTWOOD}"/><path d="M60 150 L44 186 M140 150 L156 186 M60 150 L84 186 M140 150 L116 186" stroke="{WOOD}" stroke-width="6"/>'
         f'<path d="M48 110 q12 -12 24 0 q12 -12 24 0 q12 -12 24 0 q12 -12 24 0 q12 -12 12 0" fill="#f2d58a"/>'
         f'<circle cx="100" cy="90" r="22" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="4 5"/><circle cx="100" cy="92" r="14" fill="#f6dcc0"/>'
         f'<path d="M78 108 q22 -14 44 0" fill="#fff"/>' + star(100, 30, 14))
    return sv(o, "0 0 200 200", uid)


def baum(uid):
    o = (f'<rect x="90" y="160" width="20" height="24" fill="{WOOD}"/>'
         f'<path d="M100 30 L150 90 H124 L164 136 H130 L176 168 H24 L70 136 H36 L76 90 H50Z" fill="{GREEN}"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{c}"/>' for x, y, c in [(84, 84, RED), (118, 104, GOLD), (70, 128, GOLD), (128, 146, RED), (96, 150, BLUE)]) +
         star(100, 30, 15))
    return sv(o, "0 0 200 200", uid)


def kalender(uid):
    def blatt(x, top, num, mon, sub, col):
        return (f'<rect x="{x}" y="40" width="130" height="150" rx="10" fill="#fff"/><path d="M{x} 50 Q{x} 40 {x+10} 40 H{x+120} Q{x+130} 40 {x+130} 50 V78 H{x}Z" fill="{col}"/>'
                f'<path d="M{x+30} 30 V52 M{x+100} 30 V52" stroke-width="5"/>'
                f'<text x="{x+65}" y="68" text-anchor="middle" font-size="19" font-weight="700" fill="#fff" stroke="none">{mon}</text>'
                f'<text x="{x+65}" y="146" text-anchor="middle" font-size="64" font-weight="700" fill="{INK}" stroke="none">{num}</text>'
                f'<text x="{x+65}" y="214" text-anchor="middle" font-size="16" fill="{INK}" stroke="none">{sub}</text>')
    o = blatt(20, 40, "25", "Dezember", "alter Kalender", GOLD) + blatt(250, 40, "7", "Januar", "neuer Kalender", RED)
    o += f'<path d="M168 104 H232 M168 124 H232" stroke-width="6"/><text x="200" y="168" text-anchor="middle" font-size="15" fill="{INK}" stroke="none">+13 Tage</text>'
    return sv(o, "0 0 400 230", uid)


def zeitstrom(uid):
    """Ein Strom wird zu drei Strömen: Ungeteilte Kirche → orthodox / katholisch / evangelisch."""
    def rib(d, c):
        return f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="22"/><path d="{d}" fill="none" stroke="{c}" stroke-width="15" filter="none"/>'
    o = rib("M30 190 H330", STONE)
    o += rib("M330 190 C390 190 390 86 460 86 H1080", GOLD)
    o += rib("M330 190 C390 190 390 252 460 252 H600", "#d98c7a")
    o += rib("M600 252 C650 252 650 222 710 222 H1080", RED)
    o += rib("M600 252 C650 252 650 306 710 306 H1080", "#7f9fc4")
    o += f'<path d="M880 98 V210 M1000 98 V294" stroke-width="3" stroke-dasharray="6 7"/>'
    T = lambda x, y, t, s=16, a="middle", w=400: f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{s}" font-weight="{w}" fill="{INK}" stroke="none">{t}</text>'
    def dot(x, y, yr, lab, ly, lab2=""):
        return (f'<circle cx="{x}" cy="{y}" r="22" fill="#fff"/>' + T(x, y + 6, yr, 15, w=700) + T(x, ly, lab, 15) + (T(x, ly + 18, lab2, 15) if lab2 else ""))
    o += dot(90, 190, "325", "Nizäa:", 140, "ein Bekenntnis")
    o += dot(210, 190, "336", "Rom: Weihnachten", 244, "am 25. Dezember")
    o += dot(330, 190, "1054", "Trennung", 128, "Ost – West")
    o += dot(600, 252, "1517", "Reformation", 314, "(Luther)")
    o += dot(770, 222, "1582", "neuer Kalender", 262, "(Gregor XIII.)")
    o += (f'<circle cx="880" cy="150" r="22" fill="#fff"/>' + T(880, 156, "1965", 15, w=700) + T(852, 140, "Bann", 15, "end") + T(852, 158, "aufgehoben", 15, "end"))
    o += (f'<circle cx="1000" cy="150" r="22" fill="#fff"/>' + T(1000, 156, "2025", 15, w=700) + T(1028, 140, "Gebet", 15, "start") + T(1028, 158, "in Nizäa", 15, "start"))
    o += T(480, 62, "orthodox", 19, "start", 700) + T(636, 212, "katholisch", 19, "end", 700) + T(720, 342, "evangelisch", 19, "start", 700)
    o += T(30, 236, "eine Kirche", 17, "start", 700)
    return sv(o, "0 0 1100 360", uid)


# ====================================================================== Mindmap
MM = [("Polen", ["Wigilia am 24.12.", "Oblate teilen", "leerer Teller, Pasterka"]),
      ("Griechenland", ["40 Tage Fasten", "Kalanta, Christopsomo", "Feier am 25.12."]),
      ("Deutschland", ["Adventskranz (evangelisch)", "Krippe (katholisch)", "Christbaum"]),
      ("Kern: das glauben alle", ["Gott wird Mensch in Jesus", "Glaubensbekenntnis (325)", "Lk 2,11: der Retter"]),
      ("Getrennte Wege", ["1054 Ost – West", "1517 Reformation", "1582 Kalender → 7. Januar"]),
      ("Ökumene", ["„Alle sollen eins sein“", "1965 Bann aufgehoben", "gemeinsam beten"])]
MMWS = ["Oblate", "Pasterka", "Fasten", "Kalanta", "Christopsomo", "Adventskranz", "Krippe", "Gott wird Mensch", "Glaubensbekenntnis",
        "1054", "Reformation", "Kalender", "eins sein", "gemeinsam beten"]
MMPOS = [(2, 4), (36, 2), (70, 4), (2, 60), (36, 70), (70, 60)]  # % Positionen (links, oben)


def mindmap(mode, unit="px", W=1120, Hh=520, bw=None, fs=17):
    """mode: 'leer', 'ws', 'loes'. Kästen um ein Zentrum, Linien als SVG."""
    bw = bw or W * .28
    cx, cy = W / 2, Hh / 2
    lines = "".join(f'<line x1="{cx}" y1="{cy}" x2="{(x / 100) * W + bw / 2}" y2="{(y / 100) * Hh + Hh * .14}" stroke="{INK}" stroke-width="{3 if unit == 'px' else .6}" stroke-dasharray="{'2 6' if unit == 'px' else '.4 1.6'}" stroke-linecap="round"/>' for x, y in MMPOS)
    box = ""
    for (t, l), (x, y) in zip(MM, MMPOS):
        if mode == "loes":
            inner = "".join(f'<div class="mml sol">{z}</div>' for z in l)
        else:
            inner = '<div class="mml"></div>' * 3
        box += (f'<div class="mmb" style="left:{x / 100 * W}{unit};top:{y / 100 * Hh}{unit};width:{bw}{unit}"><b>{t}</b>{inner}</div>')
    c = f'<div class="mmc" style="left:{cx}{unit};top:{cy}{unit}">Weihnachten<br><small>viele Bräuche – ein Glaube</small></div>'
    svg = f'<svg class="mmsvg" viewBox="0 0 {W} {Hh}" style="width:{W}{unit};height:{Hh}{unit}">{lines}</svg>'
    return f'<div class="mm" style="width:{W}{unit};height:{Hh}{unit};font-size:{fs}{"px" if unit == "px" else "pt"}">{svg}{c}{box}</div>'


MMCSS = """.mm{position:relative;margin:0 auto}.mmsvg{position:absolute;left:0;top:0}
.mmc{position:absolute;transform:translate(-50%,-50%);background:#ffe9a8;border:3px solid #2d2a26;border-radius:50%;padding:18px 26px;text-align:center;font-weight:700;font-size:1.25em;line-height:1.15;box-shadow:4px 4px 0 #2d2a26;white-space:nowrap}
.mmc small{font-weight:400;font-size:.72em}
.mmb{position:absolute;background:#fff;border:3px solid #2d2a26;border-radius:12px;padding:6px 12px 8px;box-shadow:3px 3px 0 #2d2a26}
.mmb b{display:block;color:#c8553d;margin-bottom:2px}
.mmt.open .mmempty{display:none}
.mml{border-bottom:1.5px solid #bfb29a;min-height:1.55em;line-height:1.5em}.mml.sol{color:#2d6a1f;font-weight:700;border-bottom-color:transparent;min-height:0}"""


# ====================================================================== Präsentation
def deck():
    d = K.LDeck(SLUG, "Weihnachten – viele Bräuche, ein Glaube", "Weihnachten – viele Bräuche, ein Glaube · Religion Kl. 8",
                total_text="Unter 4 richtig? Schau dir die Folien 9 bis 13 noch einmal an.")
    d.add("Weihnachten – viele Bräuche, ein Glaube", d.titel("Religion · Klasse 8", "Viele Bräuche – ein Glaube",
          "Weihnachten in Polen, Griechenland und bei uns – und warum es verschiedene Kirchen gibt", churches("t1")))
    d.add("Einstieg: Ein Rätsel", A.two(
        '<p class="lead">In Serbien, Russland oder Georgien feiern viele orthodoxe Christen Weihnachten erst am <b>7. Januar</b>.</p>' +
        d.picks("Was meinst du: Warum? Tippe deine Vermutung an.",
                ["Sie feiern einen anderen Jesus.", "Sie rechnen mit einem anderen Kalender.", "Sie haben das Fest verschoben, weil es im Dezember zu kalt ist.", "Bei ihnen ist Jesus später geboren."],
                ("Lösung?", "Das Rätsel lösen wir später auf <b>Folie 12</b>. Merke dir deine Vermutung!")),
        kalender("e2"), ".9"))
    d.add("Zuhören wie Profis", A.two(
        '<p class="lead">Gleich stellen zwei aus eurer Klasse vor, wie man in <b>Polen</b> und in <b>Griechenland</b> Weihnachten feiert.</p>'
        '<div class="bq" style="font-size:21px;border-left-color:#e0a526"><b>Dein Auftrag:</b> Achte auf vier Fragen und notiere auf dem Arbeitsblatt:<br>'
        '1. <b>Wann</b> wird gefeiert?<br>2. Was <b>isst</b> man?<br>3. Welche <b>Bräuche</b> gibt es?<br>4. Was hat das mit <b>Jesus</b> zu tun?</div>'
        '<p class="hint">Am Ende stellst du eine Frage an die Vortragenden. Kein Vortrag heute? Dann lies die Karten auf Folie 4 und 5.</p>',
        churches("z3"), ".9"), ab=1)
    d.add("Weihnachten in Polen (katholisch)", d.flips([
        (stern_fenster("p1"), "Wigilia", "Heiligabend", "Das Festessen beginnt, wenn der <b>erste Stern</b> am Himmel steht. Er erinnert an den Stern von Betlehem."),
        (oplatek("p2"), "Opłatek", "die Oblate", "Vor dem Essen teilt jeder eine dünne <b>Oblate</b> mit allen am Tisch. Man wünscht sich Gutes und <b>verzeiht</b> sich."),
        (tisch("p3"), "Der leere Teller", "ein Platz bleibt frei", "Ein Platz bleibt frei für einen <b>unerwarteten Gast</b>. Oft gibt es 12 Gerichte ohne Fleisch. Heu unter der Tischdecke erinnert an die <b>Krippe</b>."),
        (pasterka("p4"), "Pasterka", "die Hirtenmesse", "Um <b>Mitternacht</b> gehen viele zur Messe. Man singt die alten Weihnachtslieder, die <b>Kolędy</b>.")],
        "Tippe auf jede Karte. Ergänze dein Arbeitsblatt, wenn dir etwas fehlt.").replace("flipgrid three", "flipgrid four"))
    d.add("Weihnachten in Griechenland (orthodox)", d.flips([
        (fasten("g1"), "Fasten", "40 Tage vorher", "Ab dem <b>15. November</b> fasten viele: kein Fleisch, oft auch keine Milch. So bereiten sie sich auf das Fest vor."),
        (kalanta("g2"), "Kalanta", "Lieder von Haus zu Haus", "Am Morgen des <b>24. Dezember</b> ziehen Kinder von Haus zu Haus und singen – oft mit einer <b>Triangel</b>."),
        (christopsomo("g3"), "Christopsomo", "das Christusbrot", "Rundes Brot mit einem <b>Kreuz</b> aus Teig. Es wird geteilt. Früh am <b>25. Dezember</b> feiern viele die <b>Göttliche Liturgie</b>."),
        (theophania("g4"), "Basilius und Theophania", "1. und 6. Januar", "Geschenke bringt der <b>heilige Basilius</b> am 1. Januar. Am 6. Januar wirft der Priester ein <b>Kreuz ins Wasser</b>: Erinnerung an die Taufe Jesu.")],
        "Tippe auf jede Karte. Die griechisch-orthodoxe Kirche feiert Weihnachten am <b>25. Dezember</b> – wie wir.").replace("flipgrid three", "flipgrid four"))
    d.add("Und in Deutschland?", d.flips([
        (A.kranz(4, "d1"), "Adventskranz", "evangelischer Ursprung", "1839 erfunden von dem <b>evangelischen</b> Theologen Johann Hinrich Wichern in Hamburg – heute in fast allen Kirchen."),
        (krippe("d2"), "Krippe", "katholischer Ursprung", "<b>Franz von Assisi</b> feierte 1223 in Greccio Weihnachten mit einer lebendigen Krippe. Heute stehen Krippen überall."),
        (baum("d3"), "Christbaum", "erst evangelisch, heute überall", "Zuerst vor allem in <b>evangelischen</b> Familien beliebt. Heute steht er in fast jedem Haus. Bescherung ist am <b>24. Dezember</b>.")],
        "Tippe auf jede Karte. Viele Bräuche „wandern“ von einer Kirche zur anderen."))
    d.add("Aufgabe 1 · Welcher Brauch gehört wohin?", '<p class="lead">Ziehe jeden Brauch in das richtige Land.</p>' + d.zones("land",
        [("pl", "Polen", "katholisch", RED), ("gr", "Griechenland", "orthodox", GBLUE), ("de", "Deutschland", "katholisch und evangelisch", GOLD)], LAND, "three",
        "Verschieden gefeiert – aber überall geht es um <b>dasselbe Fest</b>: die Geburt Jesu."), ab=1)
    d.add("Aufgabe 2 · Kern oder Brauch?", '<p class="lead">Was glauben <b>alle</b> Christen? Was ist ein <b>Brauch</b>, der von Land zu Land anders ist?</p>' + d.zones("kern",
        [("k", "Kern", "das glauben alle Christen", RED), ("b", "Brauch", "so feiert man hier", GREEN)], KERN, "two",
        "Bräuche dürfen verschieden sein. Der <b>Kern</b> ist für Katholiken, Evangelische und Orthodoxe gleich."), ab=2)
    d.add("Das glauben alle", A.two(
        '<p class="lead" style="margin-bottom:8px">Im Jahr <b>325</b> trafen sich Bischöfe in <b>Nizäa</b>. Ihr Glaubensbekenntnis beten Katholiken, Evangelische und Orthodoxe bis heute. Über Weihnachten heißt es dort:</p>'
        f'<div class="bq" style="font-size:20px">{CREDO}<cite>Großes Glaubensbekenntnis (Nizäa 325 / Konstantinopel 381)</cite></div>'
        f'<div class="bq" style="font-size:20px;border-left-color:#e0a526">{LK2}<cite>Lukas 2,11 – der Engel zu den Hirten</cite></div>',
        d.mc("credo", [("Was ist an Weihnachten passiert – laut Glaubensbekenntnis?", ["Gott ist Mensch geworden.", "Ein neuer König wurde gewählt.", "Die Kirche wurde gegründet."], 0),
                       ("Welche drei Titel gibt der Engel dem Kind?", ["Retter, Christus, Herr", "König, Prophet, Lehrer", "Hirte, Lamm, Licht"], 0)], 1,
             "Das ist der <b>Kern</b> von Weihnachten: <b>Gott wird Mensch</b> – für uns."), ".95"), ab=2)
    d.add("Aus einer Kirche werden drei", '<p class="lead" style="margin-bottom:4px">Anfangs gab es <b>eine</b> Kirche. Im Lauf der Geschichte trennten sich die Wege. Lies den „Strom“ von links nach rechts.</p>'
          f'<div class="pic" style="height:390px">{zeitstrom("z10")}</div>'
          '<p class="hint" style="font-size:19px">1054: Rom (Westen) und Konstantinopel (Osten) trennen sich – katholisch und orthodox. 1517: Martin Luther will die Kirche erneuern – daraus entsteht die evangelische Kirche.</p>')
    sq = d.seq("zeit", [t for _, t in TL], "", "Seit 1965 gehen die Kirchen wieder <b>aufeinander zu</b>. Das nennt man <b>Ökumene</b>.")
    for i, (yr, _) in enumerate(TL):
        sq = sq.replace(f'<span class="nr">{i + 1}</span>', f'<span class="nr" style="width:74px;border-radius:14px;font-size:19px">{yr}</span>', 1)
    d.add("Aufgabe 3 · Was geschah wann?", '<p class="lead" style="margin-bottom:6px">Ziehe jedes Ereignis zur richtigen Jahreszahl. Tipp: Schau auf Folie 10.</p>' +
          sq.replace('class="l seq"', 'class="l seq" style="gap:5px"'), ab=3)
    d.add("Das Rätsel ist gelöst", A.two(
        '<p>Der alte Kalender aus der Römerzeit (<b>julianischer Kalender</b>) war ungenau. <b>1582</b> verbesserte ihn Papst Gregor XIII. (<b>gregorianischer Kalender</b>).</p>'
        '<p>Heute liegt der alte Kalender <b>13 Tage</b> hinter dem neuen. Einige orthodoxe Kirchen, z. B. in <b>Russland, Serbien, Georgien</b>, feiern ihre Feste nach dem alten Kalender. '
        'Ihr 25. Dezember ist bei uns der <b>7. Januar</b>.</p><p>Sie feiern also <b>dasselbe Fest</b> – nur nach einem anderen Kalender.</p>',
        '<div class="pic" style="height:190px;margin-bottom:6px">' + kalender("k12") + '</div>' + d.mc("kal", [("Die griechisch-orthodoxe Kirche feiert Weihnachten am …", ["25. Dezember", "7. Januar", "6. Januar"], 0),
                                      ("Am 7. Januar feiern manche Orthodoxe …", ["die Geburt Jesu – nach dem alten Kalender", "ein anderes Fest", "Neujahr"], 0)], 1), "1"), ab=3)
    d.add("Ökumene: Alle sollen eins sein", A.two(
        f'<div class="bq">{JOH17}<cite>Jesus betet für seine Jünger – Johannes 17,21</cite></div>'
        '<p><b>Ökumene</b> kommt aus dem Griechischen: <i>oikumene</i> = die ganze bewohnte Erde. Gemeint ist: Christen aus verschiedenen Kirchen suchen die <b>Einheit</b>. Sie beten, feiern und helfen zusammen.</p>'
        '<p>Beispiele: <b>Gebetswoche</b> für die Einheit der Christen (18.–25. Januar), ökumenische Schulgottesdienste. '
        '<b>2025</b> beteten Papst Leo XIV. und Patriarch Bartholomäus gemeinsam in Nizäa – 1700 Jahre nach dem Konzil.</p>',
        d.mc("oek", [("Was bedeutet Ökumene?", ["Christen verschiedener Kirchen suchen die Einheit.", "Alle müssen katholisch werden.", "Ein Weihnachtsbrauch aus Griechenland."], 0),
                     ("Was verbindet alle Konfessionen?", ["Bibel, Taufe und Glaubensbekenntnis", "derselbe Kalender", "dieselben Weihnachtsessen"], 0)], 1,
             "Verschieden feiern ist kein Problem. Wichtig ist der gemeinsame Glaube an <b>Jesus Christus</b>."), ".95"), ab=3)
    d.add("Transfer · Im Klassenchat", d.chat([
        ("Milan", "Bei uns zu Hause ist Weihnachten erst am 7. Januar.", False),
        ("Jonas", "Haha, ihr seid zu spät dran! Das ist doch gar nicht richtig Weihnachten.", False)]) + d.write(
        "jonas", "Antwort an Jonas", "Antworte Jonas in 2–3 Sätzen. Erkläre den Kalender und was alle gemeinsam feiern.",
        "<b>Beispiel:</b> Milan ist nicht zu spät. Seine Kirche feiert nach dem alten Kalender – ihr 25. Dezember ist bei uns der 7. Januar. "
        "Wir feiern dasselbe: Gott wird Mensch in Jesus. Nur die Bräuche sind verschieden.",
        3, 10, ["Milan ist nicht …", "Seine Kirche …", "Wir feiern alle …"]), ab=3)
    d.add("Hefteintrag · Mindmap",
          '<p class="lead" style="margin-bottom:6px">Fülle die Mindmap auf deinem Blatt aus: je Ast <b>zwei bis drei Stichworte</b>. Danach kannst du vergleichen.</p>'
          + '<div class="think mmt"><button class="btn ghost tog" style="margin-bottom:6px">Beispiel zeigen / ausblenden</button><div class="mmempty">'
          + mindmap("leer", W=1110, Hh=440, fs=17) + '</div><div class="hid" style="background:none;border:none;padding:0;margin:0">'
          + mindmap("loes", W=1110, Hh=440, fs=17) + '</div></div>', ab="H")
    d.add("Exit-Quiz", d.exit([
        ("Was teilen Familien in Polen an Heiligabend?", ["eine Oblate", "ein Christusbrot", "einen Karpfen"], 0),
        ("Wann feiert die griechisch-orthodoxe Kirche Weihnachten?", ["am 25. Dezember", "am 7. Januar", "am 6. Januar"], 0),
        ("Warum feiern manche orthodoxe Kirchen am 7. Januar?", ["Sie rechnen mit dem alten Kalender.", "Sie feiern ein anderes Fest.", "Sie fasten länger."], 0),
        ("Was glauben alle Christen an Weihnachten?", ["Gott wird Mensch in Jesus.", "Man muss einen Christbaum haben.", "Geschenke gibt es am 1. Januar."], 0),
        ("Was geschah im Jahr 1054?", ["die Reformation", "die Trennung von Ost- und Westkirche", "das Konzil von Nizäa"], 1),
        ("Was bedeutet Ökumene?", ["Christen verschiedener Kirchen suchen die Einheit.", "Alle werden katholisch.", "ein neuer Kalender"], 0)]))
    return d


def html_full():
    d = deck(); h = d.html()
    h = h.replace("</style></head>", "\n" + MMCSS + "\n.flipgrid.four .flip{height:440px}.flipgrid.four .ff svg{height:170px}\n</style></head>", 1)
    # Schild „Arbeitsblatt H“ → „Hefteintrag“
    h = h.replace("<span>Arbeitsblatt H</span>", "<span>Hefteintrag</span>")
    return d, h


# ====================================================================== A4-Blätter
def sheets(outdir):
    S = K
    ft = "Klasse 8 · Weihnachten und Ökumene"
    rows = ["Wann wird gefeiert?", "Was isst man?", "Welche Bräuche gibt es?<br>(mindestens zwei)", "Was hat das mit Jesus zu tun?"]
    hgt = [15, 19, 30, 24]
    tab = ('<table class="t"><tr><th style="width:26%">Frage</th><th>Polen</th><th>Griechenland</th></tr>' +
           "".join(f'<tr><td>{r}</td><td style="height:{h}mm"></td><td></td></tr>' for r, h in zip(rows, hgt)) + "</table>")
    desc = [("A", "Ein evangelischer Theologe erfand ihn 1839 in Hamburg."), ("B", "Franz von Assisi feierte 1223 Weihnachten mit einer lebendigen Krippe."),
            ("C", "Zuerst vor allem in evangelischen Familien beliebt, heute überall.")]
    m = ('<div class="row"><table class="t" style="flex:.6"><tr><th>Brauch</th><th style="width:30%">Buchstabe</th></tr>' +
         "".join(f'<tr><td>{b}</td><td></td></tr>' for b in ["Krippe", "Christbaum", "Adventskranz"]) + '</table>'
         '<div class="box small" style="flex:1">' + "<br>".join(f"<b>{k}</b> {t}" for k, t in desc) + '</div></div>')
    ab1 = S.page("Arbeitsblatt 1 · Referate", "Weihnachten in Polen und Griechenland",
        S.task(1, "Höre die Vorträge (oder lies die Karten auf Folie 4 und 5). Notiere Stichworte.", tab) +
        S.task(2, "Deine Frage an die Vortragenden:", '<span class="gap" style="min-width:178mm">&nbsp;</span>') +
        S.task(3, "Bräuche in Deutschland: Wer hat’s erfunden? Trage den passenden Buchstaben ein (Folie 6).", m) +
        S.task("+", "Welcher Brauch aus Polen oder Griechenland gefällt dir am besten? Begründe in einem Satz.", S.dots(14), opt="(für Profis)"),
        churches("hd1"), foot=ft)
    kern_items = [t for t, _ in KERN]; kern_sh = [kern_items[i] for i in (4, 0, 6, 2, 8, 5, 1, 9, 3, 7)]
    ab2 = S.page("Arbeitsblatt 2 · Kern und Brauch", "Verschieden feiern – gemeinsam glauben",
        S.task(1, "Sortiere: Was glauben alle Christen (Kern)? Was ist ein Brauch? Schreibe in die Tabelle.",
               S.ws(kern_sh, "Karten") + '<table class="t"><tr><th style="width:50%">Kern – das glauben alle</th><th>Brauch – so feiert man hier</th></tr>' +
               '<tr><td style="height:34mm"></td><td></td></tr></table>') +
        S.task(2, "Ergänze das Glaubensbekenntnis von Nizäa (Folie 9).",
               S.ws(["Fleisch", "Heil", "Himmel", "Jungfrau Maria", "Mensch", "Menschen"]) +
               '<p style="line-height:2.3;margin:0">„Für uns <span class="gap">&nbsp;</span> und zu unserem <span class="gap">&nbsp;</span> ist er vom '
               '<span class="gap">&nbsp;</span> gekommen, hat <span class="gap">&nbsp;</span> angenommen durch den Heiligen Geist von der '
               '<span class="gap" style="min-width:40mm">&nbsp;</span> und ist <span class="gap">&nbsp;</span> geworden.“</p>') +
        S.task(3, "Lies Lukas 2,11. Schreibe die drei Titel heraus, die der Engel dem Kind gibt.",
               '<p class="small" style="margin:0 0 2mm"><i>' + LK2 + '</i></p><p style="margin:0">1. <span class="gap">&nbsp;</span> &nbsp; 2. <span class="gap">&nbsp;</span> &nbsp; 3. <span class="gap">&nbsp;</span></p>') +
        S.task(4, "Erkläre in zwei Sätzen: Warum können Christen verschieden feiern und trotzdem dasselbe glauben?",
               '<p class="small" style="margin:0 0 2mm">Satzanfänge: <i>Die Bräuche sind … · Aber alle glauben, dass …</i></p>' + S.dots(17)),
        K.obj("lektionar", "hd2"), foot=ft)
    tl_ws = [TL[i][1] for i in (3, 0, 5, 2, 6, 1, 4)]
    ab3 = S.page("Arbeitsblatt 3 · Kirchengeschichte und Ökumene", "Getrennte Wege – gemeinsamer Weg",
        S.task(1, "Was geschah wann? Schreibe das passende Ereignis zur Jahreszahl (Folie 10 und 11).",
               '<div class="box small" style="margin-bottom:2mm">' + " · ".join(tl_ws) + "</div>" +
               '<table class="t"><tr><th style="width:14%">Jahr</th><th>Ereignis</th></tr>' + "".join(f'<tr><td><b>{y}</b></td><td style="height:6.6mm"></td></tr>' for y, _ in TL) + "</table>") +
        S.task(2, "Das Rätsel vom 7. Januar: Ergänze (Folie 12).",
               S.ws(["13", "alten", "dasselbe", "Gregor XIII.", "7. Januar"]) +
               '<p style="line-height:2.2;margin:0">1582 verbesserte Papst <span class="gap">&nbsp;</span> den Kalender. Der alte Kalender liegt heute '
               '<span class="gap" style="min-width:14mm">&nbsp;</span> Tage zurück. Einige orthodoxe Kirchen feiern nach dem <span class="gap">&nbsp;</span> Kalender. '
               'Ihr 25. Dezember ist bei uns der <span class="gap">&nbsp;</span>. Sie feiern <span class="gap">&nbsp;</span> Fest.</p>') +
        S.task(3, "Was bedeutet Ökumene? Erkläre mit eigenen Worten und nenne ein Beispiel.", f'<p class="small" style="margin:0 0 2mm">Jesus betet: <i>{JOH17}</i> (Joh 17,21)</p>' + S.dots(13)) +
        S.task(4, "Jonas lacht Milan aus, weil er erst am 7. Januar Weihnachten feiert. Antworte Jonas.", S.dots(13), opt="(Folie 14)"),
        churches("hd3"), foot=ft)
    los = S.page("Lösungen · nur für die Lehrkraft", "Viele Bräuche – ein Glaube: Lösungen",
        '<div style="font-size:10pt;line-height:1.3"><h2>AB 1</h2>'
        '<table class="t"><tr><th>Frage</th><th>Polen</th><th>Griechenland</th></tr>'
        '<tr><td>Wann?</td><td>24.12. abends (Wigilia), wenn der erste Stern zu sehen ist; Mitternachtsmesse (Pasterka)</td><td>25.12.; vorher 40 Tage Fasten (ab 15.11.); Geschenke am 1.1., Theophania am 6.1.</td></tr>'
        '<tr><td>Essen?</td><td>12 Gerichte ohne Fleisch (z. B. Barszcz, Pierogi, Karpfen); Oblate</td><td>Christopsomo (Christusbrot); nach dem Fasten wieder Fleisch</td></tr>'
        '<tr><td>Bräuche?</td><td>Oblate teilen, leerer Teller, Heu unter der Tischdecke, Kolędy</td><td>Kalanta mit Triangel, Göttliche Liturgie am Morgen, Kreuz ins Wasser am 6.1.</td></tr>'
        '<tr><td>Jesus?</td><td>Stern von Betlehem, Krippe (Heu), Hirtenmesse</td><td>Christusbrot mit Kreuz, Liturgie zur Geburt, Taufe Jesu (6.1.)</td></tr></table>'
        '<p class="small">Inhalte der Referate können abweichen: Jede sachlich richtige Angabe zählt.</p>'
        '<p><b>Aufgabe 3:</b> Krippe – B · Christbaum – C · Adventskranz – A</p>'
        '<h2>AB 2</h2><p><b>Aufgabe 1:</b> Kern: Gott wird Mensch in Jesus · Jesus ist der Retter (Lk 2,11) · Christen feiern die Geburt Jesu · Gott liebt alle Menschen.<br>'
        'Brauch: Oblate teilen · Christopsomo backen · Christbaum schmücken · Kalanta singen · Karpfen essen · Geschenke am 24.12.</p>'
        '<p><b>Aufgabe 2:</b> Menschen – Heil – Himmel – Fleisch – Jungfrau Maria – Mensch</p>'
        '<p><b>Aufgabe 3:</b> Retter – Christus – Herr</p>'
        '<p><b>Aufgabe 4 (Beispiel):</b> Die Bräuche sind in jedem Land anders. Aber alle glauben, dass Gott in Jesus Mensch geworden ist.</p>'
        '<h2>AB 3</h2><p><b>Aufgabe 1:</b> ' + " · ".join(f"{y}: {t}" for y, t in TL) + '</p>'
        '<p><b>Aufgabe 2:</b> Gregor XIII. – 13 – alten – 7. Januar – dasselbe</p>'
        '<p><b>Aufgabe 3 (Beispiel):</b> Ökumene heißt: Christen aus verschiedenen Kirchen suchen die Einheit. Beispiel: ökumenischer Schulgottesdienst / Gebetswoche für die Einheit (18.–25. Januar).</p>'
        '<p><b>Aufgabe 4 (Beispiel):</b> Milan ist nicht zu spät. Seine Kirche feiert nach dem alten Kalender; ihr 25. Dezember ist bei uns der 7. Januar. Wir feiern alle dasselbe: Gott wird Mensch in Jesus.</p></div>',
        churches("hd4"), name=False, foot=ft + " · Lösungen")
    # Verlaufsplan
    vrows = [("5'", "Einstieg", "Folie 1–2: Rätsel „7. Januar“, Vermutungen sammeln (Auflösung später, Folie 12).", "Plenum", "iPad F. 1–2"),
             ("25'", "Referate", "Folie 3: Beobachtungsauftrag. Referat Polen und Referat Griechenland (je ca. 10'), danach Rückfragen. Klasse notiert auf AB 1 Aufg. 1–2.", "Plenum / EA", "AB 1"),
             ("10'", "Sicherung I", "Folie 4–7: Karten lesen und ergänzen, Sortieraufgabe Polen / Griechenland / Deutschland, AB 1 Aufg. 3.", "EA / PA", "F. 4–7, AB 1"),
             ("3'", "Bewegungspause", "Aufstehen, lüften.", "–", "–"),
             ("10'", "Erarbeitung II", "Folie 8–9: Kern oder Brauch; Glaubensbekenntnis und Lk 2,11. AB 2.", "EA / PA", "F. 8–9, AB 2"),
             ("12'", "Erarbeitung III", "Folie 10–13: Zeitstrom, Zeitleiste, Kalender-Rätsel auflösen, Ökumene. AB 3 Aufg. 1–3.", "PA", "F. 10–13, AB 3"),
             ("10'", "Hefteintrag", "Mindmap ausfüllen (mit oder ohne Wortspeicher), Vergleich per Folie 15.", "EA", "Mindmap"),
             ("5'", "Transfer / Exit", "Folie 14 Chat „Milan und Jonas“ (AB 3 Aufg. 4), Exit-Quiz Folie 16.", "EA", "F. 14, 16"),
             ("10'", "Reserve", "Puffer (Wege, Ordnung, lange Referate). Bei Zeitnot: AB 3 Aufg. 4 als Hausaufgabe.", "", "")]
    tbl = '<table class="t vp"><tr><th>Zeit</th><th>Phase</th><th>Inhalt / Impuls</th><th>Sozialform</th><th>Material</th></tr>' + "".join(
        f"<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d_}</td><td>{e}</td></tr>" for a, b, c, d_, e in vrows) + "</table>"
    vp = S.page("Verlaufsplan · Do 10.12.2026 · Gruppe 1 (1./2. Std.) und Gruppe 2 (3./4. Std.)", "Viele Bräuche – ein Glaube",
        '<p class="small"><b>Einordnung:</b> Sequenz 3 (ERG) „Kirchenjahr und katholischer Gottesdienst“. <b>Abweichung vom Plan:</b> Statt „Messe I: Eröffnung und Wortgottesdienst“ '
        'zwei Schülerreferate (Weihnachten in Polen / in Griechenland) mit Vorgriff auf Sequenz 8 (Konfessionen, Ökumene) und Sequenz 4 (Kirchengeschichte: 1054, 1517). '
        'Das Paket „Wortgottesdienst“ bleibt für später.</p>'
        '<p class="small"><b>Zentrale Idee:</b> Christen feiern Weihnachten mit verschiedenen Bräuchen, aber mit demselben Kern: Gott wird in Jesus Mensch (Inkarnation). '
        'Die Trennungen der Kirche sind geschichtlich gewachsen; Ökumene sucht die Einheit, um die Jesus betet.</p>'
        '<p class="small"><b>Kompetenzerwartungen:</b> Kirchenjahr als Feier des Lebens Jesu verstehen (Seq. 3); katholisch, evangelisch und orthodox an Festpraxis vergleichen und '
        'Gemeinsamkeiten benennen (Vorgriff Seq. 8); Hauptlinien der Kirchengeschichte unterscheiden (Vorgriff Seq. 4); respektvoll über andere Konfessionen sprechen.</p>'
        '<p class="small"><b>Fachbezüge:</b> Lk 2,11; Joh 1,14; Joh 17,21 (EÜ 2016). Nizäno-konstantinopolitanisches Glaubensbekenntnis (GL 586,2). KKK 456–463 (Menschwerdung), KKK 817–822 (Wunden der Einheit, Ökumene); '
        'II. Vatikanum, Unitatis redintegratio 1 und 4. 7.12.1965: Aufhebung der Bannflüche von 1054 (Paul VI. / Athenagoras). 28.11.2025: ökumenisches Gebet in İznik/Nizäa (Leo XIV. / Bartholomäus).</p>' + tbl +
        '<p class="small" style="margin-top:2mm"><b>Hinweise:</b> Referate wertschätzend rahmen: Sachfragen statt Glaubensfragen an die Vortragenden. Kein Referat? Plan B: Folie 4–5 als Partnerarbeit (15\'), AB 1 wie geplant. '
        'Konfessionen nie gegeneinander bewerten; orthodoxe Schüler nicht zu „Erklärpersonen“ machen. Differenzierung: Wortspeicher auf AB 2–3, Mindmap mit/ohne Wortspeicher, Profi-Aufgabe AB 1.</p>',
        churches("hd5"), name=False, foot=ft + " · Verlaufsplan")
    # Mindmaps (quer)
    mmcss = MMCSS.replace("border:3px", "border:2px").replace("box-shadow:4px 4px 0 #2d2a26", "box-shadow:none").replace("box-shadow:3px 3px 0 #2d2a26", "box-shadow:none")
    def mmpage(mode, title):
        ws = (S.ws(MMWS) if mode == "ws" else "")
        body = mindmap("loes" if mode == "loes" else "leer", unit="mm", W=262, Hh=138 if ws else 148, bw=76, fs=10.5) + ws
        return S.page("Hefteintrag · Mindmap", title, body, "", name=(mode != "loes"), foot=ft + (" · Lösung" if mode == "loes" else ""), land=True)
    mm_pages = [mmpage("ws", "Viele Bräuche – ein Glaube"), mmpage("leer", "Viele Bräuche – ein Glaube"), mmpage("loes", "Viele Bräuche – ein Glaube (Lösung)")]
    os.makedirs(outdir, exist_ok=True); out = {}
    for fn, pages in [("AB1_Weihnachten_Polen_Griechenland", [ab1]), ("AB2_Kern_und_Brauch", [ab2]), ("AB3_Kirchengeschichte_Oekumene", [ab3]),
                      ("Loesungen_Weihnachten_Oekumene_Kl8", [los]), ("Verlaufsplan_Weihnachten_Oekumene_Kl8_10-12", [vp])]:
        p = os.path.join(outdir, fn + ".pdf"); K.pdf(K.doc(pages, fn), p); out[fn] = p
    p = os.path.join(outdir, "Hefteintrag_Mindmap_Weihnachten_Oekumene.pdf")
    K.pdf(K.doc(mm_pages, "Mindmap").replace("</style>", mmcss + "</style>", 1), p, landscape=True); out["mindmap"] = p
    return out


if __name__ == "__main__":
    d, h = html_full(); os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(h)
    print(len(d.slides), "Folien, max", d.mx)
    if len(sys.argv) > 1:
        print(sheets(sys.argv[1]))
