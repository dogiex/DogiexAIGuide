"""Kulkuverkon koe Twinmap-päivityksen jälkeen (daily.sh): 40 tunnettua matkaa (koe.json). Virhe, jos reitti puuttuu,
yhteismatka muuttuu yli 5 % tai yksittäinen matka yli kaksinkertaistuu tai puolittuu. python3 koe.py [--uusi] (--uusi tallentaa nykyiset matkat)"""
import json, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); import walklib
F = H + '/koe.json'; K = json.load(open(F))
now = [walklib.far(m, (a, b), [(c, d)], s, True)[0] for s, m, a, b, c, d, _ in K]
if '--uusi' in sys.argv: json.dump([k[:6] + [round(v)] for k, v in zip(K, now)], open(F, 'w')); print('koe.json tallennettu'); sys.exit()
bad = [k for k, v in zip(K, now) if v is None or not .5 < v / k[6] < 2]
r = sum(v or 0 for v in now) / sum(k[6] for k in K)
print('Kulkuverkon koe: yhteismatka %.3f x tallennettu, poikkeavia %d' % (r, len(bad))); sys.exit(bool(bad) or abs(r - 1) > .05)
