# Tar bort allt om laborationer från Kemi-sidan (Läs-avsnitt, frågor, begreppskort, begreppslista,
# checklista, AI-hjälpens kunskapsbas och område). Kör sist av kemi-skripten. Kan köras flera gånger.
import os, re, json, sys
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, '..', '..', 'kemi', 'index.html')
s = open(P).read()

# Läs: avsnittet och innehållsförteckningen
s = re.sub(r'\n *<li><a href="#las-9">Laborationer och arbetssätt</a></li>', '', s)
s = re.sub(r'\n *<article class="las t-LAB" id="las-9".*?</article>\n', '\n', s, flags=re.S)
# checklista
s = re.sub(r'\n *<label class="chk"><input type="checkbox" data-lc="\d+"> Frågeställning, hypotes, slutsats, felkällor och säkerhet i labbet</label>', '', s)
# begreppslistan
m = re.search(r'<section class="bg-sec" aria-labelledby="bg-h\d+"><h3 id="bg-h\d+">Laboration och arbetssätt</h3>.*?</section>', s, flags=re.S)
if m:
    n = m.group(0).count('<th scope="row">'); s = s[:m.start()] + s[m.end():]
    s = re.sub(r'Begreppslista \((\d+) begrepp\)', lambda x: 'Begreppslista (%d begrepp)' % (int(x.group(1)) - n), s)

# data: frågor, kort och korpus
def strip_arrays(s, name, keep):
    out, pos = [], 0
    for m in re.finditer(re.escape(name) + r' = \(' + re.escape(name) + r' \|\| \[\]\)\.concat\(', s):
        v, e = json.JSONDecoder().raw_decode(s[m.end():])
        w = [x for x in v if keep(x)]
        if len(w) != len(v):
            compact = '":"' in s[m.end():m.end() + 60]
            out.append(s[pos:m.end()] + json.dumps(w, ensure_ascii=False, separators=(',', ':') if compact else (', ', ': ')))
            pos = m.end() + e
    out.append(s[pos:]); return ''.join(out)
labQ, labK = set(), set()
for m in re.finditer(r'window\.Q = \(window\.Q \|\| \[\]\)\.concat\(', s):
    for x in json.JSONDecoder().raw_decode(s[m.end():])[0]:
        if x.get('t') == 'LAB': labQ.add(re.sub(r'<[^>]+>', '', x['q']))
for m in re.finditer(r'window\.KORT = \(window\.KORT \|\| \[\]\)\.concat\(', s):
    for x in json.JSONDecoder().raw_decode(s[m.end():])[0]:
        if x.get('d') == 'LAB' or x.get('x') == 'LAB': labK.add(re.sub(r'<[^>]+>', '', x['f']))
s = strip_arrays(s, 'window.Q', lambda x: x.get('t') != 'LAB')
s = strip_arrays(s, 'window.KORT', lambda x: x.get('d') != 'LAB' and x.get('x') != 'LAB')
# korpusen för AI-hjälpen (s/h/t-poster)
def strip_corpus(s):
    for m in re.finditer(r'(var |window\.)CORPUS = ', s):
        if s[m.end()] != '[': continue
        v, e = json.JSONDecoder().raw_decode(s[m.end():])
        w = [x for x in v if not (isinstance(x, dict) and re.sub(r'<[^>]+>', '', x.get('h', '')) in labQ | labK)]
        if len(w) != len(v):
            s = s[:m.end()] + json.dumps(w, ensure_ascii=False, separators=(',', ':')) + s[m.end() + e:]
    return s
s = strip_corpus(s)
# område och kortlek
i = s.find('var SUBJ = ') + 11; sj, e = json.JSONDecoder().raw_decode(s[i:])
sj['topics'] = [t for t in sj['topics'] if t['id'] != 'LAB']; sj['decks'] = [d for d in sj['decks'] if d['id'] != 'LAB']
s = s[:i] + json.dumps(sj, ensure_ascii=False) + s[i + e:]

# AI-hjälpens kunskapsbas: ta bort K('…', 'LAB', …)-poster och länkar till dem
ids = set()
out, pos = [], 0
for m in re.finditer(r"\n *K\('([^']+)', 'LAB',", s):
    if m.start() < pos: continue
    ids.add(m.group(1))
    j = m.end(); depth = 1; q = None
    while depth:                                  # hitta slutparentesen, med hänsyn till strängar
        c = s[j]
        if q:
            if c == '\\': j += 1
            elif c == q: q = None
        elif c in "'\"": q = c
        elif c == '(': depth += 1
        elif c == ')': depth -= 1
        j += 1
    if s[j] == ';': j += 1
    out.append(s[pos:m.start()]); pos = j
out.append(s[pos:]); s = ''.join(out)
s = s.replace('/* ---------- Kunskapsbas: Laboration och arbetssätt (arbetspaketet) ---------- */', '')
def fix_rel(mm):
    parts = [p for p in mm.group(1).split('|') if p not in ids and p != 'labbsakerhet' and p != 'riskbedomning' and p != 'labbrapport' and p != 'matteknik' and p != 'hypotes' and p != 'slutsats-felkallor']
    return "'" + '|'.join(parts) + "');"
s = re.sub(r"'([a-z0-9|-]*(?:labbsakerhet|riskbedomning|labbrapport|matteknik|slutsats-felkallor)[a-z0-9|-]*)'\);", fix_rel, s)
s = s.replace(", LAB: 'labbsakerhet'", '')
s = s.replace(" Om du undrar över säkerhet i labbet, fråga gärna om det i stället.', chips: ['labbsakerhet', 'riskbedomning']}", "', chips: []}")
for a, b in ((', organisk kemi eller laborationer', ' eller organisk kemi'), (', organisk kemi och laborationer', ' och organisk kemi'),
             (' samt laborationer', ''), ('kemisk bindning, organisk kemi och laborationer', 'kemisk bindning och organisk kemi')):
    s = s.replace(a, b)
s = s.replace('.t-LAB{--c:var(--s-j)}\n', '')
open(P, 'w').write(s)
left = [m.start() for m in re.finditer(r"'LAB'|\"LAB\"|t-LAB|las-9", s)]
print('ok: tog bort', len(labQ), 'frågor,', len(labK), 'kort,', len(ids), 'AI-poster; kvar:', len(left))
# numrera om Läs-avsnitten efter att avsnitt 9 försvunnit
s = open(P).read()
s = s.replace('<span class="ntile" aria-hidden="true">10</span>Checklista', '<span class="ntile" aria-hidden="true">9</span>Checklista')
s = s.replace('<span class="ntile" aria-hidden="true">11</span>Begreppslista', '<span class="ntile" aria-hidden="true">10</span>Begreppslista')
open(P, 'w').write(s)
