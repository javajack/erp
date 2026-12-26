---
title: "E-SELL-ORDER: rules 121 to 240"
description: "Rule catalogue for Sales orders, quotations and related selling documents, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Sales orders, quotations and related selling documents](/kb/trade/e-sell-order/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-sell-order-121"></a>

### E-SELL-ORDER-121 · Proforma Invoice identity and naming

`naming` · trigger `validate` · applies to Proforma Invoice · confidence high

`Proforma Invoice` is a standalone document type, not a child table, not a single settings record and not a tree. It is submittable, so records move from draft to submitted to cancelled. Records are named from a naming series held in `naming_series`, whose choices are `PRO-.YYYY.-`. In addition it is kept out of the desk create menus (`in_create`), web pages are indexed for search. The title shown for a record comes from `customer_name`. Lists sort by `creation` in `DESC` order.

**Evidence** [proforma_invoice.json L44–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.json#L44-L53) `<module>`; [proforma_invoice.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.json#L3-L3) `<module>`; [proforma_invoice.json L242–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.json#L242-L250) `<module>`; [proforma_invoice.json L281–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.json#L281-L284) `<module>`; [proforma_invoice.py L15–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L15-L46) `ProformaInvoice`

---

<a id="e-sell-order-122"></a>

### E-SELL-ORDER-122 · Proforma Invoice role permissions

`permission` · trigger `validate` · applies to Proforma Invoice · confidence high

The `Proforma Invoice` definition grants the following rights by role; a right that is not listed for a role is not granted by this entry. Role Sales User: cancel, create, delete, email, print, read, report, share, submit, write. Role Sales Manager: cancel, create, delete, email, print, read, report, share, submit, write.

**Evidence** [proforma_invoice.json L253–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.json#L253-L278) `<module>`; [proforma_invoice.py L15–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L15-L46) `ProformaInvoice`

---

<a id="e-sell-order-123"></a>

### E-SELL-ORDER-123 · Proforma Invoice fields naming_series to hide_item_qty

`data-model` · trigger `validate` · applies to Proforma Invoice · confidence high

Definition of the `Proforma Invoice` fields. The field `naming_series` is a Select with the choices `PRO-.YYYY.-`; mandatory, settable only once, not copied to duplicates or amendments. The field `sales_order` is a Link to `Sales Order`; mandatory, read-only. The field `customer` is a Link to `Customer`; read-only; filled from `sales_order.customer`. The field `customer_name` is a Data field; read-only; filled from `customer.customer_name`. The field `company` is a Link to `Company`; mandatory, read-only; filled from `sales_order.company`. The field `proforma_date` is a Date field; mandatory; default `Today`. The field `currency` is a Link to `Currency`; read-only; filled from `sales_order.currency`. The field `based_on` is a Select with the choices `Quantity`, `Amount`; read-only; default `Quantity`. The field `hide_item_qty` is a Check field; read-only; default `0`; shown only when `based_on` equals Amount.

**Evidence** [proforma_invoice.json L44–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.json#L44-L81) `<module>`; [proforma_invoice.json L86–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.json#L86-L128) `<module>`; [proforma_invoice.py L15–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L15-L46) `ProformaInvoice`

---

<a id="e-sell-order-124"></a>

### E-SELL-ORDER-124 · Proforma Invoice fields items to proforma_pdf

`data-model` · trigger `validate` · applies to Proforma Invoice · confidence high

Definition of the `Proforma Invoice` fields. The field `items` is a child table of `Proforma Invoice Item` rows; mandatory. The field `total_qty` is a Float field; read-only. The field `grand_total` is a Currency field with option `currency`; read-only. The field `print_format` is a Link to `Print Format`; read-only. The field `letter_head` is a Link to `Letter Head`; read-only. The field `proforma_pdf` is a Attach field; read-only, not copied to duplicates or amendments.

**Evidence** [proforma_invoice.json L134–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.json#L134-L140) `<module>`; [proforma_invoice.json L149–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.json#L149-L162) `<module>`; [proforma_invoice.json L168–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.json#L168-L181) `<module>`; [proforma_invoice.json L186–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.json#L186-L192) `<module>`; [proforma_invoice.py L15–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L15-L46) `ProformaInvoice`

---

<a id="e-sell-order-125"></a>

### E-SELL-ORDER-125 · Proforma Invoice fields status to amended_from

`data-model` · trigger `validate` · applies to Proforma Invoice · confidence high

Definition of the `Proforma Invoice` fields. The field `status` is a Select with the choices `Draft`, `Issued`, `Cancelled`; read-only, not copied to duplicates or amendments; default `Draft`. The field `sent_on` is a Datetime field; read-only, not copied to duplicates or amendments. The field `emailed_to` is a Small Text field; read-only, not copied to duplicates or amendments. The field `amended_from` is a Link to `Proforma Invoice`; read-only, not copied to duplicates or amendments, not restricted by user permissions.

**Evidence** [proforma_invoice.json L198–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.json#L198-L215) `<module>`; [proforma_invoice.json L220–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.json#L220-L236) `<module>`; [proforma_invoice.py L15–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.py#L15-L46) `ProformaInvoice`

---

<a id="e-sell-order-126"></a>

### E-SELL-ORDER-126 · Proforma Invoice Item identity and naming

`data-model` · trigger `validate` · applies to Proforma Invoice Item · confidence high

`Proforma Invoice Item` is a child table: its rows exist only inside a parent document and it declares no role permissions of its own. It is not submittable. The definition sets no naming rule. In addition grid rows are editable in place, web pages are indexed for search. Lists sort by `creation` in `DESC` order.

**Evidence** [proforma_invoice_item.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice_item/proforma_invoice_item.json#L5-L5) `<module>`; [proforma_invoice_item.json L85–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice_item/proforma_invoice_item.json#L85-L95) `<module>`; [proforma_invoice_item.py L7–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice_item/proforma_invoice_item.py#L7-L30) `ProformaInvoiceItem`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-127"></a>

### E-SELL-ORDER-127 · Proforma Invoice Item fields item_code to so_detail

`data-model` · trigger `validate` · applies to Proforma Invoice Item · confidence high

Definition of the `Proforma Invoice Item` fields. The field `item_code` is a Link to `Item`; mandatory. The field `item_name` is a Data field; read-only; filled from `item_code.item_name`. The field `description` is a Text Editor field. The field `qty` is a Float field; mandatory. The field `uom` is a Link to `UOM`; read-only. The field `rate` is a Currency field; read-only. The field `amount` is a Currency field; read-only. The field `so_detail` is a Data field; read-only, not copied to duplicates or amendments.

**Evidence** [proforma_invoice_item.json L19–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice_item/proforma_invoice_item.json#L19-L40) `<module>`; [proforma_invoice_item.json L45–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice_item/proforma_invoice_item.json#L45-L83) `<module>`; [proforma_invoice_item.py L7–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice_item/proforma_invoice_item.py#L7-L30) `ProformaInvoiceItem`

---

<a id="e-sell-order-128"></a>

### E-SELL-ORDER-128 · Quotation identity and naming

`naming` · trigger `validate` · applies to Quotation · confidence high

`Quotation` is a standalone document type, not a child table, not a single settings record and not a tree. It is submittable, so records move from draft to submitted to cancelled. Records are named from a naming series held in `naming_series`, whose choices are `SAL-QTN-.YYYY.-`. In addition records can be data imported, auto repeat is allowed, grid rows are editable in place, the name is shown in global search. The title shown for a record comes from `customer_name`. Link searches also look in `status,transaction_date,party_name,order_type`. The timeline is linked through `party_name`. Lists sort by `creation` in `DESC` order.

**Evidence** [quotation.json L151–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L151-L162) `<module>`; [quotation.json L3–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L3-L11) `<module>`; [quotation.json L1140–1146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L1140-L1146) `<module>`; [quotation.json L1234–1240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L1234-L1240) `<module>`; [quotation.py L23–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L23-L133) `Quotation`

---

<a id="e-sell-order-129"></a>

### E-SELL-ORDER-129 · Quotation role permissions

`permission` · trigger `validate` · applies to Quotation · confidence high

The `Quotation` definition grants the following rights by role; a right that is not listed for a role is not granted by this entry. Role Sales User: amend, cancel, create, delete, email, print, read, report, share, submit, write. Role Sales User at permission level 1: read, report. Role Sales Manager at permission level 1: read, report, write. Role Sales Manager: amend, cancel, create, delete, email, export, import, print, read, report, share, submit, write. Role Maintenance Manager: amend, cancel, create, delete, email, print, read, report, share, submit, write. Role Maintenance Manager at permission level 1: read, report. Role Maintenance User: amend, cancel, create, delete, email, print, read, report, share, submit, write. Role Maintenance User at permission level 1: read, report.

**Evidence** [quotation.json L1149–1231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L1149-L1231) `<module>`; [quotation.py L23–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L23-L133) `Quotation`

---

<a id="e-sell-order-130"></a>

### E-SELL-ORDER-130 · Quotation fields naming_series to amended_from

`data-model` · trigger `validate` · applies to Quotation · confidence high

Definition of the `Quotation` fields. The field `naming_series` is a Select with the choices `SAL-QTN-.YYYY.-`; mandatory, settable only once, not copied to duplicates or amendments. The field `quotation_to` is a Link to `DocType`; mandatory; default `Customer`. The field `party_name` is a Dynamic Link whose target type is taken from `quotation_to`. The field `customer_name` is a Data field; read-only, hidden. The field `transaction_date` is a Date field; mandatory, not copied to duplicates or amendments; default `Today`. The field `valid_till` is a Date field. The field `order_type` is a Select with the choices blank, `Sales`, `Maintenance`, `Shopping Cart`; mandatory; default `Sales`. The field `company` is a Link to `Company`; mandatory, remembered from the last selection. The field `has_unit_price_items` is a Check field; hidden, not copied to duplicates or amendments; default `0`. The field `amended_from` is a Link to `Quotation`; read-only, not copied to duplicates or amendments, not restricted by user permissions.

**Evidence** [quotation.json L151–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L151-L196) `<module>`; [quotation.json L203–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L203-L260) `<module>`; [quotation.json L1090–1097](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L1090-L1097) `<module>`; [quotation.py L23–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L23-L133) `Quotation`

---

<a id="e-sell-order-131"></a>

### E-SELL-ORDER-131 · Quotation fields currency_and_price_list to ignore_pricing_rule

`data-model` · trigger `validate` · applies to Quotation · confidence high

Definition of the `Quotation` fields. The field `currency_and_price_list` is a Section Break field with option `fa fa-tag`; its section opens expanded when `currency` is filled and differs from the company currency. The field `currency` is a Link to `Currency`; mandatory. The field `conversion_rate` is a Float field; mandatory; precision 9. The field `selling_price_list` is a Link to `Price List`; mandatory. The field `price_list_currency` is a Link to `Currency`; mandatory, read-only. The field `plc_conversion_rate` is a Float field; mandatory; precision 9. The field `ignore_pricing_rule` is a Check field; default `0`; at permission level 1.

**Evidence** [quotation.json L216–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L216-L228) `<module>`; [quotation.json L344–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L344-L374) `<module>`; [quotation.json L380–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L380-L416) `<module>`; [quotation.py L23–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L23-L133) `Quotation`

---

<a id="e-sell-order-132"></a>

### E-SELL-ORDER-132 · Quotation fields scan_barcode to net_total

`data-model` · trigger `validate` · applies to Quotation · confidence high

Definition of the `Quotation` fields. The field `scan_barcode` is a Data field with option `Barcode`. The field `last_scanned_warehouse` is a Data field; virtual (not stored); shown only when `last_scanned_warehouse` is filled. The field `items` is a child table of `Quotation Item` rows; mandatory. The field `total_qty` is a Float field; read-only. The field `total_net_weight` is a Float field; read-only; shown only when `total_net_weight` is non-empty and non-zero. The field `base_total` is a Currency field with option `Company:company:default_currency`; read-only. The field `base_net_total` is a Currency field with option `Company:company:default_currency`; read-only. The field `total` is a Currency field with option `currency`; read-only. The field `net_total` is a Currency field with option `currency`; read-only.

**Evidence** [quotation.json L424–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L424-L434) `<module>`; [quotation.json L452–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L452-L476) `<module>`; [quotation.json L481–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L481-L503) `<module>`; [quotation.json L947–952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L947-L952) `<module>`; [quotation.json L1098–1104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L1098-L1104) `<module>`; [quotation.py L23–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L23-L133) `Quotation`

---

<a id="e-sell-order-133"></a>

### E-SELL-ORDER-133 · Quotation fields tax_category to taxes

`data-model` · trigger `validate` · applies to Quotation · confidence high

Definition of the `Quotation` fields. The field `tax_category` is a Link to `Tax Category`. The field `taxes_and_charges` is a Link to `Sales Taxes and Charges Template`. The field `shipping_rule` is a Link to `Shipping Rule`. The field `incoterm` is a Link to `Incoterm`. The field `named_place` is a Data field; shown only when `incoterm` has a value. The field `taxes` is a child table of `Sales Taxes and Charges` rows.

**Evidence** [quotation.json L512–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L512-L518) `<module>`; [quotation.json L523–530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L523-L530) `<module>`; [quotation.json L536–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L536-L552) `<module>`; [quotation.json L1034–1045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L1034-L1045) `<module>`; [quotation.py L23–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L23-L133) `Quotation`

---

<a id="e-sell-order-134"></a>

### E-SELL-ORDER-134 · Quotation fields base_total_taxes_and_charges to disable_rounded_total

`data-model` · trigger `validate` · applies to Quotation · confidence high

Definition of the `Quotation` fields. The field `base_total_taxes_and_charges` is a Currency field with option `Company:company:default_currency`; read-only. The field `total_taxes_and_charges` is a Currency field with option `currency`; read-only. The field `base_grand_total` is a Currency field with option `Company:company:default_currency`; read-only. The field `base_rounding_adjustment` is a Currency field with option `Company:company:default_currency`; read-only, not copied to duplicates or amendments; shown only when `disable_rounded_total` is not set. The field `base_rounded_total` is a Currency field with option `Company:company:default_currency`; read-only. The field `base_in_words` is a Data field; read-only; maximum length 240. The field `grand_total` is a Currency field with option `currency`; read-only. The field `rounding_adjustment` is a Currency field with option `currency`; read-only, not copied to duplicates or amendments; shown only when `disable_rounded_total` is not set. The field `rounded_total` is a Currency field with option `currency`; read-only. The field `disable_rounded_total` is a Check field; default `0`.

**Evidence** [quotation.json L572–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L572-L581) `<module>`; [quotation.json L586–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L586-L593) `<module>`; [quotation.json L653–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L653-L694) `<module>`; [quotation.json L702–733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L702-L733) `<module>`; [quotation.json L1077–1082](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L1077-L1082) `<module>`; [quotation.py L23–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L23-L133) `Quotation`

---

<a id="e-sell-order-135"></a>

### E-SELL-ORDER-135 · Quotation fields in_words to referral_sales_partner

`data-model` · trigger `validate` · applies to Quotation · confidence high

Definition of the `Quotation` fields. The field `in_words` is a Data field; read-only; maximum length 240. The field `apply_discount_on` is a Select with the choices blank, `Grand Total`, `Net Total`; default `Grand Total`. The field `base_discount_amount` is a Currency field with option `Company:company:default_currency`; read-only. The field `coupon_code` is a Link to `Coupon Code`. The field `additional_discount_percentage` is a Float field. The field `discount_amount` is a Currency field with option `currency`. The field `referral_sales_partner` is a Link to `Sales Partner`.

**Evidence** [quotation.json L600–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L600-L627) `<module>`; [quotation.json L632–644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L632-L644) `<module>`; [quotation.json L734–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L734-L744) `<module>`; [quotation.py L23–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L23-L133) `Quotation`

---

<a id="e-sell-order-136"></a>

### E-SELL-ORDER-136 · Quotation fields other_charges_calculation to contact_mobile

`data-model` · trigger `validate` · applies to Quotation · confidence high

Definition of the `Quotation` fields. The field `other_charges_calculation` is a Text Editor field; read-only, not copied to duplicates or amendments. The field `item_wise_tax_details` is a child table of `Item Wise Tax Detail` rows; hidden, not copied to duplicates or amendments. The field `bundle_items_section` is a Section Break field with option `fa fa-suitcase`; shown only when `packed_items` has rows. The field `packed_items` is a child table of `Packed Item` rows. The field `pricing_rules` is a child table of `Pricing Rule Detail` rows; read-only. The field `customer_address` is a Link to `Address`. The field `address_display` is a Text Editor field; read-only. The field `contact_person` is a Link to `Contact`. The field `contact_display` is a Small Text field; read-only. The field `contact_mobile` is a Small Text field with option `Phone`; read-only.

**Evidence** [quotation.json L261–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L261-L297) `<module>`; [quotation.json L441–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L441-L447) `<module>`; [quotation.json L559–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L559-L567) `<module>`; [quotation.json L912–927](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L912-L927) `<module>`; [quotation.json L1105–1113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L1105-L1113) `<module>`; [quotation.py L23–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L23-L133) `Quotation`

---

<a id="e-sell-order-137"></a>

### E-SELL-ORDER-137 · Quotation fields contact_email to company_contact_person

`data-model` · trigger `validate` · applies to Quotation · confidence high

Definition of the `Quotation` fields. The field `contact_email` is a Data field with option `Email`; read-only, hidden. The field `shipping_address_name` is a Link to `Address`. The field `shipping_address` is a Text Editor field; read-only. The field `company_address` is a Link to `Address`. The field `company_address_display` is a Text Editor field; read-only. The field `company_contact_person` is a Link to `Contact`.

**Evidence** [quotation.json L298–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L298-L306) `<module>`; [quotation.json L312–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L312-L325) `<module>`; [quotation.json L935–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L935-L946) `<module>`; [quotation.json L1083–1089](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L1083-L1089) `<module>`; [quotation.py L23–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L23-L133) `Quotation`

---

<a id="e-sell-order-138"></a>

### E-SELL-ORDER-138 · Quotation fields payment_terms_template to update_auto_repeat_reference

`data-model` · trigger `validate` · applies to Quotation · confidence high

Definition of the `Quotation` fields. The field `payment_terms_template` is a Link to `Payment Terms Template`. The field `payment_schedule` is a child table of `Payment Schedule` rows; not copied to duplicates or amendments. The field `terms_section_break` is a Section Break field with option `fa fa-legal`; its section opens expanded when `terms` has a value. The field `tc_name` is a Link to `Terms and Conditions`. The field `terms` is a Text Editor field. The field `auto_repeat` is a Link to `Auto Repeat`; read-only, not copied to duplicates or amendments. The field `update_auto_repeat_reference` is a Button field; editable after submission; shown only when `auto_repeat` is filled.

**Evidence** [quotation.json L750–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L750-L789) `<module>`; [quotation.json L838–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L838-L853) `<module>`; [quotation.py L23–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L23-L133) `Quotation`

---

<a id="e-sell-order-139"></a>

### E-SELL-ORDER-139 · Quotation fields letter_head to order_lost_reason

`data-model` · trigger `validate` · applies to Quotation · confidence high

Definition of the `Quotation` fields. The field `letter_head` is a Link to `Letter Head`; editable after submission. The field `group_same_items` is a Check field; editable after submission; default `0`. The field `select_print_heading` is a Link to `Print Heading`; not copied to duplicates or amendments, editable after submission. The field `language` is a Link to `Language`; read-only. The field `lost_reasons_section` is a Section Break field; shown only when `lost_reasons` or `order_lost_reason` is filled. The field `lost_reasons` is a multi-selection stored as `Quotation Lost Reason Detail` rows; read-only, not copied to duplicates or amendments, editable after submission. The field `competitors` is a multi-selection stored as `Competitor Detail` rows; editable after submission. The field `order_lost_reason` is a Small Text field; not copied to duplicates or amendments, editable after submission; shown only when `status` is Lost.

**Evidence** [quotation.json L796–813](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L796-L813) `<module>`; [quotation.json L818–837](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L818-L837) `<module>`; [quotation.json L854–878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L854-L878) `<module>`; [quotation.json L903–911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L903-L911) `<module>`; [quotation.json L928–934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L928-L934) `<module>`; [quotation.json L1010–1016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L1010-L1016) `<module>`; [quotation.py L23–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L23-L133) `Quotation`

---

<a id="e-sell-order-140"></a>

### E-SELL-ORDER-140 · Quotation fields utm_source to enq_det

`data-model` · trigger `validate` · applies to Quotation · confidence high

Definition of the `Quotation` fields. The field `utm_source` is a Link to `UTM Source`. The field `utm_medium` is a Link to `UTM Medium`. The field `utm_campaign` is a Link to `UTM Campaign`. The field `utm_content` is a Data field. The field `status` is a Select with the choices `Draft`, `Open`, `Replied`, `Partially Ordered`, `Ordered`, `Lost`, `Cancelled`, `Expired`; mandatory, read-only, not copied to duplicates or amendments; default `Draft`. The field `customer_group` is a Link to `Customer Group`; hidden; shown only when `quotation_to` is Customer and `party_name` is filled. The field `territory` is a Link to `Territory`. The field `title` is a Data field; not copied to duplicates or amendments, editable after submission. The field `opportunity` is a Link to `Opportunity`; read-only. The field `enq_det` is a Text field; read-only, hidden.

**Evidence** [quotation.json L163–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L163-L187) `<module>`; [quotation.json L326–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L326-L343) `<module>`; [quotation.json L865–888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L865-L888) `<module>`; [quotation.json L895–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L895-L902) `<module>`; [quotation.json L1046–1076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L1046-L1076) `<module>`; [quotation.json L1129–1136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L1129-L1136) `<module>`; [quotation.py L23–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L23-L133) `Quotation`

---

<a id="e-sell-order-141"></a>

### E-SELL-ORDER-141 · Quotation fields supplier_quotation to supplier_quotation

`data-model` · trigger `validate` · applies to Quotation · confidence high

Definition of the `Quotation` fields. The field `supplier_quotation` is a Link to `Supplier Quotation`.

**Evidence** [quotation.json L889–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L889-L894) `<module>`; [quotation.py L23–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L23-L133) `Quotation`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-142"></a>

### E-SELL-ORDER-142 · Quotation Item identity and naming

`data-model` · trigger `validate` · applies to Quotation Item · confidence high

`Quotation Item` is a child table: its rows exist only inside a parent document and it declares no role permissions of its own. It is not submittable. The definition sets no naming rule. In addition field changes are tracked, grid rows are editable in place, grid rows can be bulk edited. Lists sort by `creation` in `DESC` order.

**Evidence** [quotation_item.json L3–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L3-L7) `<module>`; [quotation_item.json L727–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L727-L739) `<module>`; [quotation_item.py L8–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.py#L8-L77) `QuotationItem`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-143"></a>

### E-SELL-ORDER-143 · Quotation Item fields item_code to has_alternative_item

`data-model` · trigger `validate` · applies to Quotation Item · confidence high

Definition of the `Quotation Item` fields. The field `item_code` is a Link to `Item`. The field `item_name` is a Data field; mandatory. The field `customer_item_code` is a Data field; read-only, hidden. The field `is_free_item` is a Check field; read-only; default `0`. The field `is_alternative` is a Check field; default `0`. The field `has_alternative_item` is a Check field; read-only, hidden; default `0`.

**Evidence** [quotation_item.json L90–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L90-L112) `<module>`; [quotation_item.json L117–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L117-L127) `<module>`; [quotation_item.json L404–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L404-L411) `<module>`; [quotation_item.json L662–677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L662-L677) `<module>`; [quotation_item.py L8–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.py#L8-L77) `QuotationItem`

---

<a id="e-sell-order-144"></a>

### E-SELL-ORDER-144 · Quotation Item fields description to stock_qty

`data-model` · trigger `validate` · applies to Quotation Item · confidence high

Definition of the `Quotation Item` fields. The field `description` is a Text Editor field. The field `item_group` is a Link to `Item Group`; read-only, hidden. The field `brand` is a Link to `Brand`; read-only, hidden. The field `image` is a Attach field; hidden; filled from `item_code.image`. The field `image_view` is a Image field with option `image`. The field `qty` is a Float field; mandatory. The field `stock_uom` is a Link to `UOM`; read-only. The field `uom` is a Link to `UOM`; mandatory. The field `conversion_factor` is a Float field; mandatory, read-only; precision 9. The field `stock_qty` is a Float field; read-only, not copied to duplicates or amendments.

**Evidence** [quotation_item.json L134–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L134-L156) `<module>`; [quotation_item.json L162–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L162-L186) `<module>`; [quotation_item.json L191–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L191-L214) `<module>`; [quotation_item.json L553–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L553-L576) `<module>`; [quotation_item.py L8–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.py#L8-L77) `QuotationItem`

---

<a id="e-sell-order-145"></a>

### E-SELL-ORDER-145 · Quotation Item fields ordered_qty to discount_percentage

`data-model` · trigger `validate` · applies to Quotation Item · confidence high

Definition of the `Quotation Item` fields. The field `ordered_qty` is a Float field; mandatory, read-only, hidden, not copied to duplicates or amendments, not allowed to be negative; default `0`. The field `actual_qty` is a Float field; read-only, not copied to duplicates or amendments, editable after submission. The field `company_total_stock` is a Float field; read-only, not copied to duplicates or amendments, editable after submission. The field `price_list_rate` is a Currency field with option `currency`; read-only. The field `base_price_list_rate` is a Currency field with option `Company:company:default_currency`; read-only. The field `discount_and_margin` is a Section Break field; its section opens expanded when any of `margin_type`, `discount_amount` or `distributed_discount_amount` is non-empty and non-zero. The field `margin_type` is a Select with the choices blank, `Percentage`, `Amount`; shown only when `price_list_rate` is non-zero. The field `margin_rate_or_amount` is a Float field; shown only when `margin_type` is chosen and `price_list_rate` is non-zero. The field `rate_with_margin` is a Currency field with option `currency`; read-only; shown only when `margin_type`, `price_list_rate` and `margin_rate_or_amount` are all non-empty and non-zero. The field `discount_percentage` is a Percent field; shown only when `price_list_rate` is non-zero.

**Evidence** [quotation_item.json L219–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L219-L273) `<module>`; [quotation_item.json L278–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L278-L295) `<module>`; [quotation_item.json L472–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L472-L481) `<module>`; [quotation_item.json L678–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L678-L683) `<module>`; [quotation_item.json L704–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L704-L724) `<module>`; [quotation_item.py L8–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.py#L8-L77) `QuotationItem`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-146"></a>

### E-SELL-ORDER-146 · Quotation Item fields discount_amount to base_rate

`data-model` · trigger `validate` · applies to Quotation Item · confidence high

Definition of the `Quotation Item` fields. The field `discount_amount` is a Currency field with option `currency`; shown only when `price_list_rate` is non-zero. The field `distributed_discount_amount` is a Currency field with option `currency`. The field `mapped_additional_discount_amount` is a Currency field with option `currency`; read-only; default `0`; precision 9. The field `base_rate_with_margin` is a Currency field with option `Company:company:default_currency`; read-only; shown only when `margin_type`, `price_list_rate` and `margin_rate_or_amount` are all non-empty and non-zero. The field `rate` is a Currency field with option `currency`. The field `net_rate` is a Currency field with option `currency`; read-only. The field `amount` is a Currency field with option `currency`; read-only. The field `net_amount` is a Currency field with option `currency`; read-only. The field `item_tax_template` is a Link to `Item Tax Template`. The field `base_rate` is a Currency field with option `Company:company:default_currency`; read-only.

**Evidence** [quotation_item.json L219–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L219-L230) `<module>`; [quotation_item.json L250–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L250-L264) `<module>`; [quotation_item.json L289–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L289-L304) `<module>`; [quotation_item.json L309–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L309-L351) `<module>`; [quotation_item.json L356–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L356-L367) `<module>`; [quotation_item.json L534–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L534-L540) `<module>`; [quotation_item.json L678–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L678-L694) `<module>`; [quotation_item.py L8–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.py#L8-L77) `QuotationItem`

---

<a id="e-sell-order-147"></a>

### E-SELL-ORDER-147 · Quotation Item fields base_net_rate to gross_profit

`data-model` · trigger `validate` · applies to Quotation Item · confidence high

Definition of the `Quotation Item` fields. The field `base_net_rate` is a Currency field with option `Company:company:default_currency`; read-only. The field `base_amount` is a Currency field with option `Company:company:default_currency`; read-only. The field `base_net_amount` is a Currency field with option `Company:company:default_currency`; read-only. The field `pricing_rules` is a Small Text field; read-only, hidden. The field `stock_uom_rate` is a Currency field with option `currency`; read-only, not copied to duplicates or amendments; shown only when `uom` differs from `stock_uom`. The field `valuation_rate` is a Currency field with option `Company:company:default_currency`; read-only, not copied to duplicates or amendments. The field `gross_profit` is a Currency field with option `Company:company:default_currency`; read-only, not copied to duplicates or amendments.

**Evidence** [quotation_item.json L175–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L175-L186) `<module>`; [quotation_item.json L191–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L191-L197) `<module>`; [quotation_item.json L368–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L368-L403) `<module>`; [quotation_item.json L629–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L629-L638) `<module>`; [quotation_item.json L643–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L643-L661) `<module>`; [quotation_item.py L8–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.py#L8-L77) `QuotationItem`

---

<a id="e-sell-order-148"></a>

### E-SELL-ORDER-148 · Quotation Item fields weight_per_unit to prevdoc_docname

`data-model` · trigger `validate` · applies to Quotation Item · confidence high

Definition of the `Quotation Item` fields. The field `weight_per_unit` is a Float field; read-only. The field `total_weight` is a Float field; read-only. The field `weight_uom` is a Link to `UOM`; read-only. The field `warehouse` is a Link to `Warehouse`. The field `against_blanket_order` is a Check field; not copied to duplicates or amendments; default `0`. The field `blanket_order` is a Link to `Blanket Order`; not copied to duplicates or amendments; shown only when `against_blanket_order` is set. The field `blanket_order_rate` is a Currency field with option `currency`; read-only, not copied to duplicates or amendments; shown only when `against_blanket_order` is set. The field `prevdoc_doctype` is a Link to `DocType`; read-only, hidden, not copied to duplicates or amendments. The field `prevdoc_docname` is a Dynamic Link whose target type is taken from `prevdoc_doctype`; read-only, not copied to duplicates or amendments.

**Evidence** [quotation_item.json L418–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L418-L431) `<module>`; [quotation_item.json L437–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L437-L443) `<module>`; [quotation_item.json L451–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L451-L458) `<module>`; [quotation_item.json L492–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L492-L518) `<module>`; [quotation_item.json L598–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L598-L624) `<module>`; [quotation_item.py L8–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.py#L8-L77) `QuotationItem`

---

<a id="e-sell-order-149"></a>

### E-SELL-ORDER-149 · Quotation Item fields item_balance to page_break

`data-model` · trigger `validate` · applies to Quotation Item · confidence high

Definition of the `Quotation Item` fields. The field `item_balance` is a Section Break field; its section opens expanded when `warehouse` is filled. The field `projected_qty` is a Float field; read-only, editable after submission. The field `stock_balance` is a Button field. The field `item_tax_rate` is a Code field; read-only, hidden. The field `additional_notes` is a Text field. The field `page_break` is a Check field; not copied to duplicates or amendments, editable after submission; default `0`.

**Evidence** [quotation_item.json L444–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L444-L458) `<module>`; [quotation_item.json L463–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L463-L471) `<module>`; [quotation_item.json L482–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L482-L486) `<module>`; [quotation_item.json L519–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L519-L529) `<module>`; [quotation_item.json L541–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L541-L552) `<module>`; [quotation_item.json L583–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.json#L583-L587) `<module>`; [quotation_item.py L8–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation_item/quotation_item.py#L8-L77) `QuotationItem`

---

<a id="e-sell-order-150"></a>

### E-SELL-ORDER-150 · Sales Order identity and naming

`naming` · trigger `validate` · applies to Sales Order · confidence high

`Sales Order` is a standalone document type, not a child table, not a single settings record and not a tree. It is submittable, so records move from draft to submitted to cancelled. Records are named from a naming series held in `naming_series`, whose choices are `SAL-ORD-.YYYY.-`. In addition records can be data imported, field changes are tracked, who has seen a record is tracked, auto repeat is allowed, grid rows are editable in place, the upload-first workflow is enabled, the name is shown in global search. The title shown for a record comes from `customer_name`. Link searches also look in `status,transaction_date,customer,customer_name, territory,order_type,company`. The timeline is linked through `customer`. Lists sort by `creation` in `DESC` order. The grid page length is 50. Link display mode is `Search`.

**Evidence** [sales_order.json L204–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L204-L217) `<module>`; [sales_order.json L3–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L3-L12) `<module>`; [sales_order.json L1777–1787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1777-L1787) `<module>`; [sales_order.json L1862–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1862-L1870) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

---

<a id="e-sell-order-151"></a>

### E-SELL-ORDER-151 · Sales Order role permissions

`permission` · trigger `validate` · applies to Sales Order · confidence high

The `Sales Order` definition grants the following rights by role; a right that is not listed for a role is not granted by this entry. Role Sales User: amend, cancel, create, delete, email, print, read, report, share, submit, write. Role Sales Manager: amend, cancel, create, delete, email, export, import, print, read, report, share, submit, write. Role Maintenance User: amend, cancel, create, delete, email, print, read, report, share, submit, write. Role Accounts User: email, print, read, report. Role Stock User: read, report. Role Sales Manager at permission level 1: read, write. Role Projects Manager: select. Role Projects User: select.

**Evidence** [sales_order.json L1790–1859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1790-L1859) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

---

<a id="e-sell-order-152"></a>

### E-SELL-ORDER-152 · Sales Order fields company to skip_delivery_note

`data-model` · trigger `validate` · applies to Sales Order · confidence high

Definition of the `Sales Order` fields. The field `company` is a Link to `Company`; mandatory, remembered from the last selection. The field `naming_series` is a Select with the choices `SAL-ORD-.YYYY.-`; mandatory, settable only once, not copied to duplicates or amendments. The field `customer` is a Link to `Customer`; mandatory. The field `customer_name` is a Data field; read-only; filled from `customer.customer_name`. The field `order_type` is a Select with the choices blank, `Sales`, `Maintenance`, `Shopping Cart`; mandatory; default `Sales`. The field `transaction_date` is a Date field; mandatory, not copied to duplicates or amendments; default `Today`. The field `transaction_time` is a Time field; default `Now`; shown only when `is_internal_customer` is set; mandatory when `is_internal_customer` is set. The field `delivery_date` is a Date field; not copied to duplicates or amendments, editable after submission; shown only when `skip_delivery_note` is not set. The field `tax_id` is a Data field; read-only; filled from `customer.tax_id`. The field `skip_delivery_note` is a Check field; default `0`; shown only when `order_type` is Maintenance.

**Evidence** [sales_order.json L204–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L204-L256) `<module>`; [sales_order.json L281–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L281-L322) `<module>`; [sales_order.json L347–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L347-L356) `<module>`; [sales_order.json L1436–1453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1436-L1453) `<module>`; [sales_order.json L1740–1747](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1740-L1747) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

---

<a id="e-sell-order-153"></a>

### E-SELL-ORDER-153 · Sales Order fields has_unit_price_items to price_list_currency

`data-model` · trigger `validate` · applies to Sales Order · confidence high

Definition of the `Sales Order` fields. The field `has_unit_price_items` is a Check field; hidden, not copied to duplicates or amendments; default `0`. The field `is_subcontracted` is a Check field; default `0`. The field `amended_from` is a Link to `Sales Order`; read-only, hidden, not copied to duplicates or amendments, not restricted by user permissions. The field `cost_center` is a Link to `Cost Center`. The field `project` is a Link to `Project`. The field `currency_and_price_list` is a Section Break field with option `fa fa-tag`; its section opens expanded when `currency` is filled and differs from the company currency. The field `currency` is a Link to `Currency`; mandatory; read-only when `inter_company_order_reference` is filled. The field `conversion_rate` is a Float field; mandatory; precision 9. The field `selling_price_list` is a Link to `Price List`; mandatory. The field `price_list_currency` is a Link to `Currency`; mandatory, read-only.

**Evidence** [sales_order.json L265–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L265-L295) `<module>`; [sales_order.json L484–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L484-L522) `<module>`; [sales_order.json L530–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L530-L553) `<module>`; [sales_order.json L1119–1140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1119-L1140) `<module>`; [sales_order.json L1507–1512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1507-L1512) `<module>`; [sales_order.json L1664–1671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1664-L1671) `<module>`; [sales_order.json L1679–1685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1679-L1685) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

---

<a id="e-sell-order-154"></a>

### E-SELL-ORDER-154 · Sales Order fields plc_conversion_rate to reserve_stock

`data-model` · trigger `validate` · applies to Sales Order · confidence high

Definition of the `Sales Order` fields. The field `plc_conversion_rate` is a Float field; mandatory; precision 9. The field `ignore_pricing_rule` is a Check field; default `0`; at permission level 1. The field `scan_barcode` is a Data field with option `Barcode`. The field `last_scanned_warehouse` is a Data field; virtual (not stored); shown only when `last_scanned_warehouse` is filled. The field `set_warehouse` is a Link to `Warehouse`. The field `reserve_stock` is a Check field; not copied to duplicates or amendments; default `0`; shown only when the document is a draft or `reserve_stock` is set, and `is_subcontracted` is not set.

**Evidence** [sales_order.json L554–574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L554-L574) `<module>`; [sales_order.json L583–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L583-L591) `<module>`; [sales_order.json L601–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L601-L608) `<module>`; [sales_order.json L1595–1605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1595-L1605) `<module>`; [sales_order.json L1672–1685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1672-L1685) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

---

<a id="e-sell-order-155"></a>

### E-SELL-ORDER-155 · Sales Order fields items to net_total

`data-model` · trigger `validate` · applies to Sales Order · confidence high

Definition of the `Sales Order` fields. The field `items` is a child table of `Sales Order Item` rows; mandatory. The field `total_qty` is a Float field; read-only. The field `total_net_weight` is a Float field; read-only; shown only when `total_net_weight` is non-empty and non-zero. The field `base_total` is a Currency field with option `Company:company:default_currency`; read-only. The field `base_net_total` is a Currency field with option `Company:company:default_currency`; read-only. The field `total` is a Currency field with option `currency`; read-only. The field `net_total` is a Currency field with option `currency`; read-only.

**Evidence** [sales_order.json L609–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L609-L620) `<module>`; [sales_order.json L649–679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L649-L679) `<module>`; [sales_order.json L686–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L686-L714) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-156"></a>

### E-SELL-ORDER-156 · Sales Order fields tax_category to taxes

`data-model` · trigger `validate` · applies to Sales Order · confidence high

Definition of the `Sales Order` fields. The field `tax_category` is a Link to `Tax Category`. The field `taxes_and_charges` is a Link to `Sales Taxes and Charges Template`. The field `shipping_rule` is a Link to `Shipping Rule`. The field `incoterm` is a Link to `Incoterm`. The field `named_place` is a Data field; shown only when `incoterm` has a value. The field `taxes` is a child table of `Sales Taxes and Charges` rows.

**Evidence** [sales_order.json L724–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L724-L732) `<module>`; [sales_order.json L739–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L739-L748) `<module>`; [sales_order.json L756–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L756-L776) `<module>`; [sales_order.json L1583–1594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1583-L1594) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-157"></a>

### E-SELL-ORDER-157 · Sales Order fields base_total_taxes_and_charges to rounded_total

`data-model` · trigger `validate` · applies to Sales Order · confidence high

Definition of the `Sales Order` fields. The field `base_total_taxes_and_charges` is a Currency field with option `Company:company:default_currency`; read-only. The field `total_taxes_and_charges` is a Currency field with option `currency`; read-only. The field `grand_total` is a Currency field with option `currency`; read-only. The field `in_words` is a Data field; read-only; maximum length 240. The field `disable_rounded_total` is a Check field; default `0`; shown only when `grand_total` is non-zero. The field `rounding_adjustment` is a Currency field with option `currency`; read-only, not copied to duplicates or amendments; shown only when `disable_rounded_total` is not set. The field `rounded_total` is a Currency field with option `currency`; read-only; shown only when `disable_rounded_total` is not set.

**Evidence** [sales_order.json L802–814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L802-L814) `<module>`; [sales_order.json L821–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L821-L830) `<module>`; [sales_order.json L966–1016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L966-L1016) `<module>`; [sales_order.json L1463–1469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1463-L1469) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

---

<a id="e-sell-order-158"></a>

### E-SELL-ORDER-158 · Sales Order fields base_grand_total to discount_amount

`data-model` · trigger `validate` · applies to Sales Order · confidence high

Definition of the `Sales Order` fields. The field `base_grand_total` is a Currency field with option `Company:company:default_currency`; read-only. The field `base_in_words` is a Data field; read-only; maximum length 240. The field `base_rounding_adjustment` is a Currency field with option `Company:company:default_currency`; read-only, not copied to duplicates or amendments; shown only when `disable_rounded_total` is not set. The field `base_rounded_total` is a Currency field with option `Company:company:default_currency`; read-only; shown only when `disable_rounded_total` is not set. The field `advance_paid` is a Currency field with option `party_account_currency`; read-only, not copied to duplicates or amendments. The field `apply_discount_on` is a Select with the choices blank, `Grand Total`, `Net Total`; default `Grand Total`. The field `base_discount_amount` is a Currency field with option `Company:company:default_currency`; read-only. The field `coupon_code` is a Link to `Coupon Code`. The field `additional_discount_percentage` is a Float field. The field `discount_amount` is a Currency field with option `currency`.

**Evidence** [sales_order.json L860–887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L860-L887) `<module>`; [sales_order.json L894–965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L894-L965) `<module>`; [sales_order.json L1017–1027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1017-L1027) `<module>`; [sales_order.json L1463–1469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1463-L1469) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

---

<a id="e-sell-order-159"></a>

### E-SELL-ORDER-159 · Sales Order fields other_charges_calculation to contact_info

`data-model` · trigger `validate` · applies to Sales Order · confidence high

Definition of the `Sales Order` fields. The field `other_charges_calculation` is a Text Editor field; read-only, not copied to duplicates or amendments. The field `item_wise_tax_details` is a child table of `Item Wise Tax Detail` rows; hidden, not copied to duplicates or amendments. The field `packing_list` is a Section Break field with option `fa fa-suitcase`; shown only when `is_subcontracted` is not set and `packed_items` has rows; its section opens expanded when `is_subcontracted` is not set and `packed_items` has rows. The field `packed_items` is a child table of `Packed Item` rows; shown only when `packed_items` has rows. The field `pricing_rules` is a child table of `Pricing Rule Detail` rows; read-only. The field `contact_info` is a Tab Break field with option `fa fa-bullhorn`; shown only when `customer` has a value.

**Evidence** [sales_order.json L218–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L218-L232) `<module>`; [sales_order.json L357–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L357-L366) `<module>`; [sales_order.json L628–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L628-L636) `<module>`; [sales_order.json L785–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L785-L795) `<module>`; [sales_order.json L1028–1050](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1028-L1050) `<module>`; [sales_order.json L1679–1694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1679-L1694) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

---

<a id="e-sell-order-160"></a>

### E-SELL-ORDER-160 · Sales Order fields customer_address to contact_email

`data-model` · trigger `validate` · applies to Sales Order · confidence high

Definition of the `Sales Order` fields. The field `customer_address` is a Link to `Address`. The field `address_display` is a Text Editor field; read-only, editable after submission. The field `customer_group` is a Link to `Customer Group`; hidden. The field `territory` is a Link to `Territory`. The field `contact_person` is a Link to `Contact`. The field `contact_display` is a Small Text field; read-only. The field `contact_phone` is a Data field with option `Phone`; read-only. The field `contact_mobile` is a Small Text field with option `Phone`; read-only. The field `contact_email` is a Data field with option `Email`; read-only, hidden.

**Evidence** [sales_order.json L367–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L367-L421) `<module>`; [sales_order.json L465–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L465-L483) `<module>`; [sales_order.json L1427–1435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1427-L1435) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-161"></a>

### E-SELL-ORDER-161 · Sales Order fields shipping_address_name to company_contact_person

`data-model` · trigger `validate` · applies to Sales Order · confidence high

Definition of the `Sales Order` fields. The field `shipping_address_name` is a Link to `Address`. The field `shipping_address` is a Text Editor field; read-only, editable after submission. The field `dispatch_address_name` is a Link to `Address`; editable after submission. The field `dispatch_address` is a Text Editor field; read-only, editable after submission; shown only when `dispatch_address_name` is filled. The field `company_address` is a Link to `Address`. The field `company_address_display` is a Text Editor field; read-only. The field `company_contact_person` is a Link to `Contact`.

**Evidence** [sales_order.json L422–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L422-L437) `<module>`; [sales_order.json L446–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L446-L464) `<module>`; [sales_order.json L1470–1485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1470-L1485) `<module>`; [sales_order.json L1657–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1657-L1663) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

---

<a id="e-sell-order-162"></a>

### E-SELL-ORDER-162 · Sales Order fields ignore_default_payment_terms_template to terms

`data-model` · trigger `validate` · applies to Sales Order · confidence high

Definition of the `Sales Order` fields. The field `ignore_default_payment_terms_template` is a Check field; read-only, hidden; default `0`. The field `payment_terms_template` is a Link to `Payment Terms Template`. The field `payment_schedule` is a child table of `Payment Schedule` rows; not copied to duplicates or amendments. The field `terms_section_break` is a Section Break field with option `fa fa-legal`; its section opens expanded when `terms` has a value. The field `tc_name` is a Link to `Terms and Conditions`. The field `terms` is a Text Editor field.

**Evidence** [sales_order.json L1058–1106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1058-L1106) `<module>`; [sales_order.json L1748–1755](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1748-L1755) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

---

<a id="e-sell-order-163"></a>

### E-SELL-ORDER-163 · Sales Order fields more_info to advance_payment_status

`data-model` · trigger `validate` · applies to Sales Order · confidence high

Definition of the `Sales Order` fields. The field `more_info` is a Tab Break field with option `fa fa-file-text`; its section opens expanded when `project` has a value. The field `status` is a Select with the choices blank, `Draft`, `On Hold`, `To Pay`, `To Deliver and Bill`, `To Bill`, `To Deliver`, `Completed`, `Cancelled`, `Closed`; mandatory, read-only, not copied to duplicates or amendments; default `Draft`. The field `delivery_status` is a Select with the choices `Not Delivered`, `Fully Delivered`, `Partly Delivered`, `Closed`, `Not Applicable`; hidden, not copied to duplicates or amendments. The field `per_delivered` is a Percent field; read-only, not copied to duplicates or amendments; shown only when the record has been saved and `skip_delivery_note_creation` is not set. The field `per_billed` is a Percent field; read-only, not copied to duplicates or amendments; shown only when the record has already been saved. The field `per_picked` is a Percent field; read-only, not copied to duplicates or amendments. The field `billing_status` is a Select with the choices `Not Billed`, `Fully Billed`, `Partly Billed`, `Closed`; hidden, not copied to duplicates or amendments. The field `advance_payment_status` is a Select with the choices `Not Requested`, `Requested`, `Partially Paid`, `Fully Paid`; hidden, not copied to duplicates or amendments.

**Edge cases**

- The display condition of `per_delivered` also tests `skip_delivery_note_creation`, which is not a field of the definition, so in practice that part is always satisfied and the field shows on every saved order.

**Evidence** [sales_order.json L1107–1118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1107-L1118) `<module>`; [sales_order.json L1130–1140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1130-L1140) `<module>`; [sales_order.json L1229–1274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1229-L1274) `<module>`; [sales_order.json L1281–1308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1281-L1308) `<module>`; [sales_order.json L1494–1500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1494-L1500) `<module>`; [sales_order.json L1606–1617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1606-L1617) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

---

<a id="e-sell-order-164"></a>

### E-SELL-ORDER-164 · Sales Order fields sales_team_section_break to sales_team

`data-model` · trigger `validate` · applies to Sales Order · confidence high

Definition of the `Sales Order` fields. The field `sales_team_section_break` is a Section Break field with option `fa fa-group`; its section opens expanded when `commission_rate` is non-zero. The field `sales_partner` is a Link to `Sales Partner`. The field `amount_eligible_for_commission` is a Currency field with option `Company:company:default_currency`; read-only, editable after submission. The field `commission_rate` is a Float field. The field `total_commission` is a Currency field with option `Company:company:default_currency`. The field `section_break1` is a Section Break field; its section opens expanded when `sales_team` has a value. The field `sales_team` is a child table of `Sales Team` rows; editable after submission.

**Evidence** [sales_order.json L1309–1332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1309-L1332) `<module>`; [sales_order.json L1341–1384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1341-L1384) `<module>`; [sales_order.json L1486–1493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1486-L1493) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

---

<a id="e-sell-order-165"></a>

### E-SELL-ORDER-165 · Sales Order fields loyalty_points_redemption to update_auto_repeat_reference

`data-model` · trigger `validate` · applies to Sales Order · confidence high

Definition of the `Sales Order` fields. The field `loyalty_points_redemption` is a Section Break field; hidden. The field `loyalty_points` is a Int field; read-only, hidden. The field `loyalty_amount` is a Currency field with option `Company:company:default_currency`; read-only, hidden. The field `from_date` is a Date field; not copied to duplicates or amendments, editable after submission. The field `to_date` is a Date field; not copied to duplicates or amendments, editable after submission. The field `auto_repeat` is a Link to `Auto Repeat`; not copied to duplicates or amendments. The field `update_auto_repeat_reference` is a Button field; editable after submission; shown only when `auto_repeat` is filled.

**Evidence** [sales_order.json L831–859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L831-L859) `<module>`; [sales_order.json L1385–1402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1385-L1402) `<module>`; [sales_order.json L1409–1426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1409-L1426) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

---

<a id="e-sell-order-166"></a>

### E-SELL-ORDER-166 · Sales Order fields letter_head to utm_content

`data-model` · trigger `validate` · applies to Sales Order · confidence high

Definition of the `Sales Order` fields. The field `letter_head` is a Link to `Letter Head`; editable after submission. The field `group_same_items` is a Check field; editable after submission; default `0`. The field `select_print_heading` is a Link to `Print Heading`; not copied to duplicates or amendments, editable after submission. The field `language` is a Link to `Language`; read-only; filled from `customer.language` only when empty. The field `utm_source` is a Link to `UTM Source`. The field `utm_medium` is a Link to `UTM Medium`. The field `utm_campaign` is a Link to `UTM Campaign`. The field `utm_content` is a Data field.

**Evidence** [sales_order.json L1161–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1161-L1184) `<module>`; [sales_order.json L1194–1217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1194-L1217) `<module>`; [sales_order.json L1622–1656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1622-L1656) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

---

<a id="e-sell-order-167"></a>

### E-SELL-ORDER-167 · Sales Order fields is_internal_customer to party_account_currency

`data-model` · trigger `validate` · applies to Sales Order · confidence high

Definition of the `Sales Order` fields. The field `is_internal_customer` is a Check field; read-only; default `0`; filled from `customer.is_internal_customer`. The field `po_no` is a Data field; editable after submission. The field `po_date` is a Date field; editable after submission; shown only when `po_no` is filled. The field `represents_company` is a Link to `Company`; read-only, not restricted by user permissions; filled from `customer.represents_company`. The field `title` is a Data field; not copied to duplicates or amendments, editable after submission. The field `inter_company_order_reference` is a Link to `Purchase Order`; read-only, not copied to duplicates or amendments. The field `party_account_currency` is a Link to `Currency`; read-only, hidden, not copied to duplicates or amendments.

**Evidence** [sales_order.json L323–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L323-L346) `<module>`; [sales_order.json L1119–1129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1119-L1129) `<module>`; [sales_order.json L1141–1152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1141-L1152) `<module>`; [sales_order.json L1446–1462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1446-L1462) `<module>`; [sales_order.json L1768–1775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1768-L1775) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

---

<a id="e-sell-order-168"></a>

### E-SELL-ORDER-168 · Sales Order fields proforma_tab to proforma_html

`data-model` · trigger `validate` · applies to Sales Order · confidence high

Definition of the `Sales Order` fields. The field `proforma_tab` is a Tab Break field; hidden. The field `proforma_html` is a HTML field.

**Evidence** [sales_order.json L1529–1539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1529-L1539) `<module>`; [sales_order.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L80-L83) `WarehouseRequired`

---

<a id="e-sell-order-169"></a>

### E-SELL-ORDER-169 · Sales Order Item identity and naming

`naming` · trigger `validate` · applies to Sales Order Item · confidence high

`Sales Order Item` is a child table: its rows exist only inside a parent document and it declares no role permissions of its own. It is not submittable. Row names are random (`hash`). In addition field changes are tracked, grid rows are editable in place, grid rows can be bulk edited. Lists sort by `creation` in `DESC` order. The grid page length is 50.

**Evidence** [sales_order_item.json L3–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L3-L8) `<module>`; [sales_order_item.json L1049–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L1049-L1064) `<module>`; [sales_order_item.py L9–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.py#L9-L106) `SalesOrderItem`

---

<a id="e-sell-order-170"></a>

### E-SELL-ORDER-170 · Sales Order Item fields fg_item to item_name

`data-model` · trigger `validate` · applies to Sales Order Item · confidence high

Definition of the `Sales Order Item` fields. The field `fg_item` is a Link to `Item`; shown only when `is_subcontracted` of the parent document is set; mandatory when `is_subcontracted` of the parent document is set. The field `fg_item_qty` is a Float field; shown only when `is_subcontracted` of the parent document is set; mandatory when `is_subcontracted` of the parent document is set. The field `item_code` is a Link to `Item`; mandatory. The field `customer_item_code` is a Data field; read-only, hidden. The field `ensure_delivery_based_on_produced_serial_no` is a Check field; default `0`. The field `is_stock_item` is a Check field; hidden; default `0`; filled from `item_code.is_stock_item`. The field `reserve_stock` is a Check field; editable after submission; default `1`; shown only when `is_stock_item` is set, the parent's `is_subcontracted` is not set and `ensure_delivery_based_on_produced_serial_no` is not set. The field `delivery_date` is a Date field; not copied to duplicates or amendments, editable after submission; shown only when `skip_delivery_note` of the parent document is not set. The field `item_name` is a Data field; mandatory.

**Evidence** [sales_order_item.json L125–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L125-L152) `<module>`; [sales_order_item.json L157–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L157-L167) `<module>`; [sales_order_item.json L183–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L183-L193) `<module>`; [sales_order_item.json L896–905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L896-L905) `<module>`; [sales_order_item.json L926–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L926-L935) `<module>`; [sales_order_item.json L1024–1039](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L1024-L1039) `<module>`; [sales_order_item.py L9–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.py#L9-L106) `SalesOrderItem`

---

<a id="e-sell-order-171"></a>

### E-SELL-ORDER-171 · Sales Order Item fields description to conversion_factor

`data-model` · trigger `validate` · applies to Sales Order Item · confidence high

Definition of the `Sales Order Item` fields. The field `description` is a Text Editor field. The field `item_group` is a Link to `Item Group`; read-only, hidden. The field `brand` is a Link to `Brand`; read-only, hidden. The field `image` is a Attach field; hidden; filled from `item_code.image`. The field `image_view` is a Image field with option `image`. The field `qty` is a Float field; mandatory, not allowed to be negative. The field `stock_uom` is a Link to `UOM`; read-only; shown only when `uom` differs from `stock_uom`. The field `subcontracted_qty` is a Float field; read-only, not copied to duplicates or amendments, editable after submission, not allowed to be negative; default `0`; shown only when `is_subcontracted` of the parent document is set. The field `uom` is a Link to `UOM`; mandatory. The field `conversion_factor` is a Float field; mandatory, read-only; precision 9; shown only when `uom` differs from `stock_uom`.

**Evidence** [sales_order_item.json L174–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L174-L182) `<module>`; [sales_order_item.json L194–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L194-L207) `<module>`; [sales_order_item.json L213–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L213-L237) `<module>`; [sales_order_item.json L242–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L242-L258) `<module>`; [sales_order_item.json L571–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L571-L592) `<module>`; [sales_order_item.json L1012–1023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L1012-L1023) `<module>`; [sales_order_item.py L9–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.py#L9-L106) `SalesOrderItem`

---

<a id="e-sell-order-172"></a>

### E-SELL-ORDER-172 · Sales Order Item fields stock_qty to discount_amount

`data-model` · trigger `validate` · applies to Sales Order Item · confidence high

Definition of the `Sales Order Item` fields. The field `stock_qty` is a Float field; read-only, not copied to duplicates or amendments; shown only when `uom` differs from `stock_uom`. The field `stock_reserved_qty` is a Float field; read-only, not copied to duplicates or amendments, not allowed to be negative; default `0`; shown only when `stock_reserved_qty` is non-zero. The field `price_list_rate` is a Currency field with option `currency`; read-only. The field `base_price_list_rate` is a Currency field with option `Company:company:default_currency`; read-only. The field `discount_and_margin` is a Section Break field; its section opens expanded when any of `margin_type`, `discount_amount` or `distributed_discount_amount` is non-empty and non-zero. The field `margin_type` is a Select with the choices blank, `Percentage`, `Amount`; shown only when `price_list_rate` is non-zero. The field `margin_rate_or_amount` is a Float field; shown only when `margin_type` is chosen and `price_list_rate` is non-zero. The field `rate_with_margin` is a Currency field with option `currency`; read-only; shown only when `margin_type`, `price_list_rate` and `margin_rate_or_amount` are all non-empty and non-zero. The field `discount_percentage` is a Percent field; shown only when `price_list_rate` is non-zero. The field `discount_amount` is a Currency field with option `currency`; shown only when `price_list_rate` is non-zero.

**Evidence** [sales_order_item.json L226–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L226-L237) `<module>`; [sales_order_item.json L242–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L242-L248) `<module>`; [sales_order_item.json L259–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L259-L267) `<module>`; [sales_order_item.json L272–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L272-L326) `<module>`; [sales_order_item.json L331–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L331-L349) `<module>`; [sales_order_item.json L906–917](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L906-L917) `<module>`; [sales_order_item.json L936–942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L936-L942) `<module>`; [sales_order_item.py L9–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.py#L9-L106) `SalesOrderItem`

---

<a id="e-sell-order-173"></a>

### E-SELL-ORDER-173 · Sales Order Item fields distributed_discount_amount to stock_uom_rate

`data-model` · trigger `validate` · applies to Sales Order Item · confidence high

Definition of the `Sales Order Item` fields. The field `distributed_discount_amount` is a Currency field with option `currency`. The field `mapped_additional_discount_amount` is a Currency field with option `currency`; read-only; default `0`; precision 9. The field `base_rate_with_margin` is a Currency field with option `Company:company:default_currency`; read-only; shown only when `margin_type`, `price_list_rate` and `margin_rate_or_amount` are all non-empty and non-zero. The field `rate` is a Currency field with option `currency`; shown only when `type` is not the empty string. The field `amount` is a Currency field with option `currency`; read-only. The field `item_tax_template` is a Link to `Item Tax Template`. The field `base_rate` is a Currency field with option `Company:company:default_currency`; read-only. The field `base_amount` is a Currency field with option `Company:company:default_currency`; read-only. The field `pricing_rules` is a Small Text field; read-only, hidden. The field `stock_uom_rate` is a Currency field with option `currency`; read-only, not copied to duplicates or amendments; shown only when `uom` differs from `stock_uom`.

**Edge cases**

- The display condition of `rate` tests `type`, which is not a field of the row, so the condition is always satisfied and `rate` is effectively always shown.

**Evidence** [sales_order_item.json L226–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L226-L237) `<module>`; [sales_order_item.json L242–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L242-L248) `<module>`; [sales_order_item.json L272–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L272-L283) `<module>`; [sales_order_item.json L303–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L303-L317) `<module>`; [sales_order_item.json L350–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L350-L358) `<module>`; [sales_order_item.json L364–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L364-L390) `<module>`; [sales_order_item.json L395–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L395-L426) `<module>`; [sales_order_item.json L709–715](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L709-L715) `<module>`; [sales_order_item.json L824–833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L824-L833) `<module>`; [sales_order_item.json L936–953](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L936-L953) `<module>`; [sales_order_item.py L9–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.py#L9-L106) `SalesOrderItem`

---

<a id="e-sell-order-174"></a>

### E-SELL-ORDER-174 · Sales Order Item fields is_free_item to gross_profit

`data-model` · trigger `validate` · applies to Sales Order Item · confidence high

Definition of the `Sales Order Item` fields. The field `is_free_item` is a Check field; read-only; default `0`. The field `grant_commission` is a Check field; read-only; default `0`; filled from `item_code.grant_commission`. The field `net_rate` is a Currency field with option `currency`; read-only. The field `net_amount` is a Currency field with option `currency`; read-only. The field `base_net_rate` is a Currency field with option `Company:company:default_currency`; read-only. The field `base_net_amount` is a Currency field with option `Company:company:default_currency`; read-only. The field `billed_amt` is a Currency field with option `currency`; read-only, not copied to duplicates or amendments. The field `valuation_rate` is a Currency field with option `Company:company:default_currency`; read-only, not copied to duplicates or amendments. The field `gross_profit` is a Currency field with option `Company:company:default_currency`; read-only, not copied to duplicates or amendments.

**Evidence** [sales_order_item.json L427–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L427-L434) `<module>`; [sales_order_item.json L439–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L439-L454) `<module>`; [sales_order_item.json L459–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L459-L474) `<module>`; [sales_order_item.json L593–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L593-L621) `<module>`; [sales_order_item.json L834–842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L834-L842) `<module>`; [sales_order_item.py L9–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.py#L9-L106) `SalesOrderItem`

---

<a id="e-sell-order-175"></a>

### E-SELL-ORDER-175 · Sales Order Item fields drop_ship_section to weight_uom

`data-model` · trigger `validate` · applies to Sales Order Item · confidence high

Definition of the `Sales Order Item` fields. The field `drop_ship_section` is a Section Break field; shown only when `is_subcontracted` of the parent document is not set; its section opens expanded when `delivered_by_supplier` equals 1 or `supplier` is filled. The field `delivered_by_supplier` is a Check field; default `0`. The field `supplier` is a Link to `Supplier`; editable after submission. The field `item_weight_details` is a Section Break field; shown only when `is_subcontracted` of the parent document is not set. The field `weight_per_unit` is a Float field. The field `total_weight` is a Float field; read-only. The field `weight_uom` is a Link to `UOM`.

**Evidence** [sales_order_item.json L475–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L475-L518) `<module>`; [sales_order_item.json L524–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L524-L529) `<module>`; [sales_order_item.py L9–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.py#L9-L106) `SalesOrderItem`

---

<a id="e-sell-order-176"></a>

### E-SELL-ORDER-176 · Sales Order Item fields warehouse_and_reference to blanket_order_rate

`data-model` · trigger `validate` · applies to Sales Order Item · confidence high

Definition of the `Sales Order Item` fields. The field `warehouse_and_reference` is a Section Break field; shown only when `is_subcontracted` of the parent document is not set. The field `warehouse` is a Link to `Warehouse`; shown only when `delivered_by_supplier` is not 1. The field `target_warehouse` is a Link to `Warehouse`; hidden, not copied to duplicates or amendments, not restricted by user permissions; shown only when `delivered_by_supplier` is not 1. The field `prevdoc_docname` is a Link to `Quotation`; read-only, not copied to duplicates or amendments. The field `quotation_item` is a Data field; read-only, hidden, not copied to duplicates or amendments. The field `against_blanket_order` is a Check field; default `0`. The field `blanket_order` is a Link to `Blanket Order`; not copied to duplicates or amendments; shown only when `against_blanket_order` is set. The field `blanket_order_rate` is a Currency field with option `currency`; read-only, not copied to duplicates or amendments; shown only when `against_blanket_order` is set.

**Evidence** [sales_order_item.json L484–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L484-L490) `<module>`; [sales_order_item.json L530–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L530-L570) `<module>`; [sales_order_item.json L622–639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L622-L639) `<module>`; [sales_order_item.json L805–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L805-L810) `<module>`; [sales_order_item.json L876–884](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L876-L884) `<module>`; [sales_order_item.py L9–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.py#L9-L106) `SalesOrderItem`

---

<a id="e-sell-order-177"></a>

### E-SELL-ORDER-177 · Sales Order Item fields available_quantity_section to requested_qty

`data-model` · trigger `validate` · applies to Sales Order Item · confidence high

Definition of the `Sales Order Item` fields. The field `available_quantity_section` is a Section Break field; shown only when `is_subcontracted` of the parent document is not set. The field `actual_qty` is a Float field; read-only, not copied to duplicates or amendments, editable after submission. The field `company_total_stock` is a Float field; read-only, not copied to duplicates or amendments, editable after submission. The field `add_schedule` is a Button field. The field `bom_no` is a Link to `BOM`; not copied to duplicates or amendments. The field `projected_qty` is a Float field; read-only, not copied to duplicates or amendments, editable after submission. The field `ordered_qty` is a Float field; read-only, not copied to duplicates or amendments. The field `planned_qty` is a Float field; read-only, hidden, not copied to duplicates or amendments. The field `production_plan_qty` is a Float field; read-only, not copied to duplicates or amendments. The field `requested_qty` is a Float field; read-only, not copied to duplicates or amendments.

**Evidence** [sales_order_item.json L644–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L644-L675) `<module>`; [sales_order_item.json L727–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L727-L741) `<module>`; [sales_order_item.json L811–818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L811-L818) `<module>`; [sales_order_item.json L918–925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L918-L925) `<module>`; [sales_order_item.json L954–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L954-L962) `<module>`; [sales_order_item.json L967–972](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L967-L972) `<module>`; [sales_order_item.json L1007–1011](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L1007-L1011) `<module>`; [sales_order_item.json L1040–1047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L1040-L1047) `<module>`; [sales_order_item.py L9–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.py#L9-L106) `SalesOrderItem`

---

<a id="e-sell-order-178"></a>

### E-SELL-ORDER-178 · Sales Order Item fields work_order_qty to additional_notes

`data-model` · trigger `validate` · applies to Sales Order Item · confidence high

Definition of the `Sales Order Item` fields. The field `work_order_qty` is a Float field; read-only, not copied to duplicates or amendments. The field `delivered_qty` is a Float field; read-only, not copied to duplicates or amendments. The field `produced_qty` is a Float field; read-only, hidden. The field `returned_qty` is a Float field; read-only, not copied to duplicates or amendments; shown only when `returned_qty` is non-zero. The field `picked_qty` is a Float field; read-only, not copied to duplicates or amendments. The field `additional_notes` is a Text field.

**Evidence** [sales_order_item.json L676–704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L676-L704) `<module>`; [sales_order_item.json L742–755](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L742-L755) `<module>`; [sales_order_item.json L800–804](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L800-L804) `<module>`; [sales_order_item.json L843–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L843-L850) `<module>`; [sales_order_item.py L9–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.py#L9-L106) `SalesOrderItem`

---

<a id="e-sell-order-179"></a>

### E-SELL-ORDER-179 · Sales Order Item fields page_break to purchase_order_item

`data-model` · trigger `validate` · applies to Sales Order Item · confidence high

Definition of the `Sales Order Item` fields. The field `page_break` is a Check field; editable after submission; default `0`. The field `item_tax_rate` is a Code field; read-only, hidden. The field `transaction_date` is a Date field; read-only, hidden. The field `material_request` is a Link to `Material Request`. The field `purchase_order` is a Link to `Purchase Order`; read-only. The field `material_request_item` is a Data field. The field `purchase_order_item` is a Data field; read-only.

**Evidence** [sales_order_item.json L716–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L716-L726) `<module>`; [sales_order_item.json L756–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L756-L778) `<module>`; [sales_order_item.json L856–864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L856-L864) `<module>`; [sales_order_item.json L869–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L869-L875) `<module>`; [sales_order_item.json L885–895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L885-L895) `<module>`; [sales_order_item.py L9–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.py#L9-L106) `SalesOrderItem`

---

<a id="e-sell-order-180"></a>

### E-SELL-ORDER-180 · Sales Order Item fields cost_center to project

`data-model` · trigger `validate` · applies to Sales Order Item · confidence high

Definition of the `Sales Order Item` fields. The field `cost_center` is a Link to `Cost Center`; editable after submission; default `:Company`. The field `project` is a Link to `Project`; editable after submission.

**Evidence** [sales_order_item.json L979–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L979-L989) `<module>`; [sales_order_item.json L994–1001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.json#L994-L1001) `<module>`; [sales_order_item.py L9–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.py#L9-L106) `SalesOrderItem`

---

<a id="e-sell-order-181"></a>

### E-SELL-ORDER-181 · Form setup: create menu, fetched tax id and pickers

`defaulting` · trigger `client` · applies to Sales Order · confidence high

When the Sales Order form is set up, the browser registers the documents that can be made from it (Delivery Note, Pick List, Sales Invoice, Material Request, Purchase Order, Project, Payment Entry under the label Payment, Work Order, Production Plan and Maintenance Schedule) and copies `tax_id` from the chosen customer. The `bom_no` picker on item rows is limited to BOMs of the row item, the `sales_person` picker in `sales_team` offers only enabled sales persons, and users cannot add or delete rows of the `packed_items` grid.

**Evidence** [sales_order.js L10–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L10-L24) `<module>`; [sales_order.js L43–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L43-L61) `<module>`

---

<a id="e-sell-order-182"></a>

### E-SELL-ORDER-182 · Item row availability indicator

`report` · trigger `client` · applies to Sales Order, Sales Order Item · confidence high

On the Sales Order item grid each item code gets a colour. A row with no `qty` on a document with `has_unit_price_items` is yellow. Otherwise the row is green when `stock_qty` minus `delivered_qty` times `conversion_factor`, rounded at the precision of `stock_qty`, is at most `actual_qty`, and orange when the quantity still to deliver exceeds the stock on hand.

**Formula**

pending = round(stock_qty - delivered_qty * conversion_factor); green if pending &lt;= actual_qty

**Evidence** [sales_order.js L26–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L26-L41) `<module>`

---

<a id="e-sell-order-183"></a>

### E-SELL-ORDER-183 · Parent delivery date pushed to item rows

`defaulting` · trigger `client` · applies to Sales Order · confidence high

Entering a `delivery_date` on the order header writes it to every item row; clearing the header date changes no row. When an item code is chosen on a row, the row takes the header `delivery_date`, or, if the header has none, the value of the first item row; nothing is copied when the row is the first or only row. Editing a row delivery date to a value while the header date is empty copies it only into item rows that have no delivery date.

**Evidence** [sales_order.js L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L63-L69) `<module>`; [sales_order.js L852–857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L852-L857) `<module>`; [sales_order.js L904–908](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L904-L908) `<module>`; [utils.js L298–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L298-L307) `<module>`; [script_manager.js L273–288](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/script_manager.js#L273-L288) `<module>`

---

<a id="e-sell-order-184"></a>

### E-SELL-ORDER-184 · Delivery date on newly added item rows

`defaulting` · trigger `client` · applies to Sales Order · confidence high

When an item row is added, it takes the order `project` and `delivery_date` when the header has them. For each of those two fields that the header leaves empty, the value is copied from the first item row instead. Nothing is copied when the new row is the first or only row.

**Evidence** [sales_order.js L1265–1281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1265-L1281) `<module>`; [script_manager.js L273–288](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/script_manager.js#L273-L288) `<module>`

---

<a id="e-sell-order-185"></a>

### E-SELL-ORDER-185 · Order type change clears skip delivery note

`state` · trigger `client` · applies to Sales Order · confidence high

When `order_type` is changed to anything other than Maintenance while `skip_delivery_note` is ticked, the browser unticks `skip_delivery_note`.

**Evidence** [sales_order.js L70–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L70-L74) `<module>`

---

<a id="e-sell-order-186"></a>

### E-SELL-ORDER-186 · Transaction date change clears delivery dates

`defaulting` · trigger `client` · applies to Sales Order · confidence high

Changing `transaction_date` clears `delivery_date` on the header and on every item row, and sets the earliest selectable day of the header delivery date picker to the new transaction date. This limit is only a date picker restriction and is applied only when a transaction date is present.

**Evidence** [sales_order.js L75–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L75-L81) `<module>`; [sales_order.js L1905–1911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1905-L1911) `<module>`

---

<a id="e-sell-order-187"></a>

### E-SELL-ORDER-187 · Initial values of a new order form

`defaulting` · trigger `client` · applies to Sales Order · confidence high

On load an empty `transaction_date` is set to today, and on a new document `advance_paid` is reset to 0 so that a copy or amendment does not inherit an earlier advance. The form also excludes Purchase Order, Unreconcile Payment, Unreconcile Payment Entries and Delivery Schedule Item from the cascade that offers to cancel all linked documents.

**Evidence** [sales_order.js L219–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L219-L222) `<module>`; [sales_order.js L247–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L247-L257) `<module>`

---

<a id="e-sell-order-188"></a>

### E-SELL-ORDER-188 · Warehouse pickers on the order

`validation` · trigger `client` · applies to Sales Order · confidence high

Warehouse pickers on the order offer only non-group warehouses whose company is empty or equals the order company. On an item row that already has an item code, the picker additionally uses the server warehouse query filtered by that item in the stock bins.

**Evidence** [sales_order.js L223–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L223-L245) `<module>`

---

<a id="e-sell-order-189"></a>

### E-SELL-ORDER-189 · Delivery schedule button visibility

`permission` · trigger `client` · applies to Sales Order · confidence high

On every refresh the `add_schedule` button of item rows is hidden on a new, unsaved order and on a submitted order, and shown otherwise.

**Evidence** [sales_order.js L83–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L83-L88) `<module>`

---

<a id="e-sell-order-190"></a>

### E-SELL-ORDER-190 · Update items and stock reservation buttons on submitted orders

`permission` · trigger `client` · applies to Sales Order · confidence high

On a submitted order that is not Closed, has `per_delivered` and `per_billed` both below 100, is not subcontracted and on which the user has write permission, an Update Items button allows changing and adding item rows; the dialog is told whether stock is already reserved. Under the same conditions a Reserve button appears when the server flagged unreserved stock (`has_unreserved_stock`) and `per_picked` is 0. Independently of the order status, Unreserve and Reserved Stock buttons appear when the server flagged reserved stock (`has_reserved_stock`), the user may cancel Stock Reservation Entry and the order is not subcontracted.

**Evidence** [sales_order.js L90–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L90-L141) `<module>`

---

<a id="e-sell-order-191"></a>

### E-SELL-ORDER-191 · Update items button offered by the order controller

`permission` · trigger `client` · applies to Sales Order · confidence high

The order form controller also adds an Update Items button on a submitted order whose status is neither Closed nor Completed and whose `per_delivered` and `per_billed` are both below 100, unless the server load flags say `can_update_items` is false. This second path does not itself test write permission or subcontracting.

**Evidence** [sales_order.js L989–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L989-L1005) `<module>`

---

<a id="e-sell-order-192"></a>

### E-SELL-ORDER-192 · Reservation switches hidden when stock reservation is off

`state` · trigger `client` · applies to Sales Order · confidence high

On a draft order that is not subcontracted the form asks the server for the stock reservation status. When it is off, the header `reserve_stock` is set to 0 and made read-only and hidden, the item `reserve_stock` column is hidden, read-only and defaults to 0, and the row field `ensure_delivery_based_on_produced_serial_no` is hidden. On submitted and cancelled orders the help text of `reserve_stock` is removed. A draft that has `has_unit_price_items` on and has already been saved also shows a note that it contains unit price items, subcontracted or not.

**Conditions**

- The status is asked from the server method `get_stock_reservation_status`, which returns Stock Settings `enable_stock_reservation`.

**Settings**

- Stock Settings `enable_stock_reservation` off hides and clears the reservation controls.

**Evidence** [sales_order.js L143–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L143-L185) `<module>`; [sales_order.py L2560–2562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2560-L2562) `get_stock_reservation_status`; [sales_order.js L150–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L150-L163) `<module>`; [transaction.js L3619–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3619-L3634) `<module>`

---

<a id="e-sell-order-193"></a>

### E-SELL-ORDER-193 · Fetch items from an internal purchase order

`integration` · trigger `client` · applies to Sales Order · confidence high

On a draft order for an internal customer, a user who may read Purchase Order can pull items from purchase orders through the inter-company mapping. Only submitted purchase orders of the order company that belong to an internal supplier and whose status is not Completed are offered, and the supplier can be preset as a filter.

**Evidence** [sales_order.js L146–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L146-L148) `<module>`; [sales_order.js L187–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L187-L217) `<module>`

---

<a id="e-sell-order-194"></a>

### E-SELL-ORDER-194 · Reservation dialog rows and quantities

`calculation` · trigger `client` · applies to Sales Order, Sales Order Item · confidence high

The Reserve dialog lists, preselected, each order item row with `reserve_stock` set that still has an unreserved quantity, followed by packed bundle components with `reserve_stock` set for which the server reports a positive unreserved quantity. For an item row the unreserved stock quantity is `stock_qty` minus `delivered_qty` times `conversion_factor` minus `stock_reserved_qty`. When that value rounded at `stock_qty` precision is zero or less the result is 0; otherwise the unrounded value divided by `conversion_factor` is offered in the transaction unit.

**Formula**

unreserved = (stock_qty - delivered_qty * conversion_factor - stock_reserved_qty) / conversion_factor, 0 when the rounded numerator &lt;= 0

**Evidence** [sales_order.js L447–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L447-L493) `<module>`; [sales_order.js L1913–1922](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1913-L1922) `<module>`

---

<a id="e-sell-order-195"></a>

### E-SELL-ORDER-195 · Reservation dialog editing

`defaulting` · trigger `client` · applies to Sales Order · confidence high

In the Reserve dialog, choosing a warehouse (limited to non-group warehouses of the order company) overwrites the warehouse of every row except packed components, which keep the packed row warehouse that cannot be edited. A further order item row with `reserve_stock` can be added: its quantity is its unreserved quantity less the quantities already listed for the same row, never below 0, and its warehouse is the dialog warehouse or the row warehouse. Each line requires the order item, item code, warehouse and quantity, and picking another order item in a line fills its item code.

**Edge cases**

- The initial lines take each row's own warehouse even when the dialog warehouse is pre-filled from the order's `set_warehouse`; only a later change of the dialog warehouse overwrites them.
- A row added by hand is listed even when its remaining quantity is 0.

**Evidence** [sales_order.js L264–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L264-L290) `<module>`; [sales_order.js L292–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L292-L336) `<module>`; [sales_order.js L346–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L346-L417) `<module>`

---

<a id="e-sell-order-196"></a>

### E-SELL-ORDER-196 · Reservation dialog submission

`integration` · trigger `client` · applies to Sales Order · confidence high

The primary action of the Reserve dialog sends only the selected lines to the server method `create_stock_reservation_entries` with notification on, then reloads the order.

**Refused when**

- With no line selected the dialog tells the user to select items and nothing is sent.

**Evidence** [sales_order.js L420–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L420-L445) `<module>`

---

<a id="e-sell-order-197"></a>

### E-SELL-ORDER-197 · Unreservation dialog

`integration` · trigger `client` · applies to Sales Order · confidence high

The Unreserve dialog loads the reservation entries of the order and lists those whose `reserved_qty` exceeds `delivered_qty`, showing the difference as the quantity. The selected entry names are sent to `cancel_stock_reservation_entries` and the order is reloaded.

**Refused when**

- With no entry selected the user is asked to select items and nothing is cancelled.

**Formula**

qty = reserved_qty - delivered_qty

**Evidence** [sales_order.js L574–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L574-L600) `<module>`; [sales_order.js L548–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L548-L571) `<module>`

---

<a id="e-sell-order-198"></a>

### E-SELL-ORDER-198 · Open the reserved stock report

`report` · trigger `client` · applies to Sales Order · confidence high

The Reserved Stock button opens the Reserved Stock report filtered by the order company and voucher, from the `transaction_date` of the order to the latest modification date among its item rows.

**Evidence** [sales_order.js L603–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L603-L617) `<module>`

---

<a id="e-sell-order-199"></a>

### E-SELL-ORDER-199 · Open the delivery schedule dialog

`integration` · trigger `client` · applies to Sales Order, Sales Order Item · confidence high

The row button `add_schedule` loads the existing delivery schedule of a saved order item and opens a dialog. The first delivery date defaults to the row `delivery_date`, then the order `delivery_date`, then today; the row quantity is shown read-only; existing schedule lines that have both a date and a quantity are preloaded. Saving sends the lines to `create_delivery_schedule` for that row.

**Refused when**

- An unsaved item row is refused until the order is saved.
- Saving is refused when the schedule has no line.
- Saving is refused when a line has no quantity.
- Saving is refused when the summed quantity of the lines is greater than the row quantity; a smaller total is accepted.

**Edge cases**

- Preloaded lines carry their record `name`, so saving updates those records instead of creating new ones.

**Evidence** [sales_order.js L910–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L910-L928) `<module>`; [sales_order.js L620–647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L620-L647) `<module>`; [sales_order.js L692–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L692-L748) `<module>`

---

<a id="e-sell-order-200"></a>

### E-SELL-ORDER-200 · Generate evenly spaced delivery schedule lines

`calculation` · trigger `client` · applies to Sales Order, Sales Order Item · confidence high

The Get Delivery Schedule button replaces the dialog lines with `no_of_deliveries` lines. Each line except the last gets the row quantity divided by the number of deliveries, truncated to a whole number when the row unit of measure requires whole numbers; the last line gets whatever remains. Dates start at the first delivery date and advance by 7 days for Weekly, or by 1, 3, 6 or 12 months for Monthly, Quarterly, Half Yearly or Yearly, each added to the previous line date.

**Refused when**

- A missing frequency is refused.
- A missing first delivery date is refused.
- A number of deliveries of zero or less is refused.

**Edge cases**

- Generated lines carry no record identifier, so saving them creates new schedule records and the server removes the earlier lines of that row.
- With whole-number units and fewer units than deliveries, the earlier lines get 0 and saving is then refused for a missing quantity.

**Formula**

each = qty / n (truncated if whole); last = qty - sum(previous)

**Evidence** [sales_order.js L750–805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L750-L805) `<module>`; [sales_order.js L653–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L653-L661) `<module>`; [sales_order.js L697–708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L697-L708) `<module>`; [sales_order.py L1153–1154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1153-L1154) `SalesOrder.create_delivery_schedule`

---

<a id="e-sell-order-201"></a>

### E-SELL-ORDER-201 · Header reserve stock switch propagates to rows

`defaulting` · trigger `client` · applies to Sales Order · confidence high

Changing the header `reserve_stock` switch writes the same value to `reserve_stock` on every item row and every packed item row.

**Evidence** [sales_order.js L840–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L840-L846) `<module>`

---

<a id="e-sell-order-202"></a>

### E-SELL-ORDER-202 · Choose finished good for a subcontracted service item

`defaulting` · trigger `client` · applies to Sales Order, Sales Order Item · confidence high

On a subcontracted order, choosing an item code on a row without `fg_item` looks up the Subcontracting BOMs of that service item. With exactly one finished good the row takes it as `fg_item` together with its unit of measure; with several the user picks one in a dialog; with none nothing is filled.

**Evidence** [sales_order.js L859–901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L859-L901) `<module>`

---

<a id="e-sell-order-203"></a>

### E-SELL-ORDER-203 · Sync service item and finished good quantities

`calculation` · trigger `client` · applies to Sales Order, Sales Order Item · confidence high

On a subcontracted order, setting `fg_item` fills the row item code with the service item of its Subcontracting BOM, sets `qty` to `fg_item_qty` times the BOM `conversion_factor` and sets the unit to the service item unit. Changing `qty` sets `fg_item_qty` to `qty` divided by that factor, but only when the row item code and unit still equal the BOM service item and its unit.

**Formula**

qty = fg_item_qty * conversion_factor; fg_item_qty = qty / conversion_factor

**Evidence** [sales_order.js L930–972](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L930-L972) `<module>`

---

<a id="e-sell-order-204"></a>

### E-SELL-ORDER-204 · Status buttons on submitted orders

`state` · trigger `client` · applies to Sales Order · confidence high

Users with submit permission get status buttons on a submitted order. An On Hold order offers Resume, and also Close while delivery or billing is below 100 percent. A Closed order offers Re-open. Any other order that is neither Closed nor On Hold offers Hold and Close while `per_delivered` or `per_billed` is below 100.

**Evidence** [sales_order.js L1006–1031](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1006-L1031) `<module>`; [sales_order.js L1032–1057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1032-L1057) `<module>`

---

<a id="e-sell-order-205"></a>

### E-SELL-ORDER-205 · Hold, resume, close and reopen requests

`state` · trigger `client` · applies to Sales Order · confidence high

Hold asks for a mandatory reason, records it as a comment on the order and only if that succeeds requests status On Hold. Close requests status Closed; Resume and Re-open both request status Draft. Every request calls the server method `update_status` with the order name and requested status, then reloads the form.

**Evidence** [sales_order.js L1843–1893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1843-L1893) `<module>`; [sales_order.js L1012–1012](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1012-L1012) `<module>`; [sales_order.js L1026–1026](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1026-L1026) `<module>`

---

<a id="e-sell-order-206"></a>

### E-SELL-ORDER-206 · Offer subcontracting inward order and pick list

`permission` · trigger `client` · applies to Sales Order · confidence high

On a submitted order that is neither Closed nor On Hold, a subcontracted order offers a Subcontracting Inward Order while some row has `subcontracted_qty` below `stock_qty`. A Pick List is offered when no stock is reserved, `per_picked` and `per_delivered` are below 100, the user may create a Pick List and the order is not subcontracted.

**Evidence** [sales_order.js L1058–1082](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1058-L1082) `<module>`

---

<a id="e-sell-order-207"></a>

### E-SELL-ORDER-207 · Offer delivery note, work order and production plan

`permission` · trigger `client` · applies to Sales Order · confidence high

For a submitted order that is neither Closed nor On Hold, delivery is allowed when `skip_delivery_note` is off and either the order has unit price items or some row with `delivered_by_supplier` equal to 0 has more quantity than `delivered_qty`. The Delivery Note, Work Order and Production Plan actions need allowed delivery, `per_delivered` below 100 and an order type that is Sales, Shopping Cart or any custom type other than Maintenance, plus create permission on each; Work Order and Production Plan are not offered on subcontracted orders.

**Evidence** [sales_order.js L1034–1039](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1034-L1039) `<module>`; [sales_order.js L1084–1119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1084-L1119) `<module>`

---

<a id="e-sell-order-208"></a>

### E-SELL-ORDER-208 · Offer sales invoice and material requests

`permission` · trigger `client` · applies to Sales Order · confidence high

On a submitted order that is neither Closed nor On Hold, a Sales Invoice is offered when the server flagged potentially billable items and the user may create invoices, or whenever the order is subcontracted. Material Request and Request for Raw Materials are offered on non-subcontracted orders to users who may create Material Request, when the order has no order type or its type is not Maintenance and `per_delivered` is below 100.

**Evidence** [sales_order.js L1121–1153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1121-L1153) `<module>`

---

<a id="e-sell-order-209"></a>

### E-SELL-ORDER-209 · Offer purchase order, maintenance, project and internal order

`permission` · trigger `client` · applies to Sales Order · confidence high

On a submitted order that is neither Closed nor On Hold, a Purchase Order is offered for a non-internal customer on a non-subcontracted order to a user who may create Purchase Orders. Maintenance Visit and Maintenance Schedule are offered while `per_delivered` is below 100 for Maintenance or custom order types, and Project while `per_delivered` is below 100, each subject to create permission. For an internal customer an inter-company purchase order is offered, labelled as internal when `company` equals `represents_company`, only if the user may create a Purchase Order, at least one item row that is not closed still has a pending quantity above 0, and the order was not itself made from a counterpart document. The pending quantity of a row is its `qty` when nothing has yet been received against it, otherwise (`stock_qty` minus received stock quantity, rounded at `stock_qty` precision) divided by `conversion_factor`, rounded at `qty` precision. The order counts as made from a counterpart when it has `inter_company_order_reference` or `inter_company_invoice_reference` and no received quantity refers to its rows.

**Evidence** [sales_order.js L1155–1203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1155-L1203) `<module>`; [sales_order.js L1084–1088](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1084-L1088) `<module>`; [transaction.js L1201–1236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1201-L1236) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-sell-order-210"></a>

### E-SELL-ORDER-210 · Offer payment request and payment

`permission` · trigger `client` · applies to Sales Order · confidence high

On a submitted order that is not Closed, including On Hold orders, Payment Request and Payment are offered while `per_billed` is below 100 plus the system over billing allowance (`over_billing_allowance`), each only to users allowed to create that document.

**Evidence** [sales_order.js L1205–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1205-L1224) `<module>`

---

<a id="e-sell-order-211"></a>

### E-SELL-ORDER-211 · Get items from quotations

`integration` · trigger `client` · applies to Sales Order · confidence high

On a draft, non-subcontracted order a user who may read Quotation can pull rows from quotations of the same company that are submitted and whose status is neither Lost nor Ordered, optionally filtered by the customer, and may select individual item rows to import.

**Evidence** [sales_order.js L1227–1260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1227-L1260) `<module>`

---

<a id="e-sell-order-212"></a>

### E-SELL-ORDER-212 · Delivery date required on item rows

`validation` · trigger `client` · applies to Sales Order · confidence high

The item `delivery_date` column is mandatory in the browser exactly when `order_type` is Sales and `skip_delivery_note` is off; the form re-evaluates this on refresh and when either field changes.

**Evidence** [sales_order.js L1434–1443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1434-L1443) `<module>`; [sales_order.js L1262–1262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1262-L1262) `<module>`

---

<a id="e-sell-order-213"></a>

### E-SELL-ORDER-213 · Manufacture dialog from the order

`integration` · trigger `client` · applies to Sales Order · confidence high

The Work Order action asks the server for items that can be manufactured. An empty answer only shows an orange notice. Otherwise a dialog lists them with a mandatory BOM (limited to BOMs of the item) and pending quantity, and no rows can be added. The selected rows are sent to `make_work_orders` with company, order and project, and links to the created work orders are shown.

**Refused when**

- Creating without any selected row is refused.

**Edge cases**

- The dialog passes the project from the form object rather than from the order document. The form object is not given a `project` value by these lines, so the order's project does not appear to reach the created work orders.

**Open questions**

- Whether the framework form object ever exposes a `project` property; if not, work orders created from this dialog have no project.

**Evidence** [sales_order.js L1290–1309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1290-L1309) `<module>`; [sales_order.js L1317–1365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1317-L1365) `<module>`; [sales_order.js L1367–1402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1367-L1402) `<module>`

---

<a id="e-sell-order-214"></a>

### E-SELL-ORDER-214 · Raw material request dialog

`integration` · trigger `client` · applies to Sales Order · confidence high

Request for Raw Materials asks the server for the finished goods of the order that have a BOM, preselects them all and opens a dialog with the options `include_exploded_items` and `ignore_existing_ordered_qty`, a warehouse per row, a mandatory BOM and required quantity, and rows that cannot be deleted. The notice about items without a BOM appears only when the server returns no value at all; an empty list still opens the dialog with no rows. The dialog values are sent to `make_raw_material_request` with company, order and the order's project; a resulting material request is linked in a message, and the order is reloaded.

**Evidence** [sales_order.js L1445–1466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1445-L1466) `<module>`; [sales_order.js L1468–1533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1468-L1533) `<module>`; [sales_order.py L2495–2503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2495-L2503) `get_work_order_items`; [sales_order.py L2542–2557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2542-L2557) `get_work_order_items`

---

<a id="e-sell-order-215"></a>

### E-SELL-ORDER-215 · Choose delivery dates before making a delivery note

`integration` · trigger `client` · applies to Sales Order · confidence high

Creating a delivery note from the button passes a reserved-stock flag set to true. When no item rows are selected and the rows carry more than one distinct delivery date, a dialog lists the dates, preticking those that are not after the current day, and passes the ticked dates to the mapping. Otherwise the mapping is opened with an empty date list.

**Edge cases**

- Unticking every date passes an empty list, and the server applies no date filter for an empty list, so all dates are delivered.
- Rows without a delivery date count as their own distinct date.

**Evidence** [sales_order.js L1557–1618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1557-L1618) `<module>`; [sales_order.js L1620–1631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1620-L1631) `<module>`; [sales_order.py L1547–1549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1547-L1549) `make_delivery_note`

---

<a id="e-sell-order-216"></a>

### E-SELL-ORDER-216 · Purchase order dialog from the order

`calculation` · trigger `client` · applies to Sales Order, Sales Order Item · confidence high

The Purchase Order action lists order rows still to be purchased. A row counts as ordered by its `ordered_qty`; for a row with packed bundle components it counts as fully ordered (`stock_qty`) only when every component has `ordered_qty` at least its `qty`, and as 0 otherwise. The pending quantity shown is `stock_qty` minus the ordered quantity, divided by `conversion_factor`, only for positive values, with the row supplier preset.

**Steps**

1. The dialog opens with every listed row already selected.
2. The pending quantity is not rounded.

**Refused when**

- The action is refused when no row has a positive stock quantity left to order.

**Formula**

pending_qty = (stock_qty - ordered) / conversion_factor

**Evidence** [sales_order.js L1668–1678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1668-L1678) `<module>`; [sales_order.js L1801–1826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1801-L1826) `<module>`; [sales_order.js L1828–1841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1828-L1841) `<module>`

---

<a id="e-sell-order-217"></a>

### E-SELL-ORDER-217 · Submit the purchase order selection

`integration` · trigger `client` · applies to Sales Order · confidence high

In the purchase order dialog, choosing a supplier at the top assigns it to the selected rows. Creating calls `make_purchase_order` with the order name and the selected rows. A single resulting purchase order is opened; several lead to the purchase order list.

**Refused when**

- Creating with no selected row is refused.
- Creating is refused when a selected row has no supplier.

**Evidence** [sales_order.js L1685–1699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1685-L1699) `<module>`; [sales_order.js L1754–1797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1754-L1797) `<module>`

---

<a id="e-sell-order-218"></a>

### E-SELL-ORDER-218 · Mapped document actions from the order

`integration` · trigger `client` · applies to Sales Order · confidence high

The create actions for pick list, production plan, material request, sales invoice, maintenance schedule, project, inter-company purchase order, maintenance visit and subcontracting inward order each open a new document mapped by the matching server method from the current order; the browser adds no calculation of its own.

**Evidence** [sales_order.js L1283–1288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1283-L1288) `<module>`; [sales_order.js L1412–1432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1412-L1432) `<module>`; [sales_order.js L1633–1666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1633-L1666) `<module>`; [sales_order.js L1894–1900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1894-L1900) `<module>`

---

<a id="e-sell-order-219"></a>

### E-SELL-ORDER-219 · Sales order list status indicator

`report` · trigger `client` · applies to Sales Order · confidence high

The order list shows one indicator, taking the first match: Closed (green); On Hold (orange); Completed (green); To Pay (gray) when `advance_payment_status` is Requested. Otherwise, when delivery notes are not skipped and `per_delivered` is below 100: Overdue (red) if `delivery_date` is in the past, else To Deliver if `grand_total` is 0, else To Deliver and Bill if `per_billed` is below 100, else To Deliver (all orange). Otherwise To Bill (orange) when delivery is exactly 100, the grand total is not 0 and billing is below 100, or when delivery is skipped and billing is below 100. Other orders get no indicator.

**Evidence** [sales_order_list.js L15–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order_list.js#L15-L69) `<module>`

---

<a id="e-sell-order-220"></a>

### E-SELL-ORDER-220 · Sales order list bulk actions

`integration` · trigger `client` · applies to Sales Order · confidence high

The order list can close or re-open selected orders (requesting status Closed or Submitted) and, with create permission, bulk create Sales Invoices, Delivery Notes and advance Payment Entries. For delivery notes, when the server reports that a cut-off date is enabled, a date defaulting to tomorrow is asked and passed as `until_delivery_date`.

**Evidence** [sales_order_list.js L71–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order_list.js#L71-L135) `<module>`

---

<a id="e-sell-order-221"></a>

### E-SELL-ORDER-221 · Sales order calendar

`report` · trigger `client` · applies to Sales Order · confidence high

The order calendar and Gantt view place each order on its `delivery_date` with the customer name as title, loading events through `get_events`, and filter by customer, `delivery_status` and `billing_status`. An entry is styled success when Closed or Fully Delivered, danger when Not Delivered and warning when Partly Delivered.

**Evidence** [sales_order_calendar.js L4–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order_calendar.js#L4-L46) `<module>`

---

<a id="e-sell-order-222"></a>

### E-SELL-ORDER-222 · Proforma controls on the sales order

`permission` · trigger `client` · applies to Sales Order, Proforma Invoice · confidence high

The proforma tab of a Sales Order is hidden on each refresh. Nothing more happens on a draft or when the server did not flag `enable_proforma_invoice`. Otherwise the list of submitted and cancelled proformas is rendered, and after rendering the tab is shown again only if the list holds at least one proforma. A submitted order also gets a Create button for a Proforma Invoice, whether or not any proforma exists yet.

**Edge cases**

- A cancelled order still renders its proforma list but gets no Create button.

**Evidence** [sales_order_proforma.js L5–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_order_proforma.js#L5-L20) `<module>`; [sales_order_proforma.js L26–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_order_proforma.js#L26-L36) `<module>`; [sales_order_proforma.js L258–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_order_proforma.js#L258-L276) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-sell-order-223"></a>

### E-SELL-ORDER-223 · Proforma creation dialog

`defaulting` · trigger `client` · applies to Proforma Invoice · confidence high

The dialog loads the order rows from the server. It requires a naming series (default the first option), offers a print format limited to Sales Order formats (default the configured proforma format) and a letter head, and a basis of Quantity (default) or Amount; hiding item quantity in print is offered only for Amount. Each row starts with quantity and amount still available: ordered less already in proformas, never below 0.

**Formula**

qty = max(0, qty - proformed_qty); amount = max(0, amount - proformed_amount)

**Evidence** [sales_order_proforma.js L38–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_order_proforma.js#L38-L57) `<module>`; [sales_order_proforma.js L63–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_order_proforma.js#L63-L111) `<module>`; [sales_order_proforma.js L153–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_order_proforma.js#L153-L166) `<module>`

---

<a id="e-sell-order-224"></a>

### E-SELL-ORDER-224 · Proforma dialog amount derivation and over-order warning

`calculation` · trigger `client` · applies to Proforma Invoice · confidence high

In Quantity basis editing a quantity recomputes the amount of every row as quantity times rate. Amount can be edited only in Amount basis; quantity stays editable in both. A non-blocking warning lists item codes whose already issued quantity (or amount) plus the entered one exceeds the ordered figure by more than 0.0001.

**Edge cases**

- Switching the basis back to Quantity does not recompute amounts typed while the basis was Amount; they are recomputed only when a quantity is edited.

**Formula**

warn if proformed + entered &gt; ordered + 0.0001

**Evidence** [sales_order_proforma.js L127–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_order_proforma.js#L127-L151) `<module>`; [sales_order_proforma.js L169–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_order_proforma.js#L169-L208) `<module>`

---

<a id="e-sell-order-225"></a>

### E-SELL-ORDER-225 · Create a proforma from the dialog

`integration` · trigger `client` · applies to Proforma Invoice · confidence high

Only rows with a positive amount (Amount basis) or positive quantity (Quantity basis) are sent, each with order row, description, quantity and amount, to `make_proforma_invoice` together with basis, hide-quantity flag, series, print format and letter head. On success the form reloads and switches to the proforma tab.

**Refused when**

- With no row having a positive value the user is told to enter one and nothing is created.

**Evidence** [sales_order_proforma.js L210–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_order_proforma.js#L210-L251) `<module>`

---

<a id="e-sell-order-226"></a>

### E-SELL-ORDER-226 · Proforma list, PDF and email

`report` · trigger `client` · applies to Proforma Invoice · confidence high

The order lists its submitted and cancelled proformas, newest first, and shows the tab only when at least one exists. Each row can open its stored PDF, when there is one, or be emailed: the recipients field is mandatory, takes comma separated addresses, defaults to the order `contact_email` and calls `send_proforma_email`. A New Proforma Invoice button appears under the list only for a submitted order.

**Refused when**

- A cancelled proforma cannot be emailed.

**Evidence** [sales_order_proforma.js L258–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_order_proforma.js#L258-L276) `<module>`; [sales_order_proforma.js L300–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_order_proforma.js#L300-L337) `<module>`; [sales_order_proforma.js L339–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_order_proforma.js#L339-L365) `<module>`

---

<a id="e-sell-order-227"></a>

### E-SELL-ORDER-227 · Proforma form hides the primary button when cancelled

`state` · trigger `client` · applies to Proforma Invoice · confidence high

On the Proforma Invoice form the primary page button is shown for drafts and submitted documents and hidden on a cancelled one.

**Evidence** [proforma_invoice.js L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/proforma_invoice/proforma_invoice.js#L4-L8) `<module>`

---

<a id="e-sell-order-228"></a>

### E-SELL-ORDER-228 · Customer company restriction cleanup

`defaulting` · trigger `client` · applies to Customer · confidence high

Unticking `restrict_to_companies` empties `allowed_companies`. The company picker of that table uses the company restriction query.

**Evidence** [customer.js L5–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L5-L14) `<module>`

---

<a id="e-sell-order-229"></a>

### E-SELL-ORDER-229 · Customer create menu

`integration` · trigger `client` · applies to Customer · confidence high

A saved customer offers Accounts Receivable and General Ledger views filtered to that customer, and Create actions for Quotation, Opportunity and Payment Entry through server mappings, a blank Sales Order with the customer preset, a selling Pricing Rule applicable to the customer, and a Bank Account.

**Evidence** [customer.js L22–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L22-L46) `<module>`; [customer.js L163–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L163-L194) `<module>`; [customer.js L334–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L334-L340) `<module>`

---

<a id="e-sell-order-230"></a>

### E-SELL-ORDER-230 · Customer form pickers

`validation` · trigger `client` · applies to Customer · confidence high

On the customer form the price list picker shows selling price lists, the receivable `account` picker shows non-group Asset accounts of type Receivable in the row company and in the party account currency, and `advance_account` uses the party advance account query. Primary contact and address are searched among records linked to the customer, the default bank account must be a company account, and customer group and territory must be non-group nodes. Choosing `lead_name` fetches the company name into `customer_name`, and the sales partner supplies `default_commission_rate`. The user picker of the `portal_users` table searches all users regardless of user type (`ignore_user_type`).

**Evidence** [customer.js L48–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L48-L75) `<module>`; [customer.js L81–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L81-L115) `<module>`; [customer.js L238–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L238-L252) `<module>`

---

<a id="e-sell-order-231"></a>

### E-SELL-ORDER-231 · Customer field side effects

`defaulting` · trigger `client` · applies to Customer · confidence high

A new customer form clears `represents_company`. Choosing a primary address fills `primary_address` with its text rendering and clearing it empties that field. `represents_company` is mandatory while `is_internal_customer` is ticked. Removing the primary contact clears `mobile_no` and `email_id`, choosing a `loyalty_program` resets `loyalty_program_tier`, and saving discards the cached Lead named in `lead_name`.

**Evidence** [customer.js L77–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L77-L79) `<module>`; [customer.js L117–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L117-L154) `<module>`; [customer.js L254–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L254-L256) `<module>`

---

<a id="e-sell-order-232"></a>

### E-SELL-ORDER-232 · Customer form refresh display

`permission` · trigger `client` · applies to Customer · confidence high

The naming series field is shown only while the customer is new and the customer naming setting `cust_master_name` is Naming Series; otherwise it is hidden. On a saved customer only, a customer with a customer group offers to copy the group details, with common party accounting enabled and create permission on Party Link it offers linking a supplier, and loyalty points are shown as indicators for each company in `dashboard_info` that has points, naming the company when there are several. The sales team grid hides `allocated_amount` and `incentives`.

**Evidence** [customer.js L156–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L156-L161) `<module>`; [customer.js L195–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L195-L236) `<module>`; [utils.js L113–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L113-L121) `<module>`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-sell-order-233"></a>

### E-SELL-ORDER-233 · Customer items tab and group details action

`report` · trigger `client` · applies to Customer · confidence high

A saved customer has an items tab, built from the shared party items component with Sales Order as the order type, that shows frequently ordered items and the customer specific item list; the screen states that once such a list has a rule only listed items can be sold to the customer. The group details action calls `get_customer_group_details` and refreshes the form.

**Evidence** [customer.js L227–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L227-L227) `<module>`; [customer.js L258–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L258-L291) `<module>`

---

<a id="e-sell-order-234"></a>

### E-SELL-ORDER-234 · Link a customer with a supplier

`integration` · trigger `client` · applies to Customer · confidence high

The link dialog requires a supplier and calls `create_party_link` with the customer as primary party, then reports success or failure.

**Evidence** [customer.js L292–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L292-L333) `<module>`

---

<a id="e-sell-order-235"></a>

### E-SELL-ORDER-235 · Customer list hold indicator

`report` · trigger `client` · applies to Customer · confidence high

The customer list shows a red On Hold indicator when the customer is not disabled, `on_hold` is set and `release_date` is empty or later than today.

**Evidence** [customer_list.js L11–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_list.js#L11-L16) `<module>`

---

<a id="e-sell-order-236"></a>

### E-SELL-ORDER-236 · Installation note pickers and defaults

`defaulting` · trigger `client` · applies to Installation Note, Installation Note Item · confidence high

On the Installation Note form, addresses and contacts are searched for the chosen customer, and the serial and batch bundle picker of a row shows non-cancelled bundles of the row item for this document type that belong to this document or to none. An empty `status` is set to Draft and a new document gets today as `inst_date`. Choosing a customer asks the server for the party details, which needs the document to have a company: without one the choice is undone and refused. Choosing an address or contact fills its display details.

**Refused when**

- A customer is chosen while `company` is empty.

**Edge cases**

- Because the date is set for every unsaved document, a new note mapped from another document also has its `inst_date` replaced by today on load.

**Evidence** [installation_note.js L5–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.js#L5-L38) `<module>`; [installation_note.js L40–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.js#L40-L49) `<module>`; [party.js L94–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L94-L104) `<module>`

---

<a id="e-sell-order-237"></a>

### E-SELL-ORDER-237 · Installation note items from delivery notes

`integration` · trigger `client` · applies to Installation Note · confidence high

A draft installation note can pull items from delivery notes that are submitted, belong to the company, are neither Stopped nor Closed and have `per_installed` below 99.99, optionally filtered by customer.

**Evidence** [installation_note.js L57–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.js#L57-L79) `<module>`

---

<a id="e-sell-order-238"></a>

### E-SELL-ORDER-238 · Product bundle form and list

`validation` · trigger `client` · applies to Product Bundle, Product Bundle Item · confidence high

The parent item `new_item_code` of a Product Bundle can be changed only while the record is new and is searched with the bundle parent query; component item codes use the standard item query.

**Evidence** [product_bundle.js L5–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.js#L5-L17) `<module>`

---

<a id="e-sell-order-239"></a>

### E-SELL-ORDER-239 · Product bundle list indicator

`report` · trigger `client` · applies to Product Bundle · confidence high

The Product Bundle list shows a disabled bundle as Disabled (grey) and every other bundle as Active (green).

**Evidence** [product_bundle_list.js L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle_list.js#L4-L12) `<module>`

---

<a id="e-sell-order-240"></a>

### E-SELL-ORDER-240 · Quotation form setup

`validation` · trigger `client` · applies to Quotation, Quotation Item · confidence high

On the Quotation form `quotation_to` is limited to Customer, Lead, Prospect and CRM Deal. Packed item rows cannot be added or deleted by hand, their serial and batch bundle picker shows non-cancelled bundles of the item for this document or none, and item warehouses must be non-group warehouses of the company. An item code is marked yellow when the row has no quantity on a quotation with unit price items. A saved draft with `has_unit_price_items` on also shows a note that it contains unit price items.

**Evidence** [quotation.js L12–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L12-L50) `<module>`; [quotation.js L57–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L57-L59) `<module>`; [transaction.js L3619–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3619-L3634) `<module>`

---
