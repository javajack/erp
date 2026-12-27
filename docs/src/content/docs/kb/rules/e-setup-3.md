---
title: "E-SETUP: rules 264 to 388"
description: "Rule catalogue for Company, masters, authorisation and setup, part 3 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 5 for [Company, masters, authorisation and setup](/kb/setup-crm/e-setup/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-setup-264"></a>

### E-SETUP-264 · Names suffixed with the company abbreviation

`naming` · trigger `called-by:CostCenter.before_rename` · applies to Cost Center, Company · confidence high

The name is split at every occurrence of a space, hyphen, space. If the last part does not equal the company abbreviation, ignoring letter case, the abbreviation is appended with the same separator; otherwise the name is unchanged.

**Evidence** [company.py L955–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L955-L962) `get_name_with_abbr`; [cost_center.py L125–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L125-L129) `CostCenter.before_rename`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-265"></a>

### E-SETUP-265 · Country-specific company setup

`integration` · trigger `called-by:Company.on_update and the chart of accounts importer` · applies to Company · confidence high

The system calls the setup routine of the regional module named after the country, passing the company and false. A country without such a module (an import error) is silently ignored. Any other failure is logged and reported as a failure to set up the country defaults, which stops the operation.

**Refused when**

- The country setup routine fails for a reason other than a missing module.

**Evidence** [company.py L965–977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L965-L977) `install_country_fixtures`; [company.py L451–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L451-L453) `Company.on_update`

---

<a id="e-setup-266"></a>

### E-SETUP-266 · Current month sales total of a company

`calculation` · trigger `called-by:Sales Invoice on_submit and on_cancel, and the daily company sales job` · applies to Company, Sales Invoice · confidence high

The current month total is the sum of `base_grand_total`, in company currency, of submitted Sales Invoices of the company that are not opening entries and are dated from the first to the last day of the current month. No invoices give 0. The result is stored in `total_monthly_sales` without touching the modification time. Sales Invoice submit and cancel call it when Selling Settings `sales_update_frequency` is Each Transaction.

**Formula**

total_monthly_sales = sum(base_grand_total) for the current month

**Evidence** [company.py L980–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L980-L1015) `update_company_current_month_sales`; [sales_invoice.py L631–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L631-L632) `SalesInvoice.on_submit`; [sales_invoice.py L772–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L772-L773) `SalesInvoice.on_cancel`

**Tests cited** `TestCompany.test_opening_invoice_does_not_count_as_monthly_sales`

---

<a id="e-setup-267"></a>

### E-SETUP-267 · Monthly sales history of a company

`calculation` · trigger `scheduler:daily_maintenance` · applies to Company, Sales Invoice · confidence high

The monthly history sums `base_grand_total` by month and year of `posting_date` over all submitted, non-draft, non-opening Sales Invoices of the company, with no date limit, applying the running user's permissions. The result is stored as JSON in `sales_monthly_history`.

