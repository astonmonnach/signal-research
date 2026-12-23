"""Public calls: the conviction track record. Not trades, so capital doesn't matter.

A call is a stock we commit to publicly and keep, no matter what, until its own pre-stated exit
rule closes it. Calls are append-only: never edit or delete a row; closing a call only fills the
exit columns. Every call is marked from the next session's open after it was posted, on a
standard $1,000 notional, against a benchmark (IWM for swing calls, SPY for long-term calls) and a
named control ticker.

Run:  python calls/build_calls.py            -> calls/README.md (the public record), calls/marks.csv
      python calls/build_calls.py --post ID  -> prints the facts block for an X post (you write the post)
      python calls/build_calls.py --announce -> also posts new and newly closed calls to Discord #calls (once each)
      python calls/build_calls.py --weekly   -> Fridays: calls/weekly/<date>.md and the X thread for the weekly scoreboard

calls/CALLS.csv columns:
  id, posted_utc, ticker, direction (+1 long / -1 short), thesis, dossier, invalidation_close
  (exit if a daily close crosses it), review_date (exit at that day's close), control,
  conviction (1-3), source (where it was posted: X url or 'repo'), exit_date, exit_price, exit_reason,
  horizon (swing / long), benchmark (IWM default; SPY for long-term)
"""
import csv, json, math, sys, time, urllib.request, datetime as dt
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parents[1]
CALLS = ROOT / "calls/CALLS.csv"
NOTIONAL = 1000.0
_cache = {}
SETTLED_HOUR = 20   # New York. Rule 2026-12-01, see settled()


def settled(b, ny):
    """Drop today's bar until it is settled. Rule 2026-11-24 (NAUT): a run during the session must not treat a live
    price as a close. Rule 2026-12-01 (ZONE): nor must a run just after it. 38 minutes after the 27 Nov 2026 early
    close Yahoo still showed ZONE at 3.50 (final 3.55) and CABO at 2.01 (final 2.07); early ZONE and TE prices went
    into X posts. 20:00 New York is the end of after-hours trading (a cautious choice: when Yahoo settles isn't known;
    the 22:23 New York run that night had the final prices)."""
    if b and b[-1][0] == ny.date() and ny.hour < SETTLED_HOUR:
        return b[:-1]
    return b


HOLES = {}   # ticker -> session open times Yahoo returned with no prices and no Massive file could fill


def raw_bar(t, d):
    """Rule 2026-12-23 (DEI): Yahoo returned the 22 Dec 2026 bar with empty prices for every ticker, the empty bar was
    dropped, and #25 DEI (posted 21 Dec) was about to enter at the 23 Dec open instead of the 22 Dec open.
    An empty Yahoo bar is filled from the Massive unadjusted daily file for that date, if one is on disk and its close
    and the ticker has no split in ledger/corporate_actions.csv within 30 days (the file is unadjusted, so a split
    could slip in); otherwise it stays a hole. A price test can't do this job: MEDS really fell 37% that day."""
    p = ROOT / f"research/runners/work/raw/{d}.csv"
    if not p.exists():
        return None, None
    ca = ROOT / "ledger/corporate_actions.csv"
    if ca.exists() and any(r["ticker"] == t and r["kind"] == "split" and abs((dt.date.fromisoformat(r["ex_date"]) - d).days) <= 30
                           for r in csv.DictReader(open(ca, encoding="utf-8"))):
        return None, None
    for r in csv.DictReader(open(p, encoding="utf-8")):
        if r["T"] == t:
            o, c = float(r["o"]), float(r["c"])
            print(f"{t}: Yahoo bar for {d} was empty, filled from the Massive daily file (o {o}, c {c})", file=sys.stderr)
            return o, c
    return None, None


def bars(t):
    if t in _cache: return _cache[t]
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{t}?range=1y&interval=1d"
    try:
        r = json.load(urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=20))["chart"]["result"][0]
        q = r["indicators"]["quote"][0]
        # Yahoo stamps each daily bar at that session's open (09:30 New York, in UTC), kept as `opened`.
        b = []
        for ts, o, c in zip(r["timestamp"], q["open"], q["close"]):
            opened = dt.datetime.fromtimestamp(ts, dt.UTC)
            if not (o and c):
                o, c = raw_bar(t, opened.date())
            if o and c:
                b.append((opened.date(), o, c, opened))
            else:
                HOLES.setdefault(t, []).append(opened)
    except Exception:
        b = []
    from zoneinfo import ZoneInfo
    b = settled(b, dt.datetime.now(ZoneInfo("America/New_York")))
    b = split_adjust(t, b)
    _cache[t] = b; time.sleep(0.2)
    return b


