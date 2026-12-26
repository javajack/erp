# E-CTL-ACC · Accounts controller and tax totals

Independent audit, round 2 · 26 December 2026

Of 20 sampled rules, 5 have high-severity omissions. The most direct balance risks are leaving a paid invoice outstanding (047) and suppressing a balance for an internal party representing another company (336).

## Verdicts and severity

| Rule verdict | High | Medium | Low | None | Total |
|---|---:|---:|---:|---:|---:|
| faithful | 0 | 0 | 0 | 7 | 7 |
| incomplete | 5 | 5 | 0 | 0 | 10 |
| inaccurate | 0 | 3 | 0 | 0 | 3 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |
| Total | 5 | 8 | 0 | 7 | 20 |

The sample contained no dispositions (0 agree, 0 disagree). All three listed functions were reviewed.

## High-severity findings

### E-CTL-ACC-047 · Paid invoice amount

**incomplete · high**

accounts_controller.py 390–391 and 952–976 support the trigger, account error, strict return comparison and base formula. The default at 968–969 also changes outstanding_amount. Lines 978–995 pay the full balance in invoice currency, round it, then subtract its party-currency equivalent. Omitting that write can leave a paid invoice showing its original debt.

**Corrected statement**

During Purchase Invoice validation, do nothing if neither is_pos nor is_paid exists. If neither flag is truthy, zero paid_amount and base_paid_amount. Otherwise require a cash or bank account. For a return whose grand total exceeds payment, use the grand total rounded to payment precision. Otherwise, for zero payment and nonzero outstanding, use the full outstanding, dividing by the conversion rate first if party and invoice currencies differ. Round to payment precision. In that default branch subtract the rounded payment from outstanding, first converting it back at base payment precision when currencies differ. Round the remainder at outstanding precision. On the paid path, including when the existing payment is retained, multiply the resulting payment by the conversion rate and round to base payment precision.

### E-CTL-ACC-303 · Inclusive fixed coefficients

**incomplete · high**

taxes_and_totals.py 487–495, 509–532 and get_item_details.py 50 support the coefficients and exclusion marker. “Resolved taxable base” leaves out the charge-type hook and the net-amount fallback at 802–829. The additional citation at 755–764 concerns a separate calculation. It returns two zeros for exclusion and takes item net as the basis for applicable Actual charges.

**Corrected statement**

Start with zero coefficients. For included rows use an account override even when zero, preserving N/A and otherwise rounding the override at tax rate precision. Fall back to the row rate. N/A leaves both coefficients zero. For quantity charges the intercept is the rate. For custom charges look up erpnext_taxable_base_resolvers by charge type. For a list or tuple select the last handler. Call the selected handler with calculator, item and tax. Convert its result to a number. Without a handler use numeric item net. Multiply this basis by the rate percentage and divide by numeric quantity or one. Both fixed cases have zero slope. Rows excluded from the print rate retain zero coefficients. Negate both coefficients for Deduct. Separately, item tax calculation returns zero net and tax for N/A and uses item net for applicable Actual charges.

### E-CTL-ACC-292 · Item preparation

**incomplete · high**

taxes_and_totals.py 275–290 supports both skips, the four exclusions, reset and pricing order. “Round each document row” omits the numeric field types, precision source and System Settings rounding_method used by frappe/model/document.py 2056–2080. Those choices affect the values entering pricing at taxes_and_totals.py 212–263.

**Corrected statement**

Skip preparation when the consolidated flag is set or the discount pass has already applied the amount. For every document item, including alternative quotation rows, round Currency, Float and Percent fields at their field precision for that child table using the system rounding method. Exclude valuation_rate, incoming_rate, sales_incoming_rate and conversion_factor. Zero the mapped inclusive discount accumulator, run item pricing and copy rate to net rate.

### E-CTL-ACC-336 · Suppress outstanding

**incomplete · high**

taxes_and_totals.py 1238–1268 supports the payment-first order and independent return branch. The internal invoice branch delegates to accounts_controller.py 3435–3450. An internal party can represent another company (sales_invoice.py 2973–2982). Omitting represented-company equality could zero a real intercompany receivable or payable.

**Corrected statement**

Recalculate paid amounts first only for Sales Invoice. Zero outstanding and return for a Sales Invoice with an internal customer or a Purchase Invoice with an internal supplier, in either case only if the represented company equals the invoice company. Independently, zero outstanding and return for a return with return_against populated, update_outstanding_for_self off and is_pos falsy. Otherwise continue the balance calculation.

### E-CTL-ACC-457 · Clear both tax buckets

**incomplete · high**

taxes_and_totals.py 956–967 also determines base grand total for the five listed types. Lines 969–975 do more than clear buckets. They sum discounted tax amounts, treating every direction other than Add as a deduction. Line 977 rounds each result. An implementation that only resets the fields loses qualifying charges.

