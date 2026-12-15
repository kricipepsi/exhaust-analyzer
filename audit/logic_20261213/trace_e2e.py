"""End-to-end logic-audit tracer and charter verifier (T-AUD-670).

Captures stages S1..S8 for the three pinned corpus cases (``era3_014``,
``era1_005``, ``era1_002``) starting from the UI form (``build_diagnose_payload``)
through ``wired.composition.diagnose`` and back through the UI read helpers in
``apps/ui/ui_payload.py``.

Volatile keys dropped recursively before JSON persistence and comparison (R3):
  - ``session_id`` (UUID4 generated per run)
  - ``timestamp`` (VehicleDNA UTC creation timestamp)
  - ``submitted_at`` (UserInputEchoAudit UTC submission timestamp)

Modes:
  - ``build``: run the three traces and write ``traces/<case_id>.json``.
  - ``check [--charter PATH]``: re-run the three traces, diff against the saved
    trace files, and validate ``## Boundary invariants`` in ``CHARTER.md``.
"""

from __future__ import annotations

import argparse
import contextlib
import copy
import csv
import io
import json
import logging
import re
import sys
from enum import Enum
from pathlib import Path
from typing import Any

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parents[1]
TRACES_DIR = SCRIPT_DIR / "traces"
DEFAULT_CHARTER = SCRIPT_DIR / "CHARTER.md"
CORPUS_CSV = REPO_ROOT / "apps" / "wired" / "v7" / "data" / "cases_petrol_v7.csv"

# Prepend this checkout's app and lab packages so the tracer tests the active
# tree rather than another clone referenced by editable installs.
for _rel in (
    "apps/wired",
    "apps/ui",
    "labs/comlab",
    "labs/dnalab",
    "labs/dtclab",
    "labs/gaslab",
    "labs/obdlab",
    "labs/symptomlab",
    "labs/vinlab",
):
    _pkg = str(REPO_ROOT / _rel)
    if _pkg not in sys.path:
        sys.path.insert(0, _pkg)

import ui_payload  # noqa: E402
from v7.load_corpus import row_to_raw_inputs  # noqa: E402
from wired import composition  # noqa: E402

CASE_IDS: tuple[str, ...] = ("era3_014", "era1_005", "era1_002")
BOUNDARIES: tuple[str, ...] = ("B1", "B2", "B3", "B4", "B5", "B6", "B7")
VOLATILE_KEYS: frozenset[str] = frozenset({"session_id", "timestamp", "submitted_at"})

_INV_TIER1: dict[str, str] = {v: k for k, v in ui_payload.TIER1_UI_TO_INTERNAL.items()}
_INV_TIER2: dict[str, str] = {v: k for k, v in ui_payload.TIER2_UI_TO_INTERNAL.items()}
_INV_OCCURS: dict[str, str] = {v: k for k, v in ui_payload.OCCURS_UI_TO_INTERNAL.items()}
_INV_ENGINE_STATE: dict[str, str] = {v: k for k, v in ui_payload.ENGINE_STATE_UI_TO_INTERNAL.items()}

_ADV_OBD_PASSTHROUGH_KEYS: tuple[str, ...] = (
    "mode06_catalyst_margin_pct",
    "catalyst_index_ratio",
    "stft_idle_pct",
    "ltft_idle_pct",
    "stft_2500_pct",
    "ltft_2500_pct",
    "mode06_o2_response_margin_pct",
    "maf_actual_calc_delta_pct_idle",
    "maf_actual_calc_delta_pct_2500",
    "maf_gps_idle",
    "maf_gps_2500",
    "calc_airflow_gps_idle",
    "calc_airflow_gps_2500",
    "koeo_map_baro_delta_kpa",
    "module_voltage_loaded_v",
    "dlc_signal_ground_drop_v",
    "stft_load_pct",
    "ltft_load_pct",
    "calc_load_wot_pct",
    "fuel_rail_pressure_load_kpa",
    "fuel_rail_pressure_desired_load_kpa",
    "wideband_lambda_wot",
    "co2_idle_pct",
    "tailpipe_o2_elevation_pct",
    "propane_trim_shift_pct",
    "downstream_o2_v",
    "stored_dtc_count",
    "pending_dtc_count",
    "permanent_dtc_count",
    "mode06_min_margin_pct",
    "warmup_cycles_since_clear",
)


