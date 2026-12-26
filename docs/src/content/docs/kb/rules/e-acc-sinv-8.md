---
title: "E-ACC-SINV: rules 852 to 933"
description: "Rule catalogue for Sales invoice and point of sale, part 8 of 8."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 8 of 8 for [Sales invoice and point of sale](/kb/accounting/e-acc-sinv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-sinv-852"></a>

### E-ACC-SINV-852 · POS Profile · field definitions item_groups to expense_account

`data-model` · trigger `document definition` · applies to POS Profile · confidence high

The POS Profile definition declares the following data fields in the group running from `item_groups` to `expense_account`. They are `item_groups` (table of POS Item Group rows); `customer_groups` (table of POS Customer Group rows); `letter_head` (link to Letter Head); `tc_name` (link to Terms and Conditions); `select_print_heading` (link to Print Heading); `selling_price_list` (link to Price List); `currency` (link to Currency, mandatory); `write_off_account` (link to Account, mandatory); `write_off_cost_center` (link to Cost Center, mandatory); `account_for_change_amount` (link to Account); `income_account` (link to Account); `expense_account` (link to Account).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_profile.json L157–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L157-L163) `<module>`; [pos_profile.json L168–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L168-L174) `<module>`; [pos_profile.json L181–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L181-L190) `<module>`; [pos_profile.json L196–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L196-L212) `<module>`; [pos_profile.json L218–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L218-L254) `<module>`; [pos_profile.json L259–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L259-L273) `<module>`; [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`

---

<a id="e-acc-sinv-853"></a>

### E-ACC-SINV-853 · POS Profile · field definitions cost_center to allow_rate_change

`data-model` · trigger `document definition` · applies to POS Profile · confidence high

The POS Profile definition declares the following data fields in the group running from `cost_center` to `allow_rate_change`. They are `cost_center` (link to Cost Center); `taxes_and_charges` (link to Sales Taxes and Charges Template); `apply_discount_on` (choice of `Grand Total`, `Net Total`); `tax_category` (link to Tax Category); `print_format` (link to Print Format); `warehouse` (link to Warehouse, mandatory); `ignore_pricing_rule` (yes/no flag); `update_stock` (yes/no flag, read-only, hidden); `hide_unavailable_items` (yes/no flag); `hide_images` (yes/no flag); `auto_add_item_to_cart` (yes/no flag); `allow_rate_change` (yes/no flag).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_profile.json L274–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L274-L296) `<module>`; [pos_profile.json L302–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L302-L307) `<module>`; [pos_profile.json L312–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L312-L365) `<module>`; [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`

---

<a id="e-acc-sinv-854"></a>

### E-ACC-SINV-854 · POS Profile · field definitions allow_discount_change to allow_partial_payment

`data-model` · trigger `document definition` · applies to POS Profile · confidence high

The POS Profile definition declares the following data fields in the group running from `allow_discount_change` to `allow_partial_payment`. They are `allow_discount_change` (yes/no flag); `validate_stock_on_save` (yes/no flag); `write_off_limit` (currency amount, mandatory); `disable_rounded_total` (yes/no flag); `utm_campaign` (link to UTM Campaign); `utm_source` (link to UTM Source); `utm_medium` (link to UTM Campaign); `print_receipt_on_order_complete` (yes/no flag); `project` (link to Project); `set_grand_total_to_default_mop` (yes/no flag); `action_on_new_invoice` (choice of `Always Ask`, `Save Changes and Load New Invoice`, `Discard Changes and Load New Invoice`); `allow_partial_payment` (yes/no flag).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_profile.json L366–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L366-L371) `<module>`; [pos_profile.json L381–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L381-L456) `<module>`; [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`

---

<a id="e-acc-sinv-855"></a>

### E-ACC-SINV-855 · POS Profile User · field definitions default to user

`data-model` · trigger `document definition` · applies to POS Profile User · confidence high

The POS Profile User definition declares the following data fields in the group running from `default` to `user`. They are `default` (yes/no flag); `user` (link to User).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_profile_user.json L12–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile_user/pos_profile_user.json#L12-L25) `<module>`; [pos_profile_user.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile_user/pos_profile_user.py#L8-L9) `<module>`

---

<a id="e-acc-sinv-856"></a>

### E-ACC-SINV-856 · POS Search Fields · field definitions fieldname to field

`data-model` · trigger `document definition` · applies to POS Search Fields · confidence high

The POS Search Fields definition declares the following data fields in the group running from `fieldname` to `field`. They are `fieldname` (text, read-only); `field` (selection list with no stored choices, mandatory).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_search_fields.json L12–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_search_fields/pos_search_fields.json#L12-L25) `<module>`; [pos_search_fields.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_search_fields/pos_search_fields.py#L9-L10) `<module>`

---

<a id="e-acc-sinv-857"></a>

### E-ACC-SINV-857 · POS Settings · field definitions invoice_fields to post_change_gl_entries

`data-model` · trigger `document definition` · applies to POS Settings · confidence high

The POS Settings definition declares the following data fields in the group running from `invoice_fields` to `post_change_gl_entries`. They are `invoice_fields` (table of POS Field rows); `pos_search_fields` (table of POS Search Fields rows); `invoice_type` (choice of `Sales Invoice`, `POS Invoice`); `post_change_gl_entries` (yes/no flag).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [pos_settings.json L16–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.json#L16-L35) `<module>`; [pos_settings.json L44–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.json#L44-L51) `<module>`; [pos_settings.py L49–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L49-L50) `<module>`

---

<a id="e-acc-sinv-858"></a>

### E-ACC-SINV-858 · Sales Invoice · field definitions naming_series to posting_time

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

The Sales Invoice definition declares the following data fields in the group running from `naming_series` to `posting_time`. They are `naming_series` (choice of `ACC-SINV-.YYYY.-`, `ACC-SINV-RET-.YYYY.-`, mandatory, set only once); `customer` (link to Customer, mandatory); `customer_name` (short multi-line text, read-only, in global search); `tax_id` (text, read-only); `project` (link to Project); `is_pos` (yes/no flag); `pos_profile` (link to POS Profile); `is_return` (yes/no flag); `company` (link to Company, mandatory, remembers the last value chosen); `cost_center` (link to Cost Center); `posting_date` (date, mandatory); `posting_time` (time).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice.json L253–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L253-L351) `<module>`; [sales_invoice.json L359–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L359-L409) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`

---

<a id="e-acc-sinv-859"></a>

### E-ACC-SINV-859 · Sales Invoice · field definitions set_posting_time to po_date

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

The Sales Invoice definition declares the following data fields in the group running from `set_posting_time` to `po_date`. They are `set_posting_time` (yes/no flag); `due_date` (date); `amended_from` (link to Sales Invoice, read-only); `return_against` (link to Sales Invoice); `update_billed_amount_in_sales_order` (yes/no flag); `po_no` (text, in global search); `po_date` (date).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice.json L410–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L410-L468) `<module>`; [sales_invoice.json L478–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L478-L488) `<module>`; [sales_invoice.json L495–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L495-L502) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`

---

<a id="e-acc-sinv-860"></a>

### E-ACC-SINV-860 · Sales Invoice · field definitions customer_address to company_address_display

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

The Sales Invoice definition declares the following data fields in the group running from `customer_address` to `company_address_display`. They are `customer_address` (link to Address); `address_display` (rich text, read-only); `contact_person` (link to Contact); `contact_display` (short multi-line text, read-only); `contact_mobile` (short multi-line text of the Phone kind, read-only, hidden); `contact_email` (text of the Email kind, read-only, hidden); `territory` (link to Territory); `shipping_address_name` (link to Address); `shipping_address` (rich text, read-only); `company_address` (link to Address); `company_address_display` (rich text, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice.json L510–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L510-L573) `<module>`; [sales_invoice.json L580–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L580-L615) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`

---

<a id="e-acc-sinv-861"></a>

### E-ACC-SINV-861 · Sales Invoice · field definitions currency to set_warehouse

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

