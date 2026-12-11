# Egenritade figurer (SVG) i Läs-delen på Kemi. Inga lånade bilder, så inga upphovsrättsproblem.
# Färgerna följer sidans tema (ljust/mörkt). Kan köras flera gånger. Kör efter tillampa/apply.py.
import os, re, math
D = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(D, '..', '..', '..', 'kemi', 'index.html')
s = open(P).read()
s = re.sub(r'\n *<!--KFIG-START-->.*?<!--KFIG-END-->', '', s, flags=re.S)
s = re.sub(r'\n/\*KFIG-CSS-START\*/.*?/\*KFIG-CSS-END\*/\n', '', s, flags=re.S)

def T(x, y, t, cls='t', a='middle', sz=14, w=None):
    return f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{a}" font-size="{sz}"{" font-weight=%s" % w if w else ""}>{t}</text>'
def C(x, y, r, cls): return f'<circle cx="{x}" cy="{y}" r="{r}" class="{cls}"/>'
def L(x1, y1, x2, y2, cls='ln', extra=''): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{cls}"{extra}/>'
def R(x, y, w, h, cls, rx=6): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"/>'
ARROW = '<defs><marker id="{id}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs>'
def svg(vb, body, label, aid='a'):
    return f'<svg class="kf" viewBox="{vb}" role="img" aria-label="{label}">{ARROW.format(id=aid)}{body}</svg>'
def fig(body, cap): return f'<!--KFIG-START--><figure class="kfig"><div class="kfwrap" tabindex="0">{body}</div><figcaption>{cap}</figcaption></figure><!--KFIG-END-->'

F = {}
# 1. Atomen (litium-7)
b = ''
cx, cy = 150, 130
for r in (55, 100): b += C(cx, cy, r, 'shell')
for i, (dx, dy, c) in enumerate([(-9, -8, 'p'), (8, -9, 'n'), (-10, 8, 'n'), (9, 7, 'p'), (0, 0, 'n'), (0, -16, 'p'), (-1, 16, 'n')]):
    b += C(cx + dx, cy + dy, 8, c)
for ang in (200, 20): b += C(cx + 55 * math.cos(math.radians(ang)), cy + 55 * math.sin(math.radians(ang)), 7, 'e')
b += C(cx + 100 * math.cos(math.radians(-50)), cy + 100 * math.sin(math.radians(-50)), 7, 'e')
b += L(172, 112, 300, 70, 'ln', ' marker-end="url(#a1)"') .replace('marker-end', 'marker-start') if False else ''
b += L(300, 62, 175, 118, 'ln thin', ' marker-end="url(#a1)"') + T(305, 58, 'Kärna: protoner (+) och neutroner', 'small', 'start')
b += L(300, 132, 207, 132, 'ln thin', ' marker-end="url(#a1)"') + T(305, 136, 'Elektronskal', 'small', 'start')
b += L(300, 200, 220, 62, 'ln thin', ' marker-end="url(#a1)"') if False else ''
b += L(300, 200, 196, 182, 'ln thin', ' marker-end="url(#a1)"') + T(305, 204, 'Elektron (−)', 'small', 'start')
b += C(310, 236, 7, 'p') + T(322, 241, 'proton', 'small', 'start') + C(385, 236, 7, 'n') + T(397, 241, 'neutron', 'small', 'start') + C(470, 236, 6, 'e') + T(482, 241, 'elektron', 'small', 'start')
F['Atomens delar'] = fig(svg('0 0 560 260', b, 'En litiumatom: kärna med tre protoner och fyra neutroner, två elektroner i första skalet och en i andra', 'a1').replace('#a1', '#a1'),
    'En litiumatom (<sup>7</sup>Li): 3 protoner och 4 neutroner i kärnan, 3 elektroner i skalen. Lika många protoner som elektroner gör atomen oladdad.')

# 2. Aggregationsformer
b = ''
for k, (x0, name) in enumerate([(10, 'Fast'), (200, 'Flytande'), (390, 'Gas')]):
    b += R(x0, 30, 160, 150, 'box')
    b += T(x0 + 80, 20, name, 't', sz=15, w='600')
    if k == 0:
        for i in range(5):
            for j in range(5): b += C(x0 + 24 + i * 28, 52 + j * 27, 10, 'mol')
    elif k == 1:
        pts = [(28,128),(52,140),(78,130),(104,142),(130,128),(40,156),(66,160),(92,158),(118,160),(142,152),(30,102),(60,110),(88,104),(116,108),(140,100),(48,80),(100,84)]
        for (x, y) in pts: b += C(x0 + x, y, 10, 'mol')
    else:
        for (x, y) in [(34,60),(120,52),(80,100),(30,150),(136,140),(96,166),(60,128)]: b += C(x0 + x, y, 10, 'mol')
