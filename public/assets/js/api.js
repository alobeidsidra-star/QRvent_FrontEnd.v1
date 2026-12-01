/* QRvent — API client
 * ---------------------------------------------------------------------------
 * Every page talks to the backend ONLY through this file (window.QRventAPI).
 *
 *   useMock: true   → demo mode: data lives in this browser (localStorage), no server needed
 *   useMock: false  → real mode: calls the Node/Express API described in API.md
 *
 * When the backend is ready, set useMock to false (and baseUrl if the API runs elsewhere).
 * Both modes return exactly the same shapes, so no page code has to change.
 */
(function () {
  'use strict';

  const CONFIG = {
    useMock: true,
    baseUrl: '/api', // e.g. 'http://localhost:3000/api' if the API runs on another port
    demoUserEmail: 'sidra@example.com', // whose tickets "My Tickets" shows when nobody is logged in (demo only)
  };

  const TOKEN_KEY = 'qrvent.token';
  const USER_KEY = 'qrvent.user';
  const DB_KEY = 'qrvent.demo-db.v1';

  class ApiError extends Error {
    constructor(message, status = 0, code = 'error') { super(message); this.status = status; this.code = code; }
  }

  const store = {
    get(key, fallback = null) { try { const v = localStorage.getItem(key); return v ? JSON.parse(v) : fallback; } catch (_) { return fallback; } },
    set(key, value) { try { localStorage.setItem(key, JSON.stringify(value)); } catch (_) { /* private mode */ } },
    remove(key) { try { localStorage.removeItem(key); } catch (_) { /* private mode */ } },
  };

  /* ---------------------------------------------------------------- session */
  const session = {
    user: () => store.get(USER_KEY),
    token: () => store.get(TOKEN_KEY),
    save(token, user) { store.set(TOKEN_KEY, token); store.set(USER_KEY, user); },
    clear() { store.remove(TOKEN_KEY); store.remove(USER_KEY); },
    homeFor(role) { return role === 'admin' ? 'admin-dashboard.html' : role === 'organizer' ? 'org-dashboard.html' : 'my-tickets.html'; },
  };

  /* ================================================================ REAL MODE */
  async function http(method, path, body) {
    const headers = { Accept: 'application/json' };
    if (body !== undefined) headers['Content-Type'] = 'application/json';
    const token = session.token();
    if (token) headers.Authorization = `Bearer ${token}`;
    let res;
    try {
      res = await fetch(CONFIG.baseUrl + path, { method, headers, body: body === undefined ? undefined : JSON.stringify(body) });
    } catch (_) {
      throw new ApiError('Cannot reach the server. Check your connection and try again.', 0, 'network');
    }
    const data = res.status === 204 ? null : await res.json().catch(() => null);
    if (res.status === 401) session.clear();
    if (!res.ok) throw new ApiError((data && data.message) || `Request failed (${res.status})`, res.status, data && data.code);
    return data;
  }
  const qs = (params = {}) => {
    const s = new URLSearchParams(Object.entries(params).filter(([, v]) => v !== undefined && v !== '' && v !== null)).toString();
    return s ? `?${s}` : '';
  };

  const real = {
    auth: {
      register: (payload) => http('POST', '/auth/register', payload),
      login: (payload) => http('POST', '/auth/login', payload),
      me: () => http('GET', '/auth/me'),
    },
    events: {
      list: (params) => http('GET', `/events${qs(params)}`),
      get: (id) => http('GET', `/events/${encodeURIComponent(id)}`),
      create: (payload) => http('POST', '/events', payload),
      mine: () => http('GET', '/organizer/events'),
    },
    bookings: {
      create: (eventId, attendees) => http('POST', `/events/${encodeURIComponent(eventId)}/bookings`, { attendees }),
      get: (id) => http('GET', `/bookings/${encodeURIComponent(id)}`),
    },
    tickets: { mine: () => http('GET', '/tickets/me') },
    checkin: { scan: (eventId, token) => http('POST', '/checkin', { eventId, token }) },
    organizer: {
      registrations: (eventId) => http('GET', `/events/${encodeURIComponent(eventId)}/registrations`),
      assistants: (eventId) => http('GET', `/events/${encodeURIComponent(eventId)}/assistants`),
      inviteAssistant: (eventId, email) => http('POST', `/events/${encodeURIComponent(eventId)}/assistants`, { email }),
    },
    admin: {
      events: (status) => http('GET', `/admin/events${qs({ status })}`),
      decide: (eventId, decision, note) => http('POST', `/admin/events/${encodeURIComponent(eventId)}/decision`, { decision, note }),
    },
  };

  /* ================================================================ MOCK MODE */
  const SEED_EVENTS = [
    ['uiux', 'UI/UX Design Workshop', 'workshop', 'On-site', '2026-11-20', '10:00', '14:00', 'Istanbul, Turkey', 100, 59, 32, '', 'Join our interactive workshop to learn the latest UI/UX design principles, tools and best practices. We will go from user research to wireframes and a clickable prototype in Figma.'],
    ['prog', 'Programming Course EXP', 'course', 'Online', '2026-12-05', '13:00', '16:00', 'Online', 80, 22, 0, 'purple', 'A hands-on programming course for beginners: variables, loops, functions and a small final project.'],
    ['ai', 'AI & Technology Summit', 'conference', 'On-site', '2026-12-12', '09:30', '17:00', 'Gaziantep, Turkey', 300, 160, 0, 'teal', 'A full-day summit on applied AI with industry talks, a student project showcase and hands-on sessions.'],
    ['cyber', 'Cybersecurity Workshop', 'workshop', 'On-site', '2026-12-18', '11:00', '15:00', 'HKU Campus · Hall B', 60, 51, 0, 'orange', 'Learn how attacks work and how to defend against them, with live capture-the-flag exercises.'],
    ['mobile', 'Mobile Development Bootcamp', 'course', 'Online', '2027-01-09', '10:00', '15:00', 'Online', 50, 50, 0, 'purple', 'Build and ship a small mobile app in one intensive day.'],
    ['career', 'Engineering Career Seminar', 'seminar', 'On-site', '2027-01-15', '14:00', '17:00', 'HKU Campus · Main Hall', 250, 40, 0, '', 'Meet engineers from local companies, learn about internships and get your CV reviewed.'],
  ];
  // [code, eventId, attendee name, attendee email, booked by email, booked by name, checked in at]
  const SEED_TICKETS = [
    ['QRV-7F3K-92XA', 'uiux', 'Ali Obeid', 'ali@example.com', 'ali@example.com', 'Ali Obeid', '2026-11-20T09:58:00'],
    ['QRV-2M8P-17KE', 'uiux', 'Sara Ahmed', 'sara@example.com', 'sara@example.com', 'Sara Ahmed', '2026-11-20T09:48:00'],
    ['QRV-S1DR-4X26', 'uiux', 'Sidra Alobeid', 'sidra@example.com', 'sidra@example.com', 'Sidra Alobeid', null],
    ['QRV-9X1C-44BT', 'uiux', 'Omar Khaled', 'omar@example.com', 'sidra@example.com', 'Sidra Alobeid', null],
    ['QRV-4B7Q-61MD', 'uiux', 'Lana Shami', 'lana@example.com', 'sidra@example.com', 'Sidra Alobeid', '2026-11-20T10:15:00'],
    ['QRV-6T3R-08NV', 'uiux', 'Mohammad Kamal', 'kamal@example.com', 'kamal@example.com', 'Mohammad Kamal', null],
    ['QRV-1C5H-77QW', 'uiux', 'Rana Yousef', 'rana@example.com', 'rana@example.com', 'Rana Yousef', null],
    ['QRV-8K2D-30LA', 'uiux', 'Ahmad Nasser', 'ahmad@example.com', 'ahmad@example.com', 'Ahmad Nasser', '2026-11-20T10:21:00'],
    ['QRV-2M8P-17KF', 'prog', 'Sidra Alobeid', 'sidra@example.com', 'sidra@example.com', 'Sidra Alobeid', null],
  ];

  function seed() {
    const events = {};
    SEED_EVENTS.forEach(([id, title, category, format, date, start, end, location, capacity, baseBooked, baseChecked, tone, description]) => {
      events[id] = {
        id, title, category, format, date, start, end, location, capacity, tone, description,
        maxPerBooking: 5, deadline: date, status: 'approved',
        organizer: { name: 'Sidra Alobeid', organization: 'HKU Design Club' },
        _baseBooked: baseBooked, _baseChecked: baseChecked,
      };
    });
    const tickets = {};
    SEED_TICKETS.forEach(([code, eventId, name, email, by, byName, at], i) => {
      tickets[code] = { code, eventId, attendeeName: name, attendeeEmail: email, bookedBy: by, bookedByName: byName,
        bookingId: `BK-SEED-${i}`, createdAt: '2026-10-2' + (i % 6) + 'T12:00:00', checkedInAt: at, gate: at ? 'Gate A' : null };
    });
    return { events, tickets, bookings: {}, users: {} };
  }
  const db = () => store.get(DB_KEY) || seed();
  const save = (data) => store.set(DB_KEY, data);
  const delay = (v) => new Promise((resolve) => setTimeout(() => resolve(JSON.parse(JSON.stringify(v))), 120));
  const fail = (msg, status = 400, code = 'error') => Promise.reject(new ApiError(msg, status, code));

  const nameFromEmail = (email) => email.split('@')[0].replace(/[._-]+/g, ' ').replace(/\b\w/g, (c) => c.toUpperCase());
  const roleFromEmail = (email) => (/admin/i.test(email) ? 'admin' : /org/i.test(email) ? 'organizer' : 'attendee');
  const newCode = (taken) => {
    const ABC = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
    let code;
    do {
      const part = () => Array.from({ length: 4 }, () => ABC[Math.floor(Math.random() * ABC.length)]).join('');
      code = `QRV-${part()}-${part()}`;
    } while (taken[code]);
    return code;
  };

  function publicEvent(e, data) {
    const own = Object.values(data.tickets).filter((t) => t.eventId === e.id);
    const booked = e._baseBooked + own.length;
    const checkedIn = e._baseChecked + own.filter((t) => t.checkedInAt).length;
    const { _baseBooked, _baseChecked, ...rest } = e;
    return { ...rest, booked, checkedIn, seatsLeft: Math.max(0, e.capacity - booked) };
  }
  const publicTicket = (t, data) => ({ ...t, event: data.events[t.eventId] ? publicEvent(data.events[t.eventId], data) : null });
  const issueSession = (user) => ({ token: `mock.${btoa(user.email)}`, user });

  const mock = {
    auth: {
      register({ fullName, email, password, role = 'attendee', organization }) {
        if (!email || !password) return fail('Email and password are required.', 422);
        const data = db();
        if (data.users[email]) return fail('An account with this email already exists.', 409, 'email_taken');
        const user = { id: `U-${Date.now()}`, name: fullName || nameFromEmail(email), email, role, organization: organization || null };
        data.users[email] = user;
        save(data);
        return delay(issueSession(user));
      },
      login({ email, password }) {
        if (!email || !password) return fail('Email and password are required.', 422);
        const data = db();
        const user = data.users[email] || { id: `U-${email}`, name: nameFromEmail(email), email, role: roleFromEmail(email) };
        return delay(issueSession(user));
      },
      me() { const u = session.user(); return u ? delay({ user: u }) : fail('Not signed in.', 401, 'unauthorized'); },
    },
    events: {
      list({ q = '', category = '' } = {}) {
        const data = db();
        const term = q.toLowerCase();
        const list = Object.values(data.events)
          .filter((e) => e.status === 'approved')
          .filter((e) => (!category || category === 'all' || e.category === category) && `${e.title} ${e.location}`.toLowerCase().includes(term))
          .sort((a, b) => a.date.localeCompare(b.date))
          .map((e) => publicEvent(e, data));
        return delay({ events: list });
      },
      get(id) {
        const data = db();
        return data.events[id] ? delay({ event: publicEvent(data.events[id], data) }) : fail('Event not found.', 404, 'not_found');
      },
      create(payload) {
        const data = db();
        const id = `ev-${Date.now()}`;
        data.events[id] = { ...payload, id, status: 'pending', organizer: { name: session.user()?.name || 'Organizer' }, _baseBooked: 0, _baseChecked: 0 };
        save(data);
        return delay({ event: publicEvent(data.events[id], data) });
      },
      mine() { const data = db(); return delay({ events: Object.values(data.events).map((e) => publicEvent(e, data)) }); },
    },
    bookings: {
      create(eventId, attendees) {
        const data = db();
        const ev = data.events[eventId];
        if (!ev) return fail('Event not found.', 404, 'not_found');
        if (!Array.isArray(attendees) || !attendees.length) return fail('Add at least one attendee.', 422);
        if (attendees.length > ev.maxPerBooking) return fail(`You can book up to ${ev.maxPerBooking} tickets at once.`, 422, 'too_many');
        const left = publicEvent(ev, data).seatsLeft;
        if (attendees.length > left) return fail(left ? `Only ${left} seats are left.` : 'This event is fully booked.', 409, 'sold_out');
        const emails = attendees.map((a) => a.email.toLowerCase());
        if (new Set(emails).size !== emails.length) return fail('Each attendee needs a different email.', 422, 'duplicate_email');
        const already = Object.values(data.tickets).find((t) => t.eventId === eventId && emails.includes(t.attendeeEmail.toLowerCase()));
        if (already) return fail(`${already.attendeeEmail} is already registered for this event.`, 409, 'already_registered');
        const user = session.user() || { email: attendees[0].email, name: attendees[0].name };
        const bookingId = `BK-${Date.now().toString(36).toUpperCase()}`;
        const codes = attendees.map((a) => {
          const code = newCode(data.tickets);
          data.tickets[code] = { code, eventId, attendeeName: a.name, attendeeEmail: a.email, bookedBy: user.email, bookedByName: user.name,
            bookingId, createdAt: new Date().toISOString(), checkedInAt: null, gate: null };
          return code;
        });
        data.bookings[bookingId] = { id: bookingId, eventId, codes, bookedBy: user.email, createdAt: new Date().toISOString() };
        save(data);
        return mock.bookings.get(bookingId);
      },
      get(id) {
        const data = db();
        const b = data.bookings[id];
        if (!b) return fail('Booking not found.', 404, 'not_found');
        return delay({ booking: { ...b, event: publicEvent(data.events[b.eventId], data), tickets: b.codes.map((c) => data.tickets[c]) } });
      },
    },
    tickets: {
      mine() {
        const data = db();
        const me = (session.user()?.email || CONFIG.demoUserEmail).toLowerCase();
        const list = Object.values(data.tickets)
          .filter((t) => t.bookedBy.toLowerCase() === me || t.attendeeEmail.toLowerCase() === me)
          .map((t) => publicTicket(t, data))
          .sort((a, b) => a.event.date.localeCompare(b.event.date));
        return delay({ tickets: list });
      },
    },
    checkin: {
      scan(eventId, token) {
        const data = db();
        const code = String(token || '').trim().toUpperCase();
        const t = data.tickets[code];
        if (!t) return delay({ status: 'invalid', reason: 'unknown', message: 'This code is not a QRvent ticket.' });
        if (t.eventId !== eventId) {
          return delay({ status: 'invalid', reason: 'wrong_event', message: `This ticket is for ${data.events[t.eventId]?.title || 'another event'}.`, ticket: t });
        }
        if (t.checkedInAt) return delay({ status: 'duplicate', ticket: t, message: 'Already checked in — duplicate entry blocked.' });
        t.checkedInAt = new Date().toISOString();
        t.gate = 'Gate A';
        save(data);
        return delay({ status: 'valid', ticket: t, event: publicEvent(data.events[eventId], data) });
      },
    },
    organizer: {
      registrations(eventId) {
        const data = db();
        const ev = data.events[eventId];
        if (!ev) return fail('Event not found.', 404, 'not_found');
        const list = Object.values(data.tickets).filter((t) => t.eventId === eventId).sort((a, b) => a.createdAt.localeCompare(b.createdAt));
        return delay({ event: publicEvent(ev, data), registrations: list });
      },
      assistants: () => delay({ assistants: [] }),
      inviteAssistant: (eventId, email) => delay({ assistant: { email, eventId, status: 'invited' } }),
    },
    admin: {
      events(status) { const data = db(); return delay({ events: Object.values(data.events).filter((e) => !status || e.status === status).map((e) => publicEvent(e, data)) }); },
      decide(eventId, decision, note) {
        const data = db();
        if (data.events[eventId]) { data.events[eventId].status = decision === 'approve' ? 'approved' : 'rejected'; data.events[eventId].reviewNote = note || null; save(data); }
        return delay({ ok: true });
      },
    },
  };

  /* ---------------------------------------------------------------- helpers for pages */
  const fmt = {
    date: (iso) => new Date(`${iso.slice(0, 10)}T12:00:00`).toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric' }),
    longDate: (iso) => new Date(`${iso.slice(0, 10)}T12:00:00`).toLocaleDateString('en-GB', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' }),
    time: (hhmm) => { const [h, m] = hhmm.split(':').map(Number); return `${((h + 11) % 12) + 1}:${String(m).padStart(2, '0')} ${h < 12 ? 'AM' : 'PM'}`; },
    clock: (iso) => new Date(iso).toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' }),
    esc: (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c])),
  };

  window.QRventAPI = {
    ...(CONFIG.useMock ? mock : real),
    config: CONFIG,
    session,
    fmt,
    ApiError,
    resetDemo() { store.remove(DB_KEY); session.clear(); },
  };
})();
