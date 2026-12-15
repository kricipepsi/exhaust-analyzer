# EVIDENCE T-AUD-415 — VINLab mixed-class facts (B slice, 50 facts), 2026-12-10

Source: TecDoc 1Q2019 dump `D:/4DLab/4DLabV2/DBS/1Q2019` (read-only; kind TRADE, the parts catalogue whose cylinder
counts vref.db already prefers over the map, MEMORY.md "vref.db ... engine_ref.cylinder_count beats the map count").
Scripts: `C:/4DApp/recheck/scratch/t415_tecdoc_check.py`, `t415_perfact.py`, `t415_perfact2.py` (reuse
`labs/vinlab/tools/extract_tecdoc_1q2019.py` readers). Filter: EngineType Petrol, linked to a passenger car built in
1990-2010 (the `all` run drops the year filter). Count = `items_atributes` NumberOfCylinders of the engine.
Code under test: `labs/vinlab/vinlab/overlay/cylinder_heuristic.py` at audit-T-GASA-59 abfeebf2. The heuristic runs only
when the decoder has no cylinder count (decoder.py:504).

## Displacement fallback (`_displacement_fallback`): band upper bound, rule right / wrong, wrong by TecDoc count
```
== displacement fallback bands (upper bound L): ok / wrong, wrong by TecDoc count
1.2 164 510 {4: 493, 2: 17}
2.5 4131 360 {6: 238, 5: 122}
3.5 773 74 {4: 45, 8: 24, 5: 4, 12: 1}
5.0 284 246 {6: 233, 12: 7, 10: 3, 5: 3}
99 70 219 {8: 203, 10: 16}
```

## Brand rules, per fact (in scope 1990-2010; `all` = every year)
```
F1334 ok 2 wrong 7 ['M20 B20=6', 'M20 B20 (206EB)=6', 'M20 B20 (206KA)=6', 'M20 B25 (256EX)=6', 'M20 B25 (256E1)=6', 'M20 B25 (256E2)=6', 'M20 B25 (256K1)=6']
F1336 ok 34 wrong 0 []
F1338 ok 44 wrong 0 []
F1340 ok 20 wrong 6 ['M70 B50 (5012A)=12', 'M73 B54 (54121)=12', 'M73 B54 (54122)=12', 'N73 B60 A=12', 'N74 B60 A=12', 'S70 B56 (56121)=12']
F1342 ok 0 wrong 1 ['S85 B50 A=10']
F1348 ok 128 wrong 3 ['G15B=4', 'G32B=4', 'G62B=4']
F1349 ok 14 wrong 0 []
F1352 ok 27 wrong 0 []
F1353 ok 24 wrong 0 []
F1354 ok 6 wrong 0 []
F1371 ok 50 wrong 0 []
F1372 ok 18 wrong 2 ['VK45DE=8', 'VK56DE=8']
F1373 ok 0 wrong 5 ['TB42=6', 'TB42E=6', 'TB42S=6', 'TB45E=6', 'TB48DE=6']
F1374 ok 61 wrong 0 []
F1375 ok 19 wrong 0 []
F1377 ok 36 wrong 0 []
F1378 ok 3 wrong 0 []
F1379 ok 86 wrong 0 []
F1380 ok 0 wrong 6 ['D4F 702=4', 'D4F 708=4', 'D4F 728=4', 'D4F 740=4', 'D4F 764=4', 'D4F 784=4']
MB-M104 ok 18 wrong 0 []
MB-M111 ok 32 wrong 0 []
MB-M112 ok 30 wrong 0 []
MB-M113 ok 30 wrong 0 []
MB-M137 ok 2 wrong 0 []
MB-M166 ok 6 wrong 0 []
MB-M271 ok 23 wrong 0 []
MB-M272 ok 41 wrong 0 []
MB-M273 ok 9 wrong 0 []
MB-M275 ok 8 wrong 0 []
MB-M276 ok 1 wrong 0 []
F1355 ok 96 wrong 0 [] (digit 3-8 only; digits 1-2 drop to the fallback by design)
F1356 ok 47 wrong 0 []
F1357 ok 21 wrong 0 []
all: MB-M278 ok 8 wrong 0 [] MB-M279 ok 3 wrong 0 [] 
all: F1380 ok 7 wrong 35 ['D4F 732=4', 'D4F 734=4', 'H5F 402=4', 'H5F 404=4', 'H5F 408=4', 'H5F 410=4', 'D4F 702=4', 'D4F 704=4']
F1424: engines.csv id 17397 'ES9 J4S' (manufacturer 64 LANCIA): Capacity 2946 ccm, EngineType Petrol Engine, NumberOfCylinders 6
```

Outside the 50 facts (same file, measured in `t415_tecdoc_check.out`): Honda J25A 2.5 L is 6 (rule 4); Mazda K8 1.8 L is
6 (rule 4); Hyundai G15B/G32B/G62B (Mitsubishi-licence codes) are 4 (rule 1/3/6); VW/Audi I5 and VR6 2.0-2.8 L get 4
(displacement-only rule, no code signal: left as is, the decoder prefers vref.db/CSV counts). Config labels with a right
count but a wrong layout: Toyota JZ -> "V6" (1JZ/2JZ are inline 6), Hyundai/Kia G6/G8 -> "I6"/"I8", Volvo B8 -> "I8".
Renault `_RENAULT_I3` holds "H4Bt" but the regex takes 3 characters, so the entry never matches.
BMW numeric codes (F1344, F1346): the code rule is the T-AUD-214 digit rule (TecDoc 54/54); wiki
`labs/vinlab/wiki/12_brand_cylinder_rules.md:81-82` still states the old displacement rule (<= 2.0 L I4, >= 4.0 L V8).

Fallback split by displacement (`C:/4DApp/recheck/scratch/t429_vw.py`, same filter): <= 0.8 L 88 x 3, 28 x 4, 17 x 2;
0.9-1.2 L outside the VW group 416 x 4, 56 x 3; VW group (VW, Audi, Seat, Skoda) 1.2 L 20 x 3, 11 x 4; 1.0 L 32 x 4.
> 5.0 L by maker: Chevrolet 39 x 8, Mercedes 30 x 8 / 14 x 12, GMC 27 x 8, Aston Martin 8 x 12 / 7 x 8.
