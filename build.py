"""Generates the static attendee pages into ./public from shared partials.
Run:  python build.py
"""
import os

OUT = os.path.join(os.path.dirname(__file__), "public")

# ---------------------------------------------------------------- icons
I = {
    "calendar": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 1 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
    "ticket": '<path d="M3 9V6a1 1 0 0 1 1-1h16a1 1 0 0 1 1 1v3a3 3 0 0 0 0 6v3a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1v-3a3 3 0 0 0 0-6z"/><path d="M13 5v2M13 17v2M13 11v2"/>',
    "qr": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3h-3zM20 14v.01M14 20h.01M17 20h4v-3"/>',
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
    "x": '<path d="M18 6 6 18M6 6l12 12"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "back": '<path d="M19 12H5M11 18l-6-6 6-6"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "download": '<path d="M12 3v12M7 10l5 5 5-5M5 21h14"/>',
    "home": '<path d="M3 11 12 3l9 8v10a1 1 0 0 1-1 1h-5v-7H9v7H4a1 1 0 0 1-1-1z"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "grid": '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
    "edit": '<path d="M12 20h9M16.5 3.5a2.1 2.1 0 1 1 3 3L7 19l-4 1 1-4z"/>',
    "shield": '<path d="M12 3 4 6v6c0 5 3.5 8 8 9 4.5-1 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "scan": '<path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3M7 12h10"/>',
    "chart": '<path d="M3 3v18h18"/><path d="m7 15 4-4 3 3 5-6"/>',
    "settings": '<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
    "logout": '<path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4M16 17l5-5-5-5M21 12H9"/>',
    "bell": '<path d="M18 8a6 6 0 1 0-12 0c0 7-3 9-3 9h18s-3-2-3-9M13.7 21a2 2 0 0 1-3.4 0"/>',
    "approve": '<circle cx="12" cy="12" r="9"/><path d="m8 12 3 3 5-6"/>',
    "camera": '<path d="M4 7h3l2-3h6l2 3h3a1 1 0 0 1 1 1v11a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V8a1 1 0 0 1 1-1z"/><circle cx="12" cy="13" r="4"/>',
    "upload": '<path d="M12 16V4M7 9l5-5 5 5M5 20h14"/>',
    "eye": '<path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "alert": '<path d="M12 3 2 21h20z"/><path d="M12 10v4M12 18h.01"/>',
}


def icon(name, cls="h-5 w-5"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>')


# ---------------------------------------------------------------- head
COMPONENTS = ""  # shared styles now live in public/assets/css/styles.css


def head(title, desc="QRvent — web-based event management and QR code attendance."):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} · QRvent</title>
  <meta name="description" content="{desc}">
  <meta name="theme-color" content="#0C1527">
  <link rel="icon" type="image/svg+xml" href="assets/img/favicon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <!-- Shared styles for every page — edit assets/css/styles.css -->
  <link rel="stylesheet" href="assets/css/styles.css">
  <!-- Tailwind utility classes (p-6, mt-4, grid…) + QRvent colours from tw-config.js -->
  <script src="https://cdn.tailwindcss.com"></script>
  <script src="assets/js/tw-config.js"></script>
  <!-- Page transitions, ticket printing, scanner feedback — edit assets/css/moments.css -->
  <link rel="stylesheet" href="assets/css/moments.css">
  <script>try{{if(sessionStorage.getItem('qrvent.pt')&&!matchMedia('(prefers-reduced-motion: reduce)').matches){{document.documentElement.classList.add('pt-enter');setTimeout(function(){{document.documentElement.classList.remove('pt-enter')}},1500)}}}}catch(e){{}}</script>
</head>
"""


LOGO = """<a href="index.html" class="flex items-center gap-2.5 shrink-0" aria-label="QRvent home">
        <img src="assets/img/logo-mark.svg" alt="" class="h-8 w-8 md:h-9 md:w-9">
        <span class="text-[26px] md:text-[30px] font-bold tracking-tight leading-none"><span class="text-brand">QR</span>vent</span>
      </a>"""


def header(active=None, authed=False):
    links = [("How it works", "index.html#how"), ("Features", "index.html#features"), ("Events", "index.html#events")]
    if authed:
        links.append(("My Tickets", "my-tickets.html"))
    nav = "\n".join(
        f'<a href="{h}" class="nav-link"{" aria-current=\"page\"" if n == active else ""}>{n}</a>' for n, h in links)
    mnav = "\n".join(
        f'<a href="{h}" class="block rounded-lg px-3 py-3 text-base font-medium {"bg-ink-500 text-brand" if n == active else "text-txt hover:bg-ink-700"}">{n}</a>'
        for n, h in links)
    if authed:
        actions = """<div class="flex items-center gap-3">
          <span class="grid h-9 w-9 place-items-center rounded-full bg-brand-soft text-sm font-bold text-brand" title="Sidra Alobeid" data-user-initials>SA</span>
          <a href="login.html" class="btn-ghost btn-sm" data-logout>Logout</a>
        </div>"""
        mactions = '<a href="login.html" class="btn-ghost w-full" data-logout>Logout</a>'
    else:
        actions = """<div class="flex items-center gap-3">
          <a href="login.html" class="btn-ghost btn-sm">Login</a>
          <a href="signup.html" class="btn-primary btn-sm">Get Started</a>
        </div>"""
        mactions = '<a href="login.html" class="btn-ghost flex-1">Login</a><a href="signup.html" class="btn-primary flex-1">Get Started</a>'
    return f"""<body class="min-h-screen flex flex-col{' pb-20 md:pb-0' if authed else ''}">
  <a href="#main" class="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-50 btn-primary">Skip to content</a>
  <header class="sticky top-0 z-40 border-b border-line bg-ink-800/95 backdrop-blur">
    <div class="mx-auto flex h-16 max-w-site items-center justify-between gap-6 px-4 sm:px-6 md:h-[72px]">
      {LOGO}
      <nav class="hidden md:flex items-center gap-2" aria-label="Main">
        {nav}
      </nav>
      <div class="hidden md:block">{actions}</div>
      <button type="button" class="md:hidden grid h-10 w-10 place-items-center rounded-lg border border-line-strong" data-menu-toggle aria-controls="mobile-menu" aria-expanded="false" aria-label="Open menu">
        <span data-icon="open">{icon("menu")}</span><span data-icon="close" class="hidden">{icon("x")}</span>
      </button>
    </div>
    <div id="mobile-menu" class="hidden border-t border-line px-4 pb-4 pt-2 md:hidden">
      <nav class="space-y-1" aria-label="Mobile">{mnav}</nav>
      <div class="mt-3 flex gap-3">{mactions}</div>
    </div>
  </header>
