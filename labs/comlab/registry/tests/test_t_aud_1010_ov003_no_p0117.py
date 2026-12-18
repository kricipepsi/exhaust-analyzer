"""T-AUD-1010 (T-AUD-1009 ruling): OV-003 and NEW-overheating-03 drop P0117."""

from __future__ import annotations

import json
import pathlib

from registry.schema_v2 import ChemistryState, EvidenceTier, Rule, RuleSet

REGISTRY_DIR = pathlib.Path(__file__).resolve().parent.parent
OVERHEATING_FILE = REGISTRY_DIR / "rules" / "overheating.json"
CORPUS_META_FILE = REGISTRY_DIR / "corpus_meta.json"


def _load_ov003() -> Rule:
    ruleset = RuleSet.model_validate(
        json.loads(OVERHEATING_FILE.read_text(encoding="utf-8"))
    )
    for rule in ruleset.rules:
        if rule.rule_id == "OV-003":
            return rule
    raise AssertionError("OV-003 not found in overheating.json")


def test_ov003_has_no_p0117_dtc_evidence() -> None:
    """Decisive: OV-003 has no dtc_evidence row naming P0117."""
    rule = _load_ov003()
    p0117_rows = [row for row in rule.dtc_evidence if "P0117" in row.dtc_codes]
    assert not p0117_rows, f"OV-003 still names P0117 in dtc_evidence: {p0117_rows}"
    assert rule.dtc_evidence == [], (
        f"OV-003 expected empty dtc_evidence, got {rule.dtc_evidence}"
    )


def test_new_overheating_03_corpus_meta_has_no_p0117() -> None:
    """Decisive: NEW-overheating-03 in corpus_meta.json has no P0117 in dtcs."""
    meta = json.loads(CORPUS_META_FILE.read_text(encoding="utf-8"))
    cases = meta["cases"] if isinstance(meta, dict) and "cases" in meta else meta
    matches = [c for c in cases if c.get("case_id") == "NEW-overheating-03"]
    assert len(matches) == 1, f"Expected 1 NEW-overheating-03 entry, got {len(matches)}"
    dtcs = matches[0].get("dtcs", [])
    assert "P0117" not in dtcs, f"NEW-overheating-03 still lists P0117 in dtcs: {dtcs}"


def test_ov003_retains_ect_definitive_and_coolant_leak_gating() -> None:
    """Guard: OV-003 keeps ect_c gt 115.0 DEFINITIVE and COOLANT_LEAK_INTERNAL GATING (T-AUD-1004 R3 re-pin)."""
    rule = _load_ov003()
    has_ect = any(
        obd.pid == "ect_c"
        and obd.operator == "gt"
        and obd.value == 115.0  # wiki: OBD_VOCABULARY §23.1
        and obd.tier == EvidenceTier.DEFINITIVE
        for obd in rule.obd_evidence
    )
    assert has_ect, "OV-003 missing ect_c gt 115.0 DEFINITIVE row"

    has_chem = any(
        chem.state == ChemistryState.COOLANT_LEAK_INTERNAL
        and chem.tier == EvidenceTier.GATING
        for chem in rule.chemistry_evidence
    )
    assert has_chem, "OV-003 missing COOLANT_LEAK_INTERNAL GATING row"