**Evidence** [company.py L1018–1027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1018-L1027) `update_company_monthly_sales`; [goal.py L35–50](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/goal.py#L35-L50) `get_monthly_results`

---

<a id="e-setup-268"></a>

### E-SETUP-268 · Cached annual transaction history

`automation` · trigger `called-by:daily company history job and the company timeline` · applies to Company · confidence high

The annual transaction counts of a company are recomputed and stored as JSON in `transactions_annual_history`. The change is committed immediately only when the caller asks for it and the system is not running tests. The company timeline asks for a recompute with an immediate commit when the stored history is missing or unreadable.

**Evidence** [company.py L1030–1036](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1030-L1036) `update_transactions_annual_history`; [company.py L1150–1165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1150-L1165) `get_timeline_data`

---

<a id="e-setup-269"></a>

### E-SETUP-269 · Daily refresh of company sales figures

`automation` · trigger `scheduler:daily_maintenance` · applies to Company · confidence high

The daily maintenance job lists the companies and, for each, refreshes the monthly sales history and the annual transaction history, and also the current month total when the refresh condition on the sales update frequency holds. All changes are committed at the end of the run.

**Evidence** [company.py L1039–1050](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1039-L1050) `cache_companies_monthly_sales_history`; [hooks.py L569–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L577) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-270"></a>

### E-SETUP-270 · When the scheduled job refreshes the month total

`automation` · trigger `called-by:cache_companies_monthly_sales_history` · applies to Company, Selling Settings · confidence high

With Selling Settings `sales_update_frequency` set to Daily the month total is refreshed on every run. With Monthly it is refreshed only when today is day 1 of the month. Any other value, including Each Transaction, skips it.

**Settings**

- Selling Settings `sales_update_frequency` chooses when the total is refreshed.

**Evidence** [company.py L1053–1059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1053-L1059) `_should_refresh_total_monthly_sales`

---

<a id="e-setup-271"></a>

### E-SETUP-271 · A company added from the tree goes through the normal save checks

`validation` · trigger `api:erpnext.setup.doctype.company.company.add_node` · applies to Company · confidence high

A company added from the company tree ([E-SETUP-194](/kb/rules/e-setup-2/#e-setup-194)) is inserted through the ordinary document save, so the company checks apply to it. In particular, a chosen parent company must have the group flag (`is_group`), and the insert is refused otherwise. The method returns nothing to the caller.

**Refused when**

- The chosen parent company is not a group company.

**Evidence** [company.py L1079–1092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1079-L1092) `add_node`; [company.py L711–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L711-L716) `Company.validate_parent_company`

---

<a id="e-setup-272"></a>

### E-SETUP-272 · Inputs ignored by the company tree listing

`report` · trigger `api:erpnext.setup.doctype.company.company.get_children` · applies to Company · confidence medium

The company tree listing ([E-SETUP-193](/kb/rules/e-setup-2/#e-setup-193)) accepts a company and a root flag but uses neither: only the requested parent decides which companies are returned. Because the listing applies the caller permissions, a user restricted to some companies sees only those, level by level.

**Edge cases**

- A permitted company whose parent is not permitted appears only when its parent is requested directly.

**Evidence** [company.py L1063–1075](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1063-L1075) `get_children`

---

<a id="e-setup-273"></a>

### E-SETUP-273 · Default accounts after a chart of accounts import

`automation` · trigger `called-by:chart of accounts import` · applies to Company, Chart of Accounts Importer · confidence high

After a chart of accounts is imported, the company receives as receivable and payable defaults a non-group account of type Receivable and Payable in the company default currency, and as provisional default a non-group account of type Service Received But Not Billed. These three values are written even if empty and even if a value was already there. The company is then saved, the default account step is run as for a new company, the cash account is linked to the cash mode of payment when one is set, the country fixtures are installed and the default tax templates are created.

**Steps**

1. Set the receivable, payable and provisional defaults and save the company.
2. Set the new-record flag and run the default account step.
3. Link the cash mode of payment when a default cash account exists.
4. Install country fixtures.
5. Create default tax templates through the role-restricted method.

**Refused when**

- The importing user has neither the System Manager nor the Accounts Manager role when the tax template method is reached.

**Evidence** [chart_of_accounts_importer.py L504–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L504-L541) `set_default_accounts`; [company.py L303–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L303-L306) `Company.create_default_tax_template`

---

<a id="e-setup-274"></a>

### E-SETUP-274 · Yearly activity counts for the company timeline

`calculation` · trigger `called-by:update_transactions_annual_history` · applies to Company, Quotation, Sales Order, Delivery Note, Sales Invoice, Issue, Project · confidence medium

Activity is counted over Quotations and Sales Orders by transaction date, Delivery Notes and Sales Invoices by posting date, and Issues and Projects by creation time, for the company, of any document status, dated after the date one year before today. Rows are grouped by that date value and each group is keyed by the timestamp of its calendar day.

**Edge cases**

- Issues and Projects are grouped by their full creation time, so several groups on one day map to the same key and only the last count of that day is kept.

**Evidence** [company.py L1095–1148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1095-L1148) `get_all_transactions_annual_history`; [data.py L377–381](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L377-L381) `get_timestamp`

---

<a id="e-setup-275"></a>

### E-SETUP-275 · Company dashboard timeline data

`report` · trigger `client: company dashboard heat map (framework timeline request)` · applies to Company · confidence high

The timeline reads the cached annual history of the company. If it is empty, has no opening brace or cannot be parsed, the history is recomputed, committed and read again, returning an empty mapping if still unusable. Otherwise the cached mapping is returned as stored.

**Evidence** [company.py L1151–1167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1151-L1167) `get_timeline_data`; [notifications.py L306–309](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/notifications.py#L306-L309) `_get_linked_document_counts`

---

<a id="e-setup-276"></a>

### E-SETUP-276 · Company dashboard configuration

`report` · trigger `client: company dashboard` · applies to Company · confidence high

The company dashboard shows a sales goal graph summing `base_grand_total` of submitted, non-opening Sales Invoices by posting date, compared with `monthly_sales_target`, using `total_monthly_sales` as the current total and `sales_monthly_history` as history. It also groups links to Quotation; Sales Order, Delivery Note and Sales Invoice; Issue; and Project.

**Evidence** [company_dashboard.py L4–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company_dashboard.py#L4-L27) `get_data`

---

<a id="e-setup-277"></a>

### E-SETUP-277 · Name of a currency exchange record

`naming` · trigger `autoname` · applies to Currency Exchange · confidence high

An empty date is set to today. The name is the date in year-month-day form, the source currency and the target currency joined by hyphens, followed by a purpose: Selling when only selling is ticked, Buying when only buying is ticked, and Selling-Buying otherwise.

**Evidence** [currency_exchange.py L29–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/currency_exchange/currency_exchange.py#L29-L46) `CurrencyExchange.autoname`

---

<a id="e-setup-278"></a>

### E-SETUP-278 · Currency exchange record validity

`validation` · trigger `validate` · applies to Currency Exchange · confidence high

The exchange rate (`exchange_rate`) must be greater than 0, the two currencies must differ, and the record must be applicable to buying or to selling.

**Refused when**

- The exchange rate is not greater than 0.
- Source and target currency are the same.
- Neither buying nor selling is ticked.

**Evidence** [currency_exchange.py L48–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/currency_exchange/currency_exchange.py#L48-L55) `CurrencyExchange.validate`

---

<a id="e-setup-279"></a>

### E-SETUP-279 · Customer group tree position and name

`validation` · trigger `validate` · applies to Customer Group · confidence high

An empty parent is set to the root of the Customer Group tree unless this group is the root. The group may not have the same name as a Customer. An existing leaf group cannot be turned into a group while customers are assigned to it.

**Refused when**

- A Customer exists with the same name.
- A leaf group with customers is marked as a group.

**Evidence** [customer_group.py L40–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L40-L50) `CustomerGroup.validate`; [utils.py L275–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L275-L282) `set_root_as_default_parent`

**Tests cited** `TestCustomerGroup.test_leaf_with_customers_cannot_become_group`

---

<a id="e-setup-280"></a>

### E-SETUP-280 · Party account rows of a customer group

`validation` · trigger `validate` · applies to Customer Group, Party Account · confidence high

Each company may appear only once in the accounts table. Every filled default or advance account must belong to the row's company, must not be a group or disabled, and must have the account type that the party type Customer uses.

**Refused when**

- A company appears in two rows.
- An account belongs to another company.
- An account is a group account.
- An account is disabled.
- An account has the wrong account type for the party type.

**Evidence** [customer_group.py L51–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L51-L51) `CustomerGroup.validate`; [party.py L716–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L716-L741) `validate_party_account_rows`; [accounts_controller.py L4000–4016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4000-L4016) `validate_account_head`; [party.py L744–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L744-L753) `validate_party_account_type`

**Tests cited** `TestCustomerGroup.test_invalid_party_accounts`

---

<a id="e-setup-281"></a>

### E-SETUP-281 · Customer group credit limits and price list

`validation` · trigger `validate` · applies to Customer Group · confidence high

Only one credit limit row is allowed per company. A default price list, if set, must be marked as a selling price list.

**Refused when**

- A company has two credit limit rows.
- The default price list is not a selling price list.

**Evidence** [customer_group.py L52–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L52-L58) `CustomerGroup.validate`; [price_list.py L148–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L148-L154) `validate_default_price_list_side`

**Tests cited** `TestCustomerGroup.test_duplicate_credit_limit_company`, `TestCustomerGroup.test_buying_price_list_cannot_be_group_default`

---

<a id="e-setup-282"></a>

### E-SETUP-282 · Receivable and advance accounts share one currency

`validation` · trigger `validate` · applies to Customer Group · confidence high

In each accounts row where both the receivable account and the advance account have a currency, the two account currencies must be equal. Rows with only one of the accounts are not compared.

**Refused when**

- The two accounts of a row are in different currencies.

**Evidence** [customer_group.py L60–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L60-L88) `CustomerGroup.validate_currency_for_receivable_and_advance_account`

---

<a id="e-setup-283"></a>

### E-SETUP-283 · Customer group rename and single root

`validation` · trigger `before_rename, on_update` · applies to Customer Group · confidence high

Renaming runs the tree checks first and is refused when a Customer already has the new name, after trimming spaces. After each save the tree position is updated and a group without a parent is refused if more than one root would exist.

**Refused when**

- The new name is already used by a Customer.
- The save would create a second root.

**Evidence** [customer_group.py L90–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L90-L94) `CustomerGroup.before_rename`; [customer_group.py L96–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L96-L98) `CustomerGroup.on_update`; [nestedset.py L396–399](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L396-L399) `NestedSet.validate_one_root`

**Tests cited** `TestCustomerGroup.test_group_name_cannot_match_customer_on_insert_or_rename`

---

<a id="e-setup-284"></a>

### E-SETUP-284 · Ancestors of a customer group

`report` · trigger `called-by:tax rule matching` · applies to Customer Group, Tax Rule · confidence high

Given a customer group, the system returns that group and all its ancestors, found by tree boundaries (`lft` not greater, `rgt` not smaller), ordered from the root downwards. Tax rule matching uses the list for the customer group key.

**Evidence** [customer_group.py L101–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L101-L108) `get_parent_customer_groups`; [tax_rule.py L227–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L227-L229) `get_tax_template`

---

<a id="e-setup-285"></a>

### E-SETUP-285 · Index for customer group tree searches

`data-model` · trigger `called-by:schema update of Customer Group` · applies to Customer Group · confidence high

The Customer Group table has an index on the tree boundary columns `lft` and `rgt`.

**Evidence** [customer_group.py L111–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L111-L112) `on_doctype_update`

---

<a id="e-setup-286"></a>

### E-SETUP-286 · Department naming with company abbreviation

`naming` · trigger `autoname` · applies to Department · confidence high

A department with a company is named by its department name, a space, a hyphen, a space and the company abbreviation (`abbr`). Without a company the name is the department name.

**Evidence** [department.py L35–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L35-L39) `Department.autoname`; [department.py L79–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L79-L82) `get_abbreviated_name`

---

<a id="e-setup-287"></a>

### E-SETUP-287 · Department company and parent rules

`validation` · trigger `validate` · applies to Department · confidence high

The company of an existing department cannot be changed. An empty parent is set to the root department if one exists. The parent, when found, must be a group and, if it has a company, the same company as the child.

**Refused when**

- The company of an existing department is changed.
- The parent department is not a group.
- The parent belongs to another company.

**Edge cases**

- Unlike the customer group default, this default does not exclude the root itself: saving a root department with an empty parent would name the record as its own parent.

**Evidence** [department.py L41–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L41-L57) `Department.validate`; [utils.py L275–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L275-L282) `set_root_as_default_parent`

**Tests cited** `TestDepartment.test_parent_must_be_group_in_same_company`, `TestDepartment.test_company_is_immutable_and_rename_keeps_suffix`

---

<a id="e-setup-288"></a>

### E-SETUP-288 · Department rename keeps the company suffix

`naming` · trigger `before_rename` · applies to Department · confidence high

If a new department name does not already end with the company abbreviation suffix, the suffix is appended before renaming.

**Edge cases**

- The department rename hook replaces the tree rename hook and does not call it, so the checks the tree makes before a merge (no merge into an own descendant, group only with group) are not run for departments.

**Open questions**

- For a department without a company the code still looks up an abbreviation and appends a suffix; the value used in that case depends on the framework lookup.

**Evidence** [department.py L59–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L59-L64) `Department.before_rename`; [nestedset.py L359–377](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L359-L377) `NestedSet.before_rename`

**Tests cited** `TestDepartment.test_company_is_immutable_and_rename_keeps_suffix`

---

<a id="e-setup-289"></a>

### E-SETUP-289 · Department tree maintenance and deletion

`state` · trigger `on_update, on_trash` · applies to Department · confidence high

After a save the tree positions are updated, except during bulk creation or the setup wizard. Deleting a department runs the tree deletion checks and then deletes every calendar Event that has the department among its participants, the whole event and not only the reference. The table is indexed on `lft` and `rgt`.

**Evidence** [department.py L66–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L66-L68) `Department.on_update`; [department.py L70–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L70-L72) `Department.on_trash`; [department.py L75–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L75-L76) `on_doctype_update`; [transaction_base.py L749–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L749-L767) `delete_events`

**Tests cited** `TestDepartment.test_remove_department_data`

---

<a id="e-setup-290"></a>

### E-SETUP-290 · Driver licence dates

`validation` · trigger `validate` · applies to Driver · confidence high

When both the issuing date and the expiry date of the licence are given, the expiry date must not be earlier than the issuing date; equal dates are accepted.

**Refused when**

- The expiry date precedes the issuing date.

**Evidence** [driver.py L38–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.py#L38-L40) `Driver.validate`

**Tests cited** `TestDriver.test_expiry_cannot_precede_issuing_date`

---

<a id="e-setup-291"></a>

### E-SETUP-291 · Driver user follows the employee

`defaulting` · trigger `validate` · applies to Driver, Employee · confidence high

If the driver's employee has a user, the driver `user` is set to it, replacing any manual value. Otherwise, if the previously saved employee existed, the employee changed, the user was not changed in this save and it equals the previous employee's user, the driver user is cleared. A manually chosen user is kept.

**Evidence** [driver.py L42–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.py#L42-L54) `Driver.validate`

**Tests cited** `TestDriver.test_employee_user_sync_and_manual_user`, `TestDriver.test_employee_change_only_clears_inherited_user`

---

<a id="e-setup-292"></a>

### E-SETUP-292 · New transporter brings its default address

`defaulting` · trigger `validate` · applies to Driver, Supplier, Address · confidence high

When a transporter is set and has changed, and no address was supplied in the same save (on a new record, the address is empty; on an existing one, unchanged), the driver `address` becomes the supplier's default primary address. That is the first enabled address linked to the supplier, ordered by the primary flag descending, or empty if none exists.

**Evidence** [driver.py L56–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.py#L56-L64) `Driver.set_transporter_address`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `get_default_address`

**Tests cited** `TestDriver.test_transporter_brings_its_default_address`

---

<a id="e-setup-293"></a>

### E-SETUP-293 · Email digest period and currency on load

`defaulting` · trigger `called-by:every load of an Email Digest` · applies to Email Digest · confidence high

When a digest is loaded, its reporting period and comparison period are derived from the frequency, the account list cache is emptied and the currency is set to the default currency of its company. Daily reports yesterday and compares with the day before. Weekly reports the previous Monday to Sunday and compares with the week before. Other frequencies report the previous calendar month and compare with the month before it. The periods are derived from the current date. The reporting period is also the one used to work out the next sending date ([E-SETUP-326](/kb/rules/e-setup-3/#e-setup-326)).

**Evidence** [email_digest.py L78–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L78-L84) `EmailDigest.__init__`; [email_digest.py L944–963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L944-L963) `EmailDigest.get_from_to_date`; [email_digest.py L965–977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L965-L977) `EmailDigest.set_dates`

---

<a id="e-setup-294"></a>

### E-SETUP-294 · Digest recipients must be enabled system users

`validation` · trigger `validate` · applies to Email Digest · confidence high

Every recipient row must name a user who is enabled and of type System User. The eligible set is read from the users named in the rows; with no rows it is empty.

**Refused when**

- A recipient row names a user who is not an enabled System User.

**Evidence** [email_digest.py L86–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L86-L92) `EmailDigest.validate`; [email_digest.py L94–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L94-L104) `EmailDigest.get_eligible_recipients`

**Tests cited** `TestEmailDigest.test_recipient_must_be_enabled_system_user_on_save`

---

<a id="e-setup-295"></a>

### E-SETUP-295 · Recipient loop with per-recipient rollback

`automation` · trigger `called-by:EmailDigest.send and the scheduled digest job` · applies to Email Digest · confidence high

Rows whose user is no longer eligible are skipped. Each other recipient is processed inside a database savepoint. On failure the work for that recipient is rolled back; the error is then raised, or, when the caller asked to continue on errors, logged and the next recipient is processed. The scheduled job asks to continue and runs a digest only on its next sending date. The manual send method ([E-SETUP-199](/kb/rules/e-setup-2/#e-setup-199)) runs this same loop without asking to continue.

**Evidence** [email_digest.py L110–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L110-L122) `EmailDigest._send`; [email_digest.py L1045–1058](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1045-L1058) `send`; [hooks.py L569–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L595) `<module>`; [email_digest.py L106–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L106-L108) `EmailDigest.send`

**Tests cited** `TestEmailDigest.test_send_skips_recipients_who_are_no_longer_eligible`, `TestEmailDigest.test_scheduler_continues_after_a_digest_fails`

---

<a id="e-setup-297"></a>

### E-SETUP-297 · Company-wide cards require sight of all company records

`permission` · trigger `called-by:EmailDigest.send_to_recipient` · applies to Email Digest, Account, GL Entry, Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Quotation · confidence high

Each enabled card needs certain document types: the income, expense, bank, credit, invoiced and payables cards need Account and GL Entry; order cards need Sales Order or Purchase Order; invoice cards need the invoice type; new and pending quotation cards need Quotation. If no card is enabled the recipient passes. Otherwise the recipient needs read access to the company and to each needed type, and the number of company records visible to the recipient must equal the total number for the company; any shortfall blocks the whole digest.

**Edge cases**

- The issue, project, to-do, calendar, notification and overdue item sections are not part of this gate.

**Evidence** [email_digest.py L146–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L146-L191) `EmailDigest.can_receive_financial_cards`

**Tests cited** `TestEmailDigest.test_company_totals_are_not_sent_without_transaction_access`, `TestEmailDigest.test_financial_cards_require_company_and_record_access`

---

<a id="e-setup-298"></a>

### E-SETUP-298 · Rendering guard for account permission flag

`permission` · trigger `called-by:EmailDigest.send_to_recipient and the digest preview` · applies to Email Digest · confidence high

Building the digest content restores the request flag that ignores account permissions (`ignore_account_permission`) to its earlier value even if rendering fails. The preview method applies a read permission check on the digest and then builds the content through this same routine for the calling user.

**Evidence** [email_digest.py L193–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L193-L199) `EmailDigest.get_msg_html`; [email_digest.py L1061–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1061-L1065) `get_digest_msg`

**Tests cited** `TestEmailDigest.test_render_failure_restores_user_and_account_permission_flag`

---

<a id="e-setup-299"></a>

### E-SETUP-299 · Sections included in the digest

`report` · trigger `called-by:EmailDigest.get_msg_html` · applies to Email Digest · confidence high

The content always holds the title, style and accounting cards and a random quote. Calendar events with their count, the to-do list and count, open notifications, the issue list and count, the project list and count and overdue purchase order items are added only when the matching option is ticked. The result is rendered from the default digest template, which shows the quote only when `add_quote` is set.

**Evidence** [email_digest.py L201–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L201-L237) `EmailDigest._get_msg_html`; [default.html L177–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/templates/default.html#L177-L179) `<module>`

---

<a id="e-setup-300"></a>

### E-SETUP-300 · Digest titles and presentation

`report` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest · confidence high

Daily digests are titled as daily reminders, Weekly as a summary of the week and Monthly as a summary of the month, each with a matching subtitle. Fixed colour and spacing styles are placed in the rendering context; they carry no business meaning.

**Evidence** [email_digest.py L239–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L239-L249) `EmailDigest.set_title`; [email_digest.py L251–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L251-L261) `EmailDigest.set_style`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-301"></a>

### E-SETUP-301 · Open notification counts in the digest

`report` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest · confidence high

The open counts per document type of the current user are sorted ascending by count and zero counts are dropped. Each entry carries the document type, count and a link to its list.

**Evidence** [email_digest.py L263–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L263-L273) `EmailDigest.get_notifications`

---

<a id="e-setup-302"></a>

### E-SETUP-302 · Upcoming calendar events in the digest

`report` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest, Event · confidence high

Events are taken from today to today for a daily digest, to one week ahead for Weekly and to one month ahead for Monthly, using the event lookup of the current user. Each gets formatted start and end times (end only when set), a formatted date and a link; the number of events is counted.

**Evidence** [email_digest.py L275–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L275-L291) `EmailDigest.get_calendar_events`; [email_digest.py L1122–1130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1122-L1130) `get_future_date_for_calendaer_event`

---

<a id="e-setup-303"></a>

### E-SETUP-303 · Open to-do items and count

`report` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest, ToDo · confidence medium

The list holds up to 20 Open ToDo records that the user owns or assigned, ordered by priority High, Medium, Low and then by date ascending, each with a link. The count covers all such records without the limit. Without a given user the session user is used.

**Edge cases**

- A record with an empty or other priority sorts before High in this ordering.
- The query takes records the user owns or assigned to others; it does not select by the person a record is allocated to, and it is not limited to the digest company.

**Evidence** [email_digest.py L293–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L293-L309) `EmailDigest.get_todo_list`; [email_digest.py L311–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L311-L320) `EmailDigest.get_todo_count`

---

<a id="e-setup-304"></a>

### E-SETUP-304 · Open issues in the digest

`report` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest, Issue · confidence high

Only users who can read Issue see them. The list holds up to 10 issues with status Replied or Open, oldest first, filtered by the user's permissions, each with a link; without access the list is absent. The count of all visible Open or Replied issues is shown separately and is 0 without access.

**Edge cases**

- Neither the list nor the count is limited to the digest company.

**Evidence** [email_digest.py L322–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L322-L342) `EmailDigest.get_issue_list`; [email_digest.py L344–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L344-L350) `EmailDigest.get_issue_count`

**Tests cited** `TestEmailDigest.test_issue_list_and_count_respect_customer_permissions`, `TestEmailDigest.test_issue_count_is_hidden_without_read_permission`

---

<a id="e-setup-305"></a>

### E-SETUP-305 · Open external projects in the digest

`report` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest, Project · confidence high

Only users who can read Project see them. The list holds up to 10 projects with status Open and project type External, oldest first, with links, and is empty without access. The count of all such visible projects is shown separately and is 0 without access.

**Edge cases**

- Neither the list nor the count is limited to the digest company.

**Evidence** [email_digest.py L352–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L352-L372) `EmailDigest.get_project_list`; [email_digest.py L374–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L374-L382) `EmailDigest.get_project_count`

**Tests cited** `TestEmailDigest.test_project_list_is_hidden_without_read_permission`

---

<a id="e-setup-306"></a>

### E-SETUP-306 · Accounting cards ignore account permissions while being built

`permission` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest, Account · confidence high

While the accounting cards are computed the flag `ignore_account_permission` is switched on, and it is restored afterwards, also on failure. Access is controlled beforehand by the recipient check.

**Evidence** [email_digest.py L384–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L384-L391) `EmailDigest.set_accounting_cards`

---

<a id="e-setup-307"></a>

### E-SETUP-307 · Accounting cards: selection, change indicator and formatting

`calculation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest · confidence high

Cards are produced in a fixed order for each ticked option: income, expenses booked, income and expense year to date, bank balance, credit balance, invoiced amount, payables, sales and purchase orders to bill, sales and purchase orders, orders to deliver and to receive, sales and purchase invoices, new and pending quotations. When the card has a non-zero previous value, the change is the difference divided by the previous value times 100, truncated to a whole number; a negative result is marked as a loss and others get a plus sign. Amounts are formatted in the company currency as absolute values, except bank and credit balances which keep the sign; the credit balance and its previous value are multiplied by -1 first for display. The formatting helper shows the absolute value unless its caller asks to keep the sign.

**Edge cases**

- With a negative previous value the sign of the change percentage is inverted, because the difference is divided by the signed previous value.
- A previous value of zero shows no change indicator.

**Formula**

change % = int((value - last_value) / last_value x 100)

**Evidence** [email_digest.py L393–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L393-L440) `EmailDigest._set_accounting_cards`; [email_digest.py L453–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L453-L461) `EmailDigest._set_accounting_cards`; [email_digest.py L997–1001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L997-L1001) `EmailDigest.fmt_money`

---

<a id="e-setup-308"></a>

### E-SETUP-308 · Billed and delivered percentages on cards

`calculation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest · confidence medium

If a card supplies a billed value, the billed percentage is that value divided by the card value times 100, truncated. If it supplies a delivered value, the same calculation gives a percentage labelled as delivered only for the key `pending_sales_orders` and as received otherwise. Only the pending-orders summary returns these values, and its keys are not in the card list, so no card built by this list shows them.

**Formula**

percentage = int(part / value x 100)

**Evidence** [email_digest.py L396–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L396-L415) `EmailDigest._set_accounting_cards`; [email_digest.py L442–451](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L442-L451) `EmailDigest._set_accounting_cards`; [email_digest.py L832–857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L832-L857) `EmailDigest.get_summary_of_pending`; [email_digest.py L817–818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L817-L818) `EmailDigest.get_pending_sales_orders`

---

<a id="e-setup-309"></a>

### E-SETUP-309 · Card caching attempt

`automation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest · confidence medium

A computed card is stored in the cache for 24 hours under a key made of company, frequency, card and period start, and a cached card is used instead of recomputing. The read uses the raw key while the store adds a database-name prefix to the key, so as written the stored entry is not found and each digest recomputes its cards.

**Open questions**

- Whether the deployed cache client maps the raw read to the prefixed key could not be run; the code shows no such mapping.

**Evidence** [email_digest.py L416–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L416-L424) `EmailDigest._set_accounting_cards`; [email_digest.py L459–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L459-L459) `EmailDigest._set_accounting_cards`; [redis_wrapper.py L60–70](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/redis_wrapper.py#L60-L70) `RedisWrapper.make_key`; [redis_wrapper.py L72–85](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/redis_wrapper.py#L72-L85) `RedisWrapper.set_value`

---

<a id="e-setup-310"></a>

### E-SETUP-310 · Income card for the period

`report` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Account · confidence high

Income is summed over the root group accounts of root type Income of the company, for the reporting period and for the comparison period, together with a voucher count for the reporting period. Each period amount is the account balance at the period end minus the balance on the day before its start, except that a period starting on the fiscal year start uses the end balance alone, and a period starting before it adds the closing balance of the previous year; with no fiscal year the amount is 0. The card links to the General Ledger of the first root income account for the period.

**Edge cases**

- A company without a root income account makes the link step fail because the first entry of an empty list is read.

**Evidence** [email_digest.py L463–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L463-L483) `EmailDigest.get_income`; [email_digest.py L557–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L557-L566) `EmailDigest.get_period_amounts`; [email_digest.py L783–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L783-L795) `EmailDigest.get_roots`; [email_digest.py L1068–1088](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1068-L1088) `get_incomes_expenses_for_period`

---

<a id="e-setup-311"></a>

### E-SETUP-311 · Year-to-date balance card computation

`calculation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Account · confidence high

The year-to-date card finds the fiscal year of the reporting period end. When one exists, it sums, over all non-group accounts of the root type in the company, the balance at the period end counted from the fiscal year start, and the count of entries up to that date. Without a fiscal year both are 0. The card links to the Profit and Loss Statement in the company currency. The income year-to-date card is this computation for root type income, taken over the leaf Income accounts of the company.

**Edge cases**

- The account list is cached on the digest object per root type.

**Evidence** [email_digest.py L493–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L493-L520) `EmailDigest.get_year_to_date_balance`; [email_digest.py L797–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L797-L806) `EmailDigest.get_root_type_accounts`; [email_digest.py L485–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L485-L487) `EmailDigest.get_income_year_to_date`

---

<a id="e-setup-312"></a>

### E-SETUP-312 · Expense year-to-date card

`report` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest · confidence high

The expense year-to-date card is the year-to-date computation for root type expense under the card name `expenses_booked`.

**Evidence** [email_digest.py L489–491](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L489-L491) `EmailDigest.get_expense_year_to_date`

---

<a id="e-setup-313"></a>

### E-SETUP-313 · Bank and credit balance cards

`report` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Account · confidence high

The bank balance card covers non-group accounts of type Bank with root type Asset, and the credit balance card those of type Bank with root type Liability. Each sums the company-currency balance at the reporting period end as the value and at the comparison period end as the previous value, and returns no count. Each links to the Account Balance report filtered by company, root type, account type and the period end as `report_date`.

**Evidence** [email_digest.py L522–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L522-L524) `EmailDigest.get_bank_balance`; [email_digest.py L526–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L526-L528) `EmailDigest.get_credit_balance`; [email_digest.py L712–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L712-L739) `EmailDigest.get_type_balance`; [email_digest.py L741–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L741-L764) `EmailDigest.get_type_balance`

---

<a id="e-setup-314"></a>

### E-SETUP-314 · Payables and invoiced amount cards

`report` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Account · confidence high

The payables card covers all non-group accounts of type Payable and the invoiced amount card those of type Receivable. The value is the sum of company-currency balances at the reporting period end, the previous value the same at the comparison period end, and the count the number of entries up to the period end. They link to the Accounts Payable or Accounts Receivable report at that date.

**Evidence** [email_digest.py L530–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L530-L531) `EmailDigest.get_payables`; [email_digest.py L533–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L533-L534) `EmailDigest.get_invoiced_amount`; [email_digest.py L726–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L726-L739) `EmailDigest.get_type_balance`; [email_digest.py L765–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L765-L781) `EmailDigest.get_type_balance`

---

<a id="e-setup-315"></a>

### E-SETUP-315 · Expenses booked card for the period

`report` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Account · confidence high

Expenses are summed over the root group accounts of root type Expense for the reporting and comparison periods, with a count for the reporting period. The card links to the General Ledger of the first root expense account for the company and period.

**Edge cases**

- A company without a root expense account makes the link step fail because the first entry of an empty list is read.

**Evidence** [email_digest.py L536–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L536-L555) `EmailDigest.get_expenses_booked`; [email_digest.py L557–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L557-L566) `EmailDigest.get_period_amounts`; [email_digest.py L783–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L783-L795) `EmailDigest.get_roots`

---

<a id="e-setup-316"></a>

### E-SETUP-316 · Amount of an account for a digest period

`calculation` · trigger `called-by:EmailDigest.get_period_amounts` · applies to Email Digest, Account · confidence high

If no fiscal year applies to the period end the amount is 0. Otherwise the balance at the period end and the balance on the day before the period start are read. A period starting on the fiscal year start uses the end balance alone; one starting later uses end balance minus the earlier balance; one starting before the fiscal year start uses the end balance plus the previous year's closing balance minus the earlier balance. The amounts of all root accounts are added for both periods.

**Formula**

amount = B(to) if from = fy_start; B(to) - B(from-1) if from &gt; fy_start; B(to) + B(fy_start-1) - B(from-1) otherwise

**Evidence** [email_digest.py L1068–1088](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1068-L1088) `get_incomes_expenses_for_period`; [email_digest.py L557–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L557-L566) `EmailDigest.get_period_amounts`

---

<a id="e-setup-317"></a>

### E-SETUP-317 · Sales orders still to bill card

`calculation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Sales Order · confidence high

The value is the sum of `base_grand_total` minus the sum of `base_grand_total` times `per_billed` divided by 100, and the count is the number of orders, over submitted Sales Orders of the company dated on or before the reporting period end whose `billing_status` is not Fully Billed and whose status is not Closed, Cancelled or Completed. No orders give 0. The card links to a Sales Order report that filters `per_billed` below 100.

**Evidence** [email_digest.py L568–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L568-L602) `EmailDigest.get_sales_orders_to_bill`

**Tests cited** `TestEmailDigest.test_pending_card_links_use_correct_filters`

---

<a id="e-setup-318"></a>

### E-SETUP-318 · Sales orders still to deliver card

`calculation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Sales Order · confidence high

The value is the undelivered part of submitted Sales Orders: `base_grand_total` less `base_grand_total` times `per_delivered` divided by 100, for orders of the company dated up to the reporting period end with `delivery_status` other than Fully Delivered and status not Closed, Cancelled or Completed. The count of those orders is returned, and the card links to the matching report.

**Evidence** [email_digest.py L604–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L604-L638) `EmailDigest.get_sales_orders_to_deliver`

---

<a id="e-setup-319"></a>

### E-SETUP-319 · Purchase orders still to receive card

`calculation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Purchase Order · confidence high

The value is `base_grand_total` less its received share (`per_received` divided by 100) over submitted Purchase Orders of the company dated up to the reporting period end, with `per_received` below 100 and status not Closed, Cancelled or Completed, with their count.

**Evidence** [email_digest.py L640–674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L640-L674) `EmailDigest.get_purchase_orders_to_receive`

**Tests cited** `TestEmailDigest.test_purchase_order_totals_use_company_currency`

---

<a id="e-setup-320"></a>

### E-SETUP-320 · Purchase orders still to bill card

`calculation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Purchase Order · confidence high

The value is `base_grand_total` less its billed share (`per_billed` divided by 100) over submitted Purchase Orders of the company dated up to the reporting period end, with `per_billed` below 100 and status not Closed, Cancelled or Completed, with their count.

**Evidence** [email_digest.py L676–710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L676-L710) `EmailDigest.get_purchase_orders_to_bill`

**Tests cited** `TestEmailDigest.test_pending_purchase_orders_exclude_drafts`

---

<a id="e-setup-321"></a>

### E-SETUP-321 · Cards for documents booked in the period

`report` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Quotation · confidence high

Sales order, purchase order, sales invoice, purchase invoice and new quotation cards each return the company-currency total and count of submitted, non-cancelled documents of the company in the reporting period, and the total of the comparison period as previous value. Invoices are dated by `posting_date` and the others by `transaction_date`, with both period ends included. The card links to a report of the type for the reporting period.

**Porting notes**

- The period totals are read without the permission filtering of the current user.

**Evidence** [email_digest.py L811–812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L811-L812) `EmailDigest.get_sales_order`; [email_digest.py L808–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L808-L809) `EmailDigest.get_purchase_order`; [email_digest.py L820–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L820-L821) `EmailDigest.get_sales_invoice`; [email_digest.py L823–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L823-L824) `EmailDigest.get_purchase_invoice`; [email_digest.py L826–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L826-L827) `EmailDigest.get_new_quotations`; [email_digest.py L901–926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L901-L926) `EmailDigest.get_summary_of_doc`; [email_digest.py L928–942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L928-L942) `EmailDigest.get_total_on`

**Tests cited** `TestEmailDigest.test_document_totals_exclude_drafts`

---

<a id="e-setup-322"></a>

### E-SETUP-322 · Pending orders summary

`report` · trigger `called-by:get_pending_sales_orders and get_pending_purchase_orders` · applies to Sales Order, Purchase Order · confidence high

For submitted orders of the company dated up to the reporting period end, with status not Closed, Cancelled or Completed, the summary returns the company-currency total, the count, the billed share (total times `per_billed` divided by 100) and the delivered or received share (using `per_delivered` for Sales Order and `per_received` for Purchase Order). These two methods are not among the card keys the digest iterates.

**Evidence** [email_digest.py L817–818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L817-L818) `EmailDigest.get_pending_sales_orders`; [email_digest.py L814–815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L814-L815) `EmailDigest.get_pending_purchase_orders`; [email_digest.py L832–857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L832-L857) `EmailDigest.get_summary_of_pending`

---

<a id="e-setup-323"></a>

### E-SETUP-323 · Pending quotations card

`calculation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Quotation · confidence high

The value and count cover submitted quotations of the company dated up to the reporting period end with status not Ordered, Cancelled, Lost or Expired. The previous value covers those dated up to the comparison period end with status not Ordered, Cancelled or Lost and with no `valid_till` or a `valid_till` on or after that date, so a quotation that expired later still counts.

**Evidence** [email_digest.py L829–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L829-L830) `EmailDigest.get_pending_quotations`; [email_digest.py L859–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L859-L899) `EmailDigest.get_summary_of_pending_quotations`

**Tests cited** `TestEmailDigest.test_pending_quotations_exclude_drafts_and_expired`, `TestEmailDigest.test_expired_quotation_is_in_previous_period_if_still_valid_then`

---

<a id="e-setup-326"></a>

### E-SETUP-326 · Next sending date of a digest

`calculation` · trigger `onload, scheduler:daily_maintenance` · applies to Email Digest · confidence high

The send date is the day after the reporting period end. The form shows as next sending the send date plus one day, one week or one month according to the frequency, labelled as at midnight. The function returns the current send date, which the scheduled job compares with today. It is also recomputed each time the form is loaded.

**Edge cases**

- Because the send date is the day after the reporting period, a daily digest is due every day, a weekly digest on Mondays and a monthly digest on the first of the month.

**Evidence** [email_digest.py L979–992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L979-L992) `EmailDigest.get_next_sending`; [email_digest.py L994–995](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L994-L995) `EmailDigest.onload`; [email_digest.py L944–963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L944-L963) `EmailDigest.get_from_to_date`

---

<a id="e-setup-328"></a>

### E-SETUP-328 · Overdue purchase order items section

`report` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest, Purchase Order · confidence high

Without read access to Purchase Order the section is empty. Otherwise it lists item rows of submitted lines of the company's Purchase Orders, excluding Closed orders, whose schedule date is before today and whose received quantity is below the ordered quantity, under the user's permissions. Each row shows the missing quantity (`qty` minus `received_qty`) and rate and amount formatted to 2 decimals in the order currency. Rows are ordered by order name descending, then row number, and grouped by order.

**Formula**

missing_qty = qty - received_qty

**Evidence** [email_digest.py L1003–1042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1003-L1042) `EmailDigest.get_purchase_orders_items_overdue_list`

**Tests cited** `TestEmailDigest.test_overdue_purchase_orders_respect_user_permissions`, `TestEmailDigest.test_overdue_purchase_orders_require_read_access`, `TestEmailDigest.test_purchase_orders_items_overdue_list_is_filtered_by_company`

---

<a id="e-setup-329"></a>

### E-SETUP-329 · Scheduled digest dispatch

`automation` · trigger `scheduler:daily_maintenance` · applies to Email Digest · confidence high

The daily maintenance job takes every enabled Email Digest with document status below 2. Inside its own savepoint each digest is loaded and, if today equals its send date, sent to its recipients continuing past individual failures. A digest that fails as a whole is rolled back to its savepoint, logged, and the job goes on with the next.

**Evidence** [email_digest.py L1045–1058](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1045-L1058) `send`; [hooks.py L569–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L595) `<module>`

**Tests cited** `TestEmailDigest.test_scheduler_continues_after_a_digest_fails`, `TestEmailDigest.test_scheduler_rolls_back_partial_queue_insertion`

---

<a id="e-setup-330"></a>

### E-SETUP-330 · Company addresses filled on transaction forms

`defaulting` · trigger `client` · applies to Company, Dunning, buying documents, selling documents · confidence high

The default company address lookup ([E-SETUP-195](/kb/rules/e-setup-2/#e-setup-195)) is used by the forms when the company is set. Selling forms that have a company address field, and Dunning, send the current company address as the existing choice and write the result to `company_address`, writing an empty value when nothing is returned. Buying forms with a billing address field use the combined billing and shipping lookup ([E-SETUP-196](/kb/rules/e-setup-2/#e-setup-196)).

**Refused when**

- The caller lacks select permission on the company.

**Evidence** [company.py L1170–1199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1170-L1199) `get_default_company_address`; [company.py L1202–1207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1202-L1207) `get_billing_shipping_address`; [sales_common.js L133–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L133-L154) `<module>`; [dunning.js L93–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.js#L93-L103) `<module>`; [buying.js L172–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L172-L195) `<module>`

---

<a id="e-setup-331"></a>

### E-SETUP-331 · State of a deletion request created from the company

`state` · trigger `api:erpnext.setup.doctype.company.company.create_transaction_deletion_request` · applies to Company, Transaction Deletion Record · confidence high

The deletion record created for a company ([E-SETUP-493](/kb/rules/e-setup-4/#e-setup-493)) is inserted with only the company given. Its validation requires the System Manager role and, because no keep list was given, fills `doctypes_to_be_ignored` with the standard list. After the delete list is generated the record is submitted, which sets its status to Queued and starts the deletion tasks, all within the one request.

**Refused when**

- Another deletion record is queued or running when the record is submitted.
- Both the delete list and the keep list are empty at submission.

**Evidence** [company.py L1210–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1210-L1235) `create_transaction_deletion_request`; [transaction_deletion_record.py L164–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L164-L168) `TransactionDeletionRecord.validate`; [transaction_deletion_record.py L278–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L278-L291) `TransactionDeletionRecord.before_submit`; [transaction_deletion_record.py L309–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L309-L311) `TransactionDeletionRecord.on_submit`

---

<a id="e-setup-332"></a>

### E-SETUP-332 · A department added from the tree goes through the department checks

`validation` · trigger `api:erpnext.setup.doctype.department.department.add_node` · applies to Department · confidence high

A department added from the tree ([E-SETUP-198](/kb/rules/e-setup-2/#e-setup-198)) is inserted through the ordinary save. When the chosen parent was the company pseudo node the parent is emptied, and validation then places the department under the root department. A parent that is not a group or belongs to another company refuses the insert.

**Refused when**

- The company of an existing department is changed; this check cannot fire on the insert made from the tree.
- The parent department is not a group.
- The parent department belongs to another company.

**Evidence** [department.py L110–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L110-L124) `add_node`; [department.py L41–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L41-L57) `Department.validate`

---

<a id="e-setup-333"></a>

### E-SETUP-333 · Inputs of the department tree listing

`report` · trigger `api:erpnext.setup.doctype.department.department.get_children` · applies to Department · confidence high

The department tree listing ([E-SETUP-197](/kb/rules/e-setup-2/#e-setup-197)) accepts a root flag that it does not use. A disabled-inclusion argument (`include_disabled`) sent as text is parsed as JSON before it is tested. The disabled filter applies to the root request as well, so a disabled root department is not listed unless disabled records are requested.

**Evidence** [department.py L85–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L85-L107) `get_children`

---

<a id="e-setup-334"></a>

### E-SETUP-334 · Entry count of an account for a digest period

`calculation` · trigger `called-by:EmailDigest.get_period_amounts` · applies to Email Digest · confidence high

The entry count of one account for a digest period is built from cumulative counts. It is 0 when the period end has no digest fiscal year. When the period starts on the fiscal year start, it is the count at the period end; when it starts later, it is the count at the period end minus the count on the day before the start; when it starts earlier, it is the count at the period end plus the count at the day before the fiscal year start, minus the count on the day before the period start. The cumulative count (`get_count_on`) reads ledger entries that are not cancelled, dated up to the given date, of the account or of all accounts under a group account, and for a profit and loss account only from the start of that date's fiscal year and without period closing vouchers.

**Conditions**

- Reading the account requires read permission unless the flag `ignore_account_permission` is set.

**Steps**

1. For the fields `invoiced_amount` and `payables` only open entries are counted: entries with no against voucher, against a Sales Order or Purchase Order, or pointing at their own voucher with a positive amount on the debit side (invoiced) or credit side (payables).
2. Such an entry is counted when its own net amount less the other entries against its voucher and party up to the date differs from zero by more than 0.1 / 10 to the power of the currency precision (2 when not set).
3. For every other field each ledger entry counts once.

**Refused when**

- The session user may not read the account and the permission flag is not set.

**Edge cases**

- A cumulative count at a date that is not after today and lies in no fiscal year is 0; for a later date the current fiscal year start is used.

**Evidence** [email_digest.py L1091–1108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1091-L1108) `get_count_for_period`; [utils.py L359–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L359-L407) `get_count_on`; [utils.py L409–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L409-L441) `get_count_on`; [utils.py L366–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L366-L376) `get_count_on`

---

<a id="e-setup-335"></a>

### E-SETUP-335 · Fiscal year used by the digest

`defaulting` · trigger `called-by:digest amount and count helpers` · applies to Email Digest, Fiscal Year · confidence high

The digest looks up the fiscal year of the date without raising. If none is found and the date is before the earliest fiscal year start, there is no fiscal year and amounts are zero. Any other date without a fiscal year raises the normal missing fiscal year error.

**Refused when**

- The date lies outside all fiscal years and is not before the first one.

**Evidence** [email_digest.py L1111–1119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1111-L1119) `get_digest_fiscal_year`

**Tests cited** `TestEmailDigest.test_dates_before_first_fiscal_year_have_zero_income_and_count`, `TestEmailDigest.test_missing_future_fiscal_year_still_raises`

---

<a id="e-setup-337"></a>

### E-SETUP-337 · Random quote of the digest

`report` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest · confidence high

One quotation is picked at random from a fixed list built into the program; it has no business effect.

**Evidence** [quotes.py L4–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/quotes.py#L4-L5) `get_random_quote`; [quotes.py L65–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/quotes.py#L65-L65) `get_random_quote`

---

<a id="e-setup-338"></a>

### E-SETUP-338 · Employee naming and self reference

`naming` · trigger `autoname, validate, after_rename` · applies to Employee · confidence high

An Employee is named from its naming series and the name is copied into the `employee` field, again on every validation and after a rename.

**Evidence** [employee.py L116–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L116-L118) `Employee.autoname`; [employee.py L120–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L120-L126) `Employee.validate`; [employee.py L153–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L153-L154) `Employee.after_rename`

---

<a id="e-setup-339"></a>

### E-SETUP-339 · Employee full name

`defaulting` · trigger `validate` · applies to Employee · confidence high

The full name (`employee_name`) is rebuilt on each save from the non-empty first, middle and last names joined by single spaces.

**Evidence** [employee.py L156–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L156-L159) `Employee.set_employee_name`

---

<a id="e-setup-340"></a>

### E-SETUP-340 · Employee status values and disabled department

`validation` · trigger `validate` · applies to Employee, Department · confidence high

The status must be Active, Inactive, Suspended or Left. Assigning a department that is disabled is refused when the department changed in this save, unless it equals the department that the caller flagged for restoring (`department_to_restore`).

**Refused when**

- The status is not one of the four allowed values.
- A disabled department is newly assigned.

**Evidence** [employee.py L120–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L120-L139) `Employee.validate`; [status_updater.py L19–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L19-L21) `validate_status`

**Tests cited** `TestEmployee.test_disabled_department_cannot_be_assigned`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-341"></a>

### E-SETUP-341 · Order of employee validation and unlinking a user

`state` · trigger `validate` · applies to Employee, User · confidence high

Validation checks the status, copies the name into `employee`, rebuilds the full name, then checks dates, email formats, the relieving conditions, the reporting manager and the department, and finally sets and checks the preferred email. With a `user_id` the linked-user checks run. Without one, the stored record is read: if it had a user, the link is being removed, so the admin-user protection is applied to that previous user, the employee roles are taken off that user even if another employee record also names it, the user is saved without permission checks and the user's Employee permission for this record is deleted. The user's Company permission is not removed on this path.

**Conditions**

- The unlink branch runs only when the incoming record has no `user_id` and the stored record has one.

**Refused when**

- A session user who is not a System Manager removes the link to a user holding an administrative role that the session user lacks.

**Evidence** [employee.py L127–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L127-L151) `Employee.validate`; [employee.py L403–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L403-L418) `validate_employee_role`; [employee.py L170–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L170-L181) `Employee.validate_user_access`

**Tests cited** `TestEmployee.test_hr_user_cannot_unlink_or_reenable_admin_users`

---

<a id="e-setup-342"></a>

### E-SETUP-342 · Checks for a linked user

`validation` · trigger `validate` · applies to Employee, User · confidence high

When a user is linked, the user must exist and must not already belong to another Active employee. Admin protection is applied only when the user, the status or the create-user-permission option changed.

**Evidence** [employee.py L161–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L161-L168) `Employee.validate_user_details`

---

<a id="e-setup-343"></a>

### E-SETUP-343 · Linked user must exist

`validation` · trigger `validate` · applies to Employee · confidence high

When an employee record names a user in `user_id`, the save is refused if no User record with that name exists.

**Refused when**

- The user does not exist.

**Evidence** [employee.py L308–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L308-L310) `Employee.validate_for_enabled_user_id`

---

<a id="e-setup-344"></a>

### E-SETUP-344 · One active employee per user

`validation` · trigger `validate` · applies to Employee · confidence high

Saving is refused when a different employee record with status Active already carries the same `user_id`. The status of the record being saved is not considered, so an inactive or left employee also cannot take a user held by an active one.

**Refused when**

- The user is already assigned to another active employee.

**Evidence** [employee.py L355–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L355-L370) `Employee.validate_duplicate_user_id`

---

<a id="e-setup-345"></a>

### E-SETUP-345 · Only a System Manager may manage admin users through Employee

`permission` · trigger `validate` · applies to Employee, User, Role · confidence high

A session user without System Manager may not link, unlink or update a user who holds an administrative role that the session user does not hold. Administrative roles are Administrator, System Manager and every role with level-0 write permission on User or Role.

**Refused when**

- A non System Manager touches a user holding an admin role that they lack.

**Evidence** [employee.py L170–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L170-L181) `Employee.validate_user_access`; [employee.py L393–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L393-L400) `get_admin_roles`

**Tests cited** `TestEmployee.test_hr_roles_link_any_user_except_admins`, `TestEmployee.test_hr_user_toggles_user_permission_only_for_non_admin_users`

---

<a id="e-setup-346"></a>

### E-SETUP-346 · Employee date order

`validation` · trigger `validate; client (date picker of date of birth)` · applies to Employee · confidence high

The date of birth may not be after today. When both dates of a pair are filled, the later one may not precede the earlier: birth before joining, joining before retirement, joining before relieving and joining before contract end. Equal dates are allowed. The form also stops the date picker of the date of birth at today.

**Refused when**

- The date of birth is in the future.
- A date pair is out of order.

**Evidence** [employee.py L267–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L267-L274) `Employee.validate_date`; [document.py L2272–2290](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2290) `Document.validate_from_to_dates`; [employee.js L46–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L46-L47) `<module>`

---

<a id="e-setup-347"></a>

### E-SETUP-347 · Employee email formats

`validation` · trigger `validate` · applies to Employee · confidence high

A filled company email or personal email must be a valid email address.

**Refused when**

- The company email or personal email is not a valid address.

**Evidence** [employee.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L276-L280) `Employee.validate_email`

---

<a id="e-setup-348"></a>

### E-SETUP-348 · Preferred contact email

`defaulting` · trigger `validate and client` · applies to Employee · confidence high

On each validation the stored preferred address (`prefered_email`) is replaced by the value of the field whose name is the scrubbed form of the preferred contact choice (`prefered_contact_email`: company email, personal email or user id), or by nothing when no choice is made. If a choice is made but that field is empty, a message asks to enter it and the save continues. On the form, a change of the choice, the personal email, the company email or the user id copies the chosen field into the preferred address, using the user id when no choice is made; the server result differs in that last case because it stores nothing.

**Evidence** [employee.py L282–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L282-L284) `Employee.set_preferred_email`; [employee.py L380–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L380-L382) `Employee.validate_preferred_email`; [employee.js L108–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L108-L127) `<module>`

---

<a id="e-setup-349"></a>

### E-SETUP-349 · Relieving an employee

`validation` · trigger `validate` · applies to Employee · confidence high

Setting the status to Left is refused while active employees still report to this one, and requires a relieving date.

**Refused when**

- Active employees still report to the employee being relieved.
- No relieving date is given.

**Evidence** [employee.py L286–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L286-L306) `Employee.validate_status`

**Tests cited** `TestEmployee.test_employee_status_left`

---

<a id="e-setup-350"></a>

### E-SETUP-350 · An employee cannot report to themself

`validation` · trigger `validate` · applies to Employee · confidence high

The reporting manager (`reports_to`) may not be the employee itself.

**Refused when**

- The employee is set as their own manager.

**Evidence** [employee.py L372–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L372-L374) `Employee.validate_reports_to`

---

<a id="e-setup-351"></a>

### E-SETUP-351 · Automatic user creation needs an email

`validation` · trigger `before_insert` · applies to Employee · confidence high

A new employee with automatic user creation enabled must have a preferred, company or personal email.

**Refused when**

- Automatic user creation is on and no email is given.

**Evidence** [employee.py L205–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L205-L206) `Employee.before_insert`; [employee.py L183–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L183-L191) `Employee.validate_auto_user_creation`

---

<a id="e-setup-352"></a>

### E-SETUP-352 · User created after insert

`automation` · trigger `after_insert` · applies to Employee, User · confidence high

If automatic creation is enabled and no user is linked, a user is created from the preferred, company or personal email, in that order, with the chosen user-permission option. On the form, ticking automatic creation clears and locks the user field.

**Evidence** [employee.py L208–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L208-L219) `Employee.after_insert`; [employee.js L96–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L96-L103) `<module>`

**Tests cited** `TestEmployee.test_create_user_automatically`

---

<a id="e-setup-353"></a>

### E-SETUP-353 · Employee follow-up after save

`automation` · trigger `on_update` · applies to Employee · confidence high

After a save, the reporting tree routine runs, which assigns tree positions to a new record and moves the record when its manager changed. All caches are cleared. With a `user_id` the user record is updated, then the user permissions, then the user's enabled state. Last, the employee contact cache is reset.

**Evidence** [employee.py L196–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L196-L203) `Employee.on_update`; [employee.py L193–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L193-L194) `Employee.update_nsm_model`; [nestedset.py L51–63](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L51-L63) `update_nsm`

---

<a id="e-setup-354"></a>

### E-SETUP-354 · User permissions follow the employee option

`permission` · trigger `on_update` · applies to Employee, User Permission, Company · confidence high

Only when the linked user or the create-user-permission option changed: if an Employee permission for this record and user exists and the option is off, both the Employee permission and the user's Company permission for the employee's company are removed; if none exists and the option is on, both are added. Permission checks are skipped.

**Edge cases**

- A change of the linked user does not remove the permissions of the previous user here.
- When the Employee permission already exists and the option stays on, a missing Company permission is not added again.
- Removing a permission that does not exist does nothing; adding one that exists adds nothing.

**Evidence** [employee.py L221–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L221-L234) `Employee.update_user_permissions`; [permissions.py L649–655](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L649-L655) `remove_user_permission`; [permissions.py L633–646](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L633-L646) `add_user_permission`; [delete_doc.py L88–92](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L88-L92) `delete_doc`

**Tests cited** `TestEmployee.test_employee_user_permission`

---

<a id="e-setup-355"></a>

### E-SETUP-355 · Employee details copied to the user

`automation` · trigger `on_update` · applies to Employee, User · confidence high

The user gets the role Employee if missing. When the user lacks a first or last name, the employee name is split at spaces: the first part is the first name, with three or more parts the second is the middle name and the rest the last name, and with two the second is the last name. Date of birth and gender are copied when filled. The image is copied when the user has none or the employee image changed. The user is saved ignoring permissions. When the name has only one part, only the first name is set, so a user without a last name has the first name rewritten on every save of the employee.

**Conditions**

- The employee is saved and has a `user_id`.

**Evidence** [employee.py L236–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L236-L265) `Employee.update_user`

**Tests cited** `TestEmployee.test_hr_user_sets_image_of_employee_linked_to_user`

---

<a id="e-setup-356"></a>

### E-SETUP-356 · Employee status enables or disables the user

`state` · trigger `on_update` · applies to Employee, User · confidence high

When the status or linked user changed, the user is enabled for status Active and disabled otherwise. If re-enabling is not allowed, only a message is shown. The user is saved without permission checks and with version logging.

**Evidence** [employee.py L312–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L312-L335) `Employee.update_user_status`

**Tests cited** `TestEmployee.test_hr_user_cannot_reenable_user_through_employee_status`

---

<a id="e-setup-357"></a>

### E-SETUP-357 · Who may re-enable a user through Employee

`permission` · trigger `called-by:Employee.update_user_status` · applies to Employee, User · confidence high

Re-enabling is allowed if the session user can write the User. Otherwise the latest recorded change of the enabled field must have been made by someone without role-based write permission on User, which shows it was disabled through an employee status change. With no such history it is refused.

**Evidence** [employee.py L337–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L337-L353) `Employee.can_reenable_user`

**Tests cited** `TestEmployee.test_hr_user_reenables_only_users_disabled_through_employee_status`

---

<a id="e-setup-358"></a>

### E-SETUP-358 · Employee contact cache reset

`automation` · trigger `on_update` · applies to Employee · confidence high

When the mobile number or linked user changed, the cached employee-by-number entries for the new and the old number are deleted.

**Evidence** [employee.py L384–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L384-L390) `Employee.reset_employee_emails_cache`

---

<a id="e-setup-359"></a>

### E-SETUP-359 · Employee deletion

`state` · trigger `on_trash` · applies to Employee · confidence high

Deleting an employee runs the reporting tree routine and permanently deletes every calendar event that lists the employee as a participant, the whole event and not only the participant row. The tree routine does not clear the manager first: it moves or adds nodes only when the record has no positions or its manager differs from the previously stored one, so an ordinary deletion does not close the gap in the tree positions. This deletion hook itself does not check for reporting employees.

**Porting notes**

- The framework's own linked-record checks on deletion are separate from this hook.

**Evidence** [employee.py L376–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L376-L378) `Employee.on_trash`; [employee.py L193–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L193-L194) `Employee.update_nsm_model`; [nestedset.py L51–63](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L51-L63) `update_nsm`; [transaction_base.py L749–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L749-L767) `delete_events`

---

<a id="e-setup-360"></a>

### E-SETUP-360 · Employee roles removed from users without an employee

`permission` · trigger `validate (User event hook), called-by:Employee.validate on unlink` · applies to User, Employee · confidence high

Every validation of a User record, through the application's hook, removes the roles Employee and Employee Self Service when no employee record of any status carries that user in `user_id`, with one message per removed role. When an employee link is being removed, the same removal is called with the lookup skipped (`ignore_emp_check`), so the roles are removed even if another employee record names the user. Only the first row of each role is removed.

**Evidence** [employee.py L403–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L403-L418) `validate_employee_role`; [hooks.py L452–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L452-L453) `<module>`; [hooks.py L451–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L451-L454) `<module>`

**Tests cited** `TestEmployee.test_user_has_employee`

---

<a id="e-setup-361"></a>

### E-SETUP-361 · Email address of an employee record

`defaulting` · trigger `called-by:no caller found in the sources` · applies to Employee · confidence high

A helper returns the user id, else the personal email, else the company email.

**Evidence** [employee.py L421–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L421-L424) `get_employee_email`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-362"></a>

### E-SETUP-362 · Holiday list of an employee

`defaulting` · trigger `called-by: is_holiday and maintenance schedule holiday check, which asks for no error` · applies to Employee, Company, Holiday List · confidence high

If another application registers the hook `employee_holiday_list`, the last registered function decides. Otherwise the employee's own `holiday_list` is used; without it, the default holiday list of the employee's company, or of the default company when no employee is given. A missing list raises an error unless the caller turned that off. The date argument is passed only to an overriding function; the built-in lookup ignores it.

**Refused when**

- No holiday list is set on the employee or the company and the caller requires one.

**Evidence** [employee.py L427–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L427-L446) `get_holiday_list_for_employee`

**Tests cited** `TestEmployee.test_is_holiday_passes_date_to_holiday_list_override`

---

<a id="e-setup-363"></a>

### E-SETUP-363 · Whether a date is a holiday for an employee

`calculation` · trigger `called-by:no direct caller in this application` · applies to Employee, Holiday List · confidence high

The date defaults to today. Without a holiday list the answer is no. Otherwise it is yes if the list has a row on that date, half days included; the caller may exclude weekly offs and may also ask for the descriptions. Without a holiday list the plain answer no is returned even when descriptions were asked for, so a caller cannot rely on getting a pair.

**Evidence** [employee.py L449–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L449-L474) `is_holiday`

---

<a id="e-setup-364"></a>

### E-SETUP-364 · Email list of a company's active employees

`report` · trigger `called-by:no caller found in the sources` · applies to Employee · confidence high

For each Active employee of a company the user id, else company email, else personal email is collected; employees without any are skipped.

**Evidence** [employee.py L536–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L536-L551) `get_all_employee_emails`

---

<a id="e-setup-365"></a>

### E-SETUP-365 · Email addresses of selected employees

`report` · trigger `called-by:supplier scorecard notification` · applies to Employee, Supplier Scorecard · confidence high

For a list of employees, empty entries are skipped and the user id, else company email, else personal email of each is returned.

**Evidence** [employee.py L554–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L554-L566) `get_employee_emails`; [supplier_scorecard.py L90–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L90-L90) `SupplierScorecard.get_standing_recipients`

---

<a id="e-setup-366"></a>

### E-SETUP-366 · Employee tree index

`data-model` · trigger `called-by:schema update of Employee` · applies to Employee · confidence high

The Employee table is indexed on the tree boundary columns `lft` and `rgt`.

**Evidence** [employee.py L593–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L593-L594) `on_doctype_update`

---

<a id="e-setup-367"></a>

### E-SETUP-367 · Lookup of an employee user permission

`permission` · trigger `called-by:no caller found in the sources` · applies to Employee, User Permission · confidence high

A helper tells whether a User Permission exists that allows the given user the given employee record.

**Evidence** [employee.py L597–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L597-L605) `has_user_permission_for_employee`

---

<a id="e-setup-368"></a>

### E-SETUP-368 · Who may upload files to an employee record

`permission` · trigger `upload permission hook` · applies to Employee · confidence high

Upload is allowed if the user's document permissions grant the requested access, read by default, or if the employee record is linked to that user.

**Evidence** [employee.py L608–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L608-L613) `has_upload_permission`; [hooks.py L348–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L348-L348) `<module>`

---

<a id="e-setup-369"></a>

### E-SETUP-369 · Employee contact fields and email priority

`defaulting` · trigger `called-by:get_contact_details and party contact completion` · applies to Employee · confidence high

The details are the employee name as contact display, the first filled of preferred email, company email, personal email and user id, the mobile number, designation and department. An unknown employee is refused. No permission is checked in this helper. When this is used to complete the contact fields of a transaction whose party type is Employee, the contact person and contact phone are set to nothing.

**Refused when**

- The employee does not exist.

**Evidence** [employee.py L635–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L635-L669) `_get_contact_details`; [party.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L360-L364) `complete_contact_details`

---

<a id="e-setup-370"></a>

### E-SETUP-370 · Employee appears once in a group

`validation` · trigger `validate` · applies to Employee Group · confidence high

An Employee Group may not list the same employee twice; rows without an employee are ignored.

**Refused when**

- An employee is listed more than once.

**Evidence** [employee_group.py L25–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group/employee_group.py#L25-L28) `EmployeeGroup.validate`

**Tests cited** `TestEmployeeGroup.test_duplicate_member`

---

<a id="e-setup-371"></a>

### E-SETUP-371 · Enabling the item search index needs a capable database library

`validation` · trigger `validate` · applies to Global Defaults · confidence high

When `enable_item_search_index` is newly switched on, the server must have an SQLite version with trigram search support.

**Refused when**

- The SQLite library on the server is too old for the item search index.

**Evidence** [global_defaults.py L46–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L46-L48) `GlobalDefaults.validate`; [item_search.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L40-L46) `validate_sqlite_version`

---

<a id="e-setup-372"></a>

### E-SETUP-372 · Global Defaults become system defaults

`automation` · trigger `on_update` · applies to Global Defaults, Currency · confidence high

On save the system defaults company, currency, country, `hide_currency_symbol`, `disable_rounded_total` and `disable_in_words` are set from the settings, company and currency coming from `default_company` and `default_currency`, as text. A disabled default currency is enabled. Then rounded total and amount-in-words visibility are applied.

**Evidence** [global_defaults.py L50–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L50-L63) `GlobalDefaults.on_update`; [global_defaults.py L13–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L13-L21) `<module>`

---

<a id="e-setup-373"></a>

### E-SETUP-373 · Hiding rounded totals

`state` · trigger `on_update` · applies to Global Defaults, Quotation, Sales Order, Sales Invoice, Delivery Note, Supplier Quotation, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

For the eight selling and buying documents, the base rounded total is hidden according to `disable_rounded_total` and always hidden on print. The rounded total is hidden on screen and print according to the setting, and the default of each document's own disable-rounded-total field is set to it. These are stored as field property overrides.

**Evidence** [global_defaults.py L69–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L69-L93) `GlobalDefaults.toggle_rounded_total`; [global_defaults.py L95–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L95-L119) `GlobalDefaults.toggle_rounded_total`

---

<a id="e-setup-374"></a>

### E-SETUP-374 · Hiding amounts in words

`state` · trigger `on_update` · applies to Global Defaults, Payment Entry, Subcontracting Receipt · confidence high

The amount in words field is hidden according to `disable_in_words` on quotations, orders, invoices, delivery and receipt documents, supplier quotations, Payment Entry and Subcontracting Receipt. Its print visibility is changed the same way except on Payment Entry and Subcontracting Receipt, which keep their standard print setting.

**Evidence** [global_defaults.py L121–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L121-L157) `GlobalDefaults.toggle_in_words`

**Tests cited** `TestGlobalDefaults.test_disable_in_words_preserves_payment_and_subcontracting_print_defaults`

---

<a id="e-setup-375"></a>

### E-SETUP-375 · Holiday list save pipeline

`state` · trigger `validate` · applies to Holiday List · confidence high

Saving a holiday list checks the date range, recomputes the total, rejects duplicate dates and then sorts the rows.

**Evidence** [holiday_list.py L43–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L43-L47) `HolidayList.validate`

---

<a id="e-setup-376"></a>

### E-SETUP-376 · Holiday list date range

`validation` · trigger `validate` · applies to Holiday List · confidence high

The end date may not be before the start date, and every holiday must lie between them, both inclusive.

**Refused when**

- The end date precedes the start date.
- A holiday lies outside the list period.

**Evidence** [holiday_list.py L126–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L126-L136) `HolidayList.validate_days`

---

<a id="e-setup-377"></a>

### E-SETUP-377 · Total holidays with half days

`calculation` · trigger `validate; get_weekly_off_dates, get_local_holidays, clear_table; client` · applies to Holiday List · confidence high

The total counts 0.5 for each half-day row and 1 for every other row, weekly offs included. The form recomputes the same total on refresh and when a row is added, removed or has its half-day flag changed. Choosing a start date on the form also fills an empty end date, as described in [E-SETUP-423](/kb/rules/e-setup-4/#e-setup-423).

**Formula**

total_holidays = sum(0.5 if is_half_day else 1)

**Evidence** [holiday_list.py L49–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L49-L50) `HolidayList.update_total_holidays`; [holiday_list.js L4–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.js#L4-L11) `<module>`; [holiday_list.js L4–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.js#L4-L15) `<module>`; [holiday_list.js L28–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.js#L28-L33) `<module>`; [holiday_list.js L53–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.js#L53-L63) `<module>`

**Tests cited** `TestHolidayList.test_total_holidays_includes_half_days`

---

<a id="e-setup-378"></a>

### E-SETUP-378 · Duplicate holiday dates refused

`validation` · trigger `validate` · applies to Holiday List · confidence high

Two rows of a holiday list may not carry the same date, comparing calendar dates whether entered as text or dates.

**Refused when**

- A holiday date appears more than once.

**Evidence** [holiday_list.py L165–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L165-L173) `HolidayList.validate_duplicate_date`; [holiday_list.py L123–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L123-L124) `HolidayList.get_holidays`

**Tests cited** `TestHolidayList.test_duplicate_date_on_saved_list_with_string_date`

---

<a id="e-setup-379"></a>

### E-SETUP-379 · Holidays are sorted by date

`state` · trigger `validate` · applies to Holiday List · confidence high

Rows are ordered by date ascending and renumbered starting at 1.

**Evidence** [holiday_list.py L118–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L118-L121) `HolidayList.sort_holidays`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-380"></a>

### E-SETUP-380 · Adding weekly off days

`automation` · trigger `api:HolidayList.get_weekly_off_dates (form button)` · applies to Holiday List · confidence high

A weekly off day must be selected. Every date of that weekday from the first occurrence on or after the start date up to and including the end date, stepping 7 days, that is not yet listed, is appended with the weekday name as description, marked as weekly off and with the list's half-day flag. The total is updated; nothing is saved by the method.

**Refused when**

- No weekly off day is selected.

**Edge cases**

- An empty start or end date is read as today.
- Dates already listed are skipped whatever their description or flags.

**Evidence** [holiday_list.py L52–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L52-L73) `HolidayList.get_weekly_off_dates`; [holiday_list.py L138–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L138-L158) `HolidayList.get_weekly_off_date_list`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

**Tests cited** `TestHolidayList.test_weekly_off`, `TestHolidayList.test_weekly_off_updates_total_without_saving`

---

<a id="e-setup-381"></a>

### E-SETUP-381 · Countries offered for public holidays

`integration` · trigger `api:erpnext.setup.doctype.holiday_list.holiday_list.HolidayList.get_supported_countries` · applies to Holiday List · confidence high

The method returns the countries supported by the holiday data library, each with its name in the user's language (the code when no name is known), and their subdivisions.

**Evidence** [holiday_list.py L75–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L75-L87) `HolidayList.get_supported_countries`; [holiday_list.py L235–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L235-L239) `local_country_name`

**Tests cited** `TestHolidayList.test_localized_country_names`

---

<a id="e-setup-382"></a>

### E-SETUP-382 · Full holiday check

`calculation` · trigger `called-by: project task date shifting and appointment holiday check` · applies to Holiday List · confidence high

A date, today by default, is a holiday of a list when the list has a row on it that is not a half day. Without a list the answer is no. The lookup is cached. The project caller moves a date forward one day at a time while it is a holiday of the project's list, or else of the company default list.

**Evidence** [holiday_list.py L207–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L207-L218) `is_holiday`; [project.py L186–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L186-L192) `Project.update_if_holiday`

---

<a id="e-setup-383"></a>

### E-SETUP-383 · Half holiday check

`calculation` · trigger `called-by:no caller found in this application` · applies to Holiday List · confidence high

A date, today by default, is a half holiday when the list has a half-day row on it; without a list the answer is no.

**Evidence** [holiday_list.py L221–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L221-L232) `is_half_holiday`

---

<a id="e-setup-384"></a>

### E-SETUP-384 · Records linked from a holiday list

`data-model` · trigger `client: holiday list dashboard` · applies to Holiday List, Company, Employee, Workstation, Service Level Agreement · confidence high

The holiday list dashboard shows Companies (through `default_holiday_list`), Employees, Workstations and Service Level Agreements that use the list.

**Evidence** [holiday_list_dashboard.py L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list_dashboard.py#L1-L13) `get_data`

---

<a id="e-setup-385"></a>

### E-SETUP-385 · Seeding the standard delivery terms

`automation` · trigger `after_install; patch create_incoterms_and_migrate_shipment` · applies to Incoterm · confidence high

At installation each row of the bundled file of delivery terms (code and title) is inserted as an Incoterm unless one with that code exists.

**Evidence** [incoterm.py L25–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/incoterm/incoterm.py#L25-L38) `create_incoterms`; [install.py L34–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L34-L34) `after_install`; [create_incoterms_and_migrate_shipment.py L3–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v14_0/create_incoterms_and_migrate_shipment.py#L3-L7) `<module>`

---

<a id="e-setup-386"></a>

### E-SETUP-386 · Default parent of an item group

`defaulting` · trigger `validate` · applies to Item Group · confidence high

Outside test runs, a group without a parent is placed under the first top-level group node (lowest left boundary) unless it is that node. Its default rows and tax rows are then validated.

**Evidence** [item_group.py L34–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L34-L42) `ItemGroup.validate`

---

<a id="e-setup-387"></a>

### E-SETUP-387 · No duplicate item tax template per tax category

`validation` · trigger `validate` · applies to Item Group · confidence high

Among the tax rows of an item group, the pair of item tax template and tax category may appear only once. Rows without a template are ignored.

**Refused when**

- A tax template is entered twice for the same tax category.

**Evidence** [item_group.py L44–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L44-L57) `ItemGroup.check_item_tax`

---

<a id="e-setup-388"></a>

### E-SETUP-388 · Item group default rows

`validation` · trigger `validate` · applies to Item Group · confidence high

The default rows of an item group follow the rules of item defaults. No two rows may name the same company. Each linked warehouse, cost center or account that has a company must belong to the company of the row. A default inventory account must be a Stock account that is not a group. The purchase expense account, its contra account, the account for expenses added to stock and its contra account must each be in the default currency of the row's company.

**Refused when**

- Two default rows name one company.
- A linked warehouse, cost center or account belongs to another company.
- The default inventory account is a group or not of account type Stock.
- One of the four expense pair accounts is not in the company currency.

**Evidence** [item_group.py L71–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L71-L74) `ItemGroup.validate_item_group_defaults`; [item.py L1929–1934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1929-L1934) `validate_item_defaults`; [item.py L1937–1958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1937-L1958) `validate_item_default_company_links`; [item.py L1965–1985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1965-L1985) `validate_expense_pair_account_currency`; [item.py L1989–2001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1989-L2001) `validate_default_inventory_account`

---
