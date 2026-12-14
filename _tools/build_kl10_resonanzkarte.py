"""GAMS Kl. 10 · Do 17.12.2026 · Adventsgottesdienst 6–10 (Herz Jesu, 5./6. Std.): Resonanzkarte (unbenotet, freiwillig). Nur PDF, keine Webseite.
Aufruf: python3 _tools/build_kl10_resonanzkarte.py <outdir>   ·   Jes 9,1 (EÜ 2016, geprüft bibleserver.com 14.12.2026)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import kit as K
JES9 = "„Das Volk, das in der Finsternis ging, sah ein helles Licht; über denen, die im Land des Todesschattens wohnten, strahlte ein Licht auf.“"
FOKUS = [("Licht", "Wo spielt Licht eine Rolle (Kerzen, Adventskranz, Texte)? Was soll es zeigen?"),
         ("Bibelwort", "Welcher Bibeltext wurde gelesen? Notiere einen Satz oder ein Stichwort."),
         ("Menschwerdung", "Wo ging es darum, dass Gott Mensch wird – nah bei den Menschen?"),
         ("Fürbitte", "Für wen wurde gebetet? Welches Anliegen findest du wichtig?")]


def karte():
    f = "".join(f'<tr><td style="width:6mm"><span class="sq" style="width:5mm;height:5mm"></span></td><td style="width:26%"><b>{k}</b></td><td class="small">{q}</td></tr>' for k, q in FOKUS)
    return ('<div class="box" style="padding:3mm 5mm"><div style="display:flex;justify-content:space-between;align-items:baseline"><h3>Resonanzkarte · Adventsgottesdienst 17.12.</h3>'
            '<span class="small">ohne Note · ohne Namen möglich</span></div>'
            '<p class="small" style="margin:1mm 0 2mm"><b>1 · Beobachten:</b> Wähle <u>einen</u> Fokus und kreuze ihn an. Notiere während oder direkt nach dem Gottesdienst 2–3 Stichpunkte.</p>'
            f'<table class="t">{f}</table><div class="dots" style="height:22mm;margin-top:2mm"></div>'
            '<p class="small" style="margin:2mm 0 1mm"><b>2 · Resonanzsatz (freiwillig):</b> <i>Mir ist aufgefallen, dass … / Mich hat nachdenklich gemacht, … / Für unsere Zeit bedeutet das …</i></p>'
            '<div class="dots" style="height:14mm"></div>'
            f'<p class="small" style="margin:2mm 0 0;color:#6b6258">Zum Nachdenken: {JES9} (Jes 9,1)</p></div>')


if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    pg = ('<div class="page"><div style="flex:1;display:flex;flex-direction:column;justify-content:space-around">' + karte() +
          '<div style="border-top:1.5px dashed #8a7c67;margin:0 -14mm"></div>' + karte() +
          '</div><div class="foot"><span>Klasse 10 · Resonanzkarte (2× pro A4, schneiden) · Persönliche Glaubensäußerungen sind nicht verlangt</span><span>Kath. Religionslehre · GAMS</span></div></div>')
    p = os.path.join(out, "Resonanzkarte_Adventsgottesdienst_Kl10.pdf"); K.pdf(K.doc([pg], "Resonanzkarte"), p); print(p)
