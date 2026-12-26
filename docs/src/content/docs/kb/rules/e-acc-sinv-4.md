---
title: "E-ACC-SINV: rules 383 to 503"
description: "Rule catalogue for Sales invoice and point of sale, part 4 of 8."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 8 for [Sales invoice and point of sale](/kb/accounting/e-acc-sinv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-sinv-383"></a>

### E-ACC-SINV-383 · POS Invoice · document identifier

`naming` · trigger `autoname` · applies to POS Invoice · confidence high

Use the required, set-once `naming_series` field to generate the invoice name. The permitted patterns in order are `ACC-PSINV-.YYYY.-`.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L5-L5) `<module>`; [pos_invoice.json L203–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L203-L215) `<module>`; [pos_invoice.json L1638–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1638-L1638) `<module>`; [pos_invoice.json L1643–1643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1643-L1643) `<module>`; [pos_invoice.json L1698–1703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1698-L1703) `<module>`

**Tests cited** `TestPOSInvoice.test_change_naming_series`

---

<a id="e-acc-sinv-384"></a>

### E-ACC-SINV-384 · POS Invoice · declared role grants

`permission` · trigger `permission` · applies to POS Invoice · confidence high

Accounts Manager has amend, cancel, create, delete, email, print, read, report, share, submit, write rights at the default level. Accounts User has amend, create, email, print, read, report, share, submit, write rights at the default level. Accounts Manager has read, write rights at level 1. All has read rights at level 1. Sales Manager has read, select rights at the default level. Sales User has read, select rights at the default level.

**Conditions**

- Accounts Manager has amend, cancel, create, delete, email, print, read, report, share, submit, write rights at the default level.
- Accounts User has amend, create, email, print, read, report, share, submit, write rights at the default level.
- Accounts Manager has read, write rights at level 1.
- All has read rights at level 1.
- Sales Manager has read, select rights at the default level.
- Sales User has read, select rights at the default level.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1646–1694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1646-L1694) `<module>`

---

<a id="e-acc-sinv-385"></a>

### E-ACC-SINV-385 · POS Invoice · Show customer_name

`data-model` · trigger `client` · applies to POS Invoice · confidence high

The POS Invoice form shows the fetched read-only customer name, the Currency and Price List section (`currency_and_price_list`) and the More Information section (`more_information`) only when a customer (`customer`) is set. Both sections are collapsible and each refresh of the form sets their state. The currency section is expanded when the currency (`currency`) is set and differs from the company currency and collapsed otherwise. The More Information section has no collapse expression, so it is collapsed. Either section stays open instead when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- A customer is set, which controls visibility.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L228–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L228-L239) `<module>`; [pos_invoice.json L499–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L499-L506) `<module>`; [pos_invoice.json L1302–1308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1302-L1308) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-386"></a>

### E-ACC-SINV-386 · POS Invoice · Show pos_profile

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, apply the visibility dependency to `pos_profile`, `cash_bank_account`, `base_change_amount`, `change_amount`, `account_for_change_amount`, `write_off_outstanding_amount_automatically` when `is_pos` is true or populated. Otherwise the visibility condition is false. The cash or bank account also has a hidden flag. Neither change amount copies forward. The base amount is read-only in company currency and the other uses invoice currency.

**Conditions**

- `is_pos` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L258–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L258-L265) `<module>`; [pos_invoice.json L1094–1104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1094-L1104) `<module>`; [pos_invoice.json L1148–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1148-L1157) `<module>`; [pos_invoice.json L1162–1178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1162-L1178) `<module>`; [pos_invoice.json L1206–1213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1206-L1213) `<module>`

---

<a id="e-acc-sinv-387"></a>

### E-ACC-SINV-387 · POS Invoice · Show update_billed_amount_in_sales_order

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `update_billed_amount_in_sales_order`, `update_billed_amount_in_delivery_note` when `is_return` is true or populated and `return_against` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `is_return` is true or populated and `return_against` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L352–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L352-L358) `<module>`; [pos_invoice.json L1538–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1538-L1544) `<module>`

---

<a id="e-acc-sinv-388"></a>

### E-ACC-SINV-388 · POS Invoice · Show set_posting_time

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `set_posting_time` when `docstatus` equals 0. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `docstatus` equals 0.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L313–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L313-L320) `<module>`

---

<a id="e-acc-sinv-389"></a>

### E-ACC-SINV-389 · POS Invoice · Show return_against

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `return_against` when `return_against` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `return_against` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L341–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L341-L351) `<module>`

---

<a id="e-acc-sinv-390"></a>

### E-ACC-SINV-390 · POS Invoice · Apply the section collapse condition to currency_and_price_list

`data-model` · trigger `client` · applies to POS Invoice · confidence high

The section is shown only when a customer (`customer`) is set. The POS Invoice Currency and Price List section (`currency_and_price_list`) is collapsible. Each time the form refreshes, the section is expanded when the currency (`currency`) is set and differs from the company currency and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L499–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L499-L506) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-391"></a>

### E-ACC-SINV-391 · POS Invoice · Show set_warehouse

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `set_warehouse` when `update_stock` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `update_stock` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L575–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L575-L582) `<module>`

---

<a id="e-acc-sinv-392"></a>

### E-ACC-SINV-392 · POS Invoice · Show last_scanned_warehouse

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `last_scanned_warehouse` when `last_scanned_warehouse` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `last_scanned_warehouse` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1597–1603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1597-L1603) `<module>`

---

<a id="e-acc-sinv-393"></a>

### E-ACC-SINV-393 · POS Invoice · Show packing_list

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `packing_list`, `packed_items` when `packed_items` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `packed_items` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L627–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L627-L642) `<module>`

---

<a id="e-acc-sinv-394"></a>

### E-ACC-SINV-394 · POS Invoice · Apply the section collapse condition to time_sheet_list

`data-model` · trigger `client` · applies to POS Invoice · confidence high

The POS Invoice Time Sheet List section (`time_sheet_list`) is collapsible. Each time the form refreshes, the section is expanded when `total_billing_amount` exceeds 0 and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L649–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L649-L655) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-395"></a>

### E-ACC-SINV-395 · POS Invoice · Apply the section collapse condition to section_break_49

`data-model` · trigger `client` · applies to POS Invoice · confidence high

The POS Invoice Additional Discount section (`section_break_49`) is collapsible. Each time the form refreshes, the section is expanded when the discount amount (`discount_amount`) is populated and not zero and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L876–882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L876-L882) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-acc-sinv-396"></a>

### E-ACC-SINV-396 · POS Invoice · Show coupon_code

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `coupon_code` when `coupon_code` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `coupon_code` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1523–1530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1523-L1530) `<module>`

---

<a id="e-acc-sinv-397"></a>

### E-ACC-SINV-397 · POS Invoice · Show payments_section

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `payments_section` when `is_pos` strictly equals 1 or `advances` and `advances.length` exceeds 0. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `is_pos` strictly equals 1 or `advances` and `advances.length` exceeds 0.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1087–1093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1087-L1093) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-398"></a>

### E-ACC-SINV-398 · POS Invoice · Show payments

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `payments` when `is_pos` strictly equals 1. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `is_pos` strictly equals 1.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1105–1112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1105-L1112) `<module>`

---

<a id="e-acc-sinv-399"></a>

### E-ACC-SINV-399 · POS Invoice · Show paid_amount

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `paid_amount` when `is_pos` is true or populated or `redeem_loyalty_points` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `is_pos` is true or populated or `redeem_loyalty_points` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1130–1141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1130-L1141) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-400"></a>

### E-ACC-SINV-400 · POS Invoice · Apply the section collapse condition to advances_section

`data-model` · trigger `client` · applies to POS Invoice · confidence high

The POS Invoice Advance Payments section (`advances_section`) is collapsible. Each time the form refreshes, the section is expanded when the advances table (`advances`) has rows and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1031–1040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1031-L1040) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-401"></a>

### E-ACC-SINV-401 · POS Invoice · Show get_advances

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `get_advances` when `allocate_advances_automatically` is false or empty. Otherwise the visibility condition is false.

**Conditions**

- `allocate_advances_automatically` is false or empty.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1047–1053](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1047-L1053) `<module>`

---

<a id="e-acc-sinv-402"></a>

