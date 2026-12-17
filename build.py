import sys, os, math

OUT = sys.argv[1]

# ---------- Icons (simple stroke icons) ----------
P = {
 "chat": '<path d="M21 15a2 2 0 0 1-2 2H8l-5 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/><path d="M8 9h8M8 13h5"/>',
 "laptop": '<rect x="4" y="4" width="16" height="11" rx="2"/><path d="M2 19h20"/>',
 "lock": '<rect x="4" y="4" width="16" height="11" rx="2"/><path d="M2 19h20"/><rect x="9.5" y="9" width="5" height="4" rx="1"/><path d="M10.5 9V7.5a1.5 1.5 0 0 1 3 0V9"/>',
 "bowl": '<path d="M3 11h18a9 9 0 0 1-18 0z"/><path d="M8 7c0-1.2 1.2-1.2 1.2-2.4M12 7c0-1.2 1.2-1.2 1.2-2.4M16 7c0-1.2 1.2-1.2 1.2-2.4"/>',
 "phone": '<path d="M5 3h3.5l2 5-2.5 1.5a11 11 0 0 0 6.5 6.5L16 13.5l5 2V19a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z"/>',
 "users": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17.5" cy="9" r="2.5"/><path d="M16.5 14.2c2.6.4 4.5 2.7 4.5 5.8"/>',
 "home": '<path d="M3 10.5 12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>',
 "unlink": '<path d="M9 17H7A5 5 0 0 1 7 7h2M15 7h2a5 5 0 0 1 3.5 8.5"/><path d="M3 3l18 18"/>',
 "hourglass": '<path d="M6 2h12M6 22h12M7 2c0 6 10 6 10 10S7 16 7 22M17 2c0 6-10 6-10 10s10 4 10 10"/>',
 "sparkle": '<path d="M12 3l2 5.5L19.5 10.5 14 12.5 12 18l-2-5.5L4.5 10.5 10 8.5z"/><path d="M19 3v4M17 5h4"/>',
 "heart": '<path d="M12 20s-7.5-4.6-9.3-9.2A4.8 4.8 0 0 1 12 6.5a4.8 4.8 0 0 1 9.3 4.3C19.5 15.4 12 20 12 20z"/>',
 "cycle": '<path d="M20 12a8 8 0 0 1-14.5 4.6M4 12A8 8 0 0 1 18.5 7.4"/><path d="M18.5 3v4.5H14M5.5 21v-4.5H10"/>',
 "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7z"/>',
 "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>',
 "moon": '<path d="M20 14.5A8.5 8.5 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
 "mic": '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/>',
 "check": '<path d="M4 12.5 9.5 18 20 6"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.5 3 14.5 0 18M12 3c-3 3.5-3 14.5 0 18"/>',
 "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
 "pulse": '<path d="M3 12h4l2-6 4 12 2-6h6"/>',
}
def ico(name, cls="ico"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[name]}</svg>'

DAYC = {"mon": ("var(--mon)", "var(--mon-soft)"), "wed": ("var(--wed)", "var(--wed-soft)"),
        "fri": ("var(--fri)", "var(--fri-soft)"), "bud": ("var(--bud)", "var(--bud-soft)"),
        "plum": ("var(--plum)", "var(--plum-soft)")}
def cv(k):
    c, s = DAYC[k]
    return f'--c:{c};--cs:{s}'
def kick(k):
    c, s = DAYC[k]
    return f'color:{c};background:{s}'

NAV = [
    ("index.html", "Home", None),
    ("why.html", "Why it matters", "plum"),
    ("monday.html", "Mondays", "mon"),
    ("wednesday.html", "Wednesdays", "wed"),
    ("friday.html", "Fridays", "fri"),
    ("people.html", "People & places", "bud"),
    ("ai.html", "Our use of AI", None),
]

def nutshell(items):
    lis = "".join(f'<li><span class="ic">{ico(i)}</span><span><b>{h}</b>{t}</span></li>' for i, h, t in items)
    return f'<div class="nutshell reveal"><div class="label">{ico("bolt")} In a nutshell</div><ul>{lis}</ul></div>'

def page(fname, title, desc, body, theme="", eyebrow=None, lede=None, tldr=None, home=False):
    cur = ' aria-current="page"'
    nav = "\n".join(
        f'<li><a href="{h}"{cur if h == fname else ""}>' + (f'<span class="dot" style="--c:{DAYC[k][0]}"></span>' if k else "") + f'{t}</a></li>'
        for h, t, k in NAV)
    idx = [n[0] for n in NAV].index(fname)
    pager = ""
    if not home:
        prev_ = NAV[idx - 1]; next_ = NAV[idx + 1] if idx < len(NAV) - 1 else None
        pager = '<div class="wrap"><nav class="pager" aria-label="Page navigation">'
        pager += f'<a href="{prev_[0]}">← {prev_[1]}</a>'
        pager += f'<a href="{next_[0]}">{next_[1]} →</a>' if next_ else "<span></span>"
        pager += "</nav></div>"
    hero = ""
    if not home:
        hero = f'''<header class="hero"><div class="wrap">
  <span class="kicker">{eyebrow}</span>
  <h1>{title}</h1>
  <p class="lede">{lede}</p>
  {nutshell(tldr) if tldr else ""}
</div></header>'''
    full_title = "Back to Your Roots" if home else f"{title} · Back to Your Roots"
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<script>document.documentElement.classList.add('js')</script>
<link rel="stylesheet" href="styles.css?v=3">
</head>
<body class="{theme}">
<a class="skip" href="#main">Skip to content</a>
<div class="site-header">
  <div class="wrap">
    <a class="brand" href="index.html">Back to <span>Your Roots</span></a>
    <button class="nav-toggle" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="site-nav" id="site-nav" aria-label="Main"><ul>
{nav}
    </ul></nav>
  </div>
