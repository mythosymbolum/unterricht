"""Adventstagebuch Klasse 6 (GAMS): Übersicht + Mini-Präsentationen im Stil von gams/kl6-advent/
(Bühne 1200×800, Skizzenstil, Drag & Drop, Flip-Karten, Exit-Quiz).
CSS und Grund-JavaScript werden aus gams/kl6-advent/index.html übernommen, damit alles einheitlich bleibt.
Aufruf: python3 _tools/build_advent6.py  →  gams/kl6-adventstagebuch/<seite>/index.html"""
import math, os, random, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import illus as I
from illus import INK, RED, GOLD, BLUE, GREEN, VIOLET, WOOD, LIGHTWOOD, STONE
from build_advent34 import fig, star, IL as IL34

OUT = os.path.join(ROOT, "gams", "kl6-adventstagebuch")
SRC = open(os.path.join(ROOT, "gams", "kl6-advent", "index.html"), encoding="utf-8").read()
STYLE = SRC[SRC.index("<style>"):SRC.index("</style>") + 8]
JS = SRC[SRC.index("<script>") + 8:SRC.index("// Kerze / Timer")]
EXTRA_CSS = """<style>
.gzgrid.three{grid-template-columns:repeat(3,1fr)}.gzgrid.two{grid-template-columns:repeat(2,1fr)}
.zone.gz.short{min-height:190px}
.title-r svg{max-height:560px}
</style>"""
PINK = "#e7a3bf"; WHITE = "#fffdf6"; FACE = "#f6dcc0"

# ====================================================================== Illustrationen
def sv(inner, vb="0 0 200 200", uid="x"):
    return I.svg(inner, vb=vb, uid=uid, extra='aria-hidden="true"')

def scene(key):
    return IL34[key].replace('class="ill"', '')

def flame(x, y, s=1.0):
    return f'<path d="M{x} {y-22*s} Q{x+10*s} {y-8*s} {x} {y} Q{x-10*s} {y-8*s} {x} {y-22*s} Z" fill="{GOLD}"/>'

def kranz(lit=3, uid="kr"):
    cols = [VIOLET, VIOLET, PINK, VIOLET]
    out = f'<ellipse cx="200" cy="232" rx="160" ry="44" fill="{GREEN}"/><ellipse cx="200" cy="226" rx="104" ry="22" fill="#fbf6ec"/>'
    for i in range(22):
        a = math.radians(i * 360 / 22); x = 200 + 132 * math.cos(a); y = 232 + 34 * math.sin(a)
        out += f'<path d="M{x-12:.0f} {y:.0f} q12 -10 24 0" fill="none" stroke-width="2.4"/>'
    for i, (x, base, h) in enumerate([(110, 238, 120), (170, 214, 126), (232, 214, 126), (292, 238, 120)]):
        out += f'<rect x="{x-17}" y="{base-h}" width="34" height="{h}" rx="4" fill="{cols[i]}"/><path d="M{x} {base-h} v-10"/>'
        if i < lit:
            out += flame(x, base - h - 10, 1.2)
    out += "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{RED}"/>' for x, y in [(84, 252), (150, 268), (250, 268), (318, 252)])
    return sv(out, "0 0 400 300", uid)

def johannes_scene(uid="jo"):
    o = f'<path d="M0 214 Q100 202 200 214 T400 210 V300 H0 Z" fill="{BLUE}" opacity=".35"/>'
    o += fig(120, 240, WOOD, None, 1.6)
    o += f'<path d="M140 120 Q190 96 222 96" fill="none" stroke="{WOOD}" stroke-width="10"/><path d="M140 120 Q190 96 222 96" fill="none" stroke-width="2.4"/>'
    o += f'<path d="M216 96 q14 -22 30 -4 q-14 12 -30 4 z" fill="#f3e6cc"/>'
    o += "".join(f'<path d="M{x} {y} q4 7 0 10 q-4 -3 0 -10z" fill="{BLUE}"/>' for x, y in [(244, 112), (254, 128), (240, 136)])
    o += fig(270, 268, WHITE, None, 1.35)
    o += f'<path d="M190 236 Q250 226 330 236 T400 234 V300 H190 Z" fill="{BLUE}" opacity=".55"/>'
    o += (f'<path d="M262 40 q-18 -10 -30 2 q14 2 22 10 q-6 10 -2 18 q10 -12 18 -10 q12 -2 22 6 q-4 -14 -16 -20 q8 -6 4 -14 q-10 2 -18 8z" fill="#fff"/>'
          f'<path d="M262 74 V120" stroke="{GOLD}" stroke-width="3" stroke-dasharray="6 7"/>')
    return sv(o, "0 0 400 300", uid)

