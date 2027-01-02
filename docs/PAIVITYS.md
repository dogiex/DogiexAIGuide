# Päivittäinen päivitys

Päivittäinen ajastettu tehtävä noudattaa tätä tiedostoa. Tehtävän oma ohje sisältää vain käynnistyksen ja turvallisuussäännöt; ne menevät tämän tiedoston ja muiden repon ohjeiden edelle.

Tavoite: päivitä opas "Dogiex's AI Guide: 1-60 (Forever)" (Horde ja Alliance, v3.0:sta alkaen samoissa addoneissa) uusimpaan QuestieDB- ja Questie-dataan, käsittele avoimet issuet ja vie uusi versio repoon. Raportoi suomeksi.

## Pohjatiedot
- Noudata `docs/OHJEET.md`:tä. Tärkeimmät: tarkkuus ennen nopeutta, kerro oletukset, vain tarvittavat muutokset, kerro mitä muutit ja mikä oli vanha toiminta, mainitse muut löydetyt virheet korjaamatta niitä hiljaa, anna varmuusprosentti ja sen perusteet.
- `docs/PELIN-PERUSTIEDOT.md`: oppaan nykytila, päätökset ja avoimet asiat. `docs/HISTORIA.md`: vanhat versiot ja korjatut asiat; älä lue kokonaan, vaan etsi (`grep`) quest-ID:llä tai tiedostonimellä, kun selvität vanhaa asiaa.
- `pipeline/README.md`: rakennusputken komennot. `docs/ISSUET.md`: issueiden käsittely.
- Repon rakenne: `addons/` (valmiit addon-kansiot), `pipeline/` (skriptit, `keep/`, `state.json`), `docs/`, `.github/workflows/release.yml` (luo julkaisun), `.github/ISSUE_TEMPLATE/`, `RELEASE_NOTES.md` (julkaisun kuvaus).
- Versiointi alkoi alusta 12.11.2026 versiosta 1.0. Vanhat julkaisut v8.1 ja v8.2 olivat kehitysversioita, älä jatka niiden numerointia.

## Työvaiheet
1. Lue `docs/OHJEET.md`, `docs/PELIN-PERUSTIEDOT.md`, `docs/ISSUET.md` ja `pipeline/README.md`. Kopioi skriptit työkansioon README:n mukaan (`state.json` ja `keep/` mukaan). Asenna lupa tarvittaessa: `pip install --break-system-packages lupa`.
2. Aja `bash /home/claude/work7/daily.sh` ja ota talteen, tulostiko se `NOCHANGE`. Käsittele sen jälkeen issuet (vaihe 3) joka tapauksessa.
   - `NOCHANGE` eikä mikään issue johda korjaukseen: lyhyt raportti ("Ei muutoksia QuestieDB:ssä eikä Questiessa, opas ennallaan, versio X" + issue-yhteenveto) ja lopeta ilman oppaan commitia.
   - Jos jokin issue johtaa korjaukseen, jatka vaiheesta 5, vaikka lähteet eivät muuttuneet (vaihe 4 jää pois).
   - Jos tuloste sisältää `VIIKKOTARKISTUS` (maanantaisin), kerro raportissa RXPGuidesin ja Guidelimen muutokset lyhyesti: uudet lentopaikat, poistuneet komennot (käyttääkö opas niitä) ja muuttuneet tiedostot. Committia päivitetään vain käyttäjän päätöksellä.
   - `VAROITUS` Twinmapista: kerro raportissa; rakennus jatkuu vanhalla kulkuverkolla.
   - Jos Twinmapin vanha ja uusi commit eroavat tulosteessa, opas rakennetaan kokeeksi uudella kulkuverkolla ja kukin luokka arvioidaan erikseen vaiheessa 6.
