# T-AUD-27 progress note: GASLab code vs wiki cross-check, the 30 RULE rows

## Readiness challenge

- (a) Starting state matches the task: `git branch --show-current` printed `fix/T-AUD-27`, `git status --porcelain`
  printed nothing, and the First-action checker run printed `30` RULE errors. HEAD `a1e8371`. Preconditions printed
  `checked` and no `MISSING` line.
- (b) The check fails for the intended reason: `crosscheck.py check` prints one `ERROR <id>: verdict 'RULE' ...` line
  for each of the 30 P2 ids, and no other ERROR kind.
- (c) Independently derived expected values: 188 sheet rows (P1 total 152 + 6 + 30), so step 1 must print
  `CROSSCHECK OK crosscheck_gaslab.csv rows 188`. R1 lets only the 30 RULE rows change, so step 2 must print `0` then
  `30`. My rulings give MATCH 152+15 = 167, MISMATCH 6+11 = 17, CODE_ONLY 2, INTERNAL 2 (sum 188).
- (d) No contradiction or missing decision prevents the work. The assumptions I worked past are listed below.
- (e) Teach-back: I give each of the 30 RULE rows a final verdict (MATCH, MISMATCH, CODE_ONLY or INTERNAL) against a
  root claim of the GASLab wiki register, and I change only `wiki_claim`, `wiki_value`, `verdict` and `note` of those
  rows. The decisive check is `crosscheck.py check` printing P4 with no ERROR line, plus the diff count `0` / `30`.

## Assumptions worked past

- **Source line numbers are stale by 0-2 lines.** The claims file was resynced at `5765513`, but T-GASA-19
  (`628dfa3`) moved some code. Example: the Euro CO table is at `resolution.py:42-46`, not 40-44; the CAM_MAP HC cap is
  at `:416`, not 415. I found each claim by its content next to the cited line. Every `code_value` still equals the
  current code value. Not a stop: R1 forbids a `line` edit, and the reviewer can see this with `sed -n`.
- **A suspect that is out of date counts as a wrong suspect.** The suspects of GK0078, GK0079, GK0183, GK0184 (window
  collapses to 200 ppm; CO floor is the Euro ceiling), GK0090 and GK0174 (0.45 %) describe code from before T-GASA-18
  or T-GASA-19. The current code has the 200-600 window (`_CAM_MAP_HC_MAX_2500 = 600`), the 1.5 % floor
  (`_CAM_MAP_CO_FLOOR_2500`) and 0.3 %. So I ruled MATCH and gave the reason in `note`.
- **A suspect on the wiki label, not on the value, is wrong for the code row.** GK0062/63/162/163 (W0721/W0723: the
  "persists or worsens" text), GK0112/113 (W0110: "light-off" label) and GK0149 (W1468 vs W0759) carry suspects that
  the closing register settled with the value kept (INTERNAL or KEEP). The code value equals the kept value, so I ruled
  MATCH. The note names the closing ruling.
- **A tolerance band around a point value is not a stated value.** The wiki gives CO "≈ 0" (W0652), λ "1.0" (W0654),
  λ "→ 1.0" (W0950) and λ "~ 1.0" (W0582). The code uses a band (≤ 0.10, 0.995-1.005, 0.985-1.015, 0.96-1.0). The
  Context says "rule MATCH only on a stated value", so these are MISMATCH. The note names the difference and does not
  judge which side is right.
- **A wiki claim without an rpm qualifier covers both speeds.** W0487 (WORN_ENGINE HC 150-300) has no rpm qualifier,
  so it states the 2500 rpm value of GK0102. W0652/W0654 (POA turbo-seal) cover idle and 2500 rpm.

## Rulings (30 RULE rows)

Counts: MATCH 15, MISMATCH 11, CODE_ONLY 2, INTERNAL 2 (30). Sheet totals after: CODE_ONLY 2, INTERNAL 2, MATCH 167, MISMATCH 17 (188).
The reason for each row is in its `note` field in the sheet.

