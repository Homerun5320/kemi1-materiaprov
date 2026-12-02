/*RATT-KEMI-START*/
/* ---------- Joels rättnings-AI (Kemi) ----------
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
    var x = m[2], els = x.match(/[A-Z][a-z]?/g) || [], ok = els.every(function (e) { return SYM[e]; });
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

/* ---------- rätt eller fel i Kemihjälpen ---------- */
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

/* påståenden om ett grundämne */
function rkElementClaim(claim, f) {
  var els = findElements(claim), e, n, val, what, real, valens;
  if (els.length !== 1) return null;
  e = els[0].e; n = rkNumIn(f.replace(new RegExp('\\b' + fold(e.s) + '\\b'), ' '));
  valens = pseValens(e);
  var checks = [
    [/valenselektron/, function () { return valens ? +valens : null; }, 'valenselektroner'],
    [/proton/, function () { return e.z; }, 'protoner'],
    [/neutron/, function () { return ISO[e.z] != null ? ISO[e.z] - e.z : null; }, 'neutroner (i den vanligaste isotopen, masstal ' + ISO[e.z] + ')'],
    [/elektronskal|\bskal\b/, function () { return e.p; }, 'elektronskal'],
    [/elektron/, function () { return e.z; }, 'elektroner (som neutral atom)'],
    [/atomnummer/, function () { return e.z; }, 'som atomnummer'],
    [/masstal/, function () { return ISO[e.z]; }, 'som masstal (vanligaste isotopen)'],
    [/grupp/, function () { return e.g; }, ''],
    [/period/, function () { return e.p; }, '']
  ];
  for (var i = 0; i < checks.length; i++) {
    if (!checks[i][0].test(f) || n === null) continue;
    real = checks[i][1]();
    if (real == null) return null;
    what = /grupp/.test(f) && checks[i][0].source === 'grupp' ? 'ligger i grupp ' + real : (checks[i][0].source === 'period' ? 'ligger i period ' + real : 'har ' + real + ' ' + checks[i][2]);
    if (checks[i][0].source === 'grupp') what = 'ligger i grupp ' + real;
    return n === real ? rkYes(cap(e.n) + ' ' + what + '.') : rkNo(cap(e.n) + ' ' + what + ', inte ' + n + '.');
  }
  var metal = e.c === 'm', kinds = [
    ['adelgas', e.g === 18, 'en ädelgas'], ['halogen', e.g === 17, 'en halogen'], ['alkalisk jordartsmetall', e.g === 2, 'en alkalisk jordartsmetall'],
    ['alkalimetall', e.g === 1 && e.z > 1, 'en alkalimetall'], ['overgangsmetall', e.g >= 3 && e.g <= 12, 'en övergångsmetall'],
    ['halvmetall', e.c === 'h', 'en halvmetall'], ['ickemetall', e.c === 'i' || e.c === 'a', 'en ickemetall'], ['metall', metal, 'en metall']];
  var what = e.g === 18 ? 'en ädelgas' : e.g === 17 ? 'en halogen' : (e.g === 1 && e.z > 1) ? 'en alkalimetall' : e.g === 2 ? 'en alkalisk jordartsmetall' :
    (e.g >= 3 && e.g <= 12) ? 'en övergångsmetall' : e.c === 'h' ? 'en halvmetall' : metal ? 'en metall' : 'en ickemetall';
  for (var k = 0; k < kinds.length; k++) {
    if (f.indexOf(kinds[k][0]) < 0) continue;
    var neg = /\binte\b|\bej\b/.test(f), is = kinds[k][1], truth = neg ? !is : is,
      txt = cap(e.n) + ' är ' + what + ' (grupp ' + e.g + ', period ' + e.p + ').';
    return truth ? rkYes(txt) : rkNo(txt);
  }
  return null;
}
function lower1(s) { s = String(s || ''); return s.charAt(0).toLowerCase() + s.slice(1); }

