import json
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
  {add_vines(nutshell(tldr)) if tldr else ""}
</div></header>'''
    body = add_vines(body)
    full_title = "Back to Your Roots" if home else f"{title} · Back to Your Roots"
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<script>document.documentElement.classList.add('js')</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Great+Vibes&family=Jost:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css?v=40">
</head>
<body class="{theme}">
{GLOBAL_DEFS}{EDGE_DEFS}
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
{EDGE_JS}</body>
</html>
'''
    with open(os.path.join(OUT, fname), "w") as f:
        f.write(html)


# ---------- Roots SVG ----------
FLAGS = [("cn", "China", 60, 190), ("in", "India", 175, 290), ("gb", "UK", 290, 215),
         ("ph", "Philippines", 400, 320), ("sy", "Syria", 500, 245), ("vn", "Vietnam", 600, 320),
         ("it", "Italy", 710, 215), ("nz", "New Zealand", 825, 290), ("za", "South Africa", 940, 190)]
R = 27

def bez(p0, p1, p2, p3, t):
    u = 1 - t
    x = u**3*p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0]
    y = u**3*p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]
    dx = 3*u*u*(p1[0]-p0[0]) + 6*u*t*(p2[0]-p1[0]) + 3*t*t*(p3[0]-p2[0])
    dy = 3*u*u*(p1[1]-p0[1]) + 6*u*t*(p2[1]-p1[1]) + 3*t*t*(p3[1]-p2[1])
    return x, y, dx, dy

def ribbon(p0, p1, p2, p3, w0, w1, n=30):
    """Filled, tapering root segment along a cubic bezier."""
    L, Rt = [], []
    for k in range(n + 1):
        t = k / n
        x, y, dx, dy = bez(p0, p1, p2, p3, t)
        m = math.hypot(dx, dy) or 1
        nx, ny = -dy / m, dx / m
        w = (w0 + (w1 - w0) * t ** .8) / 2
        L.append((x + nx * w, y + ny * w)); Rt.append((x - nx * w, y - ny * w))
    pts = L + Rt[::-1]
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"
    return (f'<path d="{d}"/><circle cx="{p0[0]:.1f}" cy="{p0[1]:.1f}" r="{w0/2:.1f}"/>'
            f'<circle cx="{p3[0]:.1f}" cy="{p3[1]:.1f}" r="{w1/2:.1f}"/>')

def leaf(x, y, ang, s, fill):
    return (f'<path transform="translate({x} {y}) rotate({ang}) scale({s})" fill="{fill}" '
            f'd="M0 0 C8 -11 26 -13 38 -3 C26 5 10 6 0 0Z"/>')

def sprout(x, h, lean, delay, big=True):
    tx, ty = x + lean, -h
    stem = f'<path d="M{x} 4 Q{x + lean * .2} {-h * .55} {tx} {ty}" fill="none" stroke="#6d8550" stroke-width="{3.2 if big else 2.4}" stroke-linecap="round"/>'
    lv = [leaf(tx, ty, -40, 1.05 if big else .75, "#7f9a5c"), leaf(tx, ty, -140 + 180, 1 if big else .7, "#6a8a4a")]
    lv[1] = f'<path transform="translate({tx} {ty}) rotate(-150) scale({1 if big else .7}) scale(1 -1)" fill="#93ab72" d="M0 0 C8 -11 26 -13 38 -3 C26 5 10 6 0 0Z"/>'
    if big:
        mx, my = x + lean * .35, -h * .5
        lv.append(leaf(mx, my, 20, .7, "#6a8a4a"))
    return (f'<g class="sprout" style="--d:{delay:.2f}s"><g class="sway" style="--sd:{3 + (x % 7) * .3:.1f}s">'
            + stem + "".join(lv) + '</g></g>')

def roots_svg():
    tips = {c: (ex, ey - R) for c, _, ex, ey in FLAGS}
    T0, T1 = (500, 8), (500, 70)
    A, B, C = (360, 126), (500, 168), (640, 126)
    segs = [ribbon(T0, (500, 20), (500, 50), T1, 34, 22),
            ribbon(T1, (495, 100), (420, 108), A, 18, 11),
            ribbon(T1, (502, 100), (498, 135), B, 18, 12),
            ribbon(T1, (505, 100), (580, 108), C, 18, 11)]
    groups = {"cn": A, "in": A, "gb": A, "ph": B, "sy": B, "vn": B, "it": C, "nz": C, "za": C}
    fine = []
    for i, (code, name, ex, ey) in enumerate(FLAGS):
        P, Q = groups[code], tips[code]
        c1 = (P[0] + (Q[0] - P[0]) * .45, P[1] + (Q[1] - P[1]) * .18)
        c2 = (Q[0], Q[1] - (Q[1] - P[1]) * .55)
        segs.append(ribbon(P, c1, c2, Q, 10, 5))
        if i % 2 == 0:  # a few tapering side-roots
            x, y, dx, dy = bez(P, c1, c2, Q, .5)
            m = math.hypot(dx, dy) or 1
            side = -1 if ex < 500 else 1
            if code == "sy": side = 1
            nx, ny = dx / m, dy / m
            ex2, ey2 = x + side * 34 + nx * 18, y + 40
            fine.append(ribbon((x, y), (x + side * 8, y + 14), (ex2 - side * 6, ey2 - 12), (ex2, ey2), 4.5, .6))
    # flags pop in as the growing clip reaches them (clip grows 0 -> 480 over 2.2s from t=0.2s)
    defs = ['<linearGradient id="rootg" x1="0" y1="-10" x2="0" y2="330" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#5c3a22"/><stop offset="1" stop-color="#8c623f"/></linearGradient>',
            '<clipPath id="grow"><rect x="-50" y="-20" width="1100" height="0"><animate attributeName="height" from="0" to="480" begin="0.2s" dur="2.2s" fill="freeze"/></rect></clipPath>']
    flags = []
    for code, name, ex, ey in FLAGS:
        d = .2 + 2.2 * (ey - R + 20) / 480
        defs.append(f'<clipPath id="f{code}"><circle cx="{ex}" cy="{ey}" r="{R}"/></clipPath>')
        flags.append(f'''<g class="flag-wrap" style="--d:{d:.2f}s"><g class="flag" style="--sd:{3.2 + (ex % 5) * .35:.2f}s;--sdel:-{(ex % 3) * .9:.1f}s"><title>{name}</title>
  <image href="https://flagcdn.com/{code}.svg" x="{ex-R*1.6:.0f}" y="{ey-R}" width="{R*3.2:.0f}" height="{R*2}" preserveAspectRatio="xMidYMid slice" clip-path="url(#f{code})"/>
  <circle class="flag-ring" cx="{ex}" cy="{ey}" r="{R-2}"/><circle class="flag-edge" cx="{ex}" cy="{ey}" r="{R+1}"/></g></g>''')
    soil = '<path class="soil" d="M120 8 Q500 -8 880 8 L880 14 Q500 28 120 14Z"/>'
    stem_g, foliage, vdefs = ground_vine_svg()
    defs += vdefs
    title = ('<text class="t-pre t-one" x="500" y="-30" text-anchor="middle"><tspan class="c-ph">Back</tspan> <tspan class="c-vn">to</tspan> '
             '<tspan class="c-za">Your</tspan> <tspan class="c-rt">Roots</tspan></text>')
    return (f'<svg class="hero-svg roots-svg" viewBox="0 -175 1000 525" role="img" aria-label="Back to Your Roots: a ground-level ivy vine runs beneath the title; below, roots grow down to the flags of '
            + ", ".join(f[1] for f in FLAGS) + f'"><defs>{"".join(defs)}</defs>'
            + f'<g fill="url(#rootg)" clip-path="url(#grow)">{"".join(segs)}{"".join(fine)}</g>{stem_g}{foliage}{title}{"".join(flags)}</svg>')


def path_samples(beziers, n=26):
    pts = []
    for bi, (p0, p1, p2, p3) in enumerate(beziers):
        for k in range(n + (1 if bi == len(beziers) - 1 else 0)):
            pts.append(bez(p0, p1, p2, p3, k / n))
    return pts

def multi_ribbon(beziers, w0, w1):
    pts = path_samples(beziers)
    N = len(pts) - 1
    L, Rt = [], []
    for i, (x, y, dx, dy) in enumerate(pts):
        m = math.hypot(dx, dy) or 1
        nx, ny = -dy / m, dx / m
        w = (w0 + (w1 - w0) * (i / N) ** .7) / 2
        L.append((x + nx * w, y + ny * w)); Rt.append((x - nx * w, y - ny * w))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in L + Rt[::-1]) + "Z"
    end = pts[-1]
    return f'<path d="{d}"/><circle cx="{end[0]:.1f}" cy="{end[1]:.1f}" r="{w1/2:.1f}"/>', pts

def centerline(beziers):
    p = beziers[0][0]
    return f"M{p[0]} {p[1]} " + " ".join(f"C{a[0]} {a[1]} {b[0]} {b[1]} {c[0]} {c[1]}" for _, a, b, c in beziers)

LEAF_D = "M0 0 C6 -9 22 -11 34 -2 C22 6 8 7 0 0Z"
LEAF_G = ["#6f8a52", "#86a065", "#5b7743", "#97ad74"]

