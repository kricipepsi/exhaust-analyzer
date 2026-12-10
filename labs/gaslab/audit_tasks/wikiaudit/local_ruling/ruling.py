"""Ruling stage of the local-literature sweep (T-AUD-296; C:/4DApp/external_research/local_lit/SWEEP_PLAN.md "Ruling stage").

  ruling.py [--profile papers|delta] <command> ...  `papers` reads the paper sweep (P#### ids, tier B, slices_papers.csv;
                                   T-AUD-333); the default reads the local-literature sweep.
  ruling.py slices T-AUD-<a> ...   write slices.csv: the FOUND claims whose best cited tier is A-D, split evenly over
                                   the IDs in sweep order (Cowork only)
  ruling.py build T-AUD-<n>        write RULING_T-AUD-<n>.csv (verdict columns empty) and EVIDENCE_T-AUD-<n>.md
  ruling.py check T-AUD-<n>        check a filled RULING file
  ruling.py sourcemap              write source_map.csv: the documents the non-OPEN verdicts rest on, with new S ids
                                   (title, publisher, kind left empty for a lane row; T-AUD-306)
  ruling.py mapcheck <first> <last> check source_map.csv rows first..last are filled and the frame is unchanged
  ruling.py merge YYYY-MM-DD       append the non-OPEN verdicts to ../verdicts.csv, their documents to ../sources.csv
                                   and ../sources/S###.md excerpts (Cowork only; refuses a repeat)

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
UNIT_GLOB = '*_s*.md'
SLICES = HERE / 'slices.csv'
PAPERS = False
PAPER_PATHS = Path('C:/4DApp/recheck/scratch/papers/papers_paths.txt')
PDF_TEXT = Path('C:/4DApp/recheck/scratch/locallit/text')
CLAIM_REGS = [WIKIAUDIT / 'claims.csv'] + sorted((REPO / 'apps/wired/audit_tasks/codeaudit').glob('claims_*.csv'))
FRAME = ['claim_id', 'unit', 'quantity', 'value', 'unit_of_value', 'condition']
FILL = ['verdict', 'local_id', 'quote', 'source_value', 'note']
VERDICTS = {'CONFIRMED', 'PARTLY', 'CONTRADICTED', 'OPEN'}
TIER_ORDER = 'ABCDX?'
MIN_QUOTE = 15
EVLINE = re.compile(r'^- (L\d{4}) \|.*$', re.M)
EVID = re.compile(r'- ([LP]\d{4})')


def use_papers() -> None:
    """Switch to the paper sweep (T-AUD-333): units *_p*.md, evidence ids P####, every paper tier B."""
    global SWEEP, UNIT_GLOB, SLICES, PAPERS, EVLINE, MAP
    SWEEP = Path('C:/4DApp/recheck/scratch/papers/sweep/papers-sweep-20261209')
    UNIT_GLOB, SLICES, PAPERS = '*_p*.md', HERE / 'slices_papers.csv', True
    EVLINE = re.compile(r'^- (P\d{4}) \|.*$', re.M)
    MAP = HERE / 'source_map_papers.csv'  # T-AUD-349: the local map is merged; papers get their own


def use_delta() -> None:
    """Switch to the delta sweep (T-AUD-382/385): units *_d*.md, L#### ids, slices_delta.csv; local tiers.
    T-AUD-391: its own source map (the local source_map.csv is merged; sourcemap refuses an existing file)."""
    global SWEEP, UNIT_GLOB, SLICES, MAP
    SWEEP = Path('C:/4DApp/recheck/scratch/locallit/sweep/delta-sweep-20261210')
    UNIT_GLOB, SLICES, MAP = '*_d*.md', HERE / 'slices_delta.csv', HERE / 'source_map_delta.csv'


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
    if PAPERS:  # converted peer-reviewed papers, tier B (HARMONIZATION_PLAN_20261209.md); the corpus is petrol-screened
        for ln in PAPER_PATHS.read_text(encoding='utf-8').splitlines():
            pid, path = ln.split('\t')
            out[pid] = {'path': path, 'sha8': '', 'tier': 'B', 'nonpetrol': False}
        return out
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
    for f in sorted(SWEEP.glob(UNIT_GLOB)):
        for blk in re.split(r'^## ', f.read_text(encoding='utf-8'), flags=re.M)[1:]:
            if re.search(r'^status: FOUND\b', blk, re.M):
                out.append((f.stem, blk.split('\n', 1)[0].strip(), [m.group(0) for m in EVLINE.finditer(blk)]))
    return out


