---
title: "E-SETUP: rules 241 to 360"
description: "Rule catalogue for Company, masters, authorisation and setup, part 3 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 5 for [Company, masters, authorisation and setup](/kb/setup-crm/e-setup/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-setup-241"></a>

### E-SETUP-241 · Data removed when a company without ledger history is deleted

`state` · trigger `on_trash` · applies to Company, Account, Cost Center, Budget, Warehouse · confidence high

If no GL Entry of any status exists for the company, its accounts, cost centers, budgets with their budget accounts and party account rows are deleted directly from the database. If no Stock Ledger Entry exists, item reorder rows for its warehouses are removed, references to them as warehouse group are cleared and the warehouses are deleted. When ledger entries exist, the respective records are kept.

**Porting notes**

- Rows are deleted without document hooks or link checks.

**Evidence** [company.py L885–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L885-L900) `Company.on_trash`

**Tests cited** `TestCompany.test_company_deletion_clears_item_reorder_rows`

---

<a id="e-setup-242"></a>

### E-SETUP-242 · Settings and templates removed with a company

`state` · trigger `on_trash` · applies to Company, Global Defaults, Item Default, Department · confidence high

Deleting a company also clears it as a user default, deletes its Mode of Payment Account and Item Default rows, blanks the default company in Global Defaults and the company in Chart of Accounts Importer, and deletes its departments, tax withholding account rows and transaction deletion records. Its sales and purchase tax templates and item tax templates are deleted with their detail rows, including Item Tax rows that point to a deleted item tax template.

**Evidence** [company.py L902–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L902-L937) `Company.on_trash`

---

<a id="e-setup-243"></a>

### E-SETUP-243 · Final cleanup on company deletion

`state` · trigger `on_trash` · applies to Company, Process Deferred Accounting, Purchase Receipt · confidence high

If the company has no GL Entry, its Process Deferred Accounting records are deleted. If the deleted company had provisional accounting for non-stock items enabled, the provisional expense field visibility is recalculated as if it were disabled.

**Evidence** [company.py L939–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L939-L944) `Company.on_trash`

---

<a id="e-setup-244"></a>

### E-SETUP-244 · Names suffixed with the company abbreviation

`naming` · trigger `called-by:CostCenter.before_rename` · applies to Cost Center, Company · confidence high

The name is split at every occurrence of a space, hyphen, space. If the last part does not equal the company abbreviation, ignoring letter case, the abbreviation is appended with the same separator; otherwise the name is unchanged.

**Evidence** [company.py L955–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L955-L962) `get_name_with_abbr`; [cost_center.py L125–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L125-L129) `CostCenter.before_rename`

---

<a id="e-setup-245"></a>

### E-SETUP-245 · Country-specific company setup

`integration` · trigger `called-by:Company.on_update and the chart of accounts importer` · applies to Company · confidence high

The system calls the setup routine of the regional module named after the country, passing the company and false. A country without such a module (an import error) is silently ignored. Any other failure is logged and reported as a failure to set up the country defaults, which stops the operation.

**Refused when**

- The country setup routine fails for a reason other than a missing module.

**Evidence** [company.py L965–977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L965-L977) `install_country_fixtures`; [company.py L451–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L451-L453) `Company.on_update`

---

<a id="e-setup-246"></a>

### E-SETUP-246 · Current month sales total of a company

`calculation` · trigger `called-by:Sales Invoice on_submit and on_cancel, and the daily company sales job` · applies to Company, Sales Invoice · confidence high

The current month total is the sum of `base_grand_total`, in company currency, of submitted Sales Invoices of the company that are not opening entries and are dated from the first to the last day of the current month. No invoices give 0. The result is stored in `total_monthly_sales` without touching the modification time. Sales Invoice submit and cancel call it when Selling Settings `sales_update_frequency` is Each Transaction.

**Formula**

total_monthly_sales = sum(base_grand_total) for the current month

**Evidence** [company.py L980–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L980-L1015) `update_company_current_month_sales`; [sales_invoice.py L631–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L631-L632) `SalesInvoice.on_submit`; [sales_invoice.py L772–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L772-L773) `SalesInvoice.on_cancel`

**Tests cited** `TestCompany.test_opening_invoice_does_not_count_as_monthly_sales`

---

<a id="e-setup-247"></a>

### E-SETUP-247 · Monthly sales history of a company

`calculation` · trigger `scheduler:daily_maintenance` · applies to Company, Sales Invoice · confidence high

The monthly history sums `base_grand_total` by month and year of `posting_date` over all submitted, non-draft, non-opening Sales Invoices of the company, with no date limit, applying the running user's permissions. The result is stored as JSON in `sales_monthly_history`.

