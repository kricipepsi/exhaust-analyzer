# T-AUD-50 — COMLab code ↔ wiki, slice 5 of 7 (`CK0899`–`CK1106`)

## Readiness challenge
- (a) Starting state matches task: `git -C repo branch --show-current` = `fix/T-AUD-50`, `git status --porcelain` empty, HEAD `5acfcf4` on `2cddf3a`; slice count `grep ',RULE,' … | awk … | wc -l` = 186 (P2); preconditions print `checked` with no `MISSING`.
- (b) Test fails for intended reason: baseline step 1 (`crosscheck.py check`, rc=1) prints 559 `verdict 'RULE'` errors and 0 other `ERROR` lines.
- (c) Independently derived decisive expected value: 559 RULE rows now − 186 slice RULE rows = 373 (P4); slice classes from `claims_comlab.csv`: 77 INTERNAL_PARAMETER (all `registry base_weight` / `registry bonus_on_dtc_match`) + 68 DIAGNOSTIC_THRESHOLD + 36 TYPICAL_RANGE + 3 RULE_OF_THUMB + 2 ANALYSER_SPEC = 186 (P5); notes 179 / 6 suspect (CK0934, CK1021, CK1022, CK1024, CK1091, CK1098) / 1 differ (CK0947) (P3).
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: rule the 186 RULE rows `CK0899`–`CK1106` of `crosscheck_comlab.csv` against the wiki registers and closing file, changing only `wiki_claim`, `wiki_value`, `verdict`, `note`, written with Python `csv`. The decisive check is step 1 printing 373 then 0, and step 2 printing 0, 186, `CK0899`, `CK1106`.

## Assumptions worked past
- The task names no `Load before starting:` line; I read only `writing-4dapp-python-code/SKILL.md` (contract default).
- `impl_guard` refused a write of a helper script to `C:/4DApp/recheck/aud50/rule.py` (not in `### Files to touch ###`). I did not route around it with a file write: the rulings were piped to `$PY -I -` on stdin in five batches. Each batch read the sheet, asserted a byte-identical `csv` round-trip, updated only its own slice RULE rows, and wrote the sheet with `csv.writer(lineterminator='\n')`. One single-command attempt failed in bash before Python ran (`unexpected EOF while looking for matching '`), so it wrote nothing; batching fixed it. A small read-only search helper `C:/4DApp/recheck/aud50/s.py` and `rows.txt` were written there by Bash heredoc before the guard came up; they are throwaway and outside the clone.
- Rulings follow the accepted slice 3/4 pattern (`T-AUD-48.md`, `T-AUD-49.md`): `registry` scoring weights → `INTERNAL`; ERR-CF-004 gas gates vs W0445/W0446/W0447 (as CK0711–CK0713); dead-cat post-cat O2 vs OW0271 (as CK0714/CK0715); cranking INCOMPLETE_COMBUSTION HC/O2/lambda → CODE_ONLY and CO2 vs W0351 (as CK0798–CK0801); stuck O2 vs OW0078/OW0079 (as CK0859/CK0860); vacuum 10-15 inHg vs OW0375 upper end (as CK0769); light-off vs W1128 FIX_SOURCED (as CK0724); backpressure vs TW0341–TW0345 (as CK0704); non-gas service specs (compression, resistance, VVT timing, rpm ceilings) → CODE_ONLY (as CK0760, CK0768, CK0786, CK0792, CK0795, CK0835, CK0839).
- Judgement calls (each recorded in its row `note`; reviewer can re-rule from the evidence there):
  - CK0939 (ERR-NS-003 fuel-starvation no-start, gas state LEAN_MIXTURE, lambda > 1.20): R3 fault-name rule applied → MISMATCH vs W0416 LEAN_MIXTURE lambda > 1.05, although W0416 names no cranking condition.
  - CK0950 (POA lambda ~1): MATCH TW0434 (DTCLab POA oil-burn lambda ≈ 1.00). Earlier slices ruled POA lambda gates CK0504/CK0506 CODE_ONLY after a `POA_SIGNATURE` grep that does not hit TW0434's `POA_HISTORY` condition; not re-ruled (out of slice).
  - CK1070: W0871 (GASLab, searched before TW per R2) chosen over TW0440, which slice 3 used for the same claim (CK0700); both state ~1:1.
  - CK1006: root CW0106 (`≤ −40 °C` open-circuit sentinel) used because the coolant row CW0107 is its `same_as` duplicate.
  - CK1072: root CW0184 (70 °C) used; TW0118 catalyst monitor ECT gate ≥ 70 °C chains to it via TW0035.
  - CK1014 (post-repair HC < 100): MISMATCH vs W0174 tolerable ceiling ≤ 50, not MATCH vs W1081 fault > 100 — the code value is a pass target, and the pass ceiling is the same quantity.
  - CK1097/CK1098/CK1099 (post-repair tailpipe at 2500 rpm): ruled against the healthy-cat "pristine tailpipe" claims W0875/W0874/W0876 (idle and 2500 rpm, wiki/07 §7.3), not the idle-only W0174/W0185; CK1082/CK1088 (no rpm stated) vs W0404 lower end, as CK0536.
  - CK1095/CK1096 (pre-cat feed-gas typical values ~0.6 % CO / ~100 ppm HC): MISMATCH vs W0187 (up to 1.5 %) and W0176 (FIX_SOURCED ≤ 300 ppm). The code states a point that is not an end of the wiki range, so R3 gives no MATCH.
  - CK1077 (misfire > 1 % causes meltdown): MISMATCH vs TW0304 Type A catalyst-damaging rate ≈ 5 % at load (TW0300 ~45 % idle named).
  - CK1010 (cranking battery < 10.0 V): MISMATCH vs TW0476 minimum valid cranking battery voltage ≥ 9.6 V.
  - CK1042/CK1063/CK1066/CK1068 (normal vacuum 17-22 inHg): MISMATCH vs OW0374 18–22 inHg (lower end differs).
  - CK1060 (> 2 teeth) and CK1067 (±5 °): CODE_ONLY; TW0248 (≈ 6 °, > one tooth) is the P0016 ECU detection threshold, another quantity. CK1005 (150-300 rpm normal crank): CODE_ONLY; TW0475 is a validity gate and TW0483 a case value.
  - Suspect rows (6): none is MATCH. CK0934, CK1021, CK1022, CK1024, CK1091 and CK1098 are MISMATCH with `suspect stands`.
