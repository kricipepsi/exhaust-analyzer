# DNALab root-cause simplification at `8f9e66c`

**Row:** T-AUD-1295  
**Branch:** `audit-T-AUD-fixes-20261211`  
**Census:** 29 edge cases, 18 proven, 11 unproven or already resolved.  
**Dissolved:** 5 by 3 accepted groups.  
**Net lines:** −44 across the accepted groups.  
**New FALSE-HEALTHY:** **0** in 586 corpus diagnoses, including the combined removal.

The clone remained clean. All changes below were tested in memory. No files were written.

## Rulings

1. **ACCEPT G1 — Remove both certificate overrides from the normal gas signature.** The same ordinary five-gas sample receives the same chemical classification across the tested cars. Two full-mode vacuum-leak verdicts become abstentions. Lost alternative — retain individually certified CO and lambda values as diagnostic boundaries.

2. **ACCEPT G2 — Withhold both unsupported performance percentages.** Preserve the existing severity calculation internally. The catalyst index and kinetic loss percentage become unavailable, including on vehicles with known cylinder counts. Lost alternative — preserve the percentages where the decoder supplies enough metadata to calculate them.

3. **ACCEPT G3 — Apply the technician’s rejection of a HIGH decode at the VIN lookup.** Preserve PARTIAL decodes and remove redundant acceptance checks. Lost alternative — replace every unaccepted VIN with the fallback VIN. That approach discarded useful PARTIAL information in the control probes.

4. **REJECT G4 — Delete the blanket C6 sensor-rule boost.** The deletion created three new false-healthy results. One revision prevented those green results but still displaced twelve correct-family verdicts per mode, including promotions to unrelated mechanical and catalyst faults. Lost alternative — accept those costs to remove one scoring branch.

5. **Keep the remaining equipment and contract findings separate.** A database assumption, an incompatible ingestion schema and a missing form gate require different remedies. Their common association with DNA does not establish a shared removable cause.

## Baseline

| Measurement | Result |
|---|---:|
| Commit | `8f9e66cfe1e6286e5be983554b961acf05d9e640` |
| Non-test Python files | 3 |
| Physical lines | 169 |
| Radon source lines | 86 |
| Logical lines | 65 |
| Diagnostic rules owned by DNALab | 0 |
| Diagnostic thresholds owned by DNALab | 0 |
| Radon complexity C or higher | 0 |
| Viable petrol v7 cases | 293 |
| Basic + full diagnoses | 586 |
| Exceptions | 0 |
| Basic expected-family matches | 238/293 |
| Full expected-family matches | 235/293 |
| Lab pytest | NOT RUN — read-only task instruction |

### Package measurements

| File | LOC | SLOC | Maximum complexity | `T-AUD-` marker lines |
|---|---:|---:|---:|---:|
| `assembly.py` | 48 | 22 | 4 | 0 |
| `models.py` | 108 | 60 | 3 | 0 |
| `__init__.py` | 13 | 4 | ABSENT — no functions | 0 |

DNALab’s entry point is `build_vehicle_dna()` at `assembly.py:14`. Wired calls it at `composition.py:191` when triage is complete. Incomplete triage takes the direct VIN decode at line 188.

The important simplification opportunities are downstream of that assembly.

### Measurement method

- Used the requested interpreter with `-B`, stdin and `PYTHONDONTWRITEBYTECODE=1`.
- Loaded the clone through `base1224/tree.py`. `tree.check()` reported 78 loaded modules and no mixed tree.
- Reused `fullbase.PART`, `fullbase.FULL` and `vinlab_opus/v_form.py`.
- Copied the operative `v7_impact.py` loop into stdin. Basic used each row’s VIN. Full used `VF7SA5FR8AW511081`.
- Used the existing DNALab probe’s YAML text cache with a deep copy on every read. The initial uncached baseline independently returned the same family counts.
- Compared fault code and abstention for verdict movement, with severity checked separately for false-healthy.
- Ran every group from its own baseline and repeated the comparisons in fresh processes.

A green result means `NF-001`, `NF-002` or `OPTIMAL_HEALTH` together with `OPTIMAL_HEALTH` severity. A new false-healthy requires a non-`no_fault` expected family.

## Groups

All paths in the diffs are relative to `repo/`.

| Group | Class | Cause | Members | Removal | Probes | v7 moved basic/full | New FH | Pytest | Net lines |
|---|---|---|---|---|---|---:|---:|---|---:|
| G1 ACCEPT | UNSOURCED-EDGE | `gaslab/rule_engine.py:182–194` | 1167, 1219 | Delete certificate overrides | PASS | 0/2 | 0 | NOT RUN | −30 |
| G2 ACCEPT | UNKNOWN-AS-VALUE | `power_loss_analytics.py:236–252`, `composition.py:588` | 1220, 1221 | Withhold percentages | PASS | 0/0 | 0 | NOT RUN | −13 |
| G3 ACCEPT | DUPLICATE-OWNER | `app.py:343–409`, `ui_payload.py:1071` | 1204 | Reuse accepted decode state | PASS | 0/0 | 0 | NOT RUN | −1 |
| G4 REJECT | INDISTINGUISHABLE | `integration_shim.py:1454–1455` | 1224 | Delete C6 boost, revise abstention | Member PASS, corpus cost | 12/12 | 0 after revision | NOT RUN | −1 excluded |

### Corpus comparison

