"""One fact register (harmonization phase 2, T-AUD-313; C:/4DApp/external_research/HARMONIZATION_PLAN_20261209.md).

  facts.py build   write ../FACTS.csv (one row per fact) and ../FACT_MEMBERS.csv (one row per claim), then check them
  facts.py check   rebuild in memory and compare with both files; check every link names a domain register claim;
                   check every code claim of the six domain classes is in exactly one fact

Members: every claim of the code registers (codeaudit/claims_*.csv) and the wiki registers (labaudit/*_wiki_claims.csv,
wikiaudit/claims.csv) whose class is not NON_DOMAIN. Two claims are one fact when one names the other in `same_as`, or
a crosscheck row with verdict MATCH or MISMATCH joins its `claim_id` to its `wiki_claim` (transitive, union-find).
Facts are numbered F0001... in the order of their smallest member claim_id.
Status (first import): CONFIRMED, PARTLY, CONTRADICTED stay; CITATION_WRONG, UNSOURCED -> OPEN; no verdict -> OPEN;
members that disagree -> OPEN with note `verdicts disagree` (fail-closed). Phase 3 (T-AUD-314): a fact with no
verdict whose members are all INTERNAL_PARAMETER -> DESIGN_PARAMETER.
Phase 5 (T-AUD-315): a Cowork ruling in ../RULINGS.csv sets the status last. A ruling names one member claim
(`anchor`), because fact ids renumber when the registers change; two rulings on one fact, an unknown anchor, a status
outside RULING_STATUSES, an empty `row` or `note`, or a CONTRADICTED or PARTLY ruling with no `fix_value` FAIL.
Exit 0 OK, 1 FAIL, 2 usage.
"""
import csv
import io
import sys
from collections import Counter
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')  # pyright: ignore[reportAttributeAccessIssue]  (stdout is a TextIOWrapper)
HERE = Path(__file__).resolve().parent
WIKIAUDIT = HERE.parent
REPO = WIKIAUDIT.parents[3]
CODEAUDIT = REPO / 'apps/wired/audit_tasks/codeaudit'
LABAUDIT = REPO / 'apps/wired/audit_tasks/labaudit'

CODE_REGISTERS = sorted(CODEAUDIT.glob('claims_*.csv'))
WIKI_REGISTERS = sorted(LABAUDIT.glob('*_wiki_claims.csv')) + [WIKIAUDIT / 'claims.csv']
CROSSCHECKS = sorted(CODEAUDIT.glob('crosscheck_*.csv'))
VERDICTS = WIKIAUDIT / 'verdicts.csv'
FACTS = WIKIAUDIT / 'FACTS.csv'
MEMBERS = WIKIAUDIT / 'FACT_MEMBERS.csv'
RULINGS = WIKIAUDIT / 'RULINGS.csv'
RULING_FIELDS = ['anchor', 'status', 'fix_value', 'dispute', 'row', 'note']
RULING_STATUSES = {'CONFIRMED', 'PARTLY', 'CONTRADICTED', 'DESIGN_PARAMETER', 'OPEN'}

FACT_FIELDS = ['fact_id', 'n_claims', 'n_code', 'classes', 'conflict', 'verdicts', 'status', 'note']
MEMBER_FIELDS = ['claim_id', 'fact_id', 'register', 'class']
DOMAIN_CLASSES = {'LEGAL_LIMIT', 'PHYSICAL_CONSTANT', 'ANALYSER_SPEC', 'TYPICAL_RANGE', 'DIAGNOSTIC_THRESHOLD',
                  'RULE_OF_THUMB'}
STATUS_OF = {'CONFIRMED': 'CONFIRMED', 'PARTLY': 'PARTLY', 'CONTRADICTED': 'CONTRADICTED',
             'CITATION_WRONG': 'OPEN', 'UNSOURCED': 'OPEN'}


