---
title: "E-STK-ITEM: rules 001 to 120"
description: "Rule catalogue for Items, item details lookup, prices, warehouses and stock settings, part 1 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 5 for [Items, item details lookup, prices, warehouses and stock settings](/kb/inventory/e-stk-item/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-item-001"></a>

### E-STK-ITEM-001 · List visibility by company

`permission` · trigger `called-by:get_permission_query_conditions` · applies to Company Restriction, Item, Customer, Supplier · confidence high

For Item, Customer and Supplier queries use the specified user or session user. Without a document type or applicable Company user permissions return no condition, treating an empty allowed set as unrestricted. Otherwise include masters with `restrict_to_companies` equal to zero or an `allowed_companies` child matching parent type, name and any permitted company.

**Conditions**

- For Item, Customer and Supplier queries use the specified user or session user.
- Without a document type or applicable Company user permissions return no condition, treating an empty allowed set as unrestricted.
- Otherwise include masters with `restrict_to_companies` equal to zero or an `allowed_companies` child matching parent type, name and any permitted company.

**Steps**

1. For Item, Customer and Supplier queries use the specified user or session user.
2. Without a document type or applicable Company user permissions return no condition, treating an empty allowed set as unrestricted.
3. Otherwise include masters with `restrict_to_companies` equal to zero or an `allowed_companies` child matching parent type, name and any permitted company.

**Edge cases**

- Without a document type or applicable Company user permissions return no condition, treating an empty allowed set as unrestricted.
- Otherwise include masters with `restrict_to_companies` equal to zero or an `allowed_companies` child matching parent type, name and any permitted company.

**Evidence** [company_restriction.py L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L69) `get_allowed_companies`; [company_restriction.py L72–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L72-L80) `get_permission_query_conditions`; [company_restriction.py L110–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L110-L123) `get_restriction_criterion`; [company_restriction.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L14-L14) `<module>`; [hooks.py L355–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L355-L357) `<module>`

**Tests cited** `TestCompanyRestriction.test_unrestricted_party_ignores_company_permission`, `TestCompanyRestriction.test_unrestricted_item_is_not_blocked`

---

<a id="e-stk-item-002"></a>

### E-STK-ITEM-002 · Document permission

`permission` · trigger `called-by:has_permission` · applies to Company Restriction, Item, Customer, Supplier · confidence high

Allow unrestricted documents and users without applicable company constraints regardless of permission type. Otherwise at least one `allowed_companies` row must overlap the user's permitted companies.

**Conditions**

- Allow unrestricted documents and users without applicable company constraints regardless of permission type.
- Otherwise at least one `allowed_companies` row must overlap the user's permitted companies.

**Edge cases**

- Otherwise at least one `allowed_companies` row must overlap the user's permitted companies.

**Evidence** [company_restriction.py L126–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L126-L134) `has_permission`; [company_restriction.py L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L69) `get_allowed_companies`; [hooks.py L376–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L376-L378) `<module>`

**Tests cited** `TestCompanyRestriction.test_unrestricted_party_ignores_company_permission`

---

<a id="e-stk-item-003"></a>

### E-STK-ITEM-003 · Linked name filter

`permission` · trigger `called-by:get_allowed_masters_condition` · applies to Company Restriction, Item, Customer, Supplier · confidence high

For a field referencing Item, Customer or Supplier, restrict names to masters with restrictions off or matching allowed company rows. Skip this condition without applicable company permissions or when the type is absent from distinct restriction parent types for `allowed_companies`.

**Conditions**

- For a field referencing Item, Customer or Supplier, restrict names to masters with restrictions off or matching allowed company rows.
- Skip this condition without applicable company permissions or when the type is absent from distinct restriction parent types for `allowed_companies`.

**Edge cases**

- Skip this condition without applicable company permissions or when the type is absent from distinct restriction parent types for `allowed_companies`.
- When no restriction row exists for any record of that master type, no name condition is added at all, so a master with `restrict_to_companies` set but no rows is still listed by these linked-name filters, although the list condition and the document check would hide it.

**Evidence** [company_restriction.py L83–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L83-L97) `get_allowed_masters_condition`; [company_restriction.py L155–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L155-L161) `get_restricted_master_doctypes`; [company_restriction.py L110–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L110-L123) `get_restriction_criterion`; [company_restriction.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L14-L14) `<module>`

**Tests cited** `TestCompanyRestriction.test_item_prices_report_hides_restricted_items`, `TestCompanyRestriction.test_variant_reports_hide_restricted_variants`

---

<a id="e-stk-item-004"></a>

### E-STK-ITEM-004 · Remove hidden results

`permission` · trigger `called-by:remove_restricted_masters` · applies to Company Restriction, Item, Customer, Supplier · confidence high

Collect unique nonempty referenced names. Without names or a restriction condition preserve the input. Otherwise query the permitted subset and keep only rows whose value belongs to it, dropping blanks and preserving order.

**Conditions**

- Without names or a restriction condition preserve the input.
- Otherwise query the permitted subset and keep only rows whose value belongs to it, dropping blanks and preserving order.
- Collect unique nonempty referenced names.

**Steps**

1. Collect unique nonempty referenced names.
2. Without names or a restriction condition preserve the input.
3. Otherwise query the permitted subset and keep only rows whose value belongs to it, dropping blanks and preserving order.

**Edge cases**

- Otherwise query the permitted subset and keep only rows whose value belongs to it, dropping blanks and preserving order.

**Evidence** [company_restriction.py L100–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L100-L107) `remove_restricted_masters`; [company_restriction.py L83–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L83-L97) `get_allowed_masters_condition`

**Tests cited** `TestCompanyRestriction.test_variant_details_hides_restricted_templates`

---

<a id="e-stk-item-005"></a>

### E-STK-ITEM-005 · Discover inherited restrictions

`permission` · trigger `called-by:get_inherited_master_links` · applies to Company Restriction, Item, Customer, Supplier · confidence high

Exclude Item, Customer, Supplier, child and singleton documents from inheritance. Else take their direct link fields targeting those masters and expand each dynamic link into a candidate per master type controlled by its type field.

**Evidence** [company_restriction.py L193–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L193-L198) `get_inherited_master_links`; [company_restriction.py L201–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L201-L212) `get_master_links`; [company_restriction.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L14-L14) `<module>`

**Tests cited** `TestCompanyRestriction.test_dynamic_link_inherits_master_company_restriction`

---

<a id="e-stk-item-006"></a>

### E-STK-ITEM-006 · Inherited list access

`permission` · trigger `called-by:get_inherited_permission_query_conditions` · applies to all transactions · confidence high

For a supplied type intersect inherited link checks only for masters with applicable user company limits and restriction rows. No checks means no filter. A link passes if blank including null, if its dynamic type differs including blank, or if its name is outside the set failing the master restriction predicate. Without a document type, the permission hook returns no restriction.

**Conditions**

- For a supplied type intersect inherited link checks only for masters with applicable user company limits and restriction rows.
- A link passes if blank including null, if its dynamic type differs including blank, or if its name is outside the set failing the master restriction predicate.
- Without a document type, the permission hook returns no restriction.

**Steps**

1. For a supplied type intersect inherited link checks only for masters with applicable user company limits and restriction rows.
2. No checks means no filter.
3. A link passes if blank including null, if its dynamic type differs including blank, or if its name is outside the set failing the master restriction predicate.
4. Without a document type, the permission hook returns no restriction.

**Edge cases**

- No checks means no filter.
- A link passes if blank including null, if its dynamic type differs including blank, or if its name is outside the set failing the master restriction predicate.
- Without a document type, the permission hook returns no restriction.
- A master type with no restriction row anywhere is not filtered on inherited lists, even if one of its masters is restricted and has no row; opening the dependent document is still denied by the document check.

**Evidence** [company_restriction.py L137–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L137-L152) `get_inherited_permission_query_conditions`; [company_restriction.py L164–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L164-L176) `get_linked_master_criterion`; [company_restriction.py L155–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L155-L161) `get_restricted_master_doctypes`; [company_restriction.py L110–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L110-L123) `get_restriction_criterion`; [hooks.py L368–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L368-L368) `<module>`; [company_restriction.py L293–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L293-L312) `get_blocked_masters`

**Tests cited** `TestCompanyRestriction.test_item_price_inherits_item_company_restriction`, `TestCompanyRestriction.test_item_price_is_visible_without_company_permission`, `TestCompanyRestriction.test_optional_company_record_inherits_master_company_restriction`, `TestCompanyRestriction.test_transaction_hides_when_master_is_restricted_later`

---

<a id="e-stk-item-007"></a>

### E-STK-ITEM-007 · Inherited document access

`permission` · trigger `called-by:has_inherited_permission` · applies to all transactions · confidence high

For a document with inheritable links collect only its own nonempty references with matching dynamic types, grouped into sets by master type. Deny any permission type if any set contains a restricted master lacking a row for the user's applicable companies. Skip types without applicable limits and allow when nothing blocks access.

**Conditions**

- For a document with inheritable links collect only its own nonempty references with matching dynamic types, grouped into sets by master type.
- Deny any permission type if any set contains a restricted master lacking a row for the user's applicable companies.
- Skip types without applicable limits and allow when nothing blocks access.

**Steps**

1. For a document with inheritable links collect only its own nonempty references with matching dynamic types, grouped into sets by master type.
2. Deny any permission type if any set contains a restricted master lacking a row for the user's applicable companies.
3. Skip types without applicable limits and allow when nothing blocks access.

**Edge cases**

- Only links on the document itself are examined; links held in its child tables are not, unlike the transaction save check.

**Evidence** [company_restriction.py L179–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L179-L190) `has_inherited_permission`; [company_restriction.py L283–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L283-L290) `collect_master_references`; [company_restriction.py L293–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L293-L312) `get_blocked_masters`; [hooks.py L389–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L389-L389) `<module>`

**Tests cited** `TestCompanyRestriction.test_dynamic_link_inherits_master_company_restriction`

---

<a id="e-stk-item-008"></a>

### E-STK-ITEM-008 · Restriction row requirement

`validation` · trigger `validate` · applies to Company Restriction, Item, Customer, Supplier · confidence high

When restriction is off, clear `allowed_companies`. When restriction is on and no rows exist, reject for missing companies unless `ignore_mandatory` is set.

**Conditions**

- When restriction is off, clear `allowed_companies`.
- When restriction is on and no rows exist, reject for missing companies unless `ignore_mandatory` is set.

**Refused when**

- Saving is refused with a mandatory-field error when `restrict_to_companies` is set, `allowed_companies` is empty and mandatory checks are not being ignored.

**Edge cases**

- When restriction is on and no rows exist, reject for missing companies unless `ignore_mandatory` is set.
- The requirement is checked even when permissions are ignored, because it runs before that bypass.

**Evidence** [company_restriction.py L215–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L215-L223) `validate_allowed_companies`; [hooks.py L444–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L444-L446) `<module>`

**Tests cited** `TestCompanyRestriction.test_allowed_companies_is_mandatory_when_restricted`

---

<a id="e-stk-item-009"></a>

### E-STK-ITEM-009 · Restriction editing

`permission` · trigger `validate` · applies to Company Restriction, Item, Customer, Supplier · confidence high

Skip company access checks under `ignore_permissions` or without applicable user limits. Compare prior and current company sets, using empty sets for missing rows. Reject adding or removing any company outside the session user's allowed set and identify that company.

**Conditions**

- Skip company access checks under `ignore_permissions` or without applicable user limits.
- Compare prior and current company sets, using empty sets for missing rows.
- Reject adding or removing any company outside the session user's allowed set and identify that company.

**Steps**

1. Skip company access checks under `ignore_permissions` or without applicable user limits.
2. Compare prior and current company sets, using empty sets for missing rows.
3. Reject adding or removing any company outside the session user's allowed set and identify that company.

**Refused when**

- Adding or removing a company outside the user permitted companies is refused with a permission error that names the company.

**Edge cases**

- Compare prior and current company sets, using empty sets for missing rows.
- On a first save there is no previous document, so every listed company counts as added.

**Evidence** [company_restriction.py L224–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L224-L241) `validate_allowed_companies`; [hooks.py L444–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L444-L446) `<module>`

**Tests cited** `TestCompanyRestriction.test_restriction_fields_require_permlevel_access`

---

<a id="e-stk-item-010"></a>

### E-STK-ITEM-010 · Transaction scope

`validation` · trigger `validate` · applies to all transactions · confidence high

On validation of any document, the company restriction check runs for every document type except those whose definition is marked `in_create` (records users cannot create by hand) and the exempt types: Asset, Bank Transaction, Communication, Exchange Rate Revaluation, Landed Cost Voucher, POS Closing Entry, POS Invoice Merge Log, Payment Reconciliation, Process Payment Reconciliation, Repost Accounting Ledger, Repost Item Valuation, Repost Payment Ledger, Serial No, Serial and Batch Bundle and Unreconcile Payment. It also stops unless the type has a field `company` that is a link to Company and the field holds a value. It then collects the distinct Item, Customer and Supplier references on the document and on every populated child table, counting a dynamic link only when its type field names that master type, and checks each set against the document company.

**Conditions**

- The hook is registered for all document types on `validate`.

**Steps**

1. Skip metadata under creation, missing or empty company links and fields other than a Company link named company.
2. Exempt Asset, Bank Transaction, Communication, Exchange Rate Revaluation, Landed Cost Voucher, POS Closing Entry, POS Invoice Merge Log, Payment Reconciliation, Process Payment Reconciliation, Repost Accounting Ledger, Repost Item Valuation, Repost Payment Ledger, Serial No, Serial and Batch Bundle and Unreconcile Payment.
3. Otherwise collect distinct Item, Customer and Supplier references on the parent and every populated child table, including dynamic links only for their selected types.
4. Check each set against the transaction company.

**Edge cases**

- Skip metadata under creation, missing or empty company links and fields other than a Company link named company.
- Otherwise collect distinct Item, Customer and Supplier references on the parent and every populated child table, including dynamic links only for their selected types.

**Evidence** [company_restriction.py L244–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L244-L257) `validate_transaction_company`; [company_restriction.py L16–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L16-L34) `<module>`; [company_restriction.py L273–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L273-L280) `get_master_references`; [company_restriction.py L283–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L283-L290) `collect_master_references`; [company_restriction.py L201–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L201-L212) `get_master_links`; [company_restriction.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L14-L14) `<module>`; [hooks.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L429-L435) `<module>`

**Tests cited** `TestCompanyRestriction.test_restricted_item_blocks_transaction_in_other_company`, `TestCompanyRestriction.test_restricted_customer_blocks_transaction_in_other_company`, `TestCompanyRestriction.test_restricted_supplier_blocks_transaction_in_other_company`, `TestCompanyRestriction.test_communication_ignores_company_restriction`, `TestCompanyRestriction.test_cancel_works_after_restriction_change`

---

<a id="e-stk-item-011"></a>

### E-STK-ITEM-011 · Company mismatch

`validation` · trigger `validate` · applies to all transactions · confidence high

Query the sorted candidate names with `restrict_to_companies` enabled. If any exist, subtract parents with `allowed_companies` rows matching type, name and one of the supplied companies and sort the difference. For a transaction reject a nonempty difference and identify the incompatible master names, type and company.

**Conditions**

- If any exist, subtract parents with `allowed_companies` rows matching type, name and one of the supplied companies and sort the difference.
- For a transaction reject a nonempty difference and identify the incompatible master names, type and company.
- Query the sorted candidate names with `restrict_to_companies` enabled.

**Steps**

1. Query the sorted candidate names with `restrict_to_companies` enabled.
2. If any exist, subtract parents with `allowed_companies` rows matching type, name and one of the supplied companies and sort the difference.
3. For a transaction reject a nonempty difference and identify the incompatible master names, type and company.

**Refused when**

- The save is refused when a referenced Item, Customer or Supplier is restricted and has no row for the document company; the message lists the master names, the master type and the company.

**Edge cases**

- A master with `restrict_to_companies` set and no rows at all is blocked for every company.

**Evidence** [company_restriction.py L260–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L260-L270) `validate_masters_for_company`; [company_restriction.py L293–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L293-L312) `get_blocked_masters`

**Tests cited** `TestCompanyRestriction.test_restricted_item_blocks_transaction_in_other_company`, `TestCompanyRestriction.test_restricted_customer_blocks_transaction_in_other_company`, `TestCompanyRestriction.test_restricted_supplier_blocks_transaction_in_other_company`, `TestCompanyRestriction.test_get_party_details_checks_transaction_company_restriction`

---

<a id="e-stk-item-012"></a>

### E-STK-ITEM-012 · Company picker

`permission` · trigger `api:erpnext.stock.doctype.company_restriction.company_restriction.company_query` · applies to Company Restriction, Item, Customer, Supplier · confidence high

Parse optional filters or start empty. Append a Company name substring match to list filters or replace the name criterion in a mapping. Return permission-filtered Company names as rows ordered by name with requested offset and page length, ignoring the search field.

**Conditions**

- Return permission-filtered Company names as rows ordered by name with requested offset and page length, ignoring the search field.

**Steps**

1. Parse optional filters or start empty.
2. Append a Company name substring match to list filters or replace the name criterion in a mapping.
3. Return permission-filtered Company names as rows ordered by name with requested offset and page length, ignoring the search field.

**Edge cases**

- Parse optional filters or start empty.

**Evidence** [company_restriction.py L317–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L317-L338) `company_query`

---

<a id="e-stk-item-013"></a>

