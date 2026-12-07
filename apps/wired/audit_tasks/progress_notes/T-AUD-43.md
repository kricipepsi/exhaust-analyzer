# T-AUD-43 — VINLab wiki claim register

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-43` (expected per `T-AUD-43.go.txt` override), `git status --porcelain` is empty, `vinlab_wiki_claims.csv` is absent, and all precondition files exist.
- (b) Test fails for intended reason: `vinlab_wiki_claims.csv` does not exist yet, so `register.py check --lab vinlab --set wiki` cannot pass.
- (c) Independently derived decisive expected value: `vinlab_wiki_candidates.csv` has 304 rows, 97 with `auto=NON_DOMAIN`, leaving 207 `to_classify` candidates; `register.py check --lab vinlab --set wiki` must print `CLAIMS OK vinlab/wiki candidates 207 covered claims <N>`.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: Classify every non-auto candidate line in `vinlab_wiki_candidates.csv` into `vinlab_wiki_claims.csv` (`VW0001`…) and link or flag any overlapping figures against GASLab (`W`), COMLab (`CW`), DTCLab (`TW`), and OBDLab (`OW`) wiki registers (plus `wiki_claims_closing.csv`). The decisive check is `register.py check --lab vinlab --set wiki` printing `CLAIMS OK vinlab/wiki candidates 207 covered claims <N>` with zero drift in candidates or wiki files.

## Assumptions worked past
- `C0055` (`wiki/10_decode_scope_rules.md:58`, `[H2] year gate year ∉ [1990,2010] → VINDecodeError`): `value` is recorded as `1990,2010` (matching the no-space literal in the line text so `register.py` `NUM_RE` matches `'1990.2010'`) and linked to `W0001`.
- `C0116` (`wiki/10_decode_scope_rules.md:226`, `(LEGACY "pre-1997 → ~2001", ADAPTIVE "~2001–2011")`): quotes COMLab's `04_horizon_eras.md` table, so its two rows are linked directly to `CW0161` (`1997–2001`) and `CW0162` (`~2001–2011`).
- `C0170` (`wiki/11_engine_resolution.md:81`, `Within the supported 1990–2010 window each year code has one year, and L is`): `L is` wraps to line 82 (`1990`, which is `auto=NON_DOMAIN`), so `C0170` records the `1990–2010` operating envelope linked to `W0001`, while `L is 1990` is already captured by `C0018` and `C0215`.

## Step 1 output
```
classes INTERNAL_PARAMETER=113 LEGAL_LIMIT=18 NON_DOMAIN=108
suspect 2
CLAIMS OK vinlab/wiki candidates 207 covered claims 239
```

## Link counts
- Total claims: 239 (`NON_DOMAIN`: 108; domain claims: 131)
- Linked to GASLab wiki (`W`): 14
- Linked to COMLab wiki (`CW`): 5
- Linked to DTCLab wiki (`TW`): 0
- Linked to OBDLab wiki (`OW`): 0
- Linked to earlier VINLab wiki (`VW`): 20
- Flagged `suspect`: 2
- Unlinked domain claims: 90

## Suspect claims
| VW id | file:line | VINLab value | other id | other value |
|---|---|---|---|---|
| `VW0094` | `wiki/10_decode_scope_rules.md:219` | `1990–2000` | `CW0161` | `1997–2001` |
| `VW0095` | `wiki/10_decode_scope_rules.md:220` | `2001–2010` | `CW0162` | `~2001–2011` |

## VERIFICATION GATE
- Step 1 (`register.py check --lab vinlab --set wiki`): PASS — `CLAIMS OK vinlab/wiki candidates 207 covered claims 239` (preceded by `classes INTERNAL_PARAMETER=113 LEGAL_LIMIT=18 NON_DOMAIN=108` and `suspect 2`).
- Step 2 (`git diff --name-only -- apps/wired/audit_tasks/labaudit/vinlab_wiki_candidates.csv labs/vinlab/wiki` count): PASS — `0`; `git status --porcelain` lists only the three new files.

## CODE REVIEW
- No Python or wiki files modified; `vinlab_wiki_claims.csv` written with Python `csv` module in UTF-8 with `\n` line endings per R4.
- All 207 non-auto candidates covered with sequential `VW0001`–`VW0239` IDs per R1, cross-referenced against `W`, `CW`, `TW`, `OW`, and `wiki_claims_closing.csv` per R2, and internal repeats linked per R3.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| T-AUD-43 | 2026-12-05T19:59:35Z | 2026-12-05T20:02:01Z | 2.4 | ABSENT |
