/*PSP-JS-START*/
(function () {
  // Elektronegativitet enligt Paulingskalan (samma avrundade värden som i boken och genomgångarna). Ädelgaserna saknar värde.
  var EN = {H:2.1,Li:1.0,Be:1.5,B:2.0,C:2.5,N:3.0,O:3.5,F:4.0,Na:0.9,Mg:1.2,Al:1.5,Si:1.8,P:2.1,S:2.5,Cl:3.0,
    K:0.8,Ca:1.0,Sc:1.3,Ti:1.5,V:1.6,Cr:1.6,Mn:1.5,Fe:1.8,Co:1.8,Ni:1.8,Cu:1.9,Zn:1.6,Ga:1.6,Ge:1.8,As:2.0,Se:2.4,Br:2.8,
    Rb:0.8,Sr:1.0,Y:1.2,Zr:1.4,Nb:1.6,Mo:1.8,Tc:1.9,Ru:2.2,Rh:2.2,Pd:2.2,Ag:1.9,Cd:1.7,In:1.7,Sn:1.8,Sb:1.9,Te:2.1,I:2.5,
    Cs:0.7,Ba:0.9,La:1.1,Hf:1.3,Ta:1.5,W:1.7,Re:1.9,Os:2.2,Ir:2.2,Pt:2.2,Au:2.4,Hg:1.9,Tl:1.8,Pb:1.8,Bi:1.9,Po:2.0,At:2.2,
    Fr:0.7,Ra:0.9,Ac:1.1};
  var LS = 'kemi-psp-en', fab = document.getElementById('psp-fab'), box = document.getElementById('psp'),
      grid = document.getElementById('psp-grid'), info = document.getElementById('psp-info'), tog = document.getElementById('psp-en');
  var els = (window.PSE || []).filter(function (e) { return !e.fr; });
  if (!fab || !box || !els.length) return;
  function num(x) { return String(x).replace('.', ','); }
  function mix(v) { var t = Math.max(0, Math.min(1, (v - 0.7) / 3.3)); return 'color-mix(in srgb, var(--en1) ' + Math.round(t * 100) + '%, var(--en0))'; }
  var h = [];
  for (var g = 1; g <= 18; g++) h.push('<span class="psp-gn" style="grid-column:' + g + ';grid-row:1" aria-hidden="true">' + g + '</span>');
  els.forEach(function (e) {
    var en = EN[e.s];
    h.push('<button type="button" class="psp-el s-' + e.c + '" data-z="' + e.z + '" style="grid-column:' + e.g + ';grid-row:' + (e.p + 1) +
      (en ? ';--enc:' + mix(en) : '') + '" aria-pressed="false" aria-label="' + e.s + (en ? ', elektronegativitet ' + num(en) : '') + '">' +
      '<b>' + e.s + '</b><small>' + (en ? num(en.toFixed(1)) : '–') + '</small></button>');
  });
  h.push('<span class="psp-el ph" style="grid-column:3;grid-row:7" aria-hidden="true">La–Lu</span>');
  h.push('<span class="psp-el ph" style="grid-column:3;grid-row:8" aria-hidden="true">Ac–Lr</span>');
  grid.innerHTML = h.join('');
  try { tog.checked = localStorage.getItem(LS) === '1'; } catch (e) {}
  box.classList.toggle('en', tog.checked);
  tog.addEventListener('change', function () {
    box.classList.toggle('en', tog.checked);
    try { localStorage.setItem(LS, tog.checked ? '1' : '0'); } catch (e) {}
  });
  grid.addEventListener('click', function (ev) {
    var b = ev.target.closest('.psp-el[data-z]'); if (!b) return;
    var e = (window.PSE || []).filter(function (x) { return x.z === +b.dataset.z; })[0]; if (!e) return;
    grid.querySelectorAll('[aria-pressed="true"]').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
    b.setAttribute('aria-pressed', 'true');
    var en = EN[e.s];
    info.innerHTML = '<b>' + e.s + '</b> · atomnummer ' + e.z + ' · atommassa ' + num(e.m) + ' u · grupp ' + e.g + ', period ' + e.p +
      ' · elektronegativitet ' + (en ? num(en.toFixed(1)) : 'saknas (ädelgas)');
  });
  function open(on) {
    box.hidden = !on; fab.setAttribute('aria-expanded', on ? 'true' : 'false');
    document.documentElement.classList.toggle('psp-open', on);
    if (on) document.getElementById('psp-x').focus(); else fab.focus();
  }
  fab.addEventListener('click', function () { open(true); });
  document.getElementById('psp-x').addEventListener('click', function () { open(false); });
  document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape' && !box.hidden) open(false); });
})();
/*PSP-JS-END*/
