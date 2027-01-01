"""Tarkistaa valmiista RestedXP-oppaista, että dungeon-askeleen .complete-kohteen voi saada juuri siitä dungeonista (v4.45).
Ajo: WOW_FACTION=Horde|Alliance python3 dungeonkohteet.py RXP-KANSIO   Tulostaa kohteet, joiden kaikki lähteet ovat muissa dungeoneissa tai ulkomaailmassa (v4.47; alue, jota kartoilla ei ole, ohitetaan: Blackrock Mountain 10074)."""
import sys,re,glob,os,collections
from r3 import *
A=os.environ.get('WOW_FACTION')=='Alliance'; bad=collections.defaultdict(set); k=0
names={v[1]:z for z,v in DUNG.items()}
for f in sorted(glob.glob(sys.argv[1]+'/Guide_*.lua')):
    b=os.path.basename(f)[6:-4]
    if b.startswith('Alliance_')!=A: continue
    for st in re.split(r'\nstep\n',open(f).read()):
        m=re.search(r'Mene dungeoniin: ([^|]+)\|r',st)
        if not m: continue
        d=names.get(m.group(1))
        if d is None: bad['TUNTEMATON '+m.group(1)].add(b); continue
        if d==796 and 'siipi: ' not in st: bad['Scarlet Monastery ilman siipeä (r3out.py SM_W)'].add(b)   # v4.46
        for x,i in re.findall(r'\.complete (\d+),(\d+)',st):
            x=int(x); i=int(i); obs=objectives(x)
            if x not in Q or i<1 or i>len(obs): continue
            k+=1; z=set()
            for kind,e in obj_sources(obs[i-1]): z|=set(spawns_of(kind,e))
            if z and d not in z and any(y in DUNG or y in TB_ for y in z): bad['%d,%d %s: %s, lähde %s'%(x,i,q(x,'name'),m.group(1),', '.join(sorted(DUNG[y][1] if y in DUNG else 'alue %d'%y for y in z)))].add(b)
print('dungeon-kohteita',k,'väärässä dungeonissa',len(bad))
for a,c in sorted(bad.items()): print(' ',a,'|',', '.join(sorted(c)))