b += L(172, 105, 196, 105, 'ln', ' marker-end="url(#a2)"') + L(362, 105, 386, 105, 'ln', ' marker-end="url(#a2)"')
b += T(184, 92, 'smälter', 'small', sz=11) + T(374, 92, 'kokar', 'small', sz=11)
b += T(90, 200, 'tätt och i ordning', 'small') + T(280, 200, 'tätt men rör sig', 'small') + T(470, 200, 'långt isär', 'small')
F['Aggregationsformer'] = fig(svg('0 0 560 212', b, 'Partiklar i fast form, flytande form och gasform', 'a2'),
    'Samma partiklar i tre aggregationsformer. Tillför man energi rör sig partiklarna mer, och bindningarna mellan dem bryts.')

# 3. Bohr: natrium 2,8,1
b = ''; cx, cy = 140, 140
for r in (38, 74, 110): b += C(cx, cy, r, 'shell')
b += C(cx, cy, 20, 'p') + T(cx, cy + 5, '11+', 'onp', sz=13, w='700')
for n, r in ((2, 38), (8, 74)):
    for i in range(n):
        a = 2 * math.pi * i / n - math.pi / 2; b += C(cx + r * math.cos(a), cy + r * math.sin(a), 6, 'e')
b += C(cx + 110, cy, 8, 'ev')
b += T(cx, cy - 116, 'M', 'small') if False else ''
b += T(290, 80, 'Natrium, Na: 2, 8, 1', 't', 'start', 16, '700')
b += T(290, 110, 'K-skalet: 2 elektroner', 'small', 'start') + T(290, 132, 'L-skalet: 8 elektroner', 'small', 'start') + T(290, 154, 'M-skalet: 1 valenselektron', 'small', 'start')
b += L(286, 190, 262, 148, 'ln thin', ' marker-end="url(#a3)"') + T(290, 196, 'Avges lätt → Na⁺ med', 'small', 'start') + T(290, 216, 'ädelgasstruktur (2, 8)', 'small', 'start')
F['Bohrs atommodell: skal och energinivåer'] = fig(svg('0 0 560 280', b, 'Bohrs modell av natrium med elektronfördelningen 2, 8, 1', 'a3'),
    'Bohrs atommodell för natrium. Den enda elektronen i yttersta skalet är valenselektronen. Den avges lätt, och då får natriumjonen ädelgasstruktur.')

# 4. Trender i PSE
b = ''
cols = 18; cw, ch, x0, y0 = 22, 22, 40, 40
shape = {1: [1, 18], 2: [1, 2] + list(range(13, 19)), 3: [1, 2] + list(range(13, 19))}
for row in range(1, 8):
    cs = shape.get(row, list(range(1, 19)))
    for c in cs:
        g = 'gA' if c == 1 else 'gB' if c == 2 else 'gT' if c <= 12 else 'gH' if c == 17 else 'gN' if c == 18 else 'gP'
        if row == 1 and c == 1: g = 'gP'
        b += R(x0 + (c - 1) * cw, y0 + (row - 1) * ch, cw - 2, ch - 2, g, 2)
