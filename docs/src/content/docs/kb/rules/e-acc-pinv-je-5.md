---
title: "E-ACC-PINV-JE: rules 511 to 630"
description: "Rule catalogue for Purchase invoice, journal entry, revaluation and related, part 5 of 7."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 7 for [Purchase invoice, journal entry, revaluation and related](/kb/accounting/e-acc-pinv-je/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-pinv-je-511"></a>

### E-ACC-PINV-JE-511 · Purchase Invoice · base rounded total

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `base_rounded_total` (Currency, currency from company `default_currency`, read-only, excluded from copying). Display this field when `disable_rounded_total` is unset.

**Conditions**

- Display this field when `disable_rounded_total` is unset.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L917–926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L917-L926) `<module>`

---

<a id="e-acc-pinv-je-512"></a>

### E-ACC-PINV-JE-512 · Purchase Invoice · rounding adjustment

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `rounding_adjustment` (Currency, currency from currency, read-only, excluded from copying). Display this field when `disable_rounded_total` is unset.

**Conditions**

- Display this field when `disable_rounded_total` is unset.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L954–963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L954-L963) `<module>`

---

<a id="e-acc-pinv-je-513"></a>

### E-ACC-PINV-JE-513 · Purchase Invoice · rounded total

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `rounded_total` (Currency, currency from currency, read-only, excluded from copying). Display this field when `disable_rounded_total` is unset.

**Conditions**

- Display this field when `disable_rounded_total` is unset.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L964–973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L964-L973) `<module>`

---

<a id="e-acc-pinv-je-514"></a>

### E-ACC-PINV-JE-514 · Purchase Invoice · disable rounded total

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `disable_rounded_total` (Check, default 0). Display this field when `grand_total` is set.

**Conditions**

- Display this field when `grand_total` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1006–1012](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1006-L1012) `<module>`

---

<a id="e-acc-pinv-je-515"></a>

### E-ACC-PINV-JE-515 · Purchase Invoice · payments section

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `payments_section` (Section Break). Display this section when `is_paid` is enabled or the advances table has rows. The section is collapsible. It starts expanded when `paid_amount` has a nonzero value, and starts collapsed otherwise. A section that would be collapsed is nevertheless left open when it has missing mandatory fields (`has_missing_mandatory`) or the user has expanded it (`expanded_by_user`).

**Conditions**

- Display this section when `is_paid` is enabled or the advances table has rows.
- The section is expanded when `paid_amount` has a nonzero value; otherwise it is collapsed unless it has missing mandatory fields or the user expanded it.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1013–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1013-L1020) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`; [layout.js L826–833](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L826-L833) `<module>`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-acc-pinv-je-516"></a>

### E-ACC-PINV-JE-516 · Purchase Invoice · paid amount

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `paid_amount` (Currency, currency from currency, excluded from copying). Display this field when `is_paid` is set.

**Conditions**

- Display this field when `is_paid` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1047–1055](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1047-L1055) `<module>`

---

<a id="e-acc-pinv-je-517"></a>

### E-ACC-PINV-JE-517 · Purchase Invoice · write off account

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `write_off_account` (Link, target Account, allowed on submitted records). Display this field when `write_off_amount` is nonzero.

**Conditions**

- Display this field when `write_off_amount` is nonzero.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1092–1100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1092-L1100) `<module>`

---

<a id="e-acc-pinv-je-518"></a>

### E-ACC-PINV-JE-518 · Purchase Invoice · write off cost center

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `write_off_cost_center` (Link, target Cost Center). Display this field when `write_off_amount` is nonzero.

**Conditions**

- Display this field when `write_off_amount` is nonzero.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1101–1108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1101-L1108) `<module>`

---

<a id="e-acc-pinv-je-519"></a>

### E-ACC-PINV-JE-519 · Purchase Invoice · advances section

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `advances_section` (Section Break). The section is collapsible. It starts expanded when the `advances` table has at least one row, and starts collapsed otherwise. A section that would be collapsed is nevertheless left open when it has missing mandatory fields (`has_missing_mandatory`) or the user has expanded it (`expanded_by_user`).

**Conditions**

- The section is expanded when the `advances` table has at least one row; otherwise it is collapsed unless it has missing mandatory fields or the user expanded it.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1109–1118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1109-L1118) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`; [layout.js L826–833](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L826-L833) `<module>`

---

<a id="e-acc-pinv-je-520"></a>

### E-ACC-PINV-JE-520 · Purchase Invoice · allocate advances automatically

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `allocate_advances_automatically` (Check, default 0).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1119–1124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1119-L1124) `<module>`

---

<a id="e-acc-pinv-je-521"></a>

### E-ACC-PINV-JE-521 · Purchase Invoice · get advances

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `get_advances` (Button, target `set_advances`). Display this field when `allocate_advances_automatically` is unset.

**Conditions**

- Display this field when `allocate_advances_automatically` is unset.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1125–1133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1125-L1133) `<module>`

---

<a id="e-acc-pinv-je-522"></a>

### E-ACC-PINV-JE-522 · Purchase Invoice · payment schedule section

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `payment_schedule_section` (Section Break). The section carries a `collapsible_depends_on` expression (true when `is_return` is unset), but it is not declared collapsible. The framework only evaluates that expression for collapsible sections, so it has no effect and the section is never collapsed by it.

**Conditions**

- The `collapsible_depends_on` expression has no effect, because the section is not declared collapsible.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1144–1149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1144-L1149) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-pinv-je-523"></a>

### E-ACC-PINV-JE-523 · Purchase Invoice · payment terms template

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `payment_terms_template` (Link, target Payment Terms Template). Display this field when `is_paid` is unset and `is_return` is unset.

**Conditions**

- Display this field when `is_paid` is unset and `is_return` is unset.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1150–1156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1150-L1156) `<module>`

---

<a id="e-acc-pinv-je-524"></a>

