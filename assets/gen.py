"""Generates the SVG artwork for Tarek's GitHub profile README.

Run:  python3 gen.py      -> rewrites the SVGs next to this file

Files made (all go in the repo's assets/ folder):
  header.svg            animated night-sky banner with name, typing text and an owl
  about.svg             "the game so far": pawn -> knight -> queen story banner
  card-workwise.svg     project card
  card-prwatchdog.svg   project card
  card-factattack.svg   project card
  footer.svg            chessboard strip with a hopping knight

To change text, edit the CONFIG section below and run the script again.
"""
import random, os
from xml.sax.saxutils import escape

# ---------------------------- CONFIG ---------------------------------------
NAME = "Tarek Alkhatib"
TYPED_LINES = [
    "> Full-stack developer \u00b7 Beirut, Lebanon",
    "> Code ninja by day, tech explorer by night",
]
CARDS = [
    dict(file="card-workwise.svg", icon="\U0001F916", title="WorkWise",
         lines=["AI career coach: personalized learning",
                "plans, voice mock interviews with AI,",
                "live video calls and communities."],
         pills=["React", "Node.js", "OpenAI", "Three.js"]),
    dict(file="card-prwatchdog.svg", icon="\U0001F415", title="PR Watchdog",
         lines=["Finds stale, unreviewed and ready-to-",
                "merge PRs in busy repos, then reports",
                "them to TXT files and Google Sheets."],
         pills=["Laravel", "GitHub API", "Sheets API"]),
    dict(file="card-factattack.svg", icon="\U0001F9E0", title="Fact Attack",
         lines=["Quiz platform for React, Laravel and",
                "SQL with instant scoring, dynamic",
                "quizzes and JWT login."],
         pills=["React", "Express", "MongoDB"]),
]
# Colours (purple theme kept from the old README)
PURPLE, PINK, CYAN = "#a855f7", "#ec4899", "#22d3ee"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"
OUT = os.path.dirname(os.path.abspath(__file__))  # writes next to this script (assets/)
random.seed(7)  # same stars every run
# ---------------------------------------------------------------------------


