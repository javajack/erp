# E-CTL-ACC · Accounts controller and tax totals

26 December 2026 · Round 1 · Independent static audit

## Results

| Rule verdict | High | Medium | Low | None | Total |
|---|---:|---:|---:|---:|---:|
| faithful | 0 | 0 | 0 | 39 | 39 |
| incomplete | 18 | 11 | 0 | 0 | 29 |
| inaccurate | 1 | 1 | 0 | 0 | 2 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |
| Total | 19 | 12 | 0 | 39 | 70 |

The input contains 70 of 445 rules. It contains no dispositions, so there are zero agreements and zero disagreements. The six function checks identified 101 distinct behaviours, including 17 gaps in the assigned rule sets. These counts describe the sample only.

## Recurring issues

- **The caller changes when money moves.** Order cancellation updates advances only under an unlink setting (133). Refund replacement runs only on the eligible POS return path (343). The browser checks the number of payment rows (390). Two rows with the same mode still take the default branch.
- **Rounding happens at several points.** The net-rate divisor can include rejected units (301). Base tax amounts have their own precision (322). Browser cumulative totals round at each row (380). The configured method determines when the banker algorithm applies (422).
- **A field list can narrow an otherwise sound statement.** The applicability lists omit purchasing documents from schedule setup (146) and restrict all client pricing to the three blanket-rate parents (363). The invoice passes active dimensions through reconciliation to exchange postings (440, 443). The separate advance path also posts to the general ledger (443).
- **Some gaps are local to one record.** The wider package explains conversion precision in 297, rounding dispatch in 420 and ungrouped refund lookup in 418. Link those definitions where the sampled records depend on them. Rule 179 narrows the return query, but 180 needs the same condition for the sign change.

## Scope and method

I read the pinned ERPNext tree at `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35` and the local Frappe dependencies at `1e59ebb8121933131de8bea83d58e8e6c80ac43b` as text. No application code was imported or run. The audit covers the cited behaviour, including material conditions at the stated trigger and the effects of calls that determine its result. It does not establish runtime database behaviour. In particular, the grouped payment deletion predicate in 028 was inspected without generating SQL.

Each rule was assessed individually. The completeness checks use only the rule IDs assigned to each function. A gap means that those records leave a behaviour unspecified, even if another record explains it. Line numbers refer to the indicated file unless a different file is named.

## High-severity findings

### E-CTL-ACC-028 · Delete linked entries · incomplete

`erpnext/controllers/accounts_controller.py` 618–641

Lines 618–641 give the right switch and order, but “finally advance ledger rows” omits a second deletion by against-voucher for configured advance types (595–602, 3624–3625, accounts/utils.py 2808–2818). Lines 625–630 compare the combined against condition to one as the porting note flags.

**Corrected statement**

When Accounts Settings.delete_linked_ledger_entries is enabled, request removal of linked cancelled system-generated exchange journals for sales invoices, purchase invoices, payments and journals (accounts/utils.py 897–945), delete voucher payment rows and matching delinked against rows, then voucher GL and stock rows. Delete advance rows by voucher type and number and, for types registered for receivable or payable advances, also by against type and number. Preserve the grouped payment predicate at 625–630.

### E-CTL-ACC-051 · Fresh advance allocation · incomplete

`erpnext/controllers/accounts_controller.py` 1017–1027 · `erpnext/controllers/accounts_controller.py` 1029–1034

The automatic switch and two payment exclusions at 1017–1034 are correct, but the promised fetch does not happen for returns. The called allocator clears and exits at 1923–1926 and uses only_include_allocated_payments at 1928–1930. The second pass depends on rows, even with zero allocation (1934–1954).

**Corrected statement**

Calculate once unless allocate_advances_automatically is enabled for a non-POS sales invoice or unpaid purchase invoice. In that branch clear advances and calculate, then clear again and stop allocation for returns. Otherwise fetch candidates, excluding unallocated payments when only_include_allocated_payments is enabled, and allocate up to the remaining total after write-off. Recalculate whenever any advance rows were appended.

### E-CTL-ACC-109 · Exchange journal construction · incomplete

`erpnext/controllers/accounts_controller.py` 2203–2222 · `erpnext/controllers/accounts_controller.py` 2290–2309 · `erpnext/accounts/utils.py` 2724–2801

