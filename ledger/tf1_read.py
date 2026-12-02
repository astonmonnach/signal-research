"""The one read of TF1 (ledger/PREREG_TF1.md). Written and committed before it was run (2 Dec 2026).

Run: python ledger/tf1_read.py   -> prints the read; writes ledger/cache_tf1/read_rows.json

Method, straight from the pre-registration:
- Sample: ledger/ledger.csv items found from 2026-10-22, direction +1 or 0, minus the supply/avoid categories.
  Primary also drops the deal-pinned categories; secondary (description only) puts them back.
- Filter (pass = all four, from the ledger's state columns): entry_open >= 5, from_52w_high_pct > -30, above_50d yes,
  pre_move_5d > -10. Items missing any of the four are excluded and counted.
- Judged at 20 trading days: entry = the first session after the found day (its open), end = the 20th session's close,
  settled closes only, up to LAST. Excess = stock return - IWM return over the same window - 1 (costs).
- Pass needs: mean(pass) - mean(fail) > 0; bootstrap 95% interval (whole found days resampled, 2,000 draws, seed
  20261021) above zero; the difference above zero in both halves split at the median found date.
  Also required before real money: the pass group's own median excess (after costs) above zero.
"""
import csv, json, random, sys
from datetime import date
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "ledger"), str(ROOT / "calls")]
import build_calls as bc  # noqa: E402
from check_triggers import TF1_START, TF1_EXCLUDED, TF1_PINNED  # noqa: E402

LAST = date(2026, 12, 1)        # last settled close when the stop rule was met (both groups past 40 judged on 1 Dec)
DAYS, COST = 20, 1.0
COLS = ("entry_open", "from_52w_high_pct", "above_50d", "pre_move_5d")
_c = {}


def bars(t):
    if t not in _c:
        _c[t] = [(b[0], b[1], b[2]) for b in bc.bars(t) if b[0] <= LAST]
    return _c[t]


def passes(r):
    return (float(r["entry_open"]) >= 5 and float(r["from_52w_high_pct"]) > -30 and r["above_50d"] == "yes"
            and float(r["pre_move_5d"]) > -10)


def sample(rows, start, end, pinned):
    out, missing, lost, waiting = [], 0, [], 0
    iwm = bars("IWM")
    for r in rows:
        if not (start <= r["found"] <= end) or r["direction"] not in ("0", "1"):
            continue
        cat = r["category"]
        if cat in TF1_EXCLUDED or cat.startswith("setup_supply_") or (not pinned and cat in TF1_PINNED):
            continue
        if not all(r.get(k) for k in COLS):
            missing += 1; continue
        f = date.fromisoformat(r["found"])
        seg = [x for x in bars(r["ticker"]) if x[0] > f][:DAYS]
        iseg = [x for x in iwm if x[0] > f][:DAYS]
        if len(iseg) < DAYS:
            waiting += 1; continue
        if len(seg) < DAYS or seg[0][0] != iseg[0][0] or seg[-1][0] != iseg[-1][0]:
            lost.append(r["ticker"]); continue
        ret = (seg[-1][2] / seg[0][1] - 1) * 100
        iret = (iseg[-1][2] / iseg[0][1] - 1) * 100
        out.append(dict(t=r["ticker"], found=r["found"], cat=cat, ok=passes(r), ret=ret, iwm=iret, ex=ret - iret - COST,
                        take=r.get("takeable") == "yes", price=float(r["entry_open"]), hi=float(r["from_52w_high_pct"]),
                        trend=r["above_50d"] == "yes", pre=float(r["pre_move_5d"])))
    return out, missing, lost, waiting


def diff(v):
    a = [x["ex"] for x in v if x["ok"]]; b = [x["ex"] for x in v if not x["ok"]]
    return mean(a) - mean(b) if a and b else None


def describe(name, v):
    for lab, g in (("pass", [x for x in v if x["ok"]]), ("fail", [x for x in v if not x["ok"]])):
        if not g:
            print(f"  {name} {lab}: none"); continue
        ex = sorted(x["ex"] for x in g)
        print(f"  {name} {lab}: n={len(g)} mean {mean(ex):+.1f} median {median(ex):+.1f} beat IWM after costs {sum(e > 0 for e in ex)}/{len(ex)}"
              f" | mean without best two {mean(ex[:-2]) if len(ex) > 2 else float('nan'):+.1f}")


def read(v):
    d0 = diff(v)
    days = {}
    for x in v:
        days.setdefault(x["found"], []).append(x)
    keys, rng, bs = sorted(days), random.Random(20261021), []
    for _ in range(2000):
        q = diff([x for k in rng.choices(keys, k=len(keys)) for x in days[k]])
        if q is not None:
            bs.append(q)
    bs.sort(); lo, hi = bs[int(0.025 * len(bs))], bs[int(0.975 * len(bs)) - 1]
    mid = sorted(x["found"] for x in v)[len(v) // 2]
    h1, h2 = diff([x for x in v if x["found"] < mid]), diff([x for x in v if x["found"] >= mid])
    own = median(x["ex"] for x in v if x["ok"])
    c = (d0 > 0, lo > 0, h1 is not None and h2 is not None and h1 > 0 and h2 > 0)
    print(f"PRIMARY: difference pass - fail {d0:+.2f} points | 95% [{lo:+.2f}, {hi:+.2f}] ({len(bs)} draws) | halves (split {mid}) "
          f"{h1:+.2f} and {h2:+.2f} | conditions {c} -> {'PASS' if all(c) else 'FAIL'}")
    print(f"  pass group's own median excess after costs {own:+.2f} -> {'above zero' if own > 0 else 'NOT above zero'}")
    return all(c)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    rows = list(csv.DictReader(open(ROOT / "ledger/ledger.csv", encoding="utf-8")))
    v, miss, lost, wait = sample(rows, TF1_START, LAST.isoformat(), pinned=False)
    print(f"TF1 read, settled closes to {LAST}: judged {len(v)} (pass {sum(x['ok'] for x in v)}, fail {sum(not x['ok'] for x in v)}); "
          f"excluded for missing columns {miss}; no 20-day prices {len(lost)} {sorted(set(lost))[:30]}; not yet at 20 days {wait}")
    read(v)
    describe("primary", v)
    describe("primary takeable", [x for x in v if x["take"]])
    print("Each condition on its own (primary, mean excess when met / not met):")
    for lab, f in (("price $5+", lambda x: x["price"] >= 5), ("within 30% of high", lambda x: x["hi"] > -30),
                   ("above 50-day", lambda x: x["trend"]), ("5-day pre-move above -10", lambda x: x["pre"] > -10)):
        a = [x["ex"] for x in v if f(x)]; b = [x["ex"] for x in v if not f(x)]
        print(f"  {lab}: met n={len(a)} {mean(a) if a else float('nan'):+.1f} | not met n={len(b)} {mean(b) if b else float('nan'):+.1f}")
    s, *_ = sample(rows, TF1_START, LAST.isoformat(), pinned=True)
    print(f"SECONDARY (description only, deal-pinned put back): n={len(s)} difference {diff(s):+.2f}")
    describe("secondary", s)
    ins, *_ = sample(rows, "2026-09-28", "2026-10-20", pinned=False)
    print(f"IN-SAMPLE 28 Sep-20 Oct (formed the idea; NOT the test): n={len(ins)} difference {diff(ins) if diff(ins) is not None else float('nan'):+.2f}")
    describe("in-sample", ins)
    (ROOT / "ledger/cache_tf1").mkdir(exist_ok=True)
    json.dump(v, open(ROOT / "ledger/cache_tf1/read_rows.json", "w"), indent=0)
