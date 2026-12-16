The plan should go ahead. Its premise holds and its figures re-derive exactly. One test gap needs a small fix before the edit, and one boundary effect needs a sentence in the note. Neither needs a new plan.

**What I checked.** I re-derived 15 figures against the tree, in memory, with no writes; none needed correcting. Nothing under `labs/` changed between the plan's BASE `09db1cd9` and HEAD `6400da0f`, so the plan is not stale.
- **Collision audit:** the catalyst box's raw width goes from 151.81 to 430.14 against TIMING_RETARDED's 156.06, so the ratio falls from 0.97 to 0.36. I ran the audit on the widened box: it reports 6 pairs, which are exactly the other 6 entries in the expected set.
- **Probe ranking:** the median O2 width goes from 0.75 to 1.2. WORN_ENGINE goes from 4.987 to 4.837 and WORN_VALVE_SEALS from 5.0 to 4.75, so WORN_VALVE_SEALS now wins at the old probe. The new probe (260/0.6/14.0/0.25/65) gives WORN_ENGINE in all three car views, before and after the change.
- **The 14 planned test readings:** all pass with the new box and all fail on BASE, including the two (a) cases (both `UNCLASSIFIED` on BASE). Their lambdas (0.9989, 0.9987, 0.9829, 1.0176) and gas sums match the plan.
- **Suite count:** 466 is 452 + 14. That is arithmetic; I did not run the suite.

**Do the test changes loosen anything?** No.
- **Collision set:** removing the catalyst/TIMING_RETARDED pair keeps the assertion exact; any new pair still fails it. The task's "gains the pair" was wrong: the pair is already in the set at `test_validators.py:202`, and the change makes the audit drop it. The plan was right to flag this rather than guess.
- **Probe move:** the assertion is unchanged. The moved probe now only shows that WORN_ENGINE can be reached on an uncontested reading. It no longer shows WORN_ENGINE beating WORN_VALVE_SEALS, but that is the idle-only flip you accepted, and its follow-up row T-AUD-987 is already registered.

**Findings**

- **B1 [needs fixing before the edit] The tests do not lock the new bounds.** Each edge case reads its edge from the loaded ontology, so it passes whatever that edge is. I applied single-edge mutants to the widened box and ran the 14 cases against each:
  - Reverting CO2 max from 14.7 to 14.5 (one of this row's own edits) leaves all 14 cases green.
  - Narrowing HC max to 250, O2 max to 1.2, CO2 max to 14.5 or CO2 min to 13.0 also leaves all 14 green.

  So a later edit could quietly undo part of the change, and an in-band reading such as 100/0.6/14.6/0.6 would go back to `UNCLASSIFIED` with the suite still passing. The fix: add one assertion that the loaded hc, co, co2, o2 and lambda ranges equal the new literals (case 15, so the expected counts become 15 passed and 467 passed), or write the edge values as literals.

- **C1 [Cowork accepts or opens a row] Readings exactly on a box edge leave the catalyst fault.** On a car with a catalyst, at HC 75–125, CO exactly 0.50 and O2 0.3–0.5, BASE gives the catalyst fault. After the change, 233 of my grid points there go to narrower boxes:

  | New verdict | Grid points |
  |---|---|
  | TIMING_RETARDED | 36 |
  | FLAT_CAMSHAFT | 72 |
  | WORN_VALVE_SEALS | 102 (O2 up to 0.5) |
  | WORN_PISTON_RINGS | 23 |

  Inside the new band, WORN_ENGINE also takes O2 exactly 0.30 at CO 0.6–1.0 (390 of my grid points). That one is not a loss against BASE. On an analyser that reads to 0.01, "0.50" and "0.30" are real readings. The plan's E5 names only TIMING_RETARDED, and it gets the O2 range wrong. Its CO-min and O2-min edge cases avoid both edges (O2 0.6, CO2 14.5). Both sides' bounds are cited and the specificity ranking decides the winner, so this does not block. Either record it in the note with the full list of boxes and accept it, or add it to T-AUD-987.

**Mutants.** The planned order (write the test file, run it on BASE, then widen the box) shows the (a) cases fail without the change, as R3 asks. Without B1 it does not prove each bound.

The widened box gives no other wrong verdict I could find. It takes INCOMPLETE_COMBUSTION's readings at CO2 12.5–13.0 on cars with a catalyst, which is inside the ruling's band (CO2 above 12 %). No car without a catalyst becomes the catalyst fault.

I wrote nothing. Filing the correction in `corrections/`, setting `Plan: APPROVED.`, and the second-model review the gate requires (agy lane or `ops/second_review.py`) are still Cowork's steps.

VERDICT: PROCEED

PROCEED