def leaf_at(x, y, ang, s, k, delay):
    col = LEAF_G[k % len(LEAF_G)]
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.0f}) scale({s:.2f})">'
            f'<g class="leaf" style="--d:{delay:.2f}s;--fd:{2.6 + (k % 5) * .4:.1f}s">'
            f'<path d="{LEAF_D}" fill="{col}"/><path d="M3 0 Q16 -2 30 -2" stroke="#4d6638" stroke-width=".9" fill="none" opacity=".55"/></g></g>')

def leaves_along(pts, start, step, scale, k0, t0, t1, center=(500, -190), alt_every=3, inner_scale=.7, spread=55):
    out, k = [], k0
    N = len(pts) - 1
    f = start
    while f <= 1.0001:
        i = min(N, int(f * N))
        x, y, dx, dy = pts[i]
        a = math.degrees(math.atan2(dy, dx))
        nx, ny = -dy, dx
        outward = 1 if (nx * (x - center[0]) + ny * (y - center[1])) > 0 else -1
        side = outward if (k % alt_every) else -outward
        s = scale * (1 if side == outward else inner_scale) * (.85 + .3 * ((k * 37) % 10) / 10)
        ang = a + (-spread if side > 0 else spread) * (1 if True else 1)
        ang = a + 90 * side - (35 * side)  # lean the leaf forward along the branch
        out.append(leaf_at(x, y, ang, s, k, t0 + (t1 - t0) * f))
        k += 1; f += step
    return out, k

def catmull(points):
    """Catmull-Rom through points -> list of cubic beziers."""
    bz = []
    P = [points[0]] + points + [points[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        bz.append((p1, c1, c2, p2))
    return bz

def strip(pts, w_of, i0, i1):
    L, Rt = [], []
    for i in range(i0, i1 + 1):
        x, y, dx, dy = pts[i]
        m = math.hypot(dx, dy) or 1
        nx, ny = -dy / m, dx / m
        w = w_of(i) / 2
        L.append((x + nx * w, y + ny * w)); Rt.append((x - nx * w, y - ny * w))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in L + Rt[::-1]) + "Z"
    return f'<path d="{d}"/>'

IVY = ("M0 0 C-6 2 -14 1 -20 -6 C-16 -9 -13 -11 -12 -13 C-15 -17 -17 -21 -17 -25 "
       "C-12 -24 -9 -24 -7 -25 C-6 -31 -3 -36 0 -41 C3 -36 6 -31 7 -25 "
       "C9 -24 12 -24 17 -25 C17 -21 15 -17 12 -13 C13 -11 16 -9 20 -6 C14 1 6 2 0 0Z")
VEINS = "M0 -1 Q-.5 -20 0 -37 M0 -2 Q-9 -3 -16 -7 M0 -2 Q9 -3 16 -7 M0 -4 Q-8 -12 -14 -22 M0 -4 Q8 -12 14 -22"

GLOBAL_DEFS = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
  '<linearGradient id="ivyA" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#86a564"/><stop offset=".5" stop-color="#4c6b36"/><stop offset="1" stop-color="#2f4a24"/></linearGradient>'
  '<linearGradient id="ivyB" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9cb878"/><stop offset=".55" stop-color="#5e7d42"/><stop offset="1" stop-color="#3a5a2c"/></linearGradient>'
  '<linearGradient id="ivyC" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#2b4420"/><stop offset=".5" stop-color="#456437"/><stop offset="1" stop-color="#7a9858"/></linearGradient>'
  '<radialGradient id="sheen" cx=".35" cy=".3" r=".6"><stop offset="0" stop-color="#fff" stop-opacity=".38"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
  '<linearGradient id="stemc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5b4a2e"/><stop offset=".5" stop-color="#55623a"/><stop offset="1" stop-color="#5b4a2e"/></linearGradient>'
  '</defs></svg>')

def ivy(x, y, ang, s, k, delay, cls="leaf"):
    g = ("ivyA", "ivyB", "ivyC")[k % 3]
    flip = -1 if (k // 2) % 2 else 1
    sy = .88 + ((k * 7) % 5) * .05
    anim = f' style="--d:{delay:.2f}s;--fd:{2.8 + (k % 5) * .45:.1f}s"' if cls == "leaf" else f' style="--fd:{3 + (k % 5) * .5:.1f}s"'
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.0f}) scale({s * flip:.2f} {s * sy:.2f})">'
            f'<g class="{cls}"{anim}>'
            f'<path d="M0 7 Q.5 3 0 0" stroke="#4f5b30" stroke-width="1.6" fill="none"/>'
            f'<path d="{IVY}" fill="url(#{g})" stroke="#2d4321" stroke-width=".7" stroke-linejoin="round"/>'
            f'<path d="{IVY}" fill="url(#sheen)"/>'
            f'<path d="{VEINS}" stroke="#e6edd2" stroke-width=".75" fill="none" opacity=".5" stroke-linecap="round"/></g></g>')

_CORNER = None
def corner_vine():
    """Ivy creeping around a rounded top-right corner (rotate 180deg for bottom-left)."""
    global _CORNER
    if _CORNER: return _CORNER
    S, o, Rr = 190, 14, 22
    cx, cy = S - o - Rr, o + Rr
    K = [(8, o + 1), (46, o - 1.5), (88, o + 1.2), (cx - 12, o - .5), (cx, o)]
    K += [(cx + Rr * math.cos(a), cy - Rr * math.sin(a)) for a in (math.radians(60), math.radians(30))]
    K += [(S - o, cy), (S - o + .5, cy + 12), (S - o - 1.5, cy + 50), (S - o + 1.2, cy + 92), (S - o, S - 6)]
    bz = catmull(K); n = 14
    pts = path_samples(bz, n); N = len(pts) - 1
    stem = strip(pts, lambda i: 4.6 - 3 * abs(i - N / 2) / (N / 2), 0, N)
    leaves, k = [], 0
    for idx in range(3, N - 2, 8):
        x, y, dx, dy = pts[idx]
        a = math.degrees(math.atan2(dy, dx))
        side = 1 if k % 2 else -1
        leaves.append(ivy(x, y, a + 90 + side * 60 + (180 if side < 0 else 0), .5 + (k % 3) * .07, k, 0, cls="leaf-s")); k += 1
    end = pts[N]
    leaves.append(ivy(end[0], end[1], 170, .55, k, 0, cls="leaf-s"))
    start = pts[0]
    leaves.append(ivy(start[0], start[1], -100, .55, k + 1, 0, cls="leaf-s"))
    _CORNER = (f'<svg class="corner-vine" viewBox="0 0 {S} {S}" aria-hidden="true"><g fill="url(#stemc)">{stem}</g>{"".join(leaves)}</svg>')
    return _CORNER

EDGE_DEFS = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
             + "".join(f'<g id="ev{k}">{ivy(0, 0, 0, 1, k, 0, cls="leaf-s")}</g>' for k in range(6)) + '</defs></svg>')
EDGE_JS = """<script>(function(){
  var NS='http://www.w3.org/2000/svg';
  function draw(v){
    var box=v.parentElement, w=box.offsetWidth, h=box.offsetHeight, svg=v.querySelector('svg'), M=24;
    if(!w||!h) return;
    svg.setAttribute('viewBox',(-M)+' '+(-M)+' '+(w+2*M)+' '+(h+2*M));
    var r=Math.min(24, h/4), Lh=Math.min(230, w*.42), Lv=Math.max(0, Math.min(210, h-r-34));
    function corner(flip){
      var P=[]; function add(x,y){P.push(flip?[w-x,h-y]:[x,y]);}
      for(var x=w-Lh;x<=w-r;x+=4) add(x, 1.2*Math.sin(x/19));
      for(var a=90;a>=0;a-=10){var t=a*Math.PI/180; add(w-r+r*Math.cos(t), r-r*Math.sin(t));}
      for(var y=r;y<=r+Lv;y+=4) add(w+1.2*Math.sin(y/19), y);
      var d='M'+P.map(function(p){return p[0].toFixed(1)+' '+p[1].toFixed(1);}).join(' L');
      var out='<path d="'+d+'" stroke="#5d4a2c" stroke-width="2.8" fill="none" stroke-linecap="round"/>';
      var k=flip?3:0, n=P.length;
      for(var i=3;i<n-1;i+=7){
        var a2=Math.atan2(P[i+1][1]-P[i][1], P[i+1][0]-P[i][0])*180/Math.PI, side=(k%2)?1:-1;
        var rot=a2+side*42, s=.46+(k%3)*.06;
        out+='<use href="#ev'+(k%6)+'" transform="translate('+P[i][0].toFixed(1)+' '+P[i][1].toFixed(1)+') rotate('+rot.toFixed(0)+') scale('+s.toFixed(2)+')"/>'; k++;
      }
      var e=P[n-1]; out+='<use href="#ev'+(k%6)+'" transform="translate('+e[0].toFixed(1)+' '+e[1].toFixed(1)+') rotate('+(flip?0:180)+') scale(.5)"/>';
      var s0=P[0]; out+='<use href="#ev'+((k+1)%6)+'" transform="translate('+s0[0].toFixed(1)+' '+s0[1].toFixed(1)+') rotate('+(flip?90:-90)+') scale(.5)"/>';
      return out;
    }
    svg.innerHTML=corner(false)+corner(true);
  }
  function all(){document.querySelectorAll('.vines.edge').forEach(draw);}
  all(); addEventListener('resize',all); addEventListener('load',all); if(document.fonts) document.fonts.ready.then(all);
})();</script>"""

