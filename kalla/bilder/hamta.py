# Körs av GitHub Actions: hämtar fria bilder från Wikimedia Commons till bilder/ med licensinfo.
import json, urllib.request, urllib.parse, re, os, html
UA = {'User-Agent': 'kemi1-materiaprov-studiesida/1.0 (https://github.com/Homerun5320/kemi1-materiaprov)'}
OK = re.compile(r'^(public domain|pd\b|cc0|cc by(-sa)? [0-9.]+)', re.I)
def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
lista = json.load(open('kalla/bilder/lista.json'))
os.makedirs('bilder', exist_ok=True)
out, log = [], []
strip = lambda s: html.unescape(re.sub(r'<[^>]+>', '', s or '')).strip()
for b in lista:
    for t in b['cand']:
        q = 'https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({'action':'query','format':'json','prop':'imageinfo','iiprop':'url|extmetadata|mime','iiurlwidth':'1100','titles':'File:'+t})
        pages = json.loads(get(q))['query']['pages']
        p = next(iter(pages.values()))
        if 'imageinfo' not in p: log.append(f'{b["slug"]}: saknas {t}'); continue
        ii = p['imageinfo'][0]; md = ii.get('extmetadata', {})
        lic = strip(md.get('LicenseShortName', {}).get('value'))
        if not OK.match(lic): log.append(f'{b["slug"]}: fel licens {lic} {t}'); continue
        data = get(ii.get('thumburl') or ii['url'])
        fn = 'bilder/' + b['slug'] + '.jpg'
        open(fn, 'wb').write(data)
        out.append({'slug': b['slug'], 'sec': b['sec'], 'file': fn, 'title': t, 'license': lic,
                    'licenseUrl': strip(md.get('LicenseUrl', {}).get('value')),
                    'artist': strip(md.get('Artist', {}).get('value'))[:160],
                    'date': strip(md.get('DateTimeOriginal', {}).get('value'))[:60],
                    'desc': strip(md.get('ImageDescription', {}).get('value'))[:300],
                    'page': ii['descriptionurl'], 'w': ii.get('thumbwidth'), 'h': ii.get('thumbheight'), 'bytes': len(data)})
        log.append(f'{b["slug"]}: OK {t} ({lic}, {len(data)//1024} kB)')
        break
json.dump(out, open('bilder/bilder.json', 'w'), ensure_ascii=False, indent=1)
open('bilder/logg.txt', 'w').write('\n'.join(log) + '\n')
print('\n'.join(log))
