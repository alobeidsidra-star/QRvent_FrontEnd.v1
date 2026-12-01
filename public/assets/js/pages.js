/* QRvent — page controllers: load data through QRventAPI and render it.
 * Each page runs only the part that matches its file name.
 */
(function () {
  'use strict';
  const API = window.QRventAPI;
  if (!API) return;
  const { fmt, session } = API;
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];
  const esc = fmt.esc;
  const page = (location.pathname.split('/').pop() || 'index.html').toLowerCase();
  const params = new URLSearchParams(location.search);
  const ICON = (path, cls = 'h-4 w-4') => `<svg class="${cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${path}</svg>`;
  const P = {
    calendar: '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    pin: '<path d="M12 21s-7-6.2-7-11a7 7 0 1 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    qr: '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM20 14v.01M14 20h.01M17 20h4v-3"/>',
    download: '<path d="M12 3v12M7 10l5 5 5-5M5 21h14"/>',
  };
  const CATEGORY = { workshop: 'Workshop', course: 'Course', seminar: 'Seminar', conference: 'Conference', competition: 'Competition' };
  const after = (fn) => (window.gsap ? fn(window.gsap) : null);
  const animateIn = (els) => after((g) => g.from(els, { y: 24, autoAlpha: 0, stagger: 0.07, duration: 0.5, ease: 'power3.out', clearProps: 'transform,opacity,visibility' }));

  /* ---------------------------------------------------------------- shared: user + logout */
  const user = session.user();
  if (user) {
    const initials = user.name.split(/\s+/).map((w) => w[0]).join('').slice(0, 2).toUpperCase();
    $$('[data-user-initials]').forEach((el) => { el.textContent = initials; el.title = user.name; });
    $$('[data-user-name]').forEach((el) => (el.textContent = user.name));
  }
  document.addEventListener('click', (e) => { if (e.target.closest('[data-logout]')) session.clear(); });

  const showError = (form, err) => {
    const box = $('[data-form-error]', form);
    const msg = err instanceof Error ? err.message : String(err);
    if (box) { box.textContent = msg; box.classList.remove('hidden'); } else alert(msg);
  };
  const busy = (form, on) => {
    const btn = $('[type="submit"]', form);
    if (!btn) return;
    btn.disabled = on;
    btn.classList.toggle('opacity-70', on);
    btn.setAttribute('aria-busy', String(on));
  };
  const onSubmit = (name, handler) => {
    const form = $(`form[data-api-form="${name}"]`);
    if (!form) return;
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      $('[data-form-error]', form)?.classList.add('hidden');
      if (!form.reportValidity()) return;
      busy(form, true);
      try { await handler(form); } catch (err) { showError(form, err); busy(form, false); }
    });
  };

  /* ---------------------------------------------------------------- auth */
  onSubmit('login', async (form) => {
    const res = await API.auth.login({ email: form.email.value.trim(), password: form.password.value });
    session.save(res.token, res.user);
    location.href = params.get('next') || session.homeFor(res.user.role);
  });
  onSubmit('admin-login', async (form) => {
    const res = await API.auth.login({ email: form.email.value.trim(), password: form.password.value });
    if (res.user.role !== 'admin') throw new Error('This account does not have admin access.');
    session.save(res.token, res.user);
    location.href = 'admin-dashboard.html';
  });
  onSubmit('register', async (form) => {
    const pw = form.password.value;
    if (pw !== form.confirm_password.value) throw new Error('The two passwords do not match.');
    const role = form.role.value;
    const res = await API.auth.register({
      fullName: form.fullname.value.trim(), email: form.email.value.trim(), password: pw, role,
      organization: role === 'organizer' ? form.organization.value.trim() : undefined,
    });
    session.save(res.token, res.user);
    location.href = role === 'attendee' ? 'index.html#events' : session.homeFor(role);
  });

  /* ---------------------------------------------------------------- home: event list */
  const eventCard = (e) => {
    const pct = Math.round((e.booked / e.capacity) * 100);
    const full = e.seatsLeft === 0;
    const seats = full ? '<span class="badge-bad">Fully booked</span>'
      : `<span class="text-xs font-medium ${e.seatsLeft < 15 ? 'text-warn' : 'text-brand'}">${e.seatsLeft} seats left</span>`;
    return `<article class="card group flex flex-col overflow-hidden transition hover:-translate-y-0.5 hover:border-line-strong" data-event data-category="${esc(e.category)}" data-search="${esc(e.title)} ${esc(e.location)}">
      <div class="event-img ${esc(e.tone)} h-40"><span class="badge-brand absolute left-3 top-3 z-10 bg-ink-900/80 text-txt">${CATEGORY[e.category] || esc(e.category)}</span></div>
      <div class="flex flex-1 flex-col p-5">
        <h3 class="text-lg font-semibold leading-snug">${esc(e.title)}</h3>
        <p class="mt-2 flex items-center gap-2 text-sm text-txt-muted">${ICON(P.calendar)} ${fmt.date(e.date)} · ${fmt.time(e.start)}</p>
        <p class="mt-1 flex items-center gap-2 text-sm text-txt-muted">${ICON(P.pin)} ${esc(e.location)}</p>
        <div class="mt-4 h-1.5 rounded-full bg-line" role="progressbar" aria-valuenow="${pct}" aria-valuemin="0" aria-valuemax="100" aria-label="Seats booked"><div class="h-full rounded-full ${full ? 'bg-bad-solid' : 'bg-brand'}" style="width:${pct}%"></div></div>
        <div class="mt-4 flex items-center justify-between gap-3 pt-1">${seats}
          <a href="event.html?id=${encodeURIComponent(e.id)}" class="${full ? 'btn-ghost' : 'btn-primary'} btn-sm">View details</a></div>
      </div></article>`;
  };
  if (page === 'index.html' || page === '') {
    const grid = $('#event-grid');
    if (grid) {
      API.events.list().then(({ events }) => {
        grid.innerHTML = events.map(eventCard).join('');
        $('#no-events')?.classList.toggle('hidden', events.length > 0);
        if (!document.getElementById('hero-phone')) animateIn($$('[data-event]', grid)); // home.js animates its own
      }).catch(() => { /* keep the static cards if the API is down */ });
    }
  }

  /* ---------------------------------------------------------------- event details + booking */
  if (page === 'event.html') {
    const id = params.get('id') || 'uiux';
    const form = $('form[data-api-form="booking"]');
    const set = (key, value) => $$(`[data-b="${key}"]`).forEach((el) => (el.textContent = value));
    if (form) {
      const who = user || null;
      if (who) { form.name.value = who.name; form.email.value = who.email; }
    }
    API.events.get(id).then(({ event: e }) => {
      document.title = `${e.title} · QRvent`;
      set('title', e.title);
      set('category', CATEGORY[e.category] || e.category);
      set('format', e.format);
      set('deadline', `Registration closes ${fmt.date(e.deadline).slice(0, 6)}`);
      set('meta-0', fmt.longDate(e.date));
      set('meta-1', `${fmt.time(e.start)} – ${fmt.time(e.end)}`);
      set('meta-2', e.location);
      set('meta-3', `Organized by ${e.organizer?.organization || e.organizer?.name || 'QRvent'}`);
      set('seats', `${e.seatsLeft} / ${e.capacity}`);
      set('description', e.description);
      set('max', e.maxPerBooking);
      const img = $('[data-b="image"]');
      if (img) img.className = `event-img ${e.tone} aspect-[16/8] rounded-2xl border border-line`;
      const bar = $('[data-b="seats-bar"]');
      if (bar) { const pct = Math.round((e.booked / e.capacity) * 100); bar.setAttribute('aria-valuenow', pct); bar.firstElementChild.style.width = `${pct}%`; }
      const list = $('#guest-list');
      if (list) list.dataset.max = e.maxPerBooking;
      if (e.seatsLeft === 0 && form) {
        const btn = $('[type="submit"]', form);
        btn.disabled = true;
        btn.textContent = 'Fully booked';
        btn.classList.add('opacity-60');
      }
    }).catch(() => {
      const main = $('#main');
      if (main) main.innerHTML = '<div class="py-24 text-center"><h1 class="text-2xl font-bold">Event not found</h1><p class="mt-2 text-txt-muted">It may have been removed.</p><a href="index.html#events" class="btn-primary mt-6">Browse events</a></div>';
    });

    onSubmit('booking', async (f) => {
      const attendees = [{ name: f.name.value.trim(), email: f.email.value.trim() }];
      $$('[data-guest]', f).forEach((row) => {
        attendees.push({ name: $('[name="guest_name[]"]', row).value.trim(), email: $('[name="guest_email[]"]', row).value.trim() });
      });
      if (!user) session.save(`guest.${Date.now()}`, { name: attendees[0].name, email: attendees[0].email, role: 'attendee' });
      const { booking } = await API.bookings.create(id, attendees);
      location.href = `booking-confirmed.html?booking=${encodeURIComponent(booking.id)}`;
    });
  }

  /* ---------------------------------------------------------------- booking confirmed */
  if (page === 'booking-confirmed.html' && params.get('booking')) {
    API.bookings.get(params.get('booking')).then(({ booking: b }) => {
      const e = b.event;
      const t = b.tickets;
      const set = (key, v) => $$(`[data-b="${key}"]`).forEach((el) => (el.textContent = v));
      const me = session.user();
      set('confirm-sub', `${t.length} ticket${t.length > 1 ? 's were' : ' was'} sent to ${me ? me.email : t[0].attendeeEmail}. Show the QR code at the entrance.`);
      set('title', e.title); set('total', t.length);
      set('date', fmt.date(e.date)); set('time', fmt.time(e.start)); set('location', e.location);
      const ticket = $('[data-ticket]');
      $('[data-t="name"]', ticket).textContent = t[0].attendeeName;
      $('[data-t="id"]', ticket).textContent = t[0].code;
      const qr = $('[data-qr]', ticket);
      qr.dataset.qr = t[0].code;
      window.qrventRenderQR?.(qr);
      const chips = $('[data-b="chips"]');
      if (chips) {
        chips.innerHTML = t.map((x, i) => `<button type="button" class="chip ${i === 0 ? 'border-brand bg-brand-soft text-brand' : ''}" data-ticket-choice data-name="${esc(x.attendeeName)}" data-id="${esc(x.code)}" data-index="${i + 1}" aria-pressed="${i === 0}">${esc(x.attendeeName)}${i === 0 ? ' (You)' : ''}</button>`).join('');
      }
      const ics = $('[data-b="ics"]');
      if (ics) {
        const stamp = (d, hm) => `${d.replace(/-/g, '')}T${hm.replace(':', '')}00`;
        Object.assign(ics.dataset, { title: e.title, location: e.location, start: stamp(e.date, e.start), end: stamp(e.date, e.end) });
      }
    }).catch(() => {});
  }

  /* ---------------------------------------------------------------- my tickets */
  if (page === 'my-tickets.html') {
    const up = $('#panel-up');
    const past = $('#panel-past');
    const today = new Date().toISOString().slice(0, 10);
    const row = (t, isPast) => {
      const e = t.event;
      const meta = `${fmt.date(e.date)} · ${fmt.time(e.start)} · ${e.location}`;
      const mine = (session.user()?.email || API.config.demoUserEmail).toLowerCase() === t.attendeeEmail.toLowerCase();
      const who = `${t.attendeeName}${mine ? ' (You)' : ' (Guest)'}`;
      let status = ['badge-ok', 'Not checked in'];
      if (t.checkedInAt) status = ['badge-ok', `Checked in ${fmt.clock(t.checkedInAt)}`];
      else if (e.status === 'pending') status = ['badge-warn', 'Awaiting approval'];
      else if (isPast) status = ['badge-bad', 'Missed'];
      const actions = isPast ? '<a href="index.html#events" class="btn-ghost btn-sm flex-1 sm:flex-none">Find similar events</a>'
        : `<button type="button" class="btn-primary btn-sm flex-1 sm:flex-none" data-show-qr data-event="${esc(e.title)}" data-meta="${esc(meta)}" data-name="${esc(who)}" data-id="${esc(t.code)}" data-status="${esc(t.checkedInAt ? 'Already checked in' : 'Valid · Not checked in')}" data-status-class="${t.checkedInAt ? 'badge-warn' : 'badge-ok'}">${ICON(P.qr)} Show QR</button>
           <a class="btn-ghost btn-sm flex-1 sm:flex-none" href="booking-confirmed.html?booking=${encodeURIComponent(t.bookingId)}">${ICON(P.download)} Ticket</a>`;
      return `<li class="card flex flex-col gap-4 p-3 sm:flex-row sm:items-center sm:p-4">
        <div class="event-img ${esc(e.tone)} h-28 w-full shrink-0 rounded-xl sm:h-20 sm:w-32" aria-hidden="true"></div>
        <div class="min-w-0 flex-1 px-1 sm:px-0">
          <div class="flex flex-wrap items-center gap-2"><h3 class="font-semibold">${esc(e.title)}</h3><span class="${status[0]}">${status[1]}</span></div>
          <p class="mt-1 text-sm text-txt-muted">${esc(meta)}</p>
          <p class="mt-1 text-sm text-txt-sub">Ticket for ${esc(who)} · <span class="font-mono text-xs">${esc(t.code)}</span></p>
        </div>
        <div class="flex gap-2 px-1 pb-1 sm:px-0 sm:pb-0">${actions}</div></li>`;
    };
    const empty = (msg) => `<li class="card p-8 text-center text-txt-muted">${msg}</li>`;
    API.tickets.mine().then(({ tickets }) => {
      const upcoming = tickets.filter((t) => t.event.date >= today);
      const old = tickets.filter((t) => t.event.date < today).reverse();
      up.innerHTML = upcoming.length ? upcoming.map((t) => row(t, false)).join('') : empty('No upcoming tickets yet. <a class="font-semibold text-brand hover:underline" href="index.html#events">Browse events</a>');
      past.innerHTML = old.length ? old.map((t) => row(t, true)).join('') : empty('Events you attended will appear here.');
      $$('[data-b="count-up"]').forEach((el) => (el.textContent = upcoming.length));
      $$('[data-b="count-past"]').forEach((el) => (el.textContent = old.length));
      animateIn($$('li', up));
    }).catch(() => {});
  }

  /* ---------------------------------------------------------------- organizer: registrations */
  if (page === 'org-registrations.html') {
    const select = $('#regs-event');
    const tbody = $('#regs tbody');
    const load = () => API.organizer.registrations(select.value).then(({ event: e, registrations: list }) => {
      const set = (k, v) => $$(`[data-b="${k}"]`).forEach((el) => (el.textContent = v));
      set('st-reg', e.booked); set('st-in', e.checkedIn); set('st-out', e.booked - e.checkedIn); set('st-left', e.seatsLeft); set('reg-total', e.booked);
      const btn = $('[data-export-csv="regs"]');
      if (btn) btn.dataset.filename = `registrations-${e.id}.csv`;
      tbody.innerHTML = list.map((t, i) => {
        const ini = t.attendeeName.split(/\s+/).map((w) => w[0]).join('').slice(0, 2).toUpperCase();
        const status = t.checkedInAt ? ['checked', 'badge-ok', `Checked in ${fmt.clock(t.checkedInAt)}`] : ['pending', 'badge-warn', 'Not checked in'];
        return `<tr class="border-t border-line transition-colors hover:bg-ink-600/60" data-status="${status[0]}" data-search="${esc(`${t.attendeeName} ${t.attendeeEmail} ${t.code} ${t.bookedByName}`)}">
          <td class="whitespace-nowrap px-4 py-3.5">${i + 1}</td>
          <td class="whitespace-nowrap px-4 py-3.5"><div class="flex items-center gap-3"><span class="grid h-8 w-8 shrink-0 place-items-center rounded-full bg-ink-500 text-xs font-bold text-txt-sub" aria-hidden="true" data-no-csv>${ini}</span><span><span class="block font-medium">${esc(t.attendeeName)}</span><span class="block text-xs text-txt-muted"> ${esc(t.attendeeEmail)}</span></span></div></td>
          <td class="whitespace-nowrap px-4 py-3.5">${esc(t.bookedByName)}</td>
          <td class="whitespace-nowrap px-4 py-3.5"><span class="font-mono text-xs">${esc(t.code)}</span></td>
          <td class="whitespace-nowrap px-4 py-3.5">${fmt.date(t.createdAt)}</td>
          <td class="whitespace-nowrap px-4 py-3.5"><span class="${status[1]}">${status[2]}</span></td>
          <td class="whitespace-nowrap px-4 py-3.5"><a class="btn-ghost btn-sm" href="booking-confirmed.html?booking=${encodeURIComponent(t.bookingId)}">View</a></td></tr>`;
      }).join('') || '<tr><td colspan="7" class="px-4 py-10 text-center text-txt-muted">No registrations yet.</td></tr>';
      $$('[data-count-for="regs"]').forEach((el) => (el.textContent = list.length));
      $('[data-table-search="regs"]')?.dispatchEvent(new Event('input'));
    }).catch(() => {});
    select?.addEventListener('change', load);
    if (select) load();
  }

  /* ---------------------------------------------------------------- organizer: scanner counter */
  if (page === 'org-scanner.html') {
    const select = $('#scan-event');
    const refresh = () => API.organizer.registrations(select.value).then(({ event: e }) => {
      $$('[data-checkin-count]').forEach((el) => (el.textContent = e.checkedIn));
      $$('[data-registered-count]').forEach((el) => (el.textContent = e.booked));
    }).catch(() => {});
    select?.addEventListener('change', refresh);
    if (select) refresh();
    window.qrventScanRefresh = refresh;
  }
})();