def _to_jsonable(obj: Any) -> Any:
    """Convert Pydantic models, lab payloads, enums, and nested containers to JSON types."""
    if obj is None or isinstance(obj, (bool, int, float, str)):
        return obj
    if isinstance(obj, Enum):
        return obj.value
    model_dump = getattr(obj, "model_dump", None)
    if callable(model_dump):
        return _to_jsonable(model_dump(mode="json"))
    to_json_payload = getattr(obj, "to_json_payload", None)
    if callable(to_json_payload):
        return _to_jsonable(to_json_payload())
    if isinstance(obj, dict):
        return {str(k): _to_jsonable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_to_jsonable(item) for item in obj]
    return str(obj)


def strip_volatile(obj: Any) -> Any:
    """Recursively remove keys in ``VOLATILE_KEYS`` from dicts."""
    if isinstance(obj, dict):
        return {k: strip_volatile(v) for k, v in obj.items() if k not in VOLATILE_KEYS}
    if isinstance(obj, list):
        return [strip_volatile(item) for item in obj]
    return obj


def load_case_rows(csv_path: Path = CORPUS_CSV) -> dict[str, dict[str, str]]:
    """Read the three pinned rows from ``cases_petrol_v7.csv``."""
    target = set(CASE_IDS)
    rows: dict[str, dict[str, str]] = {}
    with csv_path.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.DictReader(handle):
            cid = (row.get("case_id") or row.get("id") or "").strip()
            if cid in target:
                rows[cid] = row
    missing = [cid for cid in CASE_IDS if cid not in rows]
    if missing:
        raise KeyError(f"Missing pinned corpus rows: {', '.join(missing)}")
    return rows


