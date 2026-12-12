"""Check one T-AUD-566 slice ruling (rows T-AUD-594..599).

  check_slice_566.py <T-AUD-ID> <slice>

Reads apps/wired/audit_tasks/results/T-AUD-566_open_slices.csv and ../RULINGS.csv. Checks that every fact of the
slice has exactly one RULINGS.csv row written by the ID, on one of its anchors (`facts.py` allows one ruling per fact), with a known status, and that every non-OPEN row quotes a
library file: the note holds `C:/4DApp/library/<path>:<line>` and a double-quoted text of at least 15 characters that
occurs in that file (whitespace and case folded). Exit 0 OK, 1 FAIL, 2 usage.
"""
import csv
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
WIKIAUDIT = HERE.parent
REPO = HERE.parents[4]
SLICES = REPO / 'apps/wired/audit_tasks/results/T-AUD-566_open_slices.csv'
LIBRARY = Path('C:/4DApp/library')
STATUSES = {'CONFIRMED', 'PARTLY', 'CONTRADICTED', 'DESIGN_PARAMETER', 'OPEN'}
CITE = re.compile(r'C:/4DApp/library/([^"\n]+?\.\w+):(\d+)')
QUOTE = re.compile(r'"([^"]{15,})"')


def fold(text: str) -> str:
    return re.sub(r'\s+', ' ', text).strip().lower()


def main(argv: list[str]) -> int:
    if len(argv) != 3 or not argv[2].isdigit():
        print(__doc__)
        return 2
    row_id, slice_no = argv[1], argv[2]
    slice_rows = [r for r in csv.DictReader(open(SLICES, encoding='utf-8')) if r['slice'] == slice_no]
    if not slice_rows:
        print(f'FAIL no anchors in slice {slice_no}')
        return 2
    fact_of = {r['anchor']: r['fact'] for r in slice_rows}
    facts = list(dict.fromkeys(r['fact'] for r in slice_rows))
    rulings = [r for r in csv.DictReader(open(WIKIAUDIT / 'RULINGS.csv', encoding='utf-8')) if r['row'] == row_id]
    errors = []
    by_fact: dict[str, list[dict]] = {}
    for r in rulings:
        if r['anchor'] not in fact_of:
            errors.append(f"{r['anchor']}: ruled by {row_id} but not in slice {slice_no}")
            continue
        by_fact.setdefault(fact_of[r['anchor']], []).append(r)
    counts: dict[str, int] = {}
    for f in facts:
        rows = by_fact.get(f, [])
        if len(rows) != 1:
            errors.append(f'{f}: {len(rows)} RULINGS rows by {row_id}, want 1 (on one of its anchors)')
            continue
        r = rows[0]
        a = r['anchor']
        status = r['status']
        counts[status] = counts.get(status, 0) + 1
        if status not in STATUSES:
            errors.append(f'{a}: unknown status {status!r}')
            continue
        if status in ('OPEN', 'DESIGN_PARAMETER'):
            continue
        cite, quote = CITE.search(r['note']), QUOTE.search(r['note'])
        if not cite or not quote:
            errors.append(f'{a}: {status} needs a C:/4DApp/library/<path>:<line> cite and a quote of 15+ characters')
            continue
        path = LIBRARY / cite.group(1)
        if not path.is_file():
            errors.append(f'{a}: cited file missing: {path}')
            continue
        if fold(quote.group(1)) not in fold(path.read_text(encoding='utf-8', errors='replace')):
            errors.append(f'{a}: quote not found in {cite.group(1)}')
    for e in errors:
        print('FAIL', e)
    summary = ' '.join(f'{k}={v}' for k, v in sorted(counts.items()))
    if errors:
        print(f'FAIL slice {slice_no}: {len(errors)} error(s); {summary}')
        return 1
    print(f'OK slice {slice_no}: {len(facts)} facts; {summary}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
