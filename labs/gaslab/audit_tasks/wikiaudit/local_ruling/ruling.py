"""Ruling stage of the local-literature sweep (T-AUD-296; C:/4DApp/external_research/local_lit/SWEEP_PLAN.md "Ruling stage").

  ruling.py slices T-AUD-<a> ...   write slices.csv: the FOUND claims whose best cited tier is A-D, split evenly over
                                   the IDs in sweep order (Cowork only)
  ruling.py build T-AUD-<n>        write RULING_T-AUD-<n>.csv (verdict columns empty) and EVIDENCE_T-AUD-<n>.md
  ruling.py check T-AUD-<n>        check a filled RULING file

A FOUND line of the sweep is Haiku's search log, not a verdict. The implementer rules each claim against the cited
documents; Cowork merges the accepted files into verdicts.csv and sources.csv later. Tiers come from
../source_tiers/TIERS_*.csv; `own`, `ai_report` and `empty` register classes are X. Exit 0 OK, 1 FAIL, 2 usage.
"""
import csv
import re
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
WIKIAUDIT = HERE.parent
REPO = HERE.parents[4]
REGISTER = Path('C:/4DApp/external_research/local_lit/LOCAL_SOURCES.csv')
SWEEP = Path('C:/4DApp/recheck/scratch/locallit/sweep/locallit-sweep-20261209')
PDF_TEXT = Path('C:/4DApp/recheck/scratch/locallit/text')
CLAIM_REGS = [WIKIAUDIT / 'claims.csv'] + sorted((REPO / 'apps/wired/audit_tasks/codeaudit').glob('claims_*.csv'))
FRAME = ['claim_id', 'unit', 'quantity', 'value', 'unit_of_value', 'condition']
FILL = ['verdict', 'local_id', 'quote', 'source_value', 'note']
VERDICTS = {'CONFIRMED', 'PARTLY', 'CONTRADICTED', 'OPEN'}
TIER_ORDER = 'ABCDX?'
MIN_QUOTE = 15
EVLINE = re.compile(r'^- (L\d{4}) \|.*$', re.M)


def ws(s: str) -> str:
    return re.sub(r'\s+', ' ', s).strip()


def doc_text(path: str, sha8: str) -> str:
    p = Path(path)
    if p.suffix.lower() == '.pdf':
        p = PDF_TEXT / f'{sha8}.txt'
    return p.read_text(encoding='utf-8', errors='replace')


def sources() -> dict:
    """local_id -> {path, sha8, tier, nonpetrol}."""
    out = {}
    for r in csv.DictReader(REGISTER.open(encoding='utf-8')):
        x = r['class'] in ('own', 'ai_report', 'empty')
        out[r['local_id']] = {'path': r['path'], 'sha8': r['sha8'], 'tier': 'X' if x else '?', 'nonpetrol': False}
    for f in sorted((WIKIAUDIT / 'source_tiers').glob('TIERS_T-AUD-*.csv')):
        for r in csv.DictReader(f.open(encoding='utf-8')):
            out[r['local_id']]['tier'] = r['tier']
            out[r['local_id']]['nonpetrol'] = r['reason'].startswith('NON-PETROL')
    return out


def found_blocks() -> list[tuple[str, str, list[str]]]:
    """(sweep unit, claim id, evidence lines) for every FOUND claim, in sweep order."""
    out = []
    for f in sorted(SWEEP.glob('*_s*.md')):
        for blk in re.split(r'^## ', f.read_text(encoding='utf-8'), flags=re.M)[1:]:
            if re.search(r'^status: FOUND\b', blk, re.M):
                out.append((f.stem, blk.split('\n', 1)[0].strip(), [m.group(0) for m in EVLINE.finditer(blk)]))
    return out


def best_tier(lines: list[str], src: dict) -> str:
    ts = [src.get(re.match(r'- (L\d{4})', ln).group(1), {}).get('tier', '?') for ln in lines]
    return min(ts, key=TIER_ORDER.index) if ts else '?'


def claims() -> dict:
    out = {}
    for f in CLAIM_REGS:
        for r in csv.DictReader(f.open(encoding='utf-8')):
            out[r['claim_id']] = r
    return out