### E-ACC-SINV-402 · POS Invoice · Show column_break4

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `column_break4` when `grand_total` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `grand_total` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1179–1187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1179-L1187) `<module>`

---

<a id="e-acc-sinv-403"></a>

### E-ACC-SINV-403 · POS Invoice · Apply the section collapse condition to column_break4

`data-model` · trigger `client` · applies to POS Invoice · confidence high

The POS Invoice Write Off section (`column_break4`) is shown only when `grand_total` is populated and not zero. It is collapsible. Each time the form refreshes, the section is expanded when the write-off amount (`write_off_amount`) is populated and not zero and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The grand total is populated and not zero, which controls visibility.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1179–1187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1179-L1187) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-404"></a>

### E-ACC-SINV-404 · POS Invoice · Lock write_off_amount

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, lock `write_off_amount` when `write_off_outstanding_amount_automatically` is true or populated. Otherwise this condition imposes no edit restriction.

**Conditions**

- `write_off_outstanding_amount_automatically` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1188–1196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1188-L1196) `<module>`

---

<a id="e-acc-sinv-405"></a>

### E-ACC-SINV-405 · POS Invoice · Show loyalty_points

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `loyalty_points`, `loyalty_amount`, `loyalty_redemption_account`, `loyalty_redemption_cost_center` when `redeem_loyalty_points` is true or populated. Otherwise the visibility condition is false. Points are integral and the amount is read-only in company currency. None of the four fields copies forward or explicitly allows submitted changes.

**Conditions**

- `redeem_loyalty_points` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L820–837](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L820-L837) `<module>`; [pos_invoice.json L860–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L860-L875) `<module>`

---

<a id="e-acc-sinv-406"></a>

### E-ACC-SINV-406 · POS Invoice · Apply the section collapse condition to payment_schedule_section

`data-model` · trigger `client` · applies to POS Invoice · confidence high

The shipped POS Invoice definition gives the section `payment_schedule_section` a collapse expression (true when both `is_pos` and `is_return` are unset) but does not mark the section collapsible. The form applies collapse expressions only to collapsible sections, so this expression has no effect and the section is never collapsed by it.

**Conditions**

- The section has no collapsible flag.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1063–1068](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1063-L1068) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-407"></a>

### E-ACC-SINV-407 · POS Invoice · Show payment_terms_template

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `payment_terms_template`, `payment_schedule` when `is_pos` is false or empty and `is_return` is false or empty. Otherwise the visibility condition is false.

**Conditions**

- `is_pos` is false or empty and `is_return` is false or empty.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1069–1086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1069-L1086) `<module>`

---

<a id="e-acc-sinv-408"></a>

### E-ACC-SINV-408 · POS Invoice · Apply the section collapse condition to terms_section_break

`data-model` · trigger `client` · applies to POS Invoice · confidence high

The shipped POS Invoice definition gives the section `terms_section_break` a collapse expression (true when `terms` is populated) but does not mark the section collapsible. The form applies collapse expressions only to collapsible sections, so this expression has no effect and the section is never collapsed by it.

**Conditions**

- The section has no collapsible flag.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1232–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1232-L1238) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-409"></a>

### E-ACC-SINV-409 · POS Invoice · Apply the section collapse condition to customer_po_details

`data-model` · trigger `client` · applies to POS Invoice · confidence high

The POS Invoice Customer PO Details section (`customer_po_details`) is collapsible. Each time the form refreshes, the section is expanded when the customer purchase order number (`po_no`) is populated and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L385–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L385-L391) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-410"></a>

### E-ACC-SINV-410 · POS Invoice · Apply the section collapse condition to sales_team_section_break

`data-model` · trigger `client` · applies to POS Invoice · confidence high

The POS Invoice Commission section (`sales_team_section_break`) is collapsible. Each time the form refreshes, the section is expanded when `sales_partner` is populated and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1404–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1404-L1413) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-411"></a>

### E-ACC-SINV-411 · POS Invoice · Apply the section collapse condition to section_break2

`data-model` · trigger `client` · applies to POS Invoice · confidence high

The POS Invoice Sales Team section (`section_break2`) is collapsible. Each time the form refreshes, the section is expanded when the sales team table (`sales_team`) has rows and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1447–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1447-L1454) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-412"></a>

### E-ACC-SINV-412 · POS Invoice · Show update_auto_repeat_reference

`data-model` · trigger `client` · applies to POS Invoice · confidence high

On the POS Invoice form, show `update_auto_repeat_reference` when `auto_repeat` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `auto_repeat` is true or populated.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L1496–1502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1496-L1502) `<module>`

---

<a id="e-acc-sinv-413"></a>

### E-ACC-SINV-413 · POS Invoice · initial values

`defaulting` · trigger `before_insert` · applies to POS Invoice · confidence high

The POS Invoice schema defines initial values. Initialize `is_return`, `set_posting_time`, `update_billed_amount_in_sales_order`, `ignore_pricing_rule`, `update_stock`, `total_billing_amount`, `redeem_loyalty_points`, `allocate_advances_automatically`, `write_off_outstanding_amount_automatically`, `group_same_items`, `is_discounted` to `0`. Initialize `is_pos`, `update_billed_amount_in_delivery_note` to `1`. Initialize `posting_date` to `Today`. Initialize `posting_time` to `Now`. Initialize `apply_discount_on` to `Grand Total`. Initialize `status` to `Draft`. Initialize `is_opening` to `No`.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L247–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L247-L257) `<module>`; [pos_invoice.json L266–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L266-L273) `<module>`; [pos_invoice.json L291–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L291-L320) `<module>`; [pos_invoice.json L352–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L352-L358) `<module>`; [pos_invoice.json L561–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L561-L569) `<module>`; [pos_invoice.json L590–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L590-L598) `<module>`; [pos_invoice.json L663–671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L663-L671) `<module>`; [pos_invoice.json L838–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L838-L845) `<module>`; [pos_invoice.json L883–890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L883-L890) `<module>`; [pos_invoice.json L1041–1046](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1041-L1046) `<module>`; [pos_invoice.json L1206–1213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1206-L1213) `<module>`; [pos_invoice.json L1271–1278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1271-L1278) `<module>`; [pos_invoice.json L1325–1332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1325-L1332) `<module>`; [pos_invoice.json L1338–1348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1338-L1348) `<module>`; [pos_invoice.json L1379–1388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1379-L1388) `<module>`; [pos_invoice.json L1538–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1538-L1544) `<module>`

---

<a id="e-acc-sinv-414"></a>

### E-ACC-SINV-414 · POS Invoice · linked defaults

`defaulting` · trigger `client, validate` · applies to POS Invoice · confidence high

The POS Invoice schema defines linked defaults. Populate `customer_name` from `customer.customer_name`. Populate `loyalty_program` from `customer.loyalty_program`. The server applies the same fetches when a document with the link filled is saved or submitted: on a new or unsubmitted record the fetched values replace what was entered, except that a field marked to fetch only when empty keeps an existing value; on a submitted record only fields allowed to change after submission are refreshed.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L228–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L228-L239) `<module>`; [pos_invoice.json L850–859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L850-L859) `<module>`; [document.py L3173–3175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3173-L3175) `Document.get_invalid_links`; [document.py L3203–3210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3203-L3210) `Document._get_link_values_to_fetch`

---

<a id="e-acc-sinv-415"></a>

### E-ACC-SINV-415 · POS Invoice · changes after submission

`data-model` · trigger `validate` · applies to POS Invoice · confidence high

The POS Invoice schema defines changes after submission. The schema permits post-submission updates to `po_no`, `po_date`, `letter_head`, `group_same_items`, `select_print_heading`, `sales_team`, `from_date`, `to_date`, `auto_repeat`, `update_auto_repeat_reference`, `consolidated_invoice`, `title` subject to access and validation.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L392–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L392-L399) `<module>`; [pos_invoice.json L404–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L404-L409) `<module>`; [pos_invoice.json L1261–1278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1261-L1278) `<module>`; [pos_invoice.json L1290–1301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1290-L1301) `<module>`; [pos_invoice.json L1455–1464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1455-L1464) `<module>`; [pos_invoice.json L1470–1502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1470-L1502) `<module>`; [pos_invoice.json L1514–1522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1514-L1522) `<module>`; [pos_invoice.json L1628–1635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1628-L1635) `<module>`

