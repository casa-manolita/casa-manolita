// Genera og.jpg, apple-touch-icon.png y el PNG base de favicon.ico
import { readFileSync } from 'node:fs';
import { chromium } from 'playwright-core';
const img = p => new URL(`../site/assets/img/${p}`, import.meta.url).pathname;
const browser = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--allow-file-access-from-files'] });
const shot = async (w, h, path, open, opt = {}) => { const p = await browser.newPage({ viewport: { width: w, height: h } }); await open(p); await p.waitForTimeout(400); await p.screenshot({ path, ...opt }); };
await shot(1200, 630, img('og.jpg'), p => p.goto(new URL('./og.html', import.meta.url).href), { type: 'jpeg', quality: 84 });
const icon = (bg, pad) => async p => { const svg = readFileSync(img('favicon.svg'), 'utf8'); await p.setContent(`<body style="margin:0;background:${bg};display:grid;place-items:center;height:100vh"><div style="width:${pad}">${svg}</div>`); };
await shot(180, 180, img('apple-touch-icon.png'), icon('#F3E9D8', '78%'));
await shot(32, 32, '/tmp/favicon-32.png', icon('transparent', '100%'), { omitBackground: true });
await browser.close();
