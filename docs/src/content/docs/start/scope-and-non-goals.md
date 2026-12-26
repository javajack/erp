---
title: "Scope and non-goals"
description: "What the platform covers, what it leaves to other systems, and where the boundary runs."
sidebar:
  order: 2
---

## In scope

| Area | Included |
|---|---|
| Books | Chart of accounts, journals, ledgers, open items, dimensions, multiple books, period close, year-end |
| Money in | Quotes to invoices, credit and debit notes, receipts, payment links and QR, reminders, advances, deferred and milestone revenue schedules |
| Money out | Supplier bills, expense claims, payment proposals and release, advances, small-supplier payment tracking |
| Cash | Bank and cash accounts, statement import and feeds, reconciliation, clearing accounts for cards, wallets, gateways and marketplaces, cash forecast |
| Assets and capital | Fixed-asset register and depreciation, loans, owner and partner capital, share capital |
| Tax and law | GST documents, registration and returns preparation; withholding and collection at source; entity-law formats and registers that depend on the books; compliance calendar |
| People, money side | Booking of payroll registers, statutory payables, employee advances and claims |
| Structure | Several branches, registrations and legal entities; inter-branch and inter-company; consolidation; franchise networks; practice access for chartered accountants |
| Insight | Statements, ageing, tax reports, branch and dimension reporting, budgets, plain-language answers with proof |
| Platform | API, events, MCP server, agents with policy, rule packs, extensibility, migration, security |

## Out of scope, by design

| Area | Why | How it connects |
|---|---|---|
| Inventory quantities, warehouses, batches | Different for every industry | Stock valuation and movement **values** arrive through a feed; reconciled to control accounts |
| Manufacturing: bills of material, routing, production orders | Same | Work-in-progress and cost values by feed |
| Point of sale, restaurant, hotel, pharmacy, clinic, school systems | Same | Daily sales summaries, tender totals and settlements by feed |
| Payroll calculation and HR | A specialist product in its own right | Payroll register by feed; statutory payroll computation is a later optional pack |
| CRM, e-commerce storefronts, logistics | Not finance | Orders or invoices by API |
| Statutory audit, tax advice, return filing as a professional service | Outside the platform’s professional services scope | Auditor and CA workspaces, exports, review and sign-off |
| Lending, payments licence, insurance | Partner-only services. Check licensing by activity (payment aggregators `12-027`) | Partner integrations |

A light **billing item** catalogue (name, tax code, price, unit) is in scope because invoices need it. It holds no stock quantities.

## The boundary rule

> If it answers "how much money, owed by whom, under which law, in which entity", it is inside. If it answers "how many, where, made how, sold at which counter", it is outside and sends its values in.

~~~mermaid
flowchart LR
  subgraph Outside[Operational systems]
    POS[Point of sale]
    INV[Inventory and production]
    HMS[Hotel or clinic system]
    PAY[Payroll]
    MKT[Marketplaces and gateways]
  end
  subgraph Inside[Finance core]
    FD[Feed intake:<br/>validate, map, reconcile]
    K[Kernel]
  end
  POS -- daily sales and tenders --> FD
  INV -- stock values and cost of sales --> FD
  HMS -- night audit summary --> FD
  PAY -- payroll register --> FD
  MKT -- settlement statements --> FD
  FD --> K
  K -- tax codes, parties, payment status --> Outside
~~~

## Who it is for

| Segment | Typical shape | Served from |
|---|---|---|
| Micro business | One owner, one place, often below registration thresholds | Simple mode; phase 1 |
| Small trader or service firm | One entity, one registration, an accountant, a CA | Phase 1 and 2 |
| Growing business | Several branches or states, several registrations, a finance team | Phase 3 |
| Chain or group | Many outlets, several companies, franchisees | Phase 3 and 4 |
| CA and accounting practices | Hundreds of client books | Practice workspace from phase 1 |
| Vertical software makers | Need a compliant ledger behind their product | API and MCP from phase 1 |

## Geography and time

India first: rules as in force on 26 December 2026, with announced 2027 changes marked. The kernel is country-neutral; everything Indian is in the India pack, so another country is another pack, not a fork.

## Domains specified separately

The table above keeps inventory, manufacturing, payroll and HR outside the **finance core**: the core receives their values through feeds. That boundary still holds.

Since this page was written, those domains have been specified in their own right, from a rule-by-rule reading of mature open-source ERP code. They are separate modules that sit beside the finance core and post to it through the same posting interface as any other feed.

| Domain | Where it is specified |
|---|---|
| Items, stock ledger, valuation, serial and batch tracking | [Domain specifications](/domain-specs/) |
| Stock documents, planning, subcontracting | [Domain specifications](/domain-specs/) |
| Selling and buying cycles | [Domain specifications](/domain-specs/) |
| Manufacturing | [Domain specifications](/domain-specs/) |
| Leave, attendance, claims, employee lifecycle | [Domain specifications](/domain-specs/) |
| Payroll and income tax on salary | [Domain specifications](/domain-specs/) |
| GST on transactions, e-invoice, e-way bill and returns, as implemented in code | [Domain specifications](/domain-specs/) |

The behaviour behind those pages is recorded in the [source knowledge base](/kb/).
