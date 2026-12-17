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
| [ACB](ACB.md) | Aurora Cannabis Inc | $3.91 (17 Dec) | -1.5% since 20 Oct | +3.2 pts | [2026-12-16](../scans/2026-12-16.md) |
| [ALEC](ALEC.md) | Alector, Inc. | $3.21 (17 Dec) | +74.5% since 16 Oct | +76.6 pts | [2026-12-08](../scans/2026-12-08.md) |
| [ARTV](ARTV.md) | Artiva Biotherapeutics, Inc. | $4.57 (17 Dec) | +7.0% since 27 Oct | +11.1 pts | [2026-12-15](../scans/2026-12-15.md) |
| [BMBL](BMBL.md) | Bumble Inc. | $6.01 (17 Dec) | +0.9% since 13 Oct | +4.6 pts | [2026-12-14](../scans/2026-12-14.md) |
| [BMEZ](BMEZ.md) | BlackRock Health Sciences Term Trust | $16.88 (17 Dec) | +3.6% since 16 Oct | +6.5 pts | [2026-11-21](../scans/2026-11-21.md) |
| [BMM](BMM.md) | private placement [6-K](https://www.sec.gov/Archives/edgar/data/1732379/000155485526002139/ex991_1.htm) | $2.36 (17 Dec) | -45.1% since 20 Oct | -40.6 pts | [2026-12-16](../scans/2026-12-16.md) |
| [BORR](BORR.md) | Borr Drilling Ltd | $4.80 (17 Dec) | -2.6% since 12 Oct | +1.6 pts | [2026-12-16](../scans/2026-12-16.md) |
| [BRSP](BRSP.md) | BrightSpire Capital, Inc. | $2.99 (17 Dec) | -25.7% since 29 Sep | -17.4 pts | [2026-12-09](../scans/2026-12-09.md) |
| [BYRN](BYRN.md) | Roth Adam L. (director) bought 15,000 shares at $4.69 = $70,375 on 2026-10-15 | $2.33 (17 Dec) | -51.9% since 18 Oct | -50.7 pts | [2026-12-08](../scans/2026-12-08.md) |
| [CCAP](CCAP.md) | Crescent Capital BDC, Inc. | $9.51 (17 Dec) | +2.9% since 09 Nov | +1.9 pts | [2026-12-03](../scans/2026-12-03.md) |
| [CHDN](CHDN.md) | Churchill Downs Inc | $89.61 (17 Dec) | +18.3% since 28 Sep | +23.9 pts | [2026-11-10](../scans/2026-11-10.md) |
| [CLBT](CLBT.md) | Cellebrite DI Ltd. | $11.07 (17 Dec) | -6.5% since 04 Dec | -3.4 pts | [2026-12-16](../scans/2026-12-16.md) |
| [CPAC](CPAC.md) | Cementos Pacasmayo Saa | $7.85 (17 Dec) | -38.0% since 21 Oct | -33.8 pts | [2026-12-09](../scans/2026-12-09.md) |
| [CRMT](CRMT.md) | Americas Carmart Inc | $0.320 (11 Dec) | live since 08 Oct | +98.8 pts | [2026-12-16](../scans/2026-12-16.md) |
| [CSR](CSR.md) | Centerspace | $58.37 (17 Dec) | +7.2% since 07 Oct | +12.0 pts | [2026-11-11](../scans/2026-11-11.md) |
| [CTVA](CTVA.md) | Corteva, Inc. | $7.79 (17 Dec) | +544.2% since 29 Sep | +549.9 pts | [2026-11-24](../scans/2026-11-24.md) |
| [DEI](DEI.md) | Douglas Emmett Inc | $9.53 (17 Dec) | -0.6% since 10 Dec | +0.0 pts | [2026-12-16](../scans/2026-12-16.md) |
| [DIBS](DIBS.md) | 1stdibs.com, Inc., filed by Catsimatidis John A. Jr | $5.30 (17 Dec) | +23.4% since 20 Oct | +28.2 pts | [2026-12-16](../scans/2026-12-16.md) |
| [DOLE](DOLE.md) | Dole plc | $13.68 (17 Dec) | +1.8% since 23 Oct | +6.8 pts | [2026-11-19](../scans/2026-11-19.md) |
| [DXYZ](DXYZ.md) | Destiny Tech100 Inc. | $25.15 (17 Dec) | +6.5% since 20 Nov | +3.4 pts | [2026-12-10](../scans/2026-12-10.md) |
| [ELMT](ELMT.md) | Elmet Group Co. | $21.86 (17 Dec) | +11.3% since 25 Sep | +19.7 pts | [2026-12-15](../scans/2026-12-15.md) |
| [ESRT](ESRT.md) | Empire State Realty Trust, Inc. | $5.52 (17 Dec) | +30.5% since 05 Oct | +35.8 pts | [2026-11-17](../scans/2026-11-17.md) |
| [EVF](EVF.md) | Eaton Vance Senior Income Trust | $4.85 (17 Dec) | +1.0% since 09 Dec | +3.4 pts | [2026-12-13](../scans/2026-12-13.md) |
| [FCFS](FCFS.md) | FirstCash Holdings, Inc. | $179.93 (17 Dec) | +2.0% since 08 Dec | +4.8 pts | [2026-12-14](../scans/2026-12-14.md) |
| [FEAM](FEAM.md) | Weibel Paul Wesley III (Chief Executive Officer) bought 7,176 shares at $3.48 = $24,972 on 2026-10-08 | $2.51 (17 Dec) | -24.2% since 08 Oct | -17.7 pts | [2026-12-08](../scans/2026-12-08.md) |
| [FPI](FPI.md) | Farmland Partners Inc. | $9.82 (17 Dec) | +6.9% since 03 Dec | +7.2 pts | [2026-12-09](../scans/2026-12-09.md) |
| [GPRE](GPRE.md) | Green Plains Inc. | $12.86 (17 Dec) | +15.8% since 30 Nov | +18.9 pts | [2026-12-08](../scans/2026-12-08.md) |
| [GPRO](GPRO.md) | GoPro, Inc. | $0.504 (17 Dec) | -52.0% since 16 Oct | -52.1 pts | [2026-12-15](../scans/2026-12-15.md) |
| [GRDX](GRDX.md) | GridAI Power Corp. | $3.31 (17 Dec) | -28.5% since 20 Oct | -22.4 pts | [2026-12-15](../scans/2026-12-15.md) |
| [HMH](HMH.md) | HMH Holding Inc | $12.05 (17 Dec) | -37.5% since 28 Sep | -30.1 pts | [2026-12-09](../scans/2026-12-09.md) |
| [IMMR](IMMR.md) | Singer Eric (director, President and CEO) bought 41,000 shares at $7.14 = $292,800 on 2026-10-07 | $8.60 (17 Dec) | +17.0% since 12 Oct | +22.6 pts | [2026-12-14](../scans/2026-12-14.md) |
| [IMSR](IMSR.md) | Terrestrial Energy Inc. /DE/ | $2.64 (17 Dec) | -17.9% since 15 Oct | -13.9 pts | [2026-12-02](../scans/2026-12-02.md) |
| [KNOP](KNOP.md) | KNOT Offshore Partners LP | $9.95 (17 Dec) | +35.9% since 21 Nov | +13.4 pts | [2026-12-16](../scans/2026-12-16.md) |
| [LCII](LCII.md) | Lci Industries | $94.44 (17 Dec) | +19.0% since 13 Oct | +23.7 pts | [2026-12-16](../scans/2026-12-16.md) |
| [LENZ](LENZ.md) | LENZ Therapeutics, Inc. | $2.77 (17 Dec) | -3.5% since 15 Dec | -5.9 pts | [2026-12-16](../scans/2026-12-16.md) |
| [LOMA](LOMA.md) | Loma Negra Compania Industrial Argentina Sociedad Anonima | $9.45 (17 Dec) | +0.0% since 08 Dec | +2.5 pts | [2026-12-14](../scans/2026-12-14.md) |
| [MDA](MDA.md) | MDA Space Ltd. | $30.01 (17 Dec) | +8.8% since 14 Oct | +13.6 pts | [2026-12-08](../scans/2026-12-08.md) |
| [MG](MG.md) | Mistras Group, Inc. | $20.27 (17 Dec) | -1.9% since 15 Oct | +1.0 pts | [2026-12-15](../scans/2026-12-15.md) |
| [MNTS](MNTS.md) | Momentus Inc. | $1.47 (17 Dec) | -28.3% since 23 Nov | -24.8 pts | [2026-12-10](../scans/2026-12-10.md) |
| [MOD](MOD.md) | Modine Manufacturing Co | $253.57 (17 Dec) | +41.9% since 30 Sep | +46.6 pts | [2026-12-14](../scans/2026-12-14.md) |
| [MSGK](MSGK.md) | Madison Square Garden Sports Corp. | $321.27 (17 Dec) | +3.2% since 06 Nov | +8.0 pts | [2026-12-13](../scans/2026-12-13.md) |
| [MTUS](MTUS.md) | Metallus Inc. | $15.46 (17 Dec) | -17.9% since 25 Sep | -14.7 pts | [2026-12-10](../scans/2026-12-10.md) |
| [NKLR](NKLR.md) | Terra Innovatum Global N.V. | $1.45 (17 Dec) |  |  | [2026-12-13](../scans/2026-12-13.md) |
| [NPB](NPB.md) | Northpointe Bancshares Inc | $13.43 (17 Dec) | -17.1% since 28 Oct | -12.0 pts | [2026-12-16](../scans/2026-12-16.md) |
| [NUS](NUS.md) | Nu Skin Enterprises, Inc. | $5.20 (17 Dec) | +0.8% since 09 Dec | +3.9 pts | [2026-12-14](../scans/2026-12-14.md) |
| [PED](PED.md) | Pedevco Corp | $11.95 (17 Dec) | -6.7% since 14 Oct | -5.4 pts | [2026-12-16](../scans/2026-12-16.md) |
| [PTC](PTC.md) | Ptc Inc. | $196.52 (17 Dec) | +2.2% since 05 Oct | +9.2 pts | [2026-12-13](../scans/2026-12-13.md) |
| [PUSA](PUSA.md) | Aureus Greenway Holdings Inc | $2.23 (17 Dec) | -23.0% since 05 Oct | -18.5 pts | [2026-12-15](../scans/2026-12-15.md) |
| [RWAY](RWAY.md) | Runway Growth Finance Corp. | $5.65 (17 Dec) | -12.8% since 02 Nov | -6.9 pts | [2026-12-10](../scans/2026-12-10.md) |
| [RXO](RXO.md) | RXO, Inc. | $29.40 (17 Dec) | +2.6% since 05 Oct | +9.7 pts | [2026-12-16](../scans/2026-12-16.md) |
| [RYAM](RYAM.md) | Rayonier Advanced Materials Inc. | $4.61 (17 Dec) | -43.4% since 28 Sep | -37.3 pts | [2026-12-13](../scans/2026-12-13.md) |
| [SAMG](SAMG.md) | Equinox Partners Investment Management LLC (10% owner) + EQUINOX PARTNERS LP (10% owner) bought 34,126 shares at $10.33 = $352,684 on 2026-10-22 | $10.98 (17 Dec) | +5.3% since 26 Oct | +11.1 pts | [2026-12-16](../scans/2026-12-16.md) |
| [SEER](SEER.md) | Seer, Inc. | $1.93 (17 Dec) | -0.3% since 29 Oct | +9.0 pts | [2026-12-15](../scans/2026-12-15.md) |
| [SKYA](SKYA.md) | SkyAI, Inc. | $1.05 (17 Dec) | -59.6% since 12 Oct | -52.9 pts | [2026-12-08](../scans/2026-12-08.md) |
| [SMTI](SMTI.md) | Sanara MedTech Inc. | $32.93 (17 Dec) | -0.7% since 16 Oct | +3.2 pts | [2026-11-13](../scans/2026-11-13.md) |
| [SPWH](SPWH.md) | Sportsman's Warehouse Holdings, Inc. | $2.59 (17 Dec) | +86.0% since 14 Dec | -9.2 pts | [2026-12-16](../scans/2026-12-16.md) |
| [SRTA](SRTA.md) | Strata Critical Medical, Inc. | $4.59 (17 Dec) | +5.8% since 15 Oct | +5.3 pts | [2026-12-13](../scans/2026-12-13.md) |
| [SUJA](SUJA.md) | Suja Life, Inc. | $7.12 (17 Dec) | +9.7% since 13 Dec | +9.8 pts | [2026-12-14](../scans/2026-12-14.md) |
| [SYNA](SYNA.md) | SYNAPTICS Inc | $117.48 (17 Dec) | -1.3% since 08 Oct | +3.3 pts | [2026-12-15](../scans/2026-12-15.md) |
| [TALO](TALO.md) | Talos Energy Inc. | $13.38 (17 Dec) | -21.4% since 14 Oct | -19.0 pts | [2026-12-15](../scans/2026-12-15.md) |
| [TCPC](TCPC.md) | BlackRock TCP Capital Corp. | $3.71 (17 Dec) | -8.9% since 14 Oct | -6.0 pts | [2026-12-15](../scans/2026-12-15.md) |
| [TENX](TENX.md) | Tenax Therapeutics, Inc. | $1.05 (17 Dec) | -40.3% since 22 Oct | -36.2 pts | [2026-12-09](../scans/2026-12-09.md) |
| [THRM](THRM.md) | Gentherm Inc | $26.96 (17 Dec) | -14.4% since 29 Sep | -8.8 pts | [2026-11-10](../scans/2026-11-10.md) |
| [TISI](TISI.md) | Team Inc | $26.17 (17 Dec) | -0.8% since 09 Dec | +1.1 pts | [2026-12-16](../scans/2026-12-16.md) |
| [TRMD](TRMD.md) | TORM plc, filed by Hafnia Ltd | $35.82 (17 Dec) | +11.2% since 19 Nov | +11.9 pts | [2026-12-10](../scans/2026-12-10.md) |
| [TWST](TWST.md) | Twist Bioscience Corp | $123.07 (17 Dec) | -36.3% since 30 Sep | -31.2 pts | [2026-12-10](../scans/2026-12-10.md) |
| [ULBI](ULBI.md) | Ultralife Corp | $15.72 (17 Dec) | +0.7% since 28 Oct | +7.4 pts | [2026-12-08](../scans/2026-12-08.md) |
| [UROY](UROY.md) | Uranium Royalty Corp. | $2.33 (17 Dec) | +4.7% since 09 Dec | +10.0 pts | [2026-12-13](../scans/2026-12-13.md) |
| [UTI](UTI.md) | Universal Technical Institute Inc | $24.25 (17 Dec) | +10.5% since 13 Dec | +10.4 pts | [2026-12-14](../scans/2026-12-14.md) |
| [UUUU](UUUU.md) | Energy Fuels Inc | $5.53 (17 Dec) | -40.4% since 13 Oct | -34.9 pts | [2026-11-19](../scans/2026-11-19.md) |
| [VVR](VVR.md) | Invesco Senior Income Trust | $2.81 (17 Dec) | -1.8% since 04 Nov | +6.1 pts | [2026-12-10](../scans/2026-12-10.md) |
| [VYLR](VYLR.md) | Vylor Inc. | $67.48 (17 Dec) | -1.1% since 01 Oct | +4.9 pts | [2026-12-16](../scans/2026-12-16.md) |
| [WHF](WHF.md) | WhiteHorse Finance, Inc. | $8.14 (17 Dec) | +16.8% since 28 Sep | +23.2 pts | [2026-12-15](../scans/2026-12-15.md) |
| [XPOF](XPOF.md) | Xponential Fitness, Inc. | $4.70 (17 Dec) | -2.4% since 13 Oct | +1.9 pts | [2026-12-01](../scans/2026-12-01.md) |
| [XRN](XRN.md) | Chiron Real Estate Inc. | $38.01 (17 Dec) | +20.2% since 04 Nov | +28.8 pts | [2026-12-13](../scans/2026-12-13.md) |
| [ZONE](ZONE.md) | Zone Frontier Inc. | $2.47 (17 Dec) | -56.7% since 29 Oct | -43.1 pts | [2026-12-16](../scans/2026-12-16.md) |

## Ideas

| ticker | company | latest | since first found | vs IWM | last mention |
|---|---|---|---|---|---|
| [GNLN](GNLN.md) | going concern: "These conditions and events, considered in the aggregate, raise substantial doubt about the Company’s ability to continue as a going concern within one year after the date these condensed consolidated financial" | $1.88 (17 Dec) | -36.4% since 07 Oct | -29.9 pts | [2026-12-13](../scans/2026-12-13.md) |
| [ORI](ORI.md) | Old Republic International Corp | $36.95 (17 Dec) | -0.3% since 10 Dec | +0.0 pts | [2026-12-13](../scans/2026-12-13.md) |

## Setups (watch only)

| ticker | company | latest | since first found | vs IWM | last mention |
|---|---|---|---|---|---|
| [AAON](AAON.md) | Aaon, Inc. | $88.67 (17 Dec) | +5.1% since 05 Oct | +11.3 pts | [2026-12-08](../scans/2026-12-08.md) |
| [ABEO](ABEO.md) | Abeona Therapeutics Inc. | $2.65 (17 Dec) | -39.8% since 23 Oct | -35.0 pts | [2026-11-30](../scans/2026-11-30.md) |
| [ABTC](ABTC.md) | Mateen Justin (director) bought 675,000 shares at $5.98 = $4,038,592 on 2026-12-02 | $4.85 (17 Dec) | -22.3% since 04 Nov | -13.2 pts | [2026-12-09](../scans/2026-12-09.md) |
| [ACOG](ACOG.md) | Opaleye Management Inc. (10% owner) bought 36,940 shares at $8.35 = $308,576 on 2026-10-16 | $8.75 (17 Dec) | +1.6% since 20 Oct | +6.6 pts | [2026-12-07](../scans/2026-12-07.md) |
| [ACVA](ACVA.md) | ACV Auctions Inc. | $10.50 (15 Oct) | live since 29 Sep | +3.0 pts | [2026-11-10](../scans/2026-11-10.md) |
| [ADEA](ADEA.md) | MOLONEY DANIEL M (director) bought 10,000 shares at $16.27 = $162,700 on 2026-12-01 | $17.23 (17 Dec) | +10.9% since 08 Dec | +14.2 pts | [2026-12-16](../scans/2026-12-16.md) |
| [ADSK](ADSK.md) | Autodesk, Inc. | $216.32 (17 Dec) | -6.5% since 06 Oct | -1.2 pts | [2026-11-24](../scans/2026-11-24.md) |
| [ADTN](ADTN.md) | STANTON THOMAS R (director, Chairman & CEO) bought 150,000 shares at $4.01 = $600,900 on 2026-11-06 | $6.57 (17 Dec) | +48.9% since 10 Nov | +52.8 pts | [2026-11-12](../scans/2026-11-12.md) |
| [AEHL](AEHL.md) | Antelope Enterprise Holdings Ltd | $9.00 (17 Dec) | +1.6% since 23 Oct | +6.2 pts | [2026-11-11](../scans/2026-11-11.md) |
| [AFCG](AFCG.md) | TANNENBAUM LEONARD M (director, 10% owner) bought 18,500 shares at $3.08 = $56,980 on 2026-11-06 | $3.48 (17 Dec) | -0.3% since 10 Nov | +6.8 pts | [2026-12-16](../scans/2026-12-16.md) |
| [AFYA](AFYA.md) | merger agreement [6-K](https://www.sec.gov/Archives/edgar/data/1771007/000129281426005404/ex99-1.htm) | $11.56 (17 Dec) | +13.8% since 26 Nov | +1.8 pts | [2026-11-26](../scans/2026-11-26.md) |
| [AGMB](AGMB.md) | Epstein David R (director) bought 10,000 shares at $8.88 = $88,800 on 2026-10-21 | $5.72 (17 Dec) | -36.8% since 23 Oct | -32.5 pts | [2026-12-14](../scans/2026-12-14.md) |
| [AIRI](AIRI.md) | Air Industries Group | $2.80 (17 Dec) | -6.7% since 10 Nov | +4.8 pts | [2026-12-16](../scans/2026-12-16.md) |
| [AKAN](AKAN.md) | Akanda Corp. | $1.37 (17 Dec) | -65.6% since 02 Dec | -57.3 pts | [2026-12-08](../scans/2026-12-08.md) |
| [ALLO](ALLO.md) | Allogene Therapeutics, Inc. | $0.868 (17 Dec) | -33.2% since 28 Oct | -28.0 pts | [2026-12-13](../scans/2026-12-13.md) |
| [ALT](ALT.md) | Sohn Catherine A. (director) bought 10,000 shares at $1.43 = $14,300 on 2026-11-24 | $1.29 (17 Dec) | -10.7% since 26 Nov | -10.3 pts | [2026-11-26](../scans/2026-11-26.md) |
| [AMPY](AMPY.md) | Amplify Energy Corp. | $3.31 (17 Dec) | -23.7% since 14 Oct | -20.8 pts | [2026-11-09](../scans/2026-11-09.md) |
| [AMRC](AMRC.md) | Ameresco, Inc. | $20.35 (17 Dec) | -23.2% since 11 Nov | -13.9 pts | [2026-12-07](../scans/2026-12-07.md) |
| [ARCT](ARCT.md) | Arcturus Therapeutics Holdings Inc. | $8.92 (17 Dec) | +11.9% since 17 Nov | +13.3 pts | [2026-12-14](../scans/2026-12-14.md) |
| [ASTS](ASTS.md) | AST SpaceMobile, Inc. | $26.17 (17 Dec) | -41.1% since 15 Oct | -35.0 pts | [2026-12-16](../scans/2026-12-16.md) |
| [ATKR](ATKR.md) | Atkore Inc. | $94.96 (16 Oct) | live since 07 Oct | +4.4 pts | [2026-10-28](../scans/2026-10-28.md) |
| [ATRA](ATRA.md) | Atara Biotherapeutics, Inc. | $9.06 (17 Dec) | +16.6% since 10 Dec | +17.2 pts | [2026-12-13](../scans/2026-12-13.md) |
| [AZUL](AZUL.md) | Azul SA | $4.03 (17 Dec) | -0.5% since 26 Oct | +0.1 pts | [2026-10-27](../scans/2026-10-27.md) |
| [BAK](BAK.md) | Braskem SA | $0.566 (17 Dec) | -48.1% since 06 Nov | -44.0 pts | [2026-12-13](../scans/2026-12-13.md) |
| [BBDC](BBDC.md) | Mulhern Mark F (director) bought 31,606 shares at $7.85 = $248,107 on 2026-12-11 | $8.04 (17 Dec) | +0.2% since 15 Dec | -1.6 pts | [2026-12-15](../scans/2026-12-15.md) |
| [BCIC](BCIC.md) | BCP Investment Corp | $5.00 (17 Dec) | -9.9% since 12 Nov | -5.6 pts | [2026-11-13](../scans/2026-11-13.md) |
| [BCTX](BCTX.md) | going concern: "...in legislation and regulations may affect our ability to generate revenue and profitability ● There is substantial doubt about our ability to continue as a going concern ● We are dependent on our key personnel; ● We have an unproven market for our pr" | $1.93 (17 Dec) | -36.6% since 01 Nov | -30.7 pts | [2026-12-15](../scans/2026-12-15.md) |
| [BHR](BHR.md) | Stockton Richard J (director, President and CEO) bought 50,000 shares at $1.76 = $88,000 on 2026-11-27 | $1.62 (17 Dec) | +16.2% since 26 Oct | +20.6 pts | [2026-12-15](../scans/2026-12-15.md) |
| [BIAF](BIAF.md) | bioAffinity Technologies, Inc. | $1.61 (17 Dec) | -65.9% since 09 Oct | -60.7 pts | [2026-12-04](../scans/2026-12-04.md) |
| [BKV](BKV.md) | MILLER CHARLES C III (director) bought 50,000 shares at $11.64 = $582,215 on 2026-12-09 | $10.25 (17 Dec) | -10.0% since 13 Dec | -9.3 pts | [2026-12-16](../scans/2026-12-16.md) |
| [BNGO](BNGO.md) | going concern: "...which indicate that based on the Company’s expected operating losses and negative cash flows, there is substantial doubt about the Company’s ability to continue as a going concern within twelve months after the date that the unaudited condensed conso"; mentions a bankruptcy petition (can be history or another party) | $0.912 (17 Dec) | -25.2% since 27 Oct | -19.8 pts | [2026-12-13](../scans/2026-12-13.md) |
| [BRBS](BRBS.md) | Blue Ridge Bankshares, Inc. | $3.45 (17 Dec) | -13.3% since 03 Nov | -7.7 pts | [2026-12-16](../scans/2026-12-16.md) |
| [BRUN](BRUN.md) | Boost Run Inc. | $3.45 (17 Dec) | -59.2% since 20 Oct | -56.1 pts | [2026-11-10](../scans/2026-11-10.md) |
| [BSY](BSY.md) | Bentley Systems Inc | $38.78 (17 Dec) | +7.8% since 06 Oct | +13.1 pts | [2026-11-20](../scans/2026-11-20.md) |
| [BXMT](BXMT.md) | Johnson Timothy Steven (director, Chief Executive Officer) bought 90,000 shares at $11.50 = $1,035,351 on 2026-11-04 | $10.18 (17 Dec) | -8.8% since 06 Nov | -5.1 pts | [2026-11-06](../scans/2026-11-06.md) |
| [CABA](CABA.md) | Cabaletta Bio, Inc. | $0.368 (17 Dec) | -75.8% since 28 Oct | -69.3 pts | [2026-12-13](../scans/2026-12-13.md) |
| [CABO](CABO.md) | Cable One, Inc., filed by GRAHAM DONALD | $2.59 (17 Dec) | -52.6% since 01 Nov | -45.1 pts | [2026-12-12](../scans/2026-12-12.md) |
| [CAPL](CAPL.md) | Topper Joseph V. Jr. (director, 10% owner) bought 12,122 shares at $15.68 = $190,073 on 2026-12-14 | $16.95 (17 Dec) | +0.9% since 16 Dec | +0.3 pts | [2026-12-16](../scans/2026-12-16.md) |
| [CCOI](CCOI.md) | going concern: "...liquidity and address the Company’s 2027 Notes and the Company’s 2027 Mirror Notes prior to their maturity, substantial doubt exists about our ability to continue as a going concern over the next twelve months" | $3.49 (17 Dec) | -12.2% since 06 Nov | -8.8 pts | [2026-11-23](../scans/2026-11-23.md) |
| [CHRN](CHRN.md) | ChronoScale Holdings Corp | $8.20 (17 Dec) | -49.7% since 13 Oct | -45.1 pts | [2026-12-14](../scans/2026-12-14.md) |
| [CHRW](CHRW.md) | C. H. Robinson Worldwide, Inc. | $142.65 (17 Dec) | +1.4% since 05 Oct | +8.7 pts | [2026-12-10](../scans/2026-12-10.md) |
| [CLF](CLF.md) | Cleveland-cliffs Inc. | $10.86 (17 Dec) | -10.9% since 05 Oct | -8.2 pts | [2026-12-13](../scans/2026-12-13.md) |
| [CMCT](CMCT.md) | Creative Media & Community Trust Corp, filed by McDonald Robert W. IV | $4.90 (17 Dec) | -7.9% since 16 Nov | -3.5 pts | [2026-12-09](../scans/2026-12-09.md) |
| [CODX](CODX.md) | Co-Diagnostics, Inc. | $0.590 (17 Dec) | -85.7% since 19 Nov | -83.2 pts | [2026-12-16](../scans/2026-12-16.md) |
| [COUR](COUR.md) | Pale Fire Capital SE (10% owner) + Pale Fire Capital SICAV a.s. (10% owner) + Pale Fire Capital investicni spolecnost a.s. (10% owner) + 2 more bought 8,355,251 shares at $3.76 = $31,450,844 on 2026-11-05 | $3.68 (17 Dec) | -1.6% since 06 Nov | -0.6 pts | [2026-11-13](../scans/2026-11-13.md) |
| [CPSH](CPSH.md) | Cps Technologies Corp/de/ | $3.31 (17 Dec) | -5.6% since 26 Oct | -0.6 pts | [2026-11-03](../scans/2026-11-03.md) |
| [CTEV](CTEV.md) | ARES MANAGEMENT LLC (10% owner) + ASOF II Holdings I, L.P. (10% owner) + ASOF II A (DE) Holdings I, L.P. (10% owner) + 1 more bought 70,834 shares at $23.69 = $1,678,106 on 2026-10-26 | $19.06 (17 Dec) | -17.1% since 28 Oct | -11.7 pts | [2026-12-08](../scans/2026-12-08.md) |
| [CVI](CVI.md) | Cvr Energy Inc | $24.41 (17 Dec) | -38.7% since 05 Nov | -34.4 pts | [2026-12-16](../scans/2026-12-16.md) |
| [CVV](CVV.md) | Cvd Equipment Corp | $4.66 (17 Dec) | +29.1% since 05 Nov | +28.5 pts | [2026-12-10](../scans/2026-12-10.md) |
| [CVX](CVX.md) | Chevron Corp | $195.61 (17 Dec) | -9.0% since 12 Oct | -4.6 pts | [2026-11-12](../scans/2026-11-12.md) |
| [CWBC](CWBC.md) | GILL JAGROOP (director) bought 6,500 shares at $23.95 = $155,675 on 2026-12-02 | $22.02 (17 Dec) | -5.8% since 03 Dec | -1.9 pts | [2026-12-15](../scans/2026-12-15.md) |
| [CYAB](CYAB.md) | Cyabra, Inc. | $1.36 (17 Dec) | -77.4% since 04 Oct | -70.8 pts | [2026-12-10](../scans/2026-12-10.md) |
| [CYPH](CYPH.md) | going concern (words found, sentences not read) | $10.03 (17 Dec) | -28.4% since 09 Dec | -26.0 pts | [2026-12-10](../scans/2026-12-10.md) |
| [DFNS](DFNS.md) | T3 Defense Inc. | $0.804 (17 Dec) | -80.4% since 23 Oct | -76.0 pts | [2026-12-01](../scans/2026-12-01.md) |
| [DIN](DIN.md) | Dine Brands Global, Inc. | $35.81 (17 Dec) | +1.8% since 29 Oct | +9.3 pts | [2026-11-21](../scans/2026-11-21.md) |
| [DRK](DRK.md) | going concern: "...30, 2026, cash on hand may not be sufficient to allow the Company to continue operations and there is substantial doubt about our ability to continue as a going concern within 12 months from the date of issuance of our financial statements if we are" | $0.960 (17 Dec) | -52.7% since 21 Oct | -47.8 pts | [2026-11-20](../scans/2026-11-20.md) |
| [DTI](DTI.md) | Prejean Robert Wayne (director, Chief Executive Officer) bought 100,000 shares at $1.64 = $164,300 on 2026-11-09 | $1.60 (17 Dec) | -20.4% since 08 Oct | -15.8 pts | [2026-12-03](../scans/2026-12-03.md) |
| [DYAI](DYAI.md) | Dyadic International Inc | $0.240 (17 Dec) | -47.8% since 04 Oct | -41.2 pts | [2026-11-13](../scans/2026-11-13.md) |
| [ECVT](ECVT.md) | Althoff Donald L. (director) bought 10,080 shares at $9.94 = $100,165 on 2026-12-02 | $9.51 (17 Dec) | -2.6% since 08 Dec | -0.4 pts | [2026-12-08](../scans/2026-12-08.md) |
| [EMPD](EMPD.md) | READ IAN C (director) bought 255,000 shares at $2.10 = $535,110 on 2026-11-19 | $1.97 (17 Dec) | -10.1% since 26 Nov | -12.3 pts | [2026-12-07](../scans/2026-12-07.md) |
| [ENHA](ENHA.md) | Enhanced Group Inc. | $6.04 (17 Dec) | -48.4% since 19 Oct | -44.9 pts | [2026-12-01](../scans/2026-12-01.md) |
| [EPSN](EPSN.md) | Stabell Jason (director, Chief Executive Officer) bought 33,180 shares at $5.40 = $179,114 on 2026-12-01 | $5.06 (17 Dec) | -6.0% since 02 Dec | -1.3 pts | [2026-12-10](../scans/2026-12-10.md) |
| [ETD](ETD.md) | ETHAN ALLEN INTERIORS INC, filed by DGB Investment, Inc. | $14.30 (17 Dec) | -20.7% since 10 Nov | -12.6 pts | [2026-12-16](../scans/2026-12-16.md) |
| [FATE](FATE.md) | Fate Therapeutics Inc | $1.14 (17 Dec) | -47.5% since 28 Oct | -40.7 pts | [2026-12-13](../scans/2026-12-13.md) |
| [FBRT](FBRT.md) | Byrne Richard J (director, Chairman and CEO) bought 162,600 shares at $6.14 = $998,364 on 2026-11-03 | $5.98 (17 Dec) | -3.5% since 06 Nov | +1.4 pts | [2026-11-06](../scans/2026-11-06.md) |
| [FIVN](FIVN.md) | Ramakrishna Sudhakar (director) bought 11,000 shares at $26.25 = $288,750 on 2026-12-02 | $24.72 (17 Dec) | -27.6% since 05 Nov | -4.4 pts | [2026-12-15](../scans/2026-12-15.md) |
| [FLD](FLD.md) | Fold Holdings, Inc. | $0.201 (17 Dec) | -62.8% since 29 Sep | -56.4 pts | [2026-12-08](../scans/2026-12-08.md) |
| [FSSL](FSSL.md) | FS Specialty Lending Fund | $11.17 (17 Dec) | -3.7% since 10 Dec | -5.4 pts | [2026-12-14](../scans/2026-12-14.md) |
| [FUN](FUN.md) | Six Flags Entertainment Corporation/NEW | $8.73 (17 Dec) | -24.8% since 16 Nov | -21.2 pts | [2026-12-08](../scans/2026-12-08.md) |
| [FWDI](FWDI.md) | Forward Industries, Inc. | $2.60 (17 Dec) | -63.9% since 12 Oct | -58.0 pts | [2026-11-12](../scans/2026-11-12.md) |
| [GCTS](GCTS.md) | going concern: "These factors raise substantial doubt about the Company’s ability to continue as a going concern beyond twelve months after the date that these unaudited condensed con" | $1.30 (17 Dec) | +3.2% since 13 Nov | +10.3 pts | [2026-12-15](../scans/2026-12-15.md) |
| [GOLD](GOLD.md) | Tether Global Investments Fund, S.I.C.A.F., S.A. (10% owner) + TPM, S.A. de C.V. (10% owner) + Devasini Giancarlo (10% owner) bought 100,000 shares at $39.27 = $3,927,258 on 2026-10-28 | $38.24 (17 Dec) | +0.5% since 01 Nov | +4.8 pts | [2026-11-26](../scans/2026-11-26.md) |
| [GOVX](GOVX.md) | GeoVax Labs, Inc. | $2.07 (17 Dec) | -73.0% since 04 Oct | -67.3 pts | [2026-12-13](../scans/2026-12-13.md) |
| [GPMT](GPMT.md) | Granite Point Mortgage Trust Inc. | $0.960 (16 Dec) | -79.2% since 04 Nov | -70.0 pts | [2026-11-05](../scans/2026-11-05.md) |
| [GRND](GRND.md) | Grindr Inc. | $17.57 (17 Dec) | +13.6% since 13 Oct | +17.8 pts | [2026-12-02](../scans/2026-12-02.md) |
| [GRNT](GRNT.md) | Granite Ridge Resources, Inc. | $4.86 (17 Dec) | -1.6% since 14 Oct | +0.2 pts | [2026-12-14](../scans/2026-12-14.md) |
| [GRO](GRO.md) | private placement, securities purchase agreement, share consolidation [6-K](https://www.sec.gov/Archives/edgar/data/1472326/000119312526447607/gro-ex99_2.htm) | $1.44 (17 Dec) | -10.6% since 05 Nov | -7.4 pts | [2026-12-16](../scans/2026-12-16.md) |
| [GRRR](GRRR.md) | securities purchase agreement, going private, tender offer [6-K](https://www.sec.gov/Archives/edgar/data/1903145/000121390026114094/ea0310294-6k_gorilla.htm) | $5.85 (17 Dec) | -22.4% since 01 Nov | -16.5 pts | [2026-12-01](../scans/2026-12-01.md) |
| [GSM](GSM.md) | Lopez Madrid Javier (director, EXECUTIVE CHAIRMAN) bought 28,671 shares at $2.62 = $75,000 on 2026-11-06 | $2.27 (17 Dec) | -24.5% since 13 Nov | -17.6 pts | [2026-11-13](../scans/2026-11-13.md) |
| [GTBP](GTBP.md) | GT Biopharma, Inc. | $2.00 (17 Dec) | -70.1% since 09 Oct | -65.2 pts | [2026-11-16](../scans/2026-11-16.md) |
| [GWH](GWH.md) | ESS Tech, Inc. | $0.001 (15 Dec) | -99.4% since 04 Oct | -92.6 pts | [2026-10-27](../scans/2026-10-27.md) |
| [GXAI](GXAI.md) | Gaxos.ai Inc. | $0.355 (17 Dec) | -31.3% since 04 Oct | -21.2 pts | [2026-10-04](../scans/2026-10-04.md) |
| [HCTI](HCTI.md) | Healthcare Triangle, Inc. | $0.275 (16 Dec) | -98.1% since 02 Oct | -91.1 pts | [2026-11-12](../scans/2026-11-12.md) |
| [HELE](HELE.md) | Helen Of Troy Ltd | $32.24 (17 Dec) | -13.0% since 04 Nov | -6.3 pts | [2026-11-13](../scans/2026-11-13.md) |
| [HESM](HESM.md) | Hess Midstream LP, filed by Hess Investments North Dakota LLC | $29.73 (17 Dec) | -8.2% since 12 Oct | -2.6 pts | [2026-10-30](../scans/2026-10-30.md) |
| [HHS](HHS.md) | going concern: "The Company evaluated whether any conditions or events, considered in the aggregate, raise substantial doubt about the entity’s ability to continue as a going concern within one year after the financial statements are available to be issu" | $4.41 (17 Dec) | -0.6% since 03 Dec | +4.4 pts | [2026-12-04](../scans/2026-12-04.md) |
| [HOS](HOS.md) | HORNBECK TODD M (director, PRESIDENT & CEO) bought 280,866 shares at $5.34 = $1,500,009 on 2026-11-11 | $5.49 (17 Dec) | -7.3% since 13 Nov | -2.6 pts | [2026-11-23](../scans/2026-11-23.md) |
| [HUBG](HUBG.md) | Hub Group, Inc. | $19.85 (17 Dec) | -29.5% since 06 Oct | -23.1 pts | [2026-11-18](../scans/2026-11-18.md) |
| [IBRX](IBRX.md) | ImmunityBio, Inc. | $4.07 (17 Dec) | -53.9% since 28 Oct | -46.8 pts | [2026-12-13](../scans/2026-12-13.md) |
| [ICMB](ICMB.md) | Investcorp Credit Management BDC, Inc. | $0.980 (17 Dec) | -7.5% since 12 Nov | -7.7 pts | [2026-11-13](../scans/2026-11-13.md) |
| [IMXI](IMXI.md) | International Money Express, Inc. | $4.95 (17 Dec) | -41.4% since 03 Nov | -35.1 pts | [2026-12-07](../scans/2026-12-07.md) |
| [INR](INR.md) | Infinity Natural Resources, Inc. | $10.58 (17 Dec) | -15.2% since 18 Nov | -12.1 pts | [2026-12-15](../scans/2026-12-15.md) |
| [INVE](INVE.md) | INVE Technologies, Inc. | $2.13 (17 Dec) | -23.4% since 21 Oct | -19.5 pts | [2026-11-24](../scans/2026-11-24.md) |
| [IPW](IPW.md) | iPower Inc. | $1.19 (17 Dec) | -75.3% since 16 Oct | -73.8 pts | [2026-12-01](../scans/2026-12-01.md) |
| [JBHT](JBHT.md) | Hunt J B Transport Services Inc | $214.52 (17 Dec) | -5.0% since 06 Oct | +1.3 pts | [2026-10-06](../scans/2026-10-06.md) |
| [JDZG](JDZG.md) | share consolidation [6-K](https://www.sec.gov/Archives/edgar/data/1976908/000110465926135965/tm2631592d1_ex99-1.htm) | $1.30 (17 Dec) | -9.6% since 10 Dec | -16.9 pts | [2026-12-13](../scans/2026-12-13.md) |
| [JSPR](JSPR.md) | going concern: "After evaluating the conditions described above in the aggregate, the Company has concluded that there is substantial doubt about its ability to continue as a going concern. 9 The accompanying unaudited interim condensed consolidated financial statement" | $11.63 (17 Dec) | -34.6% since 05 Oct | -28.0 pts | [2026-12-16](../scans/2026-12-16.md) |
| [KOS](KOS.md) | Kosmos Energy Ltd. | $1.51 (17 Dec) | -44.3% since 14 Oct | -42.0 pts | [2026-11-19](../scans/2026-11-19.md) |
| [KRT](KRT.md) | Yu Alan (director, Chief Executive Officer, 10% owner) bought 32,738 shares at $34.73 = $1,136,975 on 2026-12-03 | $35.86 (17 Dec) | -5.8% since 08 Dec | -3.4 pts | [2026-12-08](../scans/2026-12-08.md) |
| [KYTX](KYTX.md) | Kyverna Therapeutics, Inc., filed by HIRSCHMAN ORIN | $5.90 (17 Dec) | +0.2% since 28 Oct | +6.6 pts | [2026-12-13](../scans/2026-12-13.md) |
| [LAB](LAB.md) | Casdin Partners Master Fund, L.P. (director, 10% owner) + Casdin Eli (director, 10% owner) + Casdin Capital, LLC (director, 10% owner) + 5 more bought 3,546,393 shares at $0.5928 = $2,102,438 on 2026-11-27 | $19.95 (18 Nov) | -8.2% since 16 Nov | -2.3 pts | [2026-12-15](../scans/2026-12-15.md) |
| [LEE](LEE.md) | LEE ENTERPRISES, Inc | $7.16 (16 Dec) | +17.0% since 30 Oct | +23.5 pts | [2026-12-13](../scans/2026-12-13.md) |
| [LEO](LEO.md) | Saba Capital Management, L.P. (10% owner) bought 65,000 shares at $5.68 = $369,200 on 2026-10-23 | $5.60 (17 Dec) | -5.4% since 27 Oct | +0.6 pts | [2026-12-14](../scans/2026-12-14.md) |
| [LEU](LEU.md) | Centrus Energy Corp | $74.03 (17 Dec) | -41.7% since 15 Oct | -35.7 pts | [2026-11-12](../scans/2026-11-12.md) |
| [LFCR](LFCR.md) | Lifecore Biomedical, Inc. \de\ | $6.49 (17 Dec) | -0.5% since 28 Sep | +5.4 pts | [2026-11-24](../scans/2026-11-24.md) |
| [LFMD](LFMD.md) | Simon Roberto (director) bought 25,000 shares at $1.48 = $37,000 on 2026-12-11 | $1.68 (17 Dec) | +0.6% since 16 Dec | -4.5 pts | [2026-12-16](../scans/2026-12-16.md) |
| [LRN](LRN.md) | Stride, Inc. | $79.71 (17 Dec) | +3.8% since 10 Nov | +10.4 pts | [2026-12-13](../scans/2026-12-13.md) |
| [LSTR](LSTR.md) | Landstar System Inc | $145.13 (17 Dec) | -14.2% since 06 Oct | -7.7 pts | [2026-12-08](../scans/2026-12-08.md) |
| [LYCA](LYCA.md) | Venrock Healthcare Capital Partners III, L.P. (10% owner) + VHCP Co-Investment Holdings III, LLC (10% owner) + VHCP Management III, LLC (10% owner) + 6 more bought 2,045,440 shares at $18.41 = $37,653,863 on 2026-10-27 | $46.81 (17 Dec) | +56.0% since 23 Oct | +101.9 pts | [2026-11-12](../scans/2026-11-12.md) |
| [MAIA](MAIA.md) | MAIA Biotechnology, Inc. | $1.03 (17 Dec) | -12.7% since 07 Oct | -5.7 pts | [2026-12-13](../scans/2026-12-13.md) |
| [MDT](MDT.md) | Medtronic plc | $94.12 (17 Dec) | +7.3% since 08 Oct | +11.7 pts | [2026-12-04](../scans/2026-12-04.md) |
| [MDXG](MDXG.md) | Mimedx Group, Inc. | $3.01 (17 Dec) | -32.0% since 16 Oct | -29.1 pts | [2026-10-18](../scans/2026-10-18.md) |
| [MEDS](MEDS.md) | DataMeds AI, Inc. | $0.959 (17 Dec) | -65.1% since 20 Oct | -59.6 pts | [2026-12-15](../scans/2026-12-15.md) |
| [MFIC](MFIC.md) | MidCap Financial Investment Corp | $9.51 (17 Dec) | -7.3% since 27 Oct | -1.2 pts | [2026-11-10](../scans/2026-11-10.md) |
| [MNDO](MNDO.md) | merger agreement, going private, tender offer [6-K](https://www.sec.gov/Archives/edgar/data/1119083/000117891326005583/exhibit_2.htm) | $1.25 (17 Dec) | -0.8% since 09 Dec | +2.4 pts | [2026-12-09](../scans/2026-12-09.md) |
| [MNRO](MNRO.md) | Monro, Inc. | $6.97 (17 Dec) | -43.3% since 29 Oct | -35.7 pts | [2026-12-09](../scans/2026-12-09.md) |
| [MOBI](MOBI.md) | Ellison Douglas T (Chief Commercial Officer) bought 4,000 shares at $17.65 = $70,600 on 2026-12-09 | $17.43 (17 Dec) | +0.9% since 13 Dec | +1.0 pts | [2026-12-13](../scans/2026-12-13.md) |
| [MP](MP.md) | MP Materials Corp. / DE | $34.16 (17 Dec) | -27.1% since 05 Oct | -20.6 pts | [2026-12-01](../scans/2026-12-01.md) |
| [MSGS](MSGS.md) | Madison Square Garden Sports Corp. | $316.92 (16 Dec) | +4.6% since 10 Oct | +9.5 pts | [2026-11-10](../scans/2026-11-10.md) |
| [MTCH](MTCH.md) | Match Group, Inc. | $41.94 (17 Dec) | -1.0% since 13 Oct | +2.5 pts | [2026-11-03](../scans/2026-11-03.md) |
| [MVIS](MVIS.md) | going concern: "...when analyzed in the aggregate in accordance with Accounting Standards Codification (“ASC”) 205-40, raises substantial doubt about the Company’s ability to continue as a going concern through at least twelve months from the date the condensed consolidate" | $0.834 (17 Dec) | -38.2% since 01 Nov | -33.1 pts | [2026-12-01](../scans/2026-12-01.md) |
| [MX](MX.md) | Amoruso Cristiano (director) bought 300,000 shares at $2.46 = $739,020 on 2026-11-09 | $2.45 (17 Dec) | -8.2% since 14 Oct | -3.9 pts | [2026-12-08](../scans/2026-12-08.md) |
| [MYPS](MYPS.md) | PLAYSTUDIOS, Inc. | $5.96 (17 Dec) | +54.0% since 19 Oct | +59.0 pts | [2026-12-14](../scans/2026-12-14.md) |
| [NANO](NANO.md) | Forge Nano Holdings, Inc. | $5.54 (17 Dec) | -43.5% since 21 Oct | -47.9 pts | [2026-12-15](../scans/2026-12-15.md) |
| [NAUT](NAUT.md) | Nautilus Biotechnology, Inc. | $2.61 (17 Dec) | -9.9% since 27 Oct | -7.1 pts | [2026-11-27](../scans/2026-11-27.md) |
| [NCT](NCT.md) | Intercont (Cayman) Ltd | $6.07 (16 Dec) | +310.5% since 26 Oct | +297.2 pts | [2026-12-13](../scans/2026-12-13.md) |
| [NE](NE.md) | Noble Corp plc | $39.31 (17 Dec) | -8.4% since 12 Oct | -4.6 pts | [2026-12-10](../scans/2026-12-10.md) |
| [NEN](NEN.md) | NEW ENGLAND REALTY ASSOCIATES LIMITED PARTNERSHIP, filed by Brown Jameson Pruitt | $48.56 (17 Dec) | +2.5% since 15 Dec | +0.5 pts | [2026-12-15](../scans/2026-12-15.md) |
| [NEOV](NEOV.md) | NeoVolta Inc. | $1.51 (17 Dec) | -33.5% since 28 Sep | -27.8 pts | [2026-12-16](../scans/2026-12-16.md) |
| [NIVF](NIVF.md) | private placement, securities purchase agreement, merger agreement [6-K](https://www.sec.gov/Archives/edgar/data/1981662/000121390026112647/ea030961701ex99-1.htm) | $0.017 (17 Dec) | -100.0% since 29 Sep | -94.0 pts | [2026-12-15](../scans/2026-12-15.md) |
| [NKTX](NKTX.md) | Nkarta, Inc. | $0.994 (17 Dec) | -42.2% since 28 Oct | -36.1 pts | [2026-12-13](../scans/2026-12-13.md) |
| [NNBR](NNBR.md) | Nn Inc | $3.88 (17 Dec) | +15.3% since 26 Oct | +18.9 pts | [2026-12-16](../scans/2026-12-16.md) |
| [NNDM](NNDM.md) | Nano Dimension Ltd., filed by Murchinson Ltd. | $1.14 (17 Dec) | -13.6% since 06 Nov | -8.6 pts | [2026-11-12](../scans/2026-11-12.md) |
| [NNE](NNE.md) | Nano Nuclear Energy Inc.: SEC staff letter dated 2025-08-21 | $6.97 (17 Dec) | -55.4% since 02 Oct | -49.0 pts | [2026-11-11](../scans/2026-11-11.md) |
| [NVDA](NVDA.md) | Nvidia Corp | $133.92 (17 Dec) | -17.8% since 13 Nov | -11.2 pts | [2026-12-10](../scans/2026-12-10.md) |
| [NWCL](NWCL.md) | newcleo plc | $2.92 (17 Dec) | -38.5% since 19 Oct | -36.2 pts | [2026-12-14](../scans/2026-12-14.md) |
| [OKLO](OKLO.md) | Oklo Inc. | $20.33 (17 Dec) | -32.2% since 15 Oct | -26.4 pts | [2026-12-07](../scans/2026-12-07.md) |
| [OMEX](OMEX.md) | Odyssey Marine Exploration Inc | $12.70 (09 Dec) | live since 16 Oct | -0.0 pts | [2026-12-15](../scans/2026-12-15.md) |
| [OMH](OMH.md) | Ohmyswift Ltd | $0.597 (16 Dec) | live since 01 Dec | -75.2 pts | [2026-12-08](../scans/2026-12-08.md) |
| [OPEN](OPEN.md) | Opendoor Technologies Inc. | $1.00 (17 Dec) | -31.2% since 19 Nov | -31.4 pts | [2026-12-01](../scans/2026-12-01.md) |
| [OSTX](OSTX.md) | OS Therapies Inc: sold $7,172,429 of $12,282,478 | $0.900 (17 Dec) | -25.6% since 26 Oct | -20.9 pts | [2026-12-11](../scans/2026-12-11.md) |
| [OSUR](OSUR.md) | ORASURE TECHNOLOGIES INC, filed by Islet Management, LP | $3.63 (17 Dec) | +12.9% since 13 Dec | +12.5 pts | [2026-12-13](../scans/2026-12-13.md) |
| [OTLY](OTLY.md) | Oatly Group AB | $11.80 (17 Dec) | +70.2% since 20 Nov | +72.8 pts | [2026-12-01](../scans/2026-12-01.md) |
| [OXLC](OXLC.md) | Oxford Lane Capital Corp. | $5.22 (17 Dec) | +1.1% since 01 Dec | +3.7 pts | [2026-12-03](../scans/2026-12-03.md) |
| [PACB](PACB.md) | Pacific Biosciences Of California, Inc. | $1.44 (17 Dec) | -10.1% since 01 Dec | -4.6 pts | [2026-12-01](../scans/2026-12-01.md) |
| [PATK](PATK.md) | Patrick Industries Inc | $77.29 (17 Dec) | +20.1% since 13 Oct | +26.1 pts | [2026-12-04](../scans/2026-12-04.md) |
| [PCOR](PCOR.md) | Procore Technologies, Inc. | $72.03 (17 Dec) | +32.4% since 06 Oct | +38.6 pts | [2026-11-09](../scans/2026-11-09.md) |
| [PCRX](PCRX.md) | Pacira BioSciences, Inc. | $36.48 (18 Nov) | live since 08 Oct | +1.8 pts | [2026-12-02](../scans/2026-12-02.md) |
| [PERI](PERI.md) | merger agreement [6-K](https://www.sec.gov/Archives/edgar/data/1338940/000117891326005370/exhibit_99-1.htm) | $11.62 (17 Dec) | +3.2% since 26 Nov | +6.8 pts | [2026-12-15](../scans/2026-12-15.md) |
| [PL](PL.md) | Planet Labs PBC | $12.44 (17 Dec) | -14.4% since 15 Oct | -8.6 pts | [2026-12-16](../scans/2026-12-16.md) |
| [PMI](PMI.md) | Picard Medical, Inc. | $5.38 (17 Dec) | -24.1% since 23 Oct | -20.0 pts | [2026-11-27](../scans/2026-11-27.md) |
| [PMVP](PMVP.md) | PMV Pharmaceuticals, Inc. | $1.12 (17 Dec) | -9.7% since 13 Dec | -6.0 pts | [2026-12-13](../scans/2026-12-13.md) |
| [POLA](POLA.md) | Polar Power, Inc. | $0.232 (17 Dec) | -81.6% since 28 Sep | -75.9 pts | [2026-12-10](../scans/2026-12-10.md) |
| [PRE](PRE.md) | Yeung Danny Sheng Wu (director, Chief Executive Officer) bought 75,000 shares at $9.77 = $733,100 on 2026-11-24 | $8.52 (17 Dec) | -15.1% since 26 Nov | -16.1 pts | [2026-11-26](../scans/2026-11-26.md) |
| [PRTA](PRTA.md) | SCULLY WILLIAM P (10% owner) bought 150,000 shares at $8.15 = $1,222,045 on 2026-10-23 | $8.04 (17 Dec) | -8.7% since 27 Oct | -0.9 pts | [2026-12-14](../scans/2026-12-14.md) |
| [PZZA](PZZA.md) | PAPA JOHNS INTERNATIONAL INC, filed by Norbel Investments, S.L. | $16.11 (17 Dec) | -11.7% since 21 Oct | -8.4 pts | [2026-10-21](../scans/2026-10-21.md) |
| [RAPP](RAPP.md) | Sanchez Ramiro (director) bought 3,600 shares at $27.35 = $98,478 on 2026-10-23 | $24.75 (17 Dec) | -2.3% since 26 Oct | +3.8 pts | [2026-10-30](../scans/2026-10-30.md) |
| [RENT](RENT.md) | Nexus Capital Management LP (director, 10% owner) + Gateway Runway, LLC (director, 10% owner) + Gateway Runway Intermediate Holdings, Inc. (director, 10% owner) + 7 more bought 632,922 shares at $3.55 = $2,246,873 on 2026-10-21 | $1.11 (17 Dec) | -60.6% since 26 Oct | -56.3 pts | [2026-10-26](../scans/2026-10-26.md) |
| [RFX](RFX.md) | RFX |  | no since 09 Dec |  | [2026-12-14](../scans/2026-12-14.md) |
| [RGNX](RGNX.md) | going concern: "These conditions raise substantial doubt about the Company's ability to continue as a going concern within 12 months from the date these consolidated financial statements" | $6.90 (17 Dec) | -9.4% since 06 Nov | -6.1 pts | [2026-12-15](../scans/2026-12-15.md) |
| [RIG](RIG.md) | Transocean Ltd. | $4.72 (17 Dec) | -15.7% since 12 Oct | -11.0 pts | [2026-12-14](../scans/2026-12-14.md) |
| [RKLB](RKLB.md) | Rocket Lab Corp | $57.05 (17 Dec) | +3.2% since 15 Oct | +9.1 pts | [2026-12-16](../scans/2026-12-16.md) |
| [RMIX](RMIX.md) | Suncrete, Inc. | $6.08 (17 Dec) | -12.8% since 25 Nov | -11.1 pts | [2026-12-03](../scans/2026-12-03.md) |
| [RSSS](RSSS.md) | Research Solutions, Inc. | $3.15 (17 Dec) | +0.6% since 23 Nov | +0.2 pts | [2026-12-08](../scans/2026-12-08.md) |
| [RVSB](RVSB.md) | RIVERVIEW BANCORP INC, filed by Nierenberg Investment Management Company, LLC | $6.10 (17 Dec) | -0.2% since 10 Dec | -0.5 pts | [2026-12-10](../scans/2026-12-10.md) |
| [RWT](RWT.md) | Redwood Trust Inc | $2.33 (17 Dec) | -25.2% since 03 Nov | -8.1 pts | [2026-12-16](../scans/2026-12-16.md) |
| [SANA](SANA.md) | Sana Biotechnology, Inc. | $2.25 (17 Dec) | -14.6% since 28 Oct | -8.7 pts | [2026-12-13](../scans/2026-12-13.md) |
| [SANG](SANG.md) | private placement, merger agreement, going private, tender offer [6-K](https://www.sec.gov/Archives/edgar/data/1753368/000110465926125490/tm2629409d1_ex99-1.htm) | $4.95 (17 Dec) | +3.8% since 13 Nov | +8.8 pts | [2026-12-12](../scans/2026-12-12.md) |
| [SBGSY](SBGSY.md) | SBGSY | $48.92 (17 Dec) | -15.9% since 06 Oct | -8.4 pts | [2026-11-22](../scans/2026-11-22.md) |
| [SDRL](SDRL.md) | SEADRILL Ltd, filed by Elliott Investment Management L.P. | $41.77 (17 Dec) | -11.1% since 12 Oct | -8.6 pts | [2026-12-10](../scans/2026-12-10.md) |
| [SEI](SEI.md) | Brock Amanda M (director, Co-Chief Executive Officer) bought 5,000 shares at $53.78 = $268,900 on 2026-11-20 | $67.00 (17 Dec) | +9.9% since 16 Nov | +11.5 pts | [2026-12-14](../scans/2026-12-14.md) |
| [SEV](SEV.md) | Aptera Motors Corp | $1.36 (17 Dec) | -12.3% since 13 Oct | -7.8 pts | [2026-12-16](../scans/2026-12-16.md) |
| [SEVN](SEVN.md) | Jordan Matthew P. (director) bought 10,000 shares at $6.56 = $65,600 on 2026-10-30 | $6.68 (17 Dec) | -3.5% since 04 Nov | +3.0 pts | [2026-12-16](../scans/2026-12-16.md) |
| [SGMT](SGMT.md) | Sagimet Biosciences Inc. | $10.74 (17 Dec) | +7.0% since 13 Dec | +6.8 pts | [2026-12-13](../scans/2026-12-13.md) |
| [SGRY](SGRY.md) | Surgery Partners, Inc. | $26.03 (17 Dec) | +12.0% since 26 Oct | +17.5 pts | [2026-12-08](../scans/2026-12-08.md) |
| [SMR](SMR.md) | NUSCALE POWER Corp | $2.81 (17 Dec) | -54.3% since 15 Oct | -48.7 pts | [2026-11-11](../scans/2026-11-11.md) |
| [SNTI](SNTI.md) | Senti Biosciences Holdings, Inc. | $1.34 (17 Dec) | live since 04 Oct | +7.0 pts | [2026-12-02](../scans/2026-12-02.md) |
| [SRZN](SRZN.md) | Surrozen, Inc./DE | $33.04 (17 Dec) | +2.2% since 16 Nov | +6.9 pts | [2026-11-27](../scans/2026-11-27.md) |
| [SSTI](SSTI.md) | Soundthinking, Inc. | $8.24 (18 Nov) | +0.4% since 29 Sep | +6.4 pts | [2026-12-02](../scans/2026-12-02.md) |
| [STC](STC.md) | EPPINGER FREDERICK H (director, Chief Executive Officer) bought 3,000 shares at $44.45 = $133,350 on 2026-10-26 | $44.03 (17 Dec) | -0.6% since 28 Oct | +4.9 pts | [2026-12-01](../scans/2026-12-01.md) |
| [STIM](STIM.md) | going concern: "Therefore, substantial doubt exists about the Company’s ability to continue as a going concern" | $1.63 (17 Dec) | -32.7% since 05 Nov | -30.4 pts | [2026-11-27](../scans/2026-11-27.md) |
| [SWBI](SWBI.md) | Smith & Wesson Brands, Inc. | $16.35 (17 Dec) | +8.3% since 21 Oct | +12.5 pts | [2026-10-29](../scans/2026-10-29.md) |
| [TACT](TACT.md) | TRANSACT TECHNOLOGIES INC, filed by Gillman Charles M | $4.54 (17 Dec) | -7.9% since 11 Nov | +0.4 pts | [2026-11-13](../scans/2026-11-13.md) |
| [TBBK](TBBK.md) | Cohn Matthew (director) bought 1,000 shares at $45.54 = $45,540 on 2026-11-03 | $45.70 (17 Dec) | -4.3% since 05 Nov | -1.0 pts | [2026-11-24](../scans/2026-11-24.md) |
| [TE](TE.md) | T1 Energy Inc. | $0.875 (17 Dec) | -41.3% since 16 Nov | -38.1 pts | [2026-12-17](../scans/2026-12-17.md) |
| [THO](THO.md) | Thor Industries Inc | $61.20 (17 Dec) | -6.5% since 14 Oct | -5.6 pts | [2026-12-16](../scans/2026-12-16.md) |
| [TKNO](TKNO.md) | Alpha Teknova, Inc. | $8.60 (17 Dec) | +47.0% since 21 Oct | +57.7 pts | [2026-10-27](../scans/2026-10-27.md) |
| [TMCR](TMCR.md) | Metals Royalty Co Inc. | $2.40 (17 Dec) | +13.2% since 23 Oct | +16.3 pts | [2026-11-27](../scans/2026-11-27.md) |
| [TMS](TMS.md) | Moore Evan Charles (director) bought 58,208 shares at $4.41 = $256,406 on 2026-11-24 | $3.32 (17 Dec) | -16.6% since 26 Nov | -15.8 pts | [2026-12-11](../scans/2026-12-11.md) |
| [TNON](TNON.md) | Tenon Medical, Inc. | $1.10 (17 Dec) | -61.9% since 13 Oct | -57.3 pts | [2026-12-10](../scans/2026-12-10.md) |
| [TONX](TONX.md) | TON Strategy Co, filed by Stotz Manuel | $2.07 (17 Dec) | -38.2% since 28 Oct | -30.5 pts | [2026-10-28](../scans/2026-10-28.md) |
| [TRIP](TRIP.md) | TripAdvisor, Inc. | $7.17 (17 Dec) | -0.7% since 18 Nov | +0.8 pts | [2026-12-01](../scans/2026-12-01.md) |
| [TROX](TROX.md) | Romano John D (director, CEO and Director) bought 75,000 shares at $1.86 = $139,320 on 2026-11-24 | $1.64 (17 Dec) | -19.1% since 26 Nov | -19.0 pts | [2026-11-26](../scans/2026-11-26.md) |
| [TRTX](TRTX.md) | SILVERSTEIN WENDY (director) bought 38,900 shares at $6.51 = $253,239 on 2026-10-30 | $6.56 (17 Dec) | -9.6% since 04 Nov | -3.2 pts | [2026-12-12](../scans/2026-12-12.md) |
| [TTMI](TTMI.md) | Ali Wajid (director) bought 10,000 shares at $90.25 = $902,460 on 2026-10-28 | $71.83 (17 Dec) | -13.4% since 01 Nov | -8.3 pts | [2026-11-20](../scans/2026-11-20.md) |
| [TTRX](TTRX.md) | Turn Therapeutics Inc. | $6.16 (17 Dec) | -38.0% since 10 Nov | -32.2 pts | [2026-11-27](../scans/2026-11-27.md) |
| [UAMY](UAMY.md) | United States Antimony Corp | $1.95 (17 Dec) | -50.6% since 05 Oct | -44.1 pts | [2026-11-20](../scans/2026-11-20.md) |
| [UEC](UEC.md) | Adnani Amir (director, President and CEO) bought 25,000 shares at $5.00 = $125,000 on 2026-12-11 | $5.40 (17 Dec) | +4.7% since 13 Dec | +3.1 pts | [2026-12-13](../scans/2026-12-13.md) |
| [UMAC](UMAC.md) | Unusual Machines, Inc. | $10.67 (17 Dec) | -45.7% since 12 Oct | -39.5 pts | [2026-12-01](../scans/2026-12-01.md) |
| [UPBD](UPBD.md) | BROWN JEFFREY J (director) bought 17,645 shares at $22.67 = $400,012 on 2026-11-02 | $32.90 (17 Dec) | +32.2% since 05 Nov | +37.4 pts | [2026-11-20](../scans/2026-11-20.md) |
| [UVV](UVV.md) | Diel Steven S. (See Remarks) bought 10,000 shares at $33.06 = $330,622 on 2026-11-30 | $34.01 (17 Dec) | -6.2% since 03 Dec | -2.0 pts | [2026-12-03](../scans/2026-12-03.md) |
| [VAL](VAL.md) | Valaris Ltd | $78.14 (01 Dec) | live since 12 Oct | +2.8 pts | [2026-12-10](../scans/2026-12-10.md) |
| [VERU](VERU.md) | going concern: "...stating that our losses from operations and required additional funding to finance our operations raise substantial doubt about our ability to continue as a going concern for a period of one year after the date the financial statements are issued" | $1.56 (17 Dec) | -16.1% since 10 Dec | -14.6 pts | [2026-12-10](../scans/2026-12-10.md) |
| [VHUB](VHUB.md) | VenHub Global, Inc. | $0.150 (17 Dec) | -68.8% since 04 Oct | -59.3 pts | [2026-12-01](../scans/2026-12-01.md) |
| [VISN](VISN.md) | Watts Claudius E. IV (director) bought 200,000 shares at $4.16 = $831,060 on 2026-11-09 | $4.26 (17 Dec) | +0.3% since 13 Nov | +7.4 pts | [2026-11-26](../scans/2026-11-26.md) |
| [VIVK](VIVK.md) | going concern: "These factors raise substantial doubt regarding the Company’s ability to continue as a going concern" | $0.680 (17 Dec) | -50.4% since 01 Dec | -44.9 pts | [2026-12-08](../scans/2026-12-08.md) |
| [VLN](VLN.md) | Valens Semiconductor Ltd., filed by Value Base Ltd. | $1.20 (17 Dec) | -10.2% since 25 Nov | -10.3 pts | [2026-11-25](../scans/2026-11-25.md) |
| [VPG](VPG.md) | Vishay Precision Group, Inc. | $51.94 (17 Dec) | +16.8% since 26 Nov | +14.5 pts | [2026-11-27](../scans/2026-11-27.md) |
| [VRA](VRA.md) | Vera Bradley, Inc., filed by ROYCE & ASSOCIATES LP | $5.83 (17 Dec) | -4.8% since 22 Oct | -0.3 pts | [2026-10-22](../scans/2026-10-22.md) |
| [VREX](VREX.md) | Varex Imaging Corp | $18.40 (17 Dec) | -0.1% since 22 Oct | +4.1 pts | [2026-11-25](../scans/2026-11-25.md) |
| [VRT](VRT.md) | Vertiv Holdings Co | $193.75 (17 Dec) | -23.6% since 05 Oct | -16.1 pts | [2026-11-13](../scans/2026-11-13.md) |
| [WGO](WGO.md) | Winnebago Industries Inc | $23.88 (17 Dec) | +3.4% since 14 Oct | +4.6 pts | [2026-12-16](../scans/2026-12-16.md) |
| [WIX](WIX.md) | Wix.com Ltd. | $56.82 (17 Dec) | -9.6% since 23 Nov | -10.4 pts | [2026-11-24](../scans/2026-11-24.md) |
| [WORX](WORX.md) | SCWorx Corp. | $0.952 (17 Dec) | -82.8% since 05 Oct | -75.9 pts | [2026-11-27](../scans/2026-11-27.md) |
| [WTI](WTI.md) | W&t Offshore Inc | $2.65 (17 Dec) | -27.4% since 14 Oct | -24.2 pts | [2026-10-29](../scans/2026-10-29.md) |
| [XGN](XGN.md) | Exagen Inc. | $4.99 (17 Dec) | +27.9% since 18 Nov | +30.1 pts | [2026-12-16](../scans/2026-12-16.md) |
| [XRPN](XRPN.md) | Evernorth Holdings Inc. | $7.40 (17 Dec) | -56.7% since 09 Oct | -50.2 pts | [2026-12-10](../scans/2026-12-10.md) |
| [XYF](XYF.md) | X Financial | $5.23 (17 Dec) | -9.0% since 06 Nov | -4.3 pts | [2026-12-02](../scans/2026-12-02.md) |
| [ZURA](ZURA.md) | Zura Bio Ltd | $0.899 (17 Dec) | -79.3% since 28 Oct | -72.6 pts | [2026-11-09](../scans/2026-11-09.md) |
