/* ---------- Kemihjälp: smartare svar (2026-11-30) ----------
   Namngivning av organiska ämnen åt båda hållen, polaritet med resonemang, jämförelse av kokpunkter,
   jonföreningar med sammansatta joner och direkta svar på vanliga "varför"-frågor. */
var ORG_PRE = ['met', 'et', 'prop', 'but', 'pent', 'hex', 'hept', 'okt', 'non', 'dek'];
var ORG_SUB = {metyl: [1, 2, ''], etyl: [2, 4, ''], propyl: [3, 6, ''], fluoro: [0, -1, 'F'], kloro: [0, -1, 'Cl'], bromo: [0, -1, 'Br'], jodo: [0, -1, 'I']};
var ORG_MULT = {di: 2, tri: 3, tetra: 4};
var ORG_KP = {metan: -162, etan: -89, propan: -42, butan: -1, pentan: 36, hexan: 69, heptan: 98, oktan: 126, metanol: 65, etanol: 78, '1-propanol': 97, propanol: 97,
  etansyra: 118, metansyra: 101, eten: -104, etyn: -84};

function orgFoldName(s) { return String(s).toLowerCase().replace(/[åä]/g, 'a').replace(/ö/g, 'o'); }
function hill(c) {
  var out = '', keys;
  if (c.C) out += 'C' + (c.C > 1 ? c.C : '');
  if (c.H) out += 'H' + (c.H > 1 ? c.H : '');
  keys = Object.keys(c).filter(function (k) { return k !== 'C' && k !== 'H' && c[k] > 0; }).sort();
  keys.forEach(function (k) { out += k + (c[k] > 1 ? c[k] : ''); });
  return out;
}
function rep(s, n) { var o = ''; while (n-- > 0) o += s; return o; }
function chainCond(n, end) {   // rak kedja som kondenserad strukturformel
  if (end === 'OH') return n === 1 ? 'CH3OH' : 'CH3' + rep('CH2', n - 2) + 'CH2OH';
  if (end === 'COOH') return n === 1 ? 'HCOOH' : 'CH3' + rep('CH2', n - 2) + 'COOH';
  return n === 1 ? 'CH4' : 'CH3' + rep('CH2', n - 2) + 'CH3';
}

// Tolka ett organiskt namn: "2-metylbutan", "2,3-pentandiol", "3-kloropropansyra", "cyklohexan", "etanol".
function orgParseName(token) {
  var t = orgFoldName(token), letters = t.replace(/[\d,\-\s]/g, ''), pos = (t.match(/\d+(?:,\d+)*/g) || []), subs = [], m, rest, n, bond, suf, cyc, c = {C: 0, H: 0};
  rest = letters;
  while ((m = rest.match(/^(di|tri|tetra)?(metyl|etyl|propyl|fluoro|kloro|bromo|jodo)/))) {
    subs.push({k: m[2], n: ORG_MULT[m[1]] || 1}); rest = rest.slice(m[0].length);
  }
  m = rest.match(/^(cyklo)?(met|et|prop|but|pent|hex|hept|okt|non|dek)(a?dien|an|en|yn)(ol|diol|triol|syra|disyra)?$/);
  if (!m) return null;
  cyc = !!m[1]; n = ORG_PRE.indexOf(m[2]) + 1; bond = m[3] === 'adien' ? 'dien' : m[3]; suf = m[4] || '';
  if (bond !== 'an' && n < 2) return null;
  if (bond === 'dien' && n < 3) return null;
  if (cyc && n < 3) return null;
  if (/syra/.test(suf) && bond !== 'an') return null;
  if (suf === 'disyra' && n < 2) return null;
  c.C = n;
  c.H = bond === 'an' ? 2 * n + 2 : bond === 'en' ? 2 * n : 2 * n - 2;
  if (cyc) c.H -= 2;
  if (suf === 'ol') c.O = 1; else if (suf === 'diol') c.O = 2; else if (suf === 'triol') c.O = 3;
  else if (suf === 'syra') { c.H -= 2; c.O = 2; } else if (suf === 'disyra') { c.H -= 4; c.O = 4; }
  subs.forEach(function (s) { var d = ORG_SUB[s.k]; c.C += d[0] * s.n; c.H += d[1] * s.n; if (d[2]) c[d[2]] = (c[d[2]] || 0) + s.n; });
  if (c.H < 0) return null;
  var cls = /syra/.test(suf) ? 'karboxylsyra' : suf ? 'alkohol' : subs.some(function (s) { return !ORG_SUB[s.k][0]; }) ? 'halogenerat kolväte' :
    cyc ? (bond === 'an' ? 'cykloalkan' : 'cykliskt omättat kolväte') : {an: 'alkan', en: 'alken', yn: 'alkyn', dien: 'alkadien'}[bond];
  return {name: t.replace(/\s+/g, ''), n: n, stem: (cyc ? 'cyklo' : '') + ORG_PRE[n - 1] + (bond === 'dien' ? 'adien' : bond), bond: bond, suf: suf, cyc: cyc, subs: subs, c: c, cls: cls, pos: pos};
}

