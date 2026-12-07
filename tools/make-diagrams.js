#!/usr/bin/env node
// Render the diagrams for the site: each SVG in tools/diagrams (the masters,
// made by the Python scripts there) becomes assets/diagrams/<name>.webp for
// the light theme and <name>-dark.webp for the dark one, at twice their size.
//
// Usage (from the repository root): node tools/make-diagrams.js
// Needs Playwright (NODE_PATH=$(npm root -g) where it is installed globally)
// and Python 3 with Pillow (to save WebP).
//
// The dark versions are the light ones with their palette swapped, as the
// dark Four Possible World-Systems was made: ink and paper exchanged, the
// rules darker, the red, amber and green lighter, on the site's black.
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..');
const SRC = path.join(ROOT, 'tools', 'diagrams');
const OUT = path.join(ROOT, 'assets', 'diagrams');

// Each is also cut off above its closing paragraphs, as <name>-fig.webp
// and <name>-fig-dark.webp: the article sets the diagram alone, its
// paragraphs being in the text around it (the Diagrams page has them whole).
//
// the site's name for each diagram, and the SVG it is rendered from
const DIAGRAMS = {
  'typology-existential-risk': 'svg/typology-existential-risk.svg',
  'three-perspective-shifts': 'svg/three-perspective-shifts.svg',
  'anatomy-world-system': 'svg/anatomy-world-system.svg',
  'five-phases': 'svg/five-phases.svg',
  'four-worlds': 'four-worlds/svg/four-worlds-tinted.svg',
  'coupled-races': 'svg/coupled-races.svg',
  'transition-risk': 'svg/transition-risk.svg',
  'hypothesis-chain': 'svg/hypothesis-chain.svg',
  'fermi-two-solutions': 'svg/fermi-two-solutions.svg',
  'objections-replies': 'svg/objections-replies.svg'
};

const DARK = [
  [/#fff\b/gi, '#000000'], [/#ffffff/gi, '#000000'],
  [/#151515/g, '#f2f1ed'], [/#d6d6d1/g, '#3a3a37'],
  [/#c8402f/g, '#e8604d'], [/#d39222/g, '#e9ac3f'], [/#3a8f55/g, '#55b877'],
  // the tints behind the four worlds a little stronger on black
  [/opacity="0\.09"/g, 'opacity="0.16"']
];

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  const tmp = fs.mkdtempSync(path.join(require('os').tmpdir(), 'diagrams-'));
  for (const [name, file] of Object.entries(DIAGRAMS)) {
    const light = fs.readFileSync(path.join(SRC, file), 'utf8');
    const m = light.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
    const w = Math.round(+m[1]), h = Math.round(+m[2]);
    // the closing paragraphs: the last run of 17.5px lines (the scripts'
    // paragraph size); the figure ends a little below the text above them
    const texts = [...light.replace(/base64,[^)]*\)/g, '').matchAll(/<text[^>]*?y="([\d.]+)"[^>]*font-size="([\d.]+)"/g)].map(t => [+t[1], t[2]]);
    const prose = texts.filter(t => t[1] === '17.5').map(t => t[0]).sort((a, b) => a - b);
    let k = prose.length - 1;
    while (k > 0 && prose[k] - prose[k - 1] <= 50) k--;
    const figH = Math.round(Math.max(...texts.filter(t => t[1] !== '17.5' && t[0] < prose[k]).map(t => t[0])) + 34);
    let dark = light;
    DARK.forEach(([a, b]) => { dark = dark.replace(a, b); });
    for (const [suffix, svg] of [['', light], ['-dark', dark]]) {
      const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
      await page.setContent('<!DOCTYPE html><style>html,body{margin:0}svg{display:block;width:' + w + 'px;height:' + h + 'px}</style>' + svg);
      await page.evaluate(() => document.fonts.ready);
      await page.waitForTimeout(200);
      for (const [part, height] of [['', h], ['-fig', figH]]) {
        const png = path.join(tmp, name + part + suffix + '.png');
        await page.screenshot({ path: png, clip: { x: 0, y: 0, width: w, height: height } });
        const out = path.join(OUT, name + part + suffix + '.webp');
        execFileSync('python3', ['-I', '-c', 'import sys; from PIL import Image; Image.open(sys.argv[1]).convert("RGB").save(sys.argv[2], "WEBP", quality=88, method=6)', png, out]);
        console.log(path.relative(ROOT, out), w * 2 + '×' + height * 2);
      }
      await page.close();
    }
  }
  await browser.close();
  fs.rmSync(tmp, { recursive: true, force: true });
})();
