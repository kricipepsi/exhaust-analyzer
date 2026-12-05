# T-AUD-38 — DNALab wiki claim register

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-38` (expected per `T-AUD-38.go.txt` override), `git status --porcelain` is empty, `dnalab_wiki_claims.csv` is absent, and all precondition files exist.
- (b) Test fails for intended reason: `dnalab_wiki_claims.csv` does not exist yet, so `register.py check --lab dnalab --set wiki` cannot pass.
- (c) Independently derived decisive expected value: `dnalab_wiki_candidates.csv` has 276 rows, 65 with `auto=NON_DOMAIN`, leaving 211 `to_classify` candidates; `register.py check --lab dnalab --set wiki` must print `CLAIMS OK dnalab/wiki candidates 211 covered claims <N>`.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: Classify every non-auto candidate line in `dnalab_wiki_candidates.csv` into `dnalab_wiki_claims.csv` (`NW0001`…) and link or flag any overlapping figures against GASLab (`W`), COMLab (`CW`), DTCLab (`TW`), and OBDLab (`OW`) wiki registers (plus `wiki_claims_closing.csv`). The decisive check is `register.py check --lab dnalab --set wiki` printing `CLAIMS OK dnalab/wiki candidates 211 covered claims <N>` with zero drift in candidates or wiki files.

## Assumptions worked past
- `W0001` (`operating envelope model years`): `claims.csv` and `wiki_claims_closing.csv` both give `1990–2010`, matching DNALab's `1990–2010` (`NW0096`, `NW0159`, `NW0160`, `NW0167`, `NW0169`, `NW0171`, `NW0172`, `NW0183`, `NW0201`, `NW0204`, `NW0233`, `NW0248`).
- `TW0008` (`operating envelope cutoff year`, `2010`): linked `NW0189` (`wiki/93_vin_decode_resolution.md:83`, `2010` wrapped from `1990–2010`) to `TW0008`.
- Internal DNALab discrepancy: `wiki/90_research_index.md:78` (`NW0083`) states `catalyst removal 3–11%` (EPA tampering surveys), whereas `wiki/94_reference_data_and_aftermarket.md:74` (`NW0219`) and `:114` (`NW0241`) state `5–11%`. Flagged `NW0219` and `NW0241` with `suspect = differs from NW0083 (3–11)`.

## Step 1 output
```
classes INTERNAL_PARAMETER=39 LEGAL_LIMIT=17 NON_DOMAIN=111 TYPICAL_RANGE=84
suspect 2
CLAIMS OK dnalab/wiki candidates 211 covered claims 251
```

## Link counts
- Total claims: 251 (`NON_DOMAIN`: 111; domain claims: 140)
- Linked to GASLab wiki (`W`): 12
- Linked to COMLab wiki (`CW`): 0
- Linked to DTCLab wiki (`TW`): 1
- Linked to OBDLab wiki (`OW`): 0
- Linked to earlier DNALab wiki (`NW`): 73
- Flagged `suspect`: 2
- Unlinked domain claims: 52

## Suspect claims
| NW id | file:line | DNALab value | other id | other value |
|---|---|---|---|---|
| `NW0219` | `wiki/94_reference_data_and_aftermarket.md:74` | `5–11` | `NW0083` | `3–11` |
| `NW0241` | `wiki/94_reference_data_and_aftermarket.md:114` | `5–11` | `NW0083` | `3–11` |

## VERIFICATION GATE
- Step 1 (`register.py check --lab dnalab --set wiki`): PASS — `CLAIMS OK dnalab/wiki candidates 211 covered claims 251` (preceded by `classes INTERNAL_PARAMETER=39 LEGAL_LIMIT=17 NON_DOMAIN=111 TYPICAL_RANGE=84` and `suspect 2`).
- Step 2 (`git diff --name-only -- apps/wired/audit_tasks/labaudit/dnalab_wiki_candidates.csv labs/dnalab/wiki` count): PASS — `0`; `git status --porcelain` lists only the three new files.

## CODE REVIEW
- No Python or wiki files modified; `dnalab_wiki_claims.csv` written with Python `csv` module in UTF-8 with `\n` line endings per R4.
- All 211 non-auto candidates covered with sequential `NW0001`–`NW0251` IDs per R1, cross-referenced against `W`, `CW`, `TW`, `OW`, and `wiki_claims_closing.csv` per R2, and internal repeats/discrepancies linked/flagged per R3.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| T-AUD-38 | 2026-12-05T19:52:26Z | 2026-12-05T19:54:35Z | 2.2 | ABSENT |
