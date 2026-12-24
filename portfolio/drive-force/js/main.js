/* ============================================================
   DRIVE FORCE — interactive layer
   burger · reveal · services filter · price calculator · booking
   ============================================================ */
(function(){
'use strict';
var $=function(s,c){return (c||document).querySelector(s)};
var $$=function(s,c){return Array.prototype.slice.call((c||document).querySelectorAll(s))};

/* ---------- year ---------- */
var yearEl=$('#year'); if(yearEl) yearEl.textContent=new Date().getFullYear();

/* ---------- burger / mobile menu ---------- */
var burger=$('#burgerBtn'), menu=$('#mobileMenu');
if(burger&&menu){
  var openMenu=function(){
    menu.hidden=false;
    requestAnimationFrame(function(){requestAnimationFrame(function(){menu.classList.add('is-open')})});
    document.body.classList.add('no-scroll');
    burger.classList.add('is-open');
    burger.setAttribute('aria-expanded','true');
  };
  var closeMenu=function(){
    menu.classList.remove('is-open');
    document.body.classList.remove('no-scroll');
    burger.classList.remove('is-open');
    burger.setAttribute('aria-expanded','false');
    setTimeout(function(){if(!menu.classList.contains('is-open'))menu.hidden=true},320);
  };
  burger.addEventListener('click',function(){menu.classList.contains('is-open')?closeMenu():openMenu()});
  $$('a',menu).forEach(function(a){a.addEventListener('click',closeMenu)});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&menu.classList.contains('is-open'))closeMenu()});
  window.addEventListener('resize',function(){if(window.innerWidth>860&&menu.classList.contains('is-open'))closeMenu()});
}

/* ---------- scroll reveal ---------- */
var reveals=$$('.reveal');
if('IntersectionObserver' in window){
  var io=new IntersectionObserver(function(entries){
    entries.forEach(function(en){
      if(en.isIntersecting){en.target.classList.add('in-view');io.unobserve(en.target)}
    });
  },{threshold:.12,rootMargin:'0px 0px -6% 0px'});
  reveals.forEach(function(el){io.observe(el)});
}else{reveals.forEach(function(el){el.classList.add('in-view')})}

/* ---------- services filter ---------- */
var filterBtns=$$('.filter-btn'), cards=$$('.service-card');
filterBtns.forEach(function(btn){
  btn.addEventListener('click',function(){
    filterBtns.forEach(function(b){b.classList.toggle('is-active',b===btn)});
    var f=btn.dataset.filter;
    cards.forEach(function(card){
      card.classList.toggle('is-hidden',f!=='all'&&card.dataset.cat!==f);
    });
  });
});

/* ---------- calculator ---------- */
var calcBoxes=$$('.calc-item input[type="checkbox"]');
var outRange=$('#calcRange'), outTime=$('#calcTime'), outNote=$('#calcNote'), toBooking=$('#calcToBooking');
var fmt=function(n){return n.toLocaleString('ru-RU').replace(/,/g,' ')};
var recalc=function(){
  var sum=0,minutes=0,mult=1,names=[];
  calcBoxes.forEach(function(inp){
    if(!inp.checked)return;
    var p=parseFloat(inp.dataset.price||'0'),t=parseFloat(inp.dataset.time||'0');
    var m=parseFloat(inp.dataset.multiplier||'1');
    if(m>1){mult*=m}else{sum+=p;minutes+=t}
    var nm=$('.ci-name',inp.closest('.calc-item'));if(nm)names.push(nm.textContent.trim());
  });
  if(!names.length){
    outRange.textContent='от 0 ₽';outTime.textContent='—';
    outNote.textContent='Отметьте хотя бы одну позицию.';
    if(toBooking)toBooking.disabled=true;
    return {total:0,names:[]};
  }
  var base=sum*mult;
  var lo=Math.round(base*0.9/50)*50, hi=Math.round(base*1.15/50)*50;
  outRange.textContent='от '+fmt(lo)+' до '+fmt(hi)+' ₽';
  var h=Math.floor(minutes/60),mm=minutes%60;
  outTime.textContent=h?(mm?h+' ч '+mm+' мин':h+' ч'):mm+' мин';
  outNote.textContent=mult>1
    ?'С учётом коэффициентов. Итог фиксируется в заказ-наряде после диагностики.'
    :'Расчёт предварительный. Итог фиксируется в заказ-наряде после диагностики.';
  if(toBooking)toBooking.disabled=false;
  return {total:base,lo:lo,hi:hi,names:names};
};
calcBoxes.forEach(function(inp){inp.addEventListener('change',recalc)});
var calcState=recalc();

