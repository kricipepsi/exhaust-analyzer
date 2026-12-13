"""F-C6-6 recheck: wideband AFR is assigned to every 2001+ injected car without a vref hint."""
import contextlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "audit/scratch/C6"))
import c6_lib as L  # noqa: E402
import test_c6_probes as T  # noqa: E402
from vinlab.overlay.switches import derive_upstream_o2_type  # noqa: E402


def rerun(name, *args):
    """Re-run one October probe of audit/scratch/C6; PASS = the claim holds (defect absent)."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            getattr(T, name)(*args)
        return "PASS"
    except BaseException as e:  # AssertionError, or pytest's Failed
        return f"FAIL {type(e).__name__}: {str(e)[:160]}"


print("derive_upstream_o2_type(2003, 'PORT_INJECTION', '') =",
      derive_upstream_o2_type(2003, "PORT_INJECTION", "").value)
print("test_f6_upstream_o2_population:", rerun("test_f6_upstream_o2_population")[:80])
wb = n = 0
for v in L.real_vins():
    try:
        d = L.decode(v)
    except L.VINDecodeError:
        continue
    if d.model_year and d.model_year >= 2001:
        n += 1
        wb += d.emissions.upstream_o2_type.value == "WIDEBAND_AFR"
print(f"real VIN decodes dated >=2001: {n}; WIDEBAND_AFR: {wb}")
