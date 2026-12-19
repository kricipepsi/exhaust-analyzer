# T-AUD-1047 — GASLab KR1 Boundary-Grid Survey

Measured read-only on commit `f7fca3c9` (worktree `C:/4DApp/.agy/T-AUD-1047`, branch `agy/T-AUD-1047`) against `labs/gaslab/docs/PRD_GASLab.md` KR1 (`>= 95%` of synthetic boundary-grid samples). All probe scripts live outside the clone under `C:/4DApp/recheck/scratch/t1047/lane/` and were run from `labs/gaslab` with `PYTHONDONTWRITEBYTECODE=1` and `PYTHONPATH=C:/4DApp/.agy/T-AUD-1047/harness;C:/4DApp/.agy/T-AUD-1047/labs/gaslab`.

## 1. Box table drift

Comparison of all 34 boxes in `labs/gaslab/tests/fixtures/descriptor.py` (`build_gaslab_descriptor().boxes`) against the 35 `STABILIZED_IDLE` faults in `gaslab.ontology_loader.load_ontology()["faults"]` across the five gas dimensions (`hc`, `co`, `co2`, `o2`, `nox`). Across the 34 descriptor boxes: **8 equal**, **26 drift**, and **1** ontology `STABILIZED_IDLE` fault (`EXHAUST_AIR_LEAK_UPSTREAM`) is absent from `descriptor.py`.

Command:

```powershell
Set-Location "C:/4DApp/.agy/T-AUD-1047/labs/gaslab"
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "C:/4DApp/.agy/T-AUD-1047/harness;C:/4DApp/.agy/T-AUD-1047/labs/gaslab"
C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/t1047/lane/probe_1_box_drift.py
```

Output:

