# T-AUD-35 — OBDLab wiki claim register

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-35` (expected per `T-AUD-35.go.txt` override), `git status --porcelain` is empty, `obdlab_wiki_claims.csv` is absent, and all precondition files exist.
- (b) Test fails for intended reason: `obdlab_wiki_claims.csv` does not exist yet, so `register.py check --lab obdlab --set wiki` cannot pass.
- (c) Independently derived decisive expected value: `obdlab_wiki_candidates.csv` has 403 rows, 72 with `auto=NON_DOMAIN`, leaving 331 `to_classify` candidates; `register.py check` must print `CLAIMS OK obdlab/wiki candidates 331 covered claims <N>`.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: Classify every non-auto candidate line in `obdlab_wiki_candidates.csv` into `obdlab_wiki_claims.csv` (`OW0001`…) and link or flag any overlapping figures against GASLab, COMLab, and DTCLab wiki registers (plus `wiki_claims_closing.csv`). The decisive check is `register.py check --lab obdlab --set wiki` printing `CLAIMS OK obdlab/wiki candidates 331 covered claims <N>` with zero drift in candidates or wiki files.

## Assumptions worked past
- `W1128` (`catalyst light-off temperature`): `claims.csv` lists `~400`, while `wiki_claims_closing.csv` lists `closing_value = 250–300 °C`, matching OBDLab's `~250 – 300 °C` (`OW0183`). Linked `same_as = W1128` with empty `suspect`.
- `OW0156` (`|obd_lambda - gas_lambda| ≥ 0.08`): linked to `TW0468` (`>= 0.08`, which itself links to `W0326`).

## Step 1 output
```
classes ANALYSER_SPEC=10 DIAGNOSTIC_THRESHOLD=92 INTERNAL_PARAMETER=49 LEGAL_LIMIT=2 NON_DOMAIN=128 PHYSICAL_CONSTANT=22 RULE_OF_THUMB=2 TYPICAL_RANGE=93
suspect 15
CLAIMS OK obdlab/wiki candidates 331 covered claims 398
```

## Link counts
- Total claims: 398 (`NON_DOMAIN`: 128; domain claims: 270)
- Linked to GASLab wiki (`W`): 35
- Linked to COMLab wiki (`CW`): 18
- Linked to DTCLab wiki (`TW`): 25
- Linked to earlier OBDLab wiki (`OW`): 6
- Flagged `suspect`: 15
- Unlinked domain claims: 171

## Suspect claims
| OW id | file:line | OBDLab value | other id | other value |
|---|---|---|---|---|
| `OW0001` | `wiki/OBDLab_KG_Wiki.md:3` | `1990–2020` | `closing W0001` | `1990–2010` |
| `OW0004` | `wiki/OBDLab_KG_Wiki.md:15` | `~4000` | `CW0422` | `~3750` |
| `OW0060` | `wiki/OBDLab_KG_Wiki.md:209` | `3000–4500` | `W0120` | `3500 – 4500` |
| `OW0093` | `wiki/OBDLab_KG_Wiki.md:309` | `~4000` | `CW0422` | `~3750` |
| `OW0095` | `wiki/OBDLab_KG_Wiki.md:315` | `25–35` | `TW0511` | `≈ 30 – 40` |
| `OW0101` | `wiki/OBDLab_KG_Wiki.md:329` | `3000–4500` | `W0120` | `3500 – 4500` |
| `OW0106` | `wiki/OBDLab_KG_Wiki.md:353` | `10.0, 60.0` | `W1285` | `40 – 60` |
| `OW0142` | `wiki/OBDLab_KG_Wiki.md:472` | `0.60 – 0.90` | `TW0545` | `0.6–0.8` |
| `OW0222` | `wiki/OBDLab_KG_Wiki.md:723` | `~4000` | `CW0422` | `~3750` |
| `OW0231` | `wiki/OBDLab_KG_Wiki.md:738` | `25–35` | `TW0511` | `≈ 30 – 40` |
| `OW0232` | `wiki/OBDLab_KG_Wiki.md:738` | `40–60` | `TW0512` | `≈ 80` |
| `OW0236` | `wiki/OBDLab_KG_Wiki.md:751` | `0.7–0.9` | `TW0545` | `0.6–0.8` |
| `OW0354` | `wiki/OBDLab_KG_Wiki.md:1152` | `~4000` | `CW0422` | `~3750` |
| `OW0364` | `wiki/OBDLab_KG_Wiki.md:1197` | `25–35` | `TW0511` | `≈ 30 – 40` |
| `OW0398` | `wiki/OBDLab_KG_Wiki.md:1311` | `~4000` | `CW0422` | `~3750` |

## VERIFICATION GATE
- Step 1 (`register.py check --lab obdlab --set wiki`): PASS — `CLAIMS OK obdlab/wiki candidates 331 covered claims 398` (preceded by `classes ...` and `suspect 15`).
- Step 2 (`git diff --name-only -- apps/wired/audit_tasks/labaudit/obdlab_wiki_candidates.csv labs/obdlab/wiki` count): PASS — `0`; `git status --porcelain` lists only the three new files.

## CODE REVIEW
- No Python or wiki files modified; `obdlab_wiki_claims.csv` written with Python `csv` module in UTF-8 with `\n` line endings per R4.
- All 331 non-auto candidates covered with sequential `OW0001`–`OW0398` IDs per R1, cross-referenced against `W`, `CW`, `TW`, and `wiki_claims_closing.csv` per R2, and internal repeats linked per R3.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| T-AUD-35 | 2026-12-05T19:45:38Z | 2026-12-05T19:49:46Z | 4.1 | ABSENT |

