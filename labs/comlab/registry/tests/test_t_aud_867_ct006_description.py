"""Regression tests for T-AUD-867 (T-AUD-775 D4): CT-006 description matches its GATING DTC list."""

from __future__ import annotations

import json
import pathlib
import re

from registry.schema_v2 import EvidenceTier, RuleSet

RULES_DIR = pathlib.Path(__file__).resolve().parent.parent / "rules"
CAM_TIMING_FILE = RULES_DIR / "cam_timing.json"

_P_CODE_OR_RANGE_RE = re.compile(r"P(\d{4})(?:\s*[-\u2013\u2014]\s*P(\d{4}))?")


def _extract_p_codes(text: str) -> set[str]:
    """Extract all P-codes from text, expanding inclusive Pxxxx-Pyyyy ranges."""
    codes: set[str] = set()
    for start_s, end_s in _P_CODE_OR_RANGE_RE.findall(text):
        start = int(start_s)
        end = int(end_s) if end_s else start
        if end < start:
            raise ValueError(f"Inverted P-code range: P{start_s}-P{end_s}")
        for num in range(start, end + 1):
            codes.add(f"P{num:04d}")
    return codes


def _load_ct006():
    data = json.loads(CAM_TIMING_FILE.read_text(encoding="utf-8"))
    rs = RuleSet.model_validate(data)
    matches = [rule for rule in rs.rules if rule.rule_id == "CT-006"]
    assert len(matches) == 1, f"Expected exactly one CT-006 rule, found {len(matches)}"
    return matches[0]


def test_ct006_description_matches_gating_dtc_codes():
    """Decisive (T-AUD-867): every P-code named in CT-006's description is in its GATING dtc_codes,
    and every code in its GATING dtc_codes is named in its description."""
    ct006 = _load_ct006()
    gating_codes = {
        code
        for dtc in ct006.dtc_evidence
        if dtc.tier == EvidenceTier.GATING
        for code in dtc.dtc_codes
    }
    named_codes = _extract_p_codes(ct006.description)

    assert gating_codes, "CT-006 has no GATING dtc_codes"
    assert named_codes, "CT-006 description names no P-codes"

    extra_in_description = sorted(named_codes - gating_codes)
    missing_from_description = sorted(gating_codes - named_codes)
    assert named_codes == gating_codes, (
        f"CT-006 description/GATING dtc_codes mismatch: "
        f"extra_in_description={extra_in_description}, "
        f"missing_from_description={missing_from_description}"
    )


def test_ct006_gating_dtc_codes_and_weights_unchanged():
    """Guard (R1): CT-006 keeps its exact GATING dtc_codes, tier, strategy, and weights."""
    ct006 = _load_ct006()
    expected_codes = {
        "P0011",
        "P0012",
        "P0013",
        "P0014",
        "P0021",
        "P0022",
        "P0023",
        "P0024",
    }
    assert len(ct006.dtc_evidence) == 1
    dtc = ct006.dtc_evidence[0]
    assert dtc.tier == EvidenceTier.GATING
    assert dtc.strategy == "any_match"
    assert set(dtc.dtc_codes) == expected_codes
    assert ct006.base_weight == 0.7
    assert ct006.confidence_ceiling == 0.85


def test_extract_p_codes_expands_ranges_and_singles():
    """Guard: _extract_p_codes expands inclusive ranges, single codes, and handles empty text."""
    assert _extract_p_codes("Gated on VVT_HISTORY DTCs (P0011-P0014, P0021-P0024)") == {
        "P0011",
        "P0012",
        "P0013",
        "P0014",
        "P0021",
        "P0022",
        "P0023",
        "P0024",
    }
    assert _extract_p_codes("P0011-P0013 and P0021") == {"P0011", "P0012", "P0013", "P0021"}
    assert _extract_p_codes("no codes here") == set()
