# uso: prep.py dir pausa_idx   (dir con voz.mp3 y raw.json = lista de {text,start,end})
import json, sys, subprocess
d, pi = sys.argv[1], int(sys.argv[2])
ws = json.load(open(f'{d}/raw.json')); ws = [w for w in ws if w.get('type', 'word') == 'word']
cut = (ws[pi-1]['end'] + ws[pi]['start']) / 2
SP, PA = 1.1, (float(sys.argv[3]) if len(sys.argv) > 3 else 1.1)  # 3.er argumento opcional: segundos de pausa
def m(t): return t / SP if t < cut else t / SP + PA
out = [[w['text'], round(m(w['start']), 3), round(m(w['end']), 3)] for w in ws]
json.dump({'words': out, 'pause_idx': pi, 'cut': cut / SP}, open(f'{d}/words.json', 'w'), ensure_ascii=False)
af = (f"[0:a]atrim=0:{cut},asetpts=PTS-STARTPTS,atempo=1.1[a];[0:a]atrim={cut},asetpts=PTS-STARTPTS,atempo=1.1[b];"
      f"anullsrc=r=44100:cl=mono,atrim=0:{PA}[s];[a]aresample=44100,aformat=channel_layouts=mono[a2];[b]aresample=44100,aformat=channel_layouts=mono[b2];"
      f"[a2][s][b2]concat=n=3:v=0:a=1,loudnorm=I=-16:TP=-1.5[o]")
subprocess.run(['ffmpeg','-nostdin','-loglevel','error','-y','-i',f'{d}/voz.mp3','-filter_complex',af,'-map','[o]','-ar','44100',f'{d}/voz_final.wav'],check=True)
print(d, 'cut', round(cut/SP,3), 'end', out[-1][2])
