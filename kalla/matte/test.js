// Webbläsartest av Matte 5-sidan. Kör: python3 -m http.server 8765 i repots rot, sedan node test.js
const { chromium } = require('playwright');
const URL = (process.env.TEST_URL || 'http://127.0.0.1:8765/') + 'matte/';
let fails = 0, checks = 0;
const ok = (c, m) => { checks++; if (!c) { fails++; console.log('FAIL', m); } };
async function cur(page) {
  return page.evaluate(() => {
    const d = document.createElement('div'), t = document.getElementById('q-title').innerHTML;
    const q = window.Q.find(x => { d.innerHTML = x.q; return d.innerHTML === t; });
    return q ? {id: q.id, ty: q.ty, ans: q.ans, calc: q.calc, n: q.steps.length, show: q.show} : null;
  });
}
async function overflow(page, what) {
  const r = await page.evaluate(() => {
    const w = innerWidth;
    return [document.documentElement.scrollWidth - w, [...document.querySelectorAll('body *')].filter(e => e.offsetParent && !e.closest('#q-nav') && e.getBoundingClientRect().right > w + 1).slice(0, 2).map(e => e.className + ' ' + (e.textContent || '').slice(0, 50))];
  });
  ok(r[0] <= 0 && !r[1].length, 'överflöd ' + what + ' ' + JSON.stringify(r));
}
(async () => {
  const b = await chromium.launch();
  const page = await (await b.newContext({viewport: {width: 360, height: 760}})).newPage();
  const errs = [];
  page.on('pageerror', e => errs.push(e.message));
  page.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  await page.goto(URL); await page.evaluate(() => localStorage.clear()); await page.reload();
  const N = await page.evaluate(() => window.Q.length);
  ok(N === 130, '130 uppgifter, fick ' + N);
  ok(await page.locator('#calc-all').count() === 1 && await page.locator('#skip-solved').isChecked(), 'miniräknarval och hoppa-över-lösta finns');
  await overflow(page, 'start');

  // ---- hela banken i träningsläge: hälften rätt
  await page.click('label[for=len-all]'); await page.click('#btn-start');
  ok(await page.locator('#q-nav .qn').count() === N, 'alla frågor i provet');
  let right = 0, hintTested = 0, seen = new Set();
  for (let i = 0; i < N; i++) {
    const q = await cur(page);
    ok(q, 'frågan hittas ' + i);
    seen.add(q.id);
    const chip = await page.locator('#q-meta .calc').innerText();
    ok(chip === (q.calc ? 'Miniräknare tillåten' : 'Utan miniräknare'), 'miniräknarmärke ' + q.id + ': ' + chip);
    if (q.n >= 3 && hintTested < 6) {
      await page.click('#btn-step');
      ok(await page.locator('#q-hint li').count() === 1, 'ledtråd 1 ' + q.id);
      await page.click('#btn-step');
      ok(await page.locator('#q-hint li').count() === 2, 'ledtråd 2 ' + q.id);
      await overflow(page, 'ledtråd ' + q.id);
      hintTested++;
    }
    if (q.ty === 'num') {
      const good = i % 2 === 0;
      const val = good ? (q.show || String(q.ans).replace('.', ',').replace('-', '−')) : String(q.ans + 1);
      await page.fill('#ans-num', val); await page.click('#btn-reveal');
      const v = await page.locator('#q-facit .verdict').innerText();
      ok(v.includes(good ? 'Rätt svar' : 'Fel svar'), 'rättning ' + q.id + ' ' + val + ': ' + v);
      if (good) right++;
      ok(await page.locator('#q-facit .ans').count() === 1, 'svarsrad ' + q.id);
    } else { await page.fill('#ans-text', 'mitt svar'); await page.click('#btn-reveal'); }
    ok(await page.locator('#q-facit ol.steps li').count() === q.n, 'steg i facit ' + q.id);
    ok(await page.locator('#q-facit .askrow [data-help-open][data-qid="' + q.id + '"]').count() === 1, 'AI-knapp ' + q.id);
    ok(await page.locator('#q-hint').isHidden(), 'ledtråden göms när facit visas ' + q.id);
    await overflow(page, 'facit ' + q.id);
    await page.click('#btn-next');
  }
  ok(seen.size === N, 'alla olika');
  ok(await page.locator('#screen-result:not([hidden])').count() === 1, 'resultat');
  ok(await page.locator('#screen-result ol.steps').count() > 0, 'steg i genomgången');

  // ---- lösta uppgifter
  await page.click('#btn-settings');
  const sum = await page.locator('#solved-sum').innerText();
  ok(sum === 'Du har löst ' + right + ' av ' + N + ' uppgifter.', 'lösta: ' + sum + ' (väntat ' + right + ')');
  const allText = await page.locator('#len-all-text').innerText();
  ok(allText === 'Alla ' + (N - right) + ' frågor', 'kvar att lösa: ' + allText);
  await page.click('label[for=calc-no]');
  const noCalc = await page.evaluate(() => { const S = JSON.parse(localStorage.getItem('matte5-losta-v1')); return window.Q.filter(q => !q.calc && S.indexOf(q.id) === -1).length; });
  ok(await page.locator('#len-all-text').innerText() === 'Alla ' + noCalc + ' frågor', 'utan miniräknare och olösta: ' + noCalc);
  await page.click('label[for=len-all]'); await page.click('#btn-start');
  ok(await page.locator('#q-nav .qn').count() === noCalc, 'nytt prov utan lösta och utan miniräknare');
  const q1 = await cur(page);
  ok(!q1.calc, 'ingen miniräknaruppgift');
  await page.click('#btn-quit'); await page.click('#btn-quit').catch(() => {});
  await page.goto(URL);
  await page.click('#skip-solved');
  await page.click('label[for=calc-all]');
  ok(await page.locator('#len-all-text').innerText() === 'Alla ' + N + ' frågor', 'utan hoppa-över syns alla');
  await page.click('#solved-reset'); await page.click('#solved-reset');
  ok((await page.locator('#solved-sum').innerText()).startsWith('Uppgifter du löser'), 'glöm lösta');

  // ---- AI-hjälpen
  await page.click('label[for=len-10]'); await page.click('#btn-start');
  const qa = await cur(page);
  if (qa.ty === 'num') await page.fill('#ans-num', '1'); else await page.fill('#ans-text', 'x');
  await page.click('#btn-reveal');
  await page.click('#q-facit .askrow [data-help-open]');
  ok(await page.locator('#help-dlg[open]').count() === 1, 'hjälpen öppnas');
  ok(await page.locator('#help-ctx').isVisible(), 'uppgiften visas i hjälpen');
  await page.click('#help-chips .chip >> nth=0');
  ok((await page.locator('#help-log .help-a').first().innerText()).includes('Steg 1 av'), 'förklara steg 1');
  const ask = async (t, want) => {
    await page.fill('#help-q', t); await page.press('#help-q', 'Enter');
    const a = await page.locator('#help-log .help-a').first().innerText();
    ok(a.includes(want), 'hjälp "' + t + '" -> ' + a.slice(0, 90));
  };
  await ask('10 över 3', '= 120');
  await ask('8!/(2!·3!)', '= 3360');
  await ask('P(12,5)', '= 95 040');
  await ask('C(52,5)', '= 2 598 960');
  await ask('räkna 10^4 - 9^4', '= 3439');
  await ask('vad är lådprincipen', 'Lådprincipen');
  await ask('Får man ha miniräknare?', 'miniräknare');
  await ask('Vilken metod används?', '');
  await ask('skillnaden mellan permutation och kombination', 'Permutation');
  await overflow(page, 'hjälpen');
  await page.click('#help-close');
  ok(await page.locator('#help-dlg[open]').count() === 0, 'hjälpen stängs');

  // ---- hjälpen svarar på stegfrågor i alla uppgifter
  const miss = await page.evaluate(() => {
    const out = [];
    window.Q.forEach(q => {
      for (let i = 1; i < q.steps.length; i++) { const a = window.__mattehjalp.answer('Förklara steg ' + i, q.id); if (!a || a.h.indexOf('Steg ' + i) === -1) out.push(q.id + ':' + i); }
      if (!window.__mattehjalp.answer('Vilken metod används?', q.id)) out.push(q.id + ':metod');
    });
    return out;
  });
  ok(miss.length <= 6, 'stegförklaringar saknas: ' + miss.join(' '));
  const calcs = await page.evaluate(() => [['10 över 3', 120], ['5!', 120], ['12!/(2!*2!*2!)', 59875200], ['C(10, 3)', 120], ['1,5*2', 3], ['(3+4)*2', 14], ['2^3^1', 8], ['abc', null], ['steg 2', null]]
    .filter(([e, v]) => window.__mattehjalp.calc(e) !== v).map(x => x[0]));
  ok(!calcs.length, 'räknaren: ' + calcs);

  // ---- kort och läs fungerar fortfarande
  await page.goto(URL); await page.click('#go-kort'); await page.click('#k-start');
  ok(await page.locator('#k-card').isVisible(), 'begreppskort');
  await page.goto(URL); await page.click('#go-las');
  ok(await page.locator('#lc-list input').count() === 7, 'läs och checklista');
  await overflow(page, 'läs');
  ok(!errs.length, 'fel i konsolen: ' + errs.join(' | '));
  console.log(fails ? fails + ' FAIL av ' + checks : 'MATTE OK (' + checks + ' kontroller, ' + right + ' rätt rättade)');
  await b.close();
})();