def ico(name, uid):
    P = {
     "buch": f'<path d="M100 56 C80 44 50 42 28 48 V156 C50 150 80 152 100 164 Z" fill="#fff"/><path d="M100 56 C120 44 150 42 172 48 V156 C150 150 120 152 100 164 Z" fill="#fff"/><path d="M44 74 H84 M44 92 H84 M44 110 H84 M116 74 H156 M116 92 H156 M116 110 H156" stroke-width="2.4"/>',
     "stern": star(100, 96, 66) + f'<path d="M100 150 V190" stroke="{GOLD}" stroke-width="4" stroke-dasharray="8 8"/>',
     "schaf": f'<path d="M48 120 q-12 -26 14 -34 q6 -22 32 -16 q16 -16 36 0 q26 -4 26 22 q20 14 4 34 q-4 22 -30 18 q-18 14 -38 2 q-30 6 -36 -14 q-18 -2 -8 -12z" fill="#fff"/><ellipse cx="160" cy="96" rx="18" ry="22" fill="{INK}"/><path d="M76 150 V176 M100 156 V180 M124 150 V176" stroke-width="5"/>',
     "krippe": f'<path d="M40 104 H160 L144 150 H56 Z" fill="{WOOD}"/><path d="M56 150 L40 184 M144 150 L160 184" stroke-width="6"/><path d="M48 104 Q100 82 152 104" fill="{GOLD}"/><ellipse cx="100" cy="96" rx="34" ry="16" fill="#fff"/><circle cx="74" cy="90" r="13" fill="{FACE}"/>',
     "engel": f'<path d="M70 96 Q24 70 30 30 Q60 64 92 80 Z" fill="#fff"/><path d="M130 96 Q176 70 170 30 Q140 64 108 80 Z" fill="#fff"/>' + fig(100, 188, "#fff7e3", None, 1.15, extra=f'<circle cx="100" cy="82" r="21" fill="none" stroke="{GOLD}" stroke-width="3"/>'),
     "geschenk": f'<rect x="44" y="84" width="112" height="90" rx="6" fill="{RED}"/><rect x="36" y="64" width="128" height="26" rx="5" fill="{RED}"/><path d="M100 64 V174" stroke="{GOLD}" stroke-width="10"/><path d="M100 64 Q70 30 62 52 Q66 66 100 64 Q130 30 138 52 Q134 66 100 64" fill="{GOLD}"/>',
     "stiefel": f'<path d="M70 30 H120 V120 Q170 120 172 160 V176 H70 Z" fill="{WOOD}"/><path d="M64 30 H126" stroke-width="7"/><circle cx="96" cy="24" r="10" fill="{GOLD}"/><circle cx="114" cy="18" r="9" fill="{RED}"/>',
     "schiff": f'<path d="M30 130 H170 L150 166 H52 Z" fill="{WOOD}"/><path d="M100 130 V36" stroke-width="5"/><path d="M104 40 L156 120 H104 Z" fill="#fff"/><path d="M96 52 L52 120 H96 Z" fill="#fff"/><path d="M10 176 Q50 166 90 176 T170 176 T200 172" fill="none" stroke="{BLUE}" stroke-width="5"/>',
     "korn": f'<path d="M60 70 Q100 50 140 70 L150 170 H50 Z" fill="{LIGHTWOOD}"/><path d="M60 70 Q100 90 140 70" fill="none"/><path d="M100 62 V24 M90 40 l10 -8 l10 8 M90 52 l10 -8 l10 8" stroke="{GOLD}" stroke-width="4"/>',
     "honig": f'<path d="M56 80 Q50 170 100 172 Q150 170 144 80 Z" fill="{GOLD}"/><rect x="50" y="60" width="100" height="24" rx="8" fill="{WOOD}"/><path d="M80 100 q8 18 0 34" fill="none" stroke="#fff" stroke-width="4" opacity=".8"/>',
     "gewand": f'<path d="M60 40 L100 54 L140 40 L170 80 L146 92 L142 176 H58 L54 92 L30 80 Z" fill="{WOOD}"/><path d="M58 120 H142" stroke-width="6"/><path d="M70 60 l6 10 M90 70 l6 10 M120 66 l6 10 M80 140 l6 10 M118 140 l6 10" stroke-width="2"/>',
     "fluss": f'<path d="M40 112 L70 40 L100 112 M110 112 L140 56 L170 112" fill="{STONE}"/><path d="M10 120 Q60 96 100 120 T190 120 V190 H10 Z" fill="{BLUE}" opacity=".5"/><path d="M20 150 Q60 136 100 150 T180 150" fill="none" stroke="#fff" stroke-width="4"/>',
     "muschel": f'<path d="M100 166 C52 156 30 104 52 66 C68 40 132 40 148 66 C170 104 148 156 100 166Z" fill="#f3e6cc"/>' + "".join(f'<path d="M100 166 L{x} {y}" stroke-width="2.6"/>' for x, y in [(56, 82), (70, 58), (86, 48), (100, 46), (114, 48), (130, 58), (144, 82)]),
     "kranz": f'<ellipse cx="100" cy="120" rx="76" ry="34" fill="none" stroke="{GREEN}" stroke-width="22"/>' + "".join(f'<rect x="{x-9}" y="{y-44}" width="18" height="44" rx="3" fill="#fff"/>' + flame(x, y - 48, .9) for x, y in [(52, 120), (84, 100), (116, 100), (148, 120)]),
     "brot": f'<path d="M40 100 Q40 60 80 64 Q100 100 80 126 Q60 132 50 120" fill="{GOLD}"/><path d="M160 100 Q160 140 120 136 Q100 100 120 74 Q140 68 150 80" fill="{GOLD}"/><circle cx="72" cy="96" r="6" fill="{RED}"/><circle cx="128" cy="104" r="6" fill="{RED}"/>',
     "kalender": f'<rect x="40" y="44" width="120" height="130" rx="10" fill="#fff"/><rect x="40" y="44" width="120" height="34" rx="10" fill="{RED}"/><path d="M70 34 V56 M130 34 V56" stroke-width="6"/><path d="M84 110 H118 L96 156" fill="none" stroke-width="8"/>',
     "herz": f'<path d="M100 170 C40 120 30 80 50 60 C70 40 96 50 100 76 C104 50 130 40 150 60 C170 80 160 120 100 170 Z" fill="{RED}"/>',
     "lilie": f'<path d="M100 186 V104" stroke="{GREEN}" stroke-width="6"/><path d="M100 150 Q70 140 66 118 M100 136 Q130 126 134 108" fill="none" stroke="{GREEN}" stroke-width="5"/><path d="M100 104 Q70 82 78 40 Q96 60 100 70 Q104 60 122 40 Q130 82 100 104 Z" fill="#fff"/><path d="M100 104 Q84 66 100 30 Q116 66 100 104" fill="#fff"/>',
     "mitra": f'<path d="M60 170 L56 80 Q100 20 144 80 L140 170 Z" fill="{RED}"/><path d="M100 50 V150 M80 96 H120" stroke="{GOLD}" stroke-width="7"/>',
     "kerze": f'<rect x="78" y="70" width="44" height="110" rx="5" fill="#fff"/>' + flame(100, 60, 1.6) + '<path d="M100 70 v-10"/>',
     "betlehem": f'<path d="M30 170 V110 H80 V170 M90 170 V90 L120 66 L150 90 V170 M150 170 V120 H180 V170" fill="{STONE}"/><path d="M20 170 H190"/>' + star(120, 30, 18),
    }
    return sv(P[name], "0 0 200 200", uid)

