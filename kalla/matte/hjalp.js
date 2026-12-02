/* ---------- Joels AI-hjälp för Matte 5: förklarar facit, metoder och begrepp och räknar ut uttryck.
   Allt körs i webbläsaren med kunskap som är inbyggd i sidan. Inget skickas någonstans. ---------- */
var HG = /*__GLOSSARY__*/;
var HGI = {};
HG.forEach(function (e) { HGI[e.id] = e; });
var helpQ = null;   // uppgiften som hjälpen handlar om

function hLow(s) { return String(s).toLowerCase().replace(/[−–]/g, '-').replace(/\s+/g, ' ').trim(); }
function hPlain(html) { var d = document.createElement('div'); d.innerHTML = html; return d.textContent || ''; }
function qById(id) { for (var i = 0; i < BANK.length; i++) if (BANK[i].id === id) return BANK[i]; return null; }
function hFacitOpen(q) {
  if (!q || !run) return false;
  return run.items.some(function (it) { return it.q === q && it.done; });
}

/* ----- miniräknare: + - * / ^ ! ( ), "över", C(n,k), P(n,k) ----- */
function hFact(n) {
  if (n < 0 || n !== Math.floor(n) || n > 170) throw new Error('fak');
  var r = 1; for (var i = 2; i <= n; i++) r *= i; return r;
}
function hBinom(n, k) {
  if (n !== Math.floor(n) || k !== Math.floor(k) || n < 0) throw new Error('binom');
  if (k < 0 || k > n) return 0;
  k = Math.min(k, n - k);
  var r = 1; for (var i = 1; i <= k; i++) r = r * (n - k + i) / i;
  return Math.round(r);
}
function hPerm(n, k) {
  if (n !== Math.floor(n) || k !== Math.floor(k) || k < 0 || n < 0) throw new Error('perm');
  if (k > n) return 0;
  var r = 1; for (var i = 0; i < k; i++) r *= (n - i); return r;
}
function hTokens(s) {
  var t = [], i = 0, m;
  s = String(s).toLowerCase().replace(/·|×|⋅/g, '*').replace(/÷|:/g, '/').replace(/−/g, '-');
  while (i < s.length) {
    var c = s.charAt(i), rest = s.slice(i);
    if (c === ' ') { i++; continue; }
    if ((m = rest.match(/^\d+(?:[.,]\d+)?/))) {
      // "10,3" inne i C( ) är två tal, annars decimalkomma
      t.push({k: 'n', v: m[0]}); i += m[0].length; continue;
    }
    if ((m = rest.match(/^(över|choose|ncr|npr|binom|c|p)(?![a-zåäö])/))) { t.push({k: 'w', v: m[1]}); i += m[1].length; continue; }
    if ('+-*/^!(),;'.indexOf(c) !== -1) { t.push({k: c}); i++; continue; }
    return null;
  }
  return t;
}
function hCalc(src) {
  var t = hTokens(src), p = 0;
  if (!t || !t.length) return null;
  function peek(k) { return p < t.length && t[p].k === k; }
  function word(w) { return p < t.length && t[p].k === 'w' && t[p].v === w; }
  var argDepth = 0;
  function expr() {
    var v = term();
    while (peek('+') || peek('-')) { var o = t[p++].k, w = term(); v = o === '+' ? v + w : v - w; }
    return v;
  }
  function term() {
    var v = over();
    while (peek('*') || peek('/')) { var o = t[p++].k, w = over(); v = o === '*' ? v * w : v / w; }
    return v;
  }
  function over() {
    var v = power();
    if (word('över') || word('choose')) { p++; v = hBinom(v, power()); }
    else if (word('ncr')) { p++; v = hBinom(v, power()); }
    else if (word('npr')) { p++; v = hPerm(v, power()); }
    return v;
  }
  function power() {
    var v = post();
    if (peek('^')) { p++; v = Math.pow(v, unary()); }   // höger-associativ: 2^3^2 = 2^9
    return v;
  }
  function unary() {
    if (peek('-')) { p++; return -unary(); }
    return power();
  }
  function post() {
    var v = prim();
    while (peek('!')) { p++; v = hFact(v); }
    return v;
  }
  function prim() {
    if (p >= t.length) throw new Error('slut');
    var tok = t[p];
    if (tok.k === 'n') {
      p++;
      if (argDepth && tok.v.indexOf(',') !== -1) {   // C(10,3) skrivet utan mellanslag
        var parts = tok.v.split(','); p--; t.splice(p, 1, {k: 'n', v: parts[0]}, {k: ','}, {k: 'n', v: parts[1]}); p++;
        return parseFloat(parts[0]);
      }
      return parseFloat(tok.v.replace(',', '.'));
    }
    if (tok.k === '(') { p++; argDepth++; var v = expr(); argDepth--; if (!peek(')')) throw new Error('parentes'); p++; return v; }
    if (tok.k === '-') { p++; return -prim(); }
    if (tok.k === 'w' && /^(c|p|binom|ncr|npr)$/.test(tok.v)) {
      p++;
      if (!peek('(')) throw new Error('arg');
      p++; argDepth++;
      var a = expr();
      if (!(peek(',') || peek(';'))) throw new Error('arg');
      p++;
      var b = expr(); argDepth--;
      if (!peek(')')) throw new Error('arg');
      p++;
      return /^(p|npr)$/.test(tok.v) ? hPerm(a, b) : hBinom(a, b);
    }
    throw new Error('okänt');
  }
  try {
    var v = expr();
    if (p !== t.length || !isFinite(v)) return null;
    return v;
  } catch (e) { return null; }
}
function hFmt(v) {
  if (Math.abs(v - Math.round(v)) < 1e-9 && Math.abs(v) < 9e15) return fmtNum(Math.round(v));
  var s = String(+v.toPrecision(10));
  return s.indexOf('e') !== -1 ? s : fmtNum(s);
}

