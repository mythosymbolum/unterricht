"""GAMS Kl. 10 · Religionskritik – Version 2 (Rückmeldung Lehrkraft 09.12.2026):
Die Klasse schreibt kaum auf Papier. Statt M1/AB 1–3 gibt es nur EINE Mindmap (A4 quer), die beim Lernweg
Feld für Feld gefüllt wird (gelbe Schilder „Mindmap · Feld N“) und als Hefteintrag mit nach Hause geht.
Neu: Lehrkraft-Folien für Einstieg (Impulsfrage) und Debatte am Ende.
Aufruf: python3 _tools/build_kl10_religionskritik_v2.py [outdir_für_pdfs]
Schreibt: gams/kl10-religionskritik/index.html (Lernweg, angepasst) und gams/kl10-religionskritik/lehrkraft/index.html"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import kit as K
import build_kl10_religionskritik as RK
from kit import A, INK, RED, GOLD, BLUE, GREEN, VIOLET, WOOD, STONE, fig
from qr import qr_svg

URL = "https://mythosymbolum.github.io/unterricht/gams/kl10-religionskritik/"
OUT = os.path.join(ROOT, "gams", "kl10-religionskritik")


def badge(t):
    return f'<div class="abbadge"><span>{t}</span></div>'


# ------------------------------------------------------------------ Lernweg (Schüler), angepasst
def lernweg():
    d = RK.deck()
    s = d.slides

    def rep(i, a, b):
        assert a in s[i - 1], (i, a)
        s[i - 1] = s[i - 1].replace(a, b)
    rep(1, 'Gelbes Schild <span class="mini y">Arbeitsblatt</span>: Weiter auf Papier.',
        'Gelbes Schild <span class="mini y">Mindmap</span>: Trage jetzt das Feld in deine Mindmap ein.')
    rep(3, " (Ausführlicher: M1 auf Papier.)", "")
    rep(4, badge("Arbeitsblatt 1"), badge("Mindmap · Felder 1–3"))
    rep(5, "Diese Zitate stehen auch auf M1 – mit Buchtitel und Jahr.", "Feuerbach 1841 · Marx 1844 · Freud 1927.")
    rep(6, badge("Arbeitsblatt 1"), "")
    rep(8, badge("Arbeitsblatt 2"), badge("Mindmap · Feld 4"))
    s[8] = s[8].replace("</section>", badge("Mindmap · Felder 5 und 6") + "</section>")
    rep(10, badge("Arbeitsblatt 3"), badge("Mindmap · Feld 7"))
    rep(11, " (Planung auf AB 3)", "")
    rep(12, '<span class="no">12</span>Hefteintrag</div>', '<span class="no">12</span>Vergleiche mit deiner Mindmap</div>')
    return d


# ------------------------------------------------------------------ Lehrkraft-Folien
def sv(inner, u):
    return A.sv(inner, "0 0 200 200", u)


def ic_familie(u):
    return sv(fig(70, 186, BLUE, None, .9) + fig(130, 186, RED, None, .75) + fig(100, 190, GOLD, None, .5), u)


def ic_sinn(u):
    return RK.i_pos("ag", u)


def ic_leid(u):
    o = (f'<path d="M40 80 Q40 50 70 52 Q80 28 110 34 Q140 24 150 52 Q180 52 176 80 Z" fill="#c9c3b8"/>'
         f'<path d="M60 100 l-8 22 M90 100 l-8 22 M120 100 l-8 22 M150 100 l-8 22" stroke="{BLUE}" stroke-width="4"/>') + fig(100, 196, STONE, None, .45)
    return sv(o, u)


def ic_wiss(u):
    o = (f'<circle cx="100" cy="96" r="44" fill="#e7f0f8"/><ellipse cx="100" cy="96" rx="78" ry="20" fill="none" stroke="{GOLD}" stroke-width="5"/>'
         f'<circle cx="60" cy="40" r="5" fill="{INK}"/><circle cx="160" cy="160" r="4" fill="{INK}"/><circle cx="40" cy="150" r="3" fill="{INK}"/>')
    return sv(o, u)


def lehrkraft():
    d = K.LDeck("kl10-religionskritik-lk", "Religionskritik – Lehrkraft-Folien", "Religionskritik · Lehrkraft · Kl. 10", gates=False, abgabe=None)
    # 1 Impulsfrage
    d.add("Einstieg", '<div class="title-wrap"><div class="title-l"><div class="kicker">Religion · Klasse 10 · Einstieg</div>'
          '<h1>Warum glauben Menschen an Gott?</h1><p class="sub">Was würdest du sagen?</p>'
          '<div class="howto"><b>Und die andere Frage:</b><ol><li>Warum glauben manche Menschen <b>nicht</b> an Gott?</li>'
          '<li>Jede ehrliche Antwort ist hier erlaubt – auch „Ich weiß es nicht“.</li></ol></div></div>'
          f'<div class="title-r">{RK.i_titel("t1")}</div></div>')
    # 2 Gründe für Glauben (Karten zum Aufdecken nach dem Sammeln)
    d.add("Warum glauben Menschen?", d.flips([
        (ic_familie("g1"), "Herkunft", "Familie, Erziehung", "Viele wachsen mit dem Glauben auf: Gebet zu Hause, Taufe, Feste, Gemeinde. Glaube wird weitergegeben – aber muss irgendwann <b>eigener</b> Glaube werden."),
        (K.obj("ewigeslicht", "g2"), "Erfahrung", "Gebet, Natur, Rettung", "Menschen erleben etwas, das sie als Begegnung mit Gott deuten: Staunen über die Natur, ein Gebet, eine Rettung in Not."),
        (ic_sinn("g3"), "Sinnfragen", "Woher? Wozu?", "Woher kommt die Welt? Wozu lebe ich? Was kommt nach dem Tod? Der Glaube gibt darauf eine Antwort."),
        (K.obj("osterkerze", "g4"), "Halt und Trost", "in Angst, Leid, Tod", "Glaube gibt Hoffnung und Kraft, gerade in schweren Zeiten. Manche sagen: Genau deshalb ist er nur ein Wunsch …")],
        "Erst sammeln, dann Karte für Karte aufdecken: Was davon habt ihr genannt?").replace("flipgrid three", "flipgrid four"))
    # 3 Gründe gegen Glauben
    d.add("Warum glauben manche nicht?", d.flips([
        (RK.i_pos("na", "n1"), "Keine Beweise", "„Zeig mir Gott!“", "Gott kann man nicht messen oder sehen. Für manche heißt das: Es gibt ihn nicht – oder man kann es nicht wissen."),
        (ic_leid("n2"), "Leid in der Welt", "Krieg, Krankheit", "Wenn Gott gut und allmächtig ist – warum gibt es so viel Leid? (Diese Frage heißt <b>Theodizee</b>. Sie kommt bald.)"),
        (ic_wiss("n3"), "Wissenschaft", "Urknall, Evolution", "Die Naturwissenschaft erklärt, <i>wie</i> die Welt entstanden ist. Manche meinen: Dann braucht man Gott nicht mehr. (Erinnert euch: „Zwei Fenster“.)"),
        (K.obj("kirchturm", "n4"), "Enttäuschung", "Kirche, Gläubige", "Menschen erleben Christen oder Kirche als unglaubwürdig: Wasser predigen, Wein trinken; Skandale; Druck statt Freiheit.")],
        "Karte für Karte aufdecken. Heute schauen wir uns drei berühmte Kritiker genauer an.").replace("flipgrid three", "flipgrid four"))
    # 4 Überleitung + QR
    left = ('<div class="bq" style="font-size:28px">„Gott hat sich der Mensch nur ausgedacht.“<cite>So oder ähnlich sagen es Feuerbach, Marx und Freud.</cite></div>'
            '<p class="lead" style="font-size:30px;margin:6px 0 12px"><b>Leitfrage: Ist Religion nur Menschenwerk?</b></p>'
            '<div class="howto"><b>So geht es weiter:</b><ol>'
            '<li>Lernweg am iPad (QR-Code) – Schritt für Schritt.</li>'
            '<li>Gelbes Schild <span class="mini y">Mindmap</span>: Feld in die Mindmap eintragen.</li>'
            '<li>Am Ende: <b>Debatte</b> in zwei Teams.</li>'
            '<li>Die Mindmap ist euer Hefteintrag – sie geht mit nach Hause.</li></ol></div>')
    right = f'<div class="qrbox" style="width:400px;height:400px">{qr_svg(URL)}</div><p class="hint" style="margin-top:8px">mythosymbolum.github.io/unterricht<br>→ gams/kl10-religionskritik</p>'
    d.add("Ist Religion nur Menschenwerk?", A.two(left, f'<div style="text-align:center">{right}</div>'))
    # 5 Debatte – Ablauf
    st = [("1", "Meinungslinie", "Stellt euch auf: links „Religion ist nur Menschenwerk“ – rechts „Religion ist mehr als Menschenwerk“. Wer nicht aufstehen will: Zahl 0–10 auf einen Zettel."),
          ("2", "Teams werden gelost", "Team <b style=\"color:#c8553d\">Kritik</b> (Feuerbach, Marx, Freud) gegen Team <b style=\"color:#3d6e9e\">Glaube</b>. Du vertrittst <b>Argumente</b> – nicht dein persönliches Bekenntnis."),
          ("3", "5 Minuten vorbereiten", "Jedes Team sammelt 3 Argumente. Hilfe: Mindmap Felder 5–7 und die Argumente-Waage (Folie 9)."),
          ("4", "Debatte (8 Minuten)", "Abwechselnd: ein Argument – die andere Seite antwortet. Jede und jeder spricht mindestens einmal."),
          ("5", "Noch einmal: Meinungslinie", "Hat sich etwas verschoben? Wer möchte, sagt warum.")]
    body = '<p class="lead">Leitfrage: <b>Ist Religion nur Menschenwerk?</b></p>' + "".join(
        f'<div style="display:flex;gap:14px;align-items:flex-start;background:#fff;border:3px solid #2d2a26;border-radius:14px;box-shadow:4px 4px 0 #2d2a26;padding:8px 14px;margin-bottom:10px">'
        f'<span style="flex:none;width:40px;height:40px;border-radius:50%;background:#ffe9a8;border:3px solid #2d2a26;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:22px">{n}</span>'
        f'<div style="font-size:21px;line-height:1.3"><b>{t}:</b> {x}</div></div>' for n, t, x in st)
    d.add("Debatte", body)
    # 6 Regeln + Satzanfänge + Hilfen
    regeln = ('<div class="bq" style="font-size:21px;border-left-color:#3d6e9e"><b>Regeln</b><br>Ausreden lassen. · Argumente kritisieren, nicht Personen. · '
              'Niemand muss sagen, was er selbst glaubt. · Recht auf „Ich passe“.</div>'
              '<div class="bq" style="font-size:21px"><b>Satzanfänge</b><br>Ich bin der Meinung, dass …, weil … · Ein Beispiel dafür ist … · '
              'Dein Argument beweist nicht, dass … · Da hast du recht, aber … · Ich frage zurück: …</div>')
    hilfe = ('<div class="think"><button class="btn ghost tog">Hilfe Team Kritik</button><div class="hid">'
             'Menschen machen sich Gott nach ihren Wünschen (Feuerbach). · Religion wurde benutzt, um Arme ruhig zu halten (Marx). · '
             'Viele glauben aus Angst oder weil sie Trost brauchen (Freud). · Gott kann man nicht beweisen.</div></div>'
             '<div class="think" style="margin-top:12px"><button class="btn ghost tog">Hilfe Team Glaube</button><div class="hid">'
             'Dass man sich etwas wünscht, beweist nicht, dass es das nicht gibt. · Glaube hat oft gegen Unrecht gekämpft (Propheten, Caritas, Lk 1,52f.). · '
             'Auch Unglaube kann Wunschdenken sein. · Die Kirche sagt selbst: Gläubige können Gott verdecken (GS 19) – Kritik ernst nehmen, Glauben begründen (1 Petr 3,15).</div></div>')
    d.add("Debatte: Regeln und Hilfen", A.two(regeln, hilfe))
    # 7 Abschluss
    d.add("Zum Schluss", '<div class="bq" style="font-size:27px;border-left-color:#e0a526">Religionskritik deckt auf, wo Religion verzerrt oder missbraucht wird. '
          'Sie <b>beweist aber nicht</b>, dass es Gott nicht gibt.<cite>Christen sollen ihren Glauben begründen können (1 Petr 3,15).</cite></div>'
          '<div class="howto" style="font-size:24px"><b>Mindmap · Feld 8:</b><ol><li>Schreibe <b>einen</b> Satz: Ist Religion nur Menschenwerk? Deine Meinung mit einem „weil“.</li>'
          '<li>Die Mindmap kommt ins Heft – sie ist euer Hefteintrag.</li></ol></div>'
          '<p class="hint" style="font-size:20px;margin-top:14px">Ausblick: Warum lässt Gott Leid zu? (Theodizee)</p>'
          '<div style="display:none"><button class="showtotal"></button><div class="totalout"></div></div><style>#score{visibility:hidden}</style>')
    return d


# ------------------------------------------------------------------ Mindmap (der einzige Papier-Teil)
def mindmap(sol):
    def g(w, mm=26):
        return (f'<span class="gap" style="min-width:{mm}mm"><span class="sol">{w}</span></span>' if sol
                else f'<span class="gap" style="min-width:{mm}mm">&nbsp;</span>')

    def ln(txt=""):
        return (f'<div style="border-bottom:1.3px solid #2d2a26;min-height:6.4mm;margin-top:1mm" class="sol">{txt if sol else "&nbsp;"}</div>')
    F = [  # (Nr, Titel, Folie, Farbe, Inhalt)
        (1, "Feuerbach", "Folie 3–4", BLUE, f"Schlüsselwort: {g('Projektion')}<br>Gott ist ein {g('Spiegelbild', 22)} des Menschen.<br>Bild: wie ein {g('Beamer', 20)}"),
        (2, "Marx", "Folie 3–4", RED, f"Schlüsselwort: {g('Opium des Volkes', 30)}<br>Religion {g('vertröstet', 20)} auf den Himmel – das Unrecht bleibt.<br>Bild: wie ein {g('Schmerzmittel', 24)}"),
        (3, "Freud", "Folie 3–4", GREEN, f"Schlüsselwort: {g('Illusion')}<br>Wunsch nach einem beschützenden {g('Vater', 18)}."),
        (4, "Glauben – Nichtglauben", "Folie 7–8", VIOLET,
         f"Theismus: Gott {g('existiert', 18)}<br>Atheismus: {g('kein', 14)} Gott<br>Agnostizismus: man kann es nicht {g('wissen', 16)}<br>Neuer Atheismus: nur {g('Messbares', 20)} zählt"),
        (5, "Da hat die Kritik einen Punkt", "Folie 9", GREEN, "Ein Beispiel:" + ln("Religion wurde missbraucht, um Arme ruhig zu halten.") + ln()),
        (6, "Hier hat die Kritik Grenzen", "Folie 9", RED, f"Ein Wunsch beweist nicht, dass es Gott {g('nicht gibt', 20)}.<br>Noch ein Beispiel:" + ln("Glaube hat oft gegen Unrecht gekämpft (Caritas).")),
        (7, "Antwort des Glaubens", "Folie 10", GOLD, f"GS 19: Auch {g('Gläubige', 20)} können schuld sein, dass Menschen nicht glauben.<br>1 Petr 3,15: den Glauben {g('begründen', 20)} können."),
        (8, "Meine Meinung", "nach der Debatte", INK, "Religion ist (nicht) nur Menschenwerk, weil …" + ln("(eigene, begründete Antwort)") + ln())]
    pos = {1: (0, 0), 2: (1, 0), 3: (2, 0), 4: (2, 1), 5: (2, 2), 6: (1, 2), 7: (0, 2), 8: (0, 1)}
    W, H, gx, gy = 269, 139, 4, 3.5
    cw, ch = (W - 2 * gx) / 3, (H - 2 * gy) / 3
    o = f'<div style="position:relative;height:{H}mm;margin-top:1mm">'
    cxm, cym = W / 2, H / 2
    o += f'<svg style="position:absolute;inset:0;width:100%;height:100%" viewBox="0 0 {W} {H}" preserveAspectRatio="none"><g stroke="#2d2a26" stroke-width=".7" stroke-dasharray="2 1.5">'
    for n, (c, r) in pos.items():
        o += f'<path d="M{cxm} {cym} L{c*(cw+gx)+cw/2:.1f} {r*(ch+gy)+ch/2:.1f}"/>'
    o += "</g></svg>"
    o += (f'<div style="position:absolute;left:{cw+gx+6}mm;top:{ch+gy+5}mm;width:{cw-12}mm;height:{ch-10}mm;border:3px solid #2d2a26;border-radius:50%;'
          'background:#ffe9a8;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font-weight:700;font-size:14pt;line-height:1.15">'
          'Religionskritik<span style="font-size:10.5pt;font-weight:400;margin-top:1mm">Ist Religion nur<br>Menschenwerk?</span></div>')
    for n, t, fol, col, body in F:
        c, r = pos[n]
        o += (f'<div class="box" style="position:absolute;left:{c*(cw+gx):.1f}mm;top:{r*(ch+gy):.1f}mm;width:{cw:.1f}mm;height:{ch:.1f}mm;padding:2mm 3mm;'
              f'border-top:5px solid {col};font-size:9.8pt;line-height:1.55">'
              f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:1mm">'
              f'<b style="font-size:10.8pt"><span style="display:inline-block;width:5.6mm;height:5.6mm;border-radius:50%;background:#ffe9a8;border:1.5px solid #2d2a26;text-align:center;line-height:5.2mm;font-size:9pt;margin-right:1.5mm">{n}</span>{t}</b>'
              f'<span style="font-size:8pt;color:#7a6f62">{fol}</span></div>{body}</div>')
    o += "</div>"
    if not sol:
        o += K.ws(["Projektion", "Spiegelbild", "Beamer", "Schmerzmittel", "Opium des Volkes", "vertröstet", "Illusion", "Vater", "existiert", "kein", "wissen", "Messbares",
                   "nicht gibt", "Gläubige", "begründen"])
    else:
        o += ('<div class="merke small" style="margin-top:2mm">Felder 5, 6 und 8: Beispiele – jede passende, begründete Antwort zählt. '
              'Merksatz: Religionskritik deckt auf, wo Religion verzerrt oder missbraucht wird. Sie beweist aber nicht, dass es Gott nicht gibt (GS 19; 1 Petr 3,15).</div>')
    return o


def verlauf():
    rows = [("5'", "Ankommen", "Ritual. Mindmap (A4 quer) austeilen, iPads bereitlegen.", "Plenum", "Mindmap"),
            ("10'", "Einstieg", "Lehrkraft-Folie 1: Impulsfrage „Warum glauben Menschen an Gott?“ – sammeln, nicht bewerten (Tafel: zwei Spalten „dafür“ / „dagegen“). "
             "Folien 2–3: Karten aufdecken und mit den Antworten vergleichen.", "Plenum", "LK-Folien 1–3, Tafel"),
            ("3'", "Überleitung", "Folie 4: „Gott hat sich der Mensch nur ausgedacht.“ Leitfrage; QR-Code scannen; Mindmap-Schilder erklären.", "Plenum", "LK-Folie 4"),
            ("40'", "Lernweg (Selbstarbeit)", "iPad-Folien 1–14 mit Schleusen. Mindmap Feld für Feld: Felder 1–3 (Folie 4), Feld 4 (Folie 8), Felder 5–6 (Folie 9), Feld 7 (Folie 10). "
             "Stellungnahme (Folie 11) wird nur getippt. Exit-Quiz, Abgabe (Text in EduPage oder QR).", "EA, bei Bedarf PA", "iPad, Mindmap"),
            ("17'", "Debatte", "LK-Folien 5–6: Meinungslinie (Zettel als Alternative) · Teams losen (Kritik / Glaube) · 5' Vorbereitung mit Mindmap 5–7 · 8' Debatte · Meinungslinie erneut.",
             "GA / Plenum", "LK-Folien 5–6"),
            ("5'", "Abschluss", "LK-Folie 7: Merksatz; Mindmap Feld 8 (ein Satz mit „weil“); Mindmap ins Heft.", "EA", "LK-Folie 7"),
            ("10'", "Reserve", "5./6. Stunde. Bei Zeitnot: Stellungnahme (Folie 11) überspringen; Debatte auf eine Runde kürzen; Feld 8 als Hausaufgabe.", "", "")]
    tbl = '<table class="t vp"><tr><th>Zeit</th><th>Phase</th><th>Inhalt / Impuls</th><th>Sozialform</th><th>Material</th></tr>' + "".join(
        f"<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d_}</td><td>{e}</td></tr>" for a, b, c, d_, e in rows) + "</table>"
    return K.page("Verlaufsplan · Do 10.12.2026 · 5./6. Stunde (Version 2)", "Ist Religion nur Menschenwerk? – Religionskritik",
        '<p class="small"><b>Konzept:</b> Die Klasse schreibt auf Papier kaum. Darum gibt es nur <b>ein</b> Blatt: die Mindmap. Sie wird beim Lernweg Feld für Feld gefüllt '
        '(Lückentext mit Wortspeicher, wenige freie Zeilen) und ist der Hefteintrag. Einstieg und Debatte führt die Lehrkraft mit eigenen Folien.</p>'
        '<p class="small"><b>Zentrale Idee:</b> Religionskritik beschreibt oft treffend, wie Religion verzerrt oder missbraucht wird; sie beweist aber nicht, dass Gott nicht existiert. '
        'Für Christen ist sie eine Anfrage, den Glauben ehrlich zu begründen (GS 19–21; KKK 2123–2128; 1 Petr 3,15).</p>'
        '<p class="small"><b>Kompetenzerwartung (LB 2):</b> Grundgedanken von Feuerbach, Marx und Freud <b>erklären</b>; Theismus, Atheismus, Agnostizismus und neuen Atheismus <b>unterscheiden</b>; '
        'Religionskritik <b>beurteilen</b> (berechtigt / Grenze) und in der Debatte <b>Stellung nehmen</b>.</p>' + tbl +
        '<p class="small" style="margin-top:2mm"><b>Sensibel:</b> In der Klasse gibt es offen atheistische und agnostische Schülerinnen und Schüler. Niemand muss sein Bekenntnis offenlegen: '
        'Meinungslinie auch per Zettel; Teams werden gelost, man vertritt Argumente, nicht sich selbst; Recht auf „Ich passe“. Bewertet wird die Begründung, nie die Meinung.</p>',
        RK.i_titel("hv2"), name=False, foot="Klasse 10 · Verlaufsplan (Version 2)")


if __name__ == "__main__":
    d = lernweg(); open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(d.html())
    lk = lehrkraft(); os.makedirs(os.path.join(OUT, "lehrkraft"), exist_ok=True)
    open(os.path.join(OUT, "lehrkraft", "index.html"), "w", encoding="utf-8").write(lk.html())
    print(len(d.slides), "Lernweg-Folien;", len(lk.slides), "Lehrkraft-Folien")
    if len(sys.argv) > 1:
        od = sys.argv[1]; os.makedirs(od, exist_ok=True)
        m0 = K.page("Hefteintrag · Mindmap", "Ist Religion nur Menschenwerk?", mindmap(False), "", land=True, foot="Klasse 10 · Religionskritik · Mindmap")
        m1 = K.page("Hefteintrag · Lösung", "Ist Religion nur Menschenwerk? (Lösung)", mindmap(True), "", name=False, land=True, foot="Klasse 10 · Mindmap (Lösung)")
        K.pdf(K.doc([m0], "Mindmap"), os.path.join(od, "Mindmap_Religionskritik_Kl10.pdf"), landscape=True)
        K.pdf(K.doc([m1], "Mindmap Loesung"), os.path.join(od, "Mindmap_Religionskritik_Kl10_Loesung.pdf"), landscape=True)
        K.pdf(K.doc([verlauf()], "Verlaufsplan"), os.path.join(od, "Verlaufsplan_Religionskritik_Kl10_v2.pdf"))
