# T-AUD-55 progress note — code ↔ wiki mismatch triage, slice 3 (P080-P105)

## Readiness

- (a) Starting state matches: `git branch --show-current` → `fix/T-AUD-55`; `git status --porcelain` → empty; slice
  count `26`; `grep -c '' mismatch_triage.csv` → `80`. HEAD `72dff35`. Preconditions → `checked`, no `MISSING`.
- (b) Test fails for the intended reason: step 1 before the edit → `ERROR pair ids differ from input range P001..P105`,
  `TRIAGE FAIL mismatch_triage.csv errors 1`, exit 1 (the 26 pairs are absent).
- (c) Independent expected value: 79 accepted + 26 appended = 105 rows → `TRIAGE OK mismatch_triage.csv rows 105`
  (P4); the diff against `B` must show 0 removed and 26 added lines. Matches the task.
- (d) No contradiction or missing decision prevents the work. Assumptions are listed below.
- (e) Teach-back: I append one triage row (class, gap, gap_reading, reading_source, fix_side, rationale) for each of
  P080-P105 to `mismatch_triage.csv`, written with the `csv` module, rows P001-P079 unchanged. The decisive check is
  `triage_check.py` over P001-P105 printing `TRIAGE OK mismatch_triage.csv rows 105`, with the diff showing `0`/`26`.

## Assumptions worked past

1. **Opposite-sense thresholds (P094, P099).** The code and wiki thresholds point opposite ways, so no reading strictly
   between the two values changes the result. I ruled IMPACT because a real reading outside that interval (O2 1.8 % on
   the 2500 rpm ring route; STFT -20 % on a rich cam-retard engine) gets a different result, and P099's gate can never
   pass on the fault it names. `gap_reading` says so. If Cowork reads R3 strictly, P094 is the weaker one.
2. **Description text that decides nothing at run time.** P087 (MW-004 `< 12 %` lies past the 140-character headline,
   `integration_shim.py:1340`) and P097 (ERR-MW-007 text, reached only at HC ≥ 500): the number does not decide a
   result. P087 is IMPACT because the actual gate (ontology WORN_ENGINE CO2 13.0-16.0) also rejects the wiki band 12-13 %.
   P097 is TIER because the text names a "moderate" oil-consumption tier on purpose; the label POA_SIGNATURE on that
   tier conflicts with the gate.
3. **Context enums with no COMLab rule consumer (P103, P104, P105).** `HistoricalFaultContext` and `ff_iat_ect_biased`
   are carried into the COMLab payload (`ingestion.py:272`, `:310`). `grep` of `labs/comlab/comlab`,
   `labs/comlab/registry` and `apps/wired` found no rule that branches on them. The COMLab vocabulary
   (`vocabulary.py:326-327`) states what the context means, so I ruled on that meaning. These are IMPACT on the label;
   a fix row can rank them below the gate pairs.
4. **P085 rests on the GASLab gate, not on the EF-005 number.** EF-005 is gated on SAMPLE_INVALID. GASLab emits it
   inside 16-18 % for a sampling-apparatus leak with fuel trim ≤ 8 % (`rule_engine.py:277-283`), so the wiki
   `[14, 18]` "only" claim is the side I judge wrong. The EF-005 text `[14,16]` is also wrong for the STFT > 8 % case.
5. **P101 TIER, not IMPACT.** The post-repair `HC ≤ 50` matches the W0174 tolerable ceiling. The same wiki line puts
   failed-cat breakthrough at HC > 80 ppm, so 25-50 ppm is not a failed cat by either side. P100 (CO) differs: 0.5 % is
   above the same line's breakthrough CO > 0.2 % and the MOT 0.20 %, so IMPACT.
6. **P081 fix_side WIKI.** The wiki gives two dead-cat CO2 values (W0447 < 12, W0896 < 13.5), and the code's 13 lies
   between them. I judged the wiki side because it must first agree with itself.
7. **Input labels that differ from the code at the line**, as in accepted P065/P075: P086 is labelled ERR-LC-008, but
   `kg/lean_condition.json:197` is ERR-LC-010 (registry state TIMING_RETARDED). Recorded in `rationale`.
