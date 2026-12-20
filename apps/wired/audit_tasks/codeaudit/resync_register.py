"""T-AUD-22-RESYNC: re-key a line-keyed register after the audited files changed (Cowork tool).

python -I resync_register.py --register gaslab-code|comlab-code|rest-code|vinlab-code|wiki|<lab>-wiki|<lab>-docs --base <git rev> [--apply]
The register's candidates were keyed (line + sha of the line text) to the files as they were at --base. For each
candidate whose line no longer matches, the old file (git show <base>:<file>) is diffed against the working file:
- an unchanged line that moved gets its new line number (candidates and claims rows);
- a replaced line (paired in order inside a replaced block) gets its new line number, sha and text, and is listed as CHANGED: its claims keep their
  old value until a person re-classifies them (the claims checker then flags any value no longer in the line);
- a deleted line is listed as GONE and left as it is; with --drop-gone its candidate and claim rows are removed
  (ids are labels: the other ids stay, so a fresh extract_code_candidates.py run no longer reproduces the file).
Without --apply nothing is written. Prints one line per CHANGED/GONE candidate and a summary line.
"""
from __future__ import annotations

import argparse
import csv
import difflib
import hashlib
import io
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
REGISTERS = {
    "gaslab-code": (REPO, HERE / "candidates_gaslab.csv", HERE / "claims_gaslab.csv"),
    "comlab-code": (REPO, HERE / "candidates_comlab.csv", HERE / "claims_comlab.csv"),
    "rest-code": (REPO, HERE / "candidates_rest.csv", HERE / "claims_rest.csv"),
    "vinlab-code": (REPO, HERE / "candidates_vinlab.csv", HERE / "claims_vinlab.csv"),
    "wiki": (REPO / "labs" / "gaslab", REPO / "labs/gaslab/audit_tasks/wikiaudit/candidates.csv",
             REPO / "labs/gaslab/audit_tasks/wikiaudit/claims.csv"),
}
# The lab wiki/docs registers of labaudit/register.py: <lab>-<set>, files relative to labs/<lab> (repo docs: the repo).
LABAUDIT = HERE.parent / "labaudit"
for _cand in sorted(LABAUDIT.glob("*_candidates.csv")):
    _lab, _set = _cand.name.removesuffix("_candidates.csv").rsplit("_", 1)
    REGISTERS[f"{_lab}-{_set}"] = (REPO if _lab == "repo" else REPO / "labs" / _lab, _cand,
                                   LABAUDIT / f"{_lab}_{_set}_claims.csv")


def sha(s: str) -> str:
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:10]


