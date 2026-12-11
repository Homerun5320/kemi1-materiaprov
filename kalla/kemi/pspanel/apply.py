# Periodiska systemet som panel att ha bredvid sig på Kemi-sidan: bara beteckningar, och elektronegativitet som tillval.
# Kan köras flera gånger.
import os, re
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, '..', '..', '..', 'kemi', 'index.html')
s = open(P).read()
s = re.sub(r'\n?/\*PSP-CSS-START\*/.*?/\*PSP-CSS-END\*/\n?', '\n', s, flags=re.S)
s = re.sub(r'\n?<!--PSP-HTML-START-->.*?<!--PSP-HTML-END-->\n?', '\n', s, flags=re.S)
s = re.sub(r'\n?<script>\n?/\*PSP-JS-START\*/.*?/\*PSP-JS-END\*/\n?</script>\n?', '\n', s, flags=re.S)
r = lambda f: open(os.path.join(D, f)).read().strip()
i = s.rfind('</style>'); s = s[:i].rstrip('\n') + '\n' + r('panel.css') + '\n' + s[i:]
i = s.find('<button class="help-fab" id="help-fab"'); s = s[:i] + r('panel.html') + '\n' + s[i:]
i = s.rfind('</body>'); s = s[:i].rstrip('\n') + '\n<script>\n' + r('panel.js') + '\n</script>\n' + s[i:]
open(P, 'w').write(s); print('ok')
