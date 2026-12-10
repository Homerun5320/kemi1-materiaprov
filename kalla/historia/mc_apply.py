# Provlikt övningsprov i Historia: flervalsfrågor om begrepp och årtal (byggs ur begreppskorten),
# fler långa frågor om orsak och konsekvens, och läget "Som provet". Kan köras flera gånger.
# Kör efter kalla/historia/apply.py och före kalla/ai/apply.py.
import os, re, json, hashlib, sys
D = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, D)
from korpus import arr
from ok_data import OK
from lek_data import LEK
from fraga_stil import STIL
from fraga_text import ART as ART_TXT, PERSON, EVENT, CUSTOM
P = os.path.join(D, '..', '..', 'historia', 'index.html')
s = open(P).read()

def rnd(seed):   # samma slump varje bygge, så sidan inte ändras i onödan
    h = int(hashlib.md5(seed.encode()).hexdigest(), 16)
    while True:
        h = (h * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        yield h >> 33

def shuffle(lst, seed):
    lst = list(lst)
    keyed = [(hashlib.md5((seed + '|' + str(i)).encode()).hexdigest(), x) for i, x in enumerate(lst)]
    return [x for k, x in sorted(keyed, key=lambda t: t[0])]

def first_sent(t):
    t = re.sub(r'\s+', ' ', t).strip()
    m = re.match(r'(.+?[.!?])(\s|$)', t)
    return (m.group(1) if m else t)

def strip(t): return re.sub(r'<[^>]+>', '', t)

s = re.sub(r'\n/\*MC-DATA-START\*/.*?/\*MC-DATA-END\*/\n', '', s, flags=re.S)

# ---- för nischade begreppskort flyttas till en egen kortlek, Fördjupning (extra), som är avslagen från början
NICHE = {'h-medeltid-delar', 'h-dogmatism', 'h-naturlag', 'h-induktion', 'h-byrakrati', 'h-deism', 'h-upl-mal',
         'h-sjuarskriget', 'h-stamp', 'h-tea', 'h-patrioter', 'h-paris', 'h-giljotin', 'h-marie-antoinette', 'h-valfardsutskottet',
         'h-metersystemet', 'h-vbs-virginia', 'h-vbs-silver', 'h-vbs-gamla-nya',
         'h-art-1487', 'h-art-1519', 'h-art-1607', 'h-art-1687', 'h-art-1750', 'h-art-1765', 'h-art-1783', 'h-art-1791', 'h-art-1804'}
out, pos = [], 0
for m in re.finditer(r'window\.KORT = \(window\.KORT \|\| \[\]\)\.concat\(', s):
    v, e = json.JSONDecoder().raw_decode(s[m.end():])
    ch = False
    for c in v:
        if c['id'] in NICHE and c['d'] != 'EXTRA':
            c['x'] = c['d']; c['d'] = 'EXTRA'; ch = True
        if c['id'] in ART_TXT and c.get('q') != ART_TXT[c['id']][0]:
            c['q'] = ART_TXT[c['id']][0]; ch = True
    if ch:
        out.append(s[pos:m.end()] + json.dumps(v, ensure_ascii=False, separators=(',', ':') if '":"' in s[m.end():m.end() + 40] else (', ', ': ')))
        pos = m.end() + e
out.append(s[pos:]); s = ''.join(out)
out, pos = [], 0
for m in re.finditer(r'window\.Q = \(window\.Q \|\| \[\]\)\.concat\(', s):
    v, e = json.JSONDecoder().raw_decode(s[m.end():])
    ch = False
    for q in v:
        if q.get('id') in STIL and q['q'] != STIL[q['id']]:
            q['q'] = STIL[q['id']]; ch = True
    if ch:
        out.append(s[pos:m.end()] + json.dumps(v, ensure_ascii=False, separators=(',', ':') if '":"' in s[m.end():m.end() + 40] else (', ', ': ')))
        pos = m.end() + e
out.append(s[pos:]); s = ''.join(out)
i = s.find('var SUBJ = ') + len('var SUBJ = '); sj, e = json.JSONDecoder().raw_decode(s[i:])
if not any(d['id'] == 'EXTRA' for d in sj['decks']):
    sj['decks'].append({'id': 'EXTRA', 'name': 'Fördjupning (extra, kommer troligen inte på provet)', 'on': False})
    s = s[:i] + json.dumps(sj, ensure_ascii=False) + s[i + e:]
i = s.find('var SUBJ = ') + len('var SUBJ = '); sj, e = json.JSONDecoder().raw_decode(s[i:])
if not any(t['id'] == 'LEK' for t in sj['topics']):
    sj['topics'].append({'id': 'LEK', 'name': 'Lektionsuppgifter (Classroom)', 'ref': 'lärarens lektionsuppgifter på Classroom', 'c': 'h'})
    s = s[:i] + json.dumps(sj, ensure_ascii=False) + s[i + e:]
K = [k for k in arr(s, 'window.KORT')]
subj = json.JSONDecoder().raw_decode(s[s.find('var SUBJ = ') + 11:])[0]
topics = {t['id'] for t in subj['topics']}

def art_topic(c):
    t = (c['s'] + ' ' + c['b']).lower(); y = re.search(r'1\d{3}', c['f']); y = int(y.group()) if y else 0
    for kw, tp in (('luther', 'REF'), ('teser', 'REF'), ('boktryck', 'REF'), ('tryckpress', 'REF'), ('copernicus', 'VET'), ('galilei', 'VET'), ('newton', 'VET'),
                   ('tyngdlag', 'VET'), ('encyklopedi', 'UPL'), ('upplysning', 'UPL'), ('virginia', 'VBS'), ('slav', 'VBS'), ('boston', 'AMR'), ('självständ', 'AMR'),
                   ('amerika', 'AMR' if y > 1700 else 'UPP'), ('bastilj', 'FRR'), ('napoleon', 'FRR'), ('generalständ', 'FRR'), ('privileg', 'FRR'), ('wien', 'FRR'),
                   ('ludvig', 'FRR'), ('skräckväld', 'FRR'), ('franska', 'FRR')):
        if kw in t: return tp
    if y >= 1789: return 'FRR'
    if 1700 <= y < 1789: return 'UPL'
    if 1500 <= y < 1700: return 'UPP' if 'jorden runt' in t or 'cortés' in t else 'VET'
    return 'UPP' if y >= 1450 else 'MED'

MC = []
cards = [c for c in K if c['d'] in topics and c.get('b')]
for c in cards:
    term = strip(c['f']).strip()
    same = [x for x in cards if x['d'] == c['d'] and x is not c] or [x for x in cards if x is not c]
    others = shuffle(same, c['id'])[:3]
    if len(others) < 3: others += shuffle([x for x in cards if x is not c and x not in others], c['id'] + 'x')[:3 - len(others)]
    desc = first_sent(c['b'])
    name = re.sub(r'\s*\([^)]*\)', '', term).strip()
    words = [w for w in re.findall(r'[A-Za-zÅÄÖåäöéü-]{4,}', name)]
    leaks = any(re.search(re.escape(w[:max(4, len(w) - 2)]), desc, re.I) for w in words)
    rev = (int(hashlib.md5(c['id'].encode()).hexdigest(), 16) % 2 == 1) and not leaks and len(desc) > 30 and c['id'] not in CUSTOM
    if c['id'] in EVENT: low = name if re.match(r'(Columbus|Boston|Wien)', name) else name[:1].lower() + name[1:]
    else: low = name if c['id'] in PERSON or name[:1] in '”"' else name[:1].lower() + name[1:]
    if rev:
        ask = 'Vem beskrivs här?' if c['id'] in PERSON else ('Vilken händelse eller företeelse beskrivs här?' if c['id'] in EVENT else 'Vilket begrepp beskrivs här?')
        opts = [name] + [re.sub(r'\s*\([^)]*\)', '', strip(x['f'])).strip() for x in others]
        q = ask + ' <i>”' + desc + '”</i>'
    else:
        opts = [desc] + [first_sent(x['b']) for x in others]
        if c['id'] in CUSTOM: q = CUSTOM[c['id']]
        elif c['id'] in PERSON: q = 'Vem var <b>' + name + '</b>?'
        elif c['id'] in EVENT: q = 'Vad var <b>' + low + '</b>?'
        else: q = 'Vad betyder <b>' + low + '</b>?'
    order = shuffle(list(range(4)), c['id'] + 'o')
    MC.append({'id': 'mc-' + c['id'], 'l': 'E', 't': c['d'], 'ty': 'mc', 'q': q, 'o': [opts[i] for i in order], 'c': order.index(0),
               'm': '<b>' + term + ':</b> ' + c['b'] + (' ' + c['c'] if c.get('c') else '')})
arts = [c for c in K if c['d'] == 'ART']
def yr(c): m = re.search(r'1\d{3}', c['f']); return int(m.group()) if m else 0
for c in arts:
    cy = set(re.findall(r'1\d{3}', c['f']))
    others = sorted([x for x in arts if x is not c and not (cy & set(re.findall(r'1\d{3}', x['f'])))], key=lambda x: abs(yr(x) - yr(c)))[:6]
    uniq = []
    for x in others:
        if all(set(re.findall(r'1\d{3}', x['f'])).isdisjoint(re.findall(r'1\d{3}', u['f'])) for u in uniq): uniq.append(x)
    others = uniq
    others = shuffle(others, c['id'])[:3]
    opts = [c['f']] + [x['f'] for x in others]
    order = shuffle(list(range(4)), c['id'] + 'o')
    MC.append({'id': 'mc-' + c['id'], 'l': 'E', 't': art_topic(c), 'ty': 'mc', 'q': ART_TXT[c['id']][1] if c['id'] in ART_TXT else 'När hände det här? <b>' + c['s'] + '</b>',
               'o': [opts[i] for i in order], 'c': order.index(0), 'm': '<b>' + c['f'] + ':</b> ' + c['b']})

BASE = {q['id']: q for q in arr(s, 'window.Q')}
OK = [dict(o, q=STIL.get(o['id'], o['q'])) for o in OK]
LQ = []
for n, x in enumerate(LEK, 1):
    b = BASE.get(x.get('src'), {})
    LQ.append({'id': 'lek%d' % n, 'l': x.get('l', b.get('l', 'E')), 't': 'LEK', 'ty': 'open', 'q': x['q'], 'm': x.get('m', b.get('m')), 'p': x.get('p', b.get('p'))})
    assert LQ[-1]['m'] and LQ[-1]['p'], x
data = 'window.Q = (window.Q || []).concat(' + json.dumps(MC + OK + LQ, ensure_ascii=False) + ');\n'
m = list(re.finditer(r'window\.Q = \(window\.Q \|\| \[\]\)\.concat\(', s))[-1]
v, e = json.JSONDecoder().raw_decode(s[m.end():])
end = s.find(';', m.end() + e) + 1
s = s[:end] + '\n/*MC-DATA-START*/\n' + data + '/*MC-DATA-END*/\n' + s[end:]

def rep(old, new):
    global s
    if new in s: return
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)

