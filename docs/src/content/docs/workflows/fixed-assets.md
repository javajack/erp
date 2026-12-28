---
title: "Fixed assets"
description: "Capitalisation and asset journals, with the register owned by the assets module, depreciation under company law and tax law, transfers and disposal."
sidebar:
  order: 5
---

[core] Capitalisation and journal treatment. [module: assets and projects] The [asset register](/modules/assets-and-projects/) owns records, components and runs. With the switch off use [external values](/core/external-subledgers/) or supported journals.

## Lifecycle

~~~mermaid
flowchart LR
  B[Purchase bill or project cost] --> W[Capital work in progress]
  W --> C[Capitalise when ready for use]
  B --> C
  C --> D[Depreciate each period]
  D --> T[Transfer between branches or entities]
  D --> R[Revalue or impair]
  D --> X[Dispose: sell, scrap, write off]
~~~

## Asset record

| Group | Fields |
|---|---|
| Identity | Asset number, description, category, tag or serial, photos, location, custodian, branch, dimensions |
| Acquisition | Supplier bill links, cost components (price, freight, installation, non-creditable tax, borrowing cost where capitalised), date acquired, available-for-use date with evidence and separate put-to-use date [review S3-41] |
| Books (per layer) | Method, useful life or rate, residual value, depreciation start, accumulated depreciation, carrying amount |
| Tax | Input credit taken and its conditions; tax-law block or class |
| Other | Insurance, warranty, maintenance contract, pledge to a lender, grant received |

## Depreciation in layers

Company law and income-tax law compute depreciation differently. Each asset has one set of parameters per [layer](/core/dimensions-and-books/#layers-one-ledger-several-views).

| Layer | Basis | Unit | Typical method |
|---|---|---|---|
| Statutory | Useful life prescribed or justified under company law and accounting standards | Individual asset or component | Straight line or diminishing balance (`12-006`), pro rata from availability for use (`04-063`, `04-092`) |
| Tax | Rates prescribed by tax law | Block of assets | Written-down value on the block, with half-rate rules for part-year use. Posts at year end by default; a monthly provisional posting is an option [decision AST-1] |
| Management | Owner's own view, if wanted | Asset | Any |

The difference between statutory and tax depreciation feeds the deferred-tax computation. Rates and lives come from the country pack as effective-dated tables.

## Events and journals

| Event | Journal |
|---|---|
| Purchase for an asset under construction | Dr capital work in progress, Dr input tax where creditable, Cr supplier |
| Capitalisation | Dr asset, Cr capital work in progress (or directly from the bill) |
| Depreciation run | Dr depreciation by dimension, Cr accumulated depreciation; one run per layer. Tax-layer block depreciation posts at year end by default, or also monthly as a provisional posting if the entity chooses [decision AST-1] |
| Addition to an existing asset | Increases cost; life reassessed |
| Transfer between branches | Dimension change; inter-branch lines under branch balancing; a taxable document if across registrations |
| Transfer between entities | Sale in one, purchase in the other |
| Revaluation or impairment | Per the applicable standard |
| Sale | Remove cost and accumulated depreciation; Dr bank or buyer; Cr output tax where applicable; gain or loss |
| Scrap or write-off | As sale with nil proceeds; credit reversal where law requires |
| Grant related to an asset | Deferred income or reduction of cost per policy |

### Component and block roll-forward

[review S3-42] Keep original cost, subsequent expenditure, impairment, depreciation and proceeds by component. Split replacements from repairs and derecognise the replaced component. For cost 120 with depreciation 70 and net proceeds before tax 40, Dr buyer 40 plus GST, Dr accumulated depreciation 70, Dr loss 10, Cr asset 120 and Cr output GST as billed. Test S20 for any separate tax difference, S22 for buyer deductions and P35 for installation costs.

Serialize by asset, layer and period, and by block for tax. Split qualifying additions by use date. Show opening block, additions, disposal adjustments, remaining basis and pack result. Flag exhausted or empty blocks for disposal review. Post annual charge less unreversed provisional charges. On changed estimates show revised future releases. On late disposals reverse excess depreciation by linked adjustment. Tie each layer separately to its ledger.

## Controls and reports

- Capitalisation threshold and category rules decide asset versus expense at bill coding.
- A manual journal may post to a fixed-asset control account, with a warning and a reason, at level ask for a reason by default. A line without its asset is shown as an unallocated item on the control account reconciliation until someone assigns it [decision CORE-10].
- Physical verification: lists by location and custodian, with scan-to-confirm and exception recording.
- Asset register (`02-197`). The platform shows opening, additions, disposals and closing for cost and depreciation.
- Ageing of capital work in progress.
- Forecast of depreciation for budgets.

## Leases

Where the applicable standard requires lessee accounting on the balance sheet, a lease schedule creates the right-of-use asset, lease liability, interest and depreciation entries. Entities not required to do so book rent as an expense. The choice is a setting on the entity with the standard as its default.

[review S3-43] For a simple capitalised lease Dr right-of-use asset, Cr lease liability at initial measured value. For each instalment Dr liability principal and interest expense, Cr bank net and Cr applicable withholding. Post eligible invoiced GST separately against payable and depreciate the asset separately. Match rent invoices to the same schedule. Version modifications with an explicit remeasurement difference and termination gain or loss. Show the expense route and the standard-based warning on deviation.

## Detailed rules

A holder of the permission [change accounting configuration](/multi-entity/access-and-approvals/#change-accounting-configuration) sets, per asset category, whether bills create assets and whether units are grouped; each change is dated and audited [decision CORE-7].

### From bill to asset

- Posting a capital bill line in a category that creates assets must create draft assets linked to the bill and the line: one per unit, or one for the line where the category groups them. Warn on fractional units without grouping or missing location. Offer a grouped provisional asset or unassigned location. Key units by source line and ordinal across feeds and retries. [review S3-41] A draft asset has depreciation off until it is capitalised. For other categories the user is told to create the asset. [gap GD-A-039]
- A return that leaves the quantity kept (original, less earlier returns, less this one) below the quantity held by draft and capitalised assets of that line is allowed, as a check at level ask for a reason by default. The message names the linked assets, and they show on the exception list for disposal or adjustment. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. An entity may raise or lower the level [gap GD-A-039] [decision SWEEP-R4-14]
- Cancelling the bill while a linked asset has posted journals is allowed, as a check at level ask for a reason by default. The linked assets show on the exception list for disposal or adjustment, and the override is recorded. Their posted journals are not edited or deleted; they are corrected by a reversal or a disposal. A draft asset created by the bill is removed with it, and one created by hand only loses its link to the bill [gap GD-A-039] [decision SWEEP-R4-14]

## Requirements

The register records and depreciation schedules behind these requirements belong to the [assets module](/modules/assets-and-projects/). The core keeps capitalisation and the journals. With the module off, values come from an outside register or a supported journal. [decision OPUS-13]

| ID | Requirement | Priority |
|---|---|---|
| FA-01 | [module: assets and projects] Asset register with cost components, location, custodian and dimensions | P1 |
| FA-02 | Capital work in progress and capitalisation | P1 |
| FA-03 | Depreciation runs per layer with pro-rata rules from pack tables | P1 |
| FA-04 | Tax-law block computation alongside asset-wise statutory depreciation | P1 |
| FA-05 | Transfer, revaluation, impairment, sale and scrap events | P1 |
| FA-06 | Statutory register and capital-work-in-progress ageing | P1 |
| FA-07 | Physical verification workflow | P2 |
| FA-08 | Lease schedules | P2 |
