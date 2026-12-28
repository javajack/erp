---
title: "Reporting"
description: "Statutory statements, registers, management reports and the semantic layer that lets people and agents ask questions safely."
sidebar:
  order: 9
---

[core] Finance workflow. Operational inputs follow the [module contract](/modules/module-contract/) or the assigned feed.

Reports are views over the ledger, open items and stored tax lines. Nothing is recomputed from scratch in a report, so the same question always gives the same number.

The exact layouts of the accounting reports are specified separately: [financial statements by entity type](/reports/financial-statements/) (trial balance, balance sheet, profit and loss, cash flow, in statutory and customary Indian formats) and [books, registers, outstanding and ageing](/reports/books-and-registers/).

## Report families

| Family | Reports |
|---|---|
| Books | Day book, journal register, ledger of an account, cash book, bank book, sales and purchase registers, debit and credit note registers, voucher list by type |
| Financial statements | Trial balance, balance sheet, profit and loss, cash-flow statement, statement of changes in equity, notes and schedules in the statutory format for the entity type |
| Receivables and payables | Outstanding bill-wise, ageing, party statement, collections and payments forecast, credit-limit status, overdue interest, small-enterprise payables ageing |
| Tax | Return-ready summaries, tax ledger by registration, input-credit register with eligibility and supplier-compliance state, withholding register by category and party, tax-credit statement reconciliation |
| Banking | Reconciliation statement, clearing-account status, cash position, cheque registers |
| Dimensions | Profit and loss by branch, department, project or any dimension; side-by-side and trend; contribution after allocations |
| Group | Consolidated statements with eliminations, inter-company matrix, minority interest |
| Assets and loans | Asset register and depreciation schedule per layer, from the [assets module](/modules/assets-and-projects/) or an outside register [decision OPUS-13]; loan schedule and covenant tests |
| Management | Key ratios, margins, working-capital days, burn and runway, budget versus actual, flash daily summary |
| Audit and control | Audit trail, back-dated entries, manual journals, period-reopen log, user and agent activity, changes to masters |

## One report engine

Every report is defined, not coded:

~~~yaml
report: profit_and_loss
rows: account_tree(mapping: statutory_statement, section: pnl)
columns: [period(current), period(previous), variance]
measures: [net_movement]
filters: { entity: param, layers: [statutory], branch: optional, dimensions: optional }
drill: journal_lines
~~~

| Capability | Detail |
|---|---|
| Any hierarchy on rows or columns | Account tree, statutory mapping, branch tree, alternate hierarchies, any dimension |
| Comparisons | Periods, budget, scenario, other entity or branch |
| Layers | Statutory, tax, management, elimination chosen per report |
| As-known-on | Any past recorded-time for audit |
| Drill-down | Figure to lines to document to evidence, and across document links |
| Formats | Screen, PDF, spreadsheet with live formulas preserved where useful, JSON through API |
| Scheduling | E-mail or message on a schedule; alert when a threshold is crossed |
| Statutory layouts | Shipped and updated by country packs. A pack update adds a new effective-dated version of a layout and never overwrites a tenant's copy or override. [gap GP-B-011] |
| Custom reports | Built in a designer or described in words and saved as a definition |

### Definition grammar

A definition uses these keys. A key it does not use is left out. [decision OPUS-8]

| Key | Meaning |
|---|---|
| `report` | Stable name of the definition |
| `parameters` | Choices the reader makes, such as side or view, with the values allowed |
| `rows` | The row source: what one row stands for. `a \| b` offers a choice; `a + b` puts two sources in one list |
| `scope` | Which records a row source takes in. One value applies to the whole report. A map from the values of a parameter to scope values, such as `{ watch_list: ..., schedule_iii: ... }`, applies the scope of the value chosen, so each view of one report states its own population |
| `columns`, `measures` | What is shown for a row, and what may be totalled |
| `filters` | How the reader narrows the scope. A filter only removes rows and never adds any |
| `options` | Display and grouping choices that do not change which records are in scope |
| `checks` | Ties the report tests and shows |
| `drill` | Where a click on a figure leads |

