---
title: "E-ACC-PINV-JE: rules 631 to 773"
description: "Rule catalogue for Purchase invoice, journal entry, revaluation and related, part 6 of 7."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 6 of 7 for [Purchase invoice, journal entry, revaluation and related](/kb/accounting/e-acc-pinv-je/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-pinv-je-631"></a>

### E-ACC-PINV-JE-631 · Share Transfer · to shareholder

`data-model` · trigger `client` · applies to Share Transfer · confidence high

The Share Transfer form defines `to_shareholder` (Link, target Shareholder). Display this field when `transfer_type` differs from Purchase.

**Conditions**

- Display this field when `transfer_type` differs from Purchase.

**Evidence** [share_transfer.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L17-L17) `<module>`; [share_transfer.json L94–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L94-L100) `<module>`

---

<a id="e-acc-pinv-je-632"></a>

### E-ACC-PINV-JE-632 · Share Transfer · to folio no

`data-model` · trigger `client` · applies to Share Transfer · confidence high

The Share Transfer form defines `to_folio_no` (Data, fetched from `to_shareholder`.`folio_no`). Display this field when `transfer_type` differs from Purchase.

**Conditions**

- Display this field when `transfer_type` differs from Purchase.

**Evidence** [share_transfer.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L17-L17) `<module>`; [share_transfer.json L101–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L101-L107) `<module>`

---

<a id="e-acc-pinv-je-633"></a>

### E-ACC-PINV-JE-633 · Share Transfer · date fields

`data-model` · trigger `metadata` · applies to Share Transfer · confidence high

The Share Transfer schema specifies these fields and their constraints. It includes `date` (Date, required), `share_type` (Link, target Share Type, required), `from_no` (Int, required), `rate` (Currency, currency from company `default_currency`, required), `no_of_shares` (Int, required), `to_no` (Int, required). Both endpoints are inclusive. Show sender except on issues and recipient except on purchases, fetching each corresponding folio. With a company show the required equity or liability account and, unless this is a transfer, the asset account. Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-627](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-627), [E-ACC-PINV-JE-628](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-628), [E-ACC-PINV-JE-629](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-629), [E-ACC-PINV-JE-630](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-630), [E-ACC-PINV-JE-631](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-631), [E-ACC-PINV-JE-632](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-632).

**Conditions**

- Issue hides sender and Purchase hides recipient.
- Company and transfer type control account visibility.

**Evidence** [share_transfer.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L17-L17) `<module>`; [share_transfer.json L51–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L51-L149) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-pinv-je-634"></a>

### E-ACC-PINV-JE-634 · Share Transfer · amount fields

`data-model` · trigger `metadata` · applies to Share Transfer · confidence high

The Share Transfer schema specifies these fields and their constraints. It includes `amount` (Currency, currency from company `default_currency`, read-only), `company` (Link, target Company, required), `remarks` (Long Text), `amended_from` (Link, target Share Transfer, read-only, excluded from copying).

**Evidence** [share_transfer.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L17-L17) `<module>`; [share_transfer.json L150–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L150-L185) `<module>`

---

<a id="e-acc-pinv-je-635"></a>

### E-ACC-PINV-JE-635 · Share Type record identity

`data-model` · trigger `metadata` · applies to Share Type · confidence high

Share Type is a standalone record without submission. Use the value of title as the record name. Metadata enables change tracking, quick entry. The form grants create, delete, email, export, print, read, report, share, write at the default permission level to System Manager, Accounts User, Accounts Manager, Sales Manager, Sales User, Sales Master Manager.

**Conditions**

- Share Type is a standalone record without submission.

