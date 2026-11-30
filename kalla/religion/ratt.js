/*RATT-START*/
/* ---------- Joels rättnings-AI (Religion) ----------
   Körs helt i webbläsaren och skickar ingenting. Den letar efter begrepp och resonemang som varje
   bedömningspunkt kräver, och säger vad som saknas. Det är en uppskattning: du kan alltid ändra kryssen själv.
   Varje punkt: lista av grupper. Alla grupper måste ha minst en träff. Varje grupp är en lista av ordstammar (regex). */
var RATT = {
  def1: [[['abraham']], [['monote', 'en gud', 'en enda gud', 'samma gud', 'endast en gud', 'bara en gud']],
         [['skrift', 'helig.{0,6}(bok|böcker|text)', 'linjär', 'början och .{0,10}slut', 'exkluder', 'profet', 'bok(religion|en)', 'tio budord', 'etiska regler']]],
  def2: [[['bokstav', 'fundamental'], ['guds (eget )?ord', 'ofelbar', 'alla tider', 'allt är sant', 'sant', 'inte (kan )?vara fel']],
         [['liberal', 'modernist'], ['tolka', 'sammanhang', 'sin tid', 'vår tid', 'innehåller guds ord', 'människor skrev', 'skrevs']],
         [['kvinnosyn', 'kvinno', 'slaveri', 'homosex', 'samkönad', 'äktenskap', 'inaktuell', 'exempel', 'till exempel', 't\\.ex', 'följd', 'leder till', 'därför']]],
  jud1: [[['tora'], ['mose', 'lag', '613', 'budord']], [['tanak'], ['bibel', 'gamla testamentet', 'heliga skrift']],
         [['talmud'], ['kommentar', 'tolk', 'diskut', 'förklar']],
         [['ingår', 'del av', 'en del', 'finns i', 'bygger på', 'tolkar tora', 'kommenterar tora', 'första delen', 'hänger ihop']]],
  jud2: [[['abraham'], ['förbund', 'utvald', 'land', 'löfte', 'stamfader']], [['mose'], ['lag', 'sinai', 'egypten', 'budord', 'tora']],
         [['david'], ['kung', 'templ', 'messias']], [['krist', 'jesus']]],
  kri1: [[['treenig', 'en gud', 'tre (delar|personer|sätt|former)', 'tre i en', 'en men tre']], [['fader'], ['son'], ['ande']],
         [['jesus.{0,30}son', 'son.{0,30}jesus', 'central', 'viktig', 'grundläggande', 'trosbekännelse', 'förkast']]],
  isl1: [[['trosbekännelse', 'shahada'], ['bön', 'be fem', 'salat'], ['fast', 'ramadan'], ['allmosa', 'zakat', 'ge (pengar )?till fattig', 'välgörenhet'], ['vallfärd', 'hajj', 'mecka', 'pilgrim']],
         [['koran'], ['guds ord', 'allahs ord', 'uppenbar', 'muhammed']], [['arabisk'], ['översätt', 'tolkning']]],
  jmf1: [[['monote', 'en gud', 'samma gud', 'en enda gud', 'bara en gud']], [['judendom', 'judar', 'judisk'], ['förbund', 'lag', 'tora', 'abraham', 'mose']],
         [['treenig', 'fader.{0,40}son.{0,40}ande'], ['jesus', 'människa']], [['islam', 'muslim', 'allah'], ['förkast', 'strikt', 'ingen gud utom', 'inte.{0,20}(treenig|son)', 'endast en', 'bara en']],
         [['likhet', 'lika', 'skillnad', 'skiljer', 'medan', 'gemensamt', 'alla tre', 'båda', 'jämfört']]],
  jmf2: [[['tanak', 'tora', 'talmud']], [['bibel'], ['gamla testamentet', 'nya testamentet', 'gt', 'nt']], [['koran']],
         [['gamla testamentet.{0,60}tanak', 'tanak.{0,60}gamla testamentet', 'samma (skrift|text|bok)']],
         [['bokstav', 'fundamental', 'ofelbar'], ['liberal', 'tolka']]],
  jmf3: [[['tora', 'sabbat', 'kosher', 'koscher', 'budord', '613', 'lag']], [['kärlek', 'nästa', 'gyllene regeln', 'fiende']],
         [['pelar', 'sharia', 'bön', 'fasta', 'allmosa', 'hajj']], [['medan', 'skillnad', 'tyngdpunkt', 'jämfört', 'till skillnad', 'mer fokus', 'betonar', 'skiljer']],
         [['gemensamt', 'alla tre', 'båda', 'likhet', 'lika', 'samma', 'fattig', 'inte döda', 'stjäla']]],
  jmf4: [[['krist'], ['messias', 'guds son', 'offer', 'synd', 'korset', 'frälsare', 'gud och människa']], [['jud'], ['messias'], ['inte', 'väntar', 'ännu', 'kommer']],
         [['islam', 'muslim'], ['profet'], ['inte', 'ej']], [['slutsats', 'därför', 'alltså', 'det visar', 'det betyder', 'skillnaden', 'skiljer', 'avgörande', 'viktigaste']]],
  kri2: [[['gamla testamentet', 'gt'], ['tanak', 'samma', 'judisk']], [['samma gud', 'en gud', 'värdering', 'budord', 'nästa', 'gemensam']],
         [['messias'], ['jesus', 'väntar']], [['offer', 'offr'], ['jesus', 'korset', 'synd', 'förlåt']], [['avtal', 'förbund', 'testamente'], ['nytt', 'nya', 'gammalt', 'gamla']]],
  kri3: [[['katol'], ['påve', 'tradition', 'helgon', 'maria', 'sakrament']], [['ortodox'], ['ikon', 'mysteri', 'gudstjänst', 'nation', 'rysk', 'grekisk']],
         [['protestant', 'luther', 'svenska kyrkan', 'frikyrk'], ['tron', 'bibeln', 'skriften', 'predikan', 'läran', 'reformation']],
         [['medan', 'skillnad', 'till skillnad', 'jämfört', 'skiljer', 'däremot', 'i stället', 'istället', 'inte (traditionen|påven)', 'inte heller', 'också']]],
  isl2: [[['muhammed', 'profeten'], ['död', 'ledare', 'ledarskap', 'efterträd', 'leda', 'kalif']],
         [['shia'], ['släkt', 'iran', 'ali', 'familj', 'procent', '%', 'minoritet', 'mindre']], [['sunni'], ['bokstav', 'fundamental'], ['liberal', 'tolka']],
         [['saudi', 'iran', 'wahhab']]],
  def3: [[['rituell', 'känslo', 'berätt', 'lära', 'lärande', 'doktrin', 'etisk', 'social', 'materiell']], [['rituell', 'känslo', 'berätt', 'lära', 'lärande', 'etisk', 'social', 'materiell'], ['betyder', 'innebär', 'handlar om', 'är när', 'till exempel', 'alltså', 'som ', '\\(']],
         [['bön', 'moské', 'kyrka', 'synagoga', 'nattvard', 'koran', 'bibel', 'tora', 'budord', 'sharia', 'bar mitzva', 'dop', 'gemenskap', 'ramadan', 'sabbat']],
         [['övernaturlig', 'transcend', 'gud', 'själ']]],
  jmfa1: [[['likhet', 'gemensamt', 'lika', 'alla tre', 'båda'], ['abraham', 'monote', 'en gud', 'skrift', 'linjär', 'fattig', 'budord']],
          [['skillnad', 'skiljer', 'medan', 'däremot', 'olika'], ['jesus', 'treenig', 'profet', 'messias', 'muhammed', 'lag', 'sharia']],
          [['bokstav', 'fundamental'], ['liberal'], ['inom', 'samma religion', 'inom religionerna']],
          [['monote', 'messias', 'treenig', 'bibelsyn', 'skriftsyn']], [['slutsats', 'därför', 'jag anser', 'jag tycker', 'sammanfattningsvis', 'alltså', 'rimligt', 'min bedömning']]],
  jmfa2: [[['bokstav', 'fundamental'], ['liberal']], [['äktenskap', 'sexualitet', 'homosex', 'samkönad', 'kvinnosyn', 'skilsmässa']],
          [['krist', 'kyrka', 'katol', 'protestant'], ['islam', 'muslim', 'jud']], [['kultur', 'historia', 'histor', 'tradition', 'samhälle', 'tid']],
          [['slutsats', 'därför', 'alltså', 'sammanfattningsvis', 'det visar', 'det beror', 'jag anser', 'förklarar']]],
  kria1: [[['bara bibeln', 'endast bibeln', 'skriften allena', 'sola scriptura', 'individ', 'egen tolkning', 'själv tolka', 'varje människa', 'ingen påve']],
          [['svenska kyrkan'], ['frikyrk', 'pingst', 'traditionell', 'konservativ']], [['katol', 'påve'], ['auktoritet', 'tradition', 'enhet', 'enig', 'påven bestämmer']],
          [['enhet', 'splittr', 'oenig', 'enig', 'många kyrkor', 'delad', 'konflikt']], [['slutsats', 'därför', 'alltså', 'sammanfattningsvis', 'jag anser', 'det visar', 'konsekvens']]],
  jmfa3: [[['offer', 'offr'], ['skuld', 'påsk', 'lamm', 'djur', 'tanak', 'templ']], [['jesus', 'kristus'], ['offer', 'offr', 'korset', 'död'], ['synd', 'förlåt']],
          [['jud'], ['messias', 'väntar', 'templ']], [['förlåt', 'försoning', 'sona'], ['jesus', 'messias', 'profet']],
          [['slutsats', 'därför', 'alltså', 'sammanfattningsvis', 'det visar', 'det betyder', 'skillnad']]]
};
// Islams syn i jmfa3 (P2) kräver också islam: kontrolleras extra nedan.
var RATT_EXTRA = {jmfa3: {2: [['islam', 'muslim'], ['profet', 'ångra', 'barmhärt', 'inte guds son', 'inget offer']]}};

