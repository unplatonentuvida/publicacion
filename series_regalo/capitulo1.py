# Series «un capítulo por reel» (1-ene-2027). Uso: python3 capitulo1.py C37|G12 salida.mp4 [segundo_para_png ...]
# Fuentes EB Garamond en /tmp/font/x.ttf e it.ttf. C37 = final nuevo; G12 = reel del perro con la voz de Carlos + escena nueva + final.
import subprocess, sys, os, math
QUE, SAL, PNGS = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3:]]
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.argv = ['x']
exec(open(f'{AQUI}/../../serie_c/motor/arco.py').read().split("if __name__")[0])
SP = 1.1; V2 = f'{AQUI}/voz_cap1_cierres.mp3'; V1 = f'{AQUI}/voz_gato1_perro.mp3'
def suave(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def capa(f):
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); f(ImageDraw.Draw(o)); return o
def pon(o, l, a):
    if a <= 0: return o
    if a < 1: l = l.copy(); l.putalpha(l.split()[3].point(lambda v: int(v * a)))
    return Image.alpha_composite(o, l)
def kick(im, text, col, y=206):
    d = ImageDraw.Draw(im); f = font(28, w='SemiBold'); d.line((96, y + 2, 156, y + 2), fill=col, width=2); x = 178
    for ch in text.upper(): d.text((x, y), ch, font=f, fill=col, anchor='lm'); x += f.getlength(ch) + 5
def cierre(libro, img, n, dia, kk):
    base = terra_bg(); kick(base, kk, INK); L = Image.open(f'{AQUI}/{img}').convert('RGB')
    def cab(d):
        for k, l in enumerate(['Puedes leer más y saber', 'mi opinión en', f'«{libro}»,', 'capítulo ' + n]):
            d.text((540, 330 + k * 62), l, font=font(54, True), fill=INK, anchor='ms')
    def reg(d):
        d.text((540, 690), 'Con tu comentario', font=font(92, w='SemiBold'), fill=INK, anchor='ms')
        d.text((540, 775), 'te regalamos ese capítulo entero', font=font(60, True), fill=INK, anchor='ms')
    w = 430; h = int(w * L.height / L.width); x, y = 540 - w // 2, 830
    sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rectangle((x, y + 14, x + w, y + h + 14), fill=150)
    R = Image.new('RGBA', (W, H), (40, 20, 10, 0)); R.putalpha(sh.filter(ImageFilter.GaussianBlur(22))); R = Image.alpha_composite(R, capa(reg)); R.paste(L.resize((w, h), Image.LANCZOS), (x, y))
    return base, capa(cab), R, capa(lambda d: d.text((540, y + h + 92), f'Y cada {dia}, otro', font=font(66, w='SemiBold'), fill=INK, anchor='ms'))
def fcierre(C, t, tc, ty, ult):
    b, a1, a2, a3 = C; o = pon(pon(pon(b.copy(), a1, suave((t - .05) / .35)), a2, suave((t - tc + .1) / .35)), a3, suave((t - ty + .05) / .35))
    return Image.blend(ult, o, suave(t / .25)) if t < .25 else o