| claim | quantity | code value | wiki claim | wiki value | verdict |
|---|---|---|---|---|---|
| GK0020 | lambda_measured envelope | 0.5 – 2.0 | W1377 | 0.5 – 2.0 | MATCH |
| GK0028 | cylinder count bound | 1 – 16 | — | — | INTERNAL |
| GK0029 | number of banks bound | 1 – 4 | — | — | INTERNAL |
| GK0049 | CO ceiling | 0.5 | W0124 | 4.5 | MISMATCH |
| GK0054 | CO ceiling | 0.3 | W0129 | 0.2 | MISMATCH |
| GK0056 | CO ceiling | 0.3 | W0131 | 0.2 | MISMATCH |
| GK0059 | lambda | 0.985 – 1.015 | W0950 | → 1.0 | MISMATCH |
| GK0062 | O2 | 1.0 – 2.5 | W0721 | 1.0–2.5 | MATCH |
| GK0063 | lambda | 1.03 – 1.09 | W0723 | 1.03–1.09 | MATCH |
| GK0078 | HC | ≥ 200 | W0703 | 200–600 | MATCH |
| GK0079 | CO upper bound | ≤ 4.5 | W0704 | 1.5–4.5 | MATCH |
| GK0090 | CO | ≤ 0.3 | W0185 | 0.1 – 0.3 | MATCH |
| GK0091 | HC | 75 – 500 | W0573 | 300–500 | MISMATCH |
| GK0094 | lambda | 0.96 – 1.0 | W0582 | ~ 1.0 | MISMATCH |
| GK0102 | HC | 150 – 300 | W0487 | 150–300 | MATCH |
| GK0105 | CO | ≤ 0.10 | W0652 | ≈ 0 | MISMATCH |
| GK0106 | CO | ≤ 0.10 | W0652 | ≈ 0 | MISMATCH |
| GK0107 | lambda | 0.995 – 1.005 | W0654 | 1.0 | MISMATCH |
| GK0108 | lambda | 0.995 – 1.005 | W0654 | 1.0 | MISMATCH |
| GK0111 | lambda | < 0.95 or > 1.05 | — | — | CODE_ONLY |
| GK0112 | lambda | 0.98 – 1.02 | W0110 | 0.98 – 1.02 | MATCH |
| GK0113 | lambda | 0.98 – 1.02 | W0110 | 0.98 – 1.02 | MATCH |
| GK0147 | lambda (chem) | 1.12 – 1.18 | W0485 | > 1.0 | MISMATCH |
| GK0149 | coolant rule CO2 dilution ceiling | ≤ 12.0 | W1468 | ≤ 12.0 | MATCH |
| GK0157 | CO present | > 0.0 | — | — | CODE_ONLY |
| GK0162 | O2 | 1.0 – 2.5 | W0721 | 1.0–2.5 | MATCH |
| GK0163 | lambda | 1.03 – 1.09 | W0723 | 1.03–1.09 | MATCH |
| GK0174 | collision rule CO tier max | 0.3 | W1303 | 0.3 | MATCH |
| GK0183 | HC | ≥ 200 | W0703 | 200–600 | MATCH |
| GK0184 | CO upper bound | ≤ 4.5 | W0704 | 1.5–4.5 | MATCH |

## VERIFICATION GATE

Run from `C:/4DApp/repo/apps/wired/audit_tasks/codeaudit` in Git Bash, `PY=C:/4DApp/.venv/Scripts/python.exe`.

| step | command | expected | got |
|---|---|---|---|
| 1 | `timeout -k 5 60 $PY -I crosscheck.py check ... --sheet crosscheck_gaslab.csv \| tail -3` | P4, no RULE count | `CROSSCHECK OK crosscheck_gaslab.csv rows 188 {'CODE_ONLY': 2, 'INTERNAL': 2, 'MATCH': 167, 'MISMATCH': 17}`, exit 0 |
| 1b | same check `\| grep -c "verdict 'RULE'\|ERROR"` (previous decisive failure) | 0 | `0` (was 30 at baseline) |
| 2 | `git diff -U0 -- crosscheck_gaslab.csv \| grep '^-[^-]' \| grep -vc ',RULE,'`, then `... \| grep -c '^-[^-]'` | `0`, `30` | `0`, `30` |
| 2b | field-level compare of HEAD vs working sheet (csv module) | no change outside the 4 fields of the 30 RULE rows | `rows 188 188 disallowed changes []` |
| 2c | `tr -cd '\r' < crosscheck_gaslab.csv \| wc -c`; `file` | 0 CR, UTF-8 | `0`; `CSV Unicode text, UTF-8 text` |
| status | `git status --porcelain` | sheet modified, note, RESULT | ` M .../crosscheck_gaslab.csv`, `?? .../T-AUD-27.md` (before the RESULT write) |

## CODE REVIEW

- No code change. The sheet was written by `C:/4DApp/recheck/T-AUD-27/rule.py` with `csv.DictWriter`
  (`lineterminator="\n"`, default minimal quoting); it asserts each target row was `RULE` and that exactly 30 rows
  changed. The script lives outside the clone.
- Each MATCH names a root wiki claim (`same_as` empty) whose value states the code value or has it as one end. Each
  MISMATCH names the wiki value and one sentence on the difference. Each CODE_ONLY note lists two grep patterns. Each
  INTERNAL note says what it bounds.
- Closing register: none of the chosen wiki claims (W0124, W0129, W0131, W0485, W0487, W0573, W0582, W0652, W0654,
  W0703, W0704, W0950, W1377) has a closing row (`grep -n '^W0124,\|...' wiki_claims_closing.csv` printed nothing).
  The kept draft links W0110, W0721, W0723, W1468 have closing KEEP/INTERNAL rows; their `closing_status` field was
  not touched.
- Risk: the 11 MISMATCH rows feed the fix rows. Five of them (GK0059, GK0105-108) are point-value-vs-band cases;
  the fix row may decide that a wiki tolerance is the right edit, not a code edit.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| implement (baseline, rulings, sheet, gates, note) | 2026-12-05T19:00:53Z | 2026-12-05T19:05:02Z | 4.2 | ABSENT (no context meter in this session) |

Computed with `date -d` arithmetic: 249 s. Stop rule 50 min not reached.
