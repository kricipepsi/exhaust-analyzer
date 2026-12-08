# T-AUD-235 — Crosscheck mismatch recheck (IMPACT and ROUND rows)

## Readiness challenge
- (a) Starting state matches task: `git branch --show-current` prints `agy/T-AUD-235` (expected per `T-AUD-235.go.txt` in this worktree), `git status --porcelain` is empty, `grep -c 'T-AUD-235' apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` prints `0`, all preconditions print `checked`, step 1 before prints `RECHECK FAIL 15 of 15`, and step 2 before prints `GATES OK 19`.
- (b) Test fails for intended reason: `recheck_mismatch.py` fails 15 of 15 because none of the 15 rows in `crosscheck_comlab.csv`, `crosscheck_obdlab.csv`, and `crosscheck_dtclab.csv` have `"T-AUD-235"` in `note` yet, and `CW0079`, `CW0082`, `OW0023` (and `CW0437`) have updated register/wiki values not yet reflected in the crosscheck sheets.
- (c) Independently derived decisive expected value compared with test: `recheck_mismatch.py` requires each of the 15 IDs to have `code_value` equal to `claims_*.csv`, `wiki_value` equal to the wiki register, `"T-AUD-235"` in `note`, `verdict` in `("MATCH", "MISMATCH")`, and `nums(cv) == nums(wv)` whenever `verdict == "MATCH"`, printing `RECHECK OK 15` (exit 0); `gates.sh` must print `GATES OK 19`.
- (d) No contradiction or missing decision prevents implementation: `claims_comlab.csv` is not in `### Files to touch ###` even though `CK0397` (`14 – 16` vs `ecu_fault.json:242` `[14,18]` + `(16,18]` leak) and `CK0440` (`≥ 1.05` vs `lean_condition.json:8` `> 1.05`) have stale code-register values; this is a soft `SCOPE` finding recorded in `T-AUD-235.blocker.json` and worked past without editing `claims_comlab.csv`.
- (e) Teach-back: Re-value `CW0437` in `comlab_wiki_claims.csv` per R1, and update all 15 rows across `crosscheck_comlab.csv`, `crosscheck_obdlab.csv`, and `crosscheck_dtclab.csv` per R2 with current register values, verdicts, and G-row rulings (plus `RESULT_T-AUD-235.md` per R3). The decisive checks are `recheck_mismatch.py` printing `RECHECK OK 15` and `gates.sh` printing `GATES OK 19`.

## Assumptions worked past
- **`claims_comlab.csv` not in `### Files to touch ###` (soft `SCOPE` finding in `T-AUD-235.blocker.json`):** `CK0397` (`ecu_fault.json:242`, fixed by `T-AUD-89`) and `CK0440` (`lean_condition.json:8`, fixed by `T-AUD-95`) have stale values in `claims_comlab.csv` (`14 – 16` and `≥ 1.05`). Because `claims_comlab.csv` is outside `### Files to touch ###`, it is left untouched. `CK0440` still passes `recheck_mismatch.py` as `MATCH` (`nums('≥ 1.05') == nums('> 1.05')`), while `CK0397` is kept as `MISMATCH` in `crosscheck_comlab.csv` (because `nums('14 – 16') != nums('[14, 18]')`) with `note` citing `G10 T-AUD-89 note:12-15` and noting `claims_comlab.csv` is outside write scope.
- **`CK0179` / `CK0208` (`CW0079`) and `RK0204` (`OW0023`) numeric comparison in `recheck_mismatch.py`:** `CW0079` is `−200…+198.4` vs `CK0179`/`CK0208` `-200.0 – 198.44` (`198.4 != 198.44`), and `OW0023` is `−40–140` vs `RK0204` `140.0` (`[40.0, 140.0] != [140.0]`). Because `recheck_mismatch.py` requires `nums(cv) == nums(wv)` for `MATCH`, these three rows remain `MISMATCH` in the crosscheck sheets with `note` quoting the G-row ruling and explaining the rounding / single-bound-vs-range comparison.
- **`CW0437` (`CK0009`) re-valuation:** `labs/comlab/wiki/11_two_point_delta.md:79` now states `` `≈ 0` at low idle (inside the healthy \|trim\| ≤ 5 band) `` (`T-AUD-95` note:5). Setting `CW0437` `value` in `comlab_wiki_claims.csv` to `|trim| ≤ 5` (matching `CK0009` `|trim| ≤ 5.0` in `nums()` `[5.0] == [5.0]`) allows `CK0009` to become `MATCH`.

## VERIFICATION GATE
- **Step 1 before (`recheck_mismatch.py` on all 15 IDs):** `RECHECK FAIL 15 of 15` (pinned P1).
- **Step 2 before (`gates.sh`):** `GATES OK 19` (pinned P3).
- **Step 1 after (`recheck_mismatch.py` on all 15 IDs):** `RECHECK OK 15` (exit 0; pinned P2).
- **Step 2 after (`gates.sh`):** `GATES OK 19` (exit 0; pinned P3).
- **Blocker record validation (`validate_blocker_record.py`):** `OK   apps\wired\audit_tasks\progress_notes\T-AUD-235.blocker.json` (1 record, 0 failing).

## CODE REVIEW
- Checked `apps/wired/audit_tasks/labaudit/comlab_wiki_claims.csv` (`CW0437` updated per R1 to `|trim| ≤ 5` with `; RESOLVED re-valued T-AUD-235: line now |trim| ≤ 5`), `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (11 rows), `crosscheck_obdlab.csv` (3 rows), and `crosscheck_dtclab.csv` (1 row) — all UTF-8, `\n` line endings preserved via Python `csv.DictWriter`.
- All 5 `MATCH` rows (`CK0009`, `CK0440`, `RK0087`, `RK0088`, `RK0096`) and 10 `MISMATCH` rows (`CK0179`, `CK0208`, `CK0397`, `CK0460`, `CK0537`, `CK0538`, `CK0544`, `CK0546`, `CK0547`, `RK0204`) have exact current register values, `T-AUD-235` tags, and quoted G-row rulings (`T-AUD-67`, `T-AUD-84`, `T-AUD-89`, `T-AUD-93`, `T-AUD-95`).
- No code, wiki, doc, or out-of-scope register files were modified (`git status --porcelain` shows only the 4 modified CSVs, this progress note, and `.blocker.json`, plus `RESULT_T-AUD-235.md`).

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| full session (precheck, edits, verification, closeout) | 2026-12-08T01:04:16Z | 2026-12-08T01:06:52Z | 2.6 | ABSENT |
