# Lägger in den gemensamma besöksräknaren på alla sidor (kan köras flera gånger).
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
J = open(os.path.join(R, 'kalla/besok/besok.js')).read()
for f in ['index.html', 'kemi/index.html', 'historia/index.html', 'religion/index.html', 'kalla/matte/mall.html']:
    p = os.path.join(R, f); s = open(p).read()
    # gamla räknaren i Kemi tas bort, den nya gäller alla sidor
    a = s.find("(function(){\ntry{\n/* ---------- Besöksräknare")
    if a >= 0:
        end = "}catch(err){/* counter unavailable */}\n})();\n"
        b = s.find(end, a); s = s[:a] + s[b + len(end):]
    s = re.sub(r'<script>/\*BESOK-START\*/.*?/\*BESOK-END\*/</script>\n', '', s, flags=re.S)
    i = s.rindex('</body>'); s = s[:i] + J + s[i:]
    open(p, 'w').write(s)
    print(f, 'ok')