def best_tier(lines: list[str], src: dict) -> str:
    ts = [src.get(EVID.match(ln).group(1), {}).get('tier', '?') for ln in lines]
    return min(ts, key=TIER_ORDER.index) if ts else '?'


def claims() -> dict:
    out = {}
    for f in CLAIM_REGS:
        for r in csv.DictReader(f.open(encoding='utf-8')):
            out[r['claim_id']] = r
    return out


def make_slices(ids: list[str]) -> int:
    if SLICES.exists():
        print(f'{SLICES.name} exists; not overwritten')
        return 2
    src = sources()
    rows = [(u, c) for u, c, lines in found_blocks() if best_tier(lines, src) in 'ABCD']
    size = -(-len(rows) // len(ids))
    with SLICES.open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['slice', 'claim_id', 'unit'])
        for i, (u, c) in enumerate(rows):
            w.writerow([ids[i // size], c, u])
    print(f'wrote {SLICES.name}: {len(rows)} claims, {len(ids)} slices of at most {size}')
    return 0


def slice_rows(task: str) -> list[dict]:
    cl = claims()
    out = []
    for r in csv.DictReader(SLICES.open(encoding='utf-8')):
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
                s = src.get(EVID.match(ln).group(1), {})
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
        cited = {EVID.match(ln).group(1) for _, ln in ev.get((r.get('unit'), cid), [])}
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


MAP = HERE / 'source_map.csv'
MAP_FIELDS = ['local_id', 'source_id', 'tier', 'nonpetrol', 'verdicts', 'path', 'title', 'publisher', 'kind']


def ruled() -> list[dict]:
    """Every row of every RULING file, slice order."""
    out = []
    for task in dict.fromkeys(r['slice'] for r in csv.DictReader(SLICES.open(encoding='utf-8'))):
        out += list(csv.DictReader((HERE / f'RULING_{task}.csv').open(encoding='utf-8')))
    return out


def next_sid(rows: list[dict]) -> int:
    return max(int(r['source_id'][1:]) for r in rows) + 1


def map_frame() -> list[dict]:
    """The source_map.csv rows as sourcemap writes them (title, publisher, kind empty); S ids follow sources.csv."""
    src = sources()
    use = Counter(r['local_id'] for r in ruled() if r['verdict'] != 'OPEN')
    have = list(csv.DictReader((WIKIAUDIT / 'sources.csv').open(encoding='utf-8')))
    n = next_sid([r for r in have if not r['url'].startswith('local:L') or r['url'][6:] not in use])
    return [{'local_id': lid, 'source_id': f'S{n + i:03d}', 'tier': src[lid]['tier'],
             'nonpetrol': 'yes' if src[lid]['nonpetrol'] else '', 'verdicts': str(use[lid]), 'path': src[lid]['path'],
             'title': '', 'publisher': '', 'kind': ''} for i, lid in enumerate(sorted(use))]


def make_map() -> int:
    """Write source_map.csv: one row per local document a non-OPEN verdict rests on; title, publisher, kind empty."""
    if MAP.exists():
        print('source_map.csv exists; not overwritten')
        return 2
    rows = map_frame()
    with MAP.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, MAP_FIELDS, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    print(f'wrote {MAP.name}: {len(rows)} documents, {rows[0]["source_id"]}-{rows[-1]["source_id"]}')
    return 0


def map_check(first: int, last: int) -> int:
    """Check source_map.csv rows first..last (1-based): frame columns unchanged, title/publisher/kind filled."""
    from check_verdicts import KINDS
    got = list(csv.DictReader(MAP.open(encoding='utf-8')))
    want = map_frame()
    fails = []
    if len(got) != len(want):
        fails.append(f'{len(got)} rows, expected {len(want)}')
    for i, (g, w) in enumerate(zip(got, want), 1):
        if any(g[k] != w[k] for k in MAP_FIELDS[:6]):
            fails.append(f'row {i} {g["local_id"]}: frame column changed')
        if first <= i <= last and (len(ws(g['title'])) < 10 or len(ws(g['publisher'])) < 3 or g['kind'] not in KINDS):
            fails.append(f'row {i} {g["local_id"]}: title (>= 10 chars), publisher (>= 3) or kind {g["kind"]!r} '
                         f'not one of {sorted(KINDS)}')
    for line in fails:
        print('FAIL', line)
    if fails:
        return 1
    c = Counter(g['kind'] for g in got[first - 1:last])
    print(f'OK source_map rows {first}-{last}: ' + ' '.join(f'{k}={c[k]}' for k in sorted(c)))
    return 0


def locate(text: str, quote: str) -> str:
    """'line N' or 'lines N-M' of the extracted text where the whitespace-collapsed quote sits."""
    lines = text.splitlines()
    for span in range(1, 6):
        for i in range(len(lines) - span + 1):
            if quote in ws(' '.join(lines[i:i + span])):
                return f'line {i + 1}' if span == 1 else f'lines {i + 1}-{i + span}'
    return ''


def merge(today: str) -> int:
    """Append the non-OPEN rulings to ../verdicts.csv and their documents to ../sources.csv + ../sources/S###.md."""
    from check_verdicts import KINDS  # one home for the kind list
    fails = [t for t in dict.fromkeys(r['slice'] for r in csv.DictReader(SLICES.open(encoding='utf-8')))
             if check(t) != 0]
    if fails:
        print('FAIL ruling files not clean: ' + ' '.join(fails))
        return 1
    smap = {r['local_id']: r for r in csv.DictReader(MAP.open(encoding='utf-8'))}
    for lid, m in smap.items():
        if not (ws(m['title']) and ws(m['publisher'])) or m['kind'] not in KINDS:
            fails.append(f'{lid}: title, publisher or kind ({m["kind"]!r}) missing or not one of {sorted(KINDS)}')
    rows = [r for r in ruled() if r['verdict'] != 'OPEN']
    fails += [f'{r["claim_id"]}: local_id {r["local_id"]} not in source_map.csv' for r in rows if r['local_id'] not in smap]
    have_v = {r['claim_id'] for r in csv.DictReader((WIKIAUDIT / 'verdicts.csv').open(encoding='utf-8'))}
    have_s = {r['source_id'] for r in csv.DictReader((WIKIAUDIT / 'sources.csv').open(encoding='utf-8'))}
    fails += [f'{r["claim_id"]}: already in verdicts.csv' for r in rows if r['claim_id'] in have_v]
    fails += [f'{m["source_id"]}: already in sources.csv' for m in smap.values() if m['source_id'] in have_s]
    src = sources()
    excerpts: dict[str, list[tuple[str, str]]] = {}
    for r in rows:
        lid, q = r['local_id'], ws(r['quote'])
        if lid not in smap:
            continue
        where = locate(doc_text(src[lid]['path'], src[lid]['sha8']), q)
        if not where:
            fails.append(f'{r["claim_id"]}: quote not located in {lid}')
        elif (where, q) not in excerpts.setdefault(lid, []):
            excerpts[lid].append((where, q))
    for line in fails:
        print('FAIL', line)
    if fails:
        return 1
    for lid, quotes in excerpts.items():
        m = smap[lid]
        origin = (f'Source: converted paper {lid} of the paper sweep (T-AUD-333; md5 in papers_map.csv), tier B.'
                  if PAPERS else
                  f'Source: local copy, local literature register {lid} (no URL; operator 2026-12-09: local literature '
                  f'first). Local tier {m["tier"]}' + (' NON-PETROL' if m['nonpetrol'] else '') + '.')
        body = [f'# {m["source_id"]} excerpt: {m["title"]}', '', origin, '',
                'Excerpt only: the lines that verdicts.csv quotes (whitespace collapsed), merged by ruling.py merge on '
                f'{today}. The full text is not redistributed here (copyright). Line numbers refer to the local file, '
                'or for a PDF to its extracted text.', '']
        body += [f'{w}: {q}' for w, q in sorted(quotes, key=lambda x: int(re.search(r'\d+', x[0]).group()))]
        (WIKIAUDIT / 'sources' / f'{m["source_id"]}.md').write_text('\n'.join(body) + '\n', encoding='utf-8',
                                                                   newline='\n')
    with (WIKIAUDIT / 'sources.csv').open('a', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        for lid in sorted(excerpts):
            m = smap[lid]
            w.writerow([m['source_id'], f'paper:{lid}' if PAPERS else f'local:{lid}', m['title'], m['publisher'], m['kind'],
                        f'sources/{m["source_id"]}.md', today])
    with (WIKIAUDIT / 'verdicts.csv').open('a', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        for r in rows:
            m = smap[r['local_id']]
            tag = f'[{"paper" if PAPERS else "local"} {r["local_id"]} tier {m["tier"]}' + (' NON-PETROL' if m['nonpetrol'] else '') + ']'
            w.writerow([r['claim_id'], r['verdict'], m['source_id'], ws(r['quote']), r['source_value'],
                        f'{tag} {r["note"]}'])
    c = Counter(r['verdict'] for r in rows)
    print(f'merged {len(rows)} verdicts (' + ' '.join(f'{k}={c[k]}' for k in sorted(c)) + f'), {len(excerpts)} sources')
    return 0


def leftovers() -> int:
    """Write LEFTOVERS.csv: the FOUND claims the local literature did not settle (OPEN rulings, and the claims
    whose best cited tier is X or none, which no slice ruled). Input to the paper sweep and the research prompts."""
    cl, src = claims(), sources()
    rows = [(r['claim_id'], r['unit'], 'OPEN', r['note']) for r in ruled() if r['verdict'] == 'OPEN']
    rows += [(c, u, 'VOID', f'best cited tier {best_tier(lines, src)}: no A-D local document')
             for u, c, lines in found_blocks() if best_tier(lines, src) not in 'ABCD']
    with (HERE / 'LEFTOVERS.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['claim_id', 'unit', 'quantity', 'value', 'unit_of_value', 'condition', 'class', 'why', 'note'])
        for cid, u, why, note in rows:
            c = cl[cid]
            w.writerow([cid, u, c['quantity'], c['value'], c['unit'], c['condition'], c['class'], why, note])
    c = Counter(r[2] for r in rows)
    print(f'wrote LEFTOVERS.csv: {len(rows)} claims, OPEN={c["OPEN"]} VOID={c["VOID"]}')
    return 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:2] == ['--profile', 'papers']:
        use_papers()
        a = a[2:]
    elif a[:2] == ['--profile', 'delta']:
        use_delta()
        a = a[2:]
    if len(a) >= 2 and a[0] == 'slices':
        sys.exit(make_slices(a[1:]))
    if a == ['leftovers']:
        sys.exit(leftovers())
    if len(a) == 3 and a[0] == 'mapcheck' and a[1].isdigit() and a[2].isdigit():
        sys.path.insert(0, str(WIKIAUDIT))
        sys.exit(map_check(int(a[1]), int(a[2])))
    if a == ['sourcemap']:
        sys.exit(make_map())
    if len(a) == 2 and a[0] == 'merge' and re.fullmatch(r'\d{4}-\d{2}-\d{2}', a[1]):
        sys.path.insert(0, str(WIKIAUDIT))
        sys.exit(merge(a[1]))
    known = {r['slice'] for r in csv.DictReader(SLICES.open(encoding='utf-8'))} \
        if SLICES.exists() else set()
    if len(a) == 2 and a[0] in ('build', 'check') and a[1] in known:
        sys.exit(build(a[1]) if a[0] == 'build' else check(a[1]))
    print(__doc__)
    sys.exit(2)
