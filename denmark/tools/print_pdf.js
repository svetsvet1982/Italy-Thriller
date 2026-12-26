// Render HTML files to A4 PDFs with page numbers (used by build_pdf.py)
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  for (const h of process.argv.slice(2)) {
    await p.goto('file://' + h); await p.waitForLoadState('networkidle');
    await p.pdf({ path: h.replace(/\.html$/, '.pdf'), format: 'A4', printBackground: true, displayHeaderFooter: true,
      headerTemplate: '<span></span>',
      footerTemplate: '<div style="width:100%;text-align:center;font-size:8pt;color:#888"><span class="pageNumber"></span></div>',
      margin: { top: '16mm', bottom: '18mm', left: '17mm', right: '17mm' } });
    console.log('ok', h);
  }
  await b.close();
})();
