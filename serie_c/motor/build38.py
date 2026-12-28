# build38.py: C·38 -> spec.json y portada.json. Uso: python3 build38.py (necesita voz.mp3 y raw.json en D)
import json, subprocess
D = '/tmp/cser/c38'
T = [w['text'] for w in json.load(open(f'{D}/raw.json'))]
def find(ph, a=0):
    p = ph.split()
    for i in range(a, len(T)):
        if T[i:i + len(p)] == p: return i
    raise SystemExit('no encuentro: ' + ph)
pi = find('A Sócrates lo'); subprocess.run(['python3', '/tmp/cser/prep.py', D, str(pi), '0.4'], check=True)
W = json.load(open(f'{D}/words.json')); ws, cut = W['words'], W['cut']; st = lambda ph, a=0: ws[find(ph, a)][1]
sc = [dict(type='night_arch', start=0, illus='socrates_halo_arco', title=['Un santo llamó', '*cristiano* a Sócrates'])]
for a, i in [('que murió', 'siglos4'), ('San Agustín', 'pocas_palabras'), ('San Justino', 'justino1'), ('Era filósofo,', 'justino2'), ('y se hizo', 'justino3'), ('Para él,', 'logos_luz'),
             ('la razón de', 'todos381'), ('Por eso', 'justino_escribe'), ('los que vivieron', 'todos382'), ('aunque los', 'todos383'), ('Como Sócrates.', 'socrates_halo')]:
    sc.append(dict(type='terra', start=round(st(a) - 0.12, 3), illus=i))
key = [('A Sócrates lo mataron por no creer', 'A Sócrates', 700, 64), ('en los dioses de *Atenas*.', 'en los', 800, 84), ('A Justino, por no adorar', 'A Justino,', 1000, 72), ('a los de *Roma*.', 'a los de', 1100, 84)]
sc.append(dict(type='night_text', start=round(cut, 3), lines=[dict(text=t, t=round(st(a, pi) - 0.1, 3), y=y, size=s) for t, a, y, s in key]))
q = find('¿Se puede'); L = find('Lo explico')
def cierre(t0, rows): sc.append(dict(type='closing', start=round(t0, 3), lines=[dict(text=t, t=tt, y=y, size=s, it=True, center=True) for t, tt, y, s in rows]))
cierre(ws[q][1] - 0.2, [('¿Se puede ser cristiano', ws[q][1], 800, 80), ('sin haber oído hablar', st('sin haber', q), 910, 80), ('de Cristo?', st('de Cristo?', q), 1020, 80)])
cierre(ws[L][1] - 0.3, [(t, st(a, L), y, s) for t, a, y, s in [('Lo explico en', 'Lo explico', 620, 56), ('«El cristianismo', '«El cristianismo', 730, 76), ('antes de Cristo»', 'antes de', 815, 76),
    ('Capítulo 5', 'capítulo cinco:', 1000, 60), ('«El Logos, o cuando Dios', '«El Logos,', 1090, 60), ('se volvió palabra y música»', 'se volvió', 1165, 60)]])
dur = round(ws[-1][2] + 0.6, 2)
json.dump(dict(cover=f'{D}/portada.png', kicker='El cristianismo antes de Cristo', code='C·38', audio=f'{D}/voz_final.wav', duration=dur, words=ws, scenes=sc), open(f'{D}/spec.json', 'w'), ensure_ascii=False)
json.dump(dict(code='C·38', book='El cristianismo antes de Cristo', arco='socrates_halo_arco', lines=['Un santo llamó', '*cristiano* a Sócrates']), open(f'{D}/portada.json', 'w'), ensure_ascii=False)
print(dur, '0.3,1.5,' + ','.join(str(round(n['start'] - 0.15, 2)) for n in sc[1:]) + f',{dur - .3:.2f}')
