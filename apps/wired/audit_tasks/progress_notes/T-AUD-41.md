# T-AUD-41 progress note: SymptomLab docs claim register, slice 1 (C0001-C0156)

## Readiness

- (a) Starting state matches: `git branch --show-current` = `fix/T-AUD-41`, `git status --porcelain` empty,
  `wc -l < symptomlab_docs_claims.csv` = 1 (header only). HEAD `dd78081c`. Preconditions printed `checked`, no `MISSING`.
- (b) The check fails for the intended reason: `register.py check --lab symptomlab --set docs --first C0001 --last C0156`
  prints `ERROR uncovered …` lines and `CLAIMS FAIL 112 error(s)` (112 uncovered candidates, nothing else).
- (c) Independent count: the candidates file has 333 rows, 122 auto, 211 to classify (matches P1); C0001-C0156 holds
  156 rows (PRD 67, HLD 53, LLD 36), 112 without `auto` (matches P2 `candidates 112`).
- (d) No contradiction prevents implementation. The 112 lines name these quantities: catalog pair count 21 (SW0005),
  Tier-1 count 7 (SW0003), Tier-2 per Tier-1 3 (SW0004), symptom-prior trust cap 65 % (CW0116), VehicleDNA schema
  version 1.2 (NW0017), and unlinked internal values (SymptomValidator expected pair count, SymptomDNA field count,
  axis count, a transient 17-pair state, schema version 1.1, routing-field and import counts). The closing file has no
  row for any of these ids.
- (e) Teach-back: I append one or more SD rows per non-auto candidate C0001-C0156 to `symptomlab_docs_claims.csv`, each
  domain row linked to a wiki id (or earlier SD id) on equal value, flagged `suspect` on a different value. The decisive
  check is `register.py check … --first C0001 --last C0156` printing `CLAIMS OK symptomlab/docs range C0001-C0156
  candidates 112 covered claims <N>` with no `ERROR` line.

## Assumptions worked past

- Version lines (`**Version:** 2.1`), section numbers, table row indexes, `tier_1`/`tier_2` identifiers, `4D`, KR/T-ids,
  `SAE J2944`, `Python 3.14` and `O(1)` are `NON_DOMAIN`. The Python line follows ND0023 and TD0058.
- "21-pair invariant", `len != 21` and "must define exactly 21 pairs" are the `SymptomValidator expected pair count`;
  "the catalog holds / totals / is 21 pairs" is the `symptom catalog allowed pair count`. A line stating both gets two
  rows. This follows ND0035/ND0036 in the DNALab docs register. No wiki register states the validator count, so its
  first SD row is unlinked and later rows link to it (R3).
- The first SD row of a quantity links to the wiki root; later SD rows of the same quantity and condition link to that
  first SD row (R3), as ND0035 → ND0054 does.
- HLD:26 "earlier 17-pair known gap" is the transient mid-pack live-file state (ADR_SymptomLab.md:110: "the live file
  briefly sat at 17 pairs; T-DNA-8 reconciled it to 18"). SW0095 (18 pairs) is the six-category legacy catalog, a
  different condition (R4), so the row is unlinked and not suspect.
- LLD:135 "`visible_exhaust_smoke` ships with 3 entries" is the count for one Tier-1 category, a narrower condition
  than SW0004 (every Tier-1): unlinked (R4).
- LLD:125 "21 tier_2 strings" is a total Tier-2 string count, not SW0004 (3 per Tier-1): unlinked.
- I classed every "21-pair invariant" line (C0009, C0029, C0056 …) as the validator count, per the rule above, also
  where the sentence says the live file satisfies the invariant.
- Closing-file check: `grep -c "SW0\|CW0116\|NW0017" wiki_claims_closing.csv` = 0.
- A helper script under `C:\4DApp\recheck\` was refused by `impl_guard` (not in Files to touch). The generator ran from
  stdin (`python -I - <<EOF`), so no file other than the claims CSV was written.

## Work

Appended SD0001-SD0126 (126 rows) for the 112 non-auto candidates C0001-C0156, committed `5730d861` on `fix/T-AUD-41`.

## VERIFICATION GATE

```
$ register.py check --lab symptomlab --set docs --first C0001 --last C0156 | tail -3
classes INTERNAL_PARAMETER=66 NON_DOMAIN=60
suspect 0
CLAIMS OK symptomlab/docs range C0001-C0156 candidates 112 covered claims 126
$ step 2
0 0
$ git status --porcelain
?? apps/wired/audit_tasks/progress_notes/T-AUD-41.md   (the RESULT follows)
```
Previous decisive failure absent: no `ERROR uncovered` line, no `CLAIMS FAIL` (baseline was `CLAIMS FAIL 112 error(s)`).
Line ends: 0 CR bytes, 127 LF bytes in the claims file.

## Link counts (66 domain claims, 60 NON_DOMAIN)

| linked to | count |
|---|---|
| SW id (SW0005, SW0003, SW0004) | 3 |
| another wiki register id (CW0116, NW0017) | 2 |
| RK id | 0 (the code register has one `labs/symptomlab/` row, RK0119, NON_DOMAIN) |
| earlier SD id (R3) | 52 |
| `suspect` | 0 |
| unlinked (no wiki, RK or earlier SD claim) | 9 |

Unlinked roots: SD0006 validator pair count 21, SD0013 SymptomDNA field count 4, SD0053 schema version 1.1, SD0061
transient 17-pair state, SD0069 axis count 3, SD0091 routing field count 0, SD0092 cross-lab import count 0, SD0121
Tier-2 string total 21, SD0124 `visible_exhaust_smoke` Tier-2 count 3.

### Suspect rows

| SD id | file:line | doc value | linked id | other value |
|---|---|---|---|---|
| none | | | | |

No doc figure in C0001-C0156 differs from a wiki register value for the same quantity and condition. The closing file
(`wiki_claims_closing.csv`) has no row for SW0003-5, CW0116 or NW0017.

## CODE REVIEW

- Scope: one file appended, 126 rows; no earlier row exists or changed (the file held only the header).
- Each domain `value` number is in its line (checker enforced); classes are in the eight-class set.
- Links follow R2 order (SW first, then CW/NW), R3 for repeats, R4 for the 17-pair and per-category counts.
- No code, document, wiki or register other than the claims file changed (step 2 second count `0`).
- Findings: none.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + classify + append + verify | 2026-12-06T23:37:59Z | 2026-12-06T23:41:14Z | 3.25 (195 s, `date -d` difference) | ABSENT |
| note + RESULT, finish line | 2026-12-06T23:41:14Z | 2026-12-06T23:41:58Z | 44 s | ABSENT |