"""


def tabbar(active):
    items = [("Home", "index.html", "home"), ("Events", "index.html#events", "grid"),
             ("Tickets", "my-tickets.html", "ticket"), ("Profile", "#", "user")]
    cells = "".join(
        f'<a href="{h}" class="flex flex-col items-center gap-1 py-2 text-[11px] font-medium {"text-brand" if n == active else "text-txt-muted"}"'
        f'{" aria-current=\"page\"" if n == active else ""}>{icon(i, "h-5 w-5")}{n}</a>'
        for n, h, i in items)
    return f"""  <nav class="fixed inset-x-0 bottom-0 z-40 grid grid-cols-4 border-t border-line bg-ink-700/95 backdrop-blur md:hidden" aria-label="App">
    {cells}
  </nav>
"""


FOOTER = f"""  <footer class="mt-auto border-t border-line bg-ink-800">
    <div class="mx-auto grid max-w-site gap-8 px-4 py-10 sm:px-6 md:grid-cols-[1.5fr_1fr_1fr]">
      <div>
        {LOGO}
        <p class="mt-4 max-w-sm text-sm leading-relaxed text-txt-muted">Event registration and secure QR check-in that runs in any browser — no app to install.</p>
      </div>
      <div>
        <h2 class="text-sm font-semibold">Explore</h2>
        <ul class="mt-3 space-y-2 text-sm text-txt-muted">
          <li><a class="hover:text-txt" href="index.html#events">Upcoming events</a></li>
          <li><a class="hover:text-txt" href="my-tickets.html">My tickets</a></li>
          <li><a class="hover:text-txt" href="signup.html">Become an organizer</a></li>
        </ul>
      </div>
      <div>
        <h2 class="text-sm font-semibold">Contact</h2>
        <ul class="mt-3 space-y-2 text-sm text-txt-muted">
          <li class="flex items-center gap-2">{icon("mail", "h-4 w-4")} support@qrvent.app</li>
          <li>Hasan Kalyoncu University, Gaziantep</li>
        </ul>
      </div>
    </div>
    <div class="border-t border-line py-5 text-center text-xs text-txt-faint">© <span data-year>2026</span> QRvent. All rights reserved.</div>
  </footer>
"""


def end(extra_scripts=""):
    return f"""  <script src="assets/js/api.js"></script>
  <script src="assets/js/pages.js"></script>
{extra_scripts}  <script src="assets/js/main.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js"></script>
  <script src="assets/js/animations.js"></script>
  <script src="assets/js/moments.js"></script>
