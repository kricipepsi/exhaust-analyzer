"""UI payload builder — T-SHIP-UI-2.

Maps flat Streamlit widget values to the structured raw_inputs dict
expected by wired.diagnose().
"""

import json
import re
from dataclasses import dataclass
from typing import Any

# ---------------------------------------------------------------------------
# Shared range constants for numeric inputs
# ---------------------------------------------------------------------------
GAS_CO_MIN = 0.0
GAS_CO_MAX = 15.0
GAS_CO2_MIN = 0.0
GAS_CO2_MAX = 22.0
GAS_HC_MIN = 0
GAS_HC_MAX = 20000
GAS_O2_MIN = 0.0
GAS_O2_MAX = 22.0
GAS_NOX_MIN = 0
GAS_NOX_MAX = 5000
GAS_LAMBDA_MIN = 0.500
GAS_LAMBDA_MAX = 2.000

OBD_RPM_MIN = 0
OBD_RPM_MAX = 8000
OBD_ECT_MIN = -40.0
OBD_ECT_MAX = 140.0
OBD_LOAD_MIN = 0.0
OBD_LOAD_MAX = 100.0
OBD_TRIM_MIN = -100.0
OBD_TRIM_MAX = 99.22
OBD_MAF_MIN = 0.0
OBD_MAF_MAX = 655.35
OBD_O2_DN_MIN = 0.0
OBD_O2_DN_MAX = 1.5

FF_LOAD_MIN = 0.0
FF_LOAD_MAX = 100.0
FF_RPM_MIN = 0
FF_RPM_MAX = 16383
FF_ECT_MIN = -40.0
FF_ECT_MAX = 215.0
FF_TRIM_MIN = -100.0
FF_TRIM_MAX = 99.22
FF_MAP_MIN = 0
FF_MAP_MAX = 255
FF_SPEED_MIN = 0
FF_SPEED_MAX = 255
FF_IGNITION_MIN = -64.0
FF_IGNITION_MAX = 63.5
FF_IAT_MIN = -40.0
FF_IAT_MAX = 215.0
FF_MAF_MIN = 0.0
FF_MAF_MAX = 655.35
FF_THROTTLE_MIN = 0.0
FF_THROTTLE_MAX = 100.0
FF_O2_V_B1S1_MIN = 0.000
FF_O2_V_B1S1_MAX = 1.275
FF_RUNTIME_MIN = 0
FF_RUNTIME_MAX = 65535
FF_FUEL_LEVEL_MIN = 0.0
FF_FUEL_LEVEL_MAX = 100.0

UPSTREAM_O2_NARROWBAND_MIN = 0.0
UPSTREAM_O2_NARROWBAND_MAX = 1.0
UPSTREAM_O2_WIDEBAND_LAMBDA_MIN = 0.7
UPSTREAM_O2_WIDEBAND_LAMBDA_MAX = 1.3
UPSTREAM_O2_WIDEBAND_AFR_MIN = 10.3  # T-AUD-1084: lambda 0.7 x 14.7, rounded inward (a wider AFR aborts the session)
UPSTREAM_O2_WIDEBAND_AFR_MAX = 19.1  # T-AUD-1084: lambda 1.3 x 14.7, rounded inward
# A wideband AFR display is lambda x 14.7 (petrol scale); GASLab's AFR_STOICH is 14.71.
WIDEBAND_AFR_STOICH = 14.7

UPSTREAM_O2_BASIC_CHOICES: dict[str, str] = {
    "Narrowband 0-1V (OEM)": "NARROWBAND",
    "Wideband lambda": "WIDEBAND_LAMBDA",
    "Wideband AFR": "WIDEBAND_AFR",
}
UPSTREAM_O2_OVERRIDE_CHOICES: dict[str, str] = {
    **UPSTREAM_O2_BASIC_CHOICES,
    "Wideband NB-Sim (Aftermarket)": "WIDEBAND_NB_SIM",
}

ADV_CAT_INDEX_MIN = 0.0
ADV_CAT_INDEX_MAX = 2.0
ADV_DELTA_HC_MIN = 0
ADV_DELTA_HC_MAX = 20000
ADV_DELTA_CO_MIN = 0.0
ADV_DELTA_CO_MAX = 15.0
ADV_MAP_BARO_MIN = 0.0
ADV_MAP_BARO_MAX = 50.0
ADV_VOLTAGE_MIN = 0.0
ADV_VOLTAGE_MAX = 18.0
ADV_GND_DROP_MIN = 0.0
ADV_GND_DROP_MAX = 5.0
ADV_O2_MARGIN_MIN = -100.0  # T-AUD-431: a failed monitor has a negative margin
ADV_O2_MARGIN_MAX = 100.0
ADV_MAF_DELTA_MIN = -100.0
ADV_MAF_DELTA_MAX = 100.0
ADV_MAF_GPS_MIN = 0.0
ADV_MAF_GPS_MAX = 500.0
ADV_PRESSURE_MIN = 0.0
ADV_PRESSURE_MAX = 250000.0
ADV_LAMBDA_WOT_MIN = 0.0
ADV_LAMBDA_WOT_MAX = 3.0
ADV_CO2_MIN = 0.0
ADV_CO2_MAX = 22.0
ADV_O2_ELEV_MIN = 0.0
ADV_O2_ELEV_MAX = 22.0
ADV_DTC_COUNT_MIN = 0
ADV_DTC_COUNT_MAX = 100
ADV_WARMUP_MIN = 0
ADV_WARMUP_MAX = 255
ADV_MILES_MIN = 0
ADV_MILES_MAX = 65535
# T-AUD-258: the form takes Mode $01 PID $31 in km (its SAE J1979 unit); the payload converts it to the internal miles.
ADV_KM_SINCE_CLEAR_MIN = 0
ADV_KM_SINCE_CLEAR_MAX = 65535
KM_PER_MILE = 1.609344

@dataclass
class FieldHelp:
    explanation: str
    min_val: float | int | None = None
    max_val: float | int | None = None
    unit: str = ""
    options: list[str] | None = None

    def get_tooltip(self) -> str:
        if self.options is not None:
            opts_str = ", ".join(str(o) for o in self.options)
            return f"{self.explanation}\nOptions: {opts_str}"
        else:
            range_str = f"{self.min_val}–{self.max_val}"
            if self.unit:
                range_str += f" {self.unit}"
            return f"{self.explanation}\nRange: {range_str}"

# The seven non-continuous petrol monitors of Mode $01 PID $01 (SAE J1979);
# misfire, fuel system and components are left out because on a spark-ignition engine they always read complete.
READINESS_MONITORS: tuple[tuple[str, str], ...] = (
    ("readiness_catalyst", "Catalyst"),
    ("readiness_heated_catalyst", "Heated catalyst"),
    ("readiness_evap", "EVAP system"),
    ("readiness_secondary_air", "Secondary air"),
    ("readiness_o2_sensor", "O2 sensor"),
    ("readiness_o2_heater", "O2 sensor heater"),
    ("readiness_egr", "EGR system"),
)
READINESS_STATES: tuple[str, ...] = ("—", "Not supported", "Complete", "Not complete")

# R1/R2 (T-AUD-260): Mode $01 PID $13 O2 sensor presence checkboxes in basic mode (SAE J1979).
PID13_SENSOR_KEYS: tuple[tuple[str, str], ...] = (
    ("pid13_b1s1", "B1S1"),
    ("pid13_b1s2", "B1S2"),
    ("pid13_b2s1", "B2S1"),
    ("pid13_b2s2", "B2S2"),
)


def derive_pid13_o2_gates(widgets: dict[str, Any]) -> tuple[int, bool]:
    """Derive (number_of_banks, downstream_o2_present) from the four PID $13 checkboxes."""
    b1s1, b1s2, b2s1, b2s2 = (bool(widgets.get(key)) for key, _ in PID13_SENSOR_KEYS)
    if not (b1s1 or b1s2 or b2s1 or b2s2):
        return (1, False)
    banks = 2 if (b2s1 or b2s2) else 1
    downstream = bool(b1s2 or b2s2)
    return (banks, downstream)


def derive_readiness_supported_complete(widgets: dict[str, Any]) -> bool | None:
    """Derive C9 readiness_supported_complete_bool from the seven PID $01 monitor selects."""
    states = [widgets.get(key, "—") or "—" for key, _ in READINESS_MONITORS]
    if any(s == "Not complete" for s in states):
        return False
    if "—" in states or "Complete" not in states:
        return None
    return True


