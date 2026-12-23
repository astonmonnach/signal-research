import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ledger"))
from check_triggers import problems  # noqa: E402

STRATS = {"govfilings", "overhang", "spinoff", "activist", "mergerarb"}
TODAY = date(2026, 10, 20)


def row(**kw):
    r = dict(id="T1", set_date="2026-10-20", ticker="BMM", verdict="TRACKED", strategy="govfilings",
             trigger="ELMT's US$25M prepayment to Blue Moon is announced as closed", kind="filing",
             value="6-K|8-K@BMM", deadline="2026-10-29", source="research/BMM-2026-10-20.html",
             status="open", status_date="", note="")
    r.update(kw)
    return r


def test_good_row_passes():
    assert problems([row()], {}, STRATS, TODAY) == []


def test_missing_deadline_fails():
    assert any("deadline" in p for p in problems([row(deadline="")], {}, STRATS, TODAY))


def test_deadline_before_set_date_fails():
    assert any("deadline" in p for p in problems([row(deadline="2026-10-01")], {}, STRATS, TODAY))


def test_bad_kind_fails():
    assert any("kind" in p for p in problems([row(kind="vibes")], {}, STRATS, TODAY))


def test_price_kind_needs_number():
    assert any("value" in p for p in problems([row(kind="price_above", value="abc")], {}, STRATS, TODAY))
    assert problems([row(kind="price_above", value="4.50")], {}, STRATS, TODAY) == []


def test_filing_kind_needs_forms_at_ticker():
    assert any("value" in p for p in problems([row(value="6-K")], {}, STRATS, TODAY))


def test_unknown_strategy_fails():
    assert any("strategy" in p for p in problems([row(strategy="memes")], {}, STRATS, TODAY))


def test_duplicate_id_fails():
    assert any("duplicate" in p for p in problems([row(), row()], {}, STRATS, TODAY))


def test_latest_watch_verdict_needs_open_row():
    out = problems([row()], {"RYAM": "WATCH", "TWST": "AVOID"}, STRATS, TODAY)
    assert any("RYAM" in p for p in out)
    assert not any("TWST" in p for p in out)


def test_watch_with_open_row_passes():
    r = row(ticker="RYAM", verdict="WATCH", kind="date", value="")
    assert problems([r], {"RYAM": "WATCH (sale review)"}, STRATS, TODAY) == []


def test_overdue_open_row_is_reported():
    out = problems([row(deadline="2026-10-19", set_date="2026-10-10")], {}, STRATS, TODAY)
    assert any("overdue" in p for p in out)


def test_open_trigger_ticker_must_be_on_the_watchlist():
    out = problems([row(ticker="BMM")], {}, STRATS, TODAY, watchlist={"MTUS"})
    assert any("BMM" in p and "watchlist" in p for p in out)
    assert problems([row(ticker="BMM")], {}, STRATS, TODAY, watchlist={"BMM"}) == []


from check_triggers import tf1_label_problems  # noqa: E402


def test_avoid_logged_with_a_label_outside_tf1s_exclusion_list_is_flagged():
    rows = [dict(found="2026-10-23", ticker="AEHL", category="supply_atm", direction="0"),
            dict(found="2026-10-26", ticker="DFNS", category="setup_supply_eloc", direction="0"),
            dict(found="2026-10-20", ticker="OLD", category="supply_atm", direction="0"),       # before TF1's sample starts
            dict(found="2026-10-26", ticker="SAMG", category="holder_buying", direction="0")]
    out = tf1_label_problems(rows)
    assert len(out) == 1 and "AEHL" in out[0] and "setup_supply_" in out[0]


def test_distress_and_13g_supply_labels_also_count_as_avoid_types():
    rows = [dict(found="2026-10-27", ticker="X", category="distress_avoid", direction="0"),
            dict(found="2026-10-27", ticker="Y", category="holder_13g_supply", direction="0")]
    assert len(tf1_label_problems(rows)) == 2


from check_triggers import register_problems  # noqa: E402


def _reg(**kw):
    r = dict(date="2026-10-26", ticker="DFNS", supply_type="ongoing_supply", status="active", public_call_id="2")
    r.update(kw)
    return r


def test_public_avoid_call_missing_from_the_register_is_flagged():
    calls = [dict(id="2", ticker="DFNS", direction="-1"), dict(id="6", ticker="NEWX", direction="-1"), dict(id="1", ticker="MTUS", direction="1")]
    out = register_problems([_reg()], calls)
    assert len(out) == 1 and "NEWX" in out[0]


def test_register_rejects_unknown_status_and_type():
    out = register_problems([_reg(status="maybe"), _reg(ticker="X", supply_type="vibes", public_call_id="")], [])
    assert len(out) == 2


def test_a_kill_cannot_be_an_active_avoid():
    out = register_problems([_reg(ticker="THRM", supply_type="kill", public_call_id="")], [])
    assert len(out) == 1 and "kill" in out[0]


# Rule 2026-12-01 (AV1): a frozen test that reaches its read point can't slip silently.
def _read(**k):
    return dict(dict(test="T", rule="r", check="date", need="2026-11-18", status="due", scheduled="", note=""), **k)