b += T(x0 + 9, y0 - 8, '1', 'small') + T(x0 + 31, y0 - 8, '2', 'small') + T(x0 + 12 * cw + 9, y0 - 8, '13', 'small') + T(x0 + 17 * cw + 9, y0 - 8, '18', 'small')
yA = y0 + 7 * ch + 22
b += L(x0 + 17 * cw, yA, x0, yA, 'arr r', ' marker-end="url(#a4)"') + T(x0 + 9 * cw, yA + 18, 'Atomradien ökar åt vänster …', 'small')
b += L(x0 - 16, y0, x0 - 16, y0 + 7 * ch, 'arr r', ' marker-end="url(#a4)"') + T(x0 - 22, y0 + 3.5 * ch, '… och nedåt', 'small', 'middle', 14).replace('<text', f'<text transform="rotate(-90 {x0-22} {y0+3.5*ch})"')
xr = x0 + 18 * cw + 30
b += L(xr, y0 + 7 * ch, xr, y0, 'arr b', ' marker-end="url(#a4)"')
b += L(xr, y0 + 7 * ch, xr + 120, y0 + 7 * ch, 'arr b', ' marker-end="url(#a4)"') if False else ''
b += T(xr + 12, y0 + 20, 'Elektronegativitet och', 'small', 'start') + T(xr + 12, y0 + 40, 'joniseringsenergi ökar', 'small', 'start') + T(xr + 12, y0 + 60, 'uppåt och åt höger', 'small', 'start')
b += T(xr + 12, y0 + 92, 'Fluor (F) högst', 'small', 'start', w='700')
for i, (cl, lab) in enumerate([('gA', 'Alkalimetaller'), ('gB', 'Alkaliska jordartsmetaller'), ('gT', 'Övergångsmetaller'), ('gP', 'Övriga'), ('gH', 'Halogener'), ('gN', 'Ädelgaser')]):
    b += R(xr + 12, y0 + 110 + i * 20, 12, 12, cl, 2) + T(xr + 30, y0 + 121 + i * 20, lab, 'small', 'start', 12)
F['1. Trender i periodiska systemet'] = fig(svg('0 0 640 270', b, 'Periodiska systemet med pilar för atomradie och elektronegativitet', 'a4'),
    'Trenderna i periodiska systemet. Atomradien växer nedåt och åt vänster. Elektronegativitet och joniseringsenergi växer tvärtom, uppåt och åt höger.')

# 5. ΔEN-skala
b = ''
xs = lambda v: 30 + v * 150
b += R(xs(0), 40, xs(0.5) - xs(0), 34, 'z1', 0) + R(xs(0.5), 40, xs(1.9) - xs(0.5), 34, 'z2', 0) + R(xs(1.9), 40, xs(3.3) - xs(1.9), 34, 'z3', 0)
b += T((xs(0) + xs(0.5)) / 2, 62, 'opolär', 'onz', sz=13, w='700') + T((xs(0.5) + xs(1.9)) / 2, 62, 'polär kovalent', 'onz', sz=13, w='700') + T((xs(1.9) + xs(3.3)) / 2, 62, 'jonbindning', 'onz', sz=13, w='700')
for v, lab in ((0, '0'), (0.5, '0,5'), (1.9, '1,9'), (3.3, '3,3')):
    b += L(xs(v), 74, xs(v), 84, 'ln') + T(xs(v), 100, lab, 'small')
b += T(30, 28, 'Skillnad i elektronegativitet, ΔEN', 't', 'start', 14, '700')
ex = [(0, 'Cl–Cl'), (0.4, 'C–H'), (0.9, 'H–Cl'), (1.4, 'O–H'), (2.1, 'Na–Cl')]
for v, lab in ex:
    b += L(xs(v), 112, xs(v), 122, 'ln thin') + T(xs(v), 138, lab, 'small', sz=12)
F['Elektronegativitet'] = fig(svg('0 0 560 150', b, 'Skala över skillnaden i elektronegativitet med gränserna 0,5 och 1,9', 'a5'),
    'Ju större skillnad i elektronegativitet, desto mer drar den ena atomen åt sig elektronerna. Över 1,9 tar den dem helt, och joner bildas.')

