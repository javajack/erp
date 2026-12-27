# Sweep audit E3 (SEC3, records not covered by the earlier sample), 27 December 2026

## Counts

- Records sampled: 43.
- ok: 36. Problems: 7 (FIRM POINTS 4, CASE RIGHT 1, LAW UNCHANGED 1, MATCHES 1). All fixed.
- Per-record verdicts: sweep-audit-E3.jsonl.

## Problems

1. SWEEP-SEC3-3, FIRM POINTS. A unit already sold is also "not in stock", so warn allowed the same vehicle to be billed twice; a written-off stolen unit could be expensed twice. Both closed on the page.
2. SWEEP-SEC3-7, MATCHES. SEC-AUT-R-032 said "must be classified before posting" and then posted unclassified payouts; reworded as the default.
3. SWEEP-SEC3-8, FIRM POINTS. Automobile R-039 and manufacturing R-039 let one tax amount count in both credit and depreciation base at warn; now counted once, switched by a new entry.
4. SWEEP-SEC3-19, FIRM POINTS. Single-contract adjustment followed by a whole-run reversal could reverse or recognise the same amount twice; adjustment now linked to the run.
5. SWEEP-SEC3-23, CASE RIGHT. Project account is money held for buyers (F10), so the level is ask for a reason, not warn (R-034 and edge case 10).
6. SWEEP-SEC3-47, LAW UNCHANGED. SEC-TRN-R-026 weakened the Part B rule from "omission allowed only within 50 km" to "expected only"; the rule is stated again.
7. SWEEP-SEC3-61, FIRM POINTS. Going on posted reverse charge on top of forward charge tax on one supply; reverse charge now replaces the charged tax by a new entry.

Record lines and flexibility register rows were updated for SEC3-3, 8, 19, 23 and 61. SEC3-7 and SEC3-47 needed a page change only.

## Outside the sample

- A comparison of backticked tokens (claim ids, parameters), rupee amounts, percentages and numbers on the five pages against 5351d26 shows one difference: SEC-TEX-R-028 newly cites gst.jobwork.residual_rate. Audit A already noted it.
- No other hunk was found that changed a statement of law.

## Could not settle (owner to decide)

1. SEC3-20 (booking in an unregistered RERA project) and SEC3-22 (advance above the limit without an agreement, not in this sample) stay at warn. F10 names money held for a client or subscriber; whether it covers a home buyer's money before it reaches the project account is a judgement.

## Coverage

- The diff against 5351d26 of all five pages named in the records was read. The pages themselves were read only where a search was needed.
- check_page.py returns OK for the five sector pages and the flexibility register.
