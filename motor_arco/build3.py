# build2.py reel -> /tmp/nav2/<reel>/spec.json ; anclas por texto (raw.json + voz.mp3 en la carpeta)
import json, sys, subprocess
WARM = [[150, 92, 62], [110, 62, 40]]
M = 'Mañana, otro icono de la Navidad.'
R = {
 'luces': dict(n=1, motif='Las luces de Navidad', title=['Nunca has visto la *luz*.', 'Solo ves lo que ilumina.'], ts=72, open='velas', pause='Por eso encendemos',
   sc=[('terra', 'Platón fue', 'ojo_cosa'), ('terra', 'Hace falta', 'luz_tercera'), ('terra', 'Antes, Empédocles', 'farol'), ('terra', 'Y Plotino', 'ojo_sol'), ('night_arch', 'Por eso encendemos', 'luces_dos')],
   key=[('Con la verdad', 'Con la verdad'), ('pasa lo mismo:', 'pasa lo'), ('no la ves.', 'no la ves.'), ('Ves *gracias* a ella.', 'Ves gracias')], keystart='Con la verdad',
   q=['¿La verdad es algo que se ve,', 'o lo que nos deja ver todo lo demás?'], q2='o lo', bye=['Mañana, otro icono', 'de la Navidad'], byew='Mañana,'),
 'arbol': dict(n=2, motif='El árbol de Navidad', title=['Platón dijo que eres un', '*árbol* plantado al revés.'], ts=68, open='xtree', pause='Sin saberlo,',
   sc=[('terra', 'En el Timeo', 'planta_cielo'), ('terra', 'Empédocles fue', 'arbusto'), ('terra', 'Y Plotino', 'arbol_uno'), ('night_arch', 'En Polonia,', 'arbol_colgado')],
   key=[('Sin saberlo,', 'Sin saberlo,'), ('colgaban el árbol de Platón:', 'colgaban el'), ('con las raíces *arriba*.', 'con las raíces')],
   q=['¿Lo que nos sostiene está abajo,', 'en la tierra, o arriba, en las ideas?'], q2='en la tierra, o', bye=['Mañana, otro icono', 'de la Navidad'], byew='Mañana,'),
 'belen': dict(n=3, motif='El belén', title=['Jesús no nació en un establo.', 'Nació en una *cueva*.'], ts=66, open='cueva_belen', pause='Por eso el belén',
   sc=[('terra', 'Lo dice Justino,', 'gruta'), ('terra', 'Empédocles decía', 'cueva_alma'), ('terra', 'Platón lo convirtió', 'caverna'), ('terra', 'Porfirio,', 'antro_ninfas')],
   key=[('Por eso el belén es una cueva.', 'Por eso el belén'), ('Es un dios que *baja* a la caverna', 'Es un dios'), ('para sacarnos de ella.', 'para sacarnos de ella.')],
   q=['¿Hace falta que alguien venga de fuera', 'para que salgamos de nuestra cueva?'], q2='para que salgamos', bye=['Mañana, otro icono', 'de la Navidad'], byew='Mañana,'),
 'noel': dict(n=4, motif='Papá Noel y los regalos', title=['«Si te portas bien,', 'te traerá regalos».', 'Sócrates lo llamaba *comercio*.'], ts=62, open='regalo', pause='Papá Noel enseña',
   sc=[('terra', 'En el Eutifrón,', 'comercio'), ('terra', 'Y Sócrates le', 'balanza'), ('terra', 'En la República', 'anillo'), ('terra', 'Plotino dio', 'fuente')],
   key=[('Papá Noel enseña a portarse bien', 'Papá Noel enseña'), ('por los regalos.', 'por los regalos.'), ('Platón quería que nos portáramos bien', 'Platón quería'), ('por el *bien*.', 'por el bien.')],
   q=['¿Una buena acción sigue siendo buena', 'si esperas algo a cambio?'], q2='si esperas', bye=['Mañana, otro icono', 'de la Navidad'], byew='Mañana,'),
 'dic25': dict(n=5, motif='El 25 de diciembre', title=['Nadie sabe qué día', 'nació *Jesús*.'], ts=62, open='sol_nace', pause='Los cristianos',
   sc=[('terra', 'Esa fecha', 'calendario'), ('terra', 'Es el solsticio:', 'solsticio'), ('terra', 'Heráclito', 'medidas'), ('terra', 'Platón escribió', 'tiempo'), ('terra', 'Pocos años', 'juliano')],
   key=[('Los cristianos no se quedaron', 'Los cristianos'), ('solo con una fecha.', 'solo con una fecha.'), ('Metieron la *eternidad*', 'Metieron'), ('dentro del tiempo.', 'dentro del tiempo.')],
   q=['¿Una fiesta pierde su sentido', 'cuando cambia de dueño?'], q2='cuando cambia', bye=['Mañana, otro icono', 'de la Navidad'], byew='Mañana,'),
 'hijos': dict(n=6, motif='La Virgen y el Niño', title=['«No decimos nada nuevo».', 'Así defendió un cristiano', 'el nacimiento *virginal*.'], ts=62, open='madre_nino', pause='El cristianismo',
   sc=[('terra', 'Se lo decía', 'apologia'), ('terra', 'vosotros creéis', 'danae'), ('terra', 'y que Hércules', 'heracles'), ('terra', 'El mundo antiguo', 'edades'), ('terra', 'Platón jugó', 'heroe_eros'), ('terra', 'Y de él', 'apolo')],
   key=[('El cristianismo no inventó', 'El cristianismo'), ('al hijo de un dios. Le dio la vuelta:', 'al hijo de un dios.'), ('no es un héroe que sube al Olimpo,', 'no es un héroe'), ('es un Dios que *baja*.', 'es un Dios')],
   q=['¿Por qué casi todos los pueblos', 'han necesitado hijos de dioses?'], q2='han necesitado', bye=['Mañana, otro icono', 'de la Navidad'], byew='Mañana,'),
 'inocentes': dict(n=7, motif='Los Santos Inocentes', title=['Un rey mató a un niño', 'para quedarse con el trono.', 'No era *Herodes*.'], ts=62, open='trono_vacio', pause='El tirano',
   sc=[('terra', 'Era Arquelao', 'arquelao'), ('terra', 'Un joven', 'feliz'), ('terra', 'Sócrates le contesta', 'peor'), ('terra', 'Mateo contó', 'farao'), ('terra', 'Mucho antes,', 'ciego'), ('terra', 'Y Plotino', 'drama')],
   key=[('El tirano gana el trono.', 'El tirano'), ('Y pierde el *alma*.', 'Y pierde')],
   q=['¿Es peor hacer el mal', 'que sufrirlo?'], q2='que sufrirlo?', bye=['El último día del año,', 'otro icono de la Navidad'], byew='El último'),
 'estrella': dict(n=8, motif='La estrella de Belén', title=['«Las estrellas son letras', 'escritas en el *cielo*».'], ts=66, open='estrella_belen', pause='Pero solo',
   sc=[('terra', 'Lo dijo Plotino,', 'letras'), ('terra', 'No causan', 'senal'), ('terra', 'Antes, Anaxágoras', 'piedra'), ('terra', 'Y Platón contó', 'alma_estrella'), ('terra', 'Hoy una', 'ia'), ('night_arch', 'Aquella noche,', 'pastores_magos')],
   key=[('Pero solo los Magos', 'Pero solo'), ('supieron *leerla*.', 'supieron'), ('Ver no es saber.', 'Ver no')],
   q=['¿Se puede ver algo mil veces', 'sin entender lo que significa?'], q2='sin entender', bye=['En Reyes, el último', 'icono de la Navidad'], byew='En Reyes,'),
 'reyes': dict(n=9, motif='Los Reyes Magos', title=['Cuando murió Platón,', 'unos *magos* le ofrecieron', 'un sacrificio.'], ts=64, open='reyes_camino', pause='Mateo no',
   sc=[('terra', 'Lo cuenta Séneca.', 'seneca'), ('terra', 'Los magos eran', 'persia'), ('terra', 'Platón los', 'principe'), ('terra', 'De Pitágoras', 'pitagoras'), ('terra', 'Y siglos', 'ejercito')],
   key=[('Mateo no eligió a los Magos', 'Mateo no'), ('por casualidad. Eran los sabios', 'por casualidad.'), ('que admiraban los filósofos,', 'que admiraban'), ('y los puso de *rodillas*', 'y los puso'), ('ante un niño.', 'ante un niño.')],
   q=['¿La verdad es de un solo pueblo', 'o la buscan todos?'], q2='o la buscan', bye=['Así acaba', 'Platón en Navidad'], byew='Así acaba'),
}
R['dic25'].update(motif=None, sc=[('terra', 'El 25', 'calendario'), ('terra', 'Es el solsticio:', 'solsticio'), ('terra', 'Heráclito', 'medidas'), ('terra', 'Platón escribió', 'tiempo'), ('terra', 'Pocos años', 'juliano')],
  cap=['«El cristianismo antes de Cristo»', 'cap. 12 · Inventario: lo que Jesús no dijo'])
