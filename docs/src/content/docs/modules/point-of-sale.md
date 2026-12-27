---
title: "Point-of-sale module"
description: "Counter shifts, bills, tenders, returns, offline billing, loyalty points and gift vouchers on top of selling and buying."
sidebar:
  order: 7
---

This page says how point of sale attaches to our kernel. There is no separate domain specification. The source behaviour is in the knowledge base rule records of the sales invoice package, cited here as ids beginning E-ACC-SINV. A counter bill is a sales document, so [selling and buying](/modules/trade/) and [sales and receivables](/workflows/sales-and-receivables/) apply to it. The [module contract](/modules/module-contract/) is binding.

## Purpose and boundary

The module lets a cashier bill, collect and hand over goods quickly, account for the till, and keep billing when the network is down.

| Inside the module | Left elsewhere |
|---|---|
| Counter profile, cashier assignment, billing device | Invoices, credit notes, later collections, open items: core |
| Shift: opening float, till movements, tender-wise closing, cash short and over | Price lists, schemes, coupons: [selling and buying](/modules/trade/) |
| Counter bill, counter return and exchange | Tax, including price-inclusive back-calculation: [tax engine](/core/tax-engine/) |
| Offline billing and synchronisation | Stock, batches and serials: [inventory](/modules/inventory/) and the kernel |
| Loyalty points and gift vouchers | Payment gateway settlement and bank matching: core |
| | Table service, kitchen orders, hotel folios: sector packs ([restaurants](/sectors/restaurants-and-food-service/), [hotels](/sectors/hotels-and-lodging/)) |

## Dependencies

~~~mermaid
flowchart LR
  CORE["Core documents, posting and tax engines, bank and cash masters"] --> TRD["Selling and buying"]
  TRD --> POS["Point of sale"]
  INV["Inventory"] -.->|"stocked goods"| POS
  POS --> SEC["Retail, restaurant and pharmacy sector packs"]
~~~

| Rule | Detail |
|---|---|
| Requires | Selling and buying, and through it the core |
| Uses | Inventory, for stocked goods |
| Required by | No module |
| Enable | From a period start. Needs a till account per counter or branch, a clearing account per electronic tender provider, a cash short and over account, voucher and loyalty liability accounts where used, device number series, counter profiles and cashier roles. The counter sales stream must not be a feed from that date |
| Disable | From a period boundary, with every shift closed, every device synchronised, and till, clearing and liability balances settled or handed over with a matching opening balance |

## Records

