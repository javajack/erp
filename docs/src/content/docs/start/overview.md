---
title: "Overview"
description: "The whole system on one page: what is being built, for whom, the shape of the architecture and the answer to whether accounting sits at the core."
sidebar:
  order: 1
---

## The brief

Build the finance core that any Indian small or medium business can run on: basic compliance, day-to-day money operations, and the complexity that comes with several branches, several tax registrations and several companies. It must serve a trader, a consultant, a factory, a hotel franchise, a pharmacy chain. It must be highly configurable, yet easy for a person or an AI agent to use. And it must absorb new government rules without being rebuilt.

The finance core is **not** a full ERP. Inventory, selling and buying, point of sale, manufacturing, payroll and HR, and fixed assets and projects are [first-party optional modules on the same kernel](/modules/module-contract/), and [sector packs](/sectors/) sit on top of them. A business that uses an outside system for any of these keeps it and connects through feeds. Specialist operational systems such as property or clinic management stay outside.

## The system on one page

The [layer map](/product/layer-map/) separates ownership from architecture. [core] Finance owns money, shared evidence, dated rules and operations. [module: trade] Orders are one example of optional operations attached through the module contract. [pack] An industry selects fields, formats and values.

[review S5-53] All inputs, including feeds, enter through authorised operations. The registry controls which actions each channel can expose.

~~~mermaid
flowchart TB
  subgraph Users[People and machines]
    direction LR
    P[Owner, accountant, CA] ~~~ A[Built-in and external agents] ~~~ X[Partner software]
  end
  subgraph Surface[One operation registry]
    direction LR
    UI[Workbench, simple mode, chat] ~~~ API[REST API and events] ~~~ MCP[MCP server]
  end
  subgraph Flows[Finance workflows]
    direction LR
    S[Sell and collect] ~~~ B[Buy and pay] ~~~ C[Bank and cash] ~~~ CL[Close and report]
  end
  subgraph Packs[Rule packs: dated, tested, layered]
    direction LR
    G[GST] ~~~ W[Withholding] ~~~ L[Company law] ~~~ PY[Payroll] ~~~ I[Sector settings]
  end
  subgraph Kernel[Accounting kernel]
    direction LR
    O[Organisation: entity, registration, branch] ~~~ D[Documents and open items] ~~~ PE[Posting engine] ~~~ LG[Append-only ledger] ~~~ T[Tax engine]
  end
  F[External feeds from outside systems: stock values, daily sales, settlements, payroll registers]
  Users --> Surface --> Flows -- rules applied --> Packs --> Kernel
  F -- validated intake --> Surface
~~~

| Component | What it is | Changes how often | Pages |
|---|---|---|---|
| Kernel | Organisation model, configuration, documents, posting engine, ledger, open items, tax engine | Rarely; guarded by invariants | [Core](/core/ledger-kernel/) |
| Rule packs | [core] Statutory behaviour as versioned data: rates, thresholds, decision tables, posting rules, return layouts, due dates | Constantly; several times a year | [Compliance](/compliance/pack-architecture/), [Adaptability](/adaptability/rule-packs/) |
| Workflows | Sales, purchases, banking, expenses, assets, loans, close, reporting | With product evolution | [Workflows](/workflows/sales-and-receivables/) |
| Modules and sector packs | Optional first-party operations under C1 to C11, with [pack] configuration on top | With product evolution | [Modules](/modules/module-contract/), [Sector packs](/sectors/) |
| Multi-entity | Branch balancing, inter-company, consolidation, access | Rarely | [Multi-entity](/multi-entity/patterns/) |
| Surface | One registry of operations exposed as API, MCP tools and forms | With every feature, automatically | [AI, API and MCP](/ai/principles/) |
| Feeds | Summarised values from operational systems | Per integration | [External sub-ledgers](/core/external-subledgers/) |

## Does accounting sit at the core?

**Yes as a kernel, no as a module.**

What sits at the centre is not the "accounting module" of a traditional suite, with its vouchers and reports. It is a small kernel: an organisation model, a document service, a posting engine and an append-only ledger. Every business event, whatever system it starts in, must eventually pass through that kernel to become money that can be reported, taxed and audited. That makes it the one component everything else depends on and the one that must never be wrong.

Three findings from the research support this:

1. **The universal needs are accounting needs.** Of 102 finance use cases studied across 30 kinds of business, 38 are needed by at least four in five. All 38 are kernel, cash, tax or close functions. What differs by industry is operations, which optional modules and sector packs cover, or an outside system that sends feeds. See the [capability map](/product/capability-map/).
2. **In India, compliance is welded to the ledger.** Invoice registration is required under Rule 48(4) only for covered supplies and issuer classes meeting the turnover test after exclusions, and under Rule 48(5) a covered invoice issued any other way is not treated as an invoice (`01-074` to `01-077`, `01-397`). Input credit depends, among other conditions, on what the supplier filed. Withholding is decided at the moment of booking or payment, under the law of the period, and corrections to old periods keep the old forms (`S-RSF-011`). Companies using accounting software must keep an audit trail that cannot be switched off, for financial years starting on or after 1 April 2023 (`S-RSF-021`, `S-RSF-022`). The platform warns before issue, keeps the books and marks registration pending until verified [review S5-54]. None of this can live in a separate module that reads the books afterwards. See [GST](/compliance/gst/).
3. **The hard part of multi-branch and multi-company is accounting.** One legal entity may hold several tax registrations and many branches; a group has several entities; a franchise spans unrelated owners. Balancing, transfers, eliminations and access all resolve at the ledger. See [organisation model](/core/organisation-model/).

The qualification: quantity and operations have their own records. A production order, a room folio or a payroll run is not accounting. A [first-party module](/modules/module-contract/) sends its events to the posting engine, and the kernel keeps the stock ledger beside the general ledger. From an outside system the kernel takes *values* through defined feeds and refuses to guess.

## What is different about this design

| Conventional accounting software | This design |
|---|---|
| Company is the unit; branches and registrations are add-ons | Entity, registration and branch are separate from the first day |
| Tax logic in program code; updates ship as releases | Tax logic in dated rule packs with tests; history can be replayed |
| API added later, covering part of the product | Every operation defined once. Generate permitted API, MCP and form projections from it [review S5-53] |
| AI as an assistant bolted onto screens | Agents are principals with identity, scope, autonomy levels and a review queue |
| Some edits overwrite history. ERPNext posts reversals on cancellation and Odoo links reversals (`09-130`, `09-132`) | Append-only ledger; corrections are reversals; every figure explains itself |
| Settings scattered across screens | One typed settings registry with layers, effective dates and an "explain" for any value |
| Operations bundled in | Operations as optional modules on the same kernel, or outside with values in through reconciled feeds |

## How to read the rest

- New here: [scope](/start/scope-and-non-goals/), then [product principles](/product/principles/) and the [capability map](/product/capability-map/).
- Running a finance team: [a finance team's routine](/workflows/finance-routines/), then the [sales](/workflows/sales-scenarios/) and [purchase](/workflows/purchase-scenarios/) scenario catalogues.
- Building the core: [organisation model](/core/organisation-model/), [ledger kernel](/core/ledger-kernel/), [posting engine](/core/posting-engine/), [posting-rule catalogue](/core/posting-rule-catalogue/).
- Building integrations or agents: [AI principles](/ai/principles/), [API design](/ai/api-design/), [MCP server](/ai/mcp-server/), [agent model](/ai/agent-model/).
- Checking a fact: [how to read this spec](/start/how-to-read/) and the [validation report](/evidence/validation-report/).