### E-ACC-PINV-JE-524 · Purchase Invoice · payment schedule

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `payment_schedule` (Table, target Payment Schedule, excluded from copying). Display this field when `is_paid` is unset and `is_return` is unset.

**Conditions**

- Display this field when `is_paid` is unset and `is_return` is unset.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1157–1165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1157-L1165) `<module>`

---

<a id="e-acc-pinv-je-525"></a>

### E-ACC-PINV-JE-525 · Purchase Invoice · group same items

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `group_same_items` (Check, allowed on submitted records, default 0).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1198–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1198-L1205) `<module>`

---

<a id="e-acc-pinv-je-526"></a>

### E-ACC-PINV-JE-526 · Purchase Invoice · is internal supplier

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `is_internal_supplier` (Check, read-only, ignores user permissions, default 0, fetched from supplier.`is_internal_supplier`).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1229–1237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1229-L1237) `<module>`

---

<a id="e-acc-pinv-je-527"></a>

### E-ACC-PINV-JE-527 · Purchase Invoice · is opening

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `is_opening` (Select, choices No, Yes, allowed on submitted records, default No).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1259–1269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1259-L1269) `<module>`

---

<a id="e-acc-pinv-je-528"></a>

### E-ACC-PINV-JE-528 · Purchase Invoice · status

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `status` (Select, choices blank, Draft, Return, Debit Note Issued, Submitted, Paid, Partly Paid, Unpaid, Overdue, Cancelled, Internal Transfer, excluded from copying, default Draft).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1284–1293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1284-L1293) `<module>`

---

<a id="e-acc-pinv-je-529"></a>

### E-ACC-PINV-JE-529 · Purchase Invoice · update auto repeat reference

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `update_auto_repeat_reference` (Button, allowed on submitted records). Display this field when `auto_repeat` is set.

**Conditions**

- Display this field when `auto_repeat` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1351–1357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1351-L1357) `<module>`

---

<a id="e-acc-pinv-je-530"></a>

### E-ACC-PINV-JE-530 · Purchase Invoice · unrealized profit loss account

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `unrealized_profit_loss_account` (Link, target Account, allowed on submitted records). Display this field when `is_internal_supplier` is set.

**Conditions**

- Display this field when `is_internal_supplier` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1387–1395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1387-L1395) `<module>`

---

<a id="e-acc-pinv-je-531"></a>

### E-ACC-PINV-JE-531 · Purchase Invoice · represents company

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `represents_company` (Link, target Company, read-only, ignores user permissions, fetched from supplier.`represents_company`). Display this field when `is_internal_supplier` is set.

**Conditions**

- Display this field when `is_internal_supplier` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1396–1406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1396-L1406) `<module>`

---

<a id="e-acc-pinv-je-532"></a>

### E-ACC-PINV-JE-532 · Purchase Invoice · set from warehouse

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `set_from_warehouse` (Link, target Warehouse, excluded from copying, ignores user permissions). Display this field when `update_stock` is set and `is_internal_supplier` is set.

**Conditions**

- Display this field when `update_stock` is set and `is_internal_supplier` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1407–1418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1407-L1418) `<module>`

---

<a id="e-acc-pinv-je-533"></a>

### E-ACC-PINV-JE-533 · Purchase Invoice · supplier warehouse

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `supplier_warehouse` (Link, target Warehouse, excluded from copying, ignores user permissions). Display this field when `is_subcontracted` is set.

**Conditions**

- Display this field when `is_subcontracted` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1419–1430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1419-L1430) `<module>`

---

<a id="e-acc-pinv-je-534"></a>

### E-ACC-PINV-JE-534 · Purchase Invoice · ignore default payment terms template

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `ignore_default_payment_terms_template` (Check, read-only, hidden, default 0).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1440–1447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1440-L1447) `<module>`

---

<a id="e-acc-pinv-je-535"></a>

### E-ACC-PINV-JE-535 · Purchase Invoice · is old subcontracting flow

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `is_old_subcontracting_flow` (Check, read-only, hidden, default 0).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1465–1472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1465-L1472) `<module>`

---

<a id="e-acc-pinv-je-536"></a>

### E-ACC-PINV-JE-536 · Purchase Invoice · named place

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `named_place` (Data). Display this field when incoterm is set.

**Conditions**

- Display this field when incoterm is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1554–1559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1554-L1559) `<module>`

---

<a id="e-acc-pinv-je-537"></a>

### E-ACC-PINV-JE-537 · Purchase Invoice · only include allocated payments

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `only_include_allocated_payments` (Check, default 0). Display this field when `allocate_advances_automatically` is set. The field describes restricting the advance lookup to payments allocated against orders.

**Conditions**

- Display this field when `allocate_advances_automatically` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1560–1567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1560-L1567) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pinv-je-538"></a>

### E-ACC-PINV-JE-538 · Purchase Invoice · use company roundoff cost center

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `use_company_roundoff_cost_center` (Check, default 0).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1568–1573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1568-L1573) `<module>`

---

<a id="e-acc-pinv-je-539"></a>

### E-ACC-PINV-JE-539 · Purchase Invoice · use transaction date exchange rate

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `use_transaction_date_exchange_rate` (Check, read-only, excluded from copying, default 0).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1574–1581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1574-L1581) `<module>`

---

<a id="e-acc-pinv-je-540"></a>

### E-ACC-PINV-JE-540 · Purchase Invoice · supplier group

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `supplier_group` (Link, target Supplier Group, fetched from supplier.`supplier_group`).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1582–1588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1582-L1588) `<module>`

---

<a id="e-acc-pinv-je-541"></a>

### E-ACC-PINV-JE-541 · Purchase Invoice · update outstanding for self

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `update_outstanding_for_self` (Check, default 1). Display this field when `is_return` is set and `return_against` is set.

**Conditions**

- Display this field when `is_return` is set and `return_against` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1589–1596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1589-L1596) `<module>`

---

<a id="e-acc-pinv-je-542"></a>