| Record owned by the module | Source behaviour |
|---|---|
| Counter profile (location, price list, tenders, permissions) and cashier assignment | (E-ACC-SINV-010), (E-ACC-SINV-025) |
| Billing device and its number series | New |
| Shift with opening float and closing count | (E-ACC-SINV-023), (E-ACC-SINV-574) |
| Till movement (paid in, paid out, cash drop) | New |
| Synchronisation batch and exception | New |
| Loyalty programme and points ledger | (E-ACC-SINV-311), (E-ACC-SINV-315); [trade cycles part 2](/domain-specs/trade-cycles-2/) TRD-R-128 to TRD-R-131 |
| Gift voucher and its ledger | [Sales and receivables](/workflows/sales-and-receivables/#coupons); `J167` |

| Shared master extended | What the module adds | Defined in |
|---|---|---|
| Party | Loyalty enrolment; default walk-in customer per counter (new) | (E-ACC-SINV-923) for enrolment |
| Item | Which item groups a counter sells; search fields | (E-ACC-SINV-020), (E-ACC-SINV-162) |
| Location | Counter and its stock location | (E-ACC-SINV-010) |
| Bank and cash, payment methods | Tenders allowed at a counter, which may be refunded, till and clearing accounts | (E-ACC-SINV-147); [master data](/core/master-data/#banks-cash-and-payment-instruments) |

## Documents

All documents follow the [core lifecycle](/core/documents/#lifecycle). A counter bill is created and posted in one step when no approval applies.

| Document | Sub-states | Stock ledger | General ledger | Source rule ids |
|---|---|---|---|---|
| Shift | open, closing, closed, exception | None | Float, and cash short or over at close | (E-ACC-SINV-023), (E-ACC-SINV-030), (E-ACC-SINV-038) |
| Counter bill (a sales invoice) | paid, partly paid, credit; waiting to sync | Outward | Tenders, revenue, output tax; cost of goods sold | (E-ACC-SINV-191), (E-ACC-SINV-299) |
| Counter return (a credit note) | refunded, store credit | Inward | Returns and reversed tax against the refund | (E-ACC-SINV-692), (E-ACC-SINV-697) |
| Till movement | none | None | Between till and another cash or expense account | None |
| Gift voucher issue | none | None | Tender against voucher liability | `J167` |

### Counter and shift

1. A cashier opens a shift on a counter by counting the opening float per cash tender. One open shift per counter and per cashier (E-ACC-SINV-026), (E-ACC-SINV-027). Opening needs a connection.
2. Every bill, return and till movement carries the shift id. The shift's content is not worked out later from owner and time (E-ACC-SINV-046).
3. At close the cashier counts each tender. Expected per tender is the float plus receipts and paid-ins, less change, refunds, paid-outs and drops. Change comes from cash (E-ACC-SINV-048).
4. Closing is refused until every bill of the shift has reached the platform, matched by device sequence range, count and tender totals (E-ACC-SINV-038).
5. A cash difference posts as short or over. A difference on card or UPI is not posted: it stays in clearing and is investigated against the settlement.
6. A difference above a set amount needs approval by a person other than the cashier.

### The counter bill

- Prices may include tax. The tax engine back-calculates the net value and posts any residue as a rounding line ([tax-inclusive back-calculation](/core/tax-engine/#tax-inclusive-back-calculation)). Stored tax lines are what is printed and reported (C7).
- Several tenders pay one bill. Their sum less change equals the amount collected. Any unpaid part needs a named customer, the right to sell on credit and the credit check (E-ACC-SINV-245).
- A posted bill is not edited. While its shift is open and its [freeze level](/core/documents/#freeze-levels) allows, it may be cancelled with a reason, which reverses its entries. After that it is corrected by a return.

### Returns and exchanges

- A return names the original bill and passes the [core return tests](/core/documents/#returns-credit-and-debit-notes). Each line is limited to what remains returnable (TRD-R-095).
- Price, discount and tax come from the original line. Pricing rules are not applied again.
- The refund is proposed in the original tenders, net of change already given, cash first (E-ACC-SINV-697). A refund never exceeds what was paid and not yet refunded.
- A return without the original bill needs an explicit reason and approval, and is credited as a voucher unless a permitted role chooses cash.
- An exchange is a return and a new bill committed together. The return value pays part of the new bill through an exchange clearing account that ends at zero.

## Events sent to the posting engine

Every event carries entity, branch, counter, device, shift, business date and time, source document and line, tenders, tax lines, and the idempotency key.

| Event | Raised when | Extra facts | Posting by account role (debit / credit) | Reversal |
|---|---|---|---|---|
| Till float issued (proposed) | A shift opens with a float, or cash is paid in | Source cash account | Till / main cash | Cancel the opening |
| Cash sale (`J003`) | A bill is paid in cash | Lines, tax | Till / revenue and output tax | Cancel or return |
| Electronic tender (`J004`) | Card or UPI accepted | Provider, reference | Settlement clearing / sales and output tax, or receivable if already billed | Cancel or return |
| Bill with several tenders (proposed form of `J003` and `J004`) | One bill, several tenders | Tender lines | A debit per tender / revenue and output tax once | Cancel or return |
| Credit part (`J001`) | A bill leaves a balance | Customer | Receivable / revenue and output tax | Core rules |
| Rounding (`J060`, `J061`) | Total rounded | Difference | As in the catalogue | With the bill |
| Stock sold (`J150`) | A bill moves stock | Item, batch, serial | Cost of goods sold / inventory | With the bill |
| Payout and fees (`J005`) | Settlement matched | Bank line | As in the catalogue | Core |
| Cash drop and bank deposit (`J065`, `J066`) | Cash leaves the till and reaches the bank | Bag reference | As in the catalogue | Reverse |
| Till expense (`J068`) | A paid-out is approved | Receipt | Expense and input tax / till | Reverse |
| Cash short or over (proposed) | A shift closes with a difference | Counted, expected | Cash short and over / till, or the reverse | Correction of the count |
| Counter refund (proposed; `J009` and the refund in one journal) | A return is refunded at the counter | Original bill | Sales returns and output tax / till or clearing or voucher liability | Cancel the return |
| Customer stock return (`J010`) | A return is accepted | Original issue line | Inventory / cost of goods sold | With the return |
| Gift voucher issued, redeemed, expired (`J167`) | Voucher lifecycle | Voucher | As in the catalogue, with the till or clearing account where the catalogue says bank | Cancel the document |
| Points earned, redeemed, expired (proposed) | A bill, a redemption or an expiry run | Programme, points, value | See proposed additions | Reversing ledger entry |

One bill raises one journal that carries all its legs, so the bill, its tenders, stock and tax commit together (C1).

### Per bill or per shift summary

Design decision: how many small bills reach the ledger. The source can post each checkout at once, or hold receipts and merge them into invoices per customer at shift close (E-ACC-SINV-039), (E-ACC-SINV-058), (E-ACC-SINV-093), (E-ACC-SINV-473).

| | Per bill (recommended) | Per shift summary |
|---|---|---|
| Ledger | One journal per bill | One journal per shift, listing its bills |
| Books between sale and close | Current | Late until the shift closes |
| Trace, return, registered buyer | Direct | Through the summary; registered buyers still need single documents |
| Failure | One bill fails alone | One bad bill holds the whole shift |
| Volume | Large journal count | Small journal count |
| Kernel fit | Fits as it stands | A posted bill would have no journal of its own, against the engine's [atomicity rule](/core/posting-engine/#properties-the-engine-guarantees) |

We post per bill and offer summaries in reports. If volume later demands a summary, it needs a change to the core lifecycle first. A business whose till sends summaries already has the [feed](/core/external-subledgers/#daily-sales-summary).

### Offline billing and synchronisation

Design decision: the source assumes a connection for checkout. We allow offline billing under these rules.

~~~mermaid
sequenceDiagram
  participant C as Cashier
  participant D as Billing device
  participant P as Platform
  C->>D: bill and tenders
  D->>D: compute tax with a cached rule pack, take next number of its series
  D-->>C: print bill
  D->>P: when connected, send bills in device order with keys
  P->>P: check key, number, tax, stock and locks
  P-->>D: posted, already posted, or exception
  D->>P: closing count and control totals
~~~

| Concern | Rule |
|---|---|
| Identity | Each bill gets an id on the device. The idempotency key is entity, device, bill id and version. A resend returns the first result; the same key with other content is refused |
| Number series | Each device has its own series, from a [block the document engine reserves for it](/core/documents/#numbering), unique within the registration and financial year, within the pack's length and character limits. The device allocates in order; the platform refuses a duplicate series and number. A cancelled offline bill is sent as cancelled so that no number is unexplained. Numbers never used when a device or year ends are reported as unused |
| Lost device | Numbers after the last one received are listed for a person to account for from printed copies; re-entry keeps the printed number |
| Tax | The device runs the same tax engine with a versioned copy of the pack. On sync the platform verifies under that version. The printed tax lines are stored; a mismatch or an outdated pack raises an exception, corrected by a note |
| Prices | The device holds a versioned price copy; each line records the version |
| Not allowed offline | Credit sales; redeeming points, vouchers or limited coupons; returns of bills the device does not hold; documents that must be registered with a tax portal before issue |
| Electronic tenders | Recorded as accepted with their reference; unconfirmed ones show in the clearing reconciliation |
| Stock | The goods have left, so a synced bill is not refused for stock. A counter allowed to bill offline must allow negative stock at its location; serial-tracked items cannot be sold offline. The engine adjusts cost later (C3) |
| Order | Bills post in device sequence, each on its own, so one failure does not block the rest; a return waits for its original |
| Locks | A period and a stock lock date cannot pass a shift that is not closed without approval. If a bill still arrives for a locked date, it is held as an exception; on approval it posts on the first open date and keeps its printed date |
| Limits | A device stops offline billing after a set time or value without synchronising |

### Loyalty points and gift vouchers

Both are liabilities until used or expired ([revenue timing](/workflows/sales-and-receivables/#revenue-timing)). Balances come from append-only ledgers. Redemption draws the earliest expiry first and is serialised per customer and programme, or per voucher (TRD-R-131). A return reverses the points its bill earned and restores what it redeemed. Cancelling a bill whose points have been spent is refused. The tax engine decides the effect of a redemption or a voucher sale on taxable value and time of supply.

### Proposed additions to the posting catalogue

Figures are synthetic. Each example balances.

| Addition | Example | Debit | Credit |
|---|---|---|---|
| Till float issued | Float of 2,000 | Till 2,000 | Main cash 2,000 |
| Bill with several tenders | Bill 1,180 inclusive; cash 600 less change 100, UPI 680 | Till 500, UPI clearing 680 | Revenue 1,000, output tax 180 |
| Cash short | Counted 50 less than expected | Cash short and over 50 | Till 50 |
| Cash over | Counted 30 more | Till 30 | Cash short and over 30 |
| Counter refund | Return of 590 inclusive | Sales returns 500, output tax 90 | Till 590 |
| Exchange: return leg | Return 590 | Sales returns 500, output tax 90 | Exchange clearing 590 |
| Exchange: new bill | Bill 944, balance by UPI | Exchange clearing 590, UPI clearing 354 | Revenue 800, output tax 144 |
| Points earned | 10 points worth 10 on a sale | Loyalty deferral (contra revenue) 10 | Loyalty liability 10 |
| Points redeemed | 10 points on a bill of 236 | Loyalty liability 10, till 226 | Revenue 200, output tax 36 |
| Points expired | 10 points lapse | Loyalty liability 10 | Breakage income 10 |
| Voucher as part payment | Bill 1,180; voucher 1,000, cash 180 | Voucher liability 1,000, till 180 | Revenue 1,000, output tax 180 |

The redemption example shows points treated as a means of payment. Where the tax engine treats them as a discount, the revenue and tax lines follow its result.

## Control accounts and reconciliation

| Control account role | Agrees with |
|---|---|
| Till (per counter or branch) | Float plus cash movements of shifts not yet emptied; the counted cash at each close |
| Settlement clearing per provider | Electronic tenders less payouts, fees and refunds matched |
| Voucher liability | Unredeemed, unexpired voucher balances |
| Loyalty liability | Value of unexpired points |

- The reconciliation report gives, per counter, provider and programme: sub-ledger total, ledger balance, difference, unsettled tenders by age, and bills waiting to synchronise.
- Manual journals to these accounts are refused.
- Close checklist task: every shift dated in the period is closed, every device is synchronised, no exception is open, each tie has no difference, and each clearing balance is explained by unsettled tenders.

## Adoption of the domain specification

The ranges below are rule ids of the sales invoice package, not requirement ids. "Read" means the package chapter and the rule statements that mention point of sale were read; "partly read" means only the chapter or a sample of the range.

| Capability group | Rule ids | Verdict | Depth |
|---|---|---|---|
| Settings and choice of checkout document | (E-ACC-SINV-001) to (E-ACC-SINV-009), (E-ACC-SINV-473) | Changed: one document, the sales invoice (C6) | Partly read |
| Counter profile and permissions | (E-ACC-SINV-010) to (E-ACC-SINV-022) | Adopted | Partly read |
| Shift opening and cancellation | (E-ACC-SINV-023) to (E-ACC-SINV-030) | Adopted with core states | Partly read |
| Shift closing and count | (E-ACC-SINV-031) to (E-ACC-SINV-052), (E-ACC-SINV-572) to (E-ACC-SINV-574) | Changed: shift id on bills; differences posted | Partly read |
| Consolidation of receipts and its reversal | (E-ACC-SINV-053) to (E-ACC-SINV-088), (E-ACC-SINV-908) to (E-ACC-SINV-910) | Not adopted (C2) | Partly read |
| Receipt document, its payments and status | (E-ACC-SINV-089) to (E-ACC-SINV-134) | Changed: rules on tenders and validation adopted on the sales invoice; later payments are core receipts (C2) | Partly read |
| Stock availability, catalogue and scanning | (E-ACC-SINV-135) to (E-ACC-SINV-170) | Adopted as entry behaviour; availability from the kernel | Partly read |
| Invoice posting, cancellation, change and write-off | (E-ACC-SINV-191) to (E-ACC-SINV-204), (E-ACC-SINV-298) to (E-ACC-SINV-302), (E-ACC-SINV-719), (E-ACC-SINV-720) | Changed: posting rules and reversals; no automatic write-off (C1, C2) | Partly read |
| Tender and change validation | (E-ACC-SINV-242) to (E-ACC-SINV-247), (E-ACC-SINV-310), (E-ACC-SINV-756) to (E-ACC-SINV-763) | Adopted on the server | Partly read |
| Loyalty | (E-ACC-SINV-268), (E-ACC-SINV-311) to (E-ACC-SINV-315), (E-ACC-SINV-665), (E-ACC-SINV-666) | Changed: append-only, liability at earning (C2) | Read |
| Coupons | (E-ACC-SINV-316), (E-ACC-SINV-748), (E-ACC-SINV-749) | Belongs to selling and buying | Partly read |
| Returns | (E-ACC-SINV-691) to (E-ACC-SINV-698) | Adopted | Partly read |
| Checkout screen | (E-ACC-SINV-614) to (E-ACC-SINV-662), (E-ACC-SINV-892) to (E-ACC-SINV-906) | Not adopted as requirements; screen design is free | Not reviewed |
| Record definitions and access lists | (E-ACC-SINV-366) to (E-ACC-SINV-567) | Not adopted; platform records and roles apply | Not reviewed |

## Where our invariants change the source behaviour

1. Design decision: no merge after sale. In its receipt mode the source posts no ledger entry for a receipt and later creates invoices from many receipts (E-ACC-SINV-058), (E-ACC-SINV-060), (E-ACC-SINV-093). That leaves a legal bill without its journal. The bill is the invoice and posts at once.
2. Design decision: closing is not undone by unwinding sales. Reversing a closing cancels merged invoices with checks switched off, re-attaches tracking and edits cancelled stock rows (E-ACC-SINV-075), (E-ACC-SINV-076), (E-ACC-SINV-909). This conflicts with C2. Options are unwinding or correction. A wrong count is corrected by reversing the short or over journal and counting again; bills are untouched.
3. Design decision: collections are documents. The source appends payment rows to a submitted receipt and rewrites its balances (E-ACC-SINV-132), (E-ACC-SINV-133), (E-ACC-SINV-134). A later collection is a core receipt against the open item.
4. Design decision: points are never deleted. The source deletes earning rows on cancellation or return and rebuilds them (E-ACC-SINV-203), (E-ACC-SINV-313). We add reversing entries.
5. Design decision: points are a liability from sale. The source books the expense when points are redeemed (E-ACC-SINV-298). The core keeps them a liability from earning (`GD-B-008`). An entity may choose expense at redemption only as a documented policy.
6. Design decision: links are not written onto posted sales. The source writes the closing and merged-invoice names into submitted documents and clears them on cancel (E-ACC-SINV-039), (E-ACC-SINV-074). The shift id is set when the bill is created.
7. Design decision: the shift is locked while closing. The source selects bills by owner and time, and a sale can arrive during closing (E-ACC-SINV-038), (E-ACC-SINV-046). A shift in closing state takes no new bill from a connected device, and control totals catch offline ones.
8. Design decision: what was printed is what posts. The source applies the counter profile again at validation and can replace values chosen by hand (E-ACC-SINV-907). A synced bill is stored as issued; a disagreement raises an exception.
9. Design decision: cash differences reach the books. The source records the variance on the closing (E-ACC-SINV-574); no rule read for this page posts it to the ledger. We post it.

## Settings and rule-pack parameters

| Setting | Level | Default |
|---|---|---|
| Price list, stock location, tenders, default walk-in customer | Counter | None |
| Cashier may change rate or discount; maximum discount | Counter, role | Off |
| Partial payment and credit sale at counter | Counter | Off |
| Blind count at close | Entity | On |
| Short or over approval threshold | Entity, counter | 0 |
| Offline billing; maximum hours and value unsynchronised | Counter | Off; set on enabling |
| Refund without original bill | Entity | Voucher only, approval |
| Voucher validity; loyalty collection and conversion factors, expiry, policy (liability or expense) | Entity, programme | Liability |
| Print on completion | Counter | On |

| Rule-pack parameter | Used for |
|---|---|
| Fields and limits of a consumer bill, when buyer details are needed, dynamic payment code duty | Bill checks and print |
| Invoice number length, characters and series rules | Device series |
| Price bands that change the tax rate | Tax on the bill |
| Electronic invoice applicability | Bills to registered buyers |
| Limit on cash accepted per person, day or transaction | Tender checks |
| Time of supply and value for vouchers and point redemption | Voucher and loyalty events |

## Operations for API and MCP

| Operation | Kind | What it does |
|---|---|---|
| `pos.shift.status`, `pos.shift.expected` | query | Open shifts and expected tender totals |
| `pos.bill.search`, `pos.returnable` | query | Find a bill and what can still be returned |
| `pos.sync.status` | query | Devices, unsynced ranges and exceptions |
| `loyalty.balance`, `voucher.balance` | query | Balance and expiry |
| `pos.reconcile` | query | Till, clearing and liability ties |
| `pos.shift.open.preview`, `.commit` | preview, commit | Open with float |
| `pos.bill.preview`, `.commit` | preview, commit | Price, tax, tenders, stock and journal of a bill |
| `pos.bill.cancel.preview`, `.commit` | preview, commit | Cancel within the open shift |
| `pos.return.preview`, `.commit` | preview, commit | Return or exchange |
| `pos.till_movement.preview`, `.commit` | preview, commit | Paid in, paid out, cash drop |
| `pos.shift.close.preview`, `.commit` | preview, commit | Count, difference and close |
| `pos.sync.preview`, `.commit` | preview, commit | Submit offline bills; preview lists what would fail |
| `voucher.issue.preview`, `.commit` | preview, commit | Issue a voucher |
| `loyalty.expire.preview`, `.commit` | preview, commit | Expiry run |

## Working beside an external feed

The stream here is counter sales. For each entity and period its source is either this module or the [daily sales summary](/core/external-subledgers/#daily-sales-summary), never both (C8). In the first release this is not split by branch.

| Situation | Behaviour |
|---|---|
| Outside till | The module stays off. The feed posts one journal per summary to clearing accounts, lists documents to registered buyers, and reports cash over or short |
| Module on | The inbox refuses a sales summary for that entity from the start date |
| Outside till, inventory on | The till sends item quantities as stock issue requests; its sales feed carries no stock value |
| Moving from feed to module | At a period boundary: reconcile tender clearing and voucher and loyalty liabilities to the outside system, bring voucher and point balances as opening ledger entries, start new number series |
| Moving from module to feed | Close and synchronise every shift, hand over liability balances, then accept the feed |

## Requirements

| Id | Requirement | Basis |
|---|---|---|
| MOD-POS-R-001 | A counter bill is a sales invoice posted through the engine, with one journal and its stock entries in one commit | C1, C6 |
| MOD-POS-R-002 | Each bill, return and till movement belongs to one shift of one counter and cashier | C4, E-ACC-SINV-027 |
| MOD-POS-R-003 | A shift closes only when its sequence range, count and tender totals match what was received | C4, E-ACC-SINV-038 |
| MOD-POS-R-004 | A cash difference at close posts to cash short and over | C4, Design decision: the till must tie |
| MOD-POS-R-005 | A posted bill is changed only by cancellation or return | C2 |
| MOD-POS-R-006 | Price-inclusive tax is computed by the tax engine and stored on the bill | C7 |
| MOD-POS-R-007 | A bill with several tenders records revenue and tax once | C1, `J004` |
| MOD-POS-R-008 | Refunds are limited to the returnable quantity and the amount paid and not yet refunded | TRD-R-095, [returns](/workflows/sales-and-receivables/#refunds) |
| MOD-POS-R-009 | A retried or resent bill posts once | C1 |
| MOD-POS-R-010 | Each device has its own number series; duplicates are refused and unused numbers reported | C6, [numbering](/core/documents/#numbering), Design decision: offline allocation |
| MOD-POS-R-011 | Offline tax is computed by the tax engine under a recorded pack version and verified on sync | C7, C10 |
| MOD-POS-R-012 | A sync failure is held as an exception with the printed document; nothing is dropped | C1, Design decision: the sale has happened |
| MOD-POS-R-013 | Period and stock lock dates cannot pass an unclosed shift without approval | C3, K5 |
| MOD-POS-R-014 | Points and voucher balances come from append-only ledgers and cannot be overspent | C2, TRD-R-131 |
| MOD-POS-R-015 | Loyalty and voucher liabilities tie to control accounts | C4 |
| MOD-POS-R-016 | Counter fields extend core masters by the same identifier | C5 |
| MOD-POS-R-017 | Statutory limits and bill requirements come from the rule pack | C10 |
| MOD-POS-R-018 | The module and the daily sales feed cannot both post for one entity and period | C8 |
| MOD-POS-R-019 | Every action is a registered operation with preview and structured errors | C9 |

## Open decisions for the product owner

| Number | Question | Recommendation |
|---|---|---|
| 1 | Post per bill, or also offer a per-shift summary | Per bill only in the first release |
| 2 | Is offline billing in the first release | Yes, with the restrictions above |
| 3 | May offline billing require negative stock to be allowed at the counter's location | Yes; the alternative holds stock entries apart from the bill and breaks single commit |
| 4 | A synced bill whose tax differs from the platform's check: accept as printed, or hold | Accept as printed and raise an exception |
| 5 | A late bill for a locked period: post on the first open date, or reopen | First open date with approval; the tax return period is decided by the pack |
| 6 | Cash refund without the original bill | Not by default |
| 7 | Do loyalty points apply to core invoices outside the counter | Yes if point of sale is enabled; otherwise the core rules need an owner |
| 8 | Cancel a bill within an open shift, or returns only | Allow cancel with reason and approval |
