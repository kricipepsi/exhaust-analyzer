# T-AUD-178 — ADRs and vocab after the v1 retirement (docs 5/9, inline, Cowork, tier 1)

Branch `fix/T-AUD-178` from `fix/T-AUD-177`.

## Rulings
- ADR README rule: an accepted record is never edited in place; a new record supersedes it. New ADR-0012 (retire
  the v1 triage path; operator 2026-12-06 "retire v1 path", T-AUD-147) lists the deleting rows. ADR-0006 status:
  Superseded by ADR-0012. ADR-0008 and ADR-0010 keep their decisions; their status lines say the
  `execute_triage_loop` host and gate flags they name are deleted. README table row added, next number 0013.
  Lost: rewrite the ADR bodies (the README forbids it).
- ADR-0003:23 ("stage close") is a false survey hit.
- DTC_VOCABULARY §17.4 (both identical copies, comlab and semantic/vocabul): the source citation now says the v1
  registry file is deleted; `DTCFallbackStrategy` itself is live (vocabulary.py:465).
- SEMANTIC_CONTRACT row 12 (consolidate the two registries): status done (v1 registry deleted).
- SYMPTOM_VOCABULARY:126 "U-OIL-KG-1 (v2 KG enrichment)": left as is. The oil plan is untouched by the T-AUD-172
  ruling; whether it still needs a KG is that plan's question, not a docs edit.

## VERIFICATION GATE
- comlab 376, dtclab 592, gaslab 280, obdlab 557, vinlab 403, registry 558, wired 193 passed (every suite whose
  tests read DTC_VOCABULARY, SEMANTIC_CONTRACT or docs/adr). case_library.html restored after the registry run.

## Time
Branch reflog: cut 14:32:25; commit time is in the git log.
