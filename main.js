/* ============================================================
   LSK HOME PC v2 — интерактив
   Мобильное меню · reveal-on-scroll · галерея+лайтбокс · форма
   ============================================================ */
(function () {
  'use strict';
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------- мобильное меню ---------- */
  var burger = document.querySelector('.burger');
  var nav = document.querySelector('.nav');
  if (burger && nav) {
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      burger.classList.toggle('open', open);
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) {
        nav.classList.remove('open');
        burger.classList.remove('open');
        burger.setAttribute('aria-expanded', 'false');
      }
    });
  }

  /* ---------- плавное появление блоков ---------- */
  var reveals = document.querySelectorAll('.reveal');
  if (reduce || !('IntersectionObserver' in window)) {
    reveals.forEach(function (el) { el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    reveals.forEach(function (el) { io.observe(el); });
  }

  /* ---------- лёгкий параллакс фотослоёв (только desktop и без reduce) ---------- */
  if (!reduce && window.innerWidth > 768 && 'IntersectionObserver' in window) {
    var layers = document.querySelectorAll('.photo-layer');
    if (layers.length) {
      var lastY = -1, raf = null;
      function move() {
        raf = null;
        var y = window.scrollY || 0;
        if (y === lastY) return;
        lastY = y;
        layers.forEach(function (l, i) {
          l.style.setProperty('--my', Math.min(28, 14 + y / 90) + '%');
        });
      }
      window.addEventListener('scroll', function () {
        if (!raf) raf = requestAnimationFrame(move);
      }, { passive: true });
    }
  }

  /* ---------- плавный уход при переходе на другую страницу ---------- */
  document.querySelectorAll('a[href$=".html"], a[href^="#"]').forEach(function (a) {
    a.addEventListener('click', function (e) {
      var href = a.getAttribute('href');
      if (!href || href.startsWith('http') || href.startsWith('tel:') ||
          href.startsWith('mailto:') || e.metaKey || e.ctrlKey) return;
      // для якорей на той же странице — не затемняем
      if (href.charAt(0) === '#') return;
      document.body.classList.add('page-leave');
    });
  });

  /* ---------- галерея с фильтрами и лайтбоксом ---------- */
  var shots = document.querySelectorAll('.shot');
  if (shots.length) {
    // подписи для фильтров
    var filters = document.querySelectorAll('.filter');
    filters.forEach(function (f) {
      f.addEventListener('click', function () {
        filters.forEach(function (x) { x.classList.toggle('on', x === f); });
        var cat = f.dataset.cat;
        shots.forEach(function (s) {
          s.classList.toggle('hide', cat !== 'all' && s.dataset.cat !== cat);
        });
      });
    });

    // лайтбокс
    var lb = document.getElementById('lb');
    if (lb) {
      var lbImg = lb.querySelector('img'), lbCap = lb.querySelector('.cap');
      shots.forEach(function (s) {
        s.addEventListener('click', function () {
          var img = s.querySelector('img');
          lbImg.src = img.src; lbImg.alt = img.alt;
          lbCap.textContent = (s.dataset.title || '') + (s.dataset.meta ? ' · ' + s.dataset.meta : '');
          lb.classList.add('open');
          document.body.style.overflow = 'hidden';
        });
      });
      function close() {
        lb.classList.remove('open');
        document.body.style.overflow = '';
      }
      lb.querySelector('.close').addEventListener('click', close);
      lb.addEventListener('click', function (e) { if (e.target === lb) close(); });
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && lb.classList.contains('open')) close();
      });
    }
  }

  /* ---------- форма заявки ---------- */
  var form = document.getElementById('lead-form');
  if (form) {
    var note = form.querySelector('.form-note');
    var API = 'https://lsk-home-pc-leads.ganjik36rus.workers.dev/api/lead';
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.classList.contains('sending')) return;
      form.classList.remove('sent', 'form-failed');
      var data = new FormData(form);
      var body = JSON.stringify({
        name: (data.get('name') || '').toString().trim(),
        phone: (data.get('phone') || '').toString().trim(),
        device: (data.get('device') || '').toString(),
        message: (data.get('message') || '').toString().trim(),
        page: location.pathname
      });
      form.classList.add('sending');
      fetch(API, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: body
      }).then(function (r) {
        if (!r.ok) throw new Error('http ' + r.status);
        form.classList.add('sent');
        note.textContent = 'Заявка отправлена! Мы свяжемся с вами в ближайшее время.';
        form.reset();
      }).catch(function () {
        // резервный канал: если API недоступен — открываем Telegram/звонок
        form.classList.add('form-failed');
        note.textContent = 'Не удалось отправить через сайт. Напишите нам в Telegram @lsk_pc или позвоните: +7 908 133-87-06';
      }).finally(function () { form.classList.remove('sending'); });
    });

    // простая проверка телефона на лету
    var phone = form.querySelector('input[name="phone"]');
    if (phone) {
      phone.addEventListener('input', function () {
        phone.setCustomValidity(phone.value && !/^[+\d][\d\s()+-]{5,}$/.test(phone.value)
          ? 'Укажите корректный номер телефона или канал связи' : '');
      });
    }
  }

  /* ---------- текущий год в футере ---------- */
  var yr = document.getElementById('year');
  if (yr) yr.textContent = new Date().getFullYear();
})();