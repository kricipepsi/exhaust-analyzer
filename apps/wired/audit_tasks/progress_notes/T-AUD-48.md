# T-AUD-48 — COMLab code ↔ wiki, slice 3 of 7 (`CK0497`–`CK0709`)

## Readiness challenge
- (a) Starting state matches task: branch `agy/T-AUD-48` (expected per lane rule), `git status --porcelain` clean at initial start, 186 `RULE` rows with `claim_id` from `CK0497` to `CK0709`, 931 total `RULE` rows, all preconditions present (`checked`).
- (b) Test fails for intended reason: `crosscheck.py check` reports 931 `verdict 'RULE'` errors and 0 other `ERROR` lines.
- (c) Independently derived decisive expected value compared with test: 931 total `RULE` rows minus 186 slice `RULE` rows = 745 remaining `RULE` rows (P4); baseline matches 931.
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: Rule the 186 `RULE` rows from `CK0497` to `CK0709` in `apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv` against the wiki registers and `wiki_claims_closing.csv`, modifying only `wiki_claim`, `wiki_value`, `verdict`, and `note` on those rows. The decisive check is `crosscheck.py check` reporting 745 `RULE` errors and 0 other errors, and `git diff` against `6539443` showing 0 non-RULE rows changed, 186 slice rows changed, with first changed row `CK0497` and last changed row `CK0709`.

## Assumptions worked past
- Lane rule overrides: working on `agy/T-AUD-48` instead of `fix/T-AUD-48`; no `git commit`, `git push`, `git switch`, or `git checkout`; Python is `C:/4DApp/.venv/Scripts/python.exe`; RESULT skips git branch/log paste.

## Rulings (186 P2 rows)

Verdict counts: `CODE_ONLY`: 75, `INTERNAL`: 75, `MATCH`: 17, `MISMATCH`: 19 (total 186).

