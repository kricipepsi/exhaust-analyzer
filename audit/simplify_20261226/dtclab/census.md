# DTCLab census (T-AUD-1293, 8f9e66cf). Status: RE-RUN = reproduced in this run; AUDIT = proven by T-AUD-1154 (`dtclab_compare/COMPARE.md`), not re-run; STALE = no longer reproduces
| # | Source | Where | Symptom / harm | Probe | Group |
|---|---|---|---|---|---|
| 1 | T-AUD-1187 | ingestion.py:300 | Mode 06 rows unread; false-healthy | AUDIT dt_self D3 | typed evidence |
| 2 | T-AUD-1188 | ui_payload.py:892 | bracketed code dropped; false-healthy | AUDIT dt_self D8 | typed evidence |
| 3 | T-AUD-1189 | non_starter.json | no-start verdict on a running engine | RE-RUN member_probe.py | G3 |
| 4 | T-AUD-1190 | ignition_fault.json | pre-ignition from a knock circuit code | RE-RUN | G3 |
| 5 | T-AUD-1191 | tag_discriminator.yaml | knock and rear O2 tags lift SF-001 | STALE | G1 |
| 6 | T-AUD-1192 | routing_tag_map.yaml | same title, different answer | RE-RUN | G1 |
| 7 | T-AUD-1193 | rich_mixture.json | GDI pump leak from P0087 | RE-RUN | G3 |
| 8 | T-AUD-1194 | ui_payload.py:919, freeze_frame_extractor.py | 12 mandatory frame fields refuse the input | AUDIT dt_self D9 | freeze frame |
| 9 | T-AUD-1195 | integration_shim.py map_kpa | MAP from a non-idle frame | AUDIT dt_self D10 | idle frame |
| 10 | T-AUD-1196 | routing_tag_map.yaml | lean and thermal tags against J2012 | AUDIT; no wrong verdict in this run | G1 |
| 11 | T-AUD-1197 | routing_tag_map.yaml | misfire and ECU tags against J2012 | AUDIT; no wrong verdict in this run | G1 |
| 12 | T-AUD-1198 | ui_payload.py _mode06_rows | repeated or incomplete row dropped | AUDIT D02, D03 | typed evidence |
| 13 | T-AUD-1199 | data_fusion_sanitizer.py | trims of a cleared frame choose the verdict | AUDIT D09 | freeze frame |
| 14 | T-AUD-1200 | ecu_fault.json EF-003 | P0128 gives closed loop off | RE-RUN | G3 |
| 15 | T-AUD-1201 | misfire.json:9 | P0301 names coil, plug or lead | RE-RUN | G3 |
| 16 | T-AUD-1202 | DTCLab outputs | outputs with no reader | AUDIT, grep repeated | freeze frame |
| 17 | T-AUD-1181 | ui_payload.py | cleared memory dropped; false-healthy | AUDIT dt_self D4 | freeze frame |
| 18 | T-AUD-1177 | obdlab analytics_preconditions.py | rear O2 code blocks trims | AUDIT dt_trimgate.py | none |
| 19 | T-AUD-1124 | cam_timing.json | cam code to rule mapping | AUDIT D19 | none |
| 20 | T17 | mode06_evaluator.py:47 | margin 0 is a fail | UNPROVEN, NEEDS SOURCE | none |
| 21 | patch T-AUD-1115 | routing_tag_map.yaml | MAP codes without a tag | patch marker | G1 |
| 22 | patch T-AUD-848 | data_fusion_sanitizer.py | permanent codes get tags | patch marker | G1 |
| 23 | patch T-AUD-694/762 | freeze_frame_extractor.py | coolant tags, never emitted or unread | patch marker | G1 |
| 24 | patch T-AUD-675 D3 | data_fusion_sanitizer.py | era feed to MONITOR_ABORTED, unreachable | patch marker | G1 |
| 25 | patch T-AUD-675 D4 | data_fusion_sanitizer.py | context only with a stored code | patch marker | freeze frame |
| 26 | patch T-AUD-675 D5 | mode06_evaluator.py | non-finite margin | patch marker | typed evidence |
| 27 | patch T-AUD-601 | freeze_frame_extractor.py | crank rpm limit of an unread flag | patch marker | freeze frame |
| 28 | patch T-AUD-92 | freeze_frame_extractor.py | signed IAT-ECT of an unread flag | patch marker | freeze frame |
| 29 | patch T-AUD-92 | historical_context_classifier.py | limits of an unread class | patch marker | freeze frame |