R['inocentes'].update(motif=None, cap=['«El cristianismo antes de Cristo»', 'cap. 3 · Platón, o la teología del otro mundo'])
R['reyes'].update(motif=None, sc=[('terra', 'Lo cuenta Séneca.', 'seneca'), ('terra', 'Los magos eran', 'persia'), ('terra', 'Platón los', 'principe'), ('terra', 'De Pitágoras', 'pitagoras'), ('terra', 'Y siglos', 'ejercito')],
  cap=['«El cristianismo antes de Cristo»', 'cap. 7 · Jesús, profeta del Reino'])
reel = sys.argv[1]; r = R[reel]; d = f'/tmp/nav3/{reel}'
raw = json.load(open(f'{d}/raw.json')); toks = [w['text'] for w in raw]
def find(ph, after=0):
    p = ph.split()
    for i in range(after, len(toks) - len(p) + 1):
        if toks[i:i + len(p)] == p: return i
    raise SystemExit(f'{reel}: no encuentro «{ph}»')
qi = next(i for i, t in enumerate(toks) if t.startswith('¿'))
pi = find(r['pause'], 4)
if pi > qi: raise SystemExit('pausa tras pregunta')
subprocess.run(['python3', '/tmp/nav/prep.py', d, str(pi)], check=True, stdout=subprocess.DEVNULL)
W = json.load(open(f'{d}/words.json')); words = W['words']; cut = W['cut']
st = lambda i: words[i][1]
scenes = [dict(type='night_arch', start=0, star=True, illus=r['open'], interior=WARM, title=r['title'], title_size=r['ts'], motif=r['motif'])]
for ty, a, ill in r['sc']:
    i = find(a, 4); s = dict(type=ty, start=round(max(0.1, st(i) - 0.12), 3), illus=ill)
    if ty == 'night_arch': s['interior'] = WARM
    scenes.append(s)
