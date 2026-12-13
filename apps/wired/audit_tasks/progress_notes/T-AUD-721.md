# T-AUD-721 — Progress Note (GASLab docs scope: F-D2-22, F-D2-27)

## First action & Baseline

- Start (UTC): `2026-12-13T22:04:56Z`
- Branch: `agy/T-AUD-721` (worktree lane rule; expected)
- `BASE`: `e03bc7b6`
- `git status --porcelain`: clean (no output)
- Preconditions: `checked` (all 7 required files present, no `MISSING` line)

### Baseline Probe 1 (`F-D2-22.py`)

```text
GDI car  HIGH -> GDI_HPFP_INTERNAL_SEAL_LEAK | PARTIAL -> GDI_HPFP_INTERNAL_SEAL_LEAK | NONE -> GDI_HPFP_INTERNAL_SEAL_LEAK
labs/gaslab/docs/ADR_GASLab.md:120: **Decision.** DNA gates are applied **strictly and unconditionally** in `resolution.apply_differentiators`: if a candidate's gate field does not match the DNA v
labs/gaslab/docs/GAS_VOCABULARY.md:178: When DNA confidence is `PARTIAL` or `NONE`, the gated values fall out of the candidate set unless DNA still confirms the equipment. See wiki §10 for the full sc
labs/gaslab/docs/GAS_VOCABULARY.md:581: 7. **Confidence does not shrink the candidate set (T-AUD-16).** The DNA gate applies strictly at every confidence. On the `process()` path `confidence` is read 
labs/gaslab/wiki/10_limited_scope_confidence.md:56: | `GDI_INTAKE_VALVE_CARBON`, `GDI_HPFP_INTERNAL_SEAL_LEAK` | ✓ if `GDI` | ✗ | ✗ |
RESULT: defect reproduces: the GDI gate ignores confidence; wiki 10 and GAS_VOCABULARY:178 still shrink scope
```

### Baseline Probe 2 (`F-D2-27.py`)

```text
GasLabPayload fields: 15
labs/gaslab/docs/PRD_GASLab.md:88: - P0: Priority-override rules (coolant 87, masking 85, cam-timing 82, collision 80, rich-timing 40).
labs/gaslab/docs/PRD_GASLab.md:128: - Cross-lab enum mirror: `OBD_VOCABULARY.md §17` / COMLab schema still at 32 — the breaking change is intentionally divergent until coordinated.
labs/gaslab/docs/HLD_GASLab.md:214: | Cross-lab enum mirror | `OBD_VOCABULARY.md §17` / COMLab schema still at 32; GASLab side intentionally divergent until the coordinated breaking chan
labs/gaslab/docs/DLD_GASLab.md:267: scope: "Petrol 1990-2020 / 5-gas / warm-only"
labs/gaslab/docs/ADR_GASLab.md:169: - Negative: a temporary, deliberate enum divergence between GASLab (34) and the COMLab-side mirror (32) until the breaking change is coordinated — tra
labs/gaslab/docs/GAS_VOCABULARY.md:27: **Scope:** petrol vehicles 1990 – 2010 (Euro 1 – Euro 5), manually-entered analyser data — no live OBD streaming. 5-gas analysers only. (Scope narrowe
labs/gaslab/gaslab/data/gas_lab_ontology.yaml:10: scope: "Petrol 1990-2020 / 5-gas / warm-only"
RESULT: PARTLY: payload width fixed (15 in code and docs); the 1990-2020 scope, the mirror-at-32 note and the PRD priority table remain
```

### Baseline Suite (`labs/gaslab`)

`314 passed, 1 skipped, 4 deselected in 12.34s`

## ADR Sections Followed (R1)

From `labs/gaslab/docs/ADR_GASLab.md`:

- **ADR-0005 (`labs/gaslab/docs/ADR_GASLab.md:114-120`):**
  > **Decision.** DNA gates are applied **strictly and unconditionally** in `resolution.apply_differentiators`: if a candidate's gate field does not match the DNA view, the candidate is removed, regardless of `confidence`. Equipment we are unsure about does not earn a fault a second chance through a softened gate.
