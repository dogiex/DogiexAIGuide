"""Kulkuverkon (Twinmap) valinta luokittain (käyttäjän päätökset 2.1.2027). Luokka = faction + luokka, esim. "Alliance Druid".
Jokaisella luokalla on oma verkkonsa (state.json verkot, työkansiossa verkot.json, jota runall*.sh lukee). Uusi verkko annetaan kaikille kokeeksi,
opas rakennetaan ja kootaan (out7/), ja kukin luokka arvioidaan erikseen julkaistua opasta vastaan. Luokka hyväksyy verkon, jos sen class- ja
dungeon-kattavuus ei laske, aika tasolle 60 (huonoin rotu) ei kasva yli RAJA % eikä verkon vaihdoista yhteensä yli RAJA_YHT % (verkko_kertyma, alku v4.51).
python3 verkko.py                arvio; poistumiskoodi 1 = jokin luokka hylkää verkon
python3 verkko.py --hylkaa       hylkäävät luokat takaisin nykyiseen verkkoonsa; tulostaa komennot, joilla vain ne lasketaan uudelleen. Jos kaikki hylkäävät
                                 tai verkkoja tulisi yli VERKKOJA, uutta verkkoa ei oteta käyttöön millekään luokalle (state.json verkko_hylatyt)
python3 verkko.py --kirjaa       arvio ja hyväksyttyjen luokkien verkot ja kertymä state.json:iin (tarkista.py --vie ajaa)
python3 verkko.py --alusta UUSI  daily.sh: kirjoittaa verkot.json:in (UUSI kaikille, jos eri kuin nykyinen) ja tulostaa tarvittavat verkot
python3 verkko.py --luokka FACTION LUOKKA   luokan verkko (runall*.sh)
Julkaistu opas: REPO (ympäristömuuttuja) tai /home/user/DogiexAIGuide."""
import json, os, re, subprocess, sys
W = '/home/claude/work7'; os.chdir(W)
RAJA, RAJA_YHT, VERKKOJA = 1.0, 2.0, 2
LUOKAT = [f + ' ' + c for f in ('Horde', 'Alliance') for c in ('Warrior', 'Paladin', 'Hunter', 'Rogue', 'Priest', 'Shaman', 'Mage', 'Warlock', 'Druid')]
st = json.load(open('state.json')); arg = sys.argv[1:]; paa = st['commits']['Twinmap']
nyk = {k: st.get('verkot', {}).get(k, paa) for k in LUOKAT}
def kirjoita(p, d, **kw): json.dump(d, open(p, 'w'), **kw)
def tallenna(): kirjoita('state.json', st, separators=(',', ':'))
if arg[:1] == ['--alusta']:
    v = nyk if arg[1] == paa else {k: arg[1] for k in LUOKAT}
    kirjoita('verkot.json', v, indent=1); print(*sorted(set(nyk.values()) | {arg[1]})); sys.exit(0)
nyt = json.load(open('verkot.json'))
if arg[:1] == ['--luokka']: print(nyt[arg[1] + ' ' + arg[2].capitalize()]); sys.exit(0)
la = json.load(open('lahteet.json')); uusi = la['Twinmap']
vaihtui = [k for k in LUOKAT if nyt[k] != nyk[k]]
if not vaihtui: print('Kulkuverkko ei vaihtunut'); sys.exit(0)
repo = os.environ.get('REPO', '/home/user/DogiexAIGuide') + '/addons'
if subprocess.run([sys.executable, 'tarkista.py', '--tiiviste', 'state.json', repo], stdout=subprocess.DEVNULL).returncode:
    print('VIRHE: %s ei ole state.json:n julkaistu opas, vertailua ei voi tehdä' % repo); sys.exit(2)
