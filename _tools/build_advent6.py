"""Adventstagebuch Klasse 6 (GAMS): Übersicht + 3 Quiz-Seiten (ohne Audio, Schüler lesen selbst).
Aufruf: python3 _tools/build_advent6.py  →  gams/kl6-adventstagebuch/<seite>/index.html
Woche 1 verweist auf die bestehende Einheit gams/kl6-advent/."""
import base64, io, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from build_advent34 import JS, slide, q, order, multi

OUT = os.path.join(ROOT, "gams", "kl6-adventstagebuch")

def font(path, fam, weight=400, style="normal"):
    """Font auf Latin-1 + Typografie verkleinern und als data-URL einbetten."""
    from fontTools import subset
    from fontTools.ttLib import TTFont
    f = TTFont(path)
    opts = subset.Options(); opts.flavor = "woff"; opts.layout_features = ["kern", "liga"]
    s = subset.Subsetter(opts)
    s.populate(unicodes=list(range(0x20, 0x7F)) + list(range(0xA0, 0x100)) + [0x2013, 0x2014, 0x2018, 0x2019, 0x201A, 0x201C, 0x201D, 0x201E, 0x2026, 0x2039, 0x203A, 0x2192, 0x00B7])
    s.subset(f); b = io.BytesIO(); f.flavor = "woff"; f.save(b)
    return (f'@font-face{{font-family:{fam};font-weight:{weight};font-style:{style};'
            f'src:url(data:font/woff;base64,{base64.b64encode(b.getvalue()).decode()}) format("woff")}}')

GF = "/usr/share/fonts/truetype/google-fonts/ofl/crimsontext/"; IF = "/usr/share/fonts/opentype/inter/"
FONTS = (font(GF + "CrimsonText-Regular.ttf", "Crimson") + font(GF + "CrimsonText-Italic.ttf", "Crimson", 400, "italic")
         + font(GF + "CrimsonText-SemiBold.ttf", "Crimson", 600) + font(IF + "Inter-Regular.otf", "Inter")
         + font(IF + "Inter-SemiBold.otf", "Inter", 600))

