---
title: "I-CONST-SETUP: rules 241 to 360"
description: "Rule catalogue for GST constants, custom fields, setup and shared utilities, part 3 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 5 for [GST constants, custom fields, setup and shared utilities](/kb/india-gst/i-const-setup/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-const-setup-241"></a>

### I-CONST-SETUP-241 · Purchase Order · gst category

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Order, Purchase Receipt, Purchase Invoice, Supplier Quotation · India-specific · confidence high

On Purchase Order, Purchase Receipt, Purchase Invoice and Supplier Quotation, place `gst_category` (Data) after `supplier_gstin`. Clear previous options. Clear the previous default. Fetch `gst_category` from `supplier_address` even over an existing value. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L564–566](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L564-L566) `<module>`; [custom_fields.py L575–588](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L575-L588) `<module>`

---

<a id="i-const-setup-242"></a>

### I-CONST-SETUP-242 · Purchase Order · company gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Order, Purchase Receipt, Purchase Invoice, Supplier Quotation · India-specific · confidence high

On Purchase Order, Purchase Receipt, Purchase Invoice and Supplier Quotation, place `company_gstin` (Data) after `billing_address_display`. Fetch `gstin` from `billing_address`. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L564–566](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L564-L566) `<module>`; [custom_fields.py L589–598](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L589-L598) `<module>`

---

<a id="i-const-setup-243"></a>

### I-CONST-SETUP-243 · Purchase Order · place of supply

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Order, Purchase Receipt, Purchase Invoice, Supplier Quotation · India-specific · confidence high

On Purchase Order, Purchase Receipt, Purchase Invoice and Supplier Quotation, place `place_of_supply` (Autocomplete) after `company_gstin`. Offer the sorted options from [I-CONST-SETUP-002](/kb/rules/i-const-setup-1/#i-const-setup-002). Clear automatic fetching. In the field metadata, clear the static read-only flag, omit it from print and disable translation.

**Evidence** [custom_fields.py L564–566](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L564-L566) `<module>`; [custom_fields.py L599–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L599-L609) `<module>`

---

<a id="i-const-setup-244"></a>

### I-CONST-SETUP-244 · Purchase Order · section gst breakup

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Order, Purchase Receipt, Purchase Invoice, Supplier Quotation · India-specific · confidence high

On Purchase Order, Purchase Receipt, Purchase Invoice and Supplier Quotation, place `section_gst_breakup` (Section Break) after `other_charges_calculation`. In the field metadata, allow collapse.

**Evidence** [custom_fields.py L564–566](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L564-L566) `<module>`; [custom_fields.py L610–616](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L610-L616) `<module>`

---

<a id="i-const-setup-245"></a>

### I-CONST-SETUP-245 · Purchase Order · gst breakup table

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Order, Purchase Receipt, Purchase Invoice, Supplier Quotation · India-specific · confidence high

On Purchase Order, Purchase Receipt, Purchase Invoice and Supplier Quotation, place `gst_breakup_table` (Text Editor) after `section_gst_breakup`. In the field metadata, make it read-only, allow updates after submission, treat it as virtual and disable translation.

**Evidence** [custom_fields.py L564–566](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L564-L566) `<module>`; [custom_fields.py L617–626](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L617-L626) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-246"></a>

### I-CONST-SETUP-246 · Quotation · is export with gst

`data-model` · trigger `called-by:create_custom_fields` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice · India-specific · confidence high

On Quotation, Sales Order, Delivery Note and Sales Invoice, place `is_export_with_gst` (Check) after `is_reverse_charge`. Default the value to 0. Display the field only when `gst_category` is SEZ or is Overseas with `place_of_supply` equal to 96-Other Countries. Lock the field only when `is_out_of_scope_of_gst` is set and `out_of_scope_reason` differs from Opening Entry. In the field metadata, omit it from print and disable translation.

**Conditions**

- Display the field only when `gst_category` is SEZ or is Overseas with `place_of_supply` equal to 96-Other Countries.
- Lock the field only when `is_out_of_scope_of_gst` is set and `out_of_scope_reason` differs from Opening Entry.

**Evidence** [custom_fields.py L630–631](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L630-L631) `<module>`; [custom_fields.py L630–640](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L630-L640) `<module>`; [custom_fields.py L21–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L21-L24) `<module>`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-247"></a>

### I-CONST-SETUP-247 · Sales Order · gst section

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Order · India-specific · confidence high

On Sales Order, place `gst_section` (Section Break) after `language`. In the field metadata, omit it from print and allow collapse.

**Evidence** [custom_fields.py L642–644](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L642-L644) `<module>`; [custom_fields.py L643–650](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L643-L650) `<module>`

---

<a id="i-const-setup-248"></a>

### I-CONST-SETUP-248 · Sales Order · ecommerce gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Order, Delivery Note, Sales Invoice · India-specific · confidence high

On Sales Order, Delivery Note and Sales Invoice, place `ecommerce_gstin` (Data) after `gst_section`. Set the length to 15. Display the field only when GST Settings enables `enable_sales_through_ecommerce_operators`. In the field metadata, omit it from print and disable translation.

**Conditions**

- Display the field only when GST Settings enables `enable_sales_through_ecommerce_operators`.

**Settings**

- Display the field only when GST Settings enables `enable_sales_through_ecommerce_operators`.
- GST Settings defaults operator sales off.

**Evidence** [custom_fields.py L652–654](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L652-L654) `<module>`; [custom_fields.py L653–662](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L653-L662) `<module>`; [gst_settings.json L548–553](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L548-L553) `<module>`

---

<a id="i-const-setup-249"></a>

### I-CONST-SETUP-249 · Sales Order · ecommerce supply type

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Order, Delivery Note, Sales Invoice · India-specific · confidence high

On Sales Order, Delivery Note and Sales Invoice, place `ecommerce_supply_type` (Data) after `ecommerce_gstin`. Display the field only when GST Settings enables `enable_sales_through_ecommerce_operators` and `ecommerce_gstin` is present. In the field metadata, make it read-only, omit it from print, allow updates after submission, treat it as virtual and disable translation.

**Conditions**

- Display the field only when GST Settings enables `enable_sales_through_ecommerce_operators` and `ecommerce_gstin` is present.

**Settings**

- Display the field only when GST Settings enables `enable_sales_through_ecommerce_operators` and `ecommerce_gstin` is present.
- GST Settings defaults operator sales off.

**Evidence** [custom_fields.py L652–654](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L652-L654) `<module>`; [custom_fields.py L663–674](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L663-L674) `<module>`; [gst_settings.json L548–553](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L548-L553) `<module>`

---

<a id="i-const-setup-250"></a>

### I-CONST-SETUP-250 · Sales Order · gst col break

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Order, Delivery Note, Sales Invoice · India-specific · confidence high

On Sales Order, Delivery Note and Sales Invoice, place `gst_col_break` (Column Break) after `ecommerce_gstin`.

**Evidence** [custom_fields.py L652–654](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L652-L654) `<module>`; [custom_fields.py L675–679](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L675-L679) `<module>`

---

<a id="i-const-setup-251"></a>

### I-CONST-SETUP-251 · Quotation · billing address gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

On Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice, place `billing_address_gstin` (Data) after `address_display`. Set the length to 15. Fetch `gstin` from `customer_address`. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L682–684](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L682-L684) `<module>`; [custom_fields.py L683–693](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L683-L693) `<module>`

---

<a id="i-const-setup-252"></a>

### I-CONST-SETUP-252 · Quotation · gst category

`data-model` · trigger `called-by:create_custom_fields` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

On Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice, place `gst_category` (Data) after `billing_address_gstin`. Clear previous options. Clear the previous default. Fetch `gst_category` from `customer_address` even over an existing value. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L682–684](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L682-L684) `<module>`; [custom_fields.py L694–707](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L694-L707) `<module>`

---

<a id="i-const-setup-253"></a>

### I-CONST-SETUP-253 · Quotation · place of supply

`data-model` · trigger `called-by:create_custom_fields` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

On Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice, place `place_of_supply` (Autocomplete) after `gst_category`. Offer the sorted options from [I-CONST-SETUP-002](/kb/rules/i-const-setup-1/#i-const-setup-002). Set the length to 50. Clear automatic fetching. In the field metadata, clear the static read-only flag, omit it from print and disable translation.

**Evidence** [custom_fields.py L682–684](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L682-L684) `<module>`; [custom_fields.py L708–719](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L708-L719) `<module>`

---

<a id="i-const-setup-254"></a>

### I-CONST-SETUP-254 · Quotation · company gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

On Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice, place `company_gstin` (Data) after `company_address`. Set the length to 15. Fetch `gstin` from `company_address`. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L682–684](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L682-L684) `<module>`; [custom_fields.py L720–730](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L720-L730) `<module>`

