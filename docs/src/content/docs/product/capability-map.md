---
title: "Prioritised capability map"
description: "Every capability scored on reach, pain evidence, competitor parity and legal mandate, and placed in a priority band around the core."
sidebar:
  order: 3
---

This page turns the research into an ordered build list. Every capability is scored on four kinds of evidence and then placed in a priority band. The core comes first; everything else is ranked against it.

## Scoring

| Dimension | Question | Source | 0 | ● | ●● | ●●● |
|---|---|---|---|---|---|---|
| **Reach** | How many kinds of business need it? | Use-case matrix over 30 business types | Under 20% | 20 to 49% | 50 to 79% | 80% or more |
| **Pain** | Is there evidence people struggle with it today? | Pain-point ledger of 100 items | None found | In the ledger, single account | Several independent accounts | In the ranked top 25 |
| **Parity** | Do competitors already have it? | Feature matrix over the five leading families | None documented | One | Two or three | Four or five (table stakes) |
| **Mandate** | Does law require it of the businesses it applies to? | Compliance research | No | Good practice | Needed to avoid a cost or penalty | Statutory obligation |

Two readings of the Parity column matter. High parity means **entry ticket**: customers assume it. Low parity with high reach or pain means **differentiator**.

### Banding rule

| Band | Rule |
|---|---|
| **P0 core** | Anything other capabilities depend on (kernel); or statutory with reach of at least ●●; or table stakes with reach ●●●; or a top-25 pain that the thesis depends on |
| **P1** | Needed by a large minority, or statutory for a narrower group, or a differentiator that builds on P0 |
| **P2** | Narrow reach, or deferrable because a manual path exists |
| **Sector pack** | [pack] Configuration of an existing capability for an industry |
| **Module** | A [first-party optional module](/modules/module-contract/) on the same kernel; not scored here |

[review S5-67] Bands are planning judgments. Mandate rates the underlying duty, never a legal requirement for this particular design. Preserve original survey scores separately from sector hypotheses. The dependency rule takes precedence. Where a module or feed can provide the data, P0 covers the accounting outcome. Optional calculation, asset lifecycle and full claims processing can follow. Scores are judgments made from the evidence, recorded here so they can be challenged. Reach percentages weight the 30 business types equally and are **not** market shares; actual prevalence was not verifiable from public sources and should be tested in customer interviews.

## The map