/* ----- svaren ----- */
var STOP = 'är och att det en ett i på man som för med av till varför hur vad blir de den du jag inte kan ska får om när där vilken vilket vilka sen så eller mig jag detta här steg'.split(' ');
function hWords(s) {
  return hLow(s).replace(/[^a-zåäö0-9 ]/g, ' ').split(' ').filter(function (w) { return w.length > 2 && STOP.indexOf(w) === -1; })
    .map(function (w) { return w.slice(0, 5); });
}
function hGloss(text) {
  var low = ' ' + hLow(text) + ' ', hits = [];
  HG.forEach(function (e) {
    var best = 0;
    e.k.forEach(function (k) { if (low.indexOf(k) !== -1) best = Math.max(best, k.length); });
    if (best) hits.push({e: e, s: best});
  });
  hits.sort(function (a, b) { return b.s - a.s; });
  return hits.map(function (h) { return h.e; });
}
function hMethods(q, i) {
  var ids = [];
  (i == null ? q.tg : [q.tg[i] || []]).forEach(function (l) { l.forEach(function (t) { if (ids.indexOf(t) === -1) ids.push(t); }); });
  return ids.map(function (id) { return HGI[id]; }).filter(Boolean);
}
function hMethodHtml(list, max) {
  return list.slice(0, max || 2).map(function (e) { return '<p><b>' + e.t + ':</b> ' + e.a + '</p>'; }).join('');
}
function hStep(q, i) {
  var html = '<h3>Steg ' + (i + 1) + ' av ' + q.steps.length + '</h3><p>' + q.steps[i] + '</p>';
  var m = hMethods(q, i);
  if (m.length) html += '<p class="help-rel muted small">Så fungerar det:</p>' + hMethodHtml(m, 2);
  else if (i > 0) html += '<p class="muted small">Steget bygger på steg ' + i + ': ' + hPlain(q.steps[i - 1]).slice(0, 140) + '</p>';
  return html;
}

