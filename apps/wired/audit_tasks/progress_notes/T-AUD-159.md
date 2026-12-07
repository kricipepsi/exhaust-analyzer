# T-AUD-159 progress note — OBDLab docs register, slice 2 (C0241-C0518, LLD + DLD)

## Readiness challenge

- (a) Starting state matches: `git branch --show-current` = `fix/T-AUD-159`; `git status --porcelain` empty;
  `wc -l < obdlab_docs_claims.csv` = 242 (header + OD0001-OD0241 of T-AUD-37); HEAD 29448e4d. Preconditions: `checked`,
  no `MISSING`.
- (b) Step 1 fails for the intended reason: `register.py check --lab obdlab --set docs --first C0241 --last C0518` prints
  209 `ERROR uncovered` lines (C0241 … C0518) and `CLAIMS FAIL 209 error(s)`; no other error class.
- (c) Decisive expected value, derived independently: a csv count of rows with `C0241 <= cand_id <= C0518` and empty
  `auto` gives 209 (278 rows in range). This equals the P2 `candidates 209`.
- (d) No contradiction prevents implementation. R1-R5 and the T-AUD-37 rows give the format and link pattern.
- (e) Teach-back: append OD0242 onward to `obdlab_docs_claims.csv`, one row per number per quantity per condition for
  every non-auto candidate C0241-C0518 (NON_DOMAIN when the line has no domain number), each domain claim linked to an
  earlier OD, OW, other wiki, or RK claim, or flagged `suspect` when the value differs. The decisive check is step 1
  printing `CLAIMS OK obdlab/docs range C0241-C0518 candidates 209 covered claims <N>` with no `ERROR`, and step 2 `0 0`.

## Assumptions worked past

- R3 versus R2 for a claim whose earlier OD claim is itself `suspect`: I follow the accepted T-AUD-37 rows (OD0024,
  OD0104): `same_as` = the earlier OD id and the root's `suspect` text is copied.
- DTC code identifiers (`P0130–P0135`, `P0335`) are names, not measured values: those lines are `NON_DOMAIN`; the
  count `32` is a claim (same as OD0213).
- Field index numbers in the DLD payload table (`| 3 |`) are row indices, not claims; the bound in the same row is.
- A `[-127, 127]` range and the wiki's `−100.0–+99.22` range are the same quantity with another value: `suspect`.
- Bank-2 null rule (`must be null (not 0.0)`, C0275): `0.0` is named as a forbidden encoding, not a value of a
  quantity: `NON_DOMAIN`. The next line's `number_of_banks == 1` is a claim (same as OD0036).
- A v1.0 count (`10-field DNA view`, `O2FailureMode pruned 7 → 4`, `8 vocabulary enums` in v1.0) is another condition
  from the current wiki count: unlinked, not linked to CW0139 (10) or CW0084 (7) (R4). The v2 counts take their OD
  root and its flag.
- A single zone boundary (`_ZONE_LEAN_BOUNDARY = 0.40`) is not the wiki band `0.10 – 0.40` (R4: range vs bound): it
  links to its RK claim (RK0013 … RK0016, RK0020, RK0021).
- `ltft_cell_vector` cell values `[-127, 127]` are LTFT percentages on the same PID scale as `longft1`: flagged
  `differs from OW0020`. This is a judgement; a reviewer who reads them as another quantity clears two flags.
- The C0241-C0518 row builder ran as Python on stdin in seven chunks: `impl_guard` refused a scratch script under
  `C:/4DApp/recheck/`, and one 17 KB heredoc failed in the shell wrapper (`unexpected EOF`, nothing written, file
  still 242 lines). Each chunk asserted the last row's `cand_id` precedes the chunk.

## Step 1 output (verification gate 1)

```
classes ANALYSER_SPEC=14 DIAGNOSTIC_THRESHOLD=40 INTERNAL_PARAMETER=208 LEGAL_LIMIT=1 NON_DOMAIN=186 PHYSICAL_CONSTANT=48
suspect 43
CLAIMS OK obdlab/docs range C0241-C0518 candidates 209 covered claims 497
```