</div>
<main id="main">
{hero}
{body}
{pager}
</main>
<footer class="site-footer"><div class="wrap">
  <strong>Back to Your Roots</strong> · a peer-led program to reduce loneliness among older immigrant adults in Australia.
  <ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t, _ in NAV)}</ul>
</div></footer>
<script>
  const b = document.querySelector('.nav-toggle'), n = document.getElementById('site-nav');
  b.addEventListener('click', () => {{ const o = n.classList.toggle('open'); b.setAttribute('aria-expanded', o); }});
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => {{ if (e.isIntersecting) {{ e.target.classList.add('in'); io.unobserve(e.target); }} }}), {{ threshold: .12 }}) : null;
  document.querySelectorAll('.reveal').forEach(el => io ? io.observe(el) : el.classList.add('in'));
  const days = document.querySelectorAll('.cal .day');
  if (days.length) days[(new Date().getDay() + 6) % 7].classList.add('today');
</script>
</body>
</html>
'''
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(html)


# ---------- Roots SVG ----------
FLAGS = [("cn", "China", 60, 190), ("in", "India", 175, 290), ("gb", "UK", 290, 215),
         ("ph", "Philippines", 400, 320), ("sy", "Syria", 500, 245), ("vn", "Vietnam", 600, 320),
         ("it", "Italy", 710, 215), ("nz", "New Zealand", 825, 290), ("za", "South Africa", 940, 190)]
R = 36

def bez(p0, p1, p2, p3, t):
    u = 1 - t
    x = u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0]
    y = u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]
    dx = 3*u*u*(p1[0]-p0[0]) + 6*u*t*(p2[0]-p1[0]) + 3*t*t*(p3[0]-p2[0])
    dy = 3*u*u*(p1[1]-p0[1]) + 6*u*t*(p2[1]-p1[1]) + 3*t*t*(p3[1]-p2[1])
    return x, y, dx, dy

def roots_svg():
    parts, defs, flags = [], [], []
    parts.append('<path class="soil" d="M300 14 C380 -6 620 -6 700 14 C600 26 400 26 300 14z"/>')
    for i, (code, name, ex, ey) in enumerate(FLAGS):
        sx = 380 + i * 30
        p0, p1, p2, p3 = (sx, 6), (sx, ey * .55), (ex, ey * .35), (ex, ey - R)
        w = 7.5 - abs(i - 4) * .7
        d = .1 + abs(i - 4) * .12
        parts.append(f'<path class="root" pathLength="1" style="--d:{d:.2f}s" stroke-width="{w:.1f}" d="M{p0[0]} {p0[1]} C{p1[0]} {p1[1]:.0f} {p2[0]} {p2[1]:.0f} {p3[0]} {p3[1]}"/>')
        for k, t in enumerate((.42, .68)):
            x, y, dx, dy = bez(p0, p1, p2, p3, t)
            L = math.hypot(dx, dy) or 1
            nx, ny = -dy / L, dx / L
            side = 1 if (i + k) % 2 else -1
            ln = 22 - k * 6
            x2, y2 = x + side * nx * ln, y + side * ny * ln + 10
            cx, cy = x + side * nx * ln * .5, y + side * ny * ln * .5 - 4
            parts.append(f'<path class="rootlet" pathLength="1" style="--d:{d+.7:.2f}s" stroke-width="2.8" d="M{x:.0f} {y:.0f} Q{cx:.0f} {cy:.0f} {x2:.0f} {y2:.0f}"/>')
        defs.append(f'<clipPath id="f{code}"><circle cx="{ex}" cy="{ey}" r="{R}"/></clipPath>')
        flags.append(f'''<g class="flag-wrap" style="--d:{d+1.45:.2f}s"><g class="flag"><title>{name}</title>
  <image href="https://flagcdn.com/{code}.svg" x="{ex-R*1.6:.0f}" y="{ey-R}" width="{R*3.2:.0f}" height="{R*2}" preserveAspectRatio="xMidYMid slice" clip-path="url(#f{code})"/>
  <circle class="flag-ring" cx="{ex}" cy="{ey}" r="{R-2}"/><circle class="flag-edge" cx="{ex}" cy="{ey}" r="{R+1}"/>
  <text x="{ex}" y="{ey+R+24}">{name}</text></g></g>''')
    return (f'<svg class="roots-svg" viewBox="0 0 1000 380" role="img" aria-label="Roots growing from the word Roots, ending in the flags of '
            + ", ".join(f[1] for f in FLAGS) + f'"><defs>{"".join(defs)}</defs>{"".join(parts)}{"".join(flags)}</svg>')


# ================= HOME =================
def cal_day(short, key, events, rest=False):
    c = f' style="{cv(key)}"' if key else ""
    return f'''<div class="day{' rest' if rest else ''}"{c}><div class="dh">{short}<span class="now">Today</span></div><div class="db">{events}</div></div>'''

def ev(key, time, icon, title, items, link=None, cls=""):
    lis = "".join(f"<li>{x}</li>" for x in items)
    a = f'<a href="{link}">Details</a>' if link else ""
    return f'<div class="ev {cls}" style="{cv(key)}"><div class="t">{time}</div><h3>{ico(icon)}{title}</h3><ul>{lis}</ul>{a}</div>'

def BUDDY(items):
    return ev("bud", "~15 min phone call", "phone", "Buddy call", items, "people.html#buddies", "buddy")

calendar = '<div class="cal">' + "".join([
    cal_day("Mon", "mon", ev("mon", "10:00–12:00", "chat", "English Circle", ["Phrase of the week", "Role-play real scenarios", "AI speaking practice"], "monday.html")),
    cal_day("Tue", "bud", BUDDY(["How are you?", "Practise Monday’s phrase"])),
    cal_day("Wed", "wed", ev("wed", "10:00–12:00", "laptop", "Digital Doorways", ["Live demo", "Hands-on mission", "Take-home step card"], "wednesday.html")),
    cal_day("Thu", "bud", BUDDY(["Did Wednesday’s task work at home?", "Friday reminder"])),
    cal_day("Fri", "fri", ev("fri", "10:00–12:30", "bowl", "Back to Your Roots", ["Cook, craft, tell stories or watch a film", "Led by participants"], "friday.html")),
    cal_day("Sat", None, '<div class="ev"><div class="t">Free</div><h3>' + ico("moon") + 'Rest &amp; family</h3><ul><li>Time with family and new friends</li></ul></div>', rest=True),
    cal_day("Sun", "bud", BUDDY(["Weekend check-in", "See you Monday?"])),
]) + '</div>'

CONDS = [
    ("unlink", "Broken social convoy", "Moving countries breaks lifelong support networks."),
    ("chat", "Language barriers", "Limited English knocks confidence and makes new friends hard to make."),
    ("lock", "Digital-by-default", "Services moved online, leaving many locked out."),
    ("hourglass", "Ageism", "Exclusion from others, and self-doubt from within."),
]
def cycle():
    cards = "".join(f'''<div class="cond c{i+1} reveal"><span class="num">{i+1}</span>{ico(ic, "ico ico-l")}<h3>{h}</h3><p>{t}</p></div>''' for i, (ic, h, t) in enumerate(CONDS))
    ring = '<div class="ring" aria-hidden="true"><svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="46" fill="none" stroke="var(--plum-soft)" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M50 4 l4 -3 M50 4 l4 3" stroke="var(--plum)" stroke-width="2" fill="none" stroke-linecap="round"/><path d="M50 96 l-4 -3 M50 96 l-4 3" stroke="var(--plum)" stroke-width="2" fill="none" stroke-linecap="round"/></svg></div>'
    center = f'<div class="center">{ico("cycle")}<div class="big">The vicious cycle</div><div class="small muted">each one feeds the next</div></div>'
    return f'<div class="cycle">{ring}{cards}{center}</div>'

TOC = f'''<div class="toc reveal">
  <div><div class="lbl">IF WE BUILD…</div><div class="ifs">
    <a href="monday.html" style="{cv('mon')}">{ico('chat')} English confidence</a>
    <a href="wednesday.html" style="{cv('wed')}">{ico('laptop')} Digital skills</a>
    <a href="friday.html" style="{cv('fri')}">{ico('home')} A sense of belonging</a>
  </div><p class="small muted" style="margin:10px 0 0">…in peer-led sessions, in spaces that feel like home</p></div>
  <div class="arrow" aria-hidden="true"><svg viewBox="0 0 70 40"><path d="M2 20h56" stroke="currentColor" stroke-width="3" fill="none"/><path d="M50 10l12 10-12 10" stroke="currentColor" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
  <div class="then"><div class="lbl">THEN…</div>
    <div class="out">{ico('users')} Social networks grow in size and quality</div>
    <div class="out">{ico('heart')} Loneliness goes down</div>
  </div>
