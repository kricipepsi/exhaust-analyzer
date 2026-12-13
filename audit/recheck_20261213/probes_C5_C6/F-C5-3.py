"""F-C5-3 recheck: on a WIDEBAND_AFR car the typed AFR reaches OBDLab as lambda, and the verdict moves with it.

The October probe (test_f3_afr_sent_as_equivalence_ratio) used VIN WDD1690321J749046, which no
longer decodes as WIDEBAND_AFR (its payload has no wideband key, so the probe dies on None).
This probe uses JF1GG9LK43G020691 (real VIN, 2003 Subaru, decodes HIGH + WIDEBAND_AFR), so the
UI is in full mode and the composition expects the wideband key.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(ROOT / "audit/scratch/C5"))
import c5_lib as L  # noqa: E402
import test_c5_probes as T  # noqa: E402

VIN = "JF1GG9LK43G020691"
for v in ("WDD1690321J749046", VIN):
    w = L.decoded_widgets(v)
    print(f"{v} decodes: confidence={w['vin_confidence']} upstream O2={w['active_upstream_o2_type']}")
for afr in (10.0, 14.7, 20.0):
    w = L.decoded_widgets(VIN, dtc_module=False, obd_upstream_o2_val=afr,
                          obd_shrtft1=1.0, obd_longft1=2.0, obd_shrtft2=1.0, obd_longft2=2.0,  # 2-bank boxer
                          obd_engine_rpm=800, obd_coolant_temp_c=90.0,
                          obd_fuel_sys_status="CL", **T.SYM, **L.GOOD_GAS)
    p, r, e = L.run(w)
    print(f"AFR {afr}: pid_wideband_equivalence_ratio={p['obd'].get('pid_wideband_equivalence_ratio')} -> "
          f"{e or L.verdict_str(r)}")