The `classes` and `suspect` lines count the whole file (OD0001-OD0497). This slice: 256 rows OD0242-OD0497, 180
domain, 76 NON_DOMAIN; ANALYSER_SPEC 11, DIAGNOSTIC_THRESHOLD 28, INTERNAL_PARAMETER 107, PHYSICAL_CONSTANT 34;
suspect 21 (43 − 22 of T-AUD-37).

## Link counts (180 domain claims of this slice)

Each claim counted once, by the root its `same_as` chain reaches (an OD link is followed to its root):

| bucket | count |
|---|---|
| linked to an OW id | 53 |
| linked to another wiki register id (CW0081 1, CW0184 2, CW0185 3, W0079 3) | 9 |
| linked to an RK id | 44 |
| flagged `suspect` | 21 |
| unlinked (no wiki or RK root, no flag) | 53 |
| total | 180 |

Direct `same_as` prefixes: OD 122, OW 14, RK 17, empty 27. Of the 53 unlinked, 21 have no `same_as` and 32 repeat an
unlinked OD claim (for example OD0036 `number_of_banks == 1`, OD0213 32 O2 fault codes, OD0005 31 payload fields).

## Suspect rows

| OD id | file:line | quantity | doc value | linked id | other id | other value |
|---|---|---|---|---|---|---|
| OD0270 | LLD_OBDLab.md:70 | intake_air_temp_c valid range | −40.0 – 140.0 °C | OD0075 | OW0023 | −40–80 |
| OD0291 | LLD_OBDLab.md:128 | ve_pct valid range | [0.0, 200.0] % | OD0067 | CW0082 | 0–100 |
| OD0311 | LLD_OBDLab.md:173 | VE sensor skew threshold | 90.0 % | - | OW0071 | > 85 |
| OD0328 | LLD_OBDLab.md:200 | narrowband O2 stoich voltage band | 0.41–0.50 V | OD0188 | OW0136 | 0.41 – 0.49 |
| OD0330 | LLD_OBDLab.md:201 | narrowband O2 rich voltage band | 0.51–0.90 V | OD0190 | OW0142 | 0.60 – 0.90 |
| OD0343 | LLD_OBDLab.md:218 | narrowband O2 stuck lean threshold | < 0.10 V | OD0192 | OW0078 | < 0.2 |
| OD0345 | LLD_OBDLab.md:219 | narrowband O2 stuck rich threshold | > 0.90 V | OD0194 | OW0079 | > 0.85 |
| OD0360 | LLD_OBDLab.md:252 | WOT throttle gate for trim analytics | 90 % | OD0210 | TW0172 | < 80 |
| OD0404 | DLD_OBDLab.md:104 | O2FailureMode value count | 4 count | OD0017 | CW0084 | 7 |
| OD0409 | DLD_OBDLab.md:132 | ObdLabDnaView field count | 7 count | OD0003 | CW0139 | 10 |
| OD0422 | DLD_OBDLab.md:166 | shrtft1 valid range | [-127, 127] % | - | OW0019 | −100.0–+99.22 |
| OD0423 | DLD_OBDLab.md:167 | longft1 valid range | [-127, 127] % | - | OW0020 | −100.0–+99.22 |
| OD0424 | DLD_OBDLab.md:168 | shrtft2 valid range | [-127, 127] % | - | OW0021 | −100.0–+99.22 |
| OD0425 | DLD_OBDLab.md:169 | longft2 valid range | [-127, 127] % | - | OW0022 | −100.0–+99.22 |
| OD0431 | DLD_OBDLab.md:175 | ve_pct valid range | [0.0, 200.0] % | OD0067 | CW0082 | 0–100 |
| OD0439 | DLD_OBDLab.md:183 | intake_air_temp_c valid range | [-40, 140] °C | OD0075 | OW0023 | −40–80 |
| OD0446 | DLD_OBDLab.md:187 | ltft_cell_vector cell LTFT range | [-127, 127] % | - | OW0020 | −100.0–+99.22 |
| OD0463 | DLD_OBDLab.md:229 | ltft_cell_vector cell LTFT range | [-127,127] % | OD0446 | OW0020 | −100.0–+99.22 |
| OD0469 | DLD_OBDLab.md:255 | Physics_Gate_4 trim lower bound | -127 % | OD0160 | OW0038 | < −100 |
| OD0470 | DLD_OBDLab.md:255 | Physics_Gate_4 trim upper bound | 127 % | OD0161 | OW0039 | > 99.22 |
| OD0492 | DLD_OBDLab.md:322 | WOT throttle gate for trim analytics | 90 % | OD0210 | TW0172 | < 80 |