### E-ACC-PINV-JE-542 · Purchase Invoice · last scanned warehouse

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `last_scanned_warehouse` (Data, virtual). Display this field when `last_scanned_warehouse` is set.

**Conditions**

- Display this field when `last_scanned_warehouse` is set.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1617–1623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1617-L1623) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-543"></a>

### E-ACC-PINV-JE-543 · Purchase Invoice · section tax withholding entry

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `section_tax_withholding_entry` (Section Break). Display this section when `apply_tds` is set. The section is collapsible. It starts expanded when `apply_tds` is set and docstatus is 0, and starts collapsed otherwise. A section that would be collapsed is nevertheless left open when it has missing mandatory fields (`has_missing_mandatory`) or the user has expanded it (`expanded_by_user`).

**Conditions**

- Display this section when `apply_tds` is set.
- The section is expanded when `apply_tds` is set and docstatus is 0; otherwise it is collapsed unless it has missing mandatory fields or the user expanded it.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1641–1648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1641-L1648) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-pinv-je-544"></a>

### E-ACC-PINV-JE-544 · Purchase Invoice · tax withholding entries

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `tax_withholding_entries` (Table, target Tax Withholding Entry). Lock this field when `override_tax_withholding_entries` is unset.

**Conditions**

- Lock this field when `override_tax_withholding_entries` is unset.

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1656–1662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1656-L1662) `<module>`

---

<a id="e-acc-pinv-je-545"></a>

### E-ACC-PINV-JE-545 · Purchase Invoice · ignore tax withholding threshold

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `ignore_tax_withholding_threshold` (Check, default 0).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1663–1668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1663-L1668) `<module>`

---

<a id="e-acc-pinv-je-546"></a>

### E-ACC-PINV-JE-546 · Purchase Invoice · override tax withholding entries

`data-model` · trigger `client` · applies to Purchase Invoice · confidence high

The Purchase Invoice form defines `override_tax_withholding_entries` (Check, default 0).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1669–1674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1669-L1674) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-547"></a>

### E-ACC-PINV-JE-547 · Purchase Invoice · supplier fields

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice schema specifies these fields and their constraints. It includes `supplier` (Link, target Supplier, required), `due_date` (Date), `company` (Link, target Company, remembers last selection), `cost_center` (Link, target Cost Center, allowed on submitted records), `amended_from` (Link, target Purchase Invoice, read-only, excluded from copying, ignores user permissions). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-483](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-483), [E-ACC-PINV-JE-484](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-484), [E-ACC-PINV-JE-485](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-485), [E-ACC-PINV-JE-486](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-486), [E-ACC-PINV-JE-487](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-487), [E-ACC-PINV-JE-488](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-488), [E-ACC-PINV-JE-489](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-489), [E-ACC-PINV-JE-490](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-490).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L228–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L228-L356) `<module>`

---

<a id="e-acc-pinv-je-548"></a>

### E-ACC-PINV-JE-548 · Purchase Invoice · bill no fields

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice schema specifies these fields and their constraints. It includes `bill_no` (Data), `bill_date` (Date, excluded from copying), `supplier_address` (Link, target Address), `address_display` (Text Editor, read-only), `contact_person` (Link, target Contact), `contact_display` (Small Text, read-only). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-496](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-496), [E-ACC-PINV-JE-497](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-497), [E-ACC-PINV-JE-498](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-498).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L396–478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L396-L478) `<module>`

---

<a id="e-acc-pinv-je-549"></a>

### E-ACC-PINV-JE-549 · Purchase Invoice · contact mobile fields

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice schema specifies these fields and their constraints. It includes `contact_mobile` (Small Text, target Phone, read-only), `contact_email` (Small Text, target Email, read-only), `shipping_address` (Link, target Address), `shipping_address_display` (Text Editor, read-only), `conversion_rate` (Float, precision 9), `buying_price_list` (Link, target Price List). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-499](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-499), [E-ACC-PINV-JE-500](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-500).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L479–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L479-L549) `<module>`

---

<a id="e-acc-pinv-je-550"></a>

### E-ACC-PINV-JE-550 · Purchase Invoice · price list currency fields

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice schema specifies these fields and their constraints. It includes `price_list_currency` (Link, target Currency, read-only), `plc_conversion_rate` (Float, precision 9), `scan_barcode` (Data, target Barcode), `items` (Table, target Purchase Invoice Item, required, bulk editable), `pricing_rules` (Table, target Pricing Rule Detail, read-only), `total_qty` (Float, read-only). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-501](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-501), [E-ACC-PINV-JE-502](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-502), [E-ACC-PINV-JE-503](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-503), [E-ACC-PINV-JE-504](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-504), [E-ACC-PINV-JE-505](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-505), [E-ACC-PINV-JE-506](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-506), [E-ACC-PINV-JE-507](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-507).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L550–679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L550-L679) `<module>`

---

<a id="e-acc-pinv-je-551"></a>

### E-ACC-PINV-JE-551 · Purchase Invoice · base total fields

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice schema specifies these fields and their constraints. It includes `base_total` (Currency, currency from company `default_currency`, read-only), `base_net_total` (Currency, currency from company `default_currency`, read-only), `total` (Currency, currency from currency, read-only), `net_total` (Currency, currency from currency, read-only), `tax_category` (Link, target Tax Category), `shipping_rule` (Link, target Shipping Rule). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-508](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-508).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L680–752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L680-L752) `<module>`

---

<a id="e-acc-pinv-je-552"></a>

### E-ACC-PINV-JE-552 · Purchase Invoice · taxes and charges fields

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice schema specifies these fields and their constraints. It includes `taxes_and_charges` (Link, target Purchase Taxes and Charges Template), `taxes` (Table, target Purchase Taxes and Charges), `other_charges_calculation` (Text Editor, read-only, excluded from copying), `base_taxes_and_charges_added` (Currency, currency from company `default_currency`, read-only), `base_taxes_and_charges_deducted` (Currency, currency from company `default_currency`, read-only), `base_total_taxes_and_charges` (Currency, currency from company `default_currency`, read-only).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L758–825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L758-L825) `<module>`

