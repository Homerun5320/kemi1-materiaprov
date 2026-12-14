/*FB-JS-START*/
(function () {
  var SIDA = '__SIDA__';
  var URL = 'https://ttmnwdwpzyjgxpmjgjma.supabase.co/rest/v1/feedback',
      KEY = 'sb_publishable_f1MrtNzMPsBm8Y8ygff3Ug_7-Z7sMrR',
      LEGACY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InR0bW53ZHdwenlqZ3hwbWpnam1hIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTM0MzA4MDcsImV4cCI6MjEwOTAwNjgwN30.3wT85Khd_N88eOgukMq8c8JPMvd5xWBTEi-9RDfVXe8';
  var g = function (id) { return document.getElementById(id); };
  var fab = g('fbk-fab'), dlg = g('fbk-dlg'), form = g('fbk-form'), kind = g('fbk-kind'), msg = g('fbk-msg'),
      qrow = g('fbk-qrow'), qbox = g('fbk-q'), hp = g('fbk-hp'), send = g('fbk-send'), stat = g('fbk-stat');
  if (!fab || !dlg || typeof dlg.showModal !== 'function') { if (fab) fab.hidden = true; return; }
  if (!g('help-fab')) fab.classList.add('solo');
  var sent = 0, last = 0, busy = false, qid = null;
  function curId() {
    try { var it = typeof window.helpCurrentItem === 'function' ? window.helpCurrentItem() : null;
      return it && it.id && /^[a-z0-9_-]{1,20}$/.test(String(it.id)) ? String(it.id) : null; } catch (e) { return null; }
  }
  function say(t, c) { stat.textContent = t; stat.className = 'fbk-stat' + (c ? ' ' + c : ''); }
  fab.addEventListener('click', function () {
    qid = curId(); qrow.hidden = !qid; qbox.checked = false; say('');
    dlg.showModal(); msg.focus();
  });
  g('fbk-x').addEventListener('click', function () { dlg.close(); });
  dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
  dlg.addEventListener('close', function () { fab.focus(); });
  function post(legacy, body) {
    var h = {'apikey': legacy ? LEGACY : KEY, 'Content-Type': 'application/json', 'Prefer': 'return=minimal'};
    if (legacy) h.Authorization = 'Bearer ' + LEGACY;
    return fetch(URL, {method: 'POST', headers: h, body: body, mode: 'cors', credentials: 'omit', cache: 'no-store', referrerPolicy: 'no-referrer'});
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (busy) return;
    var m = msg.value.replace(/\r\n?/g, '\n').trim();
    if (hp.value) { say('Tack!', 'ok'); return; }
    if (m.length < 3) { say('Skriv minst några ord.', 'err'); msg.focus(); return; }
    if (sent >= 5) { say('Du har skickat många meddelanden nu. Tack! Ladda om sidan om du vill skicka fler.', 'err'); return; }
    if (Date.now() - last < 20000) { say('Vänta några sekunder innan du skickar igen.', 'err'); return; }
    busy = true; send.disabled = true; send.textContent = 'Skickar…';
    var body = JSON.stringify({kind: kind.value, message: m.slice(0, 1000), question_id: (qid && qbox.checked) ? qid : null, sida: SIDA});
    post(false, body).then(function (r) { return (r.status === 401 || r.status === 403) ? post(true, body) : r; })
      .then(function (r) {
        if (r.ok) { sent++; last = Date.now(); msg.value = ''; say('Tack! Ditt meddelande är skickat.', 'ok'); }
        else return r.text().then(function (t) {
          say(/too many/i.test(t) ? 'Det har kommit många meddelanden nyss. Försök igen om en stund.' : 'Det gick inte att skicka (felkod ' + r.status + '). Försök igen senare.', 'err');
        });
      }, function () { say('Ingen kontakt med servern. Meddelandet finns kvar, försök igen om en stund.', 'err'); })
      .then(function () { busy = false; send.disabled = false; send.textContent = 'Skicka'; });
  });
})();
/*FB-JS-END*/
