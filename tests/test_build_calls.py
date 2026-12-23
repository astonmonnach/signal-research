import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "calls"))
import build_calls  # noqa: E402
from build_calls import post_text, side_label  # noqa: E402


def test_long_call_label():
    assert side_label({"direction": "1"}) == "UP"
    assert side_label({"direction": "1", "horizon": "long"}) == "UP (long-term)"


def test_down_call_reads_down_not_short():
    # A cash account cannot short: a -1 call means "don't buy" (rule 2026-10-23), labelled DOWN since 23 Nov 2026.
    assert side_label({"direction": "-1"}) == "DOWN"


def test_post_text_uses_down():
    c = {"id": "2", "direction": "-1", "ticker": "AEHL", "thesis": "ATM of ~70% of Class A", "review_date": "2026-11-20",
         "control": "IWM", "benchmark": "IWM", "invalidation_close": ""}
    assert post_text(c, link=False).startswith("CALL #2 · DOWN $AEHL")


# Rule 2026-12-01 (ZONE): Yahoo's daily bar is not settled soon after the close. 38 minutes after the 27 Nov 2026
# early close it still had ZONE at 3.50 (final 3.55) and CABO at 2.01 (final 2.07).
def _bars_for(*days):
    return [(d, 1.0, 1.0, None) for d in days]


def test_todays_bar_is_dropped_until_2000_new_york_even_on_a_half_day():
    import datetime as dt
    day, prev = dt.date(2026, 11, 27), dt.date(2026, 11, 25)
    for h, m in ((10, 0), (13, 24), (13, 38), (16, 35), (19, 59)):
        assert build_calls.settled(_bars_for(prev, day), dt.datetime(2026, 11, 27, h, m)) == _bars_for(prev)


def test_todays_bar_counts_from_2000_new_york():
    import datetime as dt
    day, prev = dt.date(2026, 11, 27), dt.date(2026, 11, 25)
    assert build_calls.settled(_bars_for(prev, day), dt.datetime(2026, 11, 27, 20, 0)) == _bars_for(prev, day)


def test_an_earlier_session_and_an_empty_list_are_left_alone():
    import datetime as dt
    prev = dt.date(2026, 11, 25)
    assert build_calls.settled(_bars_for(prev), dt.datetime(2026, 11, 27, 9, 0)) == _bars_for(prev)
    assert build_calls.settled([], dt.datetime(2026, 11, 27, 9, 0)) == []


def test_empty_yahoo_bar_is_filled_from_massive_unless_a_split_is_near(tmp_path, monkeypatch):
    import datetime as _dt
    import build_calls as _bc
    raw = tmp_path / "research/runners/work/raw"; raw.mkdir(parents=True)
    (raw / "2026-12-22.csv").write_text("T,v,vw,o,c,h,l,t,n\nDEI,1,1,9.9,9.77,10,9.7,0,1\n", encoding="utf-8")
    (tmp_path / "ledger").mkdir()
    ca = tmp_path / "ledger/corporate_actions.csv"
    ca.write_text("ticker,ex_date,kind,ratio,receive_ticker,source\n", encoding="utf-8")
    monkeypatch.setattr(_bc, "ROOT", tmp_path)
    assert _bc.raw_bar("DEI", _dt.date(2026, 12, 22)) == (9.9, 9.77)
    assert _bc.raw_bar("DEI", _dt.date(2026, 12, 21)) == (None, None)
    ca.write_text("ticker,ex_date,kind,ratio,receive_ticker,source\nDEI,2027-01-05,split,0.1,DEI,x\n", encoding="utf-8")
    assert _bc.raw_bar("DEI", _dt.date(2026, 12, 22)) == (None, None)