The amounts, rates and currency errors match accounts/utils.py 2744–2801. The rule leaves the two references unidentified and omits their different detail keys and date sources at 2200–2222 and 2290–2309. The payable inversion at 2185–2189 has an exception. See 2277–2283 and 2316–2322 for the payment test and accounts/utils.py 872–894 for cancellation.

**Corrected statement**

For eligible unbooked differences on submitted journals or payments, debit the party for a positive amount and credit otherwise, with an opposite exchange line. Reverse for a payable journal account unless targeting a journal or payment. For payments reverse for a purchase invoice or a journal/payment with a payable account. Reference the target then the source. Use the supplied target index if present and the new journal row name for journals, the payment reference index twice for payments. Use the difference date or source posting date for journals, and the argument date if arguments exist or payment posting date otherwise. A still-empty date defaults to today. Require a company-currency exchange account, use absolute base amounts, zero account amounts, rates zero and one, project, dimensions and supplied or default center on both lines. Save and submit the system multicurrency exchange journal.

### E-CTL-ACC-133 · Store order advances · incomplete

`erpnext/controllers/accounts_controller.py` 2816–2831

Lines 2816–2831 describe storage accurately. The named cancellation trigger is conditional at 2432–2435. The settings field omits the order unlink switch and the update must follow unlinking.

**Corrected statement**

On cancellation of a Sales Order or Purchase Order, only if Accounts Settings.unlink_advance_payment_on_cancelation_of_order is enabled, unlink payment references first. Then round the first aggregate at advance_paid precision or use zero, update populated account currency in memory and storage, persist the amount and refresh advance payment status.

### E-CTL-ACC-146 · Schedule basis · incomplete

`erpnext/controllers/accounts_controller.py` 3094–3122

The statement describes the basis correctly (3094–3121), but applies_to lists only Sales Invoice and Sales Order. Validation also reaches Purchase Invoice, Purchase Order and Quotation (808–838), and new documents initialize schedules on load (163–172).

**Corrected statement**

Apply the schedule basis to both invoice types, both order types and quotations when scheduled, including new-document initialization. Clear the template and exit for opening Yes or POS Sales Invoice. Resolve missing party currency if possible. Prefer bill, posting then transaction date for a missing due date. Prefer rounded totals independently, read order details and Accounts Settings.automatically_fetch_payment_terms for both invoice types and Sales Order, and subtract write-offs only for invoices.

### E-CTL-ACC-301 · Extract exclusive net · incomplete

`erpnext/controllers/taxes_and_totals.py` 453–477

The extraction and cumulative rounding at 453–477 match. The rule leaves the row-rounding setting unnamed and billed quantity undefined. Lines 43 and 309–313 and buying_settings.py 77–116 make these material to the net rate.

**Corrected statement**

Before discount, with quantity and a nonzero inclusive slope or intercept, divide gross less quantity times unit intercept by one plus slope. Round net at net amount precision. With Accounts Settings.round_row_wise_tax off, except alternative quotation rows, allocate each sorted tax map’s rounded cumulative net less prior allocations, rounded again. For the net rate divide net amount by quantity plus rejected units only on stock-updating Purchase Invoices outside same-company internal supply with both Buying Settings.set_valuation_rate_for_rejected_materials and bill_for_rejected_quantity_in_purchase_invoice enabled. Otherwise divide by quantity. Round net rate and discount percentage at their precisions and convert net fields.

### E-CTL-ACC-302 · Inclusive percentage coefficients · incomplete

`erpnext/controllers/taxes_and_totals.py` 482–508 · `erpnext/controllers/taxes_and_totals.py` 519–523

The previous-amount multiplication is explicit but “use both cumulative coefficients” omits the rate multiplier for previous total. Both cumulative values are multiplied at 504–507. The mapped rate is rounded before use at 525–532.

**Corrected statement**

For included applicable percentage rows use the account override rounded at tax rate precision if present, otherwise the row rate. Divide by 100. On net use that slope and zero intercept. For previous amount multiply both referenced coefficients by the fraction. For previous total multiply both cumulative coefficients by it. Index with integer row id less one, negate both for deductions and return zeros for excluded or inapplicable rows.