# T-AUD-261 (RULING_T-AUD-256, SAE J1979 Service $04): a clear erases the evidence this form asks for.
CLEAR_DTC_WARNING = (
    "Read everything before you clear codes: a Mode $04 clear erases the readiness bits, the DTCs, the freeze frame, "
    "the $05 and $06 test results and the distance and time counters (PIDs $21, $30, $31, $4D, $4E)."
)

# T-AUD-1082: shared scan-tool PID guidance for basic-mode and override upstream O2 selectors.
UPSTREAM_O2_TYPE_HINT = (
    "Scan tool PIDs $14-$1B (volts) mean narrowband; $24-$2B or $34-$3B mean factory wideband. "
    "Choose lambda or AFR to match the value the tool shows (1.00 or 14.7 when warm). "
    "With a standalone ECU or an aftermarket wideband gauge, enter the lambda or AFR that its software or display shows."
)

FIELD_HELP: dict[str, FieldHelp] = {
    # Sidebar control fields
    "vin": FieldHelp(
        explanation=(
            "Technician-entered 17-character VIN used to decode vehicle engine, equipment, and calibration priors. "
            "A scan tool can also read it from the ECU: Mode $09 InfoType $02 (ignition on, engine off)."
        ),
        min_val=17,
        max_val=17,
        unit="characters"
    ),
    "gas_module": FieldHelp(
        explanation="Enables tailpipe exhaust gas analyzer measurement inputs. Required for every run except an engine that will not start: the diagnosis needs the five low-idle readings (HC, CO, CO₂, O₂, NOx).",
        options=["Checked", "Unchecked"]
    ),
    "obd_module": FieldHelp(
        explanation="Enables live on-board diagnostic parameter inputs.",
        options=["Checked", "Unchecked"]
    ),
    "dtc_module": FieldHelp(
        explanation="Enables diagnostic trouble code and freeze frame inputs.",
        options=["Checked", "Unchecked"]
    ),
    "dna_module": FieldHelp(
        explanation="Enables vehicle identification number decoding for hardware layout gating.",
        options=["Checked", "Unchecked"]
    ),
    "use_decoded_dna": FieldHelp(
        explanation="Locks the decoded vehicle specification for active field gating.",
        options=["Checked", "Unchecked"]
    ),
    "basic_upstream_o2_type": FieldHelp(
        explanation=f"Upstream oxygen sensor type for basic mode (narrowband by default). {UPSTREAM_O2_TYPE_HINT}",
        options=list(UPSTREAM_O2_BASIC_CHOICES),
    ),
    "override_upstream_o2_type": FieldHelp(
        explanation=(
            "Overrides the decoded upstream oxygen sensor type for factory wideband or aftermarket setups. "
            f"{UPSTREAM_O2_TYPE_HINT}"
        ),
        options=["Auto (VIN-decoded)", *UPSTREAM_O2_OVERRIDE_CHOICES],
    ),
    "override_de_cat": FieldHelp(
        explanation="Flags the vehicle as having its catalytic converter physically removed.",
        options=["Checked", "Unchecked"]
    ),
    "dtc_memory_status": FieldHelp(
        explanation="Indicates if DTC memory was cleared recently, gating monitor readiness evaluation.",
        options=["Normal", "Recently cleared (<50 mi)"]
    ),
    "triage_tier_1": FieldHelp(
        explanation="The primary customer concern or diagnostic starting point.",
        options=["🚫 Vehicle Won't Start", "🔧 Rough Idle / Shudder", "⬇️ Lack of Power / Hesitation", "⛽ Poor Economy / Fuel Odour", "🛑 Engine Dies / Stalls", "💨 Visible Exhaust Smoke", "🛢️ Oil Consumption"]
    ),
    "triage_tier_2": FieldHelp(
        explanation="The sub-filter or specific category of the primary concern.",
        options=["Specific category of concern depending on Tier 1"]
    ),
    "triage_occurs_during": FieldHelp(
        explanation="Environmental conditions under which the symptom occurs.",
        options=["Always", "Cold only", "Hot only", "Intermittent"]
    ),
    "triage_engine_state": FieldHelp(
        explanation="The engine operating state when the symptom is observed.",
        options=["Running", "Cranking", "Won't start"]
    ),
    # Low Idle Gas
    "gas_co": FieldHelp(
        explanation="Tailpipe carbon monoxide concentration used for combustion efficiency analysis.",
        min_val=GAS_CO_MIN,
        max_val=GAS_CO_MAX,
        unit="%"
    ),
    "gas_co2": FieldHelp(
        explanation="Tailpipe carbon dioxide concentration used to verify probe depth and combustion efficiency.",
        min_val=GAS_CO2_MIN,
        max_val=GAS_CO2_MAX,
        unit="%"
    ),
    "gas_hc": FieldHelp(
        explanation="Tailpipe unburned hydrocarbon concentration indicating incomplete combustion or misfires.",
        min_val=GAS_HC_MIN,
        max_val=GAS_HC_MAX,
        unit="ppm"
    ),
    "gas_o2": FieldHelp(
        explanation="Tailpipe oxygen concentration indicating lean mixtures, dilution, or exhaust leaks.",
        min_val=GAS_O2_MIN,
        max_val=GAS_O2_MAX,
        unit="%"
    ),
    "gas_nox": FieldHelp(
        explanation="Tailpipe nitrogen oxides concentration indicating high combustion temperatures or catalyst failure.",
        min_val=GAS_NOX_MIN,
        max_val=GAS_NOX_MAX,
        unit="ppm"
    ),
    "gas_lambda_measured": FieldHelp(
        explanation="Measured lambda from gas analyzer, used as a feedback source when OBD is unavailable.",
        min_val=GAS_LAMBDA_MIN,
        max_val=GAS_LAMBDA_MAX,
        unit=""
    ),
    # High Idle Gas
    "gas_co_high": FieldHelp(
        explanation="High-idle tailpipe carbon monoxide concentration used to verify catalyst function under load. High idle is used only when all five values (HC, CO, CO₂, O₂, NOx) are entered; a partial set is ignored.",
        min_val=GAS_CO_MIN,
        max_val=GAS_CO_MAX,
        unit="%"
    ),
    "gas_co2_high": FieldHelp(
        explanation="High-idle tailpipe carbon dioxide concentration used to verify catalyst function under load. High idle is used only when all five values (HC, CO, CO₂, O₂, NOx) are entered; a partial set is ignored.",
        min_val=GAS_CO2_MIN,
        max_val=GAS_CO2_MAX,
        unit="%"
    ),
    "gas_hc_high": FieldHelp(
        explanation="High-idle tailpipe unburned hydrocarbon concentration indicating incomplete combustion under load. High idle is used only when all five values (HC, CO, CO₂, O₂, NOx) are entered; a partial set is ignored.",
        min_val=GAS_HC_MIN,
        max_val=GAS_HC_MAX,
        unit="ppm"
    ),
    "gas_o2_high": FieldHelp(
        explanation="High-idle tailpipe oxygen concentration indicating combustion status or exhaust leaks under load. High idle is used only when all five values (HC, CO, CO₂, O₂, NOx) are entered; a partial set is ignored.",
        min_val=GAS_O2_MIN,
        max_val=GAS_O2_MAX,
        unit="%"
    ),
    "gas_nox_high": FieldHelp(
        explanation="High-idle tailpipe nitrogen oxides concentration indicating catalyst function under load. High idle is used only when all five values (HC, CO, CO₂, O₂, NOx) are entered; a partial set is ignored.",
        min_val=GAS_NOX_MIN,
        max_val=GAS_NOX_MAX,
        unit="ppm"
    ),
    "gas_engine_state": FieldHelp(
        explanation="Exhaust gas analyzer target engine speed state.",
        options=["STABILIZED_IDLE", "HIGH_IDLE"]
    ),
    "gas_block_test_passed": FieldHelp(
        explanation="Coolant chemical block test: tick when it finds combustion gases in the coolant. GASLab then reads a low-CO₂, high-HC sample as an internal coolant leak.",
        options=["Checked", "Unchecked"]
    ),
    # OBD basic fields
    "obd_engine_rpm": FieldHelp(
        explanation="Engine speed reported by the ECU, used to identify current diagnostic operating regime.",
        min_val=OBD_RPM_MIN,
        max_val=OBD_RPM_MAX,
        unit="RPM"
    ),
    "obd_coolant_temp_c": FieldHelp(
        explanation="Engine coolant temperature used to verify the engine is fully warmed up.",
        min_val=OBD_ECT_MIN,
        max_val=OBD_ECT_MAX,
        unit="°C"
    ),
    "obd_calculated_engine_load_pct": FieldHelp(
        explanation="Calculated engine load indicating current engine torque demand.",
        min_val=OBD_LOAD_MIN,
        max_val=OBD_LOAD_MAX,
        unit="%"
    ),
    "obd_shrtft1": FieldHelp(
        explanation="Short-term fuel trim for cylinder bank 1 representing immediate fuel feedback correction.",
        min_val=OBD_TRIM_MIN,
        max_val=OBD_TRIM_MAX,
        unit="%"
    ),
    "obd_longft1": FieldHelp(
        explanation="Long-term fuel trim for cylinder bank 1 representing learned fuel feedback correction.",
        min_val=OBD_TRIM_MIN,
        max_val=OBD_TRIM_MAX,
        unit="%"
    ),
    "obd_shrtft2": FieldHelp(
        explanation="Short-term fuel trim for cylinder bank 2 representing immediate fuel feedback correction.",
        min_val=OBD_TRIM_MIN,
        max_val=OBD_TRIM_MAX,
        unit="%"
    ),
    "obd_longft2": FieldHelp(
        explanation="Long-term fuel trim for cylinder bank 2 representing learned fuel feedback correction.",
        min_val=OBD_TRIM_MIN,
        max_val=OBD_TRIM_MAX,
        unit="%"
    ),
    "obd_mass_airflow_gps": FieldHelp(
        explanation="Mass airflow sensor reading indicating total air mass entering the engine.",
        min_val=OBD_MAF_MIN,
        max_val=OBD_MAF_MAX,
        unit="g/s"
    ),
    "obd_upstream_o2_val": FieldHelp(
        explanation="Upstream narrowband oxygen sensor voltage.",
        min_val=UPSTREAM_O2_NARROWBAND_MIN,
        max_val=UPSTREAM_O2_NARROWBAND_MAX,
        unit="V"
    ),
    "obd_upstream_o2_lambda": FieldHelp(
        explanation="Upstream wideband oxygen sensor reading as lambda (1.0 = stoichiometric).",
        min_val=UPSTREAM_O2_WIDEBAND_LAMBDA_MIN,
        max_val=UPSTREAM_O2_WIDEBAND_LAMBDA_MAX,
        unit="λ"
    ),
    "obd_upstream_o2_afr": FieldHelp(
        explanation="Upstream wideband oxygen sensor reading as air-fuel ratio (14.7 = stoichiometric for petrol).",
        min_val=UPSTREAM_O2_WIDEBAND_AFR_MIN,
        max_val=UPSTREAM_O2_WIDEBAND_AFR_MAX,
        unit="AFR"
    ),
    "obd_downstream_o2_v": FieldHelp(
        explanation="Downstream sensor S12 voltage indicating post-catalyst oxygen levels and sensor bias.",
        min_val=OBD_O2_DN_MIN,
        max_val=OBD_O2_DN_MAX,
        unit="V"
    ),
    "obd_fuel_sys_status": FieldHelp(
        explanation="Fuel system loop status reported by the PCM.",
        options=["CL", "OL", "OL_DRIVE", "OL_FAULT"]
    ),
    # DTC basic fields
    "dtc_active_mil": FieldHelp(
        explanation="ECU command status for the Malfunction Indicator Lamp.",
        options=["Checked", "Unchecked"]
    ),
    "dtc_mil_flashing": FieldHelp(
        explanation="MIL flashing indicating active, catalyst-damaging misfires.",
        options=["Checked", "Unchecked"]
    ),
    "dtc_confirmed": FieldHelp(
        explanation="Confirmed Diagnostic Trouble Codes stored in scanner Mode $03.",
        options=["List of 5-character alphanumeric fault codes"]
    ),
    "dtc_pending": FieldHelp(
        explanation="Pending Diagnostic Trouble Codes stored in scanner Mode $07.",
        options=["List of 5-character alphanumeric fault codes"]
    ),
    "dtc_permanent": FieldHelp(
        explanation="Permanent Diagnostic Trouble Codes stored in scanner Mode $0A.",
        options=["List of 5-character alphanumeric fault codes"]
    ),
    "mode06_monitors": FieldHelp(
        explanation="Mode $06 on-board monitor diagnostic test results.",
        options=["List of monitor dicts"]
    ),
    "mode06_monitor_id": FieldHelp(
        explanation="The standardized hex identifier for the monitor (MID) and test (TID).",
        options=["MID_XX_TID_YY hex format"]
    ),
    "mode06_margin_pct": FieldHelp(
        explanation="The margin remaining before the test limit is exceeded.",
        min_val=-100.0,
        max_val=100.0,
        unit="%"
    ),
    # FF fields
    "ff_calculated_load_pct": FieldHelp(
        explanation="Calculated engine load percentage stored at the time of the fault.",
        min_val=FF_LOAD_MIN,
        max_val=FF_LOAD_MAX,
        unit="%"
    ),
    "ff_engine_rpm": FieldHelp(
        explanation="Engine speed stored at the time of the fault.",
        min_val=FF_RPM_MIN,
        max_val=FF_RPM_MAX,
        unit="RPM"
    ),
    "ff_coolant_temp_c": FieldHelp(
        explanation="Engine coolant temperature stored at the time of the fault.",
        min_val=FF_ECT_MIN,
        max_val=FF_ECT_MAX,
        unit="°C"
    ),
    "ff_short_term_ft1": FieldHelp(
        explanation="Short-term fuel trim for bank 1 stored at the time of the fault.",
        min_val=FF_TRIM_MIN,
        max_val=FF_TRIM_MAX,
        unit="%"
    ),
    "ff_long_term_ft1": FieldHelp(
        explanation="Long-term fuel trim for bank 1 stored at the time of the fault.",
        min_val=FF_TRIM_MIN,
        max_val=FF_TRIM_MAX,
        unit="%"
    ),
    "ff_manifold_pressure_kpa": FieldHelp(
        explanation="Manifold absolute pressure stored at the time of the fault.",
        min_val=FF_MAP_MIN,
        max_val=FF_MAP_MAX,
        unit="kPa"
    ),
    "ff_vehicle_speed_kmh": FieldHelp(
        explanation="Vehicle speed stored at the time of the fault.",
        min_val=FF_SPEED_MIN,
        max_val=FF_SPEED_MAX,
        unit="km/h"
    ),
    "ff_ignition_advance_deg": FieldHelp(
        explanation="Ignition timing advance stored at the time of the fault.",
        min_val=FF_IGNITION_MIN,
        max_val=FF_IGNITION_MAX,
        unit="°BTDC"
    ),
    "ff_intake_air_temp_c": FieldHelp(
        explanation="Intake air temperature stored at the time of the fault.",
        min_val=FF_IAT_MIN,
        max_val=FF_IAT_MAX,
        unit="°C"
    ),
    "ff_maf_gps": FieldHelp(
        explanation="Mass airflow sensor reading stored at the time of the fault.",
        min_val=FF_MAF_MIN,
        max_val=FF_MAF_MAX,
        unit="g/s"
    ),
    "ff_throttle_pos_pct": FieldHelp(
        explanation="Absolute throttle position stored at the time of the fault.",
        min_val=FF_THROTTLE_MIN,
        max_val=FF_THROTTLE_MAX,
        unit="%"
    ),
    "ff_fuel_system_status": FieldHelp(
        explanation="Fuel system status loop state stored at the time of the fault.",
        options=["CL", "OL", "OL_DRIVE", "OL_FAULT"]
    ),
    "ff_add_extended": FieldHelp(
        explanation="Enables entry of optional extended freeze-frame parameters.",
        options=["Checked", "Unchecked"]
    ),
    "ff_short_term_ft2": FieldHelp(
        explanation="Short-term fuel trim for bank 2 stored at the time of the fault.",
        min_val=FF_TRIM_MIN,
        max_val=FF_TRIM_MAX,
        unit="%"
    ),
    "ff_long_term_ft2": FieldHelp(
        explanation="Long-term fuel trim for bank 2 stored at the time of the fault.",
        min_val=FF_TRIM_MIN,
        max_val=FF_TRIM_MAX,
        unit="%"
    ),
    "ff_o2_voltage_b1s1": FieldHelp(
        explanation="Upstream oxygen sensor voltage stored at the time of the fault.",
        min_val=FF_O2_V_B1S1_MIN,
        max_val=FF_O2_V_B1S1_MAX,
        unit="V"
    ),
    "ff_barometric_pressure_kpa": FieldHelp(
        explanation="Barometric pressure stored at the time of the fault.",
        min_val=FF_MAP_MIN,
        max_val=FF_MAP_MAX,
        unit="kPa"
    ),
    "ff_commanded_egr_pct": FieldHelp(
        explanation="Commanded EGR valve duty cycle stored at the time of the fault.",
        min_val=FF_THROTTLE_MIN,
        max_val=FF_THROTTLE_MAX,
        unit="%"
    ),
    "ff_run_time_since_start_sec": FieldHelp(
        explanation="Engine run time since start stored at the time of the fault.",
        min_val=FF_RUNTIME_MIN,
        max_val=FF_RUNTIME_MAX,
        unit="s"
    ),
    "ff_fuel_level_pct": FieldHelp(
        explanation="Fuel tank level percentage stored at the time of the fault.",
        min_val=FF_FUEL_LEVEL_MIN,
        max_val=FF_FUEL_LEVEL_MAX,
        unit="%"
    ),
    # Advanced workshop signals C2..C9
    "catalyst_index_ratio": FieldHelp(
        explanation="Mode $06 catalyst switch ratio between upstream and downstream oxygen sensors.",
        min_val=ADV_CAT_INDEX_MIN,
        max_val=ADV_CAT_INDEX_MAX,
        unit=""
    ),
    "stft_idle_pct": FieldHelp(
        explanation="Short-term fuel trim deviation at idle used to identify fuel delivery skew.",
        min_val=OBD_TRIM_MIN,
        max_val=OBD_TRIM_MAX,
        unit="%"
    ),
    "ltft_idle_pct": FieldHelp(
        explanation="Long-term fuel trim deviation at idle used to identify fuel delivery skew.",
        min_val=OBD_TRIM_MIN,
        max_val=OBD_TRIM_MAX,
        unit="%"
    ),
    "stft_2500_pct": FieldHelp(
        explanation="Short-term fuel trim deviation at 2500 RPM used to identify fuel delivery skew.",
        min_val=OBD_TRIM_MIN,
        max_val=OBD_TRIM_MAX,
        unit="%"
    ),
    "ltft_2500_pct": FieldHelp(
        explanation="Long-term fuel trim deviation at 2500 RPM used to identify fuel delivery skew.",
        min_val=OBD_TRIM_MIN,
        max_val=OBD_TRIM_MAX,
        unit="%"
    ),
    "koeo_map_baro_delta_kpa": FieldHelp(
        explanation="Absolute difference between MAP and barometric pressure at key-on engine-off.",
        min_val=ADV_MAP_BARO_MIN,
        max_val=ADV_MAP_BARO_MAX,
        unit="kPa"
    ),
    "module_voltage_loaded_v": FieldHelp(
        explanation="ECU operating voltage under load used to verify supply circuit integrity.",
        min_val=ADV_VOLTAGE_MIN,
        max_val=ADV_VOLTAGE_MAX,
        unit="V"
    ),
    "dlc_signal_ground_drop_v": FieldHelp(
        explanation="Voltage drop on the diagnostic link connector signal ground wire.",
        min_val=ADV_GND_DROP_MIN,
        max_val=ADV_GND_DROP_MAX,
        unit="V"
    ),
    "bidirectional_fuel_response_ok_bool": FieldHelp(
        explanation="Indicates if fuel system commands elicit the expected oxygen sensor response.",
        options=["—", "True", "False"]
    ),
    "mode06_o2_response_margin_pct": FieldHelp(
        explanation="Mode $06 oxygen sensor response rate monitor margin percentage.",
        min_val=ADV_O2_MARGIN_MIN,
        max_val=ADV_O2_MARGIN_MAX,
        unit="%"
    ),
    "maf_actual_calc_delta_pct_idle": FieldHelp(
        explanation="Percentage difference between measured and calculated mass airflow at idle.",
        min_val=ADV_MAF_DELTA_MIN,
        max_val=ADV_MAF_DELTA_MAX,
        unit="%"
    ),
    "maf_actual_calc_delta_pct_2500": FieldHelp(
        explanation="Percentage difference between measured and calculated mass airflow at 2500 RPM.",
        min_val=ADV_MAF_DELTA_MIN,
        max_val=ADV_MAF_DELTA_MAX,
        unit="%"
    ),
    "maf_gps_idle": FieldHelp(
        explanation="Measured mass airflow rate at idle operating point.",
        min_val=ADV_MAF_GPS_MIN,
        max_val=ADV_MAF_GPS_MAX,
        unit="g/s"
    ),
    "maf_gps_2500": FieldHelp(
        explanation="Measured mass airflow rate at 2500 RPM operating point.",
        min_val=ADV_MAF_GPS_MIN,
        max_val=ADV_MAF_GPS_MAX,
        unit="g/s"
    ),
    "calc_airflow_gps_idle": FieldHelp(
        explanation="Calculated/modeled mass airflow rate at idle operating point.",
        min_val=ADV_MAF_GPS_MIN,
        max_val=ADV_MAF_GPS_MAX,
        unit="g/s"
    ),
    "calc_airflow_gps_2500": FieldHelp(
        explanation="Calculated/modeled mass airflow rate at 2500 RPM operating point.",
        min_val=ADV_MAF_GPS_MIN,
        max_val=ADV_MAF_GPS_MAX,
        unit="g/s"
    ),
    "stft_load_pct": FieldHelp(
        explanation="Short-term fuel trim deviation under engine load.",
        min_val=OBD_TRIM_MIN,
        max_val=OBD_TRIM_MAX,
        unit="%"
    ),
    "ltft_load_pct": FieldHelp(
        explanation="Long-term fuel trim deviation under engine load.",
        min_val=OBD_TRIM_MIN,
        max_val=OBD_TRIM_MAX,
        unit="%"
    ),
    "calc_load_wot_pct": FieldHelp(
        explanation="Calculated engine load under wide-open throttle conditions.",
        min_val=FF_LOAD_MIN,
        max_val=FF_LOAD_MAX,
        unit="%"
    ),
    "fuel_rail_pressure_load_kpa": FieldHelp(
        explanation="Fuel rail pressure under engine load, port or direct injection, in kPa gauge (above atmosphere).",
        min_val=ADV_PRESSURE_MIN,
        max_val=ADV_PRESSURE_MAX,
        unit="kPa"
    ),
    "fuel_rail_pressure_desired_load_kpa": FieldHelp(
        explanation="ECU desired fuel rail pressure at the same load point, in kPa gauge like the actual reading. A fuel delivery shortfall is flagged when actual is below 75 % of desired.",
        min_val=ADV_PRESSURE_MIN,
        max_val=ADV_PRESSURE_MAX,
        unit="kPa"
    ),
    "wideband_lambda_wot": FieldHelp(
        explanation="Measured wideband lambda under wide-open throttle conditions.",
        min_val=ADV_LAMBDA_WOT_MIN,
        max_val=ADV_LAMBDA_WOT_MAX,
        unit=""
    ),
    "co2_idle_pct": FieldHelp(
        explanation="Tailpipe carbon dioxide concentration at idle used to verify lean mixtures.",
        min_val=ADV_CO2_MIN,
        max_val=ADV_CO2_MAX,
        unit="%"
    ),
    "tailpipe_o2_elevation_pct": FieldHelp(
        explanation="Elevated tailpipe oxygen concentration at idle indicating dilution.",
        min_val=ADV_O2_ELEV_MIN,
        max_val=ADV_O2_ELEV_MAX,
        unit="%"
    ),
    "downstream_o2_v": FieldHelp(
        explanation="Downstream oxygen sensor voltage used to detect sensor bias.",
        min_val=OBD_O2_DN_MIN,
        max_val=OBD_O2_DN_MAX,
        unit="V"
    ),
    "propane_trim_shift_pct": FieldHelp(
        explanation="Fuel trim shift percentage observed during propane enrichment test.",
        min_val=ADV_MAF_DELTA_MIN,
        max_val=ADV_MAF_DELTA_MAX,
        unit="%"
    ),
    "readiness_monitor": FieldHelp(
        explanation="Mode $01 PID $01 readiness of one non-continuous monitor: not supported by this car, complete, or not complete. Leave — when not read.",
        options=list(READINESS_STATES),
    ),
    "stored_dtc_count": FieldHelp(
        explanation="Count of stored diagnostic trouble codes in ECU memory.",
        min_val=ADV_DTC_COUNT_MIN,
        max_val=ADV_DTC_COUNT_MAX,
        unit="codes"
    ),
    "pending_dtc_count": FieldHelp(
        explanation="Count of pending diagnostic trouble codes in ECU memory.",
        min_val=ADV_DTC_COUNT_MIN,
        max_val=ADV_DTC_COUNT_MAX,
        unit="codes"
    ),
    "permanent_dtc_count": FieldHelp(
        explanation="Count of permanent diagnostic trouble codes in ECU memory.",
        min_val=ADV_DTC_COUNT_MIN,
        max_val=ADV_DTC_COUNT_MAX,
        unit="codes"
    ),
    "mode06_min_margin_pct": FieldHelp(
        explanation="Minimum pass margin among all monitored Mode $06 tests.",
        min_val=-100.0,
        max_val=100.0,
        unit="%"
    ),
    "warmup_cycles_since_clear": FieldHelp(
        explanation="Number of engine warm-up cycles since DTC memory was cleared.",
        min_val=ADV_WARMUP_MIN,
        max_val=ADV_WARMUP_MAX,
        unit="cycles"
    ),
    "km_since_clear": FieldHelp(
        explanation=(
            "Distance driven since the DTC memory was cleared: Mode $01 PID $31, in km as SAE J1979 reports it. "
            "If your scan tool shows miles, multiply by 1.609344 and round to whole km."
        ),
        min_val=ADV_KM_SINCE_CLEAR_MIN,
        max_val=ADV_KM_SINCE_CLEAR_MAX,
        unit="km"
    ),
    "clear_counters_unsupported": FieldHelp(
        explanation=(
            "Tick only if your scan tool shows that the car does not support PID $30 (warm-ups since clear) and "
            "PID $31 (distance since clear). Many EU and pre-2005 cars do not. "
            "Leave it unticked if you simply did not read them."
        ),
        options=["Checked", "Unchecked"]
    ),

    # Non-widget internal logic control flags accessed from widgets dictionary
    "active_number_of_banks": FieldHelp(
        explanation="Number of active engine cylinder banks decoded from VIN.",
        options=["1", "2"]
    ),
    "active_has_maf_sensor": FieldHelp(
        explanation="Indicates if a Mass Airflow sensor is present in the decoded architecture.",
        options=["True", "False"]
    ),
    "active_has_map_sensor": FieldHelp(
        explanation="Indicates if a Manifold Absolute Pressure sensor is present in the decoded architecture.",
        options=["True", "False"]
    ),
    "active_upstream_o2_type": FieldHelp(
        explanation="Decoded oxygen sensor type for the upstream position.",
        options=["NARROWBAND", "WIDEBAND_AFR", "WIDEBAND_LAMBDA", "WIDEBAND_NB_SIM", "NONE"]
    ),
    "active_downstream_o2_present": FieldHelp(
        explanation="Indicates if a downstream oxygen sensor is present in the decoded architecture.",
        options=["True", "False"]
    ),
    "active_cylinder_count": FieldHelp(
        explanation="Decoded engine cylinder count.",
        min_val=1,
        max_val=12,
        unit="cylinders"
    ),
    "active_egr_equipped": FieldHelp(
        explanation="Indicates if an EGR system is present in the decoded architecture.",
        options=["True", "False"]
    ),
    "active_induction_type": FieldHelp(
        explanation="Decoded engine induction system type.",
        options=["NA", "TURBO", "SUPER"]
    ),
    "vin_confidence": FieldHelp(
        explanation="Decoding confidence tier of the supplied VIN.",
        options=["HIGH", "PARTIAL", "NONE"]
    ),
    "pid13_o2_present": FieldHelp(
        explanation=(
            "PID $13: bits 0-3 bank 1 sensors 1-4, bits 4-7 bank 2; "
            "sensor 1 is before the catalyst, sensor 2 after it."
        ),
        options=["Checked", "Unchecked"],
    ),
}



