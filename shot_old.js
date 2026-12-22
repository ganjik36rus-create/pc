const puppeteer = require('puppeteer-core');
const EDGE = 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
(async () => {
  const browser = await puppeteer.launch({executablePath: EDGE, headless:'new'});
  async function shot(w,h,name,url,fn){
    const page = await browser.newPage();
    await page.setViewport({width:w,height:h});
    await page.goto('http://localhost:8092/'+url,{waitUntil:'networkidle0',timeout:30000});
    if(fn) await fn(page);
    await page.screenshot({path:`_cmp/${name}.png`});
    console.log(name+' ok');
    await page.close();
  }
  await shot(1440,900,'old_desktop_top','index.html');
  await shot(1440,900,'old_desktop_bottom','index.html',async p=>{await p.evaluate(()=>window.scrollTo(0,document.body.scrollHeight));await new Promise(r=>setTimeout(r,1500));});
  await shot(390,844,'old_mobile_top','index.html');
  await browser.close();
})().catch(e=>{console.error(e.message);process.exit(1)});
