# Lägger in de smartare svaren i Kemihjälpen i kemi/index.html (kan köras flera gånger).
import os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
p = os.path.join(R, 'kemi', 'index.html')
s = open(p).read()
D = os.path.dirname(os.path.abspath(__file__))
kb = open(os.path.join(D, 'smart_kb.js')).read()
js = open(os.path.join(D, 'smart.js')).read()
s = re.sub(r'/\*SMART-KB-START\*/.*?/\*SMART-KB-END\*/\n', '', s, flags=re.S)
s = re.sub(r'/\*SMART-JS-START\*/.*?/\*SMART-JS-END\*/\n', '', s, flags=re.S)
k1 = '/* ---------- Kemihjälp: sökmotor över kunskapsbasen'
k2 = '/* ---------- Kemihjälp: svarslogik'
assert s.count(k1) == 1 and s.count(k2) == 1
s = s.replace(k1, '/*SMART-KB-START*/\n' + kb + '/*SMART-KB-END*/\n' + k1)
s = s.replace(k2, '/*SMART-JS-START*/\n' + js + '/*SMART-JS-END*/\n' + k2)

def rep(a, b):
    global s
    if b in s: return
    assert s.count(a) >= 1, a[:60]
    s = s.replace(a, b)
rep("r = metaAnswer(raw, f) || hazardAnswer(f) || nuclideAnswer(raw, f)", "r = metaAnswer(raw, f) || hazardAnswer(f) || smartAnswer(raw, f) || nuclideAnswer(raw, f)")
rep("var TOPIC_START = {ATOM: 'atom', ELEK: 'elektronskal', PSE: 'periodiska-systemet', MAT: 'materia', BIND: 'kemisk-bindning', LAB: 'labbsakerhet'};",
    "var TOPIC_START = {ATOM: 'atom', ELEK: 'elektronskal', PSE: 'periodiska-systemet', MAT: 'materia', BIND: 'kemisk-bindning', LAB: 'labbsakerhet', ORG: 'org-kolvate'};")
rep("  'Varför har vatten hög kokpunkt?'\n];", "  'Varför har vatten hög kokpunkt?',\n  'Namnge CH3CH2OH',\n  'Är CO2 polär?',\n  'Vilken har högst kokpunkt, etan eller etanol?',\n  'Vad är 2-metylbutan?'\n];")
s = s.replace('Kemi 1 – materia: atomen, periodiska systemet, blandningar, kemisk bindning och laborationer', 'Kemi 1: atomen, periodiska systemet, blandningar, kemisk bindning, organisk kemi och laborationer')
s = s.replace('Fråga mig om Kemi 1 – materia: atomer, periodiska systemet, blandningar, kemisk bindning eller laborationer.', 'Fråga mig om Kemi 1: atomer, periodiska systemet, blandningar, kemisk bindning, organisk kemi eller laborationer.')
s = s.replace('Fråga till exempel något om atomer, periodiska systemet, blandningar eller kemisk bindning.', 'Fråga till exempel något om atomer, periodiska systemet, blandningar, kemisk bindning eller organisk kemi.')
s = s.replace('periodiska systemet, materia och blandningar, kemisk bindning och laborationer', 'periodiska systemet, materia och blandningar, kemisk bindning, organisk kemi och laborationer')
s = s.replace('Jag svarar bara på frågor om kemi (Kemi 1 – materia).', 'Jag svarar bara på frågor om kemi (Kemi 1).')
open(p, 'w').write(s)
print('kemi/index.html', len(s))