# Human to internal symptom mapping (18 catalog combinations + oil_consumption)
TIER1_UI_TO_INTERNAL = {
    "🚫 Vehicle Won't Start": "vehicle_starting_issues",
    "🔧 Rough Idle / Shudder": "rough_idle_shudder",
    "⬇️ Lack of Power / Hesitation": "lack_of_power_hesitation",
    "⛽ Poor Economy / Fuel Odour": "poor_economy_fuel_odor_sound",
    "🛑 Engine Dies / Stalls": "engine_dies_or_stalls",
    "💨 Visible Exhaust Smoke": "visible_exhaust_smoke",
    "🛢️ Oil Consumption": "oil_consumption",
}

TIER2_UI_TO_INTERNAL = {
    # vehicle_starting_issues
    "No crank / silent": "no_crank_silent",
    "Fast crank / whining": "fast_crank_whining",
    "Normal crank / zero RPM (prolonged crank)": "prolonged_crank_hard_start",
    # rough_idle_shudder
    "Constant shudder / vibration": "constant_vibration_shudder",
    "Surging / hunting idle": "surging_hunting_idle",
    "Stalls on cold start": "stalls_on_cold_start",
    # lack_of_power_hesitation
    "Flat / sluggish always": "flat_sluggish_always",
    "Hesitation at throttle tip-in": "hesitation_throttle_tip_in",
    "Sudden jerk / stumble": "sudden_jerk_stumble",
    # poor_economy_fuel_odor_sound
    "Just poor MPG": "just_poor_mpg",
    "Strong fuel smell": "strong_fuel_smell",
    "Knock / pinging under load": "knock_pinging_under_load",
    # engine_dies_or_stalls
    "When coasting to stop": "when_coasting_to_stop",
    "Intermittent / random cutout": "intermittent_random_cutout",
    "Backfire / loud pop": "backfire_loud_pop",
    # visible_exhaust_smoke
    "Black smoke": "black_smoke",
    "Blue / oily smell": "blue_oily_smell",
    "White / sweet smell": "white_sweet_smell",
    # oil_consumption
    "Blue smoke on cold start that clears": "blue_smoke_on_cold_start_clears",
    "Blue smoke under acceleration": "blue_smoke_under_acceleration",
    "Oil loss without visible smoke": "oil_loss_no_visible_smoke",
}

