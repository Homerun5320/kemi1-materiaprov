# Källor för Matte 5-sidan

- `gen_q.py`: frågebanken (130 uppgifter, steg för steg-facit, miniräknare ja/nej) → `q.json`
- `hjalp_data.py`: begreppen till AI-hjälpen och metoderna i varje steg → `glossary.json`
- `verify.py`: räknar fram alla räknefacit genom uppräkning (brute force)
- `chk_steps.py`: kontrollerar alla likhetskedjor i stegen
- `mall.html`, `hjalp.js`: sidans mall och AI-hjälpen
- `build.js`: renderar formlerna med KaTeX och skriver `matte/index.html`
- `test.js`: webbläsartest (Playwright)

Bygg: `python3 gen_q.py && python3 hjalp_data.py && python3 verify.py && node build.js` (kräver `npm i katex@0.16.11`).

Glaslooken: `kalla/glas/apply.py` lägger `glas.css` sist i alla ämnessidor och i `mall.html`, och `glas-start.css` på startsidan. Kör den igen efter `make_mall.py`.
