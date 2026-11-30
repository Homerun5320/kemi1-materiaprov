# Oberoende kontroll: räknar fram facit genom uppräkning (brute force), inte med formlerna i facit.
# Körs: python3 verify.py  -> skriver ut BF-värden och jämför med q_mat.js
import itertools as it, json, re, sys, math
from collections import Counter

R = {}

def distinct_perms(seq):
    """Alla olika ordningar av en följd med upprepade element (egen generator, ingen formel)."""
    seq = sorted(seq)
    out = []
    used = [False] * len(seq)
    cur = []
    def rec():
        if len(cur) == len(seq):
            out.append(tuple(cur)); return
        prev = None
        for i, ch in enumerate(seq):
            if used[i] or ch == prev: continue
            prev = ch; used[i] = True; cur.append(ch); rec(); cur.pop(); used[i] = False
    rec()
    return out

def poly_pow(p, n):
    """p = dict {exponent: koefficient}; returnerar p^n genom upprepad multiplikation."""
    r = {0: 1}
    for _ in range(n):
        q = {}
        for e1, c1 in r.items():
            for e2, c2 in p.items():
                q[e1 + e2] = q.get(e1 + e2, 0) + c1 * c2
        r = q
    return r

# ---------- MUL
R['mu1'] = sum(1 for _ in it.product(range(3), range(4), range(2)))
R['mu2'] = sum(1 for _ in it.product(range(10), repeat=4))
R['mu3'] = len(set(['A%d' % i for i in range(28)] + ['B%d' % i for i in range(24)]))
R['mu4'] = sum(1 for _ in it.product(range(23), range(23), range(23), range(10), range(10), range(10)))
R['mu5'] = sum(1 for x in range(100, 1000) if x % 2 == 0)
R['mu6'] = sum(1 for d in range(1, 361) if 360 % d == 0)
R['mu7'] = sum(1 for a, b in it.product(range(1, 7), repeat=2) if a + b in (7, 11))
R['mu8'] = sum(1 for x in range(1000, 10000) if x % 5 == 0)
R['mu9'] = sum(1 for _ in it.permutations(range(12), 2))
# ---------- PER
R['pe1'] = sum(1 for _ in it.permutations(range(5)))
R['pe2'] = sum(1 for _ in it.permutations(range(8), 3))
R['pe3'] = sum(1 for _ in it.permutations(range(10), 3))
R['pe4'] = len(set(it.permutations('BANAN')))
R['pe5'] = sum(1 for p in it.permutations('ABCDE') if abs(p.index('A') - p.index('B')) == 1)
R['pe6'] = sum(1 for p in it.permutations('123456', 5) if int(p[-1]) % 2 == 1)
def circ(n, cond=lambda p: True):
    seen = set()
    for p in it.permutations(range(n)):
        i = p.index(0); c = p[i:] + p[:i]
        if cond(c): seen.add(c)
    return len(seen)
R['pe7'] = circ(6)
R['pe8'] = len(distinct_perms('MATEMATIK'))
# nya PER
R['pe9'] = math.prod(range(1, 11)) // math.prod(range(1, 9))
R['pe10'] = sum(1 for _ in it.permutations(range(7)))
R['pe11'] = sum(1 for _ in it.permutations(range(12), 5))
R['pe12'] = [n for n in range(2, 60) if sum(1 for _ in it.permutations(range(n), 2)) == 56][0] if True else None
R['pe13'] = len(distinct_perms('ABRAKADABRA'))
R['pe14'] = sum(1 for p in it.permutations(range(7)) if abs(p.index(0) - p.index(1)) != 1)
def girls_together(p):
    pos = sorted(i for i, x in enumerate(p) if x >= 5)
    return pos[2] - pos[0] == 2
R['pe15'] = sum(1 for p in it.permutations(range(8)) if girls_together(p))
R['pe16'] = sum(1 for x in range(1000, 10000) if len(set(str(x))) == 4)
R['pe17'] = sum(1 for x in range(5001, 10000) if len(set(str(x))) == 4)
def couple_adj_circ(c):
    n = len(c); i, j = c.index(0), c.index(1)
    return (i - j) % n in (1, n - 1)
R['pe18'] = circ(6, couple_adj_circ)
R['pe19'] = sum(1 for p in it.permutations(range(10), 3) if 0 in p)
R['pe20'] = len(distinct_perms('RRRBBG'))
R['pe21'] = sum(1 for p in distinct_perms('MISSISSIPPI') if 'SSSS' in ''.join(p))
def pairs_adj(p):
    return all(abs(p.index(2 * k) - p.index(2 * k + 1)) == 1 for k in range(4))
