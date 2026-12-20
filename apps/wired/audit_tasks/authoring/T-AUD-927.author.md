# T-AUD-927 — authoring sidecar (Windows Cowork, 2026-12-19, overnight run 2)

Input: ledger row T-AUD-927 (split from T-AUD-923, B85) and `recheck/scratch/survey_T-AUD-923.md` §3-5. Re-tiered
3 -> 2: the ruling below avoids the rpm-source change. Lane gemini-4-neon-medium.

### Verified context ###
1. non_starter.json: NS-001/NS-002 `co2 lt 5.0` SUGGESTIVE, `rpm lt 400` SUGGESTIVE; NS-001 description: "running
   misfire cases have CO2 >= 10%". `grep -c '"tier": "GATING"'` = 6 at HEAD.
2. integration_shim maps `rpm` from the freeze frame only (survey §5); REAL-003: live rpm 800, CO2 1.16.
3. Probe `recheck/scratch/t1043/probe927.py`, base vs rehearsal (R1 in export `recheck/scratch/t927`):
   (800, 12) 0.8 -> None; (250, 3) 0.85 -> 0.85; (800, 1.16) 0.85 -> 0.8; (rpm only 250) 0.85 -> None (CO2 always
   present when GASLab ran; without gas the chemistry GATING row already fails).
4. Rehearsal suites: comlab 1349 + `test_ns001_co2_suggestive` (re-pin R2) + 1 export-only (apps/ui missing); wired
   340 + 2 export-only manifest tests (REAL-003 and case_007 tests green); D9 NOREPRO; v7 120/274 equal.
5. D9 at base: `REPRO D9 rpm 800 co2 12 -> NS-001 0.8, NS-002 0.8`.

### Rulings and the tradeoff that lost ###
- CO2 < 5 % carries the no-start gate (rule's own description; physics: a firing engine makes CO2 near 10-15 %).
  REAL-003's live 800 rpm is not trusted as a running speed (CO2 1.16 % is no combustion). Lost: rpm GATING with a
  live-rpm mapping (needs a shim and schema change and excludes REAL-003), and a data edit of REAL-003.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | base `6` |
| step 2 | DEFERRED | NEW |
| step 3 | RAN | `1351 passed, 5 skipped` (handoff, comlab unchanged since) |
| step 4 | RAN | `342 passed` (after T-AUD-1044) |
| step 5 | RAN | `REPRO D9 rpm 800 co2 12 -> NS-001 0.8, NS-002 0.8 ...` |
| step 6 | RAN | `120/274`; rehearsal equal |
| step 7 | DEFERRED | empty after the commits |

### Exclusivity ###
non_starter.json and two registry tests.

### Progress hook ###
T-AUD-927: NS-001/NS-002 co2 < 5 GATING; running-engine misfire no longer scores a no-start.

### Cold read ###
skipped, plan-gated: no trigger fired.

### Correction history ###
(none)
