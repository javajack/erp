---
title: "E-ACC-PINV-JE: rules 601 to 720"
description: "Rule catalogue for Purchase invoice, journal entry, revaluation and related, part 6 of 7."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 6 of 7 for [Purchase invoice, journal entry, revaluation and related](/kb/accounting/e-acc-pinv-je/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-pinv-je-601"></a>

### E-ACC-PINV-JE-601 · Purchase Invoice Item · apply tds

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `apply_tds` (Check, default 1).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L908–914](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L908-L914) `<module>`

---

<a id="e-acc-pinv-je-602"></a>

### E-ACC-PINV-JE-602 · Purchase Invoice Item · serial and batch bundle

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `serial_and_batch_bundle` (Link, target Serial and Batch Bundle, excluded from copying). Display this field when `use_serial_batch_fields` is 0 or docstatus is 1.

**Conditions**

- Display this field when `use_serial_batch_fields` is 0 or docstatus is 1.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L915–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L915-L924) `<module>`

---

<a id="e-acc-pinv-je-603"></a>

### E-ACC-PINV-JE-603 · Purchase Invoice Item · rejected serial and batch bundle

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `rejected_serial_and_batch_bundle` (Link, target Serial and Batch Bundle, excluded from copying). Display this field when `use_serial_batch_fields` is 0 or docstatus is 1.

**Conditions**

- Display this field when `use_serial_batch_fields` is 0 or docstatus is 1.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L925–934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L925-L934) `<module>`

---

<a id="e-acc-pinv-je-604"></a>

### E-ACC-PINV-JE-604 · Purchase Invoice Item · add serial batch bundle

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `add_serial_batch_bundle` (Button). Display this field when `use_serial_batch_fields` is 0 and docstatus is 0.

**Conditions**

- Display this field when `use_serial_batch_fields` is 0 and docstatus is 0.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L942–947](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L942-L947) `<module>`

---

<a id="e-acc-pinv-je-605"></a>

### E-ACC-PINV-JE-605 · Purchase Invoice Item · use serial batch fields

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `use_serial_batch_fields` (Check, default 0).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L948–954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L948-L954) `<module>`

---

<a id="e-acc-pinv-je-606"></a>

### E-ACC-PINV-JE-606 · Purchase Invoice Item · section break rqbe

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `section_break_rqbe` (Section Break). Display this section when `is_fixed_asset` is unset and `use_serial_batch_fields` is 1 and the parent's `update_stock` is 1.

**Conditions**

- Display this section when `is_fixed_asset` is unset and `use_serial_batch_fields` is 1 and the parent's `update_stock` is 1.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L955–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L955-L959) `<module>`

---

<a id="e-acc-pinv-je-607"></a>

### E-ACC-PINV-JE-607 · Purchase Invoice Item · mapped additional discount amount

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `mapped_additional_discount_amount` (Currency, currency from currency, read-only, precision 9, default 0). This is the source document’s additional discount per stock unit excluding tax.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L1003–1013](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L1003-L1013) `<module>`

---

<a id="e-acc-pinv-je-608"></a>

### E-ACC-PINV-JE-608 · Purchase Invoice Item · delivered by supplier

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `delivered_by_supplier` (Check, read-only, hidden, default 0).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L1021–1029](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L1021-L1029) `<module>`

---

<a id="e-acc-pinv-je-609"></a>

### E-ACC-PINV-JE-609 · Purchase Invoice Item · item code fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item schema specifies these fields and their constraints. It includes `item_code` (Link, target Item), `description` (Text Editor), `image_view` (Image, target image), `received_qty` (Float, read-only, excluded from copying), `qty` (Float, required), `rejected_qty` (Float).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L129–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L129-L215) `<module>`

---

<a id="e-acc-pinv-je-610"></a>

### E-ACC-PINV-JE-610 · Purchase Invoice Item · uom fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item schema specifies these fields and their constraints. It includes `uom` (Link, target UOM, required), `price_list_rate` (Currency, currency from currency), `base_price_list_rate` (Currency, currency from company `default_currency`, read-only), `rate` (Currency, currency from currency, required), `amount` (Currency, currency from currency, required, read-only), `base_rate` (Currency, currency from company `default_currency`, required, read-only). When the units differ display the required read-only conversion factor at nine decimal places and required read-only accepted stock quantity. A populated list rate displays percentage and transaction-currency amount discounts.

**Conditions**

- Unit mismatch controls conversion field visibility.
- A list rate controls the two discount fields.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L229–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L229-L336) `<module>`

**Audit** round 1: incomplete

---

<a id="e-acc-pinv-je-611"></a>

### E-ACC-PINV-JE-611 · Purchase Invoice Item · base amount fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item schema specifies these fields and their constraints. It includes `base_amount` (Currency, currency from company `default_currency`, required, read-only), `pricing_rules` (Small Text, read-only, hidden), `net_rate` (Currency, currency from currency, read-only), `net_amount` (Currency, currency from currency, read-only), `base_net_rate` (Currency, currency from company `default_currency`, read-only), `base_net_amount` (Currency, currency from company `default_currency`, read-only).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L337–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L337-L403) `<module>`

---

<a id="e-acc-pinv-je-612"></a>

### E-ACC-PINV-JE-612 · Purchase Invoice Item · weight per unit fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item schema specifies these fields and their constraints. It includes `weight_per_unit` (Float), `total_weight` (Float, read-only), `weight_uom` (Link, target UOM), `warehouse` (Link, target Warehouse), `rejected_warehouse` (Link, target Warehouse, ignores user permissions), `batch_no` (Link, target Batch). Display the warehouse section when the parent updates stock. Show the Quality Inspection link only for a saved row and exclude it from copying.

