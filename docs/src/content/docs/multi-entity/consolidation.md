---
title: "Consolidation"
description: "Combining entities into group statements: scope, eliminations, minority interest, currency translation and owner-level combined views."
sidebar:
  order: 3
---

Two different needs share the word:

| | Statutory consolidation | Combined (owner's) view |
|---|---|---|
| Who needs it | Companies with subsidiaries, associates or joint ventures where required, subject to relief (`05-005`, `12-009`) | Any owner with more than one business |
| Rules | Accounting standards govern full consolidation, equity method, eliminations and minority interest (`05-024`, `05-028`, `05-036`, `12-025`) | None: simple addition with internal dealings removed |
| Entities included | Test control, joint control and significant influence as applicable (`05-033` to `05-035`, `12-010`, `12-028`) | Whatever the owner chooses, including firms and proprietorships that are not legally a group |
| Output | Consolidated financial statements with notes | One profit and loss and one cash position across everything |

The platform does both from the same engine; the combined view is consolidation with the legal rules switched off.

## Consolidation run

~~~mermaid
flowchart LR
  S[Scope: entities, ownership % by date] --> A[Align: periods, charts, policies]
  A --> T[Translate foreign entities]
  T --> E[Eliminate internal balances and transactions]
  E --> M[Minority interest and equity-method share]
  M --> R[Consolidated trial balance and statements]
~~~

A run is a document: it has a period, a scope, a rule set and a result. It can be rerun, and each run's eliminations are journals in the **elimination layer** that reverse cleanly.

| Step | Detail |
|---|---|
| Scope | Group structure with dated ownership percentages; method per entity: full, proportionate, equity, or excluded with reason under the applicable standard (`05-028`, `12-010`, `12-025`) |
| Chart alignment | Entities on one shared chart need nothing. Entities on different charts map to a **group chart** through account role tags or an explicit mapping table |
| Period alignment | Different year-ends handled by interim closes; the gap allowed is a setting from the applicable standard |
| Policy alignment | Adjustment journals in the management or elimination layer where a subsidiary's policy differs |
| Translation | For non-integral foreign operations, assets and liabilities at closing rate, income and expenses at transaction-date rates or permitted approximations (`05-041`, `05-042`). Confirm the equity rate by framework. Post differences to the translation reserve |
| Elimination: balances | Inter-company receivables and payables, loans, by shared reference |
| Elimination: transactions | Inter-company sales and purchases, fees, interest, dividends |
| Elimination: unrealised profit | Profit in stock or assets bought within the group and still held; needs the stock value held from group suppliers, supplied by the [inventory module](/modules/inventory/) or the stock feed, or entered |
| Investment and equity | Parent's investment against the subsidiary's equity at acquisition; goodwill or capital reserve |
| Minority interest | Share of net assets and of profit for non-controlling holders |
| Equity method | Show the share of profit or loss of covered associates and joint ventures on one line (`12-011`, `12-025`) |

## Automatic eliminations

Because inter-company documents are mirrored with a shared reference, eliminations are generated, not hand-prepared. The run lists anything it could not pair so that a person resolves it before the result is final.

## Reporting on the result

| Report | Content |
|---|---|
| Consolidated statements | Balance sheet, profit and loss, cash flow, changes in equity |
| Consolidating worksheet | One column per entity, eliminations, and the total: the working paper auditors ask for |
| Segment view | By branch, business line or any dimension across the group |
| Drill-down | From a consolidated figure to the entity, then to its documents |
| Inter-company matrix | Before and after elimination |

## Practical shapes among small and mid-size groups

| Shape | What they usually need |
|---|---|
| Promoter with several firms and companies, no legal group | Combined view; inter-firm balances and loans tracked; related-party register |
| Holding company with operating subsidiaries | Statutory consolidation with eliminations and minority interest |
| Indian company with a foreign parent or subsidiary | Translation, inter-company loans and services, transfer-pricing support |
| Property-owning entity plus operating entity (hotels, hospitals, schools) | Rent and management fee between them; combined view for the owner |
| Franchisor with company-owned outlets in separate entities | Outlet-level profitability across entities; royalty elimination for owned outlets |

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| CON-01 | Group structure with dated ownership and consolidation method per entity | P1 |
| CON-02 | Combined view across any chosen entities with internal dealings removed | P1 |
| CON-03 | Group chart mapping through role tags or explicit table | P1 |
| CON-04 | Consolidation run as a rerunnable document writing elimination-layer journals | P1 |
| CON-05 | Automatic balance and transaction eliminations from shared references | P1 |
| CON-06 | Currency translation with translation reserve | P2 |
| CON-07 | Minority interest and equity-method computation | P2 |
| CON-08 | Consolidating worksheet and drill-down | P1 |
| CON-09 | Unrealised-profit elimination from inventory-module or stock-feed data | P2 |
