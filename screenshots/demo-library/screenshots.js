const { chromium, devices } = require('playwright');
const fs=require('fs'); const B=process.env.JF||'http://localhost:8096'; const O=process.env.OUT||'./shots/';
fs.mkdirSync(O,{recursive:true});
(async()=>{
  const tok=process.env.JF_TOKEN;
  const auth=`MediaBrowser Client="t", Device="t", DeviceId="d1", Version="1", Token="${tok}"`;
  const H={Authorization:auth};
  await fetch(B+'/System/Configuration/branding',{method:'POST',headers:{...H,'Content-Type':'application/json'},body:JSON.stringify({CustomCss:fs.readFileSync(process.env.CSS||'../../mycss_v12.css','utf8'),SplashscreenEnabled:true})});
  const items=(await (await fetch(B+'/Items?Recursive=true&IncludeItemTypes=Movie&SortBy=SortName',{headers:H})).json()).Items;
  const nl=items.find(i=>/^Glass Horizon/.test(i.Name)).Id; const sh=(await (await fetch(B+'/Items?Recursive=true&IncludeItemTypes=Series',{headers:H})).json()).Items.find(i=>i.Name==='The Cartographers').Id;
  const br=await chromium.launch();
  async function login(p){ await p.goto(B+'/web/#/login'); await p.waitForSelector('#txtManualName',{state:'attached'}); await p.waitForTimeout(2500);
    if (await p.locator('.btnManual').isVisible().catch(()=>false)) { await p.click('.btnManual'); await p.waitForTimeout(800); } }
  async function signin(p){ await p.fill('#txtManualName',process.env.JF_USER); await p.fill('#txtManualPassword',process.env.JF_PASS); await p.click('.manualLoginForm button[type=submit]'); await p.waitForTimeout(5000); }
  let ctx=await br.newContext({viewport:{width:1440,height:900},deviceScaleFactor:2}); let p=await ctx.newPage();
  await login(p); await p.waitForTimeout(4000); await p.mouse.move(5,5); await p.screenshot({path:O+'1-sign-in.png'});
  await signin(p); await p.mouse.move(5,5); await p.waitForTimeout(1500); await p.screenshot({path:O+'2-home.png'});
  await p.goto(B+'/web/#/details?id='+nl); await p.waitForTimeout(5000); await p.mouse.move(5,5); await p.screenshot({path:O+'3-details.png'}); await p.evaluate(()=>{const e=[...document.querySelectorAll('h2')].find(h=>/Cast/.test(h.textContent)); if(e) window.scrollTo(0, e.getBoundingClientRect().top+window.scrollY-450);}); await p.waitForTimeout(2000); await p.screenshot({path:O+'3b-cast.png'}); await p.goto(B+'/web/#/details?id='+sh); await p.waitForTimeout(5000); await p.mouse.move(5,5); await p.screenshot({path:O+'6-series.png'});
  await ctx.close();
  ctx=await br.newContext({...devices['iPhone 13']}); p=await ctx.newPage();
  await login(p); await signin(p);
  await p.goto(B+'/web/#/details?id='+nl); await p.waitForTimeout(5000); await p.screenshot({path:O+'4-details-phone.png'});
  await p.goto(B+'/web/#/home'); await p.waitForTimeout(3500);
  await p.click('button[aria-label="Open Menu"]'); await p.mouse.move(380,800); await p.waitForTimeout(1500); await p.screenshot({path:O+'5-menu-phone.png'});
  await br.close();})();
