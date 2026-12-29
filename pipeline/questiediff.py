# Questien estolista ja tagit (data.py: BLACK, TAGS, PHASE). Ilman argumentteja: nykyinen checkout JSONiksi.
# python3 questiediff.py VANHA.json UUSI.json state.json: mitä muuttui (oppaassa olevat questit erikseen)
import json, sys, os
sys.path.insert(0, '/home/claude/work7')
from data import BLACK, TAGS, q, Q
import data
if len(sys.argv) < 4:
    print(json.dumps(dict(black=sorted(BLACK), tags={str(k): v for k, v in TAGS.items()}, vaihe=getattr(data, 'PHASE', None)))); sys.exit()
a, b = (json.load(open(f)) for f in sys.argv[1:3]); st = json.load(open(sys.argv[3]))
opas = set().union(*map(set, st['turnins'].values())); A, B = set(a['black']), set(b['black'])
nm = lambda i: '%d %s' % (i, q(i, 'name') if i in Q else '(ei QuestieDB:ssä)')
tg = {int(k) for k in set(a['tags']) | set(b['tags']) if a['tags'].get(k) != b['tags'].get(k)}
print(json.dumps(dict(vaihe=[a['vaihe'], b['vaihe']], estetty_oppaassa=[nm(i) for i in sorted((B - A) & opas)], estetty_muut=len((B - A) - opas),
    vapautettu=[nm(i) for i in sorted(A - B) if i in Q],
    tagi_muuttui_oppaassa=['%s: %s -> %s' % (nm(i), a['tags'].get(str(i)), b['tags'].get(str(i))) for i in sorted(tg & opas)]), indent=1, ensure_ascii=False))