def split_adjust(t, b):
    """Yahoo can lag a split by days, which fakes a huge move (ITA's 3-for-1 on 5 Nov 2026 read as -67%).
    Splits in ledger/corporate_actions.csv (kind split, ratio = new shares per old; 0.1 for a 1-for-10
    reverse split) rescale the earlier bars, unless Yahoo has already adjusted them. Any other overnight
    gap of 2.5x either way is flagged so a missing split can't trip an invalidation close unseen."""
    p = ROOT / "ledger/corporate_actions.csv"
    splits = {}
    if p.exists():
        splits = {dt.date.fromisoformat(r["ex_date"]): float(r["ratio"]) for r in csv.DictReader(open(p, encoding="utf-8"))
                  if r["ticker"] == t and r["kind"] == "split"}
    # A split applies at the first bar on or after its ex-date: Yahoo can skip the ex-date itself
    # (NCT's 16 Nov 2026 bar was empty, so the old exact-date match never fired). Rescale the earlier
    # bars when the overnight gap sits nearer the split ratio than 1 (log distance), i.e. Yahoo hasn't.
    first_after = {}
    for ex, k in splits.items():
        i = next((j for j in range(1, len(b)) if b[j][0] >= ex), None)
        if i is not None:
            first_after[i] = k
    for i in range(1, len(b)):
        d, o = b[i][0], b[i][1]
        gap = b[i - 1][2] / o
        if i in first_after:
            k = first_after[i]
            if abs(math.log(gap) - math.log(k)) < abs(math.log(gap)):
                b = [(x[0], x[1] / k, x[2] / k, x[3]) for x in b[:i]] + b[i:]
        elif gap >= 2.5 or gap <= 0.4:
            print(f"WARNING {t} {d}: overnight gap x{gap:.2f}; if it's a split, add it to ledger/corporate_actions.csv", file=sys.stderr)
    return b


def split_factor_after(t, since):
    """Product of split ratios (new shares per old) for `t` with an ex-date after `since`, from
    ledger/corporate_actions.csv. 0.125 for a 1-for-8 reverse split, so a price level set before it
    is divided by the factor to read in today's share terms."""
    p = ROOT / "ledger/corporate_actions.csv"
    k = 1.0
    if p.exists():
        for r in csv.DictReader(open(p, encoding="utf-8")):
            if r["ticker"] == t and r["kind"] == "split" and dt.date.fromisoformat(r["ex_date"]) > since:
                k *= float(r["ratio"])
    return k