OCCURS_UI_TO_INTERNAL = {
    "Always": "always",
    "Cold only": "cold_only",
    "Hot only": "hot_only",
    "Intermittent": "intermittent",
}

ENGINE_STATE_UI_TO_INTERNAL = {
    "Running": "running",
    "Cranking": "cranking",
    "Won't start": "will_not_start",
}


@dataclass(frozen=True)
class FieldIssue:
    """One field warning shown before a run; ``field`` is the widget key."""

    field: str
    message: str


_DTC_TOKEN_RE = re.compile(r"^[BCPU][0-3][0-9A-F]{3}$")  # wiki: dtclab vocabulary.py DTC_REGEX (§2.3, §10)
_MID_KEY_RE = re.compile(r"^MID_[0-9A-F]{2}_TID_[0-9A-F]{2}$")  # wiki: dtclab mode06_result.py MID_KEY_PATTERN (§13.1)
_DTC_SPLIT_RE = re.compile(r"[\s,;/]+")
_DTC_NOTE_RE = re.compile(r"\([^)]*\)")  # a parenthesised note such as "(pending)" is not a token

GAS_LOW_IDLE_FIELDS = {
    "gas_hc": "Low-idle HC (ppm)",
    "gas_co": "Low-idle CO (%)",
    "gas_co2": "Low-idle CO₂ (%)",
    "gas_o2": "Low-idle O₂ (%)",
    "gas_nox": "Low-idle NOx (ppm)",
}
GAS_HIGH_IDLE_FIELDS = {
    "gas_hc_high": "High-idle HC (ppm)",
    "gas_co_high": "High-idle CO (%)",
    "gas_co2_high": "High-idle CO₂ (%)",
    "gas_o2_high": "High-idle O₂ (%)",
    "gas_nox_high": "High-idle NOx (ppm)",
}
OBD_REQUIRED_FIELDS = {
    "obd_upstream_o2_val": "Upstream O₂",
    "obd_shrtft1": "STFT B1 (%)",
    "obd_longft1": "LTFT B1 (%)",
    "obd_engine_rpm": "Engine RPM",
    "obd_coolant_temp_c": "Coolant temp (°C)",
}
OBD_BANK2_REQUIRED_FIELDS = {
    "obd_shrtft2": "STFT B2 (%)",
    "obd_longft2": "LTFT B2 (%)",
}
FF_REQUIRED_FIELDS = {
    "ff_calculated_load_pct": "Freeze frame: calculated load (%)",
    "ff_engine_rpm": "Freeze frame: engine RPM",
    "ff_coolant_temp_c": "Freeze frame: coolant temp (°C)",
    "ff_short_term_ft1": "Freeze frame: STFT B1 (%)",
    "ff_long_term_ft1": "Freeze frame: LTFT B1 (%)",
    "ff_manifold_pressure_kpa": "Freeze frame: MAP (kPa)",
    "ff_vehicle_speed_kmh": "Freeze frame: vehicle speed (km/h)",
    "ff_ignition_advance_deg": "Freeze frame: ignition advance (°)",
    "ff_intake_air_temp_c": "Freeze frame: intake air temp (°C)",
    "ff_maf_gps": "Freeze frame: MAF (g/s)",
    "ff_throttle_pos_pct": "Freeze frame: throttle position (%)",
    "ff_fuel_system_status": "Freeze frame: fuel system status",
}
DTC_TEXT_FIELDS = {"dtc_confirmed": "$03", "dtc_pending": "$07", "dtc_permanent": "$0A"}


