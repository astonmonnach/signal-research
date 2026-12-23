"""Every WATCH carries a dated, checkable trigger (rule 2026-10-20). Checks ledger/triggers.csv.

A WATCH's trigger, when it fires, makes a TRADE plan. A TRACKED name's trigger means re-read it for WATCH.
A trigger that passes its deadline without firing is marked expired, not left open.

Usage: python ledger/check_triggers.py   (prints problems; exit 1 if any)
Run it after verdicts are written in every research run, and fix every problem before committing.
"""
import csv
import json
import re
import sys
import datetime as dt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "ledger" / "triggers.csv"
COLS = ["id", "set_date", "ticker", "verdict", "strategy", "trigger", "kind", "value", "deadline",
        "source", "status", "status_date", "note"]
VERDICTS = {"WATCH", "TRACKED"}
KINDS = {"date", "price_above", "price_below", "filing", "manual"}
STATUSES = {"open", "fired", "expired", "cancelled"}
FILING = re.compile(r"^[A-Z0-9/\-]+(\|[A-Z0-9/\-]+)*@[A-Z0-9.\-]+$")


def _date(s):
    try:
        return dt.date.fromisoformat(s)
    except (TypeError, ValueError):
        return None


def problems(rows, verdicts, strategies, today, watchlist=None):
    """rows: triggers.csv rows; verdicts: {ticker: current dossier verdict}; strategies: channel names;
    watchlist: tickers the daily filing check follows (None skips that check)."""
    out, seen = [], set()
    for r in rows:
        rid = r.get("id") or "?"
        where = f"{rid} {r.get('ticker', '?')}"
        if rid in seen:
            out.append(f"{where}: duplicate id")
        seen.add(rid)
        for col in ("set_date", "ticker", "verdict", "strategy", "trigger", "kind", "deadline", "source", "status"):
            if not (r.get(col) or "").strip():
                out.append(f"{where}: {col} is empty")
        if r.get("verdict") and r["verdict"] not in VERDICTS:
            out.append(f"{where}: verdict must be one of {sorted(VERDICTS)}")
        if r.get("strategy") and r["strategy"] not in strategies:
            out.append(f"{where}: strategy {r['strategy']!r} is not a channel in watch/strategies.json")
        if r.get("kind") and r["kind"] not in KINDS:
            out.append(f"{where}: kind must be one of {sorted(KINDS)}")
        if r.get("status") and r["status"] not in STATUSES:
            out.append(f"{where}: status must be one of {sorted(STATUSES)}")
        value = (r.get("value") or "").strip()
        if r.get("kind") in ("price_above", "price_below"):
            try:
                float(value)
            except ValueError:
                out.append(f"{where}: value must be a price for {r['kind']}")
        if r.get("kind") == "filing" and not FILING.match(value):
            out.append(f"{where}: value must be FORM|FORM@TICKER for a filing trigger")
        set_d, dead = _date(r.get("set_date")), _date(r.get("deadline"))
        if r.get("deadline") and dead is None:
            out.append(f"{where}: deadline is not an ISO date")
        if set_d and dead and dead < set_d:
            out.append(f"{where}: deadline is before set_date")
        if r.get("status") == "open" and dead and dead < today:
            out.append(f"{where}: overdue since {dead}; mark it fired, expired or cancelled")
        if watchlist is not None and r.get("status") == "open" and r.get("ticker") not in watchlist:
            out.append(f"{where}: not on watch/watchlist.json, so the daily filing check would miss its filings (LESSONS 2026-10-21)")
    open_tickers = {r.get("ticker") for r in rows if r.get("status") == "open"}
    for t, v in sorted(verdicts.items()):
        if (v or "").split()[0].upper().strip(";(:.") == "WATCH" and t not in open_tickers:
            out.append(f"{t}: verdict is WATCH but there is no open trigger row (no row, no WATCH)")
    return out


# TF1 (ledger/PREREG_TF1.md) leaves out "the supply and avoid ones" by this frozen list of categories. An AVOID logged
# under any other label would land in TF1's fail group and flatter the filter (rule 2026-10-26: AEHL and TNON were
# logged as supply_atm on 23 Oct). Supply/avoid items from TF1's start date must use setup_supply_* or a listed name.
TF1_START = "2026-10-22"
TF1_EXCLUDED = {"8k_reverse_split", "registration_effective", "share_registration", "delisting", "8k_lock_up",
                "shelf_registration"}


