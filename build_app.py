"""Organizer + admin pages. Imported by build.py — run `python build.py`."""
from build import head, icon, end, QR_LIB, EVENTS

# ---------------------------------------------------------------- shell
NAV = {
    "org": [("Dashboard", "org-dashboard.html", "grid"), ("My Events", "org-events.html", "calendar"),
            ("Create Event", "org-create-event.html", "plus"), ("Registrations", "org-registrations.html", "users"),
            ("Assistants", "org-assistants.html", "shield"), ("Scanner", "org-scanner.html", "scan"),
            ("Reports", "org-reports.html", "chart")],
    "admin": [("Dashboard", "admin-dashboard.html", "grid"), ("Event Approvals", "admin-approvals.html", "approve"),
              ("Manage Events", "admin-events.html", "calendar"), ("Organizers", "admin-organizers.html", "users"),
              ("Registrations", "admin-registrations.html", "ticket"), ("Analytics", "admin-analytics.html", "chart"),
              ("Settings", "admin-settings.html", "settings")],
}
USER = {"org": ("Sidra Alobeid", "Organizer · HKU Design Club", "SA", "login.html"),
        "admin": ("Admin", "Platform administrator", "AD", "admin-login.html")}
APP_SCRIPTS = '  <script src="assets/js/app.js"></script>\n'


def shell(role, active, title, subtitle, body, actions="", extra_scripts=""):
    nav = "\n".join(
        f'<a href="{h}" class="flex items-center gap-3 rounded-lg px-3 py-2.5 text-[15px] font-medium transition '
        f'{"bg-brand text-white" if n == active else "text-txt-sub hover:bg-ink-700 hover:text-txt"}"'
        f'{" aria-current=\"page\"" if n == active else ""}>{icon(i, "h-5 w-5")}{n}</a>' for n, h, i in NAV[role])
    name, sub, ini, logout = USER[role]
    role_label = "Organizer" if role == "org" else "Admin"
    alerts = "3" if role == "admin" else "2"
    return head(f"{title} · {role_label}") + f"""<body class="min-h-screen">
  <a href="#main" class="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-[60] btn-primary">Skip to content</a>
  <!-- Sidebar -->
  <aside id="sidebar" class="fixed inset-y-0 left-0 z-50 flex w-64 -translate-x-full flex-col border-r border-line bg-ink-800 transition-transform duration-300 lg:translate-x-0" aria-label="{role_label} navigation">
    <div class="flex h-16 items-center justify-between border-b border-line px-5 md:h-[72px]">
      <a href="{NAV[role][0][1]}" class="flex items-center gap-2.5" aria-label="QRvent {role_label} home">
        <img src="assets/img/logo-mark.svg" alt="" class="h-8 w-8">
        <span class="text-[26px] font-bold leading-none tracking-tight"><span class="text-brand">QR</span>vent</span>
      </a>
      <button type="button" class="grid h-9 w-9 place-items-center rounded-lg text-txt-muted hover:text-txt lg:hidden" data-sidebar-close aria-label="Close menu">{icon("x")}</button>
    </div>
    <div class="px-5 pt-5"><span class="badge-brand">{icon("shield" if role == "admin" else "user", "h-3.5 w-3.5")} {role_label}</span></div>
    <nav class="mt-4 flex-1 space-y-1 overflow-y-auto px-3">{nav}</nav>
    <div class="border-t border-line p-4">
      <div class="flex items-center gap-3">
        <span class="grid h-10 w-10 shrink-0 place-items-center rounded-full bg-brand-soft text-sm font-bold text-brand" data-user-initials>{ini}</span>
        <div class="min-w-0"><p class="truncate text-sm font-semibold" data-user-name>{name}</p><p class="truncate text-xs text-txt-muted">{sub}</p></div>
      </div>
      <a href="{logout}" class="btn-ghost btn-sm mt-4 w-full" data-logout>{icon("logout", "h-4 w-4")} Logout</a>
    </div>
  </aside>
  <div id="sidebar-backdrop" class="fixed inset-0 z-40 hidden bg-black/60 lg:hidden" aria-hidden="true"></div>

  <div class="flex min-h-screen flex-col lg:pl-64">
    <header class="sticky top-0 z-30 flex h-16 items-center gap-3 border-b border-line bg-ink-800/95 px-4 backdrop-blur sm:px-6 md:h-[72px] lg:px-8">
      <button type="button" class="grid h-10 w-10 place-items-center rounded-lg border border-line-strong lg:hidden" data-sidebar-open aria-controls="sidebar" aria-expanded="false" aria-label="Open menu">{icon("menu")}</button>
      <p class="min-w-0 truncate text-sm text-txt-muted"><span class="hidden sm:inline">{role_label} / </span><span class="font-semibold text-txt">{active}</span></p>
      <div class="ml-auto flex items-center gap-2">
        <a href="index.html" class="btn-ghost btn-sm hidden sm:inline-flex">View site</a>
        <button type="button" class="relative grid h-10 w-10 place-items-center rounded-lg border border-line-strong text-txt-sub hover:text-txt" aria-label="Notifications ({alerts} new)" data-toast-msg="You're all caught up — {alerts} notifications marked as read.">
          {icon("bell")}<span class="absolute -right-1 -top-1 grid h-5 min-w-5 place-items-center rounded-full bg-brand px-1 text-[11px] font-bold text-white">{alerts}</span>
        </button>
        <span class="grid h-10 w-10 place-items-center rounded-full bg-brand-soft text-sm font-bold text-brand" title="{name}" data-user-initials>{ini}</span>
      </div>
    </header>

    <main id="main" class="flex-1 px-4 py-6 sm:px-6 md:py-8 lg:px-8">
      <div class="mx-auto max-w-6xl">
        <div class="mb-6 flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between" data-anim="page-head">
          <div>
            <h1 class="text-2xl font-bold tracking-tight sm:text-3xl">{title}</h1>
            <p class="mt-1.5 text-txt-muted">{subtitle}</p>
          </div>
          <div class="flex flex-wrap gap-2">{actions}</div>
        </div>
{body}
      </div>
    </main>
  </div>
  <div id="toasts" class="pointer-events-none fixed bottom-4 right-4 z-[70] flex w-[min(92vw,360px)] flex-col gap-2" aria-live="polite"></div>
""" + end(extra_scripts + APP_SCRIPTS)


# ---------------------------------------------------------------- helpers
TONE = {
    "ok": ["Approved", "Active", "Checked in", "Valid", "Verified", "Published", "Attended"],
    "warn": ["Pending", "Invited", "Awaiting", "Pending verification", "Draft", "Under review"],
    "bad": ["Rejected", "Suspended", "No-show", "Invalid", "Full", "Cancelled"],
}


def badge(label):
    tone = next((t for t, labels in TONE.items() if label in labels), "brand")
    return f'<span class="badge-{tone}" data-status-badge>{label}</span>'


def stat(label, value, ic, tone="brand", note=""):
    colors = {"brand": "bg-brand-soft text-brand", "ok": "bg-ok-bg text-ok", "warn": "bg-warn-bg text-warn",
              "bad": "bg-bad-bg text-bad", "blue": "bg-[#1E3A8A] text-[#93C5FD]", "purple": "bg-[#3B1E78] text-[#C4B5FD]"}
    n = f'<p class="mt-1 text-xs text-txt-muted">{note}</p>' if note else ""
    return f"""<div class="card p-5" data-anim="stat">
            <span class="grid h-10 w-10 place-items-center rounded-xl {colors[tone]}">{icon(ic, "h-5 w-5")}</span>
            <p class="mt-4 text-sm text-txt-muted">{label}</p>
            <p class="mt-1 text-3xl font-bold tracking-tight">{value}</p>{n}
          </div>"""


