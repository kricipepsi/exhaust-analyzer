# T-AUD-158 progress note: SymptomLab docs claim register, slice 2 (C0157-C0333)

## Readiness

- (a) Starting state matches: `git branch --show-current` = `fix/T-AUD-158`, `git status --porcelain` empty,
  `wc -l < symptomlab_docs_claims.csv` = 127 (header + SD0001-SD0126 of slice 1, T-AUD-41). HEAD `91af4308`.
  Preconditions printed `checked`, no `MISSING`.
- (b) The check fails for the intended reason: `register.py check --lab symptomlab --set docs --first C0157 --last C0333`
  prints `ERROR uncovered …` lines and `CLAIMS FAIL 99 error(s)`; `grep -c uncovered` = 99 (nothing else).
- (c) Independent count: C0157-C0333 holds 177 candidates, 78 `auto`, 99 to classify (DLD 30, BDD 18, ADR 31,
  SYMPTOM_VOCABULARY 20), which matches P2 `candidates 99`.
- (d) No contradiction prevents implementation. The 99 lines name: catalog pair count 21 (SD0014 → SW0005), Tier-1 count
  7 (SD0015), Tier-2 per Tier-1 3 (SD0016), validator count 21 (SD0006), SymptomDNA field count 4 (SD0013), trust cap
  65 % (SD0007), schema version 1.1/1.2 (SD0053/SD0054), transient 17 pairs (SD0061), the legacy 18-pair catalog
  (SW0095), and new unlinked values (ADR-0003 validator count 18, legacy 6 × 3, StrEnum count 3, misleading-report
  rate 35 %). The closing file has no row for any SymptomLab id (`grep -ciE "trust|symptom|SW0|SD0"` hits no relevant row).
  The code register has one SymptomLab row (RK0119), NON_DOMAIN: no RK link.
- (e) Teach-back: I append SD0127 onward, one or more rows per non-auto candidate C0157-C0333, below the slice-1 rows of
  `symptomlab_docs_claims.csv`, each domain row linked to a wiki id or an earlier SD id on equal value, flagged on a
  different value. The decisive check is `register.py check … --first C0157 --last C0333` printing `CLAIMS OK
  symptomlab/docs range C0157-C0333 candidates 99 covered claims <N>` with no `ERROR` line.

## Assumptions worked past

- Same conventions as slice 1 (T-AUD-41 note): version lines, section and step numbers, table row indexes,
  `tier_1`/`tier_2` identifiers, ADR ids, T-ids, `SAE J2944`, `MW-00x` rule ids, `graph/v1_baseline` are `NON_DOMAIN`.
  "21-pair invariant", `len != 21`, "must define / enforce exactly 21" are the `SymptomValidator expected pair count`;
  "the catalog is / holds / loads 21 pairs" is the `symptom catalog allowed pair count`.