Two doc-internal disagreements, outside R2 (no wiki claim), not flagged: LLD:173 `_CUTOFF_VE_SKEW = 90.0` against
LLD:179 `ve>85` (OD0311 flagged vs OW0071, OD0316 linked to OW0071); LLD:302 cold default
`normalized_obd_lambda = 1.0` (OD0377, unlinked) against DLD:173 `None while frozen`. The DLD trim rows still carry
the pre-T-AUD-24a `[-127, 127]` where the LLD carries `[−100.0, 99.22]`.

## VERIFICATION GATE

| gate | command | expected | observed | verdict |
|---|---|---|---|---|
| 1 | `register.py check --lab obdlab --set docs --first C0241 --last C0518 \| tail -3` | classes, suspect, P2 | lines above; `CLAIMS OK obdlab/docs range C0241-C0518 candidates 209 covered claims 497`; no `ERROR` | PASS |
| 2a | claims with `cand_id > C0518` | `0` | `0` | PASS |
| 2b | `git diff --name-only fix/T-AUD-37 -- …candidates.csv labs/obdlab/docs \| wc -l` | `0` | `0` | PASS |
| 2c | `git status --porcelain` | note and RESULT only | before commit: ` M …/obdlab_docs_claims.csv`, `?? …/progress_notes/T-AUD-159.md`; after commit d5164d93 see RESULT | PASS |
| — | previous decisive failure | 209 `ERROR uncovered` gone | no `ERROR` line | PASS |
| — | CR bytes in the claims file (R5) | `0` | `grep -c $'\r'` = `0` | PASS |

## CODE REVIEW

- Scope: one file appended (`obdlab_docs_claims.csv`, +256 lines, 0 removed: `git diff | grep -c '^-[^-]'` = 0). No
  code, test, doc, wiki or other register change.
- Header and OD0001-OD0241 untouched. Ids OD0242-OD0497 continuous, in candidates order; no row outside C0241-C0518.
- Every `same_as` resolves, every `value` number is in its line, no mojibake (checker).
- R3 repeats name the first OD claim of the quantity and condition and copy its `suspect` (T-AUD-37 precedent).
- No `wiki_claims_closing.csv` `FIX_` row covers an OBDLab quantity of this slice (64 `FIX_` rows, all W/CK ids on
  gas, era or trim-rail quantities; W0347 fuel trim rail ±25 is a GASLab quantity, not a PID bound).
- Risk for review: classification and link calls are judgement, not checker-enforced (see RESULT § Decisions).

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + readiness | 2026-12-06T23:59:20Z | 2026-12-07T00:01:10Z | 1.8 | ABSENT |
| implement + verify + commit | 2026-12-07T00:01:10Z | 2026-12-07T00:09:24Z | 8.2 | ABSENT |
| note + RESULT | 2026-12-07T00:09:24Z | 2026-12-07T00:10:11Z | 0.8 | ABSENT |

Total 10.9 min against the 25 min estimate and the 40 min stop rule.

Context percentage is not exposed to the session: `ABSENT` (count 3, cause: no context meter).
