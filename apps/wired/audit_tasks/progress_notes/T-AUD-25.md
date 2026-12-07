# T-AUD-25 Progress Note

## Readiness challenge
- (a) Starting state matches task: `agy/T-AUD-25` has `spec(T-AUD-25)` on top of `fix/T-AUD-24r`, `git status --porcelain` is clean, `check_verdicts.py --scope scope/T-AUD-25.txt` prints `VERDICTS OK scope=T-AUD-25.txt claims 8`, all preconditions exist, and `sources.csv` ends at `S041`.
- (b) Test fails for intended reason: `grep -E '^(CK0237|CK0241|CK0242|CK0243|CK0265|CK0266|CK0267|CK0285),' verdicts.csv | grep -c 'HTTP 402'` returns `8` (all 8 scope rows currently hold `UNSOURCED` outage placeholders from T-AUD-23k).
- (c) Independently derived decisive expected value compared with test: replacing all 8 outage rows with real-search verdicts and updating `sources.csv` / `sources/` yields `0` `HTTP 402` rows in step 3, `VERDICTS OK scope=T-AUD-25.txt claims 8` in step 1, and all 11 P3 scopes still passing in step 2.
- (d) No contradiction or missing decision prevents implementation: `T-AUD-25.go.txt` resolves the worktree branch (`agy/T-AUD-25`), Python path (`C:/4DApp/.venv/Scripts/python.exe`), and no-commit/no-external-write lane rules.
- (e) Teach-back: Re-verify the 8 claims in `scope/T-AUD-25.txt` via Firecrawl web research (and existing `S001`-`S041` where applicable), replacing their 8 rows in `verdicts.csv` in place and appending any new cited sources to `sources.csv` with `sources/S<NNN>.md` files. The decisive check is `check_verdicts.py --scope scope/T-AUD-25.txt` passing with `VERDICTS OK scope=T-AUD-25.txt claims 8`, all 11 P3 scopes passing, and `0` `HTTP 402` outage rows remaining.

## Assumptions worked past
- Worktree branch is `agy/T-AUD-25` (not `fix/T-AUD-25`) and no `git commit`/`git checkout` is run, per `T-AUD-25.go.txt`.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implementation | 2026-12-05T18:46:42Z | 2026-12-05T18:49:52Z | 3.2 | ABSENT |

## Verification step 1 output
```
retired 0 of 8 scope claims (retired.csv)
sources 40 primary 12
VERDICTS OK scope=T-AUD-25.txt claims 8
```

## 8-Verdict Table
| claim | value | old verdict | new verdict | source value |
|---|---|---|---|---|
| CK0237 | > 0.20 V | UNSOURCED | PARTLY | > 0.15 V sensor-corrupting offset (> 0.05 V warning; OEM max 0.01 V) |
| CK0241 | <= 10.0 % | UNSOURCED | UNSOURCED | — |
| CK0242 | <= -15.0 % | UNSOURCED | UNSOURCED | — |
| CK0243 | <= -15.0 % | UNSOURCED | UNSOURCED | — |
| CK0265 | >= 10.0 % | UNSOURCED | UNSOURCED | — |
| CK0266 | >= 5 count | UNSOURCED | CONFIRMED | — |
| CK0267 | >= 200.0 mi | UNSOURCED | CONFIRMED | — |
| CK0285 | > 0.8 % vol | UNSOURCED | UNSOURCED | — |

## Searches behind UNSOURCED verdicts
- `CK0241`, `CK0265`: `"Mode 06 test value limit margin 10% O2 sensor catalyst"`; `"Mode 06 margin 10% test limit"`; `"Mode 06 O2 sensor catalyst margin 10 percent diagnostic"`
- `CK0242`, `CK0243`: `"MAF actual vs calculated airflow volumetric efficiency percentage tolerance P0101"`; `"calculated airflow MAF volumetric efficiency 15% tolerance"`; `"MAF volumetric efficiency test 15 percent 20 percent tolerance"`
- `CK0285`: `"5 gas analyzer deceleration CO catalytic converter test DFCO"`; `"deceleration fuel cut off CO catalytic converter test"`; `"deceleration CO 0.8 percent catalytic converter"`

## Disputes
none

## VERIFICATION GATE
- Scope check (`check_verdicts.py --scope scope/T-AUD-25.txt`): `retired 0 of 8 scope claims (retired.csv)`, `sources 40 primary 12`, `VERDICTS OK scope=T-AUD-25.txt claims 8`.
- Regression check across all 11 P3 scopes (`T-GASA-17`, `T-AUD-23a`–`T-AUD-23k`): all 11 printed `VERDICTS OK` with exact expected claim counts.
- Diff & outage check: `0` `HTTP 402` rows remain; `VERDICTS_REPLACED: CK0237 CK0241 CK0242 CK0243 CK0265 CK0266 CK0267 CK0285`; `SOURCES_REMOVED: 0`.
- Status: PASS.

## CODE REVIEW
- Only `sources.csv` (2 appended rows `S042`, `S043`), `verdicts.csv` (8 scope rows replaced in place), `sources/S042.md`, `sources/S043.md`, `T-AUD-25.md`, and `RESULT_T-AUD-25.md` were written.
- Temporary `search/` directory and uncited scrapes were deleted before completion per R3.
- All quotes in `verdicts.csv` are exact ASCII substrings of their cited `sources/S<NNN>.md` files, and `TRADE` verdict (`CK0237`, `S043`) explicitly notes `TRADE source` per R5.
- Status: PASS.
