# T-AUD-49 — COMLab code ↔ wiki, slice 4 of 7 (`CK0710`–`CK0898`)

## Readiness challenge
- (a) Starting state matches task: `git -C repo branch --show-current` = `fix/T-AUD-49`, `git status --porcelain` empty, HEAD `12abc31` on `4ba3dde`; slice count `grep ',RULE,' … | awk … | wc -l` = 186 (P2); preconditions print `checked` with no `MISSING`.
- (b) Test fails for intended reason: baseline step 1 (`crosscheck.py check`, rc=1) prints 745 `verdict 'RULE'` errors and 0 other `ERROR` lines.
- (c) Independently derived decisive expected value: 745 RULE rows now − 186 slice RULE rows = 559 (P4); slice classes from `claims_comlab.csv`: 122 INTERNAL_PARAMETER (all `registry base_weight` / `registry bonus_on_dtc_match`) + 62 DIAGNOSTIC_THRESHOLD + 2 TYPICAL_RANGE = 186 (P5); notes 176 / 8 suspect / 2 differ (P3).
- (d) No contradiction or missing decision prevents implementation.
- (e) Teach-back: rule the 186 RULE rows `CK0710`–`CK0898` of `crosscheck_comlab.csv` against the wiki registers and closing file, changing only `wiki_claim`, `wiki_value`, `verdict`, `note`, written with Python `csv`. The decisive check is step 1 printing 559 then 0, and step 2 printing 0, 186, `CK0710`, `CK0898`.

## Assumptions worked past
- The task names no `Load before starting:` line; I read only `writing-4dapp-python-code/SKILL.md` (contract default).
- Rulings follow the accepted slice 3 pattern (`progress_notes/T-AUD-48.md`, sheet rows CK0497–CK0709): `registry` scoring weights → `INTERNAL`; generic rich-trim gates with no fault-named wiki claim → `CODE_ONLY` (as CK0612, CK0622); misfire trim gates paired with CW0103/CW0104 (as CK0410, CK0697); LEAN_MIXTURE STFT with OW0239 (as CK0689); SF stuck O2 with OW0078/OW0079 (as CK0634/CK0635).
- Judgement calls (each recorded in its row `note`; reviewer can re-rule from the evidence there):
  - CK0711–CK0713 (ERR-CF-004, gas state CATALYST_OVERWHELMED): ruled against the GASLab fault signature W0445/W0446/W0447 (R3: fault name first); the dead/poisoned-catalyst values W0896–W0898 are named in the note.
  - CK0714/CK0715: OW0271 is the OBDLab dead-catalyst profile (downstream O2 mirrors 0.1–0.9 V) though filed under CATALYST_NOT_LIGHTING_OFF; ruled MISMATCH on the same quantity and the same physical fault.
  - CK0734/CK0739 (`longft1 ≥ 5.0`, EXHAUST_AIR_LEAK) vs OW0259 `±5` (near zero): MISMATCH, not MATCH-on-an-end, because the code requires positive trim and the wiki states near-zero trim; the bands touch only at +5.
  - CK0820/CK0823: OW0167 (`SI trim NEGATIVE (< −10%)` → leaking injector / stuck-open purge) names these faults, so MISMATCH; CK0826 (ECT bias) and CK0718 (cat masking) are not named in that branch, so CODE_ONLY as in slice 3 (CK0612, CK0622).
  - CK0770/CK0779 (`map_kpa < 30.0`): OBDLab profile values OW0304 (worn engine 35 kPa) and OW0330 (wrong valve timing 45 kPa) are the same quantity and fault; MISMATCH; the suspect text stands.
  - CK0851 (RICH_MISFIRE `longft1`): OW0257 states STFT, not LTFT; CODE_ONLY.
  - CK0870/CK0897: draft note `numbers differ` was a format artefact (`14-18` vs `[14, 18]`); both ends equal W0449, MATCH.
  - Suspect rows (8): none is MATCH; CK0714, CK0715, CK0770, CK0779, CK0788, CK0799, CK0859 are MISMATCH with `suspect stands`; CK0757 is CODE_ONLY (its suspect cites code and OBD vocabulary, not a register value).
