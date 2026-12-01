/* QRvent — attendee pages interactions (no framework, ES6+)
 * Everything here is front-end only. Places that will call the backend API
 * are marked with  // API:  so they are easy to find in task 1.3.
 */
(function () {
  'use strict';

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];

  /* ---------- Mobile menu ---------- */
  const menuBtn = $('[data-menu-toggle]');
  const menu = $('#mobile-menu');
  if (menuBtn && menu) {
    menuBtn.addEventListener('click', () => {
      const open = menu.classList.toggle('hidden') === false;
      menuBtn.setAttribute('aria-expanded', String(open));
      $('[data-icon="open"]', menuBtn).classList.toggle('hidden', open);
      $('[data-icon="close"]', menuBtn).classList.toggle('hidden', !open);
    });
  }

  /* ---------- QR codes (qrcode-generator) ---------- */
  function renderQR(el) {
    const token = el.dataset.qr;
    if (!token) return;
    if (typeof window.qrcode !== 'function') {
      el.innerHTML = `<div class="grid h-full place-items-center text-center text-xs text-slate-500 p-2">QR<br>${token}</div>`;
      return;
    }
    const qr = window.qrcode(0, 'M');
    qr.addData(token);
    qr.make();
    el.innerHTML = qr.createSvgTag({ cellSize: 4, margin: 0, scalable: true });
    const svg = el.querySelector('svg');
    if (svg) {
      svg.setAttribute('width', '100%');
      svg.setAttribute('height', '100%');
      svg.setAttribute('role', 'img');
      svg.setAttribute('aria-label', `QR code for ticket ${token}`);
    }
  }
  const renderAllQR = (root = document) => $$('[data-qr]', root).forEach(renderQR);
  renderAllQR();
  window.qrventRenderQR = renderQR;
  window.qrventRenderAllQR = renderAllQR;

  /* ---------- Simple form handling (demo) ---------- */
  $$('form[data-demo-submit]').forEach((form) => {
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const pw = $('[name="password"]', form);
      const pw2 = $('[name="confirm_password"]', form);
      if (pw && pw2) {
        pw2.setCustomValidity(pw.value !== pw2.value ? 'Passwords do not match' : '');
      }
      if (!form.reportValidity()) return;
      // API: POST form data to the backend here (e.g. /api/auth/register, /api/auth/login, /api/bookings)
      const btn = $('[type="submit"]', form);
      if (btn) { btn.disabled = true; btn.classList.add('opacity-70'); }
      // Demo routing: organizers land on their dashboard
      let target = form.dataset.demoSubmit;
      const role = $('[name="role"]', form);
      const email = $('[name="email"]', form);
      if (form.dataset.organizerTarget &&
          ((role && role.value === 'organizer') || (!role && email && /org/i.test(email.value)))) {
        target = form.dataset.organizerTarget;
      }
      setTimeout(() => { window.location.href = target; }, 400);
    });
  });

  /* ---------- Sign up: role toggle ---------- */
  const roleInput = $('#role');
  $$('[data-role]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const role = btn.dataset.role;
      if (roleInput) roleInput.value = role;
      $$('[data-role]').forEach((b) => {
        const on = b === btn;
        b.setAttribute('aria-pressed', String(on));
        b.classList.toggle('bg-brand', on);
        b.classList.toggle('text-white', on);
        b.classList.toggle('text-txt-muted', !on);
      });
      $$('[data-role-only]').forEach((el) => {
        const show = el.dataset.roleOnly === role;
        el.classList.toggle('hidden', !show);
        $$('input', el).forEach((i) => { i.required = show; });
      });
    });
  });

  /* ---------- Password show / hide ---------- */
  $$('[data-toggle-password]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const input = document.getElementById(btn.dataset.togglePassword);
      const show = input.type === 'password';
      input.type = show ? 'text' : 'password';
      btn.textContent = show ? 'Hide' : 'Show';
    });
  });

  /* ---------- Group booking: guests ---------- */
  const guestList = $('#guest-list');
  if (guestList) {
    const MAX_TICKETS = Number(guestList.dataset.max || 5);
    const tpl = $('#guest-template');
    const addBtn = $('#add-guest');
    const countEls = $$('[data-ticket-count]');
    const guestCountEl = $('[data-guest-count]');

    const update = () => {
      const guests = $$('[data-guest]', guestList).length;
      const total = guests + 1;
      countEls.forEach((el) => (el.textContent = total));
      if (guestCountEl) guestCountEl.textContent = guests;
      addBtn.disabled = total >= MAX_TICKETS;
      addBtn.classList.toggle('opacity-50', addBtn.disabled);
      $$('[data-guest]', guestList).forEach((row, i) => {
        $('[data-guest-label]', row).textContent = `Guest ${i + 1}`;
      });
      $('#guests-empty')?.classList.toggle('hidden', guests > 0);
    };

    addBtn.addEventListener('click', () => {
      if ($$('[data-guest]', guestList).length + 1 >= MAX_TICKETS) return;
      const row = tpl.content.firstElementChild.cloneNode(true);
      guestList.appendChild(row);
      update();
      $('input', row).focus();
    });

    guestList.addEventListener('click', (e) => {
      const rm = e.target.closest('[data-remove-guest]');
      if (!rm) return;
      rm.closest('[data-guest]').remove();
      update();
    });
    update();
  }

  /* ---------- Tabs ---------- */
  $$('[data-tabs]').forEach((tabs) => {
    const buttons = $$('[role="tab"]', tabs);
    buttons.forEach((btn) => {
      btn.addEventListener('click', () => {
        buttons.forEach((b) => {
          const on = b === btn;
          b.setAttribute('aria-selected', String(on));
          b.classList.toggle('text-txt', on);
          b.classList.toggle('text-txt-muted', !on);
          b.classList.toggle('border-brand', on);
          b.classList.toggle('border-transparent', !on);
          document.getElementById(b.getAttribute('aria-controls')).classList.toggle('hidden', !on);
        });
      });
    });
  });

  /* ---------- Ticket switcher (booking confirmed) — works for chips added later too ---------- */
  document.addEventListener('click', (e) => {
    const chip = e.target.closest('[data-ticket-choice]');
    const ticket = $('[data-ticket]');
    if (!chip || !ticket) return;
    const d = chip.dataset;
    $('[data-t="name"]', ticket).textContent = d.name;
    $('[data-t="id"]', ticket).textContent = d.id;
    $('[data-t="index"]', ticket).textContent = d.index;
    const qr = $('[data-qr]', ticket);
    qr.dataset.qr = d.id;
    renderQR(qr);
    $$('[data-ticket-choice]').forEach((c) => {
      const on = c === chip;
      c.setAttribute('aria-pressed', String(on));
      c.classList.toggle('border-brand', on);
      c.classList.toggle('bg-brand-soft', on);
      c.classList.toggle('text-brand', on);
      c.classList.toggle('border-line-strong', !on);
      c.classList.toggle('text-txt-sub', !on);
    });
  });

  /* ---------- QR modal (My Tickets) ---------- */
  const modal = $('#qr-modal');
  if (modal) {
    const open = (d) => {
      const st = $('[data-m="status"]', modal);
      if (st) { st.textContent = d.status || 'Valid · Not checked in'; st.className = `${d.statusClass || 'badge-ok'} mt-3`; st.setAttribute('data-m', 'status'); }
      $('[data-m="event"]', modal).textContent = d.event;
      $('[data-m="meta"]', modal).textContent = d.meta;
      $('[data-m="name"]', modal).textContent = d.name;
      $('[data-m="id"]', modal).textContent = d.id;
      const qr = $('[data-qr]', modal);
      qr.dataset.qr = d.id;
      renderQR(qr);
      modal.classList.remove('hidden');
      modal.classList.add('flex');
      $('[data-close-modal]', modal).focus();
      document.body.style.overflow = 'hidden';
    };
    const close = () => {
      modal.classList.add('hidden');
      modal.classList.remove('flex');
      document.body.style.overflow = '';
    };
    document.addEventListener('click', (e) => {
      const b = e.target.closest('[data-show-qr]');
      if (b) open(b.dataset);
    });
    $$('[data-close-modal]', modal).forEach((b) => b.addEventListener('click', close));
    modal.addEventListener('click', (e) => { if (e.target === modal) close(); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') close(); });
  }

  /* ---------- Add to calendar (.ics download) ---------- */
  $$('[data-ics]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const d = btn.dataset;
      const ics = [
        'BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//QRvent//EN', 'BEGIN:VEVENT',
        `UID:${Date.now()}@qrvent`, `DTSTART:${d.start}`, `DTEND:${d.end}`,
        `SUMMARY:${d.title}`, `LOCATION:${d.location}`, 'END:VEVENT', 'END:VCALENDAR',
      ].join('\r\n');
      const a = document.createElement('a');
      a.href = URL.createObjectURL(new Blob([ics], { type: 'text/calendar' }));
      a.download = 'qrvent-event.ics';
      a.click();
      URL.revokeObjectURL(a.href);
    });
  });

  /* ---------- Print (Download PDF) ---------- */
  $$('[data-print]').forEach((b) => b.addEventListener('click', () => window.print()));

  /* ---------- Event filters (home) ---------- */
  const grid = $('#event-grid');
  if (grid) {
    const search = $('#event-search');
    let cat = 'all';
    const apply = () => {
      const q = (search?.value || '').trim().toLowerCase();
      let shown = 0;
      $$('[data-event]', grid).forEach((card) => {
        const ok = (cat === 'all' || card.dataset.category === cat) &&
          card.dataset.search.toLowerCase().includes(q);
        card.classList.toggle('hidden', !ok);
        if (ok) shown++;
      });
      $('#no-events')?.classList.toggle('hidden', shown > 0);
    };
    $$('[data-filter]').forEach((chip) => chip.addEventListener('click', () => {
      cat = chip.dataset.filter;
      $$('[data-filter]').forEach((c) => {
        const on = c === chip;
        c.setAttribute('aria-pressed', String(on));
        c.classList.toggle('bg-brand', on);
        c.classList.toggle('border-brand', on);
        c.classList.toggle('text-white', on);
        c.classList.toggle('text-txt-sub', !on);
        c.classList.toggle('border-line-strong', !on);
      });
      apply();
    }));
    search?.addEventListener('input', apply);
  }

  /* ---------- Footer year ---------- */
  $$('[data-year]').forEach((el) => (el.textContent = new Date().getFullYear()));
})();
