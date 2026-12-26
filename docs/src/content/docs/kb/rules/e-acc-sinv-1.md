---
title: "E-ACC-SINV: rules 001 to 120"
description: "Rule catalogue for Sales invoice and point of sale, part 1 of 7."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 7 for [Sales invoice and point of sale](/kb/accounting/e-acc-sinv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-sinv-001"></a>

### E-ACC-SINV-001 · Settings validation order

`validation` · trigger `validate` · applies to POS Settings · confidence high

On a change from the previous invoice type, POS Settings checks whether switching is safe. Regardless of change it checks duplicate then invalid invoice fields, then duplicate then invalid search fields. The comparison assumes a previous settings document exists.

**Conditions**

- Only a change from the previous invoice type triggers the switching checks.
- Field checks run on every validation.

**Evidence** [pos_settings.py L67–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L67-L76) `POSSettings.validate`

---

<a id="e-acc-sinv-002"></a>

### E-ACC-SINV-002 · Open shift blocks mode change

`validation` · trigger `validate` · applies to POS Settings · confidence high

When the invoice type changes, any submitted opening marked Open blocks either direction across companies. Only a switch to Sales Invoice then checks outstanding consolidation work.

**Conditions**

- When the invoice type changes, any submitted opening marked Open blocks either direction across companies.
- Only a switch to Sales Invoice then checks outstanding consolidation work.

**Settings**

- POS Settings `invoice_type` selects the document used for checkout.

**Refused when**

- An open submitted shift prevents the switch and the user is asked to keep the invoice type.

**Evidence** [pos_settings.py L70–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L70-L71) `POSSettings.validate`; [pos_settings.py L78–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L78-L91) `POSSettings.validate_invoice_type`

---

<a id="e-acc-sinv-003"></a>

### E-ACC-SINV-003 · Finish consolidation before switching

`validation` · trigger `validate` · applies to POS Settings · confidence high

Before switching to Sales Invoice, find up to 10 submitted POS invoices without `consolidated_invoice`. An empty result permits the change.

**Conditions**

- Before switching to Sales Invoice, find up to 10 submitted POS invoices without `consolidated_invoice`.

**Refused when**

- If any remain, identify them and require consolidation through closing or a merge log first.

**Evidence** [pos_settings.py L90–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L90-L91) `POSSettings.validate_invoice_type`; [pos_settings.py L93–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L93-L108) `POSSettings.validate_unconsolidated_pos_invoices`

**Tests cited** `TestPOSClosingEntry.test_invoice_type_switch_requires_all_pos_invoices_to_be_consolidated`, `TestPOSSettings.test_invoice_type_cannot_switch_to_sales_invoice_with_unconsolidated_pos_invoices`

**Audit** round 1: faithful

---

<a id="e-acc-sinv-004"></a>

### E-ACC-SINV-004 · Unique invoice fields

`validation` · trigger `validate` · applies to POS Settings · confidence high

Count invoice field names across rows. A count above one stops validation on the first duplicate encountered in the unordered duplicate set.

**Conditions**

- The same field name occurs more than once in the configured invoice rows.

**Refused when**

- A repeated name is identified as already configured.

**Evidence** [pos_settings.py L110–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L110-L118) `POSSettings.validate_duplicate_invoice_fields`

---

<a id="e-acc-sinv-005"></a>

### E-ACC-SINV-005 · Synchronize checkout field definitions

`validation` · trigger `validate` · applies to POS Settings · confidence high

Skip field synchronization without an invoice type. Otherwise resolve each name on the selected type and overwrite label, type and options from metadata. Exclude section, column and tab breaks, attachment galleries, HTML, both table types, images, folds, headings and Vue components, but allow buttons.

**Conditions**

- Skip field synchronization without an invoice type.
- Otherwise resolve each name on the selected type and overwrite label, type and options from metadata.

**Refused when**

- A missing or excluded field stops the save with its row, name and invoice type.

**Evidence** [pos_settings.py L120–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L120-L140) `POSSettings.validate_invoice_fields`; [pos_settings.py L175–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L175-L176) `is_valid_invoice_field`; [__init__.py L53–66](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L53-L66) `<module>`

**Tests cited** `TestPOSSettings.test_invoice_field_is_validated_against_invoice_type`, `TestPOSSettings.test_field_common_to_both_invoice_types_is_allowed`, `TestPOSSettings.test_unknown_invoice_field_is_not_allowed`, `TestPOSSettings.test_layout_invoice_field_is_not_allowed`, `TestPOSSettings.test_invoice_field_properties_are_set_from_the_invoice`, `TestPOSSettings.test_invoice_fields_are_skipped_when_no_invoice_type_is_selected`

---

<a id="e-acc-sinv-006"></a>

### E-ACC-SINV-006 · Unique search keys

`validation` · trigger `validate` · applies to POS Settings · confidence high

Each search row must name a different field. The check compares stored names rather than translated labels.

**Conditions**

- Each search row must name a different field.

**Refused when**

- A repeated field name stops the save and identifies the duplicate.

**Evidence** [pos_settings.py L142–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L142-L150) `POSSettings.validate_duplicate_pos_search_fields`

**Tests cited** `TestPOSSettings.test_duplicate_search_fields_are_not_allowed`

---

<a id="e-acc-sinv-007"></a>

### E-ACC-SINV-007 · Bind search option to field

`validation` · trigger `validate` · applies to POS Settings · confidence high

Resolve each stored field name against eligible Item fields. The option must exactly equal the metadata label followed by a space and the field name in parentheses.

**Conditions**

- The option must exactly equal the metadata label followed by a space and the field name in parentheses.

**Refused when**

- A missing or ineligible key is rejected with its row and key.
- A different option, including a bare label, is rejected with the row, supplied option and expected key.

**Evidence** [pos_settings.py L152–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L152-L172) `POSSettings.validate_pos_search_fields`; [pos_settings.py L187–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L187-L189) `get_search_field_option`

**Tests cited** `TestPOSSettings.test_searchable_item_field_is_allowed`, `TestPOSSettings.test_unknown_search_field_is_not_allowed`, `TestPOSSettings.test_search_field_without_a_fieldname_is_not_allowed`, `TestPOSSettings.test_search_field_option_must_match_its_fieldname`, `TestPOSSettings.test_bare_label_is_not_accepted_as_a_search_field`

---

<a id="e-acc-sinv-008"></a>

### E-ACC-SINV-008 · Eligible Item metadata

`permission` · trigger `called-by:get_pos_search_field_options` · applies to POS Settings · confidence high

Keep Item fields of type Data, Link, Dynamic Link, Long Text, Select, Small Text, Text or Text Editor in metadata order. Exclude `naming_series`, `item_code`, `item_name`, `stock_uom`, `asset_naming_series`, `default_material_request_type`, `valuation_method`, `warranty_period`, `weight_uom`, `batch_number_series`, `serial_no_series`, `purchase_uom`, `customs_tariff_number`, `sales_uom`, `deferred_revenue_account`, `deferred_expense_account`, `quality_inspection_template`, route, slideshow, `website_image_alt`, thumbnail and `web_long_description`.

**Evidence** [pos_settings.py L11–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L11-L46) `<module>`; [pos_settings.py L179–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L179-L184) `get_searchable_item_fields`

**Tests cited** `TestPOSSettings.test_excluded_search_field_is_not_allowed`, `TestPOSSettings.test_search_field_of_unsearchable_type_is_not_allowed`

---

<a id="e-acc-sinv-009"></a>

### E-ACC-SINV-009 · Expose search choices

`permission` · trigger `api:erpnext.accounts.doctype.pos_settings.pos_settings.get_pos_search_field_options` · applies to POS Settings · confidence high

Require POS Settings permission before returning eligible field options paired with their internal names. Each display option qualifies the label with the parenthesized name.

**Conditions**

- Require POS Settings permission before returning eligible field options paired with their internal names.

**Refused when**

- Failure of the settings permission check denies access to the options.

**Evidence** [pos_settings.py L187–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L187-L189) `get_search_field_option`; [pos_settings.py L193–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_settings/pos_settings.py#L193-L199) `get_pos_search_field_options`

---

<a id="e-acc-sinv-010"></a>

### E-ACC-SINV-010 · Profile terms and validation order

`validation` · trigger `validate` · applies to POS Profile · confidence high

If a terms template is set, read its cached definition and require enabled selling terms. Then check disabling, defaults, company links, write-offs, duplicate groups, tenders and dimensions in that order.

**Conditions**

- If a terms template is set, read its cached definition and require enabled selling terms.

**Refused when**

- A disabled template is identified and refused.
- A template without selling applicability is refused for sales.

**Evidence** [pos_profile.py L78–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L78-L86) `POSProfile.validate`; [terms_and_conditions.py L187–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L187-L198) `validate_terms_and_conditions`

---

<a id="e-acc-sinv-011"></a>

### E-ACC-SINV-011 · Required dimensions

`validation` · trigger `validate` · applies to POS Profile · confidence high

For each dimension check matching the profile company, require a truthy profile value if mandatory for either profit and loss or balance sheet accounts. Ignore other companies and optional dimensions. The lookup joins enabled dimensions to their detail rows and reuses copies only while both caches still hold the same result.

**Conditions**

- For each dimension check matching the profile company, require a truthy profile value if mandatory for either profit and loss or balance sheet accounts.

**Settings**

- Dimension flags `mandatory_for_pl` and `mandatory_for_bs` independently require a value.

**Refused when**

- Identify the missing dimension and require it on the profile.

**Evidence** [pos_profile.py L88–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L88-L104) `POSProfile.validate_accounting_dimensions`; [accounting_dimension.py L318–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L318-L332) `get_checks_for_pl_and_bs_accounts`

**Tests cited** `TestPOSClosingEntry.test_pos_closing_for_required_accounting_dimension_in_pos_profile`

---

<a id="e-acc-sinv-012"></a>

### E-ACC-SINV-012 · Protect live profiles

`validation` · trigger `validate` · applies to POS Profile · confidence high

Check only an existing profile changing to disabled. Look for an Open opening by profile regardless of submission state. Creation already disabled and subsequent unchanged saves bypass the check.

**Conditions**

- Check only an existing profile changing to disabled.

**Refused when**

- A live session prevents disabling its profile.

**Evidence** [pos_profile.py L106–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L106-L119) `POSProfile.validate_disabled`

**Tests cited** `TestPOSProfile.test_disabled_pos_profile_creation`, `TestPOSProfile.test_disabled_pos_profile_after_opening`, `TestPOSProfile.test_disabled_pos_profile_after_completing_session`

---

<a id="e-acc-sinv-013"></a>

### E-ACC-SINV-013 · Default profile per user and company

`validation` · trigger `validate` · applies to POS Profile · confidence high

For each user row find other enabled profiles in the company marking that user default. A nondefault row with no alternative generates a warning suggesting the row be marked default. Otherwise leave the choice alone. A user marked as default cannot have another enabled default in the same company. The error identifies the first matching alternative without explicit ordering or a limit.

**Conditions**

- For each user row find other enabled profiles in the company marking that user default.
- Otherwise leave the choice alone.

**Refused when**

- A default row with an existing alternative fails and identifies that profile and user.

**Porting notes**

- Separate reads do not serialize concurrent default assignments.

**Evidence** [pos_profile.py L121–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L121-L145) `POSProfile.validate_default_profile`

---

<a id="e-acc-sinv-014"></a>

### E-ACC-SINV-014 · Company ownership of profile links

`validation` · trigger `validate` · applies to POS Profile · confidence high

Check each supplied income and expense account, cost center and warehouse by type, name and profile company. Skip empty links.

**Conditions**

- Skip empty links.

**Refused when**

- A missing match stops saving and identifies the link and expected company.

**Evidence** [pos_profile.py L147–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L147-L159) `POSProfile.validate_all_link_fields`

---

<a id="e-acc-sinv-015"></a>

### E-ACC-SINV-015 · Validate write-off destinations

`validation` · trigger `validate` · applies to POS Profile · confidence high

For each nonempty write-off account and write-off cost center check company first and then reject groups. The account additionally needs a cached report classification of Profit and Loss.

**Conditions**

- For each nonempty write-off account and write-off cost center check company first and then reject groups.

**Refused when**

- A company mismatch identifies the offending destination and company.
- A group destination is refused with its field label.
- An account outside profit and loss is refused as an invalid write-off account.

**Evidence** [pos_profile.py L161–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L161-L178) `POSProfile.validate_write_off_settings`

**Tests cited** `TestPOSProfile.test_write_off_fields_reject_groups`, `TestPOSProfile.test_write_off_fields_reject_other_company`

---

<a id="e-acc-sinv-016"></a>

### E-ACC-SINV-016 · Unique profile groups

`validation` · trigger `validate` · applies to POS Profile · confidence high

Compare each of the item and customer group lists with its own distinct set. Check items first and permit overlap between different lists.

**Conditions**

- Each group table is tested for repetitions within that table.

**Refused when**

- A repeated item group stops saving with an item group warning.
- A repeated customer group stops saving with a customer group warning.

**Evidence** [pos_profile.py L180–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L180-L193) `POSProfile.validate_duplicate_groups`

---

<a id="e-acc-sinv-017"></a>

### E-ACC-SINV-017 · Select a single default tender

`validation` · trigger `validate` · applies to POS Profile · confidence high

Require payment rows and exactly one truthy default among them. No preference is inferred from row order.

**Conditions**

- Require payment rows and exactly one truthy default among them.

**Refused when**

- An empty table requires adding a method.
- No marked default requires choosing one.
- Multiple marked defaults require reducing the selection to one.

**Evidence** [pos_profile.py L195–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L195-L204) `POSProfile.validate_payment_methods`

---

<a id="e-acc-sinv-018"></a>

### E-ACC-SINV-018 · Tender accounts by company

`validation` · trigger `validate` · applies to POS Profile · confidence high

Look up each mode’s default account for the profile company and collect links to all deficient modes. Continue when every mode resolves.

**Conditions**

- Continue when every mode resolves.

**Refused when**

- Any missing account blocks saving and requests cash or bank defaults for the listed methods.

**Edge cases**

- The singular branch compares a list to a number and therefore uses plural wording even for one.

**Evidence** [pos_profile.py L206–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L206-L222) `POSProfile.validate_payment_methods`

---

<a id="e-acc-sinv-019"></a>

### E-ACC-SINV-019 · Rebuild checkout preferences

`defaulting` · trigger `on_update/on_trash` · applies to POS Profile · confidence high

On update or deletion clear the `is_pos` default and read all default profile user rows. Set it to 1 for each named user and globally for a blank user. Deletion requests exclusion of the current profile.

**Conditions**

- Set it to 1 for each named user and globally for a blank user.

**Steps**

1. On update or deletion clear the `is_pos` default and read all default profile user rows.
2. Set it to 1 for each named user and globally for a blank user.
3. Deletion requests exclusion of the current profile.

**Edge cases**

- The deletion predicate compares the child name to the profile name. The query does not filter disabled profiles.

**Evidence** [pos_profile.py L224–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L224-L225) `POSProfile.on_update`; [pos_profile.py L227–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L227-L228) `POSProfile.on_trash`; [pos_profile.py L230–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L230-L246) `POSProfile.set_defaults`

**Audit** round 1: faithful

---

<a id="e-acc-sinv-020"></a>

### E-ACC-SINV-020 · Resolve profile item scope

`permission` · trigger `called-by:get_item_group_condition` · applies to POS Profile · confidence high

Load the cached profile and collect nodes under each configured item group, intersecting with the permitted nodes only when permissions supply a nonempty list. If the result is empty but permitted nodes exist, use all permitted nodes. Return distinct raw names with no guaranteed order.

**Conditions**

- Load the cached profile and collect nodes under each configured item group, intersecting with the permitted nodes only when permissions supply a nonempty list.
- If the result is empty but permitted nodes exist, use all permitted nodes.

**Edge cases**

- Even a disjoint configured scope falls back to the permitted list.

**Evidence** [pos_profile.py L249–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L249-L271) `get_item_groups`

---

<a id="e-acc-sinv-021"></a>

### E-ACC-SINV-021 · Expand group permissions

`permission` · trigger `called-by:get_item_groups` · applies to POS Profile · confidence high

Return an empty list when no documents are expressly permitted. For each permitted leaf append its name. For a group include every node whose left bound is at least the root’s and right bound at most the root’s, ordered by ascending left bound, including the root.

**Conditions**

- Return an empty list when no documents are expressly permitted.
- For each permitted leaf append its name.

**Evidence** [pos_profile.py L274–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L274-L287) `get_permitted_nodes`; [pos_profile.py L290–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L290-L296) `get_child_nodes`

---

<a id="e-acc-sinv-022"></a>

### E-ACC-SINV-022 · Find selectable profiles

`permission` · trigger `api:erpnext.accounts.doctype.pos_profile.pos_profile.pos_profile_query` · applies to POS Profile · confidence high

Use the session user and supplied company or user default. Return an empty mapping if permission-aware profile listing finds none. Search allowed enabled profiles by company and name containing the input, requiring a matching user row and applying offset and page length. If that page is empty repeat with a left join for absent, null or blank users without pagination. Neither search orders or deduplicates the joined names. Repeated user rows can therefore consume several positions.

**Conditions**

- Return an empty mapping if permission-aware profile listing finds none.
- If that page is empty repeat with a left join for absent, null or blank users without pagination.

**Porting notes**

- The query sanitization decorator runs before selection. Joined rows are not deduplicated.

**Evidence** [pos_profile.py L299–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_profile/pos_profile.py#L299-L341) `pos_profile_query`

---

<a id="e-acc-sinv-023"></a>

### E-ACC-SINV-023 · Opening lifecycle

`state` · trigger `validate/on_submit/on_cancel` · applies to POS Opening Entry · confidence high

Validate the profile and cashier, exclusive assignments, balances and accounts before deriving status. Draft is the baseline. Submitted openings are Open without a closing link and Closed with one. Cancellation means Cancelled. Submission and cancellation request persistence and cancellation broadcasts the operation on the opening-specific channel.

**Conditions**

- Validate the profile and cashier, exclusive assignments, balances and accounts before deriving status.
- Submitted openings are Open without a closing link and Closed with one.

**Steps**

1. Validate the profile and cashier, exclusive assignments, balances and accounts before deriving status.
2. Draft is the baseline.
3. Submitted openings are Open without a closing link and Closed with one.
4. Cancellation means Cancelled.
5. Submission and cancellation request persistence and cancellation broadcasts the operation on the opening-specific channel.

**Evidence** [pos_opening_entry.py L38–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L38-L44) `POSOpeningEntry.validate`; [pos_opening_entry.py L133–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L133-L134) `POSOpeningEntry.on_submit`; [pos_opening_entry.py L139–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L139-L145) `POSOpeningEntry.on_cancel`; [status_updater.py L167–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L167-L172) `<module>`

**Tests cited** `TestPOSOpeningEntry.test_pos_opening_entry`, `TestPOSOpeningEntry.test_cancel_pos_opening_entry_without_invoices`

---

<a id="e-acc-sinv-024"></a>

### E-ACC-SINV-024 · Validate opening identities

`validation` · trigger `validate` · applies to POS Opening Entry · confidence high

Resolve the profile, require an enabled profile from the opening company, then check the integer enabled flag of the cashier before testing membership.

**Conditions**

- Resolve the profile, require an enabled profile from the opening company, then check the integer enabled flag of the cashier before testing membership.

**Refused when**

- An unknown profile is identified as missing.
- A disabled profile cannot open a shift.
- A different company is reported against the profile.
- A false or absent user enablement value requires a valid active cashier.

**Evidence** [pos_opening_entry.py L46–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L46-L65) `POSOpeningEntry.validate_pos_profile_and_cashier`

**Tests cited** `TestPOSOpeningEntry.test_pos_opening_entry_on_disabled_pos`

---

<a id="e-acc-sinv-025"></a>

### E-ACC-SINV-025 · Allow shared tills

`permission` · trigger `validate` · applies to POS Opening Entry · confidence high

Restrict access to listed cashiers only if the profile has user rows and every row has a user. An empty list or any blank row admits unlisted cashiers. The lookup restricts both the profile name and the parent type to the selected POS Profile.

**Conditions**

- Restrict access to listed cashiers only if the profile has user rows and every row has a user.

**Refused when**

- An outsider on a fully specified list is refused and told which profile excludes the cashier.

**Evidence** [pos_opening_entry.py L67–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L67-L79) `POSOpeningEntry.validate_cashier_of_pos_profile`

**Tests cited** `TestPOSOpeningEntry.test_user_not_in_pos_profile_cannot_open_session`, `TestPOSOpeningEntry.test_blank_user_row_keeps_pos_profile_open_to_every_user`, `TestPOSOpeningEntry.test_blank_user_row_lets_unlisted_user_open_session`

---

<a id="e-acc-sinv-026"></a>

### E-ACC-SINV-026 · Reserve the profile

`validation` · trigger `validate` · applies to POS Opening Entry · confidence high

An opening marked Open reserves its profile irrespective of cashier. No company or document status predicate further limits this check. The existence check does not exclude the current opening.

**Conditions**

- An opening for the profile already has Open status.

**Refused when**

- A second opening for that profile requires closing or cancelling the current session first.

**Porting notes**

- The existence check alone cannot serialize simultaneous opens.

**Evidence** [pos_opening_entry.py L81–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L81-L88) `POSOpeningEntry.check_open_pos_exists`

**Tests cited** `TestPOSOpeningEntry.test_multiple_pos_opening_entries_for_same_pos_profile`, `TestPOSOpeningEntry.test_multiple_pos_opening_entry_for_same_pos_profile_by_multiple_user`

---

<a id="e-acc-sinv-027"></a>

### E-ACC-SINV-027 · Reserve the cashier

`validation` · trigger `validate` · applies to POS Opening Entry · confidence high

Search all Open openings for the selected user. A different profile does not release a busy cashier. The existence check has no company, submission or self exclusion.

**Conditions**

- An opening for the user already has Open status.

**Refused when**

- An existing assignment blocks opening and tells the operator the cashier is occupied.

**Evidence** [pos_opening_entry.py L90–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L90-L95) `POSOpeningEntry.check_user_already_assigned`

**Tests cited** `TestPOSOpeningEntry.test_multiple_pos_opening_entry_for_multiple_pos_profiles`, `TestPOSOpeningEntry.test_user_assignment_to_multiple_pos_profile`

---

<a id="e-acc-sinv-028"></a>

### E-ACC-SINV-028 · Opening cash integrity

`validation` · trigger `validate` · applies to POS Opening Entry · confidence high

For each balance convert the opening amount to a number and require it to be nonnegative. Record each mode in a set after checking for prior use. Zero is permitted.

**Conditions**

- For each balance convert the opening amount to a number and require it to be nonnegative.
- Record each mode in a set after checking for prior use.

**Refused when**

- A negative amount fails with the row and mode.
- A repeated mode fails with the duplicate row and mode.

**Evidence** [pos_opening_entry.py L97–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L97-L112) `POSOpeningEntry.validate_balance_details`

**Tests cited** `TestPOSOpeningEntry.test_negative_or_duplicate_opening_balance_is_refused`

---

<a id="e-acc-sinv-029"></a>

### E-ACC-SINV-029 · Opening account readiness

`validation` · trigger `validate` · applies to POS Opening Entry · confidence high

For every named opening mode require a default account for the opening company. Collect all missing modes and skip unnamed rows.

**Conditions**

- For every named opening mode require a default account for the opening company.
- Collect all missing modes and skip unnamed rows.

**Refused when**

- Any missing account blocks opening and lists links for setting cash or bank defaults.

**Edge cases**

- A list is compared to an integer so even one failure gets plural wording.

**Evidence** [pos_opening_entry.py L114–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L114-L131) `POSOpeningEntry.validate_payment_method_account`

---

<a id="e-acc-sinv-030"></a>

### E-ACC-SINV-030 · Prevent orphaned sales

`validation` · trigger `before_cancel` · applies to POS Opening Entry · confidence high

Query the session invoice service from the opening timestamp through the current instant for the opening profile and user. Permit cancellation only when its invoice list is empty. The service checks profile and Sales Invoice access first and also checks POS Invoice access in receipt mode.

**Conditions**

- Permit cancellation only when its invoice list is empty.

**Refused when**

- If invoices remain, tell the operator that unconsolidated transactions block cancellation.

**Evidence** [pos_opening_entry.py L136–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L136-L137) `POSOpeningEntry.before_cancel`; [pos_opening_entry.py L147–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_opening_entry/pos_opening_entry.py#L147-L157) `POSOpeningEntry.check_poe_is_cancellable`; [pos_closing_entry.py L323–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L323-L332) `<module>`

**Tests cited** `TestPOSOpeningEntry.test_cancel_pos_opening_entry_without_invoices`, `TestPOSOpeningEntry.test_cancel_pos_opening_entry_with_invoice`

---

<a id="e-acc-sinv-031"></a>

### E-ACC-SINV-031 · Closing clock and mode

`defaulting` · trigger `validate` · applies to POS Closing Entry · confidence high

Supply today for a false posting date and the current time only for a null or empty time. Preserve supplied values including midnight. Read `invoice_type` from POS Settings before checking the opening and invoice tables.

**Conditions**

- Supply today for a false posting date and the current time only for a null or empty time.
- Read `invoice_type` from POS Settings before checking the opening and invoice tables.

**Steps**

1. Supply today for a false posting date and the current time only for a null or empty time.
2. Preserve supplied values including midnight.
3. Read `invoice_type` from POS Settings before checking the opening and invoice tables.

**Evidence** [pos_closing_entry.py L61–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L61-L65) `POSClosingEntry.validate`; [pos_closing_entry.py L67–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L67-L71) `POSClosingEntry.set_posting_date_and_time`; [pos_closing_entry.py L73–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L73-L74) `POSClosingEntry.fetch_invoice_type`

**Tests cited** `TestPOSClosingEntry.test_backdated_pos_session`

---

<a id="e-acc-sinv-032"></a>

### E-ACC-SINV-032 · Check linked opening

`validation` · trigger `validate` · applies to POS Closing Entry · confidence high

The referenced opening must currently have status Open. Missing records also fail this lookup. Reject a missing or non-open entry.

**Conditions**

- The referenced opening must currently have status Open.

**Refused when**

- A missing or non-open session requires choosing an open entry.

**Evidence** [pos_closing_entry.py L76–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L76-L78) `POSClosingEntry.validate_pos_opening_entry`

---

<a id="e-acc-sinv-033"></a>

### E-ACC-SINV-033 · Choose closing tables

`validation` · trigger `validate` · applies to POS Closing Entry · confidence high

In POS Invoice mode check duplicate and invalid POS references first. Always check duplicate and invalid Sales Invoice references afterwards, including in POS Invoice mode. Reject any POS references in direct sales mode. If the configured value matches neither mode, only the Sales Invoice checks run.

**Conditions**

- POS Invoice mode enables both reference tables.
- Sales Invoice mode excludes receipt references.

**Settings**

- POS Settings `invoice_type` governs the POS table.

**Refused when**

- In Sales Invoice mode any POS reference is rejected as incompatible.

**Evidence** [pos_closing_entry.py L80–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L80-L90) `POSClosingEntry.validate_invoice_mode`

**Tests cited** `TestPOSClosingEntry.test_sales_invoice_in_pos_invoice_mode`, `TestPOSClosingEntry.test_pos_invoice_in_sales_invoice_mode`

---

<a id="e-acc-sinv-034"></a>

### E-ACC-SINV-034 · Duplicate receipt references

`validation` · trigger `validate` · applies to POS Closing Entry · confidence high

In the POS table group references by invoice name and collect positions starting at 1. Report all groups with multiple positions together.

**Conditions**

- A receipt reference occurs in more than one row.

**Refused when**

- Repeated POS names block closing with their full row lists.

**Evidence** [pos_closing_entry.py L92–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L92-L105) `POSClosingEntry.validate_duplicate_pos_invoices`

---

<a id="e-acc-sinv-035"></a>

### E-ACC-SINV-035 · Check receipt ownership

`validation` · trigger `validate` · applies to POS Closing Entry · confidence high

Fetch the first matching POS invoice for each reference. A consolidation link preempts other checks for that row. Otherwise accumulate profile, submission and cashier mismatches across all rows.

**Conditions**

- Fetch the first matching POS invoice for each reference.
- Otherwise accumulate profile, submission and cashier mismatches across all rows.

**Refused when**

- A consolidated receipt is reported as already processed.
- A different profile is reported against the expected profile.
- Any status other than submitted is reported as unsubmitted.
- An owner other than the selected user triggers a creator error that displays the closing owner.

**Edge cases**

- An absent record has no first result and is not handled here.

**Evidence** [pos_closing_entry.py L107–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L107-L143) `POSClosingEntry.validate_pos_invoices`

---

<a id="e-acc-sinv-036"></a>

### E-ACC-SINV-036 · Duplicate direct sales

`validation` · trigger `validate` · applies to POS Closing Entry · confidence high

Group Sales Invoice references by name with positions counted from 1. Only repeated names cause a failure.

**Conditions**

- Only repeated names cause a failure.

**Refused when**

- All duplicate sales references are reported with their positions.

**Evidence** [pos_closing_entry.py L145–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L145-L158) `POSClosingEntry.validate_duplicate_sales_invoices`

---

<a id="e-acc-sinv-037"></a>

### E-ACC-SINV-037 · Check direct sale eligibility

`validation` · trigger `validate` · applies to POS Closing Entry · confidence high

Fetch each referenced sale. A closing link suppresses remaining checks for that row. Otherwise collect all row violations and refuse them together. The fetched `is_consolidated` flag is unused. Take the first result without a missing-record fallback. Compare each POS and checkout-origin flag specifically to zero, then check profile, submitted state and owner against the selected cashier.

**Conditions**

- A populated closing link ends the checks for that row.
- The remaining checks apply independently to every unlinked sale.

**Refused when**

- A sale with a closing link is reported as already processed.
- A zero `is_pos` flag produces a missing payments error.
- A zero `is_created_using_pos` flag produces a checkout origin error.
- A profile mismatch identifies the expected profile.
- A document status other than submitted produces a submission error.
- A creator different from the selected user produces an ownership error showing the closing owner.

**Evidence** [pos_closing_entry.py L160–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L160-L208) `POSClosingEntry.validate_sales_invoices`

**Tests cited** `TestPOSClosingEntry.test_closing_entries_with_sales_invoice`

---

<a id="e-acc-sinv-038"></a>

### E-ACC-SINV-038 · Recheck shift completeness

`validation` · trigger `before_submit` · applies to POS Closing Entry · confidence high

Compare session results through the current instant, starting at the closing period start for its profile and user, with the union of names from both reference tables. Accept extra names at this stage. Do not use the recorded end time here. If a required session invoice is missing, refuse submission until the closing is rebuilt.

**Conditions**

- The closing is about to be submitted.
- Its profile, user and period start determine the required invoice set.

**Refused when**

- Missing names block submission. Show the first 10, the remaining count if positive and instructions to rebuild the closing.

**Porting notes**

- Names are compared without document types. Sales after this read can race the close.

**Evidence** [pos_closing_entry.py L210–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L210-L211) `POSClosingEntry.before_submit`; [pos_closing_entry.py L213–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L213-L233) `POSClosingEntry.validate_session_invoices_are_included`

**Tests cited** `TestPOSClosingEntry.test_closing_refuses_session_invoices_left_out`, `TestPOSClosingEntry.test_retry_refuses_session_invoices_sold_after_failed_consolidation`, `TestPOSClosingEntry.test_missing_invoices_message_lists_first_ten`

---

<a id="e-acc-sinv-039"></a>

### E-ACC-SINV-039 · Complete checkout session

`state` · trigger `on_submit` · applies to POS Closing Entry · confidence high

Start consolidation, then broadcast Closed with the closing document on the linked opening channel. Directly set each referenced Sales Invoice closing link to this closing name. This hook does not wait for a queued merge.

**Conditions**

- The closing has reached submission.
- Only the listed direct invoices receive closing links.

**Steps**

1. Start consolidation, then broadcast Closed with the closing document on the linked opening channel.
2. Directly set each referenced Sales Invoice closing link to this closing name.
3. This hook does not wait for a queued merge.

**Evidence** [pos_closing_entry.py L235–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L235-L243) `POSClosingEntry.on_submit`; [pos_closing_entry.py L293–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L293-L297) `POSClosingEntry.update_sales_invoices_closing_entry`

**Tests cited** `TestPOSClosingEntry.test_pos_closing_entry`, `TestPOSClosingEntry.test_closing_entries_with_sales_invoice`

---

<a id="e-acc-sinv-040"></a>

### E-ACC-SINV-040 · Identify recoverable closing jobs

`state` · trigger `onload` · applies to POS Closing Entry · confidence high

Expose the stuck flag on load only for Queued status with no running merge job. Failed status permits retry immediately. Otherwise require both that stuck flag calculation and a locking reread that still sees Queued.

**Conditions**

- Expose the stuck flag on load only for Queued status with no running merge job.
- Otherwise require both that stuck flag calculation and a locking reread that still sees Queued.

**Steps**

1. Expose the stuck flag on load only for Queued status with no running merge job.
2. Failed status permits retry immediately.
3. Otherwise require both that stuck flag calculation and a locking reread that still sees Queued.

**Porting notes**

- Keep the row lock through the retry decision.

**Evidence** [pos_closing_entry.py L245–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L245-L246) `POSClosingEntry.onload`; [pos_closing_entry.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L274-L281) `POSClosingEntry.can_retry`; [pos_closing_entry.py L283–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L283-L285) `POSClosingEntry.is_stuck_in_queue`

**Tests cited** `TestPOSClosingEntry.test_failed_background_cancel_is_marked_failed_and_can_be_retried`

---

<a id="e-acc-sinv-041"></a>

### E-ACC-SINV-041 · Reopen safely

`validation` · trigger `before_cancel/on_cancel` · applies to POS Closing Entry · confidence high

Before cancellation skip the profile check only for retryable closings. On cancellation invoke unconsolidation and directly clear each referenced Sales Invoice closing link.

**Conditions**

- Before cancellation skip the profile check only for retryable closings.

**Refused when**

- For an ordinary cancellation an Open session on the profile requires closing or cancelling that opening first.

**Evidence** [pos_closing_entry.py L248–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L248-L250) `POSClosingEntry.before_cancel`; [pos_closing_entry.py L252–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L252-L255) `POSClosingEntry.on_cancel`; [pos_closing_entry.py L293–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L293-L297) `POSClosingEntry.update_sales_invoices_closing_entry`; [pos_closing_entry.py L299–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L299-L306) `POSClosingEntry.check_pce_is_cancellable`

**Tests cited** `TestPOSClosingEntry.test_cancelling_of_pos_closing_entry`, `TestPOSClosingEntry.test_failed_cancel_keeps_closing_entry_submitted`

---

<a id="e-acc-sinv-042"></a>

### E-ACC-SINV-042 · Retry a failed close or reversal

`automation` · trigger `api:erpnext.accounts.doctype.pos_closing_entry.pos_closing_entry.POSClosingEntry.retry` · applies to POS Closing Entry · confidence high

On POST reload the closing. A cancelled document requires cancel permission and a cancellable profile before unconsolidation. Other eligible documents require submit permission and a new completeness check before consolidation. Retry does not directly repeat the opening broadcast or update the closing references on direct sales.

**Conditions**

- A cancelled document requires cancel permission and a cancellable profile before unconsolidation.
- Other eligible documents require submit permission and a new completeness check before consolidation.

**Steps**

1. On POST reload the closing.
2. A cancelled document requires cancel permission and a cancellable profile before unconsolidation.
3. Other eligible documents require submit permission and a new completeness check before consolidation.

**Refused when**

- A draft or ineligible status is refused with the failed or abandoned queue requirement.
- Lack of the relevant cancel or submit right denies the retry.

**Evidence** [pos_closing_entry.py L257–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L257-L272) `POSClosingEntry.retry`; [pos_closing_entry.py L235–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L235-L243) `POSClosingEntry.on_submit`; [pos_closing_entry.py L252–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L252-L255) `POSClosingEntry.on_cancel`

**Tests cited** `TestPOSClosingEntry.test_retry_runs_only_on_failed_closing_entry`, `TestPOSClosingEntry.test_retry_refuses_session_invoices_sold_after_failed_consolidation`, `TestPOSClosingEntry.test_failed_background_cancel_is_marked_failed_and_can_be_retried`

---

<a id="e-acc-sinv-043"></a>

### E-ACC-SINV-043 · Maintain opening backlink

`state` · trigger `called-by:create_merge_logs` · applies to POS Closing Entry · confidence high

Load the linked opening, set its closing reference to this name or clear it when `for_cancel` is true. Recompute status and save the opening.

**Conditions**

- Load the linked opening, set its closing reference to this name or clear it when `for_cancel` is true.

**Steps**

1. Load the linked opening, set its closing reference to this name or clear it when `for_cancel` is true.
2. Recompute status and save the opening.

**Evidence** [pos_closing_entry.py L287–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L287-L291) `POSClosingEntry.update_opening_entry`

**Tests cited** `TestPOSClosingEntry.test_pos_closing_entry`, `TestPOSClosingEntry.test_cancelling_of_pos_closing_entry`

---

<a id="e-acc-sinv-044"></a>

### E-ACC-SINV-044 · Cashier lookup

`permission` · trigger `api:erpnext.accounts.doctype.pos_closing_entry.pos_closing_entry.get_cashiers` · applies to POS Closing Entry · confidence high

Return no rows for a missing or nonexistent parent profile. Require select permission for select-only users and read otherwise on that profile. Return user rows matching the supplied filters without applying the text or page bounds locally.

**Conditions**

- Require select permission for select-only users and read otherwise on that profile.
- Return user rows matching the supplied filters without applying the text or page bounds locally.

**Refused when**

- Insufficient profile permission prevents cashier lookup.

**Evidence** [pos_closing_entry.py L309–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L309-L320) `get_cashiers`

---

<a id="e-acc-sinv-045"></a>

### E-ACC-SINV-045 · Read shift figures

`permission` · trigger `api:erpnext.accounts.doctype.pos_closing_entry.pos_closing_entry.get_invoices` · applies to POS Closing Entry · confidence high

Require permission on the profile and Sales Invoice and additionally POS Invoice in POS Invoice mode. Return session invoices together with grouped payments and taxes.

**Conditions**

- Require permission on the profile and Sales Invoice and additionally POS Invoice in POS Invoice mode.

**Settings**

- POS Settings `invoice_type` controls the extra check.

**Refused when**

- Missing profile access prevents lookup.
- Missing sales invoice access prevents lookup.
- In receipt mode missing POS invoice access also prevents lookup.

**Evidence** [pos_closing_entry.py L323–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L323-L332) `get_invoices`

---

<a id="e-acc-sinv-046"></a>

### E-ACC-SINV-046 · Shift sales population

`report` · trigger `called-by:get_invoices` · applies to POS Closing Entry · confidence high

Always select Sales Invoices and union POS Invoices only in POS Invoice mode. Match owner, profile, submitted status and `is_pos` equal to 1 with combined posting date and time between both bounds inclusively. POS invoices need a null or empty consolidation reference. Sales invoices require `is_created_using_pos` equal to 1 and a null or empty closing reference. Return type, name, customer, date, timestamp, totals, quantity, change and its account and return information in timestamp order.

**Conditions**

- Always select Sales Invoices and union POS Invoices only in POS Invoice mode.
- Sales invoices require `is_created_using_pos` equal to 1 and a null or empty closing reference.

**Settings**

- POS Settings `invoice_type` expands the query in POS Invoice mode.

**Evidence** [pos_closing_entry.py L335–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L335-L341) `get_session_invoices`; [pos_closing_entry.py L493–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L493-L532) `build_invoice_query`

**Tests cited** `TestPOSClosingEntry.test_backdated_pos_session`, `TestPOSClosingEntry.test_closing_entries_with_sales_invoice`, `TestPOSClosingEntry.test_sales_invoice_in_pos_invoice_mode`

---

<a id="e-acc-sinv-047"></a>

### E-ACC-SINV-047 · Group tender lines

`report` · trigger `called-by:get_payments` · applies to POS Closing Entry · confidence high

Read payment children for either invoice type and any requested parent name, ordered by child index. Group mode, account, type and amount by actual parent type and name.

**Edge cases**

- The name and type filters are independent, so matching names in both types can contribute.

**Evidence** [pos_closing_entry.py L365–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L365-L389) `get_payment_rows_by_invoice`

---

<a id="e-acc-sinv-048"></a>

### E-ACC-SINV-048 · Select the source of change

`defaulting` · trigger `called-by:get_payments` · applies to POS Closing Entry · confidence high

Prefer the first cash row on the change account. Otherwise take the first row on that account, then the first cash row anywhere. Return no row if neither matches.

**Conditions**

- Otherwise take the first row on that account, then the first cash row anywhere.
- Return no row if neither matches.

**Steps**

1. Prefer the first cash row on the change account.
2. Otherwise take the first row on that account, then the first cash row anywhere.
3. Return no row if neither matches.

**Evidence** [pos_closing_entry.py L392–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L392-L400) `get_change_payment_row`

**Tests cited** `TestPOSClosingEntry.test_change_is_taken_once_from_modes_sharing_an_account`, `TestPOSClosingEntry.test_change_is_taken_from_the_mode_on_the_change_account`, `TestPOSClosingEntry.test_change_is_taken_after_the_cash_account_changes`, `TestPOSClosingEntry.test_change_is_taken_when_the_change_account_differs`

---

<a id="e-acc-sinv-049"></a>

### E-ACC-SINV-049 · Net cash received

`calculation` · trigger `called-by:get_invoices` · applies to POS Closing Entry · confidence high

For each invoice with nonzero numeric change subtract it once from the selected tender if available. Sum numeric adjusted amounts by mode across all groups without rounding or conversion. Empty input yields an empty list.

**Conditions**

- For each invoice with nonzero numeric change subtract it once from the selected tender if available.
- Sum numeric adjusted amounts by mode across all groups without rounding or conversion.

**Steps**

1. For each invoice with nonzero numeric change subtract it once from the selected tender if available.
2. Sum numeric adjusted amounts by mode across all groups without rounding or conversion.
3. Empty input yields an empty list.

**Formula**

Mode total equals the sum of row amounts less change assigned to that mode.

**Evidence** [pos_closing_entry.py L344–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L344-L362) `get_payments`

**Tests cited** `TestPOSClosingEntry.test_change_is_taken_once_from_modes_sharing_an_account`, `TestPOSClosingEntry.test_change_is_taken_from_the_mode_on_the_change_account`, `TestPOSClosingEntry.test_change_is_taken_after_the_cash_account_changes`, `TestPOSClosingEntry.test_change_is_taken_when_the_change_account_differs`

---

<a id="e-acc-sinv-050"></a>

### E-ACC-SINV-050 · Taxes by account

`calculation` · trigger `called-by:get_invoices` · applies to POS Closing Entry · confidence high

Return no taxes for empty input. Otherwise select tax rows with either invoice parent type and a supplied name. Sum the post-discount tax in document currency by account without conversion.

**Conditions**

- Otherwise select tax rows with either invoice parent type and a supplied name.
- Sum the post-discount tax in document currency by account without conversion.

**Steps**

1. Return no taxes for empty input.
2. Otherwise select tax rows with either invoice parent type and a supplied name.
3. Sum the post-discount tax in document currency by account without conversion.

**Formula**

For each account `tax_amount` equals the sum of `tax_amount_after_discount_amount`.

**Evidence** [pos_closing_entry.py L403–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L403-L424) `get_taxes`

**Audit** round 1: faithful

---

<a id="e-acc-sinv-051"></a>

### E-ACC-SINV-051 · Seed closing reconciliation

`defaulting` · trigger `called-by:make_closing_entry_from_opening` · applies to POS Closing Entry · confidence high

Create an unsaved closing with opening reference, start, profile, user and company from the opening and end set to now. Fetch invoices for that interval. Copy account tax amounts and initialize each returned payment mode with zero opening and the returned amount as expected.

**Steps**

1. Create an unsaved closing with opening reference, start, profile, user and company from the opening and end set to now.
2. Fetch invoices for that interval.
3. Copy account tax amounts and initialize each returned payment mode with zero opening and the returned amount as expected.

**Edge cases**

- This server builder does not add the opening float.

**Porting notes**

- The trigger names the callable helper itself. No specific production caller is established by this package.

**Evidence** [pos_closing_entry.py L427–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L427-L462) `make_closing_entry_from_opening`

**Tests cited** `TestPOSClosingEntry.test_pos_closing_entry`

---

<a id="e-acc-sinv-052"></a>

### E-ACC-SINV-052 · Closing totals

`calculation` · trigger `called-by:make_closing_entry_from_opening` · applies to POS Closing Entry · confidence high

Split references by document type with invoice name, date, grand total, customer and return flags and source. Accumulate numeric totals from zero across both types without rounding and attach both tables, payments and taxes. Return the new closing.

**Conditions**

- Accumulate numeric totals from zero across both types without rounding and attach both tables, payments and taxes.

**Steps**

1. Split references by document type with invoice name, date, grand total, customer and return flags and source.
2. Accumulate numeric totals from zero across both types without rounding and attach both tables, payments and taxes.
3. Return the new closing.

**Porting notes**

- The trigger names the callable helper itself. No specific production caller is established by this package.

**Formula**

Grand total, net total, total quantity and taxes each equal the sum of the corresponding signed invoice values.

**Evidence** [pos_closing_entry.py L435–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L435-L438) `make_closing_entry_from_opening`; [pos_closing_entry.py L463–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_closing_entry/pos_closing_entry.py#L463-L490) `make_closing_entry_from_opening`

**Tests cited** `TestPOSClosingEntry.test_pos_closing_entry`, `TestPOSClosingEntry.test_closing_entries_with_sales_invoice`

---

<a id="e-acc-sinv-053"></a>

### E-ACC-SINV-053 · Merge checks and uniqueness

`validation` · trigger `validate` · applies to POS Invoice Merge Log · confidence high

Check customer eligibility then receipt status before grouping repeated receipt names. Number reference positions from 1 and collect every repeated group.

**Conditions**

- Check customer eligibility then receipt status before grouping repeated receipt names.

**Refused when**

- Any repeated receipt blocks merging and identifies all positions per duplicate.

**Evidence** [pos_invoice_merge_log.py L48–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L48-L51) `POSInvoiceMergeLog.validate`; [pos_invoice_merge_log.py L53–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L53-L66) `POSInvoiceMergeLog.validate_duplicate_pos_invoices`

---

<a id="e-acc-sinv-054"></a>

### E-ACC-SINV-054 · Single customer merge

`validation` · trigger `validate` · applies to POS Invoice Merge Log · confidence high

Use group validation only when grouping by Customer Group. Otherwise each child customer must equal the merge customer.

**Conditions**

- Use group validation only when grouping by Customer Group.
- Otherwise each child customer must equal the merge customer.

**Refused when**

- A mismatch identifies the row, receipt and expected customer.

**Evidence** [pos_invoice_merge_log.py L68–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L68-L79) `POSInvoiceMergeLog.validate_customer`

---

<a id="e-acc-sinv-055"></a>

### E-ACC-SINV-055 · Group eligibility

`validation` · trigger `validate` · applies to POS Invoice Merge Log · confidence high

Require a selected customer group and expand it to include all descendants. Find customers from the distinct row customer names whose stored group lies outside that set. Reject the first corresponding row. Only customers returned by the exclusion query can fail this check. A missing customer record is not itself reported here.

**Conditions**

- Require a selected customer group and expand it to include all descendants.

**Refused when**

- An absent group requires a selection.
- An out-of-scope customer is reported with the row, invoice and required group.

**Evidence** [pos_invoice_merge_log.py L81–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L81-L103) `POSInvoiceMergeLog.validate_customer_group`

**Tests cited** `TestPOSInvoiceMergeLog.test_customer_group_merge_refuses_invoice_of_customer_outside_group`

---

<a id="e-acc-sinv-056"></a>

### E-ACC-SINV-056 · Submitted receipts only

`validation` · trigger `validate` · applies to POS Invoice Merge Log · confidence high

Read current receipt status for each reference. Require submitted document status and exclude Consolidated business status.

**Conditions**

- Read current receipt status for each reference.
- Require submitted document status and exclude Consolidated business status.

**Refused when**

- Unsubmitted rows are identified by position and receipt.
- Previously consolidated rows fail with their status.

**Evidence** [pos_invoice_merge_log.py L105–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L105-L120) `POSInvoiceMergeLog.validate_pos_invoice_status`

---

<a id="e-acc-sinv-057"></a>

### E-ACC-SINV-057 · Original before credit

`validation` · trigger `validate` · applies to POS Invoice Merge Log · confidence high

For a return with an original outside the current reference list require the original’s status to be Consolidated. Standalone returns and references in this merge skip that lookup.

**Conditions**

- For a return with an original outside the current reference list require the original’s status to be Consolidated.
- Standalone returns and references in this merge skip that lookup.

**Refused when**

- An unmerged external original blocks the return and the operator is asked to merge it first or include it.

**Evidence** [pos_invoice_merge_log.py L121–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L121-L141) `POSInvoiceMergeLog.validate_pos_invoice_status`

---

<a id="e-acc-sinv-058"></a>

### E-ACC-SINV-058 · Submit merge log

`state` · trigger `on_submit` · applies to POS Invoice Merge Log · confidence high

Load cached receipts and separate exact return flags 0 and 1. Process sales first when present, then partition and post returns when present. Save the log before updating source links.

**Conditions**

- Process sales first when present, then partition and post returns when present.
- Save the log before updating source links.

**Steps**

1. Load cached receipts and separate exact return flags 0 and 1.
2. Process sales first when present, then partition and post returns when present.
3. Save the log before updating source links.

**Evidence** [pos_invoice_merge_log.py L143–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L143-L160) `POSInvoiceMergeLog.on_submit`

**Tests cited** `TestPOSInvoiceMergeLog.test_consolidated_invoice_creation`, `TestPOSInvoiceMergeLog.test_consolidated_credit_note_creation`

---

<a id="e-acc-sinv-059"></a>

### E-ACC-SINV-059 · Initialize consolidated sale

`defaulting` · trigger `called-by:POSInvoiceMergeLog.process_merging_into_sales_invoice` · applies to POS Invoice Merge Log · confidence high

Create a new Sales Invoice for the log customer with `is_pos` enabled. Clear both posting date and time before mapping.

**Conditions**

- Clear both posting date and time before mapping.

**Steps**

1. Create a new Sales Invoice for the log customer with `is_pos` enabled.
2. Clear both posting date and time before mapping.

**Evidence** [pos_invoice_merge_log.py L403–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L403-L410) `POSInvoiceMergeLog.get_new_sales_invoice`

---

<a id="e-acc-sinv-060"></a>

### E-ACC-SINV-060 · Submit consolidated sales

`state` · trigger `on_submit` · applies to POS Invoice Merge Log · confidence high

Merge the sales into a new invoice and mark both the document and runtime flag consolidated. Enable explicit posting time and fill missing date and time independently from the log. Save, submit and retain the resulting invoice name on the log.

**Steps**

1. Merge the sales into a new invoice and mark both the document and runtime flag consolidated.
2. Enable explicit posting time and fill missing date and time independently from the log.
3. Save, submit and retain the resulting invoice name on the log.

**Evidence** [pos_invoice_merge_log.py L171–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L171-L189) `POSInvoiceMergeLog.process_merging_into_sales_invoice`

**Tests cited** `TestPOSInvoiceMergeLog.test_consolidated_invoice_creation`, `TestPOSInvoiceMergeLog.test_company_in_pos_invoice_merge_log`

---

<a id="e-acc-sinv-061"></a>

### E-ACC-SINV-061 · Allocate returns to sales

`state` · trigger `on_submit` · applies to POS Invoice Merge Log · confidence high

Seed an empty bucket for the newly merged sale or null if absent. For each return use its original receipt’s consolidated invoice as key when available. Otherwise append to the seeded bucket, including standalone returns.

**Conditions**

- Seed an empty bucket for the newly merged sale or null if absent.
- For each return use its original receipt’s consolidated invoice as key when available.
- Otherwise append to the seeded bucket, including standalone returns.

**Steps**

1. Seed an empty bucket for the newly merged sale or null if absent.
2. For each return use its original receipt’s consolidated invoice as key when available.
3. Otherwise append to the seeded bucket, including standalone returns.

**Evidence** [pos_invoice_merge_log.py L216–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L216-L233) `POSInvoiceMergeLog.distinguish_return_pos_invoices`

**Tests cited** `TestPOSInvoiceMergeLog.test_consolidated_credit_note_creation`, `TestPOSInvoiceMergeLog.test_consolidating_standalone_return_without_stock_history`

---

<a id="e-acc-sinv-062"></a>

### E-ACC-SINV-062 · Post credit buckets

`state` · trigger `on_submit` · applies to POS Invoice Merge Log · confidence high

Skip empty buckets. For each other bucket create a return Sales Invoice, merge receipts, set `return_against` to the bucket key and mark document and runtime consolidation plus explicit posting time. Save and submit. Record the last credit on the log but return a mapping from every credit name to its source names.

**Conditions**

- Skip empty buckets.
- For each other bucket create a return Sales Invoice, merge receipts, set `return_against` to the bucket key and mark document and runtime consolidation plus explicit posting time.

**Steps**

1. Skip empty buckets.
2. For each other bucket create a return Sales Invoice, merge receipts, set `return_against` to the bucket key and mark document and runtime consolidation plus explicit posting time.
3. Save and submit.
4. Record the last credit on the log but return a mapping from every credit name to its source names.

**Evidence** [pos_invoice_merge_log.py L191–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L191-L214) `POSInvoiceMergeLog.process_merging_into_credit_notes`

**Tests cited** `TestPOSInvoiceMergeLog.test_consolidated_credit_note_creation`, `TestPOSInvoiceMergeLog.test_cancel_cancels_every_consolidated_credit_note`

---

<a id="e-acc-sinv-063"></a>

### E-ACC-SINV-063 · Merge header order

`defaulting` · trigger `on_submit` · applies to POS Invoice Merge Log · confidence high

Map each source onto the same target in input order and start fresh item and tax lookup maps for that source. Whenever a source has a posting date replace target date and time with that source’s converted values. Thus the last dated receipt supplies both.

**Steps**

1. Map each source onto the same target in input order and start fresh item and tax lookup maps for that source.
2. Whenever a source has a posting date replace target date and time with that source’s converted values.
3. Thus the last dated receipt supplies both.

**Evidence** [pos_invoice_merge_log.py L235–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L235-L249) `POSInvoiceMergeLog.merge_pos_invoice_into`

**Tests cited** `TestPOSClosingEntry.test_backdated_pos_session`

---

<a id="e-acc-sinv-064"></a>

### E-ACC-SINV-064 · Combine redeemed rewards

`calculation` · trigger `on_submit` · applies to POS Invoice Merge Log · confidence high

Only receipts marked for redemption contribute points and amount. The last contributing receipt supplies account and cost center. Explicitly enable redemption and assign both sums only when summed points are nonzero. A zero sum leaves the mapped redemption fields without a final override.

**Conditions**

- Only receipts marked for redemption contribute points and amount.
- Explicitly enable redemption and assign both sums only when summed points are nonzero.

**Steps**

1. Only receipts marked for redemption contribute points and amount.
2. The last contributing receipt supplies account and cost center.
3. Explicitly enable redemption and assign both sums only when summed points are nonzero.

**Formula**

Points and loyalty value are separate sums across redeeming receipts.

**Evidence** [pos_invoice_merge_log.py L251–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L251-L255) `POSInvoiceMergeLog.merge_pos_invoice_into`; [pos_invoice_merge_log.py L324–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L324-L327) `POSInvoiceMergeLog.merge_pos_invoice_into`

**Tests cited** `TestPOSInvoiceMergeLog.test_consolidated_invoice_posts_redeemed_loyalty_amount`

---

<a id="e-acc-sinv-065"></a>

### E-ACC-SINV-065 · Preserve sale lines and reversed rates

`defaulting` · trigger `on_submit` · applies to POS Invoice Merge Log · confidence high

For each item replace rate, amount and base amount by their net counterparts and zero list rate before mapping, retaining incoming rate. Set both source references and preserve any serial and batch bundle. For a return set the sales item link from the reversed row lookup and replace the quoted rate with that row’s rate only if linked. Keep individual lines in encounter order.

**Conditions**

- For each item replace rate, amount and base amount by their net counterparts and zero list rate before mapping, retaining incoming rate.
- For a return set the sales item link from the reversed row lookup and replace the quoted rate with that row’s rate only if linked.

**Steps**

1. For each item replace rate, amount and base amount by their net counterparts and zero list rate before mapping, retaining incoming rate.
2. Set both source references and preserve any serial and batch bundle.
3. For a return set the sales item link from the reversed row lookup and replace the quoted rate with that row’s rate only if linked.
4. Keep individual lines in encounter order.

**Evidence** [pos_invoice_merge_log.py L257–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L257-L280) `POSInvoiceMergeLog.merge_pos_invoice_into`

**Tests cited** `TestPOSInvoiceMerging.test_merging_into_sales_invoice_with_discount`, `TestPOSInvoiceMerging.test_merging_into_sales_invoice_with_discount_and_inclusive_tax`, `TestPOSInvoiceMergeLog.test_consolidating_returns_priced_off_a_rounded_invoice_discount`

---

<a id="e-acc-sinv-066"></a>

### E-ACC-SINV-066 · Find original consolidated lines

`integration` · trigger `called-by:merge_pos_invoice_into` · applies to POS Invoice Merge Log · confidence high

With no original names return an empty mapping. Otherwise join non-return sales to items referencing those POS invoices. Index each result’s name, rate and POS item key by POS item key, with later duplicate keys replacing earlier ones.

**Conditions**

- Otherwise join non-return sales to items referencing those POS invoices.

**Steps**

1. With no original names return an empty mapping.
2. Otherwise join non-return sales to items referencing those POS invoices.
3. Index each result’s name, rate and POS item key by POS item key, with later duplicate keys replacing earlier ones.

**Edge cases**

- There is no document status filter or ordering here.

**Evidence** [pos_invoice_merge_log.py L489–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L489-L508) `get_reversed_rows`

**Tests cited** `TestPOSInvoiceMergeLog.test_consolidating_returns_priced_off_a_rounded_invoice_discount`

---

<a id="e-acc-sinv-067"></a>

### E-ACC-SINV-067 · Combine tax destinations

`calculation` · trigger `on_submit` · applies to POS Invoice Merge Log · confidence high

Group by account and cost center together. The first occurrence becomes an Actual charge with consecutive index starting at one, no row dependency, excluded from printed rate and protected from recomputation. Use post-discount amounts for both currencies, adding subsequent values numerically without further rounding.

**Conditions**

- Use post-discount amounts for both currencies, adding subsequent values numerically without further rounding.

**Steps**

1. Group by account and cost center together.
2. The first occurrence becomes an Actual charge with consecutive index starting at one, no row dependency, excluded from printed rate and protected from recomputation.
3. Use post-discount amounts for both currencies, adding subsequent values numerically without further rounding.

**Formula**

Tax and base tax each equal their group’s sum after discounts.

**Evidence** [pos_invoice_merge_log.py L282–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L282-L302) `POSInvoiceMergeLog.merge_pos_invoice_into`

**Tests cited** `TestPOSInvoiceMerging.test_merging_into_sales_invoice_with_discount_and_inclusive_tax`, `TestPOSInvoiceMergeLog.test_consolidated_invoice_item_taxes`

---

<a id="e-acc-sinv-068"></a>

### E-ACC-SINV-068 · Combine payment accounts

`calculation` · trigger `on_submit` · applies to POS Invoice Merge Log · confidence high

Retain the first payment row per account and mode pair. Add subsequent numeric document and base amounts separately without rounding or subtracting change here.

**Conditions**

- Add subsequent numeric document and base amounts separately without rounding or subtracting change here.

**Steps**

1. Retain the first payment row per account and mode pair.
2. Add subsequent numeric document and base amounts separately without rounding or subtracting change here.

**Formula**

Each tender amount equals the sum for its account and mode in that currency.

**Evidence** [pos_invoice_merge_log.py L304–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L304-L312) `POSInvoiceMergeLog.merge_pos_invoice_into`

**Tests cited** `TestPOSInvoiceMergeLog.test_change_on_one_sale_is_not_netted_against_another_sale`, `TestPOSInvoiceMergeLog.test_change_from_collected_outstanding_is_kept_on_consolidation`

---

<a id="e-acc-sinv-069"></a>

### E-ACC-SINV-069 · Reattach item tax detail

`integration` · trigger `on_submit` · applies to POS Invoice Merge Log · confidence high

For every available detail map its original item and tax row keys to the corresponding target objects. Retain amount, rate and taxable amount in order and stage the list on the returned invoice.

**Steps**

1. For every available detail map its original item and tax row keys to the corresponding target objects.
2. Retain amount, rate and taxable amount in order and stage the list on the returned invoice.

**Evidence** [pos_invoice_merge_log.py L314–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L314-L322) `POSInvoiceMergeLog.merge_pos_invoice_into`; [pos_invoice_merge_log.py L399–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L399-L401) `POSInvoiceMergeLog.merge_pos_invoice_into`

**Tests cited** `TestPOSInvoiceMergeLog.test_consolidated_invoice_item_taxes`

---

<a id="e-acc-sinv-070"></a>

### E-ACC-SINV-070 · Retain rounding, change and write-offs

`calculation` · trigger `on_submit` · applies to POS Invoice Merge Log · confidence high

Replace target items, payments and taxes. Sum rounding adjustment, rounded total, change and write-off independently in document and base currencies. Set `keep_change_amount` and disable automatic outstanding write-off even if the last source used it.

**Conditions**

- Set `keep_change_amount` and disable automatic outstanding write-off even if the last source used it.

**Steps**

1. Replace target items, payments and taxes.
2. Sum rounding adjustment, rounded total, change and write-off independently in document and base currencies.
3. Set `keep_change_amount` and disable automatic outstanding write-off even if the last source used it.

**Porting notes**

- The totals pass can reactivate automatic write-off under [E-ACC-SINV-720](/kb/rules/e-acc-sinv-6/#e-acc-sinv-720). Preserving the stored change requires cash under [E-ACC-SINV-719](/kb/rules/e-acc-sinv-6/#e-acc-sinv-719).

**Formula**

Each target field equals the sum of its numerically converted source values with no additional rounding.

**Evidence** [pos_invoice_merge_log.py L329–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L329-L349) `POSInvoiceMergeLog.merge_pos_invoice_into`; [pos_invoice_merge_log.py L484–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L484-L486) `set_summed_amounts`

**Tests cited** `TestPOSInvoiceMergeLog.test_consolidation_round_off_error_1`, `TestPOSInvoiceMergeLog.test_consolidation_round_off_error_2`, `TestPOSInvoiceMergeLog.test_consolidation_round_off_error_3`, `TestPOSInvoiceMergeLog.test_consolidation_rounding_adjustment`, `TestPOSInvoiceMergeLog.test_change_on_one_sale_is_not_netted_against_another_sale`, `TestPOSInvoiceMergeLog.test_consolidated_invoice_keeps_pos_invoice_write_off`

---

<a id="e-acc-sinv-071"></a>

### E-ACC-SINV-071 · Prevent a second discount

`defaulting` · trigger `on_submit` · applies to POS Invoice Merge Log · confidence high

Zero additional discount percentage and discount amount, clear the tax template and bypass pricing rules. Set customer from the log and read the integer rounding-disable choice from the mapped profile.

**Steps**

1. Zero additional discount percentage and discount amount, clear the tax template and bypass pricing rules.
2. Set customer from the log and read the integer rounding-disable choice from the mapped profile.

**Settings**

- POS Profile `disable_rounded_total` controls consolidated rounding.

**Evidence** [pos_invoice_merge_log.py L350–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L350-L357) `POSInvoiceMergeLog.merge_pos_invoice_into`

**Tests cited** `TestPOSInvoiceMerging.test_merging_into_sales_invoice_with_discount`, `TestPOSInvoiceMerging.test_merging_with_validate_selling_price`

---

<a id="e-acc-sinv-072"></a>

### E-ACC-SINV-072 · Consolidated dimensions

`defaulting` · trigger `on_submit` · applies to POS Invoice Merge Log · confidence high

For each accounting dimension use the first receipt’s truthy value or the profile value. Apply the same fallback to cost center and project. This loop has no explicit company filter. Only enabled dimensions joined to detail rows participate. A mandatory flag on either account class in any returned detail makes a missing value fatal.

**Conditions**

- For each accounting dimension use the first receipt’s truthy value or the profile value.

**Steps**

1. For each accounting dimension use the first receipt’s truthy value or the profile value.
2. Apply the same fallback to cost center and project.
3. This loop has no explicit company filter.

**Settings**

- Either `mandatory_for_pl` or `mandatory_for_bs` requires a value.

**Refused when**

- A dimension missing from both sources when mandatory for either statement blocks the merge and points to the profile.

**Evidence** [pos_invoice_merge_log.py L358–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L358-L389) `POSInvoiceMergeLog.merge_pos_invoice_into`; [accounting_dimension.py L318–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L318-L332) `get_checks_for_pl_and_bs_accounts`

**Tests cited** `TestPOSClosingEntry.test_pos_closing_for_required_accounting_dimension_in_pos_profile`, `TestPOSInvoiceMergeLog.test_separate_consolidated_invoice_for_different_accounting_dimensions`

---

<a id="e-acc-sinv-073"></a>

### E-ACC-SINV-073 · Remove profile and commission

`defaulting` · trigger `on_submit` · applies to POS Invoice Merge Log · confidence high

In Customer Group mode disable profile processing and blank the profile. In every mode remove the sales partner and zero commission percentage and total.

**Steps**

1. In Customer Group mode disable profile processing and blank the profile.
2. In every mode remove the sales partner and zero commission percentage and total.

**Evidence** [pos_invoice_merge_log.py L391–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L391-L398) `POSInvoiceMergeLog.merge_pos_invoice_into`

---

<a id="e-acc-sinv-074"></a>

### E-ACC-SINV-074 · Relink original receipts

`state` · trigger `on_submit/on_cancel` · applies to POS Invoice Merge Log · confidence high

Reload each source and default its consolidation link to the sales invoice. For returns with a credit mapping substitute the first credit containing that receipt. On a cancelled log clear the link regardless. Persist recomputed status then save each source.

**Steps**

1. Reload each source and default its consolidation link to the sales invoice.
2. For returns with a credit mapping substitute the first credit containing that receipt.
3. On a cancelled log clear the link regardless.
4. Persist recomputed status then save each source.

**Evidence** [pos_invoice_merge_log.py L412–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L412-L423) `POSInvoiceMergeLog.update_pos_invoices`

**Tests cited** `TestPOSInvoiceMergeLog.test_consolidated_invoice_creation`, `TestPOSInvoiceMergeLog.test_cancel_cancels_every_consolidated_credit_note`, `TestPOSClosingEntry.test_closing_with_disabled_sales_person`, `TestPOSClosingEntry.test_closing_consolidates_sale_of_batch_disabled_after_sale`

---

<a id="e-acc-sinv-075"></a>

### E-ACC-SINV-075 · Reverse every generated sale

`state` · trigger `on_cancel` · applies to POS Invoice Merge Log · confidence high

Before updating sources collect distinct populated consolidated references of return receipts on the log. Update the sources first, then cancel those credits followed by the consolidated sale, skipping blank names and bypassing invoice validation. Restore source bundle references before cleaning ledger links.

**Conditions**

- Before updating sources collect distinct populated consolidated references of return receipts on the log.
- Restore source bundle references before cleaning ledger links.

**Steps**

1. Before updating sources collect distinct populated consolidated references of return receipts on the log.
2. Update the sources first, then cancel those credits followed by the consolidated sale, skipping blank names and bypassing invoice validation.
3. Restore source bundle references before cleaning ledger links.

**Evidence** [pos_invoice_merge_log.py L162–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L162-L169) `POSInvoiceMergeLog.on_cancel`; [pos_invoice_merge_log.py L463–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L463-L473) `POSInvoiceMergeLog.get_consolidated_credit_notes`; [pos_invoice_merge_log.py L475–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L475-L481) `POSInvoiceMergeLog.cancel_linked_invoices`

**Tests cited** `TestPOSInvoiceMergeLog.test_cancel_cancels_every_consolidated_credit_note`, `TestPOSInvoiceMergeLog.test_every_consolidated_credit_note_needs_the_closing_entry_cancelled`

---

<a id="e-acc-sinv-076"></a>

### E-ACC-SINV-076 · Restore bundle ownership

`state` · trigger `on_cancel` · applies to POS Invoice Merge Log · confidence medium

For each source reset bundle references for regular and packed lines. Collect populated bundle names from submitted POS Invoice Item rows of the referenced receipts. If any exist, clear bundle links on matching stock ledger entries under the cancellation predicate. For both tables load each present ordinary, current or rejected bundle and supply the corresponding quantity, current quantity or rejected quantity for the row.

**Conditions**

- For each source reset bundle references for regular and packed lines.
- If any exist, clear bundle links on matching stock ledger entries under the cancellation predicate.

**Steps**

1. For each source reset bundle references for regular and packed lines.
2. Collect populated bundle names from submitted POS Invoice Item rows of the referenced receipts.
3. If any exist, clear bundle links on matching stock ledger entries under the cancellation predicate.

**Edge cases**

- The query combines membership and a cancellation flag comparison without explicit grouping around the equality.

**Open questions**

- Does the query builder evaluate the cancellation predicate as intended on every supported database?

**Evidence** [pos_invoice_merge_log.py L425–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L425-L429) `POSInvoiceMergeLog.serial_and_batch_bundle_reference_for_pos_invoice`; [pos_invoice_merge_log.py L431–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L431-L443) `POSInvoiceMergeLog.delink_serial_and_batch_bundle`; [pos_invoice_merge_log.py L445–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L445-L461) `POSInvoiceMergeLog.get_serial_and_batch_bundles`; [stock_controller.py L1401–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1401-L1416) `StockController.set_serial_and_batch_bundle`

**Tests cited** `TestPOSClosingEntry.test_cancelling_pos_closing_entry_restores_batch_qty`, `TestPOSClosingEntry.test_closing_again_after_cancel_keeps_bundle_entries_in_sync`

---

<a id="e-acc-sinv-077"></a>

### E-ACC-SINV-077 · Unmerged receipt inventory

`report` · trigger `called-by:consolidate_pos_invoices` · applies to POS Invoice Merge Log · confidence high

Select submitted receipts with empty or null consolidation reference and status other than Consolidated. Return name as POS reference, posting date, grand total, customer and return flag and original.

**Evidence** [pos_invoice_merge_log.py L511–530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L511-L530) `get_all_unconsolidated_invoices`

---

<a id="e-acc-sinv-078"></a>

### E-ACC-SINV-078 · Partition customer sales

`calculation` · trigger `called-by:consolidate_pos_invoices` · applies to POS Invoice Merge Log · confidence high

Group in receipt order by customer and then by the SHA-256 hex digest of the encoded JSON returned for each receipt’s enabled dimension fields having detail rows, plus cost center and project. The dimension lookup spans companies and does not require mandatory flags.

**Conditions**

- Each receipt in the customer partition supplies its own stored values.

**Porting notes**

- Preserve key ordering and serialization. Each receipt causes a dimension lookup.

**Formula**

The dimension key is the hexadecimal SHA-256 digest of the encoded JSON mapping.

**Evidence** [pos_invoice_merge_log.py L533–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L533-L544) `get_invoice_customer_map`; [pos_invoice_merge_log.py L547–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L547-L566) `split_invoices_by_accounting_dimension`; [accounting_dimension.py L318–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L318-L332) `get_checks_for_pl_and_bs_accounts`

**Tests cited** `TestPOSInvoiceMergeLog.test_separate_consolidated_invoice_for_different_accounting_dimensions`

**Audit** round 1: inaccurate

---

<a id="e-acc-sinv-079"></a>

### E-ACC-SINV-079 · Dispatch consolidation

`automation` · trigger `on_submit` · applies to POS Invoice Merge Log · confidence high

Prefer nonempty explicit receipts, otherwise the closing’s receipt list. In tests only, fall back to all unconsolidated receipts if empty. Group by customer. With a closing and at least 10 receipts persist Queued and enqueue creation. Otherwise run creation directly. Outside tests the caller must supply an iterable directly or through a closing. A missing collection has no further fallback.

**Conditions**

- A closing must be supplied and the selected receipt count must be at least 10 for queued creation.
- Only test execution can fall back to all unmerged receipts.

**Steps**

1. Prefer nonempty explicit receipts, otherwise the closing’s receipt list.
2. In tests only, fall back to all unconsolidated receipts if empty.
3. Group by customer.
4. With a closing and at least 10 receipts persist Queued and enqueue creation.
5. Otherwise run creation directly.

**Evidence** [pos_invoice_merge_log.py L569–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L569-L580) `consolidate_pos_invoices`

**Tests cited** `TestPOSClosingEntry.test_pos_closing_entry`, `TestPOSInvoiceMergeLog.test_consolidated_invoice_creation`

---

<a id="e-acc-sinv-080"></a>

### E-ACC-SINV-080 · Dispatch reversal

`automation` · trigger `on_cancel` · applies to POS Invoice Merge Log · confidence high

Find all logs by closing link. With at least 10 POS references ignore merge log and Sales Invoice backlinks, persist Queued and enqueue cancellation. Below that threshold run directly and retain link checks.

**Conditions**

- The closing's receipt count must be at least 10 for queued reversal.

**Steps**

1. Find all logs by closing link.
2. With at least 10 POS references ignore merge log and Sales Invoice backlinks, persist Queued and enqueue cancellation.
3. Below that threshold run directly and retain link checks.

**Evidence** [pos_invoice_merge_log.py L583–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L583-L593) `unconsolidate_pos_invoices`

**Tests cited** `TestPOSClosingEntry.test_cancel_with_ten_invoices_unconsolidates_after_commit`, `TestPOSClosingEntry.test_cancel_without_queue_keeps_back_link_check`

---

<a id="e-acc-sinv-081"></a>

### E-ACC-SINV-081 · Preserve resale chronology

`automation` · trigger `called-by:create_merge_logs` · applies to POS Invoice Merge Log · confidence high

Index references by receipt name, retaining the last duplicate. Fetch matching receipts ordered by posting date, time, creation and name. Split only at changes of return flag so later sales remain after prior returns.

**Conditions**

- Split only at changes of return flag so later sales remain after prior returns.

**Steps**

1. Index references by receipt name, retaining the last duplicate.
2. Fetch matching receipts ordered by posting date, time, creation and name.
3. Split only at changes of return flag so later sales remain after prior returns.

**Evidence** [pos_invoice_merge_log.py L596–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L596-L608) `split_invoices`

**Tests cited** `TestPOSInvoiceMergeLog.test_consolidation_preserves_stock_returned_before_resale`

---

<a id="e-acc-sinv-082"></a>

### E-ACC-SINV-082 · Create logs in chronological runs

`automation` · trigger `called-by:consolidate_pos_invoices` · applies to POS Invoice Merge Log · confidence high

Flatten the customer and dimension partitions while retaining a receipt-to-group lookup. In each chronological run regroup by customer and dimension. For each group create a log with customer and receipt names using closing date, time, company and link or current date and time and null company and link without a closing. Save ignoring permissions then submit. After all groups mark any closing Submitted, clear its error and update its opening.

**Conditions**

- Flatten the customer and dimension partitions while retaining a receipt-to-group lookup.
- For each group create a log with customer and receipt names using closing date, time, company and link or current date and time and null company and link without a closing.
- After all groups mark any closing Submitted, clear its error and update its opening.

**Steps**

1. Flatten the customer and dimension partitions while retaining a receipt-to-group lookup.
2. In each chronological run regroup by customer and dimension.
3. For each group create a log with customer and receipt names using closing date, time, company and link or current date and time and null company and link without a closing.
4. Save ignoring permissions then submit.
5. After all groups mark any closing Submitted, clear its error and update its opening.

**Evidence** [pos_invoice_merge_log.py L611–647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L611-L647) `create_merge_logs`; [pos_invoice_merge_log.py L612–647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L612-L647) `create_merge_logs.merge_and_close`

**Tests cited** `TestPOSInvoiceMergeLog.test_consolidated_invoice_creation`, `TestPOSInvoiceMergeLog.test_consolidation_preserves_stock_returned_before_resale`, `TestPOSInvoiceMergeLog.test_separate_consolidated_invoice_for_different_accounting_dimensions`, `TestPOSInvoiceMergeLog.test_company_in_pos_invoice_merge_log`, `TestPOSClosingEntry.test_merging_into_sales_invoice_for_batched_item`

---

<a id="e-acc-sinv-083"></a>

### E-ACC-SINV-083 · Commit merge outcome

`automation` · trigger `called-by:consolidate_pos_invoices` · applies to POS Invoice Merge Log · confidence high

In tests run the operation directly. Otherwise roll back on exception, extract the last logged message or exception text and request Failed for a supplied closing. Always commit and publish `closing_process_complete` to the session user outside tests. The handler removes the most recent message when present and propagates the exception after attempting recovery.

**Conditions**

- Otherwise roll back on exception, extract the last logged message or exception text and request Failed for a supplied closing.

**Steps**

1. In tests run the operation directly.
2. Otherwise roll back on exception, extract the last logged message or exception text and request Failed for a supplied closing.
3. Always commit and publish `closing_process_complete` to the session user outside tests.

**Refused when**

- A merge exception is propagated after failure handling.

**Porting notes**

- The explicit commit also runs on the synchronous path.

**Evidence** [pos_invoice_merge_log.py L649–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L649-L666) `create_merge_logs`

**Tests cited** `TestPOSClosingEntry.test_failed_submit_keeps_closing_entry_draft`

---

<a id="e-acc-sinv-084"></a>

### E-ACC-SINV-084 · Unwind latest logs first

`automation` · trigger `called-by:unconsolidate_pos_invoices` · applies to POS Invoice Merge Log · confidence high

Read matching logs ordered by descending creation then descending name. Skip cancelled logs and cancel the others with permission checks bypassed. If supplied, mark the closing Cancelled, clear its error and update its opening for cancellation.

**Conditions**

- Skip cancelled logs and cancel the others with permission checks bypassed.
- If supplied, mark the closing Cancelled, clear its error and update its opening for cancellation.

**Steps**

1. Read matching logs ordered by descending creation then descending name.
2. Skip cancelled logs and cancel the others with permission checks bypassed.
3. If supplied, mark the closing Cancelled, clear its error and update its opening for cancellation.

**Evidence** [pos_invoice_merge_log.py L669–690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L669-L690) `cancel_merge_logs`; [pos_invoice_merge_log.py L678–690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L678-L690) `cancel_merge_logs.merge_cancel_and_close`

**Tests cited** `TestPOSClosingEntry.test_cancelling_of_pos_closing_entry`, `TestPOSClosingEntry.test_cancelling_pos_closing_entry_restores_batch_qty`, `TestPOSClosingEntry.test_cancel_with_ten_invoices_unconsolidates_after_commit`

---

<a id="e-acc-sinv-085"></a>

### E-ACC-SINV-085 · Commit reversal outcome

`automation` · trigger `called-by:unconsolidate_pos_invoices` · applies to POS Invoice Merge Log · confidence high

In test flag mode execute directly. Otherwise roll back on failure, use the last logged message or exception text and request Submitted for any closing. Commit and publish completion to the session user even after an error. The initial lookup is outside this handler. Failure after entering the protected operation is rethrown after recovery.

**Conditions**

- Otherwise roll back on failure, use the last logged message or exception text and request Submitted for any closing.
- Commit and publish completion to the session user even after an error.

**Steps**

1. In test flag mode execute directly.
2. Otherwise roll back on failure, use the last logged message or exception text and request Submitted for any closing.
3. Commit and publish completion to the session user even after an error.

**Refused when**

- The original cancellation failure is raised again after recording it.

**Evidence** [pos_invoice_merge_log.py L692–709](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L692-L709) `cancel_merge_logs`; [pos_invoice_merge_log.py L669–676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L669-L676) `cancel_merge_logs`

**Tests cited** `TestPOSClosingEntry.test_failed_cancel_keeps_closing_entry_submitted`, `TestPOSClosingEntry.test_failed_background_cancel_is_marked_failed_and_can_be_retried`

---

<a id="e-acc-sinv-086"></a>

### E-ACC-SINV-086 · Recover after rollback

`state` · trigger `called-by:create_merge_logs` · applies to POS Invoice Merge Log · confidence high

Extract the message member when possible and otherwise stringify the input. Reread closing document status. Leave missing or draft closings alone. Serialize list errors as JSON, then store the error and force Failed for cancelled documents or use the requested status otherwise.

**Conditions**

- Extract the message member when possible and otherwise stringify the input.
- Serialize list errors as JSON, then store the error and force Failed for cancelled documents or use the requested status otherwise.

**Steps**

1. Extract the message member when possible and otherwise stringify the input.
2. Reread closing document status.
3. Leave missing or draft closings alone.
4. Serialize list errors as JSON, then store the error and force Failed for cancelled documents or use the requested status otherwise.

**Evidence** [pos_invoice_merge_log.py L712–720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L712-L720) `set_closing_entry_status_after_failure`; [pos_invoice_merge_log.py L762–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L762-L766) `get_error_message`

**Tests cited** `TestPOSClosingEntry.test_failed_cancel_keeps_closing_entry_submitted`, `TestPOSClosingEntry.test_failed_submit_keeps_closing_entry_draft`, `TestPOSClosingEntry.test_failed_background_cancel_is_marked_failed_and_can_be_retried`

---

<a id="e-acc-sinv-087"></a>

### E-ACC-SINV-087 · Deduplicate closing work

`automation` · trigger `called-by:consolidate_pos_invoices` · applies to POS Invoice Merge Log · confidence high

After checking the scheduler derive the same job key for either operation by appending the closing name to the `pos_invoice_merge` prefix with two colons. Running means that key is enqueued. If absent enqueue on the long queue after commit with timeout 10000 seconds and event `processing_merge_logs`, requesting immediate execution in developer mode or tests. Alert the operator to the direction only for a new job.

**Conditions**

- After checking the scheduler derive the same job key for either operation by appending the closing name to the `pos_invoice_merge` prefix with two colons.
- If absent enqueue on the long queue after commit with timeout 10000 seconds and event `processing_merge_logs`, requesting immediate execution in developer mode or tests.
- Alert the operator to the direction only for a new job.

**Steps**

1. After checking the scheduler derive the same job key for either operation by appending the closing name to the `pos_invoice_merge` prefix with two colons.
2. Running means that key is enqueued.
3. If absent enqueue on the long queue after commit with timeout 10000 seconds and event `processing_merge_logs`, requesting immediate execution in developer mode or tests.
4. Alert the operator to the direction only for a new job.

**Settings**

- Site `developer_mode` requests immediate processing.

**Porting notes**

- Check and enqueue are separate operations.

**Evidence** [pos_invoice_merge_log.py L723–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L723-L746) `enqueue_job`; [pos_invoice_merge_log.py L749–750](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L749-L750) `is_merge_job_running`; [pos_invoice_merge_log.py L753–754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L753-L754) `get_merge_job_id`

**Tests cited** `TestPOSClosingEntry.test_cancel_with_ten_invoices_unconsolidates_after_commit`, `TestPOSClosingEntry.test_failed_background_cancel_is_marked_failed_and_can_be_retried`

---

<a id="e-acc-sinv-088"></a>

### E-ACC-SINV-088 · Require a scheduler

`validation` · trigger `called-by:enqueue_job` · applies to POS Invoice Merge Log · confidence high

Check scheduler availability before queuing merge work. Tests bypass the inactivity restriction.

**Conditions**

- Check scheduler availability before queuing merge work.

**Refused when**

- An inactive scheduler outside tests blocks submission of the job and reports scheduler unavailability.

**Evidence** [pos_invoice_merge_log.py L757–759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice_merge_log/pos_invoice_merge_log.py#L757-L759) `check_scheduler_status`

---

<a id="e-acc-sinv-089"></a>

### E-ACC-SINV-089 · Identify receipt and customer

`validation` · trigger `validate` · applies to POS Invoice · confidence high

Require a customer before testing the integer payment-inclusion flag `is_pos`. Both are necessary even before shared validation.

**Conditions**

- Require a customer before testing the integer payment-inclusion flag `is_pos`.
- Both are necessary even before shared validation.

**Refused when**

- An absent customer requires selecting one.
- A false payment flag requires enabling payments.

**Evidence** [pos_invoice.py L205–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L205-L213) `POSInvoice.validate`

---

<a id="e-acc-sinv-090"></a>

### E-ACC-SINV-090 · Validate receipt before status

`validation` · trigger `validate` · applies to POS Invoice · confidence high

Invoke the ancestor beyond Sales Invoice, then check posting time, opening, mode, payment table, stock and selling unit integrality, receivable and write-off accounts and loyalty. Recompute paid amount before checking change and its account. Check cost centers, warehouse, supplier delivery, tracking identifiers, stock and return quantities in order.

**Conditions**

- Recompute paid amount before checking change and its account.

**Porting notes**

- Inheritance deliberately skips the Sales Invoice validation override.

**Evidence** [pos_invoice.py L214–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L214-L233) `POSInvoice.validate`

**Tests cited** `TestPOSInvoice.test_drop_ship_item_not_allowed`, `TestPOSInvoice.test_serial_and_batch_item_with_only_batch_in_fields`, `TestPOSInvoice.test_paid_and_change_amount_are_recomputed_on_submit`

---

<a id="e-acc-sinv-091"></a>

### E-ACC-SINV-091 · Finish receipt checks

`validation` · trigger `validate, before_submit` · applies to POS Invoice · confidence high

During validation derive status, check named payment modes for enabled status unless consolidating and limit absolute paid plus absolute write-off on returns to the absolute rounded or fallback grand total plus one tenth of a grand-total precision unit. Refuse negative sale payments or positive refunds and, on nondraft returns, a nonzero tender sum rounded at grand-total precision below the signed total. Require matching profile company and, on submitted sales without partial payment permission, paid plus write-off rounded at grand-total precision at least equal to the rounded total when nonzero, otherwise the grand total. Refresh packing and check a supplied coupon against the customer when counted. Separately before submission, enforce required fields for the active receipt type, skipping checkboxes, unknown fields and rich text containing an image, treating null and empty lists as blank and testing other text after stripping markup and whitespace. At outstanding precision round the selected total less write-off and paid separately, then round the former less the latter if positive and store zero otherwise. For packing, an integer stock flag of one requests regeneration and any other value clears packed lines. Apply the order-based coupon exception in [E-ACC-SINV-316](/kb/rules/e-acc-sinv-3/#e-acc-sinv-316) and the validity checks in [E-ACC-SINV-748](/kb/rules/e-acc-sinv-7/#e-acc-sinv-748).

**Conditions**

- Only nonconsolidated receipts check enabled modes.
- The absolute ceiling applies to returns and the signed sum test requires a nondraft return and a nonzero rounded sum.
- Only submitted nonreturns without partial payment permission require coverage.
- A present counted coupon triggers customer validation.
- Only the configured invoice type enforces required checkout fields before submission.

**Settings**

- POS Settings `invoice_type` selects mandatory fields. POS Profile `allow_partial_payment` relaxes coverage.

**Refused when**

- A disabled tender is refused by mode name.
- Excess absolute return settlement fails the total ceiling.
- A negative sale amount requires correction of the payment row.
- A positive refund requires correction of the payment row.
- An excessive nondraft refund reports the invoice limit.
- A profile company mismatch identifies the conflicting companies.
- Underpayment when full coverage is mandatory raises a partial payment error.
- Missing checkout values are reported together by label.

**Evidence** [pos_invoice.py L234–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L234-L241) `POSInvoice.validate`; [pos_invoice.py L243–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L243-L245) `POSInvoice.before_submit`; [sales_invoice.py L1427–1438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1427-L1438) `SalesInvoice.validate_pos`; [mode_of_payment.py L86–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/mode_of_payment/mode_of_payment.py#L86-L88) `validate_enabled_mode_of_payment`; [pos_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L586-L599) `POSInvoice.validate_payment_amount`; [pos_invoice.py L601–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L601-L607) `POSInvoice.validate_company_with_pos_company`; [sales_invoice.py L1486–1500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1486-L1500) `SalesInvoice.validate_full_payment`; [sales_invoice.py L1440–1474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1440-L1474) `SalesInvoice.validate_mandatory_pos_fields`; [pos_invoice.py L609–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L609-L615) `POSInvoice.set_outstanding_amount`; [sales_invoice.py L1653–1659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1653-L1659) `SalesInvoice.update_packing_list`

**Tests cited** `TestPOSInvoice.test_without_payment`, `TestPOSInvoice.test_partial_payment`, `TestPOSInvoice.test_split_payment_matching_total_is_full_payment`, `TestPOSInvoice.test_write_off_comparisons_are_rounded`

**Audit** round 1: incomplete

---

<a id="e-acc-sinv-092"></a>

### E-ACC-SINV-092 · Update receipt rewards

`state` · trigger `on_submit` · applies to POS Invoice · confidence high

For a non-return with a loyalty program create the earning entry. For a linked return with a program delete and regenerate the original receipt’s earning entry. Separately apply redemption only with both the redemption flag and nonzero points.

**Conditions**

- Separately apply redemption only with both the redemption flag and nonzero points.

**Steps**

1. For a non-return with a loyalty program create the earning entry.
2. For a linked return with a program delete and regenerate the original receipt’s earning entry.
3. Separately apply redemption only with both the redemption flag and nonzero points.

**Evidence** [pos_invoice.py L247–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L247-L256) `POSInvoice.on_submit`

**Tests cited** `TestPOSInvoice.test_loyalty_points`, `TestPOSInvoice.test_loyalty_points_redeemption`, `TestPOSInvoice.test_cross_doctype_loyalty_points_redemption`

---

<a id="e-acc-sinv-093"></a>

### E-ACC-SINV-093 · Submit tracking and coupon records

`state` · trigger `on_submit` · applies to POS Invoice · confidence high

Check phone payments, persist status and refresh the original. Prepare return bundles, convert legacy fields on both regular and packed tables, create packed bundles then submit bundles in both tables. Count a coupon as used only if present and eligible. Finally remove unallocated payment rows.

**Conditions**

- Count a coupon as used only if present and eligible.

**Steps**

1. Check phone payments, persist status and refresh the original.
2. Prepare return bundles, convert legacy fields on both regular and packed tables, create packed bundles then submit bundles in both tables.
3. Count a coupon as used only if present and eligible.
4. Finally remove unallocated payment rows.

**Evidence** [pos_invoice.py L257–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L257-L272) `POSInvoice.on_submit`

**Tests cited** `TestPOSInvoice.test_packed_row_gets_a_bundle_at_submit`, `TestPOSInvoice.test_consolidation_does_not_count_coupon_again`

---

<a id="e-acc-sinv-094"></a>

### E-ACC-SINV-094 · Direct credit after a mode switch

`state` · trigger `on_submit` · applies to POS Invoice · confidence high

Only a return in Sales Invoice mode immediately creates and links a consolidated Sales Invoice and refreshes receipt status. Map onto a new POS return, mark checkout origin and both consolidation flags and take the original receipt’s consolidated invoice as return target.

**Conditions**

- Only a return in Sales Invoice mode immediately creates and links a consolidated Sales Invoice and refreshes receipt status.

**Steps**

1. Only a return in Sales Invoice mode immediately creates and links a consolidated Sales Invoice and refreshes receipt status.
2. Map onto a new POS return, mark checkout origin and both consolidation flags and take the original receipt’s consolidated invoice as return target.

**Evidence** [pos_invoice.py L274–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L274-L275) `POSInvoice.on_submit`; [pos_invoice.py L331–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L331-L334) `POSInvoice.create_and_add_consolidated_sales_invoice`; [pos_invoice.py L336–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L336-L346) `POSInvoice.create_return_sales_invoice`

**Tests cited** `TestPOSInvoice.test_cancel_return_made_in_sales_invoice_mode`, `TestPOSClosingEntry.test_pos_invoice_in_sales_invoice_mode`

---

<a id="e-acc-sinv-095"></a>

### E-ACC-SINV-095 · Map a direct credit

`integration` · trigger `on_submit` · applies to POS Invoice · confidence high

Map each item to a sales item retaining the source receipt and row keys. Resolve its reversed sales item from the original receipt and original POS item key. Map taxes and payments individually, replace all three child lists then save and submit the credit. This path runs for a receipt return in Sales Invoice mode. The lookup joins nonreturn sales to their children by parent and both original receipt keys. It takes the first result without ordering or status restriction and leaves the link null on no match or any lookup exception.

**Steps**

1. Map each item to a sales item retaining the source receipt and row keys.
2. Resolve its reversed sales item from the original receipt and original POS item key.
3. Map taxes and payments individually, replace all three child lists then save and submit the credit.

**Evidence** [pos_invoice.py L347–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L347-L371) `POSInvoice.create_return_sales_invoice`; [pos_invoice.py L274–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L274-L275) `POSInvoice.on_submit`; [sales_and_purchase_return.py L1949–1969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1949-L1969) `get_sales_invoice_item_from_consolidated_invoice`

**Tests cited** `TestPOSInvoice.test_cancel_return_made_in_sales_invoice_mode`, `TestPOSClosingEntry.test_pos_invoice_in_sales_invoice_mode`

---

<a id="e-acc-sinv-096"></a>

### E-ACC-SINV-096 · Protect merged receipts

`validation` · trigger `before_cancel` · applies to POS Invoice · confidence high

If a consolidation link points to a submitted sale, look up one parent reference ignoring permissions. No link or a nonsubmitted sale bypasses this check. Block cancellation when the linked sale is submitted and direct the operator to reverse the closing or sale first.

**Conditions**

- If a consolidation link points to a submitted sale, look up one parent reference ignoring permissions.

**Refused when**

- Require cancellation of the identified closing first, or the consolidated sale if no reference exists.

**Edge cases**

- The parent lookup does not restrict parent type.

**Evidence** [pos_invoice.py L277–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L277-L298) `POSInvoice.before_cancel`

**Tests cited** `TestPOSInvoice.test_cancel_return_made_in_sales_invoice_mode`

---

<a id="e-acc-sinv-097"></a>

### E-ACC-SINV-097 · Cancel a receipt

`state` · trigger `on_cancel` · applies to POS Invoice · confidence high

Ignore payment ledger and tracking bundle backlinks and invoke cancellation above Sales Invoice. With a loyalty program delete the earning entry on sales or rebuild the original’s entry for linked returns. Store Cancelled, refresh the original, cancel eligible coupon usage if a code exists and delink bundles.

**Conditions**

- Store Cancelled, refresh the original, cancel eligible coupon usage if a code exists and delink bundles.

**Steps**

1. Ignore payment ledger and tracking bundle backlinks and invoke cancellation above Sales Invoice.
2. With a loyalty program delete the earning entry on sales or rebuild the original’s entry for linked returns.
3. Store Cancelled, refresh the original, cancel eligible coupon usage if a code exists and delink bundles.

**Evidence** [pos_invoice.py L300–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L300-L319) `POSInvoice.on_cancel`

**Tests cited** `TestPOSInvoice.test_return_updates_status_of_original`

---

<a id="e-acc-sinv-098"></a>

### E-ACC-SINV-098 · Refresh the returned sale

`state` · trigger `on_submit/on_cancel` · applies to POS Invoice · confidence high

Only a return with an original receipt recomputes and persists that original POS invoice’s status. Unlinked returns change no other receipt.

**Conditions**

- Only a return with an original receipt recomputes and persists that original POS invoice’s status.

**Steps**

1. Only a return with an original receipt recomputes and persists that original POS invoice’s status.
2. Unlinked returns change no other receipt.

**Evidence** [pos_invoice.py L321–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L321-L323) `POSInvoice.update_status_of_return_against`

**Tests cited** `TestPOSInvoice.test_return_updates_status_of_original`

---

<a id="e-acc-sinv-099"></a>

### E-ACC-SINV-099 · Remove empty tenders

`state` · trigger `on_submit` · applies to POS Invoice · confidence high

Retain payment children whose amount is neither zero, null nor empty text. Delete persisted zero-amount payment rows by parent name without filtering parent type.

**Conditions**

- Delete persisted zero-amount payment rows by parent name without filtering parent type.

**Steps**

1. Retain payment children whose amount is neither zero, null nor empty text.
2. Delete persisted zero-amount payment rows by parent name without filtering parent type.

**Edge cases**

- The database deletion condition is narrower for null values.

**Evidence** [pos_invoice.py L325–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L325-L329) `POSInvoice.clear_unallocated_mode_of_payments`

**Audit** round 1: faithful

---

<a id="e-acc-sinv-100"></a>

### E-ACC-SINV-100 · Detach cancelled receipt bundles

`state` · trigger `on_cancel` · applies to POS Invoice · confidence high

For each regular line with a bundle, if the receipt lacks a consolidation link first mark the bundle cancelled and empty its voucher number. Regardless of consolidation cancel the bundle document and clear the line reference.

**Conditions**

- For each regular line with a bundle, if the receipt lacks a consolidation link first mark the bundle cancelled and empty its voucher number.

**Steps**

1. For each regular line with a bundle, if the receipt lacks a consolidation link first mark the bundle cancelled and empty its voucher number.
2. Regardless of consolidation cancel the bundle document and clear the line reference.

**Evidence** [pos_invoice.py L373–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L373-L384) `POSInvoice.delink_serial_and_batch_bundle`

---

<a id="e-acc-sinv-101"></a>

### E-ACC-SINV-101 · Submit draft bundles

`state` · trigger `on_submit` · applies to POS Invoice · confidence high

For each linked bundle in the requested table submit only draft documents, bypassing voucher validation. Other bundle states and unlinked rows remain untouched.

**Conditions**

- For each linked bundle in the requested table submit only draft documents, bypassing voucher validation.

**Steps**

1. For each linked bundle in the requested table submit only draft documents, bypassing voucher validation.
2. Other bundle states and unlinked rows remain untouched.

**Evidence** [pos_invoice.py L386–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L386-L393) `POSInvoice.submit_serial_batch_bundle`

**Tests cited** `TestPOSInvoice.test_packed_row_gets_a_bundle_at_submit`

---

<a id="e-acc-sinv-102"></a>

### E-ACC-SINV-102 · Match phone settlement

`validation` · trigger `on_submit` · applies to POS Invoice · confidence high

For a Phone tender with nonnegative amount look up a Paid request for this POS Invoice and mode. A missing or zero request total passes this check. Reject a nonzero request total that differs from the row amount. The lookup selects a single total without an explicit ordering or aggregation across requests.

**Conditions**

- A Phone tender has a nonnegative amount.
- Only a matching Paid request with a nonzero total can cause a mismatch.

**Refused when**

- A truthy paid request grand total unequal to the tender blocks submission and identifies the incomplete mode.

**Evidence** [pos_invoice.py L395–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L395-L412) `POSInvoice.check_phone_payments`

---

<a id="e-acc-sinv-103"></a>

### E-ACC-SINV-103 · Scope availability checks

`validation` · trigger `validate` · applies to POS Invoice · confidence high

Skip returns, globally permitted negative stock and drafts whose profile does not require stock validation on save. Keep coded rows without a tracking bundle and exit if empty. Expand active bundles, total demand, calculate availability and select keys to check before validating each bundle or eligible ordinary row.

**Conditions**

- Skip returns, globally permitted negative stock and drafts whose profile does not require stock validation on save.
- Keep coded rows without a tracking bundle and exit if empty.
- Expand active bundles, total demand, calculate availability and select keys to check before validating each bundle or eligible ordinary row.

**Settings**

- Stock Settings `allow_negative_stock` disables this validation.
- POS Profile `validate_stock_on_save` extends checks to drafts.

**Evidence** [pos_invoice.py L414–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L414-L443) `POSInvoice.validate_stock_availablility`

**Tests cited** `TestPOSInvoice.test_bundle_stock_availability_validation`, `TestPOSInvoice.test_stock_check_adds_up_rows_of_same_item`, `TestPOSInvoice.test_stock_check_excludes_reserved_stock`, `TestPOSInvoice.test_reserved_stock_is_checked_for_item_allowing_negative_stock`

---

<a id="e-acc-sinv-104"></a>

### E-ACC-SINV-104 · Ordinary stock shortages

`validation` · trigger `called-by:POSInvoice.validate_stock_availablility` · applies to POS Invoice · confidence high

For a selected item and warehouse compare unrounded availability with zero first, then aggregate requirement. Equality with positive requirement passes. Reject nonpositive availability or a shortage against the combined quantity. The shortage report rounds available and required amounts to two places only for display.

**Conditions**

- The receipt is not a return and global negative stock permission is off.
- The receipt is outside draft or the profile requires stock validation on save.
- The row has an item code and lacks a tracking bundle.
- The item is outside the active product bundles and the item and warehouse key was selected for checking.

**Settings**

- Stock Settings `allow_negative_stock` disables this validation.
- POS Profile `validate_stock_on_save` extends checks to drafts.

**Refused when**

- Nonpositive availability is reported as no stock with row, item and warehouse.
- A positive shortfall reports available and needed quantities at two decimal places.

**Evidence** [pos_invoice.py L414–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L414-L443) `POSInvoice.validate_stock_availablility`; [pos_invoice.py L445–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L445-L463) `POSInvoice.validate_item_stock`

**Tests cited** `TestPOSInvoice.test_stock_check_adds_up_rows_of_same_item`, `TestPOSInvoice.test_stock_check_excludes_reserved_stock`

---

<a id="e-acc-sinv-105"></a>

### E-ACC-SINV-105 · Bundle component shortages

`validation` · trigger `called-by:POSInvoice.validate_stock_availablility` · applies to POS Invoice · confidence high

For each component selected for checking in the parent warehouse compare available with aggregate required quantity. Equality passes. Collect every short component on this bundle row. If any component falls short, refuse the bundle and report the short components together. Display each required and available quantity rounded to two places.

**Conditions**

- The receipt is not a return and global negative stock permission is off.
- The receipt is outside draft or the profile requires stock validation on save.
- The row has an item code and lacks a tracking bundle.
- The item is an active product bundle and the component is selected for checking in its warehouse.

**Settings**

- Stock Settings `allow_negative_stock` disables this validation.
- POS Profile `validate_stock_on_save` extends checks to drafts.

**Refused when**

- Any shortfall raises a bundle-specific error identifying row, bundle, warehouse and component quantities rounded to two places.

**Evidence** [pos_invoice.py L414–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L414-L443) `POSInvoice.validate_stock_availablility`; [pos_invoice.py L465–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L465-L487) `POSInvoice.validate_bundle_stock`

**Tests cited** `TestPOSInvoice.test_bundle_stock_availability_validation`

---

<a id="e-acc-sinv-106"></a>

### E-ACC-SINV-106 · Receipt mode restriction

`validation` · trigger `validate` · applies to POS Invoice · confidence high

Cache the configured invoice type for later processing. In Sales Invoice mode only returns may use this receipt type.

**Conditions**

- In Sales Invoice mode only returns may use this receipt type.

**Settings**

- POS Settings `invoice_type` selects direct or receipt processing.

**Refused when**

- A new sale in direct mode must use Sales Invoice.

**Evidence** [pos_invoice.py L489–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L489-L492) `POSInvoice.validate_is_pos_using_sales_invoice`

**Tests cited** `TestPOSClosingEntry.test_pos_invoice_in_sales_invoice_mode`

---

<a id="e-acc-sinv-107"></a>

### E-ACC-SINV-107 · Tracking requirement and last-row behavior

`validation` · trigger `validate` · applies to POS Invoice · confidence high

Serial and batch items need a bundle unless using separate fields. With separate fields require serials unless automatic outward selection applies to a batch item, then require the batch for batched items. Check serial errors first. The message resets on each iteration and only the final row can fail here. Automatic picking requires a nonreturn Delivery Note, Sales Invoice or POS Invoice and the outward bundle setting.

**Conditions**

- Serial and batch items need a bundle unless using separate fields.
- With separate fields require serials unless automatic outward selection applies to a batch item, then require the batch for batched items.
- The message resets on each iteration and only the final row can fail here.

**Settings**

- Stock Settings `auto_create_serial_and_batch_bundle_for_outward` defaults on.

**Refused when**

- A remaining missing serial or batch selection blocks validation and identifies the row and item.

**Evidence** [pos_invoice.py L494–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L494-L513) `POSInvoice.validate_serialised_or_batched_item`; [stock_controller.py L659–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L659-L665) `StockController.auto_picks_outward_serial_batch`; [stock_settings.json L358–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L358-L363) `<module>`

**Tests cited** `TestPOSInvoice.test_serial_and_batch_item_with_only_batch_in_fields`

---

<a id="e-acc-sinv-108"></a>

### E-ACC-SINV-108 · Return quantity sign

`validation` · trigger `validate` · applies to POS Invoice · confidence high

Check every line only on returns. Quantities equal to zero or below pass this comparison.

**Conditions**

- Check every line only on returns.

**Refused when**

- A positive return quantity requires removing the indicated item and identifies its row.

**Evidence** [pos_invoice.py L515–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L515-L526) `POSInvoice.validate_return_items_qty`

**Tests cited** `TestPOSInvoice.test_partial_pos_returns`

---

<a id="e-acc-sinv-109"></a>

### E-ACC-SINV-109 · Return serial provenance

`validation` · trigger `validate` · applies to POS Invoice · confidence high

On returns split any serial field and find each serial in an item of the original receipt. Match the entire field or a newline-delimited first, middle or last token using database pattern matching. This query has no item code predicate. If a serial has no matching source row, reject the return. Keep list inputs as supplied. For text split on commas and newlines, trim tokens and discard empty ones. There is no separate exemption for an unlinked return.

**Conditions**

- A receipt return has a populated serial number field.

**Refused when**

- An unfound serial is refused with row, serial and original receipt.

**Evidence** [pos_invoice.py L515–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L515-L519) `POSInvoice.validate_return_items_qty`; [pos_invoice.py L527–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L527-L552) `POSInvoice.validate_return_items_qty`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

**Tests cited** `TestPOSInvoice.test_pos_return_for_serialized_item`

---

<a id="e-acc-sinv-110"></a>

### E-ACC-SINV-110 · Require payment rows

`validation` · trigger `validate` · applies to POS Invoice · confidence high

At least one payment row must exist for a receipt. This test alone does not inspect amounts.

**Conditions**

- At least one payment row must exist for a receipt.

**Refused when**

- An empty table requires adding a payment method.

**Evidence** [pos_invoice.py L554–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L554-L556) `POSInvoice.validate_mode_of_payment`

**Tests cited** `TestPOSInvoice.test_without_payment`

---

<a id="e-acc-sinv-111"></a>

### E-ACC-SINV-111 · Change account ownership

`validation` · trigger `validate` · applies to POS Invoice · confidence high

When change and its account are both present compare cached account company to invoice company. Otherwise this ownership check is skipped.

**Conditions**

- When change and its account are both present compare cached account company to invoice company.
- Otherwise this ownership check is skipped.

**Refused when**

- Different companies block saving and identify the account and company.

**Evidence** [pos_invoice.py L558–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L558-L568) `POSInvoice.validate_change_account`

---

<a id="e-acc-sinv-112"></a>

### E-ACC-SINV-112 · Recompute change

`calculation` · trigger `validate` · applies to POS Invoice · confidence high

Zero both change amounts. Prefer nonzero rounded total to grand total. Only if the numeric paid amount plus write-off rounded to grand total precision exceeds that total, calculate change at its own precision and convert the rounded change at base change precision. Require a change account for any nonzero change.

**Conditions**

- Only if the numeric paid amount plus write-off rounded to grand total precision exceeds that total, calculate change at its own precision and convert the rounded change at base change precision.

**Steps**

1. Zero both change amounts.
2. Prefer nonzero rounded total to grand total.
3. Only if the numeric paid amount plus write-off rounded to grand total precision exceeds that total, calculate change at its own precision and convert the rounded change at base change precision.

**Refused when**

- Nonzero numeric change without an account requires a change account.

**Formula**

Change equals paid plus write-off less selected total on excess. Base change equals change times `conversion_rate`.

**Evidence** [pos_invoice.py L570–584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L570-L584) `POSInvoice.validate_change_amount`

**Tests cited** `TestPOSInvoice.test_pos_change_amount`, `TestPOSInvoice.test_paid_and_change_amount_are_recomputed_on_submit`, `TestPOSInvoice.test_write_off_comparisons_are_rounded`, `TestPOSInvoice.test_payment_and_write_off_above_total_gives_change`

---

<a id="e-acc-sinv-113"></a>

### E-ACC-SINV-113 · Payment direction

`validation` · trigger `validate` · applies to POS Invoice · confidence high

Sum payment amounts without changing their signs. Reject any negative payment on a sale and any positive payment on a return. A zero payment passes in either direction.

**Conditions**

- The payment row belongs to a sale or a return.
- The sign test depends on that direction.

**Refused when**

- A negative sale payment is rejected with its row and required positive direction.
- A positive return payment is rejected with its row and required negative direction.

**Evidence** [pos_invoice.py L586–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L586-L593) `POSInvoice.validate_payment_amount`

---

<a id="e-acc-sinv-114"></a>

### E-ACC-SINV-114 · Limit repayment

`validation` · trigger `validate` · applies to POS Invoice · confidence high

For nondraft returns round summed payments to grand total precision and compare against rounded total or grand total if rounded total is false. Ignore a zero sum. Refuse a nonzero payment sum below the signed invoice total.

**Conditions**

- For nondraft returns round summed payments to grand total precision and compare against rounded total or grand total if rounded total is false.

**Refused when**

- A nonzero sum below the signed invoice total exceeds the refund limit and the positive limit is shown.

**Evidence** [pos_invoice.py L586–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L586-L589) `POSInvoice.validate_payment_amount`; [pos_invoice.py L595–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L595-L599) `POSInvoice.validate_payment_amount`

**Tests cited** `TestPOSInvoice.test_pos_returns_with_repayment`, `TestPOSInvoice.test_partial_pos_returns`

---

<a id="e-acc-sinv-115"></a>

### E-ACC-SINV-115 · Match receipt company

`validation` · trigger `validate` · applies to POS Invoice · confidence high

Compare invoice company with the database company of the selected POS profile. Only an equal result passes.

**Conditions**

- Only an equal result passes.

**Refused when**

- A mismatch prevents saving and displays both companies.

**Evidence** [pos_invoice.py L601–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L601-L607) `POSInvoice.validate_company_with_pos_company`

---

<a id="e-acc-sinv-116"></a>

### E-ACC-SINV-116 · Uncollected receipt balance

`calculation` · trigger `before_submit` · applies to POS Invoice · confidence high

Use nonzero rounded total or grand total less write-off. Round this result and paid amount separately at outstanding precision. Round their difference again only when the first exceeds the second, otherwise set zero.

**Conditions**

- Round their difference again only when the first exceeds the second, otherwise set zero.

**Steps**

1. Use nonzero rounded total or grand total less write-off.
2. Round this result and paid amount separately at outstanding precision.
3. Round their difference again only when the first exceeds the second, otherwise set zero.

**Formula**

Outstanding equals the positive part of rounded net obligation less rounded paid amount, rounded to outstanding precision.

**Evidence** [pos_invoice.py L609–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L609-L615) `POSInvoice.set_outstanding_amount`

**Tests cited** `TestPOSInvoice.test_partial_payment`, `TestPOSInvoice.test_partly_paid_invoices`, `TestPOSInvoice.test_write_off_counts_as_paid`

---

<a id="e-acc-sinv-117"></a>

### E-ACC-SINV-117 · Reward destinations

`defaulting` · trigger `validate` · applies to POS Invoice · confidence high

When redeeming and either redemption account or cost center is absent, fetch both from the program and fill only missing values. Invoke points validation only with redemption enabled, a program and nonzero points.

**Conditions**

- When redeeming and either redemption account or cost center is absent, fetch both from the program and fill only missing values.
- Invoke points validation only with redemption enabled, a program and nonzero points.

**Steps**

1. When redeeming and either redemption account or cost center is absent, fetch both from the program and fill only missing values.
2. Invoke points validation only with redemption enabled, a program and nonzero points.

**Porting notes**

- The company, balance and value checks appear in [E-ACC-SINV-665](/kb/rules/e-acc-sinv-6/#e-acc-sinv-665) and [E-ACC-SINV-666](/kb/rules/e-acc-sinv-6/#e-acc-sinv-666).

**Evidence** [pos_invoice.py L617–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L617-L630) `POSInvoice.validate_loyalty_transaction`

**Tests cited** `TestPOSInvoice.test_loyalty_points_redeemption`, `TestPOSInvoice.test_loyalty_amount_is_recomputed_and_negative_points_refused`

---

<a id="e-acc-sinv-118"></a>

### E-ACC-SINV-118 · Receipt status persistence

`state` · trigger `validate` · applies to POS Invoice · confidence high

New records return immediately, setting Draft only on amendments. With no explicit status, ordinary drafts become Draft. For cancelled records the branch assigns Cancelled only to the local argument. Supplying a status skips derivation. When update is requested write the object’s status with the caller’s modification-time option. Persistence defaults off and modification time updates default on.

**Conditions**

- New records return immediately, setting Draft only on amendments.
- For cancelled records the branch assigns Cancelled only to the local argument.
- Supplying a status skips derivation.
- When update is requested write the object’s status with the caller’s modification-time option.

**Steps**

1. New records return immediately, setting Draft only on amendments.
2. With no explicit status, ordinary drafts become Draft.
3. For cancelled records the branch assigns Cancelled only to the local argument.
4. Supplying a status skips derivation.
5. When update is requested write the object’s status with the caller’s modification-time option.

**Edge cases**

- Cancellation itself explicitly stores status in [E-ACC-SINV-097](/kb/rules/e-acc-sinv-1/#e-acc-sinv-097).

**Evidence** [pos_invoice.py L632–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L632-L642) `POSInvoice.set_status`; [pos_invoice.py L686–690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L686-L690) `POSInvoice.set_status`

---

<a id="e-acc-sinv-119"></a>

### E-ACC-SINV-119 · Receipt debt priority

`state` · trigger `validate` · applies to POS Invoice · confidence high

For a submitted receipt without a status override prefer Consolidated whenever a consolidation link exists. Otherwise positive outstanding past the due date is Overdue, then a balance strictly between zero and nonzero rounded total or fallback grand total is Partly Paid, then remaining positive balances due today or later are Unpaid. Each debt status takes its and Discounted variant only when marked discounted and discounting is Disbursed.

**Conditions**

- For a submitted receipt without a status override prefer Consolidated whenever a consolidation link exists.
- Otherwise positive outstanding past the due date is Overdue, then a balance strictly between zero and nonzero rounded total or fallback grand total is Partly Paid, then remaining positive balances due today or later are Unpaid.
- Each debt status takes its and Discounted variant only when marked discounted and discounting is Disbursed.

**Steps**

1. For a submitted receipt without a status override prefer Consolidated whenever a consolidation link exists.
2. Otherwise positive outstanding past the due date is Overdue, then a balance strictly between zero and nonzero rounded total or fallback grand total is Partly Paid, then remaining positive balances due today or later are Unpaid.
3. Each debt status takes its and Discounted variant only when marked discounted and discounting is Disbursed.

**Evidence** [pos_invoice.py L638–671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L638-L671) `POSInvoice.set_status`

**Tests cited** `TestPOSInvoice.test_partly_paid_invoices`, `TestPOSInvoice.test_discounted_invoice_status`, `TestPOSInvoiceMergeLog.test_consolidated_invoice_creation`

---

<a id="e-acc-sinv-120"></a>

### E-ACC-SINV-120 · Receipt settlement priority

`state` · trigger `validate` · applies to POS Invoice · confidence high

After the preceding submitted debt and consolidation checks, a non-return with nonpositive outstanding and a submitted return becomes Credit Note Issued. Otherwise select Return for a return, Paid for nonpositive outstanding, or Submitted as fallback. An explicit status skips derivation.

**Conditions**

- After the preceding submitted debt and consolidation checks, a non-return with nonpositive outstanding and a submitted return becomes Credit Note Issued.
- Otherwise select Return for a return, Paid for nonpositive outstanding, or Submitted as fallback.
- An explicit status skips derivation.

**Steps**

1. After the preceding submitted debt and consolidation checks, a non-return with nonpositive outstanding and a submitted return becomes Credit Note Issued.
2. Otherwise select Return for a return, Paid for nonpositive outstanding, or Submitted as fallback.
3. An explicit status skips derivation.

**Evidence** [pos_invoice.py L640–645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L640-L645) `POSInvoice.set_status`; [pos_invoice.py L672–685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L672-L685) `POSInvoice.set_status`

**Tests cited** `TestPOSInvoice.test_return_updates_status_of_original`, `TestPOSInvoice.test_partial_pos_returns`

---
