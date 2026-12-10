# T-AUD-356 — MW-007 O2 gate by cylinder count (CK0484, CK0488)

Read-only survey on branch `audit-T-AUD-356` (HEAD `a0369f3c`). All paths are from `C:/4DApp/repo`. All Python ran
with `C:/4DApp/.venv/Scripts/python -I`; the scripts are under `C:/4DApp/recheck/T-AUD-356/` (outside the clone).

Headline: **the cylinder count already reaches the shim's payload** (`metadata["cylinder_count"]`), but an unknown
count arrives as a fabricated `4`, so the shim cannot tell "unknown" from "4-cylinder". The build needs one optional
"decoded count" metadata field (the T-AUD-393 displacement pattern), a derived pid beside `maf_per_litre`, and a
re-keyed MW-007 O2 edge. With the S040-anchored formula, no 6-cylinder case changes, and CSV-120 keeps its pass.

## Q1 Source and unknown

Survey 347 Q1 traced the path (`apps/wired/audit_tasks/surveys/T-AUD-347_maf_displacement.md:31-34`: "Cylinder count
(for T-AUD-356, note only): yes, it is available and it already reaches COMLab"). Re-checked at HEAD `a0369f3c`; the
path holds, but one line moved:

| step | evidence now | 347 cited | status |
|---|---|---|---|
| VINLab default | `labs/vinlab/vinlab/models.py:194`: `cylinder_count: int = 0` | `:194` | holds |
| wired metadata | `apps/wired/wired/composition.py:437`: `cylinder_count=int(vin_dna.get("cylinder_count") or 4),` | `:431` | holds, line moved +6 |
| aggregator → shim | `labs/comlab/comlab/core/lab_pipeline_aggregator.py:554`: `"cylinder_count": request.metadata.cylinder_count,` | `:554` | holds |

Note: 347's headline "no engine displacement reaches the rule engine" is now stale. T-AUD-393 added
`engine_displacement_liters` to the same metadata dict (`lab_pipeline_aggregator.py:555`).

Where the decoder sets the count (in order; a later step wins only when it has a value):

| step | evidence |
|---|---|
| CSV engine map | `labs/vinlab/vinlab/decoder.py:300`: `cylinder_count = 0`; `:310-313`: `csv_cyl = engine_row.get("cylinder_count", "").strip()` … `cylinder_count = int(csv_cyl)` |
| vref.db (TecDoc) | `decoder.py:697-700`: `# T-VINA-16 R3: TecDoc's stated count … replaces the map's; NULL, 0 or no column keeps it` … `_cylinder_count = vref_cylinders` |
| heuristic (last resort) | `decoder.py:504`: `if cylinder_count == 0:` … `:510-512`: `hint = _infer_cylinder(engine_code, displacement_liters, brand)` … `cylinder_count = hint.count`; `labs/vinlab/vinlab/overlay/cylinder_heuristic.py:3`: "Last-resort runtime fallback — fires only when cylinder_count is still 0" |

The heuristic sets **no flag**: `git grep -n "conf_flags" -- labs/vinlab/vinlab/decoder.py` shows no cylinder flag
(flags are `coc_null_*`, `vds_engine_weak`, `engine_not_in_vref`, `vref_year_out_of_window`, `no_engine_code`,
`engine_not_in_csv`). Downstream, a heuristic count looks the same as a table count.

Every place a default replaces an unknown count on the way to COMLab:

| location | evidence | default |
|---|---|---|
| wired metadata (P1) | `apps/wired/wired/composition.py:437`: `cylinder_count=int(vin_dna.get("cylinder_count") or 4),` | `0` → **fabricated `4`** |
| wired fallback DNA (VIN undecodable) | `composition.py:758`: `"cylinder_count": 4,` in `_build_fallback_vin_dna`; `:771`: `"confidence": "NONE",` | **fabricated `4`** (confidence `NONE`) |
| wired GASLab view (not on the rule path) | `composition.py:544`: `cylinder_count=int(vin_dna.get("cylinder_count") or 4),` | fabricated `4` |
| UI basic mode (display/payload, not the wired metadata) | `apps/ui/app.py:395`: `active_cylinder_count = 4` | fabricated `4` |
| COMLab schema | `labs/comlab/comlab/schemas/ingestion.py:153`: `cylinder_count: int = Field(..., ge=2, le=12)` (P2) | none: required, so the field cannot carry "unknown" |
| COMLab `VehicleDNA` path (not wired) | `ingestion.py:554`: `cylinder_count=vin.cylinder_count,` with `:93`: `cylinder_count: int = Field(ge=2, le=12)` | none: `0` fails validation |

The fallback DNA's `4` does not reach the rule: its confidence `NONE` reaches
`labs/comlab/comlab/core/lab_pipeline_aggregator.py:365-367`: `if request.metadata.vin_confidence == VinConfidence.NONE:`
… `"ERR-ABORT-004",` before routing (by reading; not run).

Values: **measured (known)** = a decoder count `> 0` from a decode whose confidence is not `NONE` (table, vref.db, or
heuristic — the heuristic is inferred, see the decision below). **Unknown** = decoder `0` (sent as `4` by P1), and the
fallback DNA `4` (confidence `NONE`). A `4` in `metadata["cylinder_count"]` is therefore ambiguous today.

Decision for Cowork: whether a heuristic count counts as known. Recommendation: known (the decoder returns it with
confidence `PARTIAL`, and in the corpus it gives the 3-cylinder `smart` cases their plausible count). Q4 shows 19
cases depend on it.

## Q2 Path to the rule

Yes, the count reaches the shim. Call order (347 Q2 steps 1-7, re-checked):

1. `apps/wired/wired/composition.py:211`: `metadata = _build_metadata(vin_dna)` → `:437` puts the count (or `4`) on
   `SessionMetadata`.
2. `labs/comlab/comlab/core/lab_pipeline_aggregator.py:554`: `"cylinder_count": request.metadata.cylinder_count,` in
   the sanitized payload's `"metadata"` dict (`_build_sanitized_payload`, `:535-565`).
3. `labs/comlab/registry/integration_shim.py:571` `_build_observation` → `:600`:
   `pid: _resolve_pid_from_payload(payload, pid) for pid in _PID_DISPATCH` → `:466-467`: `elif source == "derived":`
   `return _resolve_derived(payload, field)`.
4. `integration_shim.py:485-491` `_resolve_derived`. The line where a derived signal can read the count is the
   pattern of `:489`: `litres = (payload.get("metadata") or {}).get("engine_displacement_liters")`. A new branch reads
   `(payload.get("metadata") or {}).get("<count field>")` the same way.

The `o2` pid resolves from GASLab: `integration_shim.py:291`: `"o2": (("gas", "gas_o2"),),  # wiki: GasLabPayload.gas_o2 (%)`.
So the derived signal calls `_resolve_pid_from_payload(payload, "o2")`, as `:491` calls it for `"maf"`.

Today no shim code reads the count: `git grep -n "cylinder" -- labs/comlab/registry/integration_shim.py` prints
nothing. The loader refuses a rule pid that is not in `_PID_DISPATCH` (`integration_shim.py:561`:
`f"OBD PID(s) referenced by rules but not in _PID_DISPATCH: {details}. "`), so the new pid needs a dispatch entry
beside `:363`: `"maf_per_litre": (("derived", "maf_per_litre"),),`.

## Q3 Consumers

Command: `git grep -n '"pid": "o2"' -- labs/comlab/registry/rules` (10 lines), then
`python -I C:/4DApp/recheck/T-AUD-356/q3.py labs/comlab/registry/rules` (parses each rule file, prints rule id, family,
chemistry states, operator, value, tier). Output:

```
catalyst_failure.json 138 CF-003 catalyst_failure ['CATALYST_OVERWHELMED'] ge 4.0 SUGGESTIVE
exhaust_leak.json 107 EL-003 exhaust_leak ['EXHAUST_AIR_LEAK'] ge 3.0 SUGGESTIVE
invalid_input.json 41 II-002 invalid_input [] gt 18.0 GATING
mechanical_wear.json 34 MW-001 mechanical_wear ['WORN_PISTON_RINGS'] le 0.5 SUGGESTIVE
mechanical_wear.json 188 MW-005 mechanical_wear ['INCOMPLETE_COMBUSTION'] ge 1.5 SUGGESTIVE
mechanical_wear.json 295 MW-007 mechanical_wear ['IGNITION_MISFIRE'] lt 4.0 GATING passes_cases= ['CSV-120']
misfire.json 26 MF-001 misfire ['IGNITION_MISFIRE'] ge 1.5 SUGGESTIVE
misfire.json 296 MF-005 misfire ['IGNITION_MISFIRE'] ge 1.5 SUGGESTIVE
no_fault.json 36 NF-001 no_fault [] le 0.5 GATING
no_fault.json 143 NF-002 no_fault [] le 0.5 GATING
```

Rows with IGNITION_MISFIRE chemistry or the misfire family:

| rule | location | op / value | tier | claim | CK0484 covers |
|---|---|---|---|---|---|
| MW-007 | `mechanical_wear.json:295-298`: `"pid": "o2",` `"operator": "lt",` `"value": 4.0,` `"tier": "GATING",` | `lt 4.0` | GATING | CK0484 (`claims_comlab.csv:383`, line 269), CK0488 (`:386`, line 297) | **yes — the only row** |
| MF-001 | `misfire.json:26` | `ge 1.5` | SUGGESTIVE | CK0514 (`claims_comlab.csv:412`) | no — other claim, change nothing |
| MF-005 | `misfire.json:296` | `ge 1.5` | SUGGESTIVE | CK0528 (`claims_comlab.csv:426`) | no — other claim, change nothing |

The other seven `o2` rows (CF-003, EL-003, II-002, MW-001, MW-005, NF-001, NF-002) have neither IGNITION_MISFIRE
chemistry nor the misfire family; they are out of scope.

## Q4 Corpus

Corpus: `apps/wired/v7/data/cases_petrol_v7.csv`. The `gas_o2` column becomes GASLab `o2`
(`apps/wired/v7/load_corpus.py:132-135`: `for f in ("co", "co2", "o2", …):` `val = row.get(f"gas_{f}", "")`), which is
the shim's `o2` (Q2). Each `vin` is decoded with `vinlab.decode`, as 347 command 2 did; a spy on
`vinlab.decoder._infer_cylinder` records whether the heuristic supplied the count.

Command:
```bash
PYTHONDONTWRITEBYTECODE=1 C:/4DApp/.venv/Scripts/python -I C:/4DApp/recheck/T-AUD-356/q4.py apps/wired/v7/data/cases_petrol_v7.csv
```
Output (head):
```
rows 314
decoded cylinder_count {0: 1, 3: 19, 4: 27, 6: 259, None: 8}
count source {'heuristic': 19, 'table': 286, 'zero': 1, 'decode_error:YearOutOfScopeError': 8}
gate 0.5+21/n: {3: 7.5, 4: 5.75, 5: 4.7, 6: 4.0, 8: 3.125}
CSV-120:
  CSV-120    fam=misfire          state=named_fault            o2=3.5    cyl=6 meta_cyl=6 conf=PARTIAL src=table lt4.0=True lt_scaled=True
mechanical_wear: 10 cases
misfire: 64 cases
```
(`None` = `VINDecodeError`, here `YearOutOfScopeError`. No V8 in the corpus. The 19 heuristic counts are all
the 3-cylinder `smart`; the 3-cylinder count exists only through the heuristic.)

**CSV-120** (MW-007's `passes_cases`): `o2 = 3.5`, decoded 6 cylinders (table), confidence `PARTIAL`, no DTC,
`hc = 1100`, `co2 = 10.8`; its `expected_fault_code` is `MF-001` (family `misfire`). O2 leg: `3.5 < 4.0` true today,
true under the scaled gate (`(3.5 - 0.5) × 6 = 18.0 < 21.0`).

**mechanical_wear** (10 cases): all decode 6 cylinders (table), `o2` 0.1-1.4: CASE-015 0.25, CSV-117 1.4, CSV-121
0.3, CSV-122 0.35, EXP-N008 0.1, EXP-N030 0.3, EXT-232 0.25, EXT-233 0.3, MECH-001 1.2, case_044 1.0. The leg is true
both ways for all 10.

**misfire** (64 cases): 5 at 3 cylinders (heuristic), 6 at 4 cylinders, 53 at 6 cylinders; none unknown. Cases whose
O2 leg changes from fixed 4.0 to the scaled gate (all others unchanged; full list in the command output):

| case | cyl (source) | o2 | `< 4.0` | scaled | DTC (confirmed) | hc |
|---|---|---|---|---|---|---|
| era1_012 | 3 (heuristic) | 4.5 | False | True (gate 7.5) | `["P0301"]` | 1200 |
| era1_020 | 3 (heuristic) | 4.2 | False | True (gate 7.5) | `["P0300"]` | 900 |
| era2_004 | 4 (table) | 4.5 | False | True (gate 5.75) | `["P0301"]` | 1200 |

All three carry a P030x code, so MW-007's `none_present` DEFINITIVE leg (P0300-P0314, P0316) stays false for them
(command: `python -I C:/4DApp/recheck/T-AUD-356/q4b.py apps/wired/v7/data/cases_petrol_v7.csv`). By reading, MW-007
does not newly fire on any corpus case; the build's suite run settles it.

Unknown count (9 cases, `python -I C:/4DApp/recheck/T-AUD-356/q4c.py …`): era2_015 (decoded `0`, VW `WVW`,
lean_condition, o2 0.6) and 8 `YearOutOfScopeError` cases (era3_001/002/003/004/008/009/017/019: lean_condition,
rich_mixture, ignition_fault, sensor_fault, exhaust_leak). **None is a misfire or mechanical_wear case.**

OPEN: how the v7 runner reaches a routed answer for the 8 `YearOutOfScopeError` cases when the fallback DNA has
confidence `NONE` and ERR-ABORT-004 aborts. Settle with:
`git grep -n "vin_confidence\|decode_vin\|_build_fallback_vin_dna" -- apps/wired/v7/*.py apps/wired/wired/composition.py`.
It does not change this design: none of the 8 is a misfire or wear case.

## Q5 Design

Sources (R4):
- S040 (`labs/gaslab/audit_tasks/wikiaudit/sources.csv:38`, MOTOR Magazine Feb 2010, TRADE).
  `sources/S040.md:235-239`: "If the atmosphere has 21% O2 and a 6-cylinder is missing on one cylinder, then the
  singlecylinder O2 output should be 21% divided by 6, or 3.5%." `:262-263`: "Add the 3.5% to the normal .5% and a
  misfiring 6-cylinder engine should output about 4.0% O2." Table `:66-67`: "Actual Measured Pre-Catalyst" … `| 1 | 2482 | 11.83 | 3.94 |`.
- S066 (`sources.csv:64`, MOTOR Magazine 1998, local L0147, tier C). The excerpt holds only
  `sources/S066.md:7`: "der misfire would spew about 2.5% O2". The V8 label and "about 5 % (4-cylinder)" come from
  the verdict value column `verdicts.csv:465`: "about 2.5% O2 (V8 single-cylinder misfire); about 5% O2
  (4-cylinder)". Those match `21/n` without the baseline (21/8 = 2.625, 21/4 = 5.25; command below).
- Ruling `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv:82`: "scale with cylinder count: one dead cylinder adds about
  21 %/n O2 pre-cat (S040: 6-cyl about 4.0 %; S066: V8 about 2.5 %, 4-cyl about 5 %)".

**Formula.** Expected one-dead-cylinder O2 = `0.5 + 21/n` % (S040's arithmetic, verbatim). MW-007's O2 leg is true
when the reading is below that: `o2 < 0.5 + 21/n`, written as **`(o2 − 0.5) × n < 21.0`** so the rule keeps a fixed
number (21 % atmospheric O2, S040 `:236`) and the count stays in the derived pid. Anchor: S040 `:262-263`. At n = 6 it
equals the current `o2 < 4.0` exactly, so no 6-cylinder case changes.

Command: `python -I -c "print({n:(round(21/n,3), round(0.5+21/n,3)) for n in (3,4,6,8)}); …"`. Output:
```
{3: (7.0, 7.5), 4: (5.25, 5.75), 6: (3.5, 4.0), 8: (2.625, 3.125)}
[(3.5, 6, 18.0, True), (4.0, 6, 21.0, False), (3.99, 6, 20.94, True), (3.5, 8, 24.0, False), (4.5, 4, 16.0, True), (4.5, 3, 12.0, True)]
```

| cylinders | O2 threshold (`0.5 + 21/n`) | S066 cross-check (`21/n`) |
|---|---|---|
| 3 | 7.5 % | — |
| 4 | 5.75 % | about 5 % (`verdicts.csv:465`) |
| 6 | 4.0 % (= today) | — (S040: about 4.0 %) |
| 8 | 3.125 % | about 2.5 % (`verdicts.csv:465`) |

Rejected: `24/n` (also 4.0 at n = 6, but it scales the 0.5 % baseline with n, which S040 does not do).

**Derived signal.** `o2_rise_x_cylinders` (% × cylinders) = `(o2 − 0.5) × n`.
- Pure function in `labs/comlab/registry/integration_shim.py` beside `_maf_per_litre` (`:478`):
  `_o2_rise_x_cylinders(o2: float | None, cylinders: int | None) -> float | None`; `None` when either is `None` or
  `cylinders < 2`.
- Caller: a new branch in `_resolve_derived` (`:485-491`) reading the count from `payload["metadata"]` (Q2 step 4) and
  `_resolve_pid_from_payload(payload, "o2")`.
- Dispatch entry beside `:363`: `"o2_rise_x_cylinders": (("derived", "o2_rise_x_cylinders"),),`.
- MW-007 edge at `mechanical_wear.json:295-297` becomes `"pid": "o2_rise_x_cylinders", "operator": "lt",
  "value": 21.0, "tier": "GATING"`, units `% x cyl`; the description at `:269` drops "o2 < 4.0".

**Unknown count: abstain.** The shim can see "unknown" only if the metadata carries it. Follow T-AUD-393
(`composition.py:426-431`): add an optional `SessionMetadata` field (for example
`cylinder_count_decoded: int | None = Field(default=None, ge=2, le=12)`), set it in `_build_metadata` only when
`vin_dna["confidence"] != "NONE"` and the decoded count is an int in [2, 12], and add it to the sanitized metadata dict
at `lab_pipeline_aggregator.py:554-555`. The derived pid reads that field and never `cylinder_count` (which keeps its
P1 `or 4` for its other consumers). `None` → derived `None` → the GATING leg is unsatisfied → MW-007 cannot fire.

| unknown-count option | CSV-120 | Q4 mechanical_wear / misfire cases | the 9 unknown-count cases |
|---|---|---|---|
| abstain (recommended) | no effect (6, known) | no effect (all 74 known) | MW-007 O2 leg false; none is a wear or misfire case, so no expected outcome moves |
| fixed 4.0 | no effect | no effect | same as today |
| P1 default `4` read as known (rejected: silent default) | no effect | no effect | gate 5.75 on a guessed count |

Abstain is the choice: it is the only option with no fabricated input, and it costs no corpus case.

## Q6 Tests and register

Existing tests (`git grep -n "MW-007\|cylinder_count" -- labs/comlab/registry/tests apps/wired/tests`):

| test | pins | build action |
|---|---|---|
| `labs/comlab/registry/tests/test_mechanical_wear_rules.py:255-265` `test_mw007_o2_ceiling_discriminator`: `obd.pid == "o2" and obd.operator == "lt"` `and obd.value == 4.0` | the edge itself | **re-key** to `o2_rise_x_cylinders lt 21.0 GATING` |
| `test_mechanical_wear_rules.py:186` `test_mw007_ignition_misfire_gating`, `:242` `test_mw007_high_hc_definitive_obd_evidence`, `:309` `test_mw007_misfire_codes_none_present_definitive`, `:453-461` (no `nox` row, none_present list) | other MW-007 legs | keep; must stay green |
| `apps/wired/tests/test_composition.py:39`, `test_t_aud_393_displacement_metadata.py:14`, `test_t_coma_18_gdi_hardware_gate.py:19`, `test_t_coma_2_non_starter_without_gas.py:22`: `"cylinder_count": 4` | fixture metadata | keep; a fixture without the new field must give the derived pid `None` |
| `labs/comlab/registry/tests/test_t_aud_393_maf_per_litre.py:7-40` | the pattern to copy (`_maf_per_litre`, `_build_observation`) | none |

NEW tests the build must add (each with the mutant it kills):

1. `_o2_rise_x_cylinders(3.5, 6) == 18.0` — kills a dropped baseline (gives 21.0) and `o2 / n` or `o2 × n` forms.
2. `_o2_rise_x_cylinders(4.0, 6) == 21.0`, and MW-007's leg is false at it — kills `lt` → `le` and a moved baseline.
3. `_o2_rise_x_cylinders(3.5, 8) == 24.0` (leg false) and `(4.5, 4) == 16.0` (leg true) — kills a mutant that ignores
   `n` (a fixed 4.0 gives the opposite on both).
4. `_o2_rise_x_cylinders(3.5, None) is None` and `(None, 6) is None` — kills a default count (`or 4`, `or 6`).
5. `_build_observation` with `metadata` lacking the count field → `obs.obd_pids["o2_rise_x_cylinders"] is None` —
   kills a fallback to `metadata["cylinder_count"]`.
6. `_build_metadata`: decoded `cylinder_count = 0` → new field `None`; fallback DNA (confidence `NONE`) → `None`;
   decoded `6` → `6` — kills an `or 4` on the new field.
7. Aggregator sanitized payload carries the new field — kills a missing key at `lab_pipeline_aggregator.py:554`.
8. CSV-120 inputs (`o2 3.5`, 6 cylinders) keep MW-007's O2 leg true — kills a gate that drops MW-007's
   `passes_cases` (`mechanical_wear.json`, `["CSV-120"]`).

Register claims the build re-keys:
- CK0484: `apps/wired/audit_tasks/codeaudit/claims_comlab.csv:383`:
  `CK0484,K3078,labs/comlab/registry/rules/mechanical_wear.json,269,o2,< 4.0,% vol,"MW-007 IGNITION_MISFIRE, GATING",…`
  (the description line).
- CK0488: `claims_comlab.csv:386`: `CK0488,K3088,labs/comlab/registry/rules/mechanical_wear.json,297,o2,< 4.0,% vol,…,CK0484,`
  (the value line).
- Rows that quote the same lines and will go stale: `crosscheck_comlab.csv:303`, `:306`; `mismatch_triage.csv:73`
  and `triage_input.csv:73` (P072, `mechanical_wear.json:269;…:305`); `labs/gaslab/audit_tasks/wikiaudit/FACTS.csv:247`
  (F0246). CK0514 and CK0528 (`claims_comlab.csv:412`, `:426`) stay as they are (out of scope).
