/*LEVANDE-START*/
/* (gemensam version för Historia och Religion, byggd från kalla/kemi/levande.js) */
/* ---------- Levande Kemihjälp: samtalslager ovanpå svaren ----------
   Gör svaren korta och riktade mot frågan, minns vad ni pratar om, förstår följdfrågor
   ("varför då?", "ge ett exempel", "förklara enklare", "mer", "hur många protoner har den?"),
   svarar på två frågor i samma meddelande och kan förhöra dig ("testa mig").
   Allt körs i webbläsaren, inget skickas och inget hittas på: alla meningar kommer från sidans eget material. */
var LV = {last: null, quiz: null, asked: {}};
var LV_FOLLOW = [{t: 'Varför?', q: 'Varför då?'}, {t: 'Ge ett exempel', q: 'Ge ett exempel'}, {t: 'Förklara enklare', q: 'Förklara enklare'}, {t: 'Testa mig', q: 'Testa mig'}];

function lvSents(html) {
  var out = [], cur = '', depth = 0, i, c, a = String(html);
  for (i = 0; i < a.length; i++) {
    c = a.charAt(i); cur += c;
    if (c === '<') depth++;
    else if (c === '>') depth = Math.max(0, depth - 1);
    else if (depth === 0 && (c === '.' || c === '!' || c === '?') && (i + 1 === a.length || /\s/.test(a.charAt(i + 1))) &&
      !(c === '.' && /(\bt\.ex|\bca|\bbl\.a|\bdvs|\bosv|\bnr|\d)\.$/i.test(cur.slice(-6)))) {
      if (cur.trim()) out.push(tidyTags(cur.trim())); cur = '';
    }
  }
  if (cur.trim()) out.push(tidyTags(cur.trim()));
  return out.map(function (s) { return s.replace(/^(<br>\s*)+/, ''); }).filter(function (s) { return plain(s).replace(/\s/g, '').length > 2; });
}
function lvStems(t) { return prep(plain(String(t)), true).sts; }
function lvQType(f) {
  if (/^(varfor|hur kommer det sig|vad beror|vad orsakar)|\bvarfor\b/.test(f)) return 'why';
  if (/skillnad|skiljer|jamfor|\bkontra\b|\bvs\b/.test(f)) return 'diff';
  if (/exempel/.test(f)) return 'ex';
  if (/^(hur)\b/.test(f)) return 'how';
  if (/^(vad ar|vad betyder|vad menas|vad innebar|forklara|beskriv|vad kallas)/.test(f)) return 'def';
  return 'gen';
}
var LV_WHY = /eftersom|därför|beror på|på grund av|vilket gör|vilket leder|så att|orsak|leder till/i, LV_EX = /exempel|till exempel|t\.ex|som i /i,
  LV_DIFF = /medan|skillnad|till skillnad|däremot|men |jämfört/i;
function lvScore(sent, sts, qt, idx) {
  var ss = lvStems(sent), sc = 0;
  sts.forEach(function (q) { if (ss.some(function (s) { return s === q || (q.length >= 5 && s.length >= 5 && (s.indexOf(q.slice(0, 5)) === 0)) || (q.length >= 6 && s.indexOf(q) > 0); })) sc += NONCHEM[q] ? 0.3 : 1; });
  if (qt === 'why' && LV_WHY.test(sent)) sc += 2;
  if (qt === 'ex' && LV_EX.test(sent)) sc += 2.5;
  if (qt === 'diff' && LV_DIFF.test(sent)) sc += 1.5;
  if ((qt === 'def' || qt === 'gen') && idx === 0) sc += 2;
  if (qt === 'how' && /genom att|först|sedan|man |räknar|=/.test(sent)) sc += 1;
  return sc;
}
/* välj de n bästa meningarna, i ursprunglig ordning */
function lvPick(sents, sts, qt, n) {
  var sc = sents.map(function (s, i) { return {i: i, s: lvScore(s, sts, qt, i)}; });
  sc.sort(function (a, b) { return b.s - a.s || a.i - b.i; });
  var keep = sc.slice(0, n).map(function (x) { return x.i; }).sort(function (a, b) { return a - b; }), len = 0;
  return keep.filter(function (i) { len += plain(sents[i]).length; return len < 520 || i === keep[0]; });
}
function lvRemember(r, raw, sents, shown) {
  if (!r) return;
  var els = typeof findElements === 'function' ? findElements(raw) : [], subs = typeof findSubstances === 'function' ? findSubstances(raw) : [];
  var subject = els.length ? els[0].e.n : (subs.length ? subs[0].n : (LV.last && !r.title ? LV.last.subject : null));
  LV.last = {title: r.title || (LV.last && !r.title && r.kind === 'calc' ? LV.last.title : null), topic: r.topic || (LV.last ? LV.last.topic : null), id: r.id || null,
    sents: sents || lvSents(r.html), shown: shown || null, subject: subject || (r.title ? r.title.toLowerCase() : null), raw: raw};
  if (!LV.last.shown) LV.last.shown = LV.last.sents.map(function (s, i) { return i; });
}
function lvChips(r, extra) {
  var out = [], seen = {};
  (extra || []).concat(LV_FOLLOW).concat(r.chips || []).forEach(function (c) {
    if (!c) return;
    if (typeof c === 'string') c = entryChip(c);
    if (!c) return;
    var k = c.id || c.q || c.t;
    if (seen[k] || out.length >= 7) return;
    seen[k] = 1; out.push(c);
  });
  return out;
}

