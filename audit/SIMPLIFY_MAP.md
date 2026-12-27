# Lab simplification saga — discovery map
_Last updated 2026-12-27 by Windows Cowork (app commit `a6564785`). Index only: gist and link, never detail.
Skill: `mapping-sprawled-investigation-findings`. Reports: `C:/4DApp/repo/audit/simplify_20261226/<lab>/` (copied from
`recheck/scratch/simp_<lab>_20261226/`, which git ignores)._

## Destination
Every edge-case row of the seven labs is closed by one root-cause removal, or ruled out with its reason. The app then
has 0 new false-healthy on v7 with all groups applied **together**, pytest is not worse, and the runtime code is smaller
than at base `8f9e66cf`.

## The workflow (recorded 2026-12-27)
1. **Census and proof per lab:** `.claude/skills/simplifying-lab-by-root-cause/SKILL.md` on one lab at a base commit.
   It collects the edge cases (open rows, audit lines, T-AUD markers) and groups them by one shared cause (classes: DEAD,
   DUPLICATE-OWNER, PATCH-BRANCH, UNKNOWN-AS-VALUE, UNSOURCED-EDGE, INDISTINGUISHABLE). It proves each group's smallest
   removal in a throwaway copy: member probes pass, 0 new false-healthy on v7, pytest not worse, net lines <= 0.
   Output: `REPORT.md` with rulings, a group table, diffs and probes.
2. **Second model on the report:** Neon high on the lane (`neon_review.md`) or Codex astra high (`astra_review.md`).
   A verdict per group: CONFIRM, NARROW (a smaller removal) or REFUTE (the group is dropped and its member rows stay
   open as ordinary rows).
3. **Register one row per surviving group:** title `Simplify <LAB> G<n> <cause>`, the verdict and the scope it
   allows. Groups with the same members in two labs are merged at authoring (see F14).
4. **Split strictly:** a large group becomes slices of one deliverable each (OBD G1: 8 slices, COM G5: 4 slices),
   then a docs row after the code rows.
5. **Implement and review:** the agy lane implements (Helium high for tiers 1-2, Neon high for tier 3), and Codex sol
   reviews (operator 2026-12-27: no Opus). Measure v7 on an exported tree of the commit (F15).
6. **Close the loop:** accept and write the ledger row. Regenerate the lab map (`python audit/tools/lab_map.py <lab>`).
   Update the group status here. Re-measure v7 after each group, because the groups were proven one at a time (Q1).
7. **Lab maps feed the next pass:** sections 10-12 of `labs/<lab>/map/MAP.md` list the new dead code, unused fields
   and markers (`audit/LAB_MAP_PIPELINE.md`).

## Established facts
| # | Fact | Value | Provenance | Status |
|---|------|-------|------------|--------|
| F1 | COMLab census / dissolved / groups / net lines (sum of single groups) | 55 / 30 / 11 / -3243 | `comlab/REPORT.md:3-4` | MEASURED |
| F2 | GASLab census / dissolved / groups / net lines | 82 / 15 / 7 / -920 | `gaslab/REPORT.md:3-4` | MEASURED |
| F3 | OBDLab census / dissolved / groups / net lines | 46 / 25 / 4 / -1167 | T-AUD-1292 → `obdlab/REPORT.md:3` | MEASURED |
| F4 | DTCLab census / dissolved / groups / net lines | 29 / 12 / 2 / -742 | `dtclab/REPORT.md:3-4` | MEASURED |
| F5 | DNALab census / dissolved / groups / net lines | 29 / 5 / 3 / -44 | T-AUD-1295 → `dnalab/REPORT.md` | MEASURED |
| F6 | SymptomLab census / dissolved / groups / net lines | 17 / 11 / 6 / -2 | T-AUD-1296 → `symptomlab/REPORT.md` | MEASURED |
| F7 | VINLab census / dissolved / groups / net lines | 36 / 11 / 6 / -44 | T-AUD-1294 → `vinlab/REPORT.md` | MEASURED |
| F8 | Runtime lines added / deleted since base (non-test, at `c6e9f677`) | comlab +51/-1604, obdlab +52/-772, gaslab +29/-344, vinlab +16/-29, apps +40/-88, dtclab 0, dnalab 0, symptomlab 0 | `git diff --shortstat 8f9e66cf..c6e9f677` (2026-12-27) | MEASURED |
| F9 | v7 suite aggregate (axis: `v7/run_suite.py` pass count of 270) | 128 (12-26) → 125 (12-27, after VIN G3 B) | `handoffs/HANDOFF_20261226_1014.md:28`, `HANDOFF_20261227_1000.md:18`, MEMORY.md B148 | MEASURED |
| F10 | v7 right family at base (axis: 293 cases, per mode; not the F9 axis) | 238 basic / 235 full | `comlab/REPORT.md:8` | MEASURED |
| F11 | New false-healthy on v7, each group alone from base | 0 in every accepted group | each REPORT group table | MEASURED |
| F12 | Groups landed (rows done) | VIN G1 1297, G2 1298, G3 1299+1331, G5 1300; SYM G1 1304+1341, G3 1305, G4 1306, G6 1307; COM G2 1314, G5 1317+1343+1344, G6 1318; GAS G1 1322, G2 1323; OBD G1 1308, 1355-1359, 1364 | ledger `PROGRESS.md`, `PROGRESS_ERA16.md` | MEASURED |
| F13 | Groups refuted or rejected (members stay open as ordinary rows) | COM G8, COM G10 (Neon); OBD G3 (report), OBD G4 (astra); SYM G2, SYM G5 (Neon); DNA G4 (report) | `comlab/neon_review.md:96,129`, `obdlab/astra_review.md:53`, `symptomlab/neon_review.md:19,62`, `dnalab/REPORT.md` | MEASURED |
| F14 | Same members in two labs, merged at authoring | GAS G4 = COM G11 (T-AUD-1272); DTC G1 ~ COM G4 (1311/1316); DNA G2 = COM G7 (1303/1319); DNA G3 = VIN G1 (1297) | `gaslab/REPORT.md` notes; ledger rows 1303, 1316, 1319 | MEASURED |
| F15 | `v7/run_suite.py` puts the clone's labs first and ignores PYTHONPATH | measure on an exported tree | MEMORY.md (T-AUD-1331, B148) | MEASURED |
| F16 | GAS order: G2 must land before G1 | both landed (T-AUD-1322, T-AUD-1323) | `gaslab/REPORT.md` "Apply G2 before G1" | RETIRED (both landed) |
| F18 | OBD G1 slice 8 (VSS, PG4, G8, DFCO) deleted | obdlab tests 504 -> 492; v7 125/270 = base | T-AUD-1359 → ledger row, `recheck/codex/T-AUD-1359_review.md` | MEASURED |
| F17 | DTC G1 members 1196, 1197 showed no wrong verdict in probes | contract defects, not verdict defects | `dtclab/REPORT.md` member probes | MEASURED |

