---
title: "E-ACC-SINV: rules 504 to 624"
description: "Rule catalogue for Sales invoice and point of sale, part 5 of 8."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 8 for [Sales invoice and point of sale](/kb/accounting/e-acc-sinv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-sinv-504"></a>

### E-ACC-SINV-504 · Sales Invoice · Show section_break_104

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `section_break_104` when `total_billing_amount` exceeds 0 or `total_billing_hours` exceeds 0. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `total_billing_amount` exceeds 0 or `total_billing_hours` exceeds 0.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L2065–2069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2065-L2069) `<module>`

---

<a id="e-acc-sinv-505"></a>

### E-ACC-SINV-505 · Sales Invoice · Show payments_section

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `payments_section`, `payments` when `is_pos` strictly equals 1. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `is_pos` strictly equals 1.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L1344–1354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1344-L1354) `<module>`; [sales_invoice.json L1369–1378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1369-L1378) `<module>`

---

<a id="e-acc-sinv-506"></a>

### E-ACC-SINV-506 · Sales Invoice · Apply the section collapse condition to payments_section

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

The Sales Invoice Payments section (`payments_section`) is shown only when `is_pos` equals numeric 1 strictly, and it is collapsible. Its collapse expression asks for `is_pos` to be unset, which is never true while the section is visible. So on each form refresh the visible section is collapsed, unless a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The point-of-sale flag equals numeric one, which controls visibility.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L1344–1354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1344-L1354) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-507"></a>

### E-ACC-SINV-507 · Sales Invoice · Show base_paid_amount

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `base_paid_amount`, `paid_amount` when `is_pos` is true or populated or `redeem_loyalty_points` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `is_pos` is true or populated or `redeem_loyalty_points` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L1385–1396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1385-L1396) `<module>`; [sales_invoice.json L1403–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1403-L1416) `<module>`

---

<a id="e-acc-sinv-508"></a>

### E-ACC-SINV-508 · Sales Invoice · Apply the section collapse condition to advances_section

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

The shipped Sales Invoice definition gives the section `advances_section` a collapse expression (true when the advances table (`advances`) has rows) but does not mark the section collapsible. The form applies collapse expressions only to collapsible sections, so this expression has no effect and the section is never collapsed by it.

**Conditions**

- The section has no collapsible flag.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L1276–1286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1276-L1286) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-509"></a>

### E-ACC-SINV-509 · Sales Invoice · Show only_include_allocated_payments

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `only_include_allocated_payments` when `allocate_advances_automatically` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `allocate_advances_automatically` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L2097–2104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2097-L2104) `<module>`

---

<a id="e-acc-sinv-510"></a>

### E-ACC-SINV-510 · Sales Invoice · Show get_advances

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `get_advances` when `allocate_advances_automatically` is false or empty. Otherwise the visibility condition is false.

**Conditions**

- `allocate_advances_automatically` is false or empty.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L1295–1303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1295-L1303) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-511"></a>

### E-ACC-SINV-511 · Sales Invoice · Apply the section collapse condition to write_off_section

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

The Sales Invoice Write Off section (`write_off_section`) is shown only when the point-of-sale flag (`is_pos`) is set. It is collapsible. Each time the form refreshes, the section is expanded when the write-off amount (`write_off_amount`) is populated and not zero and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The point-of-sale flag is set, which controls visibility.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L2074–2084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2074-L2084) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-512"></a>

### E-ACC-SINV-512 · Sales Invoice · Lock write_off_amount

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, lock `write_off_amount` when `write_off_outstanding_amount_automatically` is true or populated. Otherwise this condition imposes no edit restriction.

**Conditions**

- `write_off_outstanding_amount_automatically` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L1466–1476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1466-L1476) `<module>`

---

<a id="e-acc-sinv-513"></a>

### E-ACC-SINV-513 · Sales Invoice · Show loyalty_points

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

Redemption controls visibility of points, amount, redemption account and cost center. None copy forward. Points are integral, the amount is read-only in company default currency, and only the account among these four explicitly allows updates after submission.

**Conditions**

- The redemption flag must be on for these fields to appear.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L1026–1047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1026-L1047) `<module>`; [sales_invoice.json L1075–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1075-L1095) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-514"></a>

### E-ACC-SINV-514 · Sales Invoice · Show dont_create_loyalty_points

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `dont_create_loyalty_points` when `loyalty_program` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `loyalty_program` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L2118–2125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2118-L2125) `<module>`

---

<a id="e-acc-sinv-515"></a>

### E-ACC-SINV-515 · Sales Invoice · Show payment_terms_template

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `payment_terms_template`, `payment_schedule` when `is_pos` is false or empty and `is_return` is false or empty. Otherwise the visibility condition is false.

**Conditions**

- `is_pos` is false or empty and `is_return` is false or empty.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L1322–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1322-L1343) `<module>`

---

<a id="e-acc-sinv-516"></a>

### E-ACC-SINV-516 · Sales Invoice · Apply the section collapse condition to customer_po_details

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

The Sales Invoice Customer PO Details section (`customer_po_details`) is collapsible. Each time the form refreshes, the section is expanded when the customer purchase order number (`po_no`) is populated and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L469–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L469-L477) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-517"></a>

### E-ACC-SINV-517 · Sales Invoice · Show unrealized_profit_loss_account

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `unrealized_profit_loss_account`, `represents_company` when `is_internal_customer` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `is_internal_customer` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L1897–1917](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1897-L1917) `<module>`

---

<a id="e-acc-sinv-518"></a>

### E-ACC-SINV-518 · Sales Invoice · Apply the section collapse condition to commission_section

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

The Sales Invoice Commission section (`commission_section`) is collapsible. Each time the form refreshes, the section is expanded when `sales_partner` is populated and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L2307–2318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2307-L2318) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-acc-sinv-519"></a>

### E-ACC-SINV-519 · Sales Invoice · Apply the section collapse condition to sales_team_section

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

The Sales Invoice Sales Team section (`sales_team_section`) is collapsible. Each time the form refreshes, the section is expanded when the sales team table (`sales_team`) has rows and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L2297–2306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2297-L2306) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-520"></a>

### E-ACC-SINV-520 · Sales Invoice · Show update_auto_repeat_reference

`data-model` · trigger `client` · applies to Sales Invoice · confidence high

On the Sales Invoice form, show `update_auto_repeat_reference` when `auto_repeat` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `auto_repeat` is true or populated.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L1836–1844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1836-L1844) `<module>`

---

<a id="e-acc-sinv-521"></a>

### E-ACC-SINV-521 · Sales Invoice · initial values

`defaulting` · trigger `before_insert` · applies to Sales Invoice · confidence high

The Sales Invoice schema defines initial values. Initialize `is_pos`, `is_return`, `set_posting_time`, `update_billed_amount_in_sales_order`, `ignore_pricing_rule`, `update_stock`, `total_billing_amount`, `redeem_loyalty_points`, `allocate_advances_automatically`, `write_off_outstanding_amount_automatically`, `group_same_items`, `is_discounted`, `is_consolidated`, `is_internal_customer`, `is_debit_note`, `disable_rounded_total`, `ignore_default_payment_terms_template`, `is_cash_or_non_trade_discount`, `only_include_allocated_payments`, `use_company_roundoff_cost_center`, `dont_create_loyalty_points`, `is_created_using_pos`, `has_subcontracted`, `apply_tds`, `ignore_tax_withholding_threshold`, `override_tax_withholding_entries` to `0`. Initialize `update_billed_amount_in_delivery_note`, `update_outstanding_for_self` to `1`. Initialize `posting_date` to `Today`. Initialize `posting_time` to `Now`. Initialize `apply_discount_on` to `Grand Total`. Initialize `status` to `Draft`. Initialize `is_opening` to `No`.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L320–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L320-L330) `<module>`; [sales_invoice.json L341–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L341-L351) `<module>`; [sales_invoice.json L382–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L382-L420) `<module>`; [sales_invoice.json L460–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L460-L468) `<module>`; [sales_invoice.json L693–701](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L693-L701) `<module>`; [sales_invoice.json L722–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L722-L735) `<module>`; [sales_invoice.json L819–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L819-L829) `<module>`; [sales_invoice.json L1048–1057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1048-L1057) `<module>`; [sales_invoice.json L1096–1106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1096-L1106) `<module>`; [sales_invoice.json L1287–1294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1287-L1294) `<module>`; [sales_invoice.json L1488–1497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1488-L1497) `<module>`; [sales_invoice.json L1571–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1571-L1580) `<module>`; [sales_invoice.json L1643–1667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1643-L1667) `<module>`; [sales_invoice.json L1704–1717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1704-L1717) `<module>`; [sales_invoice.json L1872–1889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1872-L1889) `<module>`; [sales_invoice.json L1926–1940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1926-L1940) `<module>`; [sales_invoice.json L1963–1970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1963-L1970) `<module>`; [sales_invoice.json L1991–1997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1991-L1997) `<module>`; [sales_invoice.json L2097–2125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2097-L2125) `<module>`; [sales_invoice.json L2132–2141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2132-L2141) `<module>`; [sales_invoice.json L2188–2195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2188-L2195) `<module>`; [sales_invoice.json L2212–2219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2212-L2219) `<module>`; [sales_invoice.json L2229–2235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2229-L2235) `<module>`; [sales_invoice.json L2257–2268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2257-L2268) `<module>`

---

<a id="e-acc-sinv-522"></a>

### E-ACC-SINV-522 · Sales Invoice · linked defaults

`defaulting` · trigger `client, validate` · applies to Sales Invoice · confidence high

The Sales Invoice schema defines linked defaults. Populate `customer_name` from `customer.customer_name`. Populate `tax_id` from `customer.tax_id`. Populate `loyalty_program` from `customer.loyalty_program`. Populate `language` from `customer.language` only if empty. Populate `is_internal_customer` from `customer.is_internal_customer`. Populate `company_tax_id` from `company.tax_id`. Populate `represents_company` from `customer.represents_company`. The server applies the same fetches when a document with the link filled is saved or submitted: on a new or unsubmitted record the fetched values replace what was entered, except that a field marked to fetch only when empty keeps an existing value; on a submitted record only fields allowed to change after submission are refreshed.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L283–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L283-L306) `<module>`; [sales_invoice.json L1064–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1064-L1074) `<module>`; [sales_invoice.json L1581–1592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1581-L1592) `<module>`; [sales_invoice.json L1880–1896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1880-L1896) `<module>`; [sales_invoice.json L1907–1917](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1907-L1917) `<module>`; [document.py L3173–3175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3173-L3175) `Document.get_invalid_links`; [document.py L3203–3210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3203-L3210) `Document._get_link_values_to_fetch`

---

<a id="e-acc-sinv-523"></a>

### E-ACC-SINV-523 · Sales Invoice · changes after submission

`data-model` · trigger `validate` · applies to Sales Invoice · confidence high