// Tolka en organisk formel: C3H8, CH3CH2OH, C2H5OH, CH3COOH, HCOOH, CH3(CH2)2CH3.
function orgParseFormula(f) {
  var p = parseFormula(f), c, n, h, o, k;
  if (!p) return null;
  c = p.counts;
  for (k in c) if (['C', 'H', 'O'].indexOf(k) < 0) return null;
  n = c.C || 0; h = c.H || 0; o = c.O || 0;
  if (!n || !h) return null;
  if (!o) {
    if (n === 6 && h === 6) return {name: 'bensen', cls: 'aren', c: c, n: 6, note: 'Bensen är en aren: en sexring med delokaliserade elektroner.'};
    if (h === 2 * n + 2) return orgParseName(ORG_PRE[n - 1] + 'an');
    if (h === 2 * n && n >= 2) { var r = orgParseName(ORG_PRE[n - 1] + 'en'); if (r) { r.alt = (n >= 4 ? 'Var dubbelbindningen sitter syns inte i summaformeln: mellan kol 1 och 2 heter den 1-' + ORG_PRE[n - 1] + 'en, mellan kol 2 och 3 heter den 2-' + ORG_PRE[n - 1] + 'en. ' : '') + (n >= 3 ? 'Samma summaformel har också cyklo' + ORG_PRE[n - 1] + 'an, en ringformad cykloalkan.' : ''); } return r; }
    if (h === 2 * n - 2 && n >= 2) { var y = orgParseName(ORG_PRE[n - 1] + 'yn'); if (y) y.alt = n >= 3 ? 'Samma summaformel har också alkadiener (två dubbelbindningar).' : ''; return y; }
    return null;
  }
  if (o === 1 && /OH$/.test(f) && !/COOH$/.test(f) && h === 2 * n + 2 && n <= 10) {
    var a = orgParseName(ORG_PRE[n - 1] + 'anol');
    if (a && n >= 3) {
      var straight = new RegExp('^CH3(CH2)*CH2OH$').test(f) || /^CH3\(CH2\)\d+OH$/.test(f);
      a.name = straight ? '1-' + a.name : a.name; a.pos = straight ? ['1'] : [];
      a.alt = straight ? '' : 'Var OH-gruppen sitter syns inte i summaformeln: på ett ändkol heter den 1-' + ORG_PRE[n - 1] + 'anol, på kol 2 heter den 2-' + ORG_PRE[n - 1] + 'anol.';
    }
    return a;
  }
  if (o === 2 && (/COOH$/.test(f) || f === 'HCOOH') && h === 2 * n && n <= 10) return orgParseName(ORG_PRE[n - 1] + 'ansyra');
  return null;
}

