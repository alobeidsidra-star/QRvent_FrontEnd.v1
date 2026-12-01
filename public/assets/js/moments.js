/* QRvent — "MOMENTS": animations for the key moments of the app (loaded on every page)
 *   1. Page transitions — an orange + dark curtain wipes between pages (no library needed)
 *   2. Booking confirmed — the ticket prints out of a slot, the QR fills in square by square, confetti
 *   3. Scanner — check-in counter bumps (the flash / shake / pulse itself lives in app.js → show())
 * Styles: assets/css/moments.css.  Everything is skipped with "reduce motion".
 */
(function () {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const KEY = 'qrvent.pt';

  /* ================================================================ 1 · page transitions */
  const EASE = 'cubic-bezier(.76, 0, .24, 1)';
  const MARK = `<svg class="pt-mark" viewBox="0 0 56 56" aria-hidden="true">
      <g fill="none" stroke-width="5"><rect x="3" y="3" width="20" height="20" rx="6" stroke="#fff"/><rect x="33" y="3" width="20" height="20" rx="6" stroke="#fff"/>
      <rect x="3" y="33" width="20" height="20" rx="6" stroke="#fff"/><rect x="33" y="33" width="20" height="20" rx="6" stroke="#FF6A1A"/></g>
      <g><rect x="10" y="10" width="6" height="6" rx="1.5" fill="#fff"/><rect x="40" y="10" width="6" height="6" rx="1.5" fill="#fff"/>
      <rect x="10" y="40" width="6" height="6" rx="1.5" fill="#fff"/><rect x="40" y="40" width="6" height="6" rx="1.5" fill="#FF6A1A"/></g></svg>`;

  const curtain = document.createElement('div');
  curtain.className = 'pt-curtain';
  curtain.setAttribute('aria-hidden', 'true');
  curtain.innerHTML = `<div class="pt-layer pt-orange"></div><div class="pt-layer pt-dark">${MARK}</div>`;
  document.body.appendChild(curtain);
  const [orange, dark] = $$('.pt-layer', curtain);
  const slide = (el, from, to, ms, delay = 0) =>
    el.animate([{ transform: `translateY(${from})` }, { transform: `translateY(${to})` }], { duration: ms, delay, easing: EASE, fill: 'forwards' }).finished;

  // leaving: orange then dark rise from the bottom, logo appears, then we navigate
  function cover() {
    curtain.classList.add('is-on');
    slide(orange, '100%', '0%', 480);
    return slide(dark, '100%', '0%', 480, 90).then(() => {
      curtain.classList.add('show-mark');
      return new Promise((r) => setTimeout(r, 120));
    });
  }
  // arriving: the dark layer (already covering the page) lifts away, orange trails behind it
  function reveal() {
    curtain.classList.add('is-on', 'show-mark');
    orange.style.transform = dark.style.transform = 'translateY(0%)';
    document.documentElement.classList.remove('pt-enter');
    setTimeout(() => {
      curtain.classList.remove('show-mark');
      slide(dark, '0%', '-100%', 650, 80);
      slide(orange, '0%', '-100%', 650, 160).then(() => curtain.classList.remove('is-on'));
    }, 140);
  }

  if (!reduce) {
    try { if (sessionStorage.getItem(KEY)) { sessionStorage.removeItem(KEY); reveal(); } } catch (_) { /* private mode */ }
    document.documentElement.classList.remove('pt-enter');

    document.addEventListener('click', (e) => {
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      const a = e.target.closest('a[href]');
      if (!a || a.target === '_blank' || a.hasAttribute('download') || a.hasAttribute('data-no-transition')) return;
      const href = a.getAttribute('href');
      if (!href || href.startsWith('#') || href.startsWith('mailto:') || href.startsWith('tel:')) return;
      const url = new URL(a.href, location.href);
      if (url.origin !== location.origin) return;
      if (url.pathname === location.pathname && url.hash) return; // same page, just a jump
      e.preventDefault();
      try { sessionStorage.setItem(KEY, '1'); } catch (_) { /* private mode */ }
      cover().then(() => { location.href = url.href; });
    });
    // coming back with the browser's back button: never show a stuck curtain
    window.addEventListener('pageshow', (e) => {
      if (!e.persisted) return;
      curtain.classList.remove('is-on', 'show-mark');
      orange.getAnimations().forEach((x) => x.cancel());
      dark.getAnimations().forEach((x) => x.cancel());
    });
  }

  const gsap = window.gsap;
  if (!gsap || reduce) return;

  /* ================================================================ 2 · booking confirmed: print the ticket */
  const ticket = $('[data-ticket]');
  const win = $('[data-print-window]');
  if (ticket && win) {
    const led = $('.printer .led');
    const qrEl = $('[data-qr]', ticket);

    // white squares on top of the QR that disappear in random order → the code "fills in"
    let cover = null;
    if (qrEl) {
      const holder = document.createElement('div');
      holder.className = 'relative';
      qrEl.parentNode.insertBefore(holder, qrEl);
      holder.appendChild(qrEl);
      cover = document.createElement('div');
      cover.className = 'qr-cover';
      const N = 9;
      cover.style.gridTemplateColumns = `repeat(${N}, 1fr)`;
      cover.style.borderRadius = getComputedStyle(qrEl).borderRadius;
      cover.innerHTML = '<i></i>'.repeat(N * N);
      holder.appendChild(cover);
    }
    const fillQR = (speed = 1) => cover && gsap.fromTo($$('i', cover), { scale: 1 },
      { scale: 0, duration: 0.25 * speed, ease: 'power2.in', stagger: { each: 0.012 * speed, from: 'random' } });

    gsap.set('[data-anim="pop"]', { scale: 0, rotation: -90 });
    gsap.set('[data-anim="pop-text"] > *', { y: 16, autoAlpha: 0 });
    gsap.set('[data-anim="after-ticket"]', { y: 16, autoAlpha: 0 });
    gsap.set('.printer', { y: 12, autoAlpha: 0 });
    win.classList.add('is-printing');
    gsap.set(ticket, { yPercent: -104 });

    const blink = led && gsap.to(led, { opacity: 0.25, duration: 0.12, repeat: -1, yoyo: true, paused: true });
    gsap.timeline({ delay: 0.15 })
      .to('[data-anim="pop"]', { scale: 1, rotation: 0, duration: 0.7, ease: 'back.out(2)' })
      .to('[data-anim="pop-text"] > *', { y: 0, autoAlpha: 1, stagger: 0.08, duration: 0.6, ease: 'power3.out' }, 0.2)
      .to('.printer', { y: 0, autoAlpha: 1, duration: 0.5, ease: 'power3.out' }, 0.3)
      .add(() => blink && blink.play(), 0.6)
      // paper feeds out in three pushes, like a real ticket printer
      .to(ticket, { yPercent: -70, duration: 0.32, ease: 'power2.out' }, 0.7)
      .to(ticket, { yPercent: -38, duration: 0.32, ease: 'power2.out' }, '+=0.08')
      .to(ticket, { yPercent: 0, duration: 0.6, ease: 'back.out(1.3)' }, '+=0.08')
      .add(() => { if (blink) { blink.pause(); gsap.set(led, { opacity: 1 }); } win.classList.remove('is-printing'); })
      .add(() => fillQR(1), '-=0.2')
      .add(() => confetti($('[data-anim="pop"]')), '+=0.25')
      .to('[data-anim="after-ticket"]', { y: 0, autoAlpha: 1, stagger: 0.08, duration: 0.6, ease: 'power3.out' }, '-=0.1')
      .from('[data-ticket-choice]', { scale: 0.6, autoAlpha: 0, stagger: 0.07, duration: 0.45, ease: 'back.out(2)' }, '-=0.5');

    // picking another guest's ticket prints that one
    document.addEventListener('click', (e) => {
      if (!e.target.closest('[data-ticket-choice]')) return;
      win.classList.add('is-printing');
      gsap.fromTo(ticket, { yPercent: -104 }, {
        yPercent: 0, duration: 0.7, ease: 'power3.out', overwrite: true,
        onComplete: () => win.classList.remove('is-printing'),
      });
      fillQR(0.6);
    });
  }

  // a burst of QR squares from an element
  function confetti(from) {
    if (!from) return;
    const r = from.getBoundingClientRect();
    const cx = r.left + r.width / 2;
    const cy = r.top + r.height / 2;
    const kinds = ['orange', 'white', 'navy', 'orange', 'green', 'white'];
    for (let i = 0; i < 36; i++) {
      const p = document.createElement('i');
      const size = 6 + Math.random() * 10;
      p.className = `confetti ${kinds[i % kinds.length]}`;
      p.style.width = p.style.height = `${size}px`;
      document.body.appendChild(p);
      const ang = Math.random() * Math.PI * 2;
      const dist = 80 + Math.random() * 220;
      gsap.timeline({ onComplete: () => p.remove() })
        .set(p, { x: cx, y: cy, rotation: Math.random() * 180 })
        .to(p, { x: cx + Math.cos(ang) * dist, y: cy + Math.sin(ang) * dist * 0.7 - 120, rotation: '+=180', duration: 0.7, ease: 'power3.out' })
        .to(p, { y: `+=${260 + Math.random() * 200}`, rotation: '+=240', autoAlpha: 0, duration: 1.2, ease: 'power1.in' });
    }
  }

  /* ================================================================ 3 · scanner: counter bumps on a new check-in */
  $$('[data-checkin-count]').forEach((el) => {
    new MutationObserver(() => {
      el.classList.remove('count-bump');
      void el.offsetWidth; // restart the CSS animation
      el.classList.add('count-bump');
    }).observe(el, { childList: true, characterData: true, subtree: true });
  });
})();