def _is_blank(value: Any) -> bool:
    return value is None or str(value).strip() == ""


def split_dtc_tokens(text: Any) -> tuple[list[str], list[str]]:
    """Split a pasted DTC list into (valid codes, invalid tokens).

    Separators are whitespace, ``,``, ``;`` and ``/``; a parenthesised note is dropped.
    """
    cleaned = _DTC_NOTE_RE.sub(" ", str(text or "")).upper()
    valid: list[str] = []
    invalid: list[str] = []
    for token in _DTC_SPLIT_RE.split(cleaned):
        if token:
            (valid if _DTC_TOKEN_RE.match(token) else invalid).append(token)
    return valid, invalid


def _mode06_rows(widgets: dict[str, Any]) -> tuple[dict[str, float], list[str]]:
    """Return (valid Monitor-ID -> margin, invalid Monitor IDs) from the repeating rows."""
    valid: dict[str, float] = {}
    invalid: list[str] = []
    for mon in widgets.get("mode06_monitors") or []:
        mid = str(mon.get("monitor_id") or "").strip().upper()
        margin = mon.get("margin_pct")
        if not mid or margin is None:
            continue
        if not _MID_KEY_RE.match(mid):
            invalid.append(mid)
            continue
        try:
            valid[mid] = float(margin)
        except (TypeError, ValueError):
            invalid.append(mid)
    return valid, invalid