---

<a id="i-const-setup-255"></a>

### I-CONST-SETUP-255 · Quotation · section gst breakup

`data-model` · trigger `called-by:create_custom_fields` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

On Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice, place `section_gst_breakup` (Section Break) after `other_charges_calculation`. In the field metadata, allow collapse.

**Evidence** [custom_fields.py L682–684](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L682-L684) `<module>`; [custom_fields.py L731–737](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L731-L737) `<module>`

---

<a id="i-const-setup-256"></a>

### I-CONST-SETUP-256 · Quotation · gst breakup table

`data-model` · trigger `called-by:create_custom_fields` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

On Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice, place `gst_breakup_table` (Text Editor) after `section_gst_breakup`. In the field metadata, make it read-only, allow updates after submission, treat it as virtual and disable translation.

**Evidence** [custom_fields.py L682–684](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L682-L684) `<module>`; [custom_fields.py L738–747](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L738-L747) `<module>`

---

<a id="i-const-setup-257"></a>

### I-CONST-SETUP-257 · Delivery Note · gst section

`data-model` · trigger `called-by:create_custom_fields` · applies to Delivery Note, Sales Invoice · India-specific · confidence high

On Delivery Note and Sales Invoice, place `gst_section` (Section Break) after `gst_vehicle_type`. In the field metadata, omit it from print and allow collapse.

**Evidence** [custom_fields.py L749–752](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L749-L752) `<module>`; [custom_fields.py L751–758](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L751-L758) `<module>`

---

<a id="i-const-setup-258"></a>

### I-CONST-SETUP-258 · Delivery Note · port address

`data-model` · trigger `called-by:create_custom_fields` · applies to Delivery Note, Sales Invoice · India-specific · confidence high

On Delivery Note and Sales Invoice, place `port_address` (Link for Address) after `shipping_address`. Display the field only when `company_gstin` exists, `gst_category` is Overseas, `place_of_supply` is 96-Other Countries and GST Settings enables `enable_e_waybill`. In the field metadata, omit it from print. The form label is Origin Port / Border Checkpost Address Name.

**Conditions**

- Display the field only when `company_gstin` exists, `gst_category` is Overseas, `place_of_supply` is 96-Other Countries and GST Settings enables `enable_e_waybill`.

**Settings**

- Display the field only when `company_gstin` exists, `gst_category` is Overseas, `place_of_supply` is 96-Other Countries and GST Settings enables `enable_e_waybill`.

**Evidence** [custom_fields.py L749–752](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L749-L752) `<module>`; [custom_fields.py L760–775](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L760-L775) `<module>`

---

<a id="i-const-setup-259"></a>

### I-CONST-SETUP-259 · Delivery Note · port code

`data-model` · trigger `called-by:create_custom_fields` · applies to Delivery Note, Sales Invoice · India-specific · confidence high

On Delivery Note and Sales Invoice, place `port_code` (Autocomplete) after `gst_col_break`. Offer the port choices in [I-CONST-SETUP-154](/kb/rules/i-const-setup-2/#i-const-setup-154) through [I-CONST-SETUP-169](/kb/rules/i-const-setup-2/#i-const-setup-169). Set the length to 15. Display the field only when `gst_category` is Overseas and `place_of_supply` is 96-Other Countries. In the field metadata, omit it from print, allow updates after submission and disable translation.

**Conditions**

- Display the field only when `gst_category` is Overseas and `place_of_supply` is 96-Other Countries.

**Evidence** [custom_fields.py L749–752](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L749-L752) `<module>`; [custom_fields.py L776–787](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L776-L787) `<module>`; [custom_fields.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L17-L19) `<module>`

---

<a id="i-const-setup-260"></a>

### I-CONST-SETUP-260 · Delivery Note · shipping bill number

`data-model` · trigger `called-by:create_custom_fields` · applies to Delivery Note, Sales Invoice · India-specific · confidence high

On Delivery Note and Sales Invoice, place `shipping_bill_number` (Data) after `port_code`. Set the length to 50. Display the field only when `gst_category` is Overseas and `place_of_supply` is 96-Other Countries. In the field metadata, omit it from print, allow updates after submission and disable translation.

**Conditions**

- Display the field only when `gst_category` is Overseas and `place_of_supply` is 96-Other Countries.

**Evidence** [custom_fields.py L749–752](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L749-L752) `<module>`; [custom_fields.py L788–798](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L788-L798) `<module>`

---

<a id="i-const-setup-261"></a>

### I-CONST-SETUP-261 · Delivery Note · shipping bill date

`data-model` · trigger `called-by:create_custom_fields` · applies to Delivery Note, Sales Invoice · India-specific · confidence high

On Delivery Note and Sales Invoice, place `shipping_bill_date` (Date) after `shipping_bill_number`. Display the field only when `gst_category` is Overseas and `place_of_supply` is 96-Other Countries. In the field metadata, omit it from print and allow updates after submission.

**Conditions**

- Display the field only when `gst_category` is Overseas and `place_of_supply` is 96-Other Countries.

**Evidence** [custom_fields.py L749–752](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L749-L752) `<module>`; [custom_fields.py L799–807](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L799-L807) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-262"></a>

### I-CONST-SETUP-262 · Journal Entry · company gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Journal Entry, GL Entry · India-specific · confidence high

On Journal Entry and GL Entry, place `company_gstin` (Autocomplete) after `company`. Clear automatic fetching. Clear the display and mandatory conditions. In the field metadata, clear the static read-only flag, allow printing, clear the hidden flag and disable translation.

**Evidence** [custom_fields.py L809–811](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L809-L811) `<module>`; [custom_fields.py L810–823](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L810-L823) `<module>`

---

<a id="i-const-setup-263"></a>

### I-CONST-SETUP-263 · Material Request Item · gst hsn code

`data-model` · trigger `called-by:create_custom_fields` · applies to Material Request Item · India-specific · confidence high

On Material Request Item, place `gst_hsn_code` (Autocomplete) after `description`. Fetch `gst_hsn_code` from `item_code` only while empty. In the field metadata, omit it from print, allow updates after submission and disable translation.

**Conditions**

- Fetch `gst_hsn_code` from `item_code` only while empty.

**Evidence** [custom_fields.py L826–826](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L826-L826) `<module>`; [custom_fields.py L58–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L58-L68) `<module>`

---

<a id="i-const-setup-264"></a>

### I-CONST-SETUP-264 · Supplier Quotation Item · taxable value

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item · India-specific · confidence high

On Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item and POS Invoice Item, place `taxable_value` (Currency) after `base_net_amount`. Use the company default currency. In the field metadata, make it read-only, omit it from print, exclude it from copies, clear the hidden flag and disable translation.

**Evidence** [custom_fields.py L828–840](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L828-L840) `<module>`; [custom_fields.py L839–850](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L839-L850) `<module>`

---

<a id="i-const-setup-265"></a>

### I-CONST-SETUP-265 · Subcontracting Order Item · taxable value

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Order Item · India-specific · confidence high

On Subcontracting Order Item, place `taxable_value` (Currency) after `additional_cost_per_qty`. Use the company default currency. In the field metadata, make it read-only, omit it from print, exclude it from copies, clear the hidden flag and disable translation.

**Evidence** [custom_fields.py L852–854](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L852-L854) `<module>`; [custom_fields.py L853–864](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L853-L864) `<module>`

---

<a id="i-const-setup-266"></a>

### I-CONST-SETUP-266 · Stock Entry Detail · taxable value

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry Detail · India-specific · confidence high

On Stock Entry Detail, place `taxable_value` (Currency) after `amount`. Use the company default currency. In the field metadata, make it read-only, omit it from print, exclude it from copies, clear the hidden flag and disable translation.

**Evidence** [custom_fields.py L866–868](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L866-L868) `<module>`; [custom_fields.py L867–878](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L867-L878) `<module>`

---

<a id="i-const-setup-267"></a>

### I-CONST-SETUP-267 · Stock Entry Detail · additional taxable value

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry Detail · India-specific · confidence high

On Stock Entry Detail, place `additional_taxable_value` (Currency) after `taxable_value`. Use the company default currency. Display the field only when the parent purpose is Subcontracting Delivery or Return Raw Material to Customer. In the field metadata, make it read-only, omit it from print, exclude it from copies, clear the hidden flag and disable translation. This represents customer-supplied materials.

**Conditions**

- Display the field only when the parent purpose is Subcontracting Delivery or Return Raw Material to Customer.

**Evidence** [custom_fields.py L866–868](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L866-L868) `<module>`; [custom_fields.py L879–892](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L879-L892) `<module>`; [utils.js L55–56](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L55-L56) `<module>`

---

<a id="i-const-setup-268"></a>

### I-CONST-SETUP-268 · Subcontracting Receipt Item · taxable value

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Receipt Item · India-specific · confidence high

On Subcontracting Receipt Item, place `taxable_value` (Currency) after `scrap_cost_per_qty`. Use the company default currency. In the field metadata, make it read-only, omit it from print, exclude it from copies, clear the hidden flag and disable translation.

**Evidence** [custom_fields.py L894–896](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L894-L896) `<module>`; [custom_fields.py L895–906](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L895-L906) `<module>`

---

<a id="i-const-setup-269"></a>

### I-CONST-SETUP-269 · Subcontracting Order Item · item tax template

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Order Item, Stock Entry Detail, Subcontracting Receipt Item · India-specific · confidence high

On Subcontracting Order Item, Stock Entry Detail and Subcontracting Receipt Item, place `item_tax_template` (Link for Item Tax Template) after `amount`. In the field metadata, include it in lists.

**Evidence** [custom_fields.py L908–914](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L908-L914) `<module>`; [custom_fields.py L913–920](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L913-L920) `<module>`

---

<a id="i-const-setup-270"></a>

### I-CONST-SETUP-270 · Supplier Quotation Item · gst hsn code

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail, Subcontracting Receipt Item · India-specific · confidence high

On Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail and Subcontracting Receipt Item, place `gst_hsn_code` (Autocomplete) after `description`. Fetch `gst_hsn_code` from `item_code` only while empty. In the field metadata, omit it from print, allow updates after submission and disable translation.

**Conditions**

- Fetch `gst_hsn_code` from `item_code` only while empty.

**Evidence** [custom_fields.py L923–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L923-L937) `<module>`; [custom_fields.py L58–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L58-L68) `<module>`

---

<a id="i-const-setup-271"></a>

### I-CONST-SETUP-271 · Supplier Quotation Item · gst treatment

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail, Subcontracting Receipt Item · India-specific · confidence high

On Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail and Subcontracting Receipt Item, place `gst_treatment` (Autocomplete) after `item_tax_template`. Offer Taxable, Zero-Rated, Nil-Rated, Exempted, Non-GST, Out of Scope. Fetch `gst_treatment` from `item_tax_template` only while empty. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Conditions**

- Fetch `gst_treatment` from `item_tax_template` only while empty.

**Evidence** [custom_fields.py L923–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L923-L937) `<module>`; [custom_fields.py L938–950](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L938-L950) `<module>`

---

<a id="i-const-setup-272"></a>

### I-CONST-SETUP-272 · Supplier Quotation Item · gst details section

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail, Subcontracting Receipt Item · India-specific · confidence high

On Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail and Subcontracting Receipt Item, place `gst_details_section` (Section Break) after `taxable_value`. In the field metadata, allow collapse.

**Evidence** [custom_fields.py L923–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L923-L937) `<module>`; [custom_fields.py L951–957](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L951-L957) `<module>`

---

<a id="i-const-setup-273"></a>

### I-CONST-SETUP-273 · Supplier Quotation Item · igst rate

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail, Subcontracting Receipt Item · India-specific · confidence high

On Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail and Subcontracting Receipt Item, place `igst_rate` (Float) after `gst_details_section`. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L923–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L923-L937) `<module>`; [custom_fields.py L958–967](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L958-L967) `<module>`

