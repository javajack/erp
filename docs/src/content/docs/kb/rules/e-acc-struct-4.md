---
title: "E-ACC-STRUCT: rules 361 to 434"
description: "Rule catalogue for Accounts, periods, cost centres, dimensions, closing and reposting, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Accounts, periods, cost centres, dimensions, closing and reposting](/kb/accounting/e-acc-struct/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-struct-361"></a>

### E-ACC-STRUCT-361 · Ledger Merge identity and lifecycle

`data-model` · trigger `metadata` · applies to Ledger Merge · confidence high

The Ledger Merge definition describes a standalone document. It has no submission flag. The naming pattern is `{account_name} merger on {creation}`. The definition enables change tracking. The default sort uses `creation` in descending order.

**Evidence** [ledger_merge.py L12–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.py#L12-L33) `<module>`; [ledger_merge.json L1–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.json#L1-L22) `<module>`; [ledger_merge.json L103–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.json#L103-L113) `<module>`; [ledger_merge.json L136–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.json#L136-L142) `<module>`

---

<a id="e-acc-struct-362"></a>

### E-ACC-STRUCT-362 · Ledger Merge · account, merge_accounts, section_break_5, company

`data-model` · trigger `metadata` · applies to Ledger Merge · confidence high

On Ledger Merge, `account` is a required Link field linked to `Account`. The field `account` is set only once. Show `account` when `root_type` is populated or enabled. `merge_accounts` is a required Table field linked to `Ledger Merge Accounts`. `section_break_5` is an optional Section Break field. Show `section_break_5` when `account` is populated or enabled. `company` is a required Link field linked to `Company`. The field `company` is set only once.

**Conditions**

- `account` is a required Link field linked to `Account`.
- The field `account` is set only once.
- Show `account` when `root_type` is populated or enabled.
- `merge_accounts` is a required Table field linked to `Ledger Merge Accounts`.
- Show `section_break_5` when `account` is populated or enabled.
- `company` is a required Link field linked to `Company`.
- The field `company` is set only once.

**Evidence** [ledger_merge.py L12–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.py#L12-L33) `<module>`; [ledger_merge.json L23–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.json#L23-L59) `<module>`

---

<a id="e-acc-struct-363"></a>

### E-ACC-STRUCT-363 · Ledger Merge · status, root_type, account_name, is_group

`data-model` · trigger `metadata` · applies to Ledger Merge · confidence high

On Ledger Merge, `status` is an optional Select field with choices in this order — `Pending`, `Success`, `Partial Success`, `Error`. The field `status` is read-only. `root_type` is a required Select field with choices in this order — blank, `Asset`, `Liability`, `Income`, `Expense`, `Equity`. The field `root_type` is set only once. `account_name` is a required Data field. The field `account_name` is read-only. Fetch `account_name` from `account.account_name` only when empty. Show `account_name` when `account` is populated or enabled. `is_group` is an optional Check field and defaults to `0`. The field `is_group` is read-only. Fetch `is_group` from `account.is_group`. Show `is_group` when `account` is populated or enabled.

**Conditions**

- `root_type` is a required Select field with choices in this order — blank, `Asset`, `Liability`, `Income`, `Expense`, `Equity`.
- The field `root_type` is set only once.
- `account_name` is a required Data field.
- Fetch `account_name` from `account.account_name` only when empty.
- Show `account_name` when `account` is populated or enabled.
- Show `is_group` when `account` is populated or enabled.

**Evidence** [ledger_merge.py L12–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.py#L12-L33) `<module>`; [ledger_merge.json L60–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.json#L60-L94) `<module>`

---

<a id="e-acc-struct-364"></a>

### E-ACC-STRUCT-364 · Ledger Merge · account_type

`data-model` · trigger `metadata` · applies to Ledger Merge · confidence high

On Ledger Merge, `account_type` is an optional Data field. The field `account_type` is read-only. Fetch `account_type` from `account.account_type`. Show `account_type` when an account is selected and it is a ledger.

**Conditions**

- Show `account_type` when an account is selected and it is a ledger.

**Evidence** [ledger_merge.py L12–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.py#L12-L33) `<module>`; [ledger_merge.json L95–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.json#L95-L102) `<module>`

---

<a id="e-acc-struct-365"></a>

### E-ACC-STRUCT-365 · Ledger Merge role grants

`permission` · trigger `permission` · applies to Ledger Merge · confidence high

For Ledger Merge the following grants apply at the base permission level unless otherwise specified. The definition grants create, delete, email, export, print, read, report, share, write to System Manager. The definition grants create, email, export, print, read, report, share, write to Accounts Manager.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [ledger_merge.py L12–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.py#L12-L33) `<module>`; [ledger_merge.json L113–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.json#L113-L142) `<module>`

---

<a id="e-acc-struct-366"></a>

### E-ACC-STRUCT-366 · Ledger Merge Accounts identity and lifecycle

`data-model` · trigger `metadata` · applies to Ledger Merge Accounts · confidence high

The Ledger Merge Accounts definition describes a child table. It has no submission flag. The definition enables renaming. The default sort uses `creation` in descending order.

**Evidence** [ledger_merge_accounts.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge_accounts/ledger_merge_accounts.py#L8-L23) `<module>`; [ledger_merge_accounts.json L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge_accounts/ledger_merge_accounts.json#L1-L13) `<module>`; [ledger_merge_accounts.json L40–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge_accounts/ledger_merge_accounts.json#L40-L49) `<module>`; [ledger_merge_accounts.json L49–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge_accounts/ledger_merge_accounts.json#L49-L53) `<module>`

---

<a id="e-acc-struct-367"></a>

### E-ACC-STRUCT-367 · Ledger Merge Accounts · account, merged, account_name

`data-model` · trigger `metadata` · applies to Ledger Merge Accounts · confidence high

On Ledger Merge Accounts, `account` is a required Link field linked to `Account`. `merged` is an optional Check field and defaults to `0`. The field `merged` is read-only. `account_name` is a required Data field. The field `account_name` is read-only.

**Conditions**

- `account` is a required Link field linked to `Account`.
- `account_name` is a required Data field.

**Evidence** [ledger_merge_accounts.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge_accounts/ledger_merge_accounts.py#L8-L23) `<module>`; [ledger_merge_accounts.json L14–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge_accounts/ledger_merge_accounts.json#L14-L39) `<module>`

---

<a id="e-acc-struct-368"></a>

### E-ACC-STRUCT-368 · Ledger Merge Accounts child permissions

`permission` · trigger `permission` · applies to Ledger Merge Accounts · confidence high

The Ledger Merge Accounts child definition lists no independent role grants. Its permission table is empty.

**Evidence** [ledger_merge_accounts.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge_accounts/ledger_merge_accounts.py#L8-L23) `<module>`; [ledger_merge_accounts.json L49–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge_accounts/ledger_merge_accounts.json#L49-L53) `<module>`

---

<a id="e-acc-struct-369"></a>

### E-ACC-STRUCT-369 · Period Closing Voucher identity and lifecycle

`data-model` · trigger `metadata` · applies to Period Closing Voucher · confidence high

The Period Closing Voucher definition describes a standalone document. It supports submission. The naming pattern is `ACC-PCV-.YYYY.-.#####`. The default sort uses `creation` in descending order.

**Evidence** [period_closing_voucher.py L29–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L29-L49) `<module>`; [period_closing_voucher.json L1–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.json#L1-L23) `<module>`; [period_closing_voucher.json L126–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.json#L126-L137) `<module>`; [period_closing_voucher.json L166–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.json#L166-L172) `<module>`

---

<a id="e-acc-struct-370"></a>

### E-ACC-STRUCT-370 · Period Closing Voucher · transaction_date, fiscal_year, amended_from, company

`data-model` · trigger `metadata` · applies to Period Closing Voucher · confidence high

On Period Closing Voucher, `transaction_date` is an optional Date field and defaults to `Today`. `fiscal_year` is a required Link field linked to `Fiscal Year`. `amended_from` is an optional Link field linked to `Period Closing Voucher`. The field `amended_from` is read-only, excluded from copies, exempt from user permission filtering. `company` is a required Link field linked to `Company`.

**Conditions**

- `fiscal_year` is a required Link field linked to `Fiscal Year`.
- `company` is a required Link field linked to `Company`.

**Evidence** [period_closing_voucher.py L29–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L29-L49) `<module>`; [period_closing_voucher.json L24–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.json#L24-L62) `<module>`

---

<a id="e-acc-struct-371"></a>

### E-ACC-STRUCT-371 · Period Closing Voucher · closing_account_head, stock_value_difference, remarks, gle_processing_status

`data-model` · trigger `metadata` · applies to Period Closing Voucher · confidence high

On Period Closing Voucher, `closing_account_head` is a required Link field linked to `Account`. `stock_value_difference` is an optional Currency field using the linked company’s `default_currency`. The field `stock_value_difference` is read-only, excluded from copies, excluded from printing. Show `stock_value_difference` when the difference is nonzero. `remarks` is a required Small Text field. `gle_processing_status` is an optional Select field with choices in this order — `In Progress`, `Completed`, `Failed`. The field `gle_processing_status` is read-only. Show `gle_processing_status` when document status is nonzero.

**Conditions**

- `closing_account_head` is a required Link field linked to `Account`.
- Show `stock_value_difference` when the difference is nonzero.
- `remarks` is a required Small Text field.
- Show `gle_processing_status` when document status is nonzero.

**Evidence** [period_closing_voucher.py L29–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L29-L49) `<module>`; [period_closing_voucher.json L68–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.json#L68-L104) `<module>`

---

<a id="e-acc-struct-372"></a>

### E-ACC-STRUCT-372 · Period Closing Voucher · error_message, period_end_date, period_start_date

`data-model` · trigger `metadata` · applies to Period Closing Voucher · confidence high

On Period Closing Voucher, `error_message` is an optional Text field. The field `error_message` is read-only. Show `error_message` when ledger processing has failed. `period_end_date` is a required Date field. `period_start_date` is a required Date field.

**Conditions**

- Show `error_message` when ledger processing has failed.
- `period_end_date` is a required Date field.
- `period_start_date` is a required Date field.

**Evidence** [period_closing_voucher.py L29–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L29-L49) `<module>`; [period_closing_voucher.json L105–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.json#L105-L125) `<module>`

---

<a id="e-acc-struct-373"></a>

### E-ACC-STRUCT-373 · Period Closing Voucher role grants

`permission` · trigger `permission` · applies to Period Closing Voucher · confidence high

For Period Closing Voucher the following grants apply at the base permission level unless otherwise specified. The definition grants amend, cancel, create, delete, email, print, read, report, share, submit, write to System Manager, Accounts Manager.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [period_closing_voucher.py L29–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L29-L49) `<module>`; [period_closing_voucher.json L137–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.json#L137-L172) `<module>`

---

<a id="e-acc-struct-374"></a>

### E-ACC-STRUCT-374 · Process Period Closing Voucher identity and lifecycle

`data-model` · trigger `metadata` · applies to Process Period Closing Voucher · confidence high

The Process Period Closing Voucher definition describes a standalone document. It supports submission. The naming pattern is `Process-PCV-{###}`. The default sort uses `creation` in descending order.

**Evidence** [process_period_closing_voucher.py L20–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L20-L40) `<module>`; [process_period_closing_voucher.json L1–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.json#L1-L19) `<module>`; [process_period_closing_voucher.json L82–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.json#L82-L94) `<module>`; [process_period_closing_voucher.json L122–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.json#L122-L128) `<module>`

---

<a id="e-acc-struct-375"></a>

### E-ACC-STRUCT-375 · Process Period Closing Voucher · parent_pcv, status, amended_from, p_l_closing_balance

`data-model` · trigger `metadata` · applies to Process Period Closing Voucher · confidence high

On Process Period Closing Voucher, `parent_pcv` is a required Link field linked to `Period Closing Voucher`. The field `parent_pcv` is indexed for search. `status` is an optional Select field with choices in this order — `Queued`, `Running`, `Paused`, `Completed`, `Cancelled` and defaults to `Queued`. The field `status` is excluded from copies. `amended_from` is an optional Link field linked to `Process Period Closing Voucher`. The field `amended_from` is read-only, excluded from copies, excluded from printing, indexed for search. `p_l_closing_balance` is an optional JSON field. The field `p_l_closing_balance` is excluded from copies.

**Conditions**

- `parent_pcv` is a required Link field linked to `Period Closing Voucher`.

**Evidence** [process_period_closing_voucher.py L20–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L20-L40) `<module>`; [process_period_closing_voucher.json L20–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.json#L20-L52) `<module>`

---

<a id="e-acc-struct-376"></a>

### E-ACC-STRUCT-376 · Process Period Closing Voucher · normal_balances, z_opening_balances, bs_closing_balance

`data-model` · trigger `metadata` · applies to Process Period Closing Voucher · confidence high

On Process Period Closing Voucher, `normal_balances` is an optional Table field linked to `Process Period Closing Voucher Detail`. The field `normal_balances` is excluded from copies. `z_opening_balances` is an optional Table field linked to `Process Period Closing Voucher Detail`. The field `z_opening_balances` is excluded from copies. `bs_closing_balance` is an optional JSON field.

**Evidence** [process_period_closing_voucher.py L20–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L20-L40) `<module>`; [process_period_closing_voucher.json L53–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.json#L53-L71) `<module>`

---

<a id="e-acc-struct-377"></a>

### E-ACC-STRUCT-377 · Process Period Closing Voucher role grants

`permission` · trigger `permission` · applies to Process Period Closing Voucher · confidence high

For Process Period Closing Voucher the following grants apply at the base permission level unless otherwise specified. The definition grants cancel, create, delete, email, export, print, read, report, share, submit, write to System Manager, Accounts Manager.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [process_period_closing_voucher.py L20–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L20-L40) `<module>`; [process_period_closing_voucher.json L94–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.json#L94-L128) `<module>`

---

<a id="e-acc-struct-378"></a>

### E-ACC-STRUCT-378 · Process Period Closing Voucher Detail identity and lifecycle

`data-model` · trigger `metadata` · applies to Process Period Closing Voucher Detail · confidence high

The Process Period Closing Voucher Detail definition describes a child table. It has no submission flag. The definition enables renaming. The default sort uses `creation` in descending order.

**Evidence** [process_period_closing_voucher_detail.py L8–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher_detail/process_period_closing_voucher_detail.py#L8-L24) `<module>`; [process_period_closing_voucher_detail.json L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher_detail/process_period_closing_voucher_detail.json#L1-L13) `<module>`; [process_period_closing_voucher_detail.json L42–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher_detail/process_period_closing_voucher_detail.json#L42-L52) `<module>`; [process_period_closing_voucher_detail.json L52–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher_detail/process_period_closing_voucher_detail.json#L52-L58) `<module>`

---

<a id="e-acc-struct-379"></a>

### E-ACC-STRUCT-379 · Process Period Closing Voucher Detail · processing_date, status, closing_balance, report_type

`data-model` · trigger `metadata` · applies to Process Period Closing Voucher Detail · confidence high

On Process Period Closing Voucher Detail, `processing_date` is an optional Date field. `status` is an optional Select field with choices in this order — `Queued`, `Running`, `Paused`, `Completed`, `Cancelled` and defaults to `Queued`. `closing_balance` is an optional JSON field. `report_type` is an optional Select field with choices in this order — `Profit and Loss`, `Balance Sheet` and defaults to `Profit and Loss`.

**Evidence** [process_period_closing_voucher_detail.py L8–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher_detail/process_period_closing_voucher_detail.py#L8-L24) `<module>`; [process_period_closing_voucher_detail.json L14–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher_detail/process_period_closing_voucher_detail.json#L14-L41) `<module>`

---

<a id="e-acc-struct-380"></a>

### E-ACC-STRUCT-380 · Process Period Closing Voucher Detail child permissions

`permission` · trigger `permission` · applies to Process Period Closing Voucher Detail · confidence high

The Process Period Closing Voucher Detail child definition lists no independent role grants. Its permission table is empty.

**Evidence** [process_period_closing_voucher_detail.py L8–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher_detail/process_period_closing_voucher_detail.py#L8-L24) `<module>`; [process_period_closing_voucher_detail.json L52–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher_detail/process_period_closing_voucher_detail.json#L52-L58) `<module>`

---

<a id="e-acc-struct-381"></a>

### E-ACC-STRUCT-381 · Repost Accounting Ledger identity and lifecycle

`data-model` · trigger `metadata` · applies to Repost Accounting Ledger · confidence high

The Repost Accounting Ledger definition describes a standalone document. It supports submission. The definition enables change tracking. The default sort uses `creation` in descending order.

**Evidence** [repost_accounting_ledger.py L20–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L20-L42) `<module>`; [repost_accounting_ledger.json L1–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.json#L1-L25) `<module>`; [repost_accounting_ledger.json L105–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.json#L105-L115) `<module>`; [repost_accounting_ledger.json L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.json#L132-L138) `<module>`

---

<a id="e-acc-struct-382"></a>

### E-ACC-STRUCT-382 · Repost Accounting Ledger · company, amended_from, vouchers, delete_cancelled_entries

`data-model` · trigger `metadata` · applies to Repost Accounting Ledger · confidence high

On Repost Accounting Ledger, `company` is an optional Link field linked to `Company`. `amended_from` is an optional Link field linked to `Repost Accounting Ledger`. The field `amended_from` is read-only, excluded from copies, excluded from printing. `vouchers` is an optional Table field linked to `Repost Accounting Ledger Items`. `delete_cancelled_entries` is an optional Check field and defaults to `0`.

**Evidence** [repost_accounting_ledger.py L20–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L20-L42) `<module>`; [repost_accounting_ledger.json L26–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.json#L26-L62) `<module>`

---

<a id="e-acc-struct-383"></a>

### E-ACC-STRUCT-383 · Repost Accounting Ledger · error_log, status, scheduled_job

`data-model` · trigger `metadata` · applies to Repost Accounting Ledger · confidence high

On Repost Accounting Ledger, `error_log` is an optional Code field. The field `error_log` is read-only, excluded from copies, excluded from printing. `status` is an optional Select field with choices in this order — blank, `Queued`, `In Progress`, `Partially Reposted`, `Completed`, `Failed`, `Cancelled`. The field `status` is read-only, excluded from copies. Show `status` when document status is at least 1. `scheduled_job` is an optional Link field linked to `RQ Job`. The field `scheduled_job` is read-only, hidden, excluded from copies.

**Conditions**

- Show `status` when document status is at least 1.

**Evidence** [repost_accounting_ledger.py L20–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L20-L42) `<module>`; [repost_accounting_ledger.json L68–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.json#L68-L104) `<module>`

---

<a id="e-acc-struct-384"></a>

### E-ACC-STRUCT-384 · Repost Accounting Ledger role grants

`permission` · trigger `permission` · applies to Repost Accounting Ledger · confidence high

For Repost Accounting Ledger the following grants apply at the base permission level unless otherwise specified. The definition grants amend, cancel, create, delete, email, export, print, read, report, select, share, submit, write to System Manager.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [repost_accounting_ledger.py L20–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L20-L42) `<module>`; [repost_accounting_ledger.json L115–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.json#L115-L138) `<module>`

---

<a id="e-acc-struct-385"></a>

### E-ACC-STRUCT-385 · Repost Accounting Ledger Items identity and lifecycle

`data-model` · trigger `metadata` · applies to Repost Accounting Ledger Items · confidence high

The Repost Accounting Ledger Items definition describes a child table. It has no submission flag. The definition enables renaming. The default sort uses `creation` in descending order.

**Evidence** [repost_accounting_ledger_items.py L8–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger_items/repost_accounting_ledger_items.py#L8-L24) `<module>`; [repost_accounting_ledger_items.json L1–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger_items/repost_accounting_ledger_items.json#L1-L17) `<module>`; [repost_accounting_ledger_items.json L63–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger_items/repost_accounting_ledger_items.json#L63-L72) `<module>`; [repost_accounting_ledger_items.json L72–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger_items/repost_accounting_ledger_items.json#L72-L77) `<module>`

---

<a id="e-acc-struct-386"></a>

### E-ACC-STRUCT-386 · Repost Accounting Ledger Items · voucher_type, voucher_no, status, traceback

`data-model` · trigger `metadata` · applies to Repost Accounting Ledger Items · confidence high

On Repost Accounting Ledger Items, `voucher_type` is a required Link field linked to `DocType`. `voucher_no` is a required Dynamic Link field whose target type comes from `voucher_type`. `status` is an optional Select field with choices in this order — `Pending`, `Reposted`, `Skipped`, `Failed` and defaults to `Pending`. The field `status` is read-only, excluded from copies. `traceback` is an optional Code field. The field `traceback` is read-only, excluded from copies.

**Conditions**

- `voucher_type` is a required Link field linked to `DocType`.
- `voucher_no` is a required Dynamic Link field whose target type comes from `voucher_type`.

**Evidence** [repost_accounting_ledger_items.py L8–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger_items/repost_accounting_ledger_items.py#L8-L24) `<module>`; [repost_accounting_ledger_items.json L18–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger_items/repost_accounting_ledger_items.json#L18-L62) `<module>`

---

<a id="e-acc-struct-387"></a>

### E-ACC-STRUCT-387 · Repost Accounting Ledger Items child permissions

`permission` · trigger `permission` · applies to Repost Accounting Ledger Items · confidence high

The Repost Accounting Ledger Items child definition lists no independent role grants. Its permission table is empty.

**Evidence** [repost_accounting_ledger_items.py L8–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger_items/repost_accounting_ledger_items.py#L8-L24) `<module>`; [repost_accounting_ledger_items.json L72–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger_items/repost_accounting_ledger_items.json#L72-L77) `<module>`

---

<a id="e-acc-struct-388"></a>

### E-ACC-STRUCT-388 · Repost Allowed Types identity and lifecycle

`data-model` · trigger `metadata` · applies to Repost Allowed Types · confidence high

The Repost Allowed Types definition describes a child table. It has no submission flag. The definition enables renaming. The default sort uses `creation` in descending order.

**Evidence** [repost_allowed_types.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_allowed_types/repost_allowed_types.py#L8-L21) `<module>`; [repost_allowed_types.json L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_allowed_types/repost_allowed_types.json#L1-L11) `<module>`; [repost_allowed_types.json L19–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_allowed_types/repost_allowed_types.json#L19-L29) `<module>`; [repost_allowed_types.json L29–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_allowed_types/repost_allowed_types.json#L29-L34) `<module>`

---

<a id="e-acc-struct-389"></a>

### E-ACC-STRUCT-389 · Repost Allowed Types · document_type

`data-model` · trigger `metadata` · applies to Repost Allowed Types · confidence high

On Repost Allowed Types, `document_type` is an optional Link field linked to `DocType`.

**Evidence** [repost_allowed_types.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_allowed_types/repost_allowed_types.py#L8-L21) `<module>`; [repost_allowed_types.json L12–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_allowed_types/repost_allowed_types.json#L12-L18) `<module>`

---

<a id="e-acc-struct-390"></a>

### E-ACC-STRUCT-390 · Repost Allowed Types child permissions

`permission` · trigger `permission` · applies to Repost Allowed Types · confidence high

The Repost Allowed Types child definition lists no independent role grants. Its permission table is empty.

**Evidence** [repost_allowed_types.py L8–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_allowed_types/repost_allowed_types.py#L8-L21) `<module>`; [repost_allowed_types.json L29–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_allowed_types/repost_allowed_types.json#L29-L34) `<module>`

---

<a id="e-acc-struct-391"></a>

### E-ACC-STRUCT-391 · Repost Payment Ledger identity and lifecycle

`data-model` · trigger `metadata` · applies to Repost Payment Ledger · confidence high

The Repost Payment Ledger definition describes a standalone document. It supports submission. The definition enables change tracking. The default sort uses `creation` in descending order.

**Evidence** [repost_payment_ledger.py L56–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L56-L77) `<module>`; [repost_payment_ledger.json L1–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.json#L1-L22) `<module>`; [repost_payment_ledger.json L99–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.json#L99-L109) `<module>`; [repost_payment_ledger.json L161–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.json#L161-L167) `<module>`

---

<a id="e-acc-struct-392"></a>

### E-ACC-STRUCT-392 · Repost Payment Ledger · posting_date, voucher_type, amended_from, company

`data-model` · trigger `metadata` · applies to Repost Payment Ledger · confidence high

On Repost Payment Ledger, `posting_date` is a required Date field and defaults to `Today`. `voucher_type` is an optional Link field linked to `DocType`. Show `voucher_type` when manual selection is off. `amended_from` is an optional Link field linked to `Repost Payment Ledger`. The field `amended_from` is read-only, excluded from copies, excluded from printing. `company` is a required Link field linked to `Company`.

**Conditions**

- `posting_date` is a required Date field and defaults to `Today`.
- Show `voucher_type` when manual selection is off.
- `company` is a required Link field linked to `Company`.

**Evidence** [repost_payment_ledger.py L56–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L56-L77) `<module>`; [repost_payment_ledger.json L23–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.json#L23-L53) `<module>`

---

<a id="e-acc-struct-393"></a>

### E-ACC-STRUCT-393 · Repost Payment Ledger · repost_vouchers, repost_status, add_manually, repost_error_log

`data-model` · trigger `metadata` · applies to Repost Payment Ledger · confidence high

On Repost Payment Ledger, `repost_vouchers` is an optional Table field linked to `Repost Payment Ledger Items`. `repost_status` is an optional Select field with choices in this order — blank, `Queued`, `Failed`, `Completed`. The field `repost_status` is read-only. `add_manually` is an optional Check field and defaults to `0`. `repost_error_log` is an optional Long Text field. Show `repost_error_log` when the error log is populated.

**Conditions**

- Show `repost_error_log` when the error log is populated.

**Evidence** [repost_payment_ledger.py L56–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L56-L77) `<module>`; [repost_payment_ledger.json L68–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.json#L68-L98) `<module>`

---

<a id="e-acc-struct-394"></a>

### E-ACC-STRUCT-394 · Repost Payment Ledger role grants

`permission` · trigger `permission` · applies to Repost Payment Ledger · confidence high

For Repost Payment Ledger the following grants apply at the base permission level unless otherwise specified. The definition grants amend, cancel, create, delete, email, export, print, read, report, select, share, submit, write to System Manager. The definition grants create, delete, email, export, print, read, report, share, submit, write to Accounts Manager. The definition grants create, email, export, print, read, report, share, write to Accounts User. The definition grants email, export, print, read, report, share, write to Accounts Manager at permission level 1.

**Conditions**

- Access depends on the applicable role and permission level.

**Evidence** [repost_payment_ledger.py L56–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L56-L77) `<module>`; [repost_payment_ledger.json L109–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.json#L109-L167) `<module>`

---

<a id="e-acc-struct-395"></a>

### E-ACC-STRUCT-395 · Repost Payment Ledger Items identity and lifecycle

`data-model` · trigger `metadata` · applies to Repost Payment Ledger Items · confidence high

The Repost Payment Ledger Items definition describes a child table. It has no submission flag. The default sort uses `creation` in descending order.

**Evidence** [repost_payment_ledger_items.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger_items/repost_payment_ledger_items.py#L8-L22) `<module>`; [repost_payment_ledger_items.json L1–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger_items/repost_payment_ledger_items.json#L1-L11) `<module>`; [repost_payment_ledger_items.json L28–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger_items/repost_payment_ledger_items.json#L28-L37) `<module>`; [repost_payment_ledger_items.json L37–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger_items/repost_payment_ledger_items.json#L37-L42) `<module>`

---

<a id="e-acc-struct-396"></a>

### E-ACC-STRUCT-396 · Repost Payment Ledger Items · voucher_type, voucher_no

`data-model` · trigger `metadata` · applies to Repost Payment Ledger Items · confidence high

On Repost Payment Ledger Items, `voucher_type` is a required Link field linked to `DocType`. `voucher_no` is a required Dynamic Link field whose target type comes from `voucher_type`.

**Conditions**

- `voucher_type` is a required Link field linked to `DocType`.
- `voucher_no` is a required Dynamic Link field whose target type comes from `voucher_type`.

**Evidence** [repost_payment_ledger_items.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger_items/repost_payment_ledger_items.py#L8-L22) `<module>`; [repost_payment_ledger_items.json L12–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger_items/repost_payment_ledger_items.json#L12-L27) `<module>`

---

<a id="e-acc-struct-397"></a>

### E-ACC-STRUCT-397 · Repost Payment Ledger Items child permissions

`permission` · trigger `permission` · applies to Repost Payment Ledger Items · confidence high

The Repost Payment Ledger Items child definition lists no independent role grants. Its permission table is empty.

**Evidence** [repost_payment_ledger_items.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger_items/repost_payment_ledger_items.py#L8-L22) `<module>`; [repost_payment_ledger_items.json L37–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger_items/repost_payment_ledger_items.json#L37-L42) `<module>`

---

<a id="e-acc-struct-398"></a>

### E-ACC-STRUCT-398 · Compute the balance used by account constraints

`calculation` · trigger `called-by:get_balance_on` · applies to Account · confidence high

For calls with only the account key take optional date, party type, party and cost centre from request fields. Filter uncancelled ledger rows to an explicit date inclusively, otherwise use today for fiscal lookup without an upper posting bound. If no fiscal year covers a nonfuture date return zero. For a missing future year retry fiscal lookup at today. Require account read unless bypassed and party read when both party fields are supplied. Use an inclusive account subtree for groups or exact account for leaves and apply a supplied centre analogously only for Profit and Loss. Include blank and null books only in these calls. Use account currency except for groups denominated in company `default_currency`. Use the integer currency precision default when neither null nor blank. Otherwise take the precision from the number format default, falling back to two decimals.

**Conditions**

- For calls with only the account key take optional date, party type, party and cost centre from request fields.
- Filter uncancelled ledger rows to an explicit date inclusively, otherwise use today for fiscal lookup without an upper posting bound.
- If no fiscal year covers a nonfuture date return zero.
- Require account read unless bypassed and party read when both party fields are supplied.
- Use an inclusive account subtree for groups or exact account for leaves and apply a supplied centre analogously only for Profit and Loss.
- Include blank and null books only in these calls.
- Use account currency except for groups denominated in company `default_currency`.

**Steps**

1. For calls with only the account key take optional date, party type, party and cost centre from request fields.
2. Filter uncancelled ledger rows to an explicit date inclusively, otherwise use today for fiscal lookup without an upper posting bound.
3. If no fiscal year covers a nonfuture date return zero.
4. For a missing future year retry fiscal lookup at today.
5. Require account read unless bypassed and party read when both party fields are supplied.
6. Use an inclusive account subtree for groups or exact account for leaves and apply a supplied centre analogously only for Profit and Loss.
7. Include blank and null books only in these calls.
8. Use account currency except for groups denominated in company `default_currency`.

**Settings**

- Company `default_currency` identifies groups using company amounts.
- The `currency_precision` default takes precedence over `number_format`.

**Refused when**

- Account read denial prevents calculating a protected balance without the bypass.
- An inaccessible supplied party blocks the party-filtered calculation.

**Edge cases**

- If no fiscal year covers a nonfuture date return zero.

**Formula**

Balance equals sum of individually database-rounded debits less the same sum of credits at currency precision, converting a null total to zero.

**Evidence** [account.py L388–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L388-L390) `Account.validate_balance_must_be_debit_or_credit`; [account.py L765–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L765-L774) `get_balance_after_merge`; [utils.py L200–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L200-L248) `get_balance_on`; [utils.py L250–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L250-L286) `get_balance_on`; [utils.py L303–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L303-L343) `get_balance_on`; [utils.py L1328–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1328-L1334) `get_currency_precision`

**Tests cited** `TestAccount.test_account_balance`, `TestAccount.test_merge_into_account_with_balance_must_be`

---

<a id="e-acc-struct-399"></a>

### E-ACC-STRUCT-399 · Roll up visible tree balances

`calculation` · trigger `called-by:get_account_balances_coa` · applies to Account · confidence high

Start both balance maps at zero for permitted company accounts in left boundary order. Group permitted uncancelled company ledger rows by account, including null and blank books plus the populated company default book only when `include_default_fb_balances` is enabled. In each currency sum individually rounded debits less individually rounded credits at currency precision. Walk the account list in reverse and add each company amount into its parent only. Return account keys and both currency codes and balances. Account currency balances do not roll up. Use the integer currency precision default when neither null nor blank. Otherwise take the precision from the number format default, falling back to two decimals.

**Conditions**

- Group permitted uncancelled company ledger rows by account, including null and blank books plus the populated company default book only when `include_default_fb_balances` is enabled.
- Walk the account list in reverse and add each company amount into its parent only.

**Steps**

1. Start both balance maps at zero for permitted company accounts in left boundary order.
2. Group permitted uncancelled company ledger rows by account, including null and blank books plus the populated company default book only when `include_default_fb_balances` is enabled.
3. In each currency sum individually rounded debits less individually rounded credits at currency precision.
4. Walk the account list in reverse and add each company amount into its parent only.
5. Return account keys and both currency codes and balances.
6. Account currency balances do not roll up.

**Settings**

- Company `default_finance_book` optionally contributes to tree totals.
- The `currency_precision` default takes precedence over `number_format`.

**Formula**

Parent company amount equals direct net plus accumulated child company amounts.

**Evidence** [account_tree.js L120–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account_tree.js#L120-L140) `<module>`; [utils.py L1556–1620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1556-L1620) `get_account_balances_coa`; [utils.py L1328–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1328-L1334) `get_currency_precision`

---

<a id="e-acc-struct-400"></a>

### E-ACC-STRUCT-400 · Select tree rows

`integration` · trigger `called-by:get_children` · applies to Account, Cost Center · confidence high

Decode a string `include_disabled` flag as JSON. Read permitted rows below status 2 and omit disabled rows by default where supported, otherwise expose their flag when requested. For roots require blank or null parent and the supplied company. For children filter by parent alone. Return key and group expansion flag with display name and number, plus currency, freeze state and root classification for accounts and report classification for root accounts. Delegate ordering of accounts to `sort_accounts`.

**Conditions**

- Read permitted rows below status 2 and omit disabled rows by default where supported, otherwise expose their flag when requested.
- For roots require blank or null parent and the supplied company.

**Steps**

1. Decode a string `include_disabled` flag as JSON.
2. Read permitted rows below status 2 and omit disabled rows by default where supported, otherwise expose their flag when requested.
3. For roots require blank or null parent and the supplied company.
4. For children filter by parent alone.
5. Return key and group expansion flag with display name and number, plus currency, freeze state and root classification for accounts and report classification for root accounts.
6. Delegate ordering of accounts to `sort_accounts`.

**Evidence** [account_tree.js L55–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account_tree.js#L55-L55) `<module>`; [cost_center_tree.js L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center_tree.js#L14-L14) `<module>`; [utils.py L1479–1517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1479-L1517) `get_children`

---

<a id="e-acc-struct-401"></a>

### E-ACC-STRUCT-401 · Insert a tree account

`defaulting` · trigger `called-by:add_ac` · applies to Account · confidence high

Use supplied arguments or request fields and remove `ignore_permissions`. Require account creation rights, normalize tree arguments, fall back to the selected parent and clear `old_parent`. Initialize `freeze_account` to No. Root creation clears the parent and bypasses mandatory fields. Insert and return the key.

**Conditions**

- Require account creation rights, normalize tree arguments, fall back to the selected parent and clear `old_parent`.

**Steps**

1. Use supplied arguments or request fields and remove `ignore_permissions`.
2. Require account creation rights, normalize tree arguments, fall back to the selected parent and clear `old_parent`.
3. Initialize `freeze_account` to No.
4. Root creation clears the parent and bypasses mandatory fields.
5. Insert and return the key.

**Refused when**

- Lack of account creation permission blocks tree insertion.

**Evidence** [account_tree.js L143–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account_tree.js#L143-L143) `<module>`; [utils.py L445–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L445-L471) `add_ac`

---

<a id="e-acc-struct-402"></a>

### E-ACC-STRUCT-402 · Resolve warehouse account fallbacks

`defaulting` · trigger `called-by:stock_ledger_entry_exists` · applies to Account · confidence high

Use the request's company warehouse map unless empty or testing. Rebuild in left then right boundary order. Prefer an explicit warehouse account, then a mapped parent's account when available. When the map is empty and a parent exists, search the nearest containing same-company warehouse with a nonempty account. Otherwise fall back on missing values to the company default inventory account and finally a sole company Stock ledger if exactly one exists. With error raising disabled omit unresolved warehouses and cache resolved entries including account currency.

**Conditions**

- Use the request's company warehouse map unless empty or testing.
- Prefer an explicit warehouse account, then a mapped parent's account when available.
- When the map is empty and a parent exists, search the nearest containing same-company warehouse with a nonempty account.
- Otherwise fall back on missing values to the company default inventory account and finally a sole company Stock ledger if exactly one exists.

**Steps**

1. Use the request's company warehouse map unless empty or testing.
2. Rebuild in left then right boundary order.
3. Prefer an explicit warehouse account, then a mapped parent's account when available.
4. When the map is empty and a parent exists, search the nearest containing same-company warehouse with a nonempty account.
5. Otherwise fall back on missing values to the company default inventory account and finally a sole company Stock ledger if exactly one exists.
6. With error raising disabled omit unresolved warehouses and cache resolved entries including account currency.

**Settings**

- Company `default_inventory_account` precedes the sole stock ledger fallback.

**Edge cases**

- Otherwise fall back on missing values to the company default inventory account and finally a sole company Stock ledger if exactly one exists.

**Evidence** [account.py L260–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L260-L260) `Account.validate_stock_account_type_change`; [account.py L267–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L267-L280) `Account.stock_ledger_entry_exists`; [__init__.py L19–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L19-L64) `get_warehouse_account_map`; [__init__.py L67–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L96) `get_warehouse_account`; [__init__.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L107-L108) `get_company_default_inventory_account`; [__init__.py L111–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L111-L114) `get_company_stock_accounts`

**Tests cited** `TestAccount.test_stock_account_type_change_with_ledger_entries`

---

<a id="e-acc-struct-403"></a>

### E-ACC-STRUCT-403 · Stop postings to disabled ledgers

`validation` · trigger `called-by:make_gl_entries` · applies to Account · confidence high

On the noncancellation path intersect populated batch accounts with disabled nongroup accounts of the first row's company after the period check. An empty intersection passes.

**Conditions**

- On the noncancellation path intersect populated batch accounts with disabled nongroup accounts of the first row's company after the period check.

**Refused when**

- Any match blocks creation and lists the disabled accounts.

**Edge cases**

- An empty intersection passes.

**Evidence** [account.py L330–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L330-L336) `Account.validate_disabled`; [general_ledger.py L47–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L51) `make_gl_entries`; [general_ledger.py L141–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L141-L157) `validate_disabled_accounts`

---

<a id="e-acc-struct-404"></a>

### E-ACC-STRUCT-404 · Insert a tree cost centre

`defaulting` · trigger `called-by:add_cc` · applies to Cost Center · confidence high

Use supplied values or request fields and normalize the tree arguments. If `parent_cost_center` equals the company, append the cached abbreviation separated by a spaced hyphen. Fill any missing parent from the selected node, blank `old_parent`, insert and return the key.

**Conditions**

- If `parent_cost_center` equals the company, append the cached abbreviation separated by a spaced hyphen.

**Steps**

1. Use supplied values or request fields and normalize the tree arguments.
2. If `parent_cost_center` equals the company, append the cached abbreviation separated by a spaced hyphen.
3. Fill any missing parent from the selected node, blank `old_parent`, insert and return the key.

**Evidence** [cost_center_tree.js L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center_tree.js#L28-L28) `<module>`; [utils.py L475–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L475-L497) `add_cc`

---

<a id="e-acc-struct-405"></a>

### E-ACC-STRUCT-405 · Rewrite exact category operands

`automation` · trigger `after_rename` · applies to Account Category · confidence high

Skip empty formulas and literal parsing syntax or value errors. Recurse through the condition lists of logical mappings. In three-element conditions for `account_category` except case-insensitive like and not like, substitute exact old names in scalar strings or individual string list members. Leave other operands unchanged. Bulk write JSON only for changed formulas without updating modification times.

**Conditions**

- Skip empty formulas and literal parsing syntax or value errors.
- In three-element conditions for `account_category` except case-insensitive like and not like, substitute exact old names in scalar strings or individual string list members.
- Bulk write JSON only for changed formulas without updating modification times.

**Steps**

1. Skip empty formulas and literal parsing syntax or value errors.
2. Recurse through the condition lists of logical mappings.
3. In three-element conditions for `account_category` except case-insensitive like and not like, substitute exact old names in scalar strings or individual string list members.
4. Leave other operands unchanged.
5. Bulk write JSON only for changed formulas without updating modification times.

**Evidence** [account_category.py L45–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.py#L45-L51) `AccountCategory.after_rename`; [financial_report_engine.py L981–983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L981-L983) `FormulaFieldUpdater.__init__`; [financial_report_engine.py L985–1006](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L985-L1006) `FormulaFieldUpdater.update_in_rows`; [financial_report_engine.py L1008–1030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1008-L1030) `FormulaFieldUpdater._update_recursive`; [financial_report_engine.py L1032–1040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1032-L1040) `FormulaFieldUpdater._update_value`

---

<a id="e-acc-struct-406"></a>

### E-ACC-STRUCT-406 · Enforce closing history on ledger writes

`validation` · trigger `called-by:save_entries` · applies to Period Closing Voucher · confidence high

For a nonempty batch after the freezing check, exempt Period Closing Voucher from this additional posting guard. Otherwise use the first company's submitted closings regardless of processing state. If any row is an opening, require that the company has no submitted closing. Compare the first posting date to the latest submitted closing end inclusively. No closing permits posting.

**Conditions**

- For a nonempty batch after the freezing check, exempt Period Closing Voucher from this additional posting guard.
- If any row is an opening, require that the company has no submitted closing.

**Steps**

1. For a nonempty batch after the freezing check, exempt Period Closing Voucher from this additional posting guard.
2. Otherwise use the first company's submitted closings regardless of processing state.
3. If any row is an opening, require that the company has no submitted closing.
4. Compare the first posting date to the latest submitted closing end inclusively.
5. No closing permits posting.

**Refused when**

- A submitted close prevents creation of an opening even at a later date.
- A posting dated on or before the last closed end is refused for creation or amendment with the cutoff date.

**Edge cases**

- Otherwise use the first company's submitted closings regardless of processing state.

**Evidence** [period_closing_voucher.py L43–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L43-L46) `<module>`; [general_ledger.py L444–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L444-L459) `save_entries`; [general_ledger.py L873–884](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L873-L884) `validate_opening_entry_against_pcv`; [general_ledger.py L887–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L887-L899) `validate_against_pcv`

**Tests cited** `TestPeriodClosingVoucher.test_gl_entries_restrictions`

---

<a id="e-acc-struct-407"></a>

### E-ACC-STRUCT-407 · Resolve perpetual inventory

`defaulting` · trigger `called-by:has_stock_transactions` · applies to Period Closing Voucher · confidence high

For a missing company use the test company in tests or the default company otherwise. Cache the company `enable_perpetual_inventory` value locally with fallback zero. A falsy result bypasses the stock transaction gate.

**Steps**

1. For a missing company use the test company in tests or the default company otherwise.
2. Cache the company `enable_perpetual_inventory` value locally with fallback zero.
3. A falsy result bypasses the stock transaction gate.

**Settings**

- Company `enable_perpetual_inventory` controls the stock gate.

**Evidence** [period_closing_voucher.py L192–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L192-L195) `PeriodClosingVoucher.has_stock_transactions`; [__init__.py L79–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L79-L91) `is_perpetual_inventory_enabled`

**Tests cited** `TestPeriodClosingVoucher.test_stock_validations_before_period_closing`

---

<a id="e-acc-struct-408"></a>

### E-ACC-STRUCT-408 · Name amended requests

`naming` · trigger `autoname` · applies to Period Closing Voucher, Cost Center Allocation, Process Period Closing Voucher, Repost Accounting Ledger, Repost Payment Ledger · confidence high

With `amended_from` populated, consult the per-type amendment action or the global fallback. Default Naming continues the ordinary naming chain. Otherwise append a hyphen and 1 to the original key for its first amendment. If the source already has an amendment reference, remove its last hyphen segment and replace it with the integer conversion of that segment plus one. A generated amendment key ends naming immediately.

**Conditions**

- If the source already has an amendment reference, remove its last hyphen segment and replace it with the integer conversion of that segment plus one.

**Steps**

1. With `amended_from` populated, consult the per-type amendment action or the global fallback.
2. Default Naming continues the ordinary naming chain.
3. Otherwise append a hyphen and 1 to the original key for its first amendment.
4. If the source already has an amendment reference, remove its last hyphen segment and replace it with the integer conversion of that segment plus one.
5. A generated amendment key ends naming immediately.

**Settings**

- Amended Document Naming Settings action overrides Document Naming Settings `default_amend_naming`.

**Edge cases**

- Otherwise append a hyphen and 1 to the original key for its first amendment.

**Evidence** [period_closing_voucher.py L38–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/period_closing_voucher/period_closing_voucher.py#L38-L39) `<module>`; [cost_center_allocation.py L49–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L49-L53) `<module>`; [process_period_closing_voucher.py L33–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_period_closing_voucher/process_period_closing_voucher.py#L33-L39) `<module>`; [repost_accounting_ledger.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L33-L41) `<module>`; [repost_payment_ledger.py L69–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_payment_ledger/repost_payment_ledger.py#L69-L76) `<module>`; [naming.py L178–199](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L199) `set_new_name`; [naming.py L564–581](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L564-L581) `_set_amended_name`

---

<a id="e-acc-struct-409"></a>

### E-ACC-STRUCT-409 · Resolve controller and metadata naming precedence

`naming` · trigger `autoname` · applies to Accounting Period, all package documents · confidence high

For ordinary singleton creation use the document type itself. If a key is still missing after any amendment handling, try document naming rules, then controller autoname, then declared naming options. Field naming takes a trimmed string. If no key results, generate a hash and validate the final name. Consequently a controller-supplied Accounting Period key takes precedence over field naming.

**Conditions**

- If a key is still missing after any amendment handling, try document naming rules, then controller autoname, then declared naming options.
- If no key results, generate a hash and validate the final name.

**Steps**

1. For ordinary singleton creation use the document type itself.
2. If a key is still missing after any amendment handling, try document naming rules, then controller autoname, then declared naming options.
3. Field naming takes a trimmed string.
4. If no key results, generate a hash and validate the final name.
5. Consequently a controller-supplied Accounting Period key takes precedence over field naming.

**Edge cases**

- If no key results, generate a hash and validate the final name.

**Evidence** [accounting_period.py L57–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L57-L59) `AccountingPeriod.autoname`; [naming.py L178–199](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L199) `set_new_name`; [naming.py L584–590](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L584-L590) `_field_autoname`

---

<a id="e-acc-struct-410"></a>

### E-ACC-STRUCT-410 · Enforce fields fixed after creation

`validation` · trigger `validate` · applies to Account, Fiscal Year, Ledger Merge · confidence high

Skip during imports, on new records or when `ignore_validate_constants` is set. On existing records compare stored and submitted values for Account company, Fiscal Year start, end and `is_short_year`, and Ledger Merge destination, company and `root_type`. Convert stored date and datetime values to strings before comparing.

**Conditions**

- Skip during imports, on new records or when `ignore_validate_constants` is set.
- Convert stored date and datetime values to strings before comparing.

**Steps**

1. Skip during imports, on new records or when `ignore_validate_constants` is set.
2. On existing records compare stored and submitted values for Account company, Fiscal Year start, end and `is_short_year`, and Ledger Merge destination, company and `root_type`.
3. Convert stored date and datetime values to strings before comparing.

**Refused when**

- A difference raises `CannotChangeConstantError` and identifies the field that cannot be changed.

**Evidence** [account.py L76–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L76-L76) `<module>`; [account.json L71–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L71-L84) `<module>`; [fiscal_year.json L38–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.json#L38-L81) `<module>`; [ledger_merge.json L23–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/ledger_merge/ledger_merge.json#L23-L75) `<module>`; [document.py L3338–3360](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3338-L3360) `Document._validate_constants`

**Tests cited** `TestAccount.test_company_of_account_cannot_be_changed`

---

<a id="e-acc-struct-411"></a>

### E-ACC-STRUCT-411 · Order accounts in the tree

`calculation` · trigger `called-by:get_children` · applies to Account · confidence high

Compare whole display keys lexically when the first key begins with an all-digit token split at nonword characters, or for any nonroot comparison. For remaining roots prefer Balance Sheet on report differences, Asset on root differences, Liability before Equity and Income before Expense. Otherwise the comparator puts the first operand later, even on an unnumbered root tie.

**Conditions**

- Compare whole display keys lexically when the first key begins with an all-digit token split at nonword characters, or for any nonroot comparison.
- For remaining roots prefer Balance Sheet on report differences, Asset on root differences, Liability before Equity and Income before Expense.

**Steps**

1. Compare whole display keys lexically when the first key begins with an all-digit token split at nonword characters, or for any nonroot comparison.
2. For remaining roots prefer Balance Sheet on report differences, Asset on root differences, Liability before Equity and Income before Expense.
3. Otherwise the comparator puts the first operand later, even on an unnumbered root tie.

**Edge cases**

- Otherwise the comparator puts the first operand later, even on an unnumbered root tie.

**Porting notes**

- The mixed numbered and unnumbered comparator can depend on input order.

**Formula**

Lexical comparison returns positive one for greater, negative one for smaller and zero for equal keys.

**Evidence** [account_tree.js L55–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account_tree.js#L55-L55) `<module>`; [utils.py L1512–1517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1512-L1517) `get_children`; [financial_statements.py L599–601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L599-L601) `sort_accounts`; [financial_statements.py L602–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L602-L618) `sort_accounts.compare_accounts`; [financial_statements.py L620–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L620-L620) `sort_accounts`

---

<a id="e-acc-struct-412"></a>

### E-ACC-STRUCT-412 · Seed reports from prior snapshots

`report` · trigger `called-by:set_gl_entries_by_account` · applies to Account Closing Balance · confidence high

When no lower date is supplied and neither the ignore setting nor ledger access restrictions prohibit snapshots, select the latest submitted company closing ending strictly before the report period. If present, include its Account Closing Balance rows, start the ledger scan the following day and request opening exclusion. Otherwise scan directly. Filter uncancelled company entries through the upper date. Honor requested opening exclusion only when the legacy opening check is active. With presentation currency supplied and reporting currency ignored, convert the result before indexing by account.

**Conditions**

- When no lower date is supplied and neither the ignore setting nor ledger access restrictions prohibit snapshots, select the latest submitted company closing ending strictly before the report period.
- If present, include its Account Closing Balance rows, start the ledger scan the following day and request opening exclusion.
- Honor requested opening exclusion only when the legacy opening check is active.
- With presentation currency supplied and reporting currency ignored, convert the result before indexing by account.

**Steps**

1. When no lower date is supplied and neither the ignore setting nor ledger access restrictions prohibit snapshots, select the latest submitted company closing ending strictly before the report period.
2. If present, include its Account Closing Balance rows, start the ledger scan the following day and request opening exclusion.
3. Otherwise scan directly.
4. Filter uncancelled company entries through the upper date.
5. Honor requested opening exclusion only when the legacy opening check is active.
6. With presentation currency supplied and reporting currency ignored, convert the result before indexing by account.

**Settings**

- Accounts Settings `ignore_account_closing_balance` forces direct scanning.
- Accounts Settings `ignore_is_opening_check_for_reporting` suppresses the opening exclusion.

**Edge cases**

- Otherwise scan directly.

**Evidence** [account_closing_balance.py L26–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L26-L41) `<module>`; [financial_statements.py L623–692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L623-L692) `set_gl_entries_by_account`; [financial_statements.py L741–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L741-L753) `get_accounting_entries`

**Tests cited** `TestPeriodClosingVoucher.test_dimension_grouped_opening_balance_matches_gl_scan`

---

<a id="e-acc-struct-413"></a>

### E-ACC-STRUCT-413 · Filter snapshot and ledger columns

`report` · trigger `called-by:get_accounting_entries` · applies to Account Closing Balance · confidence high

Apply company and permission constraints, optional inclusive ledger start, and if requested exclude closing vouchers or flagged snapshot rows. Restrict to leaf accounts when both tree bounds or a root type are supplied, matching inclusive bounds and any supplied root. Filter selected projects, deduplicated inclusive centre subtrees and selected active dimension values, expanding trees. Include the selected book plus blank and null, adding the company default when requested. Return company and account debit and credit, adding reporting amounts unless ignored. When grouped, sum per account, otherwise include the requested dimension on supported types.

**Conditions**

- Apply company and permission constraints, optional inclusive ledger start, and if requested exclude closing vouchers or flagged snapshot rows.
- Restrict to leaf accounts when both tree bounds or a root type are supplied, matching inclusive bounds and any supplied root.
- Include the selected book plus blank and null, adding the company default when requested.
- Return company and account debit and credit, adding reporting amounts unless ignored.
- When grouped, sum per account, otherwise include the requested dimension on supported types.

**Steps**

1. Apply company and permission constraints, optional inclusive ledger start, and if requested exclude closing vouchers or flagged snapshot rows.
2. Restrict to leaf accounts when both tree bounds or a root type are supplied, matching inclusive bounds and any supplied root.
3. Filter selected projects, deduplicated inclusive centre subtrees and selected active dimension values, expanding trees.
4. Include the selected book plus blank and null, adding the company default when requested.
5. Return company and account debit and credit, adding reporting amounts unless ignored.
6. When grouped, sum per account, otherwise include the requested dimension on supported types.

**Settings**

- Company `default_finance_book` participates when `include_default_book_entries` is set.

**Refused when**

- Requesting default entries alongside a different populated selected and company book requires turning off default inclusion.
- A nonexistent selected cost centre stops the report and identifies the centre.

**Evidence** [account_closing_balance.py L26–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_closing_balance/account_closing_balance.py#L26-L41) `<module>`; [financial_statements.py L695–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L695-L769) `get_accounting_entries`; [financial_statements.py L772–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L772-L783) `get_account_filter_query`; [financial_statements.py L786–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L786-L838) `apply_additional_conditions`; [financial_statements.py L841–854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L841-L854) `get_cost_centers_with_children`

**Tests cited** `TestPeriodClosingVoucher.test_dimension_grouped_opening_balance_matches_gl_scan`

---

<a id="e-acc-struct-414"></a>

### E-ACC-STRUCT-414 · Supplier bill identifiers

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

The uniqueness option requires a supplier invoice number to be unique within its fiscal year for purchase invoices. The option defaults off.

**Conditions**

- The uniqueness option requires a supplier invoice number to be unique within its fiscal year for purchase invoices.

**Settings**

- Accounts Settings defines `check_supplier_invoice_uniqueness`.

**Porting notes**

- This is the declared setting contract. Enforcement belongs to the consuming transaction or report.

**Evidence** [accounts_settings.py L52–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L52-L116) `<module>`; [accounts_settings.json L139–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L139-L145) `<module>`

---

<a id="e-acc-struct-415"></a>

### E-ACC-STRUCT-415 · Exchange rate age

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

When stale rates are enabled use the most recent stored exchange rate on or before the transaction date regardless of age. Otherwise disregard rates older than the day limit and request a fresh provider rate.

**Conditions**

- When stale rates are enabled use the most recent stored exchange rate on or before the transaction date regardless of age.

**Settings**

- Accounts Settings defines `allow_stale` and `stale_days`.

**Edge cases**

- Otherwise disregard rates older than the day limit and request a fresh provider rate.

**Porting notes**

- This is the declared setting contract. Enforcement belongs to the consuming transaction or report.

**Evidence** [accounts_settings.py L52–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L52-L116) `<module>`; [accounts_settings.json L201–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L201-L209) `<module>`; [accounts_settings.json L210–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L210-L216) `<module>`

---

<a id="e-acc-struct-416"></a>

### E-ACC-STRUCT-416 · Preserve order schedules

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

The payment term option defaults off. When enabled it carries order payment terms unchanged into invoices.

**Conditions**

- When enabled it carries order payment terms unchanged into invoices.

**Settings**

- Accounts Settings defines `automatically_fetch_payment_terms`.

**Porting notes**

- This is the declared setting contract. Enforcement belongs to the consuming transaction or report.

**Evidence** [accounts_settings.py L52–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L52-L116) `<module>`; [accounts_settings.json L217–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L217-L223) `<module>`

---

<a id="e-acc-struct-417"></a>

### E-ACC-STRUCT-417 · Overbilling exceptions

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

Interpret the nonnegative allowance as a percentage of the ordered amount despite its currency field type. When positive the exception role is visible and permits exceeding that allowance.

**Conditions**

- When positive the exception role is visible and permits exceeding that allowance.

**Settings**

- Accounts Settings defines `over_billing_allowance` and `role_allowed_to_over_bill`.

**Porting notes**

- This is the declared setting contract. Enforcement belongs to the consuming transaction or report.

**Evidence** [accounts_settings.py L52–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L52-L116) `<module>`; [accounts_settings.json L224–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L224-L230) `<module>`; [accounts_settings.json L275–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L275-L282) `<module>`

---

<a id="e-acc-struct-418"></a>

### E-ACC-STRUCT-418 · Deferred posting choices

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

Disabling journal-based deferral calls for direct ledger postings. When journals are used, disabling submission keeps them in draft for manual submission. The default basis is days. The monthly option assigns an equal amount per full month irrespective of length and prorates partial months.

**Conditions**

- When journals are used, disabling submission keeps them in draft for manual submission.

**Steps**

1. Disabling journal-based deferral calls for direct ledger postings.
2. When journals are used, disabling submission keeps them in draft for manual submission.
3. The default basis is days.
4. The monthly option assigns an equal amount per full month irrespective of length and prorates partial months.

**Settings**

- Accounts Settings defines `book_deferred_entries_via_journal_entry` and `submit_journal_entries` and `book_deferred_entries_based_on`.

**Porting notes**

- This is the declared setting contract. Enforcement belongs to the consuming transaction or report.

**Evidence** [accounts_settings.py L52–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L52-L116) `<module>`; [accounts_settings.json L246–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L246-L252) `<module>`; [accounts_settings.json L253–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L253-L260) `<module>`; [accounts_settings.json L261–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L261-L268) `<module>`

---

<a id="e-acc-struct-419"></a>

### E-ACC-STRUCT-419 · Overdue customer limits

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

The overdue option is intended to prevent a new sales invoice when the customer has a limit and overdue outstanding exceeds it. The selected bypass role permits submission above the limit.

**Conditions**

- The overdue option is intended to prevent a new sales invoice when the customer has a limit and overdue outstanding exceeds it.

**Settings**

- Accounts Settings defines `enable_overdue_billing_threshold` and `role_allowed_to_bypass_overdue_billing`.

**Porting notes**

- This is the declared setting contract. Enforcement belongs to the consuming transaction or report.

**Evidence** [accounts_settings.py L52–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L52-L116) `<module>`; [accounts_settings.json L283–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L283-L289) `<module>`; [accounts_settings.json L290–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L290-L297) `<module>`

---

<a id="e-acc-struct-420"></a>

### E-ACC-STRUCT-420 · Single party ledger in multiple currencies

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

The option permits different invoice currencies against a single party ledger denominated in company currency. It defaults off.

**Settings**

- Accounts Settings defines `allow_multi_currency_invoices_against_single_party_account`.

**Porting notes**

- This is the declared setting contract. Enforcement belongs to the consuming transaction or report.

**Evidence** [accounts_settings.py L52–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L52-L116) `<module>`; [accounts_settings.json L373–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L373-L379) `<module>`

---

<a id="e-acc-struct-421"></a>

### E-ACC-STRUCT-421 · Discount losses and posting consolidation

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

The tax discount option separates an early payment discount loss into income and tax portions. The account consolidation option groups same-head rows for Journal Entry and Payment Entry only. Both default off.

**Conditions**

- The account consolidation option groups same-head rows for Journal Entry and Payment Entry only.

**Steps**

1. The tax discount option separates an early payment discount loss into income and tax portions.
2. The account consolidation option groups same-head rows for Journal Entry and Payment Entry only.
3. Both default off.

**Settings**

- Accounts Settings defines `book_tax_discount_loss` and `merge_similar_account_heads`.

**Porting notes**

- This is the declared setting contract. Enforcement belongs to the consuming transaction or report.

**Evidence** [accounts_settings.py L52–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L52-L116) `<module>`; [accounts_settings.json L391–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L391-L397) `<module>`; [accounts_settings.json L403–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L403-L409) `<module>`

---

<a id="e-acc-struct-422"></a>

### E-ACC-STRUCT-422 · Bank party suggestions

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

Automatic matching assigns a party to bank transactions. The optional approximate matching choice becomes visible when party matching is enabled and uses descriptions or party names.

**Conditions**

- The optional approximate matching choice becomes visible when party matching is enabled and uses descriptions or party names.

**Settings**

- Accounts Settings defines `enable_party_matching` and `enable_fuzzy_matching`.

**Porting notes**

- This is the declared setting contract. Enforcement belongs to the consuming transaction or report.

**Evidence** [accounts_settings.py L52–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L52-L116) `<module>`; [accounts_settings.json L427–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L427-L433) `<module>`; [accounts_settings.json L434–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L434-L441) `<module>`

---

<a id="e-acc-struct-423"></a>

### E-ACC-STRUCT-423 · Tax granularity and report text

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

The tax rounding switch requests rounding for each item. The two report length settings specify character limits for remarks in the general ledger and in receivable and payable output respectively.

**Settings**

- Accounts Settings defines `round_row_wise_tax` and `general_ledger_remarks_length` and `receivable_payable_remarks_length`.

**Porting notes**

- This is the declared setting contract. Enforcement belongs to the consuming transaction or report.

**Evidence** [accounts_settings.py L52–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L52-L116) `<module>`; [accounts_settings.json L449–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L449-L455) `<module>`; [accounts_settings.json L461–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L461-L467) `<module>`; [accounts_settings.json L468–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L468-L474) `<module>`

---

<a id="e-acc-struct-424"></a>

### E-ACC-STRUCT-424 · Daily depreciation scope

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

The total days option uses the entire depreciation period including leap years for daily prorating. The configured role receives depreciation failure notifications.

**Settings**

- Accounts Settings defines `calculate_depr_using_total_days` and `role_to_notify_on_depreciation_failure`.

**Porting notes**

- This is the declared setting contract. Enforcement belongs to the consuming transaction or report.

**Evidence** [accounts_settings.py L52–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L52-L116) `<module>`; [accounts_settings.json L495–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L495-L501) `<module>`; [accounts_settings.json L647–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L647-L653) `<module>`

---

<a id="e-acc-struct-425"></a>

### E-ACC-STRUCT-425 · Draft payment requests

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

By default the draft option is on for payment requests originating from sales or purchase invoices. It requests explicit draft creation.

**Settings**

- Accounts Settings defines `create_pr_in_draft_status`.

**Porting notes**

- This is the declared setting contract. Enforcement belongs to the consuming transaction or report.

**Evidence** [accounts_settings.py L52–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L52-L116) `<module>`; [accounts_settings.json L502–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L502-L508) `<module>`

---

<a id="e-acc-struct-426"></a>

### E-ACC-STRUCT-426 · Exchange difference timing

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

For normal payments the posting basis can be invoice, payment or reconciliation date. The default choice is Payment.

**Settings**

- Accounts Settings defines `exchange_gain_loss_posting_date`.

**Porting notes**

- This is the declared setting contract. Enforcement belongs to the consuming transaction or report.

**Evidence** [accounts_settings.py L52–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L52-L116) `<module>`; [accounts_settings.json L538–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L538-L545) `<module>`

---

<a id="e-acc-struct-427"></a>

### E-ACC-STRUCT-427 · Indirect exchange via a peg

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

The pegged currency option enables conversion through the currency used for the peg. It defaults off.

**Settings**

- Accounts Settings defines `allow_pegged_currencies_exchange_rates`.

**Porting notes**

- This is the declared setting contract. Enforcement belongs to the consuming transaction or report.

**Evidence** [accounts_settings.py L52–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L52-L116) `<module>`; [accounts_settings.json L601–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L601-L608) `<module>`

---

<a id="e-acc-struct-428"></a>

### E-ACC-STRUCT-428 · Apply a selected tax template

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

When this option is enabled, a selected taxes and charges template supplies taxes if none have been set. It defaults off.

**Conditions**

- When this option is enabled, a selected taxes and charges template supplies taxes if none have been set.

**Settings**

- Accounts Settings defines `add_taxes_from_taxes_and_charges_template`.

**Porting notes**

- This is the declared setting contract. Enforcement belongs to the consuming transaction or report.

**Evidence** [accounts_settings.py L52–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L52-L116) `<module>`; [accounts_settings.json L609–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L609-L615) `<module>`

---

<a id="e-acc-struct-429"></a>

### E-ACC-STRUCT-429 · Bank transfer and rule timing

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

The transfer matching field defaults to 3 days and disallows negatives. The separate automatic rule option defaults on and requests hourly matching of unreconciled transactions.

**Settings**

- Accounts Settings defines `transfer_match_days` and `automatically_run_rules_on_unreconciled_transactions`.

**Porting notes**

- This is the declared setting contract. Enforcement belongs to the consuming transaction or report.

**Evidence** [accounts_settings.py L52–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L52-L116) `<module>`; [accounts_settings.json L737–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L737-L744) `<module>`; [accounts_settings.json L745–751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L745-L751) `<module>`

---

<a id="e-acc-struct-430"></a>

### E-ACC-STRUCT-430 · Record stock expense pairs

`data-model` · trigger `metadata` · applies to Accounts Settings · confidence high

The `book_stock_expense_gl_entries` option requests paired purchase expense and expense added to stock accounts against stock value. For Stock Entry, Purchase Invoice, Landed Cost Voucher, Stock Reconciliation and Purchase Receipt the accounts must then be configured at company or item default level.

**Conditions**

- For Stock Entry, Purchase Invoice, Landed Cost Voucher, Stock Reconciliation and Purchase Receipt the accounts must then be configured at company or item default level.

**Settings**

- Accounts Settings defines `book_stock_expense_gl_entries`.

**Porting notes**

- This is the declared setting contract. Enforcement belongs to the consuming transaction or report.

**Evidence** [accounts_settings.py L52–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L52-L116) `<module>`; [accounts_settings.json L782–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L782-L788) `<module>`

---

<a id="e-acc-struct-431"></a>

### E-ACC-STRUCT-431 · Keep distinct dimension combinations on merge

`calculation` · trigger `called-by:process_gl_map` · applies to Accounting Dimension · confidence high

When merging is enabled, pass through rows flagged to skip merging and otherwise compare account, centre, party, party type, voucher detail, against key and type, project, book, voucher key, advance type and key, then every enabled dimension field. Use an empty string for absent fields. Add matching debit and credit amounts to the first match in all three currencies independently as floats. At the supplied precision or company debit field precision drop rows whose company debit and credit both round to zero unless the voucher is an Exchange Gain Or Loss Journal Entry. Disabling merging skips this filtering.

**Conditions**

- When merging is enabled, pass through rows flagged to skip merging and otherwise compare account, centre, party, party type, voucher detail, against key and type, project, book, voucher key, advance type and key, then every enabled dimension field.
- At the supplied precision or company debit field precision drop rows whose company debit and credit both round to zero unless the voucher is an Exchange Gain Or Loss Journal Entry.
- Disabling merging skips this filtering.

**Steps**

1. When merging is enabled, pass through rows flagged to skip merging and otherwise compare account, centre, party, party type, voucher detail, against key and type, project, book, voucher key, advance type and key, then every enabled dimension field.
2. Use an empty string for absent fields.
3. Add matching debit and credit amounts to the first match in all three currencies independently as floats.
4. At the supplied precision or company debit field precision drop rows whose company debit and credit both round to zero unless the voucher is an Exchange Gain Or Loss Journal Entry.
5. Disabling merging skips this filtering.

**Porting notes**

- The match search scans the merged list for each incoming entry.

**Formula**

Each side for each currency is the sum of its matching row amounts before the company zero test.

**Evidence** [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L311–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L311-L364) `merge_similar_entries`; [general_ledger.py L367–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L367-L384) `get_merge_properties`; [general_ledger.py L387–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L387-L392) `get_merge_key`; [general_ledger.py L395–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L395-L398) `check_if_in_list`

---

<a id="e-acc-struct-432"></a>

### E-ACC-STRUCT-432 · Normalize negative amounts after distribution

`calculation` · trigger `called-by:process_gl_map` · applies to Cost Center Allocation · confidence high

After any distribution and optional merging process debit and credit independently for company, account and transaction currency. If both are identical and negative, make both positive. Then transfer a negative debit to credit, zeroing debit, and next transfer any remaining negative credit to debit, zeroing credit. When `post_net_value` is set and both sides are nonzero, subtract the smaller from the larger and clear the smaller, leaving both zero on a tie.

**Conditions**

- After any distribution and optional merging process debit and credit independently for company, account and transaction currency.
- If both are identical and negative, make both positive.
- When `post_net_value` is set and both sides are nonzero, subtract the smaller from the larger and clear the smaller, leaving both zero on a tie.

**Steps**

1. After any distribution and optional merging process debit and credit independently for company, account and transaction currency.
2. If both are identical and negative, make both positive.
3. Then transfer a negative debit to credit, zeroing debit, and next transfer any remaining negative credit to debit, zeroing credit.
4. When `post_net_value` is set and both sides are nonzero, subtract the smaller from the larger and clear the smaller, leaving both zero on a tie.

**Formula**

For a negative side the opposite side becomes its previous value minus that negative side. Net presentation retains only the magnitude of debit less credit on the larger side.

**Evidence** [cost_center_allocation.py L49–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center_allocation/cost_center_allocation.py#L49-L53) `<module>`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L401–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L441) `toggle_debit_credit_if_negative`

**Tests cited** `TestCostCenterAllocation.test_transaction_currency_allocation_preserves_precision_and_totals`

---

<a id="e-acc-struct-433"></a>

### E-ACC-STRUCT-433 · Link cost centre activity

`integration` · trigger `client` · applies to Cost Center · confidence high

For a saved centre the form offers its tree and a Budget list filtered by the centre. The dashboard associates Budget Variance Report and General Ledger with the `cost_center` field.

**Evidence** [cost_center_dashboard.py L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center_dashboard.py#L4-L8) `get_data`; [cost_center.js L40–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.js#L40-L47) `<module>`

---

<a id="e-acc-struct-434"></a>

### E-ACC-STRUCT-434 · Link records for a fiscal year

`integration` · trigger `client` · applies to Fiscal Year · confidence high

Dashboard navigation uses `from_fiscal_year` for Budget. It uses `fiscal_year` for Period Closing Voucher, Sales Person, Sales Partner, Territory and Monthly Distribution.

**Evidence** [fiscal_year_dashboard.py L4–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year_dashboard.py#L4-L16) `get_data`

---