/* calculator → booking prefill */
if(toBooking){
  toBooking.addEventListener('click',function(){
    var st=recalc();
    if(!st.names.length)return;
    var note=$('#f-note');
    if(note){
      note.value='Из калькулятора: '+st.names.join(', ')+'. Предварительно '+fmt(st.lo)+'–'+fmt(st.hi)+' ₽.';
    }
    var bk=$('#booking');
    if(bk)bk.scrollIntoView({behavior:'smooth',block:'start'});
    setTimeout(function(){var n=$('#f-name');if(n)n.focus({preventScroll:true})},700);
  });
}

/* ---------- booking form ---------- */
var form=$('#bookingForm'), success=$('#bookingSuccess'), summary=$('#bookingSummary'), again=$('#bookingAgain');
var dateInput=$('#f-date');
if(dateInput){dateInput.min=new Date().toISOString().split('T')[0]}

var setError=function(id,msg){
  var slot=$('.field-error[data-for="'+id+'"]');
  if(slot)slot.textContent=msg||'';
};
var validators={
  'f-name':function(v){return v.trim().length>=2?'':'Укажите имя (минимум 2 символа)'},
  'f-phone':function(v){var d=v.replace(/\D/g,'');return d.length>=10&&d.length<=12?'':'Введите телефон в формате +7 (XXX) XXX-XX-XX'},
  'f-car':function(v){return v.trim()?'':'Укажите марку и модель автомобиля'},
  'f-service':function(v){return v?'':'Выберите услугу из списка'},
  'f-time':function(v){return v?'':'Выберите удобное время' },
  'f-date':function(v){
    if(!v)return 'Выберите дату визита';
    return v>=new Date().toISOString().split('T')[0]?'':'Дата не может быть в прошлом';
  }
};
Object.keys(validators).forEach(function(id){
  var el=document.getElementById(id);if(!el)return;
  var evt=(el.tagName==='SELECT'||el.type==='date')?'change':'input';
  el.addEventListener(evt,function(){setError(id,'')});
});
var agree=$('#f-agree');
if(agree)agree.addEventListener('change',function(){setError('f-agree','')});

if(form){
  form.addEventListener('submit',function(e){
    e.preventDefault();
    var ok=true,firstBad=null;
    Object.keys(validators).forEach(function(id){
      var el=document.getElementById(id);if(!el)return;
      var msg=validators[id](el.value);
      setError(id,msg);
      if(msg){ok=false;if(!firstBad)firstBad=el}
    });
    if(agree&&!agree.checked){setError('f-agree','Нужно согласие на обработку данных');ok=false;if(!firstBad)firstBad=agree}
    if(!ok){if(firstBad)firstBad.focus();return}
    if(summary){
      var d=new Date($('#f-date').value);
      var ds=d.toLocaleDateString('ru-RU',{day:'numeric',month:'long'});
      summary.textContent=$('#f-name').value.trim()+', '+$('#f-phone').value.trim()+' — «'+$('#f-service').value+'», '+ds+', '+$('#f-time').value+'. ';
    }
    form.hidden=true;
    if(success){success.hidden=false;success.scrollIntoView({behavior:'smooth',block:'center'})}
  });
}
if(again&&form&&success){
  again.addEventListener('click',function(){
    form.reset();
    $$('.field-error').forEach(function(s){s.textContent=''});
    success.hidden=true;form.hidden=false;
    var n=$('#f-name');if(n)n.focus();
  });
}
})();
