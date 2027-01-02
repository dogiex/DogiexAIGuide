"""v4.40: maastomatkat (kulkuverkko, C-haku walklib). near = järjestyshaku (moni kerralla), d = yksittäinen matka, joka kiertää vihollisen kaupungit.
Matka lasketaan aina pienemmästä pisteestä suurempaan, joten tulos ei riipu laskentajärjestyksestä. Yksikkö: maastojaardit / 1,2 (WS=7/1,2)."""
import math,os,sys,atexit
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)),'terrain'))
import walklib
SIDE='A' if os.environ.get('WOW_FACTION')=='Alliance' else 'H'
FAR={}; ONE={}; END={}; BAD=[0]
CUR=set()   # tämän käynnin pisteet: vain niiden väleihin FAR, jotta tulos ei riipu välimuistin sisällöstä
def _k(p): return (p[0],round(p[1]),round(p[2]))
def _one(a,b):
    if a>b: a,b=b,a
    v=ONE.get((a,b))
    if v is None:
        v=walklib.far(a[0],(a[2],a[1]),[(b[2],b[1])],SIDE,True)[0]
        if v is None: v=math.hypot(a[1]-b[1],a[2]-b[2])*1.5; BAD[0]+=1   # ei reittiä: arvio
        ONE[(a,b)]=v
    return v
def _fill(D,a,bs):
    bs=[b for b in bs if (a,b) not in D]
    if bs:
        # yksi kohde kahdesti: w_far käyttäisi yhdelle kohteelle A*:a, jonka yhtä halpa reitti voi olla eri pituinen kuin Dijkstran, ja tulos riippuisi välimuistista
        for b,v in zip(bs,walklib.far(a[0],(a[2],a[1]),[(b[2],b[1]) for b in (bs if len(bs)>1 else bs*2)],SIDE)): D[(a,b)]=_one(a,b) if v is None else v
def prefetch(pts,ends=()):
    """pts: käynnin pisteet keskenään; ends: edellinen ja seuraava kohta, yksi haku kummastakin (END[(pää, piste)])"""
    U={}; CUR.clear()
    for p in pts:
        if p is not None: U.setdefault(p[0],set()).add(_k(p)); CUR.add(_k(p))
    for m,ks in U.items():
        ks=sorted(ks)
        for i,a in enumerate(ks): _fill(FAR,a,ks[i+1:])
        for e in ends:
            if e is not None and e[0]==m: _fill(END,_k(e),[k for k in ks if k!=_k(e)])
def endd(e,p):
    a,b=_k(e),_k(p)
    if a==b: return 0.0
    v=END.get((a,b)); return (_one(a,b) if v is None else v)/1.2
def yards(p1,p2,far=False):
    a,b=_k(p1),_k(p2)
    if a==b: return math.hypot(p1[1]-p2[1],p1[2]-p2[2])
    v=FAR.get((a,b) if a<b else (b,a)) if far and a in CUR and b in CUR else None
    return _one(a,b) if v is None else v
def near(a,b): return yards(a,b,True)/1.2
def d(a,b): return yards(a,b)/1.2
# saman mantereen laiva- ja zeppeliiniyhteydet (Twinmap transit.ts: hinta = odotus + matka, 7 yd/s), vain matkaohjeen tekstiä varten
VIA=[('H',0,(-12407,212),(2063,235),1984,"zeppeliinillä Grom'golista Undercityn edustalle"),('H',0,(2063,235),(-12407,212),1837,"zeppeliinillä Undercityn edustalta Grom'goliin"),
     ('A',0,(-3721,-577),(-1087,-553),2696,'laivalla Menethil Harborista Southshoreen'),('A',0,(-1087,-553),(-3721,-577),3270,'laivalla Southshoresta Menethil Harboriin'),
     ('A',1,(8545,1023),(6587,768),1836,"laivalla Rut'theran Villagesta Auberdineen"),('A',1,(6587,768),(8545,1023),1750,"laivalla Auberdinesta Rut'theran Villageen")]
def via(p1,p2):
    """mitä yhteyttä lyhin reitti käyttää (teksti) tai None"""
    y=yards(p1,p2)
    for s_,m,a,b,c,tx in VIA:
        if s_==SIDE and m==p1[0]==p2[0] and yards(p1,(m,a[1],a[0]))+c+yards((m,b[1],b[0]),p2)<=y*1.03+50: return tx
# välimuisti luokkien kesken (arvot riippuvat vain pisteistä, puolesta ja kulkuverkosta)
import pickle,glob
_C=os.path.join(os.path.dirname(os.path.abspath(__file__)),'terrain','cache',walklib.V); os.makedirs(_C,exist_ok=True); _T=(FAR,ONE,END); _N0=0
if _C:
    for f_ in glob.glob(_C+'/%s_*.pkl'%SIDE):
        for d_,x_ in zip(_T,pickle.load(open(f_,'rb'))): d_.update(x_)
    _N0=[set(d_) for d_ in _T]
def _save():
    if _C:
        new=[{k:v for k,v in d_.items() if k not in o_} for d_,o_ in zip(_T,_N0)]
        if any(new): f=_C+'/%s_%d.pkl'%(SIDE,os.getpid()); pickle.dump(new,open(f+'.t','wb')); os.rename(f+'.t',f)
    print('TERR far',len(FAR),'one',len(ONE),'end',len(END),'ilman reittiä',BAD[0],file=sys.stderr)
atexit.register(_save)
