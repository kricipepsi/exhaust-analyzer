# T-AUD-56 — OBDLab code ↔ wiki, slice 2 of 4: rule 26 RULE rows

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-56` (expected per lane rule), `git status --porcelain` empty, 26 RULE rows in `RK0035`-`RK0068` of `apps/wired/audit_tasks/codeaudit/crosscheck_obdlab.csv`, preconditions `checked`.
- (b) Test fails for intended reason: `crosscheck.py check` reports 77 `verdict 'RULE'` errors and 0 other errors (26 in this slice, 51 in the other slices).
- (c) Independently derived decisive expected value compared with test: 77 total RULE rows minus 26 slice rows = 51 remaining RULE rows after ruling `RK0035`-`RK0068`, matching P4 = 51 and step 2 diff count = 26 (`RK0035`..`RK0068`).
- (d) No contradiction or missing decision prevents implementation: R1-R4, P1-P5, and `crosscheck.py` are consistent and all required files exist.
- (e) Teach-back: Rule the 26 `RULE` rows (`RK0035`-`RK0068`) in `crosscheck_obdlab.csv` against the wiki registers and `wiki_claims_closing.csv` without modifying any other rows or columns. Decisive check: `crosscheck.py check` reports 51 `RULE` errors and 0 other errors, and `git diff -U0 d0d4b0f -- crosscheck_obdlab.csv` shows only the 26 `RULE` rows from `RK0035` to `RK0068` changed.

## Assumptions worked past
- Lane rule: running in git worktree `C:\4DApp\.agy\T-AUD-56` on branch `agy/T-AUD-56` instead of `fix/T-AUD-56`; no git commit/push/switch/checkout performed.

## Rulings (P2 slice: RK0035–RK0068, 26 rows)

| claim | code value | wiki claim | wiki value | verdict |
|---|---|---|---|---|
| RK0035 | 10 | OW0033 | > 10 km/h | MATCH |
| RK0036 | 400 | OW0034 | < 400 rpm | MATCH |
| RK0044 | 25.0 | — | — | INTERNAL |
| RK0046 | 14.0 | — | — | INTERNAL |
| RK0047 | 10 | OW0105 | 10 % | MATCH |
| RK0048 | 100.0 | — | — | CODE_ONLY |
| RK0049 | 28.97 | OW0115 | 28.97 g/mol | MATCH |
| RK0050 | 8.314 | OW0118 | 8.314 J/(mol·K) | MATCH |
| RK0051 | 273.15 | OW0116 | 273.15 K | MATCH |
| RK0052 | 0.65 | — | — | INTERNAL |
| RK0053 | 0.80 | — | — | INTERNAL |
| RK0054 | 0.80 | — | — | INTERNAL |
| RK0055 | 0.70 | — | — | INTERNAL |
| RK0056 | 0.82 | — | — | INTERNAL |
| RK0057 | 0.82 | — | — | INTERNAL |
| RK0058 | 50.0 | OW0069 | < 50 % | MATCH |
| RK0059 | 45.0 | — | — | CODE_ONLY |
| RK0060 | 65.0 | OW0070 | < 65 % | MATCH |
| RK0061 | 15.0 | OW0126 | > +15 % | MATCH |
| RK0062 | 90.0 | OW0071 | > 85 % | MISMATCH |
| RK0063 | 25.0 | — | — | INTERNAL |
| RK0064 | 25.0 | — | — | INTERNAL |
| RK0065 | 60.0 | — | — | CODE_ONLY |
| RK0066 | 2.0 | — | — | CODE_ONLY |
| RK0067 | 25.0 | — | — | INTERNAL |
| RK0068 | 25.0 | — | — | INTERNAL |

Verdict counts: `INTERNAL`: 12, `MATCH`: 9, `CODE_ONLY`: 4, `MISMATCH`: 1 (total 26).

## VERIFICATION GATE
- Step 1 (`crosscheck.py check`): `51` remaining `verdict 'RULE'` rows (down from `77` baseline), `0` other ERROR lines.
- Step 2 (`git diff -U0 d0d4b0f -- crosscheck_obdlab.csv`): `0` non-RULE rows changed, `26` rows changed, first `RK0035`, last `RK0068`.
- `git status --porcelain`: only `crosscheck_obdlab.csv`, `T-AUD-56.md`, and `RESULT_T-AUD-56.md` in scope.

## CODE REVIEW
- R1 obeyed: only the 26 P2 `RULE` rows (`RK0035`–`RK0068`) in `crosscheck_obdlab.csv` were modified, and only their `wiki_claim`, `wiki_value`, `verdict`, and `note` fields.
- R2 obeyed: searched OW, W, and CW/TW/NW/SW/VW in order; used root claims (`same_as` empty); checked `wiki_claims_closing.csv` (no `FIX_` status on any matched claim).
- R3 obeyed: `RK0062` ruled `MISMATCH` against `OW0071` (`> 85 %` vs `90.0%`); `RK0035`, `RK0036`, `RK0047`, `RK0049`–`RK0051`, `RK0058`, `RK0060`, `RK0061` ruled `MATCH`; `RK0044`, `RK0046`, `RK0052`–`RK0057`, `RK0063`, `RK0064`, `RK0067`, `RK0068` ruled `INTERNAL`; `RK0048`, `RK0059`, `RK0065`, `RK0066` ruled `CODE_ONLY` with two grep patterns listed.
- R4 obeyed: written via Python `csv.DictWriter` with UTF-8 encoding and `\n` line terminators.

## Time
- `implement` | `2026-12-05T23:15:15Z` | `2026-12-05T23:16:37Z` | `1.38` | `ABSENT`
