"""Draws the live numbers card (stats.svg) for Tarek's profile README.

GitHub Actions runs this every night (see .github/workflows/snake.yml).
It asks GitHub for your contribution history and draws:
  - 6 big numbers: contributions this year, all-time, current streak,
    longest streak, pull requests, best day
  - a bar chart of your last 52 weeks

Run it yourself:
  python3 stats.py out.svg            needs GH_TOKEN and LOGIN env variables
  python3 stats.py out.svg --demo     uses made-up numbers (to preview the look)
"""
import datetime as dt, json, os, random, sys, urllib.request

PURPLE, PINK, CYAN = "#a855f7", "#ec4899", "#22d3ee"
SANS = "'Segoe UI',-apple-system,BlinkMacSystemFont,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"


# ----------------------------- getting the data ----------------------------
def gql(query, variables):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {os.environ['GH_TOKEN']}", "Content-Type": "application/json"})
    out = json.load(urllib.request.urlopen(req, timeout=30))
    if "errors" in out:
        raise SystemExit(out["errors"])
    return out["data"]


def fetch(login):
    """Returns (list of (date, count) for every day ever, PR count, PR label).

    PRs: GitHub's built-in Actions token can only see PUBLIC pull requests.
    If you add your own token as the repo secret STATS_TOKEN (USING_PAT=true),
    private/organization PRs are counted too, for the last 52 weeks."""
    first = gql("""query($l:String!){user(login:$l){pullRequests{totalCount}
                 contributionsCollection{contributionYears totalPullRequestContributions}}}""", {"l": login})["user"]
    days = {}
    for year in first["contributionsCollection"]["contributionYears"]:
        cal = gql("""query($l:String!,$f:DateTime,$t:DateTime){user(login:$l){
                     contributionsCollection(from:$f,to:$t){contributionCalendar{
                     weeks{contributionDays{date contributionCount}}}}}}""",
                  {"l": login, "f": f"{year}-01-01T00:00:00Z", "t": f"{year}-12-31T23:59:59Z"})
        for w in cal["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]:
            for d in w["contributionDays"]:
                days[d["date"]] = d["contributionCount"]
    if os.environ.get("USING_PAT") == "true":
        # Search finds every PR you authored in repos the token can see (work/org repos included);
        # the contribution count is a second opinion. We take the bigger one.
        since = (dt.date.today() - dt.timedelta(days=364)).isoformat()
        found = gql("""query($q:String!){search(query:$q,type:ISSUE,first:1){issueCount}}""",
                    {"q": f"author:{login} is:pr created:>={since}"})["search"]["issueCount"]
        contrib = first["contributionsCollection"]["totalPullRequestContributions"]
        print(f"PRs last 52 weeks: search={found} contributions={contrib}")
        prs, label = max(found, contrib), "PRs \u00b7 52 weeks"
    else:
        prs, label = first["pullRequests"]["totalCount"], "pull requests"
    return sorted(days.items()), prs, label


def demo():
    today = dt.date.today()
    days = [((today - dt.timedelta(i)).isoformat(), max(0, int(random.gauss(3, 3)))) for i in range(700)]
    return sorted(days), 51, "pull requests"


# ----------------------------- the numbers ---------------------------------
def numbers(days, prs, prlabel):
    today = dt.date.today().isoformat()
    days = [(d, c) for d, c in days if d <= today]
    counts = [c for _, c in days]
    year = sum(counts[-365:])
    alltime = sum(counts)
    longest = run = 0
    for c in counts:
        run = run + 1 if c else 0
        longest = max(longest, run)
    cur, i = 0, len(counts) - 1
    if i >= 0 and counts[i] == 0:  # today not started yet: streak still alive
        i -= 1
    while i >= 0 and counts[i]:
        cur += 1; i -= 1
    best = max(counts) if counts else 0
    last = counts[-364:]
    weeks = [sum(last[k:k + 7]) for k in range(0, len(last), 7)]
    return dict(year=year, alltime=alltime, cur=cur, longest=longest, prs=prs, prlabel=prlabel, best=best), weeks


# ----------------------------- the drawing ---------------------------------
def fmt(n):
    return f"{n:,}"


def svg(n, weeks):
    W, H = 1200, 300
    tiles = [("\U0001F525", fmt(n["year"]), "this year"),
             ("\u2728", fmt(n["alltime"]), "all time"),
             ("\u26A1", f'{n["cur"]}d', "current streak"),
             ("\U0001F3C6", f'{n["longest"]}d', "longest streak"),
             ("\U0001F500", fmt(n["prs"]), n["prlabel"]),
             ("\U0001F4A5", fmt(n["best"]), "best day")]
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         f'aria-label="{n["year"]} contributions this year, {n["alltime"]} all time, {n["cur"]} day streak">']
    p.append(f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#150a2b"/><stop offset="1" stop-color="#0b0618"/></linearGradient>
<linearGradient id="num" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{PURPLE}"/><stop offset=".5" stop-color="{PINK}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>
<linearGradient id="bar" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#6d28d9"/><stop offset="1" stop-color="{PINK}"/></linearGradient>
</defs>
<style>
 .up{{opacity:0;animation:up .7s ease-out forwards}}
 @keyframes up{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:translateY(0)}}}}
 .grow{{transform-box:fill-box;transform-origin:bottom;transform:scaleY(0);animation:grow .8s ease-out forwards}}
 @keyframes grow{{to{{transform:scaleY(1)}}}}