</body>
</html>
"""


QR_LIB = '  <script src="https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.js"></script>\n'

# ---------------------------------------------------------------- data
EVENTS = [
    dict(slug="uiux", title="UI/UX Design Workshop", cat="workshop", catl="Workshop", date="20 Nov 2026", time="10:00 AM",
         place="Istanbul, Turkey", left=32, cap=100, img=""),
    dict(slug="prog", title="Programming Course EXP", cat="course", catl="Course", date="05 Dec 2026", time="1:00 PM",
         place="Online", left=58, cap=80, img="purple"),
    dict(slug="ai", title="AI & Technology Summit", cat="conference", catl="Conference", date="12 Dec 2026", time="9:30 AM",
         place="Gaziantep, Turkey", left=140, cap=300, img="teal"),
    dict(slug="cyber", title="Cybersecurity Workshop", cat="workshop", catl="Workshop", date="18 Dec 2026", time="11:00 AM",
         place="HKU Campus · Hall B", left=9, cap=60, img="orange"),
    dict(slug="mobile", title="Mobile Development Bootcamp", cat="course", catl="Course", date="09 Jan 2027", time="10:00 AM",
         place="Online", left=0, cap=50, img="purple"),
    dict(slug="career", title="Engineering Career Seminar", cat="seminar", catl="Seminar", date="15 Jan 2027", time="2:00 PM",
         place="HKU Campus · Main Hall", left=210, cap=250, img=""),
]


def event_card(e):
    used = e["cap"] - e["left"]
    pct = round(used / e["cap"] * 100)
    full = e["left"] == 0
    seats = ('<span class="badge-bad">Fully booked</span>' if full else
             f'<span class="text-xs font-medium {"text-warn" if e["left"] < 15 else "text-brand"}">{e["left"]} seats left</span>')
    return f"""        <article class="card group flex flex-col overflow-hidden transition hover:-translate-y-0.5 hover:border-line-strong" data-event data-category="{e['cat']}" data-search="{e['title']} {e['place']}">
          <div class="event-img {e['img']} h-40"><span class="badge-brand absolute left-3 top-3 z-10 bg-ink-900/80 text-txt">{e['catl']}</span></div>
          <div class="flex flex-1 flex-col p-5">
            <h3 class="text-lg font-semibold leading-snug">{e['title']}</h3>
            <p class="mt-2 flex items-center gap-2 text-sm text-txt-muted">{icon("calendar", "h-4 w-4")} {e['date']} · {e['time']}</p>
            <p class="mt-1 flex items-center gap-2 text-sm text-txt-muted">{icon("pin", "h-4 w-4")} {e['place']}</p>
            <div class="mt-4 h-1.5 rounded-full bg-line" role="progressbar" aria-valuenow="{pct}" aria-valuemin="0" aria-valuemax="100" aria-label="Seats booked"><div class="h-full rounded-full {"bg-bad-solid" if full else "bg-brand"}" style="width:{pct}%"></div></div>
            <div class="mt-4 flex items-center justify-between gap-3 pt-1">
              {seats}
              <a href="event.html" class="{"btn-ghost pointer-events-none opacity-50" if full else "btn-primary"} btn-sm"{' aria-disabled="true" tabindex="-1"' if full else ''}>View details</a>
            </div>
          </div>
        </article>"""


# ---------------------------------------------------------------- pages
def page_index():
    feats = [("edit", "Easy registration", "Sign up in a minute and book for yourself and your friends."),
             ("qr", "QR code check-in", "Every ticket gets a secure QR code — scanned at the door in under 3 seconds."),
             ("calendar", "Event management", "Organizers publish events, track seats and see live attendance.")]
    feat_html = "\n".join(f"""          <div class="flex gap-4" data-anim="feature">
            <span class="grid h-12 w-12 shrink-0 place-items-center rounded-full border border-brand/60 bg-brand-soft text-brand">{icon(i, "h-6 w-6")}</span>
            <div><h3 class="font-semibold">{t}</h3><p class="mt-1 text-sm leading-relaxed text-txt-muted">{d}</p></div>
          </div>""" for i, t, d in feats)
    chips = "\n".join(
        f'<button type="button" class="chip{" bg-brand border-brand text-white" if v == "all" else ""}" data-filter="{v}" aria-pressed="{str(v == "all").lower()}">{l}</button>'
        for v, l in [("all", "All"), ("workshop", "Workshops"), ("course", "Courses"), ("seminar", "Seminars"), ("conference", "Conferences")])
    cards = "\n".join(event_card(e) for e in EVENTS)
    steps = [("user", "1. Create an account", "Register as an attendee in a minute — it's free."),
             ("ticket", "2. Book your spot", "Pick an event and add guests. Each person gets their own ticket."),
             ("scan", "3. Show your QR", "Open My Tickets at the entrance and get scanned in seconds.")]
    steps_html = "\n".join(f"""          <li class="card p-6" data-anim="step">
            <span class="grid h-11 w-11 place-items-center rounded-xl bg-brand-soft text-brand">{icon(i, "h-6 w-6")}</span>
            <h3 class="mt-4 font-semibold">{t}</h3>
            <p class="mt-1.5 text-sm leading-relaxed text-txt-muted">{d}</p>
          </li>""" for i, t, d in steps)
    return head("Discover events") + header() + f"""
  <main id="main">
    <!-- Hero -->
    <section class="border-b border-line">
      <div class="mx-auto grid max-w-site items-center gap-10 px-4 py-12 sm:px-6 md:grid-cols-2 md:py-20">
        <div>
          <h1 data-anim="hero" class="text-4xl font-bold leading-tight tracking-tight sm:text-5xl">Discover Events.<br><span class="text-brand">Simplify Check-ins.</span></h1>
          <p data-anim="hero" class="mt-5 max-w-md text-base leading-relaxed text-txt-muted sm:text-lg">Find and join workshops, seminars and competitions — then walk in with a QR ticket on your phone.</p>
          <div data-anim="hero" class="mt-8 flex flex-col gap-3 sm:flex-row">
            <a href="#events" class="btn-primary">Browse Events {icon("arrow", "h-4 w-4")}</a>
            <a href="signup.html" class="btn-ghost">Create free account</a>
          </div>
        </div>
        <div data-anim="hero-img" class="event-img aspect-[16/10] rounded-2xl border border-line" role="img" aria-label="Audience in front of a lit stage"></div>
      </div>
      <div class="mx-auto grid max-w-site gap-8 px-4 pb-12 sm:px-6 md:grid-cols-3">
{feat_html}
      </div>
    </section>

    <!-- Events -->
    <section id="events" class="scroll-mt-20">
      <div class="mx-auto max-w-site px-4 py-14 sm:px-6">
        <div class="flex flex-col gap-4 md:flex-row md:items-end md:justify-between">
          <div>
            <h2 class="text-3xl font-bold tracking-tight">Upcoming Events</h2>
            <p class="mt-2 text-txt-muted">Register before seats run out.</p>
          </div>
          <label class="relative block md:w-72">
            <span class="sr-only">Search events</span>
            <span class="pointer-events-none absolute inset-y-0 left-3 grid place-items-center text-txt-faint">{icon("search", "h-4 w-4")}</span>
            <input id="event-search" type="search" class="input pl-9" placeholder="Search events or places…">
          </label>
        </div>
        <div class="mt-6 flex gap-2 overflow-x-auto pb-1" role="group" aria-label="Filter by category">
          {chips}
        </div>
        <div id="event-grid" class="mt-8 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
{cards}
        </div>
        <p id="no-events" class="hidden py-12 text-center text-txt-muted">No events match your search.</p>
      </div>
    </section>

    <!-- How it works -->
    <section id="about" class="scroll-mt-20 border-t border-line bg-ink-800">
      <div class="mx-auto max-w-site px-4 py-14 sm:px-6">
        <h2 class="text-3xl font-bold tracking-tight">How QRvent works</h2>
        <p class="mt-2 max-w-2xl text-txt-muted">No paper lists, no queues. QRvent works in any modern browser on phones and laptops — nothing to install.</p>
        <ol class="mt-8 grid gap-6 md:grid-cols-3">
{steps_html}
        </ol>
      </div>
    </section>
  </main>
