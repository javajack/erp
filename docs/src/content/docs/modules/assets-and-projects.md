---
title: "Fixed assets and projects module"
description: "Asset life cycle and depreciation by book layer, and project costing and billing, on top of the kernel."
sidebar:
  order: 6
---

[module: assets and projects] Operational records and actions under the [module contract](/modules/module-contract/). [core] Shared documents, tax, ledger entries and dated statutory parameters.

This page says how fixed assets and projects attach to our kernel. The behaviour is in the [assets and projects domain specification](/domain-specs/assets-projects/) (requirement prefix AST). The [module contract](/modules/module-contract/) is binding. The [fixed assets workflow](/workflows/fixed-assets/) already sets the accounting.

Fixed assets and projects are two separate module switches. Either may be on without the other. [decision AST-5]

## Purpose and boundary

| Inside the module | Left elsewhere |
|---|---|
| Asset register, categories, books, depreciation schedules | Journals, layers, period locks: kernel |
| Capitalisation from a purchase, from work in progress and from consumed stock, assets and services | Purchase bills and sales invoices: core and [selling and buying](/modules/trade/) |
| Revaluation, impairment, repair, movement, maintenance (maintenance plans are an optional feature, built later [decision AST-4]), split, sale and scrap | Stock movements and valuation: [inventory](/modules/inventory/) and the kernel |
| Projects, tasks, timesheets, activity rates, project costing, billing proposals, unbilled revenue | Project as a dimension, budgets, receivables: core. Pay: [payroll](/modules/payroll-and-hr/) |
| Leases: they stay in the core [workflow](/workflows/fixed-assets/#leases), available with or without this module. The module may add lease-asset records later [decision AST-7] | Deferred tax computation: core tax and close |
| Job card formats, progress labels and retention defaults | [Sector packs](/sectors/) |

## Dependencies

~~~mermaid
flowchart LR
  CORE["Core masters, documents, posting and tax engines, rule packs"] --> AST["Fixed assets and projects"]
  INV["Inventory"] -.->|"stock into assets, repair parts, project materials"| AST
  TRD["Selling and buying"] -.->|"asset purchases and sales, project orders"| AST
  PAY["Payroll and HR"] -.->|"employees, labour cost"| AST
  AST -.->|"billable time for hourly pay"| PAY
  AST --> SEC["Sector packs with equipment or contracts"]
~~~

| Rule | Detail |
|---|---|
| Requires | The core only, for each of the two switches [decision AST-5] |
| Uses when enabled | Inventory, selling and buying, payroll and HR |
| Without them | Assets come from core bills and are sold on core invoices; repair parts and stock capitalisation are unavailable; timesheets name people who are not employees |
| Enable assets | On any date; a date other than a period start is a check at level ask for a reason, and so is an unmet need below [decision SWEEP-R1-6]. Needs category accounts, a register with cost, accumulated depreciation and remaining life per asset and layer, tax block opening values, and a tie-out |
| Enable projects | On any date; a date other than a period start is a check at level ask for a reason, and so is missing opening data. Opening contract assets and unbilled amounts are loaded [decision SWEEP-R1-6] |
| Asset source | No feed of asset journals may cover that date for the branches of the entity that use the module [decision MC-4] |
| Disable | On any date, each switch on its own [decision AST-5]. The check looks for a period boundary; under assets, no open asset document and asset balances zero or handed to a feed; under projects, no unbilled time and contract balances zero or handed to a feed. This is a check at level ask for a reason by default; an entity may raise or lower it. A user who gives a reason may still disable. Open documents and unbilled time stay readable and are finished or cancelled in the core, and balances move by the cut-over entry. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision SWEEP-R2-11] [decision SWEEP-R1-6] |

## Records

| Record owned by the module | Defined in |
|---|---|
| Asset, asset category, book terms, depreciation schedule and row, asset activity | [Assets and projects](/domain-specs/assets-projects/), [part 2](/domain-specs/assets-projects-2/) |
| Capitalisation, repair, movement, maintenance plan and log (optional, built later [decision AST-4]), value adjustment, shift allocation (built after the standard methods [decision AST-8]) | [Part 3](/domain-specs/assets-projects-3/) |
| Tax block register (opening value, additions, disposals, charge, closing value per block and year) | This page; rules from the pack |
| Project, project template, task, timesheet, time log, activity type and cost, project update | [Part 4](/domain-specs/assets-projects-4/) |
| Project billing and revenue recognition schedule | This page |