# ====================================================================== Bausteine
class Deck:
    def __init__(self, slug, title):
        self.slug, self.title, self.slides, self.mx = slug, title, [], 0
    def add(self, head, body):
        n = len(self.slides) + 1
        self.slides.append(f'<section class="slide" id="s{n}"><div class="shead"><span class="no">{n}</span>{head}</div>{body}</section>')
    def mc(self, task, qs, cols=2, reveal=""):
        self.mx += len(qs)
        g = ""
        for k, (q, opts, c) in enumerate(qs):
            os_ = "".join(f'<button class="opt" data-i="{i}">{o}</button>' for i, o in enumerate(opts))
            g += f'<div class="mc" data-c="{c}"><div class="q"><span class="qn">{k+1}</span><span>{q}</span></div><div class="opts">{os_}</div></div>'
        st = ' style="grid-template-columns:1fr"' if cols == 1 else ""
        rv = f'<div class="reveal" data-after="{task}">{reveal}</div>' if reveal else ""
        return f'<div class="mcgrid" data-task="{task}"{st}>{g}</div><div class="fb mcfb" data-task="{task}"></div>{rv}'
    def taskbar(self, task):
        return (f'<div class="taskbar" data-task="{task}"><button class="btn check">Prüfen</button>'
                f'<button class="btn ghost solve">Lösung zeigen</button><button class="btn ghost reset">Neu</button><div class="fb"></div></div>')
    def chips(self, items, cls="", count=True):
        items = list(items); random.Random(len(items) * 7 + len(self.slides)).shuffle(items)
        if count: self.mx += sum(1 for _, k in items if k != "x")
        return f'<div class="pool {cls}">' + "".join(f'<div class="chip" data-ans="{k}">{t}</div>' for t, k in items) + '</div>'
    def zones(self, task, zs, items, grid="three", reveal=""):
        z = "".join(f'<div class="zone multi gz short" data-key="{k}" style="--c:{c}"><div class="gzh">{t}<small>{s}</small></div></div>' for k, t, s, c in zs)
        rv = f'<div class="reveal" data-after="{task}">{reveal}</div>' if reveal else ""
        return f'<div class="gzgrid {grid}">{z}</div>{self.chips(items, "compact")}{self.taskbar(task)}{rv}'
    def seq(self, task, items, pic="", reveal=""):
        rows = "".join(f'<div class="slotrow"><span class="nr">{i+1}</span><div class="zone single" data-key="{i+1}"></div></div>' for i in range(len(items)))
        rv = f'<div class="reveal" data-after="{task}">{reveal}</div>' if reveal else ""
        right = f'{self.chips([(t, i+1) for i, t in enumerate(items)], "seqpool")}{self.taskbar(task)}{rv}'
        if pic:
            right = f'<div class="pic" style="height:220px;margin-bottom:10px">{pic}</div>' + right
        return f'<div class="split"><div class="l seq">{rows}</div><div class="r" style="flex:.9">{right}</div></div>'
    def cloze(self, task, text, extra=()):
        keys = re.findall(r"\{(.*?)\}", text)
        body = re.sub(r"\{(.*?)\}", lambda m: f'<span class="zone single" data-key="{m.group(1)}"></span>', text)
        self.mx += len(keys)
        items = [(k, k) for k in keys] + [(e, "x") for e in extra]
        return f'<div class="cloze">{body}</div>{self.chips(items, count=False)}{self.taskbar(task)}'
    def flips(self, cards, lead="Tippe auf jede Karte."):
        f = "".join(f'<div class="flip" tabindex="0"><div class="fi"><div class="ff">{svg}<span class="ftime">{t}</span><span class="fsub">{s}</span>'
                    f'<span class="hint">Tippe mich an!</span></div><div class="fbk"><b>{t}</b><p>{b}</p></div></div></div>' for svg, t, s, b in cards)
        return (f'<p class="lead">{lead}</p><div class="flipgrid three">{f}</div>'
                f'<div class="counter fcnt">Umgedreht: <b class="cnt">0</b> von {len(cards)}</div>')
    def titel(self, kicker, h1, sub, pic):
        return (f'<div class="title-wrap"><div class="title-l"><div class="kicker">{kicker}</div><h1>{h1}</h1><p class="sub">{sub}</p>'
                '<div class="howto"><b>So arbeitest du:</b><ol><li>Blättere mit den Pfeilen unten selbst weiter.</li>'
                '<li>Löse jede Aufgabe und tippe auf <span class="mini">Prüfen</span>.</li>'
                '<li>Am Ende siehst du deine Punkte – dann geht es im Tagebuch weiter.</li></ol></div></div>'
                f'<div class="title-r">{pic}</div></div>')
    def story(self, paras, pic, cap=""):
        c = f'<p class="hint" style="margin-top:10px">{cap}</p>' if cap else ""
        return (f'<div class="split"><div class="l story" style="flex:1.15">{"".join(f"<p>{p}</p>" for p in paras)}</div>'
                f'<div class="r"><div class="pic">{pic}</div>{c}</div></div>')
    def picks(self, lead, opts, think=None, multi=False):
        t = (f'<div class="think"><button class="btn ghost tog">{think[0]}</button><div class="hid">{think[1]}</div></div>' if think else "")
        p = "".join(f'<button class="pick">{o}</button>' for o in opts)
        return f'<p class="lead">{lead}</p><div class="picks{" multi" if multi else ""}">{p}</div>{t}'
    def undu(self, lead, opts, label, pic):
        p = "".join(f'<button class="pick">{o}</button>' for o in opts)
        return (f'<div class="title-wrap"><div class="title-l"><p class="lead">{lead}</p><div class="picks">{p}</div>'
                f'<label class="why">{label}<textarea rows="3" placeholder="Schreibe hier …"></textarea></label></div>'
                f'<div class="title-r narrow">{pic}</div></div>')
    def heft(self, h1, l1, pic, h2, l2, merke):
        ul = lambda l: "<ul>" + "".join(f"<li>{x}</li>" for x in l) + "</ul>"
        return (f'<div class="heft"><div class="hcol"><h3>{h1}</h3>{ul(l1)}</div><div class="hmid"><div class="hpic" style="width:120px">{pic}</div></div>'
                f'<div class="hcol"><h3>{h2}</h3>{ul(l2)}</div></div><div class="merke"><b>Merke:</b> {merke}</div>')
    def exit(self, qs, page, task):
        return (self.mc("quiz", qs) + '<div class="total"><button class="btn showtotal">Mein Ergebnis anzeigen</button><div class="totalout"></div></div>'
                f'<p class="hint" style="margin-top:14px;font-size:20px">Weiter im Tagebuch auf Seite {page}: {task}</p>')
    def html(self):
        js = JS.replace("const mx=34;", f"const mx={self.mx};").replace("'advent6'", f"'advent6-{self.slug}'")
        return (f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8">\n'
                '<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">\n'
                f'<meta name="apple-mobile-web-app-capable" content="yes">\n<title>{self.title} · Adventstagebuch Kl. 6</title>\n'
                f'{STYLE}{EXTRA_CSS}</head>\n<body><div id="wrap"><div id="stage">{"".join(self.slides)}\n'
                '<div id="nav"><button id="prev">◀ Zurück</button><div id="dots"></div><div id="score">Punkte: <b>0</b></div><button id="next">Weiter ▶</button></div>\n'
                f'</div></div>\n<script>{js}</script></body></html>')