The Sales Invoice schema defines changes after submission. The schema permits post-submission updates to `project`, `cost_center`, `po_no`, `po_date`, `loyalty_redemption_account`, `cash_bank_account`, `account_for_change_amount`, `write_off_account`, `letter_head`, `group_same_items`, `select_print_heading`, `sales_team`, `from_date`, `to_date`, `auto_repeat`, `update_auto_repeat_reference`, `unrealized_profit_loss_account`, `additional_discount_account`, `dispatch_address_name`, `dispatch_address`, `title` subject to access and validation.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L307–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L307-L319) `<module>`; [sales_invoice.json L373–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L373-L381) `<module>`; [sales_invoice.json L478–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L478-L488) `<module>`; [sales_invoice.json L495–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L495-L502) `<module>`; [sales_invoice.json L1075–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1075-L1085) `<module>`; [sales_invoice.json L1355–1368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1355-L1368) `<module>`; [sales_invoice.json L1455–1465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1455-L1465) `<module>`; [sales_invoice.json L1504–1513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1504-L1513) `<module>`; [sales_invoice.json L1559–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1559-L1580) `<module>`; [sales_invoice.json L1599–1612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1599-L1612) `<module>`; [sales_invoice.json L1778–1789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1778-L1789) `<module>`; [sales_invoice.json L1798–1817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1798-L1817) `<module>`; [sales_invoice.json L1824–1844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1824-L1844) `<module>`; [sales_invoice.json L1897–1906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1897-L1906) `<module>`; [sales_invoice.json L1941–1962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1941-L1962) `<module>`; [sales_invoice.json L2351–2358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2351-L2358) `<module>`

---

<a id="e-acc-sinv-524"></a>

### E-ACC-SINV-524 · Sales Invoice · field precision

`data-model` · trigger `validate` · applies to Sales Invoice · confidence high

The Sales Invoice schema defines field precision. Use 9 decimal places for `conversion_rate`, `plc_conversion_rate`.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L639–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L639-L651) `<module>`; [sales_invoice.json L682–692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L682-L692) `<module>`

---

<a id="e-acc-sinv-525"></a>

### E-ACC-SINV-525 · Sales Invoice · copy exclusions

`data-model` · trigger `validate` · applies to Sales Invoice · confidence high

The Sales Invoice schema defines copy exclusions. Omit `naming_series`, `is_return`, `posting_date`, `posting_time`, `due_date`, `amended_from`, `return_against`, `po_no`, `other_charges_calculation`, `loyalty_points`, `loyalty_amount`, `redeem_loyalty_points`, `loyalty_program`, `loyalty_redemption_account`, `loyalty_redemption_cost_center`, `base_rounding_adjustment`, `rounding_adjustment`, `outstanding_amount`, `payment_terms_template`, `payment_schedule`, `base_paid_amount`, `paid_amount`, `base_change_amount`, `change_amount`, `write_off_amount`, `base_write_off_amount`, `select_print_heading`, `inter_company_invoice_reference`, `is_discounted`, `status`, `party_account_currency`, `remarks`, `from_date`, `to_date`, `auto_repeat`, `against_income_account`, `dont_create_loyalty_points`, `update_outstanding_for_self`, `item_wise_tax_details`, `title` when copying the document.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L253–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L253-L267) `<module>`; [sales_invoice.json L341–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L341-L351) `<module>`; [sales_invoice.json L382–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L382-L409) `<module>`; [sales_invoice.json L421–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L421-L459) `<module>`; [sales_invoice.json L478–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L478-L488) `<module>`; [sales_invoice.json L973–983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L973-L983) `<module>`; [sales_invoice.json L1026–1057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1026-L1057) `<module>`; [sales_invoice.json L1064–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1064-L1095) `<module>`; [sales_invoice.json L1153–1164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1153-L1164) `<module>`; [sales_invoice.json L1214–1225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1214-L1225) `<module>`; [sales_invoice.json L1263–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1263-L1275) `<module>`; [sales_invoice.json L1322–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1322-L1343) `<module>`; [sales_invoice.json L1385–1396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1385-L1396) `<module>`; [sales_invoice.json L1403–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1403-L1416) `<module>`; [sales_invoice.json L1426–1437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1426-L1437) `<module>`; [sales_invoice.json L1444–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1444-L1454) `<module>`; [sales_invoice.json L1466–1487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1466-L1487) `<module>`; [sales_invoice.json L1599–1612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1599-L1612) `<module>`; [sales_invoice.json L1622–1632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1622-L1632) `<module>`; [sales_invoice.json L1643–1667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1643-L1667) `<module>`; [sales_invoice.json L1692–1703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1692-L1703) `<module>`; [sales_invoice.json L1726–1736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1726-L1736) `<module>`; [sales_invoice.json L1798–1817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1798-L1817) `<module>`; [sales_invoice.json L1824–1835](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1824-L1835) `<module>`; [sales_invoice.json L1845–1857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1845-L1857) `<module>`; [sales_invoice.json L2118–2125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2118-L2125) `<module>`; [sales_invoice.json L2132–2141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2132-L2141) `<module>`; [sales_invoice.json L2220–2228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2220-L2228) `<module>`; [sales_invoice.json L2351–2358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2351-L2358) `<module>`

---

<a id="e-acc-sinv-526"></a>

### E-ACC-SINV-526 · Sales Invoice · link permission exceptions

`permission` · trigger `validate` · applies to Sales Invoice · confidence high

The Sales Invoice schema defines link permission exceptions. Skip user permission filtering for `amended_from`, `unrealized_profit_loss_account`, `represents_company`, `set_target_warehouse`.

**Evidence** [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L433–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L433-L446) `<module>`; [sales_invoice.json L1897–1925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1897-L1925) `<module>`

---

<a id="e-acc-sinv-527"></a>

### E-ACC-SINV-527 · Sales Invoice Advance · record structure

`data-model` · trigger `validate` · applies to Sales Invoice Advance · confidence high

Sales Invoice Advance is a child table. The schema marks no field as unconditionally required.

**Evidence** [sales_invoice_advance.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_advance/sales_invoice_advance.py#L8-L9) `<module>`; [sales_invoice_advance.json L21–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_advance/sales_invoice_advance.json#L21-L123) `<module>`; [sales_invoice_advance.json L127–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_advance/sales_invoice_advance.json#L127-L127) `<module>`; [sales_invoice_advance.json L132–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_advance/sales_invoice_advance.json#L132-L132) `<module>`; [sales_invoice_advance.json L136–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_advance/sales_invoice_advance.json#L136-L137) `<module>`

---

<a id="e-acc-sinv-528"></a>

### E-ACC-SINV-528 · Sales Invoice Advance · Show exchange_gain_loss

`data-model` · trigger `client` · applies to Sales Invoice Advance · confidence high

On the Sales Invoice Advance form, show `exchange_gain_loss`, `ref_exchange_rate` when `exchange_gain_loss` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `exchange_gain_loss` is true or populated.

**Evidence** [sales_invoice_advance.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_advance/sales_invoice_advance.py#L8-L9) `<module>`; [sales_invoice_advance.json L101–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_advance/sales_invoice_advance.json#L101-L116) `<module>`

---

<a id="e-acc-sinv-529"></a>

### E-ACC-SINV-529 · Sales Invoice Advance · lower bounds

`data-model` · trigger `validate` · applies to Sales Invoice Advance · confidence high

The Sales Invoice Advance schema defines lower bounds. Require a nonnegative value for `ref_exchange_rate`.

**Evidence** [sales_invoice_advance.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_advance/sales_invoice_advance.py#L8-L9) `<module>`; [sales_invoice_advance.json L109–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_advance/sales_invoice_advance.json#L109-L116) `<module>`

---

<a id="e-acc-sinv-530"></a>

### E-ACC-SINV-530 · Sales Invoice Advance · copy exclusions

`data-model` · trigger `validate` · applies to Sales Invoice Advance · confidence high

The Sales Invoice Advance schema defines copy exclusions. Omit `reference_type`, `reference_name`, `remarks`, `reference_row`, `advance_amount`, `allocated_amount` when copying the document.

**Evidence** [sales_invoice_advance.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_advance/sales_invoice_advance.py#L8-L9) `<module>`; [sales_invoice_advance.json L21–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_advance/sales_invoice_advance.json#L21-L69) `<module>`; [sales_invoice_advance.json L74–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_advance/sales_invoice_advance.json#L74-L100) `<module>`

---

<a id="e-acc-sinv-531"></a>

### E-ACC-SINV-531 · Sales Invoice Item · record structure

`data-model` · trigger `validate` · applies to Sales Invoice Item · confidence high

Sales Invoice Item is a child table. The schema always marks the following fields as required — `item_name`, `uom`, `conversion_factor`, `rate`, `amount`, `base_rate`, `base_amount`, `income_account`, `cost_center`.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L4-L4) `<module>`; [sales_invoice_item.json L133–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L133-L279) `<module>`; [sales_invoice_item.json L280–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L280-L427) `<module>`; [sales_invoice_item.json L428–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L428-L570) `<module>`; [sales_invoice_item.json L571–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L571-L712) `<module>`; [sales_invoice_item.json L713–860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L713-L860) `<module>`; [sales_invoice_item.json L861–1002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L861-L1002) `<module>`; [sales_invoice_item.json L1003–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L1003-L1074) `<module>`; [sales_invoice_item.json L1078–1078](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L1078-L1078) `<module>`; [sales_invoice_item.json L1083–1083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L1083-L1083) `<module>`; [sales_invoice_item.json L1088–1089](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L1088-L1089) `<module>`

---

<a id="e-acc-sinv-532"></a>

### E-ACC-SINV-532 · Sales Invoice Item · document identifier

`naming` · trigger `autoname` · applies to Sales Invoice Item · confidence high

Use a random hash name for each child record. The schema declares no business numbering series for the item.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L4-L4) `<module>`; [sales_invoice_item.json L1078–1078](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L1078-L1078) `<module>`; [sales_invoice_item.json L1083–1083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L1083-L1083) `<module>`; [sales_invoice_item.json L1088–1089](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L1088-L1089) `<module>`

---

<a id="e-acc-sinv-533"></a>

### E-ACC-SINV-533 · Sales Invoice Item · Show has_item_scanned

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

On the Sales Invoice Item form, show `has_item_scanned` when `barcode` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `barcode` is true or populated.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L935–942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L935-L942) `<module>`

---

<a id="e-acc-sinv-534"></a>

### E-ACC-SINV-534 · Sales Invoice Item · Show stock_uom

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

On the Sales Invoice Item form, show `stock_uom`, `conversion_factor`, `stock_qty`, `stock_uom_rate` when `uom` differs from `stock_uom`. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `uom` differs from `stock_uom`.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L211–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L211-L219) `<module>`; [sales_invoice_item.json L231–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L231-L248) `<module>`; [sales_invoice_item.json L882–891](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L882-L891) `<module>`

---

<a id="e-acc-sinv-535"></a>

### E-ACC-SINV-535 · Sales Invoice Item · Apply the section collapse condition to discount_and_margin

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item Discount and Margin section (`discount_and_margin`) is collapsible. Each time the form refreshes, the section is expanded when any of `margin_type`, `discount_amount` or `distributed_discount_amount` is populated and not zero and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L273–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L273-L279) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-536"></a>

### E-ACC-SINV-536 · Sales Invoice Item · Show margin_type

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

On the Sales Invoice Item form, show `margin_type`, `discount_percentage`, `discount_amount` when `price_list_rate` is true or populated. Otherwise the visibility condition is false. Margin type allows blank, percentage or amount. The percentage has no explicit precision here and the discount amount uses document currency.

**Conditions**

- `price_list_rate` is true or populated.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L280–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L280-L287) `<module>`; [sales_invoice_item.json L308–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L308-L324) `<module>`

---

<a id="e-acc-sinv-537"></a>

### E-ACC-SINV-537 · Sales Invoice Item · Show margin_rate_or_amount

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

On the Sales Invoice Item form, show `margin_rate_or_amount` when `margin_type` is true or populated and `price_list_rate` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `margin_type` is true or populated and `price_list_rate` is true or populated.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L288–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L288-L294) `<module>`

---

<a id="e-acc-sinv-538"></a>

