# REVIEW T-AUD-377 — Windows Cowork, 2026-12-10 (read-only survey)

**Verdict: ACCEPT (score 2).** `surveys/T-AUD-377_no_fault_confidence.md` answers Q1-Q4; one OPEN (origin of the
0.35/0.3 band: initial import 8463d217). Tree clean after (three created files, committed by Cowork).

Findings: Q1 the 20 no_fault oracles pass 0/20 on code and confidence: engine NF-001 17 (0.93 x8, 1.0 x9), NF-002 2
(0.96), OPTIMAL_HEALTH 0, EXT-216 SF-002 0.95 (real misclassification). Q2 0.93/0.96 are the rules' base_weight under
their ceiling; 1.0 comes from the C9 SYSTEM_HEALTH_CONFIRMED `_override_boost` (+0.10, above the ceiling: T-AUD-364).
Q3 the scorer needs an exact code match (`run_suite.py:157-158`). Q4 five contradictions; the chief: wiki 09:79 "certifies
health only when NF-001/NF-002 fires" against every oracle's OPTIMAL_HEALTH <= 0.35 and the guard
`test_oracle_repin.py:162` (conf_max <= 0.5).

**Ruling (Cowork, 2026-12-10).** A healthy verdict is a positive certification by NF-001 / NF-002 (wiki 09:79; registry
design). The v7 no_fault oracles take the code the case's evidence names (NF-002 for a lone false lean DTC with clean
gas, NF-001 otherwise) and the band 0.90-1.00; the guard and the wiki sentinel sentence (06:111-112) follow. Lost:
engine emits OPTIMAL_HEALTH at <= 0.35 (contradicts wiki 09:79 and the NF rules; reports health as unsure); keeping the
unsourced import band. Build: T-AUD-378. EXT-216 stays a real failure. The +0.10 boost above the ceiling stays with
T-AUD-364.