</style>''')
    p.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="url(#bg)" stroke="{PURPLE}" stroke-opacity=".45" stroke-width="2"/>')
    tw = (W - 80) / 6
    for i, (icon, big, small) in enumerate(tiles):
        cx = 40 + tw * i + tw / 2
        d = 0.15 * i
        p.append(f'<g class="up" style="animation-delay:{d:.2f}s">'
                 f'<text x="{cx:.0f}" y="62" text-anchor="middle" font-size="26">{icon}</text>'
                 f'<text x="{cx:.0f}" y="118" text-anchor="middle" font-family="{SANS}" font-size="46" font-weight="800" fill="url(#num)">{big}</text>'
                 f'<text x="{cx:.0f}" y="146" text-anchor="middle" font-family="{MONO}" font-size="14" fill="#a78bfa" letter-spacing="1">{small.upper()}</text></g>')
        if i:
            p.append(f'<line x1="{40+tw*i:.0f}" y1="40" x2="{40+tw*i:.0f}" y2="150" stroke="{PURPLE}" stroke-opacity=".2"/>')
    # 52-week bar chart
    top, bottom, left, right = 180, 270, 40, W - 40
    mx = max(weeks) or 1
    bw = (right - left) / max(len(weeks), 1)
    for i, w in enumerate(weeks):
        h = max(2, (bottom - top) * w / mx)
        p.append(f'<rect class="grow" style="animation-delay:{0.9 + i*0.015:.3f}s" x="{left + i*bw + 1.5:.1f}" y="{bottom-h:.1f}" '
                 f'width="{bw-3:.1f}" height="{h:.1f}" rx="2" fill="url(#bar)"/>')
    p.append(f'<line x1="{left}" y1="{bottom+.5}" x2="{right}" y2="{bottom+.5}" stroke="{PURPLE}" stroke-opacity=".35"/>')
    stamp = dt.date.today().strftime("%b %-d, %Y")
    p.append(f'<text x="{right}" y="{H-12}" text-anchor="end" font-family="{MONO}" font-size="11" fill="#6b5b95">last 52 weeks \u00b7 updated {stamp}</text>')
    p.append('</svg>')
    return "\n".join(p)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "stats.svg"
    days, prs, prlabel = demo() if "--demo" in sys.argv else fetch(os.environ["LOGIN"])
    n, weeks = numbers(days, prs, prlabel)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    open(out, "w", encoding="utf-8").write(svg(n, weeks))
    print("wrote", out, n)
