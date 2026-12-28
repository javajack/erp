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
| 27 | E-STK-PLAN, H-ATTEND, E-STK-ITEM, H-LEAVE | Consolidation in the final tasks | Same rebuild-and-compare check. Two removals were flagged for a lost citation range; in both the kept rule cites the same lines in narrower or split ranges and states every point of the removed rule. |
| 28 | H-LEAVE | `get_leave_balance_on` (rule 141) | Read whole against the rule: access check, default end date, the two separate horizons (usage and carry-forward expiry), the empty-allocation path and the two return shapes are all stated correctly. |
| 29 | E-ACC-PINV-JE, E-ACC-PAY | Late consolidation of early packages (27 and 1 rules removed) | Every kept rule holds all exact identifiers and numbers of the rule folded into it, except one field name, restored by hand. Five pairs read in full, including the three where the kept rule was not changed at all: each kept rule already stated everything in the removed one. |
| 30 | E-ACC-GL, E-ACC-SINV, E-CTL-ACC, E-CTL-TRADE, I-TXN, I-EINV-EWB, H-CLAIMS-LIFECYCLE, H-REST | Late consolidation and the last final tasks (3, 22, 4, 2, 0, 10, 23 and 1 rules removed) | Rebuild-and-compare on every removal, plus about twenty pairs read in full. One real loss found: after folding, the ledger-amount rule E-CTL-ACC-197 no longer said that the account-currency amount is copied when currencies match and otherwise divided by the rate and rounded to 2 decimals. Confirmed against the code and restored by hand. One kept sales-invoice rule had lost an exact field name; restored. All other pairs were true duplicates. |
| 31 | E-CTL-STOCK, E-STK-LEDGER | Late consolidation (5 and 0 rules removed) and two corrections the agent made on the way | The corrections were checked against the code. A cancelled stock movement is built with the negated quantity and the ledger service negates a cancelled set once more, so the default alone would not reverse; callers override the quantity. A non-stock item row is written but not revalued or reflected in the Bin. Both now stated correctly. |
| 32 | 13 audited packages | Corrections made after the third audit | Diffed every corrected rule file against the previous commit: no rule removed, none shortened except three where a garbled or false sentence was replaced (read and confirmed), no dangling rule ids, checker passes. The two high-severity corrections (E-ACC-PAY-425, E-ACC-GL-402) were read against the code: the payment form fills `paid_amount` only for a customer receipt or a supplier or employee payment with a positive net, and `received_amount` only in the other combinations with a negative net. Samples of the pattern sweeps were read; they add conditions and references and change no stated behaviour. |
| 33 | Domain specification pages | About twenty requirements and gap rows read against the rule records they cite (HR-R-010, HR-R-023, MFG-R-031, MFG-R-077, GST-R-078, GST-R-032, PAY-R-020, GSTR-R-010, INV-R-241, INV-R-444, STK-R-008, TRD-R-231, GL-B-001, GL-A-003 and others) | All matched except three, corrected by hand: PAY-R-146 gave the slip end as posting date where the rule passes the slip posting date and uses the slip end as value date; GST-R-007 inferred that a job identifier prevents a second refresh; STK-R-401 cited a rule about warehouse pickers. |
| 34 | Domain specification pages | Independent audits before and after the full verification | Before: 82 of 120 sampled items fully faithful, 5 wrong. The full verification then changed 1074 of 2363 items. After: 87 of 92 freshly sampled items fully faithful, 2 wrong (STK-R-175 stated a per-warehouse cap that the rule applies to receipts only; AST-R-065 placed a disposal-time step at restore). I read the rules behind all five findings and corrected the pages by hand. |

## What these checks do not show

- They cover about a dozen functions out of roughly 14,500.
- Agents report that helpers outside their chunk, framework internals and cited tests were often not re-read.
- No rule was executed against a running system.

## 35. E-MFG-BOM-PLAN after the second read: add_operations_cost (bom.py 2266-2335)

Read the whole function against rules E-MFG-BOM-PLAN-263, 265, 266, 267, 268 and 269. Every branch is covered: the remaining-cost test, the split by workstation cost component, the fallback per operation or single row, the job card branch limited to the card's operation, the additional operating cost, and the corrective cost with its unguarded division and the semi-finished filter. No behaviour found without a rule. Verdict: faithful.