**Evidence** [share_type.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_type/share_type.py#L8-L8) `<module>`; [share_type.json L1–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_type/share_type.json#L1-L9) `<module>`; [share_type.json L27–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_type/share_type.json#L27-L114) `<module>`; [share_type.json L35–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_type/share_type.json#L35-L114) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-pinv-je-636"></a>

### E-ACC-PINV-JE-636 · Share Type access for System Manager, Accounts User, Accounts Manager, Sales Manager, Sales User, Sales Master Manager

`permission` · trigger `metadata` · applies to Share Type · confidence high

The Share Type permission table grants create, delete, email, export, print, read, report, share, write at the default permission level to System Manager, Accounts User, Accounts Manager, Sales Manager, Sales User, Sales Master Manager.

**Conditions**

- The applicable role is System Manager or Accounts User or Accounts Manager or Sales Manager or Sales User or Sales Master Manager.

**Evidence** [share_type.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_type/share_type.py#L8-L8) `<module>`; [share_type.json L35–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_type/share_type.json#L35-L114) `<module>`

---

<a id="e-acc-pinv-je-637"></a>

### E-ACC-PINV-JE-637 · Share Type · title fields

`data-model` · trigger `metadata` · applies to Share Type · confidence high

The Share Type schema specifies these fields and their constraints. It includes `title` (Data, required, unique), `description` (Long Text).

**Evidence** [share_type.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_type/share_type.py#L8-L8) `<module>`; [share_type.json L14–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_type/share_type.json#L14-L26) `<module>`

---

<a id="e-acc-pinv-je-638"></a>

### E-ACC-PINV-JE-638 · Shareholder record identity

`data-model` · trigger `metadata` · applies to Shareholder · confidence high

Shareholder is a standalone record without submission. Use the selected `naming_series` for the record name. Metadata enables change tracking. The form grants create, delete, email, export, print, read, report, share, write at the default permission level to System Manager, Accounts Manager, Accounts User. The display title comes from `title`.

**Conditions**

- Shareholder is a standalone record without submission.

**Evidence** [shareholder.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L14-L14) `<module>`; [shareholder.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.json#L1-L10) `<module>`; [shareholder.json L116–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.json#L116-L169) `<module>`; [shareholder.json L125–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.json#L125-L169) `<module>`

---

<a id="e-acc-pinv-je-639"></a>

### E-ACC-PINV-JE-639 · Shareholder access for System Manager, Accounts Manager, Accounts User

`permission` · trigger `metadata` · applies to Shareholder · confidence high

The Shareholder permission table grants create, delete, email, export, print, read, report, share, write at the default permission level to System Manager, Accounts Manager, Accounts User.

**Conditions**

- The applicable role is System Manager or Accounts Manager or Accounts User.

**Evidence** [shareholder.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L14-L14) `<module>`; [shareholder.json L125–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.json#L125-L169) `<module>`

---

<a id="e-acc-pinv-je-640"></a>

### E-ACC-PINV-JE-640 · Shareholder · naming series

`data-model` · trigger `client` · applies to Shareholder · confidence high

The Shareholder form defines `naming_series` (Select, choices ACC-SH-.YYYY.-).

**Evidence** [shareholder.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L14-L14) `<module>`; [shareholder.json L38–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.json#L38-L42) `<module>`

---

<a id="e-acc-pinv-je-641"></a>

### E-ACC-PINV-JE-641 · Shareholder · is company

`data-model` · trigger `client` · applies to Shareholder · confidence high

The Shareholder form defines `is_company` (Check, read-only, hidden, default 0).

**Evidence** [shareholder.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L14-L14) `<module>`; [shareholder.json L66–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.json#L66-L73) `<module>`

---

<a id="e-acc-pinv-je-642"></a>

### E-ACC-PINV-JE-642 · Shareholder · title fields

`data-model` · trigger `metadata` · applies to Shareholder · confidence high

The Shareholder schema specifies these fields and their constraints. It includes `title` (Data, required), `folio_no` (Data, unique, read-only), `company` (Link, target Company, required), `address_html` (HTML, read-only), `contact_html` (HTML, read-only), `share_balance` (Table, target Share Balance, read-only). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-640](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-640), [E-ACC-PINV-JE-641](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-641).

**Evidence** [shareholder.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L14-L14) `<module>`; [shareholder.json L28–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.json#L28-L107) `<module>`

---

<a id="e-acc-pinv-je-643"></a>

### E-ACC-PINV-JE-643 · Shareholder · contact list fields

`data-model` · trigger `metadata` · applies to Shareholder · confidence high

The Shareholder schema specifies these fields and their constraints. It includes `contact_list` (Code, read-only, hidden). The hidden field holds the contacts linked to this shareholder.

**Evidence** [shareholder.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L14-L14) `<module>`; [shareholder.json L108–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.json#L108-L115) `<module>`

---

<a id="e-acc-pinv-je-644"></a>

### E-ACC-PINV-JE-644 · History for order provisions

`integration` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Invoice, Purchase Receipt · confidence high

For invoice items with an order detail (`po_detail`) and no receipt detail (`pr_detail`), collect submitted nonreturn receipt lines for the selected order details. Read these in ascending posting date, posting time and receipt creation order. Use the company's default provisional account for missing row accounts. Keep a receipt line only when an uncancelled receipt ledger entry for its detail uses an account in the set collected from all candidate rows. Group surviving rows by order detail in their query order.

**Conditions**

- The invoice requests order-based provision reversals.
- At least one invoice line has an order detail without a receipt detail.
- Receipt parents must be submitted nonreturns and an active provisional ledger movement must qualify the detail.

**Steps**

1. Select and order candidate receipt items.
2. Substitute the company fallback for missing accounts before collecting the account set.
3. Intersect receipt details with qualifying ledger details and group them by order detail.

**Settings**

- Company `default_provisional_account` supplies the missing account on each selected receipt line.

**Edge cases**

- Absent eligible invoice items or an empty receipt selection yields no reversals.
- The ledger membership check uses the entire set of candidate accounts without pairing each detail to its own account.

**Porting notes**

- There is no explicit tie-breaker among details sharing all three parent ordering values.

**Evidence** [purchase_invoice.py L1527–1533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1527-L1533) `PurchaseInvoice.get_provisional_accounts`; [purchase_receipt.py L2218–2245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2218-L2245) `get_order_billing_provisional_reversals`; [purchase_receipt.py L2377–2402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2377-L2402) `get_provisional_receipt_rows`; [purchase_receipt.py L2405–2429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2405-L2429) `group_rows_with_provisional_entries`

**Tests cited** `TestPurchaseReceipt.test_order_invoices_reverse_receipt_provisional_entries`, `TestPurchaseReceipt.test_order_invoice_clears_the_provision_of_returned_receipts`

---

<a id="e-acc-pinv-je-645"></a>

### E-ACC-PINV-JE-645 · Receipt capacity after direct billing

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Invoice, Purchase Receipt · confidence high

For each qualifying receipt detail, add signed quantities on submitted return receipts to the original quantity and subtract the sum of submitted invoice quantities directly linked to that detail. Keep this result as the retained quantity (`kept_qty`) and initialize the remaining quantity from it. For each order detail consume the net submitted invoice quantity lacking a receipt reference, excluding the current invoice, using the forward allocation in [E-ACC-PINV-JE-646](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-646). Direct quantities include the current document if submitted. Only the order query excludes it and requires a null or empty receipt detail. Both sums include signed debit notes and absent sums count as zero.

**Conditions**

- Use the receipt groups selected in [E-ACC-PINV-JE-644](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-644).
- Only submitted parents contribute to the three quantity sums.
- Order-level invoice usage requires null or empty receipt detail and a different invoice name.

**Steps**

1. Compute direct billed quantities and signed returns by receipt detail.
2. Initialize each remaining amount from retained quantity.
3. Consume positive earlier order usage before allocating any current order rows.

**Edge cases**

- The direct invoice sum lacks the current-parent exclusion used for order quantities. The retained amount has no floor at zero.

**Formula**

Retained quantity = receipt quantity + signed receipt returns − directly invoiced quantity.

**Evidence** [purchase_invoice.py L1527–1533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1527-L1533) `PurchaseInvoice.get_provisional_accounts`; [purchase_receipt.py L2218–2245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2218-L2245) `get_order_billing_provisional_reversals`; [purchase_receipt.py L2432–2445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2432-L2445) `get_unreversed_receipt_qty`; [purchase_receipt.py L2448–2459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2448-L2459) `get_returned_receipt_qty`; [purchase_receipt.py L2462–2477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2462-L2477) `get_invoiced_qty`; [purchase_receipt.py L2480–2492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2480-L2492) `allocate_receipt_rows`; [purchase_receipt.py L2431–2478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2431-L2478) `<module>`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_skips_receipt_qty_billed_directly`, `TestPurchaseReceipt.test_order_invoice_with_a_receipt_row_reverses_the_provision_once`, `TestPurchaseReceipt.test_order_invoice_clears_the_provision_of_returned_receipts`

---

<a id="e-acc-pinv-je-646"></a>

### E-ACC-PINV-JE-646 · Consume and release receipt capacity

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Invoice, Purchase Receipt · confidence high

For prior order billing and nonnegative current order quantities traverse the receipt group in its stored order. At each line take the smaller of remaining demand and available quantity, skipping nonpositive slices. For negative current quantities traverse the group backwards using the magnitude requested and the quantity already consumed. Return negative slices for releases and restore availability. Stop each pass once demand is nonpositive or the group ends.

**Conditions**

- A matching receipt group exists for the order detail.
- Only a negative current invoice quantity invokes release.
- A slice changes the pool only when its magnitude is strictly positive.

**Steps**

1. For consumption subtract each positive slice from availability and demand.
2. For release add each positive magnitude to availability and subtract it from remaining demand.
3. Retain the updated quantities for the next invoice item and apply the relevant scaling factor to the signed allocations.

**Edge cases**

- Excess demand after the last line adds no slice. Zero demand stops immediately.

**Porting notes**

- All invoice rows share the mutable remaining quantities. Processing them independently can allocate the same receipt more than once.

**Formula**

Consumption = minimum of demand and remaining quantity. Release magnitude = minimum of demand and retained quantity less remaining quantity.

**Evidence** [purchase_invoice.py L1527–1533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1527-L1533) `PurchaseInvoice.get_provisional_accounts`; [purchase_receipt.py L2218–2245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2218-L2245) `get_order_billing_provisional_reversals`; [purchase_receipt.py L2432–2445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2432-L2445) `get_unreversed_receipt_qty`; [purchase_receipt.py L2480–2492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2480-L2492) `allocate_receipt_rows`; [purchase_receipt.py L2495–2507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2495-L2507) `release_receipt_rows`

**Tests cited** `TestPurchaseReceipt.test_order_invoices_reverse_receipt_provisional_entries`, `TestPurchaseReceipt.test_order_credit_note_restores_the_provision`, `TestPurchaseReceipt.test_order_invoices_submitted_out_of_order_clear_the_provision`

---

<a id="e-acc-pinv-je-647"></a>

### E-ACC-PINV-JE-647 · Measure existing provisional balances

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Invoice, Purchase Receipt · confidence high

Map selected receipt items and submitted receipt lines pointing to them to the original order details. Select other submitted invoice items matching either these receipt references or the order details. Prefer the order key from a matching receipt. Add invoice items with receipt detail to the booking set and keep those without receipt detail as order reversals. For these detail identifiers sum uncancelled credits less debits across the provisional account set, excluding the current voucher number. There is no voucher type, company or posting date condition on this balance query. A missing balance contributes zero.

**Conditions**

- Use the grouped receipts from [E-ACC-PINV-JE-644](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-644).
- The other invoice must be submitted with a different name and at least one matching reference.
- Only entries on the selected accounts with qualifying voucher details contribute.

**Steps**

1. Build the booking and order-only sets separately.
2. Aggregate the ledger net by voucher detail.
3. Sum booking nets by order and adjust for the current invoice as described in [E-ACC-PINV-JE-648](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-648).
4. Negate each order-only net and sum by order, retaining the per-invoice-item amount for linked returns.

**Edge cases**

- The receipt-link search for additional booking rows checks submission and the referenced row. It does not independently test a return flag.

**Formula**

Detail balance = sum of credit less debit. Previously reversed value by order = sum of negated order-only invoice detail balances.

**Evidence** [purchase_invoice.py L1527–1533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1527-L1533) `PurchaseInvoice.get_provisional_accounts`; [purchase_receipt.py L2218–2245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2218-L2245) `get_order_billing_provisional_reversals`; [purchase_receipt.py L2288–2308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2288-L2308) `get_posted_provision`; [purchase_receipt.py L2328–2334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2328-L2334) `get_receipt_return_rows`; [purchase_receipt.py L2337–2358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2337-L2358) `get_other_invoice_rows`; [purchase_receipt.py L2361–2374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2361-L2374) `get_provisional_balances`; [purchase_receipt.py L2288–2307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2288-L2307) `get_posted_provision`; [purchase_receipt.py L2359–2374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2359-L2374) `<module>`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_after_a_cancelled_one_reverses_only_the_open_provision`, `TestPurchaseReceipt.test_order_invoice_clears_the_provision_of_returned_receipts`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-648"></a>

### E-ACC-PINV-JE-648 · Avoid a second reversal for mixed billing

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Invoice, Purchase Receipt · confidence high

On a submitted invoice, inspect all its items for receipt details present in the eligible receipt groups. Multiply the smaller of invoice and receipt quantity by receipt rate and conversion rate. Accumulate by order detail and deduct that value from the booked provision before scaling the order-only allocations. For an invoice outside submitted status the deduction is absent.

**Conditions**

- The current invoice is submitted.
- The invoice item's receipt reference is in the grouped receipt detail map.

**Steps**

1. Resolve the order and original receipt for each matching detail.
2. Calculate each signed amount and sum it under its order.
3. Subtract each sum from the booking value of that order.

**Edge cases**

- Rows lacking a matching receipt contribute nothing.

**Formula**

Deduction = sum of minimum of invoice quantity and receipt quantity × receipt rate × receipt conversion rate.

**Evidence** [purchase_invoice.py L1527–1533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1527-L1533) `PurchaseInvoice.get_provisional_accounts`; [purchase_receipt.py L2218–2245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2218-L2245) `get_order_billing_provisional_reversals`; [purchase_receipt.py L2288–2308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2288-L2308) `get_posted_provision`; [purchase_receipt.py L2311–2325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2311-L2325) `get_own_receipt_row_reversals`; [purchase_receipt.py L2280–2281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2280-L2281) `get_unit_amount`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_with_a_receipt_row_reverses_the_provision_once`

---

<a id="e-acc-pinv-je-649"></a>

### E-ACC-PINV-JE-649 · Opening unit selection

`defaulting` · trigger `called-by:get_invoice_dict` · applies to Opening Invoice Creation Tool · confidence high

The opening item uses the cached stock unit from Stock Settings when present. Otherwise test distinct names for Nos in literal, system-language and user-language order against existing units. Use the first available in that order or leave the unit unset.

**Conditions**

- Only an absent stock default triggers the ordered lookup.

**Evidence** [opening_invoice_creation_tool.py L237–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L237-L238) `OpeningInvoiceCreationTool.get_invoice_dict.get_item_dict`; [opening_invoice_creation_tool.py L251–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L251-L253) `OpeningInvoiceCreationTool.get_invoice_dict.get_item_dict`; [utils.py L935–954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L935-L954) `get_default_stock_uom`

---

<a id="e-acc-pinv-je-650"></a>

### E-ACC-PINV-JE-650 · Opening item text

`defaulting` · trigger `called-by:get_invoice_dict` · applies to Opening Invoice Creation Tool · confidence high

Use the row item name for both fields when supplied. Independently default the description to the translated opening item label and the item name to its untranslated equivalent. Only the description receives an extra line with the original quantity on either precision failure.

**Conditions**

- The item name may be absent when constructing the invoice directly.
- Annotate only if quantity or extended value fails its precision check.

**Evidence** [opening_invoice_creation_tool.py L239–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L239-L258) `OpeningInvoiceCreationTool.get_invoice_dict.get_item_dict`

**Tests cited** `TestOpeningInvoiceCreationTool.test_quantity_rounding_preserves_opening_amount`

---

<a id="e-acc-pinv-je-652"></a>

### E-ACC-PINV-JE-652 · Opening dimension inheritance

`defaulting` · trigger `called-by:get_invoice_dict` · applies to Opening Invoice Creation Tool · confidence high

Read enabled Accounting Dimension records through the database value cache and use their field names only. Copy each value from the input row to the item. On the header prefer the tool value when truthy and otherwise take the item value.

**Conditions**

- Both loops exclude disabled dimensions.

**Evidence** [opening_invoice_creation_tool.py L265–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L265-L270) `OpeningInvoiceCreationTool.get_invoice_dict.get_item_dict`; [opening_invoice_creation_tool.py L293–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L293-L297) `OpeningInvoiceCreationTool.get_invoice_dict`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`

**Tests cited** `TestOpeningInvoiceCreationTool.test_opening_invoice_with_accounting_dimension`, `TestOpeningInvoiceCreationTool.test_opening_entry_project_linking`

---

<a id="e-acc-pinv-je-655"></a>

### E-ACC-PINV-JE-655 · Server numeric conversion and rounding

`calculation` · trigger `called-by:flt` · applies to All server calculations in this package · confidence high

For server amounts using `flt`, null or failed conversion yields zero and strings lose commas before conversion. Omitted precision leaves the floating value unrounded. With precision use an explicit method first, then System Settings, then legacy banker rounding. Legacy scales by ten to the precision, rounds to eight decimals, then rounds to nearest with exact halves going to even at zero precision and toward positive infinity otherwise. Divide by the scale.

**Conditions**

- Only a supplied precision invokes rounding.

**Settings**

- System Settings `rounding_method` selects the method unless supplied explicitly.

**Refused when**

- An unknown rounding method is reported and propagated.

**Formula**

Scale = ten raised to the requested precision.

**Evidence** [opening_invoice_creation_tool.py L240–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L240-L249) `OpeningInvoiceCreationTool.get_invoice_dict.get_item_dict`; [journal_entry.py L1027–1038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1027-L1038) `JournalEntry.set_amounts_in_company_currency`; [purchase_invoice.py L361–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L361-L372) `PurchaseInvoice.reset_receipt_qty`; [exchange_rate_revaluation.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L57-L67) `ExchangeRateRevaluation.set_total_gain_loss`; [share_transfer.py L203–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L203-L204) `ShareTransfer.basic_validations`; [invoice_discounting.py L140–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L140-L143) `InvoiceDiscounting.make_gl_entries`; [data.py L1123–1159](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1159) `flt`; [data.py L1242–1280](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1280) `rounded`

---

<a id="e-acc-pinv-je-656"></a>

### E-ACC-PINV-JE-656 · Rounding alternatives and field precision

`calculation` · trigger `called-by:flt` · applies to All server calculations in this package · confidence high

Modern banker rounding scales the magnitude, rounds to twelve places and treats distances from half below the binary tolerance as ties to even when that tolerance is below half. Otherwise use nearest even, then restore sign and scale. Commercial rounding nudges by one floating spacing away from zero before nearest rounding, using exact decimal half-away rounding for finite inputs when spacing reaches a quarter step. Both return zero for zero. Field precision uses explicit metadata first, then for currency a configured currency precision or format precision, optionally from the currency if available. Other fields use float precision or three.

**Conditions**

- Apply the selected alternative when rounding at a supplied precision.
- Currency-specific format requires the system switch and a stored format.

**Formula**

Binary tolerance = two raised to the difference between the base-two logarithm of the scaled nonzero magnitude and fifty-two.

**Evidence** [opening_invoice_creation_tool.py L240–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L240-L249) `OpeningInvoiceCreationTool.get_invoice_dict.get_item_dict`; [data.py L1248–1256](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1248-L1256) `rounded`; [data.py L1282–1338](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1338) `_round_away_from_zero`; [meta.py L940–968](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L968) `get_field_precision`

---

<a id="e-acc-pinv-je-657"></a>

### E-ACC-PINV-JE-657 · Dated currency lookup

`calculation` · trigger `called-by:get_exchange_rate` · applies to Exchange Rate Revaluation · confidence high

Without either currency return nothing. Validate both currency names, return one for identical currencies, then normalize the date. Search Currency Exchange for the pair through that date. Accounts Settings allows stale rates by default. If disabled require a date strictly later than the transaction date minus stale days, default one. Take one row by latest date then descending name, preferring a record exclusive to the requested buying or selling side on date ties and requiring that side when specified. Accept a stored zero. Only if absent try the inverse direction with side exchanged and invert a truthy result.

**Conditions**

- Both currencies must be supplied and distinct to query rates.

**Settings**

- Accounts Settings `allow_stale` controls the strict `stale_days` cutoff.

**Refused when**

- Nontext or nonexistent currencies are rejected as invalid.
- An invalid normalized date is rejected.

**Formula**

Inverse rate = one divided by the reverse quotation.

**Evidence** [exchange_rate_revaluation.py L286–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L286-L291) `ExchangeRateRevaluation.calculate_new_account_balance`; [utils.py L66–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L66-L98) `get_stored_exchange_rate`; [utils.py L101–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L101-L134) `get_exchange_rate`; [accounts_settings.json L202–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L202-L216) `<module>`

---

<a id="e-acc-pinv-je-658"></a>

### E-ACC-PINV-JE-658 · Pegged exchange rate fallback

`calculation` · trigger `called-by:get_exchange_rate` · applies to Exchange Rate Revaluation · confidence high

After stored rates fail, disabled Currency Exchange Settings returns zero. Otherwise implicit pegged conversion defaults off. When enabled, index Pegged Currencies child records by source, retaining the last base and numeric ratio per source. With both pegged use target ratio divided by source ratio times one for a shared base or the recursively fetched dated base rate for distinct bases. A missing base rate allows fallback. With only one peg directly linking the pair use source ratio for a pegged source or reciprocal target ratio for a pegged target. Only a truthy result ends lookup.

**Conditions**

- Neither direct nor inverse lookup has supplied a rate.
- Peg conversion requires the accounting switch and enabled fetching.

**Edge cases**

- No guard protects a zero ratio used as a divisor.

**Formula**

Two pegs give base rate × target ratio / source ratio.

**Evidence** [exchange_rate_revaluation.py L289–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L289-L289) `ExchangeRateRevaluation.calculate_new_account_balance`; [utils.py L18–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L18-L63) `get_pegged_currencies`; [utils.py L129–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L129-L145) `get_exchange_rate`; [accounts_settings.json L602–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L602-L608) `<module>`

---

<a id="e-acc-pinv-je-659"></a>

### E-ACC-PINV-JE-659 · Provider exchange rate fallback

`integration` · trigger `called-by:get_exchange_rate` · applies to Exchange Rate Revaluation · confidence high

When fetching is enabled and prior choices fail, check cache by date and original currency pair. A miss requires a system user. Request the configured endpoint with date and the two currencies, substituting known peg bases, formatting query parameters and walking configured response keys. The timeout defaults to ten seconds. Reject booleans and nonpositive or nonfinite rates, cache successful raw rates for six hours and check positivity and finiteness again on reuse. Apply target peg multiplication then source peg division. Propagate permission errors, but log other provider-stage failures, advise manual rate entry and return zero.

**Conditions**

- Fetching is enabled after local selection fails.
- A false cache value triggers the provider request.

**Refused when**

- A user outside the system user class cannot initiate an external lookup.
- An invalid provider rate triggers the logged zero fallback.

**Evidence** [exchange_rate_revaluation.py L289–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L289-L289) `ExchangeRateRevaluation.calculate_new_account_balance`; [utils.py L136–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L136-L210) `get_exchange_rate`

---

<a id="e-acc-pinv-je-660"></a>

### E-ACC-PINV-JE-660 · Journal balance inputs

`calculation` · trigger `called-by:get_balance_on` · applies to Journal Entry · confidence high

Use active GL movements on the account or its nested-set subtree. Missing account, date, party type, party and center can come from request fields. Limit through a supplied date. Otherwise test fiscal coverage for today without restricting posting dates. Missing fiscal coverage returns zero for nonfuture dates and retries today for a future date. Require account read unless bypassed. Apply a supplied center or its subtree only to profit and loss accounts and both party filters only together after party read permission. These calls include blank or null finance books. Sum database-rounded debits less database-rounded credits at currency precision in the requested currency, using base for a local-currency group. Null totals become zero.

**Conditions**

- The stock comparison requests company currency and skips account permission.
- The default bank lookup requests account currency when enabled.

**Refused when**

- Access denial for a required account or party blocks the balance query.
- The future-date retry requires a fiscal year covering today.

**Formula**

Balance = sum of individually rounded debits minus sum of individually rounded credits.

**Evidence** [journal_entry.py L235–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L235-L237) `JournalEntry.get_balance_for_periodic_accounting`; [journal_entry.py L1440–1442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1440-L1442) `get_default_bank_cash_account`; [journal_entry.py L1821–1828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1821-L1828) `get_average_exchange_rate`; [utils.py L200–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L200-L286) `get_balance_on`; [utils.py L303–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L303-L344) `get_balance_on`; [utils.py L1328–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1328-L1334) `get_currency_precision`

---

<a id="e-acc-pinv-je-661"></a>

### E-ACC-PINV-JE-661 · Warehouse account selection

`defaulting` · trigger `called-by:get_stock_and_account_balance` · applies to Journal Entry · confidence high

When more than one company Stock leaf exists, use the cached company warehouse map or rebuild on cache miss or test runs. Read warehouses by left then right tree bounds. Prefer the explicit account then the mapped parent, or nearest same-company populated ancestor by descending left boundary when the map is empty. Fall back to company inventory default then a sole Stock leaf. Omit unresolved warehouses without raising and cache the resolved account currencies. Only matching leaves restrict the stock sum.

**Conditions**

- Warehouse filtering requires multiple stock accounts and a nonempty matching leaf set.

**Evidence** [journal_entry.py L235–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L235-L237) `JournalEntry.get_balance_for_periodic_accounting`; [journal_entry.py L402–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L402-L406) `JournalEntry.validate_stock_accounts`; [utils.py L2053–2079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2053-L2079) `get_stock_and_account_balance`; [__init__.py L19–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L19-L64) `get_warehouse_account_map`; [__init__.py L67–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L96) `get_warehouse_account`; [__init__.py L107–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L107-L115) `get_company_default_inventory_account`

---

<a id="e-acc-pinv-je-662"></a>

### E-ACC-PINV-JE-662 · Asset status after journal changes

`state` · trigger `called-by:update_asset_value` · applies to Journal Entry · confidence high

Persist Draft for draft assets except Work In Progress for composite drafts, and Cancelled for cancelled assets. Submitted assets start Submitted. Prefer Scrapped for a scrap journal then Sold for a disposal date with a submitted nonreturn sales invoice item referencing the asset. Otherwise calculated assets are Fully Depreciated at or below the default book residual and Partially Depreciated below net purchase value after that test. Uncalculated assets use the fully depreciated flag. On submitted undisposed assets a pending noncancelled repair takes precedence as Out of Order. Otherwise required due maintenance gives In Maintenance unless fully depreciated.

**Conditions**

- Journal depreciation changes or disposal trigger status refresh.

**Evidence** [journal_entry.py L438–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L438-L439) `JournalEntry.update_asset_on_depreciation`; [journal_entry.py L475–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L475-L484) `JournalEntry.update_asset_on_disposal`; [journal_entry.py L592–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L592-L593) `JournalEntry.unlink_asset_reference`; [asset.py L907–987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L907-L987) `Asset.set_status`; [asset.py L1013–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1013-L1020) `Asset.get_default_finance_book_idx`

---

<a id="e-acc-pinv-je-663"></a>

### E-ACC-PINV-JE-663 · Parent deletion dependencies

`state` · trigger `on_trash` · applies to Journal Entry · confidence high

Before clearing payment references reject deletion of cancelled vouchers under immutable accounting. Check payment then accounting repost items by voucher type and name. Cancelled matches block deletion. Otherwise remove matching rows grouped by parent and do the same for unreconciliation allocations matching reference type and name. Save affected parents bypassing permissions, links and submitted-edit validation. Cancel submitted unreconciliation documents selected by voucher number alone and delete all selected documents. Remove nonsubmitted voucher bundles and all batches referencing the voucher.

**Conditions**

- Parent cleanup precedes payment order cleanup.
- The immutable restriction requires cancelled status.

**Refused when**

- Immutable accounting prevents deletion after cancellation.
- Cancelled repost parents must be deleted first.

**Evidence** [journal_entry.py L343–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L343-L347) `JournalEntry.on_trash`; [accounts_controller.py L604–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L604-L615) `AccountsController.on_trash`; [accounts_controller.py L547–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L547-L593) `AccountsController._remove_references_in_repost_doctypes`; [accounts_controller.py L516–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L516-L545) `AccountsController._remove_references_in_unreconcile`; [accounts_controller.py L643–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L643-L656) `AccountsController.remove_serial_and_batch_bundle`; [accounts_settings.json L485–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L485-L490) `<module>`

---

<a id="e-acc-pinv-je-664"></a>

### E-ACC-PINV-JE-664 · Optional deletion of linked ledger history

`state` · trigger `on_trash` · applies to Journal Entry · confidence high

Only with linked ledger deletion enabled in Accounts Settings, default off, delete cancelled system-generated Exchange Gain Or Loss journals referenced through cancelled account rows. Delete payment ledger rows for this voucher and delinked rows against it. Delete general, stock and advance payment ledger rows by voucher type and number. Also delete advance rows against the voucher for advance document types.

**Conditions**

- The setting must enable deletion and earlier parent cleanup must succeed.

**Settings**

- Accounts Settings `delete_linked_ledger_entries` enables ledger deletion.

**Evidence** [journal_entry.py L343–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L343-L347) `JournalEntry.on_trash`; [accounts_controller.py L617–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L617-L641) `AccountsController.on_trash`; [accounts_controller.py L595–601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L595-L601) `AccountsController._remove_advance_payment_ledger_entries`; [accounts_settings.json L270–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L270-L273) `<module>`; [utils.py L897–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L897-L919) `delete_exchange_gain_loss_journal`; [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`

---

<a id="e-acc-pinv-je-665"></a>

### E-ACC-PINV-JE-665 · Payment order allocation

`state` · trigger `called-by:update_payment_order_requests` · applies to Journal Entry · confidence high

Only for a linked payment order sum journal account-currency debits by complete reference pair. Read Payment Order Reference rows in index order matching parent, Payment Order parent type, journal payment reference and a set request. Take the lesser of requested row amount and remaining debit per pair, subtract it from the pool and forward positive allocations only. For each request subtract each allocation on submit or add on cancellation, rounding each update at Payment Entry Reference allocation precision and accumulating repeated allocations. Bulk write the resulting balance and status. On cancellation finally set affected requests to Payment Ordered and clear the matching order references.

**Conditions**

- There must be a payment order and matching references to change request balances.

**Refused when**

- A negative rounded balance on submission reports allocation above request outstanding.

**Evidence** [journal_entry.py L349–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L349-L354) `JournalEntry.update_payment_order_requests`; [payment_order.py L326–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L326-L345) `clear_payment_reference`; [payment_order.py L348–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L348-L375) `get_payment_request_allocations`; [payment_order.py L193–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L193-L197) `set_payment_requests_as_ordered`; [payment_request.py L1236–1285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1236-L1285) `update_payment_requests_as_per_pe_references`

---

<a id="e-acc-pinv-je-666"></a>

### E-ACC-PINV-JE-666 · Schedule reconciliation after journal movements

`state` · trigger `called-by:sync_payment_schedules` · applies to Journal Entry · confidence high

Load each distinct referenced sales or purchase invoice after advance unlinking on cancellation or after payment requests on submission. Only submitted nonreturns with terms qualify. Divide invoice outstanding by conversion rate or unity if party and invoice currencies differ. Round summed term outstanding less this target at invoice outstanding precision. For positive difference clear earliest due dates then lowest indices up to each outstanding. For negative difference restore in reverse order, exhausting paid amounts before discounts. For each nonzero signed change subtract it from outstanding and add to the chosen field. Subtract converted change rounded at term base outstanding precision from base outstanding and add it to base paid only for paid changes. Persist without modification timestamp, rerounding the remainder after each row until zero or exhausted.

**Conditions**

- Only submitted nonreturn invoice references with payment schedules participate.
- Restore discounts only for a remaining negative difference.

**Formula**

Change = lesser of positive remainder and outstanding, or greater of negative remainder and negated paid or discount balance.

**Evidence** [journal_entry.py L217–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L226) `JournalEntry.on_submit`; [journal_entry.py L333–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L333-L341) `JournalEntry.on_cancel`; [journal_entry.py L356–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L356-L360) `JournalEntry.sync_payment_schedules`; [utils.py L2375–2422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2375-L2422) `sync_payment_schedule_outstanding`

---

<a id="e-acc-pinv-je-667"></a>

### E-ACC-PINV-JE-667 · Journal customer exposure

`calculation` · trigger `called-by:check_credit_limit` · applies to Journal Entry · confidence high

Sum company customer active ledger debit less credit without a date bound. Include submitted nonclosed company customer sales orders below full billing at base grand total times the unbilled percentage. Under sales order bypass instead count only positive delivered fraction less billed fraction, floored at zero, weighted by item base net over order base net times base grand total. Require positive order base net, item amount and delivered quantity. Add the delivery exposure from [E-ACC-PINV-JE-669](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-669). Missing aggregates contribute zero.

**Conditions**

- Only a qualifying customer debit and nonzero credit limit require exposure.
- The bypass switches order valuation to delivered excess.

**Formula**

Delivered fraction = delivered quantity / quantity. Billed fraction = billed amount / amount.

**Evidence** [journal_entry.py L665–681](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L665-L681) `JournalEntry.check_credit_limit`; [customer.py L921–943](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L921-L943) `get_customer_outstanding`; [customer.py L1015–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1015-L1061) `get_customer_outstanding`

---

<a id="e-acc-pinv-je-668"></a>

### E-ACC-PINV-JE-668 · Party account precedence

`defaulting` · trigger `called-by:get_party_account` · applies to Journal Entry · confidence high

Require party type and company. With no customer or supplier identity take the company receivable or payable respectively. Otherwise use the first cached Party Account by parent type, parent and company without explicit ordering. For customers and suppliers try their group then company default on misses. Look up one active submitted GL currency for this company, party and type. If present and the account is absent or differs in currency replace it with an account from a separate single-row query with the same filters. Neither query specifies order. Finally use the company default for the party type account classification when unresolved. Check select permission for select-only users or read otherwise on a resolved account.

**Conditions**

- No advance account is requested by these journal callers.

**Refused when**

- Missing party type requires a type.
- Missing company requires a company.
- An inaccessible account cannot be selected or read.
- The journal party lookup also requires Account access.

**Evidence** [journal_entry.py L1466–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1466-L1467) `get_payment_entry_against_order`; [journal_entry.py L1715–1724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1715-L1724) `get_party_account_and_currency`; [party.py L503–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L503-L514) `get_party_account`; [party.py L526–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L526-L576) `<module>`; [party.py L595–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L595-L610) `<module>`; [party.py L621–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L621-L666) `get_party_gle_currency`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pinv-je-669"></a>

### E-ACC-PINV-JE-669 · Unbilled delivery exposure

`calculation` · trigger `called-by:get_customer_outstanding` · applies to Journal Entry · confidence high

For that customer and company group submitted sales invoice item stock quantities by delivery detail, excluding returns unless they update delivery billing. For return invoices linked to submitted return delivery rows use the original detail when available. Sum submitted deliveries with positive base net total outside Closed and Stopped, with no order or invoice link on the item and stock quantity greater than billed plus returned. Missing billed and returned quantities count as zero. Allocate base grand total by line base net share times remaining stock fraction.

**Conditions**

- The journal customer credit check is computing exposure.
- Include only qualifying positive remaining quantities.

**Formula**

Contribution = base grand total × item base net / base net total × (stock quantity − billed − returned) / stock quantity.

**Evidence** [journal_entry.py L665–681](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L665-L681) `JournalEntry.check_credit_limit`; [customer.py L945–1018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L945-L1018) `get_customer_outstanding`

---

<a id="e-acc-pinv-je-670"></a>

### E-ACC-PINV-JE-670 · Payment request status before cancellation override

`state` · trigger `called-by:update_payment_order_requests` · applies to Journal Entry · confidence high

Compare rounded remaining balance and requested value at allocation precision. At or above a positive requested value use Initiated for outward requests and Requested otherwise. Else use Paid at nonpositive balance and Partially Paid above zero. Use request grand total unless party currency differs from request currency and equals company currency with a complete valid reference and nonzero reference total. Then scale by reference base total over transaction total, preferring each rounded total when truthy over its grand total. Round at request outstanding precision in party currency.

**Conditions**

- Only allocated payment requests receive the comparison.
- Cancellation subsequently overwrites this status.

**Evidence** [journal_entry.py L349–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L349-L354) `JournalEntry.update_payment_order_requests`; [payment_order.py L336–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L336-L345) `update_payment_requests_from_journal_entry`; [payment_request.py L1202–1233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1202-L1233) `get_requested_amount_in_party_account_currency`; [payment_request.py L1289–1315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1289-L1315) `get_payment_requests_with_total_requested`

---

<a id="e-acc-pinv-je-671"></a>

### E-ACC-PINV-JE-671 · Posting timestamp before order chronology

`defaulting` · trigger `validate` · applies to Purchase Invoice · confidence high

Before checking order dates, import or restore with a posting date forces explicit posting time mode. In automatic mode overwrite both date and time from one current timestamp including fractional seconds. In explicit mode parse any populated time, leaving an omitted time alone.

**Conditions**

- Import or restore needs a date to force explicit mode.
- Only supplied explicit times need parsing.

**Refused when**

- An unparseable time is rejected as an invalid posting time.

**Evidence** [purchase_invoice.py L296–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L296-L303) `PurchaseInvoice.validate`; [transaction_base.py L37–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L37-L50) `TransactionBase.validate_posting_time`

---

<a id="e-acc-pinv-je-672"></a>

### E-ACC-PINV-JE-672 · Zero quantities before buying defaults

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

On nonreturns outside debit-note mode reject numerically zero quantity unless the zero-quantity flag permits it or stock is updated and the row has rejected quantity. Stock-updating returns independently collect every row with both accepted and rejected quantities numerically zero. Nonstock returns skip that test.

**Conditions**

- Ordinary checks exclude returns, debit notes and the zero override.
- Return checks require stock update.

**Refused when**

- An ordinary zero identifies the item and row requiring quantity.
- A stock return lists all rows requiring accepted or rejected movement.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L306–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L306-L314) `AccountsController.validate`; [accounts_controller.py L1827–1837](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1827-L1837) `AccountsController.validate_zero_qty_for_return_invoices_with_stock`; [accounts_controller.py L1839–1842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1842) `AccountsController.is_stock_receipt`; [accounts_controller.py L1845–1860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1845-L1860) `AccountsController.validate_qty_is_not_zero`

---

<a id="e-acc-pinv-je-673"></a>

### E-ACC-PINV-JE-673 · Retain deliberate zero rates and remove stale bundles

`state` · trigger `validate` · applies to Purchase Invoice · confidence high

Mark a row to keep zero only for a supplied numerically zero rate without the omission flag or nonzero percentage discount, amount discount or margin. Apply validation defaults only for a populated action other than update after submit. Check the price list under [E-ACC-PINV-JE-713](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-713). On submission without stock update clear populated main item bundle links. If any were cleared delete nonsubmitted bundles by voucher and batches by reference.

**Conditions**

- Defaults require a recognized nonempty action other than post-submission update.
- Bundle cleanup requires submission without stock update and a populated main bundle.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L316–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L316-L323) `AccountsController.validate`; [accounts_controller.py L997–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L997-L1008) `AccountsController.flag_zero_rates_entered`; [accounts_controller.py L199–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L199-L208) `AccountsController.remove_bundle_for_non_stock_invoices`; [accounts_controller.py L643–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L643-L656) `AccountsController.remove_serial_and_batch_bundle`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pinv-je-674"></a>

### E-ACC-PINV-JE-674 · Fiscal, account and internal validation order

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Check a populated posting date against active fiscal years for the company under [E-ACC-PINV-JE-712](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-712). Reject any item expense equal to the invoice payable, including equal blank values. For returns reject positive child quantities and negative item rates unless Buying Settings permits negative rates, default off. For other invoices reset stale deferred fields and check dates. Check internal references, currencies and rates before suppressing pricing and included taxes and setting incoming rates. On drafts zero existing billed amount and delivered quantity fields, then inspect original outstanding.

**Conditions**

- Fiscal validation requires a date.
- Return sign checks precede internal pricing.
- Only drafts reset internal fields.

**Refused when**

- A date outside active fiscal years fails.
- An item expense matching the party account is refused.
- Positive return quantities must be negative.
- A negative rate requires the buying switch.
- The shared ordinary branch rejects negative quantities when run on nonreturns.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L327–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L327-L345) `AccountsController.validate`; [accounts_controller.py L1050–1096](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1050-L1096) `AccountsController.validate_date_with_fiscal_year`; [accounts_controller.py L503–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L503-L511) `AccountsController.init_internal_values`; [status_updater.py L283–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L283-L333) `StatusUpdater.validate_qty`; [buying_settings.json L277–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L277-L280) `<module>`

---

<a id="e-acc-pinv-je-675"></a>

### E-ACC-PINV-JE-675 · Tax and party checks around schedule calculation

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Before populating taxes reject a disabled selected template. For each populated tax account reject trade classifications then company mismatch. After schedule handling check supplier eligibility, permitted items, currency and original account in that order. Absent supplier identity bypasses the party-specific item test. [E-ACC-PINV-JE-714](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-714) through [E-ACC-PINV-JE-716](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-716) detail the defaults and restrictions.

**Conditions**

- Template checks require a selected template.
- Account checks require a populated tax account.

**Refused when**

- Disabled tax templates cannot be used.
- Receivable or Payable tax heads must be replaced.
- A tax head outside the invoice company is rejected.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L347–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L347-L353) `AccountsController.validate`; [accounts_controller.py L366–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L366-L372) `AccountsController.validate`; [accounts_controller.py L1669–1686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1669-L1686) `AccountsController.validate_enabled_taxes_and_charges`; [accounts_controller.py L4019–4028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4019-L4028) `validate_account_is_not_party_account`; [accounts_controller.py L2920–2930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2920-L2930) `AccountsController.validate_party_specific_items`

---

<a id="e-acc-pinv-je-676"></a>

### E-ACC-PINV-JE-676 · Advance exchange difference write

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

With advances and an invoice conversion rate other than unity, resolve payable currency using its company default if blank. Only when that currency equals invoice currency, write exchange gain or loss on each nonzero allocation whose reference rate differs. Subtract the invoice-valued allocation from the reference-valued allocation without explicit rounding. Leave skipped rows unchanged.

**Conditions**

- Advances exist, conversion is nonunit and payable currency equals invoice currency.
- Allocation is truthy and rates differ.

**Formula**

Difference = reference rate × allocation − invoice rate × allocation.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L385–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L385-L385) `AccountsController.validate`; [accounts_controller.py L2068–2084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2068-L2084) `AccountsController.set_advance_gain_or_loss`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

---

<a id="e-acc-pinv-je-677"></a>

### E-ACC-PINV-JE-677 · Unrealized transfer account

`defaulting` · trigger `validate` · applies to Purchase Invoice · confidence high

Only for an internal supplier representing this same company, fill an absent unrealized profit or loss ledger from the cached company setting. Keep any supplied account and leave external invoices alone.

**Conditions**

- An internal transfer lacks an invoice account.

**Refused when**

- With no company fallback the operator must supply the account or configure its default.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L388–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L388-L388) `AccountsController.validate`; [accounts_controller.py L3415–3433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3415-L3433) `AccountsController.set_inter_company_account`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

---

<a id="e-acc-pinv-je-678"></a>

### E-ACC-PINV-JE-678 · Regional, pricing and address validation

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Use temporary company context for regional and electronic invoice hooks, whose base implementations are empty. Apply transaction pricing unless ignored, set totals in words and fill a missing letterhead from Company. Validate populated dimension companies on header and children. With supplier present require supplier address and contact, when set, among its Address and Contact dynamic links. Require company Address links for populated billing and shipping addresses, skipping shipping when any line is supplier delivered.

**Conditions**

- Pricing requires the ignore flag off.
- Only populated links are checked.
- Supplier delivery exempts the shipping address.

**Refused when**

- A foreign dimension company fails.
- An unlinked supplier address fails.
- The shared shipping-party guard rejects an unlinked party shipping address where supplied, which this supplier call omits.
- An unlinked contact fails.
- An unmatched company address must belong to this company.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L393–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L393-L404) `AccountsController.validate`; [accounts_controller.py L406–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L406-L446) `AccountsController.validate_company_linked_addresses`; [accounts_controller.py L449–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L449-L450) `AccountsController.is_drop_ship`; [accounts_controller.py L499–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L499-L501) `AccountsController.set_default_letter_head`; [accounts_controller.py L5551–5558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5551-L5558) `<module>`; [accounts_controller.py L658–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L658-L689) `AccountsController.validate_company_in_accounting_dimension`; [accounts_controller.py L691–719](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L691-L719) `AccountsController.validate_party_address_and_contact`; [accounts_controller.py L721–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L721-L729) `AccountsController.validate_party_contact`

---

<a id="e-acc-pinv-je-679"></a>

### E-ACC-PINV-JE-679 · Draft bundle reuse and serial cleanup

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

On drafts collect both bundle fields separately per item, packed and supplied table and seek one submitted Stock Ledger Entry with any of those bundles, with no cancellation filter or explicit order. Check inspection on nonreturns, then bundle company and warehouse, serial and batch data. Normalize populated item and packed serial lists to one entry per line. Enable zero valuation for customer-provided items.

**Conditions**

- Only drafts check reuse.
- Returns skip inspection.
- Only customer-provided items acquire zero valuation permission here.

**Refused when**

- A submitted ledger match identifies the bundle and voucher already using it.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [stock_controller.py L144–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L144-L154) `StockController.validate`; [stock_controller.py L269–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L269-L300) `StockController.validate_duplicate_serial_and_batch_bundle`; [stock_controller.py L494–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L494-L505) `StockController.clean_serial_nos`; [stock_controller.py L2168–2172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2168-L2172) `StockController.validate_customer_provided_item`; [serial_no.py L181–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L181-L186) `clean_serial_no_string`

---

<a id="e-acc-pinv-je-680"></a>

### E-ACC-PINV-JE-680 · Equal units before computing stock rate

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

When invoice and stock units coincide and the factor differs from one, replace it with one and alert. For every item write stock unit rate as row rate divided by the resulting factor or unity if falsy. No explicit rounding occurs here.

**Conditions**

- Only equal units trigger correction.
- Every item receives a stock rate.

**Formula**

Stock unit rate = rate / (conversion factor or one).

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [stock_controller.py L156–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L156-L157) `StockController.validate`; [stock_controller.py L216–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L216-L228) `StockController.reset_conversion_factor`; [stock_controller.py L2174–2185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2174-L2185) `StockController.set_rate_of_stock_uom`

---

<a id="e-acc-pinv-je-681"></a>

### E-ACC-PINV-JE-681 · Transfer and mandatory dimension gates

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For internal transfers check source warehouse on stock updates unless a draft bypasses mandatory fields. Require company currency. The packed-items refusal only concerns Sales Invoice. Check transfer chronology and on submitted nonreturns check quantities. Outside internal transfers clear populated target and source warehouses. Before cancellation only, stock-updating invoices check mandatory dimension fields on items, packed and supplied rows. Exempt named nonstock items and ignore fields absent from child metadata, already populated or with a false condition evaluated on child and parent.

**Conditions**

- The internal supplier represents this company.
- Mandatory dimensions apply only before cancellation with stock update.

**Refused when**

- Selling-side internal delivery requires a target warehouse, outside the purchase path.
- A missing required source identifies the row.
- Foreign transfer currency is refused.
- Packed internal sales are refused only on the sales path.
- A required dimension identifies the row and missing field.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [stock_controller.py L158–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L158-L159) `StockController.validate`; [stock_controller.py L2187–2206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2187-L2206) `StockController.validate_internal_transfer`; [stock_controller.py L2208–2235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2208-L2235) `StockController.validate_in_transit_warehouses`; [stock_controller.py L1706–1749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1706-L1749) `StockController.validate_inventory_dimension_mandatory`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_cannot_be_posted_before_sales_invoice`

---

<a id="e-acc-pinv-je-699"></a>

### E-ACC-PINV-JE-699 · Select prior billing during validation

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

When receipt billing applies on validate (the invoice is not a return, or the return updates receipt billing, or it references a receipt row with negative received quantity), over-billing against the receipt is checked per receipt detail (`pr_detail`). If Buying Settings `set_landed_cost_based_on_purchase_invoice_rate` is off, the check is by amount (`amount`). If it is on, the check is by quantity (`qty`), and the reference is the receipt row `received_qty` when Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` is on, otherwise the receipt row `qty`. Prior usage is taken from other submitted invoice rows as described in [E-ACC-PINV-JE-278](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-278), including its purchase-return exception. On the quantity path only, a nonzero quantity of linked debit notes is capped by the physical returns still unused, and a result that rounds to zero at nine places becomes zero.

**Conditions**

- The invoice is ordinary, updates receipt billing or references negative received quantity on a return.
- Without that last exception omit returns that do not update billing.

**Settings**

- Buying Settings `set_landed_cost_based_on_purchase_invoice_rate` off: billing is checked by amount; on: by quantity.
- Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` on (quantity check only): the reference is `received_qty`; off: `qty`.

**Formula**

For nonzero linked net, billed quantity = other quantity − minimum of linked net and unused physical returns. Otherwise retain the other quantity.

**Evidence** [purchase_invoice.py L333–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L333-L345) `PurchaseInvoice.validate`; [purchase_invoice.py L2250–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2250-L2278) `PurchaseInvoice.counts_as_receipt_billing`; [accounts_controller.py L2729–2753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2729-L2753) `AccountsController.get_already_billed_amount`; [purchase_receipt.py L1641–1693](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1641-L1693) `get_billed_qty_amount_against_purchase_receipt`

**Tests cited** `TestPurchaseInvoice.test_non_updating_debit_note_gives_no_qty_billing_room`, `TestPurchaseInvoice.test_non_updating_debit_note_capped_by_purchase_return`, `TestPurchaseInvoice.test_rate_only_debit_note_gives_no_qty_billing_room`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-acc-pinv-je-700"></a>

### E-ACC-PINV-JE-700 · Status call before stock conflict validation

`state` · trigger `validate` · applies to Purchase Invoice · confidence high

Derive in memory with no explicit status or persistence request. New invoices exit immediately after setting Draft only for amendments. Existing drafts become Draft. On cancellation only a local variable changes. Submitted invoices use [E-ACC-PINV-JE-288](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-288) with internal transfer then overdue taking priority over payment and return tests.

**Conditions**

- Only existing submitted invoices enter the payment status sequence.

**Evidence** [purchase_invoice.py L346–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L346-L347) `PurchaseInvoice.validate`; [purchase_invoice.py L2318–2354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2318-L2354) `PurchaseInvoice.set_status`

**Tests cited** `TestPurchaseInvoice.test_standalone_return_updates_paid_invoice_status`, `TestPurchaseInvoice.test_debit_note`, `TestPurchaseInvoice.test_is_paid_default_paid_amount_is_in_invoice_currency`

---

<a id="e-acc-pinv-je-703"></a>

### E-ACC-PINV-JE-703 · Warehouse defaults after intercompany checks

`defaulting` · trigger `validate` · applies to Purchase Invoice · confidence high

In order process destination, rejected then source. A changed truthy default with a previous document propagates to matching saved rows by name only if none changed that field. Include saved packed rows for destination only. Skip supplier-delivered rows when copying destination. After copying recheck write access. Independently clear each header default when more than one distinct item value remains, counting blanks and excluding supplier-delivered destinations.

**Conditions**

- A previous record, populated changed default and no concurrent saved row field edits are needed for propagation.
- The mixed-value check always runs.

**Refused when**

- Insufficient write permission after propagation prevents saving.

**Evidence** [purchase_invoice.py L352–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L352-L354) `PurchaseInvoice.validate`; [transaction_base.py L254–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L254-L276) `TransactionBase.reset_default_field_value`; [transaction_base.py L278–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L278-L300) `TransactionBase.copy_changed_default_field`

---

<a id="e-acc-pinv-je-705"></a>

### E-ACC-PINV-JE-705 · Write-off currency lookup

`defaulting` · trigger `called-by:make_write_off_gl_entry` · applies to Purchase Invoice · confidence high

Resolve the write-off account currency separately from the supplier payable. Cache by account and when the account currency is blank use that account company’s default currency. The write-off posting as a whole, both movements, is summarised in [E-ACC-PINV-JE-268](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-268).

**Conditions**

- The write-off account exists and the numeric write-off is nonzero.

**Evidence** [purchase_invoice.py L1124–1127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1124-L1127) `PurchaseInvoice.get_gl_entries`; [purchase_invoice.py L2001–2002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2001-L2002) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2001–2002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2001-L2002) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2033–2035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2033-L2035) `PurchaseInvoice.make_write_off_gl_entry`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

**Tests cited** `TestPurchaseInvoice.test_auto_allocated_advance_leaves_room_for_write_off`

---

<a id="e-acc-pinv-je-706"></a>

### E-ACC-PINV-JE-706 · Payable counterpart on write-off

`posting` · trigger `called-by:make_write_off_gl_entry` · applies to Purchase Invoice · confidence high

The first movement debits the supplier payable. Set its descriptive counterpart to the selected write-off ledger and carry header project and cost center. The write-off posting as a whole, both movements, is summarised in [E-ACC-PINV-JE-268](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-268).

**Conditions**

- The write-off account exists and the numeric write-off is nonzero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Supplier payable | Write-off | `base_write_off_amount` and `write_off_amount` | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1124–1127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1124-L1127) `PurchaseInvoice.get_gl_entries`; [purchase_invoice.py L2001–2002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2001-L2002) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2004–2025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2004-L2025) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2004–2041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2004-L2041) `PurchaseInvoice.make_write_off_gl_entry`

**Tests cited** `TestPurchaseInvoice.test_auto_allocated_advance_leaves_room_for_write_off`

---

<a id="e-acc-pinv-je-707"></a>

### E-ACC-PINV-JE-707 · Base movements on write-off

`posting` · trigger `called-by:make_write_off_gl_entry` · applies to Purchase Invoice · confidence high

Use the base write-off as the supplier debit and its numeric conversion as the write-off credit regardless of ledger currencies. No explicit rounding occurs in these assignments. The write-off posting as a whole, both movements, is summarised in [E-ACC-PINV-JE-268](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-268).

**Conditions**

- The write-off account exists and the numeric write-off is nonzero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Supplier payable | Write-off | `base_write_off_amount` and `write_off_amount` | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1124–1127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1124-L1127) `PurchaseInvoice.get_gl_entries`; [purchase_invoice.py L2001–2002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2001-L2002) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2011–2014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2011-L2014) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2032–2035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2032-L2035) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2004–2041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2004-L2041) `PurchaseInvoice.make_write_off_gl_entry`

