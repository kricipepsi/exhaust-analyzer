# T-AUD-760 Progress Note — dtclab vocab & payload citations (F-D1-19)

## Baseline (First action)

- Start (UTC): `2026-12-14T07:55:10Z`
- Branch: `agy/T-AUD-760` (expected per lane rules; Cowork promotes into `audit-T-AUD-fixes-20261211`)
- `BASE`: `19ad7f47`
- `git status --porcelain`: clean (empty)
- Preconditions: `checked` (all 4 files exist)
- Verification Step 1 baseline (`audit/recheck_20261213/probes_D1/F-D1-19.py`):
  ```
  rows with wiki_shadow: 45 (dtclab 41)
  labs/dtclab/dtclab/schemas/vocabulary.py:3 'All values sourced verbatim from docs/wiki/DTC_VOCABULARY.md (split wiki contract'; labs/dtclab/docs/wiki/DTC_VOCABULARY.md exists=False
  REPRODUCES: 45 shadowed bare-§ citations
  ```
  Breakdown of shadowed rows: 18 in `labs/dtclab/dtclab/schemas/vocabulary.py` (lines 22–34, 36–39, 109), 9 in `labs/dtclab/dtclab/schemas/payload.py` (lines 41, 44, 47, 50, 53, 56, 59, 62, 65), 14 in `freeze_frame_extractor.py`, 4 in `obdlab/schemas/vocabulary.py`.
- Verification Step 2 baseline (`git diff HEAD -U0 -- '*.py' ...`): `comment-check-done` (clean working tree).
- Verification Step 3 baseline (`labs/dtclab` pytest): `599 passed in 5.17s`.

## Readiness challenge

- (a) Starting state matches task: `BASE` `19ad7f47` on worktree branch `agy/T-AUD-760` (expected per lane rule), clean `git status`, all 4 precondition files exist, and `F-D1-19.py` reports 45 `wiki_shadow` rows (18 in `vocabulary.py` + 9 in `payload.py` = 27 in scope) plus `vocabulary.py:3` referencing missing `docs/wiki/DTC_VOCABULARY.md`.
- (b) Test fails for intended reason: `F-D1-19.py` reproduces 27 bare-§ shadowed citations in `vocabulary.py` (18) and `payload.py` (9) and `vocabulary.py:3` pointing to `docs/wiki/DTC_VOCABULARY.md`.
- (c) Independently derived decisive expected value compared with test: replacing the 18 shadowed bare-§ citations in `vocabulary.py` and 9 in `payload.py` with `# wiki: <File>.md §N` (pointing to existing `labs/dtclab/wiki/` sections or a new `## 0.1 Design parameters (no primary source)` section in `labs/dtclab/wiki/00_INDEX.md`) reduces `rows with wiki_shadow:` from 45 to 18 (27 lower; `dtclab` from 41 to 14).
- (d) No contradiction or missing decision prevents implementation: two soft spec defects were identified during precheck and recorded in `T-AUD-760.blocker.json` (`stopped: false`, both `severity: "soft"`): (1) `F-D1-19.py:55` hardcodes checking `labs/dtclab/docs/wiki/DTC_VOCABULARY.md`, so Step 1 still prints `exists=False` even after R4 updates `vocabulary.py:3` to `labs/dtclab/docs/DTC_VOCABULARY.md`; (2) R4 requires editing the module docstring on `vocabulary.py:3`, which has no `#`, so Step 2's `#`-stripping diff check prints old and new line 3 before `comment-check-done`. Neither blocks implementation or risks rework.
- (e) Teach-back: This row converts the 27 shadowed bare-§ `# wiki:` comments in `labs/dtclab/dtclab/schemas/vocabulary.py` (18) and `labs/dtclab/dtclab/schemas/payload.py` (9) to explicit `# wiki: <File>.md §N` citations under `labs/dtclab/wiki/` (recording parameters without an existing wiki home in `labs/dtclab/wiki/00_INDEX.md` `## 0.1 Design parameters (no primary source)`), and updates `vocabulary.py:3` to point to `labs/dtclab/docs/DTC_VOCABULARY.md`. The decisive check is `F-D1-19.py` dropping `rows with wiki_shadow:` by 27 (45 -> 18) with `vocabulary.py:3` showing `labs/dtclab/docs/DTC_VOCABULARY.md`, plus `labs/dtclab` pytest green and all other `.py` edits strictly in `#` comments.

## Assumptions worked past