# 6. Dipol: H2O och CO2
b = ''
ox, oy = 120, 70
b += L(ox, oy, ox - 55, oy + 55, 'bond') + L(ox, oy, ox + 55, oy + 55, 'bond')
b += C(ox, oy, 24, 'O') + T(ox, oy + 6, 'O', 'onO', sz=16, w='700') + C(ox - 55, oy + 55, 15, 'H') + T(ox - 55, oy + 60, 'H', 'onH', sz=14, w='700') + C(ox + 55, oy + 55, 15, 'H') + T(ox + 55, oy + 60, 'H', 'onH', sz=14, w='700')
b += T(ox, oy - 32, 'δ−', 't', sz=16) + T(ox - 80, oy + 82, 'δ+', 't', sz=16) + T(ox + 80, oy + 82, 'δ+', 't', sz=16)
b += T(ox, 190, 'Vatten: vinklad → dipol', 't', sz=14, w='700')
cx2, cy2 = 410, 110
b += L(cx2 - 70, cy2, cx2 + 70, cy2, 'bond2')
b += C(cx2, cy2, 18, 'Cc') + T(cx2, cy2 + 6, 'C', 'onH', sz=15, w='700') + C(cx2 - 80, cy2, 22, 'O') + T(cx2 - 80, cy2 + 6, 'O', 'onO', sz=15, w='700') + C(cx2 + 80, cy2, 22, 'O') + T(cx2 + 80, cy2 + 6, 'O', 'onO', sz=15, w='700')
b += L(cx2 - 22, cy2 - 40, cx2 - 70, cy2 - 40, 'arr r', ' marker-end="url(#a6)"') + L(cx2 + 22, cy2 - 40, cx2 + 70, cy2 - 40, 'arr r', ' marker-end="url(#a6)"')
b += T(cx2, cy2 - 52, 'drar lika mycket åt var sitt håll', 'small', sz=12)
b += T(cx2, 190, 'Koldioxid: rak → ingen dipol', 't', sz=14, w='700')
F['Dipol'] = fig(svg('0 0 560 205', b, 'Vattenmolekylen är vinklad och en dipol, koldioxid är rak och ingen dipol', 'a6'),
    'Båda molekylerna har polära bindningar. Vatten är vinklat och får en negativ syresida och en positiv vätesida. I den raka koldioxidmolekylen tar polerna ut varandra.')

# 7. Vätebindningar mellan vattenmolekyler (utan rotation, så texten står rätt)
def water(ox, oy, h1, h2):
    o = L(ox, oy, ox + h1[0], oy + h1[1], 'bond') + L(ox, oy, ox + h2[0], oy + h2[1], 'bond')
    o += C(ox, oy, 16, 'O') + T(ox, oy + 5, 'O', 'onO', sz=13, w='700')
    for hx, hy in (h1, h2): o += C(ox + hx, oy + hy, 11, 'H') + T(ox + hx, oy + hy + 4, 'H', 'onH', sz=11, w='700')
    return o
b = water(80, 60, (-30, 26), (34, 22))
b += water(210, 110, (-34, -18), (30, 26))
b += water(350, 70, (-30, 26), (34, 22))
b += water(470, 150, (-34, -20), (28, 26))
b += L(114, 82, 192, 104, 'hb') + L(240, 136, 320, 96, 'hb') + L(384, 92, 452, 140, 'hb')
b += T(20, 200, '- - -  vätebindning (mellan molekylerna)', 'small', 'start') + T(20, 220, '——  kovalent bindning (inom molekylen)', 'small', 'start')
F['De fyra intermolekylära bindningarna'] = fig(svg('0 0 560 232', b, 'Vattenmolekyler som hålls ihop av vätebindningar', 'a7'),
    'Vätebindningar mellan vattenmolekyler: väteatomens positiva del dras mot syret i en annan molekyl. Det är de streckade bindningarna som bryts när vatten kokar, inte de heldragna.')

# 8. Jonkristall och metallbindning
b = R(10, 20, 250, 190, 'box') + T(135, 14, 'Jonbindning (NaCl)', 't', sz=14, w='700')
for i in range(5):
    for j in range(4):
        neg = (i + j) % 2
        x, y = 42 + i * 47, 52 + j * 44
        b += C(x, y, 17 if neg else 11, 'neg' if neg else 'pos') + T(x, y + 5, '−' if neg else '+', 'onion', sz=14, w='700')
b += R(300, 20, 250, 190, 'box') + T(425, 14, 'Metallbindning', 't', sz=14, w='700')
b += R(306, 26, 238, 178, 'cloud', 10)
for i in range(4):
    for j in range(3):
        x, y = 340 + i * 58, 62 + j * 56; b += C(x, y, 16, 'pos') + T(x, y + 5, '+', 'onion', sz=14, w='700')
for (x, y) in [(369,90),(427,146),(485,90),(369,146),(427,90),(485,146),(318,40),(398,40),(456,186),(530,62),(320,186),(514,186)]: b += C(x, y, 4, 'e')
b += T(135, 228, 'joner sitter fast i ett mönster', 'small') + T(425, 228, 'positiva joner i ett moln av fria elektroner', 'small')
F['Tre sorters bindningar'] = fig(svg('0 0 560 240', b, 'Jonkristall med växlande plus- och minusjoner, och metall med joner i ett elektronmoln', 'a8'),
    'Vänster: i en jonkristall drar plus- och minusjoner i varandra. Den leder inte ström i fast form, eftersom jonerna sitter fast. Höger: metallens fria elektroner kan röra sig, så metallen leder ström och är formbar.')