| Run | Basic right family | Full right family | Basic moved | Full moved | New FH basic/full |
|---|---:|---:|---:|---:|---:|
| Baseline | 238 | 235 | — | — | — |
| G1 | 238 | 237 | 0 | 2 | 0/0 |
| G2 | 238 | 235 | 0 | 0 | 0/0 |
| G3 | 238 | 235 | 0 | 0 | 0/0 |
| G4 deletion | 226 | 223 | 12 | 12 | **3/0** |
| G4 revision | 226 | 223 | 12 | 12 | 0/0 |
| **G1 + G2 + G3** | **238** | **237** | **0** | **2** | **0/0** |

All corpus runs completed without exceptions.

## Shared inline member-probe script

The following is the common setup for the group probes. Run from `C:/4DApp` using the requested stdin interpreter. The group snippets below use this setup and the corresponding in-memory function replacement.

```python
import sys
from pathlib import Path
from types import SimpleNamespace
from contextlib import nullcontext

S = Path("recheck/scratch")
root = Path("repo").resolve().as_posix()
sys.path[:0] = [
    str(S / "base1224"),
    str(S / "vinlab_opus"),
]
import tree
tree.use(root)
sys.argv = ["audit", root]

import fullbase as fb
import v_form as vf
import ui_payload as u
from wired import composition as c
import gaslab.rule_engine as ge
import registry.integration_shim as shim
from comlab.analytics.power_loss_analytics import PowerLossAnalytics

N = ""
H = "SHHFK276Z6U123456"
CIT = "VF7SA5FR8AW511081"
SU = "JF1GG9LK43G020691"
OP = "SEDGM5EPZ9A123456"
Z = "SEDJA685Z3A123456"
K = "7FAEP335Z1A123456"
LO = "LJULNBBLZXA123456"
J = "1C3ANE9L34X009518"
BMW = "VBANE535Z5A123456"

FF = fb.GROUPS["dtc section, no codes, MIL off, FF idle"]

def dt(code):
    return dict(FF, dtc_confirmed=code)

def gas(*values):
    keys = "hc co co2 o2 nox".split()
    out = {"gas_" + k + "_high": None for k in keys}
    out["gas_lambda_measured"] = None
    out.update(zip(("gas_" + k for k in keys), values))
    return out

rich = gas(250, 4.0, 12.6, .3, 20)
maf = dict(
    maf_actual_calc_delta_pct_idle=-25,
    maf_actual_calc_delta_pct_2500=-25,
)

def probe(vin, options=None, full=False, off=False):
    vehicle = (
        dict(vin=vin, dna_module=True,
             use_decoded_dna=False, vin_confidence="NONE")
        if off else vf.car(vin)[0]
    )
    w = {
        **(fb.FULL if full else fb.PART),
        **vehicle,
        **(options or {}),
    }
    assert not u.validate_widgets(w), u.validate_widgets(w)
    raw = u.build_diagnose_payload(w)
    states, metadata, sensors = [], [], set()
    process = c.process
    aggregate = c.LabPipelineAggregator.process
    sensor = shim._sensor_dynamics_state

    def gas_spy(*args, **kwargs):
        result = process(*args, **kwargs)
        states.append((
            result.chemical_state.value,
            round(result.lambda_chem, 4),
        ))
        return result

    def request_spy(self, request):
        metadata.append((
            request.metadata.cylinder_count_decoded,
            request.downstream_o2_present,
        ))
        return aggregate(self, request)

    def sensor_spy(obs):
        result = sensor(obs)
        sensors.add(getattr(result, "value", None))
        return result

    c.process = gas_spy
    c.LabPipelineAggregator.process = request_spy
    shim._sensor_dynamics_state = sensor_spy
    try:
        d = c.diagnose(raw)
        v = d.diagnostic_verdict
        p = d.performance_analytics
        return (
            *states[-1], v.fault_code,
            round(v.confidence_score, 2), v.abstained,
            str(p.severity_level),
            p.kinetic_power_loss_pct,
            p.catalyst_efficiency_index_pct,
            *metadata[-1],
            raw["obd"].get("maf_actual_calc_delta_pct_idle"),
            sensors,
            str(d.execution_meta.vin_confidence),
        )
    except Exception as exc:
        return type(exc).__name__, str(exc)[:100]
    finally:
        c.process = process
        c.LabPipelineAggregator.process = aggregate
        shim._sensor_dynamics_state = sensor

print("tree", tree.check(root))
```

The baseline PART sample uses idle HC 15 ppm, CO 0.05%, CO₂ 15.2%, O₂ 0.2%, NOx 20 ppm and a measured lambda of 1.0, with the corresponding five-gas high-idle sample from `fullbase.py`.

---

## G1 — Remove certificate values from the normal-operation window

**ACCEPT — T-AUD-1167 and T-AUD-1219**

### Cause

`_coc_adjust_normal_bounds()` first narrows the generic lambda interval around a certificate target. It then replaces the Euro-scaled CO ceiling with the vehicle’s `co_low_idle`.

The measured chemical lambda of the base sample is **1.0073**.

| Vehicle | Certificate CO | Target lambda | Baseline chemical state | After |
|---|---:|---:|---|---|
| No VIN | ABSENT | ABSENT | NORMAL_OPERATION | NORMAL_OPERATION |
| Citroën | .500 | 1.000 | TIMING_RETARDED | NORMAL_OPERATION |
| Subaru | .300 | 1.000 | TIMING_RETARDED | NORMAL_OPERATION |
| A14NET | .008 | 1.000 | TIMING_RETARDED | NORMAL_OPERATION |
| Z18XER | .010 | 1.002 | TIMING_RETARDED | NORMAL_OPERATION |
| K20A2 | .008 | 1.002 | TIMING_RETARDED | NORMAL_OPERATION |
| 2ZZ-GE | .020 | 1.000 | TIMING_RETARDED | NORMAL_OPERATION |
| Honda R18A2 | .200 | 1.006 | NORMAL_OPERATION | NORMAL_OPERATION |
| BMW | — | — | TIMING_RETARDED | NORMAL_OPERATION |

