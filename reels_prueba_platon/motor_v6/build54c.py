# build54c.py: P·54 v3, la web real en pantalla (vista de ordenador) con la cámara acercándose. La dirección se lee «un Platón en tu vida, punto com».
# Uso: python3 build54c.py -> hoja de revisión; python3 build54c.py render -> MP4. Antes: node pag6/cap6.js
import json, math, subprocess, sys
from functools import lru_cache
MODE = (sys.argv[1:] or ['hoja'])[0]; sys.argv = ['x']
exec(open('/tmp/cser/arco.py').read().split("if __name__")[0])
D = '/tmp/cser/p54c'; G = '/tmp/cser/pag6'; SP = 1.1; URL = 'unplatonentuvida.com'
BOX = json.load(open(f'{G}/box.json')); VY, VH = 330, 1020; R = W / VH
raw = [(w, float(a), float(b)) for w, a, b in (x.split() for x in open(f'{D}/raw.txt').read().strip().split('|'))]
T = [w for w, _, _ in raw]
def st(ph):
    p = ph.split()
    for i in range(len(T)):
        if T[i:i + len(p)] == p: return raw[i][1] / SP
    raise SystemExit('no encuentro: ' + ph)
WORDS = [[w, a / SP, b / SP] for w, a, b in raw]; CHUNKS = chunks(WORDS); dur = round(WORDS[-1][2] + 1.4, 2)
subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', f'{D}/voz.mp3', '-filter_complex', f'[0:a]atempo={SP},loudnorm=I=-14:TP=-1.5[o]', '-map', '[o]', '-ar', '44100', f'{D}/voz_final.wav'], check=True)
@lru_cache(maxsize=6)
def foto(n): return Image.open(f'{G}/{n}.jpg').convert('RGB')
def ventana(n, cam):  # cam = x, y, ancho en píxeles de la página (900x1000)
    x, y, w = cam; return foto(n).resize((W, VH), Image.LANCZOS, box=(x * 3, y * 3, (x + w) * 3, (y + w / R) * 3))
TODO = (0, 0, 900); CAMPO = (22, 105, 448)
def teclea(pref, n, a, b): return lambda t: 'home' if t < a else f'{pref}{min(n - 1, int((t - a) / (b - a) * n)):02d}'
# inicio, foto, cámara inicial, cámara final, segundos de movimiento, subrayados [(rect, instante)]
CONTESTA = (366, 119, 722, 146); a2 = st('También le')
SC = [(0, teclea('h', 33, 0.75, 1.75), CAMPO, CAMPO, 1, []),
      (st('Se lo'), 'h32', CAMPO, TODO, 1.0, []),
      (st('Me ha'), 'muerte', (0, 100, 900), (364, 152, 520), 0.9, [(r, st('«Temerla')) for r in BOX['m_f']]),
      (st('No es'), 'muerte', (0, 335, 342), (22, 350, 312), 2.4, []),
      (st('una inteligencia'), 'home', CAMPO, (30, 112, 432), 2.4, [((42, 282, 449, 318), st('responde en'))]),
      (st('basándose en'), 'muerte', (364, 152, 520), (364, 152, 520), 1.6, [((444, 548, 710, 580), st('sus diálogos.')), ((444, 593, 710, 625), st('sus diálogos.') + .15)]),
      (st('Y en mis'), 'muerte', (364, 0, 520), (364, 0, 520), 1.0, [(CONTESTA, st('mis libros.'))]),
      (a2, teclea('s', 47, st('cómo resolver') - .1, st('empresa.') + .3), CAMPO, CAMPO, 1, []),
      (st('Y me'), 'suc', (0, 0, 900), (364, 150, 520), 0.9, [(r, st('«Empieza') + .9 * k) for k, r in enumerate(BOX['s_f'])]),
      (st('Debajo te'), 'suc_ab2', (364, BOX['ab2_cap']['y'] - 215, 520), (396, BOX['ab2_cap']['y'] - 150, 484), 1.2, [((444, BOX['ab2_cap']['y'] + 12, 725, BOX['ab2_cap']['y'] + 46), st('pasaje de'))]),
      (st('Pregúntale lo'), 'home', TODO, CAMPO, 1.0, []),
      (st('Entra en'), 'home', CAMPO, TODO, 1.2, [])]
