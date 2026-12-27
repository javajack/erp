# Sweep audit E5 (SEC5, records not covered by the earlier sample), 27 December 2026

## Counts

- Records sampled: 48.
- ok: 45. Problems: 3 (CASE RIGHT 1, LAW UNCHANGED 1, FIRM POINTS 1). All fixed.
- Per-record verdicts: sweep-audit-E5.jsonl.

## Problems

1. SWEEP-SEC5-5, CASE RIGHT (level). Chit money is money held for subscribers (F10) but a wrong use was only at warn; raised to ask for a reason in SEC-CHT-R-008 and R-009, record and register row.
2. SWEEP-SEC5-24, LAW UNCHANGED. Insurance SEC-FIN-R-020 dropped the only statement on that page that a late credit note cannot reduce output tax; restored, record and register row updated.
3. SWEEP-SEC5-25, FIRM POINTS. Printing edge case 11 let forward charge be applied outside its conditions while SEC-PRT-R-035 still applied reverse charge, taxing one royalty twice; forward charge now replaces it. Page change only.

## Outside the sample

- A script compared backticked tokens, rupee amounts, percentages and numbers on the five pages with 5351d26, with decision tags removed. The one difference is the S-CHT-059 citation in chit edge case 13, already noted by audit B.
- No other hunk was found that changed a statement of law.

## Could not settle (owner to decide)

1. SEC5-1 (draw before security and certificate), SEC5-12 (nidhi deposits beyond the NOF multiple or after an NDH-4 failure), SEC5-17 (breaking the unencumbered deposit) and SEC5-44 (jewellery scheme tenure and cash payout) stay at warn. Each protects subscribers, depositors or scheme members, but whether F10 reaches them is a judgement: F10 names money held for a client or subscriber, a lender or a donor.

## Coverage

- The diff against 5351d26 of all five pages named in the records was read in full, with one line of context. The pages themselves were read only where a search was needed.
- check_page.py results are for the four pages edited and the flexibility register; jewellery and services were not edited.
