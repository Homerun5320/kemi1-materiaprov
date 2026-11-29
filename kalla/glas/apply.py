# Lägger glaslagret sist i stilen på alla sidor (byts ut om det redan finns). Kör från repots rot: python3 kalla/glas/apply.py
import re, os
R = os.path.join(os.path.dirname(__file__), '..', '..')
def put(path, css):
    p = os.path.join(R, path); s = open(p).read()
    s = re.sub(r'/\*GLAS-START.*?/\*GLAS-END\*/\n?', '', s, flags=re.S)
    i = s.index('</style>'); s = s[:i] + css + s[i:]
    open(p, 'w').write(s); print(path, len(s))
G = open(os.path.join(R, 'kalla/glas/glas.css')).read().replace('__F__', '../fonts/')
L = open(os.path.join(R, 'kalla/glas/glas-start.css')).read().replace('__F__', 'fonts/')
for f in ['kemi/index.html', 'historia/index.html', 'religion/index.html', 'kalla/matte/mall.html']: put(f, G)
put('index.html', L)
