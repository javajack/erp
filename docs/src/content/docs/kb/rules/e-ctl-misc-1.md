---
title: "E-CTL-MISC: rules 004 to 123"
description: "Rule catalogue for Link queries, trends, item variants and other shared controllers, part 1 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 2 for [Link queries, trends, item variants and other shared controllers](/kb/trade/e-ctl-misc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-misc-004"></a>

### E-CTL-MISC-004 · Company restriction hooks for linked-company documents

`permission` · trigger `permission_query_conditions and has_permission hooks` · applies to Activity Cost, Asset Maintenance Log, Asset Shift Allocation, Bank Guarantee, Delivery Schedule Item, Packing Slip, Process Payment Reconciliation Log, Process Period Closing Voucher, Process Subscription, Project Update · confidence high

For these ten types both list filtering and single-record access are routed to the linked-company permission functions.

**Evidence** [hooks.py L358–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L358-L367) `<module>`; [hooks.py L379–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L379-L388) `<module>`; [linked_company_permission.py L50–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L50-L60) `get_permission_query_conditions`; [linked_company_permission.py L63–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L63-L75) `has_permission`

---

<a id="e-ctl-misc-005"></a>

### E-CTL-MISC-005 · Portal record access is decided by one shared check

`permission` · trigger `has_website_permission hook (frappe.has_website_permission)` · applies to Sales Order, Quotation, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Delivery Note, Timesheet · confidence high

The shared portal permission function of contacts is registered for Sales Order, Quotation, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Delivery Note and Timesheet; Issue has its own function. The framework first grants access when the record is flagged to ignore permissions, then lets a `has_website_permission` method on the record decide if it has one, and otherwise requires every registered hook function to return true; a type with no hook is refused.

**Edge cases**

- Request for Quotation is not registered, so the shared function is not reached for it through this hook.

**Evidence** [hooks.py L392–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L392-L403) `<module>`; [website_list_for_contact.py L319–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L319-L323) `has_website_permission`; [__init__.py L683–708](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L683-L708) `has_website_permission`

---

<a id="e-ctl-misc-006"></a>

### E-CTL-MISC-006 · Additional print settings hook names a missing function

`integration` · trigger `additional_print_settings hook` · applies to Print Settings · confidence high

