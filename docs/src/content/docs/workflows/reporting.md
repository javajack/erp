---
title: "Reporting"
description: "Statutory statements, registers, management reports and the semantic layer that lets people and agents ask questions safely."
sidebar:
  order: 9
---

Reports are views over the ledger, open items and stored tax lines. Nothing is recomputed from scratch in a report, so the same question always gives the same number.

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
| Assets and loans | Asset register, depreciation schedule per layer, loan schedule and covenant tests |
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
| Statutory layouts | Shipped and updated by country packs |
| Custom reports | Built in a designer or described in words and saved as a definition |

## Semantic layer

People and agents should ask "what was gross margin by store last quarter?" without knowing table names. The platform exposes a **semantic model**:

| Element | Examples |
|---|---|
| Measures | Revenue, cost of goods sold, gross margin, operating expenses, EBITDA, receivables, payables, cash, input credit available |
| Dimensions | Time, entity, branch, department, project, party, account group, tax registration, custom dimensions |
| Definitions | Each measure is defined once in terms of account role tags and layers, with a plain-language description |
| Guardrails | Row-level access by entity and branch scope; a measure cannot be computed across scopes the caller cannot see |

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