def case_to_widgets(raw: dict[str, Any]) -> dict[str, Any]:
    """Map a corpus ``raw_inputs`` dict into the UI widget dict expected by ``build_diagnose_payload``."""
    vin = str(raw.get("vin") or "")
    try:
        dna_preview = composition.decode_vehicle(vin).to_json_payload()
    except composition.VINDecodeError:
        dna_preview = {"confidence": "NONE", "cylinder_count": 4, "emissions": {}}

    confidence = str(dna_preview.get("confidence", "NONE"))
    is_high = confidence == "HIGH"
    emissions = dna_preview.get("emissions") or {}
    air_arch = dna_preview.get("air_metering_architecture") or {}

    triage = raw.get("triage") or {}
    gas = raw.get("gas") or {}
    obd = raw.get("obd") or {}
    dtc = raw.get("dtc") or {}
    raw_dtcs = dtc.get("raw_dtcs") or {}
    ff = dtc.get("raw_freeze_frame") or {}

    active_o2 = str(emissions.get("upstream_o2_type", "NARROWBAND")) if is_high else "NARROWBAND"
    if "pid_wideband_equivalence_ratio" in obd and "pid_oxygen_sensor_volts" not in obd:
        active_o2 = "WIDEBAND_LAMBDA"

    widgets: dict[str, Any] = {
        "vin": vin,
        "dna_module": True,
        "gas_module": bool(gas),
        "obd_module": bool(obd),
        "dtc_module": bool(dtc),
        "use_decoded_dna": is_high,
        "vin_confidence": confidence,
        "active_number_of_banks": int(obd.get("number_of_banks") or (dna_preview.get("number_of_banks") if is_high else 1) or 1),
        "active_has_maf_sensor": bool(air_arch.get("has_maf_sensor", False)) if is_high else False,
        "active_has_map_sensor": bool(air_arch.get("has_map_sensor", False)) if is_high else False,
        "active_upstream_o2_type": active_o2,
        "active_downstream_o2_present": bool(emissions.get("downstream_o2_present", False)) if is_high else False,
        "active_egr_equipped": bool(emissions.get("egr_equipped", False)) if is_high else False,
        "active_cylinder_count": int(dna_preview.get("cylinder_count") or 4),
        "active_induction_type": "NA",
    }

    if triage:
        if triage.get("tier_1") in _INV_TIER1:
            widgets["triage_tier_1"] = _INV_TIER1[triage["tier_1"]]
        if triage.get("tier_2") in _INV_TIER2:
            widgets["triage_tier_2"] = _INV_TIER2[triage["tier_2"]]
        if triage.get("occurs_during") in _INV_OCCURS:
            widgets["triage_occurs_during"] = _INV_OCCURS[triage["occurs_during"]]
        if triage.get("engine_state") in _INV_ENGINE_STATE:
            widgets["triage_engine_state"] = _INV_ENGINE_STATE[triage["engine_state"]]

    for field in ("hc", "co", "co2", "o2", "nox", "lambda_measured", "hc_high", "co_high", "co2_high", "o2_high", "nox_high"):
        if field in gas:
            widgets[f"gas_{field}"] = gas[field]
    if "engine_state" in gas:
        widgets["gas_engine_state"] = gas["engine_state"]
    if "block_test_passed" in gas:
        widgets["gas_block_test_passed"] = bool(gas["block_test_passed"])
    for field in ("pre_post_cat_hc_delta_ppm", "pre_post_cat_co_delta_pct"):
        if field in gas:
            widgets[field] = gas[field]

    for field in ("engine_rpm", "coolant_temp_c", "calculated_engine_load_pct", "shrtft1", "longft1", "shrtft2", "longft2", "mass_airflow_gps", "fuel_sys_status"):
        if field in obd:
            widgets[f"obd_{field}"] = obd[field]
    if "pid_oxygen_sensor_volts" in obd:
        widgets["obd_upstream_o2_val"] = obd["pid_oxygen_sensor_volts"]
    elif "pid_wideband_equivalence_ratio" in obd:
        widgets["obd_upstream_o2_val"] = obd["pid_wideband_equivalence_ratio"]

    for field in _ADV_OBD_PASSTHROUGH_KEYS:
        if field in obd:
            widgets[field] = obd[field]
    if "miles_since_clear" in obd:
        widgets["km_since_clear"] = round(float(obd["miles_since_clear"]) * ui_payload.KM_PER_MILE)
    if obd.get("readiness_supported_complete_bool") is True:
        for rkey, _ in ui_payload.READINESS_MONITORS:
            widgets[rkey] = "Complete"
    elif obd.get("readiness_supported_complete_bool") is False:
        for idx, (rkey, _) in enumerate(ui_payload.READINESS_MONITORS):
            widgets[rkey] = "Not complete" if idx == 0 else "Complete"
    if "bidirectional_fuel_response_ok_bool" in obd:
        widgets["bidirectional_fuel_response_ok_bool"] = "True" if obd["bidirectional_fuel_response_ok_bool"] else "False"
    if obd.get("clear_counters_unsupported_bool"):
        widgets["clear_counters_unsupported"] = True

    if dtc:
        widgets["dtc_active_mil"] = bool(dtc.get("active_mil", False))
        widgets["dtc_mil_flashing"] = bool(dtc.get("mil_flashing", False))
        widgets["dtc_memory_status"] = "Recently cleared (<50 mi)" if dtc.get("codes_cleared") else "Normal"
        if raw_dtcs.get("$03"):
            widgets["dtc_confirmed"] = " ".join(raw_dtcs["$03"])
        if raw_dtcs.get("$07"):
            widgets["dtc_pending"] = " ".join(raw_dtcs["$07"])
        if raw_dtcs.get("$0A"):
            widgets["dtc_permanent"] = " ".join(raw_dtcs["$0A"])
        if dtc.get("raw_mode06"):
            widgets["mode06_monitors"] = [
                {"monitor_id": mid, "margin_pct": margin}
                for mid, margin in sorted(dtc["raw_mode06"].items())
            ]
        for ff_key in (
            "calculated_load_pct",
            "engine_rpm",
            "coolant_temp_c",
            "short_term_ft1",
            "long_term_ft1",
            "manifold_pressure_kpa",
            "vehicle_speed_kmh",
            "ignition_advance_deg",
            "intake_air_temp_c",
            "maf_gps",
            "throttle_pos_pct",
            "fuel_system_status",
        ):
            if ff_key in ff:
                widgets[f"ff_{ff_key}"] = ff[ff_key]

    return widgets