The PART and FULL repetitions gave the same before/after chemical classifications.

The intermediate signature probe printed:

```text
Citroën  generic [.97,1.03] -> [.995,1.005] CO max .500
A14NET   generic [.97,1.03] -> [.995,1.005] CO max .008
K20A2    generic [.97,1.03] -> [.997,1.007] CO max .008
Honda    generic [.97,1.03] -> [1.001,1.011] CO max .200
```

**NEEDS SOURCE:** Treating the certificate measurement as an upper diagnostic boundary, the ±.005 diagnostic interval and the exact retained general calibration have not been independently established from a primary document in this run. The proposed removal introduces no new domain number.

### Unified diff

```diff
--- a/labs/gaslab/gaslab/rule_engine.py
+++ b/labs/gaslab/gaslab/rule_engine.py
@@ -164,17 +164 @@
-    """Return NORMAL_OPERATION signature bounds adjusted for per-vehicle CoC targets.
-
-    Both CoC overrides apply only when ``dna.confidence == "HIGH"`` (GAS_VOCABULARY §11; T-GASA-6).
-
-    When ``target_lambda_v112`` is present, the λ window is centered on
-    ``v112 ± 0.005`` (clamped to a sane floor/ceiling). When absent, the
-    generic ±0.005 window is kept.
-
-    When ``co_low_idle`` is present, the CO max uses the per-vehicle CoC
-    limit instead of the Euro-scaled idle ceiling (``_euro_thresholds``), which always replaces the
-    ontology maximum (T-GASA-18).
-
-    Source: ``GAS_VOCABULARY §11``; clamp limits GASWIKI-06A / GASWIKI-05 (F-C2-15).
-    """
-    _LAMBDA_FLOOR = 0.90   # wiki: GASWIKI-06A §FAULT_VACUUM_REGULATOR_DIAPHRAGM_RUPTURE — λ < 0.90 (CO ~3 %) is a gross rich fault (T-GASA-12, T-AUD-629)
-    _LAMBDA_CEILING = 1.15  # wiki: GASWIKI-05 §FAULT_LEAN_MISFIRE — λ > 1.15 is lean misfire (T-GASA-12)
-
+    """Use the ontology lambda range and the Euro idle CO ceiling."""
@@ -182,7 +165,0 @@
-    high = dna.confidence == "HIGH"  # vocab: GAS_VOCABULARY §11 — per-vehicle bounds override only at HIGH (T-GASA-6, F-C2-8)
-    if high and dna.target_lambda_v112 is not None:
-        lo = max(dna.target_lambda_v112 - 0.005, _LAMBDA_FLOOR)  # vocab: GAS_VOCABULARY §3
-        hi = min(dna.target_lambda_v112 + 0.005, _LAMBDA_CEILING)  # vocab: GAS_VOCABULARY §3
-        if lo <= hi:  # target outside the clamp inverts the window: keep the generic one (T-AUD-673 D17)
-            adjusted["lambda"] = {"min": lo, "max": hi}
-        # wiki: GAS_WIKI §4.7 — CoC certified window [v112 - 0.005, v112 + 0.005]
@@ -192,3 +168,0 @@
-    if high and dna.co_low_idle is not None:  # vocab: GAS_VOCABULARY §11
-        adjusted["co"]["max"] = dna.co_low_idle
-        # vocab: GAS_VOCABULARY §10.2 normal_with_cat — CO ceiling per CoC limit
@@ -292,4 +265,0 @@
-
-    When *dna* carries per-vehicle CoC targets, NORMAL_OPERATION bounds are
-    tightened or loosened before matching so the per-vehicle baseline determines
-    what counts as normal.
```

### Member probe

```python
def g1_members():
    for v in (N, CIT, SU, OP, Z, K, LO, H, BMW):
        print(v[:7], probe(v)[:4], probe(v, full=True)[:4])
    for v in (N, CIT, SU, OP, Z, K, LO):
        print("P0011", v[:7], probe(v, dt("P0011"))[:6])

def normal_bounds(signature, dna):
    adjusted = dict(signature)
    adjusted["co"] = dict(signature.get("co", {}))
    adjusted["co"]["max"] = ge._euro_thresholds(dna).co_idle_ceiling
    return adjusted

original = ge._coc_adjust_normal_bounds
g1_members()
ge._coc_adjust_normal_bounds = normal_bounds
g1_members()
# Run patched corpus here.
ge._coc_adjust_normal_bounds = original
```

### Measured outputs

```text
Base samples:
  All tested PART/FULL -> NORMAL_OPERATION, NF-001 .93

P0011, six affected HIGH VINs:
  before TIMING_RETARDED CT-007 .90
  after  NORMAL_OPERATION OPTIMAL_HEALTH .00
         abstained=True severity=NOT_ASSESSED

No-VIN P0011 control:
  NORMAL_OPERATION OPTIMAL_HEALTH .00
  abstained=True severity=NOT_ASSESSED
```

The older report’s `CT-005 .85` control did not reproduce on this commit. Cam-direction identification remains outside this removal.

### Corpus and complexity

- Basic moved 0, right family 238 → 238.
- Full moved 2, both expected `no_fault`, right family 235 → 237.
- `CSV-068` and `YAML-CSV68` changed from `VL-002 .75` to abstention with `NOT_ASSESSED`.
- `PDF-HI-005` and `PDF-HI-010` changed severity from `NOT_ASSESSED` to `OPTIMAL_HEALTH`. Both are labelled `no_fault`.
- Four `ecu_fault` cases retained `EF-004`, confidence 1.00 → .95.
- New FALSE-HEALTHY 0.
- Radon `_coc_adjust_normal_bounds` **6 → 1**.
- Net **−30 lines**.

