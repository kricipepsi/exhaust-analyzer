# T-AUD-334 — authoring sidecar (Windows Cowork, 2026-12-09)

Input: the paper sweep `papers-sweep-20261209` (39 units, 117 LEFTOVERS claims: 24 FOUND, 93 NOT_FOUND; operator
run 2026-12-09, COMPLETED). T-AUD-333 (accepted inline) gave `ruling.py --profile papers`; its `slices` wrote the 24
FOUND claims to one slice, T-AUD-334 (24 < 30: no split). Tier 2, lane. Pattern: T-AUD-297..305.

### Verified context ###
1. Slice: `grep -c '^T-AUD-334,' labs/gaslab/audit_tasks/wikiaudit/local_ruling/slices_papers.csv` = 24, 2026-12-09.
2. Sweep tally: `cat recheck/scratch/papers/sweep/papers-sweep-20261209/*.md | grep '^status:' | sort | uniq -c`
   = 24 FOUND, 93 NOT_FOUND; every unit file ends with `END-OF-EVIDENCE`.
3. Evidence lines: 168 cite `C:/...md:<n>`; 8 (all in unit T-GASA-31_p01) cite `path:<n>`
   (`grep -h "^- P[0-9]\{4\} | path:" *.md | wc -l` in the sweep folder). R4 tells the implementer to resolve those
   through `papers_paths.txt`.
4. Every paper is tier B (`ruling.py` `use_papers`), so CONFIRMED and CONTRADICTED are allowed on any cited paper.

### Rulings and the tradeoff that lost ###
- Same verdict rules as T-AUD-297..305 (one verdict per claim on one cited document, verbatim quote checked by
  script). Lost: a fresh rule set for papers (none is needed; tier B is A-C).
- Verdicts stay in the RULING file until Cowork merges them. Lost: the lane row writing verdicts.csv.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | build, then a fill from each claim's first cited line (placeholder paths resolved per R4): `OK T-AUD-334: 24 claims, CONFIRMED=0 PARTLY=24 CONTRADICTED=0 OPEN=0`; files deleted after. Without the R4 resolution W1548/W1549 failed |
| step 2 | DEFERRED | lists only the four created paths |

### Exclusivity ###
No other implementer runs. Branch `audit-T-AUD-334` from `audit-T-AUD-327` (holds T-AUD-333).

### Progress hook ###
T-AUD-334: paper-FOUND ruling, 24 claims (one slice); `ruling.py --profile papers check` OK.

### Cold read ###
cold read 2026-12-09: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
