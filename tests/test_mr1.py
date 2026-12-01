import datetime as dt
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "ledger"))
import mr1  # noqa: E402

D0 = dt.date(2026, 12, 1)
DAYS = [D0 + dt.timedelta(days=i) for i in range(14)]


def bars(closes, opens=None):
    opens = opens or closes
    return [(DAYS[i], opens[i], closes[i], None) for i in range(len(closes))]


def test_prior_move_uses_only_closes_before_entry():
    iwm = bars([100, 101, 102, 103, 104, 110, 999])
    # entry on day 6: last close before it is 110 (day 5), five sessions earlier is 100 (day 0)
    assert mr1.prior_move(iwm, DAYS[6]) == pytest.approx(10.0)


def test_prior_move_is_none_without_six_earlier_sessions():
    assert mr1.prior_move(bars([100, 101, 102]), DAYS[2]) is None


def test_group_line_is_minus_one_percent():
    assert mr1.group(-1.01) == "fell"
    assert mr1.group(-1.0) == "other"
    assert mr1.group(3.0) == "other"


def test_outcome_is_entry_open_to_the_fifth_close():
    s = bars([10, 10, 10, 10, 8, 99], opens=[10, 9, 9, 9, 9, 9])
    i = bars([100, 100, 100, 100, 102, 99])
    o = mr1.outcome(s, i, DAYS[0])
    assert o["exit_date"] == DAYS[4]
    assert o["stock_pct"] == pytest.approx(-20.0)
    assert o["iwm_pct"] == pytest.approx(2.0)
    assert o["vs_iwm"] == pytest.approx(-22.0)


def test_outcome_is_none_until_five_sessions_exist():
    assert mr1.outcome(bars([10, 10, 10]), bars([100, 100, 100]), DAYS[0]) is None


def test_a_ticker_counts_once_in_five_sessions_per_sample():
    ev = [("P", DAYS[0], "AAA"), ("P", DAYS[2], "AAA"), ("P", DAYS[6], "AAA"), ("S", DAYS[2], "AAA")]
    assert mr1.dedupe(ev, DAYS) == [("P", DAYS[0], "AAA"), ("P", DAYS[6], "AAA"), ("S", DAYS[2], "AAA")]


def test_no_summary_before_the_read_date():
    assert mr1.may_read(dt.date(2027, 1, 28)) is False
    assert mr1.may_read(dt.date(2027, 1, 29)) is True
