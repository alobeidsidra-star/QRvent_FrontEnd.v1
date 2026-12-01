/* QRvent — GSAP animations (GSAP 3 + ScrollTrigger, loaded from CDN)
 * Rules followed: animate transform + opacity only, shared duration/ease constants,
 * ScrollTrigger.batch() for lists, and no motion at all for "reduce motion" users.
 * Content is visible without JavaScript; elements are only hidden right before they animate.
 */
(function () {
  'use strict';
  if (!window.gsap) return; // CDN blocked or offline → page still works, just without motion

  const { gsap, ScrollTrigger } = window;
  if (ScrollTrigger) gsap.registerPlugin(ScrollTrigger);

  // One motion system for the whole site
  const DURATION = { fast: 0.35, base: 0.6, slow: 0.9, bar: 1.2 };
  const EASE = { out: 'power3.out', pop: 'back.out(1.7)', bar: 'power2.out' };
  const STAGGER = 0.1;
  const RISE = 32; // px distance elements travel when they appear
  gsap.defaults({ duration: DURATION.base, ease: EASE.out });

  const q = (sel, root = document) => [...root.querySelectorAll(sel)];
  const mm = gsap.matchMedia();

  mm.add('(prefers-reduced-motion: no-preference)', () => {
    /* ---------- Header ---------- */
    gsap.from('header', { yPercent: -100, autoAlpha: 0 });

    /* ---------- Home: hero ---------- */
    if (q('[data-anim="hero"]').length) {
      gsap.timeline({ delay: 0.15 })
        .from('[data-anim="hero"]', { y: RISE, autoAlpha: 0, stagger: STAGGER })
        .from('[data-anim="hero-img"]', { scale: 0.92, autoAlpha: 0, duration: DURATION.slow }, '<0.1')
        .from('[data-anim="feature"]', { y: RISE / 2, autoAlpha: 0, stagger: STAGGER }, '-=0.4');
    }

    /* ---------- Lists that reveal on scroll (one batch, not one trigger per card) ---------- */
    const reveal = (selector) => {
      const items = q(selector);
      if (!items.length || !ScrollTrigger) return;
      gsap.set(items, { y: RISE, autoAlpha: 0 });
      ScrollTrigger.batch(items, {
        start: 'top 90%',
        end: 'bottom top',
        once: true,
        onEnter: (batch) => gsap.to(batch, { y: 0, autoAlpha: 1, stagger: STAGGER, overwrite: true }),
      });
    };
    reveal('[data-event]');
    reveal('[data-anim="step"]');
    reveal('[data-anim="reveal"]');

    /* ---------- Organizer / admin pages ---------- */
    if (q('[data-anim="page-head"]').length) {
      gsap.from('[data-anim="page-head"] > *', { y: RISE / 2, autoAlpha: 0, stagger: STAGGER });
      gsap.from('[data-anim="stat"]', { y: RISE, autoAlpha: 0, stagger: 0.07, delay: 0.1 });
      gsap.from('#sidebar nav a', { x: -16, autoAlpha: 0, stagger: 0.04, duration: DURATION.fast, delay: 0.1,
        clearProps: 'transform,opacity,visibility' });
    }
    // Charts: bars grow up, lines and areas fade/slide in, donut sweeps round
    const chartTrigger = (el) => (ScrollTrigger ? { trigger: el.closest('svg'), start: 'top 90%', end: 'bottom top', once: true } : undefined);
    q('[data-chart-bar]').forEach((b, i) => gsap.from(b, {
      scaleY: 0, transformOrigin: '50% 100%', duration: DURATION.slow, delay: i * 0.06, scrollTrigger: chartTrigger(b),
    }));
    q('[data-chart-line], [data-chart-area]').forEach((p) => gsap.from(p, {
      autoAlpha: 0, y: 12, duration: DURATION.slow, scrollTrigger: chartTrigger(p),
    }));
    q('[data-chart-donut]').forEach((c) => gsap.from(c, {
      attr: { 'stroke-dasharray': `0 ${2 * Math.PI * 52}` }, duration: DURATION.bar, ease: EASE.bar, scrollTrigger: chartTrigger(c),
    }));

    /* ---------- Progress bars grow from the left (scaleX, not width) ---------- */
    q('[role="progressbar"] > div').forEach((bar) => {
      gsap.from(bar, {
        scaleX: 0,
        transformOrigin: 'left center',
        duration: DURATION.bar,
        ease: EASE.bar,
        scrollTrigger: ScrollTrigger ? { trigger: bar, start: 'top 95%', end: 'bottom top', once: true } : undefined,
      });
    });

    /* ---------- Event page ---------- */
    if (q('[data-anim="details"]').length) {
      gsap.from('[data-anim="details"] > *', { y: RISE / 2, autoAlpha: 0, stagger: 0.06, delay: 0.1 });
      gsap.from('[data-anim="booking"]', { x: RISE, autoAlpha: 0, duration: DURATION.slow, delay: 0.25 });
    }
    const guestList = document.getElementById('guest-list');
    if (guestList) {
      // New guest rows slide in
      new MutationObserver((records) => records.forEach((r) => r.addedNodes.forEach((n) => {
        if (n.nodeType === 1) gsap.from(n, { y: -12, autoAlpha: 0, duration: DURATION.fast });
      }))).observe(guestList, { childList: true });
      // Ticket counter bumps when it changes
      q('[data-ticket-count]').forEach((el) => {
        el.style.display = 'inline-block';
        new MutationObserver(() => gsap.fromTo(el, { scale: 1.35 }, { scale: 1, duration: DURATION.fast, ease: EASE.pop }))
          .observe(el, { childList: true });
      });
    }

    /* ---------- Sign up / Log in ---------- */
    if (q('[data-anim="auth"]').length) {
      gsap.from('[data-anim="auth"]', { y: RISE, autoAlpha: 0, duration: DURATION.slow, delay: 0.1 });
      gsap.from('[data-anim="pitch"] > *', { x: -RISE, autoAlpha: 0, stagger: STAGGER, delay: 0.2 });
    }

    /* ---------- Booking confirmed: see moments.js (the ticket "prints") ---------- */

    /* ---------- My Tickets ---------- */
    if (document.getElementById('panel-up')) {
      gsap.from('#panel-up > li', { y: RISE, autoAlpha: 0, stagger: STAGGER, delay: 0.15 });
      q('[role="tab"]').forEach((tab) => tab.addEventListener('click', () => {
        const panel = document.getElementById(tab.getAttribute('aria-controls'));
        gsap.from(panel.children, { y: RISE / 2, autoAlpha: 0, stagger: 0.07, duration: DURATION.fast, overwrite: true });
      }));
    }
    // QR pop-up: fade the backdrop, spring the ticket in
    const modal = document.getElementById('qr-modal');
    if (modal) {
      new MutationObserver(() => {
        if (modal.classList.contains('hidden')) return;
        gsap.fromTo(modal, { autoAlpha: 0 }, { autoAlpha: 1, duration: 0.25 });
        gsap.fromTo(modal.firstElementChild, { y: RISE, scale: 0.94 }, { y: 0, scale: 1, duration: DURATION.base, ease: 'back.out(1.4)' });
      }).observe(modal, { attributes: true, attributeFilter: ['class'] });
    }

    /* ---------- Primary buttons: small press feedback ---------- */
    q('.btn-primary').forEach((b) => {
      b.addEventListener('pointerdown', () => gsap.to(b, { scale: 0.97, duration: 0.1, overwrite: true }));
      ['pointerup', 'pointerleave'].forEach((ev) =>
        b.addEventListener(ev, () => gsap.to(b, { scale: 1, duration: 0.2, overwrite: true })));
    });

    // Fonts can shift layout after load → recompute scroll positions once they are ready
    if (ScrollTrigger && document.fonts) document.fonts.ready.then(() => ScrollTrigger.refresh());
  });
})();