### E-ACC-SINV-538 · Sales Invoice Item · Show rate_with_margin

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

On the Sales Invoice Item form, show `rate_with_margin`, `base_rate_with_margin` when `margin_type` is true or populated and `price_list_rate` is true or populated and `margin_rate_or_amount` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `margin_type` is true or populated and `price_list_rate` is true or populated and `margin_rate_or_amount` is true or populated.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L295–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L295-L303) `<module>`; [sales_invoice_item.json L325–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L325-L333) `<module>`

---

<a id="e-acc-sinv-539"></a>

### E-ACC-SINV-539 · Sales Invoice Item · Show allow_zero_valuation_rate

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

On the Sales Invoice Item form, show `allow_zero_valuation_rate`, `warehouse_and_reference` when parent `update_stock` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- Parent `update_stock` is true or populated.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L590–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L590-L597) `<module>`; [sales_invoice_item.json L638–646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L638-L646) `<module>`

---

<a id="e-acc-sinv-540"></a>

### E-ACC-SINV-540 · Sales Invoice Item · Apply the section collapse condition to drop_ship

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item Drop Ship section (`drop_ship`) is collapsible. Each time the form refreshes, the section is expanded when `delivered_by_supplier` equals 1 and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L444–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L444-L450) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-541"></a>

### E-ACC-SINV-541 · Sales Invoice Item · Show finance_book

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

On the Sales Invoice Item form, show `finance_book` when `asset` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `asset` is true or populated.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L826–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L826-L832) `<module>`

---

<a id="e-acc-sinv-542"></a>

### E-ACC-SINV-542 · Sales Invoice Item · Apply the section collapse condition to deferred_revenue

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item Deferred Revenue section (`deferred_revenue`) is collapsible. Each time the form refreshes, the section is expanded when `enable_deferred_revenue` is set and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The section is marked collapsible and has a collapse expression.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L512–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L512-L518) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-543"></a>

### E-ACC-SINV-543 · Sales Invoice Item · Show deferred_revenue_account

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

On the Sales Invoice Item form, show `deferred_revenue_account`, `service_stop_date`, `service_start_date`, `service_end_date` when `enable_deferred_revenue` is true or populated. Otherwise the visibility condition is false.

**Conditions**

- `enable_deferred_revenue` is true or populated.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L519–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L519-L533) `<module>`; [sales_invoice_item.json L544–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L544-L557) `<module>`

---

<a id="e-acc-sinv-544"></a>

### E-ACC-SINV-544 · Sales Invoice Item · Apply the section collapse condition to warehouse_and_reference

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

The Stock Details section (`warehouse_and_reference`) of a Sales Invoice Item row form is shown only when the parent invoice updates stock (`update_stock`). It is collapsible. Each time the form refreshes, the section is expanded when `serial_no` or `batch_no` is populated and collapsed otherwise. A collapsed result is overridden, and the section stays open, when a mandatory field in it has no value or the user has expanded it.

**Conditions**

- The parent invoice updates stock, which controls visibility.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L590–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L590-L597) `<module>`; [layout.js L505–523](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/layout.js#L505-L523) `<module>`

---

<a id="e-acc-sinv-545"></a>

### E-ACC-SINV-545 · Sales Invoice Item · Show target_warehouse

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

The target warehouse has a dependency on an internal customer at the parent level but is also marked hidden. Meeting the dependency alone does not expose it.

**Conditions**

- Parent `is_internal_customer` is true or populated.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L608–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L608-L618) `<module>`

---

<a id="e-acc-sinv-546"></a>

### E-ACC-SINV-546 · Sales Invoice Item · Show quality_inspection

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

On the Sales Invoice Item form, show `quality_inspection` when `__islocal` is false or empty. Otherwise the visibility condition is false.

**Conditions**

- `__islocal` is false or empty.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L619–626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L619-L626) `<module>`

---

<a id="e-acc-sinv-547"></a>

### E-ACC-SINV-547 · Sales Invoice Item · Show pick_serial_and_batch

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

On the Sales Invoice Item form, show `pick_serial_and_batch` when `use_serial_batch_fields` strictly equals 0 and `docstatus` strictly equals 0. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `use_serial_batch_fields` strictly equals 0 and `docstatus` strictly equals 0.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L953–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L953-L958) `<module>`

---

<a id="e-acc-sinv-548"></a>

### E-ACC-SINV-548 · Sales Invoice Item · Show serial_and_batch_bundle

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

On the Sales Invoice Item form, show `serial_and_batch_bundle` when `use_serial_batch_fields` strictly equals 0 or `docstatus` strictly equals 1. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `use_serial_batch_fields` strictly equals 0 or `docstatus` strictly equals 1.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L943–952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L943-L952) `<module>`

---

<a id="e-acc-sinv-549"></a>

### E-ACC-SINV-549 · Sales Invoice Item · Show incoming_rate

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

On the Sales Invoice Item form, show `incoming_rate` when parent `is_return` is true or populated and parent `update_stock` is true or populated and parent `return_against` is false or empty. Otherwise the visibility condition is false.

**Conditions**

- Parent `is_return` is true or populated and parent `update_stock` is true or populated and parent `return_against` is false or empty.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L872–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L872-L881) `<module>`

---

<a id="e-acc-sinv-550"></a>

### E-ACC-SINV-550 · Sales Invoice Item · Show section_break_eoec

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

On the Sales Invoice Item form, show `section_break_eoec` when `use_serial_batch_fields` strictly equals 1 and parent `update_stock` strictly equals 1. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates `use_serial_batch_fields` strictly equals 1 and parent `update_stock` strictly equals 1.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L966–970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L966-L970) `<module>`

---

<a id="e-acc-sinv-551"></a>

### E-ACC-SINV-551 · Sales Invoice Item · Show sales_invoice_item

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

On the Sales Invoice Item form, show `sales_invoice_item` when parent `update_stock` equals 1. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates parent `update_stock` equals 1.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L861–871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L861-L871) `<module>`

---

<a id="e-acc-sinv-552"></a>

### E-ACC-SINV-552 · Sales Invoice Item · Show internal_transfer_section

`data-model` · trigger `client` · applies to Sales Invoice Item · confidence high

On the Sales Invoice Item form, show `internal_transfer_section` when parent `is_internal_customer` equals 1. Otherwise the visibility condition is false.

**Conditions**

- The form evaluates parent `is_internal_customer` equals 1.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L908–914](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L908-L914) `<module>`

---

<a id="e-acc-sinv-553"></a>

### E-ACC-SINV-553 · Sales Invoice Item · initial values

`defaulting` · trigger `before_insert` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item schema defines initial values. Initialize `is_free_item`, `delivered_by_supplier`, `enable_deferred_revenue`, `allow_zero_valuation_rate`, `is_fixed_asset`, `page_break`, `grant_commission`, `has_item_scanned`, `use_serial_batch_fields`, `mapped_additional_discount_amount` to `0`. Initialize `apply_tds` to `1`. Initialize `cost_center` to `:Company`.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L396–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L396-L403) `<module>`; [sales_invoice_item.json L451–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L451-L458) `<module>`; [sales_invoice_item.json L498–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L498-L511) `<module>`; [sales_invoice_item.json L534–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L534-L539) `<module>`; [sales_invoice_item.json L638–646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L638-L646) `<module>`; [sales_invoice_item.json L774–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L774-L783) `<module>`; [sales_invoice_item.json L794–803](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L794-L803) `<module>`; [sales_invoice_item.json L899–907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L899-L907) `<module>`; [sales_invoice_item.json L935–942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L935-L942) `<module>`; [sales_invoice_item.json L959–965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L959-L965) `<module>`; [sales_invoice_item.json L983–993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L983-L993) `<module>`; [sales_invoice_item.json L1048–1055](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L1048-L1055) `<module>`

---

<a id="e-acc-sinv-554"></a>

### E-ACC-SINV-554 · Sales Invoice Item · linked defaults

`defaulting` · trigger `client, validate` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item schema defines linked defaults. Populate `image` from `item_code.image`. Populate `grant_commission` from `item_code.grant_commission`. The server applies the same fetches when a document with the link filled is saved or submitted: on a new or unsubmitted record the fetched values replace what was entered, except that a field marked to fetch only when empty keeps an existing value; on a submitted record only fields allowed to change after submission are refreshed.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L189–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L189-L195) `<module>`; [sales_invoice_item.json L899–907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L899-L907) `<module>`; [document.py L3173–3175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3173-L3175) `Document.get_invalid_links`; [document.py L3203–3210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3203-L3210) `Document._get_link_values_to_fetch`

---

<a id="e-acc-sinv-555"></a>

### E-ACC-SINV-555 · Sales Invoice Item · changes after submission

`data-model` · trigger `validate` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item schema defines changes after submission. The schema permits post-submission updates to `income_account`, `expense_account`, `cost_center`, `service_stop_date`, `actual_batch_qty`, `actual_qty`, `page_break`, `project`, `discount_account`, `company_total_stock` subject to access and validation.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L465–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L465-L486) `<module>`; [sales_invoice_item.json L498–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L498-L511) `<module>`; [sales_invoice_item.json L526–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L526-L533) `<module>`; [sales_invoice_item.json L685–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L685-L706) `<module>`; [sales_invoice_item.json L794–803](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L794-L803) `<module>`; [sales_invoice_item.json L853–860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L853-L860) `<module>`; [sales_invoice_item.json L892–898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L892-L898) `<module>`; [sales_invoice_item.json L1003–1011](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L1003-L1011) `<module>`

---

<a id="e-acc-sinv-556"></a>

### E-ACC-SINV-556 · Sales Invoice Item · lower bounds

`data-model` · trigger `validate` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item schema defines lower bounds. Require a nonnegative value for `incoming_rate`.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L872–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L872-L881) `<module>`

---

<a id="e-acc-sinv-557"></a>

### E-ACC-SINV-557 · Sales Invoice Item · field precision

`data-model` · trigger `validate` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item schema defines field precision. Use 9 decimal places for `conversion_factor`, `mapped_additional_discount_amount`.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L231–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L231-L239) `<module>`; [sales_invoice_item.json L983–993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L983-L993) `<module>`

---

<a id="e-acc-sinv-558"></a>

### E-ACC-SINV-558 · Sales Invoice Item · copy exclusions

`data-model` · trigger `validate` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item schema defines copy exclusions. Omit `stock_qty`, `service_stop_date`, `service_start_date`, `service_end_date`, `target_warehouse`, `quality_inspection`, `allow_zero_valuation_rate`, `serial_no`, `actual_batch_qty`, `actual_qty`, `sales_order`, `so_detail`, `delivery_note`, `dn_detail`, `is_fixed_asset`, `page_break`, `asset_gross_value`, `asset_value_after_depreciation`, `sales_invoice_item`, `incoming_rate`, `stock_uom_rate`, `serial_and_batch_bundle`, `company_total_stock`, `pos_invoice_item`, `pos_invoice`, `against_pick_list`, `pick_list_item` when copying the document.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L240–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L240-L248) `<module>`; [sales_invoice_item.json L526–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L526-L533) `<module>`; [sales_invoice_item.json L544–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L544-L557) `<module>`; [sales_invoice_item.json L608–626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L608-L626) `<module>`; [sales_invoice_item.json L638–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L638-L654) `<module>`; [sales_invoice_item.json L685–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L685-L706) `<module>`; [sales_invoice_item.json L713–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L713-L736) `<module>`; [sales_invoice_item.json L741–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L741-L764) `<module>`; [sales_invoice_item.json L774–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L774-L783) `<module>`; [sales_invoice_item.json L794–803](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L794-L803) `<module>`; [sales_invoice_item.json L833–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L833-L852) `<module>`; [sales_invoice_item.json L861–891](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L861-L891) `<module>`; [sales_invoice_item.json L943–952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L943-L952) `<module>`; [sales_invoice_item.json L1003–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L1003-L1020) `<module>`; [sales_invoice_item.json L1025–1033](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L1025-L1033) `<module>`; [sales_invoice_item.json L1056–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L1056-L1074) `<module>`

