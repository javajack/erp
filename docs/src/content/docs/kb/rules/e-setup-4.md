---
title: "E-SETUP: rules 389 to 511"
description: "Rule catalogue for Company, masters, authorisation and setup, part 4 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 5 for [Company, masters, authorisation and setup](/kb/setup-crm/e-setup/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-setup-389"></a>

### E-SETUP-389 · Item group tree upkeep

`state` · trigger `on_update, on_trash` · applies to Item Group · confidence high

After a save of an item group the tree positions are updated, a group that is not marked as a group but has child groups is refused, and a second root is refused. Deleting an item group is refused while it has child groups; otherwise it is taken out of the tree, and the root may be deleted too. After a save or a deletion the cached child list of the group is cleared.

**Refused when**

- The save would leave a non-group node with children.
- The save would create a second root.
- The group to delete has child groups.

**Evidence** [item_group.py L59–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L59-L62) `ItemGroup.on_update`; [item_group.py L64–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L64-L66) `ItemGroup.on_trash`; [item_group.py L68–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L68-L69) `ItemGroup.delete_child_item_groups_key`; [nestedset.py L300–302](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L300-L302) `NestedSet.on_update`; [nestedset.py L404–409](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L404-L409) `NestedSet.validate_ledger`; [nestedset.py L335–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L335-L345) `NestedSet.on_trash`; [nestedset.py L396–399](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L396-L399) `NestedSet.validate_one_root`

---

<a id="e-setup-390"></a>

### E-SETUP-390 · Descendants of an item group

`report` · trigger `called-by:pricing rule matching` · applies to Item Group, Pricing Rule · confidence high

Returns the group and all groups within its tree boundaries (`lft` and `rgt`); an empty mapping if none.

**Evidence** [item_group.py L77–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L77-L87) `get_child_item_groups`; [utils.py L539–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L539-L539) `get_qty_and_rate_for_other_item`

---

<a id="e-setup-391"></a>

### E-SETUP-391 · Item group default row used for an item

`defaulting` · trigger `called-by:item detail, transaction mapping and stock default resolution` · applies to Item, Item Group · confidence high

For an item and company, the first default row of the item's group for that company is returned without its row identifier and private properties; otherwise an empty mapping. Parent groups are not searched.

**Evidence** [item_group.py L90–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L90-L100) `get_item_group_defaults`

---

<a id="e-setup-392"></a>

### E-SETUP-392 · Account type of a party type is locked by ledger entries

`validation` · trigger `validate` · applies to Party Type · confidence high

The account type of an existing Party Type cannot be changed once any GL Entry uses it as party type, cancelled entries included.

**Refused when**

- The account type is changed after ledger entries exist.

