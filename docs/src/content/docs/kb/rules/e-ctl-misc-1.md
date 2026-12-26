---
title: "E-CTL-MISC: rules 001 to 120"
description: "Rule catalogue for Link queries, trends, item variants and other shared controllers, part 1 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 2 for [Link queries, trends, item variants and other shared controllers](/kb/trade/e-ctl-misc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-misc-001"></a>

### E-CTL-MISC-001 · Documents that take their company from linked records

`data-model` · trigger `permission evaluation` · applies to Activity Cost, Asset Maintenance Log, Asset Shift Allocation, Delivery Schedule Item, Packing Slip, Process Payment Reconciliation Log, Process Period Closing Voucher, Process Subscription, Project Update · confidence high

Some document types have no company field of their own, so company restrictions are derived from linked records. Activity Cost uses its employee, Asset Maintenance Log its asset maintenance, Asset Shift Allocation its asset, Delivery Schedule Item its sales order, Packing Slip its delivery note, Process Payment Reconciliation Log its reconciliation run (`process_pr`), Process Period Closing Voucher its period closing voucher (`parent_pcv`), Process Subscription its subscription and Project Update its project.

**Evidence** [linked_company_permission.py L27–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L27-L44) `<module>`

**Tests cited** `TestLinkedCompanyPermission.test_company_links_point_to_company_documents`

---

<a id="e-ctl-misc-002"></a>

### E-CTL-MISC-002 · Company links of a Bank Guarantee

`data-model` · trigger `permission evaluation` · applies to Bank Guarantee, Bank Account, Account, Project, Sales Order, Purchase Order · confidence high

A Bank Guarantee takes company restrictions from its bank account, account and project, and from the record named in `reference_docname` when `reference_doctype` is Sales Order or Purchase Order.

**Evidence** [linked_company_permission.py L31–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L31-L37) `<module>`

---

<a id="e-ctl-misc-003"></a>

### E-CTL-MISC-003 · Permission types that also check stored links

`permission` · trigger `permission evaluation` · applies to Bank Guarantee, Project Update, Packing Slip · confidence high

The permission types write, submit and cancel are treated as able to replace stored link values, so for an existing record the stored links are checked along with the new ones (the check itself is a function rule of this package).

**Evidence** [linked_company_permission.py L46–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L46-L47) `<module>`

---

<a id="e-ctl-misc-004"></a>

### E-CTL-MISC-004 · Company restriction hooks for linked-company documents

`permission` · trigger `permission_query_conditions and has_permission hooks` · applies to Activity Cost, Asset Maintenance Log, Asset Shift Allocation, Bank Guarantee, Delivery Schedule Item, Packing Slip, Process Payment Reconciliation Log, Process Period Closing Voucher, Process Subscription, Project Update · confidence high

For these ten types both list filtering and single-record access are routed to the linked-company permission functions.

**Evidence** [hooks.py L358–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L358-L367) `<module>`; [hooks.py L379–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L379-L388) `<module>`; [linked_company_permission.py L50–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L50-L60) `get_permission_query_conditions`; [linked_company_permission.py L63–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L63-L75) `has_permission`

---

<a id="e-ctl-misc-005"></a>

### E-CTL-MISC-005 · Portal record access is decided by one shared check

`permission` · trigger `has_website_permission hook` · applies to Sales Order, Quotation, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Invoice, Material Request, Delivery Note, Timesheet · confidence high

Website access to these nine document types is decided by the shared portal permission function for contacts. Issue has its own check.

**Evidence** [hooks.py L392–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L392-L402) `<module>`; [website_list_for_contact.py L319–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L319-L323) `has_website_permission`

---

<a id="e-ctl-misc-006"></a>

### E-CTL-MISC-006 · Web form list context hook and a print settings hook

`integration` · trigger `additional_print_settings and webform_list_context hooks` · applies to Print Settings, Web Form · confidence high

The application hooks route the list context of web forms to the shared portal function, which acts only for web forms of this application. The hooks also name an additional print settings method, `get_print_settings`, in the shared print settings file; that file defines no such function, and no reader of the hook was found in the framework sources.

**Open questions**

- The print settings hook appears to be left over; not verified at run time.