The two severity changes are a cost to review independently of the verdict-movement count.

---

## G2 — Withhold unsupported performance percentages

**ACCEPT — T-AUD-1220 and T-AUD-1221**

### Cause

`composition.py:588` replaces an unknown cylinder count with four. The request already carries a separate nullable `cylinder_count_decoded` field.

`power_loss_analytics.py:236–245` calculates catalyst efficiency using assumed engine-out concentrations when the downstream sensor is present.

A five-gas tailpipe sample alone cannot identify conversion efficiency. The conversion fraction requires an upstream reference or an equivalent independently established measurement.

**DISPUTE:** `power_loss_analytics.py:5–10,55–60,238–245` presents a conversion index derived from assumed upstream concentrations. Rear-sensor presence does not supply the missing upstream CO and HC concentrations.

**NEEDS SOURCE:** The engine-out constants, conversion weights and kinetic-loss scaling factors used by the current estimator.

### Unified diff

```diff
--- a/labs/comlab/comlab/analytics/power_loss_analytics.py
+++ b/labs/comlab/comlab/analytics/power_loss_analytics.py
@@ -201,3 +201 @@
-          - catalyst_efficiency_index_pct from CO/HC conversion ratios —
-            only when downstream_o2_present == True AND has_catalyst == True;
-            else None (de-cat vehicles cannot produce a meaningful CHI)
+          - catalyst_efficiency_index_pct unavailable without a pre-cat sample
@@ -236,11 +233,0 @@
-        # -- catalyst efficiency (gated on downstream O2 presence + catalyst present) --
-        # no wiki source (cited O2_MODEL_STRATEGY.md does not exist; T-AUD-745) — de-cat vehicles have no catalyst to measure
-        if downstream_o2_present and has_catalyst:
-            cat_idx = self.calculate_catalyst_health_index(
-                gas_co=gas.gas_co,
-                gas_hc=float(gas.gas_hc),
-                pre_cat_lambda=gas.lambda_chem,  # lld: §7 — pre-cat λ ≈ gas chemistry λ
-            )
-        else:
-            cat_idx = None  # lld: §7 — no downstream O2 or de-cat → cannot compute
-
@@ -251,2 +238,2 @@
-            kinetic_power_loss_pct=power_loss,
-            catalyst_efficiency_index_pct=cat_idx,
+            kinetic_power_loss_pct=None,
+            catalyst_efficiency_index_pct=None,
```

### Member probe

```python
def g2_members():
    for v, opts in (
        (H, {}),
        (H, dict(gas_co=.15)),
        (H, dt("P0420")),
        (N, dict(active_downstream_o2_present=True,
                 pid13_b1s1=True, pid13_b1s2=True,
                 obd_downstream_o2_v=None)),
        (N, dict(active_downstream_o2_present=True,
                 pid13_b1s1=True, pid13_b1s2=True,
                 obd_downstream_o2_v=.65)),
        (N, rich),
        ("WVWZZZ1KZAP123456", rich),
        (H, rich),
        (J, rich),
    ):
        print(v[:7], probe(v, opts)[2:10])

# Execute the replacement compute() from the diff in memory.
import ast
import comlab.analytics.power_loss_analytics as pl

path = Path(root) / "labs/comlab/comlab/analytics/power_loss_analytics.py"
src = path.read_text(encoding="utf-8-sig").splitlines()
src[250:252] = [
    "            kinetic_power_loss_pct=None,",
    "            catalyst_efficiency_index_pct=None,",
]
del src[235:246]
src[200:203] = [
    "          - catalyst_efficiency_index_pct unavailable without a pre-cat sample"
]
node = next(n for n in ast.walk(ast.parse("\n".join(src)))
            if isinstance(n, ast.FunctionDef) and n.name == "compute")
ns = {}
exec(compile(ast.Module(body=[node], type_ignores=[]),
             str(path), "exec"), vars(pl), ns)

original = PowerLossAnalytics.compute
g2_members()
PowerLossAnalytics.compute = ns["compute"]
g2_members()
# Run patched corpus here.
PowerLossAnalytics.compute = original
```

### Measured outputs

| Input | Baseline power loss | Baseline catalyst index | Patched percentages | Verdict retained |
|---|---:|---:|---|---|
| HIGH Honda base | 0.3% | 74.9% | N/A, N/A | NF-001 .93 |
| Honda CO .15 | 0.9% | 28.2% | N/A, N/A | NF-001 .93 |
| Honda P0420 | 0.3% | 74.9% | N/A, N/A | CF-001 1.00 |
| Basic B1S2, blank voltage | 0.3% | N/A | N/A, N/A | NF-001 .93 |
| Basic B1S2, .65 V | 0.3% | 74.9% | N/A, N/A | NF-001 .93 |
| Rich, no VIN | 24.0% | N/A | N/A, N/A | RM-001 1.00 |
| Rich, zero-cylinder PARTIAL | 24.0% | N/A | N/A, N/A | RM-001 1.00 |
| Rich, four cylinders | 24.0% | 0.0% | N/A, N/A | RM-001 1.00 |
| Rich, six cylinders | 16.0% | N/A | N/A, N/A | RM-001 1.00 |

The zero-cylinder control is `WVWZZZ1KZAP123456`. Its decoded count reached COMLab as `None`.

