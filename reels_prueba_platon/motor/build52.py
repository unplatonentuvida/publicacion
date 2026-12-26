# build52.py: P·52 (la petición delante) y P·53 (la historia delante), con UNA sola locución.
# Uso: python3 build52.py  -> /tmp/cser/p52/<codigo>/spec.json y portada; después: python3 build52.py render
import json, os, subprocess, sys
sys.argv, MODE = ['x'], (sys.argv[1:] or ['spec'])[0]
exec(open('/tmp/cser/arco.py').read().split("if __name__")[0]); exec(open('/tmp/cser/ill52.py').read())
D = '/tmp/cser/p52'; raw = json.load(open(f'{D}/raw.json')); SP, PA = 1.1, 0.5
KK = 'Pregúntale a Platón'
CFG = {'P52': dict(code='P·52', i0=0, illus='platon_globo', title=['¿Qué le *preguntarías*', 'a Platón?'], cover=['¿Qué le', '*preguntarías*', 'a Platón?']),
       'P53': dict(code='P·53', i0=9, illus='libro_calla', title=['Le preguntas a un libro', 'y se *calla*.'], cover=['Le preguntas', 'a un libro', 'y se *calla*.'])}
for name, c in CFG.items():
    d = f'{D}/{name}'; os.makedirs(d, exist_ok=True)
    ws = raw[c['i0']:]; t0 = max(0, ws[0][1] - 0.08); T = [w[0] for w in ws]
    def find(ph, a=0):
        p = ph.split()
        for i in range(a, len(T)):
            if T[i:i + len(p)] == p: return i
        raise SystemExit(ph)
    pi = find('Vamos a'); cut = (ws[pi - 1][2] + ws[pi][1]) / 2
    m = lambda t: round((t - t0) / SP + (PA if t >= cut else 0), 3)
    W2 = [[w, m(s), m(e)] for w, s, e in ws]; st = lambda ph, a=0: W2[find(ph, a)][1]
    af = (f"[0:a]atrim={t0}:{cut},asetpts=PTS-STARTPTS,atempo={SP},aresample=44100,aformat=channel_layouts=mono[a];"
          f"[0:a]atrim={cut},asetpts=PTS-STARTPTS,atempo={SP},aresample=44100,aformat=channel_layouts=mono[b];"
          f"anullsrc=r=44100:cl=mono,atrim=0:{PA}[s];[a][s][b]concat=n=3:v=0:a=1,loudnorm=I=-14:TP=-1.5[o]")
    subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', f'{D}/full.mp3', '-filter_complex', af, '-map', '[o]', '-ar', '44100', f'{d}/voz_final.wav'], check=True)
    # portada
    im = night_bg(7); kicker(im, KK); glow(im, 540, 960, 380, GOLD, 1, 0.18); dr = ImageDraw.Draw(im)
    dr.text((W - 90, 330), c['code'], font=font(88, w='SemiBold'), fill=GOLD, anchor='rm')
    for i, l in enumerate(c['cover']): rich_line(dr, W / 2, 850 + i * 160, l, 136, CREAM, center=True)
    im.convert('RGB').save(f'{d}/portada.png')
    sc = [dict(type='night_arch', start=0, illus=c['illus'], title=c['title'])]
    if name == 'P52': sc.append(dict(type='night_arch', start=round(st('A Platón le') - 0.12, 3), illus='libro_calla', title=['Le preguntas a un libro', 'y se *calla*.']))
    for a, i in [('Lo escribió', 'fedro'), ('pero si', 'lo_mismo'), ('Y así', 'lectores')]: sc.append(dict(type='terra', start=round(st(a) - 0.12, 3), illus=i))
    sc.append(dict(type='night_text', start=round(st('Vamos a') - 0.35, 3), lines=[
        dict(text='Vamos a cambiar eso.', t=st('Vamos a') - 0.1, y=840, size=76),
        dict(text='Deja tu *pregunta*', t=st('Deja tu') - 0.1, y=1000, size=96), dict(text='en los comentarios.', t=st('en los', find('Deja tu')) - 0.1, y=1110, size=76)]))
    for a, i in [('Sobre el', 'tema1'), ('la muerte,', 'tema2'), ('el dinero', 'tema3'), ('o tu', 'tema4'), ('La mejor', 'contesta'), ('Y si no', 'no_escribio')]: sc.append(dict(type='terra', start=round(st(a) - 0.12, 3), illus=i))
    L = find('Lo explico'); tl = W2[L][1]
    sc.append(dict(type='closing', start=round(tl - 0.15, 3), lines=[dict(text=t, t=tt, y=y, size=s, it=True, center=True) for t, tt, y, s in [
        ('¿Qué le preguntarías a Platón?', tl - 0.1, 540, 66), ('Escríbelo en los comentarios', tl - 0.1, 630, 54),
        ('Lo explico en', tl, 900, 50), ('«Platón y el gato»', st('«Platón', L), 1000, 80), ('Capítulo 11', st('capítulo', L), 1130, 56), ('«Las estatuas de Dédalo»', st('«Las', L), 1210, 60)]]))
    dur = round(W2[-1][2] + 1.3, 2)
    json.dump(dict(cover=f'{d}/portada.png', kicker=KK, code=c['code'], audio=f'{d}/voz_final.wav', duration=dur, words=W2, scenes=sc), open(f'{d}/spec.json', 'w'), ensure_ascii=False)
    if MODE == 'render': main(f'{d}/spec.json', f'{D}/{name}.mp4')
    else:
        os.environ['STILLS'] = ','.join(['0.3', '1.4'] + [str(round(min(s['start'] + 1.6, n - 0.1), 2)) for s, n in zip(sc[1:], [x['start'] for x in sc[2:]] + [dur])] + [str(dur - 0.5)])
        main(f'{d}/spec.json', f'{D}/{name}_hoja.png')
    print(name, dur)
