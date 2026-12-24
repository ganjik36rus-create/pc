/* ============ FLORE ATELIER — интерактив (демо) ============ */
"use strict";
const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)];
const fmt=n=>n.toLocaleString("ru-RU");
const CAT_LABEL={bouquet:"Букет",pink:"Пудровые тона",solo:"Сольная композиция"};
const LS_KEY="flore_cart_v1";

/* --- товары из разметки каталога --- */
const PRODUCTS={};
$$(".product-card").forEach(card=>{
  PRODUCTS[card.dataset.id]={id:card.dataset.id,name:card.dataset.name,price:+card.dataset.price,img:card.dataset.img,cat:card.dataset.cat};
});

/* --- корзина --- */
let cart=loadCart();
function loadCart(){try{const d=JSON.parse(localStorage.getItem(LS_KEY));return d&&typeof d==="object"?d:{}}catch(e){return{}}}
function saveCart(){try{localStorage.setItem(LS_KEY,JSON.stringify(cart))}catch(e){}}
function cartCount(){return Object.values(cart).reduce((s,q)=>s+q,0)}
function cartSum(){return Object.entries(cart).reduce((s,[id,q])=>s+(PRODUCTS[id]?PRODUCTS[id].price*q:0),0)}
function addToCart(id,qty=1){if(!PRODUCTS[id])return;cart[id]=(cart[id]||0)+qty;if(cart[id]>99)cart[id]=99;saveCart();renderCart(true)}
function setQty(id,q){q=Math.max(0,Math.min(99,q));if(q===0)delete cart[id];else cart[id]=q;saveCart();renderCart()}
function clearCart(){cart={};saveCart();renderCart()}

const cartList=$("#cartList"),cartEmpty=$("#cartEmpty"),cartSumEl=$("#cartSum"),cartCountEl=$("#cartCount"),toCheckoutBtn=$("#toCheckout");
function renderCart(bump){
  if(!cartList)return;
  cartList.innerHTML="";
  Object.entries(cart).forEach(([id,q])=>{
    const p=PRODUCTS[id];if(!p)return;
    const li=document.createElement("li");li.className="cart-item";
    const img=document.createElement("img");img.src=p.img;img.alt=p.name;img.width=64;img.height=78;
    const info=document.createElement("div");
    const nm=document.createElement("p");nm.className="ci-name";nm.textContent=p.name;
    const pr=document.createElement("p");pr.className="ci-price";pr.textContent=fmt(p.price)+" ₽ × "+q+" = "+fmt(p.price*q)+" ₽";
    info.append(nm,pr);
    const side=document.createElement("div");side.className="ci-side";
    const qtyBox=document.createElement("span");qtyBox.className="ci-qty";
    const minus=document.createElement("button");minus.type="button";minus.textContent="−";minus.setAttribute("aria-label","Меньше: "+p.name);
    const out=document.createElement("output");out.textContent=q;
    const plus=document.createElement("button");plus.type="button";plus.textContent="+";plus.setAttribute("aria-label","Больше: "+p.name);
    minus.addEventListener("click",()=>setQty(id,q-1));
    plus.addEventListener("click",()=>setQty(id,q+1));
    qtyBox.append(minus,out,plus);
    const rm=document.createElement("button");rm.type="button";rm.className="ci-remove";rm.textContent="Убрать";
    rm.addEventListener("click",()=>setQty(id,0));
    side.append(qtyBox,rm);
    li.append(img,info,side);cartList.append(li);
  });
  const n=cartCount(),sum=cartSum();
  cartEmpty.hidden=n>0;
  cartSumEl.textContent=fmt(sum)+" ₽";
  cartCountEl.textContent=n;
  toCheckoutBtn.disabled=n===0;
  if(bump&&n>0){cartCountEl.classList.remove("is-bump");void cartCountEl.offsetWidth;cartCountEl.classList.add("is-bump")}
}


