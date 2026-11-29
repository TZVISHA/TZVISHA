// Renders cover.html + body.html to PDF and merges them (python/pypdf does the merge).
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
(async () => {
  const dir = __dirname;
  const out = process.argv[2] || path.join(dir, 'Kosher_Cruise_Manual_V012.pdf');
  const browser = await chromium.launch();
  const page = await browser.newPage();
  const ff = 'font-family: DejaVu Sans, sans-serif; font-size: 7.5pt; color: #5b6770;';
  await page.goto('file://' + path.join(dir, 'cover.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({ path: path.join(dir, 'cover.pdf'), format: 'A4', printBackground: true,
                   margin: { top: 0, bottom: 0, left: 0, right: 0 } });
  await page.goto('file://' + path.join(dir, 'body.html'));
  await page.evaluate(() => document.fonts.ready);
  await page.pdf({
    path: path.join(dir, 'body.pdf'), format: 'A4', printBackground: true,
    displayHeaderFooter: true,
    headerTemplate: `<div dir="rtl" style="${ff} width:100%; margin:0 17mm; display:flex; justify-content:space-between; border-bottom:0.5px solid #d9e0e4; padding-bottom:3px;">
       <span>ניהול כשרות באוניות קרוז · מדריך מקצועי</span><span dir="ltr" style="letter-spacing:1px; color:#1b766e;">KOSHER CRUISE OPERATIONS</span></div>`,
    footerTemplate: `<div dir="rtl" style="${ff} width:100%; margin:0 17mm; display:flex; justify-content:space-between;">
       <span>מהדורה 0.12 · טיוטת עבודה לאישור הרב האחראי</span><span>עמוד <span class="pageNumber"></span> מתוך <span class="totalPages"></span></span></div>`,
    margin: { top: '20mm', bottom: '17mm', left: '17mm', right: '17mm' },
  });
  await browser.close();
  console.log('rendered');
})();
