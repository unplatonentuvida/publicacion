# C·42 «Alma inmortal, cuerpo pecador» (cap. 1 del cristianismo). Uso: python3 c42_alma_inmortal.py salida.mp4 | STILLS=1,5,... salida.png | PORTADA salida.png
# Fuentes: Crátilo 400c; Fedón 69c; Leyes 782c (vida órfica); mito de los Titanes. Todo sale del capítulo 1.
import subprocess, sys, os, json
SAL = sys.argv[1]; AQUI = os.path.dirname(os.path.abspath(__file__)); SOLO = os.environ.get('STILLS'); PORT = os.environ.get('PORTADA')
src = open(f'{AQUI}/capitulo1.py').read().split("VOZ = 'aresample")[0]; sys.argv = ['x', 'C42', SAL]; __file__ = f'{AQUI}/capitulo1.py'; exec(src)
T = '/tmp/cser/c42'; os.makedirs(T, exist_ok=True); SP = 1.1; VZ = f'{AQUI}/voz_c42_alma_inmortal.mp3'
PAL = """Tienes 0 .27|un .32 .44|alma .48 .68|inmortal, .72 1.44|encerrada 1.92 2.48|en 2.56 2.62|un 2.64 2.76|cuerpo 2.8 3.16|pecador. 3.2 3.84|¿Te 4.4 4.56|suena 4.64 4.88|a 4.92 4.96|catecismo? 5.08 5.68|Pues 6.16 6.48|es 6.64 6.8|griego. 6.84 7.28|Lo 7.76 7.84|enseñaban 7.92 8.32|los 8.36 8.4|seguidores 8.48 8.96|de 9 9.04|Orfeo, 9.12 9.76|cinco 9.84 10.16|siglos 10.24 10.64|antes 10.8 10.96|de 11 11.04|Cristo. 11.12 11.52|El 12.08 12.16|alma 12.24 12.48|es 12.56 12.64|divina, 12.72 13.44|pero 13.52 13.68|arrastra 13.76 14.08|una 14.16 14.24|culpa 14.32 14.64|antigua, 14.76 15.52|y 15.56 15.6|la 15.68 15.76|paga 15.84 16.08|dentro 16.2 16.4|de 16.48 16.52|un 16.56 16.64|cuerpo. 16.72 17.12|Al 17.68 17.84|morir, 17.92 18.48|pasa 18.56 18.8|a 18.88 18.96|otro 19.04 19.2|cuerpo. 19.28 19.88|Quizá, 20.08 20.64|al 20.72 20.8|de 20.84 20.88|un 20.96 21.04|animal. 21.24 21.52|Por 21.92 22|eso 22.08 22.32|no 22.36 22.4|comían 22.48 22.8|carne. 22.88 23.28|Solo 23.84 24.08|se 24.16 24.24|libra 24.32 24.56|con 24.68 24.8|ritos 25 25.2|que 25.24 25.28|la 25.32 25.36|purifican. 25.44 26.16|El 26.64 26.8|iniciado 26.88 27.36|vivirá 27.4 27.76|con 27.84 27.92|los 28 28.08|dioses. 28.16 28.72|Los 29.04 29.12|demás, 29.2 29.92|en 30 30.08|el 30.12 30.16|fango. 30.32 30.72|La 31.36 31.4|Iglesia 31.44 31.92|se 32 32.08|quedó 32.12 32.32|con 32.4 32.48|casi 32.56 32.8|todo. 32.88 33.2|Menos 33.68 34|con 34.08 34.16|la 34.24 34.32|reencarnación. 34.36 35.3"""
WS = [[a, float(b) / SP, float(c) / SP] for a, b, c in (x.split() for x in PAL.split('|'))]
def psi(img, S, x, y, r=34):   # el alma: una luz dorada
    glow(img, x, y, r * 3, GOLD, S, .8); d = ImageDraw.Draw(img); d.ellipse(P(S, x - r, y - r, x + r, y + r), fill=GOLD); return d
