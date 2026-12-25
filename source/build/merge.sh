# merge.sh ID n...  : join finished chunks into the grade file
cd "$(dirname "$0")"
id=$1; shift
for c in "$@"; do python3 -I build.py $id $id-$c > /tmp/m-$id-$c 2>&1 || { echo "FAIL $id-$c"; tail -5 /tmp/m-$id-$c; exit 1; }; done
for c in "$@"; do cat chunks/$id-$c.txt; echo; done > $id.txt
python3 -I build.py $id | cut -c1-1500