# 9. Kokpunkt och kedjelängd
data = [('metan', 1, -162), ('etan', 2, -89), ('propan', 3, -42), ('butan', 4, -1), ('pentan', 5, 36), ('hexan', 6, 69)]
ymap = lambda t: 200 - (t + 180) * 0.62
b = L(50, ymap(-180), 540, ymap(-180), 'ln') + L(50, ymap(80), 50, ymap(-180), 'ln')
for t in (-150, -100, -50, 0, 50):
    b += L(46, ymap(t), 540, ymap(t), 'grid') + T(42, ymap(t) + 4, f'{t}'.replace('-', '−'), 'small', 'end', 11)
b += L(50, ymap(0), 540, ymap(0), 'zero')
for i, (n, k, t) in enumerate(data):
    x = 80 + i * 76
    b += R(x, ymap(t), 46, ymap(-180) - ymap(t), 'bar', 3) + T(x + 23, ymap(t) - 6, f'{t} °C'.replace('-', '−'), 'small', sz=12, w='700')
    b += T(x + 23, ymap(-180) + 16, n, 'small', sz=12) + T(x + 23, ymap(-180) + 31, f'{k} C', 'small', sz=11)
F['5. Förutsäg egenskaper'] = fig(svg('0 0 560 250', b, 'Stapeldiagram över alkanernas kokpunkter, som stiger med kedjans längd', 'a9'),
    'Alkanernas kokpunkter. Alla är opolära, men ju längre kolkedja, desto fler van der Waals-bindningar och desto högre kokpunkt.')

# 10. Strukturformler
def sf(x, y, atoms, bonds):
    o = ''
    for (a, b2, k) in bonds:
        (x1, y1), (x2, y2) = atoms[a][1:], atoms[b2][1:]
        if k == 2:
            dx, dy = (y2 - y1), (x1 - x2); n = math.hypot(dx, dy); dx, dy = dx / n * 4, dy / n * 4
            o += L(x + x1 + dx, y + y1 + dy, x + x2 + dx, y + y2 + dy, 'sb') + L(x + x1 - dx, y + y1 - dy, x + x2 - dx, y + y2 - dy, 'sb')
        else: o += L(x + x1, y + y1, x + x2, y + y2, 'sb')
    for (sym, ax, ay) in atoms.values():
        o += C(x + ax, y + ay, 11, 'bgc') + T(x + ax, y + ay + 5, sym, 'sym', sz=15, w='700')
    return o
et = {1: ('C', 0, 0), 2: ('C', 40, 0), 3: ('H', -40, 0), 4: ('H', 0, -40), 5: ('H', 0, 40), 6: ('H', 80, 0), 7: ('H', 40, -40), 8: ('H', 40, 40)}
b = sf(60, 90, et, [(1, 2, 1), (1, 3, 1), (1, 4, 1), (1, 5, 1), (2, 6, 1), (2, 7, 1), (2, 8, 1)])
ee = {1: ('C', 0, 0), 2: ('C', 44, 0), 3: ('H', -28, -28), 4: ('H', -28, 28), 5: ('H', 72, -28), 6: ('H', 72, 28)}
b += sf(250, 90, ee, [(1, 2, 2), (1, 3, 1), (1, 4, 1), (2, 5, 1), (2, 6, 1)])
eo = {1: ('C', 0, 0), 2: ('C', 40, 0), 3: ('O', 80, 0), 4: ('H', 116, 0), 5: ('H', -40, 0), 6: ('H', 0, -40), 7: ('H', 0, 40), 8: ('H', 40, -40), 9: ('H', 40, 40)}
b += sf(410, 90, eo, [(1, 2, 1), (2, 3, 1), (3, 4, 1), (1, 5, 1), (1, 6, 1), (1, 7, 1), (2, 8, 1), (2, 9, 1)])
b += T(80, 170, 'etan, C₂H₆', 't', sz=13, w='700') + T(80, 188, 'alkan: bara enkelbindningar', 'small', sz=11)
b += T(272, 170, 'eten, C₂H₄', 't', sz=13, w='700') + T(272, 188, 'alken: en dubbelbindning', 'small', sz=11)
b += T(468, 170, 'etanol, C₂H₅OH', 't', sz=13, w='700') + T(468, 188, 'alkohol: OH-grupp', 'small', sz=11)
F['Kolväten och ämnesklasser'] = fig(svg('0 0 560 200', b, 'Strukturformler för etan, eten och etanol', 'a10'),
    'Strukturformler: varje streck är ett bindande elektronpar. Kol binder alltid fyra gånger, väte en gång och syre två gånger.')

