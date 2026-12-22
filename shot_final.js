const puppeteer = require('puppeteer-core');
const EDGE = 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
const URL = 'http://localhost:8091/';
(async () => {
  const browser = await puppeteer.launch({executablePath: EDGE, headless:'new'});
  async function shot(w,h,name,url,fn){
    const page = await browser.newPage();
    await page.setViewport({width:w,height:h});
    await page.goto(URL+url,{waitUntil:'networkidle0',timeout:30000});
    if(fn) await fn(page);
    await page.screenshot({path:`${name}.png`});
    // проверка горизонтального скролла
    const overflow = await page.evaluate(()=>document.documentElement.scrollWidth - document.documentElement.clientWidth);
    console.log(`${name}: ${w}x${h} overflow=${overflow}px`);
    await page.close();
  }
  async function menuOpen(page){ await page.click('#burger'); await new Promise(r=>setTimeout(r,800)); }
  async function bottom(page){ await page.evaluate(()=>window.scrollTo(0,document.body.scrollHeight)); await new Promise(r=>setTimeout(r,1200)); }

  await shot(1440,900,'final_desktop_top','index.html');
  await shot(1440,900,'final_desktop_bottom','index.html',bottom);
  await shot(390,844,'final_mobile_closed','index.html');
  await shot(390,844,'final_mobile_menu_open','index.html',menuOpen);
  await shot(390,844,'final_mobile_bottom','index.html',async p=>{await menuOpen(p);await bottom(p);});
  await shot(320,640,'final_mobile_320','index.html');
  await shot(768,1024,'final_tablet_services','services.html');
  await shot(1440,900,'final_desktop_services','services.html',bottom);
  await browser.close();
})().catch(e=>{console.error(e.message);process.exit(1)});