## 36. E-MFG-WO after the second read: close_work_order (work_order.py 4066-4094)

The chunk checker reported this function and its three refusals as uncovered in chunk 6; the agent said another chunk's rules already state them. Confirmed: the package-level checker passes with nothing uncovered, and rules E-MFG-WO-436 and 442 state the permission check, the allowed status, the already-closed refusal, the job card refusal (including that only job cards visible to the user are counted) and the closing side effects. Only the on-screen message and the refresh notice have no rule, which is acceptable. Verdict: faithful.

## 37. E-BUY after the second read: PurchaseOrder.validate_minimum_order_qty

Read the whole function against E-BUY-036 and E-BUY-037. Covered: the empty-order skip, the lookup per distinct item, the sum of stock quantity over all lines of an item, rounding of both sides at the first line's precision, a missing minimum counting as zero, equality passing, the refusal and its three values, and the follow-on marginal warning. Verdict: faithful. The wording is terse and the conditions repeat the statement, which is a style point only.

## 38. E-ASSETS after the second read: Asset.get_written_down_value_rate

Read the whole function against E-ASSETS-053. Covered: the two cases where a supplied rate is kept, the choice of current value, the pending count (total rounded to two places less the opening and booked counts), pending years with the extra life added to months, the formula and its rounding, and the unguarded zero denominators. Verdict: faithful. The rule also states that the opening periods are deducted twice when the booked count is filled; that rests on another function and was not checked here.

## 39. E-ASSETS after the second read: _make_journal_entry_for_depreciation

Read the whole function against E-ASSETS-086. Covered: the skip for a row already linked or dated after the cut-off, the journal built with the credit line before the debit line, saving without permission checks, and submission only when the journal has no approval workflow (with the consequence that a draft leaves the row unbooked for the next run). Verdict: faithful. Style point: the assets rules are written in a clipped style and several repeat the statement in the conditions; accurate but harder to read than other packages.

## 40. Correction after the audit of the second read: E-MFG-BOM-PLAN-185 (update_parent_cost, bom.py 787-799)

The auditor said the rule's zero-cost edge case was wrong. Read the function: the whole body sits under a test that the total cost is non-zero, so a zero cost writes nothing and raises nothing, and parent rows keep their old rate. The corrected rule says exactly that, with the rate and amount formula, the restriction to rows of a BOM that are not cancelled, and no rounding. Verdict: the auditor was right and the correction is faithful.

## 41. Specification after re-verification: MFG-R-056 Work order status

Compared the requirement with rules E-MFG-WO-288, 290, 291, 292 and 293 as they stand after the second read. The status list, the completion test (rounded produced plus rounded process loss against the target), the in-process cases, the reservation statuses and the rule that a refresh must not overwrite a concurrent stop or close all match. The page adds a labelled design decision (a stopped order stays stopped), which departs from the source on purpose and says so. Verdict: faithful.

## 42. Specification after re-verification: TRD-R-339 (new requirement)

Compared with E-SELL-REST-176 and E-SELL-REST-250. Value is the company-currency net total counted once per document; quantity is the stock quantity of the item rows, each carrying its document's grouping and period. Matches both rules. Verdict: faithful.

## 43. New rule I-REST-259 and requirement GSTR-R-635 (default GST rate on reverse charge rows)

Read `modify_tax_defaults` in india-compliance `gst_india/overrides/company.py`. The code tests the absolute value of each shipped rate against 18 and then assigns the chosen rate, or half of it rounded to three decimals, without a sign; a rate of exactly 18 returns the shipped data unchanged. The rule states this, and says the effect on sales reverse charge rows was read from code and data and not run. The requirement keeps the sign and labels that as a design decision. Verdict: rule faithful; requirement departs from the source on purpose and says so.

## 44. Sweep correction: restoring a scrapped asset under a journal workflow

The settings table in the assets page (part 5) was changed from "left as draft" to "restore reversal refused". Rule E-ASSETS-100 lists the refusal "Workflow requires temporary disabling" for the restore reversal, while E-ASSETS-086 and E-ASSETS-095 leave depreciation and scrap journals as drafts when a workflow exists. The corrected row matches all three rules. Verdict: correction right.