**Corrected statement**

For Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice, use grand total times conversion rate rounded at base grand total precision when total taxes and charges is nonzero, otherwise use base net total. For other types clear both charge buckets. For each Total or Valuation and Total row add its numeric post-discount tax amount to additions when the direction is Add and to deductions otherwise. Preserve the amount’s sign. Both buckets remain zero if no row qualifies. Round each bucket at its own precision after the scan.

## Patterns

- **Order checks inherit too broad a document list.** Both 228 and 241 include Quotation and Supplier Quotation. The caller restricts the cross-order deletion check to orders, and the quantity check has its own order-only lookup. Rule 238 correctly covers all four types for a different check.
- **The word “internal” hides a company comparison.** Both 056 and 336 rely on the same transfer predicate. The company represented by the flagged customer or supplier must match the document company. The consequence ranges from an unnecessary source-link error to an incorrectly cleared balance.
- **Some rules name a calculation but leave its inputs or writes implicit.** The payment default changes outstanding (047), row rounding depends on metadata and system settings (292), and the custom tax base depends on a resolver with a fallback (303).
- **Some citations cover more than the rule.** Rule 457 describes initialization while its range includes accumulation and a sales-side total. Rule 117 includes the unlink operation and its notification. Other package rules cover parts of these gaps, including 048 for payment defaulting, 116 for unlinking, 160 for internal transfers and 323–324 for totals. Each sampled verdict concerns the supplied record on its own.

## Function completeness

Each numbered entry in the JSONL function note identifies a check, calculation, setting, default or write. A gap means the assigned rules leave the behavior implicit or omit it. The count includes field assignments and numeric conversions. It does not measure the severity of those gaps.

| AccountsController method | Assigned rules | Behaviours | Missing |
|---|---|---:|---:|
| before_print | 044, 046, 145 | 13 | 1 |
| create_advance_and_reconcile | 162, 163 | 37 | 7 |
| _set_advances | 051, 095 | 23 | 6 |

### AccountsController.before_print

- 912–913 — Forward the supplied print settings to both helpers. The item helper uses compact_item_print to choose description formatting and column filtering (print_settings.py 23–29). Rule 044 only mentions applying templates.

### AccountsController.create_advance_and_reconcile

- 3472 — Identify the invoice party and its role as the secondary party. Rule 163 requires a linked secondary party but does not specify that the invoice supplies that identity (2972–2993).
- 3473 — Read the primary role and identity from the supplied Party Link. Rules 162 and 163 identify the sides but omit the source of the primary identity.
- 3487 — Set the voucher type explicitly to Journal Entry. Creating a journal alone does not specify this header field.
- 3490 — Set an adjustment remark identifying the invoice type and name.
- 3496–3498 — Populate the reconciliation row with the secondary account, party type and party. Neither rule explicitly assigns the party fields to this row.
- 3503–3505 — Populate the other row with the primary account, party type and party. Neither rule explicitly assigns the party fields to this row.
- 3562 — Write the currency comparison result to the journal’s multi_currency flag on both paths. Rule 163 describes the rate branch only.

### AccountsController._set_advances

- 1929 — Convert only_include_allocated_payments to an integer before negating it. A text zero or unconvertible value enables the unallocated search (frappe/utils/data.py 1166–1192).
- 1936 — Convert each allocation to a floating-point number for the running sum without applying field precision, while retaining the minimum itself on the row at 1945.
- 1939 — Supply the parent document type with the Advance suffix as the proposed child type. Frappe ultimately uses the advances table metadata when appending this dictionary (frappe/model/document.py 2504, 2561–2574).
- 1944 — Convert the full advance amount numerically without field rounding (frappe/utils/data.py 1148–1163).
- 1946 — Convert the exchange rate numerically without field rounding, giving zero for missing or unconvertible input (frappe/utils/data.py 1148–1163).
- 1949–1952 — Omit the account field entirely if neither source account is populated. Journal candidates at 4135–4143 supply neither.

## Evidence and scope

Static review of ERPNext commit `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35` and local Frappe commit `1e59ebb8121933131de8bea83d58e8e6c80ac43b`. The latter supplies the rounding citations for 421 and framework behavior used by the controllers. No application code was imported or run. No web sources were used.

Line numbers refer to the files named in each finding. Function inventories use erpnext/controllers/accounts_controller.py unless another file is named. Rules were checked against all their cited ranges and the callers and helpers needed to interpret them. A named delegation can describe a call accurately without restating the entire delegated procedure. Conditions that determine eligibility, numeric results and changes to other balances are material. Function coverage uses only the rule IDs assigned in the sample.
