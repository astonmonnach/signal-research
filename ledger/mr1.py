"""MR1 (ledger/PREREG_MR1.md): log bad-news events with IWM's five sessions before entry, and their five-session result.

Run every research run:  python ledger/mr1.py          -> ledger/mr1_log.csv (no summary before the read date)
The one read:            python ledger/mr1.py --read   (refused before 29 Jan 2027)
Separate from the calls: nothing here changes a call, a rule or the record.
"""
import csv
import datetime as dt
import random
import sys
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "calls"))
LOG = ROOT / "ledger" / "mr1_log.csv"
START, READ = dt.date(2026, 12, 2), dt.date(2027, 1, 29)
COLS = ["sample", "found", "ticker", "category", "entry_date", "iwm_prev5_pct", "group", "exit_date", "stock_pct", "iwm_pct", "vs_iwm", "status"]
SUPPLY = {"ongoing_supply", "warrant_supply", "distress"}
H = 5


def prior_move(iwm, entry):
    """IWM's last close before entry against its close five sessions earlier, in percent."""
    before = [b[2] for b in iwm if b[0] < entry]
    return (before[-1] / before[-6] - 1) * 100 if len(before) >= 6 else None


def group(move):
    return "fell" if move < -1 else "other"


def outcome(stock, iwm, entry):
    """Entry open to the fifth session's close, or None until it exists."""
    i = [b for b in iwm if b[0] >= entry][:H]
    if len(i) < H or i[0][0] != entry:
        return None
    s = {b[0]: b for b in stock}
    if entry not in s or i[-1][0] not in s:
        return None
    sp = (s[i[-1][0]][2] / s[entry][1] - 1) * 100
    ip = (i[-1][2] / i[0][1] - 1) * 100
    return dict(exit_date=i[-1][0], stock_pct=sp, iwm_pct=ip, vs_iwm=sp - ip)


def dedupe(events, days):
    """events: (sample, entry_date, ticker). A ticker counts once in any five sessions within a sample."""
    out, last = [], {}
    for e in sorted(events, key=lambda e: (e[0], e[1], e[2])):
        k = (e[0], e[2])
        if k in last and days.index(e[1]) - days.index(last[k]) < H:
            continue
        last[k] = e[1]
        out.append(e)
    return out


def may_read(today):
    return today >= READ


def found_events():
    ev = []
    for r in csv.DictReader(open(ROOT / "ledger/ledger.csv", encoding="utf-8")):
        if (r["direction"] == "-1" and r["found"] >= START.isoformat() and r["found_close"] and float(r["found_close"]) >= 1
                and r["adv_usd"] and float(r["adv_usd"]) >= 150000):
            ev.append(("P", r["found"], r["ticker"], r["category"]))
    for r in csv.DictReader(open(ROOT / "ledger/avoid_register.csv", encoding="utf-8")):
        if r["date"] >= START.isoformat() and r["takeable_at_call"] == "yes" and r["supply_type"] in SUPPLY:
            ev.append(("S", r["date"], r["ticker"], r["supply_type"]))
    for c in csv.DictReader(open(ROOT / "calls/CALLS.csv", encoding="utf-8")):
        # A call enters at the first open after it is logged; #23 was logged on 1 Dec during the session.
        if c["direction"] == "-1" and c["posted_utc"][:10] >= "2026-12-01":
            ev.append(("C", c["posted_utc"][:10], c["ticker"], "public call #" + c["id"]))
    return ev


def main():
    import build_calls as bc
    sys.stdout.reconfigure(encoding="utf-8")
    iwm = bc.bars("IWM")
    days = [b[0] for b in iwm]
    log = list(csv.DictReader(open(LOG, encoding="utf-8"))) if LOG.exists() else []
    if "--read" in sys.argv:
        if not may_read(dt.date.today()):
            print(f"MR1 is read once, on or after {READ}. Nothing to show yet (rule: PREREG_MR1.md).")
            return
        return read(log)
    have = {(r["sample"], r["found"], r["ticker"]) for r in log}
    new = {}
    for s, f, t, cat in found_events():
        e = next((d for d in days if d > dt.date.fromisoformat(f)), None)
        if e and (s, f, t) not in have:
            new[(s, e, t)] = (f, cat)
    keep = dedupe([(r["sample"], dt.date.fromisoformat(r["entry_date"]), r["ticker"]) for r in log] + list(new), days)
    for k in keep:
        if k in new:
            mv = prior_move(iwm, k[1])
            log.append(dict(sample=k[0], found=new[k][0], ticker=k[2], category=new[k][1], entry_date=k[1].isoformat(),
                            iwm_prev5_pct=round(mv, 2), group=group(mv), exit_date="", stock_pct="", iwm_pct="", vs_iwm="", status="open"))
    for r in log:
        if r["status"] != "open":
            continue
        e = dt.date.fromisoformat(r["entry_date"])
        o = outcome(bc.bars(r["ticker"]), iwm, e)
        if o:
            odd = o["stock_pct"] > 400 or o["stock_pct"] < -95
            r.update(exit_date=o["exit_date"].isoformat(), stock_pct=round(o["stock_pct"], 2), iwm_pct=round(o["iwm_pct"], 2),
                     vs_iwm=round(o["vs_iwm"], 2), status="left_out" if odd else "done")
        elif len([d for d in days if d >= e]) >= 10:
            r["status"] = "no_price"
    with open(LOG, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(log)
    print(f"MR1 log: {len(log)} events, {sum(r['status'] == 'open' for r in log)} open. No summary before {READ}.")


def read(log):
    v = [r for r in log if r["sample"] == "P" and r["status"] == "done"]
    g = {}
    for r in v:
        g.setdefault(r["entry_date"], []).append(r)

    def diff(z):
        a = [float(r["vs_iwm"]) for r in z if r["group"] == "fell"]
        b = [float(r["vs_iwm"]) for r in z if r["group"] == "other"]
        return median(a) - median(b) if a and b else None
    rng, ds = random.Random(20261201), sorted(g)
    bs = sorted(q for q in (diff([r for _ in ds for r in g[rng.choice(ds)]]) for _ in range(4000)) if q is not None)
    n = {k: (sum(r["group"] == k for r in v), len({r["entry_date"] for r in v if r["group"] == k})) for k in ("fell", "other")}
    mid = ds[len(ds) // 2]
    h1, h2 = diff([r for r in v if r["entry_date"] < mid]), diff([r for r in v if r["entry_date"] >= mid])
    lo, hi = bs[int(.05 * len(bs))], bs[int(.95 * len(bs))]
    big = all(a >= 60 and b >= 12 for a, b in n.values())
    if not big and dt.date.today() < dt.date(2027, 3, 31):
        print(f"MR1: too few events yet ({n}); wait for 31 Mar 2027.")
        return
    ok = diff(v) >= 3 and lo > 0 and h1 is not None and h2 is not None and h1 > 0 and h2 > 0
    print(f"MR1 read: events and entry days {n}; difference {diff(v):+.1f}, 90% [{lo:+.1f}, {hi:+.1f}]; halves {h1}, {h2}; "
          f"left out {sum(r['status'] == 'left_out' for r in log)}, no price {sum(r['status'] == 'no_price' for r in log)} -> {'PASS' if ok else 'FAIL'}")


if __name__ == "__main__":
    main()
