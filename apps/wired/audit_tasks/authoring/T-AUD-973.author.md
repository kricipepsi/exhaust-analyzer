# T-AUD-973 — authoring sidecar (Windows Cowork, 2026-12-19, pre-authored for the overnight run)

Input: ledger row T-AUD-973 (new construction, T-AUD-969 / RULING_963 963-Q14). Tier 3, Plan REQUIRED with a survey,
lane gemini-4-neon-high; plan and result reviewed by the lane review (Opus).

### Verified context ###
1. Wiki 05:71 holds the upstream-leak vector (CO 0.9-5.5, O2 0.6-3.1, CO2 9.9-14.2, lambda 0.87-1.12, trims +10..+25)
   tagged `[T-AUD-969: 963-Q14]`; :72 discriminator text (CO + CO2 below about 15 % for air dilution).
2. contracts.py:46 `EXHAUST_AIR_LEAK`; ontology :42-51 collision rule text and `leak_co_co2_max: 15.0`.
3. COMLab consumer file for exhaust leaks: labs/comlab/registry/rules/exhaust_leak.json (only rules file naming
   EXHAUST_AIR_LEAK).
4. Suites at 841ee862: gaslab `601 passed, 1 skipped, 4 deselected`; comlab `1332 passed, 5 skipped`; wired
   `327 passed`; v7 `122/274`.

### Rulings and the tradeoff that lost ###
- One row with the COMLab consumer (no state ships without a reader). Lost: split GASLab state / COMLab rule (the
  first half would ship an unread state). The fuel-trim meaning (T-AUD-993) is not settled; the plan must state its
  reading, and Cowork checks it at plan review.

### Gate rehearsal ###
| step | state | evidence |
|---|---|---|
| step 1 | RAN | `601 passed, 1 skipped, 4 deselected` |
| step 2 | RAN | `1332 passed, 5 skipped` |
| step 3 | RAN | `327 passed` |
| step 4 | RAN | `122/274` |
| step 5 | DEFERRED | empty after the commits |

### Exclusivity ###
gaslab contracts.py, ontology yaml, rule_engine/resolution; comlab exhaust_leak.json. Not with the T-AUD-934 slices
(ontology), T-AUD-1021 (resolution.py) or T-AUD-1019 (rule_engine reading only, read-only: may run beside).

### Progress hook ###
T-AUD-973: new upstream-exhaust-leak state (wiki 05 963-Q14 box, positive-trim discriminator) with COMLab consumer.

### Cold read ###
skipped, plan-gated.

### Correction history ###
(none)
