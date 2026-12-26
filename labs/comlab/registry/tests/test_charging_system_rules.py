"""Targeted tests for registry/rules/charging_system.json — v2 charging_system rule file.

Family ships with 1 rule, CS-001 (T-AUD-1318 deleted CS-002). All DTC codes are grounded in
DTC_VOCABULARY §15: only P0562, P0563, and P0300 are cited. P0620-P0626
(generator/regulator) are NOT in the wiki and are explicitly forbidden here.
"""

import csv
import json
import pathlib
import re

from registry.schema_v2 import (
    DTCRoutingTag,
    EvidenceTier,
    FaultFamily,
    RuleSet,
)

RULES_DIR = pathlib.Path(__file__).resolve().parent.parent / "rules"
CORPUS_FILE = RULES_DIR.parent / "corpus_curated.csv"
CHARGING_FILE = RULES_DIR / "charging_system.json"
MISFIRE_FILE = RULES_DIR / "misfire.json"

ALLOWED_DTC_CODES = {"P0562", "P0563", "P0300"}


def _load_ruleset() -> RuleSet:
    data = json.loads(CHARGING_FILE.read_text())
    return RuleSet.model_validate(data)


def _load_corpus_case_ids() -> set[str]:
    with open(CORPUS_FILE, newline="") as f:
        return {row["case_id"] for row in csv.DictReader(f)}


def _get_rule(rs: RuleSet, rule_id: str):
    for r in rs.rules:
        if r.rule_id == rule_id:
            return r
    raise AssertionError(f"Rule {rule_id} not found")


# ---------------------------------------------------------------------------
# Structural — file exists, parses, validates
# ---------------------------------------------------------------------------


def test_file_exists():
    assert CHARGING_FILE.is_file(), f"Missing {CHARGING_FILE}"


def test_valid_json():
    data = json.loads(CHARGING_FILE.read_text())
    assert "rules" in data
    assert "fault_family" in data


def test_ruleset_validates():
    rs = _load_ruleset()
    assert rs.version == "2.0"
    assert rs.fault_family == FaultFamily.CHARGING_SYSTEM


def test_exactly_one_rule():
    rs = _load_ruleset()
    assert len(rs.rules) == 1, f"Expected 1 rule (CS-001), got {len(rs.rules)}"


def test_no_duplicate_rule_ids():
    rs = _load_ruleset()
    ids = [r.rule_id for r in rs.rules]
    assert len(ids) == len(set(ids)), f"Duplicate rule_ids: {ids}"


def test_rule_ids_follow_pattern():
    rs = _load_ruleset()
    pat = re.compile(r"^CS-00[12]$")
    for r in rs.rules:
        assert pat.match(r.rule_id), f"rule_id {r.rule_id!r} does not match ^CS-00[12]$"


# ---------------------------------------------------------------------------
# Contract — every rule has passes_cases, every case resolves, every rule
# carries a confidence_ceiling
# ---------------------------------------------------------------------------


def test_every_rule_has_passes_cases():
    rs = _load_ruleset()
    for r in rs.rules:
        assert len(r.passes_cases) >= 1, f"{r.rule_id} has no passes_cases"


def test_every_passes_case_resolves():
    rs = _load_ruleset()
    corpus_ids = _load_corpus_case_ids()
    orphans: list[str] = []
    for r in rs.rules:
        for cid in r.passes_cases:
            if cid not in corpus_ids:
                orphans.append(f"{r.rule_id}: {cid}")
    assert not orphans, f"Orphan case refs (not in corpus_curated.csv): {orphans}"


def test_every_rule_has_confidence_ceiling():
    rs = _load_ruleset()
    for r in rs.rules:
        assert r.confidence_ceiling is not None, (
            f"{r.rule_id} has no confidence_ceiling (no-solo-survivor discipline)"
        )


def test_competition_group_charging_system():
    rs = _load_ruleset()
    for r in rs.rules:
        assert r.competition_group == "charging_system", (
            f"{r.rule_id} competition_group is {r.competition_group!r}, expected 'charging_system'"
        )


# ---------------------------------------------------------------------------
# DTC gating discipline — every rule has at least one GATING DTC entry with
# strategy "any_match"
# ---------------------------------------------------------------------------


def test_every_rule_is_dtc_gated():
    rs = _load_ruleset()
    for r in rs.rules:
        gating = [
            d for d in r.dtc_evidence
            if d.tier == EvidenceTier.GATING and d.strategy == "any_match"
        ]
        assert gating, f"{r.rule_id} has no GATING any_match DTCEvidence entry"


# ---------------------------------------------------------------------------
# CS-001 specifics
# ---------------------------------------------------------------------------


def test_cs_001_dtc_codes():
    rs = _load_ruleset()
    cs_001 = _get_rule(rs, "CS-001")
    gating = [d for d in cs_001.dtc_evidence if d.tier == EvidenceTier.GATING]
    assert len(gating) == 1, f"CS-001 should have exactly 1 GATING DTC entry, got {len(gating)}"
    assert gating[0].dtc_codes == ["P0562", "P0563"], (
        f"CS-001 GATING dtc_codes are {gating[0].dtc_codes}, expected ['P0562', 'P0563']"
    )


def test_cs_001_no_chemistry_no_obd():
    rs = _load_ruleset()
    cs_001 = _get_rule(rs, "CS-001")
    assert cs_001.chemistry_evidence == [], (
        f"CS-001 chemistry_evidence should be empty, got {cs_001.chemistry_evidence}"
    )
    assert cs_001.obd_evidence == [], (
        f"CS-001 obd_evidence should be empty, got {cs_001.obd_evidence}"
    )


def test_cs_001_ceiling_matches_overheating_precedent():
    """CS-001 ceiling = 0.85 matches OV-002 (single-specific-DTC pathognomonic rule)."""
    rs = _load_ruleset()
    cs_001 = _get_rule(rs, "CS-001")
    assert cs_001.confidence_ceiling == 0.85, (
        f"CS-001 ceiling is {cs_001.confidence_ceiling}, expected 0.85 (matches OV-002 precedent)"
    )


# ---------------------------------------------------------------------------
# Schema mirror invariant + wiki-grounding invariant
# ---------------------------------------------------------------------------


def test_no_routing_tag_added():
    """DTCRoutingTag must still have exactly 17 members (T-AUD-775 D8).

    This task adds NO new enum value.  The mirror with DTCLab is maintained
    manually (schema_v2.py L102-109); any drift must be a coordinated change,
    not a side effect of a rule-authoring task.
    """
    n = len(list(DTCRoutingTag))
    assert n == 17, (
        f"DTCRoutingTag has {n} members, expected 17.  The charging_system "
        f"task must not add routing-tag enum values."
    )


def test_no_unauthorised_dtc_codes():
    """Every DTC code in charging_system.json must be grounded in DTC_VOCABULARY §15.

    Only P0562, P0563, and P0300 are cited.  P0620-P0626 (generator/regulator)
    are NOT in the wiki and are explicitly forbidden here.  If a future task
    wants to add them, the wiki must be updated first.
    """
    data = json.loads(CHARGING_FILE.read_text())
    seen: set[str] = set()
    for r in data["rules"]:
        for de in r.get("dtc_evidence", []):
            for code in de["dtc_codes"]:
                seen.add(code)
    extra = seen - ALLOWED_DTC_CODES
    assert not extra, (
        f"Unauthorised DTC codes in charging_system rules: {sorted(extra)} "
        f"(only {sorted(ALLOWED_DTC_CODES)} grounded in DTC_VOCABULARY §15)"
    )
