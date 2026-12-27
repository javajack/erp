# Sweep audit B (SEC4, SEC5, CMP), 27 December 2026

## Counts

| File | Sampled | ok | Problems | Fixed |
|---|---|---|---|---|
| sweep-SEC4.jsonl | 15 | 14 | 1 | 1 |
| sweep-SEC5.jsonl | 22 | 20 | 2 | 2 |
| sweep-CMP.jsonl | 17 | 17 | 0 | 0 |
| Total | 54 | 51 | 3 | 3 |

## Problems (all fixed)

- SWEEP-SEC4-27, CASE RIGHT. "One open shift per counter" was marked kept, but opening a second shift breaks no firm point by itself. Now one open shift is the default and a second is a check at level warn, with each shift recording only its own float. Page and record corrected.
- SWEEP-SEC5-6, LAW UNCHANGED. The page no longer said that the removed subscriber's money is paid only to that subscriber (S-CHT-025). Restored in SEC-CHT-R-011 and its screen text. Record updated.
- SWEEP-SEC5-14, LAW UNCHANGED. Chit edge case 13 called the 80% loan-to-value ceiling (S-CHT-059) a "default ceiling". Now "legal ceiling", level warn.

## Outside the sample

The git diff against 5351d26 was read for all 21 pages in the three record files (changed lines, word diff, no context lines). A script comparison of claim ids and figures, old against new with decision tags removed, found no difference before the fixes. The only addition now is the S-CHT-059 citation in chit edge case 13. No further altered statement of law was found.

## Checker

check_page.py is OK on the two edited pages (retail-counter-and-chains, chit-funds-and-nidhi-companies). It was not run on the unedited pages.

## Not settled

- modules/point-of-sale.md step 1 (line 75) still says "One open shift per counter and per cashier", and MOD-POS-R-002 is related. It was outside this audit and was not edited. It should be aligned with the retail page, or SEC4-27 reverted, by whoever owns that page.
- Judgement calls accepted as kept: SEC5-37 (three weights that contradict each other, input validity) and CMP-30 (one registration per branch at a time). Neither is squarely one of the five firm points.
- CMP-18: the earlier required reason for switching withholding off is now optional (level warn). It follows the default level; the owner may want "ask for a reason".