def validate_widgets(widgets: dict[str, Any]) -> list[FieldIssue]:
    """Return one ``FieldIssue`` per field that blocks a run; empty when the form can run.

    GASLab ticked: the 5 low-idle values, and any partial 2500 rpm gas set (1-4 of 5 values).
    A complete triage: SymptomLab's own check via
    ``wired.validate_triage``. OBD values typed: the 5 required OBD fields and an upstream
    O₂ sensor. DTC text and Mode 06 rows: every invalid token. Any DTC data: the 12
    freeze-frame fields. Never raises on widget input.
    """
    from wired import validate_triage

    issues: list[FieldIssue] = []
    payload = build_diagnose_payload(widgets)

    if widgets.get("gas_module"):
        for key, label in GAS_LOW_IDLE_FIELDS.items():
            if _is_blank(widgets.get(key)):
                issues.append(FieldIssue(key, f"{label} is required when GASLab is ticked."))
        blank_high_idle = [
            (key, label) for key, label in GAS_HIGH_IDLE_FIELDS.items() if _is_blank(widgets.get(key))
        ]
        if 0 < len(blank_high_idle) < len(GAS_HIGH_IDLE_FIELDS):
            for key, label in blank_high_idle:
                issues.append(FieldIssue(key, f"{label} is required once any 2500 rpm gas value is entered."))

    triage_error = validate_triage(payload.get("triage") or {})
    if triage_error is not None:
        issues.append(FieldIssue("triage_tier_2", f"Symptom selection is not valid: {triage_error}"))

    if "obd" in payload:
        if widgets.get("active_upstream_o2_type") == "NONE":
            issues.append(FieldIssue(
                "active_upstream_o2_type",
                "OBDLab needs an upstream O₂ reading: choose the upstream O₂ sensor type, or untick OBDLab.",
            ))
        required_obd = OBD_REQUIRED_FIELDS
        if int(widgets.get("active_number_of_banks") or 1) == 2:
            required_obd = {**OBD_REQUIRED_FIELDS, **OBD_BANK2_REQUIRED_FIELDS}
        for key, label in required_obd.items():
            if key == "obd_upstream_o2_val" and widgets.get("active_upstream_o2_type") == "NONE":
                continue
            if _is_blank(widgets.get(key)):
                issues.append(FieldIssue(key, f"{label} is required once any OBD value is entered."))

    if widgets.get("dtc_module"):
        for key in DTC_TEXT_FIELDS:
            _, invalid = split_dtc_tokens(widgets.get(key))
            if invalid:
                issues.append(FieldIssue(key, f"Not a valid DTC (expected e.g. P0171): {', '.join(invalid)}"))
        _, invalid_mids = _mode06_rows(widgets)
        if invalid_mids:
            issues.append(FieldIssue(
                "mode06_monitors",
                f"Not a valid Monitor ID (expected MID_<HEX>_TID_<HEX>): {', '.join(invalid_mids)}",
            ))
        if "dtc" in payload:
            for key, label in FF_REQUIRED_FIELDS.items():
                if _is_blank(widgets.get(key)):
                    issues.append(FieldIssue(key, f"{label} is required when DTC data is entered."))

    return issues


def _echo_value(value: Any) -> str:
    """One echo cell: ``—`` for an empty value, JSON for a list or dict, else ``str``."""
    if value is None:
        return "—"
    if isinstance(value, (list, dict)):
        return json.dumps(value, ensure_ascii=False)
    return str(value)


def input_echo_rows(echo: Any) -> list[tuple[str, list[tuple[str, str]]]]:
    """The input echo as ``(group label, [(field, value), ...])``, in COMLab's order (PRD 5.5).

    Groups with no fields are dropped, so the empty sentinel echo gives ``[]``.
    """
    if echo is None:
        return []
    return [
        (group.label, [(name, _echo_value(value)) for name, value in group.fields.items()])
        for group in echo.groups
        if group.fields
    ]