/* kort, riktat kunskapssvar */
function lvFocus(r, raw, f) {
  if (!r || r.multi || (r.kind !== 'kb')) return r;
  var sents = lvSents(r.html), qt = lvQType(f), sts = lvStems(raw), keep, rest;
  if (sents.length <= 3) { lvRemember(r, raw, sents); r.chips = lvChips(r); return r; }
  keep = lvPick(sents, sts, qt, qt === 'def' ? 2 : 3);
  rest = sents.length - keep.length;
  lvRemember(r, raw, sents, keep);
  r.html = keep.map(function (i) { return sents[i]; }).join(' ');
  r.chips = lvChips(r, rest ? [{t: 'Berätta mer', q: 'Berätta mer'}] : []);
  return r;
}

/* utklipp ur materialet blir ett kort svar av de bästa meningarna */
function lvCorpus(raw, f) {
  var hits = CP.find(raw), sts = lvStems(raw), qt = lvQType(f), pool = [], i, j, best, src = {};
  if (!hits.length || hits[0].cov < 0.72 || hits[0].m < 2.2) return null;
  for (i = 0; i < hits.length && i < 4; i++) {
    if (hits[i].cov < 0.6) break;
    lvSents(hits[i].c.t).forEach(function (s, k) { pool.push({s: s, c: hits[i].c, sc: lvScore(s, sts, qt, 1) + (i === 0 ? 0.5 : 0) - k * 0.02}); });
  }
  if (!pool.length) return null;
  pool.sort(function (a, b) { return b.sc - a.sc; });
  best = pool.slice(0, 3).filter(function (x, k) { return k === 0 || x.sc >= pool[0].sc * 0.55; });
  var seen = {}, html = [];
  best.forEach(function (x) { if (!seen[x.s]) { seen[x.s] = 1; html.push(x.s); src[x.c.h] = x.c; } });
  var srcs = Object.keys(src).slice(0, 2).map(function (h) { var c = src[h]; return (c.s === 'Läs' ? 'Läs: ' : (c.s === 'Begreppskort' ? 'begreppskortet ' : 'facit till: ')) + h; });
  var r = {kind: 'kb', title: null, html: html.join(' ') + '<br><i>Källa: ' + hesc(srcs.join(' och ')) + '.</i>'};
  lvRemember(r, raw, pool.map(function (x) { return x.s; }).filter(function (s, k, a) { return a.indexOf(s) === k; }).slice(0, 8), [0, 1, 2]);
  r.chips = lvChips(r, [{t: 'Berätta mer', q: 'Berätta mer'}]);
  return r;
}