s = s.replace('Vilken tror du var viktigast, och varför?', 'Vilken av förändringarna var viktigast? Motivera med historiska fakta.')
# ---- poäng ----
rep("""  if (it.q.ty === 'num') return numOk(it) ? 1 : 0;
  return it.g.filter(Boolean).length;""", """  if (it.q.ty === 'num') return numOk(it) ? 1 : 0;
  if (it.q.ty === 'mc') return it.text === String(it.q.c) ? 1 : 0;
  return it.g.filter(Boolean).length;""")
# ---- svarsrutan ----
rep("""function renderAnswer(it) {
  var q = it.q, box = $('q-answer'), el;
  box.innerHTML = '';
  if (q.ty === 'open') {""", """function renderAnswer(it) {
  var q = it.q, box = $('q-answer'), el;
  box.innerHTML = '';
  if (q.ty === 'mc') {
    var fs = document.createElement('fieldset');
    fs.className = 'opts mcq';
    fs.innerHTML = '<legend class="sr">Välj ett svar</legend>' + q.o.map(function (o, i) {
      var cls = it.done ? (i === q.c ? ' mc-right' : (String(i) === it.text ? ' mc-wrong' : '')) : '';
      return '<label class="choice' + cls + '" for="mc-' + i + '"><input type="radio" name="mc" id="mc-' + i + '" value="' + i + '"' +
        (String(i) === it.text ? ' checked' : '') + (it.done ? ' disabled' : '') + '><span>' + o + '</span></label>';
    }).join('');
    fs.addEventListener('change', function (e) {
      if (!e.target || e.target.name !== 'mc' || it.done) return;
      it.text = e.target.value;
      if (run.mode === 'train') reveal();
    });
    box.appendChild(fs);
    return;
  }
  if (q.ty === 'open') {""")
