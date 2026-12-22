// LSK HOME PC — interactions
(function(){
  'use strict';

  /* ---- Burger menu ---- */
  var burger=document.getElementById('burger');
  var nav=document.getElementById('nav');
  if(burger&&nav){
    function closeNav(){
      nav.classList.remove('open');burger.classList.remove('open');
      burger.setAttribute('aria-expanded','false');
    }
    burger.addEventListener('click',function(){
      var open=nav.classList.toggle('open');
      burger.classList.toggle('open',open);
      burger.setAttribute('aria-expanded',open?'true':'false');
    });
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&nav.classList.contains('open'))closeNav();});
    nav.querySelectorAll('a').forEach(function(a){
      a.addEventListener('click',closeNav);
    });
  }

  /* ---- Reveal on scroll ---- */
  var revealEls=document.querySelectorAll('.reveal');
  var io=null;
  if('IntersectionObserver' in window){
    io=new IntersectionObserver(function(entries){
      entries.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target);} });
    },{threshold:.12,rootMargin:'0px 0px -40px 0px'});
    revealEls.forEach(function(el){io.observe(el);});
  } else {
    revealEls.forEach(function(el){el.classList.add('in');});
  }

  /* ---- Gallery filters (works.html) ---- */
  var filters=document.getElementById('filters');
  var shots=document.querySelectorAll('#gallery .shot');
  if(filters&&shots.length){
    filters.addEventListener('click',function(e){
      var btn=e.target.closest('.filter'); if(!btn)return;
      filters.querySelectorAll('.filter').forEach(function(f){f.classList.remove('on');});
      btn.classList.add('on');
      var f=btn.getAttribute('data-f');
      shots.forEach(function(s){
        s.classList.toggle('hide', f!=='all' && s.getAttribute('data-cat')!==f);
      });
    });
  }

  /* ---- Lightbox ---- */
  var lb=document.createElement('div'); lb.className='lb'; lb.id='lb';
  lb.innerHTML='<button class="close" aria-label="Закрыть">&times;</button><img alt=""><div class="cap"></div>';
  document.body.appendChild(lb);
  var lbImg=lb.querySelector('img'), lbCap=lb.querySelector('.cap');
  function openLb(src,cap){ lbImg.src=src; lbCap.textContent=cap||''; lb.classList.add('open'); document.body.style.overflow='hidden'; }
  function closeLb(){ lb.classList.remove('open'); document.body.style.overflow=''; }
  lb.addEventListener('click',function(e){ if(e.target===lb||e.target.classList.contains('close'))closeLb(); });
  document.addEventListener('keydown',function(e){ if(e.key==='Escape')closeLb(); });
  document.querySelectorAll('.shot').forEach(function(s){
    s.addEventListener('click',function(ev){ ev.preventDefault(); openLb(s.getAttribute('href'), s.getAttribute('data-cap')); });
  });

  /* ---- Index preview gallery ---- */
  var preview=document.getElementById('preview');
  if(preview){
    var pool=[
      'assets/works/04-sborka-rgb.jpg','assets/works/05-proekt-belyj-korpuss.jpg',
      'assets/works/08-proekt-rgb.jpg','assets/works/12-vnutri-sborki.jpg',
      'assets/works/17-termopasta-macro.jpg','assets/works/23-remont-videokarty.jpg',
      'assets/works/26-sistema-okhlazhdeniya.jpg','assets/works/10-kontrol-temperatury.jpg'
    ];
    pool.forEach(function(src){
      var a=document.createElement('a'); a.className='shot reveal'; a.href=src;
      a.setAttribute('data-cap','Пример работы');
      a.innerHTML='<img src="'+src+'" alt="Пример работы" loading="lazy"><div class="cap"><b>LSK HOME PC</b><span>Работа</span></div>';
      a.addEventListener('click',function(ev){ev.preventDefault();openLb(src,'Пример работы');});
      preview.appendChild(a);
      if(io){ io.observe(a); } else { a.classList.add('in'); }
    });
  }

  /* ---- Форма → Telegram через Cloudflare Worker ---- */
  var LEAD_API='https://lsk-home-pc-leads.ganjik36rus.workers.dev/api/lead'; // Production worker (деплой 22.12.2026)
  var form=document.getElementById('leadForm');
  if(form){
    form.addEventListener('submit',function(e){
      e.preventDefault();
      var name=form.querySelector('[name=name]'), phone=form.querySelector('[name=phone]');
      var taskSel=form.querySelector('[name=task]'), msgEl=form.querySelector('[name=msg]');
      var consent=form.querySelector('[name=consent]');
      var btn=form.querySelector('button[type=submit]');
      var ok=true;
      if(!name.value.trim()){name.style.borderColor='var(--color-danger)';ok=false;}else{name.style.borderColor='';}
      if(!phone.value.trim()){phone.style.borderColor='var(--color-danger)';ok=false;}else{phone.style.borderColor='';}
      if(!consent.checked){ok=false;consent.parentElement.style.color='var(--color-danger)';}else{consent.parentElement.style.color='';}
      if(!ok)return;
      form.classList.remove('sent','failed');
      var s=form.querySelector('.success'), oldSuccess=s?s.innerHTML:'';
      btn.disabled=true; var oldText=btn.textContent; btn.textContent='Отправка...';
      fetch(LEAD_API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({
        name:name.value.trim(), phone:phone.value.trim(),
        task:taskSel?taskSel.value:'', msg:msgEl?msgEl.value.trim():'',
        website:(form.querySelector('[name=website]')||{value:''}).value,
        page:location.pathname
      })})
      .then(function(r){return r.json().catch(function(){return {ok:false,error:'Ошибка сервера ('+r.status+')'};});})
      .then(function(j){
        btn.disabled=false;btn.textContent=oldText;
        if(j&&j.ok){ form.classList.add('sent'); return; }
        fail(j&&j.error?j.error:'попробуйте ещё раз');
      })
      .catch(function(){ fail('нет связи с сервером'); });
      function fail(reason){
        form.classList.remove('sent');form.classList.add('failed');
        if(s) s.innerHTML='Заявка не ушла ('+reason+').<br>Позвоните: <a href="tel:+79081338706">+7 908 133-87-06</a> или напишите в <a href="https://wa.me/79081338706" target="_blank" rel="noopener">WhatsApp</a>';
      }
    });
  }
})();
