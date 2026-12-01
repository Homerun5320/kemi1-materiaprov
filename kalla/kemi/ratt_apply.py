# Lägger in Joels rättnings-AI i kemi/index.html (kan köras flera gånger). Kör efter apply.py och begrepp.py.
import os, re
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, '..', '..', 'kemi', 'index.html')
s = open(P).read()
js = open(os.path.join(D, 'ratt.js')).read()
s = re.sub(r'/\*RATT-KEMI-START\*/.*?/\*RATT-KEMI-END\*/\n', '', s, flags=re.S)
a = '/*LEVANDE-START*/' if '/*LEVANDE-START*/' in s else ('function helpAnswerCore(text) {' if 'function helpAnswerCore(text) {' in s else 'function helpAnswer(text) {')
assert s.count(a) == 1
s = s.replace(a, js + a)

def rep(old, new):
    global s
    if new in s: return
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)

rep("  r = metaAnswer(raw, f) ||", "  r = verdictAnswer(raw, f) || metaAnswer(raw, f) ||")
rep("""  function currentQ() {
    var scr = $('screen-quiz'), it;
    if (!run || !scr || scr.hidden) return null;
    it = run.items && run.items[run.i];
    return it && it.q ? it.q : null;
  }""", """  function currentQ() {
    var scr = $('screen-quiz'), it;
    if (!run || !scr || scr.hidden) return null;
    it = run.items && run.items[run.i];
    return it && it.q ? it.q : null;
  }
  // Rättnings-AI:n behöver svaret på frågan som är öppen.
  window.helpCurrentItem = function () {
    var q = currentQ(), ta = document.getElementById('ans-text') || document.getElementById('ans-num'), it;
    if (!q) return null;
    it = run.items[run.i];
    if (ta && !it.done) it.text = ta.value;
    return it;
  };""")
rep("""    el.readOnly = it.done;
    box.appendChild(el);
  } else {""", """    el.readOnly = it.done;
    box.appendChild(el);
    if (!it.done && typeof rkHtml === 'function' && q.p && q.p.length) {
      var rb = document.createElement('button'), rp = document.createElement('div');
      rb.type = 'button'; rb.className = 'btn ratt-btn'; rb.id = 'btn-ratt';
      rb.textContent = 'Kolla vad som saknas';
      rp.id = 'ratt-pre';
      rb.addEventListener('click', function () {
        it.text = $('ans-text').value;
        rp.innerHTML = rkHtml(q, it.text, true);
      });
      box.appendChild(rb);
      box.appendChild(rp);
    }
  } else {""")
rep("""    var can = answered(it);
    html += '<h3>Facit</h3><div class="model">' + q.m + '</div>';""", """    var can = answered(it);
    if (can && !it.aiSet && typeof rkCheck === 'function') {
      it.g = rkCheck(q, it.text).hits.map(function (h) { return h.ok; });
      it.aiSet = true;
    }
    html += '<h3>Facit</h3><div class="model">' + q.m + '</div>';
    if (can && typeof rkHtml === 'function') html += rkHtml(q, it.text, false);""")

css = """/*RATT-CSS-START*/
.ratt-btn{margin:.6rem 0 0}
.ratt{margin:1rem 0;padding:1rem 1.1rem;border:1px solid var(--glass-line,var(--line));border-radius:16px;background:var(--subtle)}
.ratt h3{margin:0 0 .4rem;font-size:1.05rem}
.ratt-sum{margin:0 0 .6rem}
.ratt-list,.ratt-notes{list-style:none;margin:0;padding:0;display:grid;gap:.4rem}
.ratt-list li{color:var(--text);display:grid;grid-template-columns:1.6rem 1fr;gap:.4rem;align-items:start;line-height:1.45}
.ratt-list .m{font-weight:700;text-align:center}
.ratt-list li.r-ok .m,.rk-ok{color:var(--ok,#1a7f45)}
.ratt-list li.r-part .m,.rk-part{color:var(--accent)}
.ratt-list li.r-no .m,.rk-bad{color:var(--bad,#b42318)}
.ratt-notes{margin-top:.7rem}
.ratt-notes li{padding:.45rem .65rem;border-radius:10px;background:color-mix(in srgb,var(--accent) 8%,transparent)}
.ratt-small{margin:.7rem 0 0;font-size:.82rem;color:var(--muted)}
/*RATT-CSS-END*/
"""
s = re.sub(r'/\*RATT-CSS-START\*/.*?/\*RATT-CSS-END\*/\n', '', s, flags=re.S)
k = s.find('/*GLAS-START')
s = s[:k] + css + s[k:]
open(P, 'w').write(s)
print('ok', len(s))
