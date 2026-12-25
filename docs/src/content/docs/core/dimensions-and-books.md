---
title: "Dimensions and books"
description: "Analysis dimensions on every ledger line, and layers that let one ledger serve statutory, tax and management views."
sidebar:
  order: 6
---

## Dimensions

A dimension is a named list of values that can tag a ledger line. Dimensions answer "for what?" where the account answers "what?".

| Built-in dimension | Typical values | Notes |
|---|---|---|
| Branch | Stores, properties, plants, offices | Also an organisational unit; see [Organisation model](/core/organisation-model/) |
| Department or cost centre | Rooms, food and beverage, sales, administration | Hierarchical |
| Project or job | Client engagements, construction sites, product lines | Has start and end dates and budget |
| Party | Customers, suppliers, employees | Mandatory on control accounts |
| Tax registration | GSTINs, TANs | Mandatory on tax accounts |

Tenants add **custom dimensions**: brand, channel (walk-in, aggregator, online), vehicle, doctor, fund, grant, funding round. A custom dimension has a name, a value list or hierarchy, validity dates per value, and rules for when it is required.

### Rules for dimensions

| Rule type | Example |
|---|---|
| Required-by-account | Every expense account requires a department |
| Allowed combinations | Department "kitchen" is valid only for restaurant branches |
| Defaulting | Lines from user Priya default to department "sales"; lines for supplier X default to project Y |
| Derivation | Region is derived from branch; no entry needed |
| Split | One line may be split across values by percentage or amount (for example, rent 60% store, 40% warehouse) |
| Closing | A project closed on a date accepts no later lines |

These are decision tables in the rules engine, so they are effective-dated and explainable like every other rule.

### Cost allocation

Shared costs are spread by **allocation rules**: source (accounts and dimensions), basis (fixed percentages, revenue, headcount, floor area, a statistical account), targets, and frequency. A run produces a journal in the management layer or the statutory layer as chosen, and can be reversed and rerun.

### Why dimensions instead of more accounts

A chart of accounts that encodes branch and department in the account code multiplies with every new store. With dimensions the chart stays small and stable, reports pivot freely, and a new branch needs no new accounts except those that are truly separate (its cash and bank).

## Layers: one ledger, several views

Businesses keep more than one version of the truth for legitimate reasons: company law and tax law compute depreciation differently; owners want management adjustments that auditors do not; groups need eliminations. Each journal therefore belongs to a **layer**.

| Layer | Holds | Example entries |
|---|---|---|
| Statutory | The books of account | All ordinary transactions |
| Tax | Differences required by income-tax law | Tax depreciation versus book depreciation, disallowances |
| Management | Owner or investor view adjustments | Notional rent, owner salary normalisation, accruals not yet booked statutorily |
| Elimination | Group-level removal of internal balances | Inter-company sales and payables |

A report chooses layers:

| Report | Layers |
|---|---|
| Statutory financial statements | Statutory |
| Computation of taxable income | Statutory + Tax |
| Management accounts | Statutory + Management |
| Consolidated statements | Statutory of each entity + Elimination |

Layers avoid duplicate ledgers and keep every adjustment visible as its own journal with its own author and reason.

## Basis of accounting

The ledger is accrual. A **cash-basis view** is derived for entities that report or pay tax on cash basis: revenue and expense are recognised in the view when their open items are settled. No second set of entries is kept.

## Currencies

| Amount on a line | Purpose |
|---|---|
| Transaction currency | What the document says |
| Functional currency | The entity's books |
| Group reporting currency | Computed at consolidation from functional amounts and translation rates |

Rates come from a rate table with types (bank, customs-notified, month-end, custom) and dates. Realised differences post when an open item settles; unrealised differences post at period end by a revaluation run and can reverse on the first day of the next period by configured policy.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| DIM-01 | Built-in and custom dimensions on every ledger line | P0 |
| DIM-02 | Required, allowed-combination, default, derivation and split rules as decision tables | P0 |
| DIM-03 | Allocation rules with reversible runs | P1 |
| DIM-04 | Layers for statutory, tax, management and elimination entries; reports select layers | P0 |
| DIM-05 | Derived cash-basis view | P1 |
| DIM-06 | Transaction, functional and group currency amounts; rate types; revaluation run | P1 |