| claim_id | code_value | wiki_claim | wiki_value | verdict |
|---|---|---|---|---|
| CK0497 | 0.82 |  |  | INTERNAL |
| CK0500 | ≥ 500.0 | W0600 | > 500 | MATCH |
| CK0502 | < 0.15 |  |  | CODE_ONLY |
| CK0504 | ≥ 0.99 |  |  | CODE_ONLY |
| CK0506 | ≤ 1.01 |  |  | CODE_ONLY |
| CK0508 | < 200.0 |  |  | CODE_ONLY |
| CK0510 | 0.82 |  |  | INTERNAL |
| CK0512 | 0.9 |  |  | INTERNAL |
| CK0513 | ≥ 200.0 | W0417 | > 1000 | MISMATCH |
| CK0514 | ≥ 1.5 | W0419 | > 3.0 | MISMATCH |
| CK0515 | 0.851 |  |  | INTERNAL |
| CK0516 | ≥ 8.0 |  |  | CODE_ONLY |
| CK0517 | ≥ 5.0 |  |  | CODE_ONLY |
| CK0518 | 0.8 |  |  | INTERNAL |
| CK0520 | ≤ -5.0 |  |  | CODE_ONLY |
| CK0521 | 0.8 |  |  | INTERNAL |
| CK0524 | < 50.0 | W0402 | 0–35 | MISMATCH |
| CK0525 | 0.6 |  |  | INTERNAL |
| CK0526 | 0.7 |  |  | INTERNAL |
| CK0527 | ≥ 200.0 | W0417 | > 1000 | MISMATCH |
| CK0528 | ≥ 1.5 | W0419 | > 3.0 | MISMATCH |
| CK0529 | 0.85 |  |  | INTERNAL |
| CK0530 | 0.65 |  |  | INTERNAL |
| CK0531 | 0.75 |  |  | INTERNAL |
| CK0532 | 0.9 |  |  | INTERNAL |
| CK0533 | 0.9 |  |  | INTERNAL |
| CK0535 | 0.3 | W0185 | 0.1 – 0.3 | MATCH |
| CK0536 | ≥ 14.5 | W0404 | 14.5–15.5 % CO2 | MATCH |
| CK0537 | 0.5 | W0405 | 0–0.35 | MISMATCH |
| CK0538 | ≤ 50.0 | W0406 | < 100 | MISMATCH |
| CK0539 | 0.97 | CW0243 | 0.97–1.03 | MATCH |
| CK0540 | 1.03 | CW0243 | 0.97–1.03 | MATCH |
| CK0541 | 0.93 |  |  | INTERNAL |
| CK0542 | 0.93 |  |  | INTERNAL |
| CK0543 | ≤ 30.0 | W0402 | 0–35 | MISMATCH |
| CK0544 | ≤ 0.05 | W0185 | 0.1 – 0.3 | MISMATCH |
| CK0545 | ≥ 14.6 | W0404 | 14.5–15.5 % CO2 | MISMATCH |
| CK0546 | ≤ 0.5 | W0405 | 0–0.35 | MISMATCH |
| CK0547 | 50.0 | W0406 | < 100 | MISMATCH |
| CK0548 | 0.97 | CW0243 | 0.97–1.03 | MATCH |
| CK0549 | 1.03 | CW0243 | 0.97–1.03 | MATCH |
| CK0550 | 0.96 |  |  | INTERNAL |
| CK0551 | 0.96 |  |  | INTERNAL |
| CK0552 | < 5 | W0350 | < 5.0 | MATCH |
| CK0553 | < 400 |  |  | CODE_ONLY |
| CK0554 | ≥ 10 |  |  | CODE_ONLY |
| CK0555 | < 400 |  |  | CODE_ONLY |
| CK0556 | < 5.0 | W0350 | < 5.0 | MATCH |
| CK0557 | -1.0 |  |  | CODE_ONLY |
| CK0558 | 1.0 |  |  | CODE_ONLY |
| CK0559 | -1.0 |  |  | CODE_ONLY |
| CK0560 | 1.0 |  |  | CODE_ONLY |
| CK0561 | 0.8 |  |  | INTERNAL |
| CK0562 | 0.85 |  |  | INTERNAL |
| CK0563 | < 5 |  |  | CODE_ONLY |
| CK0564 | < 10 |  |  | CODE_ONLY |
| CK0565 | < 400 |  |  | CODE_ONLY |
| CK0566 | ≥ 8 |  |  | CODE_ONLY |
| CK0567 | < 400 |  |  | CODE_ONLY |
| CK0568 | < 5.0 |  |  | CODE_ONLY |
| CK0569 | < 10.0 |  |  | CODE_ONLY |
| CK0570 | -1.0 |  |  | CODE_ONLY |
| CK0571 | 1.0 |  |  | CODE_ONLY |
| CK0572 | -1.0 |  |  | CODE_ONLY |
| CK0573 | 1.0 |  |  | CODE_ONLY |
| CK0574 | 0.8 |  |  | INTERNAL |
| CK0575 | 0.85 |  |  | INTERNAL |
| CK0576 | < 400 |  |  | CODE_ONLY |
| CK0577 | > 400 |  |  | CODE_ONLY |
| CK0578 | < 400 |  |  | CODE_ONLY |
| CK0579 | < 8.0 | W0351 | 5.0 ≤ x < 8.0 | MATCH |
| CK0580 | 0.75 |  |  | INTERNAL |
| CK0581 | 0.85 |  |  | INTERNAL |
| CK0582 | 0.8 |  |  | INTERNAL |
| CK0583 | 0.9 |  |  | INTERNAL |
| CK0584 | 0.85 |  |  | INTERNAL |
| CK0585 | < 400 |  |  | CODE_ONLY |
| CK0586 | 0.8 |  |  | INTERNAL |
| CK0587 | 0.9 |  |  | INTERNAL |
| CK0588 | < 400 |  |  | CODE_ONLY |
| CK0589 | 0.8 |  |  | INTERNAL |
| CK0590 | 0.9 |  |  | INTERNAL |
| CK0592 | ≥ 108.0 |  |  | CODE_ONLY |
| CK0593 | > 1000.0 |  |  | CODE_ONLY |
| CK0594 | 0.8 |  |  | INTERNAL |
| CK0595 | 0.85 |  |  | INTERNAL |
| CK0597 | > 105.0 |  |  | CODE_ONLY |
| CK0598 | 0.75 |  |  | INTERNAL |
| CK0599 | 0.85 |  |  | INTERNAL |
| CK0601 | > 115.0 |  |  | CODE_ONLY |
| CK0602 | 0.8 |  |  | INTERNAL |
| CK0603 | 0.82 |  |  | INTERNAL |
| CK0605 | < 1000 |  |  | CODE_ONLY |
| CK0606 | > 105.0 |  |  | CODE_ONLY |
| CK0607 | < 1000.0 |  |  | CODE_ONLY |
| CK0608 | 0.65 |  |  | INTERNAL |
| CK0609 | 0.7 |  |  | INTERNAL |
| CK0611 | < 0.97 | W0411 | < 0.95 | MISMATCH |
| CK0612 | ≤ -10.0 |  |  | CODE_ONLY |
| CK0613 | ≤ -5.0 |  |  | CODE_ONLY |
| CK0614 | 0.9 |  |  | INTERNAL |
| CK0615 | ≤ -8.0 |  |  | CODE_ONLY |
| CK0616 | 0.75 |  |  | INTERNAL |
| CK0617 | 0.8 |  |  | INTERNAL |
| CK0619 | ≤ -5.0 |  |  | CODE_ONLY |
| CK0620 | 0.7 |  |  | INTERNAL |
| CK0621 | 0.75 |  |  | INTERNAL |
| CK0622 | ≤ -15.0 |  |  | CODE_ONLY |
| CK0623 | 0.8 |  |  | INTERNAL |
| CK0624 | 0.9 |  |  | INTERNAL |
| CK0625 | 0.9 |  |  | INTERNAL |
| CK0626 | < -0.05 |  |  | CODE_ONLY |
| CK0627 | ≥ 0.55 | OW0156 | > 0.6 | MISMATCH |
| CK0628 | 0.85 |  |  | INTERNAL |
| CK0630 | > 0.05 |  |  | CODE_ONLY |
| CK0631 | ≤ 0.35 | OW0154 | < 0.4 | MISMATCH |
| CK0632 | 0.85 |  |  | INTERNAL |
| CK0634 | < 0.20 | OW0078 | < 0.2 | MATCH |
| CK0635 | > 0.80 | OW0079 | > 0.85 | MISMATCH |
| CK0636 | > 0.05 |  |  | CODE_ONLY |
| CK0637 | < -0.05 |  |  | CODE_ONLY |
| CK0638 | ≥ 0.8 | OW0079 | > 0.85 | MISMATCH |
| CK0639 | ≤ 0.2 | OW0078 | < 0.2 | MATCH |
| CK0640 | 0.82 |  |  | INTERNAL |
| CK0641 | 0.9 |  |  | INTERNAL |
| CK0643 | ~1 | TW0238 | ≈ 1 | MATCH |
| CK0644 | > 0.05 |  |  | CODE_ONLY |
| CK0645 | < -0.05 |  |  | CODE_ONLY |
| CK0646 | ≥ 3.5 |  |  | CODE_ONLY |
| CK0647 | 0.72 |  |  | INTERNAL |
| CK0648 | 0.8 |  |  | INTERNAL |
| CK0649 | > 0.05 |  |  | CODE_ONLY |
| CK0650 | < -0.05 |  |  | CODE_ONLY |
| CK0651 | < 35.0 |  |  | CODE_ONLY |
| CK0652 | 0.65 |  |  | INTERNAL |
| CK0653 | 0.8 |  |  | INTERNAL |
| CK0654 | > 0.05 |  |  | CODE_ONLY |
| CK0655 | < -0.05 |  |  | CODE_ONLY |
| CK0656 | ≤ 60.0 |  |  | CODE_ONLY |
| CK0657 | ≥ 0.6 |  |  | CODE_ONLY |
| CK0658 | 0.6 |  |  | INTERNAL |
| CK0659 | 0.75 |  |  | INTERNAL |
| CK0661 | > 0.05 |  |  | CODE_ONLY |
| CK0662 | < -0.05 |  |  | CODE_ONLY |
| CK0663 | ≤ 0.2 |  |  | CODE_ONLY |
| CK0664 | 0.65 |  |  | INTERNAL |
| CK0665 | 0.8 |  |  | INTERNAL |
| CK0667 | > 0.05 |  |  | CODE_ONLY |
| CK0668 | < -0.05 |  |  | CODE_ONLY |
| CK0669 | > 5.0 |  |  | CODE_ONLY |
| CK0670 | < -5.0 |  |  | CODE_ONLY |
| CK0671 | > 3.0 |  |  | CODE_ONLY |
| CK0672 | < -3.0 |  |  | CODE_ONLY |
| CK0673 | 0.76 |  |  | INTERNAL |
| CK0674 | 0.88 |  |  | INTERNAL |
| CK0675 | ≥ 10.0 |  |  | CODE_ONLY |
| CK0676 | ≥ 5.0 | OW0239 | > +10 | MISMATCH |
| CK0677 | > 40.0 |  |  | CODE_ONLY |
| CK0678 | 0.8 |  |  | INTERNAL |
| CK0679 | 0.85 |  |  | INTERNAL |
| CK0682 | ≥ 8.0 |  |  | CODE_ONLY |
| CK0683 | ≥ 3.0 | OW0239 | > +10 | MISMATCH |
| CK0684 | 0.75 |  |  | INTERNAL |
| CK0685 | 0.8 |  |  | INTERNAL |
| CK0687 | > 50.0 |  |  | CODE_ONLY |
| CK0688 | ≥ 15.0 |  |  | CODE_ONLY |
| CK0689 | ≥ 10.0 | OW0239 | > +10 | MATCH |
| CK0690 | 0.85 |  |  | INTERNAL |
| CK0691 | 0.8 |  |  | INTERNAL |
| CK0693 | 30.0 |  |  | CODE_ONLY |
| CK0694 | 50.0 |  |  | CODE_ONLY |
| CK0695 | 0.85 |  |  | INTERNAL |
| CK0696 | 0.15 |  |  | INTERNAL |
| CK0697 | > 15.0 | CW0104 | > +15 | MATCH |
| CK0698 | 0.7 |  |  | INTERNAL |
| CK0699 | 0.3 |  |  | INTERNAL |
| CK0700 | 1:1 | TW0440 | ≈ 1.00 | MATCH |
| CK0701 | > 0.6 |  |  | CODE_ONLY |
| CK0702 | 0.8 |  |  | INTERNAL |
| CK0703 | 0.2 |  |  | INTERNAL |
| CK0704 | > 3.0 | TW0344 | ≥ 3.0 | MATCH |
| CK0705 | > 60.0 |  |  | CODE_ONLY |
| CK0706 | 0.9 |  |  | INTERNAL |
| CK0707 | 0.1 |  |  | INTERNAL |
| CK0708 | > 75.0 |  |  | CODE_ONLY |
| CK0709 | 0.8 |  |  | INTERNAL |