def build_diagnose_payload(widgets: dict[str, Any]) -> dict[str, Any]:
    """Assemble UI widget states into the structured dict for wired.diagnose().

    Untouched widgets (None or empty) are omitted from the payload so
    downstream logic/producers can abstain on absence.
    """
    raw_inputs: dict[str, Any] = {}
    num_banks = int(widgets.get("active_number_of_banks") or 1)

    # 1. VIN
    # Always present in raw_inputs per composition.py, defaults to fallback
    vin = str(widgets.get("vin") or "").strip().upper()
    # T-AUD-1297 (DNA G3 narrowing): with the DNA module off, the VIN does not reach the labs.
    raw_inputs["vin"] = vin if (vin and widgets.get("dna_module")) else "UNKNOWNVIN0000000"

    # 2. Triage
    triage = {}
    t1_ui = widgets.get("triage_tier_1")
    t1_internal = TIER1_UI_TO_INTERNAL.get(t1_ui) if isinstance(t1_ui, str) else None
    # T-AUD-818: a selected symptom keeps its triage without DNA / VIN (CHARTER B1)
    if widgets.get("dna_module") or t1_internal:
        t2_ui = widgets.get("triage_tier_2")

        t2_internal = TIER2_UI_TO_INTERNAL.get(t2_ui) if isinstance(t2_ui, str) else None
        
        if t1_internal:
            triage["tier_1"] = t1_internal
        if t2_internal:
            triage["tier_2"] = t2_internal
            
        occurs_ui = widgets.get("triage_occurs_during")
        occurs_internal = OCCURS_UI_TO_INTERNAL.get(occurs_ui) if isinstance(occurs_ui, str) else None
        if occurs_internal:
            triage["occurs_during"] = occurs_internal
            
        eng_ui = widgets.get("triage_engine_state")
        eng_internal = ENGINE_STATE_UI_TO_INTERNAL.get(eng_ui) if isinstance(eng_ui, str) else None
        if eng_internal:
            triage["engine_state"] = eng_internal
            
        # load_state is always "idle" for stationary diagnostics
        triage["load_state"] = "idle"
            
    if triage:
        raw_inputs["triage"] = triage

    # 3. Overrides
    overrides: dict[str, Any] = {}
    is_high_decode = bool(
        widgets.get("dna_module")
        and widgets.get("use_decoded_dna")
        and widgets.get("vin_confidence") == "HIGH"
    )
    if is_high_decode:
        o2_override = widgets.get("override_upstream_o2_type")
        if isinstance(o2_override, str) and o2_override in UPSTREAM_O2_OVERRIDE_CHOICES:
            overrides["upstream_o2_type"] = UPSTREAM_O2_OVERRIDE_CHOICES[o2_override]

        if widgets.get("override_de_cat"):
            overrides["de_cat"] = True

    else:
        active_o2 = widgets.get("active_upstream_o2_type")
        if active_o2 in UPSTREAM_O2_BASIC_CHOICES.values():
            # Basic mode (FieldMap §1.6): the labs read the O2 type the form was gated with, not a fresh decode.
            overrides["upstream_o2_type"] = active_o2
        if any(bool(widgets.get(key)) for key, _ in PID13_SENSOR_KEYS):
            overrides["number_of_banks"] = int(widgets.get("active_number_of_banks") or 1)
    if overrides:
        raw_inputs["overrides"] = overrides

    # 4. Gas
    gas = {}
    if widgets.get("gas_module"):
        # Low idle
        for field in ("hc", "nox"):
            val = widgets.get(f"gas_{field}")
            if val is not None and str(val).strip() != "":
                gas[field] = int(val)
        for field in ("co", "co2", "o2", "lambda_measured"):
            val = widgets.get(f"gas_{field}")
            if val is not None and str(val).strip() != "":
                gas[field] = float(val)
                
        # High idle
        for field in ("hc_high", "nox_high"):
            val = widgets.get(f"gas_{field}")
            if val is not None and str(val).strip() != "":
                gas[field] = int(val)
        for field in ("co_high", "co2_high", "o2_high"):
            val = widgets.get(f"gas_{field}")
            if val is not None and str(val).strip() != "":
                gas[field] = float(val)
                
        # Non-numeric gas status
        if widgets.get("gas_engine_state"):
            gas["engine_state"] = str(widgets.get("gas_engine_state"))
        if widgets.get("gas_block_test_passed"):
            gas["block_test_passed"] = True
                
    if gas:
        raw_inputs["gas"] = gas

    # 5. OBD
    obd = {}
    if widgets.get("obd_module"):
        # Basic fields
        for field in ("coolant_temp_c", "calculated_engine_load_pct", "shrtft1", "longft1"):
            val = widgets.get(f"obd_{field}")
            if val is not None and str(val).strip() != "":
                obd[field] = float(val)
                
        val_rpm = widgets.get("obd_engine_rpm")
        if val_rpm is not None and str(val_rpm).strip() != "":
            obd["engine_rpm"] = int(val_rpm)
            
        # Bank config (nominally derived, but required for translator bounds/contracts)
        num_banks = int(widgets.get("active_number_of_banks") or 1)
        obd["number_of_banks"] = num_banks
        
        if num_banks == 2:
            for field in ("shrtft2", "longft2"):
                val = widgets.get(f"obd_{field}")
                if val is not None and str(val).strip() != "":
                    obd[field] = float(val)
        else:
            obd["shrtft2"] = None
            obd["longft2"] = None
            
        # Gated air sensors
        if widgets.get("active_has_maf_sensor"):
            val = widgets.get("obd_mass_airflow_gps")
            if val is not None and str(val).strip() != "":
                obd["mass_airflow_gps"] = float(val)
                
        # Polymorphic Upstream O2
        o2_type = widgets.get("active_upstream_o2_type", "NARROWBAND")
        if o2_type != "NONE":
            val_o2 = widgets.get("obd_upstream_o2_val")
            if val_o2 is not None and str(val_o2).strip() != "":
                # WIDEBAND_LINEAR maps to pid_wideband_equivalence_ratio;
                # Narrowband maps to pid_oxygen_sensor_volts
                if o2_type in ("NARROWBAND", "WIDEBAND_NB_SIM"):
                    obd["pid_oxygen_sensor_volts"] = float(val_o2)
                elif o2_type == "WIDEBAND_LAMBDA":
                    obd["pid_wideband_equivalence_ratio"] = float(val_o2)
                elif o2_type == "WIDEBAND_AFR":
                    # The widget reads AFR (10.3-19.1); OBDLab takes lambda (wiki §5, clamp 0.7-1.3).
                    obd["pid_wideband_equivalence_ratio"] = round(float(val_o2) / WIDEBAND_AFR_STOICH, 4)
                    
        # Downstream O2 present
        # T-AUD-857: the C4 advanced downstream_o2_v is the same quantity; it is sent only with a
        # downstream sensor and never overwrites the basic value (FieldMap sections 1.6 and 12).
        if widgets.get("active_downstream_o2_present"):
            val_ds = widgets.get("obd_downstream_o2_v")
            if val_ds is None or str(val_ds).strip() == "":
                val_ds = widgets.get("downstream_o2_v")
            if val_ds is not None and str(val_ds).strip() != "":
                obd["downstream_o2_v"] = float(val_ds)
                
        # Fuel System Status
        fss = widgets.get("obd_fuel_sys_status")
        if fss:
            obd["fuel_sys_status"] = str(fss)
            
        # Advanced C2..C9 columns (ferried straight to obd)
        for field in (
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
            "mode06_min_margin_pct",
        ):
            val = widgets.get(field)
            if val is not None and str(val).strip() != "":
                obd[field] = float(val)
        # T-AUD-855: the C9 counters are whole numbers, sent as int; a non-whole value raises like bad text.
        for field in ("stored_dtc_count", "pending_dtc_count", "permanent_dtc_count", "warmup_cycles_since_clear"):
            val = widgets.get(field)
            if val is not None and str(val).strip() != "":
                num = float(val)
                if not num.is_integer():
                    raise ValueError(f"{field} must be a whole number, got {val!r}")
                obd[field] = int(num)
        # T-AUD-258: PID $31 comes in km; the labs keep the internal key in miles (C9 reset age >= 200 miles).
        km = widgets.get("km_since_clear")
        if km is not None and str(km).strip() != "":
            obd["miles_since_clear"] = round(float(km) / KM_PER_MILE)
                
        # Advanced booleans (selectbox maps to boolean/None)
        for field in ("bidirectional_fuel_response_ok_bool",):
            val_bool = widgets.get(field)
            if val_bool == "True":
                obd[field] = True
            elif val_bool == "False":
                obd[field] = False
        readiness = derive_readiness_supported_complete(widgets)
        if readiness is not None:
            obd["readiness_supported_complete_bool"] = readiness
        # T-AUD-266: the car lacks PIDs $30/$31; an unticked box sends nothing (C9 then needs the counters).
        if widgets.get("clear_counters_unsupported"):
            obd["clear_counters_unsupported_bool"] = True
                
    # Sent only when a live OBD value is typed: the bank count, the None bank-2 placeholders and the
    # PID $30/$31 support flag do not count.
    if any(
        value is not None
        for key, value in obd.items()
        if key not in ("number_of_banks", "clear_counters_unsupported_bool")
    ):
        raw_inputs["obd"] = obd

    # 6. DTC
    dtc = {}
    if widgets.get("dtc_module"):
        # MIL checkboxes
        if widgets.get("dtc_active_mil"):
            dtc["active_mil"] = True
        if widgets.get("dtc_mil_flashing"):
            dtc["mil_flashing"] = True
            
        # DTC memory status
        dtc_mem_status = widgets.get("dtc_memory_status")
        if dtc_mem_status == "Recently cleared (<50 mi)":
            dtc["codes_cleared"] = True
        else:
            dtc["codes_cleared"] = False
            
        # raw_dtcs mapping
        raw_dtcs = {}
        for key, mode in DTC_TEXT_FIELDS.items():
            # valid codes only; invalid tokens are field issues (validate_widgets)
            codes, _ = split_dtc_tokens(widgets.get(key))
            if codes:
                raw_dtcs[mode] = codes
        if raw_dtcs:
            dtc["raw_dtcs"] = raw_dtcs

        # raw_mode06 mapping (repeating rows margin)
        # widgets["mode06_monitors"] is expected to be a list of dicts: [{"monitor_id": ..., "margin_pct": ...}]
        raw_mode06, _ = _mode06_rows(widgets)
        if raw_mode06:
            dtc["raw_mode06"] = raw_mode06
            
        # raw_freeze_frame (12 mandatory + 7 optional)
        raw_ff = {}
        ff_active = False
        
        # Mandatory PIDs
        ff_fields = {
            "ff_calculated_load_pct": ("calculated_load_pct", float),
            "ff_engine_rpm": ("engine_rpm", int),
            "ff_coolant_temp_c": ("coolant_temp_c", float),
            "ff_short_term_ft1": ("short_term_ft1", float),
            "ff_long_term_ft1": ("long_term_ft1", float),
            "ff_manifold_pressure_kpa": ("manifold_pressure_kpa", float),
            "ff_vehicle_speed_kmh": ("vehicle_speed_kmh", int),
            "ff_ignition_advance_deg": ("ignition_advance_deg", float),
            "ff_intake_air_temp_c": ("intake_air_temp_c", float),
            "ff_maf_gps": ("maf_gps", float),
            "ff_throttle_pos_pct": ("throttle_pos_pct", float),
        }
        for w_key, (ff_key, coerce_fn) in ff_fields.items():
            val = widgets.get(w_key)
            if val is not None and str(val).strip() != "":
                raw_ff[ff_key] = coerce_fn(val)
                ff_active = True
                
        # Loop status
        ff_fss = widgets.get("ff_fuel_system_status")
        if ff_fss:
            raw_ff["fuel_system_status"] = str(ff_fss)
            ff_active = True
            
        # Optional / extended PIDs (if "Add extended freeze-frame PIDs" is ticked)
        if widgets.get("ff_add_extended"):
            ext_fields = {
                "ff_short_term_ft2": ("short_term_ft2", float),
                "ff_long_term_ft2": ("long_term_ft2", float),
                "ff_o2_voltage_b1s1": ("o2_voltage_b1s1", float),
                "ff_barometric_pressure_kpa": ("barometric_pressure_kpa", float),
                "ff_commanded_egr_pct": ("commanded_egr_pct", float),
                "ff_run_time_since_start_sec": ("run_time_since_start_sec", int),
                "ff_fuel_level_pct": ("fuel_level_pct", float),
            }
            for w_key, (ff_key, coerce_fn) in ext_fields.items():
                # check DNA limits
                show_field = True
                if ff_key in ("short_term_ft2", "long_term_ft2") and num_banks != 2:
                    show_field = False
                # T-AUD-856: B1S1 is the upstream sensor (FIELD_HELP ff_o2_voltage_b1s1), so gate on it
                if ff_key == "o2_voltage_b1s1" and widgets.get("active_upstream_o2_type") == "NONE":
                    show_field = False
                if ff_key == "commanded_egr_pct" and not widgets.get("active_egr_equipped"):
                    show_field = False
                    
                if show_field:
                    val = widgets.get(w_key)
                    if val is not None and str(val).strip() != "":
                        raw_ff[ff_key] = coerce_fn(val)
                        ff_active = True
                        
        if ff_active:
            dtc["raw_freeze_frame"] = raw_ff
            
    # Sent only when a valid code is typed, a MIL box is ticked, or a valid Mode 06 row is
    # present; then it always carries codes_cleared.
    if dtc.get("raw_dtcs") or dtc.get("active_mil") or dtc.get("mil_flashing") or dtc.get("raw_mode06"):
        raw_inputs["dtc"] = dtc

    return raw_inputs