- Excluded as wiki values per R3: `idle baseline` / `gate-halted` / unconstrained envelopes (W1658, W1682, W1685, W1687, W1536–W1541).

## Rulings (186 P2 rows)

Verdict counts: `INTERNAL`: 122, `CODE_ONLY`: 26, `MISMATCH`: 24, `MATCH`: 14 (total 186). Count command: Python diff of the sheet against `git show 4ba3dde:…/crosscheck_comlab.csv`, changed rows only (`CK0777`, `CK0778` in the range were already MATCH at the base and are unchanged).

| claim_id | code_value | wiki_claim | wiki_value | verdict |
|---|---|---|---|---|
| CK0710 | 0.2 |  |  | INTERNAL |
| CK0711 | > 250 | W0445 | > 200 | MISMATCH |
| CK0712 | > 1.5 | W0446 | > 1.0 | MISMATCH |
| CK0713 | < 13 | W0447 | < 12 | MISMATCH |
| CK0714 | 0.4 | OW0271 | 0.1–0.9 | MISMATCH |
| CK0715 | 0.5 | OW0271 | 0.1–0.9 | MISMATCH |
| CK0716 | 0.9 |  |  | INTERNAL |
| CK0717 | 0.1 |  |  | INTERNAL |
| CK0718 | ≤ -10.0 |  |  | CODE_ONLY |
| CK0719 | 0.75 |  |  | INTERNAL |
| CK0720 | 0.0 |  |  | INTERNAL |
| CK0721 | ≥ -10.0 | W0906 | ≈ 0 | MISMATCH |
| CK0722 | 0.8 |  |  | INTERNAL |
| CK0723 | 0.2 |  |  | INTERNAL |
| CK0724 | > 250 | W1128 | 250–300 °C | MATCH |
| CK0725 | < 75.0 |  |  | CODE_ONLY |
| CK0726 | 0.7 |  |  | INTERNAL |
| CK0727 | 0.15 |  |  | INTERNAL |
| CK0728 | ≥ 10.0 | OW0259 | ±5 | MISMATCH |
| CK0729 | 0.8 |  |  | INTERNAL |
| CK0730 | 0.15 |  |  | INTERNAL |
| CK0731 | ≥ 8.0 | OW0259 | ±5 | MISMATCH |
| CK0732 | 0.75 |  |  | INTERNAL |
| CK0733 | 0.1 |  |  | INTERNAL |
| CK0734 | ≥ 5.0 | OW0259 | ±5 | MISMATCH |
| CK0735 | 0.7 |  |  | INTERNAL |
| CK0736 | 0.1 |  |  | INTERNAL |
| CK0737 | 0.55 |  |  | INTERNAL |
| CK0738 | 0.0 |  |  | INTERNAL |
| CK0739 | ≥ 5.0 | OW0259 | ±5 | MISMATCH |
| CK0740 | 0.75 |  |  | INTERNAL |
| CK0741 | 0.15 |  |  | INTERNAL |
| CK0742 | 0.6 |  |  | INTERNAL |
| CK0743 | 0.0 |  |  | INTERNAL |
| CK0744 | > 15.0 | CW0104 | > +15 | MATCH |
| CK0745 | 0.85 |  |  | INTERNAL |
| CK0746 | 0.15 |  |  | INTERNAL |
| CK0747 | < 10.5 |  |  | CODE_ONLY |
| CK0748 | > 10.0 | CW0103 | > +5 | MISMATCH |
| CK0749 | 0.7 |  |  | INTERNAL |
| CK0750 | 0.1 |  |  | INTERNAL |
| CK0751 | > 12.0 | CW0103 | > +5 | MISMATCH |
| CK0752 | 0.8 |  |  | INTERNAL |
| CK0753 | 0.2 |  |  | INTERNAL |
| CK0754 | 30-60 |  |  | CODE_ONLY |
| CK0755 | 0.85 |  |  | INTERNAL |
| CK0756 | 0.15 |  |  | INTERNAL |
| CK0757 | > 90.0 |  |  | CODE_ONLY |
| CK0758 | 0.9 |  |  | INTERNAL |
| CK0759 | 0.1 |  |  | INTERNAL |
| CK0760 | ≥ 20 |  |  | CODE_ONLY |
| CK0761 | -10.0 | W0597 | ≤ −12 | MISMATCH |
| CK0762 | 10.0 | W0591 | ~ 0 | MISMATCH |
| CK0763 | 0.8 |  |  | INTERNAL |
| CK0764 | 0.2 |  |  | INTERNAL |
| CK0765 | 2-5 |  |  | CODE_ONLY |
| CK0766 | 0.7 |  |  | INTERNAL |
| CK0767 | 0.0 |  |  | INTERNAL |
| CK0768 | 60-80 |  |  | CODE_ONLY |
| CK0769 | 10-15 | OW0375 | < 15 | MATCH |
| CK0770 | < 30.0 | OW0304 | 35 | MISMATCH |
| CK0771 | 0.8 |  |  | INTERNAL |
| CK0772 | 0.1 |  |  | INTERNAL |
| CK0773 | 30-50 |  |  | CODE_ONLY |
| CK0774 | < 10 |  |  | CODE_ONLY |
| CK0775 | 0.85 |  |  | INTERNAL |
| CK0776 | 0.15 |  |  | INTERNAL |
| CK0779 | < 30.0 | OW0330 | 45 | MISMATCH |
| CK0780 | 0.85 |  |  | INTERNAL |
| CK0781 | 0.15 |  |  | INTERNAL |
| CK0782 | -10.0 |  |  | CODE_ONLY |
| CK0783 | 10.0 |  |  | CODE_ONLY |
| CK0784 | 0.75 |  |  | INTERNAL |
| CK0785 | 0.25 |  |  | INTERNAL |
| CK0786 | < 3500 |  |  | CODE_ONLY |
| CK0787 | > 4000 |  |  | CODE_ONLY |
| CK0788 | 1000-3000 | W0697 | 400–1200 | MISMATCH |
| CK0789 | > 5.0 | W0710 | −10 to −35 % total trim | MISMATCH |
| CK0790 | 0.8 |  |  | INTERNAL |
| CK0791 | 0.2 |  |  | INTERNAL |
| CK0792 | 0.5-2.0 |  |  | CODE_ONLY |
| CK0793 | 0.55 |  |  | INTERNAL |
| CK0794 | 0.0 |  |  | INTERNAL |
| CK0795 | 6-14 |  |  | CODE_ONLY |
| CK0796 | 0.8 |  |  | INTERNAL |
| CK0797 | 0.2 |  |  | INTERNAL |
| CK0798 | 200-800 |  |  | CODE_ONLY |
| CK0799 | 3-6 | W0351 | 5.0 ≤ x < 8.0 | MISMATCH |
| CK0800 | 12-18 |  |  | CODE_ONLY |
| CK0801 | 1.20-1.50 |  |  | CODE_ONLY |
| CK0802 | 0.6 |  |  | INTERNAL |
| CK0803 | 0.0 |  |  | INTERNAL |
| CK0804 | > 15.0 | CW0430 | +15 … +25 | MATCH |
| CK0805 | 0.8 |  |  | INTERNAL |
| CK0806 | 0.15 |  |  | INTERNAL |
| CK0807 | > 10.0 | OW0239 | > +10 | MATCH |
| CK0808 | 0.8 |  |  | INTERNAL |
| CK0809 | 0.15 |  |  | INTERNAL |
| CK0810 | > 10.0 | OW0239 | > +10 | MATCH |
| CK0811 | 0.75 |  |  | INTERNAL |
| CK0812 | 0.15 |  |  | INTERNAL |
| CK0813 | > 10.0 | CW0103 | > +5 | MISMATCH |
| CK0814 | 0.8 |  |  | INTERNAL |
| CK0815 | 0.2 |  |  | INTERNAL |
| CK0816 | 0.75 |  |  | INTERNAL |
| CK0817 | 0.0 |  |  | INTERNAL |
| CK0818 | 0.7 |  |  | INTERNAL |
| CK0819 | 0.0 |  |  | INTERNAL |
| CK0820 | ≤ -15.0 | OW0167 | < −10 | MISMATCH |
| CK0821 | 0.8 |  |  | INTERNAL |
| CK0822 | 0.15 |  |  | INTERNAL |
| CK0823 | ≤ -12.0 | OW0167 | < −10 | MISMATCH |
| CK0824 | 0.8 |  |  | INTERNAL |
| CK0825 | 0.15 |  |  | INTERNAL |
| CK0826 | ≤ -10.0 |  |  | CODE_ONLY |
| CK0827 | 0.7 |  |  | INTERNAL |
| CK0828 | 0.25 |  |  | INTERNAL |
| CK0829 | ≤ -20.0 | W0568 | ≤ −23 | MISMATCH |
| CK0830 | 0.85 |  |  | INTERNAL |
| CK0831 | 0.1 |  |  | INTERNAL |
| CK0832 | > 5.0 | CW0103 | > +5 | MATCH |
| CK0833 | 0.75 |  |  | INTERNAL |
| CK0834 | 0.15 |  |  | INTERNAL |
| CK0835 | > 0.2 |  |  | CODE_ONLY |
| CK0836 | > 5.0 | CW0103 | > +5 | MATCH |
| CK0837 | 0.75 |  |  | INTERNAL |
| CK0838 | 0.15 |  |  | INTERNAL |
| CK0839 | 0.5-2.0 |  |  | CODE_ONLY |
| CK0840 | > 15.0 | CW0104 | > +15 | MATCH |
| CK0841 | 0.85 |  |  | INTERNAL |
| CK0842 | 0.15 |  |  | INTERNAL |
| CK0843 | > 15.0 | CW0104 | > +15 | MATCH |
| CK0844 | 0.85 |  |  | INTERNAL |
| CK0845 | 0.15 |  |  | INTERNAL |
| CK0846 | 0.7 |  |  | INTERNAL |
| CK0847 | 0.15 |  |  | INTERNAL |
| CK0848 | > 5.0 | CW0103 | > +5 | MATCH |
| CK0849 | 0.75 |  |  | INTERNAL |
| CK0850 | 0.15 |  |  | INTERNAL |
| CK0851 | ≤ -5.0 |  |  | CODE_ONLY |
| CK0852 | 0.75 |  |  | INTERNAL |
| CK0853 | 0.15 |  |  | INTERNAL |
| CK0854 | < 3500 |  |  | CODE_ONLY |
| CK0855 | > 4000 |  |  | CODE_ONLY |
| CK0856 | 1000-3000 |  |  | CODE_ONLY |
| CK0857 | 0.8 |  |  | INTERNAL |
| CK0858 | 0.15 |  |  | INTERNAL |
| CK0859 | > 0.7 | OW0079 | > 0.85 | MISMATCH |
| CK0860 | < 0.2 | OW0078 | < 0.2 | MATCH |
| CK0861 | 0.85 |  |  | INTERNAL |
| CK0862 | 0.15 |  |  | INTERNAL |
| CK0863 | 0.7 |  |  | INTERNAL |
| CK0864 | 0.0 |  |  | INTERNAL |
| CK0865 | 0.7 |  |  | INTERNAL |
| CK0866 | 0.0 |  |  | INTERNAL |
| CK0867 | 0.8 |  |  | INTERNAL |
| CK0868 | 0.15 |  |  | INTERNAL |
| CK0870 | 14-18 | W0449 | [14, 18] | MATCH |
| CK0871 | 0.55 |  |  | INTERNAL |
| CK0872 | 0.0 |  |  | INTERNAL |
| CK0873 | 0.55 |  |  | INTERNAL |
| CK0874 | 0.0 |  |  | INTERNAL |
| CK0875 | 0.55 |  |  | INTERNAL |
| CK0876 | 0.0 |  |  | INTERNAL |
| CK0877 | 0.55 |  |  | INTERNAL |
| CK0878 | 0.0 |  |  | INTERNAL |
| CK0879 | 0.55 |  |  | INTERNAL |
| CK0880 | 0.0 |  |  | INTERNAL |
| CK0881 | 0.55 |  |  | INTERNAL |
| CK0882 | 0.0 |  |  | INTERNAL |
| CK0883 | 0.55 |  |  | INTERNAL |
| CK0884 | 0.0 |  |  | INTERNAL |
| CK0885 | 0.55 |  |  | INTERNAL |
| CK0886 | 0.0 |  |  | INTERNAL |
| CK0887 | 0.55 |  |  | INTERNAL |
| CK0888 | 0.0 |  |  | INTERNAL |
| CK0889 | 0.55 |  |  | INTERNAL |
| CK0890 | 0.0 |  |  | INTERNAL |
| CK0891 | 0.55 |  |  | INTERNAL |
| CK0892 | 0.0 |  |  | INTERNAL |
| CK0893 | 0.55 |  |  | INTERNAL |
| CK0894 | 0.0 |  |  | INTERNAL |
| CK0895 | 0.55 |  |  | INTERNAL |
| CK0896 | 0.0 |  |  | INTERNAL |
| CK0897 | 14-18 | W0449 | [14, 18] | MATCH |
| CK0898 | 0.55 |  |  | INTERNAL |

