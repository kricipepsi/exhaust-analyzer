# T-AUD-82 — Progress Note

## Readiness Challenge
- (a) Starting state matches task: `git status --porcelain` is clean, `apps/wired/audit_tasks/codeaudit/sourcing/G7.csv` is absent, `C:/4DApp/recheck/.firecrawl/aud82` contains `q1.json` and `q2.json`, and branch is `agy/T-AUD-82` (expected per lane rule).
- (b) Test fails for intended reason: `sourcing_check.py --sheet sourcing/G7.csv --pairs P037 P038 P044 --sources C:/4DApp/recheck/.firecrawl/aud82` cannot pass until `sourcing/G7.csv` is created with all three pairs and verified quotes/URLs.
- (c) Independently derived decisive expected value compared with test: `sourcing_check.py` prints the verdict count dict followed by `SOURCING OK sourcing/G7.csv rows 3` (pinned value P1) and exits 0.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: Produce `apps/wired/audit_tasks/codeaudit/sourcing/G7.csv` with one row per pair (P037, P038, P044) citing verbatim quotes and URLs from `C:/4DApp/recheck/.firecrawl/aud82` and converting inHg vacuum to kPa MAP per R4. Verify with `sourcing_check.py` printing P1 and `git diff` showing 0 changes to `mismatch_triage.csv` and `labs/`.

## Assumptions worked past
- Lane rule (`T-AUD-82.go.txt`): worktree branch is `agy/T-AUD-82` instead of `fix/T-AUD-82`, and no `git commit` is run; Cowork promotes and commits the run.
- P037 has no numeric inHg range for worn piston rings / low compression alone in the fetched sources; per R4, MOTOR's direction-only statement ("lower than normal" vacuum vs normal 18-22 in.-Hg = 27-40 kPa) decides `CODE` against the inverted `map_kpa < 30.0` gate.
- P038: OnAllCylinders states 8-14 inHg (54-74 kPa) for incorrect valve timing; neither code (`< 30.0` kPa) nor wiki (`45` kPa, ≈ 16.6 inHg) falls in 54-74 kPa, so verdict is `BOTH`.

## Sourcing Summary

| pair | wiki value | code value | sourced value | condition | verdict | url |
|---|---|---|---|---|---|---|
| P037 | 35 kPa | < 30.0 kPa | > 40 (low vacuum) kPa | steady at idle, low compression / worn rings | CODE | https://www.motor.com/magazine-summary/mastering-the-basics-reading-a-vacuum-gauge/ |
| P038 | 45 kPa | < 30.0 kPa | 54-74 kPa | idle, steady low reading, incorrect valve timing | BOTH | https://www.onallcylinders.com/2015/05/08/quick-tech-how-to-read-a-vacuum-gauge-to-pinpoint-engine-problems/ |
| P044 | ≈ 30 – 40 kPa | 30-50 kPa | 27-40 kPa | warm idle, healthy engine at sea level | CODE | https://www.motor.com/magazine-summary/mastering-the-basics-reading-a-vacuum-gauge/ |

- **P037 (`CODE`)**: MOTOR states low compression causes steady lower-than-normal vacuum at idle (normal 18-22 in.-Hg = 27-40 kPa, so low vacuum means MAP > 40 kPa), which directly contradicts the code gate `map_kpa < 30.0` (high vacuum > 21.1 inHg) while supporting the wiki's higher-MAP direction.
- **P038 (`BOTH`)**: OnAllCylinders states incorrect valve timing produces 8-14 inHg (54-74 kPa at sea level via 101.3 − 3.386 × inHg), which supports neither the inverted code gate (`< 30.0` kPa) nor the wiki example (`45` kPa ≈ 16.6 inHg, outside 54-74 kPa).
- **P044 (`CODE`)**: MOTOR states normal idle manifold vacuum is 18-22 in.-Hg (27-40 kPa at sea level), which supports the wiki range (`≈ 30 – 40` kPa) and rejects the code's `30-50` kPa upper bound (50 kPa ≈ 15.1 inHg).

## VERIFICATION GATE
- Step 1 (`sourcing_check.py --sheet sourcing/G7.csv --pairs P037 P038 P044 --sources C:/4DApp/recheck/.firecrawl/aud82`): `{'CODE': 2, 'BOTH': 1}` followed by `SOURCING OK sourcing/G7.csv rows 3` (P1, exit 0).
- Step 2 (`git diff --name-only -- apps/wired/audit_tasks/codeaudit/mismatch_triage.csv labs` and `git status --porcelain`): `0` modified lines in `mismatch_triage.csv` and `labs/`; `git status --porcelain` lists only the three deliverable files.

## CODE REVIEW
- Checked `apps/wired/audit_tasks/codeaudit/sourcing/G7.csv` against R1-R5: UTF-8 with `\n` line endings, header matches `sourcing_check.py` `FIELDS`, all quotes verbatim ≤ 300 chars, all URLs match `URL:` lines in `q2.json`, conversions use `101.3 - 3.386 * inHg`, and only top-tier sources (MOTOR, OnAllCylinders) were cited.
- No code, wiki, or triage CSV files were modified.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| sourcing + verification | 2026-12-06T16:54:06Z | 2026-12-06T16:55:21Z | 1.2 | ABSENT |

