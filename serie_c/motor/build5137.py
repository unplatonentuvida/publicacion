# build5137.py: P·51 y C·37 -> spec.json. Uso: python3 build5137.py p51|c37 (voz_orig.mp3 y w.json en su carpeta)
import json, subprocess, sys
R = sys.argv[1]; D = f'/tmp/cser/{R}'
CFG = dict(
 p51=dict(code='P·51', book='Platón filósofo, Platón consultor', hueco=0.6, title=['¿Por qué dejas de querer', 'lo que *ya tienes*?'], arco='eros_arco', portada=['El amor es', '*hijo de la pobreza*'], pausa='El amor no',
  sc=[('Platón lo', 'fiesta1'), ('Los dioses', 'fiesta2'), ('Poros, el', 'poros1'), ('y se duerme', 'poros2'), ('A la puerta', 'penia1'), ('Es Penía,', 'penia2'), ('Lo ve', 'penia3'), ('y se acuesta', 'penia4'), ('De esa', 'eros1'),
      ('De su madre', 'eros2'), ('De su padre,', 'eros3'), ('Por eso', 'desea1'), ('Cuando dices', 'tiene1'), ('es no perderlo', 'tiene2')],
  key=[('El amor no es tener.', 'El amor', 760, 84), ('Es querer que *dure*.', 'Es querer', 900, 84)],
  cl=[('Lo explico en', 'Lo explico', 620, 56), ('«Platón filósofo,', '«Platón', 730, 76), ('Platón consultor»', 'Platón consultor»,', 815, 76), ('Módulo 7', 'módulo', 1000, 60), ('«Engendrar en lo bello»', '«Engendrar', 1090, 60)]),
 c37=dict(code='C·37', book='El cristianismo antes de Cristo', hueco=0.34, title=['Te devuelven', 'a quien *más querías*'], arco='orfeo_arco', portada=['Orfeo', '*miró atrás*'], pausa='Orfeo no',
  sc=[('Una serpiente', 'euridice'), ('Él bajó', 'baja'), ('tocó la', 'hades1'), ('y los dioses', 'hades2'), ('Podía llevársela', 'sube1'), ('si no', 'sube2'), ('Miró.', 'mira1'), ('Y la perdió', 'mira2'), ('Pero un', 'vuelve'),
      ('En su nombre,', 'ensena'), ('tienes un', 'alma_d1'), ('y no muere', 'alma_d2'), ('Siglos después,', 'catacumba1'), ('Era su', 'catacumba2'), ('el que baja', 'cristo_baja')],
  key=[('Orfeo no pudo salvar', 'Orfeo no', 720, 76), ('a Eurídice.', 'a Eurídice.', 820, 76), ('Pero enseñó a Occidente', 'Pero enseñó', 990, 76), ('a *esperar*.', 'a esperar.', 1090, 84)],
  cl=[('Lo explico en', 'Lo explico', 620, 56), ('«El cristianismo', '«El cristianismo', 730, 76), ('antes de Cristo»', 'antes de', 815, 76), ('Capítulo 1', 'capítulo uno:', 1000, 60), ('«Orfeo, o el alma', '«Orfeo,', 1090, 60), ('que cayó del cielo»', 'que cayó', 1165, 60)]))[R]
j = json.load(open(f'{D}/w.json')); j = j['words'] if isinstance(j, dict) else j
w = [x for x in j if x.get('type', 'word') == 'word']; T = [x['text'] for x in w]
def find(ph, a=0):
    p = ph.split()
    for i in range(a, len(T)):
        if T[i:i + len(p)] == p: return i
    raise SystemExit('no encuentro: ' + ph)
# recorta los silencios largos entre palabras a «hueco» segundos (menos el de la pausa clave)
cuts, off, H = [], 0, CFG['hueco']; orig = [(x['start'], x['end']) for x in w]
for k, x in enumerate(w):
    if k and orig[k][0] - orig[k - 1][1] > H: g = orig[k][0] - orig[k - 1][1]; m = orig[k - 1][1] + H / 2; cuts.append((m, m + g - H)); off += g - H
    x['start'], x['end'] = orig[k][0] - off, orig[k][1] - off
sel = '+'.join(f'between(t,{a:.3f},{b:.3f})' for a, b in cuts) or '0'
subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', f'{D}/voz_orig.mp3', '-af', f"aresample=44100,asetnsamples=64,aselect='not({sel})',asetpts=N/SR/TB", '-b:a', '256k', f'{D}/voz.mp3'], check=True)
json.dump(w, open(f'{D}/raw.json', 'w'), ensure_ascii=False)
pi = find(CFG['pausa']); subprocess.run(['python3', '/tmp/cser/prep.py', D, str(pi), '0.5'], check=True)
W = json.load(open(f'{D}/words.json')); ws, cut = W['words'], W['cut']; st = lambda ph, a=0: ws[find(ph, a)][1]
sc = [dict(type='night_arch', start=0, illus=CFG['arco'], title=CFG['title'])]
pos = 0
for a, i in CFG['sc']: pos = find(a, pos); sc.append(dict(type='terra', start=round(ws[pos][1] - 0.12, 3), illus=i))
sc.append(dict(type='night_text', start=round(cut, 3), lines=[dict(text=t, t=round(st(a, pi) - 0.1, 3), y=y, size=s) for t, a, y, s in CFG['key']]))
L = find('Lo explico', pi)
sc.append(dict(type='closing', start=round(st('Lo explico', pi) - 0.3, 3), lines=[dict(text=t, t=st(a, L), y=y, size=s, it=True, center=True) for t, a, y, s in CFG['cl']]))
dur = round(ws[-1][2] + 0.6, 2)
json.dump(dict(cover=f'{D}/portada.png', kicker=CFG['book'], code=CFG['code'], audio=f'{D}/voz_final.wav', duration=dur, words=ws, scenes=sc), open(f'{D}/spec.json', 'w'), ensure_ascii=False)
json.dump(dict(code=CFG['code'], book=CFG['book'], arco=CFG['arco'], lines=CFG['portada']), open(f'{D}/portada.json', 'w'), ensure_ascii=False)
print(dur, ','.join(str(round(s['start'] + (min(1.5, (n['start'] - s['start']) * .85)), 2)) for s, n in zip(sc, sc[1:])) + f",{sc[-1]['start']-.15:.2f},{dur - .5:.2f}")