## VERIFICATION GATE
- Step 1 (`crosscheck.py check`): `745` (`verdict 'RULE'` remaining for slices 4–7), `0` (other `ERROR` lines). Baseline was `931`, `0`.
- Step 2 (`git diff -U0 6539443 -- crosscheck_comlab.csv`): `0` (no non-RULE row changed), `186` (all slice rows changed), `CK0497` (first changed row), `CK0709` (last changed row).

## CODE REVIEW
- Only `wiki_claim`, `wiki_value`, `verdict`, and `note` fields on the 186 `RULE` rows from `CK0497` to `CK0709` were modified.
- All 17 `MATCH` rows match root wiki claims of the same quantity under the same condition (R3), including `W0404` (`FIX_SOURCED` closing value `14.5–15.5 % CO2`).
- All 19 `MISMATCH` rows record the wiki value and state the difference in one sentence without judging which side is right.
- All 75 `CODE_ONLY` rows record two `grep` patterns (including the fault name when `condition` names a fault); all 75 `INTERNAL` rows are `INTERNAL_PARAMETER` scoring weights/ceilings/bonuses with no wiki claim.
- CSV written with Python `csv.DictWriter` in UTF-8 with `\n` line endings; header and all other rows are byte-for-byte unchanged.

## Time
phase | start | end | minutes | context at end
---|---|---|---|---
implement+verify | 2026-12-05T20:42:06Z | 2026-12-05T20:45:17Z | 3 | ABSENT