## Hand checks on 27 December 2026 (modules, reports, sector packs)

45. Module contract, back-dating worked example: recomputed the moving-average replay by hand for the back-dated receipt (balances 2,400; 1,680; 2,580; 1,935; 2,735) and for the late freight cost (2,840 for 200 units, rate 14.20). All figures and the three adjustment entries agree.
46. Financial statements page, Schedule III Division I balance sheet specimen: heads and order match the schedule as I know it; both sides total 56,760. The trade payables sub-lines are abbreviated compared with the statutory wording; left to the verification lane.
47. Gap rows GP-A-002, GP-A-003 and GP-B-004 as applied to the budgets page: each written requirement matches its verified row. One sentence named a database; reworded to a constraint.
48. Restaurants sector page, worked journals J1 to J15: added up every entry by hand; all balance, and the tax amounts follow from the stated rates (5 per cent on food, 18 per cent on commission, 0.1 per cent deducted by the operator, 5 per cent composition, 10 per cent on royalty). The liquor purchase in J8 shows tax collected at 2 per cent as an illustration; I did not confirm the current rate myself.
49. Two claims added or corrected by the verification lanes, checked by my own web search (search summaries of secondary sources only, no primary text opened): FSSAI licences issued from 1 April 2026 have perpetual validity (retail page); delivery services through an e-commerce operator at 5 per cent without input credit from 1 November 2026 (restaurants and transport pages). Both are consistent with what several independent sources report. The sources disagree on the notification number for the second.
50. Report pages after verification: added up the horizontal trading account, profit and loss account, appropriation account, the grouped view and its balance sheet for the specimen firm by hand (72,30,000; 21,10,000; 8,90,000; 29,80,000); all agree, and the 8,90,000 and 2,38,000 profits reconcile through interest 1,12,000 and remuneration 5,40,000. The verification lane found the chart of accounts mapped security deposits to long-term loans and advances; corrected accounts A038 to A040 on the chart page to other non-current assets.

## 51. Chit fund worked journals (sector pack, 27 Dec 2026)

Added up journals 1 to 10 by hand. Journal 3: 1,58,200 + 10,000 + 900 + 900 + 30,000 = 2,00,000. Prize 2,00,000 less discount 40,000 less GST 1,800 on commission = 1,58,200. Share of discount 40,000 less 10,000 = 30,000 = 1,500 x 20. Journal 5: 50,000 + 1,08,200 = 1,58,200. All balance. The 18% rate on commission rests on S-CHT-034, a secondary source at medium confidence; not confirmed by me.

## 52. Exporters: nine-month realisation from 1 October 2026 (S-EXP-013)

My own web search (secondary sources and an RBI notification listing; pages not opened): commencement 1 October 2026 and nine months for goods are supported. The same sources report twelve months for rupee-invoiced or rupee-settled exports, which the page did not have. Added to the page's not-verified list; not added as a claim because I read a search summary only.

## 53. Fuel stations: Delhi petrol build-up (S-PET-017)

81.06 + 4.47 + 16.59 = 102.12, and 16.59 / (81.06 + 4.47) = 19.4%, consistent with VAT charged on price plus commission. My own web search found the 102.12 retail price on aggregator sites for November 2026; it did not find an official component breakdown for that date, so the three components are supported only by the lane's vendor source.

## 54. Consolidation of E-ACC-RPT-CORE-1 (second read, 27 Dec 2026)

The automatic check flagged rule 100 folded into rule 109 with the name AccountsReceivableSummary missing from the text. Read rule 109: it states the behaviour of both summary reports in words and keeps the class name in its source anchors; twelve rules still name the class. Nothing lost.

## 55. Consolidation of E-ACC-RPT-CORE-2

The automatic check flagged rule 077 folded into rule 184 with two source ranges lost (trial_balance.py 69-110 and the dimension-wise report 18-20). Read rule 184: it cites trial_balance.py 69-91 and 93-108 and the dimension-wise report 18-19, and its statement covers the fiscal year requirement, the date defaults, the order check and the clamping with a message. The ranges were narrowed, not dropped. Nothing lost.

## 56. Strict requirement re-check, GST-R-087 (27 Dec 2026)