def preso(d, S, img, x, base, h, rejas=True):   # cuerpo con el alma dentro, entre rejas
    robe(d, S, x, base, h); cy = base - h * .33; a, b = h * .125, h * .2
    d.rounded_rectangle(P(S, x - a, cy - b, x + a, cy + b), radius=a * S, fill=(150, 84, 48)); glow(img, x, cy, a * 1.1, GOLD, S, .9); d = ImageDraw.Draw(img)
    figure(d, S, x, cy + b * .93, h * .3, CREAM)
    if rejas:
        for k in (-.6, 0, .6): d.line(P(S, x + k * a, cy - b * (1.0 if k == 0 else .9), x + k * a, cy + b), fill=INK, width=int(h * .016 * S))
    return d
def ill_preso_arco(d, S, img): glow(img, 540, 860, 230, GOLD, S, .35); d = preso(ImageDraw.Draw(img), S, img, 540, 1262, 560); floor(d, S, 1262, x0=0, x1=1080, y1=1340)
def ill_preso(d, S, img): d = preso(d, S, img, 540, BASE, 600); greek(d, S, 250, 560, 'ΣΩΜΑ', 60)
def ill_divina(d, S, img):
    glow(img, 540, 700, 330, (250, 226, 170), S, .5); d = psi(img, S, 540, 720, 56); greek(d, S, 540, 500, 'ΨΥΧΗ', 70)
    for k in range(12):
        a = math.radians(k * 30); d.line(P(S, 540 + 92 * math.cos(a), 720 + 92 * math.sin(a), 540 + 140 * math.cos(a), 720 + 140 * math.sin(a)), fill=GOLD, width=7 * S)
def ill_culpa(d, S, img):
    d = psi(img, S, 540, 680, 48); greek(d, S, 540, 500, 'ΨΥΧΗ', 70)
    for k in range(6): d.ellipse(P(S, 524, 735 + k * 40, 556, 785 + k * 40), outline=INK, width=8 * S)
    d.ellipse(P(S, 440, 965, 640, 1160), fill=INK)
def perro(d, S, x, b, h, col=INK):
    u = h / 100; q = lambda *p: P(S, *sum(((x + i * u, b - j * u) for i, j in p), ()))
    d.rounded_rectangle(q((-62, 66), (36, 34)), radius=16 * u * S, fill=col)
    for i in (-58, -42, 14, 28): d.rectangle(q((i, 44), (i + 9, 0)), fill=col)
    d.polygon(q((18, 62), (36, 42), (56, 74), (38, 88)), fill=col); d.ellipse(q((32, 100), (64, 70)), fill=col); d.polygon(q((56, 90), (86, 80), (84, 72), (54, 72)), fill=col); d.polygon(q((34, 96), (28, 66), (42, 78)), fill=col)
    d.line(q((-60, 62), (-78, 78), (-84, 96)), fill=col, width=int(8 * u * S), joint='curve')
def arco(d, S, x0, x1, y, n=14):
    for k in range(n):
        a = math.pi * (k + .2) / n; c, r = (x0 + x1) / 2, (x1 - x0) / 2; X, Y = c - r * math.cos(a), y - r * .62 * math.sin(a); d.ellipse(P(S, X - 7, Y - 7, X + 7, Y + 7), fill=GOLD)
def _pasa(n):
    def f(d, S, img):
        _acostado(d, S, 60, 400, BASE); greek(d, S, 540, 480, 'ΜΕΤΕΜΨΥΧΩΣΙΣ', 52)
        if n == 1: d.line(P(S, 230, 1060, 230, 960), fill=GOLD, width=6 * S); psi(img, S, 230, 900, 34); return
        robe(d, S, 560, BASE, 400, col=INK); arco(d, S, 230, 560, 940); 
        if n == 2: psi(img, S, 560, 960, 32); return
        perro(d, S, 860, BASE, 190); arco(d, S, 560, 850, 930); psi(img, S, 850, 1062, 24)
    return f
