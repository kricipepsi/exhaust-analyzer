"""PID ingestion validator per OBDLab_KG_Wiki.md §3.

Source: OBDLab_KG_Wiki.md §3.1 (sensor bounds), §3.2 (unit normalisation).
DNA-relative RPM check per NewArchProposal §3.3 (three-branch confidence).
Bank-2 null contract per OBDLab_KG_Wiki.md §3.1.
"""

import json
import logging
import math
from pathlib import Path

from obdlab.core.exceptions import PIDValidationError
from obdlab.schemas.dna_view import ObdLabDnaView, VinConfidence
from obdlab.schemas.vocabulary import FuelSystemStatus

logger = logging.getLogger(__name__)

# wiki: §3.2 — {alternate_suffix: (canonical_suffix, conversion_fn)}
_UNIT_CONVERSIONS = {
    "_f":     ("_c",   lambda v: (v - 32.0) * 5.0 / 9.0),  # wiki: §3.2 — °F → °C
    "_psi":   ("_kpa", lambda v: v * 6.895),                 # wiki: §3.2 — psi → kPa
    "_inhg":  ("_kpa", lambda v: v * 3.386),                 # wiki: §3.2 — in Hg → kPa
    "_lbmin": ("_gps", lambda v: v * 453.59237 / 60.0),      # wiki: §3.2 — lb/min → g/s (1 lb = 453.59237 g exactly; T-AUD-610)
}

_DNA_RPM_HEADROOM = 1.05  # design parameter, no wiki source (T-AUD-706) — 5% headroom for redline overshoot
_STANDARD_BARO_KPA = 101.325  # wiki: §3.2 — standard sea-level barometric pressure (kPa); T-AUD-692 P1
_INHG_TO_KPA = 3.38639        # wiki: §3.2 — 1 inHg = 3.38639 kPa (gauge vacuum → absolute MAP); T-AUD-692 R2
_INTEGER_FIELDS = frozenset({"engine_rpm"})  # schema: payload.py `engine_rpm: int` (T-AUD-674 D10)


def _is_bool(value: object) -> bool:
    """True for bool and numpy.bool_ (not a bool subclass; obdlab does not import numpy) (T-AUD-113).

    numpy 1.x names the type bool_, numpy 2.x names it bool.
    """
    kind = type(value)
    return isinstance(value, bool) or (kind.__module__ == "numpy" and kind.__name__ in ("bool", "bool_"))


