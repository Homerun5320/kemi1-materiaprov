# Lägger in begreppslistan (kalla/kemi/begrepp/sec_s1..s7.md, samma innehåll som dokumentet) som Läs-avsnitt 11 på Kemi-sidan.
import os, re, html
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'begrepp')
def inline(t):
    t = html.escape(t, quote=False)
    return re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
parts, n = [], 0
for k in range(1, 8):
    md = open(os.path.join(D, 'sec_s%d.md' % k)).read().strip().split('\n')
    title = md[0][3:]
    rows = [l for l in md if l.startswith('| ') and not l.startswith('| Begrepp') and not l.startswith('| ---')]
    extra = [l for l in md[1:] if l and not l.startswith('|')]
    body = ''.join('<tr><th scope="row">%s</th><td>%s</td></tr>' % (inline(c[0].strip().strip('*')), inline(c[1].strip()))
                   for c in [r.strip('|').split(' | ', 1) for r in rows])
    n += len(rows)
    parts.append('<section class="bg-sec" aria-labelledby="bg-h%d"><h3 id="bg-h%d">%s</h3>'
                 '<div class="tblwrap"><table class="bg-tbl"><thead><tr><th scope="col">Begrepp</th><th scope="col">Förklaring</th></tr></thead><tbody>%s</tbody></table></div>%s</section>'
                 % (k, k, inline(title), body, ''.join('<p class="muted small">%s</p>' % inline(e) for e in extra)))
art = ('<!--BEGREPP-START-->\n<article class="las" id="las-11" aria-labelledby="las-11-h">\n'
       '<h2 id="las-11-h"><span class="ntile" aria-hidden="true">11</span>Begreppslista</h2>\n'
       '<p>Alla %d begrepp från genomgång 2–11 med en kort förklaring. Sök på ett ord för att filtrera listan.</p>\n'
       '<div class="bg-search"><label for="bg-q" class="sr">Sök i begreppslistan</label><input id="bg-q" type="search" placeholder="Sök begrepp, till exempel isotop eller alken" autocomplete="off" spellcheck="false"><span id="bg-count" class="muted small" aria-live="polite"></span></div>\n'
       '%s\n<p class="bg-none muted" id="bg-none" hidden>Inget begrepp matchar sökningen.</p>\n'
       '<p class="lasgo"><button class="linkbtn" type="button" data-top>Till innehållet</button></p>\n</article>\n'
       '<script>(function(){var q=document.getElementById("bg-q");if(!q)return;var rows=[].slice.call(document.querySelectorAll(".bg-tbl tbody tr")),secs=[].slice.call(document.querySelectorAll(".bg-sec")),cnt=document.getElementById("bg-count"),none=document.getElementById("bg-none");'
       'function norm(s){return s.toLowerCase().normalize("NFD").replace(/[\\u0300-\\u036f]/g,"");}rows.forEach(function(r){r._t=norm(r.textContent);r._h=norm(r.cells[0].textContent);});'
       'function run(){var v=norm(q.value.trim()),shown=0;rows.forEach(function(r){var ok=!v||r._t.indexOf(v)!==-1;r.hidden=!ok;if(ok)shown++;});'
       'secs.forEach(function(s){s.hidden=!s.querySelector("tbody tr:not([hidden])");});cnt.textContent=v?shown+" av "+rows.length+" begrepp":"";none.hidden=shown>0;}'
       'q.addEventListener("input",run);})();</script>\n<!--BEGREPP-END-->\n') % (n, '\n'.join(parts))
css = ('/*BEGREPP-CSS*/.bg-search{display:flex;flex-wrap:wrap;align-items:center;gap:.4rem .8rem;margin:.8rem 0 1rem}'
       '.bg-search input{flex:1 1 16rem;min-height:44px;padding:.5rem .9rem;font:inherit;color:var(--text)}'
       '.bg-sec h3{margin:1.4rem 0 .5rem}.tblwrap{overflow-x:auto}.bg-tbl{display:table;width:100%;min-width:0;table-layout:fixed;border-collapse:collapse;font-size:.92rem;white-space:normal}.bg-tbl th,.bg-tbl td{white-space:normal;overflow-wrap:break-word}'
       '.bg-tbl th,.bg-tbl td{padding:.5rem .6rem;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}'
       '.bg-tbl thead th:first-child{width:30%}.bg-tbl tbody th{font-weight:650}.bg-tbl thead th{font-size:.78rem;letter-spacing:.04em;text-transform:uppercase;color:var(--muted)}'
       '@media (max-width:560px){.bg-tbl,.bg-tbl tbody,.bg-tbl tr,.bg-tbl th,.bg-tbl td{display:block;width:auto}.bg-tbl thead{display:none}.bg-tbl tr{padding:.5rem 0;border-bottom:1px solid var(--line)}.bg-tbl th,.bg-tbl td{border:0;padding:.1rem 0}.bg-tbl tr[hidden]{display:none}}/*BEGREPP-CSS-END*/')
p = os.path.join(R, 'kemi', 'index.html'); s = open(p).read()
s = re.sub(r'<!--BEGREPP-START-->.*?<!--BEGREPP-END-->\n', '', s, flags=re.S)
s = re.sub(r'/\*BEGREPP-CSS\*/.*?/\*BEGREPP-CSS-END\*/', '', s, flags=re.S)
i = s.index('<article class="las" id="las-10"'); j = s.index('</article>', i) + len('</article>\n')
s = s[:j] + art + s[j:]
if '<a href="#las-11">' not in s:
    s = s.replace('<li><a href="#las-10">Checklista: vad ska du kunna?</a></li>', '<li><a href="#las-10">Checklista: vad ska du kunna?</a></li>\n          <li><a href="#las-11">Begreppslista (%d begrepp)</a></li>' % n, 1)
k = s.index('/*GLAS-START')
s = s[:k] + css + '\n' + s[k:]
open(p, 'w').write(s); print('begrepp', n)
