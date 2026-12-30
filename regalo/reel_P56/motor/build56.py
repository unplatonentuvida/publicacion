# P·56, reel de regalo para fijar en el perfil. python3 build56.py [render] desde su carpeta; EB Garamond en /tmp/font/x.ttf e it.ttf
import subprocess, sys
MODE = (sys.argv[1:] or ['hoja'])[0]; sys.argv = ['x']
exec(open('arco.py').read().split("if __name__")[0])
T = '/tmp/cser/p56'; SP = 1.1
WORDS = [[w, float(a) / SP, float(b) / SP] for w, a, b in (x.rsplit(' ', 2) for x in open('raw.txt').read().strip().split('|'))]
CHUNKS = chunks(WORDS); dur = round(WORDS[-1][2] + 2.6, 2); ALL = set(range(len(WORDS)))
def st(ph, a=0):
    p = ph.split()
    return next(WORDS[i][1] for i in range(a, len(WORDS)) if [w[0] for w in WORDS[i:i + len(p)]] == p)
subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', 'voz.mp3', '-filter_complex', f'[0:a]atempo={SP},loudnorm=I=-14:TP=-1.5[o]', '-map', '[o]', '-ar', '44100', f'{T}/voz.wav'], check=True)
G = Image.open('gato.jpg').convert('RGB'); C = Image.open('cristianismo.jpg').convert('RGB')
def suave(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
BASE = night_bg(7); kicker(BASE, 'Un Platón en tu vida')
def cover(o, im, cx, cy, w):
    w = int(w); h = int(w * im.height / im.width); x, y = int(cx - w / 2), int(cy - h / 2)
    sh = Image.new('L', (w + 120, h + 120), 0); ImageDraw.Draw(sh).rectangle((60, 74, w + 60, h + 74), fill=170)
    o.paste((0, 0, 0), (x - 60, y - 60), sh.resize(sh.size).filter(ImageFilter.GaussianBlur(24)))
    o.paste(im.resize((w, h), Image.LANCZOS), (x, y)); ImageDraw.Draw(o).rectangle((x, y, x + w - 1, y + h - 1), outline=GOLD, width=2)
def ctext(o, tx, y, sz, a=1): rich_line(ImageDraw.Draw(o), 540, y, tx, sz, CREAM, center=True, alpha=int(255 * suave(a)))
def dos(o, t, y=960, w=430): cover(o, G, 300, y, w); cover(o, C, 780, y, w)
def s_abre(o, t):
    ctext(o, 'Te regalo el comienzo', 400, 92); ctext(o, 'de *dos libros*', 520, 120); dos(o, t)
    if t < 1.0: ImageDraw.Draw(o).text((984, 270), 'P·56', font=font(60, w='SemiBold'), fill=GOLD, anchor='rm')
def s_gato(o, t): ctext(o, 'El *prólogo*', 370, 96); cover(o, G, 540, 890, 600 + 12 * t)
ZG = G.crop((290, 690, 1460, 2111))   # el gato de la portada
def s_zoom(o, t):
    k = 1 + .012 * t; w, h = ZG.size; cw, ch = w / k, h / k
    im = ZG.resize((880, 1069), Image.LANCZOS, box=((w - cw) / 2, (h - ch) / 2, (w + cw) / 2, (h + ch) / 2))
    o.paste(im, (100, 300)); ImageDraw.Draw(o).rectangle((100, 300, 979, 1368), outline=GOLD, width=2)
tS, tO = st('¿Sabe'), st('o solo')
def s_preg(o, t):
    T0 = t + tS - .1; ctext(o, '¿*Sabe* lo que', 760, 120, (T0 - tS + .1) / .3); ctext(o, 'es un gato,', 900, 120, (T0 - tS + .1) / .3); ctext(o, 'o solo *acierta*?', 1080, 120, (T0 - tO + .1) / .3)
def s_cri(o, t): ctext(o, 'La *introducción*', 370, 96); cover(o, C, 540, 890, 600 + 12 * t)
CR = ['Dios de Dios, Luz de Luz', 'engendrado, no creado', 'de la misma naturaleza que el Padre', 'nacido del Padre', 'antes de todos los siglos']
tC, tF, tN = st('Coge'), st('frase por'), st('prácticamente')
def s_credo(o, t):
    a = t + tC - .1; d = ImageDraw.Draw(o); ctext(o, '¿Cuáles dijo *Jesús*?', 430, 100, (a - st('cuáles') + .1) / .3)
    for i, l in enumerate(CR):
        y = 620 + i * 130; f = font(62, True); n = f.getlength(l); al = suave((a - tC - i * .28) / .3); q = suave((a - tN - i * .16) / .3)
        col = tuple(int(c1 + (c2 - c1) * q * .75) for c1, c2 in zip(CREAM, DIM))
        d.text((540, y), l, font=f, fill=col + (int(255 * al),), anchor='ms')
        if q > 0: d.line((540 - n / 2 - 12, y - 18, 540 - n / 2 - 12 + (n + 24) * q, y - 18), fill=GOLD, width=5)
tP = st('Comenta')
def s_fin(o, t):
    a = t + tP - .1; dos(o, t, 640, 400); d = ImageDraw.Draw(o)
    d.rounded_rectangle((110, 1010, 970, 1240), radius=18, outline=GOLD, width=4)
    ctext(o, 'Comenta *REGALO*', 1112, 98); ctext(o, 'y te mando los dos por privado', 1194, 56, (a - st('y te mando') + .1) / .3)
    q = (a - WORDS[-1][2] + .2) / .3
    ctext(o, 'O léelos ya, gratis, en', 1345, 48, q); ctext(o, '*unplatonentuvida.com/prologo*', 1420, 56, q); ctext(o, '*unplatonentuvida.com/introduccion*', 1495, 56, q)
SC = [(0, s_abre, 1), (st('El primero'), s_gato, 1), (st('Una máquina'), s_zoom, 1), (tS, s_preg, 0), (st('El segundo'), s_cri, 1), (tC, s_credo, 1), (tP, s_fin, 0)]
SC = [(max(0, s - .1), f, u) for s, f, u in SC]
def esc(i, t):
    # capas con transparencia: los textos semitransparentes se dibujan sobre una capa y se componen
    o = BASE.copy().convert('RGBA'); lay = Image.new('RGBA', o.size, (0, 0, 0, 0)); SC[i][1](lay, t - SC[i][0]) if SC[i][1] in (s_preg, s_credo) else SC[i][1](o, t - SC[i][0])
    o = Image.alpha_composite(o, lay)
    if SC[i][2]: draw_sub(o, t, ALL, 1465)
    return o.convert('RGB')
def frame(t):
    i = max(k for k, s in enumerate(SC) if s[0] <= t); im = esc(i, t); q = (t - SC[i][0]) / .22
    return Image.blend(esc(i - 1, SC[i][0] - .01), im, q) if i and q < 1 else im
frame(.3).save('../P56_portada.png')
if MODE == 'render':
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', f'{T}/voz.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-af', 'apad', '-t', str(dur), '-movflags', '+faststart', f'{T}/P56.mp4'], stdin=subprocess.PIPE)
    for k in range(int(dur * FPS)): p.stdin.write(frame(k / FPS).tobytes())
    p.stdin.close(); p.wait()
else:
    ts = [.3, 3.5] + [x for k, s in enumerate(SC[1:]) for x in ([s[0] + 1.6, SC[k + 2][0] - .15] if k + 2 < len(SC) else [s[0] + 1.6, dur - .2])]
    h = Image.new('RGB', (360 * 7, 1280))
    for k, t in enumerate(ts): h.paste(frame(t).resize((360, 640)), ((k % 7) * 360, k // 7 * 640))
    h.save(f'{T}/hoja.png')
print(dur)
