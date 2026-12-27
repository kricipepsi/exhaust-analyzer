# SymptomLab root-cause simplification at `8f9e66cfe1e6286e5be983554b961acf05d9e640`

**T-AUD-1296 · 2026-12-26**

**Census:** 17 edge cases (15 proven, 2 unproven on HEAD). **Dissolved:** 11 by 6 groups. **Net lines:** −2. **Radon complexity:** −1. **New false-healthy:** 0.

All changes below are in-memory experiments. The checkout remained clean on `audit-T-AUD-fixes-20261211`. No files were written.

## Rulings

1. **ACCEPT G1 — Preserve engine state independently of complaint completeness.** Four rows share one ownership problem. The removal eliminates the blank-tier crash, routes cranking correctly and prevents the two contradictory starting complaints from producing green verdicts. Lost alternative: require a complete complaint before accepting engine state.
2. **ACCEPT G2 — Remove unsupported claims from the results panel.** Retain diagnostic severity, identify unassessed complaints and give non-starters an appropriate warning. Cost: four additional lines. Lost alternative: add more severity states and routing flags.
3. **ACCEPT G3 — Remove the fuel-shortage assertion from NS-001.** The existing observations cannot distinguish all three published causes. Lost alternative: introduce an HC discriminator without a supported separating threshold.
4. **ACCEPT G4 — Reuse the evidence already supplied to the no-rule translator.** Both stored and pending codes survive upstream processing on this commit. Lost alternative: create another DTC reader.
5. **ACCEPT G5 — Withhold gas evidence when there is no crank or no measured combustion constituent.** Cost: three additional decision points. The existing no-start abstention handles the result. Lost alternative: introduce a numerical ambient-air tolerance.
6. **ACCEPT G6 — Remove the 20,000 ppm HC ceiling conflict.** The published no-start readings support the 30,000 ppm envelope. This is a contract correction with no branch reduction. Lost alternative: discard or clip published readings.

**Important qualification:** G1 supplies the complexity reduction that pays for G2 and G5. The six groups were measured independently against HEAD, as required. The aggregate line and complexity figures are arithmetic sums. A combined deployment was not tested.

## Baseline

| Measurement | Result |
|---|---:|
| Non-test Python files | 3 |
| Physical Python lines | 274 |
| Source lines, Radon SLOC | 172 |
| Logical lines, Radon LLOC | 115 |
| Allowed Tier 1 categories | 7 |
| Allowed Tier 1/Tier 2 pairs | 21 |
| Numerical diagnostic thresholds owned by SymptomLab | 0 |
| Radon C-or-worse blocks | 0 |
| Highest function complexity | 9, `SymptomValidator.validate` |
| `T-AUD-` markers in `models.py` | 0 |
| `T-AUD-` markers in `validator.py` | 0 |
| `T-AUD-` markers in `__init__.py` | 0 |

The public entry is `symptomlab.resolve`. The decisive defects are principally in its consumers.

The audit map's T-AUD-1226 is already accepted in `PROGRESS_ERA13.md:16`, with its cleanup T-AUD-1239 at line 17. The current router no longer contains the historical symptom-weight block.

### Corpus baseline

Reused the viable-case selection, VIN override, output fields and comparison definitions from `v7_impact.py` and `v7_diff.py`.

| Mode | Cases | Right family | Abstained | Exceptions | False-healthy |
|---|---:|---:|---:|---:|---:|
| BASIC | 293 | 238 | 46 | 0 | 0 |
| FULL_CITROEN10 | 293 | 235 | 53 | 0 | 0 |

The corpus contains 287 running sessions and six `will_not_start` sessions. It contains no explicit `cranking` session. Member probes are therefore decisive for that state.

`tree.check(root)` passed with 78 loaded modules at corpus comparison.

## Groups

| Group | Class | Cause on HEAD | Members, T-AUD | Removal | Member probes | v7 moved / new FH | pytest | Net lines | ΔCC |
|---|---|---|---|---|---|---|---|---:|---:|
| G1 | DUPLICATE-OWNER | `ui_payload.py:1078`, `composition.py:186,246,525` | 1225, 1227, 1231, 1232 | Restructure | PASS | 0 / 0 | NOT RUN | −8 | −6 |
| G2 | PATCH-BRANCH | `ui_payload.py:1412,1419`, `app.py:973–976` | 1229, 1230, 1234 | Delete/reword | PASS | 0 / 0 | NOT RUN | +4 | +2 |
| G3 | INDISTINGUISHABLE | `rule_engine.py:706–712`, `non_starter.json:8–9` | 1233 | Reword | PASS | 0 / 0 | NOT RUN | 0 | 0 |
| G4 | DUPLICATE-OWNER | `integration_shim.py:1953–1972` | 1236 | Reuse | PASS | 0 / 0 | NOT RUN | −1 | 0 |
| G5 | UNKNOWN-AS-VALUE | `composition.py:243`, `rule_engine.py:710` | 1228 | Reuse abstention | PASS | 0 / 0 | NOT RUN | +3 | +3 |
| G6 | DUPLICATE-OWNER | Eight HC bounds identified below | 1237 | Replace contract bound | PASS | 0 / 0 | NOT RUN | 0 | 0 |

### Corpus comparison by group

Each comparison used a fresh baseline or restored baseline functions and registry entries before applying the next removal.

