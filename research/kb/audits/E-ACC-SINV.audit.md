# E-ACC-SINV · Sales invoice and point of sale

26 December 2026 · ERPNext `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`

Static review of 70 rules, one disposition and six functions. I read the 153 citations (141 distinct ranges) and followed relevant callers and helpers. I did not run or import ERPNext or use external sources. Line numbers refer to the pinned tree.

## Results

| Rule verdict | High | Medium | Low | None | Total |
|---|---:|---:|---:|---:|---:|
| faithful | 0 | 0 | 0 | 38 | 38 |
| incomplete | 8 | 15 | 3 | 0 | 26 |
| inaccurate | 5 | 1 | 0 | 0 | 6 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |
| Total | 13 | 16 | 3 | 38 | 70 |

Disposition review found **1 agree** and **0 disagree**. The invoice portal wrapper delegates data retrieval and changes presentation only.

### Function coverage

Each count groups a check and its immediate outcome together. The JSONL lists the covered behaviours and the omissions for each function. Coverage is relative to the assigned rule IDs. A finding can be documented elsewhere in the package.

| Function | Compared rules | Found | Missing |
|---|---|---:|---:|
| `get_past_order_list` | 166 | 12 | 2 |
| `make_merge_log` | 146 | 11 | 1 |
| `check_if_return_invoice_linked_with_payment_entry` | 365 | 8 | 1 |
| `create_dunning.postprocess_dunning` | 362, 363, 364 | 14 | 0 |
| `make_inter_company_transaction.update_details` | 339, 340, 341 | 23 | 2 |
| `cancel_merge_logs` | 084, 085 | 18 | 3 |
| Total |  | 86 | 9 |

## Patterns

- **The account named against a posting can be misleading.** Rules 281, 285 and 297 describe counterpart entries more broadly than the code supports. The customer debit has its own conditions. For an internal transfer, assuming a receivable debit would put the tax offset in the wrong account.
- **Intermediate values are sometimes presented as final.** Rule 692 stops at the cleared payments table. The next loop rebuilds the refund after removing change. Rule 720 omits the reset that prevents the last receipt’s automatic write-off flag from carrying into the merged invoice.
- **Defaults and exceptions disappear at helper calls.** Rules 291 and 304 omit configuration failures before a preferred account or center can be used. Rule 312 describes storage but skips the factor fallback and integer conversion that determine the award.
- **Several rules combine independent controls.** The submit hook in 091 runs separately from validation. In 403 and 506, the section visibility test can keep the user from seeing the section regardless of its collapse dependency.
- **Some gaps belong to the citation mapping.** Rules 167 and 168 describe the filters used by the past-order queries, and 086 describes closing failure handling. Those IDs are absent from the corresponding completeness samples.

## High-severity findings

The entries below reproduce the audit findings and corrections. Each source list identifies the sampled ranges. Additional line references in the findings identify surrounding logic.

### E-ACC-SINV-078 · Partition customer sales (inaccurate)

554–562 use the dimension check query. accounting_dimension.py 318–332 joins only enabled dimensions with detail rows, without a company filter. The rule would also group by disabled dimensions and ones lacking details.

**Correction**

Group in receipt order by customer and then by the SHA-256 hex digest of the encoded JSON returned for each receipt’s enabled dimension fields having detail rows, plus cost center and project. The dimension lookup spans companies and does not require mandatory flags.

**Sampled ranges**

- `erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py` lines 533–544, 547–566

### E-ACC-SINV-091 · Finish receipt checks (incomplete)

The trigger lists validation only, while 243–245 run in before_submit. The rule omits the settings for mandatory fields and full payment (sales_invoice.py 1440–1474, 1486–1500) and the return ceiling at 595–599. The outstanding formula is at 609–615.

**Correction**

During validation set status. Check enabled payment modes unless consolidating. For returns, absolute paid plus absolute write-off may exceed the absolute rounded or fallback grand total by at most one tenth of a grand-total precision unit. Reject negative sale tenders and positive return tenders. On nondraft returns, round the payment sum at grand-total precision and reject a nonzero sum below the signed invoice total. Require the profile company to match. For submitted nonreturns without profile permission for partial payment, require paid plus write-off rounded at grand-total precision to cover the rounded or fallback grand total. Refresh packing and validate counted coupons. Separately before submission check configured mandatory fields for the active POS invoice type, skipping checkbox fields and nonexistent fields and allowing image content in rich text. At outstanding precision round the rounded or fallback grand total less write-off, subtract separately rounded paid, round the difference and floor at zero.

