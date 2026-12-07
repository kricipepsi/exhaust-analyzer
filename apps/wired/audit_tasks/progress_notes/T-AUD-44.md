# T-AUD-44 — VINLab code vs wiki crosscheck slice 1 (VK0001-VK0060)

## Readiness challenge
- (a) Starting state matches task: `git branch --show-current` is `agy/T-AUD-44` (expected per lane rules), `git status --porcelain` is empty, `crosscheck_vinlab.csv` has 118 rows (117 `RULE`, 1 `MATCH`), and 59 `RULE` rows are in `VK0001`–`VK0060`.
- (b) Test fails for intended reason: `crosscheck.py check` reports 117 `ERROR VKxxxx: verdict 'RULE' not in ['CODE_ONLY', 'INTERNAL', 'MATCH', 'MISMATCH']` (59 in this slice, 58 in slice 2).
- (c) Independently derived decisive expected value compared with test: Ruling all 59 `RULE` rows in `VK0001`–`VK0060` leaves `117 - 59 = 58` `RULE` errors in `crosscheck.py check`, `0` non-`RULE` errors, `0` non-`RULE` rows changed in `git diff`, `59` rows changed, with first changed `VK0001` and last changed `VK0060`.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: The deliverable is `apps/wired/audit_tasks/codeaudit/crosscheck_vinlab.csv` with the 59 `RULE` rows in `VK0001`–`VK0060` ruled (`MATCH`, `MISMATCH`, `CODE_ONLY`, or `INTERNAL`) against the wiki registers and `wiki_claims_closing.csv`, leaving all other rows and fields byte-for-byte unchanged. The decisive checks are `crosscheck.py check` (reporting 58 remaining `RULE` errors and 0 other errors) and `git diff` against `8e9fe18` (showing 0 non-RULE rows changed, 59 rows changed, spanning `VK0001` to `VK0060`).

## Assumptions worked past
- Running in worktree `C:\4DApp\.agy\T-AUD-44` on branch `agy/T-AUD-44` per lane rules (`T-AUD-44.go.txt`); no git commit/push/switch/checkout performed.
- PowerShell 5.1 is the default shell; Git Bash (`C:\Program Files\Git\bin\bash.exe`) was used to run the exact `### Verification ###` commands.
- `VK0025` (Hyundai/Kia G-prefix cylinder counts `3, 4, 6, 8`) was matched to `VW0196` (`wiki/12_brand_cylinder_rules.md:93`, §12.3 Hyundai/Kia), which is mislabeled `Ford/Opel valid cylinder counts` in `vinlab_wiki_claims.csv`.
- `VK0052` and `VK0053` (Mitsubishi V6/V8 cylinder counts `6, 8`) were matched to `VW0225` (`6`, V6) with `VW0226` (`8`, V8) noted in `note`, since the wiki splits V6 and V8 into two claims.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| audit & ruling | 2026-12-07T18:49:19Z | 2026-12-07T18:51:07Z | 1.8 | ABSENT |

## Rulings (VK0001–VK0060)

Verdict counts: `MATCH`: 47, `CODE_ONLY`: 12, `MISMATCH`: 0, `INTERNAL`: 0 (total: 59).

