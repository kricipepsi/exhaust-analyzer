# Second-model review — VINLab simplification (`T-AUD-1294`)

Reviewed `C:/4DApp/recheck/scratch/simp_vinlab_20261226/REPORT.md` against `C:/4DApp/repo` at `8f9e66cfe1e6286e5be983554b961acf05d9e640` (`audit-T-AUD-fixes-20261211`). All probes ran read-only in memory via `C:/4DApp/.venv/Scripts/python.exe -B -` (`PYTHONDONTWRITEBYTECODE=1`).

## G1: CONFIRM

- **Cause:** Verified. `apps/ui/ui_payload.py:1070-1071` unconditionally sends `raw_inputs["vin"]`, so `composition.py:177-195` re-decodes an unticked HIGH/PARTIAL VIN (T-AUD-1204). `apps/ui/app.py:338-342` prints dataclass defaults (`0.0L 0cyl NATURALLY_ASPIRATED PORT_INJECTION`) before checking `dna.confidence` (T-AUD-1205).
- **Removal & probe:** Monkeypatched `ui_payload.build_diagnose_payload` and executed the `app.py` VIN fragment on `SCFBF03B27GC05765`, `WVWZZZ1KZ9W500696`, `WVWZZZ3BZXP123456`, `VF7SA5FR8AW511081`, and unticked `JF1GG9LK43G020691`, `SHHFK274Z6U123456`, blank VIN across base, EGR (`HC 100, CO .2, CO2 14, O2 .8, NOx 30`), and `obd_engine_rpm=6700`.
  - Baseline: Aston/Golf/Passat printed `0.0L 0cyl NATURALLY_ASPIRATED PORT_INJECTION`; unticked Subaru/Honda sent real VIN → `('HIGH', 'NF-001', False, 74.9)`, EGR `('HIGH', 'MF-008', False, 18.0)`, 6,700 rpm `PIDValidationError`.
  - Patched: Aston/Golf/Passat printed no green box; Citroën printed `Decoded: CITROEN 2010`; unticked Subaru/Honda sent `UNKNOWNVIN0000000` and matched blank VIN identically: `('NONE', 'NF-001', False, None)`, EGR `('NONE', 'OPTIMAL_HEALTH', True, None)`, 6,700 rpm `('NONE', 'NF-001', False, None)`.
- **Safety:** v7 corpus BASIC `0` moved, FULL `0` moved, `0` new FH, `0` exceptions (right family `238->238` / `235->235`).
- **Domain / Simpler / Caveat:** No unsourced domain constant. Minor defensive edge case: when `is_high_decode=True` with blank `vin`, patched `ui_payload.py` sets `raw_inputs["vin"] = ""` instead of `"UNKNOWNVIN0000000"` (unreachable from `app.py` since `HIGH` requires 17 chars, but `vin or "UNKNOWNVIN0000000"` keeps the invariant). Dropping engine specs from the HIGH green banner is an explicit, acceptable tradeoff.

## G2: CONFIRM

- **Cause:** Verified in `vds_engine_map.csv:2054,10098`, `wmi.csv:2`, and OPSI3 (`reg1..3.json`, petrol): `JF1`/`GD706` has 3 `SUBARU EJ25` records (not `EJ20` 2.0 L); `1C3`/`ACB6K` has 33 `CHRYSLER K` records (2.4 L, not 3.7 L 4-cyl); `WMI 000` matches mixed placeholder makes (Fiat, Lastna izdelava, Saab, Opel, VW).
- **Removal & probe:** Dropped `SUBARU_GD706`, `CHRYSLER_ACB6K` from `vds_full_index`/`vds_full_exact_index` and `000` from `wmi_index`, spying on `LabPipelineAggregator.process`.
  - Baseline: `JF1GD70635L506644` → `(HIGH, 1.994)`, `1C3ACB6K08N292221` → `(PARTIAL, 3.7)`, `000000127A2819095` → `(PARTIAL, 0.8)`.
  - Patched: all three → COMLab `(NONE, None)`, verdict `(NF-001, False)`; `000000127A2819095` raises `VINDecodeError` handled via fallback.