---

<a id="i-const-setup-274"></a>

### I-CONST-SETUP-274 · Supplier Quotation Item · cgst rate

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail, Subcontracting Receipt Item · India-specific · confidence high

On Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail and Subcontracting Receipt Item, place `cgst_rate` (Float) after `igst_rate`. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L923–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L923-L937) `<module>`; [custom_fields.py L968–977](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L968-L977) `<module>`

---

<a id="i-const-setup-275"></a>

### I-CONST-SETUP-275 · Supplier Quotation Item · sgst rate

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail, Subcontracting Receipt Item · India-specific · confidence high

On Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail and Subcontracting Receipt Item, place `sgst_rate` (Float) after `cgst_rate`. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L923–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L923-L937) `<module>`; [custom_fields.py L978–987](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L978-L987) `<module>`

---

<a id="i-const-setup-276"></a>

### I-CONST-SETUP-276 · Supplier Quotation Item · cess rate

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail, Subcontracting Receipt Item · India-specific · confidence high

On Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail and Subcontracting Receipt Item, place `cess_rate` (Float) after `sgst_rate`. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L923–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L923-L937) `<module>`; [custom_fields.py L988–997](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L988-L997) `<module>`

---

<a id="i-const-setup-277"></a>

### I-CONST-SETUP-277 · Supplier Quotation Item · cess non advol rate

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail, Subcontracting Receipt Item · India-specific · confidence high

On Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail and Subcontracting Receipt Item, place `cess_non_advol_rate` (Float) after `cess_rate`. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L923–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L923-L937) `<module>`; [custom_fields.py L998–1007](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L998-L1007) `<module>`

---

<a id="i-const-setup-278"></a>

### I-CONST-SETUP-278 · Supplier Quotation Item · cb gst details

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail, Subcontracting Receipt Item · India-specific · confidence high

On Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail and Subcontracting Receipt Item, place `cb_gst_details` (Column Break) after `cess_non_advol_rate`.

**Evidence** [custom_fields.py L923–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L923-L937) `<module>`; [custom_fields.py L1008–1012](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1008-L1012) `<module>`

---

<a id="i-const-setup-279"></a>

### I-CONST-SETUP-279 · Supplier Quotation Item · igst amount

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail, Subcontracting Receipt Item · India-specific · confidence high

On Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail and Subcontracting Receipt Item, place `igst_amount` (Currency) after `cb_gst_details`. Use the company default currency. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L923–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L923-L937) `<module>`; [custom_fields.py L1013–1023](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1013-L1023) `<module>`

---

<a id="i-const-setup-280"></a>

### I-CONST-SETUP-280 · Supplier Quotation Item · cgst amount

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail, Subcontracting Receipt Item · India-specific · confidence high

On Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail and Subcontracting Receipt Item, place `cgst_amount` (Currency) after `igst_amount`. Use the company default currency. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L923–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L923-L937) `<module>`; [custom_fields.py L1024–1034](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1024-L1034) `<module>`

---

<a id="i-const-setup-281"></a>

### I-CONST-SETUP-281 · Supplier Quotation Item · sgst amount

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail, Subcontracting Receipt Item · India-specific · confidence high

On Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail and Subcontracting Receipt Item, place `sgst_amount` (Currency) after `cgst_amount`. Use the company default currency. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L923–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L923-L937) `<module>`; [custom_fields.py L1035–1045](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1035-L1045) `<module>`

---

<a id="i-const-setup-282"></a>

### I-CONST-SETUP-282 · Supplier Quotation Item · cess amount

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail, Subcontracting Receipt Item · India-specific · confidence high

On Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail and Subcontracting Receipt Item, place `cess_amount` (Currency) after `sgst_amount`. Use the company default currency. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L923–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L923-L937) `<module>`; [custom_fields.py L1046–1056](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1046-L1056) `<module>`

---

<a id="i-const-setup-283"></a>

### I-CONST-SETUP-283 · Supplier Quotation Item · cess non advol amount

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail, Subcontracting Receipt Item · India-specific · confidence high

On Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item, Quotation Item, Sales Order Item, Delivery Note Item, Sales Invoice Item, POS Invoice Item, Subcontracting Order Item, Stock Entry Detail and Subcontracting Receipt Item, place `cess_non_advol_amount` (Currency) after `cess_amount`. Use the company default currency. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L923–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L923-L937) `<module>`; [custom_fields.py L1057–1067](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1057-L1067) `<module>`

---

<a id="i-const-setup-284"></a>

### I-CONST-SETUP-284 · Supplier Quotation Item · is ineligible for itc

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item, Purchase Invoice Item · India-specific · confidence high

On Supplier Quotation Item, Purchase Order Item, Purchase Receipt Item and Purchase Invoice Item, place `is_ineligible_for_itc` (Check) after `gst_hsn_code`. Fetch `is_ineligible_for_itc` from `item_code` only while empty. In the field metadata, omit it from print.

**Conditions**

- Fetch `is_ineligible_for_itc` from `item_code` only while empty.

**Evidence** [custom_fields.py L1069–1076](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1069-L1076) `<module>`; [custom_fields.py L1075–1083](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1075-L1083) `<module>`

---

<a id="i-const-setup-285"></a>

### I-CONST-SETUP-285 · Sales Invoice · invoice copy

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `invoice_copy` (Select) after `column_break_84`. Offer Original for Recipient, Duplicate for Transporter, Duplicate for Supplier, Triplicate for Supplier. Set the length to 30. In the field metadata, omit it from print, allow updates after submission and disable translation.

**Evidence** [custom_fields.py L1085–1087](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1085-L1087) `<module>`; [custom_fields.py L1086–1099](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1086-L1099) `<module>`

