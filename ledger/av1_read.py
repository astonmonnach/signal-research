"""The one read of AV1 (ledger/PREREG_AV1.md), done as ledger/AV1_READ.md says. Run: python ledger/av1_read.py"""
import csv, io, json, random, subprocess, sys
from datetime import date
from pathlib import Path
from statistics import mean, median
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "ledger"), str(ROOT / "calls")]
import av1_controls as av, build_calls as bc  # noqa: E402
COMMIT, DUE, LAST = sys.argv[1], date(2026, 11, 18), date(2026, 11, 30)
_c = {}


def bars(t):
    if t not in _c:
        _c[t] = [(b[0], b[1], b[2]) for b in bc.bars(t)]
    return _c[t]


def rows_for(reg, end):
    caps = json.load(open(ROOT / "watch/marketcap.json", encoding="utf-8"))["caps"]
    skip = {r["ticker"] for r in reg} | set(json.load(open(ROOT / "watch/watchlist.json", encoding="utf-8"))["tickers"])
    uni = sorted(s for s, c in caps.items() if c and av.eligible(s) and s not in skip)
    out, lost = [], []
    for r in reg:
        if r["supply_type"] not in av.PRIMARY:
            continue
        stop = date.fromisoformat(r["status_date"]) if r.get("status") == "reversed" and r.get("status_date") else None
        b = [x for x in bars(r["ticker"]) if x[0] <= end]
        w = av.window(b, date.fromisoformat(r["date"]), stop) if b else None
        if not w:
            lost.append((r["ticker"], "no prices")); continue
        (ed, eo, _), (xd, _, xc), judged = w
        if not judged:
            continue
        cap = (caps.get(r["ticker"]) or 0) * eo / bars(r["ticker"])[-1][2]
        cands = [s for s in uni if cap and 0.5 * cap <= caps[s] <= 2 * cap]
        random.Random(f"{r['ticker']}{r['date']}").shuffle(cands)
        ctl = []
        for s in cands[:60]:
            seg = [x for x in bars(s) if ed <= x[0] <= xd]
            if not seg or seg[0][0] != ed or seg[-1][0] != xd or av.bucket(seg[0][1]) != av.bucket(eo):
                continue
            ctl.append((seg[-1][2] / seg[0][1] - 1) * 100)
            if len(ctl) == 10:
                break
        if not ctl:
            lost.append((r["ticker"], "no controls")); continue
        ret = (xc / eo - 1) * 100
        out.append(dict(t=r["ticker"], d=r["date"], ed=ed, xd=xd, ret=ret, ctl=median(ctl), n=len(ctl), ex=ret - median(ctl),
                        take=r["takeable_at_call"] == "yes", type=r["supply_type"]))
    return out, lost


def read(name, v):
    if len(v) < 4:
        print(name, "n", len(v)); return
    ex = [x["ex"] for x in v]; rng = random.Random(20261027)
    bs = sorted(mean(rng.choices(ex, k=len(ex))) for _ in range(2000)); lo, hi = bs[50], bs[1949]
    m = median(x["ed"].toordinal() for x in v)
    h1 = [x["ex"] for x in v if x["ed"].toordinal() <= m]; h2 = [x["ex"] for x in v if x["ed"].toordinal() > m]
    print(f"{name}: n={len(v)} mean excess {mean(ex):+.1f} 95% [{lo:+.1f}, {hi:+.1f}] median {median(ex):+.1f} | behind controls {sum(e < 0 for e in ex)}/{len(ex)}"
          f" | first half {mean(h1):+.1f} (n={len(h1)}) second half {mean(h2) if h2 else float('nan'):+.1f} (n={len(h2)})"
          f" | own median {median(x['ret'] for x in v):+.1f} controls {median(x['ctl'] for x in v):+.1f}"
          f" | three conditions: {mean(ex) < 0}, {hi < 0}, {bool(h2) and mean(h1) < 0 and mean(h2) < 0}")


if __name__ == "__main__":
    old = list(csv.DictReader(io.StringIO(subprocess.run(["git", "show", f"{COMMIT}:ledger/avoid_register.csv"], capture_output=True, text=True, encoding="utf-8", cwd=ROOT).stdout)))
    new = list(csv.DictReader(open(ROOT / "ledger/avoid_register.csv", encoding="utf-8")))
    a, la = rows_for(old, DUE)
    read("OFFICIAL (due 18 Nov)", a); print("  lost", len(la), la[:20])
    b, lb = rows_for(new, LAST)
    read("Description: all judged by 30 Nov", b); print("  lost", len(lb))
    read("Description: takeable only, 30 Nov", [x for x in b if x["take"]])
    read("Description: judged after 18 Nov only", [x for x in b if x["xd"] > DUE])
    for x in sorted(a, key=lambda x: x["ex"]): print(f"  {x['d']} {x['t']:5} {x['type']:16} {x['ret']:+7.1f} controls {x['ctl']:+6.1f} ({x['n']}) excess {x['ex']:+7.1f}")
    json.dump([dict(x, ed=str(x["ed"]), xd=str(x["xd"])) for x in b], open(ROOT / "ledger/cache_av1/read_rows.json", "w"))