def stats(*cards, cols="sm:grid-cols-2 xl:grid-cols-4"):
    return f'<div class="grid gap-4 {cols}">' + "".join(cards) + "</div>"


def card(title, body, extra="", cls="", pad="p-5 sm:p-6"):
    h = f'<div class="mb-4 flex items-center justify-between gap-3"><h2 class="text-lg font-bold">{title}</h2>{extra}</div>' if title else ""
    return f'<section class="card min-w-0 {pad} {cls}" data-anim="reveal">{h}{body}</section>'


def table(tid, headers, rows, min_w="760px"):
    th = "".join(
        f'<th scope="col" class="whitespace-nowrap px-4 py-3 text-left font-semibold"{" data-no-export" if h in ("", "Action", "Actions") else ""}>{h}</th>'
        for h in headers)
    return f"""<div class="overflow-x-auto rounded-xl border border-line">
          <table id="{tid}" class="w-full text-sm" style="min-width:{min_w}">
            <thead class="bg-ink-500 text-txt-sub"><tr>{th}</tr></thead>
            <tbody>{"".join(rows)}</tbody>
          </table>
        </div>"""


def tr(cells, status=None, search=None):
    attrs = (f' data-status="{status}"' if status else "") + (f' data-search="{search}"' if search else "")
    return f'<tr class="border-t border-line transition-colors hover:bg-ink-600/60"{attrs}>' + "".join(
        f'<td class="whitespace-nowrap px-4 py-3.5 align-middle">{c}</td>' for c in cells) + "</tr>"


def person(name, email=None):
    ini = "".join(w[0] for w in name.split()[:2]).upper()
    e = f'<span class="block text-xs text-txt-muted"> {email}</span>' if email else ""
    return f'<div class="flex items-center gap-3"><span class="grid h-8 w-8 shrink-0 place-items-center rounded-full bg-ink-500 text-xs font-bold text-txt-sub" aria-hidden="true" data-no-csv>{ini}</span><span><span class="block font-medium">{name}</span>{e}</span></div>'


def search_box(tid, ph="Search…"):
    return f"""<label class="relative block sm:w-64">
            <span class="sr-only">{ph}</span>
            <span class="pointer-events-none absolute inset-y-0 left-3 grid place-items-center text-txt-faint">{icon("search", "h-4 w-4")}</span>
            <input type="search" class="input h-10 pl-9" placeholder="{ph}" data-table-search="{tid}">
          </label>"""


def select(options, attrs="", cls="input h-10 sm:w-56", label="Filter"):
    opts = "".join(f'<option value="{v}">{l}</option>' for v, l in options)
    return f'<label class="block"><span class="sr-only">{label}</span><select class="{cls}" {attrs}>{opts}</select></label>'


def bar(pct, tone="bg-brand"):
    return f'<div class="h-1.5 w-24 rounded-full bg-line" role="progressbar" aria-valuenow="{pct}" aria-valuemin="0" aria-valuemax="100"><div class="h-full rounded-full {tone}" style="width:{pct}%"></div></div>'


def switch(label, desc, on=True, sid=""):
    return f"""<div class="flex items-start justify-between gap-6 py-4">
              <div><p class="font-medium" id="{sid}-l">{label}</p><p class="mt-0.5 text-sm text-txt-muted">{desc}</p></div>
              <button type="button" role="switch" aria-checked="{str(on).lower()}" aria-labelledby="{sid}-l" data-switch
                class="relative h-7 w-12 shrink-0 rounded-full transition-colors {"bg-brand" if on else "bg-line-strong"}">
                <span class="absolute left-1 top-1 h-5 w-5 rounded-full bg-white transition-transform {"translate-x-5" if on else ""}"></span>
              </button>
            </div>"""


def field(label, inp, fid, hint=""):
    h = f'<p class="mt-1.5 text-xs text-txt-faint">{hint}</p>' if hint else ""
    return f'<div><label class="label" for="{fid}">{label}</label>{inp}{h}</div>'


# ---------------------------------------------------------------- charts (inline SVG)
def line_chart(values, labels, h=220, w=640, color="#FF6A1A", ymax=None):
    ymax = ymax or max(values) * 1.15
    pl, pr, pt, pb = 36, 28, 12, 28
    iw, ih = w - pl - pr, h - pt - pb
    pts = [(pl + i * iw / (len(values) - 1), pt + ih - v / ymax * ih) for i, v in enumerate(values)]
    d = "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    area = d + f" L {pts[-1][0]:.1f} {pt + ih} L {pts[0][0]:.1f} {pt + ih} Z"
    grid = ""
    for k in range(5):
        y = pt + ih - k * ih / 4
        grid += f'<line x1="{pl}" x2="{w - pr}" y1="{y:.1f}" y2="{y:.1f}" stroke="#1D2943"/><text x="{pl - 8}" y="{y + 4:.1f}" text-anchor="end" font-size="11" fill="#6B7493">{round(ymax * k / 4)}</text>'
    xl = "".join(f'<text x="{x:.1f}" y="{h - 8}" text-anchor="middle" font-size="11" fill="#6B7493">{l}</text>' for (x, _), l in zip(pts, labels))
    dots = "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" fill="#0C1527" stroke="{color}" stroke-width="2"/>' for x, y in pts)
    gid = f"g{abs(hash(tuple(values))) % 10000}"
    return f"""<svg viewBox="0 0 {w} {h}" class="h-auto w-full" role="img" aria-label="Line chart">
          <defs><linearGradient id="{gid}" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="{color}" stop-opacity=".35"/><stop offset="1" stop-color="{color}" stop-opacity="0"/></linearGradient></defs>
          {grid}<path d="{area}" fill="url(#{gid})" data-chart-area/><path d="{d}" fill="none" stroke="{color}" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round" data-chart-line/>{dots}{xl}
        </svg>"""


def bar_chart(values, labels, h=220, w=640, color="#FF6A1A"):
    ymax = max(values) * 1.2
    pl, pr, pt, pb = 32, 8, 12, 28
    iw, ih = w - pl - pr, h - pt - pb
    slot = iw / len(values)
    bw = slot * 0.55
    out = ""
    for k in range(5):
        y = pt + ih - k * ih / 4
        out += f'<line x1="{pl}" x2="{w - pr}" y1="{y:.1f}" y2="{y:.1f}" stroke="#1D2943"/><text x="{pl - 8}" y="{y + 4:.1f}" text-anchor="end" font-size="11" fill="#6B7493">{round(ymax * k / 4)}</text>'
    for i, (v, l) in enumerate(zip(values, labels)):
        bh = v / ymax * ih
        x = pl + i * slot + (slot - bw) / 2
        out += f'<rect x="{x:.1f}" y="{pt + ih - bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="4" fill="{color}" data-chart-bar><title>{l}: {v}</title></rect>'
        out += f'<text x="{x + bw / 2:.1f}" y="{h - 8}" text-anchor="middle" font-size="11" fill="#6B7493">{l}</text>'
    return f'<svg viewBox="0 0 {w} {h}" class="h-auto w-full" role="img" aria-label="Bar chart">{out}</svg>'


def donut(pct, label, sub):
    r = 52
    c = 2 * 3.14159 * r
    return f"""<div class="flex flex-col items-center gap-5 sm:flex-row lg:flex-col xl:flex-row">
          <svg viewBox="0 0 140 140" class="h-36 w-36 shrink-0 -rotate-90" role="img" aria-label="{pct}% {label}">
            <circle cx="70" cy="70" r="{r}" fill="none" stroke="#5B1A1A" stroke-width="16"/>
            <circle cx="70" cy="70" r="{r}" fill="none" stroke="#22C55E" stroke-width="16" stroke-linecap="round" stroke-dasharray="{c * pct / 100:.1f} {c:.1f}" data-chart-donut/>
          </svg>
          <div class="space-y-3 text-sm">
            <p class="text-3xl font-bold">{pct}%</p><p class="text-txt-muted">{label}</p>
            {sub}
          </div>
        </div>"""


