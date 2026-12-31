# Reels de regalo, uno por libro: P·56 (gato) y C·41 (cristianismo). python3 build_regalo.py p56|c41 [render], desde la carpeta motor de cada reel
import subprocess, sys
R, MODE = sys.argv[1], (sys.argv[2:] or ['hoja'])[0]; sys.argv = ['x']
exec(open('arco.py').read().split("if __name__")[0])
T = f'/tmp/cser/{R}'; SP = 1.1
WORDS = [[w, float(a) / SP, float(b) / SP] for w, a, b in (x.rsplit(' ', 2) for x in open('raw.txt').read().strip().split('|'))]
CHUNKS = chunks(WORDS); dur = round(WORDS[-1][2] + 2.4, 2); ALL = set(range(len(WORDS)))
def st(ph):
    p = ph.split()
    for i in range(len(WORDS)):
        if [w[0] for w in WORDS[i:i + len(p)]] == p: return WORDS[i][1]
    raise SystemExit('no encuentro: ' + ph)
subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', 'voz.mp3', '-filter_complex', f'[0:a]atempo={SP},loudnorm=I=-14:TP=-1.5[o]', '-map', '[o]', '-ar', '44100', f'{T}/voz.wav'], check=True)
LIB = Image.open('gato.jpg' if R == 'p56' else 'cristianismo.jpg').convert('RGB'); KK = 'Platón y el gato' if R == 'p56' else 'El cristianismo antes de Cristo'
def suave(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
NB = night_bg(7); kicker(NB, KK)
def cover(o, cx, cy, w):
    w = int(w); h = int(w * LIB.height / LIB.width); x, y = int(cx - w / 2), int(cy - h / 2)
    sh = Image.new('L', (w + 120, h + 120), 0); ImageDraw.Draw(sh).rectangle((60, 74, w + 60, h + 74), fill=170)
    o.paste((0, 0, 0), (x - 60, y - 60), sh.filter(ImageFilter.GaussianBlur(24)))
    o.paste(LIB.resize((w, h), Image.LANCZOS), (x, y)); ImageDraw.Draw(o).rectangle((x, y, x + w - 1, y + h - 1), outline=GOLD, width=2)
def ctext(o, tx, y, sz, a=1):
    lay = Image.new('RGBA', o.size, (0, 0, 0, 0)); rich_line(ImageDraw.Draw(lay), 540, y, tx, sz, CREAM, center=True, alpha=int(255 * suave(a))); o.alpha_composite(lay)
def ap(ph, t): return (t - st(ph) + .1) / .3
# --- dibujos nuevos ---
CUEVA, MURO, SOMBRA = (44, 28, 24), (196, 134, 84), (58, 36, 26)
def gato(d, S, cx, base, h, col):
    k = h / 100; q = lambda *v: [(cx + v[i] * k if i % 2 == 0 else base + v[i] * k) * S for i in range(len(v))]
    d.ellipse(q(-26, -58, 26, 0), fill=col); d.ellipse(q(-32, -26, 32, 0), fill=col); d.ellipse(q(-20, -88, 20, -50), fill=col)
    d.polygon(q(-19, -72, -17, -100, -3, -86), fill=col); d.polygon(q(19, -72, 17, -100, 3, -86), fill=col)
    d.arc(q(18, -46, 58, 0), -80, 130, fill=col, width=int(8 * k * S))
def pajaro(d, S, cx, cy, h, col):
    k = h / 100; q = lambda *v: [(cx + v[i] * k if i % 2 == 0 else cy + v[i] * k) * S for i in range(len(v))]
    d.ellipse(q(-34, -20, 26, 18), fill=col); d.ellipse(q(14, -36, 44, -8), fill=col); d.polygon(q(42, -26, 60, -20, 42, -15), fill=col); d.polygon(q(-28, -4, -66, -20, -60, 12), fill=col); d.line(q(-4, 16, -4, 42), fill=col, width=int(4 * k * S)); d.line(q(8, 16, 8, 42), fill=col, width=int(4 * k * S))
def cueva(d, S, img):
    d.rectangle(P(S, 0, 330, 1080, BASE), fill=CUEVA); d.rounded_rectangle(P(S, 90, 390, 990, 800), radius=26 * S, fill=MURO)
def presos(d, S, xs=(330, 540, 750)):
    for x in xs:
        d.ellipse(P(S, x - 34, BASE - 250, x + 34, BASE - 182), fill=(122, 80, 58)); d.rounded_rectangle(P(S, x - 58, BASE - 178, x + 58, BASE + 40), radius=46 * S, fill=(122, 80, 58))
    for x in range(int(xs[0] - 100), int(xs[-1] + 100), 34): d.ellipse(P(S, x, BASE - 92, x + 40, BASE - 72), outline=CREAM, width=4 * S)
    d.rectangle(P(S, 0, BASE, 1080, BASE + 60), fill=CUEVA)
def ill_cueva1(d, S, img): cueva(d, S, img); gato(d, S, 540, 770, 330, SOMBRA); presos(d, S)
def ill_cueva2(d, S, img):
    cueva(d, S, img); gato(d, S, 240, 740, 210, SOMBRA); pajaro(d, S, 535, 670, 170, SOMBRA)
    d.text((830 * S, 760 * S), '?', font=font(260 * S, w='SemiBold'), fill=SOMBRA, anchor='ms'); presos(d, S)
def ill_cueva3(d, S, img):   # la máquina, encadenada, mira fotos
    cueva(d, S, img)
    for r in range(2):
        for c in range(4):
            x, y = 135 + c * 208, 412 + r * 190; d.rectangle(P(S, x, y, x + 186, y + 172), fill=(30, 42, 88), outline=CREAM, width=6 * S); gato(d, S, x + 86 + (c * 7 + r * 11) % 18 - 6, y + 160, 118 + (c * 13 + r * 17) % 26, GOLD)
    d.rounded_rectangle(P(S, 390, BASE - 260, 690, BASE - 60), radius=18 * S, fill=INK, outline=CREAM, width=5 * S)
    d.text((540 * S, (BASE - 128) * S), 'IA', font=font(110 * S, w='SemiBold'), fill=GOLD, anchor='ms')
    d.polygon(P(S, 500, BASE - 60, 580, BASE - 60, 620, BASE, 460, BASE), fill=(122, 80, 58))
    for x in range(250, 810, 34): d.ellipse(P(S, x, BASE - 48, x + 40, BASE - 28), outline=CREAM, width=4 * S)
def ill_fotos(d, S, img):    # millones de fotos
    rn = random.Random(4)
    for r in range(4):
        for c in range(5):
            x, y = 95 + c * 180, 400 + r * 180; d.rectangle(P(S, x, y, x + 166, y + 166), fill=(30, 42, 88), outline=CREAM, width=4 * S); k = (r * 5 + c * 3) % 4
            if k in (0, 2): gato(d, S, x + 78, y + 154, 110 + rn.randrange(26), GOLD)
            elif k == 1: pajaro(d, S, x + 84, y + 84, 105, CREAM)
            else: xtree(d, S, img, x + 83, y + 22, 122, 90, col=CREAM, bulbs=False)
for n in ('cueva1', 'cueva2', 'cueva3', 'fotos'): ILL[n] = globals()['ill_' + n]
_c = {}
def terra(n):
    def f(o, t):
        if n not in _c: b = terra_bg().copy(); b.alpha_composite(terra_layer(n, PANEL)); kicker(b, KK, DARK); _c[n] = b
        o.paste(_c[n], (0, 0))
    f.terra = True; return f
# --- escenas ---
def abre(o, t):
    ctext(o, 'Te regalo', 345, 92); ctext(o, 'el *prólogo*' if R == 'p56' else 'la *introducción*', 470, 124); cover(o, 540, 945, 520 + 5 * t)
    if t < 1.0: ImageDraw.Draw(o).text((984, 270), 'P·56' if R == 'p56' else 'C·41', font=font(60, w='SemiBold'), fill=GOLD, anchor='rm')
def zoom(o, t):
    Z = LIB.crop((290, 690, 1460, 2111)); k = 1 + .012 * (t - SC[2][0]); w, h = Z.size; cw, ch = w / k, h / k
    o.paste(Z.resize((880, 1069), Image.LANCZOS, box=((w - cw) / 2, (h - ch) / 2, (w + cw) / 2, (h + ch) / 2)), (100, 300)); ImageDraw.Draw(o).rectangle((100, 300, 979, 1368), outline=GOLD, width=2)
def texto(*ls):
    def f(o, t):
        for tx, y, sz, ph in ls: ctext(o, tx, y, sz, ap(ph, t))
    f.nosub = True; return f
CR = ['Dios de Dios, Luz de Luz', 'engendrado, no creado', 'de la misma naturaleza que el Padre', 'nacido del Padre', 'antes de todos los siglos']
def credo(o, a):
    ctext(o, '¿Cuáles dijo *Jesús*?', 430, 100, ap('cuáles', a)); lay = Image.new('RGBA', o.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i, l in enumerate(CR):
        y = 620 + i * 130; f = font(62, True); n = f.getlength(l); al = suave((a - st('Coge') - i * .28) / .3); q = suave((a - st('prácticamente') - i * .16) / .3)
        d.text((540, y), l, font=f, fill=tuple(int(x + (z - x) * q * .75) for x, z in zip(CREAM, DIM)) + (int(255 * al),), anchor='ms')
        if q > 0: d.line((528 - n / 2, y - 18, 528 - n / 2 + (n + 24) * q, y - 18), fill=GOLD, width=5)
    o.alpha_composite(lay)
def fin(o, t):
    cover(o, 540, 640, 470); ImageDraw.Draw(o).rounded_rectangle((110, 1040, 970, 1270), radius=18, outline=GOLD, width=4)
    ctext(o, 'Comenta *' + ('GATO' if R == 'p56' else 'CREDO') + '*', 1142, 98); ctext(o, 'y te mando ' + ('el prólogo' if R == 'p56' else 'la introducción') + ' por privado', 1224, 54, ap('y te mando', t))
    q = (t - WORDS[-1][2] + .2) / .3; ctext(o, 'O léelo ya, gratis, en' if R == 'p56' else 'O léela ya, gratis, en', 1375, 50, q); ctext(o, '*unplatonentuvida.com/' + ('prologo' if R == 'p56' else 'introduccion') + '*', 1455, 60, q)
fin.nosub = True
if R == 'p56':
    SC = [(0, abre), (st('Una máquina'), terra('fotos')), (st('y aprendió'), zoom), (st('Platón contó'), terra('platon_libro')), (st('Unos'), terra('cueva1')), (st('Les ponen'), terra('cueva2')),
          (st('Eso hace'), terra('cueva3')),
          (st('Pero para'), texto(('*Acertar*', 860, 150, 'acertar no'), ('no es *saber*', 1030, 150, 'no es'))),
          (st('¿La máquina'), texto(('¿La máquina *sabe*', 760, 104, '¿La máquina'), ('lo que es un gato,', 890, 104, 'lo que es'), ('o solo *acierta*?', 1070, 124, 'o solo'))), (st('Comenta'), fin)]
else:
    SC = [(0, abre), (st('Coge'), credo), (st('Entonces,'), texto(('¿De dónde salió', 700, 110, '¿de dónde'), ('*lo demás*?', 840, 130, 'lo demás?'), ('Casi todo estaba', 1060, 100, 'Casi todo'), ('ya en *Grecia*', 1190, 124, 'ya en'))),
          (st('El alma'), terra('alma_suelta')), (st('El premio'), terra('juez_tres')), (st('El rito'), terra('tirso_muchos')), (st('Lo dijeron'), terra('orfeo_lira')), (st('lo enseñó'), terra('pitagoras')), (st('y Platón'), terra('platon_libro')),
          (st('Hubo'), texto(('Hubo un *cristianismo*', 660, 100, 'Hubo un'), ('antes de Cristo', 790, 116, 'antes de Cristo.'), ('Le faltaban un nombre', 1000, 84, 'Le faltaban'), ('y un *héroe*', 1110, 96, 'y un héroe.'))), (st('Comenta'), fin)]
SC = [(max(0, s - .1), f) for s, f in SC]
def esc(i, t):
    f = SC[i][1]; o = NB.copy(); f(o, t)
    if not getattr(f, 'nosub', 0): draw_sub(o, t, ALL, 1312 if getattr(f, 'terra', 0) else 1465, light=not getattr(f, 'terra', 0))
    return o.convert('RGB')
def frame(t):
    i = max(k for k, s in enumerate(SC) if s[0] <= t); im = esc(i, t); q = (t - SC[i][0]) / .22
    return Image.blend(esc(i - 1, SC[i][0] - .01), im, q) if i and q < 1 else im
NOM = dict(p56='P56', c41='C41')[R]; frame(.3).save(f'../{NOM}_portada.png')
if MODE == 'render':
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', f'{T}/voz.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-af', 'apad', '-t', str(dur), '-movflags', '+faststart', f'{T}/{NOM}.mp4'], stdin=subprocess.PIPE)
    for k in range(int(dur * FPS)): p.stdin.write(frame(k / FPS).tobytes())
    p.stdin.close(); p.wait()
else:
    ts = [.3] + [n - .15 for n in [s[0] for s in SC[1:]] + [dur]]; h = Image.new('RGB', (360 * 6, 1280))
    for k, t in enumerate(ts): h.paste(frame(t).resize((360, 640)), ((k % 6) * 360, k // 6 * 640))
    h.save(f'{T}/hoja.png')
print(R, dur)
