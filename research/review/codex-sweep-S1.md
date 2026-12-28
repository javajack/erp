# S1 review of Core and Multi-entity

28 December 2026. Reviewed all 12 Core and four Multi-entity pages. The log records 138 corrections, including 77 high, 60 medium and one low. The claims file records 11 primary-source checks.

## Ten findings that matter most

1. A retry after an edit or key expiry could post the same event twice. Permanent source identities now cover all channels and child effects. See S1-7, 19 and 99.
2. A timestamp alone could reproduce the wrong signed accounts. Committed book positions, locked closes and versioned snapshots preserve the original cut. See S1-10 and 16.
3. A shared payment or instalment could be consumed twice. Lock the whole allocation, preserve dated slices and undo only dependent effects. See S1-35 and 40.
4. Revaluation could erase foreign units and revalue historical-cost equity. Measure outstanding monetary exposures and release earlier adjustments once. See S1-32 and 54.
5. A billed job-work return omitted reversed input tax. A stock cutover surplus lacked a credit. J210 and J190 now balance in both cases. See S1-56 and 57.
6. Posting date could select the wrong GST rate. Resolve supply, invoice and receipt timing, and version classification and credit conditions separately. See S1-63, 124 and 125.
7. Payroll accrual triggered salary withholding too soon. Separate projection from payment and preserve the applicable Act across the transition. See S1-53, 65 and 66.
8. Advisory checks could override separation of duties. Enforce maker, beneficiary, delegation and release restrictions at execution. See S1-104 to 107 and 137.
9. Automatic balancing could duplicate explicit branch dues. Pair only residuals and keep consolidation adjustments in a separate group book. See S1-111, 112 and 116.
10. Net settlements and supplier credits hid unpaid shares. The workbench now separates deductions, reserves, claims, cash custody and disputed amounts. See S1-36, 49, 78, 100 and 102.

## What I would redesign

Generate the journal tables, posting-role bindings, validation messages and API and MCP previews from one versioned rule definition. Include worked entries, source identity, reversal policy and reconciliation keys for every variant. Run the same fixtures against each backend. Make the owner's daily exceptions and the accountant's reconciliation workbench two views of that evidence.

## Cross-part handoffs

- `modules/manufacturing.md` shows a billed job-work return without the tax leg in J210. Align the return and debit note so only one reverses the input.
- `modules/inventory.md` and `modules/trade.md` reuse goods received not billed after billing. Distinguish return clearing shares when integrating J191 and J036.
- `workflows/journals-and-adjustments.md` drops missing amounts. Distinguish an empty input row from an incomplete economic line before posting.

## Verification limits

All 16 page checks passed. The 338 library codes are unique. Arithmetic checks cover 88 explicit baseline cases and 140 equal-pair cases across 228 rule IDs. These do not exercise a posting implementation or every variant. Camofox searches were supplemented with web search and official PDFs. Open questions on the tax engine, external feeds and consolidation pages record remaining notification coverage, local labour rules, connector evidence and group-specific accounting judgements. No site build was run.
