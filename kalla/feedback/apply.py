# Feedbackknapp och formulär på startsidan, Historia, Religion och Matte (Kemi har ett eget i AI-hjälpen).
# Skickar bara typ, meddelande, sida och ev. frågans id till tabellen feedback. Kan köras flera gånger.
import os, re
D = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(D, '..', '..')
r = lambda f: open(os.path.join(D, f)).read().strip()
for path, sida in (('index.html', 'start'), ('historia/index.html', 'historia'), ('religion/index.html', 'religion'), ('matte/index.html', 'matte')):
    P = os.path.join(ROOT, path); s = open(P).read()
    s = re.sub(r'\n?/\*FB-CSS-START\*/.*?/\*FB-CSS-END\*/\n?', '\n', s, flags=re.S)
    s = re.sub(r'\n?<!--FB-HTML-START-->.*?<!--FB-HTML-END-->\n?', '\n', s, flags=re.S)
    s = re.sub(r'\n?<script>\n?/\*FB-JS-START\*/.*?/\*FB-JS-END\*/\n?</script>\n?', '\n', s, flags=re.S)
    i = s.rfind('</style>'); s = s[:i].rstrip('\n') + '\n' + r('fb.css') + '\n' + s[i:]
    i = s.rfind('</body>'); s = s[:i].rstrip('\n') + '\n' + r('fb.html') + '\n<script>\n' + r('fb.js').replace('__SIDA__', sida) + '\n</script>\n' + s[i:]
    open(P, 'w').write(s); print('ok', path)