def read(path: Path) -> list[dict[str, str]]:
    with path.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def render(fields: list[str], rows: list[dict[str, str]]) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fields, lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def assemble() -> tuple[str, str, dict[str, str], list[str]]:
    """Return (FACTS.csv text, FACT_MEMBERS.csv text, domain code claim_id -> class, R2 FAIL lines)."""
    claims: dict[str, dict[str, str]] = {}  # claim_id -> {register, class, same_as, code}
    known: set[str] = set()  # every register claim, NON_DOMAIN included
    for path in CODE_REGISTERS + WIKI_REGISTERS:
        code = path in CODE_REGISTERS
        for r in read(path):
            known.add(r['claim_id'])
            if r['class'] != 'NON_DOMAIN':
                claims[r['claim_id']] = {'register': path.name, 'class': r['class'], 'same_as': r['same_as'],
                                         'code': 'y' if code else ''}
    parent = {c: c for c in claims}

    def find(c: str) -> str:
        while parent[c] != c:
            parent[c] = parent[parent[c]]
            c = parent[c]
        return c

    def union(a: str, b: str) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[max(ra, rb)] = min(ra, rb)

    fails: list[str] = []

    def linkable(cid: str, where: str) -> bool:
        if cid in claims:
            return True
        fails.append(f"FAIL {where}: {cid} is {'NON_DOMAIN' if cid in known else 'in no register'}")
        return False

    for cid, c in sorted(claims.items()):
        if c['same_as'] and linkable(c['same_as'], f"{c['register']} {cid} same_as"):
            union(cid, c['same_as'])
    mismatches: list[tuple[str, str]] = []
    for path in CROSSCHECKS:
        for r in read(path):
            if r['verdict'] not in ('MATCH', 'MISMATCH'):
                continue
            where = f"{path.name} {r['claim_id']}"
            ok = linkable(r['claim_id'], f'{where} claim_id')
            if linkable(r['wiki_claim'], f'{where} wiki_claim') and ok:
                union(r['claim_id'], r['wiki_claim'])
                if r['verdict'] == 'MISMATCH':
                    mismatches.append((r['claim_id'], r['wiki_claim']))

    groups: dict[str, list[str]] = {}
    for cid in sorted(claims):
        groups.setdefault(find(cid), []).append(cid)
    fact_of: dict[str, str] = {}
    ordered = sorted(groups.values(), key=lambda m: m[0])  # members are sorted, so m[0] is the smallest claim_id
    for n, members in enumerate(ordered, 1):
        for cid in members:
            fact_of[cid] = f'F{n:04d}'
    verdict = {r['claim_id']: r['verdict'] for r in read(VERDICTS)}
    ruling: dict[str, dict[str, str]] = {}  # fact_id -> RULINGS.csv row
    for r in read(RULINGS) if RULINGS.exists() else []:
        where = f"RULINGS.csv {r['anchor']}"
        if r['anchor'] not in fact_of:
            fails.append(f'FAIL {where}: anchor is in no fact')
        elif fact_of[r['anchor']] in ruling:
            fails.append(f"FAIL {where}: {fact_of[r['anchor']]} already ruled by {ruling[fact_of[r['anchor']]]['anchor']}")
        elif r['status'] not in RULING_STATUSES or not r['row'].strip() or not r['note'].strip():
            fails.append(f'FAIL {where}: status not in RULING_STATUSES, or row or note empty')
        elif r['status'] in ('CONTRADICTED', 'PARTLY') and not r['fix_value'].strip():
            fails.append(f"FAIL {where}: {r['status']} needs fix_value")
        else:
            ruling[fact_of[r['anchor']]] = r

    fact_rows = []
    member_rows = []
    for n, members in enumerate(ordered, 1):
        fid = f'F{n:04d}'
        voted = {c: verdict[c] for c in members if c in verdict}
        mapped = {STATUS_OF.get(v, 'OPEN') for v in voted.values()}
        status, note = 'OPEN', ''
        if len(mapped) == 1:
            status = mapped.pop()
        elif mapped:
            note = 'verdicts disagree'
        classes = {claims[c]['class'] for c in members}
        if not voted and classes == {'INTERNAL_PARAMETER'}:  # phase 3 routing (T-AUD-314): no outside truth exists
            status, note = 'DESIGN_PARAMETER', 'INTERNAL_PARAMETER only: a design value; calibrate on case data (phase 6)'
        if fid in ruling:  # phase 5 (T-AUD-315): Cowork's ruling decides last
            status, note = ruling[fid]['status'], f"ruled {ruling[fid]['row']} (RULINGS.csv {ruling[fid]['anchor']})"
        fact_rows.append({
            'fact_id': fid,
            'n_claims': str(len(members)),
            'n_code': str(sum(1 for c in members if claims[c]['code'])),
            'classes': '|'.join(sorted({claims[c]['class'] for c in members})),
            'conflict': ' '.join(sorted({f'{a}={b}' for a, b in mismatches if fact_of[a] == fid})),
            'verdicts': ' '.join(sorted(f'{c}={v}' for c, v in voted.items())),
            'status': status,
            'note': note,
        })
        member_rows += [{'claim_id': c, 'fact_id': fid, 'register': claims[c]['register'],
                         'class': claims[c]['class']} for c in members]
    domain_code = {c: v['class'] for c, v in claims.items() if v['code'] and v['class'] in DOMAIN_CLASSES}
    return render(FACT_FIELDS, fact_rows), render(MEMBER_FIELDS, member_rows), domain_code, fails


def build() -> int:
    facts, members, _, _ = assemble()
    FACTS.write_bytes(facts.encode('utf-8'))
    MEMBERS.write_bytes(members.encode('utf-8'))
    print(f'wrote {FACTS.name} and {MEMBERS.name}')
    return check()


def check() -> int:
    facts, members, domain_code, fails = assemble()
    for path, text in ((FACTS, facts), (MEMBERS, members)):
        if not path.exists():
            fails.append(f'FAIL {path.name} is missing')
        elif path.read_bytes() != text.encode('utf-8'):
            fails.append(f'FAIL {path.name} differs from a rebuild')
    seen = Counter(r['claim_id'] for r in read(MEMBERS)) if MEMBERS.exists() else Counter()
    for cid in sorted(domain_code):
        if seen[cid] != 1:
            fails.append(f'FAIL {cid} ({domain_code[cid]}) is in FACT_MEMBERS.csv {seen[cid]} times, not once')
    if fails:
        print('\n'.join(fails))
        return 1
    fact_rows = list(csv.DictReader(io.StringIO(facts)))
    status = Counter(r['status'] for r in fact_rows)
    per = ', '.join(f'{s} {status[s]}' for s in sorted(status))
    print(f'OK facts: {len(fact_rows)} facts, {sum(seen.values())} claims; domain code claims {len(domain_code)} '
          f'each in one fact; status {per}')
    return 0


def main(argv: list[str]) -> int:
    if len(argv) != 2 or argv[1] not in ('build', 'check'):
        print('usage: facts.py build|check')
        return 2
    return build() if argv[1] == 'build' else check()


if __name__ == '__main__':
    sys.exit(main(sys.argv))
