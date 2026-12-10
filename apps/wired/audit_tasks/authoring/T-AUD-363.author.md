# T-AUD-363 — authoring sidecar (Windows Cowork, 2026-12-10, overnight)

Input: Codex F1 of the T-AUD-357 review (crosscheck CK0322/0325/0326 MATCH against CW0086 ±0–5 % while the code holds
±8 %), re-derived at `comlab_wiki_claims.csv:87`. Tier 2 on Opus 5.5 medium headless.

### Verified context ###
1. `labs/comlab/wiki/02_lab_input_contract.md:110-112` (on `audit-T-AUD-348`): line 111 `±0–5 % within authority;
   ±5–15 % compensating; ±15–25 % typical rule threshold; >±25 %`; line 112 `adaptation saturated (ERR-EF-001); ...`.
2. Claims on line 111: CW0086 ±0–5, CW0087 ±5–15, CW0088 ±15–25, CW0089 >±25 (`comlab_wiki_claims.csv:87-90`);
   CW0090 sits on line 112.
3. Crosscheck rows with wiki_claim CW0086: CK0268, CK0270 (|STFT| ≤ 5.0), CK0321, CK0323, CK0324 (stft_b1 ±5),
   CK0322, CK0325, CK0326 (ltft_b1 ±8), all MATCH.
4. S030 (`sources/S030.md:75`): "Good LTFT values ... can range from 5 to 8 percent ... If the LTFT is getting up
   around 10 percent or higher, i[t] ..."; S037 OEM healthy STFT −5..+5 % (cited in RULINGS CK0268).
5. Facts: CW0086 is in F0101 (anchor CK0268, CONFIRMED).

### Rulings and the tradeoff that lost ###
- R1 wiki text names STFT and LTFT bands apart and the ±10 % onset. Lost: keeping ±15–25 % as "typical rule threshold"
  (no single-trim rule uses it after T-AUD-342..354); splitting CW0086 into two new claim ids (more churn than one
  value change).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | DEFERRED | the R1 line |
| step 2, step 3 | DEFERRED | four `CLAIMS OK`; `OK facts` (both OK on `audit-T-AUD-348`, T-AUD-348 review) |
| step 4 | DEFERRED | empty |

### Exclusivity ###
Edits `crosscheck_comlab.csv` and the facts files: one register row at a time.

### Progress hook ###
T-AUD-363: comlab wiki trim bands STFT ±5 / LTFT ±8 / onset ±10 (S030, S037); comlab-wiki re-keyed; crosscheck CW0086 rows.

### Cold read ###
cold read 2026-12-10: skipped, plan-gated (Plan: NONE; no contradiction grep hit).
