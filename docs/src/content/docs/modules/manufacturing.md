---
title: "Manufacturing module"
description: "Bills of material, production, work in progress and job work on top of the inventory module and the kernel."
sidebar:
  order: 4
---

[module: manufacturing] Operational records and actions under the [module contract](/modules/module-contract/). [core] Shared documents, tax, ledger entries and dated statutory parameters.

This page says how manufacturing attaches to our kernel. The behaviour is in the [manufacturing domain specification](/domain-specs/manufacturing/) (requirement prefix MFG) and in the subcontracting parts of [inventory documents](/domain-specs/inventory-documents/) (prefix STK) and the [inventory core](/domain-specs/inventory-core/) (prefix INV). The [module contract](/modules/module-contract/) is binding.

## Purpose and boundary

The module tells a business what it plans to make, what went into production, what came out and what it cost. It also covers job work in both directions: our material processed by a job worker, and a customer's material processed by us.

| Inside the module | Left elsewhere |
|---|---|
| Bills of material, operations, routings, workstations, downtime | Items, units, locations: core and [inventory](/modules/inventory/) |
| Forecasts, master schedule, production plans, material requirements | Stock ledger, valuation, batches, serials, reservations: kernel and inventory |
| Work orders, job cards, material issue, output, disassembly, scrap and by-products | Purchase and sales orders, bills, invoices: [selling and buying](/modules/trade/) and core |
| Job work orders and receipts, material held at or by another party | Tax on job work and movement documents: [tax engine](/core/tax-engine/) |
| Applied labour and overhead cost, production variance | Pay calculation and actual wage cost: [payroll](/modules/payroll-and-hr/) or its feed |
| Recipe defaults, expected yields and batch templates | [Sector packs](/sectors/) |

Material requirements planning and product design import are optional features. They are built after bills, work orders, costing and job work. [decision MFG-6]

## Dependencies

~~~mermaid
flowchart LR
  CORE["Core masters, documents, posting and tax engines"] --> MFG["Manufacturing"]
  INV["Inventory"] -.->|"recommended: stock, batches, reservations"| MFG
  PAY["Payroll and HR"] -.->|"labour cost"| MFG
  TRD["Selling and buying"] -.->|"job work orders and bills, sales order demand"| MFG
  SL[("Stock ledger")] -.->|"with inventory"| MFG
  MFG --> SEC["Sector packs that make goods"]
~~~