The strict auditor said the requirement had sent portal error 4002 to a direct e-way bill and corrected it. Read the corrected requirement and rule I-EINV-EWB-264: on 4002 the existing bill is fetched by IRN, and only 2148 (returned at first or by that fetch) falls back to a direct bill. The corrected text matches the rule.

## 57. Strict requirement check, GST-R-203 (second round, 27 Dec 2026)

The auditor corrected the requirement to say an intrastate reverse charge account gets minus half the rate. Rule I-TXN-305: the rate is negated for accounts in the negative-rate list, halved for intra-state accounts, kept whole for inter-state accounts. The corrected text matches.

## 58. Fast strict lane on inventory core, part 1

The lane audited 138 requirements in about three minutes and corrected 8, a lower share than the other lanes, so I read three of its "faithful" verdicts against their rules: INV-R-619 (E-STK-SERIAL-315), INV-R-678 (E-STK-SERIAL-216 and 210) and INV-R-829 (E-STK-ITEM-468 including its refusal list, and 200). All three are faithful. Three of 130 is a small sample; it shows no sign that the lane rubber-stamped, not proof that it missed nothing.

## 59. Eleven rules dropped in the second read of E-STK-RPT-2 chunk 0

The lane dropped 11 of 72 rules and its notes did not say why, so I read its drop record: all eleven are recorded as merged into a named rule that says the same thing (first-pass duplicates across overlapping chunks). Read two targets: rule 028 keeps the Batch write permission and the ticked-rows-with-a-difference condition of dropped rule 254; rule 117 keeps the Accounts Manager refusal and the empty-selection refusal of dropped rule 116. Nothing lost in the two checked.

## 60. Consolidation of E-STK-RPT-2 after an id collision in the merge step

The merge step left 11 ids each carried by two different rules; the consolidation lane was told to renumber them. Checked afterwards: no id is carried twice; the seven chunk outputs hold 311 rules and the final file 303, and exactly 8 chunk rules have no rule in the final file with the same opening words, which equals the 8 duplicates the lane says it folded. Read one fold (chunk rule 048 into rule 170): rule 170 states the same numbering, opening test and replay test, with the precision unit as a formula. The automatic check had flagged it only because field names were replaced by words. A scan of all 62 packages finds no other duplicate id.

## 61. Consolidation of H-HR-RPT after 19 duplicate ids in the merge step

The consolidation lane folded 27 overlapping rules and moved 18 to new ids. Checked: no id is carried twice; 234 chunk rules less 27 folded equals the 207 in the final file. Read two folds the automatic check flagged for missing field names: screen-filter rule 013 into rule 157 (leave ledger) and rule 015 into rule 161 (monthly attendance). Both targets state the same defaults, required filters, company limits and choices in words. Nothing lost in the two checked.

## 62. Consolidation of E-SETUP and a cross-package reference

The lane judged 339 overlap pairs in about three minutes, folded 29 rules (528 to 499) and reported that rule E-ACC-BANK-426 still cited E-SETUP-473 for the exchange-rate provider chosen at setup, which is now E-SETUP-505. Read both: 473 is about reposting status, 505 is the provider rule. Re-pointed the citation by hand; E-ACC-BANK still passes. No other file cites a setup rule id that no longer exists. Read one flagged fold (holiday list total, 167 into 377): the half-day count is kept and the end-date default is referred to rule 423, which states it. A renumbered id that still exists but now means something else cannot be found mechanically; only this one was reported.

## 63. Merge script renumbered whole packages; references between chunks checked

A consolidation lane traced the duplicate ids to research/kb/_tools/merge_chunks.py. Reading the script showed the wider cause: for a package whose first rules were written through the chunk pipeline, the kept "before" copy is empty, so every rule counts as new and is renumbered at merge. A reference from one chunk to a rule in another keeps the old number, and rules copied in from another chunk become duplicates. Ten merged packages were affected (three accounting report packages, two stock report packages, HR reports, company setup, permissions and workflow, document model, payment gateways). Comparing each rule file with its copy before the re-read confirms it: in nine of the ten, most old numbers now name a different rule.

