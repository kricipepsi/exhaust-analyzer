# REVIEW T-AUD-333 (inline, Cowork; tier 1)

**Verdict: ACCEPT, score 1, t=1/1.** `wikiaudit/local_ruling/ruling.py --profile papers` runs the ruling stage on
the paper sweep `papers-sweep-20261209`: unit files `*_p*.md`, evidence ids `P####`, paths from
`recheck/scratch/papers/papers_paths.txt`, every paper tier B (peer-reviewed, `HARMONIZATION_PLAN_20261209.md`
source tiers), slices in `slices_papers.csv`. Commit 1887283c on audit-T-AUD-327.

- Measured: default profile unchanged (`check T-AUD-297`, `T-AUD-301`, `T-AUD-305` OK with the same counts;
  `mapcheck 1 1` OK). `--profile papers slices T-AUD-334` wrote 24 claims (the sweep: 24 FOUND, 93 NOT_FOUND of
  117); `--profile papers build T-AUD-334` wrote 24 rows (frames then deleted: the T-AUD-334 implementer builds them).
  ruff clean.
- Second review: Codex gpt-6.2-sol APPROVE WITH CORRECTIONS (`recheck/codex/T-AUD-333_review.md`, embedded prompt
  `T-AUD-333_prompt.md`). Both findings rejected after re-derivation:
  - High "RULING_<task>.csv shared across profiles": a collision needs one T-AUD id used as a slice in both
    profiles; ledger ids are unique and never reused (297-305 locallit, 334 papers). No guard added (no code for an
    imagined future).
  - Medium "EVLINE accepts `- P0001 |` with no quote": the same pattern as the existing `L####` line; `check`
    refuses a verdict whose quote is not verbatim in the cited paper, so an unquoted line cannot carry a verdict.
- Routing: registered tier 2, done inline as tier 1 (a profile switch in one tool; a dispatch cost more).
