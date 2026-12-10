# T-AUD-363 progress note

## Baseline (First action, 2026-12-10T00:53:08Z)
- `git status --porcelain`: empty. Branch `audit-T-AUD-363`. BASE = `4f6803dc` (full `4f6803dc47d4260c1f90a834389c98b7e53e0a24`).
- Line 111 (P2) holds P0: `±0–5 % within authority; ±5–15 % compensating; ±15–25 % typical rule threshold; >±25 %`.
- Claims print P1: `CW0086,±0–5`, `CW0087,±5–15`, `CW0088,±15–25`, `CW0089,>±25`.
- Preconditions: `checked`, no `MISSING` line.
- Verification step 2 baseline: `CLAIMS OK group=comlab candidates 753 covered claims 807`; `group=gaslab 188/191`;
  `group=rest 406/447`; `group=vinlab 122/122`.
- Verification step 3 baseline: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status
  CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 266`.
- Line endings: wiki, `comlab_wiki_claims.csv`, `comlab_wiki_candidates.csv`, `crosscheck_comlab.csv` are LF (`file`
  reports no CRLF).

## Readiness
- (a) Starting state matches the task: clean tree, branch `audit-T-AUD-363`, P0 on line 111, P1 in the claims (commands above).
- (b) No test is added (register-only row). The intended "failure" is step 1 printing P0 rather than the R1 line; it does.
- (c) Expected step 1 output is the R1 line verbatim; the dry run must show exactly one CHANGED line (111) because only line 111 changes; register values per R3.
- (d) No contradiction: every write is in `### Files to touch ###`; R1-R4 fix every value.
- (e) Teach-back: replace wiki line 111 with the R1 trim-band text, re-key the comlab wiki register, set CW0086-CW0088 and the eight CW0086 crosscheck rows per R3, rebuild facts. The decisive checks are step 1 printing the R1 line, four `CLAIMS OK`, `OK facts`, and a clean tree.

## Assumptions worked past
- none. R2 dry run printed exactly one CHANGED line (C0154, 111->111) and `gone 0`, so the R4 hand-back did not apply.

## Work log
1. R1: replaced line 111 by byte replacement (old line asserted unique); commit `269e13b9`.
2. R2 dry run: `CHANGED C0154 wiki/02_lab_input_contract.md:111->111 ...`; `RESYNC comlab-wiki base=4f6803dc moved 0
   changed 1 gone 0 claims re-keyed 4 (dry run)`. `--apply` printed the same with no `(dry run)`. Only
   `comlab_wiki_candidates.csv` C0154 changed (hash `55d75b94ac` -> `32e76ba65a`, text); claims keep line 111.
3. R3: `csv.DictReader`/`DictWriter(lineterminator='\n')`: claims 3 rows edited (CW0086-CW0088), crosscheck 8 rows
   (CW0086). `git diff -U0` shows only those rows.
4. `facts.py build`: `wrote FACTS.csv and FACT_MEMBERS.csv`; both files byte-identical to BASE (no git change). Status
   counts unchanged: CONFIRMED 120, DESIGN_PARAMETER 508, OPEN 1193, PARTLY 266.
5. Register commit `b8d87a61`.

## VERIFICATION GATE
- step 1: prints the R1 line exactly.
- step 2: `CLAIMS OK group=comlab candidates 753 covered claims 807`; `gaslab 188/191`; `rest 406/447`; `vinlab 122/122`.
- step 3: `OK facts: 2087 facts, 3803 claims; domain code claims 924 each in one fact; status CONFIRMED 120,
  DESIGN_PARAMETER 508, OPEN 1193, PARTLY 266`.
- step 4: run after commit 3 (recorded in the RESULT).
- `git diff 4f6803dc -- labs/comlab/wiki`: one `-` and one `+` line (line 111).
- Previous decisive failure absent: step 1 no longer prints P0.

## CODE REVIEW
- No code changed. Diff vs BASE: 4 files, 13+/13-: wiki line 111, candidate C0154, claims CW0086-CW0088, crosscheck
  CK0268/0270/0321-0326. Verdict MATCH kept on all eight; CW0089 unchanged; `line` column untouched (T-AUD-362).
- No out-of-scope file in the diff. CSV line endings stay LF.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
implement + verify | 2026-12-10T00:53:08Z | 2026-12-10T00:54:13Z | 1 (from `date -u`) | ABSENT
