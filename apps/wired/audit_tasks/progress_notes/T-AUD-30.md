# T-AUD-30 — COMLab code ↔ wiki, slice 1 of 7 (`CK0002`–`CK0286`)

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-30` (expected per lane rule), `git status --porcelain` clean at initial start, 186 `RULE` rows with `claim_id <= CK0286`, all preconditions present (`checked`).
- (b) Test fails for intended reason: `crosscheck.py check` reports 1303 `verdict 'RULE'` errors and 0 other `ERROR` lines.
- (c) Independently derived decisive expected value compared with test: 1303 total `RULE` rows minus 186 slice `RULE` rows = 1117 remaining `RULE` rows; baseline matches 1303.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: Rule the 186 `RULE` rows from `CK0002` to `CK0286` in `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` against the wiki registers and `wiki_claims_closing.csv`, modifying only `wiki_claim`, `wiki_value`, `verdict`, and `note` on those rows. The decisive check is `crosscheck.py check` reporting 1117 `RULE` errors and 0 other errors, and `git diff` showing only those 186 `RULE` rows (`CK0002` to `CK0286`) changed.

## Assumptions worked past
- Lane rule overrides: working on `agy/T-AUD-30` instead of `fix/T-AUD-30`; no `git commit`, `git push`, `git switch`, or `git checkout`; Python is `C:/4DApp/.venv/Scripts/python.exe`.

## Rulings (186 P2 rows)

Verdict counts: `MATCH`: 79, `INTERNAL`: 57, `CODE_ONLY`: 43, `MISMATCH`: 7 (total 186). R5 re-check of the 90 first-run `MATCH` rows: 79 `kept`, 11 `changed` (8 `INTERNAL`, 3 `CODE_ONLY`).

| claim_id | code_value | wiki_claim | wiki_value | verdict | rechecked |
|---|---|---|---|---|---|
| CK0002 | ≤ -10.0 % | CW0429 | ≤ −10 | MATCH | kept |
| CK0003 | ≥ +10.0 % | CW0431 | ≥ +10 | MATCH | kept |
| CK0004 | ≤ -10.0 % | CW0435 | ≤ −10 | MATCH | kept |
| CK0005 | ≥ +15.0 % | CW0430 | +15 … +25 | MATCH | kept |
| CK0006 | ≤ +5.0 % | CW0432 | 0 … +5 | MATCH | kept |
| CK0007 | ≤ +8.0 % | CW0434 | 0 … +8 | MATCH | kept |
| CK0008 | ≤ -12.0 % | CW0436 | ≤ −12 | MATCH | kept |
| CK0009 | |trim| ≤ 5.0 % | CW0437 | ≈ 0 | MISMATCH | - |
| CK0010 | ≥ +100 ppm | CW0438 | ≥ +100 | MATCH | kept |
| CK0011 | ≤ -50 ppm | CW0441 | ≤ −50 | MATCH | kept |
| CK0012 | ≥ 2.5 % vol | CW0444 | ≥ ~2.5 | MATCH | kept |
| CK0013 | ≥ +800 ppm | CW0445 | ≥ +800 | MATCH | kept |
| CK0014 | ≥ +0.05 - | CW0448 | ≥ +0.05 | MATCH | kept |
| CK0015 | ≈ -20.0 % | CW0424 | ≈ −20 | MATCH | kept |
| CK0016 | ≥ 14.0 % vol | W0292 | 14–18 | MATCH | kept |
| CK0017 | ≤ 18.0 % vol | W0292 | 14–18 | MATCH | kept |
| CK0018 | ≤ 6.0 % vol | W0287 | > 6 | MATCH | kept |
| CK0019 | 0.92 - | CW0452 | 0.92 | MATCH | kept |
| CK0020 | 0.70 - | CW0453 | 0.70 | MATCH | kept |
| CK0024 | 10000.0 ppm per % vol |  |  | CODE_ONLY | - |
| CK0025 | 10000.0 ppm per % vol |  |  | CODE_ONLY | - |
| CK0027 | ≥ 20.0 % |  |  | CODE_ONLY | - |
| CK0028 | ≥ 10.0 % |  |  | CODE_ONLY | - |
| CK0029 | > 2.0 % vol |  |  | CODE_ONLY | - |
| CK0030 | > 1.05 - |  |  | CODE_ONLY | - |
| CK0031 | 4.5 - |  |  | INTERNAL | - |
| CK0032 | 1.2 - |  |  | INTERNAL | - |
| CK0033 | 6.0 - |  |  | INTERNAL | - |
| CK0034 | 0.8 - |  |  | INTERNAL | - |
| CK0035 | 10000.0 ppm per % vol |  |  | CODE_ONLY | - |
| CK0036 | 4.0 count |  |  | INTERNAL | - |
| CK0039 | 0.65 % vol |  |  | CODE_ONLY | - |
| CK0040 | 0.15 % vol |  |  | CODE_ONLY | - |
| CK0041 | 250.0 ppm |  |  | CODE_ONLY | - |
| CK0042 | 0.70 - |  |  | INTERNAL | - |
| CK0043 | 0.30 - |  |  | INTERNAL | - |
| CK0045 | 0.4 V | OW0134 | 0.10 – 0.40 | MATCH | kept |
| CK0046 | 0.5 V | OW0138 | 0.50 | MATCH | kept |
| CK0047 | 0.950 - | OW0143 | ≈ 0.95 | MATCH | kept |
| CK0048 | 1.000 - |  |  | INTERNAL | - |
| CK0050 | ≤ -40.0 °C | CW0106 | ≤ −40 | MATCH | kept |
| CK0051 | ≥ 100.0 % | CW0108 | ≥ 100 | MATCH | kept |
| CK0052 | |Δ| ≥ 25.0 % | CW0089 | >±25 | MATCH | kept |
| CK0053 | ≤ 5.0 % | CW0110 | ≤ ±5 | MATCH | kept |
| CK0054 | 0.80 - |  |  | INTERNAL | changed |
| CK0056 | 0.70 - | CW0375 | ≳ 0.80 | MISMATCH | - |
| CK0057 | 0.80 - | CW0378 | 0.80 | MATCH | kept |
| CK0058 | 0.02 - | CW0379 | 0.02 | MATCH | kept |
| CK0059 | 1e-9 - |  |  | INTERNAL | - |
| CK0060 | 0.60 - |  |  | INTERNAL | - |
| CK0061 | 1.0 - |  |  | INTERNAL | - |
| CK0062 | 0.80 - |  |  | INTERNAL | changed |
| CK0063 | 0.60 - |  |  | INTERNAL | - |
| CK0064 | 0.90 - |  |  | INTERNAL | - |
| CK0065 | 0.75 - |  |  | INTERNAL | - |
| CK0066 | 5.0 % | CW0110 | ≤ ±5 | MATCH | kept |
| CK0068 | 0.80 - |  |  | INTERNAL | changed |
| CK0069 | 0.50 - |  |  | INTERNAL | changed |
| CK0070 | 25.0 % | CW0089 | >±25 | MATCH | kept |
| CK0071 | 0.80 - |  |  | INTERNAL | changed |
| CK0072 | < 0.97 - | W0112 | < 0.97 | MATCH | kept |
| CK0073 | > 1.03 - | W0111 | > 1.03 | MATCH | kept |
| CK0074 | 0.80 - |  |  | INTERNAL | changed |
| CK0075 | 0.80 - |  |  | INTERNAL | changed |
| CK0076 | 0.80 - |  |  | INTERNAL | changed |
| CK0077 | > 15.0 % | CW0104 | > +15 | MATCH | kept |
| CK0078 | 0.70 - |  |  | CODE_ONLY | - |
| CK0079 | ≥ 5.0 % | CW0093 | 5–12 | MATCH | kept |
| CK0080 | > 12.0 % | CW0094 | > 12–15 | MATCH | kept |
| CK0081 | > 5.0 % | CW0086 | ±0–5 | MATCH | kept |
| CK0082 | 101.325 kPa |  |  | CODE_ONLY | - |
| CK0083 | 0.10 - |  |  | INTERNAL | - |
| CK0085 | 0.0 – 1.0 - |  |  | INTERNAL | - |
| CK0089 | 0.65 - | CW0388 | 0.65 | MATCH | kept |
| CK0092 | 0.65 - | CW0388 | 0.65 | MATCH | kept |
| CK0101 | 5 count | CW0393 | 5 | MATCH | kept |
| CK0103 | 5 count | CW0393 | 5 | MATCH | kept |
| CK0104 | 5 count | CW0393 | 5 | MATCH | kept |
| CK0121 | 140 characters |  |  | INTERNAL | - |
| CK0122 | 280 characters |  |  | INTERNAL | - |
| CK0123 | 0.5 - |  |  | INTERNAL | - |
| CK0124 | 0.80 - | CW0375 | ≳ 0.80 | MATCH | kept |
| CK0125 | 0.50 - | CW0376 | 0.50–0.80 | MATCH | kept |
| CK0127 | 100.0 % |  |  | INTERNAL | - |
| CK0128 | 0.05 - |  |  | INTERNAL | - |
| CK0129 | 75 °C | CW0184 | 70 | MISMATCH | - |
| CK0136 | < 12.0 V | CW0097 | < 12.0 | MATCH | kept |
| CK0137 | > 15.0 V | CW0099 | > 15.0 | MATCH | kept |
| CK0139 | 0.90 - |  |  | CODE_ONLY | - |
| CK0140 | 1.10 - |  |  | CODE_ONLY | - |
| CK0141 | 0.95 - |  |  | CODE_ONLY | - |
| CK0142 | 1.05 - |  |  | CODE_ONLY | - |
| CK0143 | ≤ -15.0 % |  |  | CODE_ONLY | - |
| CK0144 | 0.75 - |  |  | INTERNAL | - |
| CK0145 | 0.90 - |  |  | INTERNAL | - |
| CK0151 | 17 characters | VW0008 | 17 | MATCH | kept |
| CK0152 | 1980 – 2099 year |  |  | INTERNAL | - |
| CK0153 | 0 – 10.0 L |  |  | INTERNAL | - |
| CK0154 | 2 – 12 count |  |  | INTERNAL | - |
| CK0155 | 2800 – 5000 rpm | CW0127 | 2800–5000 | MATCH | kept |
| CK0156 | 1500 – 12000 rpm |  |  | INTERNAL | - |
| CK0157 | 17 characters | VW0008 | 17 | MATCH | kept |
| CK0158 | 2 – 12 count |  |  | INTERNAL | - |
| CK0160 | 0 – 20000 ppm | W0060 | 0–20 000 | MATCH | kept |
| CK0163 | 0 – 5000 ppm | W0064 | 0–5 000 | MATCH | kept |
| CK0166 | 0 – 20000 ppm | W0060 | 0–20 000 | MATCH | kept |
| CK0173 | 0.0 – 1.5 V |  |  | CODE_ONLY | - |
| CK0174 | 0.0 – 1.5 V |  |  | CODE_ONLY | - |
| CK0179 | -200.0 – 198.44 % | CW0079 | −200…+200 | MISMATCH | - |
| CK0180 | 0.0 – 18.0 V | OW0025 | 0–18 | MATCH | kept |
| CK0181 | -100.0 – 99.22 % | OW0019 | −100.0–+99.22 | MATCH | kept |
| CK0182 | -100.0 – 99.22 % | OW0020 | −100.0–+99.22 | MATCH | kept |
| CK0183 | 0.0 – 655.35 g/s | OW0017 | 0–655.35 | MATCH | kept |
| CK0184 | 0.0 – 255.0 kPa | OW0018 | 0–255 | MATCH | kept |
| CK0185 | -40.0 – 140.0 °C | OW0015 | −40–140 | MATCH | kept |
| CK0186 | -40.0 – 140.0 °C | OW0023 | −40–80 | MISMATCH | - |
| CK0188 | 0.7 – 1.3 - | CW0081 | 0.7–1.3 | MATCH | kept |
| CK0189 | 0.0 – 200.0 % | CW0082 | 0–100 | MISMATCH | - |
| CK0191 | -100.0 – 99.22 % | OW0019 | −100.0–+99.22 | MATCH | kept |
| CK0192 | -100.0 – 99.22 % | OW0020 | −100.0–+99.22 | MATCH | kept |
| CK0193 | -100.0 – 99.22 % | OW0019 | −100.0–+99.22 | MATCH | kept |
| CK0194 | -100.0 – 99.22 % | OW0020 | −100.0–+99.22 | MATCH | kept |
| CK0201 | 0.0 – 18.0 V | OW0025 | 0–18 | MATCH | kept |
| CK0203 | -100.0 – 99.22 % | OW0019 | −100.0–+99.22 | MATCH | kept |
| CK0204 | -100.0 – 99.22 % | OW0020 | −100.0–+99.22 | MATCH | kept |
| CK0208 | -200.0 – 198.44 % | CW0079 | −200…+200 | MISMATCH | - |
| CK0209 | -100.0 – 99.22 % | OW0019 | −100.0–+99.22 | MATCH | kept |
| CK0210 | -100.0 – 99.22 % | OW0020 | −100.0–+99.22 | MATCH | kept |
| CK0211 | 0 – 20000 ppm | W0060 | 0–20 000 | MATCH | kept |
| CK0215 | 0 – 5000 ppm | W0064 | 0–5 000 | MATCH | kept |
| CK0218 | 0.0 – 1.5 V |  |  | CODE_ONLY | - |
| CK0219 | 1 – 8 count |  |  | INTERNAL | - |
| CK0220 | 280 characters |  |  | INTERNAL | - |
| CK0221 | 1 – 8 count |  |  | INTERNAL | - |
| CK0222 | 5 count | CW0393 | 5 | MATCH | kept |
| CK0224 | 140 characters |  |  | INTERNAL | - |
| CK0226 | 5 count | CW0393 | 5 | MATCH | kept |
| CK0227 | 280 characters |  |  | INTERNAL | - |
| CK0228 | 1 – 8 count |  |  | INTERNAL | - |
| CK0231 | 0.10 - |  |  | INTERNAL | - |
| CK0232 | 0.05 - |  |  | INTERNAL | - |
| CK0233 | 0.05 - |  |  | INTERNAL | - |
| CK0234 | 1e-9 - |  |  | INTERNAL | - |
| CK0235 | 1.0 - |  |  | INTERNAL | - |
| CK0236 | 70.0 °C | CW0184 | 70 | MATCH | kept |
| CK0237 | > 0.20 V |  |  | CODE_ONLY | - |
| CK0238 | ≥ 5.0 kPa |  |  | CODE_ONLY | - |
| CK0240 | < 12.0 V | CW0097 | < 12.0 | MATCH | kept |
| CK0241 | ≤ 10.0 % |  |  | CODE_ONLY | - |
| CK0242 | ≤ -15.0 % | CW0094 | > 12–15 | MATCH | kept |
| CK0243 | ≤ -15.0 % | CW0094 | > 12–15 | MATCH | kept |
| CK0244 | ≥ 15.0 % | CW0430 | +15 … +25 | MATCH | kept |
| CK0245 | ≤ 10.0 % |  |  | CODE_ONLY | changed |
| CK0246 | ≥ 15.0 % |  |  | CODE_ONLY | - |
| CK0247 | < 1000.0 kPa |  |  | INTERNAL | - |
| CK0248 | < 280.0 kPa |  |  | CODE_ONLY | - |
| CK0249 | < 12000.0 kPa |  |  | CODE_ONLY | - |
| CK0250 | > 1.05 - |  |  | CODE_ONLY | - |
| CK0251 | < 80.0 % |  |  | CODE_ONLY | - |
| CK0253 | 15.0 % vol |  |  | INTERNAL | - |
| CK0257 | ≤ -8.0 % |  |  | CODE_ONLY | - |
| CK0258 | < 12.0 % vol |  |  | CODE_ONLY | changed |
| CK0259 | > 2.5 % vol |  |  | CODE_ONLY | changed |
| CK0260 | > 0.7 V | OW0300 | 0.7–0.9 | MATCH | kept |
| CK0261 | > -15.0 % |  |  | CODE_ONLY | - |
| CK0262 | ≤ 0.4 V | OW0134 | 0.10 – 0.40 | MATCH | kept |
| CK0263 | ≤ -15.0 % |  |  | CODE_ONLY | - |
| CK0265 | ≥ 10.0 % |  |  | CODE_ONLY | - |
| CK0266 | ≥ 5 count |  |  | CODE_ONLY | - |
| CK0267 | ≥ 200.0 mi |  |  | CODE_ONLY | - |
| CK0268 | ≤ 5.0 % | CW0086 | ±0–5 | MATCH | kept |
| CK0269 | ≤ 7.0 % |  |  | CODE_ONLY | - |
| CK0270 | ≤ 5.0 % | CW0086 | ±0–5 | MATCH | kept |
| CK0271 | ≤ 7.0 % |  |  | CODE_ONLY | - |
| CK0272 | ≤ 5.0 % |  |  | CODE_ONLY | - |
| CK0273 | 0.10 - |  |  | INTERNAL | - |
| CK0274 | 0.10 - |  |  | INTERNAL | - |
| CK0275 | 0.10 - |  |  | INTERNAL | - |
| CK0276 | 0.10 - |  |  | INTERNAL | - |
| CK0277 | 0.10 - |  |  | INTERNAL | - |
| CK0278 | 0.10 - |  |  | INTERNAL | - |
| CK0279 | 0.10 - |  |  | INTERNAL | - |
| CK0283 | ≤ -10.0 % |  |  | CODE_ONLY | - |
| CK0284 | > 0.20 - |  |  | CODE_ONLY | - |
| CK0285 | > 0.8 % vol |  |  | CODE_ONLY | - |
| CK0286 | 0.10 - |  |  | INTERNAL | - |

## VERIFICATION GATE
- Step 1 (`crosscheck.py check`): `1117` (`verdict 'RULE'` remaining for slices 2–7), `0` (other `ERROR` lines). Baseline was `1303`, `0`.
- Step 2 (`git diff -U0 6504f8f -- crosscheck_comlab.csv`): `0` (no non-RULE row changed), `186` (all slice rows changed), `CK0002` (first changed row), `CK0286` (last changed row).
- `git status --porcelain`: `apps/wired/audit_tasks/T-AUD-30_codeaudit_comlab_code_vs_wiki_s1(2).md` (M, pre-existing task update), `apps/wired/audit_tasks/authoring/T-AUD-30.author.md` (M, pre-existing sidecar update), `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` (M), `apps/wired/audit_tasks/progress_notes/T-AUD-30.md` (??), and `apps/wired/audit_tasks/results/RESULT_T-AUD-30.md` (??).

## CODE REVIEW
- Only `wiki_claim`, `wiki_value`, `verdict`, and `note` fields on the 186 `RULE` rows from `CK0002` to `CK0286` were modified.
- All 90 first-run `MATCH` rows were re-checked against R3 (same quantity under the same condition): 79 kept with R3 quantity+condition notes, 11 re-ruled (8 `INTERNAL` for fixed rule confidences/legacy cap, 3 `CODE_ONLY` for `CK0245`, `CK0258`, `CK0259`).
- All `wiki_claim` IDs were verified to exist in the wiki registers and to be root claims (empty `same_as`).
- CSV written with Python `csv.DictWriter` in UTF-8 with `\n` line endings; header and all other rows are byte-for-byte unchanged.

## Time
phase | start | end | minutes | context at end
---|---|---|---|
implement+verify | 2026-12-05T20:18:30Z | 2026-12-05T20:22:27Z | 4 | ABSENT
correction1+verify | 2026-12-05T20:24:55Z | 2026-12-05T20:26:36Z | 2 | ABSENT