The PID $13 presence discrepancy remains observable in the request. The unsupported displayed percentage no longer depends on it. Repairing the separate presence contract is outside this diff.

### Corpus and complexity

- Basic and full moved 0.
- Every recorded corpus result retained its original code, family, confidence, abstention and severity.
- New FALSE-HEALTHY 0.
- Radon `compute` **4 → 2**.
- Net **−13 lines**.

The existing `calculate_catalyst_health_index()` helper remains in the source. Its removal and any public API consequences were not proven here.

---

## G3 — Make rejection of a HIGH decode authoritative

**ACCEPT — T-AUD-1204**

### Cause

`app.py:344` records the checkbox selection. `app.py:383–404` changes the widgets accordingly. `ui_payload.py:1071` still forwards the original VIN. `composition.py:188–193` decodes it again.

The full-mode decision therefore has two owners.

### Rejected first attempt

```diff
--- a/apps/ui/ui_payload.py
+++ b/apps/ui/ui_payload.py
@@ -1071 +1070,0 @@
-    raw_inputs["vin"] = vin if vin else "UNKNOWNVIN0000000"
@@ -1110,0 +1110 @@
+    raw_inputs["vin"] = vin if is_high_decode else "UNKNOWNVIN0000000"
```

This passed the unchecked HIGH member probes and moved no v7 verdicts. Two PARTIAL controls exposed the cost:

| Control | Before | First attempt |
|---|---|---|
| 2000 Volkswagen, upstream .65 V | SF-001 .95 warning | Green abstention |
| 2004 Chrysler, rich sample, six cylinders | 16.0% | 24.0% |

The v7 adapter bypasses the form, so an unchanged corpus cannot establish this form change’s correctness.

### Accepted unified diff

```diff
--- a/apps/ui/app.py
+++ b/apps/ui/app.py
@@ -344,0 +345,2 @@
+                        if not use_decoded_dna:
+                            vin_input = ""
@@ -348 +349,0 @@
-                        use_decoded_dna = False
@@ -352 +352,0 @@
-                    use_decoded_dna = False
@@ -355 +354,0 @@
-                    use_decoded_dna = False
@@ -409 +408 @@
-    if dna_module and use_decoded_dna and dna and vin_confidence == "HIGH":
+    if vin_confidence == "HIGH":
```

`use_decoded_dna` is already initialized to `False` at line 322. The accepted architecture and confidence are established at lines 383–404.

### Member probe

The probe executes the actual VIN lookup and hardware-gate source blocks with controlled widget returns, then passes their output through the real payload builder and `diagnose()`.

```python
def build_gate(patched):
    path = Path(root) / "apps/ui/app.py"
    source = path.read_text(encoding="utf-8-sig").splitlines()
    if patched:
        source[408] = '    if vin_confidence == "HIGH":'
        for line in (355, 352, 348):
            source[line - 1] = None
        source[343] += (
            "\n                        if not use_decoded_dna:"
            '\n                            vin_input = ""'
        )

    def code(rows):
        return "\n".join(x for x in rows if x is not None)

    compile(code(source), str(path), "exec")
    body = (
        "def gate(st,dna_module,pid13_values,basic_o2_label):\n"
        + code(source[320:357] + source[382:409])
        + """
        return vin_input,use_decoded_dna,vin_confidence,True
    return vin_input,use_decoded_dna,vin_confidence,False"""
    )
    ns = {
        **vars(u),
        "decode_vehicle": c.decode_vehicle,
        "YearOutOfScopeError": ValueError,
    }
    exec(body, ns)
    return ns["gate"]

def g3_members(gate):
    for vin, accept, opts in (
        (SU, False, {
            **gas(300, .2, 14, .8, 25),
            "gas_lambda_measured": 1.02,
        }),
        (CIT, False, dict(obd_engine_rpm=6700)),
        (H, False, {}),
        (J, False, rich),
        ("WVWZZZ3BZYP123456", False,
         dict(obd_upstream_o2_val=.65)),
        (CIT, True, {}),
        (SU, True, {}),
        (H, True, {}),
    ):
        nop = lambda *a, **k: None
        st = SimpleNamespace(
            expander=lambda *a, **k: nullcontext(),
            text_input=lambda *a, **k: vin,
            checkbox=lambda *a, **k: accept,
            info=nop, success=nop, warning=nop,
        )
        sent, accepted, conf, visible = gate(
            st, True, {}, next(iter(u.UPSTREAM_O2_BASIC_CHOICES))
        )
        assert (accepted, visible) == (accept, accept)
        print(vin[:5], bool(sent), conf,
              probe(sent, opts, off=not accept)[:10])

g3_members(build_gate(False))
g3_members(build_gate(True))
```

### Measured outputs

| Member | Before | After |
|---|---|---|
| Subaru unchecked, HC 300 | EGR_STUCK_OPEN, MF-008 .90 | UNCLASSIFIED, abstained, NOT_ASSESSED |
| Citroën unchecked, 6700 rpm | `PIDValidationError` | NORMAL_OPERATION, NF-001 .93 |
| Honda unchecked | HIGH, catalyst 74.9% | NONE, catalyst N/A |
| Chrysler PARTIAL, rich | Six cylinders, 16.0% | Six cylinders, 16.0% |
| Volkswagen PARTIAL, .65 V | SF-001 .95 | SF-001 .95 |
| Citroën, Subaru and Honda accepted | HIGH, overrides visible | HIGH, overrides visible |

The Citroën exception previously read:

```text
engine_rpm 6700 exceeds DNA rated_rpm 6000 * 1.05 = 6300.0
```

The patched unchecked case matches the no-VIN control. The separate accepted-HIGH RPM validation defect remains T-AUD-1173.