| claim | code value | wiki claim | wiki value | verdict |
|---|---|---|---|---|
| VK0001 | 1.2 | VW0161 | 0 – 1.2 | MATCH |
| VK0002 | 3 | VW0162 | 3 | MATCH |
| VK0003 | 2.5 | VW0163 | 1.2 – 2.5 | MATCH |
| VK0004 | 4 | VW0164 | 4 | MATCH |
| VK0005 | 3.5 | VW0165 | 2.5 – 3.5 | MATCH |
| VK0006 | 6 | VW0166 | 6 | MATCH |
| VK0007 | 5.0 | VW0167 | 3.5 – 5.0 | MATCH |
| VK0008 | 8 | VW0168 | 8 | MATCH |
| VK0009 | 12 | VW0170 | 12 | MATCH |
| VK0010 | 4 | VW0185 | 4 | MATCH |
| VK0011 | 4 | | | CODE_ONLY |
| VK0012 | 4 | VW0186 | 4 | MATCH |
| VK0013 | 5 | | | CODE_ONLY |
| VK0014 | 6 | VW0187 | 6 | MATCH |
| VK0015 | 6, 7 | | | CODE_ONLY |
| VK0016 | 8 | VW0188 | 8 | MATCH |
| VK0017 | 8 | | | CODE_ONLY |
| VK0018 | 12 | VW0189 | 12 | MATCH |
| VK0020 | 2.0 | VW0192 | <= 2.0 | MATCH |
| VK0021 | 4 | | | CODE_ONLY |
| VK0022 | 4.0 | VW0193 | >= 4.0 | MATCH |
| VK0023 | 8 | | | CODE_ONLY |
| VK0024 | 6 | | | CODE_ONLY |
| VK0025 | 3, 4, 6, 8 | VW0196 | 3, 4, 6, 8 | MATCH |
| VK0026 | 3.0 | VW0197 | >= 3.0 | MATCH |
| VK0027 | 6 | | | CODE_ONLY |
| VK0028 | 4 | | | CODE_ONLY |
| VK0029 | 4 | VW0199 | 4 | MATCH |
| VK0030 | 6 | VW0200 | 6 | MATCH |
| VK0031 | 8 | VW0201 | 8 | MATCH |
| VK0032 | 3 - 8 | VW0203 | 3–8 | MATCH |
| VK0033 | 5 | VW0204 | 5 | MATCH |
| VK0034 | 6 | VW0205 | 6 | MATCH |
| VK0035 | 4 | VW0207 | 4 | MATCH |
| VK0036 | 4 | VW0209 | 4 | MATCH |
| VK0037 | 4 | VW0211 | 4 | MATCH |
| VK0038 | 6 | VW0213 | 6 | MATCH |
| VK0039 | 6 | VW0215 | 6 | MATCH |
| VK0040 | 6 | VW0217 | 6 | MATCH |
| VK0041 | 8 | VW0208 | 8 | MATCH |
| VK0042 | 8 | VW0210 | 8 | MATCH |
| VK0043 | 8 | VW0212 | 8 | MATCH |
| VK0044 | 6 | VW0214 | 6 | MATCH |
| VK0045 | 12 | VW0216 | 12 | MATCH |
| VK0046 | 12 | VW0218 | 12 | MATCH |
| VK0047 | 12 | VW0219 | 12 | MATCH |
| VK0048 | 4 | VW0221 | 4 | MATCH |
| VK0049 | 6 | VW0222 | 6 | MATCH |
| VK0050 | 4 | VW0223 | 4 | MATCH |
| VK0051 | 3, 4 | VW0224 | 3, 4 | MATCH |
| VK0052 | 6, 8 | VW0225 | 6 | MATCH |
| VK0053 | 6, 8 | VW0225 | 6 | MATCH |
| VK0054 | 4 | | | CODE_ONLY |
| VK0055 | 4 | VW0228 | 4 | MATCH |
| VK0056 | 6 | VW0229 | 6 | MATCH |
| VK0057 | 4 | VW0231 | 4 | MATCH |
| VK0058 | 3 | VW0232 | 3 | MATCH |
| VK0059 | 4 | | | CODE_ONLY |
| VK0060 | 4 | | | CODE_ONLY |

## VERIFICATION GATE
- Step 1 (`crosscheck.py check`): printed `58` (remaining `RULE` count for slice 2) then `0` (non-`RULE` errors). PASS.
- Step 2 (`git diff -U0 8e9fe18 -- crosscheck_vinlab.csv`): printed `0` (non-`RULE` rows changed), `59` (slice rows changed), `VK0001` (first changed), `VK0060` (last changed). PASS.
- `git status --porcelain`: lists `crosscheck_vinlab.csv` modified, `T-AUD-44.md` and `RESULT_T-AUD-44.md` untracked (within `### Files to touch ###`). PASS.

## CODE REVIEW
- Only `apps/wired/audit_tasks/codeaudit/crosscheck_vinlab.csv` was modified, via Python's `csv.DictWriter` with UTF-8 and `\n` line terminators (R4).
- Only the 59 `RULE` rows in `VK0001`–`VK0060` were changed, and only their `wiki_claim`, `wiki_value`, `verdict`, and `note` fields (R1).
- All 47 `MATCH` rows link to root claims in `vinlab_wiki_claims.csv` with quantity and condition in `note`; all 12 `CODE_ONLY` rows list two grep patterns in `note` (R2, R3).
- No code, wiki, register, or closing files were modified.
