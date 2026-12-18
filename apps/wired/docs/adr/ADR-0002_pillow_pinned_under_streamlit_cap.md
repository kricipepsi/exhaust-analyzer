# ADR-0002: pillow stays pinned under the streamlit cap, as an accepted risk

**Status:** Accepted (T-AUD-742, F-P5-3)

**Context.** `constraints.txt` pins `pillow==12.3.0` (:30) and `streamlit==1.59.0`
(:45). streamlit 1.59.0 requires `pillow<13,>=7.1.0`, so pillow cannot move to
13 without a streamlit bump. The audit's pip-audit run (finding F-P5-3 in
`audit/FINDINGS.md`, T-AUD-668) listed advisories for pillow 12.3.0 that are
fixed in 13.0.0. Cited, not re-measured: no network tool was run for this ADR.

**Decision.** Keep `pillow==12.3.0` under the streamlit cap. This is an
**accepted risk**: the app takes no user image input, so pillow parses only the
app's own assets. Check (2026-12-17):
`grep -rn "PIL\|Image.open\|file_uploader" apps/ui --include=*.py` prints
nothing: no UI code imports PIL, opens an image or accepts an uploaded file.

**Trigger.** Bump streamlit in the first release that allows `pillow>=13`, then
pin pillow 13 or later. A deploy is the operator's.

**Consequences.**
- Positive: no streamlit upgrade, and no UI regression risk, today.
- Negative: the deployed closure keeps a pillow with published advisories. The
  decision holds only while no user image reaches pillow; a new image input
  (an upload, a user URL) re-opens this ADR.
- Neutral: pip-audit keeps listing pillow 12.3.0 until the trigger.
