
const puppeteer = require('puppeteer-core');
const EDGE = 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';
const BASE = 'http://127.0.0.1:8091/';
const pagesList = ['index.html','about.html','services.html','works.html','prices.html','contact.html'];
const viewports = [{n:'320',w:320,h:640},{n:'390',w:390,h:844},{n:'768',w:768,h:1024},{n:'1440',w:1440,h:900}];

(async () => {
  const browser = await puppeteer.launch({executablePath: EDGE, headless:'new'});
  let totalProblems = 0;
  for (const vp of viewports) {
    console.log(`\n===== ШИРИНА ${vp.n}px =====`);
    for (const pg of pagesList) {
      const page = await browser.newPage();
      await page.setViewport({width:vp.w, height:vp.h});
      const errs=[], failedReq=[], brokenImg=[];
      page.on('pageerror', e=>errs.push('JS: '+e.message.slice(0,80)));
      page.on('console', m=>{ if(m.type()==='error') errs.push('CONSOLE: '+m.text().slice(0,80)); });
      page.on('requestfailed', r=>failedReq.push(r.url().replace(BASE,'')));
      page.on('response', r=>{ if(r.status()>=400) failedReq.push(r.status()+' '+r.url().replace(BASE,'')); });
      await page.goto(BASE+pg, {waitUntil:'networkidle2', timeout:25000});
      const res = await page.evaluate(()=>({
        overflow: document.documentElement.scrollWidth - window.innerWidth,
        broken: [...document.images].filter(i=>i.complete && i.naturalWidth===0).map(i=>i.src.split('/').pop()),
        monoFont: document.fonts.check('16px "JetBrains Mono"'),
        h1: document.querySelectorAll('h1').length
      }));
      const probs = [];
      if(res.overflow>1) probs.push(`горизонт. скролл +${res.overflow}px`);
      if(res.broken.length) probs.push(`битые картинки: ${res.broken.slice(0,3).join(',')}`);
      errs.forEach(e=>probs.push(e)); failedReq.forEach(f=>probs.push('запрос упал: '+f));
      totalProblems += probs.length;
      console.log(`${pg.padEnd(14)} H1:${res.h1} mono:${res.monoFont?'✓':'✗'} overflow:${res.overflow>1?'⚠'+res.overflow:'ok'} ${probs.length? 'ПРОБЛЕМЫ: '+probs.slice(0,2).join(' | '):'чисто ✓'}`);
      await page.close();
    }
  }
  console.log(`\nИТОГО проблем за все проверки: ${totalProblems}`);
  await browser.close();
})();