</div>'''

page("index.html", "Back to Your Roots",
"A peer-led community program helping older immigrant adults in Australia rebuild friendships, confidence and a sense of home.",
home=True,
body=f'''
<header class="home-hero anim"><div class="wrap">
  <h1><span class="pre">Back to Your</span><span class="word">Roots</span></h1>
  {roots_svg()}
  <p class="flag-note">Roots reaching to China, India, the UK, the Philippines, Syria, Vietnam, Italy, New Zealand and South Africa.</p>
  <p class="tagline">Helping older immigrant adults in Australia rebuild friendships, confidence and a sense of home — three mornings a week, in their own language, among people who share their roots.</p>
</div></header>

<section><div class="wrap">
  <div class="center"><span class="kicker" style="{kick('fri')}">Where it began</span><h2>Our origin story</h2></div>
  <div class="origin" style="margin-top:34px">
    <div class="reveal">
      <div class="speech"><p>We don’t celebrate our traditions anymore because <span class="hl">who is there to celebrate with?</span> We have no friends here, even though we are here for 13 years.</p></div>
      <div class="speaker"><span class="av">{ico('heart')}</span><b>An elderly Syrian woman</b></div>
    </div>
    <ul class="origin-points reveal">
      <li><span class="icon-bub" style="{cv('plum')}">{ico('users')}</span><div><b>A “double jeopardy”</b><p>Growing older <i>and</i> being a minority leaves many older migrants isolated and lonely.</p></div></li>
      <li><span class="icon-bub" style="{cv('fri')}">{ico('pulse')}</span><div><b>It harms health</b><p>Isolation is linked to stroke, heart disease, cognitive decline, depression and early death.</p></div></li>
      <li><span class="icon-bub" style="{cv('wed')}">{ico('target')}</span><div><b>And costs more</b><p>Lonely older people visit doctors more often, partly just to talk to someone.</p></div></li>
    </ul>
  </div>