What I checked, by replaying each merge (the replay reproduces the merged numbering for 3,211 of 3,242 rules that can be matched):
- References between rules: 44 shifted. The consolidation lanes had corrected or reworded 42. Two were still wrong and I fixed them: E-ACC-RPT-CORE-1-206 (168 to 169) and P-GATEWAYS-003 (258 to 271, before its consolidation ran).
- Chapters: the lanes rewrote nearly every line that quotes a rule number. All 219 numbers on lines they left unchanged name the right rule. Lines they rewrote were not re-checked by me.
- Citations from outside the package: none stale (the reports page was re-pointed earlier, E-ACC-BANK-426 was fixed in entry 62, GP-A-027 matches the current rule).

My own mistake: a first version of the chapter check matched rules on their first 60 characters, which several permission rules share. It flagged three chapter numbers as wrong and I changed them. Reading the old and new rules showed all three had been right; I restored the three lines and redid the check on 300 characters.

Script fixed: a rule's own id is never rewritten by the redirect pass, and the "before" copy of the three packages still to merge (CRM, support, miscellaneous) was refreshed first. Their merges kept every existing number: CRM 441 of 441, miscellaneous 569 of 579 with 10 folded, support 358 of 365 with 7 folded.

## 64. A lane copied rules for about 9,000 unread lines (E-MISC chunk 0)

The lane said so in its reply. Split the unread client scripts, hooks and module-level code into three follow-up tasks. First two done: 63 of 74 rules revised and 23 added, which shows the unchecked copies were not good enough. Read one revised rule (time-sheet timer dialog) against the code: fields, defaults and pre-fill match.

## 65. Second read of setup, framework, CRM, support, miscellaneous and payment gateways

Independent audits after the re-read, 30 sampled rules each, fully faithful: company setup 29, permissions and workflow 27, document model 25, CRM 25, miscellaneous 25, support 28, payment gateways 27 (186 of 210). No wrong citations; 4 rules judged inaccurate, the rest incomplete. Every finding was corrected and related rules were screened by pattern (by keyword, not a full re-check). Read one corrected rule against the code myself (P-GATEWAYS-230, Razorpay order creation): amount conversion, logging order, credentials condition, returned value and failure message all match. All seven packages pass the verifier with no duplicate ids, and no file cites a rule id that no longer exists in them. Agents routinely said they did not re-open every helper, caller or test.

## 66. Decisions under the flexibility principle (27 December 2026)

- What: the product owner set one principle (never rigid, never block a user where a rule and the situation conflict) and asked for every open decision to be closed under it. I wrote the principle page (rules F1 to F9, five firm points; the rules and firm points are my reading), decided the 52 module points, the 15 finance core points, the 12 labelled design decisions and GP-A-016, then 27 further points and 53 older refusals that editors and reviewers raised.
- How applied: 13 Sonnet editing lanes, each owning named pages, then 4 independent Sonnet review lanes that read 30 pages in full, then 4 lanes for the refusals the reviewers listed, then 1 cross-page lane. Records per place changed are in research/modules/decisions-apply-*.jsonl; review reports in research/modules/decisions-review-R1..R4.md.
- Review result: 60 problems found and fixed (41 "contradicts a decision", 7 "disagrees within a page", 8 "pages disagree", 4 level wording). None classed as a firm point weakened, none as arithmetic.
- My own checks: read six new posting rules (J185, J198, J201, J207, J226, J227) and J228 for balance, all balance; read K6, the posting-engine fallback and the negative stock section against the decisions, all match; fixed J186 by hand, where a lane had written a valuation-method change against an account role that did not exist; scanned the added lines for wording that would let a journal be unbalanced or posted history be edited, none found; page checks pass on all changed pages except two that failed the same way before today (chart of accounts: HTML found; purchase scenarios: sidebar order 2.5).
- Numbers: 36 source pages changed, 1,151 decision tags (136 distinct), posting-rule catalogue 180 to 228 rules, one new account role (R327). Build 483 pages, 176,763 internal links, 0 bad; 38 diagrams on the changed pages render.
- Limits: the decisions are mine, taken on the owner's principle, not confirmed one by one. Reviewers were the same model family as the editors. Lanes reported judgement calls that I accepted without reading each place. Pages outside the 36 (sectors, reports, compliance, multi-entity, platform) and the generated domain specifications still state refusals written before the principle; the principle page says it wins where they conflict.

