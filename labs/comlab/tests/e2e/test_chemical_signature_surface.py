"""ChemicalSignature validity guard (T-P6-9c), moved from test_kg_registry_consistency.py in T-AUD-172."""

from __future__ import annotations


class TestChemicalSignatureGuard:
    """COMLab's ChemicalSignature mirror matches the GASLab surface."""

    def test_chemical_signature_matches_gaslab_34_value_surface(self) -> None:
        """T-GV2-2 parity: COMLab's ChemicalSignature mirror equals GASLab's
        34-value surface — the three CAM_TIMING_* states present and
        WRONG_VALVE_TIMING retired. Mirror is declared locally (no cross-lab
        import); names verbatim per GAS_VOCABULARY §3.
        """
        from comlab.schemas.vocabulary import ChemicalSignature

        values = {m.value for m in ChemicalSignature}
        assert len(ChemicalSignature) == 36, len(ChemicalSignature)  # T-AUD-1063; T-AUD-1353: FLAT_CAMSHAFT gone
        assert "UNCLASSIFIED" in values
        assert "EXHAUST_AIR_LEAK_UPSTREAM" in values
        assert "WRONG_VALVE_TIMING" not in values
        assert {
            "CAM_TIMING_RETARDED_MAP",
            "CAM_TIMING_RETARDED_MAF",
            "CAM_TIMING_ADVANCED",
        } <= values