</div></section>

<section class="band theme-plum"><div class="wrap">
  <div class="center"><span class="kicker">The problem</span><h2>4 things that keep people isolated</h2>
  <p class="sub">They feed each other, so the cycle rarely breaks without help.</p></div>
  {cycle()}
  <p class="center" style="margin-top:28px"><a href="why.html">See the full causal map →</a></p>
</div></section>

<section><div class="wrap">
  <div class="center"><span class="kicker" style="{kick('bud')}">The program</span><h2>How it works</h2>
  <p class="sub">A small group of people who share your language and culture, meeting in a space that feels like home.</p></div>
  <div class="facts reveal">
    <a class="fact" href="people.html#cohorts" style="{cv('bud')};text-decoration:none">{ico('users')}<strong>12–20</strong><span>people per group</span></a>
    <a class="fact" href="people.html#cohorts" style="{cv('mon')};text-decoration:none">{ico('globe')}<strong>Same</strong><span>language &amp; culture</span></a>
    <a class="fact" href="#week" style="{cv('wed')};text-decoration:none">{ico('calendar')}<strong>3×</strong><span>sessions a week</span></a>
    <a class="fact" href="people.html#facilitators" style="{cv('fri')};text-decoration:none">{ico('chat')}<strong>1</strong><span>bilingual peer leader</span></a>
    <a class="fact" href="people.html#buddies" style="{cv('bud')};text-decoration:none">{ico('phone')}<strong>1:1</strong><span>senior buddy each</span></a>
    <a class="fact" href="people.html#spaces" style="{cv('plum')};text-decoration:none">{ico('home')}<strong>Home</strong><span>familiar food, music, décor</span></a>
  </div>
</div></section>

<section id="week" class="band"><div class="wrap">
  <div class="center"><span class="kicker" style="color:var(--ink);background:#fff">{ico('calendar')} The weekly rhythm</span><h2>A week in the program</h2>
  <p class="sub">Each session tackles a different barrier. Buddy calls fill the days in between so no one slips back into isolation.</p></div>
  {calendar}
  <div class="cal-legend"><span><i style="--c:var(--mon)"></i>English</span><span><i style="--c:var(--wed)"></i>Digital skills</span><span><i style="--c:var(--fri)"></i>Culture &amp; belonging</span><span><i style="--c:var(--bud)"></i>Buddy call</span><span class="small">Sample times</span></div>
</div></section>

<section><div class="wrap">
  <div class="center"><span class="kicker" style="color:var(--ink);background:var(--sand)">Our theory of change</span><h2>If this, then that</h2></div>
  <div style="margin-top:26px">{TOC}</div>
  <p class="center small muted" style="margin-top:16px">Tackling language, digital exclusion and cultural dislocation together rebuilds a broken “social convoy”. <a href="why.html#theory">Read more</a></p>
</div></section>

<section class="band"><div class="wrap">
  <div class="center"><span class="kicker" style="{kick('mon')}">{ico('sparkle')} Technology</span><h2>AI that helps, people who lead</h2></div>
  <div class="grid g3" style="margin-top:22px">
    <div class="tile reveal" style="--c:var(--bud)"><span class="icon-bub" style="{cv('bud')}">{ico('target')}</span><h3>Matches groups</h3><p>Sorts sign-ups by language, suburb and interests. A person checks every match.</p></div>
    <div class="tile reveal" style="--c:var(--mon)"><span class="icon-bub" style="{cv('mon')}">{ico('mic')}</span><h3>Practises English</h3><p>A patient voice partner for speaking practice, without the pressure.</p></div>
    <div class="tile reveal" style="--c:var(--fri)"><span class="icon-bub" style="{cv('fri')}">{ico('sparkle')}</span><h3>Co-pilots planning</h3><p>Helps facilitators sharpen their own session ideas.</p></div>
  </div>
  <p class="center" style="margin-top:22px"><a href="ai.html" style="color:var(--mon)">How and where we use AI →</a></p>