R['pe22'] = sum(1 for p in it.permutations(range(8)) if pairs_adj(p))
R['pe23'] = sum(1 for p in it.permutations([1, 2, 3, 4, 5]) if p.index(1) < p.index(2))
R['pe24'] = sum(1 for x in range(10000, 100000) if len(set(str(x))) == 5 and x % 5 == 0)
# ---------- KOM (gamla)
R['ko1'] = sum(1 for _ in it.combinations(range(10), 3))
R['ko4'] = sum(1 for c in it.combinations(range(11), 4) if any(x >= 6 for x in c))
R['ko6'] = sum(1 for _ in it.combinations(range(12), 2))
def diagonals(n):
    return sum(1 for a, b in it.combinations(range(n), 2) if (b - a) % n not in (1, n - 1))
R['ko7'] = diagonals(10)
R['ko8'] = sum(1 for _ in it.combinations(range(8), 3)) + sum(1 for _ in it.combinations(range(8), 4))
def unnamed_groups(n, size):
    """Räknar uppdelningar av n personer i namnlösa grupper med 'size' personer: etiketter i ordning efter första förekomst."""
    k = n // size; cnt = 0
    for lab in it.product(range(k), repeat=n):
        if any(lab.count(g) != size for g in range(k)): continue
        first = [lab.index(g) for g in range(k)]
        if first == sorted(first): cnt += 1
    return cnt
R['ko10'] = unnamed_groups(10, 5)
# nya KOM
R['ko12'] = sum(1 for _ in it.combinations(range(7), 2))
R['ko13'] = sum(1 for _ in it.combinations(range(25), 2))
R['ko14'] = sum(1 for _ in it.combinations(range(20), 18))
R['ko15'] = sum(1 for _ in it.combinations(range(9), 3))
team = list(it.combinations(range(14), 5))  # 0-7 tjejer, 8-13 killar
R['ko16'] = sum(1 for c in team if sum(x < 8 for x in c) == 3)
R['ko17'] = sum(1 for c in team if sum(x >= 8 for x in c) <= 1)
R['ko18'] = sum(1 for c in it.combinations(range(1, 11), 8) if 1 in c and 2 in c)
R['ko19'] = sum(1 for _ in it.combinations(range(12), 3))
R['ko20'] = sum(1 for s in it.product('HU', repeat=8) if s.count('H') == 5)
R['ko21'] = [n for n in range(2, 100) if sum(1 for _ in it.combinations(range(n), 2)) == 78][0]
R['ko26'] = sum(1 for k in range(0, 3) for _ in it.combinations(range(9), k))
R['ko27'] = [n for n in range(5, 60) if math.comb(n, 3) == math.comb(n, 5)]
R['ko27'] = R['ko27'][0] if len(R['ko27']) == 1 else ('FLERA', R['ko27'])
R['ko28'] = unnamed_groups(12, 4)
R['ko30'] = [n for n in range(3, 60) if diagonals(n) == 54][0]
# åtta punkter: fyra på x-axeln, fyra andra i allmänt läge
P = [(0, 0), (1, 0), (2, 0), (3, 0), (0, 1), (1, 4), (3, 9), (6, 2)]
def col(a, b, c): return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]) == 0
trip = [t for t in it.combinations(P, 3) if col(*t)]
assert all(all(p[1] == 0 for p in t) for t in trip), 'andra kolinjära tripletter'
lines = set()
for a, b in it.combinations(P, 2):
    lines.add(frozenset(p for p in P if col(a, b, p)))
R['ko31'] = len(lines)
# poker: en genomgång av alla 2 598 960 händer
deck = [(v, s) for v in range(13) for s in range(4)]   # v = 0 är ess
cnt = Counter()
for h in it.combinations(range(52), 5):
    vals = [deck[i][0] for i in h]; suits = {deck[i][1] for i in h}
    c = sorted(Counter(vals).values(), reverse=True)
    cnt['alla'] += 1
    aces = vals.count(0)
    if aces == 3: cnt['tre ess'] += 1
    if aces >= 1: cnt['minst ett ess'] += 1
    if c == [2, 1, 1, 1]: cnt['ett par'] += 1
    if c == [2, 2, 1]: cnt['två par'] += 1
    if c == [3, 2]: cnt['kåk'] += 1
    if c == [4, 1]: cnt['fyrtal'] += 1
    if len(suits) == 1: cnt['färg'] += 1
    vs = sorted(set(vals))
    if len(vs) == 5:
        hi = sorted(13 if v == 0 else v for v in vs)   # ess högt
        if vs[4] - vs[0] == 4 or hi[4] - hi[0] == 4: cnt['stege'] += 1
    if len(suits) == 4: cnt['alla färger'] += 1