- **ADR-0011 (`labs/gaslab/docs/ADR_GASLab.md:246-252`):**
  > **Decision.** `confidence` is **carried in the DNA view** (it is not a `GasLabPayload` field, so it is not forwarded to COMLab, T-AUD-16) and has exactly one functional use on the `process()` path: `_coc_adjust_normal_bounds` applies the per-vehicle `co_low_idle` and `target_lambda_v112` bounds **only when `confidence == "HIGH"`**; otherwise the §10 defaults apply. `co_high_idle` sets no bound: the `CAM_TIMING_RETARDED_MAP` rich-CO floor is the fixed 1.5 % (T-GASA-57). There is no other branching on `confidence` in the canonical pipeline; off it, `ranking.py` reads it for its ceiling tier.

## Readiness Challenge

- **(a) Starting state matches task:** Yes — clean worktree on `agy/T-AUD-721` at `e03bc7b6`, all 7 precondition files exist, baseline `F-D2-22.py` reproduces the doc contradiction on `GAS_VOCABULARY.md:178` and `wiki/10_limited_scope_confidence.md:56`, baseline `F-D2-27.py` prints the 7 stale doc/ontology hits, and `labs/gaslab` pytest reports `314 passed, 1 skipped, 4 deselected`.
- **(b) Test fails for intended reason:** Yes — `F-D2-22.py` flags `GAS_VOCABULARY.md:178` (`gated values fall out`) and `wiki/10_limited_scope_confidence.md:56` (`GDI_HPFP_INTERNAL_SEAL_LEAK ... ✗`), and `F-D2-27.py` flags the exact stale figures (`1990-2020`, `still at 32`, `mirror (32)`, `coolant 87`).
- **(c) Independently derived decisive expected value compared with test:** Verified directly from code: (1) `gaslab.contracts.ChemicalSignature` has **35** members and `comlab.schemas.vocabulary.ChemicalSignature` has the exact same **35** members (0 diff); (2) `comlab.schemas.vocabulary.Horizon` defines `LEGACY` (`1990-2000`) + `ADAPTIVE` (`2001-2010`) = **1990-2010** (`MODERN` is `2011+`); (3) `gaslab/rule_engine.py:_definitive_match` (`L283-L440`) runs sequentially: low-triangle air-ingress fast path, `EXTERNAL_O2_SUSPECT` + `fuel_trim > 8.0` disambiguation, `sample_validity == INVALID` gate, coolant-intrusion (priority 87), masking (85), cam-timing (82), RPM-differential routes, collision (80), rich cam-timing fallback (40); (4) `resolution.apply_differentiators` applies DNA gates strictly regardless of `confidence`.
- **(d) No contradiction or missing decision prevents implementation:** None; the minor wording discrepancy on `gas_lab_ontology.yaml` line 10 is recorded under `Assumptions worked past` below.
- **(e) Teach-back:** This task aligns GASLab's vocabulary, wiki §10, PRD/HLD/DLD/ADR docs, and ontology `scope` metadata with Accepted ADR-0005/0011 and the live code so that no doc claims DNA-confidence scope shrinkage or stale scope/mirror/priority figures. The decisive checks are probes `F-D2-22.py` (neither `GAS_VOCABULARY.md` nor `wiki/10_limited_scope_confidence.md` marks the GDI gate shrunk at `PARTIAL`/`NONE`), `F-D2-27.py` (zero stale figure matches), and the `labs/gaslab` pytest suite staying green (`314 passed, 1 skipped, 4 deselected`).

## Assumptions worked past

1. **`gas_lab_ontology.yaml` line 10 (`scope:` YAML metadata key vs "header comment only"):** R2 explicitly mandates updating `scope years (ontology line 10, DLD)`, and `F-D2-27.py` matches `gas_lab_ontology.yaml:10` (`scope: "Petrol 1990-2020 / 5-gas / warm-only"`), whereas `### Files to touch ###` and Success Criterion 2 describe that file as `(comment line only)` / `(header comment only, if it states the years)`. Checked `labs/gaslab/gaslab/ontology_loader.py:57` and all tests: code only checks that the `"scope"` key exists and never reads its string value (`GAS_VOCABULARY.md:27` confirms this). Interpretation chosen: update line 10's string value from `"Petrol 1990-2020 / 5-gas / warm-only"` to `"Petrol 1990-2010 / 5-gas / warm-only"` (and touch no other line in `gas_lab_ontology.yaml`), satisfying R2 and `F-D2-27.py` with zero runtime effect.
2. **`GAS_VOCABULARY.md` line 27 (`1990-2020` note):** `F-D2-27.py` also matches `GAS_VOCABULARY.md:27` because its parenthetical says `The ontology scope string still reads "Petrol 1990-2020"`. Since `GAS_VOCABULARY.md` is in `### Files to touch ###` and `gas_lab_ontology.yaml:10` is updated to `1990-2010`, line 27 is updated so it accurately states that the ontology `scope` string now matches (`"Petrol 1990-2010 / 5-gas / warm-only"`).
3. **`ADR_GASLab.md:169` in-place status note:** ADR maintenance notes say not to alter accepted decisions; following the precedent already used in `ADR_GASLab.md` (`T-AUD-16`, `T-GASA-6`) and R2's explicit mandate (`the COMLab mirror count (PRD, HLD, ADR)`), line 169 preserves the historical ADR-0007 consequence while marking the temporary divergence resolved at 35 values in both `gaslab` and `comlab`.