def _run_ui_read_helpers(result: Any) -> dict[str, Any]:
    """Run all UI read helpers from ``ui_payload.py`` used by ``app.py`` (stage S8)."""
    meta = result.execution_meta
    verdict = result.diagnostic_verdict
    analytics = result.performance_analytics

    siblings = ui_payload.distinct_family_siblings(verdict)
    echo_rows = ui_payload.input_echo_rows(result.user_input_echo_audit)
    sev_kind, sev_text = ui_payload.severity_banner(analytics.severity_level)

    return {
        "input": {
            "degradation_mode": meta.degradation_mode,
            "vin_confidence": meta.vin_confidence,
            "resolved_horizon": meta.resolved_horizon,
            "severity_level": analytics.severity_level,
            "verdict_fault_code": verdict.fault_code,
            "verdict_fault_family": verdict.fault_family,
            "verdict_sibling_count": len(verdict.differential_siblings),
            "echo_group_count": len(result.user_input_echo_audit.groups),
        },
        "output": {
            "abort_banner": ui_payload.abort_banner(verdict),
            "abort_banner_displayed": meta.degradation_mode == "FATAL_INCOMPLETE",
            "severity_banner": [sev_kind, sev_text],
            "routing_notices": ui_payload.routing_notices(meta.lab_routing_directive),
            "basic_mode_notice": ui_payload.basic_mode_notice(meta.vin_confidence),
            "horizon_meaning": ui_payload.horizon_meaning(meta.resolved_horizon),
            "distinct_family_siblings": [_to_jsonable(s) for s in siblings],
            "input_echo_rows": [
                {"label": label, "fields": [[k, v] for k, v in fields]}
                for label, fields in echo_rows
            ],
        },
    }