def header():
    W, H = 1200, 340
    p = []
    p.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{NAME}, full-stack developer">')
    p.append(f'''<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#07030f"/><stop offset=".65" stop-color="#1b0b38"/><stop offset="1" stop-color="#3b0f4f"/>
  </linearGradient>
  <linearGradient id="name" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{PURPLE}"/><stop offset=".5" stop-color="{PINK}"/><stop offset="1" stop-color="{CYAN}"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="-1 0;1 0;-1 0" dur="8s" repeatCount="indefinite"/>
  </linearGradient>
  <radialGradient id="moonglow"><stop offset="0" stop-color="#f5e9ff" stop-opacity=".55"/><stop offset="1" stop-color="#f5e9ff" stop-opacity="0"/></radialGradient>
  <clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<style>
  .tw{{animation:tw 3s ease-in-out infinite}}
  @keyframes tw{{0%,100%{{opacity:.25}}50%{{opacity:1}}}}
  .win{{animation:win 6s steps(1) infinite}}
  @keyframes win{{0%,100%{{opacity:.9}}40%{{opacity:.15}}70%{{opacity:.9}}}}
  .blink{{transform-box:fill-box;transform-origin:center;animation:blink 5s infinite}}
  @keyframes blink{{0%,92%,100%{{transform:scaleY(1)}}95%{{transform:scaleY(.1)}}}}
  .cur{{animation:cur 1s steps(1) infinite}}
  @keyframes cur{{50%{{opacity:0}}}}
  .float{{animation:float 6s ease-in-out infinite}}
  @keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-6px)}}}}
</style>''')
    p.append('<g clip-path="url(#frame)">')
    p.append(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')
    # stars
    for _ in range(90):
        x, y = random.uniform(0, W), random.uniform(0, H * .7)
        r = random.choice([.6, .8, 1, 1.3, 1.7])
        d = random.uniform(0, 3)
        p.append(f'<circle class="tw" style="animation-delay:{d:.2f}s" cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#fff"/>')
    # shooting star
    p.append('''<g opacity="0"><line x1="0" y1="0" x2="-90" y2="-30" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".8"/>
  <animateTransform attributeName="transform" type="translate" values="820 40;560 130" dur="1.2s" begin="3s;st.end+7s" id="st"/>
  <animate attributeName="opacity" values="0;1;0" dur="1.2s" begin="3s;st.end+7s"/></g>''')
    # moon
    mx, my = 1080, 80
    p.append(f'<circle cx="{mx}" cy="{my}" r="90" fill="url(#moonglow)"/>')
    p.append(f'<circle cx="{mx}" cy="{my}" r="38" fill="#f3e8ff"/>')
    p.append(f'<circle cx="{mx+16}" cy="{my-10}" r="34" fill="#1a0a33" opacity=".92"/>')
    # skyline (two layers)
    for layer, (col, base, hmin, hmax, wmin, wmax) in enumerate([
            ("#1e0d3a", 340, 60, 150, 40, 80), ("#120726", 340, 30, 110, 30, 70)]):
        x = 560 if layer == 0 else 600
        while x < W:
            w = random.randint(wmin, wmax); h = random.randint(hmin, hmax)
            p.append(f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" fill="{col}"/>')
            if layer == 1:  # windows on front buildings
                for wy in range(base - h + 12, base - 10, 16):
                    for wx in range(x + 7, x + w - 8, 12):
                        if random.random() < .28:
                            d = random.uniform(0, 6)
                            p.append(f'<rect class="win" style="animation-delay:{d:.1f}s" x="{wx}" y="{wy}" width="5" height="7" fill="#fbbf24" opacity=".9"/>')
            x += w + random.randint(0, 6)
    # owl on a roof post
    ox, oy = 905, 168
    p.append(f'<rect x="{ox-3}" y="{oy+62}" width="6" height="120" fill="#120726"/>')
    p.append(f'<rect x="{ox-34}" y="{oy+60}" width="68" height="6" rx="3" fill="#120726"/>')
    p.append(f'''<g class="float">
  <path d="M{ox-30},{oy} L{ox-24},{oy-22} L{ox-12},{oy-8} Z M{ox+30},{oy} L{ox+24},{oy-22} L{ox+12},{oy-8} Z" fill="#6d28d9"/>
  <ellipse cx="{ox}" cy="{oy+22}" rx="32" ry="40" fill="#6d28d9"/>
  <ellipse cx="{ox}" cy="{oy+34}" rx="20" ry="24" fill="#c4b5fd" opacity=".55"/>
  <circle cx="{ox-13}" cy="{oy+4}" r="12" fill="#fff"/><circle cx="{ox+13}" cy="{oy+4}" r="12" fill="#fff"/>
  <g class="blink"><circle cx="{ox-13}" cy="{oy+5}" r="5.5" fill="#1a0a33"/><circle cx="{ox+13}" cy="{oy+5}" r="5.5" fill="#1a0a33"/></g>
  <path d="M{ox-5},{oy+14} L{ox+5},{oy+14} L{ox},{oy+22} Z" fill="#fbbf24"/>
  <path d="M{ox-12},{oy+60} l-4,6 M{ox-8},{oy+60} l0,7 M{ox+8},{oy+60} l0,7 M{ox+12},{oy+60} l4,6" stroke="#fbbf24" stroke-width="3" stroke-linecap="round"/>
</g>''')
    p.append(f'<text x="{ox+44}" y="{oy-14}" font-family="{MONO}" font-size="15" fill="#c4b5fd" opacity=".85">// night owl mode: on</text>')
    # name
    p.append(f'<text x="60" y="130" font-family="{SANS}" font-size="64" font-weight="800" fill="url(#name)">{escape(NAME)}</text>')
    p.append(f'<text x="62" y="160" font-family="{MONO}" font-size="16" fill="#a78bfa" letter-spacing="3">\u265e  YOUR MOVES ARE PLANNED. SO ARE MINE.</text>')
    # typed lines: a clip rect grows like typing, cursor follows
    fs, cw = 22, 22 * .6  # monospace char width ~0.6em
    t0 = .6
    for i, line in enumerate(TYPED_LINES):
        y = 215 + i * 40
        wd = len(line) * cw + 4
        dur = len(line) * .055
        cid = f"c{i}"
        p.append(f'<clipPath id="{cid}"><rect x="58" y="{y-24}" height="34" width="0"><animate attributeName="width" from="0" to="{wd:.0f}" begin="{t0:.2f}s" dur="{dur:.2f}s" fill="freeze"/></rect></clipPath>')
        p.append(f'<text clip-path="url(#{cid})" x="60" y="{y}" font-family="{MONO}" font-size="{fs}" fill="#e9d5ff" xml:space="preserve">{escape(line)}</text>')
        last = i == len(TYPED_LINES) - 1
        # cursor: hidden until its line starts, moves with the text, hides after (except last line)
        vis = f'<set attributeName="opacity" to="1" begin="{t0:.2f}s"/>'
        if not last:
            vis += f'<set attributeName="opacity" to="0" begin="{t0+dur+.3:.2f}s"/>'
        p.append(f'<g opacity="0">{vis}<rect class="cur" x="60" y="{y-19}" width="11" height="24" fill="{PINK}"><animate attributeName="x" from="60" to="{60+wd:.0f}" begin="{t0:.2f}s" dur="{dur:.2f}s" fill="freeze"/></rect></g>')
        t0 += dur + .5
    p.append('</g>')
    p.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="none" stroke="{PURPLE}" stroke-opacity=".45" stroke-width="2"/>')
    p.append('</svg>')
    return "\n".join(p)


ABOUT = [  # (chess piece, phase, caption) -- the "about me" story, left to right
    ("\u265f\ufe0e", "OPENING", "HTML & CSS days"),
    ("\u265e\ufe0e", "MIDDLEGAME", "Full-stack, every day"),
    ("\u265b\ufe0e", "ENDGAME", "AI tools & automation"),
]


def about():
    W, H = 1200, 330
    xs, py = [200, 600, 1000], 150  # station centres
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-label="About me: ' + escape("; ".join(f"{a[1].title()}: {a[2]}" for a in ABOUT)) + '">']
    p.append(f'''<defs>
  <linearGradient id="sky2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b0618"/><stop offset="1" stop-color="#1b0b38"/></linearGradient>
  <linearGradient id="pc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f0abfc"/><stop offset="1" stop-color="{PURPLE}"/></linearGradient>
  <radialGradient id="halo"><stop offset="0" stop-color="{PURPLE}" stop-opacity=".55"/><stop offset="1" stop-color="{PURPLE}" stop-opacity="0"/></radialGradient>
  <pattern id="chk" width="20" height="20" patternUnits="userSpaceOnUse"><rect width="20" height="20" fill="#1e0d3a"/><rect width="10" height="10" fill="#2a1450"/><rect x="10" y="10" width="10" height="10" fill="#2a1450"/></pattern>
  <clipPath id="fr2"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>
<style>
  .tw{{animation:tw 3s ease-in-out infinite}} @keyframes tw{{0%,100%{{opacity:.2}}50%{{opacity:.9}}}}
  .pop{{opacity:0;transform-box:fill-box;transform-origin:center;animation:pop .8s cubic-bezier(.2,1.6,.4,1) forwards}}
  @keyframes pop{{from{{opacity:0;transform:scale(.4)}}to{{opacity:1;transform:scale(1)}}}}
  .pulse{{transform-box:fill-box;transform-origin:center;animation:pulse 3s ease-in-out infinite}}
  @keyframes pulse{{0%,100%{{transform:scale(1);opacity:.7}}50%{{transform:scale(1.15);opacity:1}}}}
  .rise{{animation:rise 4s linear infinite;opacity:0}}
  @keyframes rise{{0%{{opacity:0;transform:translateY(0)}}20%{{opacity:1}}100%{{opacity:0;transform:translateY(-70px)}}}}
  .spin{{transform-box:view-box;animation:spin 6s linear infinite}}
  @keyframes spin{{to{{transform:rotate(360deg)}}}}
  .spark{{transform-box:fill-box;transform-origin:center;animation:spark 2.4s ease-in-out infinite}}
  @keyframes spark{{0%,100%{{opacity:0;transform:scale(.3)}}50%{{opacity:1;transform:scale(1)}}}}
</style>''')
    p.append('<g clip-path="url(#fr2)">')
    p.append(f'<rect width="{W}" height="{H}" fill="url(#sky2)"/>')
    for _ in range(45):
        p.append(f'<circle class="tw" style="animation-delay:{random.uniform(0,3):.2f}s" cx="{random.uniform(0,W):.0f}" '
                 f'cy="{random.uniform(0,H):.0f}" r="{random.choice([.6,.9,1.2])}" fill="#fff"/>')
    p.append(f'<text x="40" y="44" font-family="{MONO}" font-size="14" fill="#a78bfa" letter-spacing="4">\u265e THE GAME SO FAR</text>')
    # the knight's path between stations (L-shaped hops), with a travelling spark
    path = f"M{xs[0]},{py} L{xs[0]+130},{py} L{xs[0]+130},{py-55} L{xs[1]-130},{py-55} L{xs[1]-130},{py} L{xs[1]},{py} " \
           f"L{xs[1]+130},{py} L{xs[1]+130},{py+55} L{xs[2]-130},{py+55} L{xs[2]-130},{py} L{xs[2]},{py}"
    p.append(f'<path id="kp" d="{path}" fill="none" stroke="{PURPLE}" stroke-opacity=".5" stroke-width="2" stroke-dasharray="6 8">'
             f'<animate attributeName="stroke-dashoffset" from="0" to="-28" dur="1.2s" repeatCount="indefinite"/></path>')
    p.append(f'<circle r="6" fill="{PINK}"><animateMotion dur="5s" repeatCount="indefinite" begin="1.8s"><mpath href="#kp"/></animateMotion></circle>')
    p.append(f'<circle r="14" fill="{PINK}" opacity=".25"><animateMotion dur="5s" repeatCount="indefinite" begin="1.8s"><mpath href="#kp"/></animateMotion></circle>')
    for i, (piece, phase, cap) in enumerate(ABOUT):
        x, d = xs[i], 0.3 + i * 0.45
        p.append(f'<g class="pop" style="animation-delay:{d:.2f}s">')
        p.append(f'<circle class="pulse" cx="{x}" cy="{py}" r="95" fill="url(#halo)"/>')
        p.append(f'<rect x="{x-58}" y="{py-58}" width="116" height="116" rx="22" fill="url(#chk)" stroke="{PURPLE}" stroke-width="2" stroke-opacity=".8"/>')
        p.append(f'<text x="{x}" y="{py+30}" text-anchor="middle" font-size="84" fill="url(#pc)">{piece}</text>')
        p.append(f'<text x="{x}" y="{py+104}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="#a78bfa" letter-spacing="4">{phase}</text>')
        p.append(f'<text x="{x}" y="{py+134}" text-anchor="middle" font-family="{SANS}" font-size="22" font-weight="700" fill="#f3e8ff">{escape(cap)}</text>')
        p.append('</g>')
    # little scenes around each piece
    ox = xs[0]  # opening: code tags floating up
    for k, (tag, dx) in enumerate([("</>", -88), ("{ }", 84), ("<h1>", -70), ("css", 92)]):
        p.append(f'<text class="rise" style="animation-delay:{k*1:.1f}s" x="{ox+dx}" y="{py+40}" text-anchor="middle" '
                 f'font-family="{MONO}" font-size="15" fill="{CYAN}">{escape(tag)}</text>')
    mx = xs[1]  # middlegame: front-end and back-end dots orbiting the knight
    for k, (col, r) in enumerate([(CYAN, 80), (PINK, 80), ("#fbbf24", 80)]):
        p.append(f'<g style="transform-origin:{mx}px {py}px;animation:spin 6s linear infinite;animation-delay:-{k*2}s">'
                 f'<circle cx="{mx+r}" cy="{py}" r="6" fill="{col}"/></g>')
    qx = xs[2]  # endgame: AI sparkles around the queen
    for k, (dx, dy, s) in enumerate([(-80, -50, 18), (78, -40, 14), (-70, 50, 12), (86, 46, 20), (0, -84, 14)]):
        p.append(f'<text class="spark" style="animation-delay:{k*0.45:.2f}s" x="{qx+dx}" y="{py+dy}" text-anchor="middle" '
                 f'font-size="{s}" fill="#fde68a">\u2726</text>')
    p.append('</g>')
    p.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="none" stroke="{PURPLE}" stroke-opacity=".45" stroke-width="2"/>')
    p.append('</svg>')
    return "\n".join(p)


def card(c):
    W, H = 400, 200
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(c["title"])} project">']
    p.append(f'''<defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PURPLE}"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#150a2b"/><stop offset="1" stop-color="#0b0618"/></linearGradient></defs>
<style>.g{{animation:g 4s ease-in-out infinite}}@keyframes g{{0%,100%{{stroke-opacity:.5}}50%{{stroke-opacity:1}}}}</style>''')
    p.append(f'<rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="16" fill="url(#bg)"/>')
    p.append(f'<rect class="g" x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="16" fill="none" stroke="url(#b)" stroke-width="2"/>')
    p.append(f'<text x="24" y="50" font-size="28">{c["icon"]}</text>')
    p.append(f'<text x="64" y="47" font-family="{SANS}" font-size="24" font-weight="700" fill="#f3e8ff">{escape(c["title"])}</text>')
    p.append(f'<text x="{W-24}" y="45" text-anchor="end" font-family="{MONO}" font-size="13" fill="#a78bfa">view repo \u2192</text>')
    for i, ln in enumerate(c["lines"]):
        p.append(f'<text x="24" y="{86+i*22}" font-family="{SANS}" font-size="15" fill="#d8cdf0">{escape(ln)}</text>')
    x = 24
    for pill in c["pills"]:
        w = len(pill) * 7.6 + 20
        p.append(f'<rect x="{x}" y="160" width="{w:.0f}" height="24" rx="12" fill="{PURPLE}" fill-opacity=".18" stroke="{PURPLE}" stroke-opacity=".6"/>')
        p.append(f'<text x="{x+w/2:.0f}" y="176" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#e9d5ff">{escape(pill)}</text>')
        x += w + 8
    p.append('</svg>')
    return "\n".join(p)


def footer():
    W, H, S = 1200, 90, 30  # chess strip: 40 x 3 squares of 30px
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="A knight hopping across a chessboard">']
    p.append('<defs><linearGradient id="f" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity="1"/><stop offset=".08" stop-color="#fff"/><stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient><mask id="m"><rect width="1200" height="90" fill="url(#f)"/></mask></defs>')
    p.append('<g mask="url(#m)">')
    for r in range(3):
        for col in range(W // S):
            fill = "#2a1450" if (r + col) % 2 == 0 else "#120726"
            p.append(f'<rect x="{col*S}" y="{r*S}" width="{S}" height="{S}" fill="{fill}"/>')
    # knight hops in L-shapes left to right, then loops
    # each hop = 2 squares right + 1 row up/down (a real knight move)
    rows = [1, 0, 1, 2]
    pts = [(45 + i * 60, rows[i % 4] * S + 24) for i in range((W - 60) // 60)]
    n, step = len(pts), 0.6
    total = n * step
    vals = ";".join(f"{x} {y}" for x, y in pts)
    # squares the knight lands on glow, then fade (one animation per full lap)
    for i, (x, y) in enumerate(pts):
        a, b = i / n, min((i + 2) / n, 1)
        p.append(f'<rect x="{x-15}" y="{y-24}" width="30" height="30" fill="{PURPLE}" opacity="0">'
                 f'<animate attributeName="opacity" values="0;0;.5;0;0" keyTimes="0;{a:.4f};{a+0.0001:.4f};{b:.4f};1" dur="{total:.1f}s" repeatCount="indefinite"/></rect>')
    p.append(f'<text font-size="26" text-anchor="middle" dominant-baseline="auto" fill="#f0abfc" transform="translate({pts[0][0]} {pts[0][1]})">\u265e'
             f'<animateTransform attributeName="transform" type="translate" values="{vals}" dur="{total:.1f}s" calcMode="discrete" repeatCount="indefinite"/></text>')
    p.append('</g></svg>')
    return "\n".join(p)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    files = {"header.svg": header(), "about.svg": about(), "footer.svg": footer()}
    for c in CARDS:
        files[c["file"]] = card(c)
    for name, svg in files.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
            fh.write(svg)
        print("wrote", name, len(svg), "bytes")
