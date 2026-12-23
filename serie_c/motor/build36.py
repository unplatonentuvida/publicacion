# build36.py: C·36 -> spec.json. Uso: python3 build36.py (necesita voz.mp3 y w.json en D)
import json, subprocess
D = '/tmp/cser/c36'
j = json.load(open(f'{D}/w.json')); j = j['words'] if isinstance(j, dict) else j
raw = [w for w in j if w.get('type', 'word') == 'word']; json.dump(raw, open(f'{D}/raw.json', 'w'), ensure_ascii=False)
T = [w['text'] for w in raw]
def find(ph, a=0):
    p = ph.split()
    for i in range(a, len(T)):
        if T[i:i + len(p)] == p: return i
    raise SystemExit(ph)
pi = find('La fama'); subprocess.run(['python3', '/tmp/cser/prep.py', D, str(pi)], check=True)
W = json.load(open(f'{D}/words.json')); ws, cut = W['words'], W['cut']; st = lambda ph, a=0: ws[find(ph, a)][1]
sc = [dict(type='night_arch', start=0, illus='dos_arco', title=['¿Serías *bueno*', 'si todos te creyeran', 'malo?'])]
for a, i in [('Glaucón, el', 'glaucon'), ('Imagina a', 'dos_iguales'), ('El primero', 'inj1'), ('Todos lo', 'inj2'), ('Se casa', 'inj3'), ('hace negocios,', 'inj4'), ('manda en', 'inj5'), ('y hasta', 'inj6'),
             ('El segundo', 'justo1'), ('Pero todos', 'justo2'), ('Lo azotarán.', 'pena1'), ('Lo encadenarán.', 'pena2'), ('Le quemarán', 'pena3'), ('Y acabará', 'madero36'), ('Ahora elige.', 'elige1'), ('¿Cuál de', 'elige2'),
             ('Glaucón dice', 'todos_primero'), ('Queremos parecerlo.', 'mascara'), ('Platón necesita', 'platon_libro'), ('La justicia es la', 'alma1'), ('El canalla', 'alma2'), ('y ningún', 'alma3')]:
    sc.append(dict(type='terra', start=round(st(a) - 0.12, 3), illus=i))
key = [('La fama es lo que', 'La fama', 700, 72), ('los demás *ven* de ti.', 'los demás', 800, 80), ('La justicia es lo que *queda*', 'La justicia es lo', 990, 80), ('cuando se equivocan.', 'cuando se', 1090, 72)]
sc.append(dict(type='night_text', start=round(cut, 3), lines=[dict(text=t, t=round(st(a, pi) - 0.1, 3), y=y, size=s) for t, a, y, s in key]))
L = find('Lo explico')
cl = [('Lo explico en', 'Lo explico', 620, 56), ('«El cristianismo', '«El cristianismo', 730, 76), ('antes de Cristo»', 'antes de', 815, 76), ('Capítulo 3', 'capítulo tres:', 1000, 60), ('«Platón, o la teología', '«Platón,', 1090, 60), ('del otro mundo»', 'del otro', 1165, 60)]
sc.append(dict(type='closing', start=round(st('Lo explico') - 0.3, 3), lines=[dict(text=t, t=st(a, L), y=y, size=s, it=True, center=True) for t, a, y, s in cl]))
dur = round(ws[-1][2] + 1.3, 2)
json.dump(dict(cover=f'{D}/C36_portada.png', kicker='El cristianismo antes de Cristo', code='C·36', audio=f'{D}/voz_final.wav', duration=dur, words=ws, scenes=sc), open(f'{D}/spec.json', 'w'), ensure_ascii=False)
print(dur, ','.join(str(round(s['start'] + (min(1.2, (n['start'] - s['start']) * .8)), 2)) for s, n in zip(sc, sc[1:])), dur - 1)