---

<a id="i-const-setup-286"></a>

### I-CONST-SETUP-286 · Sales Taxes and Charges · gst tax type

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Taxes and Charges, Purchase Taxes and Charges, Advance Taxes and Charges · India-specific · confidence high

On Sales Taxes and Charges, Purchase Taxes and Charges and Advance Taxes and Charges, place `gst_tax_type` (Data) after `rate`. In the field metadata, make it read-only and disable translation.

**Evidence** [custom_fields.py L1101–1107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1101-L1107) `<module>`; [custom_fields.py L1106–1113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1106-L1113) `<module>`

---

<a id="i-const-setup-287"></a>

### I-CONST-SETUP-287 · Purchase Invoice · gst section

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `gst_section` (Section Break) after `gst_vehicle_type`. In the field metadata, omit it from print and allow collapse.

**Evidence** [custom_fields.py L1115–1117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1115-L1117) `<module>`; [custom_fields.py L1116–1123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1116-L1123) `<module>`

---

<a id="i-const-setup-288"></a>

### I-CONST-SETUP-288 · Purchase Invoice · itc classification

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `itc_classification` (Select) after `gst_section`. Offer Input Service Distributor, Import Of Service, Import Of Goods, ITC on Reverse Charge, All Other ITC. Default the value to All Other ITC. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L1115–1117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1115-L1117) `<module>`; [custom_fields.py L1124–1137](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1124-L1137) `<module>`

---

<a id="i-const-setup-289"></a>

### I-CONST-SETUP-289 · Purchase Invoice · ineligibility reason

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `ineligibility_reason` (Select) after `itc_classification`. Offer blank, Ineligible As Per Section 17(5), ITC restricted due to PoS rules. In the field metadata, make it read-only and omit it from print.

**Evidence** [custom_fields.py L1115–1117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1115-L1117) `<module>`; [custom_fields.py L1138–1146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1138-L1146) `<module>`

---

<a id="i-const-setup-290"></a>

### I-CONST-SETUP-290 · Purchase Invoice · reconciliation status

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `reconciliation_status` (Select) after `ineligibility_reason`. Offer blank, Not Applicable, Reconciled, Unreconciled, Ignored, Match Found. In the field metadata, make it read-only, omit it from print and exclude it from copies.

**Evidence** [custom_fields.py L1115–1117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1115-L1117) `<module>`; [custom_fields.py L1147–1156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1147-L1156) `<module>`

---

<a id="i-const-setup-291"></a>

### I-CONST-SETUP-291 · Purchase Invoice · itc claim period

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `itc_claim_period` (Autocomplete) after `reconciliation_status`. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation. Use MMYYYY for the claim period or Deferred to postpone it.

**Evidence** [custom_fields.py L1115–1117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1115-L1117) `<module>`; [custom_fields.py L1157–1167](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1157-L1167) `<module>`

---

<a id="i-const-setup-292"></a>

### I-CONST-SETUP-292 · Purchase Invoice · isd credit distributed percent

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `isd_credit_distributed_percent` (Float) after `itc_claim_period`. Display the field only when `is_isd_applicable` is set and `ineligibility_reason` is not the place-of-supply restriction. In the field metadata, make it read-only, omit it from print, allow updates after submission and exclude it from copies.

**Conditions**

- Display the field only when `is_isd_applicable` is set and `ineligibility_reason` is not the place-of-supply restriction.

**Evidence** [custom_fields.py L1115–1117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1115-L1117) `<module>`; [custom_fields.py L1168–1180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1168-L1180) `<module>`

---

<a id="i-const-setup-293"></a>

### I-CONST-SETUP-293 · Purchase Invoice · is boe applicable

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `is_boe_applicable` (Check) after `is_reverse_charge`. Default the value to 0. Display the field only when `itc_classification` is Import Of Goods. In the field metadata, make it read-only and omit it from print.

**Conditions**

- Display the field only when `itc_classification` is Import Of Goods.

**Evidence** [custom_fields.py L1115–1117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1115-L1117) `<module>`; [custom_fields.py L1181–1190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1181-L1190) `<module>`

---

<a id="i-const-setup-294"></a>

### I-CONST-SETUP-294 · Purchase Invoice · is isd applicable

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `is_isd_applicable` (Check) after `is_boe_applicable`. Default the value to 0. In the field metadata, make it read-only, omit it from print and exclude it from copies.

**Evidence** [custom_fields.py L1115–1117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1115-L1117) `<module>`; [custom_fields.py L1191–1200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1191-L1200) `<module>`

---

<a id="i-const-setup-295"></a>

### I-CONST-SETUP-295 · Purchase Invoice Item · pending boe qty

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice Item · India-specific · confidence high

On Purchase Invoice Item, place `pending_boe_qty` (Float) after `rejected_qty`. In the field metadata, make it read-only and omit it from print.

**Evidence** [custom_fields.py L1202–1204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1202-L1204) `<module>`; [custom_fields.py L1203–1210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1203-L1210) `<module>`

---

<a id="i-const-setup-296"></a>

### I-CONST-SETUP-296 · Purchase Receipt · gst section

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Receipt · India-specific · confidence high

On Purchase Receipt, place `gst_section` (Section Break) after `gst_vehicle_type`. In the field metadata, omit it from print and allow collapse.

**Evidence** [custom_fields.py L1212–1214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1212-L1214) `<module>`; [custom_fields.py L1213–1220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1213-L1220) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-297"></a>

### I-CONST-SETUP-297 · Purchase Receipt · ineligibility reason

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Receipt · India-specific · confidence high

On Purchase Receipt, place `ineligibility_reason` (Data) after `gst_section`. In the field metadata, make it read-only, omit it from print, allow updates after submission, treat it as virtual and disable translation.

**Evidence** [custom_fields.py L1212–1214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1212-L1214) `<module>`; [custom_fields.py L1221–1231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1221-L1231) `<module>`

---

<a id="i-const-setup-298"></a>

### I-CONST-SETUP-298 · Supplier · gst transporter id

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier · India-specific · confidence high

On Supplier, place `gst_transporter_id` (Data) after `gst_category`. Display the field only when `is_transporter` is set. Clear any conditional lock. In the field metadata, disable translation.

**Conditions**

- Display the field only when `is_transporter` is set.

**Evidence** [custom_fields.py L1233–1235](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1233-L1235) `<module>`; [custom_fields.py L1234–1243](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1234-L1243) `<module>`

---

<a id="i-const-setup-299"></a>

### I-CONST-SETUP-299 · Supplier · is reverse charge applicable

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier · India-specific · confidence high

On Supplier, place `is_reverse_charge_applicable` (Check) after `gst_transporter_id`. Display the field only when `gst_category` is Registered Regular, Overseas or Unregistered. In the field metadata, omit it from print and disable translation.

**Conditions**

- Display the field only when `gst_category` is Registered Regular, Overseas or Unregistered.

**Evidence** [custom_fields.py L1233–1235](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1233-L1235) `<module>`; [custom_fields.py L1244–1252](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1244-L1252) `<module>`

---

<a id="i-const-setup-300"></a>

### I-CONST-SETUP-300 · Address · tax details section

`data-model` · trigger `called-by:create_custom_fields` · applies to Address · India-specific · confidence high

On Address, place `tax_details_section` (Section Break) after `disabled`.

**Evidence** [custom_fields.py L1254–1256](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1254-L1256) `<module>`; [custom_fields.py L1255–1260](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1255-L1260) `<module>`

---

<a id="i-const-setup-301"></a>

### I-CONST-SETUP-301 · Address · gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Address · India-specific · confidence high

On Address, place `gstin` (Data) after `tax_details_section`. In the field metadata, disable translation.

**Evidence** [custom_fields.py L1254–1256](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1254-L1256) `<module>`; [custom_fields.py L1261–1267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1261-L1267) `<module>`

---

<a id="i-const-setup-302"></a>

### I-CONST-SETUP-302 · Address · gst state

`data-model` · trigger `called-by:create_custom_fields` · applies to Address · India-specific · confidence high

