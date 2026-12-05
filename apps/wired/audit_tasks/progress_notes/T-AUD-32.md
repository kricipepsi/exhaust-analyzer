# T-AUD-32 — DTCLab wiki claim register

## Readiness challenge
- (a) Starting state matches task: worktree branch `agy/T-AUD-32` (expected per lane rule), `git status --porcelain` empty, `apps/wired/audit_tasks/labaudit/dtclab_wiki_claims.csv` absent, all 6 precondition files present, `dtclab_wiki_candidates.csv` has 707 rows (126 `auto=NON_DOMAIN`, 581 `to_classify`).
- (b) Test fails for intended reason: `register.py check --lab dtclab --set wiki` cannot pass because `dtclab_wiki_claims.csv` does not exist yet.
- (c) Independently derived decisive expected value: `dtclab_wiki_candidates.csv` has 581 non-auto rows across 13 files, so P2 must print `CLAIMS OK dtclab/wiki candidates 581 covered claims <N>` with `N >= 581`.
- (d) No contradiction or missing decision prevents implementation: R1–R4 and `labs/gaslab/audit_tasks/wikiaudit/README.md` § claims.csv specify the exact schema, classes, and cross-register linking rules; lane rules in `T-AUD-32.go.txt` resolve worktree/branch/python differences.
- (e) Teach-back: Create `apps/wired/audit_tasks/labaudit/dtclab_wiki_claims.csv` (`TW0001`…) covering all 581 `to_classify` candidates from `labs/dtclab/wiki/*.md`, linking identical claims to GASLab (`W*`, using `wiki_claims_closing.csv` when present), COMLab (`CW*`), or earlier `TW*` IDs, and flagging differing values in `suspect`. The decisive check is `register.py check --lab dtclab --set wiki` outputting `classes ...`, `suspect N`, and P2, with `dtclab_wiki_candidates.csv` and `labs/dtclab/wiki` unchanged.

## Assumptions worked past
- Worktree branch is `agy/T-AUD-32` rather than `fix/T-AUD-32` per lane rule in `T-AUD-32.go.txt`.

## Step 1 Output & Register Summary
```text
classes DIAGNOSTIC_THRESHOLD=121 INTERNAL_PARAMETER=104 LEGAL_LIMIT=22 NON_DOMAIN=373 PHYSICAL_CONSTANT=10 RULE_OF_THUMB=9 TYPICAL_RANGE=46
suspect 10
CLAIMS OK dtclab/wiki candidates 581 covered claims 685
```

- Total claims: 685 (`NON_DOMAIN`: 373, domain claims: 312)
- Linked to `W` id (GASLab wiki): 39
- Linked to `CW` id (COMLab wiki): 8
- Linked to `TW` id (earlier DTCLab wiki): 80
- Flagged `suspect`: 10 (including 2 `as TW0163` repeats)
- Unlinked domain claims (`same_as` empty): 185 (7 root `suspect` + 178 non-suspect)

### Suspect Claims
| TW id | file:line | DTCLab value | W/CW id | other value |
|---|---|---|---|---|
| TW0163 | `wiki/03_fuel_trim_grammar.md:70` | `14.64` | W0083 | `14.71` |
| TW0165 | `wiki/03_fuel_trim_grammar.md:71` | `14.64` | TW0163 (vs W0083) | `14.71` (`as TW0163`) |
| TW0420 | `wiki/09_gas_reverse_lookup.md:31` | `< 0.3` | W0233 | `< 0.1 % vol` |
| TW0421 | `wiki/09_gas_reverse_lookup.md:31` | `> 1.5` | W0415 | `> 2.5 % vol` |
| TW0422 | `wiki/09_gas_reverse_lookup.md:31` | `> 1.03` | W0416 | `> 1.05` |
| TW0431 | `wiki/09_gas_reverse_lookup.md:47` | `> 500` | W0417 | `> 1000 ppm` |
| TW0443 | `wiki/09_gas_reverse_lookup.md:73` | `< 0.1` | W0185 | `0.1–0.3 % vol` |
| TW0448 | `wiki/09_gas_reverse_lookup.md:76` | `14.5 – 16` | closing W0197 | `14.5–15.5 % CO2` |
| TW0449 | `wiki/09_gas_reverse_lookup.md:76` | `14.5 – 16` | closing W0404 | `14.5–15.5 % CO2` |
| TW0543 | `wiki/11_proposals_register.md:46` | `14.64` | TW0163 (vs W0083) | `14.71` (`as TW0163`) |

## VERIFICATION GATE
- `C:/4DApp/.venv/Scripts/python.exe -I apps/wired/audit_tasks/labaudit/register.py check --lab dtclab --set wiki`: PASS (`CLAIMS OK dtclab/wiki candidates 581 covered claims 685`, `suspect 10`, exit 0).
- `git diff --name-only -- apps/wired/audit_tasks/labaudit/dtclab_wiki_candidates.csv labs/dtclab/wiki`: PASS (`0` changed lines/files).
- `git status --porcelain`: PASS (only `dtclab_wiki_claims.csv`, `T-AUD-32.md`, `RESULT_T-AUD-32.md`).

## CODE REVIEW
- Checked CSV encoding (UTF-8, `\n` line endings, `csv.DictWriter`), sequential `TW0001`–`TW0685` IDs, 100% coverage of all 581 `to_classify` candidates, `wiki_claims_closing.csv` precedence for `W0197`/`W0404`, and `same_as` integrity across `W`/`CW`/`TW` registers.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implementation | 2026-12-05T19:38:34Z | 2026-12-05T19:43:02Z | 4.5 | ABSENT |