---

<a id="e-acc-pinv-je-553"></a>

### E-ACC-PINV-JE-553 · Purchase Invoice · taxes and charges added fields

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice schema specifies these fields and their constraints. It includes `taxes_and_charges_added` (Currency, currency from currency, read-only), `taxes_and_charges_deducted` (Currency, currency from currency, read-only), `total_taxes_and_charges` (Currency, currency from currency, read-only), `base_discount_amount` (Currency, currency from company `default_currency`, read-only), `additional_discount_percentage` (Float), `discount_amount` (Currency, currency from currency). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-509](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-509).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L830–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L830-L896) `<module>`

---

<a id="e-acc-pinv-je-554"></a>

### E-ACC-PINV-JE-554 · Purchase Invoice · base grand total fields

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice schema specifies these fields and their constraints. It includes `base_grand_total` (Currency, currency from company `default_currency`, read-only), `base_in_words` (Data, read-only, length 240), `grand_total` (Currency, currency from currency, read-only), `in_words` (Data, read-only, length 240), `total_advance` (Currency, currency from `party_account_currency`, read-only, excluded from copying), `outstanding_amount` (Currency, currency from `party_account_currency`, read-only, excluded from copying). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-510](/kb/rules/e-acc-pinv-je-4/#e-acc-pinv-je-510), [E-ACC-PINV-JE-511](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-511), [E-ACC-PINV-JE-512](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-512), [E-ACC-PINV-JE-513](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-513).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L897–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L897-L1005) `<module>`

---

<a id="e-acc-pinv-je-555"></a>

### E-ACC-PINV-JE-555 · Purchase Invoice · mode of payment fields

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice schema specifies these fields and their constraints. It includes `mode_of_payment` (Link, target Mode of Payment), `cash_bank_account` (Link, target Account, allowed on submitted records), `clearance_date` (Date, read-only, excluded from copying), `base_paid_amount` (Currency, currency from company `default_currency`, read-only, excluded from copying), `write_off_amount` (Currency, currency from currency, excluded from copying), `base_write_off_amount` (Currency, currency from company `default_currency`, read-only, excluded from copying).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1021–1087](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1021-L1087) `<module>`

---

<a id="e-acc-pinv-je-556"></a>

### E-ACC-PINV-JE-556 · Purchase Invoice · advances fields

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice schema specifies these fields and their constraints. It includes `advances` (Table, target Purchase Invoice Advance, excluded from copying), `tc_name` (Link, target Terms and Conditions), `terms` (Text Editor), `letter_head` (Link, target Letter Head, allowed on submitted records), `select_print_heading` (Link, target Print Heading, excluded from copying, allowed on submitted records), `language` (Data, read-only). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-522](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-522), [E-ACC-PINV-JE-523](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-523), [E-ACC-PINV-JE-524](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-524), [E-ACC-PINV-JE-525](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-525).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1134–1228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1134-L1228) `<module>`

---

<a id="e-acc-pinv-je-557"></a>

### E-ACC-PINV-JE-557 · Purchase Invoice · credit to fields

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice schema specifies these fields and their constraints. It includes `credit_to` (Link, target Account, required), `party_account_currency` (Link, target Currency, read-only, hidden, excluded from copying), `against_expense_account` (Small Text, hidden, excluded from copying), `inter_company_invoice_reference` (Link, target Sales Invoice, read-only, excluded from copying), `remarks` (Small Text, excluded from copying), `from_date` (Date, excluded from copying, allowed on submitted records). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-527](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-527), [E-ACC-PINV-JE-528](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-528).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1238–1328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1238-L1328) `<module>`

---

<a id="e-acc-pinv-je-558"></a>

### E-ACC-PINV-JE-558 · Purchase Invoice · to date fields

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice schema specifies these fields and their constraints. It includes `to_date` (Date, excluded from copying, allowed on submitted records), `auto_repeat` (Link, target Auto Repeat, read-only, excluded from copying), `billing_address` (Link, target Address), `billing_address_display` (Text Editor, read-only), `project` (Link, target Project, allowed on submitted records), `per_received` (Percent, read-only, hidden, excluded from copying). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-529](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-529), [E-ACC-PINV-JE-530](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-530), [E-ACC-PINV-JE-531](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-531), [E-ACC-PINV-JE-532](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-532), [E-ACC-PINV-JE-533](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-533).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1329–1439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1329-L1439) `<module>`

---

<a id="e-acc-pinv-je-559"></a>

### E-ACC-PINV-JE-559 · Purchase Invoice · subscription fields

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice schema specifies these fields and their constraints. It includes `subscription` (Link, target Subscription), `incoterm` (Link, target Incoterm). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-535](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-535).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1459–1553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1459-L1553) `<module>`

---

<a id="e-acc-pinv-je-560"></a>

### E-ACC-PINV-JE-560 · Purchase Invoice · sender fields

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice schema specifies these fields and their constraints. It includes `sender` (Data, target Email), `dispatch_address_display` (Text Editor, read-only), `dispatch_address` (Link, target Address), `claimed_landed_cost_amount` (Currency, currency from company `default_currency`, read-only, excluded from copying), `item_wise_tax_details` (Table, target Item Wise Tax Detail, hidden, excluded from copying), `tax_withholding_group` (Link, target Tax Withholding Group). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-542](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-542), [E-ACC-PINV-JE-543](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-543).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1597–1655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1597-L1655) `<module>`

---

<a id="e-acc-pinv-je-561"></a>

### E-ACC-PINV-JE-561 · Purchase Invoice · title fields

`data-model` · trigger `metadata` · applies to Purchase Invoice · confidence high

The Purchase Invoice schema specifies these fields and their constraints. It includes `title` (Data, excluded from copying, allowed on submitted records).

**Evidence** [purchase_invoice.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L86-L86) `<module>`; [purchase_invoice.json L1703–1710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1703-L1710) `<module>`