---

<a id="e-acc-sinv-416"></a>

### E-ACC-SINV-416 · POS Invoice · field precision

`data-model` · trigger `validate` · applies to POS Invoice · confidence high

The POS Invoice schema defines field precision. Use 9 decimal places for `conversion_rate`, `plc_conversion_rate`.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L517–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L517-L527) `<module>`; [pos_invoice.json L552–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L552-L560) `<module>`

---

<a id="e-acc-sinv-417"></a>

### E-ACC-SINV-417 · POS Invoice · copy exclusions

`data-model` · trigger `validate` · applies to POS Invoice · confidence high

The POS Invoice schema defines copy exclusions. Omit `naming_series`, `is_return`, `posting_date`, `posting_time`, `due_date`, `amended_from`, `return_against`, `po_no`, `ignore_pricing_rule`, `other_charges_calculation`, `loyalty_points`, `loyalty_amount`, `redeem_loyalty_points`, `loyalty_program`, `loyalty_redemption_account`, `loyalty_redemption_cost_center`, `base_rounding_adjustment`, `rounding_adjustment`, `outstanding_amount`, `payment_terms_template`, `payment_schedule`, `base_paid_amount`, `paid_amount`, `base_change_amount`, `change_amount`, `write_off_amount`, `base_write_off_amount`, `select_print_heading`, `is_discounted`, `status`, `party_account_currency`, `remarks`, `from_date`, `to_date`, `auto_repeat`, `against_income_account`, `consolidated_invoice`, `item_wise_tax_details`, `title` when copying the document.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L203–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L203-L215) `<module>`; [pos_invoice.json L266–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L266-L273) `<module>`; [pos_invoice.json L291–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L291-L312) `<module>`; [pos_invoice.json L321–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L321-L351) `<module>`; [pos_invoice.json L392–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L392-L399) `<module>`; [pos_invoice.json L561–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L561-L569) `<module>`; [pos_invoice.json L779–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L779-L787) `<module>`; [pos_invoice.json L820–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L820-L845) `<module>`; [pos_invoice.json L850–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L850-L875) `<module>`; [pos_invoice.json L934–942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L934-L942) `<module>`; [pos_invoice.json L982–990](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L982-L990) `<module>`; [pos_invoice.json L1020–1030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1020-L1030) `<module>`; [pos_invoice.json L1069–1086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1069-L1086) `<module>`; [pos_invoice.json L1117–1125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1117-L1125) `<module>`; [pos_invoice.json L1130–1141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1130-L1141) `<module>`; [pos_invoice.json L1148–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1148-L1157) `<module>`; [pos_invoice.json L1162–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1162-L1170) `<module>`; [pos_invoice.json L1188–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1188-L1205) `<module>`; [pos_invoice.json L1290–1301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1290-L1301) `<module>`; [pos_invoice.json L1325–1332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1325-L1332) `<module>`; [pos_invoice.json L1338–1348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1338-L1348) `<module>`; [pos_invoice.json L1369–1378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1369-L1378) `<module>`; [pos_invoice.json L1395–1403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1395-L1403) `<module>`; [pos_invoice.json L1470–1495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1470-L1495) `<module>`; [pos_invoice.json L1503–1522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1503-L1522) `<module>`; [pos_invoice.json L1604–1612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1604-L1612) `<module>`; [pos_invoice.json L1628–1635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1628-L1635) `<module>`

---

<a id="e-acc-sinv-418"></a>

### E-ACC-SINV-418 · POS Invoice · link permission exceptions

`permission` · trigger `validate` · applies to POS Invoice · confidence high

The POS Invoice schema defines link permission exceptions. Skip user permission filtering for `amended_from`.

**Evidence** [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L329–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L329-L340) `<module>`

---

<a id="e-acc-sinv-419"></a>

### E-ACC-SINV-419 · POS Invoice Item · record structure

`data-model` · trigger `validate` · applies to POS Invoice Item · confidence high

POS Invoice Item is a child table. The schema always marks the following fields as required — `item_name`, `uom`, `conversion_factor`, `rate`, `amount`, `base_rate`, `base_amount`, `income_account`, `cost_center`.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L3-L3) `<module>`; [pos_invoice_item.json L112–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L112-L258) `<module>`; [pos_invoice_item.json L259–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L259-L407) `<module>`; [pos_invoice_item.json L408–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L408-L555) `<module>`; [pos_invoice_item.json L556–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L556-L695) `<module>`; [pos_invoice_item.json L696–840](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L696-L840) `<module>`; [pos_invoice_item.json L841–883](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L841-L883) `<module>`; [pos_invoice_item.json L888–888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L888-L888) `<module>`; [pos_invoice_item.json L893–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L893-L894) `<module>`

---

<a id="e-acc-sinv-420"></a>

### E-ACC-SINV-420 · POS Invoice Item · document identifier

`naming` · trigger `autoname` · applies to POS Invoice Item · confidence high

Use a random hash name for each child record. The schema declares no business numbering series for the item.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L3-L3) `<module>`; [pos_invoice_item.json L883–883](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L883-L883) `<module>`; [pos_invoice_item.json L888–888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L888-L888) `<module>`; [pos_invoice_item.json L893–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L893-L894) `<module>`

---

<a id="e-acc-sinv-421"></a>

### E-ACC-SINV-421 · POS Invoice Item · Show has_item_scanned

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `has_item_scanned` when `barcode` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `barcode` is true or populated.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L833–840](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L833-L840) `<module>`

---

<a id="e-acc-sinv-422"></a>

### E-ACC-SINV-422 · POS Invoice Item · Show margin_type

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

Use price list rate as the visibility dependency for margin type and both discount inputs. Margin type allows blank, percentage or amount. Discount percentage has precision two and discount amount uses document currency.

**Conditions**

- A truthy list rate controls visibility of all three inputs.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L285–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L285-L292) `<module>`; [pos_invoice_item.json L313–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L313-L329) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-423"></a>

### E-ACC-SINV-423 · POS Invoice Item · Show margin_rate_or_amount

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `margin_rate_or_amount` when `margin_type` is true or populated and `price_list_rate` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `margin_type` is true or populated and `price_list_rate` is true or populated.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L293–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L293-L299) `<module>`

---

<a id="e-acc-sinv-424"></a>

### E-ACC-SINV-424 · POS Invoice Item · Show rate_with_margin

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `rate_with_margin`, `base_rate_with_margin` when `margin_type` is true or populated and `price_list_rate` is true or populated and `margin_rate_or_amount` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `margin_type` is true or populated and `price_list_rate` is true or populated and `margin_rate_or_amount` is true or populated.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L300–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L300-L308) `<module>`; [pos_invoice_item.json L330–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L330-L338) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-sinv-425"></a>

### E-ACC-SINV-425 · POS Invoice Item · Apply the section collapse condition to drop_ship

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

The POS Invoice Item Drop Ship section (`drop_ship`) is collapsible. Each time the form refreshes, the section is expanded when `delivered_by_supplier` equals 1 and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L456–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L456-L462) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-426"></a>

### E-ACC-SINV-426 · POS Invoice Item · Show finance_book

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `finance_book` when `asset` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `asset` is true or populated.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L506–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L506-L512) `<module>`

---

<a id="e-acc-sinv-427"></a>

### E-ACC-SINV-427 · POS Invoice Item · Show deferred_revenue_account

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `deferred_revenue_account`, `service_stop_date`, `service_start_date`, `service_end_date` when `enable_deferred_revenue` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `enable_deferred_revenue` is true or populated.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L531–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L531-L545) `<module>`; [pos_invoice_item.json L556–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L556-L569) `<module>`

---

<a id="e-acc-sinv-428"></a>

### E-ACC-SINV-428 · POS Invoice Item · Apply the section collapse condition to warehouse_and_reference

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

The POS Invoice Item Stock Details section (`warehouse_and_reference`) is collapsible. Each time the form refreshes, the section is expanded when `serial_no` or `batch_no` is populated and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L602–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L602-L608) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-429"></a>

### E-ACC-SINV-429 · POS Invoice Item · Show quality_inspection

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `quality_inspection` when `__islocal` is false or empty. Otherwise the visibility condition is false.

**Conditions**

- `__islocal` is false or empty.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L629–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L629-L635) `<module>`

---

<a id="e-acc-sinv-430"></a>