The order is scope first, then the reader's access, then filters. Every printed or exported report names its scope value.

| Row source | One row is | Source |
|---|---|---|
| `supplier_transactions_by_view` | For the watch list and the disclosures, one accepted supplier bill or instalment, with its settlements, whether paid or open at the as-on date. For the Schedule III view, one open trade payable balance slice | Payable open items, their settlement records, acceptance evidence and the supplier's dated enterprise status |
| `document_tax_bases_with_component_totals` | One document line and tax treatment, carrying the taxable base once and each tax component as its own column. Views such as rate or HSN sum these rows. The base is never repeated for a second component | Stored tax lines and their document lines |

| Scope value | Takes in |
|---|---|
| `eligible_paid_and_open` | Bills from suppliers whose recorded status on the transaction date makes the small-supplier rules apply, both still open and already paid by the as-on date, because interest on a bill paid late stays reportable after payment |
| `all_trade_balances` | Every open trade payable of the entity at the as-on date, whatever the supplier's status. The statutory rows then split them between small suppliers and others |

A definition that names an unknown row source or scope value, or that leaves a value of a scoped parameter without a scope, is saved as a draft with the error shown. It is never run on a guessed population. [decision OPUS-8]

## Semantic layer

People and agents should ask "what was gross margin by store last quarter?" without knowing table names. The platform exposes a **semantic model**:

| Element | Examples |
|---|---|
| Measures | Revenue, cost of goods sold, gross margin, operating expenses, EBITDA, receivables, payables, cash, input credit available |
| Dimensions | Time, entity, branch, department, project, party, account group, tax registration, custom dimensions |
| Definitions | Each measure is defined once in terms of account role tags and layers, with a plain-language description |
| Guardrails | Row-level access by entity and branch scope; a measure cannot be computed across scopes the caller cannot see. The same holds for every report: where the caller's scope does not cover all that it asks for, it is refused or labelled as limited to the named scope, and never shows a partial total without saying so. [gap GP-B-012] |

A natural-language question is translated to a semantic query, never to free-form SQL. The answer carries the definition used, the filters applied and links to the underlying documents, so it can be checked.

## Owner's view

The owner of a small business wants a few numbers, daily, on a phone:

| Card | Content |
|---|---|
| Money | Bank and cash today; expected in and out this week |
| Sales | Today, month to date, versus last month and last year; by branch |
| To collect | Total, overdue, top five debtors |
| To pay | Due this week, statutory dues with dates |
| Profit | Month to date with the main movements explained in a sentence |
| Tax | Liability so far this period; input credit at risk |
| Attention | Items waiting for the owner's approval or answer |

## Compliance reporting

Return preparation is a reporting exercise with a statutory schema as the layout. Each return is defined in the country pack as a mapping from stored tax lines and ledger facts to form fields, versioned by tax period. See [Pack architecture](/compliance/pack-architecture/).

## Detailed rules

### Report definitions

- A report definition must support three kinds of line: lines that select accounts by their attributes, lines computed from other lines by their codes, and layout lines (blank, section break, column break). [gap GP-A-033] Account classifications used by definitions must be stable codes. [gap GP-A-033]
- Every line that selects accounts must state its measure (opening balance, closing balance, or movement as debits less credits) and its sign presentation. [gap GP-A-034]
- Save incomplete or imported definitions as distinct drafts (SWEEP-WF-28). Enforce data grants even on a preview. [review S3-51] Warn on a badly formed, duplicate or reserved line code, a missing measure or formula, a reference to an unknown line, a circular reference, or an invalid formula or account filter. [gap GP-A-035] A line code starts with a letter and holds only letters, digits and underscores. List every error. Offer the last working version or show unresolved cells and dependent totals as errors. Never execute untrusted formulas. [review S3-51] [gap GP-A-035]
- Report definitions are versioned and effective-dated; a change creates a new version. A report uses one version for all its columns: the one effective on the end date of its current period. [gap GP-C-030] Each issued statement must record the definition version it used, and as-known-on reporting must apply to definitions as well as entries. [gap GP-C-030]
- A custom function used by a report must be registered, read-only and run within the caller's scopes. An unregistered function is refused. [gap GP-A-039]