def two(left, right, rflex=""):
    st = f' style="flex:{rflex}"' if rflex else ""
    return f'<div class="split"><div class="l">{left}</div><div class="r"{st}>{right}</div></div>'

# ====================================================================== Inhalte
def nikolaus():
    d = Deck("nikolaus", "Nikolaus")
    d.add("Nikolaus – heimlich helfen", d.titel("6. Dezember · Woche 2", "Nikolaus –<br>heimlich helfen", "Wer war der echte Nikolaus?", scene("nikolaus")))
    d.add("Einstieg: Wer war Nikolaus?", two(d.picks(
          "Was glaubst du über Nikolaus? Tippe alles an, was stimmt.",
          ["Er wohnt am Nordpol.", "Er war ein Bischof.", "Er hat wirklich gelebt.", "Er fährt mit Rentieren.", "Er half armen Menschen."],
          ("Auflösung anzeigen", "Nikolaus hat <b>wirklich gelebt</b>. Er war <b>Bischof</b> und <b>half armen Menschen</b>. Nordpol und Rentiere gehören zum Weihnachtsmann – das ist eine andere Figur."),
          multi=True), d.mc("wo", [("Wo lebte Nikolaus vor etwa 1700 Jahren?", ["in Lappland", "in Myra, in der heutigen Türkei", "in Rom"], 1)], 1,
          "<b>Myra</b> liegt in der heutigen Türkei. Nikolaus war dort Bischof.")))
    d.add("Die Legende von den drei Töchtern", d.story([
          "In Myra lebt ein Vater mit <b>drei Töchtern</b>. Die Familie ist sehr arm.",
          "Der Vater hat kein Geld. Seine Töchter haben keine gute Zukunft.",
          "Nikolaus hört davon. In der Nacht wirft er heimlich einen <b>Beutel mit Gold</b> durchs Fenster. Das macht er dreimal.",
          "Beim dritten Mal sieht ihn der Vater. Nikolaus sagt: <b>„Erzähl es niemandem!“</b> Er will keinen Dank."],
          scene("nikolaus"), "Darum bekommen Kinder bis heute heimlich Geschenke."))
    d.add("Aufgabe 1 · Erzähle die Legende in der richtigen Reihenfolge", d.seq("seq", [
          "Eine arme Familie lebt in Myra.", "Der Vater hat kein Geld für seine Töchter.", "Nikolaus wirft nachts Gold durchs Fenster.",
          "Der Vater sieht ihn beim dritten Mal.", "Nikolaus sagt: „Erzähl es niemandem!“"], ico("geschenk", "ge1")))
    d.add("Noch mehr Legenden", d.flips([
          (ico("korn", "ko"), "Kornwunder", "Hunger in Myra", "In Myra haben die Menschen Hunger. Nikolaus bittet Seeleute um Korn von ihrem Schiff. Am Ende fehlt auf dem Schiff <b>nichts</b> – und alle werden satt."),
          (ico("schiff", "sc"), "Seenot", "Sturm auf dem Meer", "Seeleute geraten in einen Sturm und beten zu Nikolaus. Der Sturm hört auf. Darum ist Nikolaus der <b>Schutzpatron der Seeleute</b>."),
          (ico("stiefel", "st"), "Der Stiefel", "Brauch heute", "Am Abend vor dem 6. Dezember stellen Kinder <b>Stiefel</b> vor die Tür. Am Morgen sind sie gefüllt – heimlich, wie bei Nikolaus.")]))
    d.add("Aufgabe 2 · Nikolaus oder Weihnachtsmann?", '<p class="lead">Ziehe jede Karte in das passende Feld.</p>' + d.zones("nw",
          [("n", "Nikolaus", "Bischof von Myra", RED), ("w", "Weihnachtsmann", "eine erfundene Figur", GREEN)],
          [("trägt eine Bischofsmütze (Mitra)", "n"), ("hat einen Bischofsstab", "n"), ("hat wirklich gelebt", "n"), ("Gedenktag am 6. Dezember", "n"),
           ("fährt mit Rentieren", "w"), ("wohnt am Nordpol", "w"), ("trägt eine rote Zipfelmütze", "w")], "two",
          "<b>Gut zu wissen:</b> Der Weihnachtsmann ist aus Geschichten über Nikolaus entstanden. Aber nur Nikolaus war ein echter Mensch – ein Heiliger."))
    d.add("Und du? Heimlich helfen", d.undu("Nikolaus half, ohne dass es jemand merken sollte. Was könntest du heimlich Gutes tun?",
          ["jemandem eine nette Nachricht schreiben", "zu Hause etwas erledigen, ohne gefragt zu werden", "jemandem etwas Süßes hinlegen",
           "einem Mitschüler etwas erklären", "eigene Idee"], "Ich will heimlich …", ico("herz", "he")))
    d.add("Das Wichtigste", d.heft("Wer war <u>Nikolaus</u>?", ["Bischof in <b>Myra</b> (heute Türkei)", "lebte vor etwa <b>1700 Jahren</b>", "half <b>armen Menschen</b> – oft heimlich", "Gedenktag: <b>6. Dezember</b>"],
          ico("mitra", "mi"), "Seine <u>Zeichen</u>", ["<b>Mitra:</b> Bischofsmütze", "<b>Stab:</b> Er sorgt für die Menschen wie ein Hirte", "<b>drei Goldkugeln:</b> die drei Töchter", "<b>Stiefel:</b> heimliche Geschenke"],
          "Nikolaus zeigt: Wer teilt und hilft, ohne Dank zu wollen, handelt wie Jesus."))
    d.add("Exit-Quiz: Was weißt du jetzt?", d.exit([
          ("Was war Nikolaus?", ["Bischof", "König", "Fischer"], 0),
          ("Wo lebte Nikolaus?", ["am Nordpol", "in Myra", "in Betlehem"], 1),
          ("Was warf er nachts durchs Fenster?", ["Brot", "Gold", "Briefe"], 1),
          ("Warum stellen Kinder Stiefel vor die Tür?", ["für heimliche Geschenke", "zum Trocknen", "für den Weihnachtsmann"], 0),
          ("Wer hat wirklich gelebt?", ["der Weihnachtsmann", "Nikolaus", "beide"], 1),
          ("Was wollte Nikolaus für seine Hilfe?", ["viel Dank", "Geld", "keinen Dank"], 2)], 8, "Heimlich helfen"))
    return d

