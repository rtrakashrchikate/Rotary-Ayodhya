// Renders every approved Marathi string in each candidate font via Chromium (HarfBuzz shaping).
// Usage: node tools/proof.js strings.json out.png
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const [,, strFile, out] = process.argv;
const strings = JSON.parse(fs.readFileSync(strFile, 'utf8'));
const fontDir = path.resolve(__dirname, '../fonts');
const faces = [
  ['Tiro Devanagari Marathi', 'tirodevanagarimarathi/TiroDevanagariMarathi-Regular.ttf'],
  ['Noto Serif Devanagari', 'notoserifdevanagari/NotoSerifDevanagari[wdth,wght].ttf'],
  ['Mukta', 'mukta/Mukta-Bold.ttf'],
];
const css = faces.map(([n, f]) => `@font-face{font-family:'${n}';src:url('file://${fontDir}/${f}')}`).join('\n');
const rows = strings.map(s => `<tr><td class=id>${s.id}</td>${faces.map(([n]) => `<td style="font-family:'${n}'" lang="mr">${s.text}</td>`).join('')}</tr>`).join('');
const html = `<html><head><style>${css} body{background:#120a06;color:#f3e3c0;margin:24px;font-size:30px}
td{padding:8px 16px;border-bottom:1px solid #3a2a1a;vertical-align:middle} th{font:16px sans-serif;color:#c9a35a;text-align:left;padding:8px 16px}
.id{font:13px monospace;color:#8a7a60}</style></head><body><table><tr><th>id</th>${faces.map(([n]) => `<th>${n}</th>`).join('')}</tr>${rows}</table></body></html>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1900, height: 400 } });
  await p.setContent(html); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: out, fullPage: true }); await b.close();
})();