def mark(call):
    """Entry = next session's open after posting; exit by rule (invalidation close / review date) or still open."""
    posted = dt.datetime.fromisoformat(call["posted_utc"].replace("Z", "+00:00"))
    # Entry is the first session that OPENS after the post: posted pre-market enters that morning,
    # posted mid-session or after the close enters the next day. Never a price seen before posting.
    b = [x[:3] for x in bars(call["ticker"]) if x[3] >= posted]
    ctl = {d: (o, c) for d, o, c, _ in bars(call["control"] or "IWM")}
    bench = call.get("benchmark") or "IWM"
    mkt = {d: (o, c) for d, o, c, _ in bars(bench)}
    after = b
    # Rule 2026-12-23: never enter at a later open because the real entry session came back empty.
    holes = [h for h in HOLES.get(call["ticker"], []) if h >= posted and (not after or h < bars(call["ticker"])[-len(after)][3])]
    if holes:
        print(f"WARNING #{call['id']} {call['ticker']}: entry session {holes[0].date()} has no prices from Yahoo or Massive; "
              "left pending. Add research/runners/work/raw/<date>.csv (Massive grouped daily) and rerun.", file=sys.stderr)
        return dict(call, status=f"pending (entry session {holes[0].date()} missing)")
    if not after:
        return dict(call, status="pending (enters next open)")
    ed, eo, _ = after[0]
    d_dir = int(call["direction"])
    exit_d, exit_p, reason = None, None, ""
    if call.get("exit_date"):
        exit_d, exit_p, reason = dt.date.fromisoformat(call["exit_date"]), float(call["exit_price"]), call["exit_reason"]
    else:
        inv = float(call["invalidation_close"]) if call.get("invalidation_close") else None
        # Bars come back in today's share terms (split_adjust), so a split after the call was posted must
        # rescale its invalidation level too, or a reverse split fakes a stop-out (rule 2026-11-17, NCT:
        # the 8-for-1 of 16 Nov read $9.62 against the unadjusted $1.75 instead of $14.00).
        if inv is not None:
            inv /= split_factor_after(call["ticker"], posted.date())
        rev = dt.date.fromisoformat(call["review_date"]) if call.get("review_date") else None
        if call.get("horizon") == "up1":
            # Rule UP1 (ledger/PREREG_UP1.md, 24 Nov 2026), on closing prices: out at -10% from entry; out at the
            # research ceiling (column `target`) if one was stated; once a close is 20%+ up, out on a close 10% below
            # the highest close; otherwise out at the review date (20 trading days).
            tgt = float(call["target"]) if call.get("target") else None
            if tgt is not None:
                tgt /= split_factor_after(call["ticker"], posted.date())
            top = eo
            for d, o, c in after:
                top = max(top, c)
                if c <= eo * 0.90:
                    exit_d, exit_p, reason = d, c, f"stop: close {c:.2f} is 10% or more below entry {eo:.2f}"; break
                if tgt is not None and c >= tgt:
                    exit_d, exit_p, reason = d, c, f"research ceiling: close {c:.2f} vs target {tgt:.2f}"; break
                if top >= eo * 1.20 and c <= top * 0.90:
                    exit_d, exit_p, reason = d, c, f"trailing exit: close {c:.2f}, 10% below the {top:.2f} high close"; break
                if rev and d >= rev:
                    exit_d, exit_p, reason = d, c, "review date reached"; break
            after_rule = True
        else:
            after_rule = False
        for d, o, c in ([] if after_rule else after):
            if inv is not None and ((d_dir > 0 and c < inv) or (d_dir < 0 and c > inv)):
                exit_d, exit_p, reason = d, c, f"invalidation close {c:.2f} vs {inv:.2f}"; break
            if rev and d >= rev:
                exit_d, exit_p, reason = d, c, "review date reached"; break
    end_d, end_p = (exit_d, exit_p) if exit_d else (after[-1][0], after[-1][2])
    ret = d_dir * (end_p / eo - 1) * 100
    def ctl_ret(series):
        if ed in series and end_d in series:
            return (series[end_d][1] / series[ed][0] - 1) * 100
        return None
    r_mkt, r_ctl = ctl_ret(mkt), ctl_ret(ctl)
    return dict(call, entry_date=ed.isoformat(), entry=round(eo, 4), end_date=end_d.isoformat(), end_price=round(end_p, 4),
                ret_pct=round(ret, 2), pnl_usd=round(NOTIONAL * ret / 100, 2),
                bench=bench, bench_pct=None if r_mkt is None else round(r_mkt, 2),
                excess_bench=None if r_mkt is None else round(ret - d_dir * r_mkt, 2),
                control_pct=None if r_ctl is None else round(r_ctl, 2),
                excess_control=None if r_ctl is None else round(ret - d_dir * r_ctl, 2),
                days=(end_d - ed).days, status="closed: " + reason if exit_d else "open")


def side_label(c):
    """UP for a +1 call, DOWN for a -1 call (the trader's labels from 23 Nov 2026; a cash account can't short, so a
    DOWN call means 'don't buy', rule 2026-10-23)."""
    return ("UP" if int(c["direction"]) > 0 else "DOWN") + (" (long-term)" if c.get("horizon") == "long" else "")


def post_text(c, link=False):  # no repo link in X posts unless asked (rule 2026-11-24, privacy)
    side = side_label(c)
    inv = f"Exit if it closes {'below' if int(c['direction']) > 0 else 'above'} ${c['invalidation_close']} · " if c.get("invalidation_close") else ""
    return (f"CALL #{c['id']} · {side} ${c['ticker']}\nThesis: {c['thesis']}\n{inv}review {c['review_date']}\n"
            f"Measured from the next open vs ${c.get('benchmark') or 'IWM'} and ${c['control']}."
            + (" Every call stays on the public record: github.com/astonmonnach/signal-research/tree/main/calls" if link else ""))


