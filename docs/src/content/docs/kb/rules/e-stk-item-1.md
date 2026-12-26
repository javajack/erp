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

**Evidence** [company_restriction.py L137–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L137-L152) `get_inherited_permission_query_conditions`; [company_restriction.py L164–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L164-L176) `get_linked_master_criterion`; [company_restriction.py L155–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L155-L161) `get_restricted_master_doctypes`; [company_restriction.py L110–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L110-L123) `get_restriction_criterion`; [hooks.py L368–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L368-L368) `<module>`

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

- When restriction is on and no rows exist, reject for missing companies unless `ignore_mandatory` is set.

**Edge cases**

- When restriction is on and no rows exist, reject for missing companies unless `ignore_mandatory` is set.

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

- Reject adding or removing any company outside the session user's allowed set and identify that company.

**Edge cases**

- Compare prior and current company sets, using empty sets for missing rows.

**Evidence** [company_restriction.py L224–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L224-L241) `validate_allowed_companies`; [hooks.py L444–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L444-L446) `<module>`

**Tests cited** `TestCompanyRestriction.test_restriction_fields_require_permlevel_access`

---

<a id="e-stk-item-010"></a>

### E-STK-ITEM-010 · Transaction scope

`validation` · trigger `validate` · applies to all transactions · confidence high

Skip metadata under creation, missing or empty company links and fields other than a Company link named company. Exempt Asset, Bank Transaction, Communication, Exchange Rate Revaluation, Landed Cost Voucher, POS Closing Entry, POS Invoice Merge Log, Payment Reconciliation, Process Payment Reconciliation, Repost Accounting Ledger, Repost Item Valuation, Repost Payment Ledger, Serial No, Serial and Batch Bundle and Unreconcile Payment. Otherwise collect distinct Item, Customer and Supplier references on the parent and every populated child table, including dynamic links only for their selected types. Check each set against the transaction company.

**Conditions**

- Skip metadata under creation, missing or empty company links and fields other than a Company link named company.
- Otherwise collect distinct Item, Customer and Supplier references on the parent and every populated child table, including dynamic links only for their selected types.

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

- For a transaction reject a nonempty difference and identify the incompatible master names, type and company.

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

- Reject child tables as dimension references.
- Reject Batch, Serial No, Warehouse and Item because they cannot serve as additional dimensions.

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

- Reject any other selection as an invalid parent reference, including every nonempty selection for a specific nonchild.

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

- Deny the lookup without Inventory Dimension read permission.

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

- Reject a change from the previous document to any metadata field except `fetch_from_parent`, `type_of_transaction`, condition and `validate_negative_stock`, identifying the locked field and dimension.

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

**Evidence** [inventory_dimension.py L87–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L87-L91) `InventoryDimension.before_save`; [inventory_dimension.py L159–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L159-L165) `InventoryDimension.reset_value`; [inventory_dimension.py L182–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L182-L187) `InventoryDimension.set_source_and_target_fieldname`; [inventory_dimension.py L93–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L93-L95) `InventoryDimension.set_type_of_transaction`; [__init__.py L863–865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L863-L865) `scrub`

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

- At trash time reject deletion if any uncancelled ledger row has the dimension set.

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

**Evidence** [inventory_dimension.py L131–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L131-L151) `InventoryDimension.delete_custom_fields`; [inventory_dimension.py L153–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L153-L157) `InventoryDimension.get_dimension_doctypes`; [inventory_dimension.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L571-L576) `delete_dimension_custom_field`; [inventory_dimension.py L579–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L579-L586) `remove_field_from_doctype_layouts`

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

**Evidence** [inventory_dimension.py L189–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L189-L190) `InventoryDimension.on_update`; [inventory_dimension.py L251–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L251-L296) `InventoryDimension.add_custom_fields`; [inventory_dimension.py L346–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L346-L347) `field_exists`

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

**Evidence** [inventory_dimension.py L484–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L484-L496) `get_inventory_dimensions`

---

<a id="e-stk-item-029"></a>

### E-STK-ITEM-029 · Dimension form controls

`integration` · trigger `client` · applies to Inventory Dimension · confidence high

Exclude framework core types, child tables, singletons, Batch, Serial No, Warehouse, Item, Inventory Dimension, Accounting Dimension and Accounting Dimension Filter as references. Use the inventory document query for scope. With ledger usage lock all except disabled, parent fetch, direction, condition and negative stock check. For saved dimensions confirm removal including custom fields and return to list after deletion.

**Conditions**

- Use the inventory document query for scope.
- With ledger usage lock all except disabled, parent fetch, direction, condition and negative stock check.
- For saved dimensions confirm removal including custom fields and return to list after deletion.

**Steps**

1. Exclude framework core types, child tables, singletons, Batch, Serial No, Warehouse, Item, Inventory Dimension, Accounting Dimension and Accounting Dimension Filter as references.
2. Use the inventory document query for scope.
3. With ledger usage lock all except disabled, parent fetch, direction, condition and negative stock check.
4. For saved dimensions confirm removal including custom fields and return to list after deletion.

**Edge cases**

- With ledger usage lock all except disabled, parent fetch, direction, condition and negative stock check.

