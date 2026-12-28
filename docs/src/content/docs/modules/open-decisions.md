---
title: "Module decisions"
description: "Every decision the module pages had left open, decided under the flexibility principle, and the posting rules accepted into the catalogue."
sidebar:
  order: 9
---

[core] Contract decisions apply to every module. Each module decision inherits its [owning layer](/product/layer-map/#capability-owners).

This page lists the decisions the module pages had left open. All 52 were decided on 27 December 2026 under the [flexibility principle](/product/flexibility-principle/). The module pages and the [module contract](/modules/module-contract/) carry the detail.

The last column says what kind of decision it is:

- **Guide**: a rule and the user's intent could conflict. The user may go on, with a warning and a record.
- **Option**: two legitimate ways exist. Both are offered and the default is stated.
- **Scope**: a question of what to build first. The feature is in the product and must not be designed out.
- **Technical**: ownership or mechanics, with no effect on what a user may do.

Each decision can be changed later. A changed decision is a new row here with its date, not an edit of the old one.

## Decisions

| Page and number | Question | Decision | Kind |
|---|---|---|---|
| [Module contract](/modules/module-contract/#decisions-taken) 1 | A movement back-dated before a count: restate the count, or refuse the movement | Allowed. The count is restated by a linked adjustment, shown in the preview with a warning, and the user gives a reason. Approval only if the entity asks for it. | Guide |
| [Module contract](/modules/module-contract/#decisions-taken) 2 | Above how many affected movements does revaluation run as a job | A background job above a threshold the entity can change; start at 1,000 and adjust from measurement. The user's own posting never waits for it. | Technical |
| [Module contract](/modules/module-contract/#decisions-taken) 3 | May revaluation post into a soft-closed period when the actor holds the exempt role | Yes for an actor allowed to post there. For anyone else it posts in the first open period, linked to the original date, with a note. It is never refused. | Guide |
| [Module contract](/modules/module-contract/#decisions-taken) 4 | May one entity use a module at some branches and a feed at others for the same stream | Allowed. The source is chosen per entity, stream and branch; per entity is the default. C8 changes to say so. | Option |
| [Module contract](/modules/module-contract/#decisions-taken) 5 | Is point of sale usable without selling and buying | Allowed. A counter bill is the core sales invoice; orders, price rules and schemes come only when selling and buying is on. | Option |
| [Module contract](/modules/module-contract/#decisions-taken) 6 | Should reversals of stock documents be allowed to carry a later date than the original | Allowed. The default is the original date; a later date warns that stock and value between the two dates stay as first posted. | Guide |
| [Inventory](/modules/inventory/#decisions-taken) 1 | Is negative stock offered at all | Offered, at level warn by default: the issue goes through, is valued provisionally, is corrected when the receipt arrives and shows as an exception until then. Serial and batch items follow the same rule, with the serial or batch marked "not yet received". An entity may set stop per location or item group. | Guide |
| [Inventory](/modules/inventory/#decisions-taken) 2 | Is LIFO offered in India | Offered. The India pack warns that LIFO is not accepted for statutory books and marks the statutory statements; management books may use it freely. | Guide |
| [Inventory](/modules/inventory/#decisions-taken) 3 | Is Standard Cost in the first release | In the product. Built after moving average and FIFO; nothing built earlier may prevent it. | Scope |
| [Inventory](/modules/inventory/#decisions-taken) 4 | May an item have different valuation methods in different entities | Yes, per entity. A change of method is allowed and posts a revaluation. | Option |
| [Inventory](/modules/inventory/#decisions-taken) 5 | Which page owns goods receipt and delivery documents | Selling and buying owns the documents; inventory owns their stock effect. Without selling and buying, inventory's plain receipt and issue documents do the job. | Technical |
| [Inventory](/modules/inventory/#decisions-taken) 6 | Are packing slips enough for dispatch, with trips and carriers outside | Yes. Transporter and vehicle details are free fields on the dispatch; trips and carriers can be added later. | Scope |
| [Inventory](/modules/inventory/#decisions-taken) 7 | Periodic inventory for a module user who wants quantities without perpetual accounting | Supported. The entity chooses perpetual or periodic accounting; quantities are tracked either way. | Option |
| [Inventory](/modules/inventory/#decisions-taken) 8 | Should the groups marked "Scanned" be reviewed before build | Yes, review before build. This is a quality step for the builders, not a check on users. | Technical |
| [Selling and buying](/modules/trade/#decisions-taken) 1 | Accrue delivered, unbilled lines at period end, or at each delivery | Entity setting: at period end (default) or at each delivery. | Option |
| [Selling and buying](/modules/trade/#decisions-taken) 2 | Credit limit action at order confirmation and delivery: same as at invoice | One setting by default; the entity may set a different level for order, delivery and invoice. The default level is warn at every stage. | Guide |
| [Selling and buying](/modules/trade/#decisions-taken) 3 | Is supplier sourcing (requests for quotation and scorecard) in the first release | In the product as an optional feature; built later. | Scope |
| [Selling and buying](/modules/trade/#decisions-taken) 4 | Is commission only reported, or also accrued | Reported by default; accrual is an option the entity can switch on. | Option |
| [Selling and buying](/modules/trade/#decisions-taken) 5 | May a price rule's condition be a free expression (TRD-R-113) | Decision tables are the default. A free expression is also allowed, in a restricted expression language that can only read the document and return a value; it is versioned and can be tested before use. | Option |
| [Selling and buying](/modules/trade/#decisions-taken) 6 | Are orders numbered in a legal series | An ordinary series that may have gaps; an entity may choose a gapless series. | Option |
| [Selling and buying](/modules/trade/#decisions-taken) 7 | Is the billed-before-delivery deferral the default for goods | Entity accounting policy. Default: recognise at invoice, with a period-end list of goods invoiced and not delivered. Option: defer until delivery, per entity or item group. | Option |
| [Selling and buying](/modules/trade/#decisions-taken) 8 | Does inventory or this module own the added-cost posting rule | Kernel catalogue, listed once, raised by either module. | Technical |
| [Point of sale](/modules/point-of-sale/#decisions-taken) 1 | Post per bill, or also offer a per-shift summary | Both offered; per bill is the default. | Option |
| [Point of sale](/modules/point-of-sale/#decisions-taken) 2 | Is offline billing in the first release | In the product from the first release. | Scope |
| [Point of sale](/modules/point-of-sale/#decisions-taken) 3 | May offline billing require negative stock to be allowed at the counter's location | No special requirement. With negative stock at warn, an offline bill always syncs and posts in one commit; any shortfall shows as an exception. | Guide |
| [Point of sale](/modules/point-of-sale/#decisions-taken) 4 | A synced bill whose tax differs from the platform's check: accept as printed, or hold | Accept as printed and raise an exception. | Guide |
| [Point of sale](/modules/point-of-sale/#decisions-taken) 5 | A late bill for a locked period: post on the first open date, or reopen | Post on the first open date, linked to the bill date, with a note; no approval by default. Reopening the period stays available to those allowed. The tax return period follows the pack. | Guide |
| [Point of sale](/modules/point-of-sale/#decisions-taken) 6 | Cash refund without the original bill | Allowed with a reason. An entity may limit it to a voucher or ask for approval. | Guide |
| [Point of sale](/modules/point-of-sale/#decisions-taken) 7 | Do loyalty points apply to core invoices outside the counter | Yes. Loyalty rules belong to the core and work with or without the counter. | Option |
| [Point of sale](/modules/point-of-sale/#decisions-taken) 8 | Cancel a bill within an open shift, or returns only | Allowed with a reason; approval only if the entity asks for it. | Guide |
| [Manufacturing](/modules/manufacturing/#decisions-taken) 1 | When actual operation cost arrives after all output is received, revalue the output or take a variance | Variance by default; the entity may choose to revalue earlier output instead. | Option |
| [Manufacturing](/modules/manufacturing/#decisions-taken) 2 | Is the planned loss percentage on the bill the test for abnormal loss | The bill's planned loss percentage is the default test; the user may reclassify any loss with a reason. | Guide |
| [Manufacturing](/modules/manufacturing/#decisions-taken) 3 | Is standard cost production in the first release | In the product, with standard cost in inventory. | Scope |
| [Manufacturing](/modules/manufacturing/#decisions-taken) 4 | Is applied overhead rate based on workstation cost rows enough, or is a normal-capacity calculation needed | Workstation rates by default; a normal-capacity calculation is an option. Under-absorption is reported at period end. | Option |
| [Manufacturing](/modules/manufacturing/#decisions-taken) 5 | Must under-absorbed overhead be allocated to closing stock at year end | The accountant decides. The system proposes an allocation to closing stock and posts it only when accepted. | Option |
| [Manufacturing](/modules/manufacturing/#decisions-taken) 6 | Is material requirements planning and product design import in the first release | In the product as optional features; built after bills, work orders, costing and job work. | Scope |
| [Manufacturing](/modules/manufacturing/#decisions-taken) 7 | Are operation checks that the source enforces only on screen enforced by the server | Every check runs on the server, so people, API callers and agents get the same answer. Each is at level warn by default; an entity may raise it. | Guide |
| [Payroll and HR](/modules/payroll-and-hr/#decisions-taken) 1 | Is salary payable always kept per employee. Payroll accounting allows a total by setting, which K6 does not fit | Both, by setting. Per employee is the default; with a total, the per-employee detail stays in the payroll register. K6 is amended to allow it. | Option |
| [Payroll and HR](/modules/payroll-and-hr/#decisions-taken) 2 | Is statutory computation in the first release, or only leave, attendance and the register | Records and register first; statutory computation is added per component and state as packs are verified. A user may always enter or override a statutory amount by hand, with a note. | Scope |
| [Payroll and HR](/modules/payroll-and-hr/#decisions-taken) 3 | Staff loans: a module record or the core loan record | The core loan record, recovered through pay. | Technical |
| [Payroll and HR](/modules/payroll-and-hr/#decisions-taken) 4 | Is salary tax withholding added to the tax engine as a new determination kind | Yes, as a new determination kind in the tax engine. | Technical |
| [Payroll and HR](/modules/payroll-and-hr/#decisions-taken) 5 | Are recruitment and performance part of the first release | In the product as optional features; built later. | Scope |
| [Payroll and HR](/modules/payroll-and-hr/#decisions-taken) 6 | May HR records be used while pay comes from a feed | Yes. | Option |
| [Payroll and HR](/modules/payroll-and-hr/#decisions-taken) 7 | Gratuity provision: monthly rule or actuarial figure for the first release | Both: the monthly rule, replaced by an actuarial figure when one is supplied. | Option |
| [Fixed assets and projects](/modules/assets-and-projects/#decisions-taken) 1 | Post tax-layer block depreciation monthly (provisional) or only at year end | At year end by default; a monthly provisional posting is an option. | Option |
| [Fixed assets and projects](/modules/assets-and-projects/#decisions-taken) 2 | Is the revaluation model offered in the first release | Offered, alongside the cost model. | Scope |
| [Fixed assets and projects](/modules/assets-and-projects/#decisions-taken) 3 | When a late cost changes an asset, catch up the missed depreciation at once or spread it over remaining life | Spread over the remaining life by default; the user may choose to catch up at once when recording the change. | Option |
| [Fixed assets and projects](/modules/assets-and-projects/#decisions-taken) 4 | Are maintenance plans in the first release | Optional feature; built later. | Scope |
| [Fixed assets and projects](/modules/assets-and-projects/#decisions-taken) 5 | Should projects be a separate module switch from fixed assets | Yes, separate switches. | Option |
| [Fixed assets and projects](/modules/assets-and-projects/#decisions-taken) 6 | Should timesheet cost be allocated to projects in the management layer from payroll | Offered as an allocation rule, off by default. | Option |
| [Fixed assets and projects](/modules/assets-and-projects/#decisions-taken) 7 | Are leases part of this module | Leases stay in the core workflow, available with or without the module; the module may add lease-asset records later. | Scope |
| [Fixed assets and projects](/modules/assets-and-projects/#decisions-taken) 8 | Is shift-based depreciation needed at launch | Offered as a method; built after the standard methods. | Scope |

## Further points decided while applying

Applying the decisions to the pages raised points the table above did not settle. They were decided the same day on the same principle.

| Point | Decision | Kind |
|---|---|---|
| Stock transfer between a branch on the module and a branch on a feed | The module branch posts an issue to a stock-in-transit account; the feed branch reports the receipt through its feed; the in-transit balance clears when that receipt arrives. An old in-transit balance shows on the exception list. | Technical |
| An entity sets negative stock to stop, and a bill arrives from an offline counter | Stop applies to entry made online. A bill made offline still posts when it syncs, because the sale has already happened, and raises an exception. | Guide |
| A loss where the bill of materials states no planned loss | Treated as normal by default; the user may classify it as abnormal, with a reason. | Guide |
| Year-end allocation of under-absorbed overhead | Debit inventory (work in progress and finished goods), credit production overhead variance, posted only when the accountant accepts the proposal. The same event writes a value-only adjustment in the stock ledger, so the two ledgers still agree. | Technical |
| Cancelling a counter bill whose loyalty points were already spent | Allowed, with a reason. The customer's points balance may go negative; a negative balance shows on the exception list. | Guide |
| Refund without the original bill | The price defaults to the current price-list price and may be changed with a reason. The returned stock is valued at the item's current value at that location. | Guide |
| Any module setting whose default was stop | The default becomes warn; stop stays available as a level the entity may choose. This covers, among others, a missing or rejected inspection, negative rates, repeated items, zero-quantity lines, orders from expired quotations and the offline billing limits. | Guide |
| Re-opening a closed work order | Allowed for a permitted user, with a reason. Released reservations and discarded draft job cards are not restored by themselves. Going over a production plan row's limit is a warning. | Guide |
| A manual journal to a control account that a module owns | Allowed, with a warning and a reason. The amount shows as a reconciling item on that account's reconciliation until someone assigns it. Every other control account follows the same rule; receivable, payable and tax accounts keep their conditions (special permission, party, bill reference). An entity on periodic stock accounting shows no separate line, because its period-end stock entry absorbs the journal. | Guide |
| A change of valuation method | Posts a revaluation under `J186` between inventory and the stock adjustment role. History is unchanged. | Technical |
| Commission accrual, where switched on | Debit commission expense, credit commission payable. | Technical |

Not changed: "self-approval of leave and claims" stays blocked by default, because it is an access right, which the principle leaves to the entity.

## Older refusals revised

After the decisions were applied, four independent reviews read the pages in full and listed the most significant statements that still refused or blocked something and that no decision covered. Each was decided the same day on the same principle. This table covers the module pages, the manufacturing specification, the tax engine and external sub-ledgers. "Kept" means the refusal stays, with the reason: it protects one of the things that stay firm.

| Tag | What was refused | Decision | Rests on |
|---|---|---|---|
| SWEEP-R1-1 | Delivery where the rule pack requires an invoice at or before the movement | Check at level warn, with the statutory consequence shown. The delivery goes through. | F7 |
| SWEEP-R1-2 | Cancellation, or a stock movement, dated in a locked period or before the stock lock date | Never refused. An actor with the right to post there posts on the date. For anyone else it posts in the first open period, linked to the original date, with a note. | F1 |
| SWEEP-R1-3 | Standard-cost item: a movement dated before the latest cost point | Allowed with a warning. It is valued at the standard in force on its date; any difference goes to variance. | F1 |
| SWEEP-R1-4 | Locking a period while a revaluation is pending | The lock request is accepted and takes effect when the revaluation finishes; the user is told. | F1 |
| SWEEP-R1-5 | The feed inbox and the module each refuse the stream the other owns | KEPT. One source per stream and branch prevents the same stock being posted twice. The entity changes the source by a cut-over, which is always available. | firm: figures |
| SWEEP-R1-6 | Enabling or disabling a module only at a period boundary and only with conditions met | Allowed on any date at level "ask for a reason". Open documents stay readable and are finished or cancelled in the core; balances move by the cut-over entry on that date. | F1 |
| SWEEP-R1-7 | A stock-to-ledger difference blocks the lock | Check at level "ask for a reason". | F2 |
| SWEEP-R1-8 | Billing above the ceiling, and billing a quantity a second time | Check at level warn; the entity may raise it. | F2 |
| SWEEP-R1-9 | Shift close waits until every bill has reached the platform | The shift can close with a warning. A bill that arrives later posts on the first open date, linked to its bill date. | F1 |
| SWEEP-R1-10 | Offline counter: no credit sales, no redemption of points, vouchers or limited coupons, no return of a bill the device does not hold | Entity setting, allowed with a warning by default. They are accepted offline and checked at sync; a shortfall (points, voucher value, credit limit) shows as an exception. A return of a bill the device does not hold is handled as a refund without the original bill. | F1, F4 |
| SWEEP-R1-11 | A duplicate device series or number, or the same idempotency key with different content | KEPT. Two different documents cannot share one identity; the caller gets the first document back or picks a new number. | firm: history |
| SWEEP-R1-12 | Cash short or over above a set amount needs a second person | Default level "ask for a reason". Approval by a second person is an option the entity may set. | F2 |
| SWEEP-R1-13 | A refund against a bill above what was paid and not yet refunded | Check at level "ask for a reason". The excess is posted as a sales allowance. | F1 |
| SWEEP-R1-14 | An unpaid part of a bill with no named customer | It posts to the entity's walk-in customer account and an exception asks for the customer. The right to sell on credit stays a permission. | F6 |
| SWEEP-R2-1 | Saving a bill of materials with a zero quantity, an inactive sub-bill or a disabled item (MFG-R-006) | Check at level warn. | F2 |
| SWEEP-R2-2 | Plan posting above the sales order ceiling (MFG-R-033); work order above the plan row limit (MFG-R-043); requests, transfers and output above allowances (MFG-R-061, R-062, R-075); consumption above the reserved quantity (MFG-R-064); a card processing more than earlier operations allow (MFG-R-073); an order above the blanket order allowance (MFG-R-095) | Each is a check at level warn; the entity may raise it. Worked examples that show a refusal show the warning instead. | F2 |
| SWEEP-R2-3 | Timer start and pause refusals (MFG-R-071) | Checks at level warn, like the manual time log. | F2 |
| SWEEP-R2-4 | A missing rate for a secondary item (MFG-R-105) | It is valued provisionally at zero and an exception asks for the rate. | F6 |
| SWEEP-R2-5 | A failed service receipt stops the subcontracting receipt (MFG-R-109) | The goods receipt goes through; the service receipt is raised as an exception. | F6 |
| SWEEP-R2-6 | A document line with no matching tax rate | Not refused. A person may enter the tax treatment by hand, with a reason. An unattended posting posts the line with no tax, marks the document "tax undetermined" and raises an exception. Before a document so marked is sent to a government system the user is warned. | F6, F7 |
| SWEEP-R2-7 | A back-calculation residue above the tolerance | Check at level warn. The residue goes to the round-off line within its bound, else to the unassigned postings account with an exception. | F6 |
| SWEEP-R2-8 | A discount above the grand total, or with no basis | With no basis, the net total is used. Above the total is a check at level warn. | F2, F6 |
| SWEEP-R2-9 | A second summary for one source session | KEPT. It would post the same session twice; a correction is sent as a new version of the first summary. | firm: figures |
| SWEEP-R2-10 | The stock-to-ledger check gates the year-end close | Check at level "ask for a reason". | F2 |
| SWEEP-R2-11 | Disabling a module needs no open documents and zero or handed-over balances (three module pages) | Allowed at level "ask for a reason". Open documents stay readable and are finished or cancelled in the core; balances move by the cut-over entry. | F1 |

## Clarifications dated 28 December 2026

| Earlier decision | Current interpretation |
|---|---|
| SWEEP-R1-5, SWEEP-R1-8, SWEEP-R2-9 [review S2-36] | Evidence that arrives through the channel that does not own the stream is accepted and kept, and is not posted through that channel. An event the owner does not hold is proposed to the owner with its origin key. SWEEP-R1-5 stays a kept refusal for a second posting of the same fact. Preserve source identity across a handover. Over-billing warns on a separate commercial claim. Never reuse an already consumed movement, clear one accrual twice or post a second copy of a feed session. A replacement summary reverses or adjusts only the prior effect. |
| Negative rates and SWEEP-R2-7 [review S2-36] | Negative commercial prices can warn. An exchange rate used in a calculation is always positive. Preserve original currency pending a usable rate. Balance residuals within the rounding bound or by the user's choice of unassigned posting, including a recorded standing choice. Otherwise keep the draft. |
| POS-5 and SWEEP-R1-9 [review S2-36] | Read "first open date" with invariant K5. A late bill whose date is still open posts on its bill date. For a locked date, an ordinary sync posts on the first open date, linked to the bill date, with a note. An actor with the right to post in the locked period may post on the bill date. In summary mode the late bill enters a linked supplement. No approval is needed by default. |
| POS-1 and POS-3 [review S2-36] | In summary mode sync records the issued bill and pending effects once. Post its stock and journal together as part of the sealed summary. Late bills are supplements. Offline stock shortages never discard a sale. |
| POS-5 and MFG-5 [decision OPUS-5] | The decision lines on the module pages are restored to their first wording. The later behaviour now stands beside them as follow-ups dated 28 December 2026. |
| SWEEP-R1-12 [decision OPUS-12] | Cash short or over is a check at level warn and appears on the [owner's daily exception list](/workflows/reporting/#daily-and-month-end-views). Ask for a reason and ask for approval stay options of the entity. This replaces the default level ask for a reason. |
| Cancelling a counter bill whose loyalty points were already spent [decision OPUS-12] | Allowed at level warn, with an optional reason, and shown on the owner's daily exception list. This replaces "with a reason". |
| Voids after payment, similar photos, payment requests above dues, till and count differences, unbilled tickets [decision OPUS-12] | These protect only the business itself, so they warn and go to the owner's daily exception list. Checks that protect someone outside, and separation of duties, are unchanged. |
| Close with documents still open (CORE-7, GD-B-016) [decision OPUS-10] | Late documents after a soft close follow [period close](/workflows/period-close/). |
| Manufacturing needs inventory [review S2-15] [decision OPUS-7] | Inventory is recommended, not required. [Without inventory](/modules/manufacturing/#without-inventory) states what the core does instead. |
| Count and custody rules of the inventory module [decision OPUS-6] | One section, [physical evidence and counts](/modules/inventory/#physical-evidence-and-counts), replaces the two that overlapped. |

## Posting rules accepted into the catalogue

All 49 are accepted and are listed in the [posting-rule catalogue](/core/posting-rule-catalogue/) as `J181` to `J224`, or as variants of `J034`, `J036`, `J037`, `J151` and `J173`. Four more rules were added the same day: commission accrual (`J225`), the allocation of under-absorbed overhead (`J226`), the period-end stock entry for an entity on periodic stock accounting (`J227`) and the excess part of a refund, posted as a sales allowance (`J228`, with the new account role `R327`). "Changes" marks a variant of a rule that was already there, for an entity that runs the module. Roles are account roles; tax lines come from the [tax engine](/core/tax-engine/). An event raised by two modules is listed once. Where an entity has not mapped a role to an account, the line posts to the unassigned postings account and an exception is raised (rule F6).

[review S2-37] Read the historical decisions above with these 28 December 2026 qualifications. Under AS 2 unallocated overhead remains expense. Limit the default J226 proposal to supported corrections, with idle capacity excluded. Debit the appropriate order, finished stock or sold cost share once. Show a warning on departure. `R-SW-002` The table illustrates perpetual stock. Use the module's periodic treatment and J227 for periodic inventory. Apply the separate contra balances on impaired asset transfers and splits.

| Module | Event | Debit role | Credit role |
|---|---|---|---|
| Inventory | Stock receipt without supplier | Inventory | Stock adjustment |
| Inventory | Repack | Inventory (output) | Inventory (input); charges absorbed |
| Inventory | Internal consumption | Expense | Inventory |
| Inventory | Location transfer between stock accounts | Destination inventory | Source inventory |
| Inventory | Count difference | Inventory (surplus), or stock adjustment (shortage) | Stock adjustment (surplus), or inventory (shortage) |
| Inventory | Stock valuation adjustment | Debit role of original for a cost increase, credit role for a decrease [review S2-37] | Opposite role, with method changes against stock adjustment |
| Inventory (raised also by selling and buying) | Added cost on stock | Inventory | Charge clearing |
| Inventory | Debit note that moves stock, with price difference (changes `J036`) | Payable plus signed price difference | Inventory and applicable reversed input. For a prior J191 movement use supplier return clearing |
| Inventory | Standard cost revaluation | Inventory, or revaluation | Revaluation, or inventory |
| Inventory | Opening stock | Inventory | Opening difference |
| Inventory | Source cut-over from a feed | Inventory; stock adjustment for a shortfall | Inventory held for the feed plus stock adjustment for a surplus under [J190](/core/posting-rule-catalogue/) |
| Selling and buying | Bill match with price difference (changes `J034`) | Goods received not billed; input tax; charge clearing (purchase price difference for a standard-cost item) | Payable |
| Selling and buying | Supplier return of stock under J191 | Unbilled accrual before billing or supplier return clearing after billing, with signed price difference | Inventory |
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
| Manufacturing | Goods returned to job worker | Stock at job worker plus remaining unbilled accrual or billed AP under J210 | Processed inventory plus applicable input reversed by the billed note once |
| Manufacturing | Abnormal loss from order cost (changes `J151`) | Abnormal waste | Work in progress, order cost |
| Payroll and HR | Recoveries and claims in the register | Staff payable; salary payable | Salary payable; staff advance and staff loan |
| Payroll and HR | Staff loan disbursed | Staff loan | Bank |
| Payroll and HR | Staff loan interest | Staff loan | Interest income |
| Payroll and HR | Benefit provision | Employee benefit expense | Gratuity, leave or bonus provision |
| Payroll and HR | Provision used | Provision; expense for any shortfall | Gross salary payable. Ordinary salary tax arises at payment through J106 `R-SW-005` [review S2-37] |
| Payroll and HR | Recovery at exit | Salary payable | Staff advance; recovery income |
| Fixed assets and projects | Capitalising consumed items | Asset cost or capital work in progress; accumulated depreciation of a consumed asset | Inventory; consumed asset cost; service expense |
| Fixed assets and projects | Tax layer adjustment (reversed if lower) | Depreciation expense, tax layer | Accumulated depreciation, tax layer |
| Fixed assets and projects | Transfer between branches | Destination asset cost; source accumulated depreciation; inter-branch | Source asset cost; destination accumulated depreciation; inter-branch |
| Fixed assets and projects | Revaluation | Asset cost (up); surplus then revaluation loss (down) | Revaluation surplus or gain (up); asset cost (down) |
| Fixed assets and projects | Impairment (reversal is the opposite, capped) | Impairment loss | Accumulated impairment |
| Fixed assets and projects | Repair capitalised | Asset cost | Inventory; repair expense |
| Fixed assets and projects | Repair parts expensed | Repair expense | Inventory |
| Fixed assets and projects | Split | New asset cost; old accumulated depreciation | Old asset cost; new accumulated depreciation |