### E-ACC-SINV-430 · POS Invoice Item · Show serial_and_batch_bundle

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `serial_and_batch_bundle` when `use_serial_batch_fields` strictly equals 0 or `serial_and_batch_bundle`. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `use_serial_batch_fields` strictly equals 0 or `serial_and_batch_bundle`.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L841–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L841-L849) `<module>`

---

<a id="e-acc-sinv-431"></a>

### E-ACC-SINV-431 · POS Invoice Item · Show incoming_rate

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `incoming_rate` when parent `is_return` is true or populated and parent `update_stock` is true or populated and parent `return_against` is false or empty. Otherwise the visibility condition is false.

**Conditions**

- Parent `is_return` is true or populated and parent `update_stock` is true or populated and parent `return_against` is false or empty.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L648–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L648-L657) `<module>`

---

<a id="e-acc-sinv-432"></a>

### E-ACC-SINV-432 · POS Invoice Item · Show section_break_tlhi

`data-model` · trigger `client` · applies to POS Invoice Item · confidence high

On the POS Invoice Item form, show `section_break_tlhi`, `serial_no`, `batch_no` when `use_serial_batch_fields` strictly equals 1. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `use_serial_batch_fields` strictly equals 1.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L636–643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L636-L643) `<module>`; [pos_invoice_item.json L666–674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L666-L674) `<module>`; [pos_invoice_item.json L856–860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L856-L860) `<module>`

---

<a id="e-acc-sinv-433"></a>

### E-ACC-SINV-433 · POS Invoice Item · initial values

`defaulting` · trigger `before_insert` · applies to POS Invoice Item · confidence high

The POS Invoice Item schema defines initial values. Initialize `is_free_item`, `delivered_by_supplier`, `is_fixed_asset`, `enable_deferred_revenue`, `allow_zero_valuation_rate`, `page_break`, `grant_commission`, `has_item_scanned`, `use_serial_batch_fields`, `mapped_additional_discount_amount` to `0`. Initialize `cost_center` to `:Company`.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L408–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L408-L415) `<module>`; [pos_invoice_item.json L463–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L463-L470) `<module>`; [pos_invoice_item.json L489–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L489-L498) `<module>`; [pos_invoice_item.json L546–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L546-L551) `<module>`; [pos_invoice_item.json L658–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L658-L665) `<module>`; [pos_invoice_item.json L779–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L779-L791) `<module>`; [pos_invoice_item.json L800–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L800-L809) `<module>`; [pos_invoice_item.json L825–840](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L825-L840) `<module>`; [pos_invoice_item.json L850–855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L850-L855) `<module>`; [pos_invoice_item.json L871–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L871-L881) `<module>`

---

<a id="e-acc-sinv-434"></a>

### E-ACC-SINV-434 · POS Invoice Item · linked defaults

`defaulting` · trigger `client, validate` · applies to POS Invoice Item · confidence high

The POS Invoice Item schema defines linked defaults. Populate `image` from `item_code.image`. Populate `grant_commission` from `item_code.grant_commission`. The server applies the same fetches when a document with the link filled is saved or submitted: on a new or unsubmitted record the fetched values replace what was entered, except that a field marked to fetch only when empty keeps an existing value; on a submitted record only fields allowed to change after submission are refreshed.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L193–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L193-L199) `<module>`; [pos_invoice_item.json L825–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L825-L832) `<module>`; [document.py L3173–3175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3173-L3175) `Document.get_invalid_links`; [document.py L3203–3210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3203-L3210) `Document._get_link_values_to_fetch`

---

<a id="e-acc-sinv-435"></a>

### E-ACC-SINV-435 · POS Invoice Item · changes after submission

`data-model` · trigger `validate` · applies to POS Invoice Item · confidence high

The POS Invoice Item schema defines changes after submission. The schema permits post-submission updates to `service_stop_date`, `actual_batch_qty`, `actual_qty`, `page_break` subject to access and validation.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L538–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L538-L545) `<module>`; [pos_invoice_item.json L685–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L685-L705) `<module>`; [pos_invoice_item.json L800–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L800-L809) `<module>`

---

<a id="e-acc-sinv-436"></a>

### E-ACC-SINV-436 · POS Invoice Item · lower bounds

`data-model` · trigger `validate` · applies to POS Invoice Item · confidence high

The POS Invoice Item schema defines lower bounds. Require a nonnegative value for `incoming_rate`.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L648–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L648-L657) `<module>`

---

<a id="e-acc-sinv-437"></a>

### E-ACC-SINV-437 · POS Invoice Item · field precision

`data-model` · trigger `validate` · applies to POS Invoice Item · confidence high

The POS Invoice Item schema defines field precision. Use 2 decimal places for `discount_percentage`. Use 9 decimal places for `conversion_factor`, `mapped_additional_discount_amount`.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L239–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L239-L246) `<module>`; [pos_invoice_item.json L313–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L313-L322) `<module>`; [pos_invoice_item.json L871–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L871-L881) `<module>`

---

<a id="e-acc-sinv-438"></a>

### E-ACC-SINV-438 · POS Invoice Item · copy exclusions

`data-model` · trigger `validate` · applies to POS Invoice Item · confidence high

The POS Invoice Item schema defines copy exclusions. Omit `stock_qty`, `is_fixed_asset`, `asset`, `service_stop_date`, `service_start_date`, `service_end_date`, `target_warehouse`, `incoming_rate`, `allow_zero_valuation_rate`, `actual_batch_qty`, `sales_order`, `so_detail`, `delivery_note`, `dn_detail`, `page_break`, `pos_invoice_item`, `serial_and_batch_bundle` when copying the document.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L247–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L247-L254) `<module>`; [pos_invoice_item.json L489–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L489-L505) `<module>`; [pos_invoice_item.json L538–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L538-L545) `<module>`; [pos_invoice_item.json L556–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L556-L569) `<module>`; [pos_invoice_item.json L619–628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L619-L628) `<module>`; [pos_invoice_item.json L648–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L648-L665) `<module>`; [pos_invoice_item.json L685–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L685-L695) `<module>`; [pos_invoice_item.json L712–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L712-L735) `<module>`; [pos_invoice_item.json L740–763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L740-L763) `<module>`; [pos_invoice_item.json L800–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L800-L809) `<module>`; [pos_invoice_item.json L816–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L816-L824) `<module>`; [pos_invoice_item.json L841–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L841-L849) `<module>`

---

<a id="e-acc-sinv-439"></a>

### E-ACC-SINV-439 · POS Invoice Item · link permission exceptions

`permission` · trigger `validate` · applies to POS Invoice Item · confidence high

The POS Invoice Item schema defines link permission exceptions. Skip user permission filtering for `target_warehouse`, `pos_invoice_item`.