| Group | BASIC moved by expected family | FULL moved by expected family | New FH BASIC / FULL | Newly abstained BASIC / FULL |
|---|---|---|---|---|
| G1 | `{}` | `{}` | 0 / 0 | 0 / 0 |
| G2 | `{}` | `{}` | 0 / 0 | 0 / 0 |
| G3 | `{}` | `{}` | 0 / 0 | 0 / 0 |
| G4 | `{}` | `{}` | 0 / 0 | 0 / 0 |
| G5 | `{}` | `{}` | 0 / 0 | 0 / 0 |
| G6 | `{}` | `{}` | 0 / 0 | 0 / 0 |

All six comparisons also returned zero changes across the complete measured tuple of code, abstention, severity, family and rounded confidence. Right-family counts remained 238 and 235.

## Reproduction harness

The following common prelude and group-specific member probes reproduce the experiments using the existing audit fixtures. All paths are relative to `C:/4DApp`.

Invocation in PowerShell, with the script supplied through stdin:

```powershell
$env:PYTHONDONTWRITEBYTECODE='1'
@'
# Python prelude and selected group probe
'@ | & C:/4DApp/.venv/Scripts/python.exe -B -
```

### Common Python prelude

```python
import sys, csv, functools, pickle, yaml
from collections import Counter
from pathlib import Path

root = "C:/4DApp/repo"
sc = Path("recheck/scratch")
op = sc / "symptomlab_opus"

sys.path[:0] = [str(sc / "base1224"), str(op)]
import tree, symcore as S

tree.use(root)
sys.argv = ["-", root]

def lines(p):
    return Path(p).read_text(
        encoding="utf-8-sig"
    ).splitlines()

# Reuse the existing fixture definitions, excluding their run loop.
exec("\n".join(lines(op / "symself.py")[2:36]))

u, c, lc = gm.u, gm.c, gm.lc
T = S.tri
import registry.integration_shim as shim

# Identical immutable YAML inputs, fresh deserialized objects.
original_load = yaml.safe_load

@functools.lru_cache(None)
def parsed(text):
    return pickle.dumps(original_load(text))

def fresh(stream):
    text = stream.read() if hasattr(stream, "read") else stream
    return pickle.loads(parsed(text))

yaml.safe_load = fresh

modes = {
    "BASIC": None,
    "FULL_CITROEN10": "VF7SA5FR8AW511081",
}

rows = [
    r for r in csv.DictReader(open(
        root + "/apps/wired/v7/data/cases_petrol_v7.csv",
        encoding="utf-8", newline=""
    )) if r["tag"] == "viable"
]

def Wd(i, m="BASIC_NONE", **kw):
    return S.widgets(
        gm, "PART", m, list(F.values())[i] | kw
    )

def probe(w):
    issues = u.validate_widgets(w)
    if issues:
        return [i.message for i in issues]
    try:
        return c.diagnose(u.build_diagnose_payload(w))
    except Exception as exc:
        return str(exc)[:180]

def status(w):
    d = probe(w)
    if isinstance(d, (str, list)):
        return str(d)[:45]
    v = d.diagnostic_verdict
    return (
        v.fault_code,
        round(v.confidence_score, 2),
        str(d.performance_analytics.severity_level)[:3],
        int(d.execution_meta.lab_routing_directive.suppress_gaslab),
    )

def corpus():
    out = {}
    for r in rows:
        for mode, vin in modes.items():
            raw = lc.row_to_raw_inputs(r)
            if vin:
                raw["vin"] = vin
            try:
                d = c.diagnose(raw)
                v = d.diagnostic_verdict
                value = (
                    v.fault_code,
                    bool(v.abstained),
                    str(d.performance_analytics.severity_level),
                    getattr(v, "fault_family", None),
                    round(float(v.confidence_score), 3),
                )
            except Exception as exc:
                value = ("EXC", True, type(exc).__name__, None, 0)
            out[mode, r["case_id"], r["expected_fault_family"]] = value
    return out

def compare(before, after):
    def green(v):
        return (
            v[2].endswith("OPTIMAL_HEALTH")
            and v[0] in ("NF-001", "NF-002", "OPTIMAL_HEALTH")
        )

    for mode in modes:
        keys = [k for k in before if k[0] == mode]
        moved = [
            k for k in keys
            if before[k][:2] != after[k][:2]
        ]
        fh = [
            k for k in keys
            if k[2] != "no_fault"
            and green(after[k]) and not green(before[k])
        ]
        print(
            mode, len(keys),
            "moved", dict(Counter(k[2] for k in moved)),
            "new FH", len(fh),
            "changed tuple", sum(before[k] != after[k] for k in keys),
        )
    print("tree", tree.check(root))
```

The patches were applied by replacing the affected function objects from edited source strings in memory, replacing the loaded registry rule, or rebuilding the relevant Pydantic validators. No test fixture or corpus expectation was changed.

## G1 — One engine-state decision

**ACCEPT — T-AUD-1225, 1227, 1231, 1232**

The raw engine state controls gas availability and cranking classification. Symptom resolution separately discards incomplete triage. The form additionally discards the entire triage when DNA is unticked and Tier 1 is blank.

That produces three incompatible answers to whether an engine starts.

The proposed change always carries the available form fields, treats cranking as a no-start session in composition and retains the no-start environmental state when complaint resolution yields no DNA.

The validation guard follows Neon's narrowed ruling. Prolonged crank with a currently running engine remains valid.