def legend(color, text):
    return f'<p class="flex items-center gap-2 whitespace-nowrap"><span class="h-2.5 w-2.5 rounded-full" style="background:{color}"></span>{text}</p>'


# ---------------------------------------------------------------- sample data
REGS = [
    ("Ali Obeid", "ali@example.com", "Ali Obeid", "QRV-7F3K-92XA", "Oct 20, 2026", "Checked in"),
    ("Sara Ahmed", "sara@example.com", "Sara Ahmed", "QRV-2M8P-17KE", "Oct 21, 2026", "Checked in"),
    ("Omar Khaled", "omar@example.com", "Sidra Alobeid", "QRV-9X1C-44BT", "Oct 22, 2026", "Pending"),
    ("Lana Shami", "lana@example.com", "Sidra Alobeid", "QRV-4B7Q-61MD", "Oct 22, 2026", "Checked in"),
    ("Mohammad Kamal", "kamal@example.com", "Mohammad Kamal", "QRV-6T3R-08NV", "Oct 23, 2026", "No-show"),
    ("Rana Yousef", "rana@example.com", "Rana Yousef", "QRV-1C5H-77QW", "Oct 24, 2026", "Pending"),
    ("Ahmad Nasser", "ahmad@example.com", "Ahmad Nasser", "QRV-8K2D-30LA", "Oct 25, 2026", "Checked in"),
    ("Hiba Darwish", "hiba@example.com", "Ahmad Nasser", "QRV-5Z9E-12RT", "Oct 25, 2026", "Pending"),
]
STATUS_KEY = {"Checked in": "checked", "Pending": "pending", "No-show": "noshow"}
EV_OPTS = [("uiux", "UI/UX Design Workshop"), ("prog", "Programming Course EXP"), ("cyber", "Cybersecurity Workshop")]


def reg_rows(admin=False):
    rows = []
    for i, (n, e, by, tid, d, st) in enumerate(REGS, 1):
        label = "Not checked in" if st == "Pending" else st
        b = f'<span class="badge-{"ok" if st == "Checked in" else "bad" if st == "No-show" else "warn"}">{label}</span>'
        cells = [str(i), person(n, e), by, f'<span class="font-mono text-xs">{tid}</span>']
        if admin:
            cells.append(["UI/UX Design Workshop", "Programming Course EXP", "AI & Technology Summit"][i % 3])
        cells += [d, b, '<button type="button" class="btn-ghost btn-sm" data-toast-msg="Ticket details open here once the API is connected.">View</button>']
        rows.append(tr(cells, STATUS_KEY[st], f"{n} {e} {tid} {by}"))
    return rows


# ================================================================ ORGANIZER
def org_dashboard():
    rows = [tr([f'<span class="font-medium">{e["title"]}</span>', f'{e["date"]}', badge(s),
                f'<div class="flex items-center gap-3">{bar(p)}<span class="text-xs text-txt-muted">{r}</span></div>',
                '<a href="org-registrations.html" class="btn-ghost btn-sm">View</a>'])
            for e, s, p, r in [(EVENTS[0], "Approved", 68, "68 / 100"), (EVENTS[1], "Pending", 19, "15 / 80"),
                               (EVENTS[3], "Approved", 85, "51 / 60"), (EVENTS[5], "Rejected", 0, "—")]]
    body = stats(stat("Total events", "8", "calendar", "blue"), stat("Pending approval", "2", "clock", "warn"),
                 stat("Approved events", "5", "approve", "ok"), stat("Total registrations", "124", "users", "purple", "+18 this week")) + f"""
        <div class="mt-6 grid items-start gap-6 xl:grid-cols-3">
          {card("Recent events", table("recent", ["Event", "Date", "Status", "Registrations", "Action"], rows, "100%"), '<a href="org-events.html" class="text-sm font-semibold text-brand hover:underline">View all</a>', "xl:col-span-2")}
          <div class="min-w-0 space-y-6">
            {card("Happening next", f'''<div class="event-img h-28 rounded-xl" aria-hidden="true"></div>
              <h3 class="mt-4 font-semibold">UI/UX Design Workshop</h3>
              <p class="mt-1 text-sm text-txt-muted">20 Nov 2026 · 10:00 AM · Istanbul</p>
              <div class="mt-4 flex items-center justify-between text-sm"><span class="text-txt-muted">Checked in</span><span class="font-semibold">68 / 100</span></div>
              <div class="mt-2 h-2 rounded-full bg-line" role="progressbar" aria-valuenow="68" aria-valuemin="0" aria-valuemax="100"><div class="h-full w-[68%] rounded-full bg-ok-solid"></div></div>
              <a href="org-scanner.html" class="btn-primary mt-5 w-full">{icon("scan", "h-4 w-4")} Open scanner</a>''')}
            {card("Quick actions", f'''<div class="grid gap-2">
              <a href="org-create-event.html" class="btn-ghost justify-start">{icon("plus", "h-4 w-4")} Create a new event</a>
              <a href="org-assistants.html" class="btn-ghost justify-start">{icon("shield", "h-4 w-4")} Invite an assistant</a>
              <a href="org-reports.html" class="btn-ghost justify-start">{icon("download", "h-4 w-4")} Export attendance CSV</a></div>''')}
          </div>
        </div>"""
    return shell("org", "Dashboard", "Welcome back, Sidra!", "Here's an overview of your events and registrations.", body,
                 f'<a href="org-create-event.html" class="btn-primary">{icon("plus", "h-4 w-4")} Create event</a>')


def org_events():
    data = [(EVENTS[0], "approved", "Approved", 68, "68 / 100 registered", ""),
            (EVENTS[1], "pending", "Pending", 19, "15 / 80 registered", "Waiting for admin review — usually within 24 hours."),
            (EVENTS[3], "approved", "Approved", 85, "51 / 60 registered", ""),
            (EVENTS[2], "draft", "Draft", 0, "Not published", "Finish the description and submit for approval."),
            (EVENTS[5], "rejected", "Rejected", 0, "—", "Admin note: please add the room number and an agenda."),
            (EVENTS[4], "approved", "Approved", 100, "50 / 50 · Full", "")]
    cards = ""
    for e, key, lab, pct, regs, note in data:
        n = f'<p class="mt-3 rounded-lg bg-ink-600 px-3 py-2 text-xs text-txt-muted">{note}</p>' if note else ""
        cards += f"""<article class="card flex flex-col overflow-hidden" data-event data-category="{key}" data-search="{e['title']} {e['place']}">
            <div class="event-img {e['img']} h-32" aria-hidden="true"></div>
            <div class="flex flex-1 flex-col p-5">
              <div class="flex items-start justify-between gap-3"><h3 class="font-semibold leading-snug">{e['title']}</h3>{badge(lab)}</div>
              <p class="mt-2 text-sm text-txt-muted">{e['date']} · {e['place']}</p>
              <div class="mt-4 flex items-center justify-between text-xs text-txt-muted"><span>{regs}</span><span>{pct}%</span></div>
              <div class="mt-1.5 h-1.5 rounded-full bg-line" role="progressbar" aria-valuenow="{pct}" aria-valuemin="0" aria-valuemax="100"><div class="h-full rounded-full bg-brand" style="width:{pct}%"></div></div>
              {n}
              <div class="mt-auto flex gap-2 pt-5">
                <a href="event.html" class="btn-ghost btn-sm flex-1">{icon("eye", "h-4 w-4")} View</a>
                <a href="org-create-event.html" class="btn-ghost btn-sm flex-1">{icon("edit", "h-4 w-4")} Edit</a>
                <a href="org-registrations.html" class="btn-ghost btn-sm flex-1">{icon("users", "h-4 w-4")} List</a>
              </div>
            </div>
          </article>"""
    chips = "".join(
        f'<button type="button" class="chip{" bg-brand border-brand text-white" if v == "all" else ""}" data-filter="{v}" aria-pressed="{str(v == "all").lower()}">{l}</button>'
        for v, l in [("all", "All (6)"), ("approved", "Approved (3)"), ("pending", "Pending (1)"), ("draft", "Draft (1)"), ("rejected", "Rejected (1)")])
    body = f"""<div class="flex flex-col gap-4 lg:flex-row lg:items-center lg:justify-between">
          <div class="flex gap-2 overflow-x-auto pb-1" role="group" aria-label="Filter by status">{chips}</div>
          <label class="relative block lg:w-64"><span class="sr-only">Search events</span>
            <span class="pointer-events-none absolute inset-y-0 left-3 grid place-items-center text-txt-faint">{icon("search", "h-4 w-4")}</span>
            <input id="event-search" type="search" class="input h-10 pl-9" placeholder="Search my events…"></label>
        </div>
        <div id="event-grid" class="mt-6 grid gap-5 sm:grid-cols-2 xl:grid-cols-3">{cards}</div>
        <p id="no-events" class="hidden py-12 text-center text-txt-muted">No events match.</p>"""
    return shell("org", "My Events", "My Events", "Manage the events you created and follow their approval status.", body,
                 f'<a href="org-create-event.html" class="btn-primary">{icon("plus", "h-4 w-4")} Create event</a>')


