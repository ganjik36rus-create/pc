// ============================================================
// LSK HOME PC — лёгкий зимний снег (canvas, без библиотек)
// Плотность берётся из data-snow на <body>; отключается одним
// переключателем в js/config.js и prefers-reduced-motion.
// ============================================================
(function () {
  'use strict';
  var CFG = window.LSK_SEASON || { enabled: true };
  if (!CFG.enabled) return; // выключено — ничего не делаем, html остаётся чистым
  document.documentElement.classList.add('season-on');

  var body = document.body;
  var n = parseInt(body.getAttribute('data-snow') || '0', 10);
  if (!n) return;

  // уважение к настройке пользователя: без анимации вообще
  var mq = window.matchMedia('(prefers-reduced-motion: reduce)');
  if (mq.matches) return;

  // на узких экранах — вдвое меньше частиц, ради производительности
  var isMobile = Math.min(window.innerWidth, window.innerHeight) < 640;
  if (isMobile) n = Math.max(2, Math.floor(n / 2));

  var canvas = document.createElement('canvas');
  canvas.className = 'snow-canvas ny-only';
  canvas.setAttribute('aria-hidden', 'true');
  body.appendChild(canvas);

  var ctx = canvas.getContext('2d');
  var DPR = Math.min(window.devicePixelRatio || 1, 1.5);
  var W = 0, H = 0, flakes = [];

  function resize() {
    W = window.innerWidth; H = window.innerHeight;
    canvas.width = W * DPR; canvas.height = H * DPR;
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);
  }

  function makeFlake(top) {
    return {
      x: Math.random() * W,
      y: top ? -6 - Math.random() * 40 : Math.random() * H,
      r: 0.7 + Math.random() * 1.3,            // мелкие, без крупных
      vy: 10 + Math.random() * 26,             // px/с — неспешное падение
      vx: -4 + Math.random() * 8,
      sway: 0.4 + Math.random() * 1.1,         // лёгкое покачивание
      phase: Math.random() * Math.PI * 2,
      a: 0.35 + Math.random() * 0.4,           // полупрозрачные
      gold: Math.random() < 0.08               // редкие золотистые — зимний свет
    };
  }

  function init() {
    resize();
    flakes = [];
    for (var i = 0; i < n; i++) flakes.push(makeFlake(false));
  }

  var last = 0, raf = 0, running = true;
  function tick(t) {
    if (!running) return;
    var dt = last ? Math.min((t - last) / 1000, 0.05) : 0.016;
    last = t;
    ctx.clearRect(0, 0, W, H);
    for (var i = 0; i < flakes.length; i++) {
      var f = flakes[i];
      f.y += f.vy * dt;
      f.x += (f.vx + Math.sin(t / 900 + f.phase) * f.sway) * dt * 6;
      if (f.y > H + 8) { flakes[i] = makeFlake(true); continue; }
      if (f.x < -12) f.x = W + 10; else if (f.x > W + 12) f.x = -10;
      ctx.beginPath();
      ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2);
      ctx.fillStyle = f.gold
        ? 'rgba(216,164,98,' + f.a + ')'
        : 'rgba(235,240,248,' + f.a + ')';
      ctx.fill();
    }
    raf = requestAnimationFrame(tick);
  }

  document.addEventListener('visibilitychange', function () {
    if (document.hidden) { running = false; cancelAnimationFrame(raf); }
    else { running = true; last = 0; raf = requestAnimationFrame(tick); }
  });
  var rt;
  window.addEventListener('resize', function () {
    clearTimeout(rt);
    rt = setTimeout(function () {
      init();
    }, 200);
  });

  init();
  raf = requestAnimationFrame(tick);
})();