SC = [(max(0, s - .1),) + tuple(r) for s, *r in SC]
base = night_bg(7); kicker(base, 'Pregúntale a Platón', GOLD); d0 = ImageDraw.Draw(base)
d0.text((96, 296), URL, font=font(54, w='SemiBold'), fill=GOLD, anchor='ls')
for y in (VY - 5, VY + VH): d0.rectangle((0, y, W, y + 5), fill=GOLD)
cov = night_bg(7); kicker(cov, 'Pregúntale a Platón', GOLD); dr = ImageDraw.Draw(cov)
dr.text((W - 90, 330), 'P·54', font=font(88, w='SemiBold'), fill=GOLD, anchor='rm')
for i, l in enumerate(['¿Hay que tener', 'miedo a la *muerte*?']): rich_line(dr, W / 2, 520 + i * 135, l, 116, CREAM, center=True)
c = foto('h32').resize((W, 810), Image.LANCZOS, box=(22 * 3, 105 * 3, 470 * 3, (105 + 336) * 3)); cov.paste(c, (0, 760))
for y in (755, 1570): dr.rectangle((0, y, W, y + 5), fill=GOLD)
cov = cov.convert('RGB'); cov.save(f'{D}/portada.png')
suave = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u)))
def web(t):
    i = max(k for k, s in enumerate(SC) if s[0] <= t); s, f, c0, c1, mv, hl = SC[i]
    u = suave((t - s) / mv); cam = tuple(a + (b - a) * u for a, b in zip(c0, c1)); im = ventana(f(t) if callable(f) else f, cam)
    k = W / cam[2]; ov = None
    for (x0, y0, x1, y1), h in hl:
        q = min(1, max(0, (t - h) / 0.5))
        if q > 0:
            ov = ov or Image.new('RGBA', im.size, (0, 0, 0, 0))
            ImageDraw.Draw(ov).rectangle([(v - o) * k for v, o in zip((x0 - 3, y0, x0 + (x1 - x0 + 6) * q, y1), (cam[0], cam[1]) * 2)], fill=(220, 177, 92, 90))
    if ov: im = Image.alpha_composite(im.convert('RGBA'), ov).convert('RGB')
    return i, im
FIN = SC[-1][0]; tu = st('unplatonentuvida.com.'); tg = st('Es gratis.'); tq = st('¿Qué le')
def frame(t):
    if t < 0.75: return cov
    i, im = web(t)
    if i and t - SC[i][0] < 0.2: im = Image.blend(web(SC[i][0] - 0.01)[1], im, (t - SC[i][0]) / 0.2)
    o = base.copy(); o.paste(im, (0, VY)); d = ImageDraw.Draw(o)
    if t < FIN: draw_sub(o, t, set(range(len(WORDS))), 1440)
    else:
        for tx, y, sz, h in ((URL, 1450, 98, tu - .1), ('*Online y gratis*', 1535, 66, tg - .1), ('¿Qué le vas a preguntar tú?', 1625, 58, tq - .1)):
            a = min(1, max(0, (t - h) / .3))
            if a: rich_line(d, 540, y, tx, sz, CREAM, center=True, alpha=int(255 * a))
    return o.convert('RGB')
if MODE == 'render':
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', f'{D}/voz_final.wav', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-af', 'apad', '-t', str(dur), '-movflags', '+faststart', f'{D}/P54.mp4'], stdin=subprocess.PIPE)
    for k in range(int(dur * FPS)): p.stdin.write(frame(k / FPS).tobytes())
    p.stdin.close(); p.wait()
else:
    ts = [.3, 1.4] + [n - .15 for n in [s[0] for s in SC[2:]] + [dur]]; h = Image.new('RGB', (360 * 7, 640 * 2))
    for k, t in enumerate(ts): h.paste(frame(t).resize((360, 640)), ((k % 7) * 360, k // 7 * 640))
    h.save(f'{D}/hoja.png')
print(dur)
