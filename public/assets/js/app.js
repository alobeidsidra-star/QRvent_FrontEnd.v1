/* QRvent — organizer & admin pages (sidebar, tables, CSV, approvals, scanner)
 * Front-end only. Places that will call the backend API are marked  // API:
 */
(function () {
  'use strict';

  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];

  /* ---------- Toasts ---------- */
  const TOAST_TONES = { ok: 'border-ok-solid/40', bad: 'border-bad-solid/50', warn: 'border-warn-solid/50', info: 'border-line-strong' };
  function toast(message, tone = 'info') {
    const box = $('#toasts');
    if (!box || !message) return;
    const el = document.createElement('div');
    el.className = `pointer-events-auto rounded-xl border ${TOAST_TONES[tone] || TOAST_TONES.info} bg-ink-700 px-4 py-3 text-sm shadow-2xl transition duration-300`;
    el.textContent = message;
    box.appendChild(el);
    setTimeout(() => { el.style.opacity = '0'; el.style.transform = 'translateY(8px)'; }, 3200);
    setTimeout(() => el.remove(), 3600);
  }
  window.qrventToast = toast;
  $$('[data-toast-msg]').forEach((b) => b.addEventListener('click', () => {
    if (b.dataset.toastMsg) toast(b.dataset.toastMsg, b.dataset.toastTone);
  }));

  /* ---------- Sidebar drawer (mobile) ---------- */
  const sidebar = $('#sidebar');
  const backdrop = $('#sidebar-backdrop');
  const openBtn = $('[data-sidebar-open]');
  const setSidebar = (open) => {
    if (!sidebar) return;
    sidebar.classList.toggle('-translate-x-full', !open);
    backdrop.classList.toggle('hidden', !open);
    openBtn?.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
  };
  openBtn?.addEventListener('click', () => setSidebar(true));
  $('[data-sidebar-close]')?.addEventListener('click', () => setSidebar(false));
  backdrop?.addEventListener('click', () => setSidebar(false));
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') setSidebar(false); });

  /* ---------- Table search + status filter ---------- */
  const refreshTable = (id) => {
    const table = document.getElementById(id);
    if (!table) return;
    const q = ($(`[data-table-search="${id}"]`)?.value || '').trim().toLowerCase();
    const status = $(`[data-table-filter="${id}"]`)?.value || '';
    let shown = 0;
    $$('tbody tr', table).forEach((row) => {
      const text = (row.dataset.search || row.textContent).toLowerCase();
      const ok = text.includes(q) && (!status || row.dataset.status === status);
      row.classList.toggle('hidden', !ok);
      if (ok) shown++;
    });
    $$(`[data-count-for="${id}"]`).forEach((el) => (el.textContent = shown));
  };
  $$('[data-table-search]').forEach((i) => i.addEventListener('input', () => refreshTable(i.dataset.tableSearch)));
  $$('[data-table-filter]').forEach((s) => s.addEventListener('change', () => refreshTable(s.dataset.tableFilter)));

  /* ---------- CSV export (real download of the visible table rows) ---------- */
  const csvCell = (v) => `"${String(v).replace(/\s+/g, ' ').trim().replace(/"/g, '""')}"`;
  $$('[data-export-csv]').forEach((btn) => btn.addEventListener('click', () => {
    const table = document.getElementById(btn.dataset.exportCsv);
    if (!table) return;
    const heads = $$('thead th', table);
    const keep = heads.map((th) => !th.hasAttribute('data-no-export'));
    const lines = [heads.filter((_, i) => keep[i]).map((th) => csvCell(th.textContent)).join(',')];
    $$('tbody tr', table).filter((r) => !r.classList.contains('hidden')).forEach((r) => {
      lines.push($$('td', r).filter((_, i) => keep[i]).map((td) => {
        const copy = td.cloneNode(true);
        copy.querySelectorAll('[data-no-csv]').forEach((n) => n.remove());
        return csvCell(copy.textContent);
      }).join(','));
    });
    // API: later, request the full list from the server (e.g. GET /api/events/:id/attendance.csv)
    const blob = new Blob(['﻿' + lines.join('\r\n')], { type: 'text/csv;charset=utf-8' });
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = btn.dataset.filename || 'qrvent-export.csv';
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
    toast(`Exported ${lines.length - 1} rows to ${a.download}`, 'ok');
  }));

  /* ---------- Badges ---------- */
  const BADGE = { ok: 'badge-ok', warn: 'badge-warn', bad: 'badge-bad' };
  const setBadge = (badge, label, tone) => {
    if (!badge) return;
    badge.textContent = label;
    badge.className = BADGE[tone];
    badge.setAttribute('data-status-badge', '');
  };

  /* ---------- Approve / reject (events, organizers) ---------- */
  document.addEventListener('click', (e) => {
    const btn = e.target.closest('[data-decide]');
    if (!btn) return;
    const approve = btn.dataset.decide === 'approve';
    const item = btn.closest('[data-decision-item]') || btn.closest('tr');
    const verify = btn.textContent.trim() === 'Verify';
    // API: POST /api/admin/events/:id/approve  or  /reject
    setBadge($('[data-status-badge]', item.closest('tr') || item), approve ? (verify ? 'Active' : 'Approved') : 'Rejected', approve ? 'ok' : 'bad');
    const actions = btn.closest('[data-decision-actions]');
    if (actions) actions.innerHTML = `<span class="text-xs text-txt-muted">${approve ? 'Approved' : 'Rejected'} just now</span>`;
    toast(`${btn.dataset.name || 'Item'} ${approve ? (verify ? 'verified' : 'approved') : 'rejected'} — organizer notified.`, approve ? 'ok' : 'bad');
  });

  /* ---------- Suspend / restore ---------- */
  $$('[data-toggle-status]').forEach((btn) => {
    let on = !btn.hasAttribute('data-start-off');
    btn.addEventListener('click', () => {
      on = !on;
      const row = btn.closest('tr');
      setBadge($('[data-status-badge]', row), on ? btn.dataset.on : btn.dataset.off, on ? 'ok' : 'bad');
      if (row) row.dataset.status = (on ? btn.dataset.on : btn.dataset.off).toLowerCase();
      btn.textContent = on ? btn.dataset.labelOn : btn.dataset.labelOff;
      toast(on ? 'Access restored.' : 'Suspended — they can no longer publish or sign in.', on ? 'ok' : 'warn');
    });
  });

  /* ---------- Review page ---------- */
  const review = $('[data-review-form]');
  if (review) {
    $$('[data-review]', review).forEach((btn) => btn.addEventListener('click', () => {
      const note = $('#note', review);
      if (btn.dataset.review === 'reject' && !note.value.trim()) {
        note.focus();
        note.classList.add('border-bad-solid');
        toast('Add a note so the organizer knows what to change.', 'warn');
        return;
      }
      // API: POST decision + note
      toast(btn.dataset.review === 'approve' ? 'Event approved and published.' : 'Event rejected — note sent to organizer.', btn.dataset.review === 'approve' ? 'ok' : 'bad');
      setTimeout(() => { window.location.href = 'admin-approvals.html'; }, 1200);
    }));
  }

  /* ---------- Switches ---------- */
  $$('[data-switch]').forEach((sw) => sw.addEventListener('click', () => {
    const on = sw.getAttribute('aria-checked') !== 'true';
    sw.setAttribute('aria-checked', String(on));
    sw.classList.toggle('bg-brand', on);
    sw.classList.toggle('bg-line-strong', !on);
    sw.firstElementChild.classList.toggle('translate-x-5', on);
  }));

  /* ---------- Image upload preview ---------- */
  $$('input[type="file"][data-preview]').forEach((input) => input.addEventListener('change', () => {
    const file = input.files && input.files[0];
    const img = document.getElementById(input.dataset.preview);
    if (!file || !img) return;
    if (file.size > 5 * 1024 * 1024) { toast('Image is larger than 5 MB.', 'warn'); input.value = ''; return; }
    img.src = URL.createObjectURL(file);
    img.classList.remove('hidden');
    img.parentElement.querySelector('[data-upload-hint]')?.classList.add('opacity-0');
  }));

  /* ---------- Invite assistant ---------- */
  $$('form[data-invite]').forEach((form) => form.addEventListener('submit', (e) => {
    e.preventDefault();
    if (!form.reportValidity()) return;
    const email = form.email.value.trim();
    const tbody = $('#assistants tbody');
    // API: POST /api/events/:id/assistants
    if (tbody) {
      const tr = document.createElement('tr');
      tr.className = 'border-t border-line';
      const name = email.split('@')[0];
      tr.innerHTML = `<td class="px-4 py-3.5"><div class="flex items-center gap-3"><span class="grid h-8 w-8 place-items-center rounded-full bg-ink-500 text-xs font-bold text-txt-sub">${name.slice(0, 2).toUpperCase()}</span><span><span class="block font-medium">${name}</span><span class="block text-xs text-txt-muted">${email}</span></span></div></td>
        <td class="px-4 py-3.5">${form.event.selectedOptions[0].text}</td><td class="px-4 py-3.5 text-txt-sub">Scan only</td>
        <td class="px-4 py-3.5"><span class="badge-warn">Invited</span></td><td class="px-4 py-3.5"><span class="text-xs text-txt-muted">Invite sent</span></td>`;
      tbody.prepend(tr);
    }
    toast(`Invite sent to ${email}.`, 'ok');
    form.reset();
  }));

  /* ======================================================================
   * Scanner — camera (html5-qrcode) + manual code entry
   * Demo validation runs in the browser. // API: POST /api/checkin { token }
   * ====================================================================== */
  const result = $('#scan-result');
  if (result) {
    const STATES = {
      valid: { cls: 'border-ok-solid bg-ok-bg/50', ic: 'bg-ok-solid', title: 'Valid — checked in', path: 'M20 6 9 17l-5-5', color: 'text-ok' },
      duplicate: { cls: 'border-warn-solid bg-warn-bg/50', ic: 'bg-warn-solid', title: 'Already checked in', path: 'M12 8v5M12 17h.01', color: 'text-warn' },
      invalid: { cls: 'border-bad-solid bg-bad-bg/50', ic: 'bg-bad-solid', title: 'Invalid ticket', path: 'M18 6 6 18M6 6l12 12', color: 'text-bad' },
    };
    const counter = $('[data-checkin-count]');
    const recent = $('#recent-scans');
    const now = () => new Date().toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' });
    let lastCode = '';
    let lastAt = 0;

    const show = (state, heading, line1, line2) => {
      const s = STATES[state];
      const body = $('[data-result-body]', result);
      body.className = `mt-4 flex items-center gap-4 rounded-xl border p-4 ${s.cls}`;
      body.innerHTML = `<span class="scan-pop grid h-12 w-12 shrink-0 place-items-center rounded-full ${s.ic} text-white"><svg class="h-6 w-6" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path class="draw-path" d="${s.path}"/></svg></span>
        <div><p class="font-bold ${s.color}">${s.title}</p><p class="font-medium">${heading}</p><p class="text-sm text-txt-sub">${line1}</p><p class="text-xs text-txt-muted">${line2}</p></div>`;
      feedback(state, body);
      if (recent) {
        if (recent.querySelector('.text-txt-muted:only-child')) recent.innerHTML = '';
        const li = document.createElement('li');
        li.className = 'flex items-center justify-between gap-3 py-3';
        li.innerHTML = `<span class="truncate">${heading}</span><span class="${BADGE[state === 'valid' ? 'ok' : state === 'duplicate' ? 'warn' : 'bad']}">${s.title.split(' —')[0]}</span>`;
        recent.prepend(li);
        while (recent.children.length > 6) recent.lastElementChild.remove();
      }
    };

    /* Feedback the door staff can read at a glance (styles in moments.css):
     * valid → green flash over the camera + the check draws itself + one short buzz and a high beep
     * already used → amber shake + three buzzes · invalid → red pulse + long buzz and a low tone */
    let audio = null;
    const beep = (state) => {
      try {
        audio = audio || new (window.AudioContext || window.webkitAudioContext)();
        const notes = state === 'valid' ? [[880, 0, 0.12], [1320, 0.12, 0.16]] : state === 'duplicate' ? [[440, 0, 0.12], [440, 0.18, 0.12]] : [[180, 0, 0.35]];
        notes.forEach(([f, at, len]) => {
          const o = audio.createOscillator();
          const g = audio.createGain();
          o.type = state === 'invalid' ? 'sawtooth' : 'sine';
          o.frequency.value = f;
          const t0 = audio.currentTime + at;
          g.gain.setValueAtTime(0.0001, t0);
          g.gain.exponentialRampToValueAtTime(0.18, t0 + 0.01);
          g.gain.exponentialRampToValueAtTime(0.0001, t0 + len);
          o.connect(g).connect(audio.destination);
          o.start(t0); o.stop(t0 + len + 0.02);
        });
      } catch (_) { /* no sound support — fine */ }
    };
    const feedback = (state, body) => {
      const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      if (!reduce) {
        const extra = state === 'duplicate' ? 'scan-shake' : state === 'invalid' ? 'scan-pulse' : '';
        if (extra) { void body.offsetWidth; body.classList.add(extra); }
        const box = $('#reader')?.parentElement;
        if (box) {
          let flash = $('.scan-flash', box);
          if (!flash) { flash = document.createElement('div'); box.appendChild(flash); }
          flash.className = `scan-flash ${state}`;
          void flash.offsetWidth; // restart the animation for back-to-back scans
          flash.classList.add('go');
        }
      }
      if (navigator.vibrate) navigator.vibrate(state === 'valid' ? 80 : state === 'duplicate' ? [60, 60, 60, 60, 60] : [250, 80, 250]);
      beep(state);
    };

    const checkIn = async (raw) => {
      const code = String(raw || '').trim().toUpperCase();
      if (!code) return;
      // the camera reports the same code many times per second — ignore repeats for 2.5 s
      if (code === lastCode && Date.now() - lastAt < 2500) return;
      lastCode = code; lastAt = Date.now();
      const eventId = $('#scan-event')?.value || 'uiux';
      try {
        const res = window.QRventAPI
          ? await window.QRventAPI.checkin.scan(eventId, code)
          : { status: 'invalid', message: 'Scanner offline.' };
        const t = res.ticket;
        if (res.status === 'valid') {
          show('valid', t.attendeeName, `Checked in at ${now()}`, `Ticket ${t.code}`);
          window.qrventScanRefresh?.();
        } else if (res.status === 'duplicate') {
          const first = t.checkedInAt ? new Date(t.checkedInAt).toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' }) : 'earlier';
          show('duplicate', t.attendeeName, `First scanned at ${first} · ${t.gate || 'Gate A'}`, `Ticket ${t.code} — duplicate entry blocked.`);
        } else {
          show('invalid', t ? t.attendeeName : 'Unknown ticket', res.message || `Code ${code} is not valid for this event.`, 'Check the event, or ask the attendee to open My Tickets.');
        }
      } catch (err) {
        toast(err.message || 'Check-in failed — try again.', 'bad');
      }
    };

    $('#manual-form')?.addEventListener('submit', (e) => {
      e.preventDefault();
      checkIn($('#manual-code').value);
      $('#manual-code').select();
    });
    $$('[data-fill-code]').forEach((b) => b.addEventListener('click', () => {
      $('#manual-code').value = b.dataset.fillCode;
      lastCode = '';
      checkIn(b.dataset.fillCode);
    }));

    // Camera
    const startBtn = $('#start-camera');
    const stopBtn = $('#stop-camera');
    const idle = $('#camera-idle');
    let scanner = null;
    const stopCamera = async () => {
      if (scanner) { try { await scanner.stop(); scanner.clear(); } catch (_) { /* already stopped */ } }
      scanner = null;
      idle.classList.remove('hidden');
      $('#scan-frame')?.classList.add('hidden');
      startBtn.classList.remove('hidden');
      stopBtn.classList.add('hidden');
    };
    startBtn?.addEventListener('click', async () => {
      if (!window.Html5Qrcode) { toast('Scanner library did not load — check your internet connection.', 'bad'); return; }
      try {
        scanner = new window.Html5Qrcode('reader', { verbose: false });
        await scanner.start({ facingMode: 'environment' }, { fps: 10, qrbox: (w, h) => { const s = Math.floor(Math.min(w, h) * 0.64); return { width: s, height: s }; } },
          (text) => checkIn(text), () => {});
        idle.classList.add('hidden');
        $('#scan-frame')?.classList.remove('hidden');
        startBtn.classList.add('hidden');
        stopBtn.classList.remove('hidden');
      } catch (err) {
        scanner = null;
        toast('Could not open the camera. Allow camera access, and open the page through Live Server or https.', 'bad');
      }
    });
    stopBtn?.addEventListener('click', stopCamera);
    window.addEventListener('pagehide', stopCamera);
  }
})();
