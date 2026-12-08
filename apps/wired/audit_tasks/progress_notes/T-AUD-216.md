# T-AUD-216 — VINLab code vs wiki crosscheck slice 2 (VK0061–VK0121)

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-216` (expected per `T-AUD-216.go.txt` over `fix/T-AUD-216`), `git status --porcelain` empty, 58 `RULE` rows in `VK0061`–`VK0121` (58 total `RULE` rows), all precondition files present.
- (b) Test fails for intended reason: `crosscheck.py check` reports 58 `ERROR` lines for `verdict 'RULE'` on the unruled slice rows.
- (c) Independently derived decisive expected value compared with test: ruling all 58 `RULE` rows in `VK0061`–`VK0121` leaves 0 `RULE` rows (117 − 117 = 0 across both slices) and prints `CROSSCHECK OK crosscheck_vinlab.csv rows 118`; baseline `crosscheck.py` reports 58 `verdict 'RULE'` errors, matching 58 unruled rows.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: The deliverable is `apps/wired/audit_tasks/codeaudit/crosscheck_vinlab.csv` with the 58 `RULE` rows (`VK0061`–`VK0121`) ruled (`MATCH`, `MISMATCH`, `CODE_ONLY`, or `INTERNAL`) against the wiki registers and `wiki_claims_closing.csv`, plus this progress note and `RESULT_T-AUD-216.md`. The decisive checks are `crosscheck.py check` passing with 0 `RULE` errors and `CROSSCHECK OK crosscheck_vinlab.csv rows 118`, and `git diff` against `fix/T-AUD-44` showing only the 58 `RULE` rows from `VK0061` to `VK0121` modified.

## Assumptions worked past
- Running in git worktree `C:\4DApp\.agy\T-AUD-216` on branch `agy/T-AUD-216` instead of `fix/T-AUD-216`, and not running `git commit`, per `T-AUD-216.go.txt` lane rules.

## Rulings (P2 slice: 58 rows, VK0061–VK0121)

### Verdict counts
- `CODE_ONLY`: 32
- `MATCH`: 18
- `INTERNAL`: 7
- `MISMATCH`: 1
- Total: 58

### Rulings table
| claim | code value | wiki claim | wiki value | verdict |
|---|---|---|---|---|
| VK0061 | `1, 2, 3, 4, 5, 6, 7, 8` | - | - | CODE_ONLY |
| VK0062 | `1, 2, 3, 4, 5, 7, 9` | - | - | CODE_ONLY |
| VK0063 | `2, 3, 4, 5, 6, 7, 8, 9` | - | - | CODE_ONLY |
| VK0064 | `8, 7, 6, 5, 4, 3, 2, 10, 0, 9, 8, 7, 6, 5, 4, 3, 2` | - | - | CODE_ONLY |
| VK0066 | `0.50` | - | - | INTERNAL |
| VK0068 | `1000.0` | - | - | CODE_ONLY |
| VK0069 | `2000` | - | - | INTERNAL |
| VK0070 | `>= 1996` | - | - | CODE_ONLY |
| VK0071 | `2000` | - | - | INTERNAL |
| VK0072 | `>= 1996` | - | - | CODE_ONLY |
| VK0073 | `17` | VW0008 | `17` | MATCH |
| VK0074 | `11` | VW0041 | `11` | MATCH |
| VK0075 | `10` | - | - | CODE_ONLY |
| VK0076 | `< 0.70` | - | - | INTERNAL |
| VK0077 | `< 0.70` | - | - | INTERNAL |
| VK0079 | `3750` | - | - | INTERNAL |
| VK0080 | `1990 - 2000` | VW0094 | `1990–2000` | MATCH |
| VK0081 | `2001 - 2010` | VW0095 | `2001–2010` | MATCH |
| VK0082 | `2800` | CW0127 | `2800–5000` | MATCH |
| VK0083 | `5000` | CW0127 | `2800–5000` | MATCH |
| VK0084 | `3750` | - | - | INTERNAL |
| VK0085 | `<= 5000` | - | - | CODE_ONLY |
| VK0086 | `0.75` | - | - | CODE_ONLY |
| VK0087 | `< 7500` | - | - | CODE_ONLY |
| VK0088 | `3750` | CW0422 | `~3750` | MATCH |
| VK0089 | `0.5` | - | - | CODE_ONLY |
| VK0090 | `>= 2001` | CW0163 | `~2011` | MISMATCH |
| VK0091 | `1990` | VW0010 | `1990` | MATCH |
| VK0092 | `1991` | - | - | CODE_ONLY |
| VK0093 | `1992` | - | - | CODE_ONLY |
| VK0094 | `1993` | - | - | CODE_ONLY |
| VK0095 | `1994` | - | - | CODE_ONLY |
| VK0096 | `1995` | - | - | CODE_ONLY |
| VK0097 | `1996` | - | - | CODE_ONLY |
| VK0098 | `1997` | - | - | CODE_ONLY |
| VK0099 | `1998` | - | - | CODE_ONLY |
| VK0100 | `1999` | - | - | CODE_ONLY |
| VK0101 | `2000` | - | - | CODE_ONLY |
| VK0102 | `2001` | VW0086 | `2001` | MATCH |
| VK0103 | `2002` | - | - | CODE_ONLY |
| VK0104 | `2003` | - | - | CODE_ONLY |
| VK0105 | `2004` | - | - | CODE_ONLY |
| VK0106 | `2005` | - | - | CODE_ONLY |
| VK0107 | `2006` | - | - | CODE_ONLY |
| VK0108 | `2007` | - | - | CODE_ONLY |
| VK0109 | `2008` | - | - | CODE_ONLY |
| VK0110 | `2009` | - | - | CODE_ONLY |
| VK0111 | `2010` | - | - | CODE_ONLY |
| VK0112 | `2011` | VW0139 | `2011–2019` | MATCH |
| VK0113 | `2012` | VW0139 | `2011–2019` | MATCH |
| VK0114 | `2013` | VW0139 | `2011–2019` | MATCH |
| VK0115 | `2014` | VW0139 | `2011–2019` | MATCH |
| VK0116 | `2015` | VW0139 | `2011–2019` | MATCH |
| VK0117 | `2016` | VW0139 | `2011–2019` | MATCH |
| VK0118 | `2017` | VW0139 | `2011–2019` | MATCH |
| VK0119 | `2018` | VW0139 | `2011–2019` | MATCH |
| VK0120 | `2019` | VW0139 | `2011–2019` | MATCH |
| VK0121 | `2020` | - | - | CODE_ONLY |

## VERIFICATION GATE
- Step 1 (`crosscheck.py check`): `0` RULE errors, `0` other errors, `CROSSCHECK OK crosscheck_vinlab.csv rows 118`.
- Step 2 (`git diff -U0 fix/T-AUD-44 -- crosscheck_vinlab.csv`): `0` non-RULE rows changed, `58` rows changed, first `VK0061`, last `VK0121`.
- `git status --porcelain`: only `apps/wired/audit_tasks/codeaudit/crosscheck_vinlab.csv` (modified) and `apps/wired/audit_tasks/progress_notes/T-AUD-216.md` (untracked, plus `RESULT_T-AUD-216.md` written at finish).

## CODE REVIEW
- R1 obeyed: only the 58 `RULE` rows in `VK0061`–`VK0121` were modified, and only `wiki_claim`, `wiki_value`, `verdict`, and `note`.
- R2 obeyed: searched `vinlab_wiki_claims.csv`, `claims.csv`, and `*_wiki_claims.csv`; used root claims (`VW0008`, `VW0010`, `VW0041`, `VW0086`, `VW0094`, `VW0095`, `VW0139`, `CW0127`, `CW0163`, `CW0422`); checked `wiki_claims_closing.csv` (none of these have `FIX_` status).
- R3 obeyed: `VK0090` (`>= 2001` wideband upstream O2) ruled `MISMATCH` against `CW0163` (`~2011` HORIZON_MODERN / Euro 5–6); `INTERNAL` used only for `INTERNAL_PARAMETER` claims without a wiki claim (`VK0066`, `VK0069`, `VK0071`, `VK0076`, `VK0077`, `VK0079`, `VK0084`); `CODE_ONLY` notes record two grep patterns.
- R4 obeyed: written with Python `csv.DictWriter` using UTF-8 and `\n` line endings, header unchanged.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
implement+verify | 2026-12-07T18:53:41Z | 2026-12-07T18:55:43Z | 2.0 | ABSENT

