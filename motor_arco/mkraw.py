# mkraw.py dir "texto" "starts..." last_end  -> raw.json (end = siguiente start - 0.04)
import json, sys
d, txt, st, le = sys.argv[1], sys.argv[2], [float(x) for x in sys.argv[3].split()], float(sys.argv[4])
ws = txt.split()
assert len(ws) == len(st), (len(ws), len(st))
out = [{'text': w, 'start': s, 'end': (st[i+1] - 0.04 if i+1 < len(st) else le)} for i, (w, s) in enumerate(zip(ws, st))]
json.dump(out, open(f'{d}/raw.json', 'w'), ensure_ascii=False)