</div></section>
''')


# ================= WHY =================
page("why.html", "Why it matters",
"Why social isolation and loneliness affect older immigrant adults in Australia, and how Back to Your Roots breaks the cycle.",
theme="theme-plum", eyebrow="The problem",
lede="Social connection is central to health. For older migrants, four things make it hard to rebuild.",
tldr=[("users", "Who", "Older migrants face a “double jeopardy”: age and minority status."),
      ("pulse", "Why it matters", "Loneliness is linked to stroke, heart disease, cognitive decline and depression."),
      ("cycle", "The trap", "Four barriers feed each other in a vicious cycle.")],
body=f'''
<section><div class="wrap">
  <h2>What isolation costs</h2>
  <div class="facts reveal" style="margin-top:18px">
    <div class="fact" style="{cv('plum')}">{ico('heart')}<strong>Heart</strong><span>stroke &amp; cardiovascular disease</span></div>
    <div class="fact" style="{cv('plum')}">{ico('sparkle')}<strong>Mind</strong><span>cognitive decline</span></div>
    <div class="fact" style="{cv('plum')}">{ico('moon')}<strong>Mood</strong><span>depression</span></div>
    <div class="fact" style="{cv('plum')}">{ico('target')}<strong>Cost</strong><span>more GP visits &amp; hospital care</span></div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <h2>The 4 barriers</h2>
  <p class="sub">Each one makes the others worse.</p>
  {cycle()}
  <p class="sub" style="margin-top:28px">The program can’t erase ageism or migration stress, but it <b>lowers several barriers at once</b> and breaks the cycle before health declines further.</p>
</div></section>

<section id="theory"><div class="wrap">
  <h2>The causal map</h2>
  <p class="sub">Green = what the program does. Dashed = forces outside its reach.</p>
  <div class="map reveal" role="img" aria-label="Causal map from language and digital gaps through low belonging, perceived barriers and isolation to poorer health and higher costs. Program parts reduce each link; migration and ageism feed the chain.">
    <div class="col-title">Program</div><div class="col-title hide-sm">The chain</div><div class="col-title hide-sm">Outside forces</div>
    <div class="node prog"><b>AI English practice + tech class</b><span>speaking practice, using the web</span></div>
    <div class="node"><b>Language &amp; digital gaps</b><span>limited English, online access</span></div>
    <div class="node ext"><b>Migration</b><span>acculturation stress, racism, low trust</span></div>
    <div class="node prog"><b>Peer-led cultural sessions</b><span>same-culture groups, bilingual leaders, familiar food &amp; music</span></div>
    <div class="node"><b>Low sense of belonging</b><span>homesickness, dislocation</span></div>
    <div class="empty"></div>
    <div class="empty"></div>
    <div class="node"><b>Perceived barriers</b><span>stigma, internalised ageism</span></div>
    <div class="node ext"><b>Ageism</b><span>stereotypes, age-biased care</span></div>
    <div class="node prog"><b>Senior buddy calls</b><span>contact between sessions</span></div>
    <div class="node"><b>Withdrawal ↻ Isolation &amp; loneliness</b><span>the vicious cycle</span></div>
    <div class="empty"></div>
    <div class="empty"></div>
    <div class="node"><b>Poorer health</b><span>stroke, CVD, cognitive decline</span></div>
    <div class="empty"></div>
    <div class="empty"></div>
    <div class="node"><b>More healthcare use &amp; cost</b><span>hospital and care-home admissions</span></div>
    <div class="empty"></div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <h2>Theory of change</h2>
  <div style="margin-top:20px">{TOC}</div>
</div></section>

<section><div class="wrap small muted">
  <h3>Sources</h3>
  <p>Asante &amp; Tuffour, 2022 · Engel &amp; Mihalopoulos, 2024 · FECCA, 2015 · Joshi et al., 2024 · Ogrin et al., 2021 · World Health Organization, 2021</p>
</div></section>
''')


# ================= MONDAY =================
page("monday.html", "English Circle",
"Monday English Circle: low-pressure English practice with a sample meeting layout and exercises.",
theme="theme-mon", eyebrow=f"{ico('calendar')} Mondays · 10:00–12:00",
lede="Practise English with people who speak your language. Confidence first, grammar second.",
tldr=[("chat", "What", "Low-pressure speaking practice"), ("users", "With", "Your group + a bilingual facilitator"),
      ("target", "Goal", "Feel ready to talk to a GP, pharmacist or neighbour")],
body=f'''
<section><div class="wrap">
  <h2>Circle rules</h2>
  <div class="grid g4" style="margin-top:16px">
    <div class="tile reveal"><span class="em">🗣️</span><h3>Home language OK</h3><p>Switch any time you’re stuck.</p></div>
    <div class="tile reveal"><span class="em">🤝</span><h3>No public correcting</h3><p>The facilitator just models the phrase.</p></div>
    <div class="tile reveal"><span class="em">✋</span><h3>Everyone speaks once</h3><p>But no one is forced.</p></div>
    <div class="tile reveal"><span class="em">😄</span><h3>Mistakes welcome</h3><p>Laughing at them is encouraged.</p></div>
  </div>
</div></section>