def org_create():
    cats = select([("", "Select category"), ("workshop", "Workshop"), ("seminar", "Seminar"), ("course", "Course"), ("conference", "Conference"), ("competition", "Competition")],
                  'id="category" name="category" required', "input", "Category")
    body = f"""<form class="grid gap-6 xl:grid-cols-3" data-demo-submit="org-events.html" novalidate>
          <div class="space-y-6 xl:col-span-2">
            {card("Event details", f'''<div class="grid gap-5 sm:grid-cols-2">
              <div class="sm:col-span-2">{field("Event title", '<input class="input" id="title" name="title" placeholder="e.g. UI/UX Design Workshop" required>', "title")}</div>
              <div><label class="label" for="category">Category</label>{cats}</div>
              <fieldset><legend class="label">Format</legend>
                <div class="grid grid-cols-2 gap-1 rounded-xl border border-line-strong bg-ink-600 p-1">
                  <label class="cursor-pointer"><input type="radio" name="format" value="onsite" class="peer sr-only" checked><span class="grid h-9 place-items-center rounded-lg text-sm font-semibold text-txt-muted peer-checked:bg-brand peer-checked:text-white">On-site</span></label>
                  <label class="cursor-pointer"><input type="radio" name="format" value="online" class="peer sr-only"><span class="grid h-9 place-items-center rounded-lg text-sm font-semibold text-txt-muted peer-checked:bg-brand peer-checked:text-white">Online</span></label>
                </div></fieldset>
              <div class="sm:col-span-2">{field("Description", '<textarea class="input h-auto min-h-32 py-3" id="desc" name="description" rows="5" placeholder="What will attendees learn or do?" required></textarea>', "desc")}</div>
            </div>''')}
            {card("Date, place & capacity", f'''<div class="grid gap-5 sm:grid-cols-3">
              {field("Date", '<input class="input" type="date" id="date" name="date" required>', "date")}
              {field("Start time", '<input class="input" type="time" id="start" name="start" value="10:00" required>', "start")}
              {field("End time", '<input class="input" type="time" id="end" name="end" value="14:00" required>', "end")}
              <div class="sm:col-span-3">{field("Location or link", '<input class="input" id="loc" name="location" placeholder="Hall name, address, or meeting link" required>', "loc")}</div>
              {field("Capacity (seats)", '<input class="input" type="number" min="1" id="cap" name="capacity" placeholder="100" required>', "cap")}
              {field("Max tickets per booking", '<select class="input" id="maxt" name="max_tickets"><option>1</option><option>2</option><option>3</option><option>4</option><option selected>5</option></select>', "maxt")}
              {field("Registration deadline", '<input class="input" type="date" id="dl" name="deadline" required>', "dl")}
            </div>''')}
          </div>
          <div class="space-y-6">
            {card("Banner image", f'''<label for="banner" class="group relative grid aspect-video cursor-pointer place-items-center overflow-hidden rounded-xl border-2 border-dashed border-line-strong bg-ink-600 text-center transition hover:border-brand">
                <img id="banner-preview" alt="Banner preview" class="absolute inset-0 hidden h-full w-full object-cover">
                <span class="p-4" data-upload-hint>{icon("upload", "mx-auto h-8 w-8 text-txt-muted group-hover:text-brand")}<span class="mt-2 block text-sm font-semibold">Upload event image</span><span class="mt-1 block text-xs text-txt-faint">PNG or JPG, up to 5 MB</span></span>
              </label>
              <input id="banner" name="banner" type="file" accept="image/png,image/jpeg" class="sr-only" data-preview="banner-preview">''')}
            {card("Before you submit", f'''<ul class="space-y-3 text-sm text-txt-sub">
                <li class="flex gap-2"><span class="text-brand">{icon("check", "h-5 w-5")}</span>An admin reviews every event before it goes public.</li>
                <li class="flex gap-2"><span class="text-brand">{icon("check", "h-5 w-5")}</span>You'll get an email when it's approved or needs changes.</li>
                <li class="flex gap-2"><span class="text-brand">{icon("check", "h-5 w-5")}</span>Each attendee gets a unique QR ticket automatically.</li></ul>
              <div class="mt-6 grid gap-2">
                <button type="submit" class="btn-primary h-12">Submit for approval</button>
                <button type="button" class="btn-ghost" data-toast-msg="Draft saved.">Save as draft</button>
              </div>''')}
          </div>
        </form>"""
    return shell("org", "Create Event", "Create New Event", "Fill in the details — your event will be sent for admin approval.", body)


def org_registrations():
    tools = f"""<div class="mb-4 flex flex-col gap-3 sm:flex-row sm:items-center">
          {select(EV_OPTS, 'aria-label="Event" id="regs-event"', "input h-10 sm:w-60", "Event")}
          {search_box("regs", "Search name, email, ticket…")}
          {select([("", "All statuses"), ("checked", "Checked in"), ("pending", "Not checked in"), ("noshow", "No-show")], 'data-table-filter="regs"', "input h-10 sm:w-44", "Status")}
          <p class="text-sm text-txt-muted sm:ml-auto">Showing <span data-count-for="regs">8</span> of <span data-b="reg-total">68</span></p>
        </div>"""
    body = stats(stat("Registered", '<span data-b="st-reg">68</span>', "users", "blue"), stat("Checked in", '<span data-b="st-in">36</span>', "approve", "ok"),
                 stat("Not checked in", '<span data-b="st-out">32</span>', "clock", "warn"), stat("Seats left", '<span data-b="st-left">32</span>', "ticket", "purple")) + \
        '<div class="mt-6">' + card("", tools + table("regs", ["#", "Attendee", "Booked by", "Ticket ID", "Registered", "Check-in", "Action"], reg_rows())) + "</div>"
    return shell("org", "Registrations", "Event Registrations", "View and manage who registered for your events.", body,
                 f'<button type="button" class="btn-primary" data-export-csv="regs" data-filename="registrations-uiux.csv">{icon("download", "h-4 w-4")} Export CSV</button>')


