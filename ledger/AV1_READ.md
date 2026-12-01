# AV1: how the overdue read will be done (written before it is run)

Written 1 Dec 2026, about 20:00 UK. [PREREG_AV1.md](PREREG_AV1.md) says the analysis runs once 30 primary rows are judged at 20 trading days. That happened on the close of **18 Nov 2026** (32 rows). Nothing in the daily checklist watched for it, so it was missed. Public DOWN calls #18, #21, #22 and #23 were logged after it was due.

**What has been seen before this read:** the 10 Nov progress table (11 judged rows, mean excess -17.3 points), and on 1 Dec a comparison of avoids with IWM (not with matched controls) that showed avoids rising more than IWM from 20 to 30 Nov. No control comparison has been run since 10 Nov.

**The official read** is the sample that was due:
- Primary rows in the register as it stood in commit `58335593`, with 20 trading days complete by the 18 Nov 2026 close.
- Controls exclude the names in that same version of the register and today's watchlist, as the script always has.
- Pass only if all three PREREG_AV1 conditions hold: mean excess below zero; bootstrap 95% interval on the mean below zero (2,000 draws, seed 20261027); mean below zero in both halves, split at the median entry date.

**Also reported, description only:** every primary row judged by the 30 Nov close, and the takeable ones alone.

**Two implementation fixes, neither a change to the rules:** prices go through the split adjustment in calls/build_calls.py (NCT's 8-for-1 reads as +338% without it), and today's unfinished bar is dropped.

**What follows:** the PREREG rule as written. On a fail, public AVOID calls stop until AV2. On a pass, they keep their form.

---

# Result (run 1 Dec 2026, after the method above was committed in e8a0f7f5)

**Official read: PASS on all three conditions.** 29 rows with controls. Mean excess **-15.8 points** (95% -27.4 to -1.6), median -24.5; 22 of 29 fell more than their controls. Halves -14.2 and -18.1. The avoids' median move was -32.6%, the controls' -8.1%. **So public AVOID calls keep their form**, as PREREG_AV1 says.

| sample (description only) | n | mean excess | 95% range |
|---|---|---|---|
| All judged by 30 Nov | 102 | -17.2 | -23.9 to -9.8 |
| Judged after 18 Nov only | 73 | -17.4 | -25.3 to -8.9 |
| **Takeable only, 30 Nov** | **25** | **-9.0** | **-23.6 to +8.1** |
| Takeable, types we call (ongoing supply, warrant supply, distress) | 17 | -7.6 | -29.2 to +17.6 |

**What it doesn't show**
- **The public calls are only ever takeable stocks, and for those the result is not established.** 17 of 25 fell more than their controls, but the range includes zero. One name does much of that: AIOK (+124%). Without it, the takeable mean is -14.9 (-26.6 to -3.5), but dropping it is hindsight.
- **29, not 30.** Three of the 32 rows judged on 18 Nov had no controls. On the next day's close the count was 33 and the result the same (-15.0, -25.4 to -2.6, with today's control pool). So it was due on 18 or 19 Nov.
- **The official range only just clears zero** (-1.6), and a different draw of controls can move it. A check of 200 draws was run afterwards; see below.
- **Attrition:** 6 rows were lost on 18 Nov and 34 by 30 Nov (no prices or no controls), mostly delisted or renamed stocks. Their direction isn't known.
- Rows share dates, and the market values come from the 10 Nov cache scaled to the entry date.

## 200 draws of controls (description only, run after the read)
Each draw took 10 controls at random from the matched stocks among the first 60 candidates (median pool 19 for the official sample, 25 for the takeable one).
- **Official sample:** the mean ran from -18.0 to -14.1 (-15.6 with every matched control). The whole 95% range was below zero in **171 of 200** draws; its top end ran from -4.7 to +1.6. So the average barely depends on the draw, but the pass on condition 2 is not certain: about 1 draw in 7 would have failed it.
- **Takeable stocks (25):** the mean ran from -10.7 to -5.7, and the range was below zero in **0 of 200** draws. The result for the stocks the public calls are made on is not established.
