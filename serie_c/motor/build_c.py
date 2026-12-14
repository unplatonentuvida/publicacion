# build_c.py reel -> /tmp/cser/<reel>/spec.json (anclas por texto)
import json, sys, subprocess
WARM = [[150, 92, 62], [110, 62, 40]]
R = {
 'c21': dict(code='C·21', title=['Platón describió', 'a un justo *crucificado*…', '400 años antes de Jesús.'], ts=66, open='cruz_arco', pause='Por eso la Pasión',
   sc=[('terra','Está en la','glaucon'),('terra','imagina al','justo_injusto'),('terra','¿Qué le','cadenas'),('terra','Y al final,','madero'),('terra','Seis siglos','clemente')],
   key=[('El justo condenado','El justo'),('por los injustos','por los injustos'),('ya tenía *nombre*:','ya tenía'),('Sócrates.','Sócrates.')], keystart='El justo',
   q=['¿Por qué el mundo castiga', 'casi siempre al justo?'], q2='casi siempre'),
 'c22': dict(code='C·22', title=['El *purgatorio*', 'no lo inventó la Iglesia.', 'Lo describió Platón.'], ts=66, open='lago_arco', pause='Un castigo que',
   sc=[('terra','Está al final','socrates_copa'),('terra','Cuando morimos,','juez_tres'),('terra','Los que vivieron','morada_pura'),('terra','Los incurables,','tartaro'),('terra','Y en medio,','lago_almas'),('terra','Mil seiscientos','concilio')],
   key=[('Un castigo que se acaba','Un castigo que'),('no es venganza.','no es venganza.'),('Es una *cura*.','Es una cura.')], keystart='Un castigo que',
   q=['¿Un castigo sirve para vengarse', 'o para curar?'], q2='o para curar?'),
'c23': dict(code='C·23', title=['San Agustín lo encontró', 'todo en Platón.', 'Todo menos una *frase*.'], ts=66, open='agustin_libro', pause='Platón te enseñaba',
   sc=[('terra','En los libros','logos_luz'),('terra','Lo cuenta','agustin_libro'),('terra','Pero buscó','falta_frase'),('terra','Tampoco que','cruz_simple'),('terra','Para un platónico,','alma_sube')],
   key=[('Platón te enseñaba a subir.','Platón te enseñaba'),('El cristianismo dijo','El cristianismo'),('que Dios *bajó*.','que Dios bajó.')], keystart='Platón te enseñaba',
   q=['¿Qué es más difícil de creer:', 'que el alma suba o que Dios baje?'], q2='que el alma'),
 'c24': dict(code='C·24', title=['Tu ángel de la guarda', 'es griego.', 'Se llamaba *daimon*.'], ts=66, open='daimon_arco', pause='Los cristianos le',
   sc=[('terra','Sócrates decía','voz_freno'),('terra','En la República,','eleccion'),('terra','Y en el Fedón,','guia_juez'),('terra','Jesús dijo','ninos_angel')],
   key=[('Los cristianos le cambiaron','Los cristianos le'),('el nombre al daimon.','el nombre al'),('La *función*, no.','La función,')], keystart='Los cristianos le',
   q=['¿Esa voz que te frena es tuya,', 'o viene de fuera?'], q2='o viene'),
}
reel = sys.argv[1]; r = R[reel]; d = f'/tmp/cser/{reel}'
raw = json.load(open(f'{d}/raw.json')); toks = [w['text'] for w in raw]
def find(ph, after=0):
    p = ph.split()
    for i in range(after, len(toks) - len(p) + 1):
        if toks[i:i + len(p)] == p: return i
    raise SystemExit(f'{reel}: no encuentro «{ph}»')
qi = max(i for i, t in enumerate(toks) if t.startswith('¿'))
pi = find(r['pause'], 4)
subprocess.run(['python3', '/tmp/cser/prep.py', d, str(pi)], check=True, stdout=subprocess.DEVNULL)
W = json.load(open(f'{d}/words.json')); words = W['words']; cut = W['cut']
st = lambda i: words[i][1]
scenes = [dict(type='night_arch', start=0, illus=r['open'], interior=WARM, title=r['title'], title_size=r['ts'])]
for ty, a, ill in r['sc']:
    i = find(a, 4); scenes.append(dict(type=ty, start=round(max(0.1, st(i) - 0.12), 3), illus=ill))
n = len(r['key']); ys = [900 - (n - 1) * 60 + k * 120 for k in range(n)]
ks = st(find(r['keystart'], pi)) - 0.25
scenes.append(dict(type='night_text', start=round(min(ks, cut), 3), lines=[dict(text=t, t=round(st(find(a, pi)) - 0.1, 3), y=ys[k], size=84 if '*' in t else 72) for k, (t, a) in enumerate(r['key'])]))
tq = st(qi); tq2 = st(find(r['q2'], qi)); tf = st(find('Sigue esta', qi))
dur = round(words[-1][2] + 1.3, 2)
scenes.append(dict(type='closing', start=round(tq - 0.15, 3), lines=[
    dict(text=r['q'][0], t=tq, y=560, size=58, it=True, center=True), dict(text=r['q'][1], t=tq2, y=640, size=58, it=True, center=True),
    dict(text='Sigue esta cuenta,', t=tf, y=1060, size=64, it=True, center=True), dict(text='como haría Platón', t=tf, y=1140, size=64, it=True, center=True)]))
spec = dict(kicker='El cristianismo antes de Cristo', code=r['code'], audio=f'{d}/voz_final.wav', duration=dur, words=words, scenes=scenes)
json.dump(spec, open(f'{d}/spec.json', 'w'), ensure_ascii=False)
print(reel, 'dur', dur, 'cut', round(cut, 2), [s['start'] for s in scenes])