def tf1_label_problems(manual_rows):
    out = []
    for r in manual_rows:
        cat = r.get("category", "")
        if r.get("found", "") < TF1_START or cat in TF1_EXCLUDED or cat.startswith("setup_supply_"):
            continue
        if "supply" in cat or "avoid" in cat:
            out.append(f"ledger/manual_calls.csv {r.get('ticker')} ({r.get('found')}): category {cat} is an avoid type outside "
                       f"TF1's exclusion list; relabel it setup_supply_* so it stays out of the TF1 sample")
    return out


# The AVOID register (rule 2026-10-27) is the one record of every AVOID; the IBKR AVOID list mirrors its active rows.
REG_STATUS = {"active", "reversed", "expired", "reclassified"}
REG_TYPES = {"ongoing_supply", "one_off_offering", "warrant_supply", "distress", "holder_selling", "deal_dilution", "kill", "other"}


PUBLIC_TYPES = {"ongoing_supply", "warrant_supply", "distress"}


def register_problems(reg_rows, calls):
    out = []
    for r in reg_rows:
        where = f"ledger/avoid_register.csv {r.get('ticker')} ({r.get('date')})"
        if r.get("status") not in REG_STATUS:
            out.append(f"{where}: status {r.get('status')!r} is not one of {sorted(REG_STATUS)}")
        if r.get("supply_type") not in REG_TYPES:
            out.append(f"{where}: supply_type {r.get('supply_type')!r} is not one of {sorted(REG_TYPES)}")
        elif r.get("supply_type") == "kill" and r.get("status") == "active":
            out.append(f"{where}: a killed long thesis is 'dropped, no call', not an active AVOID (rule 2026-10-27)")
        # Rule 2026-11-27b (ENVX): a takeable AVOID of a public-call type with no public call must say why, or the
        # call/no-call choice can't be audited. ENVX (warrant supply, takeable) said only "Register only" and fell 60%.
        reason = (r.get("status_reason") or "").strip().lower()
        if (r.get("status") == "active" and r.get("takeable_at_call") == "yes" and r.get("supply_type") in PUBLIC_TYPES
                and not r.get("public_call_id") and (not reason or reason == "register only"
                                                     or reason.startswith("no later note"))):
            out.append(f"{where}: takeable {r.get('supply_type')} AVOID with no public call and no reason why (rule 2026-11-27b)")
    called = {r.get("public_call_id") for r in reg_rows if r.get("public_call_id")}
    for c in calls:
        if str(c.get("direction")) == "-1" and c.get("id") not in called:
            out.append(f"calls/CALLS.csv #{c.get('id')} {c.get('ticker')}: a public AVOID call with no row in ledger/avoid_register.csv")
    return out


def not_buyable_problems(rows):
    """Rule 2026-11-23 (DXYZ): a WATCH is a long the trader may buy, so it must be something a UK retail client
    can buy. IBKR blocks US-listed funds with no PRIIPs KID (ETFs, closed-end funds). Confirmed blocks live in
    ledger/not_buyable_uk.csv."""
    p = ROOT / "ledger" / "not_buyable_uk.csv"
    if not p.exists():
        return []
    blocked = {r["ticker"]: r["reason"] for r in csv.DictReader(open(p, encoding="utf-8"))}
    return [f"{r.get('id')} {r['ticker']}: WATCH on a product a UK retail client can't buy ({blocked[r['ticker']]}); "
            f"make it tracked, no call (rule 2026-11-23)"
            for r in rows if r.get("status") == "open" and r.get("verdict") == "WATCH" and r.get("ticker") in blocked]


SUPPLY = {"ongoing_supply", "warrant_supply", "distress"}


