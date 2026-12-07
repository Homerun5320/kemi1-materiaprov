/*RATT-GEN-START*/
/* ---------- Joels rättnings-AI (gemensam för Historia och Religion) ----------
   1) Rättar ett skrivet svar mot frågans bedömningspunkter (nyckelord tas ur punkterna automatiskt).
   2) Säger rätt eller fel i Kemihjälpen: på provfrågan man har öppen, eller på påståenden som
      "natrium har 11 protoner", "CO2 är polär", "NaCl har jonbindning" och "etanol har högre kokpunkt än etan".
   Allt körs i webbläsaren och skickar ingenting. */
var RK_GEN = {forklar: 1, namn: 1, beskriv: 1, ger: 1, gor: 1, vis: 1, drar: 1, anvand: 1, jamfor: 1, kopplar: 1, koppl: 1, resoner: 1, sammanfatt: 1,
  exempel: 1, minst: 1, ett: 1, tva: 1, tre: 1, fler: 1, flera: 1, nagon: 1, nagot: 1, eller: 1, och: 1, rakn: 1, raknar: 1, rakna: 1, ratt: 1, svar: 1,
  varfor: 1, hur: 1, rat: 1, forkl: 1, diskut: 1, komm: 1, fram: 1, bedom: 1, mell: 1, varf: 1, exempl: 1, ledd: 1, hang: 1, hangd: 1, ihop: 1, motiverad: 1, valgrundad: 1, tydlig: 1, andr: 1, nyanserad: 1, varandr: 1, emo: 1, relatio: 1, tillsamma: 1, varj: 1, fakt: 1, vag: 1, kriteri: 1, reflektio: 1, argum: 1, mot: 1, ber: 1, kund: 1, roll: 1, betydel: 1, ell: 1, formel: 1, formeln: 1, motiv: 1, motivering: 1, via: 1, valj: 1, val: 1, lamplig: 1, eft: 1, vard: 1, varder: 1, vad: 1, sin: 1, sina: 1, sitt: 1, egen: 1, eget: 1, utifran: 1, med: 1, kan: 1, ska: 1, inte: 1, bade: 1, samt: 1, ocksa: 1, ar: 1, har: 1};
var RK_CONC = /slutsats|sammanfattningsvis|sammantaget|alltsa|darfor|darmed|det visar|det betyder|det innebar|vilket gor att|vilket leder till|jag bedomer|min bedomning|bedomningen/;

