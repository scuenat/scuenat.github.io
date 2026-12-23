// LinkedIn image for "Better Thinkers, Not Faster Typists": one portrait picture, 1080 x 1350
// (written at twice that size). Run from this folder: node build.js. Colours from ../lib.js.
const path = require("path"), fs = require("fs");
const { chromium } = require("playwright");
const { C } = require("../lib");
const F = "file://" + path.resolve(__dirname, "../../_figstyle/fonts") + "/";
const face = (n, f, w) => `@font-face{font-family:"${n}";src:url("${F}${f}");font-weight:${w}}`;
const click = `<div class="b">Approve</div>`;
const html = `<!doctype html><html lang="en"><meta charset="utf-8"><style>
${face("I", "Inter-Medium.otf", 500)}${face("I", "Inter-SemiBold.otf", 600)}${face("S", "SourceSerif4-Semibold.ttf", 600)}
*{box-sizing:border-box;margin:0}
body{width:1080px;height:1350px;background:${C.deep};color:#fff;font-family:I;padding:84px 80px 68px;display:flex;flex-direction:column;justify-content:space-between}
h1{font:600 108px/1.04 S;letter-spacing:-.02em} h1 span{color:${C.amber}}
.g{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.b{height:88px;border-radius:14px;border:2px solid #34465f;color:#8396ad;font-weight:500;font-size:28px;display:flex;align-items:center;justify-content:center}
.q{grid-column:span 3;background:${C.amber};border-color:${C.amber};color:${C.deep};font-weight:600;font-size:38px}
footer{border-top:2px solid #34465f;padding-top:28px;display:flex;justify-content:space-between;align-items:end;font-size:29px;line-height:1.45;color:#c3cedb}
footer b{font:600 34px S;color:#fff}
</style><body><h1>Better thinkers,<br><span>not faster typists</span></h1>
<div class="g">${click.repeat(13)}<div class="b q">Wait. Do I understand this?</div>${click.repeat(4)}</div>
<footer><div>An essay by<br>Stéphane Cuenat and Shubham Mahale</div><b>AI, Honestly</b></footer></body></html>`;
(async () => {
  const h = path.join(__dirname, "image.html"); fs.writeFileSync(h, html);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  await p.goto("file://" + h); await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(__dirname, "image-en.png") });
  await b.close();
})();
