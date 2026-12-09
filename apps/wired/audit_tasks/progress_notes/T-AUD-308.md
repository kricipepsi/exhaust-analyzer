# T-AUD-308 Progress Note

## Readiness Challenge
- (a) Starting state matches task: `git status --porcelain` is clean, branch is `agy/T-AUD-308` (expected per lane rule), preconditions print `checked` with no `MISSING`, and `ruling.py mapcheck 1 18` prints 18 `FAIL row` lines (P0).
- (b) Test fails for intended reason: `ruling.py mapcheck 1 18` fails on rows 1-18 because `title`, `publisher`, and `kind` are empty.
- (c) Independently derived decisive expected value compared with test: `mapcheck 1 18` requires `title` >= 10 chars, `publisher` >= 3 chars, and `kind` in `['ACADEMIC', 'OEM', 'PRIMARY_LAW', 'PRIMARY_REGULATOR', 'PRIMARY_STANDARD', 'SECONDARY', 'TRADE']`, printing `OK source_map rows 1-18: ` followed by kind counts (P1).
- (d) No contradiction or missing decision prevents implementation: R1-R4 unambiguously define formatting, fallback values, and kind precedence.
- (e) Teach-back: Populate `title`, `publisher`, and `kind` for rows 1-18 of `labs/gaslab/audit_tasks/wikiaudit/local_ruling/source_map.csv` by reading the first 60 lines (or further if needed) of each document (or its `<sha8>.txt` for PDFs). Verify that `ruling.py mapcheck 1 18` prints P1 and exits 0, and `git status --porcelain` lists only the three authorized files.

## Assumptions worked past
- Lane rules override the task's `audit-T-AUD-308` branch and git commit/log paste requirements (`agy/T-AUD-308` is expected, no git commit/push/switch/checkout).

## VERIFICATION GATE
- `ruling.py mapcheck 1 18` -> `OK source_map rows 1-18: ACADEMIC=3 SECONDARY=6 TRADE=9` (exit 0).
- `git status --porcelain` -> lists only the three files in `### Files to touch ###`.

## CODE REVIEW
- R1 Columns: Only `title`, `publisher`, and `kind` of rows 1-18 (`L0023`..`L0536`, `S054`..`S071`) were modified using Python `csv.DictWriter` with `lineterminator='\n'` and UTF-8 encoding. Rows 19-36 and all other columns/order are untouched.
- R2 Title: Formatted per `S053` (`Author, A. (year). Title. Document type, institution` as stated in each document; starting with title when no author is stated; all >= 10 characters).
- R3 Publisher: Stated as named in each document; `L0158` states no publisher in the document text and uses `not stated in the document`.
- R4 Kind: Assigned from the allowed enum (`ACADEMIC=3`, `SECONDARY=6`, `TRADE=9`), applying the later-in-list tie-breaker where applicable (`L0053` -> `SECONDARY`, `L0158` -> `SECONDARY`).

## Time
phase | start | end | minutes | context at end
impl | 2026-12-09T16:50:31Z | 2026-12-09T16:51:37Z | 1.1 | ABSENT
