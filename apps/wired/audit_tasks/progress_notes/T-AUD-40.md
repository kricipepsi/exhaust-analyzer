# T-AUD-40 — SymptomLab wiki claim register

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-40` (expected per `T-AUD-40.go.txt` override), `git status --porcelain` is empty, `symptomlab_wiki_claims.csv` is absent, and all precondition files exist.
- (b) Test fails for intended reason: `symptomlab_wiki_claims.csv` does not exist yet, so `register.py check --lab symptomlab --set wiki` cannot pass.
- (c) Independently derived decisive expected value: `symptomlab_wiki_candidates.csv` has 175 rows, 63 with `auto=NON_DOMAIN`, leaving 112 `to_classify` candidates; `register.py check --lab symptomlab --set wiki` must print `CLAIMS OK symptomlab/wiki candidates 112 covered claims <N>`.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: Classify every non-auto candidate line in `symptomlab_wiki_candidates.csv` into `symptomlab_wiki_claims.csv` (`SW0001`…) and link or flag any overlapping figures against GASLab (`W`), COMLab (`CW`), DTCLab (`TW`), and OBDLab (`OW`) wiki registers (plus `wiki_claims_closing.csv`). The decisive check is `register.py check --lab symptomlab --set wiki` printing `CLAIMS OK symptomlab/wiki candidates 112 covered claims <N>` with zero drift in candidates or wiki files.

## Assumptions worked past
- `C0096` (`wiki/02_environmental_axes.md:120`, `Vacuum ∝ 1 / (throttle valve opening)`): classified `NON_DOMAIN` because `1` is the numerator of an inverse proportionality expression, not a measured value or threshold.
- `C0095` (`wiki/02_environmental_axes.md:116`, `1990–2010, Euro 1 – Euro 5`): `Euro 1 – Euro 5` is recorded in `condition` and `1990–2010` is linked to `W0001` (`operating envelope model years`), consistent with `CW0001` and `TW0005`.

## Step 1 output
```
classes INTERNAL_PARAMETER=28 NON_DOMAIN=92
suspect 0
CLAIMS OK symptomlab/wiki candidates 112 covered claims 120
```

## Link counts
- Total claims: 120 (`NON_DOMAIN`: 92; domain claims: 28)
- Linked to GASLab wiki (`W`): 1
- Linked to COMLab wiki (`CW`): 0
- Linked to DTCLab wiki (`TW`): 0
- Linked to OBDLab wiki (`OW`): 0
- Linked to earlier SymptomLab wiki (`SW`): 23
- Flagged `suspect`: 0
- Unlinked domain claims: 4

## Suspect claims
| SW id | file:line | SymptomLab value | other id | other value |
|---|---|---|---|---|
| (none) | — | — | — | — |

## VERIFICATION GATE
- Step 1 (`register.py check --lab symptomlab --set wiki`): PASS — `CLAIMS OK symptomlab/wiki candidates 112 covered claims 120` (preceded by `classes INTERNAL_PARAMETER=28 NON_DOMAIN=92` and `suspect 0`).
- Step 2 (`git diff --name-only -- apps/wired/audit_tasks/labaudit/symptomlab_wiki_candidates.csv labs/symptomlab/wiki` count): PASS — `0`; `git status --porcelain` lists only the three new files.

## CODE REVIEW
- No Python or wiki files modified; `symptomlab_wiki_claims.csv` written with Python `csv` module in UTF-8 with `\n` line endings per R4.
- All 112 non-auto candidates covered with sequential `SW0001`–`SW0120` IDs per R1, cross-referenced against `W`, `CW`, `TW`, `OW`, and `wiki_claims_closing.csv` per R2, and internal repeats linked per R3.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| T-AUD-40 | 2026-12-05T19:57:08Z | 2026-12-05T19:58:05Z | 1.0 | ABSENT |