VINED = ("origin-card", "toc", "nutshell", "callout", "card vined", "scene-card vined")
def add_vines(html):
    import re
    def rep(m):
        return m.group(0) + '<span class="vines edge" aria-hidden="true"><svg></svg></span>'
    pat = r'<(?:div|figure) class="(?:' + "|".join(re.escape(v) for v in VINED) + r')[^"]*"[^>]*>'
    return re.sub(pat, rep, html)

_DIV = None
def vine_divider():
    """A small static ivy garland used as a section divider."""
    global _DIV
    if _DIV: return _DIV
    parts, leaves, k = [], [], 0
    for phase, w0 in ((0, 4.2), (1, 3)):
        K = [(x, 22 + ((6 if (j + phase) % 2 else -5) if 0 < j < 10 else 0)) for j, x in enumerate(range(20, 621, 60))]
        bz = catmull(K); n = 18
        pts = path_samples(bz, n); N = len(pts) - 1
        mid = N / 2
        parts.append(strip(pts, lambda i, N=N, w0=w0: max(1.1, w0 - (w0 - 1.1) * abs(i - N / 2) / (N / 2)), 0, N))
        if phase == 0:
            for j in range(1, len(bz)):
                for frac, up in ((.25, j % 2 == 0), (.7, j % 2 == 1)):
                    i = int((j - 1 + frac) * n) + n // 2
                    i = min(N, i)
                    x, y, _, _ = pts[i]
                    side = -1 if x < 320 else 1
                    rot = (side * (25 + (j * 11) % 20)) if up else (180 - side * (35 + (j * 13) % 25))
                    leaves.append(ivy(x, y, rot, (.42 if up else .55) + (j % 3) * .04, k, 0, cls="leaf-s")); k += 1
    _DIV = (f'<div class="vine-div" aria-hidden="true"><svg viewBox="0 -10 640 64">'
            f'<g fill="url(#stemc)">{"".join(parts)}</g>{"".join(leaves)}</svg></div>')
    return _DIV

def tendril(x, y, ang, s, delay, turns=2.2):
    pts = []
    n = 40
    for i in range(n + 1):
        t = i / n
        th = t * turns * 2 * math.pi
        r = 14 * (1 - t) + 2
        pts.append((t * 18 + r * math.cos(th) - 16, -r * math.sin(th) - t * 6))
    d = "M0 0 " + " ".join(f"L{px:.1f} {py:.1f}" for px, py in pts)
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.0f}) scale({s:.2f})">'
            f'<path class="tendril" d="{d}" pathLength="1" style="--d:{delay:.2f}s"/></g>')