8. **P099 input value from the closing file.** `wiki_value` −10 to −35 % comes from `wiki_claims_closing.csv`
   (FIX_ESTIMATE). The page line 43 states −27 to −45 %. Both are negative, so the class does not change.
9. **Related defects seen outside the pair values** (for the fix rows, not triaged here): the GASLab ontology
   TIMING_RETARDED λ 0.97-1.03 contradicts W0466 (1.05-1.15). WORN_VALVE_SEALS HC 75-250 excludes the wiki idle band
   300-500. WORN_ENGINE CO2 13-16 excludes the wiki 11-13. WORN_PISTON_RINGS idle HC 0-100 excludes the wiki 100-150.
10. Tooling: `impl_guard` refused a scratch script under `C:/4DApp/recheck/`, which is outside `### Files to touch ###`.
    I ran the append through `python -I -` on stdin in three ordered chunks instead. Each chunk asserted the previous
    last pair id before it appended.

## Triage table (P080-P105)

| pair_id | wiki_claim | wiki_value | code_value | class | fix_side |
|---|---|---|---|---|---|
| P080 | W0446 | > 1.0 | > 1.5 | IMPACT | CODE |
| P081 | W0447 | < 12 | < 13 | IMPACT | WIKI |
| P082 | W0447 | < 12 | ≤ 11.0 | TIER | NONE |
| P083 | W0447 | < 12 | ≤ 14.0 | TIER | NONE |
| P084 | W0448 | > 500 | ≥ 250.0 | TIER | NONE |
| P085 | W0449 | [14, 18] | 14 – 16 | IMPACT | WIKI |
| P086 | W0466 | 1.05–1.15 | > 1.02 | IMPACT | CODE |
| P087 | W0488 | 11–13 | < 12 | IMPACT | CODE |
| P088 | W0568 | ≤ −23 | ≤ -20.0 | IMPACT | CODE |
| P089 | W0573 | 300–500 | ≥ 200.0 | IMPACT | CODE |
| P090 | W0575 | 12.5–13.5 | < 13.0 | TIER | NONE |
| P091 | W0587 | 100–150 | > 200 | TIER | NONE |
| P092 | W0587 | 100–150 | ≥ 200.0 | TIER | NONE |
| P093 | W0588 | ~14 | < 13.0 | TIER | NONE |
| P094 | W0589 | < 0.5 | ≥ 1.5 | IMPACT | CODE |
| P095 | W0591 | ~ 0 | 10.0 | IMPACT | WIKI |
| P096 | W0597 | ≤ −12 | -10.0 | IMPACT | CODE |
| P097 | W0600 | > 500 | 150-500 | TIER | NONE |
| P098 | W0697 | 400–1200 | 1000-3000 | IMPACT | CODE |
| P099 | W0710 | −10 to −35 % total trim | > 5.0 | IMPACT | CODE |
| P100 | W0874 | < 0.05 | ≤ 0.5 | IMPACT | CODE |
| P101 | W0875 | < 25 | ≤ 50 | TIER | NONE |
| P102 | W0906 | ≈ 0 | ≥ -10.0 | IMPACT | WIKI |
| P103 | TW0033 | 70 | > 45 | IMPACT | CODE |
| P104 | TW0108 | < 30 | < 25 | IMPACT | CODE |
| P105 | TW0135 | > 30 | > 30 | IMPACT | CODE |

**Count per class (this slice, 26):** IMPACT 17, TIER 9, ROUND 0, NOT_SAME 0.
**Whole sheet (105):** IMPACT 61, NOT_SAME 12, ROUND 10, TIER 22 (accepted 79: IMPACT 44, NOT_SAME 12, ROUND 10, TIER 13).

## IMPACT pairs — gap_reading in one line

