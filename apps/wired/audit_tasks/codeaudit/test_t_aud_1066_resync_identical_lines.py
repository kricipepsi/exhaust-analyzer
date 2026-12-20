"""T-AUD-1066: resync maps rows of a changed file through the base diff, also on runs of identical lines.

Before the fix a row stayed at its old line when that line still had the same sha, so an insert above three
identical lines left two rows on one line and the last line without a row (T-AUD-1061, ingestion.py).
"""
from __future__ import annotations

import csv
import hashlib
import subprocess
import sys
from pathlib import Path

import pytest
import resync_register

X = "    default=None, ge=-100.0, le=99.22"
OLD = ["a = 1", X, X, X, "b = 2"]
NEW = ["a = 1", "c = 3", X, X, X, "b = 2"]


def _sha(s: str) -> str:
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:10]


def _git(root: Path, *args: str) -> None:
    subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)


def _repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, files: dict[str, list[str]]) -> Path:
    _git(tmp_path, "init", "-q")
    for name, lines in files.items():
        (tmp_path / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
    _git(tmp_path, "add", ".")
    _git(tmp_path, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "base")
    rows = [{"cand_id": f"K{i:04d}", "file": name, "line": str(n), "sha": _sha(lines[n - 1]), "auto": "",
             "text": lines[n - 1].strip()}
            for i, (name, lines, n) in enumerate(((nm, ls, k) for nm, ls in files.items()
                                                 for k in range(1, len(ls) + 1) if ls[k - 1] == X), 1)]
    with (tmp_path / "candidates.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    (tmp_path / "claims.csv").write_text("claim_id,cand_id,file,line\n", encoding="utf-8")
    monkeypatch.setattr(resync_register, "REPO", tmp_path)
    monkeypatch.setattr(resync_register, "HERE", tmp_path)
    monkeypatch.setattr(resync_register, "REGISTERS",
                        {"t-code": (tmp_path, tmp_path / "candidates.csv", tmp_path / "claims.csv")})
    return tmp_path


def _lines(root: Path) -> dict[str, tuple[str, int]]:
    with (root / "candidates.csv").open(encoding="utf-8", newline="") as fh:
        return {r["cand_id"]: (r["file"], int(r["line"])) for r in csv.DictReader(fh)}


def _run(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(sys, "argv", ["resync_register.py", "--register", "t-code", "--base", "HEAD", "--apply"])
    assert resync_register.main() == 0


def test_insert_above_identical_lines_moves_every_row(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                                      capsys: pytest.CaptureFixture[str]) -> None:
    root = _repo(tmp_path, monkeypatch, {"f.py": OLD})
    (root / "f.py").write_text("\n".join(NEW) + "\n", encoding="utf-8")
    _run(monkeypatch)
    assert _lines(root) == {"K0001": ("f.py", 3), "K0002": ("f.py", 4), "K0003": ("f.py", 5)}
    assert "moved 3 changed 0 gone 0" in capsys.readouterr().out


def test_unchanged_file_keeps_rows(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                   capsys: pytest.CaptureFixture[str]) -> None:
    root = _repo(tmp_path, monkeypatch, {"f.py": OLD, "g.py": OLD})
    (root / "f.py").write_text("\n".join(NEW) + "\n", encoding="utf-8")
    _run(monkeypatch)
    got = _lines(root)
    assert [got[k] for k in ("K0004", "K0005", "K0006")] == [("g.py", 2), ("g.py", 3), ("g.py", 4)]
    assert "moved 3 changed 0 gone 0" in capsys.readouterr().out


def test_non_ascii_path_is_mapped(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                  capsys: pytest.CaptureFixture[str]) -> None:
    """T-AUD-1067: git quotes non-ASCII paths unless -z; the row must still go through the base diff."""
    root = _repo(tmp_path, monkeypatch, {"café.py": OLD})
    (root / "café.py").write_text("\n".join(NEW) + "\n", encoding="utf-8")
    _run(monkeypatch)
    assert sorted(line for _, line in _lines(root).values()) == [3, 4, 5]


def test_file_added_since_base_keeps_its_rows(tmp_path: Path, monkeypatch: pytest.MonkeyPatch,
                                              capsys: pytest.CaptureFixture[str]) -> None:
    """T-AUD-1067: a staged file with no base blob keeps its rows instead of failing git show."""
    root = _repo(tmp_path, monkeypatch, {"f.py": OLD})
    (root / "h.py").write_text("\n".join(OLD) + "\n", encoding="utf-8")
    _git(root, "add", "h.py")
    with (root / "candidates.csv").open("a", encoding="utf-8", newline="") as fh:
        csv.writer(fh, lineterminator="\n").writerow(["K0009", "h.py", "2", _sha(X), "", X.strip()])
    _run(monkeypatch)
    assert _lines(root)["K0009"] == ("h.py", 2)
    assert "moved 0 changed 0 gone 0" in capsys.readouterr().out