On Address, place `gst_state` (Select) after `gstin`. Offer a blank followed by state names in [I-CONST-SETUP-002](/kb/rules/i-const-setup-1/#i-const-setup-002) order. In the field metadata, make it read-only and disable translation.

**Evidence** [custom_fields.py L1254–1256](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1254-L1256) `<module>`; [custom_fields.py L1268–1276](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1268-L1276) `<module>`; [custom_fields.py L14–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L14-L16) `<module>`

---

<a id="i-const-setup-303"></a>

### I-CONST-SETUP-303 · Address · tax details column break

`data-model` · trigger `called-by:create_custom_fields` · applies to Address · India-specific · confidence high

On Address, place `tax_details_column_break` (Column Break) after `gst_state`.

**Evidence** [custom_fields.py L1254–1256](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1254-L1256) `<module>`; [custom_fields.py L1277–1281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1277-L1281) `<module>`

---

<a id="i-const-setup-304"></a>

### I-CONST-SETUP-304 · Address · gst category

`data-model` · trigger `called-by:create_custom_fields` · applies to Address · India-specific · confidence high

On Address, place `gst_category` (Select) after `tax_details_column_break`. Offer the category sequence in [I-CONST-SETUP-149](/kb/rules/i-const-setup-2/#i-const-setup-149). Default the value to Unregistered. Require a value. In the field metadata, disable translation.

**Refused when**

- The form cannot be completed with this required field empty.

**Evidence** [custom_fields.py L1254–1256](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1254-L1256) `<module>`; [custom_fields.py L1282–1291](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1282-L1291) `<module>`; [custom_fields.py L14–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L14-L16) `<module>`

---

<a id="i-const-setup-305"></a>

### I-CONST-SETUP-305 · Address · gst state number

`data-model` · trigger `called-by:create_custom_fields` · applies to Address · India-specific · confidence high

On Address, place `gst_state_number` (Data) after `gst_category`. In the field metadata, make it read-only and disable translation.

**Evidence** [custom_fields.py L1254–1256](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1254-L1256) `<module>`; [custom_fields.py L1292–1299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1292-L1299) `<module>`

---

<a id="i-const-setup-306"></a>

### I-CONST-SETUP-306 · Payment Entry · gst section

`data-model` · trigger `called-by:create_custom_fields` · applies to Payment Entry · India-specific · confidence high

On Payment Entry, place `gst_section` (Section Break) after `deductions`. In the field metadata, omit it from print and allow collapse.

**Evidence** [custom_fields.py L1301–1303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1301-L1303) `<module>`; [custom_fields.py L1302–1309](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1302-L1309) `<module>`

---

<a id="i-const-setup-307"></a>

### I-CONST-SETUP-307 · Payment Entry · company address

`data-model` · trigger `called-by:create_custom_fields` · applies to Payment Entry · India-specific · confidence high

On Payment Entry, place `company_address` (Link for Address) after `gst_section`. In the field metadata, omit it from print.

**Evidence** [custom_fields.py L1301–1303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1301-L1303) `<module>`; [custom_fields.py L1310–1317](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1310-L1317) `<module>`

---

<a id="i-const-setup-308"></a>

### I-CONST-SETUP-308 · Payment Entry · company gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Payment Entry · India-specific · confidence high

On Payment Entry, place `company_gstin` (Data) after `company_address`. Fetch `gstin` from `company_address`. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L1301–1303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1301-L1303) `<module>`; [custom_fields.py L1318–1327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1318-L1327) `<module>`

---

<a id="i-const-setup-309"></a>

### I-CONST-SETUP-309 · Payment Entry · place of supply

`data-model` · trigger `called-by:create_custom_fields` · applies to Payment Entry · India-specific · confidence high

On Payment Entry, place `place_of_supply` (Autocomplete) after `company_gstin`. Offer the sorted options from [I-CONST-SETUP-002](/kb/rules/i-const-setup-1/#i-const-setup-002). Display the field only when `party_type` is Customer. In the field metadata, clear the static read-only flag, omit it from print and disable translation.

**Conditions**

- Display the field only when `party_type` is Customer.

**Evidence** [custom_fields.py L1301–1303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1301-L1303) `<module>`; [custom_fields.py L1328–1338](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1328-L1338) `<module>`

---

<a id="i-const-setup-310"></a>

### I-CONST-SETUP-310 · Payment Entry · gst column break

`data-model` · trigger `called-by:create_custom_fields` · applies to Payment Entry · India-specific · confidence high

On Payment Entry, place `gst_column_break` (Column Break) after `place_of_supply`.

**Evidence** [custom_fields.py L1301–1303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1301-L1303) `<module>`; [custom_fields.py L1339–1343](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1339-L1343) `<module>`

---

<a id="i-const-setup-311"></a>

### I-CONST-SETUP-311 · Payment Entry · customer address

`data-model` · trigger `called-by:create_custom_fields` · applies to Payment Entry · India-specific · confidence high

On Payment Entry, place `customer_address` (Link for Address) after `gst_column_break`. Display the field only when `party_type` is Customer. In the field metadata, omit it from print.

**Conditions**

- Display the field only when `party_type` is Customer.

**Evidence** [custom_fields.py L1301–1303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1301-L1303) `<module>`; [custom_fields.py L1344–1352](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1344-L1352) `<module>`

---

<a id="i-const-setup-312"></a>

### I-CONST-SETUP-312 · Payment Entry · billing address gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Payment Entry · India-specific · confidence high

On Payment Entry, place `billing_address_gstin` (Data) after `customer_address`. Display the field only when `party_type` is Customer. Fetch `gstin` from `customer_address`. In the field metadata, make it read-only, omit it from print and disable translation.

**Conditions**

- Display the field only when `party_type` is Customer.

**Evidence** [custom_fields.py L1301–1303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1301-L1303) `<module>`; [custom_fields.py L1353–1363](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1353-L1363) `<module>`

---

<a id="i-const-setup-313"></a>

### I-CONST-SETUP-313 · Payment Entry · gst category

`data-model` · trigger `called-by:create_custom_fields` · applies to Payment Entry · India-specific · confidence high

On Payment Entry, place `gst_category` (Data) after `billing_address_gstin`. Display the field only when `party_type` is Customer. Fetch `gst_category` from `customer_address` even over an existing value. In the field metadata, make it read-only, omit it from print and disable translation.

**Conditions**

- Display the field only when `party_type` is Customer.

**Evidence** [custom_fields.py L1301–1303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1301-L1303) `<module>`; [custom_fields.py L1364–1375](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1364-L1375) `<module>`

---

<a id="i-const-setup-314"></a>

### I-CONST-SETUP-314 · Journal Entry · ineligibility reason

`data-model` · trigger `called-by:create_custom_fields` · applies to Journal Entry · India-specific · confidence high

On Journal Entry, place `ineligibility_reason` (Select) after `voucher_type`. Offer As per rules 42 &amp; 43 of CGST Rules, Others. Display the field only when `voucher_type` is Reversal Of ITC. Require a value only when `voucher_type` is Reversal Of ITC. In the field metadata, omit it from print and disable translation. The form label is Reversal Type.

**Conditions**

- Display the field only when `voucher_type` is Reversal Of ITC.
- Require a value only when `voucher_type` is Reversal Of ITC.

**Refused when**

- A missing value prevents form completion while the requirement applies.

**Evidence** [custom_fields.py L1377–1379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1377-L1379) `<module>`; [custom_fields.py L1378–1388](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1378-L1388) `<module>`

---

<a id="i-const-setup-315"></a>

### I-CONST-SETUP-315 · Journal Entry Account · gst tax type

`data-model` · trigger `called-by:create_custom_fields` · applies to Journal Entry Account · India-specific · confidence high

On Journal Entry Account, place `gst_tax_type` (Data) after `account`. In the field metadata, make it read-only.

**Evidence** [custom_fields.py L1390–1392](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1390-L1392) `<module>`; [custom_fields.py L1391–1397](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1391-L1397) `<module>`

---

<a id="i-const-setup-316"></a>

### I-CONST-SETUP-316 · Tax Category · is india compliance default

`data-model` · trigger `called-by:create_custom_fields` · applies to Tax Category · India-specific · confidence high

On Tax Category, place `is_india_compliance_default` (Check) after `disabled`. In the field metadata, omit it from print and exclude it from copies. This designates the automatic template category for the interstate and reverse charge combination.

**Evidence** [custom_fields.py L1399–1401](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1399-L1401) `<module>`; [custom_fields.py L1400–1411](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1400-L1411) `<module>`

---

<a id="i-const-setup-317"></a>

### I-CONST-SETUP-317 · Tax Category · is inter state

`data-model` · trigger `called-by:create_custom_fields` · applies to Tax Category · India-specific · confidence high

On Tax Category, place `is_inter_state` (Check) after `is_india_compliance_default`. In the field metadata, omit it from print.

**Evidence** [custom_fields.py L1399–1401](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1399-L1401) `<module>`; [custom_fields.py L1412–1418](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1412-L1418) `<module>`

---

<a id="i-const-setup-318"></a>

### I-CONST-SETUP-318 · Tax Category · is reverse charge

`data-model` · trigger `called-by:create_custom_fields` · applies to Tax Category · India-specific · confidence high

On Tax Category, place `is_reverse_charge` (Check) after `is_inter_state`. In the field metadata, omit it from print.

**Evidence** [custom_fields.py L1399–1401](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1399-L1401) `<module>`; [custom_fields.py L1419–1425](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1419-L1425) `<module>`

---

<a id="i-const-setup-319"></a>

### I-CONST-SETUP-319 · Item · gst hsn code

`data-model` · trigger `called-by:create_custom_fields` · applies to Item · India-specific · confidence high

On Item, place `gst_hsn_code` (Link for GST HSN Code) after `item_group`. Require a value only when GST Settings enables `validate_hsn_code` and `is_sales_item` is set. Fetch `gst_hsn_code` from `item_group` only while empty. In the field metadata, include it in quick entry.

**Conditions**

- Require a value only when GST Settings enables `validate_hsn_code` and `is_sales_item` is set.
- Fetch `gst_hsn_code` from `item_group` only while empty.

**Settings**

- Require a value only when GST Settings enables `validate_hsn_code` and `is_sales_item` is set.

**Refused when**

- A missing value prevents form completion while the requirement applies.

**Evidence** [custom_fields.py L1427–1429](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1427-L1429) `<module>`; [custom_fields.py L1428–1439](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1428-L1439) `<module>`

---

<a id="i-const-setup-320"></a>

### I-CONST-SETUP-320 · Item · is ineligible for itc

`data-model` · trigger `called-by:create_custom_fields` · applies to Item · India-specific · confidence high

On Item, place `is_ineligible_for_itc` (Check) after `item_tax_section_break`.

**Evidence** [custom_fields.py L1427–1429](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1427-L1429) `<module>`; [custom_fields.py L1440–1445](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1440-L1445) `<module>`

---

<a id="i-const-setup-321"></a>

### I-CONST-SETUP-321 · Item Group · gst hsn code

`data-model` · trigger `called-by:create_custom_fields` · applies to Item Group · India-specific · confidence high

On Item Group, place `gst_hsn_code` (Link for GST HSN Code) after `defaults`.

**Evidence** [custom_fields.py L1447–1449](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1447-L1449) `<module>`; [custom_fields.py L1448–1455](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1448-L1455) `<module>`

---

<a id="i-const-setup-322"></a>

### I-CONST-SETUP-322 · Item Tax Template · gst treatment

`data-model` · trigger `called-by:create_custom_fields` · applies to Item Tax Template · India-specific · confidence high

On Item Tax Template, place `gst_treatment` (Autocomplete) after `column_break_3`. Offer Taxable, Nil-Rated, Exempted, Non-GST. Default the value to Taxable. In the field metadata, disable translation.

**Evidence** [custom_fields.py L1457–1459](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1457-L1459) `<module>`; [custom_fields.py L1458–1466](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1458-L1466) `<module>`

---

<a id="i-const-setup-323"></a>

### I-CONST-SETUP-323 · Item Tax Template · gst rate

`data-model` · trigger `called-by:create_custom_fields` · applies to Item Tax Template · India-specific · confidence high

On Item Tax Template, place `gst_rate` (Float) after `gst_treatment`. Display the field only when `gst_treatment` is Taxable. In the field metadata, disable translation.

**Conditions**

- Display the field only when `gst_treatment` is Taxable.

**Evidence** [custom_fields.py L1457–1459](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1457-L1459) `<module>`; [custom_fields.py L1467–1474](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1467-L1474) `<module>`

---

<a id="i-const-setup-324"></a>

### I-CONST-SETUP-324 · Item Tax Template · fetch gst accounts

`data-model` · trigger `called-by:create_custom_fields` · applies to Item Tax Template · India-specific · confidence high

On Item Tax Template, place `fetch_gst_accounts` (Button) after `section_break_5`.

**Evidence** [custom_fields.py L1457–1459](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1457-L1459) `<module>`; [custom_fields.py L1475–1480](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1475-L1480) `<module>`

---

<a id="i-const-setup-325"></a>

### I-CONST-SETUP-325 · Expense Claim · company gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Expense Claim · India-specific · confidence high

On Expense Claim, place `company_gstin` (Autocomplete) after `company`. In the field metadata, disable translation.

**Evidence** [custom_fields.py L1485–1487](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1485-L1487) `<module>`; [custom_fields.py L1486–1492](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1486-L1492) `<module>`

---

<a id="i-const-setup-326"></a>

### I-CONST-SETUP-326 · Fee Category · gst hsn code

`data-model` · trigger `called-by:create_custom_fields` · applies to Fee Category · India-specific · confidence high

On Fee Category, place `gst_hsn_code` (Link for GST HSN Code) after `description`.

**Evidence** [custom_fields.py L1504–1504](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1504-L1504) `<module>`; [custom_fields.py L1496–1502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1496-L1502) `<module>`; [custom_fields.py L1504–1504](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1504-L1504) `<module>`

---

<a id="i-const-setup-327"></a>

### I-CONST-SETUP-327 · Clinical Procedure Template · gst hsn code

`data-model` · trigger `called-by:create_custom_fields` · applies to Clinical Procedure Template · India-specific · confidence high

On Clinical Procedure Template, place `gst_hsn_code` (Link for GST HSN Code) after `item_group`. Require a value. Lock the field only when `link_existing_item` is set.

**Conditions**

- Lock the field only when `link_existing_item` is set.

**Refused when**

- The form cannot be completed with this required field empty.

**Evidence** [custom_fields.py L1507–1509](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1507-L1509) `<module>`; [custom_fields.py L1496–1502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1496-L1502) `<module>`; [custom_fields.py L1508–1513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1508-L1513) `<module>`

---

<a id="i-const-setup-328"></a>

### I-CONST-SETUP-328 · Observation Template · gst hsn code

`data-model` · trigger `called-by:create_custom_fields` · applies to Observation Template · India-specific · confidence high

On Observation Template, place `gst_hsn_code` (Link for GST HSN Code) after `item_group`. Display the field only when `is_billable` is set. Require a value only when `is_billable` is set. Lock the field only when `link_existing_item` is set.

**Conditions**

- Display the field only when `is_billable` is set.
- Require a value only when `is_billable` is set.
- Lock the field only when `link_existing_item` is set.

**Refused when**

- A missing value prevents form completion while the requirement applies.

**Evidence** [custom_fields.py L1515–1517](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1515-L1517) `<module>`; [custom_fields.py L1496–1502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1496-L1502) `<module>`; [custom_fields.py L1516–1522](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1516-L1522) `<module>`

---

<a id="i-const-setup-329"></a>

### I-CONST-SETUP-329 · Therapy Type · gst hsn code

`data-model` · trigger `called-by:create_custom_fields` · applies to Therapy Type · India-specific · confidence high

On Therapy Type, place `gst_hsn_code` (Link for GST HSN Code) after `item_group`. Require a value.

**Refused when**

- The form cannot be completed with this required field empty.

**Evidence** [custom_fields.py L1524–1524](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1524-L1524) `<module>`; [custom_fields.py L1496–1502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1496-L1502) `<module>`; [custom_fields.py L1524–1524](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1524-L1524) `<module>`

---

<a id="i-const-setup-330"></a>

### I-CONST-SETUP-330 · Healthcare Service Unit Type · gst hsn code

`data-model` · trigger `called-by:create_custom_fields` · applies to Healthcare Service Unit Type · India-specific · confidence high

On Healthcare Service Unit Type, place `gst_hsn_code` (Link for GST HSN Code) after `item_group`. Display the field only when `is_billable` is set. Require a value only when `is_billable` is set.

**Conditions**

- Display the field only when `is_billable` is set.
- Require a value only when `is_billable` is set.

**Refused when**

- A missing value prevents form completion while the requirement applies.

**Evidence** [custom_fields.py L1525–1527](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1525-L1527) `<module>`; [custom_fields.py L1496–1502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1496-L1502) `<module>`; [custom_fields.py L1526–1531](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1526-L1531) `<module>`

---

<a id="i-const-setup-331"></a>

### I-CONST-SETUP-331 · Therapy Plan Template · gst hsn code

`data-model` · trigger `called-by:create_custom_fields` · applies to Therapy Plan Template · India-specific · confidence high

On Therapy Plan Template, place `gst_hsn_code` (Link for GST HSN Code) after `item_group`. Require a value. Lock the field only when `link_existing_item` is set.

**Conditions**

- Lock the field only when `link_existing_item` is set.

**Refused when**

- The form cannot be completed with this required field empty.

**Evidence** [custom_fields.py L1533–1535](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1533-L1535) `<module>`; [custom_fields.py L1496–1502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1496-L1502) `<module>`; [custom_fields.py L1534–1539](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1534-L1539) `<module>`

---

<a id="i-const-setup-332"></a>

### I-CONST-SETUP-332 · Medication Linked Item · gst hsn code

`data-model` · trigger `called-by:create_custom_fields` · applies to Medication Linked Item · India-specific · confidence high

On Medication Linked Item, place `gst_hsn_code` (Link for GST HSN Code) after `item_group`. In the field metadata, include it in lists.

**Evidence** [custom_fields.py L1541–1543](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1541-L1543) `<module>`; [custom_fields.py L1496–1502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1496-L1502) `<module>`; [custom_fields.py L1542–1546](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1542-L1546) `<module>`

---

<a id="i-const-setup-333"></a>

### I-CONST-SETUP-333 · Quotation · is reverse charge

`data-model` · trigger `called-by:create_custom_fields` · applies to Quotation · India-specific · confidence high

On Quotation, place `is_reverse_charge` (Check) after `customer_name`. Default the value to 0. Lock the field only when `is_out_of_scope_of_gst` is set and `out_of_scope_reason` differs from Opening Entry. In the field metadata, omit it from print.

**Conditions**

- Lock the field only when `is_out_of_scope_of_gst` is set and `out_of_scope_reason` differs from Opening Entry.

**Evidence** [custom_fields.py L1561–1561](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1561-L1561) `<module>`; [custom_fields.py L1550–1557](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1550-L1557) `<module>`; [custom_fields.py L1561–1561](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1561-L1561) `<module>`; [custom_fields.py L21–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L21-L24) `<module>`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`

---

<a id="i-const-setup-334"></a>

### I-CONST-SETUP-334 · Sales Order · is reverse charge

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Order · India-specific · confidence high

On Sales Order, place `is_reverse_charge` (Check) after `skip_delivery_note`. Default the value to 0. Lock the field only when `is_out_of_scope_of_gst` is set and `out_of_scope_reason` differs from Opening Entry. In the field metadata, omit it from print.

**Conditions**

- Lock the field only when `is_out_of_scope_of_gst` is set and `out_of_scope_reason` differs from Opening Entry.

**Evidence** [custom_fields.py L1562–1562](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1562-L1562) `<module>`; [custom_fields.py L1550–1557](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1550-L1557) `<module>`; [custom_fields.py L1562–1562](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1562-L1562) `<module>`; [custom_fields.py L21–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L21-L24) `<module>`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`

---

<a id="i-const-setup-335"></a>

### I-CONST-SETUP-335 · Delivery Note · is reverse charge

`data-model` · trigger `called-by:create_custom_fields` · applies to Delivery Note · India-specific · confidence high

On Delivery Note, place `is_reverse_charge` (Check) after `set_posting_time`. Default the value to 0. Lock the field only when `is_out_of_scope_of_gst` is set and `out_of_scope_reason` differs from Opening Entry. In the field metadata, omit it from print.

**Conditions**

- Lock the field only when `is_out_of_scope_of_gst` is set and `out_of_scope_reason` differs from Opening Entry.

**Evidence** [custom_fields.py L1563–1563](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1563-L1563) `<module>`; [custom_fields.py L1550–1557](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1550-L1557) `<module>`; [custom_fields.py L1563–1563](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1563-L1563) `<module>`; [custom_fields.py L21–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L21-L24) `<module>`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`

---

<a id="i-const-setup-336"></a>

### I-CONST-SETUP-336 · Sales Invoice · is reverse charge

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `is_reverse_charge` (Check) after `is_debit_note`. Default the value to 0. Lock the field only when `is_out_of_scope_of_gst` is set and `out_of_scope_reason` differs from Opening Entry. In the field metadata, omit it from print.

**Conditions**

- Lock the field only when `is_out_of_scope_of_gst` is set and `out_of_scope_reason` differs from Opening Entry.

**Evidence** [custom_fields.py L1564–1564](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1564-L1564) `<module>`; [custom_fields.py L1550–1557](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1550-L1557) `<module>`; [custom_fields.py L1564–1564](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1564-L1564) `<module>`; [custom_fields.py L21–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L21-L24) `<module>`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`

---

<a id="i-const-setup-337"></a>

### I-CONST-SETUP-337 · Purchase Invoice · is reverse charge

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `is_reverse_charge` (Check) after `is_return`. Default the value to 0. Clear any conditional lock. In the field metadata, omit it from print.

**Evidence** [custom_fields.py L1569–1569](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1569-L1569) `<module>`; [custom_fields.py L1550–1557](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1550-L1557) `<module>`; [custom_fields.py L1569–1569](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1569-L1569) `<module>`

---

<a id="i-const-setup-338"></a>

### I-CONST-SETUP-338 · Purchase Receipt · is reverse charge

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Receipt · India-specific · confidence high

On Purchase Receipt, place `is_reverse_charge` (Check) after `is_return`. Default the value to 0. Lock the field only when `is_out_of_scope_of_gst` is set and `out_of_scope_reason` differs from Opening Entry. In the field metadata, omit it from print.

**Conditions**

- Lock the field only when `is_out_of_scope_of_gst` is set and `out_of_scope_reason` differs from Opening Entry.

**Evidence** [custom_fields.py L1570–1570](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1570-L1570) `<module>`; [custom_fields.py L1550–1557](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1550-L1557) `<module>`; [custom_fields.py L1570–1570](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1570-L1570) `<module>`; [custom_fields.py L21–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L21-L24) `<module>`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`

---

<a id="i-const-setup-339"></a>

### I-CONST-SETUP-339 · Purchase Order · is reverse charge

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Order · India-specific · confidence high

On Purchase Order, place `is_reverse_charge` (Check) after `supplier_warehouse`. Default the value to 0. Lock the field only when `is_out_of_scope_of_gst` is set and `out_of_scope_reason` differs from Opening Entry. In the field metadata, omit it from print.

**Conditions**

- Lock the field only when `is_out_of_scope_of_gst` is set and `out_of_scope_reason` differs from Opening Entry.

**Evidence** [custom_fields.py L1571–1571](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1571-L1571) `<module>`; [custom_fields.py L1550–1557](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1550-L1557) `<module>`; [custom_fields.py L1571–1571](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1571-L1571) `<module>`; [custom_fields.py L21–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L21-L24) `<module>`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`

---

<a id="i-const-setup-340"></a>

### I-CONST-SETUP-340 · Supplier Quotation · is reverse charge

`data-model` · trigger `called-by:create_custom_fields` · applies to Supplier Quotation · India-specific · confidence high

On Supplier Quotation, place `is_reverse_charge` (Check) after `has_unit_price_items`. Default the value to 0. Lock the field only when `is_out_of_scope_of_gst` is set and `out_of_scope_reason` differs from Opening Entry. In the field metadata, omit it from print.

**Conditions**

- Lock the field only when `is_out_of_scope_of_gst` is set and `out_of_scope_reason` differs from Opening Entry.

**Evidence** [custom_fields.py L1572–1572](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1572-L1572) `<module>`; [custom_fields.py L1550–1557](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1550-L1557) `<module>`; [custom_fields.py L1572–1572](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1572-L1572) `<module>`; [custom_fields.py L21–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L21-L24) `<module>`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`

---

<a id="i-const-setup-341"></a>

### I-CONST-SETUP-341 · Quotation · is out of scope of gst

`data-model` · trigger `called-by:create_custom_fields` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Invoice, Purchase Receipt, Purchase Order, Supplier Quotation · India-specific · confidence high

On Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Invoice, Purchase Receipt, Purchase Order and Supplier Quotation, place `is_out_of_scope_of_gst` (Check) after `is_reverse_charge`. Default the value to 0. Lock the field only when `out_of_scope_reason` is Opening Entry or Same GSTIN, or `return_against` exists. In the field metadata, omit it from print.

**Conditions**

- Lock the field only when `out_of_scope_reason` is Opening Entry or Same GSTIN, or `return_against` exists.

**Evidence** [custom_fields.py L1597–1597](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1597-L1597) `<module>`; [custom_fields.py L1575–1583](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1575-L1583) `<module>`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`

---

<a id="i-const-setup-342"></a>

### I-CONST-SETUP-342 · Sales Order · out of scope reason

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Order, Delivery Note, Sales Invoice · India-specific · confidence high

On Sales Order, Delivery Note and Sales Invoice, place `out_of_scope_reason` (Select) after `ecommerce_supply_type`. Offer blank, Opening Entry, Same GSTIN and Marked by User. Display the field only when `is_out_of_scope_of_gst` is set. In the field metadata, make it read-only and omit it from print.

**Conditions**

- Display the field only when `is_out_of_scope_of_gst` is set.

**Evidence** [custom_fields.py L1598–1599](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1598-L1599) `<module>`; [custom_fields.py L1585–1593](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1585-L1593) `<module>`; [custom_fields.py L1599–1599](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1599-L1599) `<module>`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`

---

<a id="i-const-setup-343"></a>

### I-CONST-SETUP-343 · Purchase Invoice · out of scope reason

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `out_of_scope_reason` (Select) after `isd_credit_distributed_percent`. Offer blank, Opening Entry, Same GSTIN and Marked by User. Display the field only when `is_out_of_scope_of_gst` is set. In the field metadata, make it read-only and omit it from print.

**Conditions**

- Display the field only when `is_out_of_scope_of_gst` is set.

**Evidence** [custom_fields.py L1601–1601](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1601-L1601) `<module>`; [custom_fields.py L1585–1593](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1585-L1593) `<module>`; [custom_fields.py L1601–1601](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1601-L1601) `<module>`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`

---

<a id="i-const-setup-344"></a>

### I-CONST-SETUP-344 · Purchase Receipt · out of scope reason

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Receipt · India-specific · confidence high

On Purchase Receipt, place `out_of_scope_reason` (Select) after `ineligibility_reason`. Offer blank, Opening Entry, Same GSTIN and Marked by User. Display the field only when `is_out_of_scope_of_gst` is set. In the field metadata, make it read-only and omit it from print.

**Conditions**

- Display the field only when `is_out_of_scope_of_gst` is set.

**Evidence** [custom_fields.py L1602–1602](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1602-L1602) `<module>`; [custom_fields.py L1585–1593](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1585-L1593) `<module>`; [custom_fields.py L1602–1602](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1602-L1602) `<module>`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`

---

<a id="i-const-setup-345"></a>

### I-CONST-SETUP-345 · Quotation · out of scope reason

`data-model` · trigger `called-by:create_custom_fields` · applies to Quotation, Supplier Quotation, Purchase Order · India-specific · confidence high

On Quotation, Supplier Quotation and Purchase Order, place `out_of_scope_reason` (Select) after `place_of_supply`. Offer blank, Opening Entry, Same GSTIN and Marked by User. Display the field only when `is_out_of_scope_of_gst` is set. In the field metadata, make it read-only and omit it from print.

**Conditions**

- Display the field only when `is_out_of_scope_of_gst` is set.

**Evidence** [custom_fields.py L1603–1604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1603-L1604) `<module>`; [custom_fields.py L1585–1593](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1585-L1593) `<module>`; [custom_fields.py L1604–1604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1604-L1604) `<module>`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`

---

<a id="i-const-setup-346"></a>

### I-CONST-SETUP-346 · Sales Invoice · irn

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `irn` (Data) after `customer`. Display the field only when `gst_category` differs from Unregistered. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Conditions**

- Display the field only when `gst_category` differs from Unregistered.

**Evidence** [custom_fields.py L1633–1635](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1633-L1635) `<module>`; [custom_fields.py L1608–1616](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1608-L1616) `<module>`; [custom_fields.py L1634–1638](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1634-L1638) `<module>`

---

<a id="i-const-setup-347"></a>

### I-CONST-SETUP-347 · Sales Invoice · einvoice status

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `einvoice_status` (Select) after `status`. Offer blank, Pending, Generated, Manually Generated, Auto-Retry, Cancelled, Manually Cancelled, Failed, Not Applicable, Pending Cancellation. Clear the previous default. In the field metadata, make it read-only, omit it from print, exclude it from copies, hide it and allow translation.

**Evidence** [custom_fields.py L1633–1635](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1633-L1635) `<module>`; [custom_fields.py L1618–1630](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1618-L1630) `<module>`

---

<a id="i-const-setup-348"></a>

### I-CONST-SETUP-348 · Purchase Invoice · irn

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `irn` (Data) after `supplier`. Display the field only when an IRN exists or the document is an in-scope reverse charge purchase without `supplier_gstin` and with `enable_e_invoice`, `enable_api` and either `api_secret` or `ic_api_enabled_from_conf`. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Conditions**

- Display the field only when an IRN exists or the document is an in-scope reverse charge purchase without `supplier_gstin` and with `enable_e_invoice`, `enable_api` and either `api_secret` or `ic_api_enabled_from_conf`.

**Settings**

- Display the field only when an IRN exists or the document is an in-scope reverse charge purchase without `supplier_gstin` and with `enable_e_invoice`, `enable_api` and either `api_secret` or `ic_api_enabled_from_conf`.

**Evidence** [custom_fields.py L1641–1643](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1641-L1643) `<module>`; [custom_fields.py L1608–1616](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1608-L1616) `<module>`; [custom_fields.py L1642–1646](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1642-L1646) `<module>`; [utils.js L378–399](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L399) `<module>`

---

<a id="i-const-setup-349"></a>

### I-CONST-SETUP-349 · Purchase Invoice · einvoice status

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `einvoice_status` (Select) after `status`. Offer blank, Pending, Generated, Manually Generated, Auto-Retry, Cancelled, Manually Cancelled, Failed, Not Applicable, Pending Cancellation. Clear the previous default. In the field metadata, make it read-only, omit it from print, exclude it from copies, hide it and allow translation.

**Evidence** [custom_fields.py L1641–1643](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1641-L1643) `<module>`; [custom_fields.py L1618–1630](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1618-L1630) `<module>`

---

<a id="i-const-setup-350"></a>

### I-CONST-SETUP-350 · Sales Invoice · transporter info

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `transporter_info` (Section Break) after `language`. Condition collapse on the transporter. In the field metadata, omit it from print and allow collapse.

**Evidence** [custom_fields.py L2199–2199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2199-L2199) `<module>`; [custom_fields.py L1706–1714](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1706-L1714) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-351"></a>

### I-CONST-SETUP-351 · Sales Invoice · transporter

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `transporter` (Link for Supplier) after `transporter_info`. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission and exclude it from copies.

**Evidence** [custom_fields.py L2199–2199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2199-L2199) `<module>`; [custom_fields.py L1715–1725](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1715-L1725) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-352"></a>

### I-CONST-SETUP-352 · Sales Invoice · driver

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `driver` (Link for Driver) after `gst_transporter_id`. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission and exclude it from copies.

**Evidence** [custom_fields.py L2199–2199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2199-L2199) `<module>`; [custom_fields.py L1726–1736](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1726-L1736) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-353"></a>

### I-CONST-SETUP-353 · Sales Invoice · lr no

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `lr_no` (Data) after `driver`. Set the length to 30. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L2199–2199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2199-L2199) `<module>`; [custom_fields.py L1737–1748](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1737-L1748) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-354"></a>

### I-CONST-SETUP-354 · Sales Invoice · vehicle no

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `vehicle_no` (Data) after `lr_no`. Set the length to 15. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L2199–2199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2199-L2199) `<module>`; [custom_fields.py L1749–1760](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1749-L1760) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-355"></a>

