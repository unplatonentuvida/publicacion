# Cambia el final hablado de un reel ya hecho por «Con tu comentario te regalamos parte del libro…».
# Uso: python3 cierre.py C27 [C28 …]  · fuentes EB Garamond en /tmp/font/x.ttf e it.ttf
import subprocess, sys, os
RE = sys.argv[1:]; sys.argv = ['x']; AQUI = os.path.dirname(os.path.abspath(__file__))
exec(open(f'{AQUI}/../arco.py').read().split("if __name__")[0])
S = f'{AQUI}/../..'; T = '/tmp/cser/cierre'; os.makedirs(T, exist_ok=True); SP = 1.1
LIBRO = Image.open(f'{AQUI}/cristianismo.jpg').convert('RGB'); KICK = 'El cristianismo antes de Cristo'
# reel: (vídeo, segundo de corte tras la pregunta, trozo de voz_cierres.mp3 (ini, «Con tu», fin), texto del capítulo, salida)
A, B, C, D = (0, 2.283, 7.22), (7.69, 11.507, 16.39), (16.82, 20.946, 25.82), (26.23, 28.523, 33.5)
R = dict(
 C27=('C27_juicio_final_v2', 44.13, A, ['Lo explico en el capítulo 3'], 'C27_juicio_final_v3'),
 C28=('C28_por_que_creo_v2', 35.57, A, ['Lo explico en el capítulo 3'], 'C28_por_que_creo_v3'),
 C31=('C31_trinidad_plotino_v2', 47.12, B, ['De dónde sale la Trinidad,', 'en el capítulo 12'], 'C31_trinidad_plotino_v3'),
 C30=('C30_celso_origenes_v2', 44.69, C, ['Lo que el cristianismo le debe', 'a Platón, en el capítulo 3'], 'C30_celso_origenes_v3'),
 C40=('C40_heraclito_2_v1', 40.88, D, ['Lo explico en el capítulo 5'], 'C40_heraclito_2_v2'))
def suave(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
BASE = terra_bg(); kicker(BASE, KICK, INK)
def panel():
    o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o); w = 470; h = int(w * LIBRO.height / LIBRO.width); x, y = 540 - w // 2, 780
    d.text((540, 625), 'Con tu comentario', font=font(92, w='SemiBold'), fill=INK, anchor='ms')
    d.text((540, 715), 'te regalamos parte del libro', font=font(62, True), fill=INK, anchor='ms')
    sh = Image.new('L', (W, H), 0); ImageDraw.Draw(sh).rectangle((x, y + 14, x + w, y + h + 14), fill=150)
    s = Image.new('RGBA', (W, H), (40, 20, 10, 0)); s.putalpha(sh.filter(ImageFilter.GaussianBlur(22))); o = Image.alpha_composite(s, o)
    o.paste(LIBRO.resize((w, h), Image.LANCZOS), (x, y)); return o
PAN = panel()
def capa(o, lay, a):
    if a <= 0: return o
    l = lay.copy(); l.putalpha(l.split()[3].point(lambda v: int(v * a))); return Image.alpha_composite(o, l)
for r in RE:
    vid, cut, (i, c, f), cap, out = R[r]; dv = (f - i) / SP; tail = 1.0; dur = round(dv + tail, 2); tc = (c - i) / SP
    CAP = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(CAP)
    for k, l in enumerate(cap): d.text((540, 400 + k * 72 - (36 if len(cap) > 1 else 0)), l, font=font(60, True), fill=INK, anchor='ms')
    fin = f'{T}/{r}_ult.png'; subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-ss', str(cut - .1), '-i', f'{S}/{vid}.mp4', '-frames:v', '1', fin], check=True)
    ULT = Image.open(fin).convert('RGBA')
    def frame(t):
        o = capa(capa(BASE.copy(), CAP, suave((t - .05) / .35)), PAN, suave((t - tc + .1) / .35))
        return Image.blend(ULT, o, suave(t / .25)) if t < .25 else o
    p = subprocess.Popen(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', f'{S}/{vid}.mp4', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', f'{AQUI}/voz_cierres.mp3',
        '-filter_complex', f'[0:v]trim=0:{cut},setpts=PTS-STARTPTS,fps=30,format=yuv420p,setsar=1[v0];[1:v]scale=out_color_matrix=bt601,format=yuv420p,setsar=1[v1];'
        f'[0:a]atrim=0:{cut},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=mono[a0];[2:a]atrim={i}:{f},asetpts=PTS-STARTPTS,atempo={SP},aresample=44100,aformat=channel_layouts=mono,loudnorm=I=-16:TP=-1.5,aresample=44100,apad,atrim=0:{dur}[a1];'
        '[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]', '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{T}/{out}.mp4'], stdin=subprocess.PIPE)
    for k in range(int(dur * FPS)): p.stdin.write(frame(k / FPS).convert('RGB').tobytes())
    p.stdin.close(); assert p.wait() == 0
    print(r, 'corte', cut, 'total', round(cut + dur, 2))
