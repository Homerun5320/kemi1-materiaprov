# Engångsskript: gör om den publicerade matte/index.html till mall.html (frågebanken ersätts av platshållare,
# och sidan får miniräknarmärkning, stegvis facit, ledtrådar, lösta uppgifter och AI-hjälpen).
import re, sys
src = sys.argv[1] if len(sys.argv) > 1 else 'original.html'
s = open(src).read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, (n, old[:90])
    s = s.replace(old, new)

# ---- frågebanken -> platshållare
a = s.index('window.Q = (window.Q || []).concat(')
b = s.index(']);\n', a) + 4
s = s[:a] + 'window.Q = (window.Q || []).concat(/*__Q__*/);\n' + s[b:]

# ---- startsidan
rep('<p>Uppgifter i kombinatorik, binomialsatsen, lådprincipen och mängdlära. Räkneuppgifterna rättas automatiskt och resonemangsfrågorna rättar du själv mot facit.</p>\n      <p class="muted small">Nivå E är grundläggande beräkningar, C är mer sammansatta problem och A är resonemang och bevis. Det är inte det riktiga provet.</p>',
    '<p>Uppgifter i kombinatorik, binomialsatsen, lådprincipen och mängdlära. Varje uppgift visar om miniräknare är tillåten. Facit visas steg för steg, och AI-hjälpen svarar på frågor om facit.</p>\n      <p class="muted small">Räkneuppgifterna rättas automatiskt och resonemangsuppgifterna rättar du själv mot facit. Det är inte det riktiga provet.</p>')
rep('<span><b>Nivå E</b> (kunskap och förklaringar)</span>', '<span><b>Nivå E</b> (grundläggande beräkningar)</span>')
rep('<span><b>Nivå C</b> (resonemang, jämförelser och slutsatser)</span>', '<span><b>Nivå C</b> (problem i flera steg)</span>')
rep('<span><b>Nivå A</b> (värdera, nyansera och se samband över tid)</span>', '<span><b>Nivå A</b> (svåra problem, resonemang och bevis)</span>')
rep('''        <fieldset class="opts">
          <legend>Antal frågor</legend>''', '''        <fieldset class="opts">
          <legend>Miniräknare</legend>
          <label class="choice" for="calc-all"><input type="radio" name="calc" id="calc-all" value="all"><span><b>Alla uppgifter</b></span></label>
          <label class="choice" for="calc-no"><input type="radio" name="calc" id="calc-no" value="no"><span><b>Bara uppgifter utan miniräknare</b></span></label>
        </fieldset>
        <fieldset class="opts">
          <legend>Lösta uppgifter</legend>
          <label class="choice" for="skip-solved"><input type="checkbox" id="skip-solved"><span><b>Hoppa över uppgifter jag redan har löst</b></span></label>
          <p class="muted small solvedrow"><span id="solved-sum"></span> <button class="linkbtn" id="solved-reset" type="button" hidden>Glöm lösta uppgifter</button></p>
        </fieldset>
        <fieldset class="opts">
          <legend>Antal frågor</legend>''')

# ---- frågeskärmen: ledtrådsknapp och ledtrådsruta
rep('<div class="reveal" id="q-reveal"><button class="btn primary" id="btn-reveal" type="button">Visa facit</button></div>',
    '<div class="stephint" id="q-hint" hidden></div>\n      <div class="reveal" id="q-reveal"><button class="btn" id="btn-step" type="button">Visa ett steg</button> <button class="btn primary" id="btn-reveal" type="button">Visa facit</button></div>')

# ---- inställningar
rep("var S = {mode: 'train', len: '10', lvl: 'all', topics: TOPIC_ORDER.slice()};",
    "var S = {mode: 'train', len: '10', lvl: 'all', calc: 'all', skip: true, topics: TOPIC_ORDER.slice()};")
