"""GAMS Kl. 6 · 10.12.2026 · 45 Min. nach der Großprobe: Die Messe (Messe I + II kompakt).
Aufruf: python3 _tools/build_kl6_messe.py [outdir_für_pdfs]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import kit as K
from kit import A, I, RED, GOLD, BLUE, GREEN, VIOLET, WOOD
SLUG = "kl6-messe"; OUT = os.path.join(ROOT, "gams", SLUG)
LK22 = "„Und er nahm Brot, sprach das Dankgebet, brach es und reichte es ihnen mit den Worten: Das ist mein Leib, der für euch hingegeben wird. Tut dies zu meinem Gedächtnis!“"
MT18 = "„Denn wo zwei oder drei in meinem Namen versammelt sind, da bin ich mitten unter ihnen.“"
STAFFEL = ["Einzug und Kreuzzeichen", "Kyrie: „Herr, erbarme dich“", "Lesung aus der Bibel", "Evangelium",
           "Gabenbereitung: Brot und Wein", "Wandlung im Hochgebet", "Kommunion", "Segen und Sendung"]
WORT = ["Lesung", "Evangelium", "Predigt", "Fürbitten"]; MAHL = ["Gabenbereitung", "Wandlung", "Vaterunser", "Kommunion"]
ANTW = [("Priester: „Der Herr sei mit euch.“", "Und mit deinem Geiste"), ("Lektorin nach der Lesung: „Wort des lebendigen Gottes.“", "Dank sei Gott"),
        ("Priester nach dem Evangelium: „Evangelium unseres Herrn Jesus Christus.“", "Lob sei dir, Christus"),
        ("Bei der Kommunion: „Der Leib Christi.“", "Amen"), ("Am Ende: „Gehet hin in Frieden.“", "Dank sei Gott, dem Herrn")]


def deck():
    d = K.LDeck(SLUG, "Die heilige Messe", "Die heilige Messe · Religion Kl. 6", solve_resets=False,
                total_text="Weniger als 4 richtig? Schau dir Folie 3 und 4 noch einmal an.")
    d.add("Die heilige Messe", d.titel("Religion · Klasse 6", "Die heilige<br>Messe", "Wir feiern Gottesdienst – in vier Teilen", K.altarraum("t1")))
    d.add("Einstieg: Gottesdienst erlebt", A.two(d.picks(
        "Bei welchem Gottesdienst warst du schon einmal dabei? (freiwillig, du darfst mehrere wählen)",
        ["Weihnachten", "Ostern", "Taufe", "Erstkommunion", "Hochzeit", "Schulgottesdienst", "noch keiner"], None, True),
        d.mc("wort", [("Die Messe heißt auch <b>Eucharistie</b>. Das ist Griechisch und heißt …", ["Danksagung", "Abendessen", "Kirche"], 0)], 1,
             "Richtig! <b>Eucharistie</b> heißt <b>Danksagung</b>. In der Messe danken wir Gott – vor allem für Jesus.")))
    d.add("Die vier Teile der Messe", d.flips([
        (K.teil_icon("eroeffnung", "f1"), "1 · Eröffnung", "Wir kommen an", "Einzug mit Musik. Wir machen das <b>Kreuzzeichen</b>. Im <b>Kyrie</b> rufen wir: „Herr, erbarme dich.“ Dann folgt ein Gebet."),
        (K.teil_icon("wort", "f2"), "2 · Wortgottesdienst", "Gott spricht", "Am <b>Ambo</b> wird aus der <b>Bibel</b> gelesen. Beim <b>Evangelium</b> stehen alle auf. Dann kommen <b>Predigt</b> und <b>Fürbitten</b>."),
        (K.teil_icon("mahl", "f3"), "3 · Eucharistiefeier", "Wir feiern das Mahl", "Am <b>Altar</b>: Brot und Wein werden gebracht. Im Hochgebet geschieht die <b>Wandlung</b>. Wir beten das Vaterunser und gehen zur <b>Kommunion</b>."),
        (K.teil_icon("sendung", "f4"), "4 · Sendung", "Wir gehen los", "Der Priester gibt den <b>Segen</b>. Dann heißt es: „Gehet hin in Frieden.“ Wir nehmen Gottes Liebe mit in den Alltag.")],
        "Tippe auf jede Karte. Was passiert in jedem Teil?").replace("flipgrid three", "flipgrid four"))
    d.add("Aufgabe 1 · Die Messe-Staffel", '<p class="lead" style="margin-bottom:8px">Bringe den Ablauf der Messe in die richtige Reihenfolge.</p>' + d.seq("staffel", STAFFEL, K.obj("glocke", "gl1"),
        "<b>Super!</b> So läuft jede Messe ab – in jeder katholischen Kirche der Welt."), ab=1)
    d.add("Aufgabe 2 · Wort oder Mahl?", '<p class="lead">Ziehe jede Karte in das richtige Feld.</p>' + d.zones("wm",
        [("w", "Wortgottesdienst", "am Ambo", BLUE), ("m", "Eucharistiefeier", "am Altar", RED)],
        [(x, "w") for x in WORT] + [("Ambo: Lesepult", "w")] + [(x, "m") for x in MAHL] + [("Altar: Tisch des Mahles", "m")], "two",
        "<b>Merke:</b> Erst hören wir Gottes <b>Wort</b>, dann feiern wir das <b>Mahl</b>."), ab=1)
    d.add("Warum feiern wir Messe?", d.story([
        "Am Abend vor seinem Tod feiert Jesus mit seinen Freunden ein Mahl: das <b>Letzte Abendmahl</b>.",
        f'<span class="bq" style="display:block;font-size:21px">{LK22}<cite>Lukas 22,19</cite></span>',
        "Darum feiern Christen bis heute die Messe. Sie erinnern sich an Jesus. Sie glauben: <b>Jesus ist da</b> – im Wort und im Brot."],
        K.A.sv(K.place(K.obj("kelch", "k1"), 40, 50, 150, 180) + K.place(K.obj("hostienschale", "h1"), 210, 70, 150, 160), "0 0 400 300", "kh"),
        "Kelch und Hostienschale"))
    d.add("Aufgabe 3 · Wir antworten", '<p class="lead">In der Messe sprechen alle mit. Ziehe die Antworten in die Lücken.</p>' + d.cloze("antw",
        "<br>".join(f"{q} – Alle: „{{{a}}}.“" for q, a in ANTW)).replace('class="cloze"', 'class="cloze" style="line-height:2.05"'), ab=2)
    d.add("Gut zu wissen: Andere Kirchen", d.flips([
        (K.obj("tabernakel", "kt"), "katholisch", "„Messe“", "Wort und Mahl gehören <b>jeden Sonntag</b> zusammen. Im <b>Tabernakel</b> wird das heilige Brot aufbewahrt."),
        (K.obj("lektionar", "ev"), "evangelisch", "„Gottesdienst“", "Die <b>Predigt</b> ist besonders wichtig, oft von der <b>Kanzel</b>. Das <b>Abendmahl</b> feiern viele Gemeinden nicht jeden Sonntag."),
        (K.obj("weihrauch", "or"), "orthodox", "„Göttliche Liturgie“", "Eine Bilderwand, die <b>Ikonostase</b>, steht vor dem Altarraum. Es wird viel <b>gesungen</b> und Weihrauch verwendet.")],
        "Tippe auf jede Karte. Christen feiern Gottesdienst verschieden – aber alle hören auf Gottes Wort."))
    d.add("Das Wichtigste", d.heft("<u>Wortgottesdienst</u>", ["Ort: <b>Ambo</b>", "<b>Lesung</b> und <b>Evangelium</b>", "<b>Predigt</b>", "<b>Fürbitten</b>"],
        K.obj("altar", "ha"), "<u>Eucharistiefeier</u>", ["Ort: <b>Altar</b>", "<b>Gabenbereitung</b>: Brot und Wein", "<b>Wandlung</b>", "<b>Kommunion</b>"],
        f"Die Messe hat vier Teile: Eröffnung – Wortgottesdienst – Eucharistiefeier – Sendung. Jesus sagt: {MT18} (Mt 18,20)"))
    d.add("Exit-Quiz: Was weißt du jetzt?", d.exit([
        ("Was heißt Eucharistie?", ["Danksagung", "Lied", "Kirche"], 0),
        ("Wo wird aus der Bibel gelesen?", ["am Altar", "am Ambo", "an der Orgel"], 1),
        ("Was kommt zuerst?", ["Kommunion", "Evangelium", "Wandlung"], 1),
        ("Bei welchem Teil stehen alle auf?", ["beim Evangelium", "bei der Lesung", "bei der Predigt"], 0),
        ("Woran erinnert die Eucharistiefeier?", ["an die Geburt Jesu", "an das Letzte Abendmahl", "an die Taufe Jesu"], 1),
        ("Was antworten alle auf „Der Leib Christi“?", ["Amen", "Danke", "Halleluja"], 0)]))
    return d


def sheets(outdir):
    S = K
    shuffled = [STAFFEL[i] for i in (4, 1, 7, 2, 6, 0, 5, 3)]
    cards = "".join(f'<div class="card"><span class="sq"></span>{t}</div>' for t in shuffled)
    ab1 = S.page("Arbeitsblatt 1 · Die heilige Messe", "So ist die Messe aufgebaut", 
        S.task(1, "Messe-Staffel: Nummeriere die Karten von 1 bis 8 in der richtigen Reihenfolge.",
               f'<div class="cards" style="grid-template-columns:1fr 1fr">{cards}</div>') +
        S.task(2, "Wort oder Mahl? Schreibe jedes Wort aus dem Wortspeicher in die richtige Spalte.",
               S.ws(["Kommunion", "Lesung", "Wandlung", "Predigt", "Vaterunser", "Fürbitten", "Gabenbereitung", "Evangelium"]) +
               '<table class="t"><tr><th style="width:50%">Wortgottesdienst (am Ambo)</th><th>Eucharistiefeier (am Altar)</th></tr>'
               '<tr><td style="height:46mm" class="dots"></td><td class="dots"></td></tr></table>') +
        S.task(3, "Ergänze: Wo passiert es?",
               '<div class="row" style="align-items:center"><div class="pic" style="flex:.35;height:34mm">' + K.obj("ambo", "p1") + '</div>'
               '<div style="flex:1.2">Am <span class="gap">&nbsp;</span> wird aus der Bibel gelesen.</div>'
               '<div class="pic" style="flex:.35;height:34mm">' + K.obj("altar", "p2") + '</div>'
               '<div style="flex:1.2">Am <span class="gap">&nbsp;</span> feiern wir das Mahl mit Jesus.</div></div>'),
        K.obj("kreuz", "hd1"), foot="Klasse 6 · Die heilige Messe")
    antw = "".join(f'<p style="margin:0 0 3.2mm">{q}<br>Alle: „<span class="gap" style="min-width:62mm">&nbsp;</span>.“</p>' for q, a in ANTW)
    gegen = [("kelch", "Kelch"), ("hostienschale", "Hostienschale"), ("lektionar", "Lektionar"), ("ambo", "Ambo"), ("altar", "Altar")]
    gg = "".join(f'<div style="text-align:center"><div class="pic" style="height:27mm">{K.obj(k, "g" + k)}</div><span class="gap" style="min-width:28mm;margin-top:2mm">&nbsp;</span></div>' for k, _ in gegen)
    ab2 = S.page("Arbeitsblatt 2 · Die heilige Messe", "Wir antworten in der Messe",
        S.task(1, "In der Messe sprechen alle mit. Ergänze die Antworten.",
               S.ws(["Amen", "Dank sei Gott", "Und mit deinem Geiste", "Dank sei Gott, dem Herrn", "Lob sei dir, Christus"]) + antw) +
        S.task(2, "Wie heißen die Gegenstände? Schreibe den Namen darunter.",
               S.ws(["Altar", "Ambo", "Kelch", "Lektionar", "Hostienschale"]) + f'<div class="row">{gg}</div>') +
        S.task(3, "Jesus sagt beim Letzten Abendmahl: „Tut dies zu meinem Gedächtnis!“ (Lk 22,19). Warum feiern Christen Messe? Schreibe einen Satz.",
               '<p class="small" style="margin:0 0 2mm">Satzanfang: <i>Christen feiern Messe, weil …</i></p>' + S.dots(24), opt="(für Profis)"),
        K.obj("kelch", "hd2"), foot="Klasse 6 · Die heilige Messe")
    los = S.page("Lösungsblatt · nur für die Lehrkraft", "Die heilige Messe – Lösungen",
        "<h2>AB 1</h2>" + "<p><b>Aufgabe 1:</b> " + " → ".join(f"{i+1}. {t}" for i, t in enumerate(STAFFEL)) + "</p>"
        "<p>Auf dem Blatt (zeilenweise von links nach rechts): " + ", ".join(str(STAFFEL.index(t) + 1) for t in shuffled) + "</p>"
        "<p><b>Aufgabe 2:</b> Wortgottesdienst: " + ", ".join(WORT) + " · Eucharistiefeier: " + ", ".join(MAHL) + "</p>"
        "<p><b>Aufgabe 3:</b> Am <b>Ambo</b> wird aus der Bibel gelesen. Am <b>Altar</b> feiern wir das Mahl mit Jesus.</p>"
        "<h2>AB 2</h2><p><b>Aufgabe 1:</b></p><ul>" + "".join(f"<li>{q} – <span class='sol'>{a}.</span></li>" for q, a in ANTW) + "</ul>"
        "<p><b>Aufgabe 2:</b> von links: Kelch – Hostienschale – Lektionar – Ambo – Altar</p>"
        "<p><b>Aufgabe 3 (Beispiel):</b> Christen feiern Messe, weil Jesus beim Letzten Abendmahl gesagt hat: „Tut dies zu meinem Gedächtnis!“ "
        "Sie erinnern sich an ihn und glauben, dass er da ist. (Jede sinnvolle Begründung zählt.)</p>"
        '<h2>Hefteintrag (Folie 9)</h2><div class="merke"><b>Die Messe hat vier Teile:</b> Eröffnung – Wortgottesdienst (am Ambo: Lesung, Evangelium, Predigt, Fürbitten) – '
        'Eucharistiefeier (am Altar: Gabenbereitung, Wandlung, Kommunion) – Sendung (Segen). <br>Jesus sagt: ' + MT18 + ' (Mt 18,20)</div>'
        '<p class="small" style="margin-top:3mm">Bibelzitate nach der Einheitsübersetzung 2016 (geprüft auf bibleserver.com). Liturgische Antworten nach dem Gotteslob.</p>',
        K.obj("kreuz", "hd3"), name=False, foot="Klasse 6 · Lösungen")
    rows = [("5'", "Übergang nach der Probe", "Probe einsammeln; Mikropause: Fenster auf, aufstehen, strecken, Wasser. iPads holen.", "Plenum", "–"),
            ("5'", "Aktivierung", "Folie 2: Bei welchem Gottesdienst warst du schon? (freiwillig, ohne Bewertung). „Eucharistie heißt Danksagung“.", "EA am iPad", "Präsentation F. 1–2"),
            ("12'", "Baustein: Messe I + II (Überblick)", "Folie 3: vier Teile per Flip-Karten. Folie 4: Messe-Staffel am iPad. Dann AB 1, Aufg. 1–3. Folie 5: Wort oder Mahl.", "EA / PA", "F. 3–5, AB 1"),
            ("10'", "Baustein: Abendmahl und Antworten", "Folie 6: Lk 22,19 lesen – warum feiern wir Messe? Folie 7 + AB 2, Aufg. 1–2 (Antworten, Gegenstände). Schnelle: Folie 8 (Konfessionen), AB 2 Aufg. 3.", "EA / PA", "F. 6–8, AB 2"),
            ("8'", "Sicherung", "Folie 9 als Hefteintrag besprechen (kurz abschreiben oder AB einkleben). Exit-Quiz Folie 10, Punktestand nennen.", "Plenum / EA", "F. 9–10"),
            ("5'", "Schlussritual", "Benedicamus Domino – Deo gratias; Material ordnen.", "Plenum", "–")]
    tbl = '<table class="t vp"><tr><th>Zeit</th><th>Phase</th><th>Inhalt / Impuls</th><th>Sozialform</th><th>Material</th></tr>' + "".join(
        f"<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d_}</td><td>{e}</td></tr>" for a, b, c, d_, e in rows) + "</table>"
    vp = S.page("Verlaufsplan · Do 10.12.2026 · 7./8. Stunde (2. Hälfte, 45 Min.)", "Die heilige Messe – Wort und Mahl",
        '<p class="small"><b>Einordnung:</b> Sequenz 2 (LB 4) „Kirchenjahr, Advent und katholischer Gottesdienst“. Laut Jahresplanung 10.12.: Messe I (Eröffnung/Wortgottesdienst) + Messe II (Eucharistie/Sendung). '
        'Erste Hälfte: Großprobe. Darum beide Bausteine <b>kompakt in 45 Min.</b>; Ritual zu Beginn entfällt (war vor der Probe). „Maria sagt Ja“ (Lk 1) rückt auf den 17.12. (mit Weihnachten nach Lukas).</p>'
        '<p class="small"><b>Ziel / KE:</b> Die Schülerinnen und Schüler ordnen die vier Teile der Messe, unterscheiden Wortgottesdienst (Ambo) und Eucharistiefeier (Altar) '
        'und erklären mit Lk 22,19, warum Christen Messe feiern (LB 4 / KE 4: Eucharistie als Zeichen der Gegenwart Christi kennenlernen).</p>' + tbl +
        '<h3>Theologische Hinweise</h3><ul class="small" style="margin:0 0 2mm;padding-left:5mm">'
        '<li>Wortgottesdienst und Eucharistiefeier bilden „einen einzigen Kultakt“ (SC 56); Christus ist gegenwärtig im Wort und in besonderer Weise unter den eucharistischen Gestalten (SC 7; KKK 1346, 1373–1374).</li>'
        '<li>„Eucharistie“ = Danksagung (griech. eucharistía); Bezug zum Letzten Abendmahl (Lk 22,19 EÜ 2016). Im Advent entfällt das Gloria.</li>'
        '<li>Konfessionen ohne Wertung: evangelisch „Gottesdienst“ mit Kanzel, Abendmahl; orthodox „Göttliche Liturgie“ mit Ikonostase.</li></ul>'
        '<h3>Didaktische Hinweise</h3><ul class="small" style="margin:0;padding-left:5mm">'
        '<li>Nach der Probe ist die Klasse unruhig: kurze Phasen, sofort aktiv am iPad, nur eine kurze Schreibaufgabe (AB 2/3, freiwillig für Profis).</li>'
        '<li>Teilnahme an der Messe wird nicht bewertet; die Einstiegsfrage ist freiwillig. Bei Zeitnot: Folie 8 und AB 2 Aufg. 3 streichen, AB 2 als Hausaufgabe.</li>'
        '<li>Vorbereitung auf den Adventsgottesdienst am 17.12.: Antworten (AB 2) dort wiedererkennen lassen.</li></ul>',
        K.obj("altar", "hd4"), name=False, foot="Klasse 6 · Verlaufsplan")
    os.makedirs(outdir, exist_ok=True)
    out = {}
    for fn, pages in [("AB1_Messe_Aufbau", [ab1]), ("AB2_Messe_Antworten", [ab2]), ("Loesung_Messe_Kl6", [los]), ("Verlaufsplan_Messe_Kl6_10-12", [vp])]:
        p = os.path.join(outdir, fn + ".pdf"); K.pdf(K.doc(pages, fn), p); out[fn] = p
    return out


if __name__ == "__main__":
    d = deck(); os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(d.html())
    print(len(d.slides), "Folien, max", d.mx)
    if len(sys.argv) > 1:
        print(sheets(sys.argv[1]))
