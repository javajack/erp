# Orchestrator spot checks

These are hand checks by the orchestrating model: for each entry the whole function was read at the pinned commit and compared with every rule that cites it. They are a small sample, chosen by hand from functions with many branches, and are not a statistical audit.

| # | Package | Function or rules checked | Result |
|---|---|---|---|
| 1 | E-ACC-GL | Rules 056, 074, 076, 077 | Accurate. |
| 2 | E-SELL-REST | Rules 060, 163, 214 | Accurate. |
| 3 | E-ACC-RPT-CORE | Report filter validation (2 rules) | Complete and accurate. |
| 4 | E-ACC-PAY | Unallocated amount on a payment (rules 046, 053, 054 after the strict re-read) | Accurate including rounding. First-pass text repeated sentences across fields; the re-read removed the repetition without losing detail. |
| 5 | L-REPAY | Allocation of a repayment against demands | Accurate, but omits the default rounding precision of 2 and the returned leftover amount. Packages written from scratch by the cheaper model are accurate but miss detail of this kind. |
| 6 | E-CTL-ACC | Current tax and net amount (rules 304, 314, 315, 316) | All branches covered and accurate. |
| 7 | I-EINV-EWB | Chunk 0 revisions, measured | Unique text per revised rule rose from about 32,000 to 38,000 characters across 93 rules; no rule lost more than 30% of its content. |
| 8 | I-TXN | Reverse charge validation (rules 091, 092, 093) | All branches covered: sign rules for ordinary and reverse-charge rows, return handling, the rounded zero-sum test. Accurate. |
| 9 | I-EINV-EWB | E-invoice cancellation window (rules 206, 209) | Accurate: 24 hours inclusive, missing acknowledgement time handled, non-strict mode returns false. |
| 10 | E-STK-LEDGER | Chunks 3 and 4: 16 dropped rules | Every dropped rule names the rule it was merged into; reasons are duplicate summaries. Unique text of 51 revised rules rose from about 25,000 to 35,000 characters. |
| 11 | E-STK-LEDGER | Moving-average valuation (rules 320, 321) | All nine branches covered and accurate, including the zero floor on outflows at a set rate and the negative-stock fallbacks. |
| 12 | H-PAY-SLIP | Unpaid leave days from leave applications (rule 248, chunk 2) | Accurate, including the half-day and partial-pay weights. The stated edge case (half-day holidays treated as full holidays when holidays count as working days) was confirmed against the caller. |
| 13 | H-PAY-RUN-TAX | Income-tax slab calculation entry point (rules 064, 068, 069) | Accurate: zero tax through the relief limit, marginal relief replaces tax only when it yields a value, surcharge then other charges. |
| 14 | H-PAY-RUN-TAX | Report row filtering by user permissions (rule added in chunk 4) | The agent reported its own slip: the rule said shared records are always kept. Checked against the framework: the exception needs a report column linking to Salary Slip, which only Salary Register has. Corrected by hand before the merge; verifier still passes. |
| 15 | I-GSTR1 | Quarter-end partition of invoice rows (rule 053) | The agent asked for a second look. The rule matches the code as written: at quarter end, rows found in the two earlier months' filings stay in the upload and rows not found are set aside. That reads as the reverse of what the list name implies. Kept as an open question; it may be a defect in the source at the pinned commit and must not be copied without a decision. |
| 16 | 10 re-read packages | Rule ids mentioned in rules and chapters | No mention of a rule id that does not exist. |
| 17 | 11 re-read packages | Rules added by the re-read compared with older rules citing the same code lines | About 170 of roughly 480 added rules share most of their cited lines with an older rule owned by another chunk. Some are proper refinements; some restate the same behaviour. Later lanes are told to check the whole package before adding, final tasks now carry the candidate pairs, and a consolidation task is queued for each package finalised before this was noticed. |
| 18 | H-PAY-SLIP | Consolidation of 13 duplicate rules in the final task | Rebuilt the pre-consolidation rule set and compared each removed rule with the rule it was folded into: every number and named field of 12 removed rules is present in the kept rule, and every cited range is still cited. The one flagged difference was read by hand; nothing was lost. No dangling rule ids. |
| 19 | I-GSTR3B-ISD | Bill of entry tax validation, 8 rules the re-read left unchanged (chosen because this lane revised few rules) | All branches covered and accurate: account checks, allowed accounts, charge type, the tolerance of 1 on manual tax, the required integrated-tax row. The low revision rate here reflects sound first-pass rules, not a skipped read. |
| 20 | H-PAY-RUN-TAX, I-GSTR1 | Consolidation in the final tasks (11 and 2 rules removed) | Same rebuild-and-compare check as entry 18: no number, field name or cited range lost; one flagged pair read by hand, nothing lost. |
| 21 | E-ACC-PRICE-TAX | Applying a price or discount rule to a line (rules 290, 293, 294) | All branches covered and accurate, including the unit conversion on a rule rate, the discount-on-rate option and the zero-base fallback. The re-read added a true observation the first pass lacked: a flat discount amount is not converted when the rule currency differs. |
| 22 | E-ACC-BANK | Allocating vouchers to a bank transaction (rules 147, 153, 154, 156) | All branches covered and accurate: over-allocation refusal, removal when nothing remains, partial allocation without clearance, reciprocal update of a linked bank transaction. |
| 23 | I-GSTR3B-ISD | Verdicts on 15 overlap candidates in the final task | None judged a true duplicate. Read the verdict notes: the added rules state only what the older rule lacked and refer to it, as the revised instructions ask. |
| 24 | E-STK-ENTRY | Materials read from a job card (rule 274) | The agent reported it had wrongly left this rule unchanged. Checked against the code: the material query selects none of the three account fields, so the replacement the rule called conditional always happens. Corrected by hand before the merge. |
| 25 | E-STK-RCPT-DLV, E-STK-ITEM, E-ACC-STRUCT | Chunks where most rules were revised, some by script | Unique text grew (for example 106,000 to 114,000 characters over 545 rules) and no rule lost a substantial part. A rule that had combined two imports was split, and the split-out behaviour was found in a new rule. |
| 26 | E-STK-ENTRY, E-STK-RCPT-DLV, E-ACC-STRUCT, E-ACC-PRICE-TAX, I-GSTR2-RECO | Consolidation in the final tasks | Same rebuild-and-compare check as entry 18. One kept rule had lost an exact field name; restored by hand. |

## What these checks do not show

- They cover about a dozen functions out of roughly 14,500.
- Agents report that helpers outside their chunk, framework internals and cited tests were often not re-read.
- No rule was executed against a running system.