---

<a id="e-acc-sinv-559"></a>

### E-ACC-SINV-559 · Sales Invoice Item · link permission exceptions

`permission` · trigger `validate` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item schema defines link permission exceptions. Skip user permission filtering for `target_warehouse`, `sales_invoice_item`, `pos_invoice_item`.

**Evidence** [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`; [sales_invoice_item.json L608–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L608-L618) `<module>`; [sales_invoice_item.json L861–871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L861-L871) `<module>`; [sales_invoice_item.json L1012–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L1012-L1020) `<module>`

---

<a id="e-acc-sinv-560"></a>

### E-ACC-SINV-560 · Sales Invoice Payment · record structure

`data-model` · trigger `validate` · applies to Sales Invoice Payment · confidence high

Each payment child requires a payment mode and amount. Amount defaults to zero in document currency and is shown for POS or Sales Invoice parents. Fetch type from the mode. Account, company-currency base amount, clearance date and the hidden default flag are read-only. Base amount and clearance date do not copy, the flag starts off and reference number is optional.

**Conditions**

- Amount visibility requires a POS Invoice or Sales Invoice parent.

**Evidence** [sales_invoice_payment.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_payment/sales_invoice_payment.py#L8-L9) `<module>`; [sales_invoice_payment.json L19–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_payment/sales_invoice_payment.json#L19-L86) `<module>`; [sales_invoice_payment.json L91–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_payment/sales_invoice_payment.json#L91-L91) `<module>`; [sales_invoice_payment.json L96–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_payment/sales_invoice_payment.json#L96-L97) `<module>`; [sales_invoice_payment.json L27–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_payment/sales_invoice_payment.json#L27-L36) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-562"></a>

### E-ACC-SINV-562 · Sales Invoice Payment · initial values

`defaulting` · trigger `before_insert` · applies to Sales Invoice Payment · confidence high

The Sales Invoice Payment schema defines initial values. Initialize `amount`, `default` to `0`.

**Evidence** [sales_invoice_payment.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_payment/sales_invoice_payment.py#L8-L9) `<module>`; [sales_invoice_payment.json L27–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_payment/sales_invoice_payment.json#L27-L36) `<module>`; [sales_invoice_payment.json L72–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_payment/sales_invoice_payment.json#L72-L79) `<module>`

---

<a id="e-acc-sinv-563"></a>

### E-ACC-SINV-563 · Sales Invoice Payment · linked defaults

`defaulting` · trigger `client, validate` · applies to Sales Invoice Payment · confidence high

The Sales Invoice Payment schema defines linked defaults. Populate `type` from `mode_of_payment.type`. The server applies the same fetches when a document with the link filled is saved or submitted: on a new or unsubmitted record the fetched values replace what was entered, except that a field marked to fetch only when empty keeps an existing value; on a submitted record only fields allowed to change after submission are refreshed.

**Evidence** [sales_invoice_payment.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_payment/sales_invoice_payment.py#L8-L9) `<module>`; [sales_invoice_payment.json L49–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_payment/sales_invoice_payment.json#L49-L54) `<module>`; [document.py L3173–3175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3173-L3175) `Document.get_invalid_links`; [document.py L3203–3210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3203-L3210) `Document._get_link_values_to_fetch`

---

<a id="e-acc-sinv-564"></a>

### E-ACC-SINV-564 · Sales Invoice Payment · copy exclusions

`data-model` · trigger `validate` · applies to Sales Invoice Payment · confidence high

The Sales Invoice Payment schema defines copy exclusions. Omit `base_amount`, `clearance_date` when copying the document.

**Evidence** [sales_invoice_payment.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_payment/sales_invoice_payment.py#L8-L9) `<module>`; [sales_invoice_payment.json L55–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_payment/sales_invoice_payment.json#L55-L71) `<module>`

---

<a id="e-acc-sinv-565"></a>

### E-ACC-SINV-565 · Sales Invoice Reference · record structure

`data-model` · trigger `validate` · applies to Sales Invoice Reference · confidence high

Sales Invoice Reference is a child table. The schema always marks the following fields as required — `sales_invoice`, `posting_date`, `customer`, `grand_total`. Renaming is allowed.

**Evidence** [sales_invoice_reference.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_reference/sales_invoice_reference.py#L8-L9) `<module>`; [sales_invoice_reference.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_reference/sales_invoice_reference.json#L3-L3) `<module>`; [sales_invoice_reference.json L18–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_reference/sales_invoice_reference.json#L18-L69) `<module>`; [sales_invoice_reference.json L73–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_reference/sales_invoice_reference.json#L73-L73) `<module>`; [sales_invoice_reference.json L78–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_reference/sales_invoice_reference.json#L78-L78) `<module>`; [sales_invoice_reference.json L82–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_reference/sales_invoice_reference.json#L82-L83) `<module>`

---

<a id="e-acc-sinv-566"></a>

### E-ACC-SINV-566 · Sales Invoice Reference · initial values

`defaulting` · trigger `before_insert` · applies to Sales Invoice Reference · confidence high

The Sales Invoice Reference schema defines initial values. Initialize `is_return` to `0`.

**Evidence** [sales_invoice_reference.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_reference/sales_invoice_reference.py#L8-L9) `<module>`; [sales_invoice_reference.json L46–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_reference/sales_invoice_reference.json#L46-L53) `<module>`

---

<a id="e-acc-sinv-567"></a>

### E-ACC-SINV-567 · Sales Invoice Reference · linked defaults

`defaulting` · trigger `client, validate` · applies to Sales Invoice Reference · confidence high

The Sales Invoice Reference schema defines linked defaults. Populate `customer` from `sales_invoice.customer`. Populate `is_return` from `sales_invoice.is_return`. Populate `return_against` from `sales_invoice.return_against`. Populate `grand_total` from `sales_invoice.grand_total`. The server applies the same fetches when a document with the link filled is saved or submitted: on a new or unsubmitted record the fetched values replace what was entered, except that a field marked to fetch only when empty keeps an existing value; on a submitted record only fields allowed to change after submission are refreshed.

**Evidence** [sales_invoice_reference.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_reference/sales_invoice_reference.py#L8-L9) `<module>`; [sales_invoice_reference.json L37–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_reference/sales_invoice_reference.json#L37-L69) `<module>`; [document.py L3173–3175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3173-L3175) `Document.get_invalid_links`; [document.py L3203–3210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3203-L3210) `Document._get_link_values_to_fetch`

---

<a id="e-acc-sinv-568"></a>

### E-ACC-SINV-568 · Sales Invoice Timesheet · record structure

`data-model` · trigger `validate` · applies to Sales Invoice Timesheet · confidence high

Sales Invoice Timesheet is a child table. The schema marks no field as unconditionally required. Change tracking is enabled.

**Evidence** [sales_invoice_timesheet.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_timesheet/sales_invoice_timesheet.py#L8-L9) `<module>`; [sales_invoice_timesheet.json L25–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_timesheet/sales_invoice_timesheet.json#L25-L116) `<module>`; [sales_invoice_timesheet.json L121–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_timesheet/sales_invoice_timesheet.json#L121-L121) `<module>`; [sales_invoice_timesheet.json L126–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_timesheet/sales_invoice_timesheet.json#L126-L129) `<module>`

---

<a id="e-acc-sinv-569"></a>

### E-ACC-SINV-569 · Sales Invoice Timesheet · changes after submission

`data-model` · trigger `validate` · applies to Sales Invoice Timesheet · confidence high

The Sales Invoice Timesheet schema defines changes after submission. The schema permits post-submission updates to `timesheet_detail` subject to access and validation. This field is also hidden and read-only.

**Evidence** [sales_invoice_timesheet.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_timesheet/sales_invoice_timesheet.py#L8-L9) `<module>`; [sales_invoice_timesheet.json L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_timesheet/sales_invoice_timesheet.json#L48-L56) `<module>`

---

<a id="e-acc-sinv-570"></a>

### E-ACC-SINV-570 · Initialize closing form

`defaulting` · trigger `client` · applies to POS Closing Entry · confidence high

Ignore merge logs and Sales Invoice in cancel-all. Offer submitted Open openings only. Set draft end to system time except amendments. On submitted documents fill missing posting date and time with current values. On completion event reload and show stored failure text only for Failed with a message.

**Conditions**

- Offer submitted Open openings only.
- Set draft end to system time except amendments.
- On completion event reload and show stored failure text only for Failed with a message.

**Steps**

1. Ignore merge logs and Sales Invoice in cancel-all.
2. Offer submitted Open openings only.
3. Set draft end to system time except amendments.
4. On submitted documents fill missing posting date and time with current values.
5. On completion event reload and show stored failure text only for Failed with a message.

**Evidence** [pos_closing_entry.js L4–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.js#L4-L33) `<module>`

---

<a id="e-acc-sinv-571"></a>

### E-ACC-SINV-571 · Recover interrupted closing

`automation` · trigger `client` · applies to POS Closing Entry · confidence high

Offer retry for positive document status with Failed state or the server stuck indicator. Explain interruption for stuck work, otherwise link to error details. Call retry and reload on completion.

**Conditions**

- Explain interruption for stuck work, otherwise link to error details.

**Steps**

1. Offer retry for positive document status with Failed state or the server stuck indicator.
2. Explain interruption for stuck work, otherwise link to error details.
3. Call retry and reload on completion.

**Evidence** [pos_closing_entry.js L36–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.js#L36-L65) `<module>`

---

<a id="e-acc-sinv-572"></a>

### E-ACC-SINV-572 · Load closing reconciliation

`defaulting` · trigger `client` · applies to POS Closing Entry · confidence high

With the opening, both period bounds and the user present, clear the reference, reconciliation and tax tables and zero the totals. Freeze the form, then for each balance row of the opening add a reconciliation row whose opening and expected amounts are the opening amount, leaving the closing amount unset. Fetch the session data for the supplied timestamps, profile and user, then unfreeze. With any prerequisite missing the form is left alone.

**Steps**

1. With opening, both bounds and user present clear reference, payment and tax tables and zero totals.
2. Freeze the form, seed each opening mode with opening and expected values equal to its float, fetch session data for the supplied timestamps, profile and user then unfreeze.
3. Missing prerequisites leave the form alone.

**Evidence** [pos_closing_entry.js L68–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.js#L68-L117) `<module>`; [pos_closing_entry.js L179–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.js#L179-L188) `<module>`

---

<a id="e-acc-sinv-573"></a>

### E-ACC-SINV-573 · Accumulate reference totals

`calculation` · trigger `client` · applies to POS Closing Entry · confidence high

Append separate receipt and direct sale references with name, posting date, customer, amount and return metadata. Append account tax amounts separately. Accumulate grand total, net total, quantity and taxes separately after numeric conversion without further rounding here.

**Conditions**

- Each returned invoice contributes even when its values are negative.

**Steps**

1. Append separate receipt and direct sale references with name, posting date, customer, amount and return metadata.
2. Append account tax amounts separately.

**Formula**

Add numeric invoice grand and net totals, total quantity and total taxes to the respective running totals.

**Evidence** [pos_closing_entry.js L127–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.js#L127-L148) `<module>`; [pos_closing_entry.js L170–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.js#L170-L177) `<module>`

---

<a id="e-acc-sinv-574"></a>

### E-ACC-SINV-574 · Cashier variance

`calculation` · trigger `client` · applies to POS Closing Entry Detail, POS Closing Entry · confidence high

Add received amount to the first matching mode’s expected amount, copy that to closing and zero the difference. For unmatched modes append zero opening and set expected and closing to received. Recalculate variance when closing amount is edited. The new-row branch does not explicitly set difference. Opening modes absent from the result retain their initial closing values. Such opening-only rows therefore carry no counted amount and no variance until the cashier enters one.

**Conditions**

- Recalculate variance when closing amount is edited.

**Steps**

1. Add received amount to the first matching mode’s expected amount, copy that to closing and zero the difference.
2. For unmatched modes append zero opening and set expected and closing to received.
3. Recalculate variance when closing amount is edited.

**Formula**

Difference equals numeric `closing_amount` less `expected_amount`.

**Evidence** [pos_closing_entry.js L120–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.js#L120-L125) `<module>`; [pos_closing_entry.js L150–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.js#L150-L168) `<module>`; [pos_closing_entry.js L88–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.js#L88-L96) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-sinv-575"></a>

### E-ACC-SINV-575 · Receipt form initialization

`defaulting` · trigger `client` · applies to POS Invoice · confidence high

Company changes refresh letterhead and dimensions and clear header warehouse and charges. Exclude merge logs, closings and bundles from cancel-all. Initialize payments on new POS records outside the checkout page. Filter warehouses by company and coded items by profile, enabled sales status, no variants and no fixed assets. Load dimension filters and the profile default tender choice.

**Steps**

1. Company changes refresh letterhead and dimensions and clear header warehouse and charges.
2. Exclude merge logs, closings and bundles from cancel-all.
3. Initialize payments on new POS records outside the checkout page.
4. Filter warehouses by company and coded items by profile, enabled sales status, no variants and no fixed assets.
5. Load dimension filters and the profile default tender choice.

**Evidence** [pos_invoice.js L11–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L11-L68) `<module>`

---

<a id="e-acc-sinv-576"></a>

### E-ACC-SINV-576 · Profile customer scope

`defaulting` · trigger `client` · applies to POS Invoice · confidence high

After rendering or profile changes clear permitted groups if no profile. Otherwise load the profile, set the invoice company from it (which through the company handler clears the header warehouse and the charge template) and keep its expanded customer group names. Restrict the customer picker only when that list is nonempty. Submitted nonreturns offer return and, for Partly Paid, Overdue or Unpaid, collection. Local returns use the sales return print format and clear consolidation.

**Conditions**

- After rendering or profile changes clear permitted groups if no profile.
- Otherwise load profile company and expanded customer group names and restrict the customer picker only when that list is nonempty.

**Steps**

1. After rendering or profile changes clear permitted groups if no profile.
2. Otherwise load profile company and expanded customer group names and restrict the customer picker only when that list is nonempty.
3. Submitted nonreturns offer return and, for Partly Paid, Overdue or Unpaid, collection.
4. Local returns use the sales return print format and clear consolidation.

**Evidence** [pos_invoice.js L70–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L70-L109) `<module>`; [pos_invoice.js L167–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L167-L186) `<module>`

---

<a id="e-acc-sinv-577"></a>

### E-ACC-SINV-577 · Enable receipt payments

`defaulting` · trigger `client` · applies to POS Invoice · confidence high

When `is_pos` is set on the POS Invoice form, the browser disables automatic allocation of advances. A missing company resets `is_pos` and prompts the user for the company. Otherwise it asks the server method `set_missing_values` to fill the missing values. On successful default retrieval use a returned profile to set both print formats with empty fallback and copy print-before-payment and default-tender preferences. The browser assigns the response’s `campaign` to the invoice, although the server supplies `utm_campaign` instead. On success trigger stock, totals and any charge template before reapplying model defaults and labels. Separately, choosing a customer on the form requests the party details for the posting date, debtor account (`debit_to`), selling price list, POS profile and company address, and then applies pricing rules again. Nothing happens when the customer is empty or while party details are already being updated (`updating_party_details`).

**Conditions**

- POS defaults require POS and a company. Response options require a profile payload.
- Customer lookup requires a customer and no party update in progress.

**Refused when**

- No company resets the POS switch and asks for a company.

**Evidence** [pos_invoice.js L111–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L111-L164) `<module>`; [pos_invoice.py L813–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L813-L821) `POSInvoice.set_missing_values`; [pos_invoice.js L111–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L111-L143) `<module>`; [pos_invoice.js L145–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L145-L165) `<module>`

---

<a id="e-acc-sinv-578"></a>

### E-ACC-SINV-578 · Receipt payment recalculation

`calculation` · trigger `client` · applies to POS Invoice · confidence high

An amount edit or automatic write-off toggle clears both write-offs if automatic, then recalculates outstanding without the default option and recomputes write-off. Loyalty changes refresh outstanding and paid totals. A change edit recalculates write-off only above grand total. At or below grand total the change edit zeros both change fields.

**Conditions**

- An amount edit or automatic write-off toggle clears both write-offs if automatic, then recalculates outstanding without the default option and recomputes write-off.
- A change edit recalculates write-off only above grand total.

**Steps**

1. An amount edit or automatic write-off toggle clears both write-offs if automatic, then recalculates outstanding without the default option and recomputes write-off.
2. Loyalty changes refresh outstanding and paid totals.
3. A change edit recalculates write-off only above grand total.

**Formula**

When paid amount is at most grand total set both change amounts to zero.

**Evidence** [pos_invoice.js L188–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L188-L219) `<module>`

---

<a id="e-acc-sinv-579"></a>

### E-ACC-SINV-579 · Collection preview

`calculation` · trigger `client` · applies to POS Invoice · confidence high

The return action opens the mapped receipt. Seed collection with zero rows per profile method if a profile exists. Require mode and amount. Replace a null edit with zero and sum all dialog amounts. Use rounded or fallback grand total for preview.

**Conditions**

- Seed collection with zero rows per profile method if a profile exists.
- Require mode and amount.

**Steps**

1. The return action opens the mapped receipt.
2. Seed collection with zero rows per profile method if a profile exists.
3. Require mode and amount.
4. Replace a null edit with zero and sum all dialog amounts.
5. Use rounded or fallback grand total for preview.

**Formula**

Preview paid equals prior paid plus sum. Outstanding equals the positive part of prior outstanding minus sum. Change equals positive excess of preview paid over selected total.

**Evidence** [pos_invoice.js L221–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L221-L273) `<module>`; [pos_invoice.js L348–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L348-L358) `<module>`

---

<a id="e-acc-sinv-580"></a>

### E-ACC-SINV-580 · Submit collections

`integration` · trigger `client` · applies to POS Invoice · confidence high

Present editable mandatory payments and read-only original balances with change initially zero. Hide the dialog and send only nonzero lines to `update_payments`. Reload on success and alert on failure.

**Conditions**

- Present editable mandatory payments and read-only original balances with change initially zero.
- Hide the dialog and send only nonzero lines to `update_payments`.

**Steps**

1. Present editable mandatory payments and read-only original balances with change initially zero.
2. Hide the dialog and send only nonzero lines to `update_payments`.
3. Reload on success and alert on failure.

**Evidence** [pos_invoice.js L274–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L274-L346) `<module>`

---

<a id="e-acc-sinv-581"></a>

### E-ACC-SINV-581 · Load receipt redemption terms

`defaulting` · trigger `client` · applies to POS Invoice · confidence high

When redemption is selected with a customer fetch account, center and conversion factor using customer, program, posting date and company. When points change fetch a missing factor by program before recalculating.

**Conditions**

- When redemption is selected with a customer fetch account, center and conversion factor using customer, program, posting date and company.
- When points change fetch a missing factor by program before recalculating.

**Steps**

1. When redemption is selected with a customer fetch account, center and conversion factor using customer, program, posting date and company.
2. When points change fetch a missing factor by program before recalculating.

**Evidence** [pos_invoice.js L363–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L363-L408) `<module>`

---

<a id="e-acc-sinv-582"></a>

### E-ACC-SINV-582 · Cap receipt redemption

`calculation` · trigger `client` · applies to POS Invoice · confidence high

With a conversion factor round points times factor to loyalty amount precision. Compare against grand total less advances and write-off. Set the amount if allowed. A false grand total bypasses the ceiling. A false conversion factor leaves the amount alone.

**Conditions**

- Only a truthy conversion factor allows recalculation. The ceiling requires a truthy grand total.

**Steps**

1. With a conversion factor round points times factor to loyalty amount precision.
2. Compare against grand total less advances and write-off.
3. Set the amount if allowed.

**Refused when**

- With truthy grand total a higher redemption is refused and the maximum points are displayed.

**Formula**

Maximum displayed points equal the integer part of remaining value divided by factor.

**Evidence** [pos_invoice.js L410–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L410-L424) `<module>`

---

<a id="e-acc-sinv-583"></a>

### E-ACC-SINV-583 · Phone timeout fallback

`automation` · trigger `client` · applies to POS Invoice · confidence high

Require mobile, mark dirty and save before freezing and requesting payment. On failure unfreeze and notify. After 60000 milliseconds read request status and total once. If Paid and still frozen unfreeze, reload, submit checkout and display the total in document currency with zero places. A Paid response after the freeze has cleared does nothing. An unpaid response releases the form and suggests retrying.

**Conditions**

- Require mobile, mark dirty and save before freezing and requesting payment.
- After 60000 milliseconds read request status and total once.
- If Paid and still frozen unfreeze, reload, submit checkout and display the total in document currency with zero places.

**Steps**

1. Require mobile, mark dirty and save before freezing and requesting payment.
2. On failure unfreeze and notify.
3. After 60000 milliseconds read request status and total once.
4. If Paid and still frozen unfreeze, reload, submit checkout and display the total in document currency with zero places.

**Refused when**

- Missing mobile blocks the request.
- If the delayed read is not Paid release the form and invite another attempt.

**Evidence** [pos_invoice.js L426–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L426-L472) `<module>`

---

<a id="e-acc-sinv-584"></a>

### E-ACC-SINV-584 · Payment account refresh

`defaulting` · trigger `client` · applies to Sales Invoice Payment · confidence high

A change of tender mode calls the document’s account resolver and refreshes the payments table on callback.

**Evidence** [pos_invoice.js L475–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L475-L485) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-sinv-585"></a>

### E-ACC-SINV-585 · Manual merge controls

`integration` · trigger `client` · applies to POS Invoice, POS Invoice Merge Log · confidence high

Send checked receipts to the merge proposal service and open the first synchronized result. On the log restrict selections to submitted receipts for its customer with blank consolidation link. Changing the merge basis clears both customer and group.

**Steps**

1. Send checked receipts to the merge proposal service and open the first synchronized result.
2. On the log restrict selections to submitted receipts for its customer with blank consolidation link.
3. Changing the merge basis clears both customer and group.

**Evidence** [pos_invoice_list.js L32–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice_list.js#L32-L52) `<module>`; [pos_invoice_merge_log.js L4–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.js#L4-L21) `<module>`

---

<a id="e-acc-sinv-586"></a>

### E-ACC-SINV-586 · Start shift form

`defaulting` · trigger `client` · applies to POS Opening Entry · confidence high

For drafts set start to system time and cashier to session user on setup and supply today for missing posting date on refresh. Permit date edits only on drafts with `set_posting_date` enabled. Query cashiers by profile parent. The start time and cashier are overwritten each time the setup runs on a draft, including a previously saved one.

**Conditions**

- Permit date edits only on drafts with `set_posting_date` enabled.

**Steps**

1. For drafts set start to system time and cashier to session user on setup and supply today for missing posting date on refresh.
2. Permit date edits only on drafts with `set_posting_date` enabled.
3. Query cashiers by profile parent.

**Evidence** [pos_opening_entry.js L4–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.js#L4-L40) `<module>`

---

<a id="e-acc-sinv-587"></a>

### E-ACC-SINV-587 · Opening balance rows

`defaulting` · trigger `client` · applies to POS Opening Entry · confidence high

When a selected profile has payment rows replace balances with one row per distinct mode in encounter order. Empty profiles or payment lists leave balances intact.

**Conditions**

- When a selected profile has payment rows replace balances with one row per distinct mode in encounter order.

**Steps**

1. When a selected profile has payment rows replace balances with one row per distinct mode in encounter order.
2. Empty profiles or payment lists leave balances intact.

**Evidence** [pos_opening_entry.js L42–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.js#L42-L56) `<module>`

---

<a id="e-acc-sinv-588"></a>

### E-ACC-SINV-588 · Profile selectors

`defaulting` · trigger `client` · applies to POS Profile · confidence high

Limit lists to selling prices and enabled selling terms. Use the shared warehouse query and POS Invoice print formats. Offer company non-group Cash or Bank change accounts and company tax templates excluding cancelled records.

**Steps**

1. Limit lists to selling prices and enabled selling terms.
2. Use the shared warehouse query and POS Invoice print formats.
3. Offer company non-group Cash or Bank change accounts and company tax templates excluding cancelled records.

**Refused when**

- Missing company blocks selecting a change account.

**Evidence** [pos_profile.js L4–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.js#L4-L44) `<module>`

---

<a id="e-acc-sinv-589"></a>

### E-ACC-SINV-589 · Company-bound profile fields

`validation` · trigger `client` · applies to POS Profile · confidence high

Filter company address by Company link. Limit income to individual Income Account records, cost centers to leaves and expense accounts to individual profit and loss accounts in the selected company.

**Conditions**

- The user is selecting a company address, income account, cost center or expense account.

**Refused when**

- No company blocks address search.
- No company blocks income search.
- No company blocks center search.
- No company blocks expense search.

**Evidence** [pos_profile.js L46–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.js#L46-L99) `<module>`

---

<a id="e-acc-sinv-590"></a>

### E-ACC-SINV-590 · Profile financial controls

`defaulting` · trigger `client` · applies to POS Profile · confidence high

Exclude cancelled print headings. Filter write-off accounts to company profit and loss leaves and centers to company leaves. Install dimension filters. On refresh with company and on company change show expense only under perpetual inventory. Company change also updates dimensions and letterhead.

**Conditions**

- On refresh with company and on company change show expense only under perpetual inventory.

**Steps**

1. Exclude cancelled print headings.
2. Filter write-off accounts to company profit and loss leaves and centers to company leaves.
3. Install dimension filters.
4. On refresh with company and on company change show expense only under perpetual inventory.
5. Company change also updates dimensions and letterhead.

**Evidence** [pos_profile.js L101–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.js#L101-L144) `<module>`

---

<a id="e-acc-sinv-591"></a>

### E-ACC-SINV-591 · Invoice field selection

`defaulting` · trigger `client` · applies to POS Settings · confidence high

On load or invoice type change skip absent type and discard stale asynchronous metadata. Offer blank then value fields and buttons labeled by label and type. Warn with row numbers for populated invalid names without removing them. A valid selection copies label, required flag, options, type and default. A field choice with no matching definition leaves the old metadata in place.

**Conditions**

- On load or invoice type change skip absent type and discard stale asynchronous metadata.
- Warn with row numbers for populated invalid names without removing them.

**Steps**

1. On load or invoice type change skip absent type and discard stale asynchronous metadata.
2. Offer blank then value fields and buttons labeled by label and type.
3. Warn with row numbers for populated invalid names without removing them.
4. A valid selection copies label, required flag, options, type and default.

**Evidence** [pos_settings.js L4–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.js#L4-L62) `<module>`; [pos_settings.js L94–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.js#L94-L108) `<module>`

---

<a id="e-acc-sinv-592"></a>

### E-ACC-SINV-592 · Search option selection

`defaulting` · trigger `client` · applies to POS Settings · confidence high

Load eligible search options and build a name lookup. Prepend a blank choice and store the matched name or empty text whenever a field choice changes.

**Steps**

1. Load eligible search options and build a name lookup.
2. Prepend a blank choice and store the matched name or empty text whenever a field choice changes.

**Evidence** [pos_settings.js L64–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.js#L64-L92) `<module>`

---

<a id="e-acc-sinv-593"></a>

### E-ACC-SINV-593 · Italian electronic invoice

`integration` · trigger `client` · applies to Sales Invoice · confidence high

The Italy form offers generation only for submitted sales. Send the invoice name to the regional service, reload on callback and post a download request only if a file URL was returned.

**Conditions**

- The Italy form offers generation only for submitted sales.
- Send the invoice name to the regional service, reload on callback and post a download request only if a file URL was returned.

**Steps**

1. The Italy form offers generation only for submitted sales.
2. Send the invoice name to the regional service, reload on callback and post a download request only if a file URL was returned.

**Evidence** [italy.js L1–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/regional/italy.js#L1-L23) `<module>`

---

<a id="e-acc-sinv-594"></a>

### E-ACC-SINV-594 · Bulk list actions

`permission` · trigger `client` · applies to Sales Invoice · confidence high

Offer bulk creation of delivery notes and payment entries independently according to create permission on each target type.

**Evidence** [sales_invoice_list.js L32–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice_list.js#L32-L47) `<module>`

---

<a id="e-acc-sinv-595"></a>

### E-ACC-SINV-595 · Restart checkout

`automation` · trigger `client` · applies to Point of Sale · confidence high

Load the checkout bundle and retain a global controller. On refresh with scanner state detach the scanner, empty the page and check the opening again. Without scanner state repeat the check only with a controller lacking an opening.

**Conditions**

- Without scanner state repeat the check only with a controller lacking an opening.

**Steps**

1. Load the checkout bundle and retain a global controller.
2. On refresh with scanner state detach the scanner, empty the page and check the opening again.
3. Without scanner state repeat the check only with a controller lacking an opening.

**Evidence** [point_of_sale.js L1–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.js#L1-L26) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-sinv-596"></a>

### E-ACC-SINV-596 · Sales form startup

`automation` · trigger `client` · applies to Sales Invoice · confidence high

Install selling, posting, dimension, POS, tax and payment triggers. Company change updates dimensions and clears withholding. On load exclude POS receipts, time, merge and closing, journals, payments, repost and unreconciliation documents, bundles, bank transactions and packing slips from cancel-all. Show debtor in print for persisted customerless invoices with an account. Set warehouse filters and initialize new POS invoices with profile payment preference.

**Steps**

1. Install selling, posting, dimension, POS, tax and payment triggers.
2. Company change updates dimensions and clears withholding.
3. On load exclude POS receipts, time, merge and closing, journals, payments, repost and unreconciliation documents, bundles, bank transactions and packing slips from cancel-all.
4. Show debtor in print for persisted customerless invoices with an account.
5. Set warehouse filters and initialize new POS invoices with profile payment preference.

**Evidence** [sales_invoice.js L6–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L6-L73) `<module>`

---

<a id="e-acc-sinv-597"></a>

### E-ACC-SINV-597 · Ledger and settlement controls

`permission` · trigger `client` · applies to Sales Invoice · confidence high

Require due date except for returns. Show accounting ledger and preview and include stock equivalents for stock updates. Offer Payment only for submitted nonzero balances with creation rights. For submitted internal customers offer the purchase counterpart, distinguishing same company. Install unreconciliation and refresh dimensions on checkout-origin nonreturns.

**Conditions**

- Require due date except for returns.
- Offer Payment only for submitted nonzero balances with creation rights.

**Evidence** [sales_invoice.js L75–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L75-L101) `<module>`; [sales_invoice.js L179–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L179-L197) `<module>`

---

<a id="e-acc-sinv-598"></a>

### E-ACC-SINV-598 · Return and delivery actions

`permission` · trigger `client` · applies to Sales Invoice · confidence high

On submitted nonreturns allow credit creation with invoice creation permission when outstanding is nonnegative or its absolute value is below grand total. Offer delivery with creation rights only without stock update, debit note or any `is_delivered_by_supplier` row, and with a positive remaining line lacking inward and delivery detail and `delivered_by_supplier`.

**Conditions**

- On submitted nonreturns allow credit creation with invoice creation permission when outstanding is nonnegative or its absolute value is below grand total.
- Offer delivery with creation rights only without stock update, debit note or any `is_delivered_by_supplier` row, and with a positive remaining line lacking inward and delivery detail and `delivered_by_supplier`.

**Evidence** [sales_invoice.js L102–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L102-L142) `<module>`

---

<a id="e-acc-sinv-599"></a>

### E-ACC-SINV-599 · Collection and maintenance actions

`permission` · trigger `client` · applies to Sales Invoice · confidence high

Offer maintenance scheduling for submitted nonreturns with creation rights regardless of balance. On these invoices a positive outstanding balance also enables payment request with schedule and invoice discounting subject to each target’s creation rights. Dunning additionally requires creation rights and a schedule due timestamp earlier than the browser clock or, for an opening, a past header due timestamp. The discounting, dunning and maintenance actions open mapped proposals.

**Conditions**

- All actions require a submitted nonreturn and permission to create the corresponding document.
- All except maintenance require positive outstanding. Dunning also needs an overdue schedule or overdue opening.

**Evidence** [sales_invoice.js L102–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L102-L102) `<module>`; [sales_invoice.js L144–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L144-L177) `<module>`; [sales_invoice.js L200–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L200-L219) `<module>`

---

<a id="e-acc-sinv-600"></a>

### E-ACC-SINV-600 · Invoice print precedence

`defaulting` · trigger `client` · applies to Sales Invoice · confidence high

On submission from the form view, drop cached copies of the delivery notes named on the rows. The print default is then chosen on refresh. For a POS invoice the POS format is applied only when one is known, remembering the earlier default, and nothing is restored when none is known. Otherwise, a return with no current default takes the return format when known. In every other case restore a remembered default, or clear a default that equals the POS or return format. A return refreshed again, now having the return format as default, falls into this last branch.

**Conditions**

- Prefer available POS format for POS, otherwise for returns with no existing default use the return format.
- Save the prior default when substituting.

**Steps**

1. On form submission clear cached referenced delivery notes.
2. Prefer available POS format for POS, otherwise for returns with no existing default use the return format.
3. Save the prior default when substituting.
4. Outside those branches restore a saved default or remove a matching temporary format.

**Evidence** [sales_invoice.js L221–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L221-L260) `<module>`

---

<a id="e-acc-sinv-601"></a>

### E-ACC-SINV-601 · Draft source actions

`defaulting` · trigger `client` · applies to Sales Invoice · confidence high

Remove all import buttons first. Only drafts outside the POS view may import deliveries. Nonreturns there may also import orders, quotations and time. Time selection requires from and to dates, defaults project from the invoice and limits optional items to sales items without variants for that customer.

**Conditions**

- Only drafts outside the POS view may import deliveries.
- Time selection requires from and to dates, defaults project from the invoice and limits optional items to sales items without variants for that customer.

**Steps**

1. Remove all import buttons first.
2. Only drafts outside the POS view may import deliveries.
3. Nonreturns there may also import orders, quotations and time.
4. Time selection requires from and to dates, defaults project from the invoice and limits optional items to sales items without variants for that customer.

**Evidence** [sales_invoice.js L261–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L261-L345) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-sinv-602"></a>

### E-ACC-SINV-602 · Order and quotation pickers

`defaulting` · trigger `client` · applies to Sales Invoice · confidence high

For the invoice company request potentially billable submitted orders excluding Closed and On Hold, restricting subcontract invoices to subcontract orders. Select submitted quotations excluding Lost and Expired. Prefill customer and allow child selection on either source.

**Steps**

1. For the invoice company request potentially billable submitted orders excluding Closed and On Hold, restricting subcontract invoices to subcontract orders.
2. Select submitted quotations excluding Lost and Expired.
3. Prefill customer and allow child selection on either source.

**Evidence** [sales_invoice.js L347–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L347-L412) `<module>`

---

<a id="e-acc-sinv-603"></a>

### E-ACC-SINV-603 · Delivery picker

`validation` · trigger `client` · applies to Sales Invoice · confidence high

Request billable submitted deliveries matching company, return flag and selected customer by posting date with item selection enabled.

**Conditions**

- The user requests delivery rows with a customer selected.

**Refused when**

- No customer blocks the picker and requires selection.

**Evidence** [sales_invoice.js L414–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L414-L452) `<module>`

---

<a id="e-acc-sinv-604"></a>

### E-ACC-SINV-604 · Refresh sale party data

`defaulting` · trigger `client` · applies to Sales Invoice · confidence high

Template changes fetch terms. Skip the customer handler during party updates or after mapping. Otherwise request details for the customer with posting date, debtor and price list, passing the profile only for POS. Request default payment terms only if the return flag compares equal to zero and default terms are not suppressed. In the callback set the document withholding flag from the category or group on the form object, clear withholding rows and rerun pricing. A withholding flag change clears those rows and a return flag change rebuilds source actions.

**Conditions**

- No party update or post-mapping flag may be active for customer handling.
- Default terms require the return flag to compare equal to zero and no suppression.

**Evidence** [sales_invoice.js L454–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L454-L487) `<module>`; [sales_invoice.js L711–717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L711-L717) `<module>`

---

<a id="e-acc-sinv-605"></a>

### E-ACC-SINV-605 · Enroll from customer selection

`automation` · trigger `client` · applies to Sales Invoice · confidence high

For a selected customer load applicable programs. Do nothing for no choices. Post the sole choice automatically. For multiple choices default to the first and save the chosen value on Customer through the framework field update when confirmed. The customer handler exits before this lookup during party updates or on load after mapping.

**Conditions**

- A customer must be present with neither party update nor post-mapping load active.
- Only multiple programs prompt the user.

**Steps**

1. For a selected customer load applicable programs.
2. Do nothing for no choices.
3. Post the sole choice automatically.
4. For multiple choices default to the first and save the chosen value on Customer through the framework field update when confirmed.

**Evidence** [sales_invoice.js L488–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L488-L512) `<module>`; [sales_invoice.js L1225–1254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L1225-L1254) `<module>`; [sales_invoice.js L457–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L457-L465) `<module>`

---

<a id="e-acc-sinv-606"></a>

### E-ACC-SINV-606 · Payment field reactions

`calculation` · trigger `client` · applies to Sales Invoice · confidence high

Changing debtor loads account currency and updates labels. Allocation changes recalculate advances. Amount edits run write-off handling, first converting an edited write-off to base. Automatic mode clears both write-offs before recomputing outstanding and write-off. Loyalty changes recalculate outstanding. Changing change recalculates write-off only if paid exceeds grand total. An empty debtor skips the lookup. To convert a manual write-off, round it at its field precision before multiplying by the exchange rate and rounding at base write-off precision. At or below grand total reset both change amounts.

**Conditions**

- Automatic mode clears both write-offs before recomputing outstanding and write-off.
- Changing change recalculates write-off only if paid exceeds grand total.

**Steps**

1. Changing debtor loads account currency and updates labels.
2. Allocation changes recalculate advances.
3. Amount edits run write-off handling, first converting an edited write-off to base.
4. Automatic mode clears both write-offs before recomputing outstanding and write-off.
5. Loyalty changes recalculate outstanding.
6. Changing change recalculates write-off only if paid exceeds grand total.

**Formula**

At or below grand total both change amounts become zero.

**Evidence** [sales_invoice.js L522–562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L522-L562) `<module>`; [sales_invoice.js L656–676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L656-L676) `<module>`; [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `<module>`

---

<a id="e-acc-sinv-607"></a>

### E-ACC-SINV-607 · New line accounts

`defaulting` · trigger `client` · applies to Sales Invoice · confidence high

Set a new line’s project from the header if populated. Except on the first or sole line copy the first line’s income account, discount account and center, plus its project when the header lacks one. Selecting an asset requires company read access and both company disposal defaults. Overwrite income with the disposal account and center with the depreciation center. Editing income or expense to a populated value fills only missing values of that field across items, then refreshes the table.

**Conditions**

- Project fallback and first-row copies require a subsequent row.
- Disposal defaults require a selected asset. Bulk fill requires a populated edited value.

**Refused when**

- Lack of company read permission prevents retrieval of disposal defaults.
- A missing disposal account requires company configuration.
- A missing depreciation center requires company configuration.

**Evidence** [sales_invoice.js L564–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L564-L573) `<module>`; [sales_invoice.js L595–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L595-L610) `<module>`; [sales_invoice.js L730–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L730-L737) `<module>`; [script_manager.js L273–289](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/script_manager.js#L273-L289) `<module>`; [utils.js L298–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L298-L307) `<module>`; [depreciation.py L863–866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L863-L866) `<module>`; [depreciation.py L869–879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L869-L879) `_get_disposal_account_and_cost_center`

---

<a id="e-acc-sinv-608"></a>

### E-ACC-SINV-608 · Sale profile changes

`defaulting` · trigger `client` · applies to Sales Invoice · confidence high

Clear taxes on profile change. When POS is enabled disable automatic advances, call missing defaults with validation mode for returns, take print and payment choices and trigger stock and selected charge template. Apply defaults, labels and totals. Refresh when POS is off.

**Conditions**

- When POS is enabled disable automatic advances, call missing defaults with validation mode for returns, take print and payment choices and trigger stock and selected charge template.
- Refresh when POS is off.

**Steps**

1. Clear taxes on profile change.
2. When POS is enabled disable automatic advances, call missing defaults with validation mode for returns, take print and payment choices and trigger stock and selected charge template.
3. Apply defaults, labels and totals.
4. Refresh when POS is off.

**Refused when**

- Missing company disables POS and requests company selection.

**Evidence** [sales_invoice.js L611–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L611-L655) `<module>`

---

<a id="e-acc-sinv-609"></a>

### E-ACC-SINV-609 · Cash discount controls

`defaulting` · trigger `client` · applies to Sales Invoice · confidence high

Show and require additional discount account only for cash or nontrade discount. Enabling clears mapped discounts, disabling clears the account. Recalculate taxes and totals.

**Conditions**

- Show and require additional discount account only for cash or nontrade discount.

**Steps**

1. Show and require additional discount account only for cash or nontrade discount.
2. Enabling clears mapped discounts, disabling clears the account.
3. Recalculate taxes and totals.

**Evidence** [sales_invoice.js L690–709](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L690-L709) `<module>`

---

<a id="e-acc-sinv-610"></a>

### E-ACC-SINV-610 · Accounting selectors

`defaulting` · trigger `client` · applies to Sales Invoice · confidence high

Fetch customer tax ID and term portion and description. Protect packed rows from addition or deletion. Restrict accounts and centers to company leaves, with Cash or Bank for change and cash bank, additionally Asset root for cash bank, profit and loss for discounts and write-off, Receivable for debtor and Liability for unrealized and deferred revenue. Restrict adjustment sources to submitted same-company customer documents. Use enabled company income query. For income, return permitted enabled leaves with a profit and loss report type or an Income Account or Temporary account type. Restrict by company and name substring when supplied. Order by descending index then ascending name, without using the requested offset or page length.

**Steps**

1. Fetch customer tax ID and term portion and description.
2. Protect packed rows from addition or deletion.
3. Restrict accounts and centers to company leaves, with Cash or Bank for change and cash bank, additionally Asset root for cash bank, profit and loss for discounts and write-off, Receivable for debtor and Liability for unrealized and deferred revenue.
4. Restrict adjustment sources to submitted same-company customer documents.
5. Use enabled company income query.

**Evidence** [sales_invoice.js L738–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L738-L795) `<module>`; [sales_invoice.js L808–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L808-L856) `<module>`; [sales_invoice.js L872–891](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L872-L891) `<module>`; [queries.py L810–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L810-L838) `get_income_account`

---

<a id="e-acc-sinv-611"></a>

### E-ACC-SINV-611 · Asset, time and profile filters

`defaulting` · trigger `client` · applies to Sales Invoice · confidence high

Select submitted matching company and item assets in Submitted, Partially Depreciated or Fully Depreciated status. Filter sheets by project, profiles by company, reward account and center by company and leaf and sellers by enabled status. The sheet picker returns distinct permitted parents in Submitted or Payslip status with positive total billable amount and submitted detail. Match parent by substring and detail project if supplied, sort by parent and apply the requested offset and limit. No permitted sheets yields no choices.

**Steps**

1. Select submitted matching company and item assets in Submitted, Partially Depreciated or Fully Depreciated status.
2. Filter sheets by project, profiles by company, reward account and center by company and leaf and sellers by enabled status.

**Refused when**

- Missing company blocks profile selection.

**Evidence** [sales_invoice.js L796–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L796-L807) `<module>`; [sales_invoice.js L865–871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L865-L871) `<module>`; [sales_invoice.js L892–929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L892-L929) `<module>`; [timesheet.py L581–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L581-L611) `get_timesheet`

---

<a id="e-acc-sinv-612"></a>

### E-ACC-SINV-612 · Visibility and withholding defaults

`defaulting` · trigger `client` · applies to Sales Invoice · confidence high

Reset the loyalty factor on load. For new invoices clear withholding rows and initialize withholding from load data when customer is present. Stock changes refresh visibility and reset posting time. Hide project, due date, opening, campaign attribution, advance controls and period bounds for POS, restoring only schema-visible fields otherwise. Lock and hide stock update for subcontracting and retain custom hiding otherwise.

**Conditions**

- For new invoices clear withholding rows and initialize withholding from load data when customer is present.
- Hide project, due date, opening, campaign attribution, advance controls and period bounds for POS, restoring only schema-visible fields otherwise.
- Lock and hide stock update for subcontracting and retain custom hiding otherwise.

**Steps**

1. Reset the loyalty factor on load.
2. For new invoices clear withholding rows and initialize withholding from load data when customer is present.
3. Stock changes refresh visibility and reset posting time.
4. Hide project, due date, opening, campaign attribution, advance controls and period bounds for POS, restoring only schema-visible fields otherwise.
5. Lock and hide stock update for subcontracting and retain custom hiding otherwise.

**Evidence** [sales_invoice.js L931–949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L931-L949) `<module>`; [sales_invoice.js L974–1000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L974-L1000) `<module>`; [sales_invoice.js L1172–1189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L1172-L1189) `<module>`

---

<a id="e-acc-sinv-613"></a>

### E-ACC-SINV-613 · Sales loyalty preview

`calculation` · trigger `client` · applies to Sales Invoice · confidence high

For redemption with customer use posting date, program and company to obtain destinations and factor. On points edits fetch the factor if absent. When available round points times factor at loyalty precision and assign only within the cap or when grand total is false.

**Conditions**

- On points edits fetch the factor if absent.
- When available round points times factor at loyalty precision and assign only within the cap or when grand total is false.

**Steps**

1. For redemption with customer use posting date, program and company to obtain destinations and factor.
2. On points edits fetch the factor if absent.
3. When available round points times factor at loyalty precision and assign only within the cap or when grand total is false.

**Refused when**

- With truthy grand total excess redemption blocks the edit and displays maximum points.

**Formula**

Cap equals grand total less advances and write-off. Maximum points equal the integer part of cap divided by factor.

**Evidence** [sales_invoice.js L950–973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L950-L973) `<module>`; [sales_invoice.js L1002–1039](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L1002-L1039) `<module>`

---

<a id="e-acc-sinv-614"></a>

### E-ACC-SINV-614 · Import time as quantity

`calculation` · trigger `client` · applies to Sales Invoice · confidence high

For a populated project fetch time automatically only when server preference is enabled. Default omitted project to invoice project and always supply customer. Use empty results on an unsuccessful or empty response. With an item code append an item even for an empty result then replace time rows. The time-selection dialog always passes a project entry, even an empty one, so the invoice project is not substituted for a blank dialog project.

**Conditions**

- For a populated project fetch time automatically only when server preference is enabled.

**Steps**

1. For a populated project fetch time automatically only when server preference is enabled.
2. Default omitted project to invoice project and always supply customer.
3. Use empty results on an unsuccessful or empty response.
4. With an item code append an item even for an empty result then replace time rows.

**Formula**

Item quantity equals the sum of returned billing hours with false values treated as zero.

**Evidence** [sales_invoice.js L1040–1102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L1040-L1102) `<module>`

---

<a id="e-acc-sinv-615"></a>

### E-ACC-SINV-615 · Client time conversion

`calculation` · trigger `client` · applies to Sales Invoice · confidence high

Clear time rows and append log identity, activity, description, times, hours and project. Use one for identical currencies and otherwise request an undated exchange rate, caching truthy rates by currency pair. Sum hours and amounts separately with false values zero after starting the imports and on row removal. Totals and refresh do not wait for foreign-currency requests. A cache miss returns the call result itself, whereas the callback caches only its message. The browser number conversion turns that returned object into zero, so on the first import of a currency pair the billing amount of each foreign-currency row becomes zero, as all rows start their lookup before any rate is cached.

**Conditions**

- Use one for identical currencies and otherwise request an undated exchange rate, caching truthy rates by currency pair.
- Sum hours and amounts separately with false values zero after starting the imports and on row removal.

**Steps**

1. Clear time rows and append log identity, activity, description, times, hours and project.
2. Use one for identical currencies and otherwise request an undated exchange rate, caching truthy rates by currency pair.
3. Sum hours and amounts separately with false values zero after starting the imports and on row removal.

**Porting notes**

- Late arrivals can be absent from totals. Confirm the numeric coercion of the initial remote response in the target client.

**Formula**

Billing amount equals numeric log amount times numeric exchange result.

**Evidence** [sales_invoice.js L1103–1169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L1103-L1169) `<module>`; [sales_invoice.js L1191–1195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L1191-L1195) `<module>`; [number_format.js L8–24](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L24) `<module>`

---

<a id="e-acc-sinv-616"></a>

### E-ACC-SINV-616 · Refresh time and tender children

`defaulting` · trigger `client` · applies to Sales Invoice · confidence high

Currency change invokes inherited processing then requests each detail’s converted billing amount and triggers time totals without waiting. Apply only successful truthy amounts. Mode change requests payment account replacement and refreshes tenders. The server selects at most one matching detail of a permitted timesheet and returns zero for no accessible match. It multiplies the billing amount by an undated exchange rate when the sheet has a currency and passes the amount through otherwise. A returned zero leaves the prior client amount unchanged.

**Conditions**

- Currency change invokes inherited processing then requests each detail’s converted billing amount and triggers time totals without waiting.
- Apply only successful truthy amounts.

**Steps**

1. Currency change invokes inherited processing then requests each detail’s converted billing amount and triggers time totals without waiting.
2. Apply only successful truthy amounts.
3. Mode change requests payment account replacement and refreshes tenders.

**Evidence** [sales_invoice.js L678–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L678-L689) `<module>`; [sales_invoice.js L1197–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L1197-L1224) `<module>`; [timesheet.py L544–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/timesheet/timesheet.py#L544-L576) `get_timesheet_detail_rate`

---

<a id="e-acc-sinv-617"></a>

### E-ACC-SINV-617 · Bootstrap checkout

`permission` · trigger `client` · applies to Point of Sale · confidence high

Look up session user openings and use the first or offer opening only while still on the checkout route. Check create permission for the configured invoice type before opening or starting the app. Reset stock cache, read global negative stock, load expanded profile and group names, start the app and separately load checkout field metadata including required, default and read-only flags.

**Conditions**

- Look up session user openings and use the first or offer opening only while still on the checkout route.
- Check create permission for the configured invoice type before opening or starting the app.
- Reset stock cache, read global negative stock, load expanded profile and group names, start the app and separately load checkout field metadata including required, default and read-only flags.

**Settings**

- POS Settings `invoice_type` determines the permission check.

**Refused when**

- No invoice creation rights stop initialization and identify the denied type.

**Evidence** [pos_controller.js L6–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L6-L40) `<module>`; [pos_controller.js L144–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L144-L189) `<module>`

---

<a id="e-acc-sinv-618"></a>

### E-ACC-SINV-618 · Opening dialog

`defaulting` · trigger `client` · applies to Point of Sale · confidence high

Require company, profile, balances and tender names. Default company from user defaults and filter profiles by company. Rebuild zero company-currency floats per distinct profile mode. Reject an initially empty list then discard unnamed rows before submitting. On success initialize the app. Back restores history or Selling.

**Conditions**

- Require company, profile, balances and tender names.
- Reject an initially empty list then discard unnamed rows before submitting.

**Steps**

1. Require company, profile, balances and tender names.
2. Default company from user defaults and filter profiles by company.
3. Rebuild zero company-currency floats per distinct profile mode.
4. Reject an initially empty list then discard unnamed rows before submitting.
5. On success initialize the app.
6. Back restores history or Selling.

**Refused when**

- An empty list prompts for opening amounts and modes.

**Evidence** [pos_controller.js L42–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L42-L142) `<module>`

---

<a id="e-acc-sinv-619"></a>

### E-ACC-SINV-619 · Monitor opening state

`state` · trigger `client` · applies to Point of Sale · confidence high

On the checkout route an opening-specific closing or cancellation event freezes input and requests refresh. A different opening calendar day from the system day triggers a warning only.

**Conditions**

- A different opening calendar day from the system day triggers a warning only.

**Steps**

1. On the checkout route an opening-specific closing or cancellation event freezes input and requests refresh.
2. A different opening calendar day from the system day triggers a warning only.

**Evidence** [pos_controller.js L191–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L191-L230) `<module>`

---

<a id="e-acc-sinv-620"></a>

### E-ACC-SINV-620 · Unsaved basket policy

`state` · trigger `client` · applies to Point of Sale · confidence high

Ignore new invoice requests outside the visible checkout. For nonempty new or dirty carts ask whether to save, save automatically before replacement or discard according to profile. Otherwise replace only for a submitted invoice or visible payment section. Hide history on replacement.

**Conditions**

- For nonempty new or dirty carts ask whether to save, save automatically before replacement or discard according to profile.
- Otherwise replace only for a submitted invoice or visible payment section.

**Steps**

1. Ignore new invoice requests outside the visible checkout.
2. For nonempty new or dirty carts ask whether to save, save automatically before replacement or discard according to profile.
3. Otherwise replace only for a submitted invoice or visible payment section.
4. Hide history on replacement.

**Settings**

- POS Profile `action_on_new_invoice` chooses confirmation, automatic save or discard.

**Evidence** [pos_controller.js L288–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L288-L326) `<module>`

---

<a id="e-acc-sinv-621"></a>

### E-ACC-SINV-621 · Start closing from checkout

`defaulting` · trigger `client` · applies to Point of Sale · confidence high

Only from visible checkout open a new closing form for invoice profile and company, session user and current opening. Set end to system timestamp and posting date and time to now.

**Conditions**

- Only from visible checkout open a new closing form for invoice profile and company, session user and current opening.

**Steps**

1. Only from visible checkout open a new closing form for invoice profile and company, session user and current opening.
2. Set end to system timestamp and posting date and time to now.

**Evidence** [pos_controller.js L328–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L328-L340) `<module>`

---

<a id="e-acc-sinv-622"></a>

### E-ACC-SINV-622 · Split tracked cart rows

`calculation` · trigger `client` · applies to Point of Sale · confidence high

Reload items, replace the controller’s customer details and refresh loyalty payment options. For each supplied batch clone the row found by name, set batch, newline-separated serials and quantity equal to serial count, then refresh every row with the same item code. The original row remains in place. Each cloned row refreshes the cart totals along with the matching line displays.

**Conditions**

- A customer update reloads item and loyalty choices.
- When splitting serials, only the remaining batch groups are cloned after assigning the first group to the original.

**Formula**

Clone quantity equals the count of serials in that batch.

**Evidence** [pos_controller.js L373–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L373-L379) `<module>`; [pos_controller.js L424–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L424-L439) `<module>`; [pos_item_details.js L411–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L411-L426) `<module>`; [pos_controller.js L853–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L853-L856) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-sinv-623"></a>

### E-ACC-SINV-623 · Checkout and submit

`automation` · trigger `client` · applies to Point of Sale · confidence high

At checkout a form with unsaved changes is saved first, and the payment screen (tender selection) opens only if the save succeeds. If the save fails, the payment screen stays closed and the checkout button is restored after 300 milliseconds. A form without unsaved changes opens the payment screen immediately. On successful save and submission of the invoice the screen hides the cart components, shows the completed summary and optionally prints the receipt.

**Conditions**

- The save step applies only when the form has unsaved changes (`is_dirty`).

**Steps**

1. Save the form if it has unsaved changes.
2. Open the payment screen only after a successful save, or restore the checkout button after a failed one.
3. After submission hide the cart components, show the summary and print if the profile asks for it.

**Settings**

- POS Profile `print_receipt_on_order_complete` enables automatic receipt printing.

**Evidence** [pos_controller.js L473–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L473-L487) `<module>`; [pos_controller.js L980–995](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L980-L995) `<module>`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-acc-sinv-624"></a>

### E-ACC-SINV-624 · Reopen or return orders

`automation` · trigger `client` · applies to Point of Sale · confidence high

Only load summaries for the two invoice types. For edits refresh the synchronized draft in its own form type and reset tenders before loading the cart. For returns use the original document type’s mapper into a new form, disable link triggers and reapply profile data. Deletion refreshes history after success.

**Conditions**

- Only load summaries for the two invoice types.
- For edits refresh the synchronized draft in its own form type and reset tenders before loading the cart.
- Deletion refreshes history after success.

**Steps**

1. Only load summaries for the two invoice types.
2. For edits refresh the synchronized draft in its own form type and reset tenders before loading the cart.
3. For returns use the original document type’s mapper into a new form, disable link triggers and reapply profile data.
4. Deletion refreshes history after success.

**Evidence** [pos_controller.js L490–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L490-L555) `<module>`; [pos_controller.js L634–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L634-L655) `<module>`

---