### E-STK-ITEM-013 · Detect dimension usage

`state` · trigger `onload` · applies to Inventory Dimension · confidence high

For saved dimensions with a ledger column expose `has_stock_ledger` as at most one uncancelled Stock Ledger Entry with a set target value. A missing target name gives no result.

**Conditions**

- For saved dimensions with a ledger column expose `has_stock_ledger` as at most one uncancelled Stock Ledger Entry with a set target value.
- A missing target name gives no result.

**Edge cases**

- A missing target name gives no result.

**Evidence** [inventory_dimension.py L51–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L51-L53) `InventoryDimension.onload`; [inventory_dimension.py L55–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L55-L61) `InventoryDimension.has_stock_ledger`

---

<a id="e-stk-item-014"></a>

### E-STK-ITEM-014 · Reference exclusions

`validation` · trigger `validate` · applies to Inventory Dimension · confidence high

Check cached reference metadata before parent mapping. Reject child tables as dimension references. Reject Batch, Serial No, Warehouse and Item because they cannot serve as additional dimensions.

**Conditions**

- Check cached reference metadata before parent mapping.
- Reject child tables as dimension references.
- Reject Batch, Serial No, Warehouse and Item because they cannot serve as additional dimensions.

**Steps**

1. Check cached reference metadata before parent mapping.
2. Reject child tables as dimension references.
3. Reject Batch, Serial No, Warehouse and Item because they cannot serve as additional dimensions.

**Refused when**

- Saving is refused when the reference document type is a child table.
- Saving is refused when the reference document is Batch, Serial No, Warehouse or Item.

**Evidence** [inventory_dimension.py L63–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L63-L65) `InventoryDimension.validate`; [inventory_dimension.py L167–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L167-L180) `InventoryDimension.validate_reference_document`

**Tests cited** `TestInventoryDimension.test_validate_inventory_dimension`

---

<a id="e-stk-item-015"></a>

### E-STK-ITEM-015 · Parent mapping

`validation` · trigger `validate` · applies to Inventory Dimension · confidence high

Skip an empty `fetch_from_parent`. For global dimensions permit only the reference document name, and for a specific child table permit returned parent field names. Reject any other selection as an invalid parent reference, including every nonempty selection for a specific nonchild.

**Conditions**

- Skip an empty `fetch_from_parent`.
- For global dimensions permit only the reference document name, and for a specific child table permit returned parent field names.
- Reject any other selection as an invalid parent reference, including every nonempty selection for a specific nonchild.

**Steps**

1. Skip an empty `fetch_from_parent`.
2. For global dimensions permit only the reference document name, and for a specific child table permit returned parent field names.
3. Reject any other selection as an invalid parent reference, including every nonempty selection for a specific nonchild.

**Refused when**

- Saving is refused when `fetch_from_parent` is not among the allowed parent field names.

**Edge cases**

- Skip an empty `fetch_from_parent`.

**Evidence** [inventory_dimension.py L67–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L67-L85) `InventoryDimension.validate_fetch_from_parent`

**Tests cited** `TestInventoryDimension.test_fetch_from_parent_must_be_a_parent_field`

---

<a id="e-stk-item-016"></a>

### E-STK-ITEM-016 · Parent field choices

`permission` · trigger `api:erpnext.stock.doctype.inventory_dimension.inventory_dimension.get_parent_fields` · applies to Inventory Dimension · confidence high

Deny the lookup without Inventory Dimension read permission. Find parents through standard fields whose options equal the child type. Return standard then custom fields of those parents whose options equal the dimension name, with field name as value and label, without deduplication.

**Conditions**

- Deny the lookup without Inventory Dimension read permission.
- Return standard then custom fields of those parents whose options equal the dimension name, with field name as value and label, without deduplication.

**Steps**

1. Deny the lookup without Inventory Dimension read permission.
2. Find parents through standard fields whose options equal the child type.
3. Return standard then custom fields of those parents whose options equal the dimension name, with field name as value and label, without deduplication.

**Refused when**

- The lookup is refused for a user without read permission on Inventory Dimension.

**Edge cases**

- Parent document types are found only through standard fields that point to the child type; a parent that embeds it through a custom field is not found.

**Evidence** [inventory_dimension.py L506–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L506-L529) `get_parent_fields`

**Tests cited** `TestInventoryDimension.test_parent_fields_need_inventory_dimension_access`

---

<a id="e-stk-item-017"></a>

### E-STK-ITEM-017 · Freeze used dimensions

`validation` · trigger `before_save` · applies to Inventory Dimension · confidence high

Skip new dimensions and those without uncancelled ledger usage. Reject a change from the previous document to any metadata field except `fetch_from_parent`, `type_of_transaction`, condition and `validate_negative_stock`, identifying the locked field and dimension.

**Conditions**

- Skip new dimensions and those without uncancelled ledger usage.
- Reject a change from the previous document to any metadata field except `fetch_from_parent`, `type_of_transaction`, condition and `validate_negative_stock`, identifying the locked field and dimension.

**Refused when**

- Saving a used dimension is refused when any field other than the four editable ones differs from the stored document; the message names the field and the dimension.

**Edge cases**

- The comparison runs before the save-time normalisation of direction, scope and field names.

**Evidence** [inventory_dimension.py L97–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L97-L118) `InventoryDimension.do_not_update_document`; [inventory_dimension.py L55–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L55-L61) `InventoryDimension.has_stock_ledger`

---

<a id="e-stk-item-018"></a>

### E-STK-ITEM-018 · Normalize dimension

`defaulting` · trigger `before_save` · applies to Inventory Dimension · confidence high

After the usage check, global scope clears direction, child flag, document type and condition. Derive each missing source and target identifier independently by applying framework name normalization to the dimension name. Global scope then forces direction to Both. Normalization converts the name to text, replaces every space and hyphen with an underscore and lowercases the result.

**Conditions**

- After the usage check, global scope clears direction, child flag, document type and condition.
- Normalization converts the name to text, replaces every space and hyphen with an underscore and lowercases the result.
- Derive each missing source and target identifier independently by applying framework name normalization to the dimension name.

**Steps**

1. After the usage check, global scope clears direction, child flag, document type and condition.
2. Derive each missing source and target identifier independently by applying framework name normalization to the dimension name.
3. Global scope then forces direction to Both.
4. Normalization converts the name to text, replaces every space and hyphen with an underscore and lowercases the result.

**Edge cases**

- Derive each missing source and target identifier independently by applying framework name normalization to the dimension name.
- Global scope does not clear `reqd` or `mandatory_depends_on_backend`.

**Evidence** [inventory_dimension.py L87–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L87-L91) `InventoryDimension.before_save`; [inventory_dimension.py L159–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L159-L165) `InventoryDimension.reset_value`; [inventory_dimension.py L182–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L182-L187) `InventoryDimension.set_source_and_target_fieldname`; [inventory_dimension.py L93–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L93-L95) `InventoryDimension.set_type_of_transaction`; [__init__.py L863–865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L863-L865) `scrub`; [inventory_dimension.py L42–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L42-L44) `InventoryDimension`

---

<a id="e-stk-item-019"></a>

### E-STK-ITEM-019 · Delete dimension

`state` · trigger `api:erpnext.stock.doctype.inventory_dimension.inventory_dimension.delete_dimension` · applies to Inventory Dimension · confidence high

The deletion endpoint loads the named dimension and invokes document deletion. At trash time reject deletion if any uncancelled ledger row has the dimension set. Otherwise remove associated custom fields.

**Conditions**

- At trash time reject deletion if any uncancelled ledger row has the dimension set.
- Otherwise remove associated custom fields.

**Steps**

1. The deletion endpoint loads the named dimension and invokes document deletion.
2. At trash time reject deletion if any uncancelled ledger row has the dimension set.
3. Otherwise remove associated custom fields.

**Refused when**

- Deletion is refused while any uncancelled Stock Ledger Entry carries a value in the dimension target field.

**Edge cases**

- Otherwise remove associated custom fields.

**Evidence** [inventory_dimension.py L120–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L120-L129) `InventoryDimension.on_trash`; [inventory_dimension.py L55–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L55-L61) `InventoryDimension.has_stock_ledger`; [inventory_dimension.py L500–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L500-L502) `delete_dimension`

**Tests cited** `TestInventoryDimension.test_delete_inventory_dimension`

---

<a id="e-stk-item-020"></a>

### E-STK-ITEM-020 · Remove generated links

`state` · trigger `on_trash` · applies to Inventory Dimension · confidence high

For the selected type or every inventory type under global scope, delete custom fields matching the source name or its to, from and rejected prefixes separated by underscores. On Stock Ledger Entry and Stock Closing Balance delete only the target name. Bypass permissions and trash hooks, delete field property setters, remove the first matching field from each affected layout and save changed layouts ignoring permissions. Clear each affected type cache and notify the user.

**Conditions**

- For the selected type or every inventory type under global scope, delete custom fields matching the source name or its to, from and rejected prefixes separated by underscores.
- On Stock Ledger Entry and Stock Closing Balance delete only the target name.

**Steps**

1. For the selected type or every inventory type under global scope, delete custom fields matching the source name or its to, from and rejected prefixes separated by underscores.
2. On Stock Ledger Entry and Stock Closing Balance delete only the target name.
3. Bypass permissions and trash hooks, delete field property setters, remove the first matching field from each affected layout and save changed layouts ignoring permissions.
4. Clear each affected type cache and notify the user.

**Edge cases**

- The inventory dimension section break and the transfer column break added with the fields are not in the list of names removed, so they remain.

**Evidence** [inventory_dimension.py L131–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L131-L151) `InventoryDimension.delete_custom_fields`; [inventory_dimension.py L153–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L153-L157) `InventoryDimension.get_dimension_doctypes`; [inventory_dimension.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L571-L576) `delete_dimension_custom_field`; [inventory_dimension.py L579–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L579-L586) `remove_field_from_doctype_layouts`; [inventory_dimension.py L217–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L217-L225) `InventoryDimension.get_dimension_fields`; [inventory_dimension.py L327–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L327-L333) `InventoryDimension.add_transfer_field`

**Tests cited** `TestInventoryDimension.test_delete_dimension_removes_only_its_own_custom_fields`

---

<a id="e-stk-item-021"></a>

### E-STK-ITEM-021 · Inventory document selector

`integration` · trigger `api:erpnext.stock.doctype.inventory_dimension.inventory_dimension.get_inventory_documents` · applies to Inventory Dimension · confidence high

Return distinct standard field parents with options Batch or Serial No or parent Putaway Rule. Exclude Batch, Serial No and Item Price themselves. Apply optional parent substring and supplied pagination, ignoring other filters.

**Conditions**

- Return distinct standard field parents with options Batch or Serial No or parent Putaway Rule.

**Steps**

1. Return distinct standard field parents with options Batch or Serial No or parent Putaway Rule.
2. Exclude Batch, Serial No and Item Price themselves.
3. Apply optional parent substring and supplied pagination, ignoring other filters.

**Edge cases**

- Return distinct standard field parents with options Batch or Serial No or parent Putaway Rule.
- Exclude Batch, Serial No and Item Price themselves.

**Evidence** [inventory_dimension.py L351–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L351-L372) `get_inventory_documents`

---

<a id="e-stk-item-022"></a>

### E-STK-ITEM-022 · Source and rejected links

`data-model` · trigger `on_update` · applies to Inventory Dimension · confidence high

Use the passed type or configured type. Insert a collapsible dimension section after the highest index standard field, visible on Sales Invoice Item and Purchase Invoice Item only when parent `update_stock` is set. Add an indexed reference link using the source name, visible on Stock Entry Detail only with `s_warehouse`. Prefix its label with Source there and on Sales Invoice Item and Delivery Note Item, with Target on Purchase Invoice Item and Purchase Receipt Item, otherwise leave it plain. For those purchase types append an indexed rejected link using the rejected prefix and underscore.

**Conditions**

- Insert a collapsible dimension section after the highest index standard field, visible on Sales Invoice Item and Purchase Invoice Item only when parent `update_stock` is set.
- Add an indexed reference link using the source name, visible on Stock Entry Detail only with `s_warehouse`.
- For those purchase types append an indexed rejected link using the rejected prefix and underscore.

**Steps**

1. Use the passed type or configured type.
2. Insert a collapsible dimension section after the highest index standard field, visible on Sales Invoice Item and Purchase Invoice Item only when parent `update_stock` is set.
3. Add an indexed reference link using the source name, visible on Stock Entry Detail only with `s_warehouse`.
4. Prefix its label with Source there and on Sales Invoice Item and Delivery Note Item, with Target on Purchase Invoice Item and Purchase Receipt Item, otherwise leave it plain.
5. For those purchase types append an indexed rejected link using the rejected prefix and underscore.

**Evidence** [inventory_dimension.py L202–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L202-L249) `InventoryDimension.get_dimension_fields`; [inventory_dimension.py L193–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L193-L200) `InventoryDimension.get_insert_after_fieldname`; [inventory_dimension.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L12-L12) `<module>`

**Tests cited** `TestInventoryDimension.test_inventory_dimension`

---

<a id="e-stk-item-023"></a>

### E-STK-ITEM-023 · Transfer links

`data-model` · trigger `on_update` · applies to Inventory Dimension · confidence high

On Purchase Invoice Item and Purchase Receipt Item add a Source link prefixed with from and an underscore for internal suppliers. On Delivery Note Item and Sales Invoice Item add a Target link prefixed with to and an underscore for internal customers, and on Stock Entry Detail use that target with visibility depending on `t_warehouse`. Skip other types and existing standard fields. Insert a column break after the source and the transfer reference link after that break.

**Conditions**

- On Purchase Invoice Item and Purchase Receipt Item add a Source link prefixed with from and an underscore for internal suppliers.
- On Delivery Note Item and Sales Invoice Item add a Target link prefixed with to and an underscore for internal customers, and on Stock Entry Detail use that target with visibility depending on `t_warehouse`.
- Skip other types and existing standard fields.
- Insert a column break after the source and the transfer reference link after that break.

**Steps**

1. On Purchase Invoice Item and Purchase Receipt Item add a Source link prefixed with from and an underscore for internal suppliers.
2. On Delivery Note Item and Sales Invoice Item add a Target link prefixed with to and an underscore for internal customers, and on Stock Entry Detail use that target with visibility depending on `t_warehouse`.
3. Skip other types and existing standard fields.
4. Insert a column break after the source and the transfer reference link after that break.

**Evidence** [inventory_dimension.py L298–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L298-L343) `InventoryDimension.add_transfer_field`; [inventory_dimension.py L346–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L346-L347) `field_exists`

**Tests cited** `TestInventoryDimension.test_inventory_dimension_for_purchase_receipt_and_delivery_note`

---

<a id="e-stk-item-024"></a>

### E-STK-ITEM-024 · Assemble schema changes

`automation` · trigger `on_update` · applies to Inventory Dimension · confidence high

Generate source and transfer definitions for the configured type or each inventory type under global scope. For Stock Ledger Entry and Stock Closing Balance copy the last generated primary link with target name only if definitions exist and neither standard nor custom target exists. Exclude Serial and Batch Bundle, Serial and Batch Entry, Pick List Item and Maintenance Visit Purpose and drop fields already defined as standard before writing.

**Conditions**

- Generate source and transfer definitions for the configured type or each inventory type under global scope.
- For Stock Ledger Entry and Stock Closing Balance copy the last generated primary link with target name only if definitions exist and neither standard nor custom target exists.
- Exclude Serial and Batch Bundle, Serial and Batch Entry, Pick List Item and Maintenance Visit Purpose and drop fields already defined as standard before writing.

**Steps**

1. Generate source and transfer definitions for the configured type or each inventory type under global scope.
2. For Stock Ledger Entry and Stock Closing Balance copy the last generated primary link with target name only if definitions exist and neither standard nor custom target exists.
3. Exclude Serial and Batch Bundle, Serial and Batch Entry, Pick List Item and Maintenance Visit Purpose and drop fields already defined as standard before writing.

**Edge cases**

- Under global scope the ledger field is copied from the source link of the last document type processed, so it carries that type label and visibility condition.

**Evidence** [inventory_dimension.py L189–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L189-L190) `InventoryDimension.on_update`; [inventory_dimension.py L251–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L251-L296) `InventoryDimension.add_custom_fields`; [inventory_dimension.py L346–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L346-L347) `field_exists`; [inventory_dimension.py L226–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L226-L234) `InventoryDimension.get_dimension_fields`

**Tests cited** `TestInventoryDimension.test_stock_manager_can_create_dimension_fields`, `TestInventoryDimension.test_check_standard_dimensions`

---

<a id="e-stk-item-025"></a>

### E-STK-ITEM-025 · Persist dimension fields

`state` · trigger `on_update` · applies to Inventory Dimension · confidence high

Set the custom field creation flag during the loop and always reset it to false. Locate custom fields by type and name, merge definitions and skip unchanged documents. For new fields start with permission level zero, visible system-generated Data defaults overridden by the definition. Save ignoring permissions, then clear cache and synchronize database schema for each affected type.

**Conditions**

- Locate custom fields by type and name, merge definitions and skip unchanged documents.
- For new fields start with permission level zero, visible system-generated Data defaults overridden by the definition.
- Save ignoring permissions, then clear cache and synchronize database schema for each affected type.
- Set the custom field creation flag during the loop and always reset it to false.

**Steps**

1. Set the custom field creation flag during the loop and always reset it to false.
2. Locate custom fields by type and name, merge definitions and skip unchanged documents.
3. For new fields start with permission level zero, visible system-generated Data defaults overridden by the definition.
4. Save ignoring permissions, then clear cache and synchronize database schema for each affected type.

