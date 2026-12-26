# Result

## Status
completed

## Summary
The two-point delta engine, its router and aggregator wiring and the `second_operating_point` request frame are deleted, with the tests
about them. The comlab-code register and the facts are resynced. No v7 case count moved.
**One process fault: commit `4e4b354d` also holds three files of T-AUD-1331** (see Remaining risks).
Time: implement, 2026-12-26T23:26:35Z to 2026-12-26T23:38:52Z, 12.3 min, context ABSENT (not shown).

## Files changed
- Deleted: `labs/comlab/comlab/analytics/delta_engine.py`.
- Edited: `fault_atlas_router.py`, `lab_pipeline_aggregator.py`, `schemas/ingestion.py`.
- Deleted tests, 49 in total, all in `labs/comlab/tests`:
  - whole files (46): `unit/test_delta_engine.py` (30), `e2e/test_delta_router_wiring.py` (4), `test_t_aud_774_d4.py` (2), `test_t_aud_774_d6.py` (2),
    `unit/test_t_aud_774_d2_delta_no_gas.py` (2), `unit/test_t_aud_774_d3_vsum_absent_channel.py` (4), `unit/test_t_aud_898_trim_band_fast_idle.py` (2);
  - single tests (3): `test_l5_render_clamped` (`unit/test_t_aud_364_router_ceiling.py`); `test_second_operating_point_promotes_delta_matched_family` and
    `test_without_second_frame_path_is_single_point` (`unit/test_t_aud_756_bdd_orphans.py`).
- Edited tests that keep their subject: `unit/test_abstain_emit.py` (4 tests), `unit/test_abstain_family_margin.py` and
  `apps/wired/tests/test_abstain_margin_002.py` lost `enable_delta_v2=False`; `unit/test_trim_bounds_j1979.py::test_ingestion_accepts_j1979_per_trim_limits`
  lost the three assertions on the deleted frame.
- Registers: `candidates_comlab.csv`, `claims_comlab.csv` (36 claims dropped, 18 re-keyed), `crosscheck_comlab.csv` (28 rows dropped), `RULINGS.csv`
  (12 dropped, 13 added), `FACTS.csv`, `FACT_MEMBERS.csv`. No `labaudit` register named a dropped claim.

## Commands executed
The six Verification steps before and after; `resync_register.py --apply --drop-gone`; `facts.py build`; `check_code_claims.py --group comlab`; ruff;
pyright; `isolation.py`; v7 in `C:/4DApp/recheck/t1317/{base,after}`.

## Validation evidence
| step | base | after |
|---|---|---|
| comlab | 1682 passed, 5 skipped | 1633 passed, 5 skipped (-49) |
| wired | 405 passed | 405 passed |
| ui | 214 passed | 214 passed |
| v7 | 125/270 | 125/270 |
| v7, isolated copies of `d5daf2e5` and `4e4b354d` | 125/270 | 125/270 |
| register sweep | 2 failed, 47 passed (rest register, T-AUD-1304 in progress) | 49 passed |

The base runs used the shared tree, which held T-AUD-1304's uncommitted work.

## Criteria
| # | verdict | evidence |
|---|---|---|
| 1 | MET | the grep prints only the comment `apps/ui/app.py:574` (out of scope) |
| 2 | MET | no failed or error; 1682 - 49 = 1633; wired and ui lost no test |
| 3 | MET | 125/270 before and after |
| 4 | MET | `49 passed`; `CLAIMS OK group=comlab candidates 697 covered claims 747` |
| 5 | NOT MET | `git diff $BASE --stat` also lists files of T-AUD-1304, T-AUD-1331 and Cowork, which commit to the same branch. In this row's own commits, only the three T-AUD-1331 files are outside scope |

## Decisions the task did not specify
- One aggregator docstring sentence named the delta engine as the source of SINGLE_POINT. It is corrected, because the deletion made it false.
- 11 rulings re-anchored to surviving members: CK0024 to CK0035, CK0016 to W0292, CK0015 to CW0424, CK0002 to CW0429, CK0006 to CW0432, CK0007 to CW0434,
  CK0004 to CW0435, CK0008 to CW0436, CK0009 to CW0437, CK0011 to CW0441, CK0014 to CW0448. CK0218 dropped: no surviving member.
- **Please check:** CW0431 and W0287 are new ruling rows. Their facts had PARTLY from the `verdicts.csv` rows of CK0003 and CK0018, not from a ruling. I copied that
  verdict and source value, because the sweep refuses an `OPEN` fact. No surviving claim changed status.
- `same_as` CK0024 on CK0035 cleared, in this register itself (R3 names other registers only).
- Verification step 1 names a path git does not know; I restored `labs/comlab/registry/docs/case_library.html` (soft finding in the blocker record).

## Pre-existing changes preserved
T-AUD-1304 and T-AUD-1331 files were not edited. At the end `git status` shows T-AUD-1304's note and blocker record, untracked.

## Rollback
`git revert 0b4c1d98`, then `git revert --no-commit 4e4b354d`, and restore the three T-AUD-1331 files before the commit. A plain revert of `4e4b354d` deletes them.

## Remaining risks or uncertainties
- **Commit `4e4b354d` holds `progress_notes/T-AUD-1331.md`, its `.blocker.json` and `results/RESULT_T-AUD-1331.md`.** That row staged them in the shared index just before
  my commit, which had no pathspec. Their content is intact. I did not rewrite the commit, because other sessions were committing to the branch.
- Text that still names the deleted engine, outside this row's scope: `schemas/vocabulary.py:241` (comment), `config/proposals/entries.yaml` (COMLab-DELTA entries),
  `docs/COMLab_{BDD,HLD,LLD,PRD}.md`, ADR-0009, wiki 11, `floorplan/`.
- `SINGLE_POINT` in `DegradationLit` and `DegradationMode` now has no producer.
- Old audit probes that import the engine (`audit/logic_20261213/probes/T-AUD-774`, `audit/scratch/C1`, others) were not run and can no longer import it.
- `ruff --select S` and `audit/tools/baseline.sh`: NOT RUN.

## Branch and log
```
audit-T-AUD-fixes-20261211
78724a06 Ledger: T-AUD-1331 accepted (Opus APPROVE, v7 pin 125 per correction 1); T-AUD-1346 registered; 1332 takes the docstring
d7390842 T-AUD-1331 correction 1 (v7 pin 125); T-AUD-1345 registered
0b4c1d98 chore(T-AUD-1317): resync the comlab-code register and facts after the delta engine deletion
a1954643 chore(T-AUD-1304): rest-code register resync (21 moved)
547154be docs(T-AUD-1331): partial RESULT (v7 125, P2 pins 128); note the shared-index mix-up
4e4b354d refactor(T-AUD-1317): delete COMLab's two-point delta engine and its second operating-point frame
a36045e9 fix(T-AUD-1304): one engine-state decision, a no-start complaint reaches COMLab as a no-start however the form was filled
75d31076 T-AUD-1323: author (GAS G2 narrowed; after 1317); T-AUD-1302 merged into 1322
```
This row's commits: `4e4b354d`, `0b4c1d98`, and the commit that adds this file.
