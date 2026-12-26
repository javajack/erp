---
title: "E-ACC-STRUCT: rules 121 to 240"
description: "Rule catalogue for Accounts, periods, cost centres, dimensions, closing and reposting, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Accounts, periods, cost centres, dimensions, closing and reposting](/kb/accounting/e-acc-struct/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-struct-121"></a>

### E-ACC-STRUCT-121 · Require positive stale days

`validation` · trigger `validate` · applies to Accounts Settings · confidence high

If `allow_stale` is off, the integer `stale_days` must be positive. When stale values are allowed this guard is skipped.

**Conditions**

- If `allow_stale` is off, the integer `stale_days` must be positive.
- When stale values are allowed this guard is skipped.

**Settings**

- Accounts Settings `allow_stale` bypasses `stale_days` validation.

**Refused when**

- A nonpositive limit when stale values are disallowed raises a red error requiring at least one day.

**Evidence** [accounts_settings.py L136–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L136-L165) `AccountsSettings.validate`; [accounts_settings.py L167–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L167-L171) `AccountsSettings.validate_stale_days`

**Tests cited** `TestAccountsSettings.test_stale_days`

---

<a id="e-acc-struct-122"></a>

### E-ACC-STRUCT-122 · Switch printed payment fields

`state` · trigger `validate` · applies to Accounts Settings · confidence high

Only when `show_payment_schedule_in_print` changes, the print settings of Sales Order, Sales Invoice, Purchase Order and Purchase Invoice are rewritten. The `print_hide` property of `due_date` takes the integer value of the setting, and the `print_hide` property of `payment_schedule` takes 0 when the setting is on and 1 when it is off. Turning the setting on therefore prints the schedule instead of the due date, and turning it off does the reverse. Field existence is not validated.

**Conditions**

- The setting value differs from the stored value.

**Settings**

- Accounts Settings `show_payment_schedule_in_print` exchanges the due date for the schedule.

**Edge cases**

- This branch does not itself request a cache clear.

**Evidence** [accounts_settings.py L138–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L138-L139) `AccountsSettings.validate`; [accounts_settings.py L173–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L173-L186) `AccountsSettings.enable_payment_schedule_in_print`

---

<a id="e-acc-struct-123"></a>

### E-ACC-STRUCT-123 · Toggle sections and threshold

`state` · trigger `validate; also run by application installation (dimension and subscription sections) and by India Compliance setup (dimension section)` · applies to Accounts Settings · confidence high

For each changed enable switch set the corresponding hidden property to its inverse without field validation and clear caches after changes. Target `accounting_dimensions_section` on dimension hook types, `subscription_section` on subscription hook types including Sales Invoice, Purchase Invoice, Payment Request and POS Invoice, and `overdue_billing_threshold` on Customer Credit Limit.

**Conditions**

- For each changed enable switch set the corresponding hidden property to its inverse without field validation and clear caches after changes.

**Settings**

- Accounts Settings `enable_accounting_dimensions` controls dimension sections.
- Accounts Settings `enable_subscription` controls subscription sections.
- Accounts Settings `enable_overdue_billing_threshold` controls the credit limit threshold.

**Edge cases**

- At installation the dimension and subscription sections are hidden according to the current settings.

**Evidence** [accounts_settings.py L141–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L141-L143) `AccountsSettings.validate`; [accounts_settings.py L153–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L153-L162) `AccountsSettings.validate`; [accounts_settings.py L229–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L229-L232) `toggle_accounting_dimension_sections`; [accounts_settings.py L251–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L251-L254) `toggle_subscription_sections`; [accounts_settings.py L257–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L257-L258) `toggle_overdue_billing_threshold_field`; [accounts_settings.py L261–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L261-L269) `create_property_setter_for_hiding_field`; [hooks.py L702–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L702-L702) `<module>`; [install.py L421–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L421-L425) `toggle_hidden_fields`; [__init__.py L87–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L87-L88) `create_accounting_dimension_fields`

---

<a id="e-acc-struct-124"></a>

### E-ACC-STRUCT-124 · Toggle discounts and loyalty

`state` · trigger `validate; also run by application installation` · applies to Accounts Settings · confidence high

On a changed discount switch show or hide existing `additional_discount_section` and `discount_and_margin` fields on sales invoices, sales orders, delivery notes, quotations, POS invoices, purchase invoices, purchase orders, purchase receipts and all their item types. A changed loyalty switch affects existing `loyalty_points_redemption` on the selling subset only. Hide when disabled and clear caches after changes.

**Conditions**

- A changed loyalty switch affects existing `loyalty_points_redemption` on the selling subset only.
- Hide when disabled and clear caches after changes.

**Steps**

1. On a changed discount switch show or hide existing `additional_discount_section` and `discount_and_margin` fields on sales invoices, sales orders, delivery notes, quotations, POS invoices, purchase invoices, purchase orders, purchase receipts and all their item types.
2. A changed loyalty switch affects existing `loyalty_points_redemption` on the selling subset only.
3. Hide when disabled and clear caches after changes.

**Settings**

- Accounts Settings `enable_discounts_and_margin` controls discounts.
- Accounts Settings `enable_loyalty_point_program` controls redemption.

**Evidence** [accounts_settings.py L18–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L18-L38) `<module>`; [accounts_settings.py L145–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L145-L151) `AccountsSettings.validate`; [accounts_settings.py L161–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L161-L162) `AccountsSettings.validate`; [accounts_settings.py L235–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L235-L241) `toggle_sales_discount_section`; [accounts_settings.py L244–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L244-L248) `toggle_loyalty_point_program_section`; [accounts_settings.py L261–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L261-L269) `create_property_setter_for_hiding_field`; [install.py L421–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L421-L425) `toggle_hidden_fields`

---

<a id="e-acc-struct-125"></a>

### E-ACC-STRUCT-125 · Bound scheduling frequency

`validation` · trigger `validate` · applies to Accounts Settings · confidence high

Only when `auto_reconciliation_job_trigger` changes, require its integer value to be strictly above 0 and below 60 minutes, even if reconciliation is off.

**Conditions**

- Only when `auto_reconciliation_job_trigger` changes, require its integer value to be strictly above 0 and below 60 minutes, even if reconciliation is off.

**Settings**

- Accounts Settings `auto_reconciliation_job_trigger` supplies the interval.

**Refused when**

- An invalid interval requires a value from 1 through 59 minutes.

**Evidence** [accounts_settings.py L164–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L164-L165) `AccountsSettings.validate`; [accounts_settings.py L188–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L188-L191) `AccountsSettings.validate_and_sync_auto_reconcile_config`

---

<a id="e-acc-struct-126"></a>

### E-ACC-STRUCT-126 · Repair reconciliation scheduling

`automation` · trigger `validate` · applies to Accounts Settings · confidence high

On every save with `auto_reconcile_payments` enabled use the supplied interval, falling back to the stored setting and then 15 minutes. Lock the Scheduler Event type, reuse or create the event for Process Payment Reconciliation and `trigger_reconciliation_for_queued_docs`. Update the job found by method or create it, ignoring permissions, with that event, logging enabled, stopped false and Cron frequency starting at minute zero at the chosen step each hour. Disabled saves skip synchronization.

**Conditions**

- Disabled saves skip synchronization.

**Steps**

1. On every save with `auto_reconcile_payments` enabled use the supplied interval, falling back to the stored setting and then 15 minutes.
2. Lock the Scheduler Event type, reuse or create the event for Process Payment Reconciliation and `trigger_reconciliation_for_queued_docs`.
3. Update the job found by method or create it, ignoring permissions, with that event, logging enabled, stopped false and Cron frequency starting at minute zero at the chosen step each hour.
4. Disabled saves skip synchronization.

**Settings**

- Accounts Settings `auto_reconcile_payments` triggers job repair using `auto_reconciliation_job_trigger`.

**Evidence** [accounts_settings.py L193–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L193-L194) `AccountsSettings.validate_and_sync_auto_reconcile_config`; [utils.py L2857–2900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2857-L2900) `sync_auto_reconcile_config`

**Tests cited** `TestAccountsSettings.test_enabling_auto_reconciliation_restores_missing_scheduled_job`, `TestAccountsSettings.test_changing_interval_restores_missing_scheduler_event`, `TestAccountsSettings.test_saving_auto_reconciliation_repairs_existing_job_without_duplicates`

---

<a id="e-acc-struct-127"></a>

### E-ACC-STRUCT-127 · Bound queue size

`validation` · trigger `validate` · applies to Accounts Settings · confidence high

Only when `reconciliation_queue_size` changes, check its integer value against the inclusive range from 5 to 100.

**Conditions**

- Only when `reconciliation_queue_size` changes, check its integer value against the inclusive range from 5 to 100.

**Settings**

- Accounts Settings `reconciliation_queue_size` controls the limit.

**Refused when**

- Outside that range the user must choose a queue size within it.

**Evidence** [accounts_settings.py L196–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L196-L198) `AccountsSettings.validate_and_sync_auto_reconcile_config`

---

<a id="e-acc-struct-128"></a>

### E-ACC-STRUCT-128 · Allow posted dimension updates

`state` · trigger `validate` · applies to Accounts Settings · confidence high

On every save of Accounts Settings in which `repost_allowed_types` has rows, the listed document types are extended with their child table types. For each of these types and each enabled accounting dimension whose field exists on the type without `allow_on_submit`, the flag is set directly on the Custom Field named by type, hyphen and field name. An empty list skips the step, and removing a type from the list does not reset flags set earlier.

**Conditions**

- When `repost_allowed_types` contains entries, extend those document types with child types.
- Empty lists skip this work and removal does not reset previous flags.

**Steps**

1. When `repost_allowed_types` contains entries, extend those document types with child types.
2. For each active dimension field present in metadata but lacking `allow_on_submit`, set that flag directly on the Custom Field keyed by type, hyphen and field name.
3. Empty lists skip this work and removal does not reset previous flags.

**Settings**

- Accounts Settings `repost_allowed_types` determines the scope.

**Porting notes**

- The flag is written directly to the Custom Field record; the code here does not clear the type metadata cache afterwards.
- A field of the dimension name that is not a custom field has no matching record to update.

**Evidence** [accounts_settings.py L165–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L165-L165) `AccountsSettings.validate`; [accounts_settings.py L210–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L210-L219) `AccountsSettings.update_property_for_accounting_dimension`; [accounts_settings.py L272–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L272-L278) `set_allow_on_submit_for_dimension_fields`

---

<a id="e-acc-struct-129"></a>

### E-ACC-STRUCT-129 · Read current date confirmation

`integration` · trigger `api:erpnext.accounts.doctype.accounts_settings.accounts_settings.get_posting_date_confirmation` · applies to Accounts Settings · confidence high

On POST read `confirm_before_resetting_posting_date` directly from Accounts Settings with caching disabled and return its integer value.

**Settings**

- Accounts Settings `confirm_before_resetting_posting_date` supplies the result.

**Evidence** [accounts_settings.py L222–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L222-L226) `get_posting_date_confirmation`

**Tests cited** `TestAccountsSettings.test_posting_date_confirmation_uses_current_setting`

---

<a id="e-acc-struct-130"></a>

### E-ACC-STRUCT-130 · Guide settings changes

`defaulting` · trigger `client` · applies to Accounts Settings · confidence high

Limit repost types to boot defaults and render series controls for Journal Entry, Payment Entry, Purchase Invoice, Purchase Order, Purchase Receipt and Sales Invoice. Enabling immutable accounting requires confirmation about cancellation changes and declining clears the flag. Turning either automatic tax option on clears its counterpart, while turning one off leaves the other unchanged.

**Conditions**

- The behaviour exists only in the browser form.

**Settings**

- Accounts Settings `enable_immutable_ledger` prompts confirmation.

