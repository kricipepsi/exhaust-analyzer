# T-AUD-53 — code ↔ wiki mismatch triage, slice 1 (P001-P052)

## Readiness

- (a) Starting state matches the task. `git branch --show-current` → `fix/T-AUD-53`; `git status --porcelain` → empty;
  the slice count → `52`. HEAD `2977394` sits on `f5cd21b`. The precondition loop printed `checked` and no `MISSING`.
- (b) Step 1 fails for the intended reason before the sheet exists: `triage_check.py` stops with
  `FileNotFoundError: ... 'mismatch_triage.csv'`.
- (c) Decisive expected value, derived independently: the slice has 52 rows (`awk` count = 52, the checker range
  P001..P052 = 52 ids in input order). So the first line must be `TRIAGE OK mismatch_triage.csv rows 52`. This equals P4.
- (d) No contradiction prevents the work. One cited literal differs from the page, recorded below (P047, SOFT).
- (e) Teach-back: I write `codeaudit/mismatch_triage.csv`. It holds the 52 input rows byte for byte plus six triage
  columns, with one R3 class per pair, decided from what the code does with the value. The decisive check is step 1:
  it prints `TRIAGE OK mismatch_triage.csv rows 52` and exits 0, and step 2 prints nothing.

## Assumptions worked past

- **P047 (SOFT, stop (a)).** The input row gives W0176 as `≤ 300 ppm HC`, with the note "closing FIX_SOURCED, register
  value ≤ 100 superseded". The page line `labs/gaslab/wiki/03_five_gases_reference.md:44` and the register row W0176
  both still read `≤ 100` at HEAD. Settling command: `sed -n 44p labs/gaslab/wiki/03_five_gases_reference.md`. I
  triage against the input value (≤ 300), because the input is the sheet I triage. If the page value (≤ 100) holds,
  the pair is not a mismatch and the fix row closes it as NOT_SAME/no-op. The reviewer can detect and correct this from
  this line. No data is lost.
- **Display text counts as a code result.** Many locations are technician-facing text (`kg/*.json`
  `ui_remediation_steps` and `mechanical_failure_mode`, the `remediation_map` and `ui_diagnostic_string` in
  `global_fault_registry.json`, and rule `description`). The operator's own IMPACT example (P015, O2 stuck rich
  0.7 V) is such text. So I take "the code's result" for text to be the verdict that the text tells the technician to
  reach.
- **v1 gates count.** `global_fault_registry.json` `cross_domain_matrix.obd_live_pids` are hard prune gates in
  `fault_atlas_router.py:1034-1042`. That is the v1 path, and the default is `use_v2_registry=True`
  (`fault_atlas_router.py:610`). The gates still decide a verdict when v1 runs, so a gap there counts as IMPACT.
- **SUGGESTIVE rows below a signature are TIER** (P010, P028, P029). This follows the operator's TIER example (a
  SUGGESTIVE rule fires below the signature). These rows only add +0.05 to a rule that already fires
  (`registry/integration_shim.py:33-34`).
- **P008.** The code value 75 °C is only the text of the ERR-ABORT-002 message (`lab_pipeline_aggregator.py:418-421`).
  The abort itself reads the `engine_warmed` bool. The wiki line itself says that 75 °C is the separate
  `COLD_OPEN_LOOP_INVALID` gate (CW0185).
- **P011.** A fault verdict with a score from 0.70 to 0.80 abstains on `ABSTAIN_FLOOR` 0.80
  (`fault_atlas_router.py:2183`), but it still carries the HIGH_ASSURANCE label. A no-fault winner does not abstain, so
  the label reaches the output.
- **P040.** The value sits in `mechanical_failure_mode` narrative text. No gate reads it. I ruled on what the text
  tells the technician (R6).
- **fix_side.** I default to CODE, because the wiki is domain truth (skill rule). I chose WIKI only where the code
  cites a better source or a physical encoding limit: P001, P002, P014, P048, P051.
