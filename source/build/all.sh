cd "$(dirname "$0")"
for l in "$@"; do python3 -I build.py $l > /tmp/b-$l 2>&1 || { echo FAIL $l; cat /tmp/b-$l; } & done; wait
python3 patch.py || exit 1
for l in "$@"; do node test2.js $l | grep -E "ERR|exam" & done; wait