### Corpus and complexity

- Basic and full moved 0.
- New FALSE-HEALTHY 0.
- Radon module-level complexity **108 → 106**.
- Net **−1 line**.

This proof used the real source blocks with controlled Streamlit widget returns. It did not run a complete Streamlit AppTest session.

---

## G4 — Remove the C6 blanket sensor boost

**REJECT — T-AUD-1224, overlapping T-AUD-1270**

### Cause

`integration_shim.py:902–908` identifies `MAF_UNDERREAD`. At lines 1373–1377 that state shares a decisive flag with an O₂ response fault.

Lines 1454–1455 boost four unlike sensor rules together:

| Rule | Actual rule description |
|---|---|
| SF-001 | Upstream O₂ slow or biased high |
| SF-002 | Upstream O₂ slow or biased low |
| SF-005 | MAP calibration drift |
| SF-008 | Perception contradiction with trim response |

A MAF discrepancy alone does not establish any of these specific fault directions.

### First removal

```diff
--- a/labs/comlab/registry/integration_shim.py
+++ b/labs/comlab/registry/integration_shim.py
@@ -1454,2 +1453,0 @@
-            if rule.rule_id in ["SF-005", "SF-008", "SF-001", "SF-002"]:
-                return _override_boost(rule, obs)
```

Measured new false-healthy in basic mode:

```text
EXT-230
YAML-CSV25
YAML-TC46
```

The no-VIN MAF member also became a green abstention.

### Revision — rejected

```diff
--- a/labs/comlab/registry/integration_shim.py
+++ b/labs/comlab/registry/integration_shim.py
@@ -1323,0 +1324 @@
+        and _sensor_dynamics_state(obs) in (None, SensorDynamicsState.SENSOR_HEALTH_UNPROVEN_ABSTAIN)
@@ -1454,2 +1454,0 @@
-            if rule.rule_id in ["SF-005", "SF-008", "SF-001", "SF-002"]:
-                return _override_boost(rule, obs)
```

### Member probe

```python
import ast

def replace_function(module, source, name):
    node = next(
        n for n in ast.walk(ast.parse("\n".join(source)))
        if isinstance(n, ast.FunctionDef) and n.name == name
    )
    ns = {}
    exec(compile(ast.Module(body=[node], type_ignores=[]),
                 module.__file__, "exec"), vars(module), ns)
    setattr(module, name, ns[name])

def g4_members():
    for vin in (N, CIT, SU, H, OP, BMW):
        for full in (False, True):
            result = probe(vin, maf, full)
            print(vin[:5], full, result[2:6], result[10:12])

path = Path(shim.__file__)
source = path.read_text(encoding="utf-8-sig").splitlines()
score = shim._score_rule
healthy = shim._reads_healthy

g4_members()

deletion = source.copy()
del deletion[1453:1455]
replace_function(shim, deletion, "_score_rule")
g4_members()
# Compare deletion corpus against baseline here.

revision = deletion.copy()
revision.insert(
    1323,
    "        and _sensor_dynamics_state(obs) in "
    "(None, SensorDynamicsState.SENSOR_HEALTH_UNPROVEN_ABSTAIN)"
)
replace_function(shim, revision, "_reads_healthy")
g4_members()
# Compare revision corpus against baseline here.

shim._score_rule = score
shim._reads_healthy = healthy
```

### Measured outputs

All six VIN configurations, on PART and FULL:

```text
Before:
  delta=-25.0
  C6=MAF_UNDERREAD
  SF-001 .95 WARNING_DEGRADED_PERFORMANCE

Revision:
  delta=-25.0
  C6=MAF_UNDERREAD
  OPTIMAL_HEALTH .00 abstained=True NOT_ASSESSED
```

The revision passed those twelve member probes.

### Corpus cost

Every moved case belongs to expected family `sensor_fault`.

| Transition from SF-001 | Basic | Full |
|---|---:|---:|
| Abstention | 8 | 7 |
| CF-002 | 2 | 2 |
| MW-005 | 1 | 1 |
| MF-003 | 1 | 1 |
| NS-004 | 0 | 1 |
| **Total** | **12** | **12** |

Examples:

```text
era2_012  SF-001 -> MW-005
CASE-014  SF-001 -> CF-002
CASE-045  SF-001 -> MF-003
EXT-229   SF-001 -> CF-002
```

The revision restored zero new false-healthy, but the competing unrelated fault winners remain.

- Radon `_score_rule` 92 → 91.
- Radon `_reads_healthy` 7 → 8.
- Net complexity reduction 0.
- Net lines −1, excluded from the accepted total.

Keep T-AUD-1224 and T-AUD-1270 open. The measured result supports a direction-neutral outcome for decisive sensor discrepancies. This run does not establish a new rule or threshold.

---

## Edge cases with no group

The census treats the separate PID $13 contract as a finding even though its visible consequence is addressed by G2. D12 is split between its EGR and induction mechanisms. Overlapping ledger references are counted once.

### Proven, retained separately

