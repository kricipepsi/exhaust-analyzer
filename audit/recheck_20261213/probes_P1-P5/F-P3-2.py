"""T-AUD-668 F-P3-2: one KOEO MAP-baro value (C3 CONTROL_REFERENCE_FAULT) and nothing else -> what does REG-V2 return."""
import logging
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "labs/comlab"))
logging.disable(logging.CRITICAL)

from registry.integration_shim import RegistryV2Router  # noqa: E402

out = RegistryV2Router().route_case({"obd_live_data": {"koeo_map_baro_delta_kpa": 6.0}})
print({k: out[k] for k in sorted(out) if not isinstance(out[k], (list, dict))})
