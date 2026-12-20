import re,html
src=open("/mnt/project-files/historias/261219 · Nota · 50 citas de Platon para historias · Libros.md").read()
body=src.split("## Apócrifas")[0]
apo=src.split("## Apócrifas")[1].split("\n",1)[1]
items=[]; sec=None
for l in body.splitlines():
    if l.startswith("## "): sec=l[3:].strip()
    m=re.match(r"(\d+)\. «(.+?)» (.+?) [✔✎](.*)$",l)
    if m: items.append((int(m[1]),m[2],m[3].strip(),m[4].strip(),sec))
assert len(items)==50,len(items)
E=html.escape
pages=[]
for k in range(0,50,7):
    q="".join(f'<div class="q"><span class="n">{n:02d}</span><p>«{E(t)}»</p><div class="r">{E(ref)}{(" · "+E(x.strip("()"))) if x else ""}</div></div>' for n,t,ref,x,s in items[k:k+7])
    pages.append(f'<section class="pg">{q}<div class="ft">@unplatonentuvida</div></section>')
apos="".join(f'<li>{E(l[2:])}</li>' for l in apo.strip().splitlines() if l.startswith("- "))
doc=f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,600;1,400&family=Cinzel:wght@500;700&display=swap" rel="stylesheet">
<style>
@page{{size:148mm 210mm;margin:0}}
*{{box-sizing:border-box}} body{{margin:0;font-family:'EB Garamond',serif;color:#efe6cf}}
.pg{{width:148mm;height:210mm;background:radial-gradient(ellipse at 50% 0%,#1d2a4a 0%,#0b1020 70%);padding:15mm 14mm 14mm;position:relative;page-break-after:always;overflow:hidden}}
.pg:before{{content:"";position:absolute;inset:6mm;border:0.4mm solid #c9a24a55}}
.ft{{position:absolute;bottom:9mm;left:0;right:0;text-align:center;font-family:Cinzel;font-size:7.5pt;letter-spacing:.2em;color:#c9a24a}}
.q{{margin:0 0 4.2mm;position:relative;padding-left:9mm}}
.n{{position:absolute;left:0;top:.6mm;font-family:Cinzel;font-size:8.5pt;color:#c9a24a}}
.q p{{margin:0;font-size:11.6pt;line-height:1.22;font-style:italic}}
.r{{font-size:8pt;color:#b8ab8c;margin-top:.8mm;letter-spacing:.03em}}
.cover{{display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center}}
.big{{font-family:Cinzel;font-weight:700;color:#d8b35a;font-size:64pt;line-height:1}}
.t1{{font-family:Cinzel;font-size:19pt;letter-spacing:.08em;margin:4mm 0 2mm;color:#efe6cf}}
.t2{{font-style:italic;font-size:13pt;color:#cfc3a3;max-width:100mm}}
.line{{width:30mm;height:.4mm;background:#c9a24a;margin:9mm auto}}
.small{{font-size:10pt;color:#b8ab8c;max-width:105mm;line-height:1.4}}
h2{{font-family:Cinzel;color:#d8b35a;font-weight:500;font-size:15pt;text-align:center;margin:6mm 0 6mm}}
ul{{padding-left:5mm}} li{{margin-bottom:4mm;font-size:11pt;line-height:1.3}}
a{{color:#d8b35a}}
</style></head><body>
<section class="pg cover"><div class="big">50</div><div class="t1">citas de Platón</div><div class="t2">para pensar un minuto al día</div><div class="line"></div>
<div class="small">Sacadas de los diálogos, con su referencia exacta para que puedas buscarlas. Traducción ceñida al griego.</div>
<div class="ft">@unplatonentuvida</div></section>
{"".join(pages)}
<section class="pg"><h2>Y cinco que NO son de Platón</h2><div class="small" style="text-align:center;margin:0 auto 6mm">Circulan por internet con su nombre, pero no están en ningún diálogo.</div><ul>{apos}</ul><div class="ft">@unplatonentuvida</div></section>
<section class="pg cover"><div class="t1">¿Quieres más Platón?</div><div class="line"></div>
<div class="small" style="font-size:11.5pt">Todos los días, un reel con una idea de Platón que te cambia la forma de mirar.<br><br><b style="color:#d8b35a">Sígueme en Instagram: @unplatonentuvida</b><br><br>Y si quieres ir más hondo, mis libros están en Amazon:<br><a href="https://www.amazon.es/dp/B0HL4SF2K9">El cristianismo antes de Cristo</a><br><a href="https://www.amazon.es/dp/B0HL8FLSSN">Platón y el gato</a><br><a href="https://www.amazon.es/dp/B0HL58Z38J">La silla que falta</a><br><a href="https://www.amazon.es/dp/B0HLX85JSS">Platón filósofo, Platón consultor</a></div>
<div class="ft">Jaime Pérez-Caballero</div></section>
</body></html>'''
open("citas.html","w").write(doc)