def org_assistants():
    rows = [tr([person(n, e), ev, '<span class="text-txt-sub">Scan only</span>', badge(s),
                f'<button type="button" class="btn-ghost btn-sm {"border-bad-solid text-bad" if s == "Active" else ""}" data-toast-msg="{"Access revoked for " + n if s == "Active" else "Invite re-sent to " + e}.">{"Revoke" if s == "Active" else "Resend"}</button>'])
            for n, e, ev, s in [("Ahmad Nasser", "ahmad@example.com", "UI/UX Design Workshop", "Active"),
                                ("Rana Yousef", "rana@example.com", "Programming Course EXP", "Invited"),
                                ("Khaled Ali", "khaled@example.com", "All my events", "Active")]]
    invite = f"""<form class="grid gap-3 md:grid-cols-[1fr_1fr_auto]" data-invite novalidate>
          <label><span class="sr-only">Assistant email</span><input class="input" type="email" name="email" placeholder="assistant@example.com" required></label>
          {select([("uiux", "UI/UX Design Workshop"), ("prog", "Programming Course EXP"), ("all", "All my events")], 'name="event"', "input", "Event")}
          <button class="btn-primary" type="submit">{icon("mail", "h-4 w-4")} Send invite</button>
        </form>"""
    can = "".join(f'<li class="flex gap-2"><span class="text-ok">{icon("check", "h-5 w-5")}</span>{t}</li>' for t in ["Scan QR tickets at the entrance", "Check attendees in by ticket code", "See the live check-in counter"])
    cannot = "".join(f'<li class="flex gap-2"><span class="text-bad">{icon("x", "h-5 w-5")}</span>{t}</li>' for t in ["Create, edit or delete events", "View reports or export CSV", "Manage other assistants"])
    body = card("Invite an assistant", invite) + '<div class="mt-6 grid items-start gap-6 xl:grid-cols-3">' + \
        card("Assistant admins", table("assistants", ["Assistant", "Assigned event", "Access", "Status", "Action"], rows, "640px"), cls="xl:col-span-2") + \
        card("What assistants can do", f'<ul class="space-y-3 text-sm text-txt-sub">{can}</ul><hr class="my-5 border-line"><ul class="space-y-3 text-sm text-txt-sub">{cannot}</ul>') + "</div>"
    return shell("org", "Assistants", "Assistant Admins", "Give helpers scanning access to specific events — without sharing your account.", body)


def org_scanner():
    body = f"""<div class="grid items-start gap-6 lg:grid-cols-5">
          <section class="card min-w-0 p-5 sm:p-6 lg:col-span-3" data-anim="reveal">
            <div class="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
              {select(EV_OPTS, 'aria-label="Event" id="scan-event"', "input h-10 sm:w-64", "Event")}
              <p class="text-sm text-txt-muted">Checked in <span class="font-semibold text-txt"><span data-checkin-count>36</span> / <span data-registered-count>68</span></span></p>
            </div>
            <div class="relative mt-5 aspect-square overflow-hidden rounded-2xl border border-line-strong bg-ink-600 sm:aspect-[4/3]">
              <div id="reader" class="absolute inset-0 [&_video]:h-full [&_video]:w-full [&_video]:object-cover"></div>
              <div id="camera-idle" class="absolute inset-0 grid place-items-center p-6 text-center">
                <div>
                  <span class="mx-auto grid h-16 w-16 place-items-center rounded-2xl border border-line-strong text-txt-muted">{icon("camera", "h-8 w-8")}</span>
                  <p class="mt-4 text-lg font-semibold">Camera not active</p>
                  <p class="mt-1 text-sm text-txt-muted">Press start and point the camera at a ticket's QR code.</p>
                </div>
              </div>
              <div id="scan-frame" class="pointer-events-none absolute inset-[18%] hidden rounded-2xl border-[3px] border-brand/80 shadow-[0_0_0_9999px_rgba(5,8,15,.35)]" aria-hidden="true"></div>
            </div>
            <div class="mt-5 flex gap-3">
              <button type="button" class="btn-primary h-12 flex-1" id="start-camera">{icon("camera", "h-5 w-5")} Start camera</button>
              <button type="button" class="btn-ghost h-12 hidden" id="stop-camera">Stop</button>
            </div>
            <p class="mt-3 text-xs text-txt-faint">The camera needs <span class="font-semibold">https</span> or a local server (VS Code Live Server). On a phone, allow camera access when asked.</p>
          </section>
          <div class="min-w-0 space-y-6 lg:col-span-2">
            {card("Enter ticket code", f'''<form class="flex gap-2" id="manual-form" novalidate>
                <label class="flex-1"><span class="sr-only">Ticket code</span><input class="input font-mono uppercase" id="manual-code" placeholder="QRV-XXXX-XXXX" autocomplete="off" required></label>
                <button class="btn-primary" type="submit">Check in</button></form>
              <p class="mt-3 text-xs leading-relaxed text-txt-faint">Demo codes: <button type="button" class="font-mono text-brand hover:underline" data-fill-code="QRV-9X1C-44BT">QRV-9X1C-44BT</button> (valid, first time) · <button type="button" class="font-mono text-brand hover:underline" data-fill-code="QRV-7F3K-92XA">QRV-7F3K-92XA</button> (already in) · <button type="button" class="font-mono text-brand hover:underline" data-fill-code="QRV-0000-0000">QRV-0000-0000</button> (invalid)</p>''')}
            <section id="scan-result" class="card p-5 sm:p-6" aria-live="assertive" data-anim="reveal">
              <h2 class="text-lg font-bold">Scan result</h2>
              <div class="mt-4 flex items-center gap-4 rounded-xl border border-dashed border-line-strong p-4" data-result-body>
                <span class="grid h-12 w-12 shrink-0 place-items-center rounded-full bg-ink-500 text-txt-muted">{icon("qr", "h-6 w-6")}</span>
                <div><p class="font-semibold">Waiting for a ticket…</p><p class="text-sm text-txt-muted">Results appear here instantly.</p></div>
              </div>
            </section>
            {card("Recent scans", '<ul id="recent-scans" class="divide-y divide-line text-sm"><li class="py-3 text-txt-muted">No scans yet in this session.</li></ul>')}
          </div>
        </div>"""
    return shell("org", "Scanner", "Ticket Scanner", "Scan QR codes to check attendees in. Works on phones and laptops.", body,
                 extra_scripts='  <script src="https://unpkg.com/html5-qrcode@2.3.8/html5-qrcode.min.js"></script>\n')


def org_reports():
    log = [tr([person(n), f'<span class="font-mono text-xs">{t}</span>', by, tm, sc, badge(s)], STATUS_KEY.get(s if s != "Checked in" else "Checked in", "checked"))
           for n, t, by, tm, sc, s in [("Ali Obeid", "QRV-7F3K-92XA", "Ali Obeid", "10:02 AM", "Ahmad N. · Gate A", "Checked in"),
                                       ("Sara Ahmed", "QRV-2M8P-17KE", "Sara Ahmed", "9:48 AM", "Khaled A. · Gate A", "Checked in"),
                                       ("Lana Shami", "QRV-4B7Q-61MD", "Sidra Alobeid", "10:15 AM", "Ahmad N. · Gate B", "Checked in"),
                                       ("Ahmad Nasser", "QRV-8K2D-30LA", "Ahmad Nasser", "10:21 AM", "Sidra A. · Gate A", "Checked in"),
                                       ("Mohammad Kamal", "QRV-6T3R-08NV", "Mohammad Kamal", "—", "—", "No-show")]]
    charts = f"""<div class="mt-6 grid gap-6 lg:grid-cols-3">
          {card("Registrations over time", line_chart([8, 14, 22, 31, 45, 62, 100], ["Oct 20", "Oct 21", "Oct 22", "Oct 23", "Oct 24", "Oct 25", "Oct 26"]), cls="lg:col-span-2")}
          {card("Check-in status", donut(68, "attendance rate", legend("#22C55E", "Checked in · 68") + legend("#5B1A1A", "Not checked in · 32")))}
        </div>"""
    body = stats(stat("Total registrations", "100", "users", "blue"), stat("Checked in", "68", "approve", "ok"),
                 stat("Not checked in", "32", "x", "bad"), stat("Avg. scan time", "2.4 s", "clock", "brand", "Goal: under 3 s")) + charts + \
        '<div class="mt-6">' + card("Check-in log", table("report", ["Attendee", "Ticket ID", "Booked by", "Checked in", "Scanned by", "Status"], log),
                                     f'<button type="button" class="btn-ghost btn-sm" data-export-csv="report" data-filename="attendance-uiux.csv">{icon("download", "h-4 w-4")} CSV</button>') + "</div>"
    return shell("org", "Reports", "Event Analytics", "Attendance and registration statistics for auditing.", body,
                 select(EV_OPTS, 'aria-label="Event"', "input h-11 sm:w-60", "Event") +
                 f'<button type="button" class="btn-primary" data-export-csv="report" data-filename="attendance-uiux.csv">{icon("download", "h-4 w-4")} Export CSV</button>')


