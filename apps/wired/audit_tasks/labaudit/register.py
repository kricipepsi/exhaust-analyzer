"""T-AUD-28..46: claim registers for each lab's wiki and docs (Cowork tool).

Extract:  python -I register.py extract --lab comlab --set wiki
Coverage: python -I register.py coverage --lab comlab --set wiki  (T-AUD-648: fresh extract vs the candidates file; writes nothing)
Check:    python -I register.py check   --lab comlab --set wiki [--first C0001 --last C0418]  (a slice: coverage
          is required only for candidates in the range; drift and claim checks cover every row)

extract writes <lab>_<set>_candidates.csv beside this file: one row per line holding a digit, with auto=NON_DOMAIN when
every digit is a section number, id, date, version or list marker. check checks <lab>_<set>_claims.csv against it:
the format of labs/gaslab/audit_tasks/wikiaudit/README.md § claims.csv, with claim_id = PREFIX[lab, set] + 4 digits.
same_as may name a claim of any register: the GASLab wiki register (W ids), the code registers (GK, CK, RK ids) or
another register in this folder. Exit 0 with a last line "CLAIMS OK ..." on a pass; exit 1 with "ERROR" lines.
The GASLab wiki register stays in labs/gaslab/audit_tasks/wikiaudit/ (W ids); this tool does not rewrite it.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
# Files per (lab, set), relative to repo/labs/<lab>. A row adds its own set here before it extracts.
SETS: dict[tuple[str, str], list[str]] = {
    ("gaslab", "docs"): [f"docs/{d}_GASLab.md" for d in ("PRD", "HLD", "LLD", "DLD", "BDD", "ADR")],
    # T-AUD-31: design docs, ADRs (not the README index), the cross-lab page and COMLab's vocabulary copies.
    ("comlab", "docs"): [f"docs/COMLab_{d}.md" for d in ("PRD", "HLD", "LLD", "DLD", "BDD")]
    + sorted(p.relative_to(REPO / "labs/comlab").as_posix() for p in (REPO / "labs/comlab/docs/adr").glob("ADR-*.md"))
    + ["docs/CROSS_LAB_DEPENDENCIES.md"]
    + [f"docs/Vocabulary/{v}.md" for v in ("DTC_VOCABULARY", "OBD_VOCABULARY", "SEMANTIC_CONTRACT")],
    # T-AUD-34: DTCLab design docs and its vocabulary (not docs/audits/, which are reports).
    ("dtclab", "docs"): [f"docs/{d}_DTCLab.md" for d in ("PRD", "HLD", "LLD", "DLD", "BDD", "ADR")]
    + ["docs/DTC_VOCABULARY.md"],
    # T-AUD-37/39/41: the design docs and the vocabulary of OBDLab, DNALab and SymptomLab.
    ("obdlab", "docs"): [f"docs/{d}_OBDLab.md" for d in ("PRD", "HLD", "LLD", "DLD", "BDD", "ADR")]
    + ["docs/OBD_VOCABULARY.md"],
    ("dnalab", "docs"): [f"docs/{d}_DNALab.md" for d in ("PRD", "HLD", "LLD", "DLD", "BDD", "ADR")]
    + ["docs/DNA_VOCABULARY.md"],
    ("symptomlab", "docs"): [f"docs/{d}_SymptomLab.md" for d in ("PRD", "HLD", "LLD", "DLD", "BDD", "ADR")]
    + ["docs/SYMPTOM_VOCABULARY.md"],
    # T-AUD-45: VINLab design docs and vocabulary (not graph/ reports, ingest_ready/ chunk copies or research notes).
    ("vinlab", "docs"): [f"docs/{d}_VINLab.md" for d in ("PRD", "HLD", "LLD", "DLD", "BDD", "ADR")]
    + ["docs/VIN_VOCABULARY.md"],
    # T-AUD-46: the repo-level docs/ tree (relative to repo/, see lab_root).
    ("repo", "docs"): sorted(p.relative_to(REPO).as_posix() for p in (REPO / "docs").rglob("*.md")),
}
PREFIX = {("gaslab", "docs"): "GD", ("comlab", "wiki"): "CW", ("comlab", "docs"): "CD", ("dtclab", "wiki"): "TW",
          ("dtclab", "docs"): "TD", ("obdlab", "wiki"): "OW", ("obdlab", "docs"): "OD", ("dnalab", "wiki"): "NW",
          ("dnalab", "docs"): "ND", ("symptomlab", "wiki"): "SW", ("symptomlab", "docs"): "SD",
          ("vinlab", "wiki"): "VW", ("vinlab", "docs"): "VD", ("repo", "docs"): "RD"}
CLASSES = {"LEGAL_LIMIT", "PHYSICAL_CONSTANT", "ANALYSER_SPEC", "TYPICAL_RANGE", "DIAGNOSTIC_THRESHOLD",
           "RULE_OF_THUMB", "INTERNAL_PARAMETER", "NON_DOMAIN"}
FIELDS = ["claim_id", "cand_id", "file", "line", "quantity", "value", "unit", "condition", "class", "same_as",
          "suspect"]
CAND_FIELDS = ["cand_id", "file", "line", "sha", "auto", "text"]
NON_DOMAIN_RE = re.compile("|".join([
    r"\{#[^}]*\}", r"\b(?:F|T|R|M|L|H)-[A-Z0-9]+(?:-[A-Za-z0-9]+)*", r"\bADR-\d+\b", r"\b20\d\d-\d\d-\d\d\b",
    r"\bv\d+(?:\.\d+)*\b", r"\b\d\d[ab]?_[a-z_]+(?:\.md)?\b", r"§\s*\d+(?:\.\d+)*", r"\b[A-Z]+WIKI-\d+[A-Z]?\b",
    r"^\s*#+\s*\d+(?:\.\d+)*[a-z]?\b", r"^\s*\d+\.\s", r"\bchunk\s+\d+\b",
]))
NUM_RE = re.compile(r"\d+(?:[.,]\d+)?")
OTHER_REGISTERS = [REPO / "labs/gaslab/audit_tasks/wikiaudit/claims.csv",
                   *(REPO / "apps/wired/audit_tasks/codeaudit").glob("claims_*.csv")]


def lab_root(lab: str) -> Path:
    return REPO if lab == "repo" else REPO / "labs" / lab


def files_for(lab: str, kind: str) -> list[str]:
    root = lab_root(lab)
    if kind == "wiki":
        return sorted(p.relative_to(root).as_posix() for p in (root / "wiki").rglob("*.md"))
    return SETS[(lab, kind)]


def nums(s: str) -> set[str]:
    return {n.replace(",", ".").lstrip("0") or "0" for n in NUM_RE.findall(s)}


def sha(line: str) -> str:
    return hashlib.sha1(line.encode("utf-8")).hexdigest()[:10]


def mojibake(s: str) -> bool:
    if s.isascii():
        return False
    try:
        return s.encode("cp1252").decode("utf-8") != s
    except (UnicodeEncodeError, UnicodeDecodeError):
        return False


def extract_rows(lab: str, kind: str) -> list[dict]:
    """Pure core: every digit-bearing line of the lab's files as a candidate row (ids in file order)."""
    root = lab_root(lab)
    rows: list[dict] = []
    for rel in files_for(lab, kind):
        for n, line in enumerate((root / rel).read_text(encoding="utf-8").splitlines(), 1):
            if not re.search(r"\d", line):
                continue
            auto = "" if re.search(r"\d", NON_DOMAIN_RE.sub(" ", line)) else "NON_DOMAIN"
            rows.append({"cand_id": f"C{len(rows) + 1:04d}", "file": rel, "line": n, "sha": sha(line), "auto": auto,
                         "text": line.strip()})
    return rows