function rattNorm(t) { return ' ' + String(t || '').toLowerCase().replace(/[’'`´]/g, '').replace(/\s+/g, ' ') + ' '; }
function rattFind(text, alts) {
  for (var i = 0; i < alts.length; i++) {
    var m = new RegExp(alts[i]).exec(text);
    if (m) return m[0].trim();
  }
  return null;
}
function rattWords(t) { var m = String(t || '').trim().match(/[A-Za-zÅÄÖåäöÉé0-9]+/g); return m ? m.length : 0; }

/* Returnerar {hits:[{ok, found:[ord], missing:[grupp]}], words, notes:[...], level} */
function rattCheck(q, text) {
  var rules = RATT[q.id], t = rattNorm(text), res = {hits: [], words: rattWords(text), notes: []};
  if (!rules) return null;
  q.p.forEach(function (crit, i) {
    var groups = (rules[i] || []).concat((RATT_EXTRA[q.id] || {})[i] || []), found = [], missing = 0;
    groups.forEach(function (g) { var f = rattFind(t, g); if (f) found.push(f); else missing++; });
    res.hits.push({ok: groups.length > 0 && missing === 0, part: missing > 0 && found.length > 0, found: found});
  });
  var min = {E: 25, C: 60, A: 110}[q.l] || 30;
  if (res.words === 0) res.notes.push('Du har inte skrivit något än.');
  else if (res.words < min) res.notes.push('Svaret är kort (' + res.words + ' ord). På ' + q.l + '-nivå brukar ett fullständigt svar vara minst ' + min + ' ord.');
  if (/jämför|likhet|skillnad|skiljer/i.test(q.q) && !/medan|skillnad|skiljer|likhet|lika |gemensam|båda|alla tre|jämfört|däremot|till skillnad/.test(t) && res.words)
    res.notes.push('Frågan vill att du jämför. Använd ord som ”medan”, ”till skillnad från”, ”båda” eller ”alla tre”.');
  if (/förklara|varför|hur kan|hur hänger/i.test(q.q) && q.l !== 'E' && !/eftersom|därför|vilket|det beror|innebär|leder till|på grund av|så att/.test(t) && res.words)
    res.notes.push('Visa orsaker och samband med ord som ”eftersom”, ”därför” och ”vilket leder till”.');
  if (q.l === 'A' && !/slutsats|sammanfattningsvis|jag anser|jag tycker|min bedömning|därför menar|alltså/.test(t) && res.words)
    res.notes.push('På A-nivå ska du avsluta med en egen slutsats, till exempel ”Min slutsats är att …”.');
  var n = res.hits.filter(function (h) { return h.ok; }).length, all = q.p.length;
  res.score = n;
  res.level = n === all && res.words >= min ? q.l : (n >= Math.ceil(all / 2) ? (q.l === 'A' ? 'C' : 'E') : '–');
  return res;
}

function rattHtml(q, text, before) {
  var r = rattCheck(q, text), html, i;
  if (!r) return '';
  html = '<div class="ratt" role="status"><h3>Joels rättnings-AI</h3>';
  html += '<p class="ratt-sum"><b>' + r.score + ' av ' + q.p.length + '</b> bedömningspunkter hittade' +
    (r.level !== '–' ? ' · motsvarar ungefär <b>' + r.level + '</b>' : ' · inte godkänt ännu') + '.</p><ul class="ratt-list">';
  for (i = 0; i < q.p.length; i++) {
    var h = r.hits[i], cls = h.ok ? 'r-ok' : (h.part ? 'r-part' : 'r-no'), mark = h.ok ? '✓' : (h.part ? '◐' : '✗'),
      label = h.ok ? 'Med' : (h.part ? 'Delvis' : 'Saknas');
    html += '<li class="' + cls + '"><span class="m" aria-hidden="true">' + mark + '</span><span><b>' + label + ':</b> ' +
      (before && !h.ok ? rattHint(q.p[i]) : q.p[i]) +
      (h.found.length && !h.ok ? ' <span class="ratt-f">(du har med: ' + h.found.map(rattEsc).join(', ') + ')</span>' : '') + '</span></li>';
  }
  html += '</ul>';
  if (r.notes.length) html += '<ul class="ratt-notes">' + r.notes.map(function (n) { return '<li>' + n + '</li>'; }).join('') + '</ul>';
  html += '<p class="ratt-small">Rättningen letar efter begrepp och resonemang och kan missa om du formulerar dig på ett annat sätt. Den skickar ingenting.' +
    (before ? '' : ' Kryssen nedan är förifyllda av AI:n, ändra dem om den har fel.') + '</p></div>';
  return html;
}
function rattEsc(s) { return String(s).replace(/[&<>"]/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]; }); }
// Före facit: visa vad punkten handlar om utan att ge hela svaret.
function rattHint(p) {
  return p.replace(/^(Nämner|Förklarar|Beskriver|Ger|Visar|Drar|Använder|Jämför|Kopplar|Resonerar om|Sammanfattar)\b/, function (w) { return w; });
}
/*RATT-END*/
