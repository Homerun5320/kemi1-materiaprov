# Lägger glaslagret sist i stilen på alla sidor (byts ut om det redan finns). Kör från repots rot: python3 kalla/glas/apply.py
import re, os
R = os.path.join(os.path.dirname(__file__), '..', '..')
def put(path, css):
    p = os.path.join(R, path); s = open(p).read()
    s = re.sub(r'/\*GLAS-START.*?/\*GLAS-END\*/\n?', '', s, flags=re.S)
    i = s.index('</style>'); s = s[:i] + css + s[i:]
    open(p, 'w').write(s); print(path, len(s))
U = open(os.path.join(R, 'kalla/glas/upplagg.css')).read()
G = open(os.path.join(R, 'kalla/glas/glas.css')).read().replace('__F__', '../fonts/').replace('/*GLAS-END*/', U + '/*GLAS-END*/')
L = open(os.path.join(R, 'kalla/glas/glas-start.css')).read().replace('__F__', 'fonts/')
J = open(os.path.join(R, 'kalla/glas/upplagg.js')).read()
def markup(path):
    p = os.path.join(R, path); s = open(p).read()
    for sid, bid in (('sel-sum', 'btn-start'), ('k-sum', 'k-start')):
        if 'class="startbar"><p class="muted small sum" id="' + sid not in s:
            m = re.search(r'(<p class="muted small sum" id="' + sid + r'"[^>]*></p>)\s*(<button class="btn primary" id="' + bid + r'"[^>]*>[^<]*</button>)', s)
            assert m, (path, sid)
            s = s[:m.start()] + '<div class="startbar">' + m.group(1) + m.group(2) + '</div>' + s[m.end():]
    s = re.sub(r'<script>/\*UPPLAGG-JS\*/.*?<!--UPPLAGG-JS-END-->\n?', '', s, flags=re.S)
    i = s.rindex('</body>'); s = s[:i] + J + s[i:]
    open(p, 'w').write(s)
for f in ['kemi/index.html', 'historia/index.html', 'religion/index.html', 'kalla/matte/mall.html']:
    put(f, G); markup(f)
put('index.html', L)