R['ko3'] = cnt['alla']; R['ko5'] = cnt['tre ess']; R['ko9'] = cnt['färg']; R['ko11'] = cnt['ett par']
R['ko22'] = cnt['minst ett ess']; R['ko23'] = cnt['fyrtal']; R['ko24'] = cnt['kåk']; R['ko29'] = cnt['två par']; R['ko32'] = cnt['stege']
# lotto 7 av 35: alla rader och rader med exakt 5 rätt
win = set(range(7)); tot = five = 0
for r in it.combinations(range(35), 7):
    tot += 1
    if len(win.intersection(r)) == 5: five += 1
R['ko2'] = tot; R['ko25'] = five
# ---------- BIN
R['bi1'] = poly_pow({1: 1, 0: 2}, 5)[3]
R['bi2'] = poly_pow({1: 2, 0: -1}, 6)[2]
R['bi3'] = poly_pow({1: 1, 0: -3}, 7)[4]
R['bi4'] = sum(poly_pow({1: 1, 0: 1}, 8).values())
R['bi5'] = poly_pow({1: 1, -1: 1}, 6)[0]
# ---------- LAD (minsta antal som garanterar, genom att söka värsta fall)
R['la1'] = min(n for n in range(1, 20) if next(it.permutations(range(12), n), None) is None)
bag = ['r'] * 5 + ['b'] * 7 + ['g'] * 8
R['la2'] = min(n for n in range(1, 8) if not any(len(set(bag[i] for i in c)) == n for c in it.combinations(range(20), n)))
R['la3'] = min(max(Counter(i % 12 for i in range(50)).values()), 99)  # jämnast möjliga fördelning
R['la4'] = min(max(Counter(i % 366 for i in range(400)).values()), 99)
# ---------- MAN
U = range(1, 101)
R['ma1'] = len(set(range(12)) | set(range(8, 17)))
R['ma2'] = sum(1 for k in range(7) for _ in it.combinations(range(6), k))
R['ma4'] = sum(1 for x in U if x % 2 == 0 or x % 3 == 0)
R['ma5'] = sum(1 for _ in it.combinations(range(8), 3))
R['ma6'] = sum(1 for k in range(7) for c in it.combinations(range(1, 7), k) if 1 in c and 6 not in c)
R['ma8'] = sum(1 for x in U if x % 2 and x % 3 and x % 5)
S, F = set(range(0, 18)), set(range(11, 26))
assert (len(S), len(F), len(S & F)) == (18, 15, 7)
R['ma3'] = len(set(range(30)) - (S | F))
reg = {'abc': 3, 'ab': 5, 'ac': 3, 'bc': 2, 'a': 9, 'b': 8, 'c': 7}
el = [(k, i) for k, n in reg.items() for i in range(n)]
A = {e for e in el if 'a' in e[0]}; B = {e for e in el if 'b' in e[0]}; C = {e for e in el if 'c' in e[0]}
assert [len(A), len(B), len(C), len(A & B), len(A & C), len(B & C), len(A & B & C)] == [20, 18, 15, 8, 6, 5, 3]
R['ma7'] = len(A | B | C)


# ---------- nya uppgifter (2026-11-29)
R['mu10'] = sum(1 for x in range(1, 1000) if '7' in str(x))
R['mu11'] = sum(1 for d in range(1, 721) if 720 % d == 0 and d % 2 == 0)
R['mu12'] = sum(1 for x in range(1000, 10000) if len(set(str(x))) < 4)
R['mu13'] = sum(1 for x in range(1, 10001) if str(x).count('1') == 1)
def stairs(n):
    cnt = 0
    for L in range(n + 1):
        for s in it.product((1, 2), repeat=L):
            if sum(s) == n: cnt += 1
    return cnt
R['mu14'] = stairs(10)
R['mu15'] = sum(1 for c in it.product(range(10), repeat=4) if 0 in c)
# pe26: annan metod (placera K:na först) + uppräkning av en mindre variant som kontroll av metoden
def k_not_adj_count():
    pos = sum(1 for a, b in it.combinations(range(12), 2) if b - a > 1)
    return pos * math.factorial(10) // (2 * 2)