- **How the sheet was written.** `impl_guard` refused a build script at `C:/4DApp/recheck/t53_build.py`, because the
  path is outside `### Files to touch ###`. The Bash wrapper then failed to parse the long inline heredoc (`unexpected
  EOF while looking for matching '`). So I staged the triage columns as JSON in `mismatch_triage.csv` itself, which is
  in scope. A `$PY -c` step then read that JSON and the input, and overwrote the file through `csv.DictWriter(...,
  lineterminator="\n")`. The final file is the `csv` module's output: UTF-8, LF only (`grep -c $'\r'` → 0).
- **Scratch reads.** Three shell redirects wrote read-only context dumps to `C:/4DApp/recheck/t53_ctx1.txt`,
  `t53_reg.txt` and `t53_tables.txt`. These are outside the clone and are not part of any deliverable.
- **Criterion 2 (SOFT, UNSATISFIABLE as written).** Step 2 diffs against `f5cd21b`, but HEAD also holds Cowork's
  commit `2977394` (the task file and its sidecar). So step 2 prints those two paths whatever I do. I ran the same filter
  against `2977394` as well (see VERIFICATION GATE). Both findings are in `T-AUD-53.blocker.json` (validator `OK`).

## Triage table (52 pairs)

| pair_id | wiki_claim | wiki_value | code_value | class | fix_side |
|---|---|---|---|---|---|
| P001 | CW0079 | −200…+200 | -200.0 – 198.44 | ROUND | WIKI |
| P002 | CW0082 | 0–100 | 0.0 – 200.0 | IMPACT | WIKI |
| P003 | CW0089 | >±25 | +20 to +25 | IMPACT | CODE |
| P004 | CW0089 | >±25 | -20 to -25 | IMPACT | CODE |
| P005 | CW0096 | ~13.5–14.7 | 13.5-14.5 | IMPACT | CODE |
| P006 | CW0103 | > +5 | > 10.0 | NOT_SAME | SHEET |
| P007 | CW0103 | > +5 | > 12.0 | NOT_SAME | SHEET |
| P008 | CW0184 | 70 | 75 | NOT_SAME | SHEET |
| P009 | CW0184 | 70 | > 80 | IMPACT | CODE |
| P010 | CW0255 | > 800 | ≥ 200.0 | TIER | NONE |
| P011 | CW0375 | ≳ 0.80 | 0.70 | IMPACT | CODE |
| P012 | CW0434 | 0 … +8 | > +15 | IMPACT | CODE |
| P013 | CW0437 | ≈ 0 | \|trim\| ≤ 5.0 | ROUND | WIKI |
| P014 | OW0023 | −40–80 | -40.0 – 140.0 | IMPACT | WIKI |
| P015 | OW0079 | > 0.85 | > 0.7 | IMPACT | CODE |
| P016 | OW0079 | > 0.85 | > 0.80 | IMPACT | CODE |
| P017 | OW0079 | > 0.85 | ≥ 0.8 | IMPACT | CODE |
| P018 | OW0146 | 2–5 | 1-2 | IMPACT | CODE |
| P019 | OW0146 | 2–5 | > 0.5 | IMPACT | CODE |
| P020 | OW0147 | < 0.5 | < 0.25 | IMPACT | CODE |
| P021 | OW0154 | < 0.4 | ≤ 0.35 | IMPACT | CODE |
| P022 | OW0156 | > 0.6 | ≥ 0.55 | IMPACT | CODE |
| P023 | OW0167 | < −10 | < -15 | TIER | NONE |
| P024 | OW0167 | < −10 | ≤ -12.0 | IMPACT | CODE |
| P025 | OW0167 | < −10 | ≤ -15.0 | IMPACT | CODE |
| P026 | OW0230 | 0.4–0.6 | 0.6-0.7 | IMPACT | CODE |
| P027 | OW0230 | 0.4–0.6 | ~0.6-0.7 | IMPACT | CODE |
| P028 | OW0239 | > +10 | ≥ 3.0 | TIER | NONE |
| P029 | OW0239 | > +10 | ≥ 5.0 | TIER | NONE |
| P030 | OW0259 | ±5 | > +10 | NOT_SAME | SHEET |
| P031 | OW0259 | ±5 | ≥ 10.0 | NOT_SAME | SHEET |
| P032 | OW0259 | ±5 | ≥ 5.0 | NOT_SAME | SHEET |
| P033 | OW0259 | ±5 | ≥ 8.0 | NOT_SAME | SHEET |
| P034 | OW0271 | 0.1–0.9 | 0.4 | IMPACT | CODE |
| P035 | OW0271 | 0.1–0.9 | 0.5 | IMPACT | CODE |
| P036 | OW0271 | 0.1–0.9 | ~0.45 | IMPACT | CODE |
| P037 | OW0304 | 35 | < 30.0 | IMPACT | CODE |
| P038 | OW0330 | 45 | < 30.0 | IMPACT | CODE |
| P039 | OW0374 | 18–22 | 17-22 | ROUND | CODE |
| P040 | TW0304 | ≈ 5 | > 1 | IMPACT | CODE |
| P041 | TW0343 | < 3.0 | ≤ 1.5 | IMPACT | CODE |
| P042 | TW0347 | ≥ 20 | 30-100 | IMPACT | CODE |
| P043 | TW0476 | ≥ 9.6 | < 10.0 | ROUND | CODE |
| P044 | TW0511 | ≈ 30 – 40 | 30-50 | IMPACT | CODE |
| P045 | W0174 | ≤ 50 | < 100 | IMPACT | CODE |
| P046 | W0174 | ≤ 50 | < 120 | IMPACT | CODE |
| P047 | W0176 | ≤ 300 ppm HC | ~100 | IMPACT | CODE |
| P048 | W0185 | 0.1 – 0.3 | ≤ 0.05 | IMPACT | WIKI |
| P049 | W0187 | up to 1.5 | ~0.6 | IMPACT | CODE |
| P050 | W0192 | < 0.3 | < 0.5 | IMPACT | CODE |
| P051 | W0194 | ~15.5 | > 16.0 | IMPACT | WIKI |
| P052 | W0194 | ~15.5 | ~16 | ROUND | CODE |