- **Safety:** v7 corpus BASIC `0` moved, FULL `0` moved, `0` new FH, `0` exceptions.
- **Domain / Simpler:** Plain 3-line deletion is minimal. Note sibling row `vds_engine_map.csv:2053` (`CHRYSLER,ACB6B,,K,3.7,4,,PORT_INJECTION,1.000`, 41 petrol `CHRYSLER K` records in OPSI3) has the same defect, and the data builder needs regression guards so these rows are not regenerated.

## G3: NARROW drop `'A'` from the cyclic year guard (use `"LMNPRST"` only) and re-pin the broken `VF1`/`L` unit tests

- **Cause:** Verified. `_resolve_year` (`decoder.py:909-918`) picks `in_scope[0]` regardless of the 30-year cycle (T-AUD-1203) and decodes non-year position-10 WMIs (T-AUD-1211); `wiki/10_decode_scope_rules.md` §§10.5–10.7 contradicts `decoder.py:610-615` (T-AUD-1207).
- **Removal & OPSI3 measurement (`reg1..3.json`, all HIGH/PARTIAL petrol):**
  - `VF1` (`87,948/110,055` bad, 79.9%), `WF0` (`10,214/10,852` bad, 94.1%), `UU1` (`6,962/7,038` bad, 98.9%), `VF3 digit` (`13,935/20,733` bad, 67.2%), `VF7 digit` (`10,282/18,090` bad, 56.8%) are all confirmed. Splitting `VF3`/`VF7` by `year_char.isdigit()` is confirmed: `VF3` letter `'A'` is `1,751 ok / 0 bad`, `VF7` letter `'A'` is `2,054 ok / 1 bad`; all bad `VF3`/`VF7` letters are `L/M/N/P` (2020–2023), already caught by the `L-T` guard.
  - **`"LMNPRST"` (without `'A'`) is confirmed:** catches `45,503` `reg>=2017` misdecodes while withholding `3,619` `ok(-2..+1)` 1990–1996 cars (92.6% true-positive share among decisive buckets) and leaving only `2` `reg>=2017` survivors (`WVWZZZ1GZMW266660`, `WVWZZZ50ZRK002055`).
  - **Including `'A'` in `"LMNPRSTA"` is REFUTED by cost:** on non-guarded WMIs, gating `'A'` on `db_row is not None` rejects `6,129` petrol cars: **`5,941` (96.9%) were registered 2009–2011** (`2009: 1,742`, `2010: 3,992`, `2011: 207`), **`0` were registered 1980–1987**, and only `4` were `reg>=2017`. The remaining `172` (`1988–2005`) are other non-year WMIs (e.g. `SAR`, `VS6`), not 1980–1981 cycle collisions. Withholding nearly 6,000 genuine 2010 cars (plus breaking 3 synthetic `'A'` unit tests) to stop a single 1981 Rolls-Royce exemplar (`SCAZS0000ACH01449`) is an unaccepted false-reject ratio.
- **Safety:** v7 corpus reproduced identically: BASIC `17` moved (all on synthetic `WBA4W9C5ZLYYYYYYY`, `vin[9]='L'`, `db_row=None`, previously misdecoded as `1990 PARTIAL LEGACY`), `11` new abstentions, **`0` new FH** (the 2 `OPTIMAL_HEALTH` with `OPTIMAL_HEALTH` severity are `PDF-HI-005` and `PDF-HI-010`, both `expected_fault_family='no_fault'`; the other 5 `OPTIMAL_HEALTH~` carry `severity=NOT_ASSESSED`), right family `238->238`; FULL `0` moved (`235->235`), `0` exceptions.
- **Under-reported test breakage:** `REPORT.md` cites only `test_type_code_year.py:62`. Direct probe of existing `test_decoder.py` and `test_type_code_year.py` VINs shows **12** failures under G3: 10 in `test_decoder.py` (`1MB010010A1234567`, `VF1CB05CF25935016`, `VF1357K0F17697151`, `115ZZZZZZAZZZZZZZ`, `101ZZZZZZLZZZZZZZ`, `102ZZZZZZLZZZZZZZ`, `109ZZZZZZLZ013ZZZ`, `VF12R051560978004`, `WBA4W9C5ZLYYYYYYY`, `SCFDAM2S1A1234567`) and 2 in `test_type_code_year.py` (`VF1CB05CF25935016`, `WDBED30DXLB097097`). Dropping `'A'` eliminates 3 of these immediately; the remaining 9 `VF1`/`L` fixtures must be updated with the fix.
- **Simpler:** G3 adds `+3` Python lines (`decode_vin_payload` CC `25->26`, `_resolve_year` `8->11`), getting net `-12` only from `-15` wiki lines. `_resolve_year` still returns a 2-tuple `(int | None, None)` whose second element is now dead.

