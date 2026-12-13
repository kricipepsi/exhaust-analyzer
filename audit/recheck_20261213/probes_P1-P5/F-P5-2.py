"""T-AUD-668 F-P5-2: is the deployed third-party closure pinned (requirements.txt -c, constraints.txt all ==)?"""
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]
req = (REPO / "requirements.txt").read_text(encoding="utf-8").splitlines()
con = [ln.strip() for ln in (REPO / "constraints.txt").read_text(encoding="utf-8").splitlines()
       if ln.strip() and not ln.lstrip().startswith("#")]
unpinned = [ln for ln in con if "==" not in ln]
print(f"requirements -c lines {[ln for ln in req if ln.startswith('-c')]}; constraints entries {len(con)}; not == {unpinned}")
