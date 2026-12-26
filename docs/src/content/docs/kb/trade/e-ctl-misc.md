---
title: "Link queries, trends, item variants and other shared controllers"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 2
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (3,303 lines of logic in 8 files). **172 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **27 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This package holds shared server logic that many transactions and masters rely on. It defines no document types, makes no ledger postings and has no browser-side files of its own; some rules record how forms belonging to other packages call into it. It covers six areas:

1. Item variants: finding, previewing, bulk creation and keeping variants in step with attribute changes.
2. Link pickers: the searches behind lookup fields.
3. Trend reports: the shared query builder for transaction trend reports.
4. Portal: what customers and suppliers can list and open on the website.
5. Company restriction for documents that have no company field of their own.
6. Small helpers: already-mapped quantities and print layout of item and tax tables.

Rule ids below (for example [E-CTL-MISC-043](/kb/rules/e-ctl-misc-1/#e-ctl-misc-043)) point to the rules file, which holds the exact conditions.

## Entities

The package defines no document types. It works on these records owned by other packages.

| Entity | What it represents here | Key data | Relations | Rules |
|---|---|---|---|---|
| Item (template and variant) | A template and the concrete items derived from it | `has_variants`, `variant_of`, `variant_based_on`, attribute rows | Variant points to template | [E-CTL-MISC-028](/kb/rules/e-ctl-misc-1/#e-ctl-misc-028), [E-CTL-MISC-034](/kb/rules/e-ctl-misc-1/#e-ctl-misc-034) |
| Item Attribute | A dimension of variation | values with `abbr`, or numeric range and increment | Used by Item Variant Attribute rows | [E-CTL-MISC-015](/kb/rules/e-ctl-misc-1/#e-ctl-misc-015), [E-CTL-MISC-018](/kb/rules/e-ctl-misc-1/#e-ctl-misc-018) |
| Item Variant Settings | Variant behaviour switches | `allow_rename_attribute_value`, `allow_different_uom` | Read during validation and copy | [E-CTL-MISC-023](/kb/rules/e-ctl-misc-1/#e-ctl-misc-023), [E-CTL-MISC-035](/kb/rules/e-ctl-misc-1/#e-ctl-misc-035) |
| Item Manufacturer | Manufacturer and part number of an item | `manufacturer`, `manufacturer_part_no` | Identifies manufacturer variants | [E-CTL-MISC-013](/kb/rules/e-ctl-misc-1/#e-ctl-misc-013), [E-CTL-MISC-014](/kb/rules/e-ctl-misc-1/#e-ctl-misc-014) |
| Party Specific Item | Limits which items a party may be offered | item, item group or brand | Customer, Supplier and their groups | [E-CTL-MISC-069](/kb/rules/e-ctl-misc-1/#e-ctl-misc-069), [E-CTL-MISC-070](/kb/rules/e-ctl-misc-1/#e-ctl-misc-070) |
| Customer, Supplier, Portal User, Contact | Who sees what on the portal | portal user rows, contact emails | Party to user | [E-CTL-MISC-160](/kb/rules/e-ctl-misc-2/#e-ctl-misc-160), [E-CTL-MISC-162](/kb/rules/e-ctl-misc-2/#e-ctl-misc-162), [E-CTL-MISC-166](/kb/rules/e-ctl-misc-2/#e-ctl-misc-166), [E-CTL-MISC-167](/kb/rules/e-ctl-misc-2/#e-ctl-misc-167) |
| Company-less documents | Ten types restricted through links | link fields | Linked record carries the company | [E-CTL-MISC-043](/kb/rules/e-ctl-misc-1/#e-ctl-misc-043) |

## Lifecycle and states

The package owns no lifecycle. It reads document states as follows.

| Context | States counted | Rules |
|---|---|---|
| Trend reports | Submitted only; closed Sales and Purchase Orders are left out unless `include_closed_orders` | [E-CTL-MISC-121](/kb/rules/e-ctl-misc-1/#e-ctl-misc-121) |
| Portal lists | Submitted only, except Supplier Quotation and Purchase Invoice which also show drafts | [E-CTL-MISC-151](/kb/rules/e-ctl-misc-2/#e-ctl-misc-151) |
| Item picker | Not cancelled, not disabled, not a template, not past `end_of_life` | [E-CTL-MISC-063](/kb/rules/e-ctl-misc-1/#e-ctl-misc-063) |
| Delivery notes to bill | Submitted, not Stopped, Closed or Return Issued, with `per_billed` below 100 | [E-CTL-MISC-075](/kb/rules/e-ctl-misc-1/#e-ctl-misc-075) |
| Project picker | Excludes Completed, Cancelled and On hold | [E-CTL-MISC-073](/kb/rules/e-ctl-misc-1/#e-ctl-misc-073) |
| Employee and lead pickers | Active or Suspended employees; leads not Converted | [E-CTL-MISC-054](/kb/rules/e-ctl-misc-1/#e-ctl-misc-054), [E-CTL-MISC-057](/kb/rules/e-ctl-misc-1/#e-ctl-misc-057) |

## Main flows

### Finding or making one variant

1. The caller needs read permission on the template ([E-CTL-MISC-010](/kb/rules/e-ctl-misc-1/#e-ctl-misc-010)). A manufacturer-based template with a manufacturer takes the manufacturer path; otherwise at least one attribute is required ([E-CTL-MISC-011](/kb/rules/e-ctl-misc-1/#e-ctl-misc-011)).
2. Manufacturer path: reuse the variant with the same manufacturer and part number, else create and save a new Item and record the manufacturer part ([E-CTL-MISC-012](/kb/rules/e-ctl-misc-1/#e-ctl-misc-012), [E-CTL-MISC-013](/kb/rules/e-ctl-misc-1/#e-ctl-misc-013), [E-CTL-MISC-014](/kb/rules/e-ctl-misc-1/#e-ctl-misc-014)).
3. Attribute path: candidates are the intersection of items carrying each requested value ([E-CTL-MISC-027](/kb/rules/e-ctl-misc-1/#e-ctl-misc-027)); a match must have exactly the requested number of attributes ([E-CTL-MISC-026](/kb/rules/e-ctl-misc-1/#e-ctl-misc-026)).
4. A preview builds an unsaved variant: permissions and attribute rows ([E-CTL-MISC-028](/kb/rules/e-ctl-misc-1/#e-ctl-misc-028)), copied fields, image and generated code ([E-CTL-MISC-029](/kb/rules/e-ctl-misc-1/#e-ctl-misc-029)).
5. Quick entry returns an existing variant, or an unsaved and validated one ([E-CTL-MISC-042](/kb/rules/e-ctl-misc-1/#e-ctl-misc-042)). For a manufacturer-based template it goes to the lookup instead, which may save a new variant at once; the attribute path validates the values as sent and never applies the template image ([E-CTL-MISC-169](/kb/rules/e-ctl-misc-2/#e-ctl-misc-169)).

### Building a variant from its template

1. Choose the fields to copy ([E-CTL-MISC-034](/kb/rules/e-ctl-misc-1/#e-ctl-misc-034)) and remove the excluded ones ([E-CTL-MISC-035](/kb/rules/e-ctl-misc-1/#e-ctl-misc-035)).
2. Copy plain fields by value and replace child tables with fresh rows ([E-CTL-MISC-036](/kb/rules/e-ctl-misc-1/#e-ctl-misc-036)).
3. Compose the description ([E-CTL-MISC-037](/kb/rules/e-ctl-misc-1/#e-ctl-misc-037)).
4. Generate code and name from attribute abbreviations ([E-CTL-MISC-038](/kb/rules/e-ctl-misc-1/#e-ctl-misc-038), [E-CTL-MISC-040](/kb/rules/e-ctl-misc-1/#e-ctl-misc-040), [E-CTL-MISC-041](/kb/rules/e-ctl-misc-1/#e-ctl-misc-041)).

### Bulk creation

1. Check permission and the selection; refuse 600 or more combinations ([E-CTL-MISC-030](/kb/rules/e-ctl-misc-1/#e-ctl-misc-030)).
2. Fewer than 10 are created at once, otherwise queued ([E-CTL-MISC-031](/kb/rules/e-ctl-misc-1/#e-ctl-misc-031)).
3. For each combination ([E-CTL-MISC-033](/kb/rules/e-ctl-misc-1/#e-ctl-misc-033)), save a variant only if none matches ([E-CTL-MISC-032](/kb/rules/e-ctl-misc-1/#e-ctl-misc-032)).

### Attribute changes reaching variants

1. On saving an Item Attribute, detect renamed values ([E-CTL-MISC-018](/kb/rules/e-ctl-misc-1/#e-ctl-misc-018)) and rewrite them on variants in one statement ([E-CTL-MISC-019](/kb/rules/e-ctl-misc-1/#e-ctl-misc-019)).
2. Detect changed abbreviations ([E-CTL-MISC-020](/kb/rules/e-ctl-misc-1/#e-ctl-misc-020)), then recompute affected item codes ([E-CTL-MISC-021](/kb/rules/e-ctl-misc-1/#e-ctl-misc-021)). Only codes that follow the old pattern are renamed ([E-CTL-MISC-022](/kb/rules/e-ctl-misc-1/#e-ctl-misc-022), [E-CTL-MISC-039](/kb/rules/e-ctl-misc-1/#e-ctl-misc-039)).
3. Removing a value that a variant still uses is refused ([E-CTL-MISC-024](/kb/rules/e-ctl-misc-1/#e-ctl-misc-024)).

### Trend report

1. Default and check the filters ([E-CTL-MISC-117](/kb/rules/e-ctl-misc-1/#e-ctl-misc-117), [E-CTL-MISC-118](/kb/rules/e-ctl-misc-1/#e-ctl-misc-118)).
2. Build the based-on columns ([E-CTL-MISC-140](/kb/rules/e-ctl-misc-2/#e-ctl-misc-140) to [E-CTL-MISC-146](/kb/rules/e-ctl-misc-2/#e-ctl-misc-146)), the group-by column ([E-CTL-MISC-147](/kb/rules/e-ctl-misc-2/#e-ctl-misc-147)) and the period columns ([E-CTL-MISC-133](/kb/rules/e-ctl-misc-2/#e-ctl-misc-133), [E-CTL-MISC-134](/kb/rules/e-ctl-misc-2/#e-ctl-misc-134)).
3. Query submitted documents within the fiscal year ([E-CTL-MISC-122](/kb/rules/e-ctl-misc-1/#e-ctl-misc-122), [E-CTL-MISC-121](/kb/rules/e-ctl-misc-1/#e-ctl-misc-121)).
4. Without grouping, run one query and add a total row ([E-CTL-MISC-123](/kb/rules/e-ctl-misc-1/#e-ctl-misc-123), [E-CTL-MISC-130](/kb/rules/e-ctl-misc-2/#e-ctl-misc-130)).
5. With grouping, add detail rows under each based-on row and total only the based-on rows ([E-CTL-MISC-125](/kb/rules/e-ctl-misc-2/#e-ctl-misc-125), [E-CTL-MISC-127](/kb/rules/e-ctl-misc-2/#e-ctl-misc-127), [E-CTL-MISC-128](/kb/rules/e-ctl-misc-2/#e-ctl-misc-128)).

### Portal list

1. Find the parties of the user ([E-CTL-MISC-160](/kb/rules/e-ctl-misc-2/#e-ctl-misc-160), [E-CTL-MISC-161](/kb/rules/e-ctl-misc-2/#e-ctl-misc-161), [E-CTL-MISC-162](/kb/rules/e-ctl-misc-2/#e-ctl-misc-162)).
2. For website users, and for requests for quotation whoever asks, restrict by party (customers take precedence) and bypass desk permissions ([E-CTL-MISC-152](/kb/rules/e-ctl-misc-2/#e-ctl-misc-152)). In a names-only web form lookup, a user with no party falls back to their own permissions with all filters cleared ([E-CTL-MISC-178](/kb/rules/e-ctl-misc-2/#e-ctl-misc-178)).
3. Filter, search and page ([E-CTL-MISC-154](/kb/rules/e-ctl-misc-2/#e-ctl-misc-154), [E-CTL-MISC-155](/kb/rules/e-ctl-misc-2/#e-ctl-misc-155)); requests for quotation use their own query ([E-CTL-MISC-153](/kb/rules/e-ctl-misc-2/#e-ctl-misc-153), [E-CTL-MISC-156](/kb/rules/e-ctl-misc-2/#e-ctl-misc-156)).
4. Shape each row, add status indicator, item preview and progress text, exposing only listed fields ([E-CTL-MISC-007](/kb/rules/e-ctl-misc-1/#e-ctl-misc-007), [E-CTL-MISC-157](/kb/rules/e-ctl-misc-2/#e-ctl-misc-157), [E-CTL-MISC-158](/kb/rules/e-ctl-misc-2/#e-ctl-misc-158), [E-CTL-MISC-159](/kb/rules/e-ctl-misc-2/#e-ctl-misc-159), [E-CTL-MISC-179](/kb/rules/e-ctl-misc-2/#e-ctl-misc-179)).

### Page settings and web form lists

1. The portal list context supplies number format, currencies, row template and the lister ([E-CTL-MISC-148](/kb/rules/e-ctl-misc-2/#e-ctl-misc-148)).
2. Web forms of this application use the same lister ([E-CTL-MISC-149](/kb/rules/e-ctl-misc-2/#e-ctl-misc-149)) and restrict each link field to the records the lister returns for the linked type ([E-CTL-MISC-150](/kb/rules/e-ctl-misc-2/#e-ctl-misc-150)), which is only its first 20 ([E-CTL-MISC-177](/kb/rules/e-ctl-misc-2/#e-ctl-misc-177)).

### Portal access to one record

1. The shared hook is registered per type ([E-CTL-MISC-005](/kb/rules/e-ctl-misc-1/#e-ctl-misc-005)).
2. The user needs the Customer or Supplier role; the record must match the user's customers or `supplier` ([E-CTL-MISC-161](/kb/rules/e-ctl-misc-2/#e-ctl-misc-161), [E-CTL-MISC-163](/kb/rules/e-ctl-misc-2/#e-ctl-misc-163) to [E-CTL-MISC-165](/kb/rules/e-ctl-misc-2/#e-ctl-misc-165)).

## Calculations

| Calculation | How | Rules |
|---|---|---|
| Numeric attribute check | Value within `from_range` and `to_range`; the rounded remainder of (value minus `from_range`) by `increment` must be 0 or the increment | [E-CTL-MISC-016](/kb/rules/e-ctl-misc-1/#e-ctl-misc-016), [E-CTL-MISC-017](/kb/rules/e-ctl-misc-1/#e-ctl-misc-017) |
| Bulk combination count | Product of the number of selected values per attribute | [E-CTL-MISC-030](/kb/rules/e-ctl-misc-1/#e-ctl-misc-030) |
| Already mapped quantity | Sum of target row quantity per source row | [E-CTL-MISC-049](/kb/rules/e-ctl-misc-1/#e-ctl-misc-049) |
| Batch balance | Ledger rows plus bundle entries, summed per batch, kept when above 0 | [E-CTL-MISC-077](/kb/rules/e-ctl-misc-1/#e-ctl-misc-077), [E-CTL-MISC-078](/kb/rules/e-ctl-misc-1/#e-ctl-misc-078), [E-CTL-MISC-080](/kb/rules/e-ctl-misc-1/#e-ctl-misc-080) to [E-CTL-MISC-083](/kb/rules/e-ctl-misc-1/#e-ctl-misc-083) |
| Trend period ranges | 1, 3, 6 or 12 months from fiscal year start, capped at year end | [E-CTL-MISC-136](/kb/rules/e-ctl-misc-2/#e-ctl-misc-136) |
| Trend figures | Sum of `stock_qty` and of `base_net_amount` (company currency) per period and overall | [E-CTL-MISC-133](/kb/rules/e-ctl-misc-2/#e-ctl-misc-133), [E-CTL-MISC-135](/kb/rules/e-ctl-misc-2/#e-ctl-misc-135) |
| Trend transaction date | `transaction_date` or `posting_date`; optionally the bill date for invoices | [E-CTL-MISC-120](/kb/rules/e-ctl-misc-1/#e-ctl-misc-120) |
| Trend total row | Sum of numeric columns, empty as 0 | [E-CTL-MISC-130](/kb/rules/e-ctl-misc-2/#e-ctl-misc-130) |
| Portal progress | Starts at 0; adds `per_billed` unrounded and `per_delivered` rounded to 2 decimals (system rounding method) | [E-CTL-MISC-157](/kb/rules/e-ctl-misc-2/#e-ctl-misc-157) |
| Applicable item tax | Enabled, company match, started by the date, in range, highest priority per parent and tax category | [E-CTL-MISC-103](/kb/rules/e-ctl-misc-1/#e-ctl-misc-103) |

## Ledger postings

None. No function in this package writes to the general, stock, payment or tax ledgers.

## Validations by document

| Document or operation | Refused when | Rules |
|---|---|---|
| Item (variant) | Attribute value undefined (unless renaming is allowed), not a number, increment 0, or outside range or step | [E-CTL-MISC-015](/kb/rules/e-ctl-misc-1/#e-ctl-misc-015) to [E-CTL-MISC-017](/kb/rules/e-ctl-misc-1/#e-ctl-misc-017), [E-CTL-MISC-023](/kb/rules/e-ctl-misc-1/#e-ctl-misc-023) |
| Item Attribute | A removed value is still used by a variant; an abbreviation change leads to an item rename that is refused (code already taken, or no write permission) | [E-CTL-MISC-022](/kb/rules/e-ctl-misc-1/#e-ctl-misc-022), [E-CTL-MISC-024](/kb/rules/e-ctl-misc-1/#e-ctl-misc-024) |
| Variant lookup and creation | Missing permission; no attribute given; no value selected; 600 or more combinations | [E-CTL-MISC-010](/kb/rules/e-ctl-misc-1/#e-ctl-misc-010), [E-CTL-MISC-011](/kb/rules/e-ctl-misc-1/#e-ctl-misc-011), [E-CTL-MISC-028](/kb/rules/e-ctl-misc-1/#e-ctl-misc-028), [E-CTL-MISC-030](/kb/rules/e-ctl-misc-1/#e-ctl-misc-030), [E-CTL-MISC-042](/kb/rules/e-ctl-misc-1/#e-ctl-misc-042) |
| Party picker | Type not Customer or Supplier; filters not a dictionary | [E-CTL-MISC-060](/kb/rules/e-ctl-misc-1/#e-ctl-misc-060) |
| Advance account picker | Party type not Customer or Supplier | [E-CTL-MISC-112](/kb/rules/e-ctl-misc-1/#e-ctl-misc-112) |
| Batch picker | No select permission on item or warehouse | [E-CTL-MISC-076](/kb/rules/e-ctl-misc-1/#e-ctl-misc-076) |
| Manufacturer, tax template, payment term, child row, warehouse address pickers | Missing permission or a malformed argument | [E-CTL-MISC-096](/kb/rules/e-ctl-misc-1/#e-ctl-misc-096), [E-CTL-MISC-100](/kb/rules/e-ctl-misc-1/#e-ctl-misc-100), [E-CTL-MISC-105](/kb/rules/e-ctl-misc-1/#e-ctl-misc-105), [E-CTL-MISC-106](/kb/rules/e-ctl-misc-1/#e-ctl-misc-106), [E-CTL-MISC-111](/kb/rules/e-ctl-misc-1/#e-ctl-misc-111) |
| Link searches | A search field name with non-word characters | [E-CTL-MISC-009](/kb/rules/e-ctl-misc-1/#e-ctl-misc-009) |
| Raw-SQL pickers (employee, lead, tax account, item, BOM) | No read or select access to the type and nothing shared with the user | [E-CTL-MISC-168](/kb/rules/e-ctl-misc-2/#e-ctl-misc-168) |
| Portal record access | No Customer or Supplier role, or the record does not match the user's parties | [E-CTL-MISC-163](/kb/rules/e-ctl-misc-2/#e-ctl-misc-163), [E-CTL-MISC-164](/kb/rules/e-ctl-misc-2/#e-ctl-misc-164) |
| Trend filters | Mandatory filter missing, unknown fiscal year, Based On equal to Group By, bad date basis, Project basis for an unsupported type | [E-CTL-MISC-117](/kb/rules/e-ctl-misc-1/#e-ctl-misc-117), [E-CTL-MISC-118](/kb/rules/e-ctl-misc-1/#e-ctl-misc-118), [E-CTL-MISC-145](/kb/rules/e-ctl-misc-2/#e-ctl-misc-145) |

The package names three error types for variants: duplicate variant, invalid attribute value, and template used where stock is held ([E-CTL-MISC-008](/kb/rules/e-ctl-misc-1/#e-ctl-misc-008)).

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Item Variant Settings `allow_rename_attribute_value` | Variants may keep values that are not in the defined list; also changes the removal message | [E-CTL-MISC-023](/kb/rules/e-ctl-misc-1/#e-ctl-misc-023), [E-CTL-MISC-024](/kb/rules/e-ctl-misc-1/#e-ctl-misc-024) |
| Item Variant Settings `allow_different_uom` | Unit fields of saved variants are not overwritten | [E-CTL-MISC-035](/kb/rules/e-ctl-misc-1/#e-ctl-misc-035) |
| Variant Field list | Which template fields are copied, besides mandatory ones | [E-CTL-MISC-034](/kb/rules/e-ctl-misc-1/#e-ctl-misc-034) |
| Item `variant_based_on` | Chooses the attribute or manufacturer path | [E-CTL-MISC-011](/kb/rules/e-ctl-misc-1/#e-ctl-misc-011) |
| Stock Settings `allow_uom_with_conversion_rate_defined_in_item` | Unit picker offers only units defined for the item | [E-CTL-MISC-108](/kb/rules/e-ctl-misc-1/#e-ctl-misc-108) to [E-CTL-MISC-110](/kb/rules/e-ctl-misc-1/#e-ctl-misc-110) |
| Item search index enabled | Narrows the item picker to indexed candidates | [E-CTL-MISC-065](/kb/rules/e-ctl-misc-1/#e-ctl-misc-065), [E-CTL-MISC-066](/kb/rules/e-ctl-misc-1/#e-ctl-misc-066) |
| Company field `restrict_to_companies` on masters | Hides a party or item from companies not in `allowed_companies` | [E-CTL-MISC-061](/kb/rules/e-ctl-misc-1/#e-ctl-misc-061) to [E-CTL-MISC-063](/kb/rules/e-ctl-misc-1/#e-ctl-misc-063) |
| Company user permissions | Restrict documents that have no company of their own | [E-CTL-MISC-044](/kb/rules/e-ctl-misc-1/#e-ctl-misc-044) to [E-CTL-MISC-048](/kb/rules/e-ctl-misc-1/#e-ctl-misc-048) |
| Global Defaults `enable_item_search_index` | Turns the item search index on | [E-CTL-MISC-066](/kb/rules/e-ctl-misc-1/#e-ctl-misc-066) |
| User permission `hide_descendants` | Stops a company permission from covering child companies | [E-CTL-MISC-045](/kb/rules/e-ctl-misc-1/#e-ctl-misc-045) |
| Web Form `published`, `show_list`, list columns | Extra portal row columns | [E-CTL-MISC-159](/kb/rules/e-ctl-misc-2/#e-ctl-misc-159) |
| Warehouse type `show_title_field_in_link` and `title_field` | Warehouse picker searches and returns the title | [E-CTL-MISC-092](/kb/rules/e-ctl-misc-1/#e-ctl-misc-092) |
| Item naming by Naming Series | A variant without a code is named from its abbreviations | [E-CTL-MISC-038](/kb/rules/e-ctl-misc-1/#e-ctl-misc-038) |
| Accounts Settings `show_taxes_as_table_in_print`, `show_inclusive_tax_in_print` | Tax layout in print | [E-CTL-MISC-051](/kb/rules/e-ctl-misc-1/#e-ctl-misc-051), [E-CTL-MISC-052](/kb/rules/e-ctl-misc-1/#e-ctl-misc-052) |
| Print setting `compact_item_print` | Compact item table | [E-CTL-MISC-050](/kb/rules/e-ctl-misc-1/#e-ctl-misc-050), [E-CTL-MISC-053](/kb/rules/e-ctl-misc-1/#e-ctl-misc-053) |

## Scheduled and background work

There is no scheduled job. Bulk variant creation of 10 or more combinations runs on the background queue (inline in tests) ([E-CTL-MISC-031](/kb/rules/e-ctl-misc-1/#e-ctl-misc-031), [E-CTL-MISC-032](/kb/rules/e-ctl-misc-1/#e-ctl-misc-032)).

Event wiring: permission hooks for company-linked documents ([E-CTL-MISC-004](/kb/rules/e-ctl-misc-1/#e-ctl-misc-004)), portal permission hook ([E-CTL-MISC-005](/kb/rules/e-ctl-misc-1/#e-ctl-misc-005)), web form list hook ([E-CTL-MISC-149](/kb/rules/e-ctl-misc-2/#e-ctl-misc-149)), an additional print settings hook that names a missing function ([E-CTL-MISC-006](/kb/rules/e-ctl-misc-1/#e-ctl-misc-006)), print preparation ([E-CTL-MISC-050](/kb/rules/e-ctl-misc-1/#e-ctl-misc-050), [E-CTL-MISC-051](/kb/rules/e-ctl-misc-1/#e-ctl-misc-051)), Item Attribute update ([E-CTL-MISC-019](/kb/rules/e-ctl-misc-1/#e-ctl-misc-019), [E-CTL-MISC-021](/kb/rules/e-ctl-misc-1/#e-ctl-misc-021)), Customer and Supplier validation ([E-CTL-MISC-166](/kb/rules/e-ctl-misc-2/#e-ctl-misc-166)) and update ([E-CTL-MISC-167](/kb/rules/e-ctl-misc-2/#e-ctl-misc-167)).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `get_variant` | Find a variant, or make a manufacturer variant | [E-CTL-MISC-010](/kb/rules/e-ctl-misc-1/#e-ctl-misc-010), [E-CTL-MISC-011](/kb/rules/e-ctl-misc-1/#e-ctl-misc-011) |
| `create_variant` | Preview an attribute variant | [E-CTL-MISC-028](/kb/rules/e-ctl-misc-1/#e-ctl-misc-028), [E-CTL-MISC-029](/kb/rules/e-ctl-misc-1/#e-ctl-misc-029) |
| `enqueue_multiple_variant_creation` | Bulk creation | [E-CTL-MISC-030](/kb/rules/e-ctl-misc-1/#e-ctl-misc-030), [E-CTL-MISC-031](/kb/rules/e-ctl-misc-1/#e-ctl-misc-031) |
| `create_variant_doc_for_quick_entry` | Quick entry | [E-CTL-MISC-042](/kb/rules/e-ctl-misc-1/#e-ctl-misc-042) |
| `employee_query`, `lead_query` | People pickers | [E-CTL-MISC-054](/kb/rules/e-ctl-misc-1/#e-ctl-misc-054), [E-CTL-MISC-055](/kb/rules/e-ctl-misc-1/#e-ctl-misc-055), [E-CTL-MISC-057](/kb/rules/e-ctl-misc-1/#e-ctl-misc-057) |
| `tax_account_query`, `get_account_list`, `get_income_account`, `get_expense_account`, `get_party_advance_accounts` | Account pickers | [E-CTL-MISC-058](/kb/rules/e-ctl-misc-1/#e-ctl-misc-058), [E-CTL-MISC-059](/kb/rules/e-ctl-misc-1/#e-ctl-misc-059), [E-CTL-MISC-084](/kb/rules/e-ctl-misc-1/#e-ctl-misc-084), [E-CTL-MISC-087](/kb/rules/e-ctl-misc-1/#e-ctl-misc-087), [E-CTL-MISC-088](/kb/rules/e-ctl-misc-1/#e-ctl-misc-088), [E-CTL-MISC-112](/kb/rules/e-ctl-misc-1/#e-ctl-misc-112), [E-CTL-MISC-113](/kb/rules/e-ctl-misc-1/#e-ctl-misc-113) |
| `party_query` | Customer or Supplier picker | [E-CTL-MISC-060](/kb/rules/e-ctl-misc-1/#e-ctl-misc-060), [E-CTL-MISC-061](/kb/rules/e-ctl-misc-1/#e-ctl-misc-061) |
| `item_query`, `subcontracted_item_query` | Item pickers | [E-CTL-MISC-063](/kb/rules/e-ctl-misc-1/#e-ctl-misc-063) to [E-CTL-MISC-068](/kb/rules/e-ctl-misc-1/#e-ctl-misc-068), [E-CTL-MISC-071](/kb/rules/e-ctl-misc-1/#e-ctl-misc-071) |
| `bom`, `get_project_name` | BOM and project pickers | [E-CTL-MISC-072](/kb/rules/e-ctl-misc-1/#e-ctl-misc-072) to [E-CTL-MISC-074](/kb/rules/e-ctl-misc-1/#e-ctl-misc-074) |
| `get_delivery_notes_to_be_billed`, `get_purchase_receipts`, `get_purchase_invoices`, `get_blanket_orders` | Source document pickers | [E-CTL-MISC-075](/kb/rules/e-ctl-misc-1/#e-ctl-misc-075), [E-CTL-MISC-085](/kb/rules/e-ctl-misc-1/#e-ctl-misc-085), [E-CTL-MISC-086](/kb/rules/e-ctl-misc-1/#e-ctl-misc-086), [E-CTL-MISC-097](/kb/rules/e-ctl-misc-1/#e-ctl-misc-097), [E-CTL-MISC-098](/kb/rules/e-ctl-misc-1/#e-ctl-misc-098) |
| `get_batch_no`, `get_batch_numbers` | Batch pickers | [E-CTL-MISC-076](/kb/rules/e-ctl-misc-1/#e-ctl-misc-076) to [E-CTL-MISC-083](/kb/rules/e-ctl-misc-1/#e-ctl-misc-083), [E-CTL-MISC-095](/kb/rules/e-ctl-misc-1/#e-ctl-misc-095) |
| `get_filtered_dimensions`, `warehouse_query`, `get_warehouse_address` | Dimension and warehouse pickers | [E-CTL-MISC-089](/kb/rules/e-ctl-misc-1/#e-ctl-misc-089) to [E-CTL-MISC-094](/kb/rules/e-ctl-misc-1/#e-ctl-misc-094), [E-CTL-MISC-111](/kb/rules/e-ctl-misc-1/#e-ctl-misc-111) |
| `item_manufacturer_query`, `get_item_uom_query`, `get_tax_template` | Item detail pickers | [E-CTL-MISC-096](/kb/rules/e-ctl-misc-1/#e-ctl-misc-096), [E-CTL-MISC-100](/kb/rules/e-ctl-misc-1/#e-ctl-misc-100) to [E-CTL-MISC-103](/kb/rules/e-ctl-misc-1/#e-ctl-misc-103), [E-CTL-MISC-108](/kb/rules/e-ctl-misc-1/#e-ctl-misc-108) to [E-CTL-MISC-110](/kb/rules/e-ctl-misc-1/#e-ctl-misc-110) |
| `get_doctypes_for_closing` | Types that period closing may block | [E-CTL-MISC-099](/kb/rules/e-ctl-misc-1/#e-ctl-misc-099) |
| `get_payment_terms_for_references`, `get_filtered_child_rows` | Row pickers | [E-CTL-MISC-105](/kb/rules/e-ctl-misc-1/#e-ctl-misc-105) to [E-CTL-MISC-107](/kb/rules/e-ctl-misc-1/#e-ctl-misc-107) |
| `get_period_date_ranges` | Fiscal year split into periods; no permission check | [E-CTL-MISC-136](/kb/rules/e-ctl-misc-2/#e-ctl-misc-136) |

### What the forms send

These rules describe browser behaviour in other packages that decides what the methods above receive.

| Form behaviour | Rules |
|---|---|
| When the batch picker is asked for inward or expired batches, and where it gets no posting time or is not used | [E-CTL-MISC-170](/kb/rules/e-ctl-misc-2/#e-ctl-misc-170) |
| Blanket order picker: order type, party, currency and item | [E-CTL-MISC-171](/kb/rules/e-ctl-misc-2/#e-ctl-misc-171) |
| Which account filters a dimension field | [E-CTL-MISC-172](/kb/rules/e-ctl-misc-2/#e-ctl-misc-172) |
| Item rows with an item switch to the stock-aware warehouse picker | [E-CTL-MISC-173](/kb/rules/e-ctl-misc-2/#e-ctl-misc-173) |
| Tax template picker: rate, date and tax category | [E-CTL-MISC-174](/kb/rules/e-ctl-misc-2/#e-ctl-misc-174) |
| Trend report filter choices and defaults | [E-CTL-MISC-176](/kb/rules/e-ctl-misc-2/#e-ctl-misc-176) |

All link searches pass through one input guard ([E-CTL-MISC-009](/kb/rules/e-ctl-misc-1/#e-ctl-misc-009)). Selected columns follow the search fields of the type ([E-CTL-MISC-104](/kb/rules/e-ctl-misc-1/#e-ctl-misc-104)). The test for fields that ignore user permissions serves party lookups in payment entry ([E-CTL-MISC-056](/kb/rules/e-ctl-misc-1/#e-ctl-misc-056)).

## India-specific behaviour

None found in this package.

## Reports

This package has no report of its own; it supplies the engine of the transaction trend reports.

| Question | What the engine does |
|---|---|
| What it answers | Quantity and amount per period for quotations, orders, invoices, receipts and delivery notes ([E-CTL-MISC-114](/kb/rules/e-ctl-misc-1/#e-ctl-misc-114), [E-CTL-MISC-115](/kb/rules/e-ctl-misc-1/#e-ctl-misc-115), [E-CTL-MISC-120](/kb/rules/e-ctl-misc-1/#e-ctl-misc-120)); purchase orders are included |
| Filters | Fiscal year (default: containing today), company (default: user default), Based On, Group By, Period, `period_based_on`, items, `include_closed_orders` ([E-CTL-MISC-117](/kb/rules/e-ctl-misc-1/#e-ctl-misc-117) to [E-CTL-MISC-119](/kb/rules/e-ctl-misc-1/#e-ctl-misc-119), [E-CTL-MISC-121](/kb/rules/e-ctl-misc-1/#e-ctl-misc-121)). The forms default Period to Monthly and Based On to Item ([E-CTL-MISC-176](/kb/rules/e-ctl-misc-2/#e-ctl-misc-176)) |
| Columns | Based-on columns, optional group column, company currency, one Qty and Amt pair per period, total pair ([E-CTL-MISC-115](/kb/rules/e-ctl-misc-1/#e-ctl-misc-115), [E-CTL-MISC-134](/kb/rules/e-ctl-misc-2/#e-ctl-misc-134), [E-CTL-MISC-146](/kb/rules/e-ctl-misc-2/#e-ctl-misc-146)) |
| Based On | Item, Item Group, Customer, Customer Group, Supplier, Supplier Group, Territory, Project ([E-CTL-MISC-140](/kb/rules/e-ctl-misc-2/#e-ctl-misc-140) to [E-CTL-MISC-145](/kb/rules/e-ctl-misc-2/#e-ctl-misc-145)) |
| Party labels for quotations | Name and territory by `quotation_to` ([E-CTL-MISC-138](/kb/rules/e-ctl-misc-2/#e-ctl-misc-138), [E-CTL-MISC-139](/kb/rules/e-ctl-misc-2/#e-ctl-misc-139), [E-CTL-MISC-141](/kb/rules/e-ctl-misc-2/#e-ctl-misc-141)) |
| Figures | Sums of `stock_qty` and `base_net_amount`; blank where a period has no lines ([E-CTL-MISC-133](/kb/rules/e-ctl-misc-2/#e-ctl-misc-133), [E-CTL-MISC-135](/kb/rules/e-ctl-misc-2/#e-ctl-misc-135)) |
| Totals | One total row; with grouping it counts only the based-on rows ([E-CTL-MISC-128](/kb/rules/e-ctl-misc-2/#e-ctl-misc-128), [E-CTL-MISC-130](/kb/rules/e-ctl-misc-2/#e-ctl-misc-130)) |
| Permissions | Record-level restrictions of the transaction type apply ([E-CTL-MISC-129](/kb/rules/e-ctl-misc-2/#e-ctl-misc-129)) |

Other shared helpers: month titles ([E-CTL-MISC-134](/kb/rules/e-ctl-misc-2/#e-ctl-misc-134)), month names per period ([E-CTL-MISC-137](/kb/rules/e-ctl-misc-2/#e-ctl-misc-137)), trend query context ([E-CTL-MISC-116](/kb/rules/e-ctl-misc-1/#e-ctl-misc-116)), descriptive column offset ([E-CTL-MISC-127](/kb/rules/e-ctl-misc-2/#e-ctl-misc-127)), empty customer group label ([E-CTL-MISC-124](/kb/rules/e-ctl-misc-2/#e-ctl-misc-124)).

## Porting notes

- Company restriction is derived through links. On write, submit and cancel the stored links are checked as well as the new ones, so a record cannot be taken over by repointing it ([E-CTL-MISC-048](/kb/rules/e-ctl-misc-1/#e-ctl-misc-048)). Keep that double check.
- A linked record without a company is visible to everyone ([E-CTL-MISC-046](/kb/rules/e-ctl-misc-1/#e-ctl-misc-046)).
- The variant preview and the attribute-change propagation behave differently: value renames are a direct database update that does not re-validate variants ([E-CTL-MISC-019](/kb/rules/e-ctl-misc-1/#e-ctl-misc-019)).
- The attribute value cache lives for one request and must be invalidated when definitions change ([E-CTL-MISC-025](/kb/rules/e-ctl-misc-1/#e-ctl-misc-025)).
- Manufacturer variants are saved with mandatory checks off, under the caller's permissions ([E-CTL-MISC-012](/kb/rules/e-ctl-misc-1/#e-ctl-misc-012)); the Item Manufacturer record is saved ignoring permissions ([E-CTL-MISC-013](/kb/rules/e-ctl-misc-1/#e-ctl-misc-013)).
- Bulk creation saves one by one; partial failure depends on the job runner's transaction handling ([E-CTL-MISC-032](/kb/rules/e-ctl-misc-1/#e-ctl-misc-032)).
- The bulk limit refuses 600 or more although its message states 500 ([E-CTL-MISC-030](/kb/rules/e-ctl-misc-1/#e-ctl-misc-030)).
- Portal isolation rests entirely on the party filter once desk permissions are bypassed ([E-CTL-MISC-152](/kb/rules/e-ctl-misc-2/#e-ctl-misc-152)).
- A web form link restriction only knows the first 20 allowed records of the linked type, so later ones hide the rows that point to them ([E-CTL-MISC-177](/kb/rules/e-ctl-misc-2/#e-ctl-misc-177)). A names-only lookup with no party drops every filter, the status condition included ([E-CTL-MISC-178](/kb/rules/e-ctl-misc-2/#e-ctl-misc-178)).
- Portal lists ignore the requested order in the base query ([E-CTL-MISC-154](/kb/rules/e-ctl-misc-2/#e-ctl-misc-154)), and each row loads the full document ([E-CTL-MISC-157](/kb/rules/e-ctl-misc-2/#e-ctl-misc-157)).
- The batch picker pages each of its reads separately before summing, so a later page can miss part of a quantity ([E-CTL-MISC-077](/kb/rules/e-ctl-misc-1/#e-ctl-misc-077), [E-CTL-MISC-081](/kb/rules/e-ctl-misc-1/#e-ctl-misc-081)).
- The portal item name search loads matching child rows of all parties and can return duplicates and more than a page ([E-CTL-MISC-155](/kb/rules/e-ctl-misc-2/#e-ctl-misc-155)).
- Trend grouping runs one query per based-on row plus one per breakdown value ([E-CTL-MISC-127](/kb/rules/e-ctl-misc-2/#e-ctl-misc-127)).
- Project search resolves all matches before paging ([E-CTL-MISC-074](/kb/rules/e-ctl-misc-1/#e-ctl-misc-074)).
- Tax template lookup appends inherited group rows to the cached item's own tax list; copy the list instead ([E-CTL-MISC-101](/kb/rules/e-ctl-misc-1/#e-ctl-misc-101)).
- When listed batches must be excluded, the extra-batch query drops the text filter and ignores expiry ([E-CTL-MISC-079](/kb/rules/e-ctl-misc-1/#e-ctl-misc-079)).
- Several pickers have no defined order or paging ([E-CTL-MISC-088](/kb/rules/e-ctl-misc-1/#e-ctl-misc-088), [E-CTL-MISC-089](/kb/rules/e-ctl-misc-1/#e-ctl-misc-089), [E-CTL-MISC-099](/kb/rules/e-ctl-misc-1/#e-ctl-misc-099)); variant candidate and manufacturer matches have no preference order ([E-CTL-MISC-014](/kb/rules/e-ctl-misc-1/#e-ctl-misc-014), [E-CTL-MISC-026](/kb/rules/e-ctl-misc-1/#e-ctl-misc-026)).
- A leftover `use_template_image` key is treated as an attribute by the lookup, and a manufacturer template called with neither manufacturer nor attributes fails ([E-CTL-MISC-011](/kb/rules/e-ctl-misc-1/#e-ctl-misc-011)).
- The increment precision rule behaves oddly for whole numbers written without a decimal point ([E-CTL-MISC-017](/kb/rules/e-ctl-misc-1/#e-ctl-misc-017)).

## Open questions

- The hooks name a print settings method that does not exist; it appears to be left over, not verified at run time ([E-CTL-MISC-006](/kb/rules/e-ctl-misc-1/#e-ctl-misc-006)).
- No client caller of the quick-entry variant method was found ([E-CTL-MISC-042](/kb/rules/e-ctl-misc-1/#e-ctl-misc-042)).
- No caller of the month-names-per-period helper was found ([E-CTL-MISC-137](/kb/rules/e-ctl-misc-2/#e-ctl-misc-137)).
- Why the total label is quoted depends on the report grid, outside this code ([E-CTL-MISC-130](/kb/rules/e-ctl-misc-2/#e-ctl-misc-130)).
- The framework filter helpers and the search input sanitiser are outside the sources, so their exact filtering is not established ([E-CTL-MISC-009](/kb/rules/e-ctl-misc-1/#e-ctl-misc-009)).
- Not established: how an equality filter on an empty party behaves in the blanket order picker ([E-CTL-MISC-085](/kb/rules/e-ctl-misc-1/#e-ctl-misc-085)); what an empty value list in a dimension filter does ([E-CTL-MISC-090](/kb/rules/e-ctl-misc-1/#e-ctl-misc-090)); whether a warehouse title returned instead of the name is mapped back ([E-CTL-MISC-092](/kb/rules/e-ctl-misc-1/#e-ctl-misc-092)).
- No caller of the batch name picker was found ([E-CTL-MISC-095](/kb/rules/e-ctl-misc-1/#e-ctl-misc-095)).
- Not checked: whether Sales Invoice has a `bill_date` column ([E-CTL-MISC-120](/kb/rules/e-ctl-misc-1/#e-ctl-misc-120)); how empty trend keys compare ([E-CTL-MISC-127](/kb/rules/e-ctl-misc-2/#e-ctl-misc-127)); percent signs in the trend permission condition ([E-CTL-MISC-129](/kb/rules/e-ctl-misc-2/#e-ctl-misc-129)); which portal types define search fields ([E-CTL-MISC-155](/kb/rules/e-ctl-misc-2/#e-ctl-misc-155)).
- Whether a portal page lets a supplier open a Request for Quotation by another route was not established, since the type has no supplier field ([E-CTL-MISC-161](/kb/rules/e-ctl-misc-2/#e-ctl-misc-161), [E-CTL-MISC-163](/kb/rules/e-ctl-misc-2/#e-ctl-misc-163)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-ctl-misc-1/) | E-CTL-MISC-004 to E-CTL-MISC-123 |
| [Part 2](/kb/rules/e-ctl-misc-2/) | E-CTL-MISC-124 to E-CTL-MISC-179 |
