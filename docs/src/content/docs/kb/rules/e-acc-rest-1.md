---
title: "E-ACC-REST: rules 001 to 122"
description: "Rule catalogue for Remaining accounting documents and helpers, part 1 of 1."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 1 for [Remaining accounting documents and helpers](/kb/accounting/e-acc-rest/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-rest-001"></a>

### E-ACC-REST-001 · Protect the company address flag before validation

`permission` · trigger `validate` · applies to Address · confidence high

ERPNext extends Address and installs the company flag (`is_your_company_address`) as an initially unchecked field at permission level 1. Setup grants write access there to System Manager and Accounts Manager. Before the controller sees a save, the framework restores an unauthorized change from the new document defaults on insert or the previous document on update. It determines writable levels from current roles and permission rows.

**Conditions**

- The user lacks write permission at the field level.
- The user is not Administrator, installation is inactive, `ignore_permissions` is off and the field is absent from `ignore_permlevel_for_fields`.

**Edge cases**

- The link check has its own exemptions in [E-ACC-REST-003](/kb/rules/e-acc-rest-1/#e-acc-rest-003).

**Evidence** [hooks.py L93–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L93-L93) `<module>`; [address.py L35–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L35-L39) `ERPNextAddress.update_company_address`; [install.py L156–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L156-L163) `create_address_and_contact_custom_fields`; [install.py L177–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L177-L185) `setup_company_address_permissions`; [document.py L731–739](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L731-L739) `Document.insert`; [document.py L842–846](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L842-L846) `Document._save`; [document.py L1315–1327](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1315-L1327) `Document.validate_higher_perm_levels`; [document.py L1340–1354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1340-L1354) `Document.get_permlevel_access`; [document.py L3653–3697](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3653-L3697) `Document.reset_values_if_no_permlevel_access`

**Tests cited** `TestERPNextAddress.test_sales_user_cannot_mark_company_address`, `TestERPNextAddress.test_accounts_manager_can_mark_company_address`, `TestERPNextAddress.test_sales_user_can_edit_existing_company_address`

---

<a id="e-acc-rest-002"></a>

### E-ACC-REST-002 · Require a company reference before inferring ownership

`validation` · trigger `validate` · applies to Address · confidence high

Address first checks the current flag (`is_your_company_address`). A marked address must already contain a row in `links` whose `link_doctype` is Company. An unmarked address passes this check even with no links. After successful reference validation it evaluates company ownership and then runs inherited validation if available.

**Conditions**

- The effective company flag is set and there is no Company link.

**Refused when**

- A marked address without a Company row is refused with instructions to add the missing company reference.

**Evidence** [hooks.py L93–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L93-L93) `<module>`; [address.py L14–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L14-L19) `ERPNextAddress.validate`; [address.py L54–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L54-L63) `ERPNextAddress.validate_reference`; [address.py L75–79](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L75-L79) `Address.validate`

**Tests cited** `TestERPNextAddress.test_sales_user_cannot_remove_company_link_of_company_address`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-003"></a>

### E-ACC-REST-003 · Compare company membership and infer ownership

`permission` · trigger `validate` · applies to Address · confidence high

After the reference check, collect distinct `link_name` values for Company rows only. An empty set leaves the flag unchanged. With any such links, require a user lacking write access to `is_your_company_address` to preserve exactly the stored set, unless the user is Administrator or `ignore_permissions` is set. Compare against an empty set on insert and the latest pre-save image on update. Every accepted nonempty set forces the flag to 1.

**Conditions**

- The incoming Company set is nonempty.
- The comparison applies only without permission bypass, outside Administrator and without field-level write access.

**Refused when**

- If the restricted user's set differs, deny permission to associate this address with a company.

**Edge cases**

- Reordering, duplicates and links of other types do not change this set. Removing all links from a still-marked address fails [E-ACC-REST-002](/kb/rules/e-acc-rest-1/#e-acc-rest-002) first.

**Porting notes**

- The framework reuses the saved image or loads it with a database update lock.

**Evidence** [address.py L14–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L14-L19) `ERPNextAddress.validate`; [address.py L28–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L28-L48) `ERPNextAddress.update_company_address`; [address.py L51–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L51-L52) `ERPNextAddress.get_company_links`; [document.py L1340–1354](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1340-L1354) `Document.has_permlevel_access_to`; [document.py L644–648](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L644-L648) `Document.get_latest`; [document.py L1765–1775](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1765-L1775) `Document.load_doc_before_save`

**Tests cited** `TestERPNextAddress.test_sales_user_cannot_mark_company_address`, `TestERPNextAddress.test_accounts_manager_can_mark_company_address`, `TestERPNextAddress.test_sales_user_can_edit_existing_company_address`, `TestERPNextAddress.test_sales_user_cannot_change_company_links_of_company_address`, `TestERPNextAddress.test_sales_user_cannot_remove_company_link_of_company_address`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-004"></a>

### E-ACC-REST-004 · Suppress owner links on company addresses

`defaulting` · trigger `called-by:Address.validate` · applies to Address · confidence high

An address marked `is_your_company_address` returns immediately without owner linking. Otherwise the base method considers only an empty `links` collection. It skips Guest and Administrator owners, looks up cached User email for other owners (session user if absent), and requires an email. From all Contacts with matching `email_id`, it loads the first by descending creation and appends every link's `link_doctype` and `link_name`. It returns true on finding the contact, even with no links, and false for other base-method exits.

**Conditions**

- The company flag is clear, there are no links, the owner is not a standard user and an email matches a Contact.

**Porting notes**

- Contact retrieval bypasses list permissions. Ownership inference occurs before these inherited links are added.

**Evidence** [address.py L21–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L21-L26) `ERPNextAddress.link_address`; [address.py L75–90](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L75-L90) `Address.link_address`; [address.py L240–249](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L240-L249) `get_user_contacts`; [__init__.py L79–79](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L79-L79) `<module>`; [__init__.py L82–90](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L82-L90) `get_email_address`; [contact.json L411–412](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/contact/contact.json#L411-L412) `<module>`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`; [query.py L1336–1340](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1340) `Engine.apply_order_by`; [query.py L1345–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1345-L1369) `Engine._apply_default_order_by`; [utils.py L114–131](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L131) `get_doctype_sort_info`

---

<a id="e-acc-rest-005"></a>

### E-ACC-REST-005 · Clear earlier preferred addresses

`state` · trigger `validate` · applies to Address · confidence high

Inherited validation considers primary (`is_primary_address`) then shipping (`is_shipping_address`) preference. For each enabled flag and each link, find stored addresses joined by Dynamic Link parent name with that link type and name, the same flag equal to 1 and `disabled` zero or null. Clear the flag directly on the first match only. No match or an unset preference causes no write.

**Conditions**

- Inherited validation runs after owner linking and the corresponding preference is truthy for a linked address.

**Edge cases**

- The query specifies neither ordering nor a limit and does not exclude the current address or require a specific parent type.
- Only one stored address is cleared per flag and link. Because the address being saved is not excluded, a resave of an already preferred address can select its own stored row; that row is cleared and then written again by the save, while another preferred address for the same record keeps its flag.

**Evidence** [address.py L14–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L14-L19) `ERPNextAddress.validate`; [address.py L75–79](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L75-L79) `Address.validate`; [address.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L92-L101) `Address.validate_preferred_address`; [address.py L120–139](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L120-L139) `get_preferred_address`; [address.py L368–369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L368-L369) `update_preferred_address`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-006"></a>

### E-ACC-REST-006 · Refresh link titles and collapse duplicates

`state` · trigger `validate` · applies to Address · confidence high

After preference processing, inherited validation loads each linked record. If its title field value (empty string if missing) differs from `link_title`, set that title or fall back to `link_name`. If any pair of `link_doctype` and `link_name` repeats, rebuild the entire collection from first occurrences in encounter order with only those two attributes. Otherwise preserve the existing rows.

**Conditions**

- Title changes require a differing title. Rebuilding requires a repeated pair.

**Edge cases**

- Rebuilding drops the newly assigned title values.

**Evidence** [address.py L14–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L14-L19) `ERPNextAddress.validate`; [address.py L75–79](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L75-L79) `Address.validate`; [address_and_contact.py L197–204](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/address_and_contact.py#L197-L204) `set_link_title`; [document.py L1011–1013](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1011-L1013) `Document.get_title`; [dynamic_link.py L32–44](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/dynamic_link/dynamic_link.py#L32-L44) `deduplicate_dynamic_links`

---

<a id="e-acc-rest-007"></a>

### E-ACC-REST-007 · Refresh every customer using the address

`state` · trigger `on_update` · applies to Address · confidence high

Run the inherited update handler if present. Render the address dictionary once using its country’s Address Template or the default (`is_default` equal to 1) with restricted template globals. Fetch all Customer names whose `customer_primary_address` equals this address name without a permission filter. Write the same rendered display to each `primary_address` directly, preserving modification timestamps.

**Conditions**

- The address update succeeds. Each customer write requires an exact primary address reference.

**Refused when**

- If neither a country template nor a default exists, rendering stops and asks for a default Address Template.
- A template syntax error stops display generation and identifies the faulty Address Template.

**Edge cases**

- Rendering precedes the lookup even if no customer references this address.

**Evidence** [address.py L65–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L65-L80) `ERPNextAddress.on_update`; [address.py L163–165](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L163-L165) `get_address_display`; [address.py L168–183](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L168-L183) `render_address`; [address.py L269–277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L269-L277) `get_address_templates`; [address.py L280–290](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L280-L290) `get_default_address_template`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

---

<a id="e-acc-rest-008"></a>

### E-ACC-REST-008 · Normalize address search and validate the company selector

`validation` · trigger `api:erpnext.accounts.custom.address.address_query` · applies to Address · confidence high

Authenticated search first rejects a nonempty `searchfield` containing any character outside Unicode word characters. Coerce `start` and `page_len` to integers, trying integer conversion then truncation via floating point and finally zero. Return an empty list for an unknown document type or any type other than Address. Parse the optional filters as JSON when encoded, copy the result or an empty mapping, then remove `is_your_company_address` for separate handling. Accept null or values equal to 0 or 1 or their single-character string forms.

**Conditions**

- Search-field validation precedes the type check. Company selector validation applies only to Address.

**Refused when**

- A non-word character causes a data error identifying the invalid search field.
- A company selector outside the allowed set stops the lookup as an invalid company filter.

**Evidence** [address.py L83–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L83-L94) `address_query`; [__init__.py L1585–1600](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1585-L1600) `validate_and_sanitize_search_inputs`; [search.py L24–29](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/search.py#L24-L29) `sanitize_searchfield`; [schema.py L9–9](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/schema.py#L9-L9) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [__init__.py L438–445](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L438-L445) `whitelist`

**Tests cited** `TestERPNextAddress.test_address_lookup_preserves_filters_and_permissions`

---

<a id="e-acc-rest-009"></a>

### E-ACC-REST-009 · Search permitted fields and intersect link constraints

`report` · trigger `api:erpnext.accounts.custom.address.address_query` · applies to Address · confidence high

Remove `link_doctype` and `link_name` from the remaining filters. If either value is truthy, require the address name to occur among Dynamic Link parents with `parenttype` Address matching every truthy link value on the same row. Require `disabled` equal to 0, enforce address permissions and all remaining filters, and for a non-null company selector add equality on `is_your_company_address` after integer conversion, even without field read access. Return the permitted search columns in order, applying a substring pattern across them when text is provided.

**Conditions**

- The search passed [E-ACC-REST-008](/kb/rules/e-acc-rest-1/#e-acc-rest-008).
- Link membership requires at least one nonempty link constraint. The company condition requires a non-null selector. Text matching requires truthy `txt`.

**Steps**

1. Collect name, configured title if any, requested search field and trimmed configured search fields (country then state), omitting repeats. Intersect with fields permitted for select-only access or otherwise read access.
2. Combine the retained columns with OR for a LIKE pattern wrapping the input in percent wildcards. Omit that group for empty input.
3. Sort by descending `idx`, descending `creation`, then `name` (implicit descending in the direct query builder). Skip `start` rows and take `page_len` rows, with zero length imposing no effective cap.

**Refused when**

- A negative page size is rejected because the limit must be nonnegative.
- A negative starting position is rejected because the offset must be nonnegative.

**Edge cases**

- The browser callers of this search are described in [E-ACC-REST-108](/kb/rules/e-acc-rest-1/#e-acc-rest-108).

**Porting notes**

- The inner link query uses the permission-bypassing default. The outer query explicitly enables permission checks.

**Evidence** [address.py L96–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L96-L124) `address_query`; [search.py L485–500](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/search.py#L485-L500) `get_std_fields_list`; [__init__.py L219–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L219-L265) `get_permitted_fields`; [address.json L240–242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.json#L240-L242) `<module>`; [query.py L255–280](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L255-L280) `Engine.get_query`; [query.py L342–356](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L342-L356) `Engine.get_query`; [query.py L1472–1491](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1472-L1491) `Engine._validate_order_by`

**Tests cited** `TestERPNextAddress.test_address_lookup_preserves_filters_and_permissions`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-010"></a>

### E-ACC-REST-010 · Resolve and render a company shipping address

`integration` · trigger `api:erpnext.accounts.custom.address.get_shipping_address` · applies to Address, Company · confidence high

Require select permission on the named Company. Retrieve all fields of company-owned addresses (`is_your_company_address` equal to 1) linked by Dynamic Link to that Company without checking address list permissions. With no requested address require `is_shipping_address` equal to 1. With a requested address, restrict by name only if a Dynamic Link has that parent and the company as `link_name`. Use the first match by descending creation, returning its name and restricted-globals rendering using the country template or default. Return no value if none match.

**Conditions**

- Company selection is authorized. The name restriction requires both a truthy address and a matching preliminary link. The shipping flag is required only for a falsy address.

**Refused when**

- Without select access to the specific company, the caller receives a permission failure.
- If neither a country template nor a default exists, rendering stops and asks for a default Address Template.

**Edge cases**

- The preliminary lookup checks neither link type nor parent type. An unlinked nonempty request can therefore return a different company-owned address with no shipping preference. Disabled rows are not explicitly excluded.

**Evidence** [address.py L127–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L127-L150) `get_shipping_address`; [address.json L241–242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.json#L241-L242) `<module>`; [address.py L269–277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L269-L277) `get_address_templates`; [address.py L280–290](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L280-L290) `get_default_address_template`; [__init__.py L438–445](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L438-L445) `whitelist`; [__init__.py L623–638](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L623-L638) `has_permission`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`; [query.py L1336–1340](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1340) `Engine.apply_order_by`; [query.py L1345–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1345-L1369) `Engine._apply_default_order_by`; [utils.py L114–131](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L131) `get_doctype_sort_info`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-011"></a>

### E-ACC-REST-011 · Request the timeline from the dashboard

`defaulting` · trigger `client` · applies to Account Balance Timeline · confidence high

The Account Balance Timeline client registers the chart source method and requires Company and Account links. It initializes `company` from the user's Company default. It supplies no default or company-based link filter for `account`. The Dashboard Chart Source record named Account Balance Timeline marks the source as a time series.

**Evidence** [account_balance_timeline.js L1–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.js#L1-L22) `<module>`; [account_balance_timeline.json L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.json#L4-L12) `<module>`

---

<a id="e-acc-rest-012"></a>

### E-ACC-REST-012 · Route cached, fresh and preview requests

`report` · trigger `api:erpnext.accounts.dashboard_chart_source.account_balance_timeline.account_balance_timeline.get` · applies to Account Balance Timeline · confidence high

The authenticated chart wrapper reads keyword arguments. Resolve `chart_name` to a Dashboard Chart if present, otherwise take the supplied chart. Truthy `no_cache` immediately calls the source with only that chart and the bypass flag, dropping separate filters, dates and name. Otherwise use the parsed chart name alone in the chart-data cache key. Unless integer `refresh` is nonzero, return truthy cached results after decoding and parsing. On refresh or miss invoke the source with the name, filters, dates, interval, timespan and heatmap year (falsy values become null), omitting the chart object.

**Conditions**

- Cache lookup requires a falsy `no_cache` and zero `refresh` after integer conversion. Generation runs on refresh or cache miss.

**Refused when**

- Generation is refused with a message to check the filter values of the named Dashboard Chart when the chart source fails because it tried to iterate a null value. Every other type error propagates unchanged.

**Porting notes**

- No cache write is visible here. A hit skips the source's own permission checks. The cache key omits user, date and filters. Inline preview should use the bypass path.

**Evidence** [account_balance_timeline.py L13–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py#L13-L25) `get`; [dashboard.py L14–36](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dashboard.py#L14-L36) `cache_source`; [dashboard.py L39–66](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dashboard.py#L39-L66) `generate_and_cache_results`; [__init__.py L438–445](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L438-L445) `whitelist`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestAccountBalanceTimeline.test_every_interval_plots_the_whole_timespan`

---

<a id="e-acc-rest-013"></a>

### E-ACC-REST-013 · Record successful chart generation

`automation` · trigger `called-by:generate_and_cache_results` · applies to Account Balance Timeline · confidence high

After successful chart generation on a miss or refresh, enqueue a short-queue job keyed for deduplication by site and chart name. Write the captured current timestamp to `last_synced_on` on Dashboard Chart without updating its modification timestamp. Suppress a database deadlock on that write. Cache hits, bypass calls and read-only requests skip this job.

**Conditions**

- Generation succeeded through the cache path and `read_only` is false.

**Evidence** [account_balance_timeline.py L13–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py#L13-L25) `get`; [dashboard.py L68–77](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dashboard.py#L68-L77) `generate_and_cache_results`; [dashboard.py L80–82](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dashboard.py#L80-L82) `update_last_synced_on`; [dashboard.py L21–34](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dashboard.py#L21-L34) `cache_source`

---

<a id="e-acc-rest-014"></a>

### E-ACC-REST-014 · Resolve chart definition and filter precedence

`report` · trigger `api:erpnext.accounts.dashboard_chart_source.account_balance_timeline.account_balance_timeline.get` · applies to Account Balance Timeline · confidence high

When the source receives `chart_name`, load that Dashboard Chart with read permission. Otherwise parse the inline chart into a mapping. Always take `timespan` and `time_interval` from the chart, ignoring separate values and `heatmap_year`. Select Date Range replaces both incoming dates with chart dates. Use parsed request filters if truthy, otherwise the chart's parsed `filters_json`, without merging.

**Conditions**

- The wrapper invokes the source. Only a truthy chart name causes an explicit chart read check. Only Select Date Range forces both dates.

**Refused when**

- If the named chart cannot be read the permission check stops generation.

**Edge cases**

- Both filter sources being null leaves no mapping for account lookup.
- An inline chart passed without `chart_name` and without `no_cache` is not handed on by the caching wrapper, so the source receives no chart definition and cannot take a timespan or interval from it; inline previews work only on the bypass path.

**Evidence** [account_balance_timeline.py L15–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py#L15-L40) `get`; [data.py L2771–2779](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2771-L2779) `parse_json`; [dashboard.py L17–33](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dashboard.py#L17-L33) `cache_source.wrapper`; [dashboard.py L40–50](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dashboard.py#L40-L50) `generate_and_cache_results`

**Tests cited** `TestAccountBalanceTimeline.test_every_interval_plots_the_whole_timespan`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-015"></a>

### E-ACC-REST-015 · Require an explicit account

`validation` · trigger `api:erpnext.accounts.dashboard_chart_source.account_balance_timeline.account_balance_timeline.get` · applies to Account Balance Timeline · confidence high

Read `account` and `company` from the resolved filters. If the account is missing or falsy, stop even if the company has a default bank account. A supplied account passes this step even without a company.

**Conditions**

- The account is falsy. The company value selects the explanation.

**Refused when**

- If both values are missing, request a company selection.
- If the company is present without an account, request a bank account selection or configuration of the company default.

**Evidence** [account_balance_timeline.py L39–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py#L39-L50) `get`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-016"></a>

### E-ACC-REST-016 · Authorize the selected account

`permission` · trigger `api:erpnext.accounts.dashboard_chart_source.account_balance_timeline.account_balance_timeline.get` · applies to Account Balance Timeline · confidence high

Check existence of the Account and explicitly report a missing account only for a named chart. Otherwise require read permission on the actual account, including document-level restrictions. The source does not require that the chosen account belong to a filter company.

**Conditions**

- An account was supplied. The existence error additionally requires a truthy chart name.

**Refused when**

- An absent account on a named chart stops generation and identifies both the account and chart.
- Without read permission on the selected account, access is denied.

**Evidence** [account_balance_timeline.py L52–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py#L52-L60) `get`; [__init__.py L623–638](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L623-L638) `has_permission`

---

<a id="e-acc-rest-017"></a>

### E-ACC-REST-017 · Supply missing range endpoints

`defaulting` · trigger `api:erpnext.accounts.dashboard_chart_source.account_balance_timeline.account_balance_timeline.get` · applies to Account Balance Timeline · confidence high

Use today's date for a falsy `to_date`. Keep any truthy `from_date` after chart overrides. Otherwise count back from the resolved end using calendar deltas. Last Week subtracts 7 days, Last Month one month, Last Quarter three months, Last Year one year and All Time 50 years. Other timespans leave the date unchanged.

**Conditions**

- The corresponding date is falsy after applying chart overrides.

**Evidence** [account_balance_timeline.py L30–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py#L30-L36) `get`; [account_balance_timeline.py L62–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py#L62-L68) `get`; [dateutils.py L122–134](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dateutils.py#L122-L134) `get_from_date_from_timespan`; [data.py L312–322](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L312-L322) `add_to_date`

**Tests cited** `TestAccountBalanceTimeline.test_every_interval_plots_the_whole_timespan`

---

<a id="e-acc-rest-018"></a>

### E-ACC-REST-018 · Generate successive period endpoints

`calculation` · trigger `called-by:get` · applies to Account Balance Timeline · confidence high

Seed the sequence with the end of the period containing `from_date`. While the latest endpoint precedes `to_date`, advance from that endpoint by one day for Daily, 7 days for Weekly, one month for Monthly, three months for Quarterly or one year for Yearly. Snap each result to the end of its new period. Use calendar month ends, quarter ends in months 3, 6, 9 and 12 and the calendar year end. Weekly ends six days after the configured week starts.

**Conditions**

- The interval must be a recognized period key. Append only while the last date is strictly before the requested end.

**Settings**

- Language `first_day_of_the_week` takes precedence over the system default, falling back to Sunday.

**Edge cases**

- Even a reversed range produces its initial point. The final date may exceed the requested end. An unsupported interval fails period lookup.

**Formula**

Next endpoint = period end of (previous endpoint + interval).

**Evidence** [account_balance_timeline.py L67–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py#L67-L71) `get`; [account_balance_timeline.py L127–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py#L127-L144) `get_dates_from_timegrain`; [dateutils.py L162–171](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dateutils.py#L162-L171) `get_period_ending`; [data.py L312–322](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L312-L322) `add_to_date`; [data.py L97–108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L97-L108) `<module>`; [data.py L522–540](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L522-L540) `get_week_start_offset_days`; [data.py L566–581](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L566-L581) `get_last_day_of_week`; [data.py L600–617](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L600-L617) `get_quarter_ending`; [data.py L630–639](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L630-L639) `get_year_ending`; [locale.py L33–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/locale.py#L33-L52) `get_first_day_of_the_week`

**Tests cited** `TestAccountBalanceTimeline.test_every_interval_plots_the_whole_timespan`

---

<a id="e-acc-rest-019"></a>

### E-ACC-REST-019 · Read all earlier non-closing ledger movements

`report` · trigger `called-by:get` · applies to Account Balance Timeline · confidence high

Read the chosen account's nested-set boundaries. If `rgt` minus `lft` exceeds 1, include all strictly enclosed Account names in descending `lft` order without checking descendant permissions. Always include the account itself. Fetch `posting_date`, `debit` and `credit` for all GL Entry rows on this set strictly before the period end containing `to_date`, excluding Period Closing Voucher by `voucher_type`. Order by posting date ascending.

**Conditions**

- A row must match the account set, pass the exclusive date cutoff and have a different voucher type.

**Edge cases**

- There is no lower bound, company, cancellation, finance book or currency filter. Earlier history enters the first bucket. Entries on the last plotted day are omitted, while entries after a mid-period request can be included.

**Porting notes**

- The full matching history is loaded without a row limit.

**Evidence** [account_balance_timeline.py L67–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py#L67-L74) `get`; [account_balance_timeline.py L111–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py#L111-L124) `get_gl_entries`; [nestedset.py L455–470](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L455-L470) `get_descendants_of`; [dateutils.py L162–171](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dateutils.py#L162-L171) `get_period_ending`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

---

<a id="e-acc-rest-020"></a>

### E-ACC-REST-020 · Assign debit movements to the first eligible date

`calculation` · trigger `called-by:get` · applies to Account Balance Timeline · confidence high

Initialize a zero balance for each date. Starting at the first bucket, advance only while the current posting date is later than the bucket date. Add the entry's debit less credit to that bucket and keep the pointer for the next entry. Equality stays in the current bucket. Empty periods retain zero before accumulation.

**Conditions**

- Dates and entries are supplied in ascending order and each entry fits a bucket.

**Edge cases**

- There is no rounding or currency conversion. The pointer has no out-of-range guard.

**Formula**

Bucket movement = sum of (`debit` − `credit`) assigned to the date.

**Evidence** [account_balance_timeline.py L68–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py#L68-L74) `get`; [account_balance_timeline.py L82–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py#L82-L95) `build_result`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-021"></a>

### E-ACC-REST-021 · Choose sign and cumulative balance by root

`calculation` · trigger `called-by:get` · applies to Account Balance Timeline · confidence high

Use the chosen Account's cached `root_type` for all its buckets. Leave Asset and Expense movements debit-positive and negate all other roots. Then add the previous adjusted balance to each successive bucket only for Asset, Liability and Equity. Expense and other roots retain separate signed movements even for the first bucket containing earlier history.

**Conditions**

- Sign inversion applies outside Asset and Expense. Carry-forward starts after the first bucket and only for Asset, Liability or Equity.

**Formula**

Signed movement = debit less credit for Asset or Expense, credit less debit otherwise. Cumulative balance = prior balance + signed movement.

**Evidence** [account_balance_timeline.py L82–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py#L82-L85) `build_result`; [account_balance_timeline.py L95–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py#L95-L108) `build_result`

---

<a id="e-acc-rest-022"></a>

### E-ACC-REST-022 · Return localized plot labels and one series

`report` · trigger `api:erpnext.accounts.dashboard_chart_source.account_balance_timeline.account_balance_timeline.get` · applies to Account Balance Timeline · confidence high

Format each date from its year-month-day representation using the cached user date format. Normalize lowercase month pairs to uppercase and uppercase year letters to lowercase for locale formatting, replacing language hyphens with underscores. On unknown locale or value errors use numeric month, day and year substitutions. Return ordered `labels` and one entry in `datasets` with the account as `name` and corresponding balances as `values`.

**Settings**

- Language `date_format` falls back to the system default and then `yyyy-mm-dd`.

**Evidence** [account_balance_timeline.py L73–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py#L73-L79) `get`; [data.py L692–697](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L692-L697) `get_user_date_format`; [data.py L711–742](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L711-L742) `format_date`; [locale.py L15–21](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/locale.py#L15-L21) `get_date_format`; [locale.py L42–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/locale.py#L42-L52) `get_locale_value`

**Tests cited** `TestAccountBalanceTimeline.test_every_interval_plots_the_whole_timespan`

---

<a id="e-acc-rest-023"></a>

### E-ACC-REST-023 · Define the closing sheet and amendment reference

`data-model` · trigger `called-by:frappe.new_doc` · applies to Cashier Closing · confidence high

The submittable closing sheet requires a read-only User link (`user`) and both times (`from_time`, `time`). The optional read-only `date` defaults to today. Floating `expense`, `custody`, `returns` and read-only `outstanding_amount` default to zero, with precision 2 specified only for returns. The `payments` table is optional and `net_amount` is read-only. The optional `amended_from` links another Cashier Closing, is read-only, excluded from copies and hidden on print.

**Evidence** [cashier_closing.py L11–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cashier_closing/cashier_closing.py#L11-L36) `<module>`; [cashier_closing.json L8–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cashier_closing/cashier_closing.json#L8-L126) `<module>`

---

<a id="e-acc-rest-024"></a>

### E-ACC-REST-024 · Allocate a closing series number

`naming` · trigger `called-by:set_new_name` · applies to Cashier Closing · confidence high

The read-only series (`naming_series`) defaults to its only option, `POS-CLO-`. Use the document type default if the series is empty, then append a decimal counter padded to at least five digits. Start at one per prefix and increment by one.

**Conditions**

- Normal series naming applies after higher-priority naming rules.

**Refused when**

- If no series remains after default lookup, naming fails and requires a series.

**Porting notes**

- The counter uses a locked read and update or insert, with an atomic upsert on SQLite.

**Evidence** [cashier_closing.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cashier_closing/cashier_closing.py#L29-L29) `<module>`; [cashier_closing.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cashier_closing/cashier_closing.json#L3-L3) `<module>`; [cashier_closing.json L23–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cashier_closing/cashier_closing.json#L23-L33) `<module>`; [naming.py L261–269](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L261-L269) `set_name_by_naming_series`; [naming.py L341–360](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L341-L360) `parse_naming_series`; [naming.py L411–435](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L411-L435) `getseries`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-025"></a>

### E-ACC-REST-025 · Grant closing privileges

`permission` · trigger `called-by:check_permission` · applies to Cashier Closing · confidence high

Only System Manager has a role row on Cashier Closing. It grants create, read, write, delete, submit, report, export, print, email and share, with no cancel or amend grant. The document tracks changes and sorts by descending creation.

**Conditions**

- The standard role grant requires System Manager.

**Evidence** [cashier_closing.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cashier_closing/cashier_closing.py#L11-L11) `<module>`; [cashier_closing.json L126–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cashier_closing/cashier_closing.json#L126-L152) `<module>`

---

<a id="e-acc-rest-026"></a>

### E-ACC-REST-026 · Record payment amounts by mode

`data-model` · trigger `called-by:frappe.new_doc` · applies to Cashier Closing Payments · confidence high

Each Cashier Closing Payments child requires a Mode of Payment link (`mode_of_payment`). The optional floating amount (`amount`) defaults to zero. The row has no independent permission grants or submission step and tracks changes.

**Evidence** [cashier_closing_payments.py L8–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cashier_closing_payments/cashier_closing_payments.py#L8-L24) `<module>`; [cashier_closing_payments.json L7–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cashier_closing_payments/cashier_closing_payments.json#L7-L42) `<module>`

---

<a id="e-acc-rest-027"></a>

### E-ACC-REST-027 · Set the cashier during form setup

`defaulting` · trigger `client` · applies to Cashier Closing · confidence high

During setup, the form assigns the session user to `user` when it compares loosely equal to an empty string or null. This also covers an undefined value. A populated user remains unchanged.

**Conditions**

- The setup handler finds an empty or null-equivalent user.

**Evidence** [cashier_closing.js L4–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cashier_closing/cashier_closing.js#L4-L10) `<module>`

---

<a id="e-acc-rest-028"></a>

### E-ACC-REST-028 · Require increasing shift times

`validation` · trigger `validate` · applies to Cashier Closing · confidence high

On normal save or submission compare `from_time` directly with `time`. Only a strictly earlier start passes. No next-day adjustment is applied for an overnight shift.

**Conditions**

- The framework runs validation without `ignore_validate`. Refusal requires `from_time` greater than or equal to `time`.

**Refused when**

- When the start equals or exceeds the finish, refuse the closing and require an earlier start.

**Evidence** [cashier_closing.py L38–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cashier_closing/cashier_closing.py#L38-L39) `CashierClosing.validate`; [cashier_closing.py L65–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cashier_closing/cashier_closing.py#L65-L67) `CashierClosing.validate_time`; [document.py L1745–1761](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1745-L1761) `Document.run_before_save_methods`

---

<a id="e-acc-rest-029"></a>

### E-ACC-REST-029 · Sum outstanding balances by invoice owner

`calculation` · trigger `before_save` · applies to Cashier Closing · confidence high

Before saving, overwrite `outstanding_amount` with the sum from Sales Invoice for the selected `date` as `posting_date`, `posting_time` between `from_time` and `time` inclusive, and `owner` equal to `user`. Take the first aggregate cell or zero without rows. Strip string commas and convert to floating point without rounding, treating null or conversion failure as zero. This runs before net calculation. The query has no filter on document status or company, so draft and cancelled invoices that match are included.

**Conditions**

- The save action passes validation and `ignore_validate` is false. All three invoice predicates apply.

**Edge cases**

- There is no company, currency, submission, cancellation, return or point-of-sale filter. Submission alone does not run `before_save`.

**Formula**

Outstanding = floating-point sum of matching invoice balances, or zero for no values.

**Evidence** [cashier_closing.py L41–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cashier_closing/cashier_closing.py#L41-L43) `CashierClosing.before_save`; [cashier_closing.py L45–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cashier_closing/cashier_closing.py#L45-L54) `CashierClosing.get_outstanding`; [document.py L1745–1761](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1745-L1761) `Document.run_before_save_methods`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-030"></a>

### E-ACC-REST-030 · Compute net closing amount

`calculation` · trigger `before_save` · applies to Cashier Closing · confidence high

Starting at zero, add `amount` from each row of `payments` in order. Add the newly computed `outstanding_amount`, then `expense`, subtract `custody` and add `returns`. Write the result to `net_amount`. For each payment and adjustment, remove commas from strings and convert to float, using zero for null or conversion failure. The calculation applies no precision rounding or currency conversion.

**Conditions**

- The action is save with validation enabled and outstanding calculation completed.

**Edge cases**

- No rows contribute zero. Negative values retain their sign. Submission does not rerun the save-only calculation.

**Formula**

`net_amount` = sum of payment amounts + `outstanding_amount` + `expense` − `custody` + `returns`.

**Evidence** [cashier_closing.py L41–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cashier_closing/cashier_closing.py#L41-L43) `CashierClosing.before_save`; [cashier_closing.py L56–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cashier_closing/cashier_closing.py#L56-L63) `CashierClosing.make_calculations`; [document.py L1745–1761](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1745-L1761) `Document.run_before_save_methods`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

---

<a id="e-acc-rest-031"></a>

### E-ACC-REST-031 · Bind party links to their role fields

`data-model` · trigger `called-by:frappe.new_doc` · applies to Party Link · confidence high

Party Link requires the DocType link `primary_role`. When populated it displays and requires both the DocType link `secondary_role` and `primary_party`, a dynamic link targeting the primary role. A populated secondary role displays and requires `secondary_party`, dynamically targeting that role. Use `primary_party` as title, track changes and allocate the `ACC-PT-LNK-` prefix with a minimum three-digit counter starting at one.

**Conditions**

- Conditional display and mandatory status follow the corresponding role value. The counter applies under standard naming.

**Evidence** [party_link.py L9–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_link/party_link.py#L9-L22) `<module>`; [party_link.json L3–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_link/party_link.json#L3-L52) `<module>`; [party_link.json L99–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_link/party_link.json#L99-L103) `<module>`; [naming.py L341–360](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L341-L360) `parse_naming_series`; [naming.py L411–435](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L411-L435) `getseries`

---

<a id="e-acc-rest-032"></a>

### E-ACC-REST-032 · Grant party mapping privileges

`permission` · trigger `called-by:check_permission` · applies to Party Link · confidence high

System Manager, Accounts Manager and Accounts User each receive create, read, write, delete, email, export, print, report and share rights over Party Link. There is no submission step. Default ordering is newest creation first.

**Conditions**

- Any of the three configured roles supplies these grants.

**Evidence** [party_link.py L9–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_link/party_link.py#L9-L22) `<module>`; [party_link.json L59–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_link/party_link.json#L59-L103) `<module>`

---

<a id="e-acc-rest-033"></a>

### E-ACC-REST-033 · Restrict role pickers

`defaulting` · trigger `client` · applies to Party Link · confidence high

On refresh the primary role query offers only Customer and Supplier. The secondary role query offers keys of the boot mapping `party_account_types` excluding the current `primary_role`. Non-Guest boot builds this mapping from every Party Type name and its account type, replacing null account types with empty strings. The picker uses the keys regardless of mapped values.

**Conditions**

- The form refresh installs both queries. Exclusion applies to the current primary choice.

**Evidence** [party_link.js L4–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_link/party_link.js#L4-L24) `<module>`; [boot.py L29–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L29-L33) `boot_session`; [boot.py L75–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L75-L76) `boot_session`

---

<a id="e-acc-rest-034"></a>

### E-ACC-REST-034 · Clear invalidated party selections

`state` · trigger `client` · applies to Party Link · confidence high

Changing `primary_role` sets `primary_party` and `secondary_role` to empty strings. The `secondary_role` change handler clears `secondary_party` to an empty string. The primary handler does not itself write the secondary party.

**Conditions**

- Each reset requires its respective role change event.

**Evidence** [party_link.js L26–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_link/party_link.js#L26-L34) `<module>`

---

<a id="e-acc-rest-035"></a>

### E-ACC-REST-035 · Check the primary role first

`validation` · trigger `validate` · applies to Party Link · confidence high

Validate `primary_role` before looking for existing links. Only Customer and Supplier pass the primary role test. This check does not constrain the secondary role.

**Conditions**

- The primary role differs from both allowed values.

**Refused when**

- An absent or unsupported primary role stops validation and the user is asked to choose Customer or Supplier.

**Evidence** [party_link.py L24–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_link/party_link.py#L24-L31) `PartyLink.validate`

---

<a id="e-acc-rest-036"></a>

### E-ACC-REST-036 · Reject the same ordered pair

`validation` · trigger `validate` · applies to Party Link · confidence high

After the primary role passes, the validation reads, without list permission checks, the primary roles of all Party Link records that have the same `primary_party` and `secondary_party` in that order. Any match stops the save. Neither the roles nor the name of the record being saved restricts the search.

**Conditions**

- The role check passed and the ordered pair already occurs.

**Refused when**

- If any pair matches, identify the proposed parties and roles as already associated.

**Edge cases**

- The record being saved is not excluded, so every later save of an already stored Party Link whose parties are unchanged finds itself and is refused.
- The reversed pair is not caught here; [E-ACC-REST-037](/kb/rules/e-acc-rest-1/#e-acc-rest-037) and [E-ACC-REST-038](/kb/rules/e-acc-rest-1/#e-acc-rest-038) cover it.

**Porting notes**

- There is no lock around the duplicate search. Concurrent inserts could both pass.

**Evidence** [party_link.py L33–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_link/party_link.py#L33-L46) `PartyLink.validate`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

---

<a id="e-acc-rest-037"></a>

### E-ACC-REST-037 · Prevent reuse of a primary as secondary

`validation` · trigger `validate` · applies to Party Link · confidence high

Look up all Party Link rows whose `primary_party` equals the proposed `secondary_party`, bypassing list permissions. Compare names without a role or current-record exclusion. If a match exists, report the proposed secondary role and party with the first matching `primary_role` in descending creation order. Otherwise this check passes.

**Conditions**

- The role and ordered pair checks passed. A conflict requires the proposed secondary name on the primary side.

**Refused when**

- A matching primary name prevents saving because the proposed secondary party already participates on the opposite side.

**Evidence** [party_link.py L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_link/party_link.py#L48-L56) `PartyLink.validate`; [party_link.json L99–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_link/party_link.json#L99-L100) `<module>`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`; [query.py L1336–1340](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1340) `Engine.apply_order_by`; [query.py L1345–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1345-L1369) `Engine._apply_default_order_by`; [utils.py L114–131](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L131) `get_doctype_sort_info`

---

<a id="e-acc-rest-038"></a>

### E-ACC-REST-038 · Prevent reuse of a secondary as primary

`validation` · trigger `validate` · applies to Party Link · confidence high

Look up all Party Link rows whose `secondary_party` equals the proposed `primary_party`, bypassing list permissions. Compare names without a role or current-record exclusion. If a match exists, report the proposed primary role and party with the first matching `primary_role` in descending creation order. Otherwise this check passes.

**Conditions**

- The role, ordered pair and proposed secondary checks passed. A conflict requires the proposed primary name on the secondary side.

**Refused when**

- A matching secondary name prevents saving because the proposed primary party already participates on the opposite side.

**Evidence** [party_link.py L58–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_link/party_link.py#L58-L66) `PartyLink.validate`; [party_link.json L99–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_link/party_link.json#L99-L100) `<module>`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`; [query.py L1336–1340](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1340) `Engine.apply_order_by`; [query.py L1345–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1345-L1369) `Engine._apply_default_order_by`; [utils.py L114–131](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L131) `get_doctype_sort_info`

---

<a id="e-acc-rest-039"></a>

### E-ACC-REST-039 · Create a party link with the complementary role

`integration` · trigger `api:erpnext.accounts.doctype.party_link.party_link.create_party_link` · applies to Party Link · confidence high

The authenticated server method creates a new Party Link from `primary_role`, `primary_party` and `secondary_party`. The secondary role is not an argument: it is set to Customer when the primary role is Supplier, and to Supplier for every other primary role value. The record is saved through the normal save, so the permission checks of a save and the validations in [E-ACC-REST-035](/kb/rules/e-acc-rest-1/#e-acc-rest-035) to [E-ACC-REST-038](/kb/rules/e-acc-rest-1/#e-acc-rest-038) apply, and the saved record is returned. The Customer and Supplier forms call this method ([E-ACC-REST-106](/kb/rules/e-acc-rest-1/#e-acc-rest-106)).

**Conditions**

- The caller supplies the three arguments.
- A record is returned only when the save succeeds.

**Edge cases**

- The method does not accept a separate secondary role.
- An unsupported primary role yields a Supplier secondary role and is then rejected by the primary role check on save.

**Evidence** [party_link.py L69–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_link/party_link.py#L69-L79) `create_party_link`; [party_link.py L24–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_link/party_link.py#L24-L31) `PartyLink.validate`

---

<a id="e-acc-rest-040"></a>

### E-ACC-REST-040 · Store Allowed To Transact With rows

`data-model` · trigger `called-by:frappe.new_doc` · applies to Allowed To Transact With · confidence high

Each row requires a Company link (`company`) that ignores user permissions. Customer displays the `companies` table when both `is_internal_customer` and `represents_company` are set. Supplier displays it when `represents_company` is set. The row tracks changes. The child has no independent role grants, naming series or submission step.

**Conditions**

- Parent display depends on the represented company and, for Customer, internal status.

**Evidence** [allowed_to_transact_with.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/allowed_to_transact_with/allowed_to_transact_with.py#L8-L23) `<module>`; [allowed_to_transact_with.json L1–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/allowed_to_transact_with/allowed_to_transact_with.json#L1-L34) `<module>`; [customer.json L288–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L288-L293) `<module>`; [supplier.json L284–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L284-L289) `<module>`

---

<a id="e-acc-rest-041"></a>

### E-ACC-REST-041 · Store Party Account rows

`data-model` · trigger `called-by:frappe.new_doc` · applies to Party Account · confidence high

The `accounts` table on Customer, Supplier and their respective groups stores a required Company link (`company`) ignoring user permissions and optional Account links for the default (`account`) and advance (`advance_account`). The group forms display it only on nonlocal records. The child controller does not require either account. The child has no independent role grants, naming series or submission step.

**Conditions**

- The group display condition requires a false `__islocal` flag.

**Evidence** [party_account.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_account/party_account.py#L8-L25) `<module>`; [party_account.json L1–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_account/party_account.json#L1-L51) `<module>`; [customer.json L413–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L413-L420) `<module>`; [supplier.json L367–373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.json#L367-L373) `<module>`; [customer_group.json L125–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.json#L125-L132) `<module>`; [supplier_group.json L74–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.json#L74-L80) `<module>`

---

<a id="e-acc-rest-042"></a>

### E-ACC-REST-042 · Store Item Wise Tax Detail rows

`data-model` · trigger `called-by:frappe.new_doc` · applies to Item Wise Tax Detail, Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

Each Item Wise Tax Detail row requires the text identifiers `item_row` and `tax_row` and stores an optional decimal `rate` and the optional currency values `amount` and `taxable_amount`, whose currency is declared as the `default_currency` of the Company named by `company`. The table `item_wise_tax_details` is hidden and excluded from copies on Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. It is additionally hidden on print everywhere in that list except Purchase Order, Purchase Receipt and Purchase Invoice. The child controller performs no tax computation and the child has no role grants, naming series or submission step of its own.

**Evidence** [item_wise_tax_detail.py L8–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_wise_tax_detail/item_wise_tax_detail.py#L8-L27) `<module>`; [item_wise_tax_detail.json L1–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_wise_tax_detail/item_wise_tax_detail.json#L1-L63) `<module>`; [quotation.json L1105–1113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.json#L1105-L1113) `<module>`; [sales_order.json L1686–1694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.json#L1686-L1694) `<module>`; [delivery_note.json L1425–1433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1425-L1433) `<module>`; [sales_invoice.json L2220–2228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2220-L2228) `<module>`; [pos_invoice.json L1604–1612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.json#L1604-L1612) `<module>`; [supplier_quotation.json L932–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.json#L932-L940) `<module>`; [purchase_order.json L1289–1296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.json#L1289-L1296) `<module>`; [purchase_receipt.json L1282–1289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1282-L1289) `<module>`; [purchase_invoice.json L1633–1640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1633-L1640) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-043"></a>

### E-ACC-REST-043 · Store Customer Item rows

`data-model` · trigger `called-by:frappe.new_doc` · applies to Customer Item · confidence high

A Promotional Scheme displays this multi-select table when `applicable_for` equals Customer. Each row stores one optional Customer link (`customer`) and tracks changes. Other selections hide the table. The child has no independent role grants, naming series or submission step.

**Conditions**

- The parent selection equals Customer for display.

**Evidence** [customer_item.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/customer_item/customer_item.py#L8-L23) `<module>`; [customer_item.json L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/customer_item/customer_item.json#L1-L32) `<module>`; [promotional_scheme.json L177–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.json#L177-L181) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-044"></a>

### E-ACC-REST-044 · Store Customer Group Item rows

`data-model` · trigger `called-by:frappe.new_doc` · applies to Customer Group Item · confidence high

A Promotional Scheme displays this multi-select table when `applicable_for` equals Customer Group. Each row stores one optional Customer Group link (`customer_group`) and tracks changes. Other selections hide the table. The child has no independent role grants, naming series or submission step.

**Conditions**

- The parent selection equals Customer Group for display.

**Evidence** [customer_group_item.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/customer_group_item/customer_group_item.py#L8-L23) `<module>`; [customer_group_item.json L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/customer_group_item/customer_group_item.json#L1-L32) `<module>`; [promotional_scheme.json L184–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.json#L184-L188) `<module>`

---

<a id="e-acc-rest-045"></a>

### E-ACC-REST-045 · Store Territory Item rows

`data-model` · trigger `called-by:frappe.new_doc` · applies to Territory Item · confidence high

A Promotional Scheme displays this multi-select table when `applicable_for` equals Territory. Each row stores one optional Territory link (`territory`) and tracks changes. Other selections hide the table. The child has no independent role grants, naming series or submission step.

**Conditions**

- The parent selection equals Territory for display.

**Evidence** [territory_item.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/territory_item/territory_item.py#L8-L23) `<module>`; [territory_item.json L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/territory_item/territory_item.json#L1-L32) `<module>`; [promotional_scheme.json L191–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.json#L191-L195) `<module>`

---

<a id="e-acc-rest-046"></a>

### E-ACC-REST-046 · Store Sales Partner Item rows

`data-model` · trigger `called-by:frappe.new_doc` · applies to Sales Partner Item · confidence high

A Promotional Scheme displays this multi-select table when `applicable_for` equals Sales Partner. Each row stores one optional Sales Partner link (`sales_partner`) and tracks changes. Other selections hide the table. The child has no independent role grants, naming series or submission step.

**Conditions**

- The parent selection equals Sales Partner for display.

**Evidence** [sales_partner_item.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_partner_item/sales_partner_item.py#L8-L23) `<module>`; [sales_partner_item.json L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_partner_item/sales_partner_item.json#L1-L32) `<module>`; [promotional_scheme.json L198–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.json#L198-L202) `<module>`

---

<a id="e-acc-rest-047"></a>

### E-ACC-REST-047 · Store Supplier Item rows

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Item · confidence high

A Promotional Scheme displays this multi-select table when `applicable_for` equals Supplier. Each row stores one optional Supplier link (`supplier`) and tracks changes. Other selections hide the table. The child has no independent role grants, naming series or submission step.

**Conditions**

- The parent selection equals Supplier for display.

**Evidence** [supplier_item.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/supplier_item/supplier_item.py#L8-L23) `<module>`; [supplier_item.json L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/supplier_item/supplier_item.json#L1-L32) `<module>`; [promotional_scheme.json L212–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.json#L212-L216) `<module>`

---

<a id="e-acc-rest-048"></a>

### E-ACC-REST-048 · Store Supplier Group Item rows

`data-model` · trigger `called-by:frappe.new_doc` · applies to Supplier Group Item · confidence high

A Promotional Scheme displays this multi-select table when `applicable_for` equals Supplier Group. Each row stores one optional Supplier Group link (`supplier_group`) and tracks changes. Other selections hide the table. The child has no independent role grants, naming series or submission step.

**Conditions**

- The parent selection equals Supplier Group for display.

**Evidence** [supplier_group_item.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/supplier_group_item/supplier_group_item.py#L8-L23) `<module>`; [supplier_group_item.json L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/supplier_group_item/supplier_group_item.json#L1-L32) `<module>`; [promotional_scheme.json L219–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.json#L219-L223) `<module>`

---

<a id="e-acc-rest-049"></a>

### E-ACC-REST-049 · Store PSOA Cost Center rows

`data-model` · trigger `called-by:frappe.new_doc` · applies to PSOA Cost Center · confidence high

The Process Statement Of Accounts multi-select field `cost_center` uses these rows. Each row requires one Cost Center link (`cost_center_name`) and tracks changes. The parent field has no display condition. The child has no independent role grants, naming series or submission step.

**Evidence** [psoa_cost_center.py L8–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/psoa_cost_center/psoa_cost_center.py#L8-L24) `<module>`; [psoa_cost_center.json L1–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/psoa_cost_center/psoa_cost_center.json#L1-L33) `<module>`; [process_statement_of_accounts.json L100–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.json#L100-L105) `<module>`

---

<a id="e-acc-rest-050"></a>

### E-ACC-REST-050 · Store PSOA Project rows

`data-model` · trigger `called-by:frappe.new_doc` · applies to PSOA Project · confidence high

Process Statement Of Accounts displays the `project` multi-select for General Ledger only. A row has one optional Project link (`project_name`) and tracks changes. The child has no independent role grants, naming series or submission step.

**Conditions**

- Display requires `report` equal to General Ledger.

**Evidence** [psoa_project.py L8–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/psoa_project/psoa_project.py#L8-L24) `<module>`; [psoa_project.json L1–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/psoa_project/psoa_project.json#L1-L31) `<module>`; [process_statement_of_accounts.json L107–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.json#L107-L111) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-051"></a>

### E-ACC-REST-051 · Store Transaction Deletion Record Details rows

`data-model` · trigger `called-by:frappe.new_doc` · applies to Transaction Deletion Record Details · confidence high

All summary fields are read-only. Require a DocType link (`doctype_name`) and allow a text field name (`docfield_name`), an integer count (`no_of_docs`) and a checkbox (`done`) defaulting to 0. Rename is enabled. Transaction Deletion Record displays the read-only `doctypes` table, excluded from copies, after draft when the explicit deletion list is empty. The child has no independent role grants, naming series or submission step.

**Conditions**

- The summary appears if `docstatus` exceeds 0 and `doctypes_to_delete` is absent or has zero length.

**Evidence** [transaction_deletion_record_details.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/transaction_deletion_record_details/transaction_deletion_record_details.py#L8-L26) `<module>`; [transaction_deletion_record_details.json L1–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/transaction_deletion_record_details/transaction_deletion_record_details.json#L1-L60) `<module>`; [transaction_deletion_record.json L41–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.json#L41-L47) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-052"></a>

### E-ACC-REST-052 · Store one currency peg table

`data-model` · trigger `called-by:frappe.new_doc` · applies to Pegged Currencies, Pegged Currency Details · confidence high

Pegged Currencies is a singleton with an optional table (`pegged_currency_item`) of Pegged Currency Details. Each child has optional Currency links for `source_currency` and `pegged_against` and an optional text rate (`pegged_exchange_rate`). Both definitions allow rename and neither has a submission step. The child has no permission rows or numeric validation.

**Porting notes**

- The generated parent annotation refers back to Pegged Currencies. Use the child target from the JSON table definition.

**Evidence** [pegged_currencies.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pegged_currencies/pegged_currencies.py#L8-L22) `<module>`; [pegged_currencies.json L1–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pegged_currencies/pegged_currencies.json#L1-L48) `<module>`; [pegged_currency_details.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pegged_currency_details/pegged_currency_details.py#L8-L25) `<module>`; [pegged_currency_details.json L1–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pegged_currency_details/pegged_currency_details.json#L1-L49) `<module>`

---

<a id="e-acc-rest-053"></a>

### E-ACC-REST-053 · Grant peg administration

`permission` · trigger `called-by:check_permission` · applies to Pegged Currencies · confidence high

The sole standard permission row gives System Manager create, delete, email, print, read, share and write rights on the singleton. It does not grant export or report.

**Conditions**

- The configured role is System Manager.

**Evidence** [pegged_currencies.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pegged_currencies/pegged_currencies.py#L8-L22) `<module>`; [pegged_currencies.json L1–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pegged_currencies/pegged_currencies.json#L1-L48) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-054"></a>

### E-ACC-REST-054 · Seed missing dollar pegs during installation

`defaulting` · trigger `called-by:after_install; also the data patch update_pegged_currencies` · applies to Pegged Currencies, Pegged Currency Details · confidence high

Read existing sources on the singleton and list available Currency names among the six candidates and USD. Without USD, return without saving. Otherwise append only available, previously absent source currencies against USD in order, using AED 3.6725, BHD 0.376, JOD 0.709, OMR 0.3845, QAR 3.64 and SAR 3.75. Save even if nothing was appended. The same routine runs at installation and from a one-time data patch for existing sites.

**Conditions**

- USD exists in the returned names. Each insertion requires an available source missing from the original table.

**Edge cases**

- An existing source retains its rate and base even if they differ from these defaults.

**Evidence** [pegged_currencies.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pegged_currencies/pegged_currencies.py#L8-L22) `<module>`; [pegged_currencies.json L1–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pegged_currencies/pegged_currencies.json#L1-L48) `<module>`; [install.py L39–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L39-L42) `after_install`; [install.py L321–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L321-L351) `update_pegged_currencies`; [update_pegged_currencies.py L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v15_0/update_pegged_currencies.py#L1-L7) `execute`; [patches.txt L425–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches.txt#L425-L425) `<module>`

---

<a id="e-acc-rest-055"></a>

### E-ACC-REST-055 · Load peg ratios after stored exchange rates

`defaulting` · trigger `called-by:get_exchange_rate` · applies to Pegged Currencies, Pegged Currency Details · confidence high

For distinct currencies with a valid transaction date, prefer a stored direct rate even at zero, then the reciprocal of a truthy reverse rate. If neither resolves and Currency Exchange Settings is disabled, return zero. Otherwise, with peg conversion enabled, read all Pegged Currency Details under parent Pegged Currencies in descending creation order. Index by `source_currency` with `pegged_against` and the floating `pegged_exchange_rate`, removing commas and treating missing or invalid numbers as zero. Later rows overwrite earlier rows.

**Conditions**

- No direct rate, no truthy reverse rate, provider enabled and `allow_pegged_currencies_exchange_rates` set.

**Steps**

1. For each direction match Currency Exchange on both currencies and date on or before the transaction date, strictly after the cutoff if set.
2. For `for_buying` or `for_selling` require that flag and swap the requested side on reversal. Take one row by descending date, then opposite flag ascending if a side applies, then descending name.

**Settings**

- Accounts Settings `allow_stale` defaults on. When off the cutoff is the transaction date minus `stale_days`, default one day.
- Accounts Settings `allow_pegged_currencies_exchange_rates` defaults off.

**Evidence** [pegged_currency_details.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pegged_currency_details/pegged_currency_details.py#L8-L25) `<module>`; [pegged_currency_details.json L1–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pegged_currency_details/pegged_currency_details.json#L1-L49) `<module>`; [utils.py L18–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L18-L32) `get_pegged_currencies`; [utils.py L72–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L72-L97) `get_stored_exchange_rate`; [utils.py L117–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L117-L144) `get_exchange_rate`; [accounts_settings.json L202–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L202-L216) `<module>`; [accounts_settings.json L602–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L602-L607) `<module>`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`; [query.py L1336–1340](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1340) `Engine.apply_order_by`; [query.py L1345–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1345-L1369) `Engine._apply_default_order_by`; [utils.py L114–131](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L131) `get_doctype_sort_info`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-056"></a>

### E-ACC-REST-056 · Calculate direct and cross-base peg rates

`calculation` · trigger `called-by:get_pegged_rate` · applies to Pegged Currencies, Pegged Currency Details · confidence high

When both currencies are configured, use the reciprocal of the source ratio times the target ratio for equal bases. For different bases, multiply the reciprocal first by the exchange rate from source base to target base on the transaction date without a buying or selling preference, then by the target ratio. A falsy base rate yields no result. With just a source pegged to the target, return its ratio. With just a target pegged to the source, return its reciprocal. Other pairs yield no result, and only a truthy result bypasses further rate lookup.

**Conditions**

- Peg conversion is enabled and reached under [E-ACC-REST-055](/kb/rules/e-acc-rest-1/#e-acc-rest-055). The two-entry case takes priority over direct relationships.

**Refused when**

- A zero ratio used as a divisor raises an arithmetic error before provider fallback.

**Edge cases**

- No rounding, zero-divisor protection or cycle check is applied.
- The single-peg results use the opposite orientation from the other paths. With a row that pegs AED against USD at 3.6725, converting AED to USD returns 3.6725 and converting USD to AED returns its reciprocal. The two-entry formula and the provider adjustment in [E-ACC-REST-057](/kb/rules/e-acc-rest-1/#e-acc-rest-057) both treat the ratio as units of the source currency per one unit of the base, which would give the opposite results. A re-implementation must decide deliberately whether to reproduce this.
- Because the two-entry case is tested first, two configured currencies never use the single-peg cases, even when one is pegged directly to the other.
- A zero ratio on a source pegged directly to the target returns zero, which counts as no result and lets the lookup continue.

**Open questions**

- Is the reversed orientation of the single-peg cases intended? The code gives no explanation.

**Formula**

Dual peg rate = (1 / source ratio) × base rate × target ratio, using unity for a shared base.

**Evidence** [pegged_currency_details.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pegged_currency_details/pegged_currency_details.py#L8-L25) `<module>`; [pegged_currency_details.json L1–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pegged_currency_details/pegged_currency_details.json#L1-L49) `<module>`; [utils.py L35–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L35-L63) `get_pegged_rate`; [utils.py L141–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L141-L149) `get_exchange_rate`; [install.py L326–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L326-L333) `update_pegged_currencies`; [utils.py L191–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L191-L200) `get_exchange_rate`

---

<a id="e-acc-rest-057"></a>

### E-ACC-REST-057 · Adjust the fallback provider rate for pegs

`calculation` · trigger `called-by:get_exchange_rate` · applies to Pegged Currencies, Pegged Currency Details · confidence high

After stored and peg lookup fail, use a raw rate cache keyed by the date and original currency pair. On a falsy cache value require a System User and request the rate using each mapped base in place of its currency. For either fresh or cached data require a positive finite float before scaling. With pegs enabled multiply by the target ratio if present, then divide by the source ratio if present. Return the floating result without further rounding or positivity checks.

**Conditions**

- Currency Exchange Settings is enabled, no earlier rate resolved and [E-ACC-REST-056](/kb/rules/e-acc-rest-1/#e-acc-rest-056) returned no truthy rate or peg conversion is off. The user restriction applies only on a cache miss.

**Steps**

1. Substitute the date and currencies into configured request parameters and URL-encode the substitutions in `api_endpoint`. Issue a GET with `currency_exchange_request_timeout` or 10 seconds.
2. Require HTTP success and traverse the JSON response using each formatted `result_key` in order. Reject boolean results. Cache the validated raw number for 21600 seconds before scaling.

**Settings**

- Currency Exchange Settings `disabled` defaults to 0 and returns zero before peg or provider lookup when enabled.
- Accounts Settings `allow_pegged_currencies_exchange_rates` controls mapping and scaling.

**Refused when**

- A non-system user without a cached value receives a permission failure.
- A boolean response fails validation and leads to a manual rate request.
- A nonpositive or nonfinite fresh value fails before caching and leads to a manual rate request.
- A nonpositive or nonfinite value at the shared validation step fails and leads to a manual rate request.

**Edge cases**

- Permission errors propagate. Other exceptions in provider lookup or scaling, including division by zero, are logged and produce a request for manual entry followed by a zero result.

**Formula**

Adjusted rate = raw rate × target ratio / source ratio, using unity for unmapped currencies.

**Evidence** [pegged_currency_details.py L20–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pegged_currency_details/pegged_currency_details.py#L20-L22) `<module>`; [utils.py L136–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L136-L210) `get_exchange_rate`; [utils.py L213–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L213-L218) `format_ces_api`; [permissions.py L933–934](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L933-L934) `is_system_user`; [currency_exchange_settings.json L85–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/currency_exchange_settings/currency_exchange_settings.json#L85-L89) `<module>`

---

<a id="e-acc-rest-058"></a>

### E-ACC-REST-058 · Define a subscription processing request

`data-model` · trigger `called-by:frappe.new_doc` · applies to Process Subscription · confidence high

Process Subscription is submittable and renamable, requires `posting_date` with no field default, and optionally links a Subscription via `subscription`. The optional `amended_from` self-link is read-only, hidden on print and excluded from copies. The document uses list view and descending creation order. There is no configured series. Without earlier naming, use the framework hash name.

**Conditions**

- The fallback name applies only if amendment, document naming rules and controller naming leave the name empty.

**Porting notes**

- Concatenate the last trace ID character if available, the last three lowercase base32hex characters of a five-byte big-endian decisecond timestamp modulo 32 to the fourth power, and the first seven lowercase base32hex characters of seven random bytes. Keep the first ten characters.

**Evidence** [process_subscription.py L18–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L18-L23) `<module>`; [process_subscription.json L3–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.json#L3-L46) `<module>`; [process_subscription.json L88–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.json#L88-L91) `<module>`; [naming.py L186–199](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L186-L199) `set_new_name`; [naming.py L290–291](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L290-L291) `make_autoname`; [naming.py L297–308](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L297-L308) `_get_timestamp_prefix`; [naming.py L311–324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L311-L324) `_generate_random_string`

---

<a id="e-acc-rest-059"></a>

### E-ACC-REST-059 · Grant subscription run privileges

`permission` · trigger `called-by:check_permission` · applies to Process Subscription · confidence high

System Manager, Accounts Manager and Accounts User can create, read, write, delete, submit, email, export, print, report and share Process Subscription records. The supplied role rows grant neither cancellation nor amendment.

**Conditions**

- The user has a listed role.

**Evidence** [process_subscription.py L18–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L18-L23) `<module>`; [process_subscription.json L40–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.json#L40-L90) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-060"></a>

### E-ACC-REST-060 · Create and submit the daily request

`automation` · trigger `scheduler:daily_maintenance` · applies to Process Subscription · confidence high

Daily maintenance calls `create_subscription_process` without a selector or posting date. The helper creates a new Process Subscription, copies the optional `subscription`, resolves `posting_date` to a date and immediately submits it. A falsy date means today. The helper has no return value and performs no duplicate-run check.

**Conditions**

- The daily scheduler invokes the helper or a caller supplies optional overrides.

**Steps**

1. Keep a date unchanged and strip the time from a datetime. For other truthy inputs return null for nonstrings or strings beginning with `0001-01-01` or `0000-00-00`.
2. Parse remaining strings as ISO dates first, falling back to a date parser with day-first disabled.

**Refused when**

- If fallback parsing raises a parser error, the helper refuses the input as an invalid date.

**Evidence** [hooks.py L569–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L594) `<module>`; [process_subscription.py L46–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L46-L53) `create_subscription_process`; [data.py L111–148](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L111-L148) `getdate`

---

<a id="e-acc-rest-061"></a>

### E-ACC-REST-061 · Select visible noncancelled subscriptions

`automation` · trigger `on_submit` · applies to Process Subscription · confidence high

Select Subscription names through the permission-aware list query where `status` differs from Cancelled. If `subscription` is truthy also require that exact name. There is no additional company, document status, date or active-only test. Use descending creation order with no explicit page size. The query implementation converts the absent limit to zero and applies no cap.

**Conditions**

- The request is submitted. A supplied selector narrows the result and never overrides the status filter.

**Edge cases**

- A cancelled or invisible selection does not fall back to all subscriptions.

**Porting notes**

- The list helper's prose describes a default page size, but the query implementation leaves the limit unset.

**Evidence** [process_subscription.py L25–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L25-L26) `ProcessSubscription.on_submit`; [process_subscription.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L29-L29) `ProcessSubscription.process_all_subscription`; [process_subscription.py L38–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L38-L43) `ProcessSubscription.get_subscriptions`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`; [qb_query.py L26–40](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L40) `DatabaseQuery.execute`; [qb_query.py L162–167](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L162-L167) `DatabaseQuery.execute`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `DatabaseQuery.execute`; [query.py L342–342](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L342-L342) `Engine.get_query`; [subscription.json L318–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.json#L318-L319) `<module>`; [query.py L1336–1340](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1340) `Engine.apply_order_by`; [query.py L1345–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1345-L1369) `Engine._apply_default_order_by`; [utils.py L114–131](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L131) `get_doctype_sort_info`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

---

<a id="e-acc-rest-062"></a>

### E-ACC-REST-062 · Queue consecutive batches after commit

`automation` · trigger `on_submit` · applies to Process Subscription · confidence high

Slice selected names in their returned order into consecutive groups of at most 500. For each group enqueue `erpnext.accounts.doctype.subscription.subscription.process_all` on the long queue after commit with that list as `subscription` and the run's `posting_date`. The final group may be shorter. An empty selection creates no jobs.

**Conditions**

- Submission selects at least one subscription. Dispatch is deferred until commit.

**Porting notes**

- The method requests no job deduplication or cancellation callback. Separate submissions may overlap.

**Evidence** [process_subscription.py L25–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L25-L26) `ProcessSubscription.on_submit`; [process_subscription.py L28–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L28-L36) `ProcessSubscription.process_all_subscription`; [__init__.py L1036–1048](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L1036-L1048) `create_batch`

---

<a id="e-acc-rest-063"></a>

### E-ACC-REST-063 · Isolate subscription worker validation failures

`automation` · trigger `called-by:process_all` · applies to Process Subscription, Subscription · confidence high

The worker reloads each Subscription by name in batch order and calls its processing method with the request date. Commit each success outside tests. On a validation exception, roll back and log the failure against the subscription, then continue if logging succeeds. Other exceptions are not caught here.

**Conditions**

- The worker receives a batch. Per-record commits require `in_test` to be false. Rollback handles only `ValidationError`.

**Refused when**

- A validation failure rolls back the current transaction and records the subscription failure.

**Edge cases**

- An error that is not a validation error, such as a permission error, ends the worker job, so the remaining subscriptions of that batch are not processed.
- Processing ends by saving the Subscription, which runs its own validation; a failure there is handled like any other validation failure and undoes the invoice made in the same uncommitted transaction.

**Porting notes**

- There is no repeated status filter at load. A validation exception during loading can leave the logging target unassigned or stale.

**Evidence** [process_subscription.py L28–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L28-L36) `ProcessSubscription.process_all_subscription`; [subscription.py L861–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L861-L874) `process_all`; [subscription.py L609–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L609-L624) `Subscription.process`; [subscription.py L330–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L330-L341) `Subscription.validate`

---

<a id="e-acc-rest-064"></a>

### E-ACC-REST-064 · Determine whether the billing period is already invoiced

`validation` · trigger `called-by:process_all` · applies to Process Subscription, Subscription · confidence high

Use Sales Invoice for a Customer subscription and Purchase Invoice otherwise. Treat a period beginning after the subscription `end_date` as already billed. Otherwise select one invoice for the subscription with `docstatus` below 2 by descending `to_date`. A truthy `from_date` must equal the period start to count. Only if absent, accept an invoice `posting_date` inside the inclusive period. No qualifying invoice means the generation gate can be tested.

**Conditions**

- The worker processes the current period. If either endpoint is missing, derive a replacement pair from the day after `current_invoice_end`.

**Edge cases**

- Draft invoices participate. A differing explicit start prevents the posting-date fallback.

**Evidence** [process_subscription.py L28–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L28-L36) `ProcessSubscription.process_all_subscription`; [subscription.py L861–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L861-L874) `process_all`; [subscription.py L621–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L621-L624) `Subscription.process`; [subscription.py L674–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L674-L698) `Subscription.is_current_invoice_generated`; [subscription.py L701–720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L701-L720) `Subscription.get_current_invoice`; [subscription.py L326–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L326-L328) `Subscription.invoice_document_type`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

---

<a id="e-acc-rest-065"></a>

### E-ACC-REST-065 · Limit generation to the billing window

`validation` · trigger `called-by:process_all` · applies to Process Subscription, Subscription · confidence high

For a period still needing an invoice, skip generation with a `cancelation_date`, or with any submitted subscription invoice whose status differs from Paid unless `generate_new_invoices_past_due_date` is enabled. Require the posting date to be at least the current period start for beginning billing, that start minus `number_of_days` for advance billing, or current period end otherwise. Also require it no later than the current end plus the cycle offset, or just that end without a cycle. Failing any gate skips ordinary generation.

**Conditions**

- [E-ACC-REST-064](/kb/rules/e-acc-rest-1/#e-acc-rest-064) finds the period unbilled. All cancellation, unpaid and inclusive date gates must pass.

**Steps**

1. Read distinct interval and count pairs for the linked Subscription Plan names without ordering and use the first pair.
2. Use the count minus one day for Day, seven times the count minus one day for Week, or the count in calendar months or years minus one day for Month or Year.

**Settings**

- The Subscription flag `generate_new_invoices_past_due_date` permits generation despite submitted unpaid invoices.

**Edge cases**

- The unpaid test counts every submitted invoice of the subscription whose status is anything other than Paid.
- A missing posting date is treated as today.

**Evidence** [process_subscription.py L28–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L28-L36) `ProcessSubscription.process_all_subscription`; [subscription.py L861–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L861-L874) `process_all`; [subscription.py L621–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L621-L624) `Subscription.process`; [subscription.py L651–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L651-L672) `Subscription.can_generate_new_invoice`; [subscription.py L737–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L737-L748) `Subscription.has_outstanding_invoice`; [subscription.py L116–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L116-L121) `Subscription._next_invoice_trigger_date`; [subscription.py L209–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L209-L224) `Subscription.get_billing_cycle_and_interval`; [subscription.py L226–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L226-L251) `Subscription.get_billing_cycle_data`

---

<a id="e-acc-rest-066"></a>

### E-ACC-REST-066 · Advance or retain the billing period

`state` · trigger `called-by:process_all` · applies to Process Subscription, Subscription · confidence high

Remember the old `current_invoice_end` before invoicing. When eligible, generate the invoice with the request date. If the following day exceeds a set `end_date`, cancel when `cancel_at_period_end` is true or refresh status otherwise, save and exit. Otherwise roll the period using that following day. When no invoice is generated, refresh the period without an explicit start only for a supplied posting date after the current end, unless that end already reaches a configured contract end. Continue to cancellation and status processing even if the period did not change.

**Conditions**

- Generation requires [E-ACC-REST-064](/kb/rules/e-acc-rest-1/#e-acc-rest-064) and [E-ACC-REST-065](/kb/rules/e-acc-rest-1/#e-acc-rest-065). The early return requires successful generation and a following day beyond the contract end.

**Evidence** [process_subscription.py L28–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L28-L36) `ProcessSubscription.process_all_subscription`; [subscription.py L861–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L861-L874) `process_all`; [subscription.py L619–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L619-L649) `Subscription.process`; [subscription.py L123–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L123-L132) `Subscription.update_subscription_period`

---

<a id="e-acc-rest-067"></a>

### E-ACC-REST-067 · Resolve refreshed subscription dates

`calculation` · trigger `called-by:process_all` · applies to Process Subscription, Subscription · confidence high

When rolling a period, use the day after `trial_period_end` if that end exceeds the contract start. Otherwise use the explicit date if provided, then `trial_period_start` during a current trial if present, else today. Store that result as `current_invoice_start` and compute `current_invoice_end` from it. During a trial still running today, a chosen start before the trial end yields that trial end directly.

**Conditions**

- [E-ACC-REST-066](/kb/rules/e-acc-rest-1/#e-acc-rest-066) requests an update. The remaining steps apply outside the trial-end shortcut.

**Steps**

1. Use the cycle offset from [E-ACC-REST-065](/kb/rules/e-acc-rest-1/#e-acc-rest-065). Add it to the contract start if that start precedes the chosen date and the previous invoice end has not yet passed below the chosen date. Otherwise add it to the chosen date. Without a cycle use the chosen month end.
2. With `follow_calendar_months`, override with the month end reached after adding the first interval count minus one months to the chosen date.
3. Cap this nontrial result at `end_date` when set.

**Edge cases**

- The trial test comes before the explicit date. Whenever `trial_period_end` is later than the contract start, every roll of the period, including rolls made long after the trial, returns the day after the trial as the start. The period therefore does not advance past the first paid period through this routine, and once that period is invoiced no further invoice is found due.

**Open questions**

- Is the fixed start after a trial intended for later billing cycles? No test in the cited files follows a trial subscription into a second paid cycle.

**Formula**

Refreshed period end = applicable trial end or capped calendar or cycle end.

**Evidence** [process_subscription.py L28–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L28-L36) `ProcessSubscription.process_all_subscription`; [subscription.py L861–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L861-L874) `process_all`; [subscription.py L636–639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L636-L639) `Subscription.process`; [subscription.py L123–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L123-L132) `Subscription.update_subscription_period`; [subscription.py L140–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L140-L157) `Subscription.get_current_invoice_start`; [subscription.py L159–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L159-L198) `Subscription.get_current_invoice_end`; [subscription.py L276–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L276-L293) `Subscription.is_trialling`

**Tests cited** `TestSubscription.test_create_subscription_with_trial_with_correct_period`

---

<a id="e-acc-rest-068"></a>

### E-ACC-REST-068 · Honor end-of-period cancellation

`state` · trigger `called-by:process_all` · applies to Process Subscription, Subscription · confidence high

Outside the early exit in [E-ACC-REST-066](/kb/rules/e-acc-rest-1/#e-acc-rest-066), cancel if `cancel_at_period_end` is set and the request date reaches the saved original period end or the configured `end_date`. Cancellation writes Cancelled and today's date to `cancelation_date`, then saves. If previously Active, billing other than at period start, and today is at least `current_invoice_start`, also generate an invoice from that start to today before saving. The regular processing path then refreshes status and saves even if cancellation was skipped.

**Conditions**

- Cancellation requires the flag and a reached endpoint or the terminal generation case in [E-ACC-REST-066](/kb/rules/e-acc-rest-1/#e-acc-rest-066). The extra invoice requires prior Active status, non-beginning billing and a started period.

**Refused when**

- A repeated cancellation attempt is refused because the subscription has already been cancelled.

**Edge cases**

- When an invoice was generated and the period rolled forward in the same processing call, the status has not yet been refreshed. A subscription that was Active and bills other than at period start then gets a second invoice from the new period start to today, if today has reached that start.
- The cancellation test uses the period end saved before processing, so it applies even when invoicing was skipped, for example because of an unpaid invoice.

**Evidence** [process_subscription.py L28–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L28-L36) `ProcessSubscription.process_all_subscription`; [subscription.py L861–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L861-L874) `process_all`; [subscription.py L625–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L625-L649) `Subscription.process`; [subscription.py L751–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L751-L771) `Subscription.cancel_subscription`

---

<a id="e-acc-rest-069"></a>

### E-ACC-REST-069 · Resolve subscription status in priority order

`state` · trigger `called-by:process_all` · applies to Process Subscription, Subscription · confidence high

Leave Cancelled untouched. Otherwise choose Trialing while today is on or before a set trial end. Next choose Completed when no submitted invoice remains unpaid and the request date exceeds a configured end. Then evaluate the latest invoice for overdue and grace status using today. If none applies, choose Active only without submitted unpaid invoices, otherwise preserve the prior status.

**Conditions**

- The worker refreshes status. Earlier branches take precedence. Overdue requires an existing latest invoice from [E-ACC-REST-064](/kb/rules/e-acc-rest-1/#e-acc-rest-064) with a due date before today and status other than Paid.

**Steps**

1. When overdue and today is strictly later than due date plus integer grace days, choose Cancelled if configured, otherwise Unpaid. Write the request date as `cancelation_date` for this cancellation and clear it for Unpaid.
2. If overdue but still within grace, choose Grace Period.

**Settings**

- Subscription Settings `grace_period` defaults to one day and `cancel_after_grace` defaults off.

**Edge cases**

- The latest invoice may be a draft, because it is selected with `docstatus` below 2, so an overdue draft can put the subscription into Grace Period or past grace.
- The grace and overdue tests use today, not the request date.

**Evidence** [process_subscription.py L28–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L28-L36) `ProcessSubscription.process_all_subscription`; [subscription.py L861–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L861-L874) `process_all`; [subscription.py L641–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L641-L649) `Subscription.process`; [subscription.py L253–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L253-L274) `Subscription.set_subscription_status`; [subscription.py L276–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L276-L293) `Subscription.period_has_passed`; [subscription.py L295–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L295-L302) `Subscription.get_status_for_past_grace_period`; [subscription.py L304–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L304-L312) `Subscription.is_past_grace_period`; [subscription.py L314–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L314-L324) `Subscription.current_invoice_is_past_due`; [subscription.py L730–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L730-L748) `Subscription.has_outstanding_invoice`; [subscription_settings.json L14–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_settings/subscription_settings.json#L14-L26) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [subscription.py L707–720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L707-L720) `Subscription.get_current_invoice`

---

<a id="e-acc-rest-070"></a>

### E-ACC-REST-070 · Prepare the invoice for an eligible cycle

`integration` · trigger `called-by:Subscription.create_invoice` · applies to Process Subscription, Subscription · confidence medium

Create a Sales Invoice for a Customer or a Purchase Invoice otherwise. Choose the subscription company, then the first session user company default, then Global Defaults `default_company`. Enable `set_posting_time`. For beginning billing post on the period start, for advance billing on the supplied date or start, and otherwise on the earlier of the supplied invoice end and current end, defaulting to current end. Copy cost center, party and populated active dimensions, use the first plan's currency, and enable `apply_tds` for suppliers with either a tax withholding category or group.

**Conditions**

- Invoice generation has been requested. Supplier withholding requires `tax_withholding_category` or `tax_withholding_group`.

**Steps**

1. Prepare rows and adjustments under [E-ACC-REST-071](/kb/rules/e-acc-rest-1/#e-acc-rest-071) through [E-ACC-REST-073](/kb/rules/e-acc-rest-1/#e-acc-rest-073).
2. Set `subscription`, `from_date` and `to_date`, using explicit dates or the current period bounds. Enable `ignore_mandatory`, fill missing invoice values, save and submit only when `submit_invoice` is set.

**Settings**

- Subscription `submit_invoice` defaults on and `generate_invoice_at` defaults to period end.

**Refused when**

- Without a resolved company, stop generation and ask for a default company.

**Open questions**

- Which additional invoice defaults and postings will apply under the separate sales and purchase controllers and any installed extensions?

**Evidence** [process_subscription.py L28–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L28-L36) `ProcessSubscription.process_all_subscription`; [subscription.py L861–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L861-L874) `process_all`; [subscription.py L621–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L621-L625) `Subscription.process`; [subscription.py L326–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L326-L328) `Subscription.invoice_document_type`; [subscription.py L427–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L427-L484) `Subscription.create_invoice`; [subscription.py L525–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L525-L538) `Subscription.create_invoice`; [subscription.json L237–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.json#L237-L254) `<module>`; [__init__.py L13–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L13-L26) `get_default_company`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-071"></a>

### E-ACC-REST-071 · Build plan rows and apply elapsed-day pricing

`calculation` · trigger `called-by:Subscription.create_invoice` · applies to Process Subscription, Subscription · confidence high

For each plan in order append its item, requested quantity, rate, plan cost center and populated active plan dimensions. Copy the Item's `enable_deferred_revenue` for Customer or `enable_deferred_expense` otherwise if set, with service dates from the current start through the supplied end or current end. Require plan read access. Fixed Rate uses plan cost times the elapsed-day factor. Compute the factor against the full current period even when an earlier invoice end was supplied.

**Conditions**

- A plan is being billed. Use elapsed days only with proration on and billing neither at nor before period start. Otherwise use unity.

**Settings**

- Subscription Settings `prorate` defaults on.

**Refused when**

- A caller lacking read access to the plan cannot obtain the rate.

**Edge cases**

- The elapsed factor has no cap or explicit rounding. It is measured to today, not to the posting date, so a run made after the current period end bills more than one full period price.
- When a cancellation passes an earlier end, the service end of deferred rows uses that end while the price factor still uses the full current period.

**Formula**

Factor = (today − current start + 1 day) / (current end − current start + 1 day). Fixed rate = `cost` × factor.

**Evidence** [process_subscription.py L28–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L28-L36) `ProcessSubscription.process_all_subscription`; [subscription.py L861–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L861-L874) `process_all`; [subscription.py L621–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L621-L625) `Subscription.process`; [subscription.py L484–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L484-L487) `Subscription.create_invoice`; [subscription.py L540–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L540-L606) `Subscription.get_items_from_plans`; [subscription.py L811–812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L811-L812) `is_prorate`; [subscription.py L815–825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L815-L825) `get_prorata_factor`; [subscription_plan.py L45–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L45-L51) `get_plan_rate`; [subscription_settings.json L27–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_settings/subscription_settings.json#L27-L32) `<module>`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`

---

<a id="e-acc-rest-072"></a>

### E-ACC-REST-072 · Price monthly and price-list plans

`calculation` · trigger `called-by:Subscription.create_invoice` · applies to Process Subscription, Subscription · confidence medium

Monthly Rate multiplies cost by one plus whole calendar months in the relative date difference, including years. With proration, subtract the cost of days before the start and after the end as separate fractions of their months. This ignores the elapsed factor. Based On Price List instead uses the first Item Price for the list and item in ascending creation order, retrying the template item for a variant without a price. No price yields zero. Multiply the resulting rate by the elapsed factor from [E-ACC-REST-071](/kb/rules/e-acc-rest-1/#e-acc-rest-071).

**Conditions**

- The plan is monthly or price-list based. Monthly deductions require proration. Template lookup requires no direct price.

**Steps**

1. Pass the party as a Customer lookup for its group. Request selling quotation pricing with shopping-cart mode, quantity also as stock quantity, no company or party object, list currency and conversion rate one.
2. Use the rule rate if supplied, otherwise the original rate or zero. Apply a percentage margin by multiplying by one plus its percentage divided by 100, or add a fixed margin. Then multiply by one minus the discount percentage divided by 100 or subtract the discount amount as applicable.

**Settings**

- Subscription Settings `prorate` controls both monthly edge deductions.

**Edge cases**

- The Item Price lookup filters only on price list and item. Validity dates, party, unit of measure and buying or selling side are not considered.
- A plan whose price determination is none of the three methods yields no rate.

**Porting notes**

- Product formatting references a local original rate initialized only for a truthy pricing result.

**Open questions**

- Which pricing rule wins when multiple configured selling rules match the same item? The external pricing engine owns that selection.

**Formula**

Monthly rate = cost × (12 × relative years + relative months + 1 − omitted fractions).

**Evidence** [process_subscription.py L28–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L28-L36) `ProcessSubscription.process_all_subscription`; [subscription.py L861–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L861-L874) `process_all`; [subscription.py L621–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L621-L625) `Subscription.process`; [subscription.py L575–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L575-L587) `Subscription.get_items_from_plans`; [subscription_plan.py L53–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L53-L86) `get_plan_rate`; [subscription_plan.py L89–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L89-L98) `get_prorate_factor`; [product.py L10–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L10-L77) `get_price`; [product.py L101–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L101-L115) `get_price`; [item_price.json L266–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L266-L267) `<module>`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`; [query.py L1336–1340](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1340) `Engine.apply_order_by`; [query.py L1345–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1345-L1369) `Engine._apply_default_order_by`; [utils.py L114–131](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L131) `get_doctype_sort_info`

---

<a id="e-acc-rest-073"></a>

### E-ACC-REST-073 · Set subscription invoice taxes, due date and discounts

`defaulting` · trigger `called-by:Subscription.create_invoice` · applies to Process Subscription, Subscription · confidence high

Use a populated `sales_tax_template` for Sales Invoice or `purchase_tax_template` for Purchase Invoice as `taxes_and_charges` and populate its taxes. With truthy `days_until_due`, append a 100 percent payment schedule row due that integer number of days after posting. During a trial through its last day set `additional_discount_percentage` to 100. Otherwise copy each truthy additional percentage or amount to the invoice percentage or `discount_amount` respectively. If either applies, set `apply_discount_on` from `apply_additional_discount` or Grand Total.

**Conditions**

- The template must match the invoice type. The schedule requires a truthy offset. Nontrial discounts require a populated value.

**Evidence** [process_subscription.py L28–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L28-L36) `ProcessSubscription.process_all_subscription`; [subscription.py L861–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L861-L874) `process_all`; [subscription.py L621–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L621-L625) `Subscription.process`; [subscription.py L489–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L489-L524) `Subscription.create_invoice`; [subscription.py L276–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L276-L293) `Subscription.is_trialling`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

---

<a id="e-acc-rest-074"></a>

### E-ACC-REST-074 · Define a deferred accounting run

`data-model` · trigger `called-by:frappe.new_doc` · applies to Process Deferred Accounting · confidence high

A deferred accounting run is a submittable document that requires a Company link (`company`), a `type`, a `posting_date` that defaults to today, and both service bounds (`start_date`, `end_date`). The type is a selection of Income or Expense after an initial blank choice. The optional Account link (`account`) is shown only when a type is set. The read-only self-link `amended_from` is hidden on print and excluded from copies. Standard naming uses the prefix `ACC-PDA-` and a counter starting at one, padded to at least five digits.

**Conditions**

- Display the account only with a truthy type. Standard series naming applies unless superseded.

**Evidence** [process_deferred_accounting.py L28–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L28-L35) `<module>`; [process_deferred_accounting.json L3–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.json#L3-L86) `<module>`; [naming.py L341–360](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L341-L360) `parse_naming_series`; [naming.py L411–435](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L411-L435) `getseries`

---

<a id="e-acc-rest-075"></a>

### E-ACC-REST-075 · Distinguish submission and cancellation rights

`permission` · trigger `called-by:check_permission` · applies to Process Deferred Accounting · confidence high

System Manager, Accounts Manager and Accounts User can create, read, write, delete, submit, email, export, print, report and share deferred runs. Only the two manager roles receive cancel rights. None of these rows grants amend. Sort by descending creation.

**Conditions**

- A listed role supplies the common privileges. Cancellation requires a manager grant under this matrix.

**Evidence** [process_deferred_accounting.py L28–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L28-L35) `<module>`; [process_deferred_accounting.json L81–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.json#L81-L133) `<module>`

---

<a id="e-acc-rest-076"></a>

### E-ACC-REST-076 · Filter invoice types and eligible accounts

`defaulting` · trigger `client` · applies to Process Deferred Accounting · confidence medium

On setup register a `document_type` picker limited to Sales Invoice and Purchase Invoice, although this field is absent from the declared field order. The account picker always requires the current `company` and `is_group` equal to 0. With a selected `type`, require `root_type` Liability for Income and Asset for every other truthy type. Omit that restriction without a type.

**Conditions**

- Form setup installs both queries. Only the root constraint requires a selected type.

**Open questions**

- Does a site customization supply the document type field targeted by the otherwise unused query?

**Evidence** [process_deferred_accounting.js L4–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.js#L4-L21) `<module>`; [process_deferred_accounting.json L10–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.json#L10-L19) `<module>`

---

<a id="e-acc-rest-077"></a>

### E-ACC-REST-077 · Replace the service interval when loading a draft

`defaulting` · trigger `client` · applies to Process Deferred Accounting · confidence high

When the form loads with a populated `posting_date` and `docstatus` strictly equal to 0, set `start_date` one calendar month before the posting date and `end_date` to the posting date. This overwrites existing draft dates. Other loads leave the dates unchanged.

**Conditions**

- A draft with a posting date is loaded.

**Evidence** [process_deferred_accounting.js L46–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.js#L46-L51) `<module>`; [datetime.js L97–99](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/datetime.js#L97-L99) `<module>`

---

<a id="e-acc-rest-078"></a>

### E-ACC-REST-078 · Block manual runs during automatic processing

`validation` · trigger `client` · applies to Process Deferred Accounting · confidence high

During form validation read `automatically_process_deferred_accounting_entry` asynchronously from Accounts Settings. A truthy response throws before the validation promise resolves. Otherwise resolve with the returned value. The check has no new-document guard.

**Conditions**

- Client validation receives a truthy automatic processing setting.

**Settings**

- Accounts Settings `automatically_process_deferred_accounting_entry` defaults to 1.

**Refused when**

- When automatic processing is on, saving in the form is blocked and the user is told that manual entry is not allowed until automatic processing is disabled in the accounts settings.

**Edge cases**

- The check exists only in the browser form. The server validation of the run checks the service dates, fiscal year coverage and account company but not this setting, so runs created through server code or the API are not blocked by it.

**Evidence** [process_deferred_accounting.js L23–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.js#L23-L38) `<module>`; [accounts_settings.json L231–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L231-L236) `<module>`; [process_deferred_accounting.py L37–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L37-L42) `ProcessDeferredAccounting.validate`

---

<a id="e-acc-rest-079"></a>

### E-ACC-REST-079 · Check the edited service end

`validation` · trigger `client` · applies to Process Deferred Accounting · confidence high

When `end_date` changes on the form, the browser raises an end-before-start message if the new value is filled in and compares as earlier than `start_date`. An empty end date or one equal to the start date raises nothing. The handler does not restore the previous value; the server repeats the comparison on validation.

**Conditions**

- The end is truthy and earlier than the start.

**Refused when**

- If the entered end precedes the start, the browser reports that the end date cannot be before the start date.

**Evidence** [process_deferred_accounting.js L40–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.js#L40-L44) `<module>`; [process_deferred_accounting.py L38–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L38-L39) `ProcessDeferredAccounting.validate`

---

<a id="e-acc-rest-080"></a>

### E-ACC-REST-080 · Reject reversed service intervals on the server

`validation` · trigger `validate` · applies to Process Deferred Accounting · confidence high

On save or submit compare `end_date` directly to `start_date`. Reject an earlier end before any other controller check. For equal or later ends, check fiscal coverage first and account ownership second. There is no automatic-processing test in this validation.

**Conditions**

- Validation is enabled and the action is save or submit. A reversed range triggers refusal.

**Refused when**

- A service end before the start is rejected with a date ordering error.

**Evidence** [process_deferred_accounting.py L37–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L37-L42) `ProcessDeferredAccounting.validate`; [document.py L1745–1761](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1745-L1761) `Document.run_before_save_methods`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-081"></a>

### E-ACC-REST-081 · Walk the complete service interval by fiscal year

`validation` · trigger `validate` · applies to Process Deferred Accounting · confidence high

Starting at the service start date, find an enabled Fiscal Year covering that date inclusively for the run company. Advance to the day after its `year_end_date` and repeat while the cursor is at or before the service end. A gap anywhere fails validation. This walk does not cover earlier catch-up postings outside the interval.

**Conditions**

- The date order check passed and the date cursor has not exceeded the service end.

**Steps**

1. Resolve date values and use the label of `start_date` for the first lookup and Date for subsequent ones.
2. Read years from the company-keyed cache or load all with `disabled` equal to 0. With a company, include years assigned to it and years without any company rows, preferring assigned years. Within priority sort by descending `year_start_date` and cache the list.
3. Use the first year whose start and end enclose the cursor.

**Refused when**

- If no active year covers a cursor date, display the label, date and company and raise a fiscal-year error.

**Evidence** [process_deferred_accounting.py L41–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L41-L42) `ProcessDeferredAccounting.validate`; [process_deferred_accounting.py L44–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L44-L53) `ProcessDeferredAccounting.validate_fiscal_year`; [utils.py L66–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L66-L96) `get_fiscal_year`; [utils.py L99–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L144) `get_fiscal_years`; [utils.py L147–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L147-L170) `_get_fiscal_years`; [data.py L119–133](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L133) `getdate`; [data.py L325–327](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L325-L327) `add_days`

**Tests cited** `TestProcessDeferredAccounting.test_date_outside_fiscal_year_is_rejected`, `TestProcessDeferredAccounting.test_missing_fiscal_year_inside_the_period_is_rejected`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-082"></a>

### E-ACC-REST-082 · Enforce optional account ownership

`validation` · trigger `validate` · applies to Process Deferred Accounting · confidence high

After fiscal validation skip the ownership lookup when `account` is empty. Otherwise compare the cached Account `company` with the selected company for either process type. Matching companies pass without any group or root restriction in this check.

**Conditions**

- Fiscal coverage passed, an account is present and the cached company differs for refusal.

**Refused when**

- A mismatch stops the run and identifies the account and company as incompatible.

**Evidence** [process_deferred_accounting.py L41–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L41-L42) `ProcessDeferredAccounting.validate`; [process_deferred_accounting.py L55–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L55-L65) `ProcessDeferredAccounting.validate_account_company`

**Tests cited** `TestProcessDeferredAccounting.test_account_of_another_company_is_rejected`

---

<a id="e-acc-rest-083"></a>

### E-ACC-REST-083 · Schedule independent monthly runs

`automation` · trigger `scheduler:monthly_long` · applies to Process Deferred Accounting · confidence high

The monthly long job exits if the integer automatic-processing setting is zero. Otherwise load all companies by ascending creation, without list permissions. For each company insert then submit separate runs for Income then Expense without an account filter. Use the supplied posting date or today, but always compute the start as today minus one calendar month and the end as yesterday.

**Conditions**

- Accounts Settings enables automatic processing. Each company and type is attempted independently.

**Steps**

1. Set a savepoint before each company and type.
2. On any exception roll back to that savepoint in tests or roll back the transaction otherwise, log the type and company against Company, and proceed.
3. Outside tests commit after each attempt, including handled failures.

**Settings**

- Accounts Settings `automatically_process_deferred_accounting_entry` defaults on. Integer conversion falls back through truncated float to zero.

**Porting notes**

- Recognition also commits individual successful postings. A later failure need not undo earlier postings.

**Evidence** [hooks.py L604–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L604-L605) `<module>`; [deferred_revenue.py L561–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L561-L610) `process_deferred_accounting`; [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [company.json L1170–1171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1170-L1171) `<module>`; [accounts_settings.json L231–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L231-L236) `<module>`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`; [query.py L1336–1340](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1340) `Engine.apply_order_by`; [query.py L1345–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1345-L1369) `Engine._apply_default_order_by`; [utils.py L114–131](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L131) `get_doctype_sort_info`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestProcessDeferredAccounting.test_scheduled_run_continues_after_a_company_fails`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-084"></a>

### E-ACC-REST-084 · Route the run and build independent filters

`integration` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

On submission route Income to Sales Invoice revenue recognition and every other value to Purchase Invoice expense recognition. Pass the run name, service start and end and combined filters. If `company` is present require it on the invoice. Independently, if `account` is present require the item's `deferred_revenue_account` for Income or `deferred_expense_account` otherwise. Escape both filter values. Pass the run end as the booking cutoff, irrespective of the run posting date. After every selected invoice has been processed, system managers are emailed about the run if any posting in the current job or request has set the failure flag `deferred_accounting_error`.

**Conditions**

- The run is submitted. Each optional filter requires its own truthy value. Income is an exact comparison.

**Edge cases**

- The flag is not cleared between runs, so in the monthly job a later run for another company or type can send the failure notice although its own postings succeeded.
- A type other than Income, including an empty one, is processed as an expense.

**Porting notes**

- A failed single posting is rolled back to its savepoint, logged on the invoice and flagged; it does not fail the submission of the run.

**Evidence** [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [deferred_revenue.py L62–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L62-L73) `build_conditions`; [deferred_revenue.py L98–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L98-L100) `convert_deferred_expense_to_expense`; [deferred_revenue.py L127–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L127-L129) `convert_deferred_revenue_to_income`; [deferred_revenue.py L97–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L97-L103) `convert_deferred_expense_to_expense`; [deferred_revenue.py L127–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L127-L132) `convert_deferred_revenue_to_income`; [deferred_revenue.py L746–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L746-L757) `post_deferred_entry`; [deferred_revenue.py L673–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L673-L680) `send_mail`

**Tests cited** `TestProcessDeferredAccounting.test_creation_of_ledger_entry_on_submit`, `TestProcessDeferredAccounting.test_revenue_account_filter_books_only_invoices_of_the_company`, `TestProcessDeferredAccounting.test_expense_account_filter_books_only_invoices_of_the_company`

---

<a id="e-acc-rest-085"></a>

### E-ACC-REST-085 · Select overlapping sales invoices

`automation` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

For Income, select distinct Sales Invoice names by joining each item parent to its invoice name. Require item `docstatus` equal to 1, `enable_deferred_revenue` equal to 1, positive `amount` with null treated as zero, `service_start_date` on or before the run end and `service_end_date` on or after the run start. Apply both supplied restrictions from [E-ACC-REST-084](/kb/rules/e-acc-rest-1/#e-acc-rest-084). Load each whole invoice once without explicit ordering or limit and book through the end date. No match triggers no booking.

**Conditions**

- The type equals Income. A submitted enabled positive item must overlap the interval inclusively and satisfy all supplied company and deferred account filters.

**Edge cases**

- Missing start defaults to one month before today and missing end to yesterday. Selection has no separate parent status or invoice posting date test.

**Evidence** [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [deferred_revenue.py L62–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L62-L73) `build_conditions`; [deferred_revenue.py L106–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L106-L132) `convert_deferred_revenue_to_income`

**Tests cited** `TestProcessDeferredAccounting.test_creation_of_ledger_entry_on_submit`, `TestProcessDeferredAccounting.test_revenue_account_filter_books_only_invoices_of_the_company`

---

<a id="e-acc-rest-086"></a>

### E-ACC-REST-086 · Select overlapping purchase invoices

`automation` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

For the expense path, select distinct Purchase Invoice names by joining each item parent to its invoice name. Require item `docstatus` equal to 1, `enable_deferred_expense` equal to 1, positive `amount` with null treated as zero, `service_start_date` on or before the run end and `service_end_date` on or after the run start. Apply both supplied restrictions from [E-ACC-REST-084](/kb/rules/e-acc-rest-1/#e-acc-rest-084). Load each whole invoice once without explicit ordering or limit and book through the end date. No match triggers no booking.

**Conditions**

- The type differs from Income. A submitted enabled positive item must overlap the interval inclusively and satisfy all supplied company and deferred account filters.

**Edge cases**

- Missing start defaults to one month before today and missing end to yesterday. Selection has no separate parent status or invoice posting date test.

**Evidence** [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [deferred_revenue.py L62–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L62-L73) `build_conditions`; [deferred_revenue.py L76–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L76-L103) `convert_deferred_expense_to_expense`

**Tests cited** `TestProcessDeferredAccounting.test_expense_account_filter_books_only_invoices_of_the_company`

---

<a id="e-acc-rest-087"></a>

### E-ACC-REST-087 · Choose items and lock sales before return lookup

`automation` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

For a selected Sales Invoice, lock the invoice by name for update before reading credit notes. Purchase Invoice skips this lock and has an empty returns map. Walk the entire invoice's `items` in order and process each truthy `enable_deferred_revenue` on sales or `enable_deferred_expense` on purchases. Skip other rows. This loop does not repeat the amount, overlap or account restrictions used to find invoices.

**Conditions**

- An invoice was selected. Only Sales Invoice takes this explicit lock and each item requires its own enable flag.

**Porting notes**

- Intermediate posting commits can release the sales lock before the remaining rows are processed.

**Evidence** [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [deferred_revenue.py L434–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L434-L440) `book_deferred_income_or_expense`; [deferred_revenue.py L545–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L545-L558) `book_deferred_income_or_expense`; [deferred_revenue.py L394–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L394-L398) `get_deferred_revenue_returns`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-088"></a>

### E-ACC-REST-088 · Reduce recognition for credit notes posted to deferrals

`calculation` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

For Sales Invoice, join submitted returns with `is_return` equal to 1, matching `return_against` and company, to their items. Include a return item only when its name is the detail of a noncancelled Sales Invoice GL Entry for that return, company and the return item's `deferred_revenue_account`. Group by original `sales_invoice_item` and sum negated `base_net_amount` and `net_amount` separately. For a matching enabled original row subtract each total from its corresponding amount, convert to float without explicit rounding, floor each at zero and use a shallow copy. Unmatched items and the stored invoice remain unchanged.

**Conditions**

- The selected invoice is a sale. Reduction requires a qualifying submitted return, matching uncancelled ledger detail and original item key.

**Formula**

Retained amount in each currency = max(0, original amount − sum of negated return amounts).

**Evidence** [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [deferred_revenue.py L394–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L394-L431) `get_deferred_revenue_returns`; [deferred_revenue.py L545–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L545-L558) `book_deferred_income_or_expense`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

---

<a id="e-acc-rest-089"></a>

### E-ACC-REST-089 · Resume after the latest ledger or journal date

`defaulting` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

For an enabled row with a supplied prior date, start the next slice the day after that date without querying history. Otherwise select the latest GL Entry and latest Journal Entry separately by descending `posting_date`, one each. Match company, deferred account, invoice type and name and item identity. Use the sales deferred revenue account or purchase deferred expense account. Use a journal date only if present and later than the ledger date or no ledger row exists. Start the day after the chosen date or at `service_start_date` without history.

**Conditions**

- No supplied `prev_posting_date` triggers both history lookups. Rows must match company, account, invoice and item identifiers.

**Steps**

1. Require `is_cancelled` equal to 0 and match `voucher_type`, `voucher_no` and `voucher_detail_no` for the ledger.
2. Join Journal Entry Account to its parent and match `reference_type`, `reference_name` and `reference_detail_no`, requiring child `docstatus` below 2.

**Edge cases**

- Draft journals can advance the cursor. The run start does not bound catch-up.

**Evidence** [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [deferred_revenue.py L449–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L453) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L135–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L135-L180) `get_booking_dates`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-090"></a>

### E-ACC-REST-090 · Bound monthly slices and flag the last slice

`calculation` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

Start with the last calendar day of the slice start month. If that reaches or passes `service_end_date`, use the service end and mark final. Only otherwise, if it reaches or passes a set `service_stop_date`, choose the later of stop and slice start and mark final. Then cap the resulting end at the posting cutoff, default yesterday. Return no usable dates and stop the row if the start is later than this capped end.

**Conditions**

- The row has a candidate start. Service end takes priority over stop. Apply the cutoff only when earlier than the computed end.

**Edge cases**

- Capping does not clear `last_gl_entry`. A mid-month cutoff can therefore take the final residual. A one-day slice is valid.

**Formula**

Slice end = minimum of cutoff and the selected month, service or stop boundary.

**Evidence** [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [deferred_revenue.py L449–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L453) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L135–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L135-L139) `get_booking_dates`; [deferred_revenue.py L181–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L181-L195) `get_booking_dates`; [data.py L576–581](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L576-L581) `get_last_day`

---

<a id="e-acc-rest-091"></a>

### E-ACC-REST-091 · Resolve the currency used on both legs

`defaulting` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

With valid slice dates, resolve a single currency from `expense_account` if truthy, otherwise `income_account`. With no account the lookup returns nothing. Otherwise use cached Account `account_currency` or its Company's cached `default_currency` and memoize per account. This choice is shared by the two posting legs without a separate deferred-account lookup at this stage.

**Conditions**

- There is a usable booking interval. The company fallback requires an account with no currency value.

**Edge cases**

- A sales row that carries an `expense_account` takes the currency of that account, not of its `income_account`.

**Evidence** [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [deferred_revenue.py L455–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L455-L461) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [utils.py L40–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L40-L41) `<module>`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-092"></a>

### E-ACC-REST-092 · Resolve amount precision independently

`calculation` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

Resolve item `base_net_amount` and `net_amount` precision separately and compute GL Entry `debit` precision using the company default currency for the zero test. A truthy explicit field precision wins. Otherwise use configured integer `currency_precision` even when zero, unless null or empty. Otherwise use the number format precision. Cache item field precision by document and field.

**Conditions**

- The fields are Currency values. Format lookup is needed only without explicit or configured precision.

**Steps**

1. For item base currency follow Company `default_currency` through the item's `company` when present. For net use item `currency`, falling back to the parent's stored field and then its in-memory value when available.
2. Use the Language `number_format` or system default or the two-decimal fallback. When enabled, a populated Currency format overrides it. The format map supports zero, two, three or eight decimal places.

**Settings**

- System Settings `currency_precision` accepts blank or 0 through 9. `use_number_format_from_currency` defaults off.

**Formula**

Precision = explicit field precision, else configured currency precision, else mapped format precision.

**Evidence** [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [deferred_revenue.py L434–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L434-L440) `book_deferred_income_or_expense`; [deferred_revenue.py L449–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L480) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L255–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L255-L262) `calculate_amount`; [document.py L3551–3578](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3551-L3578) `Document.precision`; [meta.py L888–937](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L888-L937) `get_field_currency`; [meta.py L940–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L954) `get_field_precision`; [meta.py L957–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L957-L967) `get_precision_from_currency_format`; [data.py L1410–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1410-L1413) `get_currency_precision`; [locale.py L5–12](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/locale.py#L5-L12) `get_number_format`; [locale.py L42–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/locale.py#L42-L52) `get_locale_value`; [number_format.py L3–33](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/number_format.py#L3-L33) `<module>`; [system_settings.json L217–223](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L217-L223) `<module>`; [system_settings.json L730–735](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L730-L735) `<module>`; [__init__.py L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L48-L56) `get_company_currency`; [gl_entry.json L114–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L114-L119) `<module>`; [sales_invoice_item.json L417–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L417-L443) `<module>`; [purchase_invoice_item.json L377–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice_item/purchase_invoice_item.json#L377-L403) `<module>`

**Tests cited** `TestProcessDeferredAccounting.test_period_with_base_amount_rounding_to_zero_is_skipped`

---

<a id="e-acc-rest-093"></a>

### E-ACC-REST-093 · Round intermediate and final recognition values

`calculation` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

Precision-bearing `flt` calls remove commas from strings, convert to float and apply the system rounding method. Null and conversion failures yield zero, except an invalid rounding method propagates. Direct `rounded` calls use the same method. With no precision, float conversion alone does not round. The following algorithms use integer precision and ordinary nearest-even rounding unless otherwise specified.

**Conditions**

- A precision is supplied or the calculation requests rounding directly. The configured method selects one algorithm.

**Steps**

1. For legacy banker's rounding, scale by ten to the precision and round to 8 decimal places. Round to the nearest integer, taking exact halves to even at precision zero and to floor plus one otherwise. Undo the scale.
2. For banker's rounding, scale the absolute value and round to 12 decimals. Return zero for zero. Compute epsilon as two raised to the base-two logarithm of that scaled value minus 52.0. When epsilon is below 0.5 and the fractional part differs from 0.5 by less than epsilon, choose the even neighbor. Otherwise round normally, then unscale and restore sign.
3. For commercial rounding, return zero for zero. For finite numbers whose unit in the last place is at least a quarter of the rounding step, quantize the exact float as a decimal with halves away from zero and return float. Otherwise add one unit in the last place in the input's sign direction and round at the requested precision.

**Settings**

- System Settings `rounding_method` defaults to Banker's Rounding (legacy). Alternatives are Banker's Rounding and Commercial Rounding.

**Refused when**

- An unsupported method raises a rounding error identifying the unknown choice.

**Formula**

Scale = 10 raised to precision. Rounding step = reciprocal of scale.

**Evidence** [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [deferred_revenue.py L466–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L466-L480) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L210–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L210-L219) `calculate_monthly_amount`; [deferred_revenue.py L255–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L255-L262) `calculate_amount`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`; [system_settings.json L574–580](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L574-L580) `<module>`

**Tests cited** `TestProcessDeferredAccounting.test_period_with_base_amount_rounding_to_zero_is_skipped`

---

<a id="e-acc-rest-094"></a>

### E-ACC-REST-094 · Sum consumed amounts including draft journals

`calculation` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

For every monthly slice and the final day-based slice, sum debit and account-currency debit for sales deferred revenue or credit and account-currency credit for purchase deferred expense. Match company, invoice type, name, detail and the item's own deferred account. Combine noncancelled GL Entry sums grouped by voucher detail and account with Journal Entry Account sums grouped by reference detail and account, joining the journal parent with `docstatus` below 2. Accumulate from zero separately per item. Use the base sum for both totals when invoice and company currency coincide, otherwise use the account-currency sum for the second.

**Conditions**

- The monthly method or a final slice requests booked amounts. Only groups matching the item's own deferred account count.

**Edge cases**

- No date or run restriction applies. Draft journals reserve amounts. Missing groups leave zeros.

**Formula**

Consumed amount = qualifying general ledger sum + qualifying journal sum in the selected currency.

**Evidence** [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [deferred_revenue.py L466–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L466-L480) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L279–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L279-L280) `get_already_booked_amount`; [deferred_revenue.py L283–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L283-L356) `get_already_booked_amounts`; [deferred_revenue.py L216–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L216-L218) `calculate_monthly_amount`; [deferred_revenue.py L264–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L264-L266) `calculate_amount`

---

<a id="e-acc-rest-095"></a>

### E-ACC-REST-095 · Prorate a nonfinal slice by inclusive days

`calculation` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

Unless Accounts Settings selects Months, divide the item `base_net_amount` times the inclusive booking days by the inclusive service days and round at the base field precision. If account currency equals `company_currency`, use that same rounded value for the account. Otherwise repeat with `net_amount` and its own precision. Use [E-ACC-REST-092](/kb/rules/e-acc-rest-1/#e-acc-rest-092) and [E-ACC-REST-093](/kb/rules/e-acc-rest-1/#e-acc-rest-093). There is no separate cap against previous postings in this branch.

**Conditions**

- The dates are usable, `last_gl_entry` is false and the basis differs from Months.

**Settings**

- Accounts Settings `book_deferred_entries_based_on` defaults to Days.

**Formula**

Each slice = round(net basis × (end date − start date + 1) / (service end − service start + 1), basis precision).

**Evidence** [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [deferred_revenue.py L434–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L434-L440) `book_deferred_income_or_expense`; [deferred_revenue.py L449–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L480) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L537–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L537-L544) `book_deferred_income_or_expense`; [accounts_settings.json L246–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L246-L268) `<module>`; [deferred_revenue.py L253–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L253-L262) `calculate_amount`; [data.py L340–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L340-L347) `days_diff`

**Tests cited** `TestProcessDeferredAccounting.test_period_with_base_amount_rounding_to_zero_is_skipped`

---

<a id="e-acc-rest-096"></a>

### E-ACC-REST-096 · Set and cap a monthly allocation

`calculation` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

For a nonfinal monthly slice count calendar months inclusively across years. Multiply this count by the elapsed service-day difference divided by the difference between the last day of the final service month and first day of the first service month. Neither difference adds a day. Round this product to one decimal before division. Divide `base_net_amount` by that result and round at its field precision. Use [E-ACC-REST-092](/kb/rules/e-acc-rest-1/#e-acc-rest-092) through [E-ACC-REST-094](/kb/rules/e-acc-rest-1/#e-acc-rest-094).

**Conditions**

- The basis is Months and `last_gl_entry` is false. Each cap applies only when booked plus computed amount exceeds the corresponding net.

**Steps**

1. If adding the base allocation to the booked base exceeds the base net, replace it with the unrounded remaining difference.
2. For company-currency accounts copy the capped base. Otherwise repeat the division, field rounding and independent cap using `net_amount` and booked account amounts.

**Settings**

- Accounts Settings `book_deferred_entries_based_on` must select Months.

**Edge cases**

- A negative remaining difference is not clamped. No zero divisor guard appears here.
- The adjusted month count is rounded to one decimal and can become zero for a very short service span that crosses a month boundary, for example one day on each side. A non-final slice then divides by zero. The calculation runs outside the per-posting failure handling, so the error stops the whole run.

**Formula**

Adjusted months = round((12 × year difference + month difference + 1) × service day difference / full month-span day difference, 1).

**Evidence** [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [deferred_revenue.py L434–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L434-L440) `book_deferred_income_or_expense`; [deferred_revenue.py L449–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L480) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L537–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L537-L544) `book_deferred_income_or_expense`; [accounts_settings.json L246–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L246-L268) `<module>`; [deferred_revenue.py L198–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L198-L229) `calculate_monthly_amount`; [data.py L340–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L340-L347) `days_diff`

**Tests cited** `TestProcessDeferredAccounting.test_failed_invoice_does_not_stop_other_invoices`, `TestProcessDeferredAccounting.test_creation_of_ledger_entry_on_submit`

---

<a id="e-acc-rest-097"></a>

### E-ACC-REST-097 · Scale partial monthly allocations after capping

`calculation` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

For a nonfinal monthly slice beginning after the first of its month or ending before the last of its month, scale both capped amounts from [E-ACC-REST-096](/kb/rules/e-acc-rest-1/#e-acc-rest-096). Divide the slice's end-minus-start day count by the difference between the end month's last day and start month's first day. Round the factor to one decimal under [E-ACC-REST-093](/kb/rules/e-acc-rest-1/#e-acc-rest-093) before multiplying each amount. Do not round the products again here. Full months retain the capped amounts.

**Conditions**

- The basis is monthly, the slice is nonfinal and either endpoint is partial.

**Edge cases**

- A single-day partial slice has a zero numerator.

**Formula**

Adjusted slice = capped amount × round(elapsed day difference / full month day difference, 1).

**Evidence** [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [deferred_revenue.py L466–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L466-L480) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L203–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L203-L204) `calculate_monthly_amount`; [deferred_revenue.py L231–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L231-L237) `calculate_monthly_amount`; [data.py L340–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L340-L347) `days_diff`

---

<a id="e-acc-rest-098"></a>

### E-ACC-REST-098 · Clear the residual in the final slice

`calculation` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

For either basis when the slice is final, subtract the previously booked base from `base_net_amount` and round to its precision. Copy this result for a company-currency account. Otherwise subtract the previously booked account amount from `net_amount` and round independently at net precision. This replaces normal proration and does not clamp negative residuals. Apply [E-ACC-REST-092](/kb/rules/e-acc-rest-1/#e-acc-rest-092) through [E-ACC-REST-094](/kb/rules/e-acc-rest-1/#e-acc-rest-094).

**Conditions**

- The service-end or stop-date logic flags a final slice, including a subsequently shortened slice.

**Formula**

Final slice by currency = round(net amount − already booked amount, corresponding field precision).

**Evidence** [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`; [deferred_revenue.py L434–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L434-L440) `book_deferred_income_or_expense`; [deferred_revenue.py L449–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L449-L480) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L238–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L238-L250) `calculate_monthly_amount`; [deferred_revenue.py L263–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L263-L276) `calculate_amount`

**Tests cited** `TestProcessDeferredAccounting.test_period_with_base_amount_rounding_to_zero_is_skipped`, `TestProcessDeferredAccounting.test_creation_of_ledger_entry_on_submit`

---

<a id="e-acc-rest-099"></a>

### E-ACC-REST-099 · Notify accounting roles of an automatically created fiscal year

`automation` · trigger `after_insert: Fiscal Year (standard Notification, event New)` · applies to Fiscal Year · confidence high

An enabled standard notification sends an email when a new Fiscal Year is created with `auto_created` equal to 1. It goes to the holders of the roles Accounts User and Accounts Manager, with a subject asking to review the named year. The message shows the year name, start and end dates and the linked companies, notes when the year was created disabled, and links to the record. No system notification or print attachment is added. Fiscal years created by hand do not match the condition. The notification's own context hook adds nothing to the message data.

**Evidence** [notification_for_new_fiscal_year.json L2–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/notification/notification_for_new_fiscal_year/notification_for_new_fiscal_year.json#L2-L14) `<module>`; [notification_for_new_fiscal_year.json L15–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/notification/notification_for_new_fiscal_year/notification_for_new_fiscal_year.json#L15-L34) `<module>`; [fiscal_year.py L146–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L146-L148) `auto_create_fiscal_year`; [notification_for_new_fiscal_year.json L15–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/notification/notification_for_new_fiscal_year/notification_for_new_fiscal_year.json#L15-L16) `<module>`; [notification_for_new_fiscal_year.py L1–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/notification/notification_for_new_fiscal_year/notification_for_new_fiscal_year.py#L1-L3) `get_context`

---

<a id="e-acc-rest-100"></a>

### E-ACC-REST-100 · Restrict subscription runs by the company of their subscription

`permission` · trigger `permission query and permission check (hooks permission_query_conditions and has_permission)` · applies to Process Subscription · confidence high

Process Subscription has no Company field, so company user permissions are applied through its `subscription` link. For a user restricted to certain companies, lists show runs without a subscription and runs whose subscription does not belong to another company. A single record is refused when its subscription has a company outside the allowed ones; for write, submit and cancel the stored subscription link is checked as well as the new one. Users without company restrictions are not limited, and a subscription with no company does not restrict.

**Refused when**

- A record whose subscription belongs to a company the user may not access is denied.

**Evidence** [hooks.py L366–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L366-L366) `<module>`; [hooks.py L387–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L387-L387) `<module>`; [linked_company_permission.py L42–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L42-L47) `<module>`; [linked_company_permission.py L50–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L50-L60) `get_permission_query_conditions`; [linked_company_permission.py L63–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L63-L75) `has_permission`; [linked_company_permission.py L78–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L78-L97) `get_linked_documents`; [linked_company_permission.py L100–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L100-L110) `get_link_criterion`; [company_restriction.py L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L69) `get_allowed_companies`; [process_subscription.py L20–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_subscription/process_subscription.py#L20-L22) `ProcessSubscription`

---

<a id="e-acc-rest-101"></a>

### E-ACC-REST-101 · Block deferred accounting runs in a closed accounting period

`validation` · trigger `validate` · applies to Process Deferred Accounting · confidence high

Process Deferred Accounting is one of the document types guarded against closed periods. On validation, its `posting_date` is compared, both ends included, with enabled Accounting Period records of the same company that mark this document type as closed. If one matches, saving is refused unless the user holds the period's `exempted_role`.

**Refused when**

- A run dated inside a closed period is refused and the period named, unless the user has the exempted role.

**Edge cases**

- When several enabled periods match, only the first row returned by the unordered query decides which `exempted_role` is checked and which period is named.
- A period with no `exempted_role` refuses every user.

**Evidence** [hooks.py L406–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L406-L416) `<module>`; [hooks.py L437–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L437-L439) `<module>`; [accounting_period.py L121–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L121-L153) `validate_accounting_period_on_doc_save`; [process_deferred_accounting.py L28–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L28-L34) `ProcessDeferredAccounting`

---

<a id="e-acc-rest-102"></a>

### E-ACC-REST-102 · Delete deferred accounting runs with an unused company

`state` · trigger `on_trash: Company` · applies to Process Deferred Accounting, Company · confidence high

When a Company is deleted and it has no GL Entry at all, all Process Deferred Accounting records of that company are deleted directly from the table, whatever their document status. If the company has any GL Entry, this cleanup is skipped.

**Evidence** [company.py L939–941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L939-L941) `Company.on_trash`; [process_deferred_accounting.py L30–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L30-L30) `ProcessDeferredAccounting`

---

<a id="e-acc-rest-104"></a>

### E-ACC-REST-104 · Fill the shipping address on buying forms

`defaulting` · trigger `client` · applies to Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

When the `company` handler of the transaction form, which runs its party and pricing setup, runs on a Purchase Order, Purchase Receipt or Purchase Invoice that has a `shipping_address` field with no value, and no item row is marked `delivered_by_supplier`, the browser asks the server for the company shipping address. It passes the company and the current `shipping_address`, then writes the returned name to `shipping_address` and the returned text to `shipping_address_display`. Without a company the form only asks the user to select one. A drop-shipment document skips both the lookup and, in that branch, the follow-up party account and pricing step.

**Conditions**

- The `company` handler of the transaction form is running.
- The document type is one of the three listed, the field exists and is empty.
- For a document with `inter_company_order_reference`, `internal_invoice_reference` or `internal_order_reference` and a follow-up step supplied, the follow-up runs and the server is not asked.

**Refused when**

- With no company selected the user is told to select a company first and nothing is looked up.

**Edge cases**

- An empty server answer leaves both fields unchanged but the follow-up step still runs.

**Evidence** [party.js L392–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L392-L424) `<module>`; [transaction.js L1399–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1399-L1413) `<module>`; [address.py L127–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L127-L129) `get_shipping_address`; [transaction.js L1279–1293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1279-L1293) `<module>`

---

<a id="e-acc-rest-106"></a>

### E-ACC-REST-106 · Offer party linking from the customer and supplier forms

`integration` · trigger `client` · applies to Customer, Supplier, Party Link · confidence high

On a saved record (`__islocal` not set), the Customer and Supplier forms offer a button that opens a one-field dialog only when the default `enable_common_party_accounting` is on and the user may create a Party Link. From a Customer the dialog asks for a Supplier and calls the create method with the Customer as primary party. From a Supplier it asks for a Customer and calls it with the Supplier as primary party. The dialog closes and reports success or failure.

**Conditions**

- The Customer or Supplier is already saved; a new unsaved record never shows the button.
- `enable_common_party_accounting` converts to a non-zero integer and the user has create permission for Party Link.

**Settings**

- `enable_common_party_accounting` controls whether the button is shown.

**Evidence** [customer.js L205–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L205-L215) `<module>`; [customer.js L292–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L292-L330) `<module>`; [supplier.js L170–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.js#L170-L181) `<module>`; [supplier.js L260–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.js#L260-L295) `<module>`; [party_link.py L69–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_link/party_link.py#L69-L79) `create_party_link`; [customer.js L163–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L163-L163) `<module>`; [supplier.js L125–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.js#L125-L129) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-acc-rest-107"></a>

### E-ACC-REST-107 · Reject an invalid company-address selector in the search

`validation` · trigger `api:erpnext.accounts.custom.address.address_query` · applies to Address · confidence high

The address search returns an empty list for any document type other than Address. For Address it parses the optional filters, takes `is_your_company_address` out of them and accepts it only when it is absent or null, or equals 0 or 1 as a number or as a one-character string. Any other value stops the search before any query is run.

**Refused when**

- A company selector outside the accepted values is refused as an invalid company address filter.

**Porting notes**

- This rule covers the same lines as [E-ACC-REST-008](/kb/rules/e-acc-rest-1/#e-acc-rest-008), which also describes the input sanitising done by the decorators.

**Evidence** [address.py L85–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L85-L94) `address_query`

**Tests cited** `TestERPNextAddress.test_address_lookup_preserves_filters_and_permissions`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-108"></a>

### E-ACC-REST-108 · Restrict address pickers on driver and shipment forms

`defaulting` · trigger `client` · applies to Driver, Shipment · confidence high

The Driver form searches `address` with the address search, asking for company addresses when no `transporter` is set and for non-company addresses when one is set. The Shipment form searches its delivery and pickup address fields with the link type and name of the selected party, and sets the company selector to 1 only when the party type is Company and to 0 otherwise. A company address is filled in automatically when `pickup_company` is changed to a non-empty value while `pickup_from_type` is Company, and likewise `delivery_company` with `delivery_to_type`. For that lookup the Shipment form also filters by `address_title` equal to the company, requests one row from position 0 and writes that address name, or an empty value when nothing matches. It writes the result only if the selected company has not changed in the meantime.

**Conditions**

- The filters are those of [E-ACC-REST-009](/kb/rules/e-acc-rest-1/#e-acc-rest-009); the form supplies them.

**Evidence** [driver.js L16–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.js#L16-L23) `<module>`; [shipment.js L5–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L5-L42) `<module>`; [shipment.js L72–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L72-L120) `<module>`; [address.py L83–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L83-L86) `address_query`; [shipment.js L326–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.js#L326-L337) `<module>`

---

<a id="e-acc-rest-109"></a>

### E-ACC-REST-109 · Preset the company link when an address is marked as company owned

`defaulting` · trigger `client` · applies to Address · confidence high

On the Address form, changing `is_your_company_address` first removes every row of the `links` table. When the flag is now set, the form adds one Company row naming the user's default company, limits the link type picker to Company and refreshes the table. When the flag is cleared, the form only re-runs its refresh handling, so the removed rows are not restored.

**Edge cases**

- A user without a default company gets a Company row with no name.

**Evidence** [address.js L4–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/address.js#L4-L24) `<module>`; [address.py L54–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L54-L63) `ERPNextAddress.validate_reference`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-110"></a>

### E-ACC-REST-110 · Reverse the ledger entries of a cancelled deferred accounting run

`posting` · trigger `on_cancel` · applies to Process Deferred Accounting · confidence high

On cancellation the run collects every GL Entry whose `against_voucher_type` is this document type and whose `against_voucher` is this run, with all fields and no filter on the cancelled flag, and passes them to the ledger routine in cancel mode. That routine books a mirror entry for each row by swapping debit and credit in company, account and transaction currency, marks the mirror as cancelled and, unless the immutable ledger is enabled, marks the listed originals as cancelled. When no entry matches, nothing is posted. Under the immutable ledger the mirrors are not marked cancelled, the originals keep their state and the mirrors are dated on the day of cancellation.

**Conditions**

- The run is being cancelled and at least one matching GL Entry exists for any posting to happen.

**Steps**

1. Create the payment ledger reversal and check the accounting period for the collected entries.
2. Check the company frozen date and the period closing date using the posting date and company of the first collected entry, or the cancellation date under the immutable ledger.
3. Mark the originals and insert one mirror entry for each row that has a non-zero debit or credit.

**Settings**

- Company `accounts_frozen_till_date` and `role_allowed_for_frozen_entries` can block the reversal. The immutable ledger setting changes dating and flags.

**Refused when**

- The reversal is refused when the checked date is on or before the company frozen date and the user lacks the allowed role or is Administrator.
- The reversal is refused when the checked date is on or before the end of the last submitted Period Closing Voucher.
- The reversal is refused when the first collected entry falls in an enabled Accounting Period of its company that closes its voucher type, unless the user holds the exempted role of that period.

**Edge cases**

- Only the first collected entry supplies the date and company for the frozen and closed period checks, although the entries can span many invoices and dates.
- Rows already cancelled by an earlier invoice cancellation are also collected and mirrored again.
- Recognition booked through Journal Entries is not collected unless its ledger rows name this run as the against voucher; see [E-ACC-REST-111](/kb/rules/e-acc-rest-1/#e-acc-rest-111).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | the account credited by the recognition entry | the account debited by the recognition entry | the original company and account currency amounts | this is the reversal itself |

**Evidence** [process_deferred_accounting.py L74–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L74-L82) `ProcessDeferredAccounting.on_cancel`; [general_ledger.py L30–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L39) `make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [general_ledger.py L742–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L742-L776) `make_reverse_gl_entries`; [general_ledger.py L803–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L803-L846) `make_reverse_gl_entries`; [general_ledger.py L857–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L857-L870) `check_freezing_date`; [general_ledger.py L887–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L887-L899) `validate_against_pcv`; [general_ledger.py L160–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L160-L192) `validate_accounting_period`

**Tests cited** `TestProcessDeferredAccounting.test_pda_submission_and_cancellation`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-111"></a>

### E-ACC-REST-111 · Block cancellation while submitted journals still point at the run

`validation` · trigger `on_cancel` · applies to Process Deferred Accounting, Journal Entry · confidence high

Cancellation of a deferred accounting run ignores links from GL Entry only. After the cancel handler, the framework looks for other linked records and refuses the cancellation if a submitted one is found. A recognition Journal Entry stores the run in its `process_deferred_accounting` link field, so a submitted journal created by the run has to be cancelled first. Draft and cancelled journals do not block it.

**Refused when**

- The cancellation is refused when a submitted document, such as a recognition Journal Entry, still links to the run; the message names the linked record.

**Porting notes**

- The check runs after the cancel handler, so it depends on the surrounding transaction to undo the ledger reversal when it refuses.

**Evidence** [process_deferred_accounting.py L75–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L75-L75) `ProcessDeferredAccounting.on_cancel`; [document.py L1800–1802](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1800-L1802) `Document.run_post_save_methods`; [delete_doc.py L339–397](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L339-L397) `<module>`; [journal_entry.json L541–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L541-L547) `<module>`; [deferred_revenue.py L704–704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L704-L704) `book_revenue_via_journal_entry`

---

<a id="e-acc-rest-112"></a>

### E-ACC-REST-112 · Test fixture: ensure a test customer

`data-model` · trigger `called-by:AccountsTestMixin` · applies to Customer · confidence high

This test-support helper looks up a Customer by the given name, by default _Test Customer. A missing one is created with type Individual, with `default_currency` set when a currency is given and with one company and receivable account row only when both a company and a default account are given. An existing customer is left unchanged unless both are given, in which case all its `accounts` rows are replaced by that single row and it is saved. The helper records the customer name on the test object.

**Edge cases**

- A currency passed for an existing customer is ignored.

**Porting notes**

- It is used only by automated tests and is not part of the running product.

**Evidence** [accounts_mixin.py L8–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/test/accounts_mixin.py#L8-L40) `AccountsTestMixin.create_customer`

---

<a id="e-acc-rest-113"></a>

### E-ACC-REST-113 · Test fixture: ensure a test supplier

`data-model` · trigger `called-by:AccountsTestMixin` · applies to Supplier · confidence high

This test-support helper looks up a Supplier by name, by default _Test Supplier. A missing one is created with supplier type Individual and supplier group Local, with `default_currency` set when a currency is given. An existing supplier is not changed. In both cases the supplier name is recorded on the test object.

**Porting notes**

- Used only by automated tests.

**Evidence** [accounts_mixin.py L42–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/test/accounts_mixin.py#L42-L54) `AccountsTestMixin.create_supplier`

---

<a id="e-acc-rest-114"></a>

### E-ACC-REST-114 · Test fixture: ensure a test company and derive its names

`data-model` · trigger `called-by:AccountsTestMixin` · applies to Company, Warehouse · confidence high

This test-support helper uses an existing Company with the given name, by default _Test Company with abbreviation _TC, or saves a new one with country India, currency INR and the Standard chart of accounts template. It records the company cost center and builds the expected names of the stores and finished goods warehouses and of the income, cost of goods sold, receivable, cash, payable and retained earnings accounts by appending the abbreviation. These names are not checked for existence. It then records one attribute per Warehouse of the company, named `warehouse_` followed by the lower-cased, trimmed warehouse name with spaces turned into underscores.

**Edge cases**

- The abbreviation is not applied to the Company being saved; it only builds the names.

**Porting notes**

- Used only by automated tests.

**Evidence** [accounts_mixin.py L66–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/test/accounts_mixin.py#L66-L93) `AccountsTestMixin.create_company`; [accounts_mixin.py L152–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/test/accounts_mixin.py#L152-L152) `AccountsTestMixin.create_company`; [accounts_mixin.py L167–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/test/accounts_mixin.py#L167-L171) `AccountsTestMixin.identify_default_warehouses`

---

<a id="e-acc-rest-115"></a>

### E-ACC-REST-115 · Test fixture: ensure deferral, bank and advance accounts

`data-model` · trigger `called-by:AccountsTestMixin` · applies to Account · confidence high

As part of preparing a test company, the helper ensures five accounts named with the company abbreviation: Deferred Revenue under Current Liabilities, Deferred Expense under Current Assets, a Bank account called HDFC under Bank Accounts, Advance Received under Current Liabilities with type Receivable, and Advance Paid under Current Assets with type Payable. An account that already exists by that name is reused as it is; a missing one is created under its parent with the listed type, or no type for the two deferral accounts.

**Porting notes**

- Used only by automated tests.

**Evidence** [accounts_mixin.py L94–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/test/accounts_mixin.py#L94-L150) `AccountsTestMixin.create_company`

---

<a id="e-acc-rest-116"></a>

### E-ACC-REST-116 · Test fixture: switch advance-as-liability booking

`data-model` · trigger `called-by:AccountsTestMixin` · applies to Company · confidence high

One test-support helper turns on `book_advance_payments_in_separate_party_account` on the test company and sets `default_advance_received_account` and `default_advance_paid_account` to the prepared advance accounts. The other turns the switch off and clears both default accounts. Each saves the Company.

**Porting notes**

- Used only by automated tests.

**Evidence** [accounts_mixin.py L154–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/test/accounts_mixin.py#L154-L159) `AccountsTestMixin.enable_advance_as_liability`; [accounts_mixin.py L161–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/test/accounts_mixin.py#L161-L165) `AccountsTestMixin.disable_advance_as_liability`

---

<a id="e-acc-rest-117"></a>

### E-ACC-REST-117 · Test fixture: ensure foreign-currency party accounts

`data-model` · trigger `called-by:AccountsTestMixin` · applies to Account · confidence high

Two test-support helpers ensure an account in USD for the test company. One creates Debtors USD of type Receivable under Accounts Receivable, the other Creditors USD of type Payable under Accounts Payable, both parent names carrying the company abbreviation. An account with the same account name and company is reused without changes. The account identifier is recorded on the test object.

**Porting notes**

- Used only by automated tests.

**Evidence** [accounts_mixin.py L173–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/test/accounts_mixin.py#L173-L193) `AccountsTestMixin.create_usd_receivable_account`; [accounts_mixin.py L195–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/test/accounts_mixin.py#L195-L215) `AccountsTestMixin.create_usd_payable_account`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-118"></a>

### E-ACC-REST-118 · Test fixture: delete the company's test records

`data-model` · trigger `called-by:AccountsTestMixin` · applies to GL Entry, Payment Ledger Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry, Sales Order, Exchange Rate Revaluation, Bank Account, Bank Transaction · confidence high

This test-support helper deletes, directly in the database, every row of the test company in GL Entry, Payment Ledger Entry, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry, Sales Order, Exchange Rate Revaluation, Bank Account and Bank Transaction, in that order. No document status is considered and no cancellation or deletion hooks run.

**Edge cases**

- Child table rows are not deleted by this statement.

**Porting notes**

- Destructive and used only by automated tests; it must never be exposed in a running product.

**Evidence** [accounts_mixin.py L217–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/test/accounts_mixin.py#L217-L231) `AccountsTestMixin.clear_old_entries`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rest-119"></a>

### E-ACC-REST-119 · Loop over recognition periods, skip negligible ones and shift out of frozen books

`automation` · trigger `on_submit: Process Deferred Accounting` · applies to Process Deferred Accounting, Sales Invoice, Purchase Invoice · confidence high

For each deferred invoice row the run books one monthly slice at a time and repeats until the slice end reaches the run cutoff or the slice was final. When the account amount is zero, or the company-currency amount rounds to zero at the precision of the GL Entry `debit` field, nothing is posted and the next slice starts after this slice end. When the slice end is on or before the company frozen date (`accounts_frozen_till_date`), the posting is dated on the last day of the month that contains the day after the frozen date, and the next slice still starts after the original slice end. Otherwise the posting is dated on the slice end and the next slice start is read again from the booking history.

**Conditions**

- The row has usable slice dates.
- Another slice is attempted only while the slice end is earlier than the cutoff and the slice is not final.
- A posting that fails stops the row.

**Steps**

1. Compute the slice dates and the amounts.
2. Skip a negligible slice, otherwise choose the posting date.
3. Post through a Journal Entry or directly, according to the accounts setting.
4. Stop on failure, otherwise continue with the next slice.

**Settings**

- Company `accounts_frozen_till_date` moves the posting date. No role exemption is applied in this choice.

**Edge cases**

- Because a frozen-period posting carries a later date, a later run that reads the history resumes after that date, so unbooked slices lying before it are passed over until the final slice books the residual.
- A period with no usable dates ends the row.

**Evidence** [deferred_revenue.py L437–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L437-L453) `book_deferred_income_or_expense`; [deferred_revenue.py L482–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L482-L492) `book_deferred_income_or_expense`; [deferred_revenue.py L524–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L524-L535) `book_deferred_income_or_expense`; [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`

**Tests cited** `TestProcessDeferredAccounting.test_period_with_base_amount_rounding_to_zero_is_skipped`

---

<a id="e-acc-rest-120"></a>

### E-ACC-REST-120 · Post a recognition slice directly to the general ledger

`posting` · trigger `on_submit: Process Deferred Accounting` · applies to Process Deferred Accounting, Sales Invoice, Purchase Invoice · confidence high

When deferred entries are not booked through Journal Entries, each slice creates two GL Entry rows that carry the invoice as voucher and the run as the against voucher. For a Sales Invoice the deferred revenue account of the row is debited and its income account is credited, with the customer as the against party and the invoice project. For a Purchase Invoice the expense account of the row is debited and its deferred expense account is credited, with the supplier as the against party and the row project. Both legs carry the company-currency amount, the account-currency amount, the row cost center, the row name as `voucher_detail_no` and the chosen posting date, and they are passed to the ledger routine with merging enabled.

**Conditions**

- The setting `book_deferred_entries_via_journal_entry` is off.
- The amount is not zero.
- The ledger routine runs in cancel mode only if the invoice has `docstatus` 2.

**Settings**

- Accounts Settings `book_deferred_entries_via_journal_entry` selects direct posting when off.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | deferred revenue account (sales) or expense account (purchase) | income account (sales) or deferred expense account (purchase) | slice amount in company currency, with the account-currency amount alongside | cancelling the run mirrors these rows, see E-ACC-REST-110 |

**Evidence** [deferred_revenue.py L455–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L455-L461) `book_deferred_income_or_expense`; [deferred_revenue.py L508–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L508-L522) `book_deferred_income_or_expense`; [deferred_revenue.py L537–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L537-L539) `book_deferred_income_or_expense`; [deferred_revenue.py L630–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L630-L670) `make_gl_entries`; [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`

**Tests cited** `TestProcessDeferredAccounting.test_creation_of_ledger_entry_on_submit`

---

<a id="e-acc-rest-121"></a>

### E-ACC-REST-121 · Book a recognition slice through a Journal Entry

`posting` · trigger `on_submit: Process Deferred Accounting` · applies to Process Deferred Accounting, Journal Entry, Sales Invoice, Purchase Invoice · confidence high

When deferred entries are booked through Journal Entries, each slice creates a Journal Entry of voucher type Deferred Revenue for a sale or Deferred Expense for a purchase, dated on the chosen posting date, in the invoice company and linked to the run in `process_deferred_accounting`. It has one credit row and one debit row for the same accounts and amounts as the direct posting in [E-ACC-REST-120](/kb/rules/e-acc-rest-1/#e-acc-rest-120). Each row references the invoice and the invoice row, and carries the single recognition account currency, the cost center, the project and the value of every active accounting dimension of the invoice row. The entry is saved, and it is submitted only when the submit setting is on; otherwise it stays a draft that still counts as booked ([E-ACC-REST-094](/kb/rules/e-acc-rest-1/#e-acc-rest-094)).

**Conditions**

- The setting `book_deferred_entries_via_journal_entry` is on.
- The amount is not zero.

**Settings**

- Accounts Settings `book_deferred_entries_via_journal_entry` selects this path.
- Accounts Settings `submit_journal_entries` decides between submitted and draft entries.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | deferred revenue account (sales) or expense account (purchase) | income account (sales) or deferred expense account (purchase) | slice amount in company currency, with the account-currency amount alongside; posted when the journal is submitted | cancel the Journal Entry itself, see E-ACC-REST-111 |

**Evidence** [deferred_revenue.py L493–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L493-L507) `book_deferred_income_or_expense`; [deferred_revenue.py L537–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L537-L540) `book_deferred_income_or_expense`; [deferred_revenue.py L697–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L697-L744) `book_revenue_via_journal_entry`; [deferred_revenue.py L455–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L455-L461) `book_deferred_income_or_expense`; [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`

---

<a id="e-acc-rest-122"></a>

### E-ACC-REST-122 · Undo only the failed posting and keep the run

`automation` · trigger `on_submit: Process Deferred Accounting` · applies to Process Deferred Accounting, Sales Invoice, Purchase Invoice · confidence high

Each recognition posting runs inside its own database savepoint. If it raises any error, the run rolls back to the savepoint, discards the messages and queued side effects of the attempt, logs the error against the invoice, sets the flag `deferred_accounting_error` and stops booking that invoice row only; other rows and invoices continue. A successful posting is committed at once, except in automated tests.

**Conditions**

- The failure arises inside the posting itself.

**Refused when**

- A posting failure is not raised to the caller; it is logged and later reported by email ([E-ACC-REST-084](/kb/rules/e-acc-rest-1/#e-acc-rest-084)).

**Edge cases**

- Errors raised while selecting invoices or calculating dates and amounts are outside this handling and stop the run.
- Postings committed before such an error remain.

**Porting notes**

- Commits inside the submission of the run mean the run and its ledger rows are not one atomic transaction.

**Evidence** [deferred_revenue.py L746–761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L746-L761) `post_deferred_entry`; [deferred_revenue.py L524–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L524-L526) `book_deferred_income_or_expense`; [linked_with.py L730–752](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/linked_with.py#L730-L752) `discard_side_effects_since`; [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`

**Tests cited** `TestProcessDeferredAccounting.test_failed_invoice_does_not_stop_other_invoices`, `TestProcessDeferredAccounting.test_failed_first_posting_keeps_the_run`

---