CSS = '''
/*KFIG-CSS-START*/
.kfig{margin:1.2rem 0 1.4rem;padding:.9rem;max-width:68ch;border:1px solid var(--line);border-radius:14px;background:var(--subtle);background:color-mix(in srgb,var(--subtle) 70%,transparent)}
.kfig .kfwrap{overflow-x:auto;-webkit-overflow-scrolling:touch}
.kfig svg.kf{display:block;width:100%;min-width:470px;height:auto;font-family:var(--read,system-ui,sans-serif)}
.kfig .kfwrap:focus-visible{outline:2px solid var(--focus);outline-offset:2px}
.kfig figcaption{margin-top:.6rem;font-size:.92rem;line-height:1.5;color:var(--text)}
.kf .t,.kf .small{fill:var(--text)} .kf .small{fill:var(--muted)}
.kf .ln{stroke:var(--text);stroke-width:1.6;fill:none} .kf .thin{stroke-width:1.1} .kf .ah{fill:var(--text)}
.kf .grid{stroke:var(--line);stroke-width:1} .kf .zero{stroke:var(--muted);stroke-width:1.2;stroke-dasharray:4 3}
.kf .shell{fill:none;stroke:var(--muted);stroke-width:1.4;stroke-dasharray:5 4}
.kf .p,.kf .pos{fill:var(--s-a);stroke:var(--text);stroke-width:1} .kf .n{fill:var(--s-m);stroke:var(--text);stroke-width:1}
.kf .e{fill:var(--accent)} .kf .ev{fill:var(--bad);stroke:var(--text);stroke-width:1}
.kf .neg{fill:var(--s-d);stroke:var(--text);stroke-width:1} .kf .onion,.kf .onp{fill:var(--text)}
.kf .box{fill:var(--bg);stroke:var(--line);stroke-width:1.2} .kf .mol{fill:var(--s-d);stroke:var(--text);stroke-width:1}
.kf .cloud{fill:var(--accent-soft);stroke:none}
.kf .gA{fill:var(--s-a)} .kf .gB{fill:var(--s-j)} .kf .gT{fill:var(--s-k)} .kf .gP{fill:var(--s-i)} .kf .gH{fill:var(--s-g)} .kf .gN{fill:var(--s-d)}
.kf .arr{stroke-width:2.4;fill:none} .kf .arr.r{stroke:var(--bad)} .kf .arr.b{stroke:var(--accent)}
.kf .z1{fill:var(--s-i)} .kf .z2{fill:var(--s-g)} .kf .z3{fill:var(--s-a)} .kf .onz{fill:var(--text)}
.kf .bond{stroke:var(--text);stroke-width:5} .kf .bond2{stroke:var(--text);stroke-width:9;stroke-dasharray:none}
.kf .O{fill:var(--s-a);stroke:var(--text);stroke-width:1} .kf .H{fill:var(--bg);stroke:var(--text);stroke-width:1} .kf .Cc{fill:var(--s-m);stroke:var(--text);stroke-width:1}
.kf .onO,.kf .onH{fill:var(--text)} .kf .hb{stroke:var(--accent);stroke-width:2.2;stroke-dasharray:5 4}
.kf .bar{fill:var(--s-d);stroke:var(--text);stroke-width:1}
.kf .sb{stroke:var(--text);stroke-width:2} .kf .bgc{fill:var(--subtle)} .kf .sym{fill:var(--text)}
@media (max-width:520px){.kfig figcaption::before{content:'Svep i sidled för att se hela bilden. ';color:var(--muted)}}
/*KFIG-CSS-END*/'''
i = s.find('</style>'); s = s[:i] + CSS + '\n' + s[i:]

def section_end(s, start):
    cands = [s.find(m, start) for m in ('\n        <h3', '<p class="lasgo"', '\n      </article>', '<!--TIL-LAS-END')]
    return min(c for c in cands if c > 0)
las0 = s.find('id="screen-las"')
for h, f in F.items():
    k = s.find('<h3>' + h + '</h3>', las0)
    assert k > 0, h
    e = section_end(s, k + 10)
    s = s[:e] + '\n        ' + f + s[e:]
open(P, 'w').write(s)
print('ok', len(F), 'figurer')
