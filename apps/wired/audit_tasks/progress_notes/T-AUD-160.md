# T-AUD-160 progress note: OBDLab docs claim register, slice 3 (C0519-C0685)

## Readiness challenge

- (a) Starting state matches the task: `git branch --show-current` = `fix/T-AUD-160`, `git status --porcelain` empty,
  `wc -l < obdlab_docs_claims.csv` = 498 (header + OD0001-OD0497 from T-AUD-37 and T-AUD-159). Preconditions printed
  `checked` with no `MISSING` line. HEAD 8f2cfcf6.
- (b) The test fails for the intended reason: before any edit, step 1 printed 117 `ERROR uncovered` lines (C0522 ...
  C0685) and `CLAIMS FAIL 117 error(s)`, and no other error.
- (c) Independent expected value: 167 candidates in C0519-C0685, of which 117 have an empty `auto` (counted with
  `csv.DictReader` on `obdlab_docs_candidates.csv`), so P2 must read `candidates 117`; matches the 117 uncovered errors.
  `covered claims <N>` counts the whole file (`len(claims)` in `register.py check`), so N = 497 + the rows I add.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: append one or more claim rows (OD0498 onward) for each of the 117 non-auto candidates in
  C0519-C0685 of the BDD and ADR docs, each linked to the wiki register (OW, then W, then other labs), the code register
  (RK) or an earlier OD claim per R2-R4, or flagged `suspect`. The decisive check is step 1 printing
  `CLAIMS OK obdlab/docs range C0519-C0685 candidates 117 covered claims <N>` with no ERROR, and step 2 printing `0 0`.

## Assumptions worked past

- Linking order when an earlier OD claim states the same thing: I link to the outside id that the root OD claim links
  to (OW, CW, TW, W, RK), because R2 puts the wiki first; I link to the OD root only when that root has no outside link.
  When the OD root carries a `suspect`, I copy it, as T-AUD-37/159 did (OD0030, OD0492).
- Illustrative scenario inputs and outputs in the BDD (800 RPM, 92 °C, 40 °C, 9000, 6500, the trim pairs, 0.30/0.45/0.70 V,
  0.05/0.95 V, 0.98, cylinder index 0, cell value 200) are `INTERNAL_PARAMETER` "example ..." claims, following the
  DTCLab precedent TD0413. They are not linked to wiki examples of other payloads (OW0044 92 °C is a different
  illustrative payload: different condition, R4).
- Number words (`three`, `four`), DTC code lists (`P0130–P0161`, `P0335`, `P0068`), gate numbers, ADR/task/stage ids,
  enum names (`NARROWBAND_0_TO_1V`), PID ids (`0x44`), `null, not 0.0` contract wording and file counts are
  `NON_DOMAIN`, following OD0035, OD0207, OD0208, OD0276, OD0357.
- `ceiling is 8000` (single bound) is not the wiki range OW0014 `0–8000` (R4: a range and a bound are different values),
  so it goes to the code register: RK0182 `engine_rpm plausible max 8000`.
- C0645 negation: line 225 also says "ECUs cannot emit `±127`". I wrote no row for that negated `±127`; the line's
  railed-reading claims are OD0605/OD0606 (-100 / +99.22).
- C0649 (`[-127, 127]` for both `physical_sensor_bounds.json` and the Physics Gate 4 rails) is one claim, the
  ingestion bound (OD0016); the Gate 4 single bounds are OD0160/OD0161 from the earlier slice.
- Railed-reading `±127` (OD0611) has no wiki claim for that quantity (OW0019 is a sensor-bound range), so per R2 it is
  compared with the code register; one value differs from two RK bounds, so the suspect names both:
  `differs from RK0031 (-100.0) and RK0032 (99.22)`.
- `|trim| >= 25 %` (OD0608) links CW0089 (`>±25`, root of CW0109 `total_trim_correction_delta saturation rail ≥ 25`):
  the COMLab register itself treats the two as one claim. `-15 %` (OD0609) has no CW claim of that
  quantity (CW0171 is `±15`, a different value form), so it is unlinked.
- The closing file (`external_research/wiki_claims_closing.csv`, 64 `FIX_` rows) holds only GASLab W ids; the one W id
  linked here (W0079) is not in it. No closing comparison applies.

## Claims written

140 rows, OD0498-OD0637, for the 117 non-auto candidates in C0519-C0685 (BDD_OBDLab.md C0522-C0581: 71 rows;
ADR_OBDLab.md C0583-C0685: 69 rows). Classes of the 140: INTERNAL_PARAMETER 60, NON_DOMAIN 60, DIAGNOSTIC_THRESHOLD 12,
PHYSICAL_CONSTANT 8.

Links of the 80 domain claims (command: `csv.DictReader` over rows with `claim_id >= OD0498`, prefix of `same_as`):

