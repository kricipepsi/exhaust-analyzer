"""Script 1: Horizon Context Injector — loads the era-sensitivity masks.

COMLab does NOT parse the VIN or compute the horizon — both are pre-supplied
by DNALab per NewArchPlan §2.

Source: COMLab_LLD.md §6.1.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

__all__ = ["HorizonContextInjector"]


class HorizonContextInjector:
    """Loads the era-sensitivity threshold masks from yaml.

    Source: lld: §6.1.
    """

    def __init__(self, masks_yaml_path: str | Path) -> None:
        """Load eras_sensitivity_masks.yaml once. Cached for process lifetime.

        Source: lld: §6.1.
        """
        self._masks_yaml_path = Path(masks_yaml_path)
        self._masks: dict[str, Any] | None = None
        self._default_mask: dict[str, Any] = {}  # T-FX-PURGE-1: cached default

    def _load_masks(self) -> dict[str, Any]:
        if self._masks is None:
            with self._masks_yaml_path.open("r", encoding="utf-8") as fh:
                self._masks = yaml.safe_load(fh)
        assert self._masks is not None  # guaranteed after load
        return self._masks
