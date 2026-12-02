# TF1 read (2 Dec 2026)

Rules: [PREREG_TF1.md](PREREG_TF1.md) (21 Oct 2026). Code: `tf1_read.py`, committed before it was run (9f907aee). Run once, on settled closes to 1 Dec 2026, when both groups had passed 40 judged items.

## Result: PASS on all three conditions

| | Pass group (all four conditions) | Fail group |
|---|---|---|
| Judged items | 48 | 107 |
| Mean excess vs IWM after 1% costs, 20 trading days | +0.3 | -11.0 |
| Median | **+1.4** | -4.8 |
| Beat IWM after costs | 26 of 48 | 41 of 107 |
| Mean without the best two | -0.8 | -12.3 |

- **Difference (pass minus fail): +11.3 points.** 95% interval +6.9 to +15.9 (2,000 draws, whole found days resampled, seed 20261021). Above zero in both halves: +12.1 before 28 Oct, +11.4 from 28 Oct.
- **The pass group's own median excess after costs is +1.4, above zero,** so the extra condition for real money is met.
- Excluded for missing columns: 31. No item lacked prices. Items not yet at 20 days (not part of this read): 386.

## What it means

- **Most of the gap is the fail group losing, not the pass group winning.** Cheap, beaten-down stocks below their 50-day average lost about 11 points against IWM in 20 days. The pass group roughly kept pace with IWM: a median of +1.4, a mean of +0.3, and below zero without its best two.
- **IWM fell in this window** (the pass group's median raw return was -1.4% against IWM's -4.4%). Passing stocks fell less than the market; they did not go up.
- **At this account's 3.5% round-trip cost** the pass group's median excess is about -1.1 and its mean about -2.2. So the filter does not make a buy worth taking at small size; its value is in what it rules out.
- Each condition alone points the same way. Price $5 or more: -0.2 met, -20.7 not met. Within 30% of the 52-week high: -1.0 against -14.2. Above the 50-day average: -4.1 against -9.8. Five-day pre-move above -10: -7.0 against -11.3.
- **Takeable subset** (description only): pass 20 items, median +2.4, 12 of 20 beat IWM; fail 28, median -3.3.
- **Deal-pinned put back** (description only): difference +8.5 (pass 98, fail 179).
- **In-sample 28 Sep to 20 Oct** (formed the idea; not the test): difference +10.2.
- The pre-registration's warning stands: this is the known momentum effect showing up in our own pipeline, not a new edge.

## What changes (as the pre-registration says)

The filter becomes the dated rule for turning a WATCH into a paper TRADE plan, from 2 Dec 2026: entry open $5 or more, within 30% of the 52-week high, above the 50-day average, and not down 10% or more in the five days before. A WATCH that fails it stays a WATCH. Paper first; no real money depends on it, and at 3.5% costs the cost section of any TRADE plan must say the median edge does not cover them.