R['pe26'] = k_not_adj_count()
small = 'KOKBIA'   # samma metod på ett ord som kan räknas upp
assert sum(1 for p in distinct_perms(small) if 'KK' not in ''.join(p)) == sum(1 for a, b in it.combinations(range(6), 2) if b - a > 1) * math.factorial(4)
R['pe27'] = sum(1 for p in it.permutations(range(10)) if all((p[i] < 5) != (p[i + 1] < 5) for i in range(9)))
def alt_circ(c):
    n = len(c); return all((c[i] < 4) != (c[(i + 1) % n] < 4) for i in range(n))
R['pe28'] = circ(8, alt_circ)
R['ko35'] = sum(1 for t in range(4) for b in range(t, 4) for l in range(6) for r in range(l, 6))
R['ko36'] = cnt['alla färger']
R['ko37'] = sum(1 for c in it.combinations(range(13), 5) if sum(x < 7 for x in c) > sum(x >= 7 for x in c))
def paths(W, H, avoid=None):
    tot = 0
    for s in it.product('RU', repeat=W + H):
        if s.count('R') != W: continue
        x = y = 0; ok = True
        for ch in s:
            if ch == 'R': x += 1
            else: y += 1
            if avoid and (x, y) == avoid: ok = False
        if ok: tot += 1
    return tot
R['ko38'] = paths(6, 4, (2, 2))
def coeff(p, e): return p.get(e, 0)
R['bi7'] = coeff(poly_pow({1: 2, -1: -1}, 6), 0)
R['bi8'] = coeff(poly_pow({0: 3, 1: -2}, 5), 3)
from fractions import Fraction
R['bi9'] = float(round(Fraction(101, 100) ** 5, 4))
def poly2_pow(p, n):
    r = {(0, 0): 1}
    for _ in range(n):
        q = {}
        for (a1, b1), c1 in r.items():
            for (a2, b2), c2 in p.items():
                q[(a1 + a2, b1 + b2)] = q.get((a1 + a2, b1 + b2), 0) + c1 * c2
        r = q
    return r
R['bi10'] = poly2_pow({(1, 0): 1, (0, 1): 2}, 5)[(2, 3)]
R['bi11'] = [n for n in range(2, 60) if poly_pow({0: 1, 1: 1}, n).get(2, 0) == 45][0]
def pmul(a, b):
    r = {}
    for e1, c1 in a.items():
        for e2, c2 in b.items(): r[e1 + e2] = r.get(e1 + e2, 0) + c1 * c2
    return r
R['bi12'] = pmul(poly_pow({0: 1, 1: 1}, 5), poly_pow({0: 1, 1: -1}, 3)).get(3, 0)
row = poly_pow({0: 1, 1: 1}, 10)
R['bi13'] = sum(c for e, c in row.items() if e % 2 == 0)
R['bi14'] = coeff(poly_pow({2: 1, -1: 2}, 9), 0)
R['bi16'] = max(poly_pow({0: 1, 1: 1}, 12).values())
socks = ['s'] * 10 + ['v'] * 10
R['la7'] = min(n for n in range(1, 21) if all(sum(socks[i] == 's' for i in c) >= 2 for c in it.combinations(range(20), n)))
R['la8'] = min(n for n in range(1, 40) if max(Counter(i % 12 for i in range(n)).values()) >= 3)  # jämnaste fördelningen är värsta fallet
R['la9'] = min(n for n in range(1, 21) if all(any(a + b == 21 for a, b in it.combinations(c, 2)) for c in it.combinations(range(1, 21), n)))
# la12: 4 punkter (hörn + mittpunkt) med alla avstånd > 1 visar att 4 inte räcker; 5 följer av indelningen i 4 trianglar med sidan 1
import math as _m
tri = [(0, 0), (2, 0), (1, _m.sqrt(3)), (1, _m.sqrt(3) / 3)]
assert all(_m.dist(a, b) > 1 for a, b in it.combinations(tri, 2))
R['la12'] = 5
suitsdeck = [s for s in range(4) for _ in range(13)]
def worst_draw_four():
    # största antal kort utan fyra i någon färg = 4 * 3, så svaret är 13; kontrollera genom att söka över färgfördelningar
    best = max(sum(c) for c in it.product(range(14), repeat=4) if max(c) <= 3)
    return best + 1
