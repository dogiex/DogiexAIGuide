#!/bin/bash
# Päivittäinen lähdepäivitys: ks. pipeline/README.md, Lähteiden päivitys
# Tulostaa NOCHANGE, jos QuestieDB eikä Questien seurattu data muuttunut. Käytetyt commitit: lahteet.json (compare.py --update vie ne state.json:iin).
set -e
W=/home/claude/work7; REF=/home/claude/ref; STATE=$W/state.json
mkdir -p $REF /home/claude/work/db /home/claude/work/out
python3 -m pip install --break-system-packages -q lupa >/dev/null 2>&1 || true
python3 -c "import lupa" || { echo "VIRHE: lupa puuttuu (python3)"; exit 1; }
py(){ python3 -c "import json;print(json.load(open('$STATE'))['commits']['$1'])"; }
clone(){ [ -d $REF/$1/.git ] || git clone -q https://github.com/$2.git $REF/$1; git -C $REF/$1 fetch -q origin; }
uusin(){ git -C $REF/$1 rev-parse origin/HEAD 2>/dev/null || git -C $REF/$1 rev-parse origin/main; }
clone QuestieDB Questie/QuestieDB; clone Questie Questie/Questie; clone RXPGuides RestedXP/RXPGuides; clone Guidelime max-ri/Guidelime; clone Twinmap catubba/twinmap-forever   # v4.40: kulkuverkko
for r in Questie RXPGuides Guidelime Twinmap; do git -C $REF/$r checkout -q $(py $r); done

# Seuratut tiedostot: vain ne, joita putki lukee. Muut commitit eivät aiheuta rakennusta.
C=Database/Corrections
QF="$C/QuestieQuestBlacklist.lua $C/questTagInfoCorrections.lua $C/ContentPhases/Forever.lua $C/ContentPhases/ContentPhases.lua"
TF="app/resources/nav app/src/main/walk.ts app/src/shared/nav-data.ts app/src/shared/towns.ts app/src/shared/transit.ts"
OLD=$(git -C $REF/QuestieDB rev-parse $(py QuestieDB)); NEW=$(uusin QuestieDB); QOLD=$(py Questie); QNEW=$(uusin Questie); TOLD=$(py Twinmap); TNEW=$(uusin Twinmap)
git -C $REF/Questie diff --quiet $QOLD $QNEW -- $QF && QNEW=$QOLD
git -C $REF/Twinmap diff --quiet $TOLD $TNEW -- $TF && TNEW=$TOLD
# Hylätty verkko (verkko.py --hylkaa): ei kokeilla uudelleen ennen kuin verkkotiedostot muuttuvat
for h in $(python3 -c "import json;print(*json.load(open('$STATE')).get('verkko_hylatyt',[]))"); do
  [ "$TNEW" != "$TOLD" ] && git -C $REF/Twinmap diff --quiet $h $TNEW -- $TF && { echo "Twinmapin uusi verkko on sama kuin hylätty ${h:0:7}, pysytään vanhassa"; TNEW=$TOLD; }
done
echo "QuestieDB vanha=$OLD uusi=$NEW"; echo "Questie vanha=$QOLD uusi=$QNEW"; echo "Twinmap vanha=$TOLD uusi=$TNEW"
[ "$OLD" = "$NEW" ] && [ "$QOLD" = "$QNEW" ] && SAMA=1 || SAMA=
[ -z "$VERKKOKOE" ] || SAMA=   # VERKKOKOE=1: kokeile uutta kulkuverkkoa, vaikka quest-data ei muuttunut

# Viikoittainen tarkistus (maanantai tai LAHTEET=1): RXPGuides ja Guidelime pysyvät lukittuina, muutokset vain raporttiin
if [ "$(TZ=Europe/Helsinki date +%u)" = 1 ] || [ -n "$LAHTEET" ]; then
  echo "== VIIKKOTARKISTUS (raportoi käyttäjälle, älä päivitä committia)"
  vk(){ r=$1; shift; echo "$r: $(git -C $REF/$r rev-list --count HEAD..origin/HEAD) committia jäljessä ($(git -C $REF/$r log -1 --format=%cs) -> $(git -C $REF/$r log -1 --format=%cs origin/HEAD))"; git -C $REF/$r diff --stat=100 HEAD origin/HEAD -- "$@" | sed '$d'; }
  vk RXPGuides functions.lua GuideLoader.lua DB/forever/db.lua DB/forever/flightData.lua DB/forever/spells.lua
  echo "Uudet lentopaikat:"; git -C $REF/RXPGuides diff HEAD origin/HEAD -- DB/forever/flightData.lua | sed -n 's/^+ *\["name"\] *= *"\(.*\)".*/  \1/p' | sort -u
  echo "Poistuneet komennot:"; comm -23 <(git -C $REF/RXPGuides show HEAD:functions.lua | grep -oE 'addon\.functions\.\w+' | sort -u) <(git -C $REF/RXPGuides show origin/HEAD:functions.lua | grep -oE 'addon\.functions\.\w+' | sort -u)
  vk Guidelime '*Parser*.lua' '*SkillDB*.lua' '*Data/Data.lua'
fi

# Kulkuverkko: uusi Twinmap vain, jos opas rakennetaan muutenkin; valmis opas arvioidaan verkko.py:llä. Jos se ei toimi, jatketaan vanhalla.
# Luokilla voi olla eri verkko (enintään 2, verkko.py): kaikki käytössä olevat viedään.
verkko(){ git -C $REF/Twinmap checkout -q $1 && bash $W/terrain/setup.sh $REF/Twinmap && VERKKO=$1 python3 $W/terrain/koe.py; }
[ -z "$SAMA" ] || [ "$TOLD" = "$TNEW" ] || { echo "Uusi Twinmap odottaa seuraavaa rakennusta"; TNEW=$TOLD; }
if [ "$TOLD" != "$TNEW" ]; then verkko $TNEW || { echo "VAROITUS: uusi Twinmap $TNEW ei toimi, käytetään vanhaa (raportoi)"; rm -f $W/terrain/grid/$TNEW/commit; TNEW=$TOLD; }; fi
VERKOT=$(python3 $W/verkko.py --alusta $TNEW)
for v in $VERKOT; do [ "$v" = "$TNEW" ] || verkko $v || { echo "VIRHE: kulkuverkko $v"; exit 1; }; done
verkko $TNEW || { echo "VIRHE: kulkuverkko"; exit 1; }   # viimeisenä: kloonissa ja oletuksena uusin
echo $TNEW > $W/terrain/grid/oletus
python3 -c "import json,sys;json.dump(dict(Questie=sys.argv[1],Twinmap=sys.argv[2]),open('$W/lahteet.json','w'))" $QNEW $TNEW

vie(){ git -C $REF/QuestieDB checkout -q $1; python3 $W/export_db.py $REF/QuestieDB $W/dump.lua $2 2>/tmp/export_db.log || { echo "VIRHE: QuestieDB-vienti ($1), ks. /tmp/export_db.log"; exit 1; }; }
vie $OLD /tmp/db_old
# NOCHANGE: putki (lib.py) lukee /home/claude/work/db:tä, joten sama data sinne myös, jotta issue-korjauksen uudelleenrakennus toimii
if [ "$OLD" = "$NEW" ]; then rm -rf /home/claude/work/db; cp -r /tmp/db_old /home/claude/work/db
else git -C $REF/QuestieDB log --oneline $OLD..$NEW > /tmp/qdb_log.txt; vie $NEW /home/claude/work/db; fi
[ -z "$SAMA" ] || { echo "NOCHANGE"; exit 0; }
echo "QuestieDB-versio (TOC): $(grep -m1 '^## Version:' $REF/QuestieDB/QuestieDB.toc | sed 's/## Version: *//')"
if [ "$OLD" != "$NEW" ]; then python3 $W/dbdiff.py /tmp/db_old /home/claude/work/db $STATE > /tmp/dbdiff.json; echo "DIFF valmis: /tmp/dbdiff.json, commitit: /tmp/qdb_log.txt"; fi
if [ "$QOLD" != "$QNEW" ]; then
  python3 $W/questiediff.py > /tmp/q_old.json; git -C $REF/Questie checkout -q $QNEW; python3 $W/questiediff.py > /tmp/q_new.json
  git -C $REF/Questie log --oneline $QOLD..$QNEW -- $QF > /tmp/questie_log.txt
  python3 $W/questiediff.py /tmp/q_old.json /tmp/q_new.json $STATE > /tmp/questiediff.json; echo "Questie-ero valmis: /tmp/questiediff.json, commitit: /tmp/questie_log.txt"
fi
