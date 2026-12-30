# C·39 (misterio) y C·40 (respuesta). Uso: python3 build3940.py c39|c40  (necesita voz.mp3 y raw.json en /tmp/cser/<reel>)
import json, subprocess, sys
R = sys.argv[1]; D = f'/tmp/cser/{R}'; BOOK = 'El cristianismo antes de Cristo'
T = [w['text'] for w in json.load(open(f'{D}/raw.json'))]
def find(ph, a=0):
    p = ph.split()
    for i in range(a, len(T)):
        if T[i:i + len(p)] == p: return i
    raise SystemExit('no encuentro: ' + ph)
C = dict(
 c39=dict(code='C·39', title=['Dos griegos, *cristianos*', 'antes de Cristo'], open='dos39_arco', pausa='Y cuentan', portada=['Dos *cristianos*', 'antes de Cristo'],
  sc=[('Uno es', 'dos391'), ('El otro', 'dos392'), ('Vivió cinco', 'siglos5'), ('Decía que', 'homero_palos'), ('Renunció a', 'deja_corona'), ('y se fue', 'monte_solo'), ('San Justino', 'justino_q'), ('¿Qué vio', 'otro_q'), ('Algo que', 'juan_q')],
  key=[('Cuentan que murió', 'Y cuentan', 720, 72), ('cubierto de *estiércol*.', 'cubierto de', 820, 90), ('Y un santo', 'Y un santo', 1030, 72), ('lo llamó *cristiano*.', 'lo llamó', 1130, 90)],
  close=[('¿Quién era?', [('¿Quién era?', '¿Quién era?', 480, 110), ('Lo explico en «El cristianismo', 'Lo explico', 640, 54), ('antes de Cristo», capítulo 5', 'antes de', 710, 54), ('IMG', 'comenta Justino', 0, 0)])], tail=1.6),
 c40=dict(code='C·40', title=['El otro se llamaba', '*Heráclito*'], open='heraclito_arco', pausa='Heráclito puso', portada=['El otro cristiano', 'era *Heráclito*'],
  sc=[('San Justino', 'justino_h'), ('porque los dos', 'dos393'), ('Heráclito era', 'efeso1'), ('Su libro', 'libro_logos'), ('la razón que', 'logos_luz'), ('Y se quejaba', 'sordos'), ('Seis siglos', 'siglos6'), ('Juan abre', 'juan_logos'), ('Y según', 'efeso2')],
  key=[('Heráclito puso', 'Heráclito puso', 760, 72), ('la *palabra*.', 'la palabra.', 870, 100), ('Juan le puso', 'Juan le', 1070, 72), ('*carne*.', 'carne.', 1180, 100)],
  close=[('¿Heráclito era', [('¿Heráclito era cristiano', '¿Heráclito era', 740, 80), ('sin saberlo,', 'sin saberlo,', 840, 80), ('o el cristianismo era griego', 'o el', 1000, 80), ('sin decirlo?', 'sin decirlo?', 1100, 80)]),
   ('Lo explico', [('Lo explico en', 'Lo explico', 620, 56), ('«El cristianismo', '«El cristianismo', 730, 76), ('antes de Cristo»', 'antes de', 815, 76), ('Capítulo 5', 'capítulo cinco:', 1000, 60), ('«El Logos, o cuando Dios', '«El Logos,', 1090, 60), ('se volvió palabra y música»', 'se volvió', 1165, 60)])], tail=0.9))[R]
pi = find(C['pausa']); subprocess.run(['python3', '/tmp/cser/prep.py', D, str(pi), '0.4'], check=True)
W = json.load(open(f'{D}/words.json')); ws, cut = W['words'], W['cut']; st = lambda ph, a=0: ws[find(ph, a)][1]
sc = [dict(type='night_arch', start=0, illus=C['open'], title=C['title'])]; pos = 0
for a, i in C['sc']: pos = find(a, pos); sc.append(dict(type='terra', start=round(ws[pos][1] - 0.12, 3), illus=i))
sc.append(dict(type='night_text', start=round(cut + 0.05, 3), lines=[dict(text=t, t=round(st(a, pi) - 0.1, 3), y=y, size=s) for t, a, y, s in C['key']]))
for anc, rows in C['close']:
    q = find(anc, pi)
    sc.append(dict(type='closing', start=round(ws[q][1] - 0.2, 3), lines=[dict(img=f'{D}/rotulo.png', t=st(a, q)) if t == 'IMG' else dict(text=t, t=st(a, q), y=y, size=s, it=True, center=True) for t, a, y, s in rows]))
sc.sort(key=lambda s: s['start'])
dur = round(ws[-1][2] + C['tail'], 2)
json.dump(dict(cover=f'{D}/portada.png', kicker=BOOK, code=C['code'], audio=f'{D}/voz_final.wav', duration=dur, words=ws, scenes=sc), open(f'{D}/spec.json', 'w'), ensure_ascii=False)
json.dump(dict(code=C['code'], book=BOOK, arco=C['open'], lines=C['portada']), open(f'{D}/portada.json', 'w'), ensure_ascii=False)
print(R, dur); open(f'{D}/stills.txt', 'w').write('0.3,1.5,' + ','.join(str(round(n['start'] - 0.1, 2)) for n in sc[1:]) + f',{dur - .3:.2f}')
