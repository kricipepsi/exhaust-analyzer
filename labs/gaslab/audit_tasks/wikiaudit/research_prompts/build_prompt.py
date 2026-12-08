"""Research prompts for open claims: wiki DIAGNOSTIC_THRESHOLD (T-GASA-29 split, rows T-GASA-30..55) and code-only
roots of the code-literal register (T-AUD-22 remainder, T-AUD-267: rows T-AUD-268..).

Run from this folder's parent (wikiaudit/):
  python -I research_prompts/build_prompt.py build T-GASA-NN   writes research_prompts/RESEARCH_T-GASA-NN.md
  python -I research_prompts/build_prompt.py check T-GASA-NN   exit 0 and "OK T-GASA-NN ..." when the prompt is complete
(T-AUD-NNN rows the same.)

A prompt is the template header (without its last line "## Claims"), a "## Topic" section that the row's implementer
writes in place of the TOPIC placeholder, then "## Claims" and one table row per claim of the slice in
research_prompts/slices.csv, in register order (claims.csv, then the code registers claims_gaslab, claims_comlab,
claims_rest). Cowork wrote this helper (2026-12-08; code registers T-AUD-267, 2026-12-09).
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WIKIAUDIT = HERE.parent
CODEAUDIT = WIKIAUDIT.parents[3] / "apps" / "wired" / "audit_tasks" / "codeaudit"
REGISTERS = [WIKIAUDIT / "claims.csv"] + [CODEAUDIT / f"claims_{g}.csv" for g in ("gaslab", "comlab", "rest")]
TEMPLATE = Path("C:/4DApp/external_research/_template_header.md")
PLACEHOLDER = "<!-- TOPIC: the implementer replaces this line with the Topic section -->"
EMPTY_SUSPECT = "not checked yet: no emissions paper states it (paper sweep pilot S20); needs a workshop or OBD source"
CODE_SUSPECT = "not checked yet: code literal with no primary source (T-AUD-22)"
MIN_QUESTIONS = 3
COLUMNS = "| claim_id | source file:line | quantity | value | unit | condition | class | why suspect |"


def _cell(text: str) -> str:
    return " ".join(text.split()).replace("|", "/")


def header() -> str:
    text = TEMPLATE.read_text(encoding="utf-8")
    head, sep, _ = text.rpartition("## Claims")
    if not sep:
        raise SystemExit(f"{TEMPLATE}: no '## Claims' line")
    return head


def slice_rows(row: str) -> list[str]:
    ids = [r["claim_id"] for r in csv.DictReader(open(HERE / "slices.csv", encoding="utf-8")) if r["row"] == row]
    if not ids:
        raise SystemExit(f"{row}: no slice in slices.csv")
    wanted = set(ids)
    out = []
    for register in REGISTERS:
        for c in csv.DictReader(open(register, encoding="utf-8")):
            if c["claim_id"] in wanted:
                out.append("| " + " | ".join(_cell(x) for x in _cells(c)) + " |")
    if len(out) != len(wanted):
        raise SystemExit(f"{row}: {len(wanted)} ids in slices.csv, {len(out)} found in the registers")
    return out


def _cells(c: dict) -> list[str]:
    """One table row. A wiki claim (W...) keeps its suspect text; a code claim says what the code cites."""
    if c["claim_id"].startswith("W"):
        why = c["suspect"] or EMPTY_SUSPECT
    else:
        why = c["suspect"] or CODE_SUSPECT
        if c.get("citation"):
            why += f"; the code cites: {c['citation']}"
    return [c["claim_id"], f"{c['file']}:{c['line']}", c["quantity"], c["value"], c["unit"], c["condition"],
            c["class"], why]


def table(row: str) -> str:
    return "## Claims\n\n" + COLUMNS + "\n" + "|---" * 8 + "|\n" + "\n".join(slice_rows(row)) + "\n"


def build(row: str) -> int:
    out = HERE / f"RESEARCH_{row}.md"
    if out.exists():
        print(f"refused: {out.name} exists", file=sys.stderr)
        return 2
    text = header() + PLACEHOLDER + "\n\n" + table(row)
    out.write_text(text, encoding="utf-8", newline="\n")
    print(f"wrote {out.name}: {len(slice_rows(row))} claims")
    return 0


def check(row: str) -> int:
    path = HERE / f"RESEARCH_{row}.md"
    text = path.read_text(encoding="utf-8")
    problems = []
    if not text.startswith(header()):
        problems.append("the text does not start with the template header")
    if PLACEHOLDER in text:
        problems.append("the TOPIC placeholder is still there")
    if not text.endswith(table(row)):
        problems.append("the claims table does not equal the slice (build output)")
    topic = text[len(header()):].partition("## Claims")[0] if text.startswith(header()) else ""
    if not topic.startswith("## Topic: "):
        problems.append("no '## Topic: ' line directly after the header")
    questions = len(re.findall(r"^\d+\. ", topic, re.M))
    if questions < MIN_QUESTIONS:
        problems.append(f"{questions} numbered questions in Topic, need >= {MIN_QUESTIONS}")
    if not re.search(r"^Sources to try first: .{20,}", topic, re.M):
        problems.append("no 'Sources to try first: ' line in Topic")
    if f"Row: {row}" not in topic:
        problems.append(f"no 'Row: {row}' line in Topic")
    ids = [line.split(" | ")[0][2:] for line in slice_rows(row)]
    missing = [i for i in ids if not re.search(rf"\b{i}\b", topic)]
    if missing:
        problems.append(f"{len(missing)} claim ids named in no Topic line: {' '.join(missing)}")
    for p in problems:
        print(f"FAIL {row}: {p}")
    if problems:
        return 1
    print(f"OK {row}: {len(slice_rows(row))} claims, {questions} questions")
    return 0


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[0] not in ("build", "check") or not re.fullmatch(r"T-(GASA|AUD)-\d+", argv[1]):
        print(__doc__, file=sys.stderr)
        return 2
    return build(argv[1]) if argv[0] == "build" else check(argv[1])


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