## 67. Sweep of the remaining pages under the flexibility principle (27 December 2026)

- What: after the user said "continue", eight Sonnet lanes read 60 pages in full (25 sector packs, workflows and scenarios, reports, compliance, adaptability, platform, AI, product) and revised every statement where the system refused or blocked something, following a fixed nine-case procedure. Result: 391 register entries on 52 pages (169 statutory checks, 96 business rules, 47 missing set-up, 20 approvals, 15 gates, 4 closed dates, 7 second ways, 33 kept). Register page generated from the lanes' records: product/flexibility-register.md.
- My decisions on top: 14 checks that protect an outside person (expired or recalled stock, prescription drugs, client and subscriber money, pledged goods, foreign contributions) set to "ask for a reason" instead of warn, added as rule F10; expense claim approval restored to "ask for approval" as a separation of duties; withholding switch-off kept at "ask for a reason"; off-cycle pay slips allowed; three refusals on core/open-items revised by hand; agent guide rule "refusals are part of the behaviour" replaced.
- Independent audits (Sonnet): A and B sampled 107 sector and compliance records, 102 ok, 5 problems fixed, plus 6 fixes outside the sample including one reversed statement of law (hotels SEC-HTL-R-052). C sampled 20 workflow and platform records, 15 ok. Because C found an event counted twice at level warn, D audited the other 15 workflow records: 8 ok, 7 problems, 5 of them double counting (tax in both depreciation base and credit, tax reversed above the original, distribution above the pool, collected charge left in place, credit claimed twice). All fixed.
- My mechanical check: for every changed page, the multiset of claim ids and of numbers before and after is identical, except coverage counts on the two parity pages and one claim id an auditor added (S-CHT-059).
- Limits: the workflow lane was wrong on 12 of 35 records; the sector lanes were sampled at about 1 in 4 with a 5% problem rate, so some errors of level or case probably remain in the unsampled three quarters; no double counting was found in the sector sample but the sample cannot exclude it. Pages with no keyword hit were not re-read. Generated domain specifications were not revised.


## 68. Full audit of the flexibility register, and ten more sector packs (27 to 28 December 2026)

**Audit.** Six Sonnet audits (E1 to E6) read the 246 register entries that audits A and B had only sampled. 35 had problems, all fixed: 17 weakened a firm point (mostly one event counted twice), 9 softened or dropped a statement of law, the rest were levels or mismatches. With audits A to D that is 52 problems in 388 entries read. A further lane (H3) raised nine checks that protect buyers, members, patients, subscribers and depositors to "ask for a reason", and added the "serial already sold" case to the inventory and point-of-sale pages.

My checks on the audit edits: compared every number and claim id on the 33 changed pages with the previous commit by script. The only differences are five existing claim ids cited again and one "24 hours" restated with its claim. Read those three lines. All changed pages pass check_page. Regenerated the register from the records (391 entries).

**Sector packs.** Five research lanes wrote ten packs (MPW, ELR, HBM, AGI, SCR, IMP, GVC, ITS, NGO, DFP); five separate verification lanes re-opened sources: 505 claims checked, 55 corrected, 1 unconfirmed. Verifiers also fixed double-counting risks they found on every page.

My checks: a script added up all 128 worked journals; every one balances. Read J3 and J4 of the government contractors page and J4 and J5 of the agri-input page by hand. Looked up two claims: metal scrap tax deduction (notification 25/2024, 2 percent, 10 October 2024) confirmed against the Council copy; fertiliser authorisation validity of five years not confirmed (no amending order found), and the page now says so. Looked up the e-invoicing of reverse-charge self-invoices from 1 January 2027 (notification 04/2026): confirmed from secondary commentary, and the existing pages state it consistently. All ten pages pass check_page with their claims files, have no "level stop" and no refusal wording outside statements of fact, and their diagrams render.

**Not checked by me:** the corrections themselves beyond these samples; the verifiers' added requirements; quotes taken through the fetch tool's summaries. The charities pack has only 9 primary sources in 75 claims.


## 69. Senior-model audit of all 35 sector packs, and the pain-point analysis (28 December 2026)

