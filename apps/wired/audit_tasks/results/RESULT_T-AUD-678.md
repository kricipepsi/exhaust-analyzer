# Result

## Status
completed

## Summary
Read all 14 in-scope files (1863 lines) of VINLab, DNALab and SymptomLab against CHARTER S2/B2. L1 is CONFIRMED as D1. The 2.0 L displacement in L1 is the engine-map row's stated value, not a default. There are 5 defects, 4 of them reproduced by probes. All centre on how the decoder handles an unknown model year:
- D1: horizon LEGACY (MEDIUM).
- D2: `downstream_o2_present=False`, also on HIGH decodes, which hides the UI downstream O2 input (MEDIUM).
- D3: year placeholder 2000 for the upstream O2 rule (MEDIUM, UNREPRODUCED: domain value needs a source).
- D4: confidence HIGH with `model_year=None`, so wired drops the DTCLab view (MEDIUM).
- D5: wiki §10.8 "stays EURO_1" against the code's `None` (LOW).

The horizon change alone does not move the `era3_014` verdict (`NF-001` either way).

## Files changed
- `repo/audit/logic_20261213/areas/T-AUD-678.md` (new)
- `repo/audit/logic_20261213/probes/T-AUD-678/D1.py`, `D2.py`, `D4.py`, `D5.py` (new)
- `repo/apps/wired/audit_tasks/progress_notes/T-AUD-678.md` (new)
- `repo/apps/wired/audit_tasks/results/RESULT_T-AUD-678.md` (new)

## Commands executed
- First action and Preconditions (see note `## Baseline`).
- `check_area.py T-AUD-678 --list | tr -d '\r' | xargs wc -l` (14 files, 1863 lines).
- Direct `vinlab.decode` calls on `WDD1770441J098476`, and scans of 402 digit-form Mercedes VINs and year-code-`Z` VINs built from `vds_engine_map.csv` (194 HIGH decodes with `model_year=None`, all `downstream_o2_present=False`; all have a vref `o2_type` hint).
- Severity experiment `C:/4DApp/recheck/scratch/T-AUD-678/sev.py` (outside the clone; patches the decode output in-process, runs `composition.diagnose` on `era3_014`).
- Verification steps 1-3; ruff, ruff `--select S`, pyright on the probes.

## Validation evidence
- Step 1: `OK area T-AUD-678: 14 modules read, 5 defects (4 reproduced, 1 unreproduced)`, `exit=0`.
- Step 2: `ERROR missing module labs/dnalab/dnalab/__init__.py`, `exit=1`.
- Step 3: this row's untracked paths, plus parallel-row T-AUD-723 paths (`labs/gaslab/docs/BDD_GASLab.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-723.md`, `labs/gaslab/tests/unit/test_t_aud_723_bdd_orphans.py`), left alone.
- The previous decisive failure (no area file) is gone.
- ruff: `All checks passed!` (both runs). pyright: `0 errors, 0 warnings`.

## Criteria
| # | status | evidence |
|---|---|---|
| 1 | MET | Step 1 output above, `exit=0` |
| 2 | MET | Step 2 output above, `exit=1` |
| 3 | MET | `## Leads` rules L1 `CONFIRMED (D1)` with `file:line` (reviewer to read) |
| 4 | NOT MET as written, see note | `git diff 261c3ff7 --stat` lists 11 paths, all from parallel commits `9887a796`, `4ad34405`, `ece6a08a` (T-AUD-677) and `cd2ec4de` (T-AUD-723) on the shared branch, plus the T-AUD-723 working-tree edit. None is this row's. This row's paths are untracked, so they are not in the diff. `git status --porcelain --untracked-files=all \| grep 678` shows only the Files-to-touch paths. |

## Decisions the task did not specify
- No commit: the branch is shared and Verification step 3 refers to a "lane commit". I left the files untracked for Cowork to commit.
- D1's expected value comes from CHARTER B2 (`CHARTER.md:131`), while VINLab wiki §10.8 (`10_decode_scope_rules.md:222`) states the LEGACY default. I recorded the conflict in the summary, so the fix row has to choose between them.
- D5's probe reads the wiki sentence, so it is neutral on the fix direction. In my view the wiki is stale (`None` is safer than inventing `EURO_1`).
- Reachable year-unknown VINs were built synthetically (brand WMI + map VDS + `0` + year code `Z` + serial). The UI accepts any 17-char VIN.
- Area header SHA is `261c3ff7`, the tip at First action. The in-scope code is unchanged at the later HEAD (`git diff 261c3ff7 HEAD -- labs/vinlab labs/dnalab labs/symptomlab` is empty).

## Pre-existing changes preserved
Parallel-row T-AUD-723 files (`labs/gaslab/docs/BDD_GASLab.md` and its note/test) and the T-AUD-677 commits were not touched.

## Rollback
Delete the untracked paths listed under Files changed. No tracked file was modified.

## Remaining risks or uncertainties
- D2 and D4 verdict effects were not tried, so both stay MEDIUM. Either could be HIGH if a DTC or downstream-O2 case flips.
- D3 needs a domain source for the unknown-year sensor type.
- D4 calls a private wired function, so a rename in a fix row makes the probe error out (non-zero exit). It does not give a false REPRO.

Branch: `audit-T-AUD-fixes-20261211` (`git -C repo branch --show-current`).
`git -C repo log --oneline 261c3ff7..HEAD`: `cd2ec4de` (T-AUD-723), `ece6a08a`, `4ad34405`, `9887a796` (T-AUD-677). None of these is from this row, because this row made no commit.
