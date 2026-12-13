"""T-AUD-668 F-P3-3: how many test_csv_cases_dtclab rows take the early `return` (test_cases.py, no DTC and no FF core)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "labs/dtclab"))

from tests import test_cases as tc  # noqa: E402
from tests.conftest import parse_dtc_cell  # noqa: E402

rows = tc._load_csv_rows()
early = [tc._make_row_id(r) for r in rows if not parse_dtc_cell(r.get("dtcs", "")) and tc._build_ff_from_row(r) is None]
print(f"rows {len(rows)}; early-return (no DTCLab code run) {len(early)}; e.g. {early[:2]}")