def announce(rows, marked):
    """Post each new call, and each call that has just closed, to Discord #calls once (calls/announced.json)."""
    sys.path.insert(0, str(ROOT / "briefing"))
    import notify
    if not notify.has_own_channel("calls"):
        print("announce: no #calls webhook, nothing sent"); return
    path = ROOT / "calls/announced.json"
    done = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"opened": [], "closed": []}
    for c in rows:
        if c["id"] not in done["opened"] and notify.send("**NEW CALL**\n" + post_text(c, link=False), "calls"):
            done["opened"].append(c["id"])
    for m in marked:
        if m.get("status", "").startswith("closed") and m["id"] not in done["closed"]:
            msg = (f"**CALL #{m['id']} CLOSED** · {m['ticker']} {fmt(m['ret_pct'])} (${m['pnl_usd']:+,.2f} on ${NOTIONAL:,.0f}), "
                   f"{fmt(m['excess_bench'])} vs {m['bench']}, {fmt(m['excess_control'])} vs {m['control']} · {m['status'][8:]}")
            if notify.send(msg, "calls"):
                done["closed"].append(m["id"])
    path.write_text(json.dumps(done, indent=1), encoding="utf-8")


def fmt(v, suf="%"):
    return "" if v in (None, "") else f"{float(v):+.1f}{suf}"


# On X these cashtags open a crypto token, so the weekly thread writes them without the $.
NOT_CASHTAG = {"NCT"}


def tag(t):
    return t if t in NOT_CASHTAG else "$" + t


