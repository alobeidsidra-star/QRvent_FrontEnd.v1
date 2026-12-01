# QRvent API — what the frontend expects

This is the contract between the frontend (`public/`) and the Node.js/Express backend.
The frontend calls these routes through `public/assets/js/api.js`. Today that file runs in
**demo mode** (`useMock: true`) with the same responses described here, so every page already works.
When these routes exist, set `useMock: false` in `api.js` and the pages use the real server.

## Basics

* Base URL: `/api` (Express serves `public/` with `app.use(express.static('public'))`, so the same origin works).
  If the API runs on another port, change `baseUrl` in `api.js` and enable CORS.
* JSON in, JSON out. Dates are ISO strings: `"2026-11-20"`, times are `"HH:MM"` (24 h), timestamps are full ISO.
* Auth: `Authorization: Bearer <JWT>` on every request after login. The JWT carries `{ id, role }`.
* Roles: `attendee`, `organizer`, `assistant` (scoped to events), `admin`.
* Errors: any non-2xx status with `{ "message": "Human readable text", "code": "machine_code" }`.
  The frontend shows `message` to the user. A `401` signs the user out.

## Objects

```jsonc
// User
{ "id": "u_12", "name": "Sidra Alobeid", "email": "sidra@example.com", "role": "attendee", "organization": null }

// Event
{
  "id": "uiux", "title": "UI/UX Design Workshop", "category": "workshop",   // workshop | course | seminar | conference | competition
  "format": "On-site", "date": "2026-11-20", "start": "10:00", "end": "14:00",
  "location": "Istanbul, Turkey", "description": "…", "tone": "",             // tone = banner colour: "" | purple | teal | orange
  "capacity": 100, "maxPerBooking": 5, "deadline": "2026-11-18",
  "status": "approved",                                                     // draft | pending | approved | rejected
  "organizer": { "name": "Sidra Alobeid", "organization": "HKU Design Club" },
  "booked": 68, "checkedIn": 36, "seatsLeft": 32                            // computed by the server
}

// Ticket  (one per attendee — the QR code encodes `code`)
{
  "code": "QRV-7F3K-92XA",            // the token in the QR. Must be unguessable (signed or random, no personal data)
  "eventId": "uiux", "bookingId": "BK-…",
  "attendeeName": "Ali Obeid", "attendeeEmail": "ali@example.com",
  "bookedBy": "ali@example.com", "bookedByName": "Ali Obeid",
  "createdAt": "2026-10-20T12:00:00Z", "checkedInAt": null, "gate": null,
  "event": { /* Event */ }            // included in GET /tickets/me
}
```

## Routes

### Auth

| Method & path | Body | Response | Notes |
|---|---|---|---|
| `POST /api/auth/register` | `{ fullName, email, password, role, organization? }` | `{ token, user }` | `role` is `attendee` or `organizer`. Hash passwords with bcrypt. `409 email_taken` if the email exists. New organizers may start as "pending verification". |
| `POST /api/auth/login` | `{ email, password }` | `{ token, user }` | `401` on wrong email/password. The page sends users to their dashboard by `user.role`. |
| `GET /api/auth/me` | — | `{ user }` | |

### Events (public)

| Method & path | Response | Notes |
|---|---|---|
| `GET /api/events?q=&category=` | `{ events: Event[] }` | Only `approved` events, sorted by date. |
| `GET /api/events/:id` | `{ event }` | `404 not_found`. |

### Bookings & tickets (attendee)

| Method & path | Body | Response | Rules the server must enforce |
|---|---|---|---|
| `POST /api/events/:id/bookings` | `{ attendees: [{ name, email }, …] }` | `{ booking }` (same shape as below) | 1 to `maxPerBooking` attendees · enough seats left (`409 sold_out`) · no attendee already registered for this event (`409 already_registered`) · emails unique within the booking · before `deadline`. Create **one ticket per attendee** with a unique `code`, and email each attendee. |
| `GET /api/bookings/:id` | — | `{ booking: { id, eventId, event, tickets: Ticket[], bookedBy, createdAt } }` | Only the person who booked, the event's organizer/assistants, or an admin. |
| `GET /api/tickets/me` | — | `{ tickets: Ticket[] }` | Tickets the user booked **or** is the attendee on, each with `event`. |

### Check-in (organizer + assistants)

| Method & path | Body | Response |
|---|---|---|
| `POST /api/checkin` | `{ eventId, token }` | `{ status: "valid" \| "duplicate" \| "invalid", ticket?, message?, reason? }` |

* `valid` → set `checkedInAt = now` and `gate`, return the updated `ticket`.
* `duplicate` → the ticket was already checked in. Return the `ticket` (with its first `checkedInAt`) and **do not change it**.
* `invalid` → unknown code (`reason: "unknown"`) or a ticket for another event (`reason: "wrong_event"`, include `message`).
* Do the check and the update in **one transaction** (`UPDATE … WHERE code = ? AND checked_in_at IS NULL`) so two scanners can never admit the same ticket twice.
* Only the event's organizer or its assistants may call this. Target: under 300 ms.

### Organizer

| Method & path | Body | Response |
|---|---|---|
| `GET /api/organizer/events` | — | `{ events: Event[] }` (all statuses, own events only) |
| `POST /api/events` | Event fields from *Create Event* | `{ event }` with `status: "pending"` |
| `GET /api/events/:id/registrations` | — | `{ event, registrations: Ticket[] }` |
| `GET /api/events/:id/attendance.csv` | — | `text/csv` download (name, email, booked by, ticket, checked in at, gate, scanned by) |
| `GET /api/events/:id/assistants` | — | `{ assistants: [{ id, name, email, status }] }` |
| `POST /api/events/:id/assistants` | `{ email }` | `{ assistant }` — sends an invite; assistant role can only scan |
| `DELETE /api/events/:id/assistants/:userId` | — | `204` |

### Admin

| Method & path | Body | Response |
|---|---|---|
| `GET /api/admin/events?status=pending` | — | `{ events: Event[] }` |
| `POST /api/admin/events/:id/decision` | `{ decision: "approve" \| "reject", note }` | `{ ok: true }` — `note` is required when rejecting; email the organizer |
| `GET /api/admin/organizers` | — | `{ organizers: [{ id, name, email, organization, events, joinedAt, status }] }` |
| `PATCH /api/admin/organizers/:id` | `{ status: "active" \| "suspended" }` | `{ organizer }` |

## Access matrix (from the proposal)

| Action | Organizer | Assistant | Attendee | Admin |
|---|---|---|---|---|
| Create / edit / delete own events | ✔ | ✘ | ✘ | — |
| Manage assistants | ✔ | ✘ | ✘ | — |
| Register & get tickets | ✔ | ✔ | ✔ | — |
| Scan & check in | ✔ | ✔ (assigned events) | ✘ | — |
| Dashboard & CSV export | ✔ | ✘ | ✘ | ✔ |
| Approve events, manage organizers | ✘ | ✘ | ✘ | ✔ |

## Trying it

In demo mode, data is saved in the browser. To start over, run `QRventAPI.resetDemo()` in the browser console and reload.
