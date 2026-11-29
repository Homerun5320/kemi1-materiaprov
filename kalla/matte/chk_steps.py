# Räknar om alla likhetskedjor med bara tal i frågor och steg (t.ex. 9 \cdot 8 = 72) och larmar om något inte stämmer.
import json, re, math
Q = json.load(open('q.json'))
def tex2py(t):
    t = t.replace('\\,', '').replace('{,}', '.').replace('\\left', '').replace('\\right', '').replace('\\big', '').replace('\\Big', '')
    t = t.replace('\\cdot', '*').replace('\\dfrac', '\\frac').replace('\\tfrac', '\\frac').replace(r'\;', '')
    for _ in range(6):
        t = re.sub(r'\\binom\{([^{}]*)\}\{([^{}]*)\}', r'C((\1),(\2))', t)
        t = re.sub(r'\\frac\{([^{}]*)\}\{([^{}]*)\}', r'((\1)/(\2))', t)
    t = re.sub(r'(\d+)!', r'F(\1)', t)
    t = t.replace('^', '**').replace('{', '(').replace('}', ')')
    return t
def F(n): return math.factorial(int(n))
def C(n, k): return math.comb(int(n), int(k))
bad = n = 0
for q in Q:
    for text in [q['q']] + q['steps']:
        for seg in re.findall(r'\$([^$]+)\$', text):
            parts = re.split(r'=|\\approx', seg)
            if len(parts) < 2: continue
            vals = []
            for p in parts:
                e = tex2py(p.strip().rstrip('.'))
                if not re.fullmatch(r'[0-9+\-*/(). CF,]+', e): vals.append(None); continue
                try: vals.append(eval(e, {'C': C, 'F': F}))
                except Exception: vals.append(None)
            nums = [v for v in vals if v is not None]
            if len(nums) >= 2:
                n += 1
                tol = 1e-4 if '\\approx' in seg else 1e-9
                if any(abs(v - nums[0]) > tol for v in nums):
                    bad += 1; print('STÄMMER INTE', q['id'], seg, nums)
print('likhetskedjor:', n, 'fel:', bad)