# ================================================================ ADMIN
REQUESTS = [("AI & Technology Summit", "Sara Ahmed", "HKU AI Club", "12 Dec 2026", 300, "2 hours ago", "teal"),
            ("Mobile Development Bootcamp", "Omar Khaled", "DevHub", "09 Jan 2027", 50, "5 hours ago", "purple"),
            ("Cybersecurity Workshop", "Lana Shami", "SecureLab", "18 Dec 2026", 60, "Yesterday", "orange"),
            ("Engineering Career Seminar", "Ahmad Nasser", "HKU Career Center", "15 Jan 2027", 250, "Yesterday", ""),
            ("Programming Course EXP", "Sidra Alobeid", "HKU Design Club", "05 Dec 2026", 80, "2 days ago", "purple")]


def decide_buttons(name):
    return (f'<div class="flex gap-2" data-decision-actions>'
            f'<button type="button" class="btn btn-sm bg-ok-bg text-ok hover:brightness-125" data-decide="approve" data-name="{name}">Approve</button>'
            f'<button type="button" class="btn btn-sm bg-bad-bg text-bad hover:brightness-125" data-decide="reject" data-name="{name}">Reject</button></div>')


def admin_login():
    return head("Admin login") + f"""<body class="grid min-h-screen place-items-center bg-ink-900 px-4 py-10">
  <main id="main" class="w-full max-w-md">
    <div class="mb-8 flex items-center justify-center gap-2.5">
      <img src="assets/img/logo-mark.svg" alt="" class="h-10 w-10"><span class="text-3xl font-bold tracking-tight"><span class="text-brand">QR</span>vent</span>
    </div>
    <section class="card p-6 sm:p-8" data-anim="auth">
      <span class="grid h-12 w-12 place-items-center rounded-xl bg-brand-soft text-brand">{icon("shield", "h-6 w-6")}</span>
      <h1 class="mt-5 text-2xl font-bold">Admin portal</h1>
      <p class="mt-1 text-sm text-txt-muted">Sign in to manage events, approvals and organizers.</p>
      <form class="mt-6 space-y-5" data-api-form="admin-login" novalidate>
        {field("Admin email", '<input class="input" id="email" name="email" type="email" autocomplete="username" placeholder="admin@qrvent.app" required>', "email")}
        <div><label class="label" for="password">Password</label>
          <div class="relative"><input class="input pr-16" id="password" name="password" type="password" autocomplete="current-password" placeholder="Your password" required>
          <button type="button" class="absolute inset-y-0 right-2 my-auto h-8 rounded-md px-2 text-xs font-semibold text-txt-muted hover:text-txt" data-toggle-password="password">Show</button></div></div>
        <p class="hidden rounded-lg border border-bad-solid/50 bg-bad-bg/40 px-3 py-2.5 text-sm text-bad" role="alert" data-form-error></p>
        <button type="submit" class="btn-primary h-12 w-full text-base">Sign in</button>
      </form>
      <p class="mt-6 flex items-center gap-2 rounded-lg bg-ink-600 p-3 text-xs text-txt-muted">{icon("alert", "h-4 w-4 shrink-0 text-warn")} Restricted area. Sign-in attempts are logged. Demo: an email containing “admin”, e.g. admin@qrvent.app, with any password.</p>
    </section>
    <p class="mt-6 text-center text-sm text-txt-muted"><a href="index.html" class="hover:text-txt">← Back to QRvent</a></p>
  </main>
""" + end()


def admin_dashboard():
    rows = [tr([f'<span class="font-medium">{t}</span><span class="block text-xs text-txt-muted">{d}</span>', person(o), badge("Pending"), decide_buttons(t)], search=t)
            for t, o, _, d, *_ in REQUESTS[:4]]
    activity = "".join(f"""<li class="flex gap-3 py-3"><span class="mt-0.5 grid h-8 w-8 shrink-0 place-items-center rounded-full {c}">{icon(i, "h-4 w-4")}</span>
              <div><p class="text-sm">{t}</p><p class="text-xs text-txt-muted">{w}</p></div></li>"""
                       for i, c, t, w in [("approve", "bg-ok-bg text-ok", "You approved <b>UI/UX Design Workshop</b>", "Today, 9:12 AM"),
                                          ("user", "bg-[#1E3A8A] text-[#93C5FD]", "New organizer <b>DevHub</b> signed up", "Today, 8:40 AM"),
                                          ("x", "bg-bad-bg text-bad", "You rejected <b>Engineering Career Seminar</b>", "Yesterday"),
                                          ("ticket", "bg-brand-soft text-brand", "<b>1,000th</b> ticket issued this term 🎉", "2 days ago")])
    body = stats(stat("Total events", "24", "calendar", "blue"), stat("Pending approvals", "5", "clock", "warn"),
                 stat("Approved events", "18", "approve", "ok"), stat("Rejected", "1", "x", "bad"),
                 stat("Organizers", "12", "users", "purple"), stat("Registrations", "1,284", "ticket", "brand", "+142 this week"),
                 cols="sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-6") + f"""
        <div class="mt-6 grid items-start gap-6 2xl:grid-cols-3">
          {card("Recent event requests", table("requests", ["Event", "Organizer", "Status", "Decision"], rows, "640px"), '<a href="admin-approvals.html" class="text-sm font-semibold text-brand hover:underline">View all</a>', "2xl:col-span-2")}
          {card("Platform activity", f'<ul class="divide-y divide-line">{activity}</ul>')}
        </div>"""
    return shell("admin", "Dashboard", "Admin Dashboard", "Overview of events and organizer activity.", body,
                 f'<a href="admin-approvals.html" class="btn-primary">{icon("approve", "h-4 w-4")} Review requests (5)</a>')