def trace_case(case_id: str, row: dict[str, str]) -> tuple[dict[str, Any], str]:
    """Execute S1..S8 for *case_id* with patched composition wrappers and return ``(trace_dict, fault_code)``."""
    corpus_raw = row_to_raw_inputs(row)
    widgets = case_to_widgets(corpus_raw)

    # S1: UI form -> raw_inputs
    raw_inputs = ui_payload.build_diagnose_payload(widgets)
    s1_record = {
        "input": {"widgets": copy.deepcopy(widgets)},
        "output": {"raw_inputs": copy.deepcopy(raw_inputs)},
    }

    s2_calls: list[dict[str, Any]] = []
    s2_final: dict[str, Any] = {}
    s3_record: dict[str, Any] = {}
    s4_record: dict[str, Any] = {}
    s5_record: dict[str, Any] = {}
    s6_record: dict[str, Any] = {}
    s7_record: dict[str, Any] = {}

    orig_decode_vin = composition.decode_vin
    orig_build_vehicle_dna = composition.build_vehicle_dna
    orig_fallback = composition._build_fallback_vin_dna
    orig_derive_horizon = composition._derive_horizon
    orig_build_metadata = composition._build_metadata
    orig_incomplete = composition._incomplete_input
    orig_out_of_range = composition._out_of_range_input
    orig_run_gaslab = composition._run_gaslab
    orig_run_obdlab = composition._run_obdlab
    orig_run_dtclab = composition._run_dtclab
    orig_agg_process = composition.LabPipelineAggregator.process

    def _wrap_decode_vin(vin: str) -> Any:
        res = orig_decode_vin(vin)
        s2_calls.append({"fn": "decode_vin", "input": {"vin": vin}, "output": _to_jsonable(res)})
        return res

    def _wrap_build_vehicle_dna(vin: str, triage: dict[str, Any]) -> Any:
        res = orig_build_vehicle_dna(vin, triage)
        s2_calls.append(
            {
                "fn": "build_vehicle_dna",
                "input": {"vin": vin, "triage": copy.deepcopy(triage)},
                "output": _to_jsonable(res),
            }
        )
        return res

    def _wrap_fallback(vin: str) -> dict[str, Any]:
        res = orig_fallback(vin)
        s2_calls.append({"fn": "_build_fallback_vin_dna", "input": {"vin": vin}, "output": copy.deepcopy(res)})
        return res

    def _wrap_derive_horizon(euro: str | None) -> str:
        res = orig_derive_horizon(euro)
        s2_calls.append({"fn": "_derive_horizon", "input": {"euro": euro}, "output": res})
        return res

    def _wrap_build_metadata(vin_dna: dict[str, Any]) -> Any:
        vin_dna_snap = copy.deepcopy(vin_dna)
        res = orig_build_metadata(vin_dna)
        s2_final["vin_dna"] = vin_dna_snap
        s2_final["metadata"] = _to_jsonable(res)
        return res

    def _wrap_incomplete(
        triage: dict[str, Any],
        gas_inputs: dict[str, Any],
        obd_inputs: Any,
        dtc_inputs: Any,
        vin_dna: dict[str, Any],
    ) -> tuple[str, str] | None:
        res = orig_incomplete(triage, gas_inputs, obd_inputs, dtc_inputs, vin_dna)
        s3_record["incomplete_input"] = {
            "input": {
                "triage": copy.deepcopy(triage),
                "gas_inputs": copy.deepcopy(gas_inputs),
                "obd_inputs": copy.deepcopy(obd_inputs),
                "dtc_inputs": copy.deepcopy(dtc_inputs),
                "vin_dna": copy.deepcopy(vin_dna),
            },
            "output": list(res) if res is not None else None,
        }
        return res

    def _wrap_out_of_range(obd_inputs: Any) -> tuple[str, str] | None:
        res = orig_out_of_range(obd_inputs)
        s3_record["out_of_range_input"] = {
            "input": {"obd_inputs": copy.deepcopy(obd_inputs)},
            "output": list(res) if res is not None else None,
        }
        return res

    def _wrap_run_gaslab(gas_inputs: dict[str, Any], vin_dna: dict[str, Any], cranking: bool = False) -> Any:
        res = orig_run_gaslab(gas_inputs, vin_dna, cranking=cranking)
        s4_record["input"] = {
            "gas_inputs": copy.deepcopy(gas_inputs),
            "vin_dna": copy.deepcopy(vin_dna),
            "cranking": cranking,
        }
        s4_record["output"] = _to_jsonable(res)
        return res

    def _wrap_run_obdlab(obd_inputs: dict[str, Any], vin_dna: dict[str, Any]) -> Any:
        res = orig_run_obdlab(obd_inputs, vin_dna)
        s5_record["input"] = {
            "obd_inputs": copy.deepcopy(obd_inputs),
            "vin_dna": copy.deepcopy(vin_dna),
        }
        s5_record["output"] = _to_jsonable(res)
        return res

    def _wrap_run_dtclab(dtc_inputs: dict[str, Any], vin_dna: dict[str, Any]) -> Any:
        res = orig_run_dtclab(dtc_inputs, vin_dna)
        s6_record["input"] = {
            "dtc_inputs": copy.deepcopy(dtc_inputs),
            "vin_dna": copy.deepcopy(vin_dna),
        }
        s6_record["output"] = _to_jsonable(res)
        return res

    def _wrap_agg_process(self_agg: Any, request: Any) -> Any:
        s7_record["input"] = _to_jsonable(request)
        res = orig_agg_process(self_agg, request)
        s7_record["output"] = _to_jsonable(res)
        return res

    composition.decode_vin = _wrap_decode_vin  # type: ignore[assignment]
    composition.build_vehicle_dna = _wrap_build_vehicle_dna  # type: ignore[assignment]
    composition._build_fallback_vin_dna = _wrap_fallback  # type: ignore[assignment]
    composition._derive_horizon = _wrap_derive_horizon  # type: ignore[assignment]
    composition._build_metadata = _wrap_build_metadata  # type: ignore[assignment]
    composition._incomplete_input = _wrap_incomplete  # type: ignore[assignment]
    composition._out_of_range_input = _wrap_out_of_range  # type: ignore[assignment]
    composition._run_gaslab = _wrap_run_gaslab  # type: ignore[assignment]
    composition._run_obdlab = _wrap_run_obdlab  # type: ignore[assignment]
    composition._run_dtclab = _wrap_run_dtclab  # type: ignore[assignment]
    composition.LabPipelineAggregator.process = _wrap_agg_process  # type: ignore[method-assign]

    prev_log_disable = logging.root.manager.disable
    try:
        logging.disable(logging.WARNING)
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            result = composition.diagnose(raw_inputs)
    finally:
        logging.disable(prev_log_disable)
        composition.decode_vin = orig_decode_vin
        composition.build_vehicle_dna = orig_build_vehicle_dna
        composition._build_fallback_vin_dna = orig_fallback
        composition._derive_horizon = orig_derive_horizon
        composition._build_metadata = orig_build_metadata
        composition._incomplete_input = orig_incomplete
        composition._out_of_range_input = orig_out_of_range
        composition._run_gaslab = orig_run_gaslab
        composition._run_obdlab = orig_run_obdlab
        composition._run_dtclab = orig_run_dtclab
        composition.LabPipelineAggregator.process = orig_agg_process  # type: ignore[method-assign]

    s2_record = {
        "input": {
            "vin": raw_inputs.get("vin"),
            "triage": copy.deepcopy(raw_inputs.get("triage")),
            "overrides": copy.deepcopy(raw_inputs.get("overrides")),
        },
        "calls": s2_calls,
        "output": s2_final,
    }
    s8_record = _run_ui_read_helpers(result)

    trace = {
        "case_id": case_id,
        "dropped_volatile_keys": sorted(VOLATILE_KEYS),
        "stages": {
            "S1": s1_record,
            "S2": s2_record,
            "S3": s3_record,
            "S4": s4_record,
            "S5": s5_record,
            "S6": s6_record,
            "S7": s7_record,
            "S8": s8_record,
        },
    }
    cleaned = strip_volatile(_to_jsonable(trace))
    return cleaned, str(result.diagnostic_verdict.fault_code)