def buy_vs_avoid_problems(rows, reg_rows, calls, marks):
    """Rule 2026-11-27 (ZONE): a long must pass our own AVOID tests first. ZONE became WATCH T027 and UP call #20
    with going-concern doubt AND a $750M at-the-market programme against a ~$32M company; the research never read
    the ATM, and the call was stopped out on day one. So: no open WATCH and no open or pending UP call on a ticker
    with an active AVOID-register row for ongoing supply, warrant supply or distress."""
    bad = {r["ticker"] for r in reg_rows if r.get("status") == "active" and r.get("supply_type") in SUPPLY}
    out = [f"{r.get('id')} {r['ticker']}: WATCH on a stock with an active AVOID-register row (supply or distress); "
           f"a long must pass the AVOID tests (rule 2026-11-27)"
           for r in rows if r.get("status") == "open" and r.get("verdict") == "WATCH" and r.get("ticker") in bad]
    live = {m["id"] for m in marks if not (m.get("status") or "").startswith("closed")}
    out += [f"calls/CALLS.csv #{c['id']} {c['ticker']}: open UP call on a stock with an active AVOID-register row (rule 2026-11-27)"
            for c in calls if str(c.get("direction")) == "1" and c.get("id") in live and c.get("ticker") in bad]
    return out


TF1_PINNED = {"8k_merger_agreement", "merger_vote", "8k_tender_offer", "tender_issuer_buyback", "issuer_tender_intent",
              "merger_hostile", "tender_third_party", "merger_arb", "idea_merger"}


def tf1_judged(ledger):
    """(pass, fail) items judged at 20 trading days in TF1's primary sample. Counts only, never results."""
    n = [0, 0]
    for r in ledger:
        if (r["found"] < TF1_START or r["direction"] not in ("0", "1") or r["category"] in TF1_EXCLUDED | TF1_PINNED
                or r["category"].startswith("setup_supply_")
                or not all(r.get(k) for k in ("entry_open", "from_52w_high_pct", "above_50d", "pre_move_5d"))
                or int(r.get("tdays") or 0) < 20):
            continue
        ok = (float(r["entry_open"]) >= 5 and float(r["from_52w_high_pct"]) > -30 and r["above_50d"] == "yes"
              and float(r["pre_move_5d"]) > -10)
        n[0 if ok else 1] += 1
    return tuple(n)


def prereg_problems(reads, counts, today):
    """Rule 2026-12-01 (AV1): a frozen test that has reached its read point must be read, or have a read date set.
    AV1 was due on the 18 Nov close; nothing watched for it, and four public DOWN calls followed."""
    out = []
    for r in reads:
        if r["status"] == "read":
            continue
        hit = today.isoformat() >= r["need"] if r["check"] == "date" else counts.get(r["check"], 0) >= int(r["need"])
        if hit and not (r["scheduled"] and r["scheduled"] >= today.isoformat()):
            out.append(f"ledger/prereg_reads.csv {r['test']}: its read is due ({r['rule']}); run it and mark it read, or set "
                       f"a 'scheduled' date (rule 2026-12-01)")
    return out


def fp2_count(rows, signal):
    """Rule 2026-12-13: FP2 is judged on forward trades that were filled and whose signal run was on time (during the
    New York session of the day it logged). Every run from 16 Oct to 12 Dec 2026 was late, and counting all logged
    rows said the S2 read was due on 13 Dec with no valid trade in the log."""
    return sum(x["signal"] == signal and x["status"] == "filled" and x["late"] == "False" for x in rows)


DOMINO = ROOT / "research" / "domino"


SPLITS_FROM = dt.date(2026, 12, 8)      # rule 2026-12-14; earlier splits were logged by hand when a price gap was flagged


def split_problems(feed, logged, followed, since=SPLITS_FROM):
    """Rule 2026-12-14 (OPTT): Yahoo can lag a reverse split, which reads as a jump (OPTT's 1-for-6.6 read as +330%).
    Every split in research/domino/splits_recent.csv on a name in our ledgers, register or calls needs a split row in
    ledger/corporate_actions.csv within 7 days of the feed's date (a ticker change can move it by a day or more)."""
    have = [(r["ticker"], dt.date.fromisoformat(r["ex_date"])) for r in logged if r["kind"] == "split"]
    out = []
    for r in feed:
        d = dt.date.fromisoformat(r["execution_date"])
        if d >= since and r["ticker"] in followed and not any(t == r["ticker"] and abs((x - d).days) <= 7 for t, x in have):
            out.append(f"{r['ticker']}: split {r['split_from']} to {r['split_to']} on {d} is missing from ledger/corporate_actions.csv (rule 2026-12-14)")
    return out


def domino_count(rows):
    """Signals that count towards DOMINO-1's 60. Stocks dropped at the scorecard are logged too, and don't count."""
    return sum(r["passes"] == "True" for r in rows)


