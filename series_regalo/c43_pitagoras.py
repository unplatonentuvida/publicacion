# C·43 «¡No le pegues a ese perro!» (cap. 2 del cristianismo, Pitágoras). Uso: python3 c43_pitagoras.py salida.mp4 | STILLS=1,5 ... salida.png
# Primera mitad: el reel cristianismo_pitagoras_alma (2-dic); segunda, la comunidad. Jenófanes, fr. 7; todo sale del capítulo 2.
import subprocess, sys, os, json
SAL = sys.argv[1]; AQUI = os.path.dirname(os.path.abspath(__file__)); SOLO = os.environ.get('STILLS')
src = open(f'{AQUI}/capitulo1.py').read().split("VOZ = 'aresample")[0]; sys.argv = ['x', 'C43', SAL]; __file__ = f'{AQUI}/capitulo1.py'; exec(src)
c42 = open(f'{AQUI}/c42_alma_inmortal.py').read(); exec('def psi' + c42.split('def psi', 1)[1].split('ILL.update', 1)[0])   # alma, perro, almas que pasan
T = '/tmp/cser/c43'; os.makedirs(T, exist_ok=True); SP = 1.1; VZ = f'{AQUI}/voz_c43_pitagoras.mp3'; LIBRO = 'El cristianismo antes de Cristo'
PAL = """¡No 0|le .2|pegues .4|a .75|ese .8|perro: 1.04|es 1.76|mi 1.88|amigo 2|muerto! 2.32|Lo 3.36|gritó 3.48|Pitágoras 3.8|en 4.48|plena 4.64|calle, 4.96|según 5.68|un 6|poeta 6.16|que 6.56|se 6.68|burlaba 6.8|de 7.2|él. 7.36|Había 8.32|reconocido 8.64|a 9.24|su 9.36|amigo 9.52|en 9.8|los 9.92|gemidos 10.08|del 10.64|cachorro. 10.8|Para 12.16|Pitágoras, 12.4|el 13.36|alma 13.52|no 13.92|muere: 14.08|pasa 15.04|de 15.36|un 15.52|cuerpo 15.68|a 16.08|otro. 16.16|Y 17.12|hay 17.28|que 17.44|purificarla. 17.6|Por 18.88|eso 19.04|fundó 19.36|una 19.76|comunidad. 19.92|Silencio 21.2|durante 21.84|años, 22.24|hábito 23.08|blanco, 23.44|bienes 24.32|en 24.72|común, 24.88|y 25.68|examen 25.76|de 26.28|conciencia 26.4|cada 27.12|noche. 27.44|¿Te 28.48|suena? 28.64|Es 29.6|un 29.8|monasterio. 29.92|Cinco 31.04|siglos 31.44|antes 32|de 32.2|Jesús. 32.32"""
q = [x.split() for x in PAL.split('|')]; WS = [[a, float(b) / SP, (float(q[k + 1][1]) - .04 if k + 1 < len(q) else 32.8) / SP] for k, (a, b) in enumerate(q)]
for w in WS: w[2] = min(w[2], w[1] + .7)
FIN = 33.2 / SP; DUR = 44.1 / SP + 1.1
def _golpe(n):
    def f(d, S, img):
        robe(d, S, 800, BASE, 470, col=INK); _arm(d, S, 770, 850, 640, 700, INK, 20); d.line(P(S, 690, 640, 500, 790), fill=DARK, width=18 * S)   # el del palo
        perro(d, S, 500, BASE, 150)
        if n: psi(img, S, 495, 1084, 24); d = ImageDraw.Draw(img)
        robe(d, S, 220, BASE, 500, col=CREAM); _arm(d, S, 250, 850, 400, 800, CREAM, 20)   # Pitágoras, de blanco
    return f
ill_golpe1, ill_golpe2 = _golpe(0), _golpe(1)
def ill_grita(d, S, img):
    for x in (110, 970): column(d, S, x, 560, BASE, 70, SHADE)
    glow(img, 540, 760, 200, GOLD, S, .4); d = ImageDraw.Draw(img); robe(d, S, 540, BASE, 560, col=CREAM); greek(d, S, 540, 480, 'ΠΥΘΑΓΟΡΑΣ', 62)
    for s in (-1, 1): _arm(d, S, 540 + s * 50, 810, 540 + s * 190, 700, CREAM, 22)
    for k in range(3): d.arc(P(S, 540 - 150 - k * 50, 660 - 150 - k * 50 + 0, 540 + 150 + k * 50, 660 + 150 + k * 50), -28, 28, fill=GOLD, width=7 * S); d.arc(P(S, 390 - k * 50, 510 - k * 50, 690 + k * 50, 810 + k * 50), 152, 208, fill=GOLD, width=7 * S)