def lee(v, t0, dur):
    p = subprocess.run(['ffmpeg', '-loglevel', 'error', '-ss', str(t0), '-i', v, '-t', str(dur), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(p, np.uint8).reshape(-1, H, W, 3)
def escribe(frame, dur, afiltro, entradas):
    if PNGS:
        for t in PNGS: frame(t).convert('RGB').save(f'{SAL}_{t}.png')
        return
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', *sum([['-i', e] for e in entradas], []),
        '-filter_complex', '[0:v]scale=out_color_matrix=bt601,format=yuv420p,setsar=1[' + ('v1' if QUE == 'C37' else 'v') + '];' + afiltro, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', SAL], stdin=subprocess.PIPE)
    for k in range(int(dur * 30)): p.stdin.write(frame(k / 30).convert('RGB').tobytes())
    p.stdin.close(); assert p.wait() == 0; print(QUE, round(dur, 2), 's')
VOZ = 'aresample=44100,aformat=channel_layouts=mono'
if QUE == 'C37':
    VID = f'{AQUI}/../../serie_c/C37_orfeo_miro_atras_v1.mp4'; CUT = 43.4; i, c, y, f = 21.2, 26.96, 30.2, 31.87
    ult = Image.fromarray(lee(VID, CUT - .1, .1)[0]).convert('RGBA'); C = cierre('El cristianismo antes de Cristo', 'cristianismo.jpg', '1', 'jueves', 'El cristianismo antes de Cristo · 1 de 12')
    CAP = capa(lambda d: d.text((100, 296), 'Capítulo 1 de 12', font=font(52, True), fill=GOLD, anchor='lm')); CAP.save('/tmp/s/cap12.png')   # en la portada, junto al código
    if PNGS: Image.alpha_composite(Image.open(f'{AQUI}/../../serie_c/C37_portada.png').convert('RGBA').resize((W, H)), CAP).convert('RGB').save(SAL + '_portada.png')
    dv = (f - i) / SP; dur = CUT + dv + 1.2
    def frame(t):
        return fcierre(C, t, (c - i) / SP, (y - i) / SP, ult)
    escribe(frame, dur - CUT, f'[1:v]trim=0:{CUT},setpts=PTS-STARTPTS,fps=30[vb];[vb][3:v]overlay=enable=lt(t\\,0.79),format=yuv420p,setsar=1[v0];[v0][v1]concat=n=2:v=1:a=0[v];[1:a]atrim=0:{CUT},asetpts=PTS-STARTPTS,{VOZ}[a0];[2:a]atrim={i}:{f},asetpts=PTS-STARTPTS,atempo={SP},{VOZ},loudnorm=I=-16:TP=-1.5,aresample=44100,apad,atrim=0:{dur - CUT}[a1];[a0][a1]concat=n=2:v=0:a=1[a]', [VID, V2, '/tmp/s/cap12.png'])
else:
    VID = f'{AQUI}/S03_perro.mp4'   # repo publicacion, main: cola/S03_perro.mp4
    # (segundo en el vídeo viejo, segundo de la misma palabra en la voz nueva, sin acelerar)
    A = [(0, 0), (.3, .32), (.55, .72), (.85, 1.08), (1.1, 1.36), (1.75, 2.24), (1.9, 2.4), (2.4, 2.96), (2.65, 3.2), (2.8, 3.48), (3.2, 4.0), (3.3, 4.16), (3.5, 4.32), (3.8, 4.84), (4.0, 5.0), (4.5, 5.72), (4.7, 5.92), (5.3, 6.68), (5.6, 6.96), (6.0, 7.48), (6.2, 7.76), (6.85, 8.56),
         (7.1, 8.88), (7.35, 9.12), (7.55, 9.28), (7.8, 9.68), (8.0, 9.92), (8.15, 10.08), (8.95, 11.12), (9.35, 11.44), (9.6, 11.76), (9.75, 11.92), (10.0, 12.24), (10.2, 12.56), (10.35, 12.72), (10.9, 13.44), (11.35, 14.04), (11.75, 14.56), (12.55, 15.52), (12.85, 15.8), (13.15, 16.08), (13.35, 16.32), (13.6, 16.64), (13.95, 17.2), (14.2, 17.52), (14.85, 18.2)]
    o_, n_ = np.array([a for a, b in A]), np.array([b / SP for a, b in A]); T1 = 18.35 / SP
    F = lee(VID, 0, 15.0); KK = 'Platón y el gato · Capítulo 1 de 14'
    def perro(t):
        v = float(np.interp(t, n_, o_)); a = F[min(len(F) - 1, int(v * 30 + .5))].copy(); terra = a[900, 6].astype(int).sum() > 300
        u = np.linspace(0, 1, 36)[:, None, None]; z0 = a[186:189, 88:800].mean(0).astype(float); z1 = a[226:229, 88:800].mean(0).astype(float)
        ker = np.ones(41) / 41; s = lambda z: np.stack([np.convolve(np.pad(z[:, k], 20, 'edge'), ker, 'valid') for k in range(3)], 1)
        a[190:226, 88:800] = (s(z0)[None] * (1 - u) + s(z1)[None] * u).clip(0, 255).astype('uint8')
        im = Image.fromarray(a).convert('RGBA'); kick(im, KK, INK if terra else GOLD)
        al = suave((5.4 - t) / .4)
        return pon(im, COD, al) if al > 0 else im
    COD = capa(lambda d: d.text((984, 452), 'G·12', font=font(88, w='SemiBold'), fill=GOLD, anchor='rs'))
    # --- escena nueva: tres gatos / millones de fotos / la pregunta
    def gato(d, x, b, h, col, ancho=0):   # gato sentado, de perfil
        S = h / 100; q = lambda *p: [(x + a * S, b - c * S) for a, c in p]
        d.polygon(q((-22, 0), (-27, 14), (-24, 34), (-12, 52), (-4, 60), (-3, 74), (2, 84), (4, 99), (12, 89), (20, 89), (28, 99), (30, 83), (34, 74), (31, 65), (22, 59), (21, 44), (24, 20), (29, 4), (29, 0)), fill=col)
        d.ellipse([(x + 0 * S), b - 90 * S, x + 33 * S, b - 58 * S], fill=col); d.ellipse([x - 30 * S, b - 40 * S, x + 14 * S, b], fill=col)
        d.line(q((-22, 5), (-38, 7), (-47, 17), (-47, 31), (-41, 41)), fill=col, width=max(2, int(7 * S)), joint='curve'); r = 3.5 * S
        cx, cy = q((-41, 41))[0]; d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    def gcap(*gs, blur=False):
        o = Image.new('RGBA', (W * 2, H * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
        for x, b, h, col in gs: gato(d, x * 2, b * 2, h * 2, col)
        return o.resize((W, H), Image.LANCZOS)
    NB = night_bg(); kick(NB, KK, GOLD); ARC = arch_layer(None)
    TONO = [(26, 20, 16), (92, 50, 30), (58, 36, 22)]
    TRES = [gcap((x, 1290, h, c)) for x, h, c in ((270, 200, TONO[0]), (440, 255, TONO[1]), (620, 180, TONO[2]))]; CUATRO = gcap((800, 1290, 290, (246, 226, 180)))
    def pal(ws, y, sz, col, t, gold=()):   # rótulo palabra a palabra
        o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o); x = 96
        for i, (w_, s) in enumerate(ws):
            f = font(sz, i in gold); a = suave((t - s) / .15); d.text((x, y), w_, font=f, fill=(GOLD if i in gold else col) + (int(255 * a),), anchor='ls'); x += f.getlength(w_ + ' ')
        return o
    import random as rn
    COLS, FIL, TW = 9, 9, 104
    def teja(k):
        r = rn.Random(k); c0 = r.choice([(207, 139, 91), (176, 104, 64), (236, 222, 202), (150, 82, 48), (214, 178, 106)]); o = Image.new('RGBA', (TW * 2 - 16, TW * 2 - 16), c0 + (255,)); d = ImageDraw.Draw(o)
        gato(d, o.width * r.uniform(.45, .56), o.height * .96, o.height * r.uniform(.62, .92), r.choice(TONO)); o = o.resize((TW - 8, TW - 8), Image.LANCZOS); return o.transpose(Image.FLIP_LEFT_RIGHT) if r.random() < .5 else o
    TEJ = [teja(k) for k in range(COLS * FIL)]; ORD = list(range(COLS * FIL)); rn.Random(4).shuffle(ORD)
    def preg(t, s):
        o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o)
        for txt, y, t0 in (('¿Qué sabe el *niño*', 860, 8.0), ('que no sabe', 960, 9.12), ('la *máquina*?', 1060, 9.8)):
            a = suave((t - t0 / SP) / .3)
            if a > 0: rich_line(d, 540, y, txt, 88, CREAM, center=True, alpha=255) if a == 1 else o.alpha_composite(pon(Image.new('RGBA', (W, H), (0, 0, 0, 0)), capa(lambda q: rich_line(q, 540, y, txt, 88, CREAM, center=True)), a))
        return o
    L1 = [[(w, s / SP) for w, s in l] for l in ([('Un', 0), ('niño', .24), ('ve', .56), ('tres', .72), ('gatos', 1.04)], [('y', 1.76), ('ya', 1.92), ('reconoce', 2.08), ('a', 2.64), ('todos', 2.88), ('los', 3.12), ('demás.', 3.28)])]
    L2 = [[(w, s / SP) for w, s in l] for l in ([('Una', 4.32), ('inteligencia', 4.48), ('artificial', 5.04)], [('necesita', 5.64), ('millones', 6.24), ('de', 6.84), ('fotos.', 6.96)])]
    TB, TQ = 4.2 / SP, 7.8 / SP; T2 = 10.98 / SP
    def puente(t):
        o = NB.copy()
        if t < TB + .3:
            a = 1 - suave((t - TB) / .3); z = pon(o.copy(), ARC, 1)
            for g, s in zip(TRES, (.56, .8, 1.04)): z = pon(z, g, suave((t - s / SP) / .2))
            z = pon(z, CUATRO, suave((t - 2.08 / SP) / .35)); z = Image.alpha_composite(Image.alpha_composite(z, pal(L1[0], 1440, 58, CREAM, t, (3, 4))), pal(L1[1], 1516, 58, CREAM, t, (4,)))
            o = pon(o, z, a) if a < 1 else z
        if TB <= t < TQ + .3:
            z = Image.new('RGBA', (W, H), (0, 0, 0, 0)); n = int(len(ORD) * suave((t - TB) / (6.9 / SP - TB)) ** 1.6) + 1
            for k in ORD[:n]: z.alpha_composite(TEJ[k], (540 - COLS * TW // 2 + (k % COLS) * TW + 4, 330 + (k // COLS) * TW + 4))
            z = Image.alpha_composite(Image.alpha_composite(z, pal(L2[0], 1440, 58, CREAM, t, (1, 2))), pal(L2[1], 1516, 58, CREAM, t, (1,))); o = pon(o, z, suave((t - TB) / .2) * (1 - suave((t - TQ) / .3)))
        if t >= TQ: o = Image.alpha_composite(o, preg(t, 0))
        return o
    C = cierre('Platón y el gato', 'gato.jpg', '1', 'martes', KK); i, c, y, f = 11.12, 16.0, 19.2, 20.98; T3 = (f - i) / SP; dur = T1 + T2 + T3 + 1.0; U = {}
    def frame(t):
        if t < T1: return perro(t)
        if t < T1 + T2:
            if 'p' not in U: U['p'] = perro(T1 - .01)
            u = suave((t - T1) / .25); q = puente(t - T1); return Image.blend(U['p'], q, u) if u < 1 else q
        if 'q' not in U: U['q'] = puente(T2 - .01)
        return fcierre(C, t - T1 - T2, (c - i) / SP, (y - i) / SP, U['q'])
    escribe(frame, dur, f'[1:a]{VOZ},apad,atrim=0:{T1 * SP},atempo={SP},loudnorm=I=-16:TP=-1.5,aresample=44100,atrim=0:{T1}[a0];[2:a]atrim=0:{f},atempo={SP},{VOZ},loudnorm=I=-16:TP=-1.5,aresample=44100,apad,atrim=0:{dur - T1}[a1];[a0][a1]concat=n=2:v=0:a=1[a]', [V1, V2])
