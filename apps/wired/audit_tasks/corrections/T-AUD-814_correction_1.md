# T-AUD-814 correction 01 (Windows Cowork, 2026-12-14)

Hand-back B64 (CONTRADICTION x2, hard, upheld, owner COWORK). R1 (EF-004 P0606 DEFINITIVE -> GATING) breaks pins
outside `### Files to touch ###`. The author did not run the dependant suites under R1.

Cowork rehearsed R1 on `a112cbca` in a scratch worktree: registry `2 failed, 726 passed, 5 skipped`; wired
`2 failed, 280 passed`; ui `144 passed`. The four failing pins all held the D2 defect (EF-004 on gas alone).

Change: new R3 (a-d) re-pins those four tests to their stated purpose, the four files join `### Files to touch ###`,
and Verification gains step 3b (wired suite, `282 passed`). R1 and R2 unchanged.
Lost alternative: add P0606 to the fixtures (turns a sensor-fault or idle-gas case into an internal-fault case).
