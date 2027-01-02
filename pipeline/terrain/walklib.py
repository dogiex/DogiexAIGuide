"""walk.so:n Python-rajapinta: far(manner, (pohjoinen, länsi), [(pohjoinen, länsi), ..], puoli, vihollisen kaupungit kalliimpia)"""
import ctypes,json,os,mmap
H=os.path.dirname(os.path.abspath(__file__)); L=ctypes.CDLL(H+'/walk.so'); L.w_new.restype=ctypes.c_void_p; V=ctypes.c_void_p; D=ctypes.c_double; I=ctypes.c_int
L.w_new.argtypes=[ctypes.c_uint32,I,I,D,D,D]+[V]*10+[I,I]; L.w_far.argtypes=[V,D,D,I,V,V,I,I]
_G={}; _K=[]
V=os.environ.get('VERKKO') or open(H+'/grid/oletus').read().strip()   # kulkuverkko: terrain/grid/<Twinmap-commit>/ (verkko.py); oletus = daily.sh:n valitsema
def world(m,sd):
    if m not in _G:
        i=json.load(open(H+'/grid/%s/%d.json'%(V,m))); P=[]
        for f in ('start','to','cost','px','py','tA','tH','cs','cn','ex'):
            fd=open(H+'/grid/%s/%d.%s'%(V,m,f),'rb'); sz=os.fstat(fd.fileno()).st_size
            if not sz: P.append(None); continue
            mm=mmap.mmap(fd.fileno(),0,flags=mmap.MAP_PRIVATE,prot=mmap.PROT_READ|mmap.PROT_WRITE); _K.append(mm); P.append(ctypes.addressof(ctypes.c_char.from_buffer(mm)))
        _G[m]=L.w_new(i['n'],i['GX'],i['GY'],i['cell'],i['x0'],i['y0'],*P,i['nex'],sd)
    return _G[m]
def far(m,a,bs,side='H',dear=False):
    """a, bs: (pohjoinen, länsi). Palauttaa maastojaardit (tai None)."""
    sd=0 if side=='A' else 1; n=len(bs); xy=(D*(2*n))(*[c for b in bs for c in b]); out=(D*n)()
    L.w_far(world(m,sd),a[0],a[1],n,xy,out,sd,int(dear)); return [None if v<0 else v for v in out]
