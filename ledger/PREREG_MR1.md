# MR1: does bad news do less damage after the market has already fallen?

Written 1 Dec 2026, before any event in the sample. The trader's idea ("it's all just conditioning"), kept **separate**: it changes no call, no rule, no record and no post. It is read once.

## Where it came from, and how weak it is
On 1 Dec, after a bad week for the DOWN calls, 705 logged events (14 Sep to 23 Nov, 38 entry days) were split by what IWM did over the five sessions before entry.

| | IWM fell more than 1% | everything else | difference |
|---|---|---|---|
| Scanner bad news (358 events) | -4.5 vs IWM | -8.1 | +3.5 points, 90% range -0.5 to +6.6 |
| Avoids we read (78 events) | -1.3 | -13.1 | +11.8, but only 6 entry days fell |

- **The scanner result includes zero, and it was +0.1 in the first half and +8.6 in the second.** The read avoids have one "fell" event in the first half. So it may be nothing more than November.
- IWM itself bounced after falling throughout this period, which would produce the same pattern.
- It was looked at after the fact, and several splits were tried.

## The claim
Bad-news stocks entered after IWM has fallen more than 1% over the five sessions before entry lose **less** against IWM over the next five sessions than those entered at any other time.

## Samples (kept apart)
- **P, the test:** `ledger/ledger.csv` rows with direction -1, found close $1 or more, $150,000 a day or more, found on or after 2 Dec 2026.
- **S, description:** takeable rows of `ledger/avoid_register.csv` typed ongoing supply, warrant supply or distress, dated on or after 2 Dec 2026.
- **C, description:** public DOWN calls first entered on or after 2 Dec 2026. #23 (OPEN) is included: it was logged on 1 Dec, before its entry.
- A ticker counts once in any five sessions within a sample.

## Measures
- **Entry:** the next session's open after the found date. **Exit:** the close of the fifth session, counting the entry session.
- **Market state:** IWM's last close before entry against its close five sessions earlier. Below -1% is "fell"; everything else is "other".
- **Result:** the stock's move minus IWM's over the same sessions. Prices are split-adjusted and settled (rule 2026-12-01).
- Moves above +400% or below -95% are left out and counted (unadjusted splits). A name with no prices is recorded as `no_price` and counted. Results are written as they mature and never recalculated, so stocks that later delist stay in.

## Pass
Read once, on the first run on or after **29 Jan 2027**, if P has at least 60 events and 12 entry days in each group; otherwise once on the first run on or after **31 Mar 2027**, whatever the size.

MR1 passes only if, in P:
1. the median of "fell" minus the median of "other" is **+3.0 points or more**, and
2. the 90% bootstrap range of that difference is above zero (resampling whole entry days, 4,000 draws, seed 20261201), and
3. the difference is above zero in both halves, split at the median entry day.

**On a pass:** it becomes a candidate rule that needs its own pre-registration and the trader's yes. **On a fail:** it is dead, and goes in the graveyard.

`python ledger/mr1.py` logs events and refuses to show any summary before the read date.
