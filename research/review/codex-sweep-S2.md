# Modules and reports review, 28 December 2026

All eight module pages and three report pages were reviewed. The log records 72 findings, 57 high and 15 medium, with 47 sourced claims. All pages pass the repository checker. Arithmetic checks covered both trial balance layouts, comparative statements and selected journals. No implementation or live filing was tested.

## Ten findings that matter most

1. **Duplicate posting.** A retry key cannot protect against another connector importing the same event. Claim the business origin once and check access again before returning a saved result. S2-1, 2, 61.
2. **Back-dated stock.** Replay must reach transfers, output and later counts. A superseded worker could otherwise publish stale values after close. Check work versions in every commit. S2-3 to 9.
3. **Factory costs.** Idle capacity could inflate stock. Separate unconsumed material, unfinished conversion and finished goods. Recompute periodic closing differences against amounts already posted. S2-11 to 13, 67, 70 to 72.
4. **Trade.** An override for extra billing could clear the same receipt twice. Allocate quantities, accruals and landed costs by source line and show unmatched claims. S2-16 to 21.
5. **Counter sales.** Preserve offline evidence and pending tender status. I treated each sealed, balanced batch as one posting document within a shift, with late bills in supplements. S2-22 to 26, 63, 64.
6. **Payroll.** Separate ordinary salary tax at payment from register accrual. Test September EPF by membership history and ESI by entry class. S2-27 to 31, 68, 69.
7. **Assets and projects.** Reconcile depreciation by component and tax block. Release prior recognition once when invoicing. S2-32 to 35, 65.
8. **Statements.** Include posted closing stock in the trial balance. Recast expenses by nature once and reconcile Schedule III rows, equity, ratios and EPS. S2-38 to 45.
9. **Other forms.** Separate LLP audit from certification, trace restricted funds and reconcile cash movements to both balance sheets. S2-46 to 50.
10. **Registers.** Preserve a single taxable base across tax heads. Reconcile filing versions, challans, paid supplier bills and settlement deductions to source evidence. S2-51 to 60, 66.

## What I would redesign

Store each allocation with its origin, effective date, recording time, amount and remaining share. Use those links for posting, reversal, collections and report drill-down. Publish each dated form with executable examples that screens, API and MCP all run against the same snapshot.

## Cross-part issues

- `workflows/payroll-accounting.md` credits tax 4 in the register. Unless payment coincides, accrue 97 payable, then clear it against bank 93 and tax 4 under J106.
- `core/documents.md` and `core/posting-engine.md` should distinguish the whole shift from each posting summary, including a late supplement.
- `core/posting-rule-catalogue.md` needs an explicit periodic unfinished-order entry alongside J227 and a route for the sold share of corrections outside closing stock.

## Verification limits

The pages retain open questions on section 62 source conflicts, MSMED commencement and transitions, filing utilities, GST amendments, state payroll rules, portal rounding, LLP audit and specialist disclosures. The examples do not certify filing readiness.