function rkStems(text) {
  return fold(String(text).replace(/<[^>]+>/g, ' ')).split(' ').filter(Boolean).map(stem);
}
// Kemiska formler och jonsymboler i en text, t.ex. Na2SO4, Ca(OH)2, Rb+, Cl.
var RK_FORM = /(^|[^A-Za-zÅÄÖåäöÉéÜü])((?:[A-Z][a-z]?\d*|\((?:[A-Z][a-z]?\d*)+\)\d*)+[+-]?)(?![A-Za-zÅÄÖåäöÉéÜü])/g;
function rkFlat(html) {
  return String(html).replace(/<sub>(\d+)<\/sub>/g, '$1').replace(/<sup>([^<]*)<\/sup>/g, '$1').replace(/<[^>]+>/g, ' ').replace(/[−–]/g, '-');
}
function rkFormulas(html) {
  var t = rkFlat(html), out = [], m;
  RK_FORM.lastIndex = 0;
  while ((m = RK_FORM.exec(t))) {
    var x = m[2], els = x.match(/[A-Z][a-z]?/g) || [], ok = typeof SYM !== 'undefined' && els.every(function (e) { return SYM[e]; });
    if (ok && (x.length >= 2) && (/\d|[+-]$/.test(x) || els.length >= 2 || /^[A-Z][a-z]$/.test(x))) out.push(x);
  }
  return out;
}
function rkKeys(crit) {
  var seen = {}, out = [];
  var fs = rkFormulas(crit).map(function (x) { return x.replace(/[+-]$/, ''); });
  if (fs.length > 1 && /eller|till exempel|t\.ex/.test(crit)) out.push('FA:' + fs.join('|'));   // alternativ: ett av dem räcker
  else fs.forEach(function (x) { var k = 'F:' + x; if (!seen[k]) { seen[k] = 1; out.push(k); } });
  rkStems(rkFlat(crit).replace(RK_FORM, '$1 ')).forEach(function (w) {
    if (seen[w] || STOPSET[w] || RK_GEN[w] || (w.length < 3 && !/\d/.test(w))) return;
    if (/^(forklar|beskriv|anvand|resoner|sammanfatt|jamfor)/.test(w)) return;
    seen[w] = 1; out.push(w);
  });
  return out;
}
function rkHas(stems, k, forms) {
  if (k.indexOf('F:') === 0) return forms.indexOf(k.slice(2)) >= 0;
  if (k.indexOf('FA:') === 0) return k.slice(3).split('|').some(function (x) { return forms.indexOf(x) >= 0; });
  var p = k.slice(0, Math.min(k.length, 6));
  for (var i = 0; i < stems.length; i++) {
    var s = stems[i];
    if (s === k) return true;
    if (/\d/.test(k)) continue;
    if (k.length >= 4 && s.length >= 4 && (s.indexOf(p) === 0 || k.indexOf(s.slice(0, Math.min(s.length, 6))) === 0)) return true;
    if (k.length >= 5 && s.length > k.length + 2 && s.indexOf(k) >= 0) return true;
    if (k.length >= 3 && s.length > k.length + 2 && (s.slice(-k.length) === k)) return true;   // t.ex. "katjon" innehåller "jon"   // sammansatta ord: "jonbindningar" innehåller "bindning"
  }
  return false;
}
/* Rättar ett öppet svar: {hits:[{ok, part, found:[], miss:[]}], score, words, notes} */
function rkCheck(q, text) {
  text = rkFlat(text);
  var stems = rkStems(text), ft = fold(text), forms = rkFormulas(String(text).replace(/([A-Za-z\)])\s+(\d)/g, '$1$2')).map(function (x) { return x.replace(/[+-]$/, ''); }), words = (String(text).match(/[A-Za-zÅÄÖåäö0-9]+/g) || []).length, res = {hits: [], words: words, notes: []};
  q.p.forEach(function (crit) {
    var keys = rkKeys(crit), found = [], miss = [], need, conc = /slutsats|bedömning|värderar|motiverad/i.test(crit);
    keys.forEach(function (k) { (rkHas(stems, k, forms) ? found : miss).push(k); });
    if (conc) {
      var ok = RK_CONC.test(ft);
      res.hits.push({ok: ok && words >= 15, part: !ok && found.length > 0, found: found, miss: miss});
      return;
    }
    need = keys.length <= 2 ? keys.length : Math.ceil(keys.length * 0.5);
    if (/\beller\b/.test(crit) && keys.length >= 2) need = Math.max(1, Math.ceil(keys.length / 3));
    res.hits.push({ok: keys.length > 0 && found.length >= need, part: found.length > 0 && found.length < need, found: found, miss: miss});
  });
  res.score = res.hits.filter(function (h) { return h.ok; }).length;
  var min = {E: 20, C: 50, A: 90}[q.l] || 25;
  if (!words) res.notes.push('Du har inte skrivit något än.');
  else if (words < min && res.hits.some(function (h) { return !h.ok; })) res.notes.push('Svaret är kort (' + words + ' ord). På ' + q.l + '-nivå brukar ett fullständigt svar vara minst ' + min + ' ord.');
  if (q.l !== 'E' && /forklara|varfor/.test(fold(q.q)) && words && !/eftersom|darfor|vilket|beror pa|leder till|pa grund av|sa att/.test(ft))
    res.notes.push('Förklara orsaker med ord som ”eftersom”, ”därför” och ”vilket leder till”.');
  if (q.l === 'A' && words && !RK_CONC.test(ft)) res.notes.push('På A-nivå ska du avsluta med en slutsats, till exempel ”Slutsatsen är att …”.');
  return res;
}
function rkEsc(s) { return String(s).replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); }
function rkHtml(q, text, before) {
  var r = rkCheck(q, text), n = q.p.length, html = '<div class="ratt" role="status"><h3>Joels rättnings-AI</h3>';
  html += '<p class="ratt-sum">' + (r.score === n ? '<b>✓ Allt som efterfrågas verkar vara med.</b>' : '<b>' + r.score + ' av ' + n + '</b> bedömningspunkter hittade.') + '</p><ul class="ratt-list">';
  q.p.forEach(function (c, i) {
    var h = r.hits[i], cls = h.ok ? 'r-ok' : (h.part ? 'r-part' : 'r-no');
    html += '<li class="' + cls + '"><span class="m" aria-hidden="true">' + (h.ok ? '✓' : (h.part ? '◐' : '✗')) + '</span><span><b>' +
      (h.ok ? 'Med' : (h.part ? 'Delvis' : 'Saknas')) + ':</b> ' + c + '</span></li>';
  });
  html += '</ul>';
  if (r.notes.length) html += '<ul class="ratt-notes">' + r.notes.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul>';
  html += '<p class="ratt-small">AI:n letar efter begreppen i bedömningspunkterna och kan missa om du skriver på ett annat sätt.' +
    (before ? '' : ' Kryssen nedan är förifyllda, ändra dem om den har fel.') + '</p></div>';
  return html;
}

