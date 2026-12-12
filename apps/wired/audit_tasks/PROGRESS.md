# audit — Progress Ledger (app-scoped fix rows from `audit/FIX_PLAN.md`)

**Tasks dir:** `apps/wired/audit_tasks/` · **Mode:** STRICT · **ID prefix:** `T-AUD-` (ceiling 99)
**Scope:** the app-scoped rows of the 2026-10-17 audit (T-AUD-1a, T-AUD-1b, later T-AUD-10). Lab-scoped rows
(T-AUD-2, 3, 5, 8, 9) get packs in their lab's own `tasks/`. Source of every row: `audit/FIX_PLAN.md`.
**Branch rule:** one `fix/<ID>` branch per row, cut from `audit-r2`; never `main` (`main` redeploys Render).
**Last updated:** 2026-11-02 (Windows Cowork: rewritten to the loop column contract; T-AUD-1a re-authored).

Gate blocks go in `progress_notes/<ID>.md`. Cells stay under 120 characters and never contain `|`.

**Era 1 (closed 2026-12-06, T-LOOP-35):** done, superseded and deleted rows up to T-AUD-115 moved verbatim to `PROGRESS_ERA1.md`. Open rows stay here.

**Era 2 (closed 2026-12-08, Windows Cowork overnight):** 165 done, superseded and deleted rows up to T-AUD-248 moved verbatim to `PROGRESS_ERA2.md` (PROGRESS.md crossed the 90000 B era threshold; `gen_dispatch --check` failed). Open rows stay here.

**Era 3 (closed 2026-12-10, Windows Cowork):** 176 done, superseded and done-superseded rows moved verbatim to `PROGRESS_ERA3.md`. Open rows stay here.

**Era 5 (closed 2026-12-12, Windows Cowork overnight):** 102 closed rows moved verbatim to `PROGRESS_ERA5.md` (PROGRESS.md crossed the 90000 B era threshold; `gen_dispatch.py --check` failed). Open rows stay here.

## Task log

| ID | Task file | Status | Blocked by | Date | Score | Note |
|---|---|---|---|---|---|---|
| T-AUD-22 | (umbrella, split 2026-11-14: inventory T-AUD-22a gaslab, then comlab and rest slices; register `codeaudit/`; VINLab out, parked) | pending | — | 2026-11-13 | — | **Operator-ordered 2026-11-13 ("0.45 can also be in code").** Audit every domain-valued literal in the production code of all labs (`labs/{gaslab,comlab,obdlab,dtclab,vinlab,dnalab,symptomlab}`, `apps/wired`, `apps/ui`; tests excluded) and in the data files they load (ontology YAML, CSV/JSON tables): emission thresholds, λ/AFR windows, trim bands, PID ranges, Euro-class tables, DTC maps. Per literal: file:line, value, the citation it carries, the cited source text, a firecrawl-fetched primary source, verdict CONFIRMED / CONTRADICTED / UNSOURCED / CITATION-WRONG. Also flag any literal that contradicts the auditor's own knowledge (CLAUDE.md DISPUTE rule). Known seeds: CO 0.45 % in `gas_lab_ontology.yaml:44,98`, `rule_engine.py:370`, `resolution.py:448` (legal idle limit 0.3 %); `resolution._EURO_THRESHOLDS` (Euro 4 idle 0.2 = the fast-idle limit). Runs with T-GASA-WIKIAUDIT (shared source register); output: a register plus one fix row per CONTRADICTED value. Until it reports, no code literal is treated as verified. Split per lab if the estimate passes 90 min |

**Status values:** `pending` · `in_progress` · `done` · `blocked` · `deferred` · `superseded`
**Score** (column 6, checked by `ops/gen_dispatch.py`): the routing score `N/5`, the same `N` as the file name's `(N)`.
**Runnability:** `pending` = runnable now (the spec exists and every Blocked-by is `done`); otherwise `deferred`.
| T-AUD-518 | (not authored) | pending | T-AUD-492 | 2026-12-11 | — | Update the operator's page https://5gasdiagnostic.com/blog/lambda-calculator-accuracy.html once the lambda questions settle (operator 2026-12-11). Known now: healthy analyser-vs-wideband agreement is <= 0.011 at idle and <= 0.024 at full load (Warguła 2026), tighter than the page's +-0.03-0.05; E10 shifts lambda (T-AUD-414). Needs the page source from the operator (no live web). Waits on T-AUD-414 and T-AUD-416 Q03 (HC factor). |
| T-AUD-615 | (inline, Cowork, tier 1) | done | T-AUD-606 | 2026-12-12 | 1/5 | `labs/comlab/comlab/config/proposals/entries.yaml:331-341` COMLab-F `measured_category_frequencies` rough_idle_shudder: 64 % / 21 % / 15 % with status `measured` come from one RepairPal page for a 2014 BMW 328d (a diesel; per-model boilerplate, T-AUD-441); 64 % is derived (100 - 21 - 15), not in the source (T-AUD-606 CK1436). Drop the numbers, keep the order, status says why. No reader (`_load_prior_table` reads another file). Pass: comlab suite, registers, facts OK. **DONE 2026-12-12 overnight inline.** Shares replaced by "listed first/second/third (no share)", status `not_measured` with the reason. comlab 1091 passed, 5 skipped; comlab-code re-key changed 3; CK1436-1438 values to the line text (crosscheck synced); claims and facts OK (counts unchanged). Second review: lane Hydrogen high, APPROVE WITH NITS (`recheck/codex/T-AUD-615_lane_review.md`): sibling per_tier_bands set to estimated, entry id fixed; crosscheck note text left as history. |
| T-AUD-616 | (inline, Cowork, tier 1) | done | T-AUD-606 | 2026-12-13 | — | Research answer 13 (Perplexity, operator 2026-12-13) filed as `C:/4DApp/external_research/answers/13.answer.md`; 3 anchors ruled in `labs/gaslab/audit_tasks/wikiaudit/RULINGS.csv`, all OPEN -> PARTLY (direction only, no source magnitude): CK0014 rich fault fades idle -> 2500 rpm (TRADE, vehicleservicepros; +0.05 is the tool cut-off); CK0345 CT-010 idle HC 250-600 ppm (SAE 720121: vehicle HC up with overlap from misfire; the lean lambda 1.03-1.08 is not supported, the source says richer); CK1506 purge stuck open +5..+15 % fuel (SECONDARY only; EPA bound 0.1-0.2 % vapour, no net change) with DISPUTE (effect likely small). FACTS.csv rebuilt, facts check OK, OPEN 67 -> 64. Commit `7cb199b2` on `audit-T-AUD-fixes-20261211`. No code change: no source gives a replacement value. |