**Sampled ranges**

- `erpnext/accounts/doctype/pos_invoice/pos_invoice.py` lines 234–241, 243–245

### E-ACC-SINV-278 · Cancellation ledger mechanics (incomplete)

general_ledger.py 768–775 use different dates for period versus freeze and closing checks and test any opening row. 804–816 distinguish named from voucher-wide cancellation. The setting and validation failures are absent from the rule (accounts/utils.py 2944–2945, general_ledger.py 160–190, 849–900).

**Correction**

Outside reposts cancel exchange journals. If voucher GL exists, invoke invoice accounting. For full reversal lock active rows and cancel payment-ledger effects first. Check the original accounting period subject to exempt role. Use today under Accounts Settings immutable ledger, otherwise the first original date, for freezing and period closing. Reject frozen dates absent the authorized role or for Administrator, dates through the last submitted close, and any opening batch after a submitted close. Mutable mode cancels named originals or the whole voucher if names are missing and writes cancelled reversals on original dates. Immutable mode keeps originals active and writes active reversals today. Swap all three currency pairs, annotate cancellation and write only for a nonzero base or account side.

**Sampled ranges**

- `erpnext/accounts/doctype/sales_invoice/sales_invoice.py` lines 759, 1992–1993
- `erpnext/controllers/stock_controller.py` lines 1988–1996
- `erpnext/accounts/general_ledger.py` lines 728–775, 803–846

### E-ACC-SINV-281 · Tax credits (inaccurate)

2080–2109 and accounts_controller.py 2514–2527 support the unusual precisions and gross switch. The ledger field makes the customer the unconditional debit. 2051–2078 skip it for internal transfers or a zero total, and 2111–2127 use unrealized profit/loss for taxable internal transfers.

**Correction**

For each nonzero numeric post-discount base tax, credit the tax head against the customer at the tax center. Use original tax only with Selling Settings discount accounting, a discount, an additional discount account and Grand Total basis. Round base credit, foreign account credit and transaction credit at document post-discount tax precision, and company account credit at base post-discount precision. The separate customer debit requires a nonzero selected total and no internal transfer. An internal transfer with nonzero base total tax instead debits unrealized profit/loss using document total tax for debit and transaction amount and base total tax for account amount.

**Sampled ranges**

- `erpnext/accounts/doctype/sales_invoice/sales_invoice.py` lines 2080–2109
- `erpnext/controllers/accounts_controller.py` lines 2514–2527

### E-ACC-SINV-285 · Revenue line dimensions (incomplete)

2169–2194 correctly give the detail flag, precision and project precedence. The ledger description omits the distinction between deferred and ordinary income components. 2148–2167 can include a separate discount difference or restored amount, and the customer debit is separate (2051–2078).

**Correction**

Credit each computed component, which can be net, discount-restored, or a separate discount difference, to its selected income or deferred account against the customer. Identify the item only on deferred returns. Use row center and row or header project. Round base and document components at their respective net precisions and select by account currency. If deferral is enabled, the selected account is deferred, calculated base differs from base net and historical deferred discount reversal is off, split net to deferral and the difference to income. Otherwise make one credit. The customer leg is created separately only for a nonzero selected total outside internal transfers.

**Sampled ranges**

- `erpnext/accounts/doctype/sales_invoice/sales_invoice.py` lines 2169–2194

### E-ACC-SINV-291 · Asset accounting inputs (incomplete)

2308–2327 choose regain for returns and disposal otherwise (depreciation.py 616–737, 842–860). That choice is missing. depreciation.py 740–752 and 869–879 require both company settings even when an asset center exists. 3954–3962 fall back to current values for zero stored gross.

**Correction**