# ---- facit ----
rep("""  if (q.ty === 'num') {
    var ok = numOk(it), has = answered(it);""", """  if (q.ty === 'mc') {
    var okm = it.text === String(q.c);
    html += '<p class="verdict ' + (okm ? 'ok' : 'bad') + '">' + (okm ? '✓ Rätt svar' : (answered(it) ? '✗ Fel svar' : 'Du valde inget svar')) + '</p>';
    if (!okm) html += '<p><b>Rätt svar:</b> ' + q.o[q.c] + '</p>';
    html += '<div class="model">' + q.m + '</div>';
  } else if (q.ty === 'num') {
    var ok = numOk(it), has = answered(it);""")
# ---- genomgången efter provet ----
rep("""  var yours = has ? '<div class="yours">' + escapeHtml(it.text) + (q.ty === 'num' ? sep(q) + escapeHtml(q.unit) : '') + '</div>' : '<p class="muted">Du skrev inget svar.</p>';
  var body = '<h3>Ditt svar</h3>' + yours;
  if (q.ty === 'num') {""", """  var yours = has ? '<div class="yours">' + (q.ty === 'mc' ? q.o[+it.text] : escapeHtml(it.text) + (q.ty === 'num' ? sep(q) + escapeHtml(q.unit) : '')) + '</div>' : '<p class="muted">Du skrev inget svar.</p>';
  var body = '<h3>Ditt svar</h3>' + yours;
  if (q.ty === 'mc') {
    body += '<h3>Rätt svar</h3><p>' + q.o[q.c] + '</p><p>' + q.m + '</p>';
  } else if (q.ty === 'num') {""")