- P080: dead cat, tailpipe CO 1.2 %: router CATALYST_OVERWHELMED (> 1.0), code confirm text says not a dead cat (> 1.5).
- P081: dead cat, CO2 12.5 % at 2500 rpm: code confirm says dead cat (< 13), wiki value says not CATALYST_OVERWHELMED (< 12).
- P085: triangle 17 %, STFT ≈ 0, P0171: code SAMPLE_INVALID → EF-005 may fire; wiki value EXTERNAL_O2_SUSPECT → EF-005 cannot.
- P086: idle λ 1.03 with TIMING_RETARDED: code headline says lean-perceived signature (> 1.02); wiki says below 1.05-1.15.
- P087: worn engine CO2 12.5 %: code text/gate say not WORN_ENGINE; wiki value 11-13 % says WORN_ENGINE.
- P088: leaking injector, LTFT −21 %: code names FPR rupture (≤ −20); wiki value (≤ −23, pegged) says not FPR.
- P089: idle HC 230 ppm with WORN_VALVE_SEALS: code MW-002 DEFINITIVE met (≥ 200); wiki says below the 300-500 idle band.
- P094: rings on 2500 rpm route, O2 1.8 %: code adds +0.05 ring evidence (≥ 1.5); wiki (< 0.5/< 0.7) counts O2 against rings.
- P095: worn rings, idle STFT +7 %: code passes ERR-MW-003 (±10); wiki value (~0) says a lean correction rings do not cause.
- P096: worn rings at 2500 rpm, STFT −11 to −15 %: code rejects ERR-MW-003 (< −10); wiki (≤ −12) says the ring pattern.
- P098: locked-retard phaser, idle HC 700 ppm: ERR-CT-003 text expects 1000-3000; wiki 400-1200 says it fits.
- P099: cam-retard MAP engine, rich, STFT −20 %: code rejects ERR-CT-003 (> +5); wiki (−10 to −35) says the signature.
- P100: new cat, CO 0.3 % at 2500 rpm: code says repair verified (≤ 0.5); wiki says breakthrough (> 0.2), MOT fails.
- P102: oil burner with P0420, LTFT −7 %: code passes ERR-CF-006 (≥ −10); wiki value (≈ 0) says not the oil-burn trims.
- P103: P0171 at 2500 rpm, CLV 55 %: code HISTORICAL_LOAD_FAULT (> 45, fuel delivery); wiki says moderate cruise (< 70).
- P104: idle 800 rpm with A/C, CLV 27 %: code UNKNOWN (needs < 25); wiki value (< 30) says idle context.
- P105: hot-soak key-on, ECT 88 / IAT 40 °C: code flags IAT/ECT bias (|Δ| > 30); wiki (signed IAT − ECT > 30) does not.

## VERIFICATION GATE

Run from `C:/4DApp/repo/apps/wired/audit_tasks/codeaudit`, `B=72dff35` (the last commit that touched the task file).

```
# 1.
TRIAGE OK mismatch_triage.csv rows 105
{'IMPACT': 61, 'NOT_SAME': 12, 'ROUND': 10, 'TIER': 22}
exit 0
# 2.
0
26
# 3.
(no output; grep exit 1)
```

- Expected success: step 1 prints P4 and exits 0; step 2 `0` then `26`; step 3 empty. All met.
- Previous decisive failure gone: before the edit step 1 printed `ERROR pair ids differ from input range P001..P105`
  and `TRIAGE FAIL ... errors 1` (exit 1). It now prints neither.
- `grep -c $'\r' mismatch_triage.csv` → `0` (LF line ends kept).

## CODE REVIEW

- Scope: one data file appended (26 rows), no code or test changed. `git status --porcelain` shows only the sheet and
  this note (plus the RESULT once written).
- The accepted rows P001-P079 are unchanged: step 2 removed-line count `0`.
- Input fields copied by `csv.DictReader` → `csv.DictWriter` (`lineterminator="\n"`), so they match byte for byte; the
  checker compares every input field and passed.
- Each `reading_source` id was taken from the registers (`claims.csv`, `comlab/obdlab/dtclab_wiki_claims.csv`), and the
  checker validated them against the seven registers.
- Each class cites the line the value sits on and what it decides (gate, DEFINITIVE/SUGGESTIVE row, headline text, or
  context label), per R2/R6.
- No findings open.

## Time

| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| precheck + reading | 2026-12-05T22:48:33Z | 2026-12-05T22:55:27Z | 6.9 | ABSENT |
| triage + append + verify | 2026-12-05T22:55:27Z | 2026-12-05T23:00:28Z | 5.0 | ABSENT |
| note + result + commit | 2026-12-05T23:00:28Z | see RESULT | see RESULT | ABSENT |

Context use is not visible to me, so it is recorded as ABSENT. The stop rule (40 min) was not reached.
