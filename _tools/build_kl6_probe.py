"""Klasse 6 (GAMS): Wiederholung für die Probe am 10.12.2026 – Kirchenjahr / liturgische Farben + Kirchengebäude.
Stil und Grund-JavaScript wie gams/kl6-advent/ (über die Deck-Klasse aus build_advent6.py).
Aufruf: python3 _tools/build_kl6_probe.py  →  gams/kl6-probe-kirchenjahr-kirche/index.html
Die Kreis- und Messgewand-Grafiken (kreis_svg, kasel) nutzt auch das Probe-Skript für die Arbeitsblätter."""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import illus as I
from illus import INK, RED, GOLD, GREEN, VIOLET, WOOD
import build_advent6 as A

OUT = os.path.join(ROOT, "gams", "kl6-probe-kirchenjahr-kirche")
WHITE_C = "#fff4cf"
FARBE = {"V": VIOLET, "W": WHITE_C, "R": RED, "G": GREEN}

# ---------------------------------------------------------------- Grafiken
KREIS = [("Advent", "V"), ("Weihnachten", "W"), ("Zeit im Jahreskreis", "G"), ("Fastenzeit", "V"),
         ("Palmsonntag", "R"), ("Karfreitag", "R"), ("Ostern", "W"), ("Pfingsten", "R"),
         ("Zeit im Jahreskreis", "G"), ("Christkönig", "W")]


def kreis_svg(segs=KREIS, color=True, labels=True, numbers=False, uid="kr", bw=False, size=None):
    """Kirchenjahreskreis. segs: Liste (Name, Farbschlüssel). Start oben (1. Advent), im Uhrzeigersinn."""
    n = len(segs); cx = cy = 200; r0, r1 = 46, 176
    step = 2 * math.pi / n; a0 = -math.pi / 2
    pol = lambda r, a: (cx + r * math.cos(a), cy + r * math.sin(a))
    out = []
    for i, (name, k) in enumerate(segs):
        a, b = a0 + i * step, a0 + (i + 1) * step
        p = [pol(r0, a), pol(r1, a), pol(r1, b), pol(r0, b)]
        fill = FARBE[k] if color else "#fff"
        out.append(f'<path d="M{p[0][0]:.1f} {p[0][1]:.1f}L{p[1][0]:.1f} {p[1][1]:.1f}A{r1} {r1} 0 0 1 {p[2][0]:.1f} {p[2][1]:.1f}'
                   f'L{p[3][0]:.1f} {p[3][1]:.1f}A{r0} {r0} 0 0 0 {p[0][0]:.1f} {p[0][1]:.1f}Z" fill="{fill}" stroke-width="2.6"/>')
        m = a0 + (i + .5) * step
        deg = math.degrees(m); flip = 90 < (deg % 360) < 270
        tx, ty = pol((r0 + r1) / 2 + 4, m)
        rot = deg + (180 if flip else 0)
        tcol = "#fff" if color and k in "VRG" else INK
        if labels:
            words = name.split(" ") if len(name) > 12 else [name]
            if len(words) > 2: words = [" ".join(words[:2]), " ".join(words[2:])]
            for j, w in enumerate(words):
                dy = (j - (len(words) - 1) / 2) * 17
                out.append(f'<text x="{tx:.1f}" y="{ty:.1f}" dy="{dy:.0f}" transform="rotate({rot:.1f} {tx:.1f} {ty:.1f})" text-anchor="middle" '
                           f'dominant-baseline="middle" font-size="15" font-weight="700" fill="{tcol}" stroke="none">{w}</text>')
        if numbers:
            nx, ny = pol((r0 + r1) / 2 + 4, m)
            out.append(f'<circle cx="{nx:.1f}" cy="{ny:.1f}" r="15" fill="#fff" stroke-width="2.4"/>'
                       f'<text x="{nx:.1f}" y="{ny+6:.1f}" text-anchor="middle" font-size="17" font-weight="700" fill="{INK}" stroke="none">{i+1}</text>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r0}" fill="#fff" stroke-width="2.6"/>'
               f'<path d="M{cx-4} {cy-26}h8v14h14v8h-14v26h-8v-26h-14v-8h14Z" fill="{GOLD if not bw else "#fff"}" stroke-width="2"/>')
    # Pfeil "Start"
    r = r1 + 12; sa, ea = a0 - .02, a0 + step * .8
    sx, sy = pol(r, sa); ex, ey = pol(r, ea); an = ea + math.pi / 2
    out.append(f'<path d="M{sx:.1f} {sy:.1f}A{r} {r} 0 0 1 {ex:.1f} {ey:.1f}" fill="none" stroke-width="3"/>'
               f'<path d="M{ex-9*math.cos(an-.5):.1f} {ey-9*math.sin(an-.5):.1f}L{ex:.1f} {ey:.1f}L{ex-9*math.cos(an+.5):.1f} {ey-9*math.sin(an+.5):.1f}" fill="none" stroke-width="3"/>'
               f'<text x="{cx-8}" y="10" text-anchor="end" font-size="15" font-weight="700" fill="{INK}" stroke="none">Start: 1. Advent</text>')
    return I.svg("".join(out), vb="-10 -10 420 420", uid=uid, extra='aria-hidden="true"')