def ground_vine_svg():
    """Two intertwined ivy strands along the ground line, growing outward from the taproot."""
    t0, t1 = .3, 2.6
    stems, leaves, tend, masks, k = [], [], [], [], 0
    for side in (-1, 1):
        for strand, phase in ((0, 0), (1, 1)):
            xs = [500 + side * d for d in range(0, 421, 60)]
            K = [(x, 6 + (7 if (j + phase) % 2 else -5) * (0 if j == 0 else 1)) for j, x in enumerate(xs)]
            K[-1] = (K[-1][0] + side * 10, K[-1][1] - 8)
            bz = catmull(K)
            n = 22
            pts = path_samples(bz, n)
            N = len(pts) - 1
            w0 = 7 if strand == 0 else 5
            stems.append(strip(pts, lambda i, N=N, w0=w0: w0 - (w0 - 1.4) * (i / N) ** .8, 0, N))
            masks.append(centerline(bz))
            when = lambda i, N=N: t0 + (t1 - t0) * (i / N)
            if strand == 0:
                # alternate leaves: small ones up, larger ones hanging down
                for j in range(1, len(bz) + 1):
                    for frac, up in ((.0, j % 2 == 1), (.5, j % 2 == 0)):
                        i = min(N, int((j - 1 + frac) * n) + n // 3)
                        x, y, _, _ = pts[i]
                        if up:
                            rot, sc = side * (25 + (j * 13) % 25), .55 + (j % 3) * .06
                        else:
                            rot, sc = 180 - side * (30 + (j * 17) % 30), .8 + (j % 3) * .08
                        leaves.append(ivy(x, y, rot, sc, k, when(i) + .1)); k += 1
                for j in (2, 5):
                    i = j * n
                    tend.append(tendril(pts[i][0], pts[i][1], 150 if side < 0 else 30, .7, when(i)))
                end = pts[N]
                leaves.append(ivy(end[0], end[1], side * 70, .75, k, t1)); k += 1
                tend.append(tendril(end[0], end[1], 180 + side * 10 if side < 0 else -10, .8, t1))
    grow = ('<mask id="gvgrow" maskUnits="userSpaceOnUse" x="0" y="-60" width="1000" height="140">'
            + "".join(f'<path d="{d}" stroke="#fff" stroke-width="40" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="0">'
                      f'<animate attributeName="stroke-dashoffset" values="1;1;0" keyTimes="0;{t0/t1:.3f};1" dur="{t1}s" fill="freeze"/></path>' for d in masks)
            + '</mask>')
    defs = ['<linearGradient id="vinec" x1="0" y1="-10" x2="0" y2="20" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#6a7744"/><stop offset="1" stop-color="#4f5a33"/></linearGradient>',
            grow]
    stem_g = f'<g fill="url(#vinec)" mask="url(#gvgrow)">{"".join(stems)}</g>'
    foliage = f'<g class="foliage">{"".join(tend)}{"".join(leaves)}</g>'
    return stem_g, foliage, defs


def vine_svg():
    K = [(228, 14), (236, -60), (268, -150), (350, -2), (450, -176), (560, -2), (670, -174), (748, -100),
         (772, -192), (748, -298), (610, -202), (480, -300), (350, -206), (262, -262), (256, -306)]
    behind = {2, 4, 8, 10}
    bz = catmull(K)
    n = 26
    pts = path_samples(bz, n)
    N = len(pts) - 1
    w_of = lambda i: 7 - 5.2 * (i / N) ** .8
    back, front = [], []
    for si in range(len(bz)):
        i0, i1 = si * n, min(N, (si + 1) * n)
        (back if si in behind else front).append(strip(pts, w_of, i0, i1))
    t0, t1 = .5, 3.6
    when = lambda i: t0 + (t1 - t0) * (i / N)
    leaves, k = [], 0
    # (key point, rotation: 0 = pointing up, scale)
    spots = [(1, -70, .85), (2, -40, .9), (2, -110, .7), (3, -100, .55), (4, -20, .9), (4, 35, .7),
             (5, 100, .55), (6, -25, .9), (6, 40, .72), (7, 80, .85), (8, 60, .8), (9, 20, .9), (9, -40, .72),
             (10, 110, .5), (11, -20, .9), (11, 40, .7), (13, -90, .8), (14, -30, .85), (14, -100, .7)]
    for ki, rot, sc in spots:
        i = min(N, ki * n)
        x, y, _, _ = pts[i]
        leaves.append(ivy(x, y, rot, sc, k, when(i) + .15)); k += 1
    tend = [tendril(pts[7 * n][0], pts[7 * n][1], 20, .9, when(7 * n)),
            tendril(pts[2 * n][0], pts[2 * n][1], -170, .8, when(2 * n)),
            tendril(pts[13 * n][0], pts[13 * n][1], 170, .75, when(13 * n)),
            tendril(pts[N][0], pts[N][1], -100, .9, t1),
            tendril(pts[9 * n][0], pts[9 * n][1], -20, .8, when(9 * n))]
    cl = centerline(bz)
    defs = ['<linearGradient id="vinec" x1="0" y1="20" x2="0" y2="-300" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#5a4a2c"/><stop offset="1" stop-color="#5f7140"/></linearGradient>',
            '<mask id="vinegrow" maskUnits="userSpaceOnUse" x="0" y="-360" width="1000" height="400">'
            f'<path d="{cl}" stroke="#fff" stroke-width="40" fill="none" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="0">'
            f'<animate attributeName="stroke-dashoffset" values="1;1;0" keyTimes="0;{t0/t1:.3f};1" dur="{t1}s" fill="freeze"/></path></mask>']
    back_g = f'<g fill="url(#vinec)" mask="url(#vinegrow)">{"".join(back)}</g>'
    front_g = f'<g fill="url(#vinec)" mask="url(#vinegrow)">{"".join(front)}</g>'
    foliage = f'<g class="foliage">{"".join(tend)}{"".join(leaves)}</g>'
    return back_g, front_g, foliage, defs


# ================= HOME =================
def home_scene():
    """Illustrated community room decorated to feel like home (animated SVG)."""
    W, H = 1000, 540
    # string lights along a sagging wire
    bulbs = []
    for i in range(1, 20):
        x = i * 50
        y = 26 + 34 * math.sin(math.pi * (x / W))
        bulbs.append(f'<circle class="hs-bulb" cx="{x}" cy="{y + 8:.0f}" r="5.5" fill="#f4cf7a" style="--tw:{1.6 + (i % 4) * .5:.1f}s;--td:-{(i % 5) * .4:.1f}s"/>'
                     f'<rect x="{x - 2.5}" y="{y - 1:.0f}" width="5" height="5" fill="#5c4a36"/>')
    wire = "M0 26 " + " ".join(f"L{x} {26 + 34 * math.sin(math.pi * x / W):.1f}" for x in range(0, W + 1, 25))

    def lantern(x, top, s, sd):
        return (f'<g transform="translate({x} {top}) scale({s})"><g class="hs-lantern" style="--sd:{sd}s">'
                '<line x1="0" y1="0" x2="0" y2="38" stroke="#6b4a2e" stroke-width="1.5"/>'
                '<circle class="hs-glow" cx="0" cy="88" r="42" fill="url(#hs-glow)"/>'
                '<g stroke="#a7823f" stroke-width="2" stroke-linejoin="round">'
                '<circle cx="0" cy="41" r="3.5" fill="none"/><path d="M-12 60 L0 45 L12 60Z" fill="#b48a43"/>'
                '<rect x="-15" y="60" width="30" height="6" fill="#b48a43"/>'
                '<path d="M-15 66 L15 66 L19 104 L-19 104Z" fill="#f2c96b" fill-opacity=".55"/>'
                '<path d="M-7 66 L-9 104M0 66V104M7 66 L9 104M-17 85H17" fill="none"/>'
                '<rect x="-19" y="104" width="38" height="6" fill="#b48a43"/><path d="M-16 110 L16 110 L0 130Z" fill="#b48a43"/>'
                '</g></g></g>')

    # bookshelf books
    books, bx = [], 782
    cols = ["#6b4a2e", "#4e6e3f", "#8a6a3a", "#33502e", "#7a4a2c", "#a68a5b", "#5c4a36"]
    for j, (w, h) in enumerate([(14, 52), (18, 58), (12, 46), (16, 56), (20, 50), (13, 54), (17, 48), (15, 57)]):
        books.append(f'<rect x="{bx}" y="{262 - h}" width="{w}" height="{h}" rx="2" fill="{cols[j % len(cols)]}"/>')
        bx += w + 3
    bx = 782
    for j, (w, h) in enumerate([(16, 50), (14, 44), (22, 54)]):
        books.append(f'<rect x="{bx}" y="{340 - h}" width="{w}" height="{h}" rx="2" fill="{cols[(j + 3) % len(cols)]}"/>')
        bx += w + 3
    # trailing ivy from the top shelf
    ivy_trail, k = [], 0
    for side_x, length in ((930, 150), (948, 105)):
        pts = [(side_x + 6 * math.sin(t / 18), 178 + t) for t in range(0, length + 1, 6)]
        ivy_trail.append('<path d="M' + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + '" stroke="#55623a" stroke-width="2" fill="none"/>')
        for t in range(14, length + 1, 22):
            x, y = side_x + 6 * math.sin(t / 18), 178 + t
            ivy_trail.append(ivy(x, y, 150 if k % 2 else -150, .42, k, 0, cls="leaf-s")); k += 1
    # music notes from the radio
    notes = "".join(f'<text class="hs-note" x="{836 + i * 14}" y="128" style="--nd:{i * 1.3:.1f}s">{c}</text>' for i, c in enumerate("♪♫♪"))
    # steam from the teapot
    steam = "".join(f'<path class="hs-steam" style="--sd:{i * .9:.1f}s" d="M{512 + i * 7} 366 q-7 -12 0 -24 q7 -12 0 -24" />' for i in range(3))
    # plate of ma'amoul
    cookies = "".join(f'<g transform="translate({x} {y})"><ellipse rx="9" ry="5.5" fill="#d9b779"/><path d="M-5 -1 L5 -1 M-3 -3 L3 -3 M-4 1 L4 1" stroke="#b28a4e" stroke-width="1"/></g>'
                      for x, y in [(594, 391), (612, 389), (603, 383), (586, 384)])
    # family photos in frames
    frames = "".join([
        '<g><rect x="318" y="112" width="74" height="58" fill="#6b4a2e"/><rect x="324" y="118" width="62" height="46" fill="#dfe8d2"/>'
        '<path d="M324 164 L346 140 L362 154 L374 144 L386 158 V164Z" fill="#6f8f4e"/><circle cx="374" cy="130" r="6" fill="#f2c96b"/></g>',
        '<g><rect x="408" y="96" width="58" height="76" rx="29" fill="#8a6a3a"/><rect x="414" y="102" width="46" height="64" rx="23" fill="#efe2cf"/>'
        '<circle cx="437" cy="125" r="10" fill="#7a5a3c"/><path d="M419 166 C421 146 453 146 455 166Z" fill="#5c4a36"/></g>',
        '<g><rect x="482" y="118" width="80" height="56" fill="#5c4a36"/><rect x="488" y="124" width="68" height="44" fill="#e8dcc4"/>'
        '<circle cx="508" cy="143" r="7" fill="#7a5a3c"/><circle cx="532" cy="141" r="7" fill="#6b4a2e"/>'
        '<path d="M496 168 C498 152 518 152 520 168Z M520 168 C522 151 544 151 546 168Z" fill="#4e6e3f"/></g>',
    ])
    tatreez = ('<g><line x1="590" y1="92" x2="712" y2="92" stroke="#6b4a2e" stroke-width="4" stroke-linecap="round"/>'
               '<rect x="598" y="94" width="106" height="150" fill="#f6efe0" stroke="#d8c9a8"/>'
               '<rect x="598" y="94" width="106" height="150" fill="url(#hs-tatreez)"/>'
               '<rect x="606" y="102" width="90" height="134" fill="none" stroke="#7a2e22" stroke-width="2" stroke-dasharray="4 3"/>'
               + "".join(f'<line x1="{x}" y1="244" x2="{x}" y2="256" stroke="#b28a4e" stroke-width="1.5"/>' for x in range(602, 704, 6)) + '</g>')
    svg = f'''<svg class="home-scene" viewBox="0 0 {W} {H}" role="img" aria-label="Illustration: a community centre room decorated to feel like home, with lanterns, string lights, family photos, an embroidered wall hanging, a patterned rug, a sofa with embroidered cushions, tea and ma'amoul on a low table, a bookshelf with a radio playing music, and trailing ivy.">
<defs>
  <linearGradient id="hs-wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#efe5d0"/><stop offset="1" stop-color="#e6d6b8"/></linearGradient>
  <linearGradient id="hs-floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8c623f"/><stop offset="1" stop-color="#6b4a2e"/></linearGradient>
  <linearGradient id="hs-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c9dcd6"/><stop offset=".7" stop-color="#efe1c3"/><stop offset="1" stop-color="#f2d29b"/></linearGradient>
  <radialGradient id="hs-glow"><stop offset="0" stop-color="#ffd98a" stop-opacity=".85"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>
  <radialGradient id="hs-warm" cx=".5" cy=".25" r=".8"><stop offset="0" stop-color="#ffe2a6" stop-opacity=".35"/><stop offset="1" stop-color="#ffe2a6" stop-opacity="0"/></radialGradient>
  <pattern id="hs-kilim" width="44" height="22" patternUnits="userSpaceOnUse">
    <rect width="44" height="22" fill="#8a3f2a"/><path d="M0 11 L11 0 L22 11 L11 22Z" fill="#c9a15b"/><path d="M22 11 L33 0 L44 11 L33 22Z" fill="#33502e"/>
    <path d="M6 11 L11 6 L16 11 L11 16Z M28 11 L33 6 L38 11 L33 16Z" fill="#f1e4c6"/></pattern>
  <pattern id="hs-cushion" width="14" height="14" patternUnits="userSpaceOnUse"><rect width="14" height="14" fill="#a86a3a"/><path d="M7 1 L13 7 L7 13 L1 7Z" fill="#e7c98b"/><circle cx="7" cy="7" r="1.6" fill="#5c2f20"/></pattern>
  <pattern id="hs-cushion2" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#4e6e3f"/><path d="M0 6 H12 M6 0 V12" stroke="#d9c48f" stroke-width="1.4"/></pattern>
  <pattern id="hs-tatreez" width="14" height="14" patternUnits="userSpaceOnUse"><path d="M4 4 L10 10 M10 4 L4 10" stroke="#8b2f24" stroke-width="1.6"/><path d="M7 0 V2 M7 12 V14 M0 7 H2 M12 7 H14" stroke="#33502e" stroke-width="1.4"/></pattern>
</defs>
<rect width="{W}" height="390" fill="url(#hs-wall)"/>
<rect width="{W}" height="390" fill="url(#hs-warm)"/>
<!-- wainscot -->
<rect x="0" y="318" width="{W}" height="72" fill="#c8a77a"/><rect x="0" y="314" width="{W}" height="6" fill="#8c623f"/>
{"".join(f'<rect x="{x}" y="328" width="76" height="52" rx="3" fill="none" stroke="#b08d5f" stroke-width="2"/>' for x in range(14, W, 92))}
<!-- floor -->
<rect x="0" y="390" width="{W}" height="{H - 390}" fill="url(#hs-floor)"/>
{"".join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#5e4029" stroke-width="1.2" opacity=".55"/>' for y in (412, 440, 474, 512))}
<!-- arched window -->
<path d="M86 300 V172 Q86 88 172 88 Q258 88 258 172 V300Z" fill="url(#hs-sky)" stroke="#6b4a2e" stroke-width="9"/>
<path d="M172 92 V300 M90 200 H254" stroke="#6b4a2e" stroke-width="5"/>
<path d="M100 300 Q140 255 172 270 Q210 248 246 300Z" fill="#9db58a" opacity=".7"/>
<rect x="74" y="298" width="196" height="12" rx="3" fill="#8c623f"/>
<!-- potted plant on sill -->
<path d="M150 298 L156 270 L188 270 L194 298Z" fill="#a8603a"/>
{ivy(160, 272, -35, .55, 1, 0, cls="leaf-s")}{ivy(172, 270, 0, .62, 2, 0, cls="leaf-s")}{ivy(184, 272, 35, .55, 3, 0, cls="leaf-s")}
<!-- photos + embroidered hanging -->
{frames}{tatreez}
<!-- bookshelf -->
<rect x="770" y="170" width="190" height="220" fill="#7a5233"/><rect x="778" y="178" width="174" height="84" fill="#5c3d26"/><rect x="778" y="270" width="174" height="70" fill="#5c3d26"/>
<rect x="770" y="262" width="190" height="8" fill="#8c623f"/><rect x="770" y="340" width="190" height="8" fill="#8c623f"/>
{"".join(books)}
<!-- radio on top -->
<rect x="814" y="132" width="70" height="40" rx="8" fill="#a68a5b" stroke="#6b4a2e" stroke-width="2"/><circle cx="834" cy="152" r="11" fill="#5c4a36"/>
<circle cx="834" cy="152" r="5" fill="#8a6a3a"/><rect x="852" y="144" width="24" height="4" rx="2" fill="#5c4a36"/><rect x="852" y="154" width="24" height="4" rx="2" fill="#5c4a36"/>
<line x1="874" y1="132" x2="896" y2="100" stroke="#5c4a36" stroke-width="2"/>
{notes}
{"".join(ivy_trail)}
<!-- string lights + lanterns -->
<path d="{wire}" stroke="#5c4a36" stroke-width="1.5" fill="none"/>{"".join(bulbs)}
{lantern(300, 0, 1.05, 3.6)}{lantern(700, 0, .9, 4.2)}
<!-- rug -->
<path d="M300 430 L720 430 L790 522 L230 522Z" fill="url(#hs-kilim)"/>
<path d="M300 430 L720 430 L790 522 L230 522Z" fill="none" stroke="#f1e4c6" stroke-width="5"/>
<path d="M312 440 L708 440 L768 514 L252 514Z" fill="none" stroke="#33502e" stroke-width="3"/>
{"".join(f'<line x1="{x}" y1="522" x2="{x + (x - 510) * .02:.0f}" y2="532" stroke="#e9dcbf" stroke-width="2"/>' for x in range(236, 790, 12))}
<!-- sofa -->
<rect x="300" y="290" width="250" height="70" rx="22" fill="#5e7442"/>
<rect x="286" y="330" width="278" height="62" rx="18" fill="#6c844e"/>
<rect x="272" y="318" width="40" height="80" rx="16" fill="#55693b"/><rect x="538" y="318" width="40" height="80" rx="16" fill="#55693b"/>
<rect x="296" y="392" width="10" height="16" fill="#5c3d26"/><rect x="546" y="392" width="10" height="16" fill="#5c3d26"/>
<rect x="320" y="300" width="70" height="52" rx="10" fill="url(#hs-cushion)" transform="rotate(-6 355 326)"/>
<rect x="462" y="300" width="66" height="50" rx="10" fill="url(#hs-cushion2)" transform="rotate(5 495 325)"/>
<!-- armchair -->
<rect x="626" y="300" width="108" height="66" rx="20" fill="#8c623f"/><rect x="616" y="344" width="128" height="50" rx="16" fill="#9a6e45"/>
<rect x="606" y="330" width="28" height="70" rx="12" fill="#7a5233"/><rect x="726" y="330" width="28" height="70" rx="12" fill="#7a5233"/>
<path d="M640 300 Q680 286 720 300 L716 330 Q680 322 644 330Z" fill="#e9dcbf" opacity=".9"/>
<path d="M650 306 L710 306 M654 314 L706 314 M658 322 L702 322" stroke="#8b2f24" stroke-width="1.2" stroke-dasharray="3 2"/>
<!-- low table with tea -->
<rect x="440" y="402" width="200" height="12" rx="5" fill="#6b4a2e"/><rect x="452" y="414" width="10" height="26" fill="#5c3d26"/><rect x="618" y="414" width="10" height="26" fill="#5c3d26"/>
<g transform="translate(500 360)"><path d="M-4 42 C-22 40 -20 12 -6 6 L-6 -2 L10 -2 L10 6 C24 12 26 40 8 42Z" fill="#b48a43" stroke="#7d5a2a" stroke-width="1.5"/>
  <path d="M10 14 C24 10 28 2 34 -4" stroke="#b48a43" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M-12 14 C-26 18 -24 34 -12 34" stroke="#7d5a2a" stroke-width="3" fill="none"/>
  <path d="M-8 -2 L2 -14 L12 -2Z" fill="#b48a43" stroke="#7d5a2a" stroke-width="1.5"/></g>
{steam}
{"".join(f'<g transform="translate({x} 386)"><path d="M-6 0 L6 0 L4 16 L-4 16Z" fill="#f6e7c8" fill-opacity=".85" stroke="#b48a43" stroke-width="1.2"/><path d="M-5 6 H5" stroke="#9a4a26" stroke-width="5" opacity=".75"/></g>' for x in (550, 568))}
<ellipse cx="600" cy="394" rx="26" ry="7" fill="#efe2cf" stroke="#b48a43" stroke-width="1.5"/>{cookies}
</svg>'''
    return svg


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
    cal_day("Sat", None, '<div class="ev"><h3>' + ico("moon") + 'Rest</h3></div>', rest=True),
    cal_day("Sun", "bud", BUDDY(["Weekend check-in", "See you Monday?"])),
]) + '</div>'