def _require_finite_number(field: str, value: object) -> None:
    """Raise PIDValidationError unless value is a finite int or float.

    bool is not a measurement (T-AUD-109). NaN fails every bound comparison, so it
    must be rejected here (T-AUD-109). An int is always finite: math.isfinite on a
    huge int raises OverflowError, so only a float is tested (T-AUD-112).
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise PIDValidationError(f"{field}: expected numeric, got {type(value).__name__}")
    if isinstance(value, float) and not math.isfinite(value):
        raise PIDValidationError(f"{field}: expected a finite value, got {value}")


def _require_integral(field: str, value: object) -> None:
    """Raise PIDValidationError for a float with a fractional part (T-AUD-674 D10).

    int(...) truncates 1.1 to 1 silently. A whole float (800.0) passes, as pydantic lax int accepts it.
    """
    if isinstance(value, float) and not value.is_integer():
        raise PIDValidationError(f"{field}: expected an integer, got {value}")


class PIDIngestionValidator:
    """Validates manually-entered OBD-II PIDs against physical sensor bounds.

    Source: OBDLab_KG_Wiki.md §3.1, §3.2.
    DNA-relative RPM check per NewArchProposal §3.3.
    """

    def __init__(self, config_path: Path) -> None:
        with open(config_path, encoding="utf-8") as fh:
            config = json.load(fh)
        self._bounds: dict = config["bounds"]

    def validate_and_convert(
        self,
        raw_user_inputs: dict,
        dna_view: ObdLabDnaView | None = None,
    ) -> dict:
        """Apply §3.2 unit conversions, validate against §3.1 bounds, return sanitised dict.

        Raises PIDValidationError on bounds violation, DNA-RPM exceedance, or
        bank-2 null contract breach.
        """
        sanitized = self._apply_unit_conversions(raw_user_inputs)
        self._validate_number_of_banks(sanitized)
        self._validate_bounds(sanitized)
        self._check_dna_rpm(sanitized, dna_view)
        self._enforce_bank2_contract(sanitized)
        self._validate_and_map_fuel_system_status(raw_user_inputs, sanitized)
        self._validate_per_cylinder_misfire_counts(raw_user_inputs, sanitized)
        self._validate_ltft_cell_vector(raw_user_inputs, sanitized)
        return sanitized

    def _validate_number_of_banks(self, sanitized: dict) -> None:
        """number_of_banks is int 1 or 2; None means absent (default 1) (T-AUD-114).

        Any other value skipped the bank-2 bounds (!= 2) and the bank-1 null contract (!= 1).
        """
        if "number_of_banks" not in sanitized:
            return
        banks = sanitized["number_of_banks"]
        if banks is None:
            sanitized["number_of_banks"] = 1
            return
        if _is_bool(banks) or not isinstance(banks, int) or banks not in (1, 2):
            raise PIDValidationError(f"number_of_banks: expected int 1 or 2, got {banks!r}")

    def _validate_ltft_cell_vector(self, raw_user_inputs: dict, sanitized: dict) -> None:
        """Validate and ferry ltft_cell_vector.

        Must be a dict[int, float] or None.
        Cell indices must be non-negative integers (>= 0).
        LTFT % values must be floats or ints between -100 and 99.22.
        Raises PIDValidationError on violation.
        """
        vector = raw_user_inputs.get("ltft_cell_vector")
        if vector is None:
            sanitized["ltft_cell_vector"] = None
            return

        if not isinstance(vector, dict):
            raise PIDValidationError(
                f"ltft_cell_vector: expected dict, got {type(vector).__name__}"
            )

        sanitized_vector = {}
        for cell, ltft in vector.items():
            if _is_bool(cell) or _is_bool(ltft):  # bool is not an index or a trim (T-AUD-113)
                raise PIDValidationError(f"ltft_cell_vector: bool in cell {cell}: {ltft}")
            try:
                cell_idx = int(cell)
            except (ValueError, TypeError, OverflowError) as exc:  # int(inf) (T-AUD-113)
                raise PIDValidationError(
                    f"ltft_cell_vector: cell key must be integer, got {cell}"
                ) from exc
            _require_integral("ltft_cell_vector: cell key", cell)

            try:
                ltft_val = float(ltft)
            except (ValueError, TypeError, OverflowError) as exc:
                raise PIDValidationError(
                    f"ltft_cell_vector: LTFT for cell {cell} must be numeric, got {ltft}"
                ) from exc
            if not math.isfinite(ltft_val):  # NaN fails both range comparisons (T-AUD-113)
                raise PIDValidationError(
                    f"ltft_cell_vector: LTFT for cell {cell} must be finite, got {ltft_val}"
                )

            if cell_idx < 0:  # wiki: research/chunks/fuel-trim/13
                raise PIDValidationError(
                    f"ltft_cell_vector: cell index must be >= 0, got {cell_idx}"
                )

            if ltft_val < -100.0 or ltft_val > 99.22:  # wiki: research/chunks/fuel-trim/13
                raise PIDValidationError(
                    f"ltft_cell_vector: LTFT for cell {cell_idx} must be between -100 and 99.22, got {ltft_val}"
                )

            sanitized_vector[cell_idx] = ltft_val

        sanitized["ltft_cell_vector"] = sanitized_vector

    def _validate_per_cylinder_misfire_counts(self, raw_user_inputs: dict, sanitized: dict) -> None:
        """Validate and ferry per_cylinder_misfire_counts.

        Must be a dict[int, int] or None.
        Cylinder indices must be >= 1 (1-indexed).
        Misfire counts must be >= 0.
        Raises PIDValidationError on violation.
        """
        counts = raw_user_inputs.get("per_cylinder_misfire_counts")
        if counts is None:
            sanitized["per_cylinder_misfire_counts"] = None
            return

        if not isinstance(counts, dict):
            raise PIDValidationError(
                f"per_cylinder_misfire_counts: expected dict, got {type(counts).__name__}"
            )

        sanitized_counts = {}
        for cyl, count in counts.items():
            if _is_bool(cyl) or _is_bool(count):  # bool is not an index or a count (T-AUD-113)
                raise PIDValidationError(f"per_cylinder_misfire_counts: bool in cylinder {cyl}: {count}")
            try:
                cyl_idx = int(cyl)
            except (ValueError, TypeError, OverflowError) as exc:  # int(inf) (T-AUD-113)
                raise PIDValidationError(
                    f"per_cylinder_misfire_counts: cylinder key must be integer, got {cyl}"
                ) from exc
            _require_integral("per_cylinder_misfire_counts: cylinder key", cyl)

            try:
                cnt_val = int(count)
            except (ValueError, TypeError, OverflowError) as exc:  # int(inf) is OverflowError (T-AUD-113)
                raise PIDValidationError(
                    f"per_cylinder_misfire_counts: misfire count for cylinder {cyl} must be integer, got {count}"
                ) from exc
            _require_integral(f"per_cylinder_misfire_counts: misfire count for cylinder {cyl}", count)

            if cyl_idx < 1:  # wiki: research/chunks/fuel-trim/17
                raise PIDValidationError(
                    f"per_cylinder_misfire_counts: cylinder index must be >= 1, got {cyl_idx}"
                )

            if cnt_val < 0:  # wiki: research/chunks/fuel-trim/17
                raise PIDValidationError(
                    f"per_cylinder_misfire_counts: misfire count for cylinder {cyl_idx} must be non-negative, got {cnt_val}"
                )

            sanitized_counts[cyl_idx] = cnt_val

        sanitized["per_cylinder_misfire_counts"] = sanitized_counts

    def _validate_and_map_fuel_system_status(self, raw_user_inputs: dict, sanitized: dict) -> None:
        """Validate and map fuel_system_status/fuel_sys_status manual input to FuelSystemStatus enum."""
        fuel_status_val = raw_user_inputs.get("fuel_system_status")
        if fuel_status_val is None:
            fuel_status_val = raw_user_inputs.get("fuel_sys_status")

        if fuel_status_val is not None:
            sanitized_fuel_status = FuelSystemStatus.from_wire(fuel_status_val)
            if sanitized_fuel_status is None:
                if isinstance(fuel_status_val, str):
                    raise PIDValidationError(f"Invalid fuel_system_status value: {fuel_status_val}")
                else:
                    raise PIDValidationError(
                        f"fuel_system_status: expected string or FuelSystemStatus, got {type(fuel_status_val).__name__}"
                    )
            sanitized["fuel_system_status"] = sanitized_fuel_status
            sanitized["fuel_sys_status"] = sanitized_fuel_status
        else:
            sanitized["fuel_system_status"] = None
            sanitized["fuel_sys_status"] = None

    # ------------------------------------------------------------------
    # §3.2 — unit normalisation
    # ------------------------------------------------------------------

    def _apply_unit_conversions(self, inputs: dict) -> dict:
        """Convert alternate-unit fields to canonical form per §3.2.

        When both an alternate and canonical field are present for the same
        quantity, the canonical value is kept and the alternate is dropped.
        """
        result: dict = {}
        for key, value in inputs.items():
            if not isinstance(key, str):
                result[key] = value
                continue

            if key == "manifold_vacuum_inhg":
                if inputs.get("manifold_vacuum_kpa") is None and value is not None:
                    _require_finite_number(key, value)
                    try:
                        converted = _STANDARD_BARO_KPA - value * _INHG_TO_KPA
                    except OverflowError as exc:  # int too large for float (T-AUD-112)
                        raise PIDValidationError(f"{key}: value too large to convert") from exc
                    if not math.isfinite(converted):
                        raise PIDValidationError(f"{key}: value too large to convert")
                    if converted <= 0:
                        raise PIDValidationError(
                            f"{key}={value} converts to non-positive absolute MAP "
                            f"{converted:.2f} kPa (must be > 0)"
                        )
                    result["manifold_vacuum_kpa"] = converted
                continue

            matched = False
            for alt_suffix, (canon_suffix, convert_fn) in _UNIT_CONVERSIONS.items():
                if key.endswith(alt_suffix):
                    canon_key = key[: -len(alt_suffix)] + canon_suffix
                    # Only convert if the canonical field is not already present
                    # None means absent, as on a canonical key (T-AUD-112)
                    if inputs.get(canon_key) is None and value is not None:
                        _require_finite_number(key, value)
                        try:
                            converted = convert_fn(value)
                        except OverflowError as exc:  # int too large for float (T-AUD-112)
                            raise PIDValidationError(f"{key}: value too large to convert") from exc
                        if not math.isfinite(converted):  # 1e308 * 6.895 is inf (T-AUD-112 review F1)
                            raise PIDValidationError(f"{key}: value too large to convert")
                        result[canon_key] = converted
                    # Drop the alternate — canonical form is the output
                    matched = True
                    break

            # A canonical None never overwrites a value converted into it (T-AUD-674 D9)
            if not matched and key not in result:
                result[key] = value

        return result

    # ------------------------------------------------------------------
    # §3.1 — boundary validation
    # ------------------------------------------------------------------

    def _validate_bounds(self, inputs: dict) -> None:
        """Validate each field against §3.1 bounds. Raise PIDValidationError on violation.

        Bank-2 fields (shrtft2, longft2) are only validated when
        number_of_banks == 2.  Fields not in the bounds table pass through.
        """
        number_of_banks = inputs.get("number_of_banks", 1)

        for field, bound in self._bounds.items():
            value = inputs.get(field)
            if value is None:
                continue

            # Bank-2 fields only validated when number_of_banks == 2
            if field in ("shrtft2", "longft2") and number_of_banks != 2:
                continue

            _require_finite_number(field, value)
            if field in _INTEGER_FIELDS:
                _require_integral(field, value)

            if value < bound["min"] or value > bound["max"]:
                raise PIDValidationError(
                    f"{field}={value} outside bounds "
                    f"[{bound['min']}, {bound['max']}] {bound['unit']}"
                )

    # ------------------------------------------------------------------
    # DNA-relative RPM check — three-branch confidence pattern
    # ------------------------------------------------------------------

    def _check_dna_rpm(
        self, inputs: dict, dna_view: ObdLabDnaView | None,
    ) -> None:
        """DNA-relative RPM boundary per NewArchProposal §3.3.

        HIGH:     strict — engine_rpm > rated_rpm * 1.05 raises PIDValidationError.
        PARTIAL:  log-and-fallback to static 0..8000.
        NONE/None: static 0..8000 (already enforced by §3.1 bounds).
        """
        engine_rpm = inputs.get("engine_rpm")
        if engine_rpm is None:
            return

        if dna_view is None or dna_view.confidence == VinConfidence.NONE:
            return

        if dna_view.confidence == VinConfidence.PARTIAL:
            logger.info(
                "dna_check_downgraded: check=rpm_vs_rated reason=PARTIAL_DNA"
            )
            return

        # HIGH confidence
        rated_rpm = dna_view.rated_rpm
        if rated_rpm is None:
            return

        limit = rated_rpm * _DNA_RPM_HEADROOM
        if engine_rpm > limit:
            raise PIDValidationError(
                f"engine_rpm {engine_rpm} exceeds DNA rated_rpm "
                f"{rated_rpm} * {_DNA_RPM_HEADROOM} = {limit:.1f}"
            )

    # ------------------------------------------------------------------
    # Bank-2 null contract per §3.1
    # ------------------------------------------------------------------

    def _enforce_bank2_contract(self, inputs: dict) -> None:
        """Enforce bank-2 null contract per OBDLab_KG_Wiki.md §3.1.

        shrtft2 and longft2 must be null (None) when number_of_banks == 1.
        Emitting 0.0 for absent bank fields is a SEMANTIC_CONTRACT violation.
        """
        if inputs.get("number_of_banks", 1) != 1:
            return

        for field in ("shrtft2", "longft2"):
            value = inputs.get(field)
            if value is not None:
                raise PIDValidationError(
                    f"{field} must be null when number_of_banks == 1, "
                    f"got {value} — SEMANTIC_CONTRACT §4.4 violation"
                )