def kasel(col, uid="ks", label=None):
    """Messgewand (Kasel) in einer liturgischen Farbe."""
    lab = (f'<text x="100" y="196" text-anchor="middle" font-size="20" font-weight="700" fill="{INK}" stroke="none">{label}</text>' if label else "")
    return I.svg(f'<path d="M100 22 C70 22 34 40 24 66 L44 176 H156 L176 66 C166 40 130 22 100 22Z" fill="{col}" stroke-width="3"/>'
                 f'<path d="M84 26 Q100 44 116 26" fill="#fbf6ec" stroke-width="2.6"/>'
                 f'<path d="M92 44 H108 V176 H92Z" fill="{GOLD}" opacity=".85" stroke="none"/><path d="M100 70 V96 M88 82 H112" stroke-width="3"/>'
                 + lab, vb="0 0 200 200", uid=uid, extra='aria-hidden="true"')


# ---------------------------------------------------------------- Präsentation
def deck():
    d = A.Deck("probe-kj-kirche", "Fit für die Probe")
    two = A.two
    d.add("Fit für die Probe", d.titel("Religion · Klasse 6 · Probe am 10. Dezember", "Fit für die Probe!",
          "Kirchenjahr, liturgische Farben und das Kirchengebäude", kreis_svg(uid="k0")).replace(
          "Am Ende siehst du deine Punkte – dann geht es im Tagebuch weiter.", "Am Ende machst du den Probe-Check. Was du noch nicht kannst, lernst du mit dem Lernzettel."))

    # ---------- Teil 1 Kirchenjahr
    d.add("Teil 1 · Das Kirchenjahr auf einen Blick", two(
          '<div class="story"><p>Das Kirchenjahr <b>beginnt am 1. Advent</b> und <b>endet mit dem Christkönigssonntag</b>.</p>'
          '<p>Es ist ein <b>Kreis</b>: Jedes Jahr gehen wir den Weg Jesu mit – von seiner Geburt bis zu Ostern und Pfingsten.</p>'
          '<p><b>Ostern</b> ist das wichtigste Fest: Jesus ist auferstanden.</p></div>'
          + d.mc("start", [("Wann beginnt das Kirchenjahr?", ["am 1. Januar", "am 1. Advent", "an Ostern"], 1),
                           ("Mit welchem Fest endet es?", ["Christkönig", "Silvester", "Pfingsten"], 0)], 1),
          kreis_svg(uid="k1"), ".9"))

    d.add("Aufgabe 1 · Die drei Festkreise", '<p class="lead">Ziehe jedes Fest in den richtigen Festkreis.</p>' + d.zones("festkreise",
          [("w", "Weihnachtsfestkreis", "1. Advent bis Taufe des Herrn", GOLD), ("o", "Osterfestkreis", "Aschermittwoch bis Pfingsten", RED),
           ("j", "Zeit im Jahreskreis", "die „normalen“ Sonntage", GREEN)],
          [("Advent", "w"), ("Weihnachten", "w"), ("Erscheinung des Herrn", "w"), ("Aschermittwoch", "o"), ("Palmsonntag", "o"),
           ("Karfreitag", "o"), ("Ostern", "o"), ("Pfingsten", "o"), ("ein Sonntag im Juli", "j"), ("Christkönig", "j")], "three",
          "<b>Merke:</b> Weihnachten und Ostern haben je einen eigenen Festkreis. Dazwischen liegt die Zeit im Jahreskreis."))

    d.add("Aufgabe 2 · Die richtige Reihenfolge", '<p class="lead">Bringe die Feste in die Reihenfolge des Kirchenjahres. Fang beim 1. Advent an.</p>'
          + d.seq("reihe", ["Advent", "Weihnachten", "Aschermittwoch", "Palmsonntag", "Karfreitag", "Ostern", "Pfingsten", "Christkönig"],
                  reveal="<b>Richtig!</b> Ostern liegt in der Mitte – von hier aus wird gezählt: Pfingsten ist <b>50 Tage</b> nach Ostern."))

    def fl(key, t, s, b):
        return (I.svg(f'<g transform="translate(0 0)">{I.OBJECTS[key][1]("f" + key)}</g>', uid="f" + key), t, s, b)
    d.add("Was feiern wir an diesem Fest?", d.flips([
          (A.ico("krippe", "fk1"), "Weihnachten", "25. Dezember", "Gott wird Mensch: <b>Jesus wird geboren</b>."),
          (A.ico("stern", "fk2"), "Erscheinung des Herrn", "6. Januar", "Die <b>Sterndeuter</b> finden Jesus. Er ist für alle Menschen da."),
          fl("kreuz", "Karfreitag", "vor Ostern", "Jesus <b>stirbt am Kreuz</b> – aus Liebe zu uns Menschen."),
          fl("osterkerze", "Ostern", "das wichtigste Fest", "Jesus ist <b>von den Toten auferstanden</b>."),
          (I.svg('<g transform="translate(100 104) scale(7.5)" stroke-width=".35"><path d="M-9 1 Q-4 -2 0 0 Q3 -8 8 -9 Q5 -3 4 1 Q8 2 10 1 Q7 6 0 6 Q-5 6 -9 1 Z" fill="#fff"/><circle cx="-5.5" cy="1.5" r=".7" fill="#2d2a26" stroke="none"/></g>'
                 + "".join(f'<path d="M{x} 40 q-8 -14 0 -26 q8 12 0 26Z" fill="{RED}" stroke-width="2"/>' for x in (70, 100, 130)), uid="fk5"),
           "Pfingsten", "50 Tage nach Ostern", "Der <b>Heilige Geist</b> kommt auf die Jünger. <b>Geburtstag der Kirche</b>."),
          (A.ico("mitra", "fk6").replace(RED, GOLD).replace(f'stroke="{GOLD}"', f'stroke="{RED}"'), "Christkönig", "letzter Sonntag",
           "Jesus ist <b>König der ganzen Welt</b>. Das Kirchenjahr endet."),
          ], "Tippe auf jede Karte und lies, was gefeiert wird."))

    d.add("Aufgabe 3 · Fest und Bedeutung", '<p class="lead">Was passt zusammen? Ziehe jede Bedeutung zum Fest.</p>' + d.zones("bedeutung",
          [("we", "Weihnachten", "", GOLD), ("kf", "Karfreitag", "", RED), ("os", "Ostern", "", GOLD),
           ("hf", "Christi Himmelfahrt", "", "#8aa9c9"), ("pf", "Pfingsten", "", RED), ("ck", "Christkönig", "", GOLD)],
          [("Jesus wird geboren.", "we"), ("Jesus stirbt am Kreuz.", "kf"), ("Jesus ist auferstanden.", "os"),
           ("Jesus kehrt zu Gott, seinem Vater, zurück.", "hf"), ("Der Heilige Geist kommt.", "pf"), ("Jesus ist König der Welt.", "ck")], "three"))

    # ---------- liturgische Farben
    kd = [("V", "Violett", "Umkehr, Vorbereitung", "Advent · Fastenzeit"), ("W", "Weiß", "Freude, Licht", "Weihnachten · Ostern · Christkönig"),
          ("R", "Rot", "Heiliger Geist (Feuer), Leiden und Blut", "Palmsonntag · Karfreitag · Pfingsten"), ("G", "Grün", "Hoffnung, Wachsen", "Zeit im Jahreskreis")]
    d.add("Die liturgischen Farben", d.flips(
          [(kasel(FARBE[k], "kk" + k), n, "tippen!", f"bedeutet: <b>{b}</b><br><br>{z}") for k, n, b, z in kd],
          "Der Priester trägt ein <b>Messgewand</b>. Seine Farbe zeigt, was gefeiert wird. Tippe auf jede Karte.")
          + '<div class="merke" style="margin-top:10px"><b>Extra:</b> Rosa am 3. Advent · Schwarz bei Beerdigungen möglich.</div>')

    d.add("Aufgabe 4 · Welche Farbe passt?", '<p class="lead">Ziehe jedes Fest zur richtigen Farbe.</p>' + d.zones("farben",
          [("v", "Violett", "Umkehr, Vorbereitung", VIOLET), ("w", "Weiß", "Freude, Licht", "#b9a36a"),
           ("r", "Rot", "Heiliger Geist, Leiden", RED), ("g", "Grün", "Hoffnung, Wachsen", GREEN)],
          [("2. Advent", "v"), ("Aschermittwoch", "v"), ("Weihnachten", "w"), ("Ostersonntag", "w"), ("Christkönig", "w"),
           ("Pfingsten", "r"), ("Karfreitag", "r"), ("ein Sonntag im Juli", "g")], "two"))

    d.add("Aufgabe 5 · Farbdetektive", two(
          '<p class="lead">Der Priester kommt in die Kirche. Was für ein Tag kann heute sein?</p>'
          + d.mc("detektiv", [("Das Messgewand ist <b>grün</b>.", ["Ostern", "ein Sonntag im Jahreskreis", "Pfingsten"], 1),
                              ("Das Messgewand ist <b>rot</b>.", ["Pfingsten", "Weihnachten", "1. Advent"], 0),
                              ("Das Messgewand ist <b>violett</b>.", ["Christkönig", "Ostern", "Fastenzeit"], 2),
                              ("Das Messgewand ist <b>weiß</b>.", ["Karfreitag", "Weihnachten", "Aschermittwoch"], 1)], 1),
          '<div class="pic" style="height:420px">' + kasel(GREEN, "det", None) + '</div>'
          '<p class="hint">Tipp für die Probe: Begründe immer mit der <b>Bedeutung</b> der Farbe!</p>', ".8"))

    # ---------- Teil 2 Kirchengebäude
    nums = {"tabernakel": 1, "altar": 2, "ambo": 3, "osterkerze": 4, "beichtstuhl": 5, "taufbecken": 6, "orgel": 7, "weihwasser": 8}
    names = ["Tabernakel", "Altar", "Ambo", "Osterkerze", "Beichtstuhl", "Taufbecken", "Orgel", "Weihwasserbecken"]
    rows = "".join(f'<div class="slotrow"><span class="nr">{i+1}</span><div class="zone single" data-key="{i+1}"></div></div>' for i in range(8))
    d.add("Teil 2 · Aufgabe 6 · Der Grundriss der Kirche",
          '<div class="split"><div class="l" style="flex:.8"><div class="pic" style="height:600px">' + I.church_plan("pl", nums) + '</div></div>'
          f'<div class="r"><p class="lead" style="margin-top:0">Ziehe die Namen zur passenden Nummer.</p><div class="seq">{rows}</div>'
          + d.chips([(t, i + 1) for i, t in enumerate(names)], "seqpool") + d.taskbar("plan") + '</div></div>')

    objs = [("altar", "Altar"), ("ambo", "Ambo"), ("tabernakel", "Tabernakel"), ("ewigeslicht", "Ewiges Licht"), ("taufbecken", "Taufbecken"), ("weihwasser", "Weihwasserbecken")]
    d.add("Aufgabe 7 · Wozu ist das da?", '<p class="lead">Ziehe jede Erklärung zum passenden Ort oder Gegenstand.</p>' + d.zones("wozu",
          [(k, n, "", WOOD) for k, n in objs],
          [("Tisch des Herrn: Hier wird die Eucharistie gefeiert.", "altar"), ("Lesepult: Hier wird aus der Bibel vorgelesen.", "ambo"),
           ("Schrank für die geweihten Hostien.", "tabernakel"), ("Rote Lampe: Jesus ist im Tabernakel gegenwärtig.", "ewigeslicht"),
           ("Hier wird man getauft.", "taufbecken"), ("Am Eingang: Kreuzzeichen – Erinnerung an die Taufe.", "weihwasser")], "three"))

    d.add("Aufgabe 8 · Wo bin ich? – Kirchenrätsel", d.mc("raetsel", [
          ("Ich bin rot und brenne Tag und Nacht beim Tabernakel.", ["Osterkerze", "Ewiges Licht", "Opferkerze"], 1),
          ("Ich bin ein Tisch. Ich stehe im Mittelpunkt der Kirche.", ["Ambo", "Altar", "Beichtstuhl"], 1),
          ("Hier kann man mit dem Priester über seine Schuld sprechen.", ["Sakristei", "Taufbecken", "Beichtstuhl"], 2),
          ("Ich werde in der Osternacht entzündet. Auf mir steht Alpha und Omega.", ["Osterkerze", "Ewiges Licht", "Adventskerze"], 0),
          ("14 Bilder an der Wand zeigen den Leidensweg Jesu.", ["Kirchenfenster", "Kreuzweg", "Lektionar"], 1),
          ("Ich bin die „Königin der Instrumente“ und stehe meist hinten oben.", ["Glocke", "Orgel", "Ambo"], 1)]))

    d.add("Aufgabe 9 · Lückentext", '<p class="lead">Ziehe die Wörter in die Lücken. Zwei Wörter bleiben übrig.</p>' + d.cloze("luecke",
          "Viele Kirchen sind „geostet“: Der {Altar} zeigt nach {Osten}, wo die Sonne aufgeht. Das ist ein Zeichen für den "
          "{auferstandenen} Christus. Die Gemeinde sitzt im {Kirchenschiff}. Wer in die Kirche kommt, macht mit {Weihwasser} ein Kreuzzeichen. "
          "Das erinnert an die {Taufe}.", ["Westen", "Ambo"]))

    d.add("Lernzettel für die Probe", d.heft("<u>Kirchenjahr</u>",
          ["Beginn: <b>1. Advent</b> · Ende: <b>Christkönig</b>", "wichtigstes Fest: <b>Ostern</b>",
           "Festkreise: <b>Weihnachten</b> · <b>Ostern</b> · <b>Jahreskreis</b>",
           "<b>violett</b> Umkehr · <b>weiß</b> Freude · <b>rot</b> Hl. Geist, Leiden · <b>grün</b> Hoffnung"],
          kasel(WHITE_C, "hk"), "<u>Kirchengebäude</u>",
          ["<b>Altar</b> – Tisch für die Eucharistie", "<b>Ambo</b> – Lesepult für das Wort Gottes",
           "<b>Tabernakel</b> + <b>Ewiges Licht</b> – Jesus ist da", "<b>Taufbecken</b>, <b>Weihwasser</b> – Taufe"],
          "Lerne für jede Farbe die Bedeutung und ein Fest – und für jeden Ort in der Kirche, wozu er da ist."))

    d.add("Probe-Check: Was weißt du schon?", d.exit([
          ("Welches Fest ist das wichtigste im Kirchenjahr?", ["Weihnachten", "Ostern", "Pfingsten"], 1),
          ("Was bedeutet die Farbe Violett?", ["Umkehr und Vorbereitung", "Freude", "Hoffnung"], 0),
          ("Wie viele Tage nach Ostern ist Pfingsten?", ["40 Tage", "50 Tage", "7 Tage"], 1),
          ("Welche Farbe trägt der Priester an Weihnachten?", ["Rot", "Grün", "Weiß"], 2),
          ("Was wird im Tabernakel aufbewahrt?", ["die Bibel", "die geweihten Hostien", "das Weihwasser"], 1),
          ("Was ist der Ambo?", ["das Lesepult", "der Altar", "der Kirchturm"], 0),
          ("Welche Farbe hat die Zeit im Jahreskreis?", ["Grün", "Violett", "Weiß"], 0),
          ("In welche Richtung zeigt der Altar meist?", ["nach Westen", "nach Norden", "nach Osten"], 2)], 0, "")
          .replace('<p class="hint" style="margin-top:14px;font-size:20px">Weiter im Tagebuch auf Seite 0: </p>',
                   '<p class="hint" style="margin-top:14px;font-size:20px">Weniger als 6 richtig? Schau dir die Folien noch einmal an. Viel Erfolg am Donnerstag!</p>'))
    return d