# ---- läget "Som provet" ----
rep("""<label class="choice" for="len-all"><input type="radio" name="len" id="len-all" value="all"><span id="len-all-text">Alla frågor</span></label>""",
    """<label class="choice" for="len-all"><input type="radio" name="len" id="len-all" value="all"><span id="len-all-text">Alla frågor</span></label>
          <label class="choice" for="len-prov"><input type="radio" name="len" id="len-prov" value="prov"><span><b>Som provet</b> (10 flerval, 4 korta och 3 långa skrivfrågor)</span></label>""")
rep("""function lenFits(len, total) {
  return len === 'all' || parseInt(len, 10) <= total;""", """function lenFits(len, total) {
  return len === 'all' || len === 'prov' || parseInt(len, 10) <= total;""")
rep("""  begin(pick(pool, countFor(effLen(pool.length), pool.length)), S.mode, 'normal');""",
    """  if (S.len === 'prov') { begin(provLike(S.topics), S.mode, 'normal'); return; }
  begin(pick(pool, countFor(effLen(pool.length), pool.length)), S.mode, 'normal');""")
rep("""/* ---------- scoring ---------- */""", """// Som provet: flervalsfrågor om begrepp först, sedan korta skrivfrågor och sist långa frågor där minst två handlar om orsak och konsekvens.
function provLike(topics) {
  var inT = BANK.filter(function (q) { return topics.indexOf(q.t) !== -1; }), OC = /orsak|konsekvens|följd|ledde|ledde till|varför|bidrog/i;
  var mc = pick(inT.filter(function (q) { return q.ty === 'mc'; }), 10),
    sh = pick(inT.filter(function (q) { return q.ty === 'open' && q.l === 'E'; }), 4),
    longAll = inT.filter(function (q) { return q.ty === 'open' && q.l !== 'E'; }),
    oc = pick(longAll.filter(function (q) { return OC.test(q.q); }), 2),
    rest = pick(longAll.filter(function (q) { return oc.indexOf(q) < 0; }), 3 - oc.length);
  return mc.concat(sh, oc, rest);
}

/* ---------- scoring ---------- */""")
css = """/*MC-CSS-START*/
.mcq{display:grid;gap:.5rem;border:0;margin:0;padding:0}
.mcq .choice{align-items:flex-start;line-height:1.45}
.mcq .choice.mc-right{border-color:var(--ok,#1a7f45);background:color-mix(in srgb,var(--ok,#1a7f45) 10%,transparent)}
.mcq .choice.mc-wrong{border-color:var(--bad,#b42318);background:color-mix(in srgb,var(--bad,#b42318) 8%,transparent)}
/*MC-CSS-END*/
"""
s = re.sub(r'/\*MC-CSS-START\*/.*?/\*MC-CSS-END\*/\n', '', s, flags=re.S)
k = s.find('/*GLAS-START'); s = s[:k] + css + s[k:]
open(P, 'w').write(s)
print('ok', len(MC), 'flerval,', len(OK), 'långa frågor om orsak och konsekvens,', len(LQ), 'lektionsuppgifter')