- Excluded as wiki values per R3: `idle baseline` / unconstrained envelopes (W1627, W1682, W1684, W1685, W1687).

## Rulings (186 P2 rows)

Verdict counts: `INTERNAL`: 77, `CODE_ONLY`: 59, `MATCH`: 27, `MISMATCH`: 23 (total 186). Count command: Python diff of the sheet against `git show 2cddf3a:…/crosscheck_comlab.csv`, changed rows only. (`CK1023` and `CK1103` in the range were already MATCH at the base and are unchanged.)

| claim_id | code_value | wiki_claim | wiki_value | verdict |
|---|---|---|---|---|
| CK0899 | 0.0 |  |  | INTERNAL |
| CK0900 | 0.55 |  |  | INTERNAL |
| CK0901 | 0.0 |  |  | INTERNAL |
| CK0902 | 0.55 |  |  | INTERNAL |
| CK0903 | 0.0 |  |  | INTERNAL |
| CK0904 | 0.55 |  |  | INTERNAL |
| CK0905 | 0.0 |  |  | INTERNAL |
| CK0906 | 0.55 |  |  | INTERNAL |
| CK0907 | 0.0 |  |  | INTERNAL |
| CK0908 | 0.55 |  |  | INTERNAL |
| CK0909 | 0.0 |  |  | INTERNAL |
| CK0910 | 0.55 |  |  | INTERNAL |
| CK0911 | 0.0 |  |  | INTERNAL |
| CK0912 | 0.55 |  |  | INTERNAL |
| CK0913 | 0.0 |  |  | INTERNAL |
| CK0914 | 0.55 |  |  | INTERNAL |
| CK0915 | 0.0 |  |  | INTERNAL |
| CK0916 | 0.55 |  |  | INTERNAL |
| CK0917 | 0.0 |  |  | INTERNAL |
| CK0918 | 0.55 |  |  | INTERNAL |
| CK0919 | 0.0 |  |  | INTERNAL |
| CK0920 | 0.55 |  |  | INTERNAL |
| CK0921 | 0.0 |  |  | INTERNAL |
| CK0922 | 300-800 |  |  | CODE_ONLY |
| CK0923 | < 10 |  |  | CODE_ONLY |
| CK0924 | 0.55 |  |  | INTERNAL |
| CK0925 | 0.0 |  |  | INTERNAL |
| CK0926 | 20 |  |  | CODE_ONLY |
| CK0927 | 0.55 |  |  | INTERNAL |
| CK0928 | 0.0 |  |  | INTERNAL |
| CK0929 | 0.55 |  |  | INTERNAL |
| CK0930 | 0.0 |  |  | INTERNAL |
| CK0931 | 0.55 |  |  | INTERNAL |
| CK0932 | 0.0 |  |  | INTERNAL |
| CK0933 | 200-800 |  |  | CODE_ONLY |
| CK0934 | 3-6 | W0351 | 5.0 ≤ x < 8.0 | MISMATCH |
| CK0935 | 12-18 |  |  | CODE_ONLY |
| CK0936 | 1.20-1.50 |  |  | CODE_ONLY |
| CK0937 | 0.55 |  |  | INTERNAL |
| CK0938 | 0.0 |  |  | INTERNAL |
| CK0939 | > 1.20 | W0416 | > 1.05 | MISMATCH |
| CK0940 | 2 |  |  | CODE_ONLY |
| CK0941 | 0.55 |  |  | INTERNAL |
| CK0942 | 0.0 |  |  | INTERNAL |
| CK0943 | 0.55 |  |  | INTERNAL |
| CK0944 | 0.0 |  |  | INTERNAL |
| CK0945 | 0.55 |  |  | INTERNAL |
| CK0946 | 0.0 |  |  | INTERNAL |
| CK0947 | 14-18 | W0449 | [14, 18] | MATCH |
| CK0948 | 0.55 |  |  | INTERNAL |
| CK0949 | 0.0 |  |  | INTERNAL |
| CK0950 | ~1 | TW0434 | ≈ 1.00 | MATCH |
| CK0951 | 0.55 |  |  | INTERNAL |
| CK0952 | 0.0 |  |  | INTERNAL |
| CK0953 | > 20 |  |  | CODE_ONLY |
| CK0954 | 0.55 |  |  | INTERNAL |
| CK0955 | 0.0 |  |  | INTERNAL |
| CK0956 | 5 |  |  | CODE_ONLY |
| CK0957 | 0.55 |  |  | INTERNAL |
| CK0958 | 0.0 |  |  | INTERNAL |
| CK0959 | 5 |  |  | CODE_ONLY |
| CK0960 | 0.55 |  |  | INTERNAL |
| CK0961 | 0.0 |  |  | INTERNAL |
| CK0962 | 0.55 |  |  | INTERNAL |
| CK0963 | 0.0 |  |  | INTERNAL |
| CK0964 | 0.55 |  |  | INTERNAL |
| CK0965 | 0.0 |  |  | INTERNAL |
| CK0966 | 0.55 |  |  | INTERNAL |
| CK0967 | 0.0 |  |  | INTERNAL |
| CK0968 | 0.55 |  |  | INTERNAL |
| CK0969 | 0.0 |  |  | INTERNAL |
| CK0971 | 0.55 |  |  | INTERNAL |
| CK0972 | 0.0 |  |  | INTERNAL |
| CK0973 | 0.55 |  |  | INTERNAL |
| CK0974 | 0.0 |  |  | INTERNAL |
| CK0975 | 0.55 |  |  | INTERNAL |
| CK0976 | 0.0 |  |  | INTERNAL |
| CK0977 | 0.55 |  |  | INTERNAL |
| CK0978 | 0.0 |  |  | INTERNAL |
| CK0979 | 0.55 |  |  | INTERNAL |
| CK0980 | 0.0 |  |  | INTERNAL |
| CK0981 | 10-15 | OW0375 | < 15 | MATCH |
| CK0982 | 0.55 |  |  | INTERNAL |
| CK0983 | 0.0 |  |  | INTERNAL |
| CK0984 | < 10 |  |  | CODE_ONLY |
| CK0985 | 0.55 |  |  | INTERNAL |
| CK0986 | 0.0 |  |  | INTERNAL |
| CK0988 | 0.55 |  |  | INTERNAL |
| CK0989 | 0.0 |  |  | INTERNAL |
| CK0990 | 0.55 |  |  | INTERNAL |
| CK0991 | 0.0 |  |  | INTERNAL |
| CK0993 | 0.55 |  |  | INTERNAL |
| CK0994 | 0.0 |  |  | INTERNAL |
| CK0996 | > 3.0 | TW0344 | ≥ 3.0 | MATCH |
| CK0997 | > 250 | W1128 | 250–300 °C | MATCH |
| CK0998 | 5 |  |  | CODE_ONLY |
| CK0999 | < 10.5 |  |  | CODE_ONLY |
| CK1000 | > 0.3 |  |  | CODE_ONLY |
| CK1001 | >= 20 |  |  | CODE_ONLY |
| CK1002 | 1500 |  |  | CODE_ONLY |
| CK1003 | 6-14 |  |  | CODE_ONLY |
| CK1004 | 12 |  |  | CODE_ONLY |
| CK1005 | 150-300 |  |  | CODE_ONLY |
| CK1006 | -40 | CW0106 | ≤ −40 | MATCH |
| CK1007 | 30 |  |  | CODE_ONLY |
| CK1008 | 0 | TW0484 | 0 | MATCH |
| CK1009 | 2 |  |  | CODE_ONLY |
| CK1010 | < 10.0 | TW0476 | ≥ 9.6 | MISMATCH |
| CK1011 | 20 |  |  | CODE_ONLY |
| CK1012 | 200-1000 |  |  | CODE_ONLY |
| CK1013 | > 0.2 |  |  | CODE_ONLY |
| CK1014 | < 100 | W0174 | ≤ 50 | MISMATCH |
| CK1015 | 0.5-2.0 |  |  | CODE_ONLY |
| CK1016 | 12-16 |  |  | CODE_ONLY |
| CK1017 | < 80 |  |  | CODE_ONLY |
| CK1018 | 689 |  |  | CODE_ONLY |
| CK1019 | 100 |  |  | CODE_ONLY |
| CK1020 | 60 000-100 000 |  |  | CODE_ONLY |
| CK1021 | > 0.5 | OW0146 | 2–5 | MISMATCH |
| CK1022 | < 0.25 | OW0147 | < 0.5 | MISMATCH |
| CK1024 | > 0.7 | OW0079 | > 0.85 | MISMATCH |
| CK1025 | < 0.2 | OW0078 | < 0.2 | MATCH |
| CK1026 | 30 |  |  | CODE_ONLY |
| CK1037 | 60-80 |  |  | CODE_ONLY |
| CK1038 | 120-180 |  |  | CODE_ONLY |
| CK1040 | 10-15 | OW0375 | < 15 | MATCH |
| CK1041 | 120-180 |  |  | CODE_ONLY |
| CK1042 | 17-22 | OW0374 | 18–22 | MISMATCH |
| CK1044 | ~1500 |  |  | CODE_ONLY |
| CK1045 | 2 |  |  | CODE_ONLY |
| CK1046 | < 3500 |  |  | CODE_ONLY |
| CK1048 | < 3000-3500 |  |  | CODE_ONLY |
| CK1049 | > 4000 |  |  | CODE_ONLY |
| CK1050 | 1500 |  |  | CODE_ONLY |
| CK1051 | 2 |  |  | CODE_ONLY |
| CK1052 | 0.5-2.0 |  |  | CODE_ONLY |
| CK1053 | 0.2 |  |  | CODE_ONLY |
| CK1054 | 0.5-2.0 |  |  | CODE_ONLY |
| CK1055 | 1500-2500 |  |  | CODE_ONLY |
| CK1056 | 0.2 |  |  | CODE_ONLY |
| CK1057 | 6-14 |  |  | CODE_ONLY |
| CK1058 | 20 |  |  | CODE_ONLY |
| CK1059 | 12 |  |  | CODE_ONLY |
| CK1060 | > 2 |  |  | CODE_ONLY |
| CK1061 | > 50 |  |  | CODE_ONLY |
| CK1062 | 10 |  |  | CODE_ONLY |
| CK1063 | 17-22 | OW0374 | 18–22 | MISMATCH |
| CK1065 | 10-15 | OW0375 | < 15 | MATCH |
| CK1066 | 17-22 | OW0374 | 18–22 | MISMATCH |
| CK1067 | +/- 5 |  |  | CODE_ONLY |
| CK1068 | 17-22 | OW0374 | 18–22 | MISMATCH |
| CK1070 | 1:1 | W0871 | approaching 1:1 | MATCH |
| CK1071 | ±10 | TW0158 | −10 to +10 | MATCH |
| CK1072 | ≥ 70 | CW0184 | 70 | MATCH |
| CK1073 | 2000-3000 |  |  | CODE_ONLY |
| CK1074 | 10 |  |  | CODE_ONLY |
| CK1075 | 50 |  |  | CODE_ONLY |
| CK1076 | ≥ 20 | TW0347 | ≥ 20 | MATCH |
| CK1077 | > 1 | TW0304 | ≈ 5 | MISMATCH |
| CK1078 | > 1000 | W0912 | ~1000 | MATCH |
| CK1079 | < 1.5 | TW0341 | < 1.5 | MATCH |
| CK1080 | < 3.0 / > 3.0 | TW0344 | ≥ 3.0 | MATCH |
| CK1081 | > 1000 |  |  | CODE_ONLY |
| CK1082 | ≥ 14.5 | W0404 | 14.5–15.5 % CO2 | MATCH |
| CK1084 | < 1.5 | TW0341 | < 1.5 | MATCH |
| CK1085 | < 3.0 | TW0343 | < 3.0 | MATCH |
| CK1086 | ≤ 5 | TW0345 | ≤ 5 | MATCH |
| CK1087 | ≤ 1.5 | TW0343 | < 3.0 | MISMATCH |
| CK1088 | ≥ 14.5 | W0404 | 14.5–15.5 % CO2 | MATCH |
| CK1089 | > 250 | W0445 | > 200 | MISMATCH |
| CK1090 | > 1.5 | W0446 | > 1.0 | MISMATCH |
| CK1091 | ~0.45 | OW0271 | 0.1–0.9 | MISMATCH |
| CK1092 | > 250 | W0445 | > 200 | MISMATCH |
| CK1093 | > 1.5 | W0446 | > 1.0 | MISMATCH |
| CK1094 | < 13 | W0447 | < 12 | MISMATCH |
| CK1095 | ~0.6 | W0187 | up to 1.5 | MISMATCH |
| CK1096 | ~100 | W0176 | ≤ 300 ppm HC | MISMATCH |
| CK1097 | ≤ 50 | W0875 | < 25 | MISMATCH |
| CK1098 | ≤ 0.5 | W0874 | < 0.05 | MISMATCH |
| CK1099 | ≥ 14.5 | W0876 | > 14.5 | MATCH |
| CK1100 | < -10 |  |  | CODE_ONLY |
| CK1101 | ±10 | TW0158 | −10 to +10 | MATCH |
| CK1102 | > 1000 |  |  | CODE_ONLY |
| CK1104 | 250-300 | W1128 | 250–300 °C | MATCH |
| CK1105 | > 250 | W1128 | 250–300 °C | MATCH |
| CK1106 | > 250 | W1128 | 250–300 °C | MATCH |