""" + FOOTER + end()


def page_event():
    meta = [("calendar", "Friday, 20 November 2026"), ("clock", "10:00 AM – 2:00 PM"), ("pin", "Istanbul, Turkey"),
            ("users", "Organized by HKU Design Club")]
    meta_html = "\n".join(
        f'<li class="flex items-center gap-3 text-txt-sub"><span class="text-txt-muted">{icon(i, "h-5 w-5")}</span><span data-b="meta-{k}">{t}</span></li>' for k, (i, t) in enumerate(meta))
    guest_row = lambda name="", email="": f"""<div class="rounded-xl border border-line bg-ink-800 p-3 sm:border-0 sm:bg-transparent sm:p-0" data-guest>
                  <div class="mb-2 flex items-center justify-between sm:hidden"><span class="text-xs font-semibold text-txt-muted" data-guest-label>Guest</span></div>
                  <div class="grid gap-2 sm:grid-cols-[1fr_1.1fr_auto]">
                    <span class="sr-only" data-guest-label>Guest</span>
                    <input class="input" name="guest_name[]" placeholder="Guest full name" aria-label="Guest full name" value="{name}" required>
                    <input class="input" type="email" name="guest_email[]" placeholder="guest@example.com" aria-label="Guest email" value="{email}" required>
                    <button type="button" class="btn-ghost h-11 w-full px-0 text-txt-muted sm:w-11" data-remove-guest aria-label="Remove guest">{icon("x", "h-4 w-4")}<span class="sm:hidden">Remove</span></button>
                  </div>
                </div>"""
    return head("UI/UX Design Workshop") + header("Events", authed=True) + f"""
  <main id="main" class="mx-auto w-full max-w-site px-4 py-6 sm:px-6 md:py-10">
    <a href="index.html#events" class="inline-flex items-center gap-2 text-sm text-txt-muted hover:text-txt">{icon("back", "h-4 w-4")} All events</a>

    <div class="mt-5 grid gap-8 lg:grid-cols-[minmax(0,1fr)_440px]">
      <!-- Event details -->
      <section aria-labelledby="event-title" data-anim="details">
        <div class="event-img aspect-[16/8] rounded-2xl border border-line" role="img" aria-label="Event banner" data-b="image"></div>
        <div class="mt-6 flex flex-wrap gap-2"><span class="badge-purple" data-b="category">Workshop</span><span class="badge-blue" data-b="format">On-site</span><span class="badge-warn" data-b="deadline">Registration closes 18 Nov</span></div>
        <h1 id="event-title" class="mt-3 text-3xl font-bold tracking-tight sm:text-4xl" data-b="title">UI/UX Design Workshop</h1>
        <ul class="mt-5 space-y-3">{meta_html}</ul>

        <div class="card mt-6 p-5">
          <div class="flex items-center justify-between text-sm"><span class="text-txt-muted">Seats left</span><span class="font-semibold" data-b="seats">32 / 100</span></div>
          <div class="mt-3 h-2 rounded-full bg-line" role="progressbar" aria-valuenow="68" aria-valuemin="0" aria-valuemax="100" aria-label="Seats booked" data-b="seats-bar"><div class="h-full w-[68%] rounded-full bg-brand"></div></div>
        </div>

        <h2 class="mt-8 text-xl font-bold">About this event</h2>
        <p class="mt-3 leading-relaxed text-txt-muted" data-b="description">Join our interactive workshop to learn the latest UI/UX design principles, tools and best practices. We will go from user research to wireframes and a clickable prototype in Figma. This event is perfect for beginners and professionals who want to sharpen their skills.</p>
        <ul class="mt-4 space-y-2 text-txt-sub">
          <li class="flex gap-2"><span class="text-brand">{icon("check", "h-5 w-5")}</span>Bring a laptop with Figma installed or open in the browser</li>
          <li class="flex gap-2"><span class="text-brand">{icon("check", "h-5 w-5")}</span>Certificate of attendance after check-in</li>
        </ul>
      </section>

      <!-- Booking -->
      <section aria-labelledby="book-title" data-anim="booking" class="lg:sticky lg:top-24 lg:self-start">
        <form class="card p-5 sm:p-6" data-api-form="booking" novalidate>
          <h2 id="book-title" class="text-2xl font-bold">Book your spots</h2>
          <p class="mt-1.5 text-sm text-txt-muted">Register yourself and bring guests — every person gets their own QR ticket.</p>

          <fieldset class="mt-6">
            <legend class="label">Primary attendee</legend>
            <div class="grid gap-2 sm:grid-cols-2">
              <input class="input" name="name" placeholder="Your full name" aria-label="Your full name" autocomplete="name" required>
              <input class="input" type="email" name="email" placeholder="you@example.com" aria-label="Your email" autocomplete="email" required>
            </div>
          </fieldset>

          <fieldset class="mt-6">
            <legend class="label">Guests (<span data-guest-count>0</span>)</legend>
            <p id="guests-empty" class="hidden rounded-lg border border-dashed border-line-strong p-3 text-sm text-txt-muted">Booking just for you. Add guests if friends are coming.</p>
            <div id="guest-list" class="space-y-3" data-max="5">
            </div>
            <template id="guest-template">{guest_row()}</template>
            <div class="mt-3 flex flex-wrap items-center gap-3">
              <button type="button" id="add-guest" class="btn-outline btn-sm">{icon("plus", "h-4 w-4")} Add guest</button>
              <span class="text-xs text-txt-faint">Up to <span data-b="max">5</span> tickets per booking</span>
            </div>
          </fieldset>

          <div class="mt-6 flex items-end justify-between gap-4 border-t border-line pt-5">
            <dl class="flex gap-8">
              <div><dt class="text-xs text-txt-muted">Tickets</dt><dd class="text-2xl font-bold" data-ticket-count>1</dd></div>
              <div><dt class="text-xs text-txt-muted">Price</dt><dd class="text-2xl font-bold">Free</dd></div>
            </dl>
          </div>
          <div class="mt-5"><p class="hidden rounded-lg border border-bad-solid/50 bg-bad-bg/40 px-3 py-2.5 text-sm text-bad" role="alert" data-form-error></p></div>
          <button type="submit" class="btn-primary mt-3 h-12 w-full text-base">Confirm booking {icon("arrow", "h-4 w-4")}</button>
          <p class="mt-3 text-center text-xs text-txt-faint">Tickets are emailed to every attendee.</p>
        </form>
      </section>
    </div>
  </main>