def weekly(marked):
    """Friday scoreboard: calls/weekly/<last session>.md plus an X thread (each post under 280 characters)."""
    live = [m for m in marked if "ret_pct" in m]
    asof = max(dt.date.fromisoformat(m["end_date"]) for m in live)
    wk = asof - dt.timedelta(days=7)
    opn = [m for m in live if m["status"] == "open"]
    closed = [m for m in live if m["status"].startswith("closed")]
    xs = [m["excess_bench"] for m in live if m.get("excess_bench") is not None]
    cs = [m["excess_control"] for m in live if m.get("excess_control") is not None]
    stock = lambda m: m["ret_pct"] * int(m["direction"])  # the stock's own move since entry

    def line(m):
        state = ("right" if m["ret_pct"] > 0 else "wrong") + (" so far" if m["status"] == "open" else ", closed")
        return (f"#{m['id']} {side_label(m).split()[0]} {tag(m['ticker'])}: stock {fmt(stock(m))}, "
                f"{fmt(m['excess_bench'], ' pts')} vs {tag(m['bench'])}, {state}")

    def to_line(m):
        """How far the price must move to hit the invalidation close (positive = room left)."""
        # The exit line was set in pre-split share terms; prices are split-adjusted (rule 2026-11-21, NCT).
        posted = dt.datetime.fromisoformat(m["posted_utc"].replace("Z", "+00:00")).date()
        inv, p = float(m["invalidation_close"]) / split_factor_after(m["ticker"], posted), m["end_price"]
        return (inv / p - 1) * 100 if int(m["direction"]) < 0 else (1 - inv / p) * 100

    new = [m for m in live if dt.date.fromisoformat(m["entry_date"]) > wk]
    shut = [m for m in closed if dt.date.fromisoformat(m["end_date"]) > wk]
    near = sorted((m for m in opn if m.get("invalidation_close")), key=to_line)[:3]
    due = [m for m in opn if m.get("review_date") and asof < dt.date.fromisoformat(m["review_date"]) <= asof + dt.timedelta(days=7)]
    young = sum(1 for m in live if m["days"] < 28)
    day = f"{asof.day} {asof:%b}"

    head = (f"Weekly scoreboard, w/e {day}: {len(live)} public calls, {len(opn)} open, {len(closed)} closed "
            f"({sum(m['ret_pct'] > 0 for m in closed)} right, {sum(m['ret_pct'] <= 0 for m in closed)} wrong). "
            f"Average vs {tag('IWM')} {fmt(mean(xs), ' pts')}, beat it {sum(x > 0 for x in xs)}/{len(xs)}. "
            f"Vs each call's control {fmt(mean(cs), ' pts')}. {young} of {len(live)} are under 4 weeks old. Losers stay up.")
    def pack(items, sep, limit=280):
        """Join items into posts of at most `limit` characters, never emitting an empty post (27 Nov 2026: the old
        loop emitted an empty post and a 380-character 'Closed this week' line once four calls closed in a week)."""
        out, cur = [], ""
        for s in items:
            if cur and len(cur) + len(sep) + len(s) > limit:
                out.append(cur); cur = ""
            cur = cur + sep + s if cur else s
        if cur:
            out.append(cur)
        return out

    thread = [head] + pack([line(m) for m in live], "\n", 270)
    week = []
    if shut:
        items = [f"{tag(m['ticker'])}, call {fmt(m['ret_pct'])} ({m['status'][8:]})" for m in shut]
        week += pack(["Closed this week: " + items[0]] + items[1:], "; ")
    if new: week.append("New this week: " + ", ".join(f"#{m['id']} {tag(m['ticker'])}" for m in new) + ".")
    if near: week.append("Closest to the exit line: " + ", ".join(f"{tag(m['ticker'])} {to_line(m):.0f}% away" for m in near) + ".")
    thread += pack(week, " ")
    thread.append("DOWN-call stocks usually fall, so the real test is each call vs its control. "
                  "Every call stays up, losers included.")
    assert all(len(t) <= 280 for t in thread), [len(t) for t in thread]

    L = [f"# Weekly scoreboard: week ending {asof:%a %d %b %Y}", "",
         f"- Calls: **{len(live)}** · open {len(opn)} · closed {len(closed)} "
         f"({sum(m['ret_pct'] > 0 for m in closed)} right, {sum(m['ret_pct'] <= 0 for m in closed)} wrong)",
         f"- Average vs the market: **{fmt(mean(xs), ' pts')}** · beat it {sum(x > 0 for x in xs)}/{len(xs)}",
         f"- Average vs each call's control: **{fmt(mean(cs), ' pts')}** · beat it {sum(x > 0 for x in cs)}/{len(cs)}",
         f"- {young} of {len(live)} calls are under 4 weeks old; judge the record after 20+ closed calls (rule 5).", "",
         "## This week", ""] + [f"- {w}" for w in week[:-1]] + \
        ([f"- Review dates in the next 7 days: " + ", ".join(f"{m['ticker']} {m['review_date']}" for m in due)] if due else []) + \
        ["", "## Every call", "", "| # | call | entry | now / exit | stock | vs market | vs control | to exit line | status |",
         "|---|---|---|---|---|---|---|---|---|"]
    for m in live:
        dist = f"{to_line(m):.0f}%" if m["status"] == "open" and m.get("invalidation_close") else ""
        L.append(f"| {m['id']} | {side_label(m)} {m['ticker']} | ${m['entry']:.2f} ({m['entry_date']}) | ${m['end_price']:.2f} | "
                 f"{fmt(stock(m))} | {fmt(m['excess_bench'], ' pts')} | {fmt(m['excess_control'], ' pts')} ({m['control']}) | {dist} | {m['status']} |")
    L += ["", "## X thread", ""] + [f"```\n{t}\n```" for t in thread] + [""]
    out = ROOT / f"calls/weekly/{asof}.md"
    out.parent.mkdir(exist_ok=True)
    out.write_text("\n".join(L), encoding="utf-8")
    print("\n\n".join(thread))
    print(f"\nweekly -> {out.relative_to(ROOT)}")