/* polär / opolär, bindningstyp och kokpunkt */
function rkSubstClaim(claim, f) {
  var s = findSubstances(claim), x, saysOp, saysPol, neg, isPol, hi;
  if (/\b(polar|polart|polara|opolar|opolart|dipol)\b/.test(f) && s.length === 1) {
    x = s[0]; if (!x.pol) return null;
    isPol = /^polär/.test(x.pol) || /^en jon/.test(x.pol);
    saysOp = /\bopolar|\bopolart/.test(f); saysPol = !saysOp; neg = /\binte\b|\bej\b/.test(f);
    var claimPol = saysPol !== neg;
    var desc = '<b>' + cap(x.n) + '</b> (' + subH(x.f) + ') är ' + x.pol;
    return claimPol === isPol ? rkYes(desc) : rkNo(desc);
  }
  if (/hogre kokpunkt|hogst kokpunkt|lagre kokpunkt|lagst kokpunkt|kokar (vid )?(hogre|lagre)/.test(f) && s.length >= 2) {
    var r = boilAnswer('Vilken har högst kokpunkt, ' + s[0].n + ' eller ' + s[1].n + '?', 'vilken har hogst kokpunkt');
    if (!r) return null;
    var winner = (s[0].k !== s[1].k) ? (s[0].k > s[1].k ? s[0] : s[1]) : (s[0].f === 'H2O' ? s[0] : s[1].f === 'H2O' ? s[1] : (s[0].m >= s[1].m ? s[0] : s[1]));
    var low = /lagre|lagst/.test(f), said = s[0];   // "X har högre kokpunkt än Y": X är den som påstås vara högst
    var correct = low ? said !== winner : said === winner;
    return correct ? rkYes(r.html) : rkNo(r.html);
  }
  return null;
}
function rkBondClaim(claim, f) {
  var kinds = [['jonbindning', 'jon'], ['metallbindning', 'metall'], ['kovalent', 'kovalent'], ['vatebindning', 'vate'], ['van der waals', 'vdw'], ['dipol dipol', 'dipol']], said = null, i;
  for (i = 0; i < kinds.length; i++) if (f.indexOf(kinds[i][0]) >= 0) { said = kinds[i][1]; break; }
  if (!said || said === 'vate' || said === 'vdw' || said === 'dipol') {
    if (said && /mellan/.test(f)) {
      var s = findSubstances(claim.replace(/molekyl\w*/gi, ' ').replace(/(\w+)(?=\s)/g, '$1'));
      if (s.length === 1 && s[0].k) {
        var map = {vate: 3, dipol: 2, vdw: 1}, real = s[0].k, txt = 'Mellan ' + s[0].n + 'molekylerna är de starkaste krafterna <b>' + KNAME[real] + '</b>.';
        if (real === 4) txt = cap(s[0].n) + ' är en jonförening, så det är jonbindningar mellan jonerna.';
        return map[said] === real || (said === 'vdw' && real >= 1 && real !== 4) ? rkYes(txt + (said === 'vdw' && real > 1 ? ' Van der Waals-krafter finns också, men de är inte de starkaste.' : '')) : rkNo(txt);
      }
    }
    return null;
  }
  var r = bondAnswer(claim.replace(/jonbindning\w*|metallbindning\w*|kovalent\w*( bindning\w*)?/gi, 'bindning'),
    fold(claim).replace(/jonbindning\w*|metallbindning\w*|kovalent\w*/g, 'bindning'));
  if (!r) return null;
  var t = fold(plain(r.html)), real2 = /jonbindning|jonforening/.test(t) ? 'jon' : (/metallbindning/.test(t) ? 'metall' : (/kovalent/.test(t) ? 'kovalent' : null));
  if (!real2) return null;
  return said === real2 ? rkYes(r.html) : rkNo(r.html);
}