### G1.diff

```diff
--- a/apps/ui/ui_payload.py
+++ b/apps/ui/ui_payload.py
@@ -998,1 +998,6 @@
-    triage_error = validate_triage(payload.get("triage") or {})
+    triage = payload["triage"]
+    if (triage.get("engine_state"), triage.get("tier_2")) in {
+        ("running", "no_crank_silent"), ("running", "fast_crank_whining"),
+    }:
+        issues.append(FieldIssue("triage_engine_state", "Check the engine state for this starting complaint."))
+    triage_error = validate_triage(triage)
@@ -1074,29 +1079,12 @@
-    triage = {}
-    t1_ui = widgets.get("triage_tier_1")
-    t1_internal = TIER1_UI_TO_INTERNAL.get(t1_ui) if isinstance(t1_ui, str) else None
-    # T-AUD-818: a selected symptom keeps its triage without DNA / VIN (CHARTER B1)
-    if widgets.get("dna_module") or t1_internal:
-        t2_ui = widgets.get("triage_tier_2")
-
-        t2_internal = TIER2_UI_TO_INTERNAL.get(t2_ui) if isinstance(t2_ui, str) else None
-        
-        if t1_internal:
-            triage["tier_1"] = t1_internal
-        if t2_internal:
-            triage["tier_2"] = t2_internal
-            
-        occurs_ui = widgets.get("triage_occurs_during")
-        occurs_internal = OCCURS_UI_TO_INTERNAL.get(occurs_ui) if isinstance(occurs_ui, str) else None
-        if occurs_internal:
-            triage["occurs_during"] = occurs_internal
-            
-        eng_ui = widgets.get("triage_engine_state")
-        eng_internal = ENGINE_STATE_UI_TO_INTERNAL.get(eng_ui) if isinstance(eng_ui, str) else None
-        if eng_internal:
-            triage["engine_state"] = eng_internal
-            
-        # load_state is always "idle" for stationary diagnostics
-        triage["load_state"] = "idle"
-            
-    if triage:
-        raw_inputs["triage"] = triage
+    fields = {
+        "tier_1": TIER1_UI_TO_INTERNAL,
+        "tier_2": TIER2_UI_TO_INTERNAL,
+        "occurs_during": OCCURS_UI_TO_INTERNAL,
+        "engine_state": ENGINE_STATE_UI_TO_INTERNAL,
+    }
+    triage = {"load_state": "idle"}
+    for key, choices in fields.items():
+        value = choices.get(str(widgets.get("triage_" + key)))
+        if value is not None:
+            triage[key] = value
+    raw_inputs["triage"] = triage
--- a/apps/wired/wired/composition.py
+++ b/apps/wired/wired/composition.py
@@ -178,1 +178,3 @@
     triage = _as_dict(raw_inputs.get("triage"))
+    if triage.get("engine_state") == "cranking":
+        triage = {**triage, "engine_state": _NON_STARTER}
@@ -197,1 +199,3 @@
         symptom_dna = _symptom_without_vin(triage)
+    if not symptom_dna and triage.get("engine_state") == _NON_STARTER:
+        symptom_dna = {"environmental_conditions": {"engine_state": _NON_STARTER}}
```

### Member probe

```python
def members_g1():
    for m in ("BASIC_NONE", "FULL_CITROEN10"):
        inputs = [
            Wd(i, m) for i in
            [0, 2, 3, 4, 16, 18, 19, 20, 21, 22, 23, 14, 15]
        ]
        inputs += [
            inputs[-1] | T("start", 1),
            inputs[4] | {"dna_module": True},
        ]
        print(m, u.build_diagnose_payload(inputs[4]).get("triage"))
        print([status(w) for w in inputs])

members_g1()
before = corpus()
# Install G1.diff function replacements in memory.
members_g1()
compare(before, corpus())
```

### Measured outputs

| Input | Baseline | Patched, both modes |
|---|---|---|
| Blank T2, Won't start, no gas | ValidationError | NS-NO-RULE |
| Same with P0335 | ValidationError | NS-005 .85 |
| Complete T2, P0335 control | NS-005 .85 | NS-005 .85 |
| Blank T1, no gas | GAS_INPUT_INCOMPLETE / ValidationError | NS-NO-RULE |
| Blank T1, healthy gas | NF-001 / ERR-ABORT-001 | NS-NO-RULE |
| Blank T2, no-spark gas | ERR-ABORT-002 | NS-001 .80 |
| Cranking, retained healthy gas | OPTIMAL_HEALTH | NS-NO-RULE |
| Cranking, no-spark gas | ERR-ABORT-001 | NS-001 .80 |
| Same with P0335 | ERR-ABORT-001 | NS-005 .90 |
| Cranking, no gas, P0335 | GAS_INPUT_INCOMPLETE | NS-005 .85 |
| Won't start, P0335 control | NS-005 .85 | NS-005 .85 |
| No crank + Running | NF-001 .93 | Field warning |
| Fast crank + Running | NF-001 .93 | Field warning |
| Prolonged crank + Running | NF-001 .93 | NF-001 .93 |
| Blank T1, DNA enabled, healthy gas | ERR-ABORT-001 | NS-NO-RULE |

Intermediate output for the unticked DNA case:

```text
before: triage=None
after:  {'load_state':'idle','occurs_during':'always',
         'engine_state':'will_not_start'}
```