CSS = """
:root{--ink:#262320;--muted:#6b645c;--paper:#f7f4ee;--card:#fff;--line:#d9d2c6;--acc:#5b3f7d;--ok:#2f6b3a;--okbg:#e6f1e4;--bad:#a2412f;--badbg:#f7e3dd}
*{box-sizing:border-box}html,body{margin:0}
body{font-family:Inter,system-ui,sans-serif;color:var(--ink);background:var(--paper);font-size:18px;line-height:1.55;-webkit-text-size-adjust:100%}
header{position:sticky;top:0;z-index:5;background:rgba(247,244,238,.96);border-bottom:1px solid var(--ink);padding:12px 18px}
.top{max-width:860px;margin:0 auto;display:flex;align-items:center;gap:12px}
.top b{font-family:Crimson,serif;font-weight:600;font-size:21px}.top small{display:block;font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.dots{margin-left:auto;display:flex;gap:6px}.dots i{width:10px;height:10px;border-radius:50%;border:1px solid var(--ink);background:transparent}.dots i.on{background:var(--acc);border-color:var(--acc)}.dots i.done{background:var(--ink)}
main{max-width:860px;margin:0 auto;padding:22px 16px 110px}
.slide{display:none;background:var(--card);border:1px solid var(--ink);border-radius:14px;padding:26px 28px}.slide.on{display:block}
h1{font-family:Crimson,serif;font-weight:400;font-size:clamp(38px,7vw,58px);line-height:1;margin:6px 0 12px}
h2{font-family:Crimson,serif;font-weight:600;font-size:clamp(26px,4.6vw,34px);line-height:1.1;margin:0 0 14px}
.kick{font-size:12px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--acc)}
.sub{font-family:Crimson,serif;font-style:italic;font-size:22px;color:#4a453f;margin:0 0 18px}
.bible{font-family:Crimson,serif;font-style:italic;font-size:22px;line-height:1.35;border-left:4px solid var(--acc);padding:4px 0 4px 16px;margin:14px 0}
.bible small{font-family:Inter;font-style:normal;font-size:13px;color:var(--muted);margin-left:6px}
.read p{margin:0 0 12px}
.box{background:#f3eff7;border-radius:10px;padding:12px 16px;margin:14px 0;font-size:16px}
.legend{font-size:14px;color:var(--muted)}
button{font:inherit;font-weight:600;cursor:pointer;border:1px solid var(--ink);border-radius:10px;background:#fff;color:var(--ink);padding:10px 16px;font-size:16px;touch-action:manipulation}
button:active{transform:translateY(1px)}
.main{background:var(--ink);color:#fff}
.q{margin:18px 0;padding-top:14px;border-top:1px solid var(--line)}.q:first-of-type{border-top:0;padding-top:0}
.q p{margin:0 0 10px;font-weight:600}
.opts{display:flex;flex-wrap:wrap;gap:10px}.opts button{font-weight:400}
.opts button.r,.chips button.r{background:var(--okbg);border-color:var(--ok);color:var(--ok);font-weight:600}
.opts button.w,.chips button.w{background:var(--badbg);border-color:var(--bad);color:var(--bad)}
.fb{margin-top:8px;font-size:15px;min-height:1px}.fb.ok{color:var(--ok)}.fb.bad{color:var(--bad)}
.order>p,.multi>p{margin:0 0 6px}
.slots{display:flex;flex-direction:column;gap:8px;margin:10px 0}
.slot{min-height:50px;border:1px dashed #a69d90;border-radius:10px;padding:10px 12px;display:flex;gap:12px;align-items:center;background:#fff;font-size:16px}
.slot b{flex:none;width:28px;height:28px;border-radius:50%;border:1px solid var(--acc);color:var(--acc);font-size:14px;display:flex;align-items:center;justify-content:center}
.slot.r{border-style:solid;border-color:var(--ok);background:var(--okbg)}.slot.w{border-style:solid;border-color:var(--bad);background:var(--badbg)}
.pool{display:flex;flex-direction:column;gap:8px}.pool button{text-align:left;font-weight:400}.pool button.used{visibility:hidden}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin:10px 0}.chips button{font-weight:400;text-align:left}.chips button.sel{background:#f3eff7;border-color:var(--acc);box-shadow:inset 0 0 0 1px var(--acc)}
.row{display:flex;flex-wrap:wrap;gap:10px;margin-top:12px;align-items:center}
.end{text-align:center}.score{font-family:Crimson,serif;font-size:60px;line-height:1;color:var(--acc);margin:10px 0}
.diary{display:flex;gap:14px;align-items:center;border-top:1px solid var(--line);padding-top:16px;text-align:left;margin-top:18px;font-size:16px}
.diary svg{width:40px;height:40px;flex:none}
nav{position:fixed;left:0;right:0;bottom:0;background:rgba(247,244,238,.97);border-top:1px solid var(--ink);padding:10px 16px}
nav div{max-width:860px;margin:0 auto;display:flex;justify-content:space-between;gap:10px}
nav button{min-width:130px}nav button:disabled{opacity:.3}
a.back{color:var(--acc);font-size:15px}
.ill{display:block;width:100%;max-width:300px;margin:10px auto 4px}
"""

BOOK = ('<svg viewBox="0 0 24 24" fill="none" stroke="#5b3f7d" stroke-width="1.4" stroke-linejoin="round">'
        '<path d="M3 5h7a2 2 0 0 1 2 2v13a2 2 0 0 0-2-2H3zM21 5h-7a2 2 0 0 0-2 2v13a2 2 0 0 1 2-2h7z"/></svg>')

# Ruhige Linien-Illustrationen
def svg(inner, vb="0 0 300 160"):
    return (f'<svg class="ill" viewBox="{vb}" fill="none" stroke="#5b3f7d" stroke-width="1.6" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{inner}</svg>')
