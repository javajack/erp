# Specification audit, sample B

Audited 2026-12-26. 60 items. Every cited rule record was opened for every item (none cites more than 15). Gap rows were also checked against the named specification page, with keyword searches of neighbouring pages. Source code and the web were not used.

## Counts by verdict

| Family | Items | Faithful | Minor | Wrong | Unsupported |
|---|---|---|---|---|---|
| inventory-core | 12 | 11 | 1 | 0 | 0 |
| hr | 12 | 11 | 1 | 0 | 0 |
| payroll | 12 | 11 | 1 | 0 | 0 |
| finance-gap-ledger | 12 | 7 | 5 | 0 | 0 |
| finance-gap-documents | 12 | 4 | 7 | 1 | 0 |
| Total | 60 | 44 | 15 | 1 | 0 |

## Non-faithful items

### INV-R-806 (inventory-core-14.md): minor

- "(after confirmation)" (E-STK-ITEM-020): Runs on_trash and removes the fields, bypassing permissions and trash hooks; no confirmation step is stated.

### HR-R-313 (hr-4.md): minor

- "one submitted per interview" (H-RECRUIT-PERF-378): One submitted feedback per interviewer and interview; other listed interviewers may each submit.
- "and only as themselves" (H-RECRUIT-PERF-373): The signed-in-user check is on the submit-from-interview call only; the cited Interview Feedback validation (376-378) checks only that the interviewer is listed.

### PAY-R-241 (payroll-3.md): minor

- "A preview for a cancelled slip with the same dates" (H-PAY-SLIP-090): Cancelled slips are never previewed (H-PAY-SLIP-085). The mismatch comes from a submitted correction tied to a cancelled slip with the same dates, which the verification sum counts and the preview sum does not.
- "with the same exclusions" (H-PAY-SLIP-091): Repriced earnings skip only additional-pay rows; variable tax rows are skipped in deductions only (history, H-PAY-SLIP-086, skips them in both).

### GL-A-003 (finance-gap-ledger.md): minor

- "Refuse profit and loss accounts on opening journals" (E-ACC-GL-018): The code statement is supported (rows marked opening, outside repost and period closing). The proposed decision conflicts with a neighbouring page not weighed by the row: platform/migration-and-onboarding has a mid-year switch importing an opening trial balance that ties out every account, which would include income and expense balances (J162 imports all debit and credit balances).

### GL-B-012 (finance-gap-ledger.md): minor

- "Specification says "States live outside the ledger"" (E-ACC-GL-322): core/ledger-kernel uses that heading for drafts, approvals, provisional and scenario ledgers, and core/documents statutory sub-states have no payment status. Neither page says anything about deriving invoice status, so this is silence, not a different statement.
- "A settled invoice status is chosen by precedence" (E-ACC-GL-322): The precedence applies to a submitted invoice (not a settled one) and ends with a Submitted fallback that the list leaves out.

### GL-A-082 (finance-gap-ledger.md): minor

- "computed per reference at its stored rate" (E-ACC-GL-357): The cited rules book a supplied difference per reference; none states how it is computed from a stored rate. Also J113 and J114 already give the loss and gain direction for some AR/AP cases, so the page is only partly silent on sign.

### GL-C-053 (finance-gap-ledger.md): minor

- "a missing or zero final rate blocks posting" (E-ACC-GL-308): This path is only the reporting-currency rate on ledger rows of a company with a reporting currency, not the transaction exchange rate. The row does not say so, and the page computes group reporting currency at consolidation.

### GL-A-099 (finance-gap-ledger.md): minor

- "one date format and one amount style for the whole statement" (E-ACC-BANK-309): One per statement, but for PDF one per table.

### GD-C-032 (finance-gap-documents.md): minor

- "loose or silent: require a session id and reject a second post" (E-ACC-SINV-026): The code description is supported. But core/external-subledgers already requires every feed message to carry source system, source key and version with no duplication on resend (EXT-01), and the daily sales header carries shift. The row looked only at the scope page.

### GD-A-057 (finance-gap-documents.md): minor

- "creates missing parties" (E-ACC-PINV-JE-037): Only when create_missing_party is enabled; otherwise a missing or unknown party ID is refused.
- "all-or-nothing per batch with a control total (as missing)" (E-ACC-PINV-JE-792): Not contradicted by the rule. platform/migration-and-onboarding (declared not compared) already has dry run, one commit job and a tie-out of open items to the control account.

### GD-A-048 (finance-gap-documents.md): minor

- "Selects per-item tax category ... keeps a still-valid manual choice" (E-ACC-PRICE-TAX-451): What is selected, kept or replaced is the Item Tax Template; tax category is a filter on the candidate rows.

### GD-A-020 (finance-gap-documents.md): minor