**Edge cases**

- Locate custom fields by type and name, merge definitions and skip unchanged documents.
- For new fields start with permission level zero, visible system-generated Data defaults overridden by the definition.

**Evidence** [inventory_dimension.py L532–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L532-L543) `create_dimension_custom_fields`; [inventory_dimension.py L546–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L546-L568) `save_dimension_custom_field`

**Tests cited** `TestInventoryDimension.test_stock_manager_can_create_dimension_fields`

---

<a id="e-stk-item-026"></a>

### E-STK-ITEM-026 · Select ledger dimensions

`calculation` · trigger `called-by:update_inventory_dimensions` · applies to Inventory Dimension · confidence high

Cache the applicable row-specific and global dimensions for the duration of the request. For submitted rows skip Inward for negative actual quantity and Outward for positive. For other statuses skip directions other than Inward for negatives and other than Outward for positives. Blank direction, Both and zero quantity bypass direction filtering. Keep only absent or truthy safely evaluated conditions with row and optional parent values, using unsanitized valid nonvirtual fields plus document type for framework documents and dictionary values otherwise. The lookup returns name, source and target identifiers, condition, transaction direction and the parent fetch field.

**Conditions**

- Cache the applicable row-specific and global dimensions for the duration of the request.
- For submitted rows skip Inward for negative actual quantity and Outward for positive.
- For other statuses skip directions other than Inward for negatives and other than Outward for positives.
- Keep only absent or truthy safely evaluated conditions with row and optional parent values, using unsanitized valid nonvirtual fields plus document type for framework documents and dictionary values otherwise.
- The lookup returns name, source and target identifiers, condition, transaction direction and the parent fetch field.

**Steps**

1. Cache the applicable row-specific and global dimensions for the duration of the request.
2. For submitted rows skip Inward for negative actual quantity and Outward for positive.
3. For other statuses skip directions other than Inward for negatives and other than Outward for positives.
4. Blank direction, Both and zero quantity bypass direction filtering.
5. Keep only absent or truthy safely evaluated conditions with row and optional parent values, using unsanitized valid nonvirtual fields plus document type for framework documents and dictionary values otherwise.
6. The lookup returns name, source and target identifiers, condition, transaction direction and the parent fetch field.

**Edge cases**

- For submitted rows skip Inward for negative actual quantity and Outward for positive.
- Blank direction, Both and zero quantity bypass direction filtering.
- Keep only absent or truthy safely evaluated conditions with row and optional parent values, using unsanitized valid nonvirtual fields plus document type for framework documents and dictionary values otherwise.
- The lookup returns name, source and target identifiers, condition, transaction direction and the parent fetch field.

**Formula**

Eligibility requires both direction compatibility and a passing condition.

**Evidence** [inventory_dimension.py L417–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L417-L429) `get_document_wise_inventory_dimensions`; [inventory_dimension.py L375–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L375-L398) `get_evaluated_inventory_dimension`; [inventory_dimension.py L401–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L401-L406) `get_condition_values`; [inventory_dimension.py L409–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L409-L413) `get_field_values`

**Tests cited** `TestInventoryDimension.test_dimension_condition_limits_rows`, `TestInventoryDimension.test_dimension_condition_reads_field_values_only`

---

<a id="e-stk-item-027"></a>

### E-STK-ITEM-027 · Mandatory dimension fields

`validation` · trigger `called-by:validate_mandatory_dimensions_in_table` · applies to Inventory Dimension · confidence high

For the duration of the request, cache specific or global dimensions marked required or having a nonblank backend expression. For required dimensions always require the source except that Stock Entry Detail needs `s_warehouse`, Subcontracting Receipt Supplied Item needs `reference_name` and Packed Item needs `parent_detail_docname` and a Delivery Note, Sales Invoice or POS Invoice parent. For conditional dimensions use only the trimmed backend expression instead. For purchase receipt and invoice items require the rejected field when the source condition holds and `rejected_qty` exceeds zero. Require transfer fields under their display conditions and any conditional backend expression, joining nonempty parenthesized terms with logical AND and treating no terms as unconditional. Transfer conditions require a target warehouse on Stock Entry Detail, an internal customer for delivery and sales invoice items or an internal supplier for purchase receipt and invoice items.

**Conditions**

- For the duration of the request, cache specific or global dimensions marked required or having a nonblank backend expression.
- For required dimensions always require the source except that Stock Entry Detail needs `s_warehouse`, Subcontracting Receipt Supplied Item needs `reference_name` and Packed Item needs `parent_detail_docname` and a Delivery Note, Sales Invoice or POS Invoice parent.
- For conditional dimensions use only the trimmed backend expression instead.
- For purchase receipt and invoice items require the rejected field when the source condition holds and `rejected_qty` exceeds zero.
- Require transfer fields under their display conditions and any conditional backend expression, joining nonempty parenthesized terms with logical AND and treating no terms as unconditional.
- Transfer conditions require a target warehouse on Stock Entry Detail, an internal customer for delivery and sales invoice items or an internal supplier for purchase receipt and invoice items.

**Steps**

1. For the duration of the request, cache specific or global dimensions marked required or having a nonblank backend expression.
2. For required dimensions always require the source except that Stock Entry Detail needs `s_warehouse`, Subcontracting Receipt Supplied Item needs `reference_name` and Packed Item needs `parent_detail_docname` and a Delivery Note, Sales Invoice or POS Invoice parent.
3. For conditional dimensions use only the trimmed backend expression instead.
4. For purchase receipt and invoice items require the rejected field when the source condition holds and `rejected_qty` exceeds zero.
5. Require transfer fields under their display conditions and any conditional backend expression, joining nonempty parenthesized terms with logical AND and treating no terms as unconditional.
6. Transfer conditions require a target warehouse on Stock Entry Detail, an internal customer for delivery and sales invoice items or an internal supplier for purchase receipt and invoice items.

**Edge cases**

- For purchase receipt and invoice items require the rejected field when the source condition holds and `rejected_qty` exceeds zero.
- Require transfer fields under their display conditions and any conditional backend expression, joining nonempty parenthesized terms with logical AND and treating no terms as unconditional.

**Evidence** [inventory_dimension.py L450–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L450-L458) `get_mandatory_inventory_dimensions`; [inventory_dimension.py L461–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L461-L475) `get_mandatory_dimension_fields`; [inventory_dimension.py L433–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L433-L446) `<module>`; [inventory_dimension.py L478–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L478-L479) `join_conditions`

**Tests cited** `TestInventoryDimension.test_check_mandatory_dimensions`, `TestInventoryDimension.test_check_mandatory_depends_on_backend`

---

<a id="e-stk-item-028"></a>

### E-STK-ITEM-028 · Dimension catalogue

`integration` · trigger `api:erpnext.stock.doctype.inventory_dimension.inventory_dimension.get_inventory_dimensions` · applies to Inventory Dimension · confidence high

Return request-cached distinct dimensions ordered by creation with target as field name, source name, reference as type, negative stock check and record name as dimension name.

**Conditions**

- Return request-cached distinct dimensions ordered by creation with target as field name, source name, reference as type, negative stock check and record name as dimension name.

**Edge cases**

- Return request-cached distinct dimensions ordered by creation with target as field name, source name, reference as type, negative stock check and record name as dimension name.
- The method is callable by clients and itself makes no permission check.

**Evidence** [inventory_dimension.py L484–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L484-L496) `get_inventory_dimensions`

---

<a id="e-stk-item-029"></a>

### E-STK-ITEM-029 · Dimension form controls

`integration` · trigger `client` · applies to Inventory Dimension · confidence high

On the Inventory Dimension form, the reference document picker (`reference_document`) excludes child tables, single records, the framework core document types, and also Batch, Serial No, Warehouse, Item, Inventory Dimension, Accounting Dimension and Accounting Dimension Filter. The scope document picker (`document_type`) is filled by the server query `get_inventory_documents`. When the loaded record reports existing stock ledger rows (`has_stock_ledger` is not empty), every form field becomes read-only except `disabled`, `fetch_from_parent`, `type_of_transaction`, `condition` and `validate_negative_stock`. A saved record has a button to delete the dimension; after the user confirms a warning that the related custom fields will be deleted too, the form calls `delete_dimension` and returns to the list.

**Edge cases**

- An unsaved record has no delete button.
- Declining the confirmation leaves the dimension unchanged.

