// Bygger matte/index.html: mall.html + frågebanken (q.json) + AI-hjälpen (hjalp.js + glossary.json).
// Formler ($...$ och $$...$$) renderas till MathML i förväg med KaTeX, så sidan behöver inget matematikbibliotek.
// Kör: python3 gen_q.py && python3 hjalp_data.py && node build.js   (katex@0.16.11 måste vara installerat)
const fs = require('fs'), path = require('path');
const katex = require('katex');
const D = __dirname, ROOT = path.join(D, '..', '..');

let nMath = 0;
function mathml(tex, display) {
  const out = katex.renderToString(tex, {output: 'mathml', displayMode: display, strict: 'error', throwOnError: true});
  const m = out.match(/<math[^>]*>([\s\S]*?)<\/math>/);
  let inner = m[1].replace(/^<semantics>/, '').replace(/<annotation[\s\S]*?<\/annotation><\/semantics>$/, '');
  nMath++;
  return display ? '<span class="dm"><math display="block">' + inner + '</math></span>' : '<math>' + inner + '</math>';
}
function render(s) {
  if (typeof s !== 'string' || s.indexOf('$') === -1) return s;
  let out = s.replace(/\$\$([\s\S]+?)\$\$/g, (_, t) => '\u0000D' + mathml(t, true) + '\u0000');
  out = out.replace(/\$([^$\u0000]+?)\$([.,;:!?)]*)/g, (_, t, punct) => {
    const m = mathml(t, false);
    return punct ? '<span class="nb">' + m + punct + '</span>' : m;
  });
  out = out.replace(/\u0000D|\u0000/g, '');
  if (out.indexOf('$') !== -1) throw new Error('ensamt $ kvar i: ' + s.slice(0, 80));
  return out;
}

const Q = JSON.parse(fs.readFileSync(path.join(D, 'q.json'), 'utf8')).map(q => {
  const r = Object.assign({}, q);
  r.q = render(q.q);
  r.steps = q.steps.map(render);
  if (q.p) r.p = q.p.map(render);
  return r;
});
const G = JSON.parse(fs.readFileSync(path.join(D, 'glossary.json'), 'utf8')).map(e => Object.assign({}, e, {a: render(e.a)}));

const js = x => JSON.stringify(x).replace(/<\//g, '<\\/').replace(new RegExp('\\u2028', 'g'), '\\u2028').replace(new RegExp('\\u2029', 'g'), '\\u2029');
let page = fs.readFileSync(path.join(D, 'mall.html'), 'utf8');
const hj = fs.readFileSync(path.join(D, 'hjalp.js'), 'utf8').replace('/*__GLOSSARY__*/', () => js(G));
for (const [ph, val] of [['/*__Q__*/', js(Q)], ['/*__HJALP__*/', hj]]) {
  if (page.split(ph).length !== 2) throw new Error('platshållare ' + ph);
  page = page.replace(ph, () => val);
}
fs.writeFileSync(path.join(ROOT, 'matte', 'index.html'), page);

// startsidans ruta för Matte 5: antal frågor
const lp = path.join(ROOT, 'index.html');
let land = fs.readFileSync(lp, 'utf8');
const t0 = land.indexOf('class="tile t-m"'), t1 = land.indexOf('</a>', t0);
const tile = land.slice(t0, t1).replace(/\d+ frågor/, Q.length + ' frågor');
land = land.slice(0, t0) + tile + land.slice(t1);
fs.writeFileSync(lp, land);
console.log('matte/index.html', page.length, 'tecken,', Q.length, 'frågor,', nMath, 'formler');
