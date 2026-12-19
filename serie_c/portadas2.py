import sys; sys.argv=['x']
exec(open('arco.py').read().split("if __name__")[0])
OUT='/mnt/project-files/portadas/'
def code(d, c, y=330): d.text((W-90, y), c, font=font(88, w='SemiBold'), fill=GOLD, anchor='rm')
def center_lines(d, lines, y0, sz, gap):
    for i,l in enumerate(lines): rich_line(d, W/2, y0+i*gap, l, sz, CREAM, center=True)
def A(c, lines, name):
    im = night_bg(7); kicker(im, 'El cristianismo antes de Cristo')
    glow(im, 540, 960, 380, GOLD, 1, 0.18); d = ImageDraw.Draw(im); code(d, c)
    n=len(lines); center_lines(d, lines, 960-(n-1)*75+40, 118, 150)
    im.convert('RGB').save(OUT+name); return OUT+name
def B(c, title, ill_name, name, sz=110):
    im = terra_bg(4); ill = Image.new('RGBA', (W*2, H*2), (0,0,0,0))
    ILL[ill_name](ImageDraw.Draw(ill), 2, ill)
    ill = ill.resize((W, H)).crop((0, 300, W, 1300)); ill = ill.resize((int(W*1.25), 1250))
    im.alpha_composite(ill, (-(ill.width-W)//2, 520))
    d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 560), fill=(12, 17, 42, 255))
    kicker(im, 'El cristianismo antes de Cristo'); d = ImageDraw.Draw(im); code(d, c)
    center_lines(d, [title], 470, sz, 0)
    im.convert('RGB').save(OUT+name); return OUT+name
J = [
 ('c23','C·23','A',['San Agustín','lo encontró todo','en *Platón*.','Menos una frase.']),
 ('c24','C·24','B','¿Tu ángel es *griego*?','ninos_angel'),
 ('c25','C·25','A',['«Sed perfectos»','Lo dijo Jesús.','*Platón*','lo escribió antes.']),
 ('c26','C·26','B','Tu cuerpo, una *cárcel*','alma_carcel'),
 ('c27','C·27','A',['En el Juicio Final','llegarás *desnudo*.','Lo escribió','Platón.']),
 ('c28','C·28','B','¿Por qué creó *Dios*?','demiurgo'),
 ('c29','C·29','A',['«Dios no existe».','Lo escribió','un *santo*.']),
 ('c30','C·30','B','«Copiáis a *Platón*»','celso'),
 ('c31','C·31','A',['La Trinidad','tiene un borrador','*pagano*.']),
]
for j in J:
    if j[2]=='A': p=A(j[1], j[3], f'{j[1].replace("·","")}_portada.png')
    else: p=B(j[1], j[3], j[4], f'{j[1].replace("·","")}_portada.png')
    print(p)
