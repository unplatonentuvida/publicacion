import sys; sys.argv=['x']
exec(open('/tmp/cser/arco.py').read().split("if __name__")[0])
OUT='/tmp/cser/'
def code(d, c, y=330): d.text((W-90, y), c, font=font(88, w='SemiBold'), fill=GOLD, anchor='rm')
def center_lines(d, lines, y0, sz, gap):
    for i,l in enumerate(lines): rich_line(d, W/2, y0+i*gap, l, sz, CREAM, center=True)
def A(c, lines, name, kk='Un Platón en tu vida'):
    im = night_bg(7); kicker(im, kk)
    glow(im, 540, 960, 380, GOLD, 1, 0.18); d = ImageDraw.Draw(im); code(d, c)
    n=len(lines); center_lines(d, lines, 960-(n-1)*75+40, 118, 150)
    im.convert('RGB').save(OUT+name)
def B(c, title, ill_name, name, sz=110, kk='Un Platón en tu vida'):
    im = terra_bg(4); ill = Image.new('RGBA', (W*2, H*2), (0,0,0,0))
    ILL[ill_name](ImageDraw.Draw(ill), 2, ill)
    ill = ill.resize((W, H)).crop((0, 300, W, 1300)); ill = ill.resize((int(W*1.25), 1250))
    im.alpha_composite(ill, (-(ill.width-W)//2, 520))
    d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 560), fill=(12, 17, 42, 255))
    kicker(im, kk); d = ImageDraw.Draw(im); code(d, c)
    center_lines(d, [title], 470, sz, 0)
    im.convert('RGB').save(OUT+name)
A('P·49', ['Parménides:', '¿se puede *partir*', 'todo lo que existe?', 'Parte 1'], 'P49_portada.png')
B('P·50', 'La *raya* · Parte 2', 'raya', 'P50_portada.png')
