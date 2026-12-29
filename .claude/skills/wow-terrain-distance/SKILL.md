---
name: "wow-terrain-distance"
description: "Laske WoW Forever -levutusreitin todelliset kävelymatkat maastossa (vuoret, vesi, tiet) Twinmapin kulkuverkolla ja vertaa niitä linnuntiehen. Käytä, kun kysytään maastosta, kiertoteistä, kävelymatkoista tai Twinmapista reitin suunnittelussa, tai kun kahden oppaan juoksumatkoja verrataan."
---

# Maastomatkat Twinmapin kulkuverkolla

Oppaan versiosta 4.40 alkaen rakennusputki ja `timesim.py` laskevat matkat itse maastossa, hissit ja laivat mukana (`pipeline/README.md`, Maastomatkat). Käytä ensisijaisesti niitä: `python3 -I timesim.py oppaat VANHA UUSI`. Tämä skilli sopii yksittäisten pahojen siirtymien etsimiseen ja vanhempien versioiden vertailuun; "malli" tarkoittaa linnuntietä x 1,2. Se on mittaus: se ei muuta opasta eikä putkea.

## Lähde
- Repo `catubba/twinmap-forever` (GPL-3.0). Kulkuverkko `app/resources/nav/nav{0,1,2991}.json` (Itäiset kuningaskunnat, Kalimdor, Zephras Isle) on peräisin addonista Shortest Path Forever (cjber, GPL-3.0-or-later).
- Lataa se erikseen kuten QuestieDB. Älä kopioi koodia tai verkkoa repoon dogiex/DogiexAIGuide (lisenssi CC BY-NC-SA 4.0).
- Testattu Twinmapin commitilla de23b69 (29.12.2026), Node 22.24. Kerro raportissa käytetty commit.
- Pilvi-istunnossa twinmap.app voi olla verkkoasetuksilla estetty. Älä kierrä estoa; GitHub-repo riittää.

## Ajo
Aja komennot repon juuresta.
1. Rakennusputki valmiiksi: reposta dogiex/DogiexAIGuide `pipeline/README.md`:n Ajo-vaiheet 1-2 (`/home/claude/work7`, `/home/claude/ref`, `/home/claude/work/db`).
2. `<TWINMAP>` = `/home/claude/ref/Twinmap`: vaiheen 1 `daily.sh` lataa sen `state.json`:n commitissa.
3. Siirtymät (aja `TERR=0`): `TERR=0 python3 .claude/skills/wow-terrain-distance/scripts/legs.py <RXP-ADDONKANSIO> Horde|Alliance <Luokka> <Rotu> legs.json`
   (esim. `addons/RXPGuides_DogiexAIGuide Horde Warrior Orc`)
4. Vertailu: `node --no-warnings --experimental-strip-types .claude/skills/wow-terrain-distance/scripts/terrain.mjs <TWINMAP> legs.json tulos.json 4`
   (viimeinen luku = prosesseja, enintään ytimien määrä; noin 20-30 s per hahmo neljällä ytimellä, joten aja hahmot peräkkäin)

Kahden oppaan vertailu: aja vaiheet 3-4 molemmille ja vertaa juoksuminuutteja. Raportoi myös "ei reittiä" -määrä: ne puuttuvat summista, ja iso ero niissä vääristää vertailun.

## Tulkinta
- Kartat 0, 1 ja 2991; koordinaatit [pohjoinen, länsi] jaardeina. RestedXP:n `.goto uiMap/manner,x,y` on järjestyksessä länsi, pohjoinen.
- Tarkista jokainen paha siirtymä oppaan askeleesta ennen kuin kutsut sitä virheeksi. Tunnettuja vääriä hälytyksiä:
  - hissit puuttuvat tämän skillin hausta (Thunder Bluff, Freewind Post, Great Lift). Osa Freewind Postin pitkistä matkoista on silti aitoja: Darkcloud Pinnaclelle on hissinkin kanssa noin 2100 jaardia (linnuntie 347)
  - teleportit ja laivat, jotka aikasimulaatio käsittelee kävelynä (Booty Bay - Gnomeregan, Rut'theran - Auberdine/Moonglade)
  - druidin Teleport: Moonglade
- Maastomatkan ja mallin erotus kertoo mallin virheen, ei säästöä. Säästön näkee vasta, kun reitti rakennetaan uudelleen ja ajetaan samalla mittarilla.
- Verkko ei tunne vihollisten tiheyttä eikä dungeonien sisäosia. Ratsun nopeus ei ole mukana.

## Vertailutaso (opas v4.37, 29.12.2026)
| Hahmo | Suhde linnuntiehen | Juoksu mallilla -> maastossa |
|---|---|---|
| Orc Warrior | 1,322 | 2960 -> 3261 min |
| Tauren Hunter | 1,324 | 2939 -> 3244 min |
| Skyborne Rogue | 1,330 | 2869 -> 3178 min |
| Human Mage | 1,312 | 2740 -> 2997 min |

## Rajat
- Reittiä tai putkea muutetaan vain käyttäjän päätöksellä ja repon ohjeiden mukaan (`docs/PAIVITYS.md`, vaihe 7).
- Jos `terrain.mjs` ilmoittaa tuntemattomasta verkon muodosta tai puuttuvasta tiedostosta, Twinmap on muuttunut: palaa testattuun commitiin tai päivitä skripti, älä arvioi tuloksia.
