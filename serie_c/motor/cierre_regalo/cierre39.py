# Final nuevo del C·39 (1-ene-2027): «Puedes leer más y saber mi opinión en…» + «comenta JUSTINO». Uso: python3 cierre39.py
import subprocess, sys, os
sys.argv = ['x']; AQUI = os.path.dirname(os.path.abspath(__file__)); exec(open(f'{AQUI}/../arco.py').read().split("if __name__")[0])
S = f'{AQUI}/../..'; T = '/tmp/cser/cierre'; os.makedirs(T, exist_ok=True); SP = 1.1; CUT = 30.85; VID = f'{S}/C39_otro_cristiano_1_v1.mp4'
dur = round(10.56 / SP + 1.6, 2)
def suave(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-ss', str(CUT - .1), '-i', VID, '-frames:v', '1', f'{T}/c39u.png'], check=True)
ULT = Image.open(f'{T}/c39u.png').convert('RGBA')
def capa(f): o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); f(ImageDraw.Draw(o)); return o
def lin(tx, y): return capa(lambda d: d.text((540, y), tx, font=font(54, True), fill=INK, anchor='ms'))
def rot(d):
    d.rounded_rectangle((110, 860, 970, 1170), radius=14, fill=(120, 66, 40, 90), outline=INK + (255,), width=3)
    for tx, y, f in (('Comenta JUSTINO', 970, font(84, w='SemiBold')), ('y te mando por privado', 1048, font(50, True)), ('la segunda parte', 1113, font(50, True))): d.text((540, y), tx, font=f, fill=INK, anchor='ms')
LAY = [(lin('Puedes leer más y saber mi opinión', 610), 0), (lin('en «El cristianismo antes de Cristo»,', 678), 2.24), (lin('capítulo 5', 746), 4.88), (capa(rot), 8.08)]
def frame(t):
    o = ULT.copy()
    for l, s in LAY:
        a = suave((t - s / SP) / .35)
        if a > 0: l = l.copy(); l.putalpha(l.split()[3].point(lambda v: int(v * a))); o = Image.alpha_composite(o, l)
    return o
p = subprocess.Popen(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', VID, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', f'{AQUI}/voz_cierre_c39.mp3',
    '-filter_complex', f'[0:v]trim=0:{CUT},setpts=PTS-STARTPTS,fps=30,format=yuv420p,setsar=1[v0];[1:v]scale=out_color_matrix=bt601,format=yuv420p,setsar=1[v1];'
    f'[0:a]atrim=0:{CUT},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=mono[a0];[2:a]atempo={SP},aresample=44100,aformat=channel_layouts=mono,loudnorm=I=-16:TP=-1.5,aresample=44100,apad,atrim=0:{dur}[a1];'
    '[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]', '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{T}/C39_otro_cristiano_1_v2.mp4'], stdin=subprocess.PIPE)
for k in range(int(dur * FPS)): p.stdin.write(frame(k / FPS).convert('RGB').tobytes())
p.stdin.close(); assert p.wait() == 0; print('C39', round(CUT + dur, 2))
