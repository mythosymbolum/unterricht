"""GAMS Kl. 8 · Do 10.12.2026 (Gruppe 1 + 2): Messe I – Eröffnung und Wortgottesdienst; Bibel, Lesung, Evangelium, Predigt.
Aufruf: python3 _tools/build_kl8_wortgottesdienst.py [outdir_für_pdfs]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import kit as K
from kit import A, I, INK, RED, GOLD, BLUE, GREEN, VIOLET, WOOD, STONE
SLUG = "kl8-wortgottesdienst"; OUT = os.path.join(ROOT, "gams", SLUG)
MT18 = "„Denn wo zwei oder drei in meinem Namen versammelt sind, da bin ich mitten unter ihnen.“"
PS119 = "„Dein Wort ist meinem Fuß eine Leuchte, ein Licht für meine Pfade.“"
LK24 = ["„Und es geschah, als er mit ihnen bei Tisch war, nahm er das Brot, sprach den Lobpreis, brach es und gab es ihnen.",
        "Da wurden ihre Augen aufgetan und sie erkannten ihn; und er entschwand ihren Blicken.",
        "Und sie sagten zueinander: Brannte nicht unser Herz in uns, als er unterwegs mit uns redete und uns den Sinn der Schriften eröffnete?“"]
EROEFF = ["Einzug mit Gesang", "Kreuzzeichen und Begrüßung", "Kyrie: „Herr, erbarme dich“", "Gloria (nicht im Advent)", "Tagesgebet"]
WORT = ["Erste Lesung (meist AT)", "Antwortpsalm", "Zweite Lesung (Apostelbrief)", "Halleluja-Ruf", "Evangelium",
        "Predigt", "Glaubensbekenntnis", "Fürbitten"]
WER = [("lektor", "Lektor/in", "liest vor", BLUE), ("kantor", "Kantor/in", "singt vor", VIOLET), ("pd", "Priester / Diakon", "verkündet, predigt", RED), ("gem", "Gemeinde", "antwortet, betet", GREEN)]
WERC = [("liest die erste Lesung", "lektor"), ("liest die zweite Lesung", "lektor"), ("singt den Antwortpsalm vor", "kantor"), ("stimmt das Halleluja an", "kantor"),
        ("verkündet das Evangelium", "pd"), ("hält die Predigt", "pd"), ("antwortet: „Dank sei Gott“", "gem"), ("spricht das Glaubensbekenntnis", "gem")]
HALT = [("Erste Lesung", "s"), ("Antwortpsalm", "s"), ("Predigt", "s"), ("Halleluja-Ruf", "st"), ("Evangelium", "st"), ("Glaubensbekenntnis", "st"), ("Fürbitten", "st")]
PLAN = [("l1", "1. Lesung", "Jesaja 61,1–2", "Buch des Propheten Jesaja"), ("ps", "Antwortpsalm", "Psalm 23", "Lied aus dem Buch der Psalmen"),
        ("l2", "2. Lesung", "1 Thessalonicher 5,16–18", "Brief des Apostels Paulus"), ("ev", "Evangelium", "Johannes 1,6–8", "eines der vier Evangelien")]


def evangeliar(uid):
    o = (f'<rect x="46" y="30" width="108" height="144" rx="8" fill="{GOLD}"/><rect x="58" y="42" width="84" height="120" rx="4" fill="{RED}"/>'
         f'<path d="M100 58 V146 M70 92 H130" stroke="{GOLD}" stroke-width="12"/><circle cx="100" cy="92" r="11" fill="#fff8e1"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#fff8e1"/>' for x, y in [(58, 42), (142, 42), (58, 162), (142, 162)]))
    return A.sv(o, "0 0 200 200", uid)


def deck():
    d = K.LDeck(SLUG, "Gott spricht – Der Wortgottesdienst", "Gott spricht – Der Wortgottesdienst · Religion Kl. 8",
                total_text="Unter 4 richtig? Schau dir die Folien 5 bis 9 noch einmal an.")
    d.add("Gott spricht – Der Wortgottesdienst", d.titel("Religion · Klasse 8", "Gott spricht", "Eröffnung und Wortgottesdienst in der Messe", K.altarraum("t1", True)))
    d.add("Einstieg: Was gehört dazu?", A.two(d.picks(
        "Was gehört für dich zu einem Gottesdienst? Tippe an, was dir einfällt.",
        ["Musik", "Beten", "Bibel", "Predigt", "Kerzen", "Brot", "Stille", "Gemeinschaft", "Langeweile"], ("Und in der Messe?", "Fast alles davon kommt vor. Heute schauen wir genau hin: <b>Was passiert vom Einzug bis zu den Fürbitten – und warum?</b>"), True),
        d.mc("haupt", [("Die Messe hat zwei Hauptteile. Welche?", ["Wortgottesdienst und Eucharistiefeier", "Lesung und Predigt", "Anfang und Ende"], 0)], 1,
             "Richtig! Dazu kommen ein Rahmen: <b>Eröffnung</b> am Anfang und <b>Sendung</b> am Ende.")))
    d.add("Die Messe im Überblick", d.flips([
        (K.teil_icon("eroeffnung", "f1"), "Eröffnung", "Wir werden Gemeinde", "Einzug, <b>Kreuzzeichen</b>, Begrüßung, <b>Kyrie</b>, Gloria, Tagesgebet. Aus vielen Einzelnen wird eine feiernde Gemeinschaft."),
        (K.teil_icon("wort", "f2"), "Wortgottesdienst", "Gott spricht – wir antworten", "<b>Lesungen</b>, Psalm, <b>Evangelium</b>, <b>Predigt</b>, Glaubensbekenntnis, <b>Fürbitten</b>. Ort: der <b>Ambo</b>."),
        (K.teil_icon("mahl", "f3"), "Eucharistiefeier", "Wir feiern das Mahl", "Gabenbereitung, Hochgebet mit <b>Wandlung</b>, Vaterunser, Friedensgruß, <b>Kommunion</b>. Ort: der <b>Altar</b>."),
        (K.teil_icon("sendung", "f4"), "Sendung", "Wir gehen in die Welt", "Segen und Entlassung: „Gehet hin in Frieden.“ Was wir gefeiert haben, soll im Alltag weitergehen.")],
        "Tippe auf jede Karte. Heute geht es um die ersten zwei Teile.").replace("flipgrid three", "flipgrid four"))
    d.add("Aufgabe 1 · Die Eröffnung", '<p class="lead" style="margin-bottom:8px">Bringe die Eröffnung in die richtige Reihenfolge.</p>' + d.seq("eroeff", EROEFF, K.obj("kreuz", "k4"),
        "<b>Gut zu wissen:</b> Im Advent fällt das <b>Gloria</b> weg. Es ist das Lied der Engel an Weihnachten (Lk 2,14) – es wird bis Weihnachten „aufgespart“."))
    d.add("Aufgabe 2 · Der Ablauf des Wortgottesdienstes", '<p class="lead" style="margin-bottom:6px">Bringe die Teile des Wortgottesdienstes in die richtige Reihenfolge.</p>' + d.seq("wort", WORT, "",
        "Sonntags gibt es <b>zwei Lesungen</b>, an Werktagen meist nur eine. Die erste Lesung kommt meist aus dem <b>Alten Testament</b>.").replace('class="l seq"', 'class="l seq" style="gap:6px"'), ab=1)
    d.add("Aufgabe 3 · Wer macht was?", '<p class="lead">Im Wortgottesdienst haben viele eine Aufgabe. Ziehe jede Karte zur richtigen Person.</p>' + d.zones("wer",
        WER, WERC, "four", "<b>Liturgie</b> heißt „Dienst des Volkes“: Alle feiern mit – nicht nur der Priester."), ab=1)
    d.add("Der Tisch des Wortes", d.flips([
        (K.obj("ambo", "a7"), "Ambo", "das Lesepult", "Von hier wird <b>Gottes Wort</b> verkündet: Lesungen, Psalm, Evangelium. Man nennt ihn auch den <b>„Tisch des Wortes“</b> – neben dem Altar, dem Tisch des Mahles."),
        (K.obj("lektionar", "l7"), "Lektionar", "das Lesungsbuch", "Hier stehen die <b>Lesungen</b> für jeden Tag – geordnet nach dem Kirchenjahr. Für die Sonntage gibt es <b>drei Lesejahre</b>: A, B und C."),
        (evangeliar("e7"), "Evangeliar", "das Evangelienbuch", "Nur die <b>Evangelien</b>, oft kostbar geschmückt. Es wird beim Einzug hochgetragen. Zum Evangelium bringt man es mit <b>Kerzen</b> und oft mit <b>Weihrauch</b> zum Ambo.")],
        "Tippe auf jede Karte. Evangelisch: Die Predigt steht im Mittelpunkt, oft von der Kanzel. Orthodox: Das Evangelienbuch wird beim „Kleinen Einzug“ feierlich getragen."))
    d.add("Aufgabe 4 · Sitzen oder stehen?", '<p class="lead">Ziehe jeden Teil zur richtigen Haltung der Gemeinde.</p>' + d.zones("halt",
        [("s", "Sitzen", "zuhören und nachdenken", BLUE), ("st", "Stehen", "Ehrfurcht, Bereitschaft, Gebet", RED)], HALT, "two",
        "<b>Beim Evangelium stehen alle:</b> Christus selbst spricht. Viele zeichnen ein kleines Kreuz auf <b>Stirn, Mund und Brust</b>: Gottes Wort soll in mein Denken, mein Reden und mein Herz."))
    d.add("Aufgabe 5 · Mini-Liturgieplan", '<p class="lead">Ihr plant den Wortgottesdienst für den Schulgottesdienst. Ziehe jede Bibelstelle an die richtige Stelle.</p>' + d.zones("plan",
        [(k, t, "", c) for (k, t, _, _), c in zip(PLAN, [BLUE, VIOLET, GREEN, RED])], [(f"{b} – {s}", k) for k, _, b, s in PLAN], "four",
        "<b>Tipp:</b> Die vier Evangelien heißen <b>Matthäus, Markus, Lukas, Johannes</b>. Der Antwortpsalm kommt aus dem Buch der <b>Psalmen</b>.").replace("gzgrid four", "gzgrid four\" style=\"margin-bottom:4px"), ab=2)
    d.add("Wort und Brot: Die Emmausjünger", A.two(
        '<p>Nach Ostern gehen zwei Jünger traurig nach Emmaus. Ein Fremder geht mit und erklärt ihnen die Heilige Schrift. Am Abend essen sie zusammen.</p>'
        f'<div class="bq" style="font-size:20px">{" ".join(LK24)}<cite>Lukas 24,30–32</cite></div>',
        d.mc("emmaus", [("Woran erkennen die Jünger Jesus?", ["am Brotbrechen", "an seiner Kleidung", "an seiner Stimme"], 0),
                        ("Was lässt ihr Herz „brennen“?", ["Jesus erklärt ihnen die Schrift.", "ein Lagerfeuer", "der Wein"], 0)], 1,
             "Genau so ist die Messe gebaut: Erst <b>Wort</b> (Wortgottesdienst), dann <b>Brot</b> (Eucharistiefeier).")))
    d.add("Transfer · Lea fragt", d.chat([("Lea", "Warum soll ich in die Kirche gehen? Die Bibel kann ich doch auch allein zu Hause lesen.", False)]) + d.write(
        "lea", "Antwort an Lea", "Antworte Lea in 2–3 Sätzen. Nutze etwas aus dieser Stunde.",
        f"<b>Beispiel:</b> Zu Hause die Bibel lesen ist gut. Im Gottesdienst hörst du das Wort aber <b>zusammen mit anderen</b>, die Predigt erklärt es, und alle antworten gemeinsam. Jesus sagt: {MT18} (Mt 18,20)",
        3, 10, ["Zu Hause …", "Im Gottesdienst …", "Jesus sagt …"]))
    d.add("Hefteintrag", d.heft("<u>Eröffnung</u>", ["Einzug, <b>Kreuzzeichen</b>", "<b>Kyrie</b>, Gloria", "Tagesgebet", "Wir werden <b>Gemeinde</b>"],
        K.obj("ambo", "h1"), "<u>Wortgottesdienst</u>", ["<b>Lesungen</b> und Psalm", "<b>Evangelium</b> (stehen)", "<b>Predigt</b>, Credo", "<b>Fürbitten</b>"],
        f"Im Wortgottesdienst spricht Gott zu uns – wir antworten. Der <b>Ambo</b> ist der Tisch des Wortes. {PS119} (Ps 119,105)"))
    d.add("Exit-Quiz", d.exit([
        ("Wo wird das Evangelium verkündet?", ["am Ambo", "am Altar", "am Taufbecken"], 0),
        ("Wie heißt das Buch mit den Lesungen?", ["Gotteslob", "Lektionar", "Katechismus"], 1),
        ("Was fällt im Advent weg?", ["das Kyrie", "das Gloria", "die Predigt"], 1),
        ("Warum stehen alle beim Evangelium?", ["Christus selbst spricht.", "Es ist am längsten.", "Damit niemand einschläft."], 0),
        ("Was kommt direkt nach der Predigt?", ["Glaubensbekenntnis", "Erste Lesung", "Kommunion"], 0),
        ("Welches Buch ist ein Evangelium?", ["Jesaja", "Psalmen", "Markus"], 2)]))
    return d


def sheets(outdir):
    S = K
    e_sh = [EROEFF[i] for i in (2, 0, 4, 1, 3)]; w_sh = [WORT[i] for i in (4, 1, 7, 0, 5, 3, 6, 2)]
    cards = lambda l: "".join(f'<div class="card" style="padding:1mm 2.5mm;font-size:10pt"><span class="sq"></span>{t}</div>' for t in l)
    rows = ["Erste Lesung", "Antwortpsalm", "Evangelium", "Predigt", "Glaubensbekenntnis"]
    ab1 = S.page("Arbeitsblatt 1 · Messe I", "Eröffnung und Wortgottesdienst",
        S.task(1, "Nummeriere die Teile in der richtigen Reihenfolge – zuerst die Eröffnung (1–5), dann den Wortgottesdienst (1–8).",
               '<div class="row"><div><h3>Eröffnung</h3><div class="cards">' + cards(e_sh) + '</div></div>'
               '<div style="flex:1.4"><h3>Wortgottesdienst</h3><div class="cards" style="grid-template-columns:1fr 1fr">' + cards(w_sh) + '</div></div></div>') +
        S.task(2, "Wer trägt vor? Wie verhält sich die Gemeinde? Ergänze die Tabelle.",
               S.ws(["Lektor/in", "Kantor/in", "Priester oder Diakon", "Gemeinde", "sitzen", "stehen"]) +
               '<table class="t"><tr><th style="width:30%">Teil</th><th>Wer trägt vor / wer spricht?</th><th style="width:24%">Haltung der Gemeinde</th></tr>' +
               "".join(f'<tr><td>{r}</td><td style="height:7.5mm"></td><td></td></tr>' for r in rows) + "</table>") +
        S.task(3, "Warum stehen alle beim Evangelium auf? Erkläre in eigenen Worten.",
               '<p class="small" style="margin:0 0 2mm">Satzanfang: <i>Beim Evangelium stehen alle, weil …</i></p>' + S.dots(13)) +
        S.task("+", "Im Advent wird das Gloria nicht gesungen. Lies Lukas 2,14 und finde heraus, warum es bis Weihnachten „aufgespart“ wird.", '<span class="gap" style="min-width:170mm">&nbsp;</span>', opt="(für Profis)"),
        K.obj("lektionar", "hd1"), foot="Klasse 8 · Wortgottesdienst")
    desc = [("A", "Lesepult. Von hier wird Gottes Wort verkündet. Man nennt es auch „Tisch des Wortes“."),
            ("B", "Buch mit den Lesungen für jeden Tag, geordnet nach dem Kirchenjahr."),
            ("C", "Kostbar geschmücktes Buch nur mit den vier Evangelien. Es wird beim Einzug hochgetragen.")]
    pics = [("ambo", K.obj("ambo", "q1")), ("lektionar", K.obj("lektionar", "q2")), ("evangeliar", evangeliar("q3"))]
    pr = "".join(f'<div style="text-align:center"><div class="pic" style="height:26mm">{p}</div><span class="gap" style="min-width:34mm">&nbsp;</span> &nbsp; Buchstabe: <span class="sq" style="display:inline-flex;width:8mm;height:8mm"></span></div>' for _, p in pics)
    ab2 = S.page("Arbeitsblatt 2 · Messe I", "Der Tisch des Wortes",
        S.task(1, "Schreibe den Namen unter jedes Bild und ordne die passende Beschreibung (A, B, C) zu.",
               S.ws(["Ambo", "Lektionar", "Evangeliar"]) + f'<div class="row">{pr}</div>' +
               '<div class="box small" style="margin-top:2mm">' + "<br>".join(f"<b>{k}</b> {t}" for k, t in desc) + "</div>") +
        S.task(2, "Mini-Liturgieplan für unseren Schulgottesdienst: Trage die Bibelstellen an der richtigen Stelle ein.",
               S.ws(["Johannes 1,6–8", "Psalm 23", "Jesaja 61,1–2", "1 Thessalonicher 5,16–18"], "Bibelstellen") +
               '<table class="t"><tr><th style="width:28%">Teil</th><th style="width:36%">Bibelstelle</th><th>Wer liest oder singt?</th></tr>' +
               "".join(f'<tr><td>{t}</td><td style="height:8.5mm"></td><td></td></tr>' for _, t, _, _ in PLAN) + "</table>"
               '<p class="small" style="margin:2mm 0 0">Woran erkennst du das Evangelium? <span class="gap" style="min-width:110mm">&nbsp;</span></p>') +
        S.task(3, "Schreibe eine Fürbitte für den Schulgottesdienst.",
               '<p class="small" style="margin:0 0 2mm">Muster: <i>Für … : Lass sie / ihn … . – Alle: Wir bitten dich, erhöre uns.</i></p>' + S.dots(20)),
        evangeliar("hd2"), foot="Klasse 8 · Wortgottesdienst")
    los = S.page("Lösungen · nur für die Lehrkraft", "Wortgottesdienst – Lösungen",
        "<div style=\"font-size:10pt;line-height:1.3\"><h2>AB 1</h2><p><b>Aufgabe 1</b> – Eröffnung: " + " → ".join(EROEFF) + "<br>auf dem Blatt (von oben): " + ", ".join(str(EROEFF.index(t) + 1) for t in e_sh) +
        "</p><p>Wortgottesdienst: " + " → ".join(WORT) + "<br>auf dem Blatt (zeilenweise): " + ", ".join(str(WORT.index(t) + 1) for t in w_sh) + "</p>"
        '<p><b>Aufgabe 2</b></p><table class="t"><tr><th>Teil</th><th>Wer?</th><th>Haltung</th></tr>'
        "<tr><td>Erste Lesung</td><td>Lektor/in</td><td>sitzen</td></tr><tr><td>Antwortpsalm</td><td>Kantor/in, Gemeinde antwortet mit Kehrvers</td><td>sitzen</td></tr>"
        "<tr><td>Evangelium</td><td>Priester oder Diakon</td><td>stehen</td></tr><tr><td>Predigt</td><td>Priester oder Diakon</td><td>sitzen</td></tr>"
        "<tr><td>Glaubensbekenntnis</td><td>Gemeinde (alle)</td><td>stehen</td></tr></table>"
        "<p><b>Aufgabe 3 (Beispiel):</b> Beim Evangelium stehen alle, weil Christus selbst zu uns spricht. Stehen zeigt Ehrfurcht und Bereitschaft. "
        "(Volle Punktzahl, wenn „Christus/Jesus spricht“ oder „Ehrfurcht/Respekt vor Jesu Wort“ genannt ist.)</p>"
        "<p><b>Profis:</b> Lk 2,14 ist der Lobgesang der Engel bei der Geburt Jesu („Ehre sei Gott in der Höhe …“). Im Advent wartet die Kirche; das Gloria erklingt dann neu an Weihnachten.</p>"
        "<h2>AB 2</h2><p><b>Aufgabe 1:</b> Ambo – A · Lektionar – B · Evangeliar – C</p>"
        "<p><b>Aufgabe 2:</b> 1. Lesung: Jesaja 61,1–2 (Lektor/in) · Antwortpsalm: Psalm 23 (Kantor/in) · 2. Lesung: 1 Thessalonicher 5,16–18 (Lektor/in) · "
        "Evangelium: Johannes 1,6–8 (Priester oder Diakon). Erkennungsmerkmal: Das Evangelium stammt aus Matthäus, Markus, Lukas oder Johannes.</p>"
        "<p><b>Aufgabe 3 (Beispiel):</b> Für alle, die an Weihnachten allein sind: Lass sie Menschen finden, die an sie denken. – Wir bitten dich, erhöre uns.<br>"
        "Kriterien: Anliegen für andere, Bitte an Gott, Ruf der Gemeinde.</p>"
        "<h2>Transfer (Folie 11), Beispiel</h2><p>Zu Hause die Bibel lesen ist gut. Im Gottesdienst hört man das Wort gemeinsam, die Predigt erklärt es, und alle antworten zusammen. "
        f"Jesus sagt: {MT18} (Mt 18,20)</p></div>",
        K.obj("ambo", "hd3"), name=False, foot="Klasse 8 · Lösungen")
    tb_full = ('<div class="row" style="gap:4mm;align-items:stretch">'
               '<div class="box"><h3>1 · Eröffnung</h3><p class="small">Einzug · Kreuzzeichen · Kyrie · Gloria (nicht im Advent) · Tagesgebet<br><b>Wir werden Gemeinde.</b></p></div>'
               '<div class="box" style="flex:1.5"><h3>2 · Wortgottesdienst (am Ambo)</h3><p class="small">1. Lesung (AT) · Antwortpsalm · 2. Lesung (Apostelbrief) · Halleluja · '
               '<b>Evangelium</b> (stehen) · Predigt · Glaubensbekenntnis · Fürbitten<br><b>Gott spricht – wir antworten.</b></p></div></div>'
               '<p class="small" style="margin:2mm 0">3 · Eucharistiefeier (am Altar) → 4 · Sendung &nbsp;(nächste Stunde)</p>'
               '<table class="t"><tr><th>Ambo</th><th>Lektionar</th><th>Evangeliar</th></tr><tr><td>Lesepult, „Tisch des Wortes“</td><td>Buch mit den Lesungen (Lesejahre A, B, C)</td><td>Buch der vier Evangelien</td></tr></table>'
               f'<div class="merke" style="margin-top:3mm">Im Wortgottesdienst spricht Gott zu uns – wir antworten. {PS119} (Ps 119,105)</div>')
    def lueck(sol):
        g = (lambda w: f'<span class="sol">{w}</span>') if sol else (lambda w: '<span class="gap">&nbsp;</span>')
        return (f'<div class="box" style="margin-bottom:4mm"><h3>Messe I: Eröffnung und Wortgottesdienst</h3><p class="small" style="line-height:2">'
                f'Die Messe hat vier Teile: Eröffnung, {g("Wortgottesdienst")}, Eucharistiefeier und {g("Sendung")}.<br>'
                f'In der Eröffnung machen wir das {g("Kreuzzeichen")} und rufen im Kyrie: „Herr, erbarme dich.“ Aus vielen Einzelnen wird {g("Gemeinde")}.<br>'
                f'Im Wortgottesdienst hören wir Lesungen, den Psalm und das {g("Evangelium")}. Dabei {g("stehen")} alle, denn Christus selbst spricht.<br>'
                f'Die Lesungen stehen im {g("Lektionar")}. Sie werden am {g("Ambo")} vorgetragen, dem „Tisch des Wortes“.<br>'
                f'Nach der {g("Predigt")} sprechen wir das Glaubensbekenntnis und beten die {g("Fürbitten")}.</p>'
                f'<p class="small" style="margin:0">Wortspeicher: Ambo · Evangelium · Fürbitten · Gemeinde · Kreuzzeichen · Lektionar · Predigt · Sendung · stehen · Wortgottesdienst</p></div>')
    tb = S.page("Tafelbild · Lehrkraft", "Gott spricht – wir antworten", tb_full + '<h2 style="margin-top:4mm">Lückentext – Lösung</h2>' + lueck(True),
                K.obj("ambo", "hd4"), name=False, foot="Klasse 8 · Tafelbild")
    tb2 = ('<div class="page"><div style="flex:1;display:flex;flex-direction:column;justify-content:space-around">' + lueck(False) +
           '<div style="border-top:1.5px dashed #8a7c67;margin:0 -14mm"></div>' + lueck(False) + '</div><div class="foot"><span>Klasse 8 · Hefteintrag zum Ausschneiden (2×)</span><span>Kath. Religionslehre · GAMS</span></div></div>')
    rows = [("5'", "Einstieg", "Ankommen. Folie 1–2: Was gehört zu einem Gottesdienst? Zwei Hauptteile der Messe.", "Plenum / EA", "iPad F. 1–2"),
            ("10'", "Erarbeitung I: Eröffnung", "Folie 3 (Überblick, Flip-Karten), Folie 4 Eröffnung ordnen; Gloria im Advent.", "EA", "F. 3–4"),
            ("15'", "Erarbeitung II: Wortgottesdienst", "Folie 5–6 (Ablauf, Wer macht was?), dann AB 1 Aufg. 1–2. Schnelle: Aufg. 3 + Profi-Aufgabe.", "EA", "F. 5–6, AB 1"),
            ("8'", "Sicherung I", "AB 1 mit Nachbarn vergleichen; Folie 8 (Sitzen/Stehen) gemeinsam lösen, kurze Begründung: Christus spricht.", "PA / Plenum", "AB 1, F. 8"),
            ("5'", "Bewegungspause", "Aufstehen, lüften, Wasser trinken.", "–", "–"),
            ("15'", "Erarbeitung III: Bibel im Gottesdienst", "Folie 7 (Ambo, Lektionar, Evangeliar), Folie 9 Mini-Liturgieplan, AB 2 Aufg. 1–3 (Fürbitte schreiben).", "PA", "F. 7, 9, AB 2"),
            ("8'", "Hefteintrag", "Lückentext (2× pro A4, ausschneiden, einkleben) ausfüllen; Kontrolle per Folie 12.", "EA / Plenum", "Lückentext"),
            ("8'", "Transfer / Exit", "Folie 10 Emmaus (Wort und Brot), Folie 11 Chat „Lea fragt“, Exit-Quiz Folie 13.", "EA", "F. 10–13"),
            ("16'", "Reserve", "Erfahrungsgemäß verkürzte Arbeitszeit (Wege, Ordnung, Disziplin). Bei Zeitnot: Folie 10 und AB 2 Aufg. 3 als Hausaufgabe.", "", "")]
    tbl = '<table class="t vp"><tr><th>Zeit</th><th>Phase</th><th>Inhalt / Impuls</th><th>Sozialform</th><th>Material</th></tr>' + "".join(
        f"<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d_}</td><td>{e}</td></tr>" for a, b, c, d_, e in rows) + "</table>"
    vp = S.page("Verlaufsplan · Do 10.12.2026 · Gruppe 1 (1./2. Std.) und Gruppe 2 (3./4. Std.)", "Gott spricht – Eröffnung und Wortgottesdienst",
        '<p class="small"><b>Einordnung:</b> Sequenz 3 (ERG) „Kirchenjahr und katholischer Gottesdienst“, laut Jahresplanung 10.12.: B1 Messe I: Eröffnung und Wortgottesdienst, '
        'B2 Bibel, Lesung, Evangelium, Predigt (Ambo, Lektionar, Evangelienbuch; Mini-Liturgieplan). Beide Gruppen gleich. Keine Abweichung vom Plan.</p>'
        '<p class="small"><b>Zentrale Idee:</b> In der Messe ist Christus gegenwärtig in seinem Wort: Wenn die Schrift gelesen wird, spricht Gott selbst zu seinem Volk – die Gemeinde antwortet (Gesang, Credo, Fürbitten). '
        'Wort und Mahl gehören zusammen (Emmaus).</p>'
        '<p class="small"><b>Kompetenzerwartung (Jahresplanung Seq. 3):</b> Wortgottesdienst und Eucharistiefeier unterscheiden; wichtige Haltungen, Zeichen, Gegenstände und Dienste benennen.</p>'
        '<p class="small"><b>Fachbezüge:</b> SC 7 (Gegenwart Christi im Wort); SC 51 (reicher gedeckter Tisch des Wortes); SC 56 (Wortgottesdienst und Eucharistiefeier bilden einen einzigen Kultakt); '
        'DV 21; KKK 1346–1349; Grundordnung des Römischen Messbuchs Nr. 29 und 55–71. Bibel (EÜ 2016, geprüft auf bibleserver.com): Lk 24,30–32; Mt 18,20; Ps 119,105; Lk 2,14 (Gloria).</p>' + tbl +
        '<p class="small" style="margin-top:2mm"><b>Hinweise:</b> Konfessionen respektvoll: evangelisch Predigt im Mittelpunkt, Kanzel; orthodox „Kleiner Einzug“ mit dem Evangelienbuch. '
        'Teilnahme am Gottesdienst wird nicht bewertet. Differenzierung: Wortspeicher auf den AB, Profi-Aufgabe AB 1, Fürbitte mit Muster. '
        'Die Bibelstellen im Mini-Liturgieplan sind ein Übungsbeispiel, keine offizielle Leseordnung. Nächste Stunde (17.12.): G1 Eucharistie und Sendung; G2 Adventgottesdienst.</p>',
        K.obj("lektionar", "hd5"), name=False, foot="Klasse 8 · Verlaufsplan")
    os.makedirs(outdir, exist_ok=True); out = {}
    for fn, pages in [("AB1_Eroeffnung_Wortgottesdienst", [ab1]), ("AB2_Tisch_des_Wortes", [ab2]), ("Loesungen_Wortgottesdienst_Kl8", [los]),
                      ("Tafelbild_Lueckentext_Wortgottesdienst", [tb, tb2]), ("Verlaufsplan_Wortgottesdienst_Kl8_10-12", [vp])]:
        p = os.path.join(outdir, fn + ".pdf"); K.pdf(K.doc(pages, fn), p); out[fn] = p
    return out


if __name__ == "__main__":
    d = deck(); os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(d.html())
    print(len(d.slides), "Folien, max", d.mx)
    if len(sys.argv) > 1:
        print(sheets(sys.argv[1]))
