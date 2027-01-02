#!/bin/bash
cd /home/claude/work7
declare -A R=( [WARRIOR]=Orc,Troll,Undead,Tauren,Skyborne [PALADIN]=Undead [HUNTER]=Orc,Troll,Tauren,Skyborne [ROGUE]=Orc,Troll,Undead,Skyborne [PRIEST]=Troll,Undead [SHAMAN]=Orc,Troll,Tauren,Skyborne [MAGE]=Orc,Troll,Undead [WARLOCK]=Orc,Troll,Undead [DRUID]=Tauren,Skyborne )
declare -A S=( [DUROTAR]=Orc,Troll [TIRISFAL]=Undead [MULGORE]=Tauren [ZEPHRAS]=Skyborne )
run_class() {
  c=$1; races=${R[$c]}; export VERKKO=$(python3 verkko.py --luokka Horde $c)   # luokan kulkuverkko
  [ -n "$VERKKO" ] || { echo "$c verkko" >> logs/VIRHEET; return; }
  for z in DUROTAR TIRISFAL MULGORE ZEPHRAS; do
    rs=""
    for r in ${S[$z]//,/ }; do [[ ",$races," == *",$r,"* ]] && rs="$rs,$r"; done
    rs=${rs#,}
    [ -z "$rs" ] || WOW_CLASS=$c WOW_RACES=$rs python3 sim7.py glstart $z > logs/${c}_gls_$z.log 2>&1 || echo "$c $z" >> logs/VIRHEET
  done
  WOW_CLASS=$c WOW_RACES=$races python3 sim7.py glmain > logs/${c}_glm.log 2>&1 || echo "$c glmain" >> logs/VIRHEET
  echo "done $c"
}
export -f run_class; mkdir -p logs parts
KAIKKI="WARRIOR PALADIN HUNTER ROGUE PRIEST SHAMAN MAGE WARLOCK DRUID"   # CLS="DRUID PRIEST" laskee vain nämä luokat
rm -f logs/VIRHEET; for c in ${CLS:-$KAIKKI}; do rm -f parts/${c}_*.json logs/${c}_*; done   # vanha osa ei saa jäädä uuden tilalle, jos laskenta kaatuu
# wait putken sisällä: muuten viimeiset taustatyöt jäävät kesken, kun skripti palaa
for c in ${CLS:-$KAIKKI}; do echo $c; done | { while read c; do run_class $c & while [ $(jobs -r | wc -l) -ge ${JOBS:-$(nproc)} ]; do sleep 1; done; done; wait; }
[ ! -s logs/VIRHEET ] || { echo "VIRHE: laskenta kaatui (lokit logs/):"; cat logs/VIRHEET; exit 1; }