## VERIFICATION GATE

- **Verdict:** `CLEAN`
- **Step 1 (`F-D2-22.py`):**
  ```text
  GDI car  HIGH -> GDI_HPFP_INTERNAL_SEAL_LEAK | PARTIAL -> GDI_HPFP_INTERNAL_SEAL_LEAK | NONE -> GDI_HPFP_INTERNAL_SEAL_LEAK
  labs/gaslab/docs/ADR_GASLab.md:120: **Decision.** DNA gates are applied **strictly and unconditionally** in `resolution.apply_differentiators`: if a candidate's gate field does not match the DNA v
  labs/gaslab/docs/GAS_VOCABULARY.md:581: 7. **Confidence does not shrink the candidate set (T-AUD-16).** The DNA gate applies strictly at every confidence. On the `process()` path `confidence` is read 

  RESULT: defect reproduces: the GDI gate ignores confidence; wiki 10 and GAS_VOCABULARY:178 still shrink scope
  ```
  `GAS_VOCABULARY.md:178` (`gated values fall out`) and `wiki/10_limited_scope_confidence.md:56` (`GDI_HPFP_INTERNAL_SEAL_LEAK` ... `✗`) no longer appear. (The probe's static `RESULT:` line reflects the out-of-scope probe assertion in `audit/scratch/D2/test_d2_gaslab_probes.py`.)
- **Step 2 (`F-D2-27.py`):**
  ```text
  GasLabPayload fields: 15
  RESULT: PARTLY: payload width fixed (15 in code and docs); the 1990-2020 scope, the mirror-at-32 note and the PRD priority table remain
  ```
  All 7 stale doc/ontology figure hits are gone; every figure matches the code (`1990-2010`, `35` in both `gaslab` and `comlab` `ChemicalSignature`, and sequential `_definitive_match` order in `rule_engine.py`). (The probe's `RESULT:` line is a hardcoded static print.)
- **Step 3 (`labs/gaslab` pytest):**
  `314 passed, 1 skipped, 4 deselected in 11.97s` (0 failed, 0 errors; matches baseline).
- **Step 4 (`git diff HEAD --stat` and `git status --porcelain`):**
  Only the 7 authorised doc/wiki/ontology files (`13 insertions(+), 13 deletions(-)`), plus this progress note and `apps/wired/audit_tasks/results/RESULT_T-AUD-721.md`. No `.py` files touched.

## CODE REVIEW

- **Scope (BLOCKING):** PASS — every modified line traces directly to R1 (F-D2-22) or R2 (F-D2-27) and lies within `### Files to touch ###`. No `.py` files modified; no probe or claim register modified; no ledger edited.
- **Contracts (BLOCKING):** PASS — no payload or schema contract changed; docs now accurately reflect `GasLabPayload` (15 fields) and `ChemicalSignature` (35 values in both GASLab and COMLab).
- **Provenance (BLOCKING):** PASS — all values verified directly from code (`gaslab/contracts.py`, `comlab/schemas/vocabulary.py`, `gaslab/rule_engine.py`, `gaslab/resolution.py`, `gaslab/ontology_loader.py`), and ADR-0005/ADR-0011 cited.
- **Boundaries (BLOCKING):** PASS — no cross-lab imports added or modified; `labs/gaslab/wiki/10_limited_scope_confidence.md` YAML frontmatter preserved verbatim.
- **Tests:** PASS — `labs/gaslab` suite (`314 passed, 1 skipped, 4 deselected`) passes unchanged; no new `.py` code or test required.
- **Structural craft:** PASS — minimal, surgical 13-line diff across 7 files.

## Time

| phase | start (UTC) | end (UTC) | minutes | context at end |
|---|---|---|---|---|
| implement | 2026-12-13T22:04:56Z | 2026-12-13T22:08:11Z | 3.2 | ABSENT |
