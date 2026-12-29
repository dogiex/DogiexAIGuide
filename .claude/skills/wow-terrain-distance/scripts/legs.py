"""Poimii RestedXP-addonkansion kävelysiirtymät timesim.py:n simulaatiolla JSONiksi.
python3 legs.py ADDONKANSIO Horde|Alliance LUOKKA ROTU ULOS.json [TIMESIM_KANSIO]
Vaatii pipeline/README.md:n vaiheet 1-2 (/home/claude/work7, ref, work/db)."""
import sys, os, json, math
addon, fac, cls, race, out = sys.argv[1:6]
addon, out = os.path.abspath(addon), os.path.abspath(out)
os.environ.update(WOW_FACTION=fac, WOW_RACES='Human' if fac == 'Alliance' else 'Orc')
sys.path.insert(0, sys.argv[6] if len(sys.argv) > 6 else '/home/claude/work7')
import timesim as T
legs = []
class Run(T.Run):
    def move(s, p):
        a = s.pos
        if p and a and a[0] == p[0] and s.reached is None and math.dist(a[1:], p[1:]) > 30:
            legs.append([a[0], a[2], a[1], p[2], p[1], s.L])   # manner, pohjoinen, länsi -> pohjoinen, länsi, taso
        super().move(p)
r = Run(18, 60)
text, tok, n = T.rxp_guide_src(addon, cls, race, fac)
if not n: sys.exit('Ei lukuja: %s %s %s' % (fac, cls, race))
T.run_rxp(r, T.rxp_steps(text, tok))
json.dump(dict(legs=legs, juoksu=r.parts['juoksu'] / 60, aika=(r.reached or r.t) / 60, side=fac[0]), open(out, 'w'))
print(fac, race, cls, 'siirtymiä', len(legs), 'juoksu %.0f min, aika %.0f min' % (r.parts['juoksu'] / 60, (r.reached or r.t) / 60))
