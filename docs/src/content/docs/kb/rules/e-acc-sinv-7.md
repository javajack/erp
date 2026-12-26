---
title: "E-ACC-SINV: rules 732 to 851"
description: "Rule catalogue for Sales invoice and point of sale, part 7 of 8."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 7 of 8 for [Sales invoice and point of sale](/kb/accounting/e-acc-sinv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-sinv-732"></a>

### E-ACC-SINV-732 · Select direct sales history by closing and state

`report` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.get_past_order_list` · applies to Sales Invoice · confidence high

For each Sales Invoice query require checkout origin and a false consolidation flag. Require a closing link for Consolidated and an absent link for every other choice. Draft selects draft documents. Partly Paid selects Partly Paid, Overdue or Unpaid without a document-state test. Other choices require submission and only Paid and Return add a return flag restriction, respectively false and true. Apply these filters before each limit, including both search paths.

**Conditions**

- A status is supplied.
- A nonempty search term selects the customer and name queries.

**Edge cases**

- For statuses other than Draft, Partly Paid and Consolidated no restriction on the `status` field is applied, only submission and, for Paid and Return, the return flag.

**Evidence** [point_of_sale.py L411–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L411-L415) `get_past_order_list`; [point_of_sale.py L438–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L438-L456) `get_past_order_list`; [point_of_sale.py L459–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L459-L474) `get_past_order_list`; [point_of_sale.py L590–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L590-L594) `get_invoice_filters`; [point_of_sale.py L601–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L601-L620) `get_invoice_filters`

---

<a id="e-acc-sinv-733"></a>

### E-ACC-SINV-733 · Resolve general conversion to stock units

`calculation` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.get_items` · applies to Point of Sale · confidence high

For equal units use one. Otherwise prefer a positive direct factor and then the reciprocal of a positive reverse factor. Failing those, look for two positive factors in the same category with a common source, then with a common target. For either pair take the first ordered by both record names. Round reciprocal and paired results at conversion value precision. A missing conversion leaves the catalogue fallback of one.

**Conditions**

- The item and template query returned no conversion row.

**Formula**

For a shared source divide its factor to stock by its factor to the selected unit. For a shared target divide the selected unit factor by the stock unit factor.

**Evidence** [point_of_sale.py L276–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L276-L282) `get_items`; [get_item_details.py L1905–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1905-L1915) `get_conversion_factor`; [item.py L1772–1839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1772-L1839) `get_uom_conv_factor`

---

<a id="e-acc-sinv-734"></a>

### E-ACC-SINV-734 · Search eligible link items

`permission` · trigger `api:erpnext.accounts.doctype.pos_invoice.pos_invoice.item_query` · applies to POS Invoice · confidence high

Query enabled, noncancelled items without variants whose end of life is absent, the zero date or later than today. Match a substring in metadata search fields, the requested field or name, code, group, item name or barcode, adding a description search below an estimated 50000 items. Apply caller filters, permission matches, company restrictions and party allowances with customer preferred over supplier. Restrict to search candidates when supplied and return immediately on an empty candidate set. Rank by first match position in identifier then item name after stripping percent signs from the ranking text, using 99999 for misses, then descending index, identifier and item name. Apply offset and length and return names with extra metadata columns, truncating a selected description past 40 characters with an ellipsis.

**Conditions**

- The profile restriction has been resolved or omitted.

**Open questions**

- Which candidate index and party-specific restrictions are available on the target installation?

**Evidence** [pos_invoice.py L1191–1198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1191-L1198) `<module>`; [queries.py L241–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L241-L358) `item_query`; [queries.py L361–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L361-L369) `get_allowed_items_cond`

---

<a id="e-acc-sinv-735"></a>

### E-ACC-SINV-735 · Preserve repeat payment references

`validation` · trigger `on_cancel` · applies to Sales Invoice · confidence high

When Accounts Settings `unlink_payment_on_cancellation_of_invoice` is on, cancellation looks for submitted Payment Entries that have a negative allocation against one invoice: the original invoice (`return_against`) when the document being cancelled is a linked return, otherwise the document itself. Every such payment that has more than one reference row is listed and the cancellation is refused. One result is processed per matching reference row, without sorting or deduplication, so a payment can appear more than once in the refusal. A matching payment with a single reference does not block.

**Conditions**

- Automatic payment unlinking is enabled.
- Only negative allocations on submitted payments trigger inspection.

**Refused when**

- Any such payment blocks cancellation and the user must cancel and amend the listed payments to release the allocation.

**Evidence** [sales_invoice.py L733–733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L733-L733) `SalesInvoice.on_cancel`; [sales_invoice.py L3910–3951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3910-L3951) `check_if_return_invoice_linked_with_payment_entry`

---

<a id="e-acc-sinv-736"></a>

### E-ACC-SINV-736 · Deferred service stop dates

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

When any line defers revenue, read stored item stop dates by invoice parent and row name. Only deferred rows with a stop date need the inclusive start and end checks. A previously populated stop date cannot change to a different date. Clearing it bypasses this comparison.

**Conditions**

- At least one deferred revenue row exists. Bounds require a supplied stop date. The change check also requires a previous date.

**Refused when**

- An early stop must move to or after service start.
- A late stop must move to or before service end.
- Changing a populated stop to another date is refused by row.

**Evidence** [sales_invoice.py L400–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L400-L404) `SalesInvoice.validate`; [deferred_revenue.py L31–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L31-L60) `validate_service_stop_date`

**Tests cited** `TestSalesInvoice.test_deferred_revenue_with_service_stop_date_in_processed_period`

---

<a id="e-acc-sinv-737"></a>

### E-ACC-SINV-737 · Whole-unit checks across invoice children

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

Check the stock unit with stock quantity first and the transaction unit with quantity second. Resolve disabled units from distinct nonblank child units, then cache the subset requiring whole quantities. For those units only, skip false quantities and round each other quantity at its own field precision before comparing it to its integer truncation.

**Conditions**

- Validate enabled units on both passes. Check integrality only for truthy quantities in whole-number units.

**Refused when**

- Disabled units are listed and block validation.
- A remaining fraction identifies the row, quantity and unit requiring whole numbers.

**Evidence** [pos_invoice.py L220–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L220-L221) `POSInvoice.validate`; [sales_invoice.py L367–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L367-L368) `SalesInvoice.validate`; [transaction_base.py L52–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L52-L53) `TransactionBase.validate_uom_is_integer`; [transaction_base.py L770–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L770-L778) `get_whole_number_uoms`; [transaction_base.py L781–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L781-L795) `validate_uom_is_integer`; [transaction_base.py L825–842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L842) `validate_qty_is_integer`; [uom.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L10-L17) `validate_uoms_are_enabled`

---

<a id="e-acc-sinv-738"></a>

### E-ACC-SINV-738 · Propagate changed warehouse defaults

`defaulting` · trigger `validate` · applies to Sales Invoice · confidence high

Process source then target. A changed nonempty header on an existing document propagates to surviving saved rows only when no surviving row changed that warehouse. Include packed rows for source only and skip supplier-delivered rows when assigning source. Recheck write permission after propagation. Independently clear the header when regular items have more than one distinct corresponding value, including blanks and excluding supplier-delivered rows from source comparisons.

**Conditions**

- Copy only from a populated changed default with a previous document and unchanged saved row values.
- Clear mixed defaults regardless of whether copying ran.

**Refused when**

- A failed permission recheck prevents the warehouse change.

**Evidence** [sales_invoice.py L449–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L449-L450) `SalesInvoice.validate`; [transaction_base.py L254–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L254-L276) `TransactionBase.reset_default_field_value`; [transaction_base.py L277–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L277-L300) `TransactionBase`

---

<a id="e-acc-sinv-739"></a>

### E-ACC-SINV-739 · Aggregate delivery amounts before overbilling checks

`calculation` · trigger `validate` · applies to Sales Invoice · confidence high

Collect delivery detail keys. For each, round the referenced amount and each current amount at invoice item amount precision. Skip a zero reference, warning only for a nonzero current amount. Add the grouped submitted amount from other invoice children with that detail once, rounded after summation. This lookup applies no return billing flag filter.

**Conditions**

- The invoice has linked delivery details. Only a nonzero rounded reference enters the comparison.

**Formula**

Billed amount equals the sum of individually rounded current rows plus the rounded prior sum.

**Evidence** [sales_invoice.py L417–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L417-L420) `SalesInvoice.validate`; [accounts_controller.py L2666–2674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2666-L2674) `AccountsController.get_billing_reference_details`; [accounts_controller.py L2676–2727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2676-L2727) `AccountsController.get_reference_wise_billed_amt`; [accounts_controller.py L2729–2754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2729-L2754) `AccountsController.get_already_billed_amount`

**Tests cited** `TestSalesInvoice.test_over_billing_case_against_delivery_note`

---

<a id="e-acc-sinv-740"></a>

### E-ACC-SINV-740 · Apply overbilling allowance to each delivery detail

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Use the item overbilling percentage or, when false, the Accounts Settings allowance. Compare billed amount with the unrounded allowed limit, taking absolute values first only when both are negative. Without the override role reject each excess strictly greater than one item amount precision unit. With the role allow all rows and alert only if the sum of signed excesses exceeds 0.1. The rejected-quantity exception is confined to Purchase Invoice.

**Conditions**

- There are nonzero delivery references to check. The configured override role changes refusal to conditional notification.

**Settings**

- Accounts Settings `over_billing_allowance` supplies the fallback and `role_allowed_to_over_bill` permits excess.

**Refused when**

- Excessive rows are reported together with item, row numbers and the limit in invoice currency at item amount precision.

**Formula**

Allowed amount equals reference amount times the sum of 100 and the allowance percentage divided by 100.

**Evidence** [sales_invoice.py L417–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L417-L420) `SalesInvoice.validate`; [accounts_controller.py L2605–2652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2605-L2652) `AccountsController.validate_multiple_billing`; [accounts_controller.py L2654–2664](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2654-L2664) `AccountsController.is_rejected_qty_billed_by_amount`; [accounts_controller.py L2755–2778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2755-L2778) `AccountsController.throw_overbill_exception`; [status_updater.py L901–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L901-L967) `get_allowance_for`

**Tests cited** `TestSalesInvoice.test_over_billing_case_against_delivery_note`

---

<a id="e-acc-sinv-741"></a>

### E-ACC-SINV-741 · Recheck credit against returned deliveries

`automation` · trigger `before_submit` · applies to Sales Invoice · confidence high

Before submitting a return take negative-quantity invoice rows linked to delivery details. Find referenced return notes with a populated original and read their rows in index order. Sum absolute requested stock quantities by detail and remember the first invoice row. Check specifically linked rows before unlinked rows, consuming available billed stock from their original detail or from same-item original rows in index order. Stop if requested less available credit rounds positive at invoice item stock precision.

**Conditions**

- Only returns with negative linked rows and return deliveries referencing originals reach allocation.

**Refused when**

- Excess credit identifies the first requesting row, remaining rounded stock quantity, item and both deliveries.

**Formula**

Cap demand at the smaller of requested stock and the nonnegative remainder of absolute returned stock less settled units times factor and previously credited stock. Use quantity times factor when stock quantity is false and one when the factor is false.

**Evidence** [sales_invoice.py L556–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L556-L559) `SalesInvoice.before_submit`; [delivery_note.py L814–877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L814-L877) `validate_credit_of_returns`; [delivery_note.py L752–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L752-L768) `get_creditable_quantities`; [delivery_note.py L793–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L793-L811) `get_creditable_quantities`; [delivery_note.py L879–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L879-L886) `take_credit`

---

<a id="e-acc-sinv-742"></a>

### E-ACC-SINV-742 · Compute originally billed delivery stock

`calculation` · trigger `before_submit` · applies to Sales Invoice · confidence high

Group submitted invoice child stock and amount by original detail, including returns only when updating delivery billing. Divide direct stock by the delivery factor or one. At zero rate use this direct quantity when invoiced, otherwise the original quantity. Otherwise subtract direct amount from stored billed amount with a zero floor. If the positive delivery amount still to cover is within that order contribution, take the greater of original and direct quantity. In other cases add the order contribution divided by rate rounded to six places to direct quantity.

**Conditions**

- A return credit is being checked and original delivery rows exist.

**Formula**

Multiply the resulting delivery quantity by its conversion factor or one to obtain billed stock.

**Evidence** [sales_invoice.py L556–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L556-L559) `SalesInvoice.before_submit`; [delivery_note.py L752–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L752-L766) `get_creditable_quantities`; [delivery_note.py L905–949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L905-L949) `get_billed_stock_qty`

---

<a id="e-acc-sinv-743"></a>

### E-ACC-SINV-743 · Deduct earlier delivery credits

`calculation` · trigger `before_submit` · applies to Sales Invoice · confidence high

Find negative submitted invoice lines against submitted return notes, taking the union of matches by original detail and original delivery. Group by original delivery, return row, original detail and item and take the absolute stock sum. Consume nonnegative billed availability first for explicitly linked details, then for unlinked credits against matching items on the same original delivery in row order. Independently compute credited stock per return detail as the absolute signed sum over all submitted invoice children tied to it.

**Conditions**

- Original delivery rows exist for the return credit.

**Formula**

At each source deduct at most its nonnegative remaining stock and at most residual demand.

**Evidence** [sales_invoice.py L556–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L556-L559) `SalesInvoice.before_submit`; [delivery_note.py L752–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L752-L768) `get_creditable_quantities`; [delivery_note.py L879–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L879-L886) `take_credit`; [delivery_note.py L889–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L889-L903) `apply_earlier_credits`; [delivery_note.py L951–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L951-L976) `get_earlier_credits`; [delivery_note.py L1161–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1161-L1174) `get_credited_stock_qty`

---

<a id="e-acc-sinv-744"></a>

### E-ACC-SINV-744 · Allocate quantities already deducted from deliveries

`calculation` · trigger `before_submit` · applies to Sales Invoice · confidence high

For submitted returns with original detail links, process by posting date, time and note name. Convert absolute quantities and previously credited stock into original units, flooring each remaining return at zero. At delivery quantity precision round the sum per original and the original quantity less net invoiced quantity. For invoice-linked originals use linked invoice credits divided by original factor at that precision. Otherwise only when returns cover the uninvoiced amount take the nonnegative lesser amount, reduce by overbilled order quantity and floor at zero. Allocate earliest first up to each remaining quantity, then divide by the unit ratio and round at delivery quantity precision. The net invoiced quantity is the submitted invoice stock quantity linked to the delivery row (credits count only when they update delivery billing) divided by the row conversion factor. For rows made from a Sales Order it is replaced by the first-in first-out distribution, which also shares quantity billed directly against the order over the earliest deliveries with quantity still to bill.

**Conditions**

- Submitted return deliveries reference original delivery details.

**Formula**

Unit ratio equals return factor divided by original factor with each false factor replaced by one.

**Evidence** [sales_invoice.py L556–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L556-L559) `SalesInvoice.before_submit`; [delivery_note.py L764–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L764-L767) `get_creditable_quantities`; [delivery_note.py L979–1058](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L979-L1058) `get_settled_return_qty`; [delivery_note.py L1408–1426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1408-L1426) `get_invoiced_qty_against_dn`; [delivery_note.py L1429–1464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1429-L1464) `get_invoiced_qty_based_on_so`; [delivery_note.py L1015–1019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1015-L1019) `get_settled_return_qty`

---

<a id="e-acc-sinv-745"></a>

### E-ACC-SINV-745 · Refresh intercompany address fields

`defaulting` · trigger `called-by:make_inter_company_transaction` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Require a populated source key and an Address dynamic link with matching parent, linked type and linked name. For each accepted assignment set the target link, overwrite every returned fetched field and render the resulting address into its display field. On sales targets the same customer-linked shipping address undergoes separate checks for shipping and customer address. A failed check leaves that assignment untouched.

**Conditions**

- The applicable company, supplier or customer dynamic link matches the intended target.

**Evidence** [sales_invoice.py L3283–3294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3283-L3294) `make_inter_company_transaction.update_details`; [sales_invoice.py L3306–3334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3306-L3334) `make_inter_company_transaction.update_details`; [sales_invoice.py L3351–3366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3351-L3366) `make_inter_company_transaction.update_details`; [sales_invoice.py L3692–3699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3692-L3699) `update_address`

**Tests cited** `TestSalesInvoice.test_validate_inter_company_transaction_address_links`

---

<a id="e-acc-sinv-746"></a>

### E-ACC-SINV-746 · Replace taxes after intercompany address mapping

`defaulting` · trigger `called-by:make_inter_company_transaction` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

For a purchase target pass the supplier address as party address and the target shipping address as company address, omitting the distinct shipping argument. For sales pass the customer, company and shipping addresses separately. In both branches query with the target party, party type, company and document type and replace the template and tax table with the returned values, even if absent.

**Conditions**

- Purchase Invoice and Purchase Order use the supplier branch. The mapped sales types use the customer branch.

**Evidence** [sales_invoice.py L3299–3304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3299-L3304) `make_inter_company_transaction.update_details`; [sales_invoice.py L3336–3344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3336-L3344) `make_inter_company_transaction.update_details`; [sales_invoice.py L3346–3349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3346-L3349) `make_inter_company_transaction.update_details`; [sales_invoice.py L3368–3377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3368-L3377) `make_inter_company_transaction.update_details`; [sales_invoice.py L3665–3689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3665-L3689) `update_taxes`

---

<a id="e-acc-sinv-747"></a>

### E-ACC-SINV-747 · Select the earning tier before deducting returns

`calculation` · trigger `on_submit/on_cancel` · applies to Sales Invoice, POS Invoice · confidence high

Require customer access and load the program. Sum signed points and purchase amounts for this customer and program through posting date inclusive, filtering by company when supplied and including expired entries. No result means zero for both. Sort collection rules by minimum spend ascending and apply the first unconditionally. Advance while accumulated spend plus current transaction meets the next threshold, replacing the tier and collection factor each time. Stop at the first failed threshold.

**Conditions**

- The earning process requests program details for the sale.

**Refused when**

- A customer permission failure prevents the lookup.
- A missing program without customer enrollment raises an enrollment error in nonsilent lookup.

**Formula**

Current transaction equals numeric grand total less integer loyalty amount before subtracting linked returns.

**Evidence** [sales_invoice.py L2673–2684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2673-L2684) `SalesInvoice.make_loyalty_point_entry`; [loyalty_program.py L53–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L53-L86) `get_loyalty_details`; [loyalty_program.py L90–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L90-L119) `get_loyalty_program_details_with_points`; [loyalty_program.py L123–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L123-L151) `get_loyalty_program_details`

**Tests cited** `TestPOSInvoice.test_loyalty_points`

---

<a id="e-acc-sinv-748"></a>

### E-ACC-SINV-748 · Check coupon validity today

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

For a present coupon counted by the invoice, load its record. A gift card must belong to the invoice customer. Compare populated start and end dates inclusively to today, then check the usage ceiling only if truthy. Skip returns, debit notes and consolidated Sales Invoices. Empty items count, as do missing order or detail links. With complete links, exempt the use only if every detail belongs to its named submitted order matching company, coupon and customer.

**Conditions**

- The invoice has a coupon and counts this use.

**Refused when**

- A gift card for another customer cannot be used.
- A future start prevents early use.
- A past end means the coupon expired.
- A reached or exceeded nonzero usage ceiling prevents further use.

**Evidence** [sales_invoice.py L382–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L382-L383) `SalesInvoice.validate`; [pos_invoice.py L240–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L240-L241) `POSInvoice.validate`; [utils.py L955–965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L955-L965) `validate_coupon_code`; [sales_invoice.py L2805–2836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2805-L2836) `SalesInvoice.counts_coupon_use`

---

<a id="e-acc-sinv-749"></a>

### E-ACC-SINV-749 · Persist counted coupon uses

`state` · trigger `on_submit, on_cancel` · applies to Sales Invoice, POS Invoice · confidence high

On submission increment the coupon count if unlimited or below its limit. On cancellation decrement only a positive count. Save every change ignoring permissions and leave a nonpositive count unchanged on cancellation. The exception for returns, debit notes, consolidated Sales Invoices and coupons already consumed by all matching order details is defined in [E-ACC-SINV-316](/kb/rules/e-acc-sinv-3/#e-acc-sinv-316).

**Conditions**

- A coupon is supplied and this transaction counts its use.

**Refused when**

- Submission at or above a truthy limit reports exhausted coupon uses.

**Evidence** [sales_invoice.py L636–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L636-L637) `SalesInvoice.on_submit`; [sales_invoice.py L769–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L769-L770) `SalesInvoice.on_cancel`; [pos_invoice.py L268–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L268-L271) `POSInvoice.on_submit`; [pos_invoice.py L314–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L314-L317) `POSInvoice.on_cancel`; [utils.py L968–987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L968-L987) `update_coupon_code_count`; [sales_invoice.py L2805–2836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2805-L2836) `SalesInvoice.counts_coupon_use`

**Tests cited** `TestPOSInvoiceMergeLog.test_consolidation_and_return_do_not_consume_coupon_again`

---

<a id="e-acc-sinv-750"></a>

### E-ACC-SINV-750 · Write current company monthly sales

`calculation` · trigger `on_submit/on_cancel` · applies to Sales Invoice · confidence high

On submission or cancellation under Each Transaction, recompute the current calendar month even for a backdated invoice. Sum signed base grand totals for submitted invoices of the company with opening indicator different from Yes and posting dates between the first and last day inclusive. Write the result or zero to company monthly sales without updating modification time.

**Conditions**

- Selling Settings selects Each Transaction.

**Settings**

- Selling Settings `sales_update_frequency` defaults to Daily.

**Formula**

Monthly sales equal the sum of qualifying base grand totals, defaulting to zero.

**Evidence** [sales_invoice.py L631–633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L631-L633) `SalesInvoice.on_submit`; [sales_invoice.py L772–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L772-L774) `SalesInvoice.on_cancel`; [company.py L980–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L980-L1015) `update_company_current_month_sales`; [selling_settings.json L122–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L122-L128) `<module>`

---

<a id="e-acc-sinv-751"></a>

### E-ACC-SINV-751 · Allocate order billing across deliveries

`calculation` · trigger `on_submit/on_cancel` · applies to Sales Invoice · confidence high

For a line with order detail but no delivery detail, fetch submitted nonreturn delivery rows for that order detail by posting date, time, name and index. Sum submitted invoice child amounts by order detail where delivery detail is blank or null and stock update is off. Reserve the net amounts of invoice-linked deliveries, flooring the remaining pool at zero. For other deliveries start with submitted invoice child amounts summed by delivery detail or zero, then consume positive remaining order billing in sequence up to each shortfall. Write each result rounded at delivery billed amount precision with the caller’s modification choice and return all affected parent names.

**Conditions**

- The row has only an order detail. Returns require delivery billing updates.

**Formula**

For invoice-linked deliveries use delivery amount less allocated invoice credits. For others add the lesser of positive shortfall and positive remaining order pool to direct billing.

**Evidence** [sales_invoice.py L2592–2594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2592-L2594) `SalesInvoice.update_billing_status_in_dn`; [sales_invoice.py L2620–2628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2620-L2628) `SalesInvoice.update_billing_status_in_dn`; [delivery_note.py L1242–1281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1242-L1281) `update_billed_amount_based_on_so`; [delivery_note.py L1321–1330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1321-L1330) `get_billed_against_so_for_fifo`; [delivery_note.py L1333–1351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1333-L1351) `get_billed_against_so`; [delivery_note.py L1354–1381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1354-L1381) `get_delivery_rows_against_so`; [delivery_note.py L1384–1395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1384-L1395) `get_billed_amount_against_dn`

---

<a id="e-acc-sinv-752"></a>

### E-ACC-SINV-752 · Reserve invoice credits once across deliveries

`calculation` · trigger `on_submit/on_cancel` · applies to Sales Invoice · confidence high

For deliveries naming invoice rows, sum by original invoice row the amounts of submitted return invoices with stock updates off, both order and delivery billing updates on and no delivery detail. Negate each sum. In delivery sequence assign each linked delivery up to its amount from its original’s positive remaining credit and reduce that credit before visiting the next delivery.

**Conditions**

- The order allocation includes invoice-linked deliveries. No as-of date is supplied.

**Formula**

Net reserved amount equals delivery amount less the credit applied to that delivery.

**Evidence** [sales_invoice.py L2620–2623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2620-L2623) `SalesInvoice.update_billing_status_in_dn`; [delivery_note.py L1242–1256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1242-L1256) `update_billed_amount_based_on_so`; [delivery_note.py L1284–1318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1284-L1318) `get_invoice_credits`; [delivery_note.py L1321–1330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1321-L1330) `get_billed_against_so_for_fifo`

---

<a id="e-acc-sinv-753"></a>

### E-ACC-SINV-753 · Compute return delivery billing percentage

`calculation` · trigger `on_submit/on_cancel` · applies to Sales Invoice · confidence high

Read fresh detail amounts, billed amounts and quantities by return delivery and parent type. If every amount is zero use quantity as the basis and submitted invoiced stock divided by the delivery factor as the billed quantity, excluding returns that suppress delivery billing. Add the settled share to absolute billing on each row and cap at absolute basis. Divide by total absolute basis and multiply by one hundred, rounding to six places with native nearest-even rounding. Return zero for a zero denominator.

**Conditions**

- The submitted return note needs refreshing and has not already been updated.

**Formula**

The settled share equals absolute basis times settled quantity divided by absolute row quantity, or zero for a false quantity.

**Evidence** [sales_invoice.py L2630–2640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2630-L2640) `SalesInvoice.update_billing_status_in_dn`; [delivery_note.py L1177–1201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1177-L1201) `update_billing_percentage_of_returns`; [delivery_note.py L1204–1229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1204-L1229) `get_return_billing_percentage`; [delivery_note.py L1398–1426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1398-L1426) `get_invoiced_qty_against_dn`

---

<a id="e-acc-sinv-754"></a>

### E-ACC-SINV-754 · Parse browser amounts and select precision

`integration` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

The browser numeric conversion maps null and empty inputs to zero. For text with a nonnumeric first space-delimited part use the last part, remove format grouping, normalize the decimal separator and parse a floating prefix, substituting zero on parse failure. Round only when decimal places were supplied. With a current form use a truthy explicit field precision first, then a nonempty currency precision including zero or the currency format precision for currency fields. Other fields use numeric float precision or three. Without a current form use boot float precision.

**Conditions**

- The client requests numeric conversion or field precision.

**Settings**

- Field metadata, currency format, currency precision and float precision determine the number of places.

**Evidence** [pos_invoice.js L410–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L410-L424) `<module>`; [sales_invoice.js L1024–1038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L1024-L1038) `<module>`; [number_format.js L8–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L46) `<module>`; [number_format.js L201–206](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L201-L206) `<module>`; [number_format.js L272–281](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L272-L281) `<module>`; [meta.js L368–390](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/meta.js#L368-L390) `<module>`

---

<a id="e-acc-sinv-755"></a>

### E-ACC-SINV-755 · Apply the browser rounding method

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

Use the explicit method, then the boot setting, then legacy banker rounding. Scale magnitude by ten to the requested places, round to an integer, divide by the scale and restore sign. Legacy first fixes scaled magnitude to eight decimal places and uses ties-to-even only for an exact half with falsy precision, otherwise rounding halves up in magnitude. Modern banker rounding uses ties-to-even within a strict epsilon of half when epsilon is below half, otherwise only on exact halves. Commercial rounding adds epsilon to scaled magnitude before nearest rounding with halves up, omitting epsilon at or above one quarter. Both modern methods return zero immediately for zero.

**Conditions**

- Client numeric conversion receives decimal places.

**Settings**

- The boot `rounding_method` is used unless the call supplies a method.

**Refused when**

- An unknown rounding method raises an error identifying the method.

**Formula**

Epsilon is two raised to the binary logarithm of the scaled magnitude minus fifty-two in the exponent.

**Evidence** [number_format.js L8–29](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L29) `<module>`; [number_format.js L208–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L208-L265) `<module>`; [pos_invoice.js L410–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L410-L424) `<module>`; [sales_invoice.js L1024–1038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L1024-L1038) `<module>`

---

<a id="e-acc-sinv-756"></a>

### E-ACC-SINV-756 · Recompute browser advances before payment

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

After discounted totals and shipping on draft or submitted nonreturns, and on Sales Invoice allocation edits, sum allocations after rounding each at row allocation precision. Round and store that sum at total advance precision. Automatic write-off clears the document write-off before outstanding is recalculated. Then run the write-off pass.

**Conditions**

- The totals path requires a nonreturn below cancelled state. The allocation handler calls the calculation directly.

**Formula**

Total advance equals the rounded sum of individually rounded allocations.

**Evidence** [sales_invoice.js L543–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L543-L546) `<module>`; [pos_invoice.js L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L132-L138) `<module>`; [sales_invoice.js L641–648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L641-L648) `<module>`; [taxes_and_totals.js L50–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L50-L61) `<module>`; [taxes_and_totals.js L1155–1169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1155-L1169) `<module>`

---

<a id="e-acc-sinv-757"></a>

### E-ACC-SINV-757 · Select the browser balance currency

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

When calculating outstanding, returns first refresh paid totals. Then skip returns, positive document statuses and Sales Invoices whose company strictly equals the represented company. Round grand total, advances and write-off in place at their field precisions. Select nonzero rounded total or grand total in each currency. If debtor and invoice currencies agree subtract advances and write-off from the document total at grand total precision. Otherwise round the selected base total at base grand precision, deduct advances and base write-off and round there again. Round paid and convert it at base paid precision before refreshing payment fields.

**Conditions**

- Only draft nonreturns outside same-company Sales Invoices reach the balance calculation.

**Formula**

Amount due equals selected total less advances less the corresponding write-off at the selected grand total precision.

**Evidence** [pos_invoice.js L188–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L188-L218) `<module>`; [sales_invoice.js L548–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L548-L556) `<module>`; [pos_payment.js L474–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L474-L483) `<module>`; [taxes_and_totals.js L1171–1218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1171-L1218) `<module>`; [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `<module>`; [model.js L818–831](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/model.js#L818-L831) `<module>`

---

<a id="e-acc-sinv-758"></a>

### E-ACC-SINV-758 · Initialize one default browser payment

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

From the amount due deduct active nonzero redemption, dividing it by the conversion rate only when debtor and invoice currencies agree. Round that difference at base grand precision. Only for POS with numeric default payment enabled and an omitted or truthy update option, put a positive remainder on the first default tender. When debtor and invoice currencies agree multiply by rate for base, otherwise divide by rate for document currency. Round each at its own row precision. Clear other row amounts only while the invoice paid amount is truthy, including all rows when none qualifies.

**Conditions**

- The browser balance pass reached payment calculation. Defaulting requires POS, an enabled preference and no explicit suppression.

**Settings**

- The profile default payment flag supplies the form preference.

**Formula**

Default payment basis equals amount due less any qualifying redemption in the same currency.

**Evidence** [taxes_and_totals.js L1219–1231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1219-L1231) `<module>`; [taxes_and_totals.js L1312–1350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1312-L1350) `<module>`; [pos_invoice.js L124–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L124-L137) `<module>`; [sales_invoice.js L635–648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L635-L648) `<module>`; [pos_invoice.py L813–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L813-L821) `POSInvoice.set_missing_values`

---

<a id="e-acc-sinv-759"></a>

### E-ACC-SINV-759 · Sum browser payments and redemption

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

Start both sums at zero. On POS write each tender amount times the exchange rate at row base precision and accumulate original amounts and these rounded base values. Outside POS clear tenders only on nonreturns and do not sum them. With redemption enabled and a nonzero loyalty amount, add that amount to base and its quotient by the rate rounded at paid precision to the document sum. Store both sums rounded independently at their respective paid precisions.

**Conditions**

- A return refresh or a qualifying browser balance recalculation requests paid amounts.

**Formula**

Base paid equals the rounded sum of individually converted and rounded tenders plus active base redemption, rounded at base paid precision.

**Evidence** [taxes_and_totals.js L63–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L63-L70) `<module>`; [taxes_and_totals.js L1180–1188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1180-L1188) `<module>`; [taxes_and_totals.js L1219–1231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1219-L1231) `<module>`; [taxes_and_totals.js L1352–1378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1352-L1378) `<module>`; [pos_invoice.js L203–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L203-L208) `<module>`; [sales_invoice.js L670–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L670-L675) `<module>`

---

<a id="e-acc-sinv-760"></a>

### E-ACC-SINV-760 · Determine browser change and outstanding

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

Clear both change amounts. Only on a nonreturn with at least one Cash row and paid exceeding the selected document total, subtract each selected total from its corresponding paid amount and round independently at the two change precisions. Each total prefers nonzero rounded total then grand total. Use document paid and change when party and invoice currencies match, otherwise base paid and change. Round the resulting signed outstanding at outstanding precision without a zero floor.

**Conditions**

- Draft nonreturns reaching the change stage of balance calculation. Cash and excess payment are both needed for change.

**Formula**

Outstanding equals amount due after advances and write-off less numeric paid plus numeric change.

**Evidence** [taxes_and_totals.js L1180–1209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1180-L1209) `<module>`; [taxes_and_totals.js L1229–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1229-L1244) `<module>`; [taxes_and_totals.js L1380–1406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1380-L1406) `<module>`; [pos_payment.js L474–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L474-L483) `<module>`

---

<a id="e-acc-sinv-761"></a>

### E-ACC-SINV-761 · Apply the browser automatic write-off

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

When automatic write-off is active set write-off to signed outstanding rounded at write-off precision. Convert that rounded amount at the invoice rate and round at base write-off precision. Recalculate outstanding suppressing default payment assignment. With the flag off the pass changes nothing.

**Conditions**

- The write-off pass requires automatic write-off.

**Formula**

Base write-off equals rounded document write-off times conversion rate, rounded at base write-off precision.

**Evidence** [taxes_and_totals.js L1408–1421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1408-L1421) `<module>`; [taxes_and_totals.js L1312–1322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1312-L1322) `<module>`; [pos_invoice.js L210–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L210-L218) `<module>`; [sales_invoice.js L548–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L548-L556) `<module>`

---

<a id="e-acc-sinv-762"></a>

### E-ACC-SINV-762 · Redistribute browser refund tenders

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

During POS return totals convert advances by dividing by the invoice rate if party and invoice currencies differ. At grand total precision compare the rounded sum of tender amounts to the rounded obligation. Keep all rows untouched on equality. Otherwise if a linked invoice returns exactly one payment row, assign the entire obligation to every matching mode and zero the rest. In all other cases assign it to each marked default and zero every other row. Refresh after replacement and calculate paid even on equality.

**Conditions**

- The invoice includes payment and is a return. There is no document-status test in this branch.

**Formula**

Obligation equals nonzero rounded total or grand total less converted advances and write-off, rounded at grand total precision.

**Evidence** [taxes_and_totals.js L50–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L50-L70) `<module>`; [taxes_and_totals.js L1246–1309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1246-L1309) `<module>`; [pos_invoice.js L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L132-L138) `<module>`; [sales_invoice.js L641–648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L641-L648) `<module>`

---

<a id="e-acc-sinv-763"></a>

### E-ACC-SINV-763 · Read original refund modes

`integration` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

For a linked return whose tenders require redistribution, resolve parent type from a payment child by original invoice name alone. No result returns an empty list. Allow only POS Invoice or Sales Invoice with named document access. Return every matching mode and amount filtered by parent name alone without sorting or deduplication. Two rows of the same mode still prevent single-row treatment. The invoice forms enter this path when recalculating taxes and totals for a payment-inclusive return.

**Conditions**

- A linked return has a tender mismatch.

**Refused when**

- An unsupported payment parent type is refused as invalid.
- Missing permission on the resolved invoice blocks the lookup.

**Evidence** [taxes_and_totals.js L1270–1299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1270-L1299) `<module>`; [sales_and_purchase_return.py L1892–1892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1892-L1892) `<module>`; [sales_and_purchase_return.py L1895–1909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1895-L1909) `<module>`; [pos_invoice.js L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L132-L138) `<module>`; [sales_invoice.js L641–648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L641-L648) `<module>`; [taxes_and_totals.js L50–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L50-L70) `<module>`

---

<a id="e-acc-sinv-764"></a>

### E-ACC-SINV-764 · Import only accessible unbilled time

`integration` · trigger `client` · applies to Sales Invoice · confidence high

Return no rows without accessible timesheets. Join permitted sheets to submitted, billable Timesheet details with null or blank invoice. Accept blank or null projects and accessible projects only. A supplied project or sheet narrows to an exact match. A supplied customer also accepts unassigned sheets. With both dates filter by inclusive start-date range, ignoring a single bound. Return log identity, sheet, start, end, hours, amount, activity, description, sheet currency and project name by ascending start time without an explicit result limit.

**Conditions**

- Project time is requested from Sales Invoice.

**Evidence** [sales_invoice.js L1057–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L1057-L1101) `<module>`; [timesheet.py L485–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L485-L540) `get_projectwise_timesheet_data`

---

<a id="e-acc-sinv-765"></a>

### E-ACC-SINV-765 · Resolve time billing exchange rates

`integration` · trigger `client` · applies to Sales Invoice · confidence high

The time requests omit date and side. A missing currency returns no value, and equal valid currencies return one. Use today for the missing date. Search by currency pair through today inclusive, ordering by date and name descending and taking one. If stale rates are disallowed, require a date strictly after today less the configured days. Use a found direct rate even if zero. Otherwise invert a truthy reverse rate under the same filters. Disabled exchange service then gives zero, otherwise proceed to peg and provider lookup.

**Conditions**

- The time conversion asks for an exchange rate.

**Settings**

- Accounts Settings allows stale rates by default and defaults the age to one day. Currency Exchange Settings defaults to enabled.

**Refused when**

- Reject an unknown currency or a nonstring supplied as a currency.
- A date that cannot be resolved prevents rate selection.

**Evidence** [sales_invoice.js L1130–1145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L1130-L1145) `<module>`; [timesheet.py L572–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L572-L576) `get_timesheet_detail_rate`; [utils.py L101–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L101-L137) `get_exchange_rate`; [utils.py L66–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L66-L97) `get_stored_exchange_rate`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [accounts_settings.json L201–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L201-L216) `<module>`; [currency_exchange_settings.json L85–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.json#L85-L90) `<module>`

---

<a id="e-acc-sinv-766"></a>

### E-ACC-SINV-766 · Apply currency pegs to time conversion

`calculation` · trigger `client` · applies to Sales Invoice · confidence high

When enabled after stored rates fail, map Pegged Currencies details by source to base and numeric ratio. For a shared base return target ratio divided by source ratio. For two different bases recursively resolve the base pair for the date and multiply that cross rate by the same ratio quotient, falling through if unavailable. With only source pegged to target return its ratio, and with only target pegged to source return the reciprocal target ratio. Only a truthy result bypasses the provider path.

**Conditions**

- No usable stored rate exists, exchange service is active and implicit pegs are enabled.

**Settings**

- The Accounts Settings option for implicit pegged exchange defaults off.

**Formula**

For two mapped currencies use target ratio times base exchange rate divided by source ratio.

**Evidence** [utils.py L18–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L18-L32) `get_pegged_currencies`; [utils.py L35–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L35-L63) `get_pegged_rate`; [utils.py L136–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L136-L145) `get_exchange_rate`; [accounts_settings.json L601–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L601-L608) `<module>`; [sales_invoice.js L1130–1137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L1130-L1137) `<module>`

---

<a id="e-acc-sinv-767"></a>

### E-ACC-SINV-767 · Use a cached or remote exchange quote

`integration` · trigger `client` · applies to Sales Invoice · confidence high

After stored rates and any pegs fail use a cache keyed by date and original pair. On a falsy hit require a system user, substitute mapped bases where available, format configured parameters and a URL with quoted values, and request with configured timeout or ten seconds. Follow configured result keys through the JSON response. Reject boolean, nonfinite and nonpositive quotes and cache the numeric result for 21600 seconds. Recheck finite positivity even for cached values, multiply by any target ratio and divide by any source ratio. Propagate permission failures, otherwise log failures in this path, suggest manual rate creation and return zero.

**Conditions**

- Exchange service is active with no usable stored or peg result. Only cache misses contact the provider.

**Refused when**

- A user outside system users cannot fetch a fresh external quote.
- A boolean provider value fails conversion and leads to manual rate advice.
- An invalid numeric provider value triggers manual rate advice.
- An invalid cached numeric rate triggers manual rate advice.

**Evidence** [sales_invoice.js L1130–1137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L1130-L1137) `<module>`; [utils.py L136–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L136-L210) `get_exchange_rate`; [utils.py L213–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L213-L218) `format_ces_api`

---

<a id="e-acc-sinv-768"></a>

### E-ACC-SINV-768 · Identify serials reserved by receipts

`integration` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

Require POS Invoice read and warehouse select rights. Select nonempty serial text for the item and warehouse on submitted receipt items joined to submitted receipts, regardless of consolidation, without ordering or a limit. Split at commas and line breaks, trimming and omitting blanks. Retain sale occurrences and remove one matching occurrence per returned serial. For new cart lines compare the supplied serial value as a whole against this list.

**Conditions**

- New cart rows with a supplied serial and POS Invoice automatic serial requests check reservation.

**Refused when**

- Missing receipt read rights prevent checking reservations.
- An absent or inaccessible warehouse prevents selection.
- A supplied value found on the reserved list is refused as already used.

**Evidence** [serial_no.py L240–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L240-L278) `get_pos_reserved_serial_nos`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [__init__.py L216–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L216-L232) `_is_permitted`; [pos_controller.js L775–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L775-L781) `<module>`; [pos_controller.js L921–934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L921-L934) `<module>`

---

<a id="e-acc-sinv-769"></a>

### E-ACC-SINV-769 · Select available serial numbers

`integration` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

Require warehouse select permission. Restrict to item and warehouse, optionally to the supplied batch list or single batch. Only for POS Invoice exclude the serials reserved by receipts. With a posting date require batch expiry on or after that date, substituting 4000-12-31 for missing expiry including an unmatched batch. Select by ascending creation time, limiting to requested quantity or one if falsy, then sort the selected names alphabetically before returning them.

**Conditions**

- Automatic serial selection supplies no explicit exclusion list.

**Refused when**

- An absent or inaccessible warehouse prevents automatic selection.

**Evidence** [pos_item_details.js L460–478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L460-L478) `<module>`; [serial_no.py L202–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L202-L236) `auto_fetch_serial_number`; [serial_no.py L281–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L281-L312) `fetch_serial_numbers`; [__init__.py L216–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L216-L232) `_is_permitted`

---

<a id="e-acc-sinv-770"></a>

### E-ACC-SINV-770 · Find outbound batches for checkout

`integration` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

Require item select rights and, for a supplied warehouse, warehouse select rights. Without a warehouse use all permitted warehouses, returning nothing for an empty set. Search direct stock lines and bundle entries separately for the item on uncancelled stock lines, enabled batches, allowed stock warehouses and substring matches on batch name or configured search fields. Accept a null expiry or expiry on or after posting date or today. The client omits posting time so no stock posting cutoff applies. Group by batch and respective line or bundle warehouse, retaining nonzero sums and using the requested offset and a fixed limit of 300 per query without ordering.

**Conditions**

- Checkout requests batch choices without inward or expired-batch options.

**Refused when**

- Lack of item select rights prevents batch selection.
- A supplied inaccessible warehouse prevents batch selection.

**Evidence** [pos_item_details.js L339–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L339-L352) `<module>`; [queries.py L548–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L548-L573) `get_batch_no`; [queries.py L612–668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L612-L668) `get_batches_from_stock_ledger_entries`; [queries.py L671–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L671-L732) `get_batches_from_serial_and_batch_bundle`; [__init__.py L216–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L216-L232) `_is_permitted`

---

<a id="e-acc-sinv-771"></a>

### E-ACC-SINV-771 · Combine checkout batch balances

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

Process the direct ledger results first and then bundle results. Sum quantities by batch across returned groups while retaining first-seen metadata including manufacturing and expiry displays and search fields. Return positive totals in encounter order. This request does not include empty batches.

**Conditions**

- The outbound batch picker combines two separately paged results.

**Formula**

Available batch quantity equals the sum of returned direct actual quantities and bundle quantities by batch.

**Evidence** [pos_item_details.js L339–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L339-L352) `<module>`; [queries.py L565–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L565-L573) `get_batch_no`; [queries.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L595-L609) `get_filterd_batches`; [queries.py L618–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L618-L635) `get_batches_from_stock_ledger_entries`; [queries.py L648–660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L648-L660) `get_batches_from_stock_ledger_entries`; [queries.py L678–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L678-L698) `get_batches_from_serial_and_batch_bundle`; [queries.py L712–723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L712-L723) `get_batches_from_serial_and_batch_bundle`

---

<a id="e-acc-sinv-772"></a>

### E-ACC-SINV-772 · Filter transaction units at checkout

`integration` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

By default page through enabled accessible units matching the name substring. With item-based filtering, require a visible exact item, otherwise return no options. Start with its stock unit at factor one. Read Item conversion details by row index for the item and its template. Apply positive template factors only when stock units agree, then positive item factors, with later values replacing earlier ones. Return unit and factor pairs matching case-insensitive substring in map order, sliced by offset and page size.

**Conditions**

- The item editor requests units for its current item.

**Settings**

- Stock Settings `allow_uom_with_conversion_rate_defined_in_item` defaults off.

**Evidence** [pos_item_details.js L354–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L354-L371) `<module>`; [queries.py L1268–1286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1268-L1286) `get_item_uom_query`; [item.py L1842–1855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1842-L1855) `get_allowed_uoms`; [item.py L1858–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1858-L1875) `get_uom_conversions`; [stock_settings.json L473–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L473-L479) `<module>`

---

<a id="e-acc-sinv-773"></a>

### E-ACC-SINV-773 · Update cart descriptions during rendering

`integration` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

Resolve the document row by name. For populated descriptions containing an opening division tag extract text or on failure strip division tags and compress repeated spaces. Assign the result of shortening to a limit of 45 back to the row even for ordinary text. Show both amount and rate only if both are truthy and strictly unequal, otherwise show rate alone. Quantity displays zero for a falsy value.

**Conditions**

- Rendering a cart row can mutate the live description.

**Porting notes**

- Avoid assuming rendering leaves stored form data untouched.

**Evidence** [pos_item_cart.js L588–601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L588-L601) `<module>`; [pos_item_cart.js L652–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L652-L689) `<module>`

---

<a id="e-acc-sinv-774"></a>

### E-ACC-SINV-774 · Synchronize checkout tender controls

`integration` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

A paid amount change on either invoice refreshes totals and rebuilds the visible modes, while a loyalty amount change replaces its formatted display in document currency. A payment child amount change writes the amount to the corresponding existing control when different. Identify controls by replacing runs of spaces with underscores, retaining only letters, numbers, underscores and hyphens, dropping leading characters before a letter or underscore and lowercasing. Distinct names can resolve to one key.

**Conditions**

- The payment interface receives a paid, loyalty or child amount event.

**Evidence** [pos_payment.js L299–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L299-L323) `<module>`; [pos_payment.js L347–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L347-L355) `<module>`; [pos_payment.js L505–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L505-L566) `<module>`; [pos_payment.js L721–727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_payment.js#L721-L727) `<module>`

---

<a id="e-acc-sinv-775"></a>

### E-ACC-SINV-775 · POS Closing Entry list status

`state` · trigger `client` · applies to POS Closing Entry · confidence high

Filter by exact stored status when using the list indicator. Draft, Failed and Cancelled are red, Submitted is blue and Queued is orange. Other statuses have no color mapping here.

**Conditions**

- The document list renders a status indicator.

**Evidence** [pos_closing_entry_list.js L5–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry_list.js#L5-L20) `<module>`

---

<a id="e-acc-sinv-776"></a>

### E-ACC-SINV-776 · POS Opening Entry list status

`state` · trigger `client` · applies to POS Opening Entry · confidence high

Filter by exact stored status when using the list indicator. Draft and Cancelled are red, Open is orange and Closed is green. Other statuses have no color mapping here.

**Conditions**

- The document list renders a status indicator.

**Evidence** [pos_opening_entry_list.js L5–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry_list.js#L5-L20) `<module>`

---

<a id="e-acc-sinv-777"></a>

### E-ACC-SINV-777 · POS Invoice list status

`state` · trigger `client` · applies to POS Invoice · confidence high

Filter by exact stored status when using the list indicator. Draft and Overdue are red, Paid and Consolidated green, Partly Paid yellow, Submitted blue, Unpaid orange and Return dark gray. Discounted debt keeps its corresponding color. Show grand total at the right. Other statuses have no color mapping here.

**Conditions**

- The document list renders a status indicator.

**Evidence** [pos_invoice_list.js L5–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice_list.js#L5-L33) `<module>`

---

<a id="e-acc-sinv-778"></a>

### E-ACC-SINV-778 · Sales Invoice list status

`state` · trigger `client` · applies to Sales Invoice · confidence high

Filter by exact stored status when using the list indicator. Draft and Overdue are red, Paid green, Unpaid orange, Partly Paid yellow, Return and Credit Note Issued gray and Internal Transfer dark gray. Discounted debt keeps its corresponding color. Show grand total at the right. Other statuses have no color mapping here.

**Conditions**

- The document list renders a status indicator.

**Evidence** [sales_invoice_list.js L5–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice_list.js#L5-L33) `<module>`

---

<a id="e-acc-sinv-779"></a>

### E-ACC-SINV-779 · Reconcile old packing rows

`state` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

Index existing rows by parent product, component and saved parent line. On new documents use linked packed row instead of the parent key or a blank key. Keep unlinked new-document groups only when counts equal the required occurrences. Reset the table if no prior document exists or if the ordered item key and code pairs changed. For each enabled bundle fetch components by ascending index, taking one old row per occurrence with a matching location preferred, or append a new row. Reappend reused rows on reset, clearing index and, on new invoices, name. Assign the source packed link, set reservation on new documents or newly added rows when requested and remove unused pick-linked rows on a nonreset pass.

**Conditions**

- Stock update equals one outside subcontracting and updates after submission. The component belongs to an enabled bundle.

**Evidence** [pos_invoice.py L239–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L239-L239) `POSInvoice.validate`; [sales_invoice.py L431–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L431-L431) `SalesInvoice.validate`; [sales_invoice.py L1653–1659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1653-L1659) `SalesInvoice.update_packing_list`; [packed_item.py L81–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L81-L145) `make_packing_list`; [packed_item.py L184–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L184-L223) `is_product_bundle`; [packed_item.py L226–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L226-L267) `reset_packing_list`; [packed_item.py L270–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L270-L330) `add_packed_item_row`; [packed_item.py L347–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L347-L363) `is_packed_from`; [packed_item.py L485–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L485-L501) `get_linked_packed_item`

---

<a id="e-acc-sinv-780"></a>

### E-ACC-SINV-780 · Match component occurrences to the source

`calculation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

Use the order detail for a sale or the original same-type item key for a return. Join packed rows by source parent type and detail to the corresponding item and sort by packed index. Compute original packed quantity per stock unit, using zero for a false source stock quantity. For each component take the first unconsumed source occurrence matching parent and component. On returns group delivered rows sharing an order packed key, falling back to their own name, and include every row of the matching occurrence. With no match use the component alone.

**Conditions**

- Stock update equals one outside subcontracting and updates after submission. The component belongs to an enabled bundle.

**Formula**

Source ratio equals packed quantity divided by source stock quantity, or zero.

**Evidence** [pos_invoice.py L239–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L239-L239) `POSInvoice.validate`; [sales_invoice.py L431–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L431-L431) `SalesInvoice.validate`; [sales_invoice.py L1653–1659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1653-L1659) `SalesInvoice.update_packing_list`; [packed_item.py L81–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L81-L145) `make_packing_list`; [packed_item.py L147–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L147-L154) `get_bundle_components`; [packed_item.py L476–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L476-L569) `get_order_packed_items`

---

<a id="e-acc-sinv-781"></a>

### E-ACC-SINV-781 · Compute packed component quantities

`calculation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

Load the first matching item with a left join to its company defaults. Store parent code and key or index, component code, name and stock unit, parent factor and supplier-delivery flag. Fill a blank description from the component. Multiply the bundle definition quantity by the component conversion factor, using one for missing or stock unit and for a false conversion result. Use a truthy source ratio instead if the computed ratio times original stock quantity rounded at packed precision differs from the stored source quantity. Multiply the chosen ratio by signed parent stock and round at packed quantity precision.

**Conditions**

- Stock update equals one outside subcontracting and updates after submission. The component belongs to an enabled bundle.

**Formula**

Component stock equals the selected units per bundle stock unit times parent stock, rounded at packed quantity precision.

**Evidence** [pos_invoice.py L239–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L239-L239) `POSInvoice.validate`; [sales_invoice.py L431–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L431-L431) `SalesInvoice.validate`; [sales_invoice.py L1653–1659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1653-L1659) `SalesInvoice.update_packing_list`; [packed_item.py L81–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L81-L145) `make_packing_list`; [packed_item.py L366–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L366-L434) `get_packed_item_details`; [packed_item.py L504–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L504-L538) `get_packed_items_of_order_rows`

**Tests cited** `TestSalesInvoice.test_bin_details_of_packed_item`

---

<a id="e-acc-sinv-782"></a>

### E-ACC-SINV-782 · Allocate returns of split components

`calculation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

For each component occurrence delivered across multiple packed rows, initialize previous returns to the absolute sum of submitted packed quantities grouped by original packed link. Multiply the sum of source ratios by negative signed parent stock and round at packed precision. Consume remaining delivered amounts in source order, rounding capacity and each residual at packed precision. Assign residual to the last positive allocation, or the first row when none was positive. Set unselected quantities to zero, negate selected quantities after rounding and increase the used amounts for subsequent return rows.

**Conditions**

- Stock update equals one outside subcontracting and updates after submission. A return component has multiple linked packed rows.

**Formula**

Available per source row equals original packed quantity less previously returned amount at packed precision.

**Evidence** [pos_invoice.py L239–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L239-L239) `POSInvoice.validate`; [sales_invoice.py L431–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L431-L431) `SalesInvoice.validate`; [sales_invoice.py L1653–1659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1653-L1659) `SalesInvoice.update_packing_list`; [packed_item.py L81–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L81-L145) `make_packing_list`; [packed_item.py L547–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L547-L569) `get_component_order_rows`; [packed_item.py L636–699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L636-L699) `allocate_qty`

---

<a id="e-acc-sinv-783"></a>

### E-ACC-SINV-783 · Source packed warehouses and quantities

`state` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

On nonreturns take the linked order warehouse if reserved or the packed warehouse is blank. Unless reserved on a nonreturn, follow a changed parent warehouse when the packed warehouse still equals the old one. If blank use a populated parent warehouse for POS, stock items or absent defaults, otherwise the company item default. Fill a missing target from the parent, clear reservation on nonstock items and copy actual and projected quantities from the first matching bin or zero. Copy the separate serial and batch field preference.

**Conditions**

- Stock update equals one outside subcontracting and updates after submission. The component belongs to an enabled bundle.

**Settings**

- Stock Settings `use_serial_batch_fields` defaults on.

**Evidence** [pos_invoice.py L239–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L239-L239) `POSInvoice.validate`; [sales_invoice.py L431–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L431-L431) `SalesInvoice.validate`; [sales_invoice.py L1653–1659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1653-L1659) `SalesInvoice.update_packing_list`; [packed_item.py L81–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L81-L145) `make_packing_list`; [packed_item.py L366–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L366-L384) `get_packed_item_details`; [packed_item.py L436–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L436-L474) `update_packed_item_stock_data`; [packed_item.py L764–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L764-L771) `get_packed_item_bin_qty`; [stock_settings.json L411–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L411-L416) `<module>`

**Tests cited** `TestSalesInvoice.test_bin_details_of_packed_item`

---

<a id="e-acc-sinv-784"></a>

### E-ACC-SINV-784 · Allocate packed pick locations

`calculation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

Select pick rows by pick list, component, order item and any source packed key, descending by quantity. Move locations matching existing rows first, by shared case-insensitive serial or equal warehouse and batch treating absent batch as blank. Consume positive amounts up to picked less delivered at pick delivered precision, rounding remaining demand at packed precision. Put any residual on the last used location or the first if none was used. With no pick rows keep a single ordinary component. Each location overrides quantity at packed precision, warehouse and batch. Drop old serials on location mismatch, top up from pending serials excluding already kept numbers case-insensitively and slice to integer quantity. Top up only if the retained list is short and pick serials exist. For a pick with no delivered quantity use all pick serials as candidates. Otherwise remove delivered numbers case-insensitively and limit candidates to the integer picked quantity less delivered, floored at zero after conversion. Find deliveries by joining packed rows on parent, type and item detail to submitted Delivery Note Item and Sales Invoice Item rows for the pick list and order detail, requiring stock update on the invoice. Group by detail, component, warehouse, batch and serial text and combine serials per location treating missing batches as blank.

**Conditions**

- Stock update equals one outside subcontracting and updates after submission. An item references a pick list.

**Formula**

Each initial allocation is the lesser of remaining demand and rounded undelivered picks. The residual is added after allocation.

**Evidence** [pos_invoice.py L239–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L239-L239) `POSInvoice.validate`; [sales_invoice.py L431–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L431-L431) `SalesInvoice.validate`; [sales_invoice.py L1653–1659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1653-L1659) `SalesInvoice.update_packing_list`; [packed_item.py L81–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L81-L145) `make_packing_list`; [packed_item.py L347–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L347-L355) `is_packed_from`; [packed_item.py L593–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L593-L652) `get_pick_list_locations`; [packed_item.py L701–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L701-L737) `update_packed_item_with_pick_list_info`; [pick_list.py L2151–2161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2151-L2161) `get_pending_serial_nos`; [pick_list.py L2598–2650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2598-L2650) `get_delivered_bundle_component_qty`

---

<a id="e-acc-sinv-785"></a>

### E-ACC-SINV-785 · Price components and optionally reset bundle prices

`calculation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

Keep a truthy packed rate. Otherwise request a rate using the row, company, selling list, currencies, exchange rates and fallback transaction date, falling back to item valuation then zero. With editable component rates, no linked return and nonzero parent quantity, sum component rate times packed quantity divided by transaction quantity per parent code and detail. A nonzero changed sum replaces parent rate and sets amount to rate times quantity without explicit rounding. Zero the margin input and both discounts. If any parent changed recalculate taxes, totals and total in words.

**Conditions**

- Stock update equals one outside subcontracting and updates after submission. The component belongs to an enabled bundle.

**Settings**

- Selling Settings `editable_bundle_item_rates` defaults off.

**Formula**

Parent rate equals the sum of each packed extended price divided by parent transaction quantity.

**Evidence** [pos_invoice.py L239–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L239-L239) `POSInvoice.validate`; [sales_invoice.py L431–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L431-L431) `SalesInvoice.validate`; [sales_invoice.py L1653–1659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1653-L1659) `SalesInvoice.update_packing_list`; [packed_item.py L81–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L81-L145) `make_packing_list`; [packed_item.py L739–761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L739-L761) `update_packed_item_price_data`; [packed_item.py L775–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L775-L806) `update_product_bundle_rate`; [selling_settings.json L205–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L205-L211) `<module>`

---

<a id="e-acc-sinv-786"></a>

### E-ACC-SINV-786 · Classify internal transfers

`validation` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice, POS Invoice, Sales Order, Delivery Note, Purchase Invoice, Purchase Receipt, Purchase Order · confidence high

For a Sales Invoice, Sales Order or Delivery Note require both an internal customer and equality between represented and document company. Use the internal supplier flag for Purchase Invoice, Purchase Order and Purchase Receipt with the same equality requirement. Other types, including POS Invoice, fail the test.

**Conditions**

- The server decides whether a movement is internal.

**Evidence** [sales_invoice.py L2051–2057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2051-L2057) `SalesInvoice.make_customer_gl_entry`; [sales_invoice.py L2111–2115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2111-L2115) `SalesInvoice.make_internal_transfer_gl_entries`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

**Tests cited** `TestSalesInvoice.test_internal_transfer_gl_entry`

---

<a id="e-acc-sinv-787"></a>

### E-ACC-SINV-787 · Check standalone return serial ownership

`validation` · trigger `on_submit` · applies to Sales Invoice · confidence high

After creating bundles, gather populated bundle names from regular lines only. Look up populated serials from their entries and then serial records with a customer set. Skip absent bundles, serials or assignments. Reject the first assigned serial whose customer differs, without an explicit ordering or limit.

**Conditions**

- The invoice updates stock and is a return without a source voucher.

**Refused when**

- A serial assigned to a different customer must be returned for that customer.

**Evidence** [sales_invoice.py L586–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L595) `SalesInvoice.on_submit`; [selling_controller.py L129–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L129-L159) `SellingController.validate_standalone_serial_nos_customer`

---

<a id="e-acc-sinv-788"></a>

### E-ACC-SINV-788 · Prepare stock ledger lines

`state` · trigger `on_submit, on_cancel` · applies to Sales Invoice · confidence high

First group populated order detail keys by order. Reject cancelled orders and, outside returns, closed orders before requesting their reserved quantity updates. Rebuild packed bundles. Cache enabled product bundle membership by item. For a bundle take only components matching both parent key and product, using packed quantity, packed warehouse or parent warehouse, component target, rate and tracking but the parent voucher detail, project and zero valuation flag. Otherwise use item stock quantity and its own warehouse, target and tracking. Keep only stock items with nonzero numeric movement and replace a zero or missing conversion factor by item conversion or one.

**Conditions**

- Sales Invoice stock update equals one. Both submission and cancellation qualify.

**Refused when**

- A cancelled order, or a closed order on a nonreturn, blocks its reserved quantity update.

**Evidence** [sales_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L599) `SalesInvoice.on_submit`; [sales_invoice.py L754–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L754-L762) `SalesInvoice.on_cancel`; [selling_controller.py L862–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L893) `SellingController.update_stock_ledger`; [selling_controller.py L525–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L525-L610) `SellingController.get_item_list`; [selling_controller.py L661–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L661-L682) `SellingController.update_reserved_qty`; [selling_controller.py L895–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L895-L897) `SellingController.posts_stock_ledger_entry`

**Tests cited** `TestSalesInvoice.test_credit_note_returns_packed_serial_and_batch_items`

---

<a id="e-acc-sinv-789"></a>

### E-ACC-SINV-789 · Order source and destination movements

`posting` · trigger `on_submit, on_cancel` · applies to Sales Invoice · confidence high

Append a source entry only for a populated warehouse and a destination only for a populated target. Source comes first on sale submission or return cancellation and last otherwise. Before cancellation inversion, negate source units and retain destination units at stock ledger actual quantity precision, subject to the standalone quantity calculation for ordinary unbundled returns. Carry the posting clock, fiscal year, stock unit, item, company, voucher, parent detail, dimensions and row or header project. On cancellation also pass populated separate serial and batch fields.

**Conditions**

- Sales Invoice stock update equals one. Both submission and cancellation qualify.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Target on a sale or source on a return, where present | Source on a sale or target on a return, where present | Signed stock units by source and target. Ordinary unbundled returns can be limited to remaining posted units. | Invert quantities before submitting cancellation rows and refresh reservations after accounting reversal. |

**Evidence** [sales_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L599) `SalesInvoice.on_submit`; [sales_invoice.py L754–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L754-L762) `SalesInvoice.on_cancel`; [selling_controller.py L862–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L893) `SellingController.update_stock_ledger`; [selling_controller.py L895–969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L895-L969) `SellingController.posts_stock_ledger_entry`; [selling_controller.py L1712–1714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1712-L1714) `get_ledger_qty`; [stock_controller.py L1567–1602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1567-L1602) `StockController.get_sl_entries`; [stock_ledger.py L290–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L290-L307) `make_sl_entries`

**Tests cited** `TestSalesInvoice.test_serialized`, `TestSalesInvoice.test_serialized_cancel`

---

<a id="e-acc-sinv-790"></a>

### E-ACC-SINV-790 · Supply rates and tracking on transfers

`state` · trigger `on_submit, on_cancel` · applies to Sales Invoice · confidence high

Source takes the incoming rate and a return recalculation flag. On nonreturns with target mark dependence on the row itself. For internal transfers ignore the source bundle on cancellation, recovering a missing bundle by detail and source warehouse alone. On a submitted internal return convert an existing source bundle into an inward package. A submitted sale assigns target incoming rate with recalculation and makes an inward target package for a populated bundle. A submitted return assigns target outgoing rate from incoming and marks dependence on the row if a source exists.

**Conditions**

- Sales Invoice stock update equals one. Both submission and cancellation qualify.

**Evidence** [sales_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L599) `SalesInvoice.on_submit`; [sales_invoice.py L754–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L754-L762) `SalesInvoice.on_cancel`; [selling_controller.py L862–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L893) `SellingController.update_stock_ledger`; [selling_controller.py L899–930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L899-L930) `SellingController.get_sle_for_source_warehouse`; [selling_controller.py L947–970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L947-L970) `SellingController.get_sle_for_target_warehouse`; [stock_controller.py L1567–1590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1567-L1590) `StockController.get_sl_entries`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

**Tests cited** `TestSalesInvoice.test_internal_transfer_gl_entry`

---

<a id="e-acc-sinv-791"></a>

### E-ACC-SINV-791 · Cap ordinary returned stock by the original movement

`calculation` · trigger `on_submit` · applies to Sales Invoice · confidence high

For an unbundled return line without target or packed type, use the original invoice item key. Read submitted original and other linked rows excluding this return from the linked set. Across their warehouses and those of earlier matching rows, sum active ledger actual units by detail. Without a link or posted original use quantity times factor rounded at row stock precision. Otherwise start with the negative total of the grouped movements rounded at stock precision and floored at zero. Separately accumulate unrounded quantity times factor for rows that update stock.

**Conditions**

- Sales Invoice stock update equals one. The submitted return row has no bundle or target and is not a packed component.

**Formula**

Opening posted remainder equals the greater of zero and the rounded negation of the sum of active warehouse movements.

**Evidence** [sales_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L599) `SalesInvoice.on_submit`; [sales_invoice.py L754–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L754-L762) `SalesInvoice.on_cancel`; [selling_controller.py L862–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L893) `SellingController.update_stock_ledger`; [selling_controller.py L932–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L932-L945) `SellingController.get_source_warehouse_ledger_qty`; [stock_controller.py L1449–1462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1449-L1462) `StockController.get_return_stock_qty`; [stock_controller.py L1479–1542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1479-L1542) `StockController.get_row_left_to_return`; [stock_controller.py L1563–1566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1563-L1566) `StockController.get_stock_qty_sign`; [accounts_controller.py L1839–1842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1842) `AccountsController.is_stock_receipt`; [buying_controller.py L2257–2273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2273) `get_stock_qty`; [sales_and_purchase_return.py L27–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L27-L33) `<module>`; [sales_and_purchase_return.py L580–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L580-L582) `get_return_reference_field`

---

<a id="e-acc-sinv-792"></a>

### E-ACC-SINV-792 · Consume remaining return units in line order

`calculation` · trigger `on_submit, on_cancel` · applies to Sales Invoice · confidence high

Replay earlier rows sharing the original with a smaller index. Add each signed quantity times factor to the unrounded remainder, even for rows that move no stock. For a posting row, including the current one, if this remainder rounds nonpositive take the entire negative posted remainder. Otherwise take the greater of the signed converted quantity rounded at stock precision and negative posted remainder. Add that take to posted remainder and round at stock precision. On cancellation use the negative of a matching positive active movement by detail and source warehouse, defaulting to zero.

**Conditions**

- Sales Invoice stock update equals one. Ordinary unbundled return lines lack a target. Replay requires a submitted return with original stock movement.

**Formula**

Source units before cancellation inversion equal the negative of the signed quantity taken.

**Evidence** [sales_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L599) `SalesInvoice.on_submit`; [sales_invoice.py L754–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L754-L762) `SalesInvoice.on_cancel`; [selling_controller.py L862–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L893) `SellingController.update_stock_ledger`; [selling_controller.py L932–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L932-L945) `SellingController.get_source_warehouse_ledger_qty`; [stock_controller.py L1449–1477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1449-L1477) `StockController.get_return_stock_qty`; [stock_controller.py L1513–1557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1513-L1557) `StockController.get_row_left_to_return`; [stock_controller.py L1563–1566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1563-L1566) `StockController.get_stock_qty_sign`; [accounts_controller.py L1839–1842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1842) `AccountsController.is_stock_receipt`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

---

<a id="e-acc-sinv-793"></a>

### E-ACC-SINV-793 · Submit or reverse stock movements

`posting` · trigger `on_submit, on_cancel` · applies to Sales Invoice · confidence high

For a nonempty batch check stock closing and standard cost dates and mark affected closings outdated. On cancellation look up one submitted valuation repost for this voucher with recreation off. In Progress prevents cancellation. Mark a queued repost Skipped and cancel it bypassing permissions. Flag active voucher entries cancelled with user and timestamp. Negate each movement, filling a missing outgoing rate on negative or incoming rate on positive movements from the latest created entry for item, voucher type, number and detail, clearing the opposite rate when filling. Use the absolute value difference per unit or zero if no row or zero quantity, without filtering warehouse or cancellation state. The same rate filling also runs on submission for any movement that arrives without the rate, where it takes the latest entry already posted for that voucher row, or zero.

**Conditions**

- Sales Invoice stock update equals one. Both submission and cancellation qualify.

**Refused when**

- A valuation repost still in progress prevents cancellation until it finishes.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Target on a sale or source on a return, where present | Source on a sale or target on a return, where present | Signed stock units by source and target. Ordinary unbundled returns can be limited to remaining posted units. | Invert quantities before submitting cancellation rows and refresh reservations after accounting reversal. |

**Evidence** [sales_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L599) `SalesInvoice.on_submit`; [sales_invoice.py L754–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L754-L762) `SalesInvoice.on_cancel`; [selling_controller.py L862–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L893) `SellingController.update_stock_ledger`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_ledger.py L275–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L275-L308) `make_sl_entries`; [stock_ledger.py L401–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L401-L435) `validate_cancellation`; [utils.py L761–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L761-L773) `get_incoming_outgoing_rate_for_cancel`; [stock_ledger.py L290–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L290-L304) `make_sl_entries`

**Tests cited** `TestSalesInvoice.test_serialized_cancel`

---

<a id="e-acc-sinv-794"></a>

### E-ACC-SINV-794 · Post movements and refresh stock balances

`posting` · trigger `on_submit, on_cancel` · applies to Sales Invoice · confidence high

Skip zero movements. Submit each remaining stock row ignoring permissions and deferring future dimension checks. For a stock item obtain or create its warehouse bin, read reserved stock, repost the voucher movement and update bin quantities. Warn on a nonstock item instead. Check future dimension balances after the batch and invalidate the future-entry cache. After the ledger call update batch quantities and check batch reservations.

**Conditions**

- Sales Invoice stock update equals one. Both submission and cancellation qualify.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Target on a sale or source on a return, where present | Source on a sale or target on a return, where present | Signed stock units by source and target. Ordinary unbundled returns can be limited to remaining posted units. | Invert quantities before submitting cancellation rows and refresh reservations after accounting reversal. |

**Evidence** [sales_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L599) `SalesInvoice.on_submit`; [sales_invoice.py L754–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L754-L762) `SalesInvoice.on_cancel`; [selling_controller.py L862–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L893) `SellingController.update_stock_ledger`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_ledger.py L284–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L284-L350) `make_sl_entries`; [stock_ledger.py L438–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L438-L448) `make_entry`

**Tests cited** `TestSalesInvoice.test_serialized`

---

<a id="e-acc-sinv-795"></a>

### E-ACC-SINV-795 · Match reservations to delivery rows

`state` · trigger `on_submit, on_cancel` · applies to Sales Invoice · confidence high

Skip returns. Replace parents having packed rows with matched components for reservation processing. Prefer the explicit source packed key, otherwise consume the first matching parent product and component in source index order. Copy the order and use the order packed key as detail. On submit, for each linked order and detail select submitted Sales Order reservations for that order, detail and warehouse with delivered below reserved, ordered by descending reservation basis then creation. Share a pool of stock quantity or fallback quantity, bundle serials and summed absolute quantities by batch across matches. Without a bundle split separate serials and use absolute movement for the separate batch.

**Conditions**

- Sales Invoice stock update equals one. Reservation delivery updates skip returns and unlinked lines.

**Evidence** [sales_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L599) `SalesInvoice.on_submit`; [sales_invoice.py L754–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L754-L762) `SalesInvoice.on_cancel`; [selling_controller.py L862–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L893) `SellingController.update_stock_ledger`; [selling_controller.py L1222–1279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1222-L1279) `SellingController.update_stock_reservation_entries`; [selling_controller.py L1659–1685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1659-L1685) `get_delivered_serial_batch_for_reservation`; [packed_item.py L476–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L476-L484) `get_order_packed_items`; [packed_item.py L491–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L491-L545) `get_packed_item_link_field`; [packed_item.py L572–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L572-L590) `get_order_packed_item_pairs`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

---

<a id="e-acc-sinv-796"></a>

### E-ACC-SINV-796 · Consume order reservations on submission

`calculation` · trigger `on_submit` · applies to Sales Invoice · confidence high

Process reservations until the row pool is nonpositive. For serials set each matching undelivered child to one and consume that serial once. For batch entries with positive available allocation use the lesser of available batch and pending child quantity. Close the child fully when the shortfall rounded to nine places is strictly below one serial and batch quantity precision unit. Consume only the unadjusted quantity from both pools. For quantity reservations take the lesser of undelivered and remaining row quantity. Persist changed children and increment each processed reservation, update its status, bin and voucher reserved quantity, leaving voucher modification time unchanged.

**Conditions**

- Sales Invoice stock update equals one. The submit action on a nonreturn has matching submitted order reservations.

**Formula**

Batch shortfall equals child quantity less delivered less the unadjusted allocation. Only the reservation receives the rounding increment.

**Evidence** [sales_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L599) `SalesInvoice.on_submit`; [sales_invoice.py L754–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L754-L762) `SalesInvoice.on_cancel`; [selling_controller.py L862–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L893) `SellingController.update_stock_ledger`; [selling_controller.py L1230–1320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1230-L1320) `SellingController.update_stock_reservation_entries`; [stock_reservation_entry.py L1393–1397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1393-L1397) `get_qty_up_to_rounding`

**Tests cited** `TestSalesInvoice.test_update_stock_restricted_to_reserved_produced_serial_nos`

---

<a id="e-acc-sinv-797"></a>

### E-ACC-SINV-797 · Restore order reservations on cancellation

`state` · trigger `on_cancel` · applies to Sales Invoice · confidence high

Group nonreturn cancellation lines by order, detail and warehouse. For those details count stock from other submitted nonreturn delivery notes and stock-updating sales invoices, excluding this invoice. By detail and warehouse accumulate stock and bundle serials and absolute batch quantities. Load submitted order reservations in creation order for that order, detail and warehouse in Partially Delivered, Delivered, Partially Used or Closed status. For each row release matching tracked quantities free of other deliveries, then quantity reservations oldest first, then tracked quantities without that protection. For nonpacked rows also release positive delivered excess over other deliveries at reservation delivered precision from quantity reservations. Persist changed reservations and refresh statuses, bin and voucher reserved quantities without changing voucher modification time.

**Conditions**

- Sales Invoice stock update equals one. The cancellation action has nonreturn lines naming both order and detail.

**Evidence** [sales_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L599) `SalesInvoice.on_submit`; [sales_invoice.py L754–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L754-L762) `SalesInvoice.on_cancel`; [selling_controller.py L862–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L893) `SellingController.update_stock_ledger`; [selling_controller.py L1222–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1222-L1244) `SellingController.update_stock_reservation_entries`; [selling_controller.py L1322–1377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1322-L1377) `SellingController.update_stock_reservation_entries`; [selling_controller.py L1535–1593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1535-L1593) `give_back_stock_reservations`; [selling_controller.py L1632–1639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1632-L1639) `give_back_qty`

---

<a id="e-acc-sinv-798"></a>

### E-ACC-SINV-798 · Release serial and batch shares

`state` · trigger `on_cancel` · applies to Sales Invoice · confidence high

For each cancelled row start with stock quantity or fallback quantity and fresh copies of other deliveries’ holdings. Derive serials and absolute batch totals from the bundle or separate fields. For each tracked child subtract held delivery, consuming each held serial once and each held batch up to the delivered quantity. Round remaining row demand at serial and batch quantity precision. Release a matching free serial once with at least one unit left. Release a positive batch quantity up to the least of free, matching batch and remaining demand. For both holding and releasing, close a shortfall rounded to nine decimals strictly below one precision unit. Decrement child and parent delivered totals by the adjusted release, but consume only the unadjusted amount of the cancelled row.

**Conditions**

- Sales Invoice stock update equals one. A nonreturn cancellation reaches a tracked reservation. On the final pass held quantities are zero.

**Evidence** [sales_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L599) `SalesInvoice.on_submit`; [sales_invoice.py L754–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L754-L762) `SalesInvoice.on_cancel`; [selling_controller.py L862–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L893) `SellingController.update_stock_ledger`; [selling_controller.py L1322–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1322-L1334) `SellingController.update_stock_reservation_entries`; [selling_controller.py L1576–1685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1576-L1685) `give_back_row_qty`; [stock_reservation_entry.py L1393–1397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1393-L1397) `get_qty_up_to_rounding`

---

<a id="e-acc-sinv-799"></a>

### E-ACC-SINV-799 · Protect serials reserved for production

`validation` · trigger `on_submit` · applies to Sales Invoice · confidence high

After posting, for nonreturns with stock reservation enabled gather lines with both order and detail whose order detail requires produced serials. Get distinct detail and nonnull serial pairs on submitted Sales Order reservations based on Serial and Batch, including delivered entries. Read saved invoice item bundle links and their populated serials. Use separate serials only for lines without a saved bundle. Refuse a line with no reservations or any supplied serial outside its detail’s set. With a nonempty reservation set an empty supplied list alone does not fail.

**Conditions**

- Sales Invoice stock update equals one. On submission, stock reservation is enabled and an ordinary sale has flagged order details.

**Settings**

- Stock Settings `enable_stock_reservation` defaults off.

**Refused when**

- No reserved serial for the detail requires reservation against its order first.
- Unreserved serials are identified and the user must use those reserved for the order.

**Evidence** [sales_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L599) `SalesInvoice.on_submit`; [sales_invoice.py L754–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L754-L762) `SalesInvoice.on_cancel`; [selling_controller.py L862–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L893) `SellingController.update_stock_ledger`; [selling_controller.py L1151–1220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1151-L1220) `SellingController.validate_produced_serial_nos_against_reservation`; [stock_reservation_entry.py L1223–1247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1223-L1247) `get_sre_reserved_serial_nos_for_voucher_detail_nos`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [stock_settings.json L329–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L329-L335) `<module>`

**Tests cited** `TestSalesInvoice.test_update_stock_restricted_to_reserved_produced_serial_nos`

---

<a id="e-acc-sinv-800"></a>

### E-ACC-SINV-800 · Protect other orders’ reserved batches

`validation` · trigger `on_submit, on_cancel` · applies to Sales Invoice · confidence high

With reservation enabled group nonblank batches in submitted voucher bundles by batch, warehouse and detail. For net negative pairs at serial and batch quantity precision take order names shared by every outward detail, using parent orders for packed rows. For each pair sum quantity less delivered across submitted reservation children excluding those order names. Ignore nonpositive rounded totals. From the later of now and posting timestamp take the lowest batch balance including the starting quantity and every subsequent active stock movement grouped by timestamp and voucher type and number, ordered by timestamp then earliest creation. Refuse if this minimum rounds below reserved at that precision, identifying distinct vouchers with positive remaining allocations.

**Conditions**

- Sales Invoice stock update equals one. Reservation is enabled and a net outward batch and warehouse pair remains.

**Settings**

- Stock Settings `enable_stock_reservation` defaults off.

**Refused when**

- Insufficient current or future batch quantity for other reservations blocks the voucher and identifies the conflicting batch, warehouse and reservations.

**Evidence** [sales_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L599) `SalesInvoice.on_submit`; [sales_invoice.py L754–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L754-L762) `SalesInvoice.on_cancel`; [selling_controller.py L862–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L893) `SellingController.update_stock_ledger`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_controller.py L1849–1936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1849-L1936) `StockController.validate_reserved_batches`; [stock_controller.py L1938–1986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1938-L1986) `StockController.get_outward_batch_rows`; [stock_controller.py L3717–3749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3717-L3749) `get_lowest_batch_qty_after`; [stock_settings.json L329–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L329-L335) `<module>`

---

<a id="e-acc-sinv-801"></a>

### E-ACC-SINV-801 · Choose inventory accounts by item or warehouse

`state` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

When item-based accounting is enabled, combine maps for populated item and packed tables, resolving an inventory account and currency by item, then group, then brand defaults for this company. A missing mapping fails. Otherwise use warehouse accounts, falling back from the selected row warehouse field to the corresponding header field. Build a company map in ascending tree boundary order, caching resolved accounts with currencies except for test refreshes. Prefer the warehouse account, then its mapped parent or the nearest same-company enclosing warehouse with a populated account when no map is available. Next use company inventory default, then the sole company nongroup Stock account. Retry unmapped warehouses individually and reject unresolved company leaves.

**Conditions**

- The Sales Invoice updates stock and the company uses perpetual inventory.

**Settings**

- Company `enable_item_wise_inventory_account` defaults off.

**Refused when**

- A missing item inventory mapping requires an item, group or brand default.
- An unresolved company leaf warehouse needs its own account or company default.

**Evidence** [sales_invoice.py L2196–2198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2196-L2198) `SalesInvoice.make_item_gl_entries`; [stock_controller.py L1011–1035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1011-L1035) `StockController.get_gl_entries`; [stock_controller.py L302–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L302-L315) `StockController.get_item_wise_inventory_account_map`; [stock_controller.py L327–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L374) `StockController.get_inventory_account_dict`; [stock_controller.py L3644–3687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3644-L3687) `get_item_wise_inventory_account_map`; [__init__.py L19–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L19-L64) `get_warehouse_account_map`; [__init__.py L67–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L114) `get_warehouse_account`; [company.json L1014–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1014-L1020) `<module>`

---

<a id="e-acc-sinv-802"></a>

### E-ACC-SINV-802 · Post inventory value by invoice detail

`posting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

Group all uncancelled stock rows of this voucher type and name by voucher detail, without ordering. Iterate regular invoice items and skip missing groups. For each resolved stock account require the item expense account to be profit and loss and require a center even when target inventory replaces expense. Debit inventory by the signed stock value difference rounded at ledger account debit precision and debit target inventory or expense by its negative. Use the row center and prefer stock entry project, then item, then invoice. Prefer row opening flag, header flag, then No. Collect warehouses with no resolved account and refuse those with a company before processing the stock ledger map for accounting.

**Conditions**

- The Sales Invoice updates stock and the company uses perpetual inventory.

**Refused when**

- A missing expense account requires an account on the indicated item.
- An expense account outside profit and loss is refused.
- A missing cost center must be supplied for that expense item.
- A company warehouse remaining without an account requires inventory account setup.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Inventory for a gain in value, expense or destination for a loss | Expense or destination for a gain in value, inventory for a loss | Per stock ledger row, round signed value difference at ledger account debit precision. | Reverse with the invoice. |

**Evidence** [sales_invoice.py L2196–2198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2196-L2198) `SalesInvoice.make_item_gl_entries`; [stock_controller.py L1011–1035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1011-L1035) `StockController.get_gl_entries`; [stock_controller.py L1036–1083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1036-L1083) `StockController.get_gl_entries`; [stock_controller.py L1137–1151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1137-L1151) `StockController.get_gl_entries`; [stock_controller.py L1234–1237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1234-L1237) `StockController.get_debit_field_precision`; [stock_controller.py L1258–1266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1258-L1266) `StockController.get_voucher_details`; [stock_controller.py L1292–1322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1292-L1322) `StockController.get_stock_ledger_details`; [stock_controller.py L1324–1360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1324-L1360) `StockController.check_expense_account`

**Tests cited** `TestSalesInvoice.test_pos_gl_entry_with_perpetual_inventory`, `TestSalesInvoice.test_sales_invoice_gl_entry_with_perpetual_inventory_non_stock_item`

---

<a id="e-acc-sinv-803"></a>

### E-ACC-SINV-803 · Book internal inventory transfer differences

`posting` · trigger `called-by:SalesInvoice.get_gl_entries` · applies to Sales Invoice · confidence high

Accumulate numeric stock value differences before individual rounding by invoice item for movements with inventory accounts. On internal customer transfers only, if the absolute sum strictly exceeds one ledger account debit precision unit, debit the company default expense account and credit the target inventory account by this signed sum. Supply the target account currency on the expense leg. Use item center, item or header project and item or header opening flag defaulted to No.

**Conditions**

- The Sales Invoice updates stock and the company uses perpetual inventory.

**Refused when**

- A residual requiring an entry cannot post without the company default expense account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Company default expense | Target inventory | Signed unrounded sum of stock value differences on this detail. | Reverse with the voucher. |

**Evidence** [sales_invoice.py L2196–2198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2196-L2198) `SalesInvoice.make_item_gl_entries`; [stock_controller.py L1011–1035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1011-L1035) `StockController.get_gl_entries`; [stock_controller.py L1084–1136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1084-L1136) `StockController.get_gl_entries`; [stock_controller.py L1234–1237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1234-L1237) `StockController.get_debit_field_precision`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

**Tests cited** `TestSalesInvoice.test_internal_transfer_gl_entry`

---

<a id="e-acc-sinv-804"></a>

### E-ACC-SINV-804 · Reuse only the undelivered part of a pick bundle

`defaulting` · trigger `validate` · applies to Sales Invoice · confidence high

For each qualifying invoice item look up one tracking bundle by item, Pick List voucher and pick row, without an explicit order or status restriction. Leave the line alone on a miss. Duplicate a match as outward for the item and warehouse without saving yet. Find submitted Delivery Note Item, Sales Invoice Item and Stock Entry Detail rows for that pick row and read entries from active submitted outward bundles by those detail names. Remove serial entries with an exact delivered serial match. Total absolute delivered quantities by populated batch for entries without serials. For each copied nonserial entry deduct the lesser of its absolute quantity and remaining batch consumption from both, round its balance at entry quantity precision and remove zeros. Save the copy and attach its name to the invoice line.

**Conditions**

- The stock flag is truthy, defaulting on if absent. The item uses no separate tracking fields, references a pick list and pick row and has no bundle yet.

**Evidence** [sales_invoice.py L428–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L428-L431) `SalesInvoice.validate`; [selling_controller.py L1403–1434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1403-L1434) `SellingController.set_serial_and_batch_bundle_from_pick_list`; [selling_controller.py L1444–1466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1444-L1466) `remove_delivered_entries`; [pick_list.py L2164–2202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2164-L2202) `get_moved_entries`

---

<a id="e-acc-sinv-805"></a>

### E-ACC-SINV-805 · Check capacity against net receipts

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

Outside consolidation, with stock updates on, probe for one enabled Putaway Rule and skip when none exists. Subtract signed stock quantity at the source and add it at any target. For bundles use matching detail and parent product components with packed quantities, falling back to the parent source warehouse. Ignore blank warehouses and keep only positive totals by item and warehouse after rounding at stock capacity precision. Query enabled rules by the item and warehouse sets and recheck exact pairs. Require Item read access to take the last active stock balance through the current date and time for that pair, descending by posting timestamp then creation, defaulting to zero. Subtract it from capacity, floor at zero and round at the same precision. Reject receipts strictly above that space.

**Conditions**

- Stock updates are enabled and the invoice is unconsolidated. Only enabled rules matching positive rounded net receipts apply.

**Refused when**

- Missing Item read permission prevents the balance lookup.
- Excess receipt identifies quantity, product, warehouse and space, requesting a quantity or rule change.

**Evidence** [sales_invoice.py L431–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L431-L434) `SalesInvoice.validate`; [stock_controller.py L2399–2402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2399-L2402) `StockController.validate_putaway_capacity`; [selling_controller.py L852–860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L852-L860) `SellingController.get_stock_movements`; [selling_controller.py L525–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L525-L581) `SellingController.get_item_list`; [putaway_rule.py L533–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L533-L578) `validate_putaway_capacity`; [putaway_rule.py L122–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L122-L128) `_get_available_putaway_capacity`; [utils.py L136–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L136-L163) `_get_stock_balance`; [utils.py L180–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L180-L180) `_get_stock_balance`; [utils.py L207–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L207-L208) `_get_stock_balance`; [stock_ledger.py L2829–2847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2847) `get_previous_sle`; [stock_ledger.py L2850–2876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2876) `get_stock_ledger_entries`; [stock_ledger.py L2897–2930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2930) `get_stock_ledger_entries`

---

<a id="e-acc-sinv-806"></a>

### E-ACC-SINV-806 · Lock existing stock bins before lifecycle callbacks

`state` · trigger `before_submit, before_cancel` · applies to Sales Invoice, POS Invoice · confidence high

Before inherited save callbacks on submission or cancellation gather distinct nonblank item and warehouse pairs. For regular, packed, supplied and stock rows prefer the raw material code, then the item code. Pair each with all header warehouse defaults and supplier, rejected, from and to warehouses and its own warehouse, source, target, rejected and from fields. Query existing bin names using the sorted pairs, then lock matching bins in name order. Skip empty inputs and empty results. Only MariaDB overrides lock waiting with the integer site timeout or 600 if falsy.

**Conditions**

- Sales Invoice has a truthy stock flag and is submitting or cancelling. POS Invoice always skips locking here.

**Settings**

- Site option `bin_lock_wait_timeout` overrides the MariaDB wait.

**Evidence** [sales_invoice.py L584–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L584-L599) `SalesInvoice.on_submit`; [sales_invoice.py L754–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L754-L762) `SalesInvoice.on_cancel`; [pos_invoice.py L247–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L247-L248) `POSInvoice.on_submit`; [stock_controller.py L115–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L115-L132) `<module>`; [stock_controller.py L2404–2430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2404-L2430) `StockController.run_before_save_methods`; [utils.py L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L23-L23) `<module>`; [utils.py L331–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L331-L356) `lock_bins`

---

<a id="e-acc-sinv-807"></a>

### E-ACC-SINV-807 · Decide whether inventory needs reposting

`state` · trigger `on_submit, on_cancel` · applies to Sales Invoice · confidence high

Cancellation skips reposting when no stock ledger row exists for this invoice type and name and otherwise forces it. On submission fetch all invoice stock pairs in creation order, including cancelled rows. Bypass cached future results and count active rows per matching pair under a different voucher number after the invoice timestamp, including ties created after the earliest invoice stock row when available. MariaDB forces the item, warehouse, posting timestamp and creation index and locks the result. Repost for any matching group. Otherwise examine active negative movements of this invoice. Repost only if an item and warehouse pair repeats and at least one negative movement has a queue unequal to the serialized empty list, even on a different pair.

**Conditions**

- The stock update flag equals 1 on submission or cancellation.
- The invoice caller supplies no force override. Only cancellation forces a repost for an existing stock voucher.

**Evidence** [sales_invoice.py L614–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L614-L617) `SalesInvoice.on_submit`; [sales_invoice.py L761–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L761-L765) `SalesInvoice.on_cancel`; [stock_controller.py L2432–2454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2432-L2454) `StockController.repost_future_sle_and_gle`; [stock_controller.py L3076–3103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3076-L3103) `repost_required_for_queue`; [stock_controller.py L3197–3249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3197-L3249) `future_sle_exists`; [stock_controller.py L3280–3312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3280-L3312) `get_voucher_sle_creation`

---

<a id="e-acc-sinv-808"></a>

### E-ACC-SINV-808 · Dispatch inventory valuation requests

`state` · trigger `on_submit, on_cancel` · applies to Sales Invoice · confidence high

If item-based reposting is off, save and submit a transaction request with invoice type, name, date, time and company. Otherwise read all voucher stock rows grouped by item and warehouse, ordered by creation with no cancellation filter. Submit at most one item and warehouse request per pair with its returned posting date and time, excluding Standard Cost pairs without a later qualifying reconciliation under [E-ACC-SINV-809](/kb/rules/e-acc-sinv-7/#e-acc-sinv-809). Resolve valuation from the item then company, using Stock Settings or FIFO for the fallback only in the absence of a company. Ignore links and permissions, skip unchanged entries and leave the landed cost flag off. The forced submitted-voucher accounting fallback cannot run on this invoice path because only cancellation forces it.

**Conditions**

- The stock update flag equals 1 on submission or cancellation.
- [E-ACC-SINV-807](/kb/rules/e-acc-sinv-7/#e-acc-sinv-807) requires a repost. The setting selects the scope and Standard Cost can suppress individual pairs.

**Settings**

- Stock Reposting Settings `item_based_reposting` defaults on.

**Evidence** [sales_invoice.py L614–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L614-L617) `SalesInvoice.on_submit`; [sales_invoice.py L761–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L761-L765) `SalesInvoice.on_cancel`; [stock_controller.py L2432–2465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2432-L2465) `StockController.repost_future_sle_and_gle`; [stock_controller.py L3315–3335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3315-L3335) `create_repost_item_valuation_entry`; [stock_controller.py L3337–3384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3337-L3384) `create_item_wise_repost_entries`; [stock_ledger.py L724–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L724-L741) `get_items_to_be_repost`; [utils.py L580–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L590) `get_valuation_method`; [stock_reposting_settings.json L63–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.json#L63-L68) `<module>`

---

<a id="e-acc-sinv-809"></a>

### E-ACC-SINV-809 · Find a later count for a standard cost item

`state` · trigger `on_submit, on_cancel` · applies to Sales Invoice · confidence high

For this item and warehouse choose the first active Stock Reconciliation with another voucher number ordered by posting timestamp then creation. Require a later timestamp or a tie with later creation, allowing any tie if creation is absent. On MariaDB force the item, warehouse, posting timestamp and creation index and lock for update. If that first count has a batch number or batch indicator, repeat the search restricted to rows with the indicator off and null or blank batch because the grouped invoice data supplies neither a batch nor a bundle. An empty result suppresses this pair’s repost.

**Conditions**

- The stock update flag equals 1 on submission or cancellation.
- The invoice needs item-based reposting and the item uses Standard Cost.

**Evidence** [sales_invoice.py L614–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L614-L617) `SalesInvoice.on_submit`; [sales_invoice.py L761–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L761-L765) `SalesInvoice.on_cancel`; [stock_controller.py L2432–2465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2432-L2465) `StockController.repost_future_sle_and_gle`; [stock_controller.py L3337–3368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3337-L3368) `create_item_wise_repost_entries`; [stock_ledger.py L724–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L724-L741) `get_items_to_be_repost`; [stock_ledger.py L3357–3370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3357-L3370) `get_next_reco_datetime_condition`; [stock_ledger.py L3373–3412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3373-L3412) `get_next_stock_reco`; [stock_ledger.py L3415–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3415-L3450) `is_batch_reco`

---

<a id="e-acc-sinv-810"></a>

### E-ACC-SINV-810 · Allocate delivered component quantities back to picks

`state` · trigger `on_submit, on_cancel` · applies to Sales Invoice · confidence high

Refresh each distinct pick list named on invoice items. Group locations referencing a product bundle detail by order item, component, warehouse and batch or blank. Sum packed quantities and collect lowercased delivered serials from submitted delivery note and stock-updating sales invoice items for this pick and order detail, joining by parent, parent type and detail and grouping also by serial text. Give each location the size of its distinct case-insensitive serial intersection. Floor the remaining delivered quantity at zero. In location order add the lesser of the remainder and picked quantity less that location’s serial allocation, reducing the remainder accordingly. Round both old and new quantities at location delivered precision and bulk write only differences without updating modification time. With no bundle locations skip this allocation and its delivery percentage refresh.

**Conditions**

- The stock update flag equals 1 on submission or cancellation.
- A populated item pick reference identifies a pick list with component locations.

**Evidence** [sales_invoice.py L614–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L614-L617) `SalesInvoice.on_submit`; [sales_invoice.py L761–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L761-L765) `SalesInvoice.on_cancel`; [selling_controller.py L1436–1441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1436-L1441) `SellingController.update_pick_list_status`; [pick_list.py L1218–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1218-L1224) `update_pick_list_status`; [pick_list.py L1112–1148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1112-L1148) `PickList.update_bundle_delivered_qty`; [pick_list.py L1150–1164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1150-L1164) `PickList`; [pick_list.py L2598–2650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2598-L2650) `get_delivered_bundle_component_qty`

---

<a id="e-acc-sinv-811"></a>

### E-ACC-SINV-811 · Recalculate delivery progress on component picks

`calculation` · trigger `on_submit, on_cancel` · applies to Sales Invoice · confidence high

After component allocation read all pick rows by parent name and type. Divide the sum of absolute delivered quantities each capped at absolute picked quantity by total absolute picked quantity, multiplying by 100. Round to 6 places using native rounding or use zero for a zero denominator. Below 0.001 set Not Delivered, from 99.999999 set Fully Delivered and otherwise set Partly Delivered. Persist the calculated percentage without snapping it to full and store the delivery status without changing the modification time.

**Conditions**

- The stock update flag equals 1 on submission or cancellation.
- A referenced pick list has bundle locations, even if every delivered quantity stayed unchanged.

**Formula**

Delivery percentage equals 100 times total capped absolute deliveries divided by total absolute picks, rounded to 6 places or zero when nothing was picked.

**Evidence** [sales_invoice.py L614–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L614-L617) `SalesInvoice.on_submit`; [sales_invoice.py L761–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L761-L765) `SalesInvoice.on_cancel`; [selling_controller.py L1436–1441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1436-L1441) `SellingController.update_pick_list_status`; [pick_list.py L1218–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1218-L1224) `update_pick_list_status`; [pick_list.py L1112–1127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1112-L1127) `PickList.update_bundle_delivered_qty`; [pick_list.py L1145–1148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1145-L1148) `PickList.update_bundle_delivered_qty`; [pick_list.py L1167–1176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1167-L1176) `PickList._set_delivery_status_from_items`; [status_updater.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L12-L12) `<module>`; [status_updater.py L729–752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L729-L752) `StatusUpdater._calculate_target_parent_percentage`; [status_updater.py L761–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L761-L767) `StatusUpdater._determine_status`

---

<a id="e-acc-sinv-812"></a>

### E-ACC-SINV-812 · Set linked pick status after stock accounting

`state` · trigger `on_submit, on_cancel` · applies to Sales Invoice · confidence high

For each distinct pick list on invoice lines write Cancelled first if cancelled. For Delivery use Completed on full delivery or Partly Delivered on partial delivery. For other purposes require a nonzero sum of picks and a positive total transferred to assign a transfer status. Use Completed if each location has transferred at least its pick, otherwise Partially Transferred. If none applies, write Open for a submitted pick or Draft otherwise.

**Conditions**

- The stock update flag equals 1 on submission or cancellation.
- At least one invoice line names the pick list. Cancellation takes priority over delivery and transfer.

**Evidence** [sales_invoice.py L614–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L614-L617) `SalesInvoice.on_submit`; [sales_invoice.py L761–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L761-L765) `SalesInvoice.on_cancel`; [selling_controller.py L1436–1441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1436-L1441) `SellingController.update_pick_list_status`; [pick_list.py L1218–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1218-L1224) `update_pick_list_status`; [pick_list.py L546–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L546-L551) `PickList.update_status`; [pick_list.py L562–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L562-L587) `PickList.get_transfer_status`; [status_updater.py L184–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L184-L195) `<module>`; [status_updater.py L236–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L236-L279) `StatusUpdater.get_status`

---

<a id="e-acc-sinv-813"></a>

### E-ACC-SINV-813 · Refresh work order picks after pick status

`state` · trigger `on_submit, on_cancel` · applies to Sales Invoice · confidence high

When a refreshed pick list names a work order, sum picked less transferred by item across that order’s submitted pick lists, keeping only strictly positive differences. Include rows with no material request detail, a request whose document status differs from submitted or a stopped request. The request lookup is a left join by name. Write the full item sum or zero on every matching required material row, including repeated items, without changing modification time.

**Conditions**

- The stock update flag equals 1 on submission or cancellation.
- A pick list referenced on an invoice line names a work order.

**Evidence** [sales_invoice.py L614–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L614-L617) `SalesInvoice.on_submit`; [sales_invoice.py L761–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L761-L765) `SalesInvoice.on_cancel`; [selling_controller.py L1436–1441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1436-L1441) `SellingController.update_pick_list_status`; [pick_list.py L1218–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1218-L1224) `update_pick_list_status`; [pick_list.py L637–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L637-L641) `PickList.update_picked_qty_in_work_order`; [work_order.py L2615–2648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2615-L2648) `WorkOrder.update_picked_qty_for_required_items`

---

<a id="e-acc-sinv-814"></a>

### E-ACC-SINV-814 · Rebuild project material expense and margin after stock accounting

`calculation` · trigger `on_submit, on_cancel` · applies to Sales Invoice · confidence high

Lock each distinct nonblank header or regular line project for update. Negate the sum of active stock value differences for the project on Stock Entry, Delivery Note and Sales Invoice, excluding Stock Entries for Material Receipt. Add the sum of additional cost plus landed cost voucher amount on project detail rows of submitted Stock Entries excluding Material Receipt. Use numeric sums with zero for empty results, no date cutoff or user readability filter. Deduct material expense, total costing and purchase cost from total billed and calculate margin as a percentage of billed, zero for a falsy denominator. Write material cost and both margins without touching modification time.

**Conditions**

- The stock update flag equals 1 on submission or cancellation.
- There is at least one nonempty project reference.

**Formula**

Consumed material cost equals capitalised costs less signed stock value differences. Percentage margin is 100 times gross margin divided by billed amount when billed is truthy.

**Evidence** [sales_invoice.py L614–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L614-L617) `SalesInvoice.on_submit`; [sales_invoice.py L761–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L761-L765) `SalesInvoice.on_cancel`; [stock_controller.py L2467–2472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2467-L2472) `StockController.update_project_consumed_material_cost`; [project.py L1063–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1063-L1067) `update_consumed_material_cost`; [project.py L213–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L213-L214) `Project.set_consumed_material_cost`; [project.py L393–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L393-L404) `Project.calculate_gross_margin`; [project.py L406–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L406-L415) `Project.db_set_cost`; [queries.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L12-L12) `<module>`; [queries.py L34–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L34-L38) `ProjectCostQueries.__init__`; [queries.py L59–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L59-L60) `ProjectCostQueries.material_cost`; [queries.py L154–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L154-L190) `ProjectCostQueries.stock_value_consumed`; [queries.py L219–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L219-L227) `ProjectCostQueries.keep_readable`; [queries.py L242–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L242-L247) `sum_amount`; [queries.py L259–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L259-L265) `combine`

---

<a id="e-acc-sinv-815"></a>

### E-ACC-SINV-815 · POS Closing Entry · field definitions period_start_date to payment_reconciliation

`data-model` · trigger `document definition` · applies to POS Closing Entry · confidence high

The POS Closing Entry definition declares the following data fields in the group running from `period_start_date` to `payment_reconciliation`. They are `period_start_date` (date and time, mandatory, read-only); `period_end_date` (date and time, mandatory); `posting_date` (date, mandatory); `company` (link to Company, mandatory, read-only); `pos_profile` (link to POS Profile, mandatory, read-only); `user` (link to User, mandatory, read-only); `payment_reconciliation` (table of POS Closing Entry Detail rows).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_closing_entry.json L43–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L43-L59) `<module>`; [pos_closing_entry.json L64–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L64-L71) `<module>`; [pos_closing_entry.json L77–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L77-L86) `<module>`; [pos_closing_entry.json L91–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L91-L110) `<module>`; [pos_closing_entry.json L116–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L116-L121) `<module>`; [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`

---

<a id="e-acc-sinv-816"></a>

### E-ACC-SINV-816 · POS Closing Entry · field definitions grand_total to status

`data-model` · trigger `document definition` · applies to POS Closing Entry · confidence high

The POS Closing Entry definition declares the following data fields in the group running from `grand_total` to `status`. They are `grand_total` (currency amount, read-only); `net_total` (currency amount, read-only); `total_quantity` (decimal number, read-only); `taxes` (table of POS Closing Entry Taxes rows, read-only); `amended_from` (link to POS Closing Entry, read-only); `pos_opening_entry` (link to POS Opening Entry, mandatory); `status` (choice of `Draft`, `Submitted`, `Queued`, `Failed`, `Cancelled`, read-only, hidden).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_closing_entry.json L128–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L128-L147) `<module>`; [pos_closing_entry.json L152–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L152-L158) `<module>`; [pos_closing_entry.json L168–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L168-L195) `<module>`; [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`

---

<a id="e-acc-sinv-817"></a>

### E-ACC-SINV-817 · POS Closing Entry · field definitions error_message to total_taxes_and_charges

`data-model` · trigger `document definition` · applies to POS Closing Entry · confidence high

The POS Closing Entry definition declares the following data fields in the group running from `error_message` to `total_taxes_and_charges`. They are `error_message` (short multi-line text, read-only); `posting_time` (time, mandatory); `pos_invoices` (table of POS Invoice Reference rows, read-only); `sales_invoices` (table of Sales Invoice Reference rows, read-only); `total_taxes_and_charges` (currency amount, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_closing_entry.json L209–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L209-L239) `<module>`; [pos_closing_entry.json L250–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L250-L255) `<module>`; [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`

---

<a id="e-acc-sinv-818"></a>

### E-ACC-SINV-818 · POS Closing Entry Detail · field definitions mode_of_payment to closing_amount

`data-model` · trigger `document definition` · applies to POS Closing Entry Detail · confidence high

The POS Closing Entry Detail definition declares the following data fields in the group running from `mode_of_payment` to `closing_amount`. They are `mode_of_payment` (link to Mode of Payment, mandatory); `expected_amount` (currency amount in company currency, read-only); `difference` (currency amount in company currency, read-only); `opening_amount` (currency amount in company currency, mandatory, read-only); `closing_amount` (currency amount in company currency, mandatory).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_closing_entry_detail.json L15–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_detail/pos_closing_entry_detail.json#L15-L56) `<module>`; [pos_closing_entry_detail.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_detail/pos_closing_entry_detail.py#L8-L9) `<module>`

---

<a id="e-acc-sinv-819"></a>

### E-ACC-SINV-819 · POS Closing Entry Taxes · field definitions amount to account_head

`data-model` · trigger `document definition` · applies to POS Closing Entry Taxes · confidence high

The POS Closing Entry Taxes definition declares the following data fields in the group running from `amount` to `account_head`. They are `amount` (currency amount, read-only); `account_head` (link to Account, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_closing_entry_taxes.json L12–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_taxes/pos_closing_entry_taxes.json#L12-L26) `<module>`; [pos_closing_entry_taxes.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry_taxes/pos_closing_entry_taxes.py#L8-L9) `<module>`

---

<a id="e-acc-sinv-820"></a>

### E-ACC-SINV-820 · POS Customer Group · field definitions customer_group

`data-model` · trigger `document definition` · applies to POS Customer Group · confidence high

The POS Customer Group definition declares the following data fields in the group running from `customer_group`. They are `customer_group` (link to Customer Group, mandatory).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_customer_group.json L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_customer_group/pos_customer_group.json#L11-L18) `<module>`; [pos_customer_group.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_customer_group/pos_customer_group.py#L8-L9) `<module>`

---

<a id="e-acc-sinv-821"></a>

### E-ACC-SINV-821 · POS Field · field definitions fieldname to default_value

`data-model` · trigger `document definition` · applies to POS Field · confidence high

The POS Field definition declares the following data fields in the group running from `fieldname` to `default_value`. They are `fieldname` (selection list with no stored choices); `fieldtype` (text, read-only); `label` (text, read-only); `options` (long text, read-only); `reqd` (yes/no flag); `read_only` (yes/no flag); `default_value` (text).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_field.json L18–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_field/pos_field.json#L18-L56) `<module>`; [pos_field.json L61–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_field/pos_field.json#L61-L65) `<module>`; [pos_field.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_field/pos_field.py#L9-L10) `<module>`

---

<a id="e-acc-sinv-822"></a>

### E-ACC-SINV-822 · POS Invoice · field definitions naming_series to due_date

`data-model` · trigger `document definition` · applies to POS Invoice · confidence high

The POS Invoice definition declares the following data fields in the group running from `naming_series` to `due_date`. They are `naming_series` (choice of `ACC-PSINV-.YYYY.-`, mandatory, set only once); `customer` (link to Customer); `customer_name` (text, read-only, in global search); `tax_id` (text, read-only); `is_pos` (yes/no flag, mandatory, read-only); `pos_profile` (link to POS Profile); `is_return` (yes/no flag); `company` (link to Company, mandatory, remembers the last value chosen); `posting_date` (date, mandatory); `posting_time` (time); `set_posting_time` (yes/no flag); `due_date` (date).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice.json L203–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L203-L273) `<module>`; [pos_invoice.json L279–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L279-L328) `<module>`; [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`

---

<a id="e-acc-sinv-823"></a>

### E-ACC-SINV-823 · POS Invoice · field definitions amended_from to po_date

`data-model` · trigger `document definition` · applies to POS Invoice · confidence high

The POS Invoice definition declares the following data fields in the group running from `amended_from` to `po_date`. They are `amended_from` (link to POS Invoice, read-only); `return_against` (link to POS Invoice, read-only); `update_billed_amount_in_sales_order` (yes/no flag); `project` (link to Project, in global search); `cost_center` (link to Cost Center); `po_no` (text); `po_date` (date).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice.json L329–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L329-L358) `<module>`; [pos_invoice.json L365–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L365-L374) `<module>`; [pos_invoice.json L379–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L379-L384) `<module>`; [pos_invoice.json L392–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L392-L399) `<module>`; [pos_invoice.json L404–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L404-L409) `<module>`; [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`

---

<a id="e-acc-sinv-824"></a>

### E-ACC-SINV-824 · POS Invoice · field definitions customer_address to company_address_display

`data-model` · trigger `document definition` · applies to POS Invoice · confidence high

The POS Invoice definition declares the following data fields in the group running from `customer_address` to `company_address_display`. They are `customer_address` (link to Address); `address_display` (rich text, read-only); `contact_person` (link to Contact, in global search); `contact_display` (short multi-line text, read-only); `contact_mobile` (text of the Phone kind, read-only, hidden); `contact_email` (text of the Email kind, read-only, hidden); `territory` (link to Territory); `shipping_address_name` (link to Address); `shipping_address` (rich text, read-only); `company_address` (link to Address); `company_address_display` (rich text, read-only, hidden).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice.json L415–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L415-L465) `<module>`; [pos_invoice.json L470–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L470-L498) `<module>`; [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`

---

<a id="e-acc-sinv-825"></a>

### E-ACC-SINV-825 · POS Invoice · field definitions currency to set_warehouse

`data-model` · trigger `document definition` · applies to POS Invoice · confidence high

The POS Invoice definition declares the following data fields in the group running from `currency` to `set_warehouse`. They are `currency` (link to Currency, mandatory); `conversion_rate` (decimal number, mandatory, precision 9); `selling_price_list` (link to Price List, mandatory); `price_list_currency` (link to Currency, mandatory, read-only); `plc_conversion_rate` (decimal number, mandatory, precision 9); `ignore_pricing_rule` (yes/no flag, permission level 1); `set_warehouse` (link to Warehouse).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice.json L507–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L507-L527) `<module>`; [pos_invoice.json L533–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L533-L569) `<module>`; [pos_invoice.json L575–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L575-L582) `<module>`; [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`

---

<a id="e-acc-sinv-826"></a>

### E-ACC-SINV-826 · POS Invoice · field definitions update_stock to total_billing_amount

`data-model` · trigger `document definition` · applies to POS Invoice · confidence high

The POS Invoice definition declares the following data fields in the group running from `update_stock` to `total_billing_amount`. They are `update_stock` (yes/no flag); `scan_barcode` (text of the Barcode kind); `items` (table of POS Invoice Item rows, mandatory); `pricing_rules` (table of Pricing Rule Detail rows, read-only); `packed_items` (table of Packed Item rows); `product_bundle_help` (display-only HTML area); `timesheets` (table of Sales Invoice Timesheet rows); `total_billing_amount` (currency amount in document currency, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice.json L590–614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L590-L614) `<module>`; [pos_invoice.json L620–626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L620-L626) `<module>`; [pos_invoice.json L635–648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L635-L648) `<module>`; [pos_invoice.json L656–671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L656-L671) `<module>`; [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`

---

<a id="e-acc-sinv-827"></a>

### E-ACC-SINV-827 · POS Invoice · field definitions total_qty to tax_category

`data-model` · trigger `document definition` · applies to POS Invoice · confidence high

The POS Invoice definition declares the following data fields in the group running from `total_qty` to `tax_category`. They are `total_qty` (decimal number, read-only); `base_total` (currency amount in company currency, read-only); `base_net_total` (currency amount in company currency, mandatory, read-only); `total` (currency amount in document currency, read-only); `net_total` (currency amount in document currency, read-only); `total_net_weight` (decimal number, read-only); `taxes_and_charges` (link to Sales Taxes and Charges Template); `shipping_rule` (link to Shipping Rule); `tax_category` (link to Tax Category).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice.json L676–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L676-L700) `<module>`; [pos_invoice.json L705–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L705-L726) `<module>`; [pos_invoice.json L733–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L733-L741) `<module>`; [pos_invoice.json L746–760](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L746-L760) `<module>`; [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`

---

<a id="e-acc-sinv-828"></a>

### E-ACC-SINV-828 · POS Invoice · field definitions taxes to loyalty_redemption_cost_center

`data-model` · trigger `document definition` · applies to POS Invoice · confidence high

The POS Invoice definition declares the following data fields in the group running from `taxes` to `loyalty_redemption_cost_center`. They are `taxes` (table of Sales Taxes and Charges rows); `other_charges_calculation` (rich text, read-only); `base_total_taxes_and_charges` (currency amount in company currency, read-only); `total_taxes_and_charges` (currency amount in document currency, read-only); `loyalty_points` (integer); `loyalty_amount` (currency amount in company currency, read-only); `redeem_loyalty_points` (yes/no flag); `loyalty_program` (link to Loyalty Program, read-only); `loyalty_redemption_account` (link to Account); `loyalty_redemption_cost_center` (link to Cost Center).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice.json L765–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L765-L772) `<module>`; [pos_invoice.json L779–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L779-L787) `<module>`; [pos_invoice.json L792–801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L792-L801) `<module>`; [pos_invoice.json L806–813](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L806-L813) `<module>`; [pos_invoice.json L820–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L820-L845) `<module>`; [pos_invoice.json L850–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L850-L875) `<module>`; [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`

---

<a id="e-acc-sinv-829"></a>

### E-ACC-SINV-829 · POS Invoice · field definitions apply_discount_on to in_words

`data-model` · trigger `document definition` · applies to POS Invoice · confidence high

The POS Invoice definition declares the following data fields in the group running from `apply_discount_on` to `in_words`. They are `apply_discount_on` (choice of `Grand Total`, `Net Total` or blank); `base_discount_amount` (currency amount in company currency, read-only); `additional_discount_percentage` (decimal number); `discount_amount` (currency amount in document currency); `base_grand_total` (currency amount in company currency, mandatory, read-only); `base_rounding_adjustment` (currency amount in company currency, read-only); `base_rounded_total` (currency amount in company currency, read-only); `base_in_words` (text, read-only); `grand_total` (currency amount in document currency, mandatory, read-only); `rounding_adjustment` (currency amount in document currency, read-only); `rounded_total` (currency amount in document currency, read-only); `in_words` (text, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice.json L883–898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L883-L898) `<module>`; [pos_invoice.json L903–915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L903-L915) `<module>`; [pos_invoice.json L923–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L923-L962) `<module>`; [pos_invoice.json L970–1009](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L970-L1009) `<module>`; [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`

---

<a id="e-acc-sinv-830"></a>

### E-ACC-SINV-830 · POS Invoice · field definitions total_advance to payment_schedule

`data-model` · trigger `document definition` · applies to POS Invoice · confidence high

The POS Invoice definition declares the following data fields in the group running from `total_advance` to `payment_schedule`. They are `total_advance` (currency amount in party account currency, read-only); `outstanding_amount` (currency amount in party account currency, read-only); `allocate_advances_automatically` (yes/no flag); `get_advances` (button); `advances` (table of Sales Invoice Advance rows); `payment_terms_template` (link to Payment Terms Template); `payment_schedule` (table of Payment Schedule rows).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice.json L1010–1030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1010-L1030) `<module>`; [pos_invoice.json L1041–1062](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1041-L1062) `<module>`; [pos_invoice.json L1069–1086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1069-L1086) `<module>`; [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`

---

<a id="e-acc-sinv-831"></a>

### E-ACC-SINV-831 · POS Invoice · field definitions cash_bank_account to account_for_change_amount

`data-model` · trigger `document definition` · applies to POS Invoice · confidence high

The POS Invoice definition declares the following data fields in the group running from `cash_bank_account` to `account_for_change_amount`. They are `cash_bank_account` (link to Account, hidden); `payments` (table of Sales Invoice Payment rows); `base_paid_amount` (currency amount in company currency, read-only); `paid_amount` (currency amount in document currency, read-only); `base_change_amount` (currency amount in company currency, read-only); `change_amount` (currency amount in document currency); `account_for_change_amount` (link to Account).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice.json L1094–1112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1094-L1112) `<module>`; [pos_invoice.json L1117–1125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1117-L1125) `<module>`; [pos_invoice.json L1130–1141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1130-L1141) `<module>`; [pos_invoice.json L1148–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1148-L1157) `<module>`; [pos_invoice.json L1162–1178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1162-L1178) `<module>`; [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`

---

<a id="e-acc-sinv-832"></a>

### E-ACC-SINV-832 · POS Invoice · field definitions write_off_amount to terms

`data-model` · trigger `document definition` · applies to POS Invoice · confidence high

The POS Invoice definition declares the following data fields in the group running from `write_off_amount` to `terms`. They are `write_off_amount` (currency amount in document currency); `base_write_off_amount` (currency amount in company currency, read-only); `write_off_outstanding_amount_automatically` (yes/no flag); `write_off_account` (link to Account); `write_off_cost_center` (link to Cost Center); `tc_name` (link to Terms and Conditions); `terms` (rich text).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice.json L1188–1213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1188-L1213) `<module>`; [pos_invoice.json L1218–1231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1218-L1231) `<module>`; [pos_invoice.json L1239–1254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1239-L1254) `<module>`; [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`

---

<a id="e-acc-sinv-833"></a>

### E-ACC-SINV-833 · POS Invoice · field definitions letter_head to status

`data-model` · trigger `document definition` · applies to POS Invoice · confidence high

The POS Invoice definition declares the following data fields in the group running from `letter_head` to `status`. They are `letter_head` (link to Letter Head); `group_same_items` (yes/no flag); `language` (text, read-only); `select_print_heading` (link to Print Heading); `inter_company_invoice_reference` (link to Purchase Invoice, read-only); `customer_group` (link to Customer Group, hidden); `is_discounted` (yes/no flag, read-only); `status` (choice of `Draft`, `Return`, `Credit Note Issued`, `Consolidated`, `Submitted`, `Paid`, `Partly Paid`, `Unpaid`, `Partly Paid and Discounted`, `Unpaid and Discounted`, `Overdue and Discounted`, `Overdue`, `Cancelled` or blank, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice.json L1261–1285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1261-L1285) `<module>`; [pos_invoice.json L1290–1301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1290-L1301) `<module>`; [pos_invoice.json L1309–1332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1309-L1332) `<module>`; [pos_invoice.json L1338–1348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1338-L1348) `<module>`; [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`

---

<a id="e-acc-sinv-834"></a>

### E-ACC-SINV-834 · POS Invoice · field definitions debit_to to total_commission

`data-model` · trigger `document definition` · applies to POS Invoice · confidence high

The POS Invoice definition declares the following data fields in the group running from `debit_to` to `total_commission`. They are `debit_to` (link to Account, mandatory); `party_account_currency` (link to Currency, read-only, hidden); `is_opening` (choice of `No`, `Yes`); `remarks` (short multi-line text); `sales_partner` (link to Sales Partner); `commission_rate` (decimal number); `total_commission` (currency amount in company currency).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice.json L1358–1388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1358-L1388) `<module>`; [pos_invoice.json L1395–1403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1395-L1403) `<module>`; [pos_invoice.json L1414–1422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1414-L1422) `<module>`; [pos_invoice.json L1430–1446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1430-L1446) `<module>`; [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`

---

<a id="e-acc-sinv-835"></a>

### E-ACC-SINV-835 · POS Invoice · field definitions sales_team to utm_campaign

`data-model` · trigger `document definition` · applies to POS Invoice · confidence high

The POS Invoice definition declares the following data fields in the group running from `sales_team` to `utm_campaign`. They are `sales_team` (table of Sales Team rows); `from_date` (date); `to_date` (date); `auto_repeat` (link to Auto Repeat, read-only); `update_auto_repeat_reference` (button); `against_income_account` (short multi-line text, hidden); `consolidated_invoice` (link to Sales Invoice, read-only); `coupon_code` (link to Coupon Code); `amount_eligible_for_commission` (currency amount in company currency, read-only); `update_billed_amount_in_delivery_note` (yes/no flag); `utm_medium` (link to UTM Medium); `utm_campaign` (link to UTM Campaign).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice.json L1455–1464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1455-L1464) `<module>`; [pos_invoice.json L1470–1560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1470-L1560) `<module>`; [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`

---

<a id="e-acc-sinv-836"></a>

### E-ACC-SINV-836 · POS Invoice · field definitions utm_source to title

`data-model` · trigger `document definition` · applies to POS Invoice · confidence high

The POS Invoice definition declares the following data fields in the group running from `utm_source` to `title`. They are `utm_source` (link to UTM Source); `company_contact_person` (link to Contact); `last_scanned_warehouse` (text, not stored); `item_wise_tax_details` (table of Item Wise Tax Detail rows, hidden); `title` (text).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice.json L1561–1576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1561-L1576) `<module>`; [pos_invoice.json L1597–1612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1597-L1612) `<module>`; [pos_invoice.json L1628–1635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1628-L1635) `<module>`; [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`

---

<a id="e-acc-sinv-837"></a>

### E-ACC-SINV-837 · POS Invoice Item · field definitions barcode to brand

`data-model` · trigger `document definition` · applies to POS Invoice Item · confidence high

The POS Invoice Item definition declares the following data fields in the group running from `barcode` to `brand`. They are `barcode` (text); `item_code` (link to Item); `item_name` (text, mandatory, in global search); `customer_item_code` (text, read-only, hidden); `description` (rich text); `item_group` (link to Item Group, read-only, hidden); `brand` (text, hidden).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice_item.json L112–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L112-L129) `<module>`; [pos_invoice_item.json L134–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L134-L151) `<module>`; [pos_invoice_item.json L158–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L158-L186) `<module>`; [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`

---

<a id="e-acc-sinv-838"></a>

### E-ACC-SINV-838 · POS Invoice Item · field definitions image to stock_qty

`data-model` · trigger `document definition` · applies to POS Invoice Item · confidence high

The POS Invoice Item definition declares the following data fields in the group running from `image` to `stock_qty`. They are `image` (attached file, hidden); `image_view` (image preview of `image`); `qty` (decimal number); `stock_uom` (link to UOM, read-only); `uom` (link to UOM, mandatory); `conversion_factor` (decimal number, mandatory, precision 9); `stock_qty` (decimal number, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice_item.json L193–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L193-L206) `<module>`; [pos_invoice_item.json L211–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L211-L227) `<module>`; [pos_invoice_item.json L232–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L232-L254) `<module>`; [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`

---

<a id="e-acc-sinv-839"></a>

### E-ACC-SINV-839 · POS Invoice Item · field definitions price_list_rate to base_rate_with_margin

`data-model` · trigger `document definition` · applies to POS Invoice Item · confidence high

The POS Invoice Item definition declares the following data fields in the group running from `price_list_rate` to `base_rate_with_margin`. They are `price_list_rate` (currency amount in document currency, read-only); `base_price_list_rate` (currency amount in company currency, read-only); `margin_type` (choice of `Percentage`, `Amount` or blank); `margin_rate_or_amount` (decimal number); `rate_with_margin` (currency amount in document currency, read-only); `discount_percentage` (percentage, precision 2); `discount_amount` (currency amount in document currency); `base_rate_with_margin` (currency amount in company currency, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice_item.json L259–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L259-L278) `<module>`; [pos_invoice_item.json L285–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L285-L308) `<module>`; [pos_invoice_item.json L313–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L313-L338) `<module>`; [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`

---

<a id="e-acc-sinv-840"></a>

### E-ACC-SINV-840 · POS Invoice Item · field definitions rate to is_free_item

`data-model` · trigger `document definition` · applies to POS Invoice Item · confidence high

The POS Invoice Item definition declares the following data fields in the group running from `rate` to `is_free_item`. They are `rate` (currency amount in document currency, mandatory); `amount` (currency amount in document currency, mandatory, read-only); `item_tax_template` (link to Item Tax Template); `base_rate` (currency amount in company currency, mandatory, read-only); `base_amount` (currency amount in company currency, mandatory, read-only); `pricing_rules` (short multi-line text, read-only, hidden); `is_free_item` (yes/no flag, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice_item.json L343–373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L343-L373) `<module>`; [pos_invoice_item.json L378–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L378-L415) `<module>`; [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`

---

<a id="e-acc-sinv-841"></a>

### E-ACC-SINV-841 · POS Invoice Item · field definitions net_rate to expense_account

`data-model` · trigger `document definition` · applies to POS Invoice Item · confidence high

The POS Invoice Item definition declares the following data fields in the group running from `net_rate` to `expense_account`. They are `net_rate` (currency amount in document currency, read-only); `net_amount` (currency amount in document currency, read-only); `base_net_rate` (currency amount in company currency, read-only); `base_net_amount` (currency amount in company currency, read-only); `delivered_by_supplier` (yes/no flag, read-only); `income_account` (link to Account, mandatory); `is_fixed_asset` (yes/no flag, read-only, hidden); `asset` (link to Asset); `finance_book` (link to Finance Book); `expense_account` (link to Account).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice_item.json L420–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L420-L435) `<module>`; [pos_invoice_item.json L440–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L440-L455) `<module>`; [pos_invoice_item.json L463–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L463-L470) `<module>`; [pos_invoice_item.json L477–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L477-L512) `<module>`; [pos_invoice_item.json L517–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L517-L524) `<module>`; [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`

---

<a id="e-acc-sinv-842"></a>

### E-ACC-SINV-842 · POS Invoice Item · field definitions deferred_revenue_account to weight_uom

`data-model` · trigger `document definition` · applies to POS Invoice Item · confidence high

The POS Invoice Item definition declares the following data fields in the group running from `deferred_revenue_account` to `weight_uom`. They are `deferred_revenue_account` (link to Account); `service_stop_date` (date); `enable_deferred_revenue` (yes/no flag); `service_start_date` (date); `service_end_date` (date); `weight_per_unit` (decimal number, read-only); `total_weight` (decimal number, read-only); `weight_uom` (link to UOM, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice_item.json L531–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L531-L551) `<module>`; [pos_invoice_item.json L556–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L556-L569) `<module>`; [pos_invoice_item.json L576–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L576-L589) `<module>`; [pos_invoice_item.json L594–601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L594-L601) `<module>`; [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`

---

<a id="e-acc-sinv-843"></a>

### E-ACC-SINV-843 · POS Invoice Item · field definitions warehouse to actual_qty

`data-model` · trigger `document definition` · applies to POS Invoice Item · confidence high

The POS Invoice Item definition declares the following data fields in the group running from `warehouse` to `actual_qty`. They are `warehouse` (link to Warehouse); `target_warehouse` (link to Warehouse, hidden); `quality_inspection` (link to Quality Inspection); `batch_no` (link to Batch); `incoming_rate` (currency amount in company currency, not negative); `allow_zero_valuation_rate` (yes/no flag); `serial_no` (long text); `item_tax_rate` (short multi-line text, read-only, hidden); `actual_batch_qty` (decimal number, read-only); `actual_qty` (decimal number, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice_item.json L609–643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L609-L643) `<module>`; [pos_invoice_item.json L648–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L648-L705) `<module>`; [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`

---

<a id="e-acc-sinv-844"></a>

### E-ACC-SINV-844 · POS Invoice Item · field definitions sales_order to mapped_additional_discount_amount

`data-model` · trigger `document definition` · applies to POS Invoice Item · confidence high

The POS Invoice Item definition declares the following data fields in the group running from `sales_order` to `mapped_additional_discount_amount`. They are `sales_order` (link to Sales Order, read-only); `so_detail` (text, read-only, hidden); `delivery_note` (link to Delivery Note, read-only); `dn_detail` (text, read-only, hidden); `delivered_qty` (decimal number, read-only); `cost_center` (link to Cost Center, mandatory); `page_break` (yes/no flag); `project` (link to Project); `pos_invoice_item` (text, read-only); `grant_commission` (yes/no flag, read-only); `has_item_scanned` (yes/no flag, read-only); `serial_and_batch_bundle` (link to Serial and Batch Bundle); `use_serial_batch_fields` (yes/no flag); `distributed_discount_amount` (currency amount in document currency); `mapped_additional_discount_amount` (currency amount in document currency, read-only, precision 9).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice_item.json L712–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L712-L735) `<module>`; [pos_invoice_item.json L740–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L740-L772) `<module>`; [pos_invoice_item.json L779–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L779-L791) `<module>`; [pos_invoice_item.json L800–855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L800-L855) `<module>`; [pos_invoice_item.json L865–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L865-L881) `<module>`; [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`

---

<a id="e-acc-sinv-845"></a>

### E-ACC-SINV-845 · POS Invoice Merge Log · field definitions posting_date to company

`data-model` · trigger `document definition` · applies to POS Invoice Merge Log · confidence high

The POS Invoice Merge Log definition declares the following data fields in the group running from `posting_date` to `company`. They are `posting_date` (date, mandatory); `customer` (link to Customer, mandatory); `pos_invoices` (table of POS Invoice Reference rows, mandatory); `amended_from` (link to POS Invoice Merge Log, read-only); `consolidated_invoice` (link to Sales Invoice, read-only); `consolidated_credit_note` (link to Sales Invoice, read-only); `pos_closing_entry` (link to POS Closing Entry); `merge_invoices_based_on` (choice of `Customer`, `Customer Group`, mandatory); `customer_group` (link to Customer Group); `posting_time` (time, mandatory); `company` (link to Company, mandatory, remembers the last value chosen).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice_merge_log.json L26–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L26-L40) `<module>`; [pos_invoice_merge_log.json L45–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L45-L51) `<module>`; [pos_invoice_merge_log.json L58–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L58-L74) `<module>`; [pos_invoice_merge_log.json L79–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L79-L86) `<module>`; [pos_invoice_merge_log.json L91–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L91-L128) `<module>`; [pos_invoice_merge_log.py L24–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L24-L25) `<module>`

---

<a id="e-acc-sinv-846"></a>

### E-ACC-SINV-846 · POS Invoice Reference · field definitions pos_invoice to return_against

`data-model` · trigger `document definition` · applies to POS Invoice Reference · confidence high

The POS Invoice Reference definition declares the following data fields in the group running from `pos_invoice` to `return_against`. They are `pos_invoice` (link to POS Invoice, mandatory); `customer` (link to Customer, mandatory, read-only); `posting_date` (date, mandatory); `grand_total` (currency amount, mandatory); `is_return` (yes/no flag, read-only); `return_against` (link to POS Invoice, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_invoice_reference.json L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.json#L17-L24) `<module>`; [pos_invoice_reference.json L29–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.json#L29-L69) `<module>`; [pos_invoice_reference.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.py#L9-L10) `<module>`

---

<a id="e-acc-sinv-847"></a>

### E-ACC-SINV-847 · POS Item Group · field definitions item_group

`data-model` · trigger `document definition` · applies to POS Item Group · confidence high

The POS Item Group definition declares the following data fields in the group running from `item_group`. They are `item_group` (link to Item Group, mandatory).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_item_group.json L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_item_group/pos_item_group.json#L11-L18) `<module>`; [pos_item_group.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_item_group/pos_item_group.py#L8-L9) `<module>`

---

<a id="e-acc-sinv-848"></a>

### E-ACC-SINV-848 · POS Opening Entry · field definitions period_start_date to balance_details

`data-model` · trigger `document definition` · applies to POS Opening Entry · confidence high

The POS Opening Entry definition declares the following data fields in the group running from `period_start_date` to `balance_details`. They are `period_start_date` (date and time, mandatory); `period_end_date` (date, read-only); `posting_date` (date, mandatory); `company` (link to Company, mandatory); `pos_profile` (link to POS Profile, mandatory); `user` (link to User, mandatory); `amended_from` (link to POS Opening Entry, read-only); `set_posting_date` (yes/no flag); `status` (choice of `Draft`, `Open`, `Closed`, `Cancelled`, read-only, hidden); `pos_closing_entry` (text, read-only); `balance_details` (table of POS Opening Entry Detail rows, mandatory).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_opening_entry.json L28–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L28-L41) `<module>`; [pos_opening_entry.json L46–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L46-L53) `<module>`; [pos_opening_entry.json L58–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L58-L72) `<module>`; [pos_opening_entry.json L77–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L77-L83) `<module>`; [pos_opening_entry.json L89–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L89-L120) `<module>`; [pos_opening_entry.json L125–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L125-L131) `<module>`; [pos_opening_entry.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L12-L13) `<module>`

---

<a id="e-acc-sinv-849"></a>

### E-ACC-SINV-849 · POS Opening Entry Detail · field definitions mode_of_payment to opening_amount

`data-model` · trigger `document definition` · applies to POS Opening Entry Detail · confidence high

The POS Opening Entry Detail definition declares the following data fields in the group running from `mode_of_payment` to `opening_amount`. They are `mode_of_payment` (link to Mode of Payment, mandatory); `opening_amount` (currency amount in company currency, mandatory).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_opening_entry_detail.json L12–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry_detail/pos_opening_entry_detail.json#L12-L28) `<module>`; [pos_opening_entry_detail.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry_detail/pos_opening_entry_detail.py#L9-L10) `<module>`

---

<a id="e-acc-sinv-850"></a>

### E-ACC-SINV-850 · POS Payment Method · field definitions default to allow_in_returns

`data-model` · trigger `document definition` · applies to POS Payment Method · confidence high

The POS Payment Method definition declares the following data fields in the group running from `default` to `allow_in_returns`. They are `default` (yes/no flag); `mode_of_payment` (link to Mode of Payment, mandatory); `allow_in_returns` (yes/no flag).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_payment_method.json L13–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.json#L13-L35) `<module>`; [pos_payment_method.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.py#L9-L10) `<module>`

---

<a id="e-acc-sinv-851"></a>

### E-ACC-SINV-851 · POS Profile · field definitions disabled to payments

`data-model` · trigger `document definition` · applies to POS Profile · confidence high

The POS Profile definition declares the following data fields in the group running from `disabled` to `payments`. They are `disabled` (yes/no flag); `customer` (link to Customer); `company` (link to Company, mandatory, remembers the last value chosen); `country` (read-only value); `company_address` (link to Address); `applicable_for_users` (table of POS Profile User rows); `payments` (table of POS Payment Method rows, mandatory).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_profile.json L89–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L89-L125) `<module>`; [pos_profile.json L135–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L135-L140) `<module>`; [pos_profile.json L146–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L146-L152) `<module>`; [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`

---