def test_overdue_frozen_test_is_flagged_unless_read_or_scheduled():
    import datetime as dt
    import check_triggers as ct
    today = dt.date(2026, 12, 1)
    assert len(ct.prereg_problems([_read()], {}, today)) == 1
    assert ct.prereg_problems([_read(status="read")], {}, today) == []
    assert ct.prereg_problems([_read(scheduled="2026-12-01")], {}, today) == []
    assert len(ct.prereg_problems([_read(scheduled="2026-11-30")], {}, today)) == 1
    assert ct.prereg_problems([_read(need="2027-01-29", status="waiting")], {}, today) == []


def test_count_based_frozen_test_is_flagged_when_it_reaches_its_number():
    import datetime as dt
    import check_triggers as ct
    r = [_read(check="tf1", need="40")]
    assert ct.prereg_problems(r, {"tf1": 39}, dt.date(2026, 12, 1)) == []
    assert len(ct.prereg_problems(r, {"tf1": 40}, dt.date(2026, 12, 1))) == 1


# Rule 2026-12-01b (DOMINO-1): only passing signals count towards 60, and the forward test can't go unrun.
def test_domino_counts_only_passing_signals_and_flags_a_stale_scan():
    import datetime as dt
    import check_triggers as ct
    assert ct.domino_count([dict(passes="True"), dict(passes="False"), dict(passes="True")]) == 2
    assert ct.domino_stale("2026-11-30", dt.date(2026, 12, 1)) == []
    assert ct.domino_stale("2026-11-30", dt.date(2026, 12, 10)) == []
    assert len(ct.domino_stale("2026-11-30", dt.date(2026, 12, 11))) == 1


def test_big_insider_buy_needs_a_triage_line_within_a_week():
    """Rule 2026-12-08 (FIVN): the 30 Nov scan listed the CEO's $1.5M buy; no triage line followed."""
    import datetime as dt
    import check_triggers as ct
    scan = ("- **FIVN** Mathradas Amit (Chief Executive Officer) bought 61,957 shares at $24.13 = $1,495,022 on 2026-11-27 `4` [Form 4](x)\n"
            "- **TINY** A (director) bought 100 shares at $10.00 = $1,000 on 2026-12-01 `4` [Form 4](x)\n"
            "- **PLAN** B (director) bought 50,000 shares at $10.00 = $500,000 on 2026-12-01 `4` [Form 4](x) _(bought under a 10b5-1 plan: pre-arranged, not counted in clusters)_\n")
    scans = {dt.date(2026, 12, 1): scan}
    assert len(ct.triage_coverage_problems(scans, {})) == 1                                    # FIVN only
    assert ct.triage_coverage_problems(scans, {dt.date(2026, 12, 8): "FIVN: dismissed"}) == []
    assert len(ct.triage_coverage_problems(scans, {dt.date(2026, 12, 9): "FIVN: late"})) == 1   # outside the week
    assert ct.triage_coverage_problems({dt.date(2026, 11, 30): scan}, {}) == []                # before the rule


def test_split_on_a_followed_name_must_be_logged():
    """Rule 2026-12-14 (OPTT): the feed had the 1-for-6.6, corporate_actions.csv did not, and Yahoo had not adjusted."""
    import datetime as dt
    import check_triggers as ct
    feed = [dict(execution_date="2026-12-14", ticker="OPTT", split_from="6.6", split_to="1.0"),
            dict(execution_date="2026-12-14", ticker="NOBODY", split_from="10.0", split_to="1.0"),
            dict(execution_date="2026-11-02", ticker="OPTT", split_from="10.0", split_to="1.0")]
    assert len(ct.split_problems(feed, [], {"OPTT"})) == 1                                       # not the unfollowed or the old one
    assert ct.split_problems(feed, [dict(ticker="OPTT", ex_date="2026-12-15", kind="split")], {"OPTT"}) == []
    assert len(ct.split_problems(feed, [dict(ticker="OPTT", ex_date="2026-12-15", kind="spin_off")], {"OPTT"})) == 1


def test_filing_trigger_matches_a_later_scan_line():
    from check_triggers import filing_trigger_problems
    scan = "- **KNOP** KNOT Offshore Partners LP, filed by Knutsen NYK `SCHEDULE 13D/A` [filing index](x)\n"
    r = row(id="T024", ticker="KNOP", kind="filing", value="SCHEDULE-13D/A@KNOP", set_date="2026-11-21",
            status_date="2026-12-15", deadline="2027-02-18")
    assert filing_trigger_problems([r], {date(2026, 12, 21): scan})
    # a 'not fired' note dated on or after the scan clears it; other forms and tickers don't match
    assert not filing_trigger_problems([dict(r, status_date="2026-12-21")], {date(2026, 12, 21): scan})
    assert not filing_trigger_problems([dict(r, value="8-K@KNOP")], {date(2026, 12, 21): scan})
    assert not filing_trigger_problems([dict(r, value="SCHEDULE-13D/A@KNO")], {date(2026, 12, 21): scan})
