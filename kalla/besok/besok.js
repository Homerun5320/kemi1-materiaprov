<script>/*BESOK-START*/
(function(){
try{
/* ---------- Besöksräknare ----------
   Räknar bara att en sida öppnas: en rad med tidpunkt och vilken sida (start, kemi, historia, religion eller matte) i tabellen "besok". Inga kakor, inget id, inget om vem besökaren är.
   Räknas bara på den publika adressen och inte för robotar eller automatiska tester.
   Ägaren märker sina egna besök genom att öppna sidan en gång med ?mina-besok i varje webbläsare (ångra med ?inte-mina-besok).
   Då skickas egen = true, så att hans besök går att skilja från andras. (Den äldre länken ?inte-rakna-mig gör samma sak.) */
var STATS_URL = 'https://ttmnwdwpzyjgxpmjgjma.supabase.co/rest/v1/besok',
  STATS_KEY = 'sb_publishable_f1MrtNzMPsBm8Y8ygff3Ug_7-Z7sMrR',
  STATS_LEGACY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InR0bW53ZHdwenlqZ3hwbWpnam1hIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTM0MzA4MDcsImV4cCI6MjEwOTAwNjgwN30.3wT85Khd_N88eOgukMq8c8JPMvd5xWBTEi-9RDfVXe8',
  STATS_HOST = 'homerun5320.github.io',
  STATS_MINE = 'kemi1-rakna-inte';   // gammalt namn på nyckeln, behålls så att tidigare markeringar fortsätter gälla

function statsParam(name) { return new RegExp('[?&]' + name + '(?:[=&]|$)').test(location.search); }

// ?mina-besok (eller ?inte-rakna-mig) markerar den här webbläsaren som ägarens, ?inte-mina-besok (eller ?rakna-mig) tar bort markeringen.
function statsIsMine() {
  var on = statsParam('mina-besok') || statsParam('inte-rakna-mig'),
    off = statsParam('inte-mina-besok') || statsParam('rakna-mig'), mine;
  try {
    if (on) localStorage.setItem(STATS_MINE, '1');
    else if (off) localStorage.removeItem(STATS_MINE);
    mine = localStorage.getItem(STATS_MINE) === '1';
  } catch (e) { mine = on; }
  if ((on || off) && window.history && history.replaceState) {
    try { history.replaceState(null, '', location.pathname + location.hash); } catch (e) { /* ignore */ }
  }
  return mine;
}

function statsPost(body, useLegacy) {
  var key = useLegacy ? STATS_LEGACY : STATS_KEY,
    h = {'apikey': key, 'Content-Type': 'application/json', 'Prefer': 'return=minimal'};
  if (useLegacy) h['Authorization'] = 'Bearer ' + key;
  return fetch(STATS_URL, {
    method: 'POST', headers: h, body: body, mode: 'cors',
    credentials: 'omit', cache: 'no-store', referrerPolicy: 'no-referrer'
  });
}

if (location.hostname === STATS_HOST && !navigator.webdriver && typeof fetch === 'function') {
  var statsMine = statsIsMine(),
    statsSida = (location.pathname.replace(/\/+$/, '').split('/').pop() || 'start').replace('kemi1-materiaprov', 'start'),
    statsRow = {handelse: 'oppnade', sida: statsSida},
    statsBody,
    statsNote = document.getElementById('stats-note');
  if (statsMine) statsRow.egen = true;
  statsBody = JSON.stringify(statsRow);
  if (statsMine && statsNote) statsNote.textContent = 'Besök från den här webbläsaren räknas som dina egna.';
  try {
    statsPost(statsBody, false).then(function (res) {
      if (res.status === 401) return statsPost(statsBody, true);   // reservnyckel om den nya nyckeln skulle nekas
      return res;
    }).catch(function () { /* räkningen får aldrig störa sidan */ });
  } catch (e) { /* ignore */ }
}

}catch(err){/* counter unavailable */}
})();
/*BESOK-END*/</script>