CM_COLORS = {"mig": "#de8a16", "age": "#cc3f26", "feed": "#14868c", "cyc": "#8a4a1e", "out": "#3f5684", "prog": "#e8a90c"}
CM_LEGEND = [("mig", "Migration causes"), ("age", "Ageism causes"), ("feed", "Feeds isolation &amp; loneliness"),
             ("cyc", "The vicious cycle"), ("out", "Leads to"), ("prog", "Program breaks the cycle")]

def cmap():
    def node(id_, title, tag="", cls="", icon=""):
        ic = ico(icon, "ico") if icon else ""
        sp = f"<span>{tag}</span>" if tag else ""
        return f'<div class="cm-node {cls}" data-id="{id_}" style="grid-area:{id_}">{ic}<b>{title}</b>{sp}</div>'
    markers = "".join(
        f'<marker id="cm-h-{k}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="{7 if k != "prog" else 6}" markerHeight="{7 if k != "prog" else 6}" orient="auto-start-reverse">'
        f'<path d="M0 0 L10 5 L0 10 z" fill="{c}"/></marker>' for k, c in CM_COLORS.items())
    nodes = "".join([
        node("mig", "Migration", "acculturation stress, racism, low trust", "ext mig"),
        node("age", "Ageism", "stereotypes, age-biased care", "ext age"),
        node("lang", "Language &amp; digital gaps", "limited English, online access"),
        node("bel", "Low sense of belonging", "homesickness, dislocation"),
        node("per", "Perceived barriers", "stigma, internalised ageism"),
        node("par", "Low social participation", "fewer outings, groups and visits"),
        node("sil", "Social isolation &amp; loneliness", "", "core"),
        node("wd", "Withdrawal", "", "core"),
        node("ai", "AI English practice + tech class", "speaking practice, using the web", "prog", "mic"),
        node("bud", "Senior buddy calls", "contact between sessions", "prog", "phone"),
        node("peer", "Peer-led cultural sessions", "same-culture groups, bilingual leaders, familiar food &amp; music", "prog", "home"),
        node("hl", "Poorer health", "stroke, CVD, cognitive decline"),
        node("co", "More healthcare use &amp; cost", "hospital and care-home admissions"),
    ])
    legend = "".join(f'<span class="cm-key"><i style="background:{CM_COLORS[k]}"></i>{t}</span>' for k, t in CM_LEGEND)
    return (f'<div class="cm-legend">{legend}</div>'
            '<p class="cm-hint">Scroll sideways to see the whole map →</p>'
            '<div class="cmap-scroll"><div class="cmap reveal" role="img" aria-label="Causal map. Migration causes language and digital gaps and a low sense of belonging; '
            'ageism causes perceived barriers and low social participation. All four feed social isolation and loneliness, which drives withdrawal, which deepens isolation: a vicious cycle. '
            'The cycle leads to poorer health and more healthcare use and cost. AI English practice and tech class, peer-led cultural sessions and senior buddy calls each break the cycle.">'
            f'<svg class="cm-svg" aria-hidden="true"><defs>{markers}</defs><g class="cm-ring"></g><g class="cm-links"></g></svg>'
            f'{nodes}<div class="cm-cyc"><span>↻</span>the vicious cycle</div></div></div>' + CM_JS)