## G4: REFUTE papers over T-AUD-1217 in `VinDNA`/`wired.diagnose`, destroys 59.3% of real HIGH decodes, and adds a branch disguised by formatting

- **Cause:** Verified that `decoder.py:530-552` turns `has_maf=0, has_map=0` into `True/True` (`DUAL_MAF_MAP_CROSSCHECK`) while `decode_vin_payload` still awards `HIGH`.
- **Why the removal fails:**
  1. **Papers over T-AUD-1217 downstream:** Patched `vinlab.decode("WBANE5350A1234567")` (BMW N52B30) and `SHHFN14408U006350` (Honda R18A2) STILL output `has_maf_sensor=True`, `has_map_sensor=True`, `air_metering_strategy=DUAL_MAF_MAP_CROSSCHECK`. Probing `wired.composition._build_obd_dna_view` and direct `wired.diagnose()` with `maf_g_s=3.0` (astra D07) shows OBDLab STILL receives `DUAL_MAF_MAP_CROSSCHECK` and accepts the `3.0 g/s` reading (`(PARTIAL, NF-001)`). Without G1, even the UI still sends the VIN and re-decodes `DUAL_MAF_MAP_CROSSCHECK`.
  2. **Catastrophic collateral loss of `HIGH`:** Querying `vref.db` (1,308 rows) shows `1,236` rows have `(NULL, NULL)`, `68` have `(0, 0)`, and only **4** rows in the entire database have `has_maf=1` or `has_map=1` (`5FR`, `EJ20`, `N55B30A`, and out-of-scope `B48B20B` 2014–2020 — just **3** in 1990–2010). Of `153` rows with a non-null `euro_norm`, G4 demotes **`149` (97.4%)** to `PARTIAL`. Measured on OPSI3 (`reg1..3.json`), G4 demotes **`983` of `1,658` (59.3%)** real HIGH petrol VINs (`R18A2`: 827, `A14NET`: 121, `K20A2`: 32, `N52B30`: 2, `2ZZGE`: 1), discarding all their valid HIGH metadata (displacement, banks, O2 type, rated/idle RPM) in basic mode.
  3. **Not a subtraction & missing guard:** G4 adds `+2` lines and `+2` CC (`25->27`) to `decode_vin_payload`, hiding net `-1` lines and `11->8` CC behind collapsing an existing 4-line `if` to `db_maf == db_map == 0`. The new `if not (db_dict.get("has_maf") or db_dict.get("has_map"))` check also omits the `fuel_delivery_type != FuelDeliveryType.CARBURETOR` guard used at line 535.
- **Safety:** v7 corpus BASIC `0` moved, FULL `0` moved (`5FR` is one of the 3 surviving engines), `0` new FH.
- **Required direction:** Per Guardrail 5 ("unknown is its own state"), represent unknown air metering explicitly instead of inventing `True/True` and demoting 97.4% of `vref.db` out of `HIGH`, or populate sourced `has_maf`/`has_map` values in `vref.db` first.

## G5: CONFIRM

- **Cause:** Verified duplicate `majority_share < 0.70` check in `decoder.py:843-870`. Note `Astra V02` was a `DROP` in `COMPARE.md` (pure refactor, no open harm row under Guardrail 1).
- **Removal & probe:** Monkeypatched `_resolve_engine` and hashed all `12,987` `vds_full_exact_index` entries plus synthetic `vds_pos8_exact_index` rows with `majority_share="0.60"` and `"0.85"`.
  - Baseline & patched identical: `n=12987`, `{(): 11500, ('vds_engine_ambiguous',): 1487}`, digest `57842f3bdf95b5d7`, `pos8_amb=('D4F-POS8', ['vds_engine_ambiguous'])`, `pos8_ok=('K4M-POS8', [])`.