def diff_json(expected: Any, actual: Any, path: str = "$") -> list[str]:
    """Return a list of human-readable path diffs between two JSON structures."""
    diffs: list[str] = []
    if type(expected) is not type(actual):
        return [f"{path} (type {type(expected).__name__} != {type(actual).__name__})"]
    if isinstance(expected, dict):
        all_keys = sorted(set(expected.keys()) | set(actual.keys()))
        for key in all_keys:
            child = f"{path}.{key}"
            if key not in expected:
                diffs.append(f"{child} (unexpected key)")
            elif key not in actual:
                diffs.append(f"{child} (missing key)")
            else:
                diffs.extend(diff_json(expected[key], actual[key], child))
        return diffs
    if isinstance(expected, list):
        if len(expected) != len(actual):
            diffs.append(f"{path} (len {len(expected)} != {len(actual)})")
        for idx, (exp_item, act_item) in enumerate(zip(expected, actual, strict=False)):
            diffs.extend(diff_json(exp_item, act_item, f"{path}[{idx}]"))
        return diffs
    if expected != actual:
        diffs.append(f"{path} ({expected!r} != {actual!r})")
    return diffs


def check_charter_boundaries(charter_path: Path) -> tuple[list[str], int]:
    """Verify ``## Boundary invariants`` has >=1 non-empty invariant row for every B1..B7."""
    if not charter_path.is_file():
        return [f"ERROR charter missing: {charter_path}"], 0

    text = charter_path.read_text(encoding="utf-8")
    lines = text.splitlines()

    in_section = False
    section_lines: list[str] = []
    for line in lines:
        if re.match(r"^##\s+Boundary invariants\s*$", line.strip()):
            in_section = True
            continue
        if in_section and re.match(r"^##\s+", line.strip()):
            break
        if in_section:
            section_lines.append(line)

    counts: dict[str, int] = {b: 0 for b in BOUNDARIES}
    bad_rows: set[str] = set()
    sep_re = re.compile(r"^[\s:\-]+$")

    for line in section_lines:
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if len(cells) < 3:
            continue
        first = cells[0]
        if first.lower() == "boundary" or sep_re.match(first):
            continue
        if first in counts:
            invariant_text = cells[1]
            enforced_text = cells[2]
            if not invariant_text or invariant_text in {"-", "—"} or not enforced_text:
                bad_rows.add(first)
            else:
                counts[first] += 1

    errors: list[str] = []
    for boundary in BOUNDARIES:
        if counts[boundary] == 0 or boundary in bad_rows:
            errors.append(f"ERROR boundary {boundary}")

    return errors, sum(counts.values())


