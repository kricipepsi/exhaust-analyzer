# T-AUD-58 — authoring sidecar (Windows Cowork, 2026-12-06)

Input: ledger row T-AUD-58, slice 4 of 4 of the OBDLab code ↔ wiki sheet (strict split, operator 2026-12-05). Tier 2:
no survey, `Plan: NONE`. Spec cut by `recheck/scratch/aud30/gen_obd_slice.py` from the accepted T-AUD-33 file (R3
with all review lessons: same quantity AND condition for MATCH, fault/PID-name search for CODE_ONLY, absolute vs
signed bounds; the run-specific R5 dropped).

### Verified context ###
1. **Draft** (commit `1b62377`): `$PY -I crosscheck.py draft --code claims_rest.csv --wiki $ALL --closing
   C:/4DApp/external_research/wiki_claims_closing.csv --prefix labs/obdlab/ --out crosscheck_obdlab.csv` printed
   P1; byte-identical to the 2026-12-05 scratch draft `recheck/scratch/aud30/obd_draft.csv`.
2. **Starting sheet** at `6c40c0e`: 25 RULE rows left; this slice holds 25 (P2), P4 after it.
3. **Slices:** RK0001-RK0034 (26), RK0035-RK0068 (26), RK0069-RK0181 (26), RK0182-RK0208 (25).

### Rulings and the tradeoff that lost ###
- **Four slices of ~26** (strict split, operator 2026-12-05). Lost: one 103-row row (T-AUD-33 measured 27 rows in
  ~6 min; one session could finish it).
- **Review runs the MATCH sample** (every MATCH by quantity AND condition) and the missed-claim detector. Lost:
  reading every row.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | scratch edit: the 25 slice RULE rows set to `CODE_ONLY` + note → 0, `0`, P6 |
| step 2 | SIMULATED | same edit: `0`, `25`, `RK0182`, `RK0208`; restored with `git checkout --` |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-58: rule 25 OBDLab code-vs-wiki rows (slice 4 of 4).

### Cold read ###
cold read 2026-12-06: skipped, plan-gated (tier 2, spec cut from an accepted row, no contradiction grep hit).

### Correction history ###
(none)