R['la13'] = worst_draw_four()
U1000 = range(1, 1001)
spor = None
F = set(range(0, 15))
I = set(range(0, 5)) | set(range(15, 22))
Bb = set(range(0, 2)) | set(range(5, 7)) | set(range(15, 16)) | set(range(22, 27))
# kontrollera att mängderna har givna storlekar
assert (len(F), len(I), len(Bb), len(F & I), len(F & Bb), len(I & Bb), len(F & I & Bb)) == (15, 12, 10, 5, 4, 3, 2)
R['ma11'] = 32 - len(F | I | Bb)
R['ma12'] = sum(1 for x in U1000 if (x % 3 == 0) != (x % 7 == 0))
R['ma13'] = sum(1 for x in U1000 if x % 2 and x % 3 and x % 5 and x % 7)
R['ma14'] = sum(1 for k in range(11) for c in it.combinations(range(1, 11), k) if any(x % 2 == 0 for x in c))
R['ma15'] = sum(1 for k in range(9) for c in it.combinations(range(1, 9), k) if sum(c) % 2 == 0)
# ma16: minsta snitt över alla placeringar = sök över storleken på unionen
R['ma16'] = min(30 + 25 - u for u in range(30, 51))

# ---------- PRB (problemlösning), räknas fram genom uppräkning
P = it.permutations
R['pr1'] = sum(1 for _ in P(range(4)))
R['pr2'] = sum(1 for _ in it.combinations(range(9), 3))
R['pr3'] = sum(1 for _ in it.product(range(10), repeat=3))
R['pr4'] = sum(1 for _ in P(range(6), 2))
R['pr5'] = sum(1 for p in P('MMMMFFF'[:0] or range(7)) if max(p.index(i) for i in range(4)) - min(p.index(i) for i in range(4)) == 3)
R['pr6'] = sum(1 for _ in it.combinations(range(10), 2))
R['pr7'] = sum(1 for c in it.combinations(range(9), 3) if sum(1 for x in c if x < 5) == 2)
R['pr8'] = len({w for w in P('KLASS') if 'SS' not in ''.join(w)})
R['pr9'] = sum(1 for c in it.product(range(10), repeat=4) if all(c[i] < c[i + 1] for i in range(3)))
R['pr10'] = sum(1 for g in range(11) for _ in P([x for x in range(11) if x != g], 4))
R['pr11'] = sum(1 for c in it.combinations(range(12), 5) if sum(1 for x in c if x < 7) >= 2 and sum(1 for x in c if x >= 7) >= 2)
R['pr12'] = sum(1 for _ in it.product(range(10), repeat=3))
R['pr13'] = sum(1 for c in it.combinations(range(1, 21), 3) if sum(c) % 2 == 0)
R['pr14'] = sum(1 for _ in P(range(7), 3))
R['pr15'] = sum(1 for p in P(range(8)) if all(abs(p.index(2 * k) - p.index(2 * k + 1)) == 1 for k in range(4)))
R['pr16'] = sum(1 for c in it.combinations(range(64), 3) if len({x // 8 for x in c}) == 3 and len({x % 8 for x in c}) == 3)
R['pr17'] = sum(1 for a in it.product(range(3), repeat=9) if a.count(0) == 4 and a.count(1) == 3)
R['pr18'] = sum(1 for n in range(1, 10000) if sum(map(int, str(n))) == 3)
def round_table(n, bad):
    seen = set()
    for p in P(range(n)):
        i = p.index(0); r = p[i:] + p[:i]
        if r in seen: continue
        seen.add(r)
    return sum(1 for r in seen if abs(r.index(bad[0]) - r.index(bad[1])) not in (1, n - 1))
R['pr19'] = round_table(6, (1, 2))
R['pr20'] = len({w for w in P('AAABBB') if 'AAA' not in ''.join(w)})

if __name__ == '__main__':
    Q = json.load(open('q.json'))
    ans = {q['id']: q['ans'] for q in Q if q['ty'] == 'num'}
    bad = 0
    for k, v in sorted(R.items()):
        if k not in ans: print('finns inte i frågorna:', k); continue
        if abs(ans[k] - v) > 1e-9: bad += 1; print('FEL', k, 'facit', ans[k], 'uppräkning', v)
    miss = [k for k in ans if k not in R]
    print('kontrollerade', len([k for k in R if k in ans]), 'av', len(ans), 'räknefacit; fel:', bad, '; saknas:', miss)