def cmd_build() -> int:
    """Run all three traces and write deterministic JSON files under ``traces/``."""
    TRACES_DIR.mkdir(parents=True, exist_ok=True)
    rows = load_case_rows()
    for case_id in CASE_IDS:
        trace, verdict = trace_case(case_id, rows[case_id])
        out_path = TRACES_DIR / f"{case_id}.json"
        payload = json.dumps(trace, sort_keys=True, indent=1, ensure_ascii=False) + "\n"
        out_path.write_text(payload, encoding="utf-8", newline="\n")
        print(f"TRACE {case_id} stages={len(trace['stages'])} verdict={verdict}")
    return 0


def cmd_check(charter_path: Path) -> int:
    """Re-run traces, compare to saved JSON files, and verify charter boundary invariants."""
    rows = load_case_rows()
    errors: list[str] = []

    for case_id in CASE_IDS:
        actual, verdict = trace_case(case_id, rows[case_id])
        print(f"TRACE {case_id} stages={len(actual['stages'])} verdict={verdict}")
        saved_path = TRACES_DIR / f"{case_id}.json"
        if not saved_path.is_file():
            errors.append(f"ERROR {case_id} $ (missing file {saved_path})")
            continue
        expected = json.loads(saved_path.read_text(encoding="utf-8"))
        for diff in diff_json(expected, actual):
            errors.append(f"ERROR {case_id} {diff}")

    charter_errors, invariant_count = check_charter_boundaries(charter_path)
    errors.extend(charter_errors)

    if errors:
        for line in errors:
            print(line)
        return 1

    print(f"OK logic charter: {len(CASE_IDS)} traces, {len(BOUNDARIES)} boundaries, {invariant_count} invariants")
    return 0


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for ``trace_e2e.py``."""
    parser = argparse.ArgumentParser(description="T-AUD-670 end-to-end logic-audit tracer and verifier.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("build", help="Run the three pinned traces and write traces/<case_id>.json.")
    check_parser = subparsers.add_parser("check", help="Re-run traces, diff against files, and verify CHARTER.md.")
    check_parser.add_argument(
        "--charter",
        type=Path,
        default=DEFAULT_CHARTER,
        help="Path to CHARTER.md to validate (default: audit/logic_20261213/CHARTER.md).",
    )

    args = parser.parse_args(argv)
    if args.command == "build":
        return cmd_build()
    return cmd_check(args.charter)


if __name__ == "__main__":
    raise SystemExit(main())
