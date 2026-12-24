/* MOKKA HOUSE — интерактив. Демонстрационный проект LSK HOME PC. */
(function () {
  "use strict";
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  /* --- Шапка при прокрутке --- */
  var header = $(".site-header");
  var onScroll = function () { header.classList.toggle("is-scrolled", window.scrollY > 30); };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* --- Мобильное меню --- */
  var burger = $("#burgerBtn"), mobile = $("#mobileMenu");
  function closeMenu() {
    if (!mobile || mobile.hidden) return;
    mobile.classList.remove("is-open");
    burger.setAttribute("aria-expanded", "false");
    document.body.style.overflow = "";
    setTimeout(function () { mobile.hidden = true; }, 350);
  }
  if (burger && mobile) {
    burger.addEventListener("click", function () {
      if (!mobile.hidden) { closeMenu(); return; }
      mobile.hidden = false;
      requestAnimationFrame(function () { mobile.classList.add("is-open"); });
      burger.setAttribute("aria-expanded", "true");
      document.body.style.overflow = "hidden";
    });
    $$("a", mobile).forEach(function (a) { a.addEventListener("click", closeMenu); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeMenu(); });
  }

  /* --- Появление секций --- */
  var revealEls = $$(".reveal");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("in"); });
  }

  /* --- Фильтр меню --- */
  var tabs = $$(".menu-tab"), groups = $$(".menu-group");
  tabs.forEach(function (tab) {
    tab.addEventListener("click", function () {
      tabs.forEach(function (t) { t.classList.remove("is-active"); t.setAttribute("aria-selected", "false"); });
      tab.classList.add("is-active");
      tab.setAttribute("aria-selected", "true");
      var f = tab.dataset.filter;
      groups.forEach(function (g) {
        g.classList.toggle("is-hidden", f !== "all" && g.dataset.cat !== f);
      });
    });
  });

  /* --- Лайтбокс галереи --- */
  var lb = $("#lightbox"), lbImg = $("#lb-img"), lbCap = $("#lb-cap");
  function openLb(item) {
    if (!lb || !lbImg) return;
    lbImg.src = item.dataset.full || $("img", item).src;
    lbImg.alt = $("img", item).alt || "";
    lbCap.textContent = item.dataset.caption || "";
    lb.hidden = false;
    document.body.style.overflow = "hidden";
    $(".lb-close", lb).focus();
  }
  function closeLb() {
    if (!lb || lb.hidden) return;
    lb.hidden = true; lbImg.src = "";
    document.body.style.overflow = "";
  }
  $$(".g-item").forEach(function (item) {
    item.addEventListener("click", function () { openLb(item); });
  });
  if (lb) {
    $(".lb-close", lb).addEventListener("click", closeLb);
    lb.addEventListener("click", function (e) { if (e.target === lb) closeLb(); });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeLb(); });
  }

  /* --- Форма бронирования --- */
  var form = $("#booking-form"), success = $("#booking-success"), summary = $("#booking-summary");
  function setError(id, msg) {
    var span = $('.field-error[data-for="' + id + '"]');
    if (span) span.textContent = msg || "";
    var input = document.getElementById(id);
    if (input) input.closest(".field") && input.closest(".field").classList.toggle("invalid", !!msg);
  }
  if (form) {
    var dateInput = $("#b-date");
    if (dateInput) {
      var t = new Date(); t.setHours(0, 0, 0, 0);
      dateInput.min = t.toISOString().slice(0, 10);
    }
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var ok = true;
      var name = $("#b-name").value.trim();
      var phone = $("#b-phone").value.trim();
      var date = $("#b-date").value;
      var time = $("#b-time").value;
      var agree = $("#b-agree").checked;
      if (name.length < 2) { setError("b-name", "Укажите имя"); ok = false; } else setError("b-name");
      if (!/^[+()\d\s-]{7,20}$/.test(phone)) { setError("b-phone", "Укажите телефон"); ok = false; } else setError("b-phone");
      if (!date) { setError("b-date", "Выберите дату"); ok = false; } else setError("b-date");
      if (!time) { setError("b-time", "Выберите время"); ok = false; } else setError("b-time");
      if (!agree) { setError("b-agree", "Нужно согласие на обработку данных"); ok = false; } else setError("b-agree");
      if (!ok) return;
      var guests = $("#b-guests").value;
      var note = $("#b-note").value.trim();
      if (summary) {
        summary.textContent = name + ", ждём вас " + date.split("-").reverse().join(".") + " в " + time +
          ", гостей: " + guests + (note ? ". Пожелание: «" + note + "»." : ".");
      }
      form.hidden = true;
      if (success) { success.hidden = false; success.focus && success.focus(); }
    });
    var again = $("#booking-again");
    if (again) again.addEventListener("click", function () {
      form.reset(); form.hidden = false;
      if (success) success.hidden = true;
      $$(".field-error").forEach(function (s) { s.textContent = ""; });
      $$(".field.invalid").forEach(function (f) { f.classList.remove("invalid"); });
    });
  }

  /* --- Год в подвале --- */
  var yearEl = $("#year");
  if (yearEl) yearEl.textContent = String(new Date().getFullYear());
})();