The no-start directive became active. Both previous fatal aborts and the validation exception disappeared from their respective member probes.

**Radon:** `build_diagnose_payload` 113 → 104, `_diagnose` 20 → 23, `validate_widgets` unchanged at 25.

**Cost:** incomplete no-start triage now supplies a minimal environmental payload outside complete `SymptomDNA` construction. The existing COMLab request accepts it. The original form state remains available in the input echo.

## G2 — Remove unsupported display claims

**ACCEPT — T-AUD-1229, 1230, 1234**

`ROUTING_NOTICES` interprets suppression of a gas validity gate as absence of gas evidence. Meanwhile one generic warning promises driveability for engines that do not start. The results panel also gives no indication that a selected complaint was independently untested.

The removal uses existing verdict and form data. Four additional lines are justified by the no-start warning and complaint disclosure.

### G2.diff

```diff
--- a/apps/ui/ui_payload.py
+++ b/apps/ui/ui_payload.py
@@ -1419,1 +1418,0 @@
-    ("suppress_gaslab", "Gas analyser inputs skipped because the symptom is 'vehicle won't start'."),
--- a/apps/ui/app.py
+++ b/apps/ui/app.py
@@ -971,1 +971,3 @@
             st.error(abort_banner(verdict))
+        elif (verdict.fault_family, analytics.severity_level) == ("non_starter", "WARNING_DEGRADED_PERFORMANCE"):
+            st.warning("Engine does not start. Check the no-start diagnosis.")
@@ -976,1 +978,4 @@
             st.info(notice)
+        complaint = st.session_state.raw_payload.get("triage", {}).get("tier_2")
+        if complaint:
+            st.info(f"This test does not independently assess the complaint '{complaint.replace('_', ' ')}'.")
```

### Member probe

The actual results-panel statements were executed with a collecting Streamlit substitute. The diagnostic result came from the real composition pipeline.

```python
from types import SimpleNamespace
from textwrap import dedent

def render(w, r, fragment):
    output = []
    st = SimpleNamespace(
        session_state=SimpleNamespace(
            raw_payload=u.build_diagnose_payload(w)
        )
    )
    for method in ("warning", "error", "success", "info"):
        setattr(st, method, lambda text: output.append(text))
    exec(dedent(fragment), dict(
        vars(u), st=st,
        analytics=r.performance_analytics,
        verdict=r.diagnostic_verdict,
        meta=r.execution_meta,
    ))
    return output

def members_g2(fragment):
    for m in ("BASIC_NONE", "FULL_CITROEN10"):
        for i in [24, 41, 38, 30, 31, 32, 33, 5]:
            w = Wd(i, m)
            r = probe(w)
            text = " ".join(render(w, r, fragment))
            complaint = u.build_diagnose_payload(w).get(
                "triage", {}
            ).get("tier_2", "NA").replace("_", " ")
            print(m, i, r.diagnostic_verdict.fault_code,
                  "Gas analyser inputs skipped" in text,
                  "safe to drive" in text,
                  "does not start" in text,
                  complaint in text)

app = Path(root) / "apps/ui/app.py"
fragment = "\n".join(lines(app)[969:976])
members_g2(fragment)
before = corpus()
# Remove suppress_gaslab from u.ROUTING_NOTICES.
# Use the patched app.py fragment, lines 970-981.
members_g2(patched_fragment)
compare(before, corpus())
```

### Measured outputs

Identical in BASIC and FULL_CITROEN10.

| Member | Before | After |
|---|---|---|
| NS-001, gas-dependent | Gas skipped, safe to drive | No-start warning, no skipped-gas claim |
| NS-NO-RULE, combustion sample | Gas skipped, safe to drive | No-start warning |
| NS-NO-RULE, P0340 | Gas skipped, safe to drive | No-start warning |
| White/sweet-smelling smoke | NF-001, complaint absent | NF-001, complaint disclosed |
| Blue smoke under acceleration | NF-001, complaint absent | NF-001, complaint disclosed |
| Dies when coasting | NF-001, complaint absent | NF-001, complaint disclosed |
| Knock under load | NF-001, complaint absent | NF-001, complaint disclosed |
| LC-001 control | Generic warning | Unchanged |

The four untested complaints retain their measured combustion verdict. The additional notice limits the meaning of that verdict.

**Radon:** app module total 115 → 117.

**Cost:** removing the gas-skipped notice also removes it when gas genuinely was absent. The generic complaint notice uses normalized internal labels. A full Streamlit rendering test remains outstanding.

## G3 — NS-001 cannot infer fuel shortage

**ACCEPT — T-AUD-1233**

`gaslab/rule_engine.py:706–712` reads CO and CO₂ in `_cranking_state`. The NS-001 rule then asserts insufficient fuel without using HC to establish that conclusion.

**DISPUTE:** `non_starter.json:8–9` claims insufficient or absent fuel for an observation that includes a documented ignition-coil failure with substantial unburned hydrocarbons.

Local evidence:

- `library/research/answers/ats.md:56–60` reports the failed-ignition sample at 20,200 ppm HC.
- `library/research/answers/motor.md:511–522` identifies the timing-error sample at 16,490 ppm HC.
- `library/research/answers/ats.md:54` discusses the 2,937 ppm fuel-delivery sample.

The common defensible conclusion is little or no combustion. High HC supplies evidence of fuel reaching the exhaust.