CM_JS = """<script>(function(){
  var C=""" + json.dumps(CM_COLORS) + """;
  function draw(m){
    var svg=m.querySelector('.cm-svg'), W=m.offsetWidth, H=m.offsetHeight; if(!W) return;
    svg.setAttribute('viewBox','0 0 '+W+' '+H);
    var R={}; m.querySelectorAll('.cm-node').forEach(function(n){var r={x:n.offsetLeft,y:n.offsetTop,w:n.offsetWidth,h:n.offsetHeight}; r.cx=r.x+r.w/2; r.cy=r.y+r.h/2; R[n.dataset.id]=r;});
    var s=R.sil, w=R.wd, cx=s.cx, cy=(s.cy+w.cy)/2, ry=(w.cy-s.cy)/2;
    var rx=Math.min((R.peer.x-(R.ai.x+R.ai.w))/2-46, ry*2.1);
    function P(t){t=t*Math.PI/180; return [cx+rx*Math.cos(t), cy+ry*Math.sin(t)];}
    var gaps=[218,142,0], G=16;
    function Q(t){ var p=P(t), off=0;
      gaps.forEach(function(g){ var d=((t-g+540)%360)-180, ad=Math.abs(d); if(ad>=G&&ad<G+12){ var f=1-(ad-G)/12; off+=(d<0?16:-12)*f*f; } });
      var dx=p[0]-cx, dy=p[1]-cy, L=Math.hypot(dx,dy); return [p[0]+dx/L*off, p[1]+dy/L*off]; }
    function inGap(t){t=((t%360)+360)%360; return gaps.some(function(g){var d=Math.abs(((t-g+540)%360)-180); return d<G;});}
    // ivy ring with breaks
    var segs=[], cur=null;
    for(var t=-90;t<=270;t+=1.5){ if(inGap(t)){cur=null;continue;} var p=Q(t), q=[p[0]+2.4*Math.sin(t/7), p[1]+2.4*Math.cos(t/9)];
      if(!cur){cur={a:[],b:[]}; segs.push(cur);} cur.a.push(p); cur.b.push(q); }
    function pd(a){return 'M'+a.map(function(p){return p[0].toFixed(1)+' '+p[1].toFixed(1);}).join(' L');}
    var g='';
    segs.forEach(function(sg){ g+='<path d="'+pd(sg.a)+'" stroke="#5d4a2c" stroke-width="4" fill="none" stroke-linecap="round"/><path d="'+pd(sg.b)+'" stroke="#6f6a3a" stroke-width="2.2" fill="none" stroke-linecap="round"/>'; });
    var k=0;
    for(var t=-84;t<270;t+=8.5){ if(inGap(t)||inGap(t-12)||inGap(t+12)) continue; var p=P(t), tr=Math.atan2(ry*Math.cos(t*Math.PI/180), -rx*Math.sin(t*Math.PI/180))*180/Math.PI, side=k%2?1:-1;
      g+='<use href="#ev'+(k%6)+'" transform="translate('+p[0].toFixed(1)+' '+p[1].toFixed(1)+') rotate('+(tr-90+side*60+(side<0?180:0)).toFixed(0)+') scale('+(.5+(k%3)*.07).toFixed(2)+')"/>'; k++; }
    // cycle direction arrowheads (increasing t = isolation -> withdrawal on the right, withdrawal -> isolation on the left)
    [-42,42,180].forEach(function(t){ var p=P(t), a=Math.atan2(ry*Math.cos(t*Math.PI/180), -rx*Math.sin(t*Math.PI/180))*180/Math.PI;
      g+='<path d="M-13 -10 L8 0 L-13 10 Z" stroke="#fffaf0" stroke-width="1.5" fill="'+C.cyc+'" transform="translate('+p[0].toFixed(1)+' '+p[1].toFixed(1)+') rotate('+a.toFixed(0)+')"/>'; });
    // break markers
    gaps.forEach(function(t,gi){
      [-1,1].forEach(function(sd){
        var te=t+sd*G, p=Q(te), p2=Q(te+sd*2), tr=Math.atan2(p[1]-p2[1], p[0]-p2[0]), dir=1;
        var ux=Math.cos(tr)*dir, uy=Math.sin(tr)*dir, nx=-uy, ny=ux;
        // splintered, torn end: jagged shards poking into the gap
        var sh=[[22,-6],[10,-1],[27,2.5],[13,5],[19,8],[5,-8]], pts=[[p[0]+nx*-6,p[1]+ny*-6]];
        sh.forEach(function(q){ pts.push([p[0]+ux*q[0]+nx*q[1], p[1]+uy*q[0]+ny*q[1]]); });
        pts.push([p[0]+nx*6.5,p[1]+ny*6.5]);
        g+='<path d="M'+pts.map(function(q){return q[0].toFixed(1)+' '+q[1].toFixed(1);}).join(' L')+' Z" fill="#6b4524"/>';
        g+='<path d="M'+(p[0]+nx*-2).toFixed(1)+' '+(p[1]+ny*-2).toFixed(1)+' L'+(p[0]+ux*18+nx*-1).toFixed(1)+' '+(p[1]+uy*18+ny*-1).toFixed(1)+'" stroke="#e8cfa2" stroke-width="1.8"/>';
      });
      var c=P(t), burst='';
      for(var i=0;i<8;i++){ var a=i*45+(gi*20), r1=11, r2=(i%2?22:30); burst+='<path d="M'+(c[0]+r1*Math.cos(a*Math.PI/180)).toFixed(1)+' '+(c[1]+r1*Math.sin(a*Math.PI/180)).toFixed(1)+' L'+(c[0]+r2*Math.cos(a*Math.PI/180)).toFixed(1)+' '+(c[1]+r2*Math.sin(a*Math.PI/180)).toFixed(1)+'" stroke="'+C.prog+'" stroke-width="3.2" stroke-linecap="round"/>'; }
      g+='<g class="cm-burst" style="transform-origin:'+c[0].toFixed(1)+'px '+c[1].toFixed(1)+'px">'+burst+'</g>';
      // a torn leaf falling away from the break
      g+='<use class="cm-fall" href="#ev'+(gi+2)+'" transform="translate('+(c[0]+(t==0?14:-14)).toFixed(1)+' '+(c[1]+30).toFixed(1)+') rotate('+(t==0?150:-150)+') scale(.42)" opacity=".75"/>';
    });
    svg.querySelector('.cm-ring').innerHTML=g;
    var lab=m.querySelector('.cm-cyc'); lab.style.left=cx+'px'; lab.style.top=cy+'px';
    // links
    var L='';
    function link(d,key,dash){ L+='<path d="'+d+'" fill="none" stroke="'+C[key]+'" stroke-width="'+(key=='prog'?3.4:2.6)+'"'+(dash?' stroke-dasharray="7 6"':'')+' stroke-linecap="round" marker-end="url(#cm-h-'+key+')"/>'; }
    function down(a,b,key,spread){ var sx=a.cx+(b.cx-a.cx)*.12, sy=a.y+a.h+4, ex=b.cx+Math.max(-b.w/2+26,Math.min(b.w/2-26,(a.cx-b.cx)*(spread||.3))), ey=b.y-9;
      var my=(ey-sy)*.55; link('M'+sx+' '+sy+' C'+sx+' '+(sy+my)+' '+ex+' '+(ey-my)+' '+ex+' '+ey, key); }
    down(R.mig,R.lang,'mig',0); down(R.mig,R.bel,'mig',0); down(R.age,R.per,'age',0); down(R.age,R.par,'age',0);
    ['lang','bel','per','par'].forEach(function(id){ down(R[id],R.sil,'feed',.28); });
    down(R.wd,R.hl,'out',0);
    link('M'+(R.hl.x+R.hl.w+4)+' '+R.hl.cy+' L'+(R.co.x-10)+' '+R.co.cy,'out');
    function toGap(n,t,fromRight){ var p=P(t), sx=fromRight? n.x-4 : n.x+n.w+4, sy=n.cy, dx=p[0]-sx, dy=p[1]-sy, d=Math.hypot(dx,dy), ex=p[0]-dx/d*4, ey=p[1]-dy/d*4;
      link('M'+sx+' '+sy+' Q'+((sx+ex)/2)+' '+(sy+(ey-sy)*.15)+' '+ex+' '+ey,'prog'); }
    toGap(R.ai,218,false); toGap(R.bud,142,false); toGap(R.peer,0,true);
    svg.querySelector('.cm-links').innerHTML=L;
  }
  function all(){document.querySelectorAll('.cmap').forEach(draw);}
  all(); addEventListener('resize',all); addEventListener('load',all); if(document.fonts) document.fonts.ready.then(all);
})();</script>"""