**Evidence** [party_type.py L24–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/party_type/party_type.py#L24-L29) `PartyType.validate`

**Tests cited** `TestPartyType.test_account_type_cannot_change_after_ledger_entries`

---

<a id="e-setup-393"></a>

### E-SETUP-393 · Sales partner form data and naming hook

`integration` · trigger `onload, autoname` · applies to Sales Partner · confidence high

Opening a sales partner loads its addresses and contacts for display. The class replaces the website record's naming from the page title with an empty routine, so the record is named by the document type's own definition, from the partner name (`partner_name`).

**Evidence** [sales_partner.py L45–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L45-L47) `SalesPartner.onload`; [sales_partner.py L49–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L49-L50) `SalesPartner.autoname`; [website_generator.py L27–29](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/website/website_generator.py#L27-L29) `WebsiteGenerator.autoname`; [naming.py L192–193](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L192-L193) `set_new_name`; [sales_partner.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.json#L6-L6) `<module>`

---

<a id="e-setup-394"></a>

### E-SETUP-394 · Sales partner route, targets and website

`validation` · trigger `validate` · applies to Sales Partner · confidence high

Targets are validated twice, once by the shared target check and once by the partner check. An empty route becomes partners/ followed by the slug of the partner name. After the website page checks the route must be unique. A website address without scheme or with http is rewritten to https; a bare path is treated as the host. The website page check also strips slashes and dots from both ends of the route and cuts it to 139 characters, before uniqueness is tested.

**Evidence** [sales_partner.py L52–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L52-L69) `SalesPartner.validate`; [website_generator.py L37–42](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/website/website_generator.py#L37-L42) `WebsiteGenerator.set_route`

**Tests cited** `TestSalesPartner.test_manual_route_normalization_and_existing_route`

---

<a id="e-setup-395"></a>

### E-SETUP-395 · Sales partner route must be unique

`validation` · trigger `validate` · applies to Sales Partner · confidence high

A sales partner cannot be saved when another Sales Partner record, meaning one with a different name, already has the same value in `route`. The generation of an empty route is described in [E-SETUP-394](/kb/rules/e-setup-4/#e-setup-394).

**Refused when**

- Another sales partner already uses the route.

**Evidence** [sales_partner.py L71–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L71-L77) `SalesPartner.validate_route`

**Tests cited** `TestSalesPartner.test_generated_route_collision_is_readable`

---

<a id="e-setup-396"></a>

### E-SETUP-396 · Sales partner target rows need a quantity or amount

`validation` · trigger `validate` · applies to Sales Partner · confidence high

Every target row must have a non-zero target quantity or target amount.

**Refused when**

- A target row has neither quantity nor amount.

**Evidence** [sales_partner.py L79–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L79-L84) `SalesPartner.validate_targets`

**Tests cited** `TestSalesPartner.test_quantity_or_amount_targets_are_allowed`

---

<a id="e-setup-397"></a>

### E-SETUP-397 · Public partner page addresses

`report` · trigger `website page of a Sales Partner` · applies to Sales Partner, Address · confidence high

The partner page shows every address linked to the partner: email, the address lines, city and state, postal code and country as separate lines, and the phone value split at commas into lines.

**Evidence** [sales_partner.py L86–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L86-L113) `SalesPartner.get_context`; [hooks.py L155–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L155-L155) `<module>`

**Tests cited** `TestSalesPartner.test_published_partner_address_context`

---

<a id="e-setup-398"></a>

### E-SETUP-398 · Public partner list

`permission` · trigger `website list of Sales Partner` · applies to Sales Partner · confidence high

The website list shows only partners flagged `show_in_website`, ordered by partner name, exposing only name, partner name, type, territory, route, logo and introduction, with 20 per page by default.

**Evidence** [sales_partner.py L116–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L116-L117) `get_list_context`; [sales_partner.py L120–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L120-L129) `get_published_partners`

**Tests cited** `TestSalesPartner.test_website_list_hides_internal_fields`

---

<a id="e-setup-399"></a>

### E-SETUP-399 · Sales person save checks

`validation` · trigger `validate` · applies to Sales Person · confidence high

Targets are checked by the shared target rules; a disabled person is checked for open links; an empty parent is set to the root; each target row needs a quantity or an amount; and the employee link must be unique.

**Refused when**

- A target row has neither quantity nor amount.

**Evidence** [sales_person.py L48–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L48-L58) `SalesPerson.validate`

---

<a id="e-setup-400"></a>

### E-SETUP-400 · Disabling a sales person with open business

`validation` · trigger `validate` · applies to Sales Person, Customer, Sales Order, Delivery Note · confidence high

A disabled sales person may not appear in the sales team of any Customer, of a submitted Sales Order whose status is not Completed or Closed, or of a submitted Delivery Note with status To Bill or Partially Billed.

**Refused when**

- The person is in a customer sales team.
- An unfinished sales order or delivery note names the person.

**Evidence** [sales_person.py L93–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L93-L133) `SalesPerson.validate_sales_person`

**Tests cited** `TestSalesPerson.test_disable_error_links_customers_by_encoded_name`

---

<a id="e-setup-401"></a>

### E-SETUP-401 · One sales person per employee

`validation` · trigger `validate` · applies to Sales Person, Employee · confidence high

When an employee is linked, no other Sales Person may have the same employee.

**Refused when**

- Another sales person already has this employee.

**Evidence** [sales_person.py L143–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L143-L150) `SalesPerson.validate_employee_id`

---

<a id="e-setup-402"></a>

### E-SETUP-402 · Sales person email address

`defaulting` · trigger `called-by:no caller found in this application` · applies to Sales Person · confidence high

With a linked employee the employee must have a user; the user's email, or the user id if empty, is returned. Without an employee nothing is returned.

**Refused when**

- The linked employee has no user.

**Evidence** [sales_person.py L135–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L135-L141) `SalesPerson.get_email_id`

---

<a id="e-setup-403"></a>

### E-SETUP-403 · Sales person allocation totals on the form

`report` · trigger `onload` · applies to Sales Person · confidence high

Opening a sales person shows the sum of `allocated_amount` in submitted Sales Order and Sales Invoice sales teams matching the person's name, with the default currency of the default company.

**Evidence** [sales_person.py L60–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L60-L61) `SalesPerson.onload`; [sales_person.py L63–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L63-L87) `SalesPerson.load_dashboard_info`; [__init__.py L29–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L29-L33) `get_default_currency`

---

<a id="e-setup-404"></a>

### E-SETUP-404 · Sales person tree and index

`state` · trigger `on_update, schema update` · applies to Sales Person · confidence high

After a save of a sales person the tree positions are updated, a person not marked as a group who has child records is refused, and a second root is refused. The table is indexed on the tree boundary columns `lft` and `rgt`.

**Refused when**

- A non-group sales person has children.
- The save would create a second root.

**Evidence** [sales_person.py L89–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L89-L91) `SalesPerson.on_update`; [sales_person.py L160–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L160-L161) `on_doctype_update`; [nestedset.py L300–302](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L300-L302) `NestedSet.on_update`; [nestedset.py L404–409](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L404-L409) `NestedSet.validate_ledger`; [nestedset.py L396–399](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L396-L399) `NestedSet.validate_one_root`

---

<a id="e-setup-405"></a>

### E-SETUP-405 · Sales person activity timeline

`report` · trigger `client: sales person heat map` · applies to Sales Person, Sales Order, Sales Invoice, Delivery Note · confidence high

For the last year, submitted Sales Orders (by transaction date), Sales Invoices and Delivery Notes (by posting date) whose sales team includes the person are counted per date and the counts of the three types are added per timestamp.

**Evidence** [sales_person.py L164–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L164-L192) `get_timeline_data`; [sales_person.py L165–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L165-L179) `get_timeline_data._fetch_activity`

---

<a id="e-setup-406"></a>

### E-SETUP-406 · Sales person dashboard links

`data-model` · trigger `client: sales person dashboard` · applies to Sales Person · confidence high

The dashboard shows a heat map of transactions and links Sales Order, Delivery Note and Sales Invoice through the field `sales_person`.

**Evidence** [sales_person_dashboard.py L4–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person_dashboard.py#L4-L14) `get_data`

---

<a id="e-setup-407"></a>

### E-SETUP-407 · Supplier group save checks

`validation` · trigger `validate` · applies to Supplier Group, Party Account · confidence high

An empty parent is set to the root unless this is the root. Account rows must be unique per company, and each account must belong to the company, be an enabled leaf account and match the account type of the party type Supplier. Payable and advance currencies are then compared.

**Refused when**

- A company appears twice.
- An account belongs to another company.
- An account is a group.
- An account is disabled.
- An account has the wrong account type.

**Evidence** [supplier_group.py L36–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L36-L39) `SupplierGroup.validate`; [party.py L716–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L716-L741) `validate_party_account_rows`; [accounts_controller.py L4000–4016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4000-L4016) `validate_account_head`; [party.py L744–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L744-L753) `validate_party_account_type`

**Tests cited** `TestSupplierGroup.test_duplicate_account_companies`, `TestSupplierGroup.test_accounts_must_be_payable`

---

<a id="e-setup-408"></a>

### E-SETUP-408 · Payable and advance accounts share one currency

`validation` · trigger `validate` · applies to Supplier Group · confidence high

In each account row with both a payable and an advance account that have currencies, the two currencies must be equal.

**Refused when**

- The payable and advance accounts of a row are in different currencies.

**Evidence** [supplier_group.py L41–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L41-L67) `SupplierGroup.validate_currency_for_payable_and_advance_account`

**Tests cited** `TestSupplierGroup.test_payable_and_advance_currency_must_match`

---

<a id="e-setup-409"></a>

### E-SETUP-409 · Supplier group tree upkeep

`state` · trigger `on_update, on_trash` · applies to Supplier Group · confidence high

After a save of a supplier group the tree positions are updated, a non-group record with children is refused and a second root is refused. A group with child groups cannot be deleted. Otherwise the deletion calls the tree routine without clearing the parent first; that routine moves or adds nodes only when the record has no positions or its parent differs from the previously stored one, so an ordinary deletion does not close the gap in the tree positions.

**Refused when**

- The group to delete has child groups.
- The save would create a second root.
- A non-group supplier group has children.

**Evidence** [supplier_group.py L69–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L69-L71) `SupplierGroup.on_update`; [supplier_group.py L73–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L73-L75) `SupplierGroup.on_trash`; [nestedset.py L51–63](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L51-L63) `update_nsm`; [nestedset.py L404–409](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L404-L409) `NestedSet.validate_ledger`

---

<a id="e-setup-410"></a>

### E-SETUP-410 · Ancestors of a supplier group

`report` · trigger `called-by:tax rule matching` · applies to Supplier Group, Tax Rule · confidence high

Returns the supplier group and all its ancestors by tree boundaries, root first.

**Evidence** [supplier_group.py L78–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L78-L85) `get_parent_supplier_groups`; [tax_rule.py L229–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L229-L229) `get_tax_template`

---

<a id="e-setup-411"></a>

### E-SETUP-411 · Shared checks for sales targets

`validation` · trigger `validate` · applies to Territory, Sales Person, Sales Partner · confidence high

Target quantity and amount may not be negative, and only one row may exist per combination of fiscal year and item group, an empty item group counting as its own value.

**Refused when**

- A target quantity or amount is negative.
- Two rows have the same fiscal year and item group.

**Evidence** [target_detail.py L33–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/target_detail/target_detail.py#L33-L43) `validate_targets`

**Tests cited** `TestSalesPartner.test_invalid_targets_are_rejected`

---

<a id="e-setup-412"></a>

### E-SETUP-412 · Terms template validity on save

`validation` · trigger `validate` · applies to Terms and Conditions · confidence high

A terms text is checked for template syntax in restricted mode and may only use attributes of the frappe object that the terms sandbox provides. An enabled record must apply to at least one of buying, selling or HR.

**Refused when**

- The template has invalid syntax or forbidden globals.
- An enabled template applies to no module.

**Evidence** [terms_and_conditions.py L34–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L34-L41) `TermsandConditions.validate`

**Tests cited** `TestTermsAndConditions.test_applicable_modules_without_hrms`

---

<a id="e-setup-413"></a>

### E-SETUP-413 · Creating a user from an employee: guards

`validation` · trigger `api:erpnext.setup.doctype.employee.employee.create_user; called-by: Employee.after_insert; client` · applies to Employee, User · confidence high

A user is created for an employee only if the session user has write permission on that employee, the employee has no linked user yet, and an email is given. The email is validated as an address. The form offers the button only on a saved employee without a user, proposes the preferred, company or personal email, and ticks the user permission option by default.

**Refused when**

- The session user lacks write permission on the employee.
- The employee already has a linked user.
- No email is given.
- The email is not a valid address.

**Evidence** [employee.py L488–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L488-L496) `create_user`; [employee.js L49–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L49-L66) `<module>`

---

<a id="e-setup-414"></a>

### E-SETUP-414 · Creating a user from an employee: records written

`automation` · trigger `api:erpnext.setup.doctype.employee.employee.create_user` · applies to Employee, User · confidence high

The employee name is split at spaces: the first part is the first name; with three or more parts the second is the middle name and the rest the last name; with two the second is the last name. A new enabled user is built with the email, these name parts, gender, date of birth, mobile number as phone and the employee's bio. The email is written to the employee's `user_id` before the user is inserted, the Employee role is added and the user is inserted under the session user's permissions. The employee is then saved with the new user and the chosen permission option, and, if that option is on, user permissions for the employee and for its company are added. The user's name is returned.

**Steps**

1. Write `user_id` on the employee first.
2. Insert the user with role Employee.
3. Save the employee, which runs its full validation and follow-up.
4. Add the two user permissions when the option is on; existing ones are not duplicated.

**Porting notes**

- Writing the link before inserting the user matters: the user validation hook removes the Employee role from a user that no employee names.

**Evidence** [employee.py L497–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L497-L533) `create_user`; [permissions.py L633–646](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L633-L646) `add_user_permission`

---

<a id="e-setup-417"></a>

### E-SETUP-417 · Employee contact details lookup from a transaction

`permission` · trigger `api:erpnext.setup.doctype.employee.employee.get_contact_details` · applies to Employee, Payment Entry · confidence high

The callable lookup of an employee's contact details refuses an empty employee and requires read permission on that employee before returning the fields described for the shared helper. The form script asks it only when the party type is Employee, and clears the contact fields instead when no party is chosen.

**Refused when**

- No employee is given.
- The session user may not read the employee.

**Evidence** [employee.py L627–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L627-L632) `get_contact_details`; [party.js L362–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L362-L377) `<module>`

---

<a id="e-setup-418"></a>

### E-SETUP-418 · Employee form pickers

`validation` · trigger `client` · applies to Employee · confidence high

On the employee form the manager picker offers only Active employees other than the record itself, the department picker only departments of the employee's company, and the user picker users of any user type. These restrictions exist in the browser only. Ticking automatic user creation clears the user field and makes it read only; unticking it unlocks the field.

**Evidence** [employee.js L7–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L7-L20) `<module>`; [employee.js L36–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L36-L43) `<module>`; [employee.js L99–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L99-L105) `<module>`

---

<a id="e-setup-419"></a>

### E-SETUP-419 · Reporting lines and group parents may not loop

`validation` · trigger `validate` · applies to Employee, Item Group, Supplier Group, Sales Person · confidence high

When the parent of a tree record is set and has changed (the manager for an employee), the save is refused if the record itself is the new parent or one of the new parent's ancestors by tree positions. For a document type with a group flag the new parent must also be a group.

**Refused when**

- The new parent is the record itself or one of its descendants.
- The new parent is not a group node.

**Evidence** [nestedset.py L304–323](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L304-L323) `NestedSet.validate_nsm_parent`; [nestedset.py L245–248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L245-L248) `validate_loop`; [employee.py L114–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L114-L114) `<module>`

---

<a id="e-setup-420"></a>

### E-SETUP-420 · Public holidays added from the country calendar

`defaulting` · trigger `api:HolidayList.get_local_holidays (form button)` · applies to Holiday List · confidence high

Adding public holidays requires a country. The holiday library is asked for that country and subdivision, for every calendar year from the year of the start date to the year of the end date, with names in the user's language. Each returned date that is not already listed and lies within the start and end dates, both inclusive, is appended with the holiday's name, not marked as weekly off and without a half-day flag. The total is recomputed; the method does not save.

**Refused when**

- No country is selected.

**Edge cases**

- An empty start or end date is read as today.

**Porting notes**

- The result depends on the version of the external holidays library.

**Evidence** [holiday_list.py L90–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L90-L116) `HolidayList.get_local_holidays`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`; [holiday_list.py L89–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L89-L116) `HolidayList.get_local_holidays`

**Tests cited** `TestHolidayList.test_local_holidays`

---

<a id="e-setup-421"></a>

### E-SETUP-421 · Clearing the holiday table

`state` · trigger `api:HolidayList.clear_table (form button)` · applies to Holiday List · confidence high

Clearing removes every holiday row, weekly offs and public holidays alike, and sets the total to the recomputed value, which is zero. The change is not saved by the method.

**Evidence** [holiday_list.py L161–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L161-L163) `HolidayList.clear_table`

---

<a id="e-setup-422"></a>

### E-SETUP-422 · Holiday calendar events

`report` · trigger `api:erpnext.setup.doctype.holiday_list.holiday_list.get_events; client calendar` · applies to Holiday List · confidence high

The calendar returns one all-day entry per holiday row of the holiday lists the session user may list, with the list name, date, description and the list's colour. When a start is given only holidays on or after it are included, and when an end is given only holidays strictly before it. Filters sent by the calendar are applied as well. Holiday List is registered as a document type with a calendar view.

**Evidence** [holiday_list.py L184–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L184-L204) `get_events`; [holiday_list.py L176–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L176-L204) `get_events`; [hooks.py L153–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L153-L153) `<module>`

---

<a id="e-setup-423"></a>

### E-SETUP-423 · Holiday list form defaults

`defaulting` · trigger `client` · applies to Holiday List · confidence high

On the form, entering a start date while the end date is empty sets the end date to 12 months after the start minus one day. Changing the country clears the subdivision. The subdivision field offers the subdivisions of the chosen country and is hidden when it has none. Supported countries are loaded from the server and offered sorted by their label.

**Evidence** [holiday_list.js L17–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.js#L17-L22) `<module>`; [holiday_list.js L28–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.js#L28-L49) `<module>`; [holiday_list.js L17–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.js#L17-L26) `<module>`; [holiday_list.js L34–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.js#L34-L50) `<module>`

---

<a id="e-setup-424"></a>

### E-SETUP-424 · Party type choices for a ledger account

`report` · trigger `api:erpnext.setup.doctype.party_type.party_type.get_party_type; client link query` · applies to Party Type, Journal Entry, Journal Entry Template, Payment Request, Bank Account, Account · confidence high

The party type picker lists party types ordered by name. When an account is passed, nothing is returned unless it is a single name the session user may read (select permission is enough for a user who has only that). Party types are then limited to the account's account type; for a Receivable or Payable account the Employee party type is included whatever its own account type. In English the typed text is matched against the search field in the database and the page is cut by start and page length; in other languages all rows are fetched, filtered by the text in the translated name without regard to case, and then paged.

**Evidence** [party_type.py L34–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/party_type/party_type.py#L34-L68) `get_party_type`; [journal_entry.js L336–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L336-L336) `<module>`; [payment_request.js L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.js#L9-L9) `<module>`; [party_type.py L32–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/party_type/party_type.py#L32-L68) `get_party_type`

---

<a id="e-setup-425"></a>

### E-SETUP-425 · Party type form restriction

`validation` · trigger `client` · applies to Party Type · confidence high

On the Party Type form the party type picker offers only document types that are neither child tables nor submittable. This is a browser restriction only.

**Evidence** [party_type.js L4–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/party_type/party_type.js#L4-L13) `<module>`

---

<a id="e-setup-426"></a>

### E-SETUP-426 · Commission rate of a sales partner

`defaulting` · trigger `api:erpnext.setup.doctype.sales_partner.sales_partner.get_commission_rate; client` · applies to Sales Partner, selling transactions · confidence high

The rate of a sales partner is returned as a number, zero when empty, to a user with select permission on the partner. When the partner on a selling form changes and the form has a commission rate field, the form sets that field to the partner's rate, or 0 when the partner is cleared, and recalculates the commission; a reply for a partner that is no longer selected is ignored.

**Refused when**

- The session user lacks select permission on the sales partner.

**Evidence** [sales_partner.py L133–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L133-L136) `get_commission_rate`; [sales_common.js L205–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L205-L223) `<module>`; [sales_partner.py L132–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L132-L136) `get_commission_rate`

**Tests cited** `TestSalesPartner.test_commission_rate_available_with_select_permission`

---

<a id="e-setup-427"></a>

### E-SETUP-427 · Commission rate of a sales person

`defaulting` · trigger `api:erpnext.setup.doctype.sales_person.sales_person.get_commission_rate; client` · applies to Sales Person, selling transactions · confidence high

The rate of a sales person is returned as a number, zero when empty, to a user with select permission on the person. When the person in a sales team row changes, the form stores that rate in the row, or 0 when cleared, and recalculates the incentive; a reply for a person no longer in the row is ignored.

**Refused when**

- The session user lacks select permission on the sales person.

**Evidence** [sales_person.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L154-L157) `get_commission_rate`; [sales_common.js L293–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L293-L305) `<module>`; [sales_person.py L153–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L153-L157) `get_commission_rate`

---

<a id="e-setup-428"></a>

### E-SETUP-428 · Sales partner form behaviour

`defaulting` · trigger `client` · applies to Sales Partner · confidence high

On a new sales partner the address and contact panels are hidden. A referral code is converted to upper case when entered. In a target row the distribution picker offers only distributions of the row's fiscal year. None of this is repeated on the server by these scripts. The panels are shown once the partner is saved.

**Evidence** [sales_partner.js L5–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.js#L5-L30) `<module>`

---

<a id="e-setup-429"></a>

### E-SETUP-429 · Sales person form behaviour

`validation` · trigger `client` · applies to Sales Person · confidence high

On the form the root sales person, meaning a saved record without a parent, is read only. The parent picker offers group records other than the record itself, the employee picker uses the employee search, and a target row's distribution picker is limited to the row's fiscal year. A Sales Order created from the form starts with this person in its sales team.

**Evidence** [sales_person.js L25–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.js#L25-L50) `<module>`; [sales_person.js L54–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.js#L54-L65) `<module>`

---

<a id="e-setup-430"></a>

### E-SETUP-430 · Item group form behaviour

`validation` · trigger `client` · applies to Item Group · confidence high

On the form a saved item group without a parent is read only, and the parent picker offers group nodes other than the record itself. In the default rows the pickers are limited to the company of the row: leaf profit and loss accounts for the discount account, leaf cost centers, leaf warehouses, leaf accounts of type Stock for inventory, leaf liability or asset accounts for the provisional account, leaf expense accounts for the purchase expense, cost of goods sold and expenses-added-to-stock accounts, and the shared income and expense account searches.

**Evidence** [item_group.js L9–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.js#L9-L77) `<module>`; [item_group.js L79–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.js#L79-L125) `<module>`; [item_group.js L141–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.js#L141-L147) `<module>`; [item_group.js L9–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.js#L9-L126) `<module>`

---

<a id="e-setup-431"></a>

### E-SETUP-431 · Supplier group form behaviour

`validation` · trigger `client` · applies to Supplier Group · confidence high

On the form the root supplier group is read only once saved, and the parent picker offers group nodes other than the record itself. In the account rows the payable account picker offers leaf accounts of the row's company with root type Liability and account type Payable, and the advance account picker leaf accounts with root type Asset and account type Payable. The root type restrictions are browser-only choices of the picker.

**Evidence** [supplier_group.js L6–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.js#L6-L46) `<module>`; [supplier_group.js L5–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.js#L5-L48) `<module>`

---

<a id="e-setup-432"></a>

### E-SETUP-432 · Global Defaults form behaviour

`defaulting` · trigger `client; api:GlobalDefaults.get_defaults` · applies to Global Defaults · confidence medium

The distance unit picker offers only units that appear as the target unit of a unit conversion factor of the category Length, reading at most 500 factors. When the form is validated for saving, the form asks the server for the current system defaults and replaces the browser's copy; because this happens before the save, the copy holds the values from before this change.

**Edge cases**

- The category name is translated before filtering, so a translated interface may match no conversion factor.

**Evidence** [global_defaults.js L8–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.js#L8-L30) `<module>`; [global_defaults.py L66–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L66-L67) `GlobalDefaults.get_defaults`; [global_defaults.js L5–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.js#L5-L31) `<module>`

---

<a id="e-setup-433"></a>

### E-SETUP-433 · Rendering terms for a transaction

`permission` · trigger `api:erpnext.setup.doctype.terms_and_conditions.terms_and_conditions.get_terms_and_conditions; called-by: AccountsController.set_missing_terms and BlanketOrder.validate` · applies to Terms and Conditions · confidence high

The caller needs permission on the template. It must be enabled and applicable to the side of the document: selling for quotations, sales orders, delivery notes, sales and POS invoices and POS profiles; buying for supplier quotations, purchase documents, requests for quotation and material requests; a Blanket Order follows its type. An empty template returns nothing, a text containing a dot followed by two underscores is refused, and otherwise it is rendered with the document values in a sandbox built for the template's last editor.

**Refused when**

- The caller may not read the template.
- The template is disabled.
- The template does not apply to the document side.
- The template text contains a forbidden attribute pattern.

**Evidence** [terms_and_conditions.py L44–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L44-L60) `get_terms_and_conditions`; [terms_and_conditions.py L244–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L244-L265) `get_terms_module`; [utils.js L312–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L312-L312) `<module>`; [utils.js L309–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L309-L316) `<module>`; [accounts_controller.py L915–926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L915-L926) `AccountsController.set_missing_terms`

**Tests cited** `TestTermsApplicability.test_render_rejects_disabled_and_wrong_side_terms`

---

<a id="e-setup-434"></a>

### E-SETUP-434 · Sandbox available to terms templates

`permission` · trigger `called-by:terms rendering and validation` · applies to Terms and Conditions · confidence high

Templates run in a sandboxed environment in which unknown names are left visible. Besides translation they can use formatting helpers, a fixed list of date, number, string and money utilities, and a permission-checked list query available as get_list and db.get_list with a default page of 20 rows. No other database or server functions are offered.

**Evidence** [terms_and_conditions.py L63–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L63-L106) `get_terms_environment`; [terms_and_conditions.py L68–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L68-L69) `get_terms_environment.get_list`

**Tests cited** `TestTermsAndConditions.test_template_cannot_use_unchecked_data_helpers`

---

<a id="e-setup-435"></a>

### E-SETUP-435 · Refusing unavailable globals at save time

`validation` · trigger `validate` · applies to Terms and Conditions · confidence high

Every attribute chain in the template that starts with frappe is checked against the sandbox globals; a missing name is refused. Attributes of functions are left to the sandbox at render time.

**Refused when**

- The template uses a frappe attribute that the sandbox does not provide.

**Evidence** [terms_and_conditions.py L109–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L109-L115) `validate_terms_globals`; [terms_and_conditions.py L118–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L118-L124) `get_attribute_path`; [terms_and_conditions.py L127–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L127-L137) `has_global`

**Tests cited** `TestTermsAndConditions.test_save_refuses_globals_the_sandbox_lacks`

---

<a id="e-setup-436"></a>

### E-SETUP-436 · Value formatting inside terms

`permission` · trigger `called-by:terms rendering` · applies to Terms and Conditions · confidence high

The formatting helper formats only the supplied value with the given field, currency and format; it passes no document on, so formatting cannot read other data.

**Evidence** [terms_and_conditions.py L140–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L140-L142) `format_terms_value`

**Tests cited** `TestTermsPermissions.test_formatting_cannot_read_unchecked_document_fields`

---

<a id="e-setup-437"></a>

### E-SETUP-437 · Data access from terms needs both editor and reader rights

`permission` · trigger `called-by:get_list inside a terms template` · applies to Terms and Conditions · confidence high

A list query in a template requires read permission for both the template's last editor (Guest if unknown) and the current user. Only fields readable by both are allowed, excluding masked and password fields; a star expands to these. Records must also be visible to the editor, applied before the row limit.

**Refused when**

- The editor or the reader lacks read access to the type.
- Filters are not a dictionary.
- An order clause is malformed.
- A requested, filtered or ordered field is not permitted.

**Evidence** [terms_and_conditions.py L145–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L145-L184) `get_terms_list`

**Tests cited** `TestTermsPermissions.test_editor_cannot_borrow_renderer_permissions`, `TestTermsPermissions.test_get_list_checks_editor_field_permissions`

---

<a id="e-setup-438"></a>

### E-SETUP-438 · Terms chosen on a record must be usable

`validation` · trigger `called-by: get_terms_and_conditions, selling and buying transaction validation, POS Profile validation, Blanket Order validation and Company default-terms validation` · applies to Terms and Conditions · confidence high

An empty choice passes. A disabled template is refused, and when a module is given the template must be ticked for it.

**Refused when**

- The template is disabled.
- The template is not applicable to the selling or buying module.

**Evidence** [terms_and_conditions.py L187–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L187-L198) `validate_terms_and_conditions`; [blanket_order.py L97–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L97-L99) `BlanketOrder.validate`; [pos_profile.py L79–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L79-L79) `POSProfile.validate`; [company.py L181–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L181-L181) `Company.validate`

---

<a id="e-setup-439"></a>

### E-SETUP-439 · Company default terms for a transaction side

`defaulting` · trigger `called-by:set_terms` · applies to Terms and Conditions, Company · confidence high

The company default template of the selling or buying side (field named default_&lt;side&gt;_terms) is used only when it is set, not disabled, ticked for that side and readable by the current user; otherwise nothing is returned.

**Evidence** [terms_and_conditions.py L201–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L201-L213) `get_default_terms`

**Tests cited** `TestTermsTransactionValidation.test_transaction_takes_company_default_terms`, `TestTermsTransactionValidation.test_transaction_skips_company_default_terms_of_the_other_side`

---

<a id="e-setup-440"></a>

### E-SETUP-440 · Terms are filled on save of transactions

`defaulting` · trigger `validate (hook on eleven transaction types)` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Material Request, Request for Quotation · confidence high

On validation of these documents, a new document with neither a terms template nor terms text takes the company default template. If a template is chosen and the current user may read it, stale text is cleared and missing terms are rendered from it. A user who cannot read the template keeps the stored text. Terms are rendered only when a template is named and the terms text is empty, so existing text is kept.

**Evidence** [terms_and_conditions.py L216–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L216-L224) `set_terms`; [hooks.py L514–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L514-L528) `<module>`; [accounts_controller.py L915–926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L915-L926) `AccountsController.set_missing_terms`

**Tests cited** `TestTermsTransactionValidation.test_transaction_renders_terms_on_save`, `TestTermsTransactionValidation.test_transaction_saves_when_user_cannot_read_terms`

---

<a id="e-setup-441"></a>

### E-SETUP-441 · Changing the template discards the old terms text

`state` · trigger `validate` · applies to Terms and Conditions, Blanket Order · confidence high

When the chosen template differs from the stored one and the terms text was not edited in this save, the text is cleared so that the new template is rendered.

**Evidence** [terms_and_conditions.py L227–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L227-L232) `clear_stale_terms`; [blanket_order.py L109–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L109-L109) `BlanketOrder.validate`

---

<a id="e-setup-442"></a>

### E-SETUP-442 · Mapped templates of the other side are dropped

`state` · trigger `called-by: the mapping of an inter-company Sales Invoice, an inter-company Delivery Note and a Supplier Quotation made from another document` · applies to Supplier Quotation, Delivery Note, Sales Invoice · confidence high

When a document is created by mapping from another one and the carried template is not ticked for the target side, both the template and its rendered text are cleared. A target type with no terms side is left unchanged.

**Evidence** [terms_and_conditions.py L235–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L235-L241) `clear_inapplicable_terms`; [sales_invoice.py L3298–3298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3298-L3298) `make_inter_company_transaction.update_details`; [delivery_note.py L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L23-L23) `<module>`; [supplier_quotation.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L17-L17) `<module>`

---

<a id="e-setup-443"></a>

### E-SETUP-443 · Which side a document type belongs to for terms

`data-model` · trigger `called-by:terms defaulting and rendering` · applies to Terms and Conditions, Blanket Order · confidence high

Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice and POS Profile are selling; Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Request for Quotation and Material Request are buying; a Blanket Order is selling when `blanket_order_type` is Selling and buying otherwise. Other types have no side.

**Evidence** [terms_and_conditions.py L244–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L244-L265) `get_terms_module`

---

<a id="e-setup-444"></a>

### E-SETUP-444 · Territory save checks

`validation` · trigger `validate` · applies to Territory · confidence high

The save of a Territory first passes its target rows through the shared target checks. An empty parent territory (`parent_territory`) is then set to the root territory, unless this record is itself the root (see [E-SETUP-528](/kb/rules/e-setup-5/#e-setup-528)). Finally the save is refused when any target row has both a zero or missing target quantity (`target_qty`) and a zero or missing target amount (`target_amount`).

**Refused when**

- A target row has neither quantity nor amount.

**Evidence** [territory.py L37–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.py#L37-L43) `Territory.validate`; [utils.py L275–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L275-L282) `set_root_as_default_parent`; [territory.py L35–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.py#L35-L35) `Territory`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-setup-445"></a>

### E-SETUP-445 · Territory tree upkeep

`state` · trigger `on_update, schema update` · applies to Territory · confidence high

After a save of a territory the tree positions are updated, a territory not marked as a group that has child territories is refused, and a second root is refused. The table is indexed on `lft` and `rgt`.

**Refused when**

- A non-group territory has children.
- The save would create a second root.

**Evidence** [territory.py L45–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.py#L45-L47) `Territory.on_update`; [territory.py L50–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.py#L50-L51) `on_doctype_update`; [nestedset.py L300–302](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L300-L302) `NestedSet.on_update`; [nestedset.py L404–409](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L404-L409) `NestedSet.validate_ledger`; [nestedset.py L396–399](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L396-L399) `NestedSet.validate_one_root`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-446"></a>

### E-SETUP-446 · Customer role keeps no output rights on Territory without read

`permission` · trigger `after_migrate hook` · applies to Territory, Custom DocPerm · confidence high

After each migration, custom level-0 permission rules of the role Customer on Territory that lack read have their print, email, export, report and share rights removed. Rules with read, and other roles, are untouched.

**Evidence** [territory.py L54–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.py#L54-L66) `restrict_customer_territory_permissions`; [hooks.py L110–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L110-L110) `<module>`

**Tests cited** `TestTerritory.test_permission_cleanup_corrects_legacy_custom_rule_and_is_idempotent`, `TestTerritory.test_permission_cleanup_preserves_explicit_read_and_other_roles`

---

<a id="e-setup-447"></a>

### E-SETUP-447 · Protected types cannot be deleted

`permission` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.get_protected_doctypes` · applies to Transaction Deletion Record, Company · confidence high

Only a System Manager may read the protected list. It consists of a fixed core set (metadata, users and permissions, system configuration, logs, files, reports, the deletion record and Company), limited to types that exist, plus every single type.

**Steps**

1. Fixed core set, metadata: DocType, DocField, Custom Field, Property Setter, DocPerm, Custom DocPerm. Users and permissions: User, Role, Has Role, User Permission, User Type. Configuration: Module Def, Workflow, Workflow State, System Settings.
2. Fixed core set, others: File, Version, Activity Log, Error Log, Access Log, Scheduled Job Type, Scheduled Job Log, Server Script, Client Script, Data Import, Data Export, Report, Print Format, Email Template, Assignment Rule, Workspace, Dashboard, Transaction Deletion Record, Company.

**Refused when**

- The caller is not a System Manager.

**Evidence** [transaction_deletion_record.py L71–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L71-L74) `get_protected_doctypes`; [transaction_deletion_record.py L97–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L97-L108) `_get_protected_doctypes_internal`; [transaction_deletion_record.py L25–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L25-L32) `<module>`; [transaction_deletion_record.py L25–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L25-L67) `<module>`

---

<a id="e-setup-448"></a>

### E-SETUP-448 · Company link fields of a type

`integration` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.get_company_link_fields` · applies to Transaction Deletion Record, Company · confidence high

A System Manager gets the names of all Link fields pointing to Company of a type, in field order, or an empty list for an unknown type. In the deletion list form a single such field is chosen automatically and several prompt the user to choose.

**Refused when**

- The caller is not a System Manager.

**Evidence** [transaction_deletion_record.py L78–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L78-L94) `get_company_link_fields`; [transaction_deletion_record.py L401–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L401-L406) `TransactionDeletionRecord._get_company_link_fields`; [transaction_deletion_record.js L235–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L235-L244) `<module>`

---

<a id="e-setup-449"></a>

### E-SETUP-449 · Execution order of the deletion tasks

`state` · trigger `deletion job chain` · applies to Transaction Deletion Record, Company · confidence high

A deletion runs as a fixed chain: delete lead addresses, reset company values, clear notifications, initialise the summary table, delete transactions, delete bins. Transactions are processed in batches of 5000 documents. Discarding a draft marks it Cancelled.

**Evidence** [transaction_deletion_record.py L146–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L146-L159) `TransactionDeletionRecord.__init__`; [transaction_deletion_record.py L161–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L161-L162) `TransactionDeletionRecord.on_discard`

---

<a id="e-setup-450"></a>

### E-SETUP-450 · Deletion record save checks

`permission` · trigger `validate` · applies to Transaction Deletion Record, Company · confidence high

Only a System Manager may save a deletion record. An empty list of excluded types is filled with the standard exclusions, and the list of types to delete is checked.

**Refused when**

- The session user is not a System Manager.

**Evidence** [transaction_deletion_record.py L164–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L164-L168) `TransactionDeletionRecord.validate`; [transaction_deletion_record.py L673–676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L673-L676) `TransactionDeletionRecord.populate_doctypes_to_be_ignored_table`

---

<a id="e-setup-451"></a>

### E-SETUP-451 · Types to delete must exist and be listed once

`validation` · trigger `validate, retry` · applies to Transaction Deletion Record, Company · confidence high

With a list of types to delete, every type must exist and the pair of type and company field may appear only once.

**Refused when**

- A listed type does not exist.
- The same type and company field appear twice.

**Evidence** [transaction_deletion_record.py L170–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L170-L191) `TransactionDeletionRecord.validate_to_delete_list`

---

<a id="e-setup-452"></a>

### E-SETUP-452 · Protected, excluded, child and virtual types are refused

`validation` · trigger `validate, retry` · applies to Transaction Deletion Record, Company · confidence high

A listed type may not be protected, may not be on the excluded list of the record, may not be a child table (those go with their parent) and may not be virtual.

**Refused when**

- The type is protected.
- The type is excluded.
- The type is a child table.
- The type is virtual.

**Evidence** [transaction_deletion_record.py L193–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L193-L222) `TransactionDeletionRecord.validate_to_delete_list`

**Tests cited** `TestTransactionDeletionRecord.test_validation_prevents_child_tables`, `TestTransactionDeletionRecord.test_validation_prevents_protected_doctypes`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-453"></a>

### E-SETUP-453 · Only the owning company field may select rows

`validation` · trigger `validate, retry` · applies to Transaction Deletion Record, Company · confidence high

A type with company link fields needs a chosen company field. With several such fields and none named `company` the owner is ambiguous and refused; when a `company` field exists only it may be chosen; the choice must be one of the type's company links.

**Refused when**

- No company field is selected for a type that has one.
- Several company fields exist and none is named company.
- A company field other than company is chosen.
- The chosen field is not a company link of the type.

**Evidence** [transaction_deletion_record.py L224–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L224-L247) `TransactionDeletionRecord.validate_to_delete_list`

**Tests cited** `TestTransactionDeletionRecord.test_rejects_secondary_company_field_for_owned_documents`, `TestTransactionDeletionRecord.test_rejects_ambiguous_company_field_for_shipment`

---

<a id="e-setup-454"></a>

### E-SETUP-454 · Whether listed types touch a given area

`calculation` · trigger `called-by:deletion tasks` · applies to Transaction Deletion Record, Company · confidence high

A task applies only when at least one of its relevant types is on the list to delete; with an empty list it does not.

**Evidence** [transaction_deletion_record.py L249–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L249-L255) `TransactionDeletionRecord._is_any_doctype_in_deletion_list`

---

<a id="e-setup-455"></a>

### E-SETUP-455 · Job identity of deletion tasks

`naming` · trigger `called-by:enqueue_task` · applies to Transaction Deletion Record, Company · confidence high

Each task job is identified by the record name and the task method, so the jobs of later or of all tasks can be listed and checked.

**Evidence** [transaction_deletion_record.py L257–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L257-L260) `TransactionDeletionRecord.generate_job_name_for_task`; [transaction_deletion_record.py L262–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L262-L269) `TransactionDeletionRecord.generate_job_name_for_next_tasks`; [transaction_deletion_record.py L271–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L271-L276) `TransactionDeletionRecord.generate_job_name_for_all_tasks`

---

<a id="e-setup-456"></a>

### E-SETUP-456 · Conditions to submit a deletion

`validation` · trigger `before_submit` · applies to Transaction Deletion Record, Company · confidence high

Submission is refused while any other submitted deletion is Queued or Running, and when both the list to delete and the excluded list are empty. An empty excluded list is filled with the standard one.

**Refused when**

- Another deletion is already queued or running.
- No list to delete has been generated.
- When building the summary table the list to delete is empty.

**Edge cases**

- Saving and submitting fill an empty excluded list first, so in practice a submission with an empty list to delete passes these checks and fails later, when the summary table is built, leaving the record Failed.

**Evidence** [transaction_deletion_record.py L278–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L278-L294) `TransactionDeletionRecord.before_submit`; [transaction_deletion_record.py L166–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L166-L167) `TransactionDeletionRecord.validate`; [transaction_deletion_record.py L884–888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L884-L888) `TransactionDeletionRecord.initialize_doctypes_to_be_deleted_table`

**Tests cited** `TestTransactionDeletionRecord.test_retry_refuses_another_running_deletion`

---

<a id="e-setup-457"></a>

### E-SETUP-457 · Draft save resets deletion progress

`state` · trigger `before_save` · applies to Transaction Deletion Record, Company · confidence high

Saving clears the status and the processing summary and sets every task flag back to Pending.

**Evidence** [transaction_deletion_record.py L304–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L304-L307) `TransactionDeletionRecord.before_save`; [transaction_deletion_record.py L296–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L296-L302) `TransactionDeletionRecord.reset_task_flags`

---

<a id="e-setup-458"></a>

### E-SETUP-458 · Submitting starts and cancelling stops a deletion

`state` · trigger `on_submit, on_cancel` · applies to Transaction Deletion Record, Company · confidence high

Submission sets the status Queued, then Running, marks each listed type as being deleted and starts the first task. Cancelling sets Cancelled and releases those marks; it does not remove jobs already queued.

**Evidence** [transaction_deletion_record.py L309–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L309-L311) `TransactionDeletionRecord.on_submit`; [transaction_deletion_record.py L313–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L313-L315) `TransactionDeletionRecord.on_cancel`; [transaction_deletion_record.py L722–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L722-L726) `TransactionDeletionRecord._start_deletion_tasks`; [transaction_deletion_record.py L313–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L313-L315) `TransactionDeletionRecord.on_cancel`

---

<a id="e-setup-459"></a>

### E-SETUP-459 · Per-type deletion locks in cache

`state` · trigger `deletion start, finish and failure` · applies to Transaction Deletion Record, Company · confidence high

While a deletion runs, each listed type carries a cache mark naming the record that expires after 4 hours. Releasing removes only marks that still name this record.

**Evidence** [transaction_deletion_record.py L317–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L317-L324) `TransactionDeletionRecord._set_deletion_cache`; [transaction_deletion_record.py L326–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L326-L331) `TransactionDeletionRecord._clear_deletion_cache`; [transaction_deletion_record.py L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L23-L23) `<module>`

**Tests cited** `TestTransactionDeletionRecord.test_cache_flag_management`, `TestTransactionDeletionRecord.test_cache_cleanup_preserves_another_deletions_lock`

---

<a id="e-setup-460"></a>

### E-SETUP-460 · Row information of a type to delete

`calculation` · trigger `called-by:deletion list editing and import` · applies to Transaction Deletion Record, Company · confidence high

For a type the non-virtual child table types of its table fields are listed, and documents are counted for the company through the chosen company field, or all documents when no field is chosen.

**Formula**

document_count = count(type, company_field = company) if company_field else count(type)

**Evidence** [transaction_deletion_record.py L342–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L342-L357) `TransactionDeletionRecord._get_child_tables`; [transaction_deletion_record.py L370–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L370-L383) `TransactionDeletionRecord._get_to_delete_row_infos`

---

<a id="e-setup-461"></a>

### E-SETUP-461 · Generating the list to delete: candidate types

`automation` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.TransactionDeletionRecord.generate_to_delete_list` · applies to Transaction Deletion Record, Company · confidence high

The list is rebuilt from all types that have a standard or custom Link field to Company, leaving out the excluded types, protected types, the deletion record itself, child tables and virtual types.

**Evidence** [transaction_deletion_record.py L411–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L411-L442) `TransactionDeletionRecord.generate_to_delete_list`

**Tests cited** `TestTransactionDeletionRecord.test_generate_to_delete_list`, `TestTransactionDeletionRecord.test_named_configuration_doctypes_are_excluded`

---

<a id="e-setup-462"></a>

### E-SETUP-462 · Generated list selects by the field named company only

`automation` · trigger `generate_to_delete_list` · applies to Transaction Deletion Record, Company · confidence high

A candidate is listed only if it has a company link field named `company`; that field selects the rows. Each row records the current document count and child types, the record is saved and the number of rows returned.

**Evidence** [transaction_deletion_record.py L444–469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L444-L469) `TransactionDeletionRecord.generate_to_delete_list`

**Tests cited** `TestTransactionDeletionRecord.test_generated_list_uses_owning_company_for_sales_invoice`

---

<a id="e-setup-463"></a>

### E-SETUP-463 · Details of a type added by hand

`integration` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.TransactionDeletionRecord.populate_doctype_details` · applies to Transaction Deletion Record, Company · confidence high

A System Manager gets child types and document count of an existing type. A child table returns zero with an explanation, an empty name returns nothing, and a failure while counting is logged and reported as an error entry. The count is for the given company, or the record's company when none is given, through the given company field; without a company field all documents of the type are counted.

**Refused when**

- The caller is not a System Manager.
- The type does not exist.

**Evidence** [transaction_deletion_record.py L480–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L480-L508) `TransactionDeletionRecord.populate_doctype_details`; [transaction_deletion_record.js L255–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L255-L264) `<module>`; [transaction_deletion_record.py L370–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L370-L378) `TransactionDeletionRecord._get_to_delete_row_infos`

---

<a id="e-setup-464"></a>

### E-SETUP-464 · Exporting the list to delete

`report` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.export_to_delete_template` · applies to Transaction Deletion Record, Company · confidence high

A System Manager with read permission downloads the list as a CSV with type, company field and child types, named after the company and date. An empty list is refused.

**Refused when**

- The list to delete is empty.
- The caller is not a System Manager or cannot read the record.

**Evidence** [transaction_deletion_record.py L1245–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1245-L1250) `export_to_delete_template`; [transaction_deletion_record.py L512–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L512-L529) `TransactionDeletionRecord.export_to_delete_template_method`

**Tests cited** `TestTransactionDeletionRecord.test_csv_export_import`

---

<a id="e-setup-465"></a>

### E-SETUP-465 · Import rows skipped

`validation` · trigger `import of the list to delete` · applies to Transaction Deletion Record, Company · confidence high

The CSV must have a column `doctype_name`. Blank names are ignored. Protected, excluded, unknown, child table and virtual types are skipped and reported, as are rows naming a company field the type does not have.

**Refused when**

- The CSV lacks the doctype_name column.

**Evidence** [transaction_deletion_record.py L536–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L536-L581) `TransactionDeletionRecord.import_to_delete_template_method`

**Tests cited** `TestTransactionDeletionRecord.test_import_rejects_unknown_company_field`, `TestTransactionDeletionRecord.test_csv_import_tolerates_short_rows`

---

<a id="e-setup-466"></a>

### E-SETUP-466 · Import company field choice and replacement of the list

`defaulting` · trigger `import of the list to delete` · applies to Transaction Deletion Record, Company · confidence high

A valid company field from the file is used; otherwise the field `company` if present, else the first company link, else none. The existing list is replaced and saved only when at least one row is valid. Skipped rows are summarised and counts of imported and skipped rows returned. A file that names no company field takes this fallback even for a type with several company fields. Saving the new list runs the draft checks, so a duplicate row, or a fallback field that those checks refuse, rejects the whole import.

**Refused when**

- The save of the imported list fails the checks of the list to delete, for example a duplicate type and field or an ambiguous company field.
- A second row repeats a type and company field already in the list.

**Evidence** [transaction_deletion_record.py L582–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L582-L624) `TransactionDeletionRecord.import_to_delete_template_method`; [transaction_deletion_record.py L183–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L183-L190) `TransactionDeletionRecord.validate_to_delete_list`; [transaction_deletion_record.py L230–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L230-L235) `TransactionDeletionRecord.validate_to_delete_list`

**Tests cited** `TestTransactionDeletionRecord.test_csv_import_all_skipped_rows_preserves_existing_to_delete_list`, `TestTransactionDeletionRecord.test_custom_company_field_is_used_for_import`

---

<a id="e-setup-467"></a>

### E-SETUP-467 · Queuing a deletion task

`automation` · trigger `deletion job chain` · applies to Transaction Deletion Record, Company · confidence high

A task name that is not one of the six known tasks is silently ignored. A known task is refused while a job of a later task of the same record is already queued. It runs at once, in the same request, when the record processes in a single transaction, and is otherwise queued on the long queue after commit under a job identity made of the record name and the task method.

**Refused when**

- A later task of this record is already running.

**Evidence** [transaction_deletion_record.py L628–646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L628-L646) `TransactionDeletionRecord.enqueue_task`; [transaction_deletion_record.py L680–690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L680-L690) `TransactionDeletionRecord.validate_running_task_for_doc`; [transaction_deletion_record.py L150–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L150-L159) `TransactionDeletionRecord.__init__`; [transaction_deletion_record.py L259–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L259-L260) `TransactionDeletionRecord.generate_job_name_for_task`

---

<a id="e-setup-468"></a>

### E-SETUP-468 · Failure of a deletion task

`state` · trigger `deletion job execution` · applies to Transaction Deletion Record, Company · confidence high

If a task raises in single-transaction mode, the locks are released and the error propagates. Otherwise the transaction is rolled back, the traceback stored in the error log, the status set to Failed and the locks released.

**Refused when**

- The Running check inside a task refuses a record whose status is no longer Running.

**Edge cases**

- A job that was queued before the record was cancelled fails the Running check, and this failure handling then overwrites the status Cancelled with Failed when not in single-transaction mode.

**Evidence** [transaction_deletion_record.py L648–664](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L648-L664) `TransactionDeletionRecord.execute_task`; [transaction_deletion_record.py L693–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L693-L698) `TransactionDeletionRecord.validate_doc_status`

**Tests cited** `TestTransactionDeletionRecord.test_single_transaction_deletion_propagates_failure`

---

<a id="e-setup-469"></a>

### E-SETUP-469 · Tasks only run while the record is Running

`state` · trigger `every deletion task` · applies to Transaction Deletion Record, Company · confidence high

A deletion task may only proceed while the record status is Running.

**Refused when**

- The record is not Running.

**Evidence** [transaction_deletion_record.py L692–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L692-L698) `TransactionDeletionRecord.validate_doc_status`

---

<a id="e-setup-470"></a>

### E-SETUP-470 · Retrying a failed deletion

`state` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.TransactionDeletionRecord.start_deletion_tasks (POST)` · applies to Transaction Deletion Record, Company · confidence high

With write permission, only a submitted record with status Failed can be restarted. The list is validated again, the submit conditions rechecked, the task flags reset and the chain started afresh. The retry is offered as a button on a submitted Failed record. Processed counts already stored on summary rows are not reset.

**Refused when**

- The record is not a submitted Failed deletion.
- The caller lacks write permission.

**Evidence** [transaction_deletion_record.py L702–720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L702-L720) `TransactionDeletionRecord.start_deletion_tasks`; [transaction_deletion_record.py L296–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L296-L302) `TransactionDeletionRecord.reset_task_flags`; [transaction_deletion_record.js L211–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L211-L224) `<module>`

**Tests cited** `TestTransactionDeletionRecord.test_retry_checks_saved_status`, `TestTransactionDeletionRecord.test_failed_deletion_can_be_retried`, `TestTransactionDeletionRecord.test_retry_revalidates_changed_company_fields`

---

<a id="e-setup-471"></a>

### E-SETUP-471 · Clearing notifications during deletion

`automation` · trigger `deletion job chain` · applies to Transaction Deletion Record, Company · confidence high

Notification counts are cleared once while the flag is Pending, then the summary table task is queued.

**Evidence** [transaction_deletion_record.py L666–671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L666-L671) `TransactionDeletionRecord.delete_notifications`

---

<a id="e-setup-472"></a>

### E-SETUP-472 · Rebuilding stock balances after deletion

`calculation` · trigger `deletion job chain` · applies to Transaction Deletion Record, Bin · confidence high

If transaction deletion is not complete the chain is restarted instead. When a stock-related type is listed, each item and warehouse pair of the company's warehouses found in Bin or Stock Ledger Entry has its Bin values and reserved stock recalculated, and a Bin whose stored values are all zero is deleted; otherwise the step is marked Skipped.

**Evidence** [transaction_deletion_record.py L730–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L730-L783) `TransactionDeletionRecord.delete_bins`

**Tests cited** `TestTransactionDeletionRecord.test_full_deletion_clears_bin_values_after_removing_stock`, `TestTransactionDeletionRecord.test_rebuild_bins_preserves_and_releases_stock_reservations`, `TestTransactionDeletionRecord.test_previously_queued_bin_task_does_not_complete_before_transactions`

---

<a id="e-setup-473"></a>

### E-SETUP-473 · Completion of a deletion

`state` · trigger `after the bin step` · applies to Transaction Deletion Record, Company · confidence high

After the bin step the status becomes Completed, the error log is cleared and the locks are released.

**Evidence** [transaction_deletion_record.py L784–786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L784-L786) `TransactionDeletionRecord.delete_bins`

---

<a id="e-setup-474"></a>

### E-SETUP-474 · Removing addresses and contacts of leads

`automation` · trigger `deletion job chain` · applies to Transaction Deletion Record, Lead, Address, Contact, Customer · confidence high

Only when Lead is on the list: for the company's leads, addresses and contacts are processed and the lead reference of customers from those leads is cleared. Otherwise the step is Skipped. The company value reset follows.

**Evidence** [transaction_deletion_record.py L790–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L790-L806) `TransactionDeletionRecord.delete_lead_addresses`

**Tests cited** `TestTransactionDeletionRecord.test_lead_contacts_preserve_other_company_links`

---

<a id="e-setup-475"></a>

### E-SETUP-475 · Shared lead records are preserved

`validation` · trigger `called-by:lead cleanup` · applies to Address, Contact, Lead · confidence high

An address or contact is deleted only if all its links are to leads being removed; records linked elsewhere survive. Deleted records also lose history, communications, comments, references, attachments links and child rows. Links to the removed leads are deleted in all cases.

**Evidence** [transaction_deletion_record.py L809–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L809-L849) `TransactionDeletionRecord.delete_lead_linked_records`

**Tests cited** `TestTransactionDeletionRecord.test_keeps_address_shared_with_other_company_lead`, `TestTransactionDeletionRecord.test_address_cleanup_does_not_remove_same_named_contact_links`

---

<a id="e-setup-476"></a>

### E-SETUP-476 · Company sales history reset

`automation` · trigger `deletion job chain` · applies to Transaction Deletion Record, Company · confidence high

If any of Sales Order, Sales Invoice, Quotation or Delivery Note is listed, the company's total monthly sales is set to 0 and the monthly sales history and annual transaction history are emptied; otherwise the step is Skipped.

**Evidence** [transaction_deletion_record.py L851–877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L851-L877) `TransactionDeletionRecord.reset_company_values`

**Tests cited** `TestTransactionDeletionRecord.test_deletion_resets_company_transaction_history`

---

<a id="e-setup-477"></a>

### E-SETUP-477 · Building the processing summary

`state` · trigger `deletion job chain` · applies to Transaction Deletion Record, Company · confidence high

While Pending, the list to delete must not be empty. Each listed type with at least one matching document gets a summary row unless it is a child type; an existing row is set back to not done. The delete step is then queued. A listed type with no matching document gets no summary row, so its row in the list is never marked deleted.

**Refused when**

- The list to delete is empty.

**Evidence** [transaction_deletion_record.py L879–915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L879-L915) `TransactionDeletionRecord.initialize_doctypes_to_be_deleted_table`; [transaction_deletion_record.py L1050–1056](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1050-L1056) `TransactionDeletionRecord.populate_doctypes_table`; [transaction_deletion_record.py L1027–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1027-L1028) `TransactionDeletionRecord.get_all_child_doctypes`

**Tests cited** `TestTransactionDeletionRecord.test_retry_rechecks_completed_and_previously_empty_doctypes`

---

<a id="e-setup-478"></a>

### E-SETUP-478 · Protected types are refused again during deletion

`permission` · trigger `deletion job` · applies to Transaction Deletion Record, Company · confidence high

Before deleting, every unfinished summary type other than the record itself is checked against the protected list; a match is logged and stops the job.

**Refused when**

- A protected type appears in the summary.

**Evidence** [transaction_deletion_record.py L918–932](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L918-L932) `TransactionDeletionRecord.delete_company_transactions`

---

<a id="e-setup-479"></a>

### E-SETUP-479 · Batch deletion of company documents

`automation` · trigger `deletion job` · applies to Transaction Deletion Record, Company · confidence high

Each run takes, for every unfinished type, the next batch of documents (by name, filtered by the company field when stored), removes their history, communications, comments, references, attachment links and child rows, deletes the rows directly without document hooks, recalculates affected batches and adds to the processed count. A type with none left is marked done and its list row marked deleted. When the summary row carries no company field, all documents of the type are deleted, whatever company they belong to.

**Evidence** [transaction_deletion_record.py L934–991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L934-L991) `TransactionDeletionRecord.delete_company_transactions`; [transaction_deletion_record.py L1030–1031](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1030-L1031) `TransactionDeletionRecord.get_number_of_docs_linked_with_specified_company`; [transaction_deletion_record.py L1064–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1064-L1065) `TransactionDeletionRecord.delete_docs_linked_with_specified_company`; [transaction_deletion_record.py L953–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L953-L959) `TransactionDeletionRecord.delete_company_transactions`

**Tests cited** `TestTransactionDeletionRecord.test_deletion_is_successful`, `TestTransactionDeletionRecord.test_intercompany_invoice_children_and_ledgers_survive`, `TestTransactionDeletionRecord.test_deletion_removes_ancillary_references_only_for_deleted_documents`

---

<a id="e-setup-480"></a>

### E-SETUP-480 · Continuing until all types are done

`state` · trigger `deletion job` · applies to Transaction Deletion Record, Company · confidence high

While any summary row is not done the delete task is queued again; then transaction deletion is marked Completed, the bin step set Pending and queued.

**Evidence** [transaction_deletion_record.py L993–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L993-L1003) `TransactionDeletionRecord.delete_company_transactions`

---

<a id="e-setup-481"></a>

### E-SETUP-481 · Ignored types of a record and company fields

`data-model` · trigger `no caller found in the deletion flow` · applies to Transaction Deletion Record, Company · confidence medium

Helpers list all single and virtual types plus the record's excluded types, the company link fields of other types, the child types and the first company link field of a type.

**Evidence** [transaction_deletion_record.py L1005–1012](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1005-L1012) `TransactionDeletionRecord.get_doctypes_to_be_ignored_list`; [transaction_deletion_record.py L1015–1025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1015-L1025) `TransactionDeletionRecord.get_doctypes_with_company_field`; [transaction_deletion_record.py L1035–1039](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1035-L1039) `TransactionDeletionRecord.get_company_field`; [transaction_deletion_record.py L385–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L385-L390) `TransactionDeletionRecord._has_company_field`

---

<a id="e-setup-482"></a>

### E-SETUP-482 · Child rows removed with their parents

`automation` · trigger `called-by:deletion and lead cleanup` · applies to Transaction Deletion Record, Company · confidence high

Rows of every child table of a type that belong to the deleted documents are removed.

**Evidence** [transaction_deletion_record.py L1058–1062](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1058-L1062) `TransactionDeletionRecord.delete_child_tables`

---

<a id="e-setup-483"></a>

### E-SETUP-483 · Batches affected by ledger deletion

`calculation` · trigger `deletion job` · applies to Stock Ledger Entry, Serial and Batch Bundle, Batch · confidence high

For Stock Ledger Entry documents the batches named directly or through their bundles are collected; for Serial and Batch Bundle documents those in the bundles. Other types affect none.

**Evidence** [transaction_deletion_record.py L1069–1091](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1069-L1091) `TransactionDeletionRecord.get_affected_batches`

---

<a id="e-setup-484"></a>

### E-SETUP-484 · Recalculating batch quantity

`calculation` · trigger `deletion job` · applies to Batch, Stock Ledger Entry · confidence high

Each affected batch is set to the sum of actual quantity of non-cancelled ledger entries without a bundle plus the bundle entry quantities joined to non-cancelled ledger entries, 0 when none remain, without changing the modified time.

**Formula**

batch_qty = sum(sle.actual_qty, no bundle, not cancelled) + sum(bundle entry qty, sle not cancelled)

**Evidence** [transaction_deletion_record.py L1094–1125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1094-L1125) `TransactionDeletionRecord.recalculate_batch_quantities`

**Tests cited** `TestTransactionDeletionRecord.test_deletion_recalculates_shared_batch_quantity`, `TestTransactionDeletionRecord.test_partial_ledger_deletion_recalculates_disabled_shared_batch`

---

<a id="e-setup-485"></a>

### E-SETUP-485 · References removed for deleted documents

`automation` · trigger `deletion job` · applies to Transaction Deletion Record, Company · confidence high

To-dos, document shares, tags, follows, notification log entries, version history and comments of the deleted documents are removed, and their communications deleted in batches.

**Evidence** [transaction_deletion_record.py L1128–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1128-L1135) `TransactionDeletionRecord.delete_document_references`; [transaction_deletion_record.py L1138–1141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1138-L1141) `TransactionDeletionRecord.delete_version_log`; [transaction_deletion_record.py L1144–1154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1144-L1154) `TransactionDeletionRecord.delete_communications`; [transaction_deletion_record.py L1157–1161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1157-L1161) `TransactionDeletionRecord.delete_comments`

---

<a id="e-setup-486"></a>

### E-SETUP-486 · Attachments are detached, not deleted

`automation` · trigger `deletion job` · applies to Transaction Deletion Record, File · confidence high

Files attached to deleted documents are detached and moved to a review folder under Home, and a note with the folder is added to the record.

**Evidence** [transaction_deletion_record.py L1164–1187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1164-L1187) `TransactionDeletionRecord.unlink_attachments`

**Tests cited** `TestTransactionDeletionRecord.test_detached_attachments_have_a_review_folder_and_shared_files_survive`

---

<a id="e-setup-487"></a>

### E-SETUP-487 · Standard exclusions from deletion

`data-model` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.get_doctypes_to_be_ignored` · applies to Transaction Deletion Record, Account, Cost Center, Warehouse, Customer, Supplier, Employee · confidence high

A new deletion record excludes by default: Account, Cost Center, Cost Center Allocation, Warehouse, Bin, Budget, Party Account, Employee, Sales Taxes and Charges Template, Purchase Taxes and Charges Template, POS Profile, BOM, Company, Bank Account, Item Tax Template, Mode of Payment, Mode of Payment Account, Item Default, Customer, Supplier, Department, Accounting Dimension Filter, Accounting Period, Asset Maintenance Team, Authorization Rule, Bank Transaction Rule, Communication, Dunning Type, Email Account, Email Digest, Journal Entry Template, Loyalty Program, Payment Gateway Account, Plant Floor, Pricing Rule, Project, Promotional Scheme, Putaway Rule, Shareholder, Shipping Rule, South Africa VAT Settings, Tax Rule, UAE VAT Settings and Vehicle. Applications may add types through the hook `company_data_to_be_ignored`.

**Evidence** [transaction_deletion_record.py L1191–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1191-L1241) `get_doctypes_to_be_ignored`

**Tests cited** `TestTransactionDeletionRecord.test_configuration_and_submitted_cost_center_allocation_survive`, `TestTransactionDeletionRecord.test_company_project_survives_transaction_deletion`

---

<a id="e-setup-488"></a>

### E-SETUP-488 · Deletion record form: submitting

`validation` · trigger `client` · applies to Transaction Deletion Record · confidence high

On a saved draft the form's submit button refuses when the list to delete is empty. Otherwise it asks for confirmation, warning that deletion cannot be undone, that types with a company field lose only the company's records, that types without one are cleared entirely, and that a backup should be made; only on confirmation is the record submitted. The list-required check on this button exists in the browser. Deletion starts on submission.

**Refused when**

- The list to delete is empty when submit is pressed.

**Evidence** [transaction_deletion_record.js L67–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L67-L110) `<module>`; [transaction_deletion_record.js L68–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L68-L111) `<module>`

---

<a id="e-setup-489"></a>

### E-SETUP-489 · Deletion record form: choosing types

`defaulting` · trigger `client` · applies to Transaction Deletion Record · confidence high

On a draft the form loads the protected types and, when the excluded table is empty, fills it with the standard exclusions. The type picker of the list to delete leaves out the record type itself, protected types, excluded types, child tables and virtual types. Choosing a type fills its company field when it has exactly one and none is set, shows the available fields when it has several, and fills the child types and document count. Choosing a company field that another row of the same type already has clears the field with a message; otherwise the count is recalculated.

**Refused when**

- The chosen company field duplicates another row of the same type.
- The details of a chosen type could not be fetched.

**Edge cases**

- When the server reports an error while fetching the details of a chosen type, the form shows it in a message; a missing child type list is stored as empty text and a missing document count as 0.

**Evidence** [transaction_deletion_record.js L8–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L8-L36) `<module>`; [transaction_deletion_record.js L40–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L40-L62) `<module>`; [transaction_deletion_record.js L230–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L230-L280) `<module>`; [transaction_deletion_record.js L284–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L284-L323) `<module>`; [transaction_deletion_record.js L326–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L326-L334) `<module>`; [transaction_deletion_record.js L5–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L5-L64) `<module>`; [transaction_deletion_record.js L326–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L326-L335) `<module>`; [transaction_deletion_record.js L229–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L229-L282) `<module>`

---

<a id="e-setup-490"></a>

### E-SETUP-490 · Deletion record form: list actions

`state` · trigger `client` · applies to Transaction Deletion Record · confidence high

A draft offers generating the list, importing a CSV file and, when the list has rows, exporting it and removing rows whose document count is zero or empty. Removing zero rows only changes the form and must be saved; when there are none a message says so. Import accepts only a `.csv` file, which is uploaded to the attachments folder and processed by the server; the form then reports how many types were imported and reloads the record. A submitted record whose status is Failed offers a retry that restarts the deletion tasks.

**Refused when**

- Removal of zero rows is refused with a message when no row has a zero or empty document count.

**Evidence** [transaction_deletion_record.js L113–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L113-L140) `<module>`; [transaction_deletion_record.js L142–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L142-L169) `<module>`; [transaction_deletion_record.js L172–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L172-L189) `<module>`; [transaction_deletion_record.js L113–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L113-L225) `<module>`

---

<a id="e-setup-491"></a>

### E-SETUP-491 · Territory form behaviour

`validation` · trigger `client` · applies to Territory · confidence high

On the form a saved territory without a parent is read only. The parent picker offers group territories other than the record itself, and the distribution picker of a target row only distributions of the row's fiscal year. These restrictions exist in the browser only.

**Evidence** [territory.js L6–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.js#L6-L37) `<module>`; [territory.js L5–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.js#L5-L37) `<module>`

---

<a id="e-setup-492"></a>

### E-SETUP-492 · Company default terms proposed on the transaction form

`defaulting` · trigger `client` · applies to selling transactions, buying transactions · confidence high

On a transaction form with a terms template field that is still empty, the form proposes the company default: the default selling terms for Quotation, Sales Order, Delivery Note and Sales Invoice, and the default buying terms for every other document type. Unlike the server default, this does not check that the template is enabled, applicable or readable, and it does not use the same list of selling types.

**Evidence** [transaction.js L1343–1353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1343-L1353) `<module>`; [terms_and_conditions.py L203–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L203-L213) `get_default_terms`

---

<a id="e-setup-493"></a>

### E-SETUP-493 · Requesting deletion of all transactions of a company

`permission` · trigger `api:erpnext.setup.doctype.company.company.create_transaction_deletion_request` · applies to Company, Transaction Deletion Record · confidence high

The POST-only method requires the System Manager role and delete permission on the company. It refuses if any submitted Transaction Deletion Record, for any company, is Running or Queued. It then inserts a record for the company without permission checks, generates the list of document types to delete, reloads it, submits it and shows a link to it.

**Refused when**

- The caller is not a System Manager.
- The caller lacks delete permission on the company.
- Another deletion is queued or running.

**Evidence** [company.py L1210–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1210-L1235) `create_transaction_deletion_request`; [transaction_deletion_record.py L1292–1311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1292-L1311) `is_deletion_doc_running`

---

<a id="e-setup-494"></a>

### E-SETUP-494 · Saving documents of a type under deletion is blocked

`validation` · trigger `validate hook on every document type` · applies to Transaction Deletion Record · confidence high

Every document validation checks the deletion mark of its type and refuses the save while marked. GL Entry, Payment Ledger Entry, Stock Ledger Entry and the protected core types are not checked. The check is wired to the validation event of all documents only, so a cancellation or a deletion of a marked type is not checked by it.

**Refused when**

- A running deletion covers this document type.

**Evidence** [transaction_deletion_record.py L1314–1332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1314-L1332) `check_for_running_deletion_job`; [transaction_deletion_record.py L15–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L15-L21) `<module>`; [hooks.py L427–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L427-L436) `<module>`; [hooks.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L429-L435) `<module>`

**Tests cited** `TestTransactionDeletionRecord.test_check_for_running_deletion_blocks_save`, `TestTransactionDeletionRecord.test_check_for_running_deletion_allows_save_when_no_flag`

---

<a id="e-setup-495"></a>

### E-SETUP-495 · Uploaded import file checks

`validation` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.process_import_template` · applies to Transaction Deletion Record, Company · confidence high

Import needs write permission on the record. The file address must be given without parent references, the file must exist, be attached to this very record, have a csv extension and be present on the server.

**Refused when**

- The file address is invalid.
- The file record is not found.
- The file belongs to another document.
- The file is not a CSV.
- The file is missing on the server.

**Evidence** [transaction_deletion_record.py L1258–1287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1258-L1287) `process_import_template`

---

<a id="e-setup-496"></a>

### E-SETUP-496 · Company deletion guard while a deletion runs

`validation` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.is_deletion_doc_running` · applies to Transaction Deletion Record, Company · confidence high

If any submitted deletion, for any company, is Queued or Running, the call raises, adding the caller's extra message when one is given; the company argument is ignored. The result is kept for the rest of the request for the same arguments. The company form calls it before it starts asking for confirmation of a deletion.

**Refused when**

- A deletion is already in progress.

**Evidence** [transaction_deletion_record.py L1292–1311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1292-L1311) `is_deletion_doc_running`; [company.py L1215–1220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1215-L1220) `create_transaction_deletion_request`; [transaction_deletion_record.py L1290–1292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1290-L1292) `<module>`; [company.js L209–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L209-L218) `<module>`

---

<a id="e-setup-497"></a>

### E-SETUP-497 · Disabled units of measure cannot be used

`validation` · trigger `called-by: Item.validate_uom, validate_uom_is_integer and validate_item_stock_uom_is_integer` · applies to UOM, Item · confidence high

The non-empty units used by a document are refused if any of them is not enabled.

**Refused when**

- A used unit of measure is disabled.

**Evidence** [uom.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L10-L17) `validate_uoms_are_enabled`; [transaction_base.py L786–786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L786-L786) `validate_uom_is_integer`; [item.py L1154–1154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1154-L1154) `Item.validate_uom`; [transaction_base.py L815–815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L815-L815) `validate_item_stock_uom_is_integer`

---

<a id="e-setup-498"></a>

### E-SETUP-498 · Merging units is refused when an item uses both

`validation` · trigger `before_rename with merge` · applies to UOM, Item · confidence high

Merging one unit of measure into another is refused if any item has conversion rows for both.

**Refused when**

- An item uses both units.

**Evidence** [uom.py L38–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L38-L55) `UOM.before_rename`

**Tests cited** `TestUOM.test_merge_refuses_duplicate_item_conversion_uom`

---

<a id="e-setup-499"></a>

### E-SETUP-499 · Unit conversion factor checks

`validation` · trigger `validate` · applies to UOM Conversion Factor · confidence high

The value must be greater than zero, the two units must differ, and within a category there may be only one factor for a pair of units in either direction.

**Refused when**

- The value is not positive.
- Source and target unit are the same.
- A factor for this pair already exists.

**Evidence** [uom_conversion_factor.py L26–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom_conversion_factor/uom_conversion_factor.py#L26-L47) `UOMConversionFactor.validate`

**Tests cited** `TestUOMConversionFactor.test_rejects_non_positive_value`, `TestUOMConversionFactor.test_rejects_direct_and_inverse_duplicates`

---

<a id="e-setup-500"></a>

### E-SETUP-500 · Vehicle date checks

`validation` · trigger `validate` · applies to Vehicle · confidence high

When both insurance dates are filled the start may not be after the end. The last carbon check date may not be in the future.

**Refused when**

- The insurance start date is after the end date.
- The carbon check date is in the future.

**Edge cases**

- An empty last carbon check date is read as today and passes.

**Evidence** [vehicle.py L42–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.py#L42-L46) `Vehicle.validate`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

**Tests cited** `TestVehicle.test_incomplete_insurance_dates_are_valid`

---

<a id="e-setup-501"></a>

### E-SETUP-501 · Vehicle dashboard links

`data-model` · trigger `client: vehicle dashboard` · applies to Vehicle, Delivery Trip, Vehicle Log · confidence high

The dashboard links Delivery Trips through their vehicle field, and also Vehicle Log by licence plate when that type is installed.

**Evidence** [vehicle_dashboard.py L7–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle_dashboard.py#L7-L16) `get_data`

**Tests cited** `TestVehicle.test_dashboard_excludes_vehicle_log_without_doctype`

---

<a id="e-setup-502"></a>

### E-SETUP-502 · Post-installation setup sequence

`automation` · trigger `after_install hook` · applies to Role, Company · confidence high

Installation creates the Analytics role if missing, sets single-type defaults and repost types, adds custom fields and permissions, gives Administrator all roles, seeds success actions, delivery terms, role profiles, session default, navbar items, app name, portal roles, default operation, pegged currencies, print formats and letterheads, applies field visibility and commits.

**Evidence** [install.py L21–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L21-L46) `after_install`; [hooks.py L106–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L106-L106) `<module>`

---

<a id="e-setup-503"></a>

### E-SETUP-503 · Default manufacturing operation

`defaulting` · trigger `after_install` · applies to Operation · confidence high

An operation named Assembly is created if missing, without mandatory checks.

**Evidence** [install.py L49–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L49-L54) `make_default_operations`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-504"></a>

### E-SETUP-504 · Applying field defaults to settings records

`defaulting` · trigger `after_install` · applies to Accounts Settings, Print Settings, Buying Settings, Selling Settings, Stock Settings, Currency Exchange Settings · confidence high

For Accounts, Print, Buying, Selling and Stock Settings every standard field of the settings type is overwritten with its declared default and the record is saved, ignoring mandatory fields. A field without a declared default is therefore set to empty. A validation error skips saving that settings record. The exchange rate service is then set up.

**Evidence** [install.py L57–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L57-L80) `set_single_defaults`

---

<a id="e-setup-505"></a>

### E-SETUP-505 · Initial exchange rate provider and repost types

`defaulting` · trigger `after_install; patch update_exchange_rate_settings (provider only)` · applies to Currency Exchange Settings, Accounts Settings · confidence high

The exchange rate provider is set to frankfurter.dev - v2, ignoring a validation error. Each type in the hook `repost_allowed_doctypes` (sales and purchase invoice, journal and payment entry, purchase receipt) is added to the allowed repost types.

**Evidence** [install.py L90–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L90-L96) `setup_currency_exchange`; [install.py L83–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L83-L87) `setup_repost_defaults`; [hooks.py L804–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L804-L810) `<module>`; [update_exchange_rate_settings.py L3–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v13_0/update_exchange_rate_settings.py#L3-L8) `<module>`

---

<a id="e-setup-506"></a>

### E-SETUP-506 · Custom fields added at installation

`data-model` · trigger `after_install` · applies to Print Settings, UTM Campaign, Address, Contact, Email Account, Communication · confidence high

Print Settings gets compact item print (default on), unit after quantity and zero tax printing; UTM Campaign a CRM campaign link; Address a tax category and an own-company flag at permission level 1; Contact a billing flag; Email Account and Communication a company link, the latter read-only and fetched from the email account.

**Evidence** [install.py L99–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L99-L126) `create_print_setting_custom_fields`; [install.py L129–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L129-L142) `create_marketing_campaign_custom_fields`; [install.py L145–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L145-L174) `create_address_and_contact_custom_fields`; [install.py L202–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L202-L225) `create_custom_company_links`

---

<a id="e-setup-507"></a>

### E-SETUP-507 · Who may mark an address as the company's own

`permission` · trigger `after_install; patch restrict_company_address_flag` · applies to Address · confidence high

Read access for Accounts Manager is granted first when appropriate, then System Manager and Accounts Manager receive level 1 write on Address.

**Evidence** [install.py L177–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L177-L185) `setup_company_address_permissions`; [restrict_company_address_flag.py L3–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v16_0/restrict_company_address_flag.py#L3-L10) `<module>`

---

<a id="e-setup-508"></a>

### E-SETUP-508 · Granting Accounts Manager read access to addresses

`permission` · trigger `called-by:company address permission setup` · applies to Address, Permission Log · confidence high

Nothing is done when the role does not exist, or when the site already has a rule for it on Address or the permission history shows one was changed or removed. Otherwise read is added without export.

**Evidence** [install.py L461–478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L461-L478) `grant_address_read_to_accounts_manager`

---

<a id="e-setup-509"></a>

### E-SETUP-509 · Roles the site has changed or removed

`calculation` · trigger `called-by:address permission grant` · applies to Permission Log · confidence high

The permission history of custom rules for a type with status Updated or Removed is read, and the role is taken from either side of each change, or from the referenced rule when the change names none.

**Evidence** [install.py L481–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L481-L511) `get_changed_roles`

---

<a id="e-setup-511"></a>

### E-SETUP-511 · Session default, navbar, app name and portal roles

`defaulting` · trigger `after_install` · applies to Session Default Settings, Navbar Settings, System Settings, Role · confidence high

Company is added to the session defaults; documentation, forum, school and issue links are placed before the existing help menu items unless already present by label; the application name is set to ERPNext; and the roles Customer and Supplier lose desk access. The existing help items are written back with only their label, type, route, action, standard flag and hidden flag.

**Evidence** [install.py L228–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L228-L231) `add_company_to_session_defaults`; [install.py L234–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L234-L284) `add_standard_navbar_items`; [install.py L287–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L287-L288) `add_app_name`; [install.py L291–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L291-L294) `update_roles`; [install.py L271–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L271-L282) `add_standard_navbar_items`

---
