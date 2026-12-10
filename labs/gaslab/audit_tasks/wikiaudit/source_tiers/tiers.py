"""Source tiers of the D:/4DLab `outside` documents (T-AUD-288; tiers per C:/4DApp/external_research/HARMONIZATION_PLAN_20261209.md).

  tiers.py papers T-AUD-<a> T-AUD-<b> ...  append the cited papers (external_research/papers) that any FOUND claim of
                             the local sweep cites, not yet in slices.csv, split evenly over the new IDs (Cowork only;
                             T-AUD-293). The first 107 rows (T-AUD-289..292) came from the D:/4DLab pass of T-AUD-288.
  tiers.py delta T-AUD-<a> ...   append the documents that any FOUND claim of the delta sweep (delta-sweep-20261210,
                             T-AUD-382) cites, not yet in slices.csv, split evenly over the new IDs (Cowork only; T-AUD-385)
  tiers.py build T-AUD-<n>   write the frame TIERS_T-AUD-<n>.csv (tier, reason, evidence empty)
  tiers.py check T-AUD-<n>   check a filled file: frame unchanged, tier in A-D/X, evidence verbatim in the document

Read-only on D:/4DLab. Exit 0 = OK, 1 = a FAIL line printed, 2 = usage or missing input.
"""
import csv
import hashlib
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
REGISTER = Path('C:/4DApp/external_research/local_lit/LOCAL_SOURCES.csv')
SWEEP = Path('C:/4DApp/recheck/scratch/locallit/sweep/locallit-sweep-20261209')
DELTA_SWEEP = Path('C:/4DApp/recheck/scratch/locallit/sweep/delta-sweep-20261210')
PDF_TEXT = Path('C:/4DApp/recheck/scratch/locallit/text')
FRAME = ['local_id', 'sha8', 'path', 'citations']
COLS = FRAME + ['tier', 'reason', 'evidence']
TIERS = set('ABCDX')
MIN_EVIDENCE = 15


def ws(s: str) -> str:
    return re.sub(r'\s+', ' ', s).strip()


def doc_text(path: str, sha8: str) -> str:
    p = Path(path)
    if p.suffix.lower() == '.pdf':
        p = PDF_TEXT / f'{sha8}.txt'
    return p.read_text(encoding='utf-8', errors='replace')


def found_citations(sweep: Path = SWEEP, glob: str = '*_s*.md') -> Counter:
    """Evidence lines per local_id over the FOUND claims of a sweep (default: the local sweep)."""
    cites = Counter()
    for f in sorted(sweep.glob(glob)):
        for blk in re.split(r'^## ', f.read_text(encoding='utf-8'), flags=re.M)[1:]:
            if re.search(r'^status: FOUND\b', blk, re.M):
                cites.update(re.findall(r'^- (L\d{4}) \|', blk, re.M))
    return cites


def add_papers(ids: list[str], delta: bool = False) -> int:
    have = list(csv.DictReader((HERE / 'slices.csv').open(encoding='utf-8')))
    if not ids or any(r['slice'] in ids for r in have) or len(set(ids)) != len(ids):
        print('refused: give new, distinct slice IDs')
        return 2
    seen = {r['local_id'] for r in have}
    cites = found_citations(DELTA_SWEEP, '*_d*.md') if delta else found_citations()
    rows = [r for r in csv.DictReader(REGISTER.open(encoding='utf-8'))
            if (delta or '/external_research/papers/' in r['path']) and cites[r['local_id']] and r['local_id'] not in seen]
    rows.sort(key=lambda r: (-cites[r['local_id']], r['local_id']))
    size = -(-len(rows) // len(ids))
    with (HERE / 'slices.csv').open('a', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        for i, r in enumerate(rows):
            w.writerow([ids[i // size], r['local_id'], r['sha8'], r['path'], cites[r['local_id']]])
    print(f'appended {len(rows)} documents to slices.csv, {len(ids)} slices of at most {size}')
    return 0


def slice_rows(task: str) -> list[dict]:
    return [{k: r[k] for k in FRAME} for r in csv.DictReader((HERE / 'slices.csv').open(encoding='utf-8'))
            if r['slice'] == task]


def build(task: str) -> int:
    out = HERE / f'TIERS_{task}.csv'
    rows = slice_rows(task)
    if not rows:
        print(f'no slice {task} in slices.csv')
        return 2
    if out.exists():
        print(f'{out.name} exists; not overwritten')
        return 2
    with out.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, COLS)
        w.writeheader()
        w.writerows({**r, 'tier': '', 'reason': '', 'evidence': ''} for r in rows)
    print(f'wrote {out.name}: {len(rows)} documents')
    return 0


def check(task: str) -> int:
    f = HERE / f'TIERS_{task}.csv'
    want = slice_rows(task)
    if not f.exists() or not want:
        print(f'MISSING {f.name} or slice {task}')
        return 2
    got = list(csv.DictReader(f.open(encoding='utf-8')))
    fails = []
    if [{k: r.get(k) for k in FRAME} for r in got] != want:
        fails.append('frame columns or row order differ from slices.csv')
    for r in got:
        lid = r.get('local_id')
        if r.get('tier') not in TIERS:
            fails.append(f'{lid}: tier {r.get("tier")!r} not one of A B C D X')
        if len(ws(r.get('reason') or '')) < 10:
            fails.append(f'{lid}: reason shorter than 10 characters')
        ev = ws(r.get('evidence') or '')
        if len(ev) < MIN_EVIDENCE:
            fails.append(f'{lid}: evidence shorter than {MIN_EVIDENCE} characters')
            continue
        try:
            p = Path(r['path'])
            if hashlib.sha1(p.read_bytes()).hexdigest()[:8] != r['sha8']:
                fails.append(f'{lid}: document changed since the register (sha8)')
            text = doc_text(r['path'], r['sha8'])
        except OSError as e:
            fails.append(f'{lid}: cannot read document: {e}')
            continue
        if ev not in ws(text):
            fails.append(f'{lid}: evidence not found verbatim in the document')
    for line in fails:
        print('FAIL', line)
    if fails:
        return 1
    c = Counter(r['tier'] for r in got)
    print(f'OK {task}: {len(got)} documents, ' + ' '.join(f'{t}={c[t]}' for t in 'ABCDX'))
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == 'papers':
        sys.exit(add_papers(a[1:]))
    if len(a) >= 2 and a[0] == 'delta':
        sys.exit(add_papers(a[1:], delta=True))
    known = {r['slice'] for r in csv.DictReader((HERE / 'slices.csv').open(encoding='utf-8'))}
    if len(a) == 2 and a[0] in ('build', 'check') and a[1] in known:
        sys.exit(build(a[1]) if a[0] == 'build' else check(a[1]))
    print(__doc__)
    sys.exit(2)
