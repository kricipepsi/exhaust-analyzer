# EVIDENCE T-AUD-617 — prompt 14 code-rule questions answered from TecDoc, 2026-12-13

Operator 2026-12-13: answer prompt 14 from the past vinlab research on `D:/4DLab` first.
Source: TecDoc dump `D:/4DLab/4DLabV2/DBS/tecdoc/csv` (`engines.csv` + `engine_attributes.csv` NumberOfCylinders;
same files as `DBS/1Q2019/csv`, kind TRADE, as in EVIDENCE_T-AUD-415). 25 203 engines with a cylinder count; no fuel
or year filter (diesel codes such as XUD, B37, M47 are in the counts and follow the same rules).
Scripts: `C:/4DApp/recheck/scratch/p14/full.py` (code;cylinders;maker table), `rules.py` (prefix rules), inline
probe for BMW numeric type codes (the codes in parentheses, for example `M43 B16 (164E3)`).
Code under test: `labs/vinlab/vinlab/overlay/cylinder_heuristic.py` lines 122-150, 306, 350-354.
The vinlab notes (`D:/4DLab/4DLabV2/labs/vinlab/*.md`) carry no URLs, so they are leads only; the counts below are
catalogue data.

| claim | rule | TecDoc engines | cylinder counts | exceptions |
|---|---|---|---|---|
| VK0021 | BMW numeric code, 3rd digit 4 | 33 | 4: 33 | none |
| VK0023 | BMW numeric code, 3rd digit 8 | 26 | 8: 18, 6: 8 | M30 B28 (528EL, 628EL, 728EL, 528TR, 728TR): car-model names of the 1970s-80s M30, not type codes; Alpina M60 B30 (308S, 308S1K, 308S6K) listed 6 against BMW M60 B30 (308S1) 8 (catalogue error) |
| VK0124/VK0126 | BMW [NMS]3x -> 6 | 52 | 6: 51, 8: 1 | S38 B49 listed 8 (no such S38; catalogue error) |
| VK0125 | BMW B3x -> 3 | 12 | 3: 12 | none (B37, B38) |
| VK0127 | BMW [NBMS]7x -> 12 | 14 | 12: 13, 8: 1 | Alpina M73 B48 (488S12) listed 8 |
| VK0054 | Mazda [BFKP]digit -> 4 (not K8/KF/KJ/KL) | 79 | 4: 75, 3: 3, 5: 1 | F6A, K6A, K6A-T: Suzuki-built 660 cc kei engines in Mazda kei cars (3 cyl); P5-AT listed 5 (catalogue error) |
| VK0054 | Mazda K8/KF/KJ/KL -> V6 (>= 1.8 L) | 11 | 6: 10, 3: 1 | KF-VE 3 cyl is the 1.0 L Daihatsu engine, below the 1.8 L guard |
| VK0059 | PSA XU, XW, EW -> 4 | 12 | 4: 12 | no XS, EU or ES codes in TecDoc |
| VK0060 | PSA E/P + F/W/S -> 4 | 5 (EW) | 4: 5 | EP (EP3, EP6: 4 cyl) does not match `[EP][FWS]`; it falls to the displacement fallback, which also gives 4 in 0.8-2.5 L |

Other BMW tens digits (context): 2x 4: 10 (N20, N26), 6: 28 (M20, M21); 4x 4: 78; 5x 6: 118; 6x 8: 47; 8x 10 (S85), 6 (M88).
NW0185 (WMI decode reliability 100 %) is not answered: the vinlab wiki gives exceptions (low-volume WMI with `9` in
position 3 moves the maker code to positions 12-14, `wiki/11_engine_resolution.md:35`; corrupt check digits on
Mexican-built Mazda VINs, line 80) but no rate. It stays in prompt 14.