var ORG_CLS = {
  alkan: 'ett mättat kolväte med bara enkelbindningar. Det är opolärt, så mellan molekylerna finns bara van der Waals-krafter.',
  alken: 'ett omättat kolväte med en dubbelbindning, som gör det mer reaktivt än en alkan. Det är opolärt (van der Waals-krafter).',
  alkyn: 'ett omättat kolväte med en trippelbindning. Det är opolärt (van der Waals-krafter).',
  alkadien: 'ett omättat kolväte med två dubbelbindningar.',
  cykloalkan: 'ett ringformat mättat kolväte (förledet cyklo-).',
  'cykliskt omättat kolväte': 'ett ringformat kolväte med dubbelbindning.',
  alkohol: 'en alkohol: OH-gruppen (hydroxylgruppen) är polär och bildar vätebindningar, så kokpunkten är högre än hos ett kolväte av samma storlek.',
  karboxylsyra: 'en karboxylsyra: COOH-gruppen är polär, bildar vätebindningar och kan lämna ifrån sig en vätejon, så ämnet är surt.',
  'halogenerat kolväte': 'ett kolväte där en eller flera väteatomer har ersatts av en halogen. Halogenen gör molekylen polär.',
  aren: 'en aren (aromatiskt kolväte).'
};
var ORG_TRIV = {etansyra: 'ättiksyra', metansyra: 'myrsyra', etyn: 'acetylen', etanol: 'vanlig alkohol (sprit)'};
var ORG_SUBNAME = {metyl: 'metylgrupp (–CH<sub>3</sub>)', etyl: 'etylgrupp (–C<sub>2</sub>H<sub>5</sub>)', propyl: 'propylgrupp', fluoro: 'fluoratom', kloro: 'kloratom', bromo: 'bromatom', jodo: 'jodatom'};

function orgHtml(o, asked) {
  var fm = hill(o.c), p = parseFormula(fm), parts = [], main;
  main = '<b>' + cap(o.name) + '</b>' + (ORG_TRIV[o.name] ? ' (' + ORG_TRIV[o.name] + ')' : '') + (asked ? ' har summaformeln <b>' + subH(fm) + '</b>' : ': summaformel <b>' + subH(fm) + '</b>');
  if (o.subs && !o.subs.length && !o.cyc && o.cls !== 'aren' && (o.bond === 'an' && (o.suf === '' || o.suf === 'ol' && (!o.pos.length || o.pos[0] === '1') || o.suf === 'syra'))) {
    var cond = chainCond(o.n, o.suf === 'ol' ? 'OH' : o.suf === 'syra' ? 'COOH' : '');
    if (cond !== fm) main += ', kondenserad strukturformel ' + subH(cond);
  }
  parts.push(main + '.');
  parts.push('Det är ' + (ORG_CLS[o.cls] || o.cls + '.'));
  if (o.subs && (o.subs.length || o.suf || o.bond !== 'an' || o.cyc)) {
    var d = 'Stamkolvätet har <b>' + o.n + ' kol</b> (' + ORG_PRE[o.n - 1] + '-)';
    if (o.subs.length) d += ', och ' + o.subs.map(function (s) { return (s.n > 1 ? s.n + ' st ' : 'en ') + ORG_SUBNAME[s.k]; }).join(' och ') + ' sitter som substituent' + (o.subs.length > 1 || o.subs[0].n > 1 ? 'er' : '');
    if (o.pos && o.pos.length) d += '. Siffrorna (' + o.pos.join(', ') + ') anger vilka kol i kedjan som har substituenter, funktionella grupper eller dubbelbindning';
    parts.push(d + '.');
  } else if (o.n) parts.push('Kedjan har <b>' + o.n + ' kolatom' + (o.n > 1 ? 'er' : '') + '</b> (' + ORG_PRE[o.n - 1] + '-).');
  if (o.subs && o.subs.length && o.cls === 'alkan' && o.c.C <= 10) parts.push('Den är en <b>strukturisomer</b> till ' + ORG_PRE[o.c.C - 1] + 'an, som har samma summaformel men en rak kedja.');
  if (o.alt) parts.push(o.alt);
  if (o.note) parts.push(o.note);
  if (ORG_KP[o.name] != null) parts.push('Kokpunkt ungefär ' + String(ORG_KP[o.name]).replace('-', '−') + ' °C.');
  if (p) parts.push('Molekylmassa: ' + massOf(p).text + '.');
  return parts.join(' ');
}