""" + FOOTER + tabbar("Events") + end()


def auth_shell(title, body):
    return head(title) + header() + f"""
  <main id="main" class="mx-auto grid w-full max-w-site flex-1 items-center gap-10 px-4 py-10 sm:px-6 md:grid-cols-2 md:py-16">
{body}
  </main>
""" + FOOTER + end()


def pitch(h, p):
    pts = [("Get your QR ticket instantly", "Show it at the door — no printing needed."),
           ("Book for friends", "Group bookings with a ticket for every guest."),
           ("Organize & delegate", "Publish events and assign scanning assistants.")]
    li = "\n".join(f"""          <li class="flex gap-4">
            <span class="mt-0.5 grid h-6 w-6 shrink-0 place-items-center rounded-full border border-brand bg-brand-soft"><span class="h-2 w-2 rounded-full bg-brand"></span></span>
            <div><p class="font-semibold">{t}</p><p class="mt-0.5 text-sm text-txt-muted">{d}</p></div>
          </li>""" for t, d in pts)
    return f"""    <section class="hidden md:block" data-anim="pitch">
      <h1 class="text-4xl font-bold tracking-tight">{h}</h1>
      <p class="mt-4 max-w-md text-lg leading-relaxed text-txt-muted">{p}</p>
      <ul class="mt-10 space-y-6">
{li}
      </ul>
    </section>"""


def page_signup():
    return auth_shell("Create your account", pitch("Create your account",
                                                   "Sign up as an attendee to book tickets, or as an organizer to publish and manage events.") + f"""
    <section class="card mx-auto w-full max-w-md p-6 sm:p-8" data-anim="auth">
      <h1 class="text-2xl font-bold md:hidden">Create your account</h1>
      <p class="mt-1 text-sm text-txt-muted md:hidden">Book tickets or publish your own events.</p>
      <form class="mt-6 space-y-5 md:mt-0" data-api-form="register" novalidate>
        <input type="hidden" name="role" id="role" value="attendee">
        <div class="grid grid-cols-2 gap-1 rounded-xl border border-line-strong bg-ink-600 p-1" role="group" aria-label="Account type">
          <button type="button" class="h-10 rounded-lg bg-brand text-sm font-semibold text-white" data-role="attendee" aria-pressed="true">Attendee</button>
          <button type="button" class="h-10 rounded-lg text-sm font-semibold text-txt-muted" data-role="organizer" aria-pressed="false">Organizer</button>
        </div>
        <div>
          <label class="label" for="fullname">Full name</label>
          <input class="input" id="fullname" name="fullname" autocomplete="name" placeholder="Enter your full name" required>
        </div>
        <div class="hidden" data-role-only="organizer">
          <label class="label" for="org">Organization / club</label>
          <input class="input" id="org" name="organization" placeholder="e.g. HKU Software Club">
          <p class="mt-1.5 text-xs text-txt-faint">New organizer accounts are reviewed by an admin before your first event goes live.</p>
        </div>
        <div>
          <label class="label" for="email">Email</label>
          <input class="input" id="email" name="email" type="email" autocomplete="email" placeholder="you@example.com" required>
        </div>
        <div class="grid gap-5 sm:grid-cols-2">
          <div>
            <label class="label" for="password">Password</label>
            <input class="input" id="password" name="password" type="password" autocomplete="new-password" minlength="8" placeholder="Min. 8 characters" required>
          </div>
          <div>
            <label class="label" for="password2">Confirm password</label>
            <input class="input" id="password2" name="confirm_password" type="password" autocomplete="new-password" minlength="8" placeholder="Repeat password" required>
          </div>
        </div>
        <label class="flex items-start gap-3 text-sm text-txt-sub">
          <input type="checkbox" class="mt-0.5 h-4 w-4 rounded border-line-strong bg-ink-600 text-brand focus:ring-brand" required>
          <span>I agree to the <a href="#" class="font-semibold text-brand hover:underline">Terms</a> &amp; <a href="#" class="font-semibold text-brand hover:underline">Privacy Policy</a></span>
        </label>
        <p class="hidden rounded-lg border border-bad-solid/50 bg-bad-bg/40 px-3 py-2.5 text-sm text-bad" role="alert" data-form-error></p>
        <button type="submit" class="btn-primary h-12 w-full text-base">Create account</button>
        <p class="text-center text-sm text-txt-muted">Already have an account? <a href="login.html" class="font-semibold text-brand hover:underline">Log in</a></p>
      </form>
    </section>""")


def page_login():
    return auth_shell("Log in", pitch("Welcome back", "Log in to see your tickets — organizers go straight to their dashboard.") + f"""
    <section class="card mx-auto w-full max-w-md p-6 sm:p-8" data-anim="auth">
      <h1 class="text-2xl font-bold">Log in</h1>
      <p class="mt-1 text-sm text-txt-muted">Use the email you registered with.</p>
      <form class="mt-6 space-y-5" data-api-form="login" novalidate>
        <div>
          <label class="label" for="email">Email</label>
          <input class="input" id="email" name="email" type="email" autocomplete="email" placeholder="you@example.com" required>
        </div>
        <div>
          <div class="flex items-center justify-between"><label class="label" for="password">Password</label><a href="#" class="mb-2 text-xs font-semibold text-brand hover:underline">Forgot password?</a></div>
          <div class="relative">
            <input class="input pr-16" id="password" name="password" type="password" autocomplete="current-password" placeholder="Your password" required>
            <button type="button" class="absolute inset-y-0 right-2 my-auto h-8 rounded-md px-2 text-xs font-semibold text-txt-muted hover:text-txt" data-toggle-password="password">Show</button>
          </div>
        </div>
        <label class="flex items-center gap-3 text-sm text-txt-sub">
          <input type="checkbox" name="remember" class="h-4 w-4 rounded border-line-strong bg-ink-600 text-brand focus:ring-brand"> Keep me signed in
        </label>
        <p class="hidden rounded-lg border border-bad-solid/50 bg-bad-bg/40 px-3 py-2.5 text-sm text-bad" role="alert" data-form-error></p>
        <button type="submit" class="btn-primary h-12 w-full text-base">Log in</button>
        <p class="text-center text-sm text-txt-muted">New to QRvent? <a href="signup.html" class="font-semibold text-brand hover:underline">Create an account</a></p>
        <p class="rounded-lg border border-dashed border-line-strong p-3 text-xs leading-relaxed text-txt-muted"><span class="font-semibold text-txt">Demo:</span> any email and password work. Use an email containing <span class="font-mono text-brand">org</span> (e.g. organizer@qrvent.app) to open the organizer dashboard. Admins sign in at <a href="admin-login.html" class="font-semibold text-brand hover:underline">admin login</a>.</p>
      </form>
    </section>""")


def page_confirmed():
    tickets = [("Sidra Alobeid", "QRV-7F3K-92XA", "1", True), ("Omar Khaled", "QRV-9X1C-44BT", "2", False),
               ("Lana Shami", "QRV-4B7Q-61MD", "3", False)]
    chips = "\n".join(
        f'<button type="button" class="chip {"border-brand bg-brand-soft text-brand" if on else ""}" data-ticket-choice data-name="{n}" data-id="{i}" data-index="{x}" aria-pressed="{str(on).lower()}">{n}{" (You)" if on else ""}</button>'
        for n, i, x, on in tickets)
    det = [("Date", "20 Nov 2026"), ("Time", "10:00 AM"), ("Location", "Istanbul, Turkey")]
    det_html = "".join(f'<div><dt class="text-xs text-txt-muted">{a}</dt><dd class="mt-1 font-semibold" data-b="{a.lower()}">{b}</dd></div>' for a, b in det)
    return head("Booking confirmed") + header(None, authed=True) + f"""
  <main id="main" class="mx-auto w-full max-w-3xl px-4 py-8 sm:px-6 md:py-12">
    <div class="flex items-start gap-4">
      <span data-anim="pop" class="grid h-12 w-12 shrink-0 place-items-center rounded-full bg-ok-bg text-ok">{icon("check", "h-6 w-6")}</span>
      <div data-anim="pop-text">
        <h1 class="text-2xl font-bold sm:text-3xl">Booking confirmed!</h1>
        <p class="mt-1 text-txt-muted" data-b="confirm-sub">3 tickets were sent to sidra@example.com. Show the QR code at the entrance.</p>
      </div>
    </div>

    <div class="printer no-print" aria-hidden="true"><span class="led"></span></div>
    <div class="print-window" data-print-window>
    <article class="relative overflow-hidden rounded-2xl border border-line bg-ink-700 md:flex" data-ticket aria-label="Digital ticket">
      <div class="absolute inset-y-0 left-0 w-2 bg-brand" aria-hidden="true"></div>
      <div class="flex-1 p-6 pl-8 sm:p-8 sm:pl-10">
        <p class="text-xs font-semibold tracking-wider text-brand">ADMIT ONE · TICKET <span data-t="index">1</span> OF <span data-b="total">3</span></p>
        <h2 class="mt-2 text-2xl font-bold" data-b="title">UI/UX Design Workshop</h2>
        <dl class="mt-5 grid grid-cols-2 gap-4 sm:grid-cols-3">{det_html}</dl>
        <dl class="mt-5 grid grid-cols-2 gap-4">
          <div><dt class="text-xs text-txt-muted">Attendee</dt><dd class="mt-1 font-semibold" data-t="name">Sidra Alobeid</dd></div>
          <div><dt class="text-xs text-txt-muted">Ticket ID</dt><dd class="mt-1 font-mono font-semibold" data-t="id">QRV-7F3K-92XA</dd></div>
        </dl>
        <span class="badge-ok mt-5">Valid · Not checked in</span>
      </div>
      <!-- perforation -->
      <div class="relative mx-6 border-t-2 border-dashed border-line-strong md:mx-0 md:my-6 md:border-l-2 md:border-t-0" aria-hidden="true">
        <span class="absolute -left-10 -top-4 h-8 w-8 rounded-full border border-line bg-ink-900 md:-left-4 md:-top-10"></span>
        <span class="absolute -right-10 -top-4 h-8 w-8 rounded-full border border-line bg-ink-900 md:-bottom-10 md:-left-4 md:right-auto md:top-auto"></span>
      </div>
      <div class="flex flex-col items-center justify-center p-6 sm:p-8">
        <div class="h-44 w-44 rounded-xl bg-white p-3" data-qr="QRV-7F3K-92XA"></div>
        <p class="mt-3 text-xs text-txt-muted">Scan at entrance</p>
      </div>
    </article>
    </div>

    <h2 class="mt-8 text-sm text-txt-muted" data-anim="after-ticket">Tickets in this booking</h2>
    <div class="mt-3 flex flex-wrap gap-2 no-print" data-anim="after-ticket" data-b="chips">{chips}</div>

    <div class="mt-8 flex flex-col gap-3 sm:flex-row no-print" data-anim="after-ticket">
      <a href="my-tickets.html" class="btn-primary sm:flex-1">Go to My Tickets</a>
      <button type="button" class="btn-ghost sm:flex-1" data-print>{icon("download", "h-4 w-4")} Download PDF</button>
      <button type="button" class="btn-ghost sm:flex-1" data-b="ics" data-ics data-title="UI/UX Design Workshop" data-location="Istanbul, Turkey" data-start="20261120T070000Z" data-end="20261120T110000Z">{icon("calendar", "h-4 w-4")} Add to calendar</button>
    </div>
  </main>
