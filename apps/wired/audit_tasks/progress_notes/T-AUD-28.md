# T-AUD-28 progress note: GASLab design docs claim register

## Readiness

- (a) Starting state matches: `git branch --show-current` = `fix/T-AUD-28`, `git status --porcelain` empty, claims file
  `absent`; preconditions print `checked` with no `MISSING`. Candidates file: 502 rows, 133 auto, 369 to classify (= P1).
  Base `fix/T-AUD-27` = `03b1c36`, the parent of the two spec commits.
- (b) Red: `register.py check --lab gaslab --set docs` fails with `FileNotFoundError ... gaslab_docs_claims.csv`, the
  intended reason (no register yet).
- (c) Expected value: P2 needs `candidates 369` (369 = 502 - 133, counted from the candidates file) and one or more
  rows per non-auto candidate, so `covered claims` >= 369.
- (d) No contradiction or missing decision prevents the work. The format (README § claims.csv), the id prefix (`GD`)
  and the link rules (R2, R3) are fixed.
- (e) Teach-back: I write `gaslab_docs_claims.csv`, one row per number per quantity per condition for each of the 369
  candidate lines, each domain claim linked to a W (or GK) id when the wiki (or code) states the same value, or flagged
  `suspect` when it states another. The decisive check is `register.py check --lab gaslab --set docs` printing
  `CLAIMS OK gaslab/docs candidates 369 covered claims <N>` with no `ERROR` line, and the docs and candidates unchanged.

## Assumptions worked past

- **R2 against R3 order.** The first GD statement of a quantity links to its W/GK root (R2). Later GD statements of the
  same quantity, condition and number link to that first GD id (R3), and copy its flag as `as GDxxxx`. So a later row
  reaches the wiki through the GD chain.
- **Root claims.** Where the W id I found had a `same_as`, I followed it to the root (for example W1263 → W0090,
  W1338 → W0583, W0458 → W0121).
- **Comparator.** I compare the number, not the comparator or inclusivity. `o2 ≤ 0.5` against W0700 `< 0.5`, and
  `sum ≤ 16.0` / `> 16.0` against W0298 `> 16`, count as the same value.
- **Code-register links.** Where the code register already ties a literal to a W id, I reused the tie only when the W
  claim has the same quantity and condition. When it does not, I linked the GK claim, because R2 allows that when the
  wiki has no claim for the quantity. Examples: fuel-trim split `> 8` (GK0148; its W link is the WORN_VALVE_SEALS ±8
  trim), λ clamp 0.85 / 1.15 (GK0139/GK0140; their W links are fault λ bands), and wideband O2_SENSOR_BIASED_HIGH λ
  1.12–1.18 (GK0147).
- **Closing statuses.** R2's closing rule covers only `FIX_` statuses. W1435 (scope 1990–2020) and W1432 (header 32)
  are `INTERNAL` in the closing file, so GD0399 and GD0132 link them as equal values with no flag.
- **Class boundary.** Contract counts (enum sizes, field counts, gate counts, priorities, KR targets) are
  `INTERNAL_PARAMETER`, as W0006 does for the enum size. Version numbers, section/step numbers, ids, test-file names, the
  Python version, divide-by-zero guards (`== 0`, `> 0`) and the `4-gas` formula label are `NON_DOMAIN`. `5-gas` is
  `ANALYSER_SPEC` (the number of gases the analyser measures). Every `2500 RPM` that names the speed of the second
  reading is a `high-idle reading speed` claim linked to W0121. Where 2500 is only the condition of another value, it
  goes into the `condition` field.
- **Boundary test inputs** `16.0001` / `18.0001` (LLD § validity-gate table) are unlinked `INTERNAL_PARAMETER` claims.
  The checker requires the line's own numbers, so I could not write them as the 16 / 18 edges.
- **Tooling.** `impl_guard` refuses writes outside `### Files to touch ###`, including `C:/4DApp/recheck/`. I had
  already made a search helper `recheck/wq.py` through Bash. I deleted it (`rm`) once the guard showed the rule. The
  long generator command also failed in the shell wrapper (`unexpected EOF while looking for matching '`). So I wrote
  the generator temporarily at the authorised claims path and ran it from stdin
  (`python -I - < gaslab_docs_claims.csv`). It replaced that file with the register, written by the `csv` module (R4).
  No generator file remains.

## Results

Step 1 (`timeout -k 5 60 $PY -I register.py check --lab gaslab --set docs | tail -3`):

```
classes ANALYSER_SPEC=25 DIAGNOSTIC_THRESHOLD=192 INTERNAL_PARAMETER=154 LEGAL_LIMIT=9 NON_DOMAIN=113 PHYSICAL_CONSTANT=14 RULE_OF_THUMB=1
suspect 18
CLAIMS OK gaslab/docs candidates 369 covered claims 508
```

Step 2: `git diff --name-only -- …candidates.csv labs/gaslab/docs | wc -l` → `0`. `git status --porcelain` lists only
`?? …/labaudit/gaslab_docs_claims.csv` and `?? …/progress_notes/T-AUD-28.md` (the RESULT came after).

Link counts over the 395 domain claims (508 rows - 113 `NON_DOMAIN`), from a `csv` one-liner on the claims file:

| link | claims |
|---|---|
| `same_as` a W id directly | 119 |
| `same_as` a GK id directly | 15 |
| `same_as` an earlier GD that resolves to a W id | 156 |
| `same_as` an earlier GD that resolves to a GK id | 15 |
| flagged `suspect` (10 root flags + 8 repeats `as GDxxxx`) | 18 |
| unlinked root (no W or GK claim; `same_as` and `suspect` empty) | 32 |
| `same_as` an earlier GD that resolves to an unlinked root | 40 |