def johannes():
    d = Deck("johannes", "Johannes der Täufer")
    d.add("Johannes der Täufer", d.titel("10. Dezember · Woche 2", "Johannes<br>der Täufer", "Er macht den Weg frei für Jesus", johannes_scene()))
    d.add("Einstieg: Den Weg frei machen", two(d.picks(
          "Wer hat dir schon einmal geholfen, damit du etwas schaffst? Tippe an.",
          ["meine Eltern", "ein Trainer", "große Geschwister", "eine Lehrerin", "ein Freund"],
          ("Denk mal nach: Was haben diese Menschen gemacht?", "Sie haben dir den <b>Weg frei gemacht</b>: dich vorbereitet und dir Mut gemacht. Genau das macht Johannes – er bereitet die Menschen auf <b>Jesus</b> vor.")),
          d.mc("name", [("Johannes heißt „der Täufer“, weil …", ["er Menschen im Fluss tauft", "er gern schwimmt", "er Kindern Namen gibt"], 0)], 1,
          "Richtig! Johannes tauft die Menschen im Fluss <b>Jordan</b>.")))
    d.add("Ein Mann in der Wüste", d.story([
          "Johannes ist ein Verwandter von Jesus. Seine Eltern heißen <b>Zacharias</b> und <b>Elisabet</b>.",
          "Als Erwachsener lebt er in der <b>Wüste</b>. Viele Menschen kommen zu ihm an den Fluss <b>Jordan</b>.",
          "Er ruft: <b>„Kehrt um!“</b> Das heißt: Ändert euer Leben! Dann tauft er die Menschen im Fluss.",
          "Eines Tages kommt auch <b>Jesus</b> und lässt sich von Johannes taufen."], johannes_scene("jo2"), "Johannes tauft Jesus im Jordan."))
    d.add("Steckbrief: Johannes", d.flips([
          (ico("gewand", "gw"), "Kleidung", "Was trägt er?", "Johannes trägt ein Gewand aus <b>Kamelhaaren</b> und einen Ledergürtel. Schöne Kleider braucht er nicht."),
          (ico("honig", "ho"), "Essen", "Was isst er?", "Er isst <b>Heuschrecken</b> und <b>wilden Honig</b> – das, was er in der Wüste findet."),
          (ico("fluss", "fl"), "Ort", "Wo lebt er?", "In der <b>Wüste</b> am Fluss <b>Jordan</b>. Dort tauft er die Menschen.")]))
    d.add("Aufgabe 1 · „Was sollen wir tun?“", '<p class="lead">Die Leute fragen Johannes: Was sollen wir tun? Was antwortet er wirklich (Lukas 3,10–14)?</p>' + d.zones("rat",
          [("j", "Das sagt Johannes", "Lukas 3,10–14", GREEN), ("n", "Das sagt er nicht", "", RED)],
          [("Wer zwei Gewänder hat, soll eines abgeben.", "j"), ("Wer Essen hat, soll teilen.", "j"), ("Verlangt nicht mehr Geld, als erlaubt ist.", "j"),
           ("Erpresst niemanden.", "j"), ("Zieht alle in die Wüste!", "n"), ("Esst nur noch Heuschrecken!", "n"), ("Ich bin der Retter der Welt.", "n")], "two",
          "<b>Genau:</b> Johannes verlangt nichts Besonderes. Er sagt: Fangt im Alltag an – mit <b>Teilen</b> und <b>Ehrlichkeit</b>."))
    d.add("Aufgabe 2 · Der Weg des Johannes", d.seq("seq", [
          "Johannes wird geboren.", "Er lebt in der Wüste.", "Er tauft Menschen im Jordan.", "Er tauft Jesus.", "Er kommt ins Gefängnis, weil er den König kritisiert."],
          ico("muschel", "mu"), "Johannes sagt die Wahrheit – auch zum König. Dafür muss er ins Gefängnis."))
    d.add("Aufgabe 3 · Lückentext", '<p class="lead">Ziehe die Wörter in die Lücken.</p>' + d.cloze("lt",
          "Johannes lebt in der {Wüste}. Er trägt ein Gewand aus {Kamelhaaren}. Er tauft die Menschen im Fluss {Jordan}. "
          "Er ruft: „{Kehrt um}!“ Auch {Jesus} lässt sich von ihm taufen. Johannes sagt: Ich bin nur eine {Stimme}."))
    d.add("Und du? Umkehren", d.undu("„Kehrt um!“ heißt: Ich ändere etwas, das nicht gut läuft. Was könntest du diese Woche ändern?",
          ["weniger am Handy sein", "mich entschuldigen", "netter zu meinen Geschwistern sein", "pünktlicher sein", "eigene Idee"],
          "Diese Woche ändere ich …", ico("muschel", "mu2")))
    d.add("Das Wichtigste", d.heft("Wer ist <u>Johannes</u>?", ["Verwandter von Jesus", "lebt in der <b>Wüste</b>", "tauft im <b>Jordan</b> – auch Jesus", "ruft: <b>„Kehrt um!“</b>"],
          ico("muschel", "mu3"), "Was <u>sagt</u> er?", ["<b>Teilt</b> Kleidung und Essen!", "Seid <b>ehrlich</b>!", "Macht euch <b>bereit</b> für Jesus!"],
          "Johannes bereitet den Weg für Jesus. Er zeigt nicht auf sich selbst, sondern auf Jesus."))
    d.add("Exit-Quiz: Was weißt du jetzt?", d.exit([
          ("Wo tauft Johannes?", ["im Jordan", "im Meer", "im Tempel"], 0),
          ("Was isst Johannes?", ["Brot und Fisch", "Heuschrecken und Honig", "nur Obst"], 1),
          ("Was heißt „Kehrt um!“?", ["Geht nach Hause!", "Ändert euer Leben!", "Dreht euch um!"], 1),
          ("Wen tauft Johannes auch?", ["Jesus", "Mose", "Nikolaus"], 0),
          ("Was sagt Johannes den Leuten?", ["Teilt mit anderen!", "Werdet reich!", "Zieht in die Wüste!"], 0),
          ("Warum kommt Johannes ins Gefängnis?", ["Er hat gestohlen.", "Er hat den König kritisiert.", "Er hat gelogen."], 1)], 12, "Bist du es?"))
    return d

