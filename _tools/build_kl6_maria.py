"""GAMS Kl. 6 · Do 17.12.2026 · Doppelstunde: Rückblick Adventsgottesdienst → Maria sagt Ja (Lk 1) → Weihnachten bei Lukas (Lk 2).
Aufruf: python3 _tools/build_kl6_maria.py [outdir_für_pdfs]
Bibelzitate: Einheitsübersetzung 2016, geprüft auf bibleserver.com (09.12.2026)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import kit as K
from kit import A, RED, GOLD, BLUE, GREEN, VIOLET, WOOD
from build_advent34 import fig, star
from kl6_ikone_b64 import IKONE, KRIPPE  # Bilder aus wegs/kl34-weihnachtsfiguren

SLUG = "kl6-maria"; OUT = os.path.join(ROOT, "gams", SLUG)
ico = A.ico

# --- Zitate EÜ 2016 (wörtlich)
LK1_28 = "„Sei gegrüßt, du Begnadete, der Herr ist mit dir.“"
LK1_30 = "„Fürchte dich nicht, Maria; denn du hast bei Gott Gnade gefunden.“"
LK1_37 = "„Denn für Gott ist nichts unmöglich.“"
LK1_38 = "„Siehe, ich bin die Magd des Herrn; mir geschehe, wie du es gesagt hast.“"
LK1_42 = "„Gesegnet bist du unter den Frauen und gesegnet ist die Frucht deines Leibes.“"
LK1_46 = "„Meine Seele preist die Größe des Herrn“"
LK1_52 = "„er stürzt die Mächtigen vom Thron und erhöht die Niedrigen.“"
LK1_53 = "„Die Hungernden beschenkt er mit seinen Gaben und lässt die Reichen leer ausgehen.“"
LK2_7 = "„Sie wickelte ihn in Windeln und legte ihn in eine Krippe, weil in der Herberge kein Platz für sie war.“"
LK2_11 = "„Heute ist euch in der Stadt Davids der Retter geboren; er ist der Christus, der Herr.“"
LK2_19 = "„Maria aber bewahrte alle diese Worte und erwog sie in ihrem Herzen.“"

LUKAS = ["Der Engel Gabriel kommt zu Maria nach Nazaret.", "Maria besucht Elisabet und singt ein Lied.",
         "Maria und Josef gehen nach Betlehem.", "Jesus wird geboren und in eine Krippe gelegt.",
         "Ein Engel bringt den Hirten die frohe Botschaft.", "Die Hirten finden das Kind."]
WF = [("Der Engel bei Maria heißt Gabriel.", "w"), ("Maria sagt Nein zum Engel.", "f"), ("Jesus wird in Betlehem geboren.", "w"),
      ("Ochs und Esel stehen bei Lukas in der Bibel.", "f"), ("Die Hirten kommen als Erste zum Kind.", "w"),
      ("Die Sterndeuter kommen bei Lukas vor.", "f"), ("An Weihnachten ist die liturgische Farbe Weiß.", "w"),
      ("Im Advent ist die liturgische Farbe Grün.", "f"), ("„Eucharistie“ heißt Danksagung.", "w"), ("In der Messe wird am Altar aus der Bibel gelesen.", "f")]
IKONE_ITEMS = [("Maria liegt", "I"), ("goldener Hintergrund", "I"), ("Höhle", "I"), ("Krippe aus Stein", "I"), ("Engel", "I"), ("Stern", "B"),
               ("Josef", "B"), ("Ochs und Esel", "B"), ("Hirten mit Schafen", "K"), ("Stall aus Holz", "K"), ("Maria kniet", "K"), ("Palmen", "K")]
CLOZE = ("Gott schickt den Engel {Gabriel} in das Dorf {Nazaret}. Der Engel sagt: „{Fürchte} dich nicht, Maria!“ "
         "Du wirst einen Sohn bekommen. Du sollst ihm den Namen {Jesus} geben. Maria fragt: „Wie soll das geschehen?“ "
         "Der Engel sagt: „Für Gott ist nichts {unmöglich}.“ Maria antwortet: „Siehe, ich bin die {Magd} des Herrn.“")
CL_WORDS = ["Gabriel", "Nazaret", "Fürchte", "Jesus", "unmöglich", "Magd"]


def sv(inner, uid):
    return A.sv(inner, "0 0 400 300", uid)


def besuch_scene(uid="bs"):
    o = f'<path d="M30 262 Q200 250 370 262" fill="none" stroke-width="3"/>'
    o += fig(150, 262, "#f2ead9", BLUE, 1.25)
    o += fig(258, 262, "#efe3cf", WOOD, 1.25)
    o += f'<path d="M200 96 c-8 -14 -28 -8 -22 8 c4 10 22 20 22 20 c0 0 18 -10 22 -20 c6 -16 -14 -22 -22 -8z" fill="{RED}"/>'
    o += star(330, 60, 16) + star(70, 70, 11)
    return sv(o, uid)


def hirten_scene(uid="hs"):
    o = f'<path d="M0 250 Q200 236 400 250 V300 H0 Z" fill="{GREEN}" opacity=".35"/>'
    o += fig(110, 262, "#d9c3a0", WOOD, 1.1)
    o += f'<path d="M150 262 V140 q0 -22 18 -16" fill="none" stroke="{WOOD}" stroke-width="6"/>'
    o += K.place(ico("schaf", uid + "s1"), 160, 190, 90, 80) + K.place(ico("schaf", uid + "s2"), 230, 200, 80, 70)
    o += K.place(ico("engel", uid + "en"), 250, 20, 140, 150)
    o += f'<path d="M240 120 q-30 30 -70 40" fill="none" stroke="{GOLD}" stroke-width="3" stroke-dasharray="6 7"/>'
    return sv(o, uid)


def deck():
    d = K.LDeck(SLUG, "Maria sagt Ja", "Maria sagt Ja · Religion Kl. 6", solve_resets=False,
                total_text="Weniger als 4 richtig? Schau dir Folie 3, 6 und 8 noch einmal an.")
    d.add("Maria sagt Ja", d.titel("Religion · Klasse 6 · 17. Dezember", "Maria<br>sagt Ja", "Von Nazaret bis Betlehem – Weihnachten bei Lukas", A.scene("maria")))

    d.add("Rückblick: Unser Adventsgottesdienst", A.two(d.picks(
        "Was ist dir heute im Gottesdienst aufgefallen? Tippe an (freiwillig, mehrere möglich).",
        ["Adventskranz", "Farbe Violett", "Lieder", "Lesung am Ambo", "Kerzen und Licht", "Gebet", "Segen", "nichts Besonderes"], None, True),
        d.mc("rueck", [("Welche Farbe trägt der Priester im Advent?", ["Violett", "Grün", "Rot"], 0),
                       ("Nach dem Evangelium antworten alle:", ["„Lob sei dir, Christus.“", "„Amen.“", "„Guten Tag.“"], 0)], 1,
             "Super! Violett heißt: <b>Wir warten und bereiten uns vor.</b> Und die Antworten aus der Messe kennst du schon.")))

    d.add("Der Engel kommt zu Maria", d.story([
        "Gott schickt den Engel <b>Gabriel</b> in das kleine Dorf <b>Nazaret</b>. Dort wohnt Maria, eine junge Frau. Sie ist mit <b>Josef</b> verlobt.",
        f"Der Engel grüßt sie: <b>{LK1_28}</b> Maria erschrickt. Der Engel sagt: <b>{LK1_30}</b>",
        "Du wirst einen Sohn bekommen. Du sollst ihn <b>Jesus</b> nennen. Maria fragt: <b>Wie soll das geschehen?</b> "
        f"Der Engel antwortet: <b>{LK1_37}</b>",
        f'<span class="bq" style="display:block;font-size:21px">{LK1_38}<cite>Lukas 1,38</cite></span>'],
        A.scene("verkuendigung"), "nach Lukas 1,26–38"))

    d.add("Aufgabe 1 · Lückentext: Der Engel und Maria",
          '<p class="lead">Ziehe die Wörter in die Lücken.</p>' + d.cloze("lt", CLOZE), ab=1)

    d.add("Wer war Maria?", d.flips([
        (ico("betlehem", "f1"), "Herkunft", "Wo lebt sie?", "Maria lebt in <b>Nazaret</b>, einem kleinen Dorf in <b>Galiläa</b>. Sie ist keine reiche oder berühmte Frau."),
        (ico("herz", "f2"), "Familie", "Mit wem?", "Sie ist sehr <b>jung</b> und mit <b>Josef</b> verlobt. Josef ist Handwerker."),
        (ico("buch", "f3"), "Glaube", "Was glaubt sie?", "Maria ist <b>Jüdin</b>. Sie kennt die Heilige Schrift, betet die Psalmen und hält den Sabbat."),
        (ico("lilie", "f4"), "Antwort", "Was macht sie?", "Sie hat <b>Angst</b> und stellt <b>Fragen</b>. Trotzdem <b>vertraut</b> sie Gott und sagt <b>Ja</b>.")],
        "Tippe auf jede Karte. Fülle damit den Steckbrief auf dem Arbeitsblatt aus.").replace("flipgrid three", "flipgrid four"), ab=1)

    d.add("Maria besucht Elisabet", d.story([
        "Maria macht sich auf den Weg. Sie besucht ihre Verwandte <b>Elisabet</b>. Auch Elisabet erwartet ein Kind: Johannes den Täufer.",
        f"Elisabet freut sich und ruft: <b>{LK1_42}</b>",
        f"Da singt Maria ein Lied. Es beginnt so: <b>{LK1_46}</b>. Das Lied heißt nach seinem ersten Wort auf Latein: <b>Magnificat</b>.",
        "In dem Lied sagt Maria: Gott steht auf der Seite der <b>Kleinen</b>."],
        besuch_scene(), "nach Lukas 1,39–56"))

    d.add("Aufgabe 2 · Marias Lied: Was tut Gott?", '<p class="lead">In ihrem Lied singt Maria, wie Gott die Welt verändert. Ziehe jede Karte in das richtige Feld.</p>' +
          d.zones("magn", [("h", "Gott hebt hoch", "wer klein ist", GREEN), ("r", "Gott holt herunter", "wer sich groß macht", RED)],
                  [("die Niedrigen", "h"), ("die Hungernden", "h"), ("die Mächtigen auf dem Thron", "r"), ("die Reichen, die nur an sich denken", "r")], "two",
                  f"<b>Richtig!</b> Lukas 1,52: {LK1_52} Gott sieht besonders die Menschen, die übersehen werden."), ab=2)

    d.add("Jesus wird geboren", d.story([
        "Kaiser Augustus will alle Menschen zählen lassen. Darum gehen Maria und Josef nach <b>Betlehem</b>.",
        f"Dort bringt Maria ihren Sohn zur Welt. {LK2_7} <cite style='font-size:16px;color:#7a6f62'>(Lk 2,7)</cite>",
        f"In der Nacht kommt ein Engel zu den <b>Hirten</b> auf dem Feld: <b>{LK2_11}</b> Die Hirten laufen los und finden das Kind.",
        f'<span class="bq" style="display:block;font-size:21px">{LK2_19}<cite>Lukas 2,19</cite></span>'],
        A.scene("heiligabend"), "nach Lukas 2,1–20"))

    d.add("Aufgabe 3 · Die Geschichte bei Lukas", d.seq("lk", LUKAS, hirten_scene(),
          "<b>Super!</b> Lukas erzählt Weihnachten mit <b>Maria</b> im Mittelpunkt."))

    d.add("Das Krippenbild deuten", d.flips([
        (ico("krippe", "k1"), "Das Kind", "in der Krippe", "Gott kommt nicht im Palast, sondern <b>arm und klein</b>. So ist er allen Menschen nah. Das heißt: <b>Gott wird Mensch.</b>"),
        (ico("schaf", "k2"), "Die Hirten", "die ersten Besucher", "Hirten waren <b>arm</b> und viele sahen auf sie herab. Gerade sie hören die frohe Botschaft <b>zuerst</b>."),
        (ico("engel", "k3"), "Die Engel", "Gottes Boten", "Sie bringen die Botschaft: <b>Fürchtet euch nicht!</b> Heute ist der Retter geboren."),
        (ico("betlehem", "k4"), "Ochs und Esel", "im Stall?", "Sie stehen <b>nicht</b> in der Weihnachtsgeschichte. Sie kommen aus einem Prophetenwort (Jesaja 1,3) und gehören seit langer Zeit zur Krippe.")],
        "Tippe auf jede Karte. Was erzählt das Krippenbild?").replace("flipgrid three", "flipgrid four"))

    imgs = ('<div style="display:flex;flex-direction:column;gap:8px;align-items:center">'
            f'<figure style="margin:0;text-align:center"><img src="data:image/jpeg;base64,{IKONE}" alt="Ikone der Geburt Christi" style="height:330px;border:3px solid #2d2a26;border-radius:6px;display:block"><figcaption class="hint" style="font-size:15px">Ikone der Geburt Christi</figcaption></figure>'
            f'<figure style="margin:0;text-align:center"><img src="data:image/jpeg;base64,{KRIPPE}" alt="Krippe" style="width:300px;border:3px solid #2d2a26;border-radius:8px;display:block"><figcaption class="hint" style="font-size:15px">unsere Krippe</figcaption></figure>'
            '<p class="lead" style="font-size:19px;margin:4px 0 0;text-align:center">Schau genau hin! Wo siehst du das?<br>Ziehe jede Karte in das richtige Feld.</p></div>')
    d.add("Ikone oder unsere Krippe – oder beide?", A.two(imgs,
          d.zones("ik", [("I", "Ikone", "orthodox", GOLD), ("B", "beide", "", GREEN), ("K", "Krippe", "bei uns", BLUE)], IKONE_ITEMS, "three",
                  "<b>Gut beobachtet!</b> Ikone: <b>Höhle</b> = dunkle Welt, in die Gottes Licht kommt. <b>Krippe aus Stein</b> = wie ein Grab (Ostern). <b>Gold</b> = Gottes Himmel."), "1.25"))

    d.add("Gut zu wissen: Maria in den Kirchen", d.flips([
        (K.obj("kerze", "mk") if False else ico("kerze", "mk"), "katholisch", "Mutter Gottes", "Katholiken beten das <b>Ave Maria</b>. Es beginnt mit dem Gruß des Engels. Viele Kirchen haben einen <b>Marienaltar</b>."),
        (ico("lilie", "mo"), "orthodox", "Gottesgebärerin", "In jeder orthodoxen Kirche gibt es <b>Ikonen</b> von Maria. Sie heißt dort <b>„Gottesgebärerin“</b>."),
        (ico("buch", "me"), "evangelisch", "Vorbild im Glauben", "Evangelische Christen beten <b>nicht zu Maria</b>. Aber sie ist ihnen ein <b>Vorbild</b>: Sie hört auf Gott und vertraut ihm.")],
        "Tippe auf jede Karte. Alle Christen ehren Maria als <b>Mutter von Jesus</b>."))

    d.add("Wahr-falsch-Spiel", '<p class="lead">Weihnachten, Maria und die Messe: Ist der Satz wahr oder falsch? Ziehe jede Karte in das richtige Feld.</p>' +
          d.zones("wf", [("w", "wahr", "", GREEN), ("f", "falsch", "", RED)], WF, "two",
                  "<b>Stark!</b> Du kennst dich mit Weihnachten und mit der Messe aus."), ab=3)

    d.add("Das Wichtigste", d.heft("Maria sagt <u>Ja</u>", ["Engel <b>Gabriel</b> kommt nach <b>Nazaret</b>", "Maria <b>erschrickt</b> und <b>fragt</b>", "Sie <b>vertraut</b> Gott und sagt Ja", "Ihr Lied: <b>Magnificat</b>"],
          ico("krippe", "hk"), "Weihnachten bei <u>Lukas</u>", ["Geburt in <b>Betlehem</b>", "Das Kind liegt in einer <b>Krippe</b>", "Engel bei den <b>Hirten</b>", "Maria bewahrt alles im <b>Herzen</b>"],
          "Weihnachten heißt: <b>Gott wird Mensch.</b> Maria hat Ja gesagt – so kam Jesus zu uns."))

    d.add("Exit-Quiz: Was weißt du jetzt?", d.exit([
        ("Wie heißt der Engel, der zu Maria kommt?", ["Michael", "Gabriel", "Raphael"], 1),
        ("Wo wohnt Maria?", ["in Nazaret", "in Rom", "in Jerusalem"], 0),
        ("Wie heißt Marias Lied?", ["Halleluja", "Magnificat", "Gloria"], 1),
        ("Wer kommt bei Lukas als Erstes zum Kind?", ["die Sterndeuter", "König Herodes", "die Hirten"], 2),
        ("Was macht Maria mit allem, was sie erlebt?", ["Sie vergisst es.", "Sie bewahrt es in ihrem Herzen.", "Sie schreibt ein Buch."], 1),
        ("Was ist die Botschaft von Weihnachten?", ["Gott wird Mensch.", "Es gibt Geschenke.", "Es ist Winter."], 0)]))

    d.add("Frohe Weihnachten!", d.undu("Bald sind Ferien. Was wünschst du dir für Weihnachten – nicht als Geschenk, sondern für dich und andere? (freiwillig)",
          ["Zeit mit der Familie", "Frieden", "Ruhe", "dass alle gesund sind", "Freundschaft", "eigene Idee"],
          "Ich wünsche mir …", ico("stern", "ws")))
    return d


def sheets(outdir):
    S = K
    wf_rows = "".join(f'<tr><td>{t}</td><td style="text-align:center">☐</td><td style="text-align:center">☐</td></tr>' for t, _ in WF)
    cl = CLOZE
    for w in CL_WORDS:
        cl = cl.replace("{" + w + "}", '<span class="gap" style="min-width:30mm">&nbsp;</span>')

    ab1 = S.page("Arbeitsblatt 1 · Maria sagt Ja", "Der Engel und Maria",
        S.task(1, "Ergänze den Text mit den Wörtern aus dem Wortspeicher.",
               S.ws(sorted(CL_WORDS)) + f'<p style="line-height:2.3;margin:0">{cl}</p>') +
        S.task(2, "Steckbrief: Wer war Maria? Die Flip-Karten am iPad helfen dir.",
               '<table class="t"><tr><th style="width:32%">Sie lebt in …</th><td class="dots" style="height:11mm"></td></tr>'
               '<tr><th>Sie ist verlobt mit …</th><td class="dots" style="height:11mm"></td></tr>'
               '<tr><th>Ihre Religion:</th><td class="dots" style="height:11mm"></td></tr>'
               '<tr><th>Was fühlt sie zuerst?</th><td class="dots" style="height:11mm"></td></tr>'
               '<tr><th>Was antwortet sie?</th><td class="dots" style="height:11mm"></td></tr></table>') +
        S.task(3, "Maria hatte Angst und trotzdem Mut. Wann braucht ein Mensch Mut, um Ja zu sagen? Nenne ein Beispiel.",
               '<p class="small" style="margin:0 0 2mm">Satzanfang: <i>Man braucht Mut, wenn …</i></p>' + S.dots(16), opt="(freiwillig)"),
        A.scene("verkuendigung").replace("<svg", '<svg style="width:30mm;height:22mm"', 1), foot="Klasse 6 · Maria sagt Ja")

    shuffled = [LUKAS[i] for i in (2, 0, 5, 3, 1, 4)]
    cards = "".join(f'<div class="card"><span class="sq"></span>{t}</div>' for t in shuffled)
    ab2 = S.page("Arbeitsblatt 2 · Maria sagt Ja", "Marias Lied und die Geburt Jesu",
        S.task(1, "Marias Lied (Magnificat): Was tut Gott? Schreibe die Wörter in die richtige Spalte.",
               S.ws(["die Niedrigen", "die Mächtigen", "die Hungernden", "die Reichen"]) +
               '<table class="t"><tr><th style="width:50%">Gott hebt hoch …</th><th>Gott holt herunter …</th></tr>'
               '<tr><td style="height:20mm" class="dots"></td><td class="dots"></td></tr></table>') +
        S.task(2, "Die Geschichte bei Lukas: Nummeriere die Karten von 1 bis 6.",
               f'<div class="cards" style="grid-template-columns:1fr 1fr">{cards}</div>') +
        S.task(3, "Ergänze den Bibelvers (Lukas 2,19).",
               '<p style="line-height:2.3;margin:0">„Maria aber bewahrte alle diese <span class="gap" style="min-width:32mm">&nbsp;</span> '
               'und erwog sie in ihrem <span class="gap" style="min-width:32mm">&nbsp;</span>.“</p>'),
        ico("krippe", "ab2k"), foot="Klasse 6 · Maria sagt Ja")

    ab3 = S.page("Arbeitsblatt 3 · Maria sagt Ja", "Wahr oder falsch?",
        S.task(1, "Kreuze an: wahr oder falsch?",
               f'<table class="t"><tr><th>Satz</th><th style="width:16mm">wahr</th><th style="width:16mm">falsch</th></tr>{wf_rows}</table>') +
        S.task(2, "Wähle zwei falsche Sätze. Schreibe sie richtig auf.", S.dots(24)) +
        S.task(3, "Gestalte eine Weihnachtskarte für einen Menschen, der dir wichtig ist.",
               '<div style="display:flex;gap:6mm"><div style="flex:1;height:46mm;border:2px dashed #b8a98f;border-radius:4mm"></div>'
               '<div style="flex:1;height:46mm;border:2px dashed #b8a98f;border-radius:4mm;padding:3mm" class="small">Frohe Weihnachten, …</div></div>', opt="(für Schnelle)"),
        ico("stern", "ab3s"), foot="Klasse 6 · Maria sagt Ja")

    los = S.page("Lösungsblatt · nur für die Lehrkraft", "Maria sagt Ja – Lösungen",
        "<h2>AB 1</h2><p><b>Aufgabe 1:</b> " + ", ".join(CL_WORDS) + " (in dieser Reihenfolge)</p>"
        "<p><b>Aufgabe 2:</b> Nazaret (in Galiläa) · Josef · Jüdin / jüdischer Glaube · Sie erschrickt, hat Angst, stellt Fragen · "
        "„Siehe, ich bin die Magd des Herrn; mir geschehe, wie du es gesagt hast.“ (sinngemäß: Ja)</p>"
        "<p><b>Aufgabe 3:</b> freiwillig, wird nicht bewertet (z. B. sich entschuldigen, etwas Neues anfangen, jemandem helfen).</p>"
        "<h2>AB 2</h2><p><b>Aufgabe 1:</b> hebt hoch: die Niedrigen, die Hungernden · holt herunter: die Mächtigen, die Reichen (Lk 1,52–53)</p>"
        "<p><b>Aufgabe 2:</b> " + " → ".join(f"{i+1}. {t}" for i, t in enumerate(LUKAS)) + "</p>"
        "<p>Auf dem Blatt (zeilenweise von links nach rechts): " + ", ".join(str(LUKAS.index(t) + 1) for t in shuffled) + "</p>"
        "<p><b>Aufgabe 3:</b> Worte · Herzen</p>"
        "<h2>AB 3 / Wahr-falsch-Spiel</h2><p>" + " · ".join(f"{i+1}. <b>{'w' if a == 'w' else 'f'}</b>" for i, (t, a) in enumerate(WF)) + "</p>"
        "<p class='small'>Korrekturen: Maria sagt Ja. Ochs und Esel stammen aus Jes 1,3, nicht aus Lk 2. Sterndeuter: nur bei Matthäus. Advent: Violett. Lesung: am Ambo.</p>"
        "",
        ico("lilie", "l1"), name=False, foot="Klasse 6 · Lösungen")

    los2 = S.page("Lösungsblatt · nur für die Lehrkraft", "Maria sagt Ja – Lösungen (Folien)",
        "<h2>Folie 11 · Ikone oder Krippe</h2><p>Ikone: Maria liegt, goldener Hintergrund, Höhle, Krippe aus Stein, Engel · beide: Stern, Josef, Ochs und Esel · Krippe: Hirten mit Schafen, Stall aus Holz, Maria kniet, Palmen. "
        "Deutung: Höhle = dunkle Welt, in die Gottes Licht kommt; Krippe aus Stein und Windeln erinnern an Grab und Grabtücher (Ostern); Gold = Gottes Himmel; Maria liegt = Jesus wird wirklich als Mensch geboren; Josef sitzt nachdenklich am Rand.</p>"
        '<h2>Hefteintrag (Folie 14)</h2><div class="merke"><b>Maria sagt Ja:</b> Engel Gabriel in Nazaret – Maria erschrickt und fragt – sie vertraut Gott – ihr Lied: Magnificat. '
        '<b>Weihnachten bei Lukas:</b> Geburt in Betlehem – Krippe – Engel bei den Hirten – Maria bewahrt alles im Herzen. '
        '<br>Weihnachten heißt: Gott wird Mensch.</div>'
        '<p class="small" style="margin-top:3mm">Bibelzitate nach der Einheitsübersetzung 2016 (geprüft auf bibleserver.com): Lk 1,28.30.37.38.42.46.52.53; Lk 2,7.11.19.</p>',
        ico("lilie", "l2"), name=False, foot="Klasse 6 · Lösungen")
    rows = [("5'", "Ankommen, Anfangsritual", "Kreuzzeichen und Vaterunser (freiwillig).", "Plenum", "–"),
            ("10'", "Rückblick Adventsgottesdienst", "Folie 2: Was ist dir aufgefallen? (freiwillig, ohne Bewertung). Zwei Fragen: Violett, „Lob sei dir, Christus“ (Brücke zur Messe vom 10.12.).", "EA am iPad, Plenum", "F. 1–2"),
            ("25'", "Baustein 1: Maria sagt Ja (Lk 1,26–38)", "Folie 3 lesen (EA oder Lehrkraft liest vor). Folie 4 Lückentext. Folie 5 Flip-Karten „Wer war Maria?“. AB 1, Aufg. 1–2; Aufg. 3 freiwillig.", "EA / PA", "F. 3–5, AB 1"),
            ("5'", "Mikropause", "Aufstehen, Fenster auf, Wasser trinken.", "–", "–"),
            ("25'", "Baustein 2: Magnificat und Geburt (Lk 1,39–56; 2,1–20)", "Folie 6: Besuch bei Elisabet, Magnificat. Folie 7 Zuordnung. Folie 8 lesen, Folie 9 Reihenfolge. AB 2. Folie 10 Krippenbild deuten (gemeinsam, evtl. mit echter Krippe).", "EA / PA, Plenum", "F. 6–10, AB 2"),
            ("15'", "Sicherung", "Folie 12 Konfessionen (kurz). Folie 13 Wahr-falsch-Spiel (Weihnachten und Messe), Papierversion AB 3. Folie 14 Hefteintrag. Folie 15 Exit-Quiz.", "EA / Plenum", "F. 12–15, AB 3"),
            ("5'", "Klassenabschluss, Schlussritual", "Folie 16: Weihnachtswunsch (freiwillig, mündlich). Benedicamus Domino – Deo gratias. Frohe Weihnachten!", "Plenum", "F. 16")]
    tbl = '<table class="t vp"><tr><th>Zeit</th><th>Phase</th><th>Inhalt / Impuls</th><th>Sozialform</th><th>Material</th></tr>' + "".join(
        f"<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d_}</td><td>{e}</td></tr>" for a, b, c, d_, e in rows) + "</table>"
    vp = S.page("Verlaufsplan · Do 17.12.2026 · 7./8. Stunde (Doppelstunde)", "Maria sagt Ja – Weihnachten bei Lukas",
        '<p class="small"><b>Einordnung:</b> Sequenz 2 (LB 4). Adventsgottesdienst um 10:00 Uhr in Herz Jesu, Doppelstunde bleibt. '
        '„Maria sagt Ja“ (Plan 03.12.) wurde wegen Advent verschoben und ist hier mit Weihnachten nach Lukas verbunden (Entscheidung 09.12.). '
        'Der Vergleich Matthäus/Lukas ist auf das Wahr-falsch-Spiel und das Krippenbild verkürzt.</p>'
        '<p class="small"><b>Ziel / KE:</b> Die Schülerinnen und Schüler erzählen die Verkündigung und die Geburt Jesu nach Lukas nach, beschreiben Marias Antwort als Vertrauen '
        'und deuten Weihnachten als Fest „Gott wird Mensch“ (LB 4 / KE 3).</p>' + tbl +
        '<h3>Theologische Hinweise</h3><ul class="small" style="margin:0 0 2mm;padding-left:5mm">'
        '<li>Maria fragt nach (Lk 1,34) und stimmt dann frei zu (Lk 1,38): Glaube als Vertrauen, nicht als blinder Gehorsam. „Magd“ ggf. erklären: Dienerin, die Gott ganz vertraut.</li>'
        '<li>Magnificat (Lk 1,46–55) steht in der Tradition des Hanna-Liedes (1 Sam 2,1–10): Gott wendet sich den Niedrigen zu. Vorbild für Lk 2: Hirten als erste Zeugen.</li>'
        '<li>Ochs und Esel: Jes 1,3, seit der Alten Kirche in Krippendarstellungen. Konfessionen: kath. Marienverehrung (Ave Maria nach Lk 1,28.42); orth. „Theotokos“ (Konzil von Ephesus 431); ev. Maria als Glaubensvorbild, keine Anrufung.</li>'
        '<li>Jungfrauengeburt nicht vertiefen; bei Nachfragen kurz: Lukas will sagen, Jesus kommt ganz von Gott.</li></ul>'
        '<h3>Didaktische Hinweise</h3><ul class="small" style="margin:0;padding-left:5mm">'
        '<li>Viele kennen Tag 14–17 aus dem Adventstagebuch (Maria, Elisabet, Magnificat): Vorwissen kurz abrufen, nicht wiederholen.</li>'
        '<li>Bei Zeitnot: Folie 12 weglassen, AB 3 als freiwillige Ferienaufgabe. Persönliche Äußerungen bleiben freiwillig und unbewertet. Abschluss vor den Ferien ruhig, ggf. mit Kerze.</li>'
        '</ul>',
        ico("krippe", "vp1"), name=False, foot="Klasse 6 · Verlaufsplan")

    os.makedirs(outdir, exist_ok=True)
    out = {}
    for fn, pages in [("AB1_Maria_sagt_Ja", [ab1]), ("AB2_Magnificat_Geburt", [ab2]), ("AB3_Wahr_oder_falsch", [ab3]),
                      ("Loesung_Maria_Kl6", [los, los2]), ("Verlaufsplan_Maria_Kl6_17-12", [vp])]:
        p = os.path.join(outdir, fn + ".pdf"); K.pdf(K.doc(pages, fn), p); out[fn] = p
    return out


if __name__ == "__main__":
    d = deck(); os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(d.html())
    print(len(d.slides), "Folien, max", d.mx)
    if len(sys.argv) > 1:
        print(sheets(sys.argv[1]))
