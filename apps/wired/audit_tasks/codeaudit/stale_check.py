"""List crosscheck rows whose code_value or wiki_value differs from the current registers (sweep 2026-12-13)."""
import csv, glob, sys
sys.stdout.reconfigure(encoding='utf-8')
code = {}
for f in glob.glob('claims_*.csv'):
    for r in csv.DictReader(open(f, encoding='utf-8')): code[r['claim_id']] = r['value']
wiki = {}
for f in glob.glob('../labaudit/*_claims.csv') + ['../../../../labs/gaslab/audit_tasks/wikiaudit/claims.csv']:
    for r in csv.DictReader(open(f, encoding='utf-8')): wiki[r['claim_id']] = r['value']
n = 0
for f in sorted(glob.glob('crosscheck_*.csv')):
    for r in csv.DictReader(open(f, encoding='utf-8')):
        cv = code.get(r['claim_id']); wv = wiki.get(r['wiki_claim']) if r['wiki_claim'] else None
        bad = []
        if cv is not None and cv.strip() != r['code_value'].strip(): bad.append(f"code {r['code_value']!r}->{cv!r}")
        if wv is not None and wv.strip() != r['wiki_value'].strip() and not r['closing_status']: bad.append(f"wiki {r['wiki_claim']} {r['wiki_value']!r}->{wv!r}")
        if bad: n += 1; print(f[11:-4], r['claim_id'], r['verdict'], '; '.join(bad))
print('stale rows', n)