### I-CONST-SETUP-355 · Sales Invoice · transporter col break

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `transporter_col_break` (Column Break) after `distance`.

**Evidence** [custom_fields.py L2199–2199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2199-L2199) `<module>`; [custom_fields.py L1761–1765](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1761-L1765) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-356"></a>

### I-CONST-SETUP-356 · Sales Invoice · transporter name

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `transporter_name` (Small Text) after `transporter_col_break`. Fetch `supplier_name` from `transporter` only while empty. Clear any conditional lock. In the field metadata, make it read-only, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Fetch `supplier_name` from `transporter` only while empty.

**Evidence** [custom_fields.py L2199–2199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2199-L2199) `<module>`; [custom_fields.py L1766–1779](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1766-L1779) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-357"></a>

### I-CONST-SETUP-357 · Sales Invoice · driver name

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `driver_name` (Small Text) after `mode_of_transport`. Fetch `full_name` from `driver` only while empty. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Fetch `full_name` from `driver` only while empty.

**Evidence** [custom_fields.py L2199–2199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2199-L2199) `<module>`; [custom_fields.py L1780–1792](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1780-L1792) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-358"></a>

### I-CONST-SETUP-358 · Sales Invoice · lr date

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `lr_date` (Date) after `driver_name`. Default the value to Today. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission and exclude it from copies.

**Evidence** [custom_fields.py L2199–2199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2199-L2199) `<module>`; [custom_fields.py L1793–1803](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1793-L1803) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-359"></a>

### I-CONST-SETUP-359 · Sales Invoice · distance

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `distance` (Int) after `vehicle_no`. Lock the field only when a waybill exists. In the field metadata, omit it from print, allow updates after submission and exclude it from copies. Enter kilometres with zero requesting portal distance where available.

**Conditions**

- Lock the field only when a waybill exists.

**Evidence** [custom_fields.py L2199–2199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2199-L2199) `<module>`; [custom_fields.py L1652–1662](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1652-L1662) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-360"></a>

### I-CONST-SETUP-360 · Sales Invoice · gst transporter id

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `gst_transporter_id` (Data) after `transporter`. Fetch `gst_transporter_id` from `transporter` only while empty. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Fetch `gst_transporter_id` from `transporter` only while empty.

**Evidence** [custom_fields.py L2199–2199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2199-L2199) `<module>`; [custom_fields.py L1663–1675](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1663-L1675) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---