Pass the cached asset, base net proceeds, book, invoice identity and date to regain for returns and disposal for sales. Use stored values only for nonzero stored gross, else current book values. Round gross less depreciated value at asset net purchase precision. Require a category fixed asset account. For depreciable categories require accumulated depreciation and expense accounts with company fallback (depreciation.py 796–839). Require company disposal account and depreciation center before preferring the asset center. Sales credit gross and debit nonzero accumulated depreciation. Returns debit gross and credit accumulated depreciation even if zero. Post nonzero sale proceeds less book value, or absolute book value less absolute return proceeds, as a disposal credit if positive or debit if negative. Mark every row against the customer.

**Sampled ranges**

- `erpnext/accounts/doctype/sales_invoice/sales_invoice.py` lines 2304–2331
- `erpnext/assets/doctype/asset/depreciation.py` lines 740–763

### E-ACC-SINV-297 · Additional discount debit (inaccurate)

accounts_controller.py 2588–2603 append only a base discount debit. The ledger field promises restored sales and tax credits even for cash-only treatment. 2492–2527 gate restoration separately. The immediate caller is get_gl_entries at 2022, reached conditionally at 1972–1973.

**Correction**

Require both a discount amount and an additional discount account. If Selling Settings enables discount accounting or cash/nontrade treatment applies, debit that account by the base discount against the customer using the invoice or default company center. This step appends only the debit. Restoring item amounts requires discount accounting, and restoring tax also requires Grand Total basis.

**Sampled ranges**

- `erpnext/accounts/doctype/sales_invoice/sales_invoice.py` lines 2022
- `erpnext/controllers/accounts_controller.py` lines 2529–2532, 2588–2603

### E-ACC-SINV-304 · Rounding credit (incomplete)

2545–2566 resolve ordinary settings before the opening override. general_ledger.py 694–725 fall back to the company expense account and can reject missing account or center even for an opening. These settings and errors are absent.

**Correction**

For nonzero precision-rounded adjustment and truthy base adjustment outside internal transfers, require a company round-off account or default expense account and a resolvable center. Unless company round-off center is forced, the stored invoice center can override it. Opening Yes then requires the separate opening account or a change to disable rounded totals. Credit against customer with each amount at its own precision, using base for company accounts and document amount for foreign accounts and transaction. Use the forced company center or prefer the current invoice center over the resolved center. The separate customer leg also requires a nonzero selected total (2051–2057).

**Sampled ranges**

- `erpnext/accounts/doctype/sales_invoice/sales_invoice.py` lines 2539–2590

### E-ACC-SINV-312 · Store reward accrual (incomplete)

2690–2691 divide eligible amount by the collection factor, substitute one for a falsy factor and convert to integer. The rule omits the award calculation (eligible amount at 2674–2676, 2750–2760). 639–650 and 775–780 distinguish original awards from return-driven rebuilds.

**Correction**

Award on submission with a program for nonreturns, excluding consolidated or reward-suppressed Sales Invoices. A linked return with a program rebuilds its original’s award on submission or cancellation, excluding consolidated Sales Invoices (pos_invoice.py 247–254, 304–309). Require program dates covering posting inclusively, allowing no end date. Compute eligible amount as grand total less integer loyalty amount and the absolute sum of submitted linked same-type return totals. Divide eligible purchase amount by the collection factor or one if falsy and convert to integer. Save the points and eligible amount with company, program, tier, customer, invoice type, name and posting date while bypassing permissions. Add the expiry days to posting date or use 9999-12-31 when duration is falsy. Refresh the customer tier.

**Sampled ranges**

- `erpnext/accounts/doctype/sales_invoice/sales_invoice.py` lines 95, 2685–2712

### E-ACC-SINV-315 · Spend points by expiry (inaccurate)

2769–2803 and loyalty_point_entry.py 38–66 confirm the counterintuitive signed subtraction. The ledger reversal describes invoice deletion, while 775–780, 2715–2738 and pos_invoice.py 304–309 use conditional cancellation logic. A linked return rebuilds the original’s entries.

**Correction**

On submission with redemption and points, excluding consolidated Sales Invoices, spend positive customer, program and company awards by ascending expiry from posting date inclusive, defaulting the date to today. Skip this invoice. Take the lesser of demand and award less signed negative redemptions, without flooring. Save its negative with source tier, expiry and award link and current invoice identity, total and date, bypassing permissions. Stop below one remaining point or at exhaustion. On cancellation of an ordinary sale with a program, block deletion if the first matching entry has redemptions. Otherwise delete all rows matching the invoice name and refresh tier. A linked return instead rebuilds the original award. Consolidated Sales Invoices skip this cleanup.