n = len(r['key']); ys = [900 - (n - 1) * 60 + k * 120 for k in range(n)]
ks = st(find(r['keystart'], pi)) - 0.25 if r.get('keystart') else cut
scenes.append(dict(type='night_text', start=round(ks, 3), lines=[dict(text=t, t=round(st(find(a, pi)) - 0.1, 3), y=ys[k], size=84 if '*' in t else 72) for k, (t, a) in enumerate(r['key'])]))
tq = st(qi); tq2 = st(find(r['q2'], qi)); tb = st(find(r['byew'], qi)); tf = st(find('Lo explico', qi))
dur = round(words[-1][2] + 1.3, 2)
scenes.append(dict(type='closing', start=round(tq - 0.15, 3), lines=[
    dict(text=r['q'][0], t=tq, y=340, size=52, it=True), dict(text=r['q'][1], t=tq2, y=410, size=52, it=True),
    dict(text=r['bye'][0], t=tb, y=900, size=76, center=True), dict(text=r['bye'][1], t=tb, y=995, size=76, center=True),
    dict(text='📖 ' if False else r['cap'][0], t=tf, y=1130, size=50, it=True, center=True), dict(text=r['cap'][1], t=tf, y=1196, size=44, it=True, center=True)]))
spec = dict(kicker=f'Platón en Navidad · {r["n"]}', code=f'N·{r["n"]:02d}', audio=f'{d}/voz_final.wav', duration=dur, words=words, scenes=scenes)
json.dump(spec, open(f'{d}/spec.json', 'w'), ensure_ascii=False)
print(reel, 'dur', dur, 'cut', round(cut, 2))
