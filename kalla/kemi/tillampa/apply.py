# Lägger till Läs-avsnittet "Tillämpa: trender och hur man resonerar" och området Tillämpning (TIL) på Kemi.
# Kan köras flera gånger. Kör efter övriga kemi-skript.
import os, re, json, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from fragor import TIL
P = os.path.join(D, '..', '..', '..', 'kemi', 'index.html')
s = open(P).read()
s = re.sub(r'\n<!--TIL-LAS-START-->.*?<!--TIL-LAS-END-->', '', s, flags=re.S)
s = re.sub(r'\n/\*TIL-DATA-START\*/.*?/\*TIL-DATA-END\*/', '', s, flags=re.S)
s = s.replace('          <li><a href="#las-tr">Tillämpa: trender och hur man resonerar</a></li>\n', '')
las = open(os.path.join(D, 'las.html')).read()
a = s.find('      <article class="las t-LAB" id="las-10"'); a = a if a > 0 else s.find('<article class="las', s.find('id="las-9"') + 10)
a = s.rfind('\n', 0, a) + 1
s = s[:a - 1] + '\n<!--TIL-LAS-START-->\n' + las.rstrip('\n') + '\n<!--TIL-LAS-END-->' + s[a - 1:]
s = s.replace('          <li><a href="#las-10">', '          <li><a href="#las-tr">Tillämpa: trender och hur man resonerar</a></li>\n          <li><a href="#las-10">', 1)
if '.t-TIL{' not in s:
    s = s.replace('.t-JON{--c:var(--s-k)}', '.t-JON{--c:var(--s-k)}\n.t-TIL{--c:var(--s-o)}', 1)
i = s.find('var SUBJ = ') + 11; sj, e = json.JSONDecoder().raw_decode(s[i:])
if not any(t['id'] == 'TIL' for t in sj['topics']):
    sj['topics'].append({'id': 'TIL', 'name': 'Tillämpning och trender', 'ref': 'avsnittet Tillämpa: trender och hur man resonerar', 'c': 'o'})
    s = s[:i] + json.dumps(sj, ensure_ascii=False) + s[i + e:]
m = list(re.finditer(r'window\.Q = \(window\.Q \|\| \[\]\)\.concat\(', s))[-1]
v, e = json.JSONDecoder().raw_decode(s[m.end():]); end = s.find(';', m.end() + e) + 1
s = s[:end] + '\n/*TIL-DATA-START*/\nwindow.Q = (window.Q || []).concat(' + json.dumps(TIL, ensure_ascii=False) + ');\n/*TIL-DATA-END*/' + s[end:]
open(P, 'w').write(s)
print('ok', len(TIL), 'tillämpningsfrågor')