| Shared master extended | What the module adds | Defined in |
|---|---|---|
| Item | Fixed asset flag and category | [Assets and projects](/domain-specs/assets-projects/) |
| Location | Asset places, map data, custody | [Part 3](/domain-specs/assets-projects-3/) |
| Party | Custodian, supplier, insurer, customer of a project | [Master data](/core/master-data/) |
| Dimension (project) | Status, dates, tasks, billing terms, contract value | [Part 4](/domain-specs/assets-projects-4/) |

## Documents

Documents follow the [core lifecycle](/core/documents/#lifecycle); asset and project statuses are derived sub-states (C6).

| Document | Sub-states | Stock ledger effect | General ledger effect | Requirement ids |
|---|---|---|---|---|
| Asset | work in progress, in use, partly or fully depreciated, sold, scrapped, capitalised, under repair | None | Commissioning | AST-R-002 to AST-R-029 |
| Depreciation schedule | active, replaced | None | Through runs only | AST-R-030 to AST-R-052 |
| Depreciation run | pending, posted, failed | None | Depreciation per layer | AST-R-053 to AST-R-057 |
| Disposal (scrap, restore) | none | None | Gain or loss | AST-R-058 to AST-R-065 |
| Split | none | None | Transfer between asset identities | AST-R-066 to AST-R-068 |
| Capitalisation | none | Outward for consumed stock | Stock, assets and services into an asset or work in progress | AST-R-069 to AST-R-078 |
| Repair | pending, completed | Outward for parts | Expense, or added to asset cost | AST-R-079 to AST-R-085 |
| Movement | none | None | Only when the branch or dimension changes | AST-R-086, AST-R-087 |
| Maintenance plan and log (optional, built later [decision AST-4]) | planned, overdue, completed | None | None | AST-R-089 to AST-R-093 |
| Value adjustment (revaluation, impairment) | none | None | See events | AST-R-094 to AST-R-097 |
| Project, task | open, overdue, completed, cancelled | None | None | AST-R-102 to AST-R-142 |
| Timesheet | partly billed, billed | None | None by itself | AST-R-146 to AST-R-155 |
| Revenue recognition run | none | None | Contract asset and revenue | [Posting catalogue](/core/posting-rule-catalogue/) |

## Events sent to the posting engine

Every event carries entity, branch, book layer, posting date, source document and version, asset or project, category or tax block, dimensions, party where the account needs it, and the idempotency key.

| Event | Raised when | Posting by role (debit / credit) | Reversal |
|---|---|---|---|
| Capital bill, ready for use (`J083`) | A bill for a usable asset posts | Asset cost + input tax / capital creditor | Cancel the bill |
| Capital bill, under construction (`J084`, `J085`) | A bill for work in progress posts | Capital work in progress + input tax / creditor | Cancel the bill |
| Borrowing cost (`J086`, `J087`) | Interest accrues on a qualifying asset | Capital work in progress or finance cost / accrued interest | Reverse |
| Commissioning (`J088`) | The asset is available for use | Asset cost / capital work in progress | Cancel the capitalisation |
| Capitalising consumed items [decision CAT] | A capitalisation posts | Asset cost or work in progress; accumulated depreciation of a consumed asset / inventory, consumed asset cost, service expense | Cancel; stock is reversed |
| Depreciation (`J089`) | A run posts an asset's row | Depreciation expense / accumulated depreciation | Reverse that row |
| Tax layer adjustment [decision CAT] | At year end by default, or monthly as a provisional posting if the entity chooses; a later change to the block posts the difference [decision AST-1] | Depreciation expense / accumulated depreciation, tax layer, for tax charge less statutory charge; the reverse if lower | Post the difference |
| Transfer between branches [decision CAT] | A movement changes branch | Destination cost and source accumulated depreciation / source cost and destination accumulated depreciation, with inter-branch lines | Reverse movement |
| Transfer across registrations or entities | Same, where it is a supply | Within one entity transfer carrying balances once with reciprocal branch lines where balancing applies and separate tax legs from the engine. Across owners link each entity's disposal and acquisition. [review S2-32] | Credit note |
| Revaluation [decision CAT] | An approved valuation posts | Up: asset cost / revaluation surplus, or gain that reverses an earlier loss. Down: surplus, then revaluation loss / asset cost | Reverse |
| Impairment and reversal [decision CAT] | An approved assessment posts | Impairment loss / accumulated impairment; reversal the other way, capped | Reverse |
| Sale (`J090`, `J091`) | The sales invoice that names the asset posts | Receivable + accumulated balances (+ loss) / asset cost + output tax (+ gain) | Credit note or cancel |
| Scrap (`J092`) | A scrap is approved | Accumulated balances + loss / asset cost; input tax review by the tax engine | Restore |
| Repair capitalised [decision CAT] | A completed repair that adds value posts | Asset cost / inventory and repair expense | Cancel the repair |
| Repair parts expensed [decision CAT] | A repair that adds no value uses parts | Repair expense / inventory | Cancel |
| Split [decision CAT] | Part of a quantity becomes its own asset | New asset cost and old accumulated depreciation / old asset cost and new accumulated depreciation | Reverse |
| Over-time progress and progress bill (`J019` to `J021`) | A recognition run; a bill | Contract asset / contract revenue; then receivable / contract asset | Reverse; next run posts the cumulative difference |
| Expected contract loss (`J022`) | Approved estimate | Loss expense / loss provision | Reverse or re-estimate |
| Project invoice (`J002`, `J012`, `J014`) | A billing proposal is posted as an invoice | As the catalogue | Credit note |

[review S2-32] On sale, consumption, replacement or scrap remove attributable cost, depreciation and impairment. Recognise the difference against net consideration as gain or loss. For transfers and splits preserve all balances including related surplus history. Allocate by identified components or documented shares with deterministic rounding. Warn if the remaining parts do not reconcile. Capitalised repair clears previously expensed parts or consumes inventory once per part. In periodic books reclassify the consumed purchase cost instead of crediting perpetual inventory.

[review S2-32] Show the valuation method by class. Reconcile gross cost and accumulated depreciation to the new carrying amount. Route losses and reversals against prior surplus or expense for the same asset under the selected framework. Show a reversal ceiling based on the carrying value absent impairment after intervening depreciation. Warn on departure.

### Depreciation by layer

| Layer | Computed on | Posted |
|---|---|---|
| Statutory (company law) | Each asset or component, from the active schedule | Every run, `J089` |
| Tax (income tax) | Each block or applicable asset exception, from pack rates and the tax register [review S2-33] | The difference from statutory, in the tax [layer](/core/dimensions-and-books/#layers-one-ledger-several-views): at year end by default; a monthly provisional posting is an option [decision AST-1] |
| Management | Each asset, if wanted | The difference from statutory, in the management layer |

Schedules are plans. Only a run posts. Commit each independent book component or tax block separately. [review S2-65] A failure leaves other units intact and a rerun books nothing twice ([runs](/core/posting-engine/#runs-that-post-many-journals)). If the actor cannot post on a locked date, use the first permitted period and keep the schedule date as a reference. [review S2-35]

[review S2-33] For the Income-tax Act 2025 section 33, test block written-down value separately from the specified power undertaking actual-cost path. For covered in-year acquisitions used in business for 179 days apply half the prescribed rate, at 180 days the short-use restriction falls away. Keep acquisition, ready-for-use and tax use dates distinct. Show opening tax basis, eligible cost, disposal proceeds, block exhaustion or cessation, special allowances, current charge and closing basis. Reconcile disposal differences separately from depreciation. `R-SW-006` `R-SW-016`

[review S2-33] Serialize a tax run by entity, tax year, block and version across branches. Post target cumulative tax charge less cumulative base charge less net tax-layer depreciation already posted. Recheck after asset changes. A 4,500 annual difference with 3,000 provisional already posted adds 1,500. Protect component runs against concurrent split, disposal or revised schedules. Explain days, shifts, residual value and remaining life. Warn on exhausted life or late costs after disposal and offer a linked disposal adjustment where appropriate.

Depreciation methods include shift-based depreciation. It is built after the standard methods. [decision AST-8]

When a late cost changes an asset, the difference in depreciation is spread over the remaining life by default. When recording the change, the user may choose to catch up the missed depreciation at once, in a new entry. [decision AST-3]

### Timesheets to billing and unbilled revenue

~~~mermaid
flowchart LR
  TS["Approved billable time"] --> UB["Unbilled time list"]
  UB --> P["Proposed invoice"]
  %% [review S2-34]
  P --> INV["Core invoice with recognition links"]
  UB -->|"period end, if recognised"| CA["Contract asset J019"]
  CA -->|"when billed J020"| INV
~~~

The module sends the same billable time entry that the [billable time feed](/workflows/sales-and-receivables/#billable-time) accepts, billed once only. Whether unbilled work is revenue is a policy per contract type. A recognition run posts cumulative earned less already recognised, so a rerun posts only the difference. Time cost from activity rates is a project report. By default it posts no journal, because wages reach the ledger through payroll. An allocation rule that allocates timesheet cost from payroll to projects in the management layer is offered. It is off by default. [decision AST-6]

[review S2-34] Claim each approved time or milestone share once across feed and module under a contract version check. Reverse links by adjustment. Use J020 to release previously recognised amounts, J002 only for newly earned amounts and defer excess billing as a contract liability. For 100 billed before tax with 70 already recognised and 30 unearned, debit receivable 100, credit contract asset 70 and liability 30. Leave conditional retention in contract assets until unconditional, then move it once to retention receivable. Reconcile tax separately.

[review S2-34] Show budget, certified work, commitments still unconsumed, actual cost, remaining forecast, margin, retention and release dates by job and site. Flag stale estimates. Give site cashiers mobile voucher and photo capture with offline origin keys. Debit supervisor advance on funding and clear against expenses or hand-back once. Age unsupported cash and disputed deductions alongside bill receipts.

### Additions to the posting catalogue

These rules are accepted into the [posting-rule catalogue](/core/posting-rule-catalogue/). [decision CAT]

Figures are synthetic. Tax amounts are test inputs that imply no rate. Each example balances.

| Addition | Example | Debit | Credit |
|---|---|---|---|
| Capitalising consumed items | Stock 40,000, an old asset of cost 20,000 and 12,000 depreciated, services 5,000 | Asset cost 53,000 and accumulated depreciation 12,000 | Inventory 40,000, old asset cost 20,000, service expense 5,000 |
| Tax layer adjustment | Block: tax charge 13,500, statutory charge 9,000 | Depreciation expense 4,500 (tax layer) | Accumulated depreciation 4,500 (tax layer) |
| Branch transfer | Cost 90,000, depreciation 30,000 | Destination asset cost 90,000, source accumulated depreciation 30,000, inter-branch at source 60,000 | Source asset cost 90,000, destination accumulated depreciation 30,000, inter-branch at destination 60,000 |
| Revaluation up | Carrying 60,000 valued at 75,000 | Asset cost 15,000 | Revaluation surplus 15,000 |
| Revaluation down | Then valued at 55,000 from 75,000 | Revaluation surplus 15,000 and revaluation loss 5,000 | Asset cost 20,000 |
| Impairment | Recoverable amount 8,000 below carrying | Impairment loss 8,000 | Accumulated impairment 8,000 |
| Repair capitalised | Parts 3,000 and a service bill already expensed 7,000 | Asset cost 10,000 | Inventory 3,000 and repair expense 7,000 |
| Repair expensed | Parts 3,000 | Repair expense 3,000 | Inventory 3,000 |
| Split | A tenth of cost 90,000 and depreciation 30,000 | New asset cost 9,000 and old accumulated depreciation 3,000 | Old asset cost 9,000 and new accumulated depreciation 3,000 |

A sale under the existing rule `J090`, for reference: cost 90,000, depreciation 30,000, price 65,000 and tax 11,700. Debit receivable 76,700 and accumulated depreciation 30,000 (1,06,700). Credit asset cost 90,000, output tax 11,700 and gain 5,000 (1,06,700).

## Control accounts and reconciliation

| Control account role | Agrees with |
|---|---|
| Asset cost, per category | Register cost, including revaluation |
| Accumulated depreciation and accumulated impairment, per category and layer | Booked schedule rows, opening figures and impairments |
| Capital work in progress | Cost held by each project or unfinished asset |
| Revaluation surplus | Surplus per asset |
| Contract asset and liability | Reconcile cumulative earnings, billing, advance releases and conditional retention by contract. Show receivables separately [review S2-34] |
| Capital creditors and retention | Core payables sub-ledger (not this module's) |

- Asset and work in progress lines carry the asset or project reference. Module events, bills coded to them through the module, opening entries and reversals are the normal way to post to these accounts. A manual journal to them is allowed, with a warning and a reason, at level ask for a reason by default. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. An amount without its asset or project is an unallocated item on that account's reconciliation until someone assigns it [decision CORE-10]. They carry no party. Invariant K6 requires a party only on party control accounts, so none is needed here. [decision PAY-1]
- The reconciliation report gives, per account, layer and date: register, ledger, difference and the entries behind it; plus the tax block register against statutory plus tax layers.
- Close checklist task: depreciation run for every due row in every layer in use (the tax layer at year end, or monthly if the entity chose that [decision AST-1]), no failed row, zero differences, with unallocated items from manual journals shown on their own lines [decision CORE-10], work in progress aged, recognition run done or waived, unbilled time reviewed.

## Adoption of the domain specification

"Read" means the full requirement text was read. "Scanned" means the opening of each requirement and every sentence about cancelling, rewriting, rebuilding or removing records were read; scanned groups need a closer review before build.

| Capability group | Ids | Verdict | Depth |
|---|---|---|---|
| Numeric rules, categories, accounts | AST-R-001 to AST-R-003 | Adopted. Changed: AST-R-001 missing amounts warn and use a provisional estimate or pending valuation with an exception [review S2-35] and rounding is the platform rule (K11); AST-R-003 accounts by role (C1) | Scanned |
| Registration, checks, submission | AST-R-004 to AST-R-023, AST-R-027 to AST-R-029 | Adopted. Changed: AST-R-021 and AST-R-022 use commissioning events, not ledger searches (C1) | Scanned |
| Cancel, delete, status | AST-R-024 to AST-R-026 | Changed: cancellation reverses; AST-R-025 deletes no posted row (C2) | Scanned |
| Schedules and calculation | AST-R-030 to AST-R-044, AST-R-047 to AST-R-052 | Adopted. Active schedules are replaced, not edited. Shift-based depreciation is offered as a method, built after the standard methods [decision AST-8] | Scanned |
| Income tax written-down value | AST-R-045, AST-R-046 | Changed: computed per block from the pack (C10) | Scanned |
| Depreciation booking | AST-R-053 to AST-R-057 | Changed: run through the posting engine (C1) | Scanned |
| Scrap, sale, restore | AST-R-058 to AST-R-064 | Adopted; reversals by stored lines (C2) | Scanned |
| Tax-year cancellation on disposal | AST-R-065 | Not adopted (C2) | AST-R-065 read |
| Split | AST-R-066, AST-R-067 | Adopted | Scanned |
| Split journal rewrite | AST-R-068 | Replaced by a transfer journal (C2) | Read |
| Capitalisation | AST-R-069 to AST-R-078 | Adopted. Changed: AST-R-076 reverses; AST-R-077 becomes adjustments (C2, C3) | Scanned |
| Repair | AST-R-079 to AST-R-085 | Adopted; reversal of stored entries (C2) | Scanned |
| Movement and locations | AST-R-086 to AST-R-088 | Changed: a branch change posts (C4, core branch balancing) | Scanned |
| Maintenance | AST-R-089 to AST-R-093 | Adopted. Maintenance plans are an optional feature, built later [decision AST-4] | Scanned |
| Value adjustment | AST-R-094 to AST-R-097 | Changed: split into revaluation and impairment. The revaluation model is offered alongside the cost model [decision AST-2] | AST-R-097 read; rest scanned |
| Asset reports and screens | AST-R-098 to AST-R-100, AST-R-158, AST-R-159 | Adopted | Scanned |
| Rates, projects, tasks | AST-R-101 to AST-R-114, AST-R-132 to AST-R-142 | Adopted. Changed: stored totals are projections (C2) | Scanned |
| Project costing, budgets, analytics | AST-R-115 to AST-R-131 | Adopted as reports on the project dimension; budget control stays in the core (C5) | Scanned |
| Progress updates | AST-R-143 to AST-R-145 | Adopted through the platform's messaging | Scanned |
| Timesheets and reports | AST-R-146 to AST-R-157 | Adopted. Changed: billing state derived; invoices are proposals (C6) | Scanned |

## Where our invariants change the source behaviour

1. Design decision: a split posts a transfer. The source reduces lines of posted depreciation journals, appends lines for the new asset and reposts (AST-R-068). This breaks C2 and invariant K3. Options are rewrite, reverse and repost every journal, or one transfer of cost and accumulated depreciation. We post the transfer dated on the split date.
2. Design decision: tax depreciation is never cancelled on disposal. The source cancels every tax-book journal of the disposal year (AST-R-065). This conflicts with C2 and fails in a locked period. Options are cancellation or an adjustment. The tax layer is computed per block and posts the difference.
3. Design decision: schedules are versioned plans. The source replaces schedules and keeps journals, but cancelling an asset or schedule cancels journals, and restore rewrites links and values (AST-R-024, AST-R-031, AST-R-044, AST-R-057, AST-R-064). Options are to edit rows or to version. We keep versions, post reversals and derive booked counts and carrying value.
4. Design decision: reversals copy stored lines. Cancelling a repair rebuilds rows from current settings and marks originals cancelled (AST-R-084); returns of a sale build mirror lines (AST-R-061). We reverse the stored journals, each checked against period locks.
5. Design decision: late stock cost flows into the asset. A repost changes a capitalisation and is refused once the asset is submitted (AST-R-077). Options are refusal, rewrite or adjustment. Under C3 the engine posts a linked adjustment from stock to the asset, and the schedule is replaced from the current period; booked depreciation stays. By default the difference is spread over the remaining life; the user may choose to catch up at once when recording the change. [decision AST-3]
6. Design decision: posted asset documents keep their figures. A split scales the original asset's values, a value adjustment adds to header and book figures, and consumed values are recalculated on every save (AST-R-067, AST-R-097, AST-R-071). Recalculation is for drafts only; after posting, values are read from the register built from events.
7. Design decision: revaluation and impairment differ. The source has one value adjustment posted to a difference account (AST-R-094 to AST-R-097). The accounting standards treat surplus, loss and impairment differently. Options are one event with user-chosen accounts or separate events. We use separate events with a surplus sub-ledger per asset.
8. Design decision: income-tax depreciation is by block. The source computes a written-down value per asset (AST-R-045, AST-R-046), while the [fixed assets workflow](/workflows/fixed-assets/#depreciation-in-layers) requires blocks. For block assets compute from pack rates and show asset shares as memos. Apply the separate power undertaking path where relevant. [review S2-33]
9. Design decision: a branch change is a posting. The source movement changes location and custodian only (AST-R-087). Under branch balancing the balances must move too. Options are a dimension report only or a journal. We post the transfer when branch or a balancing dimension changes.
10. Design decision: history is never deleted. Deleting a draft asset also runs a clean-up that can delete ledger rows of cancelled documents (AST-R-025). Drafts may be deleted; nothing posted may.
11. Design decision: stored project totals are projections. Events rewrite project, task and timesheet totals directly, skipping validation, and a daily job can stop at one failure (AST-R-113, AST-R-114). We derive totals from posted documents and journals.

## Settings and rule-pack parameters

| Setting | Level | Default |
|---|---|---|
| Automatic depreciation run; failure notice role | Entity | On; accountant |
| Capitalisation threshold; bills create assets; group units | Entity, category | By template |
| Work in progress used | Category | Off |
| Method, life, residual, frequency per layer | Category, asset | By template |
| Daily or shift-based depreciation (shift-based is built after the standard methods [decision AST-8]) | Asset book | Off |
| Revaluation model used (offered alongside the cost model) | Entity, category | Cost model [decision AST-2] |
| Tax layer posting: at year end, or also monthly as provisional | Entity | At year end [decision AST-1] |
| Allocate timesheet cost from payroll to projects (management layer allocation rule) | Entity | Off [decision AST-6] |
| Revenue recognition basis per contract type | Entity, project | On billing |
| Project progress method | Project | Task completion |
| Time overlap checks; stop stays available [decision F2] | Entity | On, at warn |

| Rule-pack parameter | Used for |
|---|---|
| Useful lives and residual limits under company law | Statutory schedules |
| Income-tax blocks, rates and part-year rule | Tax layer |
| Input tax credit on capital goods: eligibility, later reversal on disposal | Tax engine at acquisition and disposal |
| Tax on sale, scrap and transfer of assets | Disposal events |
| Borrowing cost capitalisation conditions | Qualifying interest |
| Accounting framework for leases, revaluation and impairment | Which events apply. The revaluation model is offered alongside the cost model [decision AST-2], and leases stay in the core workflow [decision AST-7] |

## Operations for API and MCP

| Operation | Kind | What it does |
|---|---|---|
| `asset.register`, `asset.explain` | query | Register and how a carrying value was reached |
| `asset.preview`, `.commit` | preview, commit | Create and commission |
| `asset.capitalise.preview`, `.commit` | preview, commit | Consume stock, assets, services or work in progress |
| `asset.depreciation.preview`, `.commit` | preview, commit | Run by layer and date |
| `asset.revalue.*`, `asset.impair.*` | preview, commit | Value changes |
| `asset.transfer.*`, `asset.split.*`, `asset.repair.*` | preview, commit | Movement, split, repair |
| `asset.dispose.*`, `asset.restore.*` | preview, commit | Sale, scrap, restore |
| `asset.maintenance.log.preview`, `.commit` | preview, commit [review S2-35] | Record upkeep (optional feature, built later [decision AST-4]) |
| `project.preview`, `.commit`; `project.task.*` | preview, commit | Projects, with contract, variation, reservation and handover versions, and tasks |
| `project.measurement.preview`, `.commit` | preview, commit | Measurement or certificate, by line, with the difference from the last one |
| `timesheet.preview`, `.commit` | preview, commit | Time |
| `project.bill.propose.preview`, `.commit` | preview, commit [review S2-35] | Proposed invoice from unbilled time or milestones |
| `project.recognise.preview`, `.commit` | preview, commit | Unbilled revenue run |
| `project.cost`, `asset.reconcile` | query | Costing and ties |

Routes, MCP tools, permissions, retry rules and events of these operations are in the [operation catalogue](/ai/operation-catalogue/), which is the single source for names.

## Working beside an external feed

| Situation | Behaviour |
|---|---|
| Assets kept outside | Module off. The outside system sends depreciation and disposal values as feed events or [journals](/workflows/journals-and-adjustments/) |
| Module on | A feed for the asset stream that arrives from the cut-over date for the branches whose source is the module [decision MC-4] is kept as evidence and is not posted by the feed. A value it shows that the register does not hold is proposed to the module [review S2-35] |
| Project or time tool outside | It sends the [billable time feed](/core/external-subledgers/#detailed-rules); the project stays a core dimension |
| Feed to module | On any date; a date other than a period start is a check at level ask for a reason [decision SWEEP-R1-6]. On that date, load the register with cost, depreciation and remaining life per layer and the tax blocks; tie to control accounts. No history is reposted |
| Module to feed | Run depreciation to the boundary, reconcile, export the register, switch the stream. History stays. A switch with documents still open is allowed with a reason: they are finished or cancelled in the core, and balances move by the cut-over entry [decision SWEEP-R2-11] |

## Measurement and resource allocation

[module: assets and projects] MOD-AST-R-005, MOD-AST-R-007 and MOD-AST-R-014 use [DOC-04](/core/documents/), [J019 to J022](/core/posting-rule-catalogue/) and [rights](/core/open-items/#rights-and-deductions) for works, government suppliers, equipment hire and installers.

1. [module: assets and projects] Version scope, priced variation, saleable component, reservation interval, milestone demand and handover evidence. Warn on overlapping reservations, route competing proposals to review and attach defect tasks to delivered shares. Specialist property operations stay external.
2. [module: assets and projects] `project.bill.propose` locks the prior cumulative measure version and previews the difference by priced line. Store observed, certified, disputed, invoiced and paid shares and their dates separately. Map running-account certificates many to many to tax invoice lines. Age work from measurement, certification delay from submission, AR from due date and retention from release milestone. A revised certificate adjusts only the difference. Never release earned cost or rights twice.
3. [module: assets and projects] For management reports version the allocation of each original expense across active intervals, usage or distance. Assign unused capacity to an idle pool. Tie active plus idle to the source and preserve the earlier report cut. Warn on zero basis and offer manual shares. These splits create no statutory expense.

[pack] Supply measurement units, milestone names, certificate format, defect windows, usage basis and reports. Ask for a reason on contested beneficiary releases.

## Requirements

| Id | Requirement | Basis |
|---|---|---|
| MOD-AST-R-001 | Asset and project actions post only through events | C1 |
| MOD-AST-R-002 | A retried run or event books no schedule row, capitalisation or reversal twice | C1, AST-R-056 |
| MOD-AST-R-003 | No posted journal is rewritten by split, disposal, restore or cancellation | C2 |
| MOD-AST-R-004 | A change in stock cost consumed into an asset posts linked adjustments and replaces the schedule from the current period. The depreciation difference is spread over the remaining life by default, or caught up at once if the user chooses when recording the change [decision AST-3] | C3, AST-R-077 |
| MOD-AST-R-005 | Register, work in progress, surplus and contract balances reconcile to their control accounts by layer | C4 |
| MOD-AST-R-006 | Assets, projects, locations, custodians and items use shared masters by the same identifier | C5 |
| MOD-AST-R-007 | Asset and project documents use core states, numbering and approvals; statuses are derived | C6 |
| MOD-AST-R-008 | Tax on purchase, sale, scrap and transfer comes from the tax engine | C7 |
| MOD-AST-R-009 | Lives, rates, blocks and part-year rules required by law are read from the pack | C10 |
| MOD-AST-R-010 | Company-law depreciation posts in the statutory layer; income-tax differences post by block or applicable exception in the tax layer [review S2-33], at year end by default or also monthly as provisional [decision AST-1] | [Fixed assets](/workflows/fixed-assets/#depreciation-in-layers), C1 |
| MOD-AST-R-011 | A schedule row uses the first period open to that actor on or after its date [review S2-35] with the schedule date as reference, shown in preview | Design decision: locks are not bypassed and no charge is skipped |
| MOD-AST-R-012 | A branch change moves cost and accumulated balances with balanced branches | C4, [ledger kernel](/core/ledger-kernel/#invariants) |
| MOD-AST-R-013 | Billable time is billed once; billing state is derived from invoice links | C1, AST-R-155 |
| MOD-AST-R-014 | Unbilled revenue posts cumulative earned less recognised, under a stated policy per contract type | C1, [catalogue](/core/posting-rule-catalogue/) |
| MOD-AST-R-015 | Time cost never posts wages a second time. The optional management layer allocation rule only moves payroll cost to projects [decision AST-6] | C8 |
| MOD-AST-R-016 | Every write has a preview showing journals by layer, stock entries and the new schedule | C9 |
| MOD-AST-R-017 | Enabling loads the register and tax blocks with a zero-difference tie. A date inside a period, or an unmet need, is a check at level ask for a reason [decision SWEEP-R1-6] | C8 |
| MOD-AST-R-018 | A feed of asset values and the module cannot both post for one entity, branch and business date [decision MC-4] [review S2-35] | C8 |

## Decisions taken

1. Post tax-layer block depreciation monthly (provisional) or only at year end?

   Decision (27 December 2026): At year end by default. A monthly provisional posting is an option. [decision AST-1]

2. Is the revaluation model offered in the first release?

   Decision (27 December 2026): It is offered, alongside the cost model. [decision AST-2]

3. When a late cost changes an asset, catch up the missed depreciation at once or spread it over remaining life?

   Decision (27 December 2026): Spread it over the remaining life by default. The user may choose to catch up at once when recording the change. [decision AST-3]

4. Are maintenance plans in the first release?

   Decision (27 December 2026): Maintenance plans are an optional feature, built later. [decision AST-4]

5. Should projects be a separate module switch from fixed assets?

   Decision (27 December 2026): Yes, they are separate switches. [decision AST-5]

6. Should timesheet cost be allocated to projects in the management layer from payroll?

   Decision (27 December 2026): It is offered as an allocation rule, off by default. [decision AST-6]

7. Are leases part of this module?

   Decision (27 December 2026): Leases stay in the core workflow, available with or without the module. The module may add lease-asset records later. [decision AST-7]

8. Is shift-based depreciation needed at launch?

   Decision (27 December 2026): It is offered as a method and built after the standard methods. [decision AST-8]