rep("    if (o && /^(all|E|C|A)$/.test(String(o.lvl))) S.lvl = String(o.lvl);",
    "    if (o && /^(all|E|C|A)$/.test(String(o.lvl))) S.lvl = String(o.lvl);\n    if (o && /^(all|no)$/.test(String(o.calc))) S.calc = String(o.calc);\n    if (o && typeof o.skip === 'boolean') S.skip = o.skip;")

# ---- lösta uppgifter + urval
rep('''/* ---------- selecting questions ---------- */
function poolFor(topics) {
  return BANK.filter(function (q) { return topics.indexOf(q.t) !== -1 && (S.lvl === 'all' || q.l === S.lvl); });
}''', '''/* ---------- lösta uppgifter: sparas bara i den här webbläsaren ---------- */
var SOLVED_KEY = 'matte5-losta-v1', SOLVED = {};
function loadSolved() {
  try { (JSON.parse(localStorage.getItem(SOLVED_KEY) || '[]') || []).forEach(function (id) { SOLVED[id] = true; }); } catch (e) { /* ingen lagring */ }
}
function saveSolved() {
  try { localStorage.setItem(SOLVED_KEY, JSON.stringify(Object.keys(SOLVED))); } catch (e) { /* ignore */ }
}
function isSolved(id) { return SOLVED[id] === true; }
// en uppgift räknas som löst när den har gett full poäng
function markSolved(it) {
  if (it.done && pts(it) === maxPts(it) && !isSolved(it.q.id)) { SOLVED[it.q.id] = true; saveSolved(); }
}

/* ---------- selecting questions ---------- */
function poolFor(topics) {
  return BANK.filter(function (q) {
    return topics.indexOf(q.t) !== -1 && (S.lvl === 'all' || q.l === S.lvl) && (S.calc === 'all' || !q.calc) && !(S.skip && isSolved(q.id));
  });
}''')

rep("function fmtNum(n) { return String(n).replace('.', ','); }",
    """function fmtNum(n) {
  var s = String(n).replace('.', ','), m = s.match(/^(-?)(\\d+)(.*)$/);
  if (!m) return s;
  return (m[1] ? '\\u2212' : '') + (m[2].length > 4 ? m[2].replace(/\\B(?=(\\d{3})+(?!\\d))/g, '\\u202f') : m[2]) + m[3];
}
function ansText(q) { return (q.show || fmtNum(q.ans)) + (q.unit ? sep(q) + q.unit : ''); }
function askBtn(q) {
  return '<p class="askrow"><button class="btn" type="button" data-help-open data-qid="' + q.id + '">Fråga AI-hjälpen om facit</button></p>';
}
// varje steg har en knapp som frågar AI-hjälpen om just det steget
function stepList(q, n) {
  return '<ol class="steps">' + q.steps.slice(0, n).map(function (st, i) {
    return '<li><span class="st">' + st + '</span> <button class="stepask" type="button" data-help-open data-qid="' + q.id + '" data-ask="Förklara steg ' + (i + 1) +
      '" title="Fråga AI-hjälpen om steg ' + (i + 1) + '" aria-label="Fråga AI-hjälpen om steg ' + (i + 1) + '">?</button></li>';
  }).join('') + '</ol>';
}
// facit: korta numrerade steg och svaret sist
function stepsHtml(q, head) {
  return '<h3>' + head + '</h3>' + stepList(q, q.steps.length) +
    (q.ty === 'num' ? '<p class="ans"><b>Svar:</b> ' + ansText(q) + '</p>' : '') + askBtn(q);
}
function calcChip(q) {
  return '<span class="calc ' + (q.calc ? 'yes' : 'no') + '">' + (q.calc ? 'Miniräknare tillåten' : 'Utan miniräknare') + '</span>';
}""")