---

<a id="e-acc-pinv-je-562"></a>

### E-ACC-PINV-JE-562 · Purchase Invoice Advance record identity

`data-model` · trigger `metadata` · applies to Purchase Invoice Advance · confidence high

Purchase Invoice Advance is a child table without independent permission rows. No explicit naming pattern is defined here. Metadata enables quick entry.

**Conditions**

- Purchase Invoice Advance is a child table without independent permission rows.

**Evidence** [purchase_invoice_advance.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_advance/purchase_invoice_advance.py#L8-L8) `<module>`; [purchase_invoice_advance.json L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_advance/purchase_invoice_advance.json#L1-L8) `<module>`; [purchase_invoice_advance.json L123–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_advance/purchase_invoice_advance.json#L123-L138) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-563"></a>

### E-ACC-PINV-JE-563 · Purchase Invoice Advance · exchange gain loss

`data-model` · trigger `client` · applies to Purchase Invoice Advance · confidence high

The Purchase Invoice Advance form defines `exchange_gain_loss` (Currency, currency from company `default_currency`, read-only). Display this field when `exchange_gain_loss` is set.

**Conditions**

- Display this field when `exchange_gain_loss` is set.

**Evidence** [purchase_invoice_advance.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_advance/purchase_invoice_advance.py#L8-L8) `<module>`; [purchase_invoice_advance.json L100–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_advance/purchase_invoice_advance.json#L100-L107) `<module>`

---

<a id="e-acc-pinv-je-564"></a>

### E-ACC-PINV-JE-564 · Purchase Invoice Advance · ref exchange rate

`data-model` · trigger `client` · applies to Purchase Invoice Advance · confidence high

The Purchase Invoice Advance form defines `ref_exchange_rate` (Float, read-only, nonnegative). Display this field when `exchange_gain_loss` is set.

**Conditions**

- Display this field when `exchange_gain_loss` is set.

**Evidence** [purchase_invoice_advance.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_advance/purchase_invoice_advance.py#L8-L8) `<module>`; [purchase_invoice_advance.json L108–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_advance/purchase_invoice_advance.json#L108-L115) `<module>`

---

<a id="e-acc-pinv-je-565"></a>

### E-ACC-PINV-JE-565 · Purchase Invoice Advance · reference type fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Advance · confidence high

The Purchase Invoice Advance schema specifies these fields and their constraints. It includes `reference_type` (Link, target DocType, read-only, excluded from copying), `reference_name` (Dynamic Link, target determined by `reference_type`, read-only, excluded from copying), `remarks` (Text, read-only, excluded from copying), `reference_row` (Data, read-only, hidden, excluded from copying), `advance_amount` (Currency, currency from `party_account_currency`, read-only, excluded from copying), `allocated_amount` (Currency, currency from `party_account_currency`, excluded from copying).

**Evidence** [purchase_invoice_advance.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_advance/purchase_invoice_advance.py#L8-L8) `<module>`; [purchase_invoice_advance.json L21–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_advance/purchase_invoice_advance.json#L21-L99) `<module>`

---

<a id="e-acc-pinv-je-566"></a>

### E-ACC-PINV-JE-566 · Purchase Invoice Advance · difference posting date fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Advance · confidence high

The Purchase Invoice Advance schema specifies these fields and their constraints. It includes `difference_posting_date` (Date).

**Evidence** [purchase_invoice_advance.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_advance/purchase_invoice_advance.py#L8-L8) `<module>`; [purchase_invoice_advance.json L116–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_advance/purchase_invoice_advance.json#L116-L122) `<module>`

---

<a id="e-acc-pinv-je-567"></a>

### E-ACC-PINV-JE-567 · Purchase Invoice Item record identity

`data-model` · trigger `metadata` · applies to Purchase Invoice Item · confidence high

Purchase Invoice Item is a child table without independent permission rows. The framework assigns a random name. Metadata enables bulk edits.

**Conditions**

- Purchase Invoice Item is a child table without independent permission rows.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L1-L10) `<module>`; [purchase_invoice_item.json L1030–1046](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L1030-L1046) `<module>`

---

<a id="e-acc-pinv-je-568"></a>

### E-ACC-PINV-JE-568 · Purchase Invoice Item · item name

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `item_name` (Data, required, fetched from `item_code`.`item_name` only when empty).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L147–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L147-L156) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-569"></a>

### E-ACC-PINV-JE-569 · Purchase Invoice Item · image

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `image` (Attach, hidden, fetched from `item_code`.image).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L172–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L172-L178) `<module>`

---

<a id="e-acc-pinv-je-570"></a>

### E-ACC-PINV-JE-570 · Purchase Invoice Item · stock uom

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `stock_uom` (Link, target UOM, read-only). Display this field when uom differs from `stock_uom`.

**Conditions**

- Display this field when uom differs from `stock_uom`.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L216–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L216-L224) `<module>`

---

<a id="e-acc-pinv-je-571"></a>

### E-ACC-PINV-JE-571 · Purchase Invoice Item · conversion factor

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `conversion_factor` (Float, required, read-only, precision 9). Display this field when uom differs from `stock_uom`.

**Conditions**

- Display this field when uom differs from `stock_uom`.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L237–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L237-L246) `<module>`

---

<a id="e-acc-pinv-je-572"></a>

### E-ACC-PINV-JE-572 · Purchase Invoice Item · stock qty

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `stock_qty` (Float, required, read-only). Display this field when uom differs from `stock_uom`.

**Conditions**

- Display this field when uom differs from `stock_uom`.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L247–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L247-L255) `<module>`

---

<a id="e-acc-pinv-je-573"></a>

### E-ACC-PINV-JE-573 · Purchase Invoice Item · discount percentage

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `discount_percentage` (Percent). Display this field when `price_list_rate` is set.

**Conditions**

- Display this field when `price_list_rate` is set.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L267–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L267-L273) `<module>`

---

<a id="e-acc-pinv-je-574"></a>

