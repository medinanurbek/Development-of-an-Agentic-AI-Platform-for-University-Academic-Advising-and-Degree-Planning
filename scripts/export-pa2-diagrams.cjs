'use strict';
// Run after npm ci and Playwright Chromium setup. Only local, self-contained SVGs are rendered.
const { chromium } = require('playwright');
const fs = require('node:fs');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const dir = path.resolve(__dirname, '../diagrams/pa2');
(async () => {
  const browser = await chromium.launch({headless:true, executablePath:process.env.CHROMIUM_PATH || undefined});
  try {
    const page = await browser.newPage({deviceScaleFactor: 2});
    await page.route(/^https?:/, r=>r.abort());
    fs.mkdirSync(path.join(dir,'exports'),{recursive:true});
    for (const filename of fs.readdirSync(path.join(dir,'src')).filter(x=>x.endsWith('.svg')).sort()) {
      const src = path.join(dir,'src',filename);
      await page.goto(pathToFileURL(src).href);
      const size = await page.evaluate(async () => {
        await document.fonts.ready;
        const svg = document.querySelector('svg');
        if (!svg || document.querySelector('parsererror')) throw Error('Malformed SVG');
        const {width,height} = svg.viewBox.baseVal;
        for (const el of svg.querySelectorAll('text')) {
          const b=el.getBBox();
          if (b.x < 0 || b.y < 0 || b.x+b.width>width || b.y+b.height>height)
            throw Error('Text outside view: ' + el.textContent);
        }
        return {width,height};
      });
      await page.setViewportSize(size);
      await page.screenshot({path:path.join(dir,'exports',filename.replace(/\.svg$/,'.png'))});
      console.log(filename, size);
    }
  } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