The application hooks name an additional print settings method, `get_print_settings`, in the shared print settings file. That file defines no such function (its functions include `set_print_templates_for_item_table`), and no reader of the hook was found in the framework sources. The web form list hook formerly described here is covered by [E-CTL-MISC-149](/kb/rules/e-ctl-misc-2/#e-ctl-misc-149).

**Open questions**

- The print settings hook appears to be left over; not verified at run time.

**Evidence** [hooks.py L119–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L119-L119) `<module>`; [print_settings.py L5–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/print_settings.py#L5-L8) `set_print_templates_for_item_table`

---

<a id="e-ctl-misc-007"></a>

### E-CTL-MISC-007 · Fields of a portal transaction row

`report` · trigger `website list of transactions` · applies to Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Delivery Note, Quotation, Supplier Quotation, Request for Quotation, Material Request · confidence high

A portal list row copies from the document only `name`, `docstatus`, `status`, `modified`, `currency`, `grand_total`, `rounded_total` and `disable_rounded_total`, plus any extra web form columns ([E-CTL-MISC-159](/kb/rules/e-ctl-misc-2/#e-ctl-misc-159)). It then carries over the display values `indicator_color`, `indicator_title`, `status_percent`, `status_display` and `items_preview`. No other field of the document is put on the row.

**Evidence** [website_list_for_contact.py L15–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L15-L32) `<module>`; [website_list_for_contact.py L249–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L249-L259) `get_portal_row`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-008"></a>

### E-CTL-MISC-008 · Distinct error types for item variants

`validation` · trigger `variant validation and stock posting` · applies to Item, Item Attribute, Stock Ledger Entry · confidence high

Item variants use three refusal categories, each a subclass of the general validation error: a variant with the same attributes already exists (`ItemVariantExistsError`), an attribute value is invalid (`InvalidItemAttributeValueError`), and an item template is used where stock is held (`ItemTemplateCannotHaveStock`). The first is raised when a new attribute-based variant, or one whose attributes changed, is saved and another variant with the same attributes is found. The last is raised when a stock ledger entry is made for an item that has variants (`has_variants`).

**Refused when**

- Saving a variant whose attributes match another variant is refused and that variant is named.
- A stock ledger entry for an item with variants is refused.

**Evidence** [item_variant.py L17–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L17-L26) `<module>`; [stock_ledger_entry.py L352–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L352-L356) `StockLedgerEntry.validate_serial_batch_no_bundle`; [item.py L1219–1237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1219-L1237) `Item.validate_variant_attributes`

---

<a id="e-ctl-misc-009"></a>

### E-CTL-MISC-009 · Search inputs are sanitised before link queries run

`validation` · trigger `api: link search methods in the shared queries controller` · applies to all transactions · confidence high

Every link search method exposed by the shared queries controller is callable by signed-in users and passes through one input guard. A non-empty search field name containing any character that is not a word character is refused. The start and page length are converted to integers, with unusable values becoming zero. A non-empty document type name that does not exist yields an empty result.

**Refused when**

- A search field with a disallowed character is refused as an invalid search field.

**Evidence** [queries.py L28–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L28-L29) `<module>`; [__init__.py L1585–1598](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1585-L1598) `validate_and_sanitize_search_inputs`; [search.py L24–29](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/search.py#L24-L29) `sanitize_searchfield`; [schema.py L8–9](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/schema.py#L8-L9) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [__init__.py L438–445](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L438-L445) `whitelist`

---

<a id="e-ctl-misc-010"></a>

### E-CTL-MISC-010 · Find an existing variant from the Item form

`permission` · trigger `api:erpnext.controllers.item_variant.get_variant, called-by:validate_variant_attributes, called-by:create_multiple_variants, called-by:create_variant_doc_for_quick_entry` · applies to Item · confidence high

The externally callable method `get_variant` accepts only POST and first requires read permission on the template Item record. It then loads the template. It returns an existing variant for the given attribute values, or makes a manufacturer variant, and nothing when no variant matches.

**Refused when**

- The user may not read the template Item: the permission check refuses the call.

**Evidence** [item_variant.py L29–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L29-L48) `get_variant`; [item_variant.py L50–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L50-L60) `get_variant`; [item.py L1233–1233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1233-L1233) `Item.validate_variant_attributes`

---

<a id="e-ctl-misc-011"></a>

### E-CTL-MISC-011 · Lookup request: manufacturer path or attribute path

`validation` · trigger `called-by:get_variant` · applies to Item · confidence medium

When the template `variant_based_on` is Manufacturer and a `manufacturer` was passed, `get_variant` hands the request to the manufacturer variant routine and ignores the attribute arguments. Otherwise `args` given as text is parsed as JSON, and the request is refused when, after leaving out the key `use_template_image`, no attribute entry remains. The variant search then receives the unfiltered `args`, so a `use_template_image` key is searched as if it were an attribute: no item has such an attribute row and the number of keys no longer matches, so no existing variant is found.

**Refused when**

- No attribute entry other than `use_template_image` is supplied: the user is asked to specify at least one attribute.

**Edge cases**

- The Create Variant dialog of the Item form adds a `use_template_image` check box only when the template has an `image`, and sends all dialog values as `args`; for such a template the dialog therefore does not report an existing variant and goes on to build a new one (the duplicate is then caught when the new item is saved, [E-CTL-MISC-015](/kb/rules/e-ctl-misc-1/#e-ctl-misc-015)).
- A call without a manufacturer and without `args` is not handled and fails.

**Open questions**

- That the dialog sends an unticked check box as 0 was read from the client code and not run.

**Evidence** [item_variant.py L50–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L50-L60) `get_variant`; [item.js L1306–1312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L1306-L1312) `<module>`; [item.js L1320–1327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L1320-L1327) `<module>`; [product.py L121–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L121-L134) `get_item_codes_by_attributes`; [item_variant.py L348–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L348-L348) `find_variant`

---

<a id="e-ctl-misc-012"></a>

### E-CTL-MISC-012 · Manufacturer variant: reuse or create

`automation` · trigger `called-by:get_variant` · applies to Item · confidence high

For a manufacturer-based template, if a variant of the template already exists for the manufacturer and part number ([E-CTL-MISC-014](/kb/rules/e-ctl-misc-1/#e-ctl-misc-014)), that Item is loaded and returned unchanged. Otherwise a new Item is built by copying template fields to it ([E-CTL-MISC-034](/kb/rules/e-ctl-misc-1/#e-ctl-misc-034)). Its `item_code` is the template name, a spaced hyphen and the manufacturer, followed by another spaced hyphen and the part number when one is given. If an Item with that name already exists, a hyphen and a number are appended: one more than the highest number already used with this base (1 if none), increased further while the name is taken. The Item is saved with mandatory-field checks switched off.

**Porting notes**

- The save runs with the caller's own permissions; only the mandatory-field checks are skipped.
- The suffix is found by reading existing names without a lock, so two concurrent requests can compute the same code.

**Evidence** [item_variant.py L63–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L63-L81) `make_variant_based_on_manufacturer`; [naming.py L538–561](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L538-L561) `append_number_if_name_exists`

---

<a id="e-ctl-misc-013"></a>

### E-CTL-MISC-013 · Manufacturer variant: record the manufacturer part

`automation` · trigger `called-by:make_variant_based_on_manufacturer` · applies to Item, Item Manufacturer · confidence high

After saving a new manufacturer variant, an Item Manufacturer record with the item code, `manufacturer` and `manufacturer_part_no` is created unless one already exists for that item and manufacturer (the part number is not part of this test). It is saved ignoring permissions and mandatory checks, and the new variant is returned.

**Evidence** [item_variant.py L83–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L83-L96) `make_variant_based_on_manufacturer`

---

<a id="e-ctl-misc-014"></a>

### E-CTL-MISC-014 · Matching a manufacturer variant

`data-model` · trigger `called-by:make_variant_based_on_manufacturer` · applies to Item, Item Manufacturer · confidence high

An existing manufacturer variant is an Item whose `variant_of` equals the template and that has an Item Manufacturer row with the same manufacturer and the same part number, a missing part number on either side counting as empty text. At most one name is returned, with no defined preference.

**Evidence** [item_variant.py L99–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L99-L115) `get_manufacturer_variant`

---

<a id="e-ctl-misc-015"></a>

### E-CTL-MISC-015 · Which variant attribute values are checked and how

`validation` · trigger `called-by:validate_variant_attributes, called-by:create_variant_doc_for_quick_entry` · applies to Item · confidence high

`validate_item_variant_attributes` checks variant attribute values held in `args`; when `args` is empty it is built from the item attribute rows keyed by the lower-cased attribute name. An item given by name is loaded first. A value that is empty or otherwise false, including a numeric 0, is not checked. An attribute that is numeric on the template is checked against its range and increment ([E-CTL-MISC-017](/kb/rules/e-ctl-misc-1/#e-ctl-misc-017)); any other attribute must be one of its defined values, with the variant relaxation of that check switched on ([E-CTL-MISC-023](/kb/rules/e-ctl-misc-1/#e-ctl-misc-023)).

**Conditions**

- Item validation calls this only for a variant based on Item Attribute that is new or whose attributes changed, after dropping rows with a blank value and after refusing a duplicate variant.

**Evidence** [item_variant.py L118–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L118-L137) `validate_item_variant_attributes`; [item.py L1219–1240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1219-L1240) `Item.validate_variant_attributes`

---

<a id="e-ctl-misc-016"></a>

### E-CTL-MISC-016 · Numeric attribute value must be a number

`validation` · trigger `called-by:validate_item_variant_attributes, called-by:validate_exising_items` · applies to Item, Item Attribute · confidence high

A numeric attribute value is refused when, after removing commas from its text, it cannot be read as a decimal number. A configured `increment` of zero is also refused, before the range test.

**Refused when**

- The value is not a number: the user is told the value of the named attribute must be numeric for the item.
- The increment of the attribute is 0: the user is told it cannot be 0.

**Edge cases**

- The attribute definition check on Item Attribute applies the same test to every existing variant value.

**Evidence** [item_variant.py L140–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L140-L158) `validate_is_incremental`; [item_attribute.py L85–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L85-L87) `ItemAttribute.validate_exising_items`

---

<a id="e-ctl-misc-017"></a>

### E-CTL-MISC-017 · Numeric attribute range and increment test

`validation` · trigger `called-by:validate_item_variant_attributes, called-by:validate_exising_items` · applies to Item, Item Attribute · confidence high

A numeric attribute value must satisfy `from_range` &lt;= value &lt;= `to_range` and lie on an increment step counted from `from_range`. The remainder of (value minus `from_range`) modulo `increment` is rounded, using the system rounding method, to a precision equal to the longest text after the last decimal point of the value and of the increment with trailing zeros removed; it must then equal 0 or the increment itself. When a variant Item is validated, the limits are those on the template's attribute rows ([E-CTL-MISC-025](/kb/rules/e-ctl-misc-1/#e-ctl-misc-025)); when an Item Attribute is saved, every value held by any variant is tested against the limits of the attribute itself.

**Refused when**

- The value is outside the range or not on a step: the user is told the allowed range and increment for the item.

**Edge cases**

- For a number written without a decimal point, the precision rule takes the digits of the whole number (trailing zeros removed), not zero decimals.
- On saving a numeric Item Attribute, a variant row with an empty value is not skipped and is refused as not being a number.

**Formula**

remainder = round((value - from_range) mod increment, precision)

**Evidence** [item_variant.py L160–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L160-L174) `validate_is_incremental`; [item_attribute.py L85–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L85-L87) `ItemAttribute.validate_exising_items`; [data.py L1242–1248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1248) `rounded`

---

<a id="e-ctl-misc-018"></a>

### E-CTL-MISC-018 · Detecting renamed attribute values

`state` · trigger `called-by:update_variant_attribute_values` · applies to Item Attribute · confidence high

A value rename is detected by comparing each value row of the saved Item Attribute with the same row (by row name) before the save: when `attribute_value` differs, the old value maps to the new one. Nothing is reported for numeric attributes or when there is no earlier version. Added and deleted rows are not renames.

**Evidence** [item_variant.py L177–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L177-L193) `get_attribute_value_renames`

---

<a id="e-ctl-misc-019"></a>

### E-CTL-MISC-019 · Propagating renamed attribute values to variants

`automation` · trigger `called-by:ItemAttribute.on_update` · applies to Item Attribute, Item · confidence high

When values were renamed, one bulk update rewrites `attribute_value` on the Item Variant Attribute rows of this attribute that belong to items with a non-empty `variant_of` and hold one of the old values. All mappings are applied in the same statement, so swapped values do not chain. The request cache of attribute values is then cleared. Template rows are not touched.

**Porting notes**

- This is a direct database update: variant items are not re-validated or re-saved.

**Evidence** [item_variant.py L196–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L196-L221) `update_variant_attribute_values`; [item_attribute.py L49–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L49-L51) `ItemAttribute.on_update`

---

<a id="e-ctl-misc-020"></a>

### E-CTL-MISC-020 · Detecting renamed attribute abbreviations

`state` · trigger `called-by:update_variant_item_codes_for_abbr_renames` · applies to Item Attribute · confidence high

An abbreviation rename is detected per value row (matched by row name) when `abbr` differs from the version before save. The result maps the current `attribute_value` to the old abbreviation. Numeric attributes and new records report nothing.

**Evidence** [item_variant.py L224–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L224-L240) `get_attribute_abbr_renames`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-021"></a>

### E-CTL-MISC-021 · Renaming variants after an abbreviation change

`automation` · trigger `called-by:ItemAttribute.on_update` · applies to Item Attribute, Item · confidence high

After the value renames, when any abbreviation changed, every distinct item that has this attribute with one of the affected values is recomputed, passing the old abbreviations keyed by attribute and value so that only codes generated by the old pattern are changed. The selection does not itself require `variant_of`; an item without it is left alone by the rename step ([E-CTL-MISC-022](/kb/rules/e-ctl-misc-1/#e-ctl-misc-022)).

**Evidence** [item_variant.py L243–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L243-L261) `update_variant_item_codes_for_abbr_renames`; [item_attribute.py L49–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L49-L51) `ItemAttribute.on_update`; [item_variant.py L268–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L268-L269) `rename_variant_item_code`

---

<a id="e-ctl-misc-022"></a>

### E-CTL-MISC-022 · Rebuilding a variant item code

`naming` · trigger `called-by:update_variant_item_codes_for_abbr_renames` · applies to Item · confidence high

An item without `variant_of` is left alone. When old abbreviations are supplied and the current `item_code` differs from the code those abbreviations would give ([E-CTL-MISC-039](/kb/rules/e-ctl-misc-1/#e-ctl-misc-039)), the item was named differently and is skipped. Otherwise a new code and name are generated from the template; when no code results or it equals the current one, nothing changes, not even `item_name`. Else the Item is renamed from its `item_code` to the new code, and `item_name` is then written directly with the generated name when that differs from the name the item had, even if it had been edited by hand. The rename is an ordinary one: it needs write permission on the item, is refused when another Item already has the new code, rewrites link fields that point to the item, and sets `item_code` to the new name. A refusal propagates and fails the Item Attribute save that triggered it.

**Refused when**

- Another Item already has the generated code: the rename is refused.
- The user lacks write permission on the variant Item: the rename is refused.

**Evidence** [item_variant.py L264–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L264-L286) `rename_variant_item_code`; [rename_doc.py L371–379](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L371-L379) `validate_rename`; [rename_doc.py L176–182](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/rename_doc.py#L176-L182) `rename_doc`; [item.py L769–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L769-L769) `Item.after_rename`

---

<a id="e-ctl-misc-023"></a>

### E-CTL-MISC-023 · Attribute value must be defined

`validation` · trigger `called-by:validate_item_variant_attributes, called-by:validate_exising_items` · applies to Item, Item Attribute · confidence high

A value passes when it is in the list of defined values. It also passes, on a variant check, when Item Variant Settings `allow_rename_attribute_value` is on. A variant check that fails is refused as an invalid value for that attribute and item.

**Settings**

- Item Variant Settings `allow_rename_attribute_value` lets variants keep values that are not in the list.

**Refused when**

- On a variant check the value is not defined and renaming is not allowed: the user is told it is not a valid value of the attribute for the item.

**Evidence** [item_variant.py L289–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L289-L303) `validate_item_attribute_value`

---

<a id="e-ctl-misc-024"></a>

### E-CTL-MISC-024 · Removing an attribute value that variants use

`validation` · trigger `called-by:ItemAttribute.on_update` · applies to Item Attribute · confidence high

When an Item Attribute is saved, each variant still holding a value that was removed from the list is checked with the variant relaxation off, so the removal is refused. The message says the value cannot be removed as it is assigned when `allow_rename_attribute_value` is on; when off it says the value is already assigned and tells the user to enable that setting.

**Refused when**

- A removed value is in use and the setting is on: the user is told it cannot be removed because an item uses it.
- A removed value is in use and the setting is off: the user is told it is already assigned and how to allow the edit.

**Edge cases**

- Renaming has already moved variant values to the new text before this check runs, so a pure rename is not seen as a removal.

**Evidence** [item_variant.py L305–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L305-L317) `validate_item_attribute_value`; [item_attribute.py L80–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L80-L91) `ItemAttribute.validate_exising_items`; [item_attribute.py L49–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L49-L52) `ItemAttribute.on_update`

---

<a id="e-ctl-misc-025"></a>

### E-CTL-MISC-025 · Cached lists of defined values and numeric ranges

`data-model` · trigger `called-by:validate_item_variant_attributes` · applies to Item, Item Attribute Value · confidence high

The defined values of all Item Attributes are read once per request from every Item Attribute Value row, grouped by lower-cased attribute name, without filters or permission checks. Reading them also empties the numeric cache. Numeric range data is then read once per template from its Item Variant Attribute rows with `numeric_values` equal to 1 (`from_range`, `to_range`, `increment`), keyed by lower-cased attribute name. Saving an Item Attribute, and propagating renamed values, reset the value cache, so that both caches are rebuilt on next use.

**Edge cases**

- When there are no attribute values at all, the empty result counts as not cached and is read again on every call.

**Porting notes**

- The cache lives in request flags; a port must invalidate it when attribute definitions change within the same request.

**Evidence** [item_variant.py L320–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L320-L339) `get_attribute_values`; [item_attribute.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L44-L44) `ItemAttribute.validate`; [item_variant.py L221–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L221-L221) `update_variant_attribute_values`

---

<a id="e-ctl-misc-026"></a>

### E-CTL-MISC-026 · Exact variant match

`data-model` · trigger `called-by:get_variant` · applies to Item · confidence high

An existing variant matches a request when it is among the candidate items of the template for the requested attributes ([E-CTL-MISC-027](/kb/rules/e-ctl-misc-1/#e-ctl-misc-027)), is not the excluded item code, has exactly as many attribute rows as there are requested entries, and every requested entry has a row whose attribute equals the translated attribute name and whose value equals the requested value as text. The first matching item is returned and the candidate order is undefined; with no match the result is empty. Disabled variants are not excluded.

**Edge cases**

- The candidate search uses the attribute name as sent while the row comparison uses its translation, so for a user whose language translates an attribute name the two can disagree and no match is found.

**Evidence** [item_variant.py L342–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L342-L361) `find_variant`

---

<a id="e-ctl-misc-027"></a>

### E-CTL-MISC-027 · Candidate variants by attribute values

`data-model` · trigger `called-by:find_variant` · applies to Item · confidence high

Candidates are found per requested attribute as the items (limited to `variant_of` the template) having a variant attribute row with that attribute and one of the given values; a single value is treated as a list of one and an attribute with an empty list is ignored. The result is the intersection of these sets.

**Edge cases**

- If every attribute has an empty list there is nothing to intersect and the call fails.

**Evidence** [product.py L118–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L118-L174) `get_item_codes_by_attributes`; [item_variant.py L343–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L343-L343) `find_variant`

---

<a id="e-ctl-misc-028"></a>

### E-CTL-MISC-028 · Preview a new attribute variant

`permission` · trigger `api:erpnext.controllers.item_variant.create_variant, called-by:create_multiple_variants` · applies to Item · confidence high

`create_variant` requires create permission on Item and read permission on the template record. It builds an unsaved Item with `variant_based_on` set to Item Attribute, adding one attribute row, in template order, for each template attribute for which `args` (translated or raw attribute name) holds a non-empty, non-zero value.

**Refused when**

- The user may not create items: refused.
- The user may not read the template Item: refused.

**Edge cases**

- Unlike `enqueue_multiple_variant_creation` and `get_variant`, the method is not limited to POST. It does not check the attribute values itself.

**Evidence** [item_variant.py L364–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L364-L385) `create_variant`; [item_variant.py L29–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L29-L30) `get_variant`; [item_variant.py L396–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L396-L397) `enqueue_multiple_variant_creation`

---

<a id="e-ctl-misc-029"></a>

### E-CTL-MISC-029 · Fields, image and code of a previewed variant

`defaulting` · trigger `called-by:create_variant` · applies to Item · confidence high

`create_variant` parses `args` given as text as JSON and `use_template_image` as a JSON value, adds the attribute rows ([E-CTL-MISC-028](/kb/rules/e-ctl-misc-1/#e-ctl-misc-028)), copies template fields onto the variant ([E-CTL-MISC-034](/kb/rules/e-ctl-misc-1/#e-ctl-misc-034)), then, when `use_template_image` is true and the template has an `image`, sets that image, generates the item code and name from the template ([E-CTL-MISC-038](/kb/rules/e-ctl-misc-1/#e-ctl-misc-038)) and returns the document without saving it. It does not check that the source item is a template or that the values are defined; those checks happen when the variant is validated on save. The Item form calls it after its Create Variant dialog found no existing variant.

**Evidence** [item_variant.py L371–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L371-L393) `create_variant`; [item.js L1347–1355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L1347-L1355) `<module>`

---

<a id="e-ctl-misc-030"></a>

### E-CTL-MISC-030 · Bulk variant creation request limits

`validation` · trigger `api:erpnext.controllers.item_variant.enqueue_multiple_variant_creation` · applies to Item · confidence high

The POST-only method requires create permission on Item. Attributes with no selected value are dropped, and the request is refused if none remain. The number of combinations is the product of the selected value counts; 600 or more is refused, although the message states a maximum of 500.

**Refused when**

- No attribute value is selected.
- The combination count is 600 or more.

**Edge cases**

- This method does not check read permission on the template itself; that happens later, when each combination is looked up and built ([E-CTL-MISC-010](/kb/rules/e-ctl-misc-1/#e-ctl-misc-010), [E-CTL-MISC-028](/kb/rules/e-ctl-misc-1/#e-ctl-misc-028)).
- The emptied attributes are removed only for counting; the original `args` are passed on and filtered again during creation.

**Evidence** [item_variant.py L396–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L396-L414) `enqueue_multiple_variant_creation`; [item_variant.py L415–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L415-L424) `enqueue_multiple_variant_creation`; [item_variant.py L432–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L432-L439) `create_multiple_variants`

---

<a id="e-ctl-misc-031"></a>

### E-CTL-MISC-031 · Bulk variant creation: immediate or queued

`automation` · trigger `api:erpnext.controllers.item_variant.enqueue_multiple_variant_creation` · applies to Item · confidence high

Bulk creation first drops attributes without values, refuses an empty selection, and refuses 600 or more combinations ([E-CTL-MISC-030](/kb/rules/e-ctl-misc-1/#e-ctl-misc-030) covers these entry checks and the permission). Fewer than 10 combinations are created at once and the number created is returned. From 10 upward the creation is put on the background queue (run inline in tests) and the text queued is returned. The original `args` and the parsed `use_template_image` are passed on.

**Refused when**

- No attribute has a selected value: the user is asked to select at least one.
- 600 or more combinations are selected: the run is refused (the message speaks of 500).

**Evidence** [item_variant.py L415–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L415-L425) `enqueue_multiple_variant_creation`; [item_variant.py L405–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L405-L413) `enqueue_multiple_variant_creation`

---

<a id="e-ctl-misc-032"></a>

### E-CTL-MISC-032 · Creating all missing combinations

`automation` · trigger `called-by:enqueue_multiple_variant_creation` · applies to Item · confidence high

`create_multiple_variants` drops attributes without values, forms every combination of the selected values ([E-CTL-MISC-033](/kb/rules/e-ctl-misc-1/#e-ctl-misc-033)) and, for each combination for which no matching variant exists, builds the variant ([E-CTL-MISC-028](/kb/rules/e-ctl-misc-1/#e-ctl-misc-028), [E-CTL-MISC-029](/kb/rules/e-ctl-misc-1/#e-ctl-misc-029)), sets the template image when requested and present, and saves it. The save runs the full Item validation. The number of newly saved variants is returned; existing combinations are skipped without a message.

**Refused when**

- A variant that fails validation on save stops the run with that error; no combination after it is processed.

**Porting notes**

- Saves are made one by one with the job user permissions; a failure part way depends on the transaction handling of the job runner.

**Evidence** [item_variant.py L428–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L428-L445) `create_multiple_variants`

---

<a id="e-ctl-misc-033"></a>

### E-CTL-MISC-033 · Cartesian product of selected values

`data-model` · trigger `called-by:create_multiple_variants` · applies to Item · confidence high

Attributes with empty value lists are ignored and an empty input gives an empty result. Otherwise every combination of one value per attribute is produced; the values of the first attribute vary slowest and those of the last attribute fastest.

**Evidence** [item_variant.py L448–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L448-L500) `generate_keyed_value_combinations`

**Tests cited** `TestItemVariant.test_generate_keyed_value_combinations_ignores_empty_attributes`

---

<a id="e-ctl-misc-034"></a>

### E-CTL-MISC-034 · Which template fields are copied to a variant

`defaulting` · trigger `called-by:create_variant, called-by:make_variant_based_on_manufacturer, called-by:update_variants` · applies to Item, Variant Field · confidence high

Every template field that is mandatory in the Item definition, or is listed in Variant Field (`variant_based_on` always counts as listed), and is not excluded ([E-CTL-MISC-035](/kb/rules/e-ctl-misc-1/#e-ctl-misc-035)), is copied to the variant, child tables included. The variant `variant_of` is set to the template name and then the description is composed ([E-CTL-MISC-037](/kb/rules/e-ctl-misc-1/#e-ctl-misc-037)). Item Variant Settings does not allow `barcodes`, `attributes`, `has_variants` or `variant_of` to be listed as fields to copy.

**Evidence** [item_variant.py L503–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L503-L515) `copy_attributes_to_variant`; [item.py L1919–1924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1919-L1924) `update_variants`; [item_variant_settings.py L27–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.py#L27-L32) `ItemVariantSettings`; [item_variant_settings.py L71–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.py#L71-L75) `ItemVariantSettings.validate`

**Tests cited** `TestItemVariant.test_tables_in_template_copied_to_variant`

---

<a id="e-ctl-misc-035"></a>

### E-CTL-MISC-035 · Fields never copied to a variant

`defaulting` · trigger `called-by:copy_attributes_to_variant` · applies to Item · confidence high

Never copied: `naming_series`, `item_code`, `item_name`, `published_in_website`, `opening_stock`, `variant_of` and `valuation_rate`. Manufacturer-based templates also keep `manufacturer` and `manufacturer_part_no` uncopied. For an already saved variant, when Item Variant Settings `allow_different_uom` is on, `stock_uom`, `uoms`, `sales_uom` and `purchase_uom` are not copied.

**Settings**

- Item Variant Settings `allow_different_uom` protects the unit fields of saved variants.

**Evidence** [item_variant.py L518–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L518-L536) `get_fields_excluded_from_variant_copy`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-036"></a>

### E-CTL-MISC-036 · Copying one field

`defaulting` · trigger `called-by:copy_attributes_to_variant` · applies to Item · confidence high

A field already equal on template and variant is left untouched. A plain field takes the template value. A table field is emptied and refilled with deep copies of the template rows with their row names cleared.

**Evidence** [item_variant.py L539–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L539-L552) `copy_field_to_variant`

---

<a id="e-ctl-misc-037"></a>

### E-CTL-MISC-037 · Variant description

`defaulting` · trigger `called-by:copy_attributes_to_variant` · applies to Item · confidence high

When `description` is not among the listed fields, an empty variant description is set to empty text and nothing else changes. When it is listed, and the template `variant_based_on` is Item Attribute and the variant has attribute rows, a text made of the template description followed by one block per attribute (attribute name, colon, value) replaces the variant description unless the description already contains that text. In every other case the description is left as the field copy set it.

**Edge cases**

- Because the field copy first overwrites the variant description with the template description, a variant description edited by hand is lost when template fields are copied again.

**Evidence** [item_variant.py L555–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L555-L569) `set_variant_description`; [item_variant.py L540–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L540-L544) `copy_field_to_variant`

---

<a id="e-ctl-misc-038"></a>

### E-CTL-MISC-038 · Variant item code and name from abbreviations

`naming` · trigger `called-by:create_variant, called-by:Item.autoname, called-by:rename_variant_item_code` · applies to Item · confidence high

An existing `item_code` is kept. Otherwise, when any abbreviation is found, the code is the template item code followed by the abbreviations joined with hyphens, and the name is the template item name followed by the same suffix. With no abbreviation both stay unset. On insert under naming by Naming Series, a variant without `item_code` gets its code this way with `variant_of`, the template record name, as the template code and the template `item_name` as the template name.

**Conditions**

- Item naming calls this for a variant without a code only when the default `item_naming_by` is Naming Series.

**Evidence** [item_variant.py L572–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L572-L579) `make_variant_item_code`; [item.py L174–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L174-L178) `Item.autoname`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-039"></a>

### E-CTL-MISC-039 · Code implied by old abbreviations

`naming` · trigger `called-by:rename_variant_item_code` · applies to Item · confidence high

The code a variant would have had under earlier abbreviations is the template item code plus the hyphen-joined abbreviations with the overrides applied, and is null when there is no abbreviation.

**Evidence** [item_variant.py L582–584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L582-L584) `get_variant_code`

---

<a id="e-ctl-misc-040"></a>

### E-CTL-MISC-040 · Abbreviation per attribute row

`naming` · trigger `called-by:make_variant_item_code, called-by:get_variant_code` · applies to Item, Item Attribute · confidence high

For each attribute row in row order, a non-empty override for the attribute and value text wins. Otherwise the attribute definition is looked up; rows with no result are omitted. A numeric attribute contributes the value itself as text, any other contributes the value abbreviation.

**Evidence** [item_variant.py L587–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L587-L602) `get_variant_abbreviations`

---

<a id="e-ctl-misc-041"></a>

### E-CTL-MISC-041 · Abbreviation lookup

`data-model` · trigger `called-by:get_variant_abbreviations` · applies to Item Attribute, Item Attribute Value · confidence high

The lookup joins Item Attribute to its values and keeps rows of the named attribute where the value equals the row value as text, or the attribute is numeric (`numeric_values` equal to 1). The first row supplies `numeric_values` and `abbr`.

**Evidence** [item_variant.py L605–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L605-L621) `get_attribute_abbreviation`

---

<a id="e-ctl-misc-042"></a>

### E-CTL-MISC-042 · Quick-entry variant document

`integration` · trigger `api:erpnext.controllers.item_variant.create_variant_doc_for_quick_entry` · applies to Item · confidence high

The method requires read permission on the template and parses `args` as JSON. For a manufacturer-based template the parsed keys are passed to the variant lookup as named arguments and the result is returned as a dictionary. Otherwise an existing match is returned by name; if none, an unsaved variant is built, named by its item code, its attribute values are validated and it is returned unsaved.

**Refused when**

- The user may not read the template Item: refused.

**Edge cases**

- For a manufacturer-based template with no matching variant, the lookup creates and saves a new Item ([E-CTL-MISC-012](/kb/rules/e-ctl-misc-1/#e-ctl-misc-012)), so this call writes data although the attribute path returns an unsaved draft.
- An existing attribute match is returned as a bare name, while the other outcomes return the whole document as a dictionary.
- Keys passed for a manufacturer-based template without a manufacturer fall through to the attribute path without `args` and fail.

**Open questions**

- No client call of this method was found in the sources.

**Evidence** [item_variant.py L624–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L624-L641) `create_variant_doc_for_quick_entry`; [item_variant.py L50–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L50-L56) `get_variant`; [item_variant.py L71–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L71-L82) `make_variant_based_on_manufacturer`

---

<a id="e-ctl-misc-043"></a>

### E-CTL-MISC-043 · Documents that get a company through their links

`permission` · trigger `hooks: permission_query_conditions and has_permission` · applies to Activity Cost, Asset Maintenance Log, Asset Shift Allocation, Bank Guarantee, Delivery Schedule Item, Packing Slip, Process Payment Reconciliation Log, Process Period Closing Voucher, Process Subscription, Project Update · confidence high

Some document types have no company field of their own, so company user restrictions are derived from the records they link to. Activity Cost uses `employee` (Employee); Asset Maintenance Log `asset_maintenance` (Asset Maintenance); Asset Shift Allocation `asset` (Asset); Delivery Schedule Item `sales_order` (Sales Order); Packing Slip `delivery_note` (Delivery Note); Process Payment Reconciliation Log `process_pr` (Process Payment Reconciliation); Process Period Closing Voucher `parent_pcv` (Period Closing Voucher); Process Subscription `subscription` (Subscription); and Project Update `project` (Project). Bank Guarantee combines `bank_account` (Bank Account), `account` (Account), `project` (Project) and `reference_docname`, the last only when `reference_doctype` is Sales Order or Purchase Order. Both the list filter and the single-record check are wired for these ten types (see [E-CTL-MISC-044](/kb/rules/e-ctl-misc-1/#e-ctl-misc-044), [E-CTL-MISC-047](/kb/rules/e-ctl-misc-1/#e-ctl-misc-047) and [E-CTL-MISC-048](/kb/rules/e-ctl-misc-1/#e-ctl-misc-048)).

**Evidence** [linked_company_permission.py L27–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L27-L44) `<module>`; [hooks.py L358–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L358-L367) `<module>`; [hooks.py L379–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L379-L388) `<module>`

**Tests cited** `TestLinkedCompanyPermission.test_company_links_point_to_company_documents`

---

<a id="e-ctl-misc-044"></a>

### E-CTL-MISC-044 · List filter for company-linked documents

`permission` · trigger `hooks: permission_query_conditions` · applies to Activity Cost, Asset Maintenance Log, Asset Shift Allocation, Bank Guarantee, Delivery Schedule Item, Packing Slip, Process Payment Reconciliation Log, Process Period Closing Voucher, Process Subscription, Project Update · confidence high

When the document type is mapped and the user is restricted to some companies, lists show only records for which every mapped link passes. Unmapped types or unrestricted users get no extra condition.

**Evidence** [linked_company_permission.py L50–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L50-L60) `get_permission_query_conditions`

**Tests cited** `TestLinkedCompanyPermission.test_list_hides_other_company_records`

---

<a id="e-ctl-misc-045"></a>

### E-CTL-MISC-045 · When a user counts as company restricted

`permission` · trigger `called-by:linked company permission` · applies to Activity Cost, Asset Maintenance Log, Asset Shift Allocation, Bank Guarantee, Delivery Schedule Item, Packing Slip, Process Payment Reconciliation Log, Process Period Closing Voucher, Process Subscription, Project Update · confidence high

The allowed companies of a user are the Company user permissions that apply to the given document type: those without `applicable_for` or whose `applicable_for` is that type. Company is read for the given user, else the session user. With no Company user permission, or none applying to the type, there is no restriction. Administrator and Guest have no user permissions and are never restricted. A permission on a parent company also covers its descendant companies unless `hide_descendants` is set.

**Evidence** [company_restriction.py L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L69) `get_allowed_companies`; [linked_company_permission.py L55–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L55-L57) `get_permission_query_conditions`; [permissions.py L819–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L819-L825) `filter_allowed_docs_for_doctype`; [user_permission.py L100–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L100-L101) `get_user_permissions`; [user_permission.py L139–143](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L139-L143) `get_user_permissions`

---

<a id="e-ctl-misc-046"></a>

### E-CTL-MISC-046 · Condition for one company link

`permission` · trigger `called-by:get_permission_query_conditions` · applies to Activity Cost, Asset Maintenance Log, Asset Shift Allocation, Bank Guarantee, Delivery Schedule Item, Packing Slip, Process Payment Reconciliation Log, Process Period Closing Voucher, Process Subscription, Project Update · confidence high

One link passes when the link field is empty, or does not name a linked record whose non-empty `company` is outside the allowed companies. A linked record without company is visible to everyone. For a dynamic link the test applies only when the type field names that document type.

**Evidence** [linked_company_permission.py L100–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L100-L110) `get_link_criterion`

---

<a id="e-ctl-misc-047"></a>

### E-CTL-MISC-047 · Single record check for company-linked documents

`permission` · trigger `hooks: has_permission` · applies to Activity Cost, Asset Maintenance Log, Asset Shift Allocation, Bank Guarantee, Delivery Schedule Item, Packing Slip, Process Payment Reconciliation Log, Process Period Closing Voucher, Process Subscription, Project Update · confidence high

Access to a record is denied when any of its linked records belongs to a company outside the allowed set. It is allowed for unmapped types, unrestricted users, and links whose record has no company. The permission type `ptype` only decides whether stored values are checked as well ([E-CTL-MISC-048](/kb/rules/e-ctl-misc-1/#e-ctl-misc-048)).

**Evidence** [linked_company_permission.py L63–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L63-L75) `has_permission`; [linked_company_permission.py L95–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L95-L97) `is_other_company`

**Tests cited** `TestLinkedCompanyPermission.test_read_is_refused_for_other_company_record`, `TestLinkedCompanyPermission.test_create_is_refused_for_other_company_document`

---

<a id="e-ctl-misc-048"></a>

### E-CTL-MISC-048 · Stored links are checked on write, submit and cancel

`permission` · trigger `called-by:has_permission` · applies to Activity Cost, Asset Maintenance Log, Asset Shift Allocation, Bank Guarantee, Delivery Schedule Item, Packing Slip, Process Payment Reconciliation Log, Process Period Closing Voucher, Process Subscription, Project Update · confidence high

The links checked are those on the document in hand. For the permission types write, submit and cancel on a saved record the stored values of the link fields are checked too, so a user cannot take over another company record by repointing it. A dynamic link is followed only when its type field equals the mapped type, and empty links are skipped.

**Evidence** [linked_company_permission.py L78–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L78-L92) `get_linked_documents`; [linked_company_permission.py L47–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L47-L47) `<module>`

**Tests cited** `TestLinkedCompanyPermission.test_relinking_other_company_record_is_refused`

---

<a id="e-ctl-misc-049"></a>

### E-CTL-MISC-049 · Quantities already in the document being filled

`calculation` · trigger `called-by:get_mapped document mappers` · applies to Purchase Invoice, Purchase Order, Supplier Quotation, Quotation, Sales Order, Delivery Note, Material Request, Purchase Receipt · confidence high

`get_qty_already_mapped` tells a Get Items From mapper what the unsaved target document (object or JSON text) already holds: for each item row with a value in the reference field, the row quantity, coerced to a number with missing or unreadable values as 0, is added under that source row. The quantity field is `qty` unless the caller names another. A source row appears in the result even when its quantity is 0, so that mappers can skip rows already present. No target or no items gives an empty map.

**Edge cases**

- Callers and their reference fields: purchase receipt from purchase order (`purchase_order_item`), purchase invoice from purchase order (`po_detail`), purchase order from supplier quotation (`supplier_quotation_item`), purchase receipt from purchase invoice (`purchase_invoice_item`), purchase order from material request (`material_request_item`, quantity `stock_qty`), sales invoice from delivery note (`dn_detail`), purchase invoice from purchase receipt (`pr_detail`), delivery note and sales invoice from sales order (`so_detail`), sales order from quotation (`quotation_item`, quantity `stock_qty`).

**Formula**

mapped[source row] = sum of qty of target rows referencing it

**Evidence** [mapper.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/mapper.py#L8-L25) `get_qty_already_mapped`; [purchase_order.py L907–907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L907-L907) `make_purchase_receipt`; [purchase_order.py L1003–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1003-L1003) `get_mapped_purchase_invoice`; [supplier_quotation.py L284–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L284-L284) `make_purchase_order`; [purchase_invoice.py L2455–2455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2455-L2455) `make_purchase_receipt`; [material_request.py L824–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L824-L824) `make_purchase_order`; [delivery_note.py L1553–1553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1553-L1553) `make_sales_invoice`; [purchase_receipt.py L1878–1878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1878-L1878) `make_purchase_invoice`; [sales_order.py L1495–1495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1495-L1495) `make_delivery_note`; [sales_order.py L1678–1678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1678-L1678) `make_sales_invoice`; [quotation.py L451–451](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L451-L451) `_make_sales_order`

**Tests cited** `TestMapper.test_get_items_from_is_idempotent`

---

<a id="e-ctl-misc-050"></a>

### E-CTL-MISC-050 · Print layout of item tables

`report` · trigger `before_print` · applies to all transactions with items · confidence high

This runs before print for every transaction built on the accounts controller. Before printing, a document gets the item table print template and special cell templates for quantity and serial and batch bundles (also for packed and supplied items), and the compact field set `description`, `qty`, `rate`, `amount`. When the print setting `compact_item_print` is on, a combined description template is used and the column filter is installed.

**Settings**

- `compact_item_print` in the print settings switches the compact layout.

**Evidence** [print_settings.py L5–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/print_settings.py#L5-L29) `set_print_templates_for_item_table`; [accounts_controller.py L888–913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L888-L913) `AccountsController.before_print`

---

<a id="e-ctl-misc-051"></a>

### E-CTL-MISC-051 · Print layout of totals and taxes

`report` · trigger `before_print` · applies to all transactions with taxes · confidence high

The totals print template is set and inclusive-tax display is flagged from the document. Unless Accounts Settings `show_taxes_as_table_in_print` is on, the taxes are printed with the custom taxes template.

**Settings**

- Accounts Settings `show_taxes_as_table_in_print` keeps the standard tax table.

**Evidence** [print_settings.py L32–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/print_settings.py#L32-L45) `set_print_templates_for_taxes`; [accounts_controller.py L2046–2047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2046-L2047) `AccountsController.should_show_taxes_as_table_in_print`; [accounts_controller.py L912–913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L912-L913) `AccountsController.before_print`

---

<a id="e-ctl-misc-052"></a>

### E-CTL-MISC-052 · When inclusive tax is shown in print

`report` · trigger `called-by:set_print_templates_for_taxes` · applies to all transactions with taxes · confidence high

Inclusive tax is shown only when Accounts Settings `show_inclusive_tax_in_print` is on and at least one tax row of the document has `included_in_print_rate` equal to 1.

**Evidence** [accounts_controller.py L2036–2044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2036-L2044) `AccountsController.is_inclusive_tax`; [print_settings.py L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/print_settings.py#L33-L33) `set_print_templates_for_taxes`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-053"></a>

### E-CTL-MISC-053 · Columns kept in compact item print

`report` · trigger `before_print` · applies to all transactions with items · confidence high

In compact mode the displayed columns are the given columns minus the compact fields and minus `image`, `item_code` and `item_name`, keeping their order.

**Evidence** [print_settings.py L48–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/print_settings.py#L48-L54) `format_columns`

---

<a id="e-ctl-misc-054"></a>

### E-CTL-MISC-054 · Employee picker

`report` · trigger `api:erpnext.controllers.queries.employee_query` · applies to Employee · confidence high

The employee picker lists Employees whose `status` is Active or Suspended and `docstatus` below 2, matching the text on the search field, on `name`, `employee_name` or any other search or title field, with the caller's filters. Results are ordered by the position of the text in `name` (percent signs removed from the text), then in `employee_name`, then `idx` descending, name and employee name, and paged by start and page length. Each row holds name, employee name and the search and title fields of Employee ([E-CTL-MISC-104](/kb/rules/e-ctl-misc-1/#e-ctl-misc-104)).

**Evidence** [queries.py L53–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L53-L73) `employee_query`

**Tests cited** `TestQueries.test_employee_query`

---

<a id="e-ctl-misc-055"></a>

### E-CTL-MISC-055 · Employee picker record restrictions

`permission` · trigger `api:erpnext.controllers.queries.employee_query` · applies to Employee · confidence high

Record-level user permissions are applied, except when the request flag `ignore_user_permissions_for_doctype` names Employee and the user has permission on the type (select permission when the user only has select, else read); then they are skipped.

**Evidence** [queries.py L41–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L41-L51) `employee_query`

**Tests cited** `TestQueries.test_employee_query_with_user_permissions`

---

<a id="e-ctl-misc-056"></a>

### E-CTL-MISC-056 · Whether a form field may ignore user permissions for a party

`permission` · trigger `called-by:payment entry party lookups` · applies to Payment Entry · confidence high

`has_ignored_field` is true when the referring document type has a field marked to ignore user permissions that is a Link to the given type, or a Dynamic Link whose possible types include it or include DocType. Payment Entry uses it in two lookups. When it is true, permission is checked on the party type only, without naming the party record; when it is false, the check names the party, so the user's record restrictions apply. The outstanding documents lookup checks `read` permission. The party details lookup (`get_party_details`) checks `select` permission when the user has only select permission on the party type, and `read` permission otherwise.

**Conditions**

- The outstanding documents lookup checks only when both `party_type` and `party` are given, and does nothing at all for the party type Member.

**Refused when**

- The user lacks the required permission on the party type, or on the named party when the field does not ignore user permissions: the lookup is refused with a permission error.

**Evidence** [queries.py L77–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L77-L93) `has_ignored_field`; [payment_entry.py L2541–2548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2541-L2548) `_get_outstanding_reference_documents`; [payment_entry.py L2961–2970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2961-L2970) `get_party_details`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-ctl-misc-057"></a>

### E-CTL-MISC-057 · Lead picker

`report` · trigger `api:erpnext.controllers.queries.lead_query` · applies to Lead · confidence high

Lists leads with `docstatus` below 2 whose `status` is not Converted, matching the text on the search field, `lead_name`, `company_name` or any search field, under record permissions. Ordering is by text position in name, lead name and company name, then `idx` descending, then name and lead name, paged. Filters passed by the caller are ignored. Rows hold name, lead name, company name and the other search and title fields.

**Evidence** [queries.py L99–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L99-L130) `lead_query`

---

<a id="e-ctl-misc-058"></a>

### E-CTL-MISC-058 · Tax account picker

`report` · trigger `api:erpnext.controllers.queries.tax_account_query` · applies to Account · confidence high

Lists non-group accounts of the company that are not cancelled, whose `disabled` equals the filter value (0 by default) and whose currency is the company currency or empty, matching the text on the search field, under record permissions, ordered by `idx` descending then name, paged.

**Evidence** [queries.py L139–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L139-L170) `tax_account_query.get_accounts`

---

<a id="e-ctl-misc-059"></a>

### E-CTL-MISC-059 · Tax account type fallback

`report` · trigger `api:erpnext.controllers.queries.tax_account_query` · applies to Account · confidence high

The tax account picker first limits the accounts to the requested `account_type` list; when that returns no row, it runs the same query without the account type condition. Without an `account_type` filter the first query matches nothing, so the second one answers.

**Edge cases**

- The fallback is decided per page: asking for a page beyond the last typed match returns accounts of any type at that offset.

**Evidence** [queries.py L135–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L135-L177) `tax_account_query`

---

<a id="e-ctl-misc-060"></a>

### E-CTL-MISC-060 · Party picker input rules

`validation` · trigger `api:erpnext.controllers.queries.party_query` · applies to Customer, Supplier · confidence high

The picker serves only Customer and Supplier, and its filters must be a dictionary; missing filters are treated as empty. A `company` filter is taken out and handled as a company restriction.

**Refused when**

- The document type is not Customer or Supplier.
- The filters are not a dictionary.

**Evidence** [queries.py L190–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L190-L198) `party_query`

---

<a id="e-ctl-misc-061"></a>

### E-CTL-MISC-061 · Party picker results

`report` · trigger `api:erpnext.controllers.queries.party_query` · applies to Customer, Supplier · confidence high

The party picker returns records under the user's read permission with `docstatus` below 2 whose search field, name, party name or other search or title field contains the text. They are ordered by the case-insensitive position of the text (percent signs removed) in the name, then in the party name, then `idx` descending, name and party name, and paged. With a company, only parties open to that company are kept ([E-CTL-MISC-062](/kb/rules/e-ctl-misc-1/#e-ctl-misc-062)). The query itself does not exclude disabled parties; the standard form query sends `disabled` 0 with the document's company as filters.

**Evidence** [queries.py L199–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L199-L236) `party_query`; [queries.js L15–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/queries.js#L15-L20) `<module>`

---

<a id="e-ctl-misc-062"></a>

### E-CTL-MISC-062 · Company restriction of master records

`permission` · trigger `called-by:party_query, called-by:item_query` · applies to Customer, Supplier, Item · confidence high

A master is open to a company when its `restrict_to_companies` is 0 or one of its `allowed_companies` rows names the company.

**Evidence** [company_restriction.py L110–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L110-L123) `get_restriction_criterion`; [queries.py L233–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L233-L234) `party_query`

---

<a id="e-ctl-misc-063"></a>

### E-CTL-MISC-063 · Item picker base conditions

`report` · trigger `api:erpnext.controllers.queries.item_query, called-by:subcontracted_item_query, called-by:POSInvoice item_query` · applies to Item · confidence high

Items are listed only when not cancelled, `disabled` is 0, `has_variants` is 0 and `end_of_life` is later than today or empty. The text must match a search field or a barcode of the item. The caller filters, record permissions and company restriction apply.

**Evidence** [queries.py L322–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L322-L358) `item_query`; [queries.py L300–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L300-L305) `item_query`; [pos_invoice.py L1194–1198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1194-L1198) `item_query`

**Tests cited** `TestQueries.test_item_query`

---

<a id="e-ctl-misc-064"></a>

### E-CTL-MISC-064 · Item picker search and display fields

`report` · trigger `api:erpnext.controllers.queries.item_query` · applies to Item · confidence high

The item picker searches the Item search fields plus the requested search field (`name` when empty), `item_code`, `item_group` and `item_name`; the description is searched in addition only while the estimated number of items is below 50000. It returns the name and the other Item search fields; `description` is returned only when it is one of the search fields, and then a description longer than 40 characters is cut to 40 characters followed by dots. Filters given as text are parsed as JSON.

**Evidence** [queries.py L258–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L258-L283) `item_query`; [queries.py L307–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L307-L311) `item_query`; [queries.py L253–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L253-L256) `item_query`

---

<a id="e-ctl-misc-065"></a>

### E-CTL-MISC-065 · Item picker search index shortcut

`automation` · trigger `api:erpnext.controllers.queries.item_query` · applies to Item · confidence high

When the item search index can answer, its candidate codes restrict the query; an empty candidate list returns no rows at once. When the index gives no answer the query runs unrestricted.

**Edge cases**

- Any error from the index is logged and treated as no answer.

**Evidence** [queries.py L313–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L313-L319) `item_query`; [item_search.py L285–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L285-L290) `get_item_search_candidates`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-066"></a>

### E-CTL-MISC-066 · When the item search index may be used

`automation` · trigger `called-by:get_item_search_candidates` · applies to Item · confidence high

The item search index is used only when it is switched on in Global Defaults (`enable_item_search_index`) on a database able to build it, the index exists, it holds every field the query searches, and the text yields a match query: the text has no backslash and, split at the wildcard characters, has at least one fragment of 3 characters or more (`MINIMUM_TERM_LENGTH`). The index answers only when it returns fewer than 25000 names (`CANDIDATE_LIMIT`); otherwise, or on an index error, the picker scans without it.

**Settings**

- Global Defaults `enable_item_search_index` (off by default) switches the index on.

**Evidence** [item_search.py L174–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L174-L188) `ItemSearch.get_candidate_item_codes`; [queries.py L314–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L314-L314) `item_query`; [item_search.py L159–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L159-L161) `ItemSearch.is_search_enabled`; [item_search.py L209–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L209-L217) `build_match_query`; [item_search.py L10–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L10-L11) `<module>`; [global_defaults.json L89–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.json#L89-L92) `<module>`

---

<a id="e-ctl-misc-067"></a>

### E-CTL-MISC-067 · Item picker ordering and paging

`report` · trigger `api:erpnext.controllers.queries.item_query` · applies to Item · confidence high

Rows are ordered by the position of the text in `name`, then by its position in `item_name`, then `idx` descending, `name` and `item_name`, and paged with start and page length. Rows are returned as tuples unless `as_dict` is asked.

**Evidence** [queries.py L333–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L333-L338) `item_query`; [queries.py L348–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L348-L358) `item_query`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-068"></a>

### E-CTL-MISC-068 · Item picker party restriction

`permission` · trigger `api:erpnext.controllers.queries.item_query` · applies to Item, Party Specific Item · confidence high

When the filters carry a `customer` or `supplier`, that party item restrictions are added (customer taken first) and the key is removed from the filters; empty party keys are just removed. A party without rules restricts nothing.

**Edge cases**

- When both a `customer` and a `supplier` value are passed, only the customer rules apply and only the `customer` key is removed; the `supplier` key stays among the field filters on Item.

**Evidence** [queries.py L285–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L285-L298) `item_query`; [queries.py L361–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L361-L369) `get_allowed_items_cond`; [party_specific_item.py L46–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L46-L48) `get_allowed_items_condition`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-069"></a>

### E-CTL-MISC-069 · Which party item rules apply

`data-model` · trigger `called-by:get_allowed_items_condition` · applies to Party Specific Item · confidence high

The rules of a party are those for the party itself and those for its party group or any ancestor group of it.

**Evidence** [party_specific_item.py L173–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L173-L189) `get_party_rules`; [queries.py L363–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L363-L363) `get_allowed_items_cond`

---

<a id="e-ctl-misc-070"></a>

### E-CTL-MISC-070 · Items allowed by party rules

`data-model` · trigger `called-by:get_allowed_items_condition` · applies to Party Specific Item, Item · confidence high

An item is allowed when it matches any rule: it or its template is a named Item, its group is in the subtree of a named Item Group, or its brand is a named Brand.

**Evidence** [party_specific_item.py L65–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L65-L79) `get_rules_condition`; [queries.py L361–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L361-L369) `get_allowed_items_cond`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-071"></a>

### E-CTL-MISC-071 · Subcontracted item picker

`report` · trigger `api:erpnext.controllers.queries.subcontracted_item_query` · applies to Item, Purchase Order, Subcontracting BOM · confidence high

The subcontracted item picker runs the item picker ([E-CTL-MISC-063](/kb/rules/e-ctl-misc-1/#e-ctl-misc-063)) with its own filters only: stock items (`is_stock_item` 1) that are subcontracted (`is_sub_contracted_item` 1) and have a `default_bom`, either their own or, for a variant, that of a template with `has_variants` 1. The filters passed by the caller are discarded, so no caller restriction, company restriction or party restriction applies through them. The template list is read without permission checks.

**Evidence** [queries.py L377–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L377-L391) `subcontracted_item_query`

**Tests cited** `TestQueries.test_subcontracted_item_query`

---

<a id="e-ctl-misc-072"></a>

### E-CTL-MISC-072 · BOM picker

`report` · trigger `api:erpnext.controllers.queries.bom` · applies to BOM · confidence high

The BOM picker lists submitted (`docstatus` 1), active (`is_active` 1) bills of materials whose chosen search field contains the text, with the caller's filters and record permissions, ordered by the position of the text in the name, then `idx` descending and name. Start defaults to 0 and page length to 20. Rows hold the name, `item` and the search and title fields. The Subcontracting BOM search for a finished good BOM reuses it with a filter on `item`.

**Evidence** [queries.py L396–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L396-L423) `bom`; [subcontracting_bom.py L139–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L139-L140) `finished_good_bom_query`

---

<a id="e-ctl-misc-073"></a>

### E-CTL-MISC-073 · Project picker filters

`report` · trigger `api:erpnext.controllers.queries.get_project_name` · applies to Project · confidence high

Projects in status Completed, Cancelled or On hold are excluded. A customer filter keeps projects of that customer or with no customer, and a company filter requires the same company. Text search never uses `customer`, `status` or fields with a permission level.

**Evidence** [queries.py L431–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L431-L449) `get_project_name`

**Tests cited** `TestQueries.test_project_query`

---

<a id="e-ctl-misc-074"></a>

### E-CTL-MISC-074 · Project picker results and ranking

`report` · trigger `api:erpnext.controllers.queries.get_project_name` · applies to Project · confidence high

Without text, permitted projects are listed by `idx` descending then name, paged in the database. With text, all permitted matching names are resolved first and then ranked by the position of the text in `project_name`, then `idx` descending and name, and paged; no match gives an empty list. Only the `customer` and `company` entries of the passed filters are used. Each row holds the name, project name and the other search and title fields.

**Porting notes**

- The search path loads every matching name before paging.

**Evidence** [queries.py L451–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L451-L498) `get_project_name`

---

<a id="e-ctl-misc-075"></a>

### E-CTL-MISC-075 · Delivery notes available to bill

`report` · trigger `api:erpnext.controllers.queries.get_delivery_notes_to_be_billed` · applies to Delivery Note, Sales Invoice · confidence high

Lists permission-checked submitted delivery notes, not Stopped, Closed or Return Issued, containing the text in the search field, with `per_billed` below 100 and either not a return, or a zero `grand_total`, or a return against a submitted non-return note that has `per_billed` above 0. Ordered ascending by the search field and paged. The caller's filters are applied as well; the Sales Invoice form sends the customer when set.

**Evidence** [queries.py L506–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L506-L543) `get_delivery_notes_to_be_billed`; [sales_invoice.js L437–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L437-L442) `<module>`

**Tests cited** `TestQueries.test_get_delivery_notes_to_be_billed_skips_fully_returned`

---

<a id="e-ctl-misc-076"></a>

### E-CTL-MISC-076 · Batch picker permissions and warehouses

`permission` · trigger `api:erpnext.controllers.queries.get_batch_no` · applies to Batch · confidence high

The caller needs select permission on the item. A given warehouse needs select permission; without one the permitted warehouses are listed, the result is empty if there are none, and the query is limited to them when they are fewer than all warehouses. Page length is forced to 300.

**Refused when**

- The user may not select the item: refused.
- The user may not select the given warehouse: refused.

**Evidence** [queries.py L548–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L548-L563) `get_batch_no`

---

<a id="e-ctl-misc-077"></a>

### E-CTL-MISC-077 · Batch picker result assembly

`calculation` · trigger `api:erpnext.controllers.queries.get_batch_no` · applies to Batch · confidence high

The batch picker concatenates the batch quantities found in plain stock ledger rows and in serial and batch bundles, sums them per batch and keeps the positive ones ([E-CTL-MISC-078](/kb/rules/e-ctl-misc-1/#e-ctl-misc-078)); for inward picking it then appends other enabled batches of the item ([E-CTL-MISC-079](/kb/rules/e-ctl-misc-1/#e-ctl-misc-079)). Each of the three reads applies the caller's start offset and the page length of 300 on its own, before the sum, so a later page can miss part of a batch quantity and the result can hold more than 300 rows.

**Evidence** [queries.py L565–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L565-L573) `get_batch_no`; [queries.py L563–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L563-L566) `get_batch_no`

---

<a id="e-ctl-misc-078"></a>

### E-CTL-MISC-078 · Summing batch quantities

`calculation` · trigger `called-by:get_batch_no` · applies to Batch · confidence high

Batch rows are merged by batch in the order first seen: the quantity is added, without rounding, and the other columns of the first row are kept. A batch is kept only when its total over all rows, and so over all warehouses read, is greater than 0.

**Evidence** [queries.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L595-L609) `get_filterd_batches`

---

<a id="e-ctl-misc-079"></a>

### E-CTL-MISC-079 · Extra batches without stock for inward entry

`report` · trigger `called-by:get_batch_no` · applies to Batch · confidence high

For inward picking, enabled batches (`disabled` 0) of the item are read without permission checks with their `batch_qty`, paged. Batches already listed with a positive balance are excluded. A text filter on the batch name is set, but when there are listed batches to exclude it is replaced by the exclusion, so the text then no longer filters. Neither expiry nor warehouse is checked, and a batch whose balance is zero or negative can appear here.

**Evidence** [queries.py L576–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L576-L592) `get_empty_batches`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-080"></a>

### E-CTL-MISC-080 · Batch balances from the stock ledger

`calculation` · trigger `called-by:get_batch_no` · applies to Batch, Stock Ledger Entry · confidence high

Non-cancelled ledger rows of the item with a batch that is enabled are summed by batch and warehouse, keeping non-zero sums. Unless `include_expired_batches` is set, batches must have no expiry date or one on or after the posting date (today when absent). Warehouse filter may be one or a list. The expiry limit applies to inward picking too. Each row also carries the manufacturing and expiry dates prefixed MFG- and EXP-, and the other search fields; a text filter matches the batch name or any search field.

**Formula**

qty(batch, warehouse) = sum of actual_qty

**Evidence** [queries.py L616–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L616-L636) `get_batches_from_stock_ledger_entries`; [queries.py L645–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L645-L656) `get_batches_from_stock_ledger_entries`; [queries.py L658–668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L658-L668) `get_batches_from_stock_ledger_entries`

---

<a id="e-ctl-misc-081"></a>

### E-CTL-MISC-081 · Batch balances as of a time and text search

`calculation` · trigger `called-by:get_batch_no` · applies to Batch, Stock Ledger Entry · confidence high

For outward picking with both posting date and posting time, only rows up to that moment count. The text must be contained in the batch name or a search field. Manufacturing and expiry dates are returned with the prefixes MFG- and EXP-. Paging applies to the grouped rows of this source alone. The quantity rows are not ordered, so which groups fall on a page is not defined. With a posting date but no posting time no time bound applies, and later-dated rows count.

**Evidence** [queries.py L634–668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L634-L668) `get_batches_from_stock_ledger_entries`; [utils.py L919–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L919-L931) `get_combine_datetime`

---

<a id="e-ctl-misc-082"></a>

### E-CTL-MISC-082 · Batch balances from bundles

`calculation` · trigger `called-by:get_batch_no` · applies to Batch, Serial and Batch Bundle · confidence high

For the batch picker, a second source of batch balances is the serial and batch bundles. Bundle entry rows are joined to the stock ledger rows that reference their parent bundle and to the Batch master, limited to non-cancelled ledger rows (`is_cancelled` 0) of the requested `item_code` and to enabled batches. The entry quantities are summed per batch and warehouse, and only sums that are not exactly zero are kept (negative sums are kept here).

**Conditions**

- The function is run by `get_batch_no` after the plain ledger-row query; its permission checks and warehouse restriction are applied by that caller before this query.
- The offset `start` and the row limit `page_len` apply to this query on its own, to batch and warehouse groups, before the two sources are merged.

**Edge cases**

- Negative and positive warehouse balances of one batch are netted later by the merging step, which keeps only totals above zero (see the rules on `get_batch_no`).
- No ordering is set on the groups, so which groups fall inside the limit is left to the database.

**Porting notes**

- Ledger rows that carry the batch directly are counted by a separate query; a port must count each movement in exactly one of the two sources.

**Formula**

qty(batch, warehouse) = sum of bundle entry qty over entries whose bundle is on a non-cancelled ledger row

**Evidence** [queries.py L671–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L671-L698) `get_batches_from_serial_and_batch_bundle`; [queries.py L548–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L548-L568) `get_batch_no`

---

<a id="e-ctl-misc-083"></a>

### E-CTL-MISC-083 · Bundle balance restrictions and returned columns

`calculation` · trigger `called-by:get_batch_no` · applies to Batch, Serial and Batch Bundle · confidence high

The bundle-based batch balances take these restrictions. When `is_inward` is not set and both `posting_date` and `posting_time` are given, only ledger rows whose `posting_datetime` is at or before that combined date and time count. Unless `include_expired_batches` is set, batches must have no `expiry_date` or one on or after the `posting_date` (today when none is given). A `warehouse` filter may be one name or a list. Typed text must be contained in the batch name or one of the Batch search fields. Each row returns the batch, the quantity, the manufacturing date prefixed MFG-, the expiry date prefixed EXP- and then the search fields.

**Conditions**

- A date without a time applies no time limit, but still sets the expiry reference date.
- For inward picking (`is_inward` set) the time limit is skipped; the expiry condition still applies.
- An empty warehouse value or none applies no warehouse restriction here.

**Edge cases**

- Manufacturing or expiry dates that are empty produce a label built from an empty value; the result then depends on how the database concatenates nulls.

**Evidence** [queries.py L676–676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L676-L676) `get_batches_from_serial_and_batch_bundle`; [queries.py L700–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L700-L732) `get_batches_from_serial_and_batch_bundle`; [utils.py L919–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L919-L931) `get_combine_datetime`

---

<a id="e-ctl-misc-084"></a>

### E-CTL-MISC-084 · Account picker with caller filters

`report` · trigger `api:erpnext.controllers.queries.get_account_list, client: bank reconciliation reports` · applies to Account · confidence high

The account picker always searches Account, whatever document type the caller names. Dictionary filters are converted into four-part filter rows (a list value supplies operator and value, any other value means equality) and list filters are used as given. Unless some row names `is_group` as its second element, a condition excluding group accounts is added. When a search field and typed text are both present, that field must contain the text. The permission-checked list returns name and `parent_account` with offset `start` and at most `page_len` rows.

**Conditions**

- Disabled accounts and other companies are excluded only if the caller passes such filters; the bank clearance summary passes account type Bank or Cash and non-group only, while the reconciliation reports also pass `disabled` 0 and the company.

**Edge cases**

- A caller row in three-part form does not carry `is_group` in the second position, so the default group exclusion is added as well.

**Evidence** [queries.py L737–763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L737-L763) `get_account_list`; [bank_clearance_summary.js L28–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.js#L28-L36) `<module>`; [bank_reconciliation_statement.js L29–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.js#L29-L40) `<module>`

**Tests cited** `TestQueries.test_account_query`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-085"></a>

### E-CTL-MISC-085 · Blanket order picker party

`defaulting` · trigger `api:erpnext.controllers.queries.get_blanket_orders` · applies to Blanket Order, Quotation · confidence high

The blanket order picker takes the `party` filter as the party. When a `quotation_to` filter is given, the party is first turned into a customer: a Customer stays itself; a Lead, Prospect or CRM Deal gives the Customer record that points back to it (by `lead_name`, `prospect_name` or `crm_deal`); any other type gives none, and so does an empty party.

**Edge cases**

- A lead, prospect or deal with no linked customer leaves the party empty, and the order query is then filtered on an empty customer or supplier.

**Open questions**

- How the framework treats an equality filter against an empty party (match blank values or match nothing) was not checked.

**Evidence** [queries.py L769–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L769-L773) `get_blanket_orders`; [quotation.py L684–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L684-L695) `get_existing_customer_name`

**Tests cited** `TestBlanketOrder.test_quotation_uses_only_a_selling_blanket_order_of_its_customer`

---

<a id="e-ctl-misc-086"></a>

### E-CTL-MISC-086 · Blanket order picker results

`report` · trigger `api:erpnext.controllers.queries.get_blanket_orders` · applies to Blanket Order · confidence high

The picker lists submitted blanket orders whose name contains the typed text, of the given `blanket_order_type` and `company`, belonging to the party (compared with `customer` when the type is Selling and with `supplier` otherwise), that contain the `item` filter and, when a currency filter is given, are in that currency. It returns name, type and `to_date`, one row per order, permission-checked, with offset `start` and at most `page_len` rows.

**Conditions**

- A user with read permission on Blanket Order has the item applied as a child-table condition; other users have the parent names resolved from the Blanket Order item rows first, an empty name standing for no match.

**Edge cases**

- There is no condition on the validity dates of the order, so expired and not yet started blanket orders are offered too.
- No sort order is set.

**Evidence** [queries.py L775–805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L775-L805) `get_blanket_orders`

**Tests cited** `TestBlanketOrder.test_blanket_order_lookup_filters_currency`, `TestBlanketOrder.test_blanket_order_link_matches_the_typed_text`

---

<a id="e-ctl-misc-087"></a>

### E-CTL-MISC-087 · Income account picker

`report` · trigger `api:erpnext.controllers.queries.get_income_account` · applies to Account · confidence high

The income account picker returns account names that are enabled and not groups, and that are either Profit and Loss accounts (by `report_type`) or have `account_type` Income Account or Temporary. Typed text must be contained in the account name, and the `company` filter, when given, must match. The query applies the user's permissions and orders by `idx` descending, then name.

**Conditions**

- A missing filter set is treated as empty, which applies no company restriction.

**Refused when**

- The user has no permission to read Account: refused by the permission-checked query (demonstrated by the cited test).

**Edge cases**

- Because every Profit and Loss account qualifies, expense accounts are offered as income accounts.
- The offset and page length are ignored: all matches are returned.
- Balance sheet accounts qualify only through the two listed account types.

**Evidence** [queries.py L815–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L815-L838) `get_income_account`

**Tests cited** `TestQueries.test_income_account_query`, `TestQueries.test_income_account_query_requires_account_permission`

---

<a id="e-ctl-misc-088"></a>

### E-CTL-MISC-088 · Expense account picker

`report` · trigger `api:erpnext.controllers.queries.get_expense_account` · applies to Account · confidence high

The expense account picker returns account names that are enabled and not groups, and that are either Profit and Loss accounts or have `account_type` Expense Account, Fixed Asset, Temporary, Asset Received But Not Billed or Capital Work in Progress. Typed text must be contained in the account name, and the `company` filter, when given, must match. The query applies the user's permissions.

**Conditions**

- A missing filter set is treated as empty, which applies no company restriction.

**Refused when**

- The user has no permission to read Account: refused by the permission-checked query (demonstrated by the cited test).

**Edge cases**

- Income accounts are offered too, because every Profit and Loss account qualifies.
- No ordering, offset or limit is set by this function; the page arguments are ignored.

**Evidence** [queries.py L898–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L898-L931) `get_expense_account`

**Tests cited** `TestQueries.test_expense_account_query`, `TestQueries.test_expense_account_query_requires_account_permission`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-089"></a>

### E-CTL-MISC-089 · Dimension picker base filters

`report` · trigger `api:erpnext.controllers.queries.get_filtered_dimensions` · applies to Accounting Dimension Filter · confidence high

The picker lists records of the dimension type. Tree types with an `is_group` field offer only non-group records, types with a `disabled` field exclude disabled ones, and types with a company field are limited to the `company` filter. The typed text must be contained in at least one of the type's search fields. The list is permission-checked, passing on the `reference_doctype` of the calling form, and duplicate rows (name plus search fields) are removed.

**Edge cases**

- With no company filter value on a type that has a company field, the company condition compares with an empty value.
- The offset and page length are not applied by this function, and removing duplicates through a set loses any ordering.

**Evidence** [queries.py L850–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L850-L869) `get_filtered_dimensions`; [queries.py L884–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L884-L893) `get_filtered_dimensions`

---

<a id="e-ctl-misc-090"></a>

### E-CTL-MISC-090 · Dimension values allowed for an account

`validation` · trigger `api:erpnext.controllers.queries.get_filtered_dimensions` · applies to Accounting Dimension Filter · confidence high

The dimension picker looks up the dimension filter map ([E-CTL-MISC-091](/kb/rules/e-ctl-misc-1/#e-ctl-misc-091)) with the `dimension` and `account` filters. When an entry exists, the records offered are limited to its listed values if its `allow_or_restrict` mode is Allow, and otherwise exclude those values. A single value is duplicated in the value tuple before the comparison, which does not change the result. Without an entry no account-specific restriction applies.

**Open questions**

- The effect of an entry whose value list is empty (an Allow filter with no values, or a restriction of nothing) depends on how the framework renders an empty in-list, which was not checked.

**Evidence** [queries.py L848–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L848-L850) `get_filtered_dimensions`; [queries.py L871–882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L871-L882) `get_filtered_dimensions`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-091"></a>

### E-CTL-MISC-091 · Building the dimension filter map

`data-model` · trigger `called-by:get_dimension_filter_map` · applies to Accounting Dimension Filter · confidence high

The dimension filter map is built from every Accounting Dimension Filter that is not disabled, joined to its Applicable On Account rows and, optionally, its Allowed Dimension rows. It is keyed by the dimension field name and the applicable account. Each entry holds the list of non-empty dimension values, the allow-or-restrict mode and the mandatory flag; the mode and flag are those of the first row met for the key, and later rows only add values.

**Edge cases**

- A filter with no allowed values still produces an entry, with an empty value list.

**Porting notes**

- The whole map is rebuilt by a database query on each call, with no ordering.

**Evidence** [accounting_dimension_filter.py L71–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L71-L99) `get_dimension_filter_map`; [accounting_dimension_filter.py L109–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L109-L115) `build_map`; [queries.py L848–848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L848-L848) `get_filtered_dimensions`

---

<a id="e-ctl-misc-092"></a>

### E-CTL-MISC-092 · Warehouse picker

`report` · trigger `api:erpnext.controllers.queries.warehouse_query, client: item warehouse fields, serial and batch selector` · applies to Warehouse · confidence high

The warehouse picker always searches Warehouse. It lists warehouses whose search field contains the typed text, applying the filter rows addressed to Warehouse and the user's record-level match conditions, ordered by the displayed field ascending (after stock quantity, see [E-CTL-MISC-093](/kb/rules/e-ctl-misc-1/#e-ctl-misc-093)), with offset `start` and at most `page_len` rows. When the Warehouse type has `show_title_field_in_link` and a `title_field`, the title field replaces both the searched field and the returned column.

**Edge cases**

- With title display on, the only identifying column returned is the title, not the record name.
- The query is hand-built SQL: the typed text is escaped, while the search field relies on the common input sanitising ([E-CTL-MISC-009](/kb/rules/e-ctl-misc-1/#e-ctl-misc-009)).

**Porting notes**

- The filters must be a list of rows; a dictionary or a missing value is not handled.

**Open questions**

- Whether a title returned in place of the name is mapped back to the record by the framework was not established.

**Evidence** [queries.py L938–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L938-L946) `warehouse_query`; [queries.py L958–979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L958-L979) `warehouse_query`

**Tests cited** `TestQueries.test_warehouse_query`

---

<a id="e-ctl-misc-093"></a>

### E-CTL-MISC-093 · Warehouse picker stock display

`report` · trigger `api:erpnext.controllers.queries.warehouse_query` · applies to Warehouse, Bin · confidence high

Only a user with read permission on Bin gets stock information. Bins are then left-joined to warehouses, with the filter rows addressed to Bin (for example the item) placed in the join condition without permission filtering, each row shows Actual Qty followed by `actual_qty` rounded to 2 decimals (0 when there is no bin), and rows are ordered by that quantity descending before the name. A user without Bin read permission gets only the warehouse column and the Bin filters are ignored.

**Edge cases**

- Because the Bin conditions are in the join, a warehouse without a bin for the item is still listed, with 0.
- Without an item condition on Bin a warehouse is listed once for each of its bins.

**Formula**

shown quantity = round(actual_qty, 2), or 0 when no bin matches

**Evidence** [queries.py L948–956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L948-L956) `warehouse_query`; [queries.py L958–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L958-L971) `warehouse_query`

**Tests cited** `TestQueries.test_warehouse_query_shows_stock_only_with_bin_permission`

---

<a id="e-ctl-misc-094"></a>

### E-CTL-MISC-094 · Splitting filters by document type

`data-model` · trigger `called-by:warehouse_query` · applies to Warehouse, Bin · confidence high

The warehouse picker splits its filter list by document type: each filter row is grouped under its first element. Only the groups for Warehouse and Bin are used; rows addressed to any other type are ignored.

**Evidence** [queries.py L982–987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L982-L987) `get_doctype_wise_filters`; [queries.py L940–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L940-L940) `warehouse_query`; [queries.py L953–955](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L953-L955) `warehouse_query`; [queries.py L972–972](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L972-L972) `warehouse_query`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-095"></a>

### E-CTL-MISC-095 · Batch name picker

`report` · trigger `api:erpnext.controllers.queries.get_batch_numbers` · applies to Batch · confidence high

This batch name picker lists enabled batches whose name contains the typed text, of the `item` filter when one is given, that either have no `expiry_date` or expire today or later. It returns `batch_id` ordered by `batch_id`, applying the user's permissions, with offset `start` and at most `page_len` rows.

**Edge cases**

- Expiry is judged against today, not against any posting date, and stock balance is not considered.
- Without an item filter, batches of all items are listed.

**Open questions**

- No caller of this picker was found in the application sources.

**Evidence** [queries.py L994–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L994-L1008) `get_batch_numbers`

---

<a id="e-ctl-misc-096"></a>

### E-CTL-MISC-096 · Manufacturer picker for an item

`permission` · trigger `api:erpnext.controllers.queries.item_manufacturer_query, client: manufacturer field on buying item rows` · applies to Item Manufacturer, Item · confidence high

The manufacturer picker returns nothing unless `item_code` is a single non-empty text value. Otherwise the user must have read permission on that item, and the Item Manufacturer records of the item whose `manufacturer` contains the typed text are returned with their `manufacturer_part_no`, with offset `start` and at most `page_len` rows.

**Conditions**

- After the item check the records are read without further permission filtering.

**Refused when**

- The user may not read the item: refused.

**Edge cases**

- The typed text is not matched against the part number, and no ordering is set.

**Evidence** [queries.py L1014–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1014-L1032) `item_manufacturer_query`; [buying.js L118–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L118-L124) `<module>`

**Tests cited** `TestQueries.test_item_manufacturer_query_requires_item_read_permission`, `TestQueries.test_item_manufacturer_query_needs_a_single_item_code`

---

<a id="e-ctl-misc-097"></a>

### E-CTL-MISC-097 · Purchase Receipt picker

`report` · trigger `api:erpnext.controllers.queries.get_purchase_receipts, client: Asset form` · applies to Purchase Receipt · confidence high

The Purchase Receipt picker used on the Asset form lists submitted Purchase Receipt documents whose name contains the typed text, one row per document, ordered by name, applying the user's permissions, with offset `start` and at most `page_len` rows. When an `item_code` filter is given (the form passes the asset's item), only documents with that item are kept: a user with read permission on Purchase Receipt has it applied as a child-table condition, and other users have the parent names resolved from Purchase Receipt Item rows first, an empty name standing for no match.

**Edge cases**

- No condition on company, supplier or returns is applied, so documents of other companies and return documents are offered if the user may see them.
- Without an item filter all submitted documents are offered.

**Evidence** [queries.py L1038–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1038-L1065) `get_purchase_receipts`; [asset.js L64–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L64-L69) `<module>`

---

<a id="e-ctl-misc-098"></a>

### E-CTL-MISC-098 · Purchase Invoice picker

`report` · trigger `api:erpnext.controllers.queries.get_purchase_invoices, client: Asset form` · applies to Purchase Invoice · confidence high

The Purchase Invoice picker used on the Asset form lists submitted Purchase Invoice documents whose name contains the typed text, one row per document, ordered by name, applying the user's permissions, with offset `start` and at most `page_len` rows. When an `item_code` filter is given (the form passes the asset's item), only documents with that item are kept: a user with read permission on Purchase Invoice has it applied as a child-table condition, and other users have the parent names resolved from Purchase Invoice Item rows first, an empty name standing for no match.

**Edge cases**

- No condition on company, supplier or returns is applied, so documents of other companies and return documents are offered if the user may see them.
- Without an item filter all submitted documents are offered.

**Evidence** [queries.py L1071–1098](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1071-L1098) `get_purchase_invoices`; [asset.js L70–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.js#L70-L75) `<module>`

---

<a id="e-ctl-misc-099"></a>

### E-CTL-MISC-099 · Period closing document type picker

`report` · trigger `api:erpnext.controllers.queries.get_doctypes_for_closing, client: Accounting Period closed documents` · applies to Accounting Period · confidence high

The picker for the documents an accounting period closes offers every document type registered under the `period_closing_doctypes` hook by any installed application, keeping those whose name contains the typed text regardless of case, without duplicates and in no defined order. This application registers its sales, purchase, stock, payment, journal and asset documents, and the HR application adds Payroll Entry.

**Edge cases**

- The offset and page length are ignored.

**Evidence** [queries.py L1103–1107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1103-L1107) `get_doctypes_for_closing`; [hooks.py L406–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L406-L425) `<module>`; [hooks.py L292–292](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L292-L292) `<module>`; [accounting_period.js L28–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.js#L28-L32) `<module>`

---

<a id="e-ctl-misc-100"></a>

### E-CTL-MISC-100 · Tax template picker checks

`permission` · trigger `api:erpnext.controllers.queries.get_tax_template` · applies to Item Tax Template, Item · confidence high

The item tax template picker first checks its input: `item_code` must be a single text value (a missing one is refused too) and `item_group` must be a text value or absent. The user must then have read permission on the item.

**Refused when**

- `item_code` is not a text value, or `item_group` is neither text nor absent: a permission error saying the item code or item group is invalid.
- The user may not read the item: refused by the framework permission check.

**Evidence** [queries.py L1113–1119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1113-L1119) `get_tax_template`

**Tests cited** `TestQueries.test_tax_template_query_requires_item_read_permission`

---

<a id="e-ctl-misc-101"></a>

### E-CTL-MISC-101 · Tax templates when item and groups define none

`report` · trigger `api:erpnext.controllers.queries.get_tax_template` · applies to Item Tax Template, Item, Item Group · confidence high

The picker collects the tax rows of the item and adds the tax rows of the `item_group` filter and of every parent group up to the root; all levels contribute. When no tax row exists anywhere in this set, it lists the enabled tax templates of the `company` filter that the user may see; typed text is then matched on the name, the title field and the search fields of Item Tax Template (any one of them).

**Conditions**

- The item group comes from the request filters; the item master group is not read here.

**Edge cases**

- This list is not limited by offset or page length in this function, and has no tax category or date restriction.

**Porting notes**

- The inherited rows are appended to the tax list of the cached Item document itself; a port should copy the list first.

**Evidence** [queries.py L1119–1148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1119-L1148) `get_tax_template`

**Tests cited** `TestQueries.test_tax_template_query_applies_company_user_permission`

---

<a id="e-ctl-misc-102"></a>

### E-CTL-MISC-102 · Tax templates valid for an item

`report` · trigger `api:erpnext.controllers.queries.get_tax_template` · applies to Item Tax Template, Item, Item Group · confidence high

When tax rows exist on the item or its groups, the picker selects the applicable and latest rows ([E-CTL-MISC-103](/kb/rules/e-ctl-misc-1/#e-ctl-misc-103)) for the company, the net rate `base_net_rate` and the date in the `valid_from` filter (its second element when it is a list), and keeps only rows whose tax category equals the `tax_category` filter, empty matching empty. The distinct template names containing the typed text, ignoring case, are then listed through a permission-checked query; if none remain the result is empty, with no fallback to other templates.

**Conditions**

- A missing date makes the date check use today.
- Unlike the automatic defaulting of a template on a row, rows from the item and all group levels are pooled rather than stopping at the first level that yields a template.

**Edge cases**

- The final list has no ordering, offset or page limit set here.

**Evidence** [queries.py L1150–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1150-L1170) `get_tax_template`; [get_item_details.py L1031–1037](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1031-L1037) `_get_item_tax_template`; [get_item_details.py L1050–1051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1050-L1051) `get_applicable_item_taxes`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Tests cited** `TestQueries.test_tax_template_query_requires_item_read_permission`

---

<a id="e-ctl-misc-103"></a>

### E-CTL-MISC-103 · Which item tax rows are applicable and latest

`calculation` · trigger `called-by:_get_item_tax_template` · applies to Item Tax Template · confidence high

A tax row applies when its template is not disabled and belongs to the company, its `valid_from` (the earliest possible date when empty) is on or before the bill date, else posting date, else transaction date, and it is within its net rate range. A row with a zero or empty `maximum_net_rate` has no range; otherwise the net rate must lie between `minimum_net_rate` and `maximum_net_rate` inclusive, a missing net rate counting as zero. Among the applicable rows of the same parent and tax category only those with the highest priority are kept, priority being the later `valid_from` first and then having a maximum net rate.

**Edge cases**

- Rows of the item and of each item group level are ranked separately, because the parent is part of the grouping key.
- Rows tied on priority are all kept.

**Formula**

priority = (valid_from or earliest date, maximum_net_rate &gt; 0)

**Evidence** [get_item_details.py L1050–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1050-L1065) `get_applicable_item_taxes`; [get_item_details.py L1068–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1068-L1085) `get_latest_item_taxes`; [get_item_details.py L1097–1103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1097-L1103) `is_within_valid_range`; [queries.py L1164–1164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1164-L1164) `get_tax_template`

---

<a id="e-ctl-misc-104"></a>

### E-CTL-MISC-104 · Columns of a link picker

`data-model` · trigger `called-by:employee, lead, party, BOM, project and delivery note link queries` · applies to all link pickers · confidence high

The column list of several link pickers is the caller's starting fields followed by the search fields of the document type (which always include `name`). The title field, if the type has one that is not yet in the list, is inserted at the second position. Duplicates are then removed, keeping the first occurrence and the order.

**Edge cases**

- The list passed in by the caller is extended in place.

**Evidence** [queries.py L1173–1182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1173-L1182) `get_fields`; [meta.py L330–336](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L330-L336) `Meta.get_search_fields`; [queries.py L40–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L40-L40) `employee_query`; [queries.py L508–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L508-L508) `get_delivery_notes_to_be_billed`

---

<a id="e-ctl-misc-105"></a>

### E-CTL-MISC-105 · Payment term picker

`permission` · trigger `api:erpnext.controllers.queries.get_payment_terms_for_references, client: Payment Entry references` · applies to Payment Entry, Payment Schedule · confidence high

The payment term picker returns nothing without filters or without a `reference`. The reference must be a plain text name. Its parent type is the `reference_doctype` filter when given, otherwise the `parenttype` of any payment schedule row with that parent; if no type is found the result is empty. The user must have permission on that document, after which the `payment_term` values of its schedule rows are returned, at most `page_len` of them.

**Conditions**

- The Payment Entry form uses this picker only for a reference row whose type is Purchase Invoice or Sales Invoice and whose `reference_name` is set, and it does not pass `reference_doctype`.

**Refused when**

- `reference` is not a text value: a permission error saying the reference is invalid.
- The user lacks permission on the referenced document: refused by the framework check.

**Edge cases**

- The typed text and the offset are ignored; rows are neither ordered nor de-duplicated, and empty terms are included.
- Two documents of different types with the same name can be confused when no `reference_doctype` is passed.

**Evidence** [queries.py L1188–1216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1188-L1216) `get_payment_terms_for_references`; [payment_entry.js L167–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L167-L179) `<module>`

---

<a id="e-ctl-misc-106"></a>

### E-CTL-MISC-106 · Child row picker checks

`permission` · trigger `api:erpnext.controllers.queries.get_filtered_child_rows` · applies to child table types · confidence high

The child row picker requires a `parent` filter that is a plain non-empty name and a searched type that is a child table. It reads the parent type from a row of that child type under the parent; if there is none, or the parent does not exist, the result is empty. The user must have permission on the child type through that parent type and also on the parent record, so record restrictions apply.

**Refused when**

- `parent` is missing or not a text value: a permission error asking for the parent document.
- The searched type is not a child table: a permission error naming the type.
- The user lacks permission on the child type through the parent type: refused.
- The user lacks permission on the parent record: refused.

**Edge cases**

- The remaining caller filters are passed to a permission-enforcing query; a filter reaching into a linked document the user may not read is refused (cited test).

**Evidence** [queries.py L1222–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1222-L1244) `get_filtered_child_rows`; [queries.py L1246–1249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1246-L1249) `get_filtered_child_rows`

**Tests cited** `TestQueries.test_get_filtered_child_rows_checks_linked_document_permission`

---

<a id="e-ctl-misc-107"></a>

### E-CTL-MISC-107 · Child row picker results

`report` · trigger `api:erpnext.controllers.queries.get_filtered_child_rows, client: stock reservation and subcontracting dialogs` · applies to child table types · confidence high

The rows matching all caller filters (including the parent) are returned with a label made of #, the row number `idx`, a comma and the `item_code`, ordered by row number, with offset `start` and at most `page_len` rows. Typed text is treated as a prefix: a row matches if its row number starts with the text with any # removed, or its item code or row name starts with the text.

**Conditions**

- The Sales Order stock reservation dialogs pass `reserve_stock` 1 so that only rows flagged for reservation are offered.

**Edge cases**

- The label assumes the child table has an `item_code` column.

**Evidence** [queries.py L1246–1263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1246-L1263) `get_filtered_child_rows`; [sales_order.js L298–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L298-L305) `<module>`

---

<a id="e-ctl-misc-108"></a>

### E-CTL-MISC-108 · Item unit picker restricted to item units

`validation` · trigger `api:erpnext.controllers.queries.get_item_uom_query` · applies to Item, UOM Conversion Detail · confidence high

When the Stock Settings switch `allow_uom_with_conversion_rate_defined_in_item` is on, the unit picker offers only the units allowed for the `item_code` filter ([E-CTL-MISC-109](/kb/rules/e-ctl-misc-1/#e-ctl-misc-109)). It returns nothing when no item code is given or the permission-checked item lookup finds nothing. Otherwise it returns each allowed unit with its conversion factor, keeping those whose name contains the typed text regardless of case, taking the slice from `start` of length `page_len`.

**Settings**

- Stock Settings `allow_uom_with_conversion_rate_defined_in_item`: on restricts the picker to the item's own units; off offers all enabled units ([E-CTL-MISC-110](/kb/rules/e-ctl-misc-1/#e-ctl-misc-110)).

**Evidence** [queries.py L1269–1278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1269-L1278) `get_item_uom_query`

**Tests cited** `TestQueries.test_default_uoms`

---

<a id="e-ctl-misc-109"></a>

### E-CTL-MISC-109 · Units allowed for an item

`data-model` · trigger `called-by:get_item_uom_query` · applies to Item, UOM Conversion Detail · confidence high

The units allowed for an item start with its stock unit at factor 1.0, followed by the conversion rows of its template that are kept only when the template stock unit equals the item stock unit, and then the item's own conversion rows. A later entry for the same unit replaces the earlier factor, so the item overrides the template. Rows whose factor is not above 0 are ignored.

**Edge cases**

- A conversion row for the stock unit itself with a positive factor replaces the 1.0.
- An item that is not a variant inherits nothing.

**Evidence** [item.py L1842–1855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1842-L1855) `get_allowed_uoms`; [item.py L1858–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1858-L1875) `get_uom_conversions`; [queries.py L1277–1277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1277-L1277) `get_item_uom_query`

---

<a id="e-ctl-misc-110"></a>

### E-CTL-MISC-110 · Item unit picker without restriction

`report` · trigger `api:erpnext.controllers.queries.get_item_uom_query` · applies to UOM · confidence high

With the Stock Settings restriction off, the unit picker lists enabled units whose name contains the typed text, applying the user's permissions, with offset `start` and at most `page_len` rows. The item code is not used.

**Settings**

- Stock Settings `allow_uom_with_conversion_rate_defined_in_item` off selects this behaviour.

**Evidence** [queries.py L1269–1269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1269-L1269) `get_item_uom_query`; [queries.py L1280–1287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1280-L1287) `get_item_uom_query`

---

<a id="e-ctl-misc-111"></a>

### E-CTL-MISC-111 · Warehouse address picker

`permission` · trigger `api:erpnext.controllers.queries.get_warehouse_address, client: Stock Entry warehouse address fields` · applies to Warehouse, Address · confidence high

The warehouse address picker returns nothing unless `warehouse` is a single non-empty name, and requires read permission on that warehouse. It then returns the names of records of the searched type that are not disabled, are linked to the warehouse through a Dynamic Link row, and whose name contains the typed text, with offset `start` and at most `page_len` rows. The Stock Entry form uses it with the source and target warehouses.

**Refused when**

- The user may not read the warehouse: refused.

**Edge cases**

- No permission check is made on the address records themselves, and no ordering is set.

**Evidence** [queries.py L1293–1315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1293-L1315) `get_warehouse_address`; [stock_entry.js L53–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L53-L69) `<module>`

**Tests cited** `TestQueries.test_warehouse_address_query_requires_warehouse_read_permission`

---

<a id="e-ctl-misc-112"></a>

### E-CTL-MISC-112 · Advance account picker currencies

`validation` · trigger `api:erpnext.controllers.queries.get_party_advance_accounts, client: advance account on Customer and Supplier default accounts` · applies to Customer, Supplier, Party Account · confidence high

For the advance account of a party's company default row, the party type must be Customer or Supplier. The allowed currencies are the party currency (`party_currency`) and the company default currency. When the row already has an `account`, they are narrowed to that account's currency. Empty values are dropped, and with no currency left the result is empty.

**Conditions**

- The forms pass the party's `default_currency` as `party_currency`, and the company and account of the row.

**Refused when**

- The party type is neither Customer nor Supplier: the user is told so.

**Edge cases**

- A row account whose currency is neither the party currency nor the company currency leaves nothing to choose.

**Evidence** [queries.py L1325–1340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1325-L1340) `get_party_advance_accounts`; [customer.js L64–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L64-L74) `<module>`; [supplier.js L32–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.js#L32-L42) `<module>`

---

<a id="e-ctl-misc-113"></a>

### E-CTL-MISC-113 · Advance account picker results

`report` · trigger `api:erpnext.controllers.queries.get_party_advance_accounts` · applies to Customer, Supplier, Account · confidence high

The advance accounts offered are enabled, non-group accounts of the company in one of the allowed currencies whose name contains the typed text, ordered by name, permission-checked, with offset `start` and at most `page_len` rows. For a Customer they must have `account_type` Receivable and `root_type` Liability; for a Supplier they must have `account_type` Payable and `root_type` Asset.

**Evidence** [queries.py L1342–1358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1342-L1358) `get_party_advance_accounts`

---

<a id="e-ctl-misc-114"></a>

### E-CTL-MISC-114 · Source tables of a trend report

`data-model` · trigger `called-by:trend reports` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

Every trend report reads the header table of its transaction document type together with the item table of that type, whose name is the type name followed by Item.

**Evidence** [trends.py L18–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L18-L20) `get_tables`; [trends.py L147–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L147-L147) `get_data`

---

<a id="e-ctl-misc-115"></a>

### E-CTL-MISC-115 · Trend report columns

`report` · trigger `called-by:get_columns (Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice and Purchase Receipt trend reports)` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

A trend report first validates its filters and then lays out its columns: the basis columns, then the group-by column when a grouping is chosen, then the period columns, then total quantity (a number column) and total amount (a currency column shown in the currency named by the `currency` column).

**Evidence** [trends.py L23–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L23-L44) `get_columns`; [sales_order_trends.py L10–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_trends/sales_order_trends.py#L10-L18) `execute`

---

<a id="e-ctl-misc-116"></a>

### E-CTL-MISC-116 · Trend query context

`data-model` · trigger `called-by:trend reports` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

The report also prepares the query context: the basis selection, grouping keys and joins, the period selection, the group-by column, the transaction type and the company currency. The company currency is the `default_currency` of the filtered company, cached for the request, and is empty when no company is filtered.

**Evidence** [trends.py L46–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L46-L59) `get_columns`; [__init__.py L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L48-L56) `get_company_currency`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-117"></a>

### E-CTL-MISC-117 · Trend filter defaults and checks

`validation` · trigger `called-by:get_columns` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

Trend filters are completed and checked before any query. A missing `fiscal_year` is set to the enabled fiscal year that contains today, without regard to company, and a missing `company` to the user's default company. Then `fiscal_year`, `based_on`, `period` and `company` must be present (checked in the order Fiscal Year, Based On, Period, Company), the fiscal year must exist, and `based_on` must differ from `group_by`.

**Refused when**

- One of Fiscal Year, Based On, Period or Company is still empty: the user is told that the first missing one is mandatory.
- The named fiscal year does not exist: the user is told so.
- Based On equals Group By: the user is told they cannot be the same.
- No enabled fiscal year contains today when the filter is empty: refused by the fiscal year lookup.

**Edge cases**

- The `period` and `based_on` values are not checked against the allowed lists; an unknown value fails later.
- The defaults are written back into the filter set used by the rest of the report.

**Evidence** [trends.py L62–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L62-L75) `validate_filters`; [utils.py L121–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L121-L143) `get_fiscal_years`; [utils.py L154–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L154-L166) `_get_fiscal_years`

---

<a id="e-ctl-misc-118"></a>

### E-CTL-MISC-118 · Trend period date basis filter

`validation` · trigger `called-by:get_columns` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

A non-empty `period_based_on` filter must be `bill_date` or `posting_date`, for every trend report, including those that ignore it. An empty value is accepted.

**Refused when**

- `period_based_on` has any other value: the user is told it can only be Posting Date or Billing Date, under the title Invalid Filter.

**Evidence** [trends.py L77–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L77-L83) `validate_filters`

---

<a id="e-ctl-misc-119"></a>

### E-CTL-MISC-119 · Trend item filter

`report` · trigger `called-by:get_conditions` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

The `item_code` filter of a trend report may be one code or a list of codes; a single code is treated as a list of one. When empty or absent, no item restriction is applied; otherwise only item lines with one of these codes are counted, in rows and totals alike.

**Evidence** [trends.py L86–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L86-L91) `get_item_codes`; [trends.py L122–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L122-L124) `get_conditions`

**Tests cited** `TestSalesOrderTrends.test_item_filter_restricts_rows`, `TestPurchaseInvoiceTrends.test_item_filter_restricts_rows`, `TestQuotationTrends.test_item_filter_restricts_rows`

---

<a id="e-ctl-misc-120"></a>

### E-CTL-MISC-120 · Date used to place a transaction in a period

`calculation` · trigger `called-by:get_base_query, period_wise_columns_query` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

The date that places a transaction in the fiscal year and in a period is `transaction_date` for quotations, sales orders and purchase orders, and `posting_date` for Sales Invoice, Purchase Invoice, Purchase Receipt and Delivery Note. For Sales Invoice and Purchase Invoice with `period_based_on` set to `bill_date`, the `bill_date` is used, falling back to the posting date when the bill date is empty.

**Open questions**

- Whether the Sales Invoice table has a `bill_date` column in this version was not checked.

**Evidence** [trends.py L94–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L94-L102) `get_trans_date`

**Tests cited** `TestPurchaseInvoiceTrends.test_billing_date_falls_back_to_posting_date`

---

<a id="e-ctl-misc-121"></a>

### E-CTL-MISC-121 · Which transactions a trend report counts

`report` · trigger `called-by:get_base_query` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

A trend report counts only submitted documents (`docstatus` 1), so drafts and cancelled documents are excluded. Closed sales orders and purchase orders are excluded unless `include_closed_orders` is set. When based on Project, lines or documents with an empty project are excluded. The user's record-level permission condition ([E-CTL-MISC-129](/kb/rules/e-ctl-misc-2/#e-ctl-misc-129)) and the item filter ([E-CTL-MISC-119](/kb/rules/e-ctl-misc-1/#e-ctl-misc-119)) also apply.

**Settings**

- The report filter `include_closed_orders` (off by default on the order trend forms) affects Sales Order and Purchase Order only.

**Edge cases**

- Return documents are not excluded; their negative quantities and amounts reduce the figures.

**Evidence** [trends.py L105–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L105-L126) `get_conditions`; [purchase_order_trends.js L7–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_trends/purchase_order_trends.js#L7-L12) `<module>`

---

<a id="e-ctl-misc-122"></a>

### E-CTL-MISC-122 · Trend query skeleton

`report` · trigger `called-by:get_data` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

Every trend query inner-joins the header to its item lines and then to the master tables the basis needs, keeps only the filtered `company`, keeps only documents whose period date lies between the fiscal year start and end dates inclusive, and applies the common conditions ([E-CTL-MISC-121](/kb/rules/e-ctl-misc-1/#e-ctl-misc-121)).

**Edge cases**

- A line or header whose basis master does not exist is dropped by the inner join.

**Evidence** [trends.py L129–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L129-L141) `get_base_query`; [trends.py L149–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L149-L152) `get_data`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-misc-123"></a>

### E-CTL-MISC-123 · Trend data without grouping

`report` · trigger `called-by:trend report execute functions` · applies to Quotation, Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

Without a `group_by` filter the report runs one query over the fiscal year that selects the basis columns and the period figures, grouped by the basis keys, applies the empty-label replacement where relevant, and appends one total row.

**Edge cases**

- With no matching transactions the result is just the total row.
- Rows are not explicitly ordered.

**Evidence** [trends.py L230–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L230-L245) `get_data`

---