The Sales Invoice definition declares the following data fields in the group running from `currency` to `set_warehouse`. They are `currency` (link to Currency, mandatory); `conversion_rate` (decimal number, mandatory, precision 9); `selling_price_list` (link to Price List, mandatory); `price_list_currency` (link to Currency, mandatory, read-only); `plc_conversion_rate` (decimal number, mandatory, precision 9); `ignore_pricing_rule` (yes/no flag); `set_warehouse` (link to Warehouse).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice.json L626–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L626-L651) `<module>`; [sales_invoice.json L659–711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L659-L711) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`

---

<a id="e-acc-sinv-862"></a>

### E-ACC-SINV-862 · Sales Invoice · field definitions update_stock to total_billing_amount

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

The Sales Invoice definition declares the following data fields in the group running from `update_stock` to `total_billing_amount`. They are `update_stock` (yes/no flag); `scan_barcode` (text of the Barcode kind); `items` (table of Sales Invoice Item rows, mandatory); `pricing_rules` (table of Pricing Rule Detail rows, read-only); `packed_items` (table of Packed Item rows); `product_bundle_help` (display-only HTML area); `timesheets` (table of Sales Invoice Timesheet rows); `total_billing_amount` (currency amount in document currency, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice.json L722–755](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L722-L755) `<module>`; [sales_invoice.json L763–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L763-L771) `<module>`; [sales_invoice.json L782–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L782-L799) `<module>`; [sales_invoice.json L810–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L810-L829) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`

---

<a id="e-acc-sinv-863"></a>

### E-ACC-SINV-863 · Sales Invoice · field definitions total_qty to tax_category

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

The Sales Invoice definition declares the following data fields in the group running from `total_qty` to `tax_category`. They are `total_qty` (decimal number, read-only); `base_total` (currency amount in company currency, read-only); `base_net_total` (currency amount in company currency, mandatory, read-only); `total` (currency amount in document currency, read-only); `net_total` (currency amount in document currency, read-only); `total_net_weight` (decimal number, read-only); `taxes_and_charges` (link to Sales Taxes and Charges Template); `shipping_rule` (link to Shipping Rule); `tax_category` (link to Tax Category).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice.json L836–866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L836-L866) `<module>`; [sales_invoice.json L873–901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L873-L901) `<module>`; [sales_invoice.json L912–922](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L912-L922) `<module>`; [sales_invoice.json L929–947](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L929-L947) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`

---

<a id="e-acc-sinv-864"></a>

### E-ACC-SINV-864 · Sales Invoice · field definitions taxes to base_discount_amount

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

The Sales Invoice definition declares the following data fields in the group running from `taxes` to `base_discount_amount`. They are `taxes` (table of Sales Taxes and Charges rows); `other_charges_calculation` (rich text, read-only); `base_total_taxes_and_charges` (currency amount in company currency, read-only); `total_taxes_and_charges` (currency amount in document currency, read-only); `loyalty_points` (integer); `loyalty_amount` (currency amount in company currency, read-only); `redeem_loyalty_points` (yes/no flag); `loyalty_program` (link to Loyalty Program); `loyalty_redemption_account` (link to Account); `loyalty_redemption_cost_center` (link to Cost Center); `apply_discount_on` (choice of `Grand Total`, `Net Total` or blank, length 15); `base_discount_amount` (currency amount in company currency, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice.json L955–964](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L955-L964) `<module>`; [sales_invoice.json L973–983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L973-L983) `<module>`; [sales_invoice.json L990–1001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L990-L1001) `<module>`; [sales_invoice.json L1008–1017](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1008-L1017) `<module>`; [sales_invoice.json L1026–1057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1026-L1057) `<module>`; [sales_invoice.json L1064–1116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1064-L1116) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`

---

<a id="e-acc-sinv-865"></a>

### E-ACC-SINV-865 · Sales Invoice · field definitions additional_discount_percentage to outstanding_amount

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

The Sales Invoice definition declares the following data fields in the group running from `additional_discount_percentage` to `outstanding_amount`. They are `additional_discount_percentage` (decimal number); `discount_amount` (currency amount in document currency); `base_grand_total` (currency amount in company currency, mandatory, read-only); `base_rounding_adjustment` (currency amount in company currency, read-only); `base_rounded_total` (currency amount in company currency, read-only); `base_in_words` (short multi-line text, read-only, length 240); `grand_total` (currency amount in document currency, mandatory, read-only); `rounding_adjustment` (currency amount in document currency, read-only); `rounded_total` (currency amount in document currency, read-only); `in_words` (short multi-line text, read-only, length 240); `total_advance` (currency amount in party account currency, read-only); `outstanding_amount` (currency amount in party account currency, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice.json L1123–1190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1123-L1190) `<module>`; [sales_invoice.json L1200–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1200-L1275) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`

---

<a id="e-acc-sinv-866"></a>

### E-ACC-SINV-866 · Sales Invoice · field definitions allocate_advances_automatically to payments

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

The Sales Invoice definition declares the following data fields in the group running from `allocate_advances_automatically` to `payments`. They are `allocate_advances_automatically` (yes/no flag); `get_advances` (button); `advances` (table of Sales Invoice Advance rows); `payment_terms_template` (link to Payment Terms Template); `payment_schedule` (table of Payment Schedule rows); `cash_bank_account` (link to Account, hidden); `payments` (table of Sales Invoice Payment rows).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice.json L1287–1314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1287-L1314) `<module>`; [sales_invoice.json L1322–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1322-L1343) `<module>`; [sales_invoice.json L1355–1378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1355-L1378) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`

---

<a id="e-acc-sinv-867"></a>

### E-ACC-SINV-867 · Sales Invoice · field definitions base_paid_amount to write_off_cost_center

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

The Sales Invoice definition declares the following data fields in the group running from `base_paid_amount` to `write_off_cost_center`. They are `base_paid_amount` (currency amount in company currency, read-only); `paid_amount` (currency amount in document currency, read-only); `base_change_amount` (currency amount in company currency, read-only); `change_amount` (currency amount in document currency); `account_for_change_amount` (link to Account); `write_off_amount` (currency amount in document currency); `base_write_off_amount` (currency amount in company currency, read-only); `write_off_outstanding_amount_automatically` (yes/no flag); `write_off_account` (link to Account); `write_off_cost_center` (link to Cost Center).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice.json L1385–1396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1385-L1396) `<module>`; [sales_invoice.json L1403–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1403-L1416) `<module>`; [sales_invoice.json L1426–1437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1426-L1437) `<module>`; [sales_invoice.json L1444–1497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1444-L1497) `<module>`; [sales_invoice.json L1504–1522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1504-L1522) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`

---

<a id="e-acc-sinv-868"></a>

### E-ACC-SINV-868 · Sales Invoice · field definitions tc_name to status

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

The Sales Invoice definition declares the following data fields in the group running from `tc_name` to `status`. They are `tc_name` (link to Terms and Conditions); `terms` (rich text); `letter_head` (link to Letter Head); `group_same_items` (yes/no flag); `language` (link to Language, read-only); `select_print_heading` (link to Print Heading); `inter_company_invoice_reference` (link to Purchase Invoice, read-only); `customer_group` (link to Customer Group, hidden); `is_discounted` (yes/no flag, read-only); `status` (choice of `Draft`, `Return`, `Credit Note Issued`, `Submitted`, `Paid`, `Partly Paid`, `Unpaid`, `Unpaid and Discounted`, `Partly Paid and Discounted`, `Overdue and Discounted`, `Overdue`, `Cancelled`, `Internal Transfer` or blank, read-only, length 30).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice.json L1531–1550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1531-L1550) `<module>`; [sales_invoice.json L1559–1592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1559-L1592) `<module>`; [sales_invoice.json L1599–1612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1599-L1612) `<module>`; [sales_invoice.json L1622–1667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1622-L1667) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`

---

<a id="e-acc-sinv-869"></a>

### E-ACC-SINV-869 · Sales Invoice · field definitions debit_to to sales_team

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

The Sales Invoice definition declares the following data fields in the group running from `debit_to` to `sales_team`. They are `debit_to` (link to Account, mandatory); `party_account_currency` (link to Currency, read-only, hidden); `is_opening` (choice of `No`, `Yes`, hidden, length 4); `remarks` (short multi-line text); `sales_partner` (link to Sales Partner); `commission_rate` (decimal number); `total_commission` (currency amount in company currency); `sales_team` (table of Sales Team rows).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice.json L1679–1717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1679-L1717) `<module>`; [sales_invoice.json L1726–1747](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1726-L1747) `<module>`; [sales_invoice.json L1757–1789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1757-L1789) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`

---

<a id="e-acc-sinv-870"></a>

### E-ACC-SINV-870 · Sales Invoice · field definitions from_date to is_debit_note

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

The Sales Invoice definition declares the following data fields in the group running from `from_date` to `is_debit_note`. They are `from_date` (date); `to_date` (date); `auto_repeat` (link to Auto Repeat, read-only); `update_auto_repeat_reference` (button); `against_income_account` (short multi-line text, hidden); `is_consolidated` (yes/no flag, read-only); `is_internal_customer` (yes/no flag, read-only); `company_tax_id` (text, read-only); `unrealized_profit_loss_account` (link to Account); `represents_company` (link to Company, read-only); `set_target_warehouse` (link to Warehouse); `is_debit_note` (yes/no flag).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice.json L1798–1817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1798-L1817) `<module>`; [sales_invoice.json L1824–1857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1824-L1857) `<module>`; [sales_invoice.json L1872–1933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1872-L1933) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`