/* följdfrågor */
var LV_RE = {
  more: /^(mer|berätta mer|berätta mera|fortsätt|och sen|mer info|utveckla|säg mer|mera)\b/i,
  why: /^(varför( då| det| är det så)?|hur kommer det sig|hur så|vad beror det på)\s*\??$/i,
  ex: /^(ge (mig )?(ett )?exempel|exempel|har du (ett )?exempel|kan du ge (ett )?exempel)\s*(på det)?\s*\??$/i,
  easy: /(enklare|förstår (inte|ej)|fattar (inte|ej)|lättare|förklara (det )?igen|jag hänger inte med|vad menar du)/i,
  quiz: /^(testa mig|förhör mig|quiz(a mig)?|fråga mig|öva|ge mig en (fråga|övning)|en fråga till|en till|nästa fråga)\b/i,
  stop: /^(sluta|avbryt|stopp|klar|nej tack)\b/i
};
function lvRest(n) {
  var L = LV.last, idx = [];
  L.sents.forEach(function (s, i) { if (L.shown.indexOf(i) < 0) idx.push(i); });
  return idx.slice(0, n);
}
function lvShow(idx, lead) {
  var L = LV.last;
  idx.forEach(function (i) { if (L.shown.indexOf(i) < 0) L.shown.push(i); });
  var more = lvRest(1).length;
  var body = idx.map(function (i) { return L.sents[i]; }).join(' ');
  if (lead && plain(body).toLowerCase().indexOf(plain(lead).toLowerCase().trim().replace(/:$/, '')) === 0) lead = '';
  return {kind: 'kb', title: L.title, topic: L.topic, html: (lead || '') + body,
    chips: lvChips({}, more ? [{t: 'Berätta mer', q: 'Berätta mer'}] : [])};
}
function lvRelated(word) {
  // Leta i materialet efter fler meningar om samma sak med ett visst slags innehåll (förklaring eller exempel).
  var L = LV.last, q = (L.title || L.subject || L.raw || ''), hits = q ? CP.find(q) : [], out = [], re = word === 'why' ? LV_WHY : LV_EX;
  var core = lvStems(L.subject || L.title || '').concat(lvStems(L.title || '')).filter(function (x) { return !NONCHEM[x] && x.length >= 4; });
  hits.slice(0, 6).forEach(function (h) { lvSents(h.c.t).forEach(function (s) {
    var ss = lvStems(s), on = core.some(function (k) { return ss.some(function (x) { return x === k || x.indexOf(k) >= 0 || k.indexOf(x) === 0 && x.length >= 5; }); });
    if (on && re.test(s) && L.sents.indexOf(s) < 0 && out.indexOf(s) < 0) out.push(s); }); });
  return out.slice(0, 2);
}
function lvGloss(sent) {
  var t = fold(plain(sent)), out = [], main = LV.last && LV.last.title ? fold(LV.last.title) : '';
  (window.KORT || []).forEach(function (c) {
    if (out.length >= 3) return;
    var term = kStripTagsLV(c.f).replace(/\s*\([^)]*\)/g, '').trim(), ft = fold(term);
    if (ft.length < 4 || (main && (main.indexOf(ft) >= 0 || ft.indexOf(main) >= 0))) return;
    if (new RegExp('\\b' + ft.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).test(t)) out.push('<b>' + hesc(term) + '</b>: ' + lvSents(c.b)[0]);
  });
  return out;
}
function kStripTagsLV(s) { return String(s).replace(/<[^>]*>/g, ''); }