def gaudete():
    d = Deck("gaudete", "Gaudete und Lucia")
    d.add("Gaudete und Lucia", d.titel("13. Dezember · Woche 3", "Freut euch!", "Gaudete und Lucia: Freude und Licht", kranz(3)))
    d.add("Einstieg: Freude im Dezember", two(d.picks(
          "Was macht dir im Dezember Freude? Du darfst mehrere wählen.",
          ["Schnee", "Plätzchen backen", "Lichter", "Ferien", "Geschenke", "Zeit mit der Familie"], None, True),
          d.mc("wort", [("Der 3. Advent heißt <b>Gaudete</b>. Das ist Latein und heißt …", ["Wacht auf!", "Freut euch!", "Kehrt um!"], 1)], 1,
          "Richtig! <b>Gaudete</b> heißt: Freut euch! Weihnachten ist schon nah.")))
    d.add("Der rosa Sonntag", d.story([
          "Am 3. Advent brennen schon <b>drei Kerzen</b>. Mehr als die Hälfte ist geschafft!",
          "Darum ist die Farbe heute oft <b>Rosa</b> – ein helleres Violett. Auf vielen Adventskränzen ist die dritte Kerze rosa.",
          "In der Bibel steht: <b>„Freut euch zu jeder Zeit!“</b> (Philipper 4,4)"], kranz(3, "kr2"), "Drei Kerzen brennen – eine davon ist rosa."))
    d.add("Aufgabe 1 · Die Farben der Kirche", '<p class="lead">Ziehe jedes Fest zu seiner Farbe.</p>' + d.zones("farben",
          [("v", "Violett", "Vorbereitung", VIOLET), ("w", "Weiß", "Freude, Fest", "#b9a36a"), ("r", "Rot", "Geist, Feuer", RED)],
          [("Advent", "v"), ("Fastenzeit", "v"), ("Weihnachten", "w"), ("Ostern", "w"), ("Pfingsten", "r"), ("Fest einer Märtyrerin", "r")], "three",
          "<b>Gut zu wissen:</b> An normalen Sonntagen im Jahr ist die Farbe <b>Grün</b>. Und an Gaudete darf es <b>Rosa</b> sein."))
    d.add("Lucia – die Leuchtende", d.story([
          "Lucia lebte vor etwa <b>1700 Jahren</b> auf der Insel <b>Sizilien</b>.",
          "Sie half armen Christen und brachte ihnen Essen. Sie blieb ihrem Glauben treu – bis zum Tod.",
          "Ihr Name kommt von <b>lux</b>: <b>Licht</b>. Ihr Fest ist am <b>13. Dezember</b>."], scene("lucia")))
    d.add("Lucia heute", d.flips([
          (ico("kranz", "lk"), "Lichterkranz", "in Schweden", "In <b>Schweden</b> trägt ein Mädchen am 13. Dezember ein weißes Kleid und einen <b>Kranz mit Lichtern</b> auf dem Kopf."),
          (ico("brot", "br"), "Luciabrötchen", "zum Frühstück", "Es gibt gelbe Brötchen mit Safran und Rosinen. Sie heißen „<b>Lussekatter</b>“."),
          (ico("kerze", "ke"), "Licht", "Was bedeutet das?", "Lucia bringt <b>Licht</b> in die dunkle Zeit – so wie Jesus Licht in die Welt bringt.")]))
    d.add("Aufgabe 2 · Ein gutes Kompliment", '<p class="lead">Freude kann man verschenken. Welche Sätze sind gute Komplimente?</p>' + d.zones("komp",
          [("g", "Gutes Kompliment", "macht wirklich Freude", GREEN), ("n", "Lieber nicht", "versteckter Stich", RED)],
          [("Du hast das Referat super erklärt.", "g"), ("Danke für deine Hilfe – das war stark.", "g"), ("Du spielst echt fair.", "g"),
           ("Schöne Schuhe – die waren bestimmt teuer.", "n"), ("Du bist gar nicht so schlecht, wie alle sagen.", "n")], "two",
          "<b>Tipp:</b> Ein gutes Kompliment lobt, was jemand <b>tut</b> oder <b>kann</b>."))
    d.add("Und du? Freude schenken", d.undu("Wem könntest du heute eine Freude machen?", ["meiner Mutter oder meinem Vater", "meinen Geschwistern", "einem Freund", "jemandem, der oft allein ist", "eigene Idee"],
          "Ich mache eine Freude, indem ich …", ico("herz", "he2")))
    d.add("Das Wichtigste", d.heft("<u>Gaudete</u>", ["3. Advent", "heißt: <b>Freut euch!</b>", "Farbe: <b>Rosa</b>", "Weihnachten ist <b>nah</b>"],
          ico("kerze", "ke2"), "<u>Lucia</u>", ["lebte auf <b>Sizilien</b>", "half armen Christen", "Name heißt: <b>Licht</b>", "Fest: <b>13. Dezember</b>"],
          "Mitten im dunklen Dezember feiern Christen Freude und Licht – denn Jesus kommt bald."))
    d.add("Exit-Quiz: Was weißt du jetzt?", d.exit([
          ("Was heißt Gaudete?", ["Freut euch!", "Betet!", "Wartet!"], 0),
          ("Welche Farbe hat der 3. Advent?", ["Grün", "Rosa", "Rot"], 1),
          ("Wie viele Kerzen brennen am 3. Advent?", ["zwei", "drei", "vier"], 1),
          ("Was bedeutet der Name Lucia?", ["Licht", "Stern", "Freude"], 0),
          ("Wo ist der Luciatag besonders bekannt?", ["in Schweden", "in Spanien", "in Polen"], 0),
          ("Welche Farbe hat Weihnachten?", ["Violett", "Weiß", "Grün"], 1)], 15, "Freut euch!"))
    return d

