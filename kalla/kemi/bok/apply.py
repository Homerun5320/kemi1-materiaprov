# Bokuppgifter: de rekommenderade i kapitel 4 och övningsuppgifterna i kapitel 6 (Syntes Kemi 1) som eget område, med egna formuleringar,
# plus ett Läs-stycke om joner, formler och namn. Kan köras flera gånger. Kör efter tillampa/apply.py.
import os, re, json
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, '..', '..', '..', 'kemi', 'index.html')
s = open(P).read()
s = re.sub(r'\n *<!--BOK-LAS-START-->.*?<!--BOK-LAS-END-->', '', s, flags=re.S)
s = re.sub(r'\n/\*BOK-DATA-START\*/.*?/\*BOK-DATA-END\*/', '', s, flags=re.S)
Q = json.load(open(os.path.join(D, 'fragor.json')))
las = open(os.path.join(D, 'las.html')).read().rstrip('\n')
k = s.find('<h3>Namngivning av föreningar</h3>'); k = s.find('</ul>', k) + 5
s = s[:k] + '\n        <!--BOK-LAS-START-->\n' + las + '\n        <!--BOK-LAS-END-->' + s[k:]
if '.t-BOK{' not in s: s = s.replace('.t-JON{--c:var(--s-k)}', '.t-JON{--c:var(--s-k)}\n.t-BOK{--c:var(--s-h)}', 1)
i = s.find('var SUBJ = ') + 11; sj, e = json.JSONDecoder().raw_decode(s[i:])
sj['topics'] = [t for t in sj['topics'] if t['id'] != 'BOK']
if True:
    sj['topics'].append({'id': 'BOK', 'name': 'Bokuppgifter (kap. 4 och 6)', 'ref': 'de rekommenderade uppgifterna i kapitel 4 och övningsuppgifterna i kapitel 6 (organisk kemi) i Syntes Kemi 1', 'c': 'h'})
    s = s[:i] + json.dumps(sj, ensure_ascii=False) + s[i + e:]
m = list(re.finditer(r'window\.Q = \(window\.Q \|\| \[\]\)\.concat\(', s))[-1]
v, e = json.JSONDecoder().raw_decode(s[m.end():]); end = s.find(';', m.end() + e) + 1
s = s[:end] + '\n/*BOK-DATA-START*/\nwindow.Q = (window.Q || []).concat(' + json.dumps(Q, ensure_ascii=False) + ');\n/*BOK-DATA-END*/' + s[end:]
open(P, 'w').write(s); print('ok', len(Q), 'bokuppgifter')