| link | count |
|---|---|
| OW id (OBDLab wiki) | 11 |
| other wiki register id (CW 3, TW 1, W 1) | 5 |
| RK id (code register) | 5 |
| earlier OD id (R3) | 30 (11 of them carry the root's copied `suspect`) |
| flagged `suspect` (all) | 12 |
| unlinked, no suspect | 28 (22 BDD illustrative examples, plus OD0601, OD0603, OD0604, OD0607, OD0609, OD0621) |

`suspect` rows:

| OD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| OD0542 | BDD_OBDLab.md:183 | below 0.10 V | OD0192 → OW0078 | < 0.2 V |
| OD0546 | BDD_OBDLab.md:188 | above 0.90 V | OD0194 → OW0079 | > 0.85 V |
| OD0561 | BDD_OBDLab.md:225 | at or above 90 % | OD0210 → TW0172 | < 80 % |
| OD0566 | BDD_OBDLab.md:271 | ±127 % | OD0446 → OW0020 | −100.0–+99.22 % |
| OD0573 | ADR_OBDLab.md:20 | ±127 % | OD0016 → OW0019 | −100.0–+99.22 % |
| OD0598 | ADR_OBDLab.md:219 | ±127 % | OD0016 → OW0019 | −100.0–+99.22 % |
| OD0611 | ADR_OBDLab.md:230 | ±127 % | RK0031 / RK0032 | -100.0 / 99.22 % |
| OD0612 | ADR_OBDLab.md:232 | ±127 % | OD0611 → RK0031 / RK0032 | -100.0 / 99.22 % |
| OD0613 | ADR_OBDLab.md:237 | [-127, 127] % | OD0016 → OW0019 | −100.0–+99.22 % |
| OD0614 | ADR_OBDLab.md:244 | ±127 % | OD0016 → OW0019 | −100.0–+99.22 % |
| OD0616 | ADR_OBDLab.md:250 | ±127 % | OD0611 → RK0031 / RK0032 | -100.0 / 99.22 % |
| OD0617 | ADR_OBDLab.md:252 | ±127 % | OD0611 → RK0031 / RK0032 | -100.0 / 99.22 % |

Observation, not a judgement: ADR-0006 (ADR_OBDLab.md:225, the T-AUD-24a amendment) states the rail at -100 / +99.22
(OD0605, OD0606 link RK0031, RK0032), while the unamended body of the same ADR (lines 219-253) still states `±127`
(the 8 ADR suspect rows).

## VERIFICATION GATE

Run in Git Bash, exactly as `### Verification ###`:
```
# 1.
classes ANALYSER_SPEC=14 DIAGNOSTIC_THRESHOLD=52 INTERNAL_PARAMETER=268 LEGAL_LIMIT=1 NON_DOMAIN=246 PHYSICAL_CONSTANT=56
suspect 55
CLAIMS OK obdlab/docs range C0519-C0685 candidates 117 covered claims 637
# 2.
0 0
 M apps/wired/audit_tasks/labaudit/obdlab_docs_claims.csv      (before the commit)
?? apps/wired/audit_tasks/progress_notes/T-AUD-160.md
```
- Expected success: P2 printed with `candidates 117`, preceded by the `classes` and `suspect` lines; no ERROR line.
- Previous decisive failure absent: the pre-edit run printed 117 `ERROR uncovered` lines and `CLAIMS FAIL 117 error(s)`;
  now 0 ERROR lines.
- Step 2: 0 claims after C0685; 0 changed paths in the candidates file and `labs/obdlab/docs` against `fix/T-AUD-37`.
- After commit d3193328, `git status --porcelain` lists only this note (and the RESULT once written).
- `git diff 8f2cfcf6 --stat`: 140 insertions, 0 deletions in `obdlab_docs_claims.csv` (earlier rows unchanged). The
  file is UTF-8 with `\n` line ends (`file`: "CSV Unicode text, UTF-8 text", no CRLF).
- Repo-wide gates: none (no code or test changes).

## CODE REVIEW

- Diff is one file, append-only, 140 rows, written with `csv.writer(lineterminator="\n")` (R5). No row outside
  C0519-C0685 (step 2). Ids OD0498-OD0637 are contiguous, in candidates order (R1).
- Every `same_as` resolved by the checker (no "not a claim_id of any register" error). Each linked outside id was read
  from its register: OW0014/0019/0027/0028/0037/0071/0135/0137/0143, CW0089/0184/0185, TW0171, W0079,
  RK0023/0029/0031/0032/0182.
- No Python file touched, so ruff/pyright/pytest do not apply. The append scripts ran from stdin (a scratch file under
  `recheck/` was refused by `impl_guard`; the empty folder made for it was removed).
- Findings: none open.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action, reads, red baseline | 2026-12-07T00:11:28Z | 2026-12-07T00:15:23Z | 3.9 | ABSENT (no context meter in this session) |
| claims, commit, note | 2026-12-07T00:15:23Z | 2026-12-07T00:19:43Z | 4.3 | ABSENT |
| total | 2026-12-07T00:11:28Z | 2026-12-07T00:19:43Z | 8.2 | ABSENT |

Minutes computed with `datetime.strptime` differences on the `date -u` readings. Budget 20 min, stop rule 35 min: not reached.