/* --- модалка товара --- */
const modal=$("#productModal"),pmImg=$("#pmImg"),pmCat=$("#pmCat"),pmTitle=$("#pmTitle"),pmDesc=$("#pmDesc"),pmQty=$("#pmQty"),pmSum=$("#pmSum");
let pmCurrent=null,pmQtyVal=1,lastFocus=null;
function openModal(id){
  const p=PRODUCTS[id];if(!p)return;
  pmCurrent=p;pmQtyVal=1;lastFocus=document.activeElement;
  pmImg.src=p.img;pmImg.alt=p.name;
  pmCat.textContent=CAT_LABEL[p.cat]||"";pmTitle.textContent=p.name;pmDesc.textContent=PRODUCTS[id].desc||"";
  updateModal();
  modal.hidden=false;document.body.classList.add("no-scroll");
  $(".modal-x",modal).focus();
}
function closeModal(){modal.hidden=true;document.body.classList.remove("no-scroll");if(lastFocus)lastFocus.focus()}
function updateModal(){pmQty.textContent=pmQtyVal;pmSum.textContent=fmt(pmCurrent.price*pmQtyVal)}
$$(".product-card").forEach(card=>{
  card.addEventListener("click",e=>{if(e.target.closest("[data-add]"))return;openModal(card.dataset.id)});
  const addBtn=$("[data-add]",card);
  if(addBtn)addBtn.addEventListener("click",e=>{e.stopPropagation();addToCart(card.dataset.id,1)});
});
$$("[data-step]",modal).forEach(b=>b.addEventListener("click",()=>{pmQtyVal=Math.max(1,Math.min(20,pmQtyVal+ +b.dataset.step));updateModal()}));
$("#pmAdd").addEventListener("click",()=>{if(pmCurrent){addToCart(pmCurrent.id,pmQtyVal);closeModal();openDrawer()}});
modal.addEventListener("click",e=>{if(e.target.closest("[data-close-modal]"))closeModal()});

/* --- шторка корзины --- */
const drawer=$("#cartDrawer");
const steps={cart:$('[data-step-view="cart"]'),form:$("#checkoutForm"),done:$('[data-step-view="done"]')};
function showStep(name){Object.entries(steps).forEach(([k,el])=>{if(el)el.hidden=k!==name})}
function openDrawer(){renderCart();showStep("cart");drawer.hidden=false;document.body.classList.add("no-scroll")}
function closeDrawer(){drawer.hidden=true;document.body.classList.remove("no-scroll")}
$("#cartBtn").addEventListener("click",openDrawer);
drawer.addEventListener("click",e=>{if(e.target.closest("[data-close-cart]"))closeDrawer()});
toCheckoutBtn.addEventListener("click",()=>{if(cartCount()>0)showStep("form")});
$("[data-back-cart]").addEventListener("click",()=>showStep("cart"));

/* --- форма заказа --- */
const form=$("#checkoutForm"),formErr=$("#formErr");
form.phone.addEventListener("input",()=>{
  let d=form.phone.value.replace(/\D/g,"");
  if(d[0]==="8")d="7"+d.slice(1);
  if(d[0]!=="7")d="7"+d;
  d=d.slice(0,11);
  let out="+7";
  if(d.length>1)out+=" ("+d.slice(1,4);
  if(d.length>=5)out+=") "+d.slice(4,7);
  if(d.length>=8)out+="-"+d.slice(7,9);
  if(d.length>=10)out+="-"+d.slice(9,11);
  form.phone.value=out;
});
form.addEventListener("submit",e=>{
  e.preventDefault();
  const name=form.name.value.trim(),phoneDigits=form.phone.value.replace(/\D/g,"");
  let err="";
  if(name.length<2)err="Напишите имя — как к вам обращаться?";
  else if(phoneDigits.length<11)err="Проверьте номер телефона: нужно 11 цифр.";
  if(err){formErr.textContent=err;formErr.hidden=false;return}
  formErr.hidden=true;
  clearCart();
  showStep("done");
  form.reset();
});

/* --- фильтр каталога --- */
$$(".filter-btn").forEach(btn=>btn.addEventListener("click",()=>{
  $$(".filter-btn").forEach(b=>b.classList.toggle("is-active",b===btn));
  const f=btn.dataset.filter;
  $$(".product-card").forEach(card=>{card.hidden=f!=="all"&&card.dataset.cat!==f});
}));

/* --- шапка, меню, анимации --- */
const header=$("#header"),burger=$("#burgerBtn"),mobileMenu=$("#mobileMenu");
addEventListener("scroll",()=>header.classList.toggle("is-stuck",scrollY>8),{passive:true});
burger.addEventListener("click",()=>{
  const open=mobileMenu.classList.toggle("is-open");
  burger.setAttribute("aria-expanded",open);
  burger.classList.toggle("is-active",open);
});
$$("#mobileMenu a").forEach(a=>a.addEventListener("click",()=>{mobileMenu.classList.remove("is-open");burger.classList.remove("is-active");burger.setAttribute("aria-expanded","false")}));

const io=("IntersectionObserver"in window)?new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add("in-view");io.unobserve(en.target)}}),{threshold:.12,rootMargin:"0px 0px -40px"}):null;
$$(".reveal").forEach(el=>io?io.observe(el):el.classList.add("in-view"));

addEventListener("keydown",e=>{if(e.key==="Escape"){if(!modal.hidden)closeModal();else if(!drawer.hidden)closeDrawer();else if(mobileMenu.classList.contains("is-open"))burger.click()}});

const yearEl=$("#year");if(yearEl)yearEl.textContent=new Date().getFullYear();
renderCart();