| Row or source | Decisive evidence and cause | Ruling |
|---|---|---|
| 1218, Opus D1 | `rule_engine.py:275–278,336–347`. Honda and Citroën CO .90 → .91 changed NORMAL_OPERATION to EVAP_CANISTER_SATURATED, RM-005 .90. NOx 100 → 101 did the same. | Keep. Gas-signature overlap needs its own removal proof. |
| 1222, Opus D5 | `models.py:54`, `ingestion.py:91,141,537`. Six real DNALab envelopes failed validation on `session_id` and missing `vin_dna.model`. | Keep. Dead Wired route established, public ingestion removal unproven. |
| 1193, Opus D7 | `integration_shim.py:1827` and rich-mixture registry. P0087 returned RM-004 .85 on Honda, A14NET and no VIN. | Keep equipment-evidence row. |
| 1174, Opus D8 | `perception_contradiction.py:200,217`. At .65 V, Volkswagen 2000 returned SF-001 .95 and 2001 returned green abstention. | Keep. Era-specific tolerance requires its own evidence. |
| 1208, Opus D11 | `app.py:409–427`, `ui_payload.py:1111–1118`. Basic mode has no de-cat control. The referenced gas sample returned CF-004 .80. | Keep basic-mode equipment declaration. |
| 1166/1209, Opus D12a | `decoder.py:418`. HC 100, CO .2, CO₂ 14, O₂ .8, NOx 25 returned BMW MF-008 .90 and Citroën UNCLASSIFIED. | Keep. The equipment assumption affects the winner. Actual fitment NEEDS SOURCE. |
| 1223, Astra D02 | `app.py:735–746`, `ui_payload.py:1231–1236`. Citroën `has_maf_sensor=False`, deltas −25 reached COMLab, NF-001 .93 → SF-001 .95. | Keep hardware gate. The G4 removal does not reject incompatible evidence. |
| 1220, Astra D05 | `composition.py:253–257`. Checked B1S2 with blank voltage reached COMLab as `False`. With .65 V it reached COMLab as `True`. | G2 removes the displayed consequence. Keep presence semantics separate if a consumer requires them. |
| 1217, Astra D07 | `decoder.py:530–554`. Read-only `engine_ref` query returned N52B30 flags `0,0`. `WBANE5350A1234567` decoded both sensors `True`. | Keep UNKNOWN-AS-VALUE. Actual hardware NEEDS SOURCE. |
| 1173 | `pid_ingestion_validator.py:331`. Accepted Citroën HIGH at 8000 rpm raised `PIDValidationError`. | Keep. G3 only addresses rejected decodes. |
| 1200, compare side observation | `integration_shim.py:1532` and EF-003 registry. P0128 or P0113 with zero freeze-frame MAF produced EF-003 .80. No-code zero-MAF control returned NF-001. | Keep existing DTC evidence row. |
| 1232 | `ui_payload.py:1078`. DNA off, Tier 1 blank and “Won't start” produced no triage and NF-001 .93 green. | Keep existing false-healthy row. Separate symptom ownership. |

### Inline probes for retained findings

```python
# De-cat signature discontinuities.
for v in (H, CIT):
    for hc, co, o2, nox in (
        (110, .90, .5, 60),
        (110, .91, .5, 60),
        (110, .70, .5, 100),
        (110, .70, .5, 101),
        (200, .40, .5, 60),
        (110, .40, .7, 60),
    ):
        print(v[:4], probe(v, dict(
            gas(hc, co, 14, o2, nox),
            override_de_cat=True,
        ))[:6])

# Real DNALab envelopes against the COMLab mirror.
import dnalab
from comlab.schemas.ingestion import VehicleDNA as Mirror

triage = dict(
    tier_1="rough_idle_shudder",
    tier_2="constant_vibration_shudder",
    occurs_during="always",
    engine_state="running",
    load_state="idle",
)
for v in (SU, CIT, H, "WVWZZZ1KZAP123456", J,
          "1HGCM82633A004352"):
    payload = dnalab.build_vehicle_dna(v, triage).to_json_payload()
    try:
        Mirror.model_validate(payload)
        print("PASS", v[:4])
    except Exception as exc:
        print(v[:4], [
            (e["loc"], e["type"]) for e in exc.errors()
        ][:4])

# Other existing findings.
for v in (H, OP, N):
    print(v[:4], probe(v, dt("P0087"))[:6])

for v in ("WVWZZZ3BZYP123456", "WVWZZZ3BZ1P123456"):
    print(v[:10], probe(v, dict(obd_upstream_o2_val=.65))[:6])

for v in (BMW, CIT):
    print(v[:4], probe(v, gas(100, .2, 14, .8, 25))[:6])

print(probe(N, gas(110, .7, 14.2, .5, 60))[:6])
print(probe(CIT, dict(obd_engine_rpm=8000))[:6])
print(probe(N, dt("P0128"))[:6])
print(probe(N, dict(FF, ff_maf_gps=0))[:6])
print(probe(N, dict(triage_engine_state="Won't start"))[:6])
```

### VehicleDNA contract evidence

```text
Subaru    session_id uuid_parsing, vin_dna.model missing
Citroën   session_id uuid_parsing, vin_dna.model missing
Honda     session_id uuid_parsing, vin_dna.model missing
Golf      same, plus displacement and cylinder validation
Chrysler  same, plus Euro category validation
Accord    same, plus displacement and cylinder validation
```

`wiki/10_vehicle_dna_envelope.md:83–92` describes the whole envelope ingestion path as live.

Wired actually constructs `OrchestratorInboundRequest(metadata=...)` at `composition.py:259–260`. COMLab still implements an alternative `vehicle_dna` ingestion contract, including metadata derivation and consistency validation. The six failures establish incompatibility. They do not establish that deleting that alternative API is harmless for every consumer.

### UNPROVEN or already resolved