/* rätta provfrågan som är öppen */
function rkQuizAnswer(raw, f, it) {
  var q = it.q, given = raw.match(/(?:jag svarade|jag skrev|mitt svar (?:ar|är)|svaret (?:ar|är))\s*:?\s*(.+)$/i), text = given ? given[1].replace(/[,.]?\s*(har jag rätt|stämmer det|är det rätt)\s*\??$/i, '') : it.text;
  if (!String(text || '').trim()) return {kind: 'calc', html: 'Du har inte skrivit något svar på fråga ' + (run.i + 1) + ' än. Skriv svaret i provet, eller skriv till exempel ”jag svarade 18”, så rättar jag det.'};
  if (q.ty === 'num') {
    var n = parseNum(String(text)), ok;
    if (n === null) return {kind: 'calc', html: 'Skriv svaret som ett tal, till exempel ”jag svarade 18”.'};
    ok = Math.abs(n - q.ans) <= (q.tol || 0) + 1e-9;
    if (ok) return {kind: 'calc', html: rkYes(String(text).trim() + ' ' + (q.unit || '') + ' är rätt svar på fråga ' + (run.i + 1) + '.')};
    return {kind: 'calc', html: rkNo(String(text).trim() + ' ' + (q.unit || '') + ' stämmer inte på fråga ' + (run.i + 1) + '.' + (it.done ? ' Rätt svar är ' + q.ans + ' ' + (q.unit || '') + '.' : ' Försök igen, eller visa facit i provet. Tips: kolla vilken formel som gäller och räkna steg för steg.'))};
  }
  var r = rkCheck(q, text), n2 = q.p.length;
  var head = r.score === n2 ? rkYes('Ditt svar på fråga ' + (run.i + 1) + ' verkar ha med allt som efterfrågas (' + n2 + ' av ' + n2 + ').') :
    (r.score === 0 ? rkNo('Ditt svar på fråga ' + (run.i + 1) + ' saknar det mesta som efterfrågas (0 av ' + n2 + ').') :
      '<b class="rk-part">◐ Delvis rätt.</b> Ditt svar på fråga ' + (run.i + 1) + ' har med ' + r.score + ' av ' + n2 + ' delar.');
  var miss = q.p.filter(function (c, i) { return !r.hits[i].ok; });
  var body = miss.length ? '<br><b>Det här saknas eller är oklart:</b><br>' + miss.map(function (c) { return '• ' + c; }).join('<br>') : '';
  var notes = r.notes.length ? '<br><i>' + r.notes.join(' ') + '</i>' : '';
  return {kind: 'calc', html: head + body + notes + '<br><i>Jag letar efter begreppen i bedömningen och kan missa om du skrivit på ett annat sätt.</i>'};
}

function verdictAnswer(raw, f) {
  if (hazardAnswer(f)) return null;
  if (!RK_ASK.test(f) && !/^(jag tror|stammer det|ar det ratt|ar det sant|visst)/.test(f)) return null;
  var it = (typeof window.helpCurrentItem === 'function') ? window.helpCurrentItem() : null,
    mentionsQuiz = /mitt svar|jag svarade|jag skrev|uppgift|fragan|provet|har jag ratt|ar jag ratt|ratta mitt|kolla mitt/.test(f);
  var claim = rkClaim(raw), cf = fold(claim), r;
  if (it && (mentionsQuiz || cf.length < 4)) return rkQuizAnswer(raw, f, it);
  if (cf.length >= 4) {
    r = /bindning|krafter|van der waals/.test(cf) ? (rkBondClaim(claim, cf) || rkSubstClaim(claim, cf)) : (rkElementClaim(claim, cf) || rkSubstClaim(claim, cf) || rkBondClaim(claim, cf));
    if (r) return {kind: 'calc', html: r};
  }
  if (it) return rkQuizAnswer(raw, f, it);
  if (cf.length >= 4) {
    var info = kbAnswer(claim, cf, true) || corpusAnswer(claim);
    if (info) return {kind: info.kind, html: '<b>Det kan jag inte avgöra säkert.</b> Jämför med det här:<br>' + info.html, chips: info.chips};
  }
  return {kind: 'calc', html: 'Skriv vad du vill att jag ska kontrollera, till exempel ”Natrium har 11 protoner, stämmer det?” eller ”Är CO2 polär?”. Har du en provfråga öppen kan du skriva ”har jag rätt?”.'};
}
window.kemiHelpAnswer = function (t) { return helpAnswer(t); };   // för automatiska tester
window.rkCheck = rkCheck; window.rkHtml = rkHtml; window.rkKeys = rkKeys;   // provet ligger i en annan del av skriptet
/*RATT-KEMI-END*/