**Tests cited** `TestPurchaseInvoice.test_auto_allocated_advance_leaves_room_for_write_off`

---

<a id="e-acc-pinv-je-708"></a>

### E-ACC-PINV-JE-708 · Write-off transaction debit

`posting` · trigger `called-by:make_write_off_gl_entry` · applies to Purchase Invoice · confidence high

Assign the invoice write-off to transaction debit even when the supplier account uses company currency. Only the account debit switches to base in that case. The write-off posting as a whole, both movements, is summarised in [E-ACC-PINV-JE-268](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-268).

**Conditions**

- The write-off account exists and the numeric write-off is nonzero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Supplier payable | Write-off | `base_write_off_amount` and `write_off_amount` | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1124–1127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1124-L1127) `PurchaseInvoice.get_gl_entries`; [purchase_invoice.py L2001–2002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2001-L2002) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2011–2015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2011-L2015) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2004–2041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2004-L2041) `PurchaseInvoice.make_write_off_gl_entry`

**Tests cited** `TestPurchaseInvoice.test_auto_allocated_advance_leaves_room_for_write_off`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-acc-pinv-je-709"></a>

### E-ACC-PINV-JE-709 · Write-off voucher identity

`posting` · trigger `called-by:make_write_off_gl_entry` · applies to Purchase Invoice · confidence high