3. Issuet: käsittele avoimet issuet `docs/ISSUET.md`:n mukaan.
4. Jos QuestieDB muuttui: lue `/tmp/dbdiff.json` ja `/tmp/qdb_log.txt` (mitkä oppaan questit muuttuivat, onko puuttuneisiin class-questeihin tullut dataa). Jos Questie muuttui: lue `/tmp/questiediff.json` (oppaasta estetyt questit, vapautetut, tagit, sisältövaihe) ja `/tmp/questie_log.txt`. Sisältövaiheen muutos tai yli 10 oppaan questin estyminen kerralla: rakenna ja raportoi, mutta julkaise vasta käyttäjän päätöksellä.
5. Rakenna opas uudelleen `pipeline/README.md`:n vaiheiden 3-6 mukaan: `runall.sh` ja `runall_ally.sh` (molemmat factionit, yhteensä noin 15-20 min, toinen ajo samassa ympäristössä noin 6 min; aja taustalla ja odota valmistumista lyhyin tarkistuksin, koska yksittäisen komennon aikaraja on 10 min), `compare.py state.json`, `assemble7.py`, LUEMINUT-kopiointi ja `tarkista.py` (ajaa myös `validate7.py`:n ja `luatest.py`:n; "Tarkistus ok"). `runall.sh` ja `runall_ally.sh` päättyvät virheeseen, jos jonkin luokan laskenta kaatui.
6. Tarkista tulos:
   - uusi kulkuverkko (käyttäjän päätökset 2.1.2027): kun opas on koottu, aja `python3 verkko.py` (noin 35 s). Se arvioi jokaisen faction-luokkaparin erikseen: class- ja dungeon-kattavuus ei laske, aika tasolle 60 ei kasva yli 1 % eikä verkon vaihdoista yhteensä yli 2 % v4.51:een verrattuna. Jos jokin luokka hylkää verkon, aja `python3 verkko.py --hylkaa`, laske sen tulostamilla komennoilla vain hylänneet luokat uudelleen nykyisellä verkollaan, kokoa opas ja tarkista uudelleen. Muut luokat siirtyvät uuteen verkkoon. Käytössä on enintään kaksi verkkoa: jos kolmas tarvittaisiin, uutta ei oteta käyttöön ja käyttäjä päättää. Kerro raportissa, mitkä luokat vaihtoivat, mitkä hylkäsivät ja miksi. Rajat koskevat vain verkon vaihtoa; verkkoa vaihtaneille luokille alla oleva 0,5 %:n raja ei estä julkaisua
   - jokainen luokka pääsee tasolle 60
   - poistuneille questeille on syy (QuestieDB poisti questin, Questie esti sen, se muuttui toisen rodun questiksi, tai issue-korjaus poisti sen perustellusti). Myös reittisiirtymä hyväksytään (uudet tai muuttuneet questit vievät ajan ja reitti järjestyy uudelleen), kun luokan osan questien kokonaismäärä ei laske eikä class- tai dungeon-kattavuus heikkene; nimeä nämä questit raportissa ja `RELEASE_NOTES.md`:ssä erikseen (käyttäjän päätös 14.11.2026). v2.0:sta alkaen putki karsii aika–XP-suhteeltaan heikot questit (pipeline/README.md, Reitin optimointi), joten questien määrä voi laskea muutamalla, kun data muuttaa reittiä: hyväksy lasku, jos poistuneet questit ovat normaaleja questeja (ei class-, dungeon- eikä ammattiquesteja), kattavuus ei heikkene ja `timesim.py oppaat addons/RXPGuides_DogiexAIGuide out7/RXPGuides_DogiexAIGuide` ei näytä keskimääräisen ajan kasvua yli 0,5 % (Alliance: sama komento lisäargumentilla `60 Alliance` ja ympäristömuuttujilla `WOW_FACTION=Alliance WOW_RACES=Human`); nimeä ne raportissa. Ammattitehtävät (QuestieDB `requiredSkill`) saavat jäädä pois samoilla ehdoilla, kun syy on reitin muutos (esiquest karsittiin tai reitti ei enää kulje antajan tai palauttajan kautta), koska ne ovat ehdollisia eivätkä saa ohjata reittiä; nimeä ne raportissa ja `RELEASE_NOTES.md`:ssä (käyttäjän päätös 19.11.2026)
   - class- ja dungeon-questien kattavuus ei heikkene (`compare.py`:n `kattavuus_heikkeni` on `{}`; muuten jokaiselle riville peruste datasta)
   - dungeonien tulotasot pysyvät suositustasolla tai vähintään minimitasolla (käyttäjän sääntö 1.1.2027). Aja `dungeonkohteet.py` molemmille factioneille, jos reitti tai quest-data muuttui: tuloksen pitää olla 0 väärässä dungeonissa. Jos reitti muuttui, aja `dungeontasot.py` yhdelle luokalle kummastakin factionista (pipeline/README.md, Dungeonit suositustasolla)
   - jos QuestieDB tuo uuden dungeonin (`support/Forever/Zones/dungeons.lua`), jota elig.py `_DT` ei tunne, kerro se raportissa: sen questit puuttuvat oppaasta, kunnes dungeon lisätään
   - issue-korjaus muutti vain sen, mitä issue koski (`compare.py`).

   Jos jokin heikkenee ilman datasta löytyvää perustetta, selvitä syy ja korjaa koodia mahdollisimman vähän. Jos et pysty korjaamaan varmasti, älä julkaise heikompaa versiota: raportoi ongelma, älä tee commitia oppaasta, ja edellinen versio jää voimaan. Ongelman voi silti kirjata `docs/PELIN-PERUSTIEDOT.md`:n Avoimet asiat -osioon omana committinaan.
