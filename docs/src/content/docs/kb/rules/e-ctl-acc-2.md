---
title: "E-CTL-ACC: rules 123 to 242"
description: "Rule catalogue for Accounts controller and tax totals, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Accounts controller and tax totals](/kb/accounting/e-ctl-acc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-acc-123"></a>

### E-CTL-ACC-123 · Over-billing limit against delivery or receipt

`validation` · trigger `validate (sales invoices against Delivery Note; purchase invoices against Purchase Receipt when the invoice counts as receipt billing)` · applies to Sales Invoice, Purchase Invoice · confidence high

Billed totals per referenced row are fetched using `reference_field`, or else the billing measure; nothing is checked when there are none. The allowance is always the amount allowance, taken from the Item `over_billing_allowance` or else Accounts Settings, even for a quantity check. The limit is the reference figure times 100 plus the allowance, divided by 100, without explicit precision. When both billed and limit are negative their magnitudes are compared. A row is refused only when its excess is strictly above one unit of the item field precision, the user lacks the over-billing role and the rejected quantity exemption does not apply.

**Conditions**

- Billed reference rows exist.

**Settings**

- Item.`over_billing_allowance`, else Accounts Settings.`over_billing_allowance`.
- Accounts Settings.`role_allowed_to_over_bill` bypasses the refusal.

**Refused when**

- The invoice is refused when one or more rows exceed their limit, reporting the affected rows.

**Formula**

limit = reference × (100 + allowance) / 100; tolerance = 1 / 10^precision

**Evidence** [accounts_controller.py L2605–2643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2605-L2643) `AccountsController.validate_multiple_billing`; [status_updater.py L943–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L943-L958) `get_allowance_for`

---

<a id="e-ctl-acc-124"></a>

### E-CTL-ACC-124 · Billing exceptions

`permission` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

Users holding the configured overbilling role bypass rejection and receive an orange notice only for aggregate signed excess above 0.1. Without that role exempt amount-based Purchase Invoice checks when rejected quantity billing is enabled. Otherwise send offending rows for refusal.

**Conditions**

- Users holding the configured overbilling role bypass rejection and receive an orange notice only for aggregate signed excess above 0.1.
- Without that role exempt amount-based Purchase Invoice checks when rejected quantity billing is enabled.
- Otherwise send offending rows for refusal.

**Settings**

- Accounts Settings.`role_allowed_to_over_bill` bypasses enforcement.
- Buying Settings.`bill_for_rejected_quantity_in_purchase_invoice` exempts amount checks.

**Edge cases**

- Without that role exempt amount-based Purchase Invoice checks when rejected quantity billing is enabled.
- Otherwise send offending rows for refusal.

**Evidence** [accounts_controller.py L2621–2622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2621-L2622) `AccountsController.validate_multiple_billing`; [accounts_controller.py L2634–2652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2634-L2652) `AccountsController.validate_multiple_billing`; [accounts_controller.py L2654–2664](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2654-L2664) `AccountsController.is_rejected_qty_billed_by_amount`

---

<a id="e-ctl-acc-125"></a>

### E-CTL-ACC-125 · Reference billing values

`defaulting` · trigger `called-by:AccountsController.get_reference_wise_billed_amt` · applies to Accounts transactions · confidence high

For the requested child type select names in the supplied collection and return a name-to-value map for the requested billing field.

**Conditions**

- For the requested child type select names in the supplied collection and return a name-to-value map for the requested billing field.

**Edge cases**

- For the requested child type select names in the supplied collection and return a name-to-value map for the requested billing field.

**Evidence** [accounts_controller.py L2666–2674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2666-L2674) `AccountsController.get_billing_reference_details`

---

<a id="e-ctl-acc-126"></a>

### E-CTL-ACC-126 · Current billing groups

`calculation` · trigger `called-by:AccountsController.validate_multiple_billing (from Sales Invoice and Purchase Invoice validate)` · applies to Accounts transactions · confidence high

