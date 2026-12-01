/* QRvent — HOME PAGE animations (index.html only)
 * GSAP 3 + ScrollTrigger + Lenis smooth scroll.
 *   1 loader → 2 hero (split headline, 3D phone, QR shards) → 3 pinned scroll story
 *   → 4 bento + ghost text → 5 ticker + events → 6 final CTA (magnetic button)
 * Only transform/opacity are animated. Everything is skipped with "reduce motion".
 */
(function () {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  const gsap = window.gsap;
  const ST = window.ScrollTrigger;

  const DUR = { fast: 0.4, base: 0.8, slow: 1.2 };
  const EASE = { out: 'power4.out', inOut: 'power3.inOut', back: 'back.out(1.6)' };

  const hideLoader = () => { const l = $('#loader'); if (l) l.style.display = 'none'; };
  const markLoaded = () => { try { sessionStorage.setItem('qrvent.loaded', '1'); } catch (_) { /* private mode */ } };

  // No GSAP (offline) or reduced motion → calm static page.
  if (!gsap || reduce) { hideLoader(); markLoaded(); return; }
  gsap.registerPlugin(ST);
  gsap.defaults({ ease: EASE.out, duration: DUR.base });

  /* ------------------------------------------------------------ smooth scroll */
  let lenis = null;
  if (window.Lenis) {
    lenis = new window.Lenis({ duration: 1.15, smoothWheel: true, wheelMultiplier: 0.95 });
    lenis.on('scroll', ST.update);
    window.qrventLenis = lenis; // handy for debugging: qrventLenis.scrollTo(0)
    gsap.ticker.add((t) => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
    // in-page links glide instead of jumping
    $$('a[href^="#"]').forEach((a) => a.addEventListener('click', (e) => {
      const target = $(a.getAttribute('href'));
      if (!target) return;
      e.preventDefault();
      $('#mobile-menu')?.classList.add('hidden');
      lenis.scrollTo(target, { offset: -70, duration: 1.4 });
    }));
  }

  /* ------------------------------------------------------------ text splitting */
  function splitChars(el) {
    const walk = (node) => {
      [...node.childNodes].forEach((child) => {
        if (child.nodeType === 3) {
          const frag = document.createDocumentFragment();
          [...child.textContent].forEach((ch) => {
            const s = document.createElement('span');
            s.className = 'split-char';
            s.textContent = ch === ' ' ? ' ' : ch;
            frag.appendChild(s);
          });
          child.replaceWith(frag);
        } else if (child.nodeType === 1) walk(child);
      });
    };
    walk(el);
    return $$('.split-char', el);
  }
  // headings with <br>: each line slides up from behind a mask
  function splitLines(el) {
    const parts = el.innerHTML.split(/<br\s*\/?>/i);
    el.innerHTML = parts.map((p) => `<span class="split-line"><span class="split-inner" style="display:inline-block">${p}</span></span>`).join('');
    return $$('.split-inner', el);
  }

  /* ------------------------------------------------------------ cursor */
  if (finePointer) {
    const dot = $('.cursor-dot');
    const ring = $('.cursor-ring');
    gsap.set([dot, ring], { opacity: 1 });
    const dx = gsap.quickTo(dot, 'x', { duration: 0.12, ease: 'power3' });
    const dy = gsap.quickTo(dot, 'y', { duration: 0.12, ease: 'power3' });
    const rx = gsap.quickTo(ring, 'x', { duration: 0.45, ease: 'power3' });
    const ry = gsap.quickTo(ring, 'y', { duration: 0.45, ease: 'power3' });
    window.addEventListener('pointermove', (e) => { dx(e.clientX); dy(e.clientY); rx(e.clientX); ry(e.clientY); });
    document.addEventListener('pointerover', (e) => {
      ring.classList.toggle('is-hover', !!e.target.closest('a, button, [data-cursor], input, select'));
    });
  }

  /* ------------------------------------------------------------ magnetic buttons */
  if (finePointer) {
    $$('.magnetic').forEach((el) => {
      const k = Number(el.dataset.magneticStrength || 0.3);
      const mx = gsap.quickTo(el, 'x', { duration: 0.5, ease: 'elastic.out(1, 0.4)' });
      const my = gsap.quickTo(el, 'y', { duration: 0.5, ease: 'elastic.out(1, 0.4)' });
      el.addEventListener('pointermove', (e) => {
        const r = el.getBoundingClientRect();
        mx((e.clientX - r.left - r.width / 2) * k);
        my((e.clientY - r.top - r.height / 2) * k);
      });
      el.addEventListener('pointerleave', () => { mx(0); my(0); });
    });
  }

  /* ------------------------------------------------------------ hero: shards around the phone */
  const shardBox = $('#shards');
  const shards = [];
  if (shardBox) {
    const kinds = ['white', 'navy', 'orange', 'white', 'navy', 'ring', 'white', 'ring o', 'navy', 'orange'];
    let seed = 7;
    const rnd = () => { seed = (seed * 9301 + 49297) % 233280; return seed / 233280; };
    const vw = Math.min(window.innerWidth, 1600);
    const count = window.innerWidth < 768 ? 14 : 24;
    for (let i = 0; i < count; i++) {
      const s = document.createElement('div');
      const kind = kinds[i % kinds.length];
      s.className = `shard ${kind}`;
      const size = Math.round((kind.startsWith('ring') ? 26 : 10) + rnd() * (kind.startsWith('ring') ? 22 : 30));
      const angle = (i / count) * Math.PI * 2 + rnd() * 0.6;
      const radius = vw * (0.16 + rnd() * 0.22);
      const depth = 0.4 + rnd() * 1.2; // parallax strength
      s.style.width = s.style.height = `${size}px`;
      s.style.marginLeft = s.style.marginTop = `${-size / 2}px`;
      shardBox.appendChild(s);
      shards.push({ el: s, x: Math.cos(angle) * radius, y: Math.sin(angle) * radius * 0.62, r: rnd() * 180 - 90, depth });
    }
  }

  /* ------------------------------------------------------------ hero intro timeline */
  const heroChars = $$('[data-split-hero]').flatMap((line) => splitChars(line));
  const phone = $('#hero-phone');
  gsap.set(heroChars, { yPercent: 110 });
  gsap.set('[data-hero-in]', { y: 30, autoAlpha: 0 });
  gsap.set(phone, { xPercent: -50, yPercent: -50, rotationX: 8, rotationZ: -8 });
  gsap.set(phone, { y: 120, scale: 0.6, autoAlpha: 0, rotationY: -60 });
  shards.forEach((s) => gsap.set(s.el, { x: 0, y: 0, scale: 0, rotation: s.r }));
  gsap.set('header', { yPercent: -100, autoAlpha: 0 });

  const intro = gsap.timeline({ paused: true });
  intro
    .to(heroChars, { yPercent: 0, duration: 1.1, stagger: 0.045, ease: 'expo.out' })
    .to(phone, { y: 0, scale: 1, autoAlpha: 1, rotationY: -18, duration: 1.4, ease: 'expo.out' }, 0.25)
    // QR shards explode outwards from the phone
    .to(shards.map((s) => s.el), {
      x: (i) => shards[i].x, y: (i) => shards[i].y, scale: 1, rotation: (i) => shards[i].r + 120,
      duration: 1.6, ease: 'expo.out', stagger: { each: 0.02, from: 'random' },
    }, 0.45)
    .to('header', { yPercent: 0, autoAlpha: 1, duration: 0.9 }, 0.6)
    .to('[data-hero-in]', { y: 0, autoAlpha: 1, stagger: 0.08, duration: 0.9 }, 0.8)
    .add(() => startIdle(), 1.6);

  // gentle floating after the intro
  function startIdle() {
    gsap.to(phone, { y: -14, duration: 3, ease: 'sine.inOut', yoyo: true, repeat: -1 });
    shards.forEach((s, i) => {
      gsap.to(s.el, { y: `+=${10 + (i % 5) * 4}`, rotation: `+=${i % 2 ? 25 : -25}`, duration: 3 + (i % 4), ease: 'sine.inOut', yoyo: true, repeat: -1 });
    });
  }

  // mouse parallax: phone tilts, shards drift by depth, glow follows
  if (finePointer) {
    const hero = $('.hero');
    const tiltY = gsap.quickTo(phone, 'rotationY', { duration: 0.8, ease: 'power3' });
    const tiltX = gsap.quickTo(phone, 'rotationX', { duration: 0.8, ease: 'power3' });
    const stage = $('.hero-stage');
    const sx = gsap.quickTo(stage, 'x', { duration: 1, ease: 'power3' });
    const sy = gsap.quickTo(stage, 'y', { duration: 1, ease: 'power3' });
    const glow = $('#mouse-glow');
    const gx = gsap.quickTo(glow, 'x', { duration: 1.2, ease: 'power3' });
    const gy = gsap.quickTo(glow, 'y', { duration: 1.2, ease: 'power3' });
    const shardMovers = shards.map((s) => ({ s, qx: gsap.quickTo(s.el, 'xPercent', { duration: 1.2, ease: 'power3' }), qy: gsap.quickTo(s.el, 'yPercent', { duration: 1.2, ease: 'power3' }) }));
    hero.addEventListener('pointermove', (e) => {
      const r = hero.getBoundingClientRect();
      const nx = (e.clientX - r.left) / r.width - 0.5;
      const ny = (e.clientY - r.top) / r.height - 0.5;
      tiltY(-18 + nx * 30); tiltX(8 - ny * 20);
      sx(nx * 20); sy(ny * 14);
      gx(e.clientX - r.left); gy(e.clientY - r.top);
      shardMovers.forEach(({ s, qx, qy }) => { qx(nx * 120 * s.depth); qy(ny * 120 * s.depth); });
    });
  }

  // hero scroll-out: headline spreads, phone lifts and turns, shards scatter
  gsap.timeline({ scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: 1 } })
    .to('.hero-title', { yPercent: 30, scale: 0.9, autoAlpha: 0.15, ease: 'none' }, 0)
    .to('.hero-stage', { yPercent: -40, ease: 'none' }, 0)
    .to(phone, { rotationZ: 8, scale: 0.8, ease: 'none' }, 0)
    .to(shards.map((s) => s.el), { scale: 0.4, autoAlpha: 0, ease: 'none', stagger: 0.01 }, 0);

  /* ------------------------------------------------------------ loader → intro */
  const loader = $('#loader');
  const firstVisit = loader && getComputedStyle(loader).display !== 'none';
  if (firstVisit) {
    if (lenis) lenis.stop();
    const counter = { v: 0 };
    const num = $('#loader-num');
    const sq = $$('.loader-sq');
    gsap.timeline({ onComplete: () => { hideLoader(); markLoaded(); if (lenis) lenis.start(); } })
      .from(sq, { x: (i) => [-140, 140, -140, 140][i], y: (i) => [-140, -140, 140, 140][i], rotation: (i) => [90, -90, -90, 90][i], autoAlpha: 0, duration: 0.9, ease: EASE.inOut, stagger: 0.08 })
      .to(counter, { v: 100, duration: 1.3, ease: 'power2.inOut', onUpdate: () => { num.textContent = String(Math.round(counter.v)).padStart(3, '0'); } }, 0)
      .to('#loader-line', { scaleX: 1, duration: 1.3, ease: 'power2.inOut' }, 0)
      .to('.loader-mark', { scale: 0.85, rotation: 90, duration: 0.5, ease: EASE.inOut }, 1.2)
      .to(loader, { yPercent: -100, duration: 0.9, ease: 'expo.inOut' }, 1.55)
      .add(() => intro.play(), 1.85);
  } else {
    hideLoader();
    intro.play();
  }

  /* ------------------------------------------------------------ section headings: lines rise from a mask */
  $$('[data-split]').forEach((h) => {
    const lines = splitLines(h);
    gsap.from(lines, { yPercent: 110, duration: 1.1, ease: 'expo.out', stagger: 0.1, scrollTrigger: { trigger: h, start: 'top 85%', end: 'bottom top', once: true } });
  });
  $$('section .eyebrow').forEach((e) => {
    if (e.closest('.hero') || e.closest('#how')) return;
    gsap.from(e, { y: 20, autoAlpha: 0, duration: 0.7, scrollTrigger: { trigger: e, start: 'top 90%', end: 'bottom top', once: true } });
  });

  /* ------------------------------------------------------------ pinned scroll story (tablet + desktop) */
  const mm = gsap.matchMedia();
  mm.add('(min-width: 768px)', () => {
    const steps = $$('.story-step');
    const screens = $$('.screen-layer');
    const storyPhone = $('#story-phone');
    gsap.set(steps, { autoAlpha: 0, y: 40 });
    gsap.set(steps[0], { autoAlpha: 1, y: 0 });
    gsap.set(screens, { autoAlpha: 0 });
    gsap.set(screens[0], { autoAlpha: 1 });
    gsap.set('#scan-line', { y: 0 });

    const tl = gsap.timeline({
      scrollTrigger: { trigger: '#story-pin', start: 'top top', end: '+=2600', pin: true, scrub: 1, anticipatePin: 1 },
      defaults: { ease: 'none' },
    });
    tl.fromTo(storyPhone, { rotationY: -28, rotationX: 6 }, { rotationY: 0, rotationX: 0, duration: 1 }, 0)
      .to('#story-bar', { scaleY: 1, duration: 3 }, 0)
      // step 1 → 2
      .to(steps[0], { autoAlpha: 0, y: -40, duration: 0.3 }, 0.85)
      .to(steps[1], { autoAlpha: 1, y: 0, duration: 0.3 }, 1.0)
      .to(screens[0], { autoAlpha: 0, duration: 0.2 }, 0.9)
      .to(screens[1], { autoAlpha: 1, duration: 0.2 }, 0.95)
      .to(storyPhone, { rotationY: 22, duration: 0.5 }, 0.9)
      .to(storyPhone, { rotationY: 0, duration: 0.5 }, 1.4)
      // step 2 → 3
      .to(steps[1], { autoAlpha: 0, y: -40, duration: 0.3 }, 1.85)
      .to(steps[2], { autoAlpha: 1, y: 0, duration: 0.3 }, 2.0)
      .to(screens[1], { autoAlpha: 0, duration: 0.2 }, 1.9)
      .to(screens[2], { autoAlpha: 1, duration: 0.2 }, 1.95)
      // scan line sweeps the QR, then the green check slides up
      .fromTo('#scan-line', { y: 0 }, { y: () => storyPhone.offsetHeight * 0.36, duration: 0.45 }, 2.1)
      .to('#scan-line', { autoAlpha: 0, duration: 0.1 }, 2.55)
      .to('#scan-ok', { yPercent: -130, duration: 0.3, ease: 'back.out(1.6)' }, 2.6)
      .to(storyPhone, { scale: 1.06, duration: 0.4 }, 2.6);
  });
  mm.add('(max-width: 767px)', () => {
    // phones: simple reveals, show the ticket screen
    gsap.set('.screen-layer', { autoAlpha: 0 });
    gsap.set('.screen-layer[data-screen="1"]', { autoAlpha: 1 });
    $$('.story-step').forEach((s) => gsap.from(s, { y: 40, autoAlpha: 0, scrollTrigger: { trigger: s, start: 'top 88%', end: 'bottom top', once: true } }));
  });

  /* ------------------------------------------------------------ ghost word drifts sideways with scroll */
  gsap.fromTo('#ghost-1', { xPercent: 0 }, { xPercent: -35, ease: 'none', scrollTrigger: { trigger: '#features', start: 'top bottom', end: 'bottom top', scrub: 1 } });

  /* ------------------------------------------------------------ bento cards */
  const bento = $$('.bento-card');
  gsap.set(bento, { y: 70, autoAlpha: 0, rotationX: -12, transformPerspective: 900 });
  ST.batch(bento, {
    start: 'top 88%', end: 'bottom top', once: true,
    onEnter: (b) => gsap.to(b, { y: 0, autoAlpha: 1, rotationX: 0, stagger: 0.1, duration: 1, ease: 'expo.out', overwrite: true }),
  });
  // counters
  $$('[data-count]').forEach((el) => {
    const to = Number(el.dataset.count);
    const dec = Number(el.dataset.decimals || 0);
    const o = { v: 0 };
    gsap.to(o, { v: to, duration: 1.6, ease: 'power2.out', onUpdate: () => (el.textContent = o.v.toFixed(dec)), scrollTrigger: { trigger: el, start: 'top 90%', end: 'bottom top', once: true } });
  });
  gsap.from('.mini-bars i', { scaleY: 0, stagger: 0.08, duration: 0.9, ease: 'back.out(1.4)', scrollTrigger: { trigger: '.mini-bars', start: 'top 92%', end: 'bottom top', once: true } });
  // 3D tilt + spotlight on hover
  if (finePointer) {
    bento.forEach((card) => {
      const ry = gsap.quickTo(card, 'rotationY', { duration: 0.6, ease: 'power3' });
      const rx = gsap.quickTo(card, 'rotationX', { duration: 0.6, ease: 'power3' });
      card.addEventListener('pointermove', (e) => {
        const r = card.getBoundingClientRect();
        const nx = (e.clientX - r.left) / r.width;
        const ny = (e.clientY - r.top) / r.height;
        ry((nx - 0.5) * 10); rx((0.5 - ny) * 10);
        card.style.setProperty('--mx', `${nx * 100}%`);
        card.style.setProperty('--my', `${ny * 100}%`);
      });
      card.addEventListener('pointerleave', () => { ry(0); rx(0); });
    });
  }

  /* ------------------------------------------------------------ ticker skews with scroll speed */
  const ticker = $('#ticker');
  if (ticker) {
    const skew = gsap.quickTo(ticker, 'skewX', { duration: 0.5, ease: 'power3' });
    ST.create({ onUpdate: (self) => skew(gsap.utils.clamp(-12, 12, self.getVelocity() / -250)) });
  }

  /* ------------------------------------------------------------ event cards wipe in (also after api.js re-renders them) */
  const grid = $('#event-grid');
  const revealCards = () => {
    const cards = $$('[data-event]', grid).filter((c) => !c.dataset.revealed);
    if (!cards.length) return;
    cards.forEach((c) => (c.dataset.revealed = '1'));
    gsap.set(cards, { clipPath: 'inset(100% 0% 0% 0% round 16px)', y: 40 });
    ST.batch(cards, {
      start: 'top 92%', end: 'bottom top', once: true,
      onEnter: (b) => gsap.to(b, { clipPath: 'inset(0% 0% 0% 0% round 16px)', y: 0, duration: 1.1, ease: 'expo.out', stagger: 0.1, overwrite: true }),
    });
    ST.refresh();
  };
  if (grid) {
    revealCards();
    new MutationObserver(revealCards).observe(grid, { childList: true });
  }

  /* ------------------------------------------------------------ final CTA */
  gsap.from('.cta-btn', { scale: 0, rotation: -90, duration: 1.2, ease: 'elastic.out(1, 0.6)', scrollTrigger: { trigger: '.cta-btn', start: 'top 95%', end: 'bottom top', once: true } });

  // fonts change text widths → recompute trigger positions once they load
  if (document.fonts) document.fonts.ready.then(() => ST.refresh());
})();