def line_map(old: list[str], new: list[str]) -> dict[int, tuple[str, int]]:
    """1-based old line -> (kind, new line): kind 'same' or 'changed'; deleted lines are absent."""
    out: dict[int, tuple[str, int]] = {}
    sm = difflib.SequenceMatcher(a=old, b=new, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                out[i1 + k + 1] = ("same", j1 + k + 1)
        elif tag == "replace":  # paired in order; extra old lines are deleted, extra new lines are new
            for k in range(min(i2 - i1, j2 - j1)):
                out[i1 + k + 1] = ("changed", j1 + k + 1)
    return out


def read_csv(p: Path) -> tuple[list[str], list[dict[str, str]]]:
    with p.open(encoding="utf-8", newline="") as fh:
        rd = csv.DictReader(fh)
        return list(rd.fieldnames or []), list(rd)


def write_csv(p: Path, fields: list[str], rows: list[dict[str, str]]) -> None:
    with p.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def render_csv(fields: list[str], rows: list[dict[str, str]]) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=fields, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def sync_crosscheck(folder: Path, new_line: dict[str, int], apply: bool) -> int:
    """T-AUD-362: set `line` in each crosscheck_*.csv row whose claim_id is a re-keyed claim; return the rows changed.
    Every file is prepared before any is written. A file that needs a change but does not round-trip through the csv
    module byte for byte is refused (SystemExit, nothing written): fail closed rather than edit text by hand
    (T-AUD-362 review). Nothing is written without apply."""
    total = 0
    pending: list[tuple[Path, str]] = []
    for p in sorted(folder.glob("crosscheck_*.csv")):
        raw = p.read_bytes().decode("utf-8")
        fields, rows = read_csv(p)
        hit = 0
        for r in rows:
            m = new_line.get(r["claim_id"])
            if m is None or r["line"] == str(m):
                continue
            r["line"] = str(m)
            hit += 1
        if hit:
            fields0, rows0 = read_csv(p)
            if render_csv(fields0, rows0) != raw:
                raise SystemExit(f"REFUSE {p.name}: does not round-trip through csv byte for byte; "
                                 f"{hit} line cell(s) not written, nothing written")
            pending.append((p, render_csv(fields, rows)))
        total += hit
    if apply:
        for p, text in pending:
            p.write_bytes(text.encode("utf-8"))
    return total


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--register", choices=sorted(REGISTERS), required=True)
    ap.add_argument("--base", required=True)
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--drop-gone", action="store_true")
    a = ap.parse_args()
    root, cand_p, claim_p = REGISTERS[a.register]
    cfields, cands = read_csv(cand_p)
    kfields, claims = read_csv(claim_p)
    rel_root = root.relative_to(REPO).as_posix()
    # T-AUD-1066: files changed since --base; their rows always go through the base diff
    relative = [] if rel_root == "." else [f"--relative={rel_root}"]
    # T-AUD-1067: -z gives raw (unquoted) paths; files added since --base have no base blob and keep the fast path
    diff_cmd = ["git", "-C", str(REPO), "diff", "--name-only", "-z", "--diff-filter=a", *relative, a.base]
    changed_files = set(filter(None, subprocess.run(diff_cmd, capture_output=True, text=True, encoding="utf-8",
                                                    check=True).stdout.split("\0")))
    new_lines: dict[str, list[str]] = {}
    maps: dict[str, dict[int, tuple[str, int]]] = {}
    moved = changed = gone = 0
    remap: dict[str, int] = {}
    dropped: set[str] = set()
    for c in cands:
        f = c["file"]
        if f not in new_lines:
            p = root / f  # a file deleted since --base reads as empty: all its candidates are GONE
            new_lines[f] = p.read_text(encoding="utf-8").splitlines() if p.exists() else []
        cur = new_lines[f]
        n = int(c["line"])
        # an unchanged file keeps its rows; in a changed file a run of identical lines can shift (T-AUD-1066)
        if f not in changed_files and n <= len(cur) and sha(cur[n - 1]) == c["sha"]:
            continue
        if f not in maps:
            gpath = f if rel_root == "." else f"{rel_root}/{f}"
            old = subprocess.run(["git", "-C", str(REPO), "show", f"{a.base}:{gpath}"], capture_output=True,
                                 text=True, encoding="utf-8", check=True).stdout.splitlines()
            maps[f] = line_map(old, cur)
        hit = maps[f].get(n)
        if hit is None:
            gone += 1
            print(f"GONE {c['cand_id']} {f}:{n}")
            dropped.add(c["cand_id"])
            continue
        kind, m = hit
        if kind == "same" and m == n and sha(cur[m - 1]) == c["sha"]:
            continue  # the line did not move
        if kind == "same" and sha(cur[m - 1]) == c["sha"]:
            moved += 1
        else:
            changed += 1
            print(f"CHANGED {c['cand_id']} {f}:{n}->{m} {cur[m - 1].strip()[:100]}")
            c["sha"], c["text"] = sha(cur[m - 1]), cur[m - 1].strip()
        c["line"] = str(m)
        remap[c["cand_id"]] = m
    if a.drop_gone and dropped:
        gone_claims = [k["claim_id"] for k in claims if k["cand_id"] in dropped]
        print("DROPPED candidates " + " ".join(sorted(dropped)) + " claims " + (" ".join(gone_claims) or "none"))
        cands = [c for c in cands if c["cand_id"] not in dropped]
        claims = [k for k in claims if k["cand_id"] not in dropped]
    for k in claims:
        if k["cand_id"] in remap:
            k["line"] = str(remap[k["cand_id"]])
    xc = 0  # wiki and docs registers change no crosscheck file
    if a.register.endswith("-code"):
        xc = sync_crosscheck(HERE, {k["claim_id"]: remap[k["cand_id"]] for k in claims if k["cand_id"] in remap},
                             a.apply)
    print(f"RESYNC {a.register} base={a.base} moved {moved} changed {changed} gone {gone}"
          f" claims re-keyed {sum(1 for k in claims if k['cand_id'] in remap)} crosscheck rows {xc}"
          + ("" if a.apply else " (dry run)"))
    if a.apply:
        write_csv(cand_p, cfields, cands)
        write_csv(claim_p, kfields, claims)
    return 0


if __name__ == "__main__":
    sys.exit(main())