### E-ACC-PINV-JE-574 · Purchase Invoice Item · discount amount

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `discount_amount` (Currency, currency from currency). Display this field when `price_list_rate` is set.

**Conditions**

- Display this field when `price_list_rate` is set.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L274-L281) `<module>`

---

<a id="e-acc-pinv-je-575"></a>

### E-ACC-PINV-JE-575 · Purchase Invoice Item · is free item

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `is_free_item` (Check, read-only, default 0).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L356–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L356-L363) `<module>`

---

<a id="e-acc-pinv-je-576"></a>

### E-ACC-PINV-JE-576 · Purchase Invoice Item · warehouse section

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `warehouse_section` (Section Break). Display this section when the parent's `update_stock` is set.

**Conditions**

- Display this section when the parent's `update_stock` is set.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L434–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L434-L439) `<module>`

---

<a id="e-acc-pinv-je-577"></a>

### E-ACC-PINV-JE-577 · Purchase Invoice Item · quality inspection

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `quality_inspection` (Link, target Quality Inspection, excluded from copying). Display this field when the row is saved.

**Conditions**

- Display this field when the row is saved.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L454–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L454-L462) `<module>`

---

<a id="e-acc-pinv-je-578"></a>

### E-ACC-PINV-JE-578 · Purchase Invoice Item · cost center

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `cost_center` (Link, target Cost Center, allowed on submitted records, default from Company). Display this field when `is_fixed_asset` is unset.

**Conditions**

- Display this field when `is_fixed_asset` is unset.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L524–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L524-L537) `<module>`

---

<a id="e-acc-pinv-je-579"></a>

### E-ACC-PINV-JE-579 · Purchase Invoice Item · deferred expense section

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `deferred_expense_section` (Section Break). The section is collapsible. It starts expanded when `enable_deferred_expense` is set, and starts collapsed otherwise. A section that would be collapsed is nevertheless left open when it has missing mandatory fields (`has_missing_mandatory`) or the user has expanded it (`expanded_by_user`).

**Conditions**

