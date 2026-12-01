# Lägger in samtalslagret (levande.js) i kemi/index.html. Kör efter ratt_apply.py. Kan köras flera gånger.
import os, re
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, '..', '..', 'kemi', 'index.html')
s = open(P).read()
js = open(os.path.join(D, 'levande.js')).read()
s = re.sub(r'/\*LEVANDE-START\*/.*?/\*LEVANDE-END\*/\n', '', s, flags=re.S)
if 'function helpAnswerCore(text) {' not in s:
    assert s.count('function helpAnswer(text) {') == 1
    s = s.replace('function helpAnswer(text) {', 'function helpAnswerCore(text) {')
a = 'function helpAnswerCore(text) {'
assert s.count(a) == 1
s = s.replace(a, js + a)
old = "function helpEntry(id) { var e = BYID[id]; return e ? kbResult(e) : null; }"
new = "function helpEntry(id) { var e = BYID[id], r = e ? kbResult(e) : null; if (r && typeof lvFocus === 'function') r = lvFocus(r, e.h, fold(e.h)); return r; }"
if new not in s:
    assert s.count(old) == 1
    s = s.replace(old, new)
oi = 'Joels AI-hjälp svarar med färdiga förklaringar ur Kemi 1 – materia som finns inbyggda i sidan och kan räkna några enkla uppgifter. Den är ingen AI-chatt som skriver egna svar, och inget du skriver här skickas någonstans. Kontrollera gärna svaret mot ditt material.'
ni = 'Joels AI-hjälp svarar kort med förklaringar ur sidans eget material, så den hittar inte på något. Ställ följdfrågor som ”varför då?”, ”ge ett exempel” eller ”förklara enklare”, skriv ”testa mig” för att bli förhörd eller ”har jag rätt?” under ett prov. Inget du skriver skickas någonstans.'
s = s.replace(oi, ni)
open(P, 'w').write(s)
print('ok', len(s))