### G3.diff

```diff
--- a/labs/comlab/registry/rules/non_starter.json
+++ b/labs/comlab/registry/rules/non_starter.json
@@ -8,2 +8,2 @@
-      "description": "LEAN_MISFIRE no-start: engine cranks but won't fire because insufficient or no fuel reaches the chamber. CO2 below 5% while cranking shows little or no combustion (air holds about 0.04% CO2; a no-spark no-start reads about 0.2%, a fuel-starved no-start about 3%) \u2014 too little fuel arrived, or it did not light. Differentiated from misfire-family LEAN_MISFIRE by rpm < 400 and CO2 < 5% (running misfire cases have CO2 >= 10%). v1 had no equivalent LEAN_MISFIRE-gated rule for non_starter (ERR-NS-004 only gated on INCOMPLETE_COMBUSTION)",
-      "display_name": "Cranks but will not start: no fuel or too little fuel",
+      "description": "Little or no combustion during cranking. High HC indicates fuel is present. Check ignition, timing and fuel delivery.",
+      "display_name": "No start with little or no combustion. High HC indicates fuel is present.",
```

### Member probe

```python
def members_g3():
    for m in ("BASIC_NONE", "FULL_CITROEN10"):
        for i in [24, 26, 25]:
            w = Wd(i, m)
            v = probe(w).diagnostic_verdict
            print(m, w["gas_hc"], v.fault_code,
                  v.fault_name, v.display_headline == v.fault_name)

members_g3()
before = corpus()

rules = shim._DEFAULT_ROUTER._rules
j = next(i for i, rule in enumerate(rules)
         if rule.rule_id == "NS-001")
old = rules[j]
rules[j] = old.model_copy(update={
    "description": (
        "Little or no combustion during cranking. High HC indicates "
        "fuel is present. Check ignition, timing and fuel delivery."
    ),
    "display_name": (
        "No start with little or no combustion. "
        "High HC indicates fuel is present."
    ),
})

members_g3()
compare(before, corpus())
rules[j] = old
```

### Measured outputs

| HC / CO / CO₂ / O₂ / NOx | Input provenance | Before | After |
|---|---|---|---|
| 20000 / .006 / .16 / 19.73 / 14 | Coil, capped fixture | NS-001, insufficient fuel | NS-001, little or no combustion |
| 16490 / .07 / 2.14 / 18.42 / 120 | Timing error | NS-001, insufficient fuel | NS-001, little or no combustion |
| 2937 / .025 / 2.98 / 16.75 / 141 | Fuel pump | NS-001, insufficient fuel | NS-001, little or no combustion |

All six mode/sample combinations returned the revised headline. `display_headline == fault_name` was true throughout.

**Cost:** reduced specificity for the genuine fuel-shortage case. The measurements do not support the previous specificity across all three cases.

## G4 — Reuse stored and pending evidence

**ACCEPT — T-AUD-1236**

The current shim already constructs `stored_codes` at line 2197 and includes pending codes through `_open_signs` at lines 1279–1280.

The historical finding that pending codes disappear before translation is stale on this commit. The remaining defect is that the no-start abstention ignores both arguments.

### G4.diff

```diff
--- a/labs/comlab/registry/integration_shim.py
+++ b/labs/comlab/registry/integration_shim.py
@@ -206,3 +205,0 @@
-_NON_STARTER_NO_RULE_REMEDIATION: str = (
-    "Read the stored DTCs and the freeze frame, then check fuel delivery, spark and crank sensing."
-)
@@ -1953,1 +1950,3 @@
     if winner is None and non_starter_gate:
+        evidence = [*map("Stored code {}".format, stored_codes), *open_signs]
+        advice = ". ".join([*evidence, "Check the freeze frame, fuel delivery, spark and crank sensing."])
@@ -1961,1 +1960,1 @@
-            "actionable_remediation": _NON_STARTER_NO_RULE_REMEDIATION,
+            "actionable_remediation": advice,
@@ -1972,1 +1971,1 @@
-        ui_remediation_steps = [_NON_STARTER_NO_RULE_REMEDIATION]
+        ui_remediation_steps = [advice]
```

### Member probe

```python
def members_g4():
    for m in ("BASIC_NONE", "FULL_CITROEN10"):
        for i in [38, 39, 40, 41]:
            v = probe(Wd(i, m)).diagnostic_verdict
            print(m, v.fault_code, v.actionable_remediation)

members_g4()
before = corpus()
# Replace shim._translate_to_output from G4.diff.
members_g4()
compare(before, corpus())
```

### Measured outputs

All four cases previously returned `NS-NO-RULE` with the same instruction to read stored DTCs.

| Input | Patched advice prefix |
|---|---|
| Confirmed P0340 | `Stored code P0340.` |
| Confirmed P0351 | `Stored code P0351.` |
| Pending P0230 | `pending code P0230.` |
| No code | `Check the freeze frame, fuel delivery, spark and crank sensing.` |

All retained `NS-NO-RULE` and abstention in both modes.

**Radon:** `_translate_to_output` remained 14.

**Cost:** `open_signs` can also contain relevant evidence beyond pending codes. The new advice exposes that evidence when available.

## G5 — Withhold unavailable exhaust evidence

**ACCEPT — T-AUD-1228**

An engine that does not turn cannot pump a fresh cranking exhaust sample. A measurement containing zero HC, CO, CO₂ and NOx provides no measured combustion constituent.