<section class="band"><div class="wrap grid g2" style="align-items:start">
  <div><h2>A sample Monday</h2><p class="sub">Two hours, start to finish.</p></div>
  <ol class="timeline reveal">
    <li><span class="time">10:00</span><div><h3>Tea &amp; greetings</h3><p>Familiar music, then “How was your weekend?” in English.</p></div></li>
    <li><span class="time">10:15</span><div><h3>Phrase of the week</h3><p>e.g. “Could you say that again, please?”</p></div></li>
    <li><span class="time">10:30</span><div><h3>Pair role-play</h3><p>Pick a scenario card. Once with a script, once without.</p></div></li>
    <li><span class="time">11:00</span><div><h3>AI practice stations</h3><p>Rehearse the same scenario at your own pace.</p></div></li>
    <li><span class="time">11:20</span><div><h3>Tea break</h3><p>Snacks from home, chat in any language.</p></div></li>
    <li><span class="time">11:35</span><div><h3>Circle share</h3><p>Volunteers perform; everyone names one win.</p></div></li>
    <li><span class="time">11:50</span><div><h3>Take-home card</h3><p>Phrase card to keep. Your buddy practises it with you on Tuesday.</p></div></li>
  </ol>
</div></section>

<section><div class="wrap">
  <h2>Exercise menu</h2>
  <div class="grid g3" style="margin-top:16px">
    <div class="tile reveal"><span class="em">🃏</span><h3>Scenario cards</h3><p>Chemist, bus, GP desk, neighbour. Key phrases on the back in both languages.</p></div>
    <div class="tile reveal"><span class="em">🔁</span><h3>Say it two ways</h3><p>Formal vs casual: “I’d like an appointment” / “Can I book in?”</p></div>
    <div class="tile reveal"><span class="em">🖼️</span><h3>Picture talk</h3><p>Describe a photo from home. Personal pictures get people talking.</p></div>
    <div class="tile reveal"><span class="em">☎️</span><h3>Phone rehearsal</h3><p>Sit back to back and practise booking an appointment.</p></div>
    <div class="tile reveal"><span class="em">📖</span><h3>Story swap</h3><p>Tell a memory; your partner retells it to the group.</p></div>
    <div class="tile reveal"><span class="em">🎯</span><h3>Listening bingo</h3><p>Mark words you hear in a short dialogue.</p></div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="callout reveal">{ico('mic')}<div><h3>The AI practice partner</h3><p>A voice tutor that rehearses scenarios and switches to your language when you’re stuck. It’s for practice, not friendship. <a href="ai.html#practice">More →</a></p></div></div>
</div></section>
''')


# ================= WEDNESDAY =================
WEEKS = [("📱", "Device basics", "Text size, volume, Wi-Fi"), ("🛡️", "Search safely", "Spot scams, protect details"),
         ("✉️", "Email &amp; messages", "Send a message with a photo"), ("🏛️", "Government services", "Sign in, find a letter"),
         ("🩺", "Health online", "Find health info and a clinic"), ("💻", "Telehealth", "Book and join a video consult"),
         ("👨‍👩‍👧", "Call family", "Video call relatives overseas"), ("🚌", "Getting around", "Plan a trip on public transport")]
weeks_html = "".join(f'<div class="week reveal"><span class="em">{e}</span><div class="wk">WEEK {i+1}</div><h3>{h}</h3><p>{t}</p></div>' for i, (e, h, t) in enumerate(WEEKS))

page("wednesday.html", "Digital Doorways",
"Wednesday Digital Doorways: hands-on digital skills, with a sample 8-week curriculum and session layout.",
theme="theme-wed", eyebrow=f"{ico('calendar')} Wednesdays · 10:00–12:00",
lede="Services moved online. We help people follow them there.",
tldr=[("laptop", "What", "Hands-on help with phones, tablets and the web"), ("lock", "Why", "Many services are now online-first"),
      ("check", "Goal", "Book a telehealth visit or use a government site alone")],
body=f'''
<section><div class="wrap">
  <h2>How we teach</h2>
  <div class="pills reveal" style="margin-top:14px">
    <span class="pill">📲 Your own device</span><span class="pill">🖨️ Step cards in both languages</span>
    <span class="pill">🙋 1 helper per 4–5 people</span><span class="pill">🔁 Repeat until it’s easy</span>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <h2>8-week curriculum</h2><p class="sub">A sample term. One skill a week.</p>
  <div class="weeks">{weeks_html}</div>
</div></section>

<section><div class="wrap grid g2" style="align-items:start">
  <div><h2>A sample Wednesday</h2><p class="sub">Show, try, take home.</p></div>
  <ol class="timeline reveal">
    <li><span class="time">10:00</span><div><h3>Tea &amp; “tech troubles”</h3><p>Share what confused you this week.</p></div></li>
    <li><span class="time">10:15</span><div><h3>Recap</h3><p>A participant repeats last week’s skill on the big screen.</p></div></li>
    <li><span class="time">10:30</span><div><h3>Live demo</h3><p>New skill, step by step, in both languages.</p></div></li>
    <li><span class="time">10:50</span><div><h3>Hands-on mission</h3><p>e.g. “Book a practice telehealth slot.”</p></div></li>
    <li><span class="time">11:30</span><div><h3>Tea break</h3><p>Help each other out.</p></div></li>
    <li><span class="time">11:45</span><div><h3>Take-home card</h3><p>Your buddy checks how it went on Thursday.</p></div></li>
  </ol>
</div></section>

<section><div class="wrap">
  <div class="callout reveal">{ico('globe')}<div><h3>More than services</h3><p>Video calls reconnect people with family overseas, and <a href="monday.html">Monday’s English practice</a> makes online forms less scary.</p></div></div>