| Source | Current evidence | Ruling |
|---|---|---|
| Opus D6 / Astra D06 | EJ20 VINs decoded two banks and one bank respectively. The two BMW controls decoded one bank. | NEEDS SOURCE for actual diagnostic bank layouts. Retain Q10. |
| Opus D9 / 1137 | De-cat, P0420 and P2096 now returned abstention with NOT_ASSESSED on the two replayed vehicles. | Previous EL-002 failure absent. Close this evidence instance. |
| Opus D10 / 1150 | Basic B2S1 with missing bank-2 trims now returned two validation issues before diagnosis. | Previous downstream failure absent. Close this evidence instance. |
| Opus D12b / 1210 | Unknown induction can decode as naturally aspirated. The exact turbo-equipped variant was not independently established. | NEEDS SOURCE. Keep induction row. |
| Opus D13 | Wideband simulation special case has no independently reproduced harmful DNA outcome in this run. | Retain prior DROP. |
| Opus D14 | A stored MAF code conflicts with inferred MAP-only equipment. | Retain prior DROP. |
| Opus D15 | Invalid symptom pair is refused upstream by the form. | Unreachable member. DROP. |
| Opus D16 | Caller-supplied non-UTC timestamp has no identified live form caller. | Unreachable member. DROP. |
| Opus D17 | Implausible PARTIAL engine records lack a demonstrated independent verdict failure here. | Data investigation, no removal. |
| Astra D01 / 1144 | Current closed-loop proof prevents the previously reported green `OL_FAULT` result. | Previous decisive failure absent. |
| Astra D08 | Universal 1996 downstream presence assumption lacks vehicle-specific corroboration. | NEEDS SOURCE. G2 removes its percentage consequence. |

**DISPUTE:** The `dn_hw.py` comparison’s no-code freeze-frame observation conflicts with the actual `dn_hw.py:22` input, which supplies `P0113`. On the current branch the explicit no-code control returned NF-001, while `P0113` returned EF-003. The latter is recorded under T-AUD-1200.

### Existing false-healthy regression control

Replayed the documented T-AUD-1144 petrol five-gas input:

```python
for v in (CIT, SU):
    for status in ("OL_FAULT", "CL", None):
        result = probe(v, dict(
            gas_hc=100, gas_co=.7, gas_co2=14,
            gas_o2=.5, gas_nox=50,
            gas_hc_high=90, gas_co_high=.6,
            gas_co2_high=14.2, gas_o2_high=.45,
            gas_nox_high=50,
            override_de_cat=True,
            obd_fuel_sys_status=status,
        ))
        print(v[:4], status, result[:6])
```

| Vehicle | OL_FAULT | CL | Blank status |
|---|---|---|---|
| Citroën | RM-005 warning | NORMAL_OPERATION, NOT_ASSESSED | RM-005 warning |
| Subaru | MF-008 warning | NORMAL_OPERATION, NOT_ASSESSED | MF-008 warning |

`rule_engine.py:271` now requires `closed_loop_proven`. The previous green `OL_FAULT` result is absent.

The competing part verdicts remain relevant to T-AUD-1218.

## Stage 4 self-check

Fresh-process repetitions returned the same corpus measurements.

| Run | Repeated result fingerprint |
|---|---|
| Baseline | `fe7fd026e9ac2d` |
| G1 | `98c172673e5f57` |
| G2 | `fe7fd026e9ac2d` |
| G4 deletion | `c0e5ea1f5aa463` |
| G4 revision | `c3d650fd7c1016` |

Fingerprints are the first fourteen hexadecimal characters of SHA-256 over the in-memory result representation. G3 was additionally confirmed by direct comparison of all 586 result tuples.

The final combined run reproduced G1’s two full-mode verdict movements and its six additional confidence or severity changes. The accepted changes introduced no further movements.

## Ledger lines

1. **Remove per-vehicle certificate overrides from NORMAL_OPERATION** — T-AUD-1167 and T-AUD-1219. Diff G1 above. Pass when the base five-gas sample is NORMAL_OPERATION across the tested configurations, both modes have zero new false-healthy, and the two `no_fault` abstentions are retained as reviewed costs.

2. **Withdraw unsupported tailpipe conversion and kinetic-loss percentages** — T-AUD-1220 and T-AUD-1221. Diff G2 above. Pass when all nine percentage probes return `None` for both outputs and the 586 recorded verdict and severity tuples remain unchanged.

3. **Respect explicit rejection of HIGH vehicle DNA** — T-AUD-1204. Diff G3 above. Pass when the three rejected HIGH probes match basic-mode controls, accepted HIGH gates remain available, both PARTIAL controls retain their original decoded information and no corpus result moves.

No ledger was edited.

## Not covered

- **Lab pytest — NOT RUN**, as instructed. Pass and failure counts are ABSENT for every group.
- Full interactive Streamlit AppTest was not run. G3 used compiled form source blocks, controlled widget returns and the real downstream workflow.
- External reviewer skipped as instructed.
- No live web or external literature retrieval.
- Vehicle-specific fitment, analyser uncertainty limits and diagnostic calibration numbers without primary documents remain NEEDS SOURCE.
- The corpus contains no dedicated de-cat population. Its false-healthy count cannot establish safety for all de-cat combinations.
- The accepted analytics removal leaves existing internal severity assumptions intact.
- No physical export, scratch copy, report file, diff file, commit or branch modification was made.

## Count

```text
Census 29
  Grouped                         6
    Dissolved by accepted groups  5
    Retained after rejection      1
  Proven, ungrouped              12
  Unproven/resolved              11

29 = 6 + 12 + 11

Groups 4 = ACCEPT 3 + REJECT 1

Accepted net lines   -44
Accepted CC delta     -9
Combined new FH        0
Corpus exceptions      0
```

Final repository check:

```text
## audit-T-AUD-fixes-20261211...origin/audit-T-AUD-fixes-20261211 [ahead 1]
8f9e66cfe1e6286e5be983554b961acf05d9e640
```

The pre-existing ahead-one state is unchanged.

SIMPLIFY: DONE