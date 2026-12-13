"""T-AUD-668 F-P5-7: lab requirements.txt vs pyproject runtime dependencies (test tools as runtime, spec drift)."""
import re
import tomllib
from pathlib import Path

REPO = Path(__file__).resolve().parents[3]


def names(specs):
    return {re.split(r"[<>=!~\[ ;]", s.strip(), maxsplit=1)[0].lower().replace("_", "-"): s.strip() for s in specs}


for pp in sorted(REPO.glob("labs/*/pyproject.toml")):
    rq = pp.parent / "requirements.txt"
    if not rq.exists():
        continue
    run = names(tomllib.loads(pp.read_text(encoding="utf-8"))["project"].get("dependencies", []))
    req = names(ln for ln in rq.read_text(encoding="utf-8").splitlines() if ln.strip() and not ln.startswith(("#", "-")))
    only_req = sorted(set(req) - set(run))
    differ = {k: (run[k], req[k]) for k in set(run) & set(req) if run[k].lower() != req[k].lower()}
    print(f"{pp.parent.name}: only in requirements.txt {only_req}; spec differs {differ}")