### E-CTL-ACC-322 · Document tax totals · incomplete

`erpnext/controllers/taxes_and_totals.py` 938–954

Lines 938–954 calculate the stated gross and tax totals. The conversion call at 954 also rounds the product at base_total_taxes_and_charges precision (359–365). The rule specifies only the source rounding.

**Corrected statement**

With taxes use the last cumulative total plus the adjustment as grand total and round grand total less net and adjustment at total charge precision. Without taxes use net and zero charges. Round the charge total at source precision, multiply by the document conversion rate, then round and store at base total charge precision.

### E-CTL-ACC-343 · Excess refund replacement · incomplete

`erpnext/controllers/taxes_and_totals.py` 1390–1428

The payable, positive gap and replacement paths match 1390–1428. The named caller restricts this to nonconsolidated POS Sales Invoice returns, after the internal-invoice exit, and recalculates paid amounts (1259–1268, 1290–1297). Without this guard an ordinary payment shortfall could trigger replacement.

**Corrected statement**

Only for a nonconsolidated POS Sales Invoice return reaching this step, divide advances by the conversion rate if party and invoice currencies differ. Use rounded total or fall back to grand total. Round the result after subtracting advances and write-off, then round its gap from summed payments, both at grand precision. Only a positive gap permits replacement. For a linked return with one nonzero payment set that amount to the full payable. Otherwise replace all rows with one full default profile payment if available. Recompute paid amounts.

### E-CTL-ACC-347 · Gulf tax breakdown · incomplete

`erpnext/controllers/taxes_and_totals.py` 1501–1503 · `erpnext/hooks.py` 720–726 · `erpnext/regional/united_arab_emirates/utils.py` 9–57

The two hooks and calculation are real (hooks.py 720–726, united_arab_emirates/utils.py 9–57). The rule omits the no-tax exit at 1457–1459 and the input grouping at 1522–1549. Valuation-only rows are skipped and repeated descriptions under a code retain the first rate. Adding every detail rate can overstate tax.

**Corrected statement**

For UAE and Saudi tax breakup with tax rows, items and tax_rate metadata, ignore missing links and valuation-only rows. Group by item code or fallback name and tax description, using the first rate per description. For each item sum field-rounded rates and separately rounded percentages of that row’s net. A sales invoice is an export only with a customer address whose country differs from the company’s. Alert for missing address with zero sales taxes. For zero summed rate or an already zero-rated row set the flag from export or Item. Round rate, tax and net plus rounded tax at their respective precisions.

### E-CTL-ACC-363 · Preview promotional price · incomplete

`erpnext/public/js/controllers/taxes_and_totals.js` 16–48

The applies_to list treats the three blanket-eligible parents as the entire pricing scope. Lines 16–33 restrict only the blanket substitution. Other transactions also reach margin and discount processing, including from transaction.js 991–1036.

**Corrected statement**

On client repricing start from numeric list price for all applicable item rows. Only Sales Order, Quotation and Purchase Order may substitute a truthy blanket rate times the conversion factor, defaulting the factor to one. Apply percentage margin or add numeric margin, round at rate-with-margin precision, replace the fixed discount for a truthy percentage at discount precision, subtract any discount and write the rounded rate through the model.

### E-CTL-ACC-380 · Preview charge rounding · incomplete

`erpnext/public/js/controllers/taxes_and_totals.js` 637–677 · `erpnext/public/js/controllers/taxes_and_totals.js` 789–808

Lines 637–677 and 789–808 support the pass sequence and integer rounding. “Build cumulative totals” omits that both passes use discounted tax, omit valuation-only amounts, reverse deductions and round each running total at that row’s total precision (679–693). Both transaction taxes use tax_amount precision at 795–800.

**Corrected statement**

For a Grand Total discount amount, percentage or applied flag, build cumulative totals, first rounding applied discounted taxes at the first tax precision. In every build start with net, add discounted charges with valuation-only amounts zeroed and deductions negated, and round each running total at its row’s total precision. Save the last pre-distribution total or round the saved total less discount and last total at grand precision. For every row round listed account taxes to integers, round both tax values at tax_amount precision and net at its own precision, convert, round listed base taxes to integers, then rebuild and convert the cumulative total.

