---
title: "Fixed assets and projects module"
description: "Asset life cycle and depreciation by book layer, and project costing and billing, on top of the kernel."
sidebar:
  order: 6
---

This page says how fixed assets and projects attach to our kernel. The behaviour is in the [assets and projects domain specification](/domain-specs/assets-projects/) (requirement prefix AST). The [module contract](/modules/module-contract/) is binding. The [fixed assets workflow](/workflows/fixed-assets/) already sets the accounting.

## Purpose and boundary

| Inside the module | Left elsewhere |
|---|---|
| Asset register, categories, books, depreciation schedules | Journals, layers, period locks: kernel |
| Capitalisation from a purchase, from work in progress and from consumed stock, assets and services | Purchase bills and sales invoices: core and [selling and buying](/modules/trade/) |
| Revaluation, impairment, repair, movement, maintenance, split, sale and scrap | Stock movements and valuation: [inventory](/modules/inventory/) and the kernel |
| Projects, tasks, timesheets, activity rates, project costing, billing proposals, unbilled revenue | Project as a dimension, budgets, receivables: core. Pay: [payroll](/modules/payroll-and-hr/) |
| Leases only as far as the workflow page defines them | Deferred tax computation: core tax and close |
| Industry job cards, site progress and retention patterns | [Sector packs](/sectors/) |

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
| Requires | The core only |
| Uses when enabled | Inventory, selling and buying, payroll and HR |
| Without them | Assets come from core bills and are sold on core invoices; repair parts and stock capitalisation are unavailable; timesheets name people who are not employees |
| Enable assets | From a period start. Needs category accounts, a register with cost, accumulated depreciation and remaining life per asset and layer, tax block opening values, and a tie-out |
| Enable projects | Any period start. Opening contract assets and unbilled amounts must be loaded |
| Asset source | No feed of asset journals may cover that date for the entity |
| Disable | From a period boundary, with no open asset document or unbilled time, and asset and contract balances zero or handed to a feed |

## Records

| Record owned by the module | Defined in |
|---|---|
| Asset, asset category, book terms, depreciation schedule and row, asset activity | [Assets and projects](/domain-specs/assets-projects/), [part 2](/domain-specs/assets-projects-2/) |
| Capitalisation, repair, movement, maintenance plan and log, value adjustment, shift allocation | [Part 3](/domain-specs/assets-projects-3/) |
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
| Maintenance plan and log | planned, overdue, completed | None | None | AST-R-089 to AST-R-093 |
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
| Capitalising consumed items (proposed) | A capitalisation posts | Asset cost or work in progress; accumulated depreciation of a consumed asset / inventory, consumed asset cost, service expense | Cancel; stock is reversed |
| Depreciation (`J089`) | A run posts an asset's row | Depreciation expense / accumulated depreciation | Reverse that row |
| Tax layer adjustment (proposed) | A tax block is computed or changes | Depreciation expense / accumulated depreciation, tax layer, for tax charge less statutory charge; the reverse if lower | Post the difference |
| Transfer between branches (proposed) | A movement changes branch | Destination cost and source accumulated depreciation / source cost and destination accumulated depreciation, with inter-branch lines | Reverse movement |
| Transfer across registrations or entities | Same, where it is a supply | A sale and a purchase, with tax from the tax engine | Credit note |
| Revaluation (proposed) | An approved valuation posts | Up: asset cost / revaluation surplus, or gain that reverses an earlier loss. Down: surplus, then revaluation loss / asset cost | Reverse |
| Impairment and reversal (proposed) | An approved assessment posts | Impairment loss / accumulated impairment; reversal the other way, capped | Reverse |
| Sale (`J090`, `J091`) | The sales invoice that names the asset posts | Receivable + accumulated balances (+ loss) / asset cost + output tax (+ gain) | Credit note or cancel |
| Scrap (`J092`) | A scrap is approved | Accumulated balances + loss / asset cost; input tax review by the tax engine | Restore |
| Repair capitalised (proposed) | A completed repair that adds value posts | Asset cost / inventory and repair expense | Cancel the repair |
| Repair parts expensed (proposed) | A repair that adds no value uses parts | Repair expense / inventory | Cancel |
| Split (proposed) | Part of a quantity becomes its own asset | New asset cost and old accumulated depreciation / old asset cost and new accumulated depreciation | Reverse |
| Over-time progress and progress bill (`J019` to `J021`) | A recognition run; a bill | Contract asset / contract revenue; then receivable / contract asset | Reverse; next run posts the cumulative difference |
| Expected contract loss (`J022`) | Approved estimate | Loss expense / loss provision | Reverse or re-estimate |
| Project invoice (`J002`, `J012`, `J014`) | A billing proposal is posted as an invoice | As the catalogue | Credit note |

### Depreciation by layer

