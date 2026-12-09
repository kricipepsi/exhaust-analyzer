"""One source register (harmonization phase 1, T-AUD-312; C:/4DApp/external_research/HARMONIZATION_PLAN_20261209.md).

  register.py build   write ../SOURCE_REGISTER.csv: every wikiaudit source (S###) and every local document (L####)
                      with one tier, then check it
  register.py check   check ../SOURCE_REGISTER.csv: every source a verdict cites and every document the local
                      sweep cites has a tier in A-D/X

Tiers: an L document takes its T-AUD-288 tier, or the tier of an assessed copy of the same work (`?` = never
assessed). An S source that is a local copy (url local:L####) takes its document's tier when assessed; any other S
source takes the plan's tier of its kind:
PRIMARY_* and OEM -> A, ACADEMIC -> B, TRADE -> C, SECONDARY -> D. `same_work` names the first key of the same work
(an S source and its L document; a PDF and its .md conversion under external_research/papers/pdf/md/).
Exit 0 OK, 1 FAIL, 2 usage.
"""
import csv
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')
HERE = Path(__file__).resolve().parent
WIKIAUDIT = HERE.parent
sys.path.insert(0, str(WIKIAUDIT / 'local_ruling'))
import ruling  # noqa: E402  (sources(), found_blocks(): the T-AUD-296 readers)

OUT = WIKIAUDIT / 'SOURCE_REGISTER.csv'
FIELDS = ['key', 'tier', 'kind', 'title', 'same_work']
KIND_TIER = {'PRIMARY_LAW': 'A', 'PRIMARY_REGULATOR': 'A', 'PRIMARY_STANDARD': 'A', 'OEM': 'A', 'ACADEMIC': 'B',
             'TRADE': 'C', 'SECONDARY': 'D'}


def work_stem(path: str) -> str:
    """A PDF and its .md conversion share the stem: papers/pdf/<x>.pdf, papers/pdf/manual/<x>.pdf, papers/pdf/md/<x>.md."""
    p = Path(path)
    if 'external_research/papers/pdf' in path.replace('\\', '/') and p.suffix.lower() in ('.pdf', '.md'):
        return p.stem
    return ''


def build() -> int:
    loc = ruling.sources()
    reg = {r['local_id']: r for r in csv.DictReader(ruling.REGISTER.open(encoding='utf-8'))}
    rows = []
    first_of_stem: dict[str, str] = {}
    for lid in sorted(loc):
        stem = work_stem(loc[lid]['path'])
        same = first_of_stem.setdefault(stem, lid) if stem else lid
        rows.append({'key': lid, 'tier': loc[lid]['tier'], 'kind': f"local:{reg[lid]['class']}",
                     'title': loc[lid]['path'], 'same_work': '' if same == lid else same})
    work_tier: dict[str, str] = {}  # copies of one work share the assessed tier (no conflict measured, T-AUD-312)
    for r in rows:
        if r['tier'] != '?':
            work_tier.setdefault(r['same_work'] or r['key'], r['tier'])
    for r in rows:
        if r['tier'] == '?':
            r['tier'] = work_tier.get(r['same_work'] or r['key'], '?')
    first_of_l = {r['key']: (r['same_work'] or r['key']) for r in rows}
    l_tier = {r['key']: r['tier'] for r in rows}
    for s in csv.DictReader((WIKIAUDIT / 'sources.csv').open(encoding='utf-8')):
        m = re.fullmatch(r'local:(L\d{4})', s['url'])
        tier = l_tier[m.group(1)] if m and l_tier[m.group(1)] != '?' else KIND_TIER.get(s['kind'], '?')
        rows.append({'key': s['source_id'], 'tier': tier, 'kind': s['kind'], 'title': s['title'],
                     'same_work': first_of_l[m.group(1)] if m else ''})
    with OUT.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, FIELDS, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    print(f'wrote {OUT.name}: {len(rows)} sources')
    return check()


def check() -> int:
    if not OUT.exists():
        print(f'MISSING {OUT.name}')
        return 2
    tier = {r['key']: r['tier'] for r in csv.DictReader(OUT.open(encoding='utf-8'))}
    cited = {r['source_id'] for r in csv.DictReader((WIKIAUDIT / 'verdicts.csv').open(encoding='utf-8'))
             if r['source_id']}
    cited |= {re.match(r'- (L\d{4})', ln).group(1) for _, _, lines in ruling.found_blocks() for ln in lines}
    fails = sorted(k for k in cited if tier.get(k, '?') not in ('A', 'B', 'C', 'D', 'X'))
    for k in fails:
        print(f'FAIL {k}: cited but tier {tier.get(k, "missing")!r}')
    if fails:
        return 1
    from collections import Counter
    c = Counter(tier[k] for k in cited)
    print(f'OK {OUT.name}: {len(tier)} sources; cited {len(cited)} all tiered: '
          + ' '.join(f'{t}={c[t]}' for t in 'ABCDX'))
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['build']:
        sys.exit(build())
    if a == ['check']:
        sys.exit(check())
    print(__doc__)
    sys.exit(2)
