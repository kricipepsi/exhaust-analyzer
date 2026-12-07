# T-AUD-29 progress note: COMLab wiki claim register

## Readiness

- (a) Starting state matches: `git branch --show-current` = `agy/T-AUD-29` (expected per lane rule), `git status --porcelain` empty, `apps/wired/audit_tasks/labaudit/comlab_wiki_claims.csv` `absent`; preconditions print `checked` with no `MISSING`. Candidates file: 838 rows, 321 `auto=NON_DOMAIN`, 517 to classify (= P1).
- (b) Red: `register.py check --lab comlab --set wiki` fails with `FileNotFoundError ... comlab_wiki_claims.csv`, the intended reason (no register yet).
- (c) Expected value: P2 needs `candidates 517` (517 = 838 - 321, counted from `comlab_wiki_candidates.csv`) and at least one row per non-auto candidate, so `covered claims` >= 517.
- (d) No contradiction or missing decision prevents implementation. The format (`labs/gaslab/audit_tasks/wikiaudit/README.md` § claims.csv), the id prefix (`CW`), and the link rules (R1–R4) are fixed.
- (e) Teach-back: I will write `apps/wired/audit_tasks/labaudit/comlab_wiki_claims.csv` with one row per number per quantity per condition for each of the 517 non-auto candidate lines, linking each gas figure to its GASLab wiki `W` id when equal or flagging `suspect` when different. The decisive check is `register.py check --lab comlab --set wiki` printing `CLAIMS OK comlab/wiki candidates 517 covered claims <N>` with no `ERROR` line, and `comlab_wiki_candidates.csv` and `labs/comlab/wiki/` unchanged.

## Assumptions worked past

- **R2 against R3 order.** The first CW statement of a quantity links to its W root (R2). Later CW statements of the same quantity, condition, and number link to that first CW id (R3), and copy any suspect flag as `as CWxxxx`.
- **Closing values.** Where `C:/4DApp/external_research/wiki_claims_closing.csv` names a matched W claim (`W0739`, `W0741`, `W0775`, `W1341`, `W1578`), I compared COMLab's value against its `closing_value` and wrote `differs from closing W<id> (<closing value>)` per R2.
- **COMLab-own vs gas figures.** Per R2, COMLab's own figures (scores, weights, margins, counts, eras, OBD trim thresholds, battery voltage, sensor floors, calibration/abstention bands, corpus ceilings, and OBD/timing delta thresholds) keep `same_as` and `suspect` empty (or link via `same_as` to an earlier CW id when repeated). `1990–2010` scope links to `W0001`, `2500` rpm high-idle links to `W0121`, and `14.71` AFR links to `W0083`.
- **Class boundary.** Contract counts (node/family counts, enum sizes, consumer counts, DNA view field counts) and corpus metrics/ceilings are `INTERNAL_PARAMETER`. Version numbers, section/step/pass/phase numbers, IDs (`COMWIKI-*`, `GASWIKI-*`, `DTCWIKI-*`, `ERR-*`, `T-*`, `EP-*`, `HR-*`, `P0*`), and era labels (`Euro 1–5`) without numeric thresholds are `NON_DOMAIN`.

## Results

Step 1 (`register.py check --lab comlab --set wiki`):

```
classes ANALYSER_SPEC=13 DIAGNOSTIC_THRESHOLD=105 INTERNAL_PARAMETER=161 NON_DOMAIN=311 PHYSICAL_CONSTANT=1 TYPICAL_RANGE=8
suspect 19
CLAIMS OK comlab/wiki candidates 517 covered claims 599
```

Step 2: `git diff --name-only -- apps/wired/audit_tasks/labaudit/comlab_wiki_candidates.csv labs/comlab/wiki` → `0` lines.

Link counts over the 288 domain claims (599 rows - 311 `NON_DOMAIN`):

| link | claims |
|---|---|
| `same_as` a W id directly | 25 |
| `same_as` an earlier CW that resolves to a W id | 22 |
| `same_as` an earlier CW (all: 22 to W + 2 suspect + 98 unlinked) | 122 |
| flagged `suspect` (17 root flags + 2 repeats `as CW0256` / `as CW0257`) | 19 |
| unlinked (no W link, not suspect: 124 roots + 98 repeats via CW) | 222 |

Totals: linked to a W id = 47 (25 direct + 22 via CW). Linked to a CW id = 122. Flagged `suspect` = 19. Unlinked = 222.

### Suspect rows

