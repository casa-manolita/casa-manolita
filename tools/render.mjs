// Genera las piezas de crochet en PNG. Uso: node tools/render.mjs <carpeta-salida> [pieza…]
import { chromium } from 'playwright-core';
import { writeFileSync, mkdirSync } from 'node:fs';
const [out = 'tools/out', ...only] = process.argv.slice(2);
mkdirSync(out, { recursive: true });
const browser = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome' });
const page = await browser.newPage();
page.on('pageerror', e => console.error(e.message));
await page.goto(new URL('./crochet.html', import.meta.url).href);
for (const n of only.length ? only : await page.evaluate(() => Object.keys(jobs))) {
  const url = await page.evaluate(k => jobs[k]().toDataURL('image/png'), n);
  writeFileSync(`${out}/${n}.png`, Buffer.from(url.split(',')[1], 'base64'));
  console.log(n);
}
await browser.close();
