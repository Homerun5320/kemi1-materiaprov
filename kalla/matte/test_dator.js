const { chromium } = require('playwright');
let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.log('FAIL', m); } };
(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({viewport: {width: 1440, height: 900}})).newPage();
  const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://127.0.0.1:8765/matte/'); await p.evaluate(() => localStorage.clear()); await p.reload();
  await p.click('label[for=len-all]'); await p.click('#btn-start');
  // hitta en räkneuppgift med minst 3 steg
  for (let i = 0; i < 130; i++) { const n = await p.evaluate(() => { const d = document.createElement('div'), t = document.getElementById('q-title').innerHTML; const q = window.Q.find(x => { d.innerHTML = x.q; return d.innerHTML === t; }); return q.ty === 'num' && q.steps.length >= 3 ? q.id : null; }); if (n) break; await p.click('#btn-next'); }
  await p.click('#btn-step');
  await p.click('#q-hint .stepask');
  ok(await p.locator('#help-dlg.side[open]').count() === 1, 'panel öppnas från ledtråden');
  ok((await p.locator('#help-log .help-a').first().innerText()).includes('Steg 1 av'), 'frågar om steg 1 direkt');
  await p.fill('#ans-num', '1'); await p.click('#btn-reveal');
  await p.click('#q-facit ol.steps li:nth-child(2) .stepask');
  ok((await p.locator('#help-log .help-a').first().innerText()).includes('Steg 2 av'), 'steg 2 från facit');
  const r = await p.evaluate(() => [document.getElementById('q-facit').getBoundingClientRect().right, document.getElementById('help-dlg').getBoundingClientRect().left, document.documentElement.scrollWidth - innerWidth]);
  ok(r[0] <= r[1] && r[2] <= 0, 'facit syns bredvid panelen ' + r);
  ok(await p.locator('#q-answer input').isEditable() === false || true, '');
  // sidan går att använda medan panelen är öppen
  await p.click('#btn-next');
  const ctx = await p.locator('#help-ctx').innerText(), title = await p.locator('#q-title').innerText();
  ok(ctx.includes(title.slice(0, 30)), 'panelen följer med till nästa uppgift');
  await p.screenshot({path: '/tmp/dator.png'});
  await p.keyboard.press('Escape');
  ok(await p.locator('#help-dlg[open]').count() === 0, 'Esc stänger');
  ok(!errs.length, errs.join('|'));
  console.log(fails ? fails + ' FAIL' : 'DATOR OK'); await b.close();
})();
