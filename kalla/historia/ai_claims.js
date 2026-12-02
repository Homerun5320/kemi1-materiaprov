/*CLAIMS-START*/
/* Historia: kontrollera påståenden om årtal, t.ex. "Bastiljen stormades 1789, stämmer det?" */
function hcYears(s) { return (String(s).match(/\b(1\d{3}|\d{2,3})\b/g) || []).map(Number); }
RK_CLAIMS.push(function (claim, cf) {
  var ys = hcYears(claim), best = null, bestSc = 0;
  if (ys.length !== 1) return null;
  var y = ys[0], words = lvStems(claim.replace(/\b\d+\b/g, ' ')).filter(function (w) { return w.length >= 4 && !NONCHEM[w]; });
  if (!words.length) return null;
  (window.KORT || []).forEach(function (c) {
    if (c.d !== 'ART') return;
    var txt = lvStems([c.s, c.b, (c.a || []).join(' ')].join(' ')), sc = 0;
    words.forEach(function (w) { if (txt.some(function (t) { return t === w || (w.length >= 5 && t.slice(0, 5) === w.slice(0, 5)); })) sc++; });
    if (sc > bestSc) { bestSc = sc; best = c; }
  });
  if (!best || bestSc < Math.max(1, Math.ceil(words.length * 0.5))) return null;
  var real = hcYears(best.f), ok = real.indexOf(y) >= 0 || (real.length === 2 && y >= real[0] && y <= real[1]);
  var txt = '<b>' + hesc(best.f) + ':</b> ' + best.b;
  return ok ? rkYes(txt) : rkNo(txt + ' (inte ' + y + ').');
});
/*CLAIMS-END*/
