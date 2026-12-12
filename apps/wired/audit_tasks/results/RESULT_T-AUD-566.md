# RESULT T-AUD-566 (Windows Cowork inline, 2026-12-12)

Input: `results/T-AUD-563_unruled_anchors.csv` (155 anchors of 24 superseded rows). Tool:
`C:/4DApp/recheck/scratch/T-AUD-566/classify.py` (RULINGS.csv, FACT_MEMBERS.csv and FACTS.csv at f45ea616).

| kind | anchors | action |
|---|---|---|
| SIBLING (a ruled member of the same fact) | 9 | none: covered by the fact's ruling. `facts.py check` allows one ruling per fact; the 9 rows first added in ac1bf3d4 failed it (`F0710 already ruled by GK0139`, found by T-AUD-577 step 6) and were removed |
| NO_FACT (claim retired) | 6 | none: CW0446/CW0447 (T-AUD-513), W0480-W0482 (T-AUD-519) are in retired.csv; W0088 (removed by T-AUD-550, commit 96848cfe) gets its retired.csv row now |
| OPEN (no ruled member) | 140 in 126 facts | `results/T-AUD-566_open_slices.csv`, six slices of 21 facts -> rows T-AUD-594..599 |

After the removal `facts.py check` prints `OK facts: 2079 facts` (2026-12-12). The slice rows rule one anchor per fact.
