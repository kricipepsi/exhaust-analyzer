"""T-AUD-678 D5: VINLab wiki §10.8 says euro_emission_category stays EURO_1 when the euro is unknown; the code gives None.

Neutral on the fix direction: the probe turns NOREPRO when the wiki sentence or the code changes.
Run from C:/4DApp/repo. Exit 0 and print REPRO when the defect shows; exit 1 and print NOREPRO when it does not.
"""
import sys
from pathlib import Path

sys.path.insert(0, "labs/vinlab")

import vinlab  # noqa: E402

WIKI = Path("labs/vinlab/wiki/10_decode_scope_rules.md")
VIN = "WDD1770441J098476"  # no vref.db row -> euro unknown (flag euro_unknown)

wiki_says_euro1 = "stays `EURO_1`" in WIKI.read_text(encoding="utf-8")
euro = vinlab.decode(VIN).euro_emission_category
if wiki_says_euro1 and euro is None:
    print(f"REPRO D5 {VIN} euro_emission_category=None vs wiki 10_decode_scope_rules.md §10.8 'stays EURO_1'")
    sys.exit(0)
print(f"NOREPRO D5 wiki_says_euro1={wiki_says_euro1} euro={euro}")
sys.exit(1)
