"""Julkaisun tarkistus: kaikki tarkistukset yhdellä komennolla. Poistumiskoodi 1 = älä julkaise.
python3 tarkista.py                               vain tarkistus
python3 tarkista.py --vie QUESTIEDB_COMMIT VERSIO  tarkistus ja sen jälkeen state.json:n päivitys (compare.py --update) sekä
                                                   tarkistetun oppaan tiiviste, jota release.yml vaatii
--kattavuus "PERUSTE"   hyväksyy class- tai dungeon-kattavuuden laskun, kun jokaiselle riville on peruste datassa (peruste myös RELEASE_NOTES.md:hen)
python3 tarkista.py --tiiviste STATE.json ADDONS_KANSIO   release.yml: vastaako addons/ tarkistettua opasta"""
import sys, os, json, glob, hashlib, subprocess, re
AD = ('RXPGuides_DogiexAIGuide', 'Guidelime_DogiexAIGuide')
def tiiviste(root):
    h = hashlib.sha256()
    for a in AD:
        for d, ds, fs in os.walk(os.path.join(root, a)):
            ds.sort()
            for f in sorted(fs):
                p = os.path.join(d, f); h.update(os.path.relpath(p, root).encode() + b'\0' + hashlib.sha256(open(p, 'rb').read()).digest())
    return h.hexdigest()
arg = sys.argv[1:]
if arg[:1] == ['--tiiviste']:
    ok = json.load(open(arg[1])).get('tarkistettu') == tiiviste(arg[2])
    print('Opas on tarkistettu' if ok else 'VIRHE: addons/ ei vastaa tarkista.py:n hyväksymää opasta'); sys.exit(not ok)
W = '/home/claude/work7'; os.chdir(W); virheet = []
def aja(*c):
    r = subprocess.run([sys.executable, *c], capture_output=True, text=True); return r.returncode, r.stdout + r.stderr[-1500:], r.stdout
# 1. kaikki osat laskettu eikä yksikään kaatunut
for sh, P, L in (('runall.sh', 'parts', 'logs'), ('runall_ally.sh', 'parts_alliance', 'logs_alliance')):
    t = open(sh).read(); tab = lambda n: dict(re.findall(r'\[(\w+)\]=([\w,]+)', re.search(r'declare -A %s=\((.*?)\)' % n, t).group(1)))
    R, S = tab('R'), tab('S')
    for c, rs in R.items():
        for f in ['%s_glmain' % c] + ['%s_glstart_%s' % (c, z) for z, zr in S.items() if set(zr.split(',')) & set(rs.split(','))]:
            if not os.path.exists('%s/%s.json' % (P, f)): virheet.append('osa puuttuu: %s/%s' % (P, f))
    if os.path.exists(L + '/VIRHEET'): virheet.append('laskenta kaatui: ' + open(L + '/VIRHEET').read().strip().replace('\n', ', '))
# 2. taso 60 ja kattavuus
k, o, so = aja('compare.py', 'state.json')
if k: virheet.append('compare.py: ' + o)
else:
    d = json.loads(so)
    if d['alle60']: virheet.append('alle tason 60: %s' % d['alle60'])
    if d['kattavuus_heikkeni']:
        s = json.dumps(d['kattavuus_heikkeni'], ensure_ascii=False)
        if '--kattavuus' in arg: print('Kattavuus heikkeni, hyväksytty (%s): %s' % (arg[arg.index('--kattavuus') + 1], s))
        else: virheet.append('kattavuus heikkeni: ' + s)
# 3. syntaksi, Lua ja versiot
for c in ('validate7.py', 'luatest.py'):
    k, o, _ = aja(c); print(o.strip().split('\n')[-1] if c == 'luatest.py' else o.strip())
    if k: virheet.append(c + ' ei mennyt läpi')
k, o, _ = aja('verkko.py'); print(o.strip())   # uusi kulkuverkko vain, jos opas ei heikkene (käyttäjän päätös 2.1.2027)
if k: virheet.append('uusi kulkuverkko ei kelpaa: python3 verkko.py --hylkaa ja rakenna uudelleen')
ver = [re.search(r'^## Version: *(\S+)', open('out7/%s/%s.toc' % (a, a), encoding='utf-8').read(), re.M).group(1) for a in AD]
for a in AD:
    f = 'out7/%s/LUEMINUT.txt' % a
    if not os.path.exists(f): virheet.append('puuttuu: ' + f)
    elif '(v%s)' % ver[0] not in open(f, encoding='utf-8').read(): virheet.append('LUEMINUT: versio ei ole v%s (%s)' % (ver[0], a))
if ver[0] != ver[1] or ('--vie' in arg and arg[arg.index('--vie') + 2] != ver[0]): virheet.append('versiot eivät täsmää: %s' % ver)
if virheet: print('\nEI SAA JULKAISTA:'); [print(' - ' + v[:3000]) for v in virheet]; sys.exit(1)
if '--vie' in arg:
    k, o, _ = aja('verkko.py', '--kirjaa')   # ennen compare.py:tä, joka vaihtaa state.json:n Twinmap-commitin
    if k: print('VIRHE: verkko.py --kirjaa\n' + o); sys.exit(1)
    i = arg.index('--vie'); k, o, _ = aja('compare.py', 'state.json', '--update', arg[i + 1], arg[i + 2])
    if k: print('VIRHE: compare.py --update\n' + o); sys.exit(1)
    st = json.load(open('state.json')); st['tarkistettu'] = tiiviste('out7'); json.dump(st, open('state.json', 'w'), separators=(',', ':'))
print('Tarkistus ok: v%s' % ver[0])
