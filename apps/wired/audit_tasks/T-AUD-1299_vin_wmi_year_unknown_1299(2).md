### Routing ###
`audit`, row T-AUD-1299 (ledger `repo/apps/wired/audit_tasks/PROGRESS.md`). Code-and-test row in the app clone `C:/4DApp/repo`,
branch `audit-T-AUD-fixes-20261211`. Done inline by Cowork (ruling below); reviewed by Opus 5.6.
- **Plan: NONE.** Tier 2. Expected wall-clock: 20 min.

### Goal ###
VINLab simplification G3, part A (report `C:/4DApp/recheck/scratch/simp_vinlab_20261226/REPORT.md` § G3, review `neon_review.md`
there: APPROVE-WITH-NARROWING). Closes T-AUD-1211. Position 10 of the VIN is not a model year on the WMIs VF1, WF0 and UU1, and on
VF3 and VF7 when it is a digit. The registry measurement of the review: the decoded year was wrong on 87,948 of 110,055 VF1,
10,214 of 10,852 WF0, 6,962 of 7,038 UU1, 13,935 of 20,733 VF3-digit and 10,282 of 18,090 VF7-digit petrol decodes (a Kadjar
registered 2022 decodes as a 2006 Renault). After the row these VINs give year unknown, which H2 refuses (`YearOutOfScopeError`,
basic mode). VF3 and VF7 with a letter (for example 5FR, letter A, 2010 HIGH) keep their year.

### Split (Cowork ruling 2026-12-26) ###
The report's G3 has three independent parts; each has its own pass line, so each is its own row:
- part A, this row (T-AUD-1211): the WMI passthrough; it breaks 22 tests at HEAD.
- part B, T-AUD-1331 (T-AUD-1203): `LMNPRST` is held only when the applied engine reference covers the year; it breaks 21 other
  tests. Same file as this row, so it runs after.
- the wiki § 10.5-10.6 text, T-AUD-1332 (T-AUD-1207).
The review counted 12 broken tests; the measured count in a copy of `labs/vinlab` is 43 (22 + 21). Lost alternative: one row.

### Rulings that bind ###
- **R1 Code.** `labs/vinlab/vinlab/decoder.py` `_resolve_year`: return `(None, None)` when `vin[:3]` is `VF1`, `WF0` or `UU1`, and
  when `vin[:3]` is `VF3` or `VF7` and `vin[9]` is a digit. Nothing else in the decoder changes.
- **R2 Tests.** Each test that used one of these VINs only as a decodable fixture takes a VIN that decodes the same before and
  after both parts (measured): `VF7SA5FR8AW511081` (CITROEN 2010 HIGH), `VF6CB05CF25935016` (RENAULT 2002 PARTIAL),
  `VF38CXFXAY1270589` (Peugeot XFX 2000, 2 banks), `VF33BRFKCA3559254` (Peugeot RFK 2010), `WVW1234562A123456` (`_resolve_year` 2002).
  The mini-data fixture's WMI row goes from `VF1` to `VF6`. The tests whose subject was the wrong year (`test_renault_2002_petrol`,
  `test_renault_2001_petrol`, the `VF12R051560978004` param and the three VF1 round-trip JSON fixtures) are deleted; the new
  `tests/unit/test_t_aud_1299_wmi_year_unknown.py` pins that six such VINs raise and that VF7 with a letter keeps 2010 HIGH.
- **R3** The exact change is `C:/4DApp/recheck/t1299/T-AUD-1299.patch` (built from the rehearsal copy `C:/4DApp/recheck/t1299/A`).

### Success criteria ###
1. vinlab: `462 passed, 8 skipped`, no `failed` (HEAD `461 passed, 8 skipped`: minus 2 tests, 1 param and 3 fixtures, plus 7).
2. wired `391 passed`; ui `214 passed`; v7 `Accuracy Cases: 128/270` (all equal to HEAD; measured in the rehearsal).
3. dnalab `27 passed`, no skip (correction 1).
4. Only the files of the patch and `labs/dnalab/tests/conftest.py` change.

### Verification ###
```bash
cd C:/4DApp/repo; PY=C:/4DApp/.venv/Scripts/python.exe; export PYTHONDONTWRITEBYTECODE=1
(cd labs/vinlab && timeout -k 10 290 $PY -m pytest -p no:cacheprovider -q tests 2>&1 | tail -1)
(cd apps/wired && timeout -k 10 290 $PY -m pytest -p no:cacheprovider -q 2>&1 | tail -1)
(cd labs/dnalab && timeout -k 10 200 $PY -m pytest -p no:cacheprovider -q -rs tests 2>&1 | tail -1)
(cd apps/ui && timeout -k 10 290 $PY -m pytest -p no:cacheprovider -q 2>&1 | tail -1)
(cd apps/wired && timeout -k 10 290 $PY v7/run_suite.py 2>&1 | grep "Accuracy Cases")
git status --porcelain
```

### Out of scope ###
- Other WMIs with a high wrong-year rate after the row (`JMZ` 40.7 %, `3MZ`, `VNV`, `3MD`; review "Other"): not members of T-AUD-1211.
- `VF6` is a Renault WMI that stays unguarded; no measurement of its position 10 exists.

### Correction history ###
- Correction 1 (2026-12-26, Opus 5.6 review REJECT, `recheck/codex/T-AUD-1299_review.md`): `labs/dnalab/tests/conftest.py:108`
  `sample_vin` was `VF1CB05CF25935016`; `test_real_pipeline_smoke` catches `VINDecodeError` and skipped silently (27 passed -> 26 + 1
  skipped). It is a decodable-fixture use under R2: now `VF7SA5FR8AW511081`; dnalab added to the Verification. Cowork re-derived it
  (grep: no other fixture of the five WMIs in labs or apps tests) and measured `27 passed`.
