# REVIEW T-AUD-568 — decisive C6 prunes weak MF-001/CF-001

Verdict: ACCEPT, score 5.

Facts measured by Cowork: commits 60dbb363 (`_has_own_strong_evidence` + guard inside the C6 block; NEW tests a-c),
441fd563 (comlab-code register, crosscheck), f9fb41bf (note/RESULT). comlab `1063 passed, 5 skipped`; apps/wired
`212 passed`; comlab CLAIMS OK; tree clean. Corpus: CASE-045 and CASE-048 misfire -> sensor_fault (fault_family
failures 85 -> 83), no other case moved (P1 held). Mutants M1-M3 each failed their named test (RESULT).

Second review: Codex gpt-6.2-sol medium, `C:/4DApp/recheck/codex/T-AUD-568_review.md`, VERDICT APPROVE. Its open
point re-derived: `_build_observation` fills `obs.dtcs` from `confirmed_dtcs` only (integration_shim.py:628), so a
real misfire with a lazy O2 sensor and a pending-only P0300 is pruned under decisive C6. Not a defect of this row (the
rule's own DTC row never saw pending codes); registered as T-AUD-577.
