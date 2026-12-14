# T-AUD-778 — progress note (logic audit: COMLab ingestion and response schemas)

## Readiness challenge

- (a) Starting state matches the task: `git status --porcelain` empty; branch `audit-T-AUD-fixes-20261211`;
  BASE `00648c3c`; `check_area.py T-AUD-778 --list | wc -l` = `4`; `wc -l` on the list = 1479 (P1). Preconditions
  printed `checked` with no `MISSING` line. Pinned values were measured on `b2f3636c`; the counts still match on BASE.
- (b) Test fails for the intended reason: before the area file exists, `check_area.py T-AUD-778` can only print
  `ERROR no area file ...` (`check_area.py:94-95`). Each probe prints `REPRO` on BASE and turns to `NOREPRO`/exit 1
  when the defect is fixed.
- (c) Independently derived decisive values: P2 = 7 classes (`grep -c '^[1-7]\. \*\*' CHARTER.md` = 7). For the
  vehicle_dna request with `fuel_delivery_type=GDI`, `confidence=NONE`, `downstream_trim_role=SECONDARY_FUEL_TRIM`,
  the metadata path in `composition.py::_build_metadata` gives `GDI`, `None` litres, and the request gives
  `SECONDARY_FUEL_TRIM`; the schema gives `None`, `2.0`, `NONE` (scratch run). The probes compare against those values.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: I write `audit/logic_20261213/areas/T-AUD-778.md` that records a full read of the 4 schema
  modules, rules L1 and L2, and lists each defect with a class, a location, a severity and a probe. The decisive check
  is that `check_area.py T-AUD-778` prints `OK area T-AUD-778: 4 modules read, ...` and exits 0, and that removing a
  `## Modules read` row makes it print `ERROR missing module` and exit 1.

## Assumptions worked past

- Severity: the `vehicle_dna` path of `OrchestratorInboundRequest` is not used by `wired.composition.diagnose`
  (it sends `metadata`, `composition.py:241`), so its defects are reachable only by a direct call: `MEDIUM` per R4,
  even where the dropped value could change a verdict.
- A docstring or comment that contradicts the code is recorded as `LOW` (R4). I gave it the class of the contract it
  misstates (5) or of the dead field it documents (4), because P2 has no class for a comment.
- L1 is ruled on the float path the lead names (UI floats). The `bool` coercion into the same counters is an
  adjacent finding, recorded as its own defect.

## Signatures checked (read-only audit; no production edit)

- `OrchestratorInboundRequest._metadata_from_vehicle_dna(cls, data: Any) -> Any` (model_validator before);
  raises `ValueError` when both `metadata` and `vehicle_dna` are sent.
- `DTCLabPayload._validate_dtc_list(cls, v: list[str]) -> list[str]`; raises `ValueError` (ERR-CONTRACT-001).
- `SessionMetadata._known_horizon(cls, value: Any) -> str`; raises `ValueError` on an unknown era.
- Boundary cases tried: whole float, fractional float, `bool`, trailing newline, unknown string label,
  `confidence=NONE` decode.

## VERIFICATION GATE

Run from `C:/4DApp/repo`, `PY=C:/4DApp/.venv/Scripts/python.exe`, after the last probe edit:

- Step 1: `OK area T-AUD-778: 4 modules read, 12 defects (12 reproduced, 0 unreproduced)`, `exit=0`. Before the
  area file existed, the checker could only report `ERROR no area file` (`check_area.py:94-95`).
- Step 2 (red demo): `ERROR missing module labs/comlab/comlab/schemas/__init__.py`, `exit=1`.
- Step 3: `git status --porcelain` shows this row's untracked files (note, area file, `probes/T-AUD-778/`) and
  the parallel row T-AUD-779's untracked files (`progress_notes/T-AUD-779.md`, `areas/T-AUD-779.md`,
  `probes/T-AUD-779/`), which I left alone.
- Each probe run by hand: D1..D12 print `REPRO D<n> ...` and exit 0.
- Criterion 4: `git diff 00648c3c --stat` lists only T-AUD-775 paths, from the two commits a parallel lane made
  during this run (`b67ff07a`, `f361b40d`). No tracked file of this row changed, and
  `git diff --stat 00648c3c HEAD -- labs/comlab/comlab/schemas` is empty.

## CODE REVIEW

- `py -m ruff check audit/logic_20261213/probes/T-AUD-778/*.py`: `All checks passed!`. The first run found
  F401 (unused `re` in D12), which I fixed.
- `py -m ruff check --select S ...`: `All checks passed!`. The first run found S101 (an `assert` in D6), which I
  replaced with an explicit NOREPRO guard.
- `py -m pyright --pythonpath C:/4DApp/.venv/Scripts/python.exe ...`: `0 errors`. The first run had 10 errors
  because the probes passed wire strings and deliberately wrong values to typed constructors. D1..D6 (the only
  probes that build a model) now use
  `Model.model_validate({...})`, which runs the same validation on JSON-shaped input.
- The probes use stdlib and the app's packages only. They write no file and open no network. Each runs in about
  1-2 s. Exit 0 with `REPRO` while the defect shows; exit 1 with `NOREPRO` once it is fixed.
- No production file was edited (R7).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| read (task, charter, 4 modules, producers) | 2026-12-14T11:27:51Z | 2026-12-14T11:31:33Z | 3.7 | ABSENT (no context meter in this session) |
| probes, area file, verification | 2026-12-14T11:31:33Z | 2026-12-14T11:35:50Z | 4.3 | ABSENT |
| total | 2026-12-14T11:27:51Z | 2026-12-14T11:35:50Z | 8.0 | ABSENT |

Durations come from `date -u -d` differences: read 3m42s, implementation 4m17s, total 7m59s. That is under the
40-minute estimate and the 60-minute stop rule.