### E-CTL-ACC-390 · Preview refund selection · inaccurate

`erpnext/public/js/controllers/taxes_and_totals.js` 1246–1310

Lines 1279–1298 test the length of the returned payment row list. sales_and_purchase_return.py 1896–1909 returns all rows without filtering zeros or deduplicating modes. Two rows sharing a mode do not qualify. The lookup can refuse access. The client calls this for POS returns at 63–69.

**Corrected statement**

On returns marked POS for Sales Invoice or POS Invoice, divide advances by the conversion rate when party and invoice currencies differ. Subtract invoice-currency advances and write-off from rounded or grand total at grand precision. Keep matching rounded payment sums. Otherwise for a linked return fetch authorized original payment rows, rejecting invalid parent types or denied access. Only if exactly one row is returned assign the full payable to each matching mode and zero the rest. In all other cases pay each default row in full and zero the others. Refresh after changes.

### E-CTL-ACC-395 · Fiscal year precedence · incomplete

`erpnext/controllers/accounts_controller.py` 1050–1073 · `erpnext/accounts/utils.py` 99–144 · `erpnext/accounts/utils.py` 147–170 · `erpnext/accounts/utils.py` 191–195

The year selection and replacement are correct in accounts/utils.py 109–143, 147–170 and 191–195. The rule omits which date to test and when to skip validation at 1050–1073. A blank posting field does not fall back to transaction date.

**Corrected statement**

Choose posting_date when its field exists, otherwise transaction_date if supported. Skip if the chosen field or value is missing. Use cached enabled years, company-specific before unrestricted when a company is provided, latest starts first within priority. Take the first inclusive match and reject a miss with label, date and available company. Replace a mismatched fiscal_year only if the field exists.

### E-CTL-ACC-402 · Shipping tax upsert · incomplete

`erpnext/controllers/accounts_controller.py` 1885–1889 · `erpnext/accounts/doctype/shipping_rule/shipping_rule.py` 155–191

shipping_rule.py 155–191 supports the matching, errors and last-row replacement. The cited controller at 1885–1889 also requires a selected rule and recalculates taxes and totals after application. Omitting that call leaves the payable stale.

**Corrected statement**

For a selected shipping rule apply its calculated charge to compatible sales or purchase tax metadata, rejecting a direction mismatch. Match Actual, account, tax type and center, accepting empty, null or company default when unconfigured. Buying requires Add and Valuation and Total for stock or assets, Total otherwise. Replace the last match or append a labelled charge. Recalculate taxes and totals after application.

### E-CTL-ACC-404 · Resolve deferred return rows · incomplete

`erpnext/controllers/accounts_controller.py` 2538–2541 · `erpnext/accounts/doctype/sales_invoice/sales_invoice.py` 2200–2212 · `erpnext/accounts/doctype/sales_invoice/sales_invoice.py` 2259–2302

sales_invoice.py 2201–2204 returns ordinary income when deferral is off and the deferred account immediately on enabled nonreturns. The rule covers only the return branch at 2205–2212 and 2259–2302. The discount offset at 2538–2541 has a separate test.

**Corrected statement**

For item income use ordinary income without deferral and deferred revenue on enabled nonreturns. For enabled returns require both original links and membership by return row name. Use a supplied set even if empty. Otherwise lock the original when candidates exist, keep current uncancelled detail/account matches and add remaining rows with enabled same-account originals and zero recognition in both currencies. Use ordinary income for other returns. Test historical discount reversal separately.

### E-CTL-ACC-422 · Banker rounding · incomplete

`erpnext/controllers/taxes_and_totals.py` 359–365 · `frappe/utils/data.py` 1316–1337

The arithmetic matches Frappe data.py 1316–1337. The conversion at 359–365 uses two precision-aware conversions. Data.py 1154–1160 and 1242–1259 select this algorithm only for nonlegacy Banker’s Rounding. The rule omits System Settings.rounding_method and its legacy default.

**Corrected statement**

Round the source before multiplying and the base result afterwards. Use this algorithm only for Banker’s Rounding selected by the system setting. The fallback is legacy banker rounding. Commercial uses a separate algorithm and unknown methods raise an error. For banker rounding return zero for zero, scale absolute value by ten to the precision and round to twelve places. Return zero if it vanishes. With epsilon equal to two raised to log base two of scaled magnitude minus 52, choose the even neighbor when epsilon is below half and distance from half is below epsilon. Otherwise round to nearest with even ties, then unscale and restore sign.

