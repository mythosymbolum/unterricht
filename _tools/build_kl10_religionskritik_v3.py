"""GAMS Kl. 10 · Religionskritik – Version 3 (Rückmeldung Lehrkraft 09.12.2026, 20:33):
- Kein Wortspeicher, keine Ein-Wort-Lücken: Hefteintrag auf 2 Seiten (A4 quer) mit großen Kästen und Leitwörtern
  (Blickwinkel, Grundidee, Bild, Antwort des Glaubens …).
- Sehr einfache Sprache. Pro Kritiker eine eigene Folie mit „Was antwortet der Glaube?“ und einer Musterlösung zum Abschreiben.
- Positionen (Theismus, Atheismus, Agnostizismus, neuer Atheismus) ausführlicher; Kirche übt Selbstkritik (GS 19); Wie antworten Christen? (1 Petr 3,15).
- Lehrkraft-Folien: Einstieg (Impulsfrage) und Debatte.
Aufruf: python3 _tools/build_kl10_religionskritik_v3.py [outdir_für_pdfs]"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import kit as K
import build_kl10_religionskritik as RK
import build_kl10_religionskritik_v2 as V2
from kit import A, INK, RED, GOLD, BLUE, GREEN, VIOLET, WOOD, STONE, fig

OUT = os.path.join(ROOT, "gams", "kl10-religionskritik")


def badge(t):
    return f'<div class="abbadge"><span>{t}</span></div>'


def tog(label, inner, style=""):
    return f'<div class="think" style="margin-top:10px;{style}"><button class="btn ghost tog">{label}</button><div class="hid">{inner}</div></div>'


OVCSS = ('<style>.think.ov{display:inline-block}.think.ov .hid{position:absolute;left:40px;right:40px;bottom:84px;z-index:70;font-size:20px;line-height:1.4;'
         'box-shadow:6px 6px 0 #2d2a26;border-width:4px}</style>')


def mtog(inner, style=""):
    """Musterlösung als Overlay über der Folie (Platz für Text, Folie bleibt lesbar nach dem Schließen)."""
    return (f'<div class="think ov" style="margin-top:10px;{style}"><button class="btn tog">Musterlösung für den Hefteintrag</button>'
            f'<div class="hid"><b>Musterlösung zum Abschreiben:</b><br>{inner}</div></div>')


# ------------------------------------------------------------------ Inhalte (einfache Sprache)
KR = [  # key, Name, Lebensdaten, Blickwinkel, Grundidee (Absätze), Bild, Zitat, Quelle, Antwort des Glaubens, Musterlösung (Grundidee, Bild, Antwort)
    ("F", "Ludwig Feuerbach", "1804–1872", "Philosophie: Wie denkt der Mensch?",
     ["Der Mensch wünscht sich Liebe, Kraft und ein Leben ohne Ende.",
      "Er hat das alles aber nur ein bisschen. Darum stellt er sich ein Wesen vor, das alles ganz hat: <b>Gott</b>.",
      "Feuerbach sagt: Gott ist nur ein <b>Spiegelbild</b> des Menschen. Das nennt man <b>Projektion</b>."],
     "Wie ein Beamer: Der Mensch wirft sein eigenes Bild an den Himmel – und nennt es Gott.",
     RK.QF, "Feuerbach, Das Wesen des Christentums, 1841",
     ["<b>Hunger</b> beweist nicht, dass es kein Brot gibt. Dass wir uns Gott wünschen, beweist nicht, dass es ihn nicht gibt.",
      "Die Bibel warnt selbst: „Du sollst dir kein Gottesbild machen“ (Ex 20,4). Gott ist <b>größer</b> als unsere Bilder.",
      "Der Glaube sagt umgekehrt: Gott hat den Menschen nach <b>seinem</b> Bild geschaffen (Gen 1,27)."],
     ("Der Mensch denkt sich Gott aus. Gott ist nur ein Spiegelbild von den Wünschen des Menschen (Projektion).",
      "wie ein Beamer, der ein Bild an die Wand wirft",
      "Ein Wunsch beweist nicht, dass es Gott nicht gibt. Auch die Bibel warnt vor selbstgemachten Gottesbildern (Ex 20,4).")),
    ("M", "Karl Marx", "1818–1883", "Gesellschaft: Wie leben die Menschen zusammen?",
     ["Zur Zeit von Marx sind viele Fabrikarbeiter sehr arm. Sie arbeiten hart und haben fast nichts.",
      "Die Religion sagt ihnen: Im Himmel wird alles gut. Darum wehren sie sich nicht gegen das <b>Unrecht</b>.",
      "Marx sagt: Religion <b>vertröstet</b>. Davon profitieren die Reichen und Mächtigen."],
     "Wie ein Schmerzmittel (Opium): Der Schmerz wird kleiner – aber die Krankheit bleibt.",
     RK.QM, "Marx, Zur Kritik der Hegelschen Rechtsphilosophie, 1844",
     ["Marx hat recht: Religion wurde manchmal <b>missbraucht</b>, um Arme ruhig zu halten.",
      "Aber die Bibel ist auf der Seite der Armen: Die Propheten kämpfen gegen Unrecht. Maria singt: Gott „stürzt die Mächtigen vom Thron und erhöht die Niedrigen“ (Lk 1,52).",
      "Die Kirche kämpft für Gerechtigkeit: Caritas, katholische Soziallehre (schon 1891 für die Rechte der Arbeiter). Die Hoffnung auf den Himmel gibt <b>Kraft</b>, die Welt zu verbessern (GS 21)."],
     ("Religion vertröstet die armen Menschen auf den Himmel. Darum wehren sie sich nicht gegen das Unrecht auf der Erde.",
      "wie ein Schmerzmittel (Opium): Der Schmerz wird kleiner, aber die Ursache bleibt",
      "Religion wurde manchmal missbraucht. Aber Glaube kämpft auch für Gerechtigkeit: Propheten, Lk 1,52, Caritas.")),
    ("Fr", "Sigmund Freud", "1856–1939", "Psychologie: Was passiert in der Seele?",
     ["Kleine Kinder haben Angst und suchen Schutz beim Vater.",
      "Auch Erwachsene haben Angst: vor Krankheit, vor Unglück, vor dem Tod. Darum wünschen sie sich einen starken Vater im Himmel.",
      "Freud sagt: Religion ist eine <b>Illusion</b> – eine Vorstellung, die aus einem starken Wunsch kommt."],
     "Wie ein Kind, das sich im Dunkeln einen Beschützer wünscht.",
     RK.QFr, "Freud, Die Zukunft einer Illusion, 1927",
     ["Freud hat recht: Es gibt Glauben, der nur aus <b>Angst</b> besteht. Auch Christen sagen: Das ist kein guter Glaube. „Furcht ist nicht in der Liebe“ (1 Joh 4,18).",
      "Aber: Ein Wunsch sagt nichts darüber, ob etwas <b>wahr</b> ist. Und auch Unglaube kann ein Wunsch sein („Ich will keinen Gott über mir“).",
      "Gott ist im Glauben kein Kindertraum. Er traut dem Menschen etwas zu und ruft ihn zur <b>Verantwortung</b>."],
     ("Religion kommt aus der Angst und dem Wunsch nach einem beschützenden Vater. Religion ist eine Illusion.",
      "wie ein Kind, das sich im Dunkeln einen Beschützer wünscht",
      "Glaube aus Angst ist nicht gut – da hat Freud recht. Aber ein Wunsch beweist nichts. Auch Unglaube kann ein Wunsch sein."))]

POS = [("th", "Theismus", "griech. <i>theos</i> = Gott", GREEN,
        "Es gibt <b>einen persönlichen Gott</b>. Er hat die Welt geschaffen, er kennt mich, ich kann mit ihm sprechen (beten). So glauben Christen, Juden und Muslime.",
        "Gott gibt es. Er hat die Welt geschaffen und kennt jeden Menschen.", "„Ich glaube, dass Gott mich kennt.“"),
       ("at", "Atheismus", "<i>a-theos</i> = ohne Gott", RED,
        "Es gibt <b>keinen Gott</b>. Die Welt erklärt sich ohne ihn. Viele Atheisten leben trotzdem nach festen Werten.",
        "Es gibt keinen Gott. Die Welt erklärt sich ohne ihn.", "„Für mich gibt es keinen Gott.“"),
       ("ag", "Agnostizismus", "<i>a-gnosis</i> = Nicht-Wissen", VIOLET,
        "Ob es Gott gibt, <b>kann man nicht wissen</b>. Manche Agnostiker suchen weiter, anderen ist es egal. (Wort von Thomas H. Huxley, 1869)",
        "Man kann nicht wissen, ob es Gott gibt.", "„Keine Ahnung, ob es Gott gibt – das kann niemand wissen.“"),
       ("na", "Neuer Atheismus", "seit etwa 2006, z. B. Richard Dawkins", BLUE,
        "Nur was die <b>Naturwissenschaft</b> beweisen kann, ist wahr. Religion ist unvernünftig und <b>schädlich</b>. Er kämpft aktiv gegen Religion. Er sieht nur durch <i>ein</i> Fenster.",
        "Nur was die Naturwissenschaft beweist, ist wahr. Religion ist schädlich und soll weg.", "„Was man nicht messen kann, gibt es nicht.“")]

MERKSATZ = "Religionskritik zeigt, wo Religion falsch verstanden oder missbraucht wird. Sie beweist aber nicht, dass es Gott nicht gibt."
SELBST_M = "Die Kirche sagt selbst: Auch Christen sind schuld, wenn Menschen nicht glauben – wenn sie den Glauben schlecht erklären oder anders leben, als sie glauben (GS 19). Gesunde Kritik hilft dem Glauben."
ANTW_M = "Christen sollen ruhig und freundlich Gründe für ihren Glauben nennen (1 Petr 3,15–16). Glaube und Vernunft gehören zusammen."


def muster(rows):
    return "<br>".join(f"<b>{a}:</b> {b}" for a, b in rows)


# ------------------------------------------------------------------ Lernweg (Schüler)
def lernweg():
    d = K.LDeck(RK.SLUG, "Ist Religion nur Menschenwerk?", "Religionskritik · Religion Kl. 10", gates=True, abgabe=True,
                total_text="Zum Schluss: Weiter zur Abgabe (nächste Folie).")
    d.add("Ist Religion nur Menschenwerk?", d.titel("Religion · Klasse 10 · Lernweg", "Ist Religion nur<br>Menschenwerk?", "Religionskritik: Feuerbach, Marx, Freud – und was der Glaube antwortet",
        RK.i_titel("t"), ["Arbeite Schritt für Schritt. Manche Folien öffnen sich erst, wenn die Aufgabe erledigt ist.",
                          'Gelbes Schild <span class="mini y">Hefteintrag</span>: Schreibe jetzt in deinen Hefteintrag.',
                          "Keine Idee? Tippe auf <b>Musterlösung</b> – und schreibe sie ab.",
                          "Bewertet wird deine <b>Begründung</b> – nicht deine Meinung."], name=True) + OVCSS)
    st = ["„Gott ist nur das Spiegelbild des Menschen.“", "„Religion ist Opium des Volkes.“", "„Glaube ist Wunschdenken.“"]
    body = '<p class="lead">Drei Sätze über Religion. Was meinst du spontan? (Keine Bewertung.)</p>' + "".join(
        f'<div style="background:#fff;border:3px solid #2d2a26;border-radius:14px;padding:8px 16px;margin-bottom:10px;box-shadow:4px 4px 0 #2d2a26"><b style="font-size:22px">{s}</b>'
        '<div class="picks" style="margin:6px 0 0">' + "".join(f'<button class="pick">{o}</button>' for o in ["stimme zu", "teils", "stimme nicht zu"]) + "</div></div>" for s in st)
    body += tog("Wer hat das gesagt?", "Diese Sätze kommen von <b>Feuerbach</b>, <b>Marx</b> und <b>Freud</b>. Heute lernst du sie kennen – und was der Glaube ihnen antwortet.")
    d.add("Einstieg: Was meinst du?", body)
    # Was ist Religionskritik?
    blick = "".join(
        f'<div style="flex:1;background:#fff;border:3px solid #2d2a26;border-top:10px solid {c};border-radius:14px;box-shadow:4px 4px 0 #2d2a26;padding:10px 14px;text-align:center">'
        f'<div style="height:150px">{RK.ICON[k]("w" + k)}</div><b style="font-size:22px">{n}</b><div style="font-size:19px">{b}</div></div>'
        for k, n, b, c in [("F", "Philosophie", "Wie denkt der Mensch?<br><i>Feuerbach</i>", BLUE), ("M", "Gesellschaft", "Wie leben Menschen zusammen?<br><i>Marx</i>", RED),
                           ("Fr", "Psychologie", "Was passiert in der Seele?<br><i>Freud</i>", GREEN)])
    d.add("Was ist Religionskritik?", '<p class="lead"><b>Kritik</b> heißt: genau prüfen – nicht einfach schimpfen. <b>Religionskritik</b> fragt: '
          'Gibt es Gott wirklich – oder hat der Mensch ihn <b>erfunden</b>? Sie schaut aus drei Blickwinkeln auf die Religion:</p>'
          f'<div style="display:flex;gap:18px">{blick}</div>'
          '<p class="hint" style="font-size:19px;margin-top:12px">Alle drei sagen: Religion ist nur <b>Menschenwerk</b>. Auf den nächsten Folien prüfst du: Was ist dran? Und was antwortet der Glaube?</p>')
    # Je Kritiker eine Folie
    for i, (k, name, jahre, blickw, gi, bild, zit, quelle, antw, mu) in enumerate(KR, 1):
        left = (f'<p class="lead" style="margin-bottom:8px"><b>{name}</b> ({jahre}) · Blickwinkel: <b>{blickw}</b></p>'
                + "".join(f'<p style="font-size:21px;margin:0 0 7px">{p}</p>' for p in gi)
                + f'<p style="font-size:20px;margin:0 0 8px;background:#fff4cf;border-radius:10px;padding:6px 12px"><b>Bild:</b> {bild}</p>'
                + f'<div class="bq" style="font-size:17px;padding:8px 14px;margin:0">{zit}<cite>{quelle}</cite></div>')
        right = (f'<div style="background:#fff4cf;border:3px solid #e0a526;border-radius:14px;padding:10px 14px;font-size:18px;line-height:1.32">'
                 f'<b style="font-size:21px">Was antwortet der Glaube?</b>' + "".join(f"<p style='margin:6px 0 0'>{a}</p>" for a in antw) + '</div>'
                 + mtog(muster([("Blickwinkel", blickw.split(":")[0]), ("Grundidee", mu[0]), ("Bild", mu[1]), ("Antwort des Glaubens", mu[2])])))
        d.add(f"Kritiker {i}: {name}", A.two(left, right, "0.95"), ab=None)
        d.slides[-1] = d.slides[-1].replace("</section>", badge(f"Hefteintrag · Feld {i}") + "</section>")
    # Zuordnen + Zitate (aus Version 1)
    d.add("Aufgabe 1 · Wer sagt was?", '<p class="lead">Ziehe jede Karte zum richtigen Denker.</p>' + d.zones("wer",
        [("F", "Feuerbach", "Projektion", BLUE), ("M", "Marx", "Opium des Volkes", RED), ("Fr", "Freud", "Illusion", GREEN)],
        [("Gott ist ein Spiegelbild des Menschen.", "F"), ("Wie ein Beamer", "F"), ("Gott ist größer als unsere Bilder (Ex 20,4).", "F"),
         ("Religion vertröstet auf den Himmel.", "M"), ("Wie ein Schmerzmittel", "M"), ("Glaube kämpft für Gerechtigkeit (Lk 1,52).", "M"),
         ("Wunsch nach einem beschützenden Vater", "Fr"), ("Angst wie ein kleines Kind", "Fr"), ("Furcht ist nicht in der Liebe (1 Joh 4,18).", "Fr")], "three",
        "Die Karten mit Bibelstellen sind die <b>Antworten des Glaubens</b> auf den jeweiligen Kritiker."), gate=True)
    d.add("Aufgabe 2 · Original-Zitate", d.mc("zit", [(RK.QF, ["Feuerbach", "Marx", "Freud"], 0), (RK.QM, ["Feuerbach", "Marx", "Freud"], 1),
        (RK.QFr, ["Feuerbach", "Marx", "Freud"], 2)], 1, "Feuerbach 1841 · Marx 1844 · Freud 1927."), gate=True)
    # Positionen
    d.add("Glauben, Nichtglauben, Nichtwissen", d.flips([(RK.i_pos(k, "p" + k), t, s, b) for k, t, s, _, b, _, _ in POS],
        "Tippe auf jede Karte. Diese Fachbegriffe brauchst du für den Hefteintrag.").replace("flipgrid three", "flipgrid four")
        + mtog(muster([(t, f"{m} <i>Beispiel:</i> {bs}") for _, t, _, _, _, m, bs in POS])))
    d.slides[-1] = d.slides[-1].replace("</section>", badge("Hefteintrag · Feld 4") + "</section>")
    d.add("Aufgabe 3 · Wer denkt wie?", '<p class="lead">Ordne jede Aussage einer Position zu.</p>' + d.zones("pos",
        [(k, t, "", c) for k, t, _, c, _, _, _ in POS], RK.JUG, "four",
        "<b>Achtung:</b> Anna zweifelt – und bleibt trotzdem Theistin. Zweifel gehört zum Glauben dazu. Mert und Sofia sind beide Atheisten, aber Sofia lässt nur Messbares gelten und kämpft gegen Religion."), gate=True)
    d.add("Aufgabe 4 · Die Argumente-Waage", '<p class="lead">Was ist an der Kritik dran? Wo hat sie Grenzen? Ziehe jede Karte auf die richtige Seite.</p>' + d.zones("waage",
        [("b", "Da hat die Kritik einen Punkt", "berechtigt", GREEN), ("g", "Hier stößt die Kritik an Grenzen", "Rückfrage", RED)], RK.WAAGE, "two",
        f"<b>Merke:</b> {MERKSATZ}"), gate=True)
    # Kirche übt Selbstkritik
    left = ('<p class="lead"><b>Gesunde Kritik:</b> Die Kirche sagt nicht einfach „Die Kritiker sind schuld“. Sie fragt auch: <b>Was machen wir selbst falsch?</b></p>'
            f'<div class="bq" style="font-size:21px">{RK.GS19}<cite>vereinfacht nach dem Konzilstext „Gaudium et spes“ Nr. 19 (1965)</cite></div>'
            '<p style="font-size:20px;margin:0">Beispiele: Christen reden von Nächstenliebe, aber grenzen andere aus. Die Kirche hat Unrecht vertuscht (z. B. Missbrauch). '
            'Gott wird als strenger Aufpasser dargestellt. Im Jahr 2000 hat Papst Johannes Paul II. öffentlich um <b>Vergebung</b> für Schuld von Christen gebeten.</p>')
    right = (d.mc("selbst", [("Was sagt das Konzil?", ["Nur die Atheisten sind schuld.", "Auch Christen können schuld sein, wenn Menschen nicht glauben.", "Atheismus hat keine Ursachen."], 1)], 1)
             + mtog(SELBST_M))
    d.add("Kirche übt Selbstkritik", A.two(left, right, "0.8"), gate=True)
    d.slides[-1] = d.slides[-1].replace("</section>", badge("Hefteintrag · Feld 5") + "</section>")
    # Wie antworten Christen?
    wege = [("1", "Ruhig bleiben, Gründe nennen", f"{RK.P3} (1 Petr 3,15). Und weiter: „Antwortet bescheiden und ehrfürchtig“ (1 Petr 3,16)."),
            ("2", "Glaube und Vernunft gehören zusammen", "Papst Johannes Paul II.: „Glaube und Vernunft sind wie die beiden Flügel, mit denen sich der menschliche Geist zur Betrachtung der Wahrheit erhebt“ (Fides et ratio, 1998). Denk an die „Zwei Fenster“."),
            ("3", "Kritik ernst nehmen", "Wo die Kritik recht hat, sagen Christen: Stimmt, das müssen wir ändern. Wo sie zu weit geht, sagen sie: Das beweist nicht, dass es Gott nicht gibt.")]
    body = "".join(
        f'<div style="display:flex;gap:14px;align-items:flex-start;background:#fff;border:3px solid #2d2a26;border-radius:14px;box-shadow:4px 4px 0 #2d2a26;padding:8px 14px;margin-bottom:10px">'
        f'<span style="flex:none;width:40px;height:40px;border-radius:50%;background:#ffe9a8;border:3px solid #2d2a26;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:22px">{n}</span>'
        f'<div style="font-size:20px;line-height:1.3"><b>{t}:</b> {x}</div></div>' for n, t, x in wege)
    body += d.mc("antw", [("Was verlangt 1 Petr 3,15 von Christen?", ["Kritik einfach ignorieren", "Gründe für den Glauben nennen können", "nicht mit Atheisten reden"], 1)], 1)
    body += mtog(ANTW_M)
    d.add("Wie antworten Christen auf Kritik?", body, gate=True)
    d.slides[-1] = d.slides[-1].replace("</section>", badge("Hefteintrag · Feld 6") + "</section>")
    # Stellungnahme
    d.add("Aufgabe 5 · Deine Stellungnahme", d.write("stell", "Aufgabe 5: Stellungnahme",
        "Wähle Feuerbach, Marx oder Freud. <b>Nimm Stellung</b> (3–5 Sätze): Was ist an seiner Kritik richtig? Was antwortet der Glaube? Was denkst du?",
        "<b>Beispiel (Marx):</b> Ich wähle Marx. Er sagt, dass Religion die Armen auf den Himmel vertröstet. Da hat er recht: Religion wurde manchmal missbraucht. "
        "Aber Glaube kann auch Kraft geben, gegen Unrecht zu kämpfen, z. B. bei der Caritas. Ich finde seine Kritik wichtig, aber sie beweist nicht, dass es Gott nicht gibt.",
        6, 100, ["Ich wähle …", "Er sagt, dass …", "Da hat er recht, weil …", "Der Glaube antwortet: …", "Ich finde …, weil …"]), gate=True)
    d.slides[-1] = d.slides[-1].replace("</section>", badge("Hefteintrag · Feld 7: Merksatz") + "</section>")
    d.add("Exit-Quiz", d.exit([
        ("Welcher Begriff gehört zu Feuerbach?", ["Projektion", "Opium", "Illusion"], 0),
        ("Was kritisiert Marx vor allem?", ["Religion vertröstet und lässt Unrecht bestehen.", "Religion ist zu modern.", "Religion ist zu teuer."], 0),
        ("„Ob es Gott gibt, kann man nicht wissen.“ Das ist …", ["Theismus", "Agnostizismus", "neuer Atheismus"], 1),
        ("Was sagt die Kirche in „Gaudium et spes“ 19?", ["Auch Christen können schuld sein, wenn Menschen nicht glauben.", "Kritik ist verboten.", "Atheisten sind böse."], 0),
        ("Was beweist Religionskritik NICHT?", ["dass Religion missbraucht werden kann", "dass es Gott nicht gibt", "dass Gottesbilder Wünsche spiegeln können"], 1)]), gate=True)
    d.add("Abgabe", d.abgabe_slide())
    return d


# ------------------------------------------------------------------ Hefteintrag (2 Seiten A4 quer)
def lines(n, sol_txt=None):
    if sol_txt is not None:
        return f'<div class="sol" style="font-size:10pt;line-height:1.45;border-bottom:1.2px solid #b8a98f;padding-bottom:1mm;min-height:{n*7.2:.1f}mm">{sol_txt}</div>'
    return "".join('<div style="border-bottom:1.2px solid #b8a98f;height:7.2mm"></div>' for _ in range(n))


def lab(t):
    return f'<div style="font-weight:700;font-size:9.6pt;margin-top:1.6mm;color:#5d5348">{t}</div>'


def fnum(n, t, col, sub=""):
    s = f'<span style="font-size:8.5pt;color:#7a6f62;font-weight:400"> · {sub}</span>' if sub else ""
    return (f'<div style="border-bottom:4px solid {col};padding-bottom:1mm;margin-bottom:.5mm"><span style="display:inline-block;width:6mm;height:6mm;border-radius:50%;background:#ffe9a8;'
            f'border:1.5px solid #2d2a26;text-align:center;line-height:5.6mm;font-size:9pt;font-weight:700;margin-right:1.5mm">{n}</span><b style="font-size:12pt">{t}</b>{s}</div>')


def heft(sol):
    S = sol
    # Seite 1: drei Kritiker
    cols = ""
    for i, (k, name, jahre, blickw, gi, bild, zit, quelle, antw, mu) in enumerate(KR, 1):
        col = [BLUE, RED, GREEN][i - 1]
        cols += (f'<div class="box" style="flex:1;padding:2.5mm 3.5mm;display:flex;flex-direction:column">'
                 f'<div style="display:flex;align-items:center;gap:2mm">{fnum(i, name, col, "Folie " + str(3 + i))}</div>'
                 + lab("Blickwinkel:") + (lines(1, blickw.split(":")[0]) if S else lines(1))
                 + lab("Grundidee (in eigenen Worten):") + (lines(4, mu[0]) if S else lines(4))
                 + lab("Bild / Vergleich:") + (lines(1, mu[1]) if S else lines(2))
                 + lab("Was antwortet der Glaube?") + (lines(5, mu[2]) if S else lines(5)) + "</div>")
    p1 = (f'<div style="text-align:center;margin:0 0 2mm"><span style="display:inline-block;border:3px solid #2d2a26;border-radius:50%;background:#ffe9a8;padding:2mm 10mm;font-weight:700;font-size:13pt">'
          'Religionskritik: Ist Religion nur Menschenwerk?</span></div>'
          '<p class="small" style="margin:0 0 2mm;text-align:center">Religionskritik fragt: Gibt es Gott wirklich – oder hat der Mensch ihn erfunden? Drei Kritiker, drei Blickwinkel:</p>'
          f'<div style="display:flex;gap:4mm;flex:1">{cols}</div>')
    # Seite 2: Positionen + Selbstkritik + Antwort + Merksatz
    pos = ""
    for k, t, s, col, b, m, bs in POS:
        pos += (f'<div class="box" style="padding:2mm 3mm;border-top:5px solid {col}"><b style="font-size:11.5pt">{t}</b> <span style="font-size:8.5pt;color:#7a6f62">{s}</span>'
                + lab("Das bedeutet:") + (lines(3, m) if S else lines(3)) + lab("Beispielsatz:") + (lines(2, bs) if S else lines(2)) + "</div>")
    p2 = (f'<div style="display:flex;gap:4mm;flex:1">'
          f'<div style="flex:1.25;display:flex;flex-direction:column">{fnum(4, "Glauben – Nichtglauben – Nichtwissen", VIOLET, "Folie 9")}'
          f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm;margin-top:2mm">{pos}</div></div>'
          f'<div style="flex:1;display:flex;flex-direction:column;gap:3mm">'
          f'<div class="box" style="padding:2mm 3mm">{fnum(5, "Gesunde Kritik: Kirche übt Selbstkritik", GOLD, "Folie 12")}'
          + lab("Was sagt die Kirche über ihre eigene Schuld? Ein Beispiel:") + (lines(5, SELBST_M) if S else lines(5)) + '</div>'
          f'<div class="box" style="padding:2mm 3mm">{fnum(6, "Wie antworten Christen auf Kritik?", BLUE, "Folie 13")}'
          + (lines(4, ANTW_M) if S else lines(4)) + '</div>'
          f'<div class="box" style="padding:2mm 3mm;background:#fff8e1">{fnum(7, "Merksatz", INK, "Folie 14")}'
          + (lines(3, MERKSATZ) if S else lines(3)) + '</div></div></div>')
    t = " (Lösung)" if sol else ""
    pg1 = K.page("Hefteintrag · Seite 1", "Religionskritik – die drei Kritiker" + t, p1, "", name=not sol, land=True, foot="Klasse 10 · Religionskritik · Hefteintrag 1/2")
    pg2 = K.page("Hefteintrag · Seite 2", "Glauben, Nichtglauben – und die Antwort des Glaubens" + t, p2, "", name=False, land=True, foot="Klasse 10 · Religionskritik · Hefteintrag 2/2")
    return [pg1.replace('class="page land"', 'class="page land" style="display:flex;flex-direction:column"'), pg2]


# ------------------------------------------------------------------ Lehrkraft-Folien (aus Version 2, Texte angepasst)
def lehrkraft():
    d = V2.lehrkraft()
    rep = [(3, "Gelbes Schild <span class=\"mini y\">Mindmap</span>: Feld in die Mindmap eintragen.", "Gelbes Schild <span class=\"mini y\">Hefteintrag</span>: in den Hefteintrag schreiben (Musterlösung hilft)."),
           (3, "Die Mindmap ist euer Hefteintrag – sie geht mit nach Hause.", "Der Hefteintrag (2 Seiten) geht mit nach Hause."),
           (4, "Hilfe: Mindmap Felder 5–7 und die Argumente-Waage (Folie 9).", "Hilfe: Hefteintrag (Antworten des Glaubens) und die Argumente-Waage (Folie 11)."),
           (6, "<b>Mindmap · Feld 8:</b><ol><li>Schreibe <b>einen</b> Satz: Ist Religion nur Menschenwerk? Deine Meinung mit einem „weil“.</li>"
               "<li>Die Mindmap kommt ins Heft – sie ist euer Hefteintrag.</li></ol>",
            "<b>Zum Mitnehmen:</b><ol><li>Hefteintrag vollständig? Feld 7: Merksatz.</li><li>Der Hefteintrag kommt ins Heft.</li></ol>")]
    for i, a, b in rep:
        assert a in d.slides[i], (i, a)
        d.slides[i] = d.slides[i].replace(a, b)
    return d


def verlauf():
    rows = [("5'", "Ankommen", "Ritual. Hefteintrag (2 Seiten A4 quer, Vorder-/Rückseite) austeilen, iPads bereit.", "Plenum", "Hefteintrag"),
            ("10'", "Einstieg", "LK-Folie 1: „Warum glauben Menschen an Gott?“ – sammeln, nicht bewerten (Tafel: dafür / dagegen). Folien 2–3: Karten aufdecken.", "Plenum", "LK-Folien 1–3"),
            ("3'", "Überleitung", "LK-Folie 4: Leitfrage, QR scannen, gelbe Schilder und Musterlösungen erklären.", "Plenum", "LK-Folie 4"),
            ("42'", "Lernweg (Selbstarbeit)", "iPad-Folien 1–16. Hefteintrag: Felder 1–3 (Folien 4–6, je Kritiker), Feld 4 (Folie 9), Feld 5 (Folie 12), Feld 6 (Folie 13), "
             "Feld 7 Merksatz (Folie 14). Wer keine Idee hat, schreibt die Musterlösung ab. Exit-Quiz, Abgabe.", "EA, bei Bedarf PA", "iPad, Hefteintrag"),
            ("15'", "Debatte", "LK-Folien 5–6: Meinungslinie (auch per Zettel) · Teams losen · 4' Vorbereitung mit dem Hefteintrag · 7' Debatte · Meinungslinie erneut.", "GA / Plenum", "LK-Folien 5–6"),
            ("5'", "Abschluss", "LK-Folie 7: Merksatz; Hefteintrag ins Heft.", "Plenum", "LK-Folie 7"),
            ("10'", "Reserve", "Bei Zeitnot: Aufgabe 2 (Zitate) und Stellungnahme überspringen (Gates: „Lösung zeigen“); Debatte eine Runde; Rest des Hefteintrags als Hausaufgabe.", "", "")]
    tbl = '<table class="t vp"><tr><th>Zeit</th><th>Phase</th><th>Inhalt / Impuls</th><th>Sozialform</th><th>Material</th></tr>' + "".join(
        f"<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d_}</td><td>{e}</td></tr>" for a, b, c, d_, e in rows) + "</table>"
    return K.page("Verlaufsplan · Do 10.12.2026 · 5./6. Stunde (Version 3)", "Ist Religion nur Menschenwerk? – Religionskritik",
        '<p class="small"><b>Konzept:</b> Ein Hefteintrag auf zwei Seiten statt Arbeitsblättern. Große Kästen mit Leitwörtern (Blickwinkel, Grundidee, Bild, Antwort des Glaubens, Das bedeutet …). '
        'Zu jedem Feld gibt es im Lernweg eine Musterlösung zum Abschreiben. Sprache sehr einfach. Zu jedem Kritiker die Antwort des Glaubens; dazu Selbstkritik der Kirche (GS 19) und 1 Petr 3,15.</p>'
        '<p class="small"><b>Zentrale Idee:</b> Religionskritik beschreibt oft treffend, wie Religion verzerrt oder missbraucht wird; sie beweist aber nicht, dass Gott nicht existiert. '
        'Christen nehmen sie ernst und begründen ihren Glauben (GS 19–21; KKK 2123–2128; 1 Petr 3,15; Fides et ratio).</p>'
        '<p class="small"><b>Kompetenzerwartung (LB 2):</b> Feuerbach, Marx und Freud <b>erklären</b>; Theismus, Atheismus, Agnostizismus und neuen Atheismus <b>unterscheiden</b>; '
        'Antworten des Glaubens <b>darstellen</b>; Religionskritik <b>beurteilen</b> und in der Debatte <b>Stellung nehmen</b>.</p>' + tbl +
        '<p class="small" style="margin-top:2mm"><b>Sensibel:</b> Niemand muss sein Bekenntnis offenlegen; Teams gelost; Recht auf „Ich passe“; bewertet wird die Begründung, nie die Meinung. '
        '<b>Quellen geprüft:</b> Ex 20,4; Gen 1,27; Lk 1,52; 1 Joh 4,18; 1 Petr 3,15–16; GS 19 und 21; Fides et ratio, Einleitung (1998); Vergebungsbitte Johannes Pauls II. am 12.03.2000; Rerum novarum (1891).</p>',
        RK.i_titel("hv3"), name=False, foot="Klasse 10 · Verlaufsplan (Version 3)")


if __name__ == "__main__":
    d = lernweg(); open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(d.html())
    lk = lehrkraft(); os.makedirs(os.path.join(OUT, "lehrkraft"), exist_ok=True)
    open(os.path.join(OUT, "lehrkraft", "index.html"), "w", encoding="utf-8").write(lk.html())
    print(len(d.slides), "Lernweg-Folien;", len(lk.slides), "Lehrkraft-Folien")
    if len(sys.argv) > 1:
        od = sys.argv[1]; os.makedirs(od, exist_ok=True)
        K.pdf(K.doc(heft(False), "Hefteintrag"), os.path.join(od, "Hefteintrag_Religionskritik_Kl10.pdf"), landscape=True)
        K.pdf(K.doc(heft(True), "Hefteintrag Loesung"), os.path.join(od, "Hefteintrag_Religionskritik_Kl10_Loesung.pdf"), landscape=True)
        K.pdf(K.doc([verlauf()], "Verlaufsplan"), os.path.join(od, "Verlaufsplan_Religionskritik_Kl10_v3.pdf"))
