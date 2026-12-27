---
title: "Open decisions for modules"
description: "Every decision the module pages leave to the product owner, and every posting rule they propose adding to the catalogue."
sidebar:
  order: 9
---

This page collects what the module pages leave open. The module pages hold the detail, and the [module contract](/modules/module-contract/) stays binding until a decision changes it. Nothing here is decided yet.

## Decisions for the product owner

| Page and number | Decision | Options | Recommendation |
|---|---|---|---|
| [Module contract](/modules/module-contract/#open-decisions-for-the-product-owner) 1 | A movement back-dated before a count: restate the count, or refuse the movement | Restate the count with approval; refuse the movement | Restate the count, show it in preview and require approval |
| [Module contract](/modules/module-contract/#open-decisions-for-the-product-owner) 2 | Above how many affected movements does revaluation run as a job | Run inline always; job above a measured threshold | Set from measurement; start at 1,000 |
| [Module contract](/modules/module-contract/#open-decisions-for-the-product-owner) 3 | May revaluation post into a soft-closed period when the actor holds the exempt role | Post into the soft-closed period for an exempt actor; always use the next open period | Yes, as for any journal. The alternative is always to use the next open period |
| [Module contract](/modules/module-contract/#open-decisions-for-the-product-owner) 4 | May one entity use a module at some branches and a feed at others for the same stream | One source per entity; a source per branch | No in the first release. C8 is per entity |
| [Module contract](/modules/module-contract/#open-decisions-for-the-product-owner) 5 | Is point of sale usable without selling and buying | Point of sale requires selling and buying; standalone point of sale | No. A counter bill is a sales document |
| [Module contract](/modules/module-contract/#open-decisions-for-the-product-owner) 6 | Should reversals of stock documents be allowed to carry a later date than the original | Reversal dated as the original only; allow a later date | No. Use a return or adjustment document for a later effect |
| [Inventory](/modules/inventory/#open-decisions-for-the-product-owner) 1 | Is negative stock offered at all | Offer it, off by default; do not offer it | Offer it, off by default, never for serial items |
| [Inventory](/modules/inventory/#open-decisions-for-the-product-owner) 2 | Is LIFO offered in India | Offer LIFO as the pack allows; exclude from statutory books; drop it | Keep it out of statutory books; let the pack say which methods are allowed |
| [Inventory](/modules/inventory/#open-decisions-for-the-product-owner) 3 | Is Standard Cost in the first release | First release; later | Later; it adds revaluation and variance rules |
| [Inventory](/modules/inventory/#open-decisions-for-the-product-owner) 4 | May an item have different valuation methods in different entities | One method per item for all entities; per entity | Yes, per entity |
| [Inventory](/modules/inventory/#open-decisions-for-the-product-owner) 5 | Which page owns goods receipt and delivery documents | Selling and buying; inventory | Selling and buying owns them; inventory owns their stock effect. Confirm with that page |
| [Inventory](/modules/inventory/#open-decisions-for-the-product-owner) 6 | Are packing slips enough for dispatch, with trips and carriers outside | Packing slips only; add trips and carriers | Yes |
| [Inventory](/modules/inventory/#open-decisions-for-the-product-owner) 7 | Periodic inventory for a module user who wants quantities without perpetual accounting | Not supported; support periodic mode in the module | Not supported |
| [Inventory](/modules/inventory/#open-decisions-for-the-product-owner) 8 | Should the groups marked "Scanned" be reviewed before build | Review before build; build on the scanned verdicts | Yes |
| [Selling and buying](/modules/trade/#open-decisions-for-the-product-owner) 1 | Accrue delivered, unbilled lines at period end, or at each delivery | At period end; at each delivery | At period end |
| [Selling and buying](/modules/trade/#open-decisions-for-the-product-owner) 2 | Credit limit action at order confirmation and delivery: same as at invoice | One action for order, delivery and invoice; separate actions | Yes, one setting |
| [Selling and buying](/modules/trade/#open-decisions-for-the-product-owner) 3 | Is supplier sourcing (requests for quotation and scorecard) in the first release | First release; later | Later |
| [Selling and buying](/modules/trade/#open-decisions-for-the-product-owner) 4 | Is commission only reported, or also accrued | Report only; accrue in the module | Report only; accrue through a bill or payroll |
| [Selling and buying](/modules/trade/#open-decisions-for-the-product-owner) 5 | May a price rule's condition be a free expression (TRD-R-113) | Free expressions; decision tables | No; use decision tables, as the platform does elsewhere |
| [Selling and buying](/modules/trade/#open-decisions-for-the-product-owner) 6 | Are orders numbered in a legal series | Legal series; ordinary series with gaps | No; an ordinary series that may have gaps |
| [Selling and buying](/modules/trade/#open-decisions-for-the-product-owner) 7 | Is the billed-before-delivery deferral the default for goods | Defer by default where delivery is required; recognise at invoice | Yes where delivery is required for recognition; confirm with the accounting policy |
| [Selling and buying](/modules/trade/#open-decisions-for-the-product-owner) 8 | Does inventory or this module own the added-cost posting rule | Kernel catalogue, raised by selling and buying; owned by inventory | Kernel catalogue, listed once; raised by this module |
| [Point of sale](/modules/point-of-sale/#open-decisions-for-the-product-owner) 1 | Post per bill, or also offer a per-shift summary | Per bill only; also a per-shift summary | Per bill only in the first release |
| [Point of sale](/modules/point-of-sale/#open-decisions-for-the-product-owner) 2 | Is offline billing in the first release | Offline in the first release; online only at first | Yes, with the restrictions above |
| [Point of sale](/modules/point-of-sale/#open-decisions-for-the-product-owner) 3 | May offline billing require negative stock to be allowed at the counter's location | Require negative stock at the location; hold stock entries apart from the bill | Yes; the alternative holds stock entries apart from the bill and breaks single commit |
| [Point of sale](/modules/point-of-sale/#open-decisions-for-the-product-owner) 4 | A synced bill whose tax differs from the platform's check: accept as printed, or hold | Accept as printed with an exception; hold the bill | Accept as printed and raise an exception |
| [Point of sale](/modules/point-of-sale/#open-decisions-for-the-product-owner) 5 | A late bill for a locked period: post on the first open date, or reopen | Post on the first open date with approval; reopen the period | First open date with approval; the tax return period is decided by the pack |
| [Point of sale](/modules/point-of-sale/#open-decisions-for-the-product-owner) 6 | Cash refund without the original bill | Voucher only by default; cash on approval | Not by default |
| [Point of sale](/modules/point-of-sale/#open-decisions-for-the-product-owner) 7 | Do loyalty points apply to core invoices outside the counter | Counter only; also core invoices | Yes if point of sale is enabled; otherwise the core rules need an owner |
| [Point of sale](/modules/point-of-sale/#open-decisions-for-the-product-owner) 8 | Cancel a bill within an open shift, or returns only | Cancel with reason and approval; returns only | Allow cancel with reason and approval |
| [Manufacturing](/modules/manufacturing/#open-decisions-for-the-product-owner) 1 | When actual operation cost arrives after all output is received, revalue the output or take a variance | Variance; revalue earlier output | Take a variance; revaluing makes every late time log move cost of sales |
| [Manufacturing](/modules/manufacturing/#open-decisions-for-the-product-owner) 2 | Is the planned loss percentage on the bill the test for abnormal loss | Planned loss percentage of the bill; a separate abnormal-loss test | Yes, per bill; where the bill states none, ask the user to classify the loss |
| [Manufacturing](/modules/manufacturing/#open-decisions-for-the-product-owner) 3 | Is standard cost production in the first release | First release; later | Later, with standard cost in inventory |
| [Manufacturing](/modules/manufacturing/#open-decisions-for-the-product-owner) 4 | Is applied overhead rate based on workstation cost rows enough, or is a normal-capacity calculation needed | Workstation rates; normal-capacity calculation | Workstation rates, with an under-absorption report at period end |
| [Manufacturing](/modules/manufacturing/#open-decisions-for-the-product-owner) 5 | Must under-absorbed overhead be allocated to closing stock at year end | Accountant adjustment; automatic allocation | Leave as an accountant's adjustment in the first release; confirm with an auditor |
| [Manufacturing](/modules/manufacturing/#open-decisions-for-the-product-owner) 6 | Is material requirements planning and product design import in the first release | Include; leave out | No; bills, work orders, costing and job work first |
| [Manufacturing](/modules/manufacturing/#open-decisions-for-the-product-owner) 7 | Are operation checks that the source enforces only on screen enforced by the server | Enforce all on the server; keep some as warnings | Yes, all of them |
| [Payroll and HR](/modules/payroll-and-hr/#open-decisions-for-the-product-owner) 1 | Is salary payable always kept per employee. [Payroll accounting](/workflows/payroll-accounting/) allows a total by setting, which K6 does not fit | Per employee; total by setting | Always per employee, with read access restricted; change that page |
| [Payroll and HR](/modules/payroll-and-hr/#open-decisions-for-the-product-owner) 2 | Is statutory computation in the first release, or only leave, attendance and the register | Records and register first; statutory computation at once | Records and register first; statutory computation per component and state as packs are verified |
| [Payroll and HR](/modules/payroll-and-hr/#open-decisions-for-the-product-owner) 3 | Staff loans: a module record or the core loan record | Core loan record; module loan record | The core loan record, with recovery through pay |
| [Payroll and HR](/modules/payroll-and-hr/#open-decisions-for-the-product-owner) 4 | Is salary tax withholding added to the tax engine as a new determination kind | Tax engine determination; payroll computes | Yes; the engine page needs it |
| [Payroll and HR](/modules/payroll-and-hr/#open-decisions-for-the-product-owner) 5 | Are recruitment and performance part of the first release | Include; leave out | No; they have no ledger effect |
| [Payroll and HR](/modules/payroll-and-hr/#open-decisions-for-the-product-owner) 6 | May HR records be used while pay comes from a feed | Allow; require pay in the module too | Yes |
| [Payroll and HR](/modules/payroll-and-hr/#open-decisions-for-the-product-owner) 7 | Gratuity provision: monthly rule or actuarial figure for the first release | Monthly rule; supplied actuarial figure; both | Both, with the supplied figure replacing the rule |
| [Fixed assets and projects](/modules/assets-and-projects/#open-decisions-for-the-product-owner) 1 | Post tax-layer block depreciation monthly (provisional) or only at year end | At year end; monthly provisional | At year end, with an optional period estimate for deferred tax |
| [Fixed assets and projects](/modules/assets-and-projects/#open-decisions-for-the-product-owner) 2 | Is the revaluation model offered in the first release | Cost model only at first; offer revaluation | No; cost model and impairment first |
| [Fixed assets and projects](/modules/assets-and-projects/#open-decisions-for-the-product-owner) 3 | When a late cost changes an asset, catch up the missed depreciation at once or spread it over remaining life | Spread over remaining life; catch up at once | Spread it; it follows from replacing the schedule |
| [Fixed assets and projects](/modules/assets-and-projects/#open-decisions-for-the-product-owner) 4 | Are maintenance plans in the first release | First release; later | Later; no ledger effect |
| [Fixed assets and projects](/modules/assets-and-projects/#open-decisions-for-the-product-owner) 5 | Should projects be a separate module switch from fixed assets | One switch; separate switches | Yes; they share a page but few records |
| [Fixed assets and projects](/modules/assets-and-projects/#open-decisions-for-the-product-owner) 6 | Should timesheet cost be allocated to projects in the management layer from payroll | Offer as allocation rule; do not allocate | Offer it as an allocation rule, off by default |
| [Fixed assets and projects](/modules/assets-and-projects/#open-decisions-for-the-product-owner) 7 | Are leases part of this module | Outside the module at first; include leases | No in the first release; the workflow keeps them |
| [Fixed assets and projects](/modules/assets-and-projects/#open-decisions-for-the-product-owner) 8 | Is shift-based depreciation needed at launch | At launch; later | Later |

## Proposed additions to the posting catalogue

These are not yet in the [posting-rule catalogue](/core/posting-rule-catalogue/). "Changes" marks a variant of a rule that is already there, for an entity that runs the module. Roles are account roles; tax lines come from the [tax engine](/core/tax-engine/). An event raised by two modules is listed once.

| Module | Event | Debit role | Credit role |
|---|---|---|---|
| Inventory | Stock receipt without supplier | Inventory | Stock adjustment |
| Inventory | Repack | Inventory (output) | Inventory (input); charges absorbed |
| Inventory | Internal consumption | Expense | Inventory |
| Inventory | Location transfer between stock accounts | Destination inventory | Source inventory |
| Inventory | Count difference | Inventory (surplus), or stock adjustment (shortage) | Stock adjustment (surplus), or inventory (shortage) |
| Inventory | Stock valuation adjustment | Same role as the adjusted movement | Same role as the adjusted movement |
| Inventory (raised also by selling and buying) | Added cost on stock | Inventory | Charge clearing |
| Inventory | Debit note that moves stock, with price difference (changes `J036`) | Payable; price difference | Inventory |
| Inventory | Standard cost revaluation | Inventory, or revaluation | Revaluation, or inventory |
| Inventory | Opening stock | Inventory | Opening difference |
| Inventory | Source cut-over from a feed | Inventory; stock adjustment for a shortfall | Inventory held for the feed |
| Selling and buying | Bill match with price difference (changes `J034`) | Goods received not billed; input tax; charge clearing (purchase price difference for a standard-cost item) | Payable |
| Selling and buying | Supplier return of stock | Goods received not billed; purchase price difference | Inventory |
| Selling and buying | Supplier discount on stock held (changes `J037`), then added cost | Payable | Charge clearing; input tax |
| Selling and buying | Delivered, not invoiced (reversed by the invoice) | Unbilled sales accrual | Revenue |
| Selling and buying | Invoiced before delivery | Receivable | Deferred revenue; output tax |
| Selling and buying | Release of deferred revenue on delivery | Deferred revenue | Revenue |
| Selling and buying | Drop-shipped goods billed | Cost of goods sold; input tax | Payable |
| Selling and buying | Import duty for a module entity (changes `J173`), then added cost | Charge clearing; input tax | Customs clearing |
| Point of sale | Till float issued or cash paid in | Till | Main cash |
| Point of sale | Bill with several tenders | Till; settlement clearing | Revenue; output tax |
| Point of sale | Cash short or over | Cash short and over (short), or till (over) | Till (short), or cash short and over (over) |
| Point of sale | Counter refund | Sales returns; output tax | Till, settlement clearing or voucher liability |
| Point of sale | Exchange: return leg and new bill | Sales returns and output tax; exchange clearing; tender | Exchange clearing; revenue and output tax |
| Point of sale | Points earned | Loyalty deferral (contra revenue) | Loyalty liability |
| Point of sale | Points redeemed | Loyalty liability; till | Revenue; output tax |
| Point of sale | Points expired | Loyalty liability | Breakage income |
| Manufacturing | Material consumed | Work in progress, order cost | Work in progress, material (or the store account) |
| Manufacturing | Secondary item received | Item inventory | Work in progress, order cost |
| Manufacturing | Order cost residual at close | Production variance (or work in progress, order cost) | Work in progress, order cost (or production variance) |
| Manufacturing | Standard cost output with variance | Inventory at standard; production variance if adverse | Work in progress, order cost; production variance if favourable |
| Manufacturing | Disassembly | Component inventory | Finished goods inventory |
| Manufacturing | Job work receipt not yet billed | Processed inventory | Stock at job worker; goods received not billed |
| Manufacturing | Goods returned to job worker | Stock at job worker; goods received not billed or the debit note | Processed inventory |
| Manufacturing | Abnormal loss from order cost (changes `J151`) | Abnormal waste | Work in progress, order cost |
| Payroll and HR | Recoveries and claims in the register | Staff payable; salary payable | Salary payable; staff advance and staff loan |
| Payroll and HR | Staff loan disbursed | Staff loan | Bank |
| Payroll and HR | Staff loan interest | Staff loan | Interest income |
| Payroll and HR | Benefit provision | Employee benefit expense | Gratuity, leave or bonus provision |
| Payroll and HR | Provision used | Provision; expense for any shortfall | Salary payable; salary tax payable |
| Payroll and HR | Recovery at exit | Salary payable | Staff advance; recovery income |
| Fixed assets and projects | Capitalising consumed items | Asset cost or capital work in progress; accumulated depreciation of a consumed asset | Inventory; consumed asset cost; service expense |
| Fixed assets and projects | Tax layer adjustment (reversed if lower) | Depreciation expense, tax layer | Accumulated depreciation, tax layer |
| Fixed assets and projects | Transfer between branches | Destination asset cost; source accumulated depreciation; inter-branch | Source asset cost; destination accumulated depreciation; inter-branch |
| Fixed assets and projects | Revaluation | Asset cost (up); surplus then revaluation loss (down) | Revaluation surplus or gain (up); asset cost (down) |
| Fixed assets and projects | Impairment (reversal is the opposite, capped) | Impairment loss | Accumulated impairment |
| Fixed assets and projects | Repair capitalised | Asset cost | Inventory; repair expense |
| Fixed assets and projects | Repair parts expensed | Repair expense | Inventory |
| Fixed assets and projects | Split | New asset cost; old accumulated depreciation | Old asset cost; new accumulated depreciation |