The existing classifier routes such readings to `LEAN_MISFIRE`. NS-001 then asserts that the engine cranks.

The removal leaves the existing no-start route and DTC evidence intact.

### G5.diff

```diff
--- a/apps/wired/wired/composition.py
+++ b/apps/wired/wired/composition.py
@@ -243,1 +243,4 @@
-    gas_output = None if _gasless_non_starter(triage, gas_inputs) else _run_gaslab(
+    no_exhaust = triage.get("tier_2") == "no_crank_silent" or (
+        gas_inputs.get("hc"), gas_inputs.get("co"), gas_inputs.get("co2"), gas_inputs.get("nox")
+    ) == (0, 0, 0, 0)
+    gas_output = None if triage.get("engine_state") == _NON_STARTER and (no_exhaust or _gasless_non_starter(triage, gas_inputs)) else _run_gaslab(
```

### Member probe

```python
def members_g5():
    for m in ("BASIC_NONE", "FULL_CITROEN10"):
        cases = [
            Wd(28, m),
            Wd(29, m),
            Wd(28, m, **T("start", 1, eng="Won't start")),
            Wd(28, m, **T("start", 2, eng="Won't start")),
            Wd(28, m, **S.NOOBD, **S.g(0, 0, .1, 20.8, 0)),
            Wd(25, m),
            Wd(23, m),
        ]
        print(m, [status(w)[0] for w in cases])

members_g5()
before = corpus()
# Replace c._diagnose from G5.diff.
members_g5()
compare(before, corpus())
```

### Measured outputs

Identical in both modes.

| Input | Before | After |
|---|---|---|
| No crank, 0/0/0/20.9/0 | NS-001 | NS-NO-RULE |
| No crank, 5/0/.04/20.9/0 | NS-001 | NS-NO-RULE |
| Fast crank, plain air | NS-001 | NS-NO-RULE |
| Prolonged crank, plain air | NS-001 | NS-NO-RULE |
| No crank, 0/0/.1/20.8/0, OBD off | NS-001 | NS-NO-RULE |
| Fuel-pump sample | NS-001 | NS-001 |
| P0335, no gas | NS-005 | NS-005 |

**Radon:** `_diagnose` 20 → 23 independently of G1.

**Cost:** three additional lines and three additional complexity points. This is the least attractive subtraction candidate by complexity. Its benefit is removing a physically unsupported verdict without adding a diagnostic rule.

**Boundary:** this proves the listed air samples. It does not establish a general ambient-air tolerance. A numerical tolerance remains **NEEDS SOURCE**.

## G6 — Align the HC measurement envelope

**ACCEPT — T-AUD-1237**

The HC ceiling is duplicated across gas entry, GASLab, COMLab and the secondary measurement schema.

Local primary evidence:

- `ats.md:56` reports 20,200 ppm.
- `ats.md:62` reports 26,710 ppm.
- `motor.md:312` reports a maximum of 27,030 ppm.
- `motor.md:407–409` identifies 30,000 ppm as a possible no-start HC concentration.

These observations support accepting the documented range. They do not establish that every physical analyser has that measurement capability.

### G6.diff

```diff
--- a/apps/ui/ui_payload.py
+++ b/apps/ui/ui_payload.py
@@ -20,1 +20,1 @@
-GAS_HC_MAX = 20000
+GAS_HC_MAX = 30000
@@ -90,1 +90,1 @@
-ADV_DELTA_HC_MAX = 20000
+ADV_DELTA_HC_MAX = 30000
--- a/labs/gaslab/gaslab/contracts.py
+++ b/labs/gaslab/gaslab/contracts.py
@@ -171,1 +171,1 @@
-        if not (0 <= self.hc <= 20_000):  # vocab: GAS_VOCABULARY §2
+        if not (0 <= self.hc <= 30_000):  # vocab: GAS_VOCABULARY §2
@@ -198,1 +198,1 @@
-    gas_hc: int = Field(..., ge=0, le=20_000)  # vocab: GAS_VOCABULARY §2
+    gas_hc: int = Field(..., ge=0, le=30_000)  # vocab: GAS_VOCABULARY §2
@@ -209,1 +209,1 @@
-        default=None, ge=0, le=20_000
+        default=None, ge=0, le=30_000
--- a/labs/comlab/comlab/schemas/ingestion.py
+++ b/labs/comlab/comlab/schemas/ingestion.py
@@ -184,1 +184,1 @@
-    gas_hc: int = Field(..., ge=0, le=20000)  # wiki: 02_lab_input_contract.md §1
+    gas_hc: int = Field(..., ge=0, le=30000)  # wiki: 02_lab_input_contract.md §1
@@ -195,1 +195,1 @@
-        default=None, ge=0, le=20000  # wiki: 02_lab_input_contract.md §1
+        default=None, ge=0, le=30000  # wiki: 02_lab_input_contract.md §1
@@ -479,1 +479,1 @@
-    gas_hc: int | None = Field(default=None, ge=0, le=20000)  # wiki: delta-relations/07
+    gas_hc: int | None = Field(default=None, ge=0, le=30000)  # wiki: delta-relations/07
```

### Member probe

