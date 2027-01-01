# Final nuevo del C·36 para Facebook (1-ene-2027), sin regalo. Uso: python3 cierre36.py
import subprocess, sys, os
sys.argv = ['x']; AQUI = os.path.dirname(os.path.abspath(__file__)); exec(open(f'{AQUI}/../arco.py').read().split("if __name__")[0])
S = f'{AQUI}/../..'; T = '/tmp/cser/cierre'; os.makedirs(T, exist_ok=True); SP = 1.1; CUT = 42.9; PRE = .25; VID = f'{S}/C36_justo_malo_v2.mp4'
dur = round(PRE + 9.12 / SP + 1.0, 2)
def suave(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-ss', str(CUT - .1), '-i', VID, '-frames:v', '1', f'{T}/c36u.png'], check=True)
ULT = Image.open(f'{T}/c36u.png').convert('RGBA')
def capa(f): o = Image.new('RGBA', (W, H), (0, 0, 0, 0)); f(ImageDraw.Draw(o)); return o
def lin(tx, y, sz): return capa(lambda d: d.text((540, y), tx, font=font(sz, True), fill=INK, anchor='ms'))
LAY = [(lin('Puedes leer más y saber', 560, 60), 0), (lin('mi opinión en', 635, 60), 1.64), (lin('«El cristianismo', 755, 76), 2.8), (lin('antes de Cristo»', 840, 76), 3.84), (lin('Capítulo 3', 1010, 60), 5.12), (lin('«Platón, o la teología', 1100, 60), 6.37), (lin('del otro mundo»', 1175, 60), 8.16)]
BASE = terra_bg(); kicker(BASE, 'El cristianismo antes de Cristo', INK)
def frame(t):
    o = Image.blend(ULT, BASE, suave(t / .25))
    for l, s in LAY:
        a = suave((t - PRE - s / SP + .05) / .35)
        if a > 0: l = l.copy(); l.putalpha(l.split()[3].point(lambda v: int(v * a))); o = Image.alpha_composite(o, l)
    return o
p = subprocess.Popen(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', VID, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', f'{AQUI}/voz_cierre_c36.mp3',
    '-filter_complex', f'[0:v]trim=0:{CUT},setpts=PTS-STARTPTS,fps=30,format=yuv420p,setsar=1[v0];[1:v]scale=out_color_matrix=bt601,format=yuv420p,setsar=1[v1];'
    f'[0:a]atrim=0:{CUT},asetpts=PTS-STARTPTS,aresample=44100,aformat=channel_layouts=mono[a0];[2:a]atempo={SP},aresample=44100,aformat=channel_layouts=mono,loudnorm=I=-16:TP=-1.5,aresample=44100,adelay=250,apad,atrim=0:{dur}[a1];'
    '[v0][a0][v1][a1]concat=n=2:v=1:a=1[v][a]', '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{T}/C36_justo_malo_v3.mp4'], stdin=subprocess.PIPE)
for k in range(int(dur * FPS)): p.stdin.write(frame(k / FPS).convert('RGB').tobytes())
p.stdin.close(); assert p.wait() == 0; print('C36', round(CUT + dur, 2))
