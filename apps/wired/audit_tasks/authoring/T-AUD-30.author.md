# T-AUD-30 — authoring sidecar (Windows Cowork, 2026-12-05)

Input: operator 2026-12-05 "check code of each module-lab if wiki figures are in line". Ledger row T-AUD-30 (COMLab
code ↔ wiki, 1338 domain CK claims, "split by budget at authoring"). Tier 2 (rule rows by the T-AUD-27 recipe):
no survey, `Plan: NONE`.

### Verified context ###
1. **Tool change** (commit `6504f8f` on `fix/T-AUD-30`, Cowork): `crosscheck.py --wiki` takes several registers
   (refuses a duplicate claim_id), follows any registered id along a `same_as` chain (CW → TW → W …), and resolves a
   code claim that links an earlier code claim (166 CK → CK links). On the GASLab inputs the new draft is
   byte-identical to the old tool's (`cmp`), and `check` on the accepted `crosscheck_gaslab.csv` prints
   `CROSSCHECK OK ... rows 188` with one register and with all seven.
2. **Register fix**: CW0092 (trim < 3–4 %), CW0361 (bank trim ±5 %), CW0364 (cap 65 %) classified domain, as the
   T-AUD-29 review required; `register.py check --lab comlab --set wiki` prints `CLAIMS OK comlab/wiki candidates 517
   covered claims 599`.
3. **Draft.** `cd apps/wired/audit_tasks/codeaudit && $PY -I crosscheck.py draft --code claims_comlab.csv --wiki $ALL
   --closing C:/4DApp/external_research/wiki_claims_closing.csv --out crosscheck_comlab.csv` (ALL = W + the six lab
   registers) printed P1. RULE notes: 1194 `no wiki link`, 98 with a suspect, 11 numbers differ.
4. **Slices** (RULE rows in claim order, 7 equal parts): 1 CK0002-CK0286 (186), 2 CK0287-CK0495 (186), 3
   CK0497-CK0709 (186), 4 CK0710-CK0898 (186), 5 CK0899-CK1106 (186), 6 CK1107-CK1330 (186), 7 CK1331-CK1615 (187).
   Budget: T-AUD-27 ruled 30 rows in 4.2 min on Hydrogen; 186 rows ≈ 26 min.

### Rulings and the tradeoff that lost ###
- **Split into 7 rows of ~186 RULE rows** (T-AUD-30, T-AUD-47..52), one sheet edited in sequence on a branch chain.
  Lost: one 1303-row row (≈ 3 h, past the 60-min cap); 7 sheets merged later (merge step, header drift).
- **Tool change done inline by Cowork** (tier 1, own tool). Lost: a separate tool row (one more dispatch).
- **The draft does not guess links by equal numbers.** Lost: more drafted MATCH rows; a value coincidence would read
  MATCH and hide drift.
- **The slice gate counts RULE left (P4) instead of `CROSSCHECK OK`**: only the last slice can print OK.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | scratch edit: the 186 slice RULE rows set to `CODE_ONLY` + note → `1117`, `0` |
| step 2 | SIMULATED | same edit: `0`, `186`, `CK0002`, `CK0286`; restored with `git checkout --` |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-30: rule 186 COMLab code-vs-wiki rows (slice 1 of 7).

### Cold read ###
cold read 2026-12-05: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
- 2026-12-05 correction 1 (review of run 1): gates passed (1117/0, 0/186/CK0002/CK0286), but 2 of 6 sampled MATCH rows
  matched an equal number on another quantity or condition (CK0259 → CW0444, CK0076 → CW0375). Cause: R3's MATCH
  bullet did not repeat R2's 'same quantity under the same condition'. Fix: R3 sharpened, R5 re-checks all 90 MATCH
  rows in place. Lost alternative: Cowork re-rules the 90 inline (context cost) or accepts with a known false-MATCH rate.
