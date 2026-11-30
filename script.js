/* Diskretna mreža pik na canvasu in senca navigacije. Brez odvisnosti. */
(function () {
  'use strict';

  var header = document.querySelector('.top');
  function onScroll() { header && header.classList.toggle('is-scrolled', window.scrollY > 8); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  var canvas = document.getElementById('dots');
  if (!canvas || !canvas.getContext) return;
  var ctx = canvas.getContext('2d');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
  var SPACING = 30, RADIUS = 170;
  var w = 0, h = 0, dpr = 1, mx = -9999, my = -9999, raf = 0;
  var tx = -9999, ty = -9999;

  function resize() {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    w = window.innerWidth; h = window.innerHeight;
    canvas.width = Math.round(w * dpr); canvas.height = Math.round(h * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    draw();
  }

  function draw() {
    ctx.clearRect(0, 0, w, h);
    var r2 = RADIUS * RADIUS;
    for (var x = SPACING / 2; x < w; x += SPACING) {
      for (var y = SPACING / 2; y < h; y += SPACING) {
        var dx = x - mx, dy = y - my, d2 = dx * dx + dy * dy, t = 0;
        if (d2 < r2) { t = 1 - Math.sqrt(d2) / RADIUS; t = t * t; }
        // skoraj nevidno v mirovanju, ob miški zelene in večje
        ctx.fillStyle = t > 0.01 ? 'rgba(46,125,85,' + (0.07 + t * 0.5).toFixed(3) + ')' : 'rgba(20,40,29,0.07)';
        ctx.beginPath();
        ctx.arc(x, y, 1.2 + t * 2.2, 0, 6.2832);
        ctx.fill();
      }
    }
  }

  function loop() {
    // mehko sledenje miški
    mx += (tx - mx) * 0.18; my += (ty - my) * 0.18;
    draw();
    if (Math.abs(tx - mx) > 0.5 || Math.abs(ty - my) > 0.5) raf = requestAnimationFrame(loop);
    else raf = 0;
  }
  function kick() { if (!raf) raf = requestAnimationFrame(loop); }

  window.addEventListener('resize', resize);
  if (!reduce.matches) {
    window.addEventListener('pointermove', function (e) {
      if (e.pointerType === 'touch') return;
      if (mx < -999) { mx = e.clientX; my = e.clientY; }
      tx = e.clientX; ty = e.clientY; kick();
    }, { passive: true });
    document.addEventListener('mouseleave', function () { tx = ty = -9999; mx = my = -9999; draw(); });
  }
  resize();
})();
