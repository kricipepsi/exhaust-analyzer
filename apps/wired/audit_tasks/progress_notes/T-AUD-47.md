# T-AUD-47 — COMLab code ↔ wiki, slice 2 of 7 (`CK0287`–`CK0495`)

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-47` (expected per lane rule), `git status --porcelain` clean at initial start, 186 `RULE` rows with `claim_id` from `CK0287` to `CK0495`, 1117 total `RULE` rows, all preconditions present (`checked`).
- (b) Test fails for intended reason: `crosscheck.py check` reports 1117 `verdict 'RULE'` errors and 0 other `ERROR` lines.
- (c) Independently derived decisive expected value compared with test: 1117 total `RULE` rows minus 186 slice `RULE` rows = 931 remaining `RULE` rows (P4); baseline matches 1117.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: Rule the 186 `RULE` rows from `CK0287` to `CK0495` in `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` against the wiki registers and `wiki_claims_closing.csv`, modifying only `wiki_claim`, `wiki_value`, `verdict`, and `note` on those rows. The decisive check is `crosscheck.py check` reporting 931 `RULE` errors and 0 other errors, and `git diff` against `a176637` showing 0 non-RULE rows changed, 186 slice rows changed, with first changed row `CK0287` and last changed row `CK0495`.

## Assumptions worked past
- Lane rule overrides: working on `agy/T-AUD-47` instead of `fix/T-AUD-47`; no `git commit`, `git push`, `git switch`, or `git checkout`; Python is `C:/4DApp/.venv/Scripts/python.exe`; RESULT skips git branch/log paste.

## Rulings (186 P2 rows, after R5 correction 1)

Verdict counts: `CODE_ONLY`: 64, `INTERNAL`: 84, `MATCH`: 9, `MISMATCH`: 29 (total 186).

| claim_id | code_value | wiki_claim | wiki_value | verdict | rechecked |
|---|---|---|---|---|---|
| CK0287 | 0.10 |  |  | INTERNAL | kept |
| CK0292 | 0.70 | CW0375 | ≳ 0.80 | MISMATCH | kept |
| CK0295 | 0.70 |  |  | INTERNAL | kept |
| CK0303 | 0.8 |  |  | INTERNAL | kept |
| CK0304 | < 80 |  |  | CODE_ONLY | kept |
| CK0305 | > 800 |  |  | CODE_ONLY | kept |
| CK0306 | > 2.0 |  |  | CODE_ONLY | kept |
| CK0307 | ≥ 2.0 |  |  | CODE_ONLY | kept |
| CK0308 | 0.8 |  |  | INTERNAL | kept |
| CK0309 | < 80.0 | W0420 | < 50 | MISMATCH | changed |
| CK0310 | ≥ 2.0 |  |  | CODE_ONLY | kept |
| CK0311 | 0.75 |  |  | INTERNAL | kept |
| CK0312 | 0.85 |  |  | INTERNAL | kept |
| CK0313 | < -5.0 |  |  | CODE_ONLY | kept |
| CK0314 | < -5.0 |  |  | CODE_ONLY | kept |
| CK0315 | 0.55 |  |  | INTERNAL | kept |
| CK0316 | ≤ -5.0 |  |  | CODE_ONLY | kept |
| CK0317 | ≤ -5.0 |  |  | CODE_ONLY | kept |
| CK0318 | 0.75 |  |  | INTERNAL | kept |
| CK0319 | 0.85 |  |  | INTERNAL | kept |
| CK0320 | P0010-P0023 |  |  | CODE_ONLY | kept |
| CK0321 | -5 – 5 | CW0086 | ±0–5 | MATCH | kept |
| CK0322 | -5 – 5 | CW0086 | ±0–5 | MATCH | kept |
| CK0323 | -5.0 | CW0086 | ±0–5 | MATCH | kept |
| CK0324 | 5.0 | CW0086 | ±0–5 | MATCH | kept |
| CK0325 | -5.0 | CW0086 | ±0–5 | MATCH | kept |
| CK0326 | 5.0 | CW0086 | ±0–5 | MATCH | kept |
| CK0327 | 0.7 |  |  | INTERNAL | kept |
| CK0328 | 0.85 |  |  | INTERNAL | kept |
| CK0329 | P0011-P0024 |  |  | CODE_ONLY | kept |
| CK0330 | 0.7 |  |  | INTERNAL | kept |
| CK0331 | 0.85 |  |  | INTERNAL | kept |
| CK0332 | ≥ 180.0 |  |  | CODE_ONLY | kept |
| CK0333 | < 13.0 |  |  | CODE_ONLY | kept |
| CK0334 | < 80.0 |  |  | CODE_ONLY | kept |
| CK0335 | 0.8 |  |  | INTERNAL | kept |
| CK0336 | 250.0 |  |  | CODE_ONLY | kept |
| CK0337 | 300.0 |  |  | CODE_ONLY | kept |
| CK0338 | 12.5 |  |  | CODE_ONLY | kept |
| CK0339 | 13.0 |  |  | CODE_ONLY | kept |
| CK0340 | 1.5 |  |  | CODE_ONLY | kept |
| CK0341 | 2.0 |  |  | CODE_ONLY | kept |
| CK0342 | < 40.0 |  |  | CODE_ONLY | kept |
| CK0343 | 0.8 |  |  | INTERNAL | kept |
| CK0344 | 0.9 |  |  | INTERNAL | kept |
| CK0345 | 250-600 | W0725 | 250–600 | MATCH | kept |
| CK0346 | 0.9 |  |  | INTERNAL | kept |
| CK0347 | ≥ 250.0 | W0448 | > 500 | MISMATCH | changed |
| CK0348 | ≤ 14.0 | W0447 | < 12 | MISMATCH | changed |
| CK0349 | 0.851 |  |  | INTERNAL | kept |
| CK0351 | ≥ 10.0 |  |  | CODE_ONLY | kept |
| CK0352 | < 50.0 | W0402 | 0–35 | MISMATCH | changed |
| CK0353 | 0.701 |  |  | INTERNAL | kept |
| CK0354 | 0.8 |  |  | INTERNAL | kept |
| CK0355 | ≤ 11.0 | W0447 | < 12 | MISMATCH | changed |
| CK0356 | ≥ 4.0 |  |  | CODE_ONLY | kept |
| CK0357 | 0.8 |  |  | INTERNAL | kept |
| CK0358 | ≥ 13.0 | W0442 | 13.5–14.5 | MISMATCH | changed |
| CK0359 | 0.7 |  |  | INTERNAL | kept |
| CK0360 | 0.8 |  |  | INTERNAL | kept |
| CK0362 | ≥ 150.0 |  |  | CODE_ONLY | kept |
| CK0363 | 0.6 |  |  | INTERNAL | kept |
| CK0364 | 0.75 |  |  | INTERNAL | kept |
| CK0365 | ≤ 0.1 |  |  | CODE_ONLY | kept |
| CK0366 | 0.75 |  |  | INTERNAL | kept |
| CK0367 | ≥ 150.0 |  |  | CODE_ONLY | kept |
| CK0368 | 0.6 |  |  | INTERNAL | kept |
| CK0369 | 0.75 |  |  | INTERNAL | kept |
| CK0370 | 0.75 |  |  | INTERNAL | kept |
| CK0371 | 0.85 |  |  | INTERNAL | kept |
| CK0374 | 0.7 |  |  | INTERNAL | kept |
| CK0375 | 0.75 |  |  | INTERNAL | kept |
| CK0377 | > 0.02 |  |  | CODE_ONLY | kept |
| CK0378 | ≥ 14.0 |  |  | CODE_ONLY | kept |
| CK0379 | ≥ 20.0 |  |  | CODE_ONLY | kept |
| CK0380 | 0.8 |  |  | INTERNAL | kept |
| CK0381 | 0.9 |  |  | INTERNAL | kept |
| CK0382 | < -0.02 |  |  | CODE_ONLY | kept |
| CK0383 | ≤ -10.0 |  |  | CODE_ONLY | kept |
| CK0384 | ≤ -15.0 |  |  | CODE_ONLY | kept |
| CK0385 | 0.8 |  |  | INTERNAL | kept |
| CK0386 | 0.9 |  |  | INTERNAL | kept |
| CK0387 | > 0.03 |  |  | CODE_ONLY | kept |
| CK0388 | < -0.03 |  |  | CODE_ONLY | kept |
| CK0389 | -5.0 |  |  | CODE_ONLY | kept |
| CK0390 | 5.0 |  |  | CODE_ONLY | kept |
| CK0391 | -5.0 |  |  | CODE_ONLY | kept |
| CK0392 | 5.0 |  |  | CODE_ONLY | kept |
| CK0393 | 0.75 |  |  | INTERNAL | kept |
| CK0394 | 0.85 |  |  | INTERNAL | kept |
| CK0395 | P0600-P0699 |  |  | CODE_ONLY | kept |
| CK0396 | 0.85 |  |  | INTERNAL | kept |
| CK0397 | 14 – 16 | W0449 | [14, 18] | MISMATCH | kept |
| CK0398 | 0.7 |  |  | INTERNAL | kept |
| CK0399 | 0.8 |  |  | INTERNAL | kept |
| CK0401 | ≥ 8.0 |  |  | CODE_ONLY | kept |
| CK0402 | 0.851 |  |  | INTERNAL | kept |
| CK0403 | < 0.45 |  |  | CODE_ONLY | kept |
| CK0404 | 0.75 |  |  | INTERNAL | kept |
| CK0405 | 0.85 |  |  | INTERNAL | kept |
| CK0406 | ≥ 200.0 |  |  | CODE_ONLY | kept |
| CK0407 | ≥ 3.0 | W0435 | > 2 | MISMATCH | changed |
| CK0408 | 0.65 |  |  | INTERNAL | kept |
| CK0409 | 0.8 |  |  | INTERNAL | kept |
| CK0410 | ≥ 5.0 | CW0103 | > +5 | MATCH | kept |
| CK0411 | 0.85 |  |  | INTERNAL | kept |
| CK0412 | P0324–P0334 |  |  | CODE_ONLY | kept |
| CK0413 | 0.86 |  |  | INTERNAL | kept |
| CK0414 | 1.01 |  |  | INTERNAL | kept |
| CK0415 | 1.0 |  |  | INTERNAL | kept |
| CK0416 | 0.10 |  |  | INTERNAL | kept |
| CK0417 | 0.05 |  |  | INTERNAL | kept |
| CK0418 | 0.91 |  |  | INTERNAL | kept |
| CK0419 | 0.90 |  |  | INTERNAL | kept |
| CK0420 | ≥ 200.0 | CW0255 | > 800 | MISMATCH | changed |
| CK0421 | 0.86 |  |  | INTERNAL | kept |
| CK0422 | 0.42 |  |  | INTERNAL | kept |
| CK0423 | 0.57 |  |  | INTERNAL | kept |
| CK0424 | 0.10 |  |  | INTERNAL | kept |
| CK0425 | 0.05 |  |  | INTERNAL | kept |
| CK0426 | 0.90 |  |  | INTERNAL | kept |
| CK0427 | > 0.75 |  |  | INTERNAL | kept |
| CK0428 | ≥ 200.0 | CW0255 | > 800 | MISMATCH | changed |
| CK0429 | 0.42 |  |  | INTERNAL | kept |
| CK0430 | 0.60 |  |  | INTERNAL | kept |
| CK0431 | 0.9 |  |  | INTERNAL | kept |
| CK0432 | ~16 | W0194 | ~15.5 | MISMATCH | kept |
| CK0433 | > 16.0 | W0194 | ~15.5 | MISMATCH | kept |
| CK0434 | 0.95 |  |  | INTERNAL | kept |
| CK0435 | 0.95 |  |  | INTERNAL | kept |
| CK0436 | > 18.0 |  |  | CODE_ONLY | kept |
| CK0437 | < 5.0 |  |  | CODE_ONLY | kept |
| CK0438 | 0.95 |  |  | INTERNAL | kept |
| CK0439 | 0.95 |  |  | INTERNAL | kept |
| CK0440 | ≥ 1.05 | W0416 | > 1.05 | MISMATCH | kept |
| CK0441 | ≥ 10.0 |  |  | CODE_ONLY | kept |
| CK0442 | ≥ 5.0 | OW0239 | > +10 | MISMATCH | changed |
| CK0443 | 0.85 |  |  | INTERNAL | kept |
| CK0444 | ≥ 3.0 |  |  | CODE_ONLY | kept |
| CK0445 | > 50.0 |  |  | CODE_ONLY | kept |
| CK0446 | 0.91 |  |  | INTERNAL | kept |
| CK0447 | < 3.5 |  |  | CODE_ONLY | kept |
| CK0448 | ≥ 8.0 |  |  | CODE_ONLY | kept |
| CK0449 | 0.75 |  |  | INTERNAL | kept |
| CK0450 | 0.9 |  |  | INTERNAL | kept |
| CK0451 | 0.9 |  |  | INTERNAL | kept |
| CK0452 | -10 – 10 |  |  | CODE_ONLY | kept |
| CK0453 | > 200 | W0587 | 100–150 | MISMATCH | changed |
| CK0454 | > 200 | W0417 | > 1000 | MISMATCH | changed |
| CK0455 | ≥ 200.0 | W0587 | 100–150 | MISMATCH | changed |
| CK0456 | < 13.0 | W0588 | ~14 | MISMATCH | changed |
| CK0457 | ≥ 1.5 | W0589 | < 0.5 | MISMATCH | changed |
| CK0458 | 0.8 |  |  | INTERNAL | kept |
| CK0459 | 0.70 |  |  | INTERNAL | kept |
| CK0460 | ≥ 200.0 | W0573 | 300–500 | MISMATCH | changed |
| CK0461 | < 13.0 | W0575 | 12.5–13.5 | MISMATCH | changed |
| CK0462 | 0.85 |  |  | INTERNAL | kept |
| CK0463 | 0.95 |  |  | INTERNAL | kept |
| CK0464 | > 95.0 |  |  | CODE_ONLY | kept |
| CK0465 | > 90.0 |  |  | CODE_ONLY | kept |
| CK0466 | > 95.0 |  |  | CODE_ONLY | kept |
| CK0467 | 0.9 |  |  | INTERNAL | kept |
| CK0468 | < 12 | W0488 | 11–13 | MISMATCH | kept |
| CK0469 | < 30.0 |  |  | CODE_ONLY | kept |
| CK0471 | 0.8 |  |  | INTERNAL | kept |
| CK0472 | > 400 |  |  | CODE_ONLY | kept |
| CK0473 | > 400 |  |  | CODE_ONLY | kept |
| CK0474 | < 13.0 |  |  | CODE_ONLY | kept |
| CK0475 | ≥ 1.5 |  |  | CODE_ONLY | kept |
| CK0476 | ≥ 200.0 |  |  | CODE_ONLY | kept |
| CK0477 | 0.75 |  |  | INTERNAL | kept |
| CK0478 | 0.85 |  |  | INTERNAL | kept |
| CK0479 | P0010-P0025 |  |  | CODE_ONLY | kept |
| CK0480 | 0.7 |  |  | INTERNAL | kept |
| CK0481 | 0.85 |  |  | INTERNAL | kept |
| CK0482 | P0300-P0312 |  |  | CODE_ONLY | kept |
| CK0483 | > 200 | W0417 | > 1000 | MISMATCH | changed |
| CK0484 | < 4.0 | W0419 | > 3.0 | MISMATCH | changed |
| CK0485 | ≥ 200.0 | W0417 | > 1000 | MISMATCH | changed |
| CK0486 | < 13.0 | W0418 | < 10 | MISMATCH | changed |
| CK0487 | < 80.0 | W0420 | < 50 | MISMATCH | changed |
| CK0488 | < 4.0 | W0419 | > 3.0 | MISMATCH | changed |
| CK0489 | 0.8 |  |  | INTERNAL | kept |
| CK0491 | ≥ 500.0 | W0600 | > 500 | MATCH | kept |
| CK0493 | < 250.0 |  |  | CODE_ONLY | kept |
| CK0495 | < 0.94 |  |  | CODE_ONLY | kept |

## VERIFICATION GATE
- Step 1 (`crosscheck.py check`): `931` (`verdict 'RULE'` remaining for slices 3–7), `0` (other `ERROR` lines). Baseline was `1117`, `0`.
- Step 2 (`git diff -U0 a176637 -- crosscheck_comlab.csv`): `0` (no non-RULE row changed), `186` (all slice rows changed), `CK0287` (first changed row), `CK0495` (last changed row).
- `git status --porcelain`: `crosscheck_comlab.csv` (M), `T-AUD-47.md` (??), `RESULT_T-AUD-47.md` (??) (plus task/authoring edits from correction 1).

## CODE REVIEW
- Only `wiki_claim`, `wiki_value`, `verdict`, and `note` fields on the 186 `RULE` rows from `CK0287` to `CK0495` were modified.
- R5 re-check covered all 87 `CODE_ONLY` and 84 `INTERNAL` rows from run 1 against R3: 23 `CODE_ONLY` rows changed to `MISMATCH` (Cowork's 21 leads plus `CK0442` vs `OW0239` and `CK0454` vs `W0417`), 64 `CODE_ONLY` rows kept (with fault-name grep patterns added where `condition` names a fault), and all 84 `INTERNAL` rows kept.
- All 9 `MATCH` rows (`CK0321`–`CK0326`, `CK0345`, `CK0410`, `CK0491`) match root wiki claims of the same quantity under the same condition (R3).
- All 29 `MISMATCH` rows record the wiki value and state the difference in one sentence (including RPM-point disclosure where the wiki states idle and 2500 rpm).
- All `wiki_claim` IDs exist in the wiki registers and are root claims (empty `same_as`).
- CSV written with Python `csv.DictWriter` in UTF-8 with `\n` line endings; header and all other rows are byte-for-byte unchanged.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
implement+verify (run 1) | 2026-12-05T20:31:13Z | 2026-12-05T20:35:15Z | 4 | ABSENT
correction 1 (R5) | 2026-12-05T21:37:42Z | 2026-12-05T21:39:32Z | 2 | ABSENT