function lvFollow(raw, f) {
  var L = LV.last, idx, extra, txt;
  if (!L) return null;
  if (LV_RE.more.test(raw)) {
    idx = lvRest(3);
    if (idx.length) return lvShow(idx);
    extra = lvRelated('why').concat(lvRelated('ex')).slice(0, 2);
    if (extra.length) { L.sents = L.sents.concat(extra); return lvShow([L.sents.length - extra.length].concat(extra.length > 1 ? [L.sents.length - 1] : []), 'Det här står också i materialet: '); }
    return {kind: 'calc', html: 'Mer än så har jag inte om ' + hesc(L.title || L.subject || 'det') + '. Fråga gärna något annat, eller välj ”Testa mig”.', chips: lvChips({})};
  }
  if (LV_RE.why.test(raw)) {
    idx = L.sents.map(function (s, i) { return i; }).filter(function (i) { return LV_WHY.test(L.sents[i]) && L.shown.indexOf(i) < 0; });
    if (idx.length) return lvShow(idx.slice(0, 2), 'Förklaringen: ');
    extra = lvRelated('why');
    if (extra.length) { L.sents = L.sents.concat(extra); return lvShow(extra.map(function (s, k) { return L.sents.length - extra.length + k; }), 'Förklaringen: '); }
    idx = L.sents.map(function (s, i) { return i; }).filter(function (i) { return LV_WHY.test(L.sents[i]); });
    if (idx.length) return {kind: 'kb', title: L.title, topic: L.topic, html: 'Det var det jag skrev: ' + idx.slice(0, 2).map(function (i) { return L.sents[i]; }).join(' '), chips: lvChips({})};
    return {kind: 'calc', html: 'Materialet förklarar inte mer om varför när det gäller ' + hesc(L.title || L.subject || 'det') + '. Fråga gärna mer exakt, till exempel ”Varför blev …?”, så letar jag igen.', chips: lvChips({})};
  }
  if (LV_RE.ex.test(raw)) {
    idx = L.sents.map(function (s, i) { return i; }).filter(function (i) { return LV_EX.test(L.sents[i]); });
    if (idx.length) return lvShow(idx.slice(0, 2), 'Exempel: ');
    extra = lvRelated('ex');
    if (extra.length) { L.sents = L.sents.concat(extra); return lvShow(extra.map(function (s, k) { return L.sents.length - extra.length + k; }), 'Exempel: '); }
    return {kind: 'calc', html: 'Jag har inget färdigt exempel på ' + hesc(L.title || L.subject || 'det') + '. Testa att fråga om något mer avgränsat.', chips: lvChips({})};
  }
  if (LV_RE.easy.test(raw) && f.split(' ').length <= 8) {
    var first = L.sents[L.shown[0] || 0] || L.sents[0];
    if (!first) return null;
    txt = 'Enklare sagt: ' + first;
    var g = lvGloss(first);
    if (g.length) txt += '<br><br>Orden betyder:<br>' + g.map(function (x) { return '• ' + x; }).join('<br>');
    return {kind: 'kb', title: L.title, topic: L.topic, html: txt, chips: lvChips({})};
  }
  return null;
}

/* förhör: frågor ur begreppskorten, helst om det ni pratar om */
function lvLev(a, b) {
  var m = a.length, n = b.length, d = [], i, j;
  for (i = 0; i <= m; i++) { d[i] = [i]; }
  for (j = 1; j <= n; j++) d[0][j] = j;
  for (i = 1; i <= m; i++) for (j = 1; j <= n; j++) d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a.charAt(i - 1) === b.charAt(j - 1) ? 0 : 1));
  return d[m][n];
}
function lvQuizStart() {
  var all = (window.KORT || []).filter(function (c) { return c.b && c.f && !c.q && c.d !== 'EXTRA'; }), topic = LV.last && LV.last.topic, pool, c, mode;
  pool = all.filter(function (c) { return (!topic || c.d === topic) && !LV.asked[c.id]; });
  if (!pool.length) pool = all.filter(function (c) { return !LV.asked[c.id]; });
  if (!pool.length) { LV.asked = {}; pool = all; }
  c = pool[Math.floor(Math.random() * pool.length)];
  LV.asked[c.id] = 1;
  mode = Math.random() < 0.5 ? 'term' : 'def';
  LV.quiz = {c: c, mode: mode};
  var term = kStripTagsLV(c.f);
  return {kind: 'calc', title: 'Testa dig själv', html: mode === 'term' ?
    'Vilket begrepp beskrivs här?<br><b>' + lvMask(c.b, term) + '</b><br><i>Skriv ditt svar, eller ”vet inte”.</i>' :
    'Förklara med egna ord: <b>' + hesc(term) + '</b>.<br><i>Skriv ditt svar, eller ”vet inte”.</i>', chips: [{t: 'Vet inte', q: 'vet inte'}, {t: 'Sluta', q: 'sluta'}]};
}
function lvMask(b, term) {
  var t = String(b);
  kStripTagsLV(term).replace(/\([^)]*\)/g, '').split(/[\s,\/]+/).filter(function (w) { return w.length >= 4; }).forEach(function (w) {
    t = t.replace(new RegExp(w.slice(0, Math.max(4, w.length - 2)).replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '[a-zåäö]*', 'gi'), '…');
  });
  return t;
}
function lvQuizCheck(raw, f) {
  var Q = LV.quiz, c = Q.c, term = kStripTagsLV(c.f), ok = false, part = false, fb, ans = c.a && c.a.length ? c.a : [term.replace(/\s*\([^)]*\)/g, '')];
  LV.quiz = null;
  var give = /^(vet (inte|ej)|ingen aning|pass|ge upp|visa svaret)/.test(f);
  if (!give && Q.mode === 'term') {
    ok = ans.some(function (a) { var fa = fold(a); return fa === f || f.indexOf(fa) >= 0 || lvLev(fa, f) <= (fa.length > 6 ? 2 : 1); });
  } else if (!give) {
    var key = lvStems(c.b).filter(function (s) { return !NONCHEM[s] && s.length >= 4; }), mine = lvStems(raw), hit = 0;
    key = key.filter(function (s, i) { return key.indexOf(s) === i; });
    key.forEach(function (k) { if (mine.some(function (s) { return s === k || (s.length >= 5 && k.length >= 5 && s.slice(0, 5) === k.slice(0, 5)); })) hit++; });
    var share = key.length ? hit / key.length : 0;
    ok = share >= 0.4 || hit >= 4; part = !ok && (share >= 0.2 || hit >= 2);
  }
  var facit = '<b>' + hesc(term) + '</b>: ' + c.b;
  if (give) fb = 'Inga problem. Svaret är: ' + facit;
  else if (ok) fb = '<b>✓ Rätt!</b> ' + (Q.mode === 'term' ? 'Det är ' + facit : 'Jämför med facit: ' + facit);
  else if (part) fb = '<b>◐ Delvis rätt.</b> Du är på rätt spår. Hela förklaringen: ' + facit;
  else fb = '<b>✗ Inte rätt.</b> Svaret är: ' + facit;
  LV.last = {title: term, topic: c.d, sents: lvSents(c.b + (c.c ? ' ' + c.c : '')), shown: [0], subject: term.toLowerCase(), raw: term};
  return {kind: 'calc', title: 'Testa dig själv', html: fb, chips: [{t: 'En fråga till', q: 'Testa mig'}, {t: 'Förklara enklare', q: 'Förklara enklare'}, {t: 'Sluta', q: 'sluta'}]};
}

