import sys; sys.argv=['x']
exec(open('arco.py').read().split("if __name__")[0])
OUT='/mnt/project-files/portadas/'
def code(d, c, y=330): d.text((W-90, y), c, font=font(88, w='SemiBold'), fill=GOLD, anchor='rm')
def center_lines(d, lines, y0, sz, gap):
    for i,l in enumerate(lines): rich_line(d, W/2, y0+i*gap, l, sz, CREAM, center=True)
def A(c, lines, name, kk='El cristianismo antes de Cristo'):
    im = night_bg(7); kicker(im, kk)
    glow(im, 540, 960, 380, GOLD, 1, 0.18); d = ImageDraw.Draw(im); code(d, c)
    n=len(lines); center_lines(d, lines, 960-(n-1)*75+40, 118, 150)
    im.convert('RGB').save(OUT+name); return OUT+name
def B(c, title, ill_name, name, sz=110, kk='El cristianismo antes de Cristo'):
    im = terra_bg(4); ill = Image.new('RGBA', (W*2, H*2), (0,0,0,0))
    ILL[ill_name](ImageDraw.Draw(ill), 2, ill)
    ill = ill.resize((W, H)).crop((0, 300, W, 1300)); ill = ill.resize((int(W*1.25), 1250))
    im.alpha_composite(ill, (-(ill.width-W)//2, 520))
    d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 560), fill=(12, 17, 42, 255))
    kicker(im, kk); d = ImageDraw.Draw(im); code(d, c)
    center_lines(d, [title], 470, sz, 0)
    im.convert('RGB').save(OUT+name); return OUT+name

print(A('C·33', ['Cuesta creer', 'que esto sea', 'de antes de *Jesús*:', '«Muchos son', 'los llamados…»'], 'C33_portada.png'))
print(B('P·48', '*5.040* familias', 'ciudad_5040', 'P48_portada.png', kk='Un Platón en tu vida'))