**Sampled ranges**

- `erpnext/accounts/doctype/sales_invoice/sales_invoice.py` lines 2763–2803
- `erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.py` lines 38–52, 55–66

### E-ACC-SINV-679 · Resolve credit limit and order exemption (incomplete)

customer.py 1072–1101 skip both party lookups without a customer. sales_invoice.py 890–903 also determine whether to run the invoice check at all. An order bypass forces the invoice check even for fully linked rows (619–624, customer.py 715–728).

**Correction**

Start with zero limit and false bypass. With a customer read its company row, consulting its group only for a falsy numeric limit and retaining bypass if either consulted row enables it. Fall back to company limit when still falsy, including absent customer. On nonreturn, nonopening submission check invoice credit if the order bypass is set or any line lacks both order and delivery note. Otherwise skip the invoice check. Pass the bypass into the credit check so it counts only delivered, unbilled order exposure when set (customer.py 941–943, 1022–1061).

**Sampled ranges**

- `erpnext/accounts/doctype/sales_invoice/sales_invoice.py` lines 884–903
- `erpnext/selling/doctype/customer/customer.py` lines 1064–1065, 1068–1069, 1072–1101

### E-ACC-SINV-692 · Initialize the credit header and charges (incomplete)

sales_and_purchase_return.py 889 clears payments only temporarily. 891–912 immediately rebuild refund rows net of change and set POS paid amount. 919–940 also adjust packed items. Omitting these steps changes the refund and stock result.

**Correction**

For a submitted source, reject a Sales Invoice that is both POS and consolidated (836–844, 1161–1169). Otherwise mark a linked return, clear pricing rules and header warehouse, ignore pricing and copy POS status. Default a missing heading to Credit Note. On Sales Invoice clear debit and closing flags and copy withholding group and threshold override. Clear advances, automatic allocation and consolidation link, restore party currency and enable delivery billing updates. Negate Actual charges and mapped scheduled payments. Allocate change first to cash on the change account, then as fallback any matching account row or any cash row, spilling to remaining rows in source order (1986–1999, pos_closing_entry.py 392–400). Replace tenders in source order with negative amounts net of allocated change, rounded per row, converting each at source rate and base paid precision. Set POS paid to change less paid at target precision. Reverse and relink packed quantities, applying any return warehouse. Negate source discount if mapped discount is truthy and recalculate totals.

**Sampled ranges**

- `erpnext/accounts/doctype/sales_invoice/sales_invoice.py` lines 3148–3152
- `erpnext/accounts/doctype/pos_invoice/pos_invoice.py` lines 1131–1135
- `erpnext/controllers/sales_and_purchase_return.py` lines 846–861, 869–890, 922–929, 1152–1153

### E-ACC-SINV-720 · Enable small consolidated write-offs (inaccurate)

pos_invoice_merge_log.py 332–349 sets the change preservation flag and explicitly clears inherited automatic write-off. taxes_and_totals.py 1238–1239 and 1321–1331 test the limit in outstanding calculation before 1375–1385 consume the flag. Internal transfers exit early at 1257–1267. The trigger assigns the decision to the later pass.

**Correction**

After summing receipt write-offs and change, set the change preservation flag and clear inherited automatic write-off. The change calculation honors that flag only with a cash row (1352–1357). Customer Group merging clears the profile (pos_invoice_merge_log.py 391–393). Internal transfers zero outstanding and exit before the limit test. During outstanding calculation for a consolidated POS Sales Invoice with profile, set automatic write-off if a nonzero profile limit covers the absolute residual inclusively. Otherwise leave the flag alone. The subsequent write-off pass, when flagged, replaces the amount with signed outstanding at write-off precision, converts at the invoice rate with base write-off precision and recalculates outstanding.

**Sampled ranges**

- `erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py` lines 346–349
- `erpnext/accounts/doctype/sales_invoice/sales_invoice.py` lines 293–295
- `erpnext/controllers/taxes_and_totals.py` lines 1321–1331, 1375–1385
