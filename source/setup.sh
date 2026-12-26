# setup.sh : download the public source data into source/vendor (about 120 MB, not kept in this repository)
set -e
cd "$(dirname "$0")"; mkdir -p vendor/dict vendor/fonts vendor/kvg; cd vendor
G=https://raw.githubusercontent.com/google/fonts/main/ofl
dl(){ [ -s "$2" ] || curl -sfL --retry 3 -o "$2" "$1"; }
dl https://raw.githubusercontent.com/libhangul/libhangul/main/data/hanja/hanja.txt dict/hanja.txt &
for w in Regular Medium Bold; do dl $G/ibmplexsanskr/IBMPlexSansKR-$w.ttf fonts/plex-$w.ttf & done
dl $G/jua/Jua-Regular.ttf fonts/jua.ttf &
dl "$G/notoserifkr/NotoSerifKR%5Bwght%5D.ttf" fonts/serif.ttf &
wait
if [ ! -d grade ]; then git clone -q https://github.com/rycont/hanja-grade-dataset grade; git -C grade checkout -q 91a1f49c7f05492f76ce817096b3fb500830f7b9; fi
if [ ! -d hanzi-writer-data-2.0.1 ]; then mkdir hanzi-writer-data-2.0.1; curl -sfL --retry 3 https://registry.npmjs.org/hanzi-writer-data/-/hanzi-writer-data-2.0.1.tgz | tar xz -C hanzi-writer-data-2.0.1; fi
if [ -z "$(ls kvg)" ]; then t=$(mktemp -d); git clone -q --depth 1 https://github.com/KanjiVG/kanjivg "$t/k"; cp "$t"/k/kanji/?????.svg kvg/; rm -rf "$t"; fi
for f in dict/hanja.txt fonts/serif.ttf fonts/plex-Regular.ttf fonts/plex-Medium.ttf fonts/plex-Bold.ttf fonts/jua.ttf grade/hanja.csv; do [ -s $f ] || { echo "받지 못했습니다: $f"; exit 1; }; done
python3 -c "import fontTools,brotli" 2>/dev/null || pip install -q fonttools brotli
echo "준비가 끝났습니다."