**Conditions**

- Stock update controls warehouse visibility.
- The inspection link requires a nonlocal row.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L410–469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L410-L469) `<module>`

**Audit** round 1: incomplete

---

<a id="e-acc-pinv-je-613"></a>

### E-ACC-PINV-JE-613 · Purchase Invoice Item · serial no fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item schema specifies these fields and their constraints. It includes `serial_no` (Text, excluded from copying), `rejected_serial_no` (Text, excluded from copying), `expense_account` (Link, target Account, allowed on submitted records), `item_tax_template` (Link, target Item Tax Template), `project` (Link, target Project, allowed on submitted records), `brand` (Link, target Brand, hidden).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L474–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L474-L605) `<module>`

---

<a id="e-acc-pinv-je-614"></a>

### E-ACC-PINV-JE-614 · Purchase Invoice Item · item tax rate fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item schema specifies these fields and their constraints. It includes `item_tax_rate` (Code, read-only, hidden), `item_tax_amount` (Currency, currency from company `default_currency`, read-only, hidden, excluded from copying), `purchase_order` (Link, target Purchase Order, read-only, excluded from copying), `po_detail` (Data, read-only, hidden, excluded from copying), `purchase_receipt` (Link, target Purchase Receipt, read-only, excluded from copying), `pr_detail` (Data, read-only, hidden, excluded from copying). Show the read-only bill of materials for legacy subcontracting, with a separate lock condition outside that flow. Show the read-only exploded-items choice, initially off, for subcontracted parents. Fetch the hidden read-only fixed asset flag from the item, initially off and excluded from copies, and show Location for fixed assets. Page break defaults off, permits submitted edits and is excluded from copies.

**Conditions**

- Legacy subcontracting controls the bill of materials.
- Subcontracting controls the exploded-items field.
- Asset status controls location.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L616–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L616-L738) `<module>`

**Audit** round 1: incomplete

---

<a id="e-acc-pinv-je-615"></a>

### E-ACC-PINV-JE-615 · Purchase Invoice Item · valuation rate fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item schema specifies these fields and their constraints. It includes `valuation_rate` (Currency, currency from company `default_currency`, read-only, hidden, excluded from copying, allowed on submitted records), `rm_supp_cost` (Currency, currency from company `default_currency`, read-only, hidden, excluded from copying), `landed_cost_voucher_amount` (Currency, currency from company `default_currency`, read-only, excluded from copying, allowed on submitted records), `manufacturer` (Link, target Manufacturer), `manufacturer_part_no` (Data), `sales_invoice_item` (Data, read-only, excluded from copying).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L739–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L739-L856) `<module>`

---

<a id="e-acc-pinv-je-616"></a>

### E-ACC-PINV-JE-616 · Purchase Invoice Item · product bundle fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item schema specifies these fields and their constraints. It includes `product_bundle` (Link, target Product Bundle, read-only), `wip_composite_asset` (Link, target Asset), `material_request` (Link, target Material Request, read-only, excluded from copying), `material_request_item` (Data, read-only, hidden, excluded from copying), `sales_incoming_rate` (Currency, currency from company `default_currency`, hidden, excluded from copying), `distributed_discount_amount` (Currency, currency from currency). The incoming sales rate conveys the Sales Invoice valuation for internal transfers.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L901–1002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L901-L1002) `<module>`

---

<a id="e-acc-pinv-je-617"></a>

### E-ACC-PINV-JE-617 · Purchase Invoice Item · tax withholding category fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item schema specifies these fields and their constraints. It includes `tax_withholding_category` (Link, target Tax Withholding Category).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L1014–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L1014-L1020) `<module>`

---

<a id="e-acc-pinv-je-618"></a>

### E-ACC-PINV-JE-618 · Share Balance record identity

`data-model` · trigger `metadata` · applies to Share Balance · confidence high

Share Balance is a child table without independent permission rows. No explicit naming pattern is defined here. Metadata enables change tracking, quick entry.

**Conditions**

- Share Balance is a child table without independent permission rows.