### E-CTL-ACC-440 · Split journal advance · incomplete

`erpnext/controllers/accounts_controller.py` 2381–2390 · `erpnext/accounts/utils.py` 537–543 · `erpnext/accounts/utils.py` 665–739

The split arithmetic and save sequence at accounts/utils.py 665–739 and 537–543 are correct. The cited invoice controller at 2381–2390 copies populated active dimensions onto each reconciliation argument. The exchange booking receives these values through accounts/utils.py 500–508 and 535–543. Omitting them can post the right amount to the wrong dimension.

**Corrected statement**

For a nonempty set of positive invoice allocations, pass the active dimensions and copy populated invoice dimension values onto every entry. On a journal split switch to a populated opposite side and negate both amounts. For partial use, round allocation times exchange rate at the company side’s precision and leave the original with the account remainder and rounded original base less that rounded allocation. For full use replace the row in place at its original base. Copy the fields to a submitted row, set both allocated amounts and zero opposite sides. Link the invoice and carry previous advance identifiers for registered advance types. Bypass update checks and permissions, suppress automatic reposting, save, and request exchange booking with the new row name and dimensions.

### E-CTL-ACC-443 · Repost reconciled balances · incomplete

`erpnext/controllers/accounts_controller.py` 2381–2390 · `erpnext/accounts/utils.py` 793–829 · `erpnext/accounts/utils.py` 557–582

The invoice path forwards populated active dimensions (2381–2390, accounts/utils.py 500–508, 535–551). accounts/utils.py 797–810 passes an exchange rate override only for a Journal Entry target with a supplied rate. The separate branch at 559–561 posts general ledger entries, missing from ledger_effects. payment_entry.py 1672–1700 limits those postings to four reference types. The balance check can also round or throw (general_ledger.py 510–540).

**Corrected statement**

Prepare payment references with update checks bypassed, clear unused rows and fill missing data. Unless skipped, request a target-only refresh, supplying the journal rate when present. Existing submitted gain/loss rows can skip the actual field updates (payment_entry.py 700–718). Set amounts, request exchange booking with date, account, index and populated active dimensions copied from the invoice, suppress repost and save the group ignoring permissions. For separately booked payment advances post advance GL for matching new sales invoice, purchase invoice, journal or payment references. For sales credit the reference account, for purchases debit it, and offset the payment party account at the reconciliation date (payment_entry.py 1702–1793). Otherwise delete payment and advance ledger rows, rebuild the GL map, apply balance checks and eligible rounding, reject excessive imbalance except for exchange journals, and recreate payment ledger entries as advance adjustments without refreshing outstanding. Refresh each linked balance and schedule, then reset party validation.

## Function coverage

| Function | Found | Covered | Missing |
|---|---:|---:|---:|
| `adjust_rounding_in_item_wise_tax_details` | 17 | 14 | 3 |
| `set_discount_amount_after_mapping` | 26 | 24 | 2 |
| `adjust_grand_total_for_inclusive_tax` | 16 | 12 | 4 |
| `validate_payment_schedule_amount` | 9 | 8 | 1 |
| `calculate_totals` | 20 | 17 | 3 |
| `get_advance_payment_entries` | 13 | 9 | 4 |
| **Total** | **101** | **84** | **17** |

Each numbered item is one check, calculation, default or state change. **Missing** marks a gap in the listed rules. A call counts at the point where it affects the function. Details from helpers explain that effect.

### `calculate_taxes_and_totals.adjust_rounding_in_item_wise_tax_details`

`erpnext/controllers/taxes_and_totals.py` 678–730 · E-CTL-ACC-312

