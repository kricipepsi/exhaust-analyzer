# T-AUD-858 plan correction 1 (Cowork, 2026-12-19)

Plan: APPROVED with the two rulings below. Second-model plan review: `C:/4DApp/recheck/reviews/T-AUD-858-P_review.md`
(Opus 5.5, read-only, PROCEED WITH CORRECTIONS).

## C1 (upheld finding 1): `test_wmi_brands.py::test_engine_resolved_not_below_base` keeps its floor
Do not lower `DECODED` or `RESOLVED_FLOOR`. Engine resolution does not read the year: catch `YearOutOfScopeError`
before `VINDecodeError`, and for such a VIN count it as decoded and resolve the engine with
`decoder._resolve_engine(vin, decoder._resolve_wmi(vin)["brand"], [])` (the same call shape as `:74`). Keep the BASE
values of both dicts; the test must pass with them. Record the edit as an R3 re-pin.
Lost alternative: the plan's lowered counts (JSA 0/0 proves nothing).

## C2 (blocker D1.py): soft finding upheld, interpretation (b)
`D1.py` stays untouched (probes are Cowork's). Success criterion 2 and Verification step 2 after-state: `D1.py` prints
no `REPRO` line and exits non-zero with `YearOutOfScopeError` (the decoder refuses the year-less VIN, which is the
fix). The NOREPRO check is carried by NEW test (a) and `D3.py`. Record the step 2 output as it is.
Lost alternative: authorise a D1.py edit (the reviewer's suggestion); Cowork re-cuts the probe later if needed.

## C3 (minor): the wiki no-model-year line is at `10_decode_scope_rules.md:222`; match it by text.