def admin_approvals():
    items = ""
    for t, o, org, d, cap, when, img in REQUESTS:
        items += f"""<article class="card flex flex-col gap-4 p-4 sm:flex-row sm:items-center" data-decision-item data-anim="reveal">
            <div class="event-img {img} h-32 w-full shrink-0 rounded-xl sm:h-24 sm:w-40" aria-hidden="true"></div>
            <div class="min-w-0 flex-1">
              <div class="flex flex-wrap items-center gap-2"><h2 class="font-semibold">{t}</h2>{badge("Pending")}</div>
              <p class="mt-1 text-sm text-txt-muted">{d} · {cap} seats · by <span class="text-txt-sub">{o}</span> ({org})</p>
              <p class="mt-1 text-xs text-txt-faint">Submitted {when}</p>
            </div>
            <div class="flex flex-wrap gap-2">
              <a href="admin-event-review.html" class="btn-ghost btn-sm">{icon("eye", "h-4 w-4")} Review</a>
              {decide_buttons(t)}
            </div>
          </article>"""
    tabs = "".join(f'<button type="button" class="chip{" bg-brand border-brand text-white" if i == 0 else ""}" data-toast-msg="{m}">{l}</button>'
                   for i, (l, m) in enumerate([("Pending (5)", ""), ("Approved (18)", "Approved events are listed in Manage Events."), ("Rejected (1)", "Rejected events are listed in Manage Events.")]))
    body = f'<div class="mb-5 flex gap-2 overflow-x-auto">{tabs}</div><div class="space-y-4">{items}</div>'
    return shell("admin", "Event Approvals", "Event Approvals", "Review new events before they become visible to the public.", body)


def admin_review():
    checks = "".join(f'<label class="flex items-start gap-3 py-2 text-sm text-txt-sub"><input type="checkbox" class="mt-0.5 h-4 w-4 rounded border-line-strong bg-ink-600 text-brand focus:ring-brand"{" checked" if c else ""}> {t}</label>'
                     for t, c in [("Title and description are clear", True), ("Date, time and location are complete", True), ("Capacity is realistic for the venue", True), ("Banner image is appropriate", False), ("Organizer account is verified", True)])
    body = f"""<a href="admin-approvals.html" class="mb-5 inline-flex items-center gap-2 text-sm text-txt-muted hover:text-txt">{icon("back", "h-4 w-4")} Back to approvals</a>
        <div class="grid items-start gap-6 xl:grid-cols-3">
          <section class="card min-w-0 overflow-hidden xl:col-span-2" data-anim="reveal">
            <div class="event-img teal aspect-[16/7]" aria-hidden="true"></div>
            <div class="p-5 sm:p-6">
              <div class="flex flex-wrap gap-2"><span class="badge-blue">Conference</span><span class="badge-purple">On-site</span>{badge("Pending")}</div>
              <h2 class="mt-3 text-2xl font-bold">AI &amp; Technology Summit</h2>
              <dl class="mt-5 grid gap-4 sm:grid-cols-2">
                {"".join(f'<div class="flex gap-3"><span class="text-txt-muted">{icon(i)}</span><div><dt class="text-xs text-txt-muted">{a}</dt><dd class="font-medium">{b}</dd></div></div>' for i, a, b in [("calendar", "Date", "Saturday, 12 December 2026"), ("clock", "Time", "9:30 AM – 5:00 PM"), ("pin", "Location", "Gaziantep, HKU Conference Center"), ("users", "Capacity", "300 seats · max 5 per booking"), ("ticket", "Registration deadline", "10 December 2026"), ("calendar", "Submitted", "Today, 10:14 AM")])}
              </dl>
              <h3 class="mt-6 font-semibold">Description</h3>
              <p class="mt-2 leading-relaxed text-txt-muted">A full-day summit on applied AI with talks from industry speakers, a student project showcase and hands-on sessions on machine learning tools. Lunch and certificates are included for checked-in attendees.</p>
            </div>
          </section>
          <div class="min-w-0 space-y-6">
            {card("Organizer", f'''{person("Sara Ahmed", "sara@example.com")}
              <dl class="mt-4 space-y-2 text-sm"><div class="flex justify-between"><dt class="text-txt-muted">Organization</dt><dd>HKU AI Club</dd></div>
              <div class="flex justify-between"><dt class="text-txt-muted">Past events</dt><dd>3 (all approved)</dd></div>
              <div class="flex justify-between"><dt class="text-txt-muted">Account</dt><dd>{badge("Verified")}</dd></div></dl>''')}
            {card("Review checklist", checks)}
            <form class="card p-5 sm:p-6" data-review-form data-anim="reveal" novalidate>
              <label class="label" for="note">Note to organizer</label>
              <textarea id="note" class="input h-auto min-h-24 py-3" rows="3" placeholder="Required when rejecting — explain what to change."></textarea>
              <div class="mt-4 grid grid-cols-2 gap-2">
                <button type="button" class="btn border border-bad-solid text-bad hover:bg-bad-bg" data-review="reject">Reject</button>
                <button type="button" class="btn bg-ok-solid text-ink-900 hover:brightness-110" data-review="approve">Approve</button>
              </div>
            </form>
          </div>
        </div>"""
    return shell("admin", "Event Approvals", "Event Details for Review", "Check the details, then approve or reject.", body)


def admin_events():
    data = [(EVENTS[0], "Sidra Alobeid", "Approved", "68 / 100"), (EVENTS[1], "Sidra Alobeid", "Pending", "15 / 80"),
            (EVENTS[2], "Sara Ahmed", "Pending", "—"), (EVENTS[3], "Lana Shami", "Approved", "51 / 60"),
            (EVENTS[4], "Omar Khaled", "Approved", "50 / 50"), (EVENTS[5], "Ahmad Nasser", "Rejected", "—")]
    rows = [tr([f'<div class="flex items-center gap-3"><span class="event-img {e["img"]} h-10 w-14 shrink-0 rounded-md" aria-hidden="true"></span><span class="font-medium">{e["title"]}</span></div>',
                person(o), e["date"], badge(s), r,
                f'<div class="flex gap-2"><a href="admin-event-review.html" class="btn-ghost btn-sm">View</a>'
                + (f'<button type="button" class="btn-ghost btn-sm" data-toggle-status data-on="Approved" data-off="Suspended" data-label-on="Suspend" data-label-off="Restore">Suspend</button>' if s == "Approved" else "") + "</div>"],
               s.lower(), f'{e["title"]} {o}') for e, o, s, r in data]
    tools = f"""<div class="mb-4 flex flex-col gap-3 sm:flex-row sm:items-center">
          {search_box("events", "Search events or organizers…")}
          {select([("", "All statuses"), ("approved", "Approved"), ("pending", "Pending"), ("rejected", "Rejected")], 'data-table-filter="events"', "input h-10 sm:w-44", "Status")}
          <p class="text-sm text-txt-muted sm:ml-auto"><span data-count-for="events">6</span> events</p></div>"""
    return shell("admin", "Manage Events", "Manage Events", "All events on the platform, from every organizer.",
                 card("", tools + table("events", ["Event", "Organizer", "Date", "Status", "Registrations", "Actions"], rows, "860px")),
                 f'<button type="button" class="btn-ghost" data-export-csv="events" data-filename="qrvent-events.csv">{icon("download", "h-4 w-4")} Export CSV</button>')