ill_pasa1, ill_pasa2, ill_pasa3 = _pasa(1), _pasa(2), _pasa(3)
def ill_carne(d, S, img):
    altar(d, S, 330, BASE); d.line(P(S, 250, 1120, 250, 1120), fill=INK)
    _oveja(d, S, 760, BASE, 1.9, -1); psi(img, S, 765, 1055, 26); d = ImageDraw.Draw(img)
    d.polygon(P(S, 285, 930, 440, 905, 452, 925, 300, 952), fill=CREAM); d.rectangle(P(S, 215, 930, 300, 954), fill=DARK)
    d.line(P(S, 190, 760, 480, 1010), fill=WINE, width=16 * S); d.line(P(S, 480, 760, 190, 1010), fill=WINE, width=16 * S)
def ill_rito(d, S, img):
    glow(img, 620, 900, 190, (240, 230, 210), S, .5); d = ImageDraw.Draw(img); robe(d, S, 330, BASE, 520); _arm(d, S, 360, 830, 560, 760, INK, 20)
    d.polygon(P(S, 530, 700, 610, 730, 580, 800, 510, 780), fill=GOLD)
    for k, x in enumerate((606, 624, 642, 660)): d.line(P(S, 600, 745 + k * 6, x, 800, x + 4, 905 + k * 8), fill=CREAM, width=7 * S, joint='curve')
    robe(d, S, 640, BASE, 330, kneel=True, col=CREAM); greek(d, S, 540, 500, 'ΚΑΘΑΡΜΟΙ', 62)
def _dos(n):
    def f(d, S, img):
        glow(img, 760, 640, 190, GOLD, S, .6); d = ImageDraw.Draw(img)
        d.rectangle(P(S, 560, 860, 960, BASE + 6), fill=SHADE); d.polygon(P(S, 560, 560, 960, 560, 760, 460), fill=INK)
        for x in (600, 920): column(d, S, x, 560, 860, 46)
        for x, c in ((690, DARK), (830, DARK)): robe(d, S, x, 860, 230, col=c, crown_=True)
        robe(d, S, 760, 860, 220, col=CREAM)
        if n == 2:
            for x, h in ((170, 190), (290, 170), (400, 200)): robe(d, S, x, 1150, h)
            d.ellipse(P(S, 70, 1080, 510, 1230), fill=(70, 40, 28)); greek(d, S, 290, 860, 'ΒΟΡΒΟΡΟΣ', 48)
    return f
ill_dioses, ill_fango = _dos(1), _dos(2)
ILL.update({k[4:]: v for k, v in list(globals().items()) if k.startswith('ill_')})
def ill_griego(d, S, img):
    glow(img, 540, 860, 260, GOLD, S, .4); d = ImageDraw.Draw(img); d.polygon(P(S, 190, 660, 890, 660, 540, 500), fill=INK); d.rectangle(P(S, 190, 660, 890, 696), fill=DARK)
    for x in (240, 360, 480, 600, 720, 840): column(d, S, x, 696, 1090, 50)
    d.rectangle(P(S, 160, 1090, 920, 1125), fill=DARK); d.rectangle(P(S, 110, 1125, 970, 1160), fill=INK); greek(d, S, 540, 450, 'ΕΛΛΑΣ', 60)