**Evidence** [inventory_dimension.js L4–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.js#L4-L36) `<module>`; [inventory_dimension.js L38–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.js#L38-L69) `<module>`; [inventory_dimension.js L119–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.js#L119-L136) `<module>`

---

<a id="e-stk-item-030"></a>

### E-STK-ITEM-030 · Parent choices on the form

`defaulting` · trigger `client` · applies to Inventory Dimension · confidence high

On load and changes of scope, reference, child flag or document type, offer only the reference for global scope or request parent choices for a specific child. Without required inputs offer none. Discard stale replies when inputs change. Include a blank choice, hide empty lists and clear invalid selections.

**Conditions**

- On load and changes of scope, reference, child flag or document type, offer only the reference for global scope or request parent choices for a specific child.
- Without required inputs offer none.
- Discard stale replies when inputs change.

**Steps**

1. On load and changes of scope, reference, child flag or document type, offer only the reference for global scope or request parent choices for a specific child.
2. Without required inputs offer none.
3. Discard stale replies when inputs change.
4. Include a blank choice, hide empty lists and clear invalid selections.

**Edge cases**

- Without required inputs offer none.
- Include a blank choice, hide empty lists and clear invalid selections.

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

**Evidence** [item.py L165–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L165-L171) `Item.onload`; [item.py L709–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L709-L718) `Item.stock_ledger_created`; [item.py L720–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L720-L721) `Item.has_submitted_assets`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`

---

<a id="e-stk-item-032"></a>

### E-STK-ITEM-032 · Item identity

`naming` · trigger `autoname` · applies to Item · confidence high

With `item_naming_by` set to Naming Series, generate a series name and copy it to the code for nonvariants. For variants in that mode generate only missing codes from the template code and template name. In all modes trim the code and make it the document name. The generated suffix follows [E-STK-ITEM-456](/kb/rules/e-stk-item-4/#e-stk-item-456).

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

**Evidence** [item.py L173–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L173-L186) `Item.autoname`

**Tests cited** `TestItem.test_autoname_series`

---

<a id="e-stk-item-033"></a>

### E-STK-ITEM-033 · Validation order

`defaulting` · trigger `validate` · applies to Item · confidence high

Coerce opening stock to floating point and fill absent item name from code. Run unit, description, conversion, item type and series checks before new-item opening checks. Then process shelf life, BOM, customer codes, taxes, barcodes, replenishment and BOM text before variant, asset, retention, conversion, customer supply and company default checks. Finish with stock switches, transaction locks, bundle and valuation checks and tax rate bounds. On edits remember the stored item group.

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

- When Stock Settings `clean_description_html` converts to a nonzero integer and description differs from item name, replace it with framework-cleaned HTML.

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

- Reject a purchase item as incompatible with customer supply.
- Reject a nonzero valuation rate because the customer provides the part.

**Evidence** [item.py L315–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L315-L321) `Item.validate_customer_provided_part`

---

<a id="e-stk-item-036"></a>

### E-STK-ITEM-036 · Initial selling lists

`defaulting` · trigger `after_insert` · applies to Item · confidence high

For nonzero standard rate on a nontemplate, collect distinct companies from item, cached group and optional brand defaults, using one unspecified company when empty. For each take the first default price list in item, group, brand order. Accept a selling list, otherwise use Selling Settings `selling_price_list` then look up Standard Selling. Attempt insertion once per distinct result and announce the standard rate if any succeeds.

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

- Accept a selling list, otherwise use Selling Settings `selling_price_list` then look up Standard Selling.

**Edge cases**

- For nonzero standard rate on a nontemplate, collect distinct companies from item, cached group and optional brand defaults, using one unspecified company when empty.
- Accept a selling list, otherwise use Selling Settings `selling_price_list` then look up Standard Selling.

**Evidence** [item.py L188–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L188-L212) `Item.after_insert`; [item.py L323–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L323-L329) `Item.get_selling_price_list`

**Tests cited** `TestItem.test_standard_rate_price_goes_to_a_selling_list`

---

<a id="e-stk-item-037"></a>

### E-STK-ITEM-037 · Seed a selling price

`calculation` · trigger `after_insert` · applies to Item · confidence high

Resolve the selling list again and return false without one. Use its currency or the default currency and floating standard rate. When a default currency exists and differs, obtain the selling exchange rate from list to default currency and return false for zero or missing rate. Divide and round with framework floating conversion at Item Price `price_list_rate` precision for the list currency only on this branch. Insert Item Price with item name as code, stock unit, brand, list, currency and resulting rate and return true.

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

**Edge cases**

- When a default currency exists and differs, obtain the selling exchange rate from list to default currency and return false for zero or missing rate.

**Formula**

Foreign list rate = standard rate / selling exchange rate.

**Evidence** [item.py L331–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L331-L361) `Item.add_price`; [item.py L323–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L323-L329) `Item.get_selling_price_list`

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

- Reject serialized opening without a serial series and request one.
- Reject batch opening without automatic batch creation and request activation.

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

- Reject missing accounts and request a temporary opening account.

**Edge cases**

- Reject missing accounts and request a temporary opening account.
- Create a reconciliation for the full opening quantity and valuation rate using that expense account, comment on it and link it in an orange alert for zero rate or green otherwise.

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

- Reject a fixed asset classified as stock.
- Reject a fixed asset with no asset category and request the category.
- Reject fixed classification with any uncancelled stock ledger entry.
- Reject an existing nonfixed item with a submitted Asset and explain that fixed classification must remain enabled.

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

- If retaining samples reject when no Company has a retention warehouse configured.
- The retention check also rejects retention without batch tracking if invoked before clearing.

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

- When automatic batch creation, batch tracking and expiry are all enabled, reject a shelf life whose integer days are zero or negative and require a positive duration.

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

- Reject each tax row whose floating maximum net rate is below the floating minimum and identify the row and bounds.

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

- Reject duplicate string representations of units in the conversion table.
- For a populated unit matching the stock unit as text reject a floating factor other than one and identify its row.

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

- If any removed unit appears on any Item Price for this item reject removal and link one matching price, regardless of validity dates.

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

- Reject serial tracking on a nonstock item unless fixed asset classification applies.

**Edge cases**

- For nonstock items clear batch tracking and automatic creation individually when that flag or stock classification changed, preserving unchanged legacy flags.
- Clear a populated serial series when serialization equals zero.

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

**Evidence** [item.py L581–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L581-L602) `Item.validate_naming_series`; [naming.py L51–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L51-L56) `NamingSeries.__init__`; [naming.py L88–110](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L88-L110) `NamingSeries.get_prefix`; [naming.py L327–390](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L327-L390) `parse_naming_series`; [naming.py L393–395](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L393-L395) `has_custom_parser`; [naming.py L398–408](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L398-L408) `determine_consecutive_week_number`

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

- When a default BOM is supplied reject if its item matches neither this item nor its template, requesting an applicable active bill.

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

- Reject repeated pairs of populated tax template and tax category, including repeated blank categories, and identify the template and any category.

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

- Reject a barcode already stored under a different item and identify the first conflicting parent.

**Evidence** [item.py L635–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L635-L655) `Item.validate_barcode`

**Tests cited** `TestItem.test_add_item_barcode`

---

<a id="e-stk-item-056"></a>

### E-STK-ITEM-056 · Barcode format

`validation` · trigger `validate` · applies to Item · confidence high

For a remaining type remove hyphens and uppercase it. Map EAN lengths 8 and 13 to EAN8 and EAN13 and UPCA to UPC, leaving others unchanged. When the barcode library recognizes the mapped type reject failed code verification with barcode and original type. Skip verification for unrecognized types.

**Conditions**

- For a remaining type remove hyphens and uppercase it.
- When the barcode library recognizes the mapped type reject failed code verification with barcode and original type.
- Skip verification for unrecognized types.

**Steps**

1. For a remaining type remove hyphens and uppercase it.
2. Map EAN lengths 8 and 13 to EAN8 and EAN13 and UPCA to UPC, leaving others unchanged.
3. When the barcode library recognizes the mapped type reject failed code verification with barcode and original type.
4. Skip verification for unrecognized types.

**Refused when**

- When the barcode library recognizes the mapped type reject failed code verification with barcode and original type.

**Edge cases**

- Map EAN lengths 8 and 13 to EAN8 and EAN13 and UPCA to UPC, leaving others unchanged.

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

- Reject a repeated warehouse and material request type pair even across groups and identify the row.
- For a nonzero reorder level reject missing or zero reorder quantity.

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

- Otherwise reject a warehouse outside the request-cached child warehouse selection for that group and identify the row.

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

**Evidence** [item.py L782–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L782-L789) `Item.delete_old_bins`

**Tests cited** `TestItem.test_merge_keeps_the_target_bin_reservations`, `TestItem.test_merge_keeps_the_source_demand_in_other_warehouses`

---

<a id="e-stk-item-063"></a>

### E-STK-ITEM-063 · Reconciliation collisions

`validation` · trigger `after_rename` · applies to Item · confidence high

After merge group submitted Stock Reconciliation Item rows for the new code by item, warehouse and parent and reject any count above one, listing documents and advising separate reconciliation.

**Conditions**

- After merge group submitted Stock Reconciliation Item rows for the new code by item, warehouse and parent and reject any count above one, listing documents and advising separate reconciliation.

**Refused when**

- After merge group submitted Stock Reconciliation Item rows for the new code by item, warehouse and parent and reject any count above one, listing documents and advising separate reconciliation.

**Evidence** [item.py L791–818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L791-L818) `Item.validate_duplicate_item_in_stock_reconciliation`

---

<a id="e-stk-item-064"></a>

### E-STK-ITEM-064 · Merge compatibility

`validation` · trigger `before_rename` · applies to Item · confidence high

Reject a nonexistent target and identify it. Reject any merge involving a template. Reject unequal string values for stock unit, stock status, serial tracking or batch tracking and list the required properties. A variant alone does not block merging.

**Conditions**

- Reject a nonexistent target and identify it.
- Reject any merge involving a template.
- Reject unequal string values for stock unit, stock status, serial tracking or batch tracking and list the required properties.

**Steps**

1. Reject a nonexistent target and identify it.
2. Reject any merge involving a template.
3. Reject unequal string values for stock unit, stock status, serial tracking or batch tracking and list the required properties.
4. A variant alone does not block merging.

**Refused when**

- Reject a nonexistent target and identify it.
- Reject any merge involving a template.
- Reject unequal string values for stock unit, stock status, serial tracking or batch tracking and list the required properties.

**Evidence** [item.py L820–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L820-L839) `Item.validate_properties_before_merge`

**Tests cited** `TestItem.test_item_cannot_be_merged_into_a_template`, `TestItem.test_item_can_be_merged_into_a_variant`

---

<a id="e-stk-item-065"></a>

### E-STK-ITEM-065 · Bundle conflict

`validation` · trigger `before_rename` · applies to Item · confidence high

Reject merging when each code has an enabled Product Bundle as its product, directing deletion of the source bundle. Disabled bundles do not count.

**Conditions**

- Reject merging when each code has an enabled Product Bundle as its product, directing deletion of the source bundle.
- Disabled bundles do not count.

**Refused when**

- Reject merging when each code has an enabled Product Bundle as its product, directing deletion of the source bundle.

**Edge cases**

- Disabled bundles do not count.

**Evidence** [item.py L841–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L841-L853) `Item.validate_duplicate_product_bundles_before_merge`

**Tests cited** `TestItem.test_item_merging_with_product_bundle`

---

<a id="e-stk-item-066"></a>

### E-STK-ITEM-066 · Lead time conflict

`validation` · trigger `before_rename` · applies to Item · confidence high

Reject merging only when both items have Item Lead Time records and direct deletion of the source record first.

**Conditions**

- Reject merging only when both items have Item Lead Time records and direct deletion of the source record first.

**Refused when**

- Reject merging only when both items have Item Lead Time records and direct deletion of the source record first.

**Evidence** [item.py L855–868](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L855-L868) `Item.validate_duplicate_lead_times_before_merge`

**Tests cited** `TestItemLeadTime.test_merging_items_with_lead_times_is_refused_cleanly`

---

<a id="e-stk-item-067"></a>

### E-STK-ITEM-067 · Merged purchase rate

`state` · trigger `after_rename` · applies to Item · confidence high

After a merge, store the latest base net rate on the target, using zero if absent and preserving its modification timestamp.

**Conditions**

- After a merge, store the latest base net rate on the target, using zero if absent and preserving its modification timestamp.

**Edge cases**

- After a merge, store the latest base net rate on the target, using zero if absent and preserving its modification timestamp.

**Evidence** [item.py L870–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L870-L872) `Item.set_last_purchase_rate`

**Tests cited** `TestItem.test_item_merging`

---

<a id="e-stk-item-068"></a>

### E-STK-ITEM-068 · Rebuild merged stock

`state` · trigger `after_rename` · applies to Item · confidence medium

After merging items, temporarily enable Stock Settings `allow_negative_stock`. Capture distinct ledger warehouses without a cancellation filter and existing bin warehouses, then delete target bins. Repost each ledger warehouse and request bin-only repost for remaining bin warehouses. Across the union get or create each bin and refresh subcontract reservations, reserved stock and production reservations in order. Restore the old switch on completion.

**Conditions**

- After merging items, temporarily enable Stock Settings `allow_negative_stock`.
- Capture distinct ledger warehouses without a cancellation filter and existing bin warehouses, then delete target bins.
- Repost each ledger warehouse and request bin-only repost for remaining bin warehouses.

**Steps**

1. After merging items, temporarily enable Stock Settings `allow_negative_stock`.
2. Capture distinct ledger warehouses without a cancellation filter and existing bin warehouses, then delete target bins.
3. Repost each ledger warehouse and request bin-only repost for remaining bin warehouses.
4. Across the union get or create each bin and refresh subcontract reservations, reserved stock and production reservations in order.
5. Restore the old switch on completion.

**Settings**

- After merging items, temporarily enable Stock Settings `allow_negative_stock`.

**Edge cases**

- Capture distinct ledger warehouses without a cancellation filter and existing bin warehouses, then delete target bins.

**Porting notes**

- Restoration is outside a finally block. See [E-STK-ITEM-489](/kb/rules/e-stk-item-5/#e-stk-item-489) through [E-STK-ITEM-499](/kb/rules/e-stk-item-5/#e-stk-item-499) for reposting and reservation arithmetic.

**Open questions**

- How does the external repost recover from partial failures?

**Evidence** [item.py L874–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L874-L902) `Item.recalculate_bin_qty`; [item.py L1669–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1669-L1675) `rebuild_bin_reservations`

**Tests cited** `TestItem.test_merge_keeps_the_target_bin_reservations`, `TestItem.test_merge_keeps_the_source_demand_in_other_warehouses`, `TestItem.test_item_merging`

---

<a id="e-stk-item-069"></a>

### E-STK-ITEM-069 · Propagate descriptions

`state` · trigger `validate` · applies to Item · confidence high

On existing items with changed description directly replace description in BOM headers for this product and BOM Item and BOM Explosion Item rows for this code, only where document status is below two.

**Conditions**

- On existing items with changed description directly replace description in BOM headers for this product and BOM Item and BOM Explosion Item rows for this code, only where document status is below two.

**Evidence** [item.py L904–934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L904-L934) `Item.update_bom_item_desc`

---

<a id="e-stk-item-070"></a>

### E-STK-ITEM-070 · Group defaults

`defaulting` · trigger `validate` · applies to Item · confidence high

Skip populated defaults or missing group. Copy each cached group default's company, warehouse, price list, buying and selling cost centers, supplier, expense and income accounts. Only with no group rows append framework default company and warehouse if both exist and the warehouse belongs to that company.

**Conditions**

- Skip populated defaults or missing group.
- Only with no group rows append framework default company and warehouse if both exist and the warehouse belongs to that company.

**Steps**

1. Skip populated defaults or missing group.
2. Copy each cached group default's company, warehouse, price list, buying and selling cost centers, supplier, expense and income accounts.
3. Only with no group rows append framework default company and warehouse if both exist and the warehouse belongs to that company.

**Edge cases**

- Skip populated defaults or missing group.
- Only with no group rows append framework default company and warehouse if both exist and the warehouse belongs to that company.

**Evidence** [item.py L939–973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L939-L973) `Item.update_defaults_from_item_group`

**Tests cited** `TestItem.test_item_defaults`

---

<a id="e-stk-item-071"></a>

### E-STK-ITEM-071 · Propagate template fields

`automation` · trigger `on_update` · applies to Item · confidence high

Skip if `dont_update_variants` or Item Variant Settings `do_not_update_variants` is set. For templates fetch all variant codes and do nothing for none. For at most 30 run immediately without progress and notify, otherwise queue after commit with timeout 600 and immediate execution in tests. Load each variant, apply the template copying controller and save, normally publishing percentage after each save. Field selection and description handling follow [E-STK-ITEM-457](/kb/rules/e-stk-item-4/#e-stk-item-457) and [E-STK-ITEM-458](/kb/rules/e-stk-item-4/#e-stk-item-458).

**Conditions**

- Skip if `dont_update_variants` or Item Variant Settings `do_not_update_variants` is set.
- For templates fetch all variant codes and do nothing for none.
- For at most 30 run immediately without progress and notify, otherwise queue after commit with timeout 600 and immediate execution in tests.
- Load each variant, apply the template copying controller and save, normally publishing percentage after each save.
- Field selection and description handling follow [E-STK-ITEM-457](/kb/rules/e-stk-item-4/#e-stk-item-457) and [E-STK-ITEM-458](/kb/rules/e-stk-item-4/#e-stk-item-458).

**Steps**

1. Skip if `dont_update_variants` or Item Variant Settings `do_not_update_variants` is set.
2. For templates fetch all variant codes and do nothing for none.
3. For at most 30 run immediately without progress and notify, otherwise queue after commit with timeout 600 and immediate execution in tests.
4. Load each variant, apply the template copying controller and save, normally publishing percentage after each save.
5. Field selection and description handling follow [E-STK-ITEM-457](/kb/rules/e-stk-item-4/#e-stk-item-457) and [E-STK-ITEM-458](/kb/rules/e-stk-item-4/#e-stk-item-458).

**Settings**

- Skip if `dont_update_variants` or Item Variant Settings `do_not_update_variants` is set.

**Edge cases**

- For templates fetch all variant codes and do nothing for none.
- For at most 30 run immediately without progress and notify, otherwise queue after commit with timeout 600 and immediate execution in tests.

**Formula**

Progress = 100 × saved count / total.

**Evidence** [item.py L975–994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L975-L994) `Item.update_variants`; [item.py L1919–1926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1919-L1926) `update_variants`

**Tests cited** `TestItem.test_copy_fields_from_template_to_variants`, `TestItemVariantSettings.test_template_save_keeps_variant_uom_when_different_uom_allowed`, `TestItemVariantSettings.test_template_save_keeps_variant_default_uoms_when_different_uom_allowed`

---

<a id="e-stk-item-072"></a>

### E-STK-ITEM-072 · Variant membership

`validation` · trigger `validate` · applies to Item · confidence high

Reject a variant whose referenced item is not a template. For attribute-based templates skip unchanged attribute and value pairs found anywhere on the prior document. Reject each remaining attribute absent from the selected template.

**Conditions**

- Reject a variant whose referenced item is not a template.
- For attribute-based templates skip unchanged attribute and value pairs found anywhere on the prior document.
- Reject each remaining attribute absent from the selected template.

**Steps**

1. Reject a variant whose referenced item is not a template.
2. For attribute-based templates skip unchanged attribute and value pairs found anywhere on the prior document.
3. Reject each remaining attribute absent from the selected template.

**Refused when**

- Reject a variant whose referenced item is not a template.
- Reject each remaining attribute absent from the selected template.

**Edge cases**

- For attribute-based templates skip unchanged attribute and value pairs found anywhere on the prior document.
- Reject each remaining attribute absent from the selected template.

**Evidence** [item.py L996–1023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L996-L1023) `Item.validate_variant`

**Tests cited** `TestItem.test_item_attribute_change_after_variant`

---

<a id="e-stk-item-073"></a>

### E-STK-ITEM-073 · Variant choices

`validation` · trigger `validate` · applies to Item · confidence high

For new or changed attribute pairs on attribute-based templates fetch numeric and disabled flags from the template row. Reject a disabled attribute by name. For nonnumeric attributes reject a nonempty value absent from that attribute's value table.

**Conditions**

- For new or changed attribute pairs on attribute-based templates fetch numeric and disabled flags from the template row.
- Reject a disabled attribute by name.
- For nonnumeric attributes reject a nonempty value absent from that attribute's value table.

**Steps**

1. For new or changed attribute pairs on attribute-based templates fetch numeric and disabled flags from the template row.
2. Reject a disabled attribute by name.
3. For nonnumeric attributes reject a nonempty value absent from that attribute's value table.

**Refused when**

- Reject a disabled attribute by name.
- For nonnumeric attributes reject a nonempty value absent from that attribute's value table.

**Edge cases**

- For new or changed attribute pairs on attribute-based templates fetch numeric and disabled flags from the template row.
- Reject a disabled attribute by name.
- For nonnumeric attributes reject a nonempty value absent from that attribute's value table.

**Evidence** [item.py L1025–1046](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1025-L1046) `Item.validate_variant`; [item.py L1004–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1004-L1015) `Item.validate_variant`

**Tests cited** `TestItem.test_disabled_attribute_blocks_only_attribute_changes`

---

<a id="e-stk-item-074"></a>

### E-STK-ITEM-074 · Preserve template status

`validation` · trigger `validate` · applies to Item · confidence high

When editing and switching off template status reject if any Item references this template and explain that variants remain.

**Conditions**

- When editing and switching off template status reject if any Item references this template and explain that variants remain.

**Refused when**

- When editing and switching off template status reject if any Item references this template and explain that variants remain.

**Evidence** [item.py L1048–1054](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1048-L1054) `Item.validate_has_variants`

---

<a id="e-stk-item-075"></a>

### E-STK-ITEM-075 · Preserve used attributes

`validation` · trigger `validate` · applies to Item · confidence high

On existing templates compare old and current attribute sets. If any were removed find variant children using removed attributes. Reject any remaining use with affected variant links and sorted attribute names and advise retaining attributes or deleting variants. Additions alone pass.

**Conditions**

- If any were removed find variant children using removed attributes.
- Reject any remaining use with affected variant links and sorted attribute names and advise retaining attributes or deleting variants.

**Steps**

1. On existing templates compare old and current attribute sets.
2. If any were removed find variant children using removed attributes.
3. Reject any remaining use with affected variant links and sorted attribute names and advise retaining attributes or deleting variants.
4. Additions alone pass.

**Refused when**

- Reject any remaining use with affected variant links and sorted attribute names and advise retaining attributes or deleting variants.

**Evidence** [item.py L1056–1123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1056-L1123) `Item.validate_attributes_in_variants`; [item.py L1093–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1093-L1095) `Item.validate_attributes_in_variants.body`; [item.py L1097–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1097-L1101) `Item.validate_attributes_in_variants.table_row`

**Tests cited** `TestItem.test_item_attribute_change_after_variant`

---

<a id="e-stk-item-076"></a>

### E-STK-ITEM-076 · Transaction lock on variants

`validation` · trigger `validate` · applies to Item · confidence high

With a previous document and uncancelled item ledger history apply two checks. Reject changes to integer template flag or template reference and request a new item. For templates and variants reject any changed attribute table and advise transferring stock to a new item.

**Conditions**

- Reject changes to integer template flag or template reference and request a new item.
- For templates and variants reject any changed attribute table and advise transferring stock to a new item.
- With a previous document and uncancelled item ledger history apply two checks.

**Steps**

1. With a previous document and uncancelled item ledger history apply two checks.
2. Reject changes to integer template flag or template reference and request a new item.
3. For templates and variants reject any changed attribute table and advise transferring stock to a new item.

**Refused when**

- Reject changes to integer template flag or template reference and request a new item.
- For templates and variants reject any changed attribute table and advise transferring stock to a new item.

**Evidence** [item.py L1125–1144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1125-L1144) `Item.validate_stock_exists_for_template_item`; [item.py L709–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L709-L718) `Item.stock_ledger_created`

**Tests cited** `TestItem.test_stock_exists_against_template_item`

---

<a id="e-stk-item-077"></a>

### E-STK-ITEM-077 · Variant basis lock

`validation` · trigger `validate` · applies to Item · confidence high

Reject changing stored variant basis on an existing variant or an existing template with at least one variant. New items and unused templates bypass this lock.

**Conditions**

- Reject changing stored variant basis on an existing variant or an existing template with at least one variant.

**Refused when**

- Reject changing stored variant basis on an existing variant or an existing template with at least one variant.

**Evidence** [item.py L1146–1151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1146-L1151) `Item.validate_variant_based_on_change`

---

<a id="e-stk-item-078"></a>

### E-STK-ITEM-078 · Variant stock units

`validation` · trigger `validate` · applies to Item · confidence high

Check enabled units for stock and all conversions and check existing items against bins. Unless Item Variant Settings `allow_different_uom` is enabled, check each variant against the proposed template stock unit too. Under that same restriction reject variants whose stock unit differs from the template and show both units. Discard blank units, deduplicate and reject any disabled unit in the resulting set.

**Conditions**

- Check enabled units for stock and all conversions and check existing items against bins.
- Unless Item Variant Settings `allow_different_uom` is enabled, check each variant against the proposed template stock unit too.
- Under that same restriction reject variants whose stock unit differs from the template and show both units.
- Discard blank units, deduplicate and reject any disabled unit in the resulting set.

**Steps**

1. Check enabled units for stock and all conversions and check existing items against bins.
2. Unless Item Variant Settings `allow_different_uom` is enabled, check each variant against the proposed template stock unit too.
3. Under that same restriction reject variants whose stock unit differs from the template and show both units.
4. Discard blank units, deduplicate and reject any disabled unit in the resulting set.

**Settings**

- Unless Item Variant Settings `allow_different_uom` is enabled, check each variant against the proposed template stock unit too.

**Refused when**

- Under that same restriction reject variants whose stock unit differs from the template and show both units.
- Reject disabled units and list their names.

**Edge cases**

- Discard blank units, deduplicate and reject any disabled unit in the resulting set.

**Evidence** [item.py L1153–1172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1153-L1172) `Item.validate_uom`; [uom.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L10-L17) `validate_uoms_are_enabled`

**Tests cited** `TestItem.test_disabled_uom_cannot_be_used_by_item`, `TestItem.test_variant_uom_mismatch_throws_error`

---

<a id="e-stk-item-079"></a>

### E-STK-ITEM-079 · Fill conversion gaps

`validation` · trigger `validate` · applies to Item · confidence high

For each falsy conversion factor request a global conversion from row unit to stock unit and write it back. Reject any resulting floating factor at or below zero with row number. Preserve explicit positive factors.

**Conditions**

- For each falsy conversion factor request a global conversion from row unit to stock unit and write it back.
- Reject any resulting floating factor at or below zero with row number.

**Steps**

1. For each falsy conversion factor request a global conversion from row unit to stock unit and write it back.
2. Reject any resulting floating factor at or below zero with row number.
3. Preserve explicit positive factors.

**Refused when**

- Reject any resulting floating factor at or below zero with row number.

**Edge cases**

- For each falsy conversion factor request a global conversion from row unit to stock unit and write it back.
- Reject any resulting floating factor at or below zero with row number.

**Evidence** [item.py L1174–1180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1174-L1180) `Item.validate_uom_conversion_factor`

**Tests cited** `TestItem.test_invalid_uom_conversion_factor`, `TestItem.test_preserve_explicit_uom_conversion_factor`

---

<a id="e-stk-item-080"></a>

### E-STK-ITEM-080 · Default unit restriction

`validation` · trigger `validate` · applies to Item · confidence high

Only when Stock Settings `allow_uom_with_conversion_rate_defined_in_item` is active, check populated sales and purchase units against stock unit and positive own or compatible template conversions. Reject unavailable defaults and advise adding a conversion or disabling the restriction.

**Conditions**

- Only when Stock Settings `allow_uom_with_conversion_rate_defined_in_item` is active, check populated sales and purchase units against stock unit and positive own or compatible template conversions.
- Reject unavailable defaults and advise adding a conversion or disabling the restriction.

**Settings**

- Only when Stock Settings `allow_uom_with_conversion_rate_defined_in_item` is active, check populated sales and purchase units against stock unit and positive own or compatible template conversions.

**Refused when**

- Reject unavailable defaults and advise adding a conversion or disabling the restriction.

**Edge cases**

- Reject unavailable defaults and advise adding a conversion or disabling the restriction.

**Evidence** [item.py L1182–1198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1182-L1198) `Item.validate_default_uoms`; [item.py L1842–1855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1842-L1855) `get_allowed_uoms`

**Tests cited** `TestItem.test_default_uoms_need_conversion_when_uoms_are_restricted`, `TestItem.test_variant_default_uom_can_use_template_conversion`

---

<a id="e-stk-item-081"></a>

### E-STK-ITEM-081 · Attribute requirement

`validation` · trigger `validate` · applies to Item · confidence high

For templates and variants default missing basis to Item Attribute. On this basis reject an empty attribute table. Reject a repeated attribute name even with distinct values.

**Conditions**

- For templates and variants default missing basis to Item Attribute.
- On this basis reject an empty attribute table.
- Reject a repeated attribute name even with distinct values.

**Steps**

1. For templates and variants default missing basis to Item Attribute.
2. On this basis reject an empty attribute table.
3. Reject a repeated attribute name even with distinct values.

**Refused when**

- On this basis reject an empty attribute table.
- Reject a repeated attribute name even with distinct values.

**Edge cases**

- For templates and variants default missing basis to Item Attribute.
- On this basis reject an empty attribute table.

**Evidence** [item.py L1200–1217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1200-L1217) `Item.validate_attributes`

---

<a id="e-stk-item-082"></a>

### E-STK-ITEM-082 · Variant combinations

`validation` · trigger `validate` · applies to Item · confidence high

For new attribute variants or those with changed ordered attribute and string value pairs, including missing prior documents, remove whitespace-only values and renumber remaining rows starting at one. Map attributes to values. Reject another variant for the template and same combination, identifying it. Invoke external variant value checks then stamp the template on each remaining row. Use [E-STK-ITEM-459](/kb/rules/e-stk-item-4/#e-stk-item-459) through [E-STK-ITEM-461](/kb/rules/e-stk-item-4/#e-stk-item-461) for combination and value checks.

**Conditions**

- For new attribute variants or those with changed ordered attribute and string value pairs, including missing prior documents, remove whitespace-only values and renumber remaining rows starting at one.
- Reject another variant for the template and same combination, identifying it.
- Use [E-STK-ITEM-459](/kb/rules/e-stk-item-4/#e-stk-item-459) through [E-STK-ITEM-461](/kb/rules/e-stk-item-4/#e-stk-item-461) for combination and value checks.

**Steps**

1. For new attribute variants or those with changed ordered attribute and string value pairs, including missing prior documents, remove whitespace-only values and renumber remaining rows starting at one.
2. Map attributes to values.
3. Reject another variant for the template and same combination, identifying it.
4. Invoke external variant value checks then stamp the template on each remaining row.
5. Use [E-STK-ITEM-459](/kb/rules/e-stk-item-4/#e-stk-item-459) through [E-STK-ITEM-461](/kb/rules/e-stk-item-4/#e-stk-item-461) for combination and value checks.

**Refused when**

- Reject another variant for the template and same combination, identifying it.

**Edge cases**

- For new attribute variants or those with changed ordered attribute and string value pairs, including missing prior documents, remove whitespace-only values and renumber remaining rows starting at one.

**Evidence** [item.py L1219–1243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1219-L1243) `Item.validate_variant_attributes`; [item.py L1245–1253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1245-L1253) `Item.has_attribute_changes`; [item.py L1250–1251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1250-L1251) `Item.has_attribute_changes.get_values`

**Tests cited** `TestItem.test_edited_variant_is_checked_for_duplicates_and_range`

---

<a id="e-stk-item-083"></a>

### E-STK-ITEM-083 · Standard cost boundary

`validation` · trigger `validate` · applies to Item · confidence high

Reject a changed valuation method on an existing item with uncancelled ledger usage when either old or new method is Standard Cost. Other changes bypass this specific check.

**Conditions**

- Reject a changed valuation method on an existing item with uncancelled ledger usage when either old or new method is Standard Cost.

**Refused when**

- Reject a changed valuation method on an existing item with uncancelled ledger usage when either old or new method is Standard Cost.

**Evidence** [item.py L1255–1267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1255-L1267) `Item.validate_standard_cost_change`; [item.py L1269–1277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1269-L1277) `Item.is_standard_cost_valuation_change`; [item.py L709–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L709-L718) `Item.stock_ledger_created`

**Tests cited** `TestItemStandardCost.test_valuation_method_change_blocked_with_stock`

---

<a id="e-stk-item-084"></a>

### E-STK-ITEM-084 · Submitted document lock

`validation` · trigger `validate` · applies to Item · confidence high

On edits with stored values compare serial, stock, customer-provided and batch flags and valuation method as strings. When filling a previously empty valuation method compare against Stock Settings `valuation_method` or FIFO. Remove changes to Moving Average from this check. For any remaining changes reject if a linked transaction is found, naming changed fields and providing a sample link when available. When disabling stock also check open quantities.

**Conditions**

- When filling a previously empty valuation method compare against Stock Settings `valuation_method` or FIFO.
- For any remaining changes reject if a linked transaction is found, naming changed fields and providing a sample link when available.
- When disabling stock also check open quantities.
- On edits with stored values compare serial, stock, customer-provided and batch flags and valuation method as strings.

**Steps**

1. On edits with stored values compare serial, stock, customer-provided and batch flags and valuation method as strings.
2. When filling a previously empty valuation method compare against Stock Settings `valuation_method` or FIFO.
3. Remove changes to Moving Average from this check.
4. For any remaining changes reject if a linked transaction is found, naming changed fields and providing a sample link when available.
5. When disabling stock also check open quantities.

**Settings**

- When filling a previously empty valuation method compare against Stock Settings `valuation_method` or FIFO.

**Refused when**

- For any remaining changes reject if a linked transaction is found, naming changed fields and providing a sample link when available.

**Edge cases**

- When filling a previously empty valuation method compare against Stock Settings `valuation_method` or FIFO.

**Evidence** [item.py L1279–1326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1279-L1326) `Item.cant_change`

**Tests cited** `TestItem.test_customer_provided_flag_is_locked_after_stock_transactions`, `TestItem.test_maintain_stock_cannot_be_turned_on_after_an_invoice`, `TestItem.test_maintain_stock_can_be_turned_off_after_a_sales_invoice_without_stock_update`, `TestItem.test_maintain_stock_cannot_be_turned_off_after_a_sales_invoice_with_stock_update`, `TestItem.test_maintain_stock_cannot_be_turned_off_after_a_purchase_invoice`, `TestItem.test_maintain_stock_can_be_turned_off_after_a_closed_sales_order`

---

<a id="e-stk-item-085"></a>

### E-STK-ITEM-085 · Blocking transaction search

`validation` · trigger `validate` · applies to Item · confidence high

First return an uncancelled item ledger voucher. Otherwise seek the first submitted matching row in Delivery Note, POS Invoice, Purchase Receipt, Stock Entry and Stock Reconciliation order. Add Purchase Invoice for stock flag changes. When enabling stock also check Sales Order, Purchase Order, Material Request, Work Order, then any Product Bundle by `new_item_code` and submitted BOM by product. Return parent type and name for rows or document type and product code or bill name for the latter matches.

**Conditions**

- Add Purchase Invoice for stock flag changes.
- When enabling stock also check Sales Order, Purchase Order, Material Request, Work Order, then any Product Bundle by `new_item_code` and submitted BOM by product.
- Return parent type and name for rows or document type and product code or bill name for the latter matches.
- Otherwise seek the first submitted matching row in Delivery Note, POS Invoice, Purchase Receipt, Stock Entry and Stock Reconciliation order.

**Steps**

1. First return an uncancelled item ledger voucher.
2. Otherwise seek the first submitted matching row in Delivery Note, POS Invoice, Purchase Receipt, Stock Entry and Stock Reconciliation order.
3. Add Purchase Invoice for stock flag changes.
4. When enabling stock also check Sales Order, Purchase Order, Material Request, Work Order, then any Product Bundle by `new_item_code` and submitted BOM by product.
5. Return parent type and name for rows or document type and product code or bill name for the latter matches.

**Edge cases**

- Otherwise seek the first submitted matching row in Delivery Note, POS Invoice, Purchase Receipt, Stock Entry and Stock Reconciliation order.

**Evidence** [item.py L1431–1483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1431-L1483) `Item._get_linked_submitted_documents`

**Tests cited** `TestItem.test_maintain_stock_cannot_be_turned_on_after_an_invoice`, `TestItem.test_maintain_stock_can_be_turned_off_after_a_sales_invoice_without_stock_update`, `TestItem.test_maintain_stock_cannot_be_turned_off_after_a_purchase_invoice`, `TestItem.test_maintain_stock_cannot_be_turned_on_after_a_sales_order`

---

<a id="e-stk-item-086"></a>

### E-STK-ITEM-086 · Outstanding quantities

`validation` · trigger `validate` · applies to Item · confidence high

When disabling stock reject the first bin with any nonzero reserved, ordered, indented, planned, production, subcontract or production plan reservation quantity or reserved stock, including negatives. Report warehouse and nonzero quantities and direct closing, completion or cancellation.

**Conditions**

- When disabling stock reject the first bin with any nonzero reserved, ordered, indented, planned, production, subcontract or production plan reservation quantity or reserved stock, including negatives.
- Report warehouse and nonzero quantities and direct closing, completion or cancellation.

**Refused when**

- When disabling stock reject the first bin with any nonzero reserved, ordered, indented, planned, production, subcontract or production plan reservation quantity or reserved stock, including negatives.

**Edge cases**

- Report warehouse and nonzero quantities and direct closing, completion or cancellation.

**Evidence** [item.py L1325–1326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1325-L1326) `Item.cant_change`; [item.py L1328–1367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1328-L1367) `Item.validate_no_open_quantity_in_bin`

**Tests cited** `TestItem.test_maintain_stock_cannot_be_turned_off_while_a_sales_order_reserves_it`

---

<a id="e-stk-item-087"></a>

### E-STK-ITEM-087 · Serial valuation activation

`validation` · trigger `validate` · applies to Item · confidence high

On existing items with prior state reject switching on per-serial valuation when any Serial No exists for the item because historic costs are unavailable. Unchanged settings bypass this check.

**Conditions**

- On existing items with prior state reject switching on per-serial valuation when any Serial No exists for the item because historic costs are unavailable.

**Refused when**

- On existing items with prior state reject switching on per-serial valuation when any Serial No exists for the item because historic costs are unavailable.

**Edge cases**

- On existing items with prior state reject switching on per-serial valuation when any Serial No exists for the item because historic costs are unavailable.
- Unchanged settings bypass this check.

**Evidence** [item.py L1369–1382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1369-L1382) `Item.validate_serial_no_wise_valuation`

---

<a id="e-stk-item-088"></a>

### E-STK-ITEM-088 · Serial valuation exit

`state` · trigger `validate` · applies to Item · confidence high

For serialized items with per-serial valuation off and uncancelled ledger usage, skip if it was already off in the previous document. When editing with prior state reject simultaneous method changes to FIFO, LIFO or Standard Cost and require Moving Average. Otherwise force Moving Average.

**Conditions**

- For serialized items with per-serial valuation off and uncancelled ledger usage, skip if it was already off in the previous document.
- When editing with prior state reject simultaneous method changes to FIFO, LIFO or Standard Cost and require Moving Average.
- Otherwise force Moving Average.

**Steps**

1. For serialized items with per-serial valuation off and uncancelled ledger usage, skip if it was already off in the previous document.
2. When editing with prior state reject simultaneous method changes to FIFO, LIFO or Standard Cost and require Moving Average.
3. Otherwise force Moving Average.

**Refused when**

- When editing with prior state reject simultaneous method changes to FIFO, LIFO or Standard Cost and require Moving Average.

**Edge cases**

- Otherwise force Moving Average.

**Evidence** [item.py L1384–1410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1384-L1410) `Item.set_valuation_method_for_serial_no_wise_valuation`

---

<a id="e-stk-item-089"></a>

### E-STK-ITEM-089 · Outstanding bundles

`validation` · trigger `validate` · applies to Item · confidence high

When an existing previously serialized item loses serialization, reject if any of its Serial and Batch Bundles have status below two and request deletion or cancellation. Cancelled bundles alone pass.

**Conditions**

- When an existing previously serialized item loses serialization, reject if any of its Serial and Batch Bundles have status below two and request deletion or cancellation.

**Refused when**

- When an existing previously serialized item loses serialization, reject if any of its Serial and Batch Bundles have status below two and request deletion or cancellation.

**Edge cases**

- When an existing previously serialized item loses serialization, reject if any of its Serial and Batch Bundles have status below two and request deletion or cancellation.
- Cancelled bundles alone pass.

**Evidence** [item.py L1412–1429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1412-L1429) `Item.validate_serialized_change_with_bundle`

**Tests cited** `TestItem.test_cannot_unset_serialized_while_bundle_exists`

---

<a id="e-stk-item-090"></a>

### E-STK-ITEM-090 · Reorder warning

`validation` · trigger `validate` · applies to Item · confidence high

If reorder rows exist while Stock Settings `auto_indent` is off warn about inactive automatic replenishment without rejecting the rows.

**Conditions**

- If reorder rows exist while Stock Settings `auto_indent` is off warn about inactive automatic replenishment without rejecting the rows.

**Settings**

- If reorder rows exist while Stock Settings `auto_indent` is off warn about inactive automatic replenishment without rejecting the rows.

**Evidence** [item.py L1485–1493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1485-L1493) `Item.validate_auto_reorder_enabled_in_stock_settings`

---

<a id="e-stk-item-091"></a>

### E-STK-ITEM-091 · Tracking activation

`validation` · trigger `validate` · applies to Item · confidence high

Skip when Stock Settings `enable_serial_and_batch_no_for_item` is active. Otherwise reject each newly enabled serial or batch flag including on new items and identify the disabled setting. Preserve previously enabled flags.

**Conditions**

- Skip when Stock Settings `enable_serial_and_batch_no_for_item` is active.
- Otherwise reject each newly enabled serial or batch flag including on new items and identify the disabled setting.
- Preserve previously enabled flags.

**Steps**

1. Skip when Stock Settings `enable_serial_and_batch_no_for_item` is active.
2. Otherwise reject each newly enabled serial or batch flag including on new items and identify the disabled setting.
3. Preserve previously enabled flags.

**Settings**

- Skip when Stock Settings `enable_serial_and_batch_no_for_item` is active.

**Refused when**

- Otherwise reject each newly enabled serial or batch flag including on new items and identify the disabled setting.

**Edge cases**

- Otherwise reject each newly enabled serial or batch flag including on new items and identify the disabled setting.

**Evidence** [item.py L1495–1509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1495-L1509) `Item.validate_serial_and_batch_no_enabled_in_stock_settings`

**Tests cited** `TestItem.test_serial_and_batch_flags_blocked_when_not_activated`

---

<a id="e-stk-item-092"></a>

### E-STK-ITEM-092 · Explicit price insertion

`state` · trigger `called-by:make_item_price` · applies to Item · confidence high

Insert an Item Price with the supplied item code, list name and list rate, leaving other fields to document defaults.

**Conditions**

- Insert an Item Price with the supplied item code, list name and list rate, leaving other fields to document defaults.

**Evidence** [item.py L1532–1540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1532-L1540) `make_item_price`

---

<a id="e-stk-item-093"></a>

### E-STK-ITEM-093 · Movement heatmap

`report` · trigger `called-by:get_timeline_data` · applies to Item · confidence high

Count uncancelled ledger rows for the named item grouped by posting date strictly later than database today minus one year. Return counts keyed by Unix posting date timestamps with no upper bound.

**Conditions**

- Count uncancelled ledger rows for the named item grouped by posting date strictly later than database today minus one year.
- Return counts keyed by Unix posting date timestamps with no upper bound.

**Edge cases**

- Return counts keyed by Unix posting date timestamps with no upper bound.

**Evidence** [item.py L1543–1556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1543-L1556) `get_timeline_data`

**Tests cited** `TestItem.test_heatmap_data`

---

<a id="e-stk-item-094"></a>

### E-STK-ITEM-094 · Service life

`validation` · trigger `called-by:validate_end_of_life` · applies to Item · confidence high

Reload both fields if end date is falsy or disabled status unspecified. Reject a populated nonzero date on or before today's date and report expiry. Then reject a disabled item by name.

**Conditions**

- Reload both fields if end date is falsy or disabled status unspecified.
- Reject a populated nonzero date on or before today's date and report expiry.
- Then reject a disabled item by name.

**Steps**

1. Reload both fields if end date is falsy or disabled status unspecified.
2. Reject a populated nonzero date on or before today's date and report expiry.
3. Then reject a disabled item by name.

**Refused when**

- Reject a populated nonzero date on or before today's date and report expiry.
- Then reject a disabled item by name.

**Edge cases**

- Reload both fields if end date is falsy or disabled status unspecified.
- Then reject a disabled item by name.

**Evidence** [item.py L1559–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1559-L1569) `validate_end_of_life`

---

<a id="e-stk-item-095"></a>

### E-STK-ITEM-095 · Stock requirement

`validation` · trigger `called-by:validate_is_stock_item` · applies to Item · confidence high

Reload the stock flag for any falsy supplied value. Reject the item as nonstock unless the resulting flag equals one.

**Conditions**

- Reload the stock flag for any falsy supplied value.
- Reject the item as nonstock unless the resulting flag equals one.

**Refused when**

- Reject the item as nonstock unless the resulting flag equals one.

**Edge cases**

- Reload the stock flag for any falsy supplied value.

**Evidence** [item.py L1572–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1572-L1577) `validate_is_stock_item`

**Tests cited** `TestItem.test_validate_stock_item`

---

<a id="e-stk-item-096"></a>

### E-STK-ITEM-096 · Cancellation check

`validation` · trigger `called-by:validate_cancelled_item` · applies to Item · confidence high

Load document status only when unspecified. Reject status two as cancelled, identifying the item.

**Conditions**

- Load document status only when unspecified.
- Reject status two as cancelled, identifying the item.

**Refused when**

- Reject status two as cancelled, identifying the item.

**Edge cases**

- Reject status two as cancelled, identifying the item.

**Evidence** [item.py L1580–1585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1580-L1585) `validate_cancelled_item`

---

<a id="e-stk-item-097"></a>

### E-STK-ITEM-097 · Purchase history candidates

`integration` · trigger `called-by:get_purchase_voucher_details` · applies to Item · confidence high

Join headers to lines by parent for the requested item, submitted headers, nonfree rows and external suppliers. Exclude any specified document name. For receipts and invoices exclude returns and order descending by posting date, time and name, otherwise by transaction date then name descending. Return at most one row including conversion rate, factor, base list, actual and net rates and percentage discount.

**Conditions**

- Join headers to lines by parent for the requested item, submitted headers, nonfree rows and external suppliers.
- For receipts and invoices exclude returns and order descending by posting date, time and name, otherwise by transaction date then name descending.

**Steps**

1. Join headers to lines by parent for the requested item, submitted headers, nonfree rows and external suppliers.
2. Exclude any specified document name.
3. For receipts and invoices exclude returns and order descending by posting date, time and name, otherwise by transaction date then name descending.
4. Return at most one row including conversion rate, factor, base list, actual and net rates and percentage discount.

**Edge cases**

- For receipts and invoices exclude returns and order descending by posting date, time and name, otherwise by transaction date then name descending.

**Evidence** [item.py L1629–1666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1629-L1666) `get_purchase_voucher_details`

---

<a id="e-stk-item-098"></a>

### E-STK-ITEM-098 · Latest purchase normalization

`calculation` · trigger `called-by:get_last_purchase_details` · applies to Item · confidence high

Cache for this request the newest purchase by date across Purchase Order, Purchase Receipt and Purchase Invoice, resolving ties in that order. Return an empty mapping without candidates. Multiply each floating base list, actual and net rate by the requested factor divided by the historic factor, keeping discount percentage and date. Divide scaled list and actual rates and their nonnegative difference by caller currency rate to give list, actual and discount amounts. Falsy numeric caller factor and rate each default to one with no explicit rounding or historic zero divisor guard.

**Conditions**

- Return an empty mapping without candidates.
- Falsy numeric caller factor and rate each default to one with no explicit rounding or historic zero divisor guard.

**Steps**

1. Cache for this request the newest purchase by date across Purchase Order, Purchase Receipt and Purchase Invoice, resolving ties in that order.
2. Return an empty mapping without candidates.
3. Multiply each floating base list, actual and net rate by the requested factor divided by the historic factor, keeping discount percentage and date.
4. Divide scaled list and actual rates and their nonnegative difference by caller currency rate to give list, actual and discount amounts.
5. Falsy numeric caller factor and rate each default to one with no explicit rounding or historic zero divisor guard.

**Edge cases**

- Return an empty mapping without candidates.
- Falsy numeric caller factor and rate each default to one with no explicit rounding or historic zero divisor guard.

**Formula**

Scaled rate = historical base rate × requested factor / historic factor. Discount = max(scaled list minus scaled actual, zero) / conversion rate.

**Evidence** [item.py L1589–1626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1589-L1626) `get_last_purchase_details`

---

<a id="e-stk-item-099"></a>

### E-STK-ITEM-099 · Stock unit migration

`validation` · trigger `called-by:check_stock_uom_with_bin` · applies to Item · confidence high

Skip if stored stock unit already matches. Reject a different nonempty unit found on one uncancelled ledger entry and advise creating another item. Reject if one mismatched bin has positive reserved, ordered, indented, planned, production, subcontract or production plan reservation quantity or reserved stock and advise cancellation or replacement. Otherwise directly update every item bin to the proposed unit.

**Conditions**

- Skip if stored stock unit already matches.
- Reject a different nonempty unit found on one uncancelled ledger entry and advise creating another item.
- Reject if one mismatched bin has positive reserved, ordered, indented, planned, production, subcontract or production plan reservation quantity or reserved stock and advise cancellation or replacement.
- Otherwise directly update every item bin to the proposed unit.

**Steps**

1. Skip if stored stock unit already matches.
2. Reject a different nonempty unit found on one uncancelled ledger entry and advise creating another item.
3. Reject if one mismatched bin has positive reserved, ordered, indented, planned, production, subcontract or production plan reservation quantity or reserved stock and advise cancellation or replacement.
4. Otherwise directly update every item bin to the proposed unit.

**Refused when**

- Reject a different nonempty unit found on one uncancelled ledger entry and advise creating another item.
- Reject if one mismatched bin has positive reserved, ordered, indented, planned, production, subcontract or production plan reservation quantity or reserved stock and advise cancellation or replacement.

**Edge cases**

- Reject if one mismatched bin has positive reserved, ordered, indented, planned, production, subcontract or production plan reservation quantity or reserved stock and advise cancellation or replacement.
- Otherwise directly update every item bin to the proposed unit.

**Evidence** [item.py L1678–1717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1678-L1717) `check_stock_uom_with_bin`

**Tests cited** `TestItem.test_stock_uom_cannot_change_while_a_work_order_reserves_it`, `TestItem.test_check_stock_uom_with_bin`, `TestItem.test_check_stock_uom_with_bin_no_sle`, `TestItem.test_stock_uom_can_change_after_stock_is_cancelled`

---

<a id="e-stk-item-100"></a>

### E-STK-ITEM-100 · Company overlay

`defaulting` · trigger `called-by:get_item_defaults` · applies to Item · confidence high

Start with the complete cached item dictionary and overlay every matching company default row without private properties or row name. Later rows override earlier values.

**Conditions**

- Start with the complete cached item dictionary and overlay every matching company default row without private properties or row name.

**Evidence** [item.py L1720–1730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1720-L1730) `get_item_defaults`

**Tests cited** `TestItem.test_item_defaults`

---

<a id="e-stk-item-101"></a>

### E-STK-ITEM-101 · Fill company default

`state` · trigger `called-by:set_item_default` · applies to Item · confidence high

At the first matching company update only a falsy field directly and clear item cache after writing. Without a matching row append and insert a company row with that value directly and clear cache.

**Conditions**

- At the first matching company update only a falsy field directly and clear item cache after writing.
- Without a matching row append and insert a company row with that value directly and clear cache.

**Edge cases**

- At the first matching company update only a falsy field directly and clear item cache after writing.

**Evidence** [item.py L1733–1746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1733-L1746) `set_item_default`

**Tests cited** `TestItem.test_set_item_default_refreshes_cached_item`

---

<a id="e-stk-item-102"></a>

### E-STK-ITEM-102 · Full item endpoint

`permission` · trigger `api:erpnext.stock.doctype.item.item.get_item_details` · applies to Item · confidence high

The public lookup always enforces document permission while the internal helper skips it by default. Deny unauthorized item access when enforcement applies. For a supplied company begin with company defaults then overlay the complete cached document, giving item fields precedence.

**Conditions**

- The public lookup always enforces document permission while the internal helper skips it by default.
- Deny unauthorized item access when enforcement applies.
- For a supplied company begin with company defaults then overlay the complete cached document, giving item fields precedence.

**Steps**

1. The public lookup always enforces document permission while the internal helper skips it by default.
2. Deny unauthorized item access when enforcement applies.
3. For a supplied company begin with company defaults then overlay the complete cached document, giving item fields precedence.

**Refused when**

- Deny unauthorized item access when enforcement applies.

**Evidence** [item.py L1750–1753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1750-L1753) `get_item_details`; [item.py L1756–1768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1756-L1768) `_get_item_details`

---

<a id="e-stk-item-103"></a>

### E-STK-ITEM-103 · Direct conversion

`calculation` · trigger `api:erpnext.stock.doctype.item.item.get_uom_conv_factor` · applies to Item · confidence high

Return one for equal units. Prefer a positive exact global conversion without rounding, then invert a positive reverse conversion and round via framework float at UOM Conversion Factor value precision.

**Conditions**

- Return one for equal units.
- Prefer a positive exact global conversion without rounding, then invert a positive reverse conversion and round via framework float at UOM Conversion Factor value precision.

**Formula**

Reverse result = 1 / reverse value.

**Evidence** [item.py L1772–1797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1772-L1797) `get_uom_conv_factor`

**Tests cited** `TestItem.test_uom_conversion_factor`, `TestItem.test_uom_conv_base_case`

---

<a id="e-stk-item-104"></a>

### E-STK-ITEM-104 · Conversion through a common unit

`calculation` · trigger `api:erpnext.stock.doctype.item.item.get_uom_conv_factor` · applies to Item · confidence high

After direct and reverse misses, try positive conversions in the same category sharing a source, then those sharing a target. In each case take the first pair ordered by first and second record names. Divide common-to-stock by common-to-requested or requested-to-common by stock-to-common respectively and round at conversion value precision. Return no factor on failure.

**Conditions**

- After direct and reverse misses, try positive conversions in the same category sharing a source, then those sharing a target.

**Steps**

1. After direct and reverse misses, try positive conversions in the same category sharing a source, then those sharing a target.
2. In each case take the first pair ordered by first and second record names.
3. Divide common-to-stock by common-to-requested or requested-to-common by stock-to-common respectively and round at conversion value precision.
4. Return no factor on failure.

**Edge cases**

- Return no factor on failure.

**Formula**

Factor = first value / second value.

**Evidence** [item.py L1799–1839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1799-L1839) `get_uom_conv_factor`

**Tests cited** `TestItem.test_uom_conv_intermediate`, `TestItem.test_uom_conv_intermediate_with_shared_target`, `TestItem.test_uom_conv_intermediate_with_shared_target_is_deterministic`, `TestItem.test_uom_conv_intermediate_with_shared_target_ignores_zero_divisor`, `TestUOMCategory.test_conversion_does_not_bridge_categories`

---

<a id="e-stk-item-105"></a>

### E-STK-ITEM-105 · Allowed unit map

`defaulting` · trigger `called-by:get_allowed_uoms` · applies to Item · confidence high

Join conversion details whose parent type is Item to item records for all requested items and nonnull templates, ordered by child index. Start each map with stock unit at one. Overlay positive template factors only for equal stock units then positive item factors, taking unsaved rows for documents. Later duplicates win.

**Conditions**

- Join conversion details whose parent type is Item to item records for all requested items and nonnull templates, ordered by child index.
- Overlay positive template factors only for equal stock units then positive item factors, taking unsaved rows for documents.
- Start each map with stock unit at one.

**Steps**

1. Join conversion details whose parent type is Item to item records for all requested items and nonnull templates, ordered by child index.
2. Start each map with stock unit at one.
3. Overlay positive template factors only for equal stock units then positive item factors, taking unsaved rows for documents.
4. Later duplicates win.

**Evidence** [item.py L1842–1855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1842-L1855) `get_allowed_uoms`; [item.py L1858–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1858-L1875) `get_uom_conversions`

**Tests cited** `TestItem.test_variant_default_uom_can_use_template_conversion`

---

<a id="e-stk-item-106"></a>

### E-STK-ITEM-106 · Transaction units

`validation` · trigger `called-by:validate_item_uoms` · applies to Item · confidence high

When Stock Settings `allow_uom_with_conversion_rate_defined_in_item` is enabled, retain only rows with item and unit and load distinct items with template and stock unit. Reject a unit absent from the item's allowed map including missing items, reporting row, item, unit and conversion remedy.

**Conditions**

- When Stock Settings `allow_uom_with_conversion_rate_defined_in_item` is enabled, retain only rows with item and unit and load distinct items with template and stock unit.
- Reject a unit absent from the item's allowed map including missing items, reporting row, item, unit and conversion remedy.

**Settings**

- When Stock Settings `allow_uom_with_conversion_rate_defined_in_item` is enabled, retain only rows with item and unit and load distinct items with template and stock unit.

**Refused when**

- Reject a unit absent from the item's allowed map including missing items, reporting row, item, unit and conversion remedy.

**Edge cases**

- Reject a unit absent from the item's allowed map including missing items, reporting row, item, unit and conversion remedy.

**Evidence** [item.py L1878–1903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1878-L1903) `validate_item_uoms`

---

<a id="e-stk-item-107"></a>

### E-STK-ITEM-107 · Attribute suggestions

`permission` · trigger `api:erpnext.stock.doctype.item.item.get_item_attribute` · applies to Item · confidence high

Deny the lookup without Item permission. Return attribute values for the supplied parent containing the input text, defaulting to an empty substring.

**Conditions**

- Deny the lookup without Item permission.
- Return attribute values for the supplied parent containing the input text, defaulting to an empty substring.

**Refused when**

- Deny the lookup without Item permission.

**Edge cases**

- Return attribute values for the supplied parent containing the input text, defaulting to an empty substring.

**Evidence** [item.py L1907–1916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1907-L1916) `get_item_attribute`

**Tests cited** `TestItem.test_attribute_completions`

---

<a id="e-stk-item-108"></a>

### E-STK-ITEM-108 · Company-specific links

`validation` · trigger `validate` · applies to Item · confidence high

Reject repeated companies in Item Default rows. For each populated metadata link to Warehouse, Cost Center or Account read its cached company. Reject a populated different company with row and field details. Then check inventory account and expense currency pairs.

**Conditions**

- Reject repeated companies in Item Default rows.
- For each populated metadata link to Warehouse, Cost Center or Account read its cached company.
- Reject a populated different company with row and field details.

**Steps**

1. Reject repeated companies in Item Default rows.
2. For each populated metadata link to Warehouse, Cost Center or Account read its cached company.
3. Reject a populated different company with row and field details.
4. Then check inventory account and expense currency pairs.

**Refused when**

- Reject repeated companies in Item Default rows.
- Reject a populated different company with row and field details.

**Evidence** [item.py L936–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L936-L937) `Item.validate_item_defaults`; [item.py L1929–1934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1929-L1934) `validate_item_defaults`; [item.py L1937–1960](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1937-L1960) `validate_item_default_company_links`

**Tests cited** `TestItem.test_item_default_validations`, `TestItem.test_item_default_accounts_follow_the_company_and_type`

---

<a id="e-stk-item-109"></a>

### E-STK-ITEM-109 · Expense currency

`validation` · trigger `validate` · applies to Item · confidence high

Reject each populated purchase expense, purchase expense contra, expenses added to stock or corresponding contra account whose cached currency differs from the row company's default, identifying row, account and required currency.

**Conditions**

- Reject each populated purchase expense, purchase expense contra, expenses added to stock or corresponding contra account whose cached currency differs from the row company's default, identifying row, account and required currency.

**Refused when**

- Reject each populated purchase expense, purchase expense contra, expenses added to stock or corresponding contra account whose cached currency differs from the row company's default, identifying row, account and required currency.

**Evidence** [item.py L1963–1985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1963-L1985) `validate_expense_pair_account_currency`

**Tests cited** `TestItem.test_item_default_expense_pair_account_in_company_currency`

---

<a id="e-stk-item-110"></a>

### E-STK-ITEM-110 · Inventory account

`validation` · trigger `validate` · applies to Item · confidence high

When populated reject a default inventory account unless its cached type is Stock and it is a leaf, identifying the row and account.

**Conditions**

- When populated reject a default inventory account unless its cached type is Stock and it is a leaf, identifying the row and account.

**Refused when**

- When populated reject a default inventory account unless its cached type is Stock and it is a leaf, identifying the row and account.

**Evidence** [item.py L1988–2001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1988-L2001) `validate_default_inventory_account`

**Tests cited** `TestItem.test_item_default_accounts_follow_the_company_and_type`

---

<a id="e-stk-item-111"></a>

### E-STK-ITEM-111 · Asset numbering lookup

`integration` · trigger `api:erpnext.stock.doctype.item.item.get_asset_naming_series` · applies to Item · confidence high

Return the asset controller's naming series choices directly without an additional item filter. The choices are the options of the Asset naming series metadata field.

**Conditions**

- Return the asset controller's naming series choices directly without an additional item filter.
- The choices are the options of the Asset naming series metadata field.

**Evidence** [item.py L2005–2008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2005-L2008) `get_asset_naming_series`; [asset.py L1345–1347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1345-L1347) `get_asset_naming_series`

---

<a id="e-stk-item-112"></a>

### E-STK-ITEM-112 · Price tab

`permission` · trigger `api:erpnext.stock.doctype.item.item.get_item_prices` · applies to Item · confidence high

Require Item Price read access before fetching permission-filtered noncancelled prices for this code with no end date or end date today or later. Sort by price list without checking start date. Fetch one beyond 10 and return at most 10 with overflow flag, record name, list, rate, currency, unit, parties, buying and selling flags and end date.

**Conditions**

- Require Item Price read access before fetching permission-filtered noncancelled prices for this code with no end date or end date today or later.
- Sort by price list without checking start date.
- Fetch one beyond 10 and return at most 10 with overflow flag, record name, list, rate, currency, unit, parties, buying and selling flags and end date.

**Steps**

1. Require Item Price read access before fetching permission-filtered noncancelled prices for this code with no end date or end date today or later.
2. Sort by price list without checking start date.
3. Fetch one beyond 10 and return at most 10 with overflow flag, record name, list, rate, currency, unit, parties, buying and selling flags and end date.

**Refused when**

- Require Item Price read access before fetching permission-filtered noncancelled prices for this code with no end date or end date today or later. If access is missing, deny the operation with a permission error.

**Edge cases**

- Require Item Price read access before fetching permission-filtered noncancelled prices for this code with no end date or end date today or later.

**Evidence** [item.py L2022–2051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2022-L2051) `get_item_prices`; [item.py L2018–2018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2018-L2018) `<module>`

---

<a id="e-stk-item-113"></a>

### E-STK-ITEM-113 · Manual opening eligibility

`permission` · trigger `api:erpnext.stock.doctype.item.item.make_opening_stock_entry` · applies to Item · confidence high

Deny manual opening without item write permission. Reject nonstock items. Redirect serialized or batched items to Stock Reconciliation. Reject any uncancelled ledger usage because opening already has movement history.

**Conditions**

- Deny manual opening without item write permission.
- Reject nonstock items.
- Redirect serialized or batched items to Stock Reconciliation.
- Reject any uncancelled ledger usage because opening already has movement history.

**Steps**

1. Deny manual opening without item write permission.
2. Reject nonstock items.
3. Redirect serialized or batched items to Stock Reconciliation.
4. Reject any uncancelled ledger usage because opening already has movement history.

**Refused when**

- Deny manual opening without item write permission.
- Reject nonstock items.
- Redirect serialized or batched items to Stock Reconciliation.
- Reject any uncancelled ledger usage because opening already has movement history.

**Evidence** [item.py L2055–2078](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2055-L2078) `make_opening_stock_entry`; [item.py L709–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L709-L718) `Item.stock_ledger_created`

---

<a id="e-stk-item-114"></a>

### E-STK-ITEM-114 · Manual opening inputs

`validation` · trigger `api:erpnext.stock.doctype.item.item.make_opening_stock_entry` · applies to Item · confidence high

Reject a floating quantity at or below zero and require positive stock. Reject negative floating valuation rates, permitting zero. Reject an explicit warehouse whose company differs from the request and identify both.

**Conditions**

- Reject a floating quantity at or below zero and require positive stock.
- Reject negative floating valuation rates, permitting zero.
- Reject an explicit warehouse whose company differs from the request and identify both.

**Steps**

1. Reject a floating quantity at or below zero and require positive stock.
2. Reject negative floating valuation rates, permitting zero.
3. Reject an explicit warehouse whose company differs from the request and identify both.

**Refused when**

- Reject a floating quantity at or below zero and require positive stock.
- Reject negative floating valuation rates, permitting zero.
- Reject an explicit warehouse whose company differs from the request and identify both.

**Edge cases**

- Reject a floating quantity at or below zero and require positive stock.
- Reject negative floating valuation rates, permitting zero.

**Evidence** [item.py L2080–2091](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2080-L2091) `make_opening_stock_entry`

---

<a id="e-stk-item-115"></a>

### E-STK-ITEM-115 · Opening warehouse priority

`defaulting` · trigger `called-by:get_default_warehouse_for_opening_stock` · applies to Item · confidence high

Use an explicit warehouse then the first populated matching company item default, cached company default, then a localized Stores warehouse for that company. Reject failure to find any and request a company or item default warehouse.

**Conditions**

- Use an explicit warehouse then the first populated matching company item default, cached company default, then a localized Stores warehouse for that company.
- Reject failure to find any and request a company or item default warehouse.

**Refused when**

- Reject failure to find any and request a company or item default warehouse.

**Evidence** [item.py L2194–2214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2194-L2214) `get_default_warehouse_for_opening_stock`

---

<a id="e-stk-item-116"></a>

### E-STK-ITEM-116 · Manual opening completion

`state` · trigger `api:erpnext.stock.doctype.item.item.make_opening_stock_entry` · applies to Item · confidence high

Look up a nongroup Temporary account for the company. If absent reject and request temporary opening account configuration. Otherwise create opening reconciliation with that expense account, comment on it, display a success link and return its name.

**Conditions**

- Look up a nongroup Temporary account for the company.
- If absent reject and request temporary opening account configuration.
- Otherwise create opening reconciliation with that expense account, comment on it, display a success link and return its name.

**Steps**

1. Look up a nongroup Temporary account for the company.
2. If absent reject and request temporary opening account configuration.
3. Otherwise create opening reconciliation with that expense account, comment on it, display a success link and return its name.

**Refused when**

- If absent reject and request temporary opening account configuration.

**Edge cases**

- If absent reject and request temporary opening account configuration.
- Otherwise create opening reconciliation with that expense account, comment on it, display a success link and return its name.

**Evidence** [item.py L2093–2124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2093-L2124) `make_opening_stock_entry`

---

<a id="e-stk-item-117"></a>

### E-STK-ITEM-117 · Opening stock document

`state` · trigger `called-by:create_opening_stock_reconciliation` · applies to Item · confidence high

Insert an Opening Stock reconciliation for the supplied company and expense account with one item and warehouse row using floating quantity and valuation rate. Permit zero valuation exactly for a zero rate and request reconciliation of all serial and batch quantities. Attach tracking before submission and return the submitted document.

**Conditions**

- Insert an Opening Stock reconciliation for the supplied company and expense account with one item and warehouse row using floating quantity and valuation rate.
- Permit zero valuation exactly for a zero rate and request reconciliation of all serial and batch quantities.
- Attach tracking before submission and return the submitted document.

**Steps**

1. Insert an Opening Stock reconciliation for the supplied company and expense account with one item and warehouse row using floating quantity and valuation rate.
2. Permit zero valuation exactly for a zero rate and request reconciliation of all serial and batch quantities.
3. Attach tracking before submission and return the submitted document.

**Edge cases**

- Permit zero valuation exactly for a zero rate and request reconciliation of all serial and batch quantities.

**Evidence** [item.py L2127–2158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2127-L2158) `create_opening_stock_reconciliation`

**Tests cited** `TestItem.test_opening_stock_as_string`, `TestItem.test_opening_stock_for_serial_batch`

---

<a id="e-stk-item-118"></a>

### E-STK-ITEM-118 · Opening tracking bundle

`state` · trigger `called-by:set_opening_stock_serial_batch_bundle` · applies to Item · confidence high

For the first reconciliation row with cached serial or batch tracking request an unsubmitted inward bundle with item, warehouse, company, header type and name, detail name, posting date and time, quantity and valuation rate as average. If returned store its name on the row in memory and database without changing modification time. Otherwise leave the row alone.

**Conditions**

- For the first reconciliation row with cached serial or batch tracking request an unsubmitted inward bundle with item, warehouse, company, header type and name, detail name, posting date and time, quantity and valuation rate as average.
- If returned store its name on the row in memory and database without changing modification time.
- Otherwise leave the row alone.

**Steps**

1. For the first reconciliation row with cached serial or batch tracking request an unsubmitted inward bundle with item, warehouse, company, header type and name, detail name, posting date and time, quantity and valuation rate as average.
2. If returned store its name on the row in memory and database without changing modification time.
3. Otherwise leave the row alone.

**Edge cases**

- Otherwise leave the row alone.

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
