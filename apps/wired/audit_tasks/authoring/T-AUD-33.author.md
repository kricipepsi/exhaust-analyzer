# T-AUD-33 — authoring sidecar (Windows Cowork, 2026-12-05)

Input: ledger row T-AUD-33 (DTCLab code ↔ wiki, 27 domain RK claims). Tier 2: no survey, `Plan: NONE`. Spec cut by
`recheck/scratch/aud30/gen_lab.py` from the accepted T-AUD-52 file (R3 with both corrections, P6 full-pass line).

### Verified context ###
1. **Tool change** (commit `8605564`, Cowork): `crosscheck.py --prefix` keeps only the code claims whose file starts
   with the path; same_as chains still resolve through the whole claims file. Without `--prefix` the GASLab draft is
   byte-identical to the original tool's, and both accepted sheets (gaslab 188, comlab 1338) still print
   `CROSSCHECK OK`.
2. **Draft.** `$PY -I crosscheck.py draft --code claims_rest.csv --wiki $ALL --closing
   C:/4DApp/external_research/wiki_claims_closing.csv --prefix labs/dtclab/ --out crosscheck_dtclab.csv` printed P1.

### Rulings and the tradeoff that lost ###
- **One sheet per lab from `claims_rest.csv` via `--prefix`.** Lost: splitting `claims_rest.csv` into lab files
  (renumbers nothing but duplicates the register and its checker).
- **T-AUD-33 and T-AUD-36 before T-AUD-31** (Cowork 2026-12-05, context 25 %): small rows on the same tool. Lost:
  T-AUD-31 now (doc-set decision + survey, past the 30 % row limit).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | scratch edit: all 27 RULE rows set to `CODE_ONLY` + note → `0`, `0`, `CROSSCHECK OK crosscheck_dtclab.csv rows 27` |
| step 2 | SIMULATED | same edit: `0`, `27`, `RK0092`, `RK0129`; restored with `git checkout --` |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-33: rule 27 DTCLab code-vs-wiki rows.

### Cold read ###
cold read 2026-12-05: skipped, plan-gated (tier 2, spec cut from an accepted row, no contradiction grep hit).

### Correction history ###
(none)
