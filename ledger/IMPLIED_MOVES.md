# Options: expected move vs actual move

Paper only. Before each dated event we record the move the options market expects (the at-the-money straddle). After expiry we record the move that happened, and what buying that straddle would have made. The question: does nth know better than the options market how big a move will be? Judge after 20-30 settled events. Built by `collectors/implied_moves.py` from CBOE delayed quotes.

**Settled:** 33 · actual move bigger than expected in 14/33 · average straddle result +19.4%

| logged | ticker | event | event date | expiry | spot | expected move | straddle cost | spread | nth view | actual | straddle result |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-10-06 | MOD | THRM pays $2.07 special dividend; MOD pro forma 8-K/A due | 2026-10-07 | 2026-10-16 | $191.01 | ±9.6% | $18.20 @ 190.0 | 18.5% | - | 22.1% | 126.0% |
| 2026-10-06 | THRM | THRM pays $2.07 special dividend; MOD pro forma 8-K/A due | 2026-10-07 | 2026-10-16 | $32.30 | ±8.9% | $2.60 @ 32.93 | 47.5% | - | 10.1% | 49.6% |
| 2026-10-12 | SKYA | SKYA: $3.00 issuer tender due to start; offer papers (SC TO- | 2026-10-15 | 2026-10-16 | $2.58 | ±15.5% | $0.40 @ 2.5 | 25.4% | smaller | 2.7% | -62.5% |
| 2026-10-12 | MSGS | MSGS: record date for the Rangers spin-off (1 MSGR per 2 MSG | 2026-10-20 | 2026-11-20 | $402.30 | ±7.3% | $29.45 @ 400.0 | 16.7% | none | 24.5% | 227.4% |
| 2026-10-12 | MSGS | MSGS: Rangers spin-off effective; MSGS becomes MSGK | 2026-10-26 | 2026-11-20 | $402.30 | ±7.3% | $29.45 @ 400.0 | 16.7% | none | 24.5% | 227.4% |
| 2026-10-20 | MG | MG: go-shop for a higher bid than H.I.G.'s $20.35 ends 11:59 | 2026-10-27 | 2026-11-20 | $21.44 | ±21.1% | $4.53 @ 25.0 | 154.2% | none | 5.8% | 6.2% |
| 2026-10-19 | SKYA | SKYA: $3.00 tender expires one minute after 11:59 pm New Yor | 2026-10-29 | 2026-11-20 | $2.57 | ±42.5% | $1.02 @ 2.5 | 50.2% | none | 15.2% | -68.6% |
| 2026-10-29 | SKYA | SKYA: tender NOT expiring today; extended to Thu 12 Nov (rel | 2026-10-29 | 2026-11-20 | $2.95 | ±28.8% | $0.85 @ 2.5 | 93.3% | none | 26.1% | -62.4% |
| 2026-10-06 | HZO | HZO antitrust (HSR) waiting period ends | 2026-10-30 | 2026-11-20 | $52.35 | ±10.0% | $5.22 @ 50.0 | 175.8% | smaller | 0.9% | -46.0% |
| 2026-10-21 | WHF | WHF: record date for the $0.17 special distribution (paid 10 | 2026-10-30 | 2026-11-20 | $7.61 | ±10.5% | $0.80 @ 7.5 | 174.9% | none | 4.5% | -43.8% |
| 2026-10-28 | MTUS | MTUS: Q3 results after the close (open position, trade #1) | 2026-11-02 | 2026-11-20 | $21.13 | ±11.5% | $2.40 @ 20.0 | 16.2% | none | 26.5% | 86.3% |
| 2026-10-06 | MTUS | MTUS Q3 earnings call: thesis check for trade #1 | 2026-11-03 | 2026-11-20 | $21.04 | ±12.7% | $2.65 @ 20.0 | 13.7% | none | 26.2% | 68.7% |
| 2026-10-14 | MTUS | MTUS Q3 earnings call 14:00 UK: thesis check for trade #1 (r | 2026-11-03 | 2026-11-20 | $20.56 | ±10.3% | $1.93 @ 20.0 | 55.2% | none | 24.5% | 131.6% |
| 2026-10-28 | MTUS | MTUS: Q3 call 9am New York = 14:00 UK | 2026-11-03 | 2026-11-20 | $21.13 | ±11.5% | $2.40 @ 20.0 | 16.2% | none | 26.5% | 86.3% |
| 2026-10-21 | WHF | WHF: Q3 results and call, 1:00 pm New York = 18:00 UK (corre | 2026-11-09 | 2026-11-20 | $7.61 | ±10.5% | $0.80 @ 7.5 | 174.9% | none | 4.5% | -43.8% |
| 2026-10-20 | CSR | CSR: merger vote (IRT 3.80 shares per CSR share) | 2026-11-10 | 2026-11-20 | $54.87 | ±7.7% | $4.22 @ 55.0 | 119.1% | none | 0.1% | -97.6% |
| 2026-10-06 | HZO | HZO merger vote ($53 cash) | 2026-11-11 | 2026-11-20 | $52.35 | ±10.0% | $5.22 @ 50.0 | 175.8% | smaller | 0.9% | -46.0% |
| 2026-10-29 | SKYA | SKYA: $3.00 tender expires one minute after 11:59 pm New Yor | 2026-11-12 | 2026-11-20 | $2.95 | ±28.8% | $0.85 @ 2.5 | 93.3% | smaller | 26.1% | -62.4% |
| 2026-11-02 | ACB | ACB: Q2 FY27 results before the open, call 8:00am New York ( | 2026-11-12 | 2026-11-20 | $4.10 | ±14.0% | $0.57 @ 4.0 | 93.9% | smaller | 1.5% | -71.9% |
| 2026-11-02 | SKYA | SKYA: tender expiry confirmed in Amendment No. 4, which drop | 2026-11-12 | 2026-11-20 | $2.98 | ±31.1% | $0.93 @ 2.5 | 41.0% | smaller | 26.8% | -65.6% |
| 2026-11-12 | CTVA | CTVA and VYLR: Q3 results before the earnings call (10-Qs la | 2026-11-12 | 2026-11-20 | $9.29 | ±10.2% | $0.95 @ 10.0 | 63.0% | none | 15.1% | 122.1% |
| 2026-11-12 | VYLR | CTVA and VYLR: Q3 results before the earnings call (10-Qs la | 2026-11-12 | 2026-11-20 | $72.10 | ±7.8% | $5.65 @ 70.0 | 29.7% | none | 5.6% | -66.2% |
| 2026-10-28 | NKLR | NKLR: annual meeting (includes extending the time to prepare | 2026-11-16 | 2026-11-20 | $2.13 | ±32.9% | $0.70 @ 2.5 | 42.4% | none | 5.6% | -30.0% |
| 2026-11-02 | ARTV | ARTV: Q3 10-Q due (first wind-down cost estimate? T018) | 2026-11-16 | 2026-11-20 | $4.21 | ±22.0% | $0.93 @ 5.0 | 83.3% | none | 10.2% | 31.2% |
| 2026-10-26 | SYNA | SYNA: vote on onsemi's $123 cash deal (9:00 Pacific = 17:00  | 2026-11-17 | 2026-11-20 | $117.39 | ±2.5% | $2.90 @ 115.0 | 71.4% | smaller | 1.4% | -74.5% |
| 2026-10-06 | MOD | MOD Investor Day (continuing business outlook) | 2026-11-18 | 2026-11-20 | $191.01 | ±22.4% | $42.50 @ 190.0 | 11.8% | smaller | 34.7% | 53.7% |
| 2026-10-20 | LCII | LCII/PATK: merger votes (LCI 9:00, Patrick 10:00 New York);  | 2026-11-18 | 2026-11-20 | $81.92 | ±10.5% | $8.30 @ 80.0 | 81.8% | none | 20.5% | 125.3% |
| 2026-11-16 | ACB | ACB: record date for the 23 Dec special meeting on the Organ | 2026-11-18 | 2026-11-20 | $4.90 | ±6.1% | $0.30 @ 5.0 | 131.4% | - | 15.1% | 180.0% |
| 2026-10-07 | WHF | WHF: $85M notes mature in December, check refinancing | 2026-12-01 | 2027-01-15 | $7.00 | ±18.2% | $1.27 @ 7.5 | 146.0% | none | open |  |
| 2026-10-21 | ACB | ACB: Curaleaf's hostile exchange offer expires (11:59 pm Mou | 2026-12-04 | 2026-12-18 | $3.95 | ±19.0% | $0.75 @ 4.0 | 130.0% | none | 0.8% | -97.3% |
| 2026-11-05 | ACB | ACB: Curaleaf's competing offer expires (Organigram deal pen | 2026-12-04 | 2026-12-18 | $5.21 | ±12.5% | $0.65 @ 5.0 | 51.0% | none | 23.6% | 56.9% |
| 2026-10-13 | HZO | HZO earliest close | 2026-12-07 | 2027-01-15 | $52.33 | ±6.1% | $3.18 @ 50.0 | 82.9% | smaller | open |  |
| 2026-11-09 | MSGK | MSGK: annual meeting (MSG Knickerbockers, formerly MSGS) | 2026-12-08 | 2026-12-18 | $311.22 | ±7.8% | $24.10 @ 310.0 | 17.9% | smaller | 3.2% | -53.7% |
| 2026-10-16 | RYAM | RYAM: company promised a clear path forward in Q4 2026 | 2026-12-15 | 2026-12-18 | $7.11 | ±20.3% | $1.38 @ 7.0 | 100.0% | none | 32.3% | 58.7% |
| 2026-11-18 | PTC | PTC: vote on Schneider $205 cash (11am ET); HSR, CFIUS and f | 2026-12-17 | 2026-12-18 | $195.84 | ±2.7% | $4.38 @ 200.0 | 100.9% | smaller | 0.0% | -6.4% |
| 2026-11-05 | ACB | ACB/OGI: target date for both shareholder meetings on the Or | 2026-12-23 | 2027-01-15 | $5.21 | ±15.6% | $0.68 @ 5.0 | 66.7% | none | open |  |
| 2026-11-11 | ACB | ACB: special meeting on the Organigram arrangement confirmed | 2026-12-23 | 2027-01-15 | $5.11 | ±15.7% | $0.80 @ 5.0 | 62.5% | none | open |  |
| 2026-11-02 | TENX | TENX: lead-plaintiff deadline in the securities class action | 2026-12-28 | 2027-01-15 | $1.79 | ±43.7% | $0.82 @ 2.0 | 113.8% | none | open |  |
| 2026-11-02 | PUSA | PUSA: second third of merger lock-up shares released (90 day | 2026-12-30 | 2027-01-15 | $1.68 | ±134.1% | $2.25 @ 2.5 | 125.7% | none | open |  |
| 2026-11-02 | GPRO | GPRO: outside date for the $1.14 cash plus stock takeover (a | 2026-12-31 | 2027-01-15 | $0.93 | ±32.2% | $0.30 @ 1.0 | 34.3% | none | open |  |
| 2026-11-09 | ACB | ACB: earliest closing of the Organigram arrangement | 2027-01-06 | 2027-01-15 | $5.16 | ±16.8% | $0.70 @ 5.0 | 75.0% | none | open |  |