def coverage(lab: str, kind: str) -> int:
    """T-AUD-648: list domain lines a fresh extract finds that the candidates file lacks (file, line, sha). Exit 1 on a gap."""
    with (HERE / f"{lab}_{kind}_candidates.csv").open(encoding="utf-8", newline="") as fh:
        have = {(r["file"], r["line"], r["sha"]) for r in csv.DictReader(fh)}
    miss = [r for r in extract_rows(lab, kind) if not r["auto"] and (r["file"], str(r["line"]), r["sha"]) not in have]
    for r in miss:
        print(f"MISSING {r['file']}:{r['line']} {r['text'][:80]}")
    print(f"COVERAGE {'GAP' if miss else 'OK'} {lab}/{kind} missing {len(miss)}")
    return 1 if miss else 0


def extract(lab: str, kind: str) -> int:
    rows = extract_rows(lab, kind)
    out = HERE / f"{lab}_{kind}_candidates.csv"
    with out.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=CAND_FIELDS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    auto = sum(1 for r in rows if r["auto"])
    print(f"{out.name}: candidates {len(rows)} auto_non_domain {auto} to_classify {len(rows) - auto}")
    return 0


def known_ids(own: Path) -> set[str]:
    ids: set[str] = set()
    for p in [*OTHER_REGISTERS, *HERE.glob("*_claims.csv")]:
        if p != own and p.exists():
            with p.open(encoding="utf-8", newline="") as fh:
                ids |= {r["claim_id"] for r in csv.DictReader(fh)}
    return ids


