# T-AUD-303 — authoring sidecar (Windows Cowork, 2026-12-09)

Input: T-AUD-296 (accepted inline): the 203 FOUND claims of the local sweep whose best cited document is tier A-D,
split strictly into T-AUD-297..305 (23 each, the last 19), in sweep order. Tier 2.

### Verified context ###
1. Slice T-AUD-303: 23 claims — `grep -c '^T-AUD-303,' labs/gaslab/audit_tasks/wikiaudit/local_ruling/slices.csv`,
   2026-12-09.
2. `ruling.py build T-AUD-303` writes the frame and EVIDENCE file; a bare frame fails check; a fill from the sweep's
   quotes passes on 7 of 9 slices and fails on 3 non-verbatim sweep quotes; CONFIRMED on a tier-D source fails.
   Cowork, 2026-12-09 (T-AUD-296 review).
3. Tiers: `labs/gaslab/audit_tasks/wikiaudit/source_tiers/` (T-AUD-289..295).

### Rulings and the tradeoff that lost ###
- One verdict per claim resting on one named document; D or NON-PETROL allows PARTLY at most. Lost: a verdict from
  several documents at once (unverifiable by script).
- Verdicts stay in RULING files until Cowork merges them. Lost: lane rows writing verdicts.csv.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | filled sample: `OK T-AUD-303: 23 claims, CONFIRMED=0 PARTLY=23 CONTRADICTED=0 OPEN=0`, exit 0 |
| step 2 | DEFERRED | lists only the four created paths |

### Exclusivity ###
Each row writes its own RULING and EVIDENCE files; T-AUD-297..305 run one after another on the lane, each on
`audit-<ID>` stacked on the previous row's branch, the first on `audit-T-AUD-296`.

### Progress hook ###
T-AUD-303: local-FOUND ruling, 23 claims (slice 7/9); `ruling.py check` OK.

### Cold read ###
cold read 2026-12-09: arm reader (DELTA on T-AUD-300, the same R2 patch in 300..305): 0 findings, `recheck/scratch/coldread_T-AUD-300.md`.

### Correction history ###
- 2026-12-09 (before dispatch): R2 gained the different-quantity line. In T-AUD-298 (RK0013) and T-AUD-299 (RK0360)
  the implementer called CONTRADICTED where the source stated another quantity; Cowork ruled both PARTLY.
