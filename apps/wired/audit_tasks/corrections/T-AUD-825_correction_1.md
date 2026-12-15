# T-AUD-825 correction 01 (Windows Cowork, 2026-12-15)

Hand-back B65 (CONTRADICTION, hard, upheld, owner COWORK; plus one soft STATE-MISMATCH). R1 (copy plus the real
HORIZON_MODERN mask) fails two pins in `test_horizon_context_injector.py`: the T-FX-PURGE-1 empty MODERN mask and the
`is` identity of the cached mask. That file was not in `### Files to touch ###`.

Ruling: R1 stands. The live aggregator reads HORIZON_MODERN from `_load_masks()`; the injector must agree (D12).
New R3 re-pins the two tests; the file joins Files to touch. Step 2's base is the count at First action (soft finding:
1152, parallel rows add tests). Lost alternative: remove the dead method.