CONDS = [
    ("unlink", "Broken social convoy", "Moving countries breaks lifelong support networks."),
    ("chat", "Language barriers", "Limited English knocks confidence and makes new friends hard to make."),
    ("lock", "Digital-by-default", "Services moved online, leaving many locked out."),
    ("hourglass", "Ageism", "Exclusion from others, and self-doubt from within."),
]
def lantern_svg(cord, v):
    """A pierced brass lantern hanging on a cord. v picks one of three shapes."""
    H = cord + 120
    top = f'<line x1="0" y1="0" x2="0" y2="{cord}" stroke="#7a5a32" stroke-width="1.4"/><circle cx="0" cy="{cord + 3}" r="3.5" fill="none" stroke="#a7823f" stroke-width="2"/>'
    y = cord + 6
    glow = f'<circle class="glow" cx="0" cy="{y + 52}" r="46" fill="url(#lgGlow)"/>'
    if v == 0:   # Moroccan dome
        body = (f'<path d="M-10 {y+14} Q0 {y-2} 10 {y+14}Z" fill="url(#lgGold)"/><rect x="-14" y="{y+14}" width="28" height="5" rx="1" fill="url(#lgGold)"/>'
                f'<path d="M-14 {y+19} C-24 {y+40} -24 {y+70} -12 {y+88} L12 {y+88} C24 {y+70} 24 {y+40} 14 {y+19}Z" fill="url(#lgBody)" stroke="#8a6526" stroke-width="1.5"/>'
                f'<path d="M-7 {y+28} Q0 {y+22} 7 {y+28} L7 {y+52} L-7 {y+52}Z M-7 {y+58} L7 {y+58} L5 {y+78} L-5 {y+78}Z" fill="#fff3c4" opacity=".75"/>'
                f'<path d="M-14 {y+19} C-24 {y+40} -24 {y+70} -12 {y+88} M14 {y+19} C24 {y+40} 24 {y+70} 12 {y+88}" fill="none" stroke="#e8c76a" stroke-width="1" opacity=".7"/>'
                f'<rect x="-14" y="{y+88}" width="28" height="5" rx="1" fill="url(#lgGold)"/><path d="M-8 {y+93} L8 {y+93} L0 {y+108}Z" fill="url(#lgGold)"/>'
                f'<line x1="0" y1="{y+108}" x2="0" y2="{y+116}" stroke="#a7823f" stroke-width="1.5"/><circle cx="0" cy="{y+118}" r="2.5" fill="#c9a24a"/>')
    elif v == 1:  # hexagonal fanous
        body = (f'<path d="M-12 {y+16} L0 {y} L12 {y+16}Z" fill="url(#lgGold)"/><rect x="-16" y="{y+16}" width="32" height="5" fill="url(#lgGold)"/>'
                f'<path d="M-16 {y+21} L16 {y+21} L20 {y+66} L-20 {y+66}Z" fill="url(#lgBody)" stroke="#8a6526" stroke-width="1.5"/>'
                f'<path d="M-6 {y+21} L-7 {y+66} M6 {y+21} L7 {y+66} M-18 {y+44} H18" stroke="#8a6526" stroke-width="1.3"/>'
                f'<path d="M-3 {y+28} l3 -4 3 4 -3 4z M-3 {y+52} l3 -4 3 4 -3 4z" fill="#fff3c4"/>'
                f'<rect x="-20" y="{y+66}" width="40" height="6" fill="url(#lgGold)"/><path d="M-16 {y+72} L16 {y+72} L0 {y+94}Z" fill="url(#lgGold)"/>'
                f'<circle cx="0" cy="{y+98}" r="3" fill="#c9a24a"/>')
    else:         # round pierced globe (Turkish)
        holes = "".join(f'<circle cx="{8*math.cos(a):.1f}" cy="{y+48+18*math.sin(a):.1f}" r="2.2" fill="#fff3c4"/>' for a in [i*math.pi/4 for i in range(8)])
        body = (f'<rect x="-6" y="{y}" width="12" height="8" fill="url(#lgGold)"/>'
                f'<ellipse cx="0" cy="{y+48}" rx="24" ry="38" fill="url(#lgBody)" stroke="#8a6526" stroke-width="1.5"/>'
                f'<ellipse cx="0" cy="{y+48}" rx="13" ry="38" fill="none" stroke="#e8c76a" stroke-width="1" opacity=".7"/>{holes}'
                f'<circle cx="0" cy="{y+48}" r="3" fill="#fff3c4"/><path d="M-6 {y+86} L6 {y+86} L0 {y+100}Z" fill="url(#lgGold)"/>'
                f'<circle cx="0" cy="{y+103}" r="2.5" fill="#c9a24a"/>')
    return f'<svg viewBox="-30 0 60 {H}" aria-hidden="true">{glow}{top}{body}</svg>'

LANTERN_DEFS = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>'
    '<linearGradient id="lgGold" x1="0" x2="1"><stop offset="0" stop-color="#8a6526"/><stop offset=".45" stop-color="#e3bf62"/><stop offset=".6" stop-color="#f3d98c"/><stop offset="1" stop-color="#9a7230"/></linearGradient>'
    '<linearGradient id="lgBody" x1="0" x2="1"><stop offset="0" stop-color="#9c7431"/><stop offset=".5" stop-color="#dcb257"/><stop offset="1" stop-color="#8f6a2c"/></linearGradient>'
    '<radialGradient id="lgGlow"><stop offset="0" stop-color="#ffd98a" stop-opacity=".7"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>'
    '</defs></svg>')

def hanging_vine(L, seed):
    """An ivy strand hanging down from the top edge, with alternating leaves."""
    pts = []
    for y in range(0, L + 1, 4):
        x = 7 * math.sin(y / 34 + seed) + 3 * math.sin(y / 13 + seed * 2)
        pts.append((x, y))
    d = "M" + " L".join(f"{x:.1f} {y}" for x, y in pts)
    d2 = "M" + " L".join(f"{x + 2.5 * math.sin(y / 9 + seed):.1f} {y}" for x, y in pts[: int(len(pts) * .7)])
    leaves, k = [], int(seed * 3)
    for i, y in enumerate(range(16, L - 4, 22)):
        x = 7 * math.sin(y / 34 + seed) + 3 * math.sin(y / 13 + seed * 2)
        side = 1 if i % 2 else -1
        s = .55 + .25 * (1 - y / L) + (i % 3) * .05
        leaves.append(ivy(x, y, 180 + side * 62, s, k, 0, cls="leaf-s")); k += 1
    leaves.append(ivy(pts[-1][0], L, 180, .5, k, 0, cls="leaf-s"))
    return (f'<svg viewBox="-34 -4 68 {L + 30}" aria-hidden="true"><path d="{d}" stroke="#5d4a2c" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
            f'<path d="{d2}" stroke="#6f6a3a" stroke-width="1.5" fill="none"/>{"".join(leaves)}</svg>')

def lanterns(home=True):
    spots = ([(2.5, 210, "o"), (7, 330, "m"), (12, 150, "o"), (17, 90, "o"), (83, 110, "o"), (88, 170, "o"), (93, 300, "m"), (97.5, 220, "o")] if home
             else [(3, 150, "m"), (8, 90, "o"), (92, 120, "o"), (97, 170, "m")])
    out = []
    for i, (x, L, cls) in enumerate(spots):
        out.append(f'<div class="ln {cls}" style="left:calc({x}% - 34px);width:68px;--sd:{4 + (i % 3) * .8:.1f}s;--dl:-{i * .7:.1f}s">{hanging_vine(L, i * 1.7 + .4)}</div>')
    return '<div class="lanterns">' + "".join(out) + '</div>'

def ivy_ring():
    """Elliptical ivy ring drawn in the browser so it passes through the centre of each node."""
    syms = "".join(f'<g id="rl{k}">{ivy(0, 0, 0, 1, k, 0, cls="leaf-s")}</g>' for k in range(6))
    return f'<svg><defs>{syms}</defs><g class="rstems"></g><g class="rleaves"></g></svg>'

RING_JS = """<script>(function(){
  var cyc=document.querySelector('.hub'); if(!cyc) return;
  var svg=cyc.querySelector('.ring svg'), st=svg.querySelector('.rstems'), lv=svg.querySelector('.rleaves'), NS='http://www.w3.org/2000/svg';
  function mid(el,b){var r=el.getBoundingClientRect();return [r.left-b.left+r.width/2, r.top-b.top+r.height/2];}
  function draw(){
    if(getComputedStyle(cyc.querySelector('.ring')).display==='none') return;
    var b=cyc.getBoundingClientRect(), t=mid(cyc.querySelector('.c1'),b), r=mid(cyc.querySelector('.c2'),b), d=mid(cyc.querySelector('.c3'),b), l=mid(cyc.querySelector('.c4'),b);
    var cx=(l[0]+r[0])/2, cy=(t[1]+d[1])/2, rx=(r[0]-l[0])/2, ry=(d[1]-t[1])/2;
    svg.setAttribute('viewBox','0 0 '+b.width+' '+b.height);
    var p1='',p2='',N=360;
    for(var i=0;i<=N;i++){var a=2*Math.PI*i/N, w1=1+.018*Math.sin(a*11), w2=1+.018*Math.sin(a*11+2.6);
      p1+=(i?'L':'M')+(cx+rx*w1*Math.cos(a)).toFixed(1)+' '+(cy+ry*w1*Math.sin(a)).toFixed(1);
      p2+=(i?'L':'M')+(cx+rx*w2*Math.cos(a)).toFixed(1)+' '+(cy+ry*w2*Math.sin(a)).toFixed(1);}
    st.innerHTML='<path d="'+p1+'" stroke="#5d4a2c" stroke-width="4.5" fill="none" stroke-linecap="round"/><path d="'+p2+'" stroke="#6f6a3a" stroke-width="2.6" fill="none"/>';
    var h="", K=40;
    for(var k=0;k<K;k++){var a=2*Math.PI*(k+.35)/K, out=k%2?1:-1, w=1+.018*Math.sin(a*11);
      var x=cx+rx*w*Math.cos(a), y=cy+ry*w*Math.sin(a);
      var tang=Math.atan2(ry*Math.cos(a), -rx*Math.sin(a))*180/Math.PI;
      var rot=tang+(out>0?-55:-125)+180*(out<0?0:0) + (out>0?0:180), s=.62+(k%3)*.1;
      h+='<use href="#rl'+(k%6)+'" transform="translate('+x.toFixed(1)+' '+y.toFixed(1)+') rotate('+rot.toFixed(0)+') scale('+s.toFixed(2)+')"/>';}
    lv.innerHTML=h;
  }
  draw(); addEventListener('resize',draw); if(document.fonts) document.fonts.ready.then(draw);
})();</script>"""

