"""Login, Sign up and Admin login — styled like the animated home page.
Imported by build.py — run `python build.py`.
Styles: assets/css/home.css (shared phone/ticket/shards) + assets/css/auth.css.  Motion: assets/js/auth.js.
"""
from build import head, header, icon, I, LOGO, QR_LIB

I.setdefault("lock", '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>')
I.setdefault("building", '<path d="M4 21V5a1 1 0 0 1 1-1h9a1 1 0 0 1 1 1v16M15 9h4a1 1 0 0 1 1 1v11M3 21h18M8 8h3M8 12h3M8 16h3"/>')


def auth_head(title):
    h = head(title)
    h = h.replace('<link rel="stylesheet" href="assets/css/styles.css">',
                  '<link rel="stylesheet" href="assets/css/styles.css">\n'
                  '  <link rel="stylesheet" href="assets/css/home.css">\n'
                  '  <link rel="stylesheet" href="assets/css/auth.css">')
    return h.replace('family=Inter:wght@400;500;600;700&display=swap',
                     'family=Inter:wght@400;500;600;700&family=Unbounded:wght@600;700;800&display=swap')


def phone(screen):
    return f"""        <div class="auth-stage" aria-hidden="true">
          <div id="shards"></div>
          <div class="phone3d" id="auth-phone">
            <div class="phone-body"><div class="phone-screen">
              <div class="phone-notch"></div>
              {screen}
              <div class="phone-shine"></div>
            </div></div>
          </div>
        </div>"""


TICKET = """<div class="ticket-ui">
                <div class="t-top"></div>
                <span class="t-k">ADMIT ONE · 1 OF 1</span>
                <span class="t-h">Example Event</span>
                <span class="t-m">20 Nov · 10:00 · Your City</span>
                <div class="t-qr" data-qr="QRV-EXAMPLE-0001"></div>
                <span class="t-name">Your Name</span>
                <span class="t-badge">Valid · Not checked in</span>
              </div>"""

BOOKING = """<div class="mini">
                <span class="text-[10px] font-bold tracking-widest text-brand">CREATE ACCOUNT</span>
                <span class="text-base font-bold leading-tight">Welcome to QRvent</span>
                <div class="row">Your Name</div>
                <div class="row">you@example.com</div>
                <div class="row">••••••••</div>
                <div class="row" style="border-style:dashed;color:var(--brand)">Attendee · Organizer</div>
                <div class="btn">Create account</div>
              </div>"""

SCAN = """<div class="scan-view">
                <div class="scan-frame"><div data-qr="QRV-EXAMPLE-ADMIN" style="width:100%;height:100%"></div></div>
                <div class="scan-line" id="auth-scan-line"></div>
                <div class="scan-ok">
                  <span class="chk"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg></span>
                  <span><b class="block text-[12px] text-ok">Access granted</b><span class="text-[10px] text-txt-sub">Admin · Example</span></span>
                </div>
              </div>"""


LOGO_TOP = f'<div class="mb-8" data-auth-in>{LOGO}</div>'


def visual(eyebrow, title_lines, copy, screen, points, top=LOGO_TOP):
    pts = "".join(f'<span class="auth-point" data-auth-in>{icon(i, "h-4 w-4")}{t}</span>' for i, t in points)
    lines = "\n".join(f'          <span class="split-line" data-split-auth>{l}</span>' for l in title_lines)
    return f"""    <section class="auth-visual" aria-hidden="false">
      <div class="grid-bg" aria-hidden="true"></div>
      <div class="glow" style="width:520px;height:520px;left:-180px;top:-200px;background:rgba(255,106,26,.30)"></div>
      <div class="glow" style="width:560px;height:560px;right:-220px;bottom:-260px;background:rgba(59,91,219,.32)"></div>
      <div class="glow" id="auth-glow" style="width:360px;height:360px;left:-180px;top:-180px;background:rgba(255,106,26,.14)"></div>
      <div class="relative z-[2]">
        {top}
        <span class="eyebrow" data-auth-in><span class="dot"></span>{eyebrow}</span>
        <h1 class="auth-title" aria-label="{' '.join(l.split('<')[0] for l in title_lines)}">
{lines}
        </h1>
        <p class="auth-copy" data-auth-in>{copy}</p>
      </div>
{phone(screen)}
      <div class="auth-points">{pts}</div>
    </section>"""