| Area | Capability | Reach | Pain | Parity | Mandate | Band |
|---|---|---|---|---|---|---|
| Kernel | [Append-only double-entry ledger with invariants](/core/ledger-kernel/) | ●●● | ●● | ●●● | ●●● | **P0** |
| Kernel | [Posting engine with versioned rules and preview](/core/posting-engine/) | ●●● | ●● | ●●● | ●●● | **P0** |
| Kernel | [Organisation model: entity, registration, branch](/core/organisation-model/) | ●●● | ●● | ●●● | ●●● | **P0** |
| Kernel | [Layered configuration with effective dating](/core/configuration-model/) | ●●● | ●●● | ●● | ●● | **P0** |
| Kernel | [Document lifecycle, numbering, lineage, proposals](/core/documents/) | ●●● | ●● | ●●● | ●●● | **P0** |
| Kernel | [Non-disableable audit trail](/platform/security-and-privacy/) | ●●● | ● | ●●● | ●●● | **P0** |
| Kernel | [Chart of accounts library by entity type and industry](/core/chart-of-accounts/) | ●●● | ● | ●●● | ●● | **P0** |
| Kernel | [Open items and settlement (bill-wise)](/core/open-items/) | ●●● | ●● | ●●● | ●● | **P0** |
| Kernel | [Party and billing-item masters with duplicate checks](/core/master-data/) | ●●● | ●● | ●●● | ●● | **P0** |
| Kernel | [Dimensions and branch reporting](/core/dimensions-and-books/) | ●●● | ● | ●●● | ● | **P0** |
| Kernel | [Tax engine with stored tax lines and trace](/core/tax-engine/) | ●●● | ●●● | ●●● | ●●● | **P0** |
| Kernel | [External sub-ledger feeds (sales, settlement, stock value, payroll)](/core/external-subledgers/) | ●●● | ●● | ● | ● | **P0** |
| Sell | [Invoices, credit and debit notes, receipts](/workflows/sales-and-receivables/) | ●●● | ●●● | ●●● | ●●● | **P0** |
| Sell | [Payment links and UPI QR with exact matching](/workflows/sales-and-receivables/) | ●●● | ●●● | ●●● | · | **P0** |
| Sell | [Reminders and collections follow-up](/workflows/sales-and-receivables/) | ●● | ●●● | ●●● | · | **P0** |
| Sell | [Quotes, recurring invoices, customer portal](/workflows/sales-and-receivables/) | ●● | ● | ● | · | **P1** |
| Sell | [Advances, retention, milestone and subscription revenue schedules](/workflows/sales-and-receivables/) | ● | ● | ● | ●● | **P1** |
| Buy | [Supplier bills with capture, duplicate check, coding](/workflows/purchases-and-payables/) | ●●● | ●●● | ●●● | ●● | **P0** |
| Buy | [Payment proposals and maker-checker release](/workflows/purchases-and-payables/) | ●●● | ●● | ●● | ● | **P0** |
| Buy | [Small-supplier payment clock and reporting](/compliance/company-law-and-entities/) | ●● | ●● | ●● | ●●● | **P0** |
| Buy | [Purchase order and receipt matching (values only)](/workflows/purchases-and-payables/) | ●● | ● | ●● | · | **P1** |
| Buy | [Supplier statement reconciliation](/workflows/purchases-and-payables/) | ●● | ● | ● | · | **P1** |
| Cash | [Bank statement import and feeds](/workflows/banking-and-cash/) | ●●● | ●● | ●● | ● | **P0** |
| Cash | [Bank reconciliation with rules and agent matching](/workflows/banking-and-cash/) | ●●● | ●● | ●●● | ●● | **P0** |
| Cash | [Cash, petty cash and counter day-close](/workflows/banking-and-cash/) | ●● | ● | ●● | ● | **P0** |
| Cash | [Card, wallet, gateway and marketplace settlement clearing](/core/external-subledgers/) [review S5-68] | ● | ●● | ● | ● | **P0** |
| Cash | [Short-term cash forecast](/workflows/budgets-and-forecasts/) [review S5-68] | ●●● | ● | ● | · | **P0** |
| Spend | [Expense capture and employee claims](/workflows/expenses-and-reimbursements/) | ●●● | ● | ●● | · | **P1** |
| Assets | [Capitalisation, depreciation and disposal journals](/workflows/fixed-assets/), from the assets module, a feed or a journal [decision OPUS-13] | ●●● | ● | ●● | ●●● | **P1** |
| Capital | [Loans, owner capital, partner accounts](/workflows/loans-and-capital/) | ●● | ● | ● | ●● | **P1** |
| Close | [Journals, accruals, prepayments, recurring entries](/workflows/journals-and-adjustments/) | ●●● | ● | ●●● | ●● | **P0** |
| Close | [Period lock, close checklist, year-end](/workflows/period-close/) | ●●● | ●● | ●● | ●●● | **P0** |
| Report | [Trial balance, ledgers, statements in statutory formats](/workflows/reporting/) | ●●● | ● | ●●● | ●●● | **P0** |
| Report | [Receivable and payable ageing](/workflows/reporting/) | ●● | ●● | ●●● | ●● | **P0** |
| Report | [Owner dashboard and plain-language answers with proof](/workflows/reporting/) | ●●● | ●● | ● | · | **P0** |
| Report | [Budgets and variance](/workflows/budgets-and-forecasts/) | ●● | · | ●● | · | **P1** |
| GST | [Statutory documents and determination](/compliance/gst/) | ●●● | ●●● | ●●● | ●●● | **P0** |
| GST | [Invoice registration and movement documents with pre-validation](/compliance/gst/) | ●● | ●●● | ●●● | ●●● | **P0** |
| GST | [Supplier-filing matching, credit lifecycle, invoice actions](/compliance/gst/) | ●●● | ●●● | ●●● | ●●● | **P0** |
| GST | [Outward and summary returns with three-way diff](/compliance/gst/) | ●●● | ●●● | ●●● | ●●● | **P0** |
| GST | [Threshold facts with early warning](/compliance/pack-architecture/) | ●● | ●●● | · | ●●● | **P0** |
| GST | [Input service distribution, common credit, capital goods](/compliance/gst/) | ● | ● | ● | ●●● | **P1** |
| GST | [Annual return and reconciliation statement](/compliance/gst/) | ●● | ● | ●●● | ●●● | **P1** |
| GST | [Exports, SEZ, refunds](/compliance/gst/) | ● | ● | ●● | ●●● | **P1** |
| Tax | [Withholding determination, ledger, statements, certificates](/compliance/withholding-tax/) | ●● | ●●● | ●●● | ●●● | **P0** |
| Tax | [Tax deducted by customers: tracking and reconciliation](/compliance/withholding-tax/) | ●● | ● | ● | ●● | **P0** |
| Tax | [Collection at source, non-resident payments](/compliance/withholding-tax/) | ● | ● | ●●● | ●●● | **P1** |
| Law | [Entity profiles and statutory statement formats](/compliance/company-law-and-entities/) | ●●● | ● | ●● | ●●● | **P0** |
| Law | [Compliance calendar with readiness and cost of delay](/compliance/calendar/) | ●●● | ●● | ● | ●●● | **P0** |
| People | [Payroll register booking and statutory payables](/workflows/payroll-accounting/) | ●●● | ● | ●● | ●●● | **P0** |
| People | [Statutory payroll computation](/compliance/payroll-statutory/) | ●● | ● | ●● | ●●● | **P2** |
| Group | [Inter-branch accounting and taxable transfers](/multi-entity/inter-branch-and-inter-company/) | ● | ● | ● | ●●● | **P1** |
| Group | [Inter-company documents with mirrored posting](/multi-entity/inter-branch-and-inter-company/) | ● | ● | ● | ●● | **P1** |
| Group | [Consolidation and owner combined views](/multi-entity/consolidation/) | · | ● | ●● | ●● | **P1** |
| Group | [Roles, scopes, approvals, practice access](/multi-entity/access-and-approvals/) | ●●● | ●● | ●● | ● | **P0** |
| Group | [Franchise royalty and network reporting](/multi-entity/patterns/) | · | ● | · | · | **Sector** |
| AI | [Operation registry: REST, MCP and forms from one definition](/ai/principles/) | ●●● | ●● | ● | · | **P0** |
| AI | [Preview, idempotency, structured errors, explain](/ai/api-design/) | ●●● | ●● | ● | · | **P0** |
| AI | [MCP server with scoped toolsets](/ai/mcp-server/) | ●●● | ● | ● | · | **P0** |
| AI | [Agent identity, autonomy levels, policy, review queue](/ai/agent-model/) | ●●● | ●● | ● | · | **P0** |
| AI | [Intake, Bank, Collections, Supplier-compliance, Tax-preparer agents](/ai/built-in-agents/) | ●●● | ●●● | ●● | · | **P0** |
| AI | [Close, Controller, Analyst agents](/ai/built-in-agents/) | ●●● | ● | ● | · | **P1** |
| AI | [Events and webhooks; bulk jobs; published limits](/ai/api-design/) | ●● | ●● | ● | · | **P0** |
| Adapt | [Rule packs with two-axis time and release pipeline](/adaptability/rule-packs/) | ●●● | ●●● | ● | ●●● | **P0** |
| Adapt | [Custom fields, dimensions, decision-table rows](/adaptability/extensibility/) | ●● | ●● | ●● | · | **P0** |
| Adapt | [Custom documents, workflows, sandboxed functions](/adaptability/extensibility/) | ● | ● | ● | · | **P1** |
| Platform | [Daily, monthly and yearly routine worklists with readiness](/workflows/finance-routines/) | ●●● | ●● | ● | ●● | **P0** |
| Platform | [Keyboard-first entry, command search, spreadsheet round trip](/ai/human-experience/) | ●●● | ●●● | ●●● | · | **P0** |
| Platform | [Mobile and messaging access](/ai/human-experience/) | ●●● | ●●● | ●●● | · | **P0** |
| Platform | [Offline counter billing](/platform/multi-tenancy-and-scale/) | ● | ●● | ●●● | · | **P0** |
| Platform | [Tally exchange, import workbook, migration tie-outs](/platform/migration-and-onboarding/) | ●●● | ●●● | ●● | · | **P0** |
| Platform | [India hosting, daily backup proof, export](/platform/security-and-privacy/) | ●●● | ●● | ●●● | ●●● | **P0** |
| Platform | [Multi-currency and revaluation](/core/dimensions-and-books/) | ● | · | ●●● | ●● | **P1** |
| Modules | [Inventory: items, locations, stock movements and counts](/modules/inventory/) | not scored | not scored | not scored | not scored | **Module** |
| Modules | [Selling and buying: quotations, orders, delivery, receipt, pricing](/modules/trade/) | not scored | not scored | not scored | not scored | **Module** |
| Modules | [Point of sale: counter billing and shifts](/modules/point-of-sale/) | not scored | not scored | not scored | not scored | **Module** |
| Modules | [Manufacturing: production and job work](/modules/manufacturing/) | not scored | not scored | not scored | not scored | **Module** |
| Modules | [Payroll and HR](/modules/payroll-and-hr/) | not scored | not scored | not scored | not scored | **Module** |
| Modules | [Fixed assets (register, components, book and tax depreciation schedules) and projects](/modules/assets-and-projects/) [decision OPUS-13] | not scored | not scored | not scored | not scored | **Module** |
| Sectors | [Sector packs](/sectors/) on top of the core and modules | not scored | not scored | not scored | not scored | **Sector** |

