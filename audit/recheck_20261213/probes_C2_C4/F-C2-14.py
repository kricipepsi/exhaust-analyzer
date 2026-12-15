"""F-C2-14: lambda_chem must implement the formula the wiki prints (labs/gaslab/wiki/02_combustion_foundations.md:66-73)."""
from __future__ import annotations

from gaslab.brettschneider import lambda_chem
from gaslab.contracts import GasReading

K1, HCV, OCV = 0.0006, 1.7261, 0.0175  # the wiki's printed constants


def wiki_lambda4(hc, co, co2, o2):
    water = HCV / 4 * 3.5 / (3.5 + co / co2) - OCV / 2
    return (co2 + co / 2 + o2 + water * (co2 + co)) / ((1 + HCV / 4 - OCV / 2) * (co2 + co + K1 * hc))


for v in ((20, 0.2, 15.0, 0.2, 50), (400, 1.0, 13.0, 0.3, 50), (450, 0.7, 11.5, 2.3, 25)):
    code = lambda_chem(GasReading(hc=v[0], co=v[1], co2=v[2], o2=v[3], nox=v[4]))
    printed = wiki_lambda4(*v[:4])
    print(f"R{v}: code {code:.4f} printed-wiki {printed:.4f} |diff| {abs(code - printed):.4f}")