""" + FOOTER + tabbar("Tickets") + end(QR_LIB)


def page_tickets():
    up = [("UI/UX Design Workshop", "20 Nov 2026 · 10:00 AM · Istanbul", "Sidra Alobeid (You)", "QRV-7F3K-92XA", ("badge-ok", "Not checked in"), ""),
          ("UI/UX Design Workshop", "20 Nov 2026 · 10:00 AM · Istanbul", "Omar Khaled (Guest)", "QRV-9X1C-44BT", ("badge-ok", "Not checked in"), ""),
          ("Programming Course EXP", "05 Dec 2026 · 1:00 PM · Online", "Sidra Alobeid (You)", "QRV-2M8P-17KE", ("badge-warn", "Awaiting approval"), "purple")]
    past = [("Engineering Career Seminar", "02 Oct 2026 · HKU Main Hall", "Sidra Alobeid (You)", "QRV-8D2L-05RS", ("badge-ok", "Attended"), ""),
            ("Cybersecurity Workshop", "18 Sep 2026 · HKU Hall B", "Sidra Alobeid (You)", "QRV-3H6W-90PZ", ("badge-bad", "Missed"), "orange")]

    def row(t, past=False):
        title, meta, who, tid, (bc, bl), img = t
        actions = (f'<button type="button" class="btn-primary btn-sm flex-1 sm:flex-none" data-show-qr data-event="{title}" data-meta="{meta}" data-name="{who}" data-id="{tid}">{icon("qr", "h-4 w-4")} Show QR</button>'
                   f'<button type="button" class="btn-ghost btn-sm flex-1 sm:flex-none" data-print>{icon("download", "h-4 w-4")} Download</button>'
                   if not past else '<a href="index.html#events" class="btn-ghost btn-sm flex-1 sm:flex-none">Find similar events</a>')
        return f"""          <li class="card flex flex-col gap-4 p-3 sm:flex-row sm:items-center sm:p-4">
            <div class="event-img {img} h-28 w-full shrink-0 rounded-xl sm:h-20 sm:w-32" aria-hidden="true"></div>
            <div class="min-w-0 flex-1 px-1 sm:px-0">
              <div class="flex flex-wrap items-center gap-2"><h3 class="font-semibold">{title}</h3><span class="{bc}">{bl}</span></div>
              <p class="mt-1 text-sm text-txt-muted">{meta}</p>
              <p class="mt-1 text-sm text-txt-sub">Ticket for {who} · <span class="font-mono text-xs">{tid}</span></p>
            </div>
            <div class="flex gap-2 px-1 pb-1 sm:px-0 sm:pb-0">{actions}</div>
          </li>"""

    tab_btn = lambda id_, label, on: (f'<button type="button" role="tab" id="tab-{id_}" aria-controls="panel-{id_}" aria-selected="{str(on).lower()}" '
                                       f'class="-mb-px border-b-[3px] px-1 pb-3 text-[15px] font-semibold {"border-brand text-txt" if on else "border-transparent text-txt-muted"}">{label}</button>')
    return head("My tickets") + header("My Tickets", authed=True) + f"""
  <main id="main" class="mx-auto w-full max-w-site px-4 py-8 sm:px-6 md:py-10">
    <div class="flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">
      <div>
        <h1 class="text-3xl font-bold tracking-tight">My Tickets</h1>
        <p class="mt-1.5 text-txt-muted">All your bookings in one place. Tap a ticket to show its QR code.</p>
      </div>
      <a href="index.html#events" class="btn-ghost btn-sm self-start sm:self-auto">Browse events</a>
    </div>

    <div class="mt-8" data-tabs>
      <div class="flex gap-8 border-b border-line" role="tablist" aria-label="Tickets">
        {tab_btn("up", 'Upcoming (<span data-b="count-up">3</span>)', True)}
        {tab_btn("past", 'Past (<span data-b="count-past">2</span>)', False)}
      </div>
      <ul id="panel-up" role="tabpanel" aria-labelledby="tab-up" class="mt-6 space-y-4">
{chr(10).join(row(t) for t in up)}
      </ul>
      <ul id="panel-past" role="tabpanel" aria-labelledby="tab-past" class="mt-6 hidden space-y-4">
{chr(10).join(row(t, True) for t in past)}
      </ul>
    </div>
    <p class="mt-8 text-sm text-txt-faint">Can't make it? Open a ticket and choose “Cancel booking” so someone else can take your seat.</p>
  </main>

  <!-- QR modal -->
  <div id="qr-modal" class="fixed inset-0 z-50 hidden items-end justify-center bg-black/70 p-4 backdrop-blur-sm sm:items-center" role="dialog" aria-modal="true" aria-labelledby="qr-modal-title">
    <div class="w-full max-w-sm overflow-hidden rounded-2xl border border-line-strong bg-ink-700 shadow-2xl">
      <div class="h-1.5 bg-brand"></div>
      <div class="p-6 text-center">
        <div class="flex items-start justify-between text-left">
          <div>
            <p class="text-xs font-semibold tracking-wider text-brand">ADMIT ONE</p>
            <h2 id="qr-modal-title" class="mt-1 text-lg font-bold" data-m="event"></h2>
            <p class="text-sm text-txt-muted" data-m="meta"></p>
          </div>
          <button type="button" class="grid h-9 w-9 shrink-0 place-items-center rounded-lg border border-line-strong text-txt-muted hover:text-txt" data-close-modal aria-label="Close">{icon("x", "h-4 w-4")}</button>
        </div>
        <div class="mx-auto mt-6 h-56 w-56 rounded-xl bg-white p-3" data-qr=""></div>
        <p class="mt-4 font-semibold" data-m="name"></p>
        <p class="font-mono text-sm text-txt-muted" data-m="id"></p>
        <span class="badge-ok mt-3" data-m="status">Valid · Not checked in</span>
        <p class="mt-4 text-xs text-txt-faint">Turn up your screen brightness when scanning.</p>
      </div>
    </div>
  </div>
""" + FOOTER + tabbar("Tickets") + end(QR_LIB)


PAGES = {
    "index.html": page_index,
    "event.html": page_event,
    "signup.html": page_signup,
    "login.html": page_login,
    "booking-confirmed.html": page_confirmed,
    "my-tickets.html": page_tickets,
}

if __name__ == "__main__":
    import build_app  # organizer + admin pages
    import build_home  # animated home page (index.html)
    PAGES.update(build_app.PAGES)
    PAGES["index.html"] = build_home.page_home
    import build_auth  # login, sign up, admin login (styled like the home page)
    PAGES.update(build_auth.PAGES)
    os.makedirs(OUT, exist_ok=True)
    for name, fn in PAGES.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(fn())
        print("wrote", name)
