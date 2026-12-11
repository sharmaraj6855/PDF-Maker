import puppeteer from 'puppeteer';
import path from 'path';
import { pathToFileURL } from 'url';

const args = process.argv.slice(2);
if (args.length < 2) {
  console.error("Usage: node render_pdf.mjs <input.html> <output.pdf>");
  process.exit(1);
}

const inputHtml = path.resolve(args[0]);
const outputPdf = path.resolve(args[1]);

const isLandscape = args.includes('--landscape');

(async () => {
  const browser = await puppeteer.launch({
    headless: "new",
    args: ['--no-sandbox', '--disable-setuid-sandbox']
  });
  const page = await browser.newPage();
  await page.emulateMediaType('print');
  const fileUrl = pathToFileURL(inputHtml).href;
  await page.goto(fileUrl, { waitUntil: 'networkidle0', timeout: 120000 });
  await new Promise(r => setTimeout(r, 1000));
  
  await page.pdf({
    path: outputPdf,
    format: 'A4',
    landscape: isLandscape,
    printBackground: true,
    margin: { top: '0mm', bottom: '0mm', left: '0mm', right: '0mm' }
  });

  await browser.close();
  console.log(`Rendered PDF: ${outputPdf}`);
})();