def aja(fac):
    env = dict(os.environ, VERKKO=uusi, WOW_FACTION=fac, **({'WOW_RACES': 'Human'} if fac == 'Alliance' else {}))
    env['TS_CLS'] = ','.join(k.split()[1] for k in vaihtui if k.startswith(fac))
    return subprocess.Popen([sys.executable, '-I', 'timesim.py', 'oppaat', repo + '/RXPGuides_DogiexAIGuide', W + '/out7/RXPGuides_DogiexAIGuide', '60', fac],
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, env=env)
P = {f: aja(f) for f in ('Horde', 'Alliance') if any(k.startswith(f) for k in vaihtui)}; muutos = {}   # factionit rinnakkain
for f, p in P.items():
    o = p.communicate()[0]
    for c, a, b in re.findall(r'^\w+\s+(\w+)\s+L60:\s+(\d+) ->\s+(\d+) min', o, re.M):
        k = f + ' ' + c; muutos[k] = max(muutos.get(k, -99), (int(b) / int(a) - 1) * 100)
r = subprocess.run([sys.executable, 'compare.py', 'state.json'], capture_output=True, text=True)
if r.returncode or set(vaihtui) - set(muutos): print('VIRHE: vertailu ei onnistunut: %s %s' % (sorted(set(vaihtui) - set(muutos)), r.stderr[-500:])); sys.exit(2)
heik = json.loads(r.stdout)['kattavuus_heikkeni']; kert = dict(st.get('verkko_kertyma', {})); syyt = {}
print('Kulkuverkko %s, aika tasolle 60 (luokan huonoin rotu):' % uusi[:7])
for k in vaihtui:
    v = muutos[k]; kert[k] = round(kert.get(k, 0) + v, 2); s = []; f, c = k.split()
    if v > RAJA: s.append('aika yli %g %%' % RAJA)
    if kert[k] > RAJA_YHT and v > 0: s.append('yhteensä %+.2f %%, yli %g %%' % (kert[k], RAJA_YHT))
    h = {x: y for x, y in heik.items() if x.startswith(('A_' if f == 'Alliance' else '') + c.upper() + '_')}
    if h: s.append('kattavuus heikkeni ' + json.dumps(h, ensure_ascii=False))
    if s: syyt[k] = s
    print(' %-17s %+.2f %%  %s' % (k, v, 'HYLKÄÄ: ' + '; '.join(s) if s else 'ok'))
tulos = {k: nyk[k] if k in syyt else nyt[k] for k in LUOKAT}
liikaa = len(set(tulos.values())) > VERKKOJA; kaikki = liikaa or uusi not in tulos.values()
if liikaa: print('Verkkoja tulisi yli %d: uutta verkkoa ei oteta käyttöön, käyttäjän päätettävä (raportoi)' % VERKKOJA)
if '--hylkaa' in arg and (syyt or liikaa):
    uudelleen = vaihtui if kaikki else list(syyt)
    kirjoita('verkot.json', nyk if kaikki else tulos, indent=1)
    if kaikki:
        st['verkko_hylatyt'] = sorted(set(st.get('verkko_hylatyt', [])) | {uusi}); tallenna()
        la['Twinmap'] = paa; kirjoita('lahteet.json', la); open('terrain/grid/oletus', 'w').write(paa)
        subprocess.run(['git', '-C', '/home/claude/ref/Twinmap', 'checkout', '-q', paa], check=True)
    print('Laske uudelleen ja kokoa opas (assemble7.py):')
    for f, sh in (('Horde', 'runall.sh'), ('Alliance', 'runall_ally.sh')):
        cs = [k.split()[1].upper() for k in uudelleen if k.startswith(f)]
        if cs: print(' CLS="%s" bash %s' % (' '.join(cs), sh))
    sys.exit(0)
if syyt or liikaa: print('Aja python3 verkko.py --hylkaa'); sys.exit(1)
if '--kirjaa' in arg: st['verkot'] = nyt; st['verkko_kertyma'] = kert; tallenna()
print('Verkko kelpaa')