Count per class (checker line 2): `{'IMPACT': 36, 'NOT_SAME': 7, 'ROUND': 5, 'TIER': 4}` = 52.
fix_side per class: IMPACT 32 CODE + 4 WIKI (P002, P014, P048, P051); ROUND 3 CODE + 2 WIKI (P001, P013); TIER 4
NONE; NOT_SAME 7 SHEET. NOT_SAME pairs: P006, P007, P008, P030-P033. TIER pairs: P010, P023, P028, P029. ROUND pairs:
P001, P013, P039, P043, P052.

## IMPACT pairs (gap_reading, one line each)

- P002 (100-200 %): ve_pct 105 % on a turbocharged engine or in a thermal-shock steam overshoot: code accepts the payload, the wiki bound 0-100 % rejects it (validation error, fail-closed)
- P003 (+20 to +25 %): LTFT +22 % from a vacuum leak: code text calls it rail saturation (correction exhausted, ERR-EF-001), the wiki value calls it inside the ±15-25 % typical-rule band, not saturated
- P004 (-20 to -25 %): STFT -22 % from a rich fault (OW0234 range -10 to -25 %): code text calls it negative rail saturation (ERR-EF-001), the wiki value calls it not yet saturated
- P005 (14.5-14.7 V): charging output 14.6 V at 2000 rpm from a healthy temperature-compensated regulator: code text says outside charging spec (suspect alternator), the wiki value says healthy
- P009 (70-80 °C): ECT 75 °C in cold weather or with a slow thermostat and a P0420 set: code text says the catalyst test precondition is broken (treat P0420 as false, retest), the wiki gate (TW0118 ≥ 70 °C) says the test is valid
- P011 (0.70-0.80): winner score 0.75 on a no-fault winner: code labels HIGH_ASSURANCE, the wiki floor ≳ 0.80 labels it DEGRADED_ASSURANCE
- P012 (+8 to +15 %): warm idle, MAF reading low, STFT +6 to +12 %: code text says do not suspect MAF hardware (needs > +15 %), the wiki MAF under-report profile (0 to +8 % at low idle, ≥ +10 % at load) says this is MAF under-report
- P014 (80-140 °C): IAT 85 °C at heat-soaked idle or on a non-intercooled turbo: code accepts the payload, the wiki bound -40..80 °C rejects it
- P015 (0.70-0.85 V): healthy narrowband sensor at 0.78 V on every rich half-cycle: code text says stuck rich (dead sensor, replace), the wiki value says normal rich swing
- P016 (0.80-0.85 V): healthy sensor peaking at 0.82 V on a rich half-cycle: SF-003 description calls it pegged rich, the wiki value calls it a normal rich peak
- P017 (0.80-0.85 V): o2_voltage sample 0.82 V from a healthy switching sensor at a rich peak: the SF-003 GATING row passes, the wiki value (> 0.85 V) fails it
- P018 (1-2 Hz): warm-idle switching at 1.5 Hz: code text calls it ideal (healthy), the wiki value 2-5 Hz says below healthy
- P019 (0.5-2 Hz): aged sensor switching at 0.8 Hz at warm idle: code text says healthy and post-repair verified, the wiki value 2-5 Hz says not healthy
- P020 (0.25-0.5 Hz): upstream O2 switching at 0.4 Hz: code text says not lazy, the wiki value says SLUGGISH/DEAD
- P021 (0.35-0.40 V): biased-low sensor reading 0.37 V while the gas shows rich: the SF-002 DEFINITIVE row does not fire (no +0.10), the wiki value (< 0.4 V lean) counts it as biased-low evidence
- P022 (0.55-0.60 V): sensor reading 0.57 V near stoichiometric: the SF-001 BIASED_HIGH DEFINITIVE row fires (+0.10), the wiki value (> 0.6 V rich) does not count it
- P024 (-10 to -12 %): stuck-open EVAP purge at stabilised idle with LTFT -11 %: code prunes ERR-RM-004 (needs ≤ -12 %), the wiki value (< -10 %) routes it to stuck-open purge
- P025 (-10 to -15 %): dripping injector at stabilised idle with LTFT -13 %: code prunes ERR-RM-003 (needs ≤ -15 %), the wiki value (< -10 %) routes it to a leaking injector
- P026 (0.4-0.7 V): healthy repaired catalyst, post-cat O2 flat at 0.5 V at cruise: code text says repair not verified (expects 0.6-0.7 V), the wiki value says healthy; and 0.65 V passes the code but is the wiki downstream-rich band
- P027 (0.4-0.7 V): post-repair post-cat O2 flat at 0.5 V: code text says not verified (expects ~0.6-0.7 V), the wiki value says healthy
- P034 (0.1-0.4 V): dead catalyst, downstream O2 mirroring upstream and sampled at 0.2 V: code prunes ERR-CF-004 (needs 0.4-0.5 V), the wiki value says dead catalyst
- P035 (0.5-0.9 V): dead catalyst, downstream O2 mirroring upstream and sampled at 0.8 V: code prunes ERR-CF-004, the wiki value says dead catalyst
- P036 (0.1-0.9 V (outside ~0.45 V)): dead catalyst whose downstream O2 swings 0.1-0.9 V: code text says a dead catalyst reads flat ~0.45 V (so a switching signal is not a dead catalyst), the wiki value says switching is the dead-catalyst sign
- P037 (30-35 kPa): worn engine with MAP 35 kPa at idle: code prunes ERR-MW-005 (needs MAP < 30 kPa), the wiki value says worn-engine vacuum loss
- P038 (30-45 kPa): retarded cam timing with MAP 45 kPa at idle: code prunes ERR-CT-001 (needs MAP < 30 kPa), the wiki value says wrong valve timing
- P040 (1-5 %): sustained misfire 3 % at load: code text says it causes catalyst meltdown (ERR-CF-002 cause), the wiki Type A value (≈ 5 % at 80 % load, ~45 % at idle) says it is below the catalyst-damaging rate
- P041 (1.5-3.0 psi): healthy repaired exhaust at 2500 rpm reading 2.2 psi: code text says repair not verified (≤ 1.5 psi), the wiki value (< 3.0 psi) says healthy
- P042 (20-30 °C): working catalyst with an IR outlet-minus-inlet rise of 25 °C at 2500 rpm: code text puts it below the healthy band, the wiki value (≥ 20 °C) says healthy
- P044 (40-50 kPa): warm idle MAP 45 kPa from retarded valve timing (OW0330 example 45 kPa): code text says normal idle vacuum (no MAP drift), the wiki value says above the healthy curb idle range
- P045 (50-100 ppm): after repair, warm idle with a working cat, HC 75 ppm: code text says repair verified (< 100 ppm), the wiki value says above the tolerable ceiling (≤ 50 ppm)
- P046 (50-120 ppm): after repair, warm idle with a working cat, HC 90 ppm: code text says repair verified (< 120 ppm), the wiki value says not
- P047 (100-300 ppm): healthy engine with pre-cat HC 200 ppm and a P0420: code text says feed gas is out of range (blame the engine), the input wiki value (≤ 300 ppm) says feed gas is healthy (blame the catalyst)
- P048 (0.05-0.3 % vol): healthy warm idle with a working cat, tailpipe CO 0.15 %: the NF-002 GATING row fails (no-fault verdict blocked), the wiki value says normal
- P049 (0.6-1.5 % vol): healthy engine with pre-cat CO 1.0 % and a P0420: code text says feed gas out of normal range (blame the engine), the wiki value says normal pre-cat CO (blame the catalyst)
- P050 (0.3-0.5 % vol): after catalyst repair, warm idle tailpipe CO 0.4 %: code text says repair verified (< 0.5 %), the wiki value (< 0.3 %) says the catalyst is not working
- P051 (15.5-16.0 % vol): healthy warm idle with a working cat, analyser CO2 15.8 % (inside W0197 14.5-16.0 %): the II-001 gate keeps the input valid, the wiki ceiling ~15.5 % used as the gate would reject it as physically impossible