## VERIFICATION GATE
Commands: `### Verification ###` steps 1 and 2 verbatim, from `repo/apps/wired/audit_tasks/codeaudit` in Git Bash.
```
# step 1
373
0
# step 2
0
186
CK0899
CK1106
# git status --porcelain (before commit)
 M apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv
?? apps/wired/audit_tasks/progress_notes/T-AUD-50.md
```
- Expected success: step 1 = 373 (P4) then 0; step 2 = 0, 186 (P2), `CK0899`, `CK1106`. MET.
- Previous decisive failure absent: baseline step 1 printed 559 RULE errors; now 373, and no other ERROR line.
- Extra: changed rows differ only in `wiki_claim`, `wiki_value`, `verdict`, `note` (Python field compare: `other fields changed: []`); each batch asserted a byte-identical `csv` round-trip before writing; the file has 0 `\r` bytes.

## CODE REVIEW
- Scope: one CSV, 186 lines changed (`git diff --stat 2cddf3a`: 186 insertions, 186 deletions); no code, register, wiki or closing file touched.
- Every `wiki_claim` used is a root claim (`same_as` empty; asserted in each batch) and is in the `--wiki` registers (the checker reports no `not in the wiki register` error).
- `wiki_value` is the register value, or the closing value when the claim has a `FIX_` status (filled by the script): W1128 (FIX_SOURCED 250–300 °C), W0176 (FIX_SOURCED ≤ 300 ppm HC).
- Every MATCH names the wiki quantity and condition and which end or element matches. Every MISMATCH names the difference in one sentence. Every CODE_ONLY lists two grep patterns. Every INTERNAL names the scoring parameter.
- No findings.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish line (one session, plan: NONE) | 2026-12-05T20:58:35Z | 2026-12-05T21:10:19Z | 11 | ABSENT (no context meter exposed to the session) |

Minutes computed with `date -u` arithmetic; stop rule 50 min not reached.