def domino_stale(scanned_to, today, limit=10):
    """Rule 2026-12-01b: DOMINO-1 was frozen on 10 Oct and not run once until 1 Dec. A forward test has to be run."""
    if (today - dt.date.fromisoformat(scanned_to)).days <= limit:
        return []
    return [f"DOMINO-1 last scanned {scanned_to}: pull the missing days and run it blind (checklist 8b4, rule 2026-12-01b)"]


BUY_LINE = re.compile(r"^- \*\*(.+?)\*\* .*? bought [\d,]+ shares at \$[\d.,]+ = \$([\d,]+)(.*)$", re.M)


def triage_coverage_problems(scans, triages, since=dt.date(2026, 12, 1), min_usd=250_000, window=7):
    """Rule 2026-12-08 (FIVN): the 30 Nov scan listed the Five9 CEO's $1.5M buy and the 1 Dec triage never mentioned it.
    Every insider buy of min_usd or more in a market scan (watch/market/<date>.md) must be named in a triage file
    (watch/digests/<date>-triage.md) dated within `window` days after the scan: read or dismissed, but never silent.
    Lines the scanner tags as a plan buy or a mis-entered price don't need one. scans/triages: {date: text}."""
    out = []
    for day, text in sorted(scans.items()):
        if day < since:
            continue
        later = " ".join(t for d, t in triages.items() if day <= d <= day + dt.timedelta(days=window))
        for m in BUY_LINE.finditer(text):
            sym, usd, tail = m.group(1), float(m.group(2).replace(",", "")), m.group(3)
            if usd < min_usd or "10b5-1 plan" in tail or "looks mis-entered" in tail:
                continue
            if not any(re.search(rf"\b{re.escape(s)}\b", later) for s in sym.split("/")):
                out.append(f"{sym}: ${usd:,.0f} insider buy in the {day} scan has no triage line within {window} days (rule 2026-12-08, FIVN)")
    return out


def _dated_texts(folder, suffix=""):
    texts = {}
    for f in folder.glob(f"*{suffix}.md"):
        try:
            texts[dt.date.fromisoformat(f.stem[:10])] = f.read_text(encoding="utf-8")
        except ValueError:
            continue
    return texts


def price_trigger_problems(rows, raw_dir=ROOT / "research" / "runners" / "work" / "raw"):
    """Rule 2026-12-19 (DEI T033): price triggers were only format-checked, so DEI's close of $9.77 above its 50-day
    average ($9.76 trigger) on 15 Dec went unseen for four days. Every open price_above / price_below row is now compared
    with each settled close from its set date to its deadline in the grouped daily bars (research/runners/work/raw,
    unadjusted: check ledger/corporate_actions.csv for a split before acting on a hit)."""
    want = {}
    for r in rows:
        if r.get("status") == "open" and r.get("kind") in ("price_above", "price_below"):
            try:
                want[r["id"]] = (r["ticker"], r["kind"], float(r["value"]), r.get("set_date") or "", r.get("deadline") or "9999")
            except (KeyError, ValueError):
                continue
    if not want or not raw_dir.exists():
        return []
    tickers = {v[0] for v in want.values()}
    closes = {}
    for f in sorted(raw_dir.glob("*.csv")):
        d = f.stem
        if d < min(v[3] for v in want.values()):
            continue
        for row in csv.DictReader(open(f, encoding="utf-8")):
            if row.get("T") in tickers:
                closes.setdefault(row["T"], []).append((d, float(row["c"])))
    out = []
    for tid, (t, kind, val, set_d, dead) in sorted(want.items()):
        for d, c in closes.get(t, []):
            if set_d < d <= dead and ((kind == "price_above" and c > val) or (kind == "price_below" and c < val)):
                out.append(f"{tid} {t}: {kind} {val} met at the {d} close ({c}); mark it fired and re-read the research (rule 2026-12-19)")
                break
    return out


SCAN_LINE = re.compile(r"^- \*\*([A-Z0-9./]+)\*\* .*?`([^`]+)`", re.M)