**Evidence** [inventory_dimension.js L4–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.js#L4-L36) `<module>`; [inventory_dimension.js L38–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.js#L38-L69) `<module>`; [inventory_dimension.js L119–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.js#L119-L136) `<module>`

---

<a id="e-stk-item-030"></a>

### E-STK-ITEM-030 · Parent choices on the form

`defaulting` · trigger `client` · applies to Inventory Dimension · confidence high

The form recomputes the choices for the parent-fetch field (`fetch_from_parent`) on load and whenever `reference_document`, `document_type`, `istable` or `apply_to_all_doctypes` changes. With no reference document, or with a specific scope that lacks a document type or is not a child table (`istable`), there are no choices. When the dimension applies to all document types, the only choice is the reference document itself. When it applies to one child table, the choices come from the server method `get_parent_fields` for that child type and reference document. A reply is ignored if the reference document, document type, all-types flag or child flag changed in the meantime.

**Edge cases**

- A blank choice is always offered first, and the field is hidden when there are no choices.
- A previously selected value that is no longer among the choices is cleared.

**Evidence** [inventory_dimension.js L71–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.js#L71-L117) `<module>`; [inventory_dimension.js L139–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.js#L139-L146) `<module>`; [inventory_dimension.js L38–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.js#L38-L41) `<module>`

---

<a id="e-stk-item-031"></a>

### E-STK-ITEM-031 · Usage indicators

`state` · trigger `onload` · applies to Item · confidence high

Expose stock usage, asset series, effective valuation for the default company and whether a submitted Asset references this item. Cache stock usage on the object as the count from at most one uncancelled ledger row for the item. Prefer item method, then company method when a company exists. Only without company fall back to Stock Settings method or FIFO.

**Conditions**

- Expose stock usage, asset series, effective valuation for the default company and whether a submitted Asset references this item.
- Cache stock usage on the object as the count from at most one uncancelled ledger row for the item.
- Prefer item method, then company method when a company exists. Only without company fall back to Stock Settings method or FIFO.
- Prefer item method, then company method when a company exists.
- Only without company fall back to Stock Settings method or FIFO.

**Settings**

- Only without company fall back to Stock Settings method or FIFO.

**Edge cases**

- When a company is given and neither the item nor the company sets a method, the result is empty; the `FIFO` fallback applies only when no company is given.

**Evidence** [item.py L165–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L165-L171) `Item.onload`; [item.py L709–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L709-L718) `Item.stock_ledger_created`; [item.py L720–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L720-L721) `Item.has_submitted_assets`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`

---

<a id="e-stk-item-032"></a>

### E-STK-ITEM-032 · Item identity

`naming` · trigger `autoname` · applies to Item · confidence high

When an Item is named and the default `item_naming_by` is `Naming Series`, an item that is not a variant takes the next name of its naming series and that name is copied into `item_code`, overwriting any typed code. A variant in this mode keeps a supplied code; when the code is empty it is generated from the template code and template `item_name` as described in [E-STK-ITEM-456](/kb/rules/e-stk-item-4/#e-stk-item-456), which also sets the variant `item_name`. In every mode the code is then trimmed and becomes the record name.

**Conditions**

- With `item_naming_by` set to Naming Series, generate a series name and copy it to the code for nonvariants.
- For variants in that mode generate only missing codes from the template code and template name.
- The generated suffix follows [E-STK-ITEM-456](/kb/rules/e-stk-item-4/#e-stk-item-456).

**Steps**

1. With `item_naming_by` set to Naming Series, generate a series name and copy it to the code for nonvariants.
2. For variants in that mode generate only missing codes from the template code and template name.
3. In all modes trim the code and make it the document name.
4. The generated suffix follows [E-STK-ITEM-456](/kb/rules/e-stk-item-4/#e-stk-item-456).

**Settings**

- With `item_naming_by` set to Naming Series, generate a series name and copy it to the code for nonvariants.

**Edge cases**

- For variants in that mode generate only missing codes from the template code and template name.

**Evidence** [item.py L173–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L173-L186) `Item.autoname`; [item_variant.py L572–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L572-L579) `make_variant_item_code`

**Tests cited** `TestItem.test_autoname_series`

---

<a id="e-stk-item-033"></a>

### E-STK-ITEM-033 · Validation order

`defaulting` · trigger `validate` · applies to Item · confidence high

On validation an Item converts `opening_stock` to a floating number (empty becomes zero) and fills an empty `item_name` from `item_code`. It then runs, in this order: unit check, description cleaning, stock unit row, conversion factors, removed units, item type, naming series; opening stock checks (new items only); shelf life, default BOM, customer codes, tax rows, barcodes, reorder rows, BOM descriptions; the variant checks (variant, has variants, attributes used by variants, stock on template, attributes, variant attributes, change of variant basis); fixed asset, clearing and checking sample retention, conversion factor lookup, default units, customer-provided rules, defaults from the item group, item defaults; the auto reorder and serial/batch setting checks, locked fields, serial bundle, serial-wise valuation and valuation method, standard cost change and tax rate bounds. The first refusal stops the save. On an existing item the stored `item_group` is remembered as `old_item_group`.

**Conditions**

- Run unit, description, conversion, item type and series checks before new-item opening checks.
- Then process shelf life, BOM, customer codes, taxes, barcodes, replenishment and BOM text before variant, asset, retention, conversion, customer supply and company default checks.
- Coerce opening stock to floating point and fill absent item name from code.
- Finish with stock switches, transaction locks, bundle and valuation checks and tax rate bounds.

**Steps**

1. Coerce opening stock to floating point and fill absent item name from code.
2. Run unit, description, conversion, item type and series checks before new-item opening checks.
3. Then process shelf life, BOM, customer codes, taxes, barcodes, replenishment and BOM text before variant, asset, retention, conversion, customer supply and company default checks.
4. Finish with stock switches, transaction locks, bundle and valuation checks and tax rate bounds.
5. On edits remember the stored item group.

**Edge cases**

- Coerce opening stock to floating point and fill absent item name from code.

**Evidence** [item.py L234–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L234-L281) `Item.validate`

**Tests cited** `TestItem.test_opening_stock_as_string`

---

<a id="e-stk-item-034"></a>

### E-STK-ITEM-034 · Description sanitation

`state` · trigger `validate` · applies to Item · confidence high

When Stock Settings `clean_description_html` converts to a nonzero integer and description differs from item name, replace it with framework-cleaned HTML. Warn with the setting location only when both texts are nonempty and the image source marker disappears entirely.

**Conditions**

- When Stock Settings `clean_description_html` converts to a nonzero integer and description differs from item name, replace it with framework-cleaned HTML.
- Warn with the setting location only when both texts are nonempty and the image source marker disappears entirely.

**Settings**

- Stock Settings `clean_description_html` turns description cleaning on when non-zero.

**Edge cases**

- A description equal to the item name is left as it is.

**Evidence** [item.py L290–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L290-L313) `Item.validate_description`

**Tests cited** `TestStockSettings.test_clean_html`

---

<a id="e-stk-item-035"></a>

### E-STK-ITEM-035 · Customer supplied parts

`validation` · trigger `validate` · applies to Item · confidence high

For a customer-provided item apply the following checks before forcing the default material request type to Customer Provided. Reject a purchase item as incompatible with customer supply. Reject a nonzero valuation rate because the customer provides the part.

**Conditions**

- For a customer-provided item apply the following checks before forcing the default material request type to Customer Provided.
- Reject a purchase item as incompatible with customer supply.
- Reject a nonzero valuation rate because the customer provides the part.

**Steps**

1. For a customer-provided item apply the following checks before forcing the default material request type to Customer Provided.
2. Reject a purchase item as incompatible with customer supply.
3. Reject a nonzero valuation rate because the customer provides the part.

**Refused when**

- A customer-provided item that is also a purchase item is refused.
- A customer-provided item with a non-zero `valuation_rate` is refused.

**Evidence** [item.py L315–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L315-L321) `Item.validate_customer_provided_part`

---

<a id="e-stk-item-036"></a>

### E-STK-ITEM-036 · Initial selling lists

`defaulting` · trigger `after_insert` · applies to Item · confidence high

After a new Item is inserted with a non-zero `standard_rate` and without `has_variants`, the companies named by the item default rows, the item group default rows and the brand default rows are collected (one unspecified company when there are none). For each company the candidate list is the first non-empty `default_price_list` of the item row, then the item group row, then the brand row. A candidate that is a selling list is used; otherwise the Selling Settings `selling_price_list` is used, and failing that the price list named `Standard Selling`. One Item Price is attempted per distinct resolved list, and a single message with the rate is shown if at least one was created.

**Conditions**

- For nonzero standard rate on a nontemplate, collect distinct companies from item, cached group and optional brand defaults, using one unspecified company when empty.
- For each take the first default price list in item, group, brand order.
- Accept a selling list, otherwise use Selling Settings `selling_price_list` then look up Standard Selling.
- Attempt insertion once per distinct result and announce the standard rate if any succeeds.

**Steps**

1. For nonzero standard rate on a nontemplate, collect distinct companies from item, cached group and optional brand defaults, using one unspecified company when empty.
2. For each take the first default price list in item, group, brand order.
3. Accept a selling list, otherwise use Selling Settings `selling_price_list` then look up Standard Selling.
4. Attempt insertion once per distinct result and announce the standard rate if any succeeds.

**Settings**

- Selling Settings `selling_price_list` supplies the fallback list.

**Edge cases**

- For nonzero standard rate on a nontemplate, collect distinct companies from item, cached group and optional brand defaults, using one unspecified company when empty.
- Accept a selling list, otherwise use Selling Settings `selling_price_list` then look up Standard Selling.

**Evidence** [item.py L188–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L188-L212) `Item.after_insert`; [item.py L323–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L323-L329) `Item.get_selling_price_list`; [item.py L1720–1730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1720-L1730) `get_item_defaults`; [item_group.py L90–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L90-L100) `get_item_group_defaults`; [brand.py L34–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.py#L34-L45) `get_brand_defaults`

**Tests cited** `TestItem.test_standard_rate_price_goes_to_a_selling_list`

---

<a id="e-stk-item-037"></a>

### E-STK-ITEM-037 · Seed a selling price

`calculation` · trigger `after_insert` · applies to Item · confidence high

To seed a selling price, the selling list is resolved again and nothing is done without one. The price currency is the list currency, or the default currency when the list has none. The rate is `standard_rate` as a floating number. Only when a default currency exists and differs from the price currency is the selling exchange rate from the price currency to the default currency fetched; the lookup uses today as its date and takes a stored exchange record, else the inverse of a stored record for the opposite direction, else (unless the exchange service is disabled) a pegged rate or the external provider; a zero or missing rate creates nothing, otherwise the rate is divided by it and rounded to the precision of Item Price `price_list_rate` for the price currency. An Item Price is then inserted with the list, the item record name as `item_code`, the stock unit, brand, currency and rate.

**Conditions**

- Resolve the selling list again and return false without one.
- When a default currency exists and differs, obtain the selling exchange rate from list to default currency and return false for zero or missing rate.
- Divide and round with framework floating conversion at Item Price `price_list_rate` precision for the list currency only on this branch.
- Insert Item Price with item name as code, stock unit, brand, list, currency and resulting rate and return true.

**Steps**

1. Resolve the selling list again and return false without one.
2. Use its currency or the default currency and floating standard rate.
3. When a default currency exists and differs, obtain the selling exchange rate from list to default currency and return false for zero or missing rate.
4. Divide and round with framework floating conversion at Item Price `price_list_rate` precision for the list currency only on this branch.
5. Insert Item Price with item name as code, stock unit, brand, list, currency and resulting rate and return true.

**Settings**

- Accounts Settings `allow_stale` and `stale_days` limit how old a stored rate may be.
- Currency Exchange Settings `disabled` stops the external lookup, giving a zero rate.

**Refused when**

- A rate that must be fetched externally by a user who is not a system user is refused with a permission error.

**Edge cases**

- When a default currency exists and differs, obtain the selling exchange rate from list to default currency and return false for zero or missing rate.
- The insert runs the normal Item Price validation and permission checks, so a refusal there fails the item creation.
- In the default currency the rate is not rounded here.
- A user who is not a system user is refused when the rate has to come from the external provider and is not cached.
- The default currency is that of the default company, taken from the user default or else Global Defaults.

**Open questions**

- That the insert applies permission checks follows from no ignore flag being set; the framework behaviour was not re-read.

**Formula**

price_list_rate = standard_rate / exchange_rate (foreign currency only)

**Evidence** [item.py L331–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L331-L361) `Item.add_price`; [item.py L323–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L323-L329) `Item.get_selling_price_list`; [utils.py L101–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L101-L156) `get_exchange_rate`; [utils.py L201–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L201-L210) `get_exchange_rate`; [__init__.py L29–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L29-L33) `get_default_currency`; [__init__.py L13–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L13-L26) `get_default_company`

**Tests cited** `TestItem.test_standard_rate_price_uses_the_selling_exchange_rate`, `TestItem.test_standard_rate_price_in_another_currency_is_rounded`, `TestItem.test_standard_rate_price_is_rounded_to_its_currency_precision`

---

<a id="e-stk-item-038"></a>

### E-STK-ITEM-038 · Opening job threshold

`automation` · trigger `after_insert` · applies to Item · confidence high

Skip zero opening stock. For a serialized quantity strictly over 10000 queue opening on the long queue after commit with item-specific job name and timeout 600 and notify the user. Otherwise process immediately.

**Conditions**

- Skip zero opening stock.
- For a serialized quantity strictly over 10000 queue opening on the long queue after commit with item-specific job name and timeout 600 and notify the user.
- Otherwise process immediately.

**Steps**

1. Skip zero opening stock.
2. For a serialized quantity strictly over 10000 queue opening on the long queue after commit with item-specific job name and timeout 600 and notify the user.
3. Otherwise process immediately.

**Edge cases**

- Skip zero opening stock.
- Otherwise process immediately.

**Evidence** [item.py L214–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L214-L232) `Item.after_insert`

**Tests cited** `TestItem.test_opening_stock_as_string`, `TestItem.test_opening_stock_for_serial_batch`

---

<a id="e-stk-item-039"></a>

### E-STK-ITEM-039 · Opening tracking prerequisites

`validation` · trigger `validate` · applies to Item · confidence high

Only check new stock items with nonzero opening quantity. Reject serialized opening without a serial series and request one. Reject batch opening without automatic batch creation and request activation.

**Conditions**

- Only check new stock items with nonzero opening quantity.
- Reject serialized opening without a serial series and request one.
- Reject batch opening without automatic batch creation and request activation.

**Steps**

1. Only check new stock items with nonzero opening quantity.
2. Reject serialized opening without a serial series and request one.
3. Reject batch opening without automatic batch creation and request activation.

**Refused when**

- Creating a serialized stock item with opening stock is refused without a `serial_no_series`.
- Creating a batched stock item with opening stock is refused unless `create_new_batch` is set.

**Evidence** [item.py L246–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L246-L247) `Item.validate`; [item.py L363–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L363-L375) `Item.validate_opening_stock`

**Tests cited** `TestItem.test_opening_stock_requires_serial_and_batch_settings`

---

<a id="e-stk-item-040"></a>

### E-STK-ITEM-040 · Opening destinations

`validation` · trigger `after_insert` · applies to Item · confidence high

Skip nonstock items. Require a nonnull valuation rate unless customer supplied, allowing zero. Iterate item defaults or a single framework default company. Take row warehouse, then company default if a company exists, then a company warehouse named localized Stores. Skip rows without a destination.

**Conditions**

- Skip nonstock items.
- Require a nonnull valuation rate unless customer supplied, allowing zero.
- Take row warehouse, then company default if a company exists, then a company warehouse named localized Stores.
- Skip rows without a destination.

**Steps**

1. Skip nonstock items.
2. Require a nonnull valuation rate unless customer supplied, allowing zero.
3. Iterate item defaults or a single framework default company.
4. Take row warehouse, then company default if a company exists, then a company warehouse named localized Stores.
5. Skip rows without a destination.

**Refused when**

- Reject an opening without a valuation rate unless the customer supplies the item. A zero rate is permitted.

**Edge cases**

- Require a nonnull valuation rate unless customer supplied, allowing zero.
- Each item default row that resolves a warehouse receives the full opening quantity, so two companies mean two reconciliations of the whole quantity.

**Evidence** [item.py L377–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L377-L396) `Item.set_opening_stock`

**Tests cited** `TestItem.test_opening_stock_for_batch_without_series`, `TestItem.test_opening_stock_as_string`

---

<a id="e-stk-item-041"></a>

### E-STK-ITEM-041 · Automatic opening reconciliation

`state` · trigger `after_insert` · applies to Item · confidence high

For every resolved destination find one nongroup Temporary account of the company. Reject missing accounts and request a temporary opening account. Create a reconciliation for the full opening quantity and valuation rate using that expense account, comment on it and link it in an orange alert for zero rate or green otherwise.

**Conditions**

- For every resolved destination find one nongroup Temporary account of the company.
- Reject missing accounts and request a temporary opening account.
- Create a reconciliation for the full opening quantity and valuation rate using that expense account, comment on it and link it in an orange alert for zero rate or green otherwise.

**Steps**

1. For every resolved destination find one nongroup Temporary account of the company.
2. Reject missing accounts and request a temporary opening account.
3. Create a reconciliation for the full opening quantity and valuation rate using that expense account, comment on it and link it in an orange alert for zero rate or green otherwise.

**Refused when**

- Opening stock is refused for a company with no non-group account of type `Temporary`.

**Edge cases**

- Reject missing accounts and request a temporary opening account.
- Create a reconciliation for the full opening quantity and valuation rate using that expense account, comment on it and link it in an orange alert for zero rate or green otherwise.
- A comment marking it as opening stock is added to each reconciliation; how it is built and submitted is [E-STK-ITEM-117](/kb/rules/e-stk-item-1/#e-stk-item-117).

**Evidence** [item.py L397–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L397-L434) `Item.set_opening_stock`

**Tests cited** `TestItem.test_opening_stock_for_serial_batch`

---

<a id="e-stk-item-042"></a>

### E-STK-ITEM-042 · Fixed asset classification

`validation` · trigger `validate` · applies to Item · confidence high

Reject a fixed asset classified as stock. Require its asset category when fixed. Reject fixed classification with any uncancelled stock ledger entry. Reject an existing nonfixed item with a submitted Asset and explain that fixed classification must remain enabled.

**Conditions**

- Reject a fixed asset classified as stock.
- Require its asset category when fixed.
- Reject fixed classification with any uncancelled stock ledger entry.
- Reject an existing nonfixed item with a submitted Asset and explain that fixed classification must remain enabled.

**Steps**

1. Reject a fixed asset classified as stock.
2. Require its asset category when fixed.
3. Reject fixed classification with any uncancelled stock ledger entry.
4. Reject an existing nonfixed item with a submitted Asset and explain that fixed classification must remain enabled.

**Refused when**

- A fixed asset item that is also a stock item is refused.
- A fixed asset item without `asset_category` is refused.
- An item with uncancelled stock ledger entries cannot be a fixed asset.
- `is_fixed_asset` cannot be cleared on an existing item that has a submitted Asset.

**Evidence** [item.py L436–451](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L436-L451) `Item.validate_fixed_asset`; [item.py L709–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L709-L718) `Item.stock_ledger_created`; [item.py L720–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L720-L721) `Item.has_submitted_assets`

---

<a id="e-stk-item-043"></a>

### E-STK-ITEM-043 · Retention eligibility

`validation` · trigger `validate` · applies to Item · confidence high

Clear retention without batch tracking and zero sample quantity whenever retention is off. If retaining samples reject when no Company has a retention warehouse configured. The retention check also rejects retention without batch tracking if invoked before clearing.

**Conditions**

- Clear retention without batch tracking and zero sample quantity whenever retention is off.
- If retaining samples reject when no Company has a retention warehouse configured.
- The retention check also rejects retention without batch tracking if invoked before clearing.

**Steps**

1. Clear retention without batch tracking and zero sample quantity whenever retention is off.
2. If retaining samples reject when no Company has a retention warehouse configured.
3. The retention check also rejects retention without batch tracking if invoked before clearing.

**Refused when**

- Sample retention is refused when no Company has `sample_retention_warehouse` set.
- Sample retention is refused on an item without batch tracking (unreachable during normal validation because the flag is cleared first).

**Edge cases**

- Clear retention without batch tracking and zero sample quantity whenever retention is off.
- If retaining samples reject when no Company has a retention warehouse configured.

**Evidence** [item.py L478–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L478-L483) `Item.clear_retain_sample`; [item.py L453–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L453-L463) `Item.validate_retain_sample`

**Tests cited** `TestItem.test_retain_sample`

---

<a id="e-stk-item-044"></a>

### E-STK-ITEM-044 · Shelf life

`validation` · trigger `validate` · applies to Item · confidence high

When automatic batch creation, batch tracking and expiry are all enabled, reject a shelf life whose integer days are zero or negative and require a positive duration.

**Conditions**

- When automatic batch creation, batch tracking and expiry are all enabled, reject a shelf life whose integer days are zero or negative and require a positive duration.

**Refused when**

- Saving is refused when `shelf_life_in_days` is zero or negative on a batched item with expiry and automatic batch creation.

**Edge cases**

- When automatic batch creation, batch tracking and expiry are all enabled, reject a shelf life whose integer days are zero or negative and require a positive duration.

**Evidence** [item.py L465–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L465-L476) `Item.validate_shelf_life`

---

<a id="e-stk-item-045"></a>

### E-STK-ITEM-045 · Reset conversion rows

`state` · trigger `validate` · applies to Item · confidence high

When editing an item whose stock unit changed, empty its conversions and prompt for new factors. Always append a missing stock unit with factor one.

**Conditions**

- When editing an item whose stock unit changed, empty its conversions and prompt for new factors.
- Always append a missing stock unit with factor one.

**Edge cases**

- When editing an item whose stock unit changed, empty its conversions and prompt for new factors.
- Always append a missing stock unit with factor one.

**Evidence** [item.py L485–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L485-L496) `Item.add_default_uom_in_conversion_factor_table`

**Tests cited** `TestItem.test_erasure_of_old_conversions`

---

<a id="e-stk-item-046"></a>

### E-STK-ITEM-046 · Tax bounds

`validation` · trigger `validate` · applies to Item · confidence high

Reject each tax row whose floating maximum net rate is below the floating minimum and identify the row and bounds. Equality passes.

**Conditions**

- Reject each tax row whose floating maximum net rate is below the floating minimum and identify the row and bounds.

**Refused when**

- A tax row whose maximum net rate is below its minimum net rate is refused.

**Evidence** [item.py L498–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L498-L507) `Item.validate_item_tax_net_rate_range`

---

<a id="e-stk-item-047"></a>

### E-STK-ITEM-047 · Template child defaults

`defaulting` · trigger `called-by:update_template_tables` · applies to Item · confidence high

Append every cached template tax row even when taxes already exist. Only if replenishment rows are empty copy template warehouse, reorder level, quantity and request type without group.

**Conditions**

- Append every cached template tax row even when taxes already exist.
- Only if replenishment rows are empty copy template warehouse, reorder level, quantity and request type without group.

**Edge cases**

- Only if replenishment rows are empty copy template warehouse, reorder level, quantity and request type without group.

**Evidence** [item.py L509–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L509-L527) `Item.update_template_tables`

---

<a id="e-stk-item-048"></a>

### E-STK-ITEM-048 · Conversion uniqueness

`validation` · trigger `validate` · applies to Item · confidence high

Reject duplicate string representations of units in the conversion table. For a populated unit matching the stock unit as text reject a floating factor other than one and identify its row.

**Conditions**

- Reject duplicate string representations of units in the conversion table.
- For a populated unit matching the stock unit as text reject a floating factor other than one and identify its row.

**Refused when**

- A unit listed twice in the conversion table is refused.
- A stock unit row whose conversion factor is not 1 is refused.

**Evidence** [item.py L529–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L529-L544) `Item.validate_conversion_factor`

---

<a id="e-stk-item-049"></a>

### E-STK-ITEM-049 · Preserve priced units

`validation` · trigger `validate` · applies to Item · confidence high

Compare old and current sets of conversion units only with a previous document. If any removed unit appears on any Item Price for this item reject removal and link one matching price, regardless of validity dates.

**Conditions**

- Compare old and current sets of conversion units only with a previous document.
- If any removed unit appears on any Item Price for this item reject removal and link one matching price, regardless of validity dates.

**Refused when**

- Removing a unit that any Item Price of this item uses is refused, naming the unit and one such price.

**Evidence** [item.py L546–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L546-L567) `Item.validate_removed_uoms_not_in_item_price`

**Tests cited** `TestItem.test_uom_used_by_item_price_cannot_be_removed`

---

<a id="e-stk-item-050"></a>

### E-STK-ITEM-050 · Nonstock tracking

`validation` · trigger `validate` · applies to Item · confidence high

Reject serial tracking on a nonstock item unless fixed asset classification applies. For nonstock items clear batch tracking and automatic creation individually when that flag or stock classification changed, preserving unchanged legacy flags. Clear a populated serial series when serialization equals zero.

**Conditions**

- Reject serial tracking on a nonstock item unless fixed asset classification applies.
- For nonstock items clear batch tracking and automatic creation individually when that flag or stock classification changed, preserving unchanged legacy flags.
- Clear a populated serial series when serialization equals zero.

**Steps**

1. Reject serial tracking on a nonstock item unless fixed asset classification applies.
2. For nonstock items clear batch tracking and automatic creation individually when that flag or stock classification changed, preserving unchanged legacy flags.
3. Clear a populated serial series when serialization equals zero.

**Refused when**

- Serial tracking on a non-stock item that is not a fixed asset is refused.

**Edge cases**

- For nonstock items clear batch tracking and automatic creation individually when that flag or stock classification changed, preserving unchanged legacy flags.
- Clear a populated serial series when serialization equals zero.
- On a new item every field counts as changed, so a new non-stock item always has its batch flags cleared.

**Open questions**

- That a new record counts every field as changed comes from the framework method `has_value_changed`, which was not re-read.

**Evidence** [item.py L569–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L569-L579) `Item.validate_item_type`

**Tests cited** `TestItem.test_non_stock_item_has_no_batch_flags`, `TestItem.test_old_non_stock_batch_item_with_transactions_can_be_saved`

---

<a id="e-stk-item-051"></a>

### E-STK-ITEM-051 · Series overlap

`naming` · trigger `validate` · applies to Item · confidence high

Run item series validation on every save. For new items only, derive each supplied serial and batch series prefix and query Series names beginning with it. Warn about potential duplicate numbering on any match without blocking save. Without a hash anywhere in the series, append a period and five hashes. Split on periods and ignore empty parts. Capture the accumulated text before the first part beginning with a hash without advancing a database counter. Expand custom parser hooks first, then current short or full year, month, day, ordinal day, week and timestamp tokens, retaining other literal text when no document is passed. January weeks at least 52 become 00 and December weeks at most 1 become 53. A series that never reaches a numeric component fails prefix extraction.

**Conditions**

- For new items only, derive each supplied serial and batch series prefix and query Series names beginning with it.
- Warn about potential duplicate numbering on any match without blocking save.
- Without a hash anywhere in the series, append a period and five hashes. Split on periods and ignore empty parts. Capture the accumulated text before the first part beginning with a hash without advancing a database counter. Expand custom parser hooks first, then current short or full year, month, day, ordinal day, week and timestamp tokens, retaining other literal text when no document is passed. January weeks at least 52 become 00 and December weeks at most 1 become 53.
- A series that never reaches a numeric component fails prefix extraction.
- Without a hash anywhere in the series, append a period and five hashes.
- Split on periods and ignore empty parts.
- Capture the accumulated text before the first part beginning with a hash without advancing a database counter.
- Expand custom parser hooks first, then current short or full year, month, day, ordinal day, week and timestamp tokens, retaining other literal text when no document is passed.

**Steps**

1. Run item series validation on every save.
2. For new items only, derive each supplied serial and batch series prefix and query Series names beginning with it.
3. Warn about potential duplicate numbering on any match without blocking save.
4. Without a hash anywhere in the series, append a period and five hashes. Split on periods and ignore empty parts. Capture the accumulated text before the first part beginning with a hash without advancing a database counter. Expand custom parser hooks first, then current short or full year, month, day, ordinal day, week and timestamp tokens, retaining other literal text when no document is passed. January weeks at least 52 become 00 and December weeks at most 1 become 53.
5. A series that never reaches a numeric component fails prefix extraction.

**Refused when**

- If no numeric component invokes the counter, reject the malformed series and identify it.

**Edge cases**

- Split on periods and ignore empty parts.
- Expand custom parser hooks first, then current short or full year, month, day, ordinal day, week and timestamp tokens, retaining other literal text when no document is passed.
- A series that never reaches a numeric component fails prefix extraction.
- Both series fields are first trimmed, blank stored as empty, and checked by the rules of [E-STK-ITEM-119](/kb/rules/e-stk-item-1/#e-stk-item-119).
- The overlap warning words itself for the serial number series even when the batch series overlaps.

**Evidence** [item.py L581–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L581-L602) `Item.validate_naming_series`; [naming.py L51–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L51-L56) `NamingSeries.__init__`; [naming.py L88–110](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L88-L110) `NamingSeries.get_prefix`; [naming.py L327–390](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L327-L390) `parse_naming_series`; [naming.py L393–395](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L393-L395) `has_custom_parser`; [naming.py L398–408](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L398-L408) `determine_consecutive_week_number`; [item_series.py L19–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L19-L24) `validate_item_series`

**Tests cited** `TestItem.test_faulty_serial_and_batch_series_are_rejected`, `TestItem.test_existing_item_with_faulty_series_cannot_be_saved`

---

<a id="e-stk-item-052"></a>

### E-STK-ITEM-052 · Default bill ownership

`validation` · trigger `validate` · applies to Item · confidence high

When a default BOM is supplied reject if its item matches neither this item nor its template, requesting an applicable active bill. The lookup itself checks only item identity.

**Conditions**

- When a default BOM is supplied reject if its item matches neither this item nor its template, requesting an applicable active bill.
- The lookup itself checks only item identity.

**Refused when**

- Saving is refused when the `default_bom` belongs to neither this item nor its template.

**Evidence** [item.py L604–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L604-L610) `Item.check_for_active_boms`

---

<a id="e-stk-item-053"></a>

### E-STK-ITEM-053 · Customer lookup text

`state` · trigger `validate` · applies to Item · confidence high

Store distinct customer reference codes joined by commas in `customer_code`. Set iteration supplies no stable order and no rows yield empty text.

**Edge cases**

- Set iteration supplies no stable order and no rows yield empty text.

**Evidence** [item.py L612–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L612-L618) `Item.fill_customer_code`

**Tests cited** `TestItem.test_customer_codes_length`

---

<a id="e-stk-item-054"></a>

### E-STK-ITEM-054 · Tax template uniqueness

`validation` · trigger `validate` · applies to Item · confidence high

Reject repeated pairs of populated tax template and tax category, including repeated blank categories, and identify the template and any category. Ignore rows without a template.

**Conditions**

- Reject repeated pairs of populated tax template and tax category, including repeated blank categories, and identify the template and any category.
- Ignore rows without a template.

**Refused when**

- The same pair of tax template and tax category entered twice is refused.

**Edge cases**

- Reject repeated pairs of populated tax template and tax category, including repeated blank categories, and identify the template and any category.

**Evidence** [item.py L620–633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L620-L633) `Item.check_item_tax`

---

<a id="e-stk-item-055"></a>

### E-STK-ITEM-055 · Barcode ownership

`validation` · trigger `validate` · applies to Item · confidence high

For nonempty barcodes read the type choices from metadata. Reject a barcode already stored under a different item and identify the first conflicting parent. Clear unsupported type choices without rejecting the barcode.

**Conditions**

- For nonempty barcodes read the type choices from metadata.
- Reject a barcode already stored under a different item and identify the first conflicting parent.
- Clear unsupported type choices without rejecting the barcode.

**Steps**

1. For nonempty barcodes read the type choices from metadata.
2. Reject a barcode already stored under a different item and identify the first conflicting parent.
3. Clear unsupported type choices without rejecting the barcode.

**Refused when**

- A barcode already recorded on another item is refused, naming that item.

**Edge cases**

- Rows with an empty barcode are skipped entirely, including the type clean-up.

**Evidence** [item.py L635–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L635-L655) `Item.validate_barcode`

**Tests cited** `TestItem.test_add_item_barcode`

---

<a id="e-stk-item-056"></a>

### E-STK-ITEM-056 · Barcode check-digit verification and type mapping

`validation` · trigger `validate` · applies to Item · confidence high

For each barcode row that has a barcode and still has a `barcode_type` after the clean-up in [E-STK-ITEM-055](/kb/rules/e-stk-item-1/#e-stk-item-055), the system removes hyphens from the type name, uppercases it and passes it with the barcode to `convert_erpnext_to_barcodenumber`. A type EAN becomes EAN8 when the barcode text has 8 characters and EAN13 when it has 13; with any other length the name stays EAN. UPCA becomes UPC and every other name passes through unchanged, and the conversion itself raises no error. When the external barcode library lists the resulting name, the library checks the barcode and a failing barcode is refused, naming the barcode and the original type; when the library does not list the name, the barcode is accepted without verification.

**Conditions**

- The barcode row has a non-empty barcode.
- The row's `barcode_type` is non-empty.
- Verification runs only when the library lists the mapped type name.

**Steps**

1. Remove hyphens from the type name and uppercase it.
2. Map EAN by the text length of the barcode (8 to EAN8, 13 to EAN13) and UPCA to UPC.
3. If the library lists the mapped name, run its code check and refuse a failing barcode (`InvalidBarcode`).

**Refused when**

- A barcode that fails the check of its recognised type is refused; the user is told the barcode is not a valid code of the chosen type.

**Edge cases**

- The EAN variant is chosen purely from the text length of the barcode; a type EAN with any other length keeps the plain name EAN, so the outcome depends on whether the library lists that name.

**Open questions**

- Whether the external checksum library recognises the plain name EAN was not established.

**Evidence** [item.py L656–667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L656-L667) `Item.validate_barcode`; [item.py L1512–1529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1512-L1529) `convert_erpnext_to_barcodenumber`

**Tests cited** `TestItem.test_invalid_upc_a_barcode_is_refused`

---

<a id="e-stk-item-057"></a>

### E-STK-ITEM-057 · Replenishment uniqueness

`validation` · trigger `validate` · applies to Item · confidence high

Default a missing group to the row warehouse. Reject a repeated warehouse and material request type pair even across groups and identify the row. For a nonzero reorder level reject missing or zero reorder quantity.

**Conditions**

- Reject a repeated warehouse and material request type pair even across groups and identify the row.
- For a nonzero reorder level reject missing or zero reorder quantity.
- Default a missing group to the row warehouse.

**Steps**

1. Default a missing group to the row warehouse.
2. Reject a repeated warehouse and material request type pair even across groups and identify the row.
3. For a nonzero reorder level reject missing or zero reorder quantity.

**Refused when**

- A second reorder row for the same warehouse and request type is refused.
- A row with a reorder level but no reorder quantity is refused.

**Edge cases**

- Default a missing group to the row warehouse.
- For a nonzero reorder level reject missing or zero reorder quantity.

**Evidence** [item.py L669–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L669-L694) `Item.validate_warehouse_for_reorder`

---

<a id="e-stk-item-058"></a>

### E-STK-ITEM-058 · Replenishment membership

`validation` · trigger `validate` · applies to Item · confidence high

When both warehouse and group exist skip the hierarchy check if the same saved row had both identical values. Otherwise reject a warehouse outside the request-cached child warehouse selection for that group and identify the row. Include all descendants ordered by left boundary and the group itself without permission filtering.

**Conditions**

- When both warehouse and group exist skip the hierarchy check if the same saved row had both identical values.
- Otherwise reject a warehouse outside the request-cached child warehouse selection for that group and identify the row.
- Include all descendants ordered by left boundary and the group itself without permission filtering.

**Refused when**

- A reorder warehouse that is neither the group warehouse nor one of its descendants is refused.

**Edge cases**

- Otherwise reject a warehouse outside the request-cached child warehouse selection for that group and identify the row.

**Evidence** [item.py L673–678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L673-L678) `Item.validate_warehouse_for_reorder`; [item.py L696–707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L696-L707) `Item.validate_warehouse_for_reorder`; [item.py L2012–2015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2012-L2015) `get_child_warehouses`; [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`

**Tests cited** `TestItem.test_reorder_group_change_is_checked`, `TestItem.test_group_warehouse_for_reorder_item`

---

<a id="e-stk-item-059"></a>

### E-STK-ITEM-059 · Price metadata synchronization

`state` · trigger `on_update` · applies to Item · confidence high

Run variant propagation first. For existing items directly overwrite name text, description and brand on every matching Item Price. Clear the valuation method cache after processing prices. Eviction removes the underlying lookup from request cache when available.

**Conditions**

- For existing items directly overwrite name text, description and brand on every matching Item Price.
- Clear the valuation method cache after processing prices.
- Eviction removes the underlying lookup from request cache when available.

**Steps**

1. Run variant propagation first.
2. For existing items directly overwrite name text, description and brand on every matching Item Price.
3. Clear the valuation method cache after processing prices.
4. Eviction removes the underlying lookup from request cache when available.

**Evidence** [item.py L283–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L283-L288) `Item.on_update`; [item.py L723–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L723-L742) `Item.update_item_price`; [utils.py L592–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L592-L597) `clear_valuation_method_cache`

---

<a id="e-stk-item-060"></a>

### E-STK-ITEM-060 · Delete item dependents

`state` · trigger `on_trash` · applies to Item · confidence high

Delete all bins and prices for this item directly, then invoke document deletion on every item whose template is this item.

**Conditions**

- Delete all bins and prices for this item directly, then invoke document deletion on every item whose template is this item.

**Edge cases**

- Bins and prices are removed by direct deletion, without their own delete checks or events.

**Evidence** [item.py L744–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L744-L748) `Item.on_trash`

---

<a id="e-stk-item-061"></a>

### E-STK-ITEM-061 · Rename sequence

`state` · trigger `before_rename` · applies to Item · confidence high

Before renaming change stored item name text only if it equals the old key. For merges check properties, bundles and lead times then prune source bins. After merge check reconciliation collisions and warn about delayed balances. Always set the new code and silently rename a linked Item Lead Time if its key differs. Finish merges by resetting purchase rate and rebuilding bins.

**Conditions**

- Before renaming change stored item name text only if it equals the old key.
- For merges check properties, bundles and lead times then prune source bins.
- After merge check reconciliation collisions and warn about delayed balances.
- Always set the new code and silently rename a linked Item Lead Time if its key differs.

**Steps**

1. Before renaming change stored item name text only if it equals the old key.
2. For merges check properties, bundles and lead times then prune source bins.
3. After merge check reconciliation collisions and warn about delayed balances.
4. Always set the new code and silently rename a linked Item Lead Time if its key differs.
5. Finish merges by resetting purchase rate and rebuilding bins.

**Evidence** [item.py L750–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L750-L758) `Item.before_rename`; [item.py L760–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L760-L774) `Item.after_rename`; [item.py L776–780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L776-L780) `Item.rename_lead_time`

**Tests cited** `TestItemLeadTime.test_lead_time_is_renamed_with_its_item`

---

<a id="e-stk-item-062"></a>

### E-STK-ITEM-062 · Prune colliding bins

`state` · trigger `before_rename` · applies to Item · confidence high

Without a target delete all source bins. With a target delete source bins only in warehouses already holding target bins, preserving other demand.

**Conditions**

- Without a target delete all source bins.
- With a target delete source bins only in warehouses already holding target bins, preserving other demand.

**Edge cases**

- When the target item has no bins, no source bin is deleted.

**Evidence** [item.py L782–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L782-L789) `Item.delete_old_bins`

**Tests cited** `TestItem.test_merge_keeps_the_target_bin_reservations`, `TestItem.test_merge_keeps_the_source_demand_in_other_warehouses`

---

<a id="e-stk-item-063"></a>

### E-STK-ITEM-063 · Merge refused when one reconciliation would hold the merged item twice

`validation` · trigger `after_rename with merge (Item.after_rename)` · applies to Item · confidence high

After an item merge has moved the old item's references to the surviving code, the system groups submitted Stock Reconciliation Item rows of the surviving code by item, warehouse and parent document. If any group holds more than one row, the merge is refused. This happens when the old and the surviving item were both counted for the same warehouse in one reconciliation.

**Conditions**

- The rename is a merge.
- Only rows with `docstatus` 1 are counted.

**Refused when**

- The operation is refused when any submitted reconciliation has two or more rows for the surviving item in the same warehouse; the message names both items, links each affected Stock Reconciliation, and advises reconciling the old item in a separate document.

**Porting notes**

- The check runs after the rename has been applied, so the refusal relies on the whole rename being one transaction that rolls back.

**Evidence** [item.py L791–818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L791-L818) `Item.validate_duplicate_item_in_stock_reconciliation`

---

<a id="e-stk-item-064"></a>

### E-STK-ITEM-064 · Items must be compatible to be merged

`validation` · trigger `before_rename with merge (Item.before_rename)` · applies to Item · confidence high

Before merging one item into another, the target must exist, neither item may be a template (`has_variants`), and `stock_uom`, `is_stock_item`, `has_serial_no` and `has_batch_no` must be equal, each compared as text between the stored target values and the source document. Being a variant of a template does not by itself block the merge.

**Conditions**

- The rename is a merge.

**Refused when**

- Refused when no Item with the target code exists.
- Refused when the source or the target is a template.
- Refused when any of the four properties differs; the message lists the labels of all four properties that must match.

**Evidence** [item.py L820–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L820-L839) `Item.validate_properties_before_merge`

**Tests cited** `TestItem.test_item_cannot_be_merged_into_a_template`, `TestItem.test_item_can_be_merged_into_a_variant`

---

<a id="e-stk-item-065"></a>

### E-STK-ITEM-065 · Merge refused when both items head a product bundle

`validation` · trigger `before_rename with merge (Item.before_rename)` · applies to Item · confidence high

A merge is refused when the old code and the surviving code are each the parent item (`new_item_code`) of a Product Bundle whose `disabled` flag is 0. A disabled bundle on either side does not count, and one enabled bundle on only one side is allowed.

**Conditions**

- The rename is a merge.

**Refused when**

- Refused when both items have an enabled Product Bundle; the user is told to delete the source item's bundle before merging.

**Evidence** [item.py L841–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L841-L853) `Item.validate_duplicate_product_bundles_before_merge`

**Tests cited** `TestItem.test_item_merging_with_product_bundle`

---

<a id="e-stk-item-066"></a>

### E-STK-ITEM-066 · Merge refused when both items have a lead time record

`validation` · trigger `before_rename with merge (Item.before_rename)` · applies to Item · confidence high

A merge is refused only when both the old and the surviving item have an Item Lead Time record. A record on just one of the two items does not block the merge.

**Conditions**

- The rename is a merge.

**Refused when**

- Refused when both items have an Item Lead Time; the user is told to delete the source item's record, which is linked, first.

**Evidence** [item.py L855–868](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L855-L868) `Item.validate_duplicate_lead_times_before_merge`

**Tests cited** `TestItemLeadTime.test_merging_items_with_lead_times_is_refused_cleanly`

---

<a id="e-stk-item-067"></a>

### E-STK-ITEM-067 · Last purchase rate recomputed after a merge

`calculation` · trigger `after_rename with merge (Item.after_rename)` · applies to Item · confidence high

After a merge the surviving item's `last_purchase_rate` is overwritten with the `base_net_rate` of its latest purchase, expressed per stock unit and in company currency (see [E-STK-ITEM-097](/kb/rules/e-stk-item-1/#e-stk-item-097) and [E-STK-ITEM-098](/kb/rules/e-stk-item-1/#e-stk-item-098)), or with 0 when there is no purchase. The write does not change the item's modification timestamp. This path does not look at any setting that disables last purchase rate updates.

**Conditions**

- The rename is a merge.

**Evidence** [item.py L870–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L870-L872) `Item.set_last_purchase_rate`

**Tests cited** `TestItem.test_item_merging`

---

<a id="e-stk-item-068"></a>

### E-STK-ITEM-068 · Bins rebuilt after a merge

`automation` · trigger `after_rename with merge (Item.after_rename)` · applies to Item, Bin · confidence medium

After a merge the system rebuilds the stock balance rows (Bin) of the surviving item. It saves the current Stock Settings `allow_negative_stock`, sets it to 1, collects the distinct warehouses of all Stock Ledger Entry rows of the item (cancelled rows included) and the warehouses of its existing bins, deletes all of its bins, rebuilds each warehouse, and finally restores the saved setting.

**Steps**

1. Save `allow_negative_stock` and set it to 1.
2. Collect ledger warehouses (no cancellation filter) and bin warehouses, then delete every Bin of the item.
3. For each ledger warehouse run the full repost of [E-STK-ITEM-489](/kb/rules/e-stk-item-5/#e-stk-item-489).
4. For each warehouse that only had a bin run the same routine in bin-only mode.
5. For every warehouse in either set rebuild the reservation quantities ([E-STK-ITEM-494](/kb/rules/e-stk-item-5/#e-stk-item-494) to [E-STK-ITEM-499](/kb/rules/e-stk-item-5/#e-stk-item-499)).
6. Restore the saved `allow_negative_stock`.

**Settings**

- Stock Settings `allow_negative_stock` is forced on for the duration and then restored to its previous value.

**Edge cases**

- A warehouse with only cancelled ledger rows still gets a full repost.

**Porting notes**

- The restore is not protected by a finally block; a failure relies on transaction rollback.
- The valuation repost is only queued here ([E-STK-ITEM-489](/kb/rules/e-stk-item-5/#e-stk-item-489)), so it runs later, after the setting has been restored.

**Evidence** [item.py L874–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L874-L902) `Item.recalculate_bin_qty`; [item.py L1669–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1669-L1675) `rebuild_bin_reservations`

**Tests cited** `TestItem.test_merge_keeps_the_target_bin_reservations`, `TestItem.test_merge_keeps_the_source_demand_in_other_warehouses`, `TestItem.test_item_merging`

---

<a id="e-stk-item-069"></a>

### E-STK-ITEM-069 · Item description pushed to draft and submitted BOMs

`automation` · trigger `validate` · applies to Item, BOM · confidence high

When an existing item is saved with a `description` different from the stored one, the new description is written straight into three tables for every row with `docstatus` below 2 (draft or submitted): BOM headers whose `item` is this item, BOM Item rows whose `item_code` is this item, and BOM Explosion Item rows whose `item_code` is this item. The BOM documents are not re-saved or re-validated.

**Conditions**

- The item already exists (nothing happens on first insert).
- The description differs from the stored value.

**Edge cases**

- Cancelled BOM rows keep their old description.

**Porting notes**

- The update is a direct database write, so no BOM hooks run and no modification timestamp is changed.

**Evidence** [item.py L904–934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L904-L934) `Item.update_bom_item_desc`

---

<a id="e-stk-item-070"></a>

### E-STK-ITEM-070 · Item Defaults seeded from the item group or system defaults

`defaulting` · trigger `validate` · applies to Item · confidence high

On save, an item that has no Item Default rows and has an `item_group` receives rows automatically. If the Item Group has default rows, each is copied with exactly these fields: `company`, `default_warehouse`, `default_price_list`, `buying_cost_center`, `default_supplier`, `expense_account`, `selling_cost_center` and `income_account`; other fields of the group row are not copied. Only when the group has no rows, one row with company and default warehouse is added from the system defaults, provided both `default_warehouse` and `company` are set there and the warehouse belongs to that company.

**Conditions**

- `item_defaults` is empty and `item_group` is set.
- Only the item's own group is read; this function does not walk up to parent groups.

**Edge cases**

- An item that already has any default row is left unchanged.
- If neither source qualifies, the item stays without default rows.

**Porting notes**

- The group document is read from cache. The added rows are then checked by the Item Default validations ([E-STK-ITEM-108](/kb/rules/e-stk-item-1/#e-stk-item-108)).

**Evidence** [item.py L939–973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L939-L973) `Item.update_defaults_from_item_group`

**Tests cited** `TestItem.test_item_defaults`

---

<a id="e-stk-item-071"></a>

### E-STK-ITEM-071 · Template changes copied to its variants

`automation` · trigger `on_update (Item.on_update)` · applies to Item · confidence high

When a template item is saved, all items whose `variant_of` is that template are updated from it. With at most 30 variants they are updated at once inside the same request and the user is told they were updated; with more than 30 a background job is queued to run after commit, with a timeout of 600 (run immediately in tests). Each variant is loaded, receives the template values ([E-STK-ITEM-457](/kb/rules/e-stk-item-4/#e-stk-item-457) and [E-STK-ITEM-458](/kb/rules/e-stk-item-4/#e-stk-item-458)) and is saved with its normal validations; the background path also publishes percentage progress after each save.

**Conditions**

- The `dont_update_variants` flag is not set on the document.
- Item Variant Settings `do_not_update_variants` is off.
- The item has `has_variants` set and has at least one variant.

**Settings**

- Item Variant Settings `do_not_update_variants` switches propagation off.

**Edge cases**

- A template without variants does nothing.
- A validation failure on one variant raises out of the loop, so later variants are not processed.

**Formula**

progress percentage = variants saved so far / total variants * 100

**Evidence** [item.py L975–994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L975-L994) `Item.update_variants`; [item.py L1919–1926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1919-L1926) `update_variants`

**Tests cited** `TestItem.test_copy_fields_from_template_to_variants`, `TestItemVariantSettings.test_template_save_keeps_variant_uom_when_different_uom_allowed`, `TestItemVariantSettings.test_template_save_keeps_variant_default_uoms_when_different_uom_allowed`

---

<a id="e-stk-item-072"></a>

### E-STK-ITEM-072 · Variant must point at a template and use its attributes

`validation` · trigger `validate` · applies to Item · confidence high

For an item with `variant_of`, the referenced item must have `has_variants`. When the template's `variant_based_on` is Item Attribute, every attribute row whose (attribute, value) pair was not on the previously saved document must name an attribute listed on the template.

**Conditions**

- `variant_of` is set.
- Attribute rows are checked only for attribute-based templates, and only new or changed pairs (all rows on insert).

**Refused when**

- Refused when the referenced item is not a template.
- Refused when a new or changed row names an attribute that the template does not list.

**Evidence** [item.py L996–1023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L996-L1023) `Item.validate_variant`

**Tests cited** `TestItem.test_item_attribute_change_after_variant`

---

<a id="e-stk-item-073"></a>

### E-STK-ITEM-073 · Variant attribute must be enabled and its value known

`validation` · trigger `validate` · applies to Item · confidence high

For each new or changed attribute row of a variant of an attribute-based template, the system reads `numeric_values` and `disabled` from the template's row for that attribute. A disabled attribute is refused. For a non-numeric attribute, a non-empty value must exist among the Item Attribute Value records of that attribute. Numeric values are checked separately ([E-STK-ITEM-460](/kb/rules/e-stk-item-4/#e-stk-item-460)).

**Conditions**

- The row's (attribute, value) pair differs from every pair on the previously saved document.
- The attribute is listed on the template ([E-STK-ITEM-072](/kb/rules/e-stk-item-1/#e-stk-item-072)).

**Refused when**

- Refused when the template marks the attribute as disabled.
- Refused when a non-numeric value is not one of the attribute's defined values.

**Edge cases**

- An empty value passes this check.
- Unchanged rows are not re-checked, so an attribute disabled later does not block saving an existing variant.

**Evidence** [item.py L1025–1046](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1025-L1046) `Item.validate_variant`; [item.py L1004–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1004-L1015) `Item.validate_variant`

**Tests cited** `TestItem.test_disabled_attribute_blocks_only_attribute_changes`

---

<a id="e-stk-item-074"></a>

### E-STK-ITEM-074 · A template with variants cannot stop being a template

`validation` · trigger `validate` · applies to Item · confidence high

On an existing item, unticking `has_variants` is refused while any item has this item as `variant_of`.

**Conditions**

- The item is not new, `has_variants` is off and has just changed.

**Refused when**

- Refused when at least one variant exists; the user is told the item has variants.

**Evidence** [item.py L1048–1054](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1048-L1054) `Item.validate_has_variants`

---

<a id="e-stk-item-075"></a>

### E-STK-ITEM-075 · Attributes in use by variants cannot be removed from the template

`validation` · trigger `validate` · applies to Item · confidence high

When an existing template is saved and some previously listed attribute is missing from the new attribute table, the system looks up the attribute rows of all its variants for the removed attributes. If any variant still uses one, the save is refused. Adding or reordering attributes is not affected.

**Conditions**

- `has_variants` is set and the item is not new.
- At least one previously saved attribute is absent from the new table.

**Refused when**

- Refused when a variant uses a removed attribute; the message is a table linking each affected variant with its sorted attribute names and suggests deleting the variants or keeping the attributes.

**Evidence** [item.py L1056–1123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1056-L1123) `Item.validate_attributes_in_variants`; [item.py L1093–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1093-L1095) `Item.validate_attributes_in_variants.body`; [item.py L1097–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1097-L1101) `Item.validate_attributes_in_variants.table_row`

**Tests cited** `TestItem.test_item_attribute_change_after_variant`

---

<a id="e-stk-item-076"></a>

### E-STK-ITEM-076 · Variant structure is frozen once stock has moved

`validation` · trigger `validate` · applies to Item · confidence high

For an item that has at least one uncancelled Stock Ledger Entry, changing `has_variants` (compared as integers) or `variant_of` is refused. In addition, if the item is a template or a variant, any difference in its `attributes` table is refused. The table counts as different when the row count changes or when any row, compared in position order, differs in any field other than `modified`, `modified_by` and `creation`.

**Conditions**

- A previously saved document exists.
- The item has uncancelled stock ledger usage.

**Refused when**

- Refused when template status or template reference changes; the user is told to make a new item.
- Refused when the attribute table of a template or variant changes; the user is told to make a new item and transfer the stock.

**Edge cases**

- Reordering attribute rows counts as a change.

**Evidence** [item.py L1125–1144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1125-L1144) `Item.validate_stock_exists_for_template_item`; [item.py L709–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L709-L718) `Item.stock_ledger_created`; [item.py L709–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L709-L718) `Item.stock_ledger_created`; [document.py L1198–1223](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1198-L1223) `Document.is_child_table_same`

**Tests cited** `TestItem.test_stock_exists_against_template_item`

---

<a id="e-stk-item-077"></a>

### E-STK-ITEM-077 · Variant basis cannot change on variants or used templates

`validation` · trigger `validate` · applies to Item · confidence high

`variant_based_on` cannot differ from the stored value on an existing item that is a variant, or that is a template with at least one variant.

**Conditions**

- The item is not new.
- `variant_of` is set, or `has_variants` is set and a variant exists.

**Refused when**

- Refused when the variant basis differs from the stored one.

**Edge cases**

- New items and templates without variants may change it.

**Evidence** [item.py L1146–1151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1146-L1151) `Item.validate_variant_based_on_change`

---

<a id="e-stk-item-078"></a>

### E-STK-ITEM-078 · Stock unit and conversion units checked on save

`validation` · trigger `validate` · applies to Item · confidence high

On save, every unit in `stock_uom` and in the conversion rows must be enabled (blank and repeated names are ignored). For an existing item the stock unit change is then checked against the ledger and bins ([E-STK-ITEM-099](/kb/rules/e-stk-item-1/#e-stk-item-099)). Unless Item Variant Settings `allow_different_uom` is on, a template also runs that check for each of its variants with the template's new stock unit, and a variant must have the same `stock_uom` as its template.

**Conditions**

- The template and variant unit restrictions apply only when `allow_different_uom` is off.

**Steps**

1. Refuse disabled units.
2. For an existing item run the bin unit check on itself.
3. For a template run it on every variant.
4. For a variant compare its unit with the template's.

**Settings**

- Item Variant Settings `allow_different_uom` (when on, variant units may differ and variants are not migrated).

**Refused when**

- Refused when any used unit is disabled; the message lists them.
- Refused when a variant's stock unit differs from the template's; both units are named.

**Edge cases**

- Running the bin unit check for variants also rewrites their bins to the new unit.

**Evidence** [item.py L1153–1172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1153-L1172) `Item.validate_uom`; [uom.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L10-L17) `validate_uoms_are_enabled`

**Tests cited** `TestItem.test_disabled_uom_cannot_be_used_by_item`, `TestItem.test_variant_uom_mismatch_throws_error`

---

<a id="e-stk-item-079"></a>

### E-STK-ITEM-079 · Missing conversion factors filled and must be positive

`defaulting` · trigger `validate` · applies to Item · confidence high

For each unit conversion row with an empty or zero `conversion_factor`, the system looks up the factor from the row unit to the item's stock unit ([E-STK-ITEM-103](/kb/rules/e-stk-item-1/#e-stk-item-103), [E-STK-ITEM-104](/kb/rules/e-stk-item-1/#e-stk-item-104)) and writes it into the row. Every row must then have a factor greater than 0. A non-empty factor entered by the user is kept unchanged.

**Refused when**

- Refused when a row's factor is zero or negative, or no factor could be found; the row number is given.

**Evidence** [item.py L1174–1180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1174-L1180) `Item.validate_uom_conversion_factor`

**Tests cited** `TestItem.test_invalid_uom_conversion_factor`, `TestItem.test_preserve_explicit_uom_conversion_factor`

---

<a id="e-stk-item-080"></a>

### E-STK-ITEM-080 · Default sales and purchase units need a conversion

`validation` · trigger `validate` · applies to Item · confidence high

When Stock Settings `allow_uom_with_conversion_rate_defined_in_item` is on, a non-empty `sales_uom` or `purchase_uom` must be among the item's allowed units ([E-STK-ITEM-105](/kb/rules/e-stk-item-1/#e-stk-item-105)), using the conversion rows currently on the unsaved document.

**Conditions**

- The setting is on; otherwise no check is made.

**Settings**

- Stock Settings `allow_uom_with_conversion_rate_defined_in_item`.

**Refused when**

- Refused when the default sales or purchase unit has no conversion; the message names the field and unit and offers adding a conversion or disabling the setting.

**Evidence** [item.py L1182–1198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1182-L1198) `Item.validate_default_uoms`; [item.py L1842–1855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1842-L1855) `get_allowed_uoms`

**Tests cited** `TestItem.test_default_uoms_need_conversion_when_uoms_are_restricted`, `TestItem.test_variant_default_uom_can_use_template_conversion`

---

<a id="e-stk-item-081"></a>

### E-STK-ITEM-081 · Templates and variants need a unique attribute list

`validation` · trigger `validate` · applies to Item · confidence high

For a template or a variant, an empty `variant_based_on` is set to Item Attribute. On that basis the attribute table must not be empty and no attribute name may appear twice, even with different values.

**Conditions**

- `has_variants` or `variant_of` is set.

**Refused when**

- Refused when the attribute table is empty.
- Refused when an attribute is selected more than once.

**Edge cases**

- With the Manufacturer basis no attribute checks apply.

**Evidence** [item.py L1200–1217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1200-L1217) `Item.validate_attributes`

---

<a id="e-stk-item-082"></a>

### E-STK-ITEM-082 · No two variants may share an attribute combination

`validation` · trigger `validate` · applies to Item · confidence high

When an attribute-based variant is new, or its ordered list of (attribute, value as text) pairs has changed, rows whose value is blank or only spaces are removed and the rest renumbered from 1. The system then searches for another variant of the same template with exactly this combination ([E-STK-ITEM-459](/kb/rules/e-stk-item-4/#e-stk-item-459)) and refuses a duplicate; otherwise it validates the values ([E-STK-ITEM-460](/kb/rules/e-stk-item-4/#e-stk-item-460), [E-STK-ITEM-461](/kb/rules/e-stk-item-4/#e-stk-item-461)) and stamps `variant_of` on each remaining row.

**Conditions**

- `variant_of` is set and `variant_based_on` is Item Attribute.
- The item is new, has no previously saved document, or the attribute pairs changed.

**Refused when**

- Refused when another variant of the template has the same combination; it is named.

**Edge cases**

- If removing blank rows leaves no attribute, the duplicate lookup itself refuses the save ([E-STK-ITEM-459](/kb/rules/e-stk-item-4/#e-stk-item-459)).

**Evidence** [item.py L1219–1243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1219-L1243) `Item.validate_variant_attributes`; [item.py L1245–1253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1245-L1253) `Item.has_attribute_changes`; [item.py L1250–1251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1250-L1251) `Item.has_attribute_changes.get_values`

**Tests cited** `TestItem.test_edited_variant_is_checked_for_duplicates_and_range`

---

<a id="e-stk-item-083"></a>

### E-STK-ITEM-083 · Valuation method cannot move to or from Standard Cost after stock

`validation` · trigger `validate` · applies to Item · confidence high

On an existing item whose `valuation_method` has changed, if either the old or the new value is Standard Cost and the item has any uncancelled Stock Ledger Entry, the change is refused.

**Conditions**

- The item is not new and the valuation method changed.

**Refused when**

- Refused when switching into or out of Standard Cost on an item with stock transactions.

**Evidence** [item.py L1255–1267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1255-L1267) `Item.validate_standard_cost_change`; [item.py L1269–1277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1269-L1277) `Item.is_standard_cost_valuation_change`; [item.py L709–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L709-L718) `Item.stock_ledger_created`

**Tests cited** `TestItemStandardCost.test_valuation_method_change_blocked_with_stock`

---

<a id="e-stk-item-084"></a>

### E-STK-ITEM-084 · Stock attributes locked by submitted documents

`validation` · trigger `validate` · applies to Item · confidence high

On save of an existing item, `has_serial_no`, `is_stock_item`, `is_customer_provided_item`, `valuation_method` and `has_batch_no` are compared as text with the stored values. If any remain changed and a linked transaction exists ([E-STK-ITEM-085](/kb/rules/e-stk-item-1/#e-stk-item-085)), the save is refused. A change of valuation method is ignored by this check whenever the new value is Moving Average.

**Conditions**

- The item is not new and has a stored record.

**Steps**

1. If the stored method is empty and the document now has one, treat the stored value as Stock Settings `valuation_method`, or FIFO if that is empty.
2. List the fields that differ.
3. Drop `valuation_method` from the list if the new value is Moving Average.
4. If the list is not empty, search for a linked transaction and refuse if found.
5. Otherwise, if `is_stock_item` was just switched off, check open bin quantities ([E-STK-ITEM-086](/kb/rules/e-stk-item-1/#e-stk-item-086)).

**Settings**

- Stock Settings `valuation_method` (default FIFO) stands in for an empty stored method.

**Refused when**

- Refused when a changed locked field has a linked transaction; the message lists the field labels and, when available, links an example document.

**Edge cases**

- Filling an empty method with the global default is not a change; the company-level valuation method is not consulted here.

**Evidence** [item.py L1279–1326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1279-L1326) `Item.cant_change`

**Tests cited** `TestItem.test_customer_provided_flag_is_locked_after_stock_transactions`, `TestItem.test_maintain_stock_cannot_be_turned_on_after_an_invoice`, `TestItem.test_maintain_stock_can_be_turned_off_after_a_sales_invoice_without_stock_update`, `TestItem.test_maintain_stock_cannot_be_turned_off_after_a_sales_invoice_with_stock_update`, `TestItem.test_maintain_stock_cannot_be_turned_off_after_a_purchase_invoice`, `TestItem.test_maintain_stock_can_be_turned_off_after_a_closed_sales_order`

---

<a id="e-stk-item-085"></a>

### E-STK-ITEM-085 · What counts as a linked transaction for the item lock

`validation` · trigger `validate` · applies to Item · confidence high

The lock first looks for any uncancelled Stock Ledger Entry of the item and returns its voucher. Failing that, it looks for a submitted (`docstatus` 1) row in Delivery Note, POS Invoice, Purchase Receipt, Stock Entry and Stock Reconciliation, in that order, and also in Purchase Invoice when `is_stock_item` is among the changed fields. When stock maintenance is being switched on, it further looks in Sales Order, Purchase Order, Material Request and Work Order rows, then in Product Bundle (by `new_item_code`), then in submitted BOM (by `item`). The first match wins.

**Conditions**

- Called only when a locked field changed ([E-STK-ITEM-084](/kb/rules/e-stk-item-1/#e-stk-item-084)).

**Edge cases**

- The Product Bundle lookup has no status or disabled filter, so a disabled bundle also blocks enabling stock maintenance.
- With no match the change is allowed.

**Evidence** [item.py L1431–1483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1431-L1483) `Item._get_linked_submitted_documents`

**Tests cited** `TestItem.test_maintain_stock_cannot_be_turned_on_after_an_invoice`, `TestItem.test_maintain_stock_can_be_turned_off_after_a_sales_invoice_without_stock_update`, `TestItem.test_maintain_stock_cannot_be_turned_off_after_a_purchase_invoice`, `TestItem.test_maintain_stock_cannot_be_turned_on_after_a_sales_order`

---

<a id="e-stk-item-086"></a>

### E-STK-ITEM-086 · Stock maintenance cannot be switched off with open quantities

`validation` · trigger `validate` · applies to Item · confidence high

When `is_stock_item` is being switched off and no linked transaction was found, the save is refused if any Bin of the item has a non-zero `reserved_qty`, `ordered_qty`, `indented_qty`, `planned_qty`, `reserved_qty_for_production`, `reserved_qty_for_sub_contract`, `reserved_qty_for_production_plan` or `reserved_stock`. Negative values also block.

**Conditions**

- `is_stock_item` changed and is now off.

**Refused when**

- Refused for one offending bin (the first returned, no ordering); the message names the item, the warehouse and each non-zero quantity, and asks to complete, close or cancel the transactions holding them.

**Evidence** [item.py L1325–1326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1325-L1326) `Item.cant_change`; [item.py L1328–1367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1328-L1367) `Item.validate_no_open_quantity_in_bin`

**Tests cited** `TestItem.test_maintain_stock_cannot_be_turned_off_while_a_sales_order_reserves_it`

---

<a id="e-stk-item-087"></a>

### E-STK-ITEM-087 · Per-serial valuation cannot be enabled once serials exist

`validation` · trigger `validate` · applies to Item · confidence high

On an existing item, switching `use_serial_no_wise_valuation` from off to on is refused if any Serial No record exists for the item, whatever its status.

**Conditions**

- A previously saved document exists, the flag is now on and was off.

**Refused when**

- Refused when serial numbers already exist, because their individual costs were never tracked.

**Evidence** [item.py L1369–1382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1369-L1382) `Item.validate_serial_no_wise_valuation`

---

<a id="e-stk-item-088"></a>

### E-STK-ITEM-088 · Moving Average forced when per-serial valuation is off

`defaulting` · trigger `validate` · applies to Item · confidence high

For a serialised item with `use_serial_no_wise_valuation` off that has uncancelled ledger entries, `valuation_method` is set to Moving Average, but only when the flag is being turned off now (or there is no previous document). If in that same save the user changed the method to FIFO, LIFO or Standard Cost, the save is refused instead. An item whose flag was already off keeps its own method.

**Conditions**

- `has_serial_no` is on and `use_serial_no_wise_valuation` is off.
- There is no previous document, or in it the flag was on.
- At least one uncancelled Stock Ledger Entry exists.

**Refused when**

- Refused when an existing item's method is changed to FIFO, LIFO or Standard Cost while the flag is being switched off.

**Edge cases**

- Without stock ledger entries the method is left as entered.

**Porting notes**

- This runs after the submitted-document lock ([E-STK-ITEM-084](/kb/rules/e-stk-item-1/#e-stk-item-084)), so the forced value is not itself checked by that lock.

**Evidence** [item.py L1384–1410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1384-L1410) `Item.set_valuation_method_for_serial_no_wise_valuation`

---

<a id="e-stk-item-089"></a>

### E-STK-ITEM-089 · Serial tracking cannot be removed while bundles exist

`validation` · trigger `validate` · applies to Item · confidence high

When an existing serialised item has `has_serial_no` switched off, the save is refused if any Serial and Batch Bundle of the item has `docstatus` below 2 (draft or submitted).

**Conditions**

- The item is not new, was serialised in the previous document and no longer is.

**Refused when**

- Refused when such a bundle exists; the user is told to delete or cancel it first.

**Evidence** [item.py L1412–1429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1412-L1429) `Item.validate_serialized_change_with_bundle`

**Tests cited** `TestItem.test_cannot_unset_serialized_while_bundle_exists`

---

<a id="e-stk-item-090"></a>

### E-STK-ITEM-090 · Warning when reorder levels exist but auto reorder is off

`validation` · trigger `validate` · applies to Item · confidence high

If an item has reorder level rows while Stock Settings `auto_indent` is off, an orange warning says that automatic reordering must be enabled. The save is not blocked and the rows are kept.

**Settings**

- Stock Settings `auto_indent`.

**Evidence** [item.py L1485–1493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1485-L1493) `Item.validate_auto_reorder_enabled_in_stock_settings`

---

<a id="e-stk-item-091"></a>

### E-STK-ITEM-091 · Serial or batch tracking needs the global switch

`validation` · trigger `validate` · applies to Item · confidence high

While Stock Settings `enable_serial_and_batch_no_for_item` is off, `has_serial_no` and `has_batch_no` cannot be newly switched on, including on a new item. Flags that were already on in the previous document may stay on.

**Conditions**

- The setting is off.

**Settings**

- Stock Settings `enable_serial_and_batch_no_for_item`.

**Refused when**

- Refused for the first of the two flags that is newly enabled; the message names the flag and links Stock Settings.

**Evidence** [item.py L1495–1509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1495-L1509) `Item.validate_serial_and_batch_no_enabled_in_stock_settings`

**Tests cited** `TestItem.test_serial_and_batch_flags_blocked_when_not_activated`

---

<a id="e-stk-item-092"></a>

### E-STK-ITEM-092 · Helper that creates an Item Price

`data-model` · trigger `called-by: make_item_price (no caller found in the application code searched)` · applies to Item Price · confidence medium

The helper inserts an Item Price with the given item code, price list and price list rate, leaving all other fields to the Item Price defaults and validations, with normal permission checks.

**Open questions**

- No production caller of this module function was found.

**Evidence** [item.py L1532–1540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1532-L1540) `make_item_price`

---

<a id="e-stk-item-093"></a>

### E-STK-ITEM-093 · Item activity heatmap counts stock ledger rows

`report` · trigger `framework timeline data for the Item form (get_timeline_data)` · applies to Item · confidence high

The Item activity heatmap counts the uncancelled Stock Ledger Entry rows of the item per `posting_date`, for posting dates strictly later than one year before the database current date. There is no upper bound, so future-dated entries are included. The result maps the Unix timestamp of each date to its count.

**Evidence** [item.py L1543–1556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1543-L1556) `get_timeline_data`

**Tests cited** `TestItem.test_heatmap_data`

---

<a id="e-stk-item-094"></a>

### E-STK-ITEM-094 · Item must not be expired or disabled

`validation` · trigger `called-by: validate_end_of_life (item details lookup, buying item validation, Stock Reconciliation item validation, Work Order production item, Asset Capitalization)` · applies to buying transactions, Stock Reconciliation, Work Order, Asset Capitalization, item details lookup · confidence high

The check refuses an item whose `end_of_life` date is on or before today, and then an item that is `disabled`. When the caller passes no end date, or no disabled value, both are re-read from the Item. An empty date or the value 0000-00-00 means no expiry.

**Refused when**

- Refused when the end of life date is today or earlier; the message gives the item and date.
- Refused when the item is disabled.

**Edge cases**

- Stock Reconciliation collects these errors row by row and reports them together.

**Evidence** [item.py L1559–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1559-L1569) `validate_end_of_life`

---

<a id="e-stk-item-095"></a>

### E-STK-ITEM-095 · Item must be a stock item

`validation` · trigger `called-by: validate_is_stock_item (Stock Reconciliation item validation)` · applies to Stock Reconciliation · confidence high

The check refuses an item unless its `is_stock_item` value equals 1. A false or missing value passed by the caller is re-read from the Item first.

**Refused when**

- Refused when the item does not maintain stock.

**Evidence** [item.py L1572–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1572-L1577) `validate_is_stock_item`

**Tests cited** `TestItem.test_validate_stock_item`

---

<a id="e-stk-item-096"></a>

### E-STK-ITEM-096 · Item must not be cancelled

`validation` · trigger `called-by: validate_cancelled_item (Stock Reconciliation item validation)` · applies to Stock Reconciliation · confidence high

The check refuses an item whose `docstatus` is 2. The status is read from the Item only when the caller passes none.

**Refused when**

- Refused when the item is cancelled.

**Evidence** [item.py L1580–1585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1580-L1585) `validate_cancelled_item`

---

<a id="e-stk-item-097"></a>

### E-STK-ITEM-097 · Which past purchase lines count as purchase history

`data-model` · trigger `called-by: get_last_purchase_details` · applies to Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

For one purchase document type, the candidate is the single newest line of the item from submitted documents, excluding free lines (`is_free_item`), documents from internal suppliers (`is_internal_supplier`) and, if given, one named document. Purchase Receipts and Purchase Invoices also exclude returns and are ordered by posting date, posting time and name, all descending; Purchase Orders are ordered by transaction date and name, descending. The line supplies `conversion_factor`, `base_price_list_rate`, `base_rate`, `base_net_rate` and `discount_percentage`.

**Conditions**

- Header `docstatus` is 1.

**Edge cases**

- When the newest document has several lines of the item, the line chosen among them is not defined by the ordering.
- Purchase Invoices are not filtered on whether they updated stock.

**Evidence** [item.py L1629–1666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1629-L1666) `get_purchase_voucher_details`

---

<a id="e-stk-item-098"></a>

### E-STK-ITEM-098 · Latest purchase rates converted to the requested unit and currency

`calculation` · trigger `called-by: get_last_purchase_details (merge of items, last purchase rate update on submit and cancel, Purchase Order rate fetch, buying item details when no price list rate)` · applies to Item, buying transactions · confidence high

The latest purchase is chosen by date among the newest line of Purchase Order, Purchase Receipt and Purchase Invoice; on equal dates the order wins over the receipt and the receipt over the invoice. Its `base_price_list_rate`, `base_rate` and `base_net_rate` are multiplied by the requested unit factor (1 if empty) divided by the historic `conversion_factor`, giving company-currency rates per requested unit. `price_list_rate`, `rate` and `discount_amount` are those values divided by the requested `conversion_rate` (1 if empty).

**Conditions**

- With no candidate in any of the three types an empty result is returned.

**Edge cases**

- A rate above the price list rate gives a discount of 0.
- No rounding is applied.
- A historic factor of zero or empty would divide by zero; there is no guard.
- `discount_percentage` is carried unchanged.

**Porting notes**

- The result is cached for the request, keyed by the arguments, so a purchase submitted later in the same request is not seen by an identical call.

**Formula**

unit factor = requested unit factor / historic unit factor; each base rate (price list, rate, net) = historic base value * unit factor; price list rate = base price list rate / requested conversion rate; rate = base rate / requested conversion rate; discount = max(base price list rate - base rate, 0) / requested conversion rate

**Evidence** [item.py L1589–1626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1589-L1626) `get_last_purchase_details`

---

<a id="e-stk-item-099"></a>

### E-STK-ITEM-099 · Stock unit change guarded by ledger and open bin quantities

`validation` · trigger `called-by: check_stock_uom_with_bin (Item.validate_uom for the item and, for templates, its variants)` · applies to Item, Bin · confidence high

When the proposed stock unit differs from the stored one, one uncancelled Stock Ledger Entry of the item is read and the change is refused if that entry's unit differs from the proposed unit. It is also refused if any Bin with another unit has a quantity greater than 0 in `reserved_qty`, `ordered_qty`, `indented_qty`, `planned_qty`, `reserved_qty_for_production`, `reserved_qty_for_sub_contract`, `reserved_qty_for_production_plan` or `reserved_stock`. Otherwise all bins of the item are rewritten to the proposed unit.

**Conditions**

- The proposed unit differs from the stored `stock_uom`; otherwise nothing is read or written.

**Refused when**

- Refused when the ledger already uses another unit; the user is told to create a new item.
- Refused when a bin holds an open positive quantity; the user is told to cancel the linked documents or create a new item.

**Edge cases**

- Negative bin quantities do not block.
- Only one ledger entry, in no defined order, is inspected.

**Porting notes**

- The bin update is a direct database write made during validation.

**Evidence** [item.py L1678–1717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1678-L1717) `check_stock_uom_with_bin`

**Tests cited** `TestItem.test_stock_uom_cannot_change_while_a_work_order_reserves_it`, `TestItem.test_check_stock_uom_with_bin`, `TestItem.test_check_stock_uom_with_bin_no_sle`, `TestItem.test_stock_uom_can_change_after_stock_is_cancelled`

---

<a id="e-stk-item-100"></a>

### E-STK-ITEM-100 · Company defaults overlaid on the item data

`defaulting` · trigger `called-by: get_item_defaults (item details, order mapping, stock entry, subscription, asset capitalization and other callers; initial Item Price creation)` · applies to all transactions that read item defaults · confidence high

The lookup returns the whole cached Item as a mapping and, for every Item Default row of the requested company, copies all of the row's values except `name` over it, later rows overriding earlier ones. With no matching row the plain item data is returned. No permission check is made.

**Edge cases**

- Empty values in the company row also overwrite item keys of the same name.

**Porting notes**

- Child-row bookkeeping keys other than `name` can replace the item's keys of the same name in this result.

**Evidence** [item.py L1720–1730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1720-L1730) `get_item_defaults`

**Tests cited** `TestItem.test_item_defaults`

---

<a id="e-stk-item-101"></a>

### E-STK-ITEM-101 · Remember an income account as the item's company default

`defaulting` · trigger `validate of selling documents (set_default_income_account_for_item calls set_item_default)` · applies to Item, selling transactions · confidence high

When a selling document is validated, each line with an item and an `income_account` other than the company's `default_income_account` offers that account as the item's default; lines are processed in item code order. If the item has a default row for the company, the field is written only when it is empty; only the first matching row is considered. If there is no row for the company, a new row with the company and the value is inserted. The item cache is cleared after a write.

**Conditions**

- Called only for lines whose income account differs from the company default.

**Edge cases**

- A field that already has a value is never overwritten.

**Porting notes**

- Writes go directly to the database, without Item validation or an Item permission check, as a side effect of saving another document.

**Evidence** [item.py L1733–1746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1733-L1746) `set_item_default`; [selling_controller.py L1470–1481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1470-L1481) `set_default_income_account_for_item`

**Tests cited** `TestItem.test_set_item_default_refreshes_cached_item`

---

<a id="e-stk-item-102"></a>

### E-STK-ITEM-102 · Full item data lookup with optional company defaults

`permission` · trigger `api:erpnext.stock.doctype.item.item.get_item_details; called-by: BOM through _get_item_details` · applies to Item · confidence high

The public method requires permission on the requested Item and returns its whole data. The internal form used by server code skips that check by default. With a company, the result starts from the company-default overlay ([E-STK-ITEM-100](/kb/rules/e-stk-item-1/#e-stk-item-100)) and the item's own values are then laid over it, so the item wins wherever both have the same key.

**Refused when**

- The public call is refused when the user may not read the item.

**Evidence** [item.py L1750–1753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1750-L1753) `get_item_details`; [item.py L1756–1768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1756-L1768) `_get_item_details`

---

<a id="e-stk-item-103"></a>

### E-STK-ITEM-103 · Unit conversion factor from a direct or reverse record

`calculation` · trigger `api:erpnext.stock.doctype.item.item.get_uom_conv_factor; called-by: item validation, item details conversion lookup, Product Bundle, Production Plan, child item update` · applies to Item, all transactions · confidence high

The factor from a unit to the stock unit is 1 when both are equal. Otherwise a UOM Conversion Factor record in that direction with a positive `value` is returned unrounded. Failing that, a positive record in the reverse direction gives 1 divided by its value, rounded to the precision of the `value` field.

**Edge cases**

- Two empty arguments are equal and give 1.

**Porting notes**

- The public method makes no permission check.

**Formula**

factor = 1 / value of the reverse record

**Evidence** [item.py L1772–1797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1772-L1797) `get_uom_conv_factor`

**Tests cited** `TestItem.test_uom_conversion_factor`, `TestItem.test_uom_conv_base_case`

---

<a id="e-stk-item-104"></a>

### E-STK-ITEM-104 · Unit conversion factor through a shared third unit

`calculation` · trigger `called-by: get_uom_conv_factor when no direct or reverse record exists` · applies to Item, all transactions · confidence high

First a pair of positive records of one category with the same source unit is sought, one leading to the stock unit and one to the requested unit; the factor is the first value divided by the second. Failing that, a pair of one category with the same target unit is sought, one starting at the requested unit and one at the stock unit. In each case the first pair ordered by the two record names is used and the quotient is rounded to the precision of the `value` field. If neither exists, no factor is returned.

**Formula**

shared source: factor = value(common to stock unit) / value(common to requested unit); shared target: factor = value(requested to common) / value(stock unit to common)

**Evidence** [item.py L1799–1839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1799-L1839) `get_uom_conv_factor`

**Tests cited** `TestItem.test_uom_conv_intermediate`, `TestItem.test_uom_conv_intermediate_with_shared_target`, `TestItem.test_uom_conv_intermediate_with_shared_target_is_deterministic`, `TestItem.test_uom_conv_intermediate_with_shared_target_ignores_zero_divisor`, `TestUOMCategory.test_conversion_does_not_bridge_categories`

---

<a id="e-stk-item-105"></a>

### E-STK-ITEM-105 · Allowed units of an item and their factors

`calculation` · trigger `called-by: get_allowed_uoms (default unit check, transaction row unit check, unit search on transaction forms)` · applies to Item, all transactions · confidence high

The allowed units of an item are its stock unit with factor 1, plus the template's conversion units when the template rows' stock unit equals the item's, plus the item's own conversion units. Only rows with a factor greater than 0 are added. A later entry replaces an earlier one for the same unit, so the item's own factor wins over the template's. For an unsaved Item document its current rows are used; otherwise stored rows ordered by row index.

**Evidence** [item.py L1842–1855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1842-L1855) `get_allowed_uoms`; [item.py L1858–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1858-L1875) `get_uom_conversions`

**Tests cited** `TestItem.test_variant_default_uom_can_use_template_conversion`

---

<a id="e-stk-item-106"></a>

### E-STK-ITEM-106 · Transaction line units need an item conversion

`validation` · trigger `validate of selling and buying documents (validate_item_uoms); update of child rows on submitted orders for new rows and rows whose unit changed` · applies to selling transactions, buying transactions · confidence high

When Stock Settings `allow_uom_with_conversion_rate_defined_in_item` is on, every line that has both `item_code` and `uom` must use a unit allowed for that item ([E-STK-ITEM-105](/kb/rules/e-stk-item-1/#e-stk-item-105)).

**Conditions**

- The setting is on.
- Lines lacking an item code or unit are skipped.

**Settings**

- Stock Settings `allow_uom_with_conversion_rate_defined_in_item`.

**Refused when**

- Refused at the first line whose unit has no conversion; the message gives row, unit and item. A line naming a non-existent item is refused the same way.

**Evidence** [item.py L1878–1903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1878-L1903) `validate_item_uoms`

---

<a id="e-stk-item-107"></a>

### E-STK-ITEM-107 · Attribute value suggestions

`permission` · trigger `api:erpnext.stock.doctype.item.item.get_item_attribute (Item form autocomplete)` · applies to Item Attribute · confidence high

The lookup requires Item permission and returns the values of the given attribute that contain the typed text (all values when the text is empty). The text is placed in a pattern match without escaping, and no ordering or limit is specified.

**Refused when**

- Refused when the user has no permission on Item.

**Evidence** [item.py L1907–1916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1907-L1916) `get_item_attribute`

**Tests cited** `TestItem.test_attribute_completions`

---

<a id="e-stk-item-108"></a>

### E-STK-ITEM-108 · Default rows' linked records must belong to the row company

`validation` · trigger `validate of Item, Item Group and Brand (validate_item_defaults)` · applies to Item, Item Group, Brand · confidence high

For every default row and every link field of Item Default that points to Warehouse, Cost Center or Account, a filled value whose record has a company different from the row's company is refused. A linked record with no company passes. Each row is then checked for its inventory account ([E-STK-ITEM-110](/kb/rules/e-stk-item-1/#e-stk-item-110)) and expense account currencies ([E-STK-ITEM-109](/kb/rules/e-stk-item-1/#e-stk-item-109)).

**Refused when**

- Refused when a linked warehouse, cost center or account belongs to another company; the message gives the row, record and company.

**Evidence** [item.py L936–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L936-L937) `Item.validate_item_defaults`; [item.py L1937–1960](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1937-L1960) `validate_item_default_company_links`

**Tests cited** `TestItem.test_item_default_validations`, `TestItem.test_item_default_accounts_follow_the_company_and_type`

---

<a id="e-stk-item-109"></a>

### E-STK-ITEM-109 · Purchase expense account pairs must be in company currency

`validation` · trigger `validate of Item, Item Group and Brand default rows` · applies to Item, Item Group, Brand · confidence high

Each filled `purchase_expense_account`, `purchase_expense_contra_account`, `expenses_added_to_stock_account` and `expenses_added_to_stock_contra_account` must have an account currency equal to the row company's `default_currency`. Empty fields are skipped.

**Refused when**

- Refused when one of these accounts is in another currency; the message gives the row, field, account and required currency.

**Evidence** [item.py L1963–1985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1963-L1985) `validate_expense_pair_account_currency`

**Tests cited** `TestItem.test_item_default_expense_pair_account_in_company_currency`

---

<a id="e-stk-item-110"></a>

### E-STK-ITEM-110 · Default inventory account must be a Stock ledger account

`validation` · trigger `validate of Item, Item Group and Brand default rows` · applies to Item, Item Group, Brand · confidence high

A filled `default_inventory_account` must be an account of type Stock that is not a group.

**Refused when**

- Refused when the account has another type or is a group; the row and account are named.

**Evidence** [item.py L1988–2001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1988-L2001) `validate_default_inventory_account`

**Tests cited** `TestItem.test_item_default_accounts_follow_the_company_and_type`

---

<a id="e-stk-item-111"></a>

### E-STK-ITEM-111 · Asset naming series choices

`integration` · trigger `api:erpnext.stock.doctype.item.item.get_asset_naming_series (Item form when Is Fixed Asset changes); Item onload` · applies to Item, Asset · confidence high

The method returns the option text of the `naming_series` field of the Asset document type, with no filtering and no permission check of its own.

**Evidence** [item.py L2005–2008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2005-L2008) `get_asset_naming_series`; [asset.py L1345–1347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1345-L1347) `get_asset_naming_series`

---

<a id="e-stk-item-112"></a>

### E-STK-ITEM-112 · Current prices shown on the item

`report` · trigger `api:erpnext.stock.doctype.item.item.get_item_prices (Item form prices tab)` · applies to Item, Item Price · confidence high

With read permission on Item Price, the method lists the Item Price records of the item that the user is permitted to see, excluding cancelled ones, whose `valid_upto` is empty or today or later, ordered by price list. It returns at most 10 and sets `has_more` when an eleventh exists. Each entry has name, price list, rate, currency, unit, customer, supplier, buying and selling flags and end date.

**Refused when**

- Refused when the user lacks read permission on Item Price.

**Edge cases**

- The start date of a price is not checked, so prices that start in the future are listed.

**Porting notes**

- The record-level permission filter matters: a user limited to some price lists must not see other parties' rates.

**Evidence** [item.py L2022–2051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2022-L2051) `get_item_prices`; [item.py L2018–2018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2018-L2018) `<module>`

---

<a id="e-stk-item-113"></a>

### E-STK-ITEM-113 · Manual opening stock only for untracked stock items without history

`permission` · trigger `api:erpnext.stock.doctype.item.item.make_opening_stock_entry (Item form opening stock dialog)` · applies to Item, Stock Reconciliation · confidence high

Creating opening stock from the item requires write permission on that item. The item must maintain stock, must be neither serialised nor batched, and must have no uncancelled Stock Ledger Entry.

**Refused when**

- Refused without write permission on the item.
- Refused for a non-stock item.
- Refused for a serialised or batched item, which must use a Stock Reconciliation.
- Refused when stock transactions already exist.

**Evidence** [item.py L2055–2078](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2055-L2078) `make_opening_stock_entry`; [item.py L709–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L709-L718) `Item.stock_ledger_created`; [item.py L709–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L709-L718) `Item.stock_ledger_created`

---

<a id="e-stk-item-114"></a>

### E-STK-ITEM-114 · Manual opening quantity, rate and warehouse checks

`validation` · trigger `api:erpnext.stock.doctype.item.item.make_opening_stock_entry` · applies to Item, Stock Reconciliation · confidence high

The opening quantity must be greater than 0 and the valuation rate must not be negative (0 is allowed). An explicitly given warehouse must belong to the requested company. The warehouse actually used is then chosen as in [E-STK-ITEM-115](/kb/rules/e-stk-item-1/#e-stk-item-115).

**Refused when**

- Refused when the quantity is zero or negative.
- Refused when the valuation rate is negative.
- Refused when the given warehouse belongs to another company or does not exist.

**Edge cases**

- A group or disabled warehouse is not rejected by these checks.

**Evidence** [item.py L2080–2091](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2080-L2091) `make_opening_stock_entry`

---

<a id="e-stk-item-115"></a>

### E-STK-ITEM-115 · Opening warehouse priority

`defaulting` · trigger `api:erpnext.stock.doctype.item.item.make_opening_stock_entry` · applies to Item · confidence high

The warehouse for manual opening stock is chosen in this order: the warehouse given by the caller; the first Item Default row of the requested company that has a `default_warehouse`; the company's `default_warehouse`; a Warehouse of that company whose `warehouse_name` equals the translated word Stores. If none is found the operation is refused.

**Refused when**

- Refused when no warehouse can be determined; the user is told to set a default warehouse on the item or the company.

**Edge cases**

- The fallbacks do not check whether the warehouse is a group or disabled, and the translated name depends on the current user language.

**Evidence** [item.py L2194–2214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2194-L2214) `get_default_warehouse_for_opening_stock`

---

<a id="e-stk-item-116"></a>

### E-STK-ITEM-116 · Manual opening reconciliation and its offset account

`posting` · trigger `api:erpnext.stock.doctype.item.item.make_opening_stock_entry` · applies to Item, Stock Reconciliation · confidence high

The offset account is a non-group account of type Temporary of the company (no ordering, any one of them). With it, an Opening Stock reconciliation is created and submitted ([E-STK-ITEM-117](/kb/rules/e-stk-item-1/#e-stk-item-117)), a comment is added to it, a success message with a link is shown, and its name is returned.

**Refused when**

- Refused when the company has no non-group Temporary account.

**Porting notes**

- Item write permission alone is checked here; no flag bypasses the permission checks when the reconciliation is inserted and submitted.

**Evidence** [item.py L2093–2124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2093-L2124) `make_opening_stock_entry`

---

<a id="e-stk-item-117"></a>

### E-STK-ITEM-117 · Opening stock reconciliation contents

`posting` · trigger `called-by: create_opening_stock_reconciliation (manual opening; opening stock after a new item is inserted)` · applies to Stock Reconciliation · confidence high

An Opening Stock reconciliation is inserted with the company, the given expense account and one row: item, warehouse, quantity, valuation rate, `allow_zero_valuation_rate` set only when the rate equals 0, and `reconcile_all_serial_batch` set to 1. Tracking is attached ([E-STK-ITEM-118](/kb/rules/e-stk-item-1/#e-stk-item-118)) and the document is then submitted and returned. No posting date or time is set here, so the document defaults apply.

**Evidence** [item.py L2127–2158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2127-L2158) `create_opening_stock_reconciliation`

**Tests cited** `TestItem.test_opening_stock_as_string`, `TestItem.test_opening_stock_for_serial_batch`

---

<a id="e-stk-item-118"></a>

### E-STK-ITEM-118 · Serial and batch bundle for opening stock

`automation` · trigger `called-by: create_opening_stock_reconciliation, between insert and submit` · applies to Stock Reconciliation, Serial and Batch Bundle · confidence high

If the item of the first reconciliation row is serialised or batched, an inward Serial and Batch Bundle is created unsubmitted for that row, using the row's warehouse, quantity and valuation rate (as average rate) and the document's company, posting date and time. Its name is stored on the row without changing the modification time. Otherwise, or if no bundle is returned, nothing changes.

**Edge cases**

- The manual opening method refuses tracked items earlier, so this applies to opening stock entered on a new item.

**Evidence** [item.py L2161–2191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2161-L2191) `set_opening_stock_serial_batch_bundle`

**Tests cited** `TestItem.test_opening_stock_for_batch_without_series`, `TestItem.test_opening_stock_for_serial_batch`

---

<a id="e-stk-item-119"></a>

### E-STK-ITEM-119 · Series syntax

`validation` · trigger `validate` · applies to Item · confidence high

Trim serial and batch series, storing null for blank. For each remaining value split on periods ignoring empty components. Collect sorted distinct characters outside Unicode word characters, hyphen, space, slash, period, hash and braces. Check numbering and fields before checking prefix only if there are no problems.

**Conditions**

- Trim serial and batch series, storing null for blank.
- For each remaining value split on periods ignoring empty components.
- Check numbering and fields before checking prefix only if there are no problems.
- Collect sorted distinct characters outside Unicode word characters, hyphen, space, slash, period, hash and braces.

**Steps**

1. Trim serial and batch series, storing null for blank.
2. For each remaining value split on periods ignoring empty components.
3. Collect sorted distinct characters outside Unicode word characters, hyphen, space, slash, period, hash and braces.
4. Check numbering and fields before checking prefix only if there are no problems.

**Refused when**

- Reject the series if any collected syntax, field or prefix problem remains.

**Edge cases**

- Trim serial and batch series, storing null for blank.
- For each remaining value split on periods ignoring empty components.
- Check numbering and fields before checking prefix only if there are no problems.

**Evidence** [item_series.py L19–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L19-L24) `validate_item_series`; [item_series.py L28–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L28-L35) `ItemSeries.__init__`; [item_series.py L37–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L37-L45) `ItemSeries.validate`; [item_series.py L47–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L47-L54) `ItemSeries.check_characters`; [item_series.py L9–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L9-L16) `<module>`

**Tests cited** `TestItem.test_faulty_serial_and_batch_series_are_rejected`, `TestItem.test_valid_serial_and_batch_series_are_accepted`, `TestItem.test_existing_item_with_faulty_series_cannot_be_saved`

---

<a id="e-stk-item-120"></a>

### E-STK-ITEM-120 · Number components

`validation` · trigger `validate` · applies to Item · confidence high

Flag more than one continuous run of hashes and any run sharing a component with other text. Suggest separating every run from adjacent text by periods and discarding empty pieces.

**Conditions**

- Flag more than one continuous run of hashes and any run sharing a component with other text.

**Edge cases**

- Suggest separating every run from adjacent text by periods and discarding empty pieces.

**Evidence** [item_series.py L56–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L56-L71) `ItemSeries.check_number_parts`; [item_series.py L73–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L73-L78) `ItemSeries.split_joined_number_parts`

**Tests cited** `TestItem.test_faulty_serial_and_batch_series_are_rejected`

---