Set the payable movement’s against-voucher type to this invoice type. Select the original number for a linked return regardless of self-outstanding preference and this number otherwise. The write-off posting as a whole, both movements, is summarised in [E-ACC-PINV-JE-268](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-268).

**Conditions**

- The write-off account exists and the numeric write-off is nonzero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Supplier payable | Write-off | `base_write_off_amount` and `write_off_amount` | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1124–1127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1124-L1127) `PurchaseInvoice.get_gl_entries`; [purchase_invoice.py L2001–2002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2001-L2002) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2016–2020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2016-L2020) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2004–2041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2004-L2041) `PurchaseInvoice.make_write_off_gl_entry`

**Tests cited** `TestPurchaseInvoice.test_auto_allocated_advance_leaves_room_for_write_off`

---

<a id="e-acc-pinv-je-710"></a>

### E-ACC-PINV-JE-710 · Write-off credit counterpart

`posting` · trigger `called-by:make_write_off_gl_entry` · applies to Purchase Invoice · confidence high

Set the second movement’s descriptive counterpart to the supplier. Use header cost center if present and the write-off cost center otherwise. The write-off posting as a whole, both movements, is summarised in [E-ACC-PINV-JE-268](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-268).

**Conditions**

- The write-off account exists and the numeric write-off is nonzero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Supplier payable | Write-off | `base_write_off_amount` and `write_off_amount` | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1124–1127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1124-L1127) `PurchaseInvoice.get_gl_entries`; [purchase_invoice.py L2001–2002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2001-L2002) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2027–2041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2027-L2041) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2004–2041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2004-L2041) `PurchaseInvoice.make_write_off_gl_entry`

**Tests cited** `TestPurchaseInvoice.test_auto_allocated_advance_leaves_room_for_write_off`

---

<a id="e-acc-pinv-je-711"></a>

### E-ACC-PINV-JE-711 · Write-off transaction credit

`posting` · trigger `called-by:make_write_off_gl_entry` · applies to Purchase Invoice · confidence high

The write-off movement carries the invoice write-off as transaction credit independently of the ledger currency. Only the account credit switches to base when the resolved currency equals company currency. The write-off posting as a whole, both movements, is summarised in [E-ACC-PINV-JE-268](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-268).

**Conditions**

- The write-off account exists and the numeric write-off is nonzero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Supplier payable | Write-off | `base_write_off_amount` and `write_off_amount` | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1124–1127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1124-L1127) `PurchaseInvoice.get_gl_entries`; [purchase_invoice.py L2001–2002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2001-L2002) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2032–2037](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2032-L2037) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2004–2041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2004-L2041) `PurchaseInvoice.make_write_off_gl_entry`

**Tests cited** `TestPurchaseInvoice.test_auto_allocated_advance_leaves_room_for_write_off`

---

<a id="e-acc-pinv-je-712"></a>

### E-ACC-PINV-JE-712 · Fiscal year before supplier bill lookup

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

On nonreturns with bill number and uniqueness enabled, read the company fiscal year cache or load active years restricted to this company or unrestricted, ordering company matches first then later starts. Use the first year covering posting date inclusively. Failure precedes the duplicate query.

**Conditions**

- The setting defaults off.
- The invoice is a nonreturn with bill number and uniqueness enabled.

**Refused when**

- A date without a matching active year is refused for the company.

**Evidence** [purchase_invoice.py L306–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L306-L309) `PurchaseInvoice.validate`; [purchase_invoice.py L2159–2162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2159-L2162) `PurchaseInvoice.validate_supplier_invoice`; [utils.py L86–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L86-L94) `get_fiscal_year`; [utils.py L115–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L115-L143) `get_fiscal_years`; [utils.py L147–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L147-L170) `_get_fiscal_years`; [accounts_settings.json L140–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L140-L144) `<module>`

---

<a id="e-acc-pinv-je-713"></a>

### E-ACC-PINV-JE-713 · Price list eligibility

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

A blank price list passes. Require an enabled buying list, allowing either side for an internal transfer. A linked return may retain the identical list of its submitted original despite either defect. A missing record counts as disabled.

**Conditions**

- A list is present.
- The submitted return source exception takes priority.

**Refused when**

- A disabled list blocks validation.
- A list incompatible with buying blocks external purchases.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L320–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L320-L320) `AccountsController.validate`; [accounts_controller.py L452–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L452-L497) `AccountsController.validate_price_list`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

---

<a id="e-acc-pinv-je-714"></a>

### E-ACC-PINV-JE-714 · Initial tax rows

`defaulting` · trigger `validate` · applies to Purchase Invoice · confidence high

Skip automatic population with existing taxes, point of sale or the suppression flag set by opening import. Otherwise append rows from a chosen master if enabled, then independently process populated item tax maps, parsing strings as JSON. For each account absent so far add one additive Total row on net total with zero rate, account as description and the item template marker.

**Conditions**

- Taxes start empty and automatic addition is allowed.
- Master addition requires a template and its switch.
- Item addition requires its own switch and a new account.

**Settings**

- Accounts Settings `add_taxes_from_taxes_and_charges_template` defaults off.
- Accounts Settings `add_taxes_from_item_tax_template` defaults on.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L353–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L353-L353) `AccountsController.validate`; [accounts_controller.py L1603–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1603-L1663) `AccountsController.set_taxes_and_charges`; [accounts_settings.json L174–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L174-L178) `<module>`; [accounts_settings.json L610–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L610-L615) `<module>`; [opening_invoice_creation_tool.py L343–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L343-L348) `start_import`

---

<a id="e-acc-pinv-je-715"></a>

### E-ACC-PINV-JE-715 · Supplier eligibility and item scope

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For a named supplier, check disabled status before frozen status unless `ignore_party_validation` bypasses both. Independently read Party Specific Item rules without permission checks for this supplier, its group and all ancestors. With rules, require every coded item to match by name, variant parent, brand or membership of an allowed item group subtree. Treat missing variant and brand as empty. Exempt nonpositive return rows referencing the same code on a submitted child of the original invoice.