- The section is expanded when `enable_deferred_expense` is set; otherwise it is collapsed unless it has missing mandatory fields or the user expanded it.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L538–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L538-L544) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`; [layout.js L826–833](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L826-L833) `<module>`

---

<a id="e-acc-pinv-je-580"></a>

### E-ACC-PINV-JE-580 · Purchase Invoice Item · deferred expense account

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `deferred_expense_account` (Link, target Account). Display this field when `enable_deferred_expense` is set.

**Conditions**

- Display this field when `enable_deferred_expense` is set.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L545–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L545-L551) `<module>`

---

<a id="e-acc-pinv-je-581"></a>

### E-ACC-PINV-JE-581 · Purchase Invoice Item · service stop date

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `service_stop_date` (Date, excluded from copying, allowed on submitted records). Display this field when `enable_deferred_expense` is set.

**Conditions**

- Display this field when `enable_deferred_expense` is set.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L552–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L552-L559) `<module>`

---

<a id="e-acc-pinv-je-582"></a>

### E-ACC-PINV-JE-582 · Purchase Invoice Item · enable deferred expense

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `enable_deferred_expense` (Check, default 0).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L560–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L560-L565) `<module>`

---

<a id="e-acc-pinv-je-583"></a>

### E-ACC-PINV-JE-583 · Purchase Invoice Item · service start date

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `service_start_date` (Date, excluded from copying). Display this field when `enable_deferred_expense` is set.

**Conditions**

- Display this field when `enable_deferred_expense` is set.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L570–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L570-L576) `<module>`

---

<a id="e-acc-pinv-je-584"></a>

### E-ACC-PINV-JE-584 · Purchase Invoice Item · service end date

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `service_end_date` (Date, excluded from copying). Display this field when `enable_deferred_expense` is set.

**Conditions**

- Display this field when `enable_deferred_expense` is set.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L577–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L577-L583) `<module>`

---

<a id="e-acc-pinv-je-585"></a>

### E-ACC-PINV-JE-585 · Purchase Invoice Item · allow zero valuation rate

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `allow_zero_valuation_rate` (Check, excluded from copying, default 0). Display this field when the parent's `update_stock` is set.

**Conditions**

- Display this field when the parent's `update_stock` is set.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L589–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L589-L597) `<module>`

---

<a id="e-acc-pinv-je-586"></a>

### E-ACC-PINV-JE-586 · Purchase Invoice Item · item group

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `item_group` (Link, target Item Group, read-only, fetched from `item_code`.`item_group` only when empty).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L606–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L606-L615) `<module>`

---

<a id="e-acc-pinv-je-587"></a>

### E-ACC-PINV-JE-587 · Purchase Invoice Item · bom

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `bom` (Link, target BOM, read-only). Display this field when the parent's `is_old_subcontracting_flow` is set. Lock this field when the parent's `is_old_subcontracting_flow` is unset.

**Conditions**

- Display this field when the parent's `is_old_subcontracting_flow` is set.
- Lock this field when the parent's `is_old_subcontracting_flow` is unset.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L652–660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L652-L660) `<module>`

---

<a id="e-acc-pinv-je-588"></a>

### E-ACC-PINV-JE-588 · Purchase Invoice Item · include exploded items

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `include_exploded_items` (Check, read-only, default 0). Display this field when the parent's `is_subcontracted` is set.

**Conditions**

- Display this field when the parent's `is_subcontracted` is set.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L661–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L661-L669) `<module>`

---

<a id="e-acc-pinv-je-589"></a>

### E-ACC-PINV-JE-589 · Purchase Invoice Item · is fixed asset

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `is_fixed_asset` (Check, read-only, hidden, excluded from copying, default 0, fetched from `item_code`.`is_fixed_asset`).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L674–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L674-L684) `<module>`

---

<a id="e-acc-pinv-je-590"></a>

### E-ACC-PINV-JE-590 · Purchase Invoice Item · asset location

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `asset_location` (Link, target Location). Display this field when `is_fixed_asset` is set.

**Conditions**

- Display this field when `is_fixed_asset` is set.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L685–692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L685-L692) `<module>`

---

<a id="e-acc-pinv-je-591"></a>

### E-ACC-PINV-JE-591 · Purchase Invoice Item · page break

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `page_break` (Check, excluded from copying, allowed on submitted records, default 0).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L717–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L717-L726) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-592"></a>

### E-ACC-PINV-JE-592 · Purchase Invoice Item · asset category

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `asset_category` (Link, target Asset Category, read-only, fetched from `item_code`.`asset_category`). Display this field when `is_fixed_asset` is set.

**Conditions**

- Display this field when `is_fixed_asset` is set.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L805–814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L805-L814) `<module>`

---

<a id="e-acc-pinv-je-593"></a>

### E-ACC-PINV-JE-593 · Purchase Invoice Item · from warehouse

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `from_warehouse` (Link, target Warehouse, ignores user permissions). Display this field when the parent's `is_internal_supplier` is set.

**Conditions**

- Display this field when the parent's `is_internal_supplier` is set.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L815–822](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L815-L822) `<module>`

---

<a id="e-acc-pinv-je-594"></a>

### E-ACC-PINV-JE-594 · Purchase Invoice Item · purchase invoice item

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `purchase_invoice_item` (Data, read-only, excluded from copying, ignores user permissions). Display this field when the parent's `update_stock` is 1.

**Conditions**

- Display this field when the parent's `update_stock` is 1.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L828–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L828-L838) `<module>`

---

<a id="e-acc-pinv-je-595"></a>

### E-ACC-PINV-JE-595 · Purchase Invoice Item · stock uom rate

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `stock_uom_rate` (Currency, currency from currency, read-only, excluded from copying). Display this field when uom differs from `stock_uom`.

**Conditions**

- Display this field when uom differs from `stock_uom`.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L839–848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L839-L848) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-596"></a>

### E-ACC-PINV-JE-596 · Purchase Invoice Item · section break 26

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `section_break_26` (Section Break). The section is collapsible. It starts expanded when `margin_type` is set or `discount_amount` is set or `distributed_discount_amount` is set, and starts collapsed otherwise. A section that would be collapsed is nevertheless left open when it has missing mandatory fields (`has_missing_mandatory`) or the user has expanded it (`expanded_by_user`).

**Conditions**

- The section is expanded when `margin_type` is set or `discount_amount` is set or `distributed_discount_amount` is set; otherwise it is collapsed unless it has missing mandatory fields or the user expanded it.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L857–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L857-L863) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-pinv-je-597"></a>

### E-ACC-PINV-JE-597 · Purchase Invoice Item · margin type

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `margin_type` (Select, choices blank, Percentage, Amount). Display this field when `price_list_rate` is set.

**Conditions**

- Display this field when `price_list_rate` is set.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L864–871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L864-L871) `<module>`

---

<a id="e-acc-pinv-je-598"></a>

### E-ACC-PINV-JE-598 · Purchase Invoice Item · margin rate or amount

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `margin_rate_or_amount` (Float). Display this field when `margin_type` is set and `price_list_rate` is set.

**Conditions**

- Display this field when `margin_type` is set and `price_list_rate` is set.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L872–878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L872-L878) `<module>`

---

<a id="e-acc-pinv-je-599"></a>

### E-ACC-PINV-JE-599 · Purchase Invoice Item · rate with margin

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `rate_with_margin` (Currency, currency from currency, read-only). Display this field when `margin_type` is set and `price_list_rate` is set and `margin_rate_or_amount` is set.

**Conditions**

- Display this field when `margin_type` is set and `price_list_rate` is set and `margin_rate_or_amount` is set.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L879–887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L879-L887) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pinv-je-600"></a>

### E-ACC-PINV-JE-600 · Purchase Invoice Item · base rate with margin

`data-model` · trigger `client` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item form defines `base_rate_with_margin` (Currency, currency from company `default_currency`, read-only). Display this field when `margin_type` is set and `price_list_rate` is set and `margin_rate_or_amount` is set.

**Conditions**

- Display this field when `margin_type` is set and `price_list_rate` is set and `margin_rate_or_amount` is set.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L892–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L892-L900) `<module>`

---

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

The Purchase Invoice Item schema specifies these fields and their constraints. It includes `item_code` (Link, target Item), `description` (Text Editor), `image_view` (Image, target image), `received_qty` (Float, read-only, excluded from copying), `qty` (Float, required), `rejected_qty` (Float). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-568](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-568).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L129–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L129-L215) `<module>`

---

<a id="e-acc-pinv-je-610"></a>

### E-ACC-PINV-JE-610 · Purchase Invoice Item · uom fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item schema specifies these fields and their constraints. It includes `uom` (Link, target UOM, required), `price_list_rate` (Currency, currency from currency), `base_price_list_rate` (Currency, currency from company `default_currency`, read-only), `rate` (Currency, currency from currency, required), `amount` (Currency, currency from currency, required, read-only), `base_rate` (Currency, currency from company `default_currency`, required, read-only). When the units differ display the required read-only conversion factor at nine decimal places and required read-only accepted stock quantity. A populated list rate displays percentage and transaction-currency amount discounts. Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-571](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-571), [E-ACC-PINV-JE-572](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-572), [E-ACC-PINV-JE-573](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-573), [E-ACC-PINV-JE-574](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-574).

**Conditions**

- Unit mismatch controls conversion field visibility.
- A list rate controls the two discount fields.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L229–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L229-L336) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-pinv-je-611"></a>

### E-ACC-PINV-JE-611 · Purchase Invoice Item · base amount fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item schema specifies these fields and their constraints. It includes `base_amount` (Currency, currency from company `default_currency`, required, read-only), `pricing_rules` (Small Text, read-only, hidden), `net_rate` (Currency, currency from currency, read-only), `net_amount` (Currency, currency from currency, read-only), `base_net_rate` (Currency, currency from company `default_currency`, read-only), `base_net_amount` (Currency, currency from company `default_currency`, read-only). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-575](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-575).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L337–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L337-L403) `<module>`

---

<a id="e-acc-pinv-je-612"></a>

### E-ACC-PINV-JE-612 · Purchase Invoice Item · weight per unit fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item schema specifies these fields and their constraints. It includes `weight_per_unit` (Float), `total_weight` (Float, read-only), `weight_uom` (Link, target UOM), `warehouse` (Link, target Warehouse), `rejected_warehouse` (Link, target Warehouse, ignores user permissions), `batch_no` (Link, target Batch). Display the warehouse section when the parent updates stock. Show the Quality Inspection link only for a saved row and exclude it from copying. Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-576](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-576), [E-ACC-PINV-JE-577](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-577).

**Conditions**

- Stock update controls warehouse visibility.
- The inspection link requires a nonlocal row.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L410–469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L410-L469) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-pinv-je-613"></a>

### E-ACC-PINV-JE-613 · Purchase Invoice Item · serial no fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item schema specifies these fields and their constraints. It includes `serial_no` (Text, excluded from copying), `rejected_serial_no` (Text, excluded from copying), `expense_account` (Link, target Account, allowed on submitted records), `item_tax_template` (Link, target Item Tax Template), `project` (Link, target Project, allowed on submitted records), `brand` (Link, target Brand, hidden). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-578](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-578), [E-ACC-PINV-JE-579](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-579), [E-ACC-PINV-JE-580](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-580), [E-ACC-PINV-JE-581](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-581), [E-ACC-PINV-JE-582](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-582), [E-ACC-PINV-JE-583](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-583), [E-ACC-PINV-JE-584](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-584), [E-ACC-PINV-JE-585](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-585).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L474–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L474-L605) `<module>`

---

<a id="e-acc-pinv-je-614"></a>

### E-ACC-PINV-JE-614 · Purchase Invoice Item · item tax rate fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item schema specifies these fields and their constraints. It includes `item_tax_rate` (Code, read-only, hidden), `item_tax_amount` (Currency, currency from company `default_currency`, read-only, hidden, excluded from copying), `purchase_order` (Link, target Purchase Order, read-only, excluded from copying), `po_detail` (Data, read-only, hidden, excluded from copying), `purchase_receipt` (Link, target Purchase Receipt, read-only, excluded from copying), `pr_detail` (Data, read-only, hidden, excluded from copying). Show the read-only bill of materials for legacy subcontracting, with a separate lock condition outside that flow. Show the read-only exploded-items choice, initially off, for subcontracted parents. Fetch the hidden read-only fixed asset flag from the item, initially off and excluded from copies, and show Location for fixed assets. Page break defaults off, permits submitted edits and is excluded from copies. Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-587](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-587), [E-ACC-PINV-JE-588](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-588), [E-ACC-PINV-JE-589](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-589), [E-ACC-PINV-JE-590](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-590), [E-ACC-PINV-JE-591](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-591).

**Conditions**

- Legacy subcontracting controls the bill of materials.
- Subcontracting controls the exploded-items field.
- Asset status controls location.

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L616–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L616-L738) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-pinv-je-615"></a>

### E-ACC-PINV-JE-615 · Purchase Invoice Item · valuation rate fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item schema specifies these fields and their constraints. It includes `valuation_rate` (Currency, currency from company `default_currency`, read-only, hidden, excluded from copying, allowed on submitted records), `rm_supp_cost` (Currency, currency from company `default_currency`, read-only, hidden, excluded from copying), `landed_cost_voucher_amount` (Currency, currency from company `default_currency`, read-only, excluded from copying, allowed on submitted records), `manufacturer` (Link, target Manufacturer), `manufacturer_part_no` (Data), `sales_invoice_item` (Data, read-only, excluded from copying). Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-592](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-592), [E-ACC-PINV-JE-593](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-593), [E-ACC-PINV-JE-594](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-594), [E-ACC-PINV-JE-595](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-595).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L739–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L739-L856) `<module>`

---

<a id="e-acc-pinv-je-616"></a>

### E-ACC-PINV-JE-616 · Purchase Invoice Item · product bundle fields

`data-model` · trigger `metadata` · applies to Purchase Invoice Item · confidence high

The Purchase Invoice Item schema specifies these fields and their constraints. It includes `product_bundle` (Link, target Product Bundle, read-only), `wip_composite_asset` (Link, target Asset), `material_request` (Link, target Material Request, read-only, excluded from copying), `material_request_item` (Data, read-only, hidden, excluded from copying), `sales_incoming_rate` (Currency, currency from company `default_currency`, hidden, excluded from copying), `distributed_discount_amount` (Currency, currency from currency). The incoming sales rate conveys the Sales Invoice valuation for internal transfers. Other fields declared in the cited lines are stated in [E-ACC-PINV-JE-601](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-601), [E-ACC-PINV-JE-602](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-602), [E-ACC-PINV-JE-603](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-603), [E-ACC-PINV-JE-604](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-604), [E-ACC-PINV-JE-605](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-605), [E-ACC-PINV-JE-606](/kb/rules/e-acc-pinv-je-5/#e-acc-pinv-je-606).

**Evidence** [purchase_invoice_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.py#L8-L8) `<module>`; [purchase_invoice_item.json L901–1002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L901-L1002) `<module>`

**Audit** round 3 (after the re-read): faithful, then corrected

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

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pinv-je-630"></a>

### E-ACC-PINV-JE-630 · Share Transfer · asset account

`data-model` · trigger `client` · applies to Share Transfer · confidence high

The Share Transfer form defines `asset_account` (Link, target Account). Display this field when `transfer_type` differs from Transfer and company is set.

**Conditions**

- Display this field when `transfer_type` differs from Transfer and company is set.

**Evidence** [share_transfer.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L17-L17) `<module>`; [share_transfer.json L83–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.json#L83-L89) `<module>`

---
