---
title: "Build phases"
description: "A sequence that produces a usable product early, keeps the kernel honest, and adds breadth in the order the evidence supports."
sidebar:
  order: 1
---

The order follows three rules: build what everything depends on first; ship something a real business can run on at the end of every phase; put the differentiators in early, because they are properties of the core and cannot be bolted on. [review S5-77] Test the foundation before the first business pilot. Include the daily work most likely to influence a switch in that pilot.

~~~mermaid
gantt
  dateFormat YYYY-MM
  axisFormat %b %Y
  title Indicative sequence (durations are planning placeholders)
  section Foundation
  Kernel, config, operations, audit      :f1, 2027-01, 4M
  section First usable
  Books, bank, GST basics, intake and bank agents :f2, after f1, 4M
  section Compliance expansion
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
| [review S5-97] Start with 60 golden posting cases selected by pilot dependency. Cover openings, sales, purchases, settlement, payroll feed, adjustments, reversal and close. Add every rule reached by the pilots before live use | [Posting engine](/core/posting-engine/), [catalogue](/core/posting-rule-catalogue/) |
| Document service with proposals, numbering and lineage | [Documents](/core/documents/) |
| Rules engine and pack store with two-axis time | [Rule packs](/adaptability/rule-packs/) |
| Operation registry generating REST and MCP; idempotency; structured errors; audit | [API](/ai/api-design/), [MCP](/ai/mcp-server/) |
| [review S5-77] Roles, maker-checker and delegation revocation, privacy and erasure schedules, incident drills, model routing, encrypted evidence, restore and tenant isolation tests, India hosting and backups | [Multi-tenancy](/platform/multi-tenancy-and-scale/), [Security](/platform/security-and-privacy/) |

[review S5-77] Build resumable jobs, outbox and signed events with replay, published limits and simulated bank and government endpoints here. Use synthetic fixtures first. Test full isolation and privacy controls before live intake.

**Exit test** [review S5-77] All foundation golden cases pass. Race retries, period locks and revocation, restore and replay without lost or duplicate effects and exercise both API and MCP under restricted grants. Replay GST rate, income-tax and wage-ceiling transitions in [verification tests](/roadmap/verify-before-build/).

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
| [review S5-78] Intake, Bank, Feed and Onboarding at most at proposal level. Review queue and scoped API and MCP pilot | [Agents](/ai/built-in-agents/) |
| Tally import with tie-outs; auditor export; practice access | [Migration](/platform/migration-and-onboarding/) |

[review S5-78] Pilot these shared capabilities with one practice and one operational partner. Support mapped files and manual evidence from the outset. Use a small counter module for native offline sales or a source feed per branch. Include company, branch and registration grants before sharing.

| Daily or monthly job | Pilot acceptance example |
|---|---|
| Capture | Import 100 lines with batch, expiry, free quantity and MRP. Correct only uncertain fields and link a later duplicate photo |
| Cash custody | Bill offline by phone, reconnect after print, void after collection and show one receipt, its adjustment, custodian balance and hand-in variance on the owner's daily list |
| Settlement and dues | Match a net payout to multiple bills, split tax, fees and shortfall, then replay the bank file with zero additional receipts. Produce a bill-wise statement by beat or site |
| Supplier claims | Allocate a partial supplier credit across claims and explain pending value and accrual clearance without repeated income |
| Tax and liquidity | Import supplier statements and show ageing, impending deadlines, overdue withholding evidence, wages and tax against expected collections, including one delayed customer |

**Exit test** [review S5-78] Ten pilots close a month in parallel with signed tie-outs, differences listed and one agreed filing system per duty. Compare median rekeyed lines, reconciliation time, oldest unexplained cash and settlement value against baseline by pilot. Require a recorded decision on any regression. Test owner review and accountant drill in two writing systems under intermittent connectivity. Publish which statutory workflows still require external preparation.

## Phase 2: Compliance expansion

**Goal:** returns prepared from the platform for the pilot profiles; the top-ranked pains demonstrably solved.

[review S5-79] Expand verified return preparation for the pilot profiles. Publish coverage by registration, scheme, state and period. Surface unsupported duties at warn with an owner, due date and manual route. Track externally prepared returns and acknowledgements.

| Deliver |
|---|
| Supplier-filing matching, credit lifecycle, invoice actions; Supplier-compliance agent |
| Outward and summary returns with three-way diff; tax ledgers and set-off; tax-level period lock |
| Withholding statements, challans, certificates; receivable-side reconciliation |
| Threshold facts with early warning; compliance calendar with readiness and cost of delay |
| Small-supplier payment clock and reporting; entity profiles and statutory statement formats |
| Full close checklist, optional asset register, expenses and payroll register booking [review S5-79] |
| Collections and Tax-preparer agents; autonomy raised to act-within-policy where accuracy is proven |
| Open phase 0 sandbox, webhooks and bulk jobs to partners with compatibility tests [review S5-79] |
| Expand offline counters and messaging beyond pilot profiles [review S5-79] |

**Exit test** [review S5-97] Pilot CAs prepare a quarter of returns. Each authorised signatory releases the correct packet. Reconcile final acknowledgements, partial rejections and amendments to books. Compare unreconciled credit and days to close to the prior quarter.

## Phase 3: Multi-entity

**Goal:** chains, groups and practices.

| Deliver |
|---|
| Branch balancing; inter-branch transfers including taxable transfers between registrations |
| Inter-company documents with mirrored posting and matching |
| Consolidation, eliminations, owner combined views |
| Roles, scopes, approval tables at depth; practice worklists across clients |
| Extend phase 1 sales and settlement adapters to more providers, stock valuation and payroll [review S5-79] |
| Budgets and scenario forecasting beyond the first cash calendar [review S5-79]. Close, Controller and Analyst agents |
| Configuration export, diff and drift for groups and practices |

**Exit test** [review S5-97] A 20-outlet chain and a 100-client practice complete a close. Reconcile internal eliminations to zero or documented differences, show every source position and demonstrate that removing one client grant revokes access including pending downloads.

## Phase 4: Breadth

| Deliver |
|---|
| [First-party optional modules](/modules/module-contract/) on the same kernel: inventory, selling and buying, point of sale, manufacturing, payroll and HR, fixed assets and projects. Feeds stay for businesses that use outside systems |
| [Sector packs](/sectors/) as [pack] configuration in [pilot rank order](/sectors/#ranked-deep-dives). Validate demand before fixing the rollout |
| Franchise royalty engine and network links |
| Statutory payroll computation pack |
| Extend distribution, common credit, annual return, exports and refunds. Bring forward any required by earlier pilots or document manual coverage [review S5-79] |
| Custom documents, workflows and sandboxed functions; app catalogue |
| Loans, lender packs, investor reporting; multi-currency depth |
| Expand processor and jurisdiction coverage on the phase 0 privacy controls [review S5-77] |

[review S5-79] Phase 4 broadens the same modules begun earlier. Use pilot results to order the remaining packs. Include processor custody confirmation, cycle count, provisional versus final margin and a site evidence pack in the first relevant trials.

The order between the modules and the sector packs is for the product owner to decide. The small counter in phase 1 and the optional asset register in phase 2 start the point-of-sale and fixed-assets modules early, so the owner also decides whether any other module starts earlier.

**Exit test** [review S5-97] For each module, switch one branch from a feed, process a late correction and switch back. Tie the ledger, open items, stock and exception history without double posting.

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
