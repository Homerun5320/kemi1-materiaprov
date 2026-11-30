# Lägger in innehållet ur läroboken (s. 44–45, 58–71) i historia/index.html. Kan köras flera gånger.
import os, re, json, html as H
from bok_data import TOPIC, Q, KORT

D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, '..', '..', 'historia', 'index.html')
s = open(P).read()

def once(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, (s.count(a), a[:80])
    s = s.replace(a, b)

def block(name, content, anchor):
    """Ersätt/lägg in innehåll mellan markörer, före anchor."""
    global s
    st, en = '/*' + name + '-START*/', '/*' + name + '-END*/'
    s = re.sub(re.escape(st) + r'.*?' + re.escape(en) + r'\n', '', s, flags=re.S)
    assert s.count(anchor) == 1, anchor
    s = s.replace(anchor, st + '\n' + content + en + '\n' + anchor)

def hblock(name, content, anchor, after=False):
    global s
    st, en = '<!--' + name + '-START-->', '<!--' + name + '-END-->'
    s = re.sub(r'\s*' + re.escape(st) + r'.*?' + re.escape(en), '', s, flags=re.S)
    assert s.count(anchor) == 1, anchor
    blk = st + '\n' + content + '\n' + en
    s = s.replace(anchor, (anchor + '\n' + blk) if after else (blk + '\n' + anchor))

# ---------- 1. Nytt område VBS i SUBJ ----------
i = s.find('var SUBJ = ') + len('var SUBJ = ')
subj, e = json.JSONDecoder().raw_decode(s[i:])
subj['topics'] = [t for t in subj['topics'] if t['id'] != 'VBS']
subj['decks'] = [t for t in subj['decks'] if t['id'] != 'VBS']
k = [t['id'] for t in subj['topics']].index('UPP') + 1
subj['topics'].insert(k, TOPIC)
subj['decks'].insert(k, {"id": "VBS", "name": TOPIC['name'], "on": True})
s = s[:i] + json.dumps(subj, ensure_ascii=False) + s[i + e:]

if '.t-VBS{' not in s:
    once('.t-REF{--c:var(--s-g)}', '.t-VBS{--c:var(--s-o)}\n.t-REF{--c:var(--s-g)}')

# ---------- 2. Frågor och kort ----------
# Triangelhandelskortet flyttas till det nya området och får bokens beskrivning.
i = s.find('"id":"h-triangelhandel"')
assert i > 0
j = s.find('}', i)
s = s[:i] + ('"id":"h-triangelhandel","d":"VBS","f":"Triangelhandel","a":["triangelhandel","triangelhandeln"],'
             '"b":"Handeln över Atlanten på 1600- och 1700-talet: vapen, tyger och metallföremål från Europa byttes mot slavar i Västafrika, slavarna fördes till Amerika, och socker, tobak och pälsar skeppades till Europa.",'
             '"c":"Slavarna arbetade på plantagerna i Amerika. Handeln drog in Afrika i världsekonomin och gjorde plantageägare och handelsmän rika."') + s[j:]

ids = {x['id'] for x in Q} | {x['id'] for x in KORT}
qjs = 'window.Q = (window.Q || []).concat(' + json.dumps(Q, ensure_ascii=False) + ');\n'
kjs = 'window.KORT = (window.KORT || []).concat(' + json.dumps(KORT, ensure_ascii=False) + ');\n'
s = re.sub(r'\n/\*BOK-(DATA|Q|K)-START\*/.*?/\*BOK-(DATA|Q|K)-END\*/\n', '', s, flags=re.S)
def after_last(name, tag, js):
    global s
    m = list(re.finditer(re.escape(name) + r' = \(window\.\w+ \|\| \[\]\)\.concat\(', s))[-1]
    v, e = json.JSONDecoder().raw_decode(s[m.end():])
    end = s.find(';', m.end() + e) + 1
    s = s[:end] + '\n/*' + tag + '-START*/\n' + js + '/*' + tag + '-END*/\n' + s[end:]
after_last('window.Q', 'BOK-Q', qjs)
after_last('window.KORT', 'BOK-K', kjs)

# ---------- 3. Läs ----------
def P_(t): return '        <p>' + t + '</p>'
def H3(t): return '        <h3>' + t + '</h3>'

UPP_BOK = '\n'.join([
 H3('Ur boken: mot en ny tid'),
 P_('Mot slutet av medeltiden var handeln med siden, kryddor och andra lyxvaror från Indien och Kina mest lönsam. Men vägen dit, bland annat <b>sidenvägen</b> genom Asien, kontrollerades av araber och turkar, så européerna sökte nya sjövägar. Bartolomeu <b>Diaz</b> seglade runt Afrikas sydspets 1487–88, Vasco da Gama nådde Indien 1497–99 och Columbus nådde Amerika 1492. <b>Magellans</b> expedition 1519–1522 blev den första som seglade jorden runt, men Magellan dog själv under färden.'),
 P_('Under 1500-talet besegrade spanjorerna aztekerna och inkariket. <b>Cortés</b> landsteg i Mexiko 1519, och många trodde att han var guden Quetzalcóatl. För ursprungsbefolkningen blev mötet en katastrof: de saknade motståndskraft mot européernas sjukdomar, och folkmängden minskade med omkring <b>90 % på drygt 100 år</b>. Samtidigt blev kungarna i Europa mäktigare. De ökade kontrollen över skatter och befolkning och tog ut tullar på handeln, och pengarna gick till allt större arméer och fler krig.'),
])

VBS_ART = '''      <article class="las t-VBS" id="las-10" aria-labelledby="las-10-h">
        <h2 id="las-10-h"><span class="ntile" aria-hidden="true">3</span>Världsdelarna binds samman</h2>
        <p>Under 1600- och 1700-talen knöts världen samman i ett nätverk av handel och kontakter. Viktigast var <b>triangelhandeln</b>: vapen, tyger och metallföremål skeppades från Europa till Västafrika och byttes mot slavar, slavarna fördes över Atlanten till Amerika, och därifrån såldes socker, tobak, kaffe och pälsar till Europa.</p>
        <h3>Amerika: urinvånare, nybyggare och slavar</h3>
        <p>Portugal styrde Brasilien och Spanien resten av Syd- och Mellanamerika. I Nordamerika och Karibien hade främst Frankrike och Storbritannien kolonier. Européerna kontrollerade oftast bara kusterna och de stora floderna, och längre in i landet förblev många folk självständiga. Samtidigt skedde ett <b>kulturutbyte</b>: hästen var okänd i Amerika före Columbus men spreds på 1600-talet från Mexiko till prärierna, där den användes i krig och för bisonjakt. Vita handelsmän sålde ylletyger, vapen och metallföremål och fick betalt i pälsar.</p>
        <p>1607 grundades Virginia, det första engelska nybyggarsamhället. I norr bedrev nybyggarna familjejordbruk, men längre söderut anlade man <b>plantager</b>, stora odlingar av en enda gröda för export, främst tobak och sockerrör. De krävde mycket arbete, européerna ville inte arbeta i hettan och de flesta av ursprungsbefolkningen vid kusterna hade dött av sjukdomar. Lösningen blev slavar från Afrika.</p>
        <h3>Afrika under slavhandeln</h3>
        <p>Européerna grundade få kolonier i Afrika, eftersom sjukdomar som malaria och gula febern gjorde det farligt. Köpmännen bytte i stället vapen, tyger och glaspärlor mot guld och slavar vid kusten. Hövdingar som samarbetade fick gevär och kunde röva fler slavar från grannfolken, och folk som inte deltog gick under. I slutet av 1700-talet skeppades över 60 000 afrikaner om året, och totalt fördes över <b>12 miljoner</b> människor över Atlanten 1525–1870.</p>
        <p>Att så få protesterade berodde på att slaveri inte var nytt och att många tjänade på handeln: hövdingen, slavhandlaren, plantageägaren och konsumenten i Europa. Européerna lugnade sitt samvete med att de människor de köpte redan var slavar.</p>
        <h3>Asien: den gamla världens centrum</h3>
        <p>Rikedomarna i Indien och Kina var det som först lockade ut européerna på haven: kryddor och siden, senare te, bomullstyger och porslin. Européerna hade inga varor som intresserade kineserna och betalade därför med <b>silver</b> från Sydamerika. Kina var på flera sätt mer avancerat än Europa, en fjärdedel av jordens befolkning lydde under Kinas kejsare och ännu i mitten av 1700-talet stod Asien för två tredjedelar av världsekonomin. Men när de globala kontakterna ökade växte Europas styrka, och Västeuropa blev ”världens nav” där rikedomar, kunskaper och handel samlades.</p>
        <p class="lasgo"><button class="btn" type="button" data-kdeck="VBS">Öva begreppen: Världsdelarna binds samman</button> <button class="linkbtn" type="button" data-top>Till innehållet</button></p>
      </article>'''

REF_BOK = '\n'.join([H3('Ur boken: kungarna och kyrkan'),
 P_('Luther fick stöd av kungar som ville minska kyrkans makt och komma åt dess rikedomar. Protestanterna blev starkast i norra Europa, och där bildades <b>statskyrkor</b> som var underordnade kungen.')])

UPL_BOK = '\n'.join([
 H3('Ur boken: förnuft, framsteg, nytta och tolerans'),
 P_('Galilei hade visat att planeterna kretsar kring solen och inte kring jorden, och Newton hade upptäckt tyngdlagen och beskrivit universum som ett självgående maskineri. Kanske hade Gud satt igång det och sedan lämnat världen i människornas händer. Kunskap skulle vara till <b>nytta</b>: den franska <b>Encyklopedin</b> (35 volymer, 1750–1781) var full av praktiska instruktioner för jordbruk och hantverk. Man trodde också på <b>yttrandefrihet och tolerans</b>, för det var i öppna diskussioner som förnuftet skulle segra. Ur detta föddes <b>framstegstanken</b>, idén att människan kan förändra världen med upptäckter och ny teknik.'),
 H3('Ur boken: hur ska landet styras?'),
 P_('Upplysningen tog avstånd från idén att kungen fått sin makt från Gud. Enligt idén om ett <b>samhällskontrakt</b> hade folket gett makten till de styrande, som i gengäld skulle skydda allas rätt till liv, frihet och egendom. Kränkte staten de rättigheterna fick folket göra uppror, menade <b>John Locke</b>. <b>Rousseau</b> gick längst: folket måste delta i alla beslut. <b>Voltaire</b> tyckte att det var farligt att ge folket mer makt och ville i stället påverka kungarna.'),
 P_('Nästan alla upplysningsfilosofer var män. <b>Mary Wollstonecraft</b> kritiserade att människans rättigheter i praktiken betydde männens rättigheter. Hon menade att kvinnor hade samma förmåga som män och skulle få utbildning och frihet, och hennes tankar blev viktiga för feminismen.'),
])

AMR_BOK = '\n'.join([H3('Ur boken'),
 P_('England hade haft kolonier i Nordamerika sedan 1607. Amerikanerna fick inte producera varor som konkurrerade med britternas, förbjöds handla med andra länder och fick inte sitta i det brittiska parlamentet. De gjorde uppror 1776 och blev självständiga efter åtta års krig. De utgick från upplysningens tanke att staten måste grunda sig på medborgarnas samtycke. Självständighetsförklaringen säger att alla människor är skapade lika med rätt till ”liv, frihet och strävan efter lycka”, men ursprungsbefolkningen och slavarna fick inte del av rättigheterna, och bland de vita fick bara männen rösta.')])

FRR_BOK = '\n'.join([
 H3('Ur boken: ett land i kris'),
 P_('Frankrike var Europas ledande makt, med hovet i Versailles och Europas största armé. Men stödet till den amerikanska revolutionen hade tömt statskassan, och skördarna slog fel. Adeln och prästerna vägrade betala mer skatt och krävde att generalständerna skulle kallas in, vilket inte skett på 150 år. Tredje ståndet företrädde 95 % av befolkningen men hade bara en röst av tre. <b>Bakomliggande orsaker</b> är de stora skeendena, som det ojämlika samhället, upplysningen och kriget i Amerika. <b>Utlösande orsaker</b> är händelserna som satte igång revolutionen, som missväxten, skattehöjningen och att generalständerna kallades in.'),
 H3('Ur boken: revolutionen fördjupas och tar slut'),
 P_('I augusti 1789 avskaffades adelns och prästernas privilegier, och alla blev <b>medborgare</b>, lika inför lagen. Bönderna fick köpa loss jorden de brukade. Författningen 1791 gav omkring tre fjärdedelar av de vuxna männen rösträtt. <b>Olympe de Gouges</b> skrev en deklaration om kvinnans rättigheter, men kvinnlig rösträtt övervägdes inte ens. Från våren 1792 var Frankrike i krig med nästan hela Europa. 1793 avrättades kungen och Marie-Antoinette, och republiken införde allmän rösträtt för män, allmän värnplikt och gratis skolgång. Under skräckväldet, som <b>Välfärdsutskottet</b> med Robespierre ledde, dödades omkring 40 000 människor. I december 1799 tog Napoleon makten, och 1804 blev han kejsare.'),
 H3('Ur boken: revolutionens betydelse'),
 P_('Vid <b>Wienkongressen 1815</b> kom Europas kungar överens om att hindra nya revolutioner, och mycket återgick till det gamla. Ändå blev Europa aldrig sig likt: bönderna i Frankrike var fria, tanken på folket som medborgare spreds och kungarnas, adelns och kyrkans makt var inte längre självklar. På <b>Haiti</b> gjorde slavarna uppror och bildade en republik, de första före detta slavarna som tog makten, och Spaniens och Portugals kolonier i Amerika blev fria. Meter, kilo och liter spreds över världen.'),
])

def into_article(aid, content, before='        <p class="lasgo">'):
    global s
    a = s.find('id="' + aid + '"'); assert a > 0
    b = s.find(before, a); c = s.find('</article>', a); assert 0 < b < c
    s = s[:b] + content + '\n' + s[b:]

# ta bort tidigare inlagt bokinnehåll
s = re.sub(r'<!--BOK-LAS-START-->\n.*?<!--BOK-LAS-END-->\n', '', s, flags=re.S)
s = re.sub(r'\n?<!--BOK-ART-START-->.*?<!--BOK-ART-END-->', '', s, flags=re.S)
wrap = lambda c: '<!--BOK-LAS-START-->\n' + c + '\n<!--BOK-LAS-END-->'
into_article('las-2', wrap(UPP_BOK))
into_article('las-3', wrap(REF_BOK))
into_article('las-5', wrap(UPL_BOK))
into_article('las-6', wrap(AMR_BOK))
into_article('las-7', wrap(FRR_BOK))
a = s.find('<article class="las t-REF" id="las-3"')
s = s[:a] + '<!--BOK-ART-START-->\n' + VBS_ART + '\n\n      <!--BOK-ART-END-->' + s[a:]

# innehållsförteckning och synliga nummer
order = ['las-1', 'las-2', 'las-10', 'las-3', 'las-4', 'las-5', 'las-6', 'las-7', 'las-8', 'las-9']
names = {}
for aid in order:
    m = re.search(r'id="' + aid + r'-h"><span class="ntile" aria-hidden="true">\d+</span>([^<]+)</h2>', s)
    names[aid] = m.group(1)
for n, aid in enumerate(order, 1):
    s = re.sub(r'(id="' + aid + r'-h"><span class="ntile" aria-hidden="true">)\d+(</span>)', r'\g<1>' + str(n) + r'\g<2>', s)
toc = '\n'.join('          <li><a href="#%s">%s</a></li>' % (aid, names[aid]) for aid in order)
s = re.sub(r'(<nav class="toc" aria-label="Innehåll">\s*<ol>\n).*?(\n\s*</ol>)', lambda m: m.group(1) + toc + m.group(2), s, count=1, flags=re.S)

# introtext
old_intro = re.search(r'(<h1 id="las-h" tabindex="-1">Läs</h1>\s*<p>)(.*?)(</p>)', s, flags=re.S)
intro = ('En sammanfattning med egna ord av genomgångarna och bokens kapitel (s. 44–45 och 58–71), i samma ordning som lektionerna. '
         'Provet gäller det moderna samhällets framväxt, främst tidigmodern tid och franska revolutionen, men också kyrkans roll under medeltiden, feodalism och ståndssamhälle. '
         'Stycken märkta ”Ur boken” bygger på läroboken. Läs ett avsnitt och öva sedan på begreppen med korten.')
s = s[:old_intro.start(2)] + intro + s[old_intro.end(2):]

# checklista
CL = {
 '2': 'Den första globaliseringen: sidenvägen, Diaz, Columbus, Vasco da Gama, Magellan, Cortés, orsaker, massdöden i Amerika, Columbus Day och eurocentrism',
 '5': 'Upplysningens huvudidéer (förnuft, tolerans, nytta, framstegstanke), Galilei och Newton, Encyklopedin, samhällskontraktet och Locke, Voltaire, Montesquieu, Rousseau och Mary Wollstonecraft',
 '6': 'Amerikanska revolutionen: de tretton kolonierna, orsakerna till upproret, ”no taxation without representation”, Boston Tea Party och vilka som fick rättigheterna 1776',
 '7': 'Franska revolutionen: ståndssamhället, krisen, bakomliggande och utlösande orsaker, generalständerna, nationalförsamlingen, bollhuseden, Bastiljen, augusti 1789, Olympe de Gouges, revolutionskrigen, skräckväldet, Napoleon, Wienkongressen, Haiti och konsekvenserna',
}
for n, t in CL.items():
    s = re.sub(r'(<input type="checkbox" data-lc="' + n + r'">) [^<]*(</label>)', lambda m: m.group(1) + ' ' + t + m.group(2), s)
if 'data-lc="10"' not in s:
    once('<input type="checkbox" data-lc="2">', '<input type="checkbox" data-lc="2">')
    a = s.find('data-lc="2"'); b = s.find('</label>', a) + len('</label>')
    s = s[:b] + '\n          <label class="chk"><input type="checkbox" data-lc="10"> Världsdelarna binds samman: triangelhandeln, kolonialmakterna, plantager, slavhandeln och dess följder i Afrika, kulturutbyte och Asien som den gamla världens centrum</label>' + s[b:]

# ---------- 4. Historiahjälpen ----------
kb = open(os.path.join(D, 'bok_kb.js')).read()
block('BOK-KB', kb, '/* ---------- Kemihjälp: sökmotor över kunskapsbasen')

a = s.find("K('triangelhandel', ")
b = s.find('\n\n', a)
s = s[:a] + """K('triangelhandel', 'VBS', 'Triangelhandeln',
  'varfor blev kolonierna rika|kolonierna blev rika|triangelhandel|triangelhandeln|handel mellan europa afrika och amerika|vad var triangelhandeln|vilka varor i triangelhandeln',
  '<b>Triangelhandeln</b> var 1600- och 1700-talets handel över Atlanten. <b>Vapen, tyger och metallföremål</b> skeppades från Europa till Västafrika och byttes mot <b>slavar</b>. Slavarna fördes över Atlanten till Amerika, där de arbetade på plantagerna. Därifrån skeppades <b>socker, tobak, kaffe och pälsar</b> till Europa. Kolonierna och handelsmännen blev rika på detta.' + BOK,
  'slavhandel|plantager|vbs');""" + s[b:]
# BOK måste finnas innan triangelhandel-posten körs: definiera den tidigt
if "var BOK = ' <i>Ur boken.</i>';\nvar EXT" not in s:
    s = s.replace("var EXT = ' <i>", "var BOK = ' <i>Ur boken.</i>';\nvar EXT = ' <i>", 1)

s = s.replace("UPL: 'upplysningen', AMR:", "UPL: 'upplysningen', AMR:") 
if "VBS: 'vbs'" not in s:
    once("var TOPIC_START = {MED: 'medeltiden', UPP: 'globalisering', ", "var TOPIC_START = {MED: 'medeltiden', UPP: 'globalisering', VBS: 'vbs', ")
if 'slavhandel plantage' not in s:
    once("  'arhundrade arhundradet", "  'slav slavar slaveri slavhandel plantage plantager triangelhandel locke wollstonecraft magellan cortes haiti wienkongressen kolonialmakter ' +\n  'arhundrade arhundradet")
if "'Vad var triangelhandeln?'" not in s:
    once("  'Vem var Martin Luther?',", "  'Vad var triangelhandeln?',\n  'Vem var Martin Luther?',")
    once("  'Vad hände 1789?',", "  'Vad är ett samhällskontrakt?',\n  'Vad hände 1789?',")
s = s.replace('<b>1517</b> Luthers 95 teser.', '<b>1487–88</b> Diaz rundar Afrikas sydspets. <b>1517</b> Luthers 95 teser. <b>1519–1522</b> Magellans resa jorden runt. <b>1607</b> Virginia grundas.') if '<b>1607</b> Virginia' not in s else s
s = s.replace('<b>1804</b> Napoleon blir kejsare.', '<b>1804</b> Napoleon blir kejsare. <b>1815</b> Wienkongressen.') if 'Wienkongressen.\', ' not in s and '<b>1815</b> Wienkongressen' not in s else s

# ---------- 5. Sökkorpusen ----------
from korpus import build
i = s.find('var CORPUS = ') + len('var CORPUS = ')
old, e = json.JSONDecoder().raw_decode(s[i:])
s = s[:i] + json.dumps(build(s), ensure_ascii=False) + s[i + e:]

# ---------- 6. Bilder i Läs ----------
from bilder_data import FIG
BJ = {b['slug']: b for b in json.load(open(os.path.join(D, '..', '..', 'bilder', 'bilder.json')))}
s = re.sub(r'\n *<!--BILD-START-->.*?<!--BILD-END-->', '', s, flags=re.S)
s = re.sub(r'\n +\n', '\n', s)
for slug, aid, where, alt, cap, credit in FIG:
    b = BJ[slug]
    fig = ('<!--BILD-START--><figure class="lasfig"><img src="../%s" width="%d" height="%d" loading="lazy" decoding="async" alt="%s">'
           '<figcaption>%s <span class="credit">Bild: %s. Public domain, via <a href="%s" target="_blank" rel="noopener">Wikimedia Commons</a>.</span></figcaption></figure><!--BILD-END-->'
           % (b['file'], b['w'], b['h'], H.escape(alt), cap, credit, H.escape(b['page'])))
    a = s.find('id="' + aid + '"'); e = s.find('</article>', a); assert a > 0
    if where == 'start':
        k = s.find('</p>', a) + 4
    elif where == 'end':
        k = s.find('        <p class="lasgo">', a)
    else:
        k = s.find('<h3>' + where[3:], a); assert 0 < k < e, (slug, where)
        k = s.rfind('\n', 0, k)
    assert 0 < k < e, slug
    s = s[:k] + '\n        ' + fig + s[k:]

css = """.lasfig{margin:1.4rem 0;padding:0;max-width:68ch}
.lasfig img{display:block;width:100%;height:auto;max-height:28rem;object-fit:contain;border-radius:14px;background:var(--subtle);border:1px solid var(--glass-line,var(--line))}
.lasfig figcaption{margin-top:.5rem;font-size:.92rem;line-height:1.5;color:var(--text)}
.lasfig .credit{display:block;margin-top:.2rem;font-size:.8rem;color:var(--muted)}
"""
s = re.sub(r'/\*BILD-CSS-START\*/.*?/\*BILD-CSS-END\*/\n', '', s, flags=re.S)
k = s.find('/*GLAS-START')
s = s[:k] + '/*BILD-CSS-START*/\n' + css + '/*BILD-CSS-END*/\n' + s[k:]

open(P, 'w').write(s)
print('ok', len(s))