| CW id | file:line | COMLab value | W id | GASLab value |
|---|---|---|---|---|
| CW0062 | wiki/02_lab_input_contract.md:73 | HC misfire/oil > 120 ppm (idle) | W0177 | ≤ 50 ppm |
| CW0068 | wiki/02_lab_input_contract.md:76 | O2 severe lean / air leak > 4 % vol | W0415 | > 2.5 % vol |
| CW0071 | wiki/02_lab_input_contract.md:77 | NOx idle lean/EGR > 1000 ppm | closing W0739 | < 100 ppm NOx (idle) |
| CW0243 | wiki/05_fault_taxonomy.md:109 | NORMAL_OPERATION λ 0.97–1.03 | closing W0775 | 0.98–1.02 |
| CW0250 | wiki/05_fault_taxonomy.md:111 | LEAN_MIXTURE O2 > 1.5 % vol | W0415 | > 2.5 % vol |
| CW0252 | wiki/05_fault_taxonomy.md:112 | IGNITION_MISFIRE HC > 300 ppm | W0417 | > 1000 ppm |
| CW0255 | wiki/05_fault_taxonomy.md:114 | POA_SIGNATURE HC > 800 ppm | W0600 | > 500 ppm |
| CW0256 | wiki/05_fault_taxonomy.md:115 | EXHAUST_AIR_LEAK O2 ≈ 20 % vol | W0435 | > 2 % vol |
| CW0257 | wiki/05_fault_taxonomy.md:115 | EXHAUST_AIR_LEAK λ > 1.30 | W0436 | > 1.05 |
| CW0258 | wiki/05_fault_taxonomy.md:116 | GDI_HPFP_INTERNAL_SEAL_LEAK CO > 5 % vol | W0569 | > 3.0 % vol |
| CW0259 | wiki/05_fault_taxonomy.md:116 | GDI_HPFP_INTERNAL_SEAL_LEAK λ ≪ 0.95 | W0570 | < 0.85 |
| CW0295 | wiki/06_fault_atlas_families.md:94 | EXHAUST_AIR_LEAK O2 ≈ 20 % vol | as CW0256 (W0435) | > 2 % vol |
| CW0296 | wiki/06_fault_atlas_families.md:94 | EXHAUST_AIR_LEAK λ > 1.30 | as CW0257 (W0436) | > 1.05 |
| CW0439 | wiki/11_two_point_delta.md:85 | WORN_PISTON_RINGS idle HC 15 ppm | W0587 | 100–150 ppm |
| CW0440 | wiki/11_two_point_delta.md:85 | WORN_PISTON_RINGS 2500 rpm HC 180 ppm | closing W1341 | ≥ 250 ppm HC |
| CW0442 | wiki/11_two_point_delta.md:86 | WORN_VALVE_SEALS idle HC 120 ppm | W0573 | 300–500 ppm |
| CW0444 | wiki/11_two_point_delta.md:87 | FLAT_CAMSHAFT O2 ≥ ~2.5 % vol | closing W1578 | 0.5–2.0 % O2 |
| CW0445 | wiki/11_two_point_delta.md:88 | EGR_STUCK_CLOSED ΔNOx ≥ +800 ppm | closing W0741 | Δ > 900 ppm |
| CW0446 | wiki/11_two_point_delta.md:88 | EGR_STUCK_CLOSED idle NOx 1500 ppm | closing W0739 | < 100 ppm NOx (idle) |

## VERIFICATION GATE

- `register.py check --lab comlab --set wiki`: PASS (`CLAIMS OK comlab/wiki candidates 517 covered claims 599`, `suspect 19`, 0 errors).
- `git diff --name-only -- apps/wired/audit_tasks/labaudit/comlab_wiki_candidates.csv labs/comlab/wiki`: PASS (`0` changed files).
- `git status --porcelain`: PASS (only `comlab_wiki_claims.csv`, `T-AUD-29.md`, and `RESULT_T-AUD-29.md`).

## CODE REVIEW

- CSV format: UTF-8, `\n` line endings, written with Python `csv.DictWriter` (R4).
- All 517 non-auto candidates covered; all `value` numbers present in line text; no double-encoded UTF-8.
- All gas figures compared against `labs/gaslab/audit_tasks/wikiaudit/claims.csv` and `C:/4DApp/external_research/wiki_claims_closing.csv`.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| impl | 2026-12-05T19:28:49Z | 2026-12-05T19:34:48Z | 6.0 | ABSENT |