# ---- startsidans synk
rep("  ['mode', 'lvl', 'len'].forEach(function (name) {", "  ['mode', 'lvl', 'len', 'calc'].forEach(function (name) {")
rep('''  var cnt = {};
  BANK.forEach(function (q) { if (S.lvl === 'all' || q.l === S.lvl) cnt[q.t] = (cnt[q.t] || 0) + 1; });''',
'''  var cnt = {};
  poolFor(TOPIC_ORDER).forEach(function (q) { cnt[q.t] = (cnt[q.t] || 0) + 1; });
  var nSolved = BANK.filter(function (q) { return isSolved(q.id); }).length;
  $('skip-solved').checked = S.skip;
  $('solved-sum').textContent = nSolved ? 'Du har löst ' + nSolved + ' av ' + BANK.length + ' uppgifter.' : 'Uppgifter du löser med full poäng sparas här i webbläsaren.';
  $('solved-reset').hidden = !nSolved;''')
rep('''  $('sel-sum').textContent = n === 0 ? 'Inget område är valt. Välj minst ett för att kunna starta.' :''',
'''  $('sel-sum').textContent = n === 0 ? 'Inget område är valt. Välj minst ett för att kunna starta.' :
    total === 0 && S.skip ? 'Du har löst alla uppgifter som passar dina val. Välj fler områden eller nivåer, eller glöm de lösta uppgifterna.' :''')

# ---- en fråga: miniräknare, löst tidigare, ledtrådar
rep("""  $('q-meta').innerHTML = '<span class="tchip t-' + q.t + '">' + TOPICS[q.t].name + '</span><span class="sr"> · </span>Nivå ' + q.l + ' · ' + m + ' poäng';""",
    """  $('q-meta').innerHTML = '<span class="tchip t-' + q.t + '">' + TOPICS[q.t].name + '</span><span class="sr"> · </span>Nivå ' + q.l + ' · ' + m + ' poäng ' + calcChip(q) +
    (isSolved(q.id) ? ' <span class="solved">Löst tidigare</span>' : '');""")
rep("""  $('q-reveal').hidden = !(run.mode === 'train' && !it.done);
  renderFacit(it);""", """  $('q-reveal').hidden = !(run.mode === 'train' && !it.done);
  renderHint(it);
  renderFacit(it);
  helpSync();""")
rep('''function gradeSummary(it) {''', '''// Ledtrådar: stegen i facit visas ett i taget innan man öppnar facit (det sista steget visas bara i facit).
function renderHint(it) {
  var box = $('q-hint'), b = $('btn-step'), q = it.q, n = it.hs || 0, max = Math.max(0, q.steps.length - 1);
  b.hidden = max === 0 || n >= max;
  b.textContent = n ? 'Visa nästa steg (' + (n + 1) + ' av ' + q.steps.length + ')' : 'Visa ett steg';
  if (it.done || !n) { box.hidden = true; box.innerHTML = ''; return; }
  box.innerHTML = '<h3>Ledtråd</h3>' + stepList(q, n);
  box.hidden = false;
}

function stepHint() {
  var it = run.items[run.i];
  if (it.done) return;
  it.hs = Math.min((it.hs || 0) + 1, it.q.steps.length - 1);
  renderHint(it);
  var li = $('q-hint').querySelectorAll('li');
  if (li.length) li[li.length - 1].scrollIntoView({block: 'nearest'});
}

function gradeSummary(it) {''')

# ---- facit
rep("""    if (!ok) html += '<p><b>Rätt svar:</b> ' + fmtNum(q.ans) + sep(q) + q.unit + '</p>';
    html += '<h3>Uträkning</h3><div class="model">' + q.m + '</div>';""",
    """    html += stepsHtml(q, 'Lösning steg för steg');""")
rep("""    html += '<h3>Facit</h3><div class="model">' + q.m + '</div>';""", """    html += stepsHtml(q, 'Facit steg för steg');""")
rep("""  html += '<p class="points" id="points" aria-live="polite">' + gradeSummary(it) + '</p>';
  box.innerHTML = html;
  box.hidden = false;
}""", """  html += '<p class="points" id="points" aria-live="polite">' + gradeSummary(it) + '</p>';
  box.innerHTML = html;
  box.hidden = false;
  markSolved(it);
}""")
rep("""    body += '<h3>Rätt svar och uträkning</h3><p>' + fmtNum(q.ans) + sep(q) + q.unit + '. ' + q.m + '</p>';""",
    """    body += stepsHtml(q, 'Lösning steg för steg');""")