/* "den", "det", "dess" syftar på det ni senast pratade om */
function lvResolve(raw, f) {
  if (!LV.last || !LV.last.subject || f.split(' ').length > 10) return raw;
  if (!/\b(den|det|dess|denna|detta|dom|de|dem|samma)\b/.test(f)) return raw;
  if ((typeof findElements === 'function' && findElements(raw).length) || (typeof findSubstances === 'function' && findSubstances(raw).length)) return raw;
  if (/^(det |den |vad ar det|vad betyder det|vad ar den)/.test(f) && f.split(' ').length <= 3) return raw;
  var s = LV.last.subject;
  return raw.replace(/\b(den|det|dess|denna|detta)\b(?=[\s?.!,]*$|\s+(har|är|bildar|leder|kokar|smälter|reagerar|ligger|finns))/i, function (w) { return /dess/i.test(w) ? s + 's' : s; })
    .replace(/\b(har|för|på|i|med|om) (den|det|denna|detta)\b/i, function (m0, p) { return p + ' ' + s; });
}

/* skillnaden mellan två begrepp: ställ deras förklaringar bredvid varandra */
function lvDiff(raw, f) {
  if (lvQType(f) !== 'diff') return null;
  var found = [];
  (window.KORT || []).forEach(function (c) {
    var names = (c.a && c.a.length ? c.a : [kStripTagsLV(c.f).replace(/\s*\([^)]*\)/g, '')]).map(fold), at = -1;
    names.forEach(function (n) { if (n.length < 3) return; var m = (' ' + f + ' ').search(new RegExp(' ' + n.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '(en|et|er|erna|ar|arna|or|na)? ')); if (m >= 0 && (at < 0 || m < at)) at = m; });
    if (at >= 0 && !found.some(function (x) { return x.c.f === c.f; })) found.push({c: c, at: at});
  });
  found.sort(function (a, b) { return a.at - b.at; });
  // ta bort kort vars namn bara är en del av ett annat funnet namn (t.ex. "bindning" i "jonbindning")
  found = found.filter(function (x) { var fx = fold(kStripTagsLV(x.c.f)); return !found.some(function (y) { var fy = fold(kStripTagsLV(y.c.f)); return y !== x && fy.length > fx.length && fy.indexOf(fx) >= 0; }); });
  if (found.length < 2) return null;
  var a = found[0].c, b = found[1].c, ta = kStripTagsLV(a.f), tb = kStripTagsLV(b.f);
  var html = '<b>' + hesc(ta) + ':</b> ' + a.b + '<br><b>' + hesc(tb) + ':</b> ' + b.b +
    ((a.c || b.c) ? '<br><br>' + [a.c, b.c].filter(Boolean).join(' ') : '');
  var r = {kind: 'kb', title: ta + ' och ' + tb.charAt(0).toLowerCase() + tb.slice(1), topic: a.d, html: html};
  lvRemember(r, raw, lvSents(a.b + ' ' + b.b + ' ' + (a.c || '') + ' ' + (b.c || '')));
  r.chips = lvChips(r, [{t: 'Mer om ' + ta.toLowerCase(), q: 'Vad är ' + ta.toLowerCase() + '?'}, {t: 'Mer om ' + tb.toLowerCase(), q: 'Vad är ' + tb.toLowerCase() + '?'}]);
  return r;
}