def make_slices(ids: list[str]) -> int:
    if (HERE / 'slices.csv').exists():
        print('slices.csv exists; not overwritten')
        return 2
    src = sources()
    rows = [(u, c) for u, c, lines in found_blocks() if best_tier(lines, src) in 'ABCD']
    size = -(-len(rows) // len(ids))
    with (HERE / 'slices.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['slice', 'claim_id', 'unit'])
        for i, (u, c) in enumerate(rows):
            w.writerow([ids[i // size], c, u])
    print(f'wrote slices.csv: {len(rows)} claims, {len(ids)} slices of at most {size}')
    return 0


def slice_rows(task: str) -> list[dict]:
    cl = claims()
    out = []
    for r in csv.DictReader((HERE / 'slices.csv').open(encoding='utf-8')):
        if r['slice'] == task:
            c = cl[r['claim_id']]
            out.append({'claim_id': r['claim_id'], 'unit': r['unit'], 'quantity': c['quantity'], 'value': c['value'],
                        'unit_of_value': c['unit'], 'condition': c['condition']})
    return out


def evidence(task: str, src: dict) -> dict:
    """(unit, claim_id) -> usable evidence lines (tier A-D), each with its tier."""
    want = {(r['unit'], r['claim_id']) for r in slice_rows(task)}
    out = {}
    for u, c, lines in found_blocks():
        if (u, c) in want:
            keep = []
            for ln in lines:
                s = src.get(re.match(r'- (L\d{4})', ln).group(1), {})
                if s.get('tier') in ('A', 'B', 'C', 'D'):
                    keep.append((s['tier'] + (' NON-PETROL' if s['nonpetrol'] else ''), ln))
            out[(u, c)] = keep
    return out


def build(task: str) -> int:
    rows = slice_rows(task)
    out = HERE / f'RULING_{task}.csv'
    if not rows or out.exists():
        print(f'no slice {task}, or {out.name} exists')
        return 2
    src = sources()
    ev = evidence(task, src)
    with out.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, FRAME + FILL)
        w.writeheader()
        w.writerows({**r, **dict.fromkeys(FILL, '')} for r in rows)
    with (HERE / f'EVIDENCE_{task}.md').open('w', encoding='utf-8', newline='\n') as f:
        f.write(f'# Evidence for {task} (generated by ruling.py build; read-only)\n\n')
        for r in rows:
            f.write(f"## {r['claim_id']}: {r['quantity']} = {r['value']} {r['unit_of_value']} ({r['condition']})\n")
            for tier, ln in ev.get((r['unit'], r['claim_id']), []):
                f.write(f'[tier {tier}] {ln}\n')
            f.write('\n')
    print(f'wrote {out.name} and EVIDENCE_{task}.md: {len(rows)} claims')
    return 0


def check(task: str) -> int:
    f = HERE / f'RULING_{task}.csv'
    want = slice_rows(task)
    if not f.exists() or not want:
        print(f'MISSING {f.name} or slice {task}')
        return 2
    got = list(csv.DictReader(f.open(encoding='utf-8')))
    src = sources()
    ev = evidence(task, src)
    fails = []
    if [{k: r.get(k) for k in FRAME} for r in got] != want:
        fails.append('frame columns or row order differ from slices.csv')
    for r in got:
        cid, v = r.get('claim_id'), r.get('verdict')
        if v not in VERDICTS:
            fails.append(f'{cid}: verdict {v!r} not one of {sorted(VERDICTS)}')
            continue
        if len(ws(r.get('note') or '')) < 10:
            fails.append(f'{cid}: note shorter than 10 characters')
        if v == 'OPEN':
            continue
        lid = r.get('local_id') or ''
        cited = {re.match(r'- (L\d{4})', ln).group(1) for _, ln in ev.get((r.get('unit'), cid), [])}
        if lid not in cited:
            fails.append(f'{cid}: local_id {lid!r} is not a tier A-D evidence document of this claim')
            continue
        s = src[lid]
        if v in ('CONFIRMED', 'CONTRADICTED') and (s['tier'] == 'D' or s['nonpetrol']):
            fails.append(f'{cid}: {v} needs a tier A-C petrol source; {lid} is tier {s["tier"]}'
                         + (' NON-PETROL' if s['nonpetrol'] else '') + ' (use PARTLY or OPEN)')
        if not ws(r.get('source_value') or ''):
            fails.append(f'{cid}: source_value empty')
        q = ws(r.get('quote') or '')
        if len(q) < MIN_QUOTE:
            fails.append(f'{cid}: quote shorter than {MIN_QUOTE} characters')
            continue
        try:
            text = doc_text(s['path'], s['sha8'])
        except OSError as e:
            fails.append(f'{cid}: cannot read {lid}: {e}')
            continue
        if q not in ws(text):
            fails.append(f'{cid}: quote not found verbatim in {lid}')
    for line in fails:
        print('FAIL', line)
    if fails:
        return 1
    c = Counter(r['verdict'] for r in got)
    print(f'OK {task}: {len(got)} claims, ' + ' '.join(f'{k}={c[k]}' for k in ('CONFIRMED', 'PARTLY', 'CONTRADICTED', 'OPEN')))
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) >= 2 and a[0] == 'slices':
        sys.exit(make_slices(a[1:]))
    known = {r['slice'] for r in csv.DictReader((HERE / 'slices.csv').open(encoding='utf-8'))} \
        if (HERE / 'slices.csv').exists() else set()
    if len(a) == 2 and a[0] in ('build', 'check') and a[1] in known:
        sys.exit(build(a[1]) if a[0] == 'build' else check(a[1]))
    print(__doc__)
    sys.exit(2)