**Conditions**

- A supplier is set.
- Status bypass leaves item restrictions active.
- No rules or no eligible rows skips item validation.

**Settings**

- Company `role_allowed_for_frozen_entries` permits frozen parties.

**Refused when**

- A disabled supplier cannot be used.
- A frozen supplier needs the company override role.
- A disallowed item identifies the row and supplier and blocks validation.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L368–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L368-L369) `AccountsController.validate`; [accounts_controller.py L2916–2970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2916-L2970) `AccountsController.validate_party`; [party.py L953–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L953-L967) `validate_party_frozen_disabled`; [party_specific_item.py L46–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L46-L92) `get_allowed_items_condition`; [party_specific_item.py L173–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L173-L189) `get_party_rules`

---

<a id="e-acc-pinv-je-716"></a>

### E-ACC-PINV-JE-716 · Invoice and supplier ledger currencies

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

With supplier and invoice currency, resolve the company party account under [E-ACC-PINV-JE-668](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-668). Require its populated foreign currency to match the invoice. Independently, except on openings, read one active submitted general ledger currency for company, party type and party without explicit ordering. With no such currency and multiple currencies disabled, require matching payable and invoice currencies. A named payable defaults its blank currency to company currency, while an absent payable supplies none.

**Conditions**

- Foreign supplier currency limits populated invoice currencies.
- The second check requires a nonopening invoice, no previous ledger currency and the setting off.

**Settings**

- Accounts Settings `allow_multi_currency_invoices_against_single_party_account` defaults off.

**Refused when**

- A different foreign party currency blocks entry.
- The first posting cannot use different payable and invoice currencies unless enabled.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L370–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L370-L371) `AccountsController.validate`; [accounts_controller.py L2995–3040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2995-L3040) `AccountsController.validate_currency`; [party.py L613–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L613-L642) `get_party_account_currency`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`; [accounts_settings.json L374–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L374-L379) `<module>`

---

<a id="e-acc-pinv-je-717"></a>

### E-ACC-PINV-JE-717 · Outstanding target on unpaid debit notes

`state` · trigger `validate` · applies to Purchase Invoice · confidence high

Before recalculating totals on an unpaid, non-POS linked return, read original outstanding by invoice name. If self allocation is already set, explain how to update the original instead. Otherwise enable self allocation only if the magnitude of numeric rounded total, falling back on zero to grand total, strictly exceeds numeric original outstanding. Missing amounts convert to zero. Both messages suggest later reconciliation. Leave the flag unchanged in all other cases.

**Conditions**

- The invoice has outstanding, refers to an original and is a return.
- Paid or point-of-sale invoices skip the check.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L345–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L345-L345) `AccountsController.validate`; [accounts_controller.py L245–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L245-L284) `AccountsController.validate_against_voucher_outstanding`

---

<a id="e-acc-pinv-je-718"></a>

### E-ACC-PINV-JE-718 · Internal source and counterpart currency

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

A nonreturn purchase from an internal supplier representing the invoice company requires a general, invoice or order intercompany link. Each line needs a Sales Invoice Item or delivery packed detail. Separately, whenever the counterpart invoice is set, including on returns, require the currency to match the referenced Sales Invoice if its currency is populated.

**Conditions**

- Only same-company internal nonreturns need the source references.
- Counterpart currency must exist to enforce equality.

**Refused when**

- A missing internal sale reference requires creation from the source document.
- A missing sales or packed detail identifies the offending row.
- A counterpart currency mismatch identifies the required currency.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L335–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L335-L336) `AccountsController.validate`; [accounts_controller.py L1098–1139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1098-L1139) `AccountsController.validate_inter_company_reference`; [accounts_controller.py L123–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L123-L130) `<module>`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

---

<a id="e-acc-pinv-je-719"></a>

### E-ACC-PINV-JE-719 · Internal invoice rate consistency

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For a linked invoice with an internal supplier or customer flag and rate maintenance enabled, read Sales Invoice Item rates by referenced child names without parent or status filters. Ignore missing references and null rates. When the absolute difference after rounding at item rate precision reaches 0.01, warn per row unless the action is Stop. Under Stop collect violations unless the configured override role occurs in the current user’s role rows.

**Conditions**

- Internal flag and linked counterpart invoice are present.
- Rate maintenance is active and a reference rate exists.

**Settings**

- Accounts Settings `maintain_same_internal_transaction_rate` defaults off. The action `maintain_same_rate_action` defaults to Stop. The override uses `role_to_override_stop_action`.

**Refused when**

- Under Stop, report all mismatches together and block users without the override role.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L339–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L339-L339) `AccountsController.validate`; [accounts_controller.py L1141–1223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1141-L1223) `AccountsController.validate_internal_transaction`; [transaction_base.py L229–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L229-L237) `TransactionBase.get_reference_details`; [accounts_settings.json L564–584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L564-L584) `<module>`

---

<a id="e-acc-pinv-je-720"></a>

### E-ACC-PINV-JE-720 · Internal purchase pricing

`defaulting` · trigger `validate` · applies to Purchase Invoice · confidence high

On internal transfers enable pricing suppression if off and clear tax inclusion on every tax included in the printed rate. Alert separately for each kind of change. Only with stock update populate sales incoming rates under [E-ACC-PINV-JE-721](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-721). On nonreturns without arm’s-length pricing clear both discounts and the margin value even when rates agree. Replace differing rates with the sales incoming rate and alert per changed row.

**Conditions**

- Same-company internal supplier is required.
- Rate replacement requires stock movement, a nonreturn and arm’s-length pricing off.

**Settings**

- Stock Settings `allow_internal_transfer_at_arms_length_price` defaults off.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L340–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L340-L342) `AccountsController.validate`; [accounts_controller.py L1225–1248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1225-L1248) `AccountsController`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [buying_controller.py L1210–1253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1210-L1253) `BuyingController.set_incoming_rate`; [stock_settings.json L427–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L427-L430) `<module>`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_with_rejected_qty`

---

<a id="e-acc-pinv-je-721"></a>

### E-ACC-PINV-JE-721 · Internal sales incoming rate

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

For each internal stock purchase, first copy the numeric sales incoming rate of a linked original purchase row on returns without multiplying it. Otherwise prefer a referenced Packed Item incoming rate, then the linked Sales Invoice Item incoming rate for an internal supplier. Without either, look up source warehouse valuation for negative stock quantity, posting or transaction date, posting or current time, bundle, company, voucher and row with the zero valuation choice and missing-rate errors suppressed. Multiply these alternatives by conversion factor or unity with no explicit rounding.

**Conditions**

- The invoice updates stock and is an internal transfer.
- Return originals precede packed, sales and warehouse rates.

**Formula**

Except for the linked return override, sales incoming rate = selected unit rate × (conversion factor or one).

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L342–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L342-L342) `AccountsController.validate`; [buying_controller.py L226–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L226-L240) `BuyingController.get_component_incoming_rates`; [buying_controller.py L1210–1231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1210-L1231) `BuyingController.set_incoming_rate`; [buying_controller.py L1255–1305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1255-L1305) `BuyingController.set_sales_incoming_rate_for_internal_transfer`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_with_rejected_qty`

---

<a id="e-acc-pinv-je-722"></a>

### E-ACC-PINV-JE-722 · Source posting chronology

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For same-company transfers on a stock-updating nonreturn with a Sales Invoice reference, read `posting_datetime` from one uncancelled Stock Ledger Entry whose voucher is that Sales Invoice, without explicit ordering. Compare the invoice posting date and time to it. An earlier invoice posting time is refused; equal times, or no such ledger entry, pass.

**Conditions**

- Internal stock transfer has a linked sale and is not a return.

**Refused when**

- An earlier receipt is refused with the source and both posting times.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L158–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L158-L158) `StockController.validate`; [stock_controller.py L2187–2196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2187-L2196) `StockController.validate_internal_transfer`; [stock_controller.py L2237–2268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2237-L2268) `StockController.validate_internal_transfer_posting_datetime`; [accounts_controller.py L1839–1843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1843) `AccountsController.is_stock_receipt`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_cannot_be_posted_before_sales_invoice`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-acc-pinv-je-723"></a>

### E-ACC-PINV-JE-723 · Quantities against internal sales

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For submitted internal nonreturns group the submitted linked Sales Invoice quantities by child name and item code. The sales query omits returned quantity, so deduct zero. With any keys, combine current rows and all children of other submitted purchase invoices for that sales reference plus their submitted returns. Use the sales row link or recover it through the original purchase row, preferring a packed reference when available. For each sales key compare numeric summed receipt quantity, missing as zero, to the allowed transfer, rounding both at purchase item quantity precision. Ignore unmatched receipt keys.

**Conditions**

- Only submitted internal nonreturns are checked.
- No source quantities means no limit.

**Settings**

- Stock Settings `over_delivery_receipt_allowance` is a nonnegative percentage. A falsy value adds nothing.

**Refused when**

- An excess identifies item, maximum and sale and stops validation.

**Formula**

Maximum = round(sent + round(sent × allowance / 100, quantity precision), quantity precision).

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L158–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L158-L158) `StockController.validate`; [stock_controller.py L2187–2196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2187-L2196) `StockController.validate_internal_transfer`; [stock_controller.py L2270–2356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2270-L2356) `StockController`; [stock_controller.py L2373–2397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2373-L2397) `StockController.get_item_wise_inter_received_qty`; [sales_invoice.py L3535–3556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3535-L3556) `get_inter_company_items`; [stock_settings.json L125–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L125-L131) `<module>`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_with_rejected_qty`

---

<a id="e-acc-pinv-je-724"></a>

### E-ACC-PINV-JE-724 · Quality inspection linkage

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For nonreturn stock updates, check every selected inspection before applying any inspection exemption. Skip missing records. An existing inspection must reference this Purchase Invoice by type and name and must carry the same item code.

**Conditions**

- Stock is updated and this is not a return.
- An inspection record exists.

**Refused when**

- Incorrect inspection reference blocks the row.
- An inspection for another item blocks the row.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L148–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L148-L150) `StockController.validate`; [stock_controller.py L2070–2092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2070-L2092) `StockController.validate_inspection`; [quality_inspection.py L741–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L741-L766) `validate_qi_reference`

---

<a id="e-acc-pinv-je-725"></a>

### E-ACC-PINV-JE-725 · Purchase inspection gates

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

On stock-updating nonreturns require inspection for items flagged for inspection before purchase unless deferred inspection is enabled. A missing link warns outside submission. On submission check first that the inspection is submitted, then that its status is Accepted. Each failure warns if its own action differs from Stop.

**Conditions**

- Stock is updated, this is not a return, the item requires inspection and deferral is off.
- Submission enforces the hard gates.

**Settings**

- Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery` defaults off.
- Both `action_if_quality_inspection_is_not_submitted` and `action_if_quality_inspection_is_rejected` default to Stop.

**Refused when**

- A missing required inspection blocks submission.
- Stop blocks submission for an unsubmitted inspection.
- Stop blocks submission for any status other than Accepted.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L148–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L148-L150) `StockController.validate`; [stock_controller.py L91–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L91-L99) `is_inspection_exempt_secondary_row`; [stock_controller.py L2093–2160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2093-L2160) `StockController.validate_inspection`; [stock_settings.json L133–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L133-L138) `<module>`; [stock_settings.json L270–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L270-L275) `<module>`; [stock_settings.json L486–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L486-L490) `<module>`

---

<a id="e-acc-pinv-je-726"></a>

### E-ACC-PINV-JE-726 · Bundle ownership and destination

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Cache both main and rejected bundle details by name during validation. Check company for every found record. Only a found main outward bundle outside internal transfer must match the item warehouse or its source fallback. For such serialized bundles recheck serial status if a previous item at the same index exists and had a different bundle.

**Conditions**

- A bundle exists.
- Warehouse and status checks apply only to external outward main bundles.

**Refused when**

- A different bundle company blocks the row.
- A different outward warehouse blocks the row.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L165–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L165-L215) `StockController.validate_warehouse_of_sabb`; [stock_controller.py L151–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L151-L152) `StockController.validate`

---

<a id="e-acc-pinv-je-727"></a>

### E-ACC-PINV-JE-727 · Serial and batch eligibility

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

When both legacy fields are populated, read serial records by parsed names and compare batches for records with a warehouse. Separately check batch usability only for nonconsolidated stock updates with posting date, positive numeric quantity and status before cancellation. Check the named batch directly and, except on returns, join main outward bundles through entries to batches, using the last row index per bundle. Equality with expiry passes.

**Conditions**

- Batch consistency requires serials and batch.
- Usability requires positive quantity and a dated live stock update outside consolidation.
- Outward bundle scans exclude returns.

**Refused when**

- A warehoused serial belonging to another batch blocks the row.
- A disabled batch blocks the row.
- Expiry before posting blocks the row.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L151–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L151-L151) `StockController.validate`; [stock_controller.py L405–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L405-L492) `StockController.validate_serialized_batch`; [stock_controller.py L3752–3777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3752-L3777) `get_unusable_outward_bundle_batches`

**Tests cited** `TestPurchaseInvoice.test_batch_expiry_for_purchase_invoice`

---

<a id="e-acc-pinv-je-728"></a>

### E-ACC-PINV-JE-728 · Source stock remaining in transit

`calculation` · trigger `called-by:update_stock_ledger` · applies to Purchase Invoice · confidence high

For a capped return sum active source warehouse movements restricted to original receipt detail outflows and inflows on other receipt items referencing it outside this parent. Negate the stock-precision sum. For a capped receipt take the earliest active delivery inflow there. Collect other receipt details for that delivery outside this parent, then submitted receipt rows among them or returning them. Skip the cap without an inflow or if the rounded sum of current and collected unrounded converted accepted plus rejected quantities exceeds it. Otherwise add all active source movements of collected details to the inflow and round at stock precision. Only a positive remainder limits movement.

**Conditions**

- [E-ACC-PINV-JE-358](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-358) selects a fresh capped movement.
- An empty other-receipt set contributes zero.

**Formula**

With positive remainder use the greater of return quantity and negative remainder, or the lesser of receipt quantity and remainder.

**Evidence** [purchase_invoice.py L1007–1010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1007-L1010) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2120–2121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2120-L2121) `PurchaseInvoice.on_cancel`; [buying_controller.py L1451–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1451-L1467) `BuyingController.get_source_warehouse_qty`; [buying_controller.py L1469–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1469-L1569) `BuyingController.get_qty_left_to_return`

---

<a id="e-acc-pinv-je-729"></a>

### E-ACC-PINV-JE-729 · Landed charge groups

`calculation` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

Only with a truthy landed cost on some invoice item, read all submitted Landed Cost Purchase Receipt links for this invoice by receipt document. In each parent total the selected distribution basis over all voucher items, using applicable charges for manual distribution. For matching invoice items accumulate each tax separately by item code, purchase receipt item, expense, center, project and accounting dimensions, preferring charge values over voucher item values then null. For positive basis total prorate each charge amount and base amount independently. Otherwise add item applicable charges as base and divide them by charge exchange rate or unity for account value. No explicit rounding occurs.

**Conditions**

- Some item has landed cost and submitted links exist.
- Only items referencing this invoice contribute, while all items determine the divisor.

**Edge cases**

- When the voucher basis total is not positive, the item's applicable charges are added once for every charge row, so several charge rows repeat them.

**Formula**

Positive total allocation in each currency = charge × item basis / total basis.

**Evidence** [purchase_invoice.py L1195–1200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1195-L1200) `PurchaseInvoice.make_item_gl_entries`; [stock_controller.py L1627–1704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1627-L1704) `StockController.has_landed_cost_amount`; [landed_cost_voucher.py L759–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L759-L770) `get_lcv_dimension_fields`

**Tests cited** `TestPurchaseInvoice.test_provisional_accounting_entry`, `TestPurchaseInvoice.test_adjust_incoming_rate`, `TestPurchaseInvoice.test_landed_cost_on_an_internal_transfer_invoice`

---

<a id="e-acc-pinv-je-730"></a>

### E-ACC-PINV-JE-730 · Payment balance for a manually refreshed invoice

`calculation` · trigger `called-by:update_supplier_outstanding` · applies to Purchase Invoice · confidence high

For a named invoice and supplier, restrict linked payment ledger rows to this party type and name and the supplied account when present. Independently sum base and account amounts for entries on this invoice and entries against it, grouping each by voucher type, number, party type and party. Left join the second sums to the first on these keys and account. The second sum gives outstanding. No date, sign, ordering or limit filter applies here.