def distinct_family_siblings(verdict: Any, limit: int = 2) -> list[Any]:
    """Return up to *limit* runner-up siblings whose fault families differ from the winner's and from each other.

    source: apps/wired/ship_tasks/reports/SHIP_UI_CONTRACT_2026-07-07.md section 3.1 ("winner +
    differential_siblings (first 2 distinct families)"); T-AUD-10a, F-C5-8. Order is COMLab's; no padding.
    """
    seen = {verdict.fault_family}
    picked: list[Any] = []
    for sib in verdict.differential_siblings:
        if sib.fault_family in seen:
            continue
        picked.append(sib)
        seen.add(sib.fault_family)
        if len(picked) == limit:
            break
    return picked


# source: labs/comlab/docs/COMLab_PRD.md 5.1 (severity ribbon copy); T-AUD-10d, F-C5-7
SEVERITY_BANNER: dict[str, tuple[str, str]] = {
    "CRITICAL_IMMEDIATE_STOP": ("error", "Critical: do not drive."),
    "WARNING_DEGRADED_PERFORMANCE": ("warning", "Warning: safe to drive, schedule repair."),
    "OPTIMAL_HEALTH": ("success", "No fault detected."),
    "NOT_ASSESSED": ("info", "Not assessed: the readings match no known fault or healthy pattern."),
}

# source: labs/comlab/docs/COMLab_PRD.md 5.6 (lab routing directive panel copy); T-AUD-10d, F-C5-7
ROUTING_NOTICES: tuple[tuple[str, str], ...] = (
    ("suppress_gaslab", "Gas analyser inputs skipped because the symptom is 'vehicle won't start'."),
    ("suppress_obd_live_pids", "Live OBD PIDs skipped because the engine was not running."),
    ("suppress_mode06_ui", "Mode $06 monitor section skipped — monitors are not ready when the engine is not running."),
    ("cold_start_mode", "Cold-start symptom noted — the diagnosis is for a warm engine at idle; no rule was re-weighted."),
)

# source: labs/gaslab/gaslab/contracts.py SampleValidity; ADR-0007 amendment; T-COMA-17 (F-C1-13, F-C1-14)
GAS_SAMPLE_NOTICES: tuple[tuple[str, str], ...] = (
    ("GAS_SAMPLE_INVALID", "The gas sample failed the validity check, so findings that use the gas reading are low "
     "certainty. Check the probe and the sample line, then re-sample."),
    ("GAS_SAMPLE_O2_SUSPECT", "The gas sample shows more oxygen than a sealed exhaust gives. Check the exhaust and "
     "the sample line for an air leak."),
)

# source: labs/comlab/wiki/04_horizon_eras.md (era table); COMLab_PRD.md 5.7; T-AUD-10d, F-C5-7
HORIZON_MEANING: dict[str, str] = {
    "HORIZON_LEGACY": "Euro 1-2 era tuning applied (pre-1997 to about 2001).",
    "HORIZON_ADAPTIVE": "Euro 3-4 era tuning applied (about 2001-2011).",
    "HORIZON_MODERN": "Euro 5-6 era tuning applied (about 2011 onward).",
}


def severity_banner(level: str) -> tuple[str, str]:
    """Return the Streamlit call name and the copy for a severity_level (PRD 5.1)."""
    return SEVERITY_BANNER[level]


def no_rule_texts(verdict: Any, severity_level: str) -> tuple[str, str, str]:
    """Return the heading, the reason and the card title of a verdict abstained with ``no_rule`` (T-AUD-1094).

    The OPTIMAL_HEALTH code is COMLab's no-rule sentinel, so it is never shown for a reading that is not healthy.
    """
    if verdict.fault_code != "OPTIMAL_HEALTH":
        title = f"{verdict.fault_code} — {verdict.fault_name}"
        return "No confident non-start verdict:", "no non-start rule matches the inputs", title
    if severity_level == "OPTIMAL_HEALTH":
        return "No fault rule matches, and the gas reads healthy:", "no rule certifies this car as healthy", verdict.display_headline
    return "No diagnosis for these readings:", "no fault rule matches, and the readings are not a healthy pattern", verdict.display_headline


def abort_banner(verdict: Any) -> str:
    """Red banner copy for an aborted session: the error code and the remediation (PRD 5.1; T-COMA-23, F-D2-7)."""
    return f"Diagnosis stopped ({verdict.fault_code}): {verdict.actionable_remediation}"


def routing_notices(directive: Any) -> list[str]:
    """Return the PRD 5.6 notice for every true LabRoutingDirective flag, then one per gas-sample reason (T-COMA-17)."""
    reasons = {str(r) for r in getattr(directive, "reasons", None) or ()}
    return [text for flag, text in ROUTING_NOTICES if getattr(directive, flag)] + [
        text for reason, text in GAS_SAMPLE_NOTICES if reason in reasons
    ]


def horizon_meaning(horizon: str) -> str:
    """Return the era sentence for a resolved_horizon (PRD 5.7)."""
    return HORIZON_MEANING[horizon]


# T-AUD-257 (operator ruling 2026-12-08): full mode needs a HIGH decode, which only a 1990-2010 car in the VIN + DNA
# database can give; a PARTIAL or NONE decode and every car outside 1990-2010 run in basic mode.
OUT_OF_ERA_NOTICE = (
    "Model year unknown or outside 1990-2010: no engine data for this car. Basic mode: "
    "basic diagnosis from the gas readings and generic OBD data only."
)
BASIC_MODE_RESULT_NOTICE = (
    "Basic mode (VIN decode confidence {confidence}): engine data is incomplete or absent, "
    "so this is a basic diagnosis that rests mainly on the gas readings and generic OBD data."
)


def basic_mode_notice(vin_confidence: str) -> str | None:
    """Return the result notice for a basic-mode run, or None for a full-mode (HIGH decode) run."""
    if vin_confidence == "HIGH":
        return None
    return BASIC_MODE_RESULT_NOTICE.format(confidence=vin_confidence)
