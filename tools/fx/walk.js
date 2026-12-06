// plays the first episode of chapter 1; usage: node walk.js outprefix [video]
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const out = process.argv[2] || 'a'; const video = process.argv[3];
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: video ? 1 : 1, ...(video ? { recordVideo: { dir: video, size: { width: 390, height: 844 } } } : {}) });
  await ctx.route('https://kmafqbicazphanusppij.supabase.co/**', r => r.abort());
  await ctx.addInitScript(() => { if (!sessionStorage.getItem('s')) { localStorage.setItem('magyar-kaland-v1', JSON.stringify({ name: 'Emma', lessons: {}, wardrobe: [], stickers: [], games: {} })); sessionStorage.setItem('s', '1'); } });
  const p = await ctx.newPage();
  p.on('pageerror', e => console.log('ERR', e.message.slice(0, 200)));
  await p.goto('http://localhost:8765/', { waitUntil: 'networkidle' }); await p.waitForTimeout(2000);
  await p.locator('[role=button][aria-label="Kezdjük!"]').click(); await p.waitForTimeout(2500);
  let labels = await p.$$eval('[role=button]', els => els.map(e => e.getAttribute('aria-label')));
  console.log(labels.slice(0, 30).join(' | '));
  await p.screenshot({ path: out + '_home.png' });
  const ep = p.locator('[role=button][aria-label*="Hol van a cica"]').first();
  if (await ep.count()) await ep.click(); 
  await p.waitForTimeout(1500);
  const N = Number(process.env.STEPS || 12);
  for (let i = 0; i < N; i++) {
    await p.waitForTimeout(Number(process.env.WAIT || 3500));
    await p.screenshot({ path: out + '_' + String(i).padStart(2, '0') + '.png' });
    const ids = await p.$$eval('[data-testid]', els => els.map(e => e.getAttribute('data-testid')));
    console.log(i, ids.filter(x => !/^m(drop|ark)/.test(x)).slice(0, 8).join(','));
    const drags = ids.filter(x => x.startsWith('mdrag-'));
    if (drags.length) { for (const dId of drags) { const a = await p.locator(`[data-testid="${dId}"]`).boundingBox(), t = await p.locator(`[data-testid="${dId.replace('mdrag', 'mdrop')}"]`).boundingBox(); if (!a || !t) continue; await p.mouse.move(a.x + a.width / 2, a.y + a.height / 2); await p.mouse.down(); await p.mouse.move(t.x + t.width / 2, t.y + t.height / 2, { steps: 14 }); await p.mouse.up(); await p.waitForTimeout(1000); } continue; }
    if (ids.some(x => x.startsWith('item-'))) break;
    const ans = p.locator('[data-testid=answer]');
    if (await ans.count()) { const bb = await ans.first().boundingBox(); if (bb) await p.mouse.click(bb.x + bb.width / 2, bb.y + bb.height / 2); }
  }
  await ctx.close(); await b.close();
})();