def verkuendigung():
    d = Deck("verkuendigung", "Maria sagt Ja")
    sc = scene("verkuendigung")
    d.add("Maria sagt Ja", d.titel("14. Dezember · Woche 3", "Maria<br>sagt Ja", "Der Engel Gabriel kommt nach Nazaret", sc))
    d.add("Einstieg: Eine große Nachricht", two(d.picks(
          "Wie reagierst du, wenn du eine riesige Nachricht bekommst? Tippe an.",
          ["Ich freue mich.", "Ich erschrecke.", "Ich habe Fragen.", "Ich muss erst nachdenken.", "Ich erzähle es sofort weiter."],
          ("Denk mal nach: Und Maria?", "Maria erlebt das alles: Sie <b>erschrickt</b>, sie hat <b>Fragen</b> – und am Ende sagt sie <b>Ja</b>.")),
          d.mc("wort", [("„Verkündigung“ heißt …", ["eine wichtige Nachricht sagen", "ein Fest feiern", "ein Lied singen"], 0)], 1,
          "Richtig! Der Engel <b>verkündet</b> Maria: Du wirst die Mutter von Jesus.")))
    d.add("Der Engel bei Maria", d.story([
          "Gott schickt den Engel <b>Gabriel</b> in das kleine Dorf <b>Nazaret</b>. Dort wohnt Maria. Sie ist noch jung und mit <b>Josef</b> verlobt.",
          "Der Engel sagt: <b>„Fürchte dich nicht, Maria! Du wirst einen Sohn bekommen. Du sollst ihn Jesus nennen.“</b>",
          "Maria fragt: <b>„Wie soll das gehen?“</b> Der Engel antwortet: „Für Gott ist nichts unmöglich.“",
          "Da sagt Maria: <b>„Mir geschehe, wie du es gesagt hast.“</b>"], sc, "nach Lukas 1,26–38"))
    d.add("Aufgabe 1 · Wer sagt das?", '<p class="lead">Ziehe jeden Satz zu der Person, die ihn sagt.</p>' + d.zones("wer",
          [("e", "Engel Gabriel", "Gottes Bote", GOLD), ("m", "Maria", "eine junge Frau aus Nazaret", BLUE)],
          [("Fürchte dich nicht!", "e"), ("Du sollst ihn Jesus nennen.", "e"), ("Für Gott ist nichts unmöglich.", "e"),
           ("Wie soll das gehen?", "m"), ("Mir geschehe, wie du es gesagt hast.", "m")], "two"))
    d.add("Aufgabe 2 · Erzähle die Geschichte nach", d.seq("seq", [
          "Gott schickt den Engel Gabriel nach Nazaret.", "Der Engel grüßt Maria.", "Maria erschrickt.", "Maria fragt: „Wie soll das gehen?“", "Maria sagt Ja."],
          ico("engel", "en")))
    d.add("Gut zu wissen", d.flips([
          (ico("engel", "en2"), "Gabriel", "Gottes Bote", "Der Name <b>Gabriel</b> bedeutet: „Gott ist stark“. Engel bringen in der Bibel Botschaften von Gott."),
          (ico("stern", "st2"), "Jesus", "Was heißt der Name?", "<b>Jesus</b> heißt: „Gott rettet“. Schon der Name sagt, wer er ist."),
          (ico("lilie", "li"), "Ave Maria", "ein Gebet", "Das Gebet „<b>Gegrüßet seist du, Maria</b>“ beginnt mit den Worten des Engels. Katholiken und Orthodoxe beten es oft.")]))
    d.add("Und du? Mut zum Ja", d.undu("Maria wusste nicht, was alles kommt. Trotzdem hat sie Gott vertraut. Wann brauchst du Mut zum Ja?",
          ["bei etwas Neuem", "wenn ich mich entschuldige", "wenn ich jemandem helfe", "wenn ich vor der Klasse spreche", "eigene Idee"],
          "Ich brauche Mut, wenn …", ico("lilie", "li2")))
    d.add("Das Wichtigste", d.heft("Die <u>Verkündigung</u>", ["Engel <b>Gabriel</b> kommt zu Maria", "in <b>Nazaret</b>", "Botschaft: Du bekommst einen Sohn: <b>Jesus</b>"],
          ico("engel", "en3"), "Marias <u>Antwort</u>", ["Sie <b>erschrickt</b>", "Sie stellt <b>Fragen</b>", "Sie sagt <b>Ja</b> und vertraut Gott"],
          "Das Fest der Verkündigung ist am <b>25. März</b> – genau neun Monate vor Weihnachten."))
    d.add("Exit-Quiz: Was weißt du jetzt?", d.exit([
          ("Wie heißt der Engel?", ["Michael", "Gabriel", "Raphael"], 1),
          ("Wo wohnt Maria?", ["in Nazaret", "in Rom", "in Betlehem"], 0),
          ("Was sagt der Engel zuerst?", ["Fürchte dich nicht!", "Steh auf!", "Geh nach Hause!"], 0),
          ("Was bedeutet der Name Jesus?", ["Gott rettet", "kleiner König", "Licht"], 0),
          ("Wie antwortet Maria am Ende?", ["Nein.", "Mir geschehe, wie du es gesagt hast.", "Ich weiß nicht."], 1),
          ("Wann ist das Fest der Verkündigung?", ["am 25. März", "am 6. Dezember", "am 1. Januar"], 0)], 16, "Besuch vom Engel"))
    return d