[review S5-67] The map has 53 capabilities in P0, 18 in P1, 1 in P2 and 1 sector-specific. The module and sector-pack rows at the end of the table are not scored and are outside these counts.

The fixed-asset register belongs to the assets module and is not scored as core. The core row keeps capitalisation and the journals. Its scores were given in the original survey to the register and its depreciation together, so they describe the accounting outcome that every business with assets needs, whichever source supplies the figures. [decision OPUS-13]

[review S5-68] Two P0 exceptions to the original scores are shared settlement clearing and a short cash forecast. Include a claims register in P0 bill capture and open items, usable without the trade module. Accept the same claim ids from that module or external files. Include custodian reconciliation in day close. These are pilot priorities from [sector hypotheses](/evidence/sector-pain-points/). Test uptake before adding specialist adapters.

## What the map says

~~~mermaid
quadrantChart
  title Where to differentiate
  x-axis Competitors lack it --> Competitors have it
  y-axis Weak evidence of need --> Strong evidence of need
  quadrant-1 Entry ticket
  quadrant-2 Differentiators
  quadrant-3 Later
  quadrant-4 Hygiene
  Supplier filing credit lifecycle: [0.85, 0.95]
  Invoice pre validation: [0.85, 0.85]
  Keyboard and spreadsheet: [0.9, 0.8]
  Tally exchange: [0.6, 0.85]
  Threshold early warning: [0.1, 0.8]
  Rule packs: [0.25, 0.85]
  Agents with policy: [0.3, 0.8]
  Open API and MCP: [0.2, 0.65]
  Subledger feeds: [0.2, 0.7]
  Interbranch posting: [0.2, 0.45]
  Consolidation: [0.5, 0.35]
  Budgets: [0.55, 0.3]
  Franchise royalty: [0.05, 0.2]
  Multicurrency: [0.9, 0.3]
