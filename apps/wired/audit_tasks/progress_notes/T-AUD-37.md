# T-AUD-37 — OBDLab docs claim register, slice 1 (C0001-C0240)

## Readiness

- (a) Starting state matches: `git branch --show-current` = `fix/T-AUD-37`; `git status --porcelain` empty;
  `wc -l < obdlab_docs_claims.csv` = `1` (header only). HEAD `c0f20c2c`. Preconditions printed `checked`, no `MISSING`.
- (b) Test fails for the intended reason: `register.py check --lab obdlab --set docs --first C0001 --last C0240` prints
  217 `ERROR uncovered` lines and `CLAIMS FAIL 217 error(s)`; nothing else fails (no drift, no header error).
- (c) Independent decisive value: the candidates file holds 240 rows in C0001-C0240, 23 with `auto`, so 217 to
  cover (Python count over `obdlab_docs_candidates.csv`), equal to P2 `candidates 217`.
- (d) No contradiction or missing decision prevents the work.
- (e) Teach-back: append one or more OD rows per non-auto candidate C0001-C0240 to `obdlab_docs_claims.csv`, each domain
  claim linked (`same_as`) or flagged (`suspect`) against OW, then W, then the other wiki registers, then RK, per R2-R4.
  The decisive check is step 1 printing `CLAIMS OK obdlab/docs range C0001-C0240 candidates 217 covered claims <N>`.

## Assumptions worked past

- Repeats inside the docs (R3) point to the first OD claim of the same quantity and condition, and copy its
  `suspect` text, as the DTCLab example does (TD0070 -> TD0003).
- The payload-table range (PRD §Payload fields) and the bounds-table range (PRD §Physical sensor bounds) of one field
  are one quantity, `<field> valid range`: both tables cite wiki §3.1. The first statement links the OW sensor-bound
  claim; the second is an R3 repeat.
- Section numbers, list indexes, step indexes (`[1]`), gate indexes (`Gate 1`), PID numbers (`0x44`, `06`), DTC codes,
  task ids, versions (`Python ≥ 3.11`), dates and enum names that hold digits (`NARROWBAND_0_TO_1V`) are not domain
  numbers. A line that holds only such numbers gets one `NON_DOMAIN` row.
- An approximate wiki value (`≈ 1.05`) and the same number without the mark (`λ 1.05`) are the same value.
- A wiki claim whose `same_as` names another register (OW0040 -> CW0185, OW0072 -> CW0184, OW0075 -> TW0171,
  OW0055 -> CW0081) is not a root (R2), so the OD row links the root id.
- No `FIX_` row of `wiki_claims_closing.csv` closes a quantity stated in C0001-C0240 (the FIX rows are GASLab gas
  values, model years, W0933 gas-analyser ECT and W0347 GASLab trim rail), so no `differs from closing` row.
- Process: the guard refused a scratch generator under `C:/4DApp/recheck/` (not in Files to touch), and a long
  single-quoted shell command failed to parse, so the rows were appended in three `python -c` batches
  (C0001-C0069, C0070-C0133, C0134-C0240) with the `csv` module. An R3 repeat resolves to the earliest OD row with
  the same `quantity` and `condition`.

## Step 1 output (verification gate 1)

```
classes ANALYSER_SPEC=3 DIAGNOSTIC_THRESHOLD=12 INTERNAL_PARAMETER=101 LEGAL_LIMIT=1 NON_DOMAIN=110 PHYSICAL_CONSTANT=14
suspect 22
CLAIMS OK obdlab/docs range C0001-C0240 candidates 217 covered claims 241
```

## Link counts (131 domain claims, 110 NON_DOMAIN, 241 rows OD0001-OD0241)

Counted with a `python -c` pass over `obdlab_docs_claims.csv`; an OD repeat is counted by the root it reaches.

| category | claims | of which direct `same_as` |
|---|---|---|
| linked to an OW id | 36 | 22 |
| linked to another wiki register id (CW0081, CW0184, CW0185, TW0171, W0079) | 9 | 7 |
| linked to an RK id (RK0003, RK0004, RK0006, RK0023, RK0044, RK0065, RK0066) | 7 | 7 |
| flagged `suspect` | 22 | 9 roots + 13 repeats |
| unlinked, first statement | 28 | — |
| unlinked, R3 repeat of an unlinked OD claim | 29 | — |

## Suspect rows