def html(d):
    h = d.html()
    h = h.replace(f"<title>{d.title} · Adventstagebuch Kl. 6</title>", "<title>Fit für die Probe · Kirchenjahr und Kirche · Religion Kl. 6</title>")
    h = h.replace(A.EXTRA_CSS, A.EXTRA_CSS + "<style>.gzgrid.four{grid-template-columns:repeat(4,1fr)}.zone.gz.short{min-height:150px}"
                  ".seq .slotrow{margin-bottom:6px}"
                  "#s5 .flipgrid.three .flip{height:286px}#s5 .flipgrid.three .ff svg{height:118px}#s5 .flipgrid.three .ff{font-size:22px;gap:4px}#s5 .fbk,#s5 .fbk p{font-size:22px}"
                  "#s7 .flipgrid.three{grid-template-columns:repeat(4,1fr)}#s7 .flipgrid.three .flip{height:440px}#s7 .flipgrid.three .ff svg{height:210px}#s7 .fbk,#s7 .fbk p{font-size:22px}#s10 .slotrow{margin-bottom:2px}#s10 .slotrow .zone{min-height:36px;height:40px;padding:2px 6px}#s10 .lead{margin-bottom:4px}#s10 .slotrow .nr{width:34px;height:34px}#s10 .pool{margin-top:6px}</style>")
    return h


if __name__ == "__main__":
    d = deck()
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(html(d))
    print(len(d.slides), "Folien, max", d.mx)