```text
Descriptor boxes: 34
Ontology faults total: 35
Ontology STABILIZED_IDLE faults: 35

NORMAL_OPERATION: DRIFT | hc: desc=(0, 100) vs ont=(0, 35); co: desc=(0, 0.5) vs ont=(0, 0.3); co2: desc=(13, 16) vs ont=(14.5, 16); nox: desc=(0, 100) vs ont=(0, 50)
RICH_MIXTURE: DRIFT | co: desc=(1.5, 15) vs ont=(0.5, 15); co2: desc=(0, 14) vs ont=(0, 14.6); o2: desc=(0, 0.5) vs ont=(0, 1); nox: desc=(0, 500) vs ont=(0, 100)
LEAN_MIXTURE: DRIFT | hc: desc=(0, 200) vs ont=(0, 300); co: desc=(0, 0.1) vs ont=(0, 0.5); co2: desc=(0, 14) vs ont=(0, 13.6); nox: desc=(0, 500) vs ont=(0, 5000)
IGNITION_MISFIRE: DRIFT | co: desc=(0, 15) vs ont=(0, 2.6); co2: desc=(0, 16) vs ont=(0, 14)
LEAN_MISFIRE: EQUAL (5 gas dims)
RICH_MISFIRE: DRIFT | hc: desc=(200, 20000) vs ont=(300, 20000); co: desc=(0.45, 15) vs ont=(0.5, 15); co2: desc=(5, 15) vs ont=(0, 13); nox: desc=(0, 5000) vs ont=(0, 100)
EXHAUST_AIR_LEAK: DRIFT | hc: desc=(0, 20000) vs ont=(0, 100); co: desc=(0.45, 15) vs ont=(0.1, 0.5); co2: desc=(0, 16) vs ont=(0, 13); nox: desc=(0, 5000) vs ont=(0, 100)
HIGH_COMBUSTION_TEMP: DRIFT | co: desc=(0, 0.5) vs ont=(0.1, 0.5)
CATALYST_NOT_LIGHTING_OFF: DRIFT | hc: desc=(75, 125) vs ont=(75, 400); co: desc=(0.5, 0.9) vs ont=(0.5, 2); co2: desc=(13.5, 14.5) vs ont=(12.5, 14.7); o2: desc=(0.3, 0.7) vs ont=(0.3, 1.7); nox: desc=(0, 5000) vs ont=(0, 100)
CATALYST_OVERWHELMED: DRIFT | o2: desc=(0, 2) vs ont=(0, 22)
SAMPLE_INVALID: EQUAL (5 gas dims)
TIMING_OVER_ADVANCED: EQUAL (5 gas dims)
TIMING_RETARDED: DRIFT | co2: desc=(13, 16) vs ont=(11, 16)
O2_SENSOR_BIASED_LOW: DRIFT | co: desc=(0.5, 3) vs ont=(1.8, 7.6); co2: desc=(13, 16) vs ont=(10.3, 14.1); nox: desc=(0, 500) vs ont=(0, 100)
O2_SENSOR_BIASED_HIGH: DRIFT | co: desc=(0, 0.2) vs ont=(0, 0.3); co2: desc=(13, 16) vs ont=(11.3, 14.6); o2: desc=(0.5, 2) vs ont=(1.1, 5.5)
WORN_ENGINE: EQUAL (5 gas dims)
FLAT_CAMSHAFT: EQUAL (5 gas dims)
GDI_INTAKE_VALVE_CARBON: DRIFT | co: desc=(0, 0.45) vs ont=(0, 1.5); co2: desc=(0, 16) vs ont=(11, 16); o2: desc=(2, 22) vs ont=(0, 4.5)
VACUUM_REGULATOR_DIAPHRAGM_RUPTURE: DRIFT | co2: desc=(0, 14) vs ont=(0, 13); nox: desc=(0, 5000) vs ont=(0, 50)
GDI_HPFP_INTERNAL_SEAL_LEAK: DRIFT | co2: desc=(0, 14) vs ont=(0, 13); nox: desc=(0, 5000) vs ont=(0, 50)
WORN_VALVE_SEALS: DRIFT | nox: desc=(0, 5000) vs ont=(0, 100)
WORN_PISTON_RINGS: DRIFT | hc: desc=(0, 100) vs ont=(100, 300)
POA_SIGNATURE: EQUAL (5 gas dims)
CAM_TIMING_RETARDED_MAP: DRIFT | hc: desc=(0, 20000) vs ont=(400, 1200); co: desc=(0, 15) vs ont=(3.5, 7); co2: desc=(0, 22) vs ont=(10.5, 13); o2: desc=(0, 22) vs ont=(0, 0.5); nox: desc=(0, 5000) vs ont=(0, 10)
CAM_TIMING_RETARDED_MAF: DRIFT | hc: desc=(0, 20000) vs ont=(300, 1500); co: desc=(0, 15) vs ont=(0.1, 0.5); co2: desc=(0, 22) vs ont=(11.5, 14); o2: desc=(0, 22) vs ont=(2, 5); nox: desc=(0, 5000) vs ont=(0, 15)
CAM_TIMING_ADVANCED: DRIFT | hc: desc=(0, 20000) vs ont=(250, 600); co: desc=(0, 15) vs ont=(0.2, 0.8); co2: desc=(0, 22) vs ont=(13, 15); o2: desc=(0, 22) vs ont=(1, 2.5); nox: desc=(0, 5000) vs ont=(10, 40)
EGR_STUCK_CLOSED: DRIFT | co: desc=(0, 0.5) vs ont=(0.1, 0.5); co2: desc=(13, 16) vs ont=(14.5, 16)
EGR_STUCK_OPEN: DRIFT | co: desc=(0.5, 15) vs ont=(0, 2.5); co2: desc=(0, 14) vs ont=(0, 14.5); o2: desc=(0, 2) vs ont=(0, 22); nox: desc=(0, 5000) vs ont=(0, 100)
VVT_FAILURE: DRIFT | hc: desc=(0, 500) vs ont=(0, 20000); co2: desc=(0, 22) vs ont=(0, 16); nox: desc=(500, 5000) vs ont=(0, 5000)
EVAP_CANISTER_SATURATED: EQUAL (5 gas dims)
EGR_DILUTION_MISFIRE: DRIFT | co: desc=(0, 15) vs ont=(0, 0.5); co2: desc=(0, 14.5) vs ont=(0, 14); nox: desc=(0, 5000) vs ont=(0, 100)
INCOMPLETE_OXIDATION: EQUAL (5 gas dims)
INCOMPLETE_COMBUSTION: DRIFT | hc: desc=(0, 20000) vs ont=(200, 20000); co: desc=(0, 15) vs ont=(0.5, 5); co2: desc=(0, 22) vs ont=(0, 13); nox: desc=(0, 5000) vs ont=(0, 100)
COOLANT_LEAK_INTERNAL: DRIFT | hc: desc=(0, 20000) vs ont=(300, 20000); co: desc=(0, 15) vs ont=(0, 0.5); co2: desc=(0, 22) vs ont=(0, 12); o2: desc=(0, 22) vs ont=(0, 6); nox: desc=(0, 5000) vs ont=(0, 100)

Summary: equal=8, drift=26, other_operating_state=0, no_signature=0, missing_in_ontology=0
Ontology STABILIZED_IDLE faults absent from descriptor (1): ['EXHAUST_AIR_LEAK_UPSTREAM']
```