IL = {
 "johannes": svg('<g transform="translate(0 140) scale(1 -1)"><path d="M150 112 C112 104 96 66 114 42 C126 26 174 26 186 42 C204 66 188 104 150 112Z"/><path d="M150 112 L116 52"/><path d="M150 112 L127 38"/><path d="M150 112 L139 30"/><path d="M150 112 L150 28"/><path d="M150 112 L161 30"/><path d="M150 112 L173 38"/><path d="M150 112 L184 52"/><path d="M140 112 h20 v8 h-20z"/></g><path d="M138 120 q4 7 0 10 q-4 -3 0 -10z M162 120 q4 7 0 10 q-4 -3 0 -10z M150 126 q4 7 0 10 q-4 -3 0 -10z" fill="#5b3f7d"/><path d="M40 150 Q70 142 100 150 T160 150 T220 150 T262 148"/>'),
 "gaudete": svg('<path d="M60 130 H240"/>' + "".join(
                 f'<rect x="{x-7}" y="{y}" width="14" height="{130-y}" rx="1.5" fill="{f}"/><path d="M{x} {y} v-5"/>'
                 f'<path d="M{x} {y-24} q7 9 0 16 q-7 -7 0 -16z" fill="#5b3f7d"/>'
                 for x, y, f in [(105, 70, "#fff"), (135, 60, "#fff"), (165, 60, "#f2d3de"), (195, 70, "#fff")])),
 "weihnachten": svg('<path d="M150 22 l5 14 h15 l-12 9 l5 14 l-13 -9 l-13 9 l5 -14 l-12 -9 h15z" fill="#5b3f7d"/>'
                    '<path d="M150 62 V90"/><path d="M70 140 L150 96 L230 140"/><path d="M90 140 V128 M210 140 V128"/>'
                    '<path d="M122 140 l8 -18 h40 l8 18"/><path d="M128 124 q22 -12 44 0"/><path d="M40 140 H260"/>'),
}

def first(kick, title, sub, slug, quote=None):
    qt = f'<div class="bible">{quote[0]}<small>{quote[1]}</small></div>' if quote else ""
    return (f'<section class="slide"><div class="kick">{kick}</div><h1>{title}</h1><p class="sub">{sub}</p>{IL[slug]}{qt}'
            '<p class="legend">Lies die Texte selbst und löse die Aufgaben. Mit <b>Weiter</b> geht es zur nächsten Seite. '
            'Am Ende siehst du, wie viele Aufgaben du beim ersten Versuch richtig hattest.</p></section>')

def end(page, task):
    return (f'<section class="slide end"><div class="kick">Geschafft</div><h2>Gut gemacht!</h2>'
            f'<div class="score" id="score"></div><p>Aufgaben beim ersten Versuch richtig</p>'
            f'<div class="diary">{BOOK}<div><b>Zurück ins Tagebuch, Seite {page}:</b><br>{task}</div></div>'
            f'<p style="margin-top:18px"><a class="back" href="../">Alle Seiten zum Adventstagebuch</a></p></section>')