**Evidence** [share_balance.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_balance/share_balance.py#L10-L10) `<module>`; [share_balance.json L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_balance/share_balance.json#L1-L7) `<module>`; [share_balance.json L91–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_balance/share_balance.json#L91-L106) `<module>`

---

<a id="e-acc-pinv-je-619"></a>

### E-ACC-PINV-JE-619 · Share Balance · is company

`data-model` · trigger `client` · applies to Share Balance · confidence high

The Share Balance form defines `is_company` (Check, read-only, hidden, default 0).

**Evidence** [share_balance.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_balance/share_balance.py#L10-L10) `<module>`; [share_balance.json L75–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_balance/share_balance.json#L75-L82) `<module>`

---

<a id="e-acc-pinv-je-620"></a>

### E-ACC-PINV-JE-620 · Share Balance · current state

`data-model` · trigger `client` · applies to Share Balance · confidence high

The Share Balance form defines `current_state` (Select, choices blank, Issued, Purchased, read-only, hidden).

**Evidence** [share_balance.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_balance/share_balance.py#L10-L10) `<module>`; [share_balance.json L83–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_balance/share_balance.json#L83-L90) `<module>`

---

<a id="e-acc-pinv-je-621"></a>

### E-ACC-PINV-JE-621 · Share Balance · share type fields

`data-model` · trigger `metadata` · applies to Share Balance · confidence high

The Share Balance schema specifies these fields and their constraints. It includes `share_type` (Link, target Share Type, required, read-only), `from_no` (Int, required, read-only), `rate` (Currency, required, read-only), `no_of_shares` (Int, required, read-only), `to_no` (Int, required, read-only), `amount` (Currency, required, read-only).

**Evidence** [share_balance.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_balance/share_balance.py#L10-L10) `<module>`; [share_balance.json L20–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_balance/share_balance.json#L20-L70) `<module>`

---

<a id="e-acc-pinv-je-622"></a>

### E-ACC-PINV-JE-622 · Share Transfer record identity

`data-model` · trigger `metadata` · applies to Share Transfer · confidence high

Share Transfer is a submittable transaction. Assign names with the series ACC-SHT-.YYYY.-.#####. Metadata enables change tracking. The form grants amend, cancel, create, delete, email, export, print, read, report, share, submit, write at the default permission level to System Manager. The form grants create, delete, email, export, print, read, report, share, write at the default permission level to Accounts User. The form grants cancel, create, delete, email, export, print, read, report, share, submit, write at the default permission level to Accounts Manager.

**Conditions**

- Assign names with the series ACC-SHT-.YYYY.-.#####.

**Evidence** [share_transfer.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L17-L17) `<module>`; [share_transfer.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L1-L10) `<module>`; [share_transfer.json L194–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L194-L250) `<module>`; [share_transfer.json L203–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L203-L250) `<module>`

---

<a id="e-acc-pinv-je-623"></a>

### E-ACC-PINV-JE-623 · Share Transfer access for System Manager

`permission` · trigger `metadata` · applies to Share Transfer · confidence high

The Share Transfer permission table grants amend, cancel, create, delete, email, export, print, read, report, share, submit, write at the default permission level to System Manager.

**Conditions**

- The applicable role is System Manager.

**Evidence** [share_transfer.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L17-L17) `<module>`; [share_transfer.json L203–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L203-L250) `<module>`

---

<a id="e-acc-pinv-je-624"></a>

### E-ACC-PINV-JE-624 · Share Transfer access for Accounts User

`permission` · trigger `metadata` · applies to Share Transfer · confidence high

The Share Transfer permission table grants create, delete, email, export, print, read, report, share, write at the default permission level to Accounts User.

**Conditions**

- The applicable role is Accounts User.

**Evidence** [share_transfer.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L17-L17) `<module>`; [share_transfer.json L203–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L203-L250) `<module>`

---

<a id="e-acc-pinv-je-625"></a>

### E-ACC-PINV-JE-625 · Share Transfer access for Accounts Manager

`permission` · trigger `metadata` · applies to Share Transfer · confidence high

The Share Transfer permission table grants cancel, create, delete, email, export, print, read, report, share, submit, write at the default permission level to Accounts Manager.

**Conditions**

- The applicable role is Accounts Manager.

**Evidence** [share_transfer.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L17-L17) `<module>`; [share_transfer.json L203–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L203-L250) `<module>`

---

<a id="e-acc-pinv-je-626"></a>

### E-ACC-PINV-JE-626 · Share Transfer · transfer type

`data-model` · trigger `client` · applies to Share Transfer · confidence high

The Share Transfer form defines `transfer_type` (Select, choices blank, Issue, Purchase, Transfer, required).

**Evidence** [share_transfer.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L17-L17) `<module>`; [share_transfer.json L39–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L39-L46) `<module>`

---

<a id="e-acc-pinv-je-627"></a>

### E-ACC-PINV-JE-627 · Share Transfer · from shareholder

`data-model` · trigger `client` · applies to Share Transfer · confidence high

The Share Transfer form defines `from_shareholder` (Link, target Shareholder). Display this field when `transfer_type` differs from Issue.

**Conditions**

- Display this field when `transfer_type` differs from Issue.

**Evidence** [share_transfer.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L17-L17) `<module>`; [share_transfer.json L61–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L61-L67) `<module>`

---

<a id="e-acc-pinv-je-628"></a>

### E-ACC-PINV-JE-628 · Share Transfer · from folio no

`data-model` · trigger `client` · applies to Share Transfer · confidence high

The Share Transfer form defines `from_folio_no` (Data, fetched from `from_shareholder`.`folio_no`). Display this field when `transfer_type` differs from Issue.

**Conditions**

- Display this field when `transfer_type` differs from Issue.

**Evidence** [share_transfer.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L17-L17) `<module>`; [share_transfer.json L68–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L68-L74) `<module>`

---

<a id="e-acc-pinv-je-629"></a>

### E-ACC-PINV-JE-629 · Share Transfer · equity or liability account

`data-model` · trigger `client` · applies to Share Transfer · confidence high

The Share Transfer form defines `equity_or_liability_account` (Link, target Account, required). Display this field when company is set.

**Conditions**

- Display this field when company is set.

**Evidence** [share_transfer.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L17-L17) `<module>`; [share_transfer.json L75–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L75-L82) `<module>`

---

<a id="e-acc-pinv-je-630"></a>

### E-ACC-PINV-JE-630 · Share Transfer · asset account

`data-model` · trigger `client` · applies to Share Transfer · confidence high

The Share Transfer form defines `asset_account` (Link, target Account). Display this field when `transfer_type` differs from Transfer and company is set.

**Conditions**

- Display this field when `transfer_type` differs from Transfer and company is set.

**Evidence** [share_transfer.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L17-L17) `<module>`; [share_transfer.json L83–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L83-L89) `<module>`

---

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

The Share Transfer schema specifies these fields and their constraints. It includes `date` (Date, required), `share_type` (Link, target Share Type, required), `from_no` (Int, required), `rate` (Currency, currency from company `default_currency`, required), `no_of_shares` (Int, required), `to_no` (Int, required). Both endpoints are inclusive. Show sender except on issues and recipient except on purchases, fetching each corresponding folio. With a company show the required equity or liability account and, unless this is a transfer, the asset account.

**Conditions**

- Issue hides sender and Purchase hides recipient.
- Company and transfer type control account visibility.

**Evidence** [share_transfer.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L17-L17) `<module>`; [share_transfer.json L51–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L51-L149) `<module>`

**Audit** round 1: incomplete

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

**Audit** round 1: incomplete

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

The Shareholder schema specifies these fields and their constraints. It includes `title` (Data, required), `folio_no` (Data, unique, read-only), `company` (Link, target Company, required), `address_html` (HTML, read-only), `contact_html` (HTML, read-only), `share_balance` (Table, target Share Balance, read-only).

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

**Audit** round 1: faithful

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

<a id="e-acc-pinv-je-651"></a>

### E-ACC-PINV-JE-651 · Opening rate assignment

`defaulting` · trigger `called-by:get_invoice_dict` · applies to Opening Invoice Creation Tool · confidence high

After rounding the unit price and applying any quantity substitution, write the resulting rate when truthy and numeric zero otherwise. The item conversion factor remains one in both cases.

**Conditions**

- The final unit rate is falsy for the zero fallback.

**Evidence** [opening_invoice_creation_tool.py L240–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L240-L256) `OpeningInvoiceCreationTool.get_invoice_dict.get_item_dict`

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

<a id="e-acc-pinv-je-653"></a>

### E-ACC-PINV-JE-653 · Recheck resolved identifier

`validation` · trigger `validate` · applies to Opening Invoice Creation Tool · confidence high

When party creation is allowed and only a name is supplied, store the ID returned by party resolution on the row. Independently check any populated ID, including this result. If absent from the selected party type, resolve that ID as a display name and replace it with the returned ID.

**Conditions**

- Creation is enabled and a name or identifier is available.

**Refused when**

- If both are absent, the operator must supply a name or ID.

**Evidence** [opening_invoice_creation_tool.py L133–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L133-L142) `OpeningInvoiceCreationTool.validate_mandatory_invoice_fields`

**Tests cited** `TestOpeningInvoiceCreationTool.test_existing_party_name_is_reused`, `TestOpeningInvoiceCreationTool.test_ambiguous_party_name_requires_party_id`

---

<a id="e-acc-pinv-je-654"></a>

### E-ACC-PINV-JE-654 · Party creation precedes monetary checks

`state` · trigger `validate` · applies to Opening Invoice Creation Tool · confidence high

With creation enabled, lookup by name can save a party before the tool checks the opening amount and account. Search the permitted party records by exact display name with a limit of two. Reuse one match. With none, save a named customer or a named supplier with the Buying Settings supplier group, bypass mandatory fields and return the saved ID.

**Conditions**

- Resolve a missing ID from the name or a nonexistent ID as a name.
- Only create when no visible match exists.

**Refused when**

- Multiple matches require an explicit ID.
- A new supplier requires a group in Buying Settings.
- A missing or zero amount requires a balance even after party resolution.
- An absent opening account requires a temporary account.

**Evidence** [opening_invoice_creation_tool.py L134–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L134-L134) `OpeningInvoiceCreationTool.validate_mandatory_invoice_fields`; [opening_invoice_creation_tool.py L138–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L138-L142) `OpeningInvoiceCreationTool.validate_mandatory_invoice_fields`; [opening_invoice_creation_tool.py L154–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L154-L159) `OpeningInvoiceCreationTool.validate_mandatory_invoice_fields`; [opening_invoice_creation_tool.py L196–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L196-L222) `OpeningInvoiceCreationTool.add_party`

**Tests cited** `TestOpeningInvoiceCreationTool.test_existing_party_name_is_reused`, `TestOpeningInvoiceCreationTool.test_ambiguous_party_name_requires_party_id`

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

<a id="e-acc-pinv-je-682"></a>

### E-ACC-PINV-JE-682 · Receipt reset after inherited validation

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

After buying validation leave stock updates untouched. Without stock update clear both received and rejected quantities when receipt detail is absent. On a return with receipt detail overwrite received quantity with accepted plus rejected rounded at received precision. Preserve other linked quantities.

**Conditions**

- No stock update is requested.
- Only linked returns recompute the sum.

**Formula**

Received = round(accepted + rejected, received precision).

**Evidence** [purchase_invoice.py L303–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L304) `PurchaseInvoice.validate`; [purchase_invoice.py L361–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L361-L372) `PurchaseInvoice.reset_receipt_qty`

**Tests cited** `TestPurchaseInvoice.test_partial_debit_note_against_a_receipt_sets_received_qty_from_its_qty`, `TestPurchaseInvoice.test_partial_returns_ignore_received_qty_without_update_stock`, `TestPurchaseInvoice.test_purchase_receipt_from_invoice_after_update_stock_turned_off`

---

<a id="e-acc-pinv-je-683"></a>

### E-ACC-PINV-JE-683 · Release date before hold eligibility

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Before testing hold eligibility check every populated release date, even with the hold off. The later before-save clearing step cannot rescue an expired date.

**Conditions**

- A release date was supplied.

**Refused when**

- Today or earlier requires a future release date.

**Evidence** [purchase_invoice.py L289–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L289-L291) `PurchaseInvoice.before_save`; [purchase_invoice.py L318–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L318-L318) `PurchaseInvoice.validate`; [purchase_invoice.py L358–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L358-L359) `PurchaseInvoice.validate`; [purchase_invoice.py L513–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L513-L515) `PurchaseInvoice.validate_release_date`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_blocked_invoice_must_be_in_future`, `TestPurchaseInvoice.test_release_date_of_held_invoice_must_be_in_future`

---

<a id="e-acc-pinv-je-684"></a>

### E-ACC-PINV-JE-684 · Missing supplier payable

`defaulting` · trigger `validate` · applies to Purchase Invoice · confidence high

After exchange validation, retain a populated payable. Otherwise resolve the supplier ledger for this company under [E-ACC-PINV-JE-668](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-668) and write it on the invoice before classification.

**Conditions**

- The payable is missing.

**Refused when**

- If no ledger resolves, require a party account or default company payable.

**Evidence** [purchase_invoice.py L319–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L319-L321) `PurchaseInvoice.validate`; [purchase_invoice.py L560–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L560-L564) `PurchaseInvoice.validate_credit_to_acc`; [accounts_controller.py L2891–2914](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2891-L2914) `AccountsController.raise_missing_debit_credit_account_error`; [party.py L510–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L510-L514) `get_party_account`

**Tests cited** `TestPurchaseInvoice.test_set_advances_rejects_credit_to_of_another_company`

---

<a id="e-acc-pinv-je-685"></a>

### E-ACC-PINV-JE-685 · Payable classification before advance cleanup

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Read the account type, report and currency from cache. Require a Balance Sheet ledger and, for a named supplier, Payable type. Copy its currency directly to the invoice before clearing advances.

**Conditions**

- All resolved accounts require Balance Sheet classification.
- Only a named supplier triggers the Payable test.

**Refused when**

- Other reports require a balance sheet ledger.
- With a supplier, a nonpayable must be replaced.

**Evidence** [purchase_invoice.py L320–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L320-L321) `PurchaseInvoice.validate`; [purchase_invoice.py L566–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L566-L586) `PurchaseInvoice.validate_credit_to_acc`

**Tests cited** `TestPurchaseInvoice.test_set_advances_rejects_credit_to_of_another_company`

---

<a id="e-acc-pinv-je-686"></a>

### E-ACC-PINV-JE-686 · Closed receipts before reference comparison

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

After checking order status, gather distinct populated receipt names on nonreturns. Skip an empty set. Query those names with Closed status without a submission filter, ordering or limit.

**Conditions**

- There is a receipt link and the invoice is not a return.

**Refused when**

- Report every closed match together and prevent invoicing.

**Evidence** [purchase_invoice.py L322–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L322-L324) `PurchaseInvoice.validate`; [purchase_invoice.py L497–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L497-L511) `PurchaseInvoice.validate_closed_purchase_receipts`

---

<a id="e-acc-pinv-je-687"></a>

### E-ACC-PINV-JE-687 · Prior document comparisons during validation

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For populated order and receipt links batch source names per type. Match supplier, company and currency on headers and project, item code and unit on details. Skip null and empty source values and omit unit comparisons on returns. Repeated order details are allowed.

**Conditions**

- Only populated references participate.
- Returns omit unit comparison.

**Refused when**

- Repeated receipt details fail.
- An unresolved reference fails.
- A compared value differing from its source must match.

**Evidence** [purchase_invoice.py L324–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L324-L324) `PurchaseInvoice.validate`; [purchase_invoice.py L588–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L588-L611) `PurchaseInvoice.validate_with_previous_doc`; [transaction_base.py L108–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L137) `TransactionBase.validate_with_previous_doc`; [transaction_base.py L138–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L138-L155) `TransactionBase.compare_values`; [transaction_base.py L157–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L157-L168) `TransactionBase.get_prev_doc_reference_details`

**Tests cited** `TestPurchaseInvoice.test_same_item_from_different_receipts`, `TestPurchaseInvoice.test_same_item_from_different_orders_in_one_receipt`

---

<a id="e-acc-pinv-je-688"></a>

### E-ACC-PINV-JE-688 · Rate policy after reference checks

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Buying Settings rate maintenance defaults off. When enabled on nonreturns outside internal transfers, compare each linked order and receipt detail at invoice row rate precision. For absolute rounded difference at least 0.01, warn unless action is Stop, the default. Under Stop allow the override role silently and collect all other discrepancies for refusal.

**Conditions**

- Maintenance is enabled and the purchase is neither internal nor a return.
- Only linked details with a difference reaching the threshold trigger policy.

**Refused when**

- Stop without the override role refuses all listed rate mismatches.

**Formula**

Threshold test = absolute value of round(invoice rate − source rate, row precision) ≥ 0.01.

**Evidence** [purchase_invoice.py L324–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L324-L324) `PurchaseInvoice.validate`; [purchase_invoice.py L613–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L613-L619) `PurchaseInvoice.validate_with_previous_doc`; [transaction_base.py L170–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L170-L211) `TransactionBase.validate_rate_with_reference_doc`; [buying_settings.json L91–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L91-L95) `<module>`; [buying_settings.json L124–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L124-L137) `<module>`

---

<a id="e-acc-pinv-je-689"></a>

### E-ACC-PINV-JE-689 · Prepare expense accounts in validation mode

`defaulting` · trigger `validate` · applies to Purchase Invoice · confidence high

Before choosing expenses reset asset clearing and load stock clearing and stock item codes under perpetual inventory. With stock update require item codes throughout and warehouses on stock rows. Run inherited warehouse checks, then build the inventory account map only under perpetual inventory.

**Conditions**

- Validation mode is enabled.
- Stock update triggers code and warehouse checks.
- The map additionally requires perpetual inventory.

**Refused when**

- Missing stock destination requires a warehouse.
- A missing item code identifies its row.

**Evidence** [purchase_invoice.py L327–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L327-L327) `PurchaseInvoice.validate`; [purchase_invoice.py L621–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L621-L632) `PurchaseInvoice.validate_warehouse`; [purchase_invoice.py L635–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L635-L655) `PurchaseInvoice.validate_item_code`; [stock_controller.py L370–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L370-L374) `StockController.get_inventory_account_map`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_with_perpetual_inventory`, `TestPurchaseInvoice.test_purchase_invoice_update_stock_gl_entry_with_perpetual_inventory`

---

<a id="e-acc-pinv-je-690"></a>

### E-ACC-PINV-JE-690 · Direct inventory assignment during validation

`defaulting` · trigger `validate` · applies to Purchase Invoice · confidence high

For perpetual nonopening stock other than fixed assets and supplier-delivered order lines, force mapped inventory expense on stock updates with destination and no source. Prefer company item, group then brand defaults in item mode, using raw material code when populated. Otherwise use warehouse mapping under [E-ACC-PINV-JE-661](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-661). Alert only on replacement of a populated different account.

**Conditions**

- The item is eligible perpetual stock and the warehouse movement has only a destination.

**Refused when**

- Missing item-mode inventory mapping requires item, group or brand configuration.

**Evidence** [purchase_invoice.py L327–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L327-L327) `PurchaseInvoice.validate`; [purchase_invoice.py L660–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L660-L683) `PurchaseInvoice.set_expense_account`; [stock_controller.py L314–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L314-L315) `StockController.use_item_inventory_account`; [stock_controller.py L327–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L368) `StockController.get_inventory_account_dict`; [stock_controller.py L3644–3687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3644-L3687) `get_item_wise_inventory_account_map`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_with_perpetual_inventory`, `TestPurchaseInvoice.test_purchase_invoice_update_stock_gl_entry_with_perpetual_inventory`

---

<a id="e-acc-pinv-je-691"></a>

### E-ACC-PINV-JE-691 · Clearing assignment during validation

`defaulting` · trigger `validate` · applies to Purchase Invoice · confidence high

For eligible nonopening perpetual stock outside direct inventory assignment, use stock received but not billed when no receipt is linked or any receipt GL entry matches receipt type, name and clearing account. Ignore sign and cancellation. Retain existing expense without a match. Alert on a change only when replacing a populated account in validation mode.

**Conditions**

- Exclude fixed assets and order items marked supplier delivered.
- This stock row does not meet all direct inventory conditions.

**Evidence** [purchase_invoice.py L327–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L327-L327) `PurchaseInvoice.validate`; [purchase_invoice.py L660–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L660-L672) `PurchaseInvoice.set_expense_account`; [purchase_invoice.py L683–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L683-L728) `PurchaseInvoice.set_expense_account`

**Tests cited** `TestPurchaseInvoice.test_gl_entries_with_perpetual_inventory_against_pr`

---

<a id="e-acc-pinv-je-692"></a>

### E-ACC-PINV-JE-692 · Asset receipt links during validation

`defaulting` · trigger `validate` · applies to Purchase Invoice · confidence high

For a fixed asset with order detail but no receipt detail, take a cached submitted receipt item by order and detail without explicit order. Copy its name and parent when found. With receipt detail, resolve asset clearing once and select it only on a receipt GL match by type, name and account, regardless of cancellation or sign.

**Conditions**

- The item is a fixed asset.
- Only missing detail allows backfill.
- A populated detail enables clearing lookup.

**Evidence** [purchase_invoice.py L327–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L327-L327) `PurchaseInvoice.validate`; [purchase_invoice.py L729–763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L729-L763) `PurchaseInvoice.set_expense_account`

---

<a id="e-acc-pinv-je-693"></a>

### E-ACC-PINV-JE-693 · Expense fallback during validation

`defaulting` · trigger `validate` · applies to Purchase Invoice · confidence high

For fixed assets without selected clearing, read the row category work-in-progress flag. Fetch the corresponding capital work in progress or fixed asset ledger for the fixed item master category and invoice company and write it to expense. Other rows outside the eligible stock and asset branches require an existing expense in validation mode.

**Conditions**

- No asset clearing was selected or the row falls outside both specialized branches.

**Refused when**

- Missing category account requires company asset configuration.
- Other uncovered items require expense accounts.

**Evidence** [purchase_invoice.py L327–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L327-L327) `PurchaseInvoice.validate`; [purchase_invoice.py L729–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L729-L730) `PurchaseInvoice.set_expense_account`; [purchase_invoice.py L765–784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L765-L784) `PurchaseInvoice.set_expense_account`; [asset.py L1587–1588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1587-L1588) `is_cwip_accounting_enabled`; [asset_category.py L204–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L204-L225) `get_asset_category_account`

---

<a id="e-acc-pinv-je-694"></a>

### E-ACC-PINV-JE-694 · Check selected expense ledgers

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

After expense selection test every item ledger against cached company, then group status, then account classification. Check assigned and retained expenses alike.

**Conditions**

- All invoice items participate.

**Refused when**

- A foreign company ledger fails.
- A group must be replaced by a leaf.
- Receivable and Payable ledgers cannot serve as expenses.

**Evidence** [purchase_invoice.py L327–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L327-L329) `PurchaseInvoice.validate`; [purchase_invoice.py L786–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L786-L789) `PurchaseInvoice.validate_expense_account`; [accounts_controller.py L4000–4028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4000-L4028) `validate_account_head`

---

<a id="e-acc-pinv-je-695"></a>

### E-ACC-PINV-JE-695 · Expense counterpart before write-offs

`state` · trigger `validate` · applies to Purchase Invoice · confidence high

Rebuild `against_expense_account` in memory after ledger validation from distinct populated expenses in first occurrence order. Separate names with commas without spaces and write an empty string for no names. The validation call does not use the separate database setter.

**Conditions**

- Include only populated first occurrences.

**Evidence** [purchase_invoice.py L328–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L328-L330) `PurchaseInvoice.validate`; [purchase_invoice.py L791–801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L791-L801) `PurchaseInvoice.set_against_expense_account`

---

<a id="e-acc-pinv-je-696"></a>

### E-ACC-PINV-JE-696 · Write-off ledger before billing

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

A truthy write-off requires a ledger. Whenever a ledger is present, even at zero write-off, look up report, group and company and require a Profit and Loss leaf of the invoice company.

**Conditions**

- Only absence of both amount and ledger skips the checks.

**Refused when**

- A nonzero write-off requires a ledger.
- Missing, foreign, group or non-profit-and-loss accounts require a valid ledger.

**Evidence** [purchase_invoice.py L330–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L330-L330) `PurchaseInvoice.validate`; [purchase_invoice.py L846–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L846-L858) `PurchaseInvoice.validate_write_off_account`

---

<a id="e-acc-pinv-je-697"></a>

### E-ACC-PINV-JE-697 · Optional write-off center during validation

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

After validating the ledger, skip an omitted write-off center. Look up any supplied center by name regardless of amount and require an existing leaf of the invoice company.

**Conditions**

- A write-off center is present.

**Refused when**

- An unknown, foreign or group center requires a valid center.

**Evidence** [purchase_invoice.py L330–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L330-L332) `PurchaseInvoice.validate`; [purchase_invoice.py L860–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L860-L869) `PurchaseInvoice.validate_write_off_cost_center`

---

<a id="e-acc-pinv-je-698"></a>

### E-ACC-PINV-JE-698 · Signed write-off limit before billing

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Use a truthy rounded total or else the grand total. Round it and the write-off independently at grand total precision and compare magnitudes, including on returns. Equality passes.

**Conditions**

- Only strict excess after rounding and taking absolute values fails.

**Refused when**

- An excess reports the maximum formatted in invoice currency.

**Formula**

Limit = absolute rounded chosen total.

**Evidence** [purchase_invoice.py L332–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L332-L333) `PurchaseInvoice.validate`; [purchase_invoice.py L871–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L871-L881) `PurchaseInvoice.validate_write_off_amount`

---

<a id="e-acc-pinv-je-699"></a>

### E-ACC-PINV-JE-699 · Select prior billing during validation

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

When receipt billing applies, sum amounts from other submitted children by receipt detail unless invoice-rate costing selects quantity. For quantity compare with received quantity when billing rejects, otherwise accepted quantity. Apply [E-ACC-PINV-JE-278](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-278), including its purchase-return exception. Only a nonzero linked debit-note net invokes the unused-return cap and nine-place zero cleanup.

**Conditions**

- The invoice is ordinary, updates receipt billing or references negative received quantity on a return.
- Without that last exception omit returns that do not update billing.

**Formula**

For nonzero linked net, billed quantity = other quantity − minimum of linked net and unused physical returns. Otherwise retain the other quantity.

**Evidence** [purchase_invoice.py L333–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L333-L345) `PurchaseInvoice.validate`; [purchase_invoice.py L2250–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2250-L2278) `PurchaseInvoice.counts_as_receipt_billing`; [accounts_controller.py L2729–2753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2729-L2753) `AccountsController.get_already_billed_amount`; [purchase_receipt.py L1641–1693](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1641-L1693) `get_billed_qty_amount_against_purchase_receipt`

**Tests cited** `TestPurchaseInvoice.test_non_updating_debit_note_gives_no_qty_billing_room`, `TestPurchaseInvoice.test_non_updating_debit_note_capped_by_purchase_return`, `TestPurchaseInvoice.test_rate_only_debit_note_gives_no_qty_billing_room`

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

<a id="e-acc-pinv-je-701"></a>

### E-ACC-PINV-JE-701 · Recheck stock conflict after account selection

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Buying validation already checks receipt links. After status assignment repeat the stock-update test on every item, including links newly filled by the fixed asset expense path. Without stock update these links pass.

**Conditions**

- Stock update is enabled and any row references a receipt.

**Refused when**

- A linked receipt requires turning off stock update.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [purchase_invoice.py L327–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L327-L327) `PurchaseInvoice.validate`; [purchase_invoice.py L346–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L346-L347) `PurchaseInvoice.validate`; [purchase_invoice.py L729–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L729-L744) `PurchaseInvoice.set_expense_account`; [purchase_invoice.py L960–969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L960-L969) `PurchaseInvoice.validate_purchase_receipt_if_update_stock`; [buying_controller.py L78–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L78-L81) `BuyingController.validate`

---

<a id="e-acc-pinv-je-702"></a>

### E-ACC-PINV-JE-702 · Exchange rate check after status assignment

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Skip internal transfers, nonperpetual companies and invoice-rate landed costing. Gather direct stock receipts and the order receipts whose simulated billing increase is positive at item amount precision under [E-ACC-PINV-JE-200](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-200) and [E-ACC-PINV-JE-201](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-201). Only same-currency receipts with a nonzero numeric conversion rate different from this invoice fail.

**Conditions**

- Only direct links participate for returns and stock updates.
- An empty receipt set or no mismatches passes.

**Refused when**

- Report all mismatched rates and require alignment or invoice-rate costing.

**Evidence** [purchase_invoice.py L348–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L348-L348) `PurchaseInvoice.validate`; [purchase_invoice.py L385–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L385-L425) `PurchaseInvoice.validate_exchange_rate_with_purchase_receipt`; [purchase_invoice.py L427–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L427-L488) `PurchaseInvoice.get_receipts_billed_through_order`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_with_exchange_rate_difference`, `TestPurchaseInvoice.test_order_invoice_validates_exchange_rate_of_pending_receipts`, `TestPurchaseInvoice.test_purchase_invoice_with_exchange_rate_difference_for_non_stock_item`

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

<a id="e-acc-pinv-je-704"></a>

### E-ACC-PINV-JE-704 · Receipt percentage after withholding

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

After withholding validation take only items with both receipt links and truthy received quantity. Sum accepted and received separately. Overwrite the percentage only if both signed sums are nonzero. Otherwise keep the old value. No explicit rounding applies.

**Conditions**

- Both receipt links and a nonzero received quantity are required.
- Neither aggregate may vanish.

**Formula**

`per_received` = sum `received_qty` / sum qty × 100

**Evidence** [purchase_invoice.py L355–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L355-L358) `PurchaseInvoice.validate`; [purchase_invoice.py L374–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L374-L383) `PurchaseInvoice.set_percentage_received`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_received_qty`

---

<a id="e-acc-pinv-je-705"></a>

### E-ACC-PINV-JE-705 · Write-off currency lookup

`defaulting` · trigger `called-by:make_write_off_gl_entry` · applies to Purchase Invoice · confidence high

Resolve the write-off account currency separately from the supplier payable. Cache by account and when the account currency is blank use that account company’s default currency.

**Conditions**

- The write-off account exists and the numeric write-off is nonzero.

**Evidence** [purchase_invoice.py L1124–1127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1124-L1127) `PurchaseInvoice.get_gl_entries`; [purchase_invoice.py L2001–2002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2001-L2002) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2001–2002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2001-L2002) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2033–2035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2033-L2035) `PurchaseInvoice.make_write_off_gl_entry`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

**Tests cited** `TestPurchaseInvoice.test_auto_allocated_advance_leaves_room_for_write_off`

---

<a id="e-acc-pinv-je-706"></a>

### E-ACC-PINV-JE-706 · Payable counterpart on write-off

`posting` · trigger `called-by:make_write_off_gl_entry` · applies to Purchase Invoice · confidence high

The first movement debits the supplier payable. Set its descriptive counterpart to the selected write-off ledger and carry header project and cost center.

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

Use the base write-off as the supplier debit and its numeric conversion as the write-off credit regardless of ledger currencies. No explicit rounding occurs in these assignments.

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

Assign the invoice write-off to transaction debit even when the supplier account uses company currency. Only the account debit switches to base in that case.

**Conditions**

- The write-off account exists and the numeric write-off is nonzero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Supplier payable | Write-off | `base_write_off_amount` and `write_off_amount` | Reverse the voucher as described in E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1124–1127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1124-L1127) `PurchaseInvoice.get_gl_entries`; [purchase_invoice.py L2001–2002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2001-L2002) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2011–2015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2011-L2015) `PurchaseInvoice.make_write_off_gl_entry`; [purchase_invoice.py L2004–2041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2004-L2041) `PurchaseInvoice.make_write_off_gl_entry`

**Tests cited** `TestPurchaseInvoice.test_auto_allocated_advance_leaves_room_for_write_off`

---

<a id="e-acc-pinv-je-709"></a>

### E-ACC-PINV-JE-709 · Write-off voucher identity

`posting` · trigger `called-by:make_write_off_gl_entry` · applies to Purchase Invoice · confidence high

Set the payable movement’s against-voucher type to this invoice type. Select the original number for a linked return regardless of self-outstanding preference and this number otherwise.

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

Set the second movement’s descriptive counterpart to the supplier. Use header cost center if present and the write-off cost center otherwise.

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

The write-off movement carries the invoice write-off as transaction credit independently of the ledger currency. Only the account credit switches to base when the resolved currency equals company currency.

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

On internal transfers enable pricing suppression if off and clear tax inclusion on every tax included in the printed rate. Alert separately for each kind of change. Only with stock update populate sales incoming rates under [E-ACC-PINV-JE-721](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-721). On nonreturns without arm’s-length pricing clear both discounts and the margin value even when rates agree. Replace differing rates with the sales incoming rate and alert per changed row.

**Conditions**

- Same-company internal supplier is required.
- Rate replacement requires stock movement, a nonreturn and arm’s-length pricing off.

**Settings**

- Stock Settings `allow_internal_transfer_at_arms_length_price` defaults off.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L340–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L340-L342) `AccountsController.validate`; [accounts_controller.py L1225–1248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1225-L1248) `AccountsController`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`; [buying_controller.py L1210–1253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1210-L1253) `BuyingController.set_incoming_rate`; [stock_settings.json L427–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L427-L430) `<module>`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_with_rejected_qty`

---
