# T-AUD-214 — authoring sidecar (Windows Cowork, 2026-12-08)

Input: ledger row T-AUD-214 (VK0024, found in T-AUD-42), ruled in `reviews/RULING_SOURCING_20261207b.md` (Gemini
answer: BMW Group Classic, E30 M3 S14B23 2.3 L four-cylinder). Tier 2: one branch of one function, data-driven test.

### Verified context ###
1. The numeric-first branch of `_infer_bmw` returns I4 at disp <= 2.0, V8 at >= 4.0, I6 otherwise
   (`cylinder_heuristic.py`, under `# simple rule (numeric-first codes)`; read 2026-12-08).
2. **P4** MEASURED 2026-12-08 on 3b232d55 (Cowork script over `labs/vinlab/tools/data/tecdoc_1q2019_engine_extract.csv`,
   BMW, `^\d\d\d`, non-empty cylinder_count and displacement_cc): current rule right 38, wrong 16: `206EA 206EB 206EE
   206KA 206S1 206S3 206S4 206VA` (6 cyl, got 4), `234EA` (4, got 6), `308S1 358S1 358S2 408S1` (8, got 6),
   `5012A 54121 56121` (12, got 8).
3. MEASURED same data: third digit == cylinder_count for 53 of 56 numeric BMW codes with a cylinder count; the 3
   misses are the V12 codes, which carry `12` in digits 3-4. Agrees with Cowork's knowledge (256S5 = M54B25 I6), so
   no DISPUTE is owed. The answer's own note states the third-digit rule but quotes no source for it; the rule rests on
   this measurement, not on the note.
4. **P1** MEASURED: VINLab `tests` 407 passed, 8 skipped; `test_cylinder_heuristic.py` 48 passed.

### Rulings and the tradeoff that lost ###
- Third digit, with a displacement fallback for any other digit. Lost: keep displacement and only move the I4/I6
  boundary to 2.5 L; it still misclassifies the 2.0 L sixes and the sub-4.0 L V8s (P4 list).

### Gate rehearsal ###
Rehearsed 2026-12-08 in the working tree (patch `C:/4DApp/recheck/T-AUD-214/rehearsal.patch`, 68 lines), then
restored with `git checkout -- labs/vinlab`.
| step | state | evidence |
|---|---|---|
| step 1 | SIMULATED | `51 passed in 0.30s` (P2) |
| step 2 | RAN / SIMULATED | before `407 passed, 8 skipped` (P1); after `410 passed, 8 skipped in 7.65s` (P3) |
| step 3 | SIMULATED | `All checks passed!` |
| criterion 4 | SIMULATED | `"12"` check disabled: `1 failed, 50 passed` (the extract test) |

### Exclusivity ###
Runs alone on `fix/T-AUD-214`; T-AUD-215 (VINLab `overlay/switches.py`) follows it and touches other files.

### Progress hook ###
T-AUD-214: BMW numeric codes take cylinders from the 3rd digit; extract 54/54 (was 38/54).

### Cold read ###
cold read 2026-12-08: skipped, plan-gated (Plan NONE, no contradiction grep hit).

### Correction history ###
- 2026-12-08 correction 1 (Cowork inline, after Codex gpt-6.2-sol review APPROVE WITH CORRECTIONS,
  `C:/4DApp/recheck/codex/T-AUD-214_review.md`): Medium upheld — the branch checked only characters 2-3, so `X24`
  took the third-digit rule; condition now `code[:3].isdigit()`, test added (fails on the old condition: `1 failed,
  51 passed`). Low not upheld — P4's population includes non-empty `displacement_cc`. After: 52 passed; VINLab 411
  passed, 8 skipped; ruff clean. No second review of the delta: one condition tightened, its pre-state failure shown.