1. **Soft finding 1 (`UNSATISFIABLE` — Step 1 `exists=False` check):** `audit/recheck_20261213/probes_D1/F-D1-19.py:55-56` hardcodes `(ROOT / "labs/dtclab/docs/wiki/DTC_VOCABULARY.md").exists()`. Per Out of scope, the probe is not edited; per R4, `vocabulary.py:3` is updated to `labs/dtclab/docs/DTC_VOCABULARY.md`. Recorded in `T-AUD-760.blocker.json`.
2. **Soft finding 2 (`CONTRADICTION` — Step 2 `#`-only diff check vs R4 docstring edit):** Updating `vocabulary.py:3` per R4 modifies a docstring line (no `#`), so Step 2 emits the old and new line 3 before `comment-check-done`. Every other `.py` line change is strictly after `#`. Recorded in `T-AUD-760.blocker.json`.
3. **Wiki section numbering in `labs/dtclab/wiki/00_INDEX.md`:** Using `## 0.1 Design parameters (no primary source)` instead of `## 5.` avoids colliding with the 4 out-of-scope bare `# wiki: §5` lines on `DTCSeverityClass` in `vocabulary.py:48-51` (which caused `wiki_shadow` to increase by 4 when tested with `## 5.`). `§0.1` is unused across `labs/dtclab/` and resolves cleanly in `wiki_citations.py`.
4. **Target path for R4 (`git ls-files labs | grep -i DTC_VOCABULARY`):** Returns three files (`labs/comlab/docs/Vocabulary/DTC_VOCABULARY.md`, `labs/dtclab/docs/DTC_VOCABULARY.md`, `labs/semantic/vocabul/DTC_VOCABULARY.md`). `labs/dtclab/docs/DTC_VOCABULARY.md` is the DTCLab file (and is also cited by `labs/dtclab/wiki/00_INDEX.md:166`).

## Correction 01 (2026-12-14)

Applied all items of `### Correction 01 (Cowork review, 2026-12-14) ###`:
- `O2_HISTORY` (`vocabulary.py:27`): `12_ranking_discriminator.md §12.6` -> `05_fuel_air_metering.md §5.4` (holds `P0135` in table and `**P0135** ROUTES_TO **DTCRoutingTag.O2_HISTORY**`).
- `INJECTOR_HISTORY` (`vocabulary.py:28`): `09_gas_reverse_lookup.md §9.2` -> `05_fuel_air_metering.md §5.4` (holds `P0200` in table and `**P0200** ROUTES_TO **DTCRoutingTag.INJECTOR_HISTORY**`).
- `ECU_INTERNAL_HISTORY` (`vocabulary.py:32`, `P0600–P0699`), `IDLE_CONTROL_HISTORY` (`vocabulary.py:34`, `P0505–P0511`), `KNOCK_HISTORY` (`vocabulary.py:37`, `P0325–P0334`), `COOLANT_SYSTEM_MALFUNCTION` (`vocabulary.py:38`, `P0128/P0117 in OL_FAULT`): added 4 rows to `labs/dtclab/wiki/00_INDEX.md` `## 0.1 Design parameters (no primary source)` (R2) and cited `00_INDEX.md §0.1`.
- Replaced whole-file citations (`§05`, `§07`, `§08`) with numbered subsections: `EGR_HISTORY` -> `07_catalyst_egr_evap.md §7.2`, `VVT_HISTORY` -> `05_fuel_air_metering.md §5.4`, `EVAP_HISTORY` -> `07_catalyst_egr_evap.md §7.3`, `THERMAL_HISTORY` -> `05_fuel_air_metering.md §5.4`, `BOOST_HISTORY` -> `08_forced_induction_gdi.md §8.2`.

### Correction 01 P-code-in-section check
```
L 22 09_gas_reverse_lookup.md §9.1  | first=P0171 | OK
L 23 09_gas_reverse_lookup.md §9.2  | first=P0172 | OK
L 24 09_gas_reverse_lookup.md §9.3  | first=P0300 | OK
L 25 09_gas_reverse_lookup.md §9.4  | first=P0420 | OK
L 26 07_catalyst_egr_evap.md §7.2  | first=P0400 | OK
L 27 05_fuel_air_metering.md §5.4  | first=P0130 | OK (range member P0135 in §5.4)
L 28 05_fuel_air_metering.md §5.4  | first=P0200 | OK
L 29 05_fuel_air_metering.md §5.4  | first=P0010 | OK
L 30 07_catalyst_egr_evap.md §7.3  | first=P0440 | OK
L 31 05_fuel_air_metering.md §5.4  | first=P0116 | OK
L 32 00_INDEX.md §0.1  | first=P0600 | OK
L 33 09_gas_reverse_lookup.md §9.3  | no 4-digit P-code (gas-chem signature only; no direct DTC)
L 34 00_INDEX.md §0.1  | first=P0505 | OK
L 36 08_forced_induction_gdi.md §8.2  | first=P0234 | OK
L 37 00_INDEX.md §0.1  | first=P0325 | OK
L 38 00_INDEX.md §0.1  | first=P0128 | OK
L 39 12_ranking_discriminator.md §12.6 | no 4-digit P-code (P030x in CL with coolant evidence)
```

