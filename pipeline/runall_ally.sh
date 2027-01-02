#!/bin/bash
# Alliance (julkaistu v3.0:sta alkaen, Guidelime ja RestedXP, kokonaan oma reitti): kaikki luokat ja aloitukset -> parts_alliance/, lokit logs_alliance/. Kokoaminen: assemble7.py (yhdessä Horden kanssa)
# Rotu/luokkayhdistelmät: käyttäjän vahvistus pelin hahmonluonnista 14.11.2026 (kaikki luokat)
cd /home/claude/work7
export WOW_FACTION=Alliance
declare -A R=( [WARRIOR]=Human,Dwarf,NightElf,Gnome,Skyborne [PALADIN]=Human,Dwarf [HUNTER]=Human,Dwarf,NightElf,Skyborne [ROGUE]=Human,Dwarf,NightElf,Gnome,Skyborne [PRIEST]=Human,Dwarf,NightElf,Gnome [SHAMAN]=Dwarf [MAGE]=Human,Gnome,Skyborne [WARLOCK]=Human,Gnome [DRUID]=NightElf,Skyborne )
declare -A S=( [NORTHSHIRE]=Human [COLDRIDGE]=Dwarf,Gnome [SHADOWGLEN]=NightElf [ZEPHRAS]=Skyborne )
run_class() {
  c=$1; races=${R[$c]}; export VERKKO=$(python3 verkko.py --luokka Alliance $c)   # luokan kulkuverkko
  [ -n "$VERKKO" ] || { echo "$c verkko" >> logs_alliance/VIRHEET; return; }
  for z in NORTHSHIRE COLDRIDGE SHADOWGLEN ZEPHRAS; do
    rs=""
    for r in ${S[$z]//,/ }; do [[ ",$races," == *",$r,"* ]] && rs="$rs,$r"; done
    rs=${rs#,}
    [ -z "$rs" ] || WOW_CLASS=$c WOW_RACES=$rs python3 sim7.py glstart $z > logs_alliance/${c}_gls_$z.log 2>&1 || echo "$c $z" >> logs_alliance/VIRHEET
  done
  WOW_CLASS=$c WOW_RACES=$races python3 sim7.py glmain > logs_alliance/${c}_glm.log 2>&1 || echo "$c glmain" >> logs_alliance/VIRHEET
  echo "done $c"
}
export -f run_class; export R_DEF="$(declare -p R S)"
mkdir -p logs_alliance parts_alliance
KAIKKI="WARRIOR PALADIN HUNTER ROGUE PRIEST SHAMAN MAGE WARLOCK DRUID"   # CLS="DRUID PRIEST" laskee vain nämä luokat
rm -f logs_alliance/VIRHEET; for c in ${CLS:-$KAIKKI}; do rm -f parts_alliance/${c}_*.json logs_alliance/${c}_*; done   # vanha osa ei saa jäädä uuden tilalle, jos laskenta kaatuu
for c in ${CLS:-$KAIKKI}; do echo $c; done | { while read c; do bash -c "$R_DEF; $(declare -f run_class); run_class $c" & while [ $(jobs -r | wc -l) -ge ${JOBS:-$(nproc)} ]; do sleep 1; done; done; wait; }
[ ! -s logs_alliance/VIRHEET ] || { echo "VIRHE: laskenta kaatui (lokit logs_alliance/):"; cat logs_alliance/VIRHEET; exit 1; }
