---
title: "Layer map: what lives in the core, the modules and the packs"
description: "Find the owner of a record, operation or check, the contract it uses and the settings a sector can supply."
sidebar:
  order: 8
---

A restaurant and a marketplace seller both need to explain a short payout. They use the same settlement screen. Their files, fee names and dispute deadlines differ. Start with the owner of the amount, then follow the links to its inputs.

## Capability owners

A tag covers the named records, field groups, steps, screens, operations, tools, jobs and parameters in that scope. A narrower tag takes precedence. The last column gives examples of sectors that configure each capability.

| Capability | Layer | Specification | Sectors that configure it |
|---|---|---|---|
| Entity, registration, branch and calendar | [core] | [Organisation](/core/organisation-model/) | All, including chains and franchises |
| Parties, items, units and resource assignments | [core] | [Masters](/core/master-data/) | Transport, equipment hire, distribution |
| Account roles and overlays | [core] | [Chart](/core/chart-of-accounts/) | All |
| Settings, defaults and explanations | [core] | [Configuration](/core/configuration-model/) | All |
| Dimensions, books and allocations | [core] | [Dimensions](/core/dimensions-and-books/) | Sites, funds, schools, fleets |
| Money ledger, periods and corrections | [core] | [LED-01 to LED-10](/core/ledger-kernel/) | All |
| Stock ledger, cost replay, locks and source assignment | [core] | [Module contract](/modules/module-contract/) | Factories, retail, warehouses |
| Documents, numbers, linked evidence and mandates | [core] | [DOC-01 to DOC-08](/core/documents/) | Contractors, exporters, donors |
| Posting, preview, account selection and reversal | [core] | [Posting engine](/core/posting-engine/) and [rules](/core/posting-rule-catalogue/) | All |
| Tax determination, credit and claim lineage | [core] | [Tax engine](/core/tax-engine/) | Importers, platforms, wholesalers |
| Rule versions, testing, activation and replay | [core] | [Rule packs](/adaptability/rule-packs/) and [change model](/adaptability/regulatory-change-model/) | All |
| Extension points and change procedures | [core] | [Extensions](/adaptability/extensibility/) and [playbooks](/adaptability/change-playbooks/) | All |
| Statutory checks, deadlines and filing evidence | [core] | [Architecture](/compliance/pack-architecture/) and [calendar](/compliance/calendar/) | All applicable entities |
| India tax and reporting content | [core] | [GST](/compliance/gst/), [withholding](/compliance/withholding-tax/), [entity law](/compliance/company-law-and-entities/) and [employment rules](/compliance/payroll-statutory/) | All applicable entities |
| Grants, approvals and delegation | [core] | [Access](/multi-entity/access-and-approvals/) | Chains, agencies, trusts |
| Branch transfers and company pairs | [core] | [Transfers](/multi-entity/inter-branch-and-inter-company/) | Warehouses, retail, franchises |
| Network consent, royalties and group books | [core] | [Patterns](/multi-entity/patterns/) and [consolidation](/multi-entity/consolidation/) | Hospitality, education, groups |
| Invoices, advances, returns and collections | [core] | [Sales](/workflows/sales-and-receivables/) and [cases](/workflows/sales-scenarios/) | Services, retail, exporters |
| Bill capture, payables and disbursement | [core] | [Capture](/core/documents/#purchase-bill-capture), [purchases](/workflows/purchases-and-payables/) and [cases](/workflows/purchase-scenarios/) | Pharmacy, importers, restaurants |
| Open items, instalments, advice, disputes and retention | [core] | [Open items](/core/open-items/) | Textile, construction, government supply |
| Principal and supplier claims | [core] | [Claim desk](/core/documents/#principal-and-supplier-claims) | Distribution, pharmacy, electronics |
| Feed inbox, payout and wallet matching | [core] | [Settlement matching](/core/external-subledgers/#settlement-matching) | Marketplaces, restaurants, hotels, fleets |
| Cash control, field staff and remittance | [core] | [Custody](/core/open-items/#cash-and-field-custody) and [banking](/workflows/banking-and-cash/) | Distribution, site work, transport, retail |
| Reimbursements and payroll journals | [core] | [Expenses](/workflows/expenses-and-reimbursements/) and [payroll accounting](/workflows/payroll-accounting/) | Staffing, services, factories |
| Capitalisation, borrowing, deposits and financing | [core] | [Asset accounting](/workflows/fixed-assets/) and [loans](/workflows/loans-and-capital/) | Transport, projects, importers |
| Pooled entitlements: a confirmed pool divided by versioned shares [decision OPUS-9] | [core] | [Pooled entitlements](/workflows/loans-and-capital/#pooled-entitlements) (LON-09) | Chit funds, producer companies, clubs |
| Owner's daily exception list, collections, field cash, settlement and funding views [decision OPUS-9] | [core] | [Daily views](/workflows/reporting/#daily-and-month-end-views) (REP-11) and [workbench](/reports/books-and-registers/#daily-collections-and-settlement-workbench) (RPT-R-276 to RPT-R-279) | All |
| Adjustments, routines, liquidity and close | [core] | [Journals](/workflows/journals-and-adjustments/), [routines](/workflows/finance-routines/), [forecasts](/workflows/budgets-and-forecasts/) and [close](/workflows/period-close/) | All |
| Books, registers and statement generation | [core] | [Reporting](/workflows/reporting/), [registers](/reports/books-and-registers/), [statements](/reports/financial-statements/) and [other forms](/reports/financial-statements-2/) | Companies, LLPs, charities, societies |
| Operation registry, UI, API and MCP | [core] | [Principles](/ai/principles/), [UI](/ai/human-experience/), [API](/ai/api-design/) and [MCP](/ai/mcp-server/) | All |
| Delegated work, proposals and review | [core] | [Agent model](/ai/agent-model/) and [jobs](/ai/built-in-agents/) | All |
| Transactions, tenancy, devices and privacy | [core] | [Architecture](/platform/architecture/), [scale](/platform/multi-tenancy-and-scale/) and [security](/platform/security-and-privacy/) | All |
| Adapters, imports and cut-over | [core] | [Integrations](/platform/integrations/) and [migration](/platform/migration-and-onboarding/) | All |
| Items in custody, lots, counts, kits, inspection and units | [module: inventory] | [Inventory](/modules/inventory/) | Pharmacy, textiles, electronics, food |
| Quotes, orders, bids, pricing and fulfilment | [module: trade] | [Trade](/modules/trade/) | Distribution, government supply, textile |
| Visits, landed costs, hire, service evidence and commercial eligibility | [module: trade] | [Loads](/modules/trade/#loads-and-service-costs) and [commitments](/modules/trade/#distributor-records-and-commitments) | Transport, imports, wholesale, export |
| Tills, tickets, tender and sealed batches | [module: point of sale] | [Point of sale](/modules/point-of-sale/) | Retail, restaurants, fuel |
| Recipes, production, yield, conversion and job work | [module: manufacturing] | [Manufacturing](/modules/manufacturing/) | Textile, jewellery, food, printing |
| Employment, time, payroll calculation and register | [module: payroll and HR] | [Payroll and HR](/modules/payroll-and-hr/) | Staffing, factories, contractors |
| Asset register, depreciation schedules and usage | [module: assets and projects] | [Assets](/modules/assets-and-projects/) | Fleets, equipment hire, hotels |
| Costing, measurement, certification, milestones and handover | [module: assets and projects] | [Projects](/modules/assets-and-projects/#measurement-and-resource-allocation) | Construction, government works, installation |
| Names, extension fields, account bindings, tolerances, forms, file maps, reminder templates and report layouts | [pack] | [Sector index](/sectors/) and [ranked applications](/sectors/#ranked-deep-dives) | Each sector selects its own values |

## Placing a new capability

1. [core] Identify the authoritative fact, source and reusable operation. Start with the existing page, requirement and applicable posting ID. Money, legal content, permissions, identities, stock ledger entries and shared delivery infrastructure live here. Statutory rule packs are versioned core content. Industry precedence in a settings table grants no execution rights.
2. [module: trade] Place operational records such as purchase orders in an optional module. The [core] bill works independently. Apply the same test to each operational record. Use the [dependency table](/modules/module-contract/#module-dependency-map), including inventory as the recommended companion of manufacturing [decision OPUS-7] and separate switches for assets and projects. C1 to C11 govern every module. Under MOD-CTR-R-019 one source owns each stream by entity, branch and date. Outside systems supply authorised feeds. Other copies are evidence.
3. [pack] If another sector could reuse a calculation, state transition or action, put it with its core or module owner. A pack selects existing settings, roles, views and templates under MOD-CTR-R-023. It creates no journal type, connector, job, permission, endpoint or MCP tool. Record an unresolved fit and its reason in “What the core and modules must change”. Keep specialist clinical, property, dispatch and similar operations outside.
4. [core] The [flexibility principle](/product/flexibility-principle/) applies throughout. Offer off, inform, warn, ask for a reason, ask for approval and stop. Default to warn and ask for a reason for outside protection. Only an entity chooses stop. Resolve business conflicts permissively, show consequences, log overrides for review and provide a holding route. Preserve balance, posted history, access and separation of duties, genuine external answers and one count per computable event.

In the capability table of a sector page the layer tag names who runs the operation. The words after it name where its content comes from [decision OPUS-16]:

| Words beside the tag | Meaning |
|---|---|
| India statutory pack | [core] Dated national law, rates, limits and forms, versioned under [rule packs](/adaptability/rule-packs/). No sector pack may hold its own copy |
| State content | [core] Dated content that differs by State, such as a levy, a register or a portal form, versioned in the same way |
| Sector configuration | [pack] Names, fields, bindings, tolerances, templates and views that this sector sets on the operation |
| No words | The core or the named module runs it with no sector content |

## Operation contract

[core] Use [AI-01 to AI-09](/ai/principles/), [API-01 to API-09](/ai/api-design/) and [MCP-06](/ai/mcp-server/). REST paths are relative to `/v1/entities/{entity}/`. A row's owner covers its form, route, tool and job. The [operation catalogue](/ai/operation-catalogue/) is the single list of operations, routes, tools and events. A module action uses MOD-CTR-R-021. The namespace on a tool names its group. Short tool names refer to the same registered action. Bind document-specific paths and `documents/{id}` to one document version. `settlements` and `settlements/{id}:allocate` use one allocation command, with the latter scoped to an existing statement.

[core] Read with scoped grants under `books.read` or the narrower registered resource permission. Drafts require `books.draft`, financial commits `books.post`, feed imports their stream grant, payment preparation `payments.prepare` and compliance drafts `compliance.prepare`. Recheck object and field access. Preview every write without effects. Bind the version, origin, body, rule snapshot and actor chain. Commit, retry, correct and reconcile by [the transaction contract](/modules/module-contract/#every-module-operation). Return checks, proposed or actual effects and remaining shares. Use `documents/{id}:preview` / `draft.preview_posting` for a saved revision, `documents/{id}:post` / `post.post_document` for the authorised effect and `documents/{id}:cancel` / `post.reverse_document` for linked reversal. Background jobs default to evidence-backed proposals. Only people release payments and filings.

## Reading the earlier register

[core] The [flexibility register](/product/flexibility-register/) records the decisions of an earlier review and stays the authority for them. The pages named here add detail to five of its entries and reverse none: an entry marked kept stays kept. Apply [funded excess redemption](/workflows/sales-scenarios/#s27-vouchers-and-gift-cards) for SWEEP-WF-18, [standing communication grants](/workflows/finance-routines/) for SWEEP-WF-27 and [recoverable report drafts](/workflows/reporting/) for SWEEP-WF-28. For SWEEP-CMP-10 track [provisional numbers and gaps](/core/documents/#numbering). For SWEEP-CMP-21 [keep anomalous certificates for review](/compliance/withholding-tax/) without creating usable capacity.
