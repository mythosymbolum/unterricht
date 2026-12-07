"""GAMS Kl. 10 (M10) · Do 10.12.2026 · Religionskritik: Feuerbach, Marx, Freud / Agnostizismus und neuer Atheismus.
Grundlage: Claude-Doc „KR10 · 26.11.2026 · Religionskritik“ (vereinfacht). Lernweg mit Schleusen + Abgabe (Text/QR) + Lehrkraft-Ansicht #lk.
Aufruf: python3 _tools/build_kl10_religionskritik.py [outdir_für_pdfs]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import kit as K
from kit import A, I, INK, RED, GOLD, BLUE, GREEN, VIOLET, WOOD, STONE, fig
SLUG = "kl10-religionskritik"; OUT = os.path.join(ROOT, "gams", SLUG)
FACE = "#f6dcc0"; W = "#fffdf6"
QF = "„Das Bewußtsein Gottes ist das Selbstbewußtsein des Menschen, die Erkenntnis Gottes die Selbsterkenntnis des Menschen.“"
QM = "„Die Religion ist der Seufzer der bedrängten Kreatur, das Gemüt einer herzlosen Welt, wie sie der Geist geistloser Zustände ist. Sie ist das Opium des Volkes.“"
QFr = "Religiöse Vorstellungen sind „Illusionen, Erfüllungen der ältesten, stärksten, dringendsten Wünsche der Menschheit“."
P3 = "„Seid stets bereit, jedem Rede und Antwort zu stehen, der von euch Rechenschaft fordert über die Hoffnung, die euch erfüllt“"
GS19 = ("Das Zweite Vatikanische Konzil sagt selbstkritisch: Auch Gläubige können schuld daran sein, dass Menschen nicht an Gott glauben – "
        "wenn sie den Glauben schlecht erklären oder wenn ihr Leben nicht zu ihrem Glauben passt. Dann verdecken sie das wahre Gesicht Gottes, statt es zu zeigen.")
TXT = {
 "F": ("Ludwig Feuerbach", "1804–1872, Philosoph", "Projektion",
       ["Der Mensch sehnt sich nach Liebe, Weisheit und ewigem Leben. Er hat das alles aber nur zum Teil.",
        "Darum denkt er sich ein Wesen aus, das alles vollkommen hat: Gott. Das nennt man <b>Projektion</b> – wie ein Beamer, der ein Bild an die Wand wirft.",
        "Feuerbachs Ziel: Der Mensch soll seine Kräfte wieder bei sich und den Mitmenschen suchen."], QF, "Das Wesen des Christentums, 1841"),
 "M": ("Karl Marx", "1818–1883, Philosoph und Gesellschaftskritiker", "Opium des Volkes",
       ["Im 19. Jahrhundert leben viele Fabrikarbeiter im Elend. Die Religion tröstet sie mit dem Himmel.",
        "Dadurch nehmen sie das Unrecht auf der Erde hin – davon profitieren die Mächtigen. Religion wirkt wie ein <b>Schmerzmittel</b> (Opium): Sie lindert den Schmerz, heilt aber nicht die Ursache.",
        "Marx’ Ziel: eine gerechte Gesellschaft. Dann braucht niemand mehr den Trost der Religion."], QM, "Zur Kritik der Hegelschen Rechtsphilosophie. Einleitung, 1844"),
 "Fr": ("Sigmund Freud", "1856–1939, Arzt, Begründer der Psychoanalyse", "Illusion",
       ["Kleine Kinder fühlen sich hilflos und suchen Schutz beim Vater. Auch Erwachsene bleiben hilflos gegenüber Natur und Tod.",
        "Darum wünschen sie sich einen allmächtigen „Vater im Himmel“. Religion ist für Freud eine <b>Illusion</b>: eine Vorstellung, die aus einem starken Wunsch entsteht.",
        "Freuds Ziel: erwachsen werden und sich mit Vernunft und Wissenschaft dem Leben stellen."], QFr, "Die Zukunft einer Illusion, 1927")}
JUG = [("Lea: „Ich bete jeden Abend. Ich glaube, dass Gott mich kennt.“", "th"), ("Anna: „Ich glaube an Gott, auch wenn ich manchmal zweifle.“", "th"),
       ("Jonas: „Ob es Gott gibt? Das kann doch niemand wissen.“", "ag"), ("Daniel: „Ich weiß nicht, ob es Gott gibt. Aber ich suche noch.“", "ag"),
       ("Mert: „Für mich gibt es keinen Gott. Die Welt erklärt sich auch ohne ihn.“", "at"),
       ("Sofia: „Was man nicht messen kann, existiert nicht. Religion ist Unsinn und schadet.“", "na")]
POS = [("th", "Theismus", "Es gibt einen persönlichen Gott.", GREEN), ("at", "Atheismus", "Es gibt keinen Gott.", RED),
       ("ag", "Agnostizismus", "Man kann es nicht wissen.", VIOLET), ("na", "Neuer Atheismus", "Nur Messbares zählt.", BLUE)]
WAAGE = [("Menschen machen sich oft Gottesbilder nach ihren Wünschen.", "b"), ("Religion wurde missbraucht, um Arme ruhig zu halten.", "b"),
         ("Es gibt Glauben, der vor allem aus Angst besteht.", "b"),
         ("Dass man sich etwas wünscht, beweist nicht, dass es das nicht gibt.", "g"), ("Glaube hat oft zum Einsatz gegen Unrecht motiviert (z. B. Caritas).", "g"),
         ("Auch Unglaube kann Wunschdenken sein.", "g")]


# ---------------------------------------------------------------- Bilder
def i_feuerbach(u):
    o = fig(60, 176, BLUE, None, 1.0)
    o += f'<path d="M76 84 L176 26 L190 118 Z" fill="{GOLD}" opacity=".45" stroke="none"/><rect x="62" y="72" width="26" height="18" rx="4" fill="{INK}"/>'
    o += f'<path d="M140 20 Q160 4 186 18 Q200 40 186 60 Q160 72 140 58 Q126 40 140 20 Z" fill="#fff"/>' + fig(163, 66, W, None, .42)
    return A.sv(o, "0 0 200 200", u)


def i_marx(u):
    o = (f'<path d="M20 180 V110 L60 86 V110 L100 86 V110 L140 86 V180 Z" fill="{STONE}"/><rect x="112" y="40" width="16" height="70" fill="{WOOD}"/>'
         f'<path d="M120 36 q-8 -12 4 -20 q12 -6 8 -16" fill="none" stroke-width="2.4"/><rect x="36" y="130" width="18" height="18" fill="{GOLD}"/><rect x="76" y="130" width="18" height="18" fill="{GOLD}"/>'
         f'<rect x="150" y="122" width="34" height="58" rx="8" fill="#e7f0f8"/><rect x="156" y="110" width="22" height="14" rx="3" fill="{RED}"/><path d="M158 148 H176" stroke-width="2"/>')
    return A.sv(o, "0 0 200 200", u)


def i_freud(u):
    o = fig(70, 186, GREEN, None, .7) + f'<path d="M78 112 L104 86" stroke-width="5"/>'
    o += f'<path d="M100 30 Q120 10 150 24 Q180 22 184 52 Q196 80 168 92 Q140 110 112 92 Q86 88 92 62 Q84 40 100 30Z" fill="#fff" stroke-dasharray="8 7"/>'
    o += fig(140, 92, VIOLET, None, .55)
    return A.sv(o, "0 0 200 200", u)


def i_titel(u):
    o = f'<rect x="0" y="230" width="400" height="70" fill="{STONE}" stroke="none"/>' + fig(130, 250, BLUE, None, 1.3)
    o += (f'<path d="M190 40 Q220 0 280 22 Q340 10 350 60 Q380 100 336 120 Q300 150 250 128 Q196 136 196 96 Q170 70 190 40Z" fill="#fff"/>'
          f'<path d="M256 58 q0 -24 22 -24 q22 0 22 20 q0 14 -18 22 v14" fill="none" stroke="{RED}" stroke-width="9"/><circle cx="282" cy="110" r="6" fill="{RED}" stroke="none"/>'
          f'<path d="M150 120 Q170 110 186 112" fill="none" stroke-dasharray="6 7"/>')
    return A.sv(o, "0 0 400 300", u)


def i_pos(k, u):
    base = fig(70, 186, STONE, None, .8)
    extra = {"th": K.A.star(150, 60, 34) + '<path d="M84 104 L130 74" stroke-dasharray="6 6"/>',
             "at": f'<circle cx="150" cy="60" r="34" fill="#fff"/><path d="M126 36 L174 84" stroke="{RED}" stroke-width="6"/>',
             "ag": f'<path d="M132 46 q0 -22 20 -22 q20 0 20 18 q0 12 -16 20 v12" fill="none" stroke="{VIOLET}" stroke-width="8"/><circle cx="156" cy="96" r="5" fill="{VIOLET}"/>',
             "na": f'<rect x="128" y="120" width="54" height="10" fill="{INK}"/><path d="M142 120 L162 44" stroke-width="10"/><circle cx="164" cy="40" r="10" fill="#e7f0f8"/><path d="M150 120 Q190 110 176 80" fill="none" stroke-width="4"/>'}[k]
    return A.sv(base + extra, "0 0 200 200", u)


ICON = {"F": i_feuerbach, "M": i_marx, "Fr": i_freud}


def deck():
    d = K.LDeck(SLUG, "Ist Religion nur Menschenwerk?", "Religionskritik · Religion Kl. 10", gates=True, abgabe=True,
                total_text="Zum Schluss: Weiter zur Abgabe (nächste Folie).")
    d.add("Ist Religion nur Menschenwerk?", d.titel("Religion · Klasse 10 · Lernweg", "Ist Religion nur<br>Menschenwerk?", "Religionskritik: Feuerbach, Marx, Freud",
        i_titel("t"), ["Arbeite Schritt für Schritt: Die nächste Folie öffnet sich erst, wenn die Aufgabe erledigt ist.",
                       "Gelbes Schild <span class=\"mini y\">Arbeitsblatt</span>: Weiter auf Papier.", "Bewertet wird deine <b>Begründung</b> – nicht deine Meinung.",
                       "Am Ende gibst du per Text oder QR-Code ab."], name=True))
    st = ["„Gott ist nur das Spiegelbild des Menschen.“", "„Religion ist Opium des Volkes.“", "„Glaube ist Wunschdenken.“"]
    body = '<p class="lead">Drei Sätze über Religion. Was meinst du spontan? (Keine Bewertung.)</p>' + "".join(
        f'<div style="background:#fff;border:3px solid #2d2a26;border-radius:14px;padding:8px 16px;margin-bottom:10px;box-shadow:4px 4px 0 #2d2a26"><b style="font-size:22px">{s}</b>'
        '<div class="picks" style="margin:6px 0 0">' + "".join(f'<button class="pick">{o}</button>' for o in ["stimme zu", "teils", "stimme nicht zu"]) + "</div></div>" for s in st)
    body += '<div class="think"><button class="btn ghost tog">Wer hat das gesagt?</button><div class="hid">Diese Sätze gehen auf <b>Feuerbach</b>, <b>Marx</b> und <b>Freud</b> zurück. Heute prüfst du: Was ist dran – und wo hat die Kritik Grenzen?</div></div>'
    d.add("Einstieg: Was meinst du?", body)
    d.add("Drei Kritiker der Religion", d.flips([(ICON[k](f"i{k}"), TXT[k][0], TXT[k][2], " ".join(TXT[k][3])) for k in ("F", "M", "Fr")],
        "Tippe auf jede Karte und lies den Text. (Ausführlicher: M1 auf Papier.)"))
    d.add("Aufgabe 1 · Wer sagt was?", '<p class="lead">Ziehe jede Karte zum richtigen Denker.</p>' + d.zones("wer",
        [("F", "Feuerbach", "Projektion", BLUE), ("M", "Marx", "Opium des Volkes", RED), ("Fr", "Freud", "Illusion", GREEN)],
        [("Gott ist ein Spiegelbild des Menschen.", "F"), ("Der Mensch überträgt seine besten Eigenschaften auf Gott.", "F"), ("Kräfte wieder bei sich selbst suchen", "F"),
         ("Religion vertröstet auf den Himmel.", "M"), ("Davon profitieren die Mächtigen.", "M"), ("zuerst die Gesellschaft gerecht machen", "M"),
         ("Wunsch nach einem beschützenden Vater", "Fr"), ("Hilflosigkeit wie ein kleines Kind", "Fr"), ("erwachsen werden ohne Trost", "Fr")], "three"), ab=1, gate=True)
    d.add("Original-Zitate", d.mc("zit", [(f"{QF}", ["Feuerbach", "Marx", "Freud"], 0), (f"{QM}", ["Feuerbach", "Marx", "Freud"], 1),
        (f"{QFr}", ["Feuerbach", "Marx", "Freud"], 2)], 1, "Diese Zitate stehen auch auf M1 – mit Buchtitel und Jahr."), gate=True)
    d.add("Aufgabe 2 · Erkläre einen Kritiker", d.write("erkl", "Aufgabe 2: Einen Kritiker erklären",
        "Wähle einen Denker. <b>Erkläre</b> in 2–3 Sätzen, warum er Religion kritisiert. Nutze ein Bild aus dem Text (Beamer, Schmerzmittel, Vater).",
        "<b>Beispiel Marx:</b> Marx meint, dass Menschen im Elend Trost in der Religion suchen. Die Religion verspricht den Himmel, darum nehmen sie das Unrecht hin. "
        "Sie wirkt wie ein Schmerzmittel: Der Schmerz wird kleiner, aber die Ursache bleibt.", 4, 60, ["… meint, dass …", "Deshalb …", "Das ist wie …"]), ab=1, gate=True)
    d.add("Glauben, Nichtglauben, Nichtwissen", d.flips([(i_pos(k, "p" + k), t, s, b) for (k, t, s, _), b in zip(POS, [
        "griech. <i>theos</i> = Gott. Es gibt einen <b>persönlichen Gott</b>, der die Welt geschaffen hat und mit dem Menschen in Beziehung tritt.",
        "<i>a-theos</i> = ohne Gott. Es gibt <b>keinen Gott</b>. Die Welt erklärt sich ohne ihn.",
        "<i>a-gnosis</i> = Nichtwissen. Ob es Gott gibt, <b>kann man nicht wissen</b>. Begriff von Thomas H. Huxley (1869).",
        "ab ca. 2006, z. B. Richard Dawkins. <b>Nur was die Naturwissenschaft beweist, zählt.</b> Religion gilt als irrational und schädlich. Er lässt nur <i>ein</i> Fenster zur Wirklichkeit gelten."])],
        "Tippe auf jede Karte.").replace("flipgrid three", "flipgrid four"))
    d.add("Aufgabe 3 · Wer denkt wie?", '<p class="lead">Ordne jede Aussage einer Position zu.</p>' + d.zones("pos",
        [(k, t, "", c) for k, t, _, c in POS], JUG, "four",
        "<b>Achtung:</b> Anna zweifelt – und bleibt trotzdem Theistin. Zweifel gehört zum Glauben dazu. Mert und Sofia sind beide Atheisten, aber Sofia lässt nur Messbares gelten."), ab=2, gate=True)
    d.add("Aufgabe 4 · Die Argumente-Waage", '<p class="lead">Was ist an der Kritik dran? Wo hat sie Grenzen? Ziehe jede Karte auf die richtige Seite.</p>' + d.zones("waage",
        [("b", "Da hat die Kritik einen Punkt", "berechtigt", GREEN), ("g", "Hier stößt die Kritik an Grenzen", "Rückfrage", RED)], WAAGE, "two",
        "<b>Kernsatz:</b> Religionskritik zeigt, wo Religion verzerrt oder missbraucht wird. Sie <b>beweist aber nicht</b>, dass es Gott nicht gibt."), gate=True)
    d.add("Was antwortet der Glaube?", A.two(
        f'<div class="bq" style="font-size:21px">{GS19}<cite>vereinfacht nach dem Konzilstext „Gaudium et spes“ Nr. 19 (1965)</cite></div>'
        f'<div class="bq" style="font-size:21px;border-left-color:#3d6e9e">{P3}<cite>1 Petrus 3,15 (Einheitsübersetzung 2016)</cite></div>',
        d.mc("kirche", [("Was sagt das Konzil über die Ursachen des Atheismus?", ["Nur die Atheisten sind schuld.", "Auch Gläubige können mitschuld sein.", "Atheismus hat keine Ursachen."], 1),
                        ("Was verlangt 1 Petr 3,15 von Christen?", ["Kritik einfach ignorieren", "den Glauben begründen können", "nicht mit Nichtglaubenden reden"], 1)], 1,
             "Die Kirche nimmt Religionskritik <b>ernst</b>: als Anfrage, die zu einem ehrlicheren Glauben herausfordert.")), ab=3, gate=True)
    d.add("Aufgabe 5 · Deine Stellungnahme", d.write("stell", "Aufgabe 5: Stellungnahme",
        "Wähle Feuerbach, Marx oder Freud. <b>Nimm Stellung</b> (4–5 Sätze): Was ist berechtigt? Was würdest du zurückfragen? Dein Fazit? (Planung auf AB 3)",
        "<b>So prüfst du deine Stellungnahme:</b> 1. Denker und These richtig genannt? 2. Ein berechtigter Punkt mit Beispiel? 3. Eine Grenze oder Rückfrage? "
        "4. Ein begründetes Fazit? – Jede Meinung ist gleich viel wert, wenn sie begründet ist.", 6, 120,
        ["Ich wähle …", "Er hat recht, wenn …", "Allerdings beweist das nicht, dass …", "Ich würde ihn fragen: …", "Insgesamt finde ich …, weil …"]), gate=True)
    d.add("Hefteintrag", d.heft("Die <u>Kritiker</u>", ["<b>Feuerbach:</b> Projektion", "<b>Marx:</b> Opium des Volkes", "<b>Freud:</b> Illusion"],
        i_titel("h"), "Die <u>Positionen</u>", ["<b>Theismus:</b> Gott existiert", "<b>Atheismus:</b> kein Gott", "<b>Agnostizismus:</b> nicht wissbar", "<b>Neuer Atheismus:</b> nur Messbares"],
        "Religionskritik deckt auf, wo Religion verzerrt oder missbraucht wird. Sie beweist aber nicht, dass es Gott nicht gibt. Christen sollen ihren Glauben begründen können (1 Petr 3,15)."))
    d.add("Exit-Quiz", d.exit([
        ("Welcher Begriff gehört zu Feuerbach?", ["Projektion", "Opium", "Illusion"], 0),
        ("Was kritisiert Marx vor allem?", ["Religion vertröstet und lässt Unrecht bestehen.", "Religion ist zu modern.", "Religion ist zu teuer."], 0),
        ("„Ob es Gott gibt, kann man nicht wissen.“ Das ist …", ["Theismus", "Agnostizismus", "neuer Atheismus"], 1),
        ("Was beweist Religionskritik NICHT?", ["dass Religion missbraucht werden kann", "dass es Gott nicht gibt", "dass Gottesbilder Wünsche spiegeln können"], 1),
        ("Wo steht: „Seid stets bereit, jedem Rede und Antwort zu stehen …“?", ["im Psalm 23", "im 1. Petrusbrief", "bei Freud"], 1)]), gate=True)
    d.add("Abgabe", d.abgabe_slide())
    return d


def sheets(outdir):
    S = K
    m1 = "".join(f'<div class="box" style="margin-bottom:3mm"><div class="row" style="align-items:center"><div class="pic" style="flex:none;width:24mm;height:24mm">{ICON[k]("m" + k)}</div>'
                 f'<div><h3>Text {"ABC"[i]} · {TXT[k][0]} ({TXT[k][1]}): {TXT[k][2]}</h3></div></div>'
                 + "".join(f'<p style="margin:1mm 0">{p}</p>' for p in TXT[k][3]) +
                 f'<p class="small" style="margin:2mm 0 0;font-style:italic">{TXT[k][4]} ({TXT[k][0].split()[-1]}, {TXT[k][5]})</p></div>' for i, k in enumerate(("F", "M", "Fr")))
    pm1 = S.page("M1 · Expertentexte", "Drei Kritiker der Religion", m1, i_titel("hm1"), name=False, foot="Klasse 10 · Religionskritik · M1")
    ab1 = S.page("Arbeitsblatt 1 · Religionskritik", "Drei Kritiker der Religion",
        S.task(1, "Lies deinen Expertentext auf M1 (Reihe A: Feuerbach, B: Marx, C: Freud). Unterstreiche die Kernthese und kreise zwei Schlüsselbegriffe ein.") +
        S.task(2, "Erkläre deinen Denker am iPad (Folie 6). Dann: Dreiergruppe (A + B + C) – jeder erklärt seinen Denker in 2 Minuten. Füllt gemeinsam die Tabelle.",
               S.ws(["Projektion", "Opium des Volkes", "Illusion", "aus sozialem Elend", "aus kindlicher Hilflosigkeit", "aus den Wünschen des Menschen",
                     "die Gesellschaft gerecht machen", "erwachsen werden, Vernunft", "Kräfte bei sich selbst suchen"]) +
               '<table class="t"><tr><th style="width:22%"></th><th>Feuerbach</th><th>Marx</th><th>Freud</th></tr>' +
               "".join(f'<tr><td><b>{r}</b></td><td style="height:22mm"></td><td></td><td></td></tr>' for r in ["Schlüsselbegriff", "Woher kommt Religion?", "Was soll der Mensch tun?"]) + "</table>") +
        S.task(3, "Welcher Satz aus dem Einstieg passt zu wem? Verbinde.",
               '<div class="row small"><div>„Gott ist nur das Spiegelbild des Menschen.“<br>„Religion ist Opium des Volkes.“<br>„Glaube ist Wunschdenken.“</div>'
               '<div style="flex:.4">• Marx<br>• Freud<br>• Feuerbach</div></div>'),
        i_feuerbach("ha1"), foot="Klasse 10 · Religionskritik")
    ab2 = S.page("Arbeitsblatt 2 · Religionskritik", "Glauben, Nichtglauben, Nichtwissen",
        '<div class="box small" style="margin-bottom:3mm">' + "<br>".join(f"<b>{t}:</b> {s}" for _, t, s, _ in POS[:3]) +
        "<br><b>Neuer Atheismus</b> (ab ca. 2006, z. B. Richard Dawkins): Nur was die Naturwissenschaft beweisen kann, ist wahr. Religion gilt als irrational und schädlich.</div>" +
        S.task(1, "Ordne jede Aussage einer Position zu und begründe mit einem Stichwort.",
               '<table class="t"><tr><th>Aussage</th><th style="width:24%">Position</th><th style="width:26%">Stichwort</th></tr>' +
               "".join(f'<tr><td class="small">{t}</td><td></td><td></td></tr>' for t, _ in JUG) + "</table>") +
        S.task(2, "Mert und Sofia sind beide Atheisten. Worin unterscheiden sie sich? (1–2 Sätze)", S.dots(18)) +
        S.task(3, "Der neue Atheismus schaut nur durch ein „Fenster“ auf die Wirklichkeit (vgl. „Zwei Fenster“). Nenne eine Lebensfrage, die kein Experiment beantworten kann.", S.dots(12)),
        i_pos("ag", "ha2"), foot="Klasse 10 · Religionskritik")
    ab3 = S.page("Arbeitsblatt 3 · Religionskritik", "Was antwortet der Glaube?",
        f'<div class="box" style="margin-bottom:2mm">{GS19}<br><span class="small"><i>vereinfacht nach „Gaudium et spes“ Nr. 19, Zweites Vatikanisches Konzil (1965)</i></span></div>' +
        S.task(1, "Erkläre: Welche Mitschuld gibt das Konzil den Gläubigen? Nenne ein Beispiel.", S.dots(20)) +
        S.task(2, "Plane deine Stellungnahme in Stichworten. Schreibe sie danach am iPad (Folie 11).",
               '<table class="t"><tr><th style="width:30%">Ich wähle …</th><td style="height:10mm"></td></tr><tr><th>Seine These</th><td style="height:12mm"></td></tr>'
               '<tr><th>Da hat er recht (Beispiel)</th><td style="height:16mm"></td></tr><tr><th>Grenze / Rückfrage</th><td style="height:16mm"></td></tr>'
               '<tr><th>Mein Fazit, weil …</th><td style="height:14mm"></td></tr></table>'
               '<p class="small" style="margin:1.5mm 0 0">Hilfen: <i>Dass man sich etwas wünscht, beweist nicht … · Glaube hat oft gegen Unrecht gekämpft … · Auch Unglaube kann …</i></p>') +
        S.task("+", f"Erläutere, was dieser Vers für den Umgang mit Religionskritik bedeutet: {P3} (1 Petr 3,15)", S.dots(14), opt="(Zusatz)"),
        K.obj("lektionar", "ha3"), foot="Klasse 10 · Religionskritik")
    los = S.page("Lösung · nur für die Lehrkraft", "Religionskritik – Lösungen und Erwartungen",
        '<div style="font-size:10pt;line-height:1.3"><p>Bewertet wird die fachliche Richtigkeit und die Begründung, nicht die persönliche Überzeugung.</p>'
        '<h2>AB 1 (Tabelle)</h2><table class="t"><tr><th></th><th>Feuerbach</th><th>Marx</th><th>Freud</th></tr>'
        '<tr><td>Schlüsselbegriff</td><td>Projektion</td><td>Opium des Volkes / Vertröstung</td><td>Illusion / Wunscherfüllung</td></tr>'
        '<tr><td>Woher kommt Religion?</td><td>aus den Wünschen des Menschen</td><td>aus sozialem Elend</td><td>aus kindlicher Hilflosigkeit</td></tr>'
        '<tr><td>Was soll der Mensch tun?</td><td>Kräfte bei sich selbst suchen</td><td>die Gesellschaft gerecht machen</td><td>erwachsen werden, Vernunft</td></tr></table>'
        '<p><b>Aufgabe 3:</b> Spiegelbild – Feuerbach · Opium – Marx · Wunschdenken – Freud.</p>'
        '<p><b>Folie 6 (Beispiel Marx):</b> Menschen im Elend suchen Trost in der Religion; das Versprechen des Himmels lässt sie das Unrecht hinnehmen. Religion wirkt wie ein Schmerzmittel: Der Schmerz wird kleiner, die Ursache bleibt.</p>'
        '<h2>AB 2</h2><p><b>Aufgabe 1:</b> Lea – Theismus (persönlicher Gott, Gebet) · Anna – Theismus (Glaube trotz Zweifel) · Jonas – Agnostizismus („kann niemand wissen“) · '
        'Daniel – Agnostizismus, suchend · Mert – Atheismus (kein Gott) · Sofia – neuer Atheismus (nur Messbares, Religion schadet). Gesprächsimpuls: KKK 2127–2128 unterscheidet suchenden Agnostizismus von Gleichgültigkeit.</p>'
        '<p><b>Aufgabe 2:</b> Mert sagt nur für sich, dass es keinen Gott gibt. Sofia erklärt alles Nicht-Messbare für nicht existent und bewertet Religion als schädlich.</p>'
        '<p><b>Aufgabe 3:</b> Beispiele: Wozu lebe ich? Was ist ein gutes Leben? Warum ist jeder Mensch wertvoll? Was kommt nach dem Tod?</p>'
        '<h2>AB 3</h2><p><b>Aufgabe 1:</b> Gläubige verdecken Gott, wenn sie den Glauben schlecht erklären oder anders leben, als sie glauben. Beispiele: Nächstenliebe predigen, aber ausgrenzen; Kirche, die Unrecht deckt (z. B. Missbrauch); Bild von Gott als strafendem Aufpasser.</p>'
        '<p><b>Stellungnahme (Folie 11), Kriterien:</b> 1. Denker und These richtig · 2. berechtigter Punkt mit Beispiel (Feuerbach: Gottesbilder nach Wunsch, vgl. Ex 20,4; Marx: Vertröstung; Freud: angstbesetzte Religiosität) · '
        '3. Grenze/Rückfrage (Wunsch beweist nicht Nichtexistenz; Glaube motiviert gegen Unrecht: Propheten, Lk 1,52–53, Caritas; auch Unglaube kann Wunschdenken sein) · 4. begründetes Fazit. Jede begründete Position ist gleich viel wert.</p>'
        '<p><b>Zusatz:</b> Christen sollen Kritik nicht ausweichen, sondern ihren Glauben vernünftig erklären – „bescheiden und ehrfürchtig“ (1 Petr 3,16).</p></div>',
        i_titel("hl"), name=False, foot="Klasse 10 · Lösung")
    def mind(sol):
        g = (lambda t: f'<span class="sol">{t}</span>') if sol else (lambda t: '<span class="dots" style="display:block;height:9mm;margin-top:1mm"></span>')
        br = [("Feuerbach", "Projektion: Gott = Spiegelbild der Wünsche des Menschen", 8, 2), ("Marx", "Opium des Volkes: Religion vertröstet, Unrecht bleibt", 8, 106),
              ("Freud", "Illusion: Wunsch nach einem beschützenden Vater", 210, 2),
              ("Positionen", "Theismus · Atheismus · Agnostizismus · neuer Atheismus (nur Messbares)", 210, 96),
              ("Was ist dran?", "Missbrauch und Wunsch-Gottesbilder aufdecken", 8, 49), ("Grenzen", "Wunsch beweist nicht, dass es Gott nicht gibt · Glaube kämpft gegen Unrecht", 210, 49)]
        o = '<div style="position:relative;height:128mm">'
        o += '<svg style="position:absolute;inset:0;width:100%;height:100%" viewBox="0 0 269 128" preserveAspectRatio="none"><g stroke="#2d2a26" stroke-width=".6" fill="none">' + "".join(
            f'<path d="M134 65 L{x+58 if x < 100 else x} {y+12}"/>' for _, _, x, y in br) + '</g></svg>'
        o += ('<div style="position:absolute;left:96mm;top:48mm;width:76mm;height:34mm;border:3px solid #2d2a26;border-radius:50%;background:#ffe9a8;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font-weight:700;font-size:13pt">'
              'Religionskritik<br><span style="font-size:10pt">Ist Religion nur Menschenwerk?</span></div>')
        for t, s, x, y in br:
            o += (f'<div class="box" style="position:absolute;left:{x}mm;top:{y}mm;width:58mm;padding:2mm 3mm"><b>{t}</b><div class="small">{g(s)}</div></div>')
        o += "</div>"
        if not sol:
            o += S.ws(["Projektion", "Opium des Volkes", "Illusion", "Agnostizismus", "neuer Atheismus", "Wunsch beweist nichts", "Missbrauch aufdecken"])
        o += '<div class="merke small" style="margin-top:2mm">Religionskritik deckt auf, wo Religion verzerrt oder missbraucht wird. Sie beweist aber nicht, dass es Gott nicht gibt (vgl. GS 19; 1 Petr 3,15).</div>' if sol else ""
        return o
    mm0 = S.page("Hefteintrag · Mindmap", "Religionskritik – Mindmap", mind(False), "", land=True, foot="Klasse 10 · Mindmap (leer)")
    mm1 = S.page("Hefteintrag · Lösung", "Religionskritik – Mindmap (Lösung)", mind(True), "", name=False, land=True, foot="Klasse 10 · Mindmap (Lösung)")
    rows = [("5'", "Ankommen", "Ritual; Leitfrage an die Tafel: „Ist Religion nur Menschenwerk?“ iPads, Lernweg öffnen (QR).", "Plenum", "Tafel, QR"),
            ("7'", "Einstieg", "Folie 2: drei Kritiksätze spontan einschätzen; 2–3 Begründungen hören, nicht bewerten.", "EA / Plenum", "F. 2"),
            ("20'", "Baustein 1: Feuerbach, Marx, Freud", "Expertenreihen A/B/C: M1 lesen, AB 1 Aufg. 1; Folien 3–6 (Zuordnen, Zitate, Erklären). Dreiergruppen: Tabelle AB 1.", "EA → GA", "M1, AB 1, F. 3–6"),
            ("5'", "Aktivierung", "Aufstehen, lüften. Kurz-Check im Plenum: drei Schlüsselbegriffe an die Tafel.", "Plenum", "Tafel"),
            ("18'", "Baustein 2: Positionen und Urteil", "Folien 7–9: Begriffe, Zuordnung der Jugendlichen, Argumente-Waage. AB 2 Aufg. 1 (Aufg. 2–3 für Schnelle).", "EA / PA", "F. 7–9, AB 2"),
            ("15'", "Urteil / Transfer", "Folie 10: GS 19 (vereinfacht) und 1 Petr 3,15; AB 3 Planung; Stellungnahme am iPad (Folie 11) – die einzige längere Schreibphase.", "EA", "F. 10–11, AB 3"),
            ("8'", "Sicherung", "Mindmap (leer, A4 quer) ausfüllen oder Folie 12; Exit-Quiz; Abgabe per Text (EduPage) oder QR.", "EA / Plenum", "Mindmap, F. 12–14"),
            ("12'", "Reserve", "5./6. Stunde: realistisch weniger Arbeitszeit. Bei Zeitnot: AB 2 Aufg. 2–3 und AB 3 Zusatz streichen; Stellungnahme als Hausaufgabe über die Abgabe.", "", "")]
    tbl = '<table class="t vp"><tr><th>Zeit</th><th>Phase</th><th>Inhalt / Impuls</th><th>Sozialform</th><th>Material</th></tr>' + "".join(
        f"<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d_}</td><td>{e}</td></tr>" for a, b, c, d_, e in rows) + "</table>"
    vp = S.page("Verlaufsplan · Do 10.12.2026 · 5./6. Stunde", "Ist Religion nur Menschenwerk? – Religionskritik",
        '<p class="small"><b>Einordnung:</b> Sequenz 2 (LB 2 „Zwei Fenster zur Wirklichkeit“). Laut Jahresplanung am 03.12. vorgesehen; der Termin fiel aus (FOS/BOS). '
        'Darum heute Religionskritik (Variante A); <b>Theodizee (Plan 10.12.) rückt nach</b> – Entscheidung der Lehrkraft. Grundlage: Doc „KR10 · 26.11.2026 · Religionskritik“, sprachlich vereinfacht, '
        'Aufgaben stärker in kleine Schritte geteilt (Rückmeldung Beratungslehrer).</p>'
        '<p class="small"><b>Zentrale Idee:</b> Religionskritik beschreibt oft treffend, wie Religion verzerrt oder missbraucht wird; sie beweist aber nicht, dass Gott nicht existiert. '
        'Für Christen ist sie eine Prüfung, die zu einem ehrlicheren, begründeten Glauben herausfordert (GS 19–21; KKK 2123–2128; 1 Petr 3,15).</p>'
        '<p class="small"><b>Kompetenzerwartung (LB 2):</b> Religionskritik differenziert beurteilen. Heute: Grundgedanken von Feuerbach, Marx, Freud <b>erklären</b>; Theismus, Atheismus, Agnostizismus, neuen Atheismus <b>unterscheiden</b>; '
        'eine Position <b>beurteilen</b> (berechtigt / Grenze).</p>' + tbl +
        '<p class="small" style="margin-top:2mm"><b>Hinweise:</b> Atheismus als ernsthafte Position behandeln; bewertet wird die Begründung, nicht die Meinung. Kritik trifft alle Konfessionen gleich. '
        'Zitate: Feuerbach 1841, Marx 1844, Freud 1927 (gemeinfrei); 1 Petr 3,15 nach EÜ 2016 (geprüft auf bibleserver.com); GS 19 nur vereinfacht wiedergegeben. '
        'Abgabe: Die Schul-iPads speichern nicht – Text kopieren und in EduPage abgeben oder QR-Code zeigen; Lehrkraft scannt mit dem eigenen Handy, Übersicht unter …/kl10-religionskritik/#lk (nur lokal).</p>',
        i_titel("hv"), name=False, foot="Klasse 10 · Verlaufsplan")
    os.makedirs(outdir, exist_ok=True); out = {}
    for fn, pages, land in [("M1_Expertentexte_Religionskritik", [pm1], False), ("AB1_Drei_Kritiker", [ab1], False), ("AB2_Glauben_Nichtglauben", [ab2], False),
                            ("AB3_Antwort_des_Glaubens", [ab3], False), ("Loesung_Religionskritik_Kl10", [los], False),
                            ("Mindmap_Religionskritik_leer_und_Loesung", [mm0, mm1], True), ("Verlaufsplan_Religionskritik_Kl10_10-12", [vp], False)]:
        p = os.path.join(outdir, fn + ".pdf"); K.pdf(K.doc(pages, fn), p, landscape=land); out[fn] = p
    return out


if __name__ == "__main__":
    d = deck(); os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(d.html())
    print(len(d.slides), "Folien, max", d.mx)
    if len(sys.argv) > 1:
        print(sheets(sys.argv[1]))