---

<a id="e-acc-sinv-871"></a>

### E-ACC-SINV-871 · Sales Invoice · field definitions disable_rounded_total to is_cash_or_non_trade_discount

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

The Sales Invoice definition declares the following data fields in the group running from `disable_rounded_total` to `is_cash_or_non_trade_discount`. They are `disable_rounded_total` (yes/no flag); `additional_discount_account` (link to Account); `dispatch_address_name` (link to Address); `dispatch_address` (rich text, read-only); `ignore_default_payment_terms_template` (yes/no flag, read-only, hidden); `total_billing_hours` (decimal number, read-only); `amount_eligible_for_commission` (currency amount in company currency, read-only); `subscription` (link to Subscription); `is_cash_or_non_trade_discount` (yes/no flag).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice.json L1934–1997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L1934-L1997) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`

---

<a id="e-acc-sinv-872"></a>

### E-ACC-SINV-872 · Sales Invoice · field definitions incoterm to utm_source

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

The Sales Invoice definition declares the following data fields in the group running from `incoterm` to `utm_source`. They are `incoterm` (link to Incoterm); `named_place` (text); `only_include_allocated_payments` (yes/no flag); `use_company_roundoff_cost_center` (yes/no flag); `update_billed_amount_in_delivery_note` (yes/no flag); `dont_create_loyalty_points` (yes/no flag); `coupon_code` (link to Coupon Code); `update_outstanding_for_self` (yes/no flag); `utm_medium` (link to UTM Medium); `utm_content` (text); `utm_campaign` (link to UTM Campaign); `utm_source` (link to UTM Source).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice.json L2085–2141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2085-L2141) `<module>`; [sales_invoice.json L2146–2180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2146-L2180) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`

---

<a id="e-acc-sinv-873"></a>

### E-ACC-SINV-873 · Sales Invoice · field definitions company_contact_person to apply_tds

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

The Sales Invoice definition declares the following data fields in the group running from `company_contact_person` to `apply_tds`. They are `company_contact_person` (link to Contact); `is_created_using_pos` (yes/no flag, hidden); `pos_closing_entry` (link to POS Closing Entry, hidden); `last_scanned_warehouse` (text, not stored); `has_subcontracted` (yes/no flag, read-only, hidden); `item_wise_tax_details` (table of Item Wise Tax Detail rows, hidden); `apply_tds` (yes/no flag).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice.json L2181–2235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2181-L2235) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`

---

<a id="e-acc-sinv-874"></a>

### E-ACC-SINV-874 · Sales Invoice · field definitions tax_withholding_group to title

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

The Sales Invoice definition declares the following data fields in the group running from `tax_withholding_group` to `title`. They are `tax_withholding_group` (link to Tax Withholding Group); `tax_withholding_entries` (table of Tax Withholding Entry rows); `ignore_tax_withholding_threshold` (yes/no flag); `override_tax_withholding_entries` (yes/no flag); `title` (text).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice.json L2244–2268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2244-L2268) `<module>`; [sales_invoice.json L2351–2358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2351-L2358) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`

---

<a id="e-acc-sinv-875"></a>

### E-ACC-SINV-875 · Sales Invoice Advance · field definitions reference_type to difference_posting_date

`data-model` · trigger `document definition` · applies to Sales Invoice Advance · confidence high

The Sales Invoice Advance definition declares the following data fields in the group running from `reference_type` to `difference_posting_date`. They are `reference_type` (link to DocType, read-only); `reference_name` (link whose target type is named by `reference_type`, read-only); `remarks` (long text, read-only); `reference_row` (text, read-only, hidden); `advance_amount` (currency amount in party account currency, read-only); `allocated_amount` (currency amount in party account currency); `exchange_gain_loss` (currency amount in company currency, read-only); `ref_exchange_rate` (decimal number, read-only, not negative); `difference_posting_date` (date).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice_advance.json L21–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_advance/sales_invoice_advance.json#L21-L69) `<module>`; [sales_invoice_advance.json L74–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_advance/sales_invoice_advance.json#L74-L123) `<module>`; [sales_invoice_advance.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_advance/sales_invoice_advance.py#L8-L9) `<module>`

---

<a id="e-acc-sinv-876"></a>

### E-ACC-SINV-876 · Sales Invoice Item · field definitions barcode to image

