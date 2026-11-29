// node render.js            -> Kosher_Cruise_Manual_V1.0.pdf (screen) + Kosher_Cruise_Manual_V1.0_PRINT.pdf (3mm bleed + crop marks)
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const dir = __dirname;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  page.on('console', m => { if (m.type() === 'error') console.log('console:', m.text()); });
  page.on('pageerror', e => console.log('pageerror:', e.message));
  const OUT = process.env.MANUAL_OUT || 'manual';
  await page.goto('file://' + path.join(dir, OUT + '.html'));
  await page.waitForFunction(() => window.__done === true, null, { timeout: 120000 });
  const rep = await page.evaluate(() => window.__report);
  fs.writeFileSync(path.join(dir, OUT === 'manual' ? 'build_report.json' : OUT + '_report.json'), JSON.stringify(rep, null, 1));
  console.log('sheets:', rep.sheets, 'overflow:', JSON.stringify(rep.overflow));
  const only = process.argv[2];
  if (only !== 'print') {
    await page.pdf({ path: path.join(dir, OUT === 'manual' ? 'Kosher_Cruise_Manual_V1.0.pdf' : OUT + '.pdf'), width: '210mm', height: '297mm',
                     printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
  }
  if (only !== 'screen') {
    await page.addStyleTag({ content: '@page { size: 226mm 313mm; margin: 0; }' });
    await page.evaluate(() => {
      document.documentElement.classList.add('print');
      document.querySelectorAll('.sheet').forEach(s => s.insertAdjacentHTML('beforeend',
        '<i class="slug"></i><i class="crop tl"></i><i class="crop tr"></i><i class="crop bl"></i><i class="crop br"></i>'));
    });
    await page.pdf({ path: path.join(dir, OUT === 'manual' ? 'Kosher_Cruise_Manual_V1.0_PRINT.pdf' : OUT + '_PRINT.pdf'), width: '226mm', height: '313mm', preferCSSPageSize: true,
                     printBackground: true, margin: { top: 0, bottom: 0, left: 0, right: 0 } });
  }
  await browser.close();
})();