- "Checks requests for money" (E-ACC-PAY-252): These are Payment Entry allocation checks; only one of them (E-ACC-PAY-253) concerns a payment request.
- "cumulative allocation per voucher and per instalment may not exceed outstanding" (E-ACC-PAY-259): Cumulative voucher and term checks apply to Customer and Supplier only (term only with term allocation enabled); other party types are compared row by row without summing (E-ACC-PAY-252).

### GD-C-029 (finance-gap-documents.md): minor

- "Converts discounting journals without currency conversion" (E-ACC-PINV-JE-085): The disbursement journal builder applies no conversion (it does not convert). The double conversion is in the discounting ledger entries (E-ACC-PINV-JE-773).
- "applies to foreign receivable discounting" (E-ACC-PINV-JE-773): A receivable or receivable-credit account not in company currency is refused; the double conversion hits a foreign-currency invoice on a company-currency receivable.

### GD-A-013 (finance-gap-documents.md): wrong

- "Sales, Sector variations (no time-billing row)" (E-ACC-SINV-764): The rules support the code description. The page claim is false: workflows/sales-and-receivables, Sector variations, has "Services and consulting | Time and expense billing, retainers, milestone invoices..."; the agents table also lists creating an invoice from a timesheet. What is missing is only the once-only link and unbilled-time handling.

### GD-A-059 (finance-gap-documents.md): minor

- "with overlap splitting and cancellation" (E-ACC-PINV-JE-021): No cited rule covers cancelling a share transfer; buyback and transfer submission are in E-ACC-PINV-JE-018, which is not cited.

### GD-C-007 (finance-gap-documents.md): minor

- "Sales, Getting paid (short payment within tolerance)" (E-ACC-PINV-JE-205): The cited checks are a rounding slack on a paid purchase invoice (1/10^(precision+1)), a write-off ceiling on purchase invoices and a 0.009 reconciliation slack. They are not a short-payment tolerance on sales receipts.
- "rejects an excess of payment plus write-off over the total" (E-ACC-PINV-JE-205): Applies only when the purchase invoice is marked paid.

## Omitted refusals and boundaries (requirements)

These do not change the verdict.

- INV-R-666: Without voucher_detail_no the lookup returns an empty map. (E-STK-SERIAL-143)
- INV-R-623: A requested quantity of zero (or one truncating to zero) does not limit the serial query on the filtered path. (E-STK-SERIAL-110)
- INV-R-303: On ledger replay this runs only on an uncached Stock Entry amount refresh (dynamic pricing, or after a forward issue with no dependent detail). (E-STK-LEDGER-474)
- INV-R-057: Standard Cost with no effective rate multiplies as zero, so the value is zero. (E-STK-LEDGER-007)
- HR-R-201: Submission is refused when the account is blank and the advance is not in company currency, or there is no company default. (H-CLAIMS-LIFECYCLE-036)
- HR-R-320: The plan must also match designation and company, and only offers dated inside the plan period are counted. (H-RECRUIT-PERF-403)
- HR-R-302: completed_on is mandatory when status is Filled. (H-RECRUIT-PERF-120)
- HR-R-302: Positions and expected pay may not be negative. (H-RECRUIT-PERF-119)
- HR-R-021: A missing leave policy (policy mode) or leave type (direct mode) is refused. (H-LEAVE-186)
- HR-R-313: A feedback average divides by all skill rows, including unrated ones. (H-RECRUIT-PERF-379)
- PAY-R-117: None of these counts or deductions run in preview mode. (H-PAY-SLIP-237)
- PAY-R-146: A negative net pay is refused before any repayment is created; repayments are created only when Lending is installed. (H-PAY-SLIP-271)
- PAY-R-146: Loan ledger lines post only with loan accounting enabled and a positive rounded principal or interest. (H-PAY-SLIP-366)
- PAY-R-241: Validation is refused when no submitted slip is found, including a blank employee or arrear start date. (H-PAY-SLIP-085)
- PAY-R-241: Validation is refused when no component has a positive difference. (H-PAY-SLIP-092)
- PAY-R-241: Slips with no usable arrear components (all three history maps empty) are refused. (H-PAY-SLIP-089)
- PAY-R-131: A row without a carried precision is not rounded. (H-PAY-SLIP-281)
- PAY-R-016: On the bulk and standalone paths, no explicit and no default payable account is refused. (H-PAY-SLIP-155)
- PAY-R-016: Edits after submission recheck cost centres. (H-PAY-SLIP-174)
- PAY-R-330: An empty or unrecognised payroll frequency stops the rent calculation with an error. (H-REST-016)
- PAY-R-330: The slip preview is refused when the caller lacks Employee read permission. (H-REST-015)

## Limits

- Verdicts rest on the cited rule records as written; the records were not checked against source code.
- Claims that the specification is silent were checked on the named page and by keyword search elsewhere, not by reading every page.
- GD-C-023 (rated faithful): adaptability/change-playbooks already says tax credit notes use the rate of the original supply. That page was outside the set the row compares, so part of its proposed requirement is already covered.
