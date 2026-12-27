---
title: "Build phases"
description: "A sequence that produces a usable product early, keeps the kernel honest, and adds breadth in the order the evidence supports."
sidebar:
  order: 1
---

The order follows three rules: build what everything depends on first; ship something a real business can run on at the end of every phase; put the differentiators in early, because they are properties of the core and cannot be bolted on.

~~~mermaid
gantt
  dateFormat YYYY-MM
  axisFormat %b %Y
  title Indicative sequence (durations are planning placeholders)
  section Foundation
  Kernel, config, operations, audit      :f1, 2027-01, 4M
  section First usable
  Books, bank, GST basics, intake and bank agents :f2, after f1, 4M
  section Compliance complete
  Returns, credit lifecycle, withholding, calendar :f3, after f2, 4M
  section Multi-entity
  Branches, inter-company, consolidation, practice :f4, after f3, 4M
  section Breadth
  Modules, sector packs, payroll computation, extensibility :f5, after f4, 6M
~~~

Durations depend on team size and are placeholders, not estimates.

## Phase 0: Foundation

**Goal:** a kernel that cannot be corrupted and an operation surface that agents can use.

| Deliver | Pages |
|---|---|
| Organisation model with entity, registration and branch from day one | [Organisation](/core/organisation-model/) |
| Settings registry with layers, effective dating and explain | [Configuration](/core/configuration-model/) |
| Ledger kernel with invariants, two clocks and hash chain | [Ledger](/core/ledger-kernel/) |
| Posting engine with preview; first 60 rules with golden tests | [Posting engine](/core/posting-engine/), [catalogue](/core/posting-rule-catalogue/) |
| Document service with proposals, numbering and lineage | [Documents](/core/documents/) |
| Rules engine and pack store with two-axis time | [Rule packs](/adaptability/rule-packs/) |
| Operation registry generating REST and MCP; idempotency; structured errors; audit | [API](/ai/api-design/), [MCP](/ai/mcp-server/) |
| Tenant isolation with release-gating tests; India hosting and backups | [Multi-tenancy](/platform/multi-tenancy-and-scale/), [Security](/platform/security-and-privacy/) |

**Exit test:** every posting-rule golden case passes; fault-injection tests show no partial or duplicate journals; a read-scope token cannot write; time-travel tests replay the three historical transitions.

## Phase 1: First usable product

**Goal:** a single-entity services or trading business keeps its books here, with an accountant and a CA.

| Deliver | Pages |
|---|---|
| Chart library, parties, billing items | [Chart](/core/chart-of-accounts/), [Masters](/core/master-data/) |
| Sales, purchases, receipts, payments, journals, open items | [Workflows](/workflows/sales-and-receivables/) |
| Bank import, reconciliation, payment links and UPI QR | [Banking](/workflows/banking-and-cash/) |
| GST determination, statutory documents, invoice registration and movement documents through a provider, with pre-validation | [GST pack](/compliance/gst/) |
| Withholding determination and ledger | [Withholding](/compliance/withholding-tax/) |
| Trial balance, ledgers, statements, ageing; owner dashboard | [Reporting](/workflows/reporting/) |
| Workbench with keyboard entry and spreadsheet paste; simple mode; mobile | [Human experience](/ai/human-experience/) |
| Intake and Bank agents at propose level; review queue | [Agents](/ai/built-in-agents/) |
| Tally import with tie-outs; auditor export; practice access | [Migration](/platform/migration-and-onboarding/) |

**Exit test:** ten pilot businesses close a month here in parallel with their old system, with tie-outs agreed by their CAs.

## Phase 2: Compliance complete

**Goal:** returns prepared from the platform; the top-ranked pains demonstrably solved.

| Deliver |
|---|
| Supplier-filing matching, credit lifecycle, invoice actions; Supplier-compliance agent |
| Outward and summary returns with three-way diff; tax ledgers and set-off; tax-level period lock |
| Withholding statements, challans, certificates; receivable-side reconciliation |
| Threshold facts with early warning; compliance calendar with readiness and cost of delay |
| Small-supplier payment clock and reporting; entity profiles and statutory statement formats |
| Period close checklist; fixed assets; expenses; payroll register booking |
| Collections and Tax-preparer agents; autonomy raised to act-within-policy where accuracy is proven |
| Events and webhooks; bulk jobs; sandbox with government and bank simulators |
| Offline counter billing; messaging-channel chat |

**Exit test:** pilot CAs file a quarter of returns from platform-prepared packets; measured reduction in unreconciled credit and days to close.

## Phase 3: Multi-entity

**Goal:** chains, groups and practices.

| Deliver |
|---|
| Branch balancing; inter-branch transfers including taxable transfers between registrations |
| Inter-company documents with mirrored posting and matching |
| Consolidation, eliminations, owner combined views |
| Roles, scopes, approval tables at depth; practice worklists across clients |
| Sub-ledger feeds: daily sales, settlements, stock valuation, payroll; first adapters |
| Budgets and cash forecast; Close, Controller and Analyst agents |
| Configuration export, diff and drift for groups and practices |

**Exit test:** a 20-outlet chain and a 100-client practice run in production.

## Phase 4: Breadth

| Deliver |
|---|
| [First-party optional modules](/modules/module-contract/) on the same kernel: inventory, selling and buying, point of sale, manufacturing, payroll and HR, fixed assets and projects. Feeds stay for businesses that use outside systems |
| [Sector packs](/sectors/) on top, in order of demand: retail and chains, hospitality, pharmacy and distribution, projects, manufacturing and job work, subscriptions and commerce, funds |
| Franchise royalty engine and network links |
| Statutory payroll computation pack |
| Input service distribution, common credit, annual return, exports and refunds |
| Custom documents, workflows and sandboxed functions; app catalogue |
| Loans, lender packs, investor reporting; multi-currency depth |
| Personal-data compliance features ahead of May 2027 obligations (scheduled early if launch precedes that date) |

The order between the modules and the sector packs is for the product owner to decide. Offline counter billing (phase 2) and fixed assets (phase 2) overlap the point-of-sale and fixed-assets modules, so the owner also decides whether any module starts earlier.

## Cross-cutting from the first day

| Stream | Why it cannot wait |
|---|---|
| Pack pipeline with expert review and time-travel tests | Statutory change does not pause for a roadmap |
| Agent evaluation sets and shadow mode | Autonomy is earned with data collected from the start |
| Security certification work | Customers and partners ask at the first sale |
| Migration tooling | Every customer arrives from somewhere |
| Published limits and usage visibility | Developer trust |

## What is deliberately late

Statutory payroll computation, Ind AS depth, complex treasury, non-resident withholding, and deep manufacturing costing are late or out because reach is narrow, or a manual path or a feed from an outside system exists.