1. 679–680 Skip documents without item-wise tax detail metadata (1575–1580).
2. 682–683 Exit for absent or empty temporary details.
3. **Missing** · 687–689 Reset each tax’s accumulated breakup amount to zero on every eligible pass.
4. **Missing** · 688–690 Clear each tax’s last detail index before scanning, including taxes that receive no new detail.
5. 692–695 Ignore details without a tax link.
6. 694–695 Ignore Actual details with zero rate.
7. **Missing** · 697 Treat a falsy detail amount as zero when accumulating.
8. 697 Add included amounts separately for each linked tax.
9. 698 Remember the last included position per tax.
10. 701–704 Skip taxes without a qualifying position, retaining position zero as valid.
11. 706–707 Take the discounted base tax as expected amount, negated only for Deduct.
12. 708–709 Round expected less accumulated detail to five decimals.
13. 713 Allow an absolute difference up to one at zero tax amount precision or up to 0.5 otherwise, inclusive.
14. 714–715 Apply the difference to the last detail and round its new amount to five decimals.
15. 717–718 Collect each larger difference with the tax index.
16. 720–721 Bypass refusal for ignore_validate after making allowed adjustments.
17. 723–730 Throw one combined mismatch error only when rows were collected.

### `AccountsController.set_discount_amount_after_mapping`

`erpnext/controllers/accounts_controller.py` 3753–3855 · E-CTL-ACC-178, E-CTL-ACC-179, E-CTL-ACC-180

1. 3759–3760 Require source and target on the same sales or purchase side.
2. 3762–3764 Require discount amount metadata on both documents.
3. 3766–3768 Require a truthy source header amount.
4. 3770–3773 Give a source with mapped discounts precedence over percentage and type checks.
5. **Missing** · 3771 Clear only the target header discount and only if the target has no remaining mapped item discount (3633–3646).
6. 3772–3773 Recalculate and exit the mapped-source path even when the header was retained.
7. 3775–3777 Skip a remaining source with an additional percentage.
8. **Missing** · 3779–3781 Resolve the child table from the target’s items metadata for link discovery and parent filtering.
9. 3783–3784 Treat only a marked return of the same document type as a return for this entire calculation.
10. 3786–3789 Skip same-type nonreturns.
11. 3791–3795 Limit target headers to submitted documents.
12. 3794–3795 Sum only nonzero target header discounts.
13. 3798–3801 For same-type returns require return status and a return link to this source.
14. 3804–3814 Otherwise select the first noncustom child Link to the source type.
15. 3816–3817 Exit when no such link exists.
16. 3819–3824 Select distinct parents whose child link points to the source name.
17. 3825–3833 Exclude the whole linked parent if any of its children has a nonzero mapping.
18. 3835–3837 Stop on an empty result set.
19. 3839 Convert the first aggregate to a number, including null to zero.
20. 3840–3841 Add prior item consumption via the selected link only outside the same-type return branch.
21. 3842–3843 Leave the target untouched for zero combined use.
22. 3845–3847 Reverse the prior amount for the return branch.
23. 3849 Subtract adjusted use from the source and floor at zero.
24. 3850–3851 Negate only a nonzero return remainder.
25. 3853 Round to target discount precision and assign even a zero remainder.
26. 3855 Recalculate taxes and totals after assignment.

### `calculate_taxes_and_totals.adjust_grand_total_for_inclusive_tax`

`erpnext/controllers/taxes_and_totals.py` 906–936 · E-CTL-ACC-321

1. 908 Leave existing adjustment state untouched without any taxes.
2. 908 Require at least one included tax.
3. **Missing** · 908, 913 Test inclusion numerically for entry but use raw field truthiness to select excluded rows. A text zero fails the latter selection.
4. 909 Use the final tax row as the cumulative reference.
5. **Missing** · 910–913 Use the discounted tax amount for each excluded row. The helper at 732–744 zeros valuation-only tax and negates deductions only with a category on Purchase Order, Purchase Invoice, Purchase Receipt or Supplier Quotation.
6. 910–917 Add the signed excluded sum to gross.
7. **Missing** · 917 Round the final cumulative amount at that last tax row’s total precision before subtraction.
8. 916–918 Subtract the rounded final cumulative amount.
9. 919 Subtract the sum of mapped inclusive discounts over working items.
10. **Missing** · 919 Numerically coerce each mapped amount, treating absent values as zero.
11. 923–924 Subtract a nonzero document discount only after its application.
12. 926 Round the difference at document adjustment precision.
13. 928 Derive the tolerance from five divided by ten to the final tax amount precision.
14. 928–929 Store a nonzero difference up to and including the tolerance in magnitude.
15. 930–931 Reset the difference to zero otherwise.
16. 935–936 Before discount, increment an existing distribution total by the retained difference, even if its previous value was zero.