**Conditions**

- The paid or write-off path requests manual outstanding calculation under [E-ACC-PINV-JE-234](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-234).

**Formula**

Paid = voucher sum − against-voucher sum in each currency.

**Evidence** [purchase_invoice.py L1091–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1091-L1101) `PurchaseInvoice.update_supplier_outstanding`; [utils.py L2332–2365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2332-L2365) `update_voucher_outstanding`; [utils.py L2499–2519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2499-L2519) `QueryPaymentLedger.query_for_outstanding`; [utils.py L2577–2660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2577-L2660) `QueryPaymentLedger.query_for_outstanding`; [utils.py L2661–2721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2661-L2721) `QueryPaymentLedger.query_for_outstanding`

**Tests cited** `TestPurchaseInvoice.test_auto_allocated_advance_leaves_room_for_write_off`

---

<a id="e-acc-pinv-je-731"></a>

### E-ACC-PINV-JE-731 · Purchase ledger row defaults

`defaulting` · trigger `called-by:get_gl_entries` · applies to Purchase Invoice · confidence high

Use supplied or invoice posting date to select a company fiscal year. Start with voucher identity, header project and remarks, opening default No, no party and zero base and account movements. Take the first subtype hook result if truthy, otherwise Debit Note for a return or the invoice type. Run regional and application extensions, take each accounting dimension from a populated item value or the header, skip lists and dictionaries, then apply explicit row values last. Fill absent against-voucher type and number independently from the header. The shared constructor skips automatic transaction amounts for invoices.

**Conditions**

- Build a general ledger row for a Purchase Invoice.

**Refused when**

- Multiple fiscal years require assigning the company to a fiscal year.

**Evidence** [purchase_invoice.py L1326–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1326-L1343) `PurchaseInvoice.make_item_gl_entries`; [accounts_controller.py L1688–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1688-L1766) `AccountsController.get_gl_dict`; [accounts_controller.py L1768–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1768-L1820) `AccountsController.get_gl_dict`; [accounts_controller.py L5561–5569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5561-L5569) `<module>`

---

<a id="e-acc-pinv-je-732"></a>

### E-ACC-PINV-JE-732 · Account movement defaults

`calculation` · trigger `called-by:get_gl_entries` · applies to Purchase Invoice · confidence high

For a named account use supplied currency or resolve from account with company fallback. Use the supplied transaction exchange rate or invoice conversion rate. Retain any nonzero account movement. On either side with nonzero base and numerically zero account amount copy local base directly or divide foreign base by rate and round to two places under [E-ACC-PINV-JE-655](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-655).

**Conditions**

- An invoice row has a ledger account.
- Conversion fills only missing or zero account amounts on nonzero base sides.

**Refused when**

- A foreign currency without a conversion rate is refused even when account movements were supplied.

**Formula**

Foreign account movement = round(base / rate, 2).

**Evidence** [purchase_invoice.py L1326–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1326-L1343) `PurchaseInvoice.make_item_gl_entries`; [accounts_controller.py L1744–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1744-L1766) `AccountsController.get_gl_dict`; [accounts_controller.py L4096–4117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4096-L4117) `set_balance_in_account_currency`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

---

<a id="e-acc-pinv-je-733"></a>

### E-ACC-PINV-JE-733 · Payment and advance cancellation

`posting` · trigger `on_cancel` · applies to Purchase Invoice, Journal Entry · confidence high

For receivables reverse debit less credit and for payables reverse credit less debit in base and account currencies. Default missing target type and number separately to the current voucher. With advance number first create an advance movement for the reversed account amount referencing that advance, with Submit event for a self target and Adjustment otherwise. Also pass base and transaction rate for Employee Advance. Submit both applicable records ignoring permissions with the supplied advance and outstanding options.

**Conditions**

- A full reversal uses a company receivable or payable account.
- Advance movements require an advance reference.

**Steps**

1. In mutable mode delink originals by company, account type and account, party type and party, voucher and target identities without detail restriction. For advances match voucher, advance and event, changing original events to Cancel. Mark new reversals delinked.
2. In immutable mode keep the new movements linked and assign the supplied reversal date or today.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Reverse prior credit | Reverse prior debit | Opposite signed base and account movements, including referenced advances. | Cancellation preserves original links only under immutable accounting. |

**Evidence** [purchase_invoice.py L1063–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1063-L1065) `PurchaseInvoice.make_gl_entries`; [journal_entry.py L1265–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1265-L1272) `JournalEntry.make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [general_ledger.py L755–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L755-L767) `make_reverse_gl_entries`; [utils.py L2163–2256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2163-L2256) `get_payment_ledger_entries`; [utils.py L2260–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2260-L2316) `<module>`; [utils.py L2424–2468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2424-L2468) `delink_original_entry`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_cancellation_post_account_freezing_date`, `TestJournalEntry.test_multi_currency`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pinv-je-734"></a>

### E-ACC-PINV-JE-734 · Browser precision and tie breaking

`calculation` · trigger `client` · applies to Purchase Invoice · confidence high

Missing or empty values and unparseable strings become zero. Normalize grouping and decimal separators before numeric parsing. Without decimal precision leave the value unrounded. Form precision prefers field metadata, then configured currency decimals or currency format for money, otherwise float precision or three. For rounding prefer the passed method then system default then legacy banker rounding. Scale by ten to the requested places, restore sign and undo the scale.

**Conditions**

- Browser amount conversion requests a numeric value.
- Rounding requires decimal precision.

**Steps**

1. Legacy rounding takes the scaled magnitude to eight decimals. At zero precision exact halves go to even, otherwise round nearest with halves away from zero.
2. Modern banker rounding sends halves to even, treating distances below tolerance as ties when tolerance is below half. Otherwise only an exact half counts.
3. Commercial rounding adds tolerance to the magnitude unless it reaches a quarter, then rounds nearest with halves away from zero. Both modern methods return zero directly for zero.

**Refused when**

- An unknown rounding method raises an error.

**Formula**

Tolerance = two raised to the power of the base-two logarithm of scaled magnitude minus fifty-two.

**Evidence** [purchase_invoice.js L135–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L135-L135) `<module>`; [purchase_invoice.js L446–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L446-L460) `<module>`; [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `<module>`; [number_format.js L8–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L46) `<module>`; [number_format.js L208–281](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L208-L281) `<module>`; [meta.js L368–390](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/meta.js#L368-L390) `<module>`

---

<a id="e-acc-pinv-je-735"></a>

### E-ACC-PINV-JE-735 · Browser outstanding after payment edits

`calculation` · trigger `client` · applies to Purchase Invoice · confidence high

Leave outstanding unchanged on returns, after draft or when company equals represented company. Otherwise round grand total, advance and write-off in their fields. Use transaction values when party account and invoice currencies agree and base values otherwise. Choose a truthy rounded total before grand total and round the chosen base value before subtraction. Subtract advance and corresponding write-off, round at the respective grand total precision, round paid amount and refresh its base equivalent. Clear both change amounts and deduct payment in the chosen currency, rounding at outstanding precision.

**Conditions**

- The invoice is a nonreturn draft outside the represented company.
- Currency equality selects transaction values.

**Formula**

Outstanding = round(rounded amount due − paid, outstanding precision).

**Evidence** [purchase_invoice.js L429–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L429-L461) `<module>`; [taxes_and_totals.js L1171–1217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1171-L1217) `<module>`; [taxes_and_totals.js L1232–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1232-L1244) `<module>`; [taxes_and_totals.js L1380–1406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1380-L1406) `<module>`; [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `<module>`

---

<a id="e-acc-pinv-je-736"></a>

### E-ACC-PINV-JE-736 · Browser allocation and automatic write-off

`calculation` · trigger `client` · applies to Purchase Invoice · confidence high

On an allocation edit round each advance at its allocated precision and their sum at total advance precision. With automatic write-off clear the transaction write-off before recalculating outstanding under [E-ACC-PINV-JE-735](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-735). Only if automatic write-off is enabled then copy outstanding at write-off precision, convert to base at base write-off precision and repeat outstanding calculation. The initial reset does not explicitly clear base write-off.

**Conditions**

- An advance allocation changes.
- Automatic write-off controls reset and second calculation.

**Formula**

Base write-off = round(rounded write-off × conversion rate, base write-off precision).

**Evidence** [purchase_invoice.js L458–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L458-L461) `<module>`; [taxes_and_totals.js L1155–1169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1155-L1169) `<module>`; [taxes_and_totals.js L1408–1421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1408-L1421) `<module>`

---

<a id="e-acc-pinv-je-737"></a>

### E-ACC-PINV-JE-737 · Buying terms validation and rendering

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Before defaulting validate any selected buying template. On the terms event, if a new invoice has neither template nor terms, choose the readable enabled buying default of its company. For a readable selection clear old text if the template changed but the text stayed equal to its saved value. Render only missing text from a populated permitted buying template in the restricted environment of its last editor using invoice data. Draft display alerts on rendering or permission failure.

**Conditions**

- A blank template skips initial validation.
- Default insertion requires no prior terms or selection.
- Rendering requires a readable selection and missing terms.

**Refused when**

- Disabled terms are refused.
- A template outside buying is refused.
- Rendering rejects prohibited double-underscore attribute access.
- Template or argument errors block normal rendering.
- Template access is required to render.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [terms_and_conditions.py L187–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L187-L224) `validate_terms_and_conditions`; [terms_and_conditions.py L227–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L227-L233) `clear_stale_terms`; [terms_and_conditions.py L255–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L255-L263) `get_terms_module`; [terms_and_conditions.py L45–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L45-L71) `get_terms_and_conditions`; [accounts_controller.py L915–951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L915-L951) `AccountsController.set_missing_terms`

**Tests cited** `TestPurchaseInvoice.test_terms_added_after_save`

---

<a id="e-acc-pinv-je-738"></a>

### E-ACC-PINV-JE-738 · Purchase eligibility and duplicate keys

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For coded rows query matching Item names with purchase eligibility off, using subcontract eligibility instead for the old flow. Skip the query when every code is blank. Check duplicates directly without stock update and after stock-item validation with it. Compare coded rows by item plus receipt, order, material request and supplier quotation references. A difference in detail identifier alone does not distinguish them.

**Conditions**

- Item eligibility applies to coded rows.
- Duplicate refusal requires repeated keys and the multiple item option off.

**Settings**

- Buying Settings `allow_multiple_items` defaults off.

**Refused when**

- Report every matching ineligible item and the required item setting.
- A repeated key is refused when multiple items are disallowed.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L62–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L62-L89) `BuyingController.validate`; [buying_controller.py L2134–2142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2134-L2142) `BuyingController.validate_items`; [buying_controller.py L2157–2195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2157-L2195) `validate_item_type`; [utils.py L54–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L54-L80) `validate_for_items`; [buying_settings.json L97–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L97-L102) `<module>`

---

<a id="e-acc-pinv-je-739"></a>

### E-ACC-PINV-JE-739 · Accepted quantity in stock units

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

Overwrite stock quantity with numeric accepted quantity times numeric conversion factor. Missing operands convert to zero but a coded row requires a truthy factor. Round the product at stock quantity precision only if editing stock units is allowed or the stock unit requires whole numbers. The invoice does not set a separate received stock quantity here.

**Conditions**

- The row has a stock quantity field.
- Rounding depends on editable stock units or a whole-number stock unit.

**Settings**

- Stock Settings `allow_to_edit_stock_uom_qty_for_purchase` defaults off.

**Refused when**

- A coded row without conversion factor requires one.

**Formula**

Unrounded stock quantity = numeric quantity × numeric factor.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L66–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L66-L69) `BuyingController.validate`; [buying_controller.py L1337–1366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1337-L1366) `BuyingController.set_qty_as_per_stock_uom`; [stock_settings.json L390–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L390-L394) `<module>`

**Tests cited** `TestPurchaseInvoice.test_stock_updating_invoice_values_the_stock_qty_the_ledger_posts`

---

<a id="e-acc-pinv-je-740"></a>

### E-ACC-PINV-JE-740 · Receipt arithmetic during buying validation

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Only for stock updates, fill a numerically zero received quantity from accepted plus rejected when either is nonzero. Round at received precision. On nonreturns prohibit negative values in all three fields. For both directions compare the sum and received amount rounded independently at received precision. Later receipt normalization is separate under [E-ACC-PINV-JE-197](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-197).

**Conditions**

- Stock update is active.
- The sign test excludes returns.

**Refused when**

- A negative received, accepted or rejected value identifies the field and item.
- An unequal rounded receipt total blocks the row.

**Formula**

round(received) = round(accepted + rejected) at received precision.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L66–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L66-L89) `BuyingController.validate`; [buying_controller.py L1372–1406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1372-L1406) `BuyingController.set_received_qty`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_with_rejected_qty`

---

<a id="e-acc-pinv-je-741"></a>

### E-ACC-PINV-JE-741 · Rejected stock destination

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

On a stock-updating return clear an existing rejected warehouse for zero numeric rejects. For all stock updates default a missing destination for nonzero rejects from the header. Compare any remaining rejected warehouse with the accepted one even on a nonreturn row with zero rejects.

**Conditions**

- The invoice updates stock.
- Only returns lose an unused rejected warehouse.

**Refused when**

- Nonzero rejects without a row or header warehouse block validation.
- An identical rejected and accepted warehouse blocks the row.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L83–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L86) `BuyingController.validate`; [buying_controller.py L1367–1370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1367-L1370) `BuyingController.validate_purchase_return`; [subcontracting_controller.py L538–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L538-L553) `SubcontractingController.validate_rejected_warehouse`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_with_rejected_qty`

---

<a id="e-acc-pinv-je-742"></a>

### E-ACC-PINV-JE-742 · Warehouse checks and address refresh

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For distinct populated warehouse, target and source values across items and packed items, reject disabled, other-company and group warehouses in that order. A warehouse without company passes the company check. Check each remaining populated item source against destination and subcontract status. Render populated supplier, shipping, dispatch and billing addresses into their display fields without a permission check, leaving blank inputs alone.

**Conditions**

- Validate populated warehouse fields.
- Render only named addresses.

**Refused when**

- A disabled warehouse is unusable.
- A populated different company prevents use.
- A group requires a leaf warehouse.
- Source cannot equal accepted destination.
- Subcontracted invoices cannot specify a row source warehouse.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L71–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L71-L73) `BuyingController.validate`; [buying_controller.py L778–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L778-L808) `BuyingController.validate_from_warehouse`; [stock_controller.py L2010–2028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2010-L2028) `StockController.validate_warehouse`; [utils.py L644–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L675) `validate_warehouse_company`

---

<a id="e-acc-pinv-je-743"></a>

### E-ACC-PINV-JE-743 · Stock receipt item checks

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

On a stock update look up the bin by item and warehouse. Where the metadata includes the fields, set numeric projected quantity or zero and zero ordered quantity, preserving received quantity. Fetch the first item by name. Require a warehouse for a stock item with quantity unless supplier delivered at this stage. Check end of life against today, ignoring a blank or all-zero date, then disabled status. Run [E-ACC-PINV-JE-738](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-738) duplicate screening last.

**Conditions**

- The invoice updates stock.
- The warehouse check at this stage requires a stock item, quantity and no supplier delivery.

**Refused when**

- A missing item blocks the row.
- A missing required stock warehouse blocks the row.
- An item at or beyond end of life is refused.
- A disabled item is refused.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L83–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L88) `BuyingController.validate`; [utils.py L54–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L54-L62) `validate_for_items`; [utils.py L82–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L82-L124) `set_stock_levels`; [item.py L1559–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1559-L1569) `validate_end_of_life`

---

<a id="e-acc-pinv-je-744"></a>

### E-ACC-PINV-JE-744 · Net putaway limit

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For stock updates first seek any enabled putaway rule, limited to one. If present net movements per item and nonblank warehouse. Add separately rounded stock-unit accepted and rejected quantities to destinations and subtract the source quantity including applicable rejects under [E-ACC-PINV-JE-358](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-358) before transit capping. Keep only positive nets at capacity precision. Select all enabled rules for the resulting items and warehouses and check only exact pairs. Compare each rounded net with rounded available space using today and the current time, irrespective of the invoice date.

**Conditions**

- Stock is updated and there is an enabled rule.
- Only net receipts with matching enabled rules consume capacity.

**Refused when**

- Stock lookup requires Item read access.
- Excess requires a lower quantity or changed putaway rule.

**Edge cases**

- Select one balance ordered by posting timestamp then creation descending. Missing stock counts as zero.

**Formula**

