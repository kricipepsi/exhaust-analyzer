# REVIEW T-GASA-22 — thermal NO onset 1370 °C → 1800 K (inline, Cowork, tier 1)

**Verdict: ACCEPT 2026-12-08.** Operator ruling 2026-12-08 ("ok go with 1800K") on the DISPUTE raised from the
paper-vs-wiki check (`C:/4DApp/external_research/papers/PAPER_WIKI_CHECK_20261208.md`).

## Change (3 lines, 5 register claims)
- `wiki/02_combustion_foundations.md:48` (W0076, W0077): ~2500 °F (~1370 °C) → ~1800 K (~1500 °C).
- `wiki/03_five_gases_reference.md:114` (W0220, W0221): "requires peak temperatures > ~2500 °F (~1370 °C)" →
  "becomes significant above ~1800 K (~1500 °C) peak temperature and rises steeply with temperature".
- `wiki/05_fault_atlas_part_a.md:95` (W0459): "exceed ~2500 °F" → "exceed ~1800 K (~1500 °C)".

## Evidence
- Sufe & Sroka, Appl. Sci. 2026, 16, 3285 (petrol SI), md line 469, verbatim (check_quotes OK): "At high combustion
  temperatures typically above 1800 K, molecular nitrogen reacts with atomic oxygen to form nitric oxide".
- arXiv 2410.18424 md line 72 gives "above 2000 K"; 1800 K is the lower edge. Old value 1643 K is below both.
- Not added: peak burned-gas range 2200-2700 K (training knowledge only; needs a primary-source quote first).

## Checks
- `grep -rn -E "2500 ?°F|1370" labs/gaslab/wiki` → no hit after the edit.
- No code or test reads the value (grep of *.py for 1370 °C / 2500 °F / thermal NO: no live hit).
- Impact sweep, out of scope → T-GASA-23: `labs/obdlab/research/chunks/delta-relations/07_gas-transition-matrix-2speed.md:39`
  and `Vault/labs/obdlab/wiki/delta-relations/07_gas-transition-matrix-2speed.md:39` ("past 1370 °C"), and the
  `Vault/labs/gaslab/wiki/` copies (02:39, 03:105, 05:86; Vault is the 2026-07-19 published snapshot). Research
  answers (`v3/research/`, `labs/comlab/research/`) are sources and stay as written.
