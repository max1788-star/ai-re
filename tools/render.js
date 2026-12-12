// Render an infographic HTML file to a 1080x1350 PNG.
// Usage: node tools/render.js in.html out.png
const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const [input, output] = process.argv.slice(2);
  if (!input || !output) {
    console.error('usage: node tools/render.js in.html out.png');
    process.exit(1);
  }
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 } });
  await page.goto('file://' + path.resolve(input));
  await page.evaluate(() => document.fonts.ready);
  // Fail loudly if text spills past the canvas, so the Editor sees it.
  const overflow = await page.evaluate(() =>
    document.body.scrollWidth > 1080 || document.body.scrollHeight > 1350);
  await page.screenshot({ path: output, clip: { x: 0, y: 0, width: 1080, height: 1350 } });
  await browser.close();
  if (overflow) {
    console.error('WARNING: content overflows 1080x1350; shorten the text');
    process.exit(2);
  }
  console.log('rendered', output);
})();
