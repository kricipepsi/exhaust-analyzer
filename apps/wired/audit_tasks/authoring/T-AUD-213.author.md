# T-AUD-213 — authoring sidecar (Windows Cowork, 2026-12-07)

Input: ledger row T-AUD-213 (finding VK0059 of T-AUD-42, confirmed at review). Tier 2 code row: no survey,
`Plan: NONE`; review re-runs the Verification and a second model reviews the result.

### Verified context ###
1. `_infer_psa` (cylinder_heuristic.py:319-328): both I4 patterns match `ES` (`^([EX][USW])` and `^([EP])([FWS])`), so
   the V6 check must come first (read 2026-12-07).
2. `test_psa_es_family` (test_cylinder_heuristic.py:268) asserts `ES9J4S` 3.0 → 4 / I4: it pins the defect.
3. `decypher.md:61,68` state ES9 / ESX = V6 (sed, 2026-12-07); `tools/tecdoc_cyl_from_codes.py:124` maps `"ES": 6`.
   Auditor knowledge agrees: the PSA ES9 (ES9J4, ES9A) is the 3.0 L 24V V6.
4. Baselines (run 2026-12-07 on `fix/T-AUD-216`): VINLab `404 passed, 8 skipped`, DNALab `27 passed`, wired `195 passed`.
   ruff on both files: `All checks passed!`.
5. Consumers: `labs/dnalab/dnalab/assembly.py`, `apps/wired/wired/composition.py`, `apps/wired/v7/load_corpus.py` (grep).

### Rulings and the tradeoff that lost ###
- **Early return on `ES`** before the I4 patterns. Lost: narrowing the regexes (two edits, and the modern pattern's
  intent is not documented).
- **Wiki § 12.14 not edited here.** Any wording that names V6 adds a digit-bearing line, which shifts the candidate
  ids of the accepted VINLab wiki register: the wiki edit goes with a register re-extract in T-AUD-217. Lost: one row
  (a wiki that states the old rule until T-AUD-217).
- **PYTHONPATH in the Verification** puts the worktree's VINLab and DNALab first (the editable installs point at the
  master clone; MEMORY.md lane note).

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | before: `404 passed, 8 skipped` (after: +3 → 407) |
| step 2 | RAN | `27 passed`, `195 passed` |
| step 3 | RAN | ruff `All checks passed!` before the edit |

### Exclusivity ###
No other implementer runs.

### Progress hook ###
T-AUD-213: PSA ES engine codes decode as V6.

### Cold read ###
cold read 2026-12-07: skipped, plan-gated (tier 2, new spec, no contradiction grep hit).

### Correction history ###
(none)
