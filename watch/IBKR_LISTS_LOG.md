# IBKR watchlist change log

Every change to the IBKR watchlists, newest first. The AVOID list (id 114) mirrors the active rows of
`ledger/avoid_register.csv` (rule 2026-10-27). Changes are made only with the trader's go-ahead and checked by reading the
list back afterwards.

## 2026-11-04: AVOID +24, CALLED +2, merger arb +1 (runs of 3 and 4 Nov)

The trader's go-ahead: "yeah make those changes" (4 Nov), for the lists in watch/digests/2026-11-03-triage.md and 2026-11-04-triage.md. Every list was read back from IBKR afterwards.

- **AVOID (114):** 138 to 162, equal to the register's 162 active rows. Added: BIAF (#14), INV, INTZ, ABTS, GMEX, CJMB, UZX, GMM, ABVC, WBX, NTCL, WCT, DRMA, LNAI, SEGG, KPTI, PRSO, OTAI (Starlink AI Acquisition, 895512157), KALA, AMIX, GPRO, SPRC, YOUL, MERC. XRPN (#15) was already on it.
- **CALLED (107):** 13 to 15: BIAF, XRPN.
- **STRAT merger arb (113):** 13 to 14: ACB (T021).

## 2026-11-02: AVOID +37, CALLED +4, Gov Filings +1 (the 1 Nov catch-up run)

The trader's go-ahead: on 2 Nov he reconnected IBKR ("Its connected") after being told the sync would follow; the list is in watch/digests/2026-11-02-triage.md. Every list was read back from IBKR afterwards.

- **AVOID (114):** 101 to 138, equal to the register's 138 active rows. Added: IPW (#10), GRRR (#11), MVIS (#12), BCTX, MGN, ENVX, GPRK, HCAI, NNOX, AMZE, OPTT, OSRH, LOTT, MIST, CDZI, LVWR, ESYN, TOPS, PPCB, SRTM, ARAI, FCHL, MASK, HUDI, RCON, ZTG, XRX, PTHS, VTEX, PARA (Parabolic Technologies, contract 938443339), CAPS (Capstone Holding, 935551478), MOBX, BCAB, OPNW, APVO, RCT (RedCloud, 758557374), NNUP. CABO (#13) was already on it.
- **CALLED (107):** 9 to 13: IPW, GRRR, MVIS, CABO.
- **Gov Filings pipeline findings (100):** 33 to 34: SEER (T019).
- Not changed: BMM stays off the AVOID list (dropped, no call); the ALL list was not touched.

## 2026-10-28: AVOID +15, CALLED +2, Gov Filings +2, merger arb +1 (from the 27 Oct filings)

The trader's go-ahead: "yeah make those changes" (28 Oct), for the list in watch/digests/2026-10-28-triage.md. Every list was read back from IBKR afterwards.