**Evidence** [accounts_settings.js L4–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.js#L4-L67) `<module>`

---

<a id="e-acc-struct-131"></a>

### E-ACC-STRUCT-131 · Use United States terminology

`integration` · trigger `client` · applies to Accounts Settings, Company · confidence high

On regional refresh label the credit controller as credit manager and describe the company freeze date as the last closed date. Label the authorized role as responsible for closing and editing closed periods. The script changes labels only. The framework adds this regional script to the form only when the System Settings `country` is United States.

**Conditions**

- The System Settings country is United States.

**Evidence** [united_states.js L1–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/regional/united_states.js#L1-L16) `<module>`; [meta.py L93–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/meta.py#L93-L98) `FormMeta.add_code`

---

<a id="e-acc-struct-132"></a>

### E-ACC-STRUCT-132 · Name a cost centre

`naming` · trigger `autoname` · applies to Cost Center · confidence high

Use `parent_cost_center` for the nested tree and index left and right boundaries. Join trimmed title and company abbreviation by a spaced hyphen and prefix the trimmed string number with that separator when nonempty.

**Conditions**

- Join trimmed title and company abbreviation by a spaced hyphen and prefix the trimmed string number with that separator when nonempty.

**Refused when**

- A missing company or abbreviation prevents naming and identifies the company.

**Porting notes**

- The number is taken as a string and trimmed; the title is trimmed too.

**Evidence** [cost_center.py L31–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L31-L31) `<module>`; [cost_center.py L33–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L33-L36) `CostCenter.autoname`; [cost_center.py L154–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L154-L155) `on_doctype_update`; [utils.py L1720–1731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1720-L1731) `get_autoname_with_number`

**Tests cited** `TestCostCenter.test_autoname_requires_company_abbreviation`

---

<a id="e-acc-struct-133"></a>

### E-ACC-STRUCT-133 · Protect company and dispatch conversions

`validation` · trigger `validate` · applies to Cost Center · confidence high

On existing records compare company first and only when the integer group flag changes run the corresponding conversion check. New records skip change checks. Then check mandatory relationships and the parent.

**Conditions**

- On existing records compare company first and only when the integer group flag changes run the corresponding conversion check.
- New records skip change checks.

**Steps**

1. On existing records compare company first and only when the integer group flag changes run the corresponding conversion check.
2. New records skip change checks.
3. Then check mandatory relationships and the parent.

**Refused when**

- Changing a saved cost centre's company is refused.

**Evidence** [cost_center.py L38–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L38-L41) `CostCenter.validate`; [cost_center.py L43–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L43-L55) `CostCenter.validate_changes`

**Tests cited** `TestCostCenter.test_cost_center_save_restrictions`

---

<a id="e-acc-struct-134"></a>

### E-ACC-STRUCT-134 · Determine the root from its title

`validation` · trigger `validate` · applies to Cost Center · confidence high

A cost center whose name (`cost_center_name`) equals the company name is the root and must have no parent. Every other cost center must name a parent. A named parent must exist, be a group and belong to the same company.

**Conditions**

- A cost centre whose title equals its company must be parentless.
- All others require a parent.

**Steps**

1. A cost centre whose title equals its company must be parentless.
2. All others require a parent.
3. For any supplied parent read its group flag and company.

**Refused when**

- A nonroot without a parent prompts parent selection.
- A company-named root cannot have a parent.
- An absent or nongroup parent requires choosing a group.
- A parent in another company is refused as incompatible.

**Porting notes**

- The parent field is declared mandatory in the document definition, so the company setup inserts the root with the mandatory check skipped.

**Evidence** [cost_center.py L57–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L57-L61) `CostCenter.validate_mandatory`; [cost_center.py L63–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L63-L75) `CostCenter.validate_parent_cost_center`; [company.py L826–848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L826-L848) `Company.create_default_cost_center`

**Tests cited** `TestCostCenter.test_cost_center_creation_against_child_node`, `TestCostCenter.test_cost_center_save_restrictions`

---

<a id="e-acc-struct-135"></a>

### E-ACC-STRUCT-135 · Make a posting cost centre

`state` · trigger `api:erpnext.accounts.doctype.cost_center.cost_center.CostCenter.convert_group_to_ledger, offered by the form and tree view; the checks also run when is_group is cleared by an ordinary save` · applies to Cost Center · confidence high

Clear `is_group`, save and return 1 on success. When converting a group, check direct children other than status 2 first and then any ledger entry including cancelled ones.

**Conditions**

- When converting a group, check direct children other than status 2 first and then any ledger entry including cancelled ones.

**Refused when**

- An existing child prevents conversion to a ledger.
- An existing transaction prevents conversion to a ledger.

**Evidence** [cost_center.py L77–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L77-L81) `CostCenter.convert_group_to_ledger`; [cost_center.py L89–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L89-L93) `CostCenter.validate_group_to_ledger`; [cost_center.py L105–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L105-L106) `CostCenter.check_gle_exists`; [cost_center.py L108–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L108-L113) `CostCenter.check_if_child_exists`

**Tests cited** `TestCostCenter.test_cost_center_save_restrictions`

---

<a id="e-acc-struct-136"></a>

### E-ACC-STRUCT-136 · Make a cost centre group

`state` · trigger `api:erpnext.accounts.doctype.cost_center.cost_center.CostCenter.convert_ledger_to_group, offered by the form and tree view; the checks also run when is_group is set by an ordinary save` · applies to Cost Center · confidence high

Set `is_group`, save and return 1 on success. Conversion from a ledger requires absence of submitted allocations as main centre, submitted percentage rows as recipient and all general ledger entries, checked in that order.

**Conditions**

- Conversion from a ledger requires absence of submitted allocations as main centre, submitted percentage rows as recipient and all general ledger entries, checked in that order.

**Refused when**

- An allocation main centre cannot become a group.
- An allocation recipient cannot become a group.
- Any existing transaction prevents group conversion.

**Evidence** [cost_center.py L83–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L83-L87) `CostCenter.convert_ledger_to_group`; [cost_center.py L95–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L95-L103) `CostCenter.validate_ledger_to_group`; [cost_center.py L105–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L105-L106) `CostCenter.check_gle_exists`; [cost_center.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L115-L118) `CostCenter.if_allocation_exists_against_cost_center`; [cost_center.py L120–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L120-L123) `CostCenter.check_if_part_of_cost_center_allocation`

**Tests cited** `TestCostCenter.test_cost_center_save_restrictions`

---

<a id="e-acc-struct-137"></a>

### E-ACC-STRUCT-137 · Preserve structured names

`naming` · trigger `before_rename` · applies to Cost Center · confidence high

When a cost center is renamed, the company abbreviation is appended to the new name with a spaced hyphen unless the last such segment already equals it, ignoring case. The nested set rename checks then run, using the group flag. Unless the rename is a merge, the stored `cost_center_number` followed by a spaced hyphen is prefixed when the number is filled and the name does not already start with it.

**Conditions**

- Append the company abbreviation with a spaced hyphen unless the last such segment matches it case insensitively.
- Except on merge, prefix the existing number and a spaced hyphen if populated and that exact prefix is absent.

**Steps**

1. Append the company abbreviation with a spaced hyphen unless the last such segment matches it case insensitively.
2. Pass the result through nested tree rename checks using `is_group`.
3. Except on merge, prefix the existing number and a spaced hyphen if populated and that exact prefix is absent.

**Refused when**

- A merge into a descendant of the cost center is refused.
- A merge between a group and a non-group cost center is refused.

**Evidence** [cost_center.py L125–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L125-L136) `CostCenter.before_rename`; [cost_center.py L158–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L158-L161) `get_name_with_number`; [company.py L955–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L955-L962) `get_name_with_abbr`; [nestedset.py L359–377](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L359-L377) `NestedSet.before_rename`

**Tests cited** `TestCostCenter.test_rename_preserves_numeric_names_and_explicit_numbers`

---

<a id="e-acc-struct-138"></a>

### E-ACC-STRUCT-138 · Refresh the stored title

`naming` · trigger `after_rename` · applies to Cost Center · confidence high

After a rename the nested set handling first updates the old parent reference of the children and, for a merge, rebuilds the whole tree. When the rename is not a merge, the title is derived from the new name by removing the last spaced hyphen segment and then the stored number prefix if present. When it differs from `cost_center_name`, that field is updated in memory and in the database.

**Conditions**

- The rename is not a merge for the title update.

**Steps**

1. Run inherited rename handling first.
2. Unless merging, remove the final spaced hyphen segment and then the exact stored number prefix if present.
3. Only if different, update the in-memory and database title.
4. Numeric names without a matching number prefix survive.

**Edge cases**

- A title that itself contains a spaced hyphen keeps all but the last segment.
- After a merge the surviving title is left unchanged.

**Evidence** [cost_center.py L138–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L138-L151) `CostCenter.after_rename`; [nestedset.py L379–395](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L379-L395) `NestedSet.after_rename`

**Tests cited** `TestCostCenter.test_rename_preserves_numeric_names_and_explicit_numbers`

---

<a id="e-acc-struct-139"></a>

### E-ACC-STRUCT-139 · Control the cost centre form

`defaulting` · trigger `client` · applies to Cost Center · confidence high

The Cost Center form limits `parent_cost_center` to group cost centres of the same company and warns when the parent is changed while no company is set. `cost_center_name` is shown, and `is_group` and `company` are editable, only on a new record. A saved group shows a notice that entries cannot be posted to groups. Saved records get buttons to update the name or number, open the cost center tree and list budgets for this cost center. Convert to Non-Group (when `is_group` is 1) or Convert to Group (when 0) is added on every refresh, including on unsaved records, and the form refreshes only when the call returns 1.

**Conditions**

- The behaviour exists only in the browser form.

**Evidence** [cost_center.js L6–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.js#L6-L49) `<module>`; [cost_center.js L111–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.js#L111-L141) `<module>`

---

<a id="e-acc-struct-140"></a>

### E-ACC-STRUCT-140 · Request a rename or merge

`naming` · trigger `client` · applies to Cost Center · confidence high

Prefill required title and optional number with merge off. Skip unchanged title and number even if merge is checked. Send key, title, string number, company and merge choice. The server checks write access and uniqueness of the supplied number before trimming, limiting by company when provided. Write the trimmed values, clearing absent numbers, and force the chosen rename or merge only for a changed key. Route to the returned key or update form values on success.

**Conditions**

- The form dialog is submitted with a changed name or number.
- The caller has write permission on the cost center.

**Refused when**

- No write access prevents the update.
- A supplied number on another matching centre is refused and identifies its owner.

**Evidence** [cost_center.js L50–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.js#L50-L109) `<module>`; [utils.py L1682–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1682-L1700) `update_cost_center`; [utils.py L1703–1717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1703-L1717) `validate_field_number`

**Tests cited** `TestCostCenter.test_rename_preserves_numeric_names_and_explicit_numbers`

---

<a id="e-acc-struct-141"></a>

### E-ACC-STRUCT-141 · Control the cost centre tree

`permission` · trigger `client` · applies to Cost Center · confidence high

Default company from tree preferences and require a title on creation, with optional number and group flag. Offer company creation only with create rights. Nonroot writers can convert leaves or loaded groups with no rendered children and reload the parent branch on success. Forward company to the account tree, budgets, monthly distributions and variance report. Tree nodes show `cost_center_number` as a badge. The tree offers no rename or merge action.

**Conditions**

- The behaviour exists only in the browser tree view.

**Evidence** [cost_center_tree.js L1–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center_tree.js#L1-L147) `<module>`

---

<a id="e-acc-struct-142"></a>

### E-ACC-STRUCT-142 · Require positive shares

`validation` · trigger `validate` · applies to Cost Center Allocation, Cost Center Allocation Percentage · confidence high

Require a strictly positive floating percentage on every row before checking the total, dates, duplicates, later allocations, centre usability and main and child relationships in order. The date bypass initializes to false and applies only to existing ledger history.

**Conditions**

- Require a strictly positive floating percentage on every row before checking the total, dates, duplicates, later allocations, centre usability and main and child relationships in order.
- The date bypass initializes to false and applies only to existing ledger history.
- Every percentage must be greater than zero.

**Refused when**

- Any zero or negative share raises `WrongPercentageAllocation` naming the row and centre and requiring a positive share.

**Porting notes**

- The controller itself never sets `_skip_from_date_validation`; a data migration patch for old allocations does.
- The controller defines no check of its own for cancellation.

**Evidence** [cost_center_allocation.py L56–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L56-L58) `CostCenterAllocation.__init__`; [cost_center_allocation.py L60–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L60-L69) `CostCenterAllocation.validate`; [cost_center_allocation.py L71–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L71-L79) `CostCenterAllocation.validate_allocation_percentages`; [migrate_cost_center_allocations.py L21–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v14_0/migrate_cost_center_allocations.py#L21-L21) `<module>`

**Tests cited** `TestCostCenterAllocation.test_negative_percentage_is_not_allowed`

---

<a id="e-acc-struct-143"></a>

### E-ACC-STRUCT-143 · Require an exact allocation

`calculation` · trigger `validate` · applies to Cost Center Allocation, Cost Center Allocation Percentage · confidence high

Convert each percentage to a float and then convert its string representation to a decimal. Sum without tolerance and require exactly 100 percent. An empty table fails.

**Conditions**

- Sum without tolerance and require exactly 100 percent.

**Steps**

1. Convert each percentage to a float and then convert its string representation to a decimal.
2. Sum without tolerance and require exactly 100 percent.
3. An empty table fails.

**Refused when**

- Any other total requires correction to 100 percent.

**Edge cases**

- An empty table fails.

**Formula**

Sum of decimal representations of float shares must equal 100.

**Evidence** [cost_center_allocation.py L81–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L81-L87) `CostCenterAllocation.validate_total_allocation_percentage`

**Tests cited** `TestCostCenterAllocation.test_total_percentage`, `TestCostCenterAllocation.test_total_percentage_with_decimals`

---

<a id="e-acc-struct-144"></a>

### E-ACC-STRUCT-144 · Protect existing posting history

`validation` · trigger `validate` · applies to Cost Center Allocation · confidence high

Unless `_skip_from_date_validation` is set, find the latest posting date among uncancelled ledger entries for the main centre. When present require `valid_from` strictly later. No history imposes no lower bound.

**Conditions**

- Unless `_skip_from_date_validation` is set, find the latest posting date among uncancelled ledger entries for the main centre.
- When present require `valid_from` strictly later.

**Steps**

1. Unless `_skip_from_date_validation` is set, find the latest posting date among uncancelled ledger entries for the main centre.
2. When present require `valid_from` strictly later.
3. No history imposes no lower bound.

**Refused when**

- A date on or before the last posting raises `InvalidDateError` with the centre and date.

**Evidence** [cost_center_allocation.py L60–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L60-L65) `CostCenterAllocation.validate`; [cost_center_allocation.py L89–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L89-L107) `CostCenterAllocation.validate_from_date_based_on_existing_gle`

**Tests cited** `TestCostCenterAllocation.test_valid_from_based_on_existing_gle`

---

<a id="e-acc-struct-145"></a>

### E-ACC-STRUCT-145 · Reject duplicate starts

`validation` · trigger `validate` · applies to Cost Center Allocation · confidence high

Search other submitted allocations with the same main centre and exact `valid_from`. Draft and cancelled allocations do not reserve dates.

**Conditions**

- A different submitted allocation has the same main centre and start date.

**Refused when**

- An existing match blocks saving and links the conflicting record with its centre and date.

**Evidence** [cost_center_allocation.py L109–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L109-L127) `CostCenterAllocation.validate_duplicate_allocation`

**Tests cited** `TestCostCenterAllocation.test_two_allocations_with_same_valid_from`

---

<a id="e-acc-struct-146"></a>

### E-ACC-STRUCT-146 · Warn about a later allocation

`calculation` · trigger `validate` · applies to Cost Center Allocation · confidence high

Find the earliest other submitted allocation on the main centre starting on or after the proposed date. If found, display an orange alert identifying that allocation, its start and the last effective day for this allocation. Do not store an end date or block saving here.

**Conditions**

- Find the earliest other submitted allocation on the main centre starting on or after the proposed date.
- If found, display an orange alert identifying that allocation, its start and the last effective day for this allocation.
- Do not store an end date or block saving here.

**Steps**

1. Find the earliest other submitted allocation on the main centre starting on or after the proposed date.
2. If found, display an orange alert identifying that allocation, its start and the last effective day for this allocation.
3. Do not store an end date or block saving here.

**Formula**

Last effective day equals the following `valid_from` minus one day.

**Evidence** [cost_center_allocation.py L129–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L129-L158) `CostCenterAllocation.validate_backdated_allocation`

**Tests cited** `TestCostCenterAllocation.test_multiple_cost_center_allocation_on_same_main_cost_center`

---

<a id="e-acc-struct-147"></a>

### E-ACC-STRUCT-147 · Require usable allocation centres

`validation` · trigger `validate` · applies to Cost Center Allocation, Cost Center Allocation Percentage · confidence high

Load the main and recipient centres by name. For each returned centre reject company mismatch first, group status second and disabled status third. Use `InvalidMainCostCenter` for the main centre and `InvalidChildCostCenter` for a recipient. Missing names are not detected by this query.

**Conditions**

- For each returned centre reject company mismatch first, group status second and disabled status third.

**Steps**

1. Load the main and recipient centres by name.
2. For each returned centre reject company mismatch first, group status second and disabled status third.
3. Use `InvalidMainCostCenter` for the main centre and `InvalidChildCostCenter` for a recipient.
4. Missing names are not detected by this query.

**Refused when**

- A different company is refused with the required company.
- A group is refused as unusable for allocation.
- A disabled centre is refused and identified.

**Evidence** [cost_center_allocation.py L160–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L160-L173) `CostCenterAllocation.validate_cost_centers`; [cost_center_allocation.py L175–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L175-L185) `CostCenterAllocation.get_cost_center_error`

**Tests cited** `TestCostCenterAllocation.test_child_cost_center_must_be_usable_for_company`

---

<a id="e-acc-struct-148"></a>

### E-ACC-STRUCT-148 · Prevent a recipient from allocating

`validation` · trigger `validate` · applies to Cost Center Allocation, Cost Center Allocation Percentage · confidence high

A main centre cannot appear among its own recipients or in any submitted allocation percentage row. This check has no date restriction.

**Conditions**

- Check both the proposed recipients and all submitted percentage rows.

**Refused when**

- A self-allocation is rejected as a main centre listed as its own child.
- A submitted recipient is refused as a main centre and its parent allocation is named.

**Evidence** [cost_center_allocation.py L187–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L187-L208) `CostCenterAllocation.validate_main_cost_center`

**Tests cited** `TestCostCenterAllocation.test_main_cost_center_cant_be_child`, `TestCostCenterAllocation.test_invalid_main_cost_center`

---

<a id="e-acc-struct-149"></a>

### E-ACC-STRUCT-149 · Prevent allocation chains

`validation` · trigger `validate` · applies to Cost Center Allocation, Cost Center Allocation Percentage · confidence high

Read every submitted allocation's main centre without filtering company or date. Compare every proposed recipient against that list.

**Conditions**

- Read every submitted allocation's main centre without filtering company or date.

**Refused when**

- A recipient already serving as a main centre is refused and identified.

**Evidence** [cost_center_allocation.py L210–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L210-L224) `CostCenterAllocation.validate_child_cost_centers`

**Tests cited** `TestCostCenterAllocation.test_if_child_cost_center_has_any_allocation_record`

---

<a id="e-acc-struct-150"></a>

### E-ACC-STRUCT-150 · Invalidate related caches

`automation` · trigger `clear_cache` · applies to Cost Center Allocation · confidence high

Clear the Cost Center type cache before requesting ordinary document cache invalidation and return the inherited result.

**Conditions**

- Clear the Cost Center type cache before requesting ordinary document cache invalidation and return the inherited result.

**Evidence** [cost_center_allocation.py L226–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L226-L228) `CostCenterAllocation.clear_cache`

---

<a id="e-acc-struct-151"></a>

### E-ACC-STRUCT-151 · Constrain centre pickers

`defaulting` · trigger `client` · applies to Cost Center Allocation · confidence high

On setup restrict both main and recipient choices to nongroups of the form company. The client queries include no disabled filter.

**Conditions**

- The behaviour exists only in the browser form.

**Evidence** [cost_center_allocation.js L4–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.js#L4-L24) `<module>`

---

<a id="e-acc-struct-152"></a>

### E-ACC-STRUCT-152 · Select effective distributions

`posting` · trigger `called-by:process_gl_map` · applies to Cost Center Allocation, Cost Center Allocation Percentage · confidence high

Skip distribution for an empty batch or Period Closing Voucher. For each centre use the first row's company and posting date. Choose a submitted allocation effective by that date, latest start then latest creation, and read shares in row order. Keep unmatched rows unchanged. For matches check main centre budget on separately rounded debit less rounded credit unless reposting. Assign the entire company rounding account row to the first recipient and split other rows before optional merging and negative side normalization.

**Conditions**

- The batch is nonempty and its voucher type is not Period Closing Voucher.
- A submitted allocation for the row cost center is effective on the posting date.

**Steps**

1. Skip distribution for an empty batch or Period Closing Voucher.
2. For each centre use the first row's company and posting date.
3. Choose a submitted allocation effective by that date, latest start then latest creation, and read shares in row order.
4. Keep unmatched rows unchanged.
5. For matches check main centre budget on separately rounded debit less rounded credit unless reposting.
6. Assign the entire company rounding account row to the first recipient and split other rows before optional merging and negative side normalization.

**Settings**

- Company `round_off_account` uses the first recipient.

**Porting notes**

- The effective allocation lookup is request cached.

**Formula**

Budget expense equals rounded debit minus rounded credit.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Original debit account | Original credit account | Preserve totals and change cost centre assignments | This distribution stage makes no reversal itself. |

**Evidence** [cost_center_allocation.py L49–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L49-L53) `<module>`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L210–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L210-L245) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L283–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L283-L308) `get_cost_center_allocation_data`

**Tests cited** `TestCostCenterAllocation.test_gle_based_on_cost_center_allocation`, `TestCostCenterAllocation.test_multiple_cost_center_allocation_on_same_main_cost_center`, `TestCostCenterAllocation.test_latest_allocation_is_used_when_valid_from_is_same`

---

<a id="e-acc-struct-153"></a>

### E-ACC-STRUCT-153 · Round cumulative shares

`calculation` · trigger `called-by:split_gl_entry_by_cost_center_allocation` · applies to Cost Center Allocation, Cost Center Allocation Percentage · confidence high

Use supplied truthy precision or the ledger debit precision for company currency, including for account amounts. For transaction amounts use the transaction debit field precision for `transaction_currency` if set, otherwise the same default. Deep copy the row per recipient and replace its centre. For debit and credit independently in each currency, round the source times cumulative percentage divided by 100, then round its difference from the previous rounded cumulative amount, initially zero. Retain that cumulative amount for the next row.

**Conditions**

- The row is not on the company rounding account and its cost center has an effective allocation.

**Steps**

1. Use supplied truthy precision or the ledger debit precision for company currency, including for account amounts.
2. For transaction amounts use the transaction debit field precision for `transaction_currency` if set, otherwise the same default.
3. Deep copy the row per recipient and replace its centre.
4. For debit and credit independently in each currency, round the source times cumulative percentage divided by 100, then round its difference from the previous rounded cumulative amount, initially zero.
5. Retain that cumulative amount for the next row.

**Formula**

Share equals round of the difference between consecutive rounded cumulative allocations at the field precision.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Original account for debit shares | Original account for credit shares | Each side is split independently in all three currencies | The split itself has no cancellation branch. |

**Evidence** [cost_center_allocation.py L49–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L49-L53) `<module>`; [general_ledger.py L210–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L210-L219) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L248-L254) `get_transaction_currency_precision`; [general_ledger.py L257–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L257-L280) `split_gl_entry_by_cost_center_allocation`

**Tests cited** `TestCostCenterAllocation.test_debit_credit_on_cost_center_allocation_for_commercial_rounding`, `TestCostCenterAllocation.test_transaction_currency_allocation_preserves_precision_and_totals`, `TestCostCenterAllocation.test_split_rows_add_up_to_the_original_amount`

---

<a id="e-acc-struct-154"></a>

### E-ACC-STRUCT-154 · Reproduce currency rounding

`calculation` · trigger `called-by:flt` · applies to Cost Center Allocation, Cost Center Allocation Percentage · confidence high

Convert missing or unconvertible amounts to zero and strip commas from text. Use explicit rounding method, then system method, then legacy banker's rounding. Legacy multiplies by ten raised to the integer precision, rounds to eight decimal places and rounds to integer, sending exact halves to even at zero precision and toward positive infinity otherwise, then unscales. Modern banker's rounding multiplies absolute magnitude by the same power of ten, rounds to 12 places and treats distance from half strictly below epsilon as a tie to even if epsilon is below half, otherwise rounding normally before restoring scale and sign. Commercial rounding adds one signed unit of last place before rounding, except for finite values with that unit at least a quarter rounding step where exact binary value is decimal quantized half away from zero. Zero remains zero.

**Conditions**

- A precision is supplied to the number conversion.

**Steps**

1. Convert missing or unconvertible amounts to zero and strip commas from text.
2. Use explicit rounding method, then system method, then legacy banker's rounding.
3. Legacy multiplies by ten raised to the integer precision, rounds to eight decimal places and rounds to integer, sending exact halves to even at zero precision and toward positive infinity otherwise, then unscales.
4. Modern banker's rounding multiplies absolute magnitude by the same power of ten, rounds to 12 places and treats distance from half strictly below epsilon as a tie to even if epsilon is below half, otherwise rounding normally before restoring scale and sign.
5. Commercial rounding adds one signed unit of last place before rounding, except for finite values with that unit at least a quarter rounding step where exact binary value is decimal quantized half away from zero.
6. Zero remains zero.

**Settings**

- System Settings `rounding_method` selects the algorithm.

**Refused when**

- An unknown rounding method is refused and identified.

**Edge cases**

- Zero remains zero.

**Formula**

Modern epsilon equals two raised to the base two logarithm of scaled magnitude minus 52.0 in the exponent.

**Evidence** [cost_center_allocation.py L49–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L49-L53) `<module>`; [general_ledger.py L274–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L274-L277) `split_gl_entry_by_cost_center_allocation`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

**Tests cited** `TestCostCenterAllocation.test_debit_credit_on_cost_center_allocation_for_commercial_rounding`, `TestCostCenterAllocation.test_transaction_currency_allocation_preserves_precision_and_totals`

---

<a id="e-acc-struct-155"></a>

### E-ACC-STRUCT-155 · Check fiscal duration

`validation` · trigger `validate` · applies to Fiscal Year · confidence high

Check date ordering when both dates exist before overlap validation. A short year skips only the fixed duration test. Otherwise require the end exactly one calendar year after the start less one day.

**Conditions**

- Check date ordering when both dates exist before overlap validation.
- A short year skips only the fixed duration test.
- Otherwise require the end exactly one calendar year after the start less one day.

**Steps**

1. Check date ordering when both dates exist before overlap validation.
2. A short year skips only the fixed duration test.
3. Otherwise require the end exactly one calendar year after the start less one day.

**Refused when**

- An end before the start fails date ordering.
- An incorrect regular end raises `InvalidDates` requiring a full fiscal year.

**Edge cases**

- Otherwise require the end exactly one calendar year after the start less one day.

**Formula**

Regular year end equals start plus one year minus one day.

**Evidence** [fiscal_year.py L32–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L32-L34) `FiscalYear.validate`; [fiscal_year.py L48–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L48-L61) `FiscalYear.validate_dates`; [document.py L2272–2297](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2297) `Document.validate_from_to_dates`

**Tests cited** `TestFiscalYear.test_extra_year`

---

<a id="e-acc-struct-156"></a>

### E-ACC-STRUCT-156 · Check company overlap

`validation` · trigger `validate` · applies to Fiscal Year · confidence high

Find all years other than the current name or fallback year label with inclusive intersecting dates, including disabled years. Refuse only when both company lists are empty or share a company. A scoped year may overlap an unscoped one.

**Conditions**

- Refuse only when both company lists are empty or share a company.

**Steps**

1. Find all years other than the current name or fallback year label with inclusive intersecting dates, including disabled years.
2. Refuse only when both company lists are empty or share a company.
3. A scoped year may overlap an unscoped one.

**Refused when**

- A conflict raises a naming error linking the overlapping year and suggesting company scoping.

**Evidence** [fiscal_year.py L63–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L63-L101) `FiscalYear.validate_overlap`

**Tests cited** `TestFiscalYear.test_company_fiscal_year_overlap`

---

<a id="e-acc-struct-157"></a>

### E-ACC-STRUCT-157 · Invalidate fiscal and boot caches

`automation` · trigger `on_update,on_trash` · applies to Fiscal Year · confidence high

On update or deletion evict `fiscal_years` and bootinfo immediately and register another eviction after commit. This covers stale data repopulated before commit.

**Conditions**

- On update or deletion evict `fiscal_years` and bootinfo immediately and register another eviction after commit.
- This covers stale data repopulated before commit.

**Evidence** [fiscal_year.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L36-L37) `FiscalYear.on_update`; [fiscal_year.py L39–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L39-L40) `FiscalYear.on_trash`; [fiscal_year.py L42–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L42-L46) `FiscalYear.clear_fiscal_year_cache`

**Tests cited** `TestFiscalYear.test_replacing_fiscal_year_invalidates_cached_bootinfo`, `TestFiscalYear.test_fiscal_year_insert_and_update_invalidate_cached_bootinfo`

---

<a id="e-acc-struct-158"></a>

### E-ACC-STRUCT-158 · Select successor fiscal years

`automation` · trigger `scheduler:daily_maintenance` · applies to Fiscal Year · confidence high

The daily maintenance job looks at every fiscal year that is not a short year and ends on or before today plus three days, including old and disabled ones. For each it computes a successor that starts the day after that end and ends one year after the new start less one day. The successor is named by the start year alone when start and end fall in one calendar year, otherwise by both years joined with a hyphen, and it is skipped when a fiscal year of that name already exists, whatever its companies.

**Conditions**

- Start its successor the following day and end it one year after that start less one day.
- Name it by start year alone when both calendar years match, otherwise join both years with a hyphen.
- Skip names already present regardless of company.

**Steps**

1. Scan every nonshort year ending no later than today plus three days, including disabled years.
2. Start its successor the following day and end it one year after that start less one day.
3. Name it by start year alone when both calendar years match, otherwise join both years with a hyphen.
4. Skip names already present regardless of company.

**Edge cases**

- The list of candidates is read once, so each run adds at most one successor to a chain and a long gap is filled one year per run.
- When two company-specific years produce the same successor name, only the first one processed is created, with its own companies.

**Formula**

Successor start equals prior end plus one day. Successor end equals successor start plus one year less one day.

**Evidence** [fiscal_year.py L104–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L104-L128) `auto_create_fiscal_year`; [hooks.py L569–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L573) `<module>`

---

<a id="e-acc-struct-159"></a>

### E-ACC-STRUCT-159 · Insert successor under a savepoint

`state` · trigger `scheduler:daily_maintenance` · applies to Fiscal Year · confidence high

For each candidate the job sets a savepoint, loads the predecessor and builds a new Fiscal Year with its disabled state, its company rows, the calculated dates and name, and `auto_created` set, then inserts it ignoring permissions. A successful name is remembered. Any naming error, which includes a duplicate entry and the overlap refusal of the validation, is caught: the savepoint is rolled back and the job continues without reporting it.

**Conditions**

- On a framework naming error roll back only this iteration and continue.

**Steps**

1. For each candidate copy the predecessor's integer disabled state and company rows onto a new year with the calculated dates and title.
2. Set `auto_created` and insert ignoring permissions.
3. Remember successful names.
4. On a framework naming error roll back only this iteration and continue.

**Refused when**

- A naming refusal raised while inserting a successor, such as a duplicate name or an overlap for the same company, is caught by the job and the successor is skipped.

**Edge cases**

- A successor that would overlap another year for the same company is silently not created.

**Porting notes**

- Concurrent insert failures outside the caught exception type are not handled here.

**Evidence** [fiscal_year.py L130–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L130-L151) `auto_create_fiscal_year`; [fiscal_year.py L95–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L95-L101) `FiscalYear.validate_overlap`; [exceptions.py L108–109](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/exceptions.py#L108-L109) `DuplicateEntryError`

---

<a id="e-acc-struct-160"></a>

### E-ACC-STRUCT-160 · Return cached year dates

`integration` · trigger `no caller found in the applications searched` · applies to Fiscal Year · confidence high

The helper `get_from_and_to_date` returns the cached start and end date of a given fiscal year under the keys `from_date` and `to_date`. It is not exposed for remote calls and no caller of it was found.

**Evidence** [fiscal_year.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L154-L157) `get_from_and_to_date`

---

<a id="e-acc-struct-161"></a>

### E-ACC-STRUCT-161 · Suggest regular year dates

`defaulting` · trigger `client` · applies to Fiscal Year · confidence high

Initialize a new local record's start to the current year start. On start date change set the end to 12 months later minus one day unless `is_short_year` is set. Short years retain their end.

**Conditions**

- `is_short_year` is not set when the end date is suggested.

**Formula**

Suggested end equals start plus 12 months less one day.

**Evidence** [fiscal_year.js L4–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.js#L4-L19) `<module>`

---

<a id="e-acc-struct-162"></a>

### E-ACC-STRUCT-162 · Run enabled ledger health scans

`automation` · trigger `scheduler:daily_maintenance` · applies to Ledger Health, Ledger Health Monitor Company · confidence high

Unless `enable_health_monitor` is active, return. Use the selected companies and today back through the absolute configured day count. For each enabled check execute its report once per company, passing `from_date` and `to_date` for Voucher-wise Balance and `period_start_date` and `period_end_date` for General and Payment Ledger Comparison. Union distinct voucher type and number pairs separately per check and reconcile findings with one run timestamp. When the settings list no companies, no report is run.

**Conditions**

- `enable_health_monitor` is on.

**Steps**

1. Unless `enable_health_monitor` is active, return.
2. Use the selected companies and today back through the absolute configured day count.
3. For each enabled check execute its report once per company, passing `from_date` and `to_date` for Voucher-wise Balance and `period_start_date` and `period_end_date` for General and Payment Ledger Comparison.
4. Union distinct voucher type and number pairs separately per check and reconcile findings with one run timestamp.

**Settings**

- Ledger Health Monitor `enable_health_monitor` gates the scan and `monitor_for_last_x_days` sets its window.
- Ledger Health Monitor `debit_credit_mismatch` and `general_and_payment_ledger_mismatch` select the respective reports.

**Formula**

Start equals today minus the absolute value of `monitor_for_last_x_days`.

**Evidence** [ledger_health_monitor.py L21–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health_monitor/ledger_health_monitor.py#L21-L25) `<module>`; [hooks.py L569–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L591) `<module>`; [utils.py L2821–2844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2821-L2844) `run_ledger_health_checks`; [utils.py L2847–2854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2847-L2854) `get_vouchers_reported_by`

**Tests cited** `TestLedgerHealth.test_debit_credit_mismatch`, `TestLedgerHealth.test_gl_and_pl_mismatch`, `TestLedgerHealth.test_gl_and_pl_mismatch_in_account_currency`

---

<a id="e-acc-struct-163"></a>

### E-ACC-STRUCT-163 · Separate current and stale findings

`calculation` · trigger `called-by:update_ledger_health` · applies to Ledger Health · confidence high

All findings flagged for the check are read in name order. The first finding of each voucher that is reported again is kept; every other finding is an extra one, whether it duplicates a kept voucher or belongs to a voucher not reported now. An extra finding is deleted only when its voucher was reported now or was inside the scan: it has a General Ledger entry in one of the monitored companies with a posting date from the start to the end of the window. Findings for vouchers outside the scan stay.

**Conditions**

- Without extra vouchers or monitored companies the ledger lookup returns nothing.

**Steps**

1. Read rows marked for this check ordered by name.
2. Keep the first per reported voucher type and number and collect all others.
3. Remove extras only for reported pairs or pairs found among distinct general ledger vouchers of scanned companies within inclusive dates, matching candidate numbers then intersecting full pairs.
4. Without candidates or companies the ledger lookup yields no pairs.
5. There is no cancellation predicate.

**Edge cases**

- The ledger lookup does not test whether entries are cancelled, so a cancelled voucher inside the window has its old finding removed.

**Formula**

Stale rows are extras whose voucher belongs to the union of reported and rescanned pairs.

**Evidence** [ledger_health.py L46–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L46-L59) `get_kept_and_stale_ledger_health`; [ledger_health.py L62–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L62-L77) `get_vouchers_in_scan`

**Tests cited** `TestLedgerHealth.test_mismatch_outside_monitored_days_is_kept`, `TestLedgerHealth.test_mismatch_kept_when_no_company_is_monitored`, `TestLedgerHealth.test_duplicate_records_collapse_to_oldest`

---

<a id="e-acc-struct-164"></a>

### E-ACC-STRUCT-164 · Reconcile findings by check

`state` · trigger `called-by:run_ledger_health_checks, a daily maintenance job` · applies to Ledger Health · confidence high

For one check the stale findings are deleted and the retained findings get the current run time in `checked_on`. Each reported voucher that has no retained finding gets a new Ledger Health record with its voucher type and number, the flag of this check set to 1 and the run time, saved normally. The job runs this only when the health monitor is enabled, separately for the debit and credit mismatch check and the general versus payment ledger check, each only when its option is on.

**Conditions**

- Delete stale records if any and bulk update `checked_on` on retained records.
- For each reported pair without a retained record save a new finding with type, number, the current flag set to 1 and the run timestamp.

**Steps**

1. Delete stale records if any and bulk update `checked_on` on retained records.
2. For each reported pair without a retained record save a new finding with type, number, the current flag set to 1 and the run timestamp.
3. Handle each check separately.

**Settings**

- Ledger Health Monitor `enable_health_monitor`, `debit_credit_mismatch`, `general_and_payment_ledger_mismatch`, `monitor_for_last_x_days` and `companies` control the job (see [E-ACC-STRUCT-162](/kb/rules/e-acc-struct-2/#e-acc-struct-162)).

**Evidence** [ledger_health.py L28–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_health/ledger_health.py#L28-L43) `update_ledger_health`; [utils.py L2821–2844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2821-L2844) `run_ledger_health_checks`; [hooks.py L591–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L591-L591) `<module>`

**Tests cited** `TestLedgerHealth.test_mismatch_recorded_once_and_cleared_after_fix`, `TestLedgerHealth.test_duplicate_records_collapse_to_oldest`

---

<a id="e-acc-struct-165"></a>

### E-ACC-STRUCT-165 · Launch a merge once

`permission` · trigger `api:erpnext.accounts.doctype.ledger_merge.ledger_merge.form_start_merge` · applies to Ledger Merge · confidence high

On POST load the merge and require write access. Outside tests require an active scheduler. If the document-specific `ledger_merge` job is already enqueued return false. Otherwise use the default queue, timeout 6000 seconds, `ledger_merge` event and document name and return true. Run immediately in developer mode or tests.

**Conditions**

- On POST load the merge and require write access.
- Outside tests require an active scheduler.
- If the document-specific `ledger_merge` job is already enqueued return false.

**Steps**

1. On POST load the merge and require write access.
2. Outside tests require an active scheduler.
3. If the document-specific `ledger_merge` job is already enqueued return false.
4. Otherwise use the default queue, timeout 6000 seconds, `ledger_merge` event and document name and return true.
5. Run immediately in developer mode or tests.

**Refused when**

- Missing write rights block launching the merge.
- An inactive scheduler outside tests prevents merging.

**Edge cases**

- Otherwise use the default queue, timeout 6000 seconds, `ledger_merge` event and document name and return true.

**Evidence** [ledger_merge.py L59–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.py#L59-L63) `form_start_merge`; [ledger_merge.py L35–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.py#L35-L56) `LedgerMerge.start_merge`

---

<a id="e-acc-struct-166"></a>

### E-ACC-STRUCT-166 · Process outstanding source rows

`automation` · trigger `called-by:LedgerMerge.start_merge` · applies to Ledger Merge, Ledger Merge Accounts · confidence high

The background job takes the rows of the merge in table order. Each row not yet marked merged has its account merged into the header `account` by `merge_account` ([E-ACC-STRUCT-034](/kb/rules/e-acc-struct-1/#e-acc-struct-034)). On success the row is marked `merged`, the work is committed outside tests, the success count of this run rises and progress with that count and the total number of rows is published. On any error the uncommitted work is rolled back outside tests, the error is logged, and the next row is processed.

**Steps**

1. For each row not already merged call `merge_account` with the row account and header destination.
2. Mark the row merged, commit outside tests, increment this run's successes and publish current and total counts.
3. On exception roll back outside tests, log the failure and continue.

**Evidence** [ledger_merge.py L66–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.py#L66-L89) `start_merge`

**Tests cited** `TestLedgerMerge.test_merge_success`, `TestLedgerMerge.test_partial_merge_success`

---

<a id="e-acc-struct-167"></a>

### E-ACC-STRUCT-167 · Derive batch merge result

`state` · trigger `called-by:start_merge` · applies to Ledger Merge, Ledger Merge Accounts · confidence high

After every attempted row, successful or not, the status is rewritten: Success when the successes of this run equal the number of all rows, Partial Success when there is at least one success, otherwise Error. A refresh is published after the loop. Rows merged in an earlier run are skipped and not counted, so a retry that completes the remaining rows ends as Partial Success, and Error when nothing further succeeds.

**Steps**

1. After each attempted row write Success when this run's successes equal all rows, Partial Success for a smaller positive count or Error for zero.
2. Publish a refresh after traversal even if all rows were skipped.
3. Previously merged rows count toward the total but do not increment this run's counter.

**Edge cases**

- When every row is already merged the status is not rewritten at all.

**Evidence** [ledger_merge.py L66–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.py#L66-L71) `start_merge`; [ledger_merge.py L90–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.py#L90-L98) `start_merge`

**Tests cited** `TestLedgerMerge.test_merge_success`, `TestLedgerMerge.test_partial_merge_success`

---

<a id="e-acc-struct-168"></a>

### E-ACC-STRUCT-168 · Constrain merge selections

`validation` · trigger `client` · applies to Ledger Merge, Ledger Merge Accounts · confidence high

Changing company or root clears the destination and sources. Filter the destination by those two fields. Filter sources additionally by group flag, exclude destination and all current sources and require matching type or blank for ledgers. Copy a selected source key into its name field.

**Conditions**

- The behaviour exists only in the browser form.

**Refused when**

- Destination search requires company.
- Destination search requires root type.
- Source search requires company.
- Source search requires root type.
- Source search requires a destination.

**Evidence** [ledger_merge.js L22–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.js#L22-L52) `<module>`; [ledger_merge.js L104–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.js#L104-L130) `<module>`

**Tests cited** `TestLedgerMerge.test_account_type_is_fetched_from_account`

---

<a id="e-acc-struct-169"></a>

### E-ACC-STRUCT-169 · Present merge progress and retries

`state` · trigger `client` · applies to Ledger Merge, Ledger Merge Accounts · confidence high

For matching live events reload the cleared document or show progress with an in-progress indicator. Show merged row count out of all rows outside Pending. Dirty forms enable save. Clean new forms offer save, saved Pending forms offer start and other saved nonsuccess forms offer retry. Recompute on refresh, row changes and 500 milliseconds after save. A true start result disables saving.

**Conditions**

- The behaviour exists only in the browser form.

**Formula**

Progress equals the floor of current successes times 100 divided by total rows.

**Evidence** [ledger_merge.js L4–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.js#L4-L20) `<module>`; [ledger_merge.js L54–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.js#L54-L102) `<module>`; [ledger_merge.js L115–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.js#L115-L129) `<module>`

---

<a id="e-acc-struct-170"></a>

### E-ACC-STRUCT-170 · Carry the immediately preceding snapshot

`integration` · trigger `called-by:make_closing_entries, which runs from PeriodClosingVoucher.post_closing_entries and summarize_and_post_ledger_entries of Process Period Closing Voucher` · applies to Account Closing Balance · confidence high

Before closing balances are stored, the balances of the previous period close are appended to the balances of the current voucher. The previous close is the submitted Period Closing Voucher of the same company with the latest `period_end_date` strictly before the current closing date; processing status and fiscal year are not tested. All Account Closing Balance rows of that voucher are read with company, account, account currency, company and account currency debit and credit, cost center, project, finance book, the closing entry flag and the enabled dimensions. Without a previous voucher, or when it has no rows, only the current entries are used. When the combined set produces no groups, nothing is stored.

**Conditions**

- Resolve accounting dimensions and append prior balances after current inputs.
- Choose the latest submitted company closing ending strictly before this date without filtering processing status or fiscal year.
- Without a previous voucher append nothing.
- Stop if aggregation yields no keys.

**Steps**

1. Load the enabled dimension field names.
2. Find the previous voucher and read its rows.
3. Append them after the current entries.
4. Aggregate and stop when empty.

**Edge cases**

- If the rows of the previous voucher are still being produced or were never produced, earlier balances are not carried forward and no error is raised.
- Balances are carried only from the single preceding voucher, which itself already contains older balances.

**Evidence** [account_closing_balance.py L47–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L47-L55) `make_closing_entries`; [account_closing_balance.py L148–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L148-L182) `get_previous_closing_entries`; [period_closing_voucher.py L395–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L395-L397) `PeriodClosingVoucher.post_closing_entries`; [process_period_closing_voucher.py L504–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L504-L511) `summarize_and_post_ledger_entries`

**Tests cited** `TestPeriodClosingVoucher.test_closing_balance_with_dimensions_and_test_reposting_entry`

---

<a id="e-acc-struct-171"></a>

### E-ACC-STRUCT-171 · Aggregate gross snapshot amounts

`calculation` · trigger `called-by:make_closing_entries` · applies to Account Closing Balance · confidence high

Current and carried-forward entries are grouped by account, account currency, cost center, project, finance book, the closing entry flag and every enabled dimension value, with missing text values treated as empty strings and the flag as an integer. Each group starts at zero and adds company currency debit and credit and account currency debit and credit separately, with no netting, rounding or removal of zero totals. The company is kept on the group but is not part of the key, and empty values are stored as empty strings.

**Conditions**

- Starting at zero, independently add debit and credit in company and account currency without netting or zero suppression.

**Steps**

1. Key by string account, currency, cost centre, project and finance book, integer closing flag and each dimension string in supplied order.
2. Keep company with the dimensions but outside the key and retain the last row's dimension values.
3. Starting at zero, independently add debit and credit in company and account currency without netting or zero suppression.

**Edge cases**

- Only enabled dimensions take part: values of a disabled dimension are not selected from the previous rows, and balances that differed only in that dimension are merged.
- An entry lacking one of the four amounts is not defaulted and the addition fails.

**Formula**

Each of the four totals equals its column sum over current and previous rows sharing the key.

**Evidence** [account_closing_balance.py L99–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L99-L119) `aggregate_with_last_account_closing_balance`; [account_closing_balance.py L122–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L122-L145) `generate_key`; [account_closing_balance.py L48–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L48-L50) `make_closing_entries`

**Tests cited** `TestPeriodClosingVoucher.test_dimension_grouped_opening_balance_matches_gl_scan`

---

<a id="e-acc-struct-172"></a>

### E-ACC-STRUCT-172 · Persist a snapshot batch

`state` · trigger `called-by:make_closing_entries` · applies to Account Closing Balance · confidence high

For a non-empty set of groups, one reporting currency rate and one timestamp are obtained. Each group becomes a new Account Closing Balance document with the amounts and dimension values, the voucher in `period_closing_voucher`, the closing date, submitted status, the session user as owner and modifier and the same creation and modification time. When a rate exists the reporting amounts are added, then the validate event runs and a name is assigned. The column values are written with one bulk insert in chunks of 10000, using the column order of the first row. No insert, submit or mandatory field checks of an ordinary save run.

**Conditions**

- Apply a truthy exchange rate before running validation and naming.

**Steps**

1. Get the rate and timestamp.
2. Build each row and run its validate event.
3. Bulk insert all rows.

**Porting notes**

- Only the validate event is run for each row, so application hooks and server scripts attached to it still see every row.
- The rows are written in one bulk operation to stay within the write limit of one transaction.

**Evidence** [account_closing_balance.py L59–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L59-L70) `make_closing_entries`; [account_closing_balance.py L73–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L73-L96) `get_closing_balance_row`

**Tests cited** `TestAccountClosingBalance.test_closing_entries_are_bulk_inserted`, `TestAccountClosingBalance.test_reporting_currency_rate_is_fetched_once`

---

<a id="e-acc-struct-173"></a>

### E-ACC-STRUCT-173 · Translate reporting amounts

`calculation` · trigger `called-by:make_closing_entries` · applies to Account Closing Balance · confidence high

Company currency debit and credit of closing balance rows are translated when the company has a `reporting_currency`; otherwise no reporting fields are set. One rate from `default_currency` to `reporting_currency` at the closing date is obtained for the whole batch and stored on every row, and debit and credit are each multiplied by it with no explicit precision. A missing or zero rate refuses the operation before any row is written. The rate helper returns 1 when both currencies are the same, otherwise a stored direct rate, the inverse of a stored opposite rate, or a pegged or provider rate, and it limits stored rates to `stale_days` when `allow_stale` is off.

**Conditions**

- When Company `reporting_currency` is absent leave reporting amounts alone.
- Store the rate and multiply company debit and credit separately, defaulting missing amounts to zero and converting products to float without explicit precision.

**Steps**

1. When Company `reporting_currency` is absent leave reporting amounts alone.
2. Otherwise ask for the rate from `default_currency` to `reporting_currency` at the closing date.
3. Store the rate and multiply company debit and credit separately, defaulting missing amounts to zero and converting products to float without explicit precision.

**Settings**

- Company `reporting_currency` activates the translation.
- Accounts Settings `allow_stale` and `stale_days` limit how old a stored rate may be.
- Currency Exchange Settings `disabled` makes the helper return zero when no stored rate exists, which leads to the refusal.

**Refused when**

- A falsy rate raises `ReportingCurrencyExchangeNotFoundError` identifying the currency pair and date and requesting a manual exchange record.

**Edge cases**

- Balances carried forward from the previous close are translated again at the new closing rate, so reporting amounts need not equal the sum of the reporting amounts on the individual ledger entries.
- Account currency amounts are not translated.

**Formula**

Reporting amount per side equals company amount times closing rate.

**Evidence** [account_closing_balance.py L185–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L185-L187) `set_amount_in_reporting_currency`; [account_closing_balance.py L190–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L190-L208) `get_reporting_currency_exchange_rate`; [account_closing_balance.py L211–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L211-L221) `set_amount_with_exchange_rate`; [utils.py L109–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L109-L137) `get_exchange_rate`; [utils.py L139–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L139-L150) `get_exchange_rate`; [account_closing_balance.py L54–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L54-L64) `make_closing_entries`

**Tests cited** `TestAccountClosingBalance.test_reporting_currency_rate_is_fetched_once`

---

<a id="e-acc-struct-174"></a>

### E-ACC-STRUCT-174 · Anchor the closing interval

`validation` · trigger `validate` · applies to Period Closing Voucher · confidence high

Validate dates, previous coverage, future closings, closing account, currency and frozen date in order. Within this company and fiscal year find the latest submitted end irrespective of processing status. Require the following day as start or fiscal start when none exists. Require start no later than end and end no later than fiscal end.

**Conditions**

- Require the following day as start or fiscal start when none exists.
- Require start no later than end and end no later than fiscal end.
- The interval must begin at the computed start, end at or after it and remain within fiscal end.

**Steps**

1. Validate dates, previous coverage, future closings, closing account, currency and frozen date in order.
2. Within this company and fiscal year find the latest submitted end irrespective of processing status.
3. Require the following day as start or fiscal start when none exists.
4. Require start no later than end and end no later than fiscal end.

**Refused when**

- A different start is refused with the required date.
- An inverted interval is refused as starting after its end.
- An end beyond fiscal year end is refused as too late.

**Porting notes**

- The voucher validation replaces that of the accounts controller it derives from and does not call it.

**Evidence** [period_closing_voucher.py L51–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L51-L57) `PeriodClosingVoucher.validate`; [period_closing_voucher.py L62–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L62-L81) `PeriodClosingVoucher.validate_start_and_end_date`; [period_closing_voucher.py L738–749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L738-L749) `get_previous_closed_period_in_current_year`; [period_closing_voucher.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L29-L29) `PeriodClosingVoucher`

**Tests cited** `TestPeriodClosingVoucher.test_closing_entry`

---

<a id="e-acc-struct-175"></a>

### E-ACC-STRUCT-175 · Require a completed predecessor

`validation` · trigger `validate` · applies to Period Closing Voucher · confidence high

Find the company's latest submitted closing ending strictly before this start across fiscal years. If one exists its status must equal Completed. If its next day is the requested start, skip gap detection.

**Conditions**

- Find the company's latest submitted closing ending strictly before this start across fiscal years.
- If one exists its status must equal Completed.
- If its next day is the requested start, skip gap detection.

**Steps**

1. Find the company's latest submitted closing ending strictly before this start across fiscal years.
2. If one exists its status must equal Completed.
3. If its next day is the requested start, skip gap detection.

**Refused when**

- An incomplete predecessor is identified with status and must be completed or cancelled first.

**Evidence** [period_closing_voucher.py L83–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L83-L96) `PeriodClosingVoucher.check_if_previous_period_closed`; [period_closing_voucher.py L107–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L107-L114) `PeriodClosingVoucher.get_last_closing`

**Tests cited** `TestPeriodClosingVoucher.test_incomplete_previous_closing_blocks_next_closing`

---

<a id="e-acc-struct-176"></a>

### E-ACC-STRUCT-176 · Find activity in gaps

`validation` · trigger `validate` · applies to Period Closing Voucher · confidence high

For noncontiguous periods find the earliest company posting strictly before this start and strictly after the previous closed date if any. Include only uncancelled nonopening entries other than Period Closing Voucher. A gap without qualifying activity is permitted.

**Conditions**

- For noncontiguous periods find the earliest company posting strictly before this start and strictly after the previous closed date if any.
- Include only uncancelled nonopening entries other than Period Closing Voucher.
- A gap without qualifying activity is permitted.

**Steps**

1. For noncontiguous periods find the earliest company posting strictly before this start and strictly after the previous closed date if any.
2. Include only uncancelled nonopening entries other than Period Closing Voucher.
3. A gap without qualifying activity is permitted.

**Refused when**

- If activity exists, require closing from the day after the prior end or from the earliest qualifying posting when there was no prior close.

**Evidence** [period_closing_voucher.py L94–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L94-L105) `PeriodClosingVoucher.check_if_previous_period_closed`; [period_closing_voucher.py L116–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L116-L132) `PeriodClosingVoucher.get_first_unclosed_date`

**Tests cited** `TestPeriodClosingVoucher.test_partly_closed_previous_year_blocks_closing_next_year`, `TestPeriodClosingVoucher.test_unclosed_earlier_year_blocks_closing`

---

<a id="e-acc-struct-177"></a>

### E-ACC-STRUCT-177 · Enforce reverse cancellation order

`validation` · trigger `validate,on_cancel` · applies to Period Closing Voucher · confidence high

Search for any submitted company closing ending strictly later than this end. If found block the operation, describing it as cancellation for document status 2 and creation otherwise. Equal dates do not match this test.

**Conditions**

- If found block the operation, describing it as cancellation for document status 2 and creation otherwise.

**Steps**

1. Search for any submitted company closing ending strictly later than this end.
2. If found block the operation, describing it as cancellation for document status 2 and creation otherwise.
3. Equal dates do not match this test.

**Refused when**

- A later closing prevents the operation and identifies that voucher and the current end date.

**Evidence** [period_closing_voucher.py L134–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L134-L142) `PeriodClosingVoucher.block_if_future_closing_voucher_exists`; [period_closing_voucher.py L144–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L144-L149) `PeriodClosingVoucher.get_future_closing_voucher`; [period_closing_voucher.py L350–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L350-L351) `PeriodClosingVoucher.on_cancel`

**Tests cited** `TestPeriodClosingVoucher.test_future_closing_voucher_message_shows_full_name`

---

<a id="e-acc-struct-178"></a>

### E-ACC-STRUCT-178 · Restrict the destination ledger

`validation` · trigger `validate` · applies to Period Closing Voucher · confidence high

Read the cached closing account and check its root class, company, group flag and disabled state in sequence. Only an enabled Liability or Equity ledger of the voucher company qualifies.

**Conditions**

- Only an enabled Liability or Equity ledger of the voucher company qualifies.
- The destination must be an enabled nongroup Liability or Equity account in this company.

**Refused when**

- Another root class requires a liability or equity account.
- A different company requires an account of the named company.
- A group account is refused as a destination.
- A disabled account is identified and refused.

**Evidence** [period_closing_voucher.py L151–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L151-L175) `PeriodClosingVoucher.check_closing_account`

**Tests cited** `TestPeriodClosingVoucher.test_closing_account_must_be_usable_ledger_of_company`

---

<a id="e-acc-struct-179"></a>

### E-ACC-STRUCT-179 · Check destination freezing

`permission` · trigger `validate` · applies to Period Closing Voucher · confidence high

The closing account check supplies no advance adjustment bypass. A `freeze_account` value of Yes requires a configured company exception role held by the caller. Other accounts pass.

**Conditions**

- A `freeze_account` value of Yes requires a configured company exception role held by the caller.

**Steps**

1. The closing account check supplies no advance adjustment bypass.
2. A `freeze_account` value of Yes requires a configured company exception role held by the caller.
3. Other accounts pass.

**Settings**

- Company `role_allowed_for_frozen_entries` authorizes frozen account use.

**Refused when**

- Without a configured role the user is told the account is frozen.
- A nonholder of the role is denied access to the frozen account.

**Evidence** [period_closing_voucher.py L177–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L177-L177) `PeriodClosingVoucher.check_closing_account`; [gl_entry.py L418–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L418-L428) `validate_frozen_account`

---

<a id="e-acc-struct-180"></a>

### E-ACC-STRUCT-180 · Require company currency

`validation` · trigger `validate` · applies to Period Closing Voucher · confidence high

Resolve the closing account currency, falling back to its company's default when missing. Require equality with the voucher company's cached `default_currency`.

**Conditions**

- Resolve the closing account currency, falling back to its company's default when missing.
- Require equality with the voucher company's cached `default_currency`.

**Settings**

- Company `default_currency` is the required currency.

**Refused when**

- A mismatch requires the named company currency for the closing account.

**Evidence** [period_closing_voucher.py L179–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L179-L183) `PeriodClosingVoucher.check_closing_account_currency`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`; [account.py L600–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L600-L607) `get_account_currency.generator`

---

<a id="e-acc-struct-181"></a>

### E-ACC-STRUCT-181 · Apply the company freeze date

`permission` · trigger `validate,on_cancel` · applies to Period Closing Voucher · confidence high

Use `period_end_date` with no advance adjustment bypass. On or before a populated `accounts_frozen_till_date` require the configured role and exclude Administrator even with that role. Later dates and companies without a freeze date pass.

**Conditions**

- On or before a populated `accounts_frozen_till_date` require the configured role and exclude Administrator even with that role.
- Later dates and companies without a freeze date pass.

**Steps**

1. Use `period_end_date` with no advance adjustment bypass.
2. On or before a populated `accounts_frozen_till_date` require the configured role and exclude Administrator even with that role.
3. Later dates and companies without a freeze date pass.

**Settings**

- Company `accounts_frozen_till_date` sets the inclusive cutoff and `role_allowed_for_frozen_entries` grants the exception.

**Refused when**

- An unauthorized change through the freeze date is rejected with the cutoff.

**Edge cases**

- When the company has a freeze date but no exempting role, nobody can submit or cancel a closing ending on or before it.

**Evidence** [period_closing_voucher.py L59–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L59-L60) `PeriodClosingVoucher.validate_accounts_not_frozen`; [period_closing_voucher.py L351–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L351-L357) `PeriodClosingVoucher.on_cancel`; [general_ledger.py L849–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L849-L870) `check_freezing_date`

---

<a id="e-acc-struct-182"></a>

### E-ACC-STRUCT-182 · Gate inventory checks

`validation` · trigger `before_submit` · applies to Period Closing Voucher · confidence high

Only companies with perpetual inventory enabled and an uncancelled stock ledger entry posted on or before `period_end_date` require stock checks. Check value agreement first and the stock closing record second. There is no lower date bound.

**Conditions**

- Only companies with perpetual inventory enabled and an uncancelled stock ledger entry posted on or before `period_end_date` require stock checks.

**Steps**

1. Only companies with perpetual inventory enabled and an uncancelled stock ledger entry posted on or before `period_end_date` require stock checks.
2. Check value agreement first and the stock closing record second.
3. There is no lower date bound.

**Edge cases**

- There is no lower date bound.

**Evidence** [period_closing_voucher.py L185–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L185-L190) `PeriodClosingVoucher.before_submit`; [period_closing_voucher.py L192–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L192-L205) `PeriodClosingVoucher.has_stock_transactions`

**Tests cited** `TestPeriodClosingVoucher.test_stock_validations_before_period_closing`

---

<a id="e-acc-struct-183"></a>

### E-ACC-STRUCT-183 · Compute stock discrepancy

`calculation` · trigger `before_submit` · applies to Period Closing Voucher · confidence high

Sum debit less credit across uncancelled company entries through the end date for company nongroup Stock accounts, including disabled accounts. Separately sum uncancelled company stock ledger `stock_value_difference` through that date across items and warehouses, using zero for empty totals. Round each total to GL Entry debit precision then round their signed difference to the same precision.

**Steps**

1. Sum debit less credit across uncancelled company entries through the end date for company nongroup Stock accounts, including disabled accounts.
2. Separately sum uncancelled company stock ledger `stock_value_difference` through that date across items and warehouses, using zero for empty totals.
3. Round each total to GL Entry debit precision then round their signed difference to the same precision.

**Formula**

Difference equals rounded general balance less rounded stock value, rounded again at debit precision.

**Evidence** [period_closing_voucher.py L234–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L234-L241) `PeriodClosingVoucher.get_stock_value_mismatch`; [period_closing_voucher.py L257–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L257-L282) `PeriodClosingVoucher.get_stock_accounts_balance`; [utils.py L63–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L63-L96) `get_stock_value_on`

**Tests cited** `TestPeriodClosingVoucher.test_stock_validations_before_period_closing`, `TestPeriodClosingVoucher.test_stock_value_difference_within_tolerance_needs_confirmation`

---

<a id="e-acc-struct-184"></a>

### E-ACC-STRUCT-184 · Require exact acceptance of small variances

`validation` · trigger `before_submit` · applies to Period Closing Voucher · confidence high

Clear `stock_value_difference` to zero when the calculated difference vanishes. Otherwise require both the inclusive tolerance and equality between the stored signed acceptance rounded to ledger debit precision and the calculated difference. A zero stock value permits no nonzero difference.

**Conditions**

- Clear `stock_value_difference` to zero when the calculated difference vanishes.
- Otherwise require both the inclusive tolerance and equality between the stored signed acceptance rounded to ledger debit precision and the calculated difference.

**Steps**

1. Clear `stock_value_difference` to zero when the calculated difference vanishes.
2. Otherwise require both the inclusive tolerance and equality between the stored signed acceptance rounded to ledger debit precision and the calculated difference.
3. A zero stock value permits no nonzero difference.

**Refused when**

- An excessive or unconfirmed variance blocks submission with balances in company currency, date and a direction to reconcile stock variance.

**Edge cases**

- Otherwise require both the inclusive tolerance and equality between the stored signed acceptance rounded to ledger debit precision and the calculated difference.

**Formula**

Absolute difference must be at most absolute stock value times 1 divided by 100.

**Evidence** [period_closing_voucher.py L207–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L207-L226) `PeriodClosingVoucher.validate_stock_accounts_balance`; [period_closing_voucher.py L228–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L228-L232) `PeriodClosingVoucher.is_stock_value_difference_accepted`; [period_closing_voucher.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L26-L26) `<module>`; [period_closing_voucher.py L759–760](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L759-L760) `is_within_stock_value_tolerance`

**Tests cited** `TestPeriodClosingVoucher.test_stock_value_difference_within_tolerance_needs_confirmation`

---

<a id="e-acc-struct-185"></a>

### E-ACC-STRUCT-185 · Expose a stock check for confirmation

`integration` · trigger `api:erpnext.accounts.doctype.period_closing_voucher.period_closing_voucher.PeriodClosingVoucher.get_stock_value_difference` · applies to Period Closing Voucher · confidence high

A caller can ask a closing voucher how far the stock accounts are from the stock value, so that the browser can ask for confirmation before submission. When the stock transaction check fails, the method returns an empty mapping. Otherwise it returns the account balance, the stock value, their signed difference (all three rounded to the precision of the ledger `debit` field), the tolerance of 1 percent and the flag `within_tolerance`. The flag is true only when the difference is nonzero and its magnitude is less than or equal to 1 percent of the absolute stock value.

**Conditions**

- The company passes `has_stock_transactions`; otherwise the result is empty.

**Edge cases**

- A zero difference gives `within_tolerance` false, so no confirmation is requested.
- A zero stock value with a nonzero difference is never within tolerance.
- A difference exactly equal to the tolerance amount is within it.
- The method writes nothing to the voucher.

**Evidence** [period_closing_voucher.py L243–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L243-L255) `PeriodClosingVoucher.get_stock_value_difference`; [period_closing_voucher.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L26-L26) `<module>`; [period_closing_voucher.py L759–760](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L759-L760) `is_within_stock_value_tolerance`; [period_closing_voucher.py L234–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L234-L241) `PeriodClosingVoucher.get_stock_value_mismatch`

**Tests cited** `TestPeriodClosingVoucher.test_stock_value_difference_within_tolerance_needs_confirmation`

---

<a id="e-acc-struct-186"></a>

### E-ACC-STRUCT-186 · Require company-wide stock closing

`validation` · trigger `before_submit` · applies to Period Closing Voucher · confidence high

Find a submitted Stock Closing Entry for this company ending exactly at `period_end_date`. Require warehouse, `item_code`, `item_group` and `warehouse_type` to be unset wherever those fields exist. Route Outdated to the regeneration error. Only Completed proceeds to freshness checking.

**Conditions**

- Require warehouse, `item_code`, `item_group` and `warehouse_type` to be unset wherever those fields exist.
- Only Completed proceeds to freshness checking.

**Steps**

1. Find a submitted Stock Closing Entry for this company ending exactly at `period_end_date`.
2. Require warehouse, `item_code`, `item_group` and `warehouse_type` to be unset wherever those fields exist.
3. Route Outdated to the regeneration error.
4. Only Completed proceeds to freshness checking.

**Refused when**

- No qualifying entry requires company-wide stock closing for the same date.
- Outdated status requires regeneration.
- Any other noncompleted status requires waiting for completion.

**Evidence** [period_closing_voucher.py L284–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L284-L313) `PeriodClosingVoucher.validate_stock_closing_entry`; [stock_closing_entry.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L26-L26) `<module>`; [stock_closing_entry.py L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L29-L35) `apply_unscoped_filters`

**Tests cited** `TestPeriodClosingVoucher.test_stock_validations_before_period_closing`, `TestPeriodClosingVoucher.test_period_closing_blocks_stale_stock_closing_entry`

---

<a id="e-acc-struct-187"></a>

### E-ACC-STRUCT-187 · Check stock closing freshness

`validation` · trigger `before_submit` · applies to Period Closing Voucher · confidence high

Take the maximum modification timestamp across all company stock ledger entries posted by the end, including cancelled entries. Only a populated timestamp strictly later than the closing record modification triggers the stale error. Equality passes.

**Conditions**

- Only a populated timestamp strictly later than the closing record modification triggers the stale error.
- A populated last change must exceed the closing modification time.

**Steps**

1. Take the maximum modification timestamp across all company stock ledger entries posted by the end, including cancelled entries.
2. Only a populated timestamp strictly later than the closing record modification triggers the stale error.
3. Equality passes.

**Refused when**

- A newer stock edit requires regenerating the linked stock close.

**Evidence** [period_closing_voucher.py L315–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L315-L324) `PeriodClosingVoucher.validate_stock_closing_entry_is_fresh`; [period_closing_voucher.py L326–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L326-L332) `PeriodClosingVoucher.throw_outdated_stock_closing_entry`

**Tests cited** `TestPeriodClosingVoucher.test_period_closing_blocks_stale_stock_closing_entry`

---

<a id="e-acc-struct-188"></a>

### E-ACC-STRUCT-188 · Choose the closing controller

`state` · trigger `on_submit` · applies to Period Closing Voucher · confidence high

Persist In Progress as `gle_processing_status`. When `use_legacy_controller_for_pcv` is enabled run the voucher's own ledger dispatcher. Otherwise create, save and submit Process Period Closing Voucher with `parent_pcv` set to this key.

**Conditions**

- When `use_legacy_controller_for_pcv` is enabled run the voucher's own ledger dispatcher.

**Steps**

1. Persist In Progress as `gle_processing_status`.
2. When `use_legacy_controller_for_pcv` is enabled run the voucher's own ledger dispatcher.
3. Otherwise create, save and submit Process Period Closing Voucher with `parent_pcv` set to this key.

**Settings**

- Accounts Settings `use_legacy_controller_for_pcv` selects the direct controller.

**Edge cases**

- Otherwise create, save and submit Process Period Closing Voucher with `parent_pcv` set to this key.

**Evidence** [period_closing_voucher.py L334–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L334-L340) `PeriodClosingVoucher.on_submit`

**Tests cited** `TestPeriodClosingVoucher.test_closing_entry`, `TestProcessPeriodClosingVoucher.test_opening_balance_double_counting`

---

<a id="e-acc-struct-189"></a>

### E-ACC-STRUCT-189 · Coordinate closing cancellation

`state` · trigger `on_cancel` · applies to Period Closing Voucher · confidence high

Ignore links to general, stock and payment ledger entries, closing balances and processing documents. Check later closings and company freeze first. When the legacy controller is disabled, cancel all submitted processing documents for this parent. Then persist In Progress and dispatch ledger cancellation.

**Conditions**

- Ignore links to general, stock and payment ledger entries, closing balances and processing documents.
- When the legacy controller is disabled, cancel all submitted processing documents for this parent.

**Steps**

1. Ignore links to general, stock and payment ledger entries, closing balances and processing documents.
2. Check later closings and company freeze first.
3. When the legacy controller is disabled, cancel all submitted processing documents for this parent.
4. Then persist In Progress and dispatch ledger cancellation.

**Settings**

- Accounts Settings `use_legacy_controller_for_pcv` skips processing document cancellation when enabled.

**Evidence** [period_closing_voucher.py L342–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L342-L357) `PeriodClosingVoucher.on_cancel`; [period_closing_voucher.py L359–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L359-L362) `PeriodClosingVoucher.cancel_process_pcv_docs`

**Tests cited** `TestPeriodClosingVoucher.test_immutable_ledger_cancel_and_reclose_in_legacy_controller`

---

<a id="e-acc-struct-190"></a>

### E-ACC-STRUCT-190 · Remove processing documents

`state` · trigger `on_trash` · applies to Period Closing Voucher · confidence high

Deleting a closing voucher first runs the accounts controller deletion handling: a cancelled voucher cannot be deleted while the immutable ledger is enabled, references in repost and unreconcile records are removed, and when `delete_linked_ledger_entries` is on the linked ledger entries of the voucher are deleted. Then every submitted or cancelled Process Period Closing Voucher of this voucher is force deleted ignoring permissions; draft ones are not selected.

**Conditions**

- After inherited deletion handling, force delete every linked submitted or cancelled processing document ignoring permissions.

**Settings**

- Accounts Settings `delete_linked_ledger_entries` removes linked ledger entries on deletion.
- Accounts Settings `enable_immutable_ledger` blocks deleting cancelled vouchers.

**Refused when**

- A cancelled voucher is deleted while the immutable ledger is enabled.

**Evidence** [period_closing_voucher.py L364–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L364-L370) `PeriodClosingVoucher.on_trash`; [accounts_controller.py L604–639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L604-L639) `AccountsController.on_trash`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`

---

<a id="e-acc-struct-191"></a>

### E-ACC-STRUCT-191 · Dispatch large legacy closings

`automation` · trigger `on_submit` · applies to Period Closing Voucher · confidence high

If the estimated global GL Entry count exceeds 100000, enqueue `process_gl_and_closing_entries` with the document and timeout 1800 seconds and alert the user. At or below that estimate post synchronously.

**Conditions**

- If the estimated global GL Entry count exceeds 100000, enqueue `process_gl_and_closing_entries` with the document and timeout 1800 seconds and alert the user.

**Porting notes**

- This enqueue does not explicitly wait for commit.

**Evidence** [period_closing_voucher.py L372–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L372-L386) `PeriodClosingVoucher.make_gl_entries`

**Tests cited** `TestPeriodClosingVoucher.test_closing_error_fails_submit_in_legacy_controller`, `TestPeriodClosingVoucher.test_closing_error_marks_voucher_failed_in_background_job`

---

<a id="e-acc-struct-192"></a>

### E-ACC-STRUCT-192 · Post before writing snapshots

`posting` · trigger `called-by:post_closing_entries` · applies to Period Closing Voucher · confidence high

Posting a closing voucher builds the closing ledger rows and, when there are any, sends them to general ledger posting with merging disabled. That path validates the accounting period and disabled accounts, applies dimension offsetting entries, skips budget validation and payment ledger creation for this voucher type, and saves the rows. Whether or not rows exist, the closing balances are then calculated and stored and `gle_processing_status` is set to Completed. An error raised earlier prevents that status.

**Conditions**

- For a closing voucher the posting path skips payment ledger creation.
- Even without ledger rows calculate and store closing balances, then mark Completed.
- Inline failures propagate before that transition.

**Steps**

1. Build closing ledger rows and send a nonempty batch to general ledger posting with merging disabled.
2. For a closing voucher the posting path skips payment ledger creation.
3. Even without ledger rows calculate and store closing balances, then mark Completed.
4. Inline failures propagate before that transition.

**Refused when**

- One remaining ledger row after processing is refused as an invalid entry count.

**Edge cases**

- Even without ledger rows calculate and store closing balances, then mark Completed.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Loss destination or income reversal | Profit destination or expense reversal | Dimension nets as in E-ACC-STRUCT-194 and E-ACC-STRUCT-195 | The voucher reversal path undoes posted rows. |

**Evidence** [period_closing_voucher.py L388–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L388-L397) `PeriodClosingVoucher.post_closing_entries`; [general_ledger.py L47–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L68) `make_gl_entries`; [general_ledger.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L51) `make_gl_entries`

**Tests cited** `TestPeriodClosingVoucher.test_closing_entry`, `TestPeriodClosingVoucher.test_closing_error_fails_submit_in_legacy_controller`, `TestPeriodClosingVoucher.test_close_period_with_zero_profit_and_loss_in_legacy_controller`

---

<a id="e-acc-struct-193"></a>

### E-ACC-STRUCT-193 · Select nonzero accounts by dimension

`calculation` · trigger `called-by:get_pcv_gl_entries` · applies to Period Closing Voucher · confidence high

For each Profit and Loss dimension tuple skip the balances accumulator and keep an account if either currency has a nonzero floating debit less credit. Skip tuples with no qualifying account. Collect one reversal per qualifying account and one destination row per remaining tuple, even with zero net company balance. Return all reversals before destinations.

**Conditions**

- For each Profit and Loss dimension tuple skip the balances accumulator and keep an account if either currency has a nonzero floating debit less credit.
- Skip tuples with no qualifying account.
- Return all reversals before destinations.

**Steps**

1. For each Profit and Loss dimension tuple skip the balances accumulator and keep an account if either currency has a nonzero floating debit less credit.
2. Skip tuples with no qualifying account.
3. Collect one reversal per qualifying account and one destination row per remaining tuple, even with zero net company balance.
4. Return all reversals before destinations.

**Formula**

Selection requires a nonzero company net or a nonzero account currency net.

**Evidence** [period_closing_voucher.py L408–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L408-L427) `PeriodClosingVoucher.get_pcv_gl_entries`; [period_closing_voucher.py L752–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L752-L756) `has_balance`

**Tests cited** `TestPeriodClosingVoucher.test_cost_center_wise_posting`, `TestPeriodClosingVoucher.test_period_closing_with_finance_book_entries`, `TestPeriodClosingVoucher.test_close_period_with_zero_profit_and_loss_in_legacy_controller`, `TestPeriodClosingVoucher.test_close_foreign_currency_balance_in_legacy_controller`

---

<a id="e-acc-struct-194"></a>

### E-ACC-STRUCT-194 · Reverse income and expense nets

`posting` · trigger `called-by:get_pcv_gl_entries` · applies to Period Closing Voucher · confidence high

For one Profit and Loss account within one dimension combination, the legacy controller builds a reversing ledger row. It takes the net as debit less credit, separately in company currency and in account currency. A negative net becomes a debit of its absolute value and a positive net becomes a credit, and the other side is zero. The row carries the voucher company, the period end date as posting date, the account and its account currency, the fiscal year, the remarks, the voucher type Period Closing Voucher and number, the period-closing flag on, `is_opening` No and the dimension values of the combination.

**Conditions**

- The account was selected because either currency nets to a nonzero amount.

**Settings**

- Accounts Settings `use_legacy_controller_for_pcv` selects this path (see [E-ACC-STRUCT-188](/kb/rules/e-acc-struct-2/#e-acc-struct-188)).

**Edge cases**

- The two currencies are signed independently, so one may be a debit while the other is a credit.
- An account that nets to zero in company currency but not in account currency gets a row with zero company amounts.
- No rounding is applied when the row is built; rounding happens when the batch is posted (see [E-ACC-STRUCT-448](/kb/rules/e-acc-struct-4/#e-acc-struct-448)).

**Formula**

For each currency debit equals max of negative net and zero and credit equals max of net and zero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Original net credit account | Original net debit account | Independent company and account currency balances | Cancellation swaps the two sides. |

**Evidence** [period_closing_voucher.py L429–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L429-L457) `PeriodClosingVoucher.get_gle_for_pl_account`; [period_closing_voucher.py L487–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L487-L489) `PeriodClosingVoucher.update_default_dimensions`; [period_closing_voucher.py L336–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L336-L337) `PeriodClosingVoucher.on_submit`

**Tests cited** `TestPeriodClosingVoucher.test_closing_entry`, `TestPeriodClosingVoucher.test_cost_center_wise_posting`, `TestPeriodClosingVoucher.test_close_foreign_currency_balance_in_legacy_controller`

---

<a id="e-acc-struct-195"></a>

### E-ACC-STRUCT-195 · Transfer net results

`posting` · trigger `called-by:get_pcv_gl_entries` · applies to Period Closing Voucher · confidence high

For each dimension combination that has at least one qualifying Profit and Loss account, the legacy controller builds one row on the account named in `closing_account_head`. The amount is the combination's accumulated company-currency balance (debits less credits over all its accounts): a positive balance (net loss) is debited, a negative balance (net profit) is credited by its absolute value. The same company-currency figures are written as the account-currency amounts, and the account currency is read from the Account record. The row carries the voucher company, period end date, fiscal year, remarks, voucher identity, the period-closing flag on, `is_opening` No and the combination's dimensions.

**Conditions**

- The combination produced at least one reversal row.

**Edge cases**

- When the accounts offset each other exactly, the row is still produced with zero debit and zero credit.
- The accumulated account-currency balance of the combination is not used.

**Formula**

Destination debit minus credit equals tuple company debit less credit.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Closing account for net loss | Closing account for net profit | Company net repeated in account currency | Cancellation exchanges debit and credit. |

**Evidence** [period_closing_voucher.py L459–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L459-L485) `PeriodClosingVoucher.get_gle_for_closing_account`; [period_closing_voucher.py L487–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L487-L489) `PeriodClosingVoucher.update_default_dimensions`

**Tests cited** `TestPeriodClosingVoucher.test_closing_entry`, `TestPeriodClosingVoucher.test_cost_center_wise_posting`, `TestPeriodClosingVoucher.test_period_closing_with_finance_book_entries`

---

<a id="e-acc-struct-196"></a>

### E-ACC-STRUCT-196 · Stream current movements and first openings

`calculation` · trigger `called-by:get_account_balances_based_on_dimensions` · applies to Period Closing Voucher · confidence high

Stream uncancelled nonopening company ledger rows inside the inclusive interval whose accounts match the requested report and whose voucher type is not Period Closing Voucher. Include cost centre, book, project and configured dimension fields. For Balance Sheet only, when there is no submitted company closing or this is the earliest by end date, also aggregate opening entries with the same filters except without any posting date limit. Opening mode replaces the ordinary date predicate.

**Conditions**

- For Balance Sheet only, when there is no submitted company closing or this is the earliest by end date, also aggregate opening entries with the same filters except without any posting date limit.

**Steps**

1. Stream uncancelled nonopening company ledger rows inside the inclusive interval whose accounts match the requested report and whose voucher type is not Period Closing Voucher.
2. Include cost centre, book, project and configured dimension fields.
3. For Balance Sheet only, when there is no submitted company closing or this is the earliest by end date, also aggregate opening entries with the same filters except without any posting date limit.
4. Opening mode replaces the ordinary date predicate.

**Porting notes**

- Use an unbuffered cursor for ordinary rows.

**Formula**

Input equals period movements plus all qualifying openings for the first balance sheet scan only.

**Evidence** [period_closing_voucher.py L491–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L491-L507) `PeriodClosingVoucher.get_account_balances_based_on_dimensions`; [period_closing_voucher.py L509–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L509-L511) `PeriodClosingVoucher.get_accounting_dimension_fields`; [period_closing_voucher.py L513–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L513-L547) `PeriodClosingVoucher.get_gl_entries_for_current_period`; [period_closing_voucher.py L652–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L652-L661) `PeriodClosingVoucher.is_first_period_closing_voucher`

**Tests cited** `TestPeriodClosingVoucher.test_dimension_grouped_opening_balance_matches_gl_scan`, `TestAccount.test_move_account_with_opening_entry_dated_after_closed_period`

---

<a id="e-acc-struct-197"></a>

### E-ACC-STRUCT-197 · Accumulate dimension balances

`calculation` · trigger `called-by:set_account_balance_dict` · applies to Period Closing Voucher · confidence high

Each ledger row read for closing is accumulated by dimension combination and account. The combination is the ordered tuple of cost centre, finance book, project and then every accounting dimension that is not disabled. Within a combination each account keeps the currency of the first row seen and sums debit and credit separately in company currency and in account currency. A further entry named balances sums debit less credit over all accounts of the combination, again in both currencies. Missing amounts count as zero and nothing is rounded.

**Edge cases**

- The dimension values are used as read, so an empty value and an absent value form different combinations here.
- Disabled accounting dimensions are left out of the combination.

**Formula**

Tuple net in each amount family equals the sum of row debits less row credits.

**Evidence** [period_closing_voucher.py L549–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L549-L587) `PeriodClosingVoucher.set_account_balance_dict`; [period_closing_voucher.py L589–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L589-L590) `PeriodClosingVoucher.get_key`; [period_closing_voucher.py L509–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L509-L511) `PeriodClosingVoucher.get_accounting_dimension_fields`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`

**Tests cited** `TestPeriodClosingVoucher.test_cost_center_wise_posting`, `TestPeriodClosingVoucher.test_period_closing_with_finance_book_entries`, `TestPeriodClosingVoucher.test_closing_balance_with_dimensions_and_test_reposting_entry`

---

<a id="e-acc-struct-198"></a>

### E-ACC-STRUCT-198 · Represent both sides of income closing

`calculation` · trigger `called-by:get_account_closing_balances` · applies to Period Closing Voucher · confidence high

Start with deep copies of the reversal entries. For each add a separate copy with both currency debit and credit pairs swapped, closing flag cleared and voucher reference assigned. Concatenate these rows, balance sheet rows and destination rows in that order.

**Steps**

1. Start with deep copies of the reversal entries.
2. For each add a separate copy with both currency debit and credit pairs swapped, closing flag cleared and voucher reference assigned.
3. Concatenate these rows, balance sheet rows and destination rows in that order.

**Formula**

Each reversal contributes itself and one opposite ordinary snapshot row.

**Evidence** [period_closing_voucher.py L592–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L592-L597) `PeriodClosingVoucher.get_account_closing_balances`; [period_closing_voucher.py L599–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L599-L612) `PeriodClosingVoucher.get_closing_entries_for_pl_accounts`

**Tests cited** `TestPeriodClosingVoucher.test_closing_balance_with_dimensions_and_test_reposting_entry`

---

<a id="e-acc-struct-199"></a>

### E-ACC-STRUCT-199 · Capture balance sheet and destination totals

`calculation` · trigger `called-by:get_account_closing_balances` · applies to Period Closing Voucher · confidence high

The legacy controller builds the closing balance snapshot for balance sheet accounts from the accumulated ledger figures. For each dimension combination it skips the balances accumulator and any account whose debit less credit is zero in both company and account currency. Every other account yields a record with the four gross side totals (not netted), the account, its currency, the company, the voucher, the period end date as `closing_date`, the dimension values and the period-closing flag off. The destination-account rows are deep copied into the snapshot with the voucher reference added and their period-closing flag left on.

**Edge cases**

- The zero test is an exact floating-point comparison without rounding, so a tiny floating residue counts as a balance.
- The balance sheet figures are not rounded to any precision.

**Formula**

Snapshot amounts equal the four accumulated side totals for qualifying accounts.

**Evidence** [period_closing_voucher.py L614–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L614-L625) `PeriodClosingVoucher.get_closing_entries_for_balance_sheet_accounts`; [period_closing_voucher.py L627–643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L627-L643) `PeriodClosingVoucher.get_closing_entry`; [period_closing_voucher.py L645–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L645-L650) `PeriodClosingVoucher.get_closing_entries_for_closing_account`; [period_closing_voucher.py L752–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L752-L756) `has_balance`

**Tests cited** `TestPeriodClosingVoucher.test_closing_balance_with_dimensions_and_test_reposting_entry`, `TestPeriodClosingVoucher.test_dimension_grouped_opening_balance_matches_gl_scan`

---

<a id="e-acc-struct-200"></a>

### E-ACC-STRUCT-200 · Dispatch large reversals

`automation` · trigger `on_cancel` · applies to Period Closing Voucher · confidence high

On cancellation the legacy reversal is dispatched by size. The uncancelled general ledger rows of this Period Closing Voucher are counted. When there are more than 5000, `process_cancellation` is queued on the long queue to run after the transaction commits, and the user is told that the reversal runs in the background. When there are 5000 or fewer, the reversal of the ledger rows and the snapshot records runs at once.

**Conditions**

- The voucher is being cancelled.

**Edge cases**

- An error in the immediate reversal is not caught here, so the cancellation itself fails; only the queued reversal records a failure status ([E-ACC-STRUCT-202](/kb/rules/e-acc-struct-2/#e-acc-struct-202)).
- With no uncancelled rows the immediate branch still runs.

**Evidence** [period_closing_voucher.py L663–677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L663-L677) `PeriodClosingVoucher.cancel_gl_entries`; [period_closing_voucher.py L679–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L679-L683) `PeriodClosingVoucher.get_gle_count_against_current_pcv`

**Tests cited** `TestPeriodClosingVoucher.test_immutable_ledger_cancel_and_reclose_in_legacy_controller`

---

<a id="e-acc-struct-201"></a>

### E-ACC-STRUCT-201 · Reverse the closing at its end date

`posting` · trigger `on_cancel` · applies to Period Closing Voucher · confidence high

Lock uncancelled rows for the voucher. For a nonempty result request payment cancellation and run period, freeze and closing validations. In mutable mode mark originals cancelled. Deep copy each original with a fresh identity, cancellation remarks and debit and credit exchanged in company, account and transaction currency. Write reversals at the supplied period end only if a company or account amount is nonzero. Immutable mode leaves both sides active, otherwise mark reversals cancelled. Delete all snapshots for this voucher and mark Completed even if no active rows were found.

**Conditions**

- Write reversals at the supplied period end only if a company or account amount is nonzero.
- Delete all snapshots for this voucher and mark Completed even if no active rows were found.

**Steps**

1. Lock uncancelled rows for the voucher.
2. For a nonempty result request payment cancellation and run period, freeze and closing validations.
3. In mutable mode mark originals cancelled.
4. Deep copy each original with a fresh identity, cancellation remarks and debit and credit exchanged in company, account and transaction currency.
5. Write reversals at the supplied period end only if a company or account amount is nonzero.
6. Immutable mode leaves both sides active, otherwise mark reversals cancelled.
7. Delete all snapshots for this voucher and mark Completed even if no active rows were found.

**Settings**

- Accounts Settings `enable_immutable_ledger` keeps original and reversal rows active.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Original credit accounts | Original debit accounts | Swap amounts in all three currencies | This is the cancellation path and removes snapshots. |

**Evidence** [period_closing_voucher.py L399–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L399-L406) `PeriodClosingVoucher.reverse_closing_entries`; [period_closing_voucher.py L716–720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L716-L720) `delete_closing_entries`; [general_ledger.py L742–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L742-L776) `make_reverse_gl_entries`; [general_ledger.py L803–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L803-L846) `make_reverse_gl_entries`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`

**Tests cited** `TestPeriodClosingVoucher.test_immutable_ledger_reverse_entry_uses_passed_posting_date_after_pcv`, `TestPeriodClosingVoucher.test_immutable_ledger_cancel_and_reclose_in_legacy_controller`

---

<a id="e-acc-struct-202"></a>

### E-ACC-STRUCT-202 · Record asynchronous failure

`state` · trigger `called-by:run_and_record_failure` · applies to Period Closing Voucher · confidence high

Background posting and background reversal of a closing voucher run inside a database savepoint. If the operation raises any error, the system rolls back to the savepoint, writes an error log entry whose title names the voucher and the operation (posting or cancellation), and sets the voucher's `error_message` to the error text and `gle_processing_status` to Failed. The error is not raised again. For cancellation the voucher is loaded before the savepoint, so a failure to load it is not recorded on the voucher.

**Conditions**

- The work was dispatched through `process_gl_and_closing_entries` or `process_cancellation`.

**Edge cases**

- A later successful run sets the status to Completed through its own routine; this wrapper never clears `error_message`.

**Evidence** [period_closing_voucher.py L686–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L686-L691) `process_gl_and_closing_entries`; [period_closing_voucher.py L694–699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L694-L699) `process_cancellation`; [period_closing_voucher.py L702–713](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L702-L713) `run_and_record_failure`

**Tests cited** `TestPeriodClosingVoucher.test_closing_error_marks_voucher_failed_in_background_job`

---

<a id="e-acc-struct-203"></a>

### E-ACC-STRUCT-203 · Propose permitted closing dates

`permission` · trigger `api:erpnext.accounts.doctype.period_closing_voucher.period_closing_voucher.get_period_start_end_date` · applies to Period Closing Voucher · confidence high

A caller asking for the default dates of a closing voucher must have read permission on a provisional Period Closing Voucher for the requested company and fiscal year. The system returns two dates. The first is the day after the latest period end date among submitted closing vouchers of that company and fiscal year, or the fiscal year start when there is none. The second is always the fiscal year end.

**Refused when**

- Read denial on the voucher or requested company prevents date retrieval.

**Edge cases**

- When the fiscal year is already closed to its end, the proposed start is later than the proposed end.
- The processing status of the earlier voucher is ignored when proposing the start date.

**Evidence** [period_closing_voucher.py L723–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L723-L735) `get_period_start_end_date`; [period_closing_voucher.py L738–749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L738-L749) `get_previous_closed_period_in_current_year`

**Tests cited** `TestPeriodClosingVoucher.test_period_dates_need_read_permission`, `TestPeriodClosingVoucher.test_period_dates_need_permission_on_requested_company`

---

<a id="e-acc-struct-204"></a>

### E-ACC-STRUCT-204 · Guide the closing form

`defaulting` · trigger `client` · applies to Period Closing Voucher · confidence high

Default an empty transaction date to the browser date. Exclude processing documents from bulk cancellation. Limit closing selection to unfrozen company liability or equity ledgers. On fiscal year selection request dates for that company and fill both on response. For positive document status offer the company ledger filtered by key and dates with grouping blank, showing cancelled entries only at status 2. The closing account filter is an exact match of `freeze_account` with No, so an account whose value is blank is not offered.

**Conditions**

- The behaviour exists only in the browser form.

**Evidence** [period_closing_voucher.js L4–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.js#L4-L41) `<module>`; [period_closing_voucher.js L74–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.js#L74-L89) `<module>`

---

<a id="e-acc-struct-205"></a>

### E-ACC-STRUCT-205 · Confirm the variance before submission

`validation` · trigger `client` · applies to Period Closing Voucher · confidence high

Clear `stock_value_difference` before calling the stock discrepancy method. Only a `within_tolerance` response prompts with company-formatted balances, difference and percentage. Acceptance stores the signed difference and refusal clears the validation flag. Other responses leave the amount at zero for server validation.

**Conditions**

- The user is submitting a Period Closing Voucher from the form.

**Refused when**

- Declining the offered variance confirmation prevents submission.

**Evidence** [period_closing_voucher.js L43–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.js#L43-L72) `<module>`

---

<a id="e-acc-struct-206"></a>

### E-ACC-STRUCT-206 · Discard a processing request

`state` · trigger `on_discard` · applies to Process Period Closing Voucher · confidence high

Discarding a processing document writes Cancelled directly to its status. This handler makes no changes to the detail rows.

**Evidence** [process_period_closing_voucher.py L42–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L42-L43) `ProcessPeriodClosingVoucher.on_discard`

---

<a id="e-acc-struct-207"></a>

### E-ACC-STRUCT-207 · Reserve the parent voucher

`validation` · trigger `validate` · applies to Process Period Closing Voucher · confidence high

Every validation of a processing document first checks the parent closing voucher ([E-ACC-STRUCT-209](/kb/rules/e-acc-struct-2/#e-acc-struct-209)). It then looks, with a row lock, for another processing document with the same `parent_pcv` whose document status is not cancelled (2) and whose name differs; drafts count. If one exists the save is refused. Otherwise the status is set to Queued and both processing date tables are rebuilt from scratch, including on each revalidation.

**Conditions**

- The document is being saved or submitted.

**Refused when**

- The parent voucher fails the checks of [E-ACC-STRUCT-209](/kb/rules/e-acc-struct-2/#e-acc-struct-209).
- Another draft or submitted processing document exists for the same parent voucher; the message names the parent.

**Edge cases**

- A cancelled processing document does not block a new one.

**Evidence** [process_period_closing_voucher.py L45–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L45-L55) `ProcessPeriodClosingVoucher.validate`

**Tests cited** `TestProcessPeriodClosingVoucher.test_reject_duplicate_from_stale_transaction`, `TestProcessPeriodClosingVoucher.test_completed_processing_cannot_post_again`

---

<a id="e-acc-struct-208"></a>

### E-ACC-STRUCT-208 · Guard processing transitions

`validation` · trigger `called-by:start_pcv_processing,pause_pcv_processing,resume_pcv_processing,schedule_next_date,process_individual_date,summarize_and_post_ledger_entries` · applies to Process Period Closing Voucher · confidence high

Before any processing step or control action, the processing document must be submitted, otherwise the action is refused. If its status is not one of the statuses the caller accepts, the check returns false and the caller does nothing. If the status is accepted, the parent closing voucher is checked again ([E-ACC-STRUCT-209](/kb/rules/e-acc-struct-2/#e-acc-struct-209)) and the check returns true.

**Refused when**

- The processing document is not submitted.

**Edge cases**

- Because the parent is rechecked, once the parent has posted rows or has been cancelled every control with an accepted status, including pause, raises the parent's refusal instead of doing nothing.

**Evidence** [process_period_closing_voucher.py L57–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L57-L65) `ProcessPeriodClosingVoucher.validate_processing`

**Tests cited** `TestProcessPeriodClosingVoucher.test_completed_processing_cannot_post_again`, `TestProcessPeriodClosingVoucher.test_processing_requires_submitted_vouchers`

---

<a id="e-acc-struct-209"></a>

### E-ACC-STRUCT-209 · Prevent duplicate posting

`validation` · trigger `validate,called-by:validate_processing` · applies to Process Period Closing Voucher · confidence high

Load the linked closing voucher and require submitted status. Reject a Completed ledger status, any uncancelled general ledger entry for that voucher type and key, or any linked closing balance. Failed status alone does not establish prior posting.

**Conditions**

- Load the linked closing voucher and require submitted status.
- Reject a Completed ledger status, any uncancelled general ledger entry for that voucher type and key, or any linked closing balance.

**Steps**

1. Load the linked closing voucher and require submitted status.
2. Reject a Completed ledger status, any uncancelled general ledger entry for that voucher type and key, or any linked closing balance.
3. Failed status alone does not establish prior posting.

**Refused when**

- An unsubmitted parent must be submitted before processing.
- Any completion marker, active entry or snapshot causes refusal as already processed.

**Evidence** [process_period_closing_voucher.py L67–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L67-L79) `ProcessPeriodClosingVoucher.validate_parent_pcv`

**Tests cited** `TestProcessPeriodClosingVoucher.test_reject_processing_closed_period`, `TestProcessPeriodClosingVoucher.test_completed_processing_cannot_post_again`, `TestProcessPeriodClosingVoucher.test_processing_requires_submitted_vouchers`

---

<a id="e-acc-struct-210"></a>

### E-ACC-STRUCT-210 · Build ordinary daily work

`defaulting` · trigger `validate` · applies to Process Period Closing Voucher, Process Period Closing Voucher Detail · confidence high

Populate ordinary dates before opening dates. Replace `normal_balances` and iterate from the parent's start through end inclusive by calendar day. Append Queued Profit and Loss then Queued Balance Sheet rows per day. Reversed ranges yield no dates.

**Conditions**

- Populate ordinary dates before opening dates.

**Steps**

1. Populate ordinary dates before opening dates.
2. Replace `normal_balances` and iterate from the parent's start through end inclusive by calendar day.
3. Append Queued Profit and Loss then Queued Balance Sheet rows per day.
4. Reversed ranges yield no dates.

**Formula**

Ordinary rows equal twice the inclusive day count.

**Evidence** [process_period_closing_voucher.py L81–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L81-L83) `ProcessPeriodClosingVoucher.populate_processing_tables`; [process_period_closing_voucher.py L85–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L85-L86) `ProcessPeriodClosingVoucher.get_dates`; [process_period_closing_voucher.py L88–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L88-L100) `ProcessPeriodClosingVoucher.generate_pcv_dates`

**Tests cited** `TestProcessPeriodClosingVoucher.test_opening_balance_double_counting`

---

<a id="e-acc-struct-211"></a>

### E-ACC-STRUCT-211 · Build opening work only once

`defaulting` · trigger `validate` · applies to Process Period Closing Voucher, Process Period Closing Voucher Detail · confidence high

Opening balance work is queued only when the parent is the company's first submitted closing voucher by period end date, or when the company has no submitted one. The table `z_opening_balances` is cleared first. The system then takes the earliest and latest posting dates of all general ledger entries, with no filter on company, opening flag or cancellation, and appends one Queued Balance Sheet row for every calendar day from the first to the last inclusive.

**Conditions**

- The parent passes `is_first_period_closing_voucher`; otherwise the opening table stays empty.

**Edge cases**

- The range can extend beyond the closing period in both directions.
- When the ledger holds no entry at all, both dates are missing, the date conversion substitutes the current date and time, and one row dated today is queued.

**Porting notes**

- A long global posting history creates work even for dates irrelevant to the company.

**Evidence** [process_period_closing_voucher.py L102–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L102-L116) `ProcessPeriodClosingVoucher.generate_opening_balances_dates`; [process_period_closing_voucher.py L85–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L85-L86) `ProcessPeriodClosingVoucher.get_dates`; [period_closing_voucher.py L652–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L652-L661) `PeriodClosingVoucher.is_first_period_closing_voucher`; [data.py L151–166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L151-L166) `get_datetime`

**Tests cited** `TestProcessPeriodClosingVoucher.test_opening_balance_double_counting`

---

<a id="e-acc-struct-212"></a>

### E-ACC-STRUCT-212 · Start a closing process

`permission` · trigger `api:erpnext.accounts.doctype.process_period_closing_voucher.process_period_closing_voucher.start_pcv_processing,on_submit,client,called-by:resume_pcv_processing` · applies to Process Period Closing Voucher · confidence high

Processing starts when a processing document is submitted, when a user presses Start on a Queued document, and when a paused run is resumed. The POST method `start_pcv_processing` first requires write permission on the document and only then reads its status. It initializes the date jobs when the document is submitted, has status Queued or Running and its parent passes the checks. For any other status it does nothing.

**Refused when**

- The caller has no write permission on the processing document.
- The document is not submitted ([E-ACC-STRUCT-208](/kb/rules/e-acc-struct-2/#e-acc-struct-208)).
- The parent voucher is not submitted or has already been processed ([E-ACC-STRUCT-209](/kb/rules/e-acc-struct-2/#e-acc-struct-209)).

**Edge cases**

- The submitting user therefore needs write permission for submission to succeed.

**Evidence** [process_period_closing_voucher.py L169–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L169-L177) `start_pcv_processing`; [process_period_closing_voucher.py L118–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L118-L119) `ProcessPeriodClosingVoucher.on_submit`; [process_period_closing_voucher.py L57–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L57-L65) `ProcessPeriodClosingVoucher.validate_processing`; [process_period_closing_voucher.js L5–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.js#L5-L14) `<module>`; [process_period_closing_voucher.py L228–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L228-L235) `resume_pcv_processing`

**Tests cited** `TestProcessPeriodClosingVoucher.test_start_waits_for_running_dates_and_summary`, `TestProcessPeriodClosingVoucher.test_processing_requires_submitted_vouchers`

---

<a id="e-acc-struct-213"></a>

### E-ACC-STRUCT-213 · Claim the initial date jobs

`automation` · trigger `called-by:initialize_parallel_threads` · applies to Process Period Closing Voucher, Process Period Closing Voucher Detail · confidence high

Initialization sets the processing document to Running and then claims at most 4 date rows that are Queued, ordered by table name (so `normal_balances` comes before the opening rows), row position and processing date, locking them and skipping rows locked elsewhere. When rows are claimed and the scheduler is active, each is marked Running and a long-queue job is queued after commit with the document, row, date, report type and table name; the transaction is then committed except in tests. When rows are claimed but the scheduler is inactive, nothing is queued, nothing is committed by this step and the rows stay Queued. When no row can be claimed, the next-date step runs instead.

**Conditions**

- The caller has passed the checks of [E-ACC-STRUCT-212](/kb/rules/e-acc-struct-2/#e-acc-struct-212).

**Settings**

- Accounts Settings `pcv_job_timeout` gives each job's timeout in seconds; when it is empty or zero, 3600 is used.

**Edge cases**

- With an inactive scheduler the document remains Running with no jobs; the Start button is offered only for Queued documents, so the user has to pause and resume.
- Calling start again on a Running document claims up to 4 more rows, so more than 4 jobs can then be in flight.

**Porting notes**

- An index on the detail table over parent, status, table name, row position and processing date supports the claim.
- The commit happens inside the submission of the processing document, which is itself created and submitted while the closing voucher is being submitted; the earlier writes of that submission become permanent at this point.

**Evidence** [process_period_closing_voucher.py L125–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L125-L166) `initialize_parallel_threads`; [process_period_closing_voucher_detail.py L29–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher_detail/process_period_closing_voucher_detail.py#L29-L33) `on_doctype_update`; [period_closing_voucher.py L334–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L334-L340) `PeriodClosingVoucher.on_submit`; [process_period_closing_voucher.js L5–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.js#L5-L6) `<module>`

**Tests cited** `TestProcessPeriodClosingVoucher.test_start_waits_for_running_dates_and_summary`

---

<a id="e-acc-struct-214"></a>

### E-ACC-STRUCT-214 · Pause active work

`state` · trigger `api:erpnext.accounts.doctype.process_period_closing_voucher.process_period_closing_voucher.pause_pcv_processing` · applies to Process Period Closing Voucher, Process Period Closing Voucher Detail · confidence high

On POST require write permission and a submitted Running request passing parent validation. Otherwise an ineligible submitted state returns unchanged. Mark the parent Paused and bulk change only Queued and Running details to Paused, retaining completed results.

**Conditions**

- The caller has write permission.
- The process is submitted and Running.

**Steps**

1. On POST require write permission and a submitted Running request passing parent validation.
2. Otherwise an ineligible submitted state returns unchanged.
3. Mark the parent Paused and bulk change only Queued and Running details to Paused, retaining completed results.

**Refused when**

- A caller without write access cannot pause.

**Edge cases**

- Otherwise an ineligible submitted state returns unchanged.

**Porting notes**

- Already executing workers have no final status recheck here.

**Evidence** [process_period_closing_voucher.py L180–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L180-L196) `pause_pcv_processing`

**Tests cited** `TestProcessPeriodClosingVoucher.test_processing_requires_submitted_vouchers`, `TestProcessPeriodClosingVoucher.test_completed_processing_cannot_post_again`

---

<a id="e-acc-struct-215"></a>

### E-ACC-STRUCT-215 · Cancel unfinished work

`state` · trigger `api:erpnext.accounts.doctype.process_period_closing_voucher.process_period_closing_voucher.cancel_pcv_processing,on_cancel` · applies to Process Period Closing Voucher, Process Period Closing Voucher Detail · confidence high

Cancelling a processing document calls the POST method `cancel_pcv_processing`. The caller needs cancel permission, and the stored document status must already be cancelled (2). The document's status becomes Cancelled, and every detail row of it that is Queued, Running or Paused becomes Cancelled. Completed rows are kept. No ledger row, closing balance or parent voucher field is changed.

**Refused when**

- The caller has no cancel permission on the processing document.
- The stored document is not in cancelled state; the user is told to cancel the document to stop processing.

**Edge cases**

- Cancellation of the parent closing voucher reaches this through the cancellation of each submitted processing document ([E-ACC-STRUCT-189](/kb/rules/e-acc-struct-2/#e-acc-struct-189)).
- A date job already running is not stopped and may still write its row as Completed ([E-ACC-STRUCT-220](/kb/rules/e-acc-struct-2/#e-acc-struct-220)).

**Evidence** [process_period_closing_voucher.py L199–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L199-L214) `cancel_pcv_processing`; [process_period_closing_voucher.py L121–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L121-L122) `ProcessPeriodClosingVoucher.on_cancel`

**Tests cited** `TestProcessPeriodClosingVoucher.test_processing_requires_submitted_vouchers`

---

<a id="e-acc-struct-216"></a>

### E-ACC-STRUCT-216 · Resume or unstick processing

`state` · trigger `api:erpnext.accounts.doctype.process_period_closing_voucher.process_period_closing_voucher.resume_pcv_processing` · applies to Process Period Closing Voucher, Process Period Closing Voucher Detail · confidence high

On POST require write access. Accept submitted Paused or Running requests with a valid parent and ignore other submitted states. Set Running, change paused details back to Queued and invoke start if any existed. Otherwise schedule the next date directly.

**Conditions**

- The caller has write permission.
- The process is submitted and Paused or Running.

**Refused when**

- Missing write access prevents resumption.

**Edge cases**

- Otherwise schedule the next date directly.

**Evidence** [process_period_closing_voucher.py L217–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L217-L238) `resume_pcv_processing`

**Tests cited** `TestProcessPeriodClosingVoucher.test_processing_requires_submitted_vouchers`, `TestProcessPeriodClosingVoucher.test_completed_processing_cannot_post_again`

---

<a id="e-acc-struct-217"></a>

### E-ACC-STRUCT-217 · Claim a follow-on date

`automation` · trigger `api:erpnext.accounts.doctype.process_period_closing_voucher.process_period_closing_voucher.schedule_next_date` · applies to Process Period Closing Voucher, Process Period Closing Voucher Detail · confidence medium

On POST require write access and successful processing validation for Running. Select the first Queued detail for this parent by parent field, index and date with a skip-locked update lock. With an active scheduler mark it Running, commit outside tests and enqueue an asynchronous long date job after commit with the detail identifiers and classification. With an inactive scheduler leave the selected row queued. When no queued row is available the method instead checks whether every row is complete and queues the summary step ([E-ACC-STRUCT-218](/kb/rules/e-acc-struct-2/#e-acc-struct-218)).

**Conditions**

- The caller has write permission.
- The process is submitted and Running.
- A Queued detail row can be locked.

**Settings**

- Accounts Settings `pcv_job_timeout` defaults to 3600 seconds for a falsy value.

**Refused when**

- Missing write access prevents claiming work.

**Porting notes**

- A crash between status commit and queue registration can leave a running row without work.

**Open questions**

- What automatically recovers a row committed as Running before registration if the worker dies during that interval?

**Evidence** [process_period_closing_voucher.py L306–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L306-L348) `schedule_next_date`

**Tests cited** `TestProcessPeriodClosingVoucher.test_start_waits_for_running_dates_and_summary`, `TestProcessPeriodClosingVoucher.test_processing_requires_submitted_vouchers`

---

<a id="e-acc-struct-218"></a>

### E-ACC-STRUCT-218 · Wait for both sets of dates

`automation` · trigger `called-by:process_individual_date,initialize_parallel_threads,resume_pcv_processing` · applies to Process Period Closing Voucher, Process Period Closing Voucher Detail · confidence high

When the next-date step finds no Queued detail row that it can lock, it counts all detail rows of the processing document and those that are Completed. Only when the two counts are equal (including both zero) and no job named `summarize_` followed by the document name is running, it queues the summary and posting job on the long queue, to start after commit, under that job name. Otherwise it does nothing. Unlike the date jobs, this branch does not check whether the scheduler is active.

**Conditions**

- The document is submitted, Running and its parent passes validation.

**Settings**

- Accounts Settings `pcv_job_timeout` gives the job timeout; an empty or zero value means 3600 seconds.

**Refused when**

- The caller has no write permission on the processing document.

**Edge cases**

- Any detail row left Running, Paused or Cancelled prevents the summary.
- The running-job test cannot see a job that is still waiting for the commit, so two summary jobs can be queued; the summary job serializes them ([E-ACC-STRUCT-228](/kb/rules/e-acc-struct-2/#e-acc-struct-228)).

**Evidence** [process_period_closing_voucher.py L309–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L309-L316) `schedule_next_date`; [process_period_closing_voucher.py L349–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L349-L376) `schedule_next_date`; [process_payment_reconciliation.py L127–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L127-L128) `is_job_running`

**Tests cited** `TestProcessPeriodClosingVoucher.test_start_waits_for_running_dates_and_summary`

---

<a id="e-acc-struct-219"></a>

### E-ACC-STRUCT-219 · Aggregate one report and date

`calculation` · trigger `called-by:process_individual_date` · applies to Process Period Closing Voucher, Process Period Closing Voucher Detail · confidence high

A date job does its work only when the processing document is submitted, Running and its parent passes validation, and the named detail row is still Running; otherwise it ends without changes. It selects all accounts of the parent's company with the row's report type (group and disabled accounts included) and sums the uncancelled ledger entries of that company on exactly that date for those accounts, leaving out entries of Period Closing Vouchers. Rows from the table `z_opening_balances` count only entries with `is_opening` Yes, all other rows only entries with `is_opening` No. The sums of debit and credit in company and account currency are grouped by account and by every dimension, with the account currency returned beside them.

**Refused when**

- The processing document is not submitted ([E-ACC-STRUCT-208](/kb/rules/e-acc-struct-2/#e-acc-struct-208)).

**Edge cases**

- A parent that is no longer submitted or already processed makes the job raise that refusal ([E-ACC-STRUCT-209](/kb/rules/e-acc-struct-2/#e-acc-struct-209)).

**Porting notes**

- Currency is selected without being a grouping column. The query assumes one currency per account.

**Formula**

Each grouped amount is the sum of the corresponding debit or credit in company or account currency.

**Evidence** [process_period_closing_voucher.py L596–645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L596-L645) `process_individual_date`; [process_period_closing_voucher.py L57–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L57-L65) `ProcessPeriodClosingVoucher.validate_processing`

**Tests cited** `TestProcessPeriodClosingVoucher.test_opening_balance_double_counting`, `TestProcessPeriodClosingVoucher.test_completed_processing_cannot_post_again`

---

<a id="e-acc-struct-220"></a>

### E-ACC-STRUCT-220 · Persist daily progress

`state` · trigger `called-by:process_individual_date` · applies to Process Period Closing Voucher, Process Period Closing Voucher Detail · confidence high

A date job stores its grouped result as JSON in the detail row field `closing_balance`, sets the row status to Completed, commits except in tests and only then calls `schedule_next_date` to queue further work. The two writes are not conditional on the current status. A pause or cancellation made while the job was summing is therefore overwritten with Completed for that row.

**Conditions**

- The job passed the checks of [E-ACC-STRUCT-219](/kb/rules/e-acc-struct-2/#e-acc-struct-219).

**Refused when**

- The job's user lacks write permission on the processing document when the next date is scheduled.

**Edge cases**

- A date with no entries stores an empty list and still completes.
- The follow-up call requires write permission of the job's user.

**Evidence** [process_period_closing_voucher.py L647–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L647-L666) `process_individual_date`; [process_period_closing_voucher.py L306–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L306-L311) `schedule_next_date`

**Tests cited** `TestProcessPeriodClosingVoucher.test_opening_balance_double_counting`, `TestProcessPeriodClosingVoucher.test_completed_processing_cannot_post_again`

---

<a id="e-acc-struct-221"></a>

### E-ACC-STRUCT-221 · Combine daily account totals

`calculation` · trigger `called-by:build_dimension_wise_balance_dict` · applies to Process Period Closing Voucher · confidence high

Build a tuple from cost centre, finance book, project then the configured dimension fields. For each tuple and account retain first currency and accumulate floating company and account debit and credit totals separately. In a separate balances entry accumulate both net balances across accounts.

**Steps**

1. Build a tuple from cost centre, finance book, project then the configured dimension fields.
2. For each tuple and account retain first currency and accumulate floating company and account debit and credit totals separately.
3. In a separate balances entry accumulate both net balances across accounts.

**Formula**

For each tuple the company and account nets independently sum debit less credit over input rows.

**Evidence** [process_period_closing_voucher.py L535–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L535-L542) `get_dimensions`; [process_period_closing_voucher.py L545–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L545-L546) `get_dimension_key`; [process_period_closing_voucher.py L549–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L549-L593) `build_dimension_wise_balance_dict`

**Tests cited** `TestProcessPeriodClosingVoucher.test_completed_processing_cannot_post_again`

---

<a id="e-acc-struct-222"></a>

### E-ACC-STRUCT-222 · Store both consolidated maps

`calculation` · trigger `called-by:summarize_and_post_ledger_entries` · applies to Process Period Closing Voucher, Process Period Closing Voucher Detail · confidence high

Before posting, the stored daily results are consolidated twice. Profit and Loss figures come from the rows of `normal_balances` whose report type is Profit and Loss. Balance Sheet figures come from the Balance Sheet rows of `normal_balances` followed by those of `z_opening_balances`. Each set is totalled by dimension combination and account, and saved as JSON in `p_l_closing_balance` and `bs_closing_balance` respectively. For storage only, each combination is turned into text by joining its values with commas; posting and snapshot building use the unconverted totals in memory.

**Conditions**

- The summary job passed its status check.

**Edge cases**

- A missing dimension value is written as the text None in the stored key.
- Two combinations whose values join to the same text overwrite one another in the stored copy only.

**Formula**

Each stored map aggregates all matching daily rows by tuple and account.

**Evidence** [process_period_closing_voucher.py L379–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L379-L390) `make_dict_json_compliant`; [process_period_closing_voucher.py L393–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L393-L399) `get_consolidated_gles`; [process_period_closing_voucher.py L402–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L402-L416) `get_gl_entries`; [process_period_closing_voucher.py L434–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L434-L450) `calculate_balance_sheet_balance`

**Tests cited** `TestProcessPeriodClosingVoucher.test_completed_processing_cannot_post_again`

---

<a id="e-acc-struct-223"></a>

### E-ACC-STRUCT-223 · Select parallel closing rows

`posting` · trigger `called-by:get_gl_entries` · applies to Process Period Closing Voucher · confidence medium

In the parallel path, each Profit and Loss dimension combination yields a reversal row for every account whose company-currency debit less credit is nonzero. The balances accumulator has no debit or credit fields, so it never yields a reversal. Every combination then yields one destination-account row, whatever its net, even when no account qualified. Reversal rows and destination rows are returned as two separate lists.

**Edge cases**

- An account with a zero company net but a nonzero account-currency net is not reversed here, although the legacy controller does reverse it ([E-ACC-STRUCT-193](/kb/rules/e-acc-struct-2/#e-acc-struct-193)).
- The test is made on the unrounded floating value.
- A combination whose accounts net to zero produces a zero destination row; see [E-ACC-STRUCT-450](/kb/rules/e-acc-struct-4/#e-acc-struct-450) for the case where that is the only row.

**Formula**

The selection test is floating company debit minus floating company credit unequal to zero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Income reversal or closing loss | Expense reversal or closing profit | Company net controls selection | The linked closing voucher controls reversal. |

**Evidence** [process_period_closing_voucher.py L418–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L418-L431) `get_gl_entries`; [process_period_closing_voucher.py L549–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L549-L593) `build_dimension_wise_balance_dict`

**Tests cited** `TestProcessPeriodClosingVoucher.test_completed_processing_cannot_post_again`

---

<a id="e-acc-struct-224"></a>

### E-ACC-STRUCT-224 · Construct daily controller reversals

`posting` · trigger `called-by:get_gl_entries` · applies to Process Period Closing Voucher · confidence high

Net the account's debits less credits separately in account and company currency. A negative net becomes an absolute debit and a positive net an absolute credit, otherwise use zero. Set parent voucher identity, period end, original account and currency, company, fiscal year and remarks. Mark closing and nonopening and copy the dimensions positionally.

**Steps**

1. Net the account's debits less credits separately in account and company currency.
2. A negative net becomes an absolute debit and a positive net an absolute credit, otherwise use zero.
3. Set parent voucher identity, period end, original account and currency, company, fiscal year and remarks.
4. Mark closing and nonopening and copy the dimensions positionally.

**Formula**

Each reversal's debit minus credit is the negative of the original net in that currency.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Net credit account | Net debit account | Absolute amounts per currency | Parent cancellation reverses the GL rows. |

**Evidence** [process_period_closing_voucher.py L246–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L246-L275) `get_gle_for_pl_account`; [process_period_closing_voucher.py L241–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L241-L243) `update_default_dimensions`

**Tests cited** `TestProcessPeriodClosingVoucher.test_completed_processing_cannot_post_again`

---

<a id="e-acc-struct-225"></a>

### E-ACC-STRUCT-225 · Construct the parallel destination row

`posting` · trigger `called-by:get_gl_entries` · applies to Process Period Closing Voucher · confidence high

Use the closing ledger and its stored currency at the parent end date. For a positive tuple company net debit that amount, for a negative net credit its magnitude, and otherwise leave both zero. Copy both amounts to account currency. Use parent company, reference, fiscal year, remarks, nonopening and closing markers and positional dimensions.

**Steps**

1. Use the closing ledger and its stored currency at the parent end date.
2. For a positive tuple company net debit that amount, for a negative net credit its magnitude, and otherwise leave both zero.
3. Copy both amounts to account currency.
4. Use parent company, reference, fiscal year, remarks, nonopening and closing markers and positional dimensions.

**Formula**

Destination debit less credit equals tuple company balance.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Closing ledger on loss | Closing ledger on profit | Absolute company net in both currencies | Parent cancellation reverses both sides. |

**Evidence** [process_period_closing_voucher.py L278–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L278-L303) `get_gle_for_closing_account`; [process_period_closing_voucher.py L241–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L241-L243) `update_default_dimensions`

**Tests cited** `TestProcessPeriodClosingVoucher.test_completed_processing_cannot_post_again`

---

<a id="e-acc-struct-226"></a>

### E-ACC-STRUCT-226 · Construct both income snapshot components

`calculation` · trigger `called-by:summarize_and_post_ledger_entries` · applies to Process Period Closing Voucher · confidence high

Deep copy the reversal rows and append one opposite per original, swapping debit and credit in both currencies, clearing the closing flag on the opposite and adding the parent reference. Separately copy destination rows and add the parent reference without clearing their flag.

**Conditions**

- Separately copy destination rows and add the parent reference without clearing their flag.

**Formula**

The income component contains two rows per reversal plus one per destination.

**Evidence** [process_period_closing_voucher.py L453–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L453-L466) `get_p_l_closing_entries`; [process_period_closing_voucher.py L479–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L479-L483) `get_closing_account_closing_entry`

**Tests cited** `TestProcessPeriodClosingVoucher.test_completed_processing_cannot_post_again`

---

<a id="e-acc-struct-227"></a>

### E-ACC-STRUCT-227 · Construct asset and liability snapshots

`calculation` · trigger `called-by:get_bs_closing_entries` · applies to Process Period Closing Voucher · confidence high

For every Balance Sheet tuple skip balances and accounts netting to zero in both currencies. Keep original floating side totals, account, currency, company and dimensions with the parent's closing date and key. Clear the closing marker.

**Conditions**

- For every Balance Sheet tuple skip balances and accounts netting to zero in both currencies.

**Steps**

1. For every Balance Sheet tuple skip balances and accounts netting to zero in both currencies.
2. Keep original floating side totals, account, currency, company and dimensions with the parent's closing date and key.
3. Clear the closing marker.

**Formula**

Carry gross debit and credit amounts when at least one currency has a nonzero net.

**Evidence** [process_period_closing_voucher.py L469–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L469-L476) `get_bs_closing_entries`; [process_period_closing_voucher.py L515–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L515-L532) `get_closing_entry`; [period_closing_voucher.py L752–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L752-L756) `has_balance`

**Tests cited** `TestProcessPeriodClosingVoucher.test_completed_processing_cannot_post_again`

---

<a id="e-acc-struct-228"></a>

### E-ACC-STRUCT-228 · Serialize summary posting

`state` · trigger `called-by:summarize_and_post_ledger_entries` · applies to Process Period Closing Voucher · confidence high

The summary job first locks the processing document and continues only when it is submitted, Running and its parent passes validation. It posts the reversal rows followed by the destination rows to the general ledger without merging, skipping the posting when there are no rows. It then totals the balance sheet figures and writes the closing balance records from the Profit and Loss rows, the balance sheet totals and the destination rows together, dated at the parent's period end. Finally it sets the parent's `gle_processing_status` to Completed and then the processing document's status to Completed.

**Refused when**

- The processing document is not submitted, or the parent is not submitted or already processed ([E-ACC-STRUCT-208](/kb/rules/e-acc-struct-2/#e-acc-struct-208) and [E-ACC-STRUCT-209](/kb/rules/e-acc-struct-2/#e-acc-struct-209)).
- The general ledger posting refuses the batch ([E-ACC-STRUCT-448](/kb/rules/e-acc-struct-4/#e-acc-struct-448) and [E-ACC-STRUCT-450](/kb/rules/e-acc-struct-4/#e-acc-struct-450)).

**Edge cases**

- The closing balance records are written even when nothing was posted.

**Porting notes**

- The row lock lets a second queued summary job see the Completed status and stop.
- The job records no failure status of its own ([E-ACC-STRUCT-451](/kb/rules/e-acc-struct-4/#e-acc-struct-451)).

**Evidence** [process_period_closing_voucher.py L486–512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L486-L512) `summarize_and_post_ledger_entries`

**Tests cited** `TestProcessPeriodClosingVoucher.test_completed_processing_cannot_post_again`, `TestProcessPeriodClosingVoucher.test_start_waits_for_running_dates_and_summary`

---

<a id="e-acc-struct-229"></a>

### E-ACC-STRUCT-229 · Present closing progress

`calculation` · trigger `client` · applies to Process Period Closing Voucher, Process Period Closing Voucher Detail · confidence high

Only submitted requests offer Start for Queued, Pause for Running or Resume for Paused. Alert and reload on a successful control call. Display completed progress across both tables without a zero denominator guard. List filters use exact status with blue for Queued, orange for Running, gray for Paused, green for Completed and red for Cancelled.

**Conditions**

- The progress and control buttons exist only in the browser.

**Formula**

Progress equals 100 times completed rows across both tables divided by all rows across both tables.

**Evidence** [process_period_closing_voucher.js L4–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.js#L4-L71) `<module>`; [process_period_closing_voucher_list.js L5–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher_list.js#L5-L21) `<module>`

---

<a id="e-acc-struct-230"></a>

### E-ACC-STRUCT-230 · Resolve configured repost types

`defaulting` · trigger `called-by:RepostAccountingLedger.__init__,validate_docs_for_voucher_types,make_dimension_in_accounting_doctypes` · applies to Repost Accounting Ledger, Repost Allowed Types · confidence high

The set of repostable document types is the distinct `document_type` values of all Repost Allowed Types rows. A repost document reads it when it is constructed. When a caller asks for child documents as well and the set is not empty, the child table types of every listed type are appended, without removing repeats. Child types are not asked for by the repost document itself; they are used when making dimension fields editable after submission.

**Settings**

- Repost Allowed Types `document_type`, maintained in Accounts Settings, defines the set; installation adds the types declared in the `repost_allowed_doctypes` hook.

**Edge cases**

- The default set declared by this application is Sales Invoice, Purchase Invoice, Journal Entry, Payment Entry and Purchase Receipt.

**Evidence** [repost_accounting_ledger.py L44–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L44-L46) `RepostAccountingLedger.__init__`; [repost_accounting_ledger.py L443–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L443-L457) `get_allowed_types_from_settings`; [repost_accounting_ledger.py L460–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L460-L467) `get_child_docs`; [hooks.py L804–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L804-L810) `<module>`; [install.py L83–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L83-L87) `setup_repost_defaults`; [accounting_dimension.py L147–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L147-L165) `make_dimension_in_accounting_doctypes`

**Tests cited** `TestRepostAccountingLedger.test_01_basic_functions`

---

<a id="e-acc-struct-231"></a>

### E-ACC-STRUCT-231 · Bound the batch

`validation` · trigger `validate` · applies to Repost Accounting Ledger · confidence high

A repost document must list at least one voucher and at most 50. Validation checks, in this order: the list is not empty, it has no more than 50 rows, every voucher type is allowed, no voucher is listed twice and every listed voucher is submitted. After these it checks closed periods and deferred accounting ([E-ACC-STRUCT-235](/kb/rules/e-acc-struct-2/#e-acc-struct-235) and [E-ACC-STRUCT-236](/kb/rules/e-acc-struct-2/#e-acc-struct-236)). A repost created automatically after a submitted voucher is edited goes through the same validation; it is inserted and submitted ignoring permissions, with one row for that voucher.

**Refused when**

- The list is empty; the user is asked to add a voucher.
- The list has more than 50 rows; the user is told to split it into several documents.

**Edge cases**

- Exactly 50 rows are accepted.

**Evidence** [repost_accounting_ledger.py L48–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L48-L50) `RepostAccountingLedger.validate`; [repost_accounting_ledger.py L90–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L90-L104) `RepostAccountingLedger.validate_vouchers`; [repost_accounting_ledger.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L15-L15) `<module>`; [accounts_controller.py L3616–3622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3616-L3622) `AccountsController.repost_accounting_entries`

**Tests cited** `TestRepostAccountingLedger.test_07_voucher_validations`, `TestRepostAccountingLedger.test_08_voucher_count_limit`

---

<a id="e-acc-struct-232"></a>

### E-ACC-STRUCT-232 · Check the configured allowlist

`validation` · trigger `validate,called-by:validate_for_repost` · applies to Repost Accounting Ledger, Repost Allowed Types · confidence high

Every distinct voucher type in the request must be in the configured repostable set, which is read afresh for this check. Any type outside it causes refusal. The same check is made with the voucher's own type by Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry before they create an automatic repost after a post-submission edit.

**Settings**

- Accounts Settings allowed types determine eligibility.

**Refused when**

- One or more voucher types are not allowed; the message lists them and says to add them to the allowed table in Accounts Settings.

**Edge cases**

- With an empty configured set every voucher type is refused.

**Evidence** [repost_accounting_ledger.py L500–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L500-L515) `validate_docs_for_voucher_types`; [sales_invoice.py L479–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L479-L484) `SalesInvoice.validate_for_repost`; [purchase_invoice.py L971–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L971-L976) `PurchaseInvoice.validate_for_repost`; [payment_entry.py L283–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L283-L285) `PaymentEntry.validate_for_repost`; [journal_entry.py L193–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L193-L195) `JournalEntry.validate_for_repost`

**Tests cited** `TestRepostAccountingLedger.test_01_basic_functions`, `TestRepostAccountingLedger.test_07_voucher_validations`

---

<a id="e-acc-struct-233"></a>

### E-ACC-STRUCT-233 · Refuse duplicate voucher pairs

`validation` · trigger `validate` · applies to Repost Accounting Ledger, Repost Accounting Ledger Items · confidence high

Compare the number of type and voucher key pairs with the size of their set. The same key on different types is distinct.

**Conditions**

- The pairs of voucher type and key must all be distinct.

**Refused when**

- Any repeated pair requires removing duplicates before reposting.

**Evidence** [repost_accounting_ledger.py L106–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L106-L110) `RepostAccountingLedger.validate_no_duplicate_vouchers`

**Tests cited** `TestRepostAccountingLedger.test_07_voucher_validations`

---

<a id="e-acc-struct-234"></a>

### E-ACC-STRUCT-234 · Require submitted originals

`validation` · trigger `validate` · applies to Repost Accounting Ledger, Repost Accounting Ledger Items · confidence high

Group voucher numbers by type. Query each type for those keys with document status other than 1 and concatenate all matches. This search alone does not detect absent keys or check company.

**Conditions**

- Every returned voucher must have document status 1.

**Steps**

1. Group voucher numbers by type.
2. Query each type for those keys with document status other than 1 and concatenate all matches.
3. This search alone does not detect absent keys or check company.

**Refused when**

- Any draft or cancelled matches are listed as unsubmitted and prevent validation.

**Evidence** [repost_accounting_ledger.py L112–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L112-L133) `RepostAccountingLedger.validate_vouchers_are_submitted`

**Tests cited** `TestRepostAccountingLedger.test_07_voucher_validations`

---

<a id="e-acc-struct-235"></a>

### E-ACC-STRUCT-235 · Recheck closed periods by type

`validation` · trigger `validate` · applies to Repost Accounting Ledger · confidence high

During validation and again when the background worker starts, the system finds the latest period end date among submitted closing vouchers of the request's company. When there is none the check is skipped. Otherwise, for each configured voucher type present in the request, it looks only at the latest posting date among the listed vouchers of that type and refuses when that date is on or before the closing end. So a request that mixes, within one type, a voucher inside the closed period with a later voucher passes this check.

**Conditions**

- The request has at least one voucher row.

**Refused when**

- The latest posting date of some voucher type falls within a closed period.

**Edge cases**

- A request without a company finds no closing voucher when vouchers all carry one, so the check is skipped.
- A voucher type whose listed documents no longer exist makes the lookup of its first result fail with a system error.
- A voucher that slips through is still refused when its new ledger rows are posted ([E-ACC-STRUCT-406](/kb/rules/e-acc-struct-4/#e-acc-struct-406)), and is recorded as Failed.

**Porting notes**

- A faithful port must decide whether to keep the latest-date-only test; checking every voucher would be stricter than the original.

**Evidence** [repost_accounting_ledger.py L52–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L52-L56) `RepostAccountingLedger.validate_repost_preconditions`; [repost_accounting_ledger.py L63–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L63-L88) `RepostAccountingLedger.validate_for_closed_fiscal_year`; [repost_accounting_ledger.py L301–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L301-L301) `repost`

**Tests cited** `TestRepostAccountingLedger.test_04_pcv_validation`, `TestRepostAccountingLedger.test_14_period_closed_after_the_repost_was_started`

---

<a id="e-acc-struct-236"></a>

### E-ACC-STRUCT-236 · Exclude deferred invoices

`validation` · trigger `validate` · applies to Repost Accounting Ledger · confidence high

During validation and again when the background worker starts, the system checks the listed Sales Invoices for submitted item rows with `enable_deferred_revenue` and the listed Purchase Invoices for submitted item rows with `enable_deferred_expense`. Any match refuses the whole request, listing the parent documents (purchases first, one entry per matching item row). Other voucher types are not examined.

**Refused when**

- At least one listed invoice has an item with deferred revenue or deferred expense enabled.

**Edge cases**

- Payment Entry and Journal Entry pass their own name as a sales invoice name when they request an automatic repost, which normally matches nothing.

**Porting notes**

- The two results are concatenated; the side that was not queried defaults to an empty tuple while a queried side has whatever collection type the database layer returns, so a port should concatenate like types.

**Evidence** [repost_accounting_ledger.py L58–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L58-L61) `RepostAccountingLedger.validate_for_deferred_accounting`; [repost_accounting_ledger.py L470–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L470-L497) `validate_docs_for_deferred_accounting`; [repost_accounting_ledger.py L52–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L52-L56) `RepostAccountingLedger.validate_repost_preconditions`; [repost_accounting_ledger.py L301–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L301-L301) `repost`; [payment_entry.py L283–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L283-L285) `PaymentEntry.validate_for_repost`; [journal_entry.py L193–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L193-L195) `JournalEntry.validate_for_repost`

**Tests cited** `TestRepostAccountingLedger.test_02_deferred_accounting_valiations`

---

<a id="e-acc-struct-237"></a>

### E-ACC-STRUCT-237 · Build old and prospective ledger rows

`report` · trigger `called-by:generate_preview` · applies to Repost Accounting Ledger · confidence high

A preview sets the process flag `through_repost_accounting_ledger` and reads all uncancelled general ledger rows whose voucher number is in the request, grouped by voucher type and number and marked as old. Then, for each request row in order, it appends that voucher's old rows (if any) followed by the rows the voucher would now produce: `build_gl_map` for Payment Entry and Journal Entry, `get_gl_entries` with the inventory account map for Purchase Receipt, and `get_gl_entries` without arguments for every other type. Nothing is written.

**Conditions**

- The request has at least one voucher ([E-ACC-STRUCT-238](/kb/rules/e-acc-struct-2/#e-acc-struct-238)).

**Edge cases**

- The proposed rows are not passed through general ledger processing, so merging, cost centre distribution, offsetting and rounding that happen at posting time are not shown.
- Voucher document status is not checked and the deletion option does not change the preview.

**Evidence** [repost_accounting_ledger.py L138–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L138-L152) `RepostAccountingLedger.get_existing_ledger_entries`; [repost_accounting_ledger.py L154–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L154-L171) `RepostAccountingLedger.generate_preview_data`

---

<a id="e-acc-struct-238"></a>

### E-ACC-STRUCT-238 · Render a repost preview

`report` · trigger `api:erpnext.accounts.doctype.repost_accounting_ledger.repost_accounting_ledger.RepostAccountingLedger.generate_preview` · applies to Repost Accounting Ledger · confidence high

Without vouchers prompt for them and return nothing. Otherwise generate preview rows and, if present, obtain General Ledger columns for the request company including dimensions, mapping `gl_entry` to name. Render the preview template even when both columns and rows are empty.

**Conditions**

- At least one voucher row is present.

**Edge cases**

- Without vouchers prompt for them and return nothing.
- Otherwise generate preview rows and, if present, obtain General Ledger columns for the request company including dimensions, mapping `gl_entry` to name.

**Evidence** [repost_accounting_ledger.py L173–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L173-L198) `RepostAccountingLedger.generate_preview`

---

<a id="e-acc-struct-239"></a>

### E-ACC-STRUCT-239 · Protect a running repost

`state` · trigger `before_cancel,on_cancel,on_discard` · applies to Repost Accounting Ledger · confidence high

Before cancellation check for both a `scheduled_job` reference and an enqueued job whose identifier combines `repost_accounting_ledger`, a double colon and request name. A stale reference alone does not block. Cancellation and discard each write Cancelled without reversing processed vouchers.

**Conditions**

- Before cancellation check for both a `scheduled_job` reference and an enqueued job whose identifier combines `repost_accounting_ledger`, a double colon and request name.
- A stale reference alone does not block.
- Cancellation and discard each write Cancelled without reversing processed vouchers.

**Steps**

1. Before cancellation check for both a `scheduled_job` reference and an enqueued job whose identifier combines `repost_accounting_ledger`, a double colon and request name.
2. A stale reference alone does not block.
3. Cancellation and discard each write Cancelled without reversing processed vouchers.

**Refused when**

- A live referenced job blocks cancellation and reports background work in progress.

**Evidence** [repost_accounting_ledger.py L135–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L135-L136) `RepostAccountingLedger.on_discard`; [repost_accounting_ledger.py L203–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L203-L204) `RepostAccountingLedger.before_cancel`; [repost_accounting_ledger.py L206–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L206-L207) `RepostAccountingLedger.on_cancel`; [repost_accounting_ledger.py L209–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L209-L211) `RepostAccountingLedger._raise_error_if_reposting_in_progress`; [repost_accounting_ledger.py L242–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L242-L244) `_repost_job_id`

**Tests cited** `TestRepostAccountingLedger.test_09_status_lifecycle`, `TestRepostAccountingLedger.test_10_start_repost_guards`

---

<a id="e-acc-struct-240"></a>

### E-ACC-STRUCT-240 · Authorize submission and retries

`permission` · trigger `api:erpnext.accounts.doctype.repost_accounting_ledger.repost_accounting_ledger.RepostAccountingLedger.start_repost` · applies to Repost Accounting Ledger · confidence high

A repost is started by submitting the request and can be restarted by the POST method `start_repost`, offered as a button for submitted requests. The request must be submitted. Its status is then read under a row lock, and Completed or Cancelled refuses the start. Next, a still queued or started background job recorded for this request refuses it, and then the caller must have write permission. Requests that are Failed, Partially Reposted, Queued or In Progress with no live job can be restarted.

**Refused when**

- The request is not submitted.
- The status is Completed or Cancelled; the message names the status.
- A background job for this request is still queued or running.
- The caller has no write permission.

**Edge cases**

- The automatic repost after a voucher edit sets the `ignore_permissions` flag, so the permission check does not block the editing user.

**Evidence** [repost_accounting_ledger.py L200–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L200-L201) `RepostAccountingLedger.on_submit`; [repost_accounting_ledger.py L213–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L213-L227) `RepostAccountingLedger.start_repost`; [repost_accounting_ledger.py L209–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L209-L211) `RepostAccountingLedger._raise_error_if_reposting_in_progress`; [accounts_controller.py L3616–3622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3616-L3622) `AccountsController.repost_accounting_entries`; [repost_accounting_ledger.js L26–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.js#L26-L29) `<module>`

**Tests cited** `TestRepostAccountingLedger.test_10_start_repost_guards`, `TestRepostAccountingLedger.test_11_repost_job_is_tied_to_the_document`

---