- **Safety:** v7 corpus `0` moved in both modes, `0` new FH, `0` exceptions. Net `-13` lines, CC `14->10`.
- **Simpler:** Deleting Path B (`vds_pos8_*`) entirely would remove more lines since shipped `vds_engine_map.csv` has `0` `pos_8_only` rows, but consolidation safely preserves `test_position_8_fallback_resolves_engine` and `_pass_c_pos8_legacy`.

## G6: CONFIRM

- **Cause:** Verified. `app.py:408-427` gates the de-cat checkbox on `HIGH`, `ui_payload.py:1116` emits `overrides["de_cat"]` only under `is_high_decode`, and `active_has_catalyst` (`app.py:392,403,427`) has zero consumers across `apps/ui/` and `apps/wired/`.
- **Removal & probe:** Monkeypatched `build_diagnose_payload` and probed `fb.PART` (closed-loop OBD) across healthy and faulty no-cat samples with `de_cat=False` vs `True`:
  - `healthy_idle` (`HC 110, CO .7, CO2 14.2, O2 .5, NOx 60`): `CF-004 0.80` → `OPTIMAL_HEALTH 0.00 abst=True sev=OPTIMAL_HEALTH`.
  - `healthy_idle+2500`: `RM-005 0.90` → `OPTIMAL_HEALTH 0.00 abst=True sev=NOT_ASSESSED`.
  - Faulty controls with `de_cat=True`: `mild_rich_idle` / `high_co_idle` → `RM-001 1.00`, `high_hc_misfire` → `MF-001 1.00`, `lean_idle` → `LC-001 0.95` (unchanged); `mild_hc_idle` (HC 350) and `high_nox_idle` (NOx 1800) → `OPTIMAL_HEALTH abst=True sev=NOT_ASSESSED` (not green).
  - Note: without closed-loop OBD (gas-only), `healthy_idle` with `de_cat=True` still gives `RM-005 0.90` due to `T-AUD-1144` (`closed_loop_proven`), which is outside G6's scope.
- **Safety:**
  - v7 corpus (default): `0` moved in both modes, `0` new FH, `0` exceptions.
  - Adversarial v7 sweep with `overrides={"de_cat": True}` on all 293 viable cases: BASIC `26` moved (`18` `catalyst_failure`, `20` new abstentions), FULL `28` moved (`19` `catalyst_failure`, `23` new abstentions), **`0` new FALSE-HEALTHY** in both modes.
- **Domain / Simpler:** Minimal (`-7` lines, removes 3 dead `active_has_catalyst` assignments); no existing UI test asserts the old `"De-catted vehicle"` checkbox label.

## Other

- **Duplicate-session contamination check (2026-12-26 13:36–13:55):** Clean. `C:/4DApp/recheck/scratch/simp_vinlab_20261226/` holds only `prompt.md` (`12:25:38`), `REPORT.md` (`12:42:43`, 43,562 B), and `REPORT.md.log` (`12:42:43`, 493,846 B) — one single Codex session (`01a2b219-6c5d-70d1-bf85-9a67171a5e09`), `REPORT.md` equals the log tail byte-for-byte (stripped), and all files predate the 13:36–13:55 duplicate-session window.
- **Combined v7 check:** Independently ran combined G1–G6 on v7: BASIC `17` moved (`11` new abstentions, `0` new FH, right family `238->238`), FULL `0` moved (`235->235`), `0` exceptions — matches `REPORT.md`.
- **Disputes confirmed:** Both `DISPUTE` items in `REPORT.md` stand as **NEEDS SOURCE**: (1) `vref_manual_overrides.yaml:787,999` (`5FR` GDI turbo upstream O2 labelled narrowband; `EJ20` labelled wideband across 1998–2010), and (2) `decoder.py:404` deriving 2 exhaust/trim banks from `BOXER` layout alone.
- **Remaining non-year WMIs (informational):** After G3, OPSI3 still shows high bad-year rates on `JMZ` (`1,553/3,819`, 40.7%), `3MZ` (`559/559`, 100%), `VNV` (`336/336`, 100%), and `3MD` (`253/253`, 100%); none were members of T-AUD-1211.

VERDICT: APPROVE-WITH-NARROWING
