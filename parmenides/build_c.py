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
 'c25': dict(code='C·25', title=['«Sed perfectos…»', 'Lo dijo Jesús.', '*Platón* lo escribió antes.'], ts=66, open='monte_sermon', pause='La meta de',
   sc=[('terra','En el Teeteto,','huir_mundo'),('terra','Haciéndose semejante','semejanza'),('terra','Los Padres','theosis'),('terra','«Dios se hizo','atanasio')],
   key=[('La meta de Platón','La meta de'),('se convirtió','se convirtió'),('en la meta del *cristiano*.','en la meta')], keystart='La meta de',
   q=['¿Se puede aspirar a ser perfecto', 'sin volverse insoportable?'], q2='sin volverse'),
 'c26': dict(code='C·26', title=['«Este cuerpo de muerte».', 'Lo escribió Pablo.', 'La idea era *griega*.'], ts=66, open='alma_carcel', pause='Desde entonces,',
   sc=[('terra','En el Crátilo','soma_sema'),('terra','Y en el Fedón,','alma_suelta'),('terra','Para la Biblia','barro_aliento'),('terra','En esa frase,','pablo_griego')],
   key=[('Desde entonces,','Desde entonces,'),('el cristiano desconfía','el cristiano'),('de su propio *cuerpo*.','de su propio')], keystart='Desde entonces,',
   q=['¿Tu cuerpo es tu cárcel,', 'o eres tú?'], q2='o eres'),
 'c27': dict(code='C·27', title=['En el Juicio Final', 'llegarás *desnudo*.', 'Lo escribió Platón.'], ts=66, open='juicio_arco', pause='Ante el juez',
   sc=[('terra','Antes, cuenta','juzgados_vestidos'),('terra','Y los jueces','jueces_engano'),('terra','Así que Zeus','zeus_reglas'),('terra','El juez mira','alma_cicatrices'),('terra','Siglos después,','trono_apocalipsis')],
   key=[('Ante el juez no vale','Ante el juez'),('lo que tienes.','lo que tienes.'),('Solo lo que *eres*.','Solo lo que')], keystart='Ante el juez',
   q=['¿Te juzgarían igual', 'si nadie supiera quién eres?'], q2='si nadie'),
 'c28': dict(code='C·28', title=['¿Por qué creó Dios', 'el mundo? Lo que te dijeron', 'es de *Platón*.'], ts=66, open='demiurgo', pause='El bien no',
   sc=[('terra','El Génesis','genesis'),('terra','Platón sí','timeo_bueno'),('terra','Por eso quiso','semejante_mundo'),('terra','Siglos después,','teologos')],
   key=[('El bien no se guarda.','El bien no'),('Se *desborda*.','Se desborda.')], keystart='El bien no',
   q=['¿Se puede dar algo', 'sin esperar nada a cambio?'], q2='sin esperar'),
 'c29': dict(code='C·29', title=['«Dios no existe».', 'Lo escribió', 'un *santo*.'], ts=72, open='dios_mas_alla', pause='Cuanto más sabes',
   sc=[('terra','Se hacía','dionisio'),('terra','En la República,','bien_sol'),('terra','Plotino lo','uno'),('terra','Y Dionisio lo','teologia_negativa')],
   key=[('Cuanto más sabes de Dios,','Cuanto más sabes'),('menos puedes *decir*.','menos puedes')], keystart='Cuanto más sabes',
   q=['¿Se puede creer en algo', 'de lo que no se puede decir nada?'], q2='de lo que'),
 'c30': dict(code='C·30', title=['«Los cristianos', 'copian a Platón.', 'Y lo copian *mal*».'], ts=66, open='celso', pause='La misma verdad,',
   sc=[('terra','Se llamaba','celso_escribe'),('terra','Que lo del','camello'),('terra','Setenta años','origenes'),('terra','Dijo que','pocos_todos')],
   key=[('La misma verdad,','La misma verdad,'),('dicha para sabios','dicha para'),('o para *todos*.','o para todos.')], keystart='La misma verdad,',
   q=['¿Qué vale más: decirlo mejor,', 'o llegar a más gente?'], q2='o llegar'),
 'c31': dict(code='C·31', title=['La Trinidad', 'tiene un borrador', '*pagano*.'], ts=72, open='tres_luces', pause='Tomaron el molde',
   sc=[('terra','Lo escribió','plotino'),('terra','Para él,','tres_principios'),('terra','Cuando san','agustin_libro'),('terra','Pero hay','escalera_menos'),('terra','En sus concilios,','tres_iguales')],
   key=[('Tomaron el molde griego…','Tomaron el molde'),('y lo *rompieron*.','y lo rompieron.')], keystart='Tomaron el molde',
   q=['¿Se puede pensar a Dios', 'sin las palabras de los filósofos?'], q2='sin las'),
 'c33': dict(code='C·33', title=['«Muchos son los llamados…»', 'ya se decía en Grecia', '400 años antes de *Jesús*.'], ts=62, open='tirso_arco', pause='Llevar el',
   sc=[('terra','Pero está','socrates_copa'),('terra','Sócrates cita','orfeo_lira'),('terra','muchos llevan','tirso_muchos'),('terra','Y Sócrates','fango_dioses'),('terra','Siglos después,','banquete')],
   key=[('Llevar el bastón','Llevar el'),('no te hace','no te'),('*creyente*.','creyente.')], keystart='Llevar el',
   q=['¿Cuántos llevan hoy el bastón', 'sin creer de verdad?'], q2='sin creer'),
 'p48': dict(code='P·48', kicker='Un Platón en tu vida', title=['*5.040* familias.', 'Ni una más,', 'ni una menos.'], ts=72, open='ciudad_5040', pause='Una ciudad',
   sc=[('terra','Está en','leyes_libro'),('terra','Porque se','divisores'),('terra','Así se','tribus'),('terra','Y hay','factorial')],
   key=[('Una ciudad justa','Una ciudad'),('empieza por un *número*','empieza por'),('que se deja repartir.','que se deja')], keystart='Una ciudad',
   q=['¿Se puede gobernar bien', 'sin saber contar?'], q2='sin saber'),
 'p49': dict(code='P·49', kicker='Un Platón en tu vida', title=['Parménides y la *piscina*.', 'Parte 1: ¿se puede partir', 'todo lo que existe?'], ts=66, open='piscina_arco', pause='Lo que es no',
   sc=[('terra','Puedes señalar','piscina'),('terra','Si echas','agua_centro'),('terra','Necesitas un','tabique'),('terra','Ahora piensa','todo'),('terra','Y si dices','nada_hueco'),('terra','Por eso','parmenides')],
   key=[('Lo que es','Lo que es no'),('no tiene *costuras*.','no tiene costuras.')], keystart='Lo que es no',
   q=['¿Se puede partir algo', 'que no tiene nada fuera?'], q2='que no tiene nada'),
 'p50': dict(code='P·50', kicker='Un Platón en tu vida', title=['Parménides y la *piscina*.', 'Parte 2: una raya', 'en el fondo.'], ts=66, open='raya_arco', pause='No es lo',
   sc=[('terra','Puedes señalar','raya'),('terra','Es la misma','agua_continua'),('terra','Aquí está','pregunta'),('terra','Parménides diría','parmenides'),('terra','Su rival','rival')],
   key=[('No es lo mismo continuo','No es lo'),('que *indivisible*.','que indivisible.')], keystart='No es lo',
   q=['¿El mundo es una sola cosa,', 'o muchas?'], q2='o muchas?'),
 'p49v2': dict(code='P·49', kicker='Un Platón en tu vida', title=['Parménides y la *piscina*.', 'Parte 1: ¿se puede partir', 'todo lo que existe?'], ts=66, open='piscina_arco', pause='Lo que es no',
   sc=[('terra','Puedes señalar','piscina'),('terra','Si echas','agua_centro'),('terra','Necesitas un','tabique'),('terra','Ahora piensa','todo'),('terra','Y si dices','nada_hueco'),('terra','Por eso','parmenides')],
   key=[('Lo que es','Lo que es no'),('no tiene *costuras*.','no tiene costuras.')], keystart='Lo que es no',
   q=['¿Se puede partir la piscina', 'sin ningún tabique?'], q2='sin ningún'),
 'p49v3': dict(code='P·49', kicker='Un Platón en tu vida', title=['¿Sabes lo único con lo que', 'no puedes separar en dos', 'una *piscina*?'], ts=66, open='piscina_arco', pause='Lo que es no',
   sc=[('terra','Échala en','agua_centro'),('terra','Para partirla','tabique'),('terra','Ahora haz','todo'),('terra','¿Y la','nada_hueco'),('terra','Parménides lo','parmenides')],
   key=[('Lo que es','Lo que es no'),('no tiene *costuras*.','no tiene costuras.')], keystart='Lo que es no',
   q=['¿Seguro?', 'Hay una manera de partirla'], q2='Hay una'),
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
spec = dict(kicker=r.get('kicker','El cristianismo antes de Cristo'), code=r['code'], audio=f'{d}/voz_final.wav', duration=dur, words=words, scenes=scenes)
json.dump(spec, open(f'{d}/spec.json', 'w'), ensure_ascii=False)
print(reel, 'dur', dur, 'cut', round(cut, 2), [s['start'] for s in scenes])