Five runs of the most capable model (seven packs each) read every sector page in full. 169 findings (6 high, 94 medium, 69 low), 146 fixed on the pages; 66 requirements added. 465 pain points recorded with rank, evidence and the requirements that answer each. Records: research/sectors/fable-audit-F1..F5.jsonl and pain-F1..F5.jsonl.

My checks: every page passes check_page with its claims file; no claim citation present before is missing after; every worked journal still balances by script; no check was set to stop; no em dash added. Read the corrected insurance journal 7 (98,000 bank plus 2,000 tax deducted against 1,00,000 commission) and agree with the fix. Three register records were stale after the runs raised checks to "ask for a reason" (SWEEP-SEC1-53, SWEEP-SEC4-22, SWEEP-SEC5-14); updated them and regenerated the register. Requirement counts on the sector overview refreshed (1,884).

I wrote evidence/sector-pain-points.md myself. The theme counts come from keyword matching (first match wins, 44 of 249 top-ranked pains unmatched) and the section on what to build first is my reasoning, both labelled so on the page.

**Not checked by me:** the other 168 findings and the 66 added requirements one by one; rules the runs added from their own knowledge; whether any pain point is real, since no user was asked.


## 70. Codex full sweep, sector priorities and ten deep dives (28 December 2026)

Twelve Codex jobs, sequenced by a background script: demand research (top ten sectors); five review-and-correct sweeps ({"S1":138,"S2":72,"S3":123,"S4":90,"S5":100} recorded findings, 523 in all); five deep-dive jobs (two sectors each); one integration pass (763 recorded changes, four shared engines specified, layer map written). I read only the verdicts, not the work.

My checks, all mechanical: every changed page (124) passes check_page with its claims files; no generated or protected file was touched; every sector worked journal still balances by script; site builds (507 pages) with 0 broken links; the ten deep-dive diagrams render: true.

**Not checked by me:** any finding, correction, statutory fact, ranking or design decision in this round. Codex rated most of its own findings high, which reads as severity inflation. One model family wrote and checked everything in this round.


## 71. Fable review of Codex's commit f4d3c33 (28 December 2026)

Seven runs of the most capable model read about 1,321 changes (diffs of the five swept parts; the ten deep dives, sector priorities and layer map in full). 141 problems recorded (3 high, 41 medium, 97 low), 106 fixed on the pages. By verdict: regression 40, inconsistent 35, good-but-incomplete 19, overclaim 14, firm-point 12, layering 12, rigid 5, unsupported 3, wrong-fact 1. Records: research/review/fable-review-R1..R7.jsonl.

Pattern: Codex's accounting and statutory facts held (every journal recomputed balances; one minor wrong citation). Its recurring fault was reversing or rewriting decided behaviour under the old decision tag, in both directions (softening kept refusals, and hardening decided warnings).

My own work: fixed two cross-lane items by hand (core/external-subledgers control-total refusal restored; manufacturing deep dive proposal acceptance is by a person). All 69 changed pages pass check_page; sector journals balance by script; build 507 pages, 0 broken links.

**Left open:** event names for the same operation differ across deep dives and need one catalogue in ai/api-design; about 40 MCP tools in deep dives are proposals not yet on an owner page (now marked so); four sector demand scores break the rubric (disclosed on the page, scores unchanged); 35 recorded problems not fixed, mostly low. Reviewers confirmed late-2026 law from secondary sources only.


## 72. Opus round: all recorded open problems addressed (28 December 2026)

Eight Opus subagents. O1: one operation and event catalogue (185 operations, 139 tools, 32 events) with check_operations.py. O2: 20 decisions on the unfixed review records, four demand scores redone (wholesale now first). L1 and L2: 255 distinct legal questions. S1 to S4: 534 sector items triaged, 216 settled, 300 still listed with a label.

My checks: found the cash-withdrawal answer stated as settled when the Act and the department table conflict; corrected in the answer file and on the withholding page. Corrected L1-106 (hotel slab) and downgraded L2-033 and L1-049; flagged 18 answers with weak citations. check_page.py did not validate D- claim ids; fixed, and all deep dives pass. 97 changed pages pass; sector journals balance; operations check OK; build 509 pages, 0 broken links; diagrams render.

**Not checked by me:** the other settled answers one by one; recomputed journals beyond debit equals credit; core pages' remaining review questions were not relabelled.
