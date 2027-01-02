# Tarjeta LinkedIn con foto de cerámica griega: uso: mk_tarjeta_vaso.py foto salida
from PIL import Image, ImageDraw, ImageFont
import numpy as np, sys
F='/tmp/fnt/package/files/'; W,H,BAND=1200,627,36
GOLD=(0xE0,0xB4,0x5A); CREAM=(0xF2,0xE9,0xD8); TERRA=(0xC8,0x79,0x4A)
src=Image.open(sys.argv[1]).convert('RGB')
src=src.crop((int(src.width*.285),0,src.width,src.height))  # fuera el hombre de la izquierda
ph_h=H-BAND; ph_w=int(src.width*ph_h/src.height)
ph=src.resize((ph_w,ph_h),Image.LANCZOS); SHIFT=int(sys.argv[3]) if len(sys.argv)>3 else 0
im=Image.new('RGB',(W,H)); x0=W-ph_w+SHIFT; im.paste(ph,(x0,0))
g=np.asarray(im).astype(np.float32)
fade=np.clip((np.arange(W)-x0)/190,0,1)**1.3
im=Image.fromarray((g*fade[None,:,None]*0.95).astype(np.uint8)); d=ImageDraw.Draw(im)
f=lambda n,s: ImageFont.truetype(F+f'eb-garamond-latin-{n}.woff2',s)
lab,big,it,cr=f('500-normal',25),f('400-normal',50),f('400-italic',25),f('400-normal',14)
x,y=64,92; a='PLATÓN FILÓSOFO, '
d.text((x,y),a,font=lab,fill='white'); d.text((x+d.textlength(a,font=lab),y),'PLATÓN CONSULTOR',font=lab,fill=GOLD)
d.rectangle([x,y+40,x+64,y+43],fill=GOLD); yy=y+104
for l in ['Atender a un cliente','no es contestar','llamadas.']:
    d.text((x,yy),l,font=big,fill=CREAM); yy+=62
d.text((x,yy+16),'La IA al teléfono y las dos medidas de Platón',font=it,fill=GOLD)
c='Foto: Marie-Lan Nguyen · CC BY 2.5 (recortada) · Pesando mercancías, h. 540 a. C., Metropolitan Museum'
tw=d.textlength(c,font=cr); d.rectangle([W-26-tw,H-BAND-28,W,H-BAND],fill=(0,0,0)); d.text((W-16-tw,H-BAND-24),c,font=cr,fill=(190,190,190))
d.rectangle([0,H-BAND,W,H],fill=TERRA); im.save(sys.argv[2])