def fld(label, fid, inp_icon, inp, extra=""):
    return f"""        <div data-field>
          <label class="label" for="{fid}">{label}</label>
          <div class="f-wrap">{icon(inp_icon)}{inp}</div>{extra}
        </div>"""


def pw_input(fid, name, ac, ph, minlen=""):
    ml = f' minlength="{minlen}"' if minlen else ""
    return (f'<input class="input pr-16" id="{fid}" name="{name}" type="password" autocomplete="{ac}"{ml} placeholder="{ph}" required>'
            f'<button type="button" class="peek" data-toggle-password="{fid}">Show</button>')


ERROR = '<p class="hidden rounded-xl border border-bad-solid/50 bg-bad-bg/40 px-3 py-2.5 text-sm text-bad" role="alert" data-form-error></p>'


def page(title, vis, card, with_header=True):
    hd = header() if with_header else '<body class="min-h-screen flex flex-col">\n'
    return (auth_head(title) + hd + f"""  <div class="cursor-dot" aria-hidden="true"></div><div class="cursor-ring" aria-hidden="true"></div>
  <main id="main" class="auth-main{'' if with_header else ' no-header'}">
{vis}
    <div class="auth-side">
      <section class="auth-card" data-auth-card>
{card}
      </section>
    </div>
  </main>
  <script src="assets/js/api.js"></script>
  <script src="assets/js/pages.js"></script>
{QR_LIB}  <script src="assets/js/main.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
  <script src="assets/js/auth.js"></script>
  <script src="assets/js/moments.js"></script>
</body>
</html>
""")


def page_login():
    vis = visual("Log in", ["Welcome", 'back<span class="accent">.</span>'],
                 "Your tickets are waiting. Organizers go straight to their dashboard.", TICKET,
                 [("qr", "QR ticket in seconds"), ("users" if "users" in I else "user", "Book for friends"), ("scan", "Fast check-in")])
    card = f"""        <span class="eyebrow" data-field><span class="dot"></span>Sign in</span>
        <h2 class="auth-h mt-4" data-field>Log in</h2>
        <p class="mt-2 text-sm text-txt-muted" data-field>Use the email you registered with.</p>
        <form class="mt-7 space-y-5" data-api-form="login" novalidate>
{fld("Email", "email", "mail", '<input class="input" id="email" name="email" type="email" autocomplete="email" placeholder="you@example.com" required>')}
        <div data-field>
          <div class="flex items-center justify-between"><label class="label" for="password">Password</label><a href="#" class="mb-2 text-xs font-semibold text-brand hover:underline">Forgot password?</a></div>
          <div class="f-wrap">{icon("lock")}{pw_input("password", "password", "current-password", "Your password")}</div>
        </div>
        <label class="flex items-center gap-3 text-sm text-txt-sub" data-field>
          <input type="checkbox" name="remember" class="h-4 w-4 rounded border-line-strong bg-ink-600 text-brand focus:ring-brand"> Keep me signed in
        </label>
        {ERROR}
        <div data-field><button type="submit" class="btn-primary auth-submit magnetic" data-magnetic-strength="0.12">Log in {icon("arrow", "h-4 w-4")}</button></div>
        <p class="auth-or" data-field>NEW HERE?</p>
        <div data-field><a href="signup.html" class="btn-ghost h-12 w-full rounded-[.95rem]">Create an account</a></div>
        <p class="auth-note" data-field><span class="font-semibold text-txt">Demo:</span> any email and password work. Use an email containing <span class="font-mono text-brand">org</span> (e.g. organizer@qrvent.app) to open the organizer dashboard. Admins sign in at <a href="admin-login.html" class="font-semibold text-brand hover:underline">admin login</a>.</p>
        </form>"""
    return page("Log in", vis, card)