| Rule | Detail |
|---|---|
| Requires | The core only [decision OPUS-7] |
| Uses: Inventory (recommended) | Turning this module on without inventory is allowed, as a check at level ask for a reason. The user sees the list below and may turn inventory on in the same step [decision OPUS-7] |
| Other modules used when enabled | Payroll and HR for labour rates and actual cost; selling and buying for sales order demand, subcontracting purchase orders and job work bills |
| Without selling and buying | In-house production works. Outward and inward job work documents, and order-driven planning, are unavailable |
| Enable | On any date; a date other than a period start is a check at level ask for a reason, and so is an unmet need below. Offer inventory in the same step or continue [without inventory](#without-inventory) [review S2-15] [decision OPUS-7] [decision SWEEP-R1-6]. Needs work in progress accounts, at least one work in progress location, recovery and variance accounts, and opening balances for open work and for material held by job workers |
| Production cost source | The production cost stream of the entity must not be a feed from that date for any branch that uses the module [decision MC-4] |
| Disable | On any date. The check looks for a period boundary, no open work order, job card or job work order, and zero balances in work in progress and at job workers, or both handed to a feed at equal value. It is a check at level ask for a reason by default; an entity may raise or lower it. A user who gives a reason may still disable. Open documents stay readable and are finished or cancelled in the core, and balances move by the cut-over entry. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision SWEEP-R2-11] [decision SWEEP-R1-6] Disabling inventory while this module is enabled is the same check [decision SWEEP-R1-6]. If it goes ahead, this module keeps working with the core documents; its features that need inventory are switched off and listed in the warning [decision SWEEP-R1-6], as under [without inventory](#without-inventory) |

### Without inventory

Manufacturing may run with inventory off. This is a check at level ask for a reason, and the entity may turn inventory on later on any date. [decision OPUS-7]

| Works on the core alone | Lost until inventory is on |
|---|---|
| Bills of material, operations, routings, workstations and versions | Stock quantities by item and location, and the stock ledger behind them |
| Work orders and job cards with planned and actual quantities, as records | Issue, consumption and receipt valued by the engine; output value computed from actual consumption (`J146.1`, `J149`) |
| Labour and overhead applied to an order as amounts (`J147`, `J148`) | Batches, serials, expiry and trace from output back to input |
| Material and output value entered as an amount by a person or a [stock valuation feed](/core/external-subledgers/#stock-valuation-movement), marked as entered | Reservations, shortages, negative stock checks and material requirements against stock on hand |
| Order cost report from the amounts entered, and residual at close | Material held at job workers as quantity and age, stock counts, scrap and by-product stock, and the stock-to-ledger tie for the three production accounts |

Amounts entered this way post through core [journals](/workflows/journals-and-adjustments/) with the order as reference. Nothing is shown as a stock figure. When inventory is turned on, opening stock and open work come in through the cut-over entry, so no amount is counted twice.

## Records

| Record owned by the module | Defined in |
|---|---|
| Bill of materials with component, operation and secondary lines; flattened material list; product design; bulk update run | [Manufacturing](/domain-specs/manufacturing/) |
| Sales forecast, master schedule, lead time record, production plan | [Manufacturing](/domain-specs/manufacturing/) |
| Work order, job card, time log | [Manufacturing](/domain-specs/manufacturing/) |
| Operation, routing, workstation and type, cost component, plant floor, downtime | [Manufacturing](/domain-specs/manufacturing/) |
| Subcontracting bill of materials, job work order, job work receipt, inward job work order | [Manufacturing](/domain-specs/manufacturing/), [inventory documents](/domain-specs/inventory-documents/) |
| Production order cost sub-ledger (cost booked to each order and not yet in output) | This page |

The manufacturing page also lists blanket orders (MFG-R-094, MFG-R-095). Their document belongs to [selling and buying](/modules/trade/) as the blanket agreement; manufacturing does not keep a second one.

| Shared master extended | What manufacturing adds | Defined in |
|---|---|---|
| Item | Default bill, manufactured and subcontracted flags, production allowances, lead times | [Manufacturing](/domain-specs/manufacturing/) |
| Location | Work in progress, scrap and job worker locations with their stock accounts | [Manufacturing](/domain-specs/manufacturing/), [inventory](/modules/inventory/) |
| Party | Job worker and material-supplying customer, with the location that holds the material | [Inventory documents](/domain-specs/inventory-documents/) |
| Dimension | Work order and job card references on stock entries and journals | [Manufacturing](/domain-specs/manufacturing/) |

## Documents

All postable documents follow the [core lifecycle](/core/documents/#lifecycle). The statuses of the domain specification are derived sub-states (C6).

| Document | Sub-states | Stock ledger effect | General ledger effect | Requirement ids |
|---|---|---|---|---|
| Bill of materials | active, default | None | None | MFG-R-001 to MFG-R-021 |
| Product design (optional, built later [decision MFG-6]) | in progress, completed, failed, superseded | None | None | MFG-R-022 to MFG-R-027 |
| Production plan | material requested, in process, completed, closed | None; holds availability | None | MFG-R-031 to MFG-R-048 |
| Work order | not started, stock reserved, in process, completed, stopped, closed | None; holds availability | None, except the residual written off at close | MFG-R-049 to MFG-R-059 |
| Job card | open, work in progress, on hold, completed | None itself | Applied labour and overhead | MFG-R-068 to MFG-R-081 |
| Material transfer to production | none | Out of store, into the work in progress location | Between the two stock accounts | MFG-R-060 to MFG-R-064 |
| Material return from production | none | The reverse | The reverse | MFG-R-063, STK-R-022 |
| Material consumption | none | Out of work in progress location | Material stock to order cost | MFG-R-065, STK-R-024, STK-R-025 |
| Manufacture entry | none | Inputs out if not already consumed; finished, co-product and scrap in | Order cost to finished stock | MFG-R-065, MFG-R-083 to MFG-R-085, STK-R-027, STK-R-028, STK-R-042 |
| Disassembly | none | Finished out, components in | The reverse of manufacture at source values | MFG-R-066, STK-R-029 to STK-R-032 |
| Job work order (outward) | open, material transferred, partly received, completed, closed | None; may reserve | None | MFG-R-096 to MFG-R-100 |
| Dispatch to and return from job worker | none | Transfer to or from the job worker location | Between stock accounts | MFG-R-101, STK-R-023, STK-R-060 to STK-R-064 |
| Job work receipt and its return | completed, return issued | Consumption at the job worker; goods and secondary items in | Processed stock against material at job worker and charges | MFG-R-102 to MFG-R-108 |
| Inward job work order | open, ongoing, produced, delivered, returned, closed | None | None | MFG-R-110, MFG-R-113 |
| Customer material receipt and return; delivery of processed goods | none | Customer-owned quantity at zero value; delivery of processed goods carries our added cost | None for customer material; cost of goods sold on delivery | MFG-R-111, MFG-R-112, STK-R-066 to STK-R-068 |

A bill of materials saved with a zero quantity, which is a check at level warn, has no per-unit cost. The cost shows as not available, and an exception (an item on a list that someone must look at and clear) asks for the quantity. [decision SWEEP-R2-1]

## Events sent to the posting engine

Every event carries entity, branch, posting date and time, source document, version and line, work order or job work order, job card where there is one, item, quantity, locations, batch and serial numbers, dimensions and the idempotency key. Inputs carry no value: the engine values them.

[review S2-13] Event journals and examples below show perpetual books. In periodic mode keep the same quantities and order costs. Expense purchases, job charges, wages and overhead once. Omit internal conversion, stock transfers and recovery pairs in the general ledger. Reclassify abnormal waste out of the corresponding expense once. At close use [J227 for physical stock and J227.1 for unfinished order cost](/core/posting-rule-catalogue/#periodic-unfinished-orders) against inventory change. Reconcile both to their respective ledgers. Never include unconsumed floor material in order cost.

[review S2-72] For each periodic order reconciliation show opening, eligible consumption, applied conversion, amounts released to output, waste, residuals and remaining cost. Compare that target with the assigned balance in `wip_order` including earlier closes. For a rise debit `wip_order` and credit inventory change. Reverse the direction for a fall. Keep unmatched manual amounts in the reconciliation as exceptions. Recheck the version of both balances at commit. A target of 120 against 80 assigned and 5 unmatched adds 40 once and shows 5 outstanding. Assigning that 5 later reduces the required net adjustment by 5 if the target is unchanged.

Work in progress is held in two places, each with one ledger behind it:

| Role | What it holds | Ledger behind it |
|---|---|---|
| `wip_material` | Material issued to the shop floor and not yet consumed | Stock ledger, at work in progress locations |
| `wip_order` | Consumed material and applied conversion cost of orders, not yet in output | Production order cost sub-ledger |

~~~mermaid
flowchart LR
  STORE["Store inventory"] -->|"issue J146.1"| WM["wip_material"]
  WM -->|"consumption"| WO["wip_order"]
  REC["Labour and overhead recovery"] -->|"J147, J148"| WO
  WO -->|"output J149"| FG["Finished, semi-finished and scrap inventory"]
  WO -->|"residual at close"| VAR["production_variance"]
~~~

| Event | Raised when | Extra facts | Posting by role (debit / credit) | Reversal |
|---|---|---|---|---|
| Material issued (`J146.1`) | Transfer to production posts | Order requirement line | `wip_material` / raw material inventory | Return transfer, or cancel |
| Material consumed [decision CAT] | A consumption or manufacture entry posts | Location consumed from | `wip_order` / `wip_material`, or / the store account if not transferred first | Cancel the entry |
| Labour applied (`J147`) | A job card or manufacture entry books operation time | Minutes, rate, workstation, cost component | `wip_order` / `labour_recovery` | Cancel the card or entry |
| Overhead applied (`J148`) | Same, or a non-stock bill line is prorated | Basis and rate | `wip_order` / `overhead_recovery` | Same |
| Production received (`J149`) | A manufacture entry posts | Finished quantity, process loss | Finished or semi-finished inventory / `wip_order` | Cancel the entry |
| Secondary item received [decision CAT] | Same entry has co-products, by-products or scrap | Valuation type and basis | Item inventory / `wip_order` | Cancel the entry |
| Abnormal production loss (`J151`) | Loss is classed as abnormal: by default the part above the bill's planned loss percentage; the user may reclassify any loss with a reason. Where the bill states no planned loss percentage, a loss is normal by default and the user may classify it as abnormal, with a reason [decision MFG-2] | Reason, operation | `abnormal_waste` / `wip_order`, or / the inventory lost. Input tax review by the tax engine | Cancel the loss record |
| Order cost residual [decision CAT] | A work order or job work order is closed with cost left | Residual, reason | `production_variance` / `wip_order`, or the reverse. For late actual operation cost the entity may choose to revalue earlier output instead [decision MFG-1] | Reopen the order |
| Standard cost output variance [decision CAT] | Output of a standard cost item posts | Standard and actual | Inventory at standard / `wip_order` at actual, difference to `production_variance` | Cancel the entry |
| Disassembly [decision CAT] | A disassembly posts | Source manufacture entry | Component inventory / finished inventory, at source values | Cancel |
| Job work dispatch (`J154`) | Material leaves for the job worker | Job worker, challan facts | `stock_at_job_worker` / materials | Return from job worker, or cancel |
| Job work receipt, not yet billed [decision CAT] | Processed goods are accepted and no bill has come | Consumption, charge at order rate | Processed inventory / `stock_at_job_worker` + goods received not billed | Cancel the receipt, or post a return receipt |
| Job work receipt with bill (`J155`) | Goods and the conversion bill post together | Supplier bill, tax lines | Processed inventory + input tax / `stock_at_job_worker` + payable | Cancel |
| Job charge billed later (`J034`) | The job worker's bill posts | Receipt line | Goods received not billed + input tax / payable | Cancel the bill |
| Under-absorbed overhead allocation [decision CAT] | The accountant accepts the system's year-end proposal [decision MFG-5], limited from 28 December 2026 to eligible absorbed cost [review S2-12] [decision OPUS-5] | Amounts by item, accountant | Eligible finished stock or open order cost / production overhead variance, to the extent previously charged there, otherwise overhead recovery. Use value-only stock adjustments for finished stock and order entries for unfinished conversion, once per share [review S2-12] [decision OPUS-5] | Reverse the journal and all linked stock and order adjustments together [review S2-67] [decision MFG-5] |
| Goods returned to job worker [decision CAT] | A return receipt posts | Original receipt line | [core] J210 before billing debits stock at worker and the unused accrual against processed inventory. After billing the linked debit note replaces the accrual debit with gross AP and credits reversed input once alongside processed inventory | Cancel the return |

A customer's own material is received, issued to production and returned as stock entries with a quantity and a zero value. They write no journal. Our added cost goes into the processed goods and reaches cost of goods sold on delivery (`J150`).

### How output is valued

For one manufacture entry:

[review S2-11] Value into main output = opening order cost allocated to this run + new material, labour, overhead and charges for this run less abnormal waste, secondary outputs and the share left unfinished. Exclude inputs already in opening cost. Normal loss reduces yield. For cost 1,000, abnormal waste 80 and scrap 20, assign 900 to completed main output if nothing remains. Warn on missing loss norms or implausible yield. Show abnormal waste as a period expense under AS 2. `R-SW-002`

[review S2-11] Serialize partial output, returns, close and reopen per order version. Claim each time log, material movement and allocated cost slice once across card and backflush. Split joint output by recorded weights (relative sales value by default), post the rounding residue to the last stable line and show unresolved cost in open work if the denominator is zero. Use the standard-cost row instead of duplicating the actual receipt. A late cost on a closed order adjusts output or variance without leaving order cost.

Where consumption was posted earlier, the entry takes its share of the order's `wip_order` balance by the rules of MFG-R-083. The engine computes the value; the module sends quantities and applied rates.

Actual operation cost that arrives after all output is received is taken as a production variance by default. The entity may choose to revalue the earlier output instead; the change then posts as linked adjustments, and no posted entry is edited. [decision MFG-1]

Standard cost production is in the product, together with standard cost in inventory. [decision MFG-3]

Applied overhead uses workstation rates by default. A normal-capacity calculation is an option. Under-absorption is reported at period end. [decision MFG-4]

[review S2-12] For AS 2 compare fixed production overhead against normal capacity and reduce the rate at abnormally high output. Unallocated overhead including idle capacity stays in period expense. Warn on a different treatment and quantify the overstatement. At normal capacity 100, actual output 60 and fixed overhead 1,000, propose absorption of 600 and expense of 400. At output 125 absorb 1,000 in total. `R-SW-002`

### Additions to the posting catalogue

These rules are accepted into the [posting-rule catalogue](/core/posting-rule-catalogue/). [decision CAT]

Figures are synthetic. Each example balances, and tax amounts are test inputs that imply no rate.

A batch of 90 units. Material of 10,000 is issued and consumed, labour of 2,000 and overhead of 1,500 are applied, and scrap worth 300 comes out.

| Step | Debit | Credit |
|---|---|---|
| Issue (`J146.1`) | WIP material 10,000 | Raw material inventory 10,000 |
| Material consumed | WIP order cost 10,000 | WIP material 10,000 |
| Labour (`J147`) | WIP order cost 2,000 | Labour recovery 2,000 |
| Overhead (`J148`) | WIP order cost 1,500 | Factory overhead recovery 1,500 |
| Scrap received | Scrap inventory 300 | WIP order cost 300 |
| Output (`J149`) | Finished goods 13,200 | WIP order cost 13,200 |

WIP order cost: 10,000 + 2,000 + 1,500 - 300 - 13,200 = 0.

| Other addition | Example | Debit | Credit |
|---|---|---|---|
| Residual at close | 250 of cost left on a short-closed order | Production variance 250 | WIP order cost 250 |
| Standard cost output | 90 units at standard 150, actual cost 13,200 | Finished goods 13,500 | WIP order cost 13,200 and production variance 300 |
| Disassembly | 9 of the 90 units, valued 1,320, returned to components | Component inventory 1,320 | Finished goods 1,320 |
| Job work dispatch (`J154`) | Material of 20,000 sent | Stock at job worker 20,000 | Raw material inventory 20,000 |
| Receipt, not yet billed | Charge of 4,000 | Processed inventory 24,000 | Stock at job worker 20,000 and goods received not billed 4,000 |
| Bill (`J034`) | Tax input 720 | Goods received not billed 4,000 and input tax 720 | Payable 4,720 |
| Return after billing instead ([J210](/core/posting-rule-catalogue/)) | A tenth of the same billed receipt | Stock at worker 2,000 and payable 472 | Processed inventory 2,400 and reversed input 72. Link the note to this effect |
| Return to job worker before billing | A tenth of the receipt | Stock at job worker 2,000 and goods received not billed 400 | Processed inventory 2,400 |

## Control accounts and reconciliation

| Control account role | Agrees with |
|---|---|
| `wip_material` | Value of stock entries at work in progress locations |
| `wip_order` | Sum over open orders of consumed and applied cost less output, loss and residual |
| `stock_at_job_worker` | Value of stock entries at job worker locations |

- `wip_material` and `stock_at_job_worker` are stock accounts. Stock events are the normal way to post to them. A manual journal to either is allowed, with a warning, at level ask for a reason by default. Its amount is shown as a "manual inventory adjustment" line on the stock-to-ledger reconciliation, so that the reconciliation still ties. [decision CORE-8] The "manual inventory adjustment" line applies to an entity on perpetual stock accounting. For an entity on periodic accounting, the period-end stock entry is worked out against the ledger balance and so absorbs a manual journal; no separate line is shown [decision CORE-8].
- Manufacturing events and valuation adjustments of them are the normal way to post to `wip_order`. A manual journal to it is allowed, with a warning, at level ask for a reason by default. Its amount is shown as an unallocated item on the `wip_order` reconciliation until someone assigns it to an order. [decision CORE-10]
- Each such manual journal is recorded as an override (who, when, what the check said, the reason) and shown on the exception list. An entity may raise or lower the level. [decision CORE-8] [decision CORE-10]
- None of the three accounts carries a party. Invariant K6 requires a party only on party control accounts, so none is needed here. [decision PAY-1]
- The recovery accounts are not control accounts. Actual wages and factory expense stay in their expense accounts; the recovery accounts offset them. The difference is under or over absorbed cost. It is reported at period end and is not posted by itself. [decision MFG-4] At year end the system proposes an allocation of under-absorbed overhead to closing stock. The accountant decides, and it posts only when accepted. [decision MFG-5] From 28 December 2026 the proposal covers supported corrections to absorbed cost only: idle capacity stays in period expense; the finished stock share is a value-only stock adjustment; the share of unfinished orders is charged to order cost; the share of units sold goes to cost of sales; and the credit goes to production overhead variance to the extent it was charged there, otherwise to overhead recovery. [review S2-12] [review S2-67] [decision OPUS-5] Closed order cost records are not reopened. The allocation shows on the order cost report as a separate year-end line. [decision MFG-5] The `wip_order` reconciliation counts that line for any share held on orders. [decision MFG-5]
- The reconciliation report lists, per order: material issued, consumed, returned and on the floor; conversion applied; output, secondary items, loss and residual; and, per job worker, the quantity and value held with its dispatch date. The order cost report shows any year-end allocation as a separate line [decision MFG-5].
- Close checklist task: both work in progress accounts and the job worker account tie with zero difference, with manual inventory adjustments [decision CORE-8] and unallocated items [decision CORE-10] shown on their own lines; no production movement dated in the period is waiting to post; no revaluation is pending; completed orders with a remaining cost are closed or explained; material at job workers beyond the return period is listed for action. At year end, the proposed allocation of under-absorbed overhead is accepted or left unposted by the accountant. [decision MFG-5]

## Adoption of the domain specification

"Read" means the full requirement text was read. "Scanned" means the opening of each requirement and every sentence about cancelling, rewriting, rebuilding or removing records were read; scanned groups need a closer review before build.

| Capability group | Ids | Verdict | Depth |
|---|---|---|---|
| Bill structure and validation | MFG-R-001 to MFG-R-010 | Adopted. Changed: MFG-R-001 and MFG-R-008 lifecycle flags become versioned master data (design decision 5 below) | Scanned |
| Explosion, tree, costing | MFG-R-011 to MFG-R-018 | Adopted | Scanned |
| Cost refresh and replacement | MFG-R-019 to MFG-R-021 | Changed: new dated cost records and new versions; no posted record is edited (C2, C6) | MFG-R-019 read; rest scanned |
| Design workspace | MFG-R-022 to MFG-R-027 | Adopted; rows are superseded by revisions, not deleted once posted. Design import is an optional feature, built after bills, work orders, costing and job work [decision MFG-6] | Scanned |
| Forecast, schedule, production plan | MFG-R-028 to MFG-R-048 | Adopted on core states; created documents are drafts or proposals (C6). Plan reservations are projections | Scanned |
| Work orders | MFG-R-049 to MFG-R-059 | Changed: MFG-R-051 posted requirements are not regenerated; MFG-R-059 automatic batches are retired, not deleted (C2) | MFG-R-051 read; rest scanned |
| Material to production | MFG-R-060 to MFG-R-067 | Adopted. Changed: cancellation posts reversals (C2) | Scanned |
| Job cards and shop floor | MFG-R-068 to MFG-R-081 | Adopted; effects on cost go through events (C1) | MFG-R-076 read; rest scanned |
| Production costing | MFG-R-082 to MFG-R-086 | Changed: cost rows are event facts; late cost goes to later entries, adjustments or variance (C1, C3). Actual operation cost after all output is received is a variance by default, or revalues earlier output if the entity chooses [decision MFG-1] | MFG-R-083, MFG-R-084, MFG-R-086 read; MFG-R-082, MFG-R-085 scanned |
| Operations, workstations, settings | MFG-R-087 to MFG-R-090 | Adopted | Scanned |
| Requirements planning | MFG-R-091 to MFG-R-093 | Adopted; produces proposals (C6). Optional feature, built after bills, work orders, costing and job work [decision MFG-6] | Scanned |
| Blanket orders | MFG-R-094, MFG-R-095 | Owned by selling and buying (C5) | Scanned |
| Outward job work | MFG-R-096 to MFG-R-109 | Changed: MFG-R-107 reposting replaced (C3); MFG-R-108 and MFG-R-109 replaced by the events above (C1) | MFG-R-104, MFG-R-106 to MFG-R-108 read; rest scanned |
| Inward job work | MFG-R-110 to MFG-R-113 | Adopted; totals are projections (C2) | Scanned |
| Reports | MFG-R-114 | Adopted with entity and permission filters | Scanned |
| Production stock arithmetic and disassembly | STK-R-012 to STK-R-032, STK-R-042 | Adopted, except repack (inventory) | Scanned |
| Subcontracting movements | STK-R-060 to STK-R-070 | Adopted; order totals and reservation use are projections (C2) | Scanned |
| Subcontracting documents | STK-R-400 to STK-R-401, STK-R-405 to STK-R-407, STK-R-410, STK-R-412 to STK-R-415, STK-R-417 to STK-R-420, STK-R-430 to STK-R-432 | Adopted. Changed: STK-R-417 reposting and batch deletion (C2, C3); STK-R-418 and STK-R-420 as for MFG-R-108 and MFG-R-109 | Scanned |
| Subcontract costing and validation | INV-R-301 to INV-R-311, INV-R-468 to INV-R-531 | Adopted as behaviour. Changed: rewriting of supplied rows, reservations and order lines is derived or a new entry (C2); INV-R-499 repair of references is not adopted | INV-R-468 to INV-R-531 scanned; INV-R-301 to INV-R-311 not reviewed here |
| Variance account | INV-R-820 | Adopted through the `production_variance` role (C1) | Scanned |

## Where our invariants change the source behaviour

1. Design decision: work in progress is two balances. The source keeps issued material as stock in a work in progress warehouse and adds operation cost only when output is received (MFG-R-065, MFG-R-083, STK-R-042). A kernel stock account is fed by stock events (C4); a manual journal is only a recorded exception [decision CORE-8]. Options are one account fed by both ledgers, value-only stock entries for conversion cost, or two accounts. We use two: `wip_material` ties to the stock ledger and `wip_order` to the order cost sub-ledger.
2. Design decision: applied cost is posted when it is applied. The source rebuilds cost rows on each entry, uses planned cost until actual cost exists, and spreads late corrective cost over what is not yet produced (MFG-R-082 to MFG-R-084). Options are to revalue earlier output when actuals arrive or to leave it. Output keeps the cost applied at its posting; later cost goes to later output, and what is left at close is a variance. When actual operation cost arrives after all output is received, it is a variance by default; the entity may choose to revalue earlier output instead. [decision MFG-1]
3. Design decision: a changed input cost flows as adjustments. Posting a receipt includes reposting (MFG-R-107, STK-R-417). This conflicts with C2 and C3. The engine adjusts the consumption, then the output that took it, then later issues of that output, each as a linked entry dated by the contract rule. If an order's output has used a share of its cost, the adjustment is split between output and what is still on the order.
4. Design decision: cancellation reverses. Cancelling receipts and entries removes automatic batches and rewrites order supply lines (STK-R-417, STK-R-061, STK-R-069). Options are deletion or reversal. We post reversals, derive order figures from posted entries, and deactivate batches.
5. Design decision: a bill of materials is versioned. Posted bills change when costs are refreshed or a sub-bill is replaced everywhere (MFG-R-019, MFG-R-020, MFG-R-021). C6 lets nobody edit a posted document. Options are to treat the bill as an editable master or as a versioned one. We treat structure as an approved version and cost as a dated record; a work order keeps the version and rates it was posted with.
6. Design decision: posted work order requirements stay. The source adds rows to a posted order for unrequired material and can regenerate rows (MFG-R-051, STK-R-019). Options are to edit the order or record the difference. An extra or substitute material is an approved addition linked to the order; required, transferred and consumed are derived.
7. Design decision: the job work charge accrues once. The source credits an expense account at receipt for the service and raises a separate service purchase receipt (MFG-R-108, MFG-R-109). Options are to keep an expense clearing pair or to use the accrual that every unbilled receipt uses. We accrue to goods received not billed and clear it with `J034`; no second receipt is created.
8. Design decision: every line resolves an account. The source can skip finished goods lines that have no inventory account and only report them (MFG-R-108). A line with no account posts to the unassigned postings account and an exception is raised; the event is not refused [decision CORE-15].
9. Design decision: abnormal loss is not product cost. The source records process loss as a quantity (MFG-R-018, MFG-R-076) and carries its cost in the good units (MFG-R-114). Options are to keep that for all loss or to expense the part above the planned percentage. By default the bill's planned loss percentage is the test: we absorb planned loss and post the excess with `J151`, matching the catalogue's production test case. The user may reclassify any loss with a reason. Where the bill states no planned loss percentage, a loss is normal by default and the user may classify it as abnormal, with a reason. See Decisions taken, item 2. [decision MFG-2]
10. Design decision: bulk runs are atomic per item. BOM replacement and cost update commit midway and bypass validation ([manufacturing](/domain-specs/manufacturing/), MFG-R-020, MFG-R-021). Each bill is committed whole through the same operation as a manual change, and a run resumes from what is not done.

## Settings and rule-pack parameters

The full list is in the [settings of the manufacturing specification](/domain-specs/manufacturing/). The ones that change what is posted are:

| Setting | Level | Default |
|---|---|---|
| Operations and job cards | Entity | Off |
| Consumption before output | Entity | Off |
| Consumption basis: bill or material transferred | Entity, bill | Bill |
| Corrective cost in valuation | Entity | Off |
| Actual operation cost after all output is received: variance, or revalue earlier output | Entity | Variance [decision MFG-1] |
| Applied overhead basis: workstation rates, or normal-capacity calculation | Entity | Workstation rates [decision MFG-4] |
| Over-production and extra transfer allowances | Entity | 0 |
| Completion basis | Entity | Manufactured plus process loss |
| Work in progress, scrap and finished goods locations | Entity, work order | None |
| Recovery, variance and abnormal waste accounts | Entity, cost component | By template |
| Job work consumption basis and over-transfer allowance | Entity | Bill; 0 |

| Rule-pack parameter | Used for |
|---|---|
| Period within which job work material must return, and the treatment when it does not | Job worker ageing and the tax engine |
| Movement document and delivery challan requirements | Dispatch to and from a job worker |
| Input tax treatment of loss and destroyed goods | Passed to the tax engine |
| Classification and tax class of job work services | Tax determination on the charge |

### Job worker statement and order margin

[review S2-14] Track principal, worker, challan line, original dispatch, direct receipt evidence, transfers between workers, partial returns, scrap, qualifying outward supplies, extension evidence and outstanding quantities. Keep the original clock across transfers. For the CGST pack compare return or permitted supply within one year for inputs and three for capital goods. Exclude moulds and dies, jigs and fixtures, and tools as applicable. Use receipt for direct sends. Apply evidenced extensions. Age open quantities, warn before expiry and preview deemed supply from the original dispatch on default. Link the tax engine result and ITC-04 working to the same lines. `R-SW-003` `R-SW-004`

Expose `jobwork.statement` with counterparty confirmation and `production.margin` by order, lot and good unit. Preserve quoted bill version, rates and yield. Bridge to actual material, accepted piece counts times piece rate, time wages, outside work, scrap and overhead. Reconcile to payroll without applying time and piece pay twice for one earning. Show missing bills and cost to finish beside provisional margin.

## Operations for API and MCP

| Operation | Kind | What it does |
|---|---|---|
| `bom.get`, `bom.compare` | query | Bill, tree, flattened list and dated cost |
| `bom.preview`, `bom.commit` | preview, commit | New version, activate, set default |
| `bom.cost_update.preview`, `.commit` | preview, commit | Recost or replace, with the bills affected |
| `production.plan.preview`, `.commit` | preview, commit | Plan and the documents it would propose |
| `production.order.preview`, `.commit` | preview, commit | Create, stop, reopen, close; close shows the residual journal |
| `production.card.log.preview`, `.commit` | preview, commit | Start, pause, complete on a job card with expected version [review S2-15] |
| `production.issue.preview`, `.commit` | preview, commit | Transfer, return and consumption |
| `production.receive.preview`, `.commit` | preview, commit | Output, secondary items, loss |
| `production.disassemble.preview`, `.commit` | preview, commit | Disassembly |
| `production.cost.explain`, `production.wip` | query | Why output costs what it does; open work |
| `jobwork.order.preview`, `.commit` | preview, commit | Outward or inward order |
| `jobwork.move.preview`, `.commit` | preview, commit | Dispatch, return, customer material, delivery |
| `jobwork.receipt.preview`, `.commit` | preview, commit | Receipt or return with its journal |
| `jobwork.statement`, `production.margin` | query | Holder balances with confirmation; margin by order, lot and good unit |
| `manufacturing.reconcile` | query | Tie of the three accounts |

Routes, MCP tools, permissions, retry rules and events of these operations are in the [operation catalogue](/ai/operation-catalogue/), which is the single source for names.

Every check runs on the server, so people, API callers and agents get the same answer. This includes the operation checks that the source enforces only on screen. Each is at level warn by default. An entity may raise or lower it: off, inform, warn, ask for a reason, ask for approval, stop. An override is recorded (who, when, what the check said, the reason) and shown on the exception list. Access rights are not one of these checks and stay as the entity sets them. [decision MFG-7]

## Working beside an external feed

| Situation | Behaviour |
|---|---|
| Production run outside, stock outside | Module off. The [stock valuation movement feed](/core/external-subledgers/#stock-valuation-movement) sends consumption, output and work in progress values |
| Production run outside, inventory module on | The outside system sends issue and receipt requests with its source keys; inventory values them. Conversion cost arrives as a feed into the production cost stream; with the module off there is no order cost sub-ledger |
| Module on | A production cost feed that arrives from the cut-over date for a branch whose source is the module is kept as evidence and is not posted by the feed. A cost it shows that the module does not hold is proposed to the module with its origin key [review S2-15] [decision MC-4] |
| Moving from feed to module | On any date; a date other than a period start is a check at level ask for a reason [decision SWEEP-R1-6]. On that date, open work orders with their cost, bring floor and job worker stock in as opening entries, and tie the total to the feed's work in progress balance. A difference is an approved adjustment |
| Moving from module to feed | Close or short-close orders, reconcile, pass closing values to the feed. History stays. Orders may be left open or balances not handed over: that is allowed with a reason, open orders are finished or cancelled in the core, and balances move by the cut-over entry [decision SWEEP-R2-11] |

## Custody and output shares

[module: manufacturing] MOD-MFG-R-009, MOD-MFG-R-016 and MOD-MFG-R-017 extend `jobwork.statement` under [C2 and C3](/modules/module-contract/). Factories, metal finishers, textile mills, jewellers and kitchens reuse these links.

- [module: manufacturing] Carry root dispatch date, owner, unit, input equivalents, worker and due basis across successive processors. Split pooled returns by evidence and confidence. Show unmatched custody separately. An authorised reassignment appends equal removal and addition by source with no fresh dispatch clock. Reconcile opening and receipts to output equivalents, transfers, normal loss, abnormal loss and closing.
- [module: manufacturing] Use [J155 or J209](/core/posting-rule-catalogue/#claim-and-cost-variants) once. J034 matches subsequent billed shares. J187 and J186 replay conversion differences through remaining layers, normal yield, abnormal loss and sold output. Retained-title tax review passes original facts to J154.1.
- [module: manufacturing] Link dated portion demand to batch output and subassembly issues. Select batch consumption or direct kit issue per fulfilled share. Split mixed orders by share. Cancel by reversing the chosen path. Never consume ingredients again on issue of already produced stock.

[pack] Configure yield tolerances, unit names, evidence sheets and portion sizes. Warn on low confidence, missing clocks and yield differences. Ask for a reason on contested ownership.

## Requirements

| Id | Requirement | Basis |
|---|---|---|
| MOD-MFG-R-001 | Manufacturing posts only through events and holds no ledger write access | C1 |
| MOD-MFG-R-002 | Input movements carry no value; output value is computed by the engine from consumption, applied cost and secondary values | C1, C2, MFG-R-083 |
| MOD-MFG-R-003 | A retried posting of an entry, card or receipt creates no second stock entry or journal | C1 |
| MOD-MFG-R-004 | Stock movements, journals and order figures of one document commit together | C1, MFG-R-107 |
| MOD-MFG-R-005 | Under perpetual accounting `wip_material` and `stock_at_job_worker` are posted by stock events, and `wip_order` by manufacturing events and their adjustments. In periodic books use the two close calculations above [review S2-72]. A manual journal to any of the three is allowed with a warning and a reason, as a recorded override. It shows as a "manual inventory adjustment" line for the two stock accounts under perpetual accounting (under periodic accounting no separate line is shown) [decision CORE-8] and as an unallocated item for `wip_order` until assigned [decision CORE-10] | C4 |
| MOD-MFG-R-006 | Each generated `wip_order` line identifies its work order or job work order. Show an unmatched manual override separately until allocated by a dated link [review S2-67] | C4 |
| MOD-MFG-R-007 | A reconciliation report and close task cover the three control accounts with zero tolerance. Manual journal amounts show on their own lines and are not a difference [decision CORE-8] [decision CORE-10] | C4 |
| MOD-MFG-R-008 | Closing an order posts any remaining order cost as variance; a closed order keeps none. Where the entity chose to revalue earlier output for late actual operation cost, that cost goes to the output first [decision MFG-1] | C4, Design decision: no stranded cost |
| MOD-MFG-R-009 | A changed input cost posts linked adjustments through consumption, output and later issues | C2, C3 |
| MOD-MFG-R-010 | Cancellation and amendment post reversals; no posted row or posted document figure is changed or removed | C2, STK-R-417 |
| MOD-MFG-R-011 | A posted bill version and its cost records are never edited; a work order stores the version and rates used | C2, C6, MFG-R-019 |
| MOD-MFG-R-012 | Production documents use core states; progress is a derived sub-state | C6 |
| MOD-MFG-R-013 | Items, locations, parties and dimensions are extended by the same identifier | C5 |
| MOD-MFG-R-014 | Planning and bulk runs create drafts or proposals, under the caller's permissions | C6, C9, MFG-R-040 |
| MOD-MFG-R-015 | Tax on job work, loss and scrap comes only from the tax engine | C7 |
| MOD-MFG-R-016 | Job work return periods and movement document rules are read from the rule pack | C10 |
| MOD-MFG-R-017 | A job work charge is accrued at receipt and cleared by matched bill shares once. Route differences through the linked receipt cost adjustment [review S2-15] | C1, MFG-R-109 |
| MOD-MFG-R-018 | Customer-owned material is held at zero value, per customer, and never writes a journal | C2, MFG-R-111 |
| MOD-MFG-R-019 | By default, loss above the bill's planned percentage is recorded with a reason and posted as abnormal waste; the user may reclassify any loss with a reason. Where the bill states no planned percentage, a loss is normal by default and may be classified as abnormal, with a reason [decision MFG-2] | Design decision: keeps abnormal loss out of stock value |
| MOD-MFG-R-020 | Actual wage cost is never posted a second time by manufacturing; only applied rates reach `wip_order` against recovery accounts | C8, C1 |
| MOD-MFG-R-021 | Enabling expects accounts, locations, opening work and a zero-difference tie-out, and recommends inventory. A date inside a period, any unmet need, or inventory being off [review S2-15] [decision OPUS-7], is a check at level ask for a reason [decision SWEEP-R1-6] | C8 |
| MOD-MFG-R-022 | The production cost feed and the module cannot both post for one entity, branch and business date [decision MC-4] [review S2-15] | C8 |
| MOD-MFG-R-023 | Every write has a preview showing stock entries, journal and adjustments | C9 |
| MOD-MFG-R-024 | With inventory off the module keeps the functions listed under [without inventory](#without-inventory), takes values as entered amounts, shows no stock figure and names what is lost before the user goes on [decision OPUS-7] | C8, C1 |

## Decisions taken

1. When actual operation cost arrives after all output is received, revalue the output or take a variance?

   Decision (27 December 2026): Take a variance by default. The entity may choose to revalue earlier output instead. [decision MFG-1]

2. Is the planned loss percentage on the bill the test for abnormal loss?

   Decision (27 December 2026): Yes, it is the default test. The user may reclassify any loss with a reason. Where the bill states no planned loss percentage, a loss is treated as normal by default and the user may classify it as abnormal, with a reason. [decision MFG-2]

3. Is standard cost production in the first release?

   Decision (27 December 2026): It is in the product, with standard cost in inventory. [decision MFG-3]

4. Is an applied overhead rate based on workstation cost rows enough, or is a normal-capacity calculation needed?

   Decision (27 December 2026): Workstation rates by default. A normal-capacity calculation is an option. Under-absorption is reported at period end. [decision MFG-4]

5. Must under-absorbed overhead be allocated to closing stock at year end?

   Decision (27 December 2026): The accountant decides. The system proposes an allocation to closing stock and posts it only when accepted. The entry debits inventory (work in progress and finished goods) and credits production overhead variance. [decision MFG-5] The same event writes a value-only adjustment in the stock ledger for the items affected (no quantity change), so the stock ledger and the general ledger still agree. Closed order cost records are not reopened. The allocation shows on the order cost report as a separate year-end line. [decision MFG-5]

   Follow-up (28 December 2026): The proposal covers supported corrections to absorbed cost only: idle capacity stays in period expense; the finished stock share is a value-only stock adjustment; the share of unfinished orders is charged to order cost; the share of units sold goes to cost of sales; and the credit goes to production overhead variance to the extent it was charged there, otherwise to overhead recovery. The two ledgers still agree. [review S2-12] [review S2-67] [decision OPUS-5]

6. Is material requirements planning and product design import in the first release?

   Decision (27 December 2026): Both are in the product as optional features. They are built after bills, work orders, costing and job work. [decision MFG-6]

7. Are operation checks that the source enforces only on screen enforced by the server?

   Decision (27 December 2026): Every check runs on the server, so people, API callers and agents get the same answer. Each is at level warn by default; an entity may raise it. [decision MFG-7]
