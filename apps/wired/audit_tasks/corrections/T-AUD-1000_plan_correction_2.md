# T-AUD-1000 plan correction 2 (Cowork, 2026-12-19) — Plan: APPROVED with these corrections

Second-model plan review: `C:/4DApp/recheck/reviews/T-AUD-1000-P_review.md` (Opus read-only, PROCEED WITH CORRECTIONS).
(Correction 1 is the task's R5.)

## C1 (F1 upheld): the mode test follows the UI
In composition, full mode is `vin_dna.get("confidence") == "HIGH"` and `isinstance(emissions.get("downstream_o2_present"), bool)`;
use the decoded flag then. Otherwise (PARTIAL or NONE: the UI's basic input mode, `apps/ui/app.py:345-350`) use
`obd_output is not None and obd_output.downstream_o2_v is not None`. Record as an accepted false pass: a HIGH decode
where the technician unticks "Use this decoded DNA" (wired cannot see it).
Lost alternative: the plan's `!= "NONE"` (it reads the decoded year rule for a PARTIAL car the UI treats as basic).

## C2 (F2 upheld): the tests match C1
Full-mode tests (a) and (c) use a VIN that decodes HIGH, or a decode built in the test (name which). (c) for a car
with no downstream sensor: a HIGH decode with `downstream_o2_present` false, or a basic-mode case with no
`downstream_o2_v` sent. Keep (b), (d), (e), (f); (f) checks only that 0.0 counts as sent.

## C3 (plan C1 approved): the ERR-CONTRACT-002 validator on a conflict between the field and `vehicle_dna` stands.