function orgAnswer(raw, f) {
  var toks = raw.split(/[\s;:!?]+/), i, t, o;
  // först formler
  for (i = 0; i < toks.length; i++) {
    t = toks[i].replace(/[.,]+$/, '');
    if (/^[A-Z(][A-Za-z0-9()]*$/.test(t) && /C/.test(t) && /H/.test(t) && (o = orgParseFormula(t))) {
      return {kind: 'calc', html: orgHtml(o, false), chips: [o.cls === 'alkohol' ? 'org-alkohol' : o.cls === 'karboxylsyra' ? 'org-karboxylsyra' : 'org-namngivning', 'org-prefix']};
    }
  }
  // sedan namn (även med siffror och bindestreck)
  var cands = raw.match(/[0-9A-Za-zÅÄÖåäö,\-]+/g) || [];
  for (i = 0; i < cands.length; i++) {
    t = cands[i].replace(/^[,\-]+|[,\-]+$/g, '');
    if (!/[a-zåäö]{3}/i.test(t)) continue;
    if ((o = orgParseName(t))) {
      if (/^(alk|cyklo$)/.test(o.name)) continue;
      var asked = /formel|summaformel|hur manga|antal|skriv|rita/.test(f);
      return {kind: 'calc', html: orgHtml(o, asked), chips: [o.cls === 'alkohol' ? 'org-alkohol' : o.cls === 'karboxylsyra' ? 'org-karboxylsyra' : o.subs.length ? 'org-substituent' : 'org-alkan', 'org-namngivning']};
    }
  }
  return null;
}

/* ----- ämnen som jämförs i polaritet och kokpunkt ----- */
// f: formel, n: namn, k: kraft mellan partiklarna (4 jon, 3 vätebindning, 2 dipol-dipol, 1 van der Waals), kp: kokpunkt °C, pol: förklaring
var SUBST = [
  {f: 'H2O', n: 'vatten', w: 'vatten', k: 3, kp: 100, pol: 'polär. O–H-bindningarna är polära (skillnad i elektronegativitet 3,4 − 2,2 = 1,2) och molekylen är <b>vinklad</b>, så laddningarna tar inte ut varandra: syresidan blir δ− och vätesidan δ+. Molekylen är en dipol och bildar vätebindningar.'},
  {f: 'NH3', n: 'ammoniak', w: 'ammoniak', k: 3, kp: -33, pol: 'polär. N–H-bindningarna är polära (3,0 − 2,2 = 0,8) och molekylen är pyramidformad med ett fritt elektronpar på kvävet, så den är en dipol. Den bildar vätebindningar.'},
  {f: 'HF', n: 'vätefluorid', w: 'vatefluorid', k: 3, kp: 20, pol: 'polär. H–F-bindningen är mycket polär (4,0 − 2,2 = 1,8) och molekylen har bara en bindning, så den är en dipol. Den bildar vätebindningar.'},
  {f: 'HCl', n: 'väteklorid', w: 'vateklorid|saltsyra', k: 2, kp: -85, pol: 'polär. H–Cl-bindningen är polär (3,2 − 2,2 = 1,0), och eftersom molekylen bara har en bindning kan laddningarna inte ta ut varandra. Klor blir δ− och väte δ+, så molekylen är en dipol (dipol-dipolbindningar, inga vätebindningar).'},
  {f: 'HBr', n: 'vätebromid', w: 'vatebromid', k: 2, kp: -67, pol: 'polär. H–Br-bindningen är polär (3,0 − 2,2 = 0,8) och molekylen har bara en bindning, så den är en dipol.'},
  {f: 'CO2', n: 'koldioxid', w: 'koldioxid', k: 1, kp: -78, kpTxt: 'sublimerar vid −78 °C', pol: 'opolär. C=O-bindningarna är polära (3,4 − 2,6 = 0,8), men molekylen är <b>rak och symmetrisk</b> (O=C=O), så de två bindningarnas laddningsförskjutningar tar ut varandra. Molekylen är ingen dipol, och mellan molekylerna finns bara van der Waals-krafter.'},
  {f: 'CH4', n: 'metan', w: 'metan', k: 1, kp: -162, pol: 'opolär. C–H-bindningarna är nästan opolära (2,6 − 2,2 = 0,4) och molekylen är symmetrisk (tetraeder). Mellan molekylerna finns bara van der Waals-krafter.'},
  {f: 'CCl4', n: 'koltetraklorid', w: 'koltetraklorid|tetraklormetan', k: 1, kp: 77, pol: 'opolär. C–Cl-bindningarna är polära (3,2 − 2,6 = 0,6), men molekylen är en symmetrisk tetraeder, så laddningsförskjutningarna tar ut varandra.'},
  {f: 'O2', n: 'syrgas', w: 'syrgas', k: 1, kp: -183, pol: 'opolär. Båda atomerna är syre, så det finns ingen skillnad i elektronegativitet.'},
  {f: 'N2', n: 'kvävgas', w: 'kvavgas', k: 1, kp: -196, pol: 'opolär. Båda atomerna är likadana, så det finns ingen skillnad i elektronegativitet.'},
  {f: 'H2', n: 'vätgas', w: 'vatgas', k: 1, kp: -253, pol: 'opolär. Båda atomerna är väte, så elektronparet delas helt lika.'},
  {f: 'Cl2', n: 'klorgas', w: 'klorgas', k: 1, kp: -34, pol: 'opolär. Båda atomerna är klor, så det finns ingen skillnad i elektronegativitet.'},
  {f: 'NaCl', n: 'natriumklorid', w: 'natriumklorid|koksalt|bordssalt', k: 4, kp: 1465, pol: 'inte en molekyl utan en <b>jonförening</b>. Skillnaden i elektronegativitet är 3,2 − 0,9 = 2,3, alltså över 1,9, så det blir jonbindning mellan Na<sup>+</sup> och Cl<sup>−</sup>.'}
];
var KNAME = {1: 'van der Waals-krafter', 2: 'dipol-dipolbindningar', 3: 'vätebindningar', 4: 'jonbindningar (en jonförening)'};

function substFromOrg(o) {
  if (!o) return null;
  var fm = hill(o.c), p = parseFormula(fm), k = o.cls === 'alkohol' || o.cls === 'karboxylsyra' ? 3 : o.cls === 'halogenerat kolväte' ? 2 : 1;
  return {f: fm, n: o.name, k: k, kp: ORG_KP[o.name], m: p ? massOf(p).sum : 0, org: o,
    pol: k === 3 ? 'polär. ' + (o.cls === 'alkohol' ? 'OH-gruppen' : 'COOH-gruppen') + ' är polär och bildar vätebindningar, medan kolkedjan är opolär.' :
      k === 2 ? 'polär, eftersom halogenatomen drar elektronerna till sig.' : 'opolär. Den består bara av kol och väte (C–H 0,4 i skillnad), så mellan molekylerna finns bara van der Waals-krafter.'};
}
function findSubstances(raw) {
  var out = [], seen = {}, f = ' ' + fold(raw) + ' ', toks = raw.split(/[\s;:!?]+/), cands = raw.match(/[0-9A-Za-zÅÄÖåäö,\-]+/g) || [];
  function add(s, at) { if (s && !seen[s.f]) { seen[s.f] = true; s.at = at; out.push(s); } }
  SUBST.forEach(function (s) {
    var i = f.search(new RegExp(' (' + s.w + ')(en|et|s)? '));
    if (i >= 0) add(Object.assign({m: massOf(parseFormula(s.f)).sum}, s), i);
  });
  toks.forEach(function (t) {
    t = t.replace(/[.,]+$/, '');
    if (!/^[A-Z][A-Za-z0-9()]*$/.test(t)) return;
    var at = raw.indexOf(t), s = SUBST.filter(function (x) { return x.f === t; })[0];
    if (s) add(Object.assign({m: massOf(parseFormula(s.f)).sum}, s), at);
    else if (/C/.test(t) && /H/.test(t)) add(substFromOrg(orgParseFormula(t)), at);
  });
  cands.forEach(function (t) {
    var o = orgParseName(t.replace(/^[,\-]+|[,\-]+$/g, ''));
    if (o && !SUBST.some(function (s) { return s.f === hill(o.c) && seen[s.f]; })) add(substFromOrg(o), raw.indexOf(t));
  });
  out.sort(function (a, b) { return a.at - b.at; });
  return out;
}

function polarAnswer(raw, f) {
  if (!/\b(polar|polart|polara|opolar|opolart|dipol|dipoler)\b/.test(f)) return null;
  var s = findSubstances(raw);
  if (!s.length) return null;
  return {kind: 'calc', html: s.slice(0, 2).map(function (x) { return '<b>' + cap(x.n) + '</b> (' + subH(x.f) + ') är ' + x.pol; }).join('<br>'), chips: ['dipol', 'elektronegativitet', 'polar-kovalent']};
}

function kpTxt(x) { return x.kpTxt || (x.kp != null ? 'kokpunkt ' + String(x.kp).replace('-', '−') + ' °C' : ''); }
function boilAnswer(raw, f) {
  if (!/kokpunkt|koka|kokar|smaltpunkt|avdunsta/.test(f)) return null;
  var s = findSubstances(raw), a, b, hi, lo, why;
  if (s.length < 2) return null;
  a = s[0]; b = s[1];
  if (a.k !== b.k) { hi = a.k > b.k ? a : b; lo = hi === a ? b : a; }
  else if (a.f === 'H2O' || b.f === 'H2O') { hi = a.f === 'H2O' ? a : b; lo = hi === a ? b : a; }
  else { hi = a.m >= b.m ? a : b; lo = hi === a ? b : a; }
  if (hi.k !== lo.k) {
    why = 'Mellan ' + hi.n + 'molekylerna finns <b>' + KNAME[hi.k] + '</b>, men mellan ' + lo.n + 'molekylerna bara <b>' + KNAME[lo.k] + '</b>. Starkare krafter mellan partiklarna kräver mer energi för att brytas, så ' + hi.n + ' måste värmas mer innan det kokar.';
    if (hi.k === 4) why = hi.n + ' är en jonförening där jonerna hålls ihop av starka jonbindningar i en kristall, medan ' + lo.n + ' bara har ' + KNAME[lo.k] + ' mellan molekylerna. Jonbindningarna kräver mycket mer energi att bryta.';
  } else if (hi.f === 'H2O') {
    why = 'Båda bildar vätebindningar, men vatten kan bilda <b>fler vätebindningar per molekyl</b> (två väten och två fria elektronpar), och resten av molekylen är liten, så vätebindningarna betyder mer.';
  } else {
    why = 'Båda har ' + KNAME[hi.k] + ' mellan molekylerna. ' + cap(hi.n) + ' är en <b>större molekyl</b> (' + dec(hi.m, 0) + ' u mot ' + dec(lo.m, 0) + ' u) med fler elektroner, så van der Waals-krafterna blir starkare och kokpunkten högre.';
  }
  var kp = [hi, lo].filter(function (x) { return kpTxt(x); }).map(function (x) { return x.n + ': ' + kpTxt(x); });
  return {kind: 'calc', html: '<b>' + cap(hi.n) + '</b> har högre kokpunkt än ' + lo.n + '. ' + why + (kp.length ? ' (' + kp.join(', ') + '.)' : ''), chips: ['kokpunkt-bindning', 'vatebindning', 'van-der-waals']};
}

/* ----- jonföreningar med sammansatta joner ----- */
var SALT_CAT = {natrium: ['Na', 1], kalium: ['K', 1], litium: ['Li', 1], silver: ['Ag', 1], ammonium: ['NH4', 1, 1], magnesium: ['Mg', 2], kalcium: ['Ca', 2], barium: ['Ba', 2], zink: ['Zn', 2], aluminium: ['Al', 3]};
var SALT_AN = {sulfat: ['SO4', 2, 1], nitrat: ['NO3', 1, 1], karbonat: ['CO3', 2, 1], fosfat: ['PO4', 3, 1], hydroxid: ['OH', 1, 1], vatekarbonat: ['HCO3', 1, 1],
  klorid: ['Cl', 1], bromid: ['Br', 1], jodid: ['I', 1], fluorid: ['F', 1], oxid: ['O', 2], sulfid: ['S', 2]};
var SALT_DISP = {vatekarbonat: 'vätekarbonat'};
function saltGcd(a, b) { return b ? saltGcd(b, a % b) : a; }
function saltFormula(cn, an) {
  var c = SALT_CAT[cn], a = SALT_AN[an], g = saltGcd(c[1], a[1]), nc = a[1] / g, na = c[1] / g;
  function part(sym, poly, n) { return n > 1 ? (poly ? '(' + sym + ')' + n : sym + n) : sym; }
  return {f: part(c[0], c[2], nc) + part(a[0], a[2], na), nc: nc, na: na, c: c, a: a};
}
var SALT_BYF = {};
Object.keys(SALT_CAT).forEach(function (cn) { Object.keys(SALT_AN).forEach(function (an) { if (SALT_CAT[cn][2] || SALT_AN[an][2]) SALT_BYF[saltFormula(cn, an).f] = [cn, an]; }); });
function ionTxt(sym, ch, poly) { var a = Math.abs(ch); return subH(sym) + '<sup>' + (a > 1 ? a : '') + (ch > 0 ? '+' : '−') + '</sup>'; }
function saltAnswer(raw, f) {
  var toks = raw.split(/[\s;:!?]+/), i, t, hit = null, words = fold(raw).split(' ');
  for (i = 0; i < toks.length && !hit; i++) { t = toks[i].replace(/[.,]+$/, ''); if (SALT_BYF[t]) hit = SALT_BYF[t]; }
  for (i = 0; i < words.length && !hit; i++) {
    var m = words[i].match(/^(natrium|kalium|litium|silver|ammonium|magnesium|kalcium|barium|zink|aluminium)(sulfat|nitrat|karbonat|fosfat|hydroxid|vatekarbonat|klorid|bromid|jodid|fluorid|oxid|sulfid)(en|et)?$/);
    if (m && (SALT_CAT[m[1]][2] || SALT_AN[m[2]][2])) hit = [m[1], m[2]];
  }
  if (!hit) return null;
  var s = saltFormula(hit[0], hit[1]), name = hit[0] + (SALT_DISP[hit[1]] || hit[1]);
  var plus = s.nc + ' · (+' + s.c[1] + ')', minus = s.na + ' · (−' + s.a[1] + ')';
  return {kind: 'calc', chips: ['sammansatta-joner', 'jonforening', 'formelenhet'], html: '<b>' + cap(name) + '</b> har formeln <b>' + subH(s.f) + '</b>. Den är en jonförening av ' +
    (SALT_CAT[hit[0]][0] === 'NH4' ? 'ammoniumjoner ' : hit[0] + 'joner ') + ionTxt(s.c[0], s.c[1]) + ' och ' + (SALT_DISP[hit[1]] || hit[1]) + 'joner ' + ionTxt(s.a[0], -s.a[1]) + '. ' +
    'Laddningarna ska ta ut varandra: ' + plus + ' + ' + minus + ' = 0, så det går ' + s.nc + ' ' + (SALT_CAT[hit[0]][0] === 'NH4' ? 'ammoniumjon' : hit[0] + 'jon') + (s.nc > 1 ? 'er' : '') + ' på ' + s.na + ' ' + (SALT_DISP[hit[1]] || hit[1]) + 'jon' + (s.na > 1 ? 'er' : '') + '.' +
    (s.c[2] || s.a[2] ? ' En sammansatt jon står inom parentes när det behövs mer än en av den.' : '')};
}

/* ----- vanliga "varför"-frågor som annars fastnar på ett enskilt ord ----- */
var TRIG = [
  [/\bkol\b.*speciell|speciell.*\bkol\b|varfor finns (sa )?manga kolforeningar|kol.*fyra bindningar/, 'org-kol'],
  [/vatten.*hog(a|re)? kokpunkt|kokpunkt.*vatten.*hog|varfor kokar vatten/, 'bind-vatten-kp'],
  [/salt.*los.*vatten|vatten.*los.*salt|olja.*vatten|vatten.*olja/, 'bind-salt-los'],
  [/intramolekyl.*intermolekyl|intermolekyl.*intramolekyl/, 'bind-intra-inter'],
  [/(jonbindning.*kovalent|kovalent.*jonbindning)/, 'bind-jon-kov'],
  [/kemisk.*fysikalisk|fysikalisk.*kemisk/, 'mat-kemfys'],
  [/\b(suspension|emulsion)/, 'mat-susp'],
  [/kokpunkt.*(kedj|langre|storre molekyl)|(kedj|langre).*kokpunkt/, 'org-kokpunkt'],
  [/\balkan.*\balken|\balken.*\balkan/, 'org-alk-skillnad'],
  [/\bester(n|na|rar)?\b/, 'org-ester'],
  [/hydroxi(l)?grupp|hydroxylgrupp/, 'org-alkohol'],
  [/\b(vad ar|forklara)\b.*\b(kolvate|kolvaten)\b/, 'org-kolvate']
];
function trigAnswer(raw, f) {
  for (var i = 0; i < TRIG.length; i++) if (TRIG[i][0].test(f) && BYID[TRIG[i][1]]) return kbResult(BYID[TRIG[i][1]]);
  return null;
}
// två organiska ämnen i samma fråga: jämför dem kort
function orgCompare(raw, f) {
  if (!/skillnad|jamfor|jamfora|kontra|\bvs\b|\beller\b|\boch\b/.test(f)) return null;
  var s = findSubstances(raw).filter(function (x) { return x.org; });
  if (s.length < 2) return null;
  var a = s[0].org, b = s[1].org, line = function (o) { return '<b>' + cap(o.name) + '</b> (' + subH(hill(o.c)) + '): ' + cap(ORG_CLS[o.cls].split('. ')[0].replace(/\.$/, '')) + '.'; };
  var diff = '';
  if (a.n === b.n && a.cls !== b.cls) diff = ' Båda har ' + a.n + ' kol, men ' + (a.c.H !== b.c.H ? 'de har olika många väteatomer (' + a.c.H + ' mot ' + b.c.H + ') och ' : '') + 'olika ämnesklass, så egenskaperna skiljer sig.';
  else if (a.cls === b.cls && a.n !== b.n) diff = ' Båda är ' + a.cls + 'er, men ' + (a.n > b.n ? a.name : b.name) + ' har längre kedja och därför starkare van der Waals-krafter och högre kokpunkt.';
  return {kind: 'calc', html: line(a) + '<br>' + line(b) + diff, chips: ['org-alk-skillnad', 'org-funktionell']};
}
function smartAnswer(raw, f) {
  return boilAnswer(raw, f) || polarAnswer(raw, f) || orgCompare(raw, f) || trigAnswer(raw, f) || saltAnswer(raw, f) || orgAnswer(raw, f) ||
    (/namnge|namnger|namngivning|namnges/.test(f) && BYID['org-namngivning'] && /organisk|kolvate|alkan|alken|alkohol|syra|kedja|substituent/.test(f) ? kbResult(BYID['org-namngivning']) : null);
}
