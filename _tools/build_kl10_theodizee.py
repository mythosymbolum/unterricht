"""GAMS Kl. 10 · Do 17.12.2026 (5./6. Std., letzte Stunde vor Weihnachten): Theodizee – Warum lässt Gott Leid zu? Ijob, Klage und Hoffnung.
Format wie Religionskritik Version 3 (Rückmeldung Lehrkraft 09.12.): Lernweg mit Schleusen + Abgabe, Hefteintrag 2 Seiten A4 quer mit Leitwörtern,
Musterlösungen zum Abschreiben, sehr einfache Sprache, Lehrkraft-Folien (lehrkraft/).
Aufruf: python3 _tools/build_kl10_theodizee.py [outdir_für_pdfs]
Bibel (EÜ 2016, geprüft auf bibleserver.com am 14.12.2026): Ijob 2,13; 30,20; 38,4; 42,5; 42,7; Ps 13,2–6; Ps 22,2; Mk 15,34; Joh 9,2–3; Mt 1,23; Offb 21,4; Jes 9,1."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import kit as K
import build_kl10_religionskritik_v3 as V3
import build_kl10_religionskritik_v2 as V2
from kit import A, INK, RED, GOLD, BLUE, GREEN, VIOLET, WOOD, STONE, fig
from qr import qr_svg

SLUG = "kl10-theodizee"; OUT = os.path.join(ROOT, "gams", SLUG)
URL = "https://mythosymbolum.github.io/unterricht/gams/kl10-theodizee/"
badge, tog, mtog, muster, lines, lab, fnum, OVCSS = V3.badge, V3.tog, V3.mtog, V3.muster, V3.lines, V3.lab, V3.fnum, V3.OVCSS

IJOB2 = "„Sie saßen bei ihm auf der Erde sieben Tage und sieben Nächte und keiner sprach ein Wort zu ihm. Denn sie sahen, dass der Schmerz sehr groß war.“"
IJOB30 = "„Ich schreie zu dir und du antwortest mir nicht; ich stehe da, doch du achtest nicht auf mich.“"
IJOB38 = "„Wo warst du, als ich die Erde gegründet? Sag es denn, wenn du Bescheid weißt!“"
IJOB42_5 = "„Vom Hörensagen nur hatte ich von dir gehört, jetzt aber hat mein Auge dich geschaut.“"
IJOB42_7 = "„… ihr habt nicht recht von mir geredet wie mein Knecht Ijob.“"
PS22 = "„Mein Gott, mein Gott, warum hast du mich verlassen, bleibst fern meiner Rettung, den Worten meines Schreiens?“"
JOH9 = "„Weder er noch seine Eltern haben gesündigt …“"
MT1 = "„Immanuel …, das heißt übersetzt: Gott mit uns.“"
OFFB21 = "„Er wird alle Tränen von ihren Augen abwischen: Der Tod wird nicht mehr sein, keine Trauer, keine Klage, keine Mühsal.“"
JES9 = "„Das Volk, das in der Finsternis ging, sah ein helles Licht; über denen, die im Land des Todesschattens wohnten, strahlte ein Licht auf.“"
PS13 = [("Klage", "„Wie lange noch, HERR, vergisst du mich ganz? Wie lange noch verbirgst du dein Angesicht vor mir?“ (V. 2)"),
        ("Bitte", "„Blick doch her, gib mir Antwort, HERR, mein Gott, erleuchte meine Augen …“ (V. 4)"),
        ("Vertrauen", "„Ich aber habe auf deine Güte vertraut, mein Herz soll über deine Hilfe jubeln.“ (V. 6)")]

HILFE = ("<b>Wenn dich das Thema gerade selbst betrifft:</b> Du musst hier nichts Persönliches erzählen. Sprich mit jemandem, dem du vertraust: "
         "Schulsozialarbeit, Lehrkraft, Familie. Kostenlos und anonym: <b>Nummer gegen Kummer 116 111</b> · <b>TelefonSeelsorge 0800 111 0 111</b> (rund um die Uhr).")

# Musterlösungen = Hefteintrag-Lösung
M1 = [("Die Frage", "Wenn Gott allmächtig und gut ist – warum gibt es dann Leid?"),
      ("Theodizee heißt", "Gott „rechtfertigen“: Kann man Gott trotz des Leids verteidigen? (Wort von Leibniz, 1710)")]
M2 = [("Leid durch Menschen", "z. B. Krieg, Mobbing, Gewalt"), ("Leid durch die Natur", "z. B. Erdbeben, Krankheit, Unwetter"),
      ("Erklärungsversuch Freiheit", "Gott hat die Menschen frei geschaffen. Liebe geht nur in Freiheit – darum können Menschen auch Böses tun."),
      ("Grenze", "Das erklärt kein Erdbeben und keine Krankheit.")]
M3 = [("Was passiert?", "Ijob verliert alles. Seine Freunde sagen: Du bist selbst schuld."),
      ("Was sagt Gott?", "Die Freunde haben nicht recht geredet (Ijob 42,7). Leid ist keine Strafe."),
      ("Was lernen wir?", "Ijob darf klagen. Gott gibt keine Erklärung, aber er begegnet Ijob (Ijob 42,5).")]
M4 = [("Klage ist ein Gebet", "Man darf Gott fragen: Warum? Wer klagt, hält an Gott fest."),
      ("Beispiel", "Ps 22,2: „Mein Gott, mein Gott, warum hast du mich verlassen?“ – so betet auch Jesus am Kreuz (Mk 15,34)."),
      ("Aufbau Psalm 13", "Klage – Bitte – Vertrauen")]
WEGE = [("e", "Erklären", "Warum?", BLUE, "z. B. Freiheit des Menschen – aber nie eine vollständige Antwort"),
        ("p", "Protest / Klage", "Warum, Gott?", RED, "Ijob, Psalm 22, Jesus am Kreuz"),
        ("b", "Begleiten", "Ich bin da.", GREEN, "die Freunde Ijobs schweigen 7 Tage; Besuch, Zuhören"),
        ("h", "Hoffen", "Es bleibt nicht so.", GOLD, "Gott wird alle Tränen abwischen (Offb 21,4); Ostern")]
MERKSATZ = ("Auf die Frage nach dem Leid gibt es keine einfache Antwort. Christen glauben: Gott erklärt das Leid nicht – "
            "aber er geht mit hinein: in der Krippe und am Kreuz. Immanuel heißt „Gott mit uns“ (Mt 1,23).")
LENI_M = ("Ich verstehe deine Frage, Leni. Darauf gibt es keine einfache Antwort. Das Erdbeben ist keine Strafe von Gott. "
          "Auch in der Bibel klagt Ijob Gott an – das ist erlaubt. Christen glauben, dass Gott bei den Menschen ist, die leiden. "
          "Wir können helfen, z. B. mit einer Spende.")


def sv(inner, u, vb="0 0 400 300"):
    return A.sv(inner, vb, u)


def i_titel(u):
    o = (f'<rect x="0" y="0" width="400" height="300" fill="#3b3a4a" stroke="none"/>'
         + "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#fff8e1" stroke="none"/>' for x, y in [(40, 40), (90, 70), (330, 50), (370, 110), (250, 30), (150, 30)])
         + '<circle cx="200" cy="140" r="110" fill="#ffe9a8" opacity=".22" stroke="none"/><circle cx="200" cy="140" r="64" fill="#ffe9a8" opacity=".35" stroke="none"/>'
         + f'<path d="M0 262 H400 V300 H0 Z" fill="{STONE}"/>' + K.place(K.obj("osterkerze", u + "k"), 160, 60, 80, 200)
         + fig(80, 262, BLUE, None, .85) + fig(320, 262, VIOLET, None, .85))
    return sv(o, u)


def i_ijob(u):
    o = (f'<rect x="0" y="0" width="400" height="300" fill="#f7efe0" stroke="none"/><path d="M0 240 H400 V300 H0 Z" fill="#d8c8a8"/>'
         f'<path d="M60 70 Q60 40 95 42 Q108 18 140 26 Q172 16 182 44 Q214 44 210 70 Z" fill="#c9c3b8"/>'
         f'<path d="M80 86 l-8 20 M110 86 l-8 20 M140 86 l-8 20 M170 86 l-8 20" stroke="{BLUE}" stroke-width="4"/>'
         + fig(200, 250, STONE, None, .9) + fig(110, 252, GREEN, None, .75) + fig(290, 252, RED, None, .75) + fig(355, 252, GOLD, None, .75))
    return sv(o, u)


def i_krippe(u):
    o = (f'<rect x="0" y="0" width="400" height="300" fill="#f7efe0" stroke="none"/>'
         f'<path d="M70 250 V130 L200 60 L330 130 V250" fill="{LIGHT}" stroke="{INK}" stroke-width="4"/>'
         f'<path d="M150 250 L170 200 H230 L250 250 Z" fill="{WOOD}"/><ellipse cx="200" cy="198" rx="34" ry="12" fill="#f3d28a"/>'
         f'<circle cx="200" cy="186" r="11" fill="#f6dcc0"/>' + K.star(200, 32, 16) + fig(120, 250, BLUE, "#e7f0f8", .8) + fig(285, 250, WOOD, None, .85)
         + f'<path d="M0 250 H400 V300 H0 Z" fill="{STONE}"/>')
    return sv(o, u)


LIGHT = "#efe2c8"


def lernweg():
    d = K.LDeck(SLUG, "Warum lässt Gott das zu?", "Theodizee · Religion Kl. 10", gates=True, abgabe=True,
                total_text="Zum Schluss: Weiter zur Abgabe (nächste Folie).")
    d.add("Warum lässt Gott das zu?", d.titel("Religion · Klasse 10 · Lernweg", '<span style="font-size:.78em">Warum lässt Gott<br>das zu?</span>', "Theodizee: Ijob, Klage und Hoffnung ohne einfache Antwort",
        i_titel("t"), ["Arbeite Schritt für Schritt. Manche Folien öffnen sich erst, wenn die Aufgabe erledigt ist.",
                       'Gelbes Schild <span class="mini y">Hefteintrag</span>: Schreibe jetzt in deinen Hefteintrag.',
                       "Keine Idee? Tippe auf <b>Musterlösung</b> – und schreibe sie ab.",
                       "Du musst nichts Persönliches erzählen. Bewertet wird deine <b>Begründung</b>."], name=True) + OVCSS)
    # 2 Einstieg: fiktiver Chat
    d.add("Einstieg: Leni fragt", d.chat([
        ("Leni", "Hast du die Nachrichten gesehen? Schon wieder ein Erdbeben, tausende Menschen tot, auch Kinder.", False),
        ("Leni", "Ich verstehe das nicht. Wenn Gott gut ist und alles kann – warum lässt er so etwas zu?", False)])
        + '<p class="lead" style="margin-top:6px">Was denkst du spontan? Tippe an, was am ehesten passt. (Keine Bewertung.)</p>'
        + d.picks("", ["Vielleicht gibt es Gott gar nicht.", "Gott hat damit nichts zu tun.", "Gott hat einen Plan, den wir nicht verstehen.", "Ich weiß es nicht.", "Ich wäre wütend auf Gott."], None, True).replace('<p class="lead"></p>', "")
        + tog("Darum geht es heute", "Lenis Frage ist uralt. Sie hat einen Namen: <b>Theodizee</b>. Heute schaust du, wie Menschen in der Bibel mit Leid umgehen. Am Ende antwortest du Leni.")
        + f'<p class="hint" style="font-size:16px;margin-top:10px">{HILFE}</p>')
    # 3 Die Frage
    three = "".join(
        f'<div style="flex:1;background:#fff;border:3px solid #2d2a26;border-top:10px solid {c};border-radius:14px;box-shadow:4px 4px 0 #2d2a26;padding:12px 14px;text-align:center;font-size:22px">'
        f'<b style="font-size:26px">{n}</b><br>{t}</div>' for n, t, c in [("1", "Gott ist <b>allmächtig</b>.<br>Er kann alles.", BLUE), ("2", "Gott ist <b>gut</b>.<br>Er liebt die Menschen.", GREEN),
                                                                           ("3", "Es gibt <b>Leid</b>.<br>Menschen leiden schrecklich.", RED)])
    d.add("Die Theodizee-Frage", '<p class="lead">Christen glauben Satz 1 und Satz 2. Und alle sehen Satz 3. Passt das zusammen?</p>'
          f'<div style="display:flex;gap:18px;margin-bottom:12px">{three}</div>'
          '<p style="font-size:21px;margin:0 0 6px">Die Frage ist uralt: Schon dem griechischen Denker Epikur wird sie zugeschrieben. Der Philosoph <b>Leibniz</b> gab ihr 1710 den Namen '
          '<b>Theodizee</b> (griech. <i>theos</i> = Gott, <i>dike</i> = Gerechtigkeit): Kann man Gott trotz des Leids <b>rechtfertigen</b>?</p>'
          + d.mc("frage", [("Was fragt die Theodizee?", ["Wie kann ein guter, allmächtiger Gott Leid zulassen?", "Wann wurde die Welt erschaffen?", "Wer hat die Bibel geschrieben?"], 0)], 1)
          + mtog(muster(M1)), gate=True)
    d.slides[-1] = d.slides[-1].replace("</section>", badge("Hefteintrag · Feld 1") + "</section>")
    # 4 Zwei Arten von Leid
    d.add("Aufgabe 1 · Zwei Arten von Leid", '<p class="lead">Woher kommt das Leid? Ziehe jede Karte in das richtige Feld.</p>' + d.zones("arten",
        [("m", "Leid durch Menschen", "Menschen tun Böses", RED), ("n", "Leid durch die Natur", "niemand ist schuld", BLUE)],
        [("Krieg", "m"), ("Mobbing", "m"), ("Diebstahl", "m"), ("Gewalt", "m"), ("Erdbeben", "n"), ("Krebs-Erkrankung", "n"), ("Tsunami", "n"), ("Blitzschlag", "n")], "two",
        "<b>Ein Erklärungsversuch:</b> Gott hat die Menschen <b>frei</b> geschaffen. Liebe geht nur in Freiheit – darum können Menschen auch Böses tun. "
        "<b>Aber:</b> Das erklärt kein Erdbeben und keine Krankheit.") + mtog(muster(M2)), gate=True)
    d.slides[-1] = d.slides[-1].replace("</section>", badge("Hefteintrag · Feld 2") + "</section>")
    # 5 Ijob – Geschichte
    left = ('<p style="font-size:20px;margin:0 0 6px"><b>Ijob</b> ist reich, gesund und glaubt an Gott. Dann verliert er alles: seine Tiere, sein Haus, seine Kinder, seine Gesundheit.</p>'
            f'<div class="bq" style="font-size:18px;padding:8px 14px">Drei Freunde kommen. {IJOB2}<cite>Ijob 2,13</cite></div>'
            '<p style="font-size:20px;margin:0 0 6px">Dann reden sie doch – und sagen: <b>„Du bist selbst schuld. Gott bestraft dich.“</b> Ijob wehrt sich und klagt Gott an:</p>'
            f'<div class="bq" style="font-size:18px;padding:8px 14px;margin:0">{IJOB30}<cite>Ijob 30,20</cite></div>')
    right = (f'<div class="pic" style="height:200px;margin-bottom:8px">{i_ijob("ij")}</div>'
             + d.mc("ijob1", [("Was machen die Freunde zuerst richtig?", ["Sie sitzen still bei Ijob.", "Sie erklären ihm alles.", "Sie gehen schnell wieder."], 0),
                              ("Was sagen die Freunde später?", ["Ijob ist selbst schuld.", "Gott gibt es nicht.", "Alles wird gut."], 0)], 1))
    d.add("Ijob: Ein Mann verliert alles", A.two(left, right, "0.85"), gate=True)
    # 6 Ijob – Gottes Antwort
    left = ('<p style="font-size:20px;margin:0 0 6px">Am Ende antwortet Gott. Er erklärt das Leid <b>nicht</b>. Er zeigt Ijob, wie groß und geheimnisvoll die Schöpfung ist:</p>'
            f'<div class="bq" style="font-size:18px;padding:8px 14px">{IJOB38}<cite>Ijob 38,4</cite></div>'
            f'<p style="font-size:20px;margin:0 0 6px">Ijob findet Frieden – nicht durch eine Erklärung, sondern durch die <b>Begegnung</b> mit Gott:</p>'
            f'<div class="bq" style="font-size:18px;padding:8px 14px">{IJOB42_5}<cite>Ijob 42,5</cite></div>'
            f'<p style="font-size:20px;margin:0">Und zu den Freunden sagt Gott: {IJOB42_7} <span style="font-size:16px">(Ijob 42,7)</span></p>')
    right = (d.mc("ijob2", [("Wer hat nach Gottes Urteil „recht geredet“?", ["Ijob, der klagt", "die Freunde, die sagen: Du bist schuld", "niemand"], 0),
                            ("Ist Leid eine Strafe Gottes?", ["Nein – das sagt Gott im Ijobbuch, und das sagt auch Jesus (Joh 9,3).", "Ja, immer.", "Nur bei Erwachsenen."], 0)], 1)
             + f'<p class="hint" style="font-size:17px;margin-top:8px">Jesus über einen blind geborenen Mann: {JOH9} (Joh 9,3)</p>' + mtog(muster(M3)))
    d.add("Ijob: Gott antwortet anders", A.two(left, right, "0.8"), gate=True)
    d.slides[-1] = d.slides[-1].replace("</section>", badge("Hefteintrag · Feld 3") + "</section>")
    # 7 Was hilft?
    d.add("Aufgabe 2 · Was hilft – was verletzt?", '<p class="lead">Jemand leidet sehr. Welche Sätze helfen? Welche verletzen – wie die Worte der Freunde Ijobs?</p>' + d.zones("hilft",
        [("h", "hilft", "tröstet, begleitet", GREEN), ("v", "verletzt", "urteilt, vertröstet", RED)],
        [("„Ich bin da.“", "h"), ("„Ich weiß auch keine Antwort. Aber ich bleibe bei dir.“", "h"), ("Einfach zuhören", "h"), ("„Willst du darüber reden?“", "h"),
         ("„Das ist die Strafe Gottes.“", "v"), ("„Andere haben es noch schlimmer.“", "v"), ("„Du musst nur fester glauben.“", "v"), ("„Stell dich nicht so an.“", "v")], "two",
        "Die Freunde Ijobs waren am stärksten, als sie <b>geschwiegen</b> haben. Begleiten ist oft wichtiger als erklären."), gate=True)
    # 8 Klage ist erlaubt
    top = ('<div style="display:flex;gap:18px;align-items:flex-start;margin-bottom:6px">'
           f'<div class="bq" style="flex:1;font-size:19px;padding:8px 14px;margin:0">{PS22}<cite>Psalm 22,2</cite></div>'
           '<p style="flex:1;font-size:19px;margin:0">In der Bibel dürfen Menschen Gott anklagen. Diese Gebete heißen <b>Klagepsalmen</b>. '
           'Psalm 22 betet <b>Jesus am Kreuz</b>: „Eloï, Eloï, lema sabachtani?“ (Mk 15,34). Wer klagt, redet <b>mit</b> Gott – er hält an ihm fest.</p></div>')
    body = (top + '<p class="lead" style="margin:4px 0 6px">Psalm 13 hat drei Teile: Klage – Bitte – Vertrauen. Bringe sie in die richtige Reihenfolge.</p>'
            + d.seq("ps13", [t for _, t in PS13], "") + mtog(muster(M4)))
    d.add("Aufgabe 3 · Klagen ist erlaubt", body, gate=True)
    d.slides[-1] = d.slides[-1].replace("</section>", badge("Hefteintrag · Feld 4") + "</section>")
    # 9 Vier Wege
    d.add("Aufgabe 4 · Vier Wege mit Leid umzugehen", '<p class="lead">Christen gehen auf vier Wegen mit Leid um. Ziehe jede Karte zum passenden Weg.</p>' + d.zones("wege",
        [(k, t, s, c) for k, t, s, c, _ in WEGE],
        [("Gott hat die Menschen frei geschaffen.", "e"), ("Liebe braucht Freiheit.", "e"),
         ("Ijob schreit: „Warum?“", "p"), ("„Mein Gott, warum hast du mich verlassen?“ (Ps 22,2)", "p"),
         ("Die Freunde sitzen sieben Tage still bei Ijob.", "b"), ("Eine Seelsorgerin besucht Kranke im Krankenhaus.", "b"),
         ("„Er wird alle Tränen abwischen“ (Offb 21,4)", "h"), ("Nach Karfreitag kommt Ostern.", "h")], "four",
        "Keiner der vier Wege ist eine fertige Lösung. Aber zusammen helfen sie, mit Leid zu leben.")
        + mtog(muster([(t, x) for _, t, _, _, x in WEGE])), gate=True)
    d.slides[-1] = d.slides[-1].replace("</section>", badge("Hefteintrag · Feld 5") + "</section>")
    # 10 Weihnachten
    left = ('<p style="font-size:21px;margin:0 0 6px">Bald ist Weihnachten. Christen feiern: Gott wird <b>Mensch</b>. Jesus kommt nicht in einen Palast, sondern in einen <b>Stall</b>. '
            'Bald muss die Familie nach Ägypten <b>fliehen</b> (Mt 2,13–15). Am Ende stirbt Jesus am Kreuz.</p>'
            f'<div class="bq" style="font-size:20px;padding:8px 14px">{MT1}<cite>Matthäus 1,23</cite></div>'
            '<p style="font-size:21px;margin:0">Gott erklärt das Leid nicht. Aber er bleibt nicht im Himmel – er geht <b>mit hinein</b>.</p>')
    right = (f'<div class="pic" style="height:210px;margin-bottom:8px">{i_krippe("kr")}</div>'
             + d.mc("weih", [("Was bedeutet „Immanuel“?", ["Gott mit uns", "Gott ist fern", "König der Welt"], 0)], 1) + mtog(MERKSATZ))
    d.add("Weihnachten: Gott kommt ins Dunkel", A.two(left, right, "0.85"), gate=True)
    d.slides[-1] = d.slides[-1].replace("</section>", badge("Hefteintrag · Feld 6: Merksatz") + "</section>")
    # 11 Antwort an Leni
    d.add("Aufgabe 5 · Antwort an Leni", d.chat([("Leni", "Wenn Gott gut ist und alles kann – warum lässt er so etwas zu?", False)]) + d.write(
        "leni", "Aufgabe 5: Antwort an Leni", "Schreibe Leni eine Antwort (3–5 Sätze). Nutze mindestens <b>einen</b> der vier Wege oder Ijob. Du musst nicht deinen eigenen Glauben erzählen.",
        f"<b>Beispiel:</b> {LENI_M}", 5, 80, ["Ich verstehe deine Frage, weil …", "In der Bibel …", "Christen glauben …", "Ich finde …"]), gate=True)
    # 12 Exit
    d.add("Exit-Quiz", d.exit([
        ("Was heißt Theodizee?", ["Gott trotz des Leids rechtfertigen", "Lehre von der Schöpfung", "ein Gebet im Advent"], 0),
        ("Welches Leid kommt durch die Natur?", ["Erdbeben", "Mobbing", "Krieg"], 0),
        ("Was sagt Gott über die Freunde Ijobs?", ["Sie haben nicht recht geredet.", "Sie hatten in allem recht.", "Gar nichts."], 0),
        ("Darf man Gott anklagen?", ["Ja, die Bibel kennt Klagepsalmen (z. B. Ps 22).", "Nein, das ist verboten.", "Nur Priester dürfen das."], 0),
        ("Was bedeutet Weihnachten für die Frage nach dem Leid?", ["Gott geht mit ins Leid hinein: Gott mit uns.", "Das Leid ist vorbei.", "Gott erklärt das Leid genau."], 0)]), gate=True)
    d.add("Abgabe", d.abgabe_slide() + f'<p class="hint" style="font-size:16px;margin-top:14px">{HILFE}</p>')
    return d


# ------------------------------------------------------------------ Hefteintrag (2 Seiten A4 quer)
def heft(sol):
    S = sol

    def fld(n, t, col, sub, rows):
        b = f'<div class="box" style="flex:1;padding:2.5mm 3.5mm;display:flex;flex-direction:column">{fnum(n, t, col, sub)}'
        for label, txt, k in rows:
            b += lab(label + ":") + (lines(k, txt) if S else lines(k))
        return b + "</div>"
    p1 = ('<div style="text-align:center;margin:0 0 2mm"><span style="display:inline-block;border:3px solid #2d2a26;border-radius:50%;background:#ffe9a8;padding:2mm 10mm;font-weight:700;font-size:13pt">'
          'Theodizee: Warum lässt Gott Leid zu?</span></div>'
          '<div style="display:flex;gap:4mm;flex:1">'
          + fld(1, "Die Theodizee-Frage", BLUE, "Folie 3", [(M1[0][0], M1[0][1], 3), (M1[1][0], M1[1][1], 4)])
          + fld(2, "Zwei Arten von Leid", RED, "Folie 4", [(a, b, k) for (a, b), k in zip(M2, [2, 2, 3, 2])])
          + fld(3, "Ijob", GREEN, "Folien 5–6", [(a, b, 3) for a, b in M3]) + "</div>")
    wege = "".join(f'<div class="box" style="padding:2mm 3mm;border-top:5px solid {c}"><b style="font-size:11.5pt">{t}</b> <span style="font-size:8.5pt;color:#7a6f62">„{s}“</span>'
                   + lab("Beispiel:") + (lines(2, x) if S else lines(2)) + "</div>" for _, t, s, c, x in WEGE)
    p2 = ('<div style="display:flex;gap:4mm;flex:1">'
          + '<div style="flex:1;display:flex;flex-direction:column">' + fld(4, "Klagen ist erlaubt", VIOLET, "Folie 8", [(a, b, k) for (a, b), k in zip(M4, [3, 3, 1])]) + "</div>"
          + f'<div style="flex:1.3;display:flex;flex-direction:column;gap:3mm"><div>{fnum(5, "Vier Wege, mit Leid umzugehen", GOLD, "Folie 9")}'
          f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin-top:2mm">{wege}</div></div>'
          f'<div class="box" style="padding:2mm 3mm;background:#fff8e1">{fnum(6, "Merksatz: Weihnachten – Gott mit uns", INK, "Folie 10")}'
          + (lines(4, MERKSATZ) if S else lines(4)) + "</div></div></div>")
    t = " (Lösung)" if sol else ""
    pg1 = K.page("Hefteintrag · Seite 1", "Warum lässt Gott das zu?" + t, p1, "", name=not sol, land=True, foot="Klasse 10 · Theodizee · Hefteintrag 1/2")
    pg2 = K.page("Hefteintrag · Seite 2", "Klage, Begleitung, Hoffnung" + t, p2, "", name=False, land=True, foot="Klasse 10 · Theodizee · Hefteintrag 2/2")
    return [pg1, pg2]


# ------------------------------------------------------------------ Lehrkraft-Folien
def lehrkraft():
    d = K.LDeck("kl10-theodizee-lk", "Theodizee – Lehrkraft-Folien", "Theodizee · Lehrkraft · Kl. 10", gates=False, abgabe=None)
    d.add("Stummer Impuls", '<div style="display:flex;gap:30px;align-items:center;height:560px"><div style="flex:1.2;height:100%">'
          f'<div class="pic" style="height:100%">{i_titel("lk1")}</div></div><div style="flex:1"><p style="font-size:64px;font-weight:700;margin:0">Warum?</p>'
          '<p class="lead" style="font-size:26px">Erst schweigen und schauen. Dann: Welche Fragen stellen Menschen, wenn etwas Schlimmes passiert?</p>'
          '<p class="hint" style="font-size:20px">Sammeln an der Tafel – Fragen, keine eigenen Erlebnisse.</p></div></div>')
    regeln = [("1", "Niemand muss etwas Persönliches erzählen."), ("2", "Jede Frage ist erlaubt – auch Zweifel und Wut auf Gott."),
              ("3", "Wir lachen niemanden aus. Was hier gesagt wird, bleibt hier."), ("4", "Wem es zu viel wird, darf „Ich passe“ sagen oder kurz rausgehen.")]
    left = ('<p class="lead"><b>Heute: ein schweres Thema.</b> Unsere Regeln:</p>' + "".join(
        f'<div style="display:flex;gap:14px;align-items:center;background:#fff;border:3px solid #2d2a26;border-radius:14px;box-shadow:4px 4px 0 #2d2a26;padding:8px 14px;margin-bottom:10px">'
        f'<span style="flex:none;width:40px;height:40px;border-radius:50%;background:#ffe9a8;border:3px solid #2d2a26;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:22px">{n}</span>'
        f'<div style="font-size:22px">{t}</div></div>' for n, t in regeln)
        + f'<p class="hint" style="font-size:17px">{HILFE}</p>')
    right = f'<div style="text-align:center"><div class="qrbox" style="width:360px;height:360px">{qr_svg(URL)}</div><p class="hint" style="margin-top:8px">Lernweg: gams/kl10-theodizee</p></div>'
    d.add("Regeln und Lernweg", A.two(left, right))
    d.add("Zum Schluss: Licht im Dunkel", '<div style="display:flex;gap:30px;align-items:center"><div style="flex:1">'
          f'<div class="bq" style="font-size:28px">{JES9}<cite>Jesaja 9,1 – Lesung in der Christmette</cite></div>'
          f'<div class="merke" style="font-size:22px"><b>Merke:</b> {MERKSATZ}</div>'
          '<p class="lead" style="font-size:26px;margin-top:18px">Frohe Weihnachten und erholsame Ferien!</p>'
          '<div style="display:none"><button class="showtotal"></button><div class="totalout"></div></div></div>'
          f'<div style="flex:.8"><div class="pic" style="height:420px">{i_krippe("lk3")}</div></div></div>')
    return d


def verlauf():
    rows = [("5'", "Ankommen", "Ritual. Hefteintrag (2 Seiten A4 quer) austeilen, iPads bereit.", "Plenum", "Hefteintrag"),
            ("8'", "Einstieg: stummer Impuls", "LK-Folie 1: Bild, „Warum?“ – schweigen, dann Fragen sammeln (Tafel). Keine persönlichen Berichte einfordern.", "Plenum", "LK-Folie 1"),
            ("4'", "Regeln und Überleitung", "LK-Folie 2: Gesprächsregeln, Hilfe-Hinweis, QR scannen; gelbe Schilder und Musterlösungen erklären.", "Plenum", "LK-Folie 2"),
            ("45'", "Lernweg (Selbstarbeit)", "iPad-Folien 1–13 mit Schleusen. Hefteintrag Feld 1 (Folie 3), 2 (F. 4), 3 (F. 6), 4 (F. 8), 5 (F. 9), 6 Merksatz (F. 10). "
             "Aufgabe 5: Antwort an Leni (einzige längere Schreibphase), Exit-Quiz, Abgabe (Text/QR).", "EA, bei Bedarf PA", "iPad, Hefteintrag"),
            ("10'", "Sicherung", "Tafel: Vier Wege (Erklären – Klage – Begleiten – Hoffen). 2–3 freiwillige Antworten an Leni vorlesen; Rückmeldung nur zur Begründung.", "Plenum", "Tafel"),
            ("5'", "Abschluss", "LK-Folie 3: Jes 9,1, Merksatz, Weihnachtswünsche.", "Plenum", "LK-Folie 3"),
            ("13'", "Reserve", "5./6. Stunde, letzter Tag vor den Ferien. Bei Zeitnot: Folie 7 (Was hilft?) per „Lösung zeigen“ überspringen; Hefteintrag Feld 4–6 mit Musterlösung abschreiben.", "", "")]
    tbl = '<table class="t vp"><tr><th>Zeit</th><th>Phase</th><th>Inhalt / Impuls</th><th>Sozialform</th><th>Material</th></tr>' + "".join(
        f"<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d_}</td><td>{e}</td></tr>" for a, b, c, d_, e in rows) + "</table>"
    return K.page("Verlaufsplan · Do 17.12.2026 · 5./6. Stunde", "Warum lässt Gott das zu? – Theodizee",
        '<p class="small"><b>Einordnung:</b> Seq. 2 (LB 2), laut Jahresplanung 10.12. „Warum lässt Gott Leid zu? / Ijob, Klage und Hoffnung ohne einfache Antwort“; '
        'am 10.12. wurde Religionskritik gehalten. 17.12.: Die 10. Klasse nimmt laut Lehrkraft (14.12.) <b>nicht</b> am Adventsgottesdienst teil (nur 8. Klassen, 3./4. Std.) – reguläre Doppelstunde. '
        'Format wie Religionskritik Version 3: Hefteintrag mit Leitwörtern statt Arbeitsblättern, Musterlösungen zum Abschreiben.</p>'
        '<p class="small"><b>Zentrale Idee:</b> Die Theodizeefrage hat keine glatte Antwort. Die Bibel bietet keine Theorie, sondern Wege: erklären (Freiheit, mit Grenzen), '
        'klagen (Ijob, Ps 22, Jesus am Kreuz), begleiten (Ijobs Freunde schweigen), hoffen (Offb 21,4). Leid ist keine Strafe (Ijob 42,7; Joh 9,3). '
        'Weihnachten: Gott erklärt das Leid nicht, er geht hinein (Immanuel).</p>'
        '<p class="small"><b>Kompetenzerwartung (LB 2 / Jahresplanung):</b> Theodizeefrage an einer fiktionalen Situation <b>formulieren</b>; Leid durch Menschen und durch die Natur <b>unterscheiden</b>; '
        'Ijob und einen Klagepsalm <b>erschließen</b>; Erklärung, Begleitung, Protest und Hoffnung <b>unterscheiden</b>; zu einer Frage <b>Stellung nehmen</b>.</p>' + tbl +
        '<p class="small" style="margin-top:2mm"><b>Schutz (Jahresplanung):</b> nur fiktionale Situationen; keine persönlichen Krisenberichte; Recht auf „Ich passe“; Hilfekarte im Lernweg '
        '(Nummer gegen Kummer 116 111, TelefonSeelsorge 0800 111 0 111, Schulsozialarbeit). Bei akuter Betroffenheit haben Beratung und Schutz Vorrang. Bewertet wird nur die Begründung, nie der Glaube.</p>'
        '<p class="small"><b>Fachbezüge:</b> KKK 309–314 (Vorsehung und das Böse; „keine schnelle Antwort“), 324; Johannes Paul II., <i>Salvifici doloris</i> (1984); '
        'Bibel (EÜ 2016, geprüft bibleserver.com): Ijob 2,13; 30,20; 38,4; 42,5; 42,7; Ps 13; Ps 22,2; Mk 15,34; Joh 9,3; Mt 1,23; Mt 2,13–15; Offb 21,4; Jes 9,1.</p>',
        i_titel("hv"), name=False, foot="Klasse 10 · Verlaufsplan")


if __name__ == "__main__":
    d = lernweg(); os.makedirs(OUT, exist_ok=True); open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(d.html())
    lk = lehrkraft(); os.makedirs(os.path.join(OUT, "lehrkraft"), exist_ok=True)
    open(os.path.join(OUT, "lehrkraft", "index.html"), "w", encoding="utf-8").write(lk.html())
    print(len(d.slides), "Lernweg-Folien;", len(lk.slides), "Lehrkraft-Folien; max", d.mx)
    if len(sys.argv) > 1:
        od = sys.argv[1]; os.makedirs(od, exist_ok=True)
        K.pdf(K.doc(heft(False), "Hefteintrag"), os.path.join(od, "Hefteintrag_Theodizee_Kl10.pdf"), landscape=True)
        K.pdf(K.doc(heft(True), "Hefteintrag Loesung"), os.path.join(od, "Hefteintrag_Theodizee_Kl10_Loesung.pdf"), landscape=True)
        K.pdf(K.doc([verlauf()], "Verlaufsplan"), os.path.join(od, "Verlaufsplan_Theodizee_Kl10_17-12.pdf"))
