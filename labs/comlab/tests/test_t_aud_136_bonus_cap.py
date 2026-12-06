"""T-AUD-136 (docs G19, T-AUD-103): bonus_on_dtc_match is capped at 0.5 (COMLab_LLD §8.1); the schema enforces it."""

import pydantic
import pytest

from comlab.core import fault_atlas_router as R


def _scoring_model() -> type[pydantic.BaseModel]:
    for obj in vars(R).values():
        if isinstance(obj, type) and issubclass(obj, pydantic.BaseModel) and "bonus_on_dtc_match" in obj.model_fields:
            return obj
    raise AssertionError("no model with bonus_on_dtc_match")


def test_bonus_cap_is_05() -> None:
    model = _scoring_model()
    field = model.model_fields["bonus_on_dtc_match"]
    assert any(getattr(m, "le", None) == 0.5 for m in field.metadata)


def test_bonus_above_cap_rejected() -> None:
    model = _scoring_model()
    other = {name: 0.5 for name in model.model_fields if name != "bonus_on_dtc_match"}
    with pytest.raises(pydantic.ValidationError):
        model(bonus_on_dtc_match=0.6, **other)
