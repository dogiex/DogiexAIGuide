#!/bin/bash
# Kulkuverkko ja C-haku valmiiksi (v4.40). -ffp-contract=off: sama tulos kaikilla prosessoreilla. bash setup.sh TWINMAP_REPO ; vaatii node 22+ ja gcc. Jokaisella Twinmap-commitilla on oma verkko (grid/<commit>/) ja välimuisti (cache/<commit>/).
set -e
cd "$(dirname "$0")"; TW=$(cd "$1" && pwd); C=$(git -C "$TW" rev-parse HEAD)
gcc -O3 -march=native -ffp-contract=off -shared -fPIC -o walk.so walk.c -lm
O=grid/$C; [ -f "$O/commit" ] && { echo "Kulkuverkko ajan tasalla ($C)"; exit 0; }
mkdir -p "$O" "cache/$C" "$TW-export"; find "cache/$C" -name '*.pkl' -delete
cp -r "$TW/app" "$TW-export/"
F="$TW-export/app/src/main/walk.ts"
sed -i 's/return Object.assign(find, { far,/return Object.assign(find, { X: { steps, at, placeOf, standing, overGround, middle, cluster, KEY, GX, GY, cell, nk: nav.nx * nav.ny, C }, far,/' "$F"
grep -q 'X: { steps' "$F" || { echo "VIRHE: Twinmapin walk.ts on muuttunut, vienti ei toimi"; exit 1; }
for m in 0 1 2991; do node --max-old-space-size=5000 --no-warnings --experimental-strip-types export.mjs $m "$TW-export" "$O"; done
echo "$C" > "$O/commit"