def check(lab: str, kind: str, first: str | None = None, last: str | None = None) -> int:
    root = lab_root(lab)
    prefix = PREFIX[(lab, kind)]
    errors: list[str] = []
    with (HERE / f"{lab}_{kind}_candidates.csv").open(encoding="utf-8", newline="") as fh:
        cands = {r["cand_id"]: r for r in csv.DictReader(fh)}
    cache: dict[str, list[str]] = {}
    for c in cands.values():
        lines = cache.setdefault(c["file"], (root / c["file"]).read_text(encoding="utf-8").splitlines())
        n = int(c["line"])
        if (sha(lines[n - 1]) if n <= len(lines) else "") != c["sha"]:
            errors.append(f"ERROR drift {c['cand_id']} {c['file']}:{n} no longer matches the candidates file")
    own = HERE / f"{lab}_{kind}_claims.csv"
    with own.open(encoding="utf-8", newline="") as fh:
        rd = csv.DictReader(fh)
        if rd.fieldnames != FIELDS:
            print(f"ERROR header {rd.fieldnames} != {FIELDS}")
            return 1
        claims = list(rd)
    for cid, k in Counter(r["claim_id"] for r in claims).items():
        if k > 1:
            errors.append(f"ERROR duplicate claim_id {cid}")
    mine = {r["claim_id"]: r for r in claims}
    others = known_ids(own)
    covered: set[str] = set()
    for r in claims:
        cid = r["claim_id"]
        for f in FIELDS:
            if mojibake(r[f]):
                errors.append(f"ERROR {cid}: {f} is double-encoded (UTF-8 read as cp1252): {r[f][:40]!r}")
        if not re.fullmatch(prefix + r"\d{4}", cid):
            errors.append(f"ERROR {cid}: claim_id must be {prefix} + 4 digits")
        c = cands.get(r["cand_id"])
        if c is None:
            errors.append(f"ERROR {cid}: unknown cand_id {r['cand_id']}")
            continue
        covered.add(c["cand_id"])
        if r["file"] != c["file"] or r["line"] != c["line"]:
            errors.append(f"ERROR {cid}: file/line {r['file']}:{r['line']} != candidate {c['file']}:{c['line']}")
        if r["class"] not in CLASSES:
            errors.append(f"ERROR {cid}: class {r['class']!r} not in {sorted(CLASSES)}")
            continue
        if r["class"] == "NON_DOMAIN":
            continue
        for f in ("quantity", "value", "unit", "condition"):
            if not r[f].strip():
                errors.append(f"ERROR {cid}: {f} empty for class {r['class']}")
        missing = nums(r["value"]) - nums(c["text"])
        if missing:
            errors.append(f"ERROR {cid}: value number(s) {sorted(missing)} not in the line text")
        s = r["same_as"].strip()
        if s:
            if s in mine:
                if mine[s]["cand_id"] == r["cand_id"]:
                    errors.append(f"ERROR {cid}: same_as points into its own line")
            elif s not in others:
                errors.append(f"ERROR {cid}: same_as {s} is not a claim_id of any register")
    in_range = [c for c in cands.values() if (first or "") <= c["cand_id"] <= (last or "C~")]
    for c in in_range:
        if not c["auto"] and c["cand_id"] not in covered:
            errors.append(f"ERROR uncovered {c['cand_id']} {c['file']}:{c['line']}")
    for e in errors:
        print(e)
    if errors:
        print(f"CLAIMS FAIL {len(errors)} error(s)")
        return 1
    cls = Counter(r["class"] for r in claims)
    todo = sum(1 for c in in_range if not c["auto"])
    print("classes " + " ".join(f"{k}={cls[k]}" for k in sorted(cls)))
    print(f"suspect {sum(1 for r in claims if r['suspect'].strip())}")
    rng = f" range {first or 'C0001'}-{last or 'end'}" if first or last else ""
    print(f"CLAIMS OK {lab}/{kind}{rng} candidates {todo} covered claims {len(claims)}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mode", choices=["extract", "check", "coverage"])
    ap.add_argument("--lab", required=True)
    ap.add_argument("--set", dest="kind", choices=["wiki", "docs"], required=True)
    ap.add_argument("--first", help="check: first cand_id whose coverage is required (a slice)")
    ap.add_argument("--last", help="check: last cand_id whose coverage is required (a slice)")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    if (a.lab, a.kind) not in PREFIX:
        ap.error(f"no prefix for {a.lab}/{a.kind}: add it to PREFIX (and to SETS for docs)")
    if a.mode == "coverage":
        return coverage(a.lab, a.kind)
    return extract(a.lab, a.kind) if a.mode == "extract" else check(a.lab, a.kind, a.first, a.last)


if __name__ == "__main__":
    sys.exit(main())
