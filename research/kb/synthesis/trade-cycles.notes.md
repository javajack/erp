# Notes on the trade-cycles synthesis

## Output
- trade-cycles.md: requirements TRD-R-001 to TRD-R-100, sidebar order 16.
- trade-cycles-2.md: requirements TRD-R-101 to TRD-R-151, sidebar order 17.

## Chapters read in full
E-CTL-TRADE, E-SELL-ORDER, E-SELL-REST, E-BUY, E-ACC-PRICE-TAX.

## Rule files opened (approximate share read)
Records were read in a compact form: statement, formula, errors, edge cases, open questions, confidence. Titles, sources and tests fields were not read as text, apart from a sample.
- E-CTL-TRADE: status, progress, over-allowance, returns, selling and buying controllers, pricing and party services. Roughly three quarters. Not opened: most of 8-17 and 34-48 (bundles, valuation allocation), 66-76, most of 266-379 (browser), 407-438, 451-460, 466-467, 484-500.
- E-SELL-ORDER: order, quotation, mapping, credit, proforma, bundle, installation, roughly two thirds of the behaviour rules. Not opened: most customer master rules, data-model records apart from a few, most browser rules.
- E-SELL-REST: a small share (party item restrictions, settings, delivery schedule line, sales team table, credit balance, a few reports).
- E-BUY: about two thirds (behaviour rules). Not opened: most browser rules, part of the reports, and the rule pairs the chapter lists as overlapping (277, 278, 302).
- E-ACC-PRICE-TAX: behaviour rules 131-343 and 344-524 read; data-model records read for field defaults; 1-130 lifecycle and role records, 164-174 browser rules read partly or not used.

## Test hints
The traceability test hints are written from the rule behaviour. The rules' tests fields hold names of source tests; they were sampled only and were not used to write the hints.

## Re-read check
Ten requirements re-read against their records: TRD-R-034, 038, 043, 071, 087, 095, 102, 132, 145, 148. Corrections: TRD-R-034 (delivery note exposure excludes Closed and Stopped and returned stock), TRD-R-148 (which certificate terms are locked). Two further items went to the do-not-copy table (certificate overlap and submission filter, open shipping band).

## Unsure
- Worked examples use assumed precisions; the scorecard weighting function in 5.7 is invented as an illustration and labelled "Suppose".
- TRD-R-090 treats a 5.00 percent overflow as accepted and 5.02 as refused; floating point behaviour exactly at 0.01 over was not analysed.
- Whether the credit check at order submission counts the order being submitted is inferred from E-SELL-ORDER-044 and E-SELL-ORDER-347 (used in example 5.3).
- Rules marked medium confidence that matter: E-BUY-026, E-BUY-316, E-BUY-038, E-ACC-PRICE-TAX-304, 413, 426, 497, 522, 523, 524.

## Found doubtful or inconsistent in the knowledge base
- The finance core states the credit check at invoice posting with warn, approve or block; the rules check on order, delivery, invoice and journal (E-SELL-ORDER-268 to E-SELL-ORDER-272).
- E-BUY-012 wording for cancellation ("such a purchase") is ambiguous; E-CTL-TRADE-389 is clearer and was used.
- E-CTL-TRADE-446 and E-CTL-TRADE-468 describe margin and discount and E-CTL-TRADE-448 then overwrites the rate, losing the margin.
- E-CTL-TRADE-478 asks for an exact batch while E-CTL-TRADE-481 and E-ACC-PRICE-TAX-463 allow a blank batch (different lookups, easy to confuse).
- The withholding compliance page has rules (higher rate without tax identity) that the pricing and tax records do not contain.
- E-BUY chapter itself notes overlapping rule pairs written in separate passes.

## 2026-12-26: part 3 (E-CTL-TRADE uncited rules)
- trade-cycles-3.md: TRD-R-201 to TRD-R-336. Coverage of the 319 listed rules is in trade-cycles.cover-E-CTL-TRADE.jsonl (288 specified, 0 already stated, 31 out of scope).
- Records of all 319 listed rules were read on statement, conditions, steps, formula, settings, errors, ledger effects, edge cases, porting notes and open questions.
- Ten requirement areas were re-read against their records (E-CTL-TRADE-062, 065, 229, 270, 315, 424, 431, 457, 463, 499); wording for 062 and 065 was corrected.
- Test hints are written from rule behaviour, not from the rules' tests fields.
- Sidebar order 16 follows the task file; part 2 uses 17, so the order of parts in the sidebar should be checked. Part 1 does not yet list part 3.