For the overbilling check, collect the reference keys found in the named link field of the current item rows; with none, return nothing. For every keyed row round the referenced value and the current value of the measured field at that item field precision. A row whose referenced value is zero is left out, with a non-blocking orange warning only when its current value is nonzero. Other rows are totalled per reference key, and the earlier billed value returned by [E-CTL-ACC-127](/kb/rules/e-ctl-acc-2/#e-ctl-acc-127) is rounded and added once per key.

**Conditions**

- Only rows that carry the link key take part.
- A zero referenced value means no overbilling check for that row, and earlier billing for it is not added either unless another row of the same key has a nonzero referenced value.

**Edge cases**

- A free item (zero referenced and zero current value) is skipped silently.
- Each group keeps the item code and unit of its first row, the last referenced value read and every row index.

**Formula**

`billed_amt` = sum of the individually rounded current values of the key + rounded earlier billed value (added once).

**Evidence** [accounts_controller.py L2676–2727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2676-L2727) `AccountsController.get_reference_wise_billed_amt`; [accounts_controller.py L2666–2674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2666-L2674) `AccountsController.get_billing_reference_details`; [sales_invoice.py L419–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L419-L419) `SalesInvoice.validate`; [purchase_invoice.py L333–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L333-L345) `PurchaseInvoice.validate`

---

<a id="e-ctl-acc-127"></a>

### E-CTL-ACC-127 · Previous billing groups

`calculation` · trigger `called-by:AccountsController.get_reference_wise_billed_amt` · applies to Accounts transactions · confidence high

Earlier billed value is read from the item child table of the current document type (taken from the first item row): sum the measured field per reference key over submitted rows whose parent is not this document. When a billing flag field name is supplied, the parent document table is joined and only rows of documents that are not returns, or that have the flag set, count. Purchase Invoice replaces this lookup with the variant in [E-CTL-ACC-431](/kb/rules/e-ctl-acc-4/#e-ctl-acc-431).

**Conditions**

- Only the requested reference keys and rows with document status 1 are summed.
- The return filter applies only when `billing_flag` is supplied.

**Formula**

Prior billed value = sum grouped by reference link.

**Evidence** [accounts_controller.py L2729–2753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2729-L2753) `AccountsController.get_already_billed_amount`; [purchase_invoice.py L2269–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2269-L2278) `PurchaseInvoice.get_already_billed_amount`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-128"></a>

### E-CTL-ACC-128 · Report overbilling

`validation` · trigger `called-by:AccountsController.validate_multiple_billing` · applies to Accounts transactions · confidence high

For the offending groups report each code and contributing indices with limit at the supplied precision. Format quantity with item unit and other limits as document currency.

**Conditions**

- For the offending groups report each code and contributing indices with limit at the supplied precision.
- Format quantity with item unit and other limits as document currency.

**Refused when**

- Block excess billing with grouped limits and point to allowance configuration.

**Evidence** [accounts_controller.py L2755–2771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2755-L2771) `AccountsController.throw_overbill_exception`; [accounts_controller.py L2773–2777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2773-L2777) `AccountsController.get_formatted_limit`

---

<a id="e-ctl-acc-129"></a>

### E-CTL-ACC-129 · Company default lookup

`defaulting` · trigger `called-by:PurchaseInvoice, PurchaseReceipt, SubcontractingReceipt and AssetCapitalization account lookups through self.get_company_default` · applies to Accounts transactions · confidence high

Return the cached Company value of the requested default field for the document company. Refuse an empty value unless the caller passes `ignore_validation`, which is off by default; with it, the empty value is simply returned.

**Conditions**

- Validation of an empty value is on unless the caller turns it off.

**Refused when**

- Unless validation was bypassed, refuse a falsy value and request that field on Company.

**Evidence** [accounts_controller.py L2779–2782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2779-L2782) `AccountsController.get_company_default`; [utils.py L1292–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1292-L1302) `_get_company_default`; [purchase_invoice.py L644–644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L644-L644) `PurchaseInvoice.set_expense_account`

---

<a id="e-ctl-acc-130"></a>

### E-CTL-ACC-130 · Stock item subset

`defaulting` · trigger `called-by:Shipping Rule tax row creation, Purchase Invoice, Purchase Receipt and buying controller valuation and accounting, Stock Entry, stock and subcontracting controllers, return charges` · applies to Accounts transactions · confidence high

Return the names of the Item records used on the document rows that have `is_stock_item` set. The distinct row item codes are looked up in one cached database read; a document without item rows yields an empty list without a query.

**Conditions**

- Rows are looked up by distinct item code.

**Edge cases**

- No item rows yields an empty list.

**Evidence** [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `AccountsController.get_stock_items`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-131"></a>

### E-CTL-ACC-131 · Asset item subset

`defaulting` · trigger `called-by:Shipping Rule tax row creation, Purchase Invoice, Purchase Receipt and buying controller valuation and accounting, Stock Entry, stock and subcontracting controllers, return charges` · applies to Accounts transactions · confidence high

Return the names of the Item records used on the document rows that have `is_fixed_asset` set. The distinct row item codes are looked up in one cached database read; a document without item rows yields an empty list without a query.

**Conditions**

- Rows are looked up by distinct item code.

**Edge cases**

- No item rows yields an empty list.

**Evidence** [accounts_controller.py L2794–2802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2794-L2802) `AccountsController.get_asset_items`

---

<a id="e-ctl-acc-132"></a>

### E-CTL-ACC-132 · Ledger advances

`calculation` · trigger `called-by:AccountsController.set_total_advance_paid` · applies to Sales Order, Purchase Order · confidence high

Select only nondelinked advance ledger entries for this company against this voucher type and name. Return currency together with the magnitude of the net sum.

**Conditions**

- Select only nondelinked advance ledger entries for this company against this voucher type and name.
- Return currency together with the magnitude of the net sum.

**Edge cases**

- When no ledger row matches, the caller treats the empty sum as a zero advance.

**Porting notes**

- Currency is selected alongside an ungrouped aggregate. Mixed currencies need special attention.

**Formula**

Advance = absolute value of sum of signed amount.

**Evidence** [accounts_controller.py L2804–2814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2804-L2814) `AccountsController.calculate_total_advance_from_ledger`; [accounts_controller.py L2817–2823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2817-L2823) `AccountsController.set_total_advance_paid`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-133"></a>

### E-CTL-ACC-133 · Store order advances

`state` · trigger `on_cancel (Sales Order and Purchase Order, when the unlink setting is on); called-by:update_voucher_outstanding whenever ledger processing updates a Sales Order or Purchase Order (advance payment doctypes)` · applies to Sales Order, Purchase Order · confidence high

Recompute the stored order advance from the Advance Payment Ledger ([E-CTL-ACC-132](/kb/rules/e-ctl-acc-2/#e-ctl-acc-132)): round the amount at `advance_paid` precision (zero when nothing is found), write it to the order and then recompute the advance status. When the ledger result carries a currency, `party_account_currency` is also set and saved. This runs whenever advance ledger processing updates an order, and on order cancellation only if the unlink setting is on, after payment references have been unlinked.

**Conditions**

- On cancellation of a Sales Order or Purchase Order the refresh and the unlinking are both skipped unless `unlink_advance_payment_on_cancelation_of_order` is enabled.
- The currency field is left as it was when the ledger result has no currency.
- For an advance payment doctype the outstanding update stops after this refresh.

**Settings**

- Accounts Settings.`unlink_advance_payment_on_cancelation_of_order` enables payment removal and advance refresh.

**Evidence** [accounts_controller.py L2816–2831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2816-L2831) `AccountsController.set_total_advance_paid`; [accounts_controller.py L2432–2435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2432-L2435) `AccountsController.on_cancel`; [accounts_controller.py L2804–2814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2804-L2814) `AccountsController.calculate_total_advance_from_ledger`; [utils.py L2324–2330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2324-L2330) `update_voucher_outstanding`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-134"></a>

### E-CTL-ACC-134 · Effective order payment

`calculation` · trigger `called-by:AccountsController.set_total_advance_paid; called-by:PaymentRequest.update_reference_advance_payment_status` · applies to Sales Order, Purchase Order · confidence high

The payment figure that drives the order advance status is the larger of two amounts: the stored `advance_paid`, converted when the party account currency differs from the order currency, and the total paid on submitted Payment Requests for the order (grand total less outstanding). The two are not added because they can describe the same money. Conversion multiplies the advance by the party-to-company currency rate on `transaction_date` and divides by the order `conversion_rate`.

**Conditions**

- Conversion happens only for a nonzero advance whose `party_account_currency` differs from the order `currency`.
- Only Payment Requests with document status 1 that reference this document are summed.

**Refused when**

- If no exchange rate is found, refuse and name the two currencies and the date.

**Edge cases**

- The Payment Request total is used as it is, without currency conversion, and counts as zero in the comparison when there is none.
- It keeps the status meaningful after advances have been moved from the order to invoices.

**Formula**

paid = max(advance × rate on transaction date / `conversion_rate`, sum(`grand_total` − `outstanding_amount`) of submitted Payment Requests)

**Evidence** [accounts_controller.py L2833–2862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2833-L2862) `AccountsController.set_advance_payment_status`; [payment_request.py L639–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L639-L642) `PaymentRequest.update_reference_advance_payment_status`

---

<a id="e-ctl-acc-135"></a>

### E-CTL-ACC-135 · Advance payment states

`state` · trigger `called-by:AccountsController.set_total_advance_paid; called-by:PaymentRequest.update_reference_advance_payment_status` · applies to Sales Order, Purchase Order · confidence high

At zero effective payment set receivable types such as Sales Order to Not Requested if the request aggregate is null or Requested otherwise. Payable types such as Purchase Order become Not Initiated or Initiated respectively. Leave the proposed state null for unclassified zero payments. For nonzero payment use Fully Paid if rounded at grand total precision it reaches the nonzero rounded total or fallback grand total, otherwise Partially Paid. Only on change persist without touching modification time, update overall status and notify.

**Conditions**

- At zero effective payment set receivable types such as Sales Order to Not Requested if the request aggregate is null or Requested otherwise.
- Leave the proposed state null for unclassified zero payments.
- For nonzero payment use Fully Paid if rounded at grand total precision it reaches the nonzero rounded total or fallback grand total, otherwise Partially Paid.
- Only on change persist without touching modification time, update overall status and notify.

**Steps**

1. At zero effective payment set receivable types such as Sales Order to Not Requested if the request aggregate is null or Requested otherwise.
2. Payable types such as Purchase Order become Not Initiated or Initiated respectively.
3. Leave the proposed state null for unclassified zero payments.
4. For nonzero payment use Fully Paid if rounded at grand total precision it reaches the nonzero rounded total or fallback grand total, otherwise Partially Paid.
5. Only on change persist without touching modification time, update overall status and notify.

**Edge cases**

- The paid figure is rounded at grand total precision but the order total is compared unrounded.
- When the computed status equals the stored one nothing is written, the overall status is not recomputed and no update notice is sent.

**Evidence** [accounts_controller.py L2833–2836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2833-L2836) `AccountsController.set_advance_payment_status`; [accounts_controller.py L2862–2882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2862-L2882) `AccountsController.set_advance_payment_status`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [payment_request.py L639–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L639-L642) `PaymentRequest.update_reference_advance_payment_status`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-136"></a>

### E-CTL-ACC-136 · Company abbreviation

`defaulting` · trigger `called-by: read of the company_abbr property (no caller found in the ERPNext Python tree)` · applies to Accounts transactions · confidence high

The company abbreviation is read from the cached Company record on first access and kept on the document object, so later reads reuse it even if the company field of that object changes.

**Conditions**

- Looked up only while the document object holds no cached value.

**Evidence** [accounts_controller.py L2885–2889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2885-L2889) `AccountsController.company_abbr`

---

<a id="e-ctl-acc-137"></a>

### E-CTL-ACC-137 · Missing settlement account

`validation` · trigger `validate (Sales Invoice debit account and Purchase Invoice credit account, after party account resolution returns nothing)` · applies to Sales Invoice, Purchase Invoice · confidence high

When an invoice has no receivable or payable account and none can be resolved for the party, stop with a dedicated account-missing error. Sales Invoice is described as missing its Debit To account with a Receivable company default; every other type as missing Credit To with a Payable company default. The message links the party record and the Company as the two places to set the account.

**Conditions**

- Reached only when the invoice account is empty and party account resolution also returns nothing.

**Refused when**

- Raise `AccountMissingError` titled as a missing account, asking for an account on the party or a company default.

**Edge cases**

- The message text calls the party a customer even when the party passed in is a supplier.

**Evidence** [accounts_controller.py L2891–2914](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2891-L2914) `AccountsController.raise_missing_debit_credit_account_error`; [sales_invoice.py L1214–1218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1214-L1218) `SalesInvoice.validate_debit_to_acc`; [purchase_invoice.py L560–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L560-L564) `PurchaseInvoice.validate_credit_to_acc`

---

<a id="e-ctl-acc-138"></a>

### E-CTL-ACC-138 · Party availability

`permission` · trigger `validate` · applies to Accounts transactions · confidence high

Unless `ignore_party_validation` is active, check a named Customer or Supplier for disabled status first and then freezing. A company-authorized role bypasses only freezing.

**Conditions**

- Nothing is checked while `ignore_party_validation` is set, or when no party type or party name resolves.
- Only Customer and Supplier parties can be refused here.

**Settings**

- Company.`role_allowed_for_frozen_entries` authorizes frozen transactions.

**Refused when**

- Refuse a disabled party and identify it.
- Refuse a frozen party without the authorized role and identify it.

**Edge cases**

- An authorized role lets a frozen party through but never a disabled one.
- A Quotation names its party in `quotation_to` and `party_name` and defines no customer field, so party resolution returns no party and this check does nothing for quotations.

**Evidence** [accounts_controller.py L2916–2918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2916-L2918) `AccountsController.validate_party`; [party.py L953–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L953-L967) `validate_party_frozen_disabled`; [quotation.json L160–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L160-L180) `<module>`; [accounts_controller.py L2972–2993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2972-L2993) `AccountsController.get_party`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-139"></a>

### E-CTL-ACC-139 · Party item eligibility

`validation` · trigger `validate; api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Accounts transactions · confidence high

Use the resolved party, substituting `party_name` for customer quotations. Skip missing parties, absent restriction predicates or empty eligible row sets. Query allowed Item names among distinct candidate codes and check rows in order.

**Conditions**

- Use the resolved party, substituting `party_name` for customer quotations.
- Skip missing parties, absent restriction predicates or empty eligible row sets.

**Steps**

1. Use the resolved party, substituting `party_name` for customer quotations.
2. Skip missing parties, absent restriction predicates or empty eligible row sets.
3. Query allowed Item names among distinct candidate codes and check rows in order.

**Refused when**

- Reject the first excluded code with row and party identity.

**Edge cases**

- Skip missing parties, absent restriction predicates or empty eligible row sets.

**Evidence** [accounts_controller.py L2920–2947](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2920-L2947) `AccountsController.validate_party_specific_items`; [accounts_controller.py L5376–5384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5376-L5384) `update_child_qty_rate`

---

<a id="e-ctl-acc-140"></a>

### E-CTL-ACC-140 · Exempt original reversals

`validation` · trigger `called-by:AccountsController.validate_party_specific_items` · applies to Transactions with item restrictions · confidence high

Only coded items enter restriction checks. On linked returns exempt nonpositive quantities whose reference matches the same item code on a submitted original row. Use `dn_detail` for Delivery Note or the normalized document type with item suffix otherwise. Positive or unmatched rows remain subject.

**Conditions**

- Only coded items enter restriction checks.
- On linked returns exempt nonpositive quantities whose reference matches the same item code on a submitted original row.
- Use `dn_detail` for Delivery Note or the normalized document type with item suffix otherwise.

**Steps**

1. Only coded items enter restriction checks.
2. On linked returns exempt nonpositive quantities whose reference matches the same item code on a submitted original row.
3. Use `dn_detail` for Delivery Note or the normalized document type with item suffix otherwise.
4. Positive or unmatched rows remain subject.

**Edge cases**

- On linked returns exempt nonpositive quantities whose reference matches the same item code on a submitted original row.
- Use `dn_detail` for Delivery Note or the normalized document type with item suffix otherwise.

**Evidence** [accounts_controller.py L2949–2970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2949-L2970) `AccountsController.get_rows_for_item_restrictions`

---

<a id="e-ctl-acc-141"></a>

### E-CTL-ACC-141 · Resolve party

`defaulting` · trigger `called-by: party check, item restriction, currency checks, payment schedule, common party link and journal, party address check` · applies to Accounts transactions · confidence high

Resolve the party of a transaction. Opportunity, Quotation, Sales Order, Delivery Note and Sales Invoice are customer documents; Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice are supplier documents. Any other type is a customer document if it has a customer field, otherwise a supplier document if it has a supplier field. The party is the value of that lowercase field.

**Conditions**

- A type that fits neither yields no party type and no party.
- A fitting type with an empty or absent field yields the party type with no party.

**Edge cases**

- A Quotation names its party in `quotation_to` and `party_name` and defines no customer field, so this lookup returns no party for it; only the item restriction check substitutes `party_name`.

**Evidence** [accounts_controller.py L2972–2993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2972-L2993) `AccountsController.get_party`; [quotation.json L160–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L160-L180) `<module>`; [accounts_controller.py L2921–2923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2921-L2923) `AccountsController.validate_party_specific_items`

---

<a id="e-ctl-acc-142"></a>

### E-CTL-ACC-142 · Party transaction currency

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

When the document has a currency and a resolved party, look up the party account currency for the company. If that currency is known and is not the company currency, the document currency must equal it. A party whose account is in company currency, or has no determinable currency, may be billed in any currency.

**Conditions**

- The document `currency` is set.
- Both party type and party resolve.

**Steps**

1. Find the party account: the party setting, then for customers and suppliers the party group setting, then the company default receivable or payable account.
2. If the party already has a submitted, uncancelled ledger entry in another currency (or no account was found), use the account of that ledger history.
3. Failing that, use the company default account for the party type.
4. Take the currency of that account and cache it for the request.

**Refused when**

- Reject a document currency that differs from the foreign party account currency with an invalid-currency error naming the party and the required currency.

**Edge cases**

- The order or invoice account itself is not compared here, because quotations and orders carry none.

**Evidence** [accounts_controller.py L2995–3011](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2995-L3011) `AccountsController.validate_currency`; [party.py L613–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L613-L618) `get_party_account_currency`; [party.py L540–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L540-L567) `find_party_account`

---

<a id="e-ctl-acc-143"></a>

### E-CTL-ACC-143 · Initial invoice currency

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

On a sales or purchase invoice, when the party has no existing ledger history, the currency of the invoice party account (`debit_to` for sales, `credit_to` for purchases) must equal the invoice currency unless the multi-currency setting allows otherwise. Ledger history means any submitted, uncancelled GL Entry of the same company, party type and party that yields an account currency; when it exists this comparison is skipped. An account with no currency of its own counts as company currency.

**Conditions**

- Sales Invoice and Purchase Invoice only; other types return at once.
- Skipped for opening entries (`is_opening` is Yes).
- Applies only while the party has no ledger currency.

**Settings**

- Accounts Settings.`allow_multi_currency_invoices_against_single_party_account` bypasses this comparison.

**Refused when**

- Refuse an invoice whose party account currency differs from the document currency, naming the account and both currencies.

**Edge cases**

- With ledger history the invoice account is not compared by this check.
- The history lookup reads one entry only, with no ordering.

**Evidence** [accounts_controller.py L3017–3041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3017-L3041) `AccountsController.validate_party_account_currency`; [party.py L623–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L623-L638) `get_party_gle_currency`; [account.py L600–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L600-L607) `get_account_currency`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-ctl-acc-144"></a>

### E-CTL-ACC-144 · Delink invoice advances

`state` · trigger `called-by:PaymentEntry reference delinking; called-by:JournalEntry advance reference delinking` · applies to Accounts transactions · confidence high

Remove from a sales or purchase invoice every advance row whose reference name is the given payment or journal document, deleting the child record directly. The remaining allocations, each rounded at its row precision, are summed and saved to `total_advance` without changing the modification time.

**Conditions**

- Matching is by `reference_name` alone; the reference type is not compared.

**Edge cases**

- The advance list held in memory is not pruned.
- With no remaining rows the total is written as zero.

**Evidence** [accounts_controller.py L3043–3058](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3043-L3058) `AccountsController.delink_advance_entries`; [payment_entry.py L600–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L600-L604) `PaymentEntry.delink_advance_entry_references`; [journal_entry.py L540–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L540-L544) `JournalEntry.unlink_advance_entry_reference`

---

<a id="e-ctl-acc-145"></a>

### E-CTL-ACC-145 · Consolidate printed items

`calculation` · trigger `before_print` · applies to Accounts transactions · confidence high

When printing a supported transaction ([E-CTL-ACC-044](/kb/rules/e-ctl-acc-1/#e-ctl-acc-044)) with `group_same_items` enabled, merge item rows that share an item code. The fields listed by the `fields_for_group_similar_items` hook (quantity and amount in the base application) are summed per code; the first row of each code keeps its position, receives the sums, gets a rate of summed amount over summed quantity (zero for a zero quantity) and a consecutive row number, and the other rows are removed from the document being printed.

**Conditions**

- Only the print rendering path calls this, and only with `group_same_items` set.

**Settings**

- The `fields_for_group_similar_items` hook supplies additive fields.

**Edge cases**

- Every other field (description, warehouse, unit and so on) is taken from the first row of the code.
- All rows without an item code fall into one group.
- The India Compliance app adds taxable value and GST amount fields to the summed list through the same hook.

**Formula**

rate = amount / quantity, rounded at rate precision; 0 when quantity is zero.

**Evidence** [accounts_controller.py L3060–3092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3060-L3092) `AccountsController.group_similar_items`; [hooks.py L798–798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L798-L798) `<module>`; [accounts_controller.py L892–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L892-L903) `AccountsController.before_print`; [hooks.py L526–533](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L526-L533) `<module>`

---

<a id="e-ctl-acc-146"></a>

### E-CTL-ACC-146 · Schedule basis

`defaulting` · trigger `onload (new documents); validate; api:erpnext.controllers.accounts_controller.update_child_qty_rate; called-by: document mapping (orders and receipts to invoices and deliveries)` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Quotation · confidence high

Initialize schedules on new-document load for Sales Invoice, Purchase Invoice, Sales Order, Purchase Order and Quotation. Validation also calls generation for these types except invoice returns, which clear the schedule and exit. For point-of-sale Sales Invoice or any opening marked Yes clear the template and exit. Otherwise resolve missing party currency for a known party. Prefer bill, posting then transaction date and default missing due date to that basis. Use nonzero rounded totals or grand totals independently. Only for sales and purchase invoices subtract corresponding write-offs. Read upstream details and automatic terms setting for those invoices and Sales Order. These checks precede the advance adjustment in [E-CTL-ACC-147](/kb/rules/e-ctl-acc-2/#e-ctl-acc-147).

**Conditions**

- Initialize schedules on new-document load for Sales Invoice, Purchase Invoice, Sales Order, Purchase Order and Quotation.
- Validation also calls generation for these types except invoice returns, which clear the schedule and exit.
- For point-of-sale Sales Invoice or any opening marked Yes clear the template and exit.
- Otherwise resolve missing party currency for a known party.
- Only for sales and purchase invoices subtract corresponding write-offs.
- Read upstream details and automatic terms setting for those invoices and Sales Order.

**Steps**

1. Initialize schedules on new-document load for Sales Invoice, Purchase Invoice, Sales Order, Purchase Order and Quotation.
2. Validation also calls generation for these types except invoice returns, which clear the schedule and exit.
3. For point-of-sale Sales Invoice or any opening marked Yes clear the template and exit.
4. Otherwise resolve missing party currency for a known party.
5. Prefer bill, posting then transaction date and default missing due date to that basis.
6. Use nonzero rounded totals or grand totals independently.
7. Only for sales and purchase invoices subtract corresponding write-offs.
8. Read upstream details and automatic terms setting for those invoices and Sales Order.
9. These checks precede the advance adjustment in [E-CTL-ACC-147](/kb/rules/e-ctl-acc-2/#e-ctl-acc-147).

**Settings**

- Accounts Settings.`automatically_fetch_payment_terms` enables upstream schedules.

**Evidence** [accounts_controller.py L3094–3122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3094-L3122) `AccountsController.set_payment_schedule`; [accounts_controller.py L157–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L157-L172) `AccountsController.onload`; [accounts_controller.py L808–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L808-L819) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L818–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L818-L827) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L829–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L829-L832) `AccountsController.validate_non_invoice_documents_schedule`; [accounts_controller.py L834–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L834-L838) `AccountsController.validate_all_documents_schedule`; [accounts_controller.py L3123–3133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3123-L3133) `AccountsController.set_payment_schedule`; [accounts_controller.py L5399–5400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5399-L5400) `update_child_qty_rate`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-147"></a>

### E-CTL-ACC-147 · Schedule net totals

`calculation` · trigger `validate; onload; called-by:Payment Request rounding difference` · applies to Accounts transactions · confidence high

Amounts that payment terms must cover start from the nonzero rounded total, otherwise the grand total, each independently in transaction and company currency. Sales and purchase invoices also deduct their write-off amounts. The party account currency is taken from the document or looked up from the party. A nonzero `total_advance` is deducted from the company currency total when the party account is in company currency, otherwise from the transaction currency total, and the other side is recomputed with the conversion rate. Schedule generation and the later amount check apply the same arithmetic.

**Conditions**

- Write-offs are deducted only for Sales Invoice and Purchase Invoice.
- Without an advance the two totals are kept as stored, with no recomputation.

**Edge cases**

- Payment Request rounding correction reuses these expected totals.

**Formula**

Company-currency party account: base = base − `total_advance`; transaction = base / `conversion_rate` (grand total precision). Otherwise: transaction = transaction − `total_advance`; base = transaction × `conversion_rate` (base grand total precision).

**Evidence** [accounts_controller.py L3123–3133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3123-L3133) `AccountsController.set_payment_schedule`; [accounts_controller.py L3380–3407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3380-L3407) `AccountsController.get_payment_schedule_grand_totals`; [accounts_controller.py L3094–3122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3094-L3122) `AccountsController.set_payment_schedule`; [accounts_controller.py L157–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L157-L172) `AccountsController.onload`; [accounts_controller.py L808–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L808-L819) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L818–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L818-L827) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L829–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L829-L832) `AccountsController.validate_non_invoice_documents_schedule`; [accounts_controller.py L834–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L834-L838) `AccountsController.validate_all_documents_schedule`

---

<a id="e-ctl-acc-148"></a>

### E-CTL-ACC-148 · Initial term rows

`defaulting` · trigger `validate` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Quotation, Purchase Receipt · confidence high

When the schedule is empty it is filled in one of three ways. First, on Sales Invoice, Purchase Invoice and Sales Order, if automatic fetching is on and the items all come from one source document with payment terms, those terms are copied, and if a template came with them `ignore_default_payment_terms_template` is set. Otherwise a selected `payment_terms_template` is expanded into one row per term ([E-CTL-ACC-206](/kb/rules/e-ctl-acc-2/#e-ctl-acc-206)). Otherwise, except on Purchase Receipt, a single row for 100 percent of the transaction and company totals, due on the due date, is added.

**Conditions**

- Not reached for point-of-sale Sales Invoices or opening documents ([E-CTL-ACC-146](/kb/rules/e-ctl-acc-2/#e-ctl-acc-146)).
- Upstream copying requires the same populated source reference on every item and a template or stored schedule on the source.

**Settings**

- Accounts Settings.`automatically_fetch_payment_terms` enables upstream schedules.

**Edge cases**

- A Purchase Receipt without a template keeps an empty schedule.
- Setting the ignore flag also skips the later amount and due date checks on invoices ([E-CTL-ACC-039](/kb/rules/e-ctl-acc-1/#e-ctl-acc-039)).

**Evidence** [accounts_controller.py L3135–3159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3135-L3159) `AccountsController.set_payment_schedule`; [accounts_controller.py L3094–3122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3094-L3122) `AccountsController.set_payment_schedule`; [accounts_controller.py L157–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L157-L172) `AccountsController.onload`; [accounts_controller.py L808–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L808-L819) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L818–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L818-L827) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L829–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L829-L832) `AccountsController.validate_non_invoice_documents_schedule`; [accounts_controller.py L834–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L834-L838) `AccountsController.validate_all_documents_schedule`; [accounts_controller.py L3123–3133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3123-L3133) `AccountsController.set_payment_schedule`; [accounts_controller.py L3220–3227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3220-L3227) `AccountsController.linked_order_has_payment_terms`; [accounts_controller.py L3229–3234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3229-L3234) `AccountsController.all_items_have_same_po_or_so`; [accounts_controller.py L3236–3237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3236-L3237) `AccountsController.linked_order_has_payment_terms_template`; [accounts_controller.py L3239–3240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3239-L3240) `AccountsController.linked_order_has_payment_schedule`

---

<a id="e-ctl-acc-149"></a>

### E-CTL-ACC-149 · Refresh schedule rows

`calculation` · trigger `validate` · applies to Accounts transactions · confidence high

After filling the schedule it is normally recalculated on every run: a row with a nonzero invoice portion gets both payment amounts recomputed from the totals, a row without one keeps its payment amount and gets its company amount as payment amount times conversion rate, and outstanding is reset ([E-CTL-ACC-150](/kb/rules/e-ctl-acc-2/#e-ctl-acc-150)), keeping settlements only on a submitted document that is not being submitted now. Instead, when automatic fetching is on, the current template allocates payment by terms and the common source document has terms, the whole schedule is replaced by a fresh copy and the default template is marked ignored.

**Conditions**

- The replace path requires all three: `automatically_fetch_payment_terms`, `allocate_payment_based_on_payment_terms` on the template, and linked source terms.
- Automatic fetching is only read for Sales Invoice, Purchase Invoice and Sales Order.

**Settings**

- Payment Terms Template.`allocate_payment_based_on_payment_terms` permits repeat fetch.
- Accounts Settings.`automatically_fetch_payment_terms` enables upstream schedules.

**Edge cases**

- Manually edited payment amounts are overwritten on rows that have a portion.
- The replace path rebuilds outstanding from the new payment amounts without deducting paid or discounted amounts, even on a submitted document.

**Formula**

With a portion: each payment = corresponding total × `invoice_portion` / 100, rounded at that field precision. Without: `base_payment_amount` = `payment_amount` × `conversion_rate`.

**Evidence** [accounts_controller.py L3161–3188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3161-L3188) `AccountsController.set_payment_schedule`; [accounts_controller.py L3094–3122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3094-L3122) `AccountsController.set_payment_schedule`; [accounts_controller.py L157–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L157-L172) `AccountsController.onload`; [accounts_controller.py L808–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L808-L819) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L818–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L818-L827) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L829–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L829-L832) `AccountsController.validate_non_invoice_documents_schedule`; [accounts_controller.py L834–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L834-L838) `AccountsController.validate_all_documents_schedule`; [accounts_controller.py L3220–3227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3220-L3227) `AccountsController.linked_order_has_payment_terms`; [accounts_controller.py L3229–3234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3229-L3234) `AccountsController.all_items_have_same_po_or_so`; [accounts_controller.py L3236–3237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3236-L3237) `AccountsController.linked_order_has_payment_terms_template`; [accounts_controller.py L3239–3240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3239-L3240) `AccountsController.linked_order_has_payment_schedule`

---

<a id="e-ctl-acc-150"></a>

### E-CTL-ACC-150 · Term balances

`calculation` · trigger `called-by:AccountsController.set_payment_schedule` · applies to Accounts transactions · confidence high

When `keep_settled` is true subtract paid and discounted amounts in transaction currency and base paid plus converted discount in company currency. Otherwise retain full scheduled amounts. Round each result at its own outstanding precision.

**Conditions**

- When `keep_settled` is true subtract paid and discounted amounts in transaction currency and base paid plus converted discount in company currency.
- Otherwise retain full scheduled amounts.

**Steps**

1. When `keep_settled` is true subtract paid and discounted amounts in transaction currency and base paid plus converted discount in company currency.
2. Otherwise retain full scheduled amounts.
3. Round each result at its own outstanding precision.

**Edge cases**

- Otherwise retain full scheduled amounts.

**Formula**

outstanding = `payment_amount` − settled. `base_outstanding` = `base_payment_amount` − `base_settled`.

**Evidence** [accounts_controller.py L3190–3201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3190-L3201) `AccountsController.set_term_outstanding`

**Audit** round 2 (before the re-read): faithful

---

<a id="e-ctl-acc-151"></a>

### E-CTL-ACC-151 · Upstream term candidate

`defaulting` · trigger `called-by:AccountsController.set_payment_schedule; called-by:Delivery Note to Sales Invoice mapping` · applies to Sales Invoice, Purchase Invoice, Sales Order · confidence high

The source document for inherited payment terms is read from the first item row only: `sales_order` on a Sales Invoice, `purchase_order` on a Purchase Invoice, and for any other type the `prevdoc_docname` field treated as a Quotation. The result is the source name, its type and the link field name; without items all three are empty.

**Conditions**

- Only the first item row is consulted.

**Edge cases**

- Other rows may point elsewhere; [E-CTL-ACC-152](/kb/rules/e-ctl-acc-2/#e-ctl-acc-152) then rejects the source.

**Evidence** [accounts_controller.py L3203–3218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3203-L3218) `AccountsController.get_order_details`

---

<a id="e-ctl-acc-152"></a>

### E-CTL-ACC-152 · Common source terms

`validation` · trigger `called-by:AccountsController.set_payment_schedule; called-by:Delivery Note to Sales Invoice mapping` · applies to Accounts transactions · confidence high

Require a nonempty candidate and exact equality on the chosen link field across every item. Accept either a populated `payment_terms_template` on that source or any Payment Schedule row matching parent name alone.

**Conditions**

- Require a nonempty candidate and exact equality on the chosen link field across every item.
- Accept either a populated `payment_terms_template` on that source or any Payment Schedule row matching parent name alone.

**Evidence** [accounts_controller.py L3220–3227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3220-L3227) `AccountsController.linked_order_has_payment_terms`; [accounts_controller.py L3229–3234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3229-L3234) `AccountsController.all_items_have_same_po_or_so`; [accounts_controller.py L3236–3237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3236-L3237) `AccountsController.linked_order_has_payment_terms_template`; [accounts_controller.py L3239–3240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3239-L3240) `AccountsController.linked_order_has_payment_schedule`

---

<a id="e-ctl-acc-153"></a>

### E-CTL-ACC-153 · Copy schedule dates

`defaulting` · trigger `called-by:AccountsController.set_payment_schedule` · applies to Accounts transactions · confidence high

Copying terms from a source document replaces the whole target schedule and the template with those of the cached source. Each row carries over term, due date, portion, payment mode, description and discount type, value and date. With automatic fetching, a row with a due date basis gets its due date recalculated, and a row with a discount validity basis and a nonzero discount gets its discount date recalculated, from the bill, posting or transaction date in that order of preference; the basis and its integer intervals are copied too. Schedule generation reaches this copy in two cases: an empty schedule being filled from the source document ([E-CTL-ACC-148](/kb/rules/e-ctl-acc-2/#e-ctl-acc-148)), and the replacement of an existing schedule when the template allocates payment by terms ([E-CTL-ACC-149](/kb/rules/e-ctl-acc-2/#e-ctl-acc-149)). It is never reached for point-of-sale Sales Invoices or opening documents ([E-CTL-ACC-146](/kb/rules/e-ctl-acc-2/#e-ctl-acc-146)).

**Conditions**

- Both callers in schedule generation copy only when automatic fetching is on.
- Schedule generation reaches this copy in two cases: an empty schedule being filled from the source document ([E-CTL-ACC-148](/kb/rules/e-ctl-acc-2/#e-ctl-acc-148)), and the replacement of an existing schedule when the template allocates payment by terms ([E-CTL-ACC-149](/kb/rules/e-ctl-acc-2/#e-ctl-acc-149)). It is never reached for point-of-sale Sales Invoices or opening documents ([E-CTL-ACC-146](/kb/rules/e-ctl-acc-2/#e-ctl-acc-146)).

**Evidence** [accounts_controller.py L3242–3276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3242-L3276) `AccountsController.fetch_payment_terms_from_order`; [accounts_controller.py L3136–3145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3136-L3145) `AccountsController.set_payment_schedule`

---

<a id="e-ctl-acc-154"></a>

### E-CTL-ACC-154 · Scale inherited payments

`calculation` · trigger `called-by:AccountsController.set_payment_schedule` · applies to Accounts transactions · confidence high

Amounts of copied terms are recomputed against the target totals. A row with an invoice portion gets payment and company payment as that percentage of the target totals, rounded at the source row precisions, with outstanding equal to the payment; an Amount-type discount is scaled by new payment over source payment and rounded at the source row `payment_amount` precision (zero if the source payment is zero). A row without a portion keeps the source payment amount as payment and outstanding and converts it with the conversion rate. Company outstanding always equals company payment. Schedule generation reaches this copy in two cases: an empty schedule being filled from the source document ([E-CTL-ACC-148](/kb/rules/e-ctl-acc-2/#e-ctl-acc-148)), and the replacement of an existing schedule when the template allocates payment by terms ([E-CTL-ACC-149](/kb/rules/e-ctl-acc-2/#e-ctl-acc-149)). It is never reached for point-of-sale Sales Invoices or opening documents ([E-CTL-ACC-146](/kb/rules/e-ctl-acc-2/#e-ctl-acc-146)).

**Conditions**

- A branch for non-automatic copying converts the source company amount by the conversion rate and leaves payment and outstanding unset on portion rows; schedule generation never reaches it because it copies only with automatic fetching on.
- Schedule generation reaches this copy in two cases: an empty schedule being filled from the source document ([E-CTL-ACC-148](/kb/rules/e-ctl-acc-2/#e-ctl-acc-148)), and the replacement of an existing schedule when the template allocates payment by terms ([E-CTL-ACC-149](/kb/rules/e-ctl-acc-2/#e-ctl-acc-149)). It is never reached for point-of-sale Sales Invoices or opening documents ([E-CTL-ACC-146](/kb/rules/e-ctl-acc-2/#e-ctl-acc-146)).

**Formula**

payment = total × `invoice_portion` / 100; discount (Amount type) = round(source discount × new payment / source payment, source `payment_amount` precision).

**Evidence** [accounts_controller.py L3266–3314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3266-L3314) `AccountsController.fetch_payment_terms_from_order`; [accounts_controller.py L3136–3145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3136-L3145) `AccountsController.set_payment_schedule`

---

<a id="e-ctl-acc-155"></a>

### E-CTL-ACC-155 · Final maturity

`defaulting` · trigger `called-by:AccountsController.validate_invoice_documents_schedule` · applies to Accounts transactions · confidence high

Use the latest populated schedule due date as header `due_date`. Preserve the current date when none are supplied.

**Conditions**

- Preserve the current date when none are supplied.

**Edge cases**

- Preserve the current date when none are supplied.

**Evidence** [accounts_controller.py L3316–3319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3316-L3319) `AccountsController.set_due_date`

---

<a id="e-ctl-acc-156"></a>

### E-CTL-ACC-156 · Term date checks

`validation` · trigger `validate` · applies to Sales Invoice, Sales Order, Quotation, Purchase Invoice, Purchase Order · confidence high

Every payment term row is date-checked, except on point-of-sale Sales Invoices. A row with a zero discount has its discount date cleared; a remaining discount date must not be later than the due date. On Sales Order and Quotation a due date earlier than the transaction date stops validation at once. Other rows are checked for repeated due dates across the table, and all repeats are reported together.

**Conditions**

- The discount date comparison is skipped when either date is missing.
- On invoices this check runs before the schedule is generated, so rows generated in the same validation are not date-checked then; on orders and quotations it runs after generation.

**Refused when**

- Reject a discount date later than the due date.
- On Sales Order or Quotation reject a due date before the transaction date, naming the row.
- Reject repeated due dates, listing each date and row.

**Edge cases**

- The posting-date floor is not applied by this check to invoices.

**Evidence** [accounts_controller.py L3321–3349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3321-L3349) `AccountsController.validate_payment_schedule_dates`; [accounts_controller.py L818–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L818-L823) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L829–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L829-L832) `AccountsController.validate_non_invoice_documents_schedule`; [document.py L2272–2297](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2297) `Document.validate_from_to_dates`

---

<a id="e-ctl-acc-157"></a>

### E-CTL-ACC-157 · Schedule reconciliation

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

The schedule must add up to the amount to be paid. Sum the payment and company payment amounts, each rounded at its own precision, and compare them with the expected totals of [E-CTL-ACC-147](/kb/rules/e-ctl-acc-2/#e-ctl-acc-147) after rounding both sides at grand total precision. A difference of more than 0.1 on either side is refused.

**Conditions**

- Skipped for point-of-sale Sales Invoices, opening documents and empty schedules.
- On sales and purchase invoices the check is not called when `ignore_default_payment_terms_template` is set, and returns never reach it.
- Sales Order, Purchase Order and Quotation always run it after generation.

**Refused when**

- Reject a schedule whose transaction or company total differs from the expected total by more than 0.1.

**Edge cases**

- A difference of exactly 0.1 is accepted.

**Evidence** [accounts_controller.py L3351–3378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3351-L3378) `AccountsController.validate_payment_schedule_amount`; [accounts_controller.py L3380–3407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3380-L3407) `AccountsController.get_payment_schedule_grand_totals`; [accounts_controller.py L818–826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L818-L826) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L829–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L829-L832) `AccountsController.validate_non_invoice_documents_schedule`

---

<a id="e-ctl-acc-158"></a>

### E-CTL-ACC-158 · Rounding switch

`defaulting` · trigger `called-by: tax and total rounding, amount in words, loyalty points, regional VAT` · applies to Accounts transactions · confidence high

Prefer `disable_rounded_total` whenever its field exists, even if false. Otherwise use the global setting.

**Conditions**

- Prefer `disable_rounded_total` whenever its field exists, even if false.
- Otherwise use the global setting.

**Settings**

- Global Defaults.`disable_rounded_total` controls documents lacking the local switch.

**Edge cases**

- Otherwise use the global setting.

**Evidence** [accounts_controller.py L3409–3413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3409-L3413) `AccountsController.is_rounded_total_disabled`

---

<a id="e-ctl-acc-159"></a>

### E-CTL-ACC-159 · Transfer offset

`defaulting` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

During validation of a sales or purchase invoice that is an internal transfer ([E-CTL-ACC-160](/kb/rules/e-ctl-acc-2/#e-ctl-acc-160)) and has no `unrealized_profit_loss_account`, fill it from the Company default. An account already chosen is kept.

**Conditions**

- Only Sales Invoice and Purchase Invoice call this.
- Only internal transfers with an empty account.

**Settings**

- Company.`unrealized_profit_loss_account` provides the transfer offset.

**Refused when**

- When the default is missing require an explicit account or company configuration.

**Edge cases**

- A company without a default account blocks the invoice until an account is chosen or configured.

**Evidence** [accounts_controller.py L3415–3433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3415-L3433) `AccountsController.set_inter_company_account`; [accounts_controller.py L388–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L388-L388) `AccountsController.validate`

---

<a id="e-ctl-acc-160"></a>

### E-CTL-ACC-160 · Internal transfer definition

`validation` · trigger `called-by: intercompany account default, sales and purchase invoice and receipt posting, pricing rule suppression, selling controller` · applies to Accounts transactions · confidence high

Require `is_internal_customer` for Sales Invoice, Delivery Note or Sales Order or `is_internal_supplier` for Purchase Invoice, Purchase Receipt or Purchase Order. Also require `represents_company` equal to company. All other cases are external for this test.

**Conditions**

- Require `is_internal_customer` for Sales Invoice, Delivery Note or Sales Order or `is_internal_supplier` for Purchase Invoice, Purchase Receipt or Purchase Order.
- Also require `represents_company` equal to company.
- All other cases are external for this test.

**Steps**

1. Require `is_internal_customer` for Sales Invoice, Delivery Note or Sales Order or `is_internal_supplier` for Purchase Invoice, Purchase Receipt or Purchase Order.
2. Also require `represents_company` equal to company.
3. All other cases are external for this test.

**Evidence** [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

---

<a id="e-ctl-acc-161"></a>

### E-CTL-ACC-161 · Common party eligibility

`automation` · trigger `on_submit` · applies to Sales Invoice, Purchase Invoice · confidence high

When a sales or purchase invoice is submitted and common party accounting is enabled, look for a Party Link whose secondary role and party are the invoice party. If there is one and the invoice has a nonzero outstanding amount, create the adjusting journal ([E-CTL-ACC-162](/kb/rules/e-ctl-acc-2/#e-ctl-acc-162)) that moves the balance to the primary party.

**Conditions**

- Other document types and a disabled setting do nothing.
- No link, or zero outstanding, does nothing.

**Settings**

- Accounts Settings.`enable_common_party_accounting` activates this flow.

**Edge cases**

- The link is one-directional: an invoice of the primary party finds no match.
- A negative outstanding, as on a return, also qualifies.
- The same lookup is used again when the journal is cancelled with the invoice ([E-CTL-ACC-406](/kb/rules/e-ctl-acc-4/#e-ctl-acc-406)).

**Evidence** [accounts_controller.py L3452–3460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3452-L3460) `AccountsController.process_common_party_accounting`; [accounts_controller.py L3462–3469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3462-L3469) `AccountsController.get_common_party_link`; [sales_invoice.py L654–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L654-L654) `SalesInvoice.on_submit`; [purchase_invoice.py L1026–1026](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1026-L1026) `PurchaseInvoice.on_submit`

**Tests cited** `TestSalesInvoice.test_sales_invoice_cancel_with_common_party_advance_jv`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-162"></a>

### E-CTL-ACC-162 · Dual party journal rows

`defaulting` · trigger `on_submit` · applies to Sales Invoice, Purchase Invoice, Journal Entry · confidence high

The adjusting document is a system-generated Journal Entry of voucher type Journal Entry, dated with the invoice posting date in the invoice company, with a remark naming the invoice type and number. One row carries the secondary (invoice) party: its party account, party type, party and a reference to the invoice. The other carries the primary party from the Party Link: its party account, party type and party, flagged as an advance except when the invoice is a return. Both rows get the invoice cost center, or the company default, and every active accounting dimension of the invoice header.

**Conditions**

- The secondary party comes from the invoice ([E-CTL-ACC-141](/kb/rules/e-ctl-acc-2/#e-ctl-acc-141)); the primary role and party come from the Party Link.

**Refused when**

- Refuse if the user may not select or read a resolved party account.

**Edge cases**

- Both accounts are the accounts configured for the parties, not the account recorded on the invoice.
- A return is not flagged as advance because the reversed direction would fail advance direction validation.

**Evidence** [accounts_controller.py L3471–3518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3471-L3518) `AccountsController.create_advance_and_reconcile`; [party.py L511–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L511-L513) `get_party_account`; [party.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L571-L576) `check_account_permission`

**Tests cited** `TestSalesInvoice.test_sales_invoice_cancel_with_common_party_advance_jv`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-163"></a>

### E-CTL-ACC-163 · Dual party settlement

`posting` · trigger `on_submit` · applies to Sales Invoice, Purchase Invoice · confidence high

The adjusting journal clears the invoice party balance by the absolute outstanding amount: the secondary row is a credit for an ordinary Sales Invoice or a purchase return and a debit for an ordinary Purchase Invoice or a sales return, and the primary row takes the opposite side. If either party account is not in company currency, both rows also get company currency amounts and exchange rates at the posting date. The journal is marked multi-currency accordingly (on both paths), the secondary row is appended first, and it is saved and submitted at once.

**Conditions**

- Reached only under [E-CTL-ACC-161](/kb/rules/e-ctl-acc-2/#e-ctl-acc-161).
- Multi-currency means either party account currency differs from the company currency.

**Steps**

1. Rate to company currency for each account is 1 when the account is in company currency, otherwise the posting-date exchange rate.
2. Secondary row account amount is the absolute outstanding; primary row account amount is that converted by the secondary-to-primary rate (1 when equal).
3. Both rows get the same company amount: outstanding times the secondary-to-company rate.
4. Without multi-currency only the account currency amounts are set on both rows; company amounts and rates are not set here.

**Settings**

- Accounts Settings.`enable_common_party_accounting` activates this flow.

**Edge cases**

- The amounts are not rounded in this step.
- A missing exchange rate is not checked here; the journal save and validation receive whatever the rate lookup returned.

**Formula**

company amount = |outstanding| × secondary rate; primary account amount = |outstanding| × secondary-to-primary rate.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| GL Entry (through the Journal Entry) | primary party account for ordinary Sales Invoice; secondary party account for ordinary Purchase Invoice | secondary party account for ordinary Sales Invoice; primary party account for ordinary Purchase Invoice | absolute invoice outstanding (converted) | returns swap the sides; cancelled with the invoice per E-CTL-ACC-406 |

**Evidence** [accounts_controller.py L3520–3567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3520-L3567) `AccountsController.create_advance_and_reconcile`; [accounts_controller.py L3452–3460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3452-L3460) `AccountsController.process_common_party_accounting`; [accounts_controller.py L3462–3469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3462-L3469) `AccountsController.get_common_party_link`; [accounts_controller.py L3471–3518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3471-L3518) `AccountsController.create_advance_and_reconcile`; [accounts_controller.py L4556–4564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4556-L4564) `_set_je_amounts`

---

<a id="e-ctl-acc-164"></a>

### E-CTL-ACC-164 · Conversion integrity

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

During sales and purchase invoice validation the company must have a default currency and the conversion rate must be nonzero. If the invoice currency is the company currency the rate must be exactly 1. A rate of 1 on a foreign currency invoice only raises a warning.

**Conditions**

- Called from Sales Invoice and Purchase Invoice validation.

**Refused when**

- Reject a missing company currency and request configuration.
- Reject an absent or zero exchange rate.
- Reject a nonunit rate when document and company currencies match.

**Edge cases**

- The sign of the rate is not checked here.

**Evidence** [accounts_controller.py L3569–3583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3569-L3583) `AccountsController.check_conversion_rate`; [sales_invoice.py L375–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L375-L375) `SalesInvoice.validate`; [purchase_invoice.py L319–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L319-L319) `PurchaseInvoice.validate`

---

<a id="e-ctl-acc-165"></a>

### E-CTL-ACC-165 · Asset book choice

`validation` · trigger `called-by: none found (no caller of check_finance_books in the source trees)` · applies to Accounts transactions · confidence medium

A helper requires a finance book choice for an asset item: when the asset has more than one finance book and the first of them is named, either the item row or the document header must name a finance book. No caller of this helper was found, so it does not currently enforce anything.

**Conditions**

- Assets with one or no finance book, or whose first book is blank, pass.

**Refused when**

- If both are missing request a book and identify the item and row.

**Open questions**

- No caller was found; a custom application could still call it.

**Evidence** [accounts_controller.py L3585–3594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3585-L3594) `AccountsController.check_finance_books`

---

<a id="e-ctl-acc-166"></a>

### E-CTL-ACC-166 · Detect accounting edits

`validation` · trigger `on_update_after_submit (Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry, Expense Claim)` · applies to Accounts transactions · confidence high

To decide whether an edit after submission changes accounting, compare the saved snapshot with the current document on the supplied header fields plus every accounting dimension, `cost_center` and project, then on the supplied child tables with their fields ([E-CTL-ACC-262](/kb/rules/e-ctl-acc-3/#e-ctl-acc-262)). Return true at the first difference and false when nothing differs.

**Conditions**

- Callers choose the header fields and the child tables with their fields.

**Edge cases**

- Child rows are compared by position over the previously saved rows, so a row appended at the end is not detected.
- A current table shorter than the saved one raises an index error instead of returning a result.
- The supplied header field list is extended in place.

**Evidence** [accounts_controller.py L3596–3614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3596-L3614) `AccountsController.check_if_fields_updated`; [accounts_controller.py L5496–5505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5496-L5505) `check_if_child_table_updated`; [sales_invoice.py L1039–1042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1039-L1042) `SalesInvoice.on_update_after_submit`

---

<a id="e-ctl-acc-167"></a>

### E-CTL-ACC-167 · Request accounting repost

`automation` · trigger `on_update_after_submit (when an accounting edit is detected: Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry, Expense Claim)` · applies to Accounts transactions · confidence high

Create a Repost Accounting Ledger for the company with this single voucher type and number. Ignore permissions, insert and submit.

**Conditions**

- Create a Repost Accounting Ledger for the company with this single voucher type and number.
- Ignore permissions, insert and submit.

**Evidence** [accounts_controller.py L3616–3622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3616-L3622) `AccountsController.repost_accounting_entries`; [sales_invoice.py L1039–1042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1039-L1042) `SalesInvoice.on_update_after_submit`

---

<a id="e-ctl-acc-168"></a>

### E-CTL-ACC-168 · Advance document hooks

`defaulting` · trigger `called-by: advance status, outstanding update, advance ledger cleanup, Payment Entry, Journal Entry and Payment Request logic` · applies to Sales Order, Purchase Order · confidence high

The doctypes that can hold advances come from application hooks: the receivable list, the payable list, or both concatenated with receivable first when no type is asked for. ERPNext registers Sales Order as receivable and Purchase Order as payable; other installed applications can add to the lists, for example HRMS adds Leave Encashment, Gratuity and Employee Advance as payable.

**Conditions**

- The result depends on which applications are installed.

**Evidence** [accounts_controller.py L3624–3625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3624-L3625) `AccountsController.get_advance_payment_doctypes`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`

---

<a id="e-ctl-acc-169"></a>

### E-CTL-ACC-169 · Annotate ledger currency

`state` · trigger `called-by: Sales Invoice and Purchase Invoice ledger row construction` · applies to Sales Invoice, Purchase Invoice · confidence high

Overwrite each ledger row with document transaction currency and conversion rate falling back to unity when falsy.

**Conditions**

- Overwrite each ledger row with document transaction currency and conversion rate falling back to unity when falsy.

**Edge cases**

- Payment Entry defines its own method of the same name and does not use this one.

**Evidence** [accounts_controller.py L3627–3630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3627-L3630) `AccountsController.set_transaction_currency_and_rate_in_gl_map`; [sales_invoice.py L2035–2035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2035-L2035) `SalesInvoice.get_gl_entries`; [payment_entry.py L1527–1529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1527-L1529) `PaymentEntry.set_transaction_currency_and_rate_in_gl_map`

---

<a id="e-ctl-acc-170"></a>

### E-CTL-ACC-170 · Drop mapped discounts

`state` · trigger `called-by:TransactionBase.process_item_selection (item changed); api:erpnext.controllers.accounts_controller.update_child_qty_rate; validate; client: item changes in the transaction form` · applies to Accounts transactions · confidence high

Any nonzero `mapped_additional_discount_amount` marks a mapped document. Clearing a row sets its mapped amount to zero and clears header `discount_amount` only when no mapped row remains. Cash treatment requires both `is_cash_or_non_trade_discount` and `discount_amount`.

**Conditions**

- Any nonzero `mapped_additional_discount_amount` marks a mapped document.
- Clearing a row sets its mapped amount to zero and clears header `discount_amount` only when no mapped row remains.
- Cash treatment requires both `is_cash_or_non_trade_discount` and `discount_amount`.

**Steps**

1. Any nonzero `mapped_additional_discount_amount` marks a mapped document.
2. Clearing a row sets its mapped amount to zero and clears header `discount_amount` only when no mapped row remains.
3. Cash treatment requires both `is_cash_or_non_trade_discount` and `discount_amount`.

**Edge cases**

- After a child quantity or rate update on a document that had mapped discounts, the header discount is zeroed if no mapped row survives.

**Evidence** [accounts_controller.py L3633–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3633-L3634) `AccountsController.has_mapped_discount`; [accounts_controller.py L3637–3638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3637-L3638) `AccountsController.has_cash_discount`; [accounts_controller.py L3640–3642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3640-L3642) `AccountsController.drop_mapped_discount`; [accounts_controller.py L3644–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3644-L3646) `AccountsController.clear_stale_mapped_discount_total`; [accounts_controller.py L5376–5378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5376-L5378) `update_child_qty_rate`

---

<a id="e-ctl-acc-171"></a>

### E-CTL-ACC-171 · Manual discount edits

`state` · trigger `validate` · applies to Accounts transactions · confidence high

Without a previous version do nothing. A change to `apply_discount_on`, `additional_discount_percentage` or `discount_amount` clears every current mapping if mappings exist, except for derived headers. A derived header uses Net Total, zero percentage and a discount equal to summed distributed amounts after rounding both sides at header precision. If the previous document had mappings and header stayed unchanged zero the header discount only if no current mapping remains.

**Conditions**

- Without a previous version do nothing.
- A change to `apply_discount_on`, `additional_discount_percentage` or `discount_amount` clears every current mapping if mappings exist, except for derived headers.
- A derived header uses Net Total, zero percentage and a discount equal to summed distributed amounts after rounding both sides at header precision.
- If the previous document had mappings and header stayed unchanged zero the header discount only if no current mapping remains.

**Steps**

1. Without a previous version do nothing.
2. A change to `apply_discount_on`, `additional_discount_percentage` or `discount_amount` clears every current mapping if mappings exist, except for derived headers.
3. A derived header uses Net Total, zero percentage and a discount equal to summed distributed amounts after rounding both sides at header precision.
4. If the previous document had mappings and header stayed unchanged zero the header discount only if no current mapping remains.

**Evidence** [accounts_controller.py L3658–3668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3658-L3668) `AccountsController.sync_mapped_discount_with_header`; [accounts_controller.py L3649–3656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3649-L3656) `AccountsController.is_discount_header_derived`; [accounts_controller.py L133–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L133-L133) `<module>`; [accounts_controller.py L3633–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3633-L3634) `AccountsController.has_mapped_discount`; [accounts_controller.py L3644–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3644-L3646) `AccountsController.clear_stale_mapped_discount_total`

---

<a id="e-ctl-acc-172"></a>

### E-CTL-ACC-172 · Same-side mapping

`validation` · trigger `called-by:AccountsController.before_mapping` · applies to Accounts transactions · confidence high

Require both types in the purchase set comprising Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice, or both in the sales set comprising Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice.

**Conditions**

- Require both types in the purchase set comprising Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice, or both in the sales set comprising Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice.

**Evidence** [accounts_controller.py L3670–3674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3670-L3674) `AccountsController.is_same_transaction_side`; [party.py L38–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L50) `<module>`

---

<a id="e-ctl-acc-173"></a>

### E-CTL-ACC-173 · Prepare mixed discounts

`state` · trigger `before_mapping` · applies to Accounts transactions · confidence high

Only with existing items and a same-side source protect an existing cash discount first. Otherwise treat discounts as different unless both amounts are zero or a nonzero target percentage equals the source percentage with the same basis. For differences calculate totals, move discounts onto items and remember the old item count.

**Conditions**

- Only with existing items and a same-side source protect an existing cash discount first.
- Otherwise treat discounts as different unless both amounts are zero or a nonzero target percentage equals the source percentage with the same basis.
- For differences calculate totals, move discounts onto items and remember the old item count.

**Steps**

1. Only with existing items and a same-side source protect an existing cash discount first.
2. Otherwise treat discounts as different unless both amounts are zero or a nonzero target percentage equals the source percentage with the same basis.
3. For differences calculate totals, move discounts onto items and remember the old item count.

**Edge cases**

- Otherwise treat discounts as different unless both amounts are zero or a nonzero target percentage equals the source percentage with the same basis.

**Evidence** [accounts_controller.py L3676–3685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3676-L3685) `AccountsController.before_mapping`; [accounts_controller.py L3709–3718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3709-L3718) `AccountsController.has_different_discount`

---

<a id="e-ctl-acc-174"></a>

### E-CTL-ACC-174 · Cash combination restriction

`validation` · trigger `called-by:AccountsController.before_mapping` · applies to Accounts transactions · confidence high

When preserving a target cash discount store its basis, additional percentage and amount in `mapped_cash_discount` only if the source has neither discount amount nor mapped discount.

**Conditions**

- When preserving a target cash discount store its basis, additional percentage and amount in `mapped_cash_discount` only if the source has neither discount amount nor mapped discount.

**Refused when**

- Reject a discounted source and identify the document whose discount cannot be combined.

**Evidence** [accounts_controller.py L3698–3707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3698-L3707) `AccountsController.keep_cash_discount`; [accounts_controller.py L133–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L133-L133) `<module>`

---

<a id="e-ctl-acc-175"></a>

### E-CTL-ACC-175 · Complete discount mapping

`state` · trigger `after_mapping` · applies to Accounts transactions · confidence high

Consume both temporary flags. Restore saved cash fields and recalculate first if available. Otherwise use ordinary mapped discount adjustment without a saved count or process the newly appended rows with that count.

**Conditions**

- Consume both temporary flags.
- Restore saved cash fields and recalculate first if available.
- Otherwise use ordinary mapped discount adjustment without a saved count or process the newly appended rows with that count.

**Steps**

1. Consume both temporary flags.
2. Restore saved cash fields and recalculate first if available.
3. Otherwise use ordinary mapped discount adjustment without a saved count or process the newly appended rows with that count.

**Edge cases**

- Otherwise use ordinary mapped discount adjustment without a saved count or process the newly appended rows with that count.

**Evidence** [accounts_controller.py L3687–3696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3687-L3696) `AccountsController.after_mapping`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-176"></a>

### E-CTL-ACC-176 · Isolate appended items

`state` · trigger `called-by:AccountsController.after_mapping` · applies to Accounts transactions · confidence high

When a mapping appended rows to a document whose earlier rows already carry per-unit discounts, only the appended rows receive the source discount: they are temporarily made the only items, the three header discount fields are copied from the source, the remaining-discount rule ([E-CTL-ACC-178](/kb/rules/e-ctl-acc-2/#e-ctl-acc-178)) is applied, totals are calculated and the discount is pushed onto those rows. The earlier rows are restored even on failure. If no row was appended, the header percentage and amount are set to zero. In both cases the whole document is then recalculated.

**Conditions**

- Reached only when mapping prepared per-unit discounts on existing rows ([E-CTL-ACC-173](/kb/rules/e-ctl-acc-2/#e-ctl-acc-173)).

**Edge cases**

- If copying or calculating fails, the original rows are put back before the error propagates.

**Evidence** [accounts_controller.py L3720–3730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3720-L3730) `AccountsController.apply_source_discount_to_mapped_items`; [accounts_controller.py L3733–3739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3733-L3739) `AccountsController.mapped_items_only`; [accounts_controller.py L133–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L133-L133) `<module>`

---

<a id="e-ctl-acc-177"></a>

### E-CTL-ACC-177 · Preserve per-unit discount

`calculation` · trigger `called-by:AccountsController.before_mapping` · applies to Accounts transactions · confidence high

Only with a nonzero header discount and no existing mapping assign per-stock-unit discounts on rows with nonzero stock quantity. Leave other rows unchanged. Use quantity times conversion factor, treating a missing or zero factor as unity.

**Conditions**

- Only with a nonzero header discount and no existing mapping assign per-stock-unit discounts on rows with nonzero stock quantity.

**Steps**

1. Only with a nonzero header discount and no existing mapping assign per-stock-unit discounts on rows with nonzero stock quantity.
2. Leave other rows unchanged.
3. Use quantity times conversion factor, treating a missing or zero factor as unity.

**Formula**

`mapped_additional_discount_amount` = `distributed_discount_amount` / stock quantity rounded at mapped field precision.

**Evidence** [accounts_controller.py L3741–3751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3741-L3751) `AccountsController.move_additional_discount_to_items`; [accounts_controller.py L5742–5743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5742-L5743) `get_qty_in_stock_uom`

---

<a id="e-ctl-acc-178"></a>

### E-CTL-ACC-178 · Fixed discount mapping scope

`validation` · trigger `called-by:AccountsController.after_mapping; called-by:AccountsController.apply_source_discount_to_mapped_items` · applies to Accounts transactions · confidence high

Require the same sales or purchase side, discount amount fields on both documents and a nonzero source discount. When any source item carries a mapped discount, zero only the target header discount if no target item retains a mapped discount. Otherwise preserve the header in this branch. Recalculate taxes and totals and exit in either case. For unmapped sources always skip a populated additional percentage. Also skip same-type targets unless marked as returns.

**Conditions**

- Both documents are on the same sales or purchase side and both have a discount amount field.
- The source discount amount is nonzero.
- A source with any mapped item discount takes the recalculation branch before the percentage test.

**Evidence** [accounts_controller.py L3753–3789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3753-L3789) `AccountsController.set_discount_amount_after_mapping`; [accounts_controller.py L3633–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3633-L3634) `AccountsController.has_mapped_discount`; [accounts_controller.py L3644–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3644-L3646) `AccountsController.clear_stale_mapped_discount_total`; [accounts_controller.py L3670–3674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3670-L3674) `AccountsController.is_same_transaction_side`; [party.py L38–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L50) `<module>`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-179"></a>

### E-CTL-ACC-179 · Prior header consumption

`calculation` · trigger `called-by:AccountsController.after_mapping` · applies to Accounts transactions · confidence high

For a source with a plain discount amount, work out how much of it submitted documents of the target type have already used. A same-type return counts the header discounts of submitted returns against the source. A different-type target finds the first standard link field to the source type in the child table named by the target `items` field, then counts submitted target documents linked through it, leaving out any that have a mapped discount on a row. If no such link field exists the target discount is left unchanged.

**Conditions**

- Same transaction side, discount fields on both documents and a nonzero source discount.
- Sources with mapped item discounts or an additional percentage are excluded earlier.
- A same-type target that is not a return is excluded.

**Formula**

Consumption = sum of nonzero `discount_amount` of the eligible submitted documents.

**Evidence** [accounts_controller.py L3791–3833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3791-L3833) `AccountsController.set_discount_amount_after_mapping`; [accounts_controller.py L3753–3789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3753-L3789) `AccountsController.set_discount_amount_after_mapping`; [accounts_controller.py L3633–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3633-L3634) `AccountsController.has_mapped_discount`; [accounts_controller.py L3644–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3644-L3646) `AccountsController.clear_stale_mapped_discount_total`; [accounts_controller.py L3670–3674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3670-L3674) `AccountsController.is_same_transaction_side`; [party.py L38–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L50) `<module>`

---

<a id="e-ctl-acc-180"></a>

### E-CTL-ACC-180 · Remaining mapped discount

`calculation` · trigger `called-by:AccountsController.after_mapping` · applies to Accounts transactions · confidence high

After the eligibility and selection checks in [E-CTL-ACC-178](/kb/rules/e-ctl-acc-2/#e-ctl-acc-178) and [E-CTL-ACC-179](/kb/rules/e-ctl-acc-2/#e-ctl-acc-179), stop if the query returns no row. Convert the first sum to a number, using zero for null. Only a marked same-type return negates prior consumption and omits item consumption. For every other eligible mapping, including different-type returns, add prior linked item consumption calculated under [E-CTL-ACC-181](/kb/rules/e-ctl-acc-2/#e-ctl-acc-181). Leave the target unchanged for zero combined usage. Subtract adjusted usage from the source discount and floor at zero. Negate a nonzero remainder only for a same-type return, then round at target discount precision, store even zero and recalculate taxes and totals.

**Conditions**

- After the eligibility and selection checks in [E-CTL-ACC-178](/kb/rules/e-ctl-acc-2/#e-ctl-acc-178) and [E-CTL-ACC-179](/kb/rules/e-ctl-acc-2/#e-ctl-acc-179), stop if the query returns no row.
- Convert the first sum to a number, using zero for null.
- Only a marked same-type return negates prior consumption and omits item consumption.
- For every other eligible mapping, including different-type returns, add prior linked item consumption calculated under [E-CTL-ACC-181](/kb/rules/e-ctl-acc-2/#e-ctl-acc-181).
- Leave the target unchanged for zero combined usage.
- Negate a nonzero remainder only for a same-type return, then round at target discount precision, store even zero and recalculate taxes and totals.

**Steps**

1. After the eligibility and selection checks in [E-CTL-ACC-178](/kb/rules/e-ctl-acc-2/#e-ctl-acc-178) and [E-CTL-ACC-179](/kb/rules/e-ctl-acc-2/#e-ctl-acc-179), stop if the query returns no row.
2. Convert the first sum to a number, using zero for null.
3. Only a marked same-type return negates prior consumption and omits item consumption.
4. For every other eligible mapping, including different-type returns, add prior linked item consumption calculated under [E-CTL-ACC-181](/kb/rules/e-ctl-acc-2/#e-ctl-acc-181).
5. Leave the target unchanged for zero combined usage.
6. Subtract adjusted usage from the source discount and floor at zero.
7. Negate a nonzero remainder only for a same-type return, then round at target discount precision, store even zero and recalculate taxes and totals.

**Formula**

Before field rounding, the result is the return sign times max(source `discount_amount` − adjusted use, 0).

**Evidence** [accounts_controller.py L3835–3855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3835-L3855) `AccountsController.set_discount_amount_after_mapping`; [accounts_controller.py L3791–3833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3791-L3833) `AccountsController.set_discount_amount_after_mapping`; [accounts_controller.py L3753–3789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3753-L3789) `AccountsController.set_discount_amount_after_mapping`; [accounts_controller.py L3633–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3633-L3634) `AccountsController.has_mapped_discount`; [accounts_controller.py L3644–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3644-L3646) `AccountsController.clear_stale_mapped_discount_total`; [accounts_controller.py L3670–3674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3670-L3674) `AccountsController.is_same_transaction_side`; [accounts_controller.py L3857–3878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3857-L3878) `AccountsController.get_mapped_discount_applied`; [party.py L38–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L50) `<module>`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-181"></a>

### E-CTL-ACC-181 · Previous mapped consumption

`calculation` · trigger `called-by:AccountsController.set_discount_amount_after_mapping` · applies to Accounts transactions · confidence high

Sum nonzero mapped discounts on submitted child rows linked through the selected source field. If source distributed sum is zero return the sum directly. Otherwise scale by the header to distributed ratio.

**Conditions**

- Sum nonzero mapped discounts on submitted child rows linked through the selected source field.
- If source distributed sum is zero return the sum directly.
- Otherwise scale by the header to distributed ratio.

**Steps**

1. Sum nonzero mapped discounts on submitted child rows linked through the selected source field.
2. If source distributed sum is zero return the sum directly.
3. Otherwise scale by the header to distributed ratio.

**Edge cases**

- If source distributed sum is zero return the sum directly.
- Otherwise scale by the header to distributed ratio.

**Formula**

Applied = sum(`mapped_additional_discount_amount` × `qty` × `conversion_factor`) × source `discount_amount` / sum of source `distributed_discount_amount` when denominator is nonzero.

**Evidence** [accounts_controller.py L3857–3878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3857-L3878) `AccountsController.get_mapped_discount_applied`

---

<a id="e-ctl-acc-182"></a>

### E-CTL-ACC-182 · Account tax lookup

`permission` · trigger `api:erpnext.controllers.accounts_controller.get_tax_rate; client: tax row account selection (E-CTL-ACC-358)` · applies to Accounts transactions · confidence high

Require select access when the user has only select permission on Account, otherwise read access on the named account. Return cached `tax_rate` and `account_name`.

**Conditions**

- Require select access when the user has only select permission on Account, otherwise read access on the named account.
- Return cached `tax_rate` and `account_name`.

**Refused when**

- Deny the lookup when the selected permission fails.

**Edge cases**

- Require select access when the user has only select permission on Account, otherwise read access on the named account.
- Return cached `tax_rate` and `account_name`.

**Evidence** [accounts_controller.py L3882–3887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3882-L3887) `get_tax_rate`; [accounts.js L144–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L144-L153) `<module>`

---

<a id="e-ctl-acc-183"></a>

### E-CTL-ACC-183 · Restrict tax master types

`permission` · trigger `called-by:_get_default_taxes_and_charges; called-by:_get_taxes_and_charges` · applies to Accounts transactions · confidence high

Only Sales Taxes and Charges Template and Purchase Taxes and Charges Template are valid master types. The name argument does not constrain this test.

**Conditions**

- Only Sales Taxes and Charges Template and Purchase Taxes and Charges Template are valid master types.

**Refused when**

- Reject any other type with a permission error identifying an invalid tax master.

**Evidence** [accounts_controller.py L3895–3902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3895-L3902) `validate_tax_master`; [accounts_controller.py L3892–3892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3892-L3892) `<module>`; [accounts_controller.py L3917–3917](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3917-L3917) `_get_default_taxes_and_charges`; [accounts_controller.py L3943–3943](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3943-L3943) `_get_taxes_and_charges`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-184"></a>

### E-CTL-ACC-184 · Default template access

`permission` · trigger `api:erpnext.controllers.accounts_controller.get_default_taxes_and_charges` · applies to Accounts transactions · confidence high

Resolve default taxes first. Require select permission on a returned template identity before returning the response. Skip this test for empty results.

**Conditions**

- Require select permission on a returned template identity before returning the response.
- Skip this test for empty results.

**Refused when**

- Deny a default template the caller cannot select.

**Edge cases**

- Skip this test for empty results.

**Evidence** [accounts_controller.py L3906–3910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3906-L3910) `get_default_taxes_and_charges`

---

<a id="e-ctl-acc-185"></a>

### E-CTL-ACC-185 · Company tax replacement

`defaulting` · trigger `called-by:get_default_taxes_and_charges; called-by:Opportunity to Quotation mapping` · applies to Accounts transactions · confidence high

Choose the tax template that fits a company. Without a company return an empty result. After checking that the master type is a tax template, return nothing when the supplied template already belongs to the company, meaning no replacement. Otherwise return the company template flagged `is_default` together with a copy of its tax rows; if the company has no default template, both values are empty.

**Conditions**

- A company is given and the master type is a tax template.

**Edge cases**

- Returning nothing and returning empty values are different outcomes: the first keeps the supplied template.

**Evidence** [accounts_controller.py L3913–3929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3913-L3929) `_get_default_taxes_and_charges`; [party.py L135–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L135-L136) `get_default_tax_template`; [party.py L135–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L135-L136) `get_default_tax_template`

---

<a id="e-ctl-acc-186"></a>

### E-CTL-ACC-186 · Explicit template access

`permission` · trigger `api:erpnext.controllers.accounts_controller.get_taxes_and_charges` · applies to Accounts transactions · confidence high

For a populated master name require select permission before fetching template rows. An empty name bypasses permission lookup.

**Conditions**

- For a populated master name require select permission before fetching template rows.
- An empty name bypasses permission lookup.

**Refused when**

- Refuse a named template without select access.

**Edge cases**

- An empty name bypasses permission lookup.

**Evidence** [accounts_controller.py L3933–3936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3933-L3936) `get_taxes_and_charges`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-187"></a>

### E-CTL-ACC-187 · Copy tax children

`defaulting` · trigger `called-by:get_taxes_and_charges; called-by: default tax template choice, template append on transactions, Delivery Note, selling and buying controllers` · applies to Accounts transactions · confidence high

Without a name return no result. Otherwise validate the type, load its template and return taxes in stored order stripped of doctype, name, owner, creation, modified, `modified_by`, `docstatus`, `idx`, parent, parentfield and parenttype.

**Conditions**

- Without a name return no result.
- Otherwise validate the type, load its template and return taxes in stored order stripped of doctype, name, owner, creation, modified, `modified_by`, `docstatus`, `idx`, parent, parentfield and parenttype.

**Edge cases**

- Without a name return no result.
- Otherwise validate the type, load its template and return taxes in stored order stripped of doctype, name, owner, creation, modified, `modified_by`, `docstatus`, `idx`, parent, parentfield and parenttype.

**Evidence** [accounts_controller.py L3939–3959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3939-L3959) `_get_taxes_and_charges`; [__init__.py L86–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L86-L98) `<module>`

---

<a id="e-ctl-acc-188"></a>

### E-CTL-ACC-188 · Required exchange factor

`validation` · trigger `called-by: tax and total calculation (foreign currency only), item detail lookup, Blanket Order pricing` · applies to Accounts transactions · confidence high

Check the supplied rate for truthiness using the company default currency for the diagnostic. No sign check occurs here.

**Conditions**

- Tax calculation calls it only when the document currency is set and differs from the company currency; otherwise it forces the currency to the company currency and the rate to 1.

**Refused when**

- For zero or missing rates request the labeled rate and suggest an exchange record for that pair.

**Evidence** [accounts_controller.py L3962–3972](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3962-L3972) `validate_conversion_rate`; [taxes_and_totals.py L199–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L199-L208) `calculate_taxes_and_totals.validate_conversion_rate`

---

<a id="e-ctl-acc-189"></a>

### E-CTL-ACC-189 · Direct charge reference

`validation` · trigger `called-by:calculate_taxes_and_totals.initialize_taxes; called-by: tax template validation; called-by:PaymentEntry tax validation` · applies to Accounts transactions · confidence high

Actual, On Net Total and On Paid Amount do not accept a populated `row_id`. After validation clear the rate on Actual charges.

**Conditions**

- Tax calculation runs this check only on the pass before the header discount has been applied (`discount_amount_applied` not set).

**Refused when**

- Reject a supplied reference and explain that it belongs on dependent charges.

**Evidence** [accounts_controller.py L3975–3979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3975-L3979) `validate_taxes_and_charges`; [accounts_controller.py L3996–3997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3996-L3997) `validate_taxes_and_charges`; [taxes_and_totals.py L369–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L369-L372) `calculate_taxes_and_totals.initialize_taxes`

---

<a id="e-ctl-acc-190"></a>

### E-CTL-ACC-190 · Dependent tax order

`validation` · trigger `called-by:calculate_taxes_and_totals.initialize_taxes; called-by: tax template validation; called-by:PaymentEntry tax validation` · applies to Accounts transactions · confidence high

On Previous Row Amount and On Previous Row Total require a populated earlier `row_id`. Compare integer indices without a separate positive lower bound.

**Conditions**

- Applies to On Previous Row Amount and On Previous Row Total.
- Tax calculation runs it only while `discount_amount_applied` is not set.

**Refused when**

- Reject either dependent type on the first row.
- On later rows reject an absent reference and identify the row and table.
- Refuse a reference at or after the current row.

**Edge cases**

- There is no lower bound, so a reference of 0 or a negative number given as text passes this check.

**Evidence** [accounts_controller.py L3980–3994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3980-L3994) `validate_taxes_and_charges`; [taxes_and_totals.py L369–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L369-L372) `calculate_taxes_and_totals.initialize_taxes`

---

<a id="e-ctl-acc-191"></a>

### E-CTL-ACC-191 · Posting account validity

`validation` · trigger `called-by: Sales and Purchase Invoice tax and item account validation, tax template validation, Journal Entry, Tax Withholding Category, party accounts, India Compliance Bill of Entry` · applies to Accounts transactions · confidence high

Check the cached company of the given account before checking group status. Include supplied context and row in diagnostics.

**Conditions**

- Check the cached company of the given account before checking group status.

**Steps**

1. Check the cached company of the given account before checking group status.
2. Include supplied context and row in diagnostics.

**Refused when**

- Reject an account outside the given company.
- Reject a group and request an individual account.

**Evidence** [accounts_controller.py L4000–4016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4000-L4016) `validate_account_head`

---

<a id="e-ctl-acc-192"></a>

### E-CTL-ACC-192 · Exclude party accounts

`validation` · trigger `called-by: Sales and Purchase Invoice tax validation, tax template validation, AccountsController.validate_tax_account_company` · applies to Accounts transactions · confidence high

Read the cached account type. Only Receivable and Payable are excluded by this test.

**Conditions**

- Only Receivable and Payable are excluded by this test.

**Refused when**

- Reject either party type for the requested context and request another account for the row.

**Evidence** [accounts_controller.py L4019–4027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4019-L4027) `validate_account_is_not_party_account`

---

<a id="e-ctl-acc-193"></a>

### E-CTL-ACC-193 · Tax cost center

`validation` · trigger `called-by:valdiate_taxes_and_charges_template` · applies to Accounts transactions · confidence high

Ignore a missing `cost_center`. Otherwise require its cached company to match the document company.

**Conditions**

- Ignore a missing `cost_center`.
- Otherwise require its cached company to match the document company.

**Refused when**

- Reject a mismatch identifying row, center and company.

**Edge cases**

- Ignore a missing `cost_center`.
- Otherwise require its cached company to match the document company.

**Evidence** [accounts_controller.py L4030–4042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4030-L4042) `validate_cost_center`

---

<a id="e-ctl-acc-194"></a>

### E-CTL-ACC-194 · Inclusive fixed charge

`validation` · trigger `called-by:calculate_taxes_and_totals.initialize_taxes; called-by: tax template validation; called-by:PaymentEntry tax validation; client: inclusive checkbox (E-CTL-ACC-359)` · applies to Accounts transactions · confidence high

Only check rows whose `included_in_print_rate` is numerically enabled. Fixed Actual charges must remain exclusive.

**Conditions**

- Only check rows whose `included_in_print_rate` is numerically enabled.
- Fixed Actual charges must remain exclusive.

**Refused when**

- Reject an inclusive Actual row and identify its index.

**Evidence** [accounts_controller.py L4045–4045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4045-L4045) `validate_inclusive_tax`; [accounts_controller.py L4053–4060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4053-L4060) `validate_inclusive_tax`; [taxes_and_totals.py L369–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L369-L372) `calculate_taxes_and_totals.initialize_taxes`

**Tests cited** `TestSalesInvoice.test_inclusive_rate_validations`

---

<a id="e-ctl-acc-195"></a>

### E-CTL-ACC-195 · Inclusive prerequisites

`validation` · trigger `called-by:calculate_taxes_and_totals.initialize_taxes; called-by: tax template validation; called-by:PaymentEntry tax validation; client: inclusive checkbox (E-CTL-ACC-359)` · applies to Accounts transactions · confidence medium

For inclusive On Previous Row Amount require inclusion on the referenced row. For inclusive On Previous Row Total require inclusion on every row through the reference. Then disallow category Valuation for inclusive taxes.

**Conditions**

- For inclusive On Previous Row Amount require inclusion on the referenced row.
- For inclusive On Previous Row Total require inclusion on every row through the reference.
- Then disallow category Valuation for inclusive taxes.

**Steps**

1. For inclusive On Previous Row Amount require inclusion on the referenced row.
2. For inclusive On Previous Row Total require inclusion on every row through the reference.
3. Then disallow category Valuation for inclusive taxes.

**Refused when**

- When a prerequisite fails report the dependent row and required row or range.
- Reject inclusive valuation-only charges.

**Edge cases**

- The valuation check comes last in the same chain, so it also applies to previous-row charges that passed their prerequisite.
- The row range for the previous-total refusal is formatted as an integer; the reference field is stored as text, so a text value would raise a formatting error instead of the intended message.

**Open questions**

- Whether the reference row is always converted to a number before this check for the previous-total case.

**Evidence** [accounts_controller.py L4061–4072](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4061-L4072) `validate_inclusive_tax`; [accounts_controller.py L4046–4051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4046-L4051) `validate_inclusive_tax._on_previous_row_error`; [accounts_controller.py L4053–4053](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4053-L4053) `validate_inclusive_tax`; [taxes_and_totals.py L369–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L369-L372) `calculate_taxes_and_totals.initialize_taxes`; [sales_taxes_and_charges.json L50–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges/sales_taxes_and_charges.json#L50-L54) `<module>`

**Tests cited** `TestSalesInvoice.test_inclusive_rate_validations`

---

<a id="e-ctl-acc-196"></a>

### E-CTL-ACC-196 · Valuation deduction exception

`validation` · trigger `validate: BuyingController.validate_deduct_with_valuation_taxes on buying documents; validate: PurchaseTaxesandChargesTemplate.validate on the purchase tax template` · applies to Buying transactions, Purchase Taxes and Charges Template · confidence high

A tax row whose `category` is Valuation and whose `add_deduct_tax` is Deduct is refused unless its account is in a set of allowed accounts; no other combination is checked. A Purchase Taxes and Charges Template passes no allowed set, so it can never contain such a row. A buying document allows an account when a purchase tax row that is not a draft, on one of its source documents, already uses that account with the same Valuation and Deduct combination. The source names are the `purchase_order`, `purchase_receipt`, `purchase_invoice` and `supplier_quotation` links of the items, plus `amended_from`, `return_against` and the `reference_document` of an `auto_repeat`.

**Conditions**

- The row has category Valuation and direction Deduct.
- On a buying document the source lookup runs only when at least one such row exists and at least one source name is populated; otherwise the allowed set is empty.

**Refused when**

- The tax row is Valuation with Deduct and its account is not in the allowed set; the message names the row and the invalid combination.

**Edge cases**

- The source tax rows are matched by parent name only, with no parent type filter, so submitted and cancelled sources both count.
- A row with category Valuation and Total is not treated as this combination.

**Evidence** [accounts_controller.py L4079–4093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4079-L4093) `validate_deduct_with_valuation_category`; [accounts_controller.py L4075–4076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4075-L4076) `is_deduct_with_valuation`; [buying_controller.py L641–644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L641-L644) `BuyingController.validate_deduct_with_valuation_taxes`; [buying_controller.py L646–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L646-L652) `BuyingController.get_deduct_with_valuation_source_names`; [buying_controller.py L654–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L654-L672) `BuyingController.get_deduct_with_valuation_heads_from_source`; [purchase_taxes_and_charges_template.py L35–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.py#L35-L37) `PurchaseTaxesandChargesTemplate.validate`

---

<a id="e-ctl-acc-197"></a>

### E-CTL-ACC-197 · Ledger account amounts

`calculation` · trigger `called-by:AccountsController.get_gl_dict, used by every document that builds general ledger rows` · applies to all transactions · confidence high

While building a general ledger row, the controller prepares account currency amounts when the row has an account and the document is not a Journal Entry, Payment Entry or Period Closing Voucher. The rate is the `transaction_exchange_rate` supplied by the caller, or otherwise the document `conversion_rate`. If the rate is empty or zero and the account currency differs from the company currency, the row is refused, even when account currency amounts were already supplied. Otherwise the account currency is written to the row. A debit or credit in account currency that is empty or zero, while the company currency amount is not zero, is filled from that company amount (`debit_in_account_currency` from `debit`, `credit_in_account_currency` from `credit`): copied unchanged when the account currency equals the company currency, otherwise divided by the rate and rounded to 2 decimals; a supplied non-zero value is kept.

**Conditions**

- The row has an account and the document type is not one of the three excluded types.
- Debit and credit are filled independently.

**Refused when**

- The account currency differs from the company currency and no exchange rate is available; the message names the account and its currency.

**Edge cases**

- The rounding precision is fixed at 2 whatever the currency precision is.
- Negative company amounts are non-zero and are converted like positive ones.

**Formula**

account currency amount = company amount when the currencies are equal, otherwise company amount / rate rounded to 2 decimal places

**Evidence** [accounts_controller.py L4096–4117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4096-L4117) `set_balance_in_account_currency`; [accounts_controller.py L1743–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1743-L1766) `AccountsController.get_gl_dict`

---

<a id="e-ctl-acc-198"></a>

### E-CTL-ACC-198 · Journal advances

`defaulting` · trigger `called-by:AccountsController.get_advance_entries, which runs from AccountsController.set_advances, from AccountsController._set_advances during advance allocation, and from AccountsController.validate_advance_entries` · applies to Sales Invoice, Purchase Invoice, POS Invoice · confidence high

Journal advances are read from submitted Journal Entries joined to their account rows where `is_advance` is Yes and the account, party type and party match the candidates. For party type Customer the row must have a positive `credit_in_account_currency`; for every other party type a positive `debit_in_account_currency`. Rows with a null or blank `reference_name` qualify when unallocated rows are requested, and rows whose `reference_type` is the order document type and whose name is in the order list qualify when that list is not empty. Each result carries the journal name, its remark, the amount from the column chosen by the caller, the row name, the referenced order and the row exchange rate, ordered by posting date. The reference test is applied only when at least one of these two alternatives exists: when unallocated rows are not requested and the order list is empty, no reference filter is added and every advance row of the party qualifies.

**Conditions**

- The journal is submitted.
- The two reference alternatives are combined with OR.

**Edge cases**

- When unallocated rows are not requested and the order list is empty, no reference filter is added at all, so every matching advance row is returned whatever it references.
- The query has no company filter; the company is bound only through the candidate accounts.
- Advance allocation reads no advances at all for a return document (`is_return`).

**Evidence** [accounts_controller.py L4120–4175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4120-L4175) `get_advance_journal_entries`; [accounts_controller.py L1965–1999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1965-L1999) `AccountsController.get_advance_entries`; [accounts_controller.py L1923–1930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1923-L1930) `AccountsController._set_advances`

---

<a id="e-ctl-acc-199"></a>

### E-CTL-ACC-199 · Allocated payment candidates

`defaulting` · trigger `called-by:get_advance_payment_entries_for_regional (from AccountsController.get_advance_entries and PaymentReconciliation.get_payment_entries); an installed regional app (India Compliance) replaces that entry point and calls get_advance_payment_entries itself` · applies to Sales Invoice, Purchase Invoice, POS Invoice, Payment Reconciliation · confidence high

Advance payment selection first looks for allocated advances, but only when the order list is non-empty or `against_all_orders` is true. It joins the Payment Entry Reference rows of the common payment query ([E-CTL-ACC-201](/kb/rules/e-ctl-acc-2/#e-ctl-acc-201)) whose `reference_doctype` is the order document type, and restricts their `reference_name` to the order list only when that list is non-empty. Every matching reference row is returned as its own record with its `allocated_amount`, its row name, the order it references and the separate-account flag, without a sign filter and without merging rows of the same payment. The default is no order list, `against_all_orders` false and `include_unallocated` true, so with no orders and unallocated payments disabled the result is empty.

**Conditions**

- A non-empty order list is given or all orders are requested.
- All orders with an empty order list leaves the referenced names unrestricted.

**Edge cases**

- Allocated records always come before unallocated records ([E-CTL-ACC-200](/kb/rules/e-ctl-acc-2/#e-ctl-acc-200)) in the returned list.
- The default provider entry point only forwards to this selection.

**Evidence** [accounts_controller.py L4178–4180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4178-L4180) `get_advance_payment_entries_for_regional`; [accounts_controller.py L4183–4222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4183-L4222) `get_advance_payment_entries`; [accounts_controller.py L4223–4237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4223-L4237) `get_advance_payment_entries`; [accounts_controller.py L2001–2011](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2001-L2011) `AccountsController.get_advance_entries`; [payment_reconciliation.py L222–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L222-L231) `PaymentReconciliation.get_payment_entries`; [hooks.py L386–388](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L386-L388) `<module>`

---

<a id="e-ctl-acc-200"></a>

### E-CTL-ACC-200 · Unallocated candidates

`defaulting` · trigger `called-by:get_advance_payment_entries` · applies to Sales Invoice, Purchase Invoice, POS Invoice, Payment Reconciliation · confidence high

When `include_unallocated` is true, which is the default, a second and independent common payment query selects each payment whose `unallocated_amount` is strictly above zero, reports that balance as the amount and appends the results after the allocated ones. The allocated and the unallocated query receive the same party type, party, candidate accounts, default advance account, limit and filter conditions. Because each query applies the limit on its own, the combined list can hold up to twice the limit.

**Conditions**

- `include_unallocated` is true.

**Edge cases**

- The default advance account, limit and conditions are all absent unless the caller passes them.

**Evidence** [accounts_controller.py L4183–4207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4183-L4207) `get_advance_payment_entries`; [accounts_controller.py L4223–4237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4223-L4237) `get_advance_payment_entries`

---

<a id="e-ctl-acc-201"></a>

### E-CTL-ACC-201 · Payment account selection

`defaulting` · trigger `called-by:get_advance_payment_entries` · applies to Accounts transactions · confidence high

The common advance query selects submitted Payment Entries of the given party type and party. The `account_type` of the Party Type decides the direction: Receivable means `payment_type` Receive, account field `paid_from` and `source_exchange_rate`; anything else means Pay, `paid_to` and `target_exchange_rate`. The account field must be one of the candidate accounts, or, when a default advance account is given, equal that account on a payment with `book_advance_payments_in_separate_party_account` set. Each result carries the payment name, posting date, remarks, that flag, the selected account and its currency and the exchange rate. Results are ordered by posting date, and a limit is applied only when its value is non-zero and present.

**Conditions**

- The payment is submitted and its direction matches the party account type.

**Edge cases**

- The query has no company filter of its own; without filter conditions ([E-CTL-ACC-202](/kb/rules/e-ctl-acc-2/#e-ctl-acc-202)) only the candidate accounts restrict the company.

**Evidence** [accounts_controller.py L4240–4287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4240-L4287) `get_common_query`; [accounts_controller.py L4332–4335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4332-L4335) `get_common_query`

---

<a id="e-ctl-acc-202"></a>

### E-CTL-ACC-202 · Filter payment candidates

`permission` · trigger `called-by:get_advance_payment_entries, with conditions built by PaymentReconciliation.get_payment_entries` · applies to Payment Reconciliation · confidence high

Filter conditions are applied only when a condition mapping is passed. The `company` must then be equal, a `name` filter matches any payment name containing the text, and `from_payment_date` and `to_payment_date` are inclusive posting date bounds. Only when `get_payments` is exactly true are `cost_center`, the accounting dimensions, `minimum_payment_amount` and `maximum_payment_amount` applied. A single dimension value must match exactly; a list of values must contain the payment value, and an empty or missing value also passes unless strict user permissions are on. Both amount bounds are inclusive and compare the payment `unallocated_amount`, and all filters are combined with AND.

**Conditions**

- A condition mapping is passed; `company` is read without a fallback.
- Each optional filter applies only when its value is non-empty and non-zero.

**Settings**

- System Settings `apply_strict_user_permissions`: when on, a payment with a blank dimension no longer passes a list of allowed values.

**Edge cases**

- The same conditions go to the allocated search, so a minimum or maximum amount filters allocated references by the unallocated balance of their payment; a fully allocated payment is dropped by any positive minimum.

**Evidence** [accounts_controller.py L4289–4330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4289-L4330) `get_common_query`; [accounts_controller.py L4199–4206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4199-L4206) `get_advance_payment_entries`; [payment_reconciliation.py L193–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L193-L208) `PaymentReconciliation.get_payment_entries`

---

<a id="e-ctl-acc-203"></a>

### E-CTL-ACC-203 · Past due threshold

`calculation` · trigger `scheduler:daily_maintenance` · applies to Sales Invoice, Purchase Invoice · confidence high

The daily overdue update treats a Sales Invoice or Purchase Invoice as past due on its schedule when the amount already settled is less than the amount that fell due. The due amount is the sum over Payment Schedule rows whose parent is the invoice and whose `due_date` is strictly before today. The settled amount is the invoice total less `outstanding_amount`. When `party_account_currency` differs from `currency`, the base schedule amounts and base totals are used. The total is the grand total when `disable_rounded_total` is set and the rounded total otherwise.

**Conditions**

- Both invoice types are processed the same way.

**Edge cases**

- An invoice with no schedule row due before today has an empty sum, which the code does not turn into zero, so the comparison does not mark it.
- The rounded total is not replaced by the grand total when it is zero.
- Schedule rows are matched by parent name only.

**Formula**

past due when invoice total - outstanding_amount &lt; sum of schedule amounts with due_date &lt; today

**Evidence** [accounts_controller.py L4338–4372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4338-L4372) `update_invoice_status`

---

<a id="e-ctl-acc-204"></a>

### E-CTL-ACC-204 · Mark overdue invoices

`state` · trigger `scheduler:daily_maintenance` · applies to Sales Invoice, Purchase Invoice · confidence medium

Once a day in daily maintenance, the system writes a new status on submitted sales and purchase invoices with `outstanding_amount` above zero whose status starts with Unpaid or Partly Paid. A Purchase Invoice qualifies when it is past due under [E-CTL-ACC-203](/kb/rules/e-ctl-acc-2/#e-ctl-acc-203); a Sales Invoice qualifies when it is past due or when it is a point of sale invoice (`is_pos`) whose header `due_date` is before today. A status ending in Discounted becomes Overdue and Discounted, and every other qualifying status becomes Overdue. The change is a direct bulk update of the status column, so no document events run.

**Conditions**

- The invoice is submitted, has a positive outstanding amount and is in one of the two status families.

**Porting notes**

- The point of sale test is written without parentheses around the date comparison, so language precedence joins the flag and the date field first and compares the result with today. Implement it as flag set AND due date before today, and confirm against the query the library generates.

**Open questions**

- The SQL that the query library renders for the point of sale condition could not be checked, because the library is not in the source tree.

**Evidence** [accounts_controller.py L4338–4344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4338-L4344) `update_invoice_status`; [accounts_controller.py L4374–4391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4374-L4391) `update_invoice_status`; [hooks.py L569–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L572) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-205"></a>

### E-CTL-ACC-205 · Read schedule template

`permission` · trigger `api:erpnext.controllers.accounts_controller.get_payment_terms; client: TransactionController.payment_terms_template` · applies to Accounts transactions · confidence high

The callable schedule expansion returns nothing when no template name is given. Otherwise it converts the name to text, requires read permission on that Payment Terms Template and returns one calculated installment per term ([E-CTL-ACC-206](/kb/rules/e-ctl-acc-2/#e-ctl-acc-206)) for the given dates and totals. The form calls it when the template changes on a document that is not a Delivery Note and not a return, sending the posting or transaction date, the bill date and the rounded total or else the grand total in both currencies, and replaces `payment_schedule` with the result. When the template is cleared during a party change, the form clears the existing schedule.

**Conditions**

- A template name is given.
- The caller may read the template.

**Refused when**

- The user may not read the named template; access is denied.

**Evidence** [accounts_controller.py L4394–4409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4394-L4409) `get_payment_terms`; [transaction.js L3305–3336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3305-L3336) `TransactionController.payment_terms_template`

---

<a id="e-ctl-acc-206"></a>

### E-CTL-ACC-206 · Expand schedule template

`defaulting` · trigger `called-by:get_payment_terms and AccountsController.set_payment_schedule` · applies to Accounts transactions · confidence high

Template expansion returns nothing without a template name. Otherwise it loads the Payment Terms Template and computes one installment for each of its `terms` rows, in row order, passing the same posting date, bill date, document total and company currency total to each ([E-CTL-ACC-208](/kb/rules/e-ctl-acc-2/#e-ctl-acc-208)). The server schedule builder calls it only for a document that has a `payment_terms_template` and no schedule yet; it passes the bill date, or else the posting or transaction date, and no permission check is made on this path.

**Evidence** [accounts_controller.py L4412–4425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4412-L4425) `_get_payment_terms`; [accounts_controller.py L3106–3108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3106-L3108) `AccountsController.set_payment_schedule`; [accounts_controller.py L3146–3151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3146-L3151) `AccountsController.set_payment_schedule`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-207"></a>

### E-CTL-ACC-207 · Payment term inputs

`permission` · trigger `api:erpnext.controllers.accounts_controller.get_payment_term_details; called-by:_get_payment_terms; client: TransactionController.payment_term` · applies to Accounts transactions · confidence high

Installment calculation accepts either a Payment Term name or a term row object. A name must be non-empty and the user must hold select permission on that Payment Term, which is then loaded; the result on this path carries no `payment_term` key. An object must expose a `payment_term` attribute, whose value is copied to the result; a framework dictionary object answers every attribute name, so it always passes. The form calls this with the term name when a schedule row selects a term, after blanking the row date basis fields, and copies every returned value onto the row.

**Conditions**

- The input is a text name or an object.

**Refused when**

- The name is blank or the user may not select that Payment Term; access is denied.
- The object has no `payment_term` attribute; access is denied.

**Evidence** [accounts_controller.py L4429–4444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4429-L4444) `get_payment_term_details`; [frappedict.py L14–22](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/types/frappedict.py#L14-L22) `_dict`; [transaction.js L3339–3378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3339-L3378) `TransactionController.payment_term`

---

<a id="e-ctl-acc-208"></a>

### E-CTL-ACC-208 · Payment term details

`calculation` · trigger `called-by:_get_payment_terms; api:erpnext.controllers.accounts_controller.get_payment_term_details` · applies to Accounts transactions · confidence high

For each installment the system copies `description`, `invoice_portion`, `discount_type`, `discount`, `mode_of_payment`, `due_date_based_on`, `credit_days`, `credit_months`, `discount_validity_based_on` and `discount_validity` from the term. It computes the payment amount from the document total and the base payment amount from the company currency total, without rounding, and sets each outstanding amount equal to its payment amount. The reference date is the bill date, or else the posting date. With a reference date it computes the due date ([E-CTL-ACC-209](/kb/rules/e-ctl-acc-2/#e-ctl-acc-209)) and, only when `discount` is non-zero, the discount date ([E-CTL-ACC-210](/kb/rules/e-ctl-acc-2/#e-ctl-acc-210)); otherwise the discount date is empty. A due date earlier than the reference date is replaced by the reference date.

**Edge cases**

- Without a bill date and a posting date neither the due date nor the discount date is set.
- An unsupported due date basis yields no due date, but the earlier-than test reads an empty date as today, so a reference date in the future becomes the due date and a past or current one leaves it empty.
- The discount date has no lower bound at the reference date.

**Formula**

payment_amount = invoice_portion x grand_total / 100; base_payment_amount = invoice_portion x base_grand_total / 100 (missing values count as zero)

**Evidence** [accounts_controller.py L4446–4476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4446-L4476) `get_payment_term_details`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

---

<a id="e-ctl-acc-209"></a>

### E-CTL-ACC-209 · Term maturity

`calculation` · trigger `called-by:get_payment_term_details and AccountsController.fetch_payment_terms_from_order` · applies to Accounts transactions · confidence high

The due date helper takes the bill date, or else the posting date. For `due_date_based_on` Day(s) after invoice date it adds `credit_days`; for Day(s) after the end of the invoice month it adds `credit_days` to the last day of that month; for Month(s) after the end of the invoice month it adds `credit_months` and takes the last day of the resulting month. Day and month counts are converted to integers, and any other basis gives no due date. When terms are copied from an order with automatic fetching on, a row that has a basis is recalculated with the invoice bill date, else posting date, else transaction date.

**Edge cases**

- This helper applies no lower bound; the floor at the reference date is applied only by the installment calculation ([E-CTL-ACC-208](/kb/rules/e-ctl-acc-2/#e-ctl-acc-208)).
- If the order copy has no date at all, the basis Day(s) after invoice date counts from the current moment, because the date addition treats a missing date as now.

**Formula**

due = date + credit_days, or last day of its month + credit_days, or last day of the month that is credit_months after date

**Evidence** [accounts_controller.py L4479–4488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4479-L4488) `get_due_date`; [accounts_controller.py L3252–3271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3252-L3271) `AccountsController.fetch_payment_terms_from_order`; [data.py L295–298](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L295-L298) `add_to_date`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-210"></a>

### E-CTL-ACC-210 · Discount deadline

`calculation` · trigger `called-by:get_payment_term_details and AccountsController.fetch_payment_terms_from_order` · applies to Accounts transactions · confidence high

The discount date helper takes the bill date, or else the posting date, and applies `discount_validity_based_on` with the integer value of `discount_validity`: days after the invoice date, days after the end of the invoice month, or months after the end of the invoice month taken to the last day of the resulting month. Any other basis gives no date. When terms are copied from an order with automatic fetching on, the date is recalculated only for rows that have a validity basis and a non-zero `discount`; other rows keep the order discount date.

**Formula**

deadline = date + validity, or last day of its month + validity, or last day of the month that is validity months after date

**Evidence** [accounts_controller.py L4491–4500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4491-L4500) `get_discount_date`; [accounts_controller.py L3263–3276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3263-L3276) `AccountsController.fetch_payment_terms_from_order`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-211"></a>

### E-CTL-ACC-211 · Promotion compliance

`validation` · trigger `validate: AccountsController.validate_applied_pricing_rules on save or submit of a document with a currency field` · applies to Sales and buying transactions with pricing rules · confidence high

Unless the document sets `ignore_pricing_rule`, each item is checked against every applied pricing rule that has `validate_applied_rule` set. The rule rate is computed from the document currency, the item `price_list_rate`, its `conversion_factor` (1 when empty or zero), unit, item code, item group and brand ([E-CTL-ACC-399](/kb/rules/e-ctl-acc-4/#e-ctl-acc-399)). The rule counts as applied when no rule rate can be computed or when the item `rate` is at most the rule rate rounded at the item `rate` precision. A higher rate only shows a message naming the row, rule and item; the save is not blocked.

**Conditions**

- The save action is save or submit.
- The pricing rule has `validate_applied_rule` set.

**Edge cases**

- A rate lower than the rule rate always passes, on selling and buying documents alike.

**Evidence** [accounts_controller.py L4503–4515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4503-L4515) `is_pricing_rule_given`; [accounts_controller.py L1546–1562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1546-L1562) `AccountsController.validate_applied_pricing_rules`; [accounts_controller.py L355–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L355-L358) `AccountsController.validate`

---

<a id="e-ctl-acc-212"></a>

### E-CTL-ACC-212 · Supplier hold snapshot

`defaulting` · trigger `no caller was found in the installed applications` · applies to Accounts transactions · confidence high

The supplier hold snapshot loads the named Supplier document and returns its `on_hold`, `release_date` and `hold_type` values unchanged. It does not test whether the release date has passed, does not interpret the hold type and checks no permission itself.

**Open questions**

- No caller of this helper was found in the installed applications.

**Evidence** [accounts_controller.py L4518–4529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4518-L4529) `get_supplier_block_status`

---

<a id="e-ctl-acc-213"></a>

### E-CTL-ACC-213 · Tax template for an added order row

`defaulting` · trigger `called-by:set_order_defaults (Update Items adds a row)` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

For a row added through Update Items, the system picks an item tax template from the Item master taxes, and failing that from the Item Group, then each parent group in turn. A candidate tax entry must belong to an enabled template of the parent company, have started by the parent `transaction_date` (today if empty) and fit its net rate range. Among entries of the same owner and tax category the latest `valid_from` wins, a ranged entry outranking an unranged one of the same date, and the entry tax category must equal the parent `tax_category` as text. The chosen template is written to `item_tax_template`, which stays empty when nothing matches.

**Conditions**

- The range test applies only when the entry has a non-zero `maximum_net_rate`.

**Edge cases**

- The net rate passed to the range test is the `base_net_rate` read from the Item master, not from the order row; when that is empty it counts as zero, so a ranged entry applies only if zero lies within its range.

**Evidence** [accounts_controller.py L4532–4548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4532-L4548) `set_child_tax_template_and_map`; [get_item_details.py L1031–1047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1031-L1047) `_get_item_tax_template`; [get_item_details.py L1000–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1000-L1008) `_get_item_tax_template_from_item_group`; [get_item_details.py L1050–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1050-L1065) `get_applicable_item_taxes`; [get_item_details.py L1068–1086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1068-L1086) `get_latest_item_taxes`; [get_item_details.py L1097–1103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1097-L1103) `is_within_valid_range`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-214"></a>

### E-CTL-ACC-214 · Journal side assignment

`defaulting` · trigger `called-by:AccountsController.create_advance_and_reconcile (common party accounting)` · applies to Accounts transactions · confidence high

When common party accounting builds its adjustment journal rows, the helper sets the account currency credit, or the debit when `is_credit` is false, and sets the company currency value on the same side only when a `default_amount` is passed, zero included. The opposite side is left untouched. The reconciliation row is a credit for a Sales Invoice that is not a return and for a Purchase Invoice return, and a debit otherwise; the advance row takes the opposite side. In the multi-currency branch both rows also receive converted company amounts, and the advance row receives the outstanding amount converted to the primary account currency; otherwise both rows carry the absolute outstanding amount.

**Evidence** [accounts_controller.py L4556–4564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4556-L4564) `_set_je_amounts`; [accounts_controller.py L3541–3560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3541-L3560) `AccountsController.create_advance_and_reconcile`

---

<a id="e-ctl-acc-215"></a>

### E-CTL-ACC-215 · Historic discount offset

`validation` · trigger `called-by:get_gl_entries` · applies to Sales Invoice · confidence high

Use deferred revenue as discount offset only for returns whose resolved income account equals that deferred account and whose original invoice credited excess to it. Group original deferred item base net amounts by account. Compare uncancelled original ledger credits less debits against those sums and cache accounts with positive excess after rounding at first item base net precision. Otherwise use ordinary income. This runs only when Selling Settings `enable_discount_accounting` is on and the item has both `discount_amount` and `discount_account` ([E-CTL-ACC-121](/kb/rules/e-ctl-acc-1/#e-ctl-acc-121)).

**Conditions**

- Use deferred revenue as discount offset only for returns whose resolved income account equals that deferred account and whose original invoice credited excess to it.
- Compare uncancelled original ledger credits less debits against those sums and cache accounts with positive excess after rounding at first item base net precision.
- Otherwise use ordinary income.
- This runs only when Selling Settings `enable_discount_accounting` is on and the item has both `discount_amount` and `discount_account` ([E-CTL-ACC-121](/kb/rules/e-ctl-acc-1/#e-ctl-acc-121)).

**Steps**

1. Use deferred revenue as discount offset only for returns whose resolved income account equals that deferred account and whose original invoice credited excess to it.
2. Group original deferred item base net amounts by account.
3. Compare uncancelled original ledger credits less debits against those sums and cache accounts with positive excess after rounding at first item base net precision.
4. Otherwise use ordinary income.

**Edge cases**

- Use deferred revenue as discount offset only for returns whose resolved income account equals that deferred account and whose original invoice credited excess to it.
- Otherwise use ordinary income.

**Evidence** [accounts_controller.py L2538–2542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2538-L2542) `AccountsController.make_discount_gl_entries`; [sales_invoice.py L2214–2221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2214-L2221) `SalesInvoice.reverses_discount_in_deferred_revenue`; [sales_invoice.py L2223–2257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2223-L2257) `SalesInvoice.get_deferred_accounts_with_discount`; [accounts_controller.py L2529–2536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2529-L2536) `AccountsController.make_discount_gl_entries`

**Tests cited** `TestSalesInvoice.test_return_reverses_discount_where_original_invoice_booked_it`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-216"></a>

### E-CTL-ACC-216 · Insert missing order taxes

`defaulting` · trigger `called-by:set_order_defaults (Update Items adds a row)` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

After an order row is added through Update Items, missing tax rows are appended to the parent when the row has a non-empty `item_tax_rate` map and automatic addition from item tax templates is enabled. For each entry that is not marked N/A and whose account no parent tax row already uses, a row is added with charge type On Net Total, the numeric rate, a description equal to the account name up to the first spaced hyphen, and `set_by_item_tax_template` set. On a Purchase Order the row also gets `category` Total and `add_deduct_tax` Add. The new row is inserted directly into the database unless the caller passes `db_insert` as false.

**Conditions**

- `item_tax_rate` is non-empty and the setting is on.

**Settings**

- Accounts Settings `add_taxes_from_item_tax_template` (default on) permits these additions.

**Edge cases**

- Existing tax rows keep their rates.
- Only Purchase Order rows receive `category` and `add_deduct_tax`; a Supplier Quotation row does not.

**Evidence** [accounts_controller.py L4567–4596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4567-L4596) `add_taxes_from_tax_template`; [accounts_controller.py L4628–4630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4628-L4630) `set_order_defaults`; [accounts_settings.json L174–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L174-L175) `<module>`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`

**Tests cited** `TestSalesOrder.test_update_child_with_tax_template`

---

<a id="e-ctl-acc-217"></a>

### E-CTL-ACC-217 · New order row defaults

`defaulting` · trigger `called-by:update_child_qty_rate.get_new_child_item` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

A row added through Update Items is built from a new child of the freshly loaded parent and the Item master. It copies `item_code`, `item_name`, `description`, `item_group`, `weight_per_unit` and `weight_uom` from the item. A Sales Order Item takes `delivery_date`, and every other row type takes `schedule_date`, from the submitted data or else from the parent. The stock unit is the item stock unit, the unit is the submitted one or else the stock unit, and the warehouse follows [E-CTL-ACC-219](/kb/rules/e-ctl-acc-2/#e-ctl-acc-219). The conversion factor is the submitted non-zero value, or else the item conversion for that unit ([E-CTL-ACC-493](/kb/rules/e-ctl-acc-4/#e-ctl-acc-493)).

**Evidence** [accounts_controller.py L4599–4616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4599-L4616) `set_order_defaults`; [accounts_controller.py L5043–5045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5043-L5045) `update_child_qty_rate.get_new_child_item`

---

<a id="e-ctl-acc-218"></a>

### E-CTL-ACC-218 · Omitted price

`defaulting` · trigger `called-by:set_order_defaults` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

A row added without a `rate` key is priced by fetching item details from the parent with the new row values and the submitted quantity, a missing or zero quantity counting as 1. The returned price list rate is rounded at the row `price_list_rate` precision and written to both the submitted `rate` and `price_list_rate`, so an item without a price gets zero.

**Conditions**

- The `rate` key is absent; a key present with an empty or zero value does not trigger pricing.

**Evidence** [accounts_controller.py L4633–4637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4633-L4637) `set_rate_from_price_list`; [accounts_controller.py L4617–4618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4617-L4618) `set_order_defaults`; [transaction_base.py L458–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L458-L458) `TransactionBase.fetch_item_details`

**Tests cited** `TestSalesOrder.test_update_child_prices_a_new_item_sent_without_a_rate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-219"></a>

### E-CTL-ACC-219 · Warehouse of an added order row

`defaulting` · trigger `called-by:set_order_defaults` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

A warehouse submitted with an added row is used as is. Otherwise the parent `set_warehouse` is used, else the first default warehouse of the item, item group or brand that the user warehouse permissions allow, else the parent warehouse value, else the accessible company default warehouse. If none is found, a Sales Order Item is refused, as is a Purchase Order Item or Supplier Quotation Item for a stock item with non-zero quantity that is not delivered by the supplier. Every other case keeps an empty warehouse.

**Refused when**

- No warehouse can be resolved and one is required; the message names the item and asks for a warehouse in the dialog or a default on the item or company.

**Edge cases**

- Quotation rows never require a warehouse.
- A submitted warehouse is not filtered by user permissions here.

**Evidence** [accounts_controller.py L4640–4654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4640-L4654) `get_new_child_item_warehouse`; [accounts_controller.py L4662–4670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4662-L4670) `is_warehouse_required_for_new_child_item`; [get_item_details.py L845–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L845-L862) `get_item_warehouse_`; [get_item_details.py L867–878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L867-L878) `get_accessible_warehouse`

**Tests cited** `TestSalesOrder.test_update_child_adding_new_item_without_any_default_warehouse`

---

<a id="e-ctl-acc-220"></a>

### E-CTL-ACC-220 · Warehouse validity

`validation` · trigger `called-by:get_new_child_item_warehouse` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Every warehouse resolved for an added row is checked, because a submitted parent does not run its full validation: it must not belong to another company, must not be disabled and must not be a group warehouse, in that order. A warehouse with no company passes the company check.

**Refused when**

- The warehouse belongs to a different company than the parent.
- The warehouse is disabled.
- The warehouse is a group warehouse; the message names the warehouse and item.

**Evidence** [accounts_controller.py L4640–4659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4640-L4659) `get_new_child_item_warehouse`; [utils.py L644–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L650) `validate_warehouse_company`; [utils.py L653–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L653-L666) `is_group_warehouse`; [utils.py L669–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L669-L675) `validate_disabled_warehouse`

---

<a id="e-ctl-acc-221"></a>

### E-CTL-ACC-221 · Retain picked reservations

`defaulting` · trigger `called-by:update_child_qty_rate and validate_and_delete_children` · applies to Sales Order · confidence high

Rows that keep reserved stock are determined only for a Sales Order whose `per_picked` is non-zero; every other parent gets an empty set. The system reads the open reservation keys of the order ([E-CTL-ACC-411](/kb/rules/e-ctl-acc-4/#e-ctl-acc-411)) and replaces a packed item key with the name of the order row that holds the bundle, keeping other keys unchanged. Update Items uses the set to block deleting such a row and to limit quantity and unit changes on it.

**Evidence** [accounts_controller.py L4673–4684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4673-L4684) `get_rows_with_kept_reservation`; [accounts_controller.py L5205–5205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5205-L5205) `update_child_qty_rate`

---

<a id="e-ctl-acc-222"></a>

### E-CTL-ACC-222 · Sales row deletion

`validation` · trigger `called-by:validate_and_delete_children` · applies to Sales Order · confidence high

Before a Sales Order Item is deleted through Update Items, it is refused if it has a non-zero `delivered_qty` or `returned_qty`, then if it has a non-zero `work_order_qty`, then if it has a non-zero `ordered_qty`. After these, a non-zero billed amount also blocks it ([E-CTL-ACC-223](/kb/rules/e-ctl-acc-2/#e-ctl-acc-223)). Empty values count as zero.

**Refused when**

- The row has delivered or returned quantity.
- The row has a work order quantity.
- The row already has ordered quantity against the Sales Order.

**Evidence** [accounts_controller.py L4687–4707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4687-L4707) `validate_child_on_delete`

---

<a id="e-ctl-acc-223"></a>

### E-CTL-ACC-223 · Other deletion barriers

`validation` · trigger `called-by:validate_and_delete_children` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

A Purchase Order row cannot be deleted when its `received_qty` or `returned_qty` is non-zero. A Purchase Order or Sales Order row cannot be deleted when its `billed_amt` is non-zero. A Quotation row cannot be deleted when the ordered-item map passed by the caller has an entry for it; the map lists submitted Quotation Item rows of this quotation with `ordered_qty` above zero.

**Conditions**

- Quantities and amounts are compared as numbers, so negative values also block.

**Refused when**

- A purchase row has been received or returned.
- An order row has been billed.
- A quotation row has been ordered.

**Edge cases**

- No branch checks a Supplier Quotation row, although the caller passes an ordered-item map for supplier quotations too.

**Open questions**

- Whether another check, such as the framework link check on deletion, stops removal of an ordered Supplier Quotation row was not established.

**Evidence** [accounts_controller.py L4709–4725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4709-L4725) `validate_child_on_delete`; [accounts_controller.py L5220–5226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5220-L5226) `update_child_qty_rate`; [quotation.py L738–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L738-L746) `get_ordered_items`

---

<a id="e-ctl-acc-224"></a>

### E-CTL-ACC-224 · Refresh bins after order rows are deleted

`state` · trigger `called-by:validate_and_delete_children` · applies to Sales Order, Purchase Order · confidence high

For deleted Sales Order rows the reserved quantity of the bin is recalculated for each distinct item and warehouse of the removed rows, using the packed items of a bundle row instead of the bundle row itself, for stock items only and not for rows delivered by the supplier; nothing else is refreshed. For deleted Purchase Order rows the bin ordered quantity is recalculated for each distinct item and warehouse of stock items with a warehouse that are not delivered by the supplier. Then, for removed rows linked to a Material Request Item, each Material Request recalculates the requested quantity for its own rows and warehouses.

**Porting notes**

- The removed rows are still present in the in-memory parent after they are deleted from the database, which is how their items and warehouses are found.

**Evidence** [accounts_controller.py L4728–4744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4728-L4744) `update_bin_on_delete`; [sales_order.py L751–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L751-L774) `SalesOrder.update_reserved_qty`; [purchase_order.py L508–521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L508-L521) `PurchaseOrder.update_ordered_qty`; [material_request.py L590–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L590-L621) `MaterialRequest.update_requested_qty`

**Tests cited** `TestPurchaseOrder.test_deleting_rows_with_update_items_refreshes_their_other_bins`, `TestPurchaseOrder.test_update_remove_child_linked_to_mr`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-225"></a>

### E-CTL-ACC-225 · Changed item units

`validation` · trigger `called-by:update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Update Items validates the unit of each submitted row whose `uom` differs from the stored unit of the row with the same `docname`, which includes added rows. The check runs only when the stock setting is on, and only for rows with both item code and unit. Allowed units are the item stock unit, the conversion rows of its variant template that share the stock unit, and its own conversion rows, keeping only factors above zero. A unit that is not allowed stops the whole update.

**Settings**

- Stock Settings `allow_uom_with_conversion_rate_defined_in_item` (default off) enforces configured units.

**Refused when**

- A changed or new unit has no positive conversion for the item; the message names the row, unit and item.

**Edge cases**

- A row whose unit is unchanged is accepted even if that unit is no longer configured.

**Evidence** [accounts_controller.py L4747–4749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4747-L4749) `validate_changed_uoms`; [item.py L1878–1903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1878-L1903) `validate_item_uoms`; [item.py L1846–1855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1846-L1855) `get_allowed_uoms`; [stock_settings.json L474–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L474-L476) `<module>`

**Tests cited** `TestSalesOrder.test_update_items_rejects_unconfigured_uom`, `TestSalesOrder.test_update_items_allows_existing_unconfigured_uom`

---

<a id="e-ctl-acc-226"></a>

### E-CTL-ACC-226 · Blanket order capacity

`calculation` · trigger `called-by:update_child_qty_rate` · applies to Sales Order, Purchase Order · confidence high

On Update Items of a Sales Order or Purchase Order, the net change in stock quantity is computed per blanket order and item over the stored rows that have both `blanket_order` and `against_blanket_order`. A stored row matched by name takes the submitted quantity times the submitted conversion factor, else the stored one, else 1, rounded at the `stock_qty` precision of the order item; a row absent from the submitted data counts as zero; a matched row without item code is left out. Each change is the new quantity minus the stored `stock_qty`. Keys are processed in sorted order, and only for a positive total change is the Blanket Order locked for update and asked to validate it ([E-CTL-ACC-412](/kb/rules/e-ctl-acc-4/#e-ctl-acc-412)).

**Conditions**

- The parent is a Sales Order or Purchase Order.

**Edge cases**

- Rows added in this update have no stored row and are not counted by this check.
- A reduction on one row offsets an increase on another row of the same blanket order and item.

**Formula**

change = sum over linked rows of (new stock quantity - stored stock_qty)

**Evidence** [accounts_controller.py L4752–4778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4752-L4778) `validate_blanket_order_changes`

---

<a id="e-ctl-acc-227"></a>

### E-CTL-ACC-227 · Proforma dependency

`validation` · trigger `called-by:validate_and_delete_children` · applies to Sales Order · confidence high

Before Sales Order rows are removed, the system collects the `so_detail` values of submitted Proforma Invoice Item rows that point at them. The first removed row, in row order, that has one is refused. Draft and cancelled proforma invoices do not block.

**Refused when**

- A removed row has an issued proforma invoice; the message names the row and item.

**Evidence** [accounts_controller.py L4781–4799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4781-L4799) `validate_no_issued_proforma`; [accounts_controller.py L4884–4885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4884-L4885) `validate_and_delete_children`

---

<a id="e-ctl-acc-228"></a>

### E-CTL-ACC-228 · Cross-order deletion

`validation` · trigger `called-by:validate_and_delete_children` · applies to Sales Order, Purchase Order · confidence high

Removed Sales Order rows are checked against Purchase Order Item rows, and removed Purchase Order rows against Sales Order Item rows; quotations of either kind are not checked. A link counts when the opposite item row names this parent in the header link field named after the parent document type, names a removed row in the matching item link field (the same name with an item suffix) and is draft or submitted. The first removed row with such a link is refused.

**Conditions**

- There is at least one removed row.

**Refused when**

- A removed row is ordered on the opposite order; the message names the row and item and links that order.

**Edge cases**

- Cancelled opposite documents do not block.

**Evidence** [accounts_controller.py L4802–4826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4802-L4826) `validate_no_linked_order`; [accounts_controller.py L4884–4889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4884-L4889) `validate_and_delete_children`

**Tests cited** `TestSalesOrder.test_update_child_cannot_remove_item_linked_by_draft_purchase_order`, `TestPurchaseOrder.test_row_linked_by_internal_sales_order_cannot_be_deleted`

**Audit** round 2 (before the re-read): inaccurate

---

<a id="e-ctl-acc-229"></a>

### E-CTL-ACC-229 · Bundle deletion

`validation` · trigger `called-by:validate_and_delete_children` · applies to Sales Order · confidence high

A removed bundle row of a Sales Order is also checked through its packed items. If any packed item of a removed row is referenced by a draft or submitted Purchase Order Item of the same sales order through `sales_order_packed_item`, deletion of that bundle row is refused. Rows without packed items skip the query.

**Refused when**

- A component of a removed bundle row is on a purchase order; the message names the row and item and links the purchase order.

**Evidence** [accounts_controller.py L4829–4862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4829-L4862) `validate_no_ordered_packed_item`

**Tests cited** `TestSalesOrder.test_update_child_cannot_remove_bundle_row_ordered_on_purchase_order`

---

<a id="e-ctl-acc-230"></a>

### E-CTL-ACC-230 · Which rows Update Items deletes and in what order they are checked

`validation` · trigger `called-by:update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Every stored item row whose name is not among the submitted `docname` values is treated as deleted. If any exist, the system first refuses rows that keep a stock reservation, using the set passed by the caller or computing it when none was passed. It then runs, over all removed rows, the proforma, linked purchase order and packed item checks for a Sales Order, or the linked sales order check for a Purchase Order. Only after these does it check and delete the rows one by one ([E-CTL-ACC-231](/kb/rules/e-ctl-acc-2/#e-ctl-acc-231)).

**Refused when**

- A removed row keeps reserved stock; the user is told to unreserve the stock first and the item is named.

**Evidence** [accounts_controller.py L4865–4889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4865-L4889) `validate_and_delete_children`

---

<a id="e-ctl-acc-231"></a>

### E-CTL-ACC-231 · Delete the omitted rows

`state` · trigger `called-by:update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Each removed row is checked for partial transaction ([E-CTL-ACC-222](/kb/rules/e-ctl-acc-2/#e-ctl-acc-222) and [E-CTL-ACC-223](/kb/rules/e-ctl-acc-2/#e-ctl-acc-223)), then cancelled and deleted with permission checks switched off, before the next row is checked. For a Sales Order the delivery schedule items of each removed row are deleted as well. The function returns whether any row was removed. The follow-up refreshes are described by [E-CTL-ACC-495](/kb/rules/e-ctl-acc-4/#e-ctl-acc-495), [E-CTL-ACC-496](/kb/rules/e-ctl-acc-4/#e-ctl-acc-496), [E-CTL-ACC-497](/kb/rules/e-ctl-acc-4/#e-ctl-acc-497) and [E-CTL-ACC-224](/kb/rules/e-ctl-acc-2/#e-ctl-acc-224).

**Evidence** [accounts_controller.py L4891–4913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4891-L4913) `validate_and_delete_children`; [sales_order.py L1208–1220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1208-L1220) `SalesOrder.delete_delivery_schedule_items`

---

<a id="e-ctl-acc-232"></a>

### E-CTL-ACC-232 · Edited units and weight

`calculation` · trigger `called-by:update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

When the submitted row has a non-zero `conversion_factor`, the row factor becomes 1 if its stock unit equals its current unit and the submitted value otherwise. When a `uom` is also submitted, it replaces the unit, and the factor becomes the submitted non-zero factor or else the item conversion for that unit, which overrides the previous step. For a row with a non-zero `weight_per_unit`, `total_weight` is then recalculated; other rows keep their weight.

**Formula**

total_weight = round(weight_per_unit x qty x conversion_factor, precision of total_weight)

**Evidence** [accounts_controller.py L4916–4934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4916-L4934) `update_child_item_uom_and_weight`; [accounts_controller.py L5334–5334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5334-L5334) `update_child_qty_rate`

---

<a id="e-ctl-acc-233"></a>

### E-CTL-ACC-233 · Order update permission

`permission` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Editing the item rows of an existing transaction (the Update Items action) requires write permission on the parent document. The permission is checked once before any validation or change, and again each time an existing row is processed. A row that carries no `docname` is a new row and requires create permission on the parent instead; that check happens inside the row loop, after omitted rows have already been deleted, so a refusal there relies on the request transaction rolling the deletions back.

**Conditions**

- The write check runs on every call.
- The create check runs only for an incoming row that has an `item_code` and no `docname`.

**Refused when**

- The caller lacks write permission on the parent: the user is told they may not update items in that document type.
- The caller lacks create permission while adding a row: the user is told they may not add items to that document type.

**Edge cases**

- Existing child rows are afterwards saved with permission checks bypassed, so the parent permission is the effective gate.

**Evidence** [accounts_controller.py L4946–4957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4946-L4957) `update_child_qty_rate.check_doc_permissions`; [accounts_controller.py L5204–5204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5204-L5204) `update_child_qty_rate`; [accounts_controller.py L5241–5248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5241-L5248) `update_child_qty_rate`; [accounts_controller.py L5364–5370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5364-L5370) `update_child_qty_rate`; [accounts_controller.py L5237–5239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5237-L5239) `update_child_qty_rate`

---

<a id="e-ctl-acc-234"></a>

### E-CTL-ACC-234 · Buying edit states

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Purchase Order, Supplier Quotation · confidence high

Item rows of a Purchase Order cannot be edited when its `status` is Closed, On Hold or Delivered. Item rows of a Supplier Quotation cannot be edited when its `status` is Ordered, Stopped or Expired. The check runs before any row is changed; every other status passes, and a Sales Order has no status test in this function.

**Conditions**

- The parent is a Purchase Order or a Supplier Quotation.

**Refused when**

- Refuse Closed, On Hold or Delivered Purchase Order and show its status.
- Refuse Ordered, Stopped or Expired Supplier Quotation and show its status.

**Edge cases**

- A Sales Order in any status, including Closed or On Hold, is not refused by this status check.

**Evidence** [accounts_controller.py L4959–4973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4959-L4973) `update_child_qty_rate.validate_parent_status`

---

<a id="e-ctl-acc-235"></a>

### E-CTL-ACC-235 · Selling quotation edits

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Quotation · confidence high

Item rows of a Quotation cannot be edited when its `status` is Lost or Ordered. After that test, a Quotation whose `valid_till` date is earlier than today is refused as expired. A `valid_till` of today or later, or no `valid_till` at all, passes.

**Conditions**

- The parent is a Quotation.

**Refused when**

- Reject Lost or Ordered and identify status.
- Reject an earlier validity end as expired.

**Edge cases**

- The server applies the expiry refusal whatever the selling defaults say, although the form can still show the button for an expired quotation (see the client rule on button visibility).

**Evidence** [accounts_controller.py L4975–4986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4975-L4986) `update_child_qty_rate.validate_parent_status`

---

<a id="e-ctl-acc-236"></a>

### E-CTL-ACC-236 · Editing scope

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

For each populated incoming docname require membership in the parent's current items. Empty identities represent additions.

**Conditions**

- For each populated incoming docname require membership in the parent's current items.
- Empty identities represent additions.

**Refused when**

- Reject an unrelated row and identify it and the parent.

**Edge cases**

- Empty identities represent additions.

**Evidence** [accounts_controller.py L4988–4996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4988-L4996) `update_child_qty_rate.validate_rows_belong_to_parent`

---

<a id="e-ctl-acc-237"></a>

### E-CTL-ACC-237 · Stable item identity

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Compare populated `item_code` on existing rows against the stored code. Blank codes do not trigger this comparison.

**Conditions**

- Compare populated `item_code` on existing rows against the stored code.

**Refused when**

- Reject replacement with both codes and direct the caller to remove and add separately.

**Evidence** [accounts_controller.py L4998–5007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4998-L5007) `update_child_qty_rate.validate_item_codes_unchanged`

---

<a id="e-ctl-acc-238"></a>

### E-CTL-ACC-238 · New item eligibility

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Before any row is changed, the item codes of all new rows (rows without `docname`) are checked together against the item master. For a Sales Order or Quotation each item must have `is_sales_item` set; for a Purchase Order or Supplier Quotation each must have `is_purchase_item` set. All offending items are named in one refusal. Existing rows are not rechecked, and new rows without an item code are left out of the check.

**Conditions**

- At least one new row carries an item code.

**Refused when**

- One or more added items are not marked for sale (or purchase): the user is told to enable the flag on the item master.

**Edge cases**

- A code that matches no item is not reported by this query, because only existing items whose flag is zero are selected.

**Evidence** [accounts_controller.py L5009–5019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5009-L5019) `update_child_qty_rate.validate_new_item_types`; [buying_controller.py L2157–2195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2157-L2195) `validate_item_type`

**Audit** round 2 (before the re-read): faithful

---

<a id="e-ctl-acc-239"></a>

### E-CTL-ACC-239 · Workflow state permission

`permission` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

If a workflow is active for the parent's document type, the edit is accepted only when the workflow has a state equal to the document's current value of the workflow state field and that state either has no `allow_edit` role or names a role the user holds. The test runs on the reloaded document after all row changes and recalculations have been written, so a refusal depends on the whole request being rolled back. Without a workflow the test is skipped.

**Conditions**

- A workflow exists for the parent document type.

**Refused when**

- Deny updates when no state permits editing and identify the workflow.

**Edge cases**

- A current state that matches no workflow state is refused.

**Evidence** [accounts_controller.py L5021–5041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5021-L5041) `update_child_qty_rate.validate_workflow_conditions`; [accounts_controller.py L5465–5466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5465-L5466) `update_child_qty_rate`

**Tests cited** `TestSalesOrder.test_update_child_qty_rate_with_workflow`, `TestSalesOrder.test_update_child_qty_rate_follows_allow_edit`

---

<a id="e-ctl-acc-240"></a>

### E-CTL-ACC-240 · Zero edit quantity

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Require nonzero numeric `qty` except on Sales Order or Purchase Order with the corresponding option enabled. Neither quotation has an exception.

**Conditions**

- Require nonzero numeric `qty` except on Sales Order or Purchase Order with the corresponding option enabled.

**Settings**

- Selling Settings.`allow_zero_qty_in_sales_order` permits sales zero quantities.
- Buying Settings.`allow_zero_qty_in_purchase_order` permits purchase zero quantities.

**Refused when**

- Reject zero with row and item details.

**Evidence** [accounts_controller.py L5047–5052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5047-L5052) `update_child_qty_rate.is_allowed_zero_qty`; [accounts_controller.py L5054–5061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5054-L5061) `update_child_qty_rate.validate_quantity_and_rate`

---

<a id="e-ctl-acc-241"></a>

### E-CTL-ACC-241 · Fulfillment minimum

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order · confidence high

When editing a Sales Order or Purchase Order, the proposed quantity of each processed row, expressed in stock units, must not be below what has already been delivered (`delivered_qty`, Sales Order) or received (`received_qty`, Purchase Order). The fulfilled quantity is multiplied by the row's stored `conversion_factor`, taken as 1 when zero or missing; the proposed quantity is multiplied by the supplied factor, or by that stored factor when none is supplied. Only a strictly smaller value is refused, without any precision rounding. Quotations have no such floor.

**Conditions**

- The parent is a Sales Order or Purchase Order.
- The row is new or has at least one changed value.

**Refused when**

- Sales Order: the proposed stock quantity is below the delivered stock quantity; the message names the row and item.
- Purchase Order: the proposed stock quantity is below the received stock quantity; the message names the row and item.

**Edge cases**

- Equality passes this check.
- A new row has nothing fulfilled, so a negative quantity on a new or existing order row is refused here because it is below zero or below the fulfilled amount.

**Evidence** [accounts_controller.py L5063–5079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5063-L5079) `update_child_qty_rate.validate_quantity_and_rate`

**Tests cited** `TestSalesOrder.test_update_child_qty_with_conversion_factor_after_delivery`

**Audit** round 2 (before the re-read): inaccurate

---

<a id="e-ctl-acc-242"></a>

### E-CTL-ACC-242 · Reservation minimum

`validation` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order · confidence high

For a Sales Order row whose stock reservation is being kept (see [E-CTL-ACC-221](/kb/rules/e-ctl-acc-2/#e-ctl-acc-221): only a partly or fully picked order has such rows), the proposed stock quantity must cover `delivered_qty` times the stored `conversion_factor` plus `stock_reserved_qty`. When the row's `stock_reserved_qty` is zero, which is how a product bundle reserved through its components appears, the whole existing `stock_qty` is the minimum instead. The difference between proposed and minimum is rounded at the `stock_qty` precision and refused only when negative.

**Conditions**

- The row is in the kept-reservation set computed for the order.
- The row has at least one changed value.

**Refused when**

- Reject a negative rounded difference and request release before reducing the row.

**Edge cases**

- If row reservation is zero use the entire existing `stock_qty` instead.

**Evidence** [accounts_controller.py L5067–5069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5067-L5069) `update_child_qty_rate.validate_quantity_and_rate`; [accounts_controller.py L5081–5094](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5081-L5094) `update_child_qty_rate.validate_quantity_and_rate`; [accounts_controller.py L4673–4684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4673-L4684) `get_rows_with_kept_reservation`

---