### Figures and periods

- Report arithmetic must use exact values, with one stated display rounding per line. [gap GP-C-026] Where rounded lines do not add to a rounded total, the report must reconcile them, with a total of the rounded lines or an explicit rounding line. [gap GP-C-026] A line that cannot be computed, division by zero included, must show an error, never zero. [gap GP-C-026]
- A total across periods must follow the line's measure: movements are summed, a closing balance takes the last period, an opening balance takes the first, and ratios are recomputed from their parts. [gap GP-C-027]
- A variance is current less comparison. Its percentage is that difference divided by the absolute comparison value, times 100 (two decimals by default). No percentage is shown when the comparison value is zero. [gap GP-C-028]
- A period cut short by the start or end of the report range must be labelled as partial. [gap GP-C-029] Opening balances taken from snapshots and from ledger lines must give identical results. [gap GP-C-029]
- A definition may hide helper lines, and lines whose values are all zero at display precision, without changing any total. It may also expand a line into its accounts. [gap GP-A-037]

### Statements

- A statement definition must be checked for coverage: every balance in scope is counted exactly once, or its account is listed as unmapped or double-mapped. An account split between two lines, such as current and non-current, is not double-mapped. [gap GP-A-036] A statutory report must show that list and must never drop an amount silently. [gap GP-A-036]
- By default, income and expense measures must leave out year-end [closing journals](/workflows/period-close/#year-end), while their transfer to equity is included. An option gives the post-closing view. [gap GP-A-038]

### Reproducing a report

[review S3-52] Return the definition, business range, record cut-off, source positions, currency, layers, scope, filters and mapping versions with a report ID. Pin drill, totals, export and stable keyset cursors to that snapshot. Display projection lag and offer a refresh as a new run. Compare a late posting before and after refresh. Isolate caches by tenant and effective permissions. Recheck rights on every page, delivery, link and evidence fetch. Invalidate a cursor on scope change. Escape formula-like source text in spreadsheets. Expose only trusted report formulas.

### Daily and month-end views

The owner's daily exception list is a [core] capability (REP-11). Every check that protects only the business itself, such as a void after payment, a till or stock count difference, a similar receipt photo, a payment request above the dues or a ticket never billed, is at level warn by default and appears here the same day with who, when, amount and any reason. Modules add their own events to it (for the counter, MOD-POS-R-024). The list never holds back a document. [decision OPUS-9] [decision OPUS-12]

[review S3-52] Give the owner a phone list of cash discrepancies, disputed deductions, overdue claims, missing proof, expiring credit and projected shortfalls with amount, age, owner and one next action. Open the same exception in the accountant's reconciliation queue. Compare quote, booked cost, unbilled commitments, estimate to complete and margin by job, site or route. Label provisional freight and labour. Reconcile allocated shares back to source. Export scoped customer, lender and funder evidence with missing items, revision and delivery history.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| REP-01 | Books, financial statements, receivable and payable, tax and banking report families | P0 |
| REP-02 | Declarative report definitions with hierarchies, comparisons, layers and drill-down | P0 |
| REP-03 | Statutory statement layouts by entity type from the country pack | P0 |
| REP-04 | Profit and loss and balance sheet by branch and by any dimension | P0 |
| REP-05 | As-known-on reporting | P1 |
| REP-06 | Semantic model with governed natural-language queries | P1 |
| REP-07 | Scheduled delivery and threshold alerts | P1 |
| REP-08 | Owner's daily view on mobile | P0 |
| REP-09 | Audit and control report family | P0 |
| REP-10 | Custom report designer | P2 |
| REP-12 | Definition grammar with declared row sources and a `scope` key, fixed or per parameter value, printed with the report [decision OPUS-8] | P0 |
| REP-11 | [core] Owner's daily exception list: overridden and unresolved checks of the day by person, place and device, with amount, age, reason if given, evidence and one next action, open to the accountant as the same item. Layer: core [decision OPUS-9] | P0 |