Available space = round(maximum of zero and capacity less quantity after latest active item and warehouse movement through now, capacity precision).

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L83–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L89) `BuyingController.validate`; [buying_controller.py L1663–1677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1663-L1677) `BuyingController.get_stock_movements`; [buying_controller.py L1571–1579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1571-L1579) `BuyingController.get_received_stock_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [stock_controller.py L2399–2402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2399-L2402) `StockController.validate_putaway_capacity`; [putaway_rule.py L533–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L533-L579) `validate_putaway_capacity`; [putaway_rule.py L122–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L122-L130) `_get_available_putaway_capacity`; [utils.py L149–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L149-L165) `_get_stock_balance`; [utils.py L180–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L180-L180) `_get_stock_balance`; [utils.py L207–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L207-L208) `_get_stock_balance`; [stock_ledger.py L2829–2877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2877) `get_previous_sle`; [stock_ledger.py L2897–2938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2938) `get_stock_ledger_entries`

---

<a id="e-acc-pinv-je-745"></a>

### E-ACC-PINV-JE-745 · Legacy subcontract checks

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

During stock update require a supplier warehouse only for a subcontracted invoice using the old flow. The bill check compares each row object to a cached list of matching subcontracted item names, so a normal document row does not match the strings. The reserve warehouse test belongs only to orders. Outside the combined subcontract and legacy condition clear every populated row bill of materials. The legacy flag independently calls supplied-material generation.

**Conditions**

- Only stock updates reach this check.
- The warehouse and bill gates require subcontracting and the old flow.

**Refused when**

- A missing supplier warehouse blocks a legacy subcontract invoice.
- If the row itself passes the name-list membership test, a missing bill blocks that item.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L83–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L95) `BuyingController.validate`; [buying_controller.py L1307–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1307-L1336) `BuyingController.validate_for_subcontracting`; [subcontracting_controller.py L1949–1959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1949-L1959) `SubcontractingController.sub_contracted_items`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pinv-je-746"></a>

### E-ACC-PINV-JE-746 · Valuation tax eligibility

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

If no item master is stock and no row indicates a fixed asset, convert valuation-only and combined taxes to Total and notify when changed. Then test only remaining valuation-only deductions. Permit heads found among distinct nondraft purchase tax deductions with Valuation category on source orders, receipts, invoices, quotations, amended or returned originals or the document named by Auto Repeat. Drop empty source names and allow no exceptions with no sources. Cancelled source tax rows qualify.

**Conditions**

- Category normalization requires no stock or fixed assets.
- Only a remaining valuation-only deduction requires prior evidence.

**Refused when**

- Refuse a deduction with valuation-only category unless its account has matching source evidence.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L69-L70) `BuyingController.validate`; [buying_controller.py L636–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L636-L683) `BuyingController.validate_stock_or_nonstock_items`; [buying_controller.py L772–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L772-L776) `BuyingController.get_asset_items`; [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `AccountsController.get_stock_items`; [accounts_controller.py L4075–4094](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4075-L4094) `is_deduct_with_valuation`

---

<a id="e-acc-pinv-je-747"></a>

### E-ACC-PINV-JE-747 · Return share of actual valuation charges

`calculation` · trigger `called-by:set_missing_values` · applies to Purchase Invoice · confidence high

While filling stock invoice defaults require a linked return, Actual valuation or combined charges, and original invoice detail links on every item. Match each tax to the next unused original charge of that kind by account and description. Spread its original base tax amount under [E-ACC-PINV-JE-262](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-262) across coded items or just stock and asset items when full allocation is enabled. Aggregate negated, separately rounded accepted and rejected stock quantities by original detail, counting a rejected-warehouse-only return as rejected. For an original with accepted units include rejects in both numerator and denominator only if billed, otherwise for a fully rejected original use just rejects. Skip zero denominators, leave unmatched charges intact and write the negative rounded quotient in invoice currency.

**Conditions**

- Missing values are being set on a stock-updating linked return.
- All rows trace to original details and charges match.

**Formula**

Return tax = −round(sum(original row share × returned units / original carrying units) / conversion rate, tax amount precision).

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [buying_controller.py L569–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L569-L605) `BuyingController.set_missing_values`; [buying_controller.py L1026–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1026-L1032) `BuyingController.get_valued_stock_qty`; [buying_controller.py L1121–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1121-L1155) `BuyingController._spread_charge_over_items`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [return_charges.py L12–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/services/return_charges.py#L12-L88) `ReturnChargesService.__init__`; [sales_and_purchase_return.py L1366–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1366-L1375) `get_return_against_item_fields`; [buying_settings.py L103–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L103-L116) `bills_rejected_quantity`

**Tests cited** `TestPurchaseInvoice.test_debit_note_reverses_only_the_valuation_charge_it_carried`

---

<a id="e-acc-pinv-je-748"></a>

### E-ACC-PINV-JE-748 · Previous-row charge basis

`defaulting` · trigger `validate` · applies to Purchase Invoice · confidence high

Set the item-wise allocation flag to zero for charges other than previous row amount or total. For those two default to one. Only for linked returns read the original purchase taxes by parent type, name and these charge types without status filter or explicit ordering. Use the integer value from the last match by charge type and account, preserving an original zero.

**Conditions**

- All invoice taxes are processed.
- Original overrides require a linked return and matching charge.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L97–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L97-L100) `BuyingController.validate`; [buying_controller.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L49-L49) `<module>`; [buying_controller.py L991–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L991-L1015) `BuyingController.set_allocate_by_item_wise_tax`

---

<a id="e-acc-pinv-je-749"></a>

### E-ACC-PINV-JE-749 · Valuation charge allocation

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

Use only valuation and combined categories. Negate discounted base for deductions. Pool On Net Total amounts, keeping each head and sign. Spread each full-stock Actual charge across coded stock and fixed asset items only and other non-item-wise charges individually over all coded items under [E-ACC-PINV-JE-262](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-262). Instead for quantity charges and flagged previous-row charges with nonzero numeric discounted base use signed item amounts. Match by tax index on an available calculation breakdown or by saved tax name and child link otherwise, taking the last amount per item index for each tax.

**Conditions**

- Only valuation and combined tax rows contribute.
- Full-stock restriction requires an Actual charge with the flag.
- Previous-row breakdown requires the allocation flag and nonzero base.

**Formula**

Item charge = sum of individually allocated shares and signed item-wise amounts.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L97–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L97-L100) `BuyingController.validate`; [buying_controller.py L902–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L924) `BuyingController.update_valuation_rate`; [buying_controller.py L1034–1059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1034-L1059) `BuyingController.get_tax_details`; [buying_controller.py L1078–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1078-L1155) `BuyingController.distribute_actual_tax_amount`; [buying_controller.py L2244–2255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2244-L2255) `is_valued_by_item_wise_tax`; [buying_controller.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L49-L49) `<module>`

---

<a id="e-acc-pinv-je-750"></a>

### E-ACC-PINV-JE-750 · Net total valuation tax residual

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

For coded rows with accepted or rejected quantity, compute each On Net Total contribution from the parsed item tax map, skipping inapplicable rates and treating absent rates as zero. Use base net amount unless sales incoming rate is populated, then use accepted quantity times that rate. Subtract each signed result from the pool before testing stock or asset eligibility. The iteration position matching maximum row index takes the remaining pool. Only stock and asset items receive item tax rounded at their field precision including [E-ACC-PINV-JE-749](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-749) shares. Other rows get zero valuation rate.

**Conditions**

- A code and either quantity are needed to consume the pool.
- Only stock or fixed asset items receive the tax write.

**Formula**

Head contribution = signed basis × numeric head rate / 100.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L97–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L97-L100) `BuyingController.validate`; [buying_controller.py L902–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L945) `BuyingController.update_valuation_rate`; [buying_controller.py L987–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L987-L989) `BuyingController.update_valuation_rate`; [buying_controller.py L1061–1076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1061-L1076) `BuyingController.get_item_tax_amount`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`

---

<a id="e-acc-pinv-je-751"></a>

### E-ACC-PINV-JE-751 · Stock valuation rate

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

After item tax assignment round row floats except the factor and replace a numeric zero factor by unit lookup or one. Start with base net amount. For sales incoming rate substitute rounded accepted stock quantity times incoming rate divided by factor, using rejected quantity when accepted is zero on internal receipts. For zero basis with rejects and rejected valuation enabled use rejected quantity times base net rate. Divide by rounded accepted stock units plus separately rounded rejects only when billed. A zero divisor falls back first to rounded rejected units, then unrounded accepted units times factor. Apply the regional extension after all rows.

**Conditions**

- [E-ACC-PINV-JE-750](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-750) selects a coded stock or asset row with quantity.
- Billing rejects requires stock update, no internal transfer and both buying switches.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` defaults off and `bill_for_rejected_quantity_in_purchase_invoice` defaults on.

**Edge cases**

- There is no final explicit rate rounding or additional zero divisor guard.

**Formula**

Valuation rate = (basis + item tax + landed cost + legacy supplied cost or, in place of supplied cost, purchase invoice amount difference) / chosen stock quantity.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L97–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L97-L100) `BuyingController.validate`; [buying_controller.py L940–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L940-L989) `BuyingController.update_valuation_rate`; [buying_controller.py L1026–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1026-L1032) `BuyingController.get_valued_stock_qty`; [buying_controller.py L1408–1415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1408-L1415) `BuyingController.get_internal_transfer_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_controller.py L2276–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2276-L2278) `get_transit_amount`; [buying_controller.py L2198–2200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2198-L2200) `<module>`; [buying_settings.py L77–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L116) `is_rejected_material_valued`; [buying_settings.json L141–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L141-L145) `<module>`; [buying_settings.json L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L248-L254) `<module>`

**Tests cited** `TestPurchaseInvoice.test_stock_updating_invoice_values_the_stock_qty_the_ledger_posts`

---

<a id="e-acc-pinv-je-752"></a>

### E-ACC-PINV-JE-752 · Legacy supplied cost

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

In old-flow valuation sum only supplies referencing the current invoice item name. With rate refresh enabled and a stock raw material, request valuation at the supplier warehouse and invoice date and time with negative consumption, child identity and bundle, serial and batch data. Replace the rate only when positive. For every matching supply write consumed quantity times rate rounded at its amount precision. Store their sum on the invoice item before computing its rate.

**Conditions**

- Legacy flow is active and the item is being valued.
- Rate reset defaults on and requires a stock raw material.

**Formula**

Supplied cost = sum(round(consumption × rate, supplied amount precision)).

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L97–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L97-L100) `BuyingController.validate`; [buying_controller.py L970–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L970-L985) `BuyingController.update_valuation_rate`; [subcontracting_controller.py L1822–1850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1822-L1850) `SubcontractingController.get_supplied_items_cost`

---

<a id="e-acc-pinv-je-753"></a>

### E-ACC-PINV-JE-753 · Optional stock expense pair

`posting` · trigger `called-by:get_gl_entries` · applies to Purchase Invoice · confidence high

After stamping transaction currency on earlier rows, only for stock-updating invoices with expense booking enabled process stock codes. Resolve the purchase expense and contra pair from item, replacing the pair with group then brand defaults while expense is missing. Fill each remaining blank independently from company and validate both before testing amount. Debit purchase expense and credit its contra with item center and row context, omitting a zero net.

**Conditions**

- Stock update and expense booking are enabled.
- Only stock items require accounts.
- Skip zero after separately rounded subtraction.

**Settings**

- Accounts Settings `book_stock_expense_gl_entries` defaults off.

**Refused when**

- Missing purchase expense requires company or item configuration.
- Missing contra requires company or item configuration.

**Formula**

Signed base amount = round(valuation rate × stock quantity, base amount precision) − round(landed cost, same precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Purchase expense | Purchase expense contra | Signed stock valuation less landed cost in company currency. | Reverse with the invoice under E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1128–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1128-L1131) `PurchaseInvoice.get_gl_entries`; [buying_controller.py L810–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L810-L881) `BuyingController.get_validated_purchase_expense_details`; [buying_controller.py L2217–2241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2217-L2241) `get_purchase_expense_account`; [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `AccountsController.get_stock_items`; [accounts_settings.json L783–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L783-L787) `<module>`

---

<a id="e-acc-pinv-je-754"></a>

### E-ACC-PINV-JE-754 · Asset retention on debit notes

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For a linked return seek submitted assets by original purchase invoice. If updating stock and all fixed asset rows identify original details, restrict this first test to assets without invoice detail. Only for stock updates then group current absolute fixed asset quantities by populated original detail. Read original quantities by name, deduct summed absolute quantities of other submitted returns by detail and current return quantities. Compare remaining quantity with summed asset quantity of all draft and submitted assets for each detail, reporting the first current row for the detail.

**Conditions**

- The invoice is a return.
- The first test requires a return reference.
- The second requires stock update and referenced fixed assets.

**Refused when**

- A submitted asset matching the first test must be cancelled.
- Excess linked quantity requires deleting draft assets or cancelling submitted assets.

**Formula**

Retained quantity = original quantity − prior absolute returns − current absolute returns.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L74–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L74-L74) `BuyingController.validate`; [buying_controller.py L685–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L685-L770) `BuyingController.validate_asset_return`; [buying_controller.py L2203–2214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2203-L2214) `get_linked_asset_qty`

---

<a id="e-acc-pinv-je-755"></a>

### E-ACC-PINV-JE-755 · Create draft assets before submission checks

`state` · trigger `on_submit` · applies to Purchase Invoice · confidence high

Before withholding submission on nonreturn stock updates fetch asset creation flags, series and grouping by fixed item names. Report manual creation for items without automatic creation. With automatic creation require a series and create one asset for a grouped row or one per integer unit otherwise. Show links through five created assets per row and a count above five. If any manual creation is needed display all messages as alerts.

**Conditions**

- The invoice is a nonreturn stock update with fixed assets.
- Only automatic item settings create records.

**Refused when**

- An automatically created asset needs an item naming series.

**Evidence** [purchase_invoice.py L981–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L981-L985) `PurchaseInvoice.on_submit`; [buying_controller.py L1882–1890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1882-L1890) `BuyingController.on_submit`; [buying_controller.py L1931–2001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1931-L2001) `BuyingController.process_fixed_asset`; [buying_controller.py L2145–2154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2145-L2154) `get_asset_item_details`

---

<a id="e-acc-pinv-je-756"></a>

### E-ACC-PINV-JE-756 · Initialize a purchased asset

`state` · trigger `on_submit` · applies to Purchase Invoice · confidence high

Require location. Set the draft asset’s item, name, series, category, location, supplier, company, posting date as purchase date, invoice and detail links and disable depreciation. Use row quantity for grouped assets or one otherwise. Fill missing dimensions including cost center and project from item row, header then company default. Populate missing category and finance books from the category configuration, using its depreciation parameters, salvage percentage and start date or month end of availability or today. Default a missing company owner to invoice company for company-owned assets. Bypass validation and mandatory checks and insert directly.

**Conditions**

- Automatic creation under [E-ACC-PINV-JE-755](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-755) requires an asset instance.

**Refused when**

- Missing asset location blocks creation.

**Formula**

Purchase and net amounts = valuation rate × (conversion factor or unity) × asset quantity. Expected end value = net amount × salvage percentage / 100.

**Evidence** [purchase_invoice.py L981–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L981-L985) `PurchaseInvoice.on_submit`; [buying_controller.py L1942–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1942-L1961) `BuyingController.auto_make_assets`; [buying_controller.py L2003–2051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2003-L2051) `BuyingController.make_asset`; [asset.py L430–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L430-L445) `Asset.set_missing_values`; [asset.py L1462–1482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1462-L1482) `get_finance_books_from_category`

---

<a id="e-acc-pinv-je-757"></a>

### E-ACC-PINV-JE-757 · Cancel fixed asset links

`state` · trigger `on_cancel` · applies to Purchase Invoice · confidence high

For nonreturns after parent cancellation and last rate update, a stock-updating invoice force deletes the movement selected by reference name alone without explicit order. Regardless of stock update read assets by invoice and fixed item code without status restriction. With current automatic creation enabled force delete every movement referencing each asset through a movement item and the asset itself. Otherwise skip cancelled assets, block submitted ones and clear invoice and supplier on drafts. Save drafts bypassing validation, submitted-edit checks and mandatory checks.

**Conditions**

- Only nonreturns reach buying asset cleanup.
- Automatic creation is read at cancellation.

**Refused when**

- A manually managed submitted asset requires cancellation before invoice cancellation.

**Evidence** [purchase_invoice.py L2094–2101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2094-L2101) `PurchaseInvoice.on_cancel`; [buying_controller.py L1892–1905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1892-L1905) `BuyingController.on_cancel`; [buying_controller.py L2053–2100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2053-L2100) `BuyingController.update_fixed_asset`