function helpAnswerCore(raw) {
  var text = hLow(raw), q = helpQ, m, v;
  if (!text) return null;
  // 1. räkna
  var expr = text.replace(/^(räkna ut|räkna|beräkna|vad är|hur mycket är|vad blir)\s*/, '').replace(/[?=]+$/, '').trim();
  if (/\d/.test(expr) && (v = hCalc(expr)) !== null) {
    var note = /över|^c\(|binom|ncr/.test(expr) ? '<p class="muted small">Binomialkoefficienten: antalet sätt att välja utan ordning.</p>' :
      /^p\(|npr/.test(expr) ? '<p class="muted small">Antalet sätt att välja i ordning.</p>' : '';
    return {h: '<p class="calcres"><b>' + escapeHtml(raw.replace(/[?=\s]+$/, '')) + ' = ' + hFmt(v) + '</b></p>' + note, k: 'calc'};
  }
  // 2. ett visst steg
  if (q && (m = text.match(/steg\s*(\d+)/))) {
    var n = parseInt(m[1], 10);
    if (n >= 1 && n <= q.steps.length) {
      if (n === q.steps.length && q.ty === 'num' && !hFacitOpen(q)) return {h: '<p>Det sista steget ger svaret. Försök själv först, och öppna sedan facit med <b>Visa facit</b>.</p>'};
      return {h: hStep(q, n - 1)};
    }
    return {h: '<p>Den här uppgiften har ' + q.steps.length + ' steg.</p>'};
  }
  // 3. ledtråd
  if (q && /ledtråd|tips|hint|hur börjar|var börjar|hur ska jag börja|första steg|kommer inte vidare|fastnat|kör fast/.test(text)) {
    return {h: '<h3>Ledtråd</h3><p>' + q.steps[0] + '</p>' + hMethodHtml(hMethods(q, 0), 1)};
  }
  // 4. miniräknare
  if (/miniräknare|räknare|digitala/.test(text)) {
    if (q) return {h: '<p>' + (q.calc ? 'På den här uppgiften är <b>miniräknare tillåten</b>, eftersom talen blir stora.' : 'Den här uppgiften ska gå att lösa <b>utan miniräknare</b>.') + '</p>'};
    return {h: '<p>Varje uppgift visar <b>Utan miniräknare</b> eller <b>Miniräknare tillåten</b> bredvid nivån. På startsidan kan du välja att bara öva på uppgifter utan miniräknare.</p>'};
  }
  // 5. svaret
  if (q && /svar|facit|rätt/.test(text) && !/varför/.test(text)) {
    if (q.ty === 'num' && !hFacitOpen(q)) return {h: '<p>Försök först själv. Du kan få ett steg i taget med <b>Visa ett steg</b>, eller öppna facit med <b>Visa facit</b>.</p>'};
    return {h: '<h3>Facit</h3><ol class="steps">' + q.steps.map(function (st) { return '<li>' + st + '</li>'; }).join('') + '</ol>' + (q.ty === 'num' ? '<p><b>Svar:</b> ' + ansText(q) + '</p>' : '')};
  }
  // 6. metoden i uppgiften
  if (q && /vilken metod|vilka metod|vilken formel|vilken princip|hur löser|hur ska jag|hur gör|hur tänker/.test(text)) {
    var all = hMethods(q);
    if (all.length) return {h: '<h3>Metoder i uppgiften</h3>' + hMethodHtml(all, 3)};
  }
  // 7. begrepp
  var gl = hGloss(text);
  // 8. varför/förstår inte + uppgift: hitta steget som passar bäst
  if (q && (/varför|hur kommer|förstår inte|fattar inte|hur fick|var kommer|varifrån/.test(text) || !gl.length)) {
    var qw = hWords(text), best = -1, bestScore = 0;
    q.steps.forEach(function (st, i) {
      var sw = hWords(hPlain(st)), score = 0;
      qw.forEach(function (w) { if (sw.indexOf(w) !== -1) score++; });
      hMethods(q, i).forEach(function (e) { e.k.forEach(function (k) { if (text.indexOf(k) !== -1) score += 2; }); });
      if (score > bestScore) { bestScore = score; best = i; }
    });
    if (best >= 0 && !(best === q.steps.length - 1 && q.ty === 'num' && !hFacitOpen(q))) return {h: hStep(q, best)};
    if (gl.length) return {h: '<h3>' + gl[0].t + '</h3><p>' + gl[0].a + '</p>', k: 'kb'};
    var mm = hMethods(q);
    if (/varför|förstår inte|fattar inte/.test(text) && mm.length) return {h: '<p>Uppgiften bygger på följande. Fråga gärna om ett visst steg, till exempel <b>Förklara steg 2</b>.</p>' + hMethodHtml(mm, 2)};
  }
  if (gl.length) {
    return {h: gl.slice(0, 2).map(function (e) { return '<h3>' + e.t + '</h3><p>' + e.a + '</p>'; }).join(''), k: 'kb'};
  }
  return null;
}


/* ----- levande lager: rätt eller fel, följdfrågor och förhör (allt i webbläsaren) ----- */
var MV = {step: -1, quiz: null, asked: {}};
var MV_CHIPS_Q = ['Har jag rätt?', 'Nästa steg', 'Varför?', 'Testa mig'];
function mvNum(text) {
  var m = String(text).replace(/(\d)\s(?=\d{3}\b)/g, '$1').match(/-?\d+(?:[.,]\d+)?(?:\s*\/\s*\d+)?/);
  if (!m) return null;
  var t = m[0].replace(',', '.');
  if (t.indexOf('/') > 0) { var ab = t.split('/'); return parseFloat(ab[0]) / parseFloat(ab[1]); }
  return parseFloat(t);
}
function mvOk(q, v) { return v !== null && Math.abs(v - q.ans) <= (q.tol || 0) + 1e-9; }
function mvLastOk(q) { return !(q.ty === 'num' && !hFacitOpen(q)); }   // sista steget visar svaret
function mvVerdict(raw, text, q) {
  var given = mvNum(text), field = $('ans-num'), it = (typeof run !== 'undefined' && run && !$('screen-quiz').hidden) ? run.items[run.i] : null;
  if (given === null && field && it && it.q === q && field.value.trim()) given = mvNum(field.value);
  if (q.ty !== 'num') {
    return {h: '<p>Det här är en skrivuppgift, så jag kan inte rätta den helt. <b>Kolla att ditt svar har med:</b></p><ul>' +
      (q.p || []).map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul><p class="muted small">Jämför sedan med facit.</p>', c: ['Nästa steg', 'Testa mig']};
  }
  if (given === null) return {h: '<p>Skriv ditt svar, till exempel <b>jag fick 120</b>, eller skriv det i svarsrutan och fråga igen.</p>'};
  if (mvOk(q, given)) {
    return {h: '<p class="calcres"><b>✓ Rätt!</b> ' + escapeHtml(String(given).replace('.', ',')) + (q.unit ? ' ' + escapeHtml(q.unit) : '') + ' stämmer.</p>' +
      '<p>Vill du se en annan lösning, kolla stegen i facit.</p>', c: ['Varför?', 'Testa mig']};
  }
  var hint = q.steps.length ? (MV.step + 1 < q.steps.length - 1 ? MV.step + 1 : 0) : -1, out = '<p class="calcres"><b>✗ Inte rätt.</b> ' + escapeHtml(String(given).replace('.', ',')) + ' stämmer inte.</p>';
  if (hFacitOpen(q)) out += '<p>Rätt svar är <b>' + ansText(q) + '</b>.</p>';
  else if (hint >= 0) { MV.step = hint; out += '<p>Ledtråd, steg ' + (hint + 1) + ':</p>' + hStep(q, hint); }
  if (Math.abs(given) > 0 && q.ans !== 0 && Math.abs(given / q.ans - Math.round(given / q.ans)) < 1e-9 && Math.round(given / q.ans) > 1)
    out += '<p class="muted small">Ditt svar är ett heltal gånger för stort. Har du räknat med ordning där ordningen inte spelar roll?</p>';
  return {h: out, c: ['Nästa steg', 'Varför?']};
}
function mvQuizStart(q) {
  var pool = BANK.filter(function (x) { return x.ty === 'num' && !MV.asked[x.id] && (!q || x.t === q.t) && x !== q && x.l !== 'A'; });
  if (!pool.length) pool = BANK.filter(function (x) { return x.ty === 'num' && x !== q; });
  var t = pool[Math.floor(Math.random() * pool.length)];
  MV.asked[t.id] = 1; MV.quiz = t;
  return {h: '<h3>Testa dig själv (' + t.l + '-nivå)</h3><p>' + t.q + '</p><p class="muted small">Svara med ett tal' + (t.unit ? ' (' + escapeHtml(t.unit) + ')' : '') + ', eller skriv ”vet inte”.</p>', c: ['Vet inte', 'Sluta']};
}
function mvQuizCheck(text) {
  var t = MV.quiz, v = mvNum(text), steps = '<ol class="steps">' + t.steps.map(function (st) { return '<li>' + st + '</li>'; }).join('') + '</ol>';
  MV.quiz = null;
  if (/vet inte|ingen aning|ge upp|visa/.test(text)) return {h: '<p>Inga problem. Så här löser man den:</p>' + steps + '<p><b>Svar:</b> ' + ansText(t) + '</p>', c: ['Testa mig', 'Sluta']};
  if (mvOk(t, v)) return {h: '<p class="calcres"><b>✓ Rätt!</b> Svaret är ' + ansText(t) + '.</p>', c: ['Testa mig', 'Sluta']};
  return {h: '<p class="calcres"><b>✗ Inte rätt.</b> Rätt svar är ' + ansText(t) + '. Så här löser man den:</p>' + steps, c: ['Testa mig', 'Sluta']};
}
function helpAnswer(raw) {
  var text = hLow(raw), q = helpQ, m, r;
  if (!text) return null;
  if (MV.quiz) {
    if (/^(sluta|avbryt|stopp|nej tack)/.test(text)) { MV.quiz = null; return {h: '<p>Okej, vi slutar. Fråga vad du vill om uppgiften eller kombinatorik.</p>'}; }
    if (/\d|vet inte|ingen aning|ge upp|visa/.test(text) && !/\?$/.test(text)) return mvQuizCheck(text);
    MV.quiz = null;
  }
  if (/^(testa mig|förhör mig|ge mig en (uppgift|fråga)|en till|en uppgift till|quiz)/.test(text)) return mvQuizStart(q);
  if (q && /(har jag rätt|är (det|svaret|mitt svar) rätt|stämmer (det|svaret|mitt)|rätt eller fel|jag fick|jag svarade|mitt svar|kolla mitt|rätta mitt|är svaret)/.test(text)) return mvVerdict(raw, text, q);
  if (q && /^(nästa steg|nästa|och sen|sen då|vad händer sen|mer|fortsätt|nästa ledtråd)\b/.test(text)) {
    var n = MV.step + 1;
    if (n >= q.steps.length) return {h: '<p>Det var alla steg. Fråga <b>Har jag rätt?</b> när du har ett svar.</p>', c: ['Har jag rätt?', 'Testa mig']};
    if (n === q.steps.length - 1 && !mvLastOk(q)) return {h: '<p>Nästa steg ger svaret. Försök själv först, skriv sedan <b>jag fick …</b> så rättar jag.</p>', c: ['Har jag rätt?']};
    MV.step = n;
    return {h: '<p class="muted small">Steg ' + (n + 1) + ' av ' + q.steps.length + '</p>' + hStep(q, n), c: n + 1 < q.steps.length ? ['Nästa steg', 'Varför?'] : ['Har jag rätt?']};
  }
  if (q && MV.step >= 0 && /^(varför( då)?|hur då|hur så|förklara( det)?)\s*\??$/.test(text)) {
    var meth = hMethods(q, MV.step);
    if (meth.length) return {h: '<p>Steg ' + (MV.step + 1) + ' bygger på:</p>' + hMethodHtml(meth, 2), c: ['Nästa steg', 'Förklara enklare']};
  }
  if (q && MV.step >= 0 && /(enklare|förstår inte|fattar inte|hänger inte med)/.test(text) && text.split(' ').length <= 6) {
    var gl = hGloss(hPlain(q.steps[MV.step]));
    if (gl.length) return {h: '<p>Enklare sagt handlar steg ' + (MV.step + 1) + ' om:</p>' + gl.slice(0, 2).map(function (e) { return '<h3>' + e.t + '</h3><p>' + e.a + '</p>'; }).join(''), c: ['Nästa steg']};
  }
  if (q && (m = text.match(/steg\s*(\d+)/))) MV.step = parseInt(m[1], 10) - 1;
  else if (q && /ledtråd|tips|hint|hur börjar|var börjar|hur ska jag börja|första steg|kommer inte vidare|fastnat|kör fast/.test(text)) MV.step = 0;
  r = helpAnswerCore(raw);
  if (r && q && !r.c) r.c = MV.step >= 0 ? ['Nästa steg', 'Har jag rätt?'] : ['Har jag rätt?', 'Testa mig'];
  return r;
}

/* ----- rutan ----- */
function helpChips() {
  var q = helpQ, c = [];
  if (q) {
    for (var i = 1; i <= Math.min(q.steps.length, 4); i++) if (!(i === q.steps.length && q.ty === 'num' && !hFacitOpen(q))) c.push('Förklara steg ' + i);
    c.push('Har jag rätt?');
    c.push('Vilken metod används?');
    var m = hMethods(q);
    if (m.length) c.push(m[0].t);
    c.push('Får man ha miniräknare?');
  } else {
    c = ['Testa mig', 'Vad är skillnaden mellan permutation och kombination?', 'Räkna 10 över 3', 'Vad är lådprincipen?', 'Vad är inklusion-exklusion?', 'Räkna 8!/(2!·3!)'];
  }
  $('help-chips').innerHTML = c.map(function (t) { return '<button class="chip" type="button">' + escapeHtml(t) + '</button>'; }).join('');
}
function helpSetCtx(q) {
  if (q !== helpQ) MV.step = -1;
  helpQ = q;
  var box = $('help-ctx');
  if (q) {
    box.innerHTML = '<b>Uppgiften som hjälpen handlar om</b>' + q.q;
    box.hidden = false;
  } else { box.hidden = true; box.innerHTML = ''; }
  helpChips();
}
function helpAsk(raw) {
  raw = String(raw || '').trim().slice(0, 200);
  if (!raw) return;
  var a = helpAnswer(raw), turn = document.createElement('div'), you = document.createElement('p'), ans = document.createElement('div');
  if (/skillnad.*permutation|permutation.*kombination|kombination.*permutation/.test(hLow(raw))) {
    a = {h: '<h3>Permutation och kombination</h3><p>' + HGI.perm.a + '</p><p>' + HGI.komb.a + '</p>', k: 'kb'};
  }
  if (!a) {
    a = {h: helpQ ? '<p>Det hittade jag inget bra svar på. Prova att fråga om ett visst steg, till exempel <b>Förklara steg 1</b>, om ett begrepp, eller skriv ett uttryck som <b>12 över 4</b>.</p>' :
      '<p>Det hittade jag inget bra svar på. Fråga om ett begrepp som <b>permutation</b>, <b>binomialsatsen</b> eller <b>lådprincipen</b>, eller skriv ett uttryck som <b>12 över 4</b>.</p>'};
  }
  turn.className = 'help-turn';
  you.className = 'help-you';
  you.textContent = raw;
  ans.className = 'help-a' + (a.k ? ' k-' + a.k : '');
  ans.innerHTML = a.h + (a.c && a.c.length ? '<div class="chips">' + a.c.map(function (t) { return '<button class="chip" type="button">' + escapeHtml(t) + '</button>'; }).join('') + '</div>' : '');
  turn.appendChild(you); turn.appendChild(ans);
  var log = $('help-log');
  log.insertBefore(turn, log.firstChild);
  $('help-clear-row').hidden = false;
  $('help-live').textContent = hPlain(a.h).slice(0, 300);
}
// På dator (bred skärm) blir hjälpen en panel till höger så att uppgiften och facit syns bredvid.
// På mobil är den en ruta över sidan.
function helpWide() { return !!(window.matchMedia && window.matchMedia('(min-width: 1100px)').matches); }
function helpOpen(qid, ask) {
  var q = qid ? qById(qid) : null;
  if (!q && run && !$('screen-quiz').hidden) q = run.items[run.i].q;
  if (q !== helpQ) { $('help-log').innerHTML = ''; $('help-clear-row').hidden = true; }
  helpSetCtx(q);
  var d = $('help-dlg'), root = document.documentElement;
  if (!d.open) {
    if (helpWide()) {
      d.classList.add('side'); root.classList.add('help-side');
      if (d.show) d.show(); else d.setAttribute('open', '');
    } else {
      d.classList.remove('side'); root.classList.add('help-open');
      if (d.showModal) d.showModal(); else d.setAttribute('open', '');
    }
  }
  if (ask) helpAsk(ask);
  var touch = window.matchMedia && window.matchMedia('(pointer:coarse)').matches;
  if (!touch && !ask) $('help-q').focus({preventScroll: true});
}
function helpClose() {
  var d = $('help-dlg');
  if (d.close && d.open) d.close(); else d.removeAttribute('open');
  document.documentElement.classList.remove('help-open', 'help-side');
  d.classList.remove('side');
}
// när panelen är öppen följer den med till nästa uppgift
function helpSync() {
  var d = $('help-dlg');
  if (!d || !d.open || !d.classList.contains('side') || !run || $('screen-quiz').hidden) return;
  var q = run.items[run.i].q;
  if (q !== helpQ) { $('help-log').innerHTML = ''; $('help-clear-row').hidden = true; helpSetCtx(q); }
  else helpChips();
}
document.addEventListener('click', function (e) {
  var b = e.target.closest ? e.target.closest('[data-help-open]') : null;
  if (b) helpOpen(b.getAttribute('data-qid'), b.getAttribute('data-ask'));
});
document.addEventListener('keydown', function (e) {
  if (e.key === 'Escape' && $('help-dlg').open && $('help-dlg').classList.contains('side')) helpClose();
});
$('help-close').addEventListener('click', helpClose);
$('help-dlg').addEventListener('close', function () { document.documentElement.classList.remove('help-open', 'help-side'); this.classList.remove('side'); });
$('help-dlg').addEventListener('click', function (e) { if (e.target === this) helpClose(); });
$('help-form').addEventListener('submit', function (e) {
  e.preventDefault();
  var inp = $('help-q');
  helpAsk(inp.value);
  inp.value = '';
});
$('help-chips').addEventListener('click', function (e) {
  var b = e.target.closest ? e.target.closest('.chip') : null;
  if (b) helpAsk(b.textContent);
});
$('help-log').addEventListener('click', function (e) {
  var b = e.target.closest ? e.target.closest('.chip') : null;
  if (b) helpAsk(b.textContent);
});
$('help-clear').addEventListener('click', function () { $('help-log').innerHTML = ''; $('help-clear-row').hidden = true; });
// den flytande knappen krymper till en ikon när man scrollat ned (smala skärmar)
(function () {
  var fab = $('help-fab'), mini = false;
  window.addEventListener('scroll', function () {
    var y = window.pageYOffset || 0;
    if (!mini && y > 140) { mini = true; fab.classList.add('mini'); } else if (mini && y < 40) { mini = false; fab.classList.remove('mini'); }
  }, {passive: true});
})();
// för tester i Node/webbläsaren
window.__mattehjalp = {answer: function (t, id) { helpQ = id ? qById(id) : null; return helpAnswer(t); }, calc: hCalc};
