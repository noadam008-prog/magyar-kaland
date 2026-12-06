// plays one Kaland episode by title; usage: node epall.js outdir "Title" prefix
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [out, title, pre] = process.argv.slice(2);
  const seed = fs.readFileSync(__dirname + '/seed.json', 'utf8');
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 } });
  await ctx.route('https://kmafqbicazphanusppij.supabase.co/**', r => r.abort());
  await ctx.addInitScript((S) => { if (!sessionStorage.getItem('s')) { localStorage.setItem('magyar-kaland-v1', S); sessionStorage.setItem('s', '1'); } }, seed);
  const p = await ctx.newPage();
  const errs = [];
  p.on('pageerror', e => errs.push(e.message.slice(0, 160)));
  await p.goto('http://localhost:8765/', { waitUntil: 'networkidle' }); await p.waitForTimeout(1500);
  const go = p.locator('[role=button][aria-label="Kezdjük!"]'); if (await go.count()) { await go.click(); await p.waitForTimeout(2000); }
  await p.locator(`[role=button][aria-label="${title}"]`).first().click({ timeout: 15000 }); await p.waitForTimeout(1500);
  let last = '', same = 0, result = 'STOPPED', i = 0;
  for (; i < 80; i++) {
    await p.waitForTimeout(Number(process.env.WAIT || 2500));
    const ids = await p.$$eval('[data-testid]', els => els.map(e => e.getAttribute('data-testid')));
    const cap = await p.evaluate(() => (document.body.innerText || '').slice(0, 300));
    if (i % 5 === 0) await p.screenshot({ path: `${out}/${pre}${String(i).padStart(2, '0')}.png` });
    if (ids.some(x => x.startsWith('item-')) || await p.locator('[role=button][aria-label="Öltöztesd fel!"]').count()) { result = 'DRESS'; await p.screenshot({ path: `${out}/${pre}end.png` }); break; }
    const key = cap + '|' + ids.join(',');
    if (key === last) { if (++same >= 14) { result = 'STUCK'; await p.screenshot({ path: `${out}/${pre}stuck.png` }); break; } } else { same = 0; last = key; }
    const drags = ids.filter(x => x.startsWith('mdrag-'));
    if (drags.length) {
      for (const d of drags) { const a = await p.locator(`[data-testid="${d}"]`).boundingBox().catch(() => null), t = await p.locator(`[data-testid="${d.replace('mdrag', 'mdrop')}"]`).first().boundingBox().catch(() => null); if (!a || !t) continue; await p.mouse.move(a.x + a.width / 2, a.y + a.height / 2); await p.mouse.down(); await p.mouse.move(t.x + t.width / 2, t.y + t.height / 2, { steps: 12 }); await p.mouse.up(); await p.waitForTimeout(900); }
      continue;
    }
    const ans = p.locator('[data-testid=answer]');
    if (await ans.count()) { const bb = await ans.first().boundingBox(); if (bb) await p.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); continue; }
    const dr = ids.find(x => x.startsWith('drag-'));
    if (dr) { const bb = await p.locator(`[data-testid="${dr}"]`).first().boundingBox(); if (bb) await p.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); }
  }
  console.log(`RESULT ${result} steps=${i} errors=${errs.length} | ${title}`);
  errs.slice(0, 3).forEach(e => console.log('  ERR ' + e));
  await b.close();
})().catch(e => { console.log('RESULT CRASH ' + e.message.slice(0, 200) + ' | ' + process.argv[3]); process.exit(0); });