</div></section>
''')


# ================= FRIDAY =================
page("friday.html", "Back to Your Roots Fridays",
"Friday Back to Your Roots sessions: cultural activities, and how facilitators plan each session with an AI co-pilot.",
theme="theme-fri", eyebrow=f"{ico('calendar')} Fridays · 10:00–12:30",
lede="Cook, craft, tell stories and watch films from home, with people who understand them.",
tldr=[("home", "What", "Cultural activities from participants’ own traditions"), ("users", "Who leads", "Participants, wherever possible"),
      ("heart", "Goal", "Shared tradition sparks new friendships")],
body=f'''
<section><div class="wrap">
  <h2>Activity ideas</h2>
  <div class="grid g4" style="margin-top:16px">
    <div class="tile reveal"><span class="em">🍲</span><h3>Cooking</h3><p>Festival dishes, family recipes, spice tastings</p></div>
    <div class="tile reveal"><span class="em">🧵</span><h3>Crafting</h3><p>Embroidery, calligraphy, pottery, decorations</p></div>
    <div class="tile reveal"><span class="em">📜</span><h3>Storytelling</h3><p>“My village”, wedding stories, proverbs</p></div>
    <div class="tile reveal"><span class="em">🎬</span><h3>Film</h3><p>Classic films from home + a chat after</p></div>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <h2>How a Friday plan gets made</h2>
  <p class="sub">The facilitator’s ideas come first. The AI co-pilot pokes holes in them: a quality amplifier, not a decision-maker.</p>
  <ol class="steps">
    <li class="reveal"><span class="when">Week before</span><h3>Listen</h3><span class="who human">Facilitator</span><p>Note festivals, missed dishes and songs that come up on Mon/Wed and in buddy calls.</p></li>
    <li class="reveal"><span class="when">Monday</span><h3>Draft it yourself</h3><span class="who human">Facilitator</span><p>Goal, activity, who could lead, materials. No AI yet.</p></li>
    <li class="reveal"><span class="when">Mon–Tue</span><h3>Ask AI to push back</h3><span class="who ai">AI co-pilot</span>
      <div class="prompt">Who might feel left out of this?</div><div class="prompt">How does this work with limited mobility?</div></li>
    <li class="reveal"><span class="when">Tue–Wed</span><h3>Build materials</h3><span class="who ai">AI drafts</span><span class="who human">Facilitator checks</span><p>Handout, shopping list, bilingual word list.</p></li>
    <li class="reveal"><span class="when">Wednesday</span><h3>Culture check</h3><span class="who human">Participants</span><p>Run it past 1–2 participants. They often know the real recipe.</p></li>
    <li class="reveal"><span class="when">Friday</span><h3>Run it</h3><span class="who human">Facilitator</span><p>Participants lead; the facilitator holds the space.</p></li>
    <li class="reveal"><span class="when">After</span><h3>Reflect</h3><span class="who human">Facilitator</span><p>3 notes: what worked, who connected, what’s next. Share with buddies.</p></li>
  </ol>
</div></section>

<section><div class="wrap">
  <h2>Example: the Friday before Eid</h2>
  <div class="grid g2" style="margin-top:16px;align-items:start">
    <div class="card reveal">
      <div class="pills" style="margin-bottom:14px"><span class="pill">Syrian Arabic group</span><span class="pill">🍪 Baking</span></div>
      <h3>Ma’amoul (date &amp; walnut cookies)</h3>
      <p><b>Led by</b> two participants sharing family recipes</p>
      <p><b>Take home</b> a box for a neighbour + the recipe in Arabic &amp; English</p>
    </div>
    <ol class="timeline reveal">
      <li><span class="time">10:00</span><div><h3>Welcome</h3><p>Eid songs and coffee.</p></div></li>
      <li><span class="time">10:20</span><div><h3>Demo</h3><p>Participant leads show the dough.</p></div></li>
      <li><span class="time">10:40</span><div><h3>Bake together</h3><p>Mixed tables: new + regular members.</p></div></li>
      <li><span class="time">11:30</span><div><h3>Taste &amp; tell</h3><p>“My favourite Eid” story circle.</p></div></li>
      <li><span class="time">12:00</span><div><h3>Wrap up</h3><p>Pack boxes, plan holiday visits.</p></div></li>
    </ol>
  </div>
</div></section>
''')


# ================= PEOPLE =================
page("people.html", "People & places",
"The cohorts, bilingual peer facilitators, senior buddies and community spaces behind Back to Your Roots.",
theme="theme-bud", eyebrow="Who and where",
lede="Real relationships, in a space that feels like home.",
tldr=[("users", "Cohorts", "12–20 people, same language &amp; culture"), ("chat", "Facilitators", "Bilingual peers who lead each group"),
      ("phone", "Buddies", "Volunteers who call between sessions")],
body=f'''
<section id="cohorts"><div class="wrap grid g2" style="align-items:center">
  <div class="reveal"><span class="kicker">{ico('users')} Cohorts</span><h2>Grouped by what you share</h2>
    <p class="sub" style="margin-bottom:14px">Nobody has to struggle to be understood.</p>
    <div class="pills"><span class="pill">🗣️ Language</span><span class="pill">💬 Dialect</span><span class="pill">📍 Suburb</span><span class="pill">🚌 Transport</span><span class="pill">🎨 Interests</span></div>
    <p class="small muted" style="margin-top:14px">An <a href="ai.html#matching">AI tool</a> suggests groups; a person checks every match.</p></div>
  <div class="facts reveal">
    <div class="fact">{ico('users')}<strong>12–20</strong><span>per group</span></div>
    <div class="fact">{ico('calendar')}<strong>3×</strong><span>a week</span></div>
  </div>
