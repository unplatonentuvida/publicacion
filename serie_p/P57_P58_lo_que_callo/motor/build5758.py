# Pareja P·57 (pregunta) y P·58 (respuesta). python3 build5758.py p57|p58 [render], desde esta carpeta. Fuentes EB Garamond en /tmp/font/x.ttf e it.ttf
import subprocess, sys, os
R = sys.argv[1]; MODE = (sys.argv[2:] or ['hoja'])[0]; sys.argv = ['x']
exec(open('arco.py').read().split("if __name__")[0])
T = f'/tmp/cser/{R}b'; os.makedirs(T, exist_ok=True); SP = 1.1; KK = 'Platón responde'; NOM = R.upper(); COD = NOM[0] + '·' + NOM[1:]
WORDS = [[w, float(a) / SP, float(b) / SP] for w, a, b in (x.rsplit(' ', 2) for x in open(f'raw_{R}.txt').read().strip().split('|'))]
CHUNKS = chunks(WORDS); dur = round(WORDS[-1][2] + 1.8, 2); ALL = set(range(len(WORDS)))
def st(ph):
    p = ph.split()
    for i in range(len(WORDS)):
        if [w[0] for w in WORDS[i:i + len(p)]] == p: return WORDS[i][1]
    raise SystemExit('no encuentro: ' + ph)
subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', f'voz_{R}.mp3', '-filter_complex', f'[0:a]atempo={SP},loudnorm=I=-14:TP=-1.5[o]', '-map', '[o]', '-ar', '44100', f'{T}/voz.wav'], check=True)
LIB = Image.open('gato.jpg').convert('RGB')
def suave(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
NB = night_bg(7); kicker(NB, KK)
def cover(o, cx, cy, w):
    h = int(w * LIB.height / LIB.width); x, y = int(cx - w / 2), int(cy - h / 2)
    sh = Image.new('L', (w + 120, h + 120), 0); ImageDraw.Draw(sh).rectangle((60, 74, w + 60, h + 74), fill=170)
    o.paste((0, 0, 0), (x - 60, y - 60), sh.filter(ImageFilter.GaussianBlur(24)))
    o.paste(LIB.resize((w, h), Image.LANCZOS), (x, y)); ImageDraw.Draw(o).rectangle((x, y, x + w - 1, y + h - 1), outline=GOLD, width=2)
def ctext(o, tx, y, sz, a=1):
    lay = Image.new('RGBA', o.size, (0, 0, 0, 0)); rich_line(ImageDraw.Draw(lay), 540, y, tx, sz, CREAM, center=True, alpha=int(255 * suave(a))); o.alpha_composite(lay)
def ap(ph, t): return (t - st(ph) + .1) / .3
# --- dibujos nuevos ---
def chispa(d, S, cx, cy, r, col=GOLD):
    pts = [(cx + (r if k % 2 == 0 else r * .28) * math.sin(math.pi * k / 4), cy - (r if k % 2 == 0 else r * .28) * math.cos(math.pi * k / 4)) for k in range(8)]
    d.polygon([(a * S, b * S) for a, b in pts], fill=col)
def rollo(d, S, cx, cy, w, h, lineas=0):
    d.rectangle(P(S, cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), fill=CREAM)
    for s in (-1, 1): d.rounded_rectangle(P(S, cx + s * w / 2 - 26, cy - h / 2 - 24, cx + s * w / 2 + 26, cy + h / 2 + 24), radius=22 * S, fill=INK)
    for r in range(lineas): d.line(P(S, cx - w / 2 + 70, cy - h / 2 + 50 + r * 44, cx + w / 2 - 70 - (r % 3) * 40, cy - h / 2 + 50 + r * 44), fill=DARK, width=6 * S)
def ill_blanco_arco(d, S, img):      # rollo en blanco y Platón delante, con la pluma parada
    floor(d, S, 1240); rollo(d, S, 640, 930, 370, 330); robe(d, S, 290, 1240, 430); _arm(d, S, 320, 990, 480, 930)
    d.line(P(S, 480, 930, 530, 830), fill=GOLD, width=10 * S)
def ill_dialogos(d, S, img):
    n = 0
    for f, k in enumerate((8, 7, 6, 5, 3)):
        for c in range(k):
            x, y = 540 + (c - (k - 1) / 2) * 104, 1108 - f * 90; d.ellipse(P(S, x - 48, y - 44, x + 48, y + 44), fill=CREAM, outline=INK, width=6 * S)
            d.arc(P(S, x - 28, y - 26, x + 28, y + 26), 0, 300, fill=DARK, width=5 * S); d.ellipse(P(S, x - 8, y - 8, x + 8, y + 8), fill=DARK); n += 1
    greek(d, S, 540, 590, 'ΔΙΑΛΟΓΟΙ', 72)
def ill_carta(d, S, img):
    rollo(d, S, 540, 830, 560, 420, 7); d.ellipse(P(S, 640, 930, 740, 1030), fill=WINE); greek(d, S, 690, 980, 'Π', 58, CREAM)
    greek(d, S, 540, 500, 'ΕΠΙΣΤΟΛΗ Ζ', 66)
def ill_vacio(d, S, img): rollo(d, S, 540, 780, 640, 480)
def ill_nodecir(d, S, img):          # uno habla y el bocadillo sale vacío
    robe(d, S, 260, BASE, 430); robe(d, S, 820, BASE, 430); _arm(d, S, 300, 900, 420, 850)
    d.rounded_rectangle(P(S, 350, 470, 830, 690), radius=60 * S, fill=CREAM); d.polygon(P(S, 390, 670, 470, 680, 340, 760), fill=CREAM)
    greek(d, S, 590, 580, 'ΟΥ ΡΗΤΟΝ', 66)
def ill_convivir(d, S, img):         # maestro y discípulo; el sol recorre el cielo
    for k in range(7):
        a = math.radians(200 + k * 140 / 6); x, y = 540 + 420 * math.cos(a), 800 + 330 * math.sin(a); d.ellipse(P(S, x - 30, y - 30, x + 30, y + 30), fill=GOLD if k % 2 == 0 else CREAM)
        if k % 2: d.ellipse(P(S, x - 12, y - 34, x + 40, y + 20), fill=(206, 140, 98))
    robe(d, S, 400, BASE, 400, staff=False); robe(d, S, 680, BASE, 330); _arm(d, S, 440, 930, 530, 900); _arm(d, S, 650, 950, 570, 910)
    greek(d, S, 540, 680, 'ΣΥΝΟΥΣΙΑ', 60)
def alma(d, S, img, x, h=430):
    robe(d, S, x, BASE, h); glow(img, x, BASE - h * .5, 90, GOLD, S, .9); d = ImageDraw.Draw(img); d.polygon(P(S, x, BASE - h * .66, x + 28, BASE - h * .47, x, BASE - h * .37, x - 28, BASE - h * .47), fill=GOLD); return d
def ill_salta(d, S, img):            # la chispa salta de la hoguera al alma
    d = fire(d, S, img, 260, BASE, 2.2)
    for k in range(5):
        u = (k + 1) / 6; x, y = 280 + 460 * u, 860 - 260 * math.sin(math.pi * u) + 80 * u; chispa(d, S, x, y, 20 + 5 * k)
    d = alma(d, S, img, 780); greek(d, S, 540, 460, 'ΕΞΑΙΦΝΗΣ', 66)
def ill_sola(d, S, img):
    glow(img, 540, 900, 300, GOLD, S, .5); d = ImageDraw.Draw(img); alma(d, S, img, 540, 520); greek(d, S, 540, 500, 'ΦΩΣ', 80)
def ill_frotar(d, S, img):
    glow(img, 540, 800, 170, GOLD, S, .8); d = ImageDraw.Draw(img)
    d.line(P(S, 190, 1010, 760, 700), fill=INK, width=46 * S); d.line(P(S, 890, 1010, 320, 700), fill=DARK, width=46 * S)
    for x, y, r in ((540, 790, 74), (440, 610, 26), (560, 560, 34), (660, 630, 22)): chispa(d, S, x, y, r)
    greek(d, S, 230, 1100, 'ΟΝΟΜΑ', 54); greek(d, S, 850, 1100, 'ΛΟΓΟΣ', 54)
def bocadillo(d, S, x0, y0, x1, y1, px, py): d.rounded_rectangle(P(S, x0, y0, x1, y1), radius=60 * S, fill=CREAM); d.polygon(P(S, x0 + 60, y1 - 20, x0 + 140, y1 - 10, px, py), fill=CREAM)
def ill_preguntan(d, S, img):
    for x in (160, 290, 420): robe(d, S, x, BASE, 330)
    robe(d, S, 850, BASE, 440, col=CREAM); bocadillo(d, S, 330, 470, 610, 700, 330, 800)
    d.text((470 * S, 672 * S), '?', font=font(230 * S, w='SemiBold'), fill=INK, anchor='ms'); greek(d, S, 850, 640, 'ΣΩΚΡΑΤΗΣ', 48)
def ill_pasa(d, S, img):
    robe(d, S, 730, BASE, 470, col=CREAM); _arm(d, S, 690, 850, 560, 780, col=CREAM, w=20); _arm(d, S, 770, 850, 900, 780, col=CREAM, w=20)
    d.rounded_rectangle(P(S, 170, 450, 560, 660), radius=60 * S, fill=CREAM); d.polygon(P(S, 440, 640, 520, 630, 650, 720), fill=CREAM)
    for x in (285, 365, 445): d.ellipse(P(S, x - 16, 539, x + 16, 571), fill=INK)
def publico(d, S, xs, h=230):
    for x in xs: robe(d, S, x, BASE, h)
def ill_leccion(d, S, img):
    d.rectangle(P(S, 130, 1060, 400, BASE), fill=DARK); robe(d, S, 265, 1060, 400); _arm(d, S, 300, 790, 420, 720)
    publico(d, S, (520, 630, 740, 850, 960)); greek(d, S, 620, 560, 'ΑΚΡΟΑΣΙΣ', 64)
def ill_burla(d, S, img):
    d.rectangle(P(S, 130, 1060, 400, BASE), fill=DARK); robe(d, S, 265, 1060, 400)
    for x, t in ((530, 'ΧΑ'), (690, 'ΧΑ')): bocadillo(d, S, x - 80, 660, x + 80, 780, x, 850); greek(d, S, x, 720, t, 56)
    publico(d, S, (540, 700), 260)
    for x in (850, 960): robe(d, S, x, BASE, 260); _arm(d, S, x - 24, 980, x - 60, 860, w=12); _arm(d, S, x + 24, 980, x + 54, 860, w=12)
def ill_sol_arco(d, S, img): d = sun(d, S, img, 540, 860, 120); floor(d, S, 1240); robe(d, S, 300, 1240, 270); _arm(d, S, 325, 1050, 415, 985)
def ill_senala(d, S, img): d = sun(d, S, img, 720, 620, 100); robe(d, S, 300, BASE, 440, col=CREAM); _arm(d, S, 340, 850, 480, 760, col=CREAM, w=18); greek(d, S, 720, 880, 'ΗΛΙΟΣ', 64)
def ill_cosas(d, S, img):
    d = sun(d, S, img, 540, 540, 90); amphora(d, S, 250, BASE, 330); d = xtree(d, S, img, 540, 800, 360, 270, bulbs=False); robe(d, S, 830, BASE, 340)
def ill_ideas(d, S, img):
    d = sun(d, S, img, 540, 560, 100); greek(d, S, 540, 780, 'ΑΓΑΘΟΝ', 70); w = 12 * S
    d.ellipse(P(S, 170, 890, 370, 1090), outline=CREAM, width=w); d.line(P(S, 540, 890, 650, 1086, 430, 1086, 540, 890, 650, 1086), fill=CREAM, width=w, joint='curve'); d.rectangle(P(S, 720, 896, 910, 1086), outline=CREAM, width=w)
def ill_carta2(d, S, img): rollo(d, S, 540, 830, 660, 420, 0); greek(d, S, 540, 780, 'ΑΚΡΑ', 76); greek(d, S, 540, 890, 'ΚΑΙ ΠΡΩΤΑ', 76); greek(d, S, 540, 500, 'ΕΠΙΣΤΟΛΗ Ζ', 66)
def ill_esperan(d, S, img):
    d.rectangle(P(S, 130, 1060, 400, BASE), fill=DARK); robe(d, S, 265, 1060, 400); publico(d, S, (520, 630, 740, 850, 960))
    d.rounded_rectangle(P(S, 480, 540, 1000, 760), radius=80 * S, fill=CREAM)
    for x, y, r in ((700, 800, 18), (715, 850, 12)): d.ellipse(P(S, x - r, y - r, x + r, y + r), fill=CREAM)
    for k in range(3): coin(d, S, 570 + k * 50, 680 - k * 30, 36)
    amphora(d, S, 880, 740, 170)
def ill_numeros(d, S, img):
    robe(d, S, 230, BASE, 460); _arm(d, S, 270, 850, 400, 770); w = 12 * S
    d.line(P(S, 480, 900, 700, 900, 480, 690, 480, 900, 700, 900), fill=INK, width=w, joint='curve'); d.ellipse(P(S, 760, 690, 970, 900), outline=INK, width=w); d.line(P(S, 865, 795, 970, 795), fill=INK, width=w)
    greek(d, S, 725, 1030, 'Α · Β · Γ · Δ', 76)
    for x, y, r in ((480, 500, 34), (640, 430, 24), (780, 540, 38), (930, 450, 28)): d = gstar(img, S, x, y, r)
def ill_deslumbra(d, S, img):
    glow(img, 760, 600, 210, GOLD, S, .35); d = ImageDraw.Draw(img); d = sun(d, S, img, 760, 620, 105); robe(d, S, 300, BASE, 440)
    d.line(P(S, 340, 850, 430, 800, 350, 745), fill=INK, width=18 * S, joint='curve')
for n in [k[4:] for k in list(globals()) if k.startswith('ill_')]: ILL[n] = globals()['ill_' + n]
_c = {}
def terra(n):
    def f(o, t):
        if n not in _c: b = terra_bg().copy(); b.alpha_composite(terra_layer(n, PANEL)); kicker(b, KK, DARK); _c[n] = b
        o.paste(_c[n], (0, 0))
    f.terra = True; return f
def abre(o, t):
    if 'a' not in _c: _c['a'] = arch_layer('blanco_arco' if R == 'p57' else 'sol_arco')
    o.alpha_composite(_c['a'])
    for tx, y, sz in ((('Lo que Platón', 380, 104), ('no quiso *escribir*', 505, 112)) if R == 'p57' else (('Lo que calló Platón:', 380, 100), ('qué es el *Bien*', 505, 124))): ctext(o, tx, y, sz)
    if t < 1.0: ImageDraw.Draw(o).text((984, 590), COD, font=font(54, w='SemiBold'), fill=GOLD, anchor='rs')
def texto(*ls):
    def f(o, t):
        for tx, y, sz, ph in ls: ctext(o, tx, y, sz, ap(ph, t))
    f.nosub = True; return f
def caja(o, y0, y1, a):
    if a > 0: lay = Image.new('RGBA', o.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle((110, y0, 970, y1), radius=18, outline=GOLD + (int(255 * suave(a)),), width=4); o.alpha_composite(lay)
def fin57(o, t):
    ctext(o, 'Lo explico en', 520, 56); ctext(o, '«La silla que falta»', 620, 84, ap('«La silla', t)); ctext(o, 'capítulo 10', 710, 60, ap('capítulo', t)); q = ap('Comenta', t)
    caja(o, 880, 1140, q); ctext(o, 'Comenta *CARTA*', 990, 104, q); ctext(o, 'y te mando la respuesta', 1085, 64, ap('y te mando', t))
def fin58(o, t):
    cover(o, 540, 600, 430); ctext(o, 'Capítulo 9: «La escalera en un punto»', 1010, 50, ap('capítulo', t)); q = ap('Con tu', t)
    caja(o, 1070, 1380, q); ctext(o, 'Con tu *comentario*', 1165, 88, q); ctext(o, 'te regalamos parte del libro', 1250, 60, ap('te regalamos', t)); ctext(o, '«Platón y el gato»', 1335, 64, ap('«Platón', t))
fin57.nosub = fin58.nosub = True
if R == 'p57':
    SC = [(0, abre), (st('En la República'), terra('preguntan')), (st('Y el hombre'), terra('pasa')), (st('En una'), terra('carta')), (st('sobre lo'), terra('vacio')), (st('Dice que'), terra('convivir')), (st('hasta que'), terra('salta')),
          (st('Una vez'), terra('leccion')), (st('Y cuentan'), terra('burla')), (st('¿Qué era?'), texto(('¿Qué *era*?', 900, 190, '¿Qué era?'))), (st('Lo explico'), fin57)]
else:
    SC = [(0, abre), (st('Sócrates solo'), terra('senala')), (st('El sol hace'), terra('cosas')), (st('El Bien hace'), terra('ideas')), (st('En la carta,'), terra('carta2')), (st('Y un día'), terra('leccion')), (st('La gente'), terra('esperan')), (st('Platón habló'), terra('numeros')),
          (st('Y acabó'), texto(('Y acabó diciendo que', 760, 76, 'Y acabó'), ('el Bien es el *Uno*', 910, 118, 'el Bien es'))), (st('No lo escondía.'), terra('deslumbra')), (st('Pero gracias'), terra('cosas')),
          (st('¿Y tú,'), texto(('¿Y tú, sabrías decir', 800, 92, '¿Y tú,'), ('qué es el *Bien*?', 950, 130, 'qué es el Bien?'))), (st('Esa carta'), fin58)]
SC = [(max(0, s - .1), f) for s, f in SC]
def esc(i, t):
    f = SC[i][1]; o = NB.copy(); f(o, t)
    if not getattr(f, 'nosub', 0): draw_sub(o, t, ALL, 1312 if getattr(f, 'terra', 0) else 1430, light=not getattr(f, 'terra', 0))
    return o.convert('RGB')
def frame(t):
    i = max(k for k, s in enumerate(SC) if s[0] <= t); im = esc(i, t); q = (t - SC[i][0]) / .22
    return Image.blend(esc(i - 1, SC[i][0] - .01), im, q) if i and q < 1 else im
frame(.3).save(f'../{NOM}_portada.png')
if MODE == 'render':
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', f'{T}/voz.wav', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-af', 'apad', '-t', str(dur), '-movflags', '+faststart', f'{T}/{NOM}.mp4'], stdin=subprocess.PIPE)
    for k in range(int(dur * FPS)): p.stdin.write(frame(k / FPS).tobytes())
    p.stdin.close(); p.wait()
else:
    ts = [.3] + [s[0] - .15 for s in SC[1:]] + [dur - .1]; h = Image.new('RGB', (360 * 5, 640 * 3))
    for k, t in enumerate(ts): h.paste(frame(t).resize((360, 640)), ((k % 5) * 360, k // 5 * 640))
    h.save(f'{T}/hoja.png')
print(R, dur)
