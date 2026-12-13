"""T-AUD-668 F-P5-3: which pillow does the deploy pin, and does streamlit's pin still cap pillow below 13
(the release that fixed the 37 advisories of P5)? pip-audit is not re-run: it needs PyPI (no network)."""
from importlib.metadata import requires, version
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
con = (REPO / "constraints.txt").read_text(encoding="utf-8").splitlines()
pin = [ln for ln in con if ln.lower().startswith(("pillow==", "streamlit=="))]
req = [ln for ln in (REPO / "requirements.txt").read_text(encoding="utf-8").splitlines() if ln.startswith("streamlit")]
cap = [r for r in requires("streamlit") if r.lower().startswith("pillow")]
print(f"constraints {pin}; requirements {req}; venv pillow {version('pillow')}; streamlit {version('streamlit')} requires {cap}")