```python
import ast
import gaslab.contracts as gc
import comlab.schemas.ingestion as ci
from annotated_types import Le

def members_g6():
    samples = [
        (20200, .006, .1619, 19.73, 14),
        (26710, 3.24, 1.164, 14.54, 30),
        (27030, .004, .002, 20.44, 841),
        (30000, .006, .16, 19.73, 14),
        (30001, .006, .16, 19.73, 14),
    ]
    for m in ("BASIC_NONE", "FULL_CITROEN10"):
        print(m, u.GAS_HC_MAX, [
            status(Wd(24, m, **S.g(*sample)))[0]
            for sample in samples
        ])

members_g6()
before = corpus()

p = Path(root) / "labs/gaslab/gaslab/contracts.py"
source = "\n".join(lines(p)).replace("20_000", "30_000")

for node in ast.walk(ast.parse(source)):
    if isinstance(node, ast.FunctionDef) and node.name == "__post_init__":
        ns = {}
        exec(ast.get_source_segment(source, node), vars(gc), ns)
        gc.GasReading.__post_init__ = ns[node.name]

for model in (
    gc.GasLabPayload,
    ci.GasLabPayload,
    ci.SecondOperatingPointFrame,
):
    for key in ("gas_hc", "high_idle_hc"):
        if key in model.model_fields:
            field = model.model_fields[key]
            field.metadata[:] = [
                Le(30000) if getattr(item, "le", None) == 20000
                else item
                for item in field.metadata
            ]
    model.model_rebuild(force=True)

ci.OrchestratorInboundRequest.model_rebuild(force=True)
u.GAS_HC_MAX = u.ADV_DELTA_HC_MAX = 30000

members_g6()
compare(before, corpus())
```

### Measured outputs

| HC ppm | Before | After, both modes |
|---:|---|---|
| 20,200 | GAS_INPUT_OUT_OF_RANGE | NS-001 |
| 26,710 | GAS_INPUT_OUT_OF_RANGE | NS-002 |
| 27,030 | GAS_INPUT_OUT_OF_RANGE | NS-001 |
| 30,000 | GAS_INPUT_OUT_OF_RANGE | NS-001 |
| 30,001 | GAS_INPUT_OUT_OF_RANGE | GAS_INPUT_OUT_OF_RANGE |

All five Pydantic fields inspected after rebuilding reported `Ge(ge=0), Le(le=30000)`.

The 27,030 probe uses the existing MOTOR five-gas fixture with its HC value substituted. The 30,000 and 30,001 probes are boundary substitutions.

**Cost:** the shared schemas also permit the expanded HC range outside cranking. The literature cited here specifically supports no-start measurements. G6 changes acceptance of the measurement, while G3 addresses interpretation of the resulting NS-001 verdict.

## Edge cases with no group

| Row or finding | Evidence on HEAD | Class | Ruling |
|---|---|---|---|
| T-AUD-1235 / S10 | Won't start, 800 rpm, CO₂ 12%, P0301 → NS-NO-RULE. Running → MF-001 1.00. `rule_engine.py:701`, `integration_shim.py:2115` | DUPLICATE-OWNER | Keep. Needs an explicit contradiction response. The existing 8% cutoff has no independently established domain source in this run. |
| T-AUD-1184 | Running, zero rpm → NF-001 .93. LTFT +20 → CF-002 .80. No-start zero-rpm control → NS-001 .80. Both modes. | UNKNOWN-AS-VALUE | Keep OBDLab row. Requires live-rpm ownership. |
| T-AUD-1189 | Running at 800 rpm with FF 220. Full mode P0230/P0190/P0087 → NS-004 .85, P0335 → NS-005 .85. | DUPLICATE-OWNER | Keep DTCLab row. Reciprocal family exclusion requires a separate routing proof. |
| Opus S12, linked to 1147/1184 | Same live 220 rpm and five-gas sample, no FF → NS-NO-RULE, FF 220 → NS-003 .80, FF 2500 → NS-NO-RULE. `integration_shim.py:419` reads FF rpm. | DUPLICATE-OWNER | Retain evidence against live-rpm ownership. No new row. |
| T-AUD-1226 / S2, S9, S16, Astra S01/S06/S08 | Historical prior removed. Current probes below. | UNPROVEN on HEAD | Already closed with T-AUD-1239. No removal left to claim. |
| Q11 / S17 | CO₂ 4.99 → NS-001, 5.00 → NS-NO-RULE. CO 1.49 → NS-001, 1.50 → NS-002. `rule_engine.py:708–711`. | UNSOURCED-EDGE | **NEEDS SOURCE.** Transition proven. Incorrectness of the threshold unproven. |

### Remaining member probes

```python
# S10 and S12
for i in [36, 37, 41, 42, 43]:
    print(i, status(Wd(i)))

# T-AUD-1184 and T-AUD-1189
for m in ("BASIC_NONE", "FULL_CITROEN10"):
    for trim in [0, 20]:
        print(m, trim, status(Wd(
            14, m, **T("rough", 0),
            obd_engine_rpm=0, obd_longft1=trim,
        )))
    print("no-start control",
          status(Wd(24, m, obd_engine_rpm=0)))
    for code in ("P0230", "P0190", "P0335", "P0087"):
        w = Wd(14, m, **T("rough", 0), **FF,
               dtc_confirmed=code)
        print(m, code, w["obd_engine_rpm"],
              w["ff_engine_rpm"], status(w))

# Q11
for co, co2 in [(.5, 4.99), (.5, 5), (1.49, 2), (1.5, 2)]:
    print(co, co2, status(Wd(41, gas_co=co, gas_co2=co2)))

# Historical symptom prior
for i in [5, 6, 8, 9, 10, 11, 12, 13, 35]:
    print(i, status(Wd(i)))

r = next(r for r in rows if r["case_id"] == "case_006")
for tag in ("non_starter", ""):
    raw = lc.row_to_raw_inputs(r | {
        "triage_tier_2": "",
        "triage_csv_primary_symptom": tag,
    })
    print(raw["triage"], c.diagnose(raw).diagnostic_verdict.fault_code)
```

