# ADR-0001: Bare `fourdapp-*` dependency names stay, as an accepted risk

**Status:** Accepted (T-AUD-748, F-P5-1)

**Context.** `apps/wired/pyproject.toml` lists 7 first-party labs by bare name
(`fourdapp-comlab`, `-dnalab`, `-dtclab`, `-gaslab`, `-obdlab`, `-vinlab`,
`-symptomlab`). They resolve to the local labs only because `requirements.txt`
installs each lab with an `-e labs/<lab>` line first. If one `-e` line is lost,
pip looks the name up on PyPI. The names are free there, not reserved, so a
squatter who publishes one of them would have that package installed in its
place.

**Decision.** Keep the 7 bare names. This is an **accepted risk**. The guard is
the test `apps/wired/tests/test_t_aud_1b_manifests.py`
`test_every_local_dependency_has_an_editable_line`: it fails when a bare
`fourdapp-*` dependency has no matching `-e` line in `requirements.txt`.
Change no manifest.

**Consequences.**
- Positive: the manifests stay portable: the same files install on Render and
  on every clone, with no path in them.
- Negative: the protection is a test, not the resolver. A build that skips the
  test suite and loses an `-e` line can still install a PyPI package.
- Neutral: the audit probe `audit/recheck_20261213/probes_P1-P5/F-P5-1.py` keeps
  counting 7/7 bare names; that count is expected under this decision.

**Alternatives considered.**
1. *PEP 508 direct references (`name @ file:...`).* Rejected: a `file:` URL must
   be absolute, so it breaks on Render and on each clone.
2. *Reserve the 7 names on PyPI.* Not done: it needs a PyPI account, which is an
   operator act.