def page_signup():
    vis = visual("Create account", ["Join", '<span class="accent">QR</span>vent.'],
                 "Book tickets for you and your friends — or publish your own events as an organizer.", BOOKING,
                 [("ticket", "Free for attendees"), ("calendar", "Publish events"), ("shield", "Copy-proof tickets")])
    card = f"""        <span class="eyebrow" data-field><span class="dot"></span>Get started</span>
        <h2 class="auth-h mt-4" data-field>Sign up</h2>
        <p class="mt-2 text-sm text-txt-muted" data-field>It takes a minute. No app to install.</p>
        <form class="mt-7 space-y-5" data-api-form="register" novalidate>
        <input type="hidden" name="role" id="role" value="attendee">
        <div class="role-switch" data-role-switch data-active="attendee" role="group" aria-label="Account type" data-field>
          <span class="pill" aria-hidden="true"></span>
          <button type="button" data-role="attendee" aria-pressed="true">{icon("ticket", "h-4 w-4")} Attendee</button>
          <button type="button" data-role="organizer" aria-pressed="false">{icon("calendar", "h-4 w-4")} Organizer</button>
        </div>
{fld("Full name", "fullname", "user", '<input class="input" id="fullname" name="fullname" autocomplete="name" placeholder="Your full name" required>')}
        <div class="hidden" data-role-only="organizer">
          <label class="label" for="org">Organization / club</label>
          <div class="f-wrap">{icon("building")}<input class="input" id="org" name="organization" placeholder="e.g. Example Club"></div>
          <p class="mt-1.5 text-xs text-txt-faint">New organizer accounts are reviewed by an admin before your first event goes live.</p>
        </div>
{fld("Email", "email", "mail", '<input class="input" id="email" name="email" type="email" autocomplete="email" placeholder="you@example.com" required>')}
{fld("Password", "password", "lock", pw_input("password", "password", "new-password", "Min. 8 characters", 8), '<div class="pw-meter" data-pw-meter data-score="0" aria-hidden="true"><i></i><i></i><i></i><i></i></div>')}
{fld("Confirm password", "password2", "lock", pw_input("password2", "confirm_password", "new-password", "Repeat password", 8))}
        <label class="flex items-start gap-3 text-sm text-txt-sub" data-field>
          <input type="checkbox" class="mt-0.5 h-4 w-4 rounded border-line-strong bg-ink-600 text-brand focus:ring-brand" required>
          <span>I agree to the <a href="#" class="font-semibold text-brand hover:underline">Terms</a> &amp; <a href="#" class="font-semibold text-brand hover:underline">Privacy Policy</a></span>
        </label>
        {ERROR}
        <div data-field><button type="submit" class="btn-primary auth-submit magnetic" data-magnetic-strength="0.12">Create account {icon("arrow", "h-4 w-4")}</button></div>
        <p class="text-center text-sm text-txt-muted" data-field>Already have an account? <a href="login.html" class="font-semibold text-brand hover:underline">Log in</a></p>
        </form>"""
    return page("Create your account", vis, card)


def page_admin_login():
    vis = visual("Restricted area", ["Admin", 'portal<span class="accent">.</span>'],
                 "Approve events, manage organizers and watch every check-in across the platform.", SCAN,
                 [("approve", "Event approvals"), ("users" if "users" in I else "user", "Organizers"), ("chart", "Live analytics")])
    card = f"""        <div class="flex items-center justify-between gap-3" data-field>
          <span class="grid h-12 w-12 place-items-center rounded-2xl bg-brand-soft text-brand">{icon("shield", "h-6 w-6")}</span>
          <span class="restricted">{icon("alert", "h-3.5 w-3.5")} Restricted</span>
        </div>
        <h2 class="auth-h mt-6" data-field>Admin sign in</h2>
        <p class="mt-2 text-sm text-txt-muted" data-field>Manage events, approvals and organizers.</p>
        <form class="mt-7 space-y-5" data-api-form="admin-login" novalidate>
{fld("Admin email", "email", "mail", '<input class="input" id="email" name="email" type="email" autocomplete="username" placeholder="admin@qrvent.app" required>')}
{fld("Password", "password", "lock", pw_input("password", "password", "current-password", "Your password"))}
        {ERROR}
        <div data-field><button type="submit" class="btn-primary auth-submit magnetic" data-magnetic-strength="0.12">Sign in {icon("arrow", "h-4 w-4")}</button></div>
        <p class="auth-note" data-field>Sign-in attempts are logged. <span class="font-semibold text-txt">Demo:</span> an email containing “admin”, e.g. admin@qrvent.app, with any password.</p>
        <p class="text-center text-sm text-txt-muted" data-field><a href="index.html" class="hover:text-txt">← Back to QRvent</a></p>
        </form>"""
    return page("Admin login", vis, card, with_header=False)


PAGES = {"login.html": page_login, "signup.html": page_signup, "admin-login.html": page_admin_login}