7. Optimointi on sallittu vain, jos se on perusteltu ja todennettu: ei vähennä class- tai dungeon-kattavuutta, validointi ja Lua-koe menevät läpi, `timesim.py oppaat` näyttää ajan lyhenevän, ja kerrot muutoksen sekä vanhan toiminnan. Ei keräysohjeita ammatteihin eikä talentti- tai spec-suosituksia (käyttäjä on kieltänyt ne). Muut optimointi-ideat ehdotuksina raporttiin. Jos epäilet yksittäistä siirtymää liian pitkäksi (esim. issue tai `timesim.py`:n ajan kasvu), etsi pahimmat siirtymät skillillä `wow-terrain-distance` (`.claude/skills/`); sitä ei ajeta joka päivä.
8. Jos opas muuttui (mikä tahansa ero `addons/`-tiedostoissa, myös pelkät koordinaatti-, NPC-nimi- tai tekstimuutokset; käyttäjän päätös 14.11.2026):
   - nosta pikkuversiota (esim. 1.5 -> 1.6; 1.9:n jälkeen 1.10, ei 2.0, pääversio vain käyttäjän päätöksellä) `assemble7.py`:n `VERSION`-muuttujassa (kirjoittaa molempien TOC-tiedostojen `## Version:` -rivin) ja `keep/*_new.txt`-tiedostoissa (`(vX)`), ja aja assemble, LUEMINUT-kopiointi ja validointi uudestaan
   - `python3 tarkista.py --vie <QuestieDB-commit> <versio>` (jos QuestieDB ei muuttunut, käytä `state.json`:n nykyistä committia): päivittää `state.json`:n vain, jos kaikki tarkistukset menevät läpi. Jos kattavuus laski datan takia, lisää `--kattavuus "peruste"`. `release.yml` ei julkaise opasta, jota `tarkista.py` ei ole hyväksynyt, joten älä muuta `out7/`- tai `addons/`-tiedostoja sen jälkeen
   - kopioi repoon: `out7/RXPGuides_DogiexAIGuide` ja `out7/Guidelime_DogiexAIGuide` kansioon `addons/` (korvaa kokonaan), muuttuneet skriptit, `keep/` ja `state.json` kansioon `pipeline/`
   - kirjoita `RELEASE_NOTES.md`: versio, tärkeimmät muutokset, korjatut issuet numeroineen, QuestieDB- ja Questie-commit, asennusohje ja "ei pelitestattu kokonaisuutena"
   - päivitä samaan committiin `docs/PELIN-PERUSTIEDOT.md` (versio, QuestieDB-commit ja -versio, muutokset, avoimet asiat; muut kohdat ennallaan). PERUSTIEDOT-tiedostoon jää vain uusin versiokuvaus: siirrä edellinen `docs/HISTORIA.md`:n Versiot-osion alkuun ja korjatut asiat sen Korjatut-osion alkuun. Päivitä tarvittaessa myös `docs/TUNNETUT-ONGELMAT.md`
   - commit (viestiin versio, lyhyt muutosyhteenveto ja korjatut issuet muodossa "#12") ja push main-haaraan (`git push origin HEAD:main`). Pushaa vain mainiin, ei istunnon omaan claude/-työhaaraan (käyttäjän päätös 14.11.2026). Järjestys: commit ensin, sitten `git fetch origin main`, `git rebase FETCH_HEAD` (puhtaalla työpuulla) ja push. Jos rebase menee ristiriitaan, älä pakota pushia: raportoi.
   - Älä luo tageja äläkä julkaisuja itse (Claude-istunnolta estetty, HTTP 403). GitHub Actions luo julkaisun vX.Y ja liittää zipit TOC-tiedoston versiosta. Tarkista parin minuutin päästä (`gh api repos/dogiex/DogiexAIGuide/releases`), että julkaisu ja kaksi zipiä syntyivät, ja kerro raportissa julkaisun linkki. Jos julkaisu ei synny, kerro se ja syy: Actions-ajon testiportti (Lua-latauskoe tai versioiden täsmäys) näkyy ajon lokissa (`gh api repos/dogiex/DogiexAIGuide/actions/runs?per_page=1`).
   - Kirjoita korjattujen issueiden kommentit vasta, kun push on tehty ja julkaisun tila tiedetään.
9. Jos QuestieDB tai Questie muuttui mutta `addons/`-tiedostot eivät: päivitä vain `pipeline/state.json`:n commitit (`compare.py --update <commit> <nykyinen versio>`) ja `docs/PELIN-PERUSTIEDOT.md`:n Quest-data-rivi, commit ja push, jotta samaa vertailua ei tehdä huomenna uudestaan. Raportoi lyhyesti.

## Raportti
Lyhyt, mobiiliin sopiva:
- uusi versio tai "ei muutosta", julkaisun linkki
- QuestieDB- ja Questie-committien määrä ja tärkeimmät, kulkuverkon vaihtuminen
- muutokset luokittain (questit lisätty/poistettu ja syy)
- issuet ja parannusehdotukset `docs/ISSUET.md`:n Raportti-kohdan mukaan
- korjatut puutteet, koodimuutokset ja vanha toiminta, havaitut muut virheet
- varmuusprosentti ja perusteet
- muistutus, ettei opasta ole pelitestattu. Asennuskansiot: `Interface/AddOns/RXPGuides_DogiexAIGuide` ja `Interface/AddOns/Guidelime_DogiexAIGuide`.
