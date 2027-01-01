# C·37 v3: el relato de Eurídice, de 14 a 7 s (Jaime, 1-ene-2027). Uso: python3 c37_principio_corto.py salida.mp4
import subprocess, sys, os
SAL = sys.argv[1]; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.argv = ['x']
exec(open(f'{AQUI}/../../serie_c/motor/arco.py').read().split("if __name__")[0])
V = f'{AQUI}/../C37_orfeo_cap1_v2.mp4'; VOZ = f'{AQUI}/voz_c37_euridice_corto.mp3'; A, B, SP = 193 / 30, 17.5, 1.1; N = 128; D = N / 30
def cuadro(t):
    p = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', str(t), '-i', V, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    a = np.frombuffer(p, np.uint8).reshape(H, W, 3).copy(); y0, y1 = 1258, 1338; x0, x1 = 80, 980   # quita el subtítulo viejo
    k = np.ones(61) / 61; s = lambda z: np.stack([np.convolve(np.pad(z[:, c], 30, 'edge'), k, 'valid') for c in range(3)], 1)
    u = np.linspace(0, 1, y1 - y0)[:, None, None]; r = s(a[y0 - 5:y0, x0:x1].mean(0)) * (1 - u) + s(a[y1:y1 + 20, x0:x1].mean(0)) * u
    a[y0:y1, x0:x1] = (r + np.random.default_rng(3).normal(0, 2.5, (y1 - y0, x1 - x0, 1))).clip(0, 255).astype('uint8'); return Image.fromarray(a).convert('RGBA')
BAJA, SUBE = cuadro(11.0), cuadro(17.2); U = suave = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1, max(0, u)))
L1 = [('Orfeo', 0), ('bajó', .64), ('al', .96), ('reino', 1.12), ('de', 1.44), ('los', 1.52), ('muertos', 1.76)]; L2 = [('a', 2.28), ('buscar', 2.52), ('a', 2.76), ('Eurídice,', 2.84), ('su', 3.84), ('mujer.', 4.0)]
def frame(t):
    o = Image.blend(BAJA, SUBE, suave((t - 2.9 / SP) / .4)); l = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(l); x = 97; f = font(52)
    for w, s in (L1 if t < 2.28 / SP else L2): d.text((x, 1310), w, font=f, fill=INK + (int(255 * (.16 + .84 * suave((t - s / SP) / .15))),), anchor='ls'); x += f.getlength(w + ' ')
    return Image.alpha_composite(o, l)
p = subprocess.Popen(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', V, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-i', VOZ, '-filter_complex',
  f'[0:v]split[p][q];[p]trim=0:{A},setpts=PTS-STARTPTS[v0];[q]trim={B},setpts=PTS-STARTPTS[v2];[1:v]scale=out_color_matrix=bt601,format=yuv420p,setsar=1[v1];[0:a]asplit[r][s];[r]atrim=0:{A},asetpts=PTS-STARTPTS[a0];[s]atrim={B},asetpts=PTS-STARTPTS,afade=t=in:d=0.02[a2];'
  f'[2:a]atrim=0:4.75,atempo={SP},aresample=44100,aformat=channel_layouts=mono,loudnorm=I=-16:TP=-1.5,aresample=44100,apad,atrim=0:{D}[a1];[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a]',
  '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '16', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', SAL], stdin=subprocess.PIPE)
for k in range(N): p.stdin.write(frame(k / 30).convert('RGB').tobytes())
p.stdin.close(); assert p.wait() == 0