| OD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| OD0003 | docs/PRD_OBDLab.md:23 | ObdLabDnaView field count 7 | CW0139 | 10 |
| OD0016 | docs/PRD_OBDLab.md:45 | fuel trim ingestion bound ±127 % | OW0019 | −100.0–+99.22 |
| OD0017 | docs/PRD_OBDLab.md:45 | O2FailureMode value count 4 | CW0084 | 7 |
| OD0024 | docs/PRD_OBDLab.md:63 | O2FailureMode value count 4 (= OD0017) | CW0084 | 7 |
| OD0030 | docs/PRD_OBDLab.md:78 | fuel trim ingestion bound ±127 % (= OD0016) | OW0019 | −100.0–+99.22 |
| OD0043 | docs/PRD_OBDLab.md:94 | O2FailureMode value count 4 (= OD0017) | CW0084 | 7 |
| OD0067 | docs/PRD_OBDLab.md:129 | ve_pct valid range [0.0, 200.0] % | CW0082 | 0–100 |
| OD0075 | docs/PRD_OBDLab.md:137 | intake_air_temp_c valid range [−40, 140] °C | OW0023 | −40–80 |
| OD0082 | docs/PRD_OBDLab.md:145 | ObdLabDnaView field count 7 (= OD0003) | CW0139 | 10 |
| OD0104 | docs/PRD_OBDLab.md:183 | intake_air_temp_c valid range −40.0 – 140.0 °C (= OD0075) | OW0023 | −40–80 |
| OD0117 | docs/PRD_OBDLab.md:206 | O2FailureMode value count 4 (= OD0017) | CW0084 | 7 |
| OD0119 | docs/PRD_OBDLab.md:208 | fuel trim ingestion bound ±127 % (= OD0016) | OW0019 | −100.0–+99.22 |
| OD0124 | docs/PRD_OBDLab.md:217 | O2FailureMode value count 4 (= OD0017) | CW0084 | 7 |
| OD0160 | docs/HLD_OBDLab.md:100 | Physics_Gate_4 trim lower bound -127 % | OW0038 | < −100 |
| OD0161 | docs/HLD_OBDLab.md:100 | Physics_Gate_4 trim upper bound 127 % | OW0039 | > 99.22 |
| OD0180 | docs/HLD_OBDLab.md:148 | ve_pct valid range [0.0, 200.0] % (= OD0067) | CW0082 | 0–100 |
| OD0188 | docs/HLD_OBDLab.md:164 | narrowband O2 stoich voltage band 0.41–0.50 V | OW0136 | 0.41 – 0.49 |
| OD0190 | docs/HLD_OBDLab.md:165 | narrowband O2 rich voltage band 0.51–0.90 V | OW0142 | 0.60 – 0.90 |
| OD0192 | docs/HLD_OBDLab.md:166 | narrowband O2 stuck lean threshold < 0.10 V | OW0078 | < 0.2 |
| OD0194 | docs/HLD_OBDLab.md:167 | narrowband O2 stuck rich threshold > 0.90 V | OW0079 | > 0.85 |
| OD0201 | docs/HLD_OBDLab.md:176 | O2FailureMode value count 4 (= OD0017) | CW0084 | 7 |
| OD0210 | docs/HLD_OBDLab.md:197 | WOT throttle gate for trim analytics ≥ 90 % | TW0172 | < 80 |

Reading the flags (no judgement on which side is right, per § Context): the ±127 trim rows and Physics_Gate_4 ±127
predate T-AUD-24a, which moved the bounds to −100.0/99.22 (PRD line 187 already says so). OD0188/OD0190 use a 3-zone
map where the wiki has 5 zones. CW0084 (7) and CW0139 (10) are COMLab wiki counts of the v1 taxonomy and a Stage-A
projection; the comparison is on the same named quantity, so they are flagged and left for review.

## VERIFICATION GATE

| gate | command | expected | observed | verdict |
|---|---|---|---|---|
| 1 | `register.py check --lab obdlab --set docs --first C0001 --last C0240 \| tail -3` | classes, suspect, P2 | lines above; `CLAIMS OK … candidates 217 covered claims 241`; no `ERROR` | PASS |
| 2a | claims with `cand_id > C0240` | `0` | `0` | PASS |
| 2b | `git diff --name-only fix/T-AUD-37 -- …candidates.csv labs/obdlab/docs \| wc -l` | `0` | `0` | PASS |
| 2c | `git status --porcelain` | note and RESULT only | `?? …/progress_notes/T-AUD-37.md` (RESULT written after) | PASS |
| — | previous decisive failure | 217 `ERROR uncovered` gone | no `ERROR` line | PASS |
| — | CR bytes in the claims file (R5) | `0` | `grep -c $'\r'` = `0` | PASS |

## CODE REVIEW

- Scope: one file appended (`obdlab_docs_claims.csv`, +241 lines, 0 changed). No code, test, doc, wiki or register
  change. `git diff --stat` before commit: 1 file, 241 insertions.
- Header and earlier rows untouched (file held only the header). Ids OD0001-OD0241 continuous, candidates order.
- Every `same_as` resolves (checker), every `value` number is in its line (checker), no mojibake (checker).
- Repeats: every R3 row names the first OD claim of its quantity and condition and copies its `suspect`.
- Risk noted for review: classification calls (see RESULT § Decisions) are judgement, not checker-enforced.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + readiness | 2026-12-06T23:48:15Z | 2026-12-06T23:51:52Z | 3.6 | ABSENT |
| implement + verify + commit | 2026-12-06T23:51:52Z | 2026-12-06T23:57:11Z | 5.3 | ABSENT |
| note + RESULT | 2026-12-06T23:57:11Z | 2026-12-06T23:58:08Z | 0.9 | ABSENT |

Total 9.9 min against the 25 min estimate and the 40 min stop rule.

Context percentage is not exposed to the session: `ABSENT` (count 3, cause: no context meter).