- Numbers written as words ("the seven valid tier_1 values", "a seventh tier_1", "three tier_2 sub-filters", "six
  categories … to seven", "Two tier_1 categories") get no row. No register in `labaudit/` or the GASLab register holds a
  word-number value (`grep -iE ",(one|two|…|seventh),"` = 0 hits), and the checker matches digits only. A line whose only
  digits are non-domain (BDD:51, ADR:252, ADR:253) is `NON_DOMAIN`.
- ADR-0003's "enforce exactly 18 … at construction" (ADR:16, 90, 102, 255, 268) is a new root: `SymptomValidator expected
  pair count` 18 under `ADR-0003 (superseded by ADR-0008)`. It is not suspect against SD0006 (21, live): a different
  condition (R4). Statements of the legacy catalog size ("18-key set", "reconciled it to 18", "legacy 18-pair catalog",
  "now 18/18", "beyond 18", "Keep 18", "six categories (18 pairs)") link to SW0095 (legacy catalog, 6 categories).
- ADR:103 and ADR:268 "6 × 3" are new roots: legacy Tier-1 category count 6 and legacy Tier-2 per Tier-1 3. SW0095 holds
  the 6 only inside its condition text, not as a claim.
- ADR:110 "17 pairs" is SD0061 (transient mid-pack live file, before T-DNA-8).
- DLD:52 "3 StrEnums" is a new root (models.py StrEnum count), not SD0069 (axis count): a different quantity (R4).
- ADR:32 "misleading-report rate near 35%" has no wiki claim: NW0047 (RMI accuracy ≈ 50 %) and NW0048 (NTF 30–70 %)
  are other quantities. Unlinked, class TYPICAL_RANGE.
- A wording conflict outside the numbers, not a `suspect` (values equal): ADR:192 says the 21-pair invariant "is enforced
  by `SymptomValidator.validate()` / `resolve()`", while DLD:98 says `validate()` does **not** check it (construction does).

## Work

Appended SD0127-SD0241 (115 rows: 70 domain, 45 `NON_DOMAIN`) for the 99 non-auto candidates C0157-C0333, below the
slice-1 rows SD0001-SD0126 (unchanged), committed `f0da5225` on `fix/T-AUD-158`. The rows were generated from stdin
(`python -I - <<EOF`); no other file was written. A first generation linked repeats of existing SD roots to the first
slice-2 row instead of the root; I restored the file with `git restore` before commit and regenerated it.

## VERIFICATION GATE

Step 1 (`register.py check --lab symptomlab --set docs --first C0157 --last C0333 | tail -3`):
```
classes INTERNAL_PARAMETER=135 NON_DOMAIN=105 TYPICAL_RANGE=1
suspect 0
CLAIMS OK symptomlab/docs range C0157-C0333 candidates 99 covered claims 241
```
No `ERROR` line. Before the edit the same command printed `CLAIMS FAIL 99 error(s)` (99 `uncovered`); that failure is gone.
The full-range check (no `--first/--last`) also prints `CLAIMS OK symptomlab/docs candidates 211 covered claims 241`.

Step 2: `0 0` (no claim after C0333; `git diff --name-only fix/T-AUD-37 -- …candidates.csv labs/symptomlab/docs | wc -l` = 0).
`git status --porcelain` after the commit lists only this note (and the RESULT once written).

## Link counts (slice 2: 70 domain claims, 45 NON_DOMAIN)

| link | direct `same_as` | by root (chain followed) |
|---|---|---|
| SW id (SymptomLab wiki) | 1 (SD0190 → SW0095) | 32 (SW0005 14, SW0095 8, SW0003 5, SW0004 5) |
| other wiki register id | 0 | 5 (CW0116 3, NW0017 2) |
| RK id (code register) | 0 | 0 |
| earlier SD id | 64 | 28 end at an unlinked SD root (SD0006 17, SD0177 4, SD0053 2, SD0013 2, SD0061 1, SD0188 1, SD0189 1) |
| flagged `suspect` | 0 | 0 |
| unlinked root (no `same_as`, no `suspect`) | 5 | SD0131 (StrEnum count 3), SD0177 (ADR-0003 validator count 18), SD0181 (misleading-report rate ~35 %), SD0188 (legacy Tier-1 count 6), SD0189 (legacy Tier-2 per Tier-1 3) |

Command: a `python -I -c` one-liner over `symptomlab_docs_claims.csv`, rows `claim_id >= SD0127`, following `same_as`
within the file to its root.

### Suspect rows

None. Every docs figure in C0157-C0333 equals its wiki or earlier-SD counterpart under the same condition. The 18-pair
figures are the superseded ADR-0003 / legacy six-category state, a different condition from the live 21 (R4).

## CODE REVIEW

- Scope: one file appended, 115 rows; SD0001-SD0126 unchanged (`git diff` showed 115 insertions, 0 deletions).
- Claim ids continue from SD0126 in candidates order; each domain `value` number is in its line (checker enforced).
- Links follow R2/R3: repeats of a slice-1 quantity link to its SD root; the legacy 18-pair catalog links to SW0095
  and later repeats to SD0190; new quantities have an unlinked first row.
- No document, wiki, register or code value changed (step 2 second count `0`).
- Findings: none against the numbers. One wording conflict noted under Assumptions (ADR:192 vs DLD:98).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + classify + append + verify + commit | 2026-12-06T23:42:59Z | 2026-12-06T23:46:34Z | 3.58 (215 s, `date -d` difference) | ABSENT |
| note, RESULT, finish line | 2026-12-06T23:46:34Z | 2026-12-06T23:46:53Z (RESULT written after) | 0.32 (19 s) | ABSENT |

Total to 23:46:53Z: 234 s, well inside the 20 min estimate and the 35 min stop rule.