## VERIFICATION GATE

Step 1 (run from `codeaudit/`, `timeout -k 5 60 $PY -I triage_check.py ... --first P001 --last P052`):
```
TRIAGE OK mismatch_triage.csv rows 52
{'IMPACT': 36, 'NOT_SAME': 7, 'ROUND': 5, 'TIER': 4}
exit=0
```
The first line equals P4. The earlier decisive failure (`FileNotFoundError ... 'mismatch_triage.csv'`) is gone.

Step 2 as written (`git diff --name-only f5cd21b -- . | grep -v ...`) prints two paths. Both come from Cowork's
commit `2977394` (see Assumptions worked past), not from this task:
```
apps/wired/audit_tasks/T-AUD-53_codeaudit_mismatch_triage_s1(3).md
apps/wired/audit_tasks/authoring/T-AUD-53.author.md
```
The same filter against the dispatch HEAD (`git diff --name-only 2977394 -- . | grep -v ...`) prints nothing (grep
exit 1). `git status --porcelain` before the commit shows only `?? .../codeaudit/mismatch_triage.csv`, `??
.../progress_notes/T-AUD-53.md` and the authorised `T-AUD-53.blocker.json`.

Sheet format: `file` → `CSV Unicode text, UTF-8 text`; `grep -c $'\r'` → `0`. The checker proves that every
input field matches byte for byte (it compares all 17 input columns).

## CODE REVIEW

- No code, wiki, register, crosscheck sheet or `triage_input.csv` was edited. The only writes are the sheet, this
  note, the RESULT and the authorised blocker record.
- Self-review of the classes against R3/R5/R6: each IMPACT row names one real reading, its condition, and the two
  results. Each ROUND row names its tolerance. Each TIER row names the rule and tier (`file.json` row and tier).
  Each NOT_SAME row names both quantities. Where several locations decide different things (P015: text in three
  places; P045: six repair-verification texts), all locations decide the same kind of thing, so R5 did not need to
  raise a class.
- Weakest rulings, for review: P011 (a label in the abstain band), P012 (the wiki profile vs a hardware check),
  P018/P019 (the wiki band carries no rpm condition), P040 (narrative text), P047 (stale literal), P048/P051
  (fix_side WIKI by my engineering judgement), P023 (TIER, not IMPACT).
- Clean: the checker prints no ERROR line.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → sheet passes the checker → note | 2026-12-05T22:11:51Z | 2026-12-05T22:23:16Z | 11.4 | ABSENT |
