// Renders manual.html (fixed A4 sheets) to PDF and reports any sheet whose content overflows.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const dir = __dirname;
  const out = process.argv[2] || path.join(dir, 'Kosher_Cruise_Manual_V012.pdf');
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.join(dir, 'manual.html'));
  await page.evaluate(() => document.fonts.ready);
  const over = await page.evaluate(() => [...document.querySelectorAll('.sheet')].map((s, i) => {
    const c = s.querySelector('.content'); if (!c) return null;
    return c.scrollHeight > c.clientHeight + 1 ? `${i + 1}: +${c.scrollHeight - c.clientHeight}px` : null;
  }).filter(Boolean));
  console.log('overflow:', JSON.stringify(over));
  await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
  await browser.close();
})();
