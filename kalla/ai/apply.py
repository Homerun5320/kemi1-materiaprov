# Lägger in det levande samtalslagret och rätt/fel-rättningen i Historias och Religions AI-hjälp. Kan köras flera gånger.
# Kör efter kalla/historia/apply.py (Historia) och kalla/religion/hjalp_build.py (Religion).
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
LEV = open(os.path.join(R, 'kalla/ai/levande.js')).read()
RAT = open(os.path.join(R, 'kalla/ai/ratt_gen.js')).read()
CSS = open(os.path.join(R, 'kalla/kemi/ratt_apply.py')).read()
CSS = CSS[CSS.find('css = """') + 9:CSS.find('"""', CSS.find('css = """') + 9)]

def patch(page, claims=None, quiz_ui=True):
    p = os.path.join(R, page); s = open(p).read()
    for a, b in (('/*LEVANDE-START*/', '/*LEVANDE-END*/\n'), ('/*RATT-GEN-START*/', '/*RATT-GEN-END*/\n'), ('/*CLAIMS-START*/', '/*CLAIMS-END*/\n')):
        s = re.sub(re.escape(a) + r'.*?' + re.escape(b), '', s, flags=re.S)
    if 'function helpAnswerCore(text) {' not in s:
        assert s.count('function helpAnswer(text) {') == 1, page
        s = s.replace('function helpAnswer(text) {', 'function helpAnswerCore(text) {')
    block = RAT + (open(os.path.join(R, claims)).read() if claims else '') + LEV
    s = s.replace('function helpAnswerCore(text) {', block + 'function helpAnswerCore(text) {', 1)
    def rep(old, new):
        nonlocal s
        if new in s: return
        assert s.count(old) == 1, (page, old[:60])
        s = s.replace(old, new)
    rep("function helpEntry(id) { var e = BYID[id]; return e ? kbResult(e) : null; }",
        "function helpEntry(id) { var e = BYID[id], r = e ? kbResult(e) : null; if (r && typeof lvFocus === 'function') r = lvFocus(r, e.h, fold(e.h)); return r; }")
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
  // Rättningen behöver svaret på frågan som är öppen.
  window.helpCurrentItem = function () {
    var q = currentQ(), ta = document.getElementById('ans-text') || document.getElementById('ans-num'), it;
    if (!q) return null;
    it = run.items[run.i];
    if (ta && !it.done) it.text = ta.value;
    return it;
  };""")
    if quiz_ui:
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
        if '/*RATT-CSS-START*/' not in s:
            k = s.find('/*GLAS-START'); s = s[:k] + CSS + s[k:]
    s = s.replace('Joels AI-hjälp svarar med färdiga förklaringar ur Historia 1a1 som finns inbyggda i sidan. Den är ingen AI-chatt som skriver egna svar, och inget du skriver här skickas någonstans.',
                  'Joels AI-hjälp svarar kort med förklaringar ur sidans eget material, så den hittar inte på något. Ställ följdfrågor som ”varför då?”, ”ge ett exempel” eller ”förklara enklare”, skriv ”testa mig” för att bli förhörd eller ”har jag rätt?” under ett prov. Inget du skriver skickas någonstans.')
    open(p, 'w').write(s)
    print(page, 'ok', len(s))

patch('historia/index.html', 'kalla/historia/ai_claims.js', quiz_ui=True)
patch('religion/index.html', None, quiz_ui=False)   # Religion har redan sin egen rättnings-AI i provet