def main():
    rows = list(csv.DictReader(open(CALLS, encoding="utf-8"))) if CALLS.exists() else []
    if "--post" in sys.argv:
        cid = sys.argv[sys.argv.index("--post") + 1]
        # rule 2026-11-01: the post is written only from claims whose quotes check out in the filings
        import check_evidence as ev
        evid = ev.load(int(cid))
        if evid is None and int(cid) >= ev.FIRST_ID:
            sys.exit(f"call {cid}: no calls/evidence/{cid}.csv; write it and run python calls/check_evidence.py {cid}")
        bad = ev.problems(int(cid), evid) if evid else []
        if bad:
            sys.exit("\n".join(["evidence problems, fix before posting:"] + bad))
        print(post_text(next(r for r in rows if r["id"] == cid)))
        if evid:
            print("\nVerified claims (write the post from these only):")
            for c in dict.fromkeys(r["claim"] for r in evid):
                fixes = [r["note"] for r in evid if r["claim"] == c and r.get("note", "").startswith("CORRECTION")]
                print("-", c + (f"  [{'; '.join(fixes)}]" if fixes else ""))
        return
    marked = [mark(r) for r in rows]
    live = [m for m in marked if "ret_pct" in m]
    with open(ROOT / "calls/marks.csv", "w", newline="", encoding="utf-8") as f:
        cols = ["id", "posted_utc", "ticker", "direction", "horizon", "entry_date", "entry", "end_date", "end_price", "ret_pct",
                "pnl_usd", "bench", "bench_pct", "excess_bench", "control", "control_pct", "excess_control", "days", "status"]
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(marked)
    xs = [m["excess_bench"] for m in live if m.get("excess_bench") is not None]
    t = (mean(xs) / (stdev(xs) / len(xs) ** 0.5)) if len(xs) >= 3 and stdev(xs) > 0 else None
    L = ["# Public calls: the track record", "",
         "Every stock we commit to publicly. **Append-only:** calls are never edited or deleted, losers stay. Each one is marked "
         f"from the **next session's open** after it was posted, on a standard **${NOTIONAL:,.0f}** notional, against the market "
         "(**IWM** for swing calls, **SPY** for long-term calls) and a "
         "named control stock, and closed only by its own pre-stated rule (an invalidation close or the review date). "
         "These are research calls, not trades or advice.", "",
         "## Scoreboard", "",
         f"- Calls: **{len(rows)}** · marked: {len(live)} · open: {sum(1 for m in live if m['status'] == 'open')} · "
         f"closed: {sum(1 for m in live if m['status'].startswith('closed'))}",
         f"- Total P&L on ${NOTIONAL:,.0f} per call: **${sum(m['pnl_usd'] for m in live):+,.2f}**",
         f"- Average vs the market: **{fmt(mean(xs)) if xs else 'n/a'}** · beat it: {sum(x > 0 for x in xs)}/{len(xs)}"
         + (f" · t-stat {t:.2f} (need about 2 and 20+ calls before it means anything)" if t is not None else ""), "",
         "## Every call", "",
         "| # | posted | call | thesis | entry | now / exit | return | vs market | vs control | days | status |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for m in marked:
        side = side_label(m)
        thesis = m["thesis"] if not m.get("dossier") else f"[{m['thesis']}]({'../' + m['dossier']})"
        if "ret_pct" not in m:
            L.append(f"| {m['id']} | {m['posted_utc'][:10]} | {side} {m['ticker']} | {thesis} | | | | | | | {m['status']} |"); continue
        L.append(f"| {m['id']} | {m['posted_utc'][:10]} | {side} **{m['ticker']}** | {thesis} | ${m['entry']:.2f} ({m['entry_date']}) | "
                 f"${m['end_price']:.2f} | {fmt(m['ret_pct'])} | {fmt(m['excess_bench'])} ({m['bench']}) | {fmt(m['excess_control'])} ({m['control']}) | "
                 f"{m['days']} | {m['status']} |")
    L += ["", "## Rules", "",
          "1. A call is posted publicly (X) and added here in the same hour. The git commit time is the timestamp.",
          "2. Entry is the next session's open. No cherry-picking a better fill.",
          "3. Each call states its invalidation close and review date up front. It closes only by those rules.",
          "4. Nothing is ever deleted or edited. A mistake gets a new row that says so.",
          "5. Judge the record after 20+ closed calls, against the market and the controls, not by the best winner.",
          "6. Long-term calls (horizon `long`) are measured against SPY and can also close on a pre-stated thesis break "
          "(for example the theme's segment revenue falling two quarters running), recorded in the exit columns with the reason.",
          "7. UP calls under rule UP1 (horizon `up1`, from 24 Nov 2026, ledger/PREREG_UP1.md) close on the first of: a close 10% "
          "below entry; a close at the research ceiling stated when the call was made (column `target`); after a close 20%+ "
          "up, a close 10% below the highest close; or the review date, 20 trading days out.", ""]
    (ROOT / "calls/README.md").write_text("\n".join(L), encoding="utf-8")
    if "--announce" in sys.argv:
        announce(rows, marked)
    print(f"calls: {len(rows)} total, {len(live)} marked -> calls/README.md, calls/marks.csv")
    if "--weekly" in sys.argv:
        weekly(marked)


if __name__ == "__main__":
    main()
