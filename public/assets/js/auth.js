/* QRvent — LOGIN / SIGN UP / ADMIN LOGIN animations (login.html, signup.html, admin-login.html)
 * Same feel as the home page: split headline, 3D phone, QR shards, magnetic buttons, custom cursor.
 * Form logic (submitting, errors, show/hide password) stays in pages.js and main.js.
 * Only transform/opacity are animated. Everything is skipped with "reduce motion".
 */
(function () {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  const gsap = window.gsap;

  /* ------------------------------------------------------------ works without GSAP too */
  // sign up: the sliding pill follows the chosen account type
  const roleSwitch = $('[data-role-switch]');
  if (roleSwitch) {
    $$('[data-role]', roleSwitch).forEach((btn) =>
      btn.addEventListener('click', () => { roleSwitch.dataset.active = btn.dataset.role; }));
  }
  // sign up: password strength meter (length, case, number, symbol)
  const meter = $('[data-pw-meter]');
  const pw = $('#password');
  if (meter && pw) {
    pw.addEventListener('input', () => {
      const v = pw.value;
      let score = 0;
      if (v.length >= 8) score++;
      if (/[a-z]/.test(v) && /[A-Z]/.test(v)) score++;
      if (/\d/.test(v)) score++;
      if (/[^A-Za-z0-9]/.test(v) || v.length >= 14) score++;
      meter.dataset.score = v ? String(Math.max(score, 1)) : '0';
    });
  }

  if (!gsap || reduce) return;
  gsap.defaults({ ease: 'power4.out', duration: 0.8 });

  /* ------------------------------------------------------------ cursor + magnetic buttons */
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
      ring.classList.toggle('is-hover', !!e.target.closest('a, button, input, label, select'));
    });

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

  /* ------------------------------------------------------------ headline split into letters */
  const chars = $$('[data-split-auth]').flatMap((line) => {
    const out = [];
    const walk = (node) => [...node.childNodes].forEach((c) => {
      if (c.nodeType === 3) {
        const frag = document.createDocumentFragment();
        [...c.textContent].forEach((ch) => {
          const s = document.createElement('span');
          s.className = 'split-char';
          s.textContent = ch;
          frag.appendChild(s); out.push(s);
        });
        c.replaceWith(frag);
      } else if (c.nodeType === 1) walk(c);
    });
    walk(line);
    return out;
  });

  /* ------------------------------------------------------------ QR shards around the phone */
  const box = $('#shards');
  const shards = [];
  if (box && window.innerWidth >= 1024) {
    const kinds = ['white', 'navy', 'orange', 'ring', 'white', 'navy', 'ring o', 'white', 'orange', 'navy'];
    let seed = 11;
    const rnd = () => { seed = (seed * 9301 + 49297) % 233280; return seed / 233280; };
    const count = 16;
    for (let i = 0; i < count; i++) {
      const kind = kinds[i % kinds.length];
      const ringy = kind.startsWith('ring');
      const size = Math.round((ringy ? 22 : 9) + rnd() * (ringy ? 18 : 24));
      const s = document.createElement('div');
      s.className = `shard ${kind}`;
      s.style.width = s.style.height = `${size}px`;
      s.style.marginLeft = s.style.marginTop = `${-size / 2}px`;
      box.appendChild(s);
      const a = (i / count) * Math.PI * 2 + rnd() * 0.5;
      const r = 150 + rnd() * 140;
      shards.push({ el: s, x: Math.cos(a) * r, y: Math.sin(a) * r * 0.8, r: rnd() * 180 - 90, depth: 0.4 + rnd() * 1.2 });
    }
  }

  /* ------------------------------------------------------------ intro */
  const phone = $('#auth-phone');
  const card = $('[data-auth-card]');
  const fields = $$('[data-field]', card);

  gsap.set(chars, { yPercent: 115 });
  gsap.set('[data-auth-in]', { y: 24, autoAlpha: 0 });
  gsap.set('.auth-visual', { clipPath: 'inset(8% 8% 8% 8% round 2rem)', autoAlpha: 0 });
  gsap.set(card, { y: 50, autoAlpha: 0, rotationX: 10, transformPerspective: 1200 });
  gsap.set(fields, { y: 22, autoAlpha: 0 });
  if (phone) {
    gsap.set(phone, { xPercent: -50, yPercent: -50, rotationX: 8, rotationZ: -8 });
    gsap.set(phone, { y: 140, scale: 0.6, autoAlpha: 0, rotationY: -60 });
  }
  shards.forEach((s) => gsap.set(s.el, { x: 0, y: 0, scale: 0, rotation: s.r }));

  const tl = gsap.timeline({ delay: 0.1 });
  tl.to('.auth-visual', { clipPath: 'inset(0% 0% 0% 0% round 2rem)', autoAlpha: 1, duration: 1.1, ease: 'expo.out' })
    .to(chars, { yPercent: 0, duration: 1, stagger: 0.04, ease: 'expo.out' }, 0.25)
    .to('[data-auth-in]', { y: 0, autoAlpha: 1, stagger: 0.08 }, 0.55)
    .to(card, { y: 0, autoAlpha: 1, rotationX: 0, duration: 1.1, ease: 'expo.out' }, 0.35)
    .to(fields, { y: 0, autoAlpha: 1, stagger: 0.06, duration: 0.7, clearProps: 'transform' }, 0.6);
  if (phone) tl.to(phone, { y: 0, scale: 1, autoAlpha: 1, rotationY: -18, duration: 1.4, ease: 'expo.out' }, 0.5);
  if (shards.length) {
    tl.to(shards.map((s) => s.el), {
      x: (i) => shards[i].x, y: (i) => shards[i].y, scale: 1, rotation: (i) => shards[i].r + 120,
      duration: 1.6, ease: 'expo.out', stagger: { each: 0.025, from: 'random' },
    }, 0.7);
  }
  tl.add(idle, 1.8);

  function idle() {
    if (phone) gsap.to(phone, { y: -12, duration: 3, ease: 'sine.inOut', yoyo: true, repeat: -1 });
    shards.forEach((s, i) => gsap.to(s.el, {
      y: `+=${8 + (i % 5) * 4}`, rotation: `+=${i % 2 ? 25 : -25}`,
      duration: 3 + (i % 4), ease: 'sine.inOut', yoyo: true, repeat: -1,
    }));
    // admin phone: the scan line keeps sweeping the code
    const line = $('#auth-scan-line');
    if (line) {
      const frame = $('.scan-frame');
      gsap.fromTo(line, { y: 0 }, { y: frame ? frame.offsetHeight - 3 : 120, duration: 1.4, ease: 'sine.inOut', yoyo: true, repeat: -1 });
    }
  }

  /* ------------------------------------------------------------ mouse: phone tilts, shards drift, glow follows */
  const panel = $('.auth-visual');
  if (finePointer && panel) {
    const glow = $('#auth-glow');
    const gx = gsap.quickTo(glow, 'x', { duration: 1.2, ease: 'power3' });
    const gy = gsap.quickTo(glow, 'y', { duration: 1.2, ease: 'power3' });
    const tiltY = phone && gsap.quickTo(phone, 'rotationY', { duration: 0.8, ease: 'power3' });
    const tiltX = phone && gsap.quickTo(phone, 'rotationX', { duration: 0.8, ease: 'power3' });
    const movers = shards.map((s) => ({
      s, qx: gsap.quickTo(s.el, 'xPercent', { duration: 1.2, ease: 'power3' }), qy: gsap.quickTo(s.el, 'yPercent', { duration: 1.2, ease: 'power3' }),
    }));
    panel.addEventListener('pointermove', (e) => {
      const r = panel.getBoundingClientRect();
      const nx = (e.clientX - r.left) / r.width - 0.5;
      const ny = (e.clientY - r.top) / r.height - 0.5;
      gx(e.clientX - r.left); gy(e.clientY - r.top);
      if (phone) { tiltY(-18 + nx * 34); tiltX(8 - ny * 22); }
      movers.forEach(({ s, qx, qy }) => { qx(nx * 110 * s.depth); qy(ny * 110 * s.depth); });
    });
  }

  /* ------------------------------------------------------------ form feedback */
  // the card shakes when an error message appears
  $$('[data-form-error]').forEach((box) => {
    new MutationObserver(() => {
      if (!box.classList.contains('hidden')) {
        gsap.fromTo(card, { x: 0 }, { x: 0, duration: 0.5, ease: 'none', keyframes: { x: [0, -10, 9, -6, 4, 0] } });
        gsap.from(box, { y: -8, autoAlpha: 0, duration: 0.4 });
      }
    }).observe(box, { attributes: true, attributeFilter: ['class'] });
  });
  // organizer field slides open on sign up
  $$('[data-role]').forEach((btn) => btn.addEventListener('click', () => {
    const extra = $('[data-role-only]');
    if (extra && !extra.classList.contains('hidden')) gsap.from(extra, { y: -10, autoAlpha: 0, duration: 0.5 });
  }));
})();
