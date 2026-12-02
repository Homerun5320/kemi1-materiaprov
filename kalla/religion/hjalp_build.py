# Bygger Joels AI-hjälp för Religion av Historias hjälpmotor + Religion-sidans eget material. Kan köras flera gånger.
import os, re, json, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
sys.path.insert(0, os.path.join(R, 'kalla', 'historia'))
from korpus import build as build_corpus, arr

H = open(os.path.join(R, 'historia', 'index.html')).read()
P = os.path.join(R, 'religion', 'index.html')
s = open(P).read()

def cut(src, a, b):
    i = src.find(a); j = src.find(b, i + 1)
    assert i >= 0 and j > i, (a[:40], b[:40])
    return src[i:j]

def fold(t):
    t = t.lower()
    for x, y in (('å', 'a'), ('ä', 'a'), ('ö', 'o'), ('é', 'e'), ('ü', 'u')):
        t = t.replace(x, y)
    t = re.sub(r'<[^>]+>', ' ', t)
    t = re.sub(r'[^a-z0-9]+', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()

# ---- ta bort tidigare bygge ----
s = re.sub(r'/\*HJALP-CSS-START\*/.*?/\*HJALP-CSS-END\*/\n', '', s, flags=re.S)
s = re.sub(r'<!--HJALP-HTML-START-->.*?<!--HJALP-HTML-END-->\n', '', s, flags=re.S)
s = re.sub(r'/\*HJALP-JS-START\*/.*?/\*HJALP-JS-END\*/\n', '', s, flags=re.S)

# ---- CSS ----
a = H.find('/* ---------- kemihjälp och feedback ---------- */')
e = min(x for x in [H.find(m, a) for m in ['/*BILD-CSS-START*/', '/*RATT', '/*GLAS-START', '</style>']] if x > 0)
css = H[a:e].replace('kemihjälp och feedback', 'AI-hjälp')
k = s.find('/*RATT-CSS-START*/') if '/*RATT-CSS-START*/' in s else s.find('/*GLAS-START')
s = s[:k] + '/*HJALP-CSS-START*/\n' + css + '/*HJALP-CSS-END*/\n' + s[k:]

# ---- HTML: knappen och rutan ----
html = H[H.find('<button class="help-fab"'):H.find('</dialog>') + len('</dialog>')]
html = (html.replace('ur Historia 1a1', 'ur Religion 1').replace('om historia', 'om religion')
        .replace('Joels AI-hjälp svarar med färdiga förklaringar ur Religion 1 som finns inbyggda i sidan. Den är ingen AI-chatt som skriver egna svar, och inget du skriver här skickas någonstans.',
                 'Joels AI-hjälp svarar kort med förklaringar ur sidans eget material, så den hittar inte på något. Ställ följdfrågor som ”varför då?”, ”ge ett exempel” eller ”förklara enklare”, skriv ”testa mig” för att bli förhörd eller ”har jag rätt?” under ett prov. Inget du skriver skickas någonstans.'))
main_script = s.find('<script>', s.find('</main>'))
s = s[:main_script] + '<!--HJALP-HTML-START-->\n' + html + '\n<!--HJALP-HTML-END-->\n' + s[main_script:]

# ---- kunskapsbas ur begreppskort och Läs ----
K = arr(s, 'window.KORT')
subj = json.JSONDecoder().raw_decode(s[s.find('var SUBJ = ') + 11:])[0]
topics = {t['id'] for t in subj['topics']}
entries, by_deck = [], {}
for c in K:
    by_deck.setdefault(c['d'], []).append('k-' + c['id'])
for c in K:
    term = re.sub(r'\s*\([^)]*\)', '', c['f']).strip()
    paren = re.findall(r'\(([^)]*)\)', c['f'])
    keys = [fold(term)] + [fold(p) for p in paren] + [fold(x) for x in c.get('a', [])]
    if c['d'] == 'FAK': keys += [fold(c.get('s', ''))] if c.get('s') else []
    keys = [x for i, x in enumerate(keys) if x and x not in keys[:i]]
    ans = c['b'] + (' ' + c['c'] if c.get('c') else '')
    rel = [x for x in by_deck[c['d']] if x != 'k-' + c['id']][:3]
    entries.append(('k-' + c['id'], c['d'] if c['d'] in topics else 'JMF', c['f'], keys, ans, rel))
EXTRA = {  # fler sätt att fråga om avsnitten i Läs
 'Syn på Gud': ['syn pa gud', 'gudsbild', 'hur ser religionerna pa gud', 'jamfor gud', 'gud i judendom kristendom och islam'],
 'Jesus och Messias': ['syn pa jesus', 'hur ser religionerna pa jesus', 'jesus i islam', 'jesus i judendomen', 'messias i religionerna'],
 'Skrifter': ['heliga skrifter', 'jamfor skrifterna', 'skrifterna i religionerna'],
 'Hur man ska leva': ['hur ska man leva', 'regler for livet', 'jamfor hur man lever', 'etik i religionerna'],
 'Offer, förlåtelse och frälsning': ['forlatelse', 'fralsning', 'synd och forlatelse', 'offer i religionerna'],
 'Likheter och skillnader inom religionerna': ['skillnader inom religionerna', 'inom eller mellan', 'likheter och skillnader', 'riktningar i religionerna'],
 'Så svarar du på provet': ['hur svarar man', 'svara pa provet', 'jamforelsefragan', 'tips infor provet', 'hur far man a', 'provet'],
 'Checklista: vad ska du kunna?': ['checklista', 'vad ska jag kunna', 'vad kommer pa provet'],
}
topic_start = {}
for m in re.finditer(r'<article class="las(?: t-(\w+))?" id="(las-\d+)"[^>]*>(.*?)</article>', s, flags=re.S):
    tp, aid, body = m.groups()
    h2 = re.sub(r'<[^>]+>', '', re.search(r'<h2[^>]*>(?:<span[^>]*>[^<]*</span>)?(.*?)</h2>', body).group(1)).strip()
    parts = re.split(r'<h3>(.*?)</h3>', body[body.find('</h2>') + 5:])
    secs = [(h2, parts[0])] + [(re.sub(r'<[^>]+>', '', parts[i]).strip(), parts[i + 1]) for i in range(1, len(parts), 2)]
    ids = []
    for n, (h, b) in enumerate(secs):
        ps = re.findall(r'<p(?! class="lasgo")[^>]*>(.*?)</p>', b, flags=re.S) + ['<br>'.join(re.findall(r'<li>(.*?)</li>', b, flags=re.S))]
        ans = ' '.join(x.strip() for x in ps if re.sub(r'<[^>]+>', '', x).strip())
        if not ans: continue
        eid = aid + '-' + str(n)
        title = h
        keys = [fold(h)] + ([fold(h + ' ' + h2.split(':')[0])] if n else []) + EXTRA.get(h, [])
        entries.append((eid, tp or 'JMF', title, keys, ans, []))
        ids.append(eid)
    for i, eid in enumerate(ids):
        for j, en in enumerate(entries):
            if en[0] == eid: entries[j] = en[:5] + ([x for x in ids if x != eid][:3],)
    if tp and tp not in topic_start and ids: topic_start[tp] = ids[0]
def jq(x): return "'" + x.replace('\\', '\\\\').replace("'", "\\'").replace('\n', ' ') + "'"
kjs = '/* ---------- Kunskapsbas: byggd ur Religion-sidans begreppskort och Läs ---------- */\n' + '\n'.join(
    'K(%s, %s, %s,\n  %s,\n  %s,\n  %s);' % (jq(i), jq(t), jq(h), jq('|'.join(k)), jq(a), jq('|'.join(r))) for i, t, h, k, a, r in entries) + '\n\n'

# ---- motorn ur Historia ----
A = cut(H, '/* ---------- Historiahjälp: grundstommen', '/* ---------- Kunskapsbas: kursen')
A = re.sub(r"var HISTW = \(.*?\)\.split\(' '\);", """var HISTW = ('religion religioner religios gud gudar guds judendom judendomen judar judisk kristendom kristendomen kristen kristna islam muslim muslimer muslimsk ' +
  'koran koranen bibel bibeln tora talmud tanak jesus muhammed abraham mose david messias treenighet treenigheten profet profeten sharia sunni shia ' +
  'katolsk katolska katoliker protestant protestanter protestantism ortodox ortodoxa kyrka kyrkan moske synagoga bon be fasta ramadan mecka hajj sabbat kosher ' +
  'monoteism polyteism bibelsyn bokstavstrogen bokstavstroende liberal fundamentalism fundamentalist sakrament nattvard dop helgon pave paven luther frälsning ' +
  'fralsning offer synd synder forlatelse paradis dimension dimensioner wibeck abrahamitiska varldsreligion varldsreligioner skrift skrifter ' +
  'aktenskap samkonade homosexualitet kvinnosyn sekular helig heliga pelare pelarna umma kalif imam rabbin prast').split(' ');""", A, flags=re.S)
A = A.replace('Historiahjälp', 'Religionshjälp')
eng = cut(H, '/* ---------- Kemihjälp: sökmotor', '/* ---------- Hjälpen: sökning i hela materialet')
cps = cut(H, '/* ---------- Hjälpen: sökning i hela materialet', '/* ---------- Historiahjälp: svarslogik')
D = cut(H, '/* ---------- Historiahjälp: svarslogik', '/* ---------- Historiahjälp: rutan i sidan')
D = re.sub(r'var HELP_EXAMPLES = \[.*?\];', """var HELP_EXAMPLES = [
  'Vad är monoteism?',
  'Vad är skillnaden mellan bokstavstrogen och liberal bibelsyn?',
  'Vilka är islams fem pelare?',
  'Vad är treenigheten?',
  'Vad är skillnaden mellan sunni och shia?',
  'Hur ser de tre religionerna på Jesus?',
  'Vad är Talmud?',
  'Vad kännetecknar katolska kyrkan?',
  'Vad är de sju dimensionerna?',
  'Hur svarar man på jämförelsefrågan?'
];""", D, flags=re.S)
D = re.sub(r'var TOPIC_START = \{[^}]*\};', 'var TOPIC_START = ' + json.dumps(topic_start) + ';', D)
D = re.sub(r'var TL = \[.*?\n\];', 'var TL = [];', D, flags=re.S)
D = D.replace('Historiahjälp', 'Religionshjälp')
E = H[H.find('/* ---------- Historiahjälp: rutan i sidan'):]
E = E[:E.find('</script>')]
E = E.replace('Historiahjälp', 'Religionshjälp')
TXT = [
 ('Det där verkar vara historia, men det finns inte med i det jag kan (Historia 1a1: medeltiden och renässansen, globaliseringen, reformationen och boktryckarkonsten, vetenskapliga revolutionen, upplysningen och revolutionerna i Amerika och Frankrike). Fråga din lärare eller läs i ditt kursmaterial.',
  'Det där verkar vara religion, men det finns inte med i det jag kan (Religion 1: begrepp och bibelsyn, judendomen, kristendomen, islam och jämförelser mellan dem). Fråga din lärare eller läs i ditt kursmaterial.'),
 ('Hej! Fråga mig om Historia 1a1: medeltiden och renässansen, upptäcktsresorna, reformationen, vetenskapliga revolutionen, upplysningen eller revolutionerna i Amerika och Frankrike. Skriv en fråga eller välj ett exempel.',
  'Hej! Fråga mig om Religion 1: bibelsyn, judendomen, kristendomen, islam eller hur de tre religionerna liknar och skiljer sig från varandra. Skriv en fråga eller välj ett exempel.'),
 ('en enkel historiehjälp som körs helt i din webbläsare: jag söker i färdiga förklaringar som hör till Historia 1a1.', 'en enkel religionshjälp som körs helt i din webbläsare: jag söker i förklaringarna på den här sidan.'),
 ('Jag svarar bara på frågor om Historia 1a1. Fråga till exempel något om feodalism, upptäcktsresorna, reformationen, upplysningen eller franska revolutionen.',
  'Jag svarar bara på frågor om Religion 1. Fråga till exempel om monoteism, bibelsyn, de fem pelarna, treenigheten eller skillnaden mellan sunni och shia.'),
 ('Jag kan också jämföra två saker, till exempel "skillnad mellan rationalism och empirism".', 'Jag kan också jämföra två saker, till exempel "skillnad mellan sunni och shia".'),
 ('en enkel historiehjälp för Historia 1a1. Jag svarar på frågor om begrepp, personer, orsaker och följder, och på vad som hände ett visst år, i stoffet från medeltiden till franska revolutionen.',
  'en enkel religionshjälp för Religion 1. Jag svarar på frågor om begrepp, personer, skrifter och riktningar i judendom, kristendom och islam.'),
]
for o, n in TXT:
    A = A.replace(o, n); D = D.replace(o, n); E = E.replace(o, n); eng = eng.replace(o, n); cps = cps.replace(o, n)
tail = '}catch(err){/* helper unavailable */}\n})();\n})();\n'
assert E.endswith(tail), repr(E[-80:])
E = E[:-len(tail)]
extra = '' if 'function lower(' in s else "function lower(s) { s = String(s || ''); return s.charAt(0).toLowerCase() + s.slice(1); }\n"
js = '/*HJALP-JS-START*/\n(function(){\ntry{\n' + extra + 'var CORPUS = [];\n' + A + kjs + eng + cps + D + E + '}catch(err){/* helper unavailable */}\n})();\n/*HJALP-JS-END*/\n'
end = s.find('</script>', main_script + len('<!--HJALP-HTML-START-->\n' + html + '\n<!--HJALP-HTML-END-->\n'))
close = s.rfind('\n})();\n', 0, end) + 1   # sista raden i sidans stora funktion
s = s[:close] + js + s[close:]
# korpusen byggs av den färdiga sidan
corp = build_corpus(s)
s = s.replace('var CORPUS = [];\n', 'var CORPUS = ' + json.dumps(corp, ensure_ascii=False) + ';\n', 1)
open(P, 'w').write(s)
print('ok', len(entries), 'poster', len(corp), 'korpus', topic_start)
