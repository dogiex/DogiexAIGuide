import json, re, os
D='/home/claude/work/db'
def load(n):
    j=json.load(open(f'{D}/{n}.json'))
    return j['keys'], {int(k):v for k,v in j['entities'].items()}
QK,Q=load('Quest'); NK,N=load('Npc'); OK,O=load('Object'); IK,I=load('Item')
# Esiquestikorjaukset, joissa peli on todettu QuestieDB:stä poikkeavaksi (pelaajan havainto + Foreverin jäljitysdata).
# Call to Arms 677 tulee Drum Felille vasta, kun The Hammer May Fall 676 on palautettu (issue #6); QuestieDB poistaa
# esiquestin Era-korjauksella (#1162), mutta foreverQuestRelationTraces.lua: "turning it in led straight to 677 (handoff, absence)".
PREFIX={677:{'preQuestSingle':[676]}}
for _id,_f in PREFIX.items():
    for _k,_v in _f.items():
        _r=Q[_id]; _i=QK[_k]
        if isinstance(_r,list):
            _r.extend([None]*(_i-len(_r))); _r[_i-1]=_v
        else: _r[str(_i)]=_v
# Pudotuskorjaukset {esine: poistettavat NPC:t}: Plagued Flesh Sample 13174 (quest 5212) kerätään Stratholmesta (questin teksti), mutta QuestieDB 406706f
# antoi datan pudottajalle Toumani Dabati 250942 sijainnin Wetlandsissa, ja reitti kävi siellä. Poista rivi, kun QuestieDB korjaa datan.
# Bloodvenom Essence 20614 (Warlock, The Wrong Stuff 8421): Vile Moonwell Ooze 260975 on taso 61 (QuestieDB 436a077), mutta saman esineen saa Tainted Oozesta (51-52).
# r3.py eff ajoittaa ketjun korkeimman pudottajan mukaan, joten Alliancen kierros siirtyi tasolta 53 tasolle 59 ja karsinta peruuntui.
DROPFIX={13174:{250942},20614:{260975}}
for _id,_bad in DROPFIX.items():
    _r=I[_id]; _i=IK['npcDrops']; _k=_i-1 if isinstance(_r,list) else str(_i)
    _r[_k]=[x for x in _r[_k] if x not in _bad]
def g(row,keys,name):
    i=keys[name]
    if isinstance(row,list): return row[i-1] if i-1<len(row) else None
    return row.get(str(i))
def q(id,name): return g(Q[id],QK,name)
def n(id,name): return g(N[id],NK,name)
def o(id,name): return g(O[id],OK,name)
def it(id,name): return g(I[id],IK,name)
def lst(x,idx):
    """get 1-based idx from list-or-dict"""
    if x is None: return None
    if isinstance(x,list): return x[idx-1] if idx-1<len(x) else None
    return x.get(str(idx))
def aslist(x):
    if x is None: return []
    if isinstance(x,(int,float)): return [x]
    if isinstance(x,list): return x
    return [x[k] for k in sorted(x,key=lambda s:int(s))]
