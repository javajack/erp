---
title: "Consolidation"
description: "Combining entities into group statements: scope, eliminations, minority interest, currency translation and owner-level combined views."
sidebar:
  order: 3
---

[core] Shared entity controls. [Module events](/modules/module-contract/) retain their original entity and branch.

Two different needs share the word:

| | Statutory consolidation | Combined (owner's) view |
|---|---|---|
| Who needs it | Companies with subsidiaries, associates or joint ventures where required, subject to relief (`05-005`, `12-009`) | Any owner with more than one business |
| Rules | Accounting standards govern full consolidation, equity method, eliminations and minority interest (`05-024`, `05-028`, `05-036`, `12-025`) | None: simple addition with internal dealings removed |
| Entities included | Test control, joint control and significant influence as applicable (`05-033` to `05-035`, `12-010`, `12-028`) | Whatever the owner chooses, including firms and proprietorships that are not legally a group |
| Output | Consolidated financial statements with notes | One profit and loss and one cash position across everything |

The platform does both from the same engine; label the owner view separately and show scope, currency and internal adjustments. The same access and balance protections apply. [review S1-117]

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

[review S1-116] Give each group a separate reporting book with its own reporting currency, sequence, calendar and access scope. It is the balancing owner of elimination journals, with member IDs as references. Keep these journals outside member statutory, bank and tax books. A run pins scope, effective intervals, method, ownership, per-entity committed cuts, mapping, rate and policy versions. Stage a balanced result and publish by expected prior revision. A retry returns that run. Replacement supersedes the prior result for the same view and period, preserving signed cuts. Read one elimination set per cut, never the sum of reruns.

| Step | Detail |
|---|---|
| Scope | Group structure with dated ownership percentages; method per entity: full, proportionate, equity, or excluded with reason under the applicable standard (`05-028`, `12-010`, `12-025`) |
| Chart alignment | Validate local extensions even for shared charts. Entities on different charts map to a **group chart** through account role tags or an explicit mapping table [review S1-117] |
| Period alignment | Different year-ends handled by interim closes; the gap allowed is a setting from the applicable standard |
| Policy alignment | Adjustment journals in the run's elimination layer where a subsidiary's policy differs [review S1-117] |
| Translation | For non-integral foreign operations, assets and liabilities at closing rate, income and expenses at transaction-date rates or permitted approximations (`05-041`, `05-042`). Confirm the equity rate by framework. Post differences to the translation reserve |
| Elimination: balances | Inter-company receivables and payables, loans, by shared reference |
| Elimination: transactions | Inter-company sales and purchases, fees, interest, dividends |
| Elimination: unrealised profit | Profit in stock or assets bought within the group and still held; needs the stock value held from group suppliers, supplied by the [inventory module](/modules/inventory/) or the stock feed, or entered |
| Investment and equity | Parent's investment against the subsidiary's equity at acquisition; goodwill or capital reserve |
| Minority interest | Share of net assets and of profit for non-controlling holders |
| Equity method | Show the share of profit or loss of covered associates and joint ventures on one line (`12-011`, `12-025`) |

[review S1-117] Resolve membership into disjoint date slices by control assessment. Use leaf contributions or the corresponding subgroup once. Flag overlapping paths, ownership cycles and unmapped balances. Show exceptions in a separate worksheet column. Use period-end scope for closing balances and include flows only during applicable intervals. Carry disposal, retained stake and ownership changes in a dated bridge.

Translate opening, movement and closing amounts separately. Carry historical equity lots and roll retained earnings from translated profit and distributions under the selected policy. Reconcile the translation reserve movement including the non-controlling share. Apply the [missing rate path](/core/dimensions-and-books/#finding-an-exchange-rate). Mark every output partial with missing members and provisional rates. Restrict drill-through to authorised evidence.

## Automatic eliminations

Because inter-company documents are mirrored with a shared reference, eliminations are generated, not hand-prepared. Ask for a reason on unmatched items. Show differences and evidence without an automatic balancing plug. [review S1-118]

[review S1-118] Match opposite shares by entity pair, document, line and currency before translation. Separate balance, turnover, cash flow, tax, timing and FX differences. Eliminate only matched amounts. For an internal sale of 100 at cost 80 with half held, debit sales 100, credit cost of sales 90 and inventory 10. Release the 10 to group profit as that lot sells externally. Roll prior eliminations through opening equity once. For transferred assets unwind excess depreciation over remaining use. Review related deferred tax and preserve external taxes.

## Reporting on the result

| Report | Content |
|---|---|
| Consolidated statements | Balance sheet, profit and loss, cash flow, changes in equity |
| Consolidating worksheet | One column per entity, eliminations, and the total: the working paper auditors ask for |
| Segment view | By branch, business line or any dimension across the group |
| Drill-down | From a consolidated figure to the entity, then to its documents |
| Inter-company matrix | Before and after elimination |

[review S1-119] For full consolidation bring in the whole controlled entity for its applicable interval. Bridge acquisition consideration, earlier interests, non-controlling interest and measured identifiable net assets to the framework-specific acquisition difference. Reconcile opening non-controlling interest plus its shares of adjusted profit and other comprehensive income, less distributions, plus ownership changes to closing. For a simple 80% holding and adjusted profit 50, allocate 40 and 10. Attribute internal profit adjustments to the selling side before sharing.

For equity treatment roll investment cost or opening carrying amount through the applicable share of adjusted post-acquisition results, other comprehensive income, dividends, impairment and unrecognised loss tracking. Exclude that investee's underlying lines from full addition. Test the worksheet against the translated trial balances and reconcile cash flow to opening and closing cash.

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

## Open questions from review

[review S1-119] Which framework-specific acquisition reliefs, loss limits, translation exceptions and ownership-change treatments apply to each actual group? No transaction-specific control assessment or instrument terms were supplied. This cannot be settled from public texts, so record the choice per group with the accountant named. [review L2-107]