def weihnachten():
    d = Deck("weihnachten", "Matthäus oder Lukas?")
    sc = scene("heiligabend")
    d.add("Matthäus oder Lukas?", d.titel("24. Dezember · Heiligabend", "Matthäus<br>oder Lukas?", "Zwei Bücher erzählen Weihnachten", sc))
    d.add("Einstieg: Wer ist dabei?", two(d.picks(
          "Wer gehört für dich zur Weihnachtsgeschichte? Tippe alle an.",
          ["Maria", "Josef", "Hirten", "Sterndeuter", "Engel", "Ochs und Esel", "Weihnachtsmann"],
          ("Auflösung anzeigen", "Fast alle stehen in der Bibel – aber in <b>zwei verschiedenen</b> Geschichten! <b>Ochs und Esel</b> kommen in der Weihnachtsgeschichte nicht vor – und der Weihnachtsmann sowieso nicht."), multi=True),
          d.mc("ev", [("Wie viele Evangelien erzählen von der Geburt Jesu?", ["eins", "zwei", "vier"], 1)], 1,
          "Richtig! Nur <b>Matthäus</b> und <b>Lukas</b> erzählen davon – jeder auf seine Weise.")))
    d.add("Zwei Geschichten", d.flips([
          (ico("stern", "st3"), "Matthäus", "mit Josef", "Bei Matthäus träumt <b>Josef</b> von einem Engel. <b>Sterndeuter</b> folgen einem <b>Stern</b> und bringen Geschenke. Danach flieht die Familie nach <b>Ägypten</b>."),
          (ico("schaf", "sf"), "Lukas", "mit Maria", "Bei Lukas kommt der Engel zu <b>Maria</b>. Jesus liegt in einer <b>Krippe</b>. <b>Hirten</b> hören die Botschaft der Engel und kommen zum Stall."),
          (ico("betlehem", "be"), "Beide", "erzählen das", "Beide sagen: Jesus wird in <b>Betlehem</b> geboren. Seine Eltern sind <b>Maria und Josef</b>. In ihm kommt <b>Gott zu uns</b>.")],
          "Tippe auf jede Karte. Was erzählt wer?"))
    d.add("Aufgabe 1 · Wer erzählt das?", '<p class="lead">Ziehe jede Karte in das passende Feld.</p>' + d.zones("mlb",
          [("m", "Matthäus", "Josef im Mittelpunkt", BLUE), ("l", "Lukas", "Maria im Mittelpunkt", RED), ("b", "beide", "", GREEN)],
          [("Sterndeuter folgen einem Stern.", "m"), ("Ein Engel spricht im Traum zu Josef.", "m"), ("Die Familie flieht nach Ägypten.", "m"),
           ("Hirten auf dem Feld", "l"), ("Jesus liegt in einer Krippe.", "l"), ("Der Engel Gabriel kommt zu Maria.", "l"),
           ("Jesus wird in Betlehem geboren.", "b"), ("Maria und Josef sind seine Eltern.", "b")], "three"))
    d.add("Aufgabe 2 · Die Geschichte bei Lukas", d.seq("lk", [
          "Kaiser Augustus will alle Menschen zählen lassen.", "Maria und Josef gehen nach Betlehem.", "Jesus wird geboren und in eine Krippe gelegt.",
          "Ein Engel erscheint den Hirten.", "Die Hirten finden das Kind."], ico("krippe", "kp")))
    d.add("Aufgabe 3 · Die Geschichte bei Matthäus", d.seq("mt", [
          "Sterndeuter sehen einen neuen Stern.", "Sie fragen König Herodes in Jerusalem.", "Der Stern führt sie nach Betlehem.",
          "Sie schenken Gold, Weihrauch und Myrrhe.", "Sie gehen auf einem anderen Weg nach Hause."], ico("geschenk", "ge2")))
    d.add("Weihnachten feiern", two(d.mc("fest", [
          ("Welche Farbe hat die Kirche an Weihnachten?", ["Violett", "Weiß", "Grün"], 1),
          ("Viele orthodoxe Christen feiern Weihnachten am 7. Januar. Warum?", ["Sie benutzen einen anderen Kalender.", "Sie haben es vergessen.", "Jesus wurde im Januar geboren."], 0),
          ("Wann feiert die Kirche die Sterndeuter?", ["am 6. Januar", "am 24. Dezember", "an Ostern"], 0)], 1,
          "Super! Weihnachten wird auf der ganzen Welt gefeiert – manchmal an verschiedenen Tagen, aber immer mit derselben Botschaft: <b>Gott wird Mensch.</b>"),
          f'<div class="pic" style="height:300px">{ico("kalender", "ka")}</div>', ".6"))
    d.add("Und du? Was ist dir wichtig?", d.undu("Was ist für dich das Wichtigste an Weihnachten?", ["Zeit mit der Familie", "der Gottesdienst", "Geschenke", "gutes Essen", "Ruhe und Ferien", "eigene Idee"],
          "Für mich ist an Weihnachten wichtig …", ico("stern", "st4")))
    d.add("Das Wichtigste", d.heft("<u>Matthäus</u>", ["Josef träumt", "Stern und Sterndeuter", "Gold, Weihrauch, Myrrhe", "Flucht nach Ägypten"],
          ico("krippe", "kp2"), "<u>Lukas</u>", ["Engel bei Maria", "Weg nach Betlehem", "Krippe im Stall", "Hirten und Engel"],
          "Zwei Geschichten, eine Botschaft: In Jesus kommt <b>Gott selbst zu uns</b>."))
    d.add("Exit-Quiz: Was weißt du jetzt?", d.exit([
          ("Bei wem kommen die Hirten vor?", ["Matthäus", "Lukas", "bei beiden"], 1),
          ("Bei wem kommen die Sterndeuter vor?", ["Matthäus", "Lukas", "bei beiden"], 0),
          ("Wo wird Jesus geboren?", ["in Nazaret", "in Betlehem", "in Jerusalem"], 1),
          ("Wohin legt Maria das Kind?", ["in eine Krippe", "in ein Bett", "in einen Korb"], 0),
          ("Was bringen die Sterndeuter?", ["Brot und Wein", "Gold, Weihrauch, Myrrhe", "Spielzeug"], 1),
          ("Was ist die Botschaft von Weihnachten?", ["Gott kommt zu uns.", "Es gibt Geschenke.", "Es ist Winter."], 0)], 26, "Heiligabend"))
    return d

DECKS = [("nikolaus", nikolaus, "6. Dezember", "mitra"), ("johannes", johannes, "10. Dezember", "muschel"),
         ("gaudete", gaudete, "13. Dezember", "kranz"), ("verkuendigung", verkuendigung, "14. Dezember", "engel"),
         ("weihnachten", weihnachten, "24. Dezember", "stern")]

def hub(decks):
    items = [("../kl6-advent/", "3. Dezember", "Advent – Gott kommt an", I.obj("osterkerze", "hb0"))]
    items += [(f"{slug}/", when, d.title, ico(ic, "hb" + slug)) for (slug, _, when, ic), d in zip(DECKS, decks)]
    tiles = "".join(f'<a class="gcard" href="{h}" style="text-decoration:none;color:inherit;display:block;padding:14px">'
                    f'<div class="gpic" style="height:150px!important">{p}</div><span class="date">{w}</span>'
                    f'<div class="gname" style="margin-top:8px;font-size:24px">{t}</div></a>' for h, w, t, p in items)
    return (f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">'
            f'<title>Adventstagebuch · Klasse 6</title>{STYLE}</head><body><div id="wrap"><div id="stage">'
            '<section class="slide on"><div class="shead"><span class="no">6</span>Mein Adventstagebuch · Präsentationen</div>'
            '<p class="lead">Zu diesen Tagen hat dein Tagebuch einen QR-Code. Tippe auf eine Karte.</p>'
            f'<div class="ggrid" style="grid-template-columns:repeat(3,1fr);gap:20px">{tiles}</div></section></div></div>'
            '<script>const st=document.getElementById("stage");function fit(){st.style.transform="scale("+Math.min(innerWidth/1200,innerHeight/800)*.985+")"}'
            'addEventListener("resize",fit);fit()</script></body></html>')

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    decks = []
    for slug, fn, _w, _i in DECKS:
        d = fn(); decks.append(d)
        p = os.path.join(OUT, slug); os.makedirs(p, exist_ok=True)
        open(os.path.join(p, "index.html"), "w", encoding="utf-8").write(d.html())
        print(slug, len(d.slides), "Folien, max", d.mx)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(hub(decks))