`data-model` · trigger `document definition` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item definition declares the following data fields in the group running from `barcode` to `image`. They are `barcode` (text); `item_code` (link to Item); `item_name` (text, mandatory); `customer_item_code` (text, read-only, hidden); `description` (rich text); `image_view` (image preview of `image`); `image` (attached file, hidden).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice_item.json L133–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L133-L151) `<module>`; [sales_invoice_item.json L156–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L156-L195) `<module>`; [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`

---

<a id="e-acc-sinv-877"></a>

### E-ACC-SINV-877 · Sales Invoice Item · field definitions qty to base_price_list_rate

`data-model` · trigger `document definition` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item definition declares the following data fields in the group running from `qty` to `base_price_list_rate`. They are `qty` (decimal number); `stock_uom` (link to UOM, read-only); `uom` (link to UOM, mandatory); `conversion_factor` (decimal number, mandatory, precision 9); `stock_qty` (decimal number, read-only); `price_list_rate` (currency amount in document currency, read-only); `base_price_list_rate` (currency amount in company currency, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice_item.json L200–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L200-L219) `<module>`; [sales_invoice_item.json L224–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L224-L248) `<module>`; [sales_invoice_item.json L253–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L253-L272) `<module>`; [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`

---

<a id="e-acc-sinv-878"></a>

### E-ACC-SINV-878 · Sales Invoice Item · field definitions margin_type to is_free_item

`data-model` · trigger `document definition` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item definition declares the following data fields in the group running from `margin_type` to `is_free_item`. They are `margin_type` (choice of `Percentage`, `Amount` or blank); `margin_rate_or_amount` (decimal number); `rate_with_margin` (currency amount in document currency, read-only); `discount_percentage` (percentage); `discount_amount` (currency amount in document currency); `base_rate_with_margin` (currency amount in company currency, read-only); `rate` (currency amount in document currency, mandatory); `amount` (currency amount in document currency, mandatory, read-only); `base_rate` (currency amount in company currency, mandatory, read-only); `base_amount` (currency amount in company currency, mandatory, read-only); `pricing_rules` (short multi-line text, read-only, hidden); `is_free_item` (yes/no flag, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice_item.json L280–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L280-L303) `<module>`; [sales_invoice_item.json L308–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L308-L333) `<module>`; [sales_invoice_item.json L338–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L338-L361) `<module>`; [sales_invoice_item.json L366–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L366-L403) `<module>`; [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`

---

<a id="e-acc-sinv-879"></a>

### E-ACC-SINV-879 · Sales Invoice Item · field definitions net_rate to cost_center

`data-model` · trigger `document definition` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item definition declares the following data fields in the group running from `net_rate` to `cost_center`. They are `net_rate` (currency amount in document currency, read-only); `net_amount` (currency amount in document currency, read-only); `base_net_rate` (currency amount in company currency, read-only); `base_net_amount` (currency amount in company currency, read-only); `delivered_by_supplier` (yes/no flag, read-only); `income_account` (link to Account, mandatory); `expense_account` (link to Account); `item_tax_template` (link to Item Tax Template); `cost_center` (link to Cost Center, mandatory).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice_item.json L408–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L408-L423) `<module>`; [sales_invoice_item.json L428–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L428-L443) `<module>`; [sales_invoice_item.json L451–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L451-L458) `<module>`; [sales_invoice_item.json L465–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L465-L486) `<module>`; [sales_invoice_item.json L491–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L491-L511) `<module>`; [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`

---

<a id="e-acc-sinv-880"></a>

### E-ACC-SINV-880 · Sales Invoice Item · field definitions deferred_revenue_account to weight_uom

`data-model` · trigger `document definition` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item definition declares the following data fields in the group running from `deferred_revenue_account` to `weight_uom`. They are `deferred_revenue_account` (link to Account); `service_stop_date` (date); `enable_deferred_revenue` (yes/no flag); `service_start_date` (date); `service_end_date` (date); `weight_per_unit` (decimal number, read-only); `total_weight` (decimal number, read-only); `weight_uom` (link to UOM, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice_item.json L519–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L519-L539) `<module>`; [sales_invoice_item.json L544–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L544-L557) `<module>`; [sales_invoice_item.json L564–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L564-L577) `<module>`; [sales_invoice_item.json L582–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L582-L589) `<module>`; [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`

---

<a id="e-acc-sinv-881"></a>

### E-ACC-SINV-881 · Sales Invoice Item · field definitions warehouse to actual_qty

`data-model` · trigger `document definition` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item definition declares the following data fields in the group running from `warehouse` to `actual_qty`. They are `warehouse` (link to Warehouse); `target_warehouse` (link to Warehouse, hidden); `quality_inspection` (link to Quality Inspection); `batch_no` (link to Batch); `allow_zero_valuation_rate` (yes/no flag); `serial_no` (long text); `item_group` (link to Item Group, read-only, hidden); `brand` (text, hidden); `item_tax_rate` (short multi-line text, read-only, hidden); `actual_batch_qty` (decimal number, read-only); `actual_qty` (decimal number, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice_item.json L598–633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L598-L633) `<module>`; [sales_invoice_item.json L638–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L638-L706) `<module>`; [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`

---

<a id="e-acc-sinv-882"></a>

### E-ACC-SINV-882 · Sales Invoice Item · field definitions sales_order to asset

`data-model` · trigger `document definition` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item definition declares the following data fields in the group running from `sales_order` to `asset`. They are `sales_order` (link to Sales Order, read-only); `so_detail` (text, read-only, hidden); `delivery_note` (link to Delivery Note, read-only); `dn_detail` (text, read-only, hidden); `delivered_qty` (decimal number, read-only); `is_fixed_asset` (yes/no flag, read-only, hidden); `asset` (link to Asset).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice_item.json L713–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L713-L736) `<module>`; [sales_invoice_item.json L741–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L741-L789) `<module>`; [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`

---

<a id="e-acc-sinv-883"></a>

### E-ACC-SINV-883 · Sales Invoice Item · field definitions page_break to grant_commission

`data-model` · trigger `document definition` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item definition declares the following data fields in the group running from `page_break` to `grant_commission`. They are `page_break` (yes/no flag); `finance_book` (link to Finance Book); `asset_gross_value` (currency amount in company currency, read-only, hidden); `asset_value_after_depreciation` (currency amount in company currency, read-only, hidden); `project` (link to Project); `sales_invoice_item` (text, read-only); `incoming_rate` (currency amount in company currency, not negative); `stock_uom_rate` (currency amount in document currency, read-only); `discount_account` (link to Account); `grant_commission` (yes/no flag, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice_item.json L794–803](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L794-L803) `<module>`; [sales_invoice_item.json L826–907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L826-L907) `<module>`; [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`

---

<a id="e-acc-sinv-884"></a>

### E-ACC-SINV-884 · Sales Invoice Item · field definitions purchase_order to mapped_additional_discount_amount

`data-model` · trigger `document definition` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item definition declares the following data fields in the group running from `purchase_order` to `mapped_additional_discount_amount`. They are `purchase_order` (link to Purchase Order, read-only); `purchase_order_item` (text, read-only); `has_item_scanned` (yes/no flag, read-only); `serial_and_batch_bundle` (link to Serial and Batch Bundle); `pick_serial_and_batch` (button); `use_serial_batch_fields` (yes/no flag); `distributed_discount_amount` (currency amount in document currency, read-only); `mapped_additional_discount_amount` (currency amount in document currency, read-only, precision 9).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice_item.json L915–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L915-L923) `<module>`; [sales_invoice_item.json L928–965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L928-L965) `<module>`; [sales_invoice_item.json L975–993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L975-L993) `<module>`; [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`

---

<a id="e-acc-sinv-885"></a>

### E-ACC-SINV-885 · Sales Invoice Item · field definitions company_total_stock to pick_list_item

`data-model` · trigger `document definition` · applies to Sales Invoice Item · confidence high

The Sales Invoice Item definition declares the following data fields in the group running from `company_total_stock` to `pick_list_item`. They are `company_total_stock` (decimal number, read-only); `pos_invoice_item` (text, read-only); `pos_invoice` (link to POS Invoice); `scio_detail` (text, read-only, hidden); `tax_withholding_category` (link to Tax Withholding Category); `apply_tds` (yes/no flag, read-only); `against_pick_list` (link to Pick List, read-only, hidden); `pick_list_item` (text, read-only, hidden).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice_item.json L1003–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L1003-L1020) `<module>`; [sales_invoice_item.json L1025–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L1025-L1074) `<module>`; [sales_invoice_item.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L14-L15) `<module>`

---

<a id="e-acc-sinv-886"></a>

### E-ACC-SINV-886 · Sales Invoice Payment · field definitions mode_of_payment to reference_no

`data-model` · trigger `document definition` · applies to Sales Invoice Payment · confidence high

The Sales Invoice Payment definition declares the following data fields in the group running from `mode_of_payment` to `reference_no`. They are `mode_of_payment` (link to Mode of Payment, mandatory); `amount` (currency amount in document currency, mandatory); `account` (link to Account, read-only); `type` (read-only value); `base_amount` (currency amount in company currency, read-only); `clearance_date` (date, read-only); `default` (yes/no flag, read-only, hidden); `reference_no` (text).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice_payment.json L19–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_payment/sales_invoice_payment.json#L19-L36) `<module>`; [sales_invoice_payment.json L41–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_payment/sales_invoice_payment.json#L41-L84) `<module>`; [sales_invoice_payment.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_payment/sales_invoice_payment.py#L8-L9) `<module>`

---

<a id="e-acc-sinv-887"></a>

### E-ACC-SINV-887 · Sales Invoice Reference · field definitions sales_invoice to grand_total

`data-model` · trigger `document definition` · applies to Sales Invoice Reference · confidence high

The Sales Invoice Reference definition declares the following data fields in the group running from `sales_invoice` to `grand_total`. They are `sales_invoice` (link to Sales Invoice, mandatory); `posting_date` (date, mandatory); `customer` (link to Customer, mandatory, read-only); `is_return` (yes/no flag, read-only); `return_against` (link to Sales Invoice, read-only); `grand_total` (currency amount, mandatory).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice_reference.json L18–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_reference/sales_invoice_reference.json#L18-L32) `<module>`; [sales_invoice_reference.json L37–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_reference/sales_invoice_reference.json#L37-L69) `<module>`; [sales_invoice_reference.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_reference/sales_invoice_reference.py#L8-L9) `<module>`

---

<a id="e-acc-sinv-888"></a>

### E-ACC-SINV-888 · Sales Invoice Timesheet · field definitions time_sheet to project_name

`data-model` · trigger `document definition` · applies to Sales Invoice Timesheet · confidence high

The Sales Invoice Timesheet definition declares the following data fields in the group running from `time_sheet` to `project_name`. They are `time_sheet` (link to Timesheet, read-only); `billing_hours` (decimal number, read-only); `billing_amount` (currency amount in document currency, read-only); `timesheet_detail` (text, read-only, hidden); `activity_type` (link to Activity Type, read-only); `description` (short multi-line text, read-only); `from_time` (date and time); `to_time` (date and time); `project_name` (text, read-only).

**Porting notes**

- Defaults, fetched values, visibility conditions and submission or copy behaviour are recorded in the other structure rules of this document type.

**Evidence** [sales_invoice_timesheet.json L25–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_timesheet/sales_invoice_timesheet.json#L25-L81) `<module>`; [sales_invoice_timesheet.json L105–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_timesheet/sales_invoice_timesheet.json#L105-L110) `<module>`; [sales_invoice_timesheet.py L8–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_timesheet/sales_invoice_timesheet.py#L8-L9) `<module>`

---

<a id="e-acc-sinv-889"></a>

### E-ACC-SINV-889 · Receipt form: turning the point of sale flag on

`defaulting` · trigger `client` · applies to POS Invoice · confidence high

When `is_pos` is set on the POS Invoice form, automatic advance allocation is switched off. Without a company the flag is cleared again and the user is asked for a company. Otherwise the server fills the missing values; the returned print format, campaign, print-before-payment permission and default payment choice are kept on the form, the stock flag handler runs, taxes and totals are recalculated, the selected tax template is applied again, and remaining defaults and currency labels are set.

**Refused when**

- The point of sale flag is refused without a company; the user is asked to specify one.

**Evidence** [pos_invoice.js L111–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L111-L143) `<module>`

---

<a id="e-acc-sinv-890"></a>

### E-ACC-SINV-890 · Receipt form: choosing a customer

`defaulting` · trigger `client` · applies to POS Invoice · confidence high

Choosing a customer on the POS Invoice form requests the party details for the posting date, debtor account, selling price list, POS profile and company address, and then applies pricing rules. Nothing happens when the customer is empty or while party details are already being updated.

**Evidence** [pos_invoice.js L145–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L145-L165) `<module>`

---

<a id="e-acc-sinv-891"></a>

### E-ACC-SINV-891 · Debit note relabels the source invoice field

`integration` · trigger `client` · applies to Sales Invoice · confidence high

When a Sales Invoice is marked `is_debit_note`, the form shows the `return_against` field under the label Adjustment Against.

**Evidence** [sales_invoice.js L1172–1176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L1172-L1176) `<module>`

---

<a id="e-acc-sinv-892"></a>

### E-ACC-SINV-892 · Checkout cart keyboard shortcuts

`integration` · trigger `client` · applies to Point of Sale · confidence medium

In the cart, Control or Command with Enter presses Checkout while the edit-cart button is not shown, with E presses Edit Cart, and with D opens the order discount. The named keypad keys have shortcuts built from their first letter, with Control and Backspace for Delete, Shift added for Remove and Control with `>` for the decimal point; they act only when the cart and keypad are visible and a cart line is selected. Escape sets an open order discount to 0. The visibility test behind the edit shortcut checks an element type and not visibility, so it presses the edit button whenever the cart is shown.

**Edge cases**

- Control with D is bound both to the keypad Discount key and to the order discount.

**Evidence** [pos_item_cart.js L226–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L226-L291) `<module>`

---

<a id="e-acc-sinv-893"></a>

### E-ACC-SINV-893 · Item search and item panel shortcuts

`integration` · trigger `client` · applies to Point of Sale · confidence high

While the item selector is visible, Control with I focuses the search box and Control with G focuses the item group filter. While the item details panel is visible, Escape closes it.

**Evidence** [pos_item_selector.js L398–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_selector.js#L398-L417) `<module>`; [pos_item_details.js L439–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L439-L447) `<module>`

---

<a id="e-acc-sinv-894"></a>

### E-ACC-SINV-894 · Order summary shortcuts

`integration` · trigger `client` · applies to Point of Sale · confidence high

On the order summary, Control with P prints the receipt, Control with Enter starts a new order and Control with E edits the order, each only when the matching button is visible.

**Evidence** [pos_past_order_summary.js L266–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L266-L293) `<module>`

---

<a id="e-acc-sinv-895"></a>

### E-ACC-SINV-895 · Point of sale page menu and recent order toggle

`integration` · trigger `client` · applies to Point of Sale · confidence high

The page offers a menu item that opens the current invoice in its normal form and one that closes the point of sale, a primary New Invoice button and a secondary button that shows or hides recent orders. Showing recent orders for an unsubmitted invoice hides the selling panels and shows the order summary; for a submitted invoice the summary of that invoice is shown again when the list is hidden. The open-form item has the shortcut Ctrl+F and the close item Shift+Ctrl+C.

**Evidence** [pos_controller.js L265–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L265-L286) `<module>`; [pos_controller.js L561–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L561-L573) `<module>`

---

<a id="e-acc-sinv-896"></a>

### E-ACC-SINV-896 · Item details panel content

`integration` · trigger `client` · applies to Point of Sale · confidence high

The item panel shows the item name, a description cut to 139 characters plus an ellipsis when it is longer than 140 and has none, the list rate, and the image unless images are hidden. For a discounted line it shows the list rate and discount percentage with the net rate as price. It offers the fields `qty`, `uom`, `rate`, `conversion_factor`, `discount_percentage`, `warehouse`, `actual_qty` and `price_list_rate`, plus serial and batch fields when the item tracks them or the line already holds a value.

**Evidence** [pos_item_details.js L129–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L129-L180) `<module>`; [pos_item_details.js L234–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L234-L248) `<module>`

---

<a id="e-acc-sinv-897"></a>

### E-ACC-SINV-897 · Editing the rate in the item panel

`integration` · trigger `client` · applies to Point of Sale · confidence high

A rate typed in the item panel is sent to the cart when it has a value, including 0, and the shown price and discount are then redrawn from the updated line. The rate field is read-only unless the profile allows rate changes, and the discount percentage field is read-only unless it allows discount changes.

**Evidence** [pos_item_details.js L270–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L270-L290) `<module>`

---

<a id="e-acc-sinv-898"></a>

### E-ACC-SINV-898 · Order summary header

`integration` · trigger `client` · applies to Point of Sale · confidence high

The order summary header shows the customer name and e-mail, the invoice owner as seller, the paid amount, the invoice name and a status pill. The customer code is added unless customers are named by their customer name. The pill is green for Paid and Consolidated, yellow for Partly Paid and Overdue, red for Draft and Unpaid and grey for Credit Note Issued and Return.

**Evidence** [pos_past_order_summary.js L72–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L72-L99) `<module>`; [pos_past_order_summary.js L410–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_past_order_summary.js#L410-L419) `<module>`

---

<a id="e-acc-sinv-899"></a>

### E-ACC-SINV-899 · Documents connected to a sales invoice

`report` · trigger `form dashboard` · applies to Sales Invoice · confidence high

The connections panel of a Sales Invoice links payment entries, payment requests, journal entries, invoice discounting and dunning documents; timesheets, delivery notes and sales orders; returns; auto repeat records; and internal purchase invoices. Returns are found through `return_against`, delivery notes through `against_sales_invoice`, payment and journal documents through `reference_name`, auto repeat through `reference_document` and purchase invoices through `inter_company_invoice_reference`. Sales orders, timesheets and delivery notes are also reached through the invoice rows.

**Evidence** [sales_invoice_dashboard.py L4–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice_dashboard.py#L4-L39) `get_data`

---

<a id="e-acc-sinv-900"></a>

### E-ACC-SINV-900 · Sales Invoice · list, search and tracking settings

`data-model` · trigger `document definition` · applies to Sales Invoice · confidence high

Sales Invoice allows data import and quick entry, records who has seen a document, and uses `customer_name` as its title and `customer` as its timeline link. Search also covers `posting_date`, `due_date`, `customer`, `base_grand_total` and `outstanding_amount`. Lists sort by `creation`, newest first. The definition also declares a connection to POS Invoice through `consolidated_invoice`.

**Evidence** [sales_invoice.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L3-L3) `<module>`; [sales_invoice.json L2364–2426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2364-L2426) `<module>`; [sales_invoice.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L102-L103) `<module>`; [sales_invoice.json L2364–2370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2364-L2370) `<module>`

---

<a id="e-acc-sinv-901"></a>

### E-ACC-SINV-901 · POS Invoice · list, search and import settings

`data-model` · trigger `document definition` · applies to POS Invoice · confidence high

POS Invoice allows data import and uses `customer_name` as its title and `customer` as its timeline link. Search also covers `posting_date`, `due_date`, `customer`, `base_grand_total` and `outstanding_amount`. Lists sort by `creation`, newest first. The definition also allows automatic repetition of the document.

**Evidence** [pos_invoice.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L4-L4) `<module>`; [pos_invoice.json L1696–1702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1696-L1702) `<module>`; [pos_invoice.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L36-L37) `<module>`; [pos_invoice.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L3-L5) `<module>`

---

<a id="e-acc-sinv-902"></a>

### E-ACC-SINV-902 · POS Profile · connected documents and list order

`data-model` · trigger `document definition` · applies to POS Profile · confidence high

The connections of a POS Profile list the Sales Invoice and POS Invoice documents and the POS Opening Entry and POS Closing Entry documents that name it in `pos_profile`. Lists sort by `creation`, newest first.

**Evidence** [pos_profile.json L553–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L553-L607) `<module>`; [pos_profile.py L17–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L17-L18) `<module>`

---

<a id="e-acc-sinv-903"></a>

### E-ACC-SINV-903 · POS Closing Entry · connected documents and list order

`data-model` · trigger `document definition` · applies to POS Closing Entry · confidence high

The connections of a POS Closing Entry list the POS Invoice Merge Log documents that refer to it through `pos_closing_entry`. Lists sort by `creation`, newest first.

**Evidence** [pos_closing_entry.json L260–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.json#L260-L317) `<module>`; [pos_closing_entry.py L20–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L20-L21) `<module>`

---

<a id="e-acc-sinv-904"></a>

### E-ACC-SINV-904 · Assign the amount due to the default tender

`defaulting` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

While the balance is calculated on a POS invoice whose default payment preference is on, and unless the caller suppresses it, walk the payment rows. The amount to assign is the amount due, less the loyalty amount when redemption is on (divided by the exchange rate when the debtor account is in the invoice currency). The first default row met while that amount is positive receives it in invoice currency with the converted base amount. Every row not receiving it, when reached, is set to zero if the invoice already has a paid amount.

**Conditions**

- The invoice is a POS invoice, the preference is on and the amount reaching this stage is a draft nonreturn balance.

**Settings**

- POS Profile `set_grand_total_to_default_mop` supplies the preference.

**Evidence** [taxes_and_totals.js L1219–1231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1219-L1231) `<module>`; [taxes_and_totals.js L1312–1348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1312-L1348) `<module>`; [sales_invoice.js L639–639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L639-L639) `<module>`; [pos_invoice.js L133–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L133-L133) `<module>`; [pos_profile.json L438–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.json#L438-L442) `<module>`

---

<a id="e-acc-sinv-905"></a>

### E-ACC-SINV-905 · Hide item images in the cart

`data-model` · trigger `client` · applies to POS Profile, POS Invoice, Sales Invoice · confidence high

A cart row shows the item image only when the profile does not hide images and the row has one; otherwise it shows the abbreviation of the item name. An image that fails to load is replaced by the same abbreviation.

**Settings**

- POS Profile `hide_images` suppresses cart images.

**Evidence** [pos_item_cart.js L691–711](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L691-L711) `<module>`

---

<a id="e-acc-sinv-906"></a>

### E-ACC-SINV-906 · Selecting a panel field arms the keypad

`automation` · trigger `client` · applies to POS Invoice, Sales Invoice · confidence high

Clicking an input in the item panel reports its field name once per input element. For the quantity, discount percentage or rate field this clicks the matching keypad key, so that following keypad input edits that field; other fields leave the keypad alone.

**Evidence** [pos_item_details.js L449–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L449-L458) `<module>`; [pos_item_cart.js L889–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L889-L893) `<module>`

---

<a id="e-acc-sinv-907"></a>

### E-ACC-SINV-907 · Validation re-applies POS profile defaults

`defaulting` · trigger `validate (inherited validation, before the POS Invoice checks)` · applies to POS Invoice · confidence high

When a POS Invoice is validated for any action other than an update after submission, the inherited validation calls `set_missing_values` with the validation flag set. For a POS Invoice this applies the POS profile again in validation mode: the profile is loaded, the company is taken from it, and the change account and warehouse of the profile replace those on the invoice when the profile has them. Values copied only outside validation are left as they are.

**Conditions**

- The document carries a pending action that is not `update_after_submit`.

**Settings**

- POS Profile fields `account_for_change_amount` and `warehouse` override the invoice values when filled.

**Refused when**

- Validation is refused when the invoice has no POS profile and no profile can be found for the company.

**Edge cases**

- A change account or warehouse chosen by hand is replaced by the profile value on every save.

**Porting notes**

- The later POS Invoice checks therefore run on the re-applied values.

**Evidence** [accounts_controller.py L317–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L317-L318) `AccountsController.validate`; [pos_invoice.py L789–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L789-L791) `POSInvoice.set_missing_values`; [pos_invoice.py L700–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L700-L724) `POSInvoice.set_pos_fields`

---

<a id="e-acc-sinv-908"></a>

### E-ACC-SINV-908 · Child tables not carried into the consolidated invoice

`data-model` · trigger `on_submit` · applies to POS Invoice Merge Log, Sales Invoice · confidence high

The consolidated invoice receives from the POS invoices only the header fields and four collections that the merge builds itself: items, payments, taxes and item-wise tax details. The header mapping skips every table field, so no other child table of a POS invoice is copied; anything else in such tables must come from the normal processing of the new Sales Invoice. Item rows are mapped one by one and never combined.

**Conditions**

- Applies to the consolidated sale and to every consolidated credit note.

**Edge cases**

- Child rows of the POS invoices other than the four collections are absent from the consolidated document unless the Sales Invoice rebuilds them.

**Evidence** [mapper.py L192–204](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L192-L204) `map_fields`; [pos_invoice_merge_log.py L245–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L245-L245) `POSInvoiceMergeLog.merge_pos_invoice_into`; [pos_invoice_merge_log.py L329–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L329-L331) `POSInvoiceMergeLog.merge_pos_invoice_into`; [pos_invoice_merge_log.py L399–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L399-L401) `POSInvoiceMergeLog.merge_pos_invoice_into`

---

<a id="e-acc-sinv-909"></a>

### E-ACC-SINV-909 · Detach bundles from cancelled stock ledger rows

`state` · trigger `on_cancel` · applies to POS Invoice Merge Log · confidence medium

As the last step of cancelling a merge log, the system collects the serial and batch bundles named on submitted POS Invoice Item rows of the referenced receipts, and empties the bundle reference of stock ledger entries that carry one of these bundles and are cancelled. When there is no bundle, nothing is updated.

**Conditions**

- Only POS Invoice Item rows with a bundle set are collected; packed item rows are not queried.

**Edge cases**

- Because of operator precedence in the query expression, the condition is built as the conjunction of bundle membership and the cancellation column, compared with 1; with a 0 or 1 column this selects the cancelled rows among the listed bundles on MariaDB.

**Porting notes**

- The update is a direct table update, bypassing document hooks.

**Open questions**

- Whether the expression is accepted by other database engines, where a boolean cannot be combined with an integer column, is not established from this code.

**Evidence** [pos_invoice_merge_log.py L168–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L168-L169) `POSInvoiceMergeLog.on_cancel`; [pos_invoice_merge_log.py L431–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L431-L443) `POSInvoiceMergeLog.delink_serial_and_batch_bundle`; [pos_invoice_merge_log.py L445–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L445-L461) `POSInvoiceMergeLog.get_serial_and_batch_bundles`

---

<a id="e-acc-sinv-910"></a>

### E-ACC-SINV-910 · Queued reversal is stored as Cancelled

`state` · trigger `on_cancel` · applies to POS Closing Entry · confidence high

Although queued reversal asks for status Queued on the closing entry, the status updater derives the status from the status table in reverse order, where the test for a cancelled document (document status 2) is evaluated before the Queued test. A closing entry being cancelled therefore stores Cancelled, not Queued, while the background job is still pending. A later failure of the job overwrites the status with Failed.

**Conditions**

- The closing entry has 10 or more POS invoice rows and is in document status 2.

**Edge cases**

- If the background worker is killed before it finishes, the entry keeps the status Cancelled; the stuck-in-queue test looks only for Queued, so no retry is offered and the merge logs stay submitted.

**Porting notes**

- A re-implementation should decide deliberately whether to show a pending state here.

**Evidence** [pos_invoice_merge_log.py L588–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L588-L591) `unconsolidate_pos_invoices`; [status_updater.py L173–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L173-L178) `<module>`; [status_updater.py L260–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L277) `StatusUpdater.get_status`; [pos_closing_entry.py L274–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L274-L285) `POSClosingEntry.can_retry`; [pos_invoice_merge_log.py L720–720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L720-L720) `set_closing_entry_status_after_failure`

---

<a id="e-acc-sinv-911"></a>

### E-ACC-SINV-911 · Fill the debtor account, currency and due date on a sales invoice

`defaulting` · trigger `validate, api:erpnext.accounts.doctype.sales_invoice.sales_invoice.SalesInvoice.set_missing_values, client, called-by:document mapping` · applies to Sales Invoice · confidence high

Missing values are filled in this order: point of sale defaults from the profile ([E-ACC-SINV-223](/kb/rules/e-acc-sinv-2/#e-acc-sinv-223) to [E-ACC-SINV-226](/kb/rules/e-acc-sinv-2/#e-acc-sinv-226)), then an empty debtor account (`debit_to`) from the customer and company, together with `party_account_currency` read from that account, then an empty due date when a customer is present ([E-ACC-SINV-663](/kb/rules/e-acc-sinv-6/#e-acc-sinv-663)), then the inherited selling defaults for customer details, price list and item details and company contact. A debtor account that is already set is kept and the currency is not re-read here. Saving and submitting run this pass in validation mode as part of the inherited validation; it is skipped there for an update after submission.

**Conditions**

- The currency is read only when `debit_to` was empty.
- From validation the pass runs only when an action is set and it is not `update_after_submit`, with `for_validate` true.

**Porting notes**

- The same method is exposed to the form, so it must be safe to call on an unsaved draft.

**Evidence** [sales_invoice.py L927–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L927-L944) `SalesInvoice.set_missing_values`; [accounts_controller.py L317–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L317-L318) `AccountsController.validate`; [selling_controller.py L161–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L161-L167) `SellingController.set_missing_values`

---

<a id="e-acc-sinv-912"></a>

### E-ACC-SINV-912 · Require a usable exchange rate

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

During validation the company must have a default currency and the invoice must have a non-zero `conversion_rate`. When the invoice currency equals the company currency the rate must be exactly 1.00. When the currencies differ and the rate is 1.00, the invoice is accepted but the user is warned.

**Conditions**

- The comparison with 1.00 uses the numeric value of the rate.

**Refused when**

- The company has no default currency.
- The conversion rate is zero or missing.
- The document is in company currency and the rate is not 1.00.

**Evidence** [sales_invoice.py L375–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L375-L375) `SalesInvoice.validate`; [accounts_controller.py L3569–3583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3569-L3583) `AccountsController.check_conversion_rate`

---

<a id="e-acc-sinv-913"></a>

### E-ACC-SINV-913 · Reload payment modes from the POS Profile

`defaulting` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.SalesInvoice.reset_mode_of_payments, client` · applies to Sales Invoice · confidence high

When the invoice has a `pos_profile`, the payment table is rebuilt from the payment modes of that profile (cached copy), as described in [E-ACC-SINV-359](/kb/rules/e-acc-sinv-3/#e-acc-sinv-359), and `paid_amount` is set to 0. Without a profile nothing changes. The method only changes the document in memory and does not itself save it.

**Conditions**

- `pos_profile` is set.

**Settings**

- POS Profile payment table supplies the modes.

**Porting notes**

- `base_paid_amount` is not reset by this method.

**Evidence** [sales_invoice.py L966–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L966-L971) `SalesInvoice.reset_mode_of_payments`

---

<a id="e-acc-sinv-914"></a>

### E-ACC-SINV-914 · Set each payment account from its mode of payment

`defaulting` · trigger `before_save, api:erpnext.accounts.doctype.sales_invoice.sales_invoice.SalesInvoice.set_account_for_mode_of_payment, client` · applies to Sales Invoice · confidence high

Every payment row has its `account` overwritten with the default account that its mode of payment holds for the invoice company, replacing whatever was entered. If a mode has no default account for the company, processing stops with an error at that row.

**Conditions**

- Applies to every payment row, on every save and on request from the form.

**Settings**

- Mode of Payment Account `default_account` per company.

**Refused when**

- A mode of payment has no default cash or bank account for the invoice company.

**Edge cases**

- An invoice with no payment rows is left unchanged.

**Evidence** [sales_invoice.py L1066–1071](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1066-L1071) `SalesInvoice.set_account_for_mode_of_payment`; [sales_invoice.py L3065–3076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3065-L3076) `get_mode_of_payment_account`; [sales_invoice.py L552–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L552-L554) `SalesInvoice.before_save`

---

<a id="e-acc-sinv-915"></a>

### E-ACC-SINV-915 · Flag subcontracted sales and turn off stock update

`validation` · trigger `validate; api:erpnext.accounts.doctype.sales_invoice.sales_invoice.SalesInvoice.is_subcontracted` · applies to Sales Invoice · confidence high

When the invoice is not yet flagged `has_subcontracted` and its items name sales orders, it sets the flag from whether any of those Sales Orders has `is_subcontracted` set. Whenever the flag is true, `update_stock` is forced to 0, so the invoice moves no stock. The method returns the flag. A flag that is already true is not rechecked and is never cleared by this step.

**Conditions**

- Only item rows with a `sales_order` are considered.

**Evidence** [sales_invoice.py L2885–2893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2885-L2893) `SalesInvoice.is_subcontracted`; [sales_invoice.py L357–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L357-L357) `SalesInvoice.validate`

---

<a id="e-acc-sinv-916"></a>

### E-ACC-SINV-916 · Payments of a POS sale may not be negative

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

On a POS invoice (`is_pos`) that is not a return, every row in the payment table must have an amount of zero or more. The first negative row stops validation.

**Conditions**

- `is_pos` is set and `is_return` is not.

**Refused when**

- A payment row with a negative amount is refused, naming the row number.

**Evidence** [sales_invoice.py L2662–2665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2662-L2665) `SalesInvoice.verify_payment_amount_is_positive`; [sales_invoice.py L438–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L438-L439) `SalesInvoice.validate`

---

<a id="e-acc-sinv-917"></a>

### E-ACC-SINV-917 · Payments of a POS return may not be positive

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

On a POS return (`is_pos` and `is_return`), every row in the payment table must have an amount of zero or less. The first positive row stops validation.

**Conditions**

- `is_pos` and `is_return` are both set.

**Refused when**

- A payment row with a positive amount is refused, naming the row number.

**Evidence** [sales_invoice.py L2667–2670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2667-L2670) `SalesInvoice.verify_payment_amount_is_negative`; [sales_invoice.py L442–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L442-L443) `SalesInvoice.validate`

---

<a id="e-acc-sinv-918"></a>

### E-ACC-SINV-918 · Portal invoice list presentation

`report` · trigger `website portal list of Sales Invoice` · applies to Sales Invoice · confidence high

The portal invoice list starts from the common transaction list context (number format, default currency, symbols of enabled currencies, transaction row layout and the shared record lookup) and adds a sidebar, a search box, no breadcrumbs, the title Invoices and the generic list template. Which invoices a visitor sees is decided by the shared lookup, not by this function.

**Evidence** [sales_invoice.py L3030–3043](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3030-L3043) `get_list_context`; [website_list_for_contact.py L35–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L35-L49) `get_list_context`

---

<a id="e-acc-sinv-919"></a>

### E-ACC-SINV-919 · Create a maintenance schedule from a submitted invoice

`automation` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.make_maintenance_schedule` · applies to Sales Invoice, Maintenance Schedule · confidence high

A user can create an unsaved Maintenance Schedule from a submitted Sales Invoice. The header is mapped to the schedule and every invoice item row to a Maintenance Schedule Item using the framework field mapping; nothing is saved by this step. The form offers the action only on submitted invoices to users who may create a Maintenance Schedule.

**Conditions**

- The source invoice must be submitted (`docstatus` 1).

**Refused when**

- A source invoice that is not submitted is refused by the mapping.

**Porting notes**

- The framework mapper also checks create permission on the target and read permission on the source.

**Evidence** [sales_invoice.py L3080–3093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3080-L3093) `make_maintenance_schedule`; [sales_invoice.js L171–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L171-L177) `<module>`; [mapper.py L58–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L58-L102) `get_mapped_doc`

---

<a id="e-acc-sinv-920"></a>

### E-ACC-SINV-920 · Cached discount accounting switch on the invoice

`defaulting` · trigger `SalesInvoice.enable_discount_accounting (no reader found in this repository)` · applies to Sales Invoice · confidence high

The invoice exposes a property that reads Selling Settings `enable_discount_accounting` once, converts it to an integer, caches it on the document object and returns the cached value afterwards. The ledger steps read the setting themselves (see [E-ACC-SINV-281](/kb/rules/e-acc-sinv-3/#e-acc-sinv-281) and [E-ACC-SINV-297](/kb/rules/e-acc-sinv-3/#e-acc-sinv-297)), and no other use of the property was found.

**Settings**

- Selling Settings `enable_discount_accounting`.

**Evidence** [sales_invoice.py L2333–2340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2333-L2340) `SalesInvoice.enable_discount_accounting`

---

<a id="e-acc-sinv-921"></a>

### E-ACC-SINV-921 · Sales return proposed from an invoice

`integration` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.make_sales_return; form button` · applies to Sales Invoice · confidence high

The method builds a return draft by passing the source invoice and the type Sales Invoice to the common return builder, whose rules are in [E-ACC-SINV-331](/kb/rules/e-acc-sinv-3/#e-acc-sinv-331) and the related return rules. The form offers the action on a submitted non-return invoice to users who may create a Sales Invoice, when the outstanding amount is zero or more, or its absolute value is below the grand total.

**Evidence** [sales_invoice.py L3149–3152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3149-L3152) `make_sales_return`; [sales_invoice.js L109–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L109-L119) `<module>`

---

<a id="e-acc-sinv-922"></a>

### E-ACC-SINV-922 · Intercompany purchase invoice action

`integration` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.make_inter_company_purchase_invoice; form button` · applies to Sales Invoice, Purchase Invoice · confidence high

The method creates the intercompany Purchase Invoice draft by running the shared mapping with Sales Invoice as the source type (see [E-ACC-SINV-338](/kb/rules/e-acc-sinv-3/#e-acc-sinv-338) to [E-ACC-SINV-345](/kb/rules/e-acc-sinv-3/#e-acc-sinv-345)). It adds no checks of its own.

**Evidence** [sales_invoice.py L3244–3245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3244-L3245) `make_inter_company_purchase_invoice`; [sales_invoice.js L514–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L514-L519) `<module>`

---

<a id="e-acc-sinv-923"></a>

### E-ACC-SINV-923 · Offering loyalty programs when a customer is chosen

`defaulting` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.get_loyalty_programs; client on customer selection` · applies to Sales Invoice, Customer · confidence high

The caller needs read access to the customer. A customer already enrolled gets only that program. Otherwise the list holds programs with automatic opt-in, started on or before today and not ended (no end date counts as open), whose customer group and territory, when set, include the customer's group and territory or a descendant. On the invoice form an empty list does nothing, a single program is saved on the customer at once, and several open a selection dialog.

**Refused when**

- A caller without read access to the customer is refused.

**Evidence** [sales_invoice.py L3703–3712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3703-L3712) `get_loyalty_programs`; [customer.py L676–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L676-L705) `get_loyalty_programs`; [sales_invoice.js L488–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L488-L510) `<module>`

---

<a id="e-acc-sinv-924"></a>

### E-ACC-SINV-924 · Saving the chosen loyalty program on the customer

`state` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.set_loyalty_program` · applies to Customer · confidence high

A POST request stores the supplied `loyalty_program` on the customer and saves the customer when the user has write access to it. Without write access nothing is changed and no error is raised. The program is not checked against the list of applicable programs here.

**Evidence** [sales_invoice.py L3715–3720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3715-L3720) `set_loyalty_program`

---

<a id="e-acc-sinv-925"></a>

### E-ACC-SINV-925 · Invoice discounting draft from an invoice

`integration` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.create_invoice_discounting; form button` · applies to Sales Invoice, Invoice Discounting · confidence high

The user needs access to the invoice and create rights on Invoice Discounting. An unsaved Invoice Discounting is returned for the invoice company with one row holding the invoice, its customer, posting date and current `outstanding_amount`. The server does not check submission or a positive balance, while the form offers the action only for a positive outstanding amount.

**Refused when**

- A user without access to the invoice is refused.
- A user without create rights on Invoice Discounting is refused.

**Evidence** [sales_invoice.py L3723–3741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3723-L3741) `create_invoice_discounting`; [sales_invoice.js L154–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L154-L160) `<module>`

---

<a id="e-acc-sinv-926"></a>

### E-ACC-SINV-926 · Reuse of stored asset values on ledger rebuild

`calculation` · trigger `called-by:SalesInvoice.get_gl_entries_for_fixed_asset` · applies to Sales Invoice · confidence high

For an asset row the values stored at submission are used only when the stored `asset_gross_value` is nonzero; they are returned as the value after depreciation (`asset_value_after_depreciation`) and the gross value. When the gross value is zero or empty nothing is returned and the ledger builder reads the current values of the asset. The stored pair keeps a repost from picking up later changes of the asset (see [E-ACC-SINV-272](/kb/rules/e-acc-sinv-3/#e-acc-sinv-272)).

**Evidence** [sales_invoice.py L3954–3962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3954-L3962) `get_stored_asset_disposal_values`; [sales_invoice.py L2306–2306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2306-L2306) `SalesInvoice.get_gl_entries_for_fixed_asset`; [depreciation.py L740–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L740-L741) `get_asset_details`

---

<a id="e-acc-sinv-927"></a>

### E-ACC-SINV-927 · Item cost center must belong to the invoice company

`validation` · trigger `validate` · applies to Sales Invoice, POS Invoice · confidence high

During validation every item row's cost center is looked up and its company compared with the document company. A different company refuses the document and names the row, the cost center and the company.

**Refused when**

- A row whose cost center belongs to another company is refused.

**Open questions**

- The check also runs for a row without a cost center; whether that lookup yields an empty company (and therefore a refusal) depends on the framework.

**Evidence** [sales_invoice_item.py L113–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L113-L120) `SalesInvoiceItem.validate_cost_center`; [sales_invoice.py L543–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L543-L545) `SalesInvoice.validate_item_cost_centers`

---

<a id="e-acc-sinv-928"></a>

### E-ACC-SINV-928 · Income account and cost center of fixed asset rows

`defaulting` · trigger `validate` · applies to Sales Invoice · confidence high

For a row flagged `is_fixed_asset` the income account is overwritten with the company disposal account, and an empty cost center is filled with the company depreciation cost center. Other rows are left unchanged. Both company settings are required whenever such a row exists (see [E-ACC-SINV-266](/kb/rules/e-acc-sinv-3/#e-acc-sinv-266)).

**Refused when**

- The company has no disposal gain or loss account or no depreciation cost center.

**Evidence** [sales_invoice_item.py L131–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.py#L131-L140) `SalesInvoiceItem.set_income_account_for_fixed_asset`; [depreciation.py L869–879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L869-L879) `_get_disposal_account_and_cost_center`

---

<a id="e-acc-sinv-929"></a>

### E-ACC-SINV-929 · Item group picker on the point of sale

`permission` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.item_group_query` · applies to POS Profile, Item Group · confidence high

The item group field of the point of sale queries groups through this method with the current POS Profile. After the profile access check it returns distinct group names containing the typed text, limited to the profile's eligible groups when there are any, filtered by the user's own permissions and paged by the requested offset and length without explicit ordering. Clearing the field in the page returns to the initial parent group.

**Refused when**

- A user without the required POS Profile permission is refused.

**Evidence** [point_of_sale.py L347–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L347-L367) `item_group_query`; [pos_item_selector.js L247–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_selector.js#L247-L259) `<module>`

---

<a id="e-acc-sinv-930"></a>

### E-ACC-SINV-930 · Resuming or starting a cashier session

`state` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.check_opening_entry; point of sale page load` · applies to POS Opening Entry · confidence high

On load the page asks for the user's submitted POS Opening Entry records that have no closing entry, newest start first, and resumes the first one. When there is none, it checks that the user may create the document type named in POS Settings `invoice_type` and, only then, opens the opening dialog; otherwise it shows a permission message. Asking for another user's openings requires permission on POS Opening Entry.

**Refused when**

- A request for another user without POS Opening Entry permission is refused.

**Evidence** [point_of_sale.py L371–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L371-L383) `check_opening_entry`; [pos_controller.js L9–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L9-L40) `<module>`

---

<a id="e-acc-sinv-931"></a>

### E-ACC-SINV-931 · Opening a cashier session from the dialog

`automation` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.create_opening_voucher` · applies to POS Opening Entry · confidence high

The dialog asks for company (user default), POS Profile and opening balances, pre-filled with each distinct payment mode of the profile at amount 0, and drops rows without a mode. The server checks access to the profile, then creates and submits a POS Opening Entry for the session user with the current start time, today's posting date, the profile, company and balances, and returns it. The page then continues with that session.

**Refused when**

- A user without access to the POS Profile is refused.
- The dialog refuses an empty balance table.

**Evidence** [point_of_sale.py L387–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L387-L407) `create_opening_voucher`; [pos_controller.js L61–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L61-L125) `<module>`

---

<a id="e-acc-sinv-932"></a>

### E-ACC-SINV-932 · Point of sale profile data with expanded customer groups

`integration` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.get_pos_profile_data; point of sale page load; POS Invoice form` · applies to POS Profile, Customer Group · confidence high

After the POS Profile access check the method returns the whole profile as a mapping. Its `customer_groups` list is replaced by every group under each listed Customer Group, the group itself included, ordered by tree position. The page and the POS Invoice form keep only the group names, and the form also takes the company from the profile.

**Conditions**

- The caller passes the POS Profile access check.

**Refused when**

- A user without the required permission on the POS Profile is refused.

**Edge cases**

- Overlapping listed groups yield repeated entries, and a profile without customer groups yields an empty list.

**Evidence** [point_of_sale.py L560–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L560-L572) `get_pos_profile_data`; [pos_profile.py L290–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L290-L295) `get_child_nodes`; [pos_controller.js L157–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L157-L166) `<module>`; [pos_invoice.js L173–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L173-L186) `<module>`

---

<a id="e-acc-sinv-933"></a>

### E-ACC-SINV-933 · Recent transactions of a customer at checkout

`report` · trigger `api:erpnext.selling.page.point_of_sale.point_of_sale.get_customer_recent_transactions; point of sale customer panel` · applies to Point of Sale, Sales Invoice, POS Invoice · confidence high

The method returns up to 20 submitted Sales Invoice rows and up to 20 submitted POS Invoice rows of the customer, each with name, grand total, status, posting date, posting time and currency, merged and sorted by posting date and time, newest first. Sales invoices are limited to POS ones created from the point of sale (`is_pos`, `is_created_using_pos`) that are not consolidated. Both queries respect the user's list permissions. The panel shows the time since the first row as the last transaction and a no-transactions message for an empty result.

**Edge cases**

- The combined list can hold both queries' rows together and carries no document type marker.
- Which 20 rows of each type are taken depends on the default list ordering of the framework.

**Evidence** [point_of_sale.py L624–646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L624-L646) `get_customer_recent_transactions`; [point_of_sale.py L582–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/point_of_sale.py#L582-L587) `order_results_by_posting_date`; [pos_item_cart.js L1020–1041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_cart.js#L1020-L1041) `<module>`

---