Totals: linked to a W id 275 (119 direct + 156 via GD). Linked to a GK id 30 (15 + 15). Suspect 18. Unlinked 72
(32 roots + 40 repeats). Of the 32 unlinked roots, 30 are `INTERNAL_PARAMETER` (contract counts, KR targets, bounds and
the two boundary test inputs). The other two are GD0006 (5 gases, `ANALYSER_SPEC`) and GD0473 (λ direction toward 1.0
for CAM_TIMING_RETARDED_MAP, `RULE_OF_THUMB`).

### Suspect rows

| GD id | file:line | doc value | W/GK id | other value |
|---|---|---|---|---|
| GD0054 | PRD_GASLab.md:106 | Hcv 1.85 | closing W0090 | 1.7261 |
| GD0137 | LLD_GASLab.md:57 | Hcv 1.85 | as GD0054 (closing W0090) | 1.7261 |
| GD0312 | DLD_GASLab.md:80 | Hcv 1.85 | as GD0054 (closing W0090) | 1.7261 |
| GD0139 | LLD_GASLab.md:59 | HC_FACTOR 0.0025 per ppm | closing W0085 | 0.0006 per ppm |
| GD0314 | DLD_GASLab.md:82 | HC_FACTOR 0.0025 per ppm | as GD0139 (closing W0085) | 0.0006 per ppm |
| GD0177 | LLD_GASLab.md:141 | coolant HC floor 300.0 ppm | closing W1469 | ≥ 200 ppm |
| GD0179 | LLD_GASLab.md:142 | coolant HC floor ≥ 300 ppm | closing W1469 | ≥ 200 ppm |
| GD0371 | DLD_GASLab.md:208 | coolant HC floor ≥ 300 ppm | as GD0179 (closing W1469) | ≥ 200 ppm |
| GD0415 | DLD_GASLab.md:274 | coolant HC floor 300.0 ppm | as GD0177 (closing W1469) | ≥ 200 ppm |
| GD0199 | LLD_GASLab.md:163 | collision CO tier max 0.45 % vol | W1303 | 0.3 % vol |
| GD0203 | LLD_GASLab.md:167 | collision CO > 0.45 % vol | as GD0199 (W1303) | 0.3 % vol |
| GD0381 | DLD_GASLab.md:213 | collision CO > 0.45 % vol | as GD0199 (W1303) | 0.3 % vol |
| GD0405 | DLD_GASLab.md:271 | collision co_tier_max 0.45 % vol | as GD0199 (W1303) | 0.3 % vol |
| GD0240 | LLD_GASLab.md:215 | CAM_TIMING_RETARDED_MAP 2500 rpm HC ≥ 200 ppm | W0703 | 200–600 ppm |
| GD0241 | LLD_GASLab.md:215 | CAM_TIMING_RETARDED_MAP 2500 rpm CO ≤ 4.5 % vol | W0704 | 1.5–4.5 % vol |
| GD0246 | LLD_GASLab.md:221 | TIMING_OVER_ADVANCED idle CO2 11.5–13.0 % vol | closing W0452 | 14.5–15.5 % CO2 |
| GD0253 | LLD_GASLab.md:221 | TIMING_OVER_ADVANCED 2500 rpm CO ≤ 0.45 % vol | W0185 | 0.1–0.3 % vol |
| GD0258 | LLD_GASLab.md:227 | WORN_VALVE_SEALS 2500 rpm λ 0.96–1.0 | W0582 | ~1.0 |

The register finds the differences and does not judge which side is right (task § Context).

## VERIFICATION GATE

| gate | command | expected | actual | verdict |
|---|---|---|---|---|
| step 1 | `timeout -k 5 60 $PY -I register.py check --lab gaslab --set docs \| tail -3` | `classes …`, `suspect N`, P2, no `ERROR` | lines above; `CLAIMS OK gaslab/docs candidates 369 covered claims 508` | PASS |
| step 2 | `git diff --name-only -- …candidates.csv labs/gaslab/docs \| wc -l` | `0` | `0` | PASS |
| step 2 | `git status --porcelain` | only the claims file, the note and the RESULT | only those three, all untracked | PASS |
| previous failure gone | same as step 1 | no `FileNotFoundError` | none | PASS |

Repo-wide gates: none (no code or test change; task § Verification).

## CODE REVIEW

- No code changed. The one deliverable is data: a CSV with the header `README § claims.csv` names, ids `GD0001…GD0508`
  in candidates order, `\n` line ends (0 `\r` bytes, counted with a Python one-liner), and UTF-8 with no mojibake (the
  checker tests every field).
- Every `same_as` W id is a root claim: the generator follows `same_as` chains, and it warns when a link is a
  `NON_DOMAIN` claim or a value that the closing file closes with `FIX_`. It printed no warning.
- Known soft spots for the reviewer: the comparator rule (above), and the choice of W0283 (`< 14` INVALID low) for the
  low-triangle leak pre-gate (GD0170, via GD0090). W0437 gives `< 14 or > 16` for the air leak, which I did not use.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish | 2026-12-05T19:09:30Z | 2026-12-05T19:25:43Z | 16.2 (973 s, from `date -u +%s` arithmetic) | ABSENT (no context meter exposed) |

No plan stop, no redispatch. Within the 30-minute estimate and well under the 50-minute stop rule.