**Evidence** [pos_invoice_item.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.py#L9-L10) `<module>`; [pos_invoice_item.json L619–628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L619-L628) `<module>`; [pos_invoice_item.json L816–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_item/pos_invoice_item.json#L816-L824) `<module>`

---

<a id="e-acc-sinv-440"></a>

### E-ACC-SINV-440 · POS Invoice Merge Log · record structure

`data-model` · trigger `validate` · applies to POS Invoice Merge Log · confidence high

POS Invoice Merge Log is a submittable document. The schema always marks the following fields as required — `posting_date`, `customer`, `pos_invoices`, `merge_invoices_based_on`, `posting_time`, `company`. Change tracking is enabled. The definition declares no naming expression.

**Evidence** [pos_invoice_merge_log.py L24–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L24-L25) `<module>`; [pos_invoice_merge_log.json L26–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L26-L128) `<module>`; [pos_invoice_merge_log.json L132–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L132-L132) `<module>`; [pos_invoice_merge_log.json L137–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L137-L137) `<module>`; [pos_invoice_merge_log.json L196–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L196-L199) `<module>`

---

<a id="e-acc-sinv-441"></a>

### E-ACC-SINV-441 · POS Invoice Merge Log · declared role grants

`permission` · trigger `permission` · applies to POS Invoice Merge Log · confidence high

System Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level. Sales Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level. Sales User has create, delete, email, export, print, read, report, share, write rights at the default level. Administrator has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level. No role is granted the amend right at any level.

**Conditions**

- System Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level.
- Sales Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level.
- Sales User has create, delete, email, export, print, read, report, share, write rights at the default level.
- Administrator has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level.

**Evidence** [pos_invoice_merge_log.py L24–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L24-L25) `<module>`; [pos_invoice_merge_log.json L139–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L139-L194) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-442"></a>

### E-ACC-SINV-442 · POS Invoice Merge Log · Show customer_group

`data-model` · trigger `client` · applies to POS Invoice Merge Log · confidence high

On the POS Invoice Merge Log form, show `customer_group` when `merge_invoices_based_on` equals 'Customer Group'. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `merge_invoices_based_on` equals 'Customer Group'.

**Evidence** [pos_invoice_merge_log.py L24–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L24-L25) `<module>`; [pos_invoice_merge_log.json L104–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L104-L111) `<module>`

---

<a id="e-acc-sinv-443"></a>

### E-ACC-SINV-443 · POS Invoice Merge Log · Require customer_group

`data-model` · trigger `client` · applies to POS Invoice Merge Log · confidence high

On the POS Invoice Merge Log form, require `customer_group` when `merge_invoices_based_on` equals 'Customer Group'. Otherwise this condition imposes no requirement.

**Conditions**

- The form evaluates `merge_invoices_based_on` equals 'Customer Group'.

**Evidence** [pos_invoice_merge_log.py L24–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L24-L25) `<module>`; [pos_invoice_merge_log.json L104–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L104-L111) `<module>`

---

<a id="e-acc-sinv-444"></a>

### E-ACC-SINV-444 · POS Invoice Merge Log · changes after submission

`data-model` · trigger `validate` · applies to POS Invoice Merge Log · confidence high

The POS Invoice Merge Log schema defines changes after submission. The schema permits post-submission updates to `consolidated_invoice`, `consolidated_credit_note` subject to access and validation.

**Evidence** [pos_invoice_merge_log.py L24–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L24-L25) `<module>`; [pos_invoice_merge_log.json L67–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L67-L74) `<module>`; [pos_invoice_merge_log.json L79–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L79-L86) `<module>`

---

<a id="e-acc-sinv-445"></a>

### E-ACC-SINV-445 · POS Invoice Merge Log · copy exclusions

`data-model` · trigger `validate` · applies to POS Invoice Merge Log · confidence high

The POS Invoice Merge Log schema defines copy exclusions. Omit `amended_from`, `posting_time` when copying the document.

**Evidence** [pos_invoice_merge_log.py L24–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L24-L25) `<module>`; [pos_invoice_merge_log.json L58–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L58-L66) `<module>`; [pos_invoice_merge_log.json L112–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.json#L112-L118) `<module>`

---

<a id="e-acc-sinv-446"></a>

### E-ACC-SINV-446 · POS Invoice Reference · record structure

`data-model` · trigger `validate` · applies to POS Invoice Reference · confidence high

POS Invoice Reference is a child table. The schema always marks the following fields as required — `pos_invoice`, `customer`, `posting_date`, `grand_total`. Change tracking is enabled.

**Evidence** [pos_invoice_reference.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.py#L9-L10) `<module>`; [pos_invoice_reference.json L17–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.json#L17-L71) `<module>`; [pos_invoice_reference.json L76–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.json#L76-L76) `<module>`; [pos_invoice_reference.json L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.json#L80-L83) `<module>`

---

<a id="e-acc-sinv-447"></a>

### E-ACC-SINV-447 · POS Invoice Reference · initial values

`defaulting` · trigger `before_insert` · applies to POS Invoice Reference · confidence high

The POS Invoice Reference schema defines initial values. Initialize `is_return` to `0`.

**Evidence** [pos_invoice_reference.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.py#L9-L10) `<module>`; [pos_invoice_reference.json L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.json#L54-L61) `<module>`

---

<a id="e-acc-sinv-448"></a>

### E-ACC-SINV-448 · POS Invoice Reference · linked defaults

`defaulting` · trigger `client, validate` · applies to POS Invoice Reference · confidence high

The POS Invoice Reference schema defines linked defaults. Populate `customer` from `pos_invoice.customer`. Populate `posting_date` from `pos_invoice.posting_date`. Populate `grand_total` from `pos_invoice.grand_total`. Populate `is_return` from `pos_invoice.is_return`. Populate `return_against` from `pos_invoice.return_against`. The server applies the same fetches when a document with the link filled is saved or submitted: on a new or unsubmitted record the fetched values replace what was entered, except that a field marked to fetch only when empty keeps an existing value; on a submitted record only fields allowed to change after submission are refreshed.

**Evidence** [pos_invoice_reference.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.py#L9-L10) `<module>`; [pos_invoice_reference.json L29–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_reference/pos_invoice_reference.json#L29-L69) `<module>`; [document.py L3173–3175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3173-L3175) `Document.get_invalid_links`; [document.py L3203–3210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3203-L3210) `Document._get_link_values_to_fetch`

---

<a id="e-acc-sinv-449"></a>

### E-ACC-SINV-449 · POS Item Group · record structure

`data-model` · trigger `validate` · applies to POS Item Group · confidence high

POS Item Group is a child table. The schema always marks the following fields as required — `item_group`.

**Evidence** [pos_item_group.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_item_group/pos_item_group.py#L8-L9) `<module>`; [pos_item_group.json L11–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_item_group/pos_item_group.json#L11-L20) `<module>`; [pos_item_group.json L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_item_group/pos_item_group.json#L25-L25) `<module>`; [pos_item_group.json L29–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_item_group/pos_item_group.json#L29-L30) `<module>`

---

<a id="e-acc-sinv-450"></a>

### E-ACC-SINV-450 · POS Opening Entry · record structure

`data-model` · trigger `validate` · applies to POS Opening Entry · confidence high

Follow the POS-OPE prefix with the year and a zero-padded five-place counter. Require start, posting date, company, profile, cashier and opening balances. Default posting to today, manual posting-date selection off and status Draft. End date, amendment origin, status and closing reference are read-only, with the latter two allowing submitted updates. Enable submission and change tracking.

**Evidence** [pos_opening_entry.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L12-L13) `<module>`; [pos_opening_entry.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L3-L3) `<module>`; [pos_opening_entry.json L28–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L28-L134) `<module>`; [pos_opening_entry.json L139–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L139-L139) `<module>`; [pos_opening_entry.json L184–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L184-L187) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-452"></a>

### E-ACC-SINV-452 · POS Opening Entry · declared role grants

`permission` · trigger `permission` · applies to POS Opening Entry · confidence high

System Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level. Sales Manager has cancel, create, email, export, print, read, report, share, submit, write rights at the default level. Administrator has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level. No role is granted the amend right at any level, although the definition carries an `amended_from` field.

**Conditions**

- System Manager has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level.
- Sales Manager has cancel, create, email, export, print, read, report, share, submit, write rights at the default level.
- Administrator has cancel, create, delete, email, export, print, read, report, share, submit, write rights at the default level.

**Evidence** [pos_opening_entry.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L12-L13) `<module>`; [pos_opening_entry.json L141–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L141-L183) `<module>`; [pos_opening_entry.json L89–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L89-L92) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-453"></a>

### E-ACC-SINV-453 · POS Opening Entry · initial values

`defaulting` · trigger `before_insert` · applies to POS Opening Entry · confidence high

The POS Opening Entry schema defines initial values. Initialize `set_posting_date` to `0`. Initialize `posting_date` to `Today`. Initialize `status` to `Draft`.

**Evidence** [pos_opening_entry.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L12-L13) `<module>`; [pos_opening_entry.json L46–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L46-L53) `<module>`; [pos_opening_entry.json L98–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L98-L113) `<module>`

---

<a id="e-acc-sinv-454"></a>

### E-ACC-SINV-454 · POS Opening Entry · changes after submission

`data-model` · trigger `validate` · applies to POS Opening Entry · confidence high

The POS Opening Entry schema defines changes after submission. The schema permits post-submission updates to `status`, `pos_closing_entry` subject to access and validation.

**Evidence** [pos_opening_entry.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L12-L13) `<module>`; [pos_opening_entry.json L104–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L104-L120) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-sinv-455"></a>

### E-ACC-SINV-455 · POS Opening Entry · copy exclusions

`data-model` · trigger `validate` · applies to POS Opening Entry · confidence high

The POS Opening Entry schema defines copy exclusions. Omit `amended_from` when copying the document.

**Evidence** [pos_opening_entry.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L12-L13) `<module>`; [pos_opening_entry.json L89–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.json#L89-L97) `<module>`

---

<a id="e-acc-sinv-456"></a>

### E-ACC-SINV-456 · POS Opening Entry Detail · record structure

`data-model` · trigger `validate` · applies to POS Opening Entry Detail · confidence high

POS Opening Entry Detail is a child table. The schema always marks the following fields as required — `mode_of_payment`, `opening_amount`. Change tracking is enabled.

**Evidence** [pos_opening_entry_detail.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry_detail/pos_opening_entry_detail.py#L9-L10) `<module>`; [pos_opening_entry_detail.json L12–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry_detail/pos_opening_entry_detail.json#L12-L30) `<module>`; [pos_opening_entry_detail.json L35–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry_detail/pos_opening_entry_detail.json#L35-L35) `<module>`; [pos_opening_entry_detail.json L39–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry_detail/pos_opening_entry_detail.json#L39-L42) `<module>`

---

<a id="e-acc-sinv-457"></a>

### E-ACC-SINV-457 · POS Opening Entry Detail · initial values

`defaulting` · trigger `before_insert` · applies to POS Opening Entry Detail · confidence high

The POS Opening Entry Detail schema defines initial values. Initialize `opening_amount` to `0`.

**Evidence** [pos_opening_entry_detail.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry_detail/pos_opening_entry_detail.py#L9-L10) `<module>`; [pos_opening_entry_detail.json L20–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry_detail/pos_opening_entry_detail.json#L20-L28) `<module>`

---

<a id="e-acc-sinv-458"></a>

### E-ACC-SINV-458 · POS Payment Method · record structure

`data-model` · trigger `validate` · applies to POS Payment Method · confidence high

POS Payment Method is a child table. The schema always marks the following fields as required — `mode_of_payment`.

**Evidence** [pos_payment_method.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.py#L9-L10) `<module>`; [pos_payment_method.json L13–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.json#L13-L38) `<module>`; [pos_payment_method.json L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.json#L43-L43) `<module>`; [pos_payment_method.json L47–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.json#L47-L48) `<module>`

---

<a id="e-acc-sinv-459"></a>

### E-ACC-SINV-459 · POS Payment Method · Show default

`data-model` · trigger `client` · applies to POS Payment Method · confidence high

On the POS Payment Method form, show `default` when parent `doctype` equals `POS Profile`. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates parent `doctype` equals `POS Profile`.

**Evidence** [pos_payment_method.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.py#L9-L10) `<module>`; [pos_payment_method.json L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.json#L13-L20) `<module>`

---

<a id="e-acc-sinv-460"></a>

### E-ACC-SINV-460 · POS Payment Method · initial values

`defaulting` · trigger `before_insert` · applies to POS Payment Method · confidence high

The POS Payment Method schema defines initial values. Initialize `default`, `allow_in_returns` to `0`.

**Evidence** [pos_payment_method.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.py#L9-L10) `<module>`; [pos_payment_method.json L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.json#L13-L20) `<module>`; [pos_payment_method.json L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_payment_method/pos_payment_method.json#L29-L35) `<module>`

---

<a id="e-acc-sinv-461"></a>

### E-ACC-SINV-461 · POS Profile · record structure

`data-model` · trigger `validate` · applies to POS Profile · confidence high

POS Profile is a standalone non-submittable document. The schema always marks the following fields as required — `company`, `payments`, `currency`, `write_off_account`, `write_off_cost_center`, `warehouse`, `write_off_limit`. Renaming is allowed.

**Evidence** [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`; [pos_profile.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L3-L4) `<module>`; [pos_profile.json L89–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L89-L234) `<module>`; [pos_profile.json L235–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L235-L380) `<module>`; [pos_profile.json L381–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L381-L525) `<module>`; [pos_profile.json L526–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L526-L547) `<module>`; [pos_profile.json L578–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L578-L578) `<module>`; [pos_profile.json L606–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L606-L607) `<module>`

---

<a id="e-acc-sinv-462"></a>

### E-ACC-SINV-462 · POS Profile · document identifier

`naming` · trigger `autoname` · applies to POS Profile · confidence high

The user supplies the record name. The schema also permits renaming after creation.

**Evidence** [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`; [pos_profile.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L3-L4) `<module>`; [pos_profile.json L578–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L578-L578) `<module>`; [pos_profile.json L606–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L606-L607) `<module>`

---

<a id="e-acc-sinv-463"></a>

### E-ACC-SINV-463 · POS Profile · declared role grants

`permission` · trigger `permission` · applies to POS Profile · confidence high

Accounts Manager has create, delete, email, print, read, report, share, write rights at the default level. Accounts User has email, print, read, report rights at the default level. Sales Manager has select rights at the default level.

**Conditions**

- Accounts Manager has create, delete, email, print, read, report, share, write rights at the default level.
- Accounts User has email, print, read, report rights at the default level.
- Sales Manager has select rights at the default level.

**Evidence** [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`; [pos_profile.json L581–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L581-L604) `<module>`

---

<a id="e-acc-sinv-464"></a>

### E-ACC-SINV-464 · POS Profile · Show warehouse

`data-model` · trigger `client` · applies to POS Profile · confidence high

On the POS Profile form, show `warehouse` when `update_stock` is true or populated. Otherwise the visibility condition is false. The hidden, read-only stock flag defaults on. The warehouse field has an unconditional required flag.

**Conditions**

- `update_stock` is true or populated.

**Evidence** [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`; [pos_profile.json L318–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L318-L327) `<module>`; [pos_profile.json L334–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L334-L341) `<module>`

---

<a id="e-acc-sinv-465"></a>

### E-ACC-SINV-465 · POS Profile · initial values

`defaulting` · trigger `before_insert` · applies to POS Profile · confidence high

The POS Profile schema defines initial values. Initialize `disabled`, `ignore_pricing_rule`, `hide_unavailable_items`, `hide_images`, `auto_add_item_to_cart`, `allow_rate_change`, `allow_discount_change`, `validate_stock_on_save`, `disable_rounded_total`, `print_receipt_on_order_complete`, `allow_partial_payment` to `0`. Initialize `update_stock`, `write_off_limit`, `set_grand_total_to_default_mop` to `1`. Initialize `apply_discount_on` to `Grand Total`. Initialize `action_on_new_invoice` to `Always Ask`.

**Evidence** [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`; [pos_profile.json L89–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L89-L94) `<module>`; [pos_profile.json L290–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L290-L296) `<module>`; [pos_profile.json L328–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L328-L371) `<module>`; [pos_profile.json L381–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L381-L401) `<module>`; [pos_profile.json L423–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L423-L428) `<module>`; [pos_profile.json L437–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L437-L456) `<module>`

---

<a id="e-acc-sinv-466"></a>

### E-ACC-SINV-466 · POS Profile · linked defaults

`defaulting` · trigger `client, validate` · applies to POS Profile · confidence high

The POS Profile schema defines linked defaults. Populate `country` from `company.country`. The server applies the same fetches when a document with the link filled is saved or submitted: on a new or unsubmitted record the fetched values replace what was entered, except that a field marked to fetch only when empty keeps an existing value; on a submitted record only fields allowed to change after submission are refreshed.

**Evidence** [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`; [pos_profile.json L114–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L114-L119) `<module>`; [document.py L3173–3175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3173-L3175) `Document.get_invalid_links`; [document.py L3203–3210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3203-L3210) `Document._get_link_values_to_fetch`

---

<a id="e-acc-sinv-467"></a>

### E-ACC-SINV-467 · Printing field flags on a non-submittable profile

`data-model` · trigger `validate` · applies to POS Profile · confidence high

The schema marks letter head and print heading as allowable submitted updates. POS Profile itself is not declared submittable, so these flags do not establish a normal post-submission workflow. The profile uses a name set by the user.

**Evidence** [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`; [pos_profile.json L181–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L181-L190) `<module>`; [pos_profile.json L204–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L204-L212) `<module>`; [pos_profile.json L578–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L578-L609) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-468"></a>

### E-ACC-SINV-468 · POS Profile User · record structure

`data-model` · trigger `validate` · applies to POS Profile User · confidence high

POS Profile User is a child table. The schema marks no field as unconditionally required. Change tracking is enabled.

**Evidence** [pos_profile_user.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile_user/pos_profile_user.py#L8-L9) `<module>`; [pos_profile_user.json L12–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile_user/pos_profile_user.json#L12-L27) `<module>`; [pos_profile_user.json L32–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile_user/pos_profile_user.json#L32-L32) `<module>`; [pos_profile_user.json L36–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile_user/pos_profile_user.json#L36-L39) `<module>`

---

<a id="e-acc-sinv-469"></a>

### E-ACC-SINV-469 · POS Profile User · initial values

`defaulting` · trigger `before_insert` · applies to POS Profile User · confidence high

The POS Profile User schema defines initial values. Initialize `default` to `0`.

**Evidence** [pos_profile_user.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile_user/pos_profile_user.py#L8-L9) `<module>`; [pos_profile_user.json L12–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile_user/pos_profile_user.json#L12-L18) `<module>`

---

<a id="e-acc-sinv-470"></a>

### E-ACC-SINV-470 · POS Search Fields · record structure

`data-model` · trigger `validate` · applies to POS Search Fields · confidence high

POS Search Fields is a child table. The schema always marks the following fields as required — `field`. Change tracking is enabled.

**Evidence** [pos_search_fields.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_search_fields/pos_search_fields.py#L9-L10) `<module>`; [pos_search_fields.json L12–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_search_fields/pos_search_fields.json#L12-L28) `<module>`; [pos_search_fields.json L33–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_search_fields/pos_search_fields.json#L33-L39) `<module>`

---

<a id="e-acc-sinv-471"></a>

### E-ACC-SINV-471 · POS Settings · record structure

`data-model` · trigger `validate` · applies to POS Settings · confidence high

POS Settings is a singleton. The schema marks no field as unconditionally required. Change tracking is enabled.

**Evidence** [pos_settings.py L49–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L49-L50) `<module>`; [pos_settings.json L16–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.json#L16-L51) `<module>`; [pos_settings.json L55–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.json#L55-L55) `<module>`; [pos_settings.json L60–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.json#L60-L60) `<module>`; [pos_settings.json L90–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.json#L90-L93) `<module>`

---

<a id="e-acc-sinv-472"></a>

### E-ACC-SINV-472 · POS Settings · declared role grants

`permission` · trigger `permission` · applies to POS Settings · confidence high

System Manager has email, print, read, share, write rights at the default level. Accounts Manager has email, print, read, share, write rights at the default level. Accounts User has read rights at the default level. Sales User has read rights at the default level.

**Conditions**

- System Manager has email, print, read, share, write rights at the default level.
- Accounts Manager has email, print, read, share, write rights at the default level.
- Accounts User has read rights at the default level.
- Sales User has read rights at the default level.

**Evidence** [pos_settings.py L49–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L49-L50) `<module>`; [pos_settings.json L62–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.json#L62-L87) `<module>`

**Tests cited** `TestPOSSettings.test_pos_settings_write_access_is_limited_to_managers`, `TestPOSSettings.test_only_managers_can_change_pos_settings`

---

<a id="e-acc-sinv-473"></a>

### E-ACC-SINV-473 · POS Settings · initial values

`defaulting` · trigger `before_insert` · applies to POS Settings · confidence high

The POS Settings schema defines initial values. Initialize `post_change_gl_entries` to `0`. Initialize `invoice_type` to `Sales Invoice`.

**Evidence** [pos_settings.py L49–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L49-L50) `<module>`; [pos_settings.json L28–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.json#L28-L35) `<module>`; [pos_settings.json L44–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.json#L44-L51) `<module>`

---

<a id="e-acc-sinv-474"></a>

### E-ACC-SINV-474 · Sales Invoice · record structure

`data-model` · trigger `validate` · applies to Sales Invoice · confidence high

Sales Invoice is a submittable document. The schema always marks the following fields as required — `naming_series`, `customer`, `company`, `posting_date`, `currency`, `conversion_rate`, `selling_price_list`, `price_list_currency`, `plc_conversion_rate`, `items`, `base_net_total`, `base_grand_total`, `grand_total`, `debit_to`. Change tracking is enabled. The title comes from `customer_name`.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L4-L4) `<module>`; [sales_invoice.json L246–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L246-L381) `<module>`; [sales_invoice.json L382–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L382-L526) `<module>`; [sales_invoice.json L527–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L527-L670) `<module>`; [sales_invoice.json L671–818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L671-L818) `<module>`; [sales_invoice.json L819–964](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L819-L964) `<module>`; [sales_invoice.json L965–1106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L965-L1106) `<module>`; [sales_invoice.json L1107–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1107-L1250) `<module>`; [sales_invoice.json L1251–1396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1251-L1396) `<module>`; [sales_invoice.json L1397–1541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1397-L1541) `<module>`; [sales_invoice.json L1542–1678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1542-L1678) `<module>`; [sales_invoice.json L1679–1823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1679-L1823) `<module>`; [sales_invoice.json L1824–1970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1824-L1970) `<module>`; [sales_invoice.json L1971–2117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1971-L2117) `<module>`; [sales_invoice.json L2118–2262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2118-L2262) `<module>`; [sales_invoice.json L2263–2358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2263-L2358) `<module>`; [sales_invoice.json L2363–2363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2363-L2363) `<module>`; [sales_invoice.json L2374–2374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2374-L2374) `<module>`; [sales_invoice.json L2420–2425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2420-L2425) `<module>`

---

<a id="e-acc-sinv-475"></a>

### E-ACC-SINV-475 · Sales Invoice · document identifier

`naming` · trigger `autoname` · applies to Sales Invoice · confidence high

Use the required, set-once `naming_series` field to generate the invoice name. The permitted patterns in order are `ACC-SINV-.YYYY.-` and `ACC-SINV-RET-.YYYY.-`.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L4-L4) `<module>`; [sales_invoice.json L253–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L253-L267) `<module>`; [sales_invoice.json L2363–2363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2363-L2363) `<module>`; [sales_invoice.json L2374–2374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2374-L2374) `<module>`; [sales_invoice.json L2420–2425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2420-L2425) `<module>`

**Tests cited** `TestSalesInvoice.test_sales_invoice_change_naming_series`

---

<a id="e-acc-sinv-476"></a>

### E-ACC-SINV-476 · Sales Invoice · declared role grants

`permission` · trigger `permission` · applies to Sales Invoice · confidence high

Accounts Manager has amend, cancel, create, delete, email, print, read, report, share, submit, write rights at the default level. Accounts User has amend, create, email, print, read, report, share, submit, write rights at the default level. Accounts Manager has read, write rights at level 1. All has read rights at level 1. No field of the definition is itself at level 1, so the level 1 grants open no field.

**Conditions**

- Accounts Manager has amend, cancel, create, delete, email, print, read, report, share, submit, write rights at the default level.
- Accounts User has amend, create, email, print, read, report, share, submit, write rights at the default level.
- Accounts Manager has read, write rights at level 1.
- All has read rights at level 1.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L2377–2415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2377-L2415) `<module>`

---

<a id="e-acc-sinv-477"></a>

### E-ACC-SINV-477 · Sales Invoice · Show customer_name

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

The Sales Invoice form shows the fetched read-only customer name, the Currency and Price List section (`currency_and_price_list`) and the Additional Info section (`more_information`) only when a customer (`customer`) is set. Both sections are collapsible and each refresh of the form sets their state. The currency section is expanded when the currency (`currency`) is set and differs from the company currency and collapsed otherwise. The Additional Info section has no collapse expression, so it is collapsed. Either section stays open instead when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- A customer is set, which controls visibility.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L283–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L283-L296) `<module>`; [sales_invoice.json L616–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L616-L625) `<module>`; [sales_invoice.json L1613–1621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1613-L1621) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-478"></a>

### E-ACC-SINV-478 · Sales Invoice · Show set_posting_time

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `set_posting_time` when `docstatus` equals 0. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `docstatus` equals 0.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L410–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L410-L420) `<module>`

---

<a id="e-acc-sinv-479"></a>

### E-ACC-SINV-479 · Sales Invoice · Show pos_profile

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, apply the visibility dependency to `pos_profile`, `cash_bank_account`, `section_break_88`, `base_change_amount`, `change_amount`, `account_for_change_amount`, `write_off_section`, `write_off_outstanding_amount_automatically` when `is_pos` is true or populated. Otherwise the visibility condition is false. The cash or bank account also has a hidden flag. Neither change amount copies forward. The base amount is read-only in company currency and the other uses invoice currency.

**Conditions**

- `is_pos` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L331–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L331-L340) `<module>`; [sales_invoice.json L1355–1368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1355-L1368) `<module>`; [sales_invoice.json L1417–1437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1417-L1437) `<module>`; [sales_invoice.json L1444–1465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1444-L1465) `<module>`; [sales_invoice.json L1488–1497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1488-L1497) `<module>`; [sales_invoice.json L2074–2084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2074-L2084) `<module>`

---

<a id="e-acc-sinv-480"></a>

### E-ACC-SINV-480 · Sales Invoice · Show is_consolidated

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `is_consolidated` when `is_pos` is true or populated and `is_consolidated` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `is_pos` is true or populated and `is_consolidated` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L1872–1879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1872-L1879) `<module>`

---

<a id="e-acc-sinv-481"></a>

### E-ACC-SINV-481 · Sales Invoice · Show is_return

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `is_return` when `is_debit_note` is false or empty. Otherwise the visibility condition is false.

**Conditions**

- `is_debit_note` is false or empty.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L341–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L341-L351) `<module>`

---

<a id="e-acc-sinv-482"></a>

### E-ACC-SINV-482 · Sales Invoice · Show return_against

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `return_against` when `return_against` is true or populated or `is_debit_note` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `return_against` is true or populated or `is_debit_note` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L447–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L447-L459) `<module>`

---

<a id="e-acc-sinv-483"></a>

### E-ACC-SINV-483 · Sales Invoice · Lock return_against

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, lock `return_against` when `is_return` is true or populated. Otherwise this condition imposes no edit restriction.

**Conditions**

- `is_return` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L447–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L447-L459) `<module>`

---

<a id="e-acc-sinv-484"></a>

### E-ACC-SINV-484 · Sales Invoice · Show update_outstanding_for_self

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `update_outstanding_for_self` when `is_return` is true or populated and `return_against` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `is_return` is true or populated and `return_against` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L2132–2141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2132-L2141) `<module>`

---

<a id="e-acc-sinv-485"></a>

### E-ACC-SINV-485 · Sales Invoice · Show update_billed_amount_in_sales_order

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `update_billed_amount_in_sales_order`, `update_billed_amount_in_delivery_note` when `is_return` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `is_return` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L460–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L460-L468) `<module>`; [sales_invoice.json L2111–2117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2111-L2117) `<module>`

---

<a id="e-acc-sinv-486"></a>

### E-ACC-SINV-486 · Sales Invoice · Show is_debit_note

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `is_debit_note` when `is_return` is false or empty. Otherwise the visibility condition is false.

**Conditions**

- `is_return` is false or empty.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L1926–1933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1926-L1933) `<module>`

---

<a id="e-acc-sinv-487"></a>

### E-ACC-SINV-487 · Sales Invoice · Show pos_closing_entry

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

The closing link depends on creation through the POS interface but is also marked hidden. Satisfying the dependency alone does not expose it.

**Conditions**

- `is_created_using_pos` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L2196–2204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2196-L2204) `<module>`

---

<a id="e-acc-sinv-488"></a>

### E-ACC-SINV-488 · Sales Invoice · Apply the section collapse condition to currency_and_price_list

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

The section is shown only when a customer (`customer`) is set. The Sales Invoice Currency and Price List section (`currency_and_price_list`) is collapsible. Each time the form refreshes, the section is expanded when the currency (`currency`) is set and differs from the company currency and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L616–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L616-L625) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-489"></a>

### E-ACC-SINV-489 · Sales Invoice · Lock currency

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, lock `currency` when `inter_company_invoice_reference` is true or populated. Otherwise this condition imposes no edit restriction.

**Conditions**

- `inter_company_invoice_reference` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L626–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L626-L638) `<module>`

---

<a id="e-acc-sinv-490"></a>

### E-ACC-SINV-490 · Sales Invoice · Show last_scanned_warehouse

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `last_scanned_warehouse` when `last_scanned_warehouse` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `last_scanned_warehouse` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L2205–2211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2205-L2211) `<module>`

---

<a id="e-acc-sinv-491"></a>

### E-ACC-SINV-491 · Sales Invoice · Show update_stock

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `update_stock` when no item has `dn_detail`. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates no item has `dn_detail`.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L722–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L722-L735) `<module>`

---

<a id="e-acc-sinv-492"></a>

### E-ACC-SINV-492 · Sales Invoice · Show set_warehouse

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `set_warehouse` when `update_stock` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `update_stock` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L702–711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L702-L711) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-493"></a>

### E-ACC-SINV-493 · Sales Invoice · Show set_target_warehouse

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `set_target_warehouse` when `is_internal_customer` is true or populated and `update_stock` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `is_internal_customer` is true or populated and `update_stock` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L1918–1925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1918-L1925) `<module>`

---

<a id="e-acc-sinv-494"></a>

### E-ACC-SINV-494 · Sales Invoice · Show total_net_weight

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `total_net_weight` when `total_net_weight` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `total_net_weight` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L892–901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L892-L901) `<module>`

---

<a id="e-acc-sinv-495"></a>

### E-ACC-SINV-495 · Sales Invoice · Show named_place

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `named_place` when `incoterm` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `incoterm` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L2091–2096](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2091-L2096) `<module>`

---

<a id="e-acc-sinv-496"></a>

### E-ACC-SINV-496 · Sales Invoice · Show disable_rounded_total

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `disable_rounded_total` when `grand_total` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `grand_total` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L1934–1940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1934-L1940) `<module>`

---

<a id="e-acc-sinv-497"></a>

### E-ACC-SINV-497 · Sales Invoice · Show rounding_adjustment

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `rounding_adjustment`, `rounded_total`, `base_rounding_adjustment`, `base_rounded_total` when `disable_rounded_total` is false or empty. Otherwise the visibility condition is false.

**Conditions**

- `disable_rounded_total` is false or empty.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L1153–1177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1153-L1177) `<module>`; [sales_invoice.json L1214–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1214-L1238) `<module>`

---

<a id="e-acc-sinv-498"></a>

### E-ACC-SINV-498 · Sales Invoice · Show section_tax_withholding_entry

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `section_tax_withholding_entry` when `apply_tds` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `apply_tds` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L2236–2243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2236-L2243) `<module>`

---

<a id="e-acc-sinv-499"></a>

### E-ACC-SINV-499 · Sales Invoice · Apply the section collapse condition to section_tax_withholding_entry

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

The section is shown only when `apply_tds` is set. The Sales Invoice Tax Withholding Entry section (`section_tax_withholding_entry`) is collapsible. Each time the form refreshes, the section is expanded when `apply_tds` is set and `docstatus` equals 0 and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L2236–2243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2236-L2243) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-500"></a>

### E-ACC-SINV-500 · Sales Invoice · Lock tax_withholding_entries

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, lock `tax_withholding_entries` when `override_tax_withholding_entries` is false or empty. Otherwise this condition imposes no edit restriction.

**Conditions**

- `override_tax_withholding_entries` is false or empty.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L2250–2256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2250-L2256) `<module>`

---

<a id="e-acc-sinv-501"></a>

### E-ACC-SINV-501 · Sales Invoice · Show is_cash_or_non_trade_discount

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `is_cash_or_non_trade_discount` when `apply_discount_on` equals "Grand Total". Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `apply_discount_on` equals "Grand Total".

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L1991–1997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1991-L1997) `<module>`

---

<a id="e-acc-sinv-502"></a>

### E-ACC-SINV-502 · Sales Invoice · Show packing_list

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `packing_list`, `packed_items` when `packed_items` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `packed_items` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L772–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L772-L791) `<module>`

---

<a id="e-acc-sinv-503"></a>

### E-ACC-SINV-503 · Sales Invoice · Apply the section collapse condition to time_sheet_list

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

The Sales Invoice Time Sheet List section (`time_sheet_list`) is collapsible. Each time the form refreshes, the section is expanded when `total_billing_amount` or `total_billing_hours` exceeds 0 and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L800–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L800-L809) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---