---

<a id="e-acc-pinv-je-758"></a>

### E-ACC-PINV-JE-758 · Maintain the item last purchase rate

`state` · trigger `called-by:update_last_purchase_rate` · applies to Purchase Invoice · confidence high

On nonreturn submission after asset processing and on nonreturn cancellation before asset cleanup skip internal suppliers, disabled rate maintenance and free rows. Use the most recent qualifying other purchase under [E-ACC-PINV-JE-759](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-759) if cancelling or its date is strictly later than the invoice date. Otherwise on submission use current base net rate per stock unit. Cancellation without history writes zero. Update the Item without changing its modification timestamp.

**Conditions**

- The invoice is not a return or internal purchase.
- Last purchase updates are enabled and the item is not free.

**Settings**

- Buying Settings `disable_last_purchase_rate` defaults off.

**Refused when**

- A coded row needing current rate requires a nonzero conversion factor.

**Formula**

Current rate = numeric base net rate / numeric conversion factor without explicit rounding.

**Evidence** [purchase_invoice.py L981–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L981-L985) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2094–2101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2094-L2101) `PurchaseInvoice.on_cancel`; [buying_controller.py L1882–1905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1882-L1905) `BuyingController.on_submit`; [utils.py L15–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L15-L51) `update_last_purchase_rate`; [buying_settings.json L162–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L162-L166) `<module>`

**Tests cited** `TestPurchaseInvoice.test_last_purchase_rate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pinv-je-759"></a>

### E-ACC-PINV-JE-759 · Previous purchase rate candidates

`calculation` · trigger `called-by:update_last_purchase_rate` · applies to Purchase Invoice · confidence high

For each of Purchase Order, Purchase Receipt and Purchase Invoice join submitted external parents to nonfree matching item rows excluding this document name and excluding receipt and invoice returns. No company filter applies. Take one order by descending transaction date then name, one receipt and one invoice each by descending posting date, time and name. Compare winners by date alone, preferring order then receipt then invoice on ties. A missing history yields no candidate.

**Conditions**

- Last rate maintenance applies under [E-ACC-PINV-JE-758](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-758).

**Formula**

Historical rate = selected base net rate × (one / selected conversion factor).

**Evidence** [purchase_invoice.py L981–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L981-L985) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2094–2101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2094-L2101) `PurchaseInvoice.on_cancel`; [buying_controller.py L1882–1900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1882-L1900) `BuyingController.on_submit`; [utils.py L25–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L25-L42) `update_last_purchase_rate`; [item.py L1589–1666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1589-L1666) `get_last_purchase_details`

**Tests cited** `TestPurchaseInvoice.test_last_purchase_rate`

---

<a id="e-acc-pinv-je-760"></a>

### E-ACC-PINV-JE-760 · Purchase Invoice inbound email and upload-first entry

`integration` · trigger `document definition` · applies to Purchase Invoice · confidence high

The Purchase Invoice definition lets incoming email be appended to this document type (`email_append_to`), with `sender` as the field that holds the sender address. The timeline of an invoice is grouped under its `supplier`. The definition also switches on the upload-first workflow (`enable_upload_first_workflow`). The behaviour of email intake and of upload-first entry is implemented by the framework, not by these lines.

**Open questions**

- What the framework does for upload-first entry and inbound email is outside this package.

**Evidence** [purchase_invoice.json L10–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L10-L11) `<module>`; [purchase_invoice.json L1785–1793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1785-L1793) `<module>`; [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`

---

<a id="e-acc-pinv-je-761"></a>

### E-ACC-PINV-JE-761 · Journal Entry upload-first entry and bank transaction connection

`integration` · trigger `document definition` · applies to Journal Entry · confidence high

The Journal Entry definition switches on the upload-first workflow (`enable_upload_first_workflow`). It also declares a connection to Bank Transaction: rows of Bank Transaction Payments in the `payment_entries` table whose `payment_entry` field names the journal are shown as related Bank Transaction records.

**Open questions**

- How the framework renders upload-first entry is outside this package.

**Evidence** [journal_entry.json L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L11-L11) `<module>`; [journal_entry.json L675–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L675-L683) `<module>`; [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`

---

<a id="e-acc-pinv-je-762"></a>

### E-ACC-PINV-JE-762 · Journal Entry series shown only while unsaved

`defaulting` · trigger `client` · applies to Journal Entry · confidence high

On form refresh the Journal Entry form calls the shared series toggle. Because the document type is named by its naming series field, `naming_series` is displayed while the document is new (`__islocal`) and hidden once it has been saved.

**Evidence** [journal_entry.js L77–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L77-L77) `<module>`; [utils.js L113–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L113-L122) `<module>`

---

<a id="e-acc-pinv-je-763"></a>

### E-ACC-PINV-JE-763 · Exchange Rate Revaluation · rounding loss allowance field

`data-model` · trigger `metadata` · applies to Exchange Rate Revaluation · confidence high

The revaluation defines `rounding_loss_allowance` as an optional Float with default 0.05 and precision 9. Its accepted range is enforced by code rather than by the field definition.

**Evidence** [exchange_rate_revaluation.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L19-L19) `<module>`; [exchange_rate_revaluation.json L103–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.json#L103-L110) `<module>`

---

<a id="e-acc-pinv-je-764"></a>

### E-ACC-PINV-JE-764 · Journal Entry list search and title

`data-model` · trigger `metadata` · applies to Journal Entry · confidence high

Journal Entry lists search by `voucher_type`, `posting_date`, `due_date` and `cheque_no`, show the record in global search, take the displayed title from `title` and sort by `creation` descending.

**Evidence** [journal_entry.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L44-L44) `<module>`; [journal_entry.json L730–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L730-L735) `<module>`

---

<a id="e-acc-pinv-je-765"></a>

### E-ACC-PINV-JE-765 · Purchase Invoice list search and timeline

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

Purchase Invoice lists search by `posting_date`, `supplier`, `bill_no`, `base_grand_total` and `outstanding_amount`, show the record in global search, take the displayed title from `supplier_name` and sort by `creation` descending.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1786–1793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1786-L1793) `<module>`

---

<a id="e-acc-pinv-je-766"></a>

### E-ACC-PINV-JE-766 · Journal Entry Template list search

`data-model` · trigger `metadata` · applies to Journal Entry Template · confidence high

Journal Entry Template records are searched by `voucher_type` and `company` and titled by `template_title`.

**Evidence** [journal_entry_template.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.py#L10-L10) `<module>`; [journal_entry_template.json L132–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.json#L132-L136) `<module>`

---

<a id="e-acc-pinv-je-767"></a>

### E-ACC-PINV-JE-767 · Shareholder search by folio

`data-model` · trigger `metadata` · applies to Shareholder · confidence high

Shareholder records are searchable by `folio_no` and titled by `title`.

**Evidence** [shareholder.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L14-L14) `<module>`; [shareholder.json L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.json#L163-L167) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pinv-je-768"></a>

### E-ACC-PINV-JE-768 · Purchase Invoice item row display

`integration` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice module registers a row template for the `items` table through `form_grid_templates`. A row shows the item code, the item name when it differs and its column is visible, the warehouse, the quantity with its unit, the rate with any discount percentage negated, and the amount. Rate and amount are replaced by a hidden marker for a user who may not see those fields.

**Evidence** [purchase_invoice.py L83–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L83-L83) `<module>`; [item_grid.html L1–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/form_grid/item_grid.html#L1-L94) `<module>`

---

<a id="e-acc-pinv-je-769"></a>

### E-ACC-PINV-JE-769 · Shared cancellation work of a journal

`state` · trigger `on_cancel` · applies to Journal Entry · confidence high

Before its own unwinding, a cancelled journal runs the shared parent cancellation. It first removes the journal from Bank Transaction payment rows: every non-cancelled Bank Transaction reconciled with it loses those rows and is saved. It then cancels submitted, system-generated Exchange Gain Or Loss journals that have rows referencing this journal. When `unlink_payment_on_cancellation_of_invoice` is enabled in Accounts Settings, it also detaches this journal from other vouchers: journal rows that reference it lose their reference and advance voucher fields, Payment Entry references to it are set to zero allocation, General Ledger rows lose their against-voucher link, Payment Ledger rows point back to their own voucher, and Advance Payment Ledger rows for it are delinked. While detaching Payment Entry references, an allocation that had been moved from an order advance to this journal through a payment request is put back on the order reference (a new reference row is inserted when none exists). The payment request balances of the other removed allocations are restored, the Payment Entry totals are recomputed, and its advance ledger entries for the removed references are reversed.

**Conditions**

- The journal is being cancelled.
- Unlinking of references happens only with the Accounts Settings switch on.

**Settings**

- Accounts Settings `unlink_payment_on_cancellation_of_invoice`: when on, references to the cancelled journal are removed.

**Refused when**

- If recomputing or reversing a Payment Entry fails during unlinking, the whole cancellation is refused and the user is told to cancel that Payment Entry first.

**Evidence** [accounts_controller.py L2420–2431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2420-L2431) `AccountsController.on_cancel`; [bank_transaction.py L577–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L577-L592) `remove_from_bank_transaction`; [utils.py L878–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L878-L894) `cancel_exchange_gain_loss_journal`; [utils.py L927–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L927-L945) `get_linked_exchange_gain_loss_journal`; [utils.py L1061–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1061-L1064) `unlink_ref_doc_from_payment_entries`; [utils.py L1082–1097](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1082-L1097) `remove_ref_doc_link_from_jv`; [utils.py L1227–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1227-L1235) `remove_ref_doc_link_from_pe`; [utils.py L994–1040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L994-L1040) `update_accounting_ledgers_after_reference_removal`; [journal_entry.py L313–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L313-L313) `JournalEntry.on_cancel`; [utils.py L1137–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1137-L1170) `remove_ref_doc_link_from_pe`; [utils.py L1186–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1186-L1205) `remove_ref_doc_link_from_pe`; [utils.py L1221–1269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1221-L1269) `remove_ref_doc_link_from_pe`

---

<a id="e-acc-pinv-je-770"></a>

### E-ACC-PINV-JE-770 · Create both journals from a revaluation

`posting` · trigger `api:make_jv_entries` · applies to Exchange Rate Revaluation · confidence high

The caller must have write permission on Journal Entry. The method first builds the journal for the zero-balance rows and then the journal for the ordinary rows. Each builder may return nothing, in which case that journal is skipped. For every journal that was created a message links to it. The method returns the two names as `revaluation_jv` and `zero_balance_jv`, with an empty value for a skipped journal. The builders save drafts and do not submit them. The method itself checks neither that the revaluation is submitted nor that journals were already created for it, so repeated calls create further drafts. Only the form restricts the action: it offers it on a submitted revaluation whose journals are not yet posted.

**Conditions**

- The caller has write permission on Journal Entry.

**Refused when**

- A caller without write permission on Journal Entry is refused.

**Edge cases**

- A second call before the drafts are submitted creates duplicate drafts.

**Porting notes**

- The method is exposed to remote callers. A re-implementation must check the write permission on Journal Entry on the server.

**Evidence** [exchange_rate_revaluation.py L368–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L368-L384) `ExchangeRateRevaluation.make_jv_entries`; [exchange_rate_revaluation.py L496–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L496-L497) `ExchangeRateRevaluation.make_jv_for_zero_balance`; [exchange_rate_revaluation.py L594–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L594-L595) `ExchangeRateRevaluation.make_jv_for_revaluation`; [exchange_rate_revaluation.js L23–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.js#L23-L36) `<module>`

**Tests cited** `TestExchangeRateRevaluation.test_01_revaluation_of_forex_balance`, `TestExchangeRateRevaluation.test_02_accounts_only_with_base_currency_balance`, `TestExchangeRateRevaluation.test_03_accounts_only_with_account_currency_balance`

---

<a id="e-acc-pinv-je-771"></a>

### E-ACC-PINV-JE-771 · Draft reversals of revaluation journals

`posting` · trigger `api:make_reverse_journal` · applies to Exchange Rate Revaluation, Journal Entry · confidence high

The caller must have write permission on Journal Entry. The method collects the distinct journals that have submitted rows referencing this revaluation and whose `reversal_of` is empty. When there are none it does nothing. When any draft journal (`docstatus` 0) already names one of them in `reversal_of`, nothing is created and the existing drafts are listed. Otherwise each journal is reversed through the shared reversal mapper, given today as `posting_date`, saved as a draft and announced with a link. An original journal that already has a submitted reversal is still selected, because only the draft reversals are looked for here; the reversal mapper ([E-ACC-PINV-JE-173](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-173)) then refuses it and the request fails. The method does not check the document status of the revaluation.

**Conditions**

- The caller has write permission on Journal Entry.

**Refused when**

- A caller without write permission on Journal Entry is refused.
- When a draft reversal of any of the journals already exists, the request is refused and the drafts are linked.
- When one of the selected journals already has a submitted reversal, the reversal mapper refuses with a message naming the existing reverse journal.

**Porting notes**

- The search for existing draft reversals runs before the loop that saves the new drafts, so two concurrent requests can both pass it.

**Evidence** [journal_entry.py L1852–1867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1852-L1867) `map_reverse_journal_entry`; [exchange_rate_revaluation.py L597–639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L597-L639) `ExchangeRateRevaluation.make_reverse_journal`

**Tests cited** `TestExchangeRateRevaluation.test_05_revaluation_journal_reversal`

---

<a id="e-acc-pinv-je-772"></a>

### E-ACC-PINV-JE-772 · Invoices offered for discounting

`integration` · trigger `api:get_invoices` · applies to Invoice Discounting, Sales Invoice · confidence high

The search takes filters as a mapping or as text to be parsed. A `company` filter is required, the caller must have permission on that company and on Invoice Discounting, and the query applies record permissions. It returns submitted sales invoices of the company with `outstanding_amount` above zero that are not in any submitted Discounted Invoice row. Each result gives `sales_invoice`, `customer`, `posting_date`, `outstanding_amount` and `debit_to`. The optional filters `customer`, `from_date` and `to_date` (inclusive, on posting date), and `min_amount` and `max_amount` (inclusive, on `base_grand_total`) apply only when they have a non-empty, non-zero value. No ordering or row limit is stated.

**Conditions**

- Optional filters are applied only when truthy.

**Refused when**

- A request without a company is refused.
- A caller without permission on the company is refused.
- A caller without permission on Invoice Discounting is refused.

**Porting notes**

- The method is exposed to remote callers. The company permission, the Invoice Discounting permission and record permissions must be enforced on the server.

**Evidence** [invoice_discounting.py L317–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L317-L354) `get_invoices`

---

<a id="e-acc-pinv-je-773"></a>

### E-ACC-PINV-JE-773 · Currency limits of the discounting ledger entries

`validation` · trigger `on_submit, on_cancel` · applies to Invoice Discounting, Sales Invoice · confidence medium

Each discounting ledger row is built through the shared ledger-row builder, which for an Invoice Discounting accepts only an account in the company currency, because the document has no transaction currency of its own. A row whose invoice receivable or receivable credit account is in another currency is therefore refused. The receivable credit account currency is first read from a field named `currency`, which the Account record does not have, so the debit row always receives the unconverted row outstanding as its account-currency amount, while its base amount is outstanding times `conversion_rate`. An invoice raised in a foreign currency against a company-currency receivable has an outstanding already in company currency, yet it is still multiplied by the invoice `conversion_rate`.

**Conditions**

- The discounting is submitted or cancelled and a row has a nonzero outstanding amount.

**Refused when**

- An invoice receivable or receivable credit account whose currency is not the company currency is refused with a message that the account currency must be the company currency.

**Edge cases**

- With a conversion rate of 1 both amounts coincide and the defects have no visible effect.
- For a foreign-currency invoice on a company-currency receivable, the posted base amounts are the outstanding multiplied by the rate a second time.

**Porting notes**

- A re-implementation should decide explicitly which currency the discounted amount is held in rather than reproduce these two effects by accident.

**Open questions**

- That the outstanding of such an invoice is held in company currency is established by the schedule synchronisation routine; no test discounts a foreign-currency invoice.
- Whether a site adds a custom field named currency to Account cannot be established from the code.

**Evidence** [invoice_discounting.py L140–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L140-L186) `InvoiceDiscounting.make_gl_entries`; [accounts_controller.py L1743–1754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1743-L1754) `AccountsController.get_gl_dict`; [accounts_controller.py L1862–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1862-L1872) `AccountsController.validate_account_currency`; [utils.py L2389–2391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2389-L2391) `sync_payment_schedule_outstanding`

---