### Historical T-AUD-1226 confirmation

| Previous decisive failure | Current measured result |
|---|---|
| Lean + constant shudder cancelled LC-001 | LC-001 1.00 with and without complaint |
| CASE-045 promoted MF-003 | SF-001 .95 with and without complaint |
| case_044 promoted MF-001 | SF-002 .95 with and without complaint |
| Hot-only prolonged crank promoted RM-004 | RM-001 1.00, RM-004 sibling .95 |
| Astra S01 electrical case promoted RM-004 | EF-001 .90, abstained |
| Orphan CSV tag changed incomplete triage | II-002 with and without tag |

Astra S01 reused the `H` fixture from `symptomlab_astra/REPORT.md:232–259`, including P0171, 12.25 V loaded module voltage and .25 V signal-ground drop.

The previous symptom-weight regression is absent from the measured HEAD cases. Its deletion contributes zero new savings to this report.

### Excluded historical findings

- **S18:** non-idle load combinations are unreachable through this stationary form. The form supplies idle.
- **S19:** a ticked GASLab with blank readings correctly produces field warnings. The original comparison dropped this finding.
- **T-AUD-1296:** administrative dispatch row, excluded from the defect denominator.

## Ledger lines

These are proposed acceptance lines for Cowork. No ledger was edited.

- **G1 — Preserve engine state independently of complaint completeness.** Closes T-AUD-1225, 1227, 1231, 1232. Inline `G1.diff`. Pass when incomplete no-start triage reaches NS routing, cranking avoids running gates, contradictory starting selections warn and prolonged-crank Running remains valid. Measured 0/586 moved, 0 new FH.
- **G2 — Remove misleading no-start and complaint display claims.** Closes T-AUD-1229, 1230, 1234. Inline `G2.diff`. Pass when cranking gas is never described as skipped, non-starters receive no affirmative driveability claim and all four untested complaints are named. Measured 0/586 moved, 0 new FH.
- **G3 — Limit NS-001 to observed combustion evidence.** Closes T-AUD-1233. Inline `G3.diff`. Pass when all three published samples lose the unsupported fuel-shortage assertion. Measured 0/586 moved, 0 new FH.
- **G4 — Reuse existing code evidence in NS-NO-RULE advice.** Closes T-AUD-1236. Inline `G4.diff`. Pass when P0340/P0351 are named as stored and P0230 as pending. Measured 0/586 moved, 0 new FH.
- **G5 — Withhold unavailable exhaust measurements.** Closes T-AUD-1228 for the registered probes. Inline `G5.diff`. Pass when all five air/no-crank inputs abstain while fuel-pump and P0335 controls remain intact. Measured 0/586 moved, 0 new FH.
- **G6 — Accept documented no-start HC measurements across the contract.** Closes T-AUD-1237. Inline `G6.diff`. Pass when 20,200, 26,710, 27,030 and 30,000 ppm pass range validation and 30,001 remains refused. Measured 0/586 moved, 0 new FH.

## Not covered

- **Lab pytest:** NOT RUN before or after, by dispatch instruction. Pass/fail counts ABSENT for all seven baseline/candidate configurations.
- **Stage 4:** skipped by dispatch instruction.
- **Combined patch:** NOT RUN. The groups were tested independently.
- **Full Streamlit AppTest:** NOT RUN. G2 exercised the actual rendering fragment with a collecting substitute.
- **Complete twelve-mode historical matrix:** NOT RUN. Member proofs used BASIC_NONE and FULL_CITROEN10 unless otherwise indicated.
- **General ambient-air numerical tolerance:** NEEDS SOURCE.
- **Cranking CO₂ 5%, CO 1.5%, and running-sample CO₂ 8% boundaries:** NEEDS SOURCE for independent domain validation.
- **Physical analyser capability above 20,000 ppm:** instrument-specific capability remains unverified.
- **No external research:** only local evidence was used.
- **No filesystem artifacts:** diffs and probes are embedded here. No export, temporary clone, report file, commit or push was created.

Final checkout verification:

```text
git -C repo status --short --branch
## audit-T-AUD-fixes-20261211...origin/audit-T-AUD-fixes-20261211 [ahead 1]

git -C repo rev-parse HEAD
8f9e66cfe1e6286e5be983554b961acf05d9e640
```

## Count

- Census **17 = 11 grouped + 4 proven ungrouped + 2 unproven on HEAD**.
- Groups **6 = 6 ACCEPT + 0 REJECTED**.
- Net physical lines **−8 + 4 + 0 − 1 + 3 + 0 = −2**.
- Net Radon complexity **−6 + 2 + 0 + 0 + 3 + 0 = −1**.
- Corpus comparisons **6 × 586 = 3,516 candidate evaluations**.
- Verdicts moved **0**.
- New false-healthy **0**.
- Files changed **0**.

SIMPLIFY: DONE