rep("""    body += '<h3>Facit</h3><p>' + q.m + '</p><h3>Poäng</h3>' + criteriaHtml(it);""",
    """    body += stepsHtml(q, 'Facit steg för steg') + '<h3>Poäng</h3>' + criteriaHtml(it);""")
rep("""    var m = maxPts(it), p = pts(it), L = byL[it.q.l], T = byT[it.q.t] || (byT[it.q.t] = {n: 0, k: 0});""",
    """    markSolved(it);
    var m = maxPts(it), p = pts(it), L = byL[it.q.l], T = byT[it.q.t] || (byT[it.q.t] = {n: 0, k: 0});""")
rep("'E och C sitter. På A-frågorna ska du väga orsaker mot varandra, nyansera och sätta in saker i ett större sammanhang, så läs facit extra noga där.'",
    "'E och C sitter. På A-uppgifterna ska du kombinera flera metoder och motivera varje steg, så gå igenom stegen i facit.'")
rep("'E-poängen sitter. På C-frågorna ska du kunna förklara varför, jämföra och räkna i flera steg, så läs facit extra noga där.'",
    "'E-poängen sitter. C-uppgifterna har flera steg, så gå igenom stegen i facit och prova Visa ett steg när du kör fast.'")

# ---- händelser
rep("""  } else if (t.name === 'mode' || t.name === 'len' || t.name === 'lvl') {
    S[t.name] = t.value;
    saveSettings();
    if (t.name === 'lvl') syncSetup();
  }""", """  } else if (t.name === 'mode' || t.name === 'len' || t.name === 'lvl' || t.name === 'calc') {
    S[t.name] = t.value;
    saveSettings();
    if (t.name === 'lvl' || t.name === 'calc') syncSetup();
  } else if (t.id === 'skip-solved') {
    S.skip = t.checked;
    saveSettings();
    syncSetup();
  }""")
rep("""  it.g[parseInt(t.dataset.i, 10)] = t.checked;
  $('points').textContent = gradeSummary(it);""", """  it.g[parseInt(t.dataset.i, 10)] = t.checked;
  $('points').textContent = gradeSummary(it);
  markSolved(it);""")
rep("$('btn-reveal').addEventListener('click', reveal);", """$('btn-reveal').addEventListener('click', reveal);
$('btn-step').addEventListener('click', stepHint);
// Glöm lösta: första klicket frågar, andra klicket inom 4 sekunder tömmer listan.
var resetTimer = null;
$('solved-reset').addEventListener('click', function () {
  var b = this;
  if (b.dataset.armed === '1') {
    clearTimeout(resetTimer); b.dataset.armed = '0'; SOLVED = {}; saveSolved(); b.textContent = 'Glöm lösta uppgifter'; syncSetup(); return;
  }
  b.dataset.armed = '1'; b.textContent = 'Klicka igen för att glömma alla lösta';
  resetTimer = setTimeout(function () { b.dataset.armed = '0'; b.textContent = 'Glöm lösta uppgifter'; }, 4000);
});""")

# ---- init: läs in lösta uppgifter före första synken, och lägg in AI-hjälpen i samma skript
i = s.index('/* ----- init ----- */')
s = s[:i] + '/*__HJALP__*/\n\n' + s[i:]
j = s.index('loadSettings();', i)
s = s[:j] + 'loadSolved();\n' + s[j:]

# ---- CSS
css_extra = open('extra.css').read()
k = s.index('</style>')
s = s[:k] + css_extra + s[k:]

# ---- dialogrutan och den flytande knappen före </body>
dlg = open('dialog.html').read()
k = s.rindex('<script>')
s = s[:k] + dlg + '\n' + s[k:]

open('mall.html', 'w').write(s)
print('mall.html', len(s))