- **AVOID (114):** 86 to 101, equal to the register's 101 active rows.
  - Public calls: WORX (#8) and NIVF (#9).
  - Not takeable: CABR, IMNN, EDVA, WFF, ACTU, TELO, CHSN, XHLD, CDT, NCI (Neo-Concept on Nasdaq, not the Canadian NCI), IBO (Impact BioMedical on AMEX, not the Canadian IBO), SCKT and HYFM.
- **CALLED (107):** 7 to 9, adding WORX (#8) and NIVF (#9).
- **Gov Filings pipeline findings (100):** 31 to 33, adding NPB (T017) and ARTV (T018).
- **STRAT merger arb (tracked) (113):** 12 to 13, adding ULBI (T016). MFIC was optional and not added.

## 2026-10-27: CALLED (107) +6 public AVOID calls

The trader's go-ahead: "add them to CALLED as well" (27 Oct). Went from 1 (MTUS) to 7, read back from IBKR. Added the public AVOID calls DFNS (#2), NCT (#3), TMCR (#4), OSTX (#5), NNBR (#6) and NAUT (#7).

## 2026-10-27 (second change): AVOID (114) +12 from the 26 Oct filings

Went from 74 to 86, read back from IBKR and equal to the register's 86 active rows. Added:
- **Public AVOID calls:** NNBR (#6) and NAUT (#7).
- **Not takeable:** AQB, OBAI, PCSA, PBK, DCM (DeFi Capital Markets on AMEX, not the Canadian DCM), XPON, WHLR, SHFS, BBLG and DVLT.
- **MEDS** was already added in the first change.

## 2026-10-27: AVOID (114) rebuilt from the AVOID register

The trader's go-ahead: "Yeah clean it up but keep a log" (27 Oct). Before the change the list had 26 entries; after it, 74,
read back from IBKR and equal to the register's 74 active rows.

**Removed (4)**
- **TKNO:** the 22 Oct note reversed the AVOID ("the supply was absorbed above the deal price, so it is no longer an AVOID").
- **THRM:** an "AVOID (kill)" from 20 Oct. Reclassified as a killed long thesis, which is "dropped, no call" (rule 2026-10-27). The CEO and a director then bought $662.6k in the open market on 23 Oct.
- **CHDN:** an "AVOID (kill)" from 5 Oct (the logged strategic-alternatives 8-K was a false positive). Reclassified the same way.
- **Contract 853046979:** blank name, so it couldn't be identified. Most likely HCTI's contract from before its reverse split (inference). HCTI was re-added below under its current contract.

**Added (52)**
- **The public AVOID calls of 26 Oct:** DFNS (#2), NCT (#3), TMCR (#4), OSTX (#5).
- **HCTI:** AVOID since 5 Oct, now contract 937943818.
- **AVOIDs given in notes or triage but never put on the list:**
  - 18 Oct: AIOK.
  - 20 Oct: NWCL, AIAI, HOST, SDST (OTC only now), CABO, NVGS, FBYD, RMCF, ENHA.
  - 21 Oct: GRDX, MWYN, XTIA, CELU.
  - 22 Oct: GTBP, IMCC, VBIO, ADIL, SWBI.
  - 23 Oct: AEHL, TNON, AXG, AIRE, AMCI, PMI, JAGX, EONR, AMOD, LAB.
  - 26 Oct (not takeable): AMSS, MACI, ONFO, BURU, XXII, BOF, UFG, CTW, BGMS, ENSC, HODO, TRAW, HLSQ, BANL, YMT, MCRP, CNEY.
- **New today:** MEDS (dilution letter of intent, 26 Oct 8-K).

**Kept (22):** ELMT, TWST, CRMT, GOVX, SNTI, DYAI, GXAI, VHUB, FLD, GWHT (the old GWH, now OTC), POLA, CYAB, PUSA, TALO, SKYX, MOVE, IONQ, RXRX, GEMI, NKLR, BRUN and XRPN.
- On 27 Oct I wrongly said eight of these (IONQ, RXRX, GEMI, SKYX, MOVE, NKLR, PUSA, TALO) were not AVOIDs.
- In fact they are AVOIDs from the 12-18 Oct triage that were never added to the scoring file. The register now holds them.

## 2026-11-05

- **AVOID (114):** 162 -> 185. Added the 23 register rows dated 5 Nov: STIM, GRO, DSGN, ECOR, FTCI, CLNN, HMH, QNRX, CODX, GMHS, MCRB, PRPL, OCGN, EVAX, FISN, GRML, BIVI, SMX, DAIO, ARAY, JSPR, EHTH, ANVS. Read back: 185.
- **STRAT activist (112):** +VVR (T022). Read back: ESRT, SRTA, TCPC, XPOF, VVR.
- Approved by the trader in chat ("yeah make the IBKR changes").

## 2026-11-06

- **AVOID (114):** 185 -> 219, matching the register's active rows. Added the 34 rows dated 6 Nov: CVI, DDD, INO, LXEH, PODC, SUNS, RGNX, CCOI, BYND, PESI, SANA, AGEN, AMTX, ELTX, INMB, NTHI, PHIO, REFR, VEEE, INTS, REVB, COCH, SINT, INAB, SRFM, NEXR, NAAS, SGRX, INM, CRBU, ISPC, ADGM, SPWR, CGTX.
- Reverse splits had left four entries on dead contracts; swapped for the new ones: JSPR (941899200), CDT (941899217), TOPS (939691625), XXII (941586486). Read back: 219.
- MSGS -> MSGK: IBKR kept the same contract (206591285) and renamed it, so the ALL list needed no change.
- Approved by the trader in chat ("Add the new names").

## 2026-11-10

- **AVOID (114):** 219 -> 248, matching the register's active rows. Removed ELMT (register row reversed: T007 fired on the 9 Nov 10-Q). Added the 30 rows dated 10 Nov: TTRX, ATYR, DRK, AMRO, TNXP, NRXS, LFMD, DRVN, THRY, KDK, CRVO, XLAB, USBC, GPUS, PIII, HYPR, EXOZ, MDCX, DWTX, AGIG, SNGX, AIRS, OPTU, CVR (Chicago Rivet, AMEX, contract 754285), ALGS, MVST, HRTX, HAIN, HIHO, SLE. MERC was already on the list. Read back: 248.
- **ALL (105):** +CCAP (contract 402361687; WATCH T023). ELMT stays on ALL as a tracked name.
- **Gov Filings pipeline findings (100):** +CCAP.
- Still on AVOID and worth a clean-up later: NCI.OLD (884034770, a dead contract) and eight entries with a blank name.
- Approved by the trader in chat ("yeah make the IBKR changes").

## 2026-11-19

- **AVOID (114):** 248 -> 334, so every active row in the register is now on IBKR.
  - **Added 86:** the queued additions from 11, 13, 17 and 19 Nov, plus register names whose old contracts had gone blank after reverse splits or renames.
  - **New contracts include:** NCT (944790131), SNTI (946033401), SCNI (946033395), ARAY, AXG, SMX, YMT, UFG, MOBX, NCI and GOVX.
  - **ADIL** was renamed and resolves to AZR (939700796).
  - Read back: 334.
- **Not done:** the old dead and blank-name entries are still on the list. That includes NCI.OLD (884034770), SNTI.OLD (877300929) and about ten entries with a blank name. Removing them is a separate clean-up waiting for the trader's go-ahead.
- Approved by the trader in chat ("yes add them all to the AVOID list").

## 2026-11-24

- **AVOID (114):** 334 -> 317, read back with every entry named.
  - **Removed 33 dead contracts:** 30 blank-name entries and 3 old pre-split contracts (JAGX.OLD, CODX.OLD, ISPC.OLD). Each returned an empty price snapshot (checked against live controls). They include NCI.OLD (884034770) and SNTI.OLD (877300929).
  - **Added 13** new register names: HSCS, BOXL, TRUG, CNXU, NANO (Forge Nano), BNAI, MPLT, DCOY, TOVX, TLPH, PLUR, LHSW, NXAT.
  - **Added 3** current contracts for register names: JAGX (947830725), CODX (947830720), ISPC (947830717).
- **ALL (105):** +MNTS (839174082), +KNOP (125543001). Read back: 45.
- **STRAT activist (112):** +MNTS, +KNOP. Read back: 7.
- **Alerts:** not created yet. IBKR alerts made this way show only in IBKR Desktop, so the trader is asked whether to add an email first.
- Approved by the trader in chat ("Yes do all of those").

## 2026-11-25

- **AVOID (114):** 317 -> 325, read back with every entry named.
  - **Added 8** register names from the 25 Nov run:
    - SDEV (854519087)
    - AREC (277296974)
    - BBGI (730637242)
    - CRIS (897818830)
    - LSTA (947360900)
    - DKI (937216220, Darkiris)
    - RTB (842556639)
    - SSYS (118074725)
- **ALL (105):** +ZONE (937480667, Zone Frontier). Read back: 46.
- **STRAT activist (112):** +ZONE. Read back: 8.
- Approved by the trader in chat ("Yeah add those").

## 2026-11-26

- **AVOID (114):** 325 -> 345. Each contract was matched by name before adding.
  - **Added 20** register names from the 26 Nov run: BTCY (640317452, Biotricity, OTC), DPLS (822071750, OTC), BGL (794922628, Blue Gold), SWRD (474517697), RZAI (929295843), PWCM (900205575), DARE (712857719), UPXI (732957092), VESI (947837170), LBGJ (907000939), ATTT (828939483), TGHL (809823389), JDZG (887665375), OGEN (786920001), BFRG (608754324), CISO (689013120), RYET (774860780), IMTE (659928898), CHAI (820579948), SOAR (761715312).
- Approved by the trader in chat ("Yeah").

## 2026-12-01

- **AVOID (114):** 345 -> 411, read back and compared entry by entry: nothing lost, 66 added, every added symbol matched.
  - **Added 54** takeable register names from 27 Nov and **12** from 1 Dec: SPCE (709229198), CV (796365810), SEV (822066086), VENU (744406915), ATRA (710196235), LRMR (424537791), ELDN (463646377), ALMS (712999999), GANX (477167054), NNVC (383141417), CBUS (634517119), CING (721288785), VATE (717821722), PACB (80410754), CADL (504262800), FLNT (696183679), FTFT (918664891), PTN (806021725), MGTX (320854799), CLPT (403519527), ADCT (421686551), EQ (337030468), LEGH (345828545), LWAY (4814413), RUM (586264441), GAME (913868532), GALT (105021020), GLSI (447350216), PRPO (655918944), VRCA (801782970), TIL (670171440), COYA (605552357), IMDX (644574609), DERM (526175559), GNLX (610714371), NRXP (694151583), NMAD (635067341), NXXT (939691628), SSII (625797633), MODD (868971125), WKHS (836765044), XOS (669987628), NXPL (872439869), APMD (907006199), NCPL (719710259), HOWL (484596201), AKTX (869296580), ZSTK (916532116), NEXN (761715338), UEIC (275441), BOOM (255193461), LODE (761715322), EMPD (790897413), NRC (127838774), OPEN (460320153), RBNE (947832735), ABEO (571221112), RNA (858475815), SRZN (671338667), RPGL (927670535), LFTO (852688950), REF (905562816), MAIR (873225333), RBBN (297887494), ESE (6929), CMP (27022213).
  - NXXT now trades OTC (PINK); it stays because the symbol and company matched exactly.
  - Not added: ZONE (register row 27 Nov) was not part of the approval. The 15 untakeable 27 Nov names and 12 untakeable 1 Dec names were not added.
- **CALLED (107):** 15 -> 14. Removed IPW, GRRR, MVIS, CABO (ended 30 Nov); added SPCE, CV, OPEN. Still missing: GCTS, TE, XGN, MNTS (open public calls). Still on it: the closed calls MTUS to NIVF.
- **Clean-up not done:** blank-name and .OLD entries on AVOID.
- Approved by the trader in chat ("Yeah update IBKR").

## 2026-12-01 (second edit)

- **AVOID (114):** 411 -> 398, read back and compared entry by entry.
  - **Removed 16 dead contracts:** 14 blank-name entries plus TRUG.OLD (928521687) and CRIS.OLD (897818830). Each returned an empty snapshot twice, checked against live controls. One was NIVF's pre-split contract (937484323); two were BFRG (608754324) and CHAI (820579948), added on 26 Nov. The other eleven weren't identified.
  - **Added 3:** TRUG (950571083), CRIS (950571038) and ZONE (937480667).
  - **Not done:** current contracts for register names that are now missing, such as NIVF (949792154), BFRG and CHAI. They weren't part of the approval.
- **CALLED (107):** 14 -> 9, the open public calls only: BIAF, XRPN, GCTS, TE, XGN, MNTS, SPCE, CV, OPEN. Removed MTUS, DFNS, NCT, TMCR, OSTX, NNBR, NAUT, WORX, NIVF.
- Approved by the trader in chat ("Yeah do all of those").

## 2026-12-02 (the trader said yes in chat)
- **AVOID (114):** +OMH (918667600). MEDS (885731787) was already on it from 27 Oct. Every other instrument unchanged (checked by reading the list back).
- **CALLED (107):** +MEDS (public DOWN call #24); -MNTS (UP #19 closed on its trailing exit, 1 Dec). Now: BIAF, XRPN, GCTS, TE, XGN, SPCE, CV, OPEN, MEDS.
- Not done: OMH stays register-only (no public call), the trader's call.

## 2026-12-08 (the trader said yes in chat: "Yeah update IBKR")
- **AVOID (114):** 399 -> 405. I read the list back and compared it entry by entry: nothing was lost and 6 were added. Each contract was matched by company name before it was added.
  - **Added:**
    - LAB (949786041, Standard BioTools). It becomes TRLN from 9 Dec after the Treeline merger. Check after the rename that IBKR kept the same contract and didn't issue a new one.
    - CHRN (879876039, Chronoscale)
    - ABTC (897816277, American Bitcoin)
    - VIVK (950571088, Vivakor)
    - BNGO (756907447, Bionano)
    - FTHM (437449291, Fathom). It now trades on PINK, so it could be added after all.
  - **Not done:** ten entries now show blank names, including 809823389 (TGHL), 786920001 (OGEN) and 927670535 (RPGL). They weren't part of this approval.
- **Gov Filings (100):** 35 -> 38.
  - **Added:**
    - LOMA (294363537, the Loma Negra ADR)
    - XRN (808300520, Chiron Real Estate)
    - FPI (148163094, Farmland Partners)
- **STRAT activist (112):** 8 -> 10.
  - **Added:**
    - CLBT (511811243, Cellebrite)
    - BRSP (496997968, BrightSpire Capital)

## 2026-12-10 (the trader said yes in chat to the 9 Dec list)
- **AVOID (114):** 405 -> 441. The list was read back and compared id by id: nothing lost, 36 added, each matched to its SEC company name. Added: QNTM (722493614, NASDAQ Class B shares), WETO, GCDTF (PINK), TGE, OCG, RITR, YMAT, BYAH, SXTC, FEBO, RMSG, CHGA, SLNH (common, not SLNHP), ELVG (PINK), GP, PPBT (NASDAQ ADR), MRKR, NXTT, QTEX, FOXX, MBOT, NXL, SPTY (PINK), CVM, CTOR, COOT, ELPW, SXTP, GLOO, VEEA, ITP (944338115, AMEX), UROY (905562385), CMCT (874768797), INDP, MNRO (271929), AGXI (540051069).
- **STRAT activist (112):** +RWAY (522320753, common, not the notes); -MNTS (T026 cancelled 9 Dec). Now 10.
- **STRAT merger arb (113):** +FCFS (533620436), for the Ramsdens (RFX) deal, T031. 14 -> 15.
- **STRAT overhang (103):** +UROY (905562385), +TRMD (299078100, NASDAQ). 1 -> 3.
- **Gov Filings (100):** +TISI (602423308, NYSE). 38 -> 39.
- **Not done:** the blank-name entries already on AVOID (now 11) were outside this approval and were left as they are.

## 2026-12-13 (the trader said yes in chat to the 10 Dec list)
- **AVOID (114):** 441 -> 455. Read back id by id: the 441 kept, 14 added: ATEN (146405187), ASPN (154991941), RUBI (939696590), ALZN (782964359), VERU (805356094), TRON (640646542), GIBO (896295099, Class A), AUID (641331274), FFAI (904230892), ZCMD (930142189, Class A), CYPH (953728318), CHOW (937547354, AMEX), ELRY (951657492, common, not the warrants), CYAB (947360907).
- **Gov Filings (100):** +DEI (41235770, NYSE), T033. 39 -> 40.
- **STRAT activist (112):** +SAMG (130432566, Class A), T034; +EVF (6227275, NYSE), T035. 10 -> 12.
- **STRAT merger arb (113):** +NUS (2585797, NYSE). 15 -> 16.

## 2026-12-13 correction
- JDZG is on AVOID (114) as conid 887665375, added 26 Nov; the list shows it with a blank name since the 11 Dec consolidation. The 10 Dec triage was right and the 13 Dec "not on AVOID" note was wrong. Twelve AVOID entries now have blank names (renames, splits, OTC moves), so a by-ticker comparison overstates what is missing.

## 2026-12-13 (the trader said yes in chat to the 13 Dec list: "make the IBKR changes")
- **AVOID (114):** 455 -> 484. Read back id by id: the 455 kept, 29 added, each matched to its company name on its US listing: TPST (774815526), PBM (846773110), PLBY (470646846), YFOR (946037866), ALLR (727785549), VSA (885731811, VisionSys AI), ICCM (889294733), PAVS (896300522), MAIA (575894958), MNDR (896295092), PMVP (447372793), RANI (505405587), NCTY (656169170), MTVA (836365956), NORD (740514220, Nordicus Partners), REBN (678901863), FLUX (374555074, Flux Power), AMST (615910428), OXBR (150975079), TYGO (633093052), VS (779617987, Versus Systems, NASDAQ), CNET (732029795), MYSZ (953724809, the post-split contract, not MYSZ.OLD), OLOX (880582699), AVD (6604203, NYSE), TNYA (505405596), SES (542577742, SES AI, NYSE), MTTN (925721769, PINK), CIRC (711265189, NASDAQ).
- **STRAT activist (112):** +UTI (27051830, NYSE), T037. 12 -> 13.
- **STRAT merger arb (113):** +SUJA (880601785, NASDAQ Class A), T038. 16 -> 17.
- **Not done:** CALLED (107) +GRDX waits on the trader's answer to "public call #25?" GRDX stays on AVOID (807383439) either way.

## 2026-12-14 (the trader said yes in chat: "yeah swap them")
- **AVOID (114):** 484 -> 484, two ticker changes swapped in place and read back id by id: RYET.OLD (774860780) -> FMND (954216995, Formind Group, NASDAQ); NXTC.OLD (798492911) -> AVRX (954635697, Avere Therapeutics, NASDAQ). Nothing else changed.
- **Seen, not changed:** PCSA, OPTT, GMHS, DGNX and ZCMD now show as .OLD after today's reverse splits; each needs its new contract (asked on 14 Dec).
