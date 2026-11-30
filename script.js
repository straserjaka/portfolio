/* Aktivna navigacija (IntersectionObserver) in spotlight, ki sledi miški. Brez odvisnosti. */
(function () {
  'use strict';

  /* navigacija */
  var links = [].slice.call(document.querySelectorAll('.nav__a'));
  if (links.length && 'IntersectionObserver' in window) {
    var byId = {};
    links.forEach(function (a) { byId[a.getAttribute('href').slice(1)] = a; });
    var sections = Object.keys(byId).map(function (id) { return document.getElementById(id); }).filter(Boolean);
    var current = null;
    var setActive = function (id) {
      if (id === current) return;
      current = id;
      links.forEach(function (a) {
        var on = a === byId[id];
        a.classList.toggle('is-active', on);
        if (on) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current');
      });
    };
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) setActive(en.target.id); });
    }, { rootMargin: '-35% 0px -60% 0px' });
    sections.forEach(function (s) { io.observe(s); });
    var atEdge = function () {
      var doc = document.documentElement;
      if (window.scrollY < 8) setActive(sections[0].id);
      else if (window.innerHeight + window.scrollY >= doc.scrollHeight - 4) setActive(sections[sections.length - 1].id);
    };
    window.addEventListener('scroll', atEdge, { passive: true });
    atEdge();
    if (!current) setActive(sections[0].id);
  }

  /* spotlight */
  var spot = document.querySelector('.spot');
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)');
  var calm = window.matchMedia('(prefers-reduced-motion: reduce)');
  if (spot && fine.matches && !calm.matches) {
    var x = 0, y = 0, queued = false;
    var paint = function () { queued = false; spot.style.transform = 'translate3d(' + x + 'px,' + y + 'px,0)'; };
    window.addEventListener('pointermove', function (ev) {
      if (ev.pointerType && ev.pointerType !== 'mouse') return;
      x = ev.clientX; y = ev.clientY;
      if (!spot.classList.contains('on')) spot.classList.add('on');
      if (!queued) { queued = true; requestAnimationFrame(paint); }
    }, { passive: true });
    document.documentElement.addEventListener('mouseleave', function () { spot.classList.remove('on'); });
  }
})();
