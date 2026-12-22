# Stock dossiers
<!-- DEEP DIVE (hand-written; generators never touch this part) -->
*Hand-written index of the deep dives, 5 Oct 2026 (~16:00 UK). Each file's top section is the dossier; the AUTO part under it (status, timeline, ledger rows) is generated.*

**How to read the scores:**
- Scores use the METHOD card (`nth-order-pipeline/METHOD.md` stage 5): **≥8 write up, 5–7 watchlist, ≤4 kill**. **Any failed gate (G1–G5) means kill, whatever the score.**
- Supply-chain nodes (MTUS, ELMT, TWST) use the stock gates.
- Event-driven names use the mapping from `research/filings-2026-10-04/market-scan-deep.md`: payoff / certainty / coverage / date visibility / behavioural signal.
- Prices "found @" come from `ledger/ledger.csv`. "5 Oct" is intraday at ~11:00 ET.

## Open position
| ticker | one-line thesis | found @ | 5 Oct | verdict | score |
|---|---|---|---|---|---|
| [MTUS](MTUS.md) | Sole-source DLA HF-1 shell-steel IDIQ ($995M ceiling) with a **funded $125M first order** (~77% of 2025 A&D sales); +12 pts vs IWM since the award, still below the August high | 25 Sep @ $18.84 | ~$21.09 | **OWN** (trade #1; exit on a close < $17; thesis check at Q3 on 6 Nov) | **7/10** |

## Watchlist and ideas
| ticker | one-line thesis | found @ | 5 Oct | verdict | score |
|---|---|---|---|---|---|
| [ELMT](ELMT.md) | DoW bought **$200M of equity** and DLA guaranteed a **$150M minimum** on a $2B tungsten IDIQ. Priced in one day (+33%); IPO lock-up (68% of shares) ends ~19–22 Oct | 25 Sep @ $19.64 | ~$21.19 | **AVOID now; watch the lock-up supply** | 8/10, **G3 fail = kill** |
| [RYAM](RYAM.md) | Sale review to conclude in Q4 2026. AIP's rejected $11–12 bid; AIP holds 5% at $7.48 and is inside the process. Premium fully unwound | 28 Sep @ $8.15 | ~$7.10 | **WATCH** | **6/10** |
| [MOD](MOD.md) | Post-RMT data-centre cooling: customer prepaid **$165M** on a $4B+ capacity deal; Investor Day 18 Nov; possible S&P / GICS forced buyers | 30 Sep @ $187.20 | ~$185.05 | **dropped, no call** (4 Nov: Data Centers margin 19.7%, T002 failed) | 5/10 |
| [THRM](THRM.md) | 23.7M unwanted shares sent to MOD holders, against a **$400M buyback** (~22% of market cap) at ~6× EBITDA; ex-dividend date unclear | 29 Sep @ $33.92 | ~$32.90 | **AVOID (kill: closed $28.61 on 19 Oct, below the $28.92 line)** | 5/10 |
| [WHF](WHF.md) | BDC at **0.60× NAV** with a special committee exploring a sale; $85M of notes due in December force action | 28 Sep @ $6.97 | ~$7.04 | **tracked, no call** (15 Dec: T003 expired, no sale or clean refinancing by the December notes) | 5/10 |
| [CTVA](CTVA.md) | The real forced seller of the Corteva split (S&P 500 → MidCap 400 at the 5 Oct close); ~5.7× EBITDA with an unquantified PFAS tail | 29 Sep @ $77.87 (pre-spin) | ~$12.12 | **tracked, no call** (20 Oct trigger rule: no dated trigger; the 5-session test ended about 13 Oct ungraded) | 4/10 (kill band) |
| [TWST](TWST.md) | The lock-up overhang was tested and absorbed (new high on 5 Oct); +530% YTD, ~31× sales | 30 Sep @ $193.24 | ~$199.98 | **AVOID** | 3/10 (G2, G3 fail) |
| [VYLR](VYLR.md) | Seed spin went straight into the S&P 500, so there is no forced seller; ~20× EBITDA | 1 Oct @ $68.26 | ~$69.39 | **tracked, no call** (20 Oct trigger rule: no dated trigger) | 2/10 (G3 fail) |
| [HMH](HMH.md) | Resale S-1 for 31.9M shares (2.6× the Class A float), **not yet effective**; test case for "buy after absorption" | 28 Sep @ $19.28 | ~$19.12 | **tracked, no call** (20 Oct trigger rule: no dated trigger; the overhang test continues as observation) | 2/10 |
| [CHDN](CHDN.md) | The logged "strategic alternatives" 8-K was a **refinancing** (false positive); the real casino-sale review dates from 29 Jul | 28 Sep @ $75.72 | ~$77.75 | **AVOID (kill)** | 1/10 (G4 fail as logged) |

## Setups (watch-only forward test, KNRX-like screen, logged 4 Oct)
| ticker | one-line status | found @ | 5 Oct | verdict | score |
|---|---|---|---|---|---|
| [GOVX](GOVX.md) | Already a Nasdaq **delisting determination** (no compliance period after a 1:25 split in Jan); hearing 13 Oct; the 27 Oct vote unlocks warrants equal to 113% of shares | $0.320 | ~$0.336 | AVOID | 6/10, G5 fail |
| [SNTI](SNTI.md) | Celadon control deal plus a 1:20–1:50 split, voted **8 Oct**; resale of note shares equal to 82% of outstanding | $0.322 | ~$0.323 | AVOID | 6/10, kill (certainty 0) |
| [DYAI](DYAI.md) | Small (9%) warrant resale; deficiency deadline 24 Mar 2027; a 2:1–10:1 split is already authorised | $0.460 | ~$0.467 | AVOID | 5/10, G5 fail |
| [GXAI](GXAI.md) | Warrant resale of 56% at $0.95; **trades below cash** (~$5.7M market cap vs ~$14M); no going-concern doubt | $0.516 | ~$0.497 | AVOID | 5/10, G5 fail |
| [VHUB](VHUB.md) | $100M equity line plus 5.3M shares paid to marketing and service firms; deadline 1 Mar 2027 | $0.480 | ~$0.458 | AVOID | 5/10, G5 fail |
| [FLD](FLD.md) | $25M Roth equity line equal to 94% of shares; 1:2–1:50 split vote 22 Oct | $0.541 | ~$0.569 | AVOID | 6/10, G5 fail |
| [GWH](GWH.md) | **NYSE suspended it 2 Oct; now OTC as GWHT** (~−41%); two delisting determinations; drop from the test | $0.157 (1 Oct) | ~$0.09 (GWHT) | AVOID | 6/10, G5 fail (OTC) |
| [HCTI](HCTI.md) | **Delisting determination, no compliance period** (cumulative splits of 1-for-14,940); hearing request due 8 Oct; the "EFFECT" was a no-new-shares POS AM; the spike already came on 23 Sep | $0.725 | ~$0.581 | AVOID | 6/10, G5 fail |
| [POLA](POLA.md) | Variable-price "death-spiral" converts equal to 201% of shares; equity deadline 28 Oct; split vote 14 Oct | $1.16 | ~$1.14 | AVOID | 6/10, G5 fail |
| [CYAB](CYAB.md) | Resale overhang of 123%, $794K cash; deficiency deadline 7 Dec | $0.200 | ~$0.208 | AVOID | 5/10, kill |

## Cross-cutting findings from this pass
- **The DLA stockpile pot is bigger on paper and tighter in cash.** Ceilings total ≈$4.0bn: Rio Tinto's $995M high-purity aluminium award, announced 25 Sep, was missing from the earlier ≈$3.0bn. That compares with $2bn appropriated under P.L. 119-21 §20004(a)(40). Committed money is MTUS's $125M order and ELMT's $150M minimum.
- **"Check the timestamp" catches:**
  - THRM's "−27% pre-priced" was measured from a one-day +26.5% spike.
  - TWST's "+349% this year" was measured from 28 Jan; YTD is +495% to 2 Oct.
  - GWH's "2 Oct close" is really the 1 Oct close.
  - CHDN and WHF catalysts were 2 months and 13 days old when found.
- **Scanner fixes:** ignore "strategic alternatives" when it appears only in a forward-looking paragraph (CHDN); don't count a POS AM as EFFECT supply (HCTI); check exchange status before logging (GWH).

<!-- AUTO (generated by reports/build_stocks.py; everything below is rewritten on each run) -->
# Stock dossiers

One file per stock: every ticker on the watchlist (`watch/watchlist.json`), in `ledger/manual_calls.csv` or in `journal/trades.csv`. The top of each file is a hand-written deep dive; everything below the AUTO marker (status, timeline of every dated mention, performance since found) is rebuilt by `reports/build_stocks.py` every weekday morning.

## Watchlist

| ticker | company | latest | since first found | vs IWM | last mention |
|---|---|---|---|---|---|
| [ACB](ACB.md) | Aurora Cannabis Inc | $3.81 (22 Dec) | -4.0% since 20 Oct | -0.3 pts | [2026-12-16](../scans/2026-12-16.md) |
| [ALEC](ALEC.md) | Alector, Inc. | $3.38 (22 Dec) | +84.0% since 16 Oct | +85.2 pts | [2026-12-08](../scans/2026-12-08.md) |
| [ARTV](ARTV.md) | Artiva Biotherapeutics, Inc. | $4.51 (22 Dec) | +5.7% since 27 Oct | +9.0 pts | [2026-12-19](../scans/2026-12-19.md) |
| [BMBL](BMBL.md) | Bumble Inc. | $6.03 (22 Dec) | +1.4% since 13 Oct | +4.2 pts | [2026-12-19](../scans/2026-12-19.md) |
| [BMEZ](BMEZ.md) | BlackRock Health Sciences Term Trust | $17.08 (22 Dec) | +4.8% since 16 Oct | +6.9 pts | [2026-11-21](../scans/2026-11-21.md) |
| [BMM](BMM.md) | private placement [6-K](https://www.sec.gov/Archives/edgar/data/1732379/000155485526002139/ex991_1.htm) | $2.23 (22 Dec) | -48.1% since 20 Oct | -44.5 pts | [2026-12-16](../scans/2026-12-16.md) |
| [BORR](BORR.md) | Borr Drilling Ltd | $4.99 (22 Dec) | +1.3% since 12 Oct | +4.7 pts | [2026-12-19](../scans/2026-12-19.md) |
| [BRSP](BRSP.md) | BrightSpire Capital, Inc. | $3.19 (22 Dec) | -20.7% since 29 Sep | -13.2 pts | [2026-12-09](../scans/2026-12-09.md) |
| [BYRN](BYRN.md) | Roth Adam L. (director) bought 15,000 shares at $4.69 = $70,375 on 2026-10-15 | $2.59 (22 Dec) | -46.5% since 18 Oct | -46.4 pts | [2026-12-08](../scans/2026-12-08.md) |
| [CCAP](CCAP.md) | Crescent Capital BDC, Inc. | $10.02 (22 Dec) | +8.4% since 09 Nov | +6.2 pts | [2026-12-19](../scans/2026-12-19.md) |
| [CHDN](CHDN.md) | Churchill Downs Inc | $92.57 (22 Dec) | +22.2% since 28 Sep | +27.0 pts | [2026-11-10](../scans/2026-11-10.md) |
| [CLBT](CLBT.md) | Cellebrite DI Ltd. | $11.93 (22 Dec) | +0.7% since 04 Dec | +2.9 pts | [2026-12-19](../scans/2026-12-19.md) |
| [CPAC](CPAC.md) | Cementos Pacasmayo Saa | $8.25 (22 Dec) | -34.8% since 21 Oct | -31.5 pts | [2026-12-09](../scans/2026-12-09.md) |
| [CRMTQ](CRMTQ.md) | Americas Carmart Inc | $0.290 (22 Dec) | +20.8% since 03 Dec | +0.7 pts | [2026-12-19](../scans/2026-12-19.md) |
| [CSR](CSR.md) | Centerspace | $58.30 (22 Dec) | +7.1% since 07 Oct | +11.1 pts | [2026-12-18](../scans/2026-12-18.md) |
| [CTVA](CTVA.md) | Corteva, Inc. | $7.64 (22 Dec) | +540.6% since 29 Sep | +545.4 pts | [2026-11-24](../scans/2026-11-24.md) |
| [DEI](DEI.md) | Douglas Emmett Inc | $9.82 (22 Dec) | +2.5% since 10 Dec | +2.2 pts | [2026-12-19](../scans/2026-12-19.md) |
| [DIBS](DIBS.md) | 1stdibs.com, Inc., filed by Catsimatidis John A. Jr | $5.32 (22 Dec) | +23.7% since 20 Oct | +27.7 pts | [2026-12-16](../scans/2026-12-16.md) |
| [DOLE](DOLE.md) | Dole plc | $13.88 (22 Dec) | +3.2% since 23 Oct | +7.5 pts | [2026-11-19](../scans/2026-11-19.md) |
| [DXYZ](DXYZ.md) | Destiny Tech100 Inc. | $24.76 (22 Dec) | +4.9% since 20 Nov | +0.9 pts | [2026-12-10](../scans/2026-12-10.md) |
| [ELMT](ELMT.md) | Elmet Group Co. | $23.21 (22 Dec) | +18.2% since 25 Sep | +25.9 pts | [2026-12-19](../scans/2026-12-19.md) |
| [ESRT](ESRT.md) | Empire State Realty Trust, Inc. | $5.49 (22 Dec) | +29.8% since 05 Oct | +34.2 pts | [2026-11-17](../scans/2026-11-17.md) |
| [EVF](EVF.md) | Eaton Vance Senior Income Trust | $4.82 (22 Dec) | +0.4% since 09 Dec | +1.9 pts | [2026-12-13](../scans/2026-12-13.md) |
| [FCFS](FCFS.md) | FirstCash Holdings, Inc. | $174.81 (22 Dec) | -0.9% since 08 Dec | +1.0 pts | [2026-12-14](../scans/2026-12-14.md) |
| [FEAM](FEAM.md) | Weibel Paul Wesley III (Chief Executive Officer) bought 7,176 shares at $3.48 = $24,972 on 2026-10-08 | $4.06 (22 Dec) | +22.7% since 08 Oct | +29.1 pts | [2026-12-19](../scans/2026-12-19.md) |
| [FISN](FISN.md) | Deep Fission, Inc. | $3.06 (22 Dec) | -9.1% since 10 Dec | -8.7 pts | [2026-12-19](../scans/2026-12-19.md) |
| [FPI](FPI.md) | Farmland Partners Inc. | $9.83 (22 Dec) | +7.0% since 03 Dec | +6.5 pts | [2026-12-09](../scans/2026-12-09.md) |
| [GPRE](GPRE.md) | Green Plains Inc. | $12.62 (22 Dec) | +13.6% since 30 Nov | +15.9 pts | [2026-12-08](../scans/2026-12-08.md) |
| [GPRO](GPRO.md) | GoPro, Inc. | $0.473 (22 Dec) | -55.0% since 16 Oct | -55.8 pts | [2026-12-19](../scans/2026-12-19.md) |
| [GRDX](GRDX.md) | GridAI Power Corp. | $3.28 (22 Dec) | -29.2% since 20 Oct | -23.9 pts | [2026-12-15](../scans/2026-12-15.md) |
| [GTE](GTE.md) | Gran Tierra Energy Inc. | $9.97 (22 Dec) | +2.5% since 18 Dec | +2.4 pts | [2026-12-19](../scans/2026-12-19.md) |
| [HMH](HMH.md) | HMH Holding Inc | $13.57 (22 Dec) | -29.6% since 28 Sep | -22.9 pts | [2026-12-09](../scans/2026-12-09.md) |
| [IMMR](IMMR.md) | Singer Eric (director, President and CEO) bought 41,000 shares at $7.14 = $292,800 on 2026-10-07 | $9.43 (22 Dec) | +28.3% since 12 Oct | +33.0 pts | [2026-12-19](../scans/2026-12-19.md) |
| [IMSR](IMSR.md) | Terrestrial Energy Inc. /DE/ | $2.69 (22 Dec) | -16.3% since 15 Oct | -13.3 pts | [2026-12-02](../scans/2026-12-02.md) |
| [KNOP](KNOP.md) | KNOT Offshore Partners LP | $11.80 (22 Dec) | +61.1% since 21 Nov | +33.4 pts | [2026-12-21](../scans/2026-12-21.md) |
| [LCII](LCII.md) | Lci Industries | $95.57 (22 Dec) | +20.5% since 13 Oct | +24.3 pts | [2026-12-19](../scans/2026-12-19.md) |
| [LENZ](LENZ.md) | LENZ Therapeutics, Inc. | $2.83 (22 Dec) | -1.4% since 15 Dec | -4.7 pts | [2026-12-16](../scans/2026-12-16.md) |
| [LOMA](LOMA.md) | Loma Negra Compania Industrial Argentina Sociedad Anonima | $9.75 (22 Dec) | +3.2% since 08 Dec | +4.8 pts | [2026-12-14](../scans/2026-12-14.md) |
| [MDA](MDA.md) | MDA Space Ltd. | $32.08 (22 Dec) | +16.4% since 14 Oct | +20.3 pts | [2026-12-17](../scans/2026-12-17.md) |
| [MG](MG.md) | Mistras Group, Inc. | $20.30 (22 Dec) | -1.8% since 15 Oct | +0.3 pts | [2026-12-15](../scans/2026-12-15.md) |
| [MNTS](MNTS.md) | Momentus Inc. | $1.65 (22 Dec) | -19.5% since 23 Nov | -16.5 pts | [2026-12-10](../scans/2026-12-10.md) |
| [MOD](MOD.md) | Modine Manufacturing Co | $253.08 (22 Dec) | +41.8% since 30 Sep | +45.6 pts | [2026-12-19](../scans/2026-12-19.md) |
| [MSGK](MSGK.md) | Madison Square Garden Sports Corp. | $322.48 (22 Dec) | +3.6% since 06 Nov | +7.6 pts | [2026-12-13](../scans/2026-12-13.md) |
| [MTUS](MTUS.md) | Metallus Inc. | $16.36 (22 Dec) | -13.2% since 25 Sep | -10.9 pts | [2026-12-10](../scans/2026-12-10.md) |
| [NKLR](NKLR.md) | Terra Innovatum Global N.V. | $1.63 (22 Dec) |  |  | [2026-12-19](../scans/2026-12-19.md) |
| [NPB](NPB.md) | Northpointe Bancshares Inc | $13.56 (22 Dec) | -16.2% since 28 Oct | -12.0 pts | [2026-12-16](../scans/2026-12-16.md) |
| [NUS](NUS.md) | Nu Skin Enterprises, Inc. | $5.20 (22 Dec) | +0.7% since 09 Dec | +3.0 pts | [2026-12-19](../scans/2026-12-19.md) |
| [PACK](PACK.md) | Ranpak Holdings Corp. | $2.91 (22 Dec) | -1.5% since 19 Dec | -0.5 pts | [2026-12-19](../scans/2026-12-19.md) |
| [PED](PED.md) | Pedevco Corp | $10.74 (22 Dec) | -16.2% since 14 Oct | -15.6 pts | [2026-12-19](../scans/2026-12-19.md) |
| [PTC](PTC.md) | Ptc Inc. | $196.93 (22 Dec) | +2.4% since 05 Oct | +8.6 pts | [2026-12-19](../scans/2026-12-19.md) |
| [PUSA](PUSA.md) | Aureus Greenway Holdings Inc | $2.04 (22 Dec) | -29.6% since 05 Oct | -25.7 pts | [2026-12-22](../scans/2026-12-22.md) |
| [RWAY](RWAY.md) | Runway Growth Finance Corp. | $6.36 (22 Dec) | -1.9% since 02 Nov | +3.2 pts | [2026-12-21](../scans/2026-12-21.md) |
| [RXO](RXO.md) | RXO, Inc. | $29.51 (22 Dec) | +3.0% since 05 Oct | +9.3 pts | [2026-12-16](../scans/2026-12-16.md) |
| [RYAM](RYAM.md) | Rayonier Advanced Materials Inc. | $5.11 (22 Dec) | -37.4% since 28 Sep | -32.2 pts | [2026-12-13](../scans/2026-12-13.md) |
| [SAMG](SAMG.md) | Equinox Partners Investment Management LLC (10% owner) + EQUINOX PARTNERS LP (10% owner) bought 34,126 shares at $10.33 = $352,684 on 2026-10-22 | $9.90 (22 Dec) | -5.0% since 26 Oct | -0.2 pts | [2026-12-19](../scans/2026-12-19.md) |
| [SEER](SEER.md) | Seer, Inc. | $1.96 (22 Dec) | +0.8% since 29 Oct | +9.2 pts | [2026-12-15](../scans/2026-12-15.md) |
| [SKYA](SKYA.md) | SkyAI, Inc. | $0.900 (22 Dec) | -65.4% since 12 Oct | -59.7 pts | [2026-12-08](../scans/2026-12-08.md) |
| [SMTI](SMTI.md) | Sanara MedTech Inc. | $33.31 (22 Dec) | +0.5% since 16 Oct | +3.5 pts | [2026-11-13](../scans/2026-11-13.md) |
| [SPWH](SPWH.md) | Sportsman's Warehouse Holdings, Inc. | $2.70 (22 Dec) | +94.1% since 14 Dec | -6.1 pts | [2026-12-19](../scans/2026-12-19.md) |
| [SRTA](SRTA.md) | Strata Critical Medical, Inc. | $4.66 (22 Dec) | +7.4% since 15 Oct | +6.0 pts | [2026-12-13](../scans/2026-12-13.md) |
| [SUJA](SUJA.md) | Suja Life, Inc. | $8.15 (22 Dec) | +25.5% since 13 Dec | +24.7 pts | [2026-12-14](../scans/2026-12-14.md) |
| [SYNA](SYNA.md) | SYNAPTICS Inc | $117.37 (22 Dec) | -1.4% since 08 Oct | +2.3 pts | [2026-12-19](../scans/2026-12-19.md) |
| [TALO](TALO.md) | Talos Energy Inc. | $14.02 (22 Dec) | -17.6% since 14 Oct | -16.1 pts | [2026-12-19](../scans/2026-12-19.md) |
| [TCPC](TCPC.md) | BlackRock TCP Capital Corp. | $4.05 (22 Dec) | -0.9% since 14 Oct | +1.2 pts | [2026-12-19](../scans/2026-12-19.md) |
| [TENX](TENX.md) | Tenax Therapeutics, Inc. | $1.01 (22 Dec) | -42.3% since 22 Oct | -39.0 pts | [2026-12-09](../scans/2026-12-09.md) |
| [THRM](THRM.md) | Gentherm Inc | $27.55 (22 Dec) | -12.7% since 29 Sep | -7.9 pts | [2026-11-10](../scans/2026-11-10.md) |
| [TISI](TISI.md) | Team Inc | $26.48 (22 Dec) | +0.3% since 09 Dec | +1.4 pts | [2026-12-16](../scans/2026-12-16.md) |
| [TRMD](TRMD.md) | TORM plc, filed by Hafnia Ltd | $38.00 (22 Dec) | +18.0% since 19 Nov | +17.8 pts | [2026-12-19](../scans/2026-12-19.md) |
| [TWST](TWST.md) | Twist Bioscience Corp | $128.66 (22 Dec) | -33.4% since 30 Sep | -29.2 pts | [2026-12-19](../scans/2026-12-19.md) |
| [ULBI](ULBI.md) | Ultralife Corp | $15.95 (22 Dec) | +2.2% since 28 Oct | +8.1 pts | [2026-12-08](../scans/2026-12-08.md) |
| [UROY](UROY.md) | Uranium Royalty Corp. | $2.30 (22 Dec) | +3.4% since 09 Dec | +7.7 pts | [2026-12-13](../scans/2026-12-13.md) |
| [UTI](UTI.md) | Universal Technical Institute Inc | $27.00 (22 Dec) | +23.0% since 13 Dec | +21.9 pts | [2026-12-19](../scans/2026-12-19.md) |
| [UUUU](UUUU.md) | Energy Fuels Inc | $6.07 (22 Dec) | -34.6% since 13 Oct | -29.8 pts | [2026-12-19](../scans/2026-12-19.md) |
| [VVR](VVR.md) | Invesco Senior Income Trust | $2.81 (22 Dec) | -1.7% since 04 Nov | +5.3 pts | [2026-12-10](../scans/2026-12-10.md) |
| [VYLR](VYLR.md) | Vylor Inc. | $67.21 (22 Dec) | -1.5% since 01 Oct | +3.7 pts | [2026-12-19](../scans/2026-12-19.md) |
| [WHF](WHF.md) | WhiteHorse Finance, Inc. | $8.15 (22 Dec) | +16.9% since 28 Sep | +22.4 pts | [2026-12-15](../scans/2026-12-15.md) |
| [XPOF](XPOF.md) | Xponential Fitness, Inc. | $4.80 (22 Dec) | -0.4% since 13 Oct | +3.0 pts | [2026-12-01](../scans/2026-12-01.md) |
| [XRN](XRN.md) | Chiron Real Estate Inc. | $37.83 (22 Dec) | +19.6% since 04 Nov | +27.4 pts | [2026-12-19](../scans/2026-12-19.md) |
| [ZONE](ZONE.md) | Zone Frontier Inc. | $2.66 (22 Dec) | -53.2% since 29 Oct | -40.0 pts | [2026-12-19](../scans/2026-12-19.md) |

## Ideas

| ticker | company | latest | since first found | vs IWM | last mention |
|---|---|---|---|---|---|
| [GNLN](GNLN.md) | going concern: "These conditions and events, considered in the aggregate, raise substantial doubt about the Company’s ability to continue as a going concern within one year after the date these condensed consolidated financial" | $1.26 (22 Dec) | -57.3% since 07 Oct | -52.2 pts | [2026-12-13](../scans/2026-12-13.md) |
| [ORI](ORI.md) | Old Republic International Corp | $38.35 (22 Dec) | +3.4% since 10 Dec | +2.8 pts | [2026-12-13](../scans/2026-12-13.md) |

## Setups (watch only)

| ticker | company | latest | since first found | vs IWM | last mention |
|---|---|---|---|---|---|
| [AAON](AAON.md) | Aaon, Inc. | $88.01 (22 Dec) | +4.3% since 05 Oct | +9.7 pts | [2026-12-08](../scans/2026-12-08.md) |
| [ABEO](ABEO.md) | Abeona Therapeutics Inc. | $2.60 (22 Dec) | -41.0% since 23 Oct | -37.1 pts | [2026-11-30](../scans/2026-11-30.md) |
| [ABTC](ABTC.md) | Mateen Justin (director) bought 675,000 shares at $5.98 = $4,038,592 on 2026-12-02 | $4.11 (22 Dec) | -34.1% since 04 Nov | -26.2 pts | [2026-12-09](../scans/2026-12-09.md) |
| [ACOG](ACOG.md) | Opaleye Management Inc. (10% owner) bought 36,940 shares at $8.35 = $308,576 on 2026-10-16 | $8.23 (22 Dec) | -4.4% since 20 Oct | -0.2 pts | [2026-12-07](../scans/2026-12-07.md) |
| [ACVA](ACVA.md) | ACV Auctions Inc. | $10.50 (15 Oct) | live since 29 Sep | +2.1 pts | [2026-11-10](../scans/2026-11-10.md) |
| [ADEA](ADEA.md) | MOLONEY DANIEL M (director) bought 10,000 shares at $16.27 = $162,700 on 2026-12-01 | $17.50 (22 Dec) | +12.6% since 08 Dec | +15.0 pts | [2026-12-16](../scans/2026-12-16.md) |
| [ADSK](ADSK.md) | Autodesk, Inc. | $219.69 (22 Dec) | -5.0% since 06 Oct | -0.6 pts | [2026-11-24](../scans/2026-11-24.md) |
| [ADTN](ADTN.md) | STANTON THOMAS R (director, Chairman & CEO) bought 150,000 shares at $4.01 = $600,900 on 2026-11-06 | $6.79 (22 Dec) | +54.0% since 10 Nov | +57.0 pts | [2026-11-12](../scans/2026-11-12.md) |
| [AEHL](AEHL.md) | Antelope Enterprise Holdings Ltd | $8.78 (22 Dec) | -0.9% since 23 Oct | +2.9 pts | [2026-11-11](../scans/2026-11-11.md) |
| [AFCG](AFCG.md) | TANNENBAUM LEONARD M (director, 10% owner) bought 18,500 shares at $3.08 = $56,980 on 2026-11-06 | $3.57 (22 Dec) | +2.3% since 10 Nov | +8.5 pts | [2026-12-16](../scans/2026-12-16.md) |
| [AFYA](AFYA.md) | merger agreement [6-K](https://www.sec.gov/Archives/edgar/data/1771007/000129281426005404/ex99-1.htm) | $11.95 (22 Dec) | +17.6% since 26 Nov | +4.3 pts | [2026-11-26](../scans/2026-11-26.md) |
| [AGMB](AGMB.md) | Epstein David R (director) bought 10,000 shares at $8.88 = $88,800 on 2026-10-21 | $5.62 (22 Dec) | -37.9% since 23 Oct | -34.5 pts | [2026-12-14](../scans/2026-12-14.md) |
| [AIRI](AIRI.md) | Air Industries Group | $2.80 (22 Dec) | -6.7% since 10 Nov | +4.0 pts | [2026-12-16](../scans/2026-12-16.md) |
| [AKAN](AKAN.md) | Akanda Corp. | $1.12 (22 Dec) | -71.9% since 02 Dec | -65.2 pts | [2026-12-08](../scans/2026-12-08.md) |
| [ALLO](ALLO.md) | Allogene Therapeutics, Inc. | $0.725 (22 Dec) | -44.2% since 28 Oct | -39.6 pts | [2026-12-13](../scans/2026-12-13.md) |
| [ALT](ALT.md) | Sohn Catherine A. (director) bought 10,000 shares at $1.43 = $14,300 on 2026-11-24 | $1.45 (22 Dec) | +0.0% since 26 Nov | -0.8 pts | [2026-11-26](../scans/2026-11-26.md) |
| [AMPY](AMPY.md) | Amplify Energy Corp. | $3.53 (22 Dec) | -18.8% since 14 Oct | -16.7 pts | [2026-11-09](../scans/2026-11-09.md) |
| [AMRC](AMRC.md) | Ameresco, Inc. | $21.95 (22 Dec) | -17.2% since 11 Nov | -8.4 pts | [2026-12-07](../scans/2026-12-07.md) |
| [ARCT](ARCT.md) | Arcturus Therapeutics Holdings Inc. | $7.76 (22 Dec) | -2.6% since 17 Nov | -2.0 pts | [2026-12-14](../scans/2026-12-14.md) |
| [ASTS](ASTS.md) | AST SpaceMobile, Inc. | $30.67 (22 Dec) | -31.0% since 15 Oct | -25.5 pts | [2026-12-16](../scans/2026-12-16.md) |
| [ATKR](ATKR.md) | Atkore Inc. | $94.96 (16 Oct) | live since 07 Oct | +3.6 pts | [2026-10-28](../scans/2026-10-28.md) |
| [ATRA](ATRA.md) | Atara Biotherapeutics, Inc. | $8.65 (22 Dec) | +11.3% since 10 Dec | +11.1 pts | [2026-12-13](../scans/2026-12-13.md) |
| [AZUL](AZUL.md) | Azul SA | $3.92 (22 Dec) | -3.1% since 26 Oct | -3.3 pts | [2026-12-16](../scans/2026-12-16.md) |
| [BAK](BAK.md) | Braskem SA | $0.595 (22 Dec) | -45.4% since 06 Nov | -42.2 pts | [2026-12-18](../scans/2026-12-18.md) |
| [BBDC](BBDC.md) | Mulhern Mark F (director) bought 31,606 shares at $7.85 = $248,107 on 2026-12-11 | $8.24 (22 Dec) | +2.8% since 15 Dec | +0.0 pts | [2026-12-15](../scans/2026-12-15.md) |
| [BCIC](BCIC.md) | BCP Investment Corp | $5.20 (22 Dec) | -6.3% since 12 Nov | -2.9 pts | [2026-11-13](../scans/2026-11-13.md) |
| [BCTX](BCTX.md) | going concern: "...in legislation and regulations may affect our ability to generate revenue and profitability ● There is substantial doubt about our ability to continue as a going concern ● We are dependent on our key personnel; ● We have an unproven market for our pr" | $2.07 (22 Dec) | -31.9% since 01 Nov | -26.9 pts | [2026-12-15](../scans/2026-12-15.md) |
| [BHR](BHR.md) | Stockton Richard J (director, President and CEO) bought 50,000 shares at $1.76 = $88,000 on 2026-11-27 | $1.77 (22 Dec) | +27.3% since 26 Oct | +30.8 pts | [2026-12-15](../scans/2026-12-15.md) |
| [BIAF](BIAF.md) | bioAffinity Technologies, Inc. | $1.64 (22 Dec) | -65.3% since 09 Oct | -60.9 pts | [2026-12-04](../scans/2026-12-04.md) |
| [BKV](BKV.md) | MILLER CHARLES C III (director) bought 50,000 shares at $11.64 = $582,215 on 2026-12-09 | $10.93 (22 Dec) | -4.0% since 13 Dec | -4.2 pts | [2026-12-19](../scans/2026-12-19.md) |
| [BNGO](BNGO.md) | going concern: "...which indicate that based on the Company’s expected operating losses and negative cash flows, there is substantial doubt about the Company’s ability to continue as a going concern within twelve months after the date that the unaudited condensed conso"; mentions a bankruptcy petition (can be history or another party) | $0.920 (22 Dec) | -24.6% since 27 Oct | -20.0 pts | [2026-12-17](../scans/2026-12-17.md) |
| [BRBS](BRBS.md) | Blue Ridge Bankshares, Inc. | $3.43 (22 Dec) | -13.8% since 03 Nov | -9.0 pts | [2026-12-16](../scans/2026-12-16.md) |
| [BRUN](BRUN.md) | Boost Run Inc. | $4.09 (22 Dec) | -51.6% since 20 Oct | -49.7 pts | [2026-11-10](../scans/2026-11-10.md) |
| [BSY](BSY.md) | Bentley Systems Inc | $37.86 (22 Dec) | +5.2% since 06 Oct | +9.7 pts | [2026-11-20](../scans/2026-11-20.md) |
| [BXMT](BXMT.md) | Johnson Timothy Steven (director, Chief Executive Officer) bought 90,000 shares at $11.50 = $1,035,351 on 2026-11-04 | $10.87 (22 Dec) | -2.6% since 06 Nov | +0.2 pts | [2026-11-06](../scans/2026-11-06.md) |
| [CABA](CABA.md) | Cabaletta Bio, Inc. | $0.386 (22 Dec) | -74.6% since 28 Oct | -69.0 pts | [2026-12-13](../scans/2026-12-13.md) |
| [CABO](CABO.md) | Cable One, Inc., filed by GRAHAM DONALD | $2.78 (22 Dec) | -49.2% since 01 Nov | -42.5 pts | [2026-12-12](../scans/2026-12-12.md) |
| [CAPL](CAPL.md) | Topper Joseph V. Jr. (director, 10% owner) bought 12,122 shares at $15.68 = $190,073 on 2026-12-14 | $15.74 (22 Dec) | -6.2% since 16 Dec | -7.8 pts | [2026-12-16](../scans/2026-12-16.md) |
| [CCOI](CCOI.md) | going concern: "...liquidity and address the Company’s 2027 Notes and the Company’s 2027 Mirror Notes prior to their maturity, substantial doubt exists about our ability to continue as a going concern over the next twelve months" | $3.97 (22 Dec) | -0.2% since 06 Nov | +2.0 pts | [2026-11-23](../scans/2026-11-23.md) |
| [CHRN](CHRN.md) | ChronoScale Holdings Corp | $7.42 (22 Dec) | -54.5% since 13 Oct | -50.8 pts | [2026-12-14](../scans/2026-12-14.md) |
| [CHRW](CHRW.md) | C. H. Robinson Worldwide, Inc. | $144.07 (22 Dec) | +2.5% since 05 Oct | +8.9 pts | [2026-12-10](../scans/2026-12-10.md) |
| [CLF](CLF.md) | Cleveland-cliffs Inc. | $12.52 (22 Dec) | +2.7% since 05 Oct | +3.8 pts | [2026-12-18](../scans/2026-12-18.md) |
| [CLPT](CLPT.md) | ClearPoint Neuro, Inc. | $6.88 (22 Dec) | -0.6% since 18 Dec | -1.5 pts | [2026-12-19](../scans/2026-12-19.md) |
| [CMCT](CMCT.md) | Creative Media & Community Trust Corp, filed by McDonald Robert W. IV | $5.81 (22 Dec) | +9.2% since 16 Nov | +13.0 pts | [2026-12-18](../scans/2026-12-18.md) |
| [CODX](CODX.md) | Co-Diagnostics, Inc. | $0.507 (22 Dec) | -87.7% since 19 Nov | -86.4 pts | [2026-12-16](../scans/2026-12-16.md) |
| [COUR](COUR.md) | Pale Fire Capital SE (10% owner) + Pale Fire Capital SICAV a.s. (10% owner) + Pale Fire Capital investicni spolecnost a.s. (10% owner) + 2 more bought 8,355,251 shares at $3.76 = $31,450,844 on 2026-11-05 | $4.16 (22 Dec) | +11.2% since 06 Nov | +10.9 pts | [2026-11-13](../scans/2026-11-13.md) |
| [CPSH](CPSH.md) | Cps Technologies Corp/de/ | $3.82 (22 Dec) | +9.1% since 26 Oct | +13.2 pts | [2026-11-03](../scans/2026-11-03.md) |
| [CRMT](CRMT.md) | Americas Carmart Inc | $0.320 (11 Dec) | live since 08 Oct | +98.0 pts | [2026-12-19](../scans/2026-12-19.md) |
| [CTEV](CTEV.md) | ARES MANAGEMENT LLC (10% owner) + ASOF II Holdings I, L.P. (10% owner) + ASOF II A (DE) Holdings I, L.P. (10% owner) + 1 more bought 70,834 shares at $23.69 = $1,678,106 on 2026-10-26 | $24.83 (22 Dec) | +7.9% since 28 Oct | +12.2 pts | [2026-12-08](../scans/2026-12-08.md) |
| [CVI](CVI.md) | Cvr Energy Inc | $25.15 (22 Dec) | -36.9% since 05 Nov | -33.4 pts | [2026-12-16](../scans/2026-12-16.md) |
| [CVV](CVV.md) | Cvd Equipment Corp | $4.84 (21 Dec) | +34.1% since 05 Nov | +32.4 pts | [2026-12-10](../scans/2026-12-10.md) |
| [CVX](CVX.md) | Chevron Corp | $208.79 (22 Dec) | -2.9% since 12 Oct | +0.6 pts | [2026-12-17](../scans/2026-12-17.md) |
| [CWBC](CWBC.md) | GILL JAGROOP (director) bought 6,500 shares at $23.95 = $155,675 on 2026-12-02 | $21.68 (22 Dec) | -7.2% since 03 Dec | -4.2 pts | [2026-12-15](../scans/2026-12-15.md) |
| [CYAB](CYAB.md) | Cyabra, Inc. | $1.32 (22 Dec) | -78.1% since 04 Oct | -72.3 pts | [2026-12-18](../scans/2026-12-18.md) |
| [CYPH](CYPH.md) | going concern (words found, sentences not read) | $8.70 (22 Dec) | -37.9% since 09 Dec | -36.4 pts | [2026-12-10](../scans/2026-12-10.md) |
| [DFNS](DFNS.md) | T3 Defense Inc. | $0.630 (22 Dec) | -84.7% since 23 Oct | -81.1 pts | [2026-12-01](../scans/2026-12-01.md) |
| [DIN](DIN.md) | Dine Brands Global, Inc. | $36.83 (22 Dec) | +4.8% since 29 Oct | +11.4 pts | [2026-11-21](../scans/2026-11-21.md) |
| [DRK](DRK.md) | going concern: "...30, 2026, cash on hand may not be sufficient to allow the Company to continue operations and there is substantial doubt about our ability to continue as a going concern within 12 months from the date of issuance of our financial statements if we are" | $1.23 (22 Dec) | -39.4% since 21 Oct | -35.2 pts | [2026-11-20](../scans/2026-11-20.md) |
| [DTI](DTI.md) | Prejean Robert Wayne (director, Chief Executive Officer) bought 100,000 shares at $1.64 = $164,300 on 2026-11-09 | $1.56 (22 Dec) | -22.4% since 08 Oct | -18.7 pts | [2026-12-03](../scans/2026-12-03.md) |
| [DYAI](DYAI.md) | Dyadic International Inc | $0.265 (22 Dec) | -42.3% since 04 Oct | -36.6 pts | [2026-11-13](../scans/2026-11-13.md) |
| [ECVT](ECVT.md) | Althoff Donald L. (director) bought 10,080 shares at $9.94 = $100,165 on 2026-12-02 | $9.94 (22 Dec) | +1.9% since 08 Dec | +3.1 pts | [2026-12-08](../scans/2026-12-08.md) |
| [ELUT](ELUT.md) | RAKIN KEVIN (director, 10% owner) + HighCape Partners GP II, LLC (10% owner) + HighCape Partners GP II, L.P. (10% owner) + 1 more bought 300,000 shares at $1.07 = $321,000 on 2026-12-17 | $1.10 (22 Dec) | +6.8% since 19 Dec | +5.4 pts | [2026-12-19](../scans/2026-12-19.md) |
| [EMPD](EMPD.md) | READ IAN C (director) bought 255,000 shares at $2.10 = $535,110 on 2026-11-19 | $1.62 (22 Dec) | -26.0% since 26 Nov | -28.2 pts | [2026-12-07](../scans/2026-12-07.md) |
| [ENHA](ENHA.md) | Enhanced Group Inc. | $6.03 (22 Dec) | -48.5% since 19 Oct | -45.9 pts | [2026-12-01](../scans/2026-12-01.md) |
| [EPSN](EPSN.md) | Stabell Jason (director, Chief Executive Officer) bought 33,180 shares at $5.40 = $179,114 on 2026-12-01 | $5.11 (22 Dec) | -5.1% since 02 Dec | -1.3 pts | [2026-12-10](../scans/2026-12-10.md) |
| [ETD](ETD.md) | ETHAN ALLEN INTERIORS INC, filed by DGB Investment, Inc. | $13.26 (22 Dec) | -26.5% since 10 Nov | -19.2 pts | [2026-12-16](../scans/2026-12-16.md) |
| [FATE](FATE.md) | Fate Therapeutics Inc | $0.984 (22 Dec) | -54.7% since 28 Oct | -48.8 pts | [2026-12-13](../scans/2026-12-13.md) |
| [FBRT](FBRT.md) | Byrne Richard J (director, Chairman and CEO) bought 162,600 shares at $6.14 = $998,364 on 2026-11-03 | $6.57 (22 Dec) | +6.0% since 06 Nov | +10.1 pts | [2026-11-06](../scans/2026-11-06.md) |
| [FIVN](FIVN.md) | Ramakrishna Sudhakar (director) bought 11,000 shares at $26.25 = $288,750 on 2026-12-02 | $26.70 (22 Dec) | -21.8% since 05 Nov | +2.1 pts | [2026-12-15](../scans/2026-12-15.md) |
| [FLD](FLD.md) | Fold Holdings, Inc. | $0.218 (22 Dec) | -59.6% since 29 Sep | -54.0 pts | [2026-12-18](../scans/2026-12-18.md) |
| [FSSL](FSSL.md) | FS Specialty Lending Fund | $11.63 (22 Dec) | +0.3% since 10 Dec | -2.4 pts | [2026-12-18](../scans/2026-12-18.md) |
| [FUN](FUN.md) | Six Flags Entertainment Corporation/NEW | $8.80 (22 Dec) | -24.2% since 16 Nov | -21.5 pts | [2026-12-08](../scans/2026-12-08.md) |
| [FWDI](FWDI.md) | Forward Industries, Inc. | $2.54 (22 Dec) | -64.7% since 12 Oct | -59.7 pts | [2026-12-17](../scans/2026-12-17.md) |
| [GCTS](GCTS.md) | going concern: "These factors raise substantial doubt about the Company’s ability to continue as a going concern beyond twelve months after the date that these unaudited condensed con" | $1.28 (22 Dec) | +2.0% since 13 Nov | +8.2 pts | [2026-12-15](../scans/2026-12-15.md) |
| [GOLD](GOLD.md) | Tether Global Investments Fund, S.I.C.A.F., S.A. (10% owner) + TPM, S.A. de C.V. (10% owner) + Devasini Giancarlo (10% owner) bought 100,000 shares at $39.27 = $3,927,258 on 2026-10-28 | $37.83 (22 Dec) | -0.5% since 01 Nov | +2.9 pts | [2026-11-26](../scans/2026-11-26.md) |
| [GOVX](GOVX.md) | GeoVax Labs, Inc. | $2.43 (22 Dec) | -68.3% since 04 Oct | -63.5 pts | [2026-12-13](../scans/2026-12-13.md) |
| [GPMT](GPMT.md) | Granite Point Mortgage Trust Inc. | $0.709 (22 Dec) | -84.6% since 04 Nov | -76.8 pts | [2026-11-05](../scans/2026-11-05.md) |
| [GRND](GRND.md) | Grindr Inc. | $18.85 (22 Dec) | +21.9% since 13 Oct | +25.3 pts | [2026-12-02](../scans/2026-12-02.md) |
| [GRNT](GRNT.md) | Granite Ridge Resources, Inc. | $5.16 (22 Dec) | +4.5% since 14 Oct | +5.4 pts | [2026-12-14](../scans/2026-12-14.md) |
| [GRO](GRO.md) | private placement, securities purchase agreement, share consolidation [6-K](https://www.sec.gov/Archives/edgar/data/1472326/000119312526447607/gro-ex99_2.htm) | $1.24 (22 Dec) | -23.3% since 05 Nov | -21.0 pts | [2026-12-16](../scans/2026-12-16.md) |
| [GRRR](GRRR.md) | securities purchase agreement, going private, tender offer [6-K](https://www.sec.gov/Archives/edgar/data/1903145/000121390026114094/ea0310294-6k_gorilla.htm) | $5.25 (22 Dec) | -30.4% since 01 Nov | -25.3 pts | [2026-12-01](../scans/2026-12-01.md) |
| [GSM](GSM.md) | Lopez Madrid Javier (director, EXECUTIVE CHAIRMAN) bought 28,671 shares at $2.62 = $75,000 on 2026-11-06 | $2.37 (22 Dec) | -21.0% since 13 Nov | -14.8 pts | [2026-11-13](../scans/2026-11-13.md) |
| [GTBP](GTBP.md) | GT Biopharma, Inc. | $1.93 (22 Dec) | -71.1% since 09 Oct | -67.0 pts | [2026-11-16](../scans/2026-11-16.md) |
| [GWH](GWH.md) | ESS Tech, Inc. | $0.001 (15 Dec) | -99.4% since 04 Oct | -93.5 pts | [2026-10-27](../scans/2026-10-27.md) |
| [GXAI](GXAI.md) | Gaxos.ai Inc. | $0.337 (22 Dec) | -34.7% since 04 Oct | -25.6 pts | [2026-10-04](../scans/2026-10-04.md) |
| [HCTI](HCTI.md) | Healthcare Triangle, Inc. | $0.261 (21 Dec) | -98.2% since 02 Oct | -92.1 pts | [2026-11-12](../scans/2026-11-12.md) |
| [HELE](HELE.md) | Helen Of Troy Ltd | $33.54 (22 Dec) | -9.4% since 04 Nov | -3.6 pts | [2026-11-13](../scans/2026-11-13.md) |
| [HESM](HESM.md) | Hess Midstream LP, filed by Hess Investments North Dakota LLC | $30.88 (22 Dec) | -4.6% since 12 Oct | +0.1 pts | [2026-10-30](../scans/2026-10-30.md) |
| [HHS](HHS.md) | going concern: "The Company evaluated whether any conditions or events, considered in the aggregate, raise substantial doubt about the entity’s ability to continue as a going concern within one year after the financial statements are available to be issu" | $4.40 (22 Dec) | -0.7% since 03 Dec | +3.4 pts | [2026-12-04](../scans/2026-12-04.md) |
| [HOS](HOS.md) | HORNBECK TODD M (director, PRESIDENT & CEO) bought 280,866 shares at $5.34 = $1,500,009 on 2026-11-11 | $5.64 (22 Dec) | -5.0% since 13 Nov | -1.1 pts | [2026-11-23](../scans/2026-11-23.md) |
| [HUBG](HUBG.md) | Hub Group, Inc. | $20.15 (22 Dec) | -28.4% since 06 Oct | -22.9 pts | [2026-11-18](../scans/2026-11-18.md) |
| [IBRX](IBRX.md) | ImmunityBio, Inc. | $3.97 (22 Dec) | -54.9% since 28 Oct | -48.7 pts | [2026-12-22](../scans/2026-12-22.md) |
| [ICMB](ICMB.md) | Investcorp Credit Management BDC, Inc. | $0.970 (22 Dec) | -8.4% since 12 Nov | -9.4 pts | [2026-11-13](../scans/2026-11-13.md) |
| [IMXI](IMXI.md) | International Money Express, Inc. | $4.85 (22 Dec) | -42.6% since 03 Nov | -37.1 pts | [2026-12-07](../scans/2026-12-07.md) |
| [INR](INR.md) | Infinity Natural Resources, Inc. | $11.40 (22 Dec) | -8.7% since 18 Nov | -6.4 pts | [2026-12-15](../scans/2026-12-15.md) |
| [INVE](INVE.md) | INVE Technologies, Inc. | $2.20 (22 Dec) | -20.9% since 21 Oct | -17.8 pts | [2026-11-24](../scans/2026-11-24.md) |
| [IPW](IPW.md) | iPower Inc. | $1.04 (22 Dec) | -78.4% since 16 Oct | -77.6 pts | [2026-12-01](../scans/2026-12-01.md) |
| [JBHT](JBHT.md) | Hunt J B Transport Services Inc | $220.96 (22 Dec) | -2.2% since 06 Oct | +3.4 pts | [2026-10-06](../scans/2026-10-06.md) |
| [JDZG](JDZG.md) | share consolidation [6-K](https://www.sec.gov/Archives/edgar/data/1976908/000110465926135965/tm2631592d1_ex99-1.htm) | $1.33 (22 Dec) | -7.6% since 10 Dec | -16.0 pts | [2026-12-13](../scans/2026-12-13.md) |
| [JSPR](JSPR.md) | going concern: "After evaluating the conditions described above in the aggregate, the Company has concluded that there is substantial doubt about its ability to continue as a going concern. 9 The accompanying unaudited interim condensed consolidated financial statement" | $12.61 (22 Dec) | -29.1% since 05 Oct | -23.4 pts | [2026-12-19](../scans/2026-12-19.md) |
| [KOS](KOS.md) | Kosmos Energy Ltd. | $1.66 (22 Dec) | -38.9% since 14 Oct | -37.5 pts | [2026-11-19](../scans/2026-11-19.md) |
| [KRT](KRT.md) | Yu Alan (director, Chief Executive Officer, 10% owner) bought 32,738 shares at $34.73 = $1,136,975 on 2026-12-03 | $35.62 (22 Dec) | -6.4% since 08 Dec | -5.0 pts | [2026-12-08](../scans/2026-12-08.md) |
| [KYTX](KYTX.md) | Kyverna Therapeutics, Inc., filed by HIRSCHMAN ORIN | $5.47 (22 Dec) | -7.1% since 28 Oct | -1.5 pts | [2026-12-13](../scans/2026-12-13.md) |
| [LAB](LAB.md) | Casdin Partners Master Fund, L.P. (director, 10% owner) + Casdin Eli (director, 10% owner) + Casdin Capital, LLC (director, 10% owner) + 5 more bought 3,546,393 shares at $0.5928 = $2,102,438 on 2026-11-27 | $26.47 (21 Dec) | +22.0% since 16 Nov | +28.4 pts | [2026-12-17](../scans/2026-12-17.md) |
| [LEE](LEE.md) | LEE ENTERPRISES, Inc | $6.65 (22 Dec) | +8.7% since 30 Oct | +14.3 pts | [2026-12-16](../scans/2026-12-16.md) |
| [LEO](LEO.md) | Saba Capital Management, L.P. (10% owner) bought 65,000 shares at $5.68 = $369,200 on 2026-10-23 | $5.59 (22 Dec) | -5.7% since 27 Oct | -0.5 pts | [2026-12-18](../scans/2026-12-18.md) |
| [LEU](LEU.md) | Centrus Energy Corp | $78.72 (22 Dec) | -38.0% since 15 Oct | -32.8 pts | [2026-11-12](../scans/2026-11-12.md) |
| [LFCR](LFCR.md) | Lifecore Biomedical, Inc. \de\ | $6.56 (22 Dec) | +0.6% since 28 Sep | +5.6 pts | [2026-12-19](../scans/2026-12-19.md) |
| [LFMD](LFMD.md) | Simon Roberto (director) bought 25,000 shares at $1.48 = $37,000 on 2026-12-11 | $1.95 (22 Dec) | +16.9% since 16 Dec | +10.2 pts | [2026-12-16](../scans/2026-12-16.md) |
| [LRN](LRN.md) | Stride, Inc. | $82.95 (22 Dec) | +8.0% since 10 Nov | +13.7 pts | [2026-12-13](../scans/2026-12-13.md) |
| [LSTR](LSTR.md) | Landstar System Inc | $146.73 (22 Dec) | -13.2% since 06 Oct | -7.5 pts | [2026-12-08](../scans/2026-12-08.md) |
| [LYCA](LYCA.md) | Venrock Healthcare Capital Partners III, L.P. (10% owner) + VHCP Co-Investment Holdings III, LLC (10% owner) + VHCP Management III, LLC (10% owner) + 6 more bought 2,045,440 shares at $18.41 = $37,653,863 on 2026-10-27 | $43.99 (22 Dec) | +46.6% since 23 Oct | +89.2 pts | [2026-12-17](../scans/2026-12-17.md) |
| [MAIA](MAIA.md) | MAIA Biotechnology, Inc. | $1.06 (22 Dec) | -10.2% since 07 Oct | -4.0 pts | [2026-12-18](../scans/2026-12-18.md) |
| [MDT](MDT.md) | Medtronic plc | $93.46 (22 Dec) | +6.5% since 08 Oct | +10.1 pts | [2026-12-04](../scans/2026-12-04.md) |
| [MDXG](MDXG.md) | Mimedx Group, Inc. | $3.03 (22 Dec) | -31.7% since 16 Oct | -29.6 pts | [2026-10-18](../scans/2026-10-18.md) |
| [MEDS](MEDS.md) | DataMeds AI, Inc. | $0.662 (22 Dec) | -75.9% since 20 Oct | -71.5 pts | [2026-12-15](../scans/2026-12-15.md) |
| [MFIC](MFIC.md) | MidCap Financial Investment Corp | $9.85 (22 Dec) | -4.0% since 27 Oct | +1.3 pts | [2026-11-10](../scans/2026-11-10.md) |
| [MNDO](MNDO.md) | merger agreement, going private, tender offer [6-K](https://www.sec.gov/Archives/edgar/data/1119083/000117891326005583/exhibit_2.htm) | $1.24 (22 Dec) | -1.6% since 09 Dec | +0.7 pts | [2026-12-09](../scans/2026-12-09.md) |
| [MNRO](MNRO.md) | Monro, Inc. | $7.02 (22 Dec) | -42.9% since 29 Oct | -36.2 pts | [2026-12-09](../scans/2026-12-09.md) |
| [MOBI](MOBI.md) | Ellison Douglas T (Chief Commercial Officer) bought 4,000 shares at $17.65 = $70,600 on 2026-12-09 | $18.85 (22 Dec) | +9.1% since 13 Dec | +8.3 pts | [2026-12-13](../scans/2026-12-13.md) |
| [MP](MP.md) | MP Materials Corp. / DE | $39.58 (22 Dec) | -15.5% since 05 Oct | -10.0 pts | [2026-12-17](../scans/2026-12-17.md) |
| [MSGS](MSGS.md) | Madison Square Garden Sports Corp. | $323.69 (21 Dec) | +6.8% since 10 Oct | +10.9 pts | [2026-11-10](../scans/2026-11-10.md) |
| [MTCH](MTCH.md) | Match Group, Inc. | $43.33 (22 Dec) | +2.3% since 13 Oct | +5.0 pts | [2026-11-03](../scans/2026-11-03.md) |
| [MVIS](MVIS.md) | going concern: "...when analyzed in the aggregate in accordance with Accounting Standards Codification (“ASC”) 205-40, raises substantial doubt about the Company’s ability to continue as a going concern through at least twelve months from the date the condensed consolidate" | $0.819 (22 Dec) | -39.3% since 01 Nov | -35.0 pts | [2026-12-01](../scans/2026-12-01.md) |
| [MX](MX.md) | Amoruso Cristiano (director) bought 300,000 shares at $2.46 = $739,020 on 2026-11-09 | $2.45 (22 Dec) | -8.1% since 14 Oct | -4.6 pts | [2026-12-08](../scans/2026-12-08.md) |
| [MYPS](MYPS.md) | PLAYSTUDIOS, Inc. | $6.24 (22 Dec) | +61.2% since 19 Oct | +65.5 pts | [2026-12-14](../scans/2026-12-14.md) |
| [NANO](NANO.md) | Forge Nano Holdings, Inc. | $4.79 (22 Dec) | -51.2% since 21 Oct | -55.2 pts | [2026-12-15](../scans/2026-12-15.md) |
| [NAUT](NAUT.md) | Nautilus Biotechnology, Inc. | $2.58 (22 Dec) | -10.7% since 27 Oct | -8.8 pts | [2026-11-27](../scans/2026-11-27.md) |
| [NCT](NCT.md) | Intercont (Cayman) Ltd | $7.41 (22 Dec) | +400.7% since 26 Oct | +382.5 pts | [2026-12-13](../scans/2026-12-13.md) |
| [NE](NE.md) | Noble Corp plc | $42.62 (22 Dec) | -0.8% since 12 Oct | +2.1 pts | [2026-12-10](../scans/2026-12-10.md) |
| [NEN](NEN.md) | NEW ENGLAND REALTY ASSOCIATES LIMITED PARTNERSHIP, filed by Brown Jameson Pruitt | $48.96 (22 Dec) | +3.3% since 15 Dec | +0.4 pts | [2026-12-15](../scans/2026-12-15.md) |
| [NEOV](NEOV.md) | NeoVolta Inc. | $1.30 (22 Dec) | -43.0% since 28 Sep | -38.0 pts | [2026-12-18](../scans/2026-12-18.md) |
| [NIVF](NIVF.md) | private placement, securities purchase agreement, merger agreement [6-K](https://www.sec.gov/Archives/edgar/data/1981662/000121390026112647/ea030961701ex99-1.htm) | $0.010 (22 Dec) | -100.0% since 29 Sep | -94.8 pts | [2026-12-17](../scans/2026-12-17.md) |
| [NKTX](NKTX.md) | Nkarta, Inc. | $1.02 (22 Dec) | -40.7% since 28 Oct | -35.5 pts | [2026-12-13](../scans/2026-12-13.md) |
| [NNBR](NNBR.md) | Nn Inc | $3.88 (22 Dec) | +15.3% since 26 Oct | +18.0 pts | [2026-12-16](../scans/2026-12-16.md) |
| [NNDM](NNDM.md) | Nano Dimension Ltd., filed by Murchinson Ltd. | $1.12 (22 Dec) | -15.2% since 06 Nov | -10.9 pts | [2026-12-18](../scans/2026-12-18.md) |
| [NNE](NNE.md) | Nano Nuclear Energy Inc.: SEC staff letter dated 2025-08-21 | $7.43 (22 Dec) | -52.4% since 02 Oct | -46.9 pts | [2026-11-11](../scans/2026-11-11.md) |
| [NVDA](NVDA.md) | Nvidia Corp | $135.24 (22 Dec) | -16.9% since 13 Nov | -11.2 pts | [2026-12-10](../scans/2026-12-10.md) |
| [NWCL](NWCL.md) | newcleo plc | $2.84 (22 Dec) | -40.2% since 19 Oct | -38.7 pts | [2026-12-14](../scans/2026-12-14.md) |
| [OKLO](OKLO.md) | Oklo Inc. | $20.86 (22 Dec) | -30.5% since 15 Oct | -25.5 pts | [2026-12-07](../scans/2026-12-07.md) |
| [OMEX](OMEX.md) | Odyssey Marine Exploration Inc | $6.79 (21 Dec) | +960.9% since 16 Oct | +973.2 pts | [2026-12-16](../scans/2026-12-16.md) |
| [OMH](OMH.md) | Ohmyswift Ltd | $0.220 (21 Dec) | live since 01 Dec | +28.9 pts | [2026-12-08](../scans/2026-12-08.md) |
| [OPEN](OPEN.md) | Opendoor Technologies Inc. | $1.11 (22 Dec) | -24.0% since 19 Nov | -25.2 pts | [2026-12-16](../scans/2026-12-16.md) |
| [OSTX](OSTX.md) | OS Therapies Inc: sold $7,172,429 of $12,282,478 | $0.935 (22 Dec) | -22.7% since 26 Oct | -18.9 pts | [2026-12-16](../scans/2026-12-16.md) |
| [OSUR](OSUR.md) | ORASURE TECHNOLOGIES INC, filed by Islet Management, LP | $3.67 (22 Dec) | +14.1% since 13 Dec | +12.8 pts | [2026-12-13](../scans/2026-12-13.md) |
| [OTLY](OTLY.md) | Oatly Group AB | $11.45 (22 Dec) | +65.1% since 20 Nov | +66.8 pts | [2026-12-01](../scans/2026-12-01.md) |
| [OXLC](OXLC.md) | Oxford Lane Capital Corp. | $5.09 (22 Dec) | -1.4% since 01 Dec | +0.4 pts | [2026-12-03](../scans/2026-12-03.md) |
| [PACB](PACB.md) | Pacific Biosciences Of California, Inc. | $1.53 (22 Dec) | -4.1% since 01 Dec | +0.6 pts | [2026-12-21](../scans/2026-12-21.md) |
| [PATK](PATK.md) | Patrick Industries Inc | $78.14 (22 Dec) | +21.4% since 13 Oct | +26.6 pts | [2026-12-04](../scans/2026-12-04.md) |
| [PCOR](PCOR.md) | Procore Technologies, Inc. | $74.42 (22 Dec) | +36.8% since 06 Oct | +42.2 pts | [2026-11-09](../scans/2026-11-09.md) |
| [PCRX](PCRX.md) | Pacira BioSciences, Inc. | $36.48 (16 Nov) | live since 08 Oct | +3.8 pts | [2026-12-02](../scans/2026-12-02.md) |
| [PERI](PERI.md) | merger agreement [6-K](https://www.sec.gov/Archives/edgar/data/1338940/000117891326005370/exhibit_99-1.htm) | $11.13 (22 Dec) | -1.1% since 26 Nov | +1.5 pts | [2026-12-15](../scans/2026-12-15.md) |
| [PL](PL.md) | Planet Labs PBC | $13.40 (22 Dec) | -7.9% since 15 Oct | -2.8 pts | [2026-12-19](../scans/2026-12-19.md) |
| [PMI](PMI.md) | Picard Medical, Inc. | $5.36 (22 Dec) | -24.4% since 23 Oct | -21.1 pts | [2026-11-27](../scans/2026-11-27.md) |
| [PMVP](PMVP.md) | PMV Pharmaceuticals, Inc. | $1.12 (22 Dec) | -9.3% since 13 Dec | -6.5 pts | [2026-12-13](../scans/2026-12-13.md) |
| [POLA](POLA.md) | Polar Power, Inc. | $0.274 (22 Dec) | -78.3% since 28 Sep | -73.4 pts | [2026-12-10](../scans/2026-12-10.md) |
| [PRE](PRE.md) | Yeung Danny Sheng Wu (director, Chief Executive Officer) bought 75,000 shares at $9.77 = $733,100 on 2026-11-24 | $8.59 (22 Dec) | -14.4% since 26 Nov | -16.3 pts | [2026-11-26](../scans/2026-11-26.md) |
| [PRTA](PRTA.md) | SCULLY WILLIAM P (10% owner) bought 150,000 shares at $8.15 = $1,222,045 on 2026-10-23 | $7.68 (22 Dec) | -12.8% since 27 Oct | -5.8 pts | [2026-12-18](../scans/2026-12-18.md) |
| [PZZA](PZZA.md) | PAPA JOHNS INTERNATIONAL INC, filed by Norbel Investments, S.L. | $16.34 (22 Dec) | -10.4% since 21 Oct | -8.0 pts | [2026-10-21](../scans/2026-10-21.md) |
| [RAPP](RAPP.md) | Sanchez Ramiro (director) bought 3,600 shares at $27.35 = $98,478 on 2026-10-23 | $23.53 (22 Dec) | -7.1% since 26 Oct | -1.9 pts | [2026-12-17](../scans/2026-12-17.md) |
| [RENT](RENT.md) | Nexus Capital Management LP (director, 10% owner) + Gateway Runway, LLC (director, 10% owner) + Gateway Runway Intermediate Holdings, Inc. (director, 10% owner) + 7 more bought 632,922 shares at $3.55 = $2,246,873 on 2026-10-21 | $1.36 (22 Dec) | -51.8% since 26 Oct | -48.5 pts | [2026-10-26](../scans/2026-10-26.md) |
| [RFX](RFX.md) | RFX |  | no since 09 Dec |  | [2026-12-14](../scans/2026-12-14.md) |
| [RGNX](RGNX.md) | going concern: "These conditions raise substantial doubt about the Company's ability to continue as a going concern within 12 months from the date these consolidated financial statements" | $6.99 (22 Dec) | -8.3% since 06 Nov | -5.8 pts | [2026-12-15](../scans/2026-12-15.md) |
| [RIG](RIG.md) | Transocean Ltd. | $4.90 (22 Dec) | -12.5% since 12 Oct | -8.7 pts | [2026-12-14](../scans/2026-12-14.md) |
| [RKLB](RKLB.md) | Rocket Lab Corp | $56.64 (22 Dec) | +2.5% since 15 Oct | +7.5 pts | [2026-12-18](../scans/2026-12-18.md) |
| [RMIX](RMIX.md) | Suncrete, Inc. | $6.05 (22 Dec) | -13.2% since 25 Nov | -12.4 pts | [2026-12-03](../scans/2026-12-03.md) |
| [RSSS](RSSS.md) | Research Solutions, Inc. | $3.16 (22 Dec) | +1.1% since 23 Nov | -0.2 pts | [2026-12-19](../scans/2026-12-19.md) |
| [RVSB](RVSB.md) | RIVERVIEW BANCORP INC, filed by Nierenberg Investment Management Company, LLC | $6.28 (22 Dec) | +2.9% since 10 Dec | +1.6 pts | [2026-12-21](../scans/2026-12-21.md) |
| [RWT](RWT.md) | Redwood Trust Inc | $2.48 (22 Dec) | -20.1% since 03 Nov | -3.2 pts | [2026-12-19](../scans/2026-12-19.md) |
| [SANA](SANA.md) | Sana Biotechnology, Inc. | $2.71 (22 Dec) | +2.9% since 28 Oct | +7.8 pts | [2026-12-21](../scans/2026-12-21.md) |
| [SANG](SANG.md) | private placement, merger agreement, going private, tender offer [6-K](https://www.sec.gov/Archives/edgar/data/1753368/000110465926125490/tm2629409d1_ex99-1.htm) | $4.96 (22 Dec) | +4.0% since 13 Nov | +8.2 pts | [2026-12-12](../scans/2026-12-12.md) |
| [SBGSY](SBGSY.md) | SBGSY | $49.69 (22 Dec) | -14.6% since 06 Oct | -7.9 pts | [2026-11-22](../scans/2026-11-22.md) |
| [SDRL](SDRL.md) | SEADRILL Ltd, filed by Elliott Investment Management L.P. | $45.57 (22 Dec) | -3.0% since 12 Oct | -1.7 pts | [2026-12-10](../scans/2026-12-10.md) |
| [SEI](SEI.md) | Brock Amanda M (director, Co-Chief Executive Officer) bought 5,000 shares at $53.78 = $268,900 on 2026-11-20 | $69.00 (22 Dec) | +13.2% since 16 Nov | +13.8 pts | [2026-12-14](../scans/2026-12-14.md) |
| [SEV](SEV.md) | Aptera Motors Corp | $1.47 (22 Dec) | -4.8% since 13 Oct | -1.1 pts | [2026-12-16](../scans/2026-12-16.md) |
| [SEVN](SEVN.md) | Jordan Matthew P. (director) bought 10,000 shares at $6.56 = $65,600 on 2026-10-30 | $6.90 (22 Dec) | -0.3% since 04 Nov | +5.3 pts | [2026-12-16](../scans/2026-12-16.md) |
| [SGMT](SGMT.md) | Sagimet Biosciences Inc. | $9.77 (22 Dec) | -2.7% since 13 Dec | -3.7 pts | [2026-12-13](../scans/2026-12-13.md) |
| [SGRY](SGRY.md) | Surgery Partners, Inc. | $27.11 (22 Dec) | +16.6% since 26 Oct | +21.2 pts | [2026-12-08](../scans/2026-12-08.md) |
| [SMR](SMR.md) | NUSCALE POWER Corp | $2.81 (22 Dec) | -54.3% since 15 Oct | -49.5 pts | [2026-11-11](../scans/2026-11-11.md) |
| [SNTI](SNTI.md) | Senti Biosciences Holdings, Inc. | $1.30 (22 Dec) | -87.7% since 04 Oct | -81.5 pts | [2026-12-02](../scans/2026-12-02.md) |
| [SRZN](SRZN.md) | Surrozen, Inc./DE | $32.49 (22 Dec) | +0.5% since 16 Nov | +4.3 pts | [2026-11-27](../scans/2026-11-27.md) |
| [SSTI](SSTI.md) | Soundthinking, Inc. | $8.24 (17 Nov) | live since 29 Sep | +2.0 pts | [2026-12-02](../scans/2026-12-02.md) |
| [STC](STC.md) | EPPINGER FREDERICK H (director, Chief Executive Officer) bought 3,000 shares at $44.45 = $133,350 on 2026-10-26 | $46.47 (22 Dec) | +4.9% since 28 Oct | +9.5 pts | [2026-12-01](../scans/2026-12-01.md) |
| [STIM](STIM.md) | going concern: "Therefore, substantial doubt exists about the Company’s ability to continue as a going concern" | $1.86 (22 Dec) | -23.5% since 05 Nov | -22.1 pts | [2026-11-27](../scans/2026-11-27.md) |
| [SWBI](SWBI.md) | Smith & Wesson Brands, Inc. | $16.58 (22 Dec) | +9.8% since 21 Oct | +13.2 pts | [2026-12-19](../scans/2026-12-19.md) |
| [TACT](TACT.md) | TRANSACT TECHNOLOGIES INC, filed by Gillman Charles M | $4.68 (22 Dec) | -5.1% since 11 Nov | +2.5 pts | [2026-11-13](../scans/2026-11-13.md) |
| [TBBK](TBBK.md) | Cohn Matthew (director) bought 1,000 shares at $45.54 = $45,540 on 2026-11-03 | $45.10 (22 Dec) | -5.5% since 05 Nov | -3.1 pts | [2026-11-24](../scans/2026-11-24.md) |
| [TE](TE.md) | T1 Energy Inc. | $0.590 (22 Dec) | -60.4% since 16 Nov | -58.1 pts | [2026-12-19](../scans/2026-12-19.md) |
| [THO](THO.md) | Thor Industries Inc | $65.91 (22 Dec) | +0.7% since 14 Oct | +0.6 pts | [2026-12-16](../scans/2026-12-16.md) |
| [TKNO](TKNO.md) | Alpha Teknova, Inc. | $8.65 (22 Dec) | +47.9% since 21 Oct | +57.8 pts | [2026-10-27](../scans/2026-10-27.md) |
| [TMCR](TMCR.md) | Metals Royalty Co Inc. | $2.33 (22 Dec) | +9.8% since 23 Oct | +12.0 pts | [2026-12-17](../scans/2026-12-17.md) |
| [TMS](TMS.md) | Moore Evan Charles (director) bought 58,208 shares at $4.41 = $256,406 on 2026-11-24 | $3.02 (22 Dec) | -24.0% since 26 Nov | -23.9 pts | [2026-12-11](../scans/2026-12-11.md) |
| [TNON](TNON.md) | Tenon Medical, Inc. | $1.07 (22 Dec) | -63.1% since 13 Oct | -59.4 pts | [2026-12-10](../scans/2026-12-10.md) |
| [TONX](TONX.md) | TON Strategy Co, filed by Stotz Manuel | $1.88 (22 Dec) | -43.9% since 28 Oct | -37.1 pts | [2026-10-28](../scans/2026-10-28.md) |
| [TRIP](TRIP.md) | TripAdvisor, Inc. | $7.57 (22 Dec) | +4.8% since 18 Nov | +5.4 pts | [2026-12-01](../scans/2026-12-01.md) |
| [TROX](TROX.md) | Romano John D (director, CEO and Director) bought 75,000 shares at $1.86 = $139,320 on 2026-11-24 | $1.87 (22 Dec) | -8.1% since 26 Nov | -9.4 pts | [2026-11-26](../scans/2026-11-26.md) |
| [TRTX](TRTX.md) | SILVERSTEIN WENDY (director) bought 38,900 shares at $6.51 = $253,239 on 2026-10-30 | $6.87 (22 Dec) | -5.4% since 04 Nov | +0.2 pts | [2026-12-12](../scans/2026-12-12.md) |
| [TTMI](TTMI.md) | Ali Wajid (director) bought 10,000 shares at $90.25 = $902,460 on 2026-10-28 | $68.70 (22 Dec) | -17.2% since 01 Nov | -12.8 pts | [2026-11-20](../scans/2026-11-20.md) |
| [TTRX](TTRX.md) | Turn Therapeutics Inc. | $5.32 (22 Dec) | -46.3% since 10 Nov | -41.2 pts | [2026-12-18](../scans/2026-12-18.md) |
| [UAMY](UAMY.md) | United States Antimony Corp | $2.63 (22 Dec) | -33.3% since 05 Oct | -27.9 pts | [2026-11-20](../scans/2026-11-20.md) |
| [UEC](UEC.md) | Adnani Amir (director, President and CEO) bought 25,000 shares at $5.00 = $125,000 on 2026-12-11 | $5.52 (22 Dec) | +7.0% since 13 Dec | +4.5 pts | [2026-12-13](../scans/2026-12-13.md) |
| [UMAC](UMAC.md) | Unusual Machines, Inc. | $11.88 (22 Dec) | -39.5% since 12 Oct | -34.1 pts | [2026-12-01](../scans/2026-12-01.md) |
| [UPBD](UPBD.md) | BROWN JEFFREY J (director) bought 17,645 shares at $22.67 = $400,012 on 2026-11-02 | $30.99 (22 Dec) | +24.6% since 05 Nov | +28.8 pts | [2026-11-20](../scans/2026-11-20.md) |
| [UVV](UVV.md) | Diel Steven S. (See Remarks) bought 10,000 shares at $33.06 = $330,622 on 2026-11-30 | $35.22 (22 Dec) | -2.9% since 03 Dec | +0.4 pts | [2026-12-03](../scans/2026-12-03.md) |
| [VAL](VAL.md) | Valaris Ltd | $78.14 (01 Dec) | live since 12 Oct | +2.0 pts | [2026-12-10](../scans/2026-12-10.md) |
| [VERU](VERU.md) | going concern: "...stating that our losses from operations and required additional funding to finance our operations raise substantial doubt about our ability to continue as a going concern for a period of one year after the date the financial statements are issued" | $1.47 (22 Dec) | -21.2% since 10 Dec | -20.7 pts | [2026-12-10](../scans/2026-12-10.md) |
| [VHUB](VHUB.md) | VenHub Global, Inc. | $0.112 (22 Dec) | -76.6% since 04 Oct | -68.7 pts | [2026-12-01](../scans/2026-12-01.md) |
| [VISN](VISN.md) | Watts Claudius E. IV (director) bought 200,000 shares at $4.16 = $831,060 on 2026-11-09 | $4.49 (22 Dec) | +6.0% since 13 Nov | +12.3 pts | [2026-11-26](../scans/2026-11-26.md) |
| [VIVK](VIVK.md) | going concern: "These factors raise substantial doubt regarding the Company’s ability to continue as a going concern" | $0.818 (22 Dec) | -40.3% since 01 Dec | -35.4 pts | [2026-12-08](../scans/2026-12-08.md) |
| [VLN](VLN.md) | Valens Semiconductor Ltd., filed by Value Base Ltd. | $1.27 (22 Dec) | -4.1% since 25 Nov | -5.4 pts | [2026-11-25](../scans/2026-11-25.md) |
| [VPG](VPG.md) | Vishay Precision Group, Inc. | $52.36 (22 Dec) | +17.7% since 26 Nov | +14.5 pts | [2026-11-27](../scans/2026-11-27.md) |
| [VRA](VRA.md) | Vera Bradley, Inc., filed by ROYCE & ASSOCIATES LP | $5.27 (22 Dec) | -13.9% since 22 Oct | -10.3 pts | [2026-10-22](../scans/2026-10-22.md) |
| [VREX](VREX.md) | Varex Imaging Corp | $18.24 (22 Dec) | -0.9% since 22 Oct | +2.4 pts | [2026-12-19](../scans/2026-12-19.md) |
| [VRT](VRT.md) | Vertiv Holdings Co | $181.41 (22 Dec) | -28.5% since 05 Oct | -21.8 pts | [2026-11-13](../scans/2026-11-13.md) |
| [WGO](WGO.md) | Winnebago Industries Inc | $22.26 (22 Dec) | -3.6% since 14 Oct | -3.2 pts | [2026-12-16](../scans/2026-12-16.md) |
| [WIX](WIX.md) | Wix.com Ltd. | $58.85 (22 Dec) | -6.4% since 23 Nov | -8.1 pts | [2026-11-24](../scans/2026-11-24.md) |
| [WORX](WORX.md) | SCWorx Corp. | $1.03 (22 Dec) | -81.3% since 05 Oct | -75.4 pts | [2026-11-27](../scans/2026-11-27.md) |
| [WTI](WTI.md) | W&t Offshore Inc | $2.87 (22 Dec) | -21.4% since 14 Oct | -19.1 pts | [2026-10-29](../scans/2026-10-29.md) |
| [XGN](XGN.md) | Exagen Inc. | $5.47 (22 Dec) | +40.4% since 18 Nov | +41.6 pts | [2026-12-19](../scans/2026-12-19.md) |
| [XRPN](XRPN.md) | Evernorth Holdings Inc. | $7.34 (22 Dec) | -57.0% since 09 Oct | -51.4 pts | [2026-12-10](../scans/2026-12-10.md) |
| [XYF](XYF.md) | X Financial | $5.22 (22 Dec) | -9.1% since 06 Nov | -5.2 pts | [2026-12-02](../scans/2026-12-02.md) |
| [ZURA](ZURA.md) | Zura Bio Ltd | $0.891 (22 Dec) | -79.5% since 28 Oct | -73.6 pts | [2026-11-09](../scans/2026-11-09.md) |