def admin_organizers():
    data = [("Sidra Alobeid", "sidra@example.com", "HKU Design Club", 8, "Sep 2026", "Active"),
            ("Sara Ahmed", "sara@example.com", "HKU AI Club", 4, "Sep 2026", "Active"),
            ("Omar Khaled", "omar@example.com", "DevHub", 1, "Nov 2026", "Pending verification"),
            ("Lana Shami", "lana@example.com", "SecureLab", 3, "Oct 2026", "Active"),
            ("Ahmad Nasser", "ahmad@example.com", "HKU Career Center", 2, "Oct 2026", "Active"),
            ("Yusuf Demir", "yusuf@example.com", "Robotics Society", 0, "Nov 2026", "Suspended")]
    rows = []
    for n, e, o, ev, j, s in data:
        if s == "Pending verification":
            act = decide_buttons(n).replace("Approve", "Verify")
        elif s == "Active":
            act = '<button type="button" class="btn-ghost btn-sm" data-toggle-status data-on="Active" data-off="Suspended" data-label-on="Suspend" data-label-off="Restore">Suspend</button>'
        else:
            act = '<button type="button" class="btn-ghost btn-sm" data-toggle-status data-on="Active" data-off="Suspended" data-label-on="Suspend" data-label-off="Restore" data-start-off>Restore</button>'
        rows.append(tr([person(n, e), o, str(ev), j, badge(s), f'<div data-decision-item>{act}</div>' if "Verify" in act else act],
                       "pending" if "Pending" in s else s.lower(), f"{n} {e} {o}"))
    tools = f"""<div class="mb-4 flex flex-col gap-3 sm:flex-row sm:items-center">
          {search_box("orgs", "Search organizers…")}
          {select([("", "All statuses"), ("active", "Active"), ("pending", "Pending verification"), ("suspended", "Suspended")], 'data-table-filter="orgs"', "input h-10 sm:w-52", "Status")}
          <p class="text-sm text-txt-muted sm:ml-auto"><span data-count-for="orgs">6</span> organizers</p></div>"""
    body = stats(stat("Organizers", "12", "users", "blue"), stat("Active", "10", "approve", "ok"), stat("Waiting verification", "1", "clock", "warn"),
                 stat("Suspended", "1", "x", "bad")) + '<div class="mt-6">' + card("", tools + table("orgs", ["Organizer", "Organization", "Events", "Joined", "Status", "Actions"], rows, "820px")) + "</div>"
    return shell("admin", "Organizers", "Organizers", "Verify new organizers and manage their access.", body)


def admin_registrations():
    tools = f"""<div class="mb-4 flex flex-col gap-3 sm:flex-row sm:items-center">
          {search_box("allregs", "Search name, email, ticket…")}
          {select([("", "All statuses"), ("checked", "Checked in"), ("pending", "Not checked in"), ("noshow", "No-show")], 'data-table-filter="allregs"', "input h-10 sm:w-44", "Status")}
          <p class="text-sm text-txt-muted sm:ml-auto">Showing <span data-count-for="allregs">8</span> of 1,284</p></div>"""
    return shell("admin", "Registrations", "Registrations (All Events)", "Every booking on the platform, across all events.",
                 card("", tools + table("allregs", ["#", "Attendee", "Booked by", "Ticket ID", "Event", "Registered", "Check-in", "Action"], reg_rows(True), "980px")),
                 f'<button type="button" class="btn-primary" data-export-csv="allregs" data-filename="qrvent-registrations.csv">{icon("download", "h-4 w-4")} Export CSV</button>')


def admin_analytics():
    top = [tr([f'<span class="font-medium">{t}</span>', str(r), str(c), f'<div class="flex items-center gap-3">{bar(p, "bg-ok-solid")}<span class="text-xs">{p}%</span></div>'])
           for t, r, c, p in [("AI & Technology Summit", 286, 231, 81), ("UI/UX Design Workshop", 100, 68, 68), ("Engineering Career Seminar", 240, 168, 70), ("Cybersecurity Workshop", 60, 51, 85)]]
    cats = "".join(f'<div><div class="flex justify-between text-sm"><span>{c}</span><span class="text-txt-muted">{n}</span></div><div class="mt-1.5 h-2 rounded-full bg-line" role="progressbar" aria-valuenow="{p}" aria-valuemin="0" aria-valuemax="100"><div class="h-full rounded-full" style="width:{p}%;background:{col}"></div></div></div>'
                   for c, n, p, col in [("Workshops", 9, 75, "#FF6A1A"), ("Seminars", 6, 50, "#8B5CF6"), ("Courses", 5, 42, "#3B82F6"), ("Conferences", 4, 33, "#14B8A6")])
    body = stats(stat("Registrations", "1,284", "ticket", "brand", "+12% vs last month"), stat("Check-in rate", "74%", "approve", "ok"),
                 stat("Active organizers", "10", "users", "purple"), stat("Avg. scan time", "2.4 s", "clock", "blue", "Goal: under 3 s")) + f"""
        <div class="mt-6 grid gap-6 lg:grid-cols-3">
          {card("Events per month", bar_chart([2, 3, 5, 4, 6, 4], ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]), cls="lg:col-span-2")}
          {card("Events by category", f'<div class="space-y-4">{cats}</div>')}
        </div>
        <div class="mt-6 grid items-start gap-6 2xl:grid-cols-2">
          {card("Registrations (last 6 months)", line_chart([96, 140, 210, 188, 290, 360], ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], color="#8B5CF6"))}
          {card("Top events by attendance", table("top", ["Event", "Registered", "Checked in", "Rate"], top, "560px"))}
        </div>"""
    return shell("admin", "Analytics", "Analytics", "How the platform is used across all events.", body,
                 select([("6m", "Last 6 months"), ("30d", "Last 30 days"), ("term", "This term")], 'aria-label="Period"', "input h-11 sm:w-44", "Period"))


def admin_settings():
    general = f"""<div class="grid gap-5 sm:grid-cols-2">
            {field("Platform name", '<input class="input" id="pname" value="QRvent">', "pname")}
            {field("Support email", '<input class="input" id="pmail" type="email" value="support@qrvent.app">', "pmail")}
          </div>"""
    booking = f"""<div class="grid gap-5 sm:grid-cols-2">
            {field("Max tickets per booking", '<select class="input" id="maxb"><option>1</option><option>2</option><option>3</option><option>4</option><option selected>5</option></select>', "maxb")}
            {field("Close registration before event", '<select class="input" id="close"><option>1 hour</option><option selected>24 hours</option><option>48 hours</option></select>', "close")}
          </div>
          <div class="mt-2 divide-y divide-line">{switch("Require admin approval for new events", "Events stay hidden until an admin approves them.", True, "s1")}{switch("Allow group bookings", "Attendees can book tickets for guests.", True, "s2")}</div>"""
    checkin = f'<div class="divide-y divide-line">{switch("Allow manual ticket code entry", "Assistants can type a code when a QR won't scan.", True, "s3")}{switch("Block duplicate check-ins", "Reject tickets that were already scanned (recommended).", True, "s4")}{switch("Show attendee name on scan", "Display the attendee name on the scanner screen.", False, "s5")}</div>'
    security = f"""<div class="grid gap-5 sm:grid-cols-2">{field("Session timeout", '<select class="input" id="sess"><option>30 minutes</option><option selected>2 hours</option><option>8 hours</option></select>', "sess")}</div>
          <div class="mt-2 divide-y divide-line">{switch("Two-step verification for admins", "Ask for a code from an authenticator app at sign-in.", False, "s6")}</div>"""
    body = f"""<div class="grid items-start gap-6 xl:grid-cols-2">
          {card("General", general)}{card("Bookings", booking)}{card("Check-in", checkin)}{card("Security", security)}
        </div>
        <div class="sticky bottom-4 mt-6 flex justify-end gap-2 rounded-2xl border border-line bg-ink-800/95 p-3 backdrop-blur">
          <button type="button" class="btn-ghost" data-toast-msg="Changes discarded.">Cancel</button>
          <button type="button" class="btn-primary" data-toast-msg="Settings saved." data-toast-tone="ok">Save changes</button>
        </div>"""
    return shell("admin", "Settings", "Settings", "Platform-wide rules for bookings, check-in and security.", body)


PAGES = {
    "org-dashboard.html": org_dashboard, "org-events.html": org_events, "org-create-event.html": org_create,
    "org-registrations.html": org_registrations, "org-assistants.html": org_assistants, "org-scanner.html": org_scanner,
    "org-reports.html": org_reports,
    "admin-login.html": admin_login, "admin-dashboard.html": admin_dashboard, "admin-approvals.html": admin_approvals,
    "admin-event-review.html": admin_review, "admin-events.html": admin_events, "admin-organizers.html": admin_organizers,
    "admin-registrations.html": admin_registrations, "admin-analytics.html": admin_analytics, "admin-settings.html": admin_settings,
}
