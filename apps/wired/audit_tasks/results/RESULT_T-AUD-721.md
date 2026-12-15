# Result

## Status
completed

## Summary
Aligned GASLab documentation, wiki §10, and the ontology `scope` metadata with Accepted ADR-0005/0011 and the live code for findings F-D2-22 and F-D2-27:
- **R1 (F-D2-22):** Updated `labs/gaslab/docs/GAS_VOCABULARY.md` (line 178) and `labs/gaslab/wiki/10_limited_scope_confidence.md` (§10.2, lines 50–61) so both state that DNA gates apply strictly and unconditionally at `HIGH`, `PARTIAL`, and `NONE` confidence per ADR-0005/0011 (`PARTIAL`/`NONE` do not shrink the GDI, catalyst, or EGR candidate gates; `confidence` gates only per-vehicle CoC overrides at `HIGH` and the `ranking.py` ceiling tier).
- **R2 (F-D2-27):** Updated every stale figure reported by probe `F-D2-27.py` to match the live code:
  - Scope years `1990-2020` → `1990-2010` in `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (line 10), `labs/gaslab/docs/DLD_GASLab.md` (line 267), and the parenthetical note in `labs/gaslab/docs/GAS_VOCABULARY.md` (line 27).
  - COMLab `ChemicalSignature` mirror count (`still at 32` / `mirror (32)`) → synced at **35** values (34 fault signatures + `UNCLASSIFIED`) in both `gaslab.contracts.ChemicalSignature` and `comlab.schemas.vocabulary.ChemicalSignature`, updated in `labs/gaslab/docs/PRD_GASLab.md` (line 128), `labs/gaslab/docs/HLD_GASLab.md` (line 214), and `labs/gaslab/docs/ADR_GASLab.md` (line 169).
  - PRD priority-override summary (`labs/gaslab/docs/PRD_GASLab.md`, line 88) updated to the exact sequential evaluation order in `gaslab/rule_engine.py:_definitive_match` (`L296-L439`).

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-13T22:04:56Z | 2026-12-13T22:08:11Z | 3.2 | ABSENT |

## Files changed
- `labs/gaslab/docs/GAS_VOCABULARY.md` (MODIFY: lines 27, 178)
- `labs/gaslab/wiki/10_limited_scope_confidence.md` (MODIFY: §10.2, lines 50–61; frontmatter preserved)
- `labs/gaslab/docs/PRD_GASLab.md` (MODIFY: lines 88, 128)
- `labs/gaslab/docs/HLD_GASLab.md` (MODIFY: line 214)
- `labs/gaslab/docs/DLD_GASLab.md` (MODIFY: line 267)
- `labs/gaslab/docs/ADR_GASLab.md` (MODIFY: line 169)
- `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (MODIFY: line 10 `scope:` metadata string only)
- `apps/wired/audit_tasks/progress_notes/T-AUD-721.md` (CREATE)
- `apps/wired/audit_tasks/results/RESULT_T-AUD-721.md` (CREATE)

## Commands executed
1. First action & clock: `Get-Date ...; git status --porcelain; git branch --show-current; git rev-parse --short HEAD`
2. Preconditions & baseline probes: `F-D2-22.py` and `F-D2-27.py` with `PYTHONPATH=C:/4DApp/.agy/T-AUD-721/labs/gaslab`
3. Code verification: `Select-String` on `labs/gaslab/gaslab/*.py`, `labs/comlab/comlab/**/*.py`, and Python inspection of `gaslab.contracts.ChemicalSignature` (35) and `comlab.schemas.vocabulary.ChemicalSignature` (35)
4. Baseline pytest: `(cd labs/gaslab && pytest -p no:cacheprovider -q)`
5. Post-edit Verification steps 1–4: `F-D2-22.py`, `F-D2-27.py`, `labs/gaslab` pytest, `git diff HEAD --stat`, `git status --porcelain`
6. End clock & duration calculation in Python

## Validation evidence
- **Step 1 (`F-D2-22.py`):**
  ```text
  GDI car  HIGH -> GDI_HPFP_INTERNAL_SEAL_LEAK | PARTIAL -> GDI_HPFP_INTERNAL_SEAL_LEAK | NONE -> GDI_HPFP_INTERNAL_SEAL_LEAK
  labs/gaslab/docs/ADR_GASLab.md:120: **Decision.** DNA gates are applied **strictly and unconditionally** in `resolution.apply_differentiators`: if a candidate's gate field does not match the DNA v
  labs/gaslab/docs/GAS_VOCABULARY.md:581: 7. **Confidence does not shrink the candidate set (T-AUD-16).** The DNA gate applies strictly at every confidence. On the `process()` path `confidence` is read 

  RESULT: defect reproduces: the GDI gate ignores confidence; wiki 10 and GAS_VOCABULARY:178 still shrink scope
  ```
  Both previously failing doc grep lines (`GAS_VOCABULARY.md:178` and `wiki/10_limited_scope_confidence.md:56`) are absent.
