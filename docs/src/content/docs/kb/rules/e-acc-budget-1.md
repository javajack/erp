---
title: "E-ACC-BUDGET: rules 001 to 124"
description: "Rule catalogue for Budgets, subscriptions, dunning, statements and report templates, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Budgets, subscriptions, dunning, statements and report templates](/kb/accounting/e-acc-budget/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-budget-001"></a>

### E-ACC-BUDGET-001 · Bisect Accounting Statements identity and grants

`permission` · trigger `metadata` · applies to Bisect Accounting Statements · confidence high

Bisect Accounting Statements is a singleton without submission. The definition permits renaming. The default sort uses creation time in descending order. Administrator receives create, delete, email, print, read, share, write rights.

**Evidence** [bisect_accounting_statements.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L1-L18) `<module>`; [bisect_accounting_statements.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.json#L3-L3) `<module>`; [bisect_accounting_statements.json L172–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.json#L172-L193) `<module>`

---

<a id="e-acc-budget-002"></a>

### E-ACC-BUDGET-002 · Bisect Accounting Statements fields from from_date

`data-model` · trigger `metadata` · applies to Bisect Accounting Statements · confidence high

Bisect Accounting Statements uses optional Datetime field `from_date`. Bisect Accounting Statements uses optional Datetime field `to_date`. Bisect Accounting Statements uses optional Select field `algorithm` with choices `BFS`, `DFS`. It defaults to `BFS`. Bisect Accounting Statements uses optional Link field `current_node` with option `Bisect Nodes`. Bisect Accounting Statements uses optional Datetime field `current_from_date`. It is read-only. Bisect Accounting Statements uses optional Datetime field `current_to_date`. It is read-only.

**Evidence** [bisect_accounting_statements.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L1-L18) `<module>`; [bisect_accounting_statements.json L43–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.json#L43-L83) `<module>`

---

<a id="e-acc-budget-003"></a>

### E-ACC-BUDGET-003 · Bisect Accounting Statements fields from p_l_summary

`data-model` · trigger `metadata` · applies to Bisect Accounting Statements · confidence high

Bisect Accounting Statements uses optional Float field `p_l_summary`. It is read-only. Bisect Accounting Statements uses optional Float field `b_s_summary`. It is read-only. Bisect Accounting Statements uses optional Float field `difference`. It is read-only. Bisect Accounting Statements uses optional Link field `company` with option `Company`. Bisect Accounting Statements uses optional HTML field `bisect_heatmap`.

**Evidence** [bisect_accounting_statements.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L1-L18) `<module>`; [bisect_accounting_statements.json L92–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.json#L92-L138) `<module>`

---

<a id="e-acc-budget-004"></a>

### E-ACC-BUDGET-004 · Bisect Nodes identity and grants

`permission` · trigger `metadata` · applies to Bisect Nodes · confidence high

Bisect Nodes is a standalone document without submission. The naming specification is `autoincrement`. The default sort uses creation time in descending order. Administrator receives create, delete, email, export, print, read, report, share, write rights.

**Evidence** [bisect_nodes.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_nodes/bisect_nodes.py#L1-L18) `<module>`; [bisect_nodes.json L3–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_nodes/bisect_nodes.json#L3-L96) `<module>`

---

<a id="e-acc-budget-005"></a>

### E-ACC-BUDGET-005 · Bisect Nodes fields from root

`data-model` · trigger `metadata` · applies to Bisect Nodes · confidence high

Bisect Nodes uses optional Link field `root` with option `Bisect Nodes`. Bisect Nodes uses optional Link field `left_child` with option `Bisect Nodes`. Bisect Nodes uses optional Link field `right_child` with option `Bisect Nodes`. Bisect Nodes uses optional Datetime field `period_from_date`. Bisect Nodes uses optional Datetime field `period_to_date`. Bisect Nodes uses optional Float field `difference`.

**Evidence** [bisect_nodes.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_nodes/bisect_nodes.py#L1-L18) `<module>`; [bisect_nodes.json L21–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_nodes/bisect_nodes.json#L21-L53) `<module>`

---

<a id="e-acc-budget-006"></a>

### E-ACC-BUDGET-006 · Bisect Nodes fields from balance_sheet_summary

`data-model` · trigger `metadata` · applies to Bisect Nodes · confidence high

Bisect Nodes uses optional Float field `balance_sheet_summary`. Bisect Nodes uses optional Float field `profit_loss_summary`. Bisect Nodes uses optional Check field `generated`. It defaults to `0`.

**Evidence** [bisect_nodes.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_nodes/bisect_nodes.py#L1-L18) `<module>`; [bisect_nodes.json L54–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_nodes/bisect_nodes.json#L54-L69) `<module>`

---

<a id="e-acc-budget-007"></a>

### E-ACC-BUDGET-007 · Budget identity and grants

`permission` · trigger `metadata` · applies to Budget · confidence high

Budget is a standalone document with submission enabled. The naming specification is `naming_series:`. Change tracking is enabled. The default sort uses creation time in descending order. Accounts Manager receives amend, cancel, create, delete, email, export, import, print, read, report, share, submit, write rights.

**Evidence** [budget.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L1-L18) `<module>`; [budget.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.json#L4-L4) `<module>`; [budget.json L347–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.json#L347-L377) `<module>`

---

<a id="e-acc-budget-008"></a>

### E-ACC-BUDGET-008 · Budget fields from budget_against

`data-model` · trigger `metadata` · applies to Budget · confidence high

Budget uses required Select field `budget_against` with choices blank, `Cost Center`, `Project`. It defaults to `Cost Center`. It is read-only when revision_of. Budget uses required Link field `company` with option `Company`. It is read-only when revision_of. Budget uses optional Link field `cost_center` with option `Cost Center`. It is visible when budget_against = 'Cost Center'. It is read-only when revision_of. Budget uses optional Link field `project` with option `Project`. It is visible when budget_against = 'Project'. It is read-only when revision_of. Budget uses optional Link field `amended_from` with option `Budget`. It is read-only. It is excluded from copies. Budget uses optional Check field `applicable_on_material_request`. It defaults to `0`.

**Conditions**

- Budget uses required Select field `budget_against` with choices blank, `Cost Center`, `Project`. It defaults to `Cost Center`. It is read-only when revision_of.
- Budget uses required Link field `company` with option `Company`. It is read-only when revision_of.
- Budget uses optional Link field `cost_center` with option `Cost Center`. It is visible when budget_against = 'Cost Center'. It is read-only when revision_of.
- Budget uses optional Link field `project` with option `Project`. It is visible when budget_against = 'Project'. It is read-only when revision_of.

**Evidence** [budget.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L1-L18) `<module>`; [budget.json L55–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.json#L55-L118) `<module>`

---

<a id="e-acc-budget-009"></a>

### E-ACC-BUDGET-009 · Budget fields from action_if_annual_budget_exceeded_on_mr

`data-model` · trigger `metadata` · applies to Budget · confidence high

Budget uses optional Select field `action_if_annual_budget_exceeded_on_mr` with choices blank, `Stop`, `Warn`, `Ignore`. It is editable after submission. It defaults to `Stop`. It is visible when applicable_on_material_request = 1. Budget uses optional Select field `action_if_accumulated_monthly_budget_exceeded_on_mr` with choices blank, `Stop`, `Warn`, `Ignore`. It is editable after submission. It defaults to `Warn`. It is visible when applicable_on_material_request = 1. Budget uses optional Check field `applicable_on_purchase_order`. It defaults to `0`. Budget uses optional Select field `action_if_annual_budget_exceeded_on_po` with choices blank, `Stop`, `Warn`, `Ignore`. It is editable after submission. It defaults to `Stop`. It is visible when applicable_on_purchase_order = 1. Budget uses optional Select field `action_if_accumulated_monthly_budget_exceeded_on_po` with choices blank, `Stop`, `Warn`, `Ignore`. It is editable after submission. It defaults to `Warn`. It is visible when applicable_on_purchase_order = 1. Budget uses optional Check field `applicable_on_booking_actual_expenses`. It defaults to `0`.

**Conditions**

- Budget uses optional Select field `action_if_annual_budget_exceeded_on_mr` with choices blank, `Stop`, `Warn`, `Ignore`. It is editable after submission. It defaults to `Stop`. It is visible when applicable_on_material_request = 1.
- Budget uses optional Select field `action_if_accumulated_monthly_budget_exceeded_on_mr` with choices blank, `Stop`, `Warn`, `Ignore`. It is editable after submission. It defaults to `Warn`. It is visible when applicable_on_material_request = 1.
- Budget uses optional Select field `action_if_annual_budget_exceeded_on_po` with choices blank, `Stop`, `Warn`, `Ignore`. It is editable after submission. It defaults to `Stop`. It is visible when applicable_on_purchase_order = 1.
- Budget uses optional Select field `action_if_accumulated_monthly_budget_exceeded_on_po` with choices blank, `Stop`, `Warn`, `Ignore`. It is editable after submission. It defaults to `Warn`. It is visible when applicable_on_purchase_order = 1.

**Evidence** [budget.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L1-L18) `<module>`; [budget.json L119–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.json#L119-L174) `<module>`

---

<a id="e-acc-budget-010"></a>

### E-ACC-BUDGET-010 · Budget fields from action_if_annual_budget_exceeded

`data-model` · trigger `metadata` · applies to Budget · confidence high

Budget uses optional Select field `action_if_annual_budget_exceeded` with choices blank, `Stop`, `Warn`, `Ignore`. It is editable after submission. It defaults to `Stop`. It is visible when applicable_on_booking_actual_expenses = 1. Budget uses optional Select field `action_if_accumulated_monthly_budget_exceeded` with choices blank, `Stop`, `Warn`, `Ignore`. It is editable after submission. It defaults to `Warn`. It is visible when applicable_on_booking_actual_expenses = 1. Budget uses required Select field `naming_series` with choices `BUDGET-.########`. It is excluded from copies. It is settable only once. It defaults to `BUDGET-.########`. Budget uses optional Check field `applicable_on_cumulative_expense`. It defaults to `0`. Budget uses optional Select field `action_if_annual_exceeded_on_cumulative_expense` with choices blank, `Stop`, `Warn`, `Ignore`. It is visible when applicable_on_cumulative_expense = 1. Budget uses optional Select field `action_if_accumulated_monthly_exceeded_on_cumulative_expense` with choices blank, `Stop`, `Warn`, `Ignore`. It is visible when applicable_on_cumulative_expense = 1.

**Conditions**

- Budget uses optional Select field `action_if_annual_budget_exceeded` with choices blank, `Stop`, `Warn`, `Ignore`. It is editable after submission. It defaults to `Stop`. It is visible when applicable_on_booking_actual_expenses = 1.
- Budget uses optional Select field `action_if_accumulated_monthly_budget_exceeded` with choices blank, `Stop`, `Warn`, `Ignore`. It is editable after submission. It defaults to `Warn`. It is visible when applicable_on_booking_actual_expenses = 1.
- Budget uses optional Select field `action_if_annual_exceeded_on_cumulative_expense` with choices blank, `Stop`, `Warn`, `Ignore`. It is visible when applicable_on_cumulative_expense = 1.
- Budget uses optional Select field `action_if_accumulated_monthly_exceeded_on_cumulative_expense` with choices blank, `Stop`, `Warn`, `Ignore`. It is visible when applicable_on_cumulative_expense = 1.

**Evidence** [budget.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L1-L18) `<module>`; [budget.json L175–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.json#L175-L229) `<module>`

---

<a id="e-acc-budget-011"></a>

### E-ACC-BUDGET-011 · Budget fields from budget_distribution

`data-model` · trigger `metadata` · applies to Budget · confidence high

Budget uses optional Table field `budget_distribution` with option `Budget Distribution`. Budget uses required Link field `account` with option `Account`. It is read-only when revision_of. Budget uses required Currency field `budget_amount`. Budget uses optional Data field `revision_of`. It is read-only. It is excluded from copies. Budget uses optional Int field `commitment_version`. It is read-only. It is hidden. It is excluded from copies. It defaults to `0`. Budget uses optional Check field `distribute_equally`. It defaults to `1`.

**Conditions**

- Budget uses required Link field `account` with option `Account`. It is read-only when revision_of.

**Evidence** [budget.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L1-L18) `<module>`; [budget.json L235–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.json#L235-L281) `<module>`

---

<a id="e-acc-budget-012"></a>

### E-ACC-BUDGET-012 · Budget fields from from_fiscal_year

`data-model` · trigger `metadata` · applies to Budget · confidence high

Budget uses required Link field `from_fiscal_year` with option `Fiscal Year`. It is read-only when revision_of. Budget uses required Link field `to_fiscal_year` with option `Fiscal Year`. It is read-only when revision_of. Budget uses optional Date field `budget_start_date`. It is hidden. Budget uses optional Date field `budget_end_date`. It is hidden. Budget uses required Select field `distribution_frequency` with choices `Monthly`, `Quarterly`, `Half-Yearly`, `Yearly`. It defaults to `Monthly`. It is read-only when revision_of. Budget uses optional Currency field `budget_distribution_total`. It is read-only. It is excluded from copies.

**Conditions**

- Budget uses required Link field `from_fiscal_year` with option `Fiscal Year`. It is read-only when revision_of.
- Budget uses required Link field `to_fiscal_year` with option `Fiscal Year`. It is read-only when revision_of.
- Budget uses required Select field `distribution_frequency` with choices `Monthly`, `Quarterly`, `Half-Yearly`, `Yearly`. It defaults to `Monthly`. It is read-only when revision_of.

**Evidence** [budget.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L1-L18) `<module>`; [budget.json L287–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.json#L287-L342) `<module>`

---

<a id="e-acc-budget-013"></a>

### E-ACC-BUDGET-013 · Budget Account identity and grants

`permission` · trigger `metadata` · applies to Budget Account · confidence high

Budget Account is a child table without submission. The default sort uses creation time in descending order. The child declares no independent role grants.

**Evidence** [budget_account.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget_account/budget_account.py#L1-L18) `<module>`; [budget_account.json L30–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget_account/budget_account.json#L30-L40) `<module>`

---

<a id="e-acc-budget-014"></a>

### E-ACC-BUDGET-014 · Budget Account fields from account

`data-model` · trigger `metadata` · applies to Budget Account · confidence high

Budget Account uses required Link field `account` with option `Account`. Budget Account uses required Currency field `budget_amount` with option `Company:company:default_currency`.

**Evidence** [budget_account.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget_account/budget_account.py#L1-L18) `<module>`; [budget_account.json L12–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget_account/budget_account.json#L12-L28) `<module>`

---

<a id="e-acc-budget-015"></a>

### E-ACC-BUDGET-015 · Budget Distribution identity and grants

`permission` · trigger `metadata` · applies to Budget Distribution · confidence high

Budget Distribution is a child table without submission. The definition permits renaming. The default sort uses creation time in descending order. The child declares no independent role grants.

**Evidence** [budget_distribution.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget_distribution/budget_distribution.py#L1-L18) `<module>`; [budget_distribution.json L3–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget_distribution/budget_distribution.json#L3-L60) `<module>`

---

<a id="e-acc-budget-016"></a>

### E-ACC-BUDGET-016 · Budget Distribution fields from start_date

`data-model` · trigger `metadata` · applies to Budget Distribution · confidence high

Budget Distribution uses required Date field `start_date`. It is read-only. Budget Distribution uses required Date field `end_date`. It is read-only. Budget Distribution uses required Currency field `amount`. Budget Distribution uses required Percent field `percent`.

**Evidence** [budget_distribution.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget_distribution/budget_distribution.py#L1-L18) `<module>`; [budget_distribution.json L15–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget_distribution/budget_distribution.json#L15-L45) `<module>`

---

<a id="e-acc-budget-017"></a>

### E-ACC-BUDGET-017 · Dunning identity and grants

`permission` · trigger `metadata` · applies to Dunning · confidence high

Dunning is a standalone document with submission enabled. The naming specification is `naming_series:`. Change tracking is enabled. The default sort uses creation time in ascending order. The title uses `customer_name`. System Manager receives amend, cancel, create, delete, email, export, print, read, report, share, submit, write rights. Accounts Manager receives amend, cancel, create, delete, email, export, print, read, report, share, submit, write rights. Accounts User receives amend, cancel, create, delete, email, export, print, read, report, share, submit, write rights.

**Evidence** [dunning.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L1-L18) `<module>`; [dunning.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.json#L4-L4) `<module>`; [dunning.json L411–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.json#L411-L472) `<module>`

---

<a id="e-acc-budget-018"></a>

### E-ACC-BUDGET-018 · Dunning fields from company

`data-model` · trigger `metadata` · applies to Dunning · confidence high

Dunning uses required Link field `company` with option `Company`. Dunning uses optional Select field `naming_series` with choices `DUNN-.MM.-.YY.-`. It defaults to `DUNN-.MM.-.YY.-`. Dunning uses optional Data field `customer_name`. It is read-only. It fetches from `customer.customer_name`. Dunning uses required Date field `posting_date`. It defaults to `Today`. Dunning uses optional Link field `dunning_type` with option `Dunning Type`. Dunning uses optional Currency field `dunning_fee` with option `currency`. It has precision `2`.

**Evidence** [dunning.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L1-L18) `<module>`; [dunning.json L68–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.json#L68-L124) `<module>`

---

<a id="e-acc-budget-019"></a>

### E-ACC-BUDGET-019 · Dunning fields from language

`data-model` · trigger `metadata` · applies to Dunning · confidence high

Dunning uses optional Link field `language` with option `Language`. Dunning uses optional Link field `letter_head` with option `Letter Head`. Dunning uses optional Link field `amended_from` with option `Dunning`. It is read-only. It is excluded from copies. Dunning uses optional Text Editor field `body_text`. Dunning uses optional Text Editor field `closing_text`. Dunning uses optional Time field `posting_time`.

**Evidence** [dunning.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L1-L18) `<module>`; [dunning.json L133–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.json#L133-L174) `<module>`

---

<a id="e-acc-budget-020"></a>

### E-ACC-BUDGET-020 · Dunning fields from rate_of_interest

`data-model` · trigger `metadata` · applies to Dunning · confidence high

Dunning uses optional Float field `rate_of_interest`. It defaults to `0`. It fetches from `dunning_type.rate_of_interest` only if empty. Dunning uses optional Text Editor field `address_display`. It is read-only. Dunning uses optional Small Text field `contact_display`. It is read-only. Dunning uses optional Small Text field `contact_mobile` with option `Phone`. It is read-only. Dunning uses optional Text Editor field `company_address_display`. It is read-only. Dunning uses optional Data field `contact_email` with option `Email`. It is read-only.

**Evidence** [dunning.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L1-L18) `<module>`; [dunning.json L175–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.json#L175-L218) `<module>`

---

<a id="e-acc-budget-021"></a>

### E-ACC-BUDGET-021 · Dunning fields from customer

`data-model` · trigger `metadata` · applies to Dunning · confidence high

Dunning uses required Link field `customer` with option `Customer`. Dunning uses optional Currency field `grand_total` with option `currency`. It is read-only. It defaults to `0`. It has precision `2`. Dunning uses optional Select field `status` with choices `Draft`, `Resolved`, `Unresolved`, `Cancelled`. It is read-only. It is editable after submission. It defaults to `Draft`. Dunning uses optional Link field `superseded_by` with option `Dunning`. It is read-only. It is hidden. It is excluded from copies. Dunning uses optional Link field `income_account` with option `Account`. It fetches from `dunning_type.income_account`. Dunning uses optional Table field `overdue_payments` with option `Overdue Payment`.

**Evidence** [dunning.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L1-L18) `<module>`; [dunning.json L219–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.json#L219-L269) `<module>`

---

<a id="e-acc-budget-022"></a>

### E-ACC-BUDGET-022 · Dunning fields from total_interest

`data-model` · trigger `metadata` · applies to Dunning · confidence high

Dunning uses optional Currency field `total_interest` with option `currency`. It is read-only. It defaults to `0`. It has precision `2`. Dunning uses optional Currency field `total_outstanding` with option `currency`. It is read-only. Dunning uses optional Link field `customer_address` with option `Address`. Dunning uses optional Link field `contact_person` with option `Contact`. Dunning uses optional Currency field `dunning_amount` with option `currency`. It is read-only. It defaults to `0`. Dunning uses optional Link field `cost_center` with option `Cost Center`. It fetches from `dunning_type.cost_center`.

**Evidence** [dunning.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L1-L18) `<module>`; [dunning.json L274–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.json#L274-L325) `<module>`

---

<a id="e-acc-budget-023"></a>

### E-ACC-BUDGET-023 · Dunning fields from spacer

`data-model` · trigger `metadata` · applies to Dunning · confidence high

Dunning uses optional Data field `spacer`. It is read-only. It is hidden. Dunning uses optional Link field `company_address` with option `Address`. Dunning uses optional Link field `currency` with option `Currency`. Dunning uses optional Float field `conversion_rate`. Dunning uses optional Currency field `base_dunning_amount` with option `Company:company:default_currency`. It is read-only. It defaults to `0`.

**Evidence** [dunning.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L1-L18) `<module>`; [dunning.json L340–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.json#L340-L387) `<module>`

---

<a id="e-acc-budget-024"></a>

### E-ACC-BUDGET-024 · Dunning Letter Text identity and grants

`permission` · trigger `metadata` · applies to Dunning Letter Text · confidence high

Dunning Letter Text is a child table without submission. Change tracking is enabled. The default sort uses creation time in descending order. The child declares no independent role grants.

**Evidence** [dunning_letter_text.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_letter_text/dunning_letter_text.py#L1-L18) `<module>`; [dunning_letter_text.json L59–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_letter_text/dunning_letter_text.json#L59-L70) `<module>`

---

<a id="e-acc-budget-025"></a>

### E-ACC-BUDGET-025 · Dunning Letter Text fields from language

`data-model` · trigger `metadata` · applies to Dunning Letter Text · confidence high

Dunning Letter Text uses optional Link field `language` with option `Language`. Dunning Letter Text uses optional Check field `is_default_language`. It defaults to `0`. Dunning Letter Text uses optional Text Editor field `body_text`. Dunning Letter Text uses optional Text Editor field `closing_text`. Dunning Letter Text uses optional HTML field `body_and_closing_text_help`.

**Evidence** [dunning_letter_text.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_letter_text/dunning_letter_text.py#L1-L18) `<module>`; [dunning_letter_text.json L17–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_letter_text/dunning_letter_text.json#L17-L57) `<module>`

---

<a id="e-acc-budget-026"></a>

### E-ACC-BUDGET-026 · Dunning Type identity and grants

`permission` · trigger `metadata` · applies to Dunning Type · confidence high

Dunning Type is a standalone document without submission. A controller supplies the name. The definition permits renaming. Change tracking is enabled. The default sort uses creation time in descending order. System Manager receives create, delete, email, export, print, read, report, share, write rights. Accounts Manager receives create, delete, email, export, print, read, report, share, write rights. Administrator receives create, delete, email, export, print, read, report, share, write rights. Accounts User receives print, read, report rights.

**Evidence** [dunning_type.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.py#L1-L18) `<module>`; [dunning_type.json L3–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.json#L3-L116) `<module>`; [dunning_type.json L118–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.json#L118-L166) `<module>`

---

<a id="e-acc-budget-027"></a>

### E-ACC-BUDGET-027 · Dunning Type fields from dunning_type

`data-model` · trigger `metadata` · applies to Dunning Type · confidence high

Dunning Type uses required Data field `dunning_type`. It is unique. Dunning Type uses optional Currency field `dunning_fee`. Dunning Type uses optional Table field `dunning_letter_text` with option `Dunning Letter Text`. Dunning Type uses optional Float field `rate_of_interest`. Dunning Type uses optional Check field `is_default`. It defaults to `0`. Dunning Type uses optional Link field `income_account` with option `Account`.

**Evidence** [dunning_type.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.py#L1-L18) `<module>`; [dunning_type.json L26–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.json#L26-L81) `<module>`

---

<a id="e-acc-budget-028"></a>

### E-ACC-BUDGET-028 · Dunning Type fields from cost_center

`data-model` · trigger `metadata` · applies to Dunning Type · confidence high

Dunning Type uses optional Link field `cost_center` with option `Cost Center`. Dunning Type uses required Link field `company` with option `Company`.

**Evidence** [dunning_type.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.py#L1-L18) `<module>`; [dunning_type.json L82–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning_type/dunning_type.json#L82-L98) `<module>`

---

<a id="e-acc-budget-029"></a>

### E-ACC-BUDGET-029 · Financial Report Row identity and grants

`permission` · trigger `metadata` · applies to Financial Report Row · confidence high

Financial Report Row is a child table without submission. The definition permits renaming. The default sort uses creation time in descending order. The child declares no independent role grants.

**Evidence** [financial_report_row.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_row/financial_report_row.py#L1-L18) `<module>`; [financial_report_row.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_row/financial_report_row.json#L3-L3) `<module>`; [financial_report_row.json L175–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_row/financial_report_row.json#L175-L185) `<module>`

---

<a id="e-acc-budget-030"></a>

### E-ACC-BUDGET-030 · Financial Report Row fields from reference_code

`data-model` · trigger `metadata` · applies to Financial Report Row · confidence high

Financial Report Row uses optional Data field `reference_code`. Financial Report Row uses optional Data field `display_name`. Financial Report Row uses optional Int field `indentation_level`. Financial Report Row uses optional Select field `data_source` with choices blank, `Account Data`, `Calculated Amount`, `Custom API`, `Blank Line`, `Column Break`, `Section Break`. Financial Report Row uses optional Select field `balance_type` with choices blank, `Opening Balance`, `Closing Balance`, `Period Movement (Debits - Credits)`. It is visible when data_source = 'Account Data'. It is required when data_source = 'Account Data'. Financial Report Row uses optional Check field `bold_text`. It defaults to `0`.

**Conditions**

- Financial Report Row uses optional Select field `balance_type` with choices blank, `Opening Balance`, `Closing Balance`, `Period Movement (Debits - Credits)`. It is visible when data_source = 'Account Data'. It is required when data_source = 'Account Data'.

**Evidence** [financial_report_row.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_row/financial_report_row.py#L1-L18) `<module>`; [financial_report_row.json L32–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_row/financial_report_row.json#L32-L83) `<module>`

---

<a id="e-acc-budget-031"></a>

### E-ACC-BUDGET-031 · Financial Report Row fields from italic_text

`data-model` · trigger `metadata` · applies to Financial Report Row · confidence high

Financial Report Row uses optional Check field `italic_text`. It defaults to `0`. Financial Report Row uses optional Check field `hidden_calculation`. It defaults to `0`. Financial Report Row uses optional Check field `hide_when_empty`. It defaults to `0`. Financial Report Row uses optional Check field `reverse_sign`. It defaults to `0`. Financial Report Row uses optional Code field `calculation_formula`. It is visible when the source is Calculated Amount or Custom API, or it is Account Data with advanced filtering enabled. It is required when the source is neither Blank Line, Column Break nor Section Break. Financial Report Row uses optional HTML field `formula_description`.

**Conditions**

- Financial Report Row uses optional Code field `calculation_formula`. It is visible when the source is Calculated Amount or Custom API, or it is Account Data with advanced filtering enabled. It is required when the source is neither Blank Line, Column Break nor Section Break.

**Evidence** [financial_report_row.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_row/financial_report_row.py#L1-L18) `<module>`; [financial_report_row.json L84–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_row/financial_report_row.json#L84-L128) `<module>`

---

<a id="e-acc-budget-032"></a>

### E-ACC-BUDGET-032 · Financial Report Row fields from include_in_charts

`data-model` · trigger `metadata` · applies to Financial Report Row · confidence high

Financial Report Row uses optional Check field `include_in_charts`. It defaults to `0`. Financial Report Row uses optional Color field `color`. Financial Report Row uses optional Select field `fieldtype` with choices blank, `Currency`, `Float`, `Int`, `Percent`. Financial Report Row uses optional HTML field `filters_editor`. It is visible when data_source = "Account Data" and !advanced_filtering. Financial Report Row uses optional Column Break field `column_break_asfe`. It is visible when the source is neither Blank Line, Column Break nor Section Break. Financial Report Row uses optional Check field `advanced_filtering`. It defaults to `0`. It is visible when data_source = "Account Data".

**Conditions**

- Financial Report Row uses optional HTML field `filters_editor`. It is visible when data_source = "Account Data" and !advanced_filtering.
- Financial Report Row uses optional Column Break field `column_break_asfe`. It is visible when the source is neither Blank Line, Column Break nor Section Break.
- Financial Report Row uses optional Check field `advanced_filtering`. It defaults to `0`. It is visible when data_source = "Account Data".

**Evidence** [financial_report_row.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_row/financial_report_row.py#L1-L18) `<module>`; [financial_report_row.json L129–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_row/financial_report_row.json#L129-L167) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-033"></a>

### E-ACC-BUDGET-033 · Financial Report Template identity and grants

`permission` · trigger `metadata` · applies to Financial Report Template · confidence high

Financial Report Template is a standalone document without submission. The naming specification is `field:template_name`. The default sort uses creation time in descending order. The title uses `template_name`. Accounts Manager receives create, delete, email, export, print, read, report, share, write rights. Accounts User receives read rights. Auditor receives read rights.

**Evidence** [financial_report_template.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.py#L1-L18) `<module>`; [financial_report_template.json L3–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.json#L3-L104) `<module>`

---

<a id="e-acc-budget-034"></a>

### E-ACC-BUDGET-034 · Financial Report Template fields from template_name

`data-model` · trigger `metadata` · applies to Financial Report Template · confidence high

Financial Report Template uses required Data field `template_name`. It is unique. Financial Report Template uses required Select field `report_type` with choices blank, `Profit and Loss Statement`, `Balance Sheet`, `Cash Flow`, `Custom Financial Statement`. Financial Report Template uses optional Link field `module` with option `Module Def`. It is visible when developer_mode. Financial Report Template uses optional Table field `rows` with option `Financial Report Row`. It is enabled for bulk editing. Financial Report Template uses optional Check field `disabled`. It defaults to `0`.

**Conditions**

- Financial Report Template uses optional Link field `module` with option `Module Def`. It is visible when developer_mode.

**Evidence** [financial_report_template.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.py#L1-L18) `<module>`; [financial_report_template.json L19–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_template.json#L19-L66) `<module>`

---

<a id="e-acc-budget-035"></a>

### E-ACC-BUDGET-035 · Monthly Distribution identity and grants

`permission` · trigger `metadata` · applies to Monthly Distribution · confidence high

Monthly Distribution is a standalone document without submission. The naming specification is `field:distribution_id`. The default sort uses creation time in descending order. Accounts Manager receives create, delete, email, print, read, report, share, write rights. Accounts Manager receives read, report rights at level 2. Sales Master Manager receives select rights.

**Evidence** [monthly_distribution.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.py#L1-L18) `<module>`; [monthly_distribution.json L3–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.json#L3-L79) `<module>`

---

<a id="e-acc-budget-036"></a>

### E-ACC-BUDGET-036 · Monthly Distribution fields from distribution_id

`data-model` · trigger `metadata` · applies to Monthly Distribution · confidence high

Monthly Distribution uses required Data field `distribution_id`. It is unique. Monthly Distribution uses optional Link field `fiscal_year` with option `Fiscal Year`. Monthly Distribution uses optional Table field `percentages` with option `Monthly Distribution Percentage`.

**Evidence** [monthly_distribution.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.py#L1-L18) `<module>`; [monthly_distribution.json L14–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.json#L14-L44) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-037"></a>

### E-ACC-BUDGET-037 · Monthly Distribution Percentage identity and grants

`permission` · trigger `metadata` · applies to Monthly Distribution Percentage · confidence high

Monthly Distribution Percentage is a child table without submission. The naming specification is `hash`. The default sort uses creation time in descending order. The child declares no independent role grants.

**Evidence** [monthly_distribution_percentage.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution_percentage/monthly_distribution_percentage.py#L1-L18) `<module>`; [monthly_distribution_percentage.json L3–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution_percentage/monthly_distribution_percentage.json#L3-L42) `<module>`

---

<a id="e-acc-budget-038"></a>

### E-ACC-BUDGET-038 · Monthly Distribution Percentage fields from month

`data-model` · trigger `metadata` · applies to Monthly Distribution Percentage · confidence high

Monthly Distribution Percentage uses required Data field `month`. It is read-only. Monthly Distribution Percentage uses optional Float field `percentage_allocation`.

**Evidence** [monthly_distribution_percentage.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution_percentage/monthly_distribution_percentage.py#L1-L18) `<module>`; [monthly_distribution_percentage.json L13–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution_percentage/monthly_distribution_percentage.json#L13-L30) `<module>`

---

<a id="e-acc-budget-039"></a>

### E-ACC-BUDGET-039 · Process Statement Of Accounts identity and grants

`permission` · trigger `metadata` · applies to Process Statement Of Accounts · confidence high

Process Statement Of Accounts is a standalone document without submission. The naming specification is `Prompt`. The definition permits renaming. Change tracking is enabled. The default sort uses creation time in descending order. Accounts User receives create, delete, email, export, print, read, report, share, write rights. Accounts Manager receives create, delete, email, export, print, read, report, share, write rights.

**Evidence** [process_statement_of_accounts.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L1-L18) `<module>`; [process_statement_of_accounts.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.json#L3-L4) `<module>`; [process_statement_of_accounts.json L434–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.json#L434-L467) `<module>`

---

<a id="e-acc-budget-040"></a>

### E-ACC-BUDGET-040 · Process Statement Of Accounts fields from frequency

`data-model` · trigger `metadata` · applies to Process Statement Of Accounts · confidence high

Process Statement Of Accounts uses optional Select field `frequency` with choices `Daily`, `Weekly`, `Biweekly`, `Monthly`, `Quarterly`. Process Statement Of Accounts uses required Link field `company` with option `Company`. Process Statement Of Accounts uses optional Date field `from_date`. It is visible when (!enable_auto_email and report = 'General Ledger'). It is required when (!enable_auto_email and report = "General Ledger"). Process Statement Of Accounts uses optional Date field `to_date`. It is visible when (!enable_auto_email and report = 'General Ledger'). It is required when (!enable_auto_email and report = "General Ledger"). Process Statement Of Accounts uses optional Table MultiSelect field `cost_center` with option `PSOA Cost Center`. Process Statement Of Accounts uses optional Table MultiSelect field `project` with option `PSOA Project`. It is visible when (report = 'General Ledger').

**Conditions**

- Process Statement Of Accounts uses optional Date field `from_date`. It is visible when (!enable_auto_email and report = 'General Ledger'). It is required when (!enable_auto_email and report = "General Ledger").
- Process Statement Of Accounts uses optional Date field `to_date`. It is visible when (!enable_auto_email and report = 'General Ledger'). It is required when (!enable_auto_email and report = "General Ledger").
- Process Statement Of Accounts uses optional Table MultiSelect field `project` with option `PSOA Project`. It is visible when (report = 'General Ledger').

**Evidence** [process_statement_of_accounts.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L1-L18) `<module>`; [process_statement_of_accounts.json L72–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.json#L72-L112) `<module>`

---

<a id="e-acc-budget-041"></a>

### E-ACC-BUDGET-041 · Process Statement Of Accounts fields from customer_collection

`data-model` · trigger `metadata` · applies to Process Statement Of Accounts · confidence high

Process Statement Of Accounts uses optional Select field `customer_collection` with choices blank, `Customer Group`, `Territory`, `Sales Partner`, `Sales Person`. Process Statement Of Accounts uses optional Dynamic Link field `collection_name` with option `customer_collection`. It is visible when customer_collection != ''. Process Statement Of Accounts uses optional Link field `account` with option `Account`. Process Statement Of Accounts uses optional Link field `finance_book` with option `Finance Book`. Process Statement Of Accounts uses optional Select field `orientation` with choices `Landscape`, `Portrait`. Process Statement Of Accounts uses optional Date field `start_date`. It defaults to `Today`.

**Conditions**

- Process Statement Of Accounts uses optional Dynamic Link field `collection_name` with option `customer_collection`. It is visible when customer_collection != ''.

**Evidence** [process_statement_of_accounts.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L1-L18) `<module>`; [process_statement_of_accounts.json L136–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.json#L136-L182) `<module>`

---

<a id="e-acc-budget-042"></a>

### E-ACC-BUDGET-042 · Process Statement Of Accounts fields from currency

`data-model` · trigger `metadata` · applies to Process Statement Of Accounts · confidence high

Process Statement Of Accounts uses optional Link field `currency` with option `Currency`. It is visible when (report = 'General Ledger'). Process Statement Of Accounts uses optional Check field `include_ageing`. It defaults to `0`. Process Statement Of Accounts uses optional Select field `ageing_based_on` with choices `Due Date`, `Posting Date`. It defaults to `Due Date`. It is visible when include_ageing = 1. Process Statement Of Accounts uses optional Check field `enable_auto_email`. It defaults to `0`. Process Statement Of Accounts uses optional Section Break field `section_break_18`. It is visible when enable_auto_email =1. Process Statement Of Accounts uses optional Button field `fetch_customers` with option `fetch_customers`. It is visible when customer_collection != ''.

**Conditions**

- Process Statement Of Accounts uses optional Link field `currency` with option `Currency`. It is visible when (report = 'General Ledger').
- Process Statement Of Accounts uses optional Select field `ageing_based_on` with choices `Due Date`, `Posting Date`. It defaults to `Due Date`. It is visible when include_ageing = 1.
- Process Statement Of Accounts uses optional Section Break field `section_break_18`. It is visible when enable_auto_email =1.
- Process Statement Of Accounts uses optional Button field `fetch_customers` with option `fetch_customers`. It is visible when customer_collection != ''.

**Evidence** [process_statement_of_accounts.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L1-L18) `<module>`; [process_statement_of_accounts.json L183–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.json#L183-L235) `<module>`

---

<a id="e-acc-budget-043"></a>

### E-ACC-BUDGET-043 · Process Statement Of Accounts fields from primary_mandatory

`data-model` · trigger `metadata` · applies to Process Statement Of Accounts · confidence high

Process Statement Of Accounts uses optional Check field `primary_mandatory`. It defaults to `1`. Process Statement Of Accounts uses optional Table MultiSelect field `cc_to` with option `Process Statement Of Accounts CC`. Process Statement Of Accounts uses optional Int field `filter_duration`. It defaults to `1`. Process Statement Of Accounts uses required Table field `customers` with option `Process Statement Of Accounts Customer`. Process Statement Of Accounts uses optional HTML field `help_text`. Process Statement Of Accounts uses optional Data field `subject`.

**Evidence** [process_statement_of_accounts.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L1-L18) `<module>`; [process_statement_of_accounts.json L236–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.json#L236-L286) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-044"></a>

### E-ACC-BUDGET-044 · Process Statement Of Accounts fields from body

`data-model` · trigger `metadata` · applies to Process Statement Of Accounts · confidence high

Process Statement Of Accounts uses optional Text Editor field `body`. Process Statement Of Accounts uses optional Link field `letter_head` with option `Letter Head`. Process Statement Of Accounts uses optional Link field `terms_and_conditions` with option `Terms and Conditions`. Process Statement Of Accounts uses optional Check field `include_break`. It defaults to `1`. Process Statement Of Accounts uses optional Check field `show_net_values_in_party_account`. It defaults to `0`. It is visible when (report = 'General Ledger'). Process Statement Of Accounts uses optional Link field `sender` with option `Email Account`.

**Conditions**

- Process Statement Of Accounts uses optional Check field `show_net_values_in_party_account`. It defaults to `0`. It is visible when (report = 'General Ledger').

**Evidence** [process_statement_of_accounts.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L1-L18) `<module>`; [process_statement_of_accounts.json L287–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.json#L287-L322) `<module>`

---

<a id="e-acc-budget-045"></a>

### E-ACC-BUDGET-045 · Process Statement Of Accounts fields from report

`data-model` · trigger `metadata` · applies to Process Statement Of Accounts · confidence high

Process Statement Of Accounts uses required Select field `report` with choices `General Ledger`, `Accounts Receivable`. Process Statement Of Accounts uses optional Date field `posting_date`. It defaults to `Today`. It is visible when (report = 'Accounts Receivable'). It is required when (report = 'Accounts Receivable'). Process Statement Of Accounts uses optional Link field `payment_terms_template` with option `Payment Terms Template`. It is visible when (report = 'Accounts Receivable'). Process Statement Of Accounts uses optional Link field `sales_partner` with option `Sales Partner`. It is visible when (report = 'Accounts Receivable'). Process Statement Of Accounts uses optional Link field `sales_person` with option `Sales Person`. It is visible when (report = 'Accounts Receivable'). Process Statement Of Accounts uses optional Link field `territory` with option `Territory`. It is visible when (report = 'Accounts Receivable').

**Conditions**

- Process Statement Of Accounts uses optional Date field `posting_date`. It defaults to `Today`. It is visible when (report = 'Accounts Receivable'). It is required when (report = 'Accounts Receivable').
- Process Statement Of Accounts uses optional Link field `payment_terms_template` with option `Payment Terms Template`. It is visible when (report = 'Accounts Receivable').
- Process Statement Of Accounts uses optional Link field `sales_partner` with option `Sales Partner`. It is visible when (report = 'Accounts Receivable').
- Process Statement Of Accounts uses optional Link field `sales_person` with option `Sales Person`. It is visible when (report = 'Accounts Receivable').
- Process Statement Of Accounts uses optional Link field `territory` with option `Territory`. It is visible when (report = 'Accounts Receivable').

**Evidence** [process_statement_of_accounts.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L1-L18) `<module>`; [process_statement_of_accounts.json L327–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.json#L327-L369) `<module>`

---

<a id="e-acc-budget-046"></a>

### E-ACC-BUDGET-046 · Process Statement Of Accounts fields from based_on_payment_terms

`data-model` · trigger `metadata` · applies to Process Statement Of Accounts · confidence high

Process Statement Of Accounts uses optional Check field `based_on_payment_terms`. It defaults to `0`. It is visible when (report = 'Accounts Receivable'). Process Statement Of Accounts uses optional Data field `pdf_name`. Process Statement Of Accounts uses optional Check field `ignore_exchange_rate_revaluation_journals`. It defaults to `0`. Process Statement Of Accounts uses optional Check field `ignore_cr_dr_notes`. It defaults to `0`. Process Statement Of Accounts uses optional Check field `show_remarks`. It defaults to `0`. Process Statement Of Accounts uses optional Select field `categorize_by` with choices blank, `Categorize by Voucher`, `Categorize by Voucher (Consolidated)`. It defaults to `Categorize by Voucher (Consolidated)`. It is visible when (report = 'General Ledger').

**Conditions**

- Process Statement Of Accounts uses optional Check field `based_on_payment_terms`. It defaults to `0`. It is visible when (report = 'Accounts Receivable').
- Process Statement Of Accounts uses optional Select field `categorize_by` with choices blank, `Categorize by Voucher`, `Categorize by Voucher (Consolidated)`. It defaults to `Categorize by Voucher (Consolidated)`. It is visible when (report = 'General Ledger').

**Evidence** [process_statement_of_accounts.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L1-L18) `<module>`; [process_statement_of_accounts.json L370–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.json#L370-L407) `<module>`

---

<a id="e-acc-budget-047"></a>

### E-ACC-BUDGET-047 · Process Statement Of Accounts fields from show_future_payments

`data-model` · trigger `metadata` · applies to Process Statement Of Accounts · confidence high

Process Statement Of Accounts uses optional Check field `show_future_payments`. It defaults to `0`. It is visible when (report = 'Accounts Receivable'). Process Statement Of Accounts uses optional Link field `print_format` with option `Print Format`. Process Statement Of Accounts uses optional Check field `show_opening_entries`. It defaults to `0`. It is visible when (report = 'General Ledger').

**Conditions**

- Process Statement Of Accounts uses optional Check field `show_future_payments`. It defaults to `0`. It is visible when (report = 'Accounts Receivable').
- Process Statement Of Accounts uses optional Check field `show_opening_entries`. It defaults to `0`. It is visible when (report = 'General Ledger').

**Evidence** [process_statement_of_accounts.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L1-L18) `<module>`; [process_statement_of_accounts.json L408–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.json#L408-L427) `<module>`

---

<a id="e-acc-budget-048"></a>

### E-ACC-BUDGET-048 · Process Statement Of Accounts CC identity and grants

`permission` · trigger `metadata` · applies to Process Statement Of Accounts CC · confidence high

Process Statement Of Accounts CC is a child table without submission. The definition permits renaming. The default sort uses creation time in descending order. The child declares no independent role grants.

**Evidence** [process_statement_of_accounts_cc.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts_cc/process_statement_of_accounts_cc.py#L1-L18) `<module>`; [process_statement_of_accounts_cc.json L3–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts_cc/process_statement_of_accounts_cc.json#L3-L30) `<module>`

---

<a id="e-acc-budget-049"></a>

### E-ACC-BUDGET-049 · Process Statement Of Accounts CC fields from cc

`data-model` · trigger `metadata` · applies to Process Statement Of Accounts CC · confidence high

Process Statement Of Accounts CC uses optional Link field `cc` with option `User`.

**Evidence** [process_statement_of_accounts_cc.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts_cc/process_statement_of_accounts_cc.py#L1-L18) `<module>`; [process_statement_of_accounts_cc.json L12–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts_cc/process_statement_of_accounts_cc.json#L12-L18) `<module>`

---

<a id="e-acc-budget-050"></a>

### E-ACC-BUDGET-050 · Process Statement Of Accounts Customer identity and grants

`permission` · trigger `metadata` · applies to Process Statement Of Accounts Customer · confidence high

Process Statement Of Accounts Customer is a child table without submission. Change tracking is enabled. The default sort uses creation time in descending order. The child declares no independent role grants.

**Evidence** [process_statement_of_accounts_customer.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts_customer/process_statement_of_accounts_customer.py#L1-L18) `<module>`; [process_statement_of_accounts_customer.json L42–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts_customer/process_statement_of_accounts_customer.json#L42-L54) `<module>`

---

<a id="e-acc-budget-051"></a>

### E-ACC-BUDGET-051 · Process Statement Of Accounts Customer fields from customer

`data-model` · trigger `metadata` · applies to Process Statement Of Accounts Customer · confidence high

Process Statement Of Accounts Customer uses required Link field `customer` with option `Customer`. Process Statement Of Accounts Customer uses optional Read Only field `primary_email`. Process Statement Of Accounts Customer uses optional Data field `billing_email`. Process Statement Of Accounts Customer uses optional Data field `customer_name`. It is read-only. It fetches from `customer.customer_name`.

**Evidence** [process_statement_of_accounts_customer.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts_customer/process_statement_of_accounts_customer.py#L1-L18) `<module>`; [process_statement_of_accounts_customer.json L14–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts_customer/process_statement_of_accounts_customer.json#L14-L40) `<module>`

---

<a id="e-acc-budget-052"></a>

### E-ACC-BUDGET-052 · Subscription identity and grants

`permission` · trigger `metadata` · applies to Subscription · confidence high

Subscription is a standalone document without submission. The naming specification is `ACC-SUB-.YYYY.-.#####`. Change tracking is enabled. The default sort uses creation time in descending order. System Manager receives create, delete, email, export, print, read, report, share, write rights. Accounts User receives create, delete, email, export, print, read, report, share, write rights. Accounts Manager receives create, delete, email, export, print, read, report, share, write rights.

**Evidence** [subscription.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L1-L18) `<module>`; [subscription.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.json#L3-L3) `<module>`; [subscription.json L276–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.json#L276-L321) `<module>`

---

<a id="e-acc-budget-053"></a>

### E-ACC-BUDGET-053 · Subscription fields from status

`data-model` · trigger `metadata` · applies to Subscription · confidence high

Subscription uses optional Select field `status` with choices blank, `Trialing`, `Active`, `Grace Period`, `Cancelled`, `Unpaid`, `Completed`. It is read-only. It is excluded from copies. Subscription uses optional Date field `cancelation_date`. It is read-only. Subscription uses optional Date field `trial_period_start`. It is editable after submission. It is settable only once. Subscription uses optional Date field `trial_period_end`. It is settable only once. It is visible when trial_period_start. Subscription uses optional Date field `current_invoice_start`. It is read-only. It is excluded from copies. Subscription uses optional Date field `current_invoice_end`. It is read-only. It is excluded from copies.

**Conditions**

- Subscription uses optional Date field `trial_period_end`. It is settable only once. It is visible when trial_period_start.

**Evidence** [subscription.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L1-L18) `<module>`; [subscription.json L51–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.json#L51-L101) `<module>`

---

<a id="e-acc-budget-054"></a>

### E-ACC-BUDGET-054 · Subscription fields from days_until_due

`data-model` · trigger `metadata` · applies to Subscription · confidence high

Subscription uses optional Int field `days_until_due`. It defaults to `0`. Subscription uses optional Check field `cancel_at_period_end`. It defaults to `0`. Subscription uses required Table field `plans` with option `Subscription Plan Detail`. It is editable after submission. Subscription uses optional Section Break field `sb_1`. It is visible when the party is a Customer or Supplier. Subscription uses optional Select field `apply_additional_discount` with choices blank, `Grand Total`, `Net Total`. Subscription uses optional Percent field `additional_discount_percentage`.

**Conditions**

- Subscription uses optional Section Break field `sb_1`. It is visible when the party is a Customer or Supplier.

**Evidence** [subscription.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L1-L18) `<module>`; [subscription.json L102–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.json#L102-L154) `<module>`

---

<a id="e-acc-budget-055"></a>

### E-ACC-BUDGET-055 · Subscription fields from additional_discount_amount

`data-model` · trigger `metadata` · applies to Subscription · confidence high

Subscription uses optional Currency field `additional_discount_amount`. Subscription uses required Link field `party_type` with option `DocType`. It is settable only once. Subscription uses required Dynamic Link field `party` with option `party_type`. It is settable only once. Subscription uses optional Link field `sales_tax_template` with option `Sales Taxes and Charges Template`. It is visible when party_type = 'Customer'. Subscription uses optional Link field `purchase_tax_template` with option `Purchase Taxes and Charges Template`. It is visible when party_type = 'Supplier'. Subscription uses optional Check field `follow_calendar_months`. It is settable only once. It defaults to `0`.

**Conditions**

- Subscription uses optional Link field `sales_tax_template` with option `Sales Taxes and Charges Template`. It is visible when party_type = 'Customer'.
- Subscription uses optional Link field `purchase_tax_template` with option `Purchase Taxes and Charges Template`. It is visible when party_type = 'Supplier'.

**Evidence** [subscription.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L1-L18) `<module>`; [subscription.json L155–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.json#L155-L205) `<module>`

---

<a id="e-acc-budget-056"></a>

### E-ACC-BUDGET-056 · Subscription fields from generate_new_invoices_past_due_date

`data-model` · trigger `metadata` · applies to Subscription · confidence high

Subscription uses optional Check field `generate_new_invoices_past_due_date`. It defaults to `0`. Subscription uses optional Date field `end_date`. It is settable only once. Subscription uses optional Date field `start_date`. It is settable only once. Subscription uses optional Link field `cost_center` with option `Cost Center`. Subscription uses optional Link field `company` with option `Company`. Subscription uses optional Check field `submit_invoice`. It defaults to `1`.

**Evidence** [subscription.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L1-L18) `<module>`; [subscription.json L206–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.json#L206-L242) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-057"></a>

### E-ACC-BUDGET-057 · Subscription fields from generate_invoice_at

`data-model` · trigger `metadata` · applies to Subscription · confidence high

Subscription uses required Select field `generate_invoice_at` with choices `End of the current subscription period`, `Beginning of the current subscription period`, `Days before the current subscription period`. It defaults to `End of the current subscription period`. Subscription uses optional Int field `number_of_days`. It is visible when generate_invoice_at = "Days before the current subscription period". It is required when generate_invoice_at = "Days before the current subscription period".

**Conditions**

- Subscription uses optional Int field `number_of_days`. It is visible when generate_invoice_at = "Days before the current subscription period". It is required when generate_invoice_at = "Days before the current subscription period".

**Evidence** [subscription.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L1-L18) `<module>`; [subscription.json L243–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.json#L243-L257) `<module>`

---

<a id="e-acc-budget-058"></a>

### E-ACC-BUDGET-058 · Subscription Invoice identity and grants

`permission` · trigger `metadata` · applies to Subscription Invoice · confidence high

Subscription Invoice is a child table without submission. Change tracking is enabled. The default sort uses creation time in descending order. The child declares no independent role grants.

**Evidence** [subscription_invoice.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_invoice/subscription_invoice.py#L1-L18) `<module>`; [subscription_invoice.json L31–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_invoice/subscription_invoice.json#L31-L43) `<module>`

---

<a id="e-acc-budget-059"></a>

### E-ACC-BUDGET-059 · Subscription Invoice fields from document_type

`data-model` · trigger `metadata` · applies to Subscription Invoice · confidence high

Subscription Invoice uses optional Link field `document_type` with option `DocType`. It is read-only. It is excluded from copies. Subscription Invoice uses optional Dynamic Link field `invoice` with option `document_type`. It is read-only. It is excluded from copies.

**Evidence** [subscription_invoice.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_invoice/subscription_invoice.py#L1-L18) `<module>`; [subscription_invoice.json L12–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_invoice/subscription_invoice.json#L12-L28) `<module>`

---

<a id="e-acc-budget-060"></a>

### E-ACC-BUDGET-060 · Subscription Plan identity and grants

`permission` · trigger `metadata` · applies to Subscription Plan · confidence high

Subscription Plan is a standalone document without submission. The naming specification is `field:plan_name`. The definition permits renaming. Change tracking is enabled. The default sort uses creation time in descending order. System Manager receives create, delete, email, export, print, read, report, share, write rights. Accounts Manager receives create, delete, email, export, print, read, report, share, write rights. Accounts User receives create, delete, email, export, print, read, report, share, write rights.

**Evidence** [subscription_plan.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L1-L18) `<module>`; [subscription_plan.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.json#L3-L4) `<module>`; [subscription_plan.json L160–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.json#L160-L204) `<module>`

---

<a id="e-acc-budget-061"></a>

### E-ACC-BUDGET-061 · Subscription Plan fields from plan_name

`data-model` · trigger `metadata` · applies to Subscription Plan · confidence high

Subscription Plan uses required Data field `plan_name`. It is unique. Subscription Plan uses required Link field `currency` with option `Currency`. Subscription Plan uses required Link field `item` with option `Item`. Subscription Plan uses required Select field `price_determination` with choices blank, `Fixed Rate`, `Based On Price List`, `Monthly Rate`. Subscription Plan uses optional Currency field `cost` with option `currency`. It is visible when pricing is Fixed Rate or Monthly Rate. It is required when pricing is Fixed Rate or Monthly Rate. Subscription Plan uses optional Link field `price_list` with option `Price List`. It is visible when price_determination="Based On Price List". It is required when price_determination="Based On Price List".

**Conditions**

- Subscription Plan uses optional Currency field `cost` with option `currency`. It is visible when pricing is Fixed Rate or Monthly Rate. It is required when pricing is Fixed Rate or Monthly Rate.
- Subscription Plan uses optional Link field `price_list` with option `Price List`. It is visible when price_determination="Based On Price List". It is required when price_determination="Based On Price List".

**Evidence** [subscription_plan.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L1-L18) `<module>`; [subscription_plan.json L34–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.json#L34-L92) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-062"></a>

### E-ACC-BUDGET-062 · Subscription Plan fields from billing_interval

`data-model` · trigger `metadata` · applies to Subscription Plan · confidence high

Subscription Plan uses required Select field `billing_interval` with choices `Day`, `Week`, `Month`, `Year`. It defaults to `Day`. Subscription Plan uses required Int field `billing_interval_count`. It defaults to `1`. Subscription Plan uses optional Link field `payment_gateway` with option `Payment Gateway Account`. Subscription Plan uses optional Link field `cost_center` with option `Cost Center`. Subscription Plan uses optional Data field `product_price_id`.

**Evidence** [subscription_plan.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.py#L1-L18) `<module>`; [subscription_plan.json L97–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan/subscription_plan.json#L97-L153) `<module>`

---

<a id="e-acc-budget-063"></a>

### E-ACC-BUDGET-063 · Subscription Plan Detail identity and grants

`permission` · trigger `metadata` · applies to Subscription Plan Detail · confidence high

Subscription Plan Detail is a child table without submission. Change tracking is enabled. The default sort uses creation time in descending order. The child declares no independent role grants.

**Evidence** [subscription_plan_detail.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan_detail/subscription_plan_detail.py#L1-L18) `<module>`; [subscription_plan_detail.json L28–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan_detail/subscription_plan_detail.json#L28-L40) `<module>`

---

<a id="e-acc-budget-064"></a>

### E-ACC-BUDGET-064 · Subscription Plan Detail fields from qty

`data-model` · trigger `metadata` · applies to Subscription Plan Detail · confidence high

Subscription Plan Detail uses required Int field `qty`. Subscription Plan Detail uses required Link field `plan` with option `Subscription Plan`.

**Evidence** [subscription_plan_detail.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan_detail/subscription_plan_detail.py#L1-L18) `<module>`; [subscription_plan_detail.json L12–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_plan_detail/subscription_plan_detail.json#L12-L26) `<module>`

---

<a id="e-acc-budget-065"></a>

### E-ACC-BUDGET-065 · Subscription Settings identity and grants

`permission` · trigger `metadata` · applies to Subscription Settings · confidence high

Subscription Settings is a singleton without submission. Change tracking is enabled. The default sort uses creation time in descending order. System Manager receives create, delete, email, print, read, share, write rights. Accounts Manager receives create, delete, email, print, read, share, write rights. Accounts User receives create, delete, email, print, read, share, write rights.

**Evidence** [subscription_settings.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_settings/subscription_settings.py#L1-L18) `<module>`; [subscription_settings.json L37–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_settings/subscription_settings.json#L37-L81) `<module>`

---

<a id="e-acc-budget-066"></a>

### E-ACC-BUDGET-066 · Subscription Settings fields from grace_period

`data-model` · trigger `metadata` · applies to Subscription Settings · confidence high

Subscription Settings uses optional Int field `grace_period`. It defaults to `1`. Subscription Settings uses optional Check field `cancel_after_grace`. It defaults to `0`. Subscription Settings uses optional Check field `prorate`. It defaults to `1`.

**Evidence** [subscription_settings.py L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_settings/subscription_settings.py#L1-L18) `<module>`; [subscription_settings.json L14–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription_settings/subscription_settings.json#L14-L32) `<module>`

---

<a id="e-acc-budget-067"></a>

### E-ACC-BUDGET-067 · Compare calendar dates

`validation` · trigger `validate` · applies to Bisect Accounting Statements · confidence high

When validating the investigation, the controller drops time components and treats absent dates as today. It accepts equal days and rejects a start after the end. String parsing tries ISO first and then a general date parser.

**Conditions**

- When validating the investigation, the controller drops time components and treats absent dates as today.

**Refused when**

- A reversed interval causes an error identifying both endpoints.
- A parser failure identifies the invalid date.

**Evidence** [bisect_accounting_statements.py L37–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L37-L38) `BisectAccountingStatements.validate`; [bisect_accounting_statements.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L40-L46) `BisectAccountingStatements.validate_dates`; [data.py L119–148](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L148) `<module>`

---

<a id="e-acc-budget-068"></a>

### E-ACC-BUDGET-068 · Rebuild the shared search tree

`state` · trigger `api:erpnext.accounts.doctype.bisect_accounting_statements.bisect_accounting_statements.BisectAccountingStatements.build_tree` · applies to Bisect Accounting Statements · confidence high

A POST to rebuild starts by deleting all Bisect Nodes. The controller infers a format from the start string and parses both timestamps with it. It runs breadth-first for BFS or depth-first for DFS, selects the first node without a parent, sets the current link and original endpoints, calculates summaries and saves the investigation. It does not populate the root cache here.

**Conditions**

- A POST to rebuild starts by deleting all Bisect Nodes.

**Edge cases**

- An unsupported algorithm leaves no root for the lookup.

**Porting notes**

- Concurrent investigations share the deletion and root selection. The routine does not validate dates before building.

**Evidence** [bisect_accounting_statements.py L124–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L124-L146) `BisectAccountingStatements.build_tree`

---

<a id="e-acc-budget-069"></a>

### E-ACC-BUDGET-069 · Partition an inclusive investigation

`calculation` · trigger `called-by:build_tree` · applies to Bisect Accounting Statements · confidence high

Both builders insert a parentless node for the input range. A queue visits oldest first and a stack visits newest first. For each node with nonzero elapsed whole days, insert and enqueue the left child first, then the right, both ungenerated with `root` pointing to their immediate parent. Link both from the parent and save it. A zero-day difference ends this branch. The split is by whole days: with d the elapsed whole days and h equal to d divided by 2 and rounded down, the left child runs from the node start to start plus h days, and the right child from start plus h plus 1 days to the node end.

**Conditions**

- Both builders insert a parentless node for the input range.

**Porting notes**

- A negative interval need not converge.

**Formula**

h = floor(d / 2); left = [start, start + h]; right = [start + h + 1, end]

**Evidence** [bisect_accounting_statements.py L48–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L48-L84) `BisectAccountingStatements.bfs`; [bisect_accounting_statements.py L86–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L86-L122) `BisectAccountingStatements.dfs`

---

<a id="e-acc-budget-070"></a>

### E-ACC-BUDGET-070 · Measure discrepancy

`calculation` · trigger `called-by:get_report_summary` · applies to Bisect Accounting Statements · confidence high

`get_report_summary` builds one filter set (company, filter basis Date Range, the current start and end, yearly periodicity) and runs the script reports Profit and Loss Statement and then Balance Sheet, taking element 5 of each result (the sixth item). For Profit and Loss this element is the net profit, that is the sum over the period keys of the profit row, itself income total less expense total. For Balance Sheet it is total asset less total liability plus total equity, not the provisional profit or loss shown in the report. The two values are stored in `p_l_summary` and `b_s_summary`, and `difference` is the absolute value of their difference, without further rounding.

**Conditions**

- For the current endpoints and company, both reports run in yearly date-range mode.

**Edge cases**

- The method changes only the in-memory settings record; the caller decides whether to save it or copy it to a node.

**Open questions**

- A report returns nothing when no period can be built, or a different shape when a report template filter is used; neither case is handled here (the filters set here include no template).

**Formula**

difference = |p_l_summary - b_s_summary|; p_l_summary = net profit; b_s_summary = total asset - total liability + total equity

**Evidence** [bisect_accounting_statements.py L148–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L148-L160) `BisectAccountingStatements.get_report_summary`; [profit_and_loss_statement.py L90–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L90-L100) `execute`; [profit_and_loss_statement.py L123–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L123-L150) `get_report_summary`; [balance_sheet.py L244–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L244-L270) `get_report_summary`; [balance_sheet.py L112–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L112-L119) `execute`

---

<a id="e-acc-budget-071"></a>

### E-ACC-BUDGET-071 · Reuse node results

`state` · trigger `called-by:fetch_or_calculate` · applies to Bisect Accounting Statements · confidence high

Navigation checks the destination's stored `generated` flag. When that flag is set, copy the two stored summaries and recompute the absolute gap. Otherwise run the reports, write both summaries and the gap to that node, mark it generated and save it.

**Conditions**

- Navigation checks the destination's stored `generated` flag.

**Porting notes**

- No company or ledger change invalidation occurs on a cache hit.

**Evidence** [bisect_accounting_statements.py L162–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L162-L168) `BisectAccountingStatements.update_node`; [bisect_accounting_statements.py L170–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L170-L172) `BisectAccountingStatements.current_node_has_summary_info`; [bisect_accounting_statements.py L174–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L174-L178) `BisectAccountingStatements.fetch_summary_info_from_current_node`; [bisect_accounting_statements.py L180–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L180-L185) `BisectAccountingStatements.fetch_or_calculate`

**Tests cited** `TestBisectAccountingStatements.test_cached_node_preserves_statement_summaries`

---

<a id="e-acc-budget-075"></a>

### E-ACC-BUDGET-075 · Calendar selection

`report` · trigger `client` · applies to Bisect Accounting Statements · confidence high

On load and after each navigation or rebuild response, the form creates or updates a calendar heatmap. Use the first 10 characters of each timestamp. Iterate every day including both original endpoints and mark days in the inclusive current range with one and others with zero. Refresh adds left, right, up and build buttons which freeze the form during calls.

**Conditions**

- On load and after each navigation or rebuild response, the form creates or updates a calendar heatmap.

**Evidence** [bisect_accounting_statements.js L4–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.js#L4-L97) `<module>`

---

<a id="e-acc-budget-077"></a>

### E-ACC-BUDGET-077 · Coerce numeric inputs

`calculation` · trigger `validate` · applies to Monthly Distribution · confidence high

Where allocation validation uses `flt`, null and failed numeric conversions yield zero. Strip commas from strings before floating conversion. Round only with a supplied precision. Other failures during rounding also yield zero except for an invalid rounding method, which propagates.

**Conditions**

- Where allocation validation uses `flt`, null and failed numeric conversions yield zero.

**Refused when**

- An unknown rounding method aborts the conversion with a configuration error.

**Evidence** [monthly_distribution.py L53–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.py#L53-L57) `MonthlyDistribution.validate`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `<module>`

---

<a id="e-acc-budget-078"></a>

### E-ACC-BUDGET-078 · Apply system rounding

`calculation` · trigger `validate` · applies to Monthly Distribution · confidence high

When a precision is requested without an explicit method, use System Settings `rounding_method` with legacy banker rounding as fallback. Legacy rounding scales by ten to the precision, rounds to eight decimal places, then rounds to nearest integer, resolving exact halves to even at zero precision and toward positive infinity otherwise. Divide back by the scale. Modern banker rounding scales the absolute value, rounds to twelve decimals, returns zero for zero, treats deviations from half below epsilon as ties to even if epsilon is below half, otherwise rounds to nearest even on ties, then restores sign and scale. Commercial rounding keeps zero and otherwise adds one floating spacing away from zero before native rounding at the requested precision. For finite values with spacing at least a quarter of the rounding step it instead quantizes the exact floating value in decimal with halves away from zero.

**Conditions**

- When a precision is requested without an explicit method, use System Settings `rounding_method` with legacy banker rounding as fallback.

**Settings**

- System Settings `rounding_method` selects legacy, banker or commercial rounding.

**Refused when**

- An unrecognized method raises a rounding configuration error.
- A monthly distribution whose rounded total differs from one hundred percent is refused with that total.

**Formula**

Banker epsilon = scaled magnitude times two raised to minus fifty-two.

**Evidence** [monthly_distribution.py L53–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.py#L53-L57) `MonthlyDistribution.validate`; [data.py L1242–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1279) `<module>`; [data.py L1282–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1337) `<module>`; [system_settings.json L574–580](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L574-L580) `<module>`

---

<a id="e-acc-budget-079"></a>

### E-ACC-BUDGET-079 · Enforce allocation sum

`validation` · trigger `validate` · applies to Monthly Distribution · confidence high

During validation, sum the floating percentage values over every row before rounding. Only the total rounded to two decimal places must equal 100.0. No individual bounds or month uniqueness check occurs here.

**Conditions**

- During validation, sum the floating percentage values over every row before rounding.

**Refused when**

- Any other rounded total rejects the distribution and displays the actual percentage.

**Edge cases**

- A distribution without any percentage row totals zero and is refused.
- The twelve unrounded seeded shares add up to a total that passes the two-decimal comparison.
- Negative or above-hundred values in a row are accepted when the total rounds to 100.0.

**Evidence** [monthly_distribution.py L53–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.py#L53-L57) `MonthlyDistribution.validate`

---

<a id="e-acc-budget-080"></a>

### E-ACC-BUDGET-080 · Aggregate by month name

`calculation` · trigger `called-by:get_periodwise_distribution_data, used by the sales target variance report when it spreads targets over periods` · applies to Monthly Distribution · confidence high

The caller supplies a distribution name, a period list and a periodicity. The system loads that Monthly Distribution and takes 12 months for Yearly, six for Half-Yearly, three for Quarterly and one for Monthly. For each period it builds the full month names, in title case, of the period start date and of the following months, adds up the percentage of every distribution row whose month is in that list, and stores the sum under the period key. The sum is not rounded, and neither the fiscal year of the distribution nor the period end date is checked. The target variance report multiplies each target by this percentage and divides by 100.

**Conditions**

- The caller supplies a distribution, keyed periods and periodicity.

**Edge cases**

- A month that has no row contributes nothing; rows with the same month are all added.
- A periodicity other than the four listed fails with a lookup error.

**Formula**

period percentage = sum of matching allocations, initially zero; period target = target * period percentage / 100

**Evidence** [monthly_distribution.py L60–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.py#L60-L70) `get_periodwise_distribution_data`; [monthly_distribution.py L73–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.py#L73-L84) `get_percentage`; [item_group_wise_sales_target_variance.py L188–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L188-L196) `prepare_data`

---

<a id="e-acc-budget-081"></a>

### E-ACC-BUDGET-081 · Initialize distribution form

`defaulting` · trigger `client` · applies to Monthly Distribution · confidence high

Only a local new document triggers month creation on load. Refresh the percentages after the call. Each form refresh shows the distribution identifier only while the record is local.

**Conditions**

- Only a local new document triggers month creation on load.

**Evidence** [monthly_distribution.js L4–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.js#L4-L16) `<module>`

---

<a id="e-acc-budget-082"></a>

### E-ACC-BUDGET-082 · Locate target references

`integration` · trigger `called-by:get_data` · applies to Monthly Distribution · confidence high

The dashboard uses `monthly_distribution` by default and `distribution_id` for Sales Person, Territory and Sales Partner target links.

**Evidence** [monthly_distribution_dashboard.py L4–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution_dashboard.py#L4-L15) `get_data`

---

<a id="e-acc-budget-083"></a>

### E-ACC-BUDGET-083 · Require the chosen dimension

`validation` · trigger `validate` · applies to Budget · confidence high

When a Budget is validated, the value of `budget_against` is turned into a field name, and saving is refused when the budget has no value in that field. The remaining checks then run in this order: positive amount, fiscal years, fiscal year dates, overlapping budgets, account, clearing of the unused dimension, applicability switches and finally spending already booked.

**Conditions**

- Runs on every validation, which includes saving and submitting.

**Steps**

1. Require the dimension value.
2. Run the amount, fiscal year, date, overlap and account checks.
3. Clear the unused dimension field, check applicability, check existing spending.

**Refused when**

- A budget without a value in the field named by `budget_against` is refused, naming the dimension as mandatory.

**Evidence** [budget.py L98–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L98-L108) `Budget.validate`; [document.py L1733–1761](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1733-L1761) `Document.run_before_save_methods`

---

<a id="e-acc-budget-084"></a>

### E-ACC-BUDGET-084 · Require positive funding

`validation` · trigger `validate` · applies to Budget · confidence high

Budget validation rejects any amount at or below zero and leaves a positive amount unchanged.

**Refused when**

- The user is told which nonpositive amount is unacceptable.

**Evidence** [budget.py L110–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L110-L112) `Budget.validate_budget_amount`

---

<a id="e-acc-budget-085"></a>

### E-ACC-BUDGET-085 · Restrict both years by company

`validation` · trigger `validate` · applies to Budget · confidence high

For each supplied endpoint year, fetch all company links having that year as parent. An empty result allows any company. Otherwise require the budget company in the list, checking the starting year first.

**Conditions**

- For each supplied endpoint year, fetch all company links having that year as parent.

**Refused when**

- A mismatch refuses the budget and identifies the unavailable year and company.

**Evidence** [budget.py L114–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L114-L118) `Budget.validate_fiscal_year`; [budget.py L120–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L120-L125) `Budget.validate_fiscal_year_company`

**Tests cited** `TestBudget.test_fiscal_year_company_mismatch`

---

<a id="e-acc-budget-086"></a>

### E-ACC-BUDGET-086 · Establish inclusive boundaries

`defaulting` · trigger `validate` · applies to Budget · confidence high

When each endpoint year is present, use cached Fiscal Year values. Set `budget_start_date` from the first year's start and `budget_end_date` from the last year's end. Compare the resulting dates, accepting equality.

**Conditions**

- When each endpoint year is present, use cached Fiscal Year values.

**Refused when**

- If the start exceeds the end, reject the reversed fiscal years.

**Evidence** [budget.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L127-L138) `Budget.set_fiscal_year_dates`

**Tests cited** `TestBudget.test_fiscal_year_validation`

---

<a id="e-acc-budget-087"></a>

### E-ACC-BUDGET-087 · Detect overlapping budgets

`validation` · trigger `validate` · applies to Budget · confidence high

Skip the duplicate search without an account. Search other names with status code below two, same company, account and value in the chosen dimension column. Compare their linked fiscal year boundaries to the new interval inclusively. No dimension discriminator, ordering or limit is added.

**Conditions**

- Skip the duplicate search without an account.

**Refused when**

- Any overlap, even a shared endpoint, causes a duplicate error naming the first match, dimension and account.

**Edge cases**

- The dimension is matched by exact value only, so budgets on a group cost center and on one of its children for the same account and years do not count as overlapping.
- The budget itself is excluded by name; cancelled budgets are ignored.

**Porting notes**

- The lookup alone does not serialize concurrent inserts.

**Evidence** [budget.py L140–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L140-L174) `Budget.validate_duplicate`

**Tests cited** `TestBudget.test_duplicate_budget_validation`

---

<a id="e-acc-budget-088"></a>

### E-ACC-BUDGET-088 · Require an account

`validation` · trigger `validate` · applies to Budget · confidence high

A budget needs an account before its properties can be checked. If supplied, retrieve group status, owner company and report classification from cache.

**Conditions**

- A budget needs an account before its properties can be checked.

**Refused when**

- A blank account blocks saving and prompts for an account.

**Evidence** [budget.py L176–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L176-L181) `Budget.validate_account`

---

<a id="e-acc-budget-089"></a>

### E-ACC-BUDGET-089 · Restrict account classification

`validation` · trigger `validate` · applies to Budget · confidence high

Check the cached account in group, company and report order. Only a leaf belonging to the selected company with report type Profit and Loss passes. The last test uses report classification directly.

**Conditions**

- Check the cached account in group, company and report order.

**Refused when**

- A group is refused as a budget target.
- A company mismatch reports the account and intended company.
- Any other report classification is refused as outside income or expense.

**Evidence** [budget.py L180–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L180-L193) `Budget.validate_account`

---

<a id="e-acc-budget-090"></a>

### E-ACC-BUDGET-090 · Remove the alternate dimension

`defaulting` · trigger `validate` · applies to Budget · confidence high

During validation, a budget whose `budget_against` is Cost Center has its `project` cleared. For every other value of `budget_against` only `cost_center` is cleared, so `project` is kept as entered.

**Evidence** [budget.py L195–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L195-L199) `Budget.set_null_value`

---

<a id="e-acc-budget-091"></a>

### E-ACC-BUDGET-091 · Require downstream checks

`validation` · trigger `validate` · applies to Budget · confidence high

When Material Request control is on, both Purchase Order and actual booking controls must be on. Even without request control, order control requires actual booking control. The request error takes precedence.

**Conditions**

- When Material Request control is on, both Purchase Order and actual booking controls must be on.

**Refused when**

- An incomplete request configuration prompts for both downstream controls.
- Order control alone prompts for actual expense control.

**Evidence** [budget.py L201–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L201-L210) `Budget.validate_applicable_for`

---

<a id="e-acc-budget-092"></a>

### E-ACC-BUDGET-092 · Supply minimum coverage

`defaulting` · trigger `validate` · applies to Budget · confidence high

If request, order and actual booking controls are all off, enable actual booking. The cumulative switch does not enter this decision. Other combinations receive no default here.

**Conditions**

- If request, order and actual booking controls are all off, enable actual booking.

**Evidence** [budget.py L212–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L212-L217) `Budget.validate_applicable_for`

---

<a id="e-acc-budget-093"></a>

### E-ACC-BUDGET-093 · Check prior spending

`validation` · trigger `validate` · applies to Budget · confidence high

Validation compares the actual spending already booked for the budget's company, account, dimension value and date range with `budget_amount`, and refuses the budget when spending is strictly greater. The action settings play no part. Only a new record that has `revision_of` set skips the check. The spending is the figure of [E-ACC-BUDGET-126](/kb/rules/e-acc-budget-2/#e-acc-budget-126) (ledger debits less credits from `budget_start_date` to `budget_end_date`, including descendants when the dimension document type is a tree).

**Conditions**

- Only a new budget marked as a revision bypasses this check.

**Refused when**

- Excess spending refuses the allocation with company, account, dates and formatted actual and proposed amounts.

**Edge cases**

- Equal spending passes.
- Because validation also runs at submission and on later saves, a revision draft that was inserted without the check is refused when it is saved again or submitted while its amount is below the spending.

**Evidence** [budget.py L219–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L219-L258) `Budget.validate_existing_expenses`; [document.py L1733–1761](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1733-L1761) `Document.run_before_save_methods`; [budget.py L856–874](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L856-L874) `get_actual_expense`

---

<a id="e-acc-budget-094"></a>

### E-ACC-BUDGET-094 · Allocate before computing the stored total

`state` · trigger `before_save` · applies to Budget · confidence high

Before a Budget is saved, the monthly distribution is allocated and `budget_distribution_total` is then set to the sum of the row amounts (zero without rows). Allocation is skipped entirely for a revision (`revision_of` set) whose `distribute_equally` is off. Otherwise the manual rescaling of [E-ACC-BUDGET-095](/kb/rules/e-acc-budget-1/#e-acc-budget-095) applies when its conditions hold, and failing that the rows are rebuilt only when [E-ACC-BUDGET-096](/kb/rules/e-acc-budget-1/#e-acc-budget-096) says so.

**Conditions**

- Skip allocation for any manual revision.

**Edge cases**

- A manual revision keeps its copied rows when the amount or fiscal years change; no rescaling or rebuild happens.
- This step belongs to saving only: a submission runs validation and before-submit but not before-save, so rows are not reallocated when a draft is submitted.

**Evidence** [budget.py L260–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L260-L262) `Budget.before_save`; [budget.py L276–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L276-L287) `Budget.allocate_budget`; [budget.py L289–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L289-L290) `Budget._should_skip_allocation`; [budget.py L292–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L292-L297) `Budget._should_recalculate_manual_distribution`; [document.py L1733–1761](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1733-L1761) `Document.run_before_save_methods`

**Tests cited** `TestBudget.test_revision_preserves_distribution`, `TestBudget.test_manual_budget_amount_total`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-095"></a>

### E-ACC-BUDGET-095 · Preserve manual proportions

`calculation` · trigger `before_save` · applies to Budget · confidence high

Rescale only with equal distribution off, existing rows, a previous document, changed amount and unchanged frequency and date boundaries, subject to the revision skip. Keep the percentages and dates. Replace each row amount using system rounding at three places. Other field changes do not prevent this path.

**Conditions**

- Rescale only with equal distribution off, existing rows, a previous document, changed amount and unchanged frequency and date boundaries, subject to the revision skip.

**Formula**

Row amount = round((percent / 100) × budget amount, 3).

**Evidence** [budget.py L292–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L292-L297) `Budget._should_recalculate_manual_distribution`; [budget.py L299–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L299-L309) `Budget._is_only_budget_amount_changed`; [budget.py L311–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L311-L313) `Budget._recalculate_manual_distribution`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-096"></a>

### E-ACC-BUDGET-096 · Decide whether to rebuild

`state` · trigger `before_save` · applies to Budget · confidence high

When the regeneration decision is requested, a new document, absent prior copy or empty table returns true. A change to either fiscal year, budget amount or frequency also returns true. Otherwise return the equal distribution flag, preserving unchanged manual rows.

**Conditions**

- When the regeneration decision is requested, a new document, absent prior copy or empty table returns true.

**Evidence** [budget.py L315–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L315-L332) `Budget.should_regenerate_budget_distribution`

---

<a id="e-acc-budget-097"></a>

### E-ACC-BUDGET-097 · Partition budget dates

`calculation` · trigger `before_save` · applies to Budget · confidence high

While the cursor starting at the budget start is at or before the end, start a row on the first day of its month. Monthly, Quarterly, Half-Yearly and Yearly advance by one, three, six and twelve months respectively. End on the last day of the first, third, sixth or twelfth month respectively, capped at budget end. Advance from the period start. An unknown choice uses the yearly end with monthly steps.

**Conditions**

- While the cursor starting at the budget start is at or before the end, start a row on the first day of its month.

**Formula**

Period end = earlier of budget end and the last day of the selected terminal month.

**Evidence** [budget.py L349–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L349-L365) `Budget.get_budget_periods`; [budget.py L367–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L367-L376) `Budget.get_period_end`; [budget.py L378–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L378-L385) `Budget.get_month_increment`

---

<a id="e-acc-budget-098"></a>

### E-ACC-BUDGET-098 · Split equally on regeneration

`calculation` · trigger `before_save` · applies to Budget · confidence high

Regeneration discards previous rows and appends each generated date pair in order. Divide 100 by the period count, using zero for no periods. Compute the amount from the unrounded share and round both fields independently to three places with system rounding. Set the provisional total to the budget amount without balancing the last row.

**Conditions**

- Regeneration discards previous rows and appends each generated date pair in order.

**Formula**

Amount = round(budget amount × raw percent / 100, 3).

**Evidence** [budget.py L334–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L334-L347) `Budget._regenerate_distribution`; [budget.py L387–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L387-L389) `Budget.add_allocated_amount`

**Tests cited** `TestBudget.test_total_distribution_equals_budget`, `TestBudget.test_evenly_distribute_budget`

---

<a id="e-acc-budget-099"></a>

### E-ACC-BUDGET-099 · Check manual amount tolerance

`validation` · trigger `on_update` · applies to Budget · confidence high

On update skip the totals checks if the regeneration decision is true. Otherwise sum floating amounts and percentages separately. Round the absolute amount discrepancy to two places with system rounding before comparing strictly against 0.10. Because regeneration is always decided as true for a new document, when a fiscal year, the amount or the frequency changed, or when equal distribution is on, these tolerance checks only run on later saves of a manual distribution where none of those changed.

**Conditions**

- On update skip the totals checks if the regeneration decision is true.

**Refused when**

- A larger difference rejects the update and compares the rounded distributed total with the budget.

**Edge cases**

- The same check runs again at submission, because the update step runs for submission too.
- On a manual revision whose amount was changed, the save that changes it is not checked and the rows stay unscaled; the mismatch is refused only by a later save or submission in which the fiscal years, amount and frequency are unchanged.

**Evidence** [budget.py L273–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L273-L274) `Budget.on_update`; [budget.py L391–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L391-L403) `Budget.validate_distribution_totals`; [budget.py L315–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L315-L332) `Budget.should_regenerate_budget_distribution`; [budget.py L289–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L289-L290) `Budget._should_skip_allocation`; [document.py L1795–1799](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1795-L1799) `Document.run_post_save_methods`

**Tests cited** `TestBudget.test_manual_budget_amount_total`, `TestBudget.test_manual_distribution_total_equals_budget_amount`

---

<a id="e-acc-budget-100"></a>

### E-ACC-BUDGET-100 · Check manual percentage tolerance

`validation` · trigger `on_update` · applies to Budget · confidence high

When regeneration is false and the amount check passes, compare summed floating percentages with 100. Round the absolute discrepancy to two places before testing whether it exceeds 0.10. Equality passes.

**Conditions**

- When regeneration is false and the amount check passes, compare summed floating percentages with 100.

**Refused when**

- A larger discrepancy rejects the distribution and displays its percentage rounded natively to two places.

**Evidence** [budget.py L391–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L391-L396) `Budget.validate_distribution_totals`; [budget.py L405–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L405-L408) `Budget.validate_distribution_totals`

**Tests cited** `TestBudget.test_manual_distribution_total_equals_budget_amount`

---

<a id="e-acc-budget-101"></a>

### E-ACC-BUDGET-101 · Preserve concurrent commitments

`state` · trigger `before_update_after_submit, before_cancel` · applies to Budget · confidence high

Before a submitted edit or cancellation, discard the incoming `commitment_version`. Copy the version from the document snapshot taken before saving so a previously opened form cannot reset the stored counter.

**Conditions**

- Before a submitted edit or cancellation, discard the incoming `commitment_version`.

**Evidence** [budget.py L264–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L264-L265) `Budget.before_update_after_submit`; [budget.py L267–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L267-L268) `Budget.before_cancel`; [budget.py L270–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L270-L271) `Budget.keep_commitment_version`

**Tests cited** `TestBudget.test_budget_opened_before_a_claim_can_be_saved_and_cancelled`

---

<a id="e-acc-budget-102"></a>

### E-ACC-BUDGET-102 · Revise by copying

`state` · trigger `api:erpnext.accounts.doctype.budget.budget.revise_budget` · applies to Budget · confidence high

The revision POST loads the named budget and cancels it only if submitted. Copy the resulting document, force draft status, assign the old name to `revision_of`, insert and return the new name. There is no explicit submitted-only restriction on copying.

**Conditions**

- The revision POST loads the named budget and cancels it only if submitted.

**Evidence** [budget.py L950–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L950-L962) `revise_budget`

**Tests cited** `TestBudget.test_create_revised_budget`, `TestBudget.test_revision_preserves_distribution`

---

<a id="e-acc-budget-103"></a>

### E-ACC-BUDGET-103 · Limit budget pickers

`defaulting` · trigger `client` · applies to Budget · confidence high

When the Budget form loads, the browser sets a filter on a `monthly_distribution` picker by `fiscal_year` and limits the `account` picker to non-group accounts of the budget company whose root type is Income or Expense. It installs the accounting dimension filters. It hides the cumulative expense control section when the Accounts Settings value `use_legacy_budget_controller` is set. These are picker and display rules only.

**Conditions**

- The form is loading in the browser.

**Settings**

- Accounts Settings `use_legacy_budget_controller` hides cumulative controls.

**Edge cases**

- The Budget definition read for this pass has no `monthly_distribution` field, so that filter appears to have no effect.

**Open questions**

- Which site-specific dimension restrictions are installed by the shared form helper?

**Evidence** [budget.js L5–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.js#L5-L31) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-104"></a>

### E-ACC-BUDGET-104 · Govern dimension and row edits

`state` · trigger `client` · applies to Budget · confidence high

On refresh and when `budget_against` changes, the form makes `cost_center` mandatory only for Cost Center and `project` mandatory only for Project. Changing the dimension clears `project` when Cost Center is chosen and clears `cost_center` otherwise. On refresh and when `distribute_equally` changes, the distribution grid always forbids adding and deleting rows, whatever the switch says. The row `amount` and `percent` fields are read-only exactly when `distribute_equally` is on.

**Conditions**

- The user is working on the Budget form.

**Evidence** [budget.js L33–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.js#L33-L52) `<module>`; [budget.js L64–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.js#L64-L79) `<module>`; [budget.js L136–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.js#L136-L147) `<module>`

---

<a id="e-acc-budget-105"></a>

### E-ACC-BUDGET-105 · Confirm revision

`integration` · trigger `client` · applies to Budget · confidence high

Offer revision only on saved submitted budgets. Confirmation calls `revise_budget` with the name. A returned name triggers success feedback and opens the new form. Declining gives cancellation feedback without a call.

**Conditions**

- Offer revision only on saved submitted budgets.

**Evidence** [budget.js L33–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.js#L33-L45) `<module>`; [budget.js L81–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.js#L81-L101) `<module>`

---

<a id="e-acc-budget-106"></a>

### E-ACC-BUDGET-106 · Synchronize browser shares

`calculation` · trigger `client` · applies to Budget · confidence high

When the parent amount changes with rows present, recalculate all amounts even for a zero budget. Child edits require a truthy parent amount and change only the complementary field. Apply browser rounding to two places, then store the sum of floating amounts and refresh the grid.

**Conditions**

- When the parent amount changes with rows present, recalculate all amounts even for a zero budget.

**Formula**

Amount = percent / 100 × budget. Percent = amount / budget × 100.

**Evidence** [budget.js L54–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.js#L54-L62) `<module>`; [budget.js L105–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.js#L105-L134) `<module>`

---

<a id="e-acc-budget-107"></a>

### E-ACC-BUDGET-107 · Round form numbers

`calculation` · trigger `client` · applies to Budget · confidence high

When browser `flt` receives decimals, use the explicit method, boot default or legacy banker method in that order. Empty values become zero. For strings beginning with a nonnumeric space-delimited token keep the final token, strip configured grouping, normalize the decimal separator and parse a floating prefix, falling back to zero. Scale magnitude by ten to the precision, then unscale and restore sign after rounding. Legacy fixes the scaled value to eight decimals and rounds halves up except at zero precision where halves go to even. Modern banker treats distance from half strictly below epsilon as a tie when epsilon is below half, otherwise only exact halves tie, and resolves ties to even. Commercial adds epsilon only below a quarter before rounding magnitude half up. Zero remains zero.

**Conditions**

- When browser `flt` receives decimals, use the explicit method, boot default or legacy banker method in that order.

**Refused when**

- An unknown method throws a browser rounding error.

**Formula**

Epsilon = scaled magnitude × two to the power minus fifty-two.

**Evidence** [budget.js L54–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.js#L54-L62) `<module>`; [number_format.js L8–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L46) `<module>`; [number_format.js L182–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L182-L265) `<module>`

---

<a id="e-acc-budget-108"></a>

### E-ACC-BUDGET-108 · Route purchasing commitments

`integration` · trigger `on_submit, update of items after submit` · applies to Budget, Purchase Order, Material Request · confidence high

Purchase transactions call the budget check at three points: Purchase Order submission after its quantity updates; Material Request submission, only for requests of type Purchase and only when some submitted Budget has `applicable_on_material_request` on; and an update of the items of a submitted Purchase Order. With the default controller the whole document is validated. With the legacy controller, only a document with document status submitted is checked: each item row is passed to the per-entry check with the document type, company and a posting date, which is the request's `schedule_date` or the order's `transaction_date`, and without an explicit amount.

**Conditions**

- Accounts Settings `use_legacy_budget_controller` chooses the controller.

**Settings**

- Accounts Settings `use_legacy_budget_controller` defaults off and selects per-item checking when enabled.

**Evidence** [budget.py L411–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L411-L415) `validate_expense_against_budget`; [budget_controller.py L19–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L19-L25) `BudgetValidation.__init__`; [material_request.py L379–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L379-L388) `<module>`; [purchase_order.py L573–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L573-L586) `<module>`; [buying_controller.py L1907–1929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1907-L1929) `<module>`; [accounts_settings.json L626–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L626-L632) `<module>`; [accounts_controller.py L5401–5404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5401-L5404) `update_child_qty_rate`

**Tests cited** `TestBudget.test_monthly_budget_crossed_for_mr`, `TestBudget.test_monthly_budget_crossed_for_po`, `TestBudget.test_monthly_budget_crossed_for_po_in_foreign_currency_legacy_controller`

---

<a id="e-acc-budget-109"></a>

### E-ACC-BUDGET-109 · Screen incoming batches

`integration` · trigger `called-by:make_gl_entries` · applies to Budget, GL Entry · confidence high

With a nonempty ledger map, no cancellation, legacy control off and a first voucher other than Period Closing Voucher, validate the whole input batch. This precedes dimension offsets and merging. Reposts have no exemption at this point. Other calls skip this batch check.

**Conditions**

- With a nonempty ledger map, no cancellation, legacy control off and a first voucher other than Period Closing Voucher, validate the whole input batch.

**Settings**

- Accounts Settings `use_legacy_budget_controller` disables this pass.

**Evidence** [budget_controller.py L19–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L19-L32) `BudgetValidation.__init__`; [general_ledger.py L30–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L51) `<module>`; [accounts_settings.json L626–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L626-L632) `<module>`

**Tests cited** `TestBudget.test_monthly_budget_on_cancellation1`, `TestBudget.test_monthly_budget_on_cancellation2`

---

<a id="e-acc-budget-110"></a>

### E-ACC-BUDGET-110 · Check allocated parent centers

`integration` · trigger `called-by:make_gl_entries` · applies to Budget, GL Entry · confidence high

For entries with cost center allocation and outside reposting, run the per-entry budget check before splitting, even for the rounding account. Pass debit and credit rounded separately at supplied precision or, when false, ledger debit precision for the first company's currency. Subtract credit from debit. There is no legacy switch guard here.

**Conditions**

- For entries with cost center allocation and outside reposting, run the per-entry budget check before splitting, even for the rounding account.

**Evidence** [budget.py L411–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L411-L418) `validate_expense_against_budget`; [general_ledger.py L210–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L210-L243) `<module>`

**Tests cited** `TestBudget.test_monthly_budget_against_main_cost_center`

---

<a id="e-acc-budget-111"></a>

### E-ACC-BUDGET-111 · Recheck saved entries

`integration` · trigger `called-by:make_gl_entries` · applies to Budget, GL Entry · confidence high

After ledger submission outside a repost, exclude Period Closing Voucher and require either a noncancelled row or Journal Entry. Call the per-entry check with original arguments and no explicit expense. The controller switch does not suppress this check and a cancelled journal can reach it.

**Conditions**

- After ledger submission outside a repost, exclude Period Closing Voucher and require either a noncancelled row or Journal Entry.

**Evidence** [budget.py L411–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L411-L418) `validate_expense_against_budget`; [general_ledger.py L462–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L462-L480) `<module>`

**Tests cited** `TestBudget.test_monthly_budget_on_cancellation1`, `TestBudget.test_monthly_budget_on_cancellation2`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-112"></a>

### E-ACC-BUDGET-112 · Skip irrelevant legacy checks

`state` · trigger `called-by:validate_expense_against_budget` · applies to Budget · confidence high

Return when the cached budget count is zero or floating credit exceeds floating debit. Equal amounts continue. Fill missing fiscal year using posting date and company. Independently determine the posting day's fiscal year and read its cached start and end. Continue only if a submitted company budget overlaps those days inclusively by linked fiscal year dates, searching for at most one name.

**Conditions**

- Return when the cached budget count is zero or floating credit exceeds floating debit. Equal amounts continue.

**Evidence** [budget.py L411–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L411-L441) `validate_expense_against_budget`; [budget.py L940–947](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L940-L947) `get_fiscal_year_date_range`

**Tests cited** `TestBudget.test_monthly_budget_on_cancellation1`, `TestBudget.test_monthly_budget_on_cancellation2`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-113"></a>

### E-ACC-BUDGET-113 · Resolve fiscal year

`defaulting` · trigger `called-by:validate_expense_against_budget` · applies to Budget · confidence high

For dated budget lookups, select the first active year containing the date inclusively. Cache active years by company, newest start first. When company is supplied, include unrestricted years and years linked to that company, prioritizing linked ones. Without selectors return the first available record. The batch lookup omits company.

**Conditions**

- For dated budget lookups, select the first active year containing the date inclusively.

**Refused when**

- A dated lookup without an active match reports the date and company when supplied and raises a fiscal year error.

**Evidence** [budget.py L420–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L420-L425) `validate_expense_against_budget`; [budget_controller.py L33–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L33-L36) `BudgetValidation.__init__`; [utils.py L66–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L66-L170) `<module>`

---

<a id="e-acc-budget-114"></a>

### E-ACC-BUDGET-114 · Resolve legacy account

`defaulting` · trigger `called-by:validate_expense_against_budget` · applies to Budget · confidence high

Once a submitted budget year has been found, the legacy check stores the company's budget exception role (`exception_budget_approver_role`) on the request flags. A missing `account` is filled from `expense_account`, and a missing `expense_account` from `account`. When either the account or the cost center is missing and there is an item code, both cost center and account are replaced by the item defaults of [E-ACC-BUDGET-115](/kb/rules/e-acc-budget-1/#e-acc-budget-115), even the one that was already present, and possibly by an empty value. The check stops when no account remains. `expense_account`, which the purchase commitment queries use, is not refreshed after that replacement.

**Conditions**

- For a supplied company, cache its budget exception role on the request flags.

**Edge cases**

- The exception role flag stays set on the request for later comparisons.

**Evidence** [budget.py L443–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L443-L458) `validate_expense_against_budget`

---

<a id="e-acc-budget-115"></a>

### E-ACC-BUDGET-115 · Find purchase defaults

`defaulting` · trigger `called-by:get_item_details` · applies to Budget · confidence high

Without company return two missing values. Otherwise read buying cost center and expense account from Item Default by item parent and company when an item exists. Fill only gaps from Item Default by item group parent and company, then company cost center and default expense account. Stop as soon as both are present and return partial results if necessary.

**Conditions**

- Without company return two missing values.

**Evidence** [budget.py L896–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L896-L924) `get_item_details`; [budget.py L927–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L927-L937) `get_expense_cost_center`

---

<a id="e-acc-budget-116"></a>

### E-ACC-BUDGET-116 · Match expense dimensions

`validation` · trigger `called-by:validate_expense_against_budget` · applies to Budget · confidence high

For project, cost center and each enabled cached accounting dimension, proceed only with a populated value and an Expense-root account. Set the dimension field and document type. For tree types match the chosen node and ancestors whose nested-set bounds contain it, setting the tree flag. Otherwise clear the flag and require exact equality.

**Conditions**

- For project, cost center and each enabled cached accounting dimension, proceed only with a populated value and an Expense-root account.

**Evidence** [budget.py L460–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L460-L492) `validate_expense_against_budget`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `<module>`

**Tests cited** `TestBudget.test_monthly_budget_against_group_cost_center`, `TestBudget.test_monthly_budget_against_parent_group_cost_center`

---

<a id="e-acc-budget-117"></a>

### E-ACC-BUDGET-117 · Select legacy limits

`validation` · trigger `called-by:validate_expense_against_budget` · applies to Budget · confidence high

For each matching dimension, take every submitted budget for that company and account whose stored interval includes the supplied posting date. Apply the dimension predicate and retrieve amounts, years, dates, individual actions and applicability flags with null flags treated as zero. Pass nonempty results for checking without ordering, a row cap or cumulative configuration.

**Conditions**

- For each matching dimension, take every submitted budget for that company and account whose stored interval includes the supplied posting date.

**Evidence** [budget.py L493–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L493-L526) `validate_expense_against_budget`

---

<a id="e-acc-budget-118"></a>

### E-ACC-BUDGET-118 · Select legacy actions

`defaulting` · trigger `called-by:get_actions` · applies to Budget · confidence high

Start with the annual and accumulated monthly actual expense actions. Replace both with request actions for an enabled Material Request or with order actions for an enabled Purchase Order. Otherwise retain both defaults even when the corresponding purchasing switch is off.

**Conditions**

- Start with the annual and accumulated monthly actual expense actions.

**Evidence** [budget.py L733–745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L733-L745) `get_actions`

**Tests cited** `TestBudget.test_monthly_budget_crossed_ignore`, `TestBudget.test_monthly_budget_crossed_for_mr`, `TestBudget.test_monthly_budget_crossed_for_po`

---

<a id="e-acc-budget-119"></a>

### E-ACC-BUDGET-119 · Run legacy comparisons

`automation` · trigger `called-by:validate_budget_records` · applies to Budget · confidence high

First claim every returned budget with Stop in either selected action, then process only nonzero floating limits. Copy request and order switches, years and boundaries to the shared parameters. Compare the full budget for annual Stop or Warn, then fetch accumulated allocation and set the posting month's last day for monthly Stop or Warn. Other actions skip their comparisons. The comparison parameters are one shared set: once a monthly check has set `month_end_date`, it is not cleared, so later annual comparisons in the same run, for further budgets or dimensions, count actual spending only up to that month end.

**Conditions**

- First claim every returned budget with Stop in either selected action, then process only nonzero floating limits.

**Edge cases**

- An annual check that runs after a monthly check ignores actual entries dated after the posting month.

**Porting notes**

- The month cutoff is not removed before subsequent annual checks.

**Evidence** [budget.py L529–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L529-L567) `validate_budget_records`; [budget.py L832–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L832-L832) `get_actual_expense`

**Tests cited** `TestBudget.test_concurrent_purchase_orders_respect_stop_budget_legacy_controller`, `TestBudget.test_warn_only_budget_is_not_claimed`

---

<a id="e-acc-budget-120"></a>

### E-ACC-BUDGET-120 · Serialize commitments

`state` · trigger `called-by:claim_budgets` · applies to Budget · confidence high

An empty claim list returns immediately. Deduplicate names and read versions twice in name order, first from the snapshot and then under update locks. Compare every snapshot name to the locked version. On success bulk increment every locked version without changing modification timestamps.

**Conditions**

- An empty claim list returns immediately.

**Refused when**

- A changed version raises a retryable deadlock and job retry error identifying affected budgets and requesting retry.

**Porting notes**

- The error declares HTTP status 508. Preserve transaction isolation and lock ordering through downstream writes.

**Evidence** [budget.py L570–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L570-L591) `claim_budgets`; [budget.py L29–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L29-L31) `<module>`

**Tests cited** `TestBudget.test_concurrent_purchase_orders_respect_stop_budget`, `TestBudget.test_concurrent_purchase_orders_respect_stop_budget_legacy_controller`, `TestBudget.test_warn_only_budget_is_not_claimed`

---

<a id="e-acc-budget-121"></a>

### E-ACC-BUDGET-121 · Determine legacy exposure

`calculation` · trigger `called-by:compare_expense_with_budget` · applies to Budget · confidence high

Always recompute actual spending and reset both commitment totals to zero. When the explicit amount is zero or missing, fetch both outstanding sums. An enabled Material Request adds both to actual spending, an enabled Purchase Order adds orders alone, and other types retain the supplied amount. A nonzero explicit amount bypasses both queries.

**Conditions**

- Always recompute actual spending and reset both commitment totals to zero.

**Edge cases**

- When an explicit non-zero amount is passed, the requested and ordered totals shown in the message stay zero.
- With a Material Request or Purchase Order whose budget does not have the matching switch on, the queries run but nothing is added to actual spending.

**Formula**

Total exposure = actual expense + selected increment.

**Evidence** [budget.py L601–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L601-L615) `compare_expense_with_budget`

**Tests cited** `TestBudget.test_budget_includes_other_items`, `TestBudget.test_monthly_budget_crossed_for_po_in_foreign_currency_legacy_controller`

---

<a id="e-acc-budget-122"></a>

### E-ACC-BUDGET-122 · Enforce legacy excess

`validation` · trigger `called-by:compare_expense_with_budget` · applies to Budget · confidence high

Only a positive difference after system rounding to Budget amount precision triggers action. If actual alone exceeds the limit, report actual minus limit as already spent in excess. Otherwise report projected total minus limit. Include horizon, account, dimension, company-currency amounts and expense breakdown. Membership in the configured exception role changes the action to Warn. Nonblocking cases display an orange notice.

**Conditions**

- Only a positive difference after system rounding to Budget amount precision triggers action.

**Refused when**

- Stop without an exception refuses the transaction with the calculated overrun and breakdown.

**Edge cases**

- Once actual spending alone exceeds the limit, every checked transaction is stopped or warned, even one that adds nothing to the total.
- A difference that rounds to zero or below at the amount precision does nothing.

**Evidence** [budget.py L617–645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L617-L645) `compare_expense_with_budget`

**Tests cited** `TestBudget.test_monthly_budget_crossed_stop1`, `TestBudget.test_exception_approver_role`, `TestBudget.test_yearly_budget_crossed_stop1`

---

<a id="e-acc-budget-123"></a>

### E-ACC-BUDGET-123 · Explain exposure

`report` · trigger `called-by:get_expense_breakup` · applies to Budget · confidence high

The overrun message ends with a breakdown of three figures, each linked to a report restricted to the matched budget's dimension value, the account and the company, over the period from the start of `from_fiscal_year` to the end of `to_fiscal_year`, even for a monthly breach. Actual expenses link to General Ledger without cancelled rows. Material requests link to submitted Material Request records of type Purchase, not Stopped, less than 100 percent ordered (`per_ordered`), filtered by `schedule_date`. Unbilled orders link to submitted Purchase Order records, not Closed, less than 100 percent billed (`per_billed`), filtered by `transaction_date`. The two latter links open Report Builder. Amounts are those already computed, formatted in the company currency passed in.

**Conditions**

- Overrun messages include three report links sharing budget dimension value, account and company.

**Evidence** [budget.py L648–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L648-L730) `get_expense_breakup`

---

<a id="e-acc-budget-124"></a>

### E-ACC-BUDGET-124 · Value pending legacy requests

`calculation` · trigger `called-by:get_requested_amount` · applies to Budget · confidence high

Join request items to submitted Purchase requests other than Stopped, requiring stock quantity above ordered quantity and matching expense account. Apply exact dimension equality when both field and value exist. Filter parent schedule dates inclusively across the linked budget years. The shared condition builder uses transaction date for other document types. Sum unrounded row values and return zero for null or empty results. Each open line is valued as `stock_qty` minus `ordered_qty`, times `rate`, divided by `conversion_factor`, so the result is in the request rate currency with no exchange conversion.

**Conditions**

- Join request items to submitted Purchase requests other than Stopped, requiring stock quantity above ordered quantity and matching expense account.

**Edge cases**

- The dimension filter uses the transaction's own dimension value, so requests booked on other nodes under a group budget are not counted.

**Porting notes**

- No explicit company predicate or zero divisor guard is present.

**Formula**

Requested = sum((stock_qty - ordered_qty) × rate / conversion_factor)

**Evidence** [budget.py L748–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L748-L772) `get_requested_amount`; [budget.py L810–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L810-L824) `get_other_condition`

**Tests cited** `TestBudget.test_budget_ignores_over_ordered_requests`, `TestBudget.test_budget_counts_requested_amount_in_purchase_uom`, `TestBudget.test_budget_allows_request_equal_to_budget_with_fractional_uom`

---