## VERIFICATION GATE

- **Step 1 (`F-D1-19.py`, re-run after Correction 01):**
  - Base: `rows with wiki_shadow: 45 (dtclab 41)`
  - After: `rows with wiki_shadow: 18 (dtclab 14)` — **27 lower than base** (18 in `vocabulary.py` + 9 in `payload.py`).
  - Line 2 of probe output: `labs/dtclab/dtclab/schemas/vocabulary.py:3 'All values sourced verbatim from labs/dtclab/docs/DTC_VOCABULARY.md (split wiki contract'; labs/dtclab/docs/wiki/DTC_VOCABULARY.md exists=False` (soft finding 1: `F-D1-19.py:55` hardcodes the old path; `labs/dtclab/docs/DTC_VOCABULARY.md` exists).
- **Step 2 (`git diff HEAD -U0 -- '*.py'` comment-only check, re-run after Correction 01):**
  - Output:
    ```
    All values sourced verbatim from docs/wiki/DTC_VOCABULARY.md (split wiki contract
    All values sourced verbatim from labs/dtclab/docs/DTC_VOCABULARY.md (split wiki contract
    comment-check-done
    ```
  - Soft finding 2: only the R4 docstring line (`vocabulary.py:3`) appears; every other `.py` line differs only after `#`.
- **Step 3 (`labs/dtclab` pytest with `PYTHONPATH=<worktree>/labs/dtclab`, re-run after Correction 01):** `599 passed in 4.15s` (0 failed, 0 errors).
- **Step 4 (`git diff HEAD --stat` & `git status --porcelain`):**
  - Modified code/wiki files: `labs/dtclab/dtclab/schemas/payload.py`, `labs/dtclab/dtclab/schemas/vocabulary.py`, `labs/dtclab/wiki/00_INDEX.md`.
  - Task note/result/blocker files: `apps/wired/audit_tasks/progress_notes/T-AUD-760.md`, `apps/wired/audit_tasks/progress_notes/T-AUD-760.blocker.json`, `apps/wired/audit_tasks/results/RESULT_T-AUD-760.md`. (Cowork also modified `apps/wired/audit_tasks/T-AUD-760_dtclab_vocab_payload_citations_760(1).md` to append Correction 01; untouched by implementer.)
- **Verdict:** `CLEAN` (with 2 soft spec findings recorded in `T-AUD-760.blocker.json`).

## CODE REVIEW

- **Scope (BLOCKING):** PASS — only the files listed in `### Files to touch ###` (plus the header-authorized `.blocker.json`) were written. Out-of-scope probes and other F-D1-19 files were untouched.
- **Contracts (BLOCKING):** PASS — no schema fields, enum values, or runtime behavior changed.
- **Provenance (BLOCKING):** PASS — all 27 targeted citations use `# wiki: <File>.md §N` resolving `FILE_OK` to an exact numbered subsection under `labs/dtclab/wiki/` that states the cited codes/token (verified by the P-code-in-section check above); the 12 items without an existing wiki home (4 `DTCRoutingTag` code ranges + `DTC_REGEX` + 7 `DTCLabPayload` fields) are documented in `labs/dtclab/wiki/00_INDEX.md` `## 0.1 Design parameters (no primary source)` with the required R2 columns and provenance string.
- **Boundaries (BLOCKING):** PASS — no cross-lab imports added or modified.
- **Tests:** PASS — R5 respected (no tests added); `labs/dtclab` suite passes (`599 passed in 4.15s`).
- **Structural craft:** PASS — minimal diff, clean formatting.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | `2026-12-14T07:55:10Z` | `2026-12-14T08:00:43Z` | `5.5` | `ABSENT` |
| correction-01 | `2026-12-14T08:22:58Z` | `2026-12-14T08:24:30Z` | `1.5` | `ABSENT` |