/* ---------- rätt eller fel i hjälpen ---------- */
var RK_CLAIMS = [];   // ämnets egna kontroller av påståenden läggs till här
var RK_ASK = /(har jag ratt|ar (det|detta|mitt svar|svaret|jag) ratt|stammer (det|detta|mitt|svaret)|ratt eller fel|ratta mitt|kolla mitt svar|kolla om|jag svarade|mitt svar|ar det sant|ar det sa|eller hur|visst ar|visst har|\bstammer\b|ratt\s*$)/;
function rkYes(t) { return '<b class="rk-ok">✓ Rätt!</b> ' + t; }
function rkNo(t) { return '<b class="rk-bad">✗ Inte rätt.</b> ' + t; }
function rkClaim(raw) {
  return raw.replace(/^(jag (tror|tycker|svarade|skrev|har skrivit)( att)?|stammer det att|stämmer det att|är det rätt att|ar det ratt att|är det sant att|visst är det så att)\s*/i, '')
    .replace(/[,.]?\s*(har jag rätt|stämmer (det|detta)|är det rätt|eller hur|rätt eller fel|är det sant)\s*\??\s*$/i, '').replace(/\?+\s*$/, '').trim();
}
function rkNum(s) { var m = String(s).match(/-?\d+(?:[.,]\d+)?/); return m ? parseFloat(m[0].replace(',', '.')) : null; }
var RK_WORDNUM = {noll: 0, en: 1, ett: 1, tva: 2, tre: 3, fyra: 4, fem: 5, sex: 6, sju: 7, atta: 8, nio: 9, tio: 10, elva: 11, tolv: 12};
function rkNumIn(f) {
  var m = f.match(/\b(\d+(?:[.,]\d+)?)\b/); if (m) return parseFloat(m[1].replace(',', '.'));
  for (var w in RK_WORDNUM) if (new RegExp('\\b' + w + '\\b').test(f)) return RK_WORDNUM[w];
  return null;
}

