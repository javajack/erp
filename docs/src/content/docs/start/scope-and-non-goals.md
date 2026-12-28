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
| Money in | Quotations and proformas with no accounting effect, invoices entered directly or raised from a trade module order or an external quote [review S5-59], credit and debit notes, receipts, payment links and QR, reminders, advances, deferred and milestone revenue schedules |
| Money out | Supplier bills, expense claims, payment proposals and release, advances, small-supplier payment tracking |
| Cash | Bank and cash accounts, statement import and feeds, reconciliation, clearing accounts for cards, wallets, gateways and marketplaces, cash forecast |
| Assets and capital | Asset balances and depreciation journals from the optional register or an external source [review S5-59], loans, owner and partner capital, share capital |
| Tax and law | GST documents, registration and returns preparation; withholding and collection at source; entity-law formats and registers that depend on the books; compliance calendar |
| People | Payroll registers, statutory payables, employee advances and claims in the core; HR and payroll calculation in a module |
| Structure | Several branches, registrations and legal entities; inter-branch and inter-company; consolidation; franchise networks; practice access for chartered accountants |
| Operations | Stock, trade, counter sales, production, assets and projects through the modules below |
| Insight | Statements, ageing, tax reports, branch and dimension reporting, budgets, plain-language answers with proof |
| Platform | API, events, MCP server, agents with policy, rule packs, extensibility, migration, security |

### First-party modules

These are optional, enabled per legal entity, and built on the same kernel as the books. [How modules attach to the kernel](/modules/module-contract/) sets the rules.

| Module | Covers |
|---|---|
| [Inventory](/modules/inventory/) | Items, locations, stock movements and counts, batches, serial numbers, valuation |
| [Selling and buying](/modules/trade/) | Quotations, orders, delivery and receipt, returns, pricing |
| [Point of sale](/modules/point-of-sale/) | Counter billing, shifts, tenders, offline sales |
| [Manufacturing](/modules/manufacturing/) | Bills of material, production, work in progress, job work |
| [Payroll and HR](/modules/payroll-and-hr/) | Employee records, leave and attendance, claims, payroll calculation with statutory rule packs |
| [Fixed assets and projects](/modules/assets-and-projects/) | Asset life cycle and depreciation, project costing and billing. Fixed assets and projects are two separate switches [decision AST-5] |
| [Sector packs](/sectors/) | [pack] Settings, labels, templates, file maps and reports on [shared operations](/product/layer-map/) |

A business that keeps an outside system for any of these sends its values through a [feed](/core/external-subledgers/) instead. For one value stream of one entity, at one branch, in one period, only one of the two is the source. The source may differ by branch; one source for the whole entity is the default. [decision MC-4]

[review S5-59] Give each entity, branch and value stream a dated source with explicit cut-over and retained origin ids. Switch at a period boundary by default. A mid-period change asks for a reason and shows the last included events, remaining balances and handover differences. Reserve non-overlapping coverage atomically. Detail for a posted summary supplies evidence only. Send late corrections through the original lineage and bridge the difference once. The billing catalogue can carry quantities on invoices without maintaining stock.

## Out of scope, by design

| Area | Why | How it connects |
|---|---|---|
| CRM beyond the customer master | Not books or operations of record | Parties, quotations or orders by API |
| E-commerce storefronts | A customer-facing sales channel | Orders by API; settlement statements by feed |
| Logistics execution: routing, fleet, and for now carrier shipments and delivery trips | A specialist operation. Transporter and vehicle details are free fields on the dispatch; trips and carriers can be added later [decision INV-6] | Documents and movement facts by API |
| Hospital, hotel and school operational systems beyond what a [sector pack](/sectors/) specifies | Clinical, lodging and academic operations are their own products | Summaries, tender totals and settlements by feed |
| Professional services: statutory audit, tax advice, return filing as a service | Outside the platform's professional services scope | Auditor and CA workspaces, exports, review and sign-off |
| Lending, payments licence, insurance | Partner-only services. Check licensing by activity (payment aggregators `12-027`) | Partner integrations |

A light **billing item** catalogue (name, tax code, price, unit) is in the core because invoices need it. On its own it holds no stock quantities. When the inventory module is enabled it is the finance face of the same item master.

## The boundary rule

> What the business owns, owes, earns, buys, sells, makes and pays its people is recorded inside: in the core or in a first-party module. A specialist operation around those records stays outside and sends business events or values in.

~~~mermaid
flowchart LR
  subgraph Outside["Outside systems"]
    OPS["Hotel, clinic or school system"]
    WEB["Web store and marketplaces"]
    PG["Banks and payment gateways"]
    OWN["Own stock, till or payroll system, if kept"]
  end
  subgraph Inside["The product"]
    SEC["Sector packs"]
    MOD["First-party modules"]
    FD["Feed intake: validate, map, reconcile"]
    CORE["Core and kernel: posting engine, general ledger, stock ledger"]
  end
  OPS -->|"summaries"| FD
  WEB -->|"orders and settlements"| FD
  PG -->|"statements"| FD
  OWN -->|"values"| FD
  SEC --> MOD
  MOD -->|"business events"| CORE
  FD -->|"business events"| CORE
  CORE -->|"tax codes, parties, payment status"| Outside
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

[review S5-60] India first. Select dated law by event. Distinguish proposals, notified future changes and current rules. See [verification work](/roadmap/verify-before-build/) for limits. The kernel is country-neutral; everything Indian is in the India pack, so another country is another pack, not a fork.

## Domains and modules

The behaviour of items, stock, selling and buying, manufacturing, HR, payroll and GST as implemented in code is set out in the [domain specifications](/domain-specs/), written from a rule-by-rule reading of mature open-source ERP code. The evidence behind them is in the [source knowledge base](/kb/). The module pages say how that behaviour attaches to this kernel, and where it is changed.

## Open questions from review

[review S5-60] Which activities in audit, advice, filing, financing and insurance may each proposed partner perform? Verify separately before advertising a service.