def ill_poeta(d, S, img):
    robe(d, S, 400, BASE, 540); greek(d, S, 540, 480, 'ΞΕΝΟΦΑΝΗΣ', 60); _arm(d, S, 440, 830, 600, 850, INK, 20)
    d.rectangle(P(S, 590, 740, 850, 990), fill=CREAM)
    for y in (740, 990): d.ellipse(P(S, 570, y - 20, 870, y + 20), fill=DARK)
    for k in range(4): d.line(P(S, 625, 795 + k * 44, 815 - (k == 3) * 80, 795 + k * 44), fill=DARK, width=6 * S)
    d.arc(P(S, 368, 658, 432, 706), 20, 160, fill=CREAM, width=7 * S)
def ill_amigo(d, S, img):
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); robe(ImageDraw.Draw(lay), S, 300, BASE, 500, col=CREAM); lay.putalpha(lay.split()[3].point(lambda v: int(v * .5))); img.alpha_composite(lay); d = ImageDraw.Draw(img)
    perro(d, S, 740, BASE, 260); arco(d, S, 300, 730, 930, 16); psi(img, S, 300, 960, 30); psi(img, S, 730, 1030, 34)
def ill_pura(d, S, img):
    d = psi(img, S, 540, 800, 84); greek(d, S, 540, 500, 'ΚΑΘΑΡΣΙΣ', 62); r = 150
    for a in (20, 95, 170, 245, 320): d.arc(P(S, 540 - r, 800 - r, 540 + r, 800 + r), a, a + 42, fill=INK, width=20 * S)
    for x, y, s in ((330, 1010, 26), (440, 1070, 18), (650, 1060, 22), (760, 990, 16), (540, 1110, 14)): d.polygon(P(S, x - s, y, x, y - s, x + s, y + 4, x + 4, y + s), fill=INK)
def ill_comunidad(d, S, img):
    glow(img, 540, 900, 260, GOLD, S, .4); d = ImageDraw.Draw(img); d.polygon(P(S, 150, 690, 930, 690, 540, 540), fill=INK); d.rectangle(P(S, 150, 690, 930, 722), fill=DARK)
    for x in (195, 885): column(d, S, x, 722, BASE, 60)
    robe(d, S, 540, BASE, 400, col=CREAM)
    for x, h in ((300, 290), (415, 310), (665, 310), (780, 290)): robe(d, S, x, BASE, h, col=INK)
    greek(d, S, 540, 470, 'ΚΡΟΤΩΝ', 62)
def ill_cortina(d, S, img):
    glow(img, 790, 850, 170, GOLD, S, .7); d = ImageDraw.Draw(img); robe(d, S, 800, BASE, 480, col=DARK)
    for k in range(7): d.rectangle(P(S, 620 + k * 52, 540, 650 + k * 52, BASE), fill=(150, 62, 48))
    d.rectangle(P(S, 590, 520, 1000, 546), fill=INK)
    for x, h in ((170, 330), (320, 360), (470, 330)): robe(d, S, x, BASE, h); _arm(d, S, x + 30, BASE - h * .6, x + 12, BASE - h * .84, CREAM, 10)
    greek(d, S, 320, 620, 'ΣΙΓΗ', 62)
def ill_habito(d, S, img):
    glow(img, 540, 850, 260, (240, 230, 210), S, .35); d = ImageDraw.Draw(img)
    for x, h in ((190, 450), (365, 480), (540, 520), (715, 480), (890, 450)): robe(d, S, x, BASE, h, col=CREAM)
def ill_bienes(d, S, img):
    for x in (200, 420, 660, 880): robe(d, S, x, 1060, 400, col=CREAM)
    glow(img, 540, 930, 170, GOLD, S, .5); d = ImageDraw.Draw(img); d.rectangle(P(S, 110, 980, 970, 1016), fill=INK)
    for x in (150, 900): d.rectangle(P(S, x, 1016, x + 32, BASE), fill=INK)
    for k, (x, y) in enumerate(((470, 958), (530, 958), (590, 958), (500, 916), (560, 916), (530, 874))): coin(d, S, x, y, 27)
    greek(d, S, 540, 500, 'ΚΟΙΝΑ ΤΑ ΦΙΛΩΝ', 52)
def ill_examen(d, S, img):
    d.rectangle(P(S, 560, 440, 900, 800), fill=(24, 30, 62)); glow(img, 740, 590, 60, CREAM, S, .6); d = ImageDraw.Draw(img); d.ellipse(P(S, 680, 530, 790, 640), fill=CREAM); d.ellipse(P(S, 712, 516, 812, 616), fill=(24, 30, 62))
    for x, y in ((610, 500), (840, 700), (640, 730), (850, 500)): d.ellipse(P(S, x - 4, y - 4, x + 4, y + 4), fill=CREAM)
    d.rectangle(P(S, 548, 800, 912, 826), fill=INK); robe(d, S, 380, BASE, 500, kneel=True, col=CREAM); _arm(d, S, 410, 920, 500, 880, CREAM, 18); candle(d, S, img, 620, BASE, 130)
