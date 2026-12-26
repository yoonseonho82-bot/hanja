"""movie.html (draft of the short explanation films) -> one self-contained page. Usage: movie.py <output.html>. Needs source/vendor (setup.sh)."""
import base64, io, json, re, sys
from pathlib import Path
from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
R = Path(__file__).resolve().parent.parent
s = (R / 'drafts/movie.html').read_text()
cs = re.findall(r"\{c:'(.)'", s)
K = {h['c']: h for h in json.loads((R / 'site/g8-s.json').read_text())}
b64 = lambda b: base64.b64encode(b).decode()


def font(name, f, text, wght=None):
    t = TTFont(R / 'vendor/fonts' / f)
    if wght: t = instantiateVariableFont(t, {'wght': wght})
    o = subset.Options(); o.flavor = 'woff2'; o.layout_features = []
    u = subset.Subsetter(o); u.populate(text=text); u.subset(t); t.flavor = 'woff2'
    b = io.BytesIO(); t.save(b)
    return f"@font-face{{font-family:{name};src:url(data:font/woff2;base64,{b64(b.getvalue())}) format('woff2')}}"


text = ''.join(sorted(set(s))) + ' '
css = font('Jua', 'jua.ttf', text) + font('Plex', 'plex-Regular.ttf', text) + font('Serif2', 'serif.ttf', ''.join(c for c in set(text) if '\u4e00' <= c <= '\u9fff'), 600)
D = dict(g={c: K[c]['g'] for c in cs}, l={c: K[c]['l'] for c in cs},
         t={k: 'data:image/webp;base64,' + b64((R / f'pal/img/beom-{k}.webp').read_bytes()) for k in ('ok', 'brush', 'hmm', 'joy')})
o = s.replace('/*FONTS*/', css).replace('/*DATA*/', json.dumps(D, ensure_ascii=False, separators=(',', ':')))
Path(sys.argv[1]).write_text(o)
print(cs, len(o) // 1024, 'KB')
