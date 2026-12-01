"""Texte für das Adventstagebuch Klasse 6 (GAMS), Advent 2026.
Bibelzitate: Einheitsübersetzung 2016. Wird von build_advent6_heft.py benutzt."""

BASE = "https://mythosymbolum.github.io/unterricht/"

WOCHEN = {
    1: ("Woche 1", "Jesaja", "Hoffnung im Dunkeln"),
    2: ("Woche 2", "Johannes der Täufer", "Bereitet den Weg"),
    3: ("Woche 3", "Maria · Gaudete", "Freut euch"),
    4: ("Woche 4", "Matthäus und Lukas", "Gott wird Mensch"),
}

# farbe: violett | rosa | weiss | gold
# typ: detektiv | meinung | challenge
# felder: beschriftete Antwortzeilen; zeilen: freie Zeilen (Anzahl ergibt sich aus dem Platz)
TAGE = [
 dict(t=1, wt="Dienstag", w=1, farbe="violett", titel="Ankommen",
  impuls="<i>Advent</i> kommt vom lateinischen <i>adventus</i>: Ankunft. Mit dem 1. Adventssonntag hat ein neues "
         "Kirchenjahr begonnen. Die Farbe dieser Wochen ist Violett – die Farbe der Erwartung und der Umkehr. "
         "Christen erwarten eine doppelte Ankunft: Sie erinnern an Jesu Geburt in Betlehem und erwarten, dass "
         "Christus am Ende der Zeit wiederkommt.",
  typ="meinung", aufgabe="Worauf wartest du gerade – und worauf freust du dich wirklich? Schreib zwei ehrliche Sätze."),
 dict(t=2, wt="Mittwoch", w=1, farbe="violett", titel="Schwerter werden zu Pflügen",
  impuls="Der Prophet Jesaja lebte etwa 700 Jahre vor Christus in Jerusalem. Seine Zeit war voller Krieg und Angst. "
         "Trotzdem sah er eine Zukunft, in der die Völker nicht mehr gegeneinander kämpfen. Ein Bild aus seinem "
         "Buch steht heute als Skulptur vor dem Sitz der Vereinten Nationen in New York.",
  typ="detektiv", aufgabe="Schlag <b>Jesaja 2,4</b> auf. Was machen die Völker aus ihren Waffen?",
  felder=["aus Schwertern werden", "aus Lanzen werden"]),
 dict(t=3, wt="Donnerstag", w=1, farbe="violett", titel="Licht für ein Volk im Dunkeln",
  zitat=("Das Volk, das in der Finsternis ging, sah ein helles Licht.", "Jes 9,1"),
  impuls="Jesaja spricht zu Menschen, die Angst haben. Er verspricht nicht, dass alle Probleme sofort verschwinden. "
         "Er verspricht ein Licht. Die ersten Christen haben diese Worte auf Jesus bezogen – darum werden sie "
         "in der Christmette vorgelesen.",
  typ="meinung", aufgabe="Was ist für dich ein „Licht“, wenn ein Tag dunkel ist? Ein Mensch, ein Ort, ein Satz – erklär kurz.",
  qr=("gams/kl6-advent/", "Advent – Gott kommt an")),
 dict(t=4, wt="Freitag", w=1, farbe="violett", titel="Ein Zweig, der im Winter blüht", fest="Gedenktag der heiligen Barbara",
  zitat=("Doch aus dem Baumstumpf Isais wächst ein Reis hervor, ein junger Trieb aus seinen Wurzeln bringt Frucht.", "Jes 11,1"),
  impuls="Die Legende erzählt: Auf dem Weg ins Gefängnis verfing sich ein Kirschzweig in Barbaras Kleid. Sie stellte "
         "ihn ins Wasser – und am Tag ihres Todes blühte er. Ein Zweig, der mitten im Winter blüht: Das passt zu "
         "Jesajas Bild vom Baumstumpf, aus dem neues Leben wächst.",
  typ="challenge", aufgabe="Schneide heute – mit Erlaubnis – einen Zweig von einem Kirschbaum oder einer Forsythie und stell ihn "
         "ins Wasser. Schräg anschneiden, Wasser alle zwei bis drei Tage wechseln. Geht nicht? Dann notiere: "
         "Wo wächst bei dir gerade etwas Neues?"),
 dict(t=5, wt="Samstag", w=1, farbe="violett", titel="Tröstet mein Volk",
  zitat=("Tröstet, tröstet mein Volk, spricht euer Gott.", "Jes 40,1"),
  impuls="Rund 150 Jahre nach Jesaja lebt ein großer Teil des Volkes Israel weit weg von zu Hause, im Exil in "
         "Babylon. Ein Prophet in der Tradition Jesajas beginnt seine Botschaft nicht mit einem Vorwurf, sondern "
         "mit Trost. Trösten heißt: das Leid ernst nehmen und trotzdem Hoffnung zeigen.",
  typ="challenge", aufgabe="Tröste oder ermutige heute jemanden – mit einem Satz, einer Nachricht oder einfach mit Zeit. "
         "Was hast du gesagt oder getan?"),

 dict(t=6, wt="Sonntag", w=2, farbe="violett", titel="Heimlich Gutes tun", fest="2. Advent · Gedenktag des heiligen Nikolaus",
  impuls="Nikolaus war im 4. Jahrhundert Bischof von Myra, in der heutigen Türkei. Eine Legende erzählt: Nachts "
         "warf er heimlich Gold in das Haus einer armen Familie, damit die drei Töchter eine Zukunft hatten. Er "
         "wollte keinen Dank. In der orthodoxen Kirche gehört Nikolaus zu den am meisten verehrten Heiligen.",
  typ="challenge", aufgabe="Tu heute jemandem etwas Gutes, ohne dass er oder sie erfährt, dass du es warst. "
         "Notiere nur für dich, was du getan hast."),
 dict(t=7, wt="Montag", w=2, farbe="violett", titel="Ein Mann in der Wüste",
  impuls="Johannes der Täufer ist der letzte Prophet vor Jesus. Er predigt nicht im Tempel von Jerusalem, sondern "
         "draußen in der Wüste am Jordan. Wer ihn hören will, muss sich auf den Weg machen. Sein Aussehen erinnert "
         "bewusst an den großen Propheten Elija.",
  typ="detektiv", aufgabe="Lies <b>Matthäus 3,4</b>. Wie ist Johannes gekleidet – und wovon lebt er?",
  felder=["Kleidung", "Essen"]),
 dict(t=8, wt="Dienstag", w=2, farbe="weiss", titel="Kehrt um!",
  fest="Hochfest der ohne Erbsünde empfangenen Jungfrau und Gottesmutter Maria – heute ist die Farbe Weiß",
  zitat=("Kehrt um! Denn das Himmelreich ist nahe.", "Mt 3,2"),
  impuls="Umkehren heißt nicht: sich schlecht fühlen. Es heißt: merken, dass man in die falsche Richtung läuft, "
         "und die Richtung ändern. Das griechische Wort im Evangelium heißt <i>metánoia</i> – wörtlich: umdenken.",
  typ="meinung", aufgabe="Was möchtest du in dieser Woche anders machen? Eine einzige konkrete Sache genügt."),
 dict(t=9, wt="Mittwoch", w=2, farbe="violett", titel="Eine Stimme, die ruft",
  impuls="Johannes nennt sich selbst nur „Stimme“. Auch in der Kirche hat die Stimme einen eigenen Ort: den "
         "<b>Ambo</b>, das Lesepult. Dort werden im Wortgottesdienst die Lesungen und das Evangelium vorgetragen. "
         "Im Advent hört man dort besonders oft Texte von Jesaja und über Johannes.",
  typ="detektiv", aufgabe="Lies <b>Johannes 1,23</b>. Welchen Propheten zitiert Johannes der Täufer – und was soll man "
         "für den Herrn tun?", felder=["Prophet", "Auftrag"]),
 dict(t=10, wt="Donnerstag", w=2, farbe="violett", titel="Bist du es?",
  zitat=("Bist du der, der kommen soll, oder sollen wir auf einen anderen warten?", "Mt 11,3"),
  impuls="Johannes sitzt im Gefängnis, weil er König Herodes kritisiert hat. Jetzt hat er Zweifel. Jesus antwortet "
         "nicht mit Ja oder Nein, sondern: Schaut hin, was geschieht – Blinde sehen wieder und Lahme gehen.",
  typ="meinung", aufgabe="Johannes zweifelt – und bleibt trotzdem ein großer Prophet. Ist Zweifeln für dich ein Zeichen "
         "von schwachem oder von ehrlichem Glauben? Begründe kurz.",
  qr=("gams/kl6-adventstagebuch/johannes/", "Johannes der Täufer"), unterschrift="Tag 1–9"),
 dict(t=11, wt="Freitag", w=2, farbe="violett", titel="Was sollen wir tun?",
  zitat=("Wer zwei Gewänder hat, der gebe eines davon dem, der keines hat …", "Lk 3,11"),
  impuls="Die Leute fragen Johannes ganz praktisch, was sie tun sollen. Seine Antwort ist überraschend einfach: "
         "kein besonderes Opfer, kein langes Gebet, sondern teilen – und im eigenen Beruf ehrlich bleiben.",
  typ="challenge", aufgabe="Teile heute etwas, das du übrig hast: Essen, Zeit, Hilfe bei den Hausaufgaben, ein Ladekabel … "
         "Was hast du geteilt?"),
 dict(t=12, wt="Samstag", w=2, farbe="violett", titel="Er muss wachsen",
  zitat=("Er muss wachsen, ich aber geringer werden.", "Joh 3,30"),
  impuls="Johannes hatte viele Anhänger. Als Jesus auftritt, schickt er Leute zu ihm. Er weiß: Ich bin nicht die "
         "Hauptperson. Sein Fest liegt am 24. Juni, kurz nach dem längsten Tag des Jahres. Weihnachten liegt kurz "
         "nach dem kürzesten: Ab jetzt werden die Tage wieder länger.",
  typ="meinung", aufgabe="Wann ist es gut, einen anderen groß sein zu lassen? Nenne ein Beispiel aus Schule, Sport oder Familie."),

 dict(t=13, wt="Sonntag", w=3, farbe="rosa", titel="Freut euch!", fest="3. Advent (Gaudete) · Gedenktag der heiligen Lucia",
  zitat=("Freut euch im Herrn zu jeder Zeit! Noch einmal sage ich: Freut euch!", "Phil 4,4"),
  impuls="Der 3. Advent heißt nach dem ersten Wort der Eröffnung <i>Gaudete</i> – „Freut euch!“. Das Violett wird zu "
         "Rosa aufgehellt: Die Hälfte des Weges ist geschafft. Heute ist auch der Tag der heiligen Lucia; ihr Name "
         "kommt von <i>lux</i>, Licht.",
  typ="challenge", aufgabe="Mach heute jemandem ein ehrliches Kompliment – nicht über Kleidung oder Aussehen, sondern über etwas, "
         "das er oder sie kann oder tut. Wem? Was hast du gesagt?",
  qr=("gams/kl6-adventstagebuch/gaudete/", "Gaudete und Lucia")),
 dict(t=14, wt="Montag", w=3, farbe="violett", titel="Der Engel bei Maria",
  impuls="Lukas erzählt: Der Engel Gabriel wird nach Nazaret gesandt – in ein kleines, unbedeutendes Dorf in "
         "Galiläa. Maria ist eine junge Frau, wahrscheinlich nur wenig älter als ihr. Gott beginnt seine "
         "größte Geschichte nicht in einem Palast.",
  typ="detektiv", aufgabe="Lies <b>Lukas 1,31</b>: Welchen Namen soll das Kind bekommen? Lies dann <b>Matthäus 1,21</b>: "
         "Was wird dieses Kind tun?", felder=["Name", "Er wird …"]),
 dict(t=15, wt="Dienstag", w=3, farbe="violett", titel="Mir geschehe",
  zitat=("Siehe, ich bin die Magd des Herrn; mir geschehe, wie du es gesagt hast.", "Lk 1,38"),
  impuls="Maria fragt zuerst nach: „Wie soll das geschehen?“ (Lk 1,34). Erst dann sagt sie Ja. Glauben heißt in "
         "der Bibel nicht, keine Fragen zu haben – sondern mit seinen Fragen zu vertrauen.",
  typ="meinung", aufgabe="Wann hast du zuletzt zu etwas Ja gesagt, obwohl du nicht genau wusstest, wie es ausgeht?"),
 dict(t=16, wt="Mittwoch", w=3, farbe="violett", titel="Maria besucht Elisabet",
  impuls="Nach der Begegnung mit dem Engel macht sich Maria eilig auf den Weg ins Bergland von Judäa, zu ihrer "
         "Verwandten Elisabet. Sie wird die Mutter von Johannes dem Täufer. Zwei Frauen mit einer großen "
         "Nachricht stärken sich gegenseitig.",
  typ="challenge", aufgabe="Melde dich heute bei jemandem, von dem du länger nichts gehört hast – Großeltern, Cousine, eine "
         "frühere Freundin. Eine kurze Nachricht reicht. Bei wem hast du dich gemeldet?"),
 dict(t=17, wt="Donnerstag", w=3, farbe="violett", titel="Gott stellt die Welt auf den Kopf",
  impuls="Maria antwortet Elisabet mit einem Lied. Nach seinem ersten lateinischen Wort heißt es <i>Magnificat</i> – "
         "„Meine Seele preist“. Die Kirche singt es jeden Abend. Orthodoxe Christen nennen Maria "
         "<i>Theotokos</i>, Gottesgebärerin, und zeigen sie auf Ikonen fast immer mit dem Kind.",
  typ="detektiv", aufgabe="Lies <b>Lukas 1,52–53</b>. Was tut Gott?",
  felder=["die Mächtigen", "die Niedrigen", "die Hungernden", "die Reichen"], unterschrift="Tag 10–16"),
 dict(t=18, wt="Freitag", w=3, farbe="violett", titel="Josef träumt und handelt",
  impuls="Matthäus erzählt aus der Sicht Josefs. Josef will Maria nicht bloßstellen und denkt daran, sich still "
         "von ihr zu trennen. Dann spricht ein Engel im Traum zu ihm. In der ganzen Bibel sagt Josef kein einziges "
         "Wort – aber er tut, was Gott von ihm will (Mt 1,24).",
  typ="meinung", aufgabe="Josef redet nicht, er handelt. Ist Handeln manchmal wichtiger als Reden? Schreib ein Beispiel."),
 dict(t=19, wt="Samstag", w=3, farbe="violett", titel="Gott mit uns",
  impuls="Matthäus zitiert sehr oft das Alte Testament. Er will zeigen: In Jesus erfüllt sich, was die Propheten "
         "angekündigt haben. Heute schließt sich der Kreis zur ersten Woche – zu Jesaja.",
  typ="detektiv", aufgabe="Vergleiche <b>Jesaja 7,14</b> mit <b>Matthäus 1,23</b>. Welchen Namen nennen beide – und was "
         "bedeutet er?", felder=["Name", "Bedeutung"]),

 dict(t=20, wt="Sonntag", w=4, farbe="violett", titel="Eine unperfekte Familie", fest="4. Advent",
  impuls="Das Matthäus-Evangelium beginnt mit einer langen Namensliste: dem Stammbaum Jesu von Abraham bis Josef. "
         "Darin stehen Könige, aber auch Menschen mit schwierigen Geschichten – und, ungewöhnlich für damals, "
         "Frauen. Jesus kommt in eine echte, unperfekte Familiengeschichte.",
  typ="detektiv", aufgabe="Überfliege <b>Matthäus 1,1–16</b>. Finde die vier Frauen, die vor Maria genannt werden. "
         "(Tipp: Verse 3, 5 und 6)", felder=["1.", "2.", "3.", "4."]),
 dict(t=21, wt="Montag", w=4, farbe="violett", titel="Kein Platz",
  zitat=("… weil in der Herberge kein Platz für sie war.", "Lk 2,7"),
  impuls="Lukas erzählt nüchtern. Die Krippe ist ein Futtertrog für Tiere. Gott kommt nicht dort an, wo es "
         "bequem ist, sondern dort, wo es eng und arm ist.",
  typ="meinung", aufgabe="Wer hat heute „keinen Platz“ – in unserer Stadt, in der Schule, in einer Gruppe? "
         "Was könnte man ändern?"),
 dict(t=22, wt="Dienstag", w=4, farbe="violett", titel="Die Hirten zuerst",
  impuls="Die Ersten, die von Jesu Geburt erfahren, sind Hirten. Sie galten als arm und unzuverlässig und standen "
         "am Rand der Gesellschaft. Gerade zu ihnen sagt der Engel: „Fürchtet euch nicht!“ (Lk 2,10).",
  typ="challenge", aufgabe="Setz dich heute bewusst zu jemandem, der oft allein ist – in der Pause, im Bus, beim Essen – "
         "oder schreib ihm oder ihr eine Nachricht. Wie war es?"),
 dict(t=23, wt="Mittwoch", w=4, farbe="violett", titel="Sterndeuter aus dem Osten",
  impuls="Bei Matthäus kommen keine Hirten, sondern Sterndeuter aus dem Osten. Die Bibel sagt nicht, dass es "
         "Könige waren, und auch nicht, dass es drei waren – die Zahl drei kommt von den drei Geschenken.",
  typ="detektiv", aufgabe="Lies <b>Matthäus 2,11–12</b>. Welche drei Geschenke bringen die Sterndeuter? "
         "Warum ziehen sie auf einem anderen Weg heim?", felder=["Geschenke", "anderer Weg, weil"]),
 dict(t=24, wt="Donnerstag", w=4, farbe="gold", titel="Gott wird Mensch", fest="Heiligabend · am Abend wird die Farbe Weiß",
  zitat=("Und das Wort ist Fleisch geworden und hat unter uns gewohnt.", "Joh 1,14"),
  impuls="Matthäus und Lukas erzählen Weihnachten verschieden: mit Josef oder mit Maria im Mittelpunkt, mit "
         "Sterndeutern oder mit Hirten. Beide sagen dasselbe: In diesem Kind kommt Gott selbst zu uns. "
         "Und – schau nach deinem Barbarazweig!",
  typ="meinung", aufgabe="Welche Weihnachtsgeschichte spricht dich mehr an – die von Matthäus oder die von Lukas? Warum?",
  qr=("gams/kl6-adventstagebuch/weihnachten/", "Matthäus oder Lukas?"), unterschrift="Tag 17–24 · nach den Ferien"),
]
