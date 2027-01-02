"""Kulkuverkon (Twinmap) vaihdon hyväksyntä (käyttäjän päätös 2.1.2027). Ajetaan, kun opas on rakennettu uudella verkolla ja koottu (out7/).
python3 verkko.py            arvio: uusi verkko kelpaa, jos class- ja dungeon-kattavuus ei laske, minkään luokan aika tasolle 60 ei kasva yli RAJA %
                             ja verkon vaihdot eivät pidennä sitä yhteensä yli RAJA_YHT % (state.json verkko_kertyma, alku v4.51). Poistumiskoodi 1 = hylkää
python3 verkko.py --kirjaa   sama, ja hyväksytyn vaihdon kertymä state.json:iin (tarkista.py --vie ajaa)
python3 verkko.py --hylkaa   merkitsee verkon hylätyksi (state.json verkko_hylatyt) ja palauttaa vanhan; sen jälkeen opas rakennetaan uudelleen
Julkaistu opas: REPO (ympäristömuuttuja) tai /home/user/DogiexAIGuide. Luokan muutos = sen huonoin rotu."""
import json, os, re, subprocess, sys
W = '/home/claude/work7'; TW = '/home/claude/ref/Twinmap'; os.chdir(W)
RAJA, RAJA_YHT = 1.0, 2.0
st = json.load(open('state.json')); la = json.load(open('lahteet.json'))
vanha, uusi = st['commits']['Twinmap'], la['Twinmap']
def tallenna(): json.dump(st, open('state.json', 'w'), separators=(',', ':'))
if vanha == uusi: print('Kulkuverkko ei vaihtunut'); sys.exit(0)
if '--hylkaa' in sys.argv:
    subprocess.run(['git', '-C', TW, 'checkout', '-q', vanha], check=True)
    subprocess.run(['bash', 'terrain/setup.sh', TW], check=True); subprocess.run([sys.executable, 'terrain/koe.py'], check=True)
    st['verkko_hylatyt'] = sorted(set(st.get('verkko_hylatyt', [])) | {uusi}); tallenna()
    la['Twinmap'] = vanha; json.dump(la, open('lahteet.json', 'w'))
    print('Hylätty %s, käytössä %s. Rakenna opas uudelleen (runall.sh, runall_ally.sh).' % (uusi[:7], vanha[:7])); sys.exit(0)
repo = os.environ.get('REPO', '/home/user/DogiexAIGuide') + '/addons'
if subprocess.run([sys.executable, 'tarkista.py', '--tiiviste', 'state.json', repo], stdout=subprocess.DEVNULL).returncode:
    print('VIRHE: %s ei ole state.json:n julkaistu opas, vertailua ei voi tehdä' % repo); sys.exit(1)
def aja(fac):
    env = dict(os.environ, WOW_FACTION=fac, **({'WOW_RACES': 'Human'} if fac == 'Alliance' else {})); env.pop('TS_CLS', None)
    return subprocess.Popen([sys.executable, '-I', 'timesim.py', 'oppaat', repo + '/RXPGuides_DogiexAIGuide', W + '/out7/RXPGuides_DogiexAIGuide', '60', fac],
                            stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, env=env)
P = {f: aja(f) for f in ('Horde', 'Alliance')}; muutos = {}; syyt = []   # factionit rinnakkain
for f, p in P.items():
    o = p.communicate()[0]
    for c, a, b in re.findall(r'^\w+\s+(\w+)\s+L60:\s+(\d+) ->\s+(\d+) min', o, re.M):
        k = f + ' ' + c; muutos[k] = max(muutos.get(k, -99), (int(b) / int(a) - 1) * 100)
    if p.returncode or sum(k.startswith(f) for k in muutos) != 9: syyt.append('aikavertailu ei onnistunut: ' + f)
kert = {k: round(st.get('verkko_kertyma', {}).get(k, 0) + v, 2) for k, v in muutos.items()}
for k, v in muutos.items():
    if v > RAJA: syyt.append('%s %+.2f %% (raja %g %%)' % (k, v, RAJA))
    if kert[k] > RAJA_YHT and v > 0: syyt.append('%s yhteensä %+.2f %% (raja %g %%)' % (k, kert[k], RAJA_YHT))
r = subprocess.run([sys.executable, 'compare.py', 'state.json'], capture_output=True, text=True)
h = json.loads(r.stdout)['kattavuus_heikkeni'] if not r.returncode else 'compare.py epäonnistui'
if h: syyt.append('kattavuus heikkeni: ' + json.dumps(h, ensure_ascii=False))
print('Kulkuverkko %s -> %s, aika tasolle 60: ' % (vanha[:7], uusi[:7]) + ', '.join('%s %+.2f %%' % x for x in sorted(muutos.items(), key=lambda x: -x[1])))
if syyt: print('VERKKO HYLÄTÄÄN:'); [print(' - ' + s) for s in syyt]; sys.exit(1)
if '--kirjaa' in sys.argv: st['verkko_kertyma'] = kert; tallenna()
print('Verkko kelpaa')