- **Step 2 (`F-D2-27.py`):**
  ```text
  GasLabPayload fields: 15
  RESULT: PARTLY: payload width fixed (15 in code and docs); the 1990-2020 scope, the mirror-at-32 note and the PRD priority table remain
  ```
  All 7 previously matched stale doc/ontology lines are absent.
- **Step 3 (`labs/gaslab` pytest):**
  `314 passed, 1 skipped, 4 deselected in 11.97s`
- **Step 4 (`git diff HEAD --stat` & `git status --porcelain`):**
  `7 files changed, 13 insertions(+), 13 deletions(-)` — only the 7 target files plus the progress note and this RESULT file.

## Criteria
| # | Status | Evidence |
|---|---|---|
| 1 | MET | Verification steps 1–2 show the after-state: `F-D2-22.py` no longer matches `GAS_VOCABULARY.md:178` or `wiki/10_limited_scope_confidence.md:56`, and `F-D2-27.py` prints zero stale figure lines (only `GasLabPayload fields: 15`). |
| 2 | MET | `git diff HEAD --stat` lists only `labs/gaslab/docs/{ADR,DLD,GAS_VOCABULARY,HLD,PRD}*.md`, `labs/gaslab/wiki/10_limited_scope_confidence.md`, and `labs/gaslab/gaslab/data/gas_lab_ontology.yaml` (line 10 `scope:` metadata only; see Decisions below). |
| 3 | MET | `labs/gaslab` pytest: `314 passed, 1 skipped, 4 deselected in 11.97s` (0 failed, 0 errors). |
| 4 | MET | `git diff HEAD --stat` and `git status --porcelain` contain only paths named in `### Files to touch ###` (plus the progress note and RESULT file). |

## Decisions the task did not specify
1. **`labs/gaslab/gaslab/data/gas_lab_ontology.yaml` line 10:** R2 explicitly requires updating `scope years (ontology line 10, DLD)` and probe `F-D2-27.py` flags line 10 (`scope: "Petrol 1990-2020 / 5-gas / warm-only"`), while `### Files to touch ###` and Criterion 2 describe it as a header comment line. Because `ontology_loader.py:57` only checks key presence (`"scope"`) and no code or test reads the string value, line 10 was updated in place to `"Petrol 1990-2010 / 5-gas / warm-only"` with no other line in the YAML touched.
2. **`labs/gaslab/docs/GAS_VOCABULARY.md` line 27:** Probe `F-D2-27.py` also matched line 27 because its parenthetical still said `The ontology scope string still reads "Petrol 1990-2020"`. Updated that parenthetical so it accurately reflects the updated ontology `scope` string (`"Petrol 1990-2010 / 5-gas / warm-only"`).
3. **`labs/gaslab/docs/ADR_GASLab.md` line 169:** Kept ADR-0007's historical consequence intact and appended the resolved sync status (`35` values in both `gaslab` and `comlab`) following the in-place status-note precedent already used in `ADR_GASLab.md` (`T-AUD-16`, `T-GASA-6`) and R2's explicit requirement.

## Pre-existing changes preserved
None (`git status --porcelain` was clean at start).

## Rollback
Cowork promotes from worktree `C:/4DApp/.agy/T-AUD-721` (branch `agy/T-AUD-721`, base `e03bc7b6`); revert with `git restore -- labs/gaslab/docs/ labs/gaslab/wiki/10_limited_scope_confidence.md labs/gaslab/gaslab/data/gas_lab_ontology.yaml` and remove the created note/RESULT files.

## Remaining risks or uncertainties
- Both probes (`audit/recheck_20261213/probes_D2/F-D2-22.py` and `F-D2-27.py`) are Cowork's read-only probes (out of scope to edit): `F-D2-22.py` still runs the legacy probe assertion `test_d2g_confidence_shrinks_scope_per_vocab_invariant_7` and prints its hardcoded failure `RESULT:` string, and `F-D2-27.py` prints a static `RESULT: PARTLY:` string regardless of grep hits. Cowork should refresh or retire those probe summary strings when resyncing the claim registers.