</div></section>

<section id="facilitators" class="band"><div class="wrap grid g2" style="align-items:center">
  <div class="reveal"><span class="kicker" style="{kick('fri')}">{ico('chat')} Facilitators</span><h2>Bilingual peer leaders</h2>
    <p class="sub">A peer, not a teacher. They know home, and they know arriving somewhere new.</p></div>
  <ul class="origin-points reveal">
    <li><span class="icon-bub" style="{cv('mon')}">{ico('calendar')}</span><div><b>Lead all 3 sessions</b><p>Mon, Wed and Fri</p></div></li>
    <li><span class="icon-bub" style="{cv('fri')}">{ico('sparkle')}</span><div><b>Plan Fridays</b><p>Using the <a href="friday.html">planning workflow</a></p></div></li>
    <li><span class="icon-bub" style="{cv('bud')}">{ico('phone')}</span><div><b>Notice who’s missing</b><p>And tell their buddy</p></div></li>
  </ul>
</div></section>

<section id="buddies"><div class="wrap">
  <span class="kicker">{ico('phone')} Senior buddies</span><h2>A familiar voice between sessions</h2>
  <p class="sub">Every participant gets a volunteer buddy who calls between sessions (in our sample week: Tuesday, Thursday and Sunday).</p>
  <h3 style="margin-bottom:12px">A 15-minute buddy call</h3>
  <div class="flow reveal">
    <div><b>Check in</b><span>“How are you?”</span></div>
    <div><b>Follow up</b><span>“Did the booking work?”</span></div>
    <div><b>Practise</b><span>This week’s phrase</span></div>
    <div><b>Look ahead</b><span>“Coming Friday?”</span></div>
    <div><b>Flag worries</b><span>Tell the facilitator</span></div>
  </div>
  <p class="small muted" style="margin-top:14px">See where calls fall in <a href="index.html#week">the weekly calendar</a>.</p>
</div></section>

<section id="spaces" class="band"><div class="wrap">
  <span class="kicker" style="{kick('plum')}">{ico('home')} Spaces</span><h2>A glimpse of home</h2>
  <p class="sub">Local community centres, set up to feel familiar so people relax and open up.</p>
  <div class="grid g3">
    <div class="tile reveal" style="--c:var(--plum)"><span class="em">🖼️</span><h3>Nostalgic décor</h3><p>Photos, textiles, objects from home</p></div>
    <div class="tile reveal" style="--c:var(--plum)"><span class="em">🎶</span><h3>Familiar music</h3><p>Playing as people arrive</p></div>
    <div class="tile reveal" style="--c:var(--plum)"><span class="em">🫖</span><h3>Traditional food</h3><p>Tea and snacks that taste like home</p></div>
  </div>
</div></section>
''')


# ================= AI =================
def tool(id_, key, icon, n, name, what, yes, no, used):
    return f'''<div class="card reveal" id="{id_}" style="border-top:5px solid var(--{key})">
  <span class="icon-bub" style="{cv(key)}">{ico(icon)}</span>
  <span class="pill" style="{cv(key)}">Tool {n}</span>
  <h2 style="font-size:1.6rem;margin-top:8px">{name}</h2>
  <p class="muted">{what}</p>
  <div class="dd"><div class="yes"><b>✓ Does</b>{yes}</div><div class="no"><b>✕ Doesn’t</b>{no}</div></div>
  <p class="small" style="margin-top:12px">Used in: {used}</p>
</div>'''

page("ai.html", "Our use of AI",
"The three narrow ways Back to Your Roots uses AI, with people in charge.",
theme="theme-mon", eyebrow=f"{ico('sparkle')} Technology with guardrails",
lede="Three narrow jobs. People make the decisions.",
tldr=[("target", "Match", "Sorts sign-ups into groups"), ("mic", "Practise", "Low-pressure speaking partner"), ("sparkle", "Plan", "Pushes back on facilitators’ ideas")],
body=f'''
<section><div class="wrap grid g3">
  {tool("matching", "bud", "target", 1, "Cohort matcher", "Groups people by language, dialect, suburb, transport and interests.", "Speed up a slow manual job", "Place anyone without a human check", '<a href="people.html#cohorts">Cohorts</a>')}
  {tool("practice", "mon", "mic", 2, "English practice partner", "A voice tutor that rehearses real scenarios and can switch languages.", "Lower speaking anxiety", "Replace people or become a friend", '<a href="monday.html">Mondays</a>')}
  {tool("copilot", "fri", "sparkle", 3, "Facilitator co-pilot", "Helps draft plans and handouts, adding “productive friction”.", "Sharpen human ideas", "Come up with the plan itself", '<a href="friday.html">Fridays</a>')}
</div></section>

<section><div class="wrap">
  <div class="callout reveal" style="background:var(--ink)">{ico('heart')}<div><h3>The principle</h3><p>AI handles the tedious parts so people have more time for each other.</p></div></div>
</div></section>
''')

print("built", len(NAV), "pages")
