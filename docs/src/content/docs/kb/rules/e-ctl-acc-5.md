---
title: "E-CTL-ACC: rules 503 to 505"
description: "Rule catalogue for Accounts controller and tax totals, part 5 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 5 for [Accounts controller and tax totals](/kb/accounting/e-ctl-acc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-acc-503"></a>

### E-CTL-ACC-503 · When the Update Items button is offered

`permission` · trigger `client` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Forms offer Update Items only on submitted documents. A non-subcontracted Sales Order needs write permission, a status other than Closed, and delivered and billed percentages below 100; a subcontracted one gets it through the onload flag `can_update_items`, with status not Closed or Completed and the same percentages. A Purchase Order needs status not Closed or Delivered, received and billed percentages below 100, and that flag when onload data exists. A Quotation needs status not Lost or Ordered, permission to create a Sales Order, and an unexpired `valid_till` unless expired-quotation orders are allowed. A Supplier Quotation needs status not Stopped, Ordered or Expired.

**Conditions**

- The document is submitted.

**Settings**

- The default `allow_sales_order_creation_for_expired_quotation` also shows the button on an expired quotation, although the server still refuses the edit.

**Evidence** [sales_order.js L90–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L90-L106) `<module>`; [sales_order.js L989–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L989-L1003) `<module>`; [purchase_order.js L310–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L310-L331) `<module>`; [quotation.js L127–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L127-L142) `<module>`; [supplier_quotation.js L37–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.js#L37-L52) `<module>`; [accounts_controller.py L4959–4986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4959-L4986) `update_child_qty_rate.validate_parent_status`

---

<a id="e-ctl-acc-504"></a>

### E-CTL-ACC-504 · Prompt for company details at print preview

`automation` · trigger `client` · applies to Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, POS Invoice, Quotation, Request for Quotation · confidence high

Opening a print preview of one of these documents asks the server for missing company details when the selected print format is one of the listed type-and-style formats or the letterhead is a Company Letterhead variant, and only once per document per browser session. A non-false answer opens a dialog that requires only the values that are missing (logo and website stay optional). Saving calls the update and reloads the page; Skip records the company in the user's `skipped_print_details` so optional details are not asked again.

**Evidence** [print.js L1–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/print.js#L1-L15) `<module>`; [print.js L23–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/print.js#L23-L31) `check_company_details`; [print.js L71–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/print.js#L71-L100) `build_dialog_fields`; [print.js L138–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/print.js#L138-L153) `skip_company_details`; [accounts_controller.py L5621–5632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5621-L5632) `get_missing_company_details`

---

<a id="e-ctl-acc-505"></a>

### E-CTL-ACC-505 · Actual charges skip detail reconciliation

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_taxes` · applies to transactions with Actual tax rows · confidence medium

The item tax map lists every tax row of the document that was not added by a template, with that row's `rate`, and the effective rate for a mapped account is that value converted to a number. An Actual row with an empty or zero rate therefore records its item details with rate 0, and reconciliation skips them: no difference is pushed to the last detail and no mismatch is raised for that row. Item details of such a row can differ from the row's base amount by the rounding left after proportional allocation.

**Conditions**

- The Actual row's account is in the item's tax map with an empty or zero rate.

**Edge cases**

- An Actual row whose account is missing from the map keeps the row's own rate value, and an empty value is not equal to zero, so it is reconciled.

**Open questions**

- The value an empty Actual rate takes when the map is built depends on how the row was loaded or validated on an earlier pass.

**Evidence** [taxes_and_totals.py L525–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L525-L532) `calculate_taxes_and_totals._get_tax_rate`; [get_item_details.py L1117–1118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1117-L1118) `_get_item_tax_map`; [taxes_and_totals.py L692–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L692-L698) `calculate_taxes_and_totals.adjust_rounding_in_item_wise_tax_details`; [taxes_and_totals.py L861–866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L861-L866) `calculate_taxes_and_totals.set_item_wise_tax`; [data.py L1148–1149](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1149) `flt`

---
