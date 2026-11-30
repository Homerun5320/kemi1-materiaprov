# Bygger sökkorpusen (CORPUS) för Historiahjälpen ur Läs, begreppskorten och övningsfrågorna.
import re, json

def clean(t):
    t = re.sub(r'<!--.*?-->', ' ', t, flags=re.S)
    t = re.sub(r'<(?!/?b>)[^>]*>', ' ', t)
    return re.sub(r'\s+', ' ', t).strip()

def arr(s, name):
    out = []
    for m in re.finditer(re.escape(name) + r' = \(window\.\w+ \|\| \[\]\)\.concat\(', s):
        v, e = json.JSONDecoder().raw_decode(s[m.end():]); out += v
    return out

def build(s):
    out = []
    for m in re.finditer(r'<article class="las[^"]*" id="(las-\d+)"[^>]*>(.*?)</article>', s, flags=re.S):
        aid, body = m.groups()
        h2 = clean(re.search(r'<h2[^>]*>(?:<span[^>]*>[^<]*</span>)?(.*?)</h2>', body).group(1))
        head = h2
        for tm in re.finditer(r'<h3>(.*?)</h3>|<p( class="[^"]*")?>(.*?)</p>|<div class="lcheck".*?</div>', body, flags=re.S):
            if tm.group(1) is not None:
                head = h2 + ' – ' + clean(tm.group(1)); continue
            if tm.group(0).startswith('<div'):
                t = clean(tm.group(0))
                if t: out[-1]['t'] += ' ' + t
                continue
            t = clean(tm.group(3))
            if not t: continue
            if tm.group(2) and 'lasgo' in tm.group(2) and out and out[-1]['a'] == aid:
                out[-1]['t'] += ' ' + t; continue
            out.append({"s": "Läs", "a": aid, "h": head, "t": t})
    for k in arr(s, 'window.KORT'):
        out.append({"s": "Begreppskort", "h": k['f'], "t": (k['b'] + (' ' + k['c'] if k.get('c') else '')).strip()})
    for q in arr(s, 'window.Q'):
        out.append({"s": "Övningsfråga", "h": q['q'], "t": q['m']})
    return out