/* två frågor i samma meddelande */
function lvSplit(raw) {
  var parts = raw.split(/\?\s+(?=\S)|\s+(?:och|samt)\s+(?=(?:vad|hur|varför|vilken|vilka|vilket|när|vem)\b)/i).map(function (p) { return p.trim(); }).filter(function (p) { return p.length > 3; });
  return parts.length >= 2 && parts.length <= 3 ? parts : null;
}

function helpAnswer(text) {
  var raw = String(text == null ? '' : text).replace(/\s+/g, ' ').trim().slice(0, 300), f = fold(raw), r, parts, rs;
  if (!raw) return helpAnswerCore(raw);
  if (LV.quiz) {
    if (LV_RE.stop.test(raw)) { LV.quiz = null; return {kind: 'calc', html: 'Okej, vi slutar förhöret. Fråga mig vad du vill om kemi.', chips: exampleChips(3)}; }
    if (!/\?$/.test(raw) && !/^(vad|hur|varfor|vilken|vilka|vem|nar|forklara|ar|har|kan)\b/.test(f)) return finish(lvQuizCheck(raw, f), raw);
    LV.quiz = null;
  }
  if (typeof verdictAnswer === 'function') { var vd = verdictAnswer(raw, f); if (vd) return finish(vd, raw); }
  if (LV_RE.quiz.test(raw)) return finish(lvQuizStart(), raw);
  r = lvFollow(raw, f);
  if (r) return finish(r, raw);
  raw = lvResolve(raw, f); f = fold(raw);
  r = lvDiff(raw, f);
  if (r) return finish(r, raw);
  parts = lvSplit(raw);
  if (parts) {
    rs = parts.map(function (p) { var fp = fold(p), x = helpAnswerCore(p); return x && (x.kind === 'kb' || x.kind === 'calc') ? lvFocus(x, p, fp) : null; });
    if (rs.every(Boolean) && (rs[0].title !== rs[1].title || rs[0].html !== rs[1].html)) {
      var html = rs.map(function (x, i) {
        var lab = x.title || parts[i].replace(/\?$/, ''), starts = plain(x.html).toLowerCase().indexOf(lab.toLowerCase().split(' ')[0]) === 0;
        return (starts ? '' : '<b>' + hesc(lab) + ':</b> ') + x.html; }).join('<br><br>');
      var chips = []; rs.forEach(function (x) { (x.chips || []).forEach(function (c) { if (c && c.id) chips.push(c); }); });
      LV.last = {title: rs[1].title, topic: rs[1].topic, sents: lvSents(rs[0].html + ' ' + rs[1].html), shown: [], subject: null, raw: raw};
      LV.last.shown = LV.last.sents.map(function (s, i) { return i; });
      return finish({kind: 'kb', multi: true, html: html, chips: lvChips({chips: chips})}, raw);
    }
  }
  r = helpAnswerCore(raw);
  if (r && r.kind === 'corpus') r = lvCorpus(raw, f) || r;
  else if (r && r.kind === 'kb') r = lvFocus(r, raw, f);
  else if (r && r.kind === 'calc') {
    lvRemember(r, raw);
    var hasWhy = LV.last.sents.some(function (x) { return LV_WHY.test(x); });
    r.chips = lvChips(r).filter(function (c) { return c.q !== 'Ge ett exempel' && (c.q !== 'Varför då?' || hasWhy) && (c.q !== 'Förklara enklare' || r.title); });
  }
  return finish(r, raw);
}
/*LEVANDE-END*/
