# T-AUD-359 progress note: paper fuel screen

Task file: `apps/wired/audit_tasks/T-AUD-359_paper_fuel_screen_359(2).md` (plan: NONE). Branch `audit-T-AUD-359`.

## Readiness

- (a) Starting state matches. First action printed: no `git status` line; branch `audit-T-AUD-359`; `229` (P0);
  `9` (P2). Preconditions printed `checked` with no `MISSING` line.
- (b) The check fails for the intended reason. Step 1 before the CSV exists:
  `FileNotFoundError: [Errno 2] No such file or directory: 'labs/gaslab/audit_tasks/wikiaudit/local_ruling/papers_fuel.csv'`.
- (c) Independent expected values. Row count: 229 P#### ids in `papers_paths.txt`, and the screen record ids diff
  clean against them (`IDS_MATCH`). P0216: line 35 of its markdown gives failure rates for "petrol cars and LPG
  taxis", so `mixed`, which agrees with P1. P0040: the only blend token in the paper is `E10` (6 hits, all `E10`;
  test-fuel table line 80 `Fuel type & Gasoline and ethanol blend (E10)`). Under R1, E10 counts as petrol, so
  P0040 comes out `petrol`. This disagrees with P1 and with criterion 1.
- (d) One soft contradiction, no hard one. Criterion 1 (task line 72) and Verification (line 112) want P0040 not
  `petrol`. R1 (line 49) makes an E10-only paper `petrol`. R3 (line 58) gives the route: "if not, say why in the
  note". I follow R1 and R3. Recorded in `T-AUD-359.blocker.json` (soft, `stopped: false`).
- (e) Teach-back. The deliverable is `papers_fuel.csv`: one row per P0001-P0229 paper with an R1 class, the
  deciding line number and its quote, plus a RESULT that states, for each S090-S098 verdict on a `mixed` or
  `nonpetrol` paper, whether the quoted row is a petrol measurement. The decisive check is Verification step 1:
  229 rows, class counts that sum to 229, and the P0040/P0216 classes, with step 3 clean after one commit.

## Assumptions worked past

1. **Non-engine papers are `unknown`.** About 50 papers in the sweep are not engine papers (evidence-fusion
   rules, medical imaging, bearings, power grids). R1's `nonpetrol` means "no petrol results" and would also fit
   them, but I used `unknown` ("the converted text does not say") because they name no fuel at all. The note
   says "not an engine paper". Cowork can re-class them in bulk by the note text.
2. **A spark-ignition engine with no fuel named is `petrol`.** Model and diagnosis papers that say "SI engine"
   and name no alternative fuel are `petrol`, with the note "fuel not named beyond spark ignition". A gas-fuelled
   SI engine always names its gas in these texts.
3. **Combustion mode does not change the class.** P0011 (SACI/HCCI on 87-octane gasoline) and P0049 (GDCI on
   E10/E0 gasoline) are `petrol`, with the combustion mode in the note. R1's classes are defined by fuel.
4. **Reviews are classed by the data they present.** A review that tabulates or discusses diesel, CNG or alcohol
   results next to petrol is `mixed` (for example P0017, P0034, P0046, P0207). A review that names other fuels
   only in references is `petrol`.
5. **Other non-petrol fuels.** Butanol, propanol, toluene/benzene additives at 20 %, biogas, syngas, ammonia and
   avgas were handled as follows. Butanol-only B20 (P0002) is `nonpetrol`. Blends or fuels next to gasoline are
   `mixed`. P0110 runs on 100/130 aviation gasoline: `petrol`, with the note "avgas, not road petrol".
6. **Quote length.** `evidence_quote` is the whole line, whitespace-collapsed. When the line is longer than 200
   characters and the deciding word falls after character 200, the quote is a 197-character window of that line
   starting 60 characters before the deciding word, with a leading `...`. Every quote is a substring of its line.
7. **Duplicates.** P0056 = P0008, P0130 = P0048 and P0190 = P0054 are byte-different conversions of the same
   paper. Each gets its own row with the same class.
8. **The blocker record is committed.** The header authorises `T-AUD-359.blocker.json`. R5 asks for one commit and
   step 3 asks for a clean tree, so the record goes into the same commit as the CSV, the note and the RESULT
   (20 earlier `*.blocker.json` files are tracked in this directory).

## Method

Scratch tools are outside the clone in `C:/4DApp/recheck/t359/`. `screen.py` runs the R2 keyword grep on every
paper. `abs.py` prints the title and abstract. `ctx.py` and `g.sh` print keyword and gasoline lines with line
numbers. `rec.txt` holds one decision per paper (`pid|class|line or regex[~anchor]|note`). `build.py` resolves
each line, cuts the quote and writes the CSV. Every regex anchor resolved (`unresolved []`).

## Results

`rows 229`; `petrol` 97, `unknown` 50, `mixed` 44, `nonpetrol` 38; P0040 `petrol` (E10 only, see Readiness (c)),
P0216 `mixed`. S090-S097 papers are `petrol`; S098 (P0218) is `mixed`, and its one verdict W0192 quotes the Polish
CO idle limit inside the petrol-only Group A section (detail in the RESULT).

## CODE REVIEW

- No `.py` file is touched, so the Python gates (py_compile, ruff, pyright, baseline) do not apply: `NOT RUN`, no
  code in scope.
- CSV audit (one-liner against the scratch markdown): every `evidence_quote`, less a leading `...`, is a substring
  of its whitespace-collapsed line; every quote is at most 200 characters; every class is one of the four; every
  note is non-empty → `quote/line mismatches or bad rows: 0`.
- Format: UTF-8, LF (matches `.gitattributes` `eol: lf` for the path), header as R3, rows in P#### order.
- Diff scope: only the CSV, this note, its `.blocker.json` sibling and the RESULT.

## VERIFICATION GATE

- Step 1: `rows 229` / `Counter({'petrol': 97, 'unknown': 50, 'mixed': 44, 'nonpetrol': 38})` /
  `[('P0040', 'petrol'), ('P0216', 'mixed')]`. Expected success: 229 rows, counts summing to 229 (met); P0040 not
  petrol (not met, by R1; soft blocker). Previous failure (`FileNotFoundError`) is gone.
- Step 2: `paper_id,class,evidence_line,evidence_quote,note`. Met.
- Step 3: `git status --porcelain` after the commit printed nothing. Met. Rerun after the amend that added this line.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck, screen, CSV, note, RESULT | 2026-12-10T01:37:33Z | 2026-12-10T01:46:15Z | 8.7 (522 s, `date -d` difference) | ABSENT (no context meter readable from the session) |