~~~

1. **The kernel and the India pack are not optional.** Twelve kernel capabilities and the GST, withholding and entity-law basics are P0 because everything depends on them or the law requires them. This answers the original question of whether accounting sits at the core: the ledger kernel does, and compliance is welded to it.
2. **The table-stakes list is long.** The research matrix lists 50 capabilities documented by at least four of the five leading families; a stricter recount confirms 43 and leaves seven disputed ([detail](/product/disruption-thesis/#what-everyone-has-table-stakes)). A credible first release must cover the ones with high reach; they are P0 even where no pain was found, because their absence is disqualifying.
3. **The differentiators are few and specific.** Threshold early warning, rule packs, agents under policy, the open surface and sub-ledger feeds score high on need and low on parity. They are where the product should be visibly better.
4. **Multi-entity depth is a P1 wedge, not a P0 gate.** Entity, registration and branch identifiers are P0 (in the kernel). Inter-branch posting, inter-company and consolidation serve a minority of businesses, but that minority is under-served: inter-branch financial posting is documented by almost none of the leading families.
5. **Sector needs sit on modules, feeds and overlays.** Hotels, restaurants, pharmacies, factories and schools differ in operations. [First-party modules](/modules/module-contract/) cover the general ones and [sector packs](/sectors/) sit on top; where a business uses an outside system, its finance needs reduce to feeds, clearing accounts, a few posting rules and report layouts.

## The universal core, from the use-case research

Thirty-eight finance workflows are needed by at least 24 of the 30 business types studied. These map to the following outcomes. P0 can use a receipt captured as a bill, an external asset register with journals and a short cash calendar. Richer workflows follow their own bands [review S5-67].

| Area | Universal workflows | Covered by |
|---|---|---|
| Books | Legal book and calendar; chart, opening balances, journal validation; party identity and duplicate check; evidence index; reversal with reason; idempotent import with control totals | Kernel, master data, documents |
| Sales | Numbering; classification; payment capture and allocation; refunds and credits; unallocated receipts | Sales and receivables, open items |
| Purchases | Bill or expense capture; duplicate detection; cost and tax split; due list and approval; payment and matching | Purchases and payables |
| Expenses | Receipt capture and coding | Expenses |
| Cash | Feed or statement file; matching; charges and interest; unmatched items and sign-off; available funds and upcoming dues | Banking and cash |
| People | Payroll accrual and clearing | Payroll accounting |
| Assets | Capital-or-expense review and depreciation entries | [core] Accounting with [module: assets and projects] or register feed |
| Compliance | Dated rule selection; evidence register and reminders; output tax summary; input tax reconciliation | Tax engine, GST pack, calendar |
| Close | Sub-ledger to ledger controls; accruals and prepayments; trial balance checks; period lock and reopen; statements with comparatives; audit export and change log | Period close, reporting |
| Analysis | Weekly owner cash and exceptions; margin by dimension; rolling cash forecast | Reporting, forecasts |

Two boundary cases flagged by the research: input-tax reconciliation sits exactly at the 80% line, and receivable ageing just below it. Both are P0 here because they are also table stakes and (for the first) a top-ranked pain.

## Sector packs

See the [layer map](/product/layer-map/) for the core and module owners of these capabilities.

| [pack] Profile | Configures | For |
|---|---|---|
| Retail and chains | Counter tender reconciliation; outlet P&L; store float; scheme and promotion claims | Kirana, retail chains, electronics, textiles |
| Pharmacy and distribution | Batch and expiry credit handling; supplier claim ageing; schedule-register pointers | Pharmacies, pharma and FMCG distributors |
| Hospitality | Night-audit feed; deposits and folio clearing; departmental reporting; aggregator order-to-net clearing | Hotels, restaurants, cloud kitchens |
| Manufacturing and job work | Work-in-progress bridge; yield and scrap allocation values; job-work register; customer-owned material | Discrete and process manufacturers, job workers |
| Projects and contracting | Milestone billing; unbilled revenue; retention; mobilisation advances; project cost | Contractors, IT services, professionals |
| Real estate | Booking and stage calls; separate project account tracking | Developers |
| Subscriptions and commerce | Deferred revenue release; marketplace deductions and cash-on-delivery; gateway payout bridge | SaaS, D2C sellers |
| Trade | Foreign-currency realisation; export evidence and deadlines; landed cost | Exporters, importers |
| Agency and travel | Client funds versus commission; ticket refunds and airline adjustments | Agents, brokers, travel agents |
| Funds | Restricted funds, utilisation, donor certificates | NGOs, trusts, schools |
| Fee-based services | Package and membership liability; student or patient advance and concession | Salons, gyms, clinics, schools |
| Fuel and jewellery | Shift cash and fleet credit; old-gold exchange offset | Petrol pumps, jewellers |
| Franchise | Royalty base, statements and settlement | Franchisors and franchisees |
| Credit and capital | Loan schedules; lender statements; covenant packs; investor reporting | Borrowers, funded start-ups |

Each pack is a chart overlay, a handful of posting rules, feed mappings, report layouts and (where needed) tax rule sets. A pack sits on top of the core and, where enabled, the [first-party modules](/modules/module-contract/); it can also work from feeds of an outside system.

Evidence: [business types and use cases](/evidence/business-types/), [pain points](/evidence/pain-points/), [competitors](/evidence/competitors/). Build order by phase: [roadmap](/roadmap/phases/).