## VERIFICATION GATE
Commands: `### Verification ###` steps 1 and 2 verbatim, from `repo/apps/wired/audit_tasks/codeaudit` in Git Bash.
```
# step 1
559
0
# step 2
0
186
CK0710
CK0898
# git status --porcelain (before commit)
 M apps/wired/audit_tasks/codeaudit/crosscheck_comlab.csv
?? apps/wired/audit_tasks/progress_notes/T-AUD-49.md
```
- Expected success: step 1 = 559 (P4) then 0; step 2 = 0, 186 (P2), `CK0710`, `CK0898`. MET.
- Previous decisive failure absent: baseline step 1 printed 745 RULE errors; now 559, and no other ERROR line.
- Extra: changed rows differ only in `wiki_claim`, `wiki_value`, `verdict`, `note` (Python field compare: `other fields changed: []`); `csv` round-trip of the base file was byte-identical before the write; file has `\n` line ends (script asserts no `\r`).

## CODE REVIEW
- Scope: one CSV, 186 lines changed (`git diff --stat 4ba3dde`: 186 insertions, 186 deletions); no code, register, wiki or closing file touched.
- Every `wiki_claim` used is a root claim (`same_as` empty) and is present in the `--wiki` registers (checker has no `not in the wiki register` error).
- Every MATCH names the wiki quantity and condition and which end/element matches; every MISMATCH names the difference in one sentence; every CODE_ONLY lists two grep patterns; every INTERNAL says the scoring parameter it is.
- FIX_ closing values used as the wiki value: W1128 (FIX_SOURCED 250–300 °C), W0710 (FIX_ESTIMATE −10 to −35 % total trim). Other cited claims carry no FIX_ status.
- No findings.

## Time
| phase | start | end | minutes | context at end |
|---|---|---|---|---|
| first action → finish line (one session, plan: NONE) | 2026-12-05T20:49:31Z | 2026-12-05T20:56:40Z | 7 | ABSENT (no context meter exposed to the session) |

Minutes computed with `date -u` arithmetic; stop rule 50 min not reached.
