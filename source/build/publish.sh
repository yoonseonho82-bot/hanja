# publish.sh : build the app, test it, and copy it to the top of the repository. Commit and push afterwards.
set -e
cd "$(dirname "$0")"
python3 patch.py
python3 pwa.py
export APP=pwa T="$(mktemp -d)"
n=0
for g in "g8 g72 g7 g62 g6" "g52 g5 g42" "g4 g3" g32 g2; do n=$((n+1)); node test2.js $g > "$T/$n" 2>&1 & done
node pwatest.js > "$T/pwa" 2>&1 &
node due.js > "$T/due" 2>&1 &
node pal.js > "$T/pal" 2>&1 &
node mine.js > "$T/mine" 2>&1 &
PAL=beom node busu.js > "$T/busu" 2>&1 &
PAL=meok node filmtest.js > "$T/film" 2>&1 &
LV=g72 PAL=beom node filmtest.js > "$T/film72" 2>&1 &
LV=g7 PAL=gom node filmtest.js > "$T/film7" 2>&1 &
LV=g62 node filmtest.js > "$T/film62" 2>&1 &
LV=g6 node filmtest.js > "$T/film6" 2>&1 &
wait
grep -hE "ERR|DUE|FAIL|Error" "$T"/* || true
[ "$(cat "$T"/* | grep -cE "(ERR|DUE) none$")" = 22 ] && ! grep -q FAIL "$T"/* || { echo "시험 실패: 올리지 않았습니다. 기록: $T"; exit 1; }
rm -rf ../../fonts ../../pal
cp -r ../pwa/. ../../
echo "앱을 저장소 맨 위에 복사했습니다. 이제 commit과 push를 하면 됩니다."