**Evidence** [company.py L1018–1027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1018-L1027) `update_company_monthly_sales`; [goal.py L35–50](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/goal.py#L35-L50) `get_monthly_results`

---

<a id="e-setup-248"></a>

### E-SETUP-248 · Cached annual transaction history

`automation` · trigger `called-by:daily company history job and the company timeline` · applies to Company · confidence high

The annual transaction counts of a company are recomputed and stored as JSON in `transactions_annual_history`. The change is committed immediately only when the caller asks for it and the system is not running tests.

**Evidence** [company.py L1030–1036](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1030-L1036) `update_transactions_annual_history`

---

<a id="e-setup-249"></a>

### E-SETUP-249 · Daily refresh of company sales figures

`automation` · trigger `scheduler:daily_maintenance` · applies to Company · confidence high

The daily maintenance job lists the companies and, for each, refreshes the monthly sales history and the annual transaction history, and also the current month total when the refresh condition on the sales update frequency holds. All changes are committed at the end of the run.

**Evidence** [company.py L1039–1050](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1039-L1050) `cache_companies_monthly_sales_history`; [hooks.py L569–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L577) `<module>`

---

<a id="e-setup-250"></a>

### E-SETUP-250 · When the scheduled job refreshes the month total

`automation` · trigger `called-by:cache_companies_monthly_sales_history` · applies to Company, Selling Settings · confidence high

With Selling Settings `sales_update_frequency` set to Daily the month total is refreshed on every run. With Monthly it is refreshed only when today is day 1 of the month. Any other value, including Each Transaction, skips it.

**Settings**

- Selling Settings `sales_update_frequency` chooses when the total is refreshed.

**Evidence** [company.py L1053–1059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1053-L1059) `_should_refresh_total_monthly_sales`

---

<a id="e-setup-251"></a>

### E-SETUP-251 · Company tree listing

`report` · trigger `api:erpnext.setup.doctype.company.company.get_children` · applies to Company · confidence high

The tree view lists companies whose `parent_company` equals the requested parent; with no parent or All Companies it lists companies without a parent. The caller's permissions apply. Each entry gives the company name and whether it is a group.

**Evidence** [company.py L1062–1075](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1062-L1075) `get_children`; [company_tree.js L2–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company_tree.js#L2-L4) `<module>`

---

<a id="e-setup-252"></a>

### E-SETUP-252 · Adding a company from the tree view

`integration` · trigger `api:erpnext.setup.doctype.company.company.add_node` · applies to Company · confidence high

The POST-only method builds a record from the submitted form values, forces its type to Company, turns a parent of All Companies into no parent and inserts it with normal permission checks and validation.

**Evidence** [company.py L1078–1092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1078-L1092) `add_node`

---

<a id="e-setup-253"></a>

### E-SETUP-253 · Yearly activity counts for the company timeline

`calculation` · trigger `called-by:update_transactions_annual_history` · applies to Company, Quotation, Sales Order, Delivery Note, Sales Invoice, Issue, Project · confidence medium

Activity is counted over Quotations and Sales Orders by transaction date, Delivery Notes and Sales Invoices by posting date, and Issues and Projects by creation time, for the company, of any document status, dated after the date one year before today. Rows are grouped by that date value and each group is keyed by the timestamp of its calendar day.

**Edge cases**

- Issues and Projects are grouped by their full creation time, so several groups on one day map to the same key and only the last count of that day is kept.

**Evidence** [company.py L1095–1148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1095-L1148) `get_all_transactions_annual_history`; [data.py L377–381](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L377-L381) `get_timestamp`

---

<a id="e-setup-254"></a>

### E-SETUP-254 · Company dashboard timeline data

`report` · trigger `client: company dashboard heat map (framework timeline request)` · applies to Company · confidence high

The timeline reads the cached annual history of the company. If it is empty, has no opening brace or cannot be parsed, the history is recomputed, committed and read again, returning an empty mapping if still unusable. Otherwise the cached mapping is returned as stored.

**Evidence** [company.py L1151–1167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1151-L1167) `get_timeline_data`; [notifications.py L306–309](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/notifications.py#L306-L309) `_get_linked_document_counts`

---

<a id="e-setup-255"></a>

### E-SETUP-255 · Default address of a company

`defaulting` · trigger `api:erpnext.setup.doctype.company.company.get_default_company_address; client: company address on sales documents and Dunning` · applies to Company, Address · confidence high

The method accepts a sort key of `is_primary_address` or `is_shipping_address` and returns nothing for any other key. The caller needs select permission on the named company. Among all enabled addresses linked to the company, an existing address given by the caller is kept if it is one of them; otherwise the first address with the highest value of the sort flag is returned, or nothing if the company has none.

**Refused when**

- The caller lacks select permission on the company.

**Edge cases**

- An address is returned even when none carries the requested flag.
- The query has no ordering, so ties are resolved by database order.

**Evidence** [company.py L1170–1199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1170-L1199) `get_default_company_address`; [sales_common.js L133–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L133-L150) `<module>`

**Tests cited** `TestCompany.test_primary_address`

---

<a id="e-setup-256"></a>

### E-SETUP-256 · Billing and shipping addresses for buying documents

`defaulting` · trigger `api:erpnext.setup.doctype.company.company.get_billing_shipping_address; client: company change on buying documents` · applies to Company, Address · confidence high

The method returns a primary address, chosen by the company default address logic with the current billing address as the preferred existing one, and a shipping address chosen likewise with the current shipping address. When the company changes on a buying form that has a billing address field, the form writes the billing address, and writes the shipping address only if the field exists and no item row is delivered by the supplier.

**Evidence** [company.py L1202–1207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1202-L1207) `get_billing_shipping_address`; [buying.js L172–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L172-L196) `<module>`

---

<a id="e-setup-257"></a>

### E-SETUP-257 · Requesting deletion of all transactions of a company

`permission` · trigger `api:erpnext.setup.doctype.company.company.create_transaction_deletion_request` · applies to Company, Transaction Deletion Record · confidence high

The POST-only method requires the System Manager role and delete permission on the company. It refuses if any submitted Transaction Deletion Record, for any company, is Running or Queued. It then inserts a record for the company without permission checks, generates the list of document types to delete, reloads it, submits it and shows a link to it.

**Refused when**

- The caller is not a System Manager.
- The caller lacks delete permission on the company.
- Another deletion is queued or running.

**Evidence** [company.py L1210–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1210-L1235) `create_transaction_deletion_request`; [transaction_deletion_record.py L1292–1311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1292-L1311) `is_deletion_doc_running`

---

<a id="e-setup-258"></a>

### E-SETUP-258 · Company dashboard configuration

`report` · trigger `client: company dashboard` · applies to Company · confidence high

The company dashboard shows a sales goal graph summing `base_grand_total` of submitted, non-opening Sales Invoices by posting date, compared with `monthly_sales_target`, using `total_monthly_sales` as the current total and `sales_monthly_history` as history. It also groups links to Quotation; Sales Order, Delivery Note and Sales Invoice; Issue; and Project.

**Evidence** [company_dashboard.py L4–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company_dashboard.py#L4-L27) `get_data`

---

<a id="e-setup-259"></a>

### E-SETUP-259 · Name of a currency exchange record

`naming` · trigger `autoname` · applies to Currency Exchange · confidence high

An empty date is set to today. The name is the date in year-month-day form, the source currency and the target currency joined by hyphens, followed by a purpose: Selling when only selling is ticked, Buying when only buying is ticked, and Selling-Buying otherwise.

**Evidence** [currency_exchange.py L29–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/currency_exchange/currency_exchange.py#L29-L46) `CurrencyExchange.autoname`

---

<a id="e-setup-260"></a>

### E-SETUP-260 · Currency exchange record validity

`validation` · trigger `validate` · applies to Currency Exchange · confidence high

The exchange rate (`exchange_rate`) must be greater than 0, the two currencies must differ, and the record must be applicable to buying or to selling.

**Refused when**

- The exchange rate is not greater than 0.
- Source and target currency are the same.
- Neither buying nor selling is ticked.

**Evidence** [currency_exchange.py L48–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/currency_exchange/currency_exchange.py#L48-L55) `CurrencyExchange.validate`

---

<a id="e-setup-261"></a>

### E-SETUP-261 · Customer group tree position and name

`validation` · trigger `validate` · applies to Customer Group · confidence high

An empty parent is set to the root of the Customer Group tree unless this group is the root. The group may not have the same name as a Customer. An existing leaf group cannot be turned into a group while customers are assigned to it.

**Refused when**

- A Customer exists with the same name.
- A leaf group with customers is marked as a group.

**Evidence** [customer_group.py L40–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L40-L50) `CustomerGroup.validate`; [utils.py L275–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L275-L282) `set_root_as_default_parent`

**Tests cited** `TestCustomerGroup.test_leaf_with_customers_cannot_become_group`

---

<a id="e-setup-262"></a>

### E-SETUP-262 · Party account rows of a customer group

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

<a id="e-setup-263"></a>

### E-SETUP-263 · Customer group credit limits and price list

`validation` · trigger `validate` · applies to Customer Group · confidence high

Only one credit limit row is allowed per company. A default price list, if set, must be marked as a selling price list.

**Refused when**

- A company has two credit limit rows.
- The default price list is not a selling price list.

**Evidence** [customer_group.py L52–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L52-L58) `CustomerGroup.validate`; [price_list.py L148–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L148-L154) `validate_default_price_list_side`

**Tests cited** `TestCustomerGroup.test_duplicate_credit_limit_company`, `TestCustomerGroup.test_buying_price_list_cannot_be_group_default`

---

<a id="e-setup-264"></a>

### E-SETUP-264 · Receivable and advance accounts share one currency

`validation` · trigger `validate` · applies to Customer Group · confidence high

In each accounts row where both the receivable account and the advance account have a currency, the two account currencies must be equal. Rows with only one of the accounts are not compared.

**Refused when**

- The two accounts of a row are in different currencies.

**Evidence** [customer_group.py L60–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L60-L88) `CustomerGroup.validate_currency_for_receivable_and_advance_account`

---

<a id="e-setup-265"></a>

### E-SETUP-265 · Customer group rename and single root

`validation` · trigger `before_rename, on_update` · applies to Customer Group · confidence high

Renaming runs the tree checks first and is refused when a Customer already has the new name, after trimming spaces. After each save the tree position is updated and a group without a parent is refused if more than one root would exist.

**Refused when**

- The new name is already used by a Customer.
- The save would create a second root.

**Evidence** [customer_group.py L90–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L90-L94) `CustomerGroup.before_rename`; [customer_group.py L96–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L96-L98) `CustomerGroup.on_update`; [nestedset.py L396–399](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L396-L399) `NestedSet.validate_one_root`

**Tests cited** `TestCustomerGroup.test_group_name_cannot_match_customer_on_insert_or_rename`

---

<a id="e-setup-266"></a>

### E-SETUP-266 · Ancestors of a customer group

`report` · trigger `called-by:tax rule matching` · applies to Customer Group, Tax Rule · confidence high

Given a customer group, the system returns that group and all its ancestors, found by tree boundaries (`lft` not greater, `rgt` not smaller), ordered from the root downwards. Tax rule matching uses the list for the customer group key.

**Evidence** [customer_group.py L101–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L101-L108) `get_parent_customer_groups`; [tax_rule.py L227–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L227-L229) `get_tax_template`

---

<a id="e-setup-267"></a>

### E-SETUP-267 · Index for customer group tree searches

`data-model` · trigger `called-by:schema update of Customer Group` · applies to Customer Group · confidence high

The Customer Group table has an index on the tree boundary columns `lft` and `rgt`.

**Evidence** [customer_group.py L111–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L111-L112) `on_doctype_update`

---

<a id="e-setup-268"></a>

### E-SETUP-268 · Department naming with company abbreviation

`naming` · trigger `autoname` · applies to Department · confidence high

A department with a company is named by its department name, a space, a hyphen, a space and the company abbreviation (`abbr`). Without a company the name is the department name.

**Evidence** [department.py L35–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L35-L39) `Department.autoname`; [department.py L79–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L79-L82) `get_abbreviated_name`

---

<a id="e-setup-269"></a>

### E-SETUP-269 · Department company and parent rules

`validation` · trigger `validate` · applies to Department · confidence high

The company of an existing department cannot be changed. An empty parent is set to the root department if one exists. The parent, when found, must be a group and, if it has a company, the same company as the child.

**Refused when**

- The company of an existing department is changed.
- The parent department is not a group.
- The parent belongs to another company.

**Evidence** [department.py L41–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L41-L57) `Department.validate`

**Tests cited** `TestDepartment.test_parent_must_be_group_in_same_company`, `TestDepartment.test_company_is_immutable_and_rename_keeps_suffix`

---

<a id="e-setup-270"></a>

### E-SETUP-270 · Department rename keeps the company suffix

`naming` · trigger `before_rename` · applies to Department · confidence high

If a new department name does not already end with the company abbreviation suffix, the suffix is appended before renaming.

**Open questions**

- For a department without a company the code still looks up an abbreviation and appends a suffix; the value used in that case depends on the framework lookup.

**Evidence** [department.py L59–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L59-L64) `Department.before_rename`

**Tests cited** `TestDepartment.test_company_is_immutable_and_rename_keeps_suffix`

---

<a id="e-setup-271"></a>

### E-SETUP-271 · Department tree maintenance and deletion

`state` · trigger `on_update, on_trash` · applies to Department · confidence high

After a save the tree positions are updated, except during bulk creation or the setup wizard. Deleting a department runs the tree deletion checks and removes the references to it from calendar events. The table is indexed on `lft` and `rgt`.

**Evidence** [department.py L66–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L66-L68) `Department.on_update`; [department.py L70–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L70-L72) `Department.on_trash`; [department.py L75–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L75-L76) `on_doctype_update`

**Tests cited** `TestDepartment.test_remove_department_data`

---

<a id="e-setup-272"></a>

### E-SETUP-272 · Department tree listing

`report` · trigger `api:erpnext.setup.doctype.department.department.get_children` · applies to Department · confidence high

When the requested company equals the parent value, the list holds only the root department. With a company and another parent, it holds that parent's children of that company; without a company, all children of the parent. Disabled departments are left out unless requested. The caller's permissions apply and results are ordered by name.

**Evidence** [department.py L85–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L85-L107) `get_children`; [department_tree.js L2–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department_tree.js#L2-L4) `<module>`

---

<a id="e-setup-273"></a>

### E-SETUP-273 · Adding a department from the tree view

`integration` · trigger `api:erpnext.setup.doctype.department.department.add_node` · applies to Department · confidence high

The POST-only method builds a record from the submitted values, forces its type to Department, drops a parent equal to the company name (the company pseudo-node) and inserts it with normal permissions and validation.

**Evidence** [department.py L110–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L110-L124) `add_node`

---

<a id="e-setup-274"></a>

### E-SETUP-274 · Driver licence dates

`validation` · trigger `validate` · applies to Driver · confidence high

When both the issuing date and the expiry date of the licence are given, the expiry date must not be earlier than the issuing date; equal dates are accepted.

**Refused when**

- The expiry date precedes the issuing date.

**Evidence** [driver.py L38–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.py#L38-L40) `Driver.validate`

**Tests cited** `TestDriver.test_expiry_cannot_precede_issuing_date`

---

<a id="e-setup-275"></a>

### E-SETUP-275 · Driver user follows the employee

`defaulting` · trigger `validate` · applies to Driver, Employee · confidence high

If the driver's employee has a user, the driver `user` is set to it, replacing any manual value. Otherwise, if the previously saved employee existed, the employee changed, the user was not changed in this save and it equals the previous employee's user, the driver user is cleared. A manually chosen user is kept.

**Evidence** [driver.py L42–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.py#L42-L54) `Driver.validate`

**Tests cited** `TestDriver.test_employee_user_sync_and_manual_user`, `TestDriver.test_employee_change_only_clears_inherited_user`

---

<a id="e-setup-276"></a>

### E-SETUP-276 · New transporter brings its default address

`defaulting` · trigger `validate` · applies to Driver, Supplier, Address · confidence high

When a transporter is set and has changed, and no address was supplied in the same save (on a new record, the address is empty; on an existing one, unchanged), the driver `address` becomes the supplier's default primary address. That is the first enabled address linked to the supplier, ordered by the primary flag descending, or empty if none exists.

**Evidence** [driver.py L56–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.py#L56-L64) `Driver.set_transporter_address`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `get_default_address`

**Tests cited** `TestDriver.test_transporter_brings_its_default_address`

---

<a id="e-setup-277"></a>

### E-SETUP-277 · Email digest period and currency on load

`defaulting` · trigger `called-by:every load of an Email Digest` · applies to Email Digest · confidence high

When a digest is loaded, its reporting period and comparison period are derived from the frequency, the account list cache is emptied and the currency is set to the default currency of its company. Daily reports yesterday and compares with the day before. Weekly reports the previous Monday to Sunday and compares with the week before. Other frequencies report the previous calendar month and compare with the month before it.

**Evidence** [email_digest.py L78–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L78-L84) `EmailDigest.__init__`; [email_digest.py L944–963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L944-L963) `EmailDigest.get_from_to_date`; [email_digest.py L965–977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L965-L977) `EmailDigest.set_dates`

---

<a id="e-setup-278"></a>

### E-SETUP-278 · Digest recipients must be enabled system users

`validation` · trigger `validate` · applies to Email Digest · confidence high

Every recipient row must name a user who is enabled and of type System User. The eligible set is read from the users named in the rows; with no rows it is empty.

**Refused when**

- A recipient row names a user who is not an enabled System User.

**Evidence** [email_digest.py L86–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L86-L92) `EmailDigest.validate`; [email_digest.py L94–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L94-L104) `EmailDigest.get_eligible_recipients`

**Tests cited** `TestEmailDigest.test_recipient_must_be_enabled_system_user_on_save`

---

<a id="e-setup-279"></a>

### E-SETUP-279 · Manual sending of a digest

`integration` · trigger `api:erpnext.setup.doctype.email_digest.email_digest.EmailDigest.send` · applies to Email Digest · confidence high

A user with read access to the digest can send it through a POST call. It runs the recipient loop without the continue-on-error option, so the first failure is raised to the caller.

**Refused when**

- The caller lacks read permission on the digest.

**Evidence** [email_digest.py L106–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L106-L108) `EmailDigest.send`; [handler.py L321–329](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L321-L329) `run_doc_method`

---

<a id="e-setup-280"></a>

### E-SETUP-280 · Recipient loop with per-recipient rollback

`automation` · trigger `called-by:EmailDigest.send and the scheduled digest job` · applies to Email Digest · confidence high

Rows whose user is no longer eligible are skipped. Each other recipient is processed inside a database savepoint. On failure the work for that recipient is rolled back; the error is then raised, or, when the caller asked to continue on errors, logged and the next recipient is processed. The scheduled job asks to continue and runs a digest only on its next sending date.

**Evidence** [email_digest.py L110–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L110-L122) `EmailDigest._send`; [email_digest.py L1045–1058](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1045-L1058) `send`; [hooks.py L569–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L595) `<module>`

**Tests cited** `TestEmailDigest.test_send_skips_recipients_who_are_no_longer_eligible`, `TestEmailDigest.test_scheduler_continues_after_a_digest_fails`

---

<a id="e-setup-281"></a>

### E-SETUP-281 · Each digest is rendered as its recipient

`permission` · trigger `called-by:EmailDigest._send` · applies to Email Digest · confidence high

For each recipient the session is switched to that user. If the user may not receive the financial cards of this digest, nothing is sent; otherwise the content is rendered with that user's permissions. The original session and request values are restored in all cases. A non-empty message is emailed with a subject made of the frequency followed by the word Digest, referencing the digest and offering unsubscribe.

**Evidence** [email_digest.py L124–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L124-L144) `EmailDigest.send_to_recipient`

**Tests cited** `TestEmailDigest.test_send_renders_each_recipients_todos`, `TestEmailDigest.test_send_isolates_private_calendar_events`

---

<a id="e-setup-282"></a>

### E-SETUP-282 · Company-wide cards require sight of all company records

`permission` · trigger `called-by:EmailDigest.send_to_recipient` · applies to Email Digest, Account, GL Entry, Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Quotation · confidence high

Each enabled card needs certain document types: the income, expense, bank, credit, invoiced and payables cards need Account and GL Entry; order cards need Sales Order or Purchase Order; invoice cards need the invoice type; new and pending quotation cards need Quotation. If no card is enabled the recipient passes. Otherwise the recipient needs read access to the company and to each needed type, and the number of company records visible to the recipient must equal the total number for the company; any shortfall blocks the whole digest.

**Evidence** [email_digest.py L146–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L146-L191) `EmailDigest.can_receive_financial_cards`

**Tests cited** `TestEmailDigest.test_company_totals_are_not_sent_without_transaction_access`, `TestEmailDigest.test_financial_cards_require_company_and_record_access`

---

<a id="e-setup-283"></a>

### E-SETUP-283 · Rendering guard for account permission flag

`permission` · trigger `called-by:EmailDigest.send_to_recipient and the digest preview` · applies to Email Digest · confidence high

Building the digest content restores the request flag that ignores account permissions (`ignore_account_permission`) to its earlier value even if rendering fails.

**Evidence** [email_digest.py L193–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L193-L199) `EmailDigest.get_msg_html`

**Tests cited** `TestEmailDigest.test_render_failure_restores_user_and_account_permission_flag`

---

<a id="e-setup-284"></a>

### E-SETUP-284 · Sections included in the digest

`report` · trigger `called-by:EmailDigest.get_msg_html` · applies to Email Digest · confidence high

The content always holds the title, style and accounting cards and a random quote. Calendar events with their count, the to-do list and count, open notifications, the issue list and count, the project list and count and overdue purchase order items are added only when the matching option is ticked. The result is rendered from the default digest template, which shows the quote only when `add_quote` is set.

**Evidence** [email_digest.py L201–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L201-L237) `EmailDigest._get_msg_html`; [default.html L177–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/templates/default.html#L177-L179) `<module>`

---

<a id="e-setup-285"></a>

### E-SETUP-285 · Digest titles and presentation

`report` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest · confidence high

Daily digests are titled as daily reminders, Weekly as a summary of the week and Monthly as a summary of the month, each with a matching subtitle. Fixed colour and spacing styles are placed in the rendering context; they carry no business meaning.

**Evidence** [email_digest.py L239–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L239-L249) `EmailDigest.set_title`; [email_digest.py L251–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L251-L261) `EmailDigest.set_style`

---

<a id="e-setup-286"></a>

### E-SETUP-286 · Open notification counts in the digest

`report` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest · confidence high

The open counts per document type of the current user are sorted ascending by count and zero counts are dropped. Each entry carries the document type, count and a link to its list.

**Evidence** [email_digest.py L263–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L263-L273) `EmailDigest.get_notifications`

---

<a id="e-setup-287"></a>

### E-SETUP-287 · Upcoming calendar events in the digest

`report` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest, Event · confidence high

Events are taken from today to today for a daily digest, to one week ahead for Weekly and to one month ahead for Monthly, using the event lookup of the current user. Each gets formatted start and end times (end only when set), a formatted date and a link; the number of events is counted.

**Evidence** [email_digest.py L275–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L275-L291) `EmailDigest.get_calendar_events`; [email_digest.py L1122–1130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1122-L1130) `get_future_date_for_calendaer_event`

---

<a id="e-setup-288"></a>

### E-SETUP-288 · Open to-do items and count

`report` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest, ToDo · confidence medium

The list holds up to 20 Open ToDo records that the user owns or assigned, ordered by priority High, Medium, Low and then by date ascending, each with a link. The count covers all such records without the limit. Without a given user the session user is used.

**Edge cases**

- A record with an empty or other priority sorts before High in this ordering.

**Evidence** [email_digest.py L293–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L293-L309) `EmailDigest.get_todo_list`; [email_digest.py L311–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L311-L320) `EmailDigest.get_todo_count`

---

<a id="e-setup-289"></a>

### E-SETUP-289 · Open issues in the digest

`report` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest, Issue · confidence high

Only users who can read Issue see them. The list holds up to 10 issues with status Replied or Open, oldest first, filtered by the user's permissions, each with a link; without access the list is absent. The count of all visible Open or Replied issues is shown separately and is 0 without access.

**Evidence** [email_digest.py L322–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L322-L342) `EmailDigest.get_issue_list`; [email_digest.py L344–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L344-L350) `EmailDigest.get_issue_count`

**Tests cited** `TestEmailDigest.test_issue_list_and_count_respect_customer_permissions`, `TestEmailDigest.test_issue_count_is_hidden_without_read_permission`

---

<a id="e-setup-290"></a>

### E-SETUP-290 · Open external projects in the digest

`report` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest, Project · confidence high

Only users who can read Project see them. The list holds up to 10 projects with status Open and project type External, oldest first, with links, and is empty without access. The count of all such visible projects is shown separately and is 0 without access.

**Evidence** [email_digest.py L352–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L352-L372) `EmailDigest.get_project_list`; [email_digest.py L374–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L374-L382) `EmailDigest.get_project_count`

**Tests cited** `TestEmailDigest.test_project_list_is_hidden_without_read_permission`

---

<a id="e-setup-291"></a>

### E-SETUP-291 · Accounting cards ignore account permissions while being built

`permission` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest, Account · confidence high

While the accounting cards are computed the flag `ignore_account_permission` is switched on, and it is restored afterwards, also on failure. Access is controlled beforehand by the recipient check.

**Evidence** [email_digest.py L384–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L384-L391) `EmailDigest.set_accounting_cards`

---

<a id="e-setup-292"></a>

### E-SETUP-292 · Accounting cards: selection, change indicator and formatting

`calculation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest · confidence high

Cards are produced in a fixed order for each ticked option: income, expenses booked, income and expense year to date, bank balance, credit balance, invoiced amount, payables, sales and purchase orders to bill, sales and purchase orders, orders to deliver and to receive, sales and purchase invoices, new and pending quotations. When the card has a non-zero previous value, the change is the difference divided by the previous value times 100, truncated to a whole number; a negative result is marked as a loss and others get a plus sign. Amounts are formatted in the company currency as absolute values, except bank and credit balances which keep the sign; the credit balance and its previous value are multiplied by -1 first for display.

**Edge cases**

- With a negative previous value the sign of the change percentage is inverted, because the difference is divided by the signed previous value.
- A previous value of zero shows no change indicator.

**Formula**

change % = int((value - last_value) / last_value x 100)

**Evidence** [email_digest.py L393–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L393-L440) `EmailDigest._set_accounting_cards`; [email_digest.py L453–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L453-L461) `EmailDigest._set_accounting_cards`; [email_digest.py L997–1001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L997-L1001) `EmailDigest.fmt_money`

---

<a id="e-setup-293"></a>

### E-SETUP-293 · Billed and delivered percentages on cards

`calculation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest · confidence medium

If a card supplies a billed value, the billed percentage is that value divided by the card value times 100, truncated. If it supplies a delivered value, the same calculation gives a percentage labelled as delivered only for the key `pending_sales_orders` and as received otherwise. Only the pending-orders summary returns these values, and its keys are not in the card list, so no card built by this list shows them.

**Formula**

percentage = int(part / value x 100)

**Evidence** [email_digest.py L396–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L396-L415) `EmailDigest._set_accounting_cards`; [email_digest.py L442–451](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L442-L451) `EmailDigest._set_accounting_cards`; [email_digest.py L832–857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L832-L857) `EmailDigest.get_summary_of_pending`; [email_digest.py L817–818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L817-L818) `EmailDigest.get_pending_sales_orders`

---

<a id="e-setup-294"></a>

### E-SETUP-294 · Card caching attempt

`automation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest · confidence medium

A computed card is stored in the cache for 24 hours under a key made of company, frequency, card and period start, and a cached card is used instead of recomputing. The read uses the raw key while the store adds a database-name prefix to the key, so as written the stored entry is not found and each digest recomputes its cards.

**Open questions**

- Whether the deployed cache client maps the raw read to the prefixed key could not be run; the code shows no such mapping.

**Evidence** [email_digest.py L416–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L416-L424) `EmailDigest._set_accounting_cards`; [email_digest.py L459–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L459-L459) `EmailDigest._set_accounting_cards`; [redis_wrapper.py L60–70](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/redis_wrapper.py#L60-L70) `RedisWrapper.make_key`; [redis_wrapper.py L72–85](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/redis_wrapper.py#L72-L85) `RedisWrapper.set_value`

---

<a id="e-setup-295"></a>

### E-SETUP-295 · Income card for the period

`report` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Account · confidence high

Income is summed over the root group accounts of root type Income of the company, for the reporting period and for the comparison period, together with a voucher count for the reporting period. Each period amount is the account balance at the period end minus the balance on the day before its start, except that a period starting on the fiscal year start uses the end balance alone, and a period starting before it adds the closing balance of the previous year; with no fiscal year the amount is 0. The card links to the General Ledger of the first root income account for the period.

**Edge cases**

- A company without a root income account makes the link step fail because the first entry of an empty list is read.

**Evidence** [email_digest.py L463–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L463-L483) `EmailDigest.get_income`; [email_digest.py L557–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L557-L566) `EmailDigest.get_period_amounts`; [email_digest.py L783–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L783-L795) `EmailDigest.get_roots`; [email_digest.py L1068–1088](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1068-L1088) `get_incomes_expenses_for_period`

---

<a id="e-setup-296"></a>

### E-SETUP-296 · Income year-to-date card

`report` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Account · confidence high

The card sums, over all leaf Income accounts of the company, the balance at the reporting period end counted from the start of the fiscal year, and the matching voucher count; it is 0 when no fiscal year applies. It links to the Profit and Loss Statement in the company currency.

**Evidence** [email_digest.py L485–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L485-L487) `EmailDigest.get_income_year_to_date`; [email_digest.py L493–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L493-L520) `EmailDigest.get_year_to_date_balance`; [email_digest.py L797–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L797-L806) `EmailDigest.get_root_type_accounts`

---

<a id="e-setup-297"></a>

### E-SETUP-297 · Year-to-date balance card computation

`calculation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Account · confidence high

The year-to-date card finds the fiscal year of the reporting period end. When one exists, it sums, over all non-group accounts of the root type in the company, the balance at the period end counted from the fiscal year start, and the count of entries up to that date. Without a fiscal year both are 0. The card links to the Profit and Loss Statement in the company currency.

**Edge cases**

- The account list is cached on the digest object per root type.

**Evidence** [email_digest.py L493–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L493-L520) `EmailDigest.get_year_to_date_balance`; [email_digest.py L797–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L797-L806) `EmailDigest.get_root_type_accounts`

---

<a id="e-setup-298"></a>

### E-SETUP-298 · Expense year-to-date card

`report` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest · confidence high

The expense year-to-date card is the year-to-date computation for root type expense under the card name `expenses_booked`.

**Evidence** [email_digest.py L489–491](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L489-L491) `EmailDigest.get_expense_year_to_date`

---

<a id="e-setup-299"></a>

### E-SETUP-299 · Bank and credit balance cards

`report` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Account · confidence high

The bank balance card covers non-group accounts of type Bank with root type Asset, and the credit balance card those of type Bank with root type Liability. Each sums the company-currency balance at the reporting period end as the value and at the comparison period end as the previous value, and returns no count. Each links to the Account Balance report filtered by company, root type, account type and the period end as `report_date`.

**Evidence** [email_digest.py L522–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L522-L524) `EmailDigest.get_bank_balance`; [email_digest.py L526–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L526-L528) `EmailDigest.get_credit_balance`; [email_digest.py L712–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L712-L739) `EmailDigest.get_type_balance`; [email_digest.py L741–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L741-L764) `EmailDigest.get_type_balance`

---

<a id="e-setup-300"></a>

### E-SETUP-300 · Payables and invoiced amount cards

`report` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Account · confidence high

The payables card covers all non-group accounts of type Payable and the invoiced amount card those of type Receivable. The value is the sum of company-currency balances at the reporting period end, the previous value the same at the comparison period end, and the count the number of entries up to the period end. They link to the Accounts Payable or Accounts Receivable report at that date.

**Evidence** [email_digest.py L530–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L530-L531) `EmailDigest.get_payables`; [email_digest.py L533–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L533-L534) `EmailDigest.get_invoiced_amount`; [email_digest.py L726–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L726-L739) `EmailDigest.get_type_balance`; [email_digest.py L765–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L765-L781) `EmailDigest.get_type_balance`

---

<a id="e-setup-301"></a>

### E-SETUP-301 · Expenses booked card for the period

`report` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Account · confidence high

Expenses are summed over the root group accounts of root type Expense for the reporting and comparison periods, with a count for the reporting period. The card links to the General Ledger of the first root expense account for the company and period.

**Edge cases**

- A company without a root expense account makes the link step fail because the first entry of an empty list is read.

**Evidence** [email_digest.py L536–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L536-L555) `EmailDigest.get_expenses_booked`; [email_digest.py L557–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L557-L566) `EmailDigest.get_period_amounts`; [email_digest.py L783–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L783-L795) `EmailDigest.get_roots`

---

<a id="e-setup-302"></a>

### E-SETUP-302 · Amount of an account for a digest period

`calculation` · trigger `called-by:EmailDigest.get_period_amounts` · applies to Email Digest, Account · confidence high

If no fiscal year applies to the period end the amount is 0. Otherwise the balance at the period end and the balance on the day before the period start are read. A period starting on the fiscal year start uses the end balance alone; one starting later uses end balance minus the earlier balance; one starting before the fiscal year start uses the end balance plus the previous year's closing balance minus the earlier balance. The amounts of all root accounts are added for both periods.

**Formula**

amount = B(to) if from = fy_start; B(to) - B(from-1) if from &gt; fy_start; B(to) + B(fy_start-1) - B(from-1) otherwise

**Evidence** [email_digest.py L1068–1088](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1068-L1088) `get_incomes_expenses_for_period`; [email_digest.py L557–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L557-L566) `EmailDigest.get_period_amounts`

---

<a id="e-setup-303"></a>

### E-SETUP-303 · Entry count of an account for a digest period

`calculation` · trigger `called-by:EmailDigest.get_period_amounts` · applies to Email Digest · confidence high

The count for a period follows the same three cases as the period amount, applied to cumulative entry counts: the count at the period end, adjusted by the count before the period start and, when the period begins before the fiscal year, by the count at the previous year end. With no fiscal year it is 0.

**Evidence** [email_digest.py L1091–1108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1091-L1108) `get_count_for_period`

---

<a id="e-setup-304"></a>

### E-SETUP-304 · Fiscal year used by the digest

`defaulting` · trigger `called-by:digest amount and count helpers` · applies to Email Digest, Fiscal Year · confidence high

The digest looks up the fiscal year of the date without raising. If none is found and the date is before the earliest fiscal year start, there is no fiscal year and amounts are zero. Any other date without a fiscal year raises the normal missing fiscal year error.

**Refused when**

- The date lies outside all fiscal years and is not before the first one.

**Evidence** [email_digest.py L1111–1119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1111-L1119) `get_digest_fiscal_year`

**Tests cited** `TestEmailDigest.test_dates_before_first_fiscal_year_have_zero_income_and_count`, `TestEmailDigest.test_missing_future_fiscal_year_still_raises`

---

<a id="e-setup-305"></a>

### E-SETUP-305 · Sales orders still to bill card

`calculation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Sales Order · confidence high

The value is the sum of `base_grand_total` minus the sum of `base_grand_total` times `per_billed` divided by 100, and the count is the number of orders, over submitted Sales Orders of the company dated on or before the reporting period end whose `billing_status` is not Fully Billed and whose status is not Closed, Cancelled or Completed. No orders give 0. The card links to a Sales Order report that filters `per_billed` below 100.

**Evidence** [email_digest.py L568–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L568-L602) `EmailDigest.get_sales_orders_to_bill`

**Tests cited** `TestEmailDigest.test_pending_card_links_use_correct_filters`

---

<a id="e-setup-306"></a>

### E-SETUP-306 · Sales orders still to deliver card

`calculation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Sales Order · confidence high

The value is the undelivered part of submitted Sales Orders: `base_grand_total` less `base_grand_total` times `per_delivered` divided by 100, for orders of the company dated up to the reporting period end with `delivery_status` other than Fully Delivered and status not Closed, Cancelled or Completed. The count of those orders is returned, and the card links to the matching report.

**Evidence** [email_digest.py L604–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L604-L638) `EmailDigest.get_sales_orders_to_deliver`

---

<a id="e-setup-307"></a>

### E-SETUP-307 · Purchase orders still to receive card

`calculation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Purchase Order · confidence high

The value is `base_grand_total` less its received share (`per_received` divided by 100) over submitted Purchase Orders of the company dated up to the reporting period end, with `per_received` below 100 and status not Closed, Cancelled or Completed, with their count.

**Evidence** [email_digest.py L640–674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L640-L674) `EmailDigest.get_purchase_orders_to_receive`

**Tests cited** `TestEmailDigest.test_purchase_order_totals_use_company_currency`

---

<a id="e-setup-308"></a>

### E-SETUP-308 · Purchase orders still to bill card

`calculation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Purchase Order · confidence high

The value is `base_grand_total` less its billed share (`per_billed` divided by 100) over submitted Purchase Orders of the company dated up to the reporting period end, with `per_billed` below 100 and status not Closed, Cancelled or Completed, with their count.

**Evidence** [email_digest.py L676–710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L676-L710) `EmailDigest.get_purchase_orders_to_bill`

**Tests cited** `TestEmailDigest.test_pending_purchase_orders_exclude_drafts`

---

<a id="e-setup-309"></a>

### E-SETUP-309 · Cards for documents booked in the period

`report` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Sales Order, Purchase Order, Sales Invoice, Purchase Invoice, Quotation · confidence high

Sales order, purchase order, sales invoice, purchase invoice and new quotation cards each return the company-currency total and count of submitted, non-cancelled documents of the company in the reporting period, and the total of the comparison period as previous value. Invoices are dated by `posting_date` and the others by `transaction_date`, with both period ends included. The card links to a report of the type for the reporting period.

**Evidence** [email_digest.py L811–812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L811-L812) `EmailDigest.get_sales_order`; [email_digest.py L808–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L808-L809) `EmailDigest.get_purchase_order`; [email_digest.py L820–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L820-L821) `EmailDigest.get_sales_invoice`; [email_digest.py L823–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L823-L824) `EmailDigest.get_purchase_invoice`; [email_digest.py L826–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L826-L827) `EmailDigest.get_new_quotations`; [email_digest.py L901–926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L901-L926) `EmailDigest.get_summary_of_doc`; [email_digest.py L928–942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L928-L942) `EmailDigest.get_total_on`

**Tests cited** `TestEmailDigest.test_document_totals_exclude_drafts`

---

<a id="e-setup-310"></a>

### E-SETUP-310 · Pending orders summary

`report` · trigger `called-by:get_pending_sales_orders and get_pending_purchase_orders` · applies to Sales Order, Purchase Order · confidence high

For submitted orders of the company dated up to the reporting period end, with status not Closed, Cancelled or Completed, the summary returns the company-currency total, the count, the billed share (total times `per_billed` divided by 100) and the delivered or received share (using `per_delivered` for Sales Order and `per_received` for Purchase Order). These two methods are not among the card keys the digest iterates.

**Evidence** [email_digest.py L817–818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L817-L818) `EmailDigest.get_pending_sales_orders`; [email_digest.py L814–815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L814-L815) `EmailDigest.get_pending_purchase_orders`; [email_digest.py L832–857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L832-L857) `EmailDigest.get_summary_of_pending`

---

<a id="e-setup-311"></a>

### E-SETUP-311 · Pending quotations card

`calculation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest, Quotation · confidence high

The value and count cover submitted quotations of the company dated up to the reporting period end with status not Ordered, Cancelled, Lost or Expired. The previous value covers those dated up to the comparison period end with status not Ordered, Cancelled or Lost and with no `valid_till` or a `valid_till` on or after that date, so a quotation that expired later still counts.

**Evidence** [email_digest.py L829–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L829-L830) `EmailDigest.get_pending_quotations`; [email_digest.py L859–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L859-L899) `EmailDigest.get_summary_of_pending_quotations`

**Tests cited** `TestEmailDigest.test_pending_quotations_exclude_drafts_and_expired`, `TestEmailDigest.test_expired_quotation_is_in_previous_period_if_still_valid_then`

---

<a id="e-setup-312"></a>

### E-SETUP-312 · Digest reporting period

`calculation` · trigger `called-by:EmailDigest load and next sending date` · applies to Email Digest · confidence high

The period is derived from the current date. Daily covers yesterday. Weekly covers Monday to Sunday of the previous week. Any other frequency covers the first to the last day of the previous month.

**Evidence** [email_digest.py L944–963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L944-L963) `EmailDigest.get_from_to_date`

---

<a id="e-setup-313"></a>

### E-SETUP-313 · Digest comparison period

`calculation` · trigger `called-by:EmailDigest load` · applies to Email Digest · confidence high

The comparison period precedes the reporting period: for Daily it is the single day before; for Weekly it starts one week before the reporting start and ends the day before it; otherwise it starts one month before the reporting start and ends the day before it.

**Evidence** [email_digest.py L965–977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L965-L977) `EmailDigest.set_dates`

---

<a id="e-setup-314"></a>

### E-SETUP-314 · Next sending date of a digest

`calculation` · trigger `onload, scheduler:daily_maintenance` · applies to Email Digest · confidence high

The send date is the day after the reporting period end. The form shows as next sending the send date plus one day, one week or one month according to the frequency, labelled as at midnight. The function returns the current send date, which the scheduled job compares with today. It is also recomputed each time the form is loaded.

**Evidence** [email_digest.py L979–992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L979-L992) `EmailDigest.get_next_sending`; [email_digest.py L994–995](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L994-L995) `EmailDigest.onload`

---

<a id="e-setup-315"></a>

### E-SETUP-315 · Digest amount formatting

`calculation` · trigger `called-by:EmailDigest.set_accounting_cards` · applies to Email Digest · confidence high

Card amounts are formatted as money in the digest currency. By default the absolute value is shown; the caller can ask to keep the sign.

**Evidence** [email_digest.py L997–1001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L997-L1001) `EmailDigest.fmt_money`

---

<a id="e-setup-316"></a>

### E-SETUP-316 · Overdue purchase order items section

`report` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest, Purchase Order · confidence high

Without read access to Purchase Order the section is empty. Otherwise it lists item rows of submitted lines of the company's Purchase Orders, excluding Closed orders, whose schedule date is before today and whose received quantity is below the ordered quantity, under the user's permissions. Each row shows the missing quantity (`qty` minus `received_qty`) and rate and amount formatted to 2 decimals in the order currency. Rows are ordered by order name descending, then row number, and grouped by order.

**Formula**

missing_qty = qty - received_qty

**Evidence** [email_digest.py L1003–1042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1003-L1042) `EmailDigest.get_purchase_orders_items_overdue_list`

**Tests cited** `TestEmailDigest.test_overdue_purchase_orders_respect_user_permissions`, `TestEmailDigest.test_overdue_purchase_orders_require_read_access`, `TestEmailDigest.test_purchase_orders_items_overdue_list_is_filtered_by_company`

---

<a id="e-setup-317"></a>

### E-SETUP-317 · Scheduled digest dispatch

`automation` · trigger `scheduler:daily_maintenance` · applies to Email Digest · confidence high

The daily maintenance job takes every enabled Email Digest with document status below 2. Inside its own savepoint each digest is loaded and, if today equals its send date, sent to its recipients continuing past individual failures. A digest that fails as a whole is rolled back to its savepoint, logged, and the job goes on with the next.

**Evidence** [email_digest.py L1045–1058](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1045-L1058) `send`; [hooks.py L569–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L595) `<module>`

**Tests cited** `TestEmailDigest.test_scheduler_continues_after_a_digest_fails`, `TestEmailDigest.test_scheduler_rolls_back_partial_queue_insertion`

---

<a id="e-setup-318"></a>

### E-SETUP-318 · Preview of a digest

`permission` · trigger `api:erpnext.setup.doctype.email_digest.email_digest.get_digest_msg` · applies to Email Digest · confidence medium

The method loads the digest, requires permission on it for the caller and returns the rendered content for the current user. It does not apply the recipient check on company-wide cards.

**Refused when**

- The caller may not read the digest.

**Open questions**

- Whether a caller with access to the digest but not to the company records can see company totals in this preview was not tested.

**Evidence** [email_digest.py L1061–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1061-L1065) `get_digest_msg`; [email_digest.js L13–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.js#L13-L15) `<module>`

---

<a id="e-setup-319"></a>

### E-SETUP-319 · Calendar window of a digest

`calculation` · trigger `called-by:EmailDigest.get_calendar_events` · applies to Email Digest · confidence high

The calendar window starts today and ends today for Daily, one week later for Weekly and one month later for Monthly.

**Evidence** [email_digest.py L1122–1130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1122-L1130) `get_future_date_for_calendaer_event`

---

<a id="e-setup-320"></a>

### E-SETUP-320 · Random quote of the digest

`report` · trigger `called-by:EmailDigest._get_msg_html` · applies to Email Digest · confidence high

One quotation is picked at random from a fixed list built into the program; it has no business effect.

**Evidence** [quotes.py L4–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/quotes.py#L4-L5) `get_random_quote`; [quotes.py L65–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/quotes.py#L65-L65) `get_random_quote`

---

<a id="e-setup-321"></a>

### E-SETUP-321 · Employee naming and self reference

`naming` · trigger `autoname, validate, after_rename` · applies to Employee · confidence high

An Employee is named from its naming series and the name is copied into the `employee` field, again on every validation and after a rename.

**Evidence** [employee.py L116–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L116-L118) `Employee.autoname`; [employee.py L120–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L120-L126) `Employee.validate`; [employee.py L153–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L153-L154) `Employee.after_rename`

---

<a id="e-setup-322"></a>

### E-SETUP-322 · Employee full name

`defaulting` · trigger `validate` · applies to Employee · confidence high

The full name (`employee_name`) is rebuilt on each save from the non-empty first, middle and last names joined by single spaces.

**Evidence** [employee.py L156–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L156-L159) `Employee.set_employee_name`

---

<a id="e-setup-323"></a>

### E-SETUP-323 · Employee status values and disabled department

`validation` · trigger `validate` · applies to Employee, Department · confidence high

The status must be Active, Inactive, Suspended or Left. Assigning a department that is disabled is refused when the department changed in this save, unless it equals the department that the caller flagged for restoring (`department_to_restore`).

**Refused when**

- The status is not one of the four allowed values.
- A disabled department is newly assigned.

**Evidence** [employee.py L120–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L120-L139) `Employee.validate`; [status_updater.py L19–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L19-L21) `validate_status`

**Tests cited** `TestEmployee.test_disabled_department_cannot_be_assigned`

---

<a id="e-setup-324"></a>

### E-SETUP-324 · Order of employee validation and unlinking a user

`state` · trigger `validate` · applies to Employee, User · confidence high

Validation checks dates, email formats, status and the reporting manager, then sets and checks the preferred email. With a linked user the user details are checked. When the link is being removed (the stored record had a `user_id` and the new one has none), only a permitted editor may do it; employee roles are removed from that user, the user is saved without permission checks and the Employee user permission for this record is deleted.

**Evidence** [employee.py L127–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L127-L151) `Employee.validate`

**Tests cited** `TestEmployee.test_hr_user_cannot_unlink_or_reenable_admin_users`

---

<a id="e-setup-325"></a>

### E-SETUP-325 · Checks for a linked user

`validation` · trigger `validate` · applies to Employee, User · confidence high

When a user is linked, the user must exist and must not already belong to another Active employee. Admin protection is applied only when the user, the status or the create-user-permission option changed.

**Evidence** [employee.py L161–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L161-L168) `Employee.validate_user_details`

---

<a id="e-setup-326"></a>

### E-SETUP-326 · Linked user must exist

`validation` · trigger `validate` · applies to Employee · confidence high

When an employee record names a user in `user_id`, the save is refused if no User record with that name exists.

**Refused when**

- The user does not exist.

**Evidence** [employee.py L308–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L308-L310) `Employee.validate_for_enabled_user_id`

---

<a id="e-setup-327"></a>

### E-SETUP-327 · One active employee per user

`validation` · trigger `validate` · applies to Employee · confidence high

Saving is refused when another employee with status Active already has the same `user_id`.

**Refused when**

- The user is already assigned to another active employee.

**Evidence** [employee.py L355–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L355-L370) `Employee.validate_duplicate_user_id`

---

<a id="e-setup-328"></a>

### E-SETUP-328 · Only a System Manager may manage admin users through Employee

`permission` · trigger `validate` · applies to Employee, User, Role · confidence high

A session user without System Manager may not link, unlink or update a user who holds an administrative role that the session user does not hold. Administrative roles are Administrator, System Manager and every role with level-0 write permission on User or Role.

**Refused when**

- A non System Manager touches a user holding an admin role that they lack.

**Evidence** [employee.py L170–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L170-L181) `Employee.validate_user_access`; [employee.py L393–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L393-L400) `get_admin_roles`

**Tests cited** `TestEmployee.test_hr_roles_link_any_user_except_admins`, `TestEmployee.test_hr_user_toggles_user_permission_only_for_non_admin_users`

---

<a id="e-setup-329"></a>

### E-SETUP-329 · Employee date order

`validation` · trigger `validate` · applies to Employee · confidence high

The date of birth may not be after today. When both dates of a pair are filled, the later one may not precede the earlier: birth before joining, joining before retirement, joining before relieving and joining before contract end. Equal dates are allowed.

**Refused when**

- The date of birth is in the future.
- A date pair is out of order.

**Evidence** [employee.py L267–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L267-L274) `Employee.validate_date`; [document.py L2272–2290](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2290) `Document.validate_from_to_dates`

---

<a id="e-setup-330"></a>

### E-SETUP-330 · Employee email formats

`validation` · trigger `validate` · applies to Employee · confidence high

A filled company email or personal email must be a valid email address.

**Refused when**

- The company email or personal email is not a valid address.

**Evidence** [employee.py L276–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L276-L280) `Employee.validate_email`

---

<a id="e-setup-331"></a>

### E-SETUP-331 · Preferred contact email

`defaulting` · trigger `validate and client` · applies to Employee · confidence high

The stored preferred address (`prefered_email`) is the value of the field named by the preferred contact choice, or empty when no choice is made. If a choice is made but that field is empty, a message asks to enter it without blocking the save. On the form, a change of the choice or an email field copies the chosen value, defaulting to the user id.

**Evidence** [employee.py L282–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L282-L284) `Employee.set_preferred_email`; [employee.py L380–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L380-L382) `Employee.validate_preferred_email`; [employee.js L105–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L105-L128) `<module>`

---

<a id="e-setup-332"></a>

### E-SETUP-332 · Relieving an employee

`validation` · trigger `validate` · applies to Employee · confidence high

Setting the status to Left is refused while active employees still report to this one, and requires a relieving date.

**Refused when**

- Active employees still report to the employee being relieved.
- No relieving date is given.

**Evidence** [employee.py L286–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L286-L306) `Employee.validate_status`

**Tests cited** `TestEmployee.test_employee_status_left`

---

<a id="e-setup-333"></a>

### E-SETUP-333 · An employee cannot report to themself

`validation` · trigger `validate` · applies to Employee · confidence high

The reporting manager (`reports_to`) may not be the employee itself.

**Refused when**

- The employee is set as their own manager.

**Evidence** [employee.py L372–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L372-L374) `Employee.validate_reports_to`

---

<a id="e-setup-334"></a>

### E-SETUP-334 · Automatic user creation needs an email

`validation` · trigger `before_insert` · applies to Employee · confidence high

A new employee with automatic user creation enabled must have a preferred, company or personal email.

**Refused when**

- Automatic user creation is on and no email is given.

**Evidence** [employee.py L205–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L205-L206) `Employee.before_insert`; [employee.py L183–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L183-L191) `Employee.validate_auto_user_creation`

---

<a id="e-setup-335"></a>

### E-SETUP-335 · User created after insert

`automation` · trigger `after_insert` · applies to Employee, User · confidence high

If automatic creation is enabled and no user is linked, a user is created from the preferred, company or personal email, in that order, with the chosen user-permission option. On the form, ticking automatic creation clears and locks the user field.

**Evidence** [employee.py L208–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L208-L219) `Employee.after_insert`; [employee.js L96–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L96-L103) `<module>`

**Tests cited** `TestEmployee.test_create_user_automatically`

---

<a id="e-setup-336"></a>

### E-SETUP-336 · Employee follow-up after save

`automation` · trigger `on_update` · applies to Employee · confidence high

After a save the reporting tree positions are updated and all caches cleared. With a linked user the user record, its user permissions and its enabled state are synchronised. The employee contact cache is then reset.

**Evidence** [employee.py L196–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L196-L203) `Employee.on_update`; [employee.py L193–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L193-L194) `Employee.update_nsm_model`

---

<a id="e-setup-337"></a>

### E-SETUP-337 · User permissions follow the employee option

`permission` · trigger `on_update` · applies to Employee, User Permission, Company · confidence high

Only when the linked user or the create-user-permission option changed: if an Employee permission for this record and user exists and the option is off, both the Employee permission and the user's Company permission for the employee's company are removed; if none exists and the option is on, both are added. Permission checks are skipped.

**Edge cases**

- A change of the linked user does not remove the permissions of the previous user here.

**Evidence** [employee.py L221–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L221-L234) `Employee.update_user_permissions`; [permissions.py L649–655](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L649-L655) `remove_user_permission`

**Tests cited** `TestEmployee.test_employee_user_permission`

---

<a id="e-setup-338"></a>

### E-SETUP-338 · Employee details copied to the user

`automation` · trigger `on_update` · applies to Employee, User · confidence high

The user gets the role Employee if missing. When the user lacks a first or last name, the employee name is split at spaces: the first part is the first name, with three or more parts the second is the middle name and the rest the last name, and with two the second is the last name. Date of birth and gender are copied when filled. The image is copied when the user has none or the employee image changed. The user is saved ignoring permissions.

**Evidence** [employee.py L236–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L236-L265) `Employee.update_user`

**Tests cited** `TestEmployee.test_hr_user_sets_image_of_employee_linked_to_user`

---

<a id="e-setup-339"></a>

### E-SETUP-339 · Employee status enables or disables the user

`state` · trigger `on_update` · applies to Employee, User · confidence high

When the status or linked user changed, the user is enabled for status Active and disabled otherwise. If re-enabling is not allowed, only a message is shown. The user is saved without permission checks and with version logging.

**Evidence** [employee.py L312–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L312-L335) `Employee.update_user_status`

**Tests cited** `TestEmployee.test_hr_user_cannot_reenable_user_through_employee_status`

---

<a id="e-setup-340"></a>

### E-SETUP-340 · Who may re-enable a user through Employee

`permission` · trigger `called-by:Employee.update_user_status` · applies to Employee, User · confidence high

Re-enabling is allowed if the session user can write the User. Otherwise the latest recorded change of the enabled field must have been made by someone without role-based write permission on User, which shows it was disabled through an employee status change. With no such history it is refused.

**Evidence** [employee.py L337–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L337-L353) `Employee.can_reenable_user`

**Tests cited** `TestEmployee.test_hr_user_reenables_only_users_disabled_through_employee_status`

---

<a id="e-setup-341"></a>

### E-SETUP-341 · Employee contact cache reset

`automation` · trigger `on_update` · applies to Employee · confidence high

When the mobile number or linked user changed, the cached employee-by-number entries for the new and the old number are deleted.

**Evidence** [employee.py L384–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L384-L390) `Employee.reset_employee_emails_cache`

---

<a id="e-setup-342"></a>

### E-SETUP-342 · Employee deletion

`state` · trigger `on_trash` · applies to Employee · confidence high

Deleting an employee updates the reporting tree and removes references to the employee from calendar events.

**Evidence** [employee.py L376–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L376-L378) `Employee.on_trash`

---

<a id="e-setup-343"></a>

### E-SETUP-343 · Employee roles removed from users without an employee

`permission` · trigger `validate (User event hook), called-by:Employee.validate on unlink` · applies to User, Employee · confidence high

When a User is saved and no Employee is linked to it, or when an employee link is being removed, the roles Employee and Employee Self Service are removed from the user with a message.

**Evidence** [employee.py L403–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L403-L418) `validate_employee_role`; [hooks.py L452–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L452-L453) `<module>`

**Tests cited** `TestEmployee.test_user_has_employee`

---

<a id="e-setup-344"></a>

### E-SETUP-344 · Email address of an employee record

`defaulting` · trigger `called-by:no caller found in the sources` · applies to Employee · confidence high

A helper returns the user id, else the personal email, else the company email.

**Evidence** [employee.py L421–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L421-L424) `get_employee_email`

---

<a id="e-setup-345"></a>

### E-SETUP-345 · Holiday list of an employee

`defaulting` · trigger `called-by:is_holiday and maintenance schedule` · applies to Employee, Company, Holiday List · confidence high

If another application registers the hook `employee_holiday_list`, the last registered function decides. Otherwise the employee's own `holiday_list` is used; without it, the default holiday list of the employee's company, or of the default company when no employee is given. A missing list raises an error unless the caller turned that off.

**Refused when**

- No holiday list is set on the employee or the company and the caller requires one.

**Evidence** [employee.py L427–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L427-L446) `get_holiday_list_for_employee`

**Tests cited** `TestEmployee.test_is_holiday_passes_date_to_holiday_list_override`

---

<a id="e-setup-346"></a>

### E-SETUP-346 · Whether a date is a holiday for an employee

`calculation` · trigger `called-by:no direct caller in this application` · applies to Employee, Holiday List · confidence high

The date defaults to today. Without a holiday list the answer is no. Otherwise it is yes if the list has a row on that date, half days included; the caller may exclude weekly offs and may also ask for the descriptions.

**Evidence** [employee.py L449–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L449-L474) `is_holiday`

---

<a id="e-setup-347"></a>

### E-SETUP-347 · Disable the sales person of a relieved employee

`automation` · trigger `api:erpnext.setup.doctype.employee.employee.deactivate_sales_person; client: employee status change` · applies to Employee, Sales Person · confidence high

The caller needs write permission on the employee. When the given status is Left, the Sales Person linked to the employee is set disabled by a direct field write, without running the sales person checks. The form calls this on every status change.

**Refused when**

- The caller may not write the employee.

**Evidence** [employee.py L477–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L477-L483) `deactivate_sales_person`; [employee.js L129–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L129-L138) `<module>`

---

<a id="e-setup-348"></a>

### E-SETUP-348 · Creating a user from an employee

`integration` · trigger `api:erpnext.setup.doctype.employee.employee.create_user; also called after insert` · applies to Employee, User · confidence high

The caller needs write permission on the employee, which must have no linked user; an email is required and validated. An enabled user is created with names split from the employee name, gender, birth date, mobile number, biography and the role Employee. The employee is updated with the user and the permission option and saved. If the option is set, Employee and Company user permissions are added. The new user name is returned.

**Refused when**

- The employee already has a linked user.
- No email is given.
- The email is invalid.
- The caller may not write the employee.

**Evidence** [employee.py L486–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L486-L533) `create_user`; [employee.js L80–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.js#L80-L88) `<module>`

---

<a id="e-setup-349"></a>

### E-SETUP-349 · Email list of a company's active employees

`report` · trigger `called-by:no caller found in the sources` · applies to Employee · confidence high

For each Active employee of a company the user id, else company email, else personal email is collected; employees without any are skipped.

**Evidence** [employee.py L536–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L536-L551) `get_all_employee_emails`

---

<a id="e-setup-350"></a>

### E-SETUP-350 · Email addresses of selected employees

`report` · trigger `called-by:supplier scorecard notification` · applies to Employee, Supplier Scorecard · confidence high

For a list of employees, empty entries are skipped and the user id, else company email, else personal email of each is returned.

**Evidence** [employee.py L554–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L554-L566) `get_employee_emails`; [supplier_scorecard.py L90–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L90-L90) `SupplierScorecard.get_standing_recipients`

---

<a id="e-setup-351"></a>

### E-SETUP-351 · Employee tree listing

`report` · trigger `api:erpnext.setup.doctype.employee.employee.get_children` · applies to Employee · confidence high

The tree lists Active employees, optionally of one company, under the caller's permissions, ordered by name. With a parent different from the company, their direct reports are listed; otherwise, and at the root, employees without a manager. Each entry is marked expandable when anyone reports to it.

**Evidence** [employee.py L569–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L569-L590) `get_children`; [employee_tree.js L2–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee_tree.js#L2-L2) `<module>`

---

<a id="e-setup-352"></a>

### E-SETUP-352 · Employee tree index

`data-model` · trigger `called-by:schema update of Employee` · applies to Employee · confidence high

The Employee table is indexed on the tree boundary columns `lft` and `rgt`.

**Evidence** [employee.py L593–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L593-L594) `on_doctype_update`

---

<a id="e-setup-353"></a>

### E-SETUP-353 · Lookup of an employee user permission

`permission` · trigger `called-by:no caller found in the sources` · applies to Employee, User Permission · confidence high

A helper tells whether a User Permission exists that allows the given user the given employee record.

**Evidence** [employee.py L597–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L597-L605) `has_user_permission_for_employee`

---

<a id="e-setup-354"></a>

### E-SETUP-354 · Who may upload files to an employee record

`permission` · trigger `upload permission hook` · applies to Employee · confidence high

Upload is allowed if the user's document permissions grant the requested access, read by default, or if the employee record is linked to that user.

**Evidence** [employee.py L608–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L608-L613) `has_upload_permission`; [hooks.py L348–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L348-L348) `<module>`

---

<a id="e-setup-355"></a>

### E-SETUP-355 · Contact details of an employee

`integration` · trigger `api:erpnext.setup.doctype.employee.employee.get_contact_details; client: employee party contact` · applies to Employee, Payment Entry · confidence high

An employee must be named and the caller must have read permission on it. The method returns the employee contact details used on transactions.

**Refused when**

- No employee is given.
- The caller may not read the employee.

**Evidence** [employee.py L616–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L616-L632) `get_contact_details`; [party.js L370–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L370-L376) `<module>`

---

<a id="e-setup-356"></a>

### E-SETUP-356 · Employee contact fields and email priority

`defaulting` · trigger `called-by:get_contact_details and party contact completion` · applies to Employee · confidence high

The details are the employee name as contact display, the first filled of preferred email, company email, personal email and user id, the mobile number, designation and department. An unknown employee is refused. No permission is checked in this helper.

**Refused when**

- The employee does not exist.

**Evidence** [employee.py L635–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L635-L669) `_get_contact_details`; [party.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L360-L364) `complete_contact_details`

---

<a id="e-setup-357"></a>

### E-SETUP-357 · Employee appears once in a group

`validation` · trigger `validate` · applies to Employee Group · confidence high

An Employee Group may not list the same employee twice; rows without an employee are ignored.

**Refused when**

- An employee is listed more than once.

**Evidence** [employee_group.py L25–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group/employee_group.py#L25-L28) `EmployeeGroup.validate`

**Tests cited** `TestEmployeeGroup.test_duplicate_member`

---

<a id="e-setup-358"></a>

### E-SETUP-358 · Enabling the item search index needs a capable database library

`validation` · trigger `validate` · applies to Global Defaults · confidence high

When `enable_item_search_index` is newly switched on, the server must have an SQLite version with trigram search support.

**Refused when**

- The SQLite library on the server is too old for the item search index.

**Evidence** [global_defaults.py L46–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L46-L48) `GlobalDefaults.validate`; [item_search.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_search.py#L40-L46) `validate_sqlite_version`

---

<a id="e-setup-359"></a>

### E-SETUP-359 · Global Defaults become system defaults

`automation` · trigger `on_update` · applies to Global Defaults, Currency · confidence high

On save the system defaults company, currency, country, `hide_currency_symbol`, `disable_rounded_total` and `disable_in_words` are set from the settings, company and currency coming from `default_company` and `default_currency`, as text. A disabled default currency is enabled. Then rounded total and amount-in-words visibility are applied.

**Evidence** [global_defaults.py L50–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L50-L63) `GlobalDefaults.on_update`; [global_defaults.py L13–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L13-L21) `<module>`

---

<a id="e-setup-360"></a>

### E-SETUP-360 · Reading the effective defaults

`integration` · trigger `api:erpnext.setup.doctype.global_defaults.global_defaults.GlobalDefaults.get_defaults` · applies to Global Defaults · confidence high

The method returns all default values of the current user as provided by the framework.

**Evidence** [global_defaults.py L65–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L65-L67) `GlobalDefaults.get_defaults`

---