MLK = ["Matthäus", "Lukas", "beide"]
P = {}
P["johannes"] = ("10. Dezember · Woche 2", "Johannes der Täufer", "Der Wegbereiter in der Wüste",
 ("Stimme eines Rufers in der Wüste: Bereitet den Weg des Herrn!", "Mt 3,3"), 12, "Bist du es? – Schreib deine Meinung zum Zweifeln.", [
 slide("Lesen", "Wer ist Johannes?",
  '<div class="read"><p>Johannes ist der Sohn des Priesters <b>Zacharias</b> und seiner Frau <b>Elisabet</b>. Nach Lukas ist er mit Jesus '
  'verwandt und etwa ein halbes Jahr älter.</p>'
  '<p>Als Erwachsener lebt er in der Wüste. Er trägt ein Gewand aus Kamelhaaren und isst Heuschrecken und wilden Honig. '
  'Viele Menschen kommen zu ihm an den <b>Jordan</b>. Er ruft sie zur Umkehr und tauft sie im Fluss. Auch Jesus lässt sich '
  'von ihm taufen.</p>'
  '<p>Johannes hat keine Angst vor Mächtigen. Weil er König <b>Herodes Antipas</b> öffentlich kritisiert, kommt er ins Gefängnis.</p></div>'
  + q("Wo tauft Johannes?", ["im Jordan", "im See Gennesaret", "im Tempel von Jerusalem"], 0)
  + q("Wie heißen seine Eltern?", ["Josef und Maria", "Zacharias und Elisabet", "Abraham und Sara"], 1)
  + q("Warum kommt Johannes ins Gefängnis?", ["Er hat im Tempel gestohlen.", "Er hat König Herodes kritisiert.", "Er wollte selbst König werden."], 1,
      "Richtig. Johannes sagt die Wahrheit, auch wenn es gefährlich wird.")),
 slide("Aufgabe 1", "Der Weg des Johannes",
  order(["Ein Engel kündigt Zacharias die Geburt eines Sohnes an.", "Johannes wird geboren und bekommt seinen Namen.",
         "Er predigt in der Wüste und tauft im Jordan.", "Er tauft Jesus.", "Aus dem Gefängnis lässt er Jesus fragen: „Bist du es?“"],
        "Bring die Stationen in die richtige Reihenfolge: Tippe eine Karte an, sie rutscht ins nächste freie Feld.")),
 slide("Aufgabe 2", "„Was sollen wir tun?“",
  '<div class="bible">Wer zwei Gewänder hat, der gebe eines davon dem, der keines hat …<small>Lk 3,11</small></div>'
  + multi("Lies Lukas 3,10–14. Was antwortet Johannes? Wähle alle passenden Antworten.",
          ["Wer zwei Gewänder hat, soll eines abgeben.", "Zöllner sollen nicht mehr verlangen, als festgesetzt ist.",
           "Soldaten sollen niemanden misshandeln oder erpressen."],
          ["Alle sollen in die Wüste ziehen.", "Jeder soll ein Tier im Tempel opfern.", "Alle sollen nur noch Heuschrecken essen."],
          "Genau. Johannes verlangt nichts Außergewöhnliches – sondern Gerechtigkeit im ganz normalen Alltag.")),
 slide("Aufgabe 3", "Umkehr und Licht",
  q("„Kehrt um!“ – Das griechische Wort <i>metánoia</i> bedeutet …", ["umdenken und die Richtung ändern", "sich umdrehen und weglaufen", "sich für immer schämen"], 0)
  + q("Johannes sagt über Jesus: „Er muss wachsen, ich aber geringer werden“ (Joh 3,30). Sein Fest ist am 24. Juni. Was passt dazu?",
      ["Ab Ende Juni werden die Tage kürzer, ab Weihnachten wieder länger.", "Im Juni ist es am wärmsten.", "Die Bibel nennt Johannes’ Geburtstag."], 0,
      "Richtig. Das Kirchenjahr erzählt mit dem Licht: Johannes nimmt ab, Christus nimmt zu.")),
 slide("Aufgabe 4", "Johannes in der Kirche",
  q("Wo wird in der Messe das Evangelium vorgelesen?", ["am Altar", "am Ambo", "am Taufbecken"], 1,
    "Richtig. Der Ambo ist der Ort für das Wort Gottes.")
  + '<div class="box">In orthodoxen Kirchen steht vorne eine Bilderwand, die <b>Ikonostase</b>. Darauf ist oft Christus in der Mitte zu sehen – '
    'an seiner Seite bitten zwei Heilige für die Menschen.</div>'
  + q("Wer steht auf diesen Ikonen auf der einen Seite neben Christus – und Johannes der Täufer auf der anderen?", ["Maria", "Petrus", "Mose"], 0,
      "Richtig. Dieses Bild heißt <i>Deesis</i>, „Fürbitte“.")),
 end(12, "Bist du es? – Ist Zweifeln schwacher oder ehrlicher Glaube?"),
])
P["gaudete"] = ("13. Dezember · Woche 3", "Gaudete und Lucia", "Freude und Licht in der Mitte des Advents",
 ("Freut euch im Herrn zu jeder Zeit! Noch einmal sage ich: Freut euch!", "Phil 4,4"), 15, "Mach heute jemandem ein ehrliches Kompliment.", [
 slide("Lesen", "Rosa – ein heller werdendes Violett",
  '<div class="read"><p>Der 3. Adventssonntag heißt nach dem ersten Wort der Eröffnung <b>Gaudete</b>: „Freut euch!“. Mitten in der Zeit des Wartens '
  'wird die Freude schon spürbar. Darum darf der Priester statt Violett ein <b>Rosa</b> tragen, und am Kranz brennt die dritte Kerze.</p>'
  '<p>Rosa gibt es nur an zwei Sonntagen im Jahr: an Gaudete und am Sonntag <b>Laetare</b> in der Mitte der Fastenzeit.</p></div>'
  + q("Was bedeutet <i>Gaudete</i>?", ["Kehrt um!", "Freut euch!", "Wacht auf!"], 1)
  + q("An welchem anderen Sonntag ist Rosa möglich?", ["Pfingsten", "Laetare in der Fastenzeit", "Palmsonntag"], 1)),
 slide("Aufgabe 1", "Die Farben des Kirchenjahres",
  q("Advent und Fastenzeit", ["Violett", "Weiß", "Rot", "Grün"], 0)
  + q("Weihnachten und Ostern", ["Violett", "Weiß", "Rot", "Grün"], 1)
  + q("Pfingsten und Feste von Märtyrern", ["Violett", "Weiß", "Rot", "Grün"], 2, "Richtig. Rot steht für den Heiligen Geist – und für das Blut der Märtyrer.")
  + q("Sonntage im Jahreskreis", ["Violett", "Weiß", "Rot", "Grün"], 3)),
 slide("Lesen", "Lucia – die Leuchtende",
  '<div class="read"><p>Lucia lebte um das Jahr 300 in <b>Syrakus</b> auf Sizilien. In der Christenverfolgung unter Kaiser Diokletian '
  'blieb sie ihrem Glauben treu und starb als <b>Märtyrin</b>. Ihr Name kommt vom lateinischen <i>lux</i>: Licht.</p>'
  '<p>In <b>Schweden</b> ist der 13. Dezember ein großes Fest. Nach dem alten Kalender war er die längste Nacht des Jahres. '
  'Ein Mädchen trägt ein weißes Kleid und einen Kranz mit Lichtern auf dem Kopf.</p></div>'
  + q("Woher stammt Lucia?", ["aus Stockholm", "aus Syrakus auf Sizilien", "aus Betlehem"], 1)
  + q("Lucia war Märtyrin. Welche Farbe hätte ihr Fest – wäre heute nicht Sonntag Gaudete?", ["Rot", "Grün", "Violett"], 0,
      "Richtig. Heute hat der Sonntag Vorrang, darum Rosa oder Violett.")),
 slide("Aufgabe 2", "Maria sagt Ja",
  order(["Der Engel Gabriel kommt zu Maria nach Nazaret.", "Maria fragt: „Wie soll das geschehen?“", "Maria sagt: „Mir geschehe, wie du es gesagt hast.“",
         "Maria besucht Elisabet.", "Maria singt das Magnificat."], "Lukas 1 in der richtigen Reihenfolge: Tippe die Karten nacheinander an.")),
 slide("Aufgabe 3", "Ein ehrliches Kompliment",
  multi("Welche Sätze sind ehrliche Komplimente? Wähle alle passenden.",
        ["Du hast das Referat richtig gut erklärt.", "Danke, dass du mir geholfen hast – das war stark.", "Du spielst echt fair."],
        ["Schöne Schuhe – die waren bestimmt teuer.", "Du bist gar nicht so schlecht, wie alle sagen."],
        "Genau. Ein gutes Kompliment sieht, was jemand <b>tut</b> oder <b>kann</b> – ohne versteckten Stich.")),
 end(15, "Mach heute jemandem ein ehrliches Kompliment."),
])
P["weihnachten"] = ("24. Dezember · Heiligabend", "Matthäus oder Lukas?", "Zwei Evangelien erzählen Weihnachten",
 ("Und das Wort ist Fleisch geworden und hat unter uns gewohnt.", "Joh 1,14"), 26, "Welche Weihnachtsgeschichte spricht dich mehr an – und warum?", [
 slide("Lesen", "Zwei Erzähler, eine Botschaft",
  '<div class="read"><p>Von Jesu Geburt erzählen nur <b>zwei</b> der vier Evangelien: Matthäus und Lukas. Markus beginnt erst mit Johannes dem Täufer, '
  'Johannes mit einem Lied über das „Wort“, das Mensch wird.</p>'
  '<p>Matthäus erzählt aus der Sicht <b>Josefs</b> und schreibt für Menschen, die das Alte Testament gut kennen. Lukas erzählt aus der Sicht '
  '<b>Marias</b> und hat ein Herz für die Armen und Ausgegrenzten. Man soll die beiden Geschichten nicht vermischen – jede hat ihre eigene Botschaft.</p></div>'
  + q("Welche Evangelien erzählen von Jesu Geburt?", ["Markus und Johannes", "Matthäus und Lukas", "alle vier"], 1)),
 slide("Aufgabe 1", "Wer erzählt das? (1)",
  q("Die Hirten auf dem Feld", MLK, 1) + q("Die Sterndeuter folgen einem Stern", MLK, 0)
  + q("Ein Engel spricht im Traum zu Josef", MLK, 0) + q("Der Engel Gabriel besucht Maria", MLK, 1)
  + q("Jesus wird in Betlehem geboren", MLK, 2, "Richtig – das erzählen beide.")),
 slide("Aufgabe 1", "Wer erzählt das? (2)",
  q("Jesus liegt in einer Krippe", MLK, 1) + q("Die Familie flieht nach Ägypten", MLK, 0)
  + q("Kaiser Augustus lässt alle Menschen zählen", MLK, 1)
  + q("Maria ist die Mutter Jesu, Josef ihr Mann", MLK, 2, "Richtig – das steht bei beiden.")),
 slide("Aufgabe 2", "Bei Lukas",
  order(["Kaiser Augustus befiehlt eine Volkszählung.", "Maria und Josef gehen nach Betlehem.", "Jesus wird geboren und in eine Krippe gelegt.",
         "Ein Engel erscheint den Hirten.", "Die Hirten finden das Kind."], "Bring Lukas 2,1–16 in die richtige Reihenfolge.")),
 slide("Aufgabe 3", "Bei Matthäus",
  order(["Sterndeuter sehen einen Stern aufgehen.", "In Jerusalem fragen sie König Herodes.", "Der Stern führt sie nach Betlehem.",
         "Sie schenken Gold, Weihrauch und Myrrhe.", "Im Traum gewarnt, ziehen sie auf einem anderen Weg heim."], "Bring Matthäus 2,1–12 in die richtige Reihenfolge.")),
 slide("Aufgabe 4", "Weihnachten feiern",
  q("„Das Wort ist Fleisch geworden“ (Joh 1,14) bedeutet:", ["Gott wird ein Mensch.", "Die Bibel wird gedruckt.", "Jesus lernt lesen."], 0)
  + q("Welche liturgische Farbe hat die Weihnachtszeit?", ["Violett", "Weiß", "Grün"], 1)
  + q("Viele orthodoxe Christen feiern Weihnachten am 7. Januar. Warum?",
      ["Sie richten ihre Feste nach dem älteren julianischen Kalender.", "Sie feiern an diesem Tag Jesu Taufe.", "Jesus wurde im Januar geboren."], 0,
      "Richtig. Gefeiert wird dasselbe: Gott wird Mensch – nur nach einem anderen Kalender.")
  + q("Wann endet die Weihnachtszeit in der katholischen Kirche 2027?", ["an Silvester", "am Fest der Taufe des Herrn, 10. Januar", "am 27. Dezember"], 1)),
 end(26, "Matthäus oder Lukas – welche Geschichte spricht dich mehr an?"),
])

