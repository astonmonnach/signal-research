# CHDN: Churchill Downs Inc
<!-- DEEP DIVE (hand-written; generators never touch this part) -->
*Dossier written 5 Oct 2026 (~16:00 UK). Primary sources: CHDN 8-Ks, 10-Q and earnings releases. Prices: Yahoo; "5 Oct" = intraday at ~11:00 ET.*

## 1. What it is, and why it's on the watchlist
- **Churchill Downs** runs live racing (the Kentucky Derby), historical racing machines (HRMs), TwinSpires online wagering and regional casinos.
- LTM revenue ≈ $2.99bn; **LTM adjusted EBITDA ≈ $1.24bn** (FY25 $1,205.3M plus H1 2026 $734M minus H1 2025 $696M; [FY25 release](https://www.sec.gov/Archives/edgar/data/20212/000002021226000023/ex991pressrelease02-25x26.htm), [Q2 release](https://www.sec.gov/Archives/edgar/data/20212/000002021226000058/ex991pressrelease07-29x26.htm)).
- Net debt ≈ $4.60bn (bank-defined net leverage 3.7×). 69.7M shares, so a ~$5.4bn market cap at $77.75; EV ≈ $10bn, **~8× EBITDA** ([10-Q](https://www.sec.gov/Archives/edgar/data/20212/000002021226000059/chdn-20260630.htm)).
- **Found:** first catalyst scan (X post) and the market scan, 28 Sep, at **$75.72**, tagged "strategic alternatives 8-K". 2 Oct close $76.05; 5 Oct ~$77.75.

## 2. Thesis: the logged catalyst was a false positive
| step | content |
|---|---|
| **Logged event (wrong)** | The [28 Sep 8-K](https://www.sec.gov/Archives/edgar/data/20212/000119312526403885/d166307d8k.htm) (event 25 Sep, Items 1.01 and 2.03) is a **refinancing**. The revolver and term loan A are extended from 2029 to 2031, and a new **$500M term loan B due 2033** is priced at SOFR+175 (issued at 99.875). The [Ex. 99.1](https://www.sec.gov/Archives/edgar/data/20212/000119312526403885/d166307dex991.htm) also covers the **redemption of the $600M 5.50% 2027 notes on 19 Oct**. "Strategic alternative review" appears **only in the risk-factor boilerplate**. This is the scanner's known false-positive pattern (commit 5719ce6). |
| **The real event (old)** | [8-K Item 8.01, 29 Jul 2026](https://www.sec.gov/Archives/edgar/data/20212/000002021226000056/chdn-20260729.htm): "The Company is exploring various options to sell the following wholly owned regional gaming properties". It names nine: Calder, Terre Haute, Hard Rock Iowa, Oxford, Ocean Downs, Harlow's, Riverwalk, del Lago and Presque Isle. "The Company has not set a timetable." There has been no update since. |
| **Reason (who is paid to act)** | Buyers of regional casinos (regional operators, or casino REITs on sale-leasebacks) **[INFERENCE]**, and state gaming regulators. No forced party and no deadline. |
| **Confirmation** | A signed sale with a disclosed multiple; proceeds used to deleverage or restart buybacks ($500M authorised, none bought in H1). |
| **Target** | None. |
| **Invalidation** | No buyer, or sales at low multiples. |

## 3. Evidence
- **For:** a record Q2; maturities pushed out to 2031–33.
- **Against:**
  - Gaming segment adjusted EBITDA grew only +$6M in Q2.
  - HRM venues in central Virginia lost ~$5M of EBITDA to competition (Q2 release).
  - The fixed 5.5% notes are being replaced with floating-rate debt.
  - No buybacks.
  - Insider activity is only director phantom-unit deferrals.
  - Vanguard's 13G (5.01%) is passive.

## 4. What has already re-rated: down, with the sector
| window | CHDN | BYD | PENN | DKNG | XLY | IWM |
|---|---|---|---|---|---|---|
| 29 → 30 Jul (Q2 results and the sale-review 8-K, both 29 Jul) | **−6.6%** (88.53 → 82.69) | | | | | +1.4% |
| 29 Jul → 5 Oct | −12% (to 77.75) | | | | | |
| YTD | **−31.7%** (113.78 → 77.75) | −21% | 0% | −46% | −7.7% | +14.5% |
| 28 Sep → 5 Oct | +2.7% | −1.2% | −1.3% | −5.3% | +1.1% | +0.6% |

- The asset-sale news re-rated the stock **down**, not up. The 28 Sep −5.1% came in a sector-wide fall (BYD −2.9%, PENN −2.6%, DKNG −3.9%), cause **[UNVERIFIED]**.
- The stock is 34% below its 52-week high ($118.35).

## 5. Branches
- **Likely buyers [INFERENCE]:** BYD, PENN, BALY, GDEN (operators); GLPI, VICI (REITs).
- **Equity affiliates:** Rivers Des Plaines, Miami Valley.
- **Forced flows:** none found.
- **Other tickers affected:** GLPI, VICI, BYD, PENN, DKNG (online competitor).

## 6. METHOD gates and score (event-driven mapping)
- **G1:** the nine casinos' share of EBITDA is **[UNVERIFIED]**.
- **G2: n/a.**
- **G3: pass.** It de-rated.
- **G4: FAIL as logged.** The 28 Sep filing doesn't say what the log says.
- **G5: pass.**

| factor | score | why |
|---|---|---|
| Payoff size | 1 | |
| Certainty | 0 | no deal |
| Coverage | 0 | large cap, covered |
| Date visibility | 0 | no timetable |
| Behavioural signal | 0 | no buybacks or insider buys |
| **Total** | **1/10** | **kill** |

## 7. Risks
Sector de-rating (online and HRM competition), floating-rate debt, and no-sale risk. **The idea as logged is wrong on the facts.**

## 8. Key dates
| date | event |
|---|---|
| 19 Oct | $600M 5.50% 2027 notes redeemed (revolver-funded) |
| ~22 Oct **[INFERENCE: last year's date]** | Q3 results: any update on the casino sales |
| 2028 | $700M notes, the next maturity |

## 9. Verdict: AVOID (kill), score 1/10
- Keep the ledger row; it's a useful **false-positive** data point for the scanner. Fix: ignore "strategic alternative(s)" when it appears only in a forward-looking-statements paragraph.
- **What would change it:** a signed sale of the regional casinos at ≥8× EBITDA, with the proceeds going to buybacks. That would be a new, dated event; log it fresh.

<!-- AUTO (generated by reports/build_stocks.py; everything below is rewritten on each run) -->
## Status

- **Tracked because:** [watchlist](../watch/watchlist.json); `idea_catalyst` logged 2026-09-28 (first catalyst scan (X post 28 Sep))
- **Latest price:** $95.89 (2026-12-29, ledger) · 1d +0.6%, 5d +2.8%, 20d +0.8% (market context, 2026-12-29)
- **Since first found:** **+26.6%** (found 2026-09-28 via `8k_strategic_review` at $75.72). From the next open $76.00: +26.2% vs IWM -4.9% = **+31.1 pts** vs IWM; direction +1 → excess +31.1% (91 days)
  - 3 more ledger rows: see Performance since found
- **Peers / sympathy:** no flag (self 5d +2.8% vs peer median +2.1%). Peer groups: SIC 7948 (1) ([market context](../watch/context/latest.json), 2026-12-29)
- **Next dated events:** none in the [calendar](../calendar/catalyst-dates.ics)
- **Files:** [ledger](../ledger/LEDGER.md) · [all dossiers](README.md)

## Timeline

Every dated mention, newest first: S1 signals, the market-wide scan, watchlist filings, press releases, ideas and setups logged, triage notes, trades, past calendar events and research notes. One line per date; the date links to that day's scan.

- **[2026-12-29](../scans/2026-12-29.md#watchlist-filings)**: Filings: `8-K` 23 Dec
- **[2026-12-28](../scans/2026-12-28.md)**: Calendar: Re-check the first scan: WHF, CHDN, RYAM ([calendar](../calendar/catalyst-dates.ics))
- **[2026-12-23](../scans/2026-12-23.md#press-releases)**: Press: Churchill Downs Incorporated Announces Agreements to Sell Terre Haute Casino Resort and del Lago Resort &… (GlobeNewswire) ([release](https://www.globenewswire.com/news-release/2026/12/23/3426685/12388/en/churchill-downs-incorporated-announces-agreements-to-sell-terre-haute-casino-resort-and-del-lago-resort-casino-to-clairvest-group-inc-for-940-million.html)) · Press: Clairvest Agrees to Acquire Terre Haute and del Lago from Churchill Downs (GlobeNewswire) ([release](https://www.globenewswire.com/news-release/2026/12/23/3426689/0/en/clairvest-agrees-to-acquire-terre-haute-and-del-lago-from-churchill-downs.html)) · Market scan: 8-K trigger phrase "strategic alternatives" (strategic review / alternatives) (5d before +2.3%, found day +0.6%) ([filing](https://www.sec.gov/Archives/edgar/data/20212/000002021226000093/projectoaks-clairvestxthan.htm)) · Filings: `8-K` 21 Dec
- **[2026-11-10](../scans/2026-11-10.md)**: Research: Two-month review: what we flagged, why, and what it did (- **Kills:** CHDN, killed on 5 Oct as a false positive, is +26.8% since. TWST, marked AVOID the same day, is…) ([note](../research/review/2026-11-10/REPORT.md))
- **[2026-11-05](../scans/2026-11-05.md#watchlist-filings)**: Filings: `SCHEDULE 13G` 5 Nov
- **[2026-11-02](../scans/2026-11-02.md)**: Research: Research: Mon 2 Nov 2026 (- **CHDN, a dropped idea that rose:** the 5 Oct kill (at $77.57) said the "strategic alternatives" 8-K was a…) ([note](../research/daily/2026-11-02.md))
- **[2026-11-01](../scans/2026-11-01.md#watchlist-filings)**: Filings: `8-K` ×3 28 Oct, `10-Q` 28 Oct
- **[2026-10-29](../scans/2026-10-29.md)**: Research: Research: Thu 29 Oct 2026 (- **Watchlist:** CHDN record Q3 and a $750M buyback (see the 2 Nov note on the CHDN kill). TALO: Slim sold…) ([note](../research/daily/2026-10-29.md))
- **[2026-10-28](../scans/2026-10-28.md#market-wide-scan)**: Market scan: 8-K trigger phrase "bio-mention (strategic alternatives)" (other phrase (go-shop, bio-mention)) ([filing](https://www.sec.gov/Archives/edgar/data/20212/000002021226000086/a10282026boardannouncement.htm)) · Market scan: 8-K trigger phrase "strategic alternatives" (strategic review / alternatives) (5d before -1.8%, found day +0.5%) ([filing](https://www.sec.gov/Archives/edgar/data/20212/000002021226000088/a10282026750sharerepurchas.htm))
- **[2026-10-27](../scans/2026-10-27.md)**: Research: Research: Tue 27 Oct 2026 (- 47 active AVOIDs were missing from IBKR's AVOID list, which still held a reversed one (TKNO) and two killed…) ([note](../research/daily/2026-10-27.md))
- **[2026-09-28](../scans/2026-09-28.md#new-setups)**: Logged as `idea_catalyst` (direction +1): strategic alternatives 8-K; source: first catalyst scan (X post 28 Sep) ([manual_calls.csv](../ledger/manual_calls.csv)) · Market scan: 8-K trigger phrase "strategic alternatives" (strategic review / alternatives) (5d before -2.6%, found day -5.1%) ([filing](https://www.sec.gov/Archives/edgar/data/20212/000119312526403885/d166307dex991.htm))

## Performance since found

Every [ledger](../ledger/LEDGER.md) row for CHDN ([rules](../ledger/RULES.md)): found = close on the day it was found; entry = next session's open; IWM over the same entry → now window; excess = direction × (return − IWM).

| found | category | dir | 5d before | found day | $vol/day | found @ | entry @ | now | since found | since entry | IWM | excess | days | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-28 | `8k_strategic_review` | +1 | -2.6% | -5.1% | $92.0M | $75.72 | $76.00 | $95.89 | +26.6% | +26.2% | -4.9% | +31.1% | 91 | live |
| 2026-09-28 | `idea_catalyst` | +1 | -2.6% | -5.1% | $92.0M | $75.72 | $76.00 | $95.89 | +26.6% | +26.2% | -4.9% | +31.1% | 91 | live |
| 2026-10-28 | `8k_strategic_review` | +1 | -1.8% | +0.5% | $88.8M | $81.95 | $86.63 | $95.89 | +17.0% | +10.7% | -5.6% | +16.3% | 61 | live |
| 2026-12-23 | `8k_strategic_review` | +1 | +2.3% | +0.6% | $97.5M | $93.15 | $93.12 | $95.89 | +2.9% | +3.0% | -0.4% | +3.3% | 5 | live |