**Evidence** [hooks.py L119–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L119-L119) `<module>`; [hooks.py L151–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L151-L151) `<module>`; [website_list_for_contact.py L52–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L52-L55) `get_webform_list_context`; [print_settings.py L5–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/print_settings.py#L5-L8) `set_print_templates_for_item_table`

---

<a id="e-ctl-misc-007"></a>

### E-CTL-MISC-007 · Fields of a portal transaction row

`report` · trigger `website list of transactions` · applies to Sales Order, Quotation, Sales Invoice, Purchase Order, Delivery Note · confidence high

A portal list row carries only name, document status, status, modified time, currency, grand total, rounded total and the disable-rounded-total flag, plus the display values indicator colour and title, status percentage, status text and items preview.

**Evidence** [website_list_for_contact.py L15–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L15-L32) `<module>`

---

<a id="e-ctl-misc-008"></a>

### E-CTL-MISC-008 · Distinct error types for item variants

`validation` · trigger `variant validation and stock posting` · applies to Item, Item Attribute, Stock Ledger Entry · confidence high

Three refusal categories are distinguished, each a kind of validation error: a variant with the same attributes already exists, an attribute value is invalid, and an item template is used where stock is held. A template cannot have stock ledger entries.

**Evidence** [item_variant.py L17–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L17-L26) `<module>`; [stock_ledger_entry.py L352–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L352-L356) `StockLedgerEntry.validate_serial_batch_no_bundle`

---

<a id="e-ctl-misc-009"></a>

### E-CTL-MISC-009 · Search inputs are sanitised before link queries run

`validation` · trigger `api: link search methods in the shared queries controller` · applies to all transactions · confidence high

The link search methods are callable from the browser and pass through one input guard: the search field name is sanitised, the start and page length are converted to integers, and a document type that does not exist yields an empty result.

**Evidence** [queries.py L28–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L28-L29) `<module>`; [__init__.py L1585–1598](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1585-L1598) `validate_and_sanitize_search_inputs`

---

<a id="e-ctl-misc-010"></a>

### E-CTL-MISC-010 · Find an existing variant from the Item form

`permission` · trigger `api:erpnext.controllers.item_variant.get_variant, called-by:validate_variant_attributes, called-by:create_multiple_variants, called-by:create_variant_doc_for_quick_entry` · applies to Item · confidence high

The externally callable method `get_variant` accepts only POST and first requires read permission on the template Item record. It then loads the template. It returns an existing variant for the given attribute values, or makes a manufacturer variant, and nothing when no variant matches.

**Refused when**

- The user may not read the template Item: the permission check refuses the call.

**Evidence** [item_variant.py L29–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L29-L48) `get_variant`

---

<a id="e-ctl-misc-011"></a>

### E-CTL-MISC-011 · Lookup request: manufacturer path or attribute path

`validation` · trigger `called-by:get_variant` · applies to Item · confidence high

When the template `variant_based_on` is Manufacturer and a `manufacturer` was passed, the request is handed to the manufacturer variant routine and attribute arguments are ignored. Otherwise `args` given as text is parsed as JSON, and the request is refused when, after leaving out the key `use_template_image`, no attribute entry remains. The variant search then receives the unfiltered `args`.

**Refused when**

- No attribute entry other than `use_template_image` is supplied: the user is asked to specify at least one attribute.

**Edge cases**

- A `use_template_image` key left in `args` is passed on to the search as if it were an attribute.
- A manufacturer-based template called without a manufacturer and without `args` is not handled and fails.

**Evidence** [item_variant.py L50–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L50-L60) `get_variant`

---

<a id="e-ctl-misc-012"></a>

### E-CTL-MISC-012 · Manufacturer variant: reuse or create

`automation` · trigger `called-by:get_variant` · applies to Item · confidence high

If a variant of the template already exists for the manufacturer and part number, that Item is returned unchanged. Otherwise a new Item is built by copying template fields to it, its item code is the template name, a separator, the manufacturer and, when a part number is given, a second separator and the part number, made unique by appending a number if that name exists. It is saved with mandatory-field checks switched off.

**Porting notes**

- The save runs with the caller own permissions; only mandatory checks are skipped.

**Evidence** [item_variant.py L63–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L63-L81) `make_variant_based_on_manufacturer`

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

Variant attribute values are checked against `args`, which when not given is built from the item attribute rows keyed by lower-cased attribute name. Empty values are skipped. An attribute that is numeric on the template is checked against its range and increment; any other attribute must be one of its defined values, with the variant relaxation of the value check switched on.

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

The value must satisfy `from_range` &lt;= value &lt;= `to_range` and lie on an increment step counted from `from_range`. The remainder of (value minus `from_range`) modulo `increment` is rounded to a precision equal to the longest text after the last decimal point of the value and of the increment with trailing zeros removed; it must then equal 0 or the increment itself.

**Refused when**

- The value is outside the range or not on a step: the user is told the allowed range and increment for the item.

**Edge cases**

- For a number written without a decimal point, the precision rule takes the digits of the whole number (trailing zeros removed), not zero decimals.

**Formula**

remainder = round((value - from_range) mod increment, precision)

**Evidence** [item_variant.py L160–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L160-L174) `validate_is_incremental`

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

---

<a id="e-ctl-misc-021"></a>

### E-CTL-MISC-021 · Renaming variants after an abbreviation change

`automation` · trigger `called-by:ItemAttribute.on_update` · applies to Item Attribute, Item · confidence high

After the value renames, when any abbreviation changed, every distinct item that has this attribute with one of the affected values is recomputed, passing the old abbreviations keyed by attribute and value so that only codes generated by the old pattern are changed.

**Evidence** [item_variant.py L243–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L243-L261) `update_variant_item_codes_for_abbr_renames`; [item_attribute.py L49–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L49-L51) `ItemAttribute.on_update`

---

<a id="e-ctl-misc-022"></a>

### E-CTL-MISC-022 · Rebuilding a variant item code

`naming` · trigger `called-by:update_variant_item_codes_for_abbr_renames` · applies to Item · confidence high

An item without `variant_of` is left alone. When old abbreviations are supplied and the current `item_code` differs from the code the old abbreviations would give, the item was named differently and is skipped. Otherwise a new code and name are generated from the template; if there is no new code or it is unchanged nothing happens, else the Item is renamed and `item_name` is overwritten with the generated name when it differs, even if it had been edited by hand.

**Evidence** [item_variant.py L264–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L264-L286) `rename_variant_item_code`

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

All Item Attribute Value rows are read once per request, grouped by lower-cased attribute name. Numeric range data is read per template from its Item Variant Attribute rows that have `numeric_values` equal to 1 (`from_range`, `to_range`, `increment`), keyed by lower-cased attribute name, and cached per template.

**Porting notes**

- The cache lives in request flags; a port must invalidate it when attribute definitions change within the same request.

**Evidence** [item_variant.py L320–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L320-L339) `get_attribute_values`

---

<a id="e-ctl-misc-026"></a>

### E-CTL-MISC-026 · Exact variant match

`data-model` · trigger `called-by:get_variant` · applies to Item · confidence high

A variant matches when it is among the items of the template that carry the requested attribute and value pairs, is not the excluded item code, has exactly as many attribute rows as there are requested entries, and every requested pair has a row with the translated attribute name and the value as text. The first such item is returned; the candidate order is undefined.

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

**Evidence** [item_variant.py L364–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L364-L385) `create_variant`

---

<a id="e-ctl-misc-029"></a>

### E-CTL-MISC-029 · Fields, image and code of a previewed variant

`defaulting` · trigger `called-by:create_variant` · applies to Item · confidence high

`args` given as text is parsed as JSON. Template fields are then copied onto the variant, the template image is used when `use_template_image` is true and the template has one, the item code and name are generated from the template, and the document is returned without saving.

**Evidence** [item_variant.py L371–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L371-L393) `create_variant`

---

<a id="e-ctl-misc-030"></a>

### E-CTL-MISC-030 · Bulk variant creation request limits

`validation` · trigger `api:erpnext.controllers.item_variant.enqueue_multiple_variant_creation` · applies to Item · confidence high

The POST-only method requires create permission on Item. Attributes with no selected value are dropped, and the request is refused if none remain. The number of combinations is the product of the selected value counts; 600 or more is refused, although the message states a maximum of 500.

**Refused when**

- No attribute value is selected.
- The combination count is 600 or more.

**Evidence** [item_variant.py L396–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L396-L414) `enqueue_multiple_variant_creation`

---

<a id="e-ctl-misc-031"></a>

### E-CTL-MISC-031 · Bulk variant creation: immediate or queued

`automation` · trigger `api:erpnext.controllers.item_variant.enqueue_multiple_variant_creation` · applies to Item · confidence high

Fewer than 10 combinations are created at once and the number created is returned. From 10 upward the creation is put on the background queue (run inline in tests) and the text queued is returned.

**Evidence** [item_variant.py L415–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L415-L425) `enqueue_multiple_variant_creation`

---

<a id="e-ctl-misc-032"></a>

### E-CTL-MISC-032 · Creating all missing combinations

`automation` · trigger `called-by:enqueue_multiple_variant_creation` · applies to Item · confidence high

For every combination of the selected values, a variant is created and saved only when no matching variant exists. The template image is set when requested and present. The count of newly saved variants is returned; existing combinations are skipped silently.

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

Every template field that is mandatory, or is listed in Variant Field (`variant_based_on` always counts as listed), and is not excluded, is copied to the variant, child tables included. The variant `variant_of` is set to the template name and then the description is composed.

**Evidence** [item_variant.py L503–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L503-L515) `copy_attributes_to_variant`; [item.py L1919–1924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1919-L1924) `update_variants`

**Tests cited** `TestItemVariant.test_tables_in_template_copied_to_variant`

---

<a id="e-ctl-misc-035"></a>

### E-CTL-MISC-035 · Fields never copied to a variant

`defaulting` · trigger `called-by:copy_attributes_to_variant` · applies to Item · confidence high

Never copied: `naming_series`, `item_code`, `item_name`, `published_in_website`, `opening_stock`, `variant_of` and `valuation_rate`. Manufacturer-based templates also keep `manufacturer` and `manufacturer_part_no` uncopied. For an already saved variant, when Item Variant Settings `allow_different_uom` is on, `stock_uom`, `uoms`, `sales_uom` and `purchase_uom` are not copied.

**Settings**

- Item Variant Settings `allow_different_uom` protects the unit fields of saved variants.

**Evidence** [item_variant.py L518–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L518-L536) `get_fields_excluded_from_variant_copy`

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

When `description` is not among the copied fields, an empty variant description is set to empty text and nothing else changes. When it is, and the template is based on Item Attribute and the variant has attributes, a text made of the template description followed by one block per attribute (name and value) replaces the variant description unless it is already contained in it.

**Evidence** [item_variant.py L555–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L555-L569) `set_variant_description`

---

<a id="e-ctl-misc-038"></a>

### E-CTL-MISC-038 · Variant item code and name from abbreviations

`naming` · trigger `called-by:create_variant, called-by:Item.autoname, called-by:rename_variant_item_code` · applies to Item · confidence high

An existing `item_code` is kept. Otherwise, when any abbreviation is found, the code is the template item code followed by the abbreviations joined with hyphens, and the name is the template item name followed by the same suffix. With no abbreviation both stay unset.

**Conditions**

- Item naming calls this for a variant without a code only when the default `item_naming_by` is Naming Series.

**Evidence** [item_variant.py L572–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L572-L579) `make_variant_item_code`; [item.py L174–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L174-L178) `Item.autoname`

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

**Open questions**

- No client call of this method was found in the sources.

**Evidence** [item_variant.py L624–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L624-L641) `create_variant_doc_for_quick_entry`

---

<a id="e-ctl-misc-043"></a>

### E-CTL-MISC-043 · Documents that get a company through their links

`permission` · trigger `hooks: permission_query_conditions and has_permission` · applies to Activity Cost, Asset Maintenance Log, Asset Shift Allocation, Bank Guarantee, Delivery Schedule Item, Packing Slip, Process Payment Reconciliation Log, Process Period Closing Voucher, Process Subscription, Project Update · confidence high

For document types without their own company field, company restrictions are derived from linked records: Activity Cost from its `employee`; Asset Maintenance Log from `asset_maintenance`; Asset Shift Allocation from `asset`; Bank Guarantee from `bank_account`, `account`, `project` and the Sales Order or Purchase Order in `reference_docname`; Delivery Schedule Item from `sales_order`; Packing Slip from `delivery_note`; Process Payment Reconciliation Log from `process_pr`; Process Period Closing Voucher from `parent_pcv`; Process Subscription from `subscription`; Project Update from `project`.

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

The allowed companies are the Company user permissions that apply to the given document type, for the given user or the session user. With no Company user permission, or none applying to the type, there is no restriction.

**Evidence** [company_restriction.py L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L69) `get_allowed_companies`; [linked_company_permission.py L55–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L55-L57) `get_permission_query_conditions`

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

Access to a record is denied when any of its linked records belongs to a company outside the allowed set. It is allowed for unmapped types, unrestricted users, and links whose record has no company.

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

For Get Items From, the unsaved target document (given as object or JSON text) is scanned: for each item row with a value in the reference field, the row quantity, coerced to a number, is added under that source row. A source row appears in the result even when its quantity is 0, so mappers can skip rows already present. No target or no items gives an empty map.

**Formula**

mapped[source row] = sum of qty of target rows referencing it

**Evidence** [mapper.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/mapper.py#L8-L25) `get_qty_already_mapped`

**Tests cited** `TestMapper.test_get_items_from_is_idempotent`

---

<a id="e-ctl-misc-050"></a>

### E-CTL-MISC-050 · Print layout of item tables

`report` · trigger `before_print` · applies to all transactions with items · confidence high

Before printing, a document gets the item table print template and special cell templates for quantity and serial and batch bundles (also for packed and supplied items), and the compact field set `description`, `qty`, `rate`, `amount`. When the print setting `compact_item_print` is on, a combined description template is used and the column filter is installed.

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

Lists employees whose `status` is Active or Suspended and `docstatus` below 2, matching the text on the search field, name or search fields, with the caller filters. Results are ordered by the position of the text in the name, then in `employee_name`, then `idx` descending, name and employee name, paged by start and page length.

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

The test is true when the referring document type has a field marked to ignore user permissions that is a Link to the given type, or a Dynamic Link whose possible types include it or include DocType. Payment Entry uses it to decide whether to pass the party for the further check.

**Evidence** [queries.py L77–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L77-L93) `has_ignored_field`; [payment_entry.py L2547–2547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2547-L2547) `_get_outstanding_reference_documents`

---

<a id="e-ctl-misc-057"></a>

### E-CTL-MISC-057 · Lead picker

`report` · trigger `api:erpnext.controllers.queries.lead_query` · applies to Lead · confidence high

Lists leads with `docstatus` below 2 whose `status` is not Converted, matching the text on the search field, `lead_name`, `company_name` or any search field, under record permissions. Ordering is by text position in name, lead name and company name, then `idx` descending, then name and lead name, paged.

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

The list is first limited to the requested account types; when that returns nothing, the same query is run without the account type condition.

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

Permission-checked records with `docstatus` below 2 whose name, search field or other search fields contain the text are ordered by the case-insensitive position of the text in the name, then in the party name, then `idx` descending, name and party name, and paged. With a company, only parties open to that company are kept.

**Evidence** [queries.py L199–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L199-L236) `party_query`

---

<a id="e-ctl-misc-062"></a>

### E-CTL-MISC-062 · Company restriction of master records

`permission` · trigger `called-by:party_query, called-by:item_query` · applies to Customer, Supplier, Item · confidence high

A master is open to a company when its `restrict_to_companies` is 0 or one of its `allowed_companies` rows names the company.

**Evidence** [company_restriction.py L110–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L110-L123) `get_restriction_criterion`; [queries.py L233–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L233-L234) `party_query`

---

<a id="e-ctl-misc-063"></a>

### E-CTL-MISC-063 · Item picker base conditions

`report` · trigger `api:erpnext.controllers.queries.item_query, called-by:subcontracted_item_query` · applies to Item · confidence high

Items are listed only when not cancelled, `disabled` is 0, `has_variants` is 0 and `end_of_life` is later than today or empty. The text must match a search field or a barcode of the item. The caller filters, record permissions and company restriction apply.

**Evidence** [queries.py L322–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L322-L358) `item_query`; [queries.py L300–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L300-L305) `item_query`

**Tests cited** `TestQueries.test_item_query`

---

<a id="e-ctl-misc-064"></a>

### E-CTL-MISC-064 · Item picker search and display fields

`report` · trigger `api:erpnext.controllers.queries.item_query` · applies to Item · confidence high

The searched fields are the Item search fields plus the requested search field (name when empty), `item_code`, `item_group` and `item_name`. The selected columns are the extra search fields, and a description longer than 40 characters is cut to 40 followed by dots. The description is also searched only while the estimated item count is below 50000. Filters given as text are parsed as JSON.

**Evidence** [queries.py L258–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L258-L283) `item_query`; [queries.py L307–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L307-L311) `item_query`; [queries.py L253–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L253-L256) `item_query`

---

<a id="e-ctl-misc-065"></a>

### E-CTL-MISC-065 · Item picker search index shortcut

`automation` · trigger `api:erpnext.controllers.queries.item_query` · applies to Item · confidence high

When the item search index can answer, its candidate codes restrict the query; an empty candidate list returns no rows at once. When the index gives no answer the query runs unrestricted.

**Edge cases**

- Any error from the index is logged and treated as no answer.

**Evidence** [queries.py L313–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L313-L319) `item_query`; [item_search.py L285–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L285-L290) `get_item_search_candidates`

---

<a id="e-ctl-misc-066"></a>

### E-CTL-MISC-066 · When the item search index may be used

`automation` · trigger `called-by:get_item_search_candidates` · applies to Item · confidence high

The index answers only when search is enabled and the index exists, it holds every searched field, a match query can be built from the text, and it returns fewer names than the candidate limit.

**Evidence** [item_search.py L174–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L174-L188) `ItemSearch.get_candidate_item_codes`; [queries.py L314–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L314-L314) `item_query`

---

<a id="e-ctl-misc-067"></a>

### E-CTL-MISC-067 · Item picker ordering and paging

`report` · trigger `api:erpnext.controllers.queries.item_query` · applies to Item · confidence high

Rows are ordered by the position of the text in `name`, then by its position in `item_name`, then `idx` descending, `name` and `item_name`, and paged with start and page length. Rows are returned as tuples unless `as_dict` is asked.

**Evidence** [queries.py L333–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L333-L338) `item_query`; [queries.py L348–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L348-L358) `item_query`

---

<a id="e-ctl-misc-068"></a>

### E-CTL-MISC-068 · Item picker party restriction

`permission` · trigger `api:erpnext.controllers.queries.item_query` · applies to Item, Party Specific Item · confidence high

When the filters carry a `customer` or `supplier`, that party item restrictions are added (customer taken first) and the key is removed from the filters; empty party keys are just removed. A party without rules restricts nothing.

**Evidence** [queries.py L285–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L285-L298) `item_query`; [queries.py L361–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L361-L369) `get_allowed_items_cond`; [party_specific_item.py L46–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L46-L48) `get_allowed_items_condition`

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

---

<a id="e-ctl-misc-071"></a>

### E-CTL-MISC-071 · Subcontracted item picker

`report` · trigger `api:erpnext.controllers.queries.subcontracted_item_query` · applies to Item, Purchase Order, Subcontracting BOM · confidence high

The item picker is restricted to stock items (`is_stock_item` 1) that are subcontracted (`is_sub_contracted_item` 1) and have a `default_bom`, either their own or, for a variant, that of a template with variants.

**Evidence** [queries.py L377–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L377-L391) `subcontracted_item_query`

**Tests cited** `TestQueries.test_subcontracted_item_query`

---

<a id="e-ctl-misc-072"></a>

### E-CTL-MISC-072 · BOM picker

`report` · trigger `api:erpnext.controllers.queries.bom` · applies to BOM · confidence high

Lists submitted (`docstatus` 1), active (`is_active` 1) bills of materials whose search field contains the text, with caller filters and record permissions, ordered by text position in the name, `idx` descending and name. Start defaults to 0 and page length to 20.

**Evidence** [queries.py L396–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L396-L423) `bom`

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

Without text, permitted projects are listed by `idx` descending then name, paged in the database. With text, all permitted matching names are resolved first and then ranked by the position of the text in `project_name`, then `idx` descending and name, and paged; no match gives an empty list.

**Porting notes**

- The search path loads every matching name before paging.

**Evidence** [queries.py L451–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L451-L498) `get_project_name`

---

<a id="e-ctl-misc-075"></a>

### E-CTL-MISC-075 · Delivery notes available to bill

`report` · trigger `api:erpnext.controllers.queries.get_delivery_notes_to_be_billed` · applies to Delivery Note, Sales Invoice · confidence high

Lists permission-checked submitted delivery notes, not Stopped, Closed or Return Issued, containing the text in the search field, with `per_billed` below 100 and either not a return, or a zero `grand_total`, or a return against a submitted non-return note that has `per_billed` above 0. Ordered ascending by the search field and paged.

**Evidence** [queries.py L506–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L506-L543) `get_delivery_notes_to_be_billed`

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

Batch quantities from plain stock ledger rows and from serial and batch bundles are concatenated, summed per batch and kept when positive. For inward picking, other enabled batches of the item are appended.

**Evidence** [queries.py L565–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L565-L573) `get_batch_no`

---

<a id="e-ctl-misc-078"></a>

### E-CTL-MISC-078 · Summing batch quantities

`calculation` · trigger `called-by:get_batch_no` · applies to Batch · confidence high

Rows are merged by batch in the order first seen, adding the quantity column and keeping the other columns of the first row. A batch is kept only when its total is greater than 0.

**Evidence** [queries.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L595-L609) `get_filterd_batches`

---

<a id="e-ctl-misc-079"></a>

### E-CTL-MISC-079 · Extra batches without stock for inward entry

`report` · trigger `called-by:get_batch_no` · applies to Batch · confidence high

Enabled batches of the item are returned with their `batch_qty`, paged. Batches already listed are excluded. The text filter on the name is applied, but when there are listed batches to exclude it is replaced by the exclusion, so the text no longer filters. Expiry is not checked.

**Evidence** [queries.py L576–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L576-L592) `get_empty_batches`

---

<a id="e-ctl-misc-080"></a>

### E-CTL-MISC-080 · Batch balances from the stock ledger

`calculation` · trigger `called-by:get_batch_no` · applies to Batch, Stock Ledger Entry · confidence high

Non-cancelled ledger rows of the item with a batch that is enabled are summed by batch and warehouse, keeping non-zero sums. Unless `include_expired_batches` is set, batches must have no expiry date or one on or after the posting date (today when absent). Warehouse filter may be one or a list.

**Formula**

qty(batch, warehouse) = sum of actual_qty

**Evidence** [queries.py L616–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L616-L636) `get_batches_from_stock_ledger_entries`; [queries.py L645–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L645-L656) `get_batches_from_stock_ledger_entries`

---

<a id="e-ctl-misc-081"></a>

### E-CTL-MISC-081 · Batch balances as of a time and text search

`calculation` · trigger `called-by:get_batch_no` · applies to Batch, Stock Ledger Entry · confidence high

For outward picking with both posting date and posting time, only rows up to that moment count. The text must be contained in the batch name or a search field. Manufacturing and expiry dates are returned with the prefixes MFG- and EXP-. Paging applies to the grouped rows of this source alone.

**Evidence** [queries.py L634–668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L634-L668) `get_batches_from_stock_ledger_entries`; [utils.py L919–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L919-L931) `get_combine_datetime`

---

<a id="e-ctl-misc-082"></a>

### E-CTL-MISC-082 · Batch balances from bundles

`calculation` · trigger `called-by:get_batch_no` · applies to Batch, Serial and Batch Entry · confidence high

Serial and batch bundle entries linked to non-cancelled stock ledger rows of the item are summed by batch and warehouse for enabled batches, keeping non-zero sums.

**Formula**

qty(batch, warehouse) = sum of bundle entry qty

**Evidence** [queries.py L676–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L676-L698) `get_batches_from_serial_and_batch_bundle`

---

<a id="e-ctl-misc-083"></a>

### E-CTL-MISC-083 · Bundle balance filters

`calculation` · trigger `called-by:get_batch_no` · applies to Batch, Serial and Batch Entry · confidence high

The same filters as for plain ledger rows apply: the time limit for outward picking with date and time, the expiry condition unless expired batches are included, one warehouse or a list, the text match and the date labels.

**Evidence** [queries.py L700–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L700-L732) `get_batches_from_serial_and_batch_bundle`

---

<a id="e-ctl-misc-084"></a>

### E-CTL-MISC-084 · Account picker with caller filters

`report` · trigger `api:erpnext.controllers.queries.get_account_list` · applies to Account · confidence high

Dictionary or list filters are turned into list form; unless an `is_group` condition is given, group accounts are excluded. Text filters the search field. The permission-checked list returns name and parent account, paged.

**Evidence** [queries.py L737–763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L737-L763) `get_account_list`

**Tests cited** `TestQueries.test_account_query`

---

<a id="e-ctl-misc-085"></a>

### E-CTL-MISC-085 · Blanket order picker party

`defaulting` · trigger `api:erpnext.controllers.queries.get_blanket_orders` · applies to Blanket Order, Quotation · confidence high

The party is the `party` filter. When `quotation_to` is given it is turned into a customer: a Customer stays itself, a Lead, Prospect or CRM Deal gives the customer linked to it, anything else or an empty party gives none.

**Evidence** [queries.py L771–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L771-L773) `get_blanket_orders`; [quotation.py L684–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L684-L696) `get_existing_customer_name`

---

<a id="e-ctl-misc-086"></a>

### E-CTL-MISC-086 · Blanket order picker results

`report` · trigger `api:erpnext.controllers.queries.get_blanket_orders` · applies to Blanket Order · confidence high

Submitted blanket orders matching the text, the order type, the company, the party (as `customer` for Selling, else `supplier`), the item and, when given, the currency are listed with type and `to_date`, one row per order, paged. A user without read permission on Blanket Order has the item filter resolved through the item rows first.

**Evidence** [queries.py L775–805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L775-L805) `get_blanket_orders`

---

<a id="e-ctl-misc-087"></a>

### E-CTL-MISC-087 · Income account picker

`report` · trigger `api:erpnext.controllers.queries.get_income_account` · applies to Account · confidence high

Permission-checked non-group, enabled accounts that are Profit and Loss accounts or of type Income Account or Temporary, matching the text on the name and the company if given, ordered by `idx` descending then name, without paging.

**Evidence** [queries.py L815–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L815-L838) `get_income_account`

**Tests cited** `TestQueries.test_income_account_query`, `TestQueries.test_income_account_query_requires_account_permission`

---

<a id="e-ctl-misc-088"></a>

### E-CTL-MISC-088 · Expense account picker

`report` · trigger `api:erpnext.controllers.queries.get_expense_account` · applies to Account · confidence high

Permission-checked non-group, enabled accounts that are Profit and Loss accounts or of type Expense Account, Fixed Asset, Temporary, Asset Received But Not Billed or Capital Work in Progress, matching text and company. No ordering or paging is set.

**Evidence** [queries.py L899–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L899-L931) `get_expense_account`

**Tests cited** `TestQueries.test_expense_account_query`

---

<a id="e-ctl-misc-089"></a>

### E-CTL-MISC-089 · Dimension picker base filters

`report` · trigger `api:erpnext.controllers.queries.get_filtered_dimensions` · applies to Accounting Dimension · confidence high

Values of the dimension type are restricted to leaf nodes for trees, enabled records when the type has `disabled`, and the company when it has a company field; the text must match one of the search fields. The permission-checked result is de-duplicated, without paging or defined order.

**Evidence** [queries.py L850–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L850-L869) `get_filtered_dimensions`; [queries.py L884–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L884-L893) `get_filtered_dimensions`

---

<a id="e-ctl-misc-090"></a>

### E-CTL-MISC-090 · Dimension values allowed for an account

`validation` · trigger `api:erpnext.controllers.queries.get_filtered_dimensions` · applies to Accounting Dimension, Account · confidence high

When a dimension filter exists for the dimension and account, the list is limited to its listed values if it is an Allow filter, otherwise those values are excluded.

**Evidence** [queries.py L848–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L848-L849) `get_filtered_dimensions`; [queries.py L871–882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L871-L882) `get_filtered_dimensions`

---

<a id="e-ctl-misc-091"></a>

### E-CTL-MISC-091 · Building the dimension filter map

`data-model` · trigger `called-by:get_dimension_filter_map` · applies to Accounting Dimension Filter · confidence high

Only filters that are not disabled are used. Each applicable account and dimension field gets one entry holding its allow or restrict mode, mandatory flag and listed values.

**Evidence** [accounting_dimension_filter.py L71–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L71-L99) `get_dimension_filter_map`; [accounting_dimension_filter.py L109–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L109-L115) `build_map`; [queries.py L848–848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L848-L848) `get_filtered_dimensions`

---

<a id="e-ctl-misc-092"></a>

### E-CTL-MISC-092 · Warehouse picker

`report` · trigger `api:erpnext.controllers.queries.warehouse_query` · applies to Warehouse · confidence high

Warehouses whose search field contains the text are listed under record permissions with the Warehouse filters, ordered by the displayed field, paged. When the warehouse type shows its title in links, the title field is searched and displayed instead of the name.

**Evidence** [queries.py L942–979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L942-L979) `warehouse_query`

**Tests cited** `TestQueries.test_warehouse_query`

---

<a id="e-ctl-misc-093"></a>

### E-CTL-MISC-093 · Warehouse picker stock display

`report` · trigger `api:erpnext.controllers.queries.warehouse_query` · applies to Warehouse, Bin · confidence high

Only a user with read permission on Bin sees the actual quantity, rounded to 2 decimals (0 when none): bins are joined using the Bin filters, and rows are ordered by quantity descending before name. Otherwise Bin filters are ignored.

**Edge cases**

- Without an item filter on Bin a warehouse can appear once per item bin.

**Evidence** [queries.py L948–956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L948-L956) `warehouse_query`

**Tests cited** `TestQueries.test_warehouse_query_shows_stock_only_with_bin_permission`

---

<a id="e-ctl-misc-094"></a>

### E-CTL-MISC-094 · Splitting filters by document type

`data-model` · trigger `called-by:warehouse_query` · applies to Warehouse, Bin · confidence high

Each filter row is grouped under its first element, the document type it applies to.

**Evidence** [queries.py L982–987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L982-L987) `get_doctype_wise_filters`; [queries.py L940–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L940-L940) `warehouse_query`

---

<a id="e-ctl-misc-095"></a>

### E-CTL-MISC-095 · Batch name picker

`report` · trigger `api:erpnext.controllers.queries.get_batch_numbers` · applies to Batch · confidence high

Lists permitted, enabled batches whose name contains the text, optionally of one `item`, that have no expiry date or one not before today, returning `batch_id` ordered by it, paged.

**Evidence** [queries.py L994–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L994-L1008) `get_batch_numbers`

---

<a id="e-ctl-misc-096"></a>

### E-CTL-MISC-096 · Manufacturer picker for an item

`permission` · trigger `api:erpnext.controllers.queries.item_manufacturer_query` · applies to Item Manufacturer · confidence high

Without a single text `item_code` the result is empty. Otherwise read permission on the item is required and its manufacturers matching the text are returned with their part numbers, paged.

**Refused when**

- The user may not read the item: refused.

**Evidence** [queries.py L1014–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1014-L1032) `item_manufacturer_query`

**Tests cited** `TestQueries.test_item_manufacturer_query_requires_item_read_permission`, `TestQueries.test_item_manufacturer_query_needs_a_single_item_code`

---

<a id="e-ctl-misc-097"></a>

### E-CTL-MISC-097 · Purchase Receipt picker

`report` · trigger `api:erpnext.controllers.queries.get_purchase_receipts` · applies to Purchase Receipt, Asset · confidence high

Lists permitted submitted records of type Purchase Receipt whose name contains the text, one row per name ordered by name, paged. With an `item_code` filter only records containing the item are kept; a user without read permission on the type has the matching parent names resolved from the item rows first, with an empty name standing for none.

**Evidence** [queries.py L1037–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1037-L1065) `get_purchase_receipts`

---

<a id="e-ctl-misc-098"></a>

### E-CTL-MISC-098 · Purchase Invoice picker

`report` · trigger `api:erpnext.controllers.queries.get_purchase_invoices` · applies to Purchase Invoice, Asset · confidence high

Lists permitted submitted records of type Purchase Invoice whose name contains the text, one row per name ordered by name, paged. With an `item_code` filter only records containing the item are kept; a user without read permission on the type has the matching parent names resolved from the item rows first, with an empty name standing for none.

**Evidence** [queries.py L1070–1098](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1070-L1098) `get_purchase_invoices`

---

<a id="e-ctl-misc-099"></a>

### E-CTL-MISC-099 · Period closing document type picker

`report` · trigger `api:erpnext.controllers.queries.get_doctypes_for_closing` · applies to Accounting Period · confidence high

The document types registered under the `period_closing_doctypes` hook are returned, filtered by case-insensitive text, without duplicates and in no defined order.

**Evidence** [queries.py L1103–1107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1103-L1107) `get_doctypes_for_closing`; [hooks.py L406–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L406-L412) `<module>`

---

<a id="e-ctl-misc-100"></a>

### E-CTL-MISC-100 · Tax template picker checks

`permission` · trigger `api:erpnext.controllers.queries.get_tax_template` · applies to Item Tax Template · confidence high

The item code must be a single text and the item group text or absent, and the user needs read permission on the item.

**Refused when**

- Item code or item group is not a plain value: refused as a permission error.
- The user may not read the item: refused.

**Evidence** [queries.py L1113–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1113-L1121) `get_tax_template`

**Tests cited** `TestQueries.test_tax_template_query_requires_item_read_permission`

---

<a id="e-ctl-misc-101"></a>

### E-CTL-MISC-101 · Tax templates when item and groups define none

`report` · trigger `api:erpnext.controllers.queries.get_tax_template` · applies to Item Tax Template, Item Group · confidence high

The item tax rows are combined with those of the given item group and all its parent groups. When there are none, all permitted enabled templates of the company are listed, the text being matched on name, title field and search fields.

**Porting notes**

- The inherited rows are appended to the tax list of the cached Item document itself; a port should copy the list first.

**Evidence** [queries.py L1121–1148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1121-L1148) `get_tax_template`

**Tests cited** `TestQueries.test_tax_template_query_applies_company_user_permission`

---

<a id="e-ctl-misc-102"></a>

### E-CTL-MISC-102 · Tax templates valid for an item

`report` · trigger `api:erpnext.controllers.queries.get_tax_template` · applies to Item Tax Template, Item · confidence high

When tax rows exist, the valid ones are chosen for the date (`valid_from` filter, second element if a list), tax category, company and net rate. Their distinct template names containing the text are then listed with permissions; none gives an empty list.

**Evidence** [queries.py L1150–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1150-L1170) `get_tax_template`; [get_item_details.py L1031–1037](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1031-L1037) `_get_item_tax_template`

---

<a id="e-ctl-misc-103"></a>

### E-CTL-MISC-103 · Which item tax rows are applicable and latest

`calculation` · trigger `called-by:_get_item_tax_template` · applies to Item Tax Template, Item · confidence high

A tax row applies when its template is enabled and belongs to the company, its validity start is not after the bill, posting or transaction date, and it is within its valid range. Among rows of the same parent and tax category only those with the highest priority are kept.

**Evidence** [get_item_details.py L1050–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1050-L1065) `get_applicable_item_taxes`; [get_item_details.py L1068–1077](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1068-L1077) `get_latest_item_taxes`; [queries.py L1164–1164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1164-L1164) `get_tax_template`

---

<a id="e-ctl-misc-104"></a>

### E-CTL-MISC-104 · Columns of a link picker

`data-model` · trigger `called-by:link queries` · applies to all · confidence high

The selected fields are the given fields followed by the document type search fields, with the title field inserted as second entry when missing, duplicates removed in order.

**Evidence** [queries.py L1173–1182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1173-L1182) `get_fields`

---

<a id="e-ctl-misc-105"></a>

### E-CTL-MISC-105 · Payment term picker

`permission` · trigger `api:erpnext.controllers.queries.get_payment_terms_for_references` · applies to Payment Entry, Payment Schedule · confidence high

Without filters or a `reference` the result is empty. The reference must be a plain name. Its parent type is the `reference_doctype` filter or else taken from the payment schedule rows; if unknown the result is empty. After checking permission on that document, its payment terms are returned up to the page length (start and text are ignored).

**Refused when**

- The reference is not a plain text value: refused.
- The user may not access the referenced document: refused.

**Evidence** [queries.py L1188–1216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1188-L1216) `get_payment_terms_for_references`

---

<a id="e-ctl-misc-106"></a>

### E-CTL-MISC-106 · Child row picker checks

`permission` · trigger `api:erpnext.controllers.queries.get_filtered_child_rows` · applies to all child tables · confidence high

A plain parent name is required and the searched type must be a child table. The parent type is read from the rows; if there are no rows or the parent does not exist the result is empty. The user needs permission on the child type through that parent type and on the parent record.

**Refused when**

- No plain parent name is given.
- The type is not a child table.
- The user lacks permission on the child type through the parent type.
- The user lacks permission on the parent record.

**Evidence** [queries.py L1222–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1222-L1244) `get_filtered_child_rows`

**Tests cited** `TestQueries.test_get_filtered_child_rows_checks_linked_document_permission`

---

<a id="e-ctl-misc-107"></a>

### E-CTL-MISC-107 · Child row picker results

`report` · trigger `api:erpnext.controllers.queries.get_filtered_child_rows` · applies to all child tables · confidence high

The filtered rows are returned labelled with # plus row number and item code, ordered by row number and paged. Text is matched as a prefix on the row number (ignoring #), item code or row name.

**Evidence** [queries.py L1246–1263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1246-L1263) `get_filtered_child_rows`

---

<a id="e-ctl-misc-108"></a>

### E-CTL-MISC-108 · Item unit picker restricted to item units

`validation` · trigger `api:erpnext.controllers.queries.get_item_uom_query` · applies to UOM, Item · confidence high

When Stock Settings `allow_uom_with_conversion_rate_defined_in_item` is on, an `item_code` the user may list is required, else nothing is returned. The allowed units and factors containing the text are returned, paged.

**Settings**

- Stock Settings `allow_uom_with_conversion_rate_defined_in_item` restricts units.

**Evidence** [queries.py L1269–1278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1269-L1278) `get_item_uom_query`

**Tests cited** `TestQueries.test_default_uoms`

---

<a id="e-ctl-misc-109"></a>

### E-CTL-MISC-109 · Units allowed for an item

`data-model` · trigger `called-by:get_item_uom_query` · applies to Item, UOM Conversion Detail · confidence high

The allowed units are the stock unit with factor 1.0, the conversions of the template when its stock unit equals the item stock unit, and the item own conversions, which override. Conversions with factor not above 0 are ignored.

**Evidence** [item.py L1842–1855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1842-L1855) `get_allowed_uoms`; [item.py L1858–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1858-L1875) `get_uom_conversions`; [queries.py L1277–1277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1277-L1277) `get_item_uom_query`

---

<a id="e-ctl-misc-110"></a>

### E-CTL-MISC-110 · Item unit picker without restriction

`report` · trigger `api:erpnext.controllers.queries.get_item_uom_query` · applies to UOM · confidence high

With the setting off, permitted enabled units whose name contains the text are listed, paged.

**Evidence** [queries.py L1280–1287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1280-L1287) `get_item_uom_query`

---

<a id="e-ctl-misc-111"></a>

### E-CTL-MISC-111 · Warehouse address picker

`permission` · trigger `api:erpnext.controllers.queries.get_warehouse_address` · applies to Address, Warehouse · confidence high

Without a plain warehouse name the result is empty. The user needs read permission on the warehouse. Enabled records of the searched type linked to the warehouse through a dynamic link and matching the text are listed, paged.

**Refused when**

- The user may not read the warehouse: refused.

**Evidence** [queries.py L1293–1315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1293-L1315) `get_warehouse_address`

**Tests cited** `TestQueries.test_warehouse_address_query_requires_warehouse_read_permission`

---

<a id="e-ctl-misc-112"></a>

### E-CTL-MISC-112 · Advance account picker currencies

`validation` · trigger `api:erpnext.controllers.queries.get_party_advance_accounts` · applies to Customer, Supplier, Account · confidence high

The party type must be Customer or Supplier. Allowed currencies are the party currency and the company default currency; when the row account is set they are narrowed to that account currency. Empty values are dropped and with no currency left the result is empty.

**Refused when**

- The party type is neither Customer nor Supplier.

**Evidence** [queries.py L1325–1340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1325-L1340) `get_party_advance_accounts`

---

<a id="e-ctl-misc-113"></a>

### E-CTL-MISC-113 · Advance account picker results

`report` · trigger `api:erpnext.controllers.queries.get_party_advance_accounts` · applies to Account · confidence high

Permitted non-group, enabled accounts of the company in an allowed currency are listed by name, paged: for a Customer those with account type Receivable and root type Liability, for a Supplier those with account type Payable and root type Asset.

**Evidence** [queries.py L1342–1358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1342-L1358) `get_party_advance_accounts`

---

<a id="e-ctl-misc-114"></a>

### E-CTL-MISC-114 · Source tables of a trend report

`data-model` · trigger `called-by:trend reports` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

A trend report reads the transaction document type joined to its item table, named as the type followed by Item.

**Evidence** [trends.py L18–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L18-L20) `get_tables`

---

<a id="e-ctl-misc-115"></a>

### E-CTL-MISC-115 · Trend report columns

`report` · trigger `called-by:trend reports` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

After filter validation the columns are the based-on columns, then the group-by columns when a grouping is chosen, then the period columns, then total quantity and total amount (a currency column).

**Evidence** [trends.py L23–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L23-L44) `get_columns`

---

<a id="e-ctl-misc-116"></a>

### E-CTL-MISC-116 · Trend query context

`data-model` · trigger `called-by:trend reports` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

The query context carries the based-on selection, grouping and joins, the period selection, the columns, the transaction type and the company default currency, which is null without a company.

**Evidence** [trends.py L46–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L46-L59) `get_columns`

---

<a id="e-ctl-misc-117"></a>

### E-CTL-MISC-117 · Trend filter defaults and checks

`validation` · trigger `called-by:get_columns` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

A missing `fiscal_year` becomes the fiscal year containing today and a missing company the user default company. The filters Fiscal Year, Based On, Period and Company are mandatory, the fiscal year must exist, and Based On and Group By must differ.

**Refused when**

- A mandatory filter is missing.
- The fiscal year does not exist.
- Based On equals Group By.

**Evidence** [trends.py L62–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L62-L75) `validate_filters`

---

<a id="e-ctl-misc-118"></a>

### E-CTL-MISC-118 · Trend period date basis filter

`validation` · trigger `called-by:get_columns` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

A given `period_based_on` must be `bill_date` or `posting_date`.

**Refused when**

- The value is neither Posting Date nor Billing Date.

**Evidence** [trends.py L77–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L77-L83) `validate_filters`

---

<a id="e-ctl-misc-119"></a>

### E-CTL-MISC-119 · Trend item filter

`report` · trigger `called-by:get_conditions` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

The `item_code` filter may be one code or a list; absent means no item restriction.

**Evidence** [trends.py L86–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L86-L91) `get_item_codes`

---

<a id="e-ctl-misc-120"></a>

### E-CTL-MISC-120 · Date used to place a transaction in a period

`calculation` · trigger `called-by:get_base_query` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

Quotations and orders use `transaction_date`. Invoices, receipts and delivery notes use `posting_date`; for Sales Invoice and Purchase Invoice with `period_based_on` equal to `bill_date`, the bill date is used, falling back to the posting date.

**Evidence** [trends.py L94–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L94-L102) `get_trans_date`

---