def ill_monasterio(d, S, img):
    glow(img, 540, 860, 330, GOLD, S, .35); d = ImageDraw.Draw(img); d.rectangle(P(S, 120, 850, 960, BASE), fill=INK); d.rectangle(P(S, 430, 600, 650, BASE), fill=INK); d.polygon(P(S, 410, 600, 670, 600, 540, 480), fill=DARK); d.rectangle(P(S, 100, 826, 980, 852), fill=DARK)
    d.pieslice(P(S, 485, 640, 595, 750), 180, 360, fill=(198, 128, 84)); d.rectangle(P(S, 485, 694, 595, 780), fill=(198, 128, 84)); d.polygon(P(S, 512, 745, 568, 745, 556, 690, 524, 690), fill=GOLD); d.ellipse(P(S, 532, 742, 548, 758), fill=GOLD)
    for x in (190, 310, 710, 830): d.pieslice(P(S, x - 42, 930, x + 42, 1014), 180, 360, fill=(198, 128, 84)); d.rectangle(P(S, x - 42, 971, x + 42, BASE), fill=(198, 128, 84)); robe(d, S, x, BASE, 150, col=CREAM)
    d.pieslice(P(S, 480, 940, 600, 1060), 180, 360, fill=GOLD); d.rectangle(P(S, 480, 999, 600, BASE), fill=GOLD)
ILL.update({k[4:]: v for k, v in list(globals().items()) if k.startswith('ill_')})
def portada():   # naranja sin arco, código abajo a la izquierda
    im = terra_bg(4); ill = Image.new('RGBA', (W * 2, H * 2), (0, 0, 0, 0)); ILL['golpe2'](ImageDraw.Draw(ill), 2, ill)
    ill = ill.resize((W, H)).crop((0, 520, W, 1162)); im.alpha_composite(ill, (0, 748))
    d = ImageDraw.Draw(im); d.rectangle((0, 1389, W, 1419), fill=(120, 66, 40, 255)); d.rectangle((0, 0, W, 600), fill=(12, 17, 42, 255)); kicker(im, LIBRO); d = ImageDraw.Draw(im)
    d.text((100, 296), 'Capítulo 2 de 12', font=font(52, True), fill=GOLD, anchor='lm'); d.text((44, 1524), 'C·43', font=font(86, w='SemiBold'), fill=CREAM, anchor='ls')
    for l, y in (('«¡No le pegues', 436), ('a ese *perro*!»', 546)): rich_line(d, W / 2, y, l, 100, CREAM, center=True)
    return im.convert('RGB')
portada().save(f'{T}/portada.png'); portada().save(f'{AQUI}/../C43_portada.png')
def t(ph, n=0):
    p = ph.split(); return [WS[i][1] for i in range(len(WS)) if [w[0] for w in WS[i:i + len(p)]] == p][n]
ESC = [('es mi', 'golpe2'), ('Lo gritó', 'grita'), ('según un', 'poeta'), ('Había', 'amigo'), ('Para Pitágoras,', 'divina'), ('pasa de', 'pasa2'), ('a otro.', 'pasa3'), ('Y hay', 'pura'), ('Por eso', 'comunidad'), ('Silencio', 'cortina'), ('hábito', 'habito'), ('bienes', 'bienes'), ('y examen', 'examen'), ('¿Te suena?', 'monasterio')]
sc = [dict(type='terra', start=0, illus='golpe1')] + [dict(type='terra', start=t(a) - .1, illus=i) for a, i in ESC]
sc.append(dict(type='night_text', start=t('Es un') - .15, lines=[dict(text=x, t=t(a) - .1, y=y, size=s) for x, a, y, s in (('Es un *monasterio*.', 'Es un', 800, 92), ('Cinco siglos', 'Cinco siglos', 990, 84), ('antes de Jesús.', 'antes de', 1100, 84))]))
AU = f'{T}/v.wav'; subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', VZ, '-af', f'atempo={SP},aresample=44100,aformat=channel_layouts=mono,loudnorm=I=-16:TP=-1.5,aresample=44100,apad,atrim=0:{DUR}', AU], check=True)
json.dump(dict(cover=f'{T}/portada.png', kicker=LIBRO, code='', audio=AU, duration=FIN, words=WS, scenes=sc), open(f'{T}/spec.json', 'w'))
if SOLO or not os.environ.get('SOLOFINAL'): main(f'{T}/spec.json', SAL if SOLO else f'{T}/cuerpo.mp4')
if SOLO: sys.exit()
NC = int(FIN * 30); N = int(DUR * 30) - NC; ult = Image.fromarray(lee(f'{T}/cuerpo.mp4', FIN - .2, .1)[0]).convert('RGBA'); C = cierre(LIBRO, 'cristianismo.jpg', '2', 'jueves', f'{LIBRO} · 2 de 12')
p = subprocess.Popen(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', f'{T}/cuerpo.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', AU, '-filter_complex',
  '[0:v]fps=30,setsar=1[v0];[1:v]format=yuv420p,setsar=1[v1];[v0][v1]concat=n=2:v=1:a=0[v]', '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', SAL], stdin=subprocess.PIPE)
for k in range(N): p.stdin.write(fcierre(C, k / 30, 39.28 / SP - FIN, 42.4 / SP - FIN, ult).convert('RGB').tobytes())
p.stdin.close(); assert p.wait() == 0; print(round(DUR, 2), 's')
