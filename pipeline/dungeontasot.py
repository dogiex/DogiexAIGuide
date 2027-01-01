"""Dungeonien tulotasot ja aika tasolle 60 (v4.45). timesim.py ei laske dungeonien tappoja, joten tämä lisää jokaisesta dungeonista 0,45 tasoa XP:tä
(sama kuin reitin XP-malli, engine.py / r3.py). Yksi luokka ja rotu kerrallaan:
  WOW_FACTION=Horde WOW_CLASS=WARLOCK WOW_RACES=Orc python3 dungeontasot.py RXP_KANSIO [RXP_KANSIO2 ...]
Tulostaa JSONin kansiota kohden: aika (min), taso 60 saavutettu, tulotasot ja dungeon-questit, jotka tulisivat vastaan alle vaatimustason."""
import sys, os, re, json
DIRS = [os.path.abspath(a) for a in sys.argv[1:]]; sys.argv = ['x']
import timesim as T
from r3 import QD
DXP = 0.45
FAC = os.environ.get('WOW_FACTION', 'Horde'); CLS = os.environ['WOW_CLASS'].capitalize(); RACE = os.environ['WOW_RACES'].split(',')[0]
def run(d):
    src, tok, _ = T.rxp_guide_src(d, CLS, RACE, FAC); steps = T.rxp_steps(src, tok)
    names = []; cur = None; lv = {}; late = []
    for s in steps:   # merkitään jokaisen dungeon-käynnin ensimmäinen "Mene dungeoniin" -askel
        for l in s['lines']:
            m = re.search(r'Dungeon: ([^|]+)\|r \(suositus', l)
            if m: cur = m.group(1)
        if cur and any('Mene dungeoniin' in l for l in s['lines']):
            s['lines'].append('.xp 0+%d >>x' % len(names)); names.append(cur); cur = None
    r = T.Run(18, 60); grind, accept = T.Run.grind_until, T.Run.accept
    def g(self, level, extra=0):
        if level: return grind(self, level, extra)
        lv.setdefault(names[extra], round(r.lvl(), 1))
        if r.L < 60: r.gain(DXP * T.xp_to_level(r.L), 'k')
    def a(self, x):
        rl = T.q(x, 'requiredLevel') or 1
        if x in QD and self.L < rl and self.reached is None: late.append([x, T.q(x, 'name'), rl, round(self.lvl(), 1)])
        return accept(self, x)
    T.Run.grind_until, T.Run.accept = g, a
    try: T.run_rxp(r, steps)
    finally: T.Run.grind_until, T.Run.accept = grind, accept
    return dict(aika=round((r.reached or r.t) / 60), taso60=bool(r.reached), tulotasot=lv, alle_vaatimuksen=late)
for d in DIRS: print(json.dumps(run(d), ensure_ascii=False))