ILL['griego'] = ill_griego
LIBRO = 'El cristianismo antes de Cristo'
def portada():
    im = terra_bg(4); ill = Image.new('RGBA', (W * 2, H * 2), (0, 0, 0, 0)); ILL['preso_arco'](ImageDraw.Draw(ill), 2, ill)
    ill = ill.resize((W, H)).crop((0, 300, W, 1340)).resize((int(W * 1.25), 1300)); im.alpha_composite(ill, (-(ill.width - W) // 2, 520))
    d = ImageDraw.Draw(im); d.rectangle((0, 0, W, 600), fill=(12, 17, 42, 255)); kicker(im, LIBRO); d = ImageDraw.Draw(im)
    d.text((W - 90, 296), 'C·42', font=font(88, w='SemiBold'), fill=GOLD, anchor='rm')
    for l, y in (('Alma inmortal,', 436), ('*cuerpo pecador*', 552)): rich_line(d, W / 2, y, l, 108, CREAM, center=True)
    return im.convert('RGB')
portada().save(f'{T}/portada.png')
if PORT: portada().save(SAL); sys.exit()
def t(ph, n=0):
    p = ph.split(); return [WS[i][1] for i in range(len(WS)) if [w[0] for w in WS[i:i + len(p)]] == p][n]
ESC = [('Pues es', 'griego'), ('Lo enseñaban', 'ensena'), ('El alma es', 'divina'), ('pero arrastra', 'culpa'), ('y la paga', 'preso'), ('Al morir,', 'pasa1'), ('pasa a', 'pasa2'), ('Quizá,', 'pasa3'), ('Por eso', 'carne'), ('Solo se', 'rito'), ('El iniciado', 'dioses'), ('Los demás,', 'fango')]
sc = [dict(type='night_arch', start=0, illus='preso_arco', title=['Un alma inmortal', 'en un *cuerpo pecador*'])] + [dict(type='terra', start=t(a) - .12, illus=i) for a, i in ESC]
K = t('La Iglesia') - .3
sc.append(dict(type='night_text', start=K, lines=[dict(text=x, t=t(a) - .1, y=y, size=s) for x, a, y, s in (('La Iglesia se quedó', 'La Iglesia', 740, 84), ('con casi *todo*.', 'con casi', 850, 84), ('Menos con', 'Menos con', 1030, 84), ('la *reencarnación*.', 'la reencarnación.', 1140, 84))]))
DC = WS[-1][2] + .5; json.dump(dict(cover=f'{T}/portada.png', kicker=LIBRO, code='C·42', audio=f'{T}/v.wav', duration=DC, words=WS, scenes=sc), open(f'{T}/spec.json', 'w'))
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', VZ, '-af', f'atempo={SP},aresample=44100,aformat=channel_layouts=mono,loudnorm=I=-16:TP=-1.5,aresample=44100,apad,atrim=0:{DC}', f'{T}/v.wav'], check=True)
if SOLO or not os.environ.get('SOLOFINAL'): main(f'{T}/spec.json', SAL if SOLO else f'{T}/cuerpo.mp4')
if SOLO: sys.exit()
i, c, y = 21.2, 26.96, 30.02; N = int(((y - i) / SP + 1.2) * 30)   # final sin «Y cada jueves, otro»
ult = Image.fromarray(lee(f'{T}/cuerpo.mp4', DC - .2, .1)[0]).convert('RGBA'); C = cierre(LIBRO, 'cristianismo.jpg', '1', 'jueves', LIBRO)
p = subprocess.Popen(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', f'{T}/cuerpo.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', V2, '-filter_complex',
  f'[0:v]fps=30,setsar=1[v0];[1:v]format=yuv420p,setsar=1[v1];[v0][v1]concat=n=2:v=1:a=0[v];[0:a]aresample=44100,apad,atrim=0:{DC}[a0];[2:a]atrim={i}:{y},asetpts=PTS-STARTPTS,afade=t=out:st={y - i - .04}:d=0.04,atempo={SP},aresample=44100,aformat=channel_layouts=mono,loudnorm=I=-16:TP=-1.5,aresample=44100,apad,atrim=0:{N / 30}[a1];[a0][a1]concat=n=2:v=0:a=1[a]',
  '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', SAL], stdin=subprocess.PIPE)
for k in range(N): p.stdin.write(fcierre(C, k / 30, (c - i) / SP, 999, ult).convert('RGB').tobytes())
p.stdin.close(); assert p.wait() == 0; print(round(DC + N / 30, 2), 's')
