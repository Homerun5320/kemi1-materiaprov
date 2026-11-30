# Lägger in Joels rättnings-AI i religion/index.html. Kan köras flera gånger.
import os, re
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, '..', '..', 'religion', 'index.html')
s = open(P).read()
js = open(os.path.join(D, 'ratt.js')).read()
s = re.sub(r'/\*RATT-START\*/.*?/\*RATT-END\*/\n', '', s, flags=re.S)
a = 'function renderAnswer(it) {'
assert s.count(a) == 1
s = s.replace(a, js + a)

def rep(old, new):
    global s
    if new in s: return
    assert s.count(old) == 1, old[:70]
    s = s.replace(old, new)

rep("""    el.readOnly = it.done;
    box.appendChild(el);
  } else {""", """    el.readOnly = it.done;
    box.appendChild(el);
    if (!it.done && typeof RATT !== 'undefined' && RATT[q.id]) {
      var rb = document.createElement('button'), rp = document.createElement('div');
      rb.type = 'button'; rb.className = 'btn ratt-btn'; rb.id = 'btn-ratt';
      rb.textContent = 'Kolla vad som saknas';
      rp.id = 'ratt-pre';
      rb.addEventListener('click', function () {
        it.text = $('ans-text').value;
        rp.innerHTML = rattHtml(q, it.text, true);
      });
      box.appendChild(rb);
      box.appendChild(rp);
    }
  } else {""")
rep("""    var can = answered(it);
    html += '<h3>Facit</h3><div class="model">' + q.m + '</div>';""", """    var can = answered(it);
    if (can && !it.aiSet && typeof RATT !== 'undefined' && RATT[q.id]) {
      var rr = rattCheck(q, it.text);
      it.g = rr.hits.map(function (h) { return h.ok; });
      it.aiSet = true;
    }
    html += '<h3>Facit</h3><div class="model">' + q.m + '</div>';
    if (can && typeof RATT !== 'undefined' && RATT[q.id]) html += rattHtml(q, it.text, false);""")

css = """/*RATT-CSS-START*/
.ratt-btn{margin:.6rem 0 0}
.ratt{margin:1rem 0;padding:1rem 1.1rem;border:1px solid var(--glass-line,var(--line));border-radius:16px;background:var(--subtle)}
.ratt h3{margin:0 0 .4rem;font-size:1.05rem}
.ratt-sum{margin:0 0 .6rem}
.ratt-list,.ratt-notes{list-style:none;margin:0;padding:0;display:grid;gap:.4rem}
.ratt-list li{color:var(--text);display:grid;grid-template-columns:1.6rem 1fr;gap:.4rem;align-items:start;line-height:1.45}
.ratt-list .m{font-weight:700;text-align:center}
.ratt-list li.r-ok .m{color:var(--ok,#1a7f45)}
.ratt-list li.r-part .m{color:var(--accent)}
.ratt-list li.r-no .m{color:var(--bad,#b42318)}
.ratt-f{color:var(--muted);font-size:.9em}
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