## 2. Mismatch causes

Across the 1020 boundary points: **430/1020 (42.2%)** match (`inside`: 94/680 = 13.8%, `outside`: 336/340 = 98.8%), and **590** mismatch (586 inside, 4 outside). Among the **480** points whose actual classification is `SAMPLE_INVALID` (415 inside, of which 395 mismatch and 20 match `SAMPLE_INVALID`'s own box; 65 outside, all matching), **471** fail `triangle_gate` only and **9** fail both `triangle_gate` and `dilution_gate`; **0** fail `dilution_gate` alone (since `sample_validity` runs `triangle_gate` first, all 480 are halted at `triangle_gate`).

Command:

```powershell
Set-Location "C:/4DApp/.agy/T-AUD-1047/labs/gaslab"
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "C:/4DApp/.agy/T-AUD-1047/harness;C:/4DApp/.agy/T-AUD-1047/labs/gaslab"
C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/t1047/lane/probe_2_mismatch_causes.py
```

Output:

```text
Total: 430/1020 (42.2%) match, 590 mismatches
  inside : 94/680 (13.8%) match
  outside: 336/340 (98.8%) match

Table of (oracle, actual) counts (all 1020 points):
oracle   actual                               total match mismatch
inside   SAMPLE_INVALID                         415    20      395
inside   TIMING_RETARDED                         60    16       44
inside   UNCLASSIFIED                            53     0       53
inside   HIGH_COMBUSTION_TEMP                    49    16       33
inside   CATALYST_OVERWHELMED                    40    10       30
inside   O2_SENSOR_BIASED_HIGH                   16    16        0
inside   NORMAL_OPERATION                         8     2        6
inside   FLAT_CAMSHAFT                            6     2        4
inside   INCOMPLETE_OXIDATION                     6     0        6
inside   TIMING_OVER_ADVANCED                     6     2        4
inside   POA_SIGNATURE                            4     0        4
inside   RICH_MIXTURE                             4     2        2
inside   VACUUM_REGULATOR_DIAPHRAGM_RUPTURE       4     2        2
inside   CATALYST_NOT_LIGHTING_OFF                2     2        0
inside   EVAP_CANISTER_SATURATED                  2     2        0
inside   EXHAUST_AIR_LEAK                         2     0        2
inside   WORN_ENGINE                              2     2        0
inside   RICH_MISFIRE                             1     0        1
outside  ERROR:ValueError                       199   199        0
outside  SAMPLE_INVALID                          65    65        0
outside  UNCLASSIFIED                            53    53        0
outside  CATALYST_OVERWHELMED                     6     6        0
outside  WORN_PISTON_RINGS                        4     3        1
outside  O2_SENSOR_BIASED_HIGH                    3     0        3
outside  POA_SIGNATURE                            3     3        0
outside  RICH_MISFIRE                             2     2        0
outside  EXHAUST_AIR_LEAK                         1     1        0
outside  FLAT_CAMSHAFT                            1     1        0
outside  HIGH_COMBUSTION_TEMP                     1     1        0
outside  INCOMPLETE_OXIDATION                     1     1        0
outside  TIMING_RETARDED                          1     1        0

SAMPLE_INVALID actuals — gate rejection by box:
box                                  total  mism tri_only  tri+dil dil_only  other
LEAN_MISFIRE                            25    20       22        3        0      0
RICH_MISFIRE                            25    20       25        0        0      0
WORN_ENGINE                             25    18       25        0        0      0
GDI_INTAKE_VALVE_CARBON                 24    20       22        2        0      0
IGNITION_MISFIRE                        24    20       24        0        0      0
EVAP_CANISTER_SATURATED                 23    18       21        2        0      0
WORN_VALVE_SEALS                        23    18       23        0        0      0
LEAN_MIXTURE                            22    18       20        2        0      0
VVT_FAILURE                             22    20       22        0        0      0
CAM_TIMING_ADVANCED                     20    20       20        0        0      0
CAM_TIMING_RETARDED_MAF                 20    20       20        0        0      0
CAM_TIMING_RETARDED_MAP                 20    20       20        0        0      0
COOLANT_LEAK_INTERNAL                   20    20       20        0        0      0
EGR_DILUTION_MISFIRE                    20    18       20        0        0      0
EXHAUST_AIR_LEAK                        20    18       20        0        0      0
INCOMPLETE_COMBUSTION                   20    20       20        0        0      0
POA_SIGNATURE                           20    18       20        0        0      0
SAMPLE_INVALID                          20     0       20        0        0      0
INCOMPLETE_OXIDATION                    19    17       19        0        0      0
CATALYST_OVERWHELMED                    10     8       10        0        0      0
EGR_STUCK_OPEN                          10     8       10        0        0      0
GDI_HPFP_INTERNAL_SEAL_LEAK             10     8       10        0        0      0
RICH_MIXTURE                            10     8       10        0        0      0
VACUUM_REGULATOR_DIAPHRAGM_RUPTURE      10     8       10        0        0      0
EGR_STUCK_CLOSED                         3     2        3        0        0      0
FLAT_CAMSHAFT                            3     2        3        0        0      0
HIGH_COMBUSTION_TEMP                     3     2        3        0        0      0
NORMAL_OPERATION                         3     2        3        0        0      0
TIMING_OVER_ADVANCED                     3     2        3        0        0      0
TIMING_RETARDED                          3     2        3        0        0      0
TOTAL                                  480   395      471        9        0      0
```

## 3. Overlap

For each of the 680 `oracle == "inside"` points, evaluated on the five-gas `GasReading` built by `BoundaryGenerator._build_row` + `descriptor.build_args` against the 33 descriptor boxes (excluding `SAMPLE_INVALID`): **0 unique (1 box)** and **680 shared (2+ boxes)**, with containing-box counts `k` ranging from 5 to 12. Five other boxes in `descriptor.py` (`CAM_TIMING_RETARDED_MAP`, `CAM_TIMING_RETARDED_MAF`, `CAM_TIMING_ADVANCED`, `INCOMPLETE_COMBUSTION`, `COOLANT_LEAK_INTERNAL`) also hold `dict(_ENVELOPE)` as their five gas ranges; excluding those five full-envelope boxes as well (28 boxes) yields **12** points in 0 boxes, **50** unique (1 box), and **618** shared (2+ boxes).

Command:

```powershell
Set-Location "C:/4DApp/.agy/T-AUD-1047/labs/gaslab"
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "C:/4DApp/.agy/T-AUD-1047/harness;C:/4DApp/.agy/T-AUD-1047/labs/gaslab"
C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/t1047/lane/probe_3_overlap.py
```

Output:

```text
Inside points total: 680
Excluding SAMPLE_INVALID only (33 descriptor boxes):
  0 containing boxes: 0
  unique (1 box)    : 0
  shared (2+ boxes) : 680
  distribution      : k=5:12, k=6:50, k=7:72, k=8:97, k=9:182, k=10:162, k=11:47, k=12:58

Excluding SAMPLE_INVALID + 5 TBD full-envelope boxes (28 descriptor boxes):
  0 containing boxes: 12
  unique (1 box)    : 50
  shared (2+ boxes) : 618
  distribution      : k=0:12, k=1:50, k=2:72, k=3:97, k=4:182, k=5:162, k=6:47, k=7:58

box                                    n min_k max_k unique shared
NORMAL_OPERATION                      20     8    10      0     20
RICH_MIXTURE                          20     6    12      0     20
LEAN_MIXTURE                          20     6     8      0     20
IGNITION_MISFIRE                      20     7    11      0     20
LEAN_MISFIRE                          20     7     9      0     20
RICH_MISFIRE                          20     7    12      0     20
EXHAUST_AIR_LEAK                      20     6    12      0     20
HIGH_COMBUSTION_TEMP                  20     9    10      0     20
CATALYST_NOT_LIGHTING_OFF             20     7    12      0     20
CATALYST_OVERWHELMED                  20     9    12      0     20
SAMPLE_INVALID                        20     5    12      0     20
TIMING_OVER_ADVANCED                  20     9    10      0     20
TIMING_RETARDED                       20     9    10      0     20
O2_SENSOR_BIASED_LOW                  20     6     7      0     20
O2_SENSOR_BIASED_HIGH                 20     6     7      0     20
WORN_ENGINE                           20     6     9      0     20
FLAT_CAMSHAFT                         20     8    10      0     20
GDI_INTAKE_VALVE_CARBON               20     6    10      0     20
VACUUM_REGULATOR_DIAPHRAGM_RUPTURE    20    10    12      0     20
GDI_HPFP_INTERNAL_SEAL_LEAK           20    10    12      0     20
WORN_VALVE_SEALS                      20     7    10      0     20
WORN_PISTON_RINGS                     20     8    10      0     20
POA_SIGNATURE                         20     8    12      0     20
CAM_TIMING_RETARDED_MAP               20     5    12      0     20
CAM_TIMING_RETARDED_MAF               20     5    12      0     20
CAM_TIMING_ADVANCED                   20     5    12      0     20
EGR_STUCK_CLOSED                      20     9    10      0     20
EGR_STUCK_OPEN                        20     7    12      0     20
VVT_FAILURE                           20     6    11      0     20
EVAP_CANISTER_SATURATED               20     8    12      0     20
EGR_DILUTION_MISFIRE                  20     8    12      0     20
INCOMPLETE_OXIDATION                  20     9    12      0     20
INCOMPLETE_COMBUSTION                 20     5    12      0     20
COOLANT_LEAK_INTERNAL                 20     5    12      0     20
```

## 4. Option rates

Match counts and rates across the same 1020 points (199 outside points raise `ValueError` in `GasReading`, 483 fail `sample_validity`, and **338** pass `sample_validity`: 327 `VALID` + 11 `EXTERNAL_O2_SUSPECT`):

- **(a) As today:** `430/1020` (**42.2%**) — inside `94/680` (13.8%), outside `336/340` (98.8%).
- **(b) Only points that pass `sample_validity`:** `145/338` (**42.9%**) — inside `74/263` (28.1%), outside `71/75` (94.7%). (Two inside points fail `sample_validity` on low triangle sum yet classify as `EXHAUST_AIR_LEAK` via `_is_low_triangle_exhaust_air_leak`.)
- **(c) (b) and unique-box only (excluding `SAMPLE_INVALID`):** `0/0` (**0.0%**) — no point has a single containing box while the 5 TBD full-envelope boxes remain in `descriptor.py`. Excluding those 5 TBD full-envelope boxes as well (`c*`): `43/66` (**65.2%**) — inside `17/40` (42.5%), outside `26/26` (100.0%).
- **(d) (b) with oracle accepting any containing box:** `279/338` (**82.5%**) — inside `208/263` (79.1%), outside `71/75` (94.7%).
- **(e) (b) with top box of `rule_engine._candidate_rank` among containing boxes:** `79/338` (**23.4%**) — inside `8/263` (3.0%), outside `71/75` (94.7%). Excluding the 5 TBD full-envelope boxes (`e*`): `101/338` (**29.9%**) — inside `30/263` (11.4%), outside `71/75` (94.7%).

Command:

```powershell
Set-Location "C:/4DApp/.agy/T-AUD-1047/labs/gaslab"
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "C:/4DApp/.agy/T-AUD-1047/harness;C:/4DApp/.agy/T-AUD-1047/labs/gaslab"
C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/t1047/lane/probe_4_option_rates.py
```

Output:

```text
Descriptor boxes (excl SAMPLE_INVALID) without ontology signature (0): []
Points raising ValueError in GasReading (excluded from sample_validity pass): 199
Points passing sample_validity (!= INVALID): 338 (VALID=327, EXTERNAL_O2_SUSPECT=11)

(a) as today                                  : all 430/1020 (42.2%) | inside 94/680 (13.8%) | outside 336/340 (98.8%)
(b) sample_validity pass only                 : all 145/338 (42.9%) | inside 74/263 (28.1%) | outside 71/75 (94.7%)
(c) (b) & unique-box (excl SAMPLE_INVALID)    : all 0/0 (0.0%) | inside 0/0 (0.0%) | outside 0/0 (0.0%)
(c*) (b) & unique-box (also excl 5 TBD env)   : all 43/66 (65.2%) | inside 17/40 (42.5%) | outside 26/26 (100.0%)
(d) (b) & oracle accepts any containing box   : all 279/338 (82.5%) | inside 208/263 (79.1%) | outside 71/75 (94.7%)
(e) (b) & top _candidate_rank (excl SI)       : all 79/338 (23.4%) | inside 8/263 (3.0%) | outside 71/75 (94.7%)
(e*) (b) & top _candidate_rank (excl SI+5TBD) : all 101/338 (29.9%) | inside 30/263 (11.4%) | outside 71/75 (94.7%)
```

## 5. Valid-point construction

Of the 34 boxes in `descriptor.py`, **15** have centroids that pass `sample_validity` (all `VALID`) and **19** have centroids that fail `sample_validity` (all failing `triangle_gate` while passing `dilution_gate`). Searching each of the 19 centroid-failing boxes on a 5-step grid per gas (`5^5 = 3125` grid points per box) finds at least one `VALID` point inside **19/19** boxes (**YES: 19, NO: 0**).

Command:

```powershell
Set-Location "C:/4DApp/.agy/T-AUD-1047/labs/gaslab"
$env:PYTHONDONTWRITEBYTECODE = "1"
$env:PYTHONPATH = "C:/4DApp/.agy/T-AUD-1047/harness;C:/4DApp/.agy/T-AUD-1047/labs/gaslab"
C:/4DApp/.venv/Scripts/python.exe C:/4DApp/recheck/scratch/t1047/lane/probe_5_valid_point_construction.py
```

Output:

```text
Boxes with centroid passing sample_validity (15):
  PASS: NORMAL_OPERATION (VALID)
  PASS: RICH_MIXTURE (VALID)
  PASS: HIGH_COMBUSTION_TEMP (VALID)
  PASS: CATALYST_NOT_LIGHTING_OFF (VALID)
  PASS: CATALYST_OVERWHELMED (VALID)
  PASS: TIMING_OVER_ADVANCED (VALID)
  PASS: TIMING_RETARDED (VALID)
  PASS: O2_SENSOR_BIASED_LOW (VALID)
  PASS: O2_SENSOR_BIASED_HIGH (VALID)
  PASS: FLAT_CAMSHAFT (VALID)
  PASS: VACUUM_REGULATOR_DIAPHRAGM_RUPTURE (VALID)
  PASS: GDI_HPFP_INTERNAL_SEAL_LEAK (VALID)
  PASS: WORN_PISTON_RINGS (VALID)
  PASS: EGR_STUCK_CLOSED (VALID)
  PASS: EGR_STUCK_OPEN (VALID)

Boxes with centroid failing sample_validity (19):
Searching 5-step grid per gas (5^5 = 3125 points/box):

LEAN_MIXTURE: YES (valid=250, ext_o2=125 / 3125) | centroid(vsum=19.30, carb=7.05, tri=INVALID, dil=True) | example: hc=0, co=0.0, co2=7.0, o2=7.375, nox=0 [vsum=14.38, carb=7.00, validity=VALID]
IGNITION_MISFIRE: YES (valid=175, ext_o2=25 / 3125) | centroid(vsum=28.00, carb=15.50, tri=INVALID, dil=True) | example: hc=1000, co=0.0, co2=8.0, o2=7.75, nox=0 [vsum=15.75, carb=8.00, validity=VALID]
LEAN_MISFIRE: YES (valid=250, ext_o2=100 / 3125) | centroid(vsum=19.10, carb=6.10, tri=INVALID, dil=True) | example: hc=200, co=0.0, co2=9.0, o2=8.5, nox=0 [vsum=17.50, carb=9.00, validity=VALID]
RICH_MISFIRE: YES (valid=200, ext_o2=0 / 3125) | centroid(vsum=29.73, carb=17.73, tri=INVALID, dil=True) | example: hc=200, co=0.45, co2=7.5, o2=7.0, nox=0 [vsum=14.95, carb=7.95, validity=VALID]
EXHAUST_AIR_LEAK: YES (valid=175, ext_o2=25 / 3125) | centroid(vsum=27.73, carb=15.72, tri=INVALID, dil=True) | example: hc=0, co=0.45, co2=8.0, o2=7.0, nox=0 [vsum=15.45, carb=8.45, validity=VALID]
SAMPLE_INVALID: YES (valid=175, ext_o2=0 / 3125) | centroid(vsum=29.50, carb=18.50, tri=INVALID, dil=True) | example: hc=0, co=0.0, co2=11.0, o2=5.5, nox=0 [vsum=16.50, carb=11.00, validity=VALID]
WORN_ENGINE: YES (valid=1100, ext_o2=0 / 3125) | centroid(vsum=13.40, carb=13.25, tri=INVALID, dil=True) | example: hc=35, co=0.1, co2=14.4, o2=0.0, nox=0 [vsum=14.50, carb=14.50, validity=VALID]
GDI_INTAKE_VALVE_CARBON: YES (valid=250, ext_o2=25 / 3125) | centroid(vsum=20.23, carb=8.22, tri=INVALID, dil=True) | example: hc=100, co=0.0, co2=8.0, o2=7.0, nox=0 [vsum=15.00, carb=8.00, validity=VALID]
WORN_VALVE_SEALS: YES (valid=1275, ext_o2=0 / 3125) | centroid(vsum=13.50, carb=13.25, tri=INVALID, dil=True) | example: hc=75, co=0.0, co2=14.0, o2=0.0, nox=0 [vsum=14.00, carb=14.00, validity=VALID]
POA_SIGNATURE: YES (valid=225, ext_o2=0 / 3125) | centroid(vsum=25.75, carb=14.75, tri=INVALID, dil=True) | example: hc=500, co=0.0, co2=10.875, o2=5.5, nox=0 [vsum=16.38, carb=10.88, validity=VALID]
CAM_TIMING_RETARDED_MAP: YES (valid=175, ext_o2=0 / 3125) | centroid(vsum=29.50, carb=18.50, tri=INVALID, dil=True) | example: hc=0, co=0.0, co2=11.0, o2=5.5, nox=0 [vsum=16.50, carb=11.00, validity=VALID]
CAM_TIMING_RETARDED_MAF: YES (valid=175, ext_o2=0 / 3125) | centroid(vsum=29.50, carb=18.50, tri=INVALID, dil=True) | example: hc=0, co=0.0, co2=11.0, o2=5.5, nox=0 [vsum=16.50, carb=11.00, validity=VALID]
CAM_TIMING_ADVANCED: YES (valid=175, ext_o2=0 / 3125) | centroid(vsum=29.50, carb=18.50, tri=INVALID, dil=True) | example: hc=0, co=0.0, co2=11.0, o2=5.5, nox=0 [vsum=16.50, carb=11.00, validity=VALID]
VVT_FAILURE: YES (valid=175, ext_o2=0 / 3125) | centroid(vsum=29.50, carb=18.50, tri=INVALID, dil=True) | example: hc=0, co=0.0, co2=11.0, o2=5.5, nox=500 [vsum=16.50, carb=11.00, validity=VALID]
EVAP_CANISTER_SATURATED: YES (valid=525, ext_o2=0 / 3125) | centroid(vsum=8.50, carb=8.25, tri=INVALID, dil=True) | example: hc=100, co=0.5, co2=13.0, o2=0.5, nox=0 [vsum=14.00, carb=13.50, validity=VALID]
EGR_DILUTION_MISFIRE: YES (valid=225, ext_o2=0 / 3125) | centroid(vsum=25.75, carb=14.75, tri=INVALID, dil=True) | example: hc=500, co=0.0, co2=10.875, o2=5.5, nox=0 [vsum=16.38, carb=10.88, validity=VALID]
INCOMPLETE_OXIDATION: YES (valid=225, ext_o2=50 / 3125) | centroid(vsum=25.25, carb=14.25, tri=INVALID, dil=True) | example: hc=200, co=0.5, co2=9.75, o2=5.5, nox=0 [vsum=15.75, carb=10.25, validity=VALID]
INCOMPLETE_COMBUSTION: YES (valid=175, ext_o2=0 / 3125) | centroid(vsum=29.50, carb=18.50, tri=INVALID, dil=True) | example: hc=0, co=0.0, co2=11.0, o2=5.5, nox=0 [vsum=16.50, carb=11.00, validity=VALID]
COOLANT_LEAK_INTERNAL: YES (valid=175, ext_o2=0 / 3125) | centroid(vsum=29.50, carb=18.50, tri=INVALID, dil=True) | example: hc=0, co=0.0, co2=11.0, o2=5.5, nox=0 [vsum=16.50, carb=11.00, validity=VALID]

Summary of centroid-failing boxes: total=19, YES=19, NO=0
```
