(function () {
  'use strict';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };

  function done() { document.body.classList.add('loaded'); }
  window.addEventListener('load', done);
  setTimeout(done, 2500); // safety: never block the page

  var y = $('#year'); if (y) y.textContent = new Date().getFullYear();

  // header + back to top
  var header = $('.header'), top = $('#totop');
  function onScroll() {
    var s = window.scrollY > 40;
    if (header) header.classList.toggle('scrolled', s);
    if (top) top.classList.toggle('show', window.scrollY > 600);
  }
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  if (top) top.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });

  // mobile menu
  var burger = $('#burger'), nav = $('#nav');
  function setMenu(open) {
    if (!burger || !nav) return;
    burger.classList.toggle('open', open); nav.classList.toggle('open', open);
    burger.setAttribute('aria-expanded', String(open));
    burger.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    document.body.style.overflow = open ? 'hidden' : '';
  }
  if (burger) burger.addEventListener('click', function () { setMenu(!nav.classList.contains('open')); });
  $$('#nav a').forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });
  window.addEventListener('resize', function () { if (window.innerWidth > 960) setMenu(false); });

  // reveal on scroll
  var reveals = $$('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (ents) {
      ents.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    reveals.forEach(function (el) { io.observe(el); });
  } else reveals.forEach(function (el) { el.classList.add('in'); });

  // counters
  function count(el) {
    var to = parseInt(el.getAttribute('data-to'), 10) || 0, t0 = null;
    function step(ts) {
      if (!t0) t0 = ts;
      var p = Math.min((ts - t0) / 1800, 1), v = Math.floor(to * (1 - Math.pow(1 - p, 3)));
      el.textContent = v.toLocaleString('en-IN');
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  var counters = $$('.count');
  if (counters.length) {
    if ('IntersectionObserver' in window) {
      var co = new IntersectionObserver(function (ents) {
        ents.forEach(function (en) { if (en.isIntersecting) { count(en.target); co.unobserve(en.target); } });
      });
      counters.forEach(function (c) { co.observe(c); });
    } else counters.forEach(count);
  }

  // testimonial slider
  var slider = $('#slider');
  if (slider) {
    var slides = $$('.slide', slider), dots = $$('.dots button', slider), i = 0, timer;
    var go = function (n) {
      i = (n + slides.length) % slides.length;
      slides.forEach(function (s, k) { s.classList.toggle('active', k === i); });
      dots.forEach(function (d, k) { d.classList.toggle('active', k === i); });
    };
    var auto = function () { clearInterval(timer); timer = setInterval(function () { go(i + 1); }, 5000); };
    dots.forEach(function (d, k) { d.addEventListener('click', function () { go(k); auto(); }); });
    auto();
  }

  // schedule filter
  $$('.chip').forEach(function (chip) {
    chip.addEventListener('click', function () {
      $$('.chip').forEach(function (c) { c.classList.remove('active'); });
      chip.classList.add('active');
      var f = chip.getAttribute('data-filter');
      $$('.cls').forEach(function (c) { c.classList.toggle('dim', f !== 'all' && c.getAttribute('data-type') !== f); });
    });
  });

  // open/closed status (India time)
  var st = $('#openStatus');
  if (st) {
    var now = new Date(), utc = now.getTime() + now.getTimezoneOffset() * 60000, ist = new Date(utc + 330 * 60000);
    var d = ist.getDay(), m = ist.getHours() * 60 + ist.getMinutes();
    var open = d === 0 ? (m >= 420 && m < 780) : (m >= 300 && m < 1380);
    st.innerHTML = open ? '● We are <b>OPEN</b> right now — walk in anytime!' : '● We are currently <b>CLOSED</b> — see you at opening time.';
  }

  // gallery lightbox
  var lb = $('#lightbox');
  if (lb) {
    var lbImg = $('img', lb);
    var close = function () { lb.hidden = true; document.body.style.overflow = ''; };
    $$('.g-item').forEach(function (g) {
      g.addEventListener('click', function () {
        var im = $('img', g);
        lbImg.src = g.getAttribute('data-full'); lbImg.alt = im ? im.alt : '';
        lb.hidden = false; document.body.style.overflow = 'hidden'; $('.lb-close', lb).focus();
      });
    });
    $('.lb-close', lb).addEventListener('click', close);
    lb.addEventListener('click', function (ev) { if (ev.target === lb) close(); });
    document.addEventListener('keydown', function (ev) { if (ev.key === 'Escape' && !lb.hidden) close(); });
  }

  // contact form -> WhatsApp
  var form = $('#trialForm');
  if (form) {
    var ps = $('#planSelect'), q = new URLSearchParams(location.search).get('plan');
    if (q && ps) $$('option', ps).forEach(function (o) { if (o.textContent === q) ps.value = q; });
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var msg = $('#formMsg'), ok = true;
      $$('input,select,textarea', form).forEach(function (f) {
        var bad = !f.checkValidity(); f.classList.toggle('invalid', bad); if (bad) ok = false;
      });
      if (!ok) { msg.className = 'form-msg err'; msg.textContent = 'Please enter a valid name and 10-digit phone number.'; return; }
      var fd = new FormData(form);
      var text = 'Hi WE2FIT! I want to book: ' + fd.get('plan') + '%0AName: ' + encodeURIComponent(fd.get('name')) +
        '%0APhone: ' + encodeURIComponent(fd.get('phone')) + '%0AEmail: ' + encodeURIComponent(fd.get('email') || '-') +
        '%0ATime: ' + encodeURIComponent(fd.get('time')) + '%0AMessage: ' + encodeURIComponent(fd.get('msg') || '-');
      var wa = (document.querySelector('.wa') || {}).href || '';
      var num = (wa.match(/wa\.me\/(\d+)/) || [])[1] || '';
      msg.className = 'form-msg ok'; msg.textContent = 'Thank you! Opening WhatsApp to confirm your booking…';
      window.open('https://wa.me/' + num + '?text=' + text.replace(/ /g, '%20'), '_blank', 'noopener');
      form.reset();
    });
  }
})();