HUB_JS = """<script>(function(){
  function draw(h){
    var svg=h.querySelector('.hub-arrows'), core=h.querySelector('.core');
    if(getComputedStyle(svg).display==='none') return;
    var W=h.offsetWidth, H=h.offsetHeight; svg.setAttribute('viewBox','0 0 '+W+' '+H);
    function box(el){return {x:el.offsetLeft, y:el.offsetTop, w:el.offsetWidth, h:el.offsetHeight};}
    var c=box(core), cx=c.x+c.w/2, cy=c.y+c.h/2, cr=c.w/2+10, out='';
    h.querySelectorAll('.cond').forEach(function(n,i){
      var b=box(n), nx=b.x+b.w/2, ny=b.y+b.h/2, dx=cx-nx, dy=cy-ny, L=Math.hypot(dx,dy), ux=dx/L, uy=dy/L;
      var t=Math.min(Math.abs((b.w/2+8)/(ux||1e-6)), Math.abs((b.h/2+8)/(uy||1e-6)));
      var te=Math.min(Math.abs((c.w/2+12)/(ux||1e-6)), Math.abs((c.h/2+12)/(uy||1e-6))); var sx=nx+ux*t, sy=ny+uy*t, ex=cx-ux*te, ey=cy-uy*te;
      var mx=(sx+ex)/2 - uy*14*(i%2?1:-1), my=(sy+ey)/2 + ux*14*(i%2?1:-1);
      out+='<path class="hub-line" d="M'+sx.toFixed(1)+' '+sy.toFixed(1)+' Q'+mx.toFixed(1)+' '+my.toFixed(1)+' '+ex.toFixed(1)+' '+ey.toFixed(1)+'" marker-end="url(#hubhead)"/>';
    });
    svg.querySelector('.lines').innerHTML=out;
  }
  function all(){document.querySelectorAll('.hub').forEach(draw);}
  all(); addEventListener('resize',all); addEventListener('load',all); if(document.fonts) document.fonts.ready.then(all);
})();</script>"""

def hub():
    """Four barriers, each pointing into the centre: social isolation and loneliness."""
    cards = "".join(f'''<div class="cond c{i+1} reveal"><span class="num">{i+1}</span>{ico(ic, "ico ico-l")}<h3>{h}</h3><p>{t}</p></div>''' for i, (ic, h, t) in enumerate(CONDS))
    arrows = ('<svg class="hub-arrows" aria-hidden="true"><defs><marker id="hubhead" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
              '<path d="M0 0 L10 5 L0 10 z" fill="#7a4a2c"/></marker></defs><g class="lines"></g></svg>')
    core = '<div class="core reveal"><div class="core-in"><b>Social isolation<br>&amp; loneliness</b></div></div>'
    ring = '<div class="ring" aria-hidden="true">' + ivy_ring() + '</div>'
    return f'<div class="hub">{ring}{arrows}{cards}{core}</div>' + HUB_JS + RING_JS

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
  <h1 class="sr-only">Back to Your Roots</h1>
  {roots_svg()}
  <p class="tagline">Helping older immigrant adults in Australia rebuild friendships, confidence and a sense of home — three mornings a week, in their own language, among people who share their roots.</p>
</div></header>

<section><div class="wrap">
  <div class="center"><span class="kicker" style="{kick('fri')}">Where it began</span><h2>Our origin story</h2></div>
  <div class="origin-card reveal">
    <figure class="quote-panel">
      <svg class="khatam" aria-hidden="true"><defs><pattern id="khatam" width="64" height="64" patternUnits="userSpaceOnUse">
        <g fill="none" stroke="#c9bb8c" stroke-width="1.2">
          <rect x="16" y="16" width="32" height="32"/><rect x="16" y="16" width="32" height="32" transform="rotate(45 32 32)"/>
          <path d="M32 9.4V0M54.6 32H64M32 54.6V64M9.4 32H0"/>
          <rect x="-8" y="-8" width="16" height="16" transform="rotate(45 0 0)"/><rect x="56" y="-8" width="16" height="16" transform="rotate(45 64 0)"/>
          <rect x="-8" y="56" width="16" height="16" transform="rotate(45 0 64)"/><rect x="56" y="56" width="16" height="16" transform="rotate(45 64 64)"/>
          <circle cx="32" cy="32" r="5"/>
        </g></pattern>
        <radialGradient id="fade" cx="30%" cy="40%" r="80%"><stop offset="0" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#fff" stop-opacity=".4"/></radialGradient>
        <mask id="fadem"><rect width="100%" height="100%" fill="url(#fade)"/></mask></defs>
        <rect width="100%" height="100%" fill="url(#khatam)" mask="url(#fadem)"/></svg>
      <svg class="lantern" viewBox="0 0 60 150" aria-hidden="true">
        <defs><radialGradient id="glow"><stop offset="0" stop-color="#ffd98a" stop-opacity=".9"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient></defs>
        <line x1="30" y1="0" x2="30" y2="30" stroke="#e2b76a" stroke-width="1.5"/>
        <circle class="glow" cx="30" cy="78" r="30" fill="url(#glow)"/>
        <g fill="none" stroke="#e8c27a" stroke-width="2" stroke-linejoin="round">
          <circle cx="30" cy="33" r="3.5"/><path d="M18 52 L30 37 L42 52Z" fill="#b98a3e"/>
          <rect x="15" y="52" width="30" height="6" fill="#b98a3e"/>
          <path d="M15 58 L45 58 L49 96 L11 96Z" fill="rgba(255,210,120,.18)"/>
          <path d="M23 58 L21 96M30 58V96M37 58 L39 96M13 77H47"/>
          <path d="M22 68 Q25 62 28 68M32 68 Q35 62 38 68"/>
          <rect x="11" y="96" width="38" height="6" fill="#b98a3e"/><path d="M14 102 L46 102 L30 122Z" fill="#b98a3e"/>
          <circle cx="30" cy="126" r="3"/>
        </g></svg>
      <blockquote><p>We don’t celebrate our traditions anymore because <em>who is there to celebrate with?</em> We have no friends here, even though we are here for 13 years.</p></blockquote>
      <figcaption>— An elderly Syrian woman</figcaption>
    </figure>
    <div class="origin-text">
      <p class="lead">It began in a grocery store, on Eid.</p>
      <p>I was studying abroad in Australia when I ran into an elderly Syrian couple at the grocery store during Eid. We got talking, and what the woman told me broke my heart: thirteen years in Australia, and still no one to celebrate with. It also opened my eyes to a problem that is often overlooked.</p>
      <p style="margin-top:12px">Their story is common. Growing older <i>and</i> being a minority leaves many migrants isolated, which is linked to stroke, heart disease, cognitive decline and depression.</p>
      <svg class="ornament" viewBox="0 0 220 24" aria-hidden="true"><g fill="none" stroke="var(--bud)" stroke-width="1.5"><path d="M0 12H84M136 12H220"/><rect x="100" y="2" width="20" height="20" transform="rotate(45 110 12)"/><rect x="100" y="2" width="20" height="20"/><circle cx="110" cy="12" r="3" fill="var(--bud)"/><circle cx="92" cy="12" r="2"/><circle cx="128" cy="12" r="2"/></g></svg>
      <p class="close">Back to Your Roots was created so that no one has to celebrate alone.</p>
    </div>
  </div>
</div></section>

<section class="band theme-plum"><div class="wrap">
  <div class="center"><span class="kicker">The problem</span><h2>4 things that keep people isolated</h2>
  <p class="sub">Each one makes the other worse.</p></div>
  {hub()}
  <p class="center" style="margin-top:28px"><a href="why.html">See the full causal map →</a></p>
</div></section>

<section><div class="wrap">
  <div class="center"><span class="kicker" style="{kick('bud')}">The program</span><h2>How it works</h2>
  <p class="sub">A small group of people who share your language and culture, meeting in a space that feels like home.</p></div>
  <div class="hiw"><figure class="scene-card reveal">{home_scene().replace('<svg class="home-scene"', '<svg class="home-scene" preserveAspectRatio="xMidYMid slice"', 1)}</figure>
  <div class="facts hiw-facts reveal">
    <a class="fact" href="people.html#cohorts" style="{cv('bud')};text-decoration:none">{ico('users')}<strong>12–20</strong><span>people per group</span></a>
    <a class="fact" href="people.html#cohorts" style="{cv('mon')};text-decoration:none">{ico('globe')}<strong>Same</strong><span>language &amp; culture</span></a>
    <a class="fact" href="#week" style="{cv('wed')};text-decoration:none">{ico('calendar')}<strong>3×</strong><span>sessions a week</span></a>
    <a class="fact" href="people.html#facilitators" style="{cv('fri')};text-decoration:none">{ico('chat')}<strong>1</strong><span>bilingual peer leader</span></a>
    <a class="fact" href="people.html#buddies" style="{cv('bud')};text-decoration:none">{ico('phone')}<strong>1:1</strong><span>senior buddies assigned</span></a>
    <a class="fact" href="people.html#spaces" style="{cv('plum')};text-decoration:none">{ico('home')}<strong>A glimpse of home</strong><span>familiar food, music, décor</span></a>
  </div></div>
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
      ("cycle", "The trap", "Four barriers make each other worse and lead to isolation.")],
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
  <p class="sub">Each one makes the other worse.</p>
  {hub()}
  <p class="sub" style="margin-top:28px">The program can’t erase ageism or migration stress, but it <b>lowers several barriers at once</b> and eases isolation before health declines further.</p>
</div></section>

<section id="theory"><div class="wrap">
  <h2>The causal map</h2>
  <p class="sub">Each colour is a different kind of link. Gold arrows show where the program breaks the vicious cycle.</p>
  {cmap()}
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
    <div class="card vined reveal">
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
  <figure class="scene-card vined reveal" style="margin-bottom:22px">{home_scene()}</figure>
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
