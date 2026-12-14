"""GAMS Kl. 8 · Do 17.12.2026 (Adventgottesdienst 10:00): G1 Eucharistie und Sendung + Gottesdienstvorbereitung; G2 Gottesdienst mit Beobachtungskarte.
Aufruf: python3 _tools/build_kl8_eucharistie.py [outdir_für_pdfs]
Bibel (EÜ 2016, geprüft auf bibleserver.com am 14.12.2026): Lk 22,19–20; Joh 6,35; Mt 5,14; Mt 28,20; Mt 18,20."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import kit as K
from kit import A, I, INK, RED, GOLD, BLUE, GREEN, VIOLET, WOOD, STONE
SLUG = "kl8-eucharistie"; OUT = os.path.join(ROOT, "gams", SLUG)
LK22 = ["„Und er nahm Brot, sprach das Dankgebet, brach es und reichte es ihnen mit den Worten: Das ist mein Leib, der für euch hingegeben wird. Tut dies zu meinem Gedächtnis!",
        "Ebenso nahm er nach dem Mahl den Kelch und sagte: Dieser Kelch ist der neue Bund in meinem Blut, das für euch vergossen wird.“"]
JOH6 = "„Ich bin das Brot des Lebens; wer zu mir kommt, wird nie mehr hungern, und wer an mich glaubt, wird nie mehr Durst haben.“"
MT5 = "„Ihr seid das Licht der Welt.“"
MT28 = "„Und siehe, ich bin mit euch alle Tage bis zum Ende der Welt.“"
ABLAUF = ["Gabenbereitung: Brot und Wein", "Hochgebet mit Wandlung", "Vaterunser", "Friedensgruß",
          "Brotbrechen: „Lamm Gottes“", "Kommunion", "Segen", "Entlassung: „Gehet hin in Frieden.“"]
TEILE = [("gb", "Gabenbereitung", "Gaben zum Altar", GOLD), ("hg", "Hochgebet", "großes Dankgebet", RED),
         ("ko", "Kommunionteil", "Gemeinschaft", BLUE), ("se", "Sendung", "hinaus in die Welt", GREEN)]
TEILC = [("Brot und Wein werden zum Altar gebracht", "gb"), ("Kollekte: Geld für Menschen in Not", "gb"),
         ("„Heilig, heilig, heilig …“", "hg"), ("Jesu Worte: „Das ist mein Leib.“", "hg"),
         ("Vaterunser", "ko"), ("Friedensgruß", "ko"), ("„Der Leib Christi.“ – „Amen.“", "ko"),
         ("Segen", "se"), ("„Gehet hin in Frieden.“", "se")]
ANTW = [("Priester: „Erhebet die Herzen.“", "Wir haben sie beim Herrn"),
        ("Priester: „Der Friede des Herrn sei allezeit mit euch.“", "Und mit deinem Geiste"),
        ("Kommunionhelfer/in: „Der Leib Christi.“", "Amen"),
        ("Diakon oder Priester: „Gehet hin in Frieden.“", "Dank sei Gott, dem Herrn")]


def brotwein(uid):
    return A.sv(K.place(K.obj("kelch", uid + "k"), 40, 50, 150, 180) + K.place(K.obj("hostienschale", uid + "h"), 210, 70, 150, 160), "0 0 400 300", uid)


def sendung_scene(uid):
    """Kirchentür, Menschen gehen hinaus, jeder trägt ein Licht."""
    o = f'<rect x="0" y="0" width="400" height="300" fill="#f7efe0" stroke="none"/><path d="M0 250 H400 V300 H0 Z" fill="{STONE}"/>'
    o += K.place(K.obj("kirchturm", uid + "t"), 10, 40, 150, 210)
    for i, (x, c) in enumerate([(205, BLUE), (270, RED), (335, GREEN)]):
        o += K.fig(x, 250, c, None, .9)
        o += f'<path d="M{x+18} {250-62} v-18" stroke="{INK}" stroke-width="4"/><path d="M{x+18} {250-84} q-7 -10 0 -20 q7 10 0 20 Z" fill="{GOLD}" stroke="{INK}" stroke-width="2.5"/>'
    return A.sv(o, "0 0 400 300", uid)


def deck():
    d = K.LDeck(SLUG, "Brot für das Leben – Eucharistie und Sendung", "Eucharistie und Sendung · Religion Kl. 8",
                total_text="Unter 4 richtig? Schau dir die Folien 4 bis 8 noch einmal an.")
    d.add("Brot für das Leben", d.titel("Religion · Klasse 8", "Brot für das Leben", "Eucharistiefeier und Sendung – Teil 3 und 4 der Messe", K.altarraum("t1")))
    d.add("Einstieg: Danke sagen", A.two(d.picks(
        "Wofür kann man Danke sagen? Tippe an, was dir einfällt.",
        ["Essen", "Freunde", "Familie", "Gesundheit", "Hilfe", "ein Geschenk", "Frieden", "Ferien"], ("Und in der Kirche?", "Die Messe ist ein einziges großes <b>Dankeschön</b> an Gott – vor allem für Jesus."), True),
        d.mc("wort", [("Die Messe heißt auch <b>Eucharistie</b>. Das ist Griechisch und heißt …", ["Danksagung", "Abendessen", "Gemeinde"], 0)], 1,
             "Richtig! <b>Eucharistie</b> = <b>Danksagung</b>. Heute geht es um den dritten und vierten Teil der Messe.")))
    d.add("Die Messe im Überblick", d.flips([
        (K.teil_icon("eroeffnung", "f1"), "1 · Eröffnung", "Wir werden Gemeinde", "Einzug, <b>Kreuzzeichen</b>, Begrüßung, <b>Kyrie</b>, Tagesgebet."),
        (K.teil_icon("wort", "f2"), "2 · Wortgottesdienst", "Gott spricht", "<b>Lesungen</b>, Psalm, <b>Evangelium</b>, <b>Predigt</b>, Glaubensbekenntnis, <b>Fürbitten</b>. Ort: der <b>Ambo</b>."),
        (K.teil_icon("mahl", "f3"), "3 · Eucharistiefeier", "Wir feiern das Mahl", "<b>Gabenbereitung</b>, <b>Hochgebet</b> mit Wandlung, Vaterunser, Friedensgruß, <b>Kommunion</b>. Ort: der <b>Altar</b>."),
        (K.teil_icon("sendung", "f4"), "4 · Sendung", "Wir gehen in die Welt", "<b>Segen</b> und Entlassung: „Gehet hin in Frieden.“ Was wir gefeiert haben, geht im Alltag weiter.")],
        "Tippe auf jede Karte. Heute: Teil 3 und 4.").replace("flipgrid three", "flipgrid four"))
    d.add("Woher kommt das? Das Letzte Abendmahl", A.two(
        '<p>Am Abend vor seinem Tod feiert Jesus mit seinen Jüngern ein Mahl.</p>'
        f'<div class="bq" style="font-size:20px">{" ".join(LK22)}<cite>Lukas 22,19–20</cite></div>',
        d.mc("lk", [("Was tut Jesus mit dem Brot?", ["Er nimmt es, dankt, bricht es und teilt es aus.", "Er versteckt es.", "Er isst es allein."], 0),
                    ("Was sollen die Jünger tun?", ["„Tut dies zu meinem Gedächtnis!“", "Nie wieder Brot essen.", "Nach Hause gehen."], 0)], 1,
             "Genau das wiederholt die Kirche in jeder Messe: <b>nehmen – danken – brechen – austeilen</b>. Christen glauben: Jesus ist in Brot und Wein <b>wirklich da</b>.")))
    d.add("Aufgabe 1 · Der Ablauf", '<p class="lead" style="margin-bottom:6px">Bringe Eucharistiefeier und Sendung in die richtige Reihenfolge.</p>' + d.seq("ablauf", ABLAUF, "",
        "Die <b>Wandlung</b> ist die Mitte: Der Priester spricht die Worte Jesu. Nach katholischem Glauben werden Brot und Wein zu <b>Leib und Blut Christi</b>.").replace('class="l seq"', 'class="l seq" style="gap:6px"'), ab=1)
    d.add("Aufgabe 2 · Was gehört wohin?", '<p class="lead">Ziehe jede Karte zum richtigen Teil.</p>' + d.zones("teile", TEILE, TEILC, "four",
        "Bei der <b>Gabenbereitung</b> bringen wir auch Geld für andere (Kollekte): Wer Brot teilt, denkt an Menschen in Not."), ab=1)
    d.add("Dinge am Altar", d.flips([
        (K.obj("kelch", "o1"), "Kelch", "Becher für den Wein", "Im <b>Kelch</b> ist der Wein (mit etwas Wasser). Bei der Wandlung hebt der Priester ihn hoch: „Das ist mein Blut.“"),
        (K.obj("hostienschale", "o2"), "Hostienschale", "Schale für das Brot", "Hier liegen die <b>Hostien</b>: dünnes, ungesäuertes Brot. Bei der Kommunion werden sie ausgeteilt."),
        (K.obj("tabernakel", "o3"), "Tabernakel", "der heilige Schrein", "Übrige Hostien werden im <b>Tabernakel</b> aufbewahrt, z. B. für Kranke. Das <b>Ewige Licht</b> brennt daneben: Jesus ist da.")],
        "Tippe auf jede Karte."))
    d.add("Aufgabe 3 · Wir antworten", '<p class="lead">In der Messe beten alle mit. Ziehe die Antworten in die Lücken.</p>' + d.cloze("antw",
        "<br>".join(f"{q} – Alle: „{{{a}}}.“" for q, a in ANTW), ["Lob sei dir, Christus"]).replace('class="cloze"', 'class="cloze" style="line-height:2.1"'), ab=1)
    d.add("Gut zu wissen: Andere Kirchen", d.flips([
        (K.obj("hostienschale", "k1"), "katholisch", "„Eucharistie“, „Kommunion“", "Jesus ist in Brot und Wein <b>wirklich gegenwärtig</b>. Zur Kommunion gehen meist Getaufte nach der Erstkommunion. Wer nicht kommuniziert, kann nach vorne kommen und sich <b>segnen</b> lassen (Arme vor der Brust kreuzen)."),
        (K.obj("kelch", "k2"), "evangelisch", "„Abendmahl“", "Brot und Wein (oder Traubensaft) werden ausgeteilt, oft für alle Getauften. Auch hier ist <b>Christus gegenwärtig</b> – wie, erklären die Kirchen verschieden. Oft nicht jeden Sonntag."),
        (K.obj("weihrauch", "k3"), "orthodox", "„Göttliche Liturgie“", "Gesäuertes Brot und Wein werden zusammen mit einem <b>Löffel</b> gereicht – auch an kleine Kinder. Hinter der <b>Ikonostase</b> wird das Mahl bereitet.")],
        "Tippe auf jede Karte. Alle drei Kirchen feiern das Mahl, weil Jesus gesagt hat: „Tut dies zu meinem Gedächtnis!“"))
    d.add("Sendung: Und jetzt?", A.two(
        '<p>Das Wort <b>Messe</b> kommt vom lateinischen Ruf <b>„Ite, missa est“</b>: „Geht, ihr seid gesandt.“ Die Messe endet nicht einfach – sie <b>schickt uns los</b>.</p>'
        f'<div class="bq" style="font-size:22px">{MT5}<cite>Matthäus 5,14</cite></div>'
        f'<div class="pic" style="height:250px">{sendung_scene("se1")}</div>',
        d.mc("send", [("Was bedeutet „Sendung“ am Ende der Messe?", ["Christen sollen im Alltag weitergeben, was sie gefeiert haben.", "Der Gottesdienst wird im Fernsehen gesendet.", "Man soll schnell nach Hause gehen."], 0),
                      ("Was passt zu „Gehet hin in Frieden“?", ["Ich höre meiner Mitschülerin zu, wenn es ihr schlecht geht.", "Ich drängle mich vor.", "Ich mache mich über andere lustig."], 0)], 1,
             f"Jesus schickt seine Jünger los – aber nicht allein: {MT28} (Mt 28,20)")))
    d.add("Aufgabe 4 · Fürbitte für unseren Adventgottesdienst", d.write(
        "fb", "Fürbitte", "Heute um 10 Uhr feiern wir Adventgottesdienst in Herz Jesu. Schreibe eine Fürbitte: für wen? worum bittest du?",
        "<b>Beispiel:</b> Für alle Menschen, die an Weihnachten allein sind: Schenke ihnen Menschen, die an sie denken. – Alle: Wir bitten dich, erhöre uns.",
        3, 25, ["Für alle, die …", "Schenke ihnen …", "Lass sie …"]), ab=2)
    d.add("Transfer · Tim fragt", d.chat([("Tim", "Warum gehen so viele in der Messe nach vorne und bekommen ein kleines Stück Brot? Davon wird man doch gar nicht satt.", False)]) + d.write(
        "tim", "Antwort an Tim", "Antworte Tim in 2–3 Sätzen. Nutze etwas aus dieser Stunde.",
        f"<b>Beispiel:</b> Es geht nicht ums Sattwerden. Die Hostie erinnert an das Letzte Abendmahl. Katholiken glauben: Darin ist Jesus selbst da. Jesus sagt: {JOH6} (Joh 6,35)",
        3, 10, ["Es geht nicht um …", "Die Hostie erinnert an …", "Christen glauben …"]))
    d.add("Hefteintrag", d.heft("<u>Eucharistiefeier</u> (am Altar)", ["<b>Gabenbereitung</b>: Brot und Wein", "<b>Hochgebet</b> mit <b>Wandlung</b>", "Vaterunser, Friedensgruß", "<b>Kommunion</b>"],
        K.obj("kelch", "h1"), "<u>Sendung</u>", ["<b>Segen</b>", "„Gehet hin in Frieden.“", "„Messe“ = Sendung", "im Alltag weiterleben"],
        "<b>Eucharistie</b> heißt Danksagung. Wir feiern, was Jesus beim <b>Letzten Abendmahl</b> getan hat (Lk 22,19–20). Danach werden wir in die Welt <b>gesandt</b>."))
    d.add("Exit-Quiz", d.exit([
        ("Was heißt Eucharistie?", ["Danksagung", "Abendmahl", "Gemeinde"], 0),
        ("Was kommt zuerst?", ["Kommunion", "Gabenbereitung", "Friedensgruß"], 1),
        ("Worauf geht die Eucharistie zurück?", ["auf das Letzte Abendmahl", "auf die Taufe Jesu", "auf Weihnachten"], 0),
        ("Wie antwortet man auf „Der Leib Christi“?", ["„Amen.“", "„Danke.“", "„Lob sei dir, Christus.“"], 0),
        ("Wo werden übrige Hostien aufbewahrt?", ["im Ambo", "im Tabernakel", "im Taufbecken"], 1),
        ("Was bedeutet die Sendung?", ["Das Gefeierte im Alltag leben", "Die Messe ist zu Ende, sonst nichts", "Ein Lied singen"], 0)]))
    return d


def sheets(outdir):
    S = K
    a_sh = [ABLAUF[i] for i in (5, 0, 3, 7, 1, 6, 2, 4)]
    cards = lambda l: "".join(f'<div class="card" style="padding:1.2mm 2.5mm;font-size:10.5pt"><span class="sq"></span>{t}</div>' for t in l)
    ab1 = S.page("Arbeitsblatt 1 · Messe II", "Eucharistiefeier und Sendung",
        S.task(1, "Nummeriere den Ablauf von 1 bis 8.", '<div class="cards" style="grid-template-columns:1fr 1fr">' + cards(a_sh) + '</div>') +
        S.task(2, "Lies Lukas 22,19–20. Was tut Jesus mit dem Brot? Schreibe die vier Verben auf.",
               f'<div class="box small" style="margin-bottom:2mm">{" ".join(LK22)} <i>(Lk 22,19–20)</i></div>'
               '<p style="margin:1mm 0">1. <span class="gap">&nbsp;</span> &nbsp; 2. <span class="gap">&nbsp;</span> &nbsp; 3. <span class="gap">&nbsp;</span> &nbsp; 4. <span class="gap">&nbsp;</span></p>') +
        S.task(3, "Ergänze die Tabelle: Was geschieht? Was antwortet die Gemeinde?",
               S.ws(["Amen", "Und mit deinem Geiste", "Dank sei Gott, dem Herrn", "Brot und Wein", "Worte Jesu"]) +
               '<table class="t"><tr><th style="width:26%">Teil</th><th>Was geschieht?</th><th style="width:33%">Antwort der Gemeinde</th></tr>'
               '<tr><td>Gabenbereitung</td><td style="height:8mm"></td><td class="small">(keine)</td></tr>'
               '<tr><td>Wandlung</td><td style="height:8mm"></td><td class="small">(Stille, Knien)</td></tr>'
               '<tr><td>Friedensgruß</td><td style="height:8mm"></td><td></td></tr><tr><td>Kommunion</td><td style="height:8mm"></td><td></td></tr>'
               '<tr><td>Entlassung</td><td style="height:8mm"></td><td></td></tr></table>') +
        S.task("+", "Warum heißt die Messe „Messe“? Erkläre mit dem Ruf „Ite, missa est“.", '<span class="gap" style="min-width:170mm">&nbsp;</span>', opt="(für Profis)"),
        K.obj("kelch", "hd1"), foot="Klasse 8 · Eucharistie und Sendung")
    halt = [("Ich betrete die Kirche", "Kreuzzeichen mit Weihwasser"), ("Evangelium", "stehen"), ("Lesung, Predigt", "sitzen"),
            ("Wandlung", "knien oder still stehen"), ("Kommunion – ich bin katholisch und habe Erstkommunion", "Hände wie eine Schale, „Amen“"),
            ("Kommunion – ich gehe nicht zur Kommunion", "Arme kreuzen: Segen – oder sitzen bleiben")]
    ab2 = S.page("Arbeitsblatt 2 · Gottesdienst um 10 Uhr", "Wir bereiten den Adventgottesdienst vor",
        S.task(1, "Wie verhalte ich mich? Verbinde mit einer Linie.",
               '<div class="row" style="gap:16mm">' + '<div class="cards">' + "".join(f'<div class="card" style="font-size:10pt">{a}<span style="margin-left:auto">●</span></div>' for a, _ in halt) + '</div>'
               '<div class="cards">' + "".join(f'<div class="card" style="font-size:10pt"><span>●</span>{b}</div>' for b in [halt[i][1] for i in (3, 0, 5, 1, 4, 2)]) + '</div></div>'
               '<p class="small" style="margin:1.5mm 0 0">Alle sind eingeladen. Niemand muss etwas mitbeten, was er nicht glaubt – aber alle verhalten sich <b>respektvoll</b>.</p>') +
        S.task(2, "Schreibe eine Fürbitte für den Gottesdienst.",
               '<p class="small" style="margin:0 0 2mm">Muster: <i>Für … : Schenke ihnen / Lass sie … – Alle: Wir bitten dich, erhöre uns.</i></p>' + S.dots(22)) +
        S.task(3, f"Jesus sagt: {MT5} (Mt 5,14) – Was kann ein „Licht“ in den Tagen bis Weihnachten tun? Schreibe eine Idee auf (für die Klasse, die Familie oder die Stadt).",
               S.dots(18)),
        K.obj("kirchturm", "hd2"), foot="Klasse 8 · Gottesdienstvorbereitung")

    def karte():
        felder = [("Wort", "Welcher Bibeltext oder welcher Satz ist dir aufgefallen?"), ("Gebet", "Welches Gebet oder Lied wurde gemeinsam gesprochen oder gesungen?"),
                  ("Zeichen", "Welche Zeichen hast du gesehen? (Licht, Kerze, Kreuz, Farbe Violett, Adventskranz …)"),
                  ("Dienste", "Wer hatte eine Aufgabe? (Priester, Lektor/in, Ministranten, Musik …)"), ("Sendung", "Mit welchen Worten wurden wir am Ende verabschiedet?")]
        rows = "".join(f'<tr><td style="width:22%"><b>{k}</b></td><td class="small">{q}<div style="height:9mm"></div></td></tr>' for k, q in felder)
        return ('<div class="box" style="padding:3mm 5mm"><div style="display:flex;justify-content:space-between;align-items:center"><h3>Beobachtungskarte · Adventgottesdienst 17.12.</h3>'
                '<span class="small">Name: ______________</span></div><table class="t" style="margin-top:2mm">' + rows + '</table>'
                '<p class="small" style="margin:2mm 0 0">Ohne Note. Wir besprechen die Karte nach den Ferien (14.01.). Bitte ins Heft legen.</p></div>')
    bk = ('<div class="page"><div style="flex:1;display:flex;flex-direction:column;justify-content:space-around">' + karte() +
          '<div style="border-top:1.5px dashed #8a7c67;margin:0 -14mm"></div>' + karte() + '</div><div class="foot"><span>Klasse 8 · Beobachtungskarte (2× pro A4, schneiden) – Gruppe 1 und 2</span><span>Kath. Religionslehre · GAMS</span></div></div>')
    los = S.page("Lösungen · nur für die Lehrkraft", "Eucharistie und Sendung – Lösungen",
        '<div style="font-size:10pt;line-height:1.32"><h2>AB 1</h2><p><b>Aufgabe 1:</b> ' + " → ".join(ABLAUF) + "<br>auf dem Blatt (zeilenweise links, rechts): " +
        ", ".join(str(ABLAUF.index(t) + 1) for t in a_sh) + "</p>"
        "<p><b>Aufgabe 2:</b> nehmen (nahm) – danken (sprach das Dankgebet) – brechen (brach) – austeilen (reichte).</p>"
        '<table class="t"><tr><th>Teil</th><th>Was geschieht?</th><th>Antwort</th></tr>'
        "<tr><td>Gabenbereitung</td><td>Brot und Wein werden zum Altar gebracht (Kollekte).</td><td>–</td></tr>"
        "<tr><td>Wandlung</td><td>Der Priester spricht die Worte Jesu: „Das ist mein Leib … mein Blut.“</td><td>–</td></tr>"
        "<tr><td>Friedensgruß</td><td>Wir wünschen uns den Frieden Christi, z. B. mit Handschlag.</td><td>Und mit deinem Geiste</td></tr>"
        "<tr><td>Kommunion</td><td>Brot (Hostie) wird ausgeteilt: „Der Leib Christi.“</td><td>Amen</td></tr>"
        "<tr><td>Entlassung</td><td>Segen, „Gehet hin in Frieden.“</td><td>Dank sei Gott, dem Herrn</td></tr></table>"
        "<p><b>Profis:</b> „Ite, missa est“ heißt „Geht, ihr seid gesandt“. Von „missa“ kommt das Wort „Messe“. Die Feier schickt uns in den Alltag (KKK 1332).</p>"
        "<h2>AB 2</h2><p><b>Aufgabe 1:</b> Kirche betreten – Kreuzzeichen mit Weihwasser · Evangelium – stehen · Lesung, Predigt – sitzen · Wandlung – knien oder still stehen · "
        "Kommunion (katholisch, Erstkommunion) – Hände wie eine Schale, „Amen“ · nicht zur Kommunion – Arme kreuzen (Segen) oder sitzen bleiben.</p>"
        "<p><b>Aufgabe 2 (Beispiel):</b> Für alle Menschen, die an Weihnachten allein sind: Schenke ihnen Menschen, die an sie denken. – Wir bitten dich, erhöre uns. "
        "Kriterien: Anliegen für andere, Bitte an Gott, Ruf der Gemeinde.</p>"
        "<p><b>Aufgabe 3:</b> individuell, z. B. jemanden besuchen, der allein ist; Streit beenden; für die Tafel spenden. Nicht bewerten.</p>"
        "<h2>Folie 8 · Antworten</h2><p>Erhebet die Herzen – Wir haben sie beim Herrn · Friede – Und mit deinem Geiste · Der Leib Christi – Amen · Gehet hin in Frieden – Dank sei Gott, dem Herrn</p>"
        "<h2>Transfer (Folie 12), Beispiel</h2><p>Es geht nicht ums Sattwerden. Die Hostie erinnert an das Letzte Abendmahl. Katholiken glauben: Darin ist Jesus selbst da. "
        f"Jesus sagt: {JOH6} (Joh 6,35)</p></div>",
        K.obj("hostienschale", "hd3"), name=False, foot="Klasse 8 · Lösungen")

    def lueck(sol):
        g = (lambda w: f'<span class="sol">{w}</span>') if sol else (lambda w: '<span class="gap">&nbsp;</span>')
        return (f'<div class="box" style="margin-bottom:4mm"><h3>Messe II: Eucharistiefeier und Sendung</h3><p class="small" style="line-height:2">'
                f'„Eucharistie“ heißt {g("Danksagung")}. Wir feiern, was Jesus beim {g("Letzten Abendmahl")} getan hat (Lk 22,19–20).<br>'
                f'Bei der {g("Gabenbereitung")} werden Brot und Wein zum {g("Altar")} gebracht.<br>'
                f'Im Hochgebet spricht der Priester die Worte Jesu. Diese Mitte heißt {g("Wandlung")}.<br>'
                f'Nach Vaterunser und Friedensgruß empfangen wir die {g("Kommunion")}: „Der Leib Christi.“ – „Amen.“<br>'
                f'Am Ende stehen Segen und {g("Sendung")}: „Gehet hin in Frieden.“ Wir sollen im Alltag weitergeben, was wir gefeiert haben.</p>'
                f'<p class="small" style="margin:0">Wortspeicher: Altar · Danksagung · Gabenbereitung · Kommunion · Letzten Abendmahl · Sendung · Wandlung</p></div>')
    tb_full = ('<div class="row" style="gap:4mm;align-items:stretch">'
               '<div class="box" style="flex:1.5"><h3>3 · Eucharistiefeier (am Altar)</h3><p class="small">Gabenbereitung (Brot, Wein, Kollekte) · <b>Hochgebet</b> mit <b>Wandlung</b> · Vaterunser · Friedensgruß · '
               'Brotbrechen („Lamm Gottes“) · <b>Kommunion</b><br><b>Jesus schenkt sich uns – wir danken.</b></p></div>'
               '<div class="box"><h3>4 · Sendung</h3><p class="small">Segen · „Gehet hin in Frieden.“ – „Dank sei Gott, dem Herrn.“<br><b>Wir werden in die Welt gesandt.</b></p></div></div>'
               '<p class="small" style="margin:2mm 0">Ursprung: Letztes Abendmahl – nehmen · danken · brechen · austeilen (Lk 22,19–20)</p>'
               '<table class="t"><tr><th>Kelch</th><th>Hostienschale</th><th>Tabernakel</th></tr><tr><td>Becher für den Wein</td><td>Schale für das Brot (Hostien)</td><td>bewahrt übrige Hostien, Ewiges Licht</td></tr></table>'
               f'<div class="merke" style="margin-top:3mm">Eucharistie heißt Danksagung. Jesus sagt: {JOH6} (Joh 6,35)</div>')
    tb = S.page("Tafelbild · Lehrkraft", "Brot für das Leben", tb_full + '<h2 style="margin-top:4mm">Lückentext – Lösung</h2>' + lueck(True),
                K.obj("kelch", "hd4"), name=False, foot="Klasse 8 · Tafelbild")
    tb2 = ('<div class="page"><div style="flex:1;display:flex;flex-direction:column;justify-content:space-around">' + lueck(False) +
           '<div style="border-top:1.5px dashed #8a7c67;margin:0 -14mm"></div>' + lueck(False) + '</div><div class="foot"><span>Klasse 8 · Hefteintrag zum Ausschneiden (2×)</span><span>Kath. Religionslehre · GAMS</span></div></div>')
    g1 = [("5'", "Einstieg", "Ankommen. Folie 1–2: Wofür danken? „Eucharistie“ = Danksagung.", "Plenum / EA", "iPad F. 1–2"),
          ("5'", "Überblick", "Folie 3: vier Teile der Messe (kurz, da Messe I noch nicht gehalten wurde).", "EA", "F. 3"),
          ("15'", "Erarbeitung I", "Folie 4 Lk 22,19–20, Folie 5–6 Ablauf und Zuordnung; AB 1 Aufg. 1–2.", "EA", "F. 4–6, AB 1"),
          ("10'", "Sicherung I", "Folie 7–8 (Dinge am Altar, Antworten), AB 1 Aufg. 3 mit Nachbarn vergleichen. Schnelle: Profi-Aufgabe, Folie 9.", "PA", "F. 7–9, AB 1"),
          ("3'", "Bewegungspause", "Aufstehen, lüften, Wasser.", "–", "–"),
          ("15'", "Baustein 2: Gottesdienst vorbereiten", "Folie 10 Sendung (Mt 5,14); AB 2: Verhalten (Aufg. 1), Fürbitte (Aufg. 2, auch Folie 11). 3–4 Fürbitten an das Vorbereitungsteam/Lehrkraft geben. Beobachtungskarte austeilen und erklären.", "EA / PA", "F. 10–11, AB 2, Beobachtungskarte"),
          ("7'", "Hefteintrag", "Lückentext (2× pro A4) ausfüllen, Kontrolle Folie 13.", "EA / Plenum", "Lückentext"),
          ("5'", "Transfer / Exit", "Folie 12 „Tim fragt“ oder Exit-Quiz Folie 14.", "EA", "F. 12–14"),
          ("ca. 25'", "Reserve", "Erfahrungsgemäß verkürzte Arbeitszeit. Ende 9:25, danach Pause und Weg zum Gottesdienst 10:00. Bei Zeitnot: AB 2 Aufg. 3 und Folie 12 entfallen.", "", "")]
    tbl = lambda rows: '<table class="t vp"><tr><th>Zeit</th><th>Phase</th><th>Inhalt / Impuls</th><th>Sozialform</th><th>Material</th></tr>' + "".join(
        f"<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d_}</td><td>{e}</td></tr>" for a, b, c, d_, e in rows) + "</table>"
    g2 = [("5'", "Sammeln im Klassenzimmer", "Beobachtungskarte austeilen; fünf Felder kurz erklären (Wort, Gebet, Zeichen, Dienste, Sendung). Verhaltensregeln (AB 2 Aufg. 1 mündlich).", "Plenum", "Beobachtungskarte"),
          ("ca. 15'", "Weg", "Gemeinsamer Weg nach Herz Jesu.", "–", "–"),
          ("ca. 45–60'", "Adventgottesdienst", "Teilnahme, Beobachtungskarte während/direkt nach dem Gottesdienst.", "–", "Karte"),
          ("Rest", "Kurze Reflexion", "Je nach Zeit: 1–2 Felder der Karte im Kreis/Partner. Karte ins Heft. Sicherung am 14.01.", "PA", "Karte")]
    vp = S.page("Verlaufsplan · Do 17.12.2026 · Adventgottesdienst 10:00 (Herz Jesu)", "Brot für das Leben – Eucharistie und Sendung",
        '<p class="small"><b>Einordnung:</b> Seq. 3 (ERG) „Kirchenjahr und katholischer Gottesdienst“. Jahresplanung 17.12.: G1 Eucharistie und Sendung + Adventsvorbereitung; '
        'G2 Doppelstunde = Adventgottesdienst mit Beobachtungskarte, Sicherung 14.01. <b>Abweichung:</b> Messe I (Wortgottesdienst) wurde am 10.12. nicht gehalten '
        '(Stunde für Weihnachtsbräuche). Darum Folie 3 als kurzer Gesamtüberblick; Paket „gams/kl8-wortgottesdienst“ bleibt für einen neuen Termin.</p>'
        '<p class="small"><b>Zentrale Idee:</b> In der Eucharistie feiert die Kirche, was Jesus beim Letzten Abendmahl getan hat (nehmen – danken – brechen – austeilen). '
        'Katholiken glauben, dass Christus in Brot und Wein wirklich gegenwärtig ist. Die Feier endet mit der Sendung: Das Gefeierte soll im Alltag weitergehen.</p>'
        '<p class="small"><b>Kompetenzerwartung (Jahresplanung Seq. 3):</b> Wortgottesdienst und Eucharistiefeier unterscheiden; wichtige Haltungen, Zeichen, Gegenstände und Dienste benennen; Aufbau der Eucharistiefeier fachsprachlich erklären.</p>'
        '<p class="small"><b>Fachbezüge:</b> KKK 1328 (Eucharistie = Danksagung), 1332 (Messe – Sendung), 1345–1355 (Ablauf), 1374–1377 (Gegenwart Christi), 1400 (evangelisches Abendmahl); '
        'SC 47; Grundordnung des Römischen Messbuchs Nr. 72–90. Bibel (EÜ 2016, geprüft bibleserver.com): Lk 22,19–20; Joh 6,35; Mt 5,14; Mt 28,20.</p>'
        '<h3>Gruppe 1 (1./2. Stunde)</h3>' + tbl(g1),
        K.obj("kelch", "hd5"), name=False, foot="Klasse 8 · Verlaufsplan (1/2)")
    vp2 = S.page("Verlaufsplan · Do 17.12.2026 · Seite 2", "Gruppe 2 und Hinweise", '<h3>Gruppe 2 (3./4. Stunde)</h3>' + tbl(g2) +
        '<p class="small" style="margin-top:2mm"><b>Hinweise:</b> Teilnahme und Beobachtungskarte werden nicht bewertet. Konfessionen respektvoll: evangelische und orthodoxe Schüler/innen '
        'nicht zur Kommunion drängen, Segen oder Sitzenbleiben ist normal. Ob der Gottesdienst eine Messe oder ein Wortgottesdienst ist, vorher klären und ggf. auf der Karte erwähnen. '
        'G2 bekommt Eucharistie/Sendung am 14.01. verbunden mit „Vom Gottesdienst zum Sakrament“ (Folien 3–8 als Kurzfassung).</p>',
        K.obj("kirchturm", "hd6"), name=False, foot="Klasse 8 · Verlaufsplan (2/2)")
    os.makedirs(outdir, exist_ok=True); out = {}
    for fn, pages in [("AB1_Eucharistiefeier_und_Sendung", [ab1]), ("AB2_Adventgottesdienst_vorbereiten", [ab2]), ("Beobachtungskarte_Adventgottesdienst_Kl8", [bk]),
                      ("Loesungen_Eucharistie_Kl8", [los]), ("Tafelbild_Lueckentext_Eucharistie", [tb, tb2]), ("Verlaufsplan_Eucharistie_Kl8_17-12", [vp, vp2])]:
        p = os.path.join(outdir, fn + ".pdf"); K.pdf(K.doc(pages, fn), p); out[fn] = p
    return out


if __name__ == "__main__":
    d = deck(); os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(d.html())
    print(len(d.slides), "Folien, max", d.mx)
    if len(sys.argv) > 1:
        print(sheets(sys.argv[1]))
