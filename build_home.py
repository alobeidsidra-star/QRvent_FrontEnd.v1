"""The animated home page (index.html). Imported by build.py — run `python build.py`."""
from build import head, header, icon, FOOTER, EVENTS, event_card


def section_head(eyebrow, title_html, sub="", center=False):
    align = "text-center mx-auto" if center else ""
    s = f'<p class="mt-5 max-w-xl text-lg leading-relaxed text-txt-muted {align}">{sub}</p>' if sub else ""
    return f"""<div class="{align}">
          <span class="eyebrow"><span class="dot"></span>{eyebrow}</span>
          <h2 class="font-display mt-5 text-4xl font-bold uppercase leading-[0.95] tracking-tight sm:text-6xl" data-split>{title_html}</h2>
          {s}
        </div>"""


def page_home():
    h = head("Event check-in, made simple",
             "QRvent — find events, book for your friends and walk in with a secure QR ticket.")
    h = h.replace('<link rel="stylesheet" href="assets/css/styles.css">',
                  '<link rel="stylesheet" href="assets/css/styles.css">\n  <link rel="stylesheet" href="assets/css/home.css">')
    h = h.replace('family=Inter:wght@400;500;600;700&display=swap',
                  'family=Inter:wght@400;500;600;700&family=Unbounded:wght@600;700;800&display=swap')
    # loader runs once per visit; skip instantly on later page loads
    h = h.replace('</head>', """  <script>try{if(sessionStorage.getItem('qrvent.loaded'))document.documentElement.classList.add('no-loader')}catch(e){}</script>
</head>""")

    hd = header()
    hd = hd.replace('<a href="index.html#about" class="nav-link">About</a>',
                    '<a href="#how" class="nav-link">How it works</a>\n<a href="#features" class="nav-link">Features</a>')
    hd = hd.replace('<a href="index.html#events" class="nav-link">Events</a>', '<a href="#events" class="nav-link">Events</a>')
    hd = hd.replace('href="index.html#about" class="block', 'href="#how" class="block').replace(">About</a>", ">How it works</a>")
    hd = hd.replace('href="index.html#events" class="block', 'href="#events" class="block')
    hd = hd.replace('href="index.html#', 'href="#')  # same-page links glide with smooth scroll

    chips = "\n".join(
        f'<button type="button" class="chip{" bg-brand border-brand text-white" if v == "all" else ""}" data-filter="{v}" aria-pressed="{str(v == "all").lower()}">{l}</button>'
        for v, l in [("all", "All"), ("workshop", "Workshops"), ("course", "Courses"), ("seminar", "Seminars"), ("conference", "Conferences")])
    cards = "\n".join(event_card(e) for e in EVENTS)
    ticker_items = "".join(f"<span>{w}<b>✦</b></span>" for w in ["Workshops", "Seminars", "Courses", "Conferences", "Competitions", "Bootcamps", "Summits"])

    steps = [
        ("01", "Book in seconds", "Pick an event, add up to four friends, confirm. No paper forms, no waiting for replies."),
        ("02", "Get your QR", "Every guest gets their own secure QR ticket — in My Tickets and in their inbox."),
        ("03", "Walk right in", "Organizers scan at the door. Valid tickets check in instantly; copies are blocked."),
    ]
    steps_html = "\n".join(f"""            <div class="story-step" data-step="{i}">
              <span class="story-num">{n}</span>
              <h3 class="font-display mt-4 text-3xl font-bold uppercase sm:text-5xl">{t}</h3>
              <p class="mt-4 max-w-md text-lg leading-relaxed text-txt-muted">{d}</p>
            </div>""" for i, (n, t, d) in enumerate(steps))

    body = f"""
  <!-- Loader -->
  <div id="loader" aria-hidden="true">
    <div class="loader-mark"><span class="loader-sq tl"></span><span class="loader-sq tr"></span><span class="loader-sq bl"></span><span class="loader-sq br"></span></div>
    <div class="loader-count"><span id="loader-num">000</span></div>
    <div class="loader-line" id="loader-line"></div>
  </div>
  <div class="cursor-dot" aria-hidden="true"></div><div class="cursor-ring" aria-hidden="true"></div>

  <main id="main">
    <!-- 1 · HERO -->
    <section class="hero" aria-labelledby="hero-title">
      <div class="glow" style="width:46vw;height:46vw;left:-12vw;top:-10vw;background:rgba(255,106,26,.28)"></div>
      <div class="glow" style="width:50vw;height:50vw;right:-16vw;bottom:-18vw;background:rgba(59,91,219,.30)"></div>
      <div class="glow" id="mouse-glow" style="width:420px;height:420px;left:-210px;top:-210px;background:rgba(255,106,26,.16)"></div>

      <div class="absolute left-0 right-0 top-6 z-[3] flex justify-center px-4" data-hero-in>
        <span class="eyebrow rounded-full border border-line bg-ink-800/70 px-4 py-2 backdrop-blur"><span class="dot"></span>Check-in in under 3 seconds</span>
      </div>

      <h1 id="hero-title" class="hero-title" aria-label="Check in.">
        <span class="split-line" data-split-hero aria-hidden="true">Check</span>
        <span class="split-line" data-split-hero aria-hidden="true">in<span class="accent">.</span></span>
      </h1>

      <div class="hero-stage" aria-hidden="true">
        <div id="shards"></div>
        <div class="phone3d" id="hero-phone">
          <div class="phone-body">
            <div class="phone-screen">
              <div class="phone-notch"></div>
              <div class="ticket-ui">
                <div class="t-top"></div>
                <span class="t-k">ADMIT ONE · 1 OF 3</span>
                <span class="t-h">Example Event</span>
                <span class="t-m">20 Nov · 10:00 · Your City</span>
                <div class="t-qr" data-qr="QRV-EXAMPLE-0001"></div>
                <span class="t-name">Your Name</span>
                <span class="t-badge">Valid · Not checked in</span>
              </div>
              <div class="phone-shine"></div>
            </div>
          </div>
        </div>
      </div>

      <div class="hero-foot">
        <p class="max-w-sm text-base leading-relaxed text-txt-muted" data-hero-in>Find workshops, seminars and competitions — book for your friends and walk in with a secure QR ticket on your phone.</p>
        <div class="scroll-hint" data-hero-in><span>SCROLL</span><span class="track"><i></i></span></div>
        <div class="flex flex-wrap gap-3 md:justify-end" data-hero-in>
          <a href="#events" class="btn-primary magnetic h-12 px-6" data-cursor>Browse events {icon("arrow", "h-4 w-4")}</a>
          <a href="signup.html" class="btn-ghost magnetic h-12 px-6" data-cursor>Create account</a>
        </div>
      </div>
    </section>

    <!-- 2 · SCROLL STORY -->
    <section id="how" class="story scroll-mt-0" aria-label="How QRvent works">
      <div class="story-pin" id="story-pin">
        <div class="mx-auto grid w-full max-w-site items-center gap-10 px-4 sm:px-6 md:grid-cols-2">
          <div class="relative md:pl-10">
            <div class="story-progress" aria-hidden="true"><i id="story-bar"></i></div>
            <span class="eyebrow mb-8"><span class="dot"></span>How it works</span>
            <div class="story-steps mt-6">
{steps_html}
            </div>
          </div>
          <div class="story-phone-wrap" aria-hidden="true">
            <div class="story-phone" id="story-phone">
              <div class="phone-body"><div class="phone-screen">
                <div class="phone-notch"></div>
                <!-- screen 1: booking -->
                <div class="screen-layer on" data-screen="0">
                  <div class="mini">
                    <span class="text-[10px] font-bold tracking-widest text-brand">BOOK YOUR SPOTS</span>
                    <span class="text-base font-bold leading-tight">Example Event</span>
                    <div class="row">Your Name</div>
                    <div class="row">Guest Example 1</div>
                    <div class="row">Guest Example 2</div>
                    <div class="row" style="border-style:dashed;color:var(--brand)">+ Add guest</div>
                    <div class="btn">Confirm booking · 3</div>
                  </div>
                </div>
                <!-- screen 2: ticket -->
                <div class="screen-layer" data-screen="1">
                  <div class="ticket-ui" style="font-size:11px">
                    <div class="t-top"></div>
                    <span class="t-k">ADMIT ONE · 1 OF 3</span>
                    <span class="t-h">Example Event</span>
                    <span class="t-m">20 Nov · 10:00 · Your City</span>
                    <div class="t-qr" data-qr="QRV-EXAMPLE-0002"></div>
                    <span class="t-name">Guest Example 1</span>
                    <span class="t-badge">Valid · Not checked in</span>
                  </div>
                </div>
                <!-- screen 3: scan -->
                <div class="screen-layer" data-screen="2">
                  <div class="scan-view">
                    <div class="scan-frame"><div data-qr="QRV-EXAMPLE-0002" style="width:100%;height:100%"></div></div>
                    <div class="scan-line" id="scan-line"></div>
                    <div class="scan-ok" id="scan-ok">
                      <span class="chk"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg></span>
                      <span><b class="block text-[13px] text-ok">Valid — checked in</b><span class="text-[11px] text-txt-sub">Guest Example 1 · 10:02 AM</span></span>
                    </div>
                  </div>
                </div>
                <div class="phone-shine"></div>
              </div></div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 3 · BENTO FEATURES -->
    <section id="features" class="relative overflow-hidden py-24 sm:py-32" aria-labelledby="features-title">
      <div class="pointer-events-none absolute left-0 top-10 z-0" aria-hidden="true"><div class="ghost-word" id="ghost-1">No paper — no queues — no fakes — no paper —</div></div>
      <div class="relative z-[1] mx-auto max-w-site px-4 sm:px-6">
        {section_head("Why QRvent", '<span id="features-title">Built for the<br><span class="text-brand">door</span> and the desk</span>', "Everything an event needs, from the first booking to the last attendance report.")}
        <div class="bento mt-14">
          <article class="bento-card b-a" data-tilt data-cursor>
            <span class="spot"></span>
            <span class="eyebrow">Group booking</span>
            <h3 class="font-display mt-4 text-3xl font-bold uppercase leading-tight sm:text-4xl">Bring your<br>whole crew</h3>
            <p class="mt-3 max-w-xs text-txt-muted">Book up to 5 tickets at once. Every friend gets their own QR — no forwarding screenshots.</p>
            <div class="avatar-stack absolute bottom-7 left-7">
              <span style="background:#FF6A1A">You</span><span style="background:#6D3FD9">G1</span><span style="background:#0EA5A4">G2</span><span style="background:#3B5BDB">G3</span><span style="background:#17223B;color:#FF6A1A">+1</span>
            </div>
          </article>
          <article class="bento-card b-b" data-tilt data-cursor>
            <span class="spot"></span>
            <div class="flex h-full items-end justify-between gap-6">
              <div><span class="eyebrow">Scan speed</span><p class="mt-2 text-txt-muted">Average check-in time</p></div>
              <span class="big-num"><span data-count="2.4" data-decimals="1">0.0</span><span class="text-brand">s</span></span>
            </div>
          </article>
          <article class="bento-card b-c" data-tilt data-cursor>
            <span class="spot"></span>
            <div class="flex h-full flex-col justify-between">
              <span class="eyebrow">Duplicate-proof</span>
              <div class="flex flex-wrap items-center gap-3">
                <span class="badge-ok text-sm">✓ Valid — checked in</span>
                <span class="badge-warn text-sm">Already checked in</span>
              </div>
              <p class="text-txt-muted">A ticket works once. A second scan — or a screenshot — is blocked on the spot.</p>
            </div>
          </article>
          <article class="bento-card b-d" data-tilt data-cursor>
            <span class="spot"></span>
            <span class="eyebrow">Assistants</span>
            <p class="mt-3 text-xl font-bold">Hand helpers the scanner — not your account.</p>
            <span class="absolute bottom-6 left-7 text-brand">{icon("shield", "h-9 w-9")}</span>
          </article>
          <article class="bento-card b-e" data-tilt data-cursor>
            <span class="spot"></span>
            <span class="eyebrow">Reports</span>
            <p class="mt-3 text-xl font-bold">Live attendance + CSV in one click.</p>
            <div class="mini-bars absolute bottom-6 left-7 right-7" aria-hidden="true"><i style="height:40%"></i><i style="height:65%"></i><i style="height:50%"></i><i style="height:85%"></i><i style="height:70%"></i><i style="height:100%"></i></div>
          </article>
          <article class="bento-card b-f" data-tilt data-cursor>
            <span class="spot"></span>
            <span class="eyebrow">No app needed</span>
            <p class="mt-3 text-xl font-bold">Runs in any browser — phone or laptop.</p>
            <div class="absolute bottom-6 left-7 flex gap-3 text-txt-muted">{icon("home", "h-7 w-7")}{icon("scan", "h-7 w-7")}{icon("ticket", "h-7 w-7")}</div>
          </article>
        </div>
      </div>
    </section>

    <!-- 4 · TICKER + EVENTS -->
    <div class="ticker" aria-hidden="true"><div class="ticker-track" id="ticker">{ticker_items}{ticker_items}</div></div>

    <section id="events" class="scroll-mt-20" aria-labelledby="events-title">
      <div class="mx-auto max-w-site px-4 py-24 sm:px-6">
        <div class="flex flex-col gap-6 md:flex-row md:items-end md:justify-between">
          {section_head("Upcoming", '<span id="events-title">Pick your<br><span class="text-brand">next</span> event</span>')}
          <label class="relative block md:w-72">
            <span class="sr-only">Search events</span>
            <span class="pointer-events-none absolute inset-y-0 left-3 grid place-items-center text-txt-faint">{icon("search", "h-4 w-4")}</span>
            <input id="event-search" type="search" class="input pl-9" placeholder="Search events or places…">
          </label>
        </div>
        <div class="mt-8 flex gap-2 overflow-x-auto pb-1" role="group" aria-label="Filter by category">
          {chips}
        </div>
        <div id="event-grid" class="mt-10 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
{cards}
        </div>
        <p id="no-events" class="hidden py-12 text-center text-txt-muted">No events match your search.</p>
      </div>
    </section>

    <!-- 5 · FINAL CTA -->
    <section class="relative overflow-hidden border-t border-line py-28 sm:py-36" aria-labelledby="cta-title">
      <div class="glow" style="width:60vw;height:60vw;left:20vw;top:10%;background:rgba(255,106,26,.16)"></div>
      <div class="relative mx-auto flex max-w-site flex-col items-center px-4 sm:px-6">
        <span class="eyebrow"><span class="dot"></span>Ready when you are</span>
        <h2 id="cta-title" class="cta-title mt-6" data-split>Get your<br><span class="text-brand">ticket.</span></h2>
        <a href="#events" class="cta-btn magnetic mt-12" data-cursor data-magnetic-strength="0.5">Browse<br>events →</a>
      </div>
    </section>
  </main>
"""
    scripts = """  <script src="assets/js/api.js"></script>
  <script src="assets/js/pages.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/qrcode-generator@1.4.4/qrcode.js"></script>
  <script src="assets/js/main.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/ScrollTrigger.min.js"></script>
  <script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script>
  <script src="assets/js/home.js"></script>
  <script src="assets/js/moments.js"></script>
</body>
</html>
"""
    return h + hd + body + FOOTER + scripts