def page(slug):
    kick, title, sub, quote, pg, task, slides = P[slug]
    first_s = first(kick, title, sub, slug, quote)
    slides = slides[:-1] + [end(pg, task)]
    return f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Adventstagebuch Kl. 6</title><style>{FONTS}{CSS}</style></head><body>
<header><div class="top"><div><small>Adventstagebuch · Klasse 6</small><b>{title}</b></div><div class="dots"></div></div></header>
<main>{first_s}{"".join(slides)}</main>
<nav><div><button id="prev">‹ Zurück</button><button id="next" class="main">Weiter ›</button></div></nav>
<script>{JS.replace("e.textContent=pts+' von '+max;", "e.textContent=pts+' / '+max;")}</script></body></html>'''

def hub():
    items = [("../kl6-advent/", "3. Dezember · Woche 1", "Advent – Gott kommt an", "Ankunft und Hoffnung, Adventskranz, Violett und Licht")]
    items += [(f"{s}/", P[s][0], P[s][1], P[s][2]) for s in P]
    tiles = "".join(f'<a class="tile" href="{h}"><div class="kick">{k}</div><h2>{t}</h2><p>{s}</p><span>Öffnen →</span></a>' for h, k, t, s in items)
    return f'''<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Adventstagebuch · Klasse 6</title><style>{FONTS}{CSS}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:16px;margin-top:20px}}
.tile{{display:block;background:#fff;border:1px solid var(--ink);border-radius:14px;padding:18px 20px;color:inherit;text-decoration:none}}
.tile h2{{margin:6px 0 6px}}.tile p{{margin:0 0 10px;color:var(--muted);font-size:16px}}.tile span{{font-size:14px;font-weight:600;color:var(--acc)}}</style></head><body>
<header><div class="top"><div><small>Klasse 6 · Advent 2026</small><b>Adventstagebuch</b></div></div></header>
<main><h1>Zum Weiterentdecken</h1><p class="sub">Zu diesen Tagen gibt es in deinem Tagebuch einen QR-Code. Hier findest du alle Seiten.</p>
<div class="grid">{tiles}</div></main></body></html>'''

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(hub())
    for slug in P:
        d = os.path.join(OUT, slug); os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(page(slug))
        print(slug, "ok")