def filing_trigger_problems(rows, scans):
    """Rule 2026-12-23 (KNOP T024): filing triggers were only format-checked. KNOT's $12.50 cash proposal for all KNOP
    units (13D/A, 21 Dec 2026) met T024 on a day nobody ran the checklist, and nothing flagged it; the units rose 18.6%
    that day. Every open filing row (value FORM|FORM@TICKER) is now matched against the market scans
    (watch/market/<date>.md) dated after its status_date (or set_date) and up to its deadline: a matching filing
    must be read and the row marked fired, or given a dated 'not fired' note (which moves status_date past it)."""
    out = []
    for r in rows:
        if r.get("status") != "open" or r.get("kind") != "filing" or "@" not in (r.get("value") or ""):
            continue
        forms, tick = r["value"].rsplit("@", 1)
        forms = {f.replace("-", " ").upper() for f in forms.split("|")}
        since = _date(r.get("status_date") or "") or _date(r.get("set_date") or "")
        dead = _date(r.get("deadline") or "") or dt.date(9999, 1, 1)
        for day, text in sorted(scans.items()):
            if since and day <= since or day > dead:
                continue
            hits = [f for sym, f in SCAN_LINE.findall(text) if tick.upper() in sym.split("/") and f.upper() in forms]
            if hits:
                out.append(f"{r['id']} {tick}: {hits[0]} in the {day} scan matches this filing trigger; read it, then mark the row "
                           f"fired or add a dated 'not fired' note (rule 2026-12-23, KNOP)")
                break
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.path.insert(0, str(ROOT / "briefing"))
    import recap
    rows = list(csv.DictReader(open(CSV, encoding="utf-8"))) if CSV.exists() else []
    verdicts = {t: i["verdict"] for t, i in recap.dossiers().items()}
    strategies = {s["channel"] for s in json.load(open(ROOT / "watch" / "strategies.json", encoding="utf-8"))["strategies"]}
    watchlist = set(json.load(open(ROOT / "watch" / "watchlist.json", encoding="utf-8"))["tickers"])
    found = problems(rows, verdicts, strategies, dt.date.today(), watchlist)
    found += tf1_label_problems(list(csv.DictReader(open(ROOT / "ledger" / "manual_calls.csv", encoding="utf-8"))))
    found += not_buyable_problems(rows)
    reg = list(csv.DictReader(open(ROOT / "ledger" / "avoid_register.csv", encoding="utf-8")))
    calls = list(csv.DictReader(open(ROOT / "calls" / "CALLS.csv", encoding="utf-8")))
    found += register_problems(reg, calls)
    marks_p = ROOT / "calls" / "marks.csv"
    marks = list(csv.DictReader(open(marks_p, encoding="utf-8"))) if marks_p.exists() else []
    found += buy_vs_avoid_problems(rows, reg, calls, marks)
    reads = list(csv.DictReader(open(ROOT / "ledger" / "prereg_reads.csv", encoding="utf-8")))
    fp2 = list(csv.DictReader(open(ROOT / "research" / "movers" / "fp2" / "live_signals.csv", encoding="utf-8")))
    horizon = {c["id"]: c.get("horizon") for c in calls}
    counts = {"tf1": min(tf1_judged(csv.DictReader(open(ROOT / "ledger" / "ledger.csv", encoding="utf-8")))),
              "up1": sum(horizon.get(m["id"]) == "up1" and (m.get("status") or "").startswith("closed") for m in marks),
              "fp2_S2": fp2_count(fp2, "S2"), "fp2_S1": fp2_count(fp2, "S1"),
              "domino1": domino_count(list(csv.DictReader(open(DOMINO / "live_signals.csv", encoding="utf-8"))))}
    found += prereg_problems(reads, counts, dt.date.today())
    found += domino_stale((DOMINO / "scanned_to.txt").read_text(encoding="utf-8").strip(), dt.date.today())
    read = lambda *q: list(csv.DictReader(open(ROOT.joinpath(*q), encoding="utf-8")))
    followed = {r["ticker"].upper() for q in ("avoid_register.csv", "ledger.csv", "manual_calls.csv") for r in read("ledger", q)} | {c["ticker"].upper() for c in calls}
    found += price_trigger_problems(rows)
    found += filing_trigger_problems(rows, _dated_texts(ROOT / "watch" / "market"))
    found += split_problems(read("research", "domino", "splits_recent.csv"), read("ledger", "corporate_actions.csv"), followed)
    found += triage_coverage_problems(_dated_texts(ROOT / "watch" / "market"), _dated_texts(ROOT / "watch" / "digests", "-triage"))
    print("\n".join(found) if found else f"triggers: {len(rows)} rows, no problems")
    sys.exit(1 if found else 0)


if __name__ == "__main__":
    main()