## Open questions
| # | Question | Blocked by | Owner task | State |
|---|----------|-----------|------------|-------|
| Q1 | Do the groups, applied together, keep 0 new false-healthy on v7? (only each group alone was measured) | — | re-measure after each group lands | open |
| Q2 | Are the two OBD domain claims of `obdlab/astra_review.md` true? | operator runs prompt `external_research/69.md` | T-AUD-1350 done (prompt); ruling waits on `answers/69.answer.md` | claimed |
| Q3 | OBD G2: no lambda from a narrowband voltage | Q2 | T-AUD-1309 | open |
| Q4 | OBD G5: rear O2 codes stop blocking trims | Q2 | T-AUD-1310 | open |
| Q5 | OBD G1 docs after slice 8 | — | T-AUD-1360 | open |
| Q6 | COM G1: drop the patch branches (closes 1270, 1271, 1276, 1224). T-AUD-1313 closed no-accept: 3 new green, right family -21 on v7; blocked on Mode 06 margin source | — | T-AUD-1383, T-AUD-1384 | open |
| Q7 | COM G2: one owner of clear and Mode 06 state | — | T-AUD-1314 | open |
| Q8 | COM G3: unsourced code-row edges | — | T-AUD-1315 | open |
| Q9 | COM G4 + DTC G1: one owner of tag meaning (one row) | — | T-AUD-1316 + 1311 | open |
| Q10 | COM G7 + DNA G2: withhold assumed power-loss percentages (one row) | — | T-AUD-1319 + 1303 | open |
| Q11 | COM G9: warm-idle closed-loop gate reads the idle frame only | — | T-AUD-1320 | open |
| Q12 | COM G11 + GAS G4: one excess-air answer | Q6 (COM G11 after G1) | T-AUD-1321 + 1325 | open |
| Q13 | COM G5 slice 4: the rail gate decision | — | T-AUD-1342 | open |
| Q14 | GAS G3: no EGR or part named from idle-only gas | T-AUD-1144 contract | T-AUD-1324 | open |
| Q15 | GAS G5, G6, G7: decimal-safe sums; one cam-direction logic; dead paths out | — | T-AUD-1326, 1327, 1328 | open |
| Q16 | DTC G3: code rows that name another part | — | T-AUD-1312 | open |
| Q17 | VIN G6: no-cat override has one owner | — | T-AUD-1301 | open |
| Q18 | CT-006: retire or guard | — | T-AUD-1363 | open |
| Q19 | SF-005, SF-006, CF-005: can they win on a live state? | — | T-AUD-1365 | open |
| Q20 | DTC freeze-frame flags and Mode 06 fields: retire or wire? (lab map) | — | T-AUD-1367 | open |

**Frontier now:** Q1 (with each landing), Q2, Q6-Q11, Q13, Q15-Q20. Recommended order: Q2 first (unblocks Q3-Q4),
then Q6 (unblocks Q12), Q9, Q10, Q14, the GAS rows one at a time.

## Fog
- The members of the refuted groups (F13) still need a root cause. Their rows (1169, 1172, 1173, 1179, 1180, 1183,
  1228-1230, 1234, 1266) stay in the queue as ordinary rows. A second simplify pass after Q6-Q12 may regroup them.
- v7 labels are partly synthetic (`comlab/REPORT.md:8`), so "right family" is a cost signal, not proof. A yardstick with
  real labelled cases (`C:/ECO/ECO_NEW` leak data) is not yet defined.
- The engine for the next simplify pass: the 2026-12-26 pass ran on Opus 5.6 (lab-audit exception of 2026-12-25). The
  operator ruled on 2026-12-27 "just agy and codex", so a second pass would run on Neon high with astra consults. Not yet
  tried on a census.

## Out of scope
- Diesel, ethanol blends, CNG and LNG (operator 2026-12-08, petrol only).
- Cold start and warm-up diagnosis (operator 2026-12-12).
- Four-gas variants or optional NOx (operator 2026-12-24, strictly 5-gas).
- Detailed wideband diagnosis: goes to the ECO app scope (operator 2026-12-24; T-AUD-1088..1090 deferred).