| Layer | Computed on | Posted |
|---|---|---|
| Statutory (company law) | Each asset or component, from the active schedule | Every run, `J089` |
| Tax (income tax) | Each block, from pack rates and the block register | The difference from statutory, in the tax [layer](/core/dimensions-and-books/#layers-one-ledger-several-views) |
| Management | Each asset, if wanted | The difference from statutory, in the management layer |

Schedules are plans. Only a run posts. Each asset commits on its own, a failure does not undo others, and a rerun books nothing twice ([runs](/core/posting-engine/#runs-that-post-many-journals)). If a row's date is locked, it posts in the first open period and keeps the schedule date as a reference.

### Timesheets to billing and unbilled revenue

~~~mermaid
flowchart LR
  TS["Approved billable time"] --> UB["Unbilled time list"]
  UB --> P["Proposed invoice"]
  P --> INV["Posted invoice J002"]
  UB -->|"period end, if recognised"| CA["Contract asset J019"]
  CA -->|"when billed J020"| INV
~~~

The module sends the same billable time entry that the [billable time feed](/workflows/sales-and-receivables/#billable-time) accepts, billed once only. Whether unbilled work is revenue is a policy per contract type. A recognition run posts cumulative earned less already recognised, so a rerun posts only the difference. Time cost from activity rates is a project report. It posts no journal, because wages reach the ledger through payroll.

### Proposed additions to the posting catalogue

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
| Contract asset | Recognised less billed, per project and contract |
| Capital creditors and retention | Core payables sub-ledger (not this module's) |

- Asset and work in progress lines carry the asset or project reference. These accounts accept only module events, bills coded to them through the module, opening entries and reversals. They carry no party, so invariant K6 applies to them as the [contract](/modules/module-contract/#control-accounts-and-reconciliation) reads it.
- The reconciliation report gives, per account, layer and date: register, ledger, difference and the entries behind it; plus the tax block register against statutory plus tax layers.
- Close checklist task: depreciation run for every due row in every layer in use, no failed row, zero differences, work in progress aged, recognition run done or waived, unbilled time reviewed.

## Adoption of the domain specification

"Read" means the full requirement text was read. "Scanned" means the opening of each requirement and every sentence about cancelling, rewriting, rebuilding or removing records were read; scanned groups need a closer review before build.

| Capability group | Ids | Verdict | Depth |
|---|---|---|---|
| Numeric rules, categories, accounts | AST-R-001 to AST-R-003 | Adopted. Changed: AST-R-001 missing amounts are refused and rounding is the platform rule (K11); AST-R-003 accounts by role (C1) | Scanned |
| Registration, checks, submission | AST-R-004 to AST-R-023, AST-R-027 to AST-R-029 | Adopted. Changed: AST-R-021 and AST-R-022 use commissioning events, not ledger searches (C1) | Scanned |
| Cancel, delete, status | AST-R-024 to AST-R-026 | Changed: cancellation reverses; AST-R-025 deletes no posted row (C2) | Scanned |
| Schedules and calculation | AST-R-030 to AST-R-044, AST-R-047 to AST-R-052 | Adopted. Active schedules are replaced, not edited | Scanned |
| Income tax written-down value | AST-R-045, AST-R-046 | Changed: computed per block from the pack (C10) | Scanned |
| Depreciation booking | AST-R-053 to AST-R-057 | Changed: run through the posting engine (C1) | Scanned |
| Scrap, sale, restore | AST-R-058 to AST-R-064 | Adopted; reversals by stored lines (C2) | Scanned |
| Tax-year cancellation on disposal | AST-R-065 | Not adopted (C2) | AST-R-065 read |
| Split | AST-R-066, AST-R-067 | Adopted | Scanned |
| Split journal rewrite | AST-R-068 | Replaced by a transfer journal (C2) | Read |
| Capitalisation | AST-R-069 to AST-R-078 | Adopted. Changed: AST-R-076 reverses; AST-R-077 becomes adjustments (C2, C3) | Scanned |
| Repair | AST-R-079 to AST-R-085 | Adopted; reversal of stored entries (C2) | Scanned |
| Movement and locations | AST-R-086 to AST-R-088 | Changed: a branch change posts (C4, core branch balancing) | Scanned |
| Maintenance | AST-R-089 to AST-R-093 | Adopted | Scanned |
| Value adjustment | AST-R-094 to AST-R-097 | Changed: split into revaluation and impairment | AST-R-097 read; rest scanned |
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
5. Design decision: late stock cost flows into the asset. A repost changes a capitalisation and is refused once the asset is submitted (AST-R-077). Options are refusal, rewrite or adjustment. Under C3 the engine posts a linked adjustment from stock to the asset, and the schedule is replaced from the current period; booked depreciation stays.
6. Design decision: posted asset documents keep their figures. A split scales the original asset's values, a value adjustment adds to header and book figures, and consumed values are recalculated on every save (AST-R-067, AST-R-097, AST-R-071). Recalculation is for drafts only; after posting, values are read from the register built from events.
7. Design decision: revaluation and impairment differ. The source has one value adjustment posted to a difference account (AST-R-094 to AST-R-097). The accounting standards treat surplus, loss and impairment differently. Options are one event with user-chosen accounts or separate events. We use separate events with a surplus sub-ledger per asset.
8. Design decision: income-tax depreciation is by block. The source computes a written-down value per asset (AST-R-045, AST-R-046), while the [fixed assets workflow](/workflows/fixed-assets/#depreciation-in-layers) requires blocks. We compute on blocks from pack rates; an asset-wise figure is shown only as a memo.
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
| Daily or shift-based depreciation | Asset book | Off |
| Revaluation model used | Entity, category | Cost model |
| Revenue recognition basis per contract type | Entity, project | On billing |
| Project progress method | Project | Task completion |
| Time overlap checks | Entity | On |

| Rule-pack parameter | Used for |
|---|---|
| Useful lives and residual limits under company law | Statutory schedules |
| Income-tax blocks, rates and part-year rule | Tax layer |
| Input tax credit on capital goods: eligibility, later reversal on disposal | Tax engine at acquisition and disposal |
| Tax on sale, scrap and transfer of assets | Disposal events |
| Borrowing cost capitalisation conditions | Qualifying interest |
| Accounting framework for leases, revaluation and impairment | Which events are offered |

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
| `asset.maintenance.log` | commit | Record upkeep |
| `project.preview`, `.commit`; `project.task.*` | preview, commit | Projects and tasks |
| `timesheet.preview`, `.commit` | preview, commit | Time |
| `project.bill.propose` | commit | Proposed invoice from unbilled time or milestones |
| `project.recognise.preview`, `.commit` | preview, commit | Unbilled revenue run |
| `project.cost`, `asset.reconcile` | query | Costing and ties |

## Working beside an external feed

| Situation | Behaviour |
|---|---|
| Assets kept outside | Module off. The outside system sends depreciation and disposal values as feed events or [journals](/workflows/journals-and-adjustments/) |
| Module on | A feed for the asset stream is refused from the cut-over date |
| Project or time tool outside | It sends the [billable time feed](/core/external-subledgers/#detailed-rules); the project stays a core dimension |
| Feed to module | At a period start, load the register with cost, depreciation and remaining life per layer and the tax blocks; tie to control accounts. No history is reposted |
| Module to feed | Run depreciation to the boundary, reconcile, export the register, switch the stream. History stays |

## Requirements

| Id | Requirement | Basis |
|---|---|---|
| MOD-AST-R-001 | Asset and project actions post only through events | C1 |
| MOD-AST-R-002 | A retried run or event books no schedule row, capitalisation or reversal twice | C1, AST-R-056 |
| MOD-AST-R-003 | No posted journal is rewritten by split, disposal, restore or cancellation | C2 |
| MOD-AST-R-004 | A change in stock cost consumed into an asset posts linked adjustments and replaces the schedule from the current period | C3, AST-R-077 |
| MOD-AST-R-005 | Register, work in progress, surplus and contract balances reconcile to their control accounts by layer | C4 |
| MOD-AST-R-006 | Assets, projects, locations, custodians and items use shared masters by the same identifier | C5 |
| MOD-AST-R-007 | Asset and project documents use core states, numbering and approvals; statuses are derived | C6 |
| MOD-AST-R-008 | Tax on purchase, sale, scrap and transfer comes from the tax engine | C7 |
| MOD-AST-R-009 | Lives, rates, blocks and part-year rules required by law are read from the pack | C10 |
| MOD-AST-R-010 | Company-law depreciation posts in the statutory layer; income-tax differences post by block in the tax layer | [Fixed assets](/workflows/fixed-assets/#depreciation-in-layers), C1 |
| MOD-AST-R-011 | A locked schedule date posts in the first open period with the schedule date as reference, shown in preview | Design decision: locks are not bypassed and no charge is skipped |
| MOD-AST-R-012 | A branch change moves cost and accumulated balances with balanced branches | C4, [ledger kernel](/core/ledger-kernel/#invariants) |
| MOD-AST-R-013 | Billable time is billed once; billing state is derived from invoice links | C1, AST-R-155 |
| MOD-AST-R-014 | Unbilled revenue posts cumulative earned less recognised, under a stated policy per contract type | C1, [catalogue](/core/posting-rule-catalogue/) |
| MOD-AST-R-015 | Time cost never posts wages a second time | C8 |
| MOD-AST-R-016 | Every write has a preview showing journals by layer, stock entries and the new schedule | C9 |
| MOD-AST-R-017 | Enabling loads the register and tax blocks with a zero-difference tie | C8 |
| MOD-AST-R-018 | A feed of asset values and the module cannot both post for one entity and period | C8 |

## Open decisions for the product owner

| Number | Question | Recommendation |
|---|---|---|
| 1 | Post tax-layer block depreciation monthly (provisional) or only at year end | At year end, with an optional period estimate for deferred tax |
| 2 | Is the revaluation model offered in the first release | No; cost model and impairment first |
| 3 | When a late cost changes an asset, catch up the missed depreciation at once or spread it over remaining life | Spread it; it follows from replacing the schedule |
| 4 | Are maintenance plans in the first release | Later; no ledger effect |
| 5 | Should projects be a separate module switch from fixed assets | Yes; they share a page but few records |
| 6 | Should timesheet cost be allocated to projects in the management layer from payroll | Offer it as an allocation rule, off by default |
| 7 | Are leases part of this module | No in the first release; the workflow keeps them |
| 8 | Is shift-based depreciation needed at launch | Later |
