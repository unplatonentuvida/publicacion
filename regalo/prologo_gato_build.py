import sys
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
SRC=sys.argv[1]; COVER=sys.argv[2]; OUT=sys.argv[3]
W,H=432,648
pdfmetrics.registerFont(TTFont('Serif','/usr/share/fonts/truetype/freefont/FreeSerif.ttf'))
pdfmetrics.registerFont(TTFont('SerifB','/usr/share/fonts/truetype/freefont/FreeSerifBold.ttf'))
pdfmetrics.registerFont(TTFont('SerifI','/usr/share/fonts/truetype/freefont/FreeSerifItalic.ttf'))
AMZ='https://www.amazon.es/dp/B0HL8FLSSN'
# cover page
c=canvas.Canvas('cover.pdf',pagesize=(W,H)); c.drawImage(COVER,0,0,W,H,preserveAspectRatio=True,anchor='c'); c.showPage(); c.save()
# end page
navy=HexColor('#0b1430'); gold=HexColor('#c9a24a')
c=canvas.Canvas('end.pdf',pagesize=(W,H))
c.setFillColor(navy); c.rect(0,0,W,H,fill=1,stroke=0)
c.setFillColor(gold); c.setFont('SerifI',15); c.drawCentredString(W/2,H-150,'Aquí acaba el prólogo.')
c.setFillColorRGB(1,1,1); c.setFont('Serif',13)
for i,l in enumerate(['El libro sigue con catorce capítulos:','del niño que señala un gato','a la pregunta de si la máquina sabe','o solo acierta.']):
    c.drawCentredString(W/2,H-200-i*20,l)
# button
bw,bh=280,46; bx=(W-bw)/2; by=H-360
c.setFillColor(gold); c.roundRect(bx,by,bw,bh,10,fill=1,stroke=0)
c.setFillColor(navy); c.setFont('SerifB',15); c.drawCentredString(W/2,by+17,'Sigue leyendo en Amazon')
c.linkURL(AMZ,(bx,by,bx+bw,by+bh),relative=0)
c.setFillColorRGB(1,1,1); c.setFont('Serif',10); c.drawCentredString(W/2,by-20,'amazon.es/dp/B0HL8FLSSN'); c.linkURL(AMZ,(bx,by-26,bx+bw,by-8),relative=0)
c.setFont('Serif',11)
c.drawCentredString(W/2,170,'¿Te ha dejado con alguna duda? Pregúntale a Platón,')
c.drawCentredString(W/2,154,'online y gratis: unplatonentuvida.com')
c.linkURL('https://unplatonentuvida.com/?o=prologo',(60,145,W-60,185),relative=0)
c.setFillColor(gold); c.setFont('Serif',11); c.drawCentredString(W/2,90,'@unplatonentuvida')
c.linkURL('https://www.instagram.com/unplatonentuvida/',(120,82,W-120,104),relative=0)
c.showPage(); c.save()
r=PdfReader(SRC); w=PdfWriter()
w.add_page(PdfReader('cover.pdf').pages[0])
for p in [2,3]+list(range(5,12)): w.add_page(r.pages[p])   # title, copyright, prologue pp 6-12
w.add_page(PdfReader('end.pdf').pages[0])
w.add_metadata({'/Title':'Platón y el gato · Prólogo','/Author':'Jaime Pérez-Caballero Gallego'})
w.write(OUT)
