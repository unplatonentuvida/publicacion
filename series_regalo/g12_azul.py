# G·12 v2: arranque en azul (criterio de Jaime, 1-ene-2027: G· y P· en azul). Uso: python3 g12_azul.py salida.mp4
import subprocess, sys, os
import numpy as np
AQUI = os.path.dirname(os.path.abspath(__file__)); V = f'{AQUI}/../G12_perro_cap1_v1.mp4'; W, H = 1080, 1920; NB = W * H * 3
CREMA = np.array((240, 230, 210.)); DUR = 9.0
Y0, Y1 = 472, 1345; rn = np.random.default_rng(7); EST = np.zeros((Y1 - Y0, W, 1), np.float32)
for _ in range(34):
    y, x, r, q = rn.integers(8, Y1 - Y0 - 8), rn.integers(20, W - 20), rn.uniform(1.2, 2.6), rn.uniform(.35, .8); yy, xx = np.ogrid[:Y1 - Y0, :W]
    if 380 < y and 120 < x < 860: continue   # sin estrellas detrás de los perros
    EST[..., 0] = np.maximum(EST[..., 0], q * np.clip(r + .6 - np.hypot(yy - y, xx - x), 0, 1))
def suave(z, n): k = np.ones(n) / n; return np.stack([np.convolve(np.pad(z[:, c], n // 2, 'edge'), k, 'valid') for c in range(3)], 1)
from PIL import Image, ImageDraw, ImageFont
_f = ImageFont.truetype('/tmp/font/x.ttf', 96); _f.set_variation_by_axes([600])
_m = Image.new('L', (W, H), 0); ImageDraw.Draw(_m).text((96, 575), 'G·12', font=_f, fill=255, anchor='ls'); COD = np.asarray(_m, np.float32)[..., None] / 255
def codigo(a, t):   # código a la izquierda, bajo el título (Jaime, 1-ene): a la derecha lo tapa Instagram
    x0, x1, y0, y1 = 780, 1020, 380, 464; b = a.astype(np.float32); u = np.linspace(0, 1, x1 - x0)[None, :, None]
    b[y0:y1, x0:x1] = np.median(b[y0:y1, x0 - 20:x0], 1, keepdims=True) * (1 - u) + np.median(b[y0:y1, x1:x1 + 20], 1, keepdims=True) * u + rn.normal(0, 1.2, (y1 - y0, x1 - x0, 1))
    v = min(1, max(0, (5.4 - t) / .4)); m = COD[490:600] * v * v * (3 - 2 * v); b[490:600] = b[490:600] * (1 - m) + np.array((214, 178, 106.)) * m
    return b.clip(0, 255).astype('uint8')
RUIDO = rn.normal(0, 1.2, (Y1 - Y0, W, 1))
def azul(a):   # quita el arco, deja la noche entera y pasa los perros a crema
    b = a[Y0:Y1].astype(np.float32); u = np.linspace(0, 1, Y1 - Y0)[:, None, None]
    med = lambda y: suave(np.median(a[y - 12:y].astype(np.float32), 0), 241)
    f = med(Y0) * (1 - u) + med(Y1 + 8) * u + RUIDO; f = f * (1 - EST) + np.array((214, 178, 106.)) * EST
    al = np.zeros((Y1 - Y0, W, 1)); c = b[860 - Y0:1310 - Y0, 130:950, 0]; al[860 - Y0:1310 - Y0, 130:950, 0] = np.clip((78 - c) / 36, 0, 1)
    a[Y0:Y1] = (f * (1 - al) + CREMA * al).clip(0, 255).astype('uint8'); return a
r = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-i', V, '-t', str(DUR), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
p = subprocess.Popen(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', V, '-filter_complex',
  f'[0:v]scale=out_color_matrix=bt601,format=yuv420p,setsar=1[a];[1:v]trim={DUR},setpts=PTS-STARTPTS,fps=30,format=yuv420p,setsar=1[b];[a][b]concat=n=2:v=1:a=0[v]', '-map', '[v]', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-c:a', 'copy', '-movflags', '+faststart', sys.argv[1]], stdin=subprocess.PIPE)
ult, fin, k = None, None, 0; ref = None
while True:
    d = r.stdout.read(NB)
    if len(d) < NB: break
    a = np.frombuffer(d, np.uint8).reshape(H, W, 3).copy(); m = a[1700, :40].mean()
    m = a[1700, :40, 0].mean(); ref = m if ref is None else ref
    if fin is None and m < ref + 6: ult = azul(a); ult = codigo(ult, k / 30) if k < 165 else ult; a = ult
    else:
        if fin is None: fin = k; print('cambio de escena', k / 30)
        u = min(1, (k - fin + 1) / 8)
        if u < 1: a = (ult * (1 - u) + a * u).astype('uint8')
    p.stdin.write(a.tobytes()); k += 1
p.stdin.close(); assert p.wait() == 0
