---
title: "Point-of-sale module"
description: "Counter shifts, bills, tenders, returns, offline billing, loyalty points and gift vouchers on top of the core sales invoice."
sidebar:
  order: 7
---

[module: point of sale] Operational records and actions under the [module contract](/modules/module-contract/). [core] Shared documents, tax, ledger entries and dated statutory parameters.

This page says how point of sale attaches to our kernel. There is no separate domain specification. The source behaviour is in the knowledge base rule records of the sales invoice package, cited here as ids beginning E-ACC-SINV. A counter bill is the core sales invoice, so [sales and receivables](/workflows/sales-and-receivables/) applies to it. [Selling and buying](/modules/trade/) applies where it is on. [decision MC-5] The [module contract](/modules/module-contract/) is binding.

## Purpose and boundary

The module lets a cashier bill, collect and hand over goods quickly, account for the till, and keep billing when the network is down.

| Inside the module | Left elsewhere |
|---|---|
| Counter profile, cashier assignment, billing device | Invoices, credit notes, later collections, open items: core |
| Shift: opening float, till movements, tender-wise closing, cash short and over | Price lists: [core]. Orders, price rules, schemes and coupons: [selling and buying](/modules/trade/), when it is on [decision MC-5] |
| Counter bill, counter return and exchange | Tax, including price-inclusive back-calculation: [tax engine](/core/tax-engine/) |
| Offline billing and synchronisation | Stock, batches and serials: [inventory](/modules/inventory/) and the kernel |
| Loyalty points at the counter, and gift vouchers | Payment gateway settlement and bank matching: core |
| | Loyalty rules: [core](/workflows/sales-and-receivables/#loyalty-points), with or without the counter [decision POS-7] |
| [Station tickets](#station-tickets) and service splits | Specialist table and hotel operations stay external. [pack] Ticket and folio maps ([restaurants](/sectors/restaurants-and-food-service/), [hotels](/sectors/hotels-and-lodging/)) |

## Dependencies

~~~mermaid
flowchart LR
  CORE["Core documents, posting and tax engines, bank and cash masters"] --> POS["Point of sale"]
  TRD["Selling and buying"] -.->|"orders, price rules and schemes"| POS
  INV["Inventory"] -.->|"stocked goods"| POS
  POS --> SEC["Retail, restaurant and pharmacy sector packs"]
~~~

| Rule | Detail |
|---|---|
| Requires | The core only. A counter bill is the core sales invoice [decision MC-5] |
| Uses | Selling and buying, for orders, price rules and schemes; inventory, for stocked goods [decision MC-5] |
| Required by | No module |
| Enable | On any date; a date other than a period start is a check at level ask for a reason. Needs a till account per counter or branch, a clearing account per electronic tender provider, a cash short and over account, voucher and loyalty liability accounts where used, device number series, counter profiles and cashier roles; an unmet need is a check at the same level [decision SWEEP-R1-6]. From that date the source of counter sales for any branch that uses the module is the module, not a feed [decision MC-4] |
| Disable | On any date. A date other than a period boundary, a shift not closed, a device not synchronised, or a till, clearing or voucher balance neither settled nor handed over with a matching opening balance is a check at level ask for a reason. Open documents stay readable and are finished or cancelled in the core. Balances move by the cut-over entry on that date [decision SWEEP-R1-6]. Loyalty balances may stay, because the loyalty rules are in the core [decision POS-7] |

## Records

| Record owned by the module | Source behaviour |
|---|---|
| Counter profile (location, price list, tenders, permissions) and cashier assignment | (E-ACC-SINV-010), (E-ACC-SINV-025) |
| Billing device (desktop, tablet or phone) and its number series [decision OPUS-4] | New |
| Station ticket and its line actions, for counters that prepare goods (MOD-POS-R-021) [decision OPUS-4] | New |
| Shift with opening float and closing count | (E-ACC-SINV-023), (E-ACC-SINV-574) |
| Till movement (paid in, paid out, cash drop) | New |
| Synchronisation batch and exception | New |
| Loyalty programme and points ledger (core records, used at the counter [decision POS-7]) | (E-ACC-SINV-311), (E-ACC-SINV-315); [trade cycles part 2](/domain-specs/trade-cycles-2/) TRD-R-128 to TRD-R-131 |
| Gift voucher and its ledger | [Sales and receivables](/workflows/sales-and-receivables/#coupons); `J167` |

| Shared master extended | What the module adds | Defined in |
|---|---|---|
| Party | Default walk-in customer per counter (new). Loyalty enrolment belongs to the core loyalty rules [decision POS-7] | (E-ACC-SINV-923) for enrolment |
| Item | Which item groups a counter sells; search fields | (E-ACC-SINV-020), (E-ACC-SINV-162) |
| Location | Counter and its stock location | (E-ACC-SINV-010) |
| Bank and cash, payment methods | Tenders allowed at a counter, which may be refunded, till and clearing accounts | (E-ACC-SINV-147); [master data](/core/master-data/#banks-cash-and-payment-instruments) |

## Documents

All documents follow the [core lifecycle](/core/documents/#lifecycle). A counter bill is created and posted in one step when no approval applies. With the per-shift summary option, its journal is raised at shift close instead [decision POS-1].

| Document | Sub-states | Stock ledger | General ledger | Source rule ids |
|---|---|---|---|---|
| Shift | open, closing, closed, exception | None | Float, and cash short or over at close | (E-ACC-SINV-023), (E-ACC-SINV-030), (E-ACC-SINV-038) |
| Counter bill (a sales invoice) | paid, partly paid, credit; waiting to sync | Outward | Tenders, revenue, output tax; cost of goods sold | (E-ACC-SINV-191), (E-ACC-SINV-299) |
| Counter return (a credit note) | refunded, store credit | Inward | Returns and reversed tax against the refund | (E-ACC-SINV-692), (E-ACC-SINV-697) |
| Till movement | none | None | Between till and another cash or expense account | None |
| Gift voucher issue | none | None | Tender against voucher liability | `J167` |

### Counter and shift

1. A cashier opens a shift on a counter by counting the opening float per cash tender. One open shift per counter and per cashier is the default (E-ACC-SINV-026), (E-ACC-SINV-027). Opening a second is a check at level warn; each shift records only the float it adds, so no cash is counted twice. [decision SWEEP-SEC4-27] Use a cached authorised assignment and device shift id offline, warning on stale data. Count carried float once and post only new cash transferred. [review S2-23]
2. Every bill, return and till movement carries the shift id. The shift's content is not worked out later from owner and time (E-ACC-SINV-046).
3. At close the cashier counts each tender. Expected per tender is the float plus receipts and paid-ins, less change, refunds, paid-outs and drops. Change comes from cash (E-ACC-SINV-048).
4. Closing checks that every bill of the shift has reached the platform, matched by device sequence range, count and tender totals (E-ACC-SINV-038). A gap is a check at level warn: the shift can close, and the override is recorded (who, when, what the check said, any reason) and shown on the exception list. A late bill enters a supplement under K5 on its intended date when authorised, otherwise on the first open date linked to the bill date. [decision SWEEP-R1-9]
5. A cash difference posts as short or over. A difference on card or UPI is not posted: it stays in clearing and is investigated against the settlement.
6. A cash short or over above a set amount is a check at level warn by default, because it protects only the business itself. The close goes on, the difference posts, and it appears on the [owner's daily exception list](/workflows/reporting/#daily-and-month-end-views) with who, when, what the check said and any reason typed. The entity may raise the level to ask for a reason or ask for approval by a person other than the cashier. [decision OPUS-12] From 28 December 2026 this replaces the default level ask for a reason set by [decision SWEEP-R1-12]; the approval option it gave stays.

[review S2-23] Pin blind counts and custody handoffs to a drawer cutoff, including device ranges, void numbers and confirmed bags. Restrict expected figures and variance previews to authorised reviewers until count submission, including MCP. Reconcile late pre-count transactions against that count. Post only the change in cumulative short or over. If a missing 100 sale first created an overage of 100, post the sale and debit overage 100, credit till 100. Cash after cutoff belongs to the next custody interval.

[review S2-23] (MOD-POS-R-024) Show the owner a daily mobile list by cashier and device of missing sequences, discounts, voids, cancellations after payment, reprints, no-bill returns, drawer differences and unbanked drops with original amount, actor, time, reason and evidence. Match independent appointments, occupancy, orders or meter readings where supplied. Show coverage gaps where unavailable.

### The counter bill

- Prices may include tax. The tax engine back-calculates the net value and posts any residue as a rounding line ([tax-inclusive back-calculation](/core/tax-engine/#tax-inclusive-back-calculation)). Stored tax lines are what is printed and reported (C7).
- Several tenders pay one bill. Their sum less change equals the amount collected. Any unpaid part needs the right to sell on credit, which stays a permission, and passes the credit check (E-ACC-SINV-245). Where the bill names no customer, the unpaid part posts to the entity's walk-in customer account and an exception asks for the customer. [decision SWEEP-R1-14]
- A posted bill is not edited. While its shift is open and its [freeze level](/core/documents/#freeze-levels) allows, it may be cancelled, which reverses its entries. Cancellation, including after payment, is a check at level warn: the user may type a reason, goes on, and the cancellation appears on the owner's daily exception list with who, when and what the check said. The entity may raise the level. [decision OPUS-12] From 28 December 2026 this replaces the default level ask for a reason set by [decision POS-8]. As before, no approval is needed unless the entity asks for it [decision POS-8]. A bill whose loyalty points have already been spent may also be cancelled in this way. The customer's points balance may then go negative, and a negative balance shows on the exception list [decision POS-8]. After that window it is corrected by a return.

### Returns and exchanges

- A return against an original bill names it [decision POS-6] and passes the [core return tests](/core/documents/#returns-credit-and-debit-notes). Propose the remaining quantity (TRD-R-095). Warn on extra units and handle distinct extras as unlinked returns with a reason. Claim quantities and refunds under a bill version check. [review S2-24]
- Against an original bill, price, discount and tax come from the original line [decision POS-6]. Pricing rules are not applied again.
- The refund is proposed in the original tenders, net of change already given, cash first (E-ACC-SINV-697). Against an original bill, a refund above what was paid and not yet refunded is a check at level ask for a reason. The excess is posted as a sales allowance (a price reduction given to the customer). The override is recorded (who, when, what the check said, the reason) and shown on the exception list. [decision SWEEP-R1-13]
- A return without the original bill is allowed with a reason, and may be refunded in cash. This is a check at level ask for a reason. An entity may limit such a refund to a voucher, or raise the level to ask for approval. The override is recorded (who, when, what the check said, the reason) and shown on the exception list [decision POS-6].
- At an offline counter, a return of a bill the device does not hold is handled as a refund without the original bill. [decision SWEEP-R1-10]
- For such a return the price defaults to the current price-list price and may be changed with a reason. The returned stock is valued at the item's current value at that location. [decision POS-6]
- An exchange is a return and a new bill committed together. The return value pays part of the new bill through an exchange clearing account that ends at zero. Where the new bill is smaller than the return, the remainder is refunded by default. It may be kept as customer credit when the bill names a customer. Where none is named, offer a refund or a voucher, which holds the value as voucher liability against the voucher's own reference [review S2-24] ([exchange remainder](/core/posting-rule-catalogue/#exchange-remainder)). [decision POS-6]

## Events sent to the posting engine

Every event carries entity, branch, counter, device, shift, business date and time, source document and line, tenders, tax lines, and the idempotency key.

The inventory account postings below apply under perpetual accounting. Under periodic accounting a sale or a return writes its stock entry and no journal to an inventory account, and the period-end stock entry is [`J227`](/core/posting-rule-catalogue/#periodic-stock-accounting). [decision INV-7]

| Event | Raised when | Extra facts | Posting by account role (debit / credit) | Reversal |
|---|---|---|---|---|
| Till float issued [decision CAT] | A shift opens with a float, or cash is paid in | Source cash account | Till / main cash | Cancel the opening |
| Cash sale (`J003`) | A bill is paid in cash | Lines, tax | Till / revenue and output tax | Cancel or return |
| Electronic tender (`J004`) | Card or UPI accepted | Provider, reference | Settlement clearing / sales and output tax, or receivable if already billed | Cancel or return |
| Bill with several tenders (form of `J003` and `J004`) [decision CAT] | One bill, several tenders | Tender lines | A debit per tender / revenue and output tax once | Cancel or return |
| Credit part (`J001`) | A bill leaves a balance | Customer; the entity's walk-in customer account where none is named, with an exception [decision SWEEP-R1-14] | Debit receivable for the unpaid share alongside tenders. Credit revenue and output tax once for the whole bill [review S2-24] | Core rules |
| Rounding (`J060`, `J061`) | Total rounded | Difference | As in the catalogue | With the bill |
| Stock sold (`J150`) | A bill moves stock | Item, batch, serial | Cost of goods sold / inventory | With the bill |
| Payout and fees (`J005`) | Settlement matched | Bank line | As in the catalogue | Core |
| Cash drop and bank deposit (`J065`, `J066`) | Cash leaves the till and reaches the bank | Bag reference | As in the catalogue | Reverse |
| Till expense (`J068`) | A paid-out is approved | Receipt | Expense and input tax / till | Reverse |
| Cash short or over [decision CAT] | A shift closes with a difference | Counted, expected | Cash short and over / till, or the reverse | Correction of the count |
| Counter refund (J199 combines `J009` and the refund in one journal) [decision CAT] | A return is refunded at the counter | Original bill, or the reason where there is none [decision POS-6] | Sales returns and output tax / till or clearing or voucher liability. Any refund above what was paid and not yet refunded is debited as a sales allowance [decision SWEEP-R1-13] | Cancel the return |
| Customer stock return (`J010`) | A return is accepted | Original issue line; with no original bill, the item's current value at that location [decision POS-6] | Inventory / cost of goods sold | With the return |
| Gift voucher issued, redeemed, expired (`J167`) | Voucher lifecycle | Voucher | As in the catalogue, with the till or clearing account where the catalogue says bank | Cancel the document |
| Points earned, redeemed, expired [decision CAT] | A counter bill or core invoice, a redemption or an expiry run [decision POS-7] | Programme, points, value | See the additions to the posting catalogue [decision CAT] | Reversing ledger entry |

[review S2-24] Apply a return first to outstanding credit on the returned share. Refund the settled remainder and post only additional compensation to J228. For a 100 full return with 40 unpaid and 65 refunded, debit returns 100 and allowance 5, credit receivable 40 and cash 65 (no tax in this test). Use tax reversals only as calculated by the engine. A commercial allowance alone moves no stock. A cancellation of a settled electronic sale credits refund payable until a real provider refund clears it.

With per bill posting, the default, one bill raises one journal that carries all its legs, so the bill, its tenders, stock and tax commit together (C1) [decision POS-1].

### Per bill or per shift summary

Design decision: how many small bills reach the ledger. The source can post each checkout at once, or hold receipts and merge them into invoices per customer at shift close (E-ACC-SINV-039), (E-ACC-SINV-058), (E-ACC-SINV-093), (E-ACC-SINV-473).

| | Per bill (default) | Per shift summary (option) [decision POS-1] |
|---|---|---|
| Ledger | One journal per bill | One logical summary listing bills and posting batches [review S2-22] |
| Books between sale and close | Current | Late until the shift closes |
| Trace, return, registered buyer | Direct | Through the summary; registered buyers still need single documents |
| Failure | One bill fails alone | Show a failed preview per bill and offer a separate pending group [review S2-22] |
| Volume | Large journal count | Small journal count |
| Kernel fit | Fits as it stands | Each sealed batch is a shift summary posting document with its bills as lines [review S2-63] ([lifecycle](/core/documents/#lifecycle), [engine guarantees](/core/posting-engine/#properties-the-engine-guarantees)) [decision POS-1] |

Both are offered. Per bill is the default, and an entity may choose a per-shift summary. Keep each bill and link it to its batch journal at shift close. [review S2-63] Summaries are also available in reports [decision POS-1]. A business whose till sends summaries already has the [feed](/core/external-subledgers/#daily-sales-summary).

[review S2-22] In summary mode issue individual immutable bills and record tenders, pending stock commitments, redemption holds and outstanding credit immediately. Mark them awaiting posting. Show live availability, exposure, tax and till projections with pending amounts separated from posted books. Never write stock value ahead of its journal. Replacing pending effects with posted effects is atomic.

[review S2-22] Seal membership by shift version under the same guard as checkout. Partition a logical summary by entity, branch, registration, book, posting date and currency. [review S2-63] Default to one journal for a homogeneous shift. Split large sets at bill boundaries into bounded balanced batches. Atomically claim each bill once, post all its legs and release its holds with the batch. Keep document-level links for returns, tax reporting and revaluation. Resume by batch key. Omit separately posted floats, drops and variance entries. A late bill forms a linked supplement. Cancellation before posting nets linked facts in the batch, after posting it reverses only the bill's contributions.

### Offline billing and synchronisation

Design decision: the source assumes a connection for checkout. We allow offline billing under these rules. It is in the product from the first release [decision POS-2].

~~~mermaid
sequenceDiagram
  participant C as Cashier
  participant D as Billing device
  participant P as Platform
  C->>D: bill and tenders
  D->>D: compute tax with a cached rule pack, take next number of its series
  D-->>C: print bill
  D->>P: when connected, send bills in device order with keys
  P->>P: check key, number, tax, stock, locks, balances and credit
  P-->>D: posted, already posted, or exception
  D->>P: closing count and control totals
~~~

| Concern | Rule |
|---|---|
| Identity | Each bill gets an id on the device. The idempotency key is entity, device, bill id and version. An authorised exact replay returns the saved result. Changed content on the same key returns a conflict. Correct an issued sale by a linked note. A fresh number alone cannot post the same sale again. [review S2-64] [decision SWEEP-R1-11] |
| Number series | Each device has its own series, from a [block the document engine reserves for it](/core/documents/#numbering), unique within the registration and financial year, within the pack's length and character limits. The device allocates in order; the platform refuses a duplicate series and number. On collision retain both source records, return a conflict and offer a distinct number for a genuinely separate bill. Preserve any printed reference. [review S2-64] [decision SWEEP-R1-11]. A cancelled offline bill is sent as cancelled so that no number is unexplained. Numbers never used when a device or year ends are reported as unused |
| Lost device | Numbers after the last one received are listed for a person to account for from printed copies; re-entry keeps the printed number |
| Tax | The device runs the same tax engine with a versioned copy of the pack. On sync the platform verifies under that version. The printed tax lines are stored. A synced bill whose tax differs from the platform's check is accepted as printed and raises an exception [decision POS-4]. An outdated pack also raises an exception. Either is corrected by a note |
| Prices | The device holds a versioned price copy; each line records the version |
| Offline sales on credit and redemptions | An entity setting, allowed with a warning by default: credit sales; redeeming points, vouchers or limited coupons. They are accepted offline and checked at sync. A shortfall (points, voucher value or credit limit) shows as an exception. The override is recorded and shown on the exception list [decision SWEEP-R1-10] |
| Offline returns of bills the device does not hold | An entity setting, allowed with a warning by default. The return is handled as a refund without the original bill and is checked at sync [decision SWEEP-R1-10] |
| Portal registration pending [review S2-25] | Warn of validity and reporting consequences, preserve the sale and print an explicit pending status. Queue authorised submission. Show an IRN or signed code only on actual receipt. Retain rejection and correction history |
| Electronic tenders | Track initiated, unknown, confirmed, failed, refunded and settled separately. Unknown receipts use pending tender clearing with a warning. Match provider, merchant, amount and transaction reference once. On failure restore the outstanding balance. A screenshot is evidence only [review S2-25] |
| Stock | The goods have left, so a synced bill is not refused for stock. A counter needs no special negative stock setting to bill offline. With negative stock at warn, an offline bill syncs in one commit, posting per bill or reserving its effects for summary posting [review S2-63], and any shortfall shows as an exception [decision POS-3]. If an entity raises negative stock to stop, that applies to entry made online; an offline bill still follows the selected posting mode and raises an exception [review S2-63] [decision INV-1]. Serial-tracked items can be sold offline and follow the same rule; a serial not on hand is marked "not yet received" [decision INV-1]. A serial that the records show as already sold and not returned is not "not yet received". The same unit is never counted as sold twice: the bill still goes through with the serial left to be confirmed, and an exception asks someone to correct it. [decision SWEEP-SEC4-7]. The engine adjusts cost later (C3) |
| Order | Sync bills individually in device sequence. Record gaps and continue after failures. [review S2-63] Link an out-of-order return provisionally by original reference and reconcile on arrival without another refund [review S2-25] |
| Locks | Locking a period, or moving a stock lock date, past a shift that is not closed is a check at level ask for a reason. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. An entity may ask for approval instead [decision SWEEP-R1-12]. If a bill still arrives for a locked date, it posts on the first open date, linked to the bill date, with a note. It keeps its printed date. No approval is needed by default. Those allowed may reopen the period instead. The tax return period follows the pack [decision POS-5]. From 28 December 2026, under [K5](/core/ledger-kernel/#period-locks-k5), an actor with the right to post in the locked period may also post it on the bill date; an ordinary sync has no such right [decision OPUS-5] |
| Limits | After a set time or value without synchronising, the device warns and billing goes on. This is a check at level warn by default; an entity may raise it up to stop. An override is recorded (who, when, what the check said, any reason) and shown on the exception list [decision F2] |

[review S2-25] Check offline grants scoped to device, role, actions and expiry. Without a valid grant capture a draft for authorised completion. Recheck access at sync. Keep the local bill, number, tender attempts and sequence durably in one commit before printing. Reprint the same identity after a crash. Record voids and gaps. With an exhausted block issue a labelled provisional reference and warn. A conflicting printed number stays evidence linked to a corrected identity. Never silently renumber an issued document. Recover lost-device entries by original identity before accepting later sync.

### Loyalty points and gift vouchers

Loyalty rules belong to the core and work with or without the counter, so points also apply to core invoices raised outside it [decision POS-7]. Points and vouchers are both liabilities until used or expired ([revenue timing](/workflows/sales-and-receivables/#revenue-timing)). Balances come from append-only ledgers. Redemption draws the earliest expiry first and is serialised per customer and programme, or per voucher (TRD-R-131). An offline redemption is checked at sync, and a shortfall shows as an exception. [decision SWEEP-R1-10] A return reverses the points its bill earned and restores what it redeemed. A bill whose points have been spent may still be cancelled, at level warn [decision OPUS-12]. The customer's points balance may go negative, and a negative balance shows on the exception list [decision POS-8]. The tax engine decides the effect of a redemption or a voucher sale on taxable value and time of supply.

### Additions to the posting catalogue

These rules are accepted into the [posting-rule catalogue](/core/posting-rule-catalogue/). [decision CAT] Figures are synthetic. Each example balances.

| Addition | Example | Debit | Credit |
|---|---|---|---|
| Till float issued | Float of 2,000 | Till 2,000 | Main cash 2,000 |
| Bill with several tenders | Bill 1,180 inclusive; cash 600 less change 100, UPI 680 | Till 500, UPI clearing 680 | Revenue 1,000, output tax 180 |
| Cash short | Counted 50 less than expected | Cash short and over 50 | Till 50 |
| Cash over | Counted 30 more | Till 30 | Cash short and over 30 |
| Counter refund | Return of 590 inclusive | Sales returns 500, output tax 90 | Till 590 |
| Exchange: return leg | Return 590 | Sales returns 500, output tax 90 | Exchange clearing 590 |
| Exchange: new bill | Bill 944, balance by UPI | Exchange clearing 590, UPI clearing 354 | Revenue 800, output tax 144 |
| Points earned | 10 points worth 10 on a sale | Loyalty deferral (contra revenue by default, or an expense account) 10 [decision CORE-12] | Loyalty liability 10 |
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
- A manual journal to these accounts is allowed, with a warning, at level ask for a reason by default. The override is recorded (who, when, what the check said, the reason) and shown on the exception list. Its amount is shown as an unallocated item (one not yet tied to a shift, tender, voucher or points record) on that account's reconciliation until someone assigns it. [decision CORE-10]
- Close checklist task: every shift dated in the period is closed, every device is synchronised, no exception is open, each tie has no difference, and each clearing balance is explained by unsettled tenders or by unallocated manual journal items [decision CORE-10].

## Adoption of the domain specification

The ranges below are rule ids of the sales invoice package, not requirement ids. "Read" means the package chapter and the rule statements that mention point of sale were read; "partly read" means only the chapter or a sample of the range.

| Capability group | Rule ids | Verdict | Depth |
|---|---|---|---|
| Settings and choice of checkout document | (E-ACC-SINV-001) to (E-ACC-SINV-009), (E-ACC-SINV-473) | Changed: one document, the sales invoice (C6) | Partly read |
| Counter profile and permissions | (E-ACC-SINV-010) to (E-ACC-SINV-022) | Adopted | Partly read |
| Shift opening and cancellation | (E-ACC-SINV-023) to (E-ACC-SINV-030) | Adopted with core states | Partly read |
| Shift closing and count | (E-ACC-SINV-031) to (E-ACC-SINV-052), (E-ACC-SINV-572) to (E-ACC-SINV-574) | Changed: shift id on bills; differences posted | Partly read |
| Consolidation of receipts and its reversal | (E-ACC-SINV-053) to (E-ACC-SINV-088), (E-ACC-SINV-908) to (E-ACC-SINV-910) | Not adopted (C2): receipts are not merged into new invoices. The per-shift summary option keeps each bill in one logical shift summary [review S2-22] [decision POS-1] | Partly read |
| Receipt document, its payments and status | (E-ACC-SINV-089) to (E-ACC-SINV-134) | Changed: rules on tenders and validation adopted on the sales invoice; later payments are core receipts (C2) | Partly read |
| Stock availability, catalogue and scanning | (E-ACC-SINV-135) to (E-ACC-SINV-170) | Adopted as entry behaviour; availability from the kernel | Partly read |
| Invoice posting, cancellation, change and write-off | (E-ACC-SINV-191) to (E-ACC-SINV-204), (E-ACC-SINV-298) to (E-ACC-SINV-302), (E-ACC-SINV-719), (E-ACC-SINV-720) | Changed: posting rules and reversals; no automatic write-off (C1, C2) | Partly read |
| Tender and change validation | (E-ACC-SINV-242) to (E-ACC-SINV-247), (E-ACC-SINV-310), (E-ACC-SINV-756) to (E-ACC-SINV-763) | Adopted on the server | Partly read |
| Loyalty | (E-ACC-SINV-268), (E-ACC-SINV-311) to (E-ACC-SINV-315), (E-ACC-SINV-665), (E-ACC-SINV-666) | Changed: append-only, liability at earning (C2). The rules are core rules and work with or without the counter [decision POS-7] | Read |
| Coupons | (E-ACC-SINV-316), (E-ACC-SINV-748), (E-ACC-SINV-749) | Belongs to selling and buying | Partly read |
| Returns | (E-ACC-SINV-691) to (E-ACC-SINV-698) | Adopted | Partly read |
| Checkout screen | (E-ACC-SINV-614) to (E-ACC-SINV-662), (E-ACC-SINV-892) to (E-ACC-SINV-906) | Not adopted as requirements; screen design is free | Not reviewed |
| Record definitions and access lists | (E-ACC-SINV-366) to (E-ACC-SINV-567) | Not adopted; platform records and roles apply | Not reviewed |

## Where our invariants change the source behaviour

1. Design decision: no merge after sale. In its receipt mode the source posts no ledger entry for a receipt and later creates invoices from many receipts (E-ACC-SINV-058), (E-ACC-SINV-060), (E-ACC-SINV-093). That leaves a legal bill without its journal. The bill is the invoice. By default it posts at once. With the per-shift summary option, one logical summary lists its bills and journals [review S2-22], and no new invoice is made from them [decision POS-1].
2. Design decision: closing is not undone by unwinding sales. Reversing a closing cancels merged invoices with checks switched off, re-attaches tracking and edits cancelled stock rows (E-ACC-SINV-075), (E-ACC-SINV-076), (E-ACC-SINV-909). This conflicts with C2. Options are unwinding or correction. A wrong count is corrected by reversing the short or over journal and counting again; bills are untouched.
3. Design decision: collections are documents. The source appends payment rows to a submitted receipt and rewrites its balances (E-ACC-SINV-132), (E-ACC-SINV-133), (E-ACC-SINV-134). A later collection is a core receipt against the open item.
4. Design decision: points are never deleted. The source deletes earning rows on cancellation or return and rebuilds them (E-ACC-SINV-203), (E-ACC-SINV-313). We add reversing entries.
5. Design decision: points are a liability from sale. The source books the expense when points are redeemed (E-ACC-SINV-298). The core keeps them a liability from earning (`GD-B-008`). A liability is posted at each sale at the entity's stated value per point: debit the loyalty deferral role, credit loyalty liability. The entity maps the deferral role to a contra-revenue account (default) or to an expense account [decision CORE-12].
6. Design decision: links are not written onto posted sales. The source writes the closing and merged-invoice names into submitted documents and clears them on cancel (E-ACC-SINV-039), (E-ACC-SINV-074). The shift id is set when the bill is created.
7. Design decision: the shift is locked while closing. The source selects bills by owner and time, and a sale can arrive during closing (E-ACC-SINV-038), (E-ACC-SINV-046). Serialize close and checkout at the cutoff. Offer the next shift or a linked late entry with a warning. [review S2-23]
8. Design decision: what was printed is what posts. The source applies the counter profile again at validation and can replace values chosen by hand (E-ACC-SINV-907). A synced bill is stored as issued; a disagreement raises an exception. A tax difference is accepted as printed [decision POS-4].
9. Design decision: cash differences reach the books. The source records the variance on the closing (E-ACC-SINV-574); no rule read for this page posts it to the ledger. We post it.

## Settings and rule-pack parameters

| Setting | Level | Default |
|---|---|---|
| Price list, stock location, tenders, default walk-in customer | Counter | None |
| Cashier may change rate or discount; maximum discount | Counter, role | Off |
| Partial payment and credit sale at counter | Counter | Off |
| Blind count at close | Entity | On |
| Short or over above a set amount: check level [decision OPUS-12]; approval by a second person is an option [decision SWEEP-R1-12] | Entity, counter | Warn and list for the owner; amount 0 |
| Offline credit sales, redemption of points, vouchers and limited coupons, and returns of bills the device does not hold [decision SWEEP-R1-10] | Entity | Allowed with a warning |
| Offline billing (in the product from the first release [decision POS-2]); maximum hours and value unsynchronised | Counter | Off; set on enabling |
| Check when the maximum hours or value is passed; stop stays available [decision F2] | Counter | Warn |
| Ledger posting: per bill, or per-shift summary [decision POS-1] | Entity | Per bill |
| Cancel a bill within an open shift [decision POS-8] | Entity | Warn and list for the owner [decision OPUS-12]; approval only if the entity asks |
| Late bill for a locked date [decision POS-5] | Entity | Post on the first open date with a note; no approval by default. Those allowed may reopen the period, or post on the bill date under K5 [decision OPUS-5] |
| Refund without original bill [decision POS-6] | Entity | Ask for a reason; cash allowed. May be limited to a voucher or set to ask for approval |
| Voucher validity; loyalty collection and conversion factors, expiry; account for the loyalty deferral role (contra revenue or expense) [decision CORE-12] | Entity, programme | Contra revenue |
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
| `loyalty.balance`, `voucher.balance` | query | Balance and expiry. Loyalty balances also work without the counter [decision POS-7] |
| `pos.reconcile` | query | Till, clearing and liability ties |
| `pos.shift.open.preview`, `.commit` | preview, commit | Open with float |
| `pos.bill.preview`, `.commit` | preview, commit | Price, tax, tenders, stock and journal of a bill |
| `document.cancel.preview`, `.commit` ([core]) | preview, commit | Cancel a counter bill within the open shift [decision POS-8]; the reason is optional unless the entity raises the level [decision OPUS-12]. Named `pos.bill.cancel` until 28 December 2026 |
| `pos.return.preview`, `.commit` | preview, commit | Return or exchange |
| `pos.till_movement.preview`, `.commit` | preview, commit | Paid in, paid out, cash drop |
| `pos.shift.close.preview`, `.commit` | preview, commit | Count, difference and close |
| `pos.sync.preview`, `.commit` | preview, commit | Submit offline bills; preview lists what would fail |
| `pos.ticket.search` | query | Tickets by station, shift, parent bill and state, with lines not yet sent or fulfilled [decision OPUS-4] |
| `pos.ticket.preview`, `.commit` | preview, commit | Create or revise a ticket from an order or bill, and send each line to its station [decision OPUS-4] |
| `pos.ticket.action.preview`, `.commit` | preview, commit | Acknowledge, fulfil, void or reprint named lines, with the expected ticket revision [decision OPUS-4] |
| `voucher.issue.preview`, `.commit` | preview, commit | Issue a voucher |
| `loyalty.expire.preview`, `.commit` | preview, commit | Expiry run, also without the counter [decision POS-7] |

Routes, MCP tools, permissions, retry rules and events of these operations are in the [operation catalogue](/ai/operation-catalogue/), which is the single source for names. A marked copy of a counter bill is logged by `pos.ticket.action`, like a ticket reprint.

## Working beside an external feed

The stream here is counter sales. For each entity and business date its source is either this module or the [daily sales summary](/core/external-subledgers/#daily-sales-summary), never both at one branch (C8) [decision SWEEP-R1-6]. A summary that arrives for a branch whose source is the module is kept as comparison evidence and is not posted, so the same sales are not counted twice. [review S2-26] The entity changes the source by a cut-over, which is always available [decision SWEEP-R1-5]. The source is chosen per entity, stream and branch; per entity is the default [decision MC-4].

| Situation | Behaviour |
|---|---|
| Outside till | The module stays off, or the branch keeps the feed as its source [decision MC-4]. The feed posts one journal per summary to clearing accounts, lists documents to registered buyers, and reports cash over or short |
| Module on | A summary received after cut-over for a branch whose source is the module is compared with the module's bills and is not posted [decision MC-4]. A sale it shows that the module does not hold raises an exception, and the sale is recorded through the module as a late bill with the summary as evidence [review S2-26]. A second posting of the same sales stays refused [decision SWEEP-R1-5] |
| Outside till, inventory on | The till sends item quantities as stock issue requests; its sales feed carries no stock value |
| Moving from feed to module | On any date (inside a period: a check at level ask for a reason) [decision SWEEP-R1-6]: reconcile tender clearing and voucher and loyalty liabilities to the outside system, bring voucher and point balances as opening ledger entries, start new number series |
| Moving from module to feed | On any date. Close and synchronise every shift, hand over liability balances, then accept the feed. A shift or balance left over is a check at level ask for a reason; its documents stay readable and are finished or cancelled in the core [decision SWEEP-R1-6] |

## Phone counter

[module: point of sale] A phone is a supported billing device, with the same shift, number series, tax engine and posting rules as a desktop or tablet counter (MOD-POS-R-020). The screens are described under [mobile](/ai/human-experience/#mobile). [decision OPUS-4]

| Works on a phone | Online | Offline |
|---|---|---|
| Open a shift, count the float, close with a blind count | Yes | Yes, for an assignment already on the device; the close is checked at sync |
| Add items by camera scan, paired scanner or search | Yes | Yes, from the item and price copy on the device |
| Bill with several tenders, change and price-inclusive tax | Yes | Yes, numbered from the device's own series |
| Print on a paired printer, or share a receipt | Yes | Printing yes; a shared copy waits until the phone is connected |
| Credit sales, redemption of points and vouchers | Yes | Yes where the entity allows it, with a warning, and checked at sync |
| Return against a bill | Yes | Yes if the bill is on the device; otherwise as a refund without the original bill |
| Card and UPI | Yes | Recorded as unknown until the provider confirms; a screenshot is evidence only |
| Station tickets | Yes | Yes, to a printer the phone can reach; other stations receive them when connected |
| Portal registration and approvals by another person | Yes | No. The bill is printed as pending and the request is sent when connected |

A phone does not run price-list, tax-pack or counter set-up while offline, and it does not store the full books: it holds the items, prices, tax pack, number block and customers its counter needs. Losing the phone is handled as a [lost device](#offline-billing-and-synchronisation).

## Station tickets

[module: point of sale] MOD-POS-R-002 and MOD-POS-R-010 extend [DOC-05](/core/documents/#numbering) for restaurants, bakeries and service counters. A ticket records station, order origin, parent line, split quantity, device sequence, revision, print attempt and outcome. Route, acknowledge, fulfil, void and reprint by line. A reprint references the same ticket. Split or merged bills consume fulfilled shares once.

[module: point of sale] Reconcile offline and manual rescue orders to later channel aliases before sealing. Link late supplements to their shift. Send paid-out receipt, cashier, beneficiary and proof to [core] [cash custody](/core/open-items/#cash-and-field-custody) under J054.1, J068 or J108.1. Exclude those effects from J003. Warn on missing tickets or unknown print status. Warn on a cash difference and list it for the owner [decision OPUS-12]. Ask for a reason where a handover is disputed between two people or the cash belongs to someone else.

[module: point of sale] A ticket posts nothing to either ledger. Each ticket action is a registered operation with preview and structured errors (MOD-POS-R-019): `pos.ticket.search`, `pos.ticket.preview`, `.commit` and `pos.ticket.action.preview`, `.commit`. The requirements are MOD-POS-R-021 to MOD-POS-R-023. Voiding a line already sent, or reprinting a ticket, is a check at level warn and appears on the owner's daily exception list. [decision OPUS-4] [decision OPUS-12]

[pack] Set station names, routing table values, ticket layout and delay thresholds.

## Requirements

| Id | Requirement | Basis |
|---|---|---|
| MOD-POS-R-001 | A counter bill is a sales invoice posted through the engine. With per bill posting, the default, it has one journal and its stock entries in one commit; with the per-shift summary option, one logical shift summary lists bills and their atomic posting batches [review S2-22] [decision POS-1] | C1, C6 |
| MOD-POS-R-002 | Each bill, return and till movement belongs to one shift of one counter and cashier | C4, E-ACC-SINV-027 |
| MOD-POS-R-003 | A shift close checks that sequence range, count and tender totals match what was received. A gap is a warning and the shift can close; a late bill enters a supplement under K5 on its intended date when authorised, otherwise on the first open date linked to the bill date [decision SWEEP-R1-9] | C4, E-ACC-SINV-038 |
| MOD-POS-R-004 | A cash difference at close posts to cash short and over | C4, Design decision: the till must tie |
| MOD-POS-R-005 | A posted bill is changed only by cancellation or return | C2 |
| MOD-POS-R-006 | Price-inclusive tax is computed by the tax engine and stored on the bill | C7 |
| MOD-POS-R-007 | A bill with several tenders records revenue and tax once | C1, `J004` |
| MOD-POS-R-008 | Warn on extra quantity and separate it from the original reversal. [review S2-24] A refund above the amount paid and not yet refunded is a check at level ask for a reason, and the excess is posted as a sales allowance [decision SWEEP-R1-13]. A refund without the original bill is allowed with a reason; its price defaults to the current price-list price, may be changed with a reason, and the stock is valued at the current value at that location [decision POS-6] | TRD-R-095, [returns](/workflows/sales-and-receivables/#refunds) |
| MOD-POS-R-009 | A retried or resent bill posts once | C1 |
| MOD-POS-R-010 | Each device has its own number series; duplicates are refused and unused numbers reported. Replay identical content only. Resolve a collision without losing the printed evidence or posting the same event twice [review S2-64] [decision SWEEP-R1-11] | C6, [numbering](/core/documents/#numbering), Design decision: offline allocation |
| MOD-POS-R-011 | Offline tax is computed by the tax engine under a recorded pack version and verified on sync | C7, C10 |
| MOD-POS-R-012 | A sync failure is held as an exception with the printed document; nothing is dropped. A synced bill is not refused for stock, even where the entity has set negative stock to stop [decision INV-1] | C1, Design decision: the sale has happened |
| MOD-POS-R-013 | A period or stock lock date that passes an unclosed shift is a check at level ask for a reason; an entity may require approval [decision SWEEP-R1-12] | C3, K5 |
| MOD-POS-R-014 | Points and voucher balances come from append-only ledgers and each available unit is applied once. Warn on insufficient balance and offer another tender or separately authorised concession. Record an offline shortfall against a separate concession or recoverable balance, never as another debit of spent value. [review S2-26] An offline redemption is checked at sync, and a shortfall shows as an exception [decision SWEEP-R1-10]. Cancelling a bill whose points have been spent is allowed at level warn [decision OPUS-12]; the points balance may go negative and shows on the exception list [decision POS-8] | C2, TRD-R-131 |
| MOD-POS-R-015 | Loyalty and voucher liabilities tie to control accounts | C4 |
| MOD-POS-R-016 | Counter fields extend core masters by the same identifier | C5 |
| MOD-POS-R-017 | Statutory limits and bill requirements come from the rule pack | C10 |
| MOD-POS-R-018 | The module and the daily sales feed cannot both post for one entity, branch and business date [decision SWEEP-R1-6] [decision MC-4]. A cut-over changes the owner, preserving event keys [review S2-26] [decision SWEEP-R1-5] | C8 |
| MOD-POS-R-019 | Every action is a registered operation with preview and structured errors | C9 |
| MOD-POS-R-020 | A phone is a supported billing device. It opens and closes a shift, scans, bills with several tenders, prints and takes returns, online and offline, within the limits stated under [phone counter](#phone-counter) [decision OPUS-4] | C6, [HUX-06](/ai/human-experience/#requirements), Design decision: small counters bill on a phone |
| MOD-POS-R-021 | A station ticket records station, order origin, parent line, split quantity, device sequence, revision, print attempt and outcome. It posts nothing to either ledger [decision OPUS-4] | C4, Design decision: goods are prepared before the bill |
| MOD-POS-R-022 | Ticket lines are sent, acknowledged, fulfilled, voided and reprinted by line. A reprint names the same ticket, and a fulfilled share is billed once however bills are split or merged [decision OPUS-4] | C1, C9 |
| MOD-POS-R-023 | Shift close lists tickets not billed and tickets whose print outcome is unknown, at level warn, and carries them to the owner's daily exception list [decision OPUS-4] [decision OPUS-12] | C4 |
| MOD-POS-R-024 | The module supplies counter events to the core [owner's daily exception list](/workflows/reporting/#daily-and-month-end-views) (REP-11): missing sequences, discounts, voids, cancellations after payment, reprints, returns without a bill, drawer differences and drops not banked, by cashier and device [decision OPUS-9] | C4 |

## Decisions taken

1. Post per bill, or also offer a per-shift summary?

   Decision (27 December 2026): Both are offered. Per bill is the default. [decision POS-1]

2. Is offline billing in the first release?

   Decision (27 December 2026): It is in the product from the first release. [decision POS-2]

3. May offline billing require negative stock to be allowed at the counter's location?

   Decision (27 December 2026): There is no special requirement. With negative stock at warn, an offline bill syncs in one commit, posting per bill or reserving its effects for summary posting [review S2-63], and any shortfall shows as an exception. [decision POS-3] If an entity raises negative stock to stop, that applies to entry made online. A bill made offline and synced later still posts, because the sale has already happened, and raises an exception. [decision INV-1]

4. A synced bill has tax that differs from the platform's check. Accept it as printed, or hold it?

   Decision (27 December 2026): Accept it as printed and raise an exception. [decision POS-4]

5. A late bill is for a locked period. Post on the first open date, or reopen?

   Decision (27 December 2026): Post on the first open date, linked to the bill date, with a note. No approval is needed by default. Reopening the period stays available to those allowed. The tax return period follows the pack. [decision POS-5]

   Follow-up (28 December 2026): [K5](/core/ledger-kernel/#period-locks-k5) also applies. An actor with the right to post in the locked period may post the bill on its own date. An ordinary sync has no such right and uses the first open date. [decision OPUS-5]

6. Is a cash refund allowed without the original bill?

   Decision (27 December 2026): Yes, with a reason. An entity may limit it to a voucher or ask for approval. The price defaults to the current price-list price and may be changed with a reason. The returned stock is valued at the item's current value at that location. [decision POS-6]

7. Do loyalty points apply to core invoices outside the counter?

   Decision (27 December 2026): Yes. Loyalty rules belong to the core and work with or without the counter. [decision POS-7]

8. Cancel a bill within an open shift, or allow returns only?

   Decision (27 December 2026): Cancellation is allowed with a reason. Approval is needed only if the entity asks for it. This also holds for a bill whose loyalty points have been spent. The customer's points balance may go negative, and a negative balance shows on the exception list. [decision POS-8]

   Follow-up (28 December 2026): The default level is now warn, and each cancellation appears on the owner's daily exception list. A reason may be typed but is not required. The entity may set ask for a reason or ask for approval. [decision OPUS-12]