### `AccountsController.validate_payment_schedule_amount`

`erpnext/controllers/accounts_controller.py` 3351–3378 · E-CTL-ACC-157

1. 3352–3353 Skip POS Sales Invoices.
2. 3352–3353 Skip documents marked opening Yes.
3. 3355 Skip an empty schedule.
4. 3356–3359 Start the transaction sum at zero and add each payment rounded to its row precision.
5. 3357–3360 Independently total base payments from zero after rounding each at its base field precision.
6. **Missing** · 3362 Obtain expected totals from the schedule helper. It resolves missing party currency, independently prefers rounded totals, subtracts invoice write-offs and deducts advances on the party side, recomputing the opposite side at its own grand precision (3380–3407).
7. 3365–3369 Round both transaction operands at grand total precision and test absolute difference strictly above 0.1.
8. 3370–3374 Test the base operands analogously at base grand precision if the first comparison passes.
9. 3375–3378 Reject either failure with a single schedule versus grand or rounded total error.

### `calculate_taxes_and_totals.calculate_totals`

`erpnext/controllers/taxes_and_totals.py` 938–989 · E-CTL-ACC-322, E-CTL-ACC-323, E-CTL-ACC-324

1. 939–942 For taxed transactions add the stored difference to the numeric last cumulative total.
2. 943–944 Without taxes take numeric net as grand total.
3. 946–950 Round grand less net less the adjustment at total charges precision.
4. 951–952 Explicitly zero charges without taxes.
5. 954 Convert charges to base even when zero.
6. **Missing** · 954 The conversion rounds again at base total charges precision after multiplication (359–365).
7. 956–962 Route Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice to the sales calculation.
8. 963–967 For nonzero rounded charges on that path convert the grand total at base grand precision.
9. 965–967 Otherwise use base net even when gross tax rows exist.
10. **Missing** · 968–969 On the other path reset both added and deducted totals to zero before iterating, including when no taxes qualify.
11. 970–971 Include only Total and Valuation and Total rows.
12. 972–973 Accumulate discounted Add charges.
13. 974–975 Accumulate all other qualifying directions as discounted deductions.
14. 977 Round each bucket independently before testing it.
15. 979–982 Convert grand total if either rounded bucket is nonzero, even if they cancel.
16. 981–983 Use base net if both buckets are zero.
17. 985 Convert both tax buckets to base.
18. **Missing** · 985 Round each converted bucket at its own destination precision after source rounding and multiplication (359–365).
19. 987 Round transaction and base grand totals at their own field precisions.
20. 989 Invoke rounded-total calculation after both grand totals are rounded.

### `get_advance_payment_entries`

`erpnext/controllers/accounts_controller.py` 4183–4237 · E-CTL-ACC-199, E-CTL-ACC-200

1. **Missing** · 4188–4195, 4237 Default to no order list and no all-orders request. Return an empty list if both selection paths are inactive.
2. **Missing** · 4189–4193, 4199–4206, 4224–4231 Both independent selections receive the same party, type and accounts, optional default advance account, limit and filter conditions. The optional account, limit and conditions default to absent.
3. 4198 Run the allocated branch for a nonempty order list or an all-orders request.
4. 4207–4209 Inner join references by payment name and reference parent.
5. 4210–4215 Expose the allocation as amount, reference row name, linked order and separate-account flag with the common payment fields.
6. 4217 Require the requested reference document type.
7. **Missing** · 4218–4219 Restrict names only for a nonempty list, even in all-orders mode. An empty list with all-orders enabled leaves names unrestricted.
8. **Missing** · 4221–4222 Append every matching reference as a separate dictionary without a positivity filter on its allocation or deduplication by payment.
9. 4190, 4223 Include unallocated payments by default and allow disabling that selection.
10. 4224–4231 Build a fresh common query with its own limit independent of allocated rows.
11. 4232 Select the unallocated balance as amount.
12. 4233 Require that balance to be strictly positive.
13. 4235–4237 Append the unallocated results after the allocated results and return the combined list.
