// Render every SVG in a folder to a 2x PNG with a transparent background (keeps the rounded corners clean in dark mode).
// Usage: NODE_PATH=$(npm root -g) node tools/render_png.js DIR
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const dir=process.argv[2];const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2});
for(const f of fs.readdirSync(dir).filter(f=>f.endsWith('.svg'))){const svg=fs.readFileSync(dir+'/'+f,'utf8');await p.setContent('<body style="margin:0;background:transparent">'+svg);
const el=await p.$('svg');await el.screenshot({path:dir+'/'+f.replace('.svg','.png'),omitBackground:true});}
await b.close();})();