/* rätta provfrågan som är öppen */
function rkQuizAnswer(raw, f, it) {
  var q = it.q, given = raw.match(/(?:jag svarade|jag skrev|mitt svar (?:ar|är)|svaret (?:ar|är))\s*:?\s*(.+)$/i), text = given ? given[1].replace(/[,.]?\s*(har jag rätt|stämmer det|är det rätt)\s*\??$/i, '') : it.text;
  if (q.ty === 'mc') {
    if (it.text === '') return {kind: 'calc', html: 'Du har inte valt något svar på fråga ' + (run.i + 1) + ' än. Välj ett alternativ och fråga igen.'};
    return {kind: 'calc', html: it.text === String(q.c) ? rkYes('Du valde rätt alternativ på fråga ' + (run.i + 1) + '.') :
      rkNo('Alternativet du valde på fråga ' + (run.i + 1) + ' stämmer inte.' + (it.done ? ' Rätt svar är: ' + q.o[q.c] : ' Läs alternativen igen och tänk på vad begreppet betyder.'))};
  }
  if (!String(text || '').trim()) return {kind: 'calc', html: 'Du har inte skrivit något svar på fråga ' + (run.i + 1) + ' än. Skriv svaret i provet, eller skriv till exempel ”jag svarade 18”, så rättar jag det.'};
  if (q.ty === 'num') {
    var n = parseNum(String(text)), ok;
    if (n === null) return {kind: 'calc', html: 'Skriv svaret som ett tal, till exempel ”jag svarade 18”.'};
    ok = Math.abs(n - q.ans) <= (q.tol || 0) + 1e-9;
    if (ok) return {kind: 'calc', html: rkYes(String(text).trim() + ' ' + (q.unit || '') + ' är rätt svar på fråga ' + (run.i + 1) + '.')};
    return {kind: 'calc', html: rkNo(String(text).trim() + ' ' + (q.unit || '') + ' stämmer inte på fråga ' + (run.i + 1) + '.' + (it.done ? ' Rätt svar är ' + q.ans + ' ' + (q.unit || '') + '.' : ' Försök igen, eller visa facit i provet. Tips: kolla vilken formel som gäller och räkna steg för steg.'))};
  }
  var r = (typeof rattCheck === 'function' && typeof RATT !== 'undefined' && RATT[q.id]) ? rattCheck(q, text) : rkCheck(q, text), n2 = q.p.length;
  var head = r.score === n2 ? rkYes('Ditt svar på fråga ' + (run.i + 1) + ' verkar ha med allt som efterfrågas (' + n2 + ' av ' + n2 + ').') :
    (r.score === 0 ? rkNo('Ditt svar på fråga ' + (run.i + 1) + ' saknar det mesta som efterfrågas (0 av ' + n2 + ').') :
      '<b class="rk-part">◐ Delvis rätt.</b> Ditt svar på fråga ' + (run.i + 1) + ' har med ' + r.score + ' av ' + n2 + ' delar.');
  var miss = q.p.filter(function (c, i) { return !r.hits[i].ok; });
  var body = miss.length ? '<br><b>Det här saknas eller är oklart:</b><br>' + miss.map(function (c) { return '• ' + c; }).join('<br>') : '';
  var notes = r.notes.length ? '<br><i>' + r.notes.join(' ') + '</i>' : '';
  return {kind: 'calc', html: head + body + notes + '<br><i>Jag letar efter begreppen i bedömningen och kan missa om du skrivit på ett annat sätt.</i>'};
}

function verdictAnswer(raw, f) {
  if (typeof hazardAnswer === 'function' && hazardAnswer(f)) return null;
  if (!RK_ASK.test(f) && !/^(jag tror|stammer det|ar det ratt|ar det sant|visst)/.test(f)) return null;
  var it = (typeof window.helpCurrentItem === 'function') ? window.helpCurrentItem() : null,
    mentionsQuiz = /mitt svar|jag svarade|jag skrev|uppgift|fragan|provet|har jag ratt|ar jag ratt|ratta mitt|kolla mitt/.test(f);
  var claim = rkClaim(raw), cf = fold(claim), r;
  if (it && (mentionsQuiz || cf.length < 4)) return rkQuizAnswer(raw, f, it);
  if (cf.length >= 4) {
    for (var ci = 0; ci < RK_CLAIMS.length && !r; ci++) r = RK_CLAIMS[ci](claim, cf);
    if (r) return {kind: 'calc', html: r};
  }
  if (it) return rkQuizAnswer(raw, f, it);
  if (cf.length >= 4) {
    var info = kbAnswer(claim, cf, true) || corpusAnswer(claim);
    if (info) return {kind: info.kind, html: '<b>Det kan jag inte avgöra säkert.</b> Jämför med det här:<br>' + info.html, chips: info.chips};
  }
  return {kind: 'calc', html: 'Skriv vad du vill att jag ska kontrollera, till exempel ett påstående följt av ”stämmer det?”. Har du en provfråga öppen kan du skriva ”har jag rätt?”.'};
}
window.amneHelpAnswer = function (t) { return helpAnswer(t); };   // för automatiska tester
window.rkCheck = rkCheck; window.rkHtml = rkHtml; window.rkKeys = rkKeys;   // provet ligger i en annan del av skriptet
/*RATT-GEN-END*/
