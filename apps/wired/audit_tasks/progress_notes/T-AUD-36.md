# T-AUD-36 — OBDLab code ↔ wiki, slice 1 of 4: rule 26 RULE rows

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-36` (expected per lane rule), `git status --porcelain` empty, 26 RULE rows in `RK0001`-`RK0034` of `apps/wired/audit_tasks/codeaudit/crosscheck_obdlab.csv`, preconditions `checked`.
- (b) Test fails for intended reason: `crosscheck.py check` reports 103 `verdict 'RULE'` errors and 0 other errors (26 in this slice, 77 in the other slices).
- (c) Independently derived decisive expected value compared with test: 103 total RULE rows minus 26 slice rows = 77 remaining RULE rows after ruling `RK0001`-`RK0034`, matching P4 = 77 and step 2 diff count = 26 (`RK0001`..`RK0034`).
- (d) No contradiction or missing decision prevents implementation: R1-R4, P1-P5, and `crosscheck.py` are consistent and all required files exist.
- (e) Teach-back: Rule the 26 `RULE` rows (`RK0001`-`RK0034`) in `crosscheck_obdlab.csv` against the wiki registers and `wiki_claims_closing.csv` without modifying any other rows or columns. Decisive check: `crosscheck.py check` reports 77 `RULE` errors and 0 other errors, and `git diff -U0 1b62377 -- crosscheck_obdlab.csv` shows only the 26 `RULE` rows from `RK0001` to `RK0034` changed.

## Assumptions worked past
- Lane rule: running in git worktree `C:\4DApp\.agy\T-AUD-36` on branch `agy/T-AUD-36` instead of `fix/T-AUD-36`; no git commit/push/switch/checkout performed.

## Rulings (P2 slice: RK0001–RK0034, 26 rows)

| claim | code value | wiki claim | wiki value | verdict |
|---|---|---|---|---|
| RK0001 | 70 | CW0184 | 70 | MATCH |
| RK0002 | 90 | — | — | CODE_ONLY |
| RK0003 | 0.287 | — | — | CODE_ONLY |
| RK0004 | 120.0 | — | — | CODE_ONLY |
| RK0005 | 273.15 | OW0116 | 273.15 | MATCH |
| RK0006 | 100.0 | — | — | CODE_ONLY |
| RK0013 | 0.40 | OW0134 | 0.10 – 0.40 | MATCH |
| RK0014 | 0.50 | OW0140 | 0.51 – 0.59 | MISMATCH |
| RK0015 | 0.10 | OW0066 | 0.1–0.9 | MATCH |
| RK0016 | 0.90 | OW0066 | 0.1–0.9 | MATCH |
| RK0017 | 1.05 | OW0135 | ≈ 1.05 | MATCH |
| RK0019 | 0.95 | OW0143 | ≈ 0.95 | MATCH |
| RK0020 | 0.7 | CW0081 | 0.7–1.3 | MATCH |
| RK0021 | 1.3 | CW0081 | 0.7–1.3 | MATCH |
| RK0023 | 0.05 | — | — | CODE_ONLY |
| RK0024 | 32.0 | OW0027 | 32 | MATCH |
| RK0025 | 5.0 / 9.0 | OW0028 | 5/9 | MATCH |
| RK0026 | 6.895 | OW0029 | 6.895 | MATCH |
| RK0027 | 3.386 | OW0030 | 3.386 | MATCH |
| RK0028 | 7.559 | OW0031 | 7.559 | MATCH |
| RK0029 | 1.05 | — | — | INTERNAL |
| RK0030 | -100.0 - 99.22 | OW0020 | −100.0–+99.22 | MATCH |
| RK0031 | -100.0 | OW0038 | < −100 | MATCH |
| RK0032 | 99.22 | OW0039 | > 99.22 | MATCH |
| RK0033 | 75 | CW0185 | 75 | MATCH |
| RK0034 | 80 | OW0035 | ≥ 80 | MATCH |

Verdict counts: `MATCH`: 19, `CODE_ONLY`: 5, `MISMATCH`: 1, `INTERNAL`: 1 (total 26).

## VERIFICATION GATE
- Step 1 (`crosscheck.py check`): `77` remaining `verdict 'RULE'` rows (down from `103` baseline), `0` other ERROR lines.
- Step 2 (`git diff -U0 1b62377 -- crosscheck_obdlab.csv`): `0` non-RULE rows changed, `26` rows changed, first `RK0001`, last `RK0034`.
- `git status --porcelain`: only `crosscheck_obdlab.csv`, `T-AUD-36.md`, and `RESULT_T-AUD-36.md` in scope.

## CODE REVIEW
- R1 obeyed: only the 26 P2 `RULE` rows (`RK0001`–`RK0034`) in `crosscheck_obdlab.csv` were modified, and only their `wiki_claim`, `wiki_value`, `verdict`, and `note` fields.
- R2 obeyed: searched OW, W, and CW/TW/NW/SW/VW in order; resolved root claims (`CW0184`, `CW0185`, `CW0081`); checked `wiki_claims_closing.csv` (no `FIX_` status on any matched claim).
- R3 obeyed: `RK0014` ruled `MISMATCH` against `OW0140` (`0.51 – 0.59` V); `RK0030`–`RK0032` ruled `MATCH` with `T-AUD-24a` suspect explanation; `RK0029` ruled `INTERNAL`; `RK0002`–`RK0004`, `RK0006`, `RK0023` ruled `CODE_ONLY` with two grep patterns listed.
- R4 obeyed: written via Python `csv.DictWriter` with UTF-8 encoding and `\n` line terminators.

## Time
- `implement` | `2026-12-05T23:09:59Z` | `2026-12-05T23:11:43Z` | `1.73` | `ABSENT`
