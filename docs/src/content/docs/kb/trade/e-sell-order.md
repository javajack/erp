---
title: "Sales orders, quotations and related selling documents"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 4
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (6,397 lines of logic in 28 files). **437 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Line-by-line re-read after those audits: **single pass**. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This package covers the pre-delivery side of selling: the customer master with its credit controls, quotations, sales orders, proforma invoices, product bundles and installation notes. It owns no accounting or stock ledger entries of its own. It records commitments (ordered, reserved, to be billed, to be delivered), checks credit, and creates the draft documents that later post to the ledgers.

Numbers on the server are converted and rounded by one shared routine whose behaviour, including the three rounding methods, matters for every comparison below ([E-SELL-ORDER-001](/kb/rules/e-sell-order-1/#e-sell-order-001)).

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| Customer | A buying party ([E-SELL-ORDER-095](/kb/rules/e-sell-order-1/#e-sell-order-095) to [E-SELL-ORDER-106](/kb/rules/e-sell-order-1/#e-sell-order-106)) | naming series or name, type, group, territory, accounts, credit limits, sales team, portal users, hold and frozen flags | Lead, Opportunity, Prospect, contacts, addresses, loyalty programme | Not submittable; renameable; `disabled`, `on_hold` with `release_date` ([E-SELL-ORDER-003](/kb/rules/e-sell-order-1/#e-sell-order-003)) |
| Customer Credit Limit | Per company limit row on a customer or customer group ([E-SELL-ORDER-107](/kb/rules/e-sell-order-1/#e-sell-order-107), [E-SELL-ORDER-108](/kb/rules/e-sell-order-1/#e-sell-order-108)) | company, `credit_limit`, overdue threshold, bypass for Sales Order | Customer, Customer Group | Child table |
| Quotation | A price offer to a Customer, Lead, Prospect or CRM Deal ([E-SELL-ORDER-128](/kb/rules/e-sell-order-2/#e-sell-order-128) to [E-SELL-ORDER-141](/kb/rules/e-sell-order-2/#e-sell-order-141)) | party, validity date, order type, items, alternatives, taxes, status, lost reasons | Opportunity, Lead, Sales Order, Sales Invoice | Submittable; status Draft, Open, Replied, Partially Ordered, Ordered, Lost, Cancelled, Expired |
| Quotation Item | One quoted line ([E-SELL-ORDER-142](/kb/rules/e-sell-order-2/#e-sell-order-142) to [E-SELL-ORDER-149](/kb/rules/e-sell-order-2/#e-sell-order-149)) | item, quantity, unit, conversion factor, ordered quantity, alternative flags | Quotation; linked from order rows | Child table |
| Sales Order | A confirmed customer order ([E-SELL-ORDER-150](/kb/rules/e-sell-order-2/#e-sell-order-150) to [E-SELL-ORDER-168](/kb/rules/e-sell-order-2/#e-sell-order-168)) | customer, order type, delivery date, items, taxes, percentages delivered, billed and picked, status | Quotation, Delivery Note, Sales Invoice, Purchase Order, Material Request, Work Order, Pick List | Submittable; editable in parts after submission |
| Sales Order Item | One ordered line ([E-SELL-ORDER-169](/kb/rules/e-sell-order-2/#e-sell-order-169) to [E-SELL-ORDER-180](/kb/rules/e-sell-order-2/#e-sell-order-180)) | quantity, warehouse, delivery date, supplier for drop ship, reservation flags, finished good data, fulfilment quantities | Quotation row, Purchase Order row, Material Request row | Child table |
| Proforma Invoice | A non-accounting advance bill drawn from one Sales Order ([E-SELL-ORDER-121](/kb/rules/e-sell-order-2/#e-sell-order-121) to [E-SELL-ORDER-125](/kb/rules/e-sell-order-2/#e-sell-order-125)) | basis (quantity or amount), rows, grand total, PDF, send details | Sales Order, File | Submittable; Draft, Issued, Cancelled; cannot be amended ([E-SELL-ORDER-254](/kb/rules/e-sell-order-3/#e-sell-order-254)) |
| Proforma Invoice Item | One proforma line ([E-SELL-ORDER-126](/kb/rules/e-sell-order-2/#e-sell-order-126), [E-SELL-ORDER-127](/kb/rules/e-sell-order-2/#e-sell-order-127)) | order row (`so_detail`), quantity, rate, amount | Sales Order Item | Child table |
| Product Bundle | A parent sales item made of component items ([E-SELL-ORDER-116](/kb/rules/e-sell-order-1/#e-sell-order-116) to [E-SELL-ORDER-118](/kb/rules/e-sell-order-1/#e-sell-order-118)) | parent item (also the record key), components, `disabled` | Item; packed rows on transactions | Not submittable |
| Product Bundle Item | One component ([E-SELL-ORDER-119](/kb/rules/e-sell-order-1/#e-sell-order-119), [E-SELL-ORDER-120](/kb/rules/e-sell-order-1/#e-sell-order-120)) | item, quantity, unit | Product Bundle | Child table |
| Installation Note | Record that delivered goods were installed ([E-SELL-ORDER-109](/kb/rules/e-sell-order-1/#e-sell-order-109) to [E-SELL-ORDER-113](/kb/rules/e-sell-order-1/#e-sell-order-113)) | customer, installation date, items, status | Delivery Note rows | Submittable; Draft, Submitted, Cancelled |
| Installation Note Item | One installed line ([E-SELL-ORDER-114](/kb/rules/e-sell-order-1/#e-sell-order-114), [E-SELL-ORDER-115](/kb/rules/e-sell-order-1/#e-sell-order-115)) | item, quantity, serial numbers, source delivery references | Delivery Note Item | Child table |

Role rights are listed for Customer ([E-SELL-ORDER-096](/kb/rules/e-sell-order-1/#e-sell-order-096), [E-SELL-ORDER-097](/kb/rules/e-sell-order-1/#e-sell-order-097)), Installation Note ([E-SELL-ORDER-110](/kb/rules/e-sell-order-1/#e-sell-order-110)), Product Bundle ([E-SELL-ORDER-117](/kb/rules/e-sell-order-1/#e-sell-order-117)), Proforma Invoice ([E-SELL-ORDER-122](/kb/rules/e-sell-order-2/#e-sell-order-122)), Quotation ([E-SELL-ORDER-129](/kb/rules/e-sell-order-2/#e-sell-order-129)) and Sales Order ([E-SELL-ORDER-151](/kb/rules/e-sell-order-2/#e-sell-order-151)). The child tables declare none.

## Lifecycle and states

**Customer.** A hold blocks selling transactions while it has no release date or until that date is reached; turning the hold off clears the date ([E-SELL-ORDER-003](/kb/rules/e-sell-order-1/#e-sell-order-003)), ([E-SELL-ORDER-273](/kb/rules/e-sell-order-3/#e-sell-order-273)). Quotations, consolidated documents and returns are not blocked ([E-SELL-ORDER-273](/kb/rules/e-sell-order-3/#e-sell-order-273)). Creating a customer from a lead converts the lead and repoints its quotations and opportunities ([E-SELL-ORDER-028](/kb/rules/e-sell-order-1/#e-sell-order-028)); deleting one resets the lead to Interested ([E-SELL-ORDER-034](/kb/rules/e-sell-order-1/#e-sell-order-034)).

**Quotation.** Draft, then submitted as Open. The ordered state is derived from the quantities placed on submitted orders, counting one row set per alternative group ([E-SELL-ORDER-301](/kb/rules/e-sell-order-3/#e-sell-order-301)), ([E-SELL-ORDER-302](/kb/rules/e-sell-order-3/#e-sell-order-302)). A user with write permission can mark it Lost while nothing is ordered ([E-SELL-ORDER-305](/kb/rules/e-sell-order-3/#e-sell-order-305)). A daily job expires overdue quotations ([E-SELL-ORDER-321](/kb/rules/e-sell-order-3/#e-sell-order-321)). Cancelling removes lost reasons and reopens the sources ([E-SELL-ORDER-307](/kb/rules/e-sell-order-3/#e-sell-order-307)). Status changes are pushed to opportunities and the lead ([E-SELL-ORDER-304](/kb/rules/e-sell-order-3/#e-sell-order-304)).

**Sales Order.** Initial billing, delivery and advance states are filled on validation ([E-SELL-ORDER-329](/kb/rules/e-sell-order-3/#e-sell-order-329)). A submitted order can be put On Hold, Closed or returned to Draft (which means recompute) ([E-SELL-ORDER-418](/kb/rules/e-sell-order-4/#e-sell-order-418)), ([E-SELL-ORDER-359](/kb/rules/e-sell-order-3/#e-sell-order-359)). The stale form check applies first ([E-SELL-ORDER-358](/kb/rules/e-sell-order-3/#e-sell-order-358)). Closing is refused while stock is reserved ([E-SELL-ORDER-360](/kb/rules/e-sell-order-3/#e-sell-order-360)) and closes subcontracting inward orders ([E-SELL-ORDER-361](/kb/rules/e-sell-order-4/#e-sell-order-361)). A Closed order cannot be cancelled ([E-SELL-ORDER-352](/kb/rules/e-sell-order-3/#e-sell-order-352)). Percentages: delivered for drop shipments ([E-SELL-ORDER-365](/kb/rules/e-sell-order-4/#e-sell-order-365)), picked ([E-SELL-ORDER-367](/kb/rules/e-sell-order-4/#e-sell-order-367)), billed ([E-SELL-ORDER-368](/kb/rules/e-sell-order-4/#e-sell-order-368)).

**Proforma Invoice.** Set to Issued at submission with a generated PDF; Cancelled on cancellation, keeping the file ([E-SELL-ORDER-256](/kb/rules/e-sell-order-3/#e-sell-order-256)).

**Installation Note.** Draft on save, Submitted or Cancelled, with write-back to delivery rows ([E-SELL-ORDER-082](/kb/rules/e-sell-order-1/#e-sell-order-082)).

## Main flows

### Creating and maintaining a customer
1. Pick the record key by the configured naming method, adding a numeric suffix on a name clash ([E-SELL-ORDER-004](/kb/rules/e-sell-order-1/#e-sell-order-004)), ([E-SELL-ORDER-005](/kb/rules/e-sell-order-1/#e-sell-order-005)).
2. Validate in a fixed order ([E-SELL-ORDER-006](/kb/rules/e-sell-order-1/#e-sell-order-006)): group, lead and prospect reuse, party accounts and currencies, price list, sales team, internal customer, credit limit rows.
3. After saving, create the primary contact and address, convert the lead, inherit contacts, addresses and history, propagate a group change and link portal contacts ([E-SELL-ORDER-021](/kb/rules/e-sell-order-1/#e-sell-order-021)), ([E-SELL-ORDER-017](/kb/rules/e-sell-order-1/#e-sell-order-017)), ([E-SELL-ORDER-023](/kb/rules/e-sell-order-1/#e-sell-order-023) to [E-SELL-ORDER-030](/kb/rules/e-sell-order-1/#e-sell-order-030)).
4. Optionally copy defaults from the customer group, which clears the existing values first and saves ([E-SELL-ORDER-016](/kb/rules/e-sell-order-1/#e-sell-order-016)), ([E-SELL-ORDER-279](/kb/rules/e-sell-order-3/#e-sell-order-279)).
5. From the customer, create unsaved Quotation, Opportunity or Payment Entry drafts ([E-SELL-ORDER-037](/kb/rules/e-sell-order-1/#e-sell-order-037) to [E-SELL-ORDER-040](/kb/rules/e-sell-order-1/#e-sell-order-040)), ([E-SELL-ORDER-280](/kb/rules/e-sell-order-3/#e-sell-order-280)), ([E-SELL-ORDER-287](/kb/rules/e-sell-order-3/#e-sell-order-287)).

### From quotation to order or invoice
1. Prepare and validate the quotation ([E-SELL-ORDER-292](/kb/rules/e-sell-order-3/#e-sell-order-292)), ([E-SELL-ORDER-293](/kb/rules/e-sell-order-3/#e-sell-order-293)); after first insert, carry over history ([E-SELL-ORDER-295](/kb/rules/e-sell-order-3/#e-sell-order-295)).
2. On submit, run the approval check and update opportunities ([E-SELL-ORDER-306](/kb/rules/e-sell-order-3/#e-sell-order-306)); mark alternative groups before that ([E-SELL-ORDER-299](/kb/rules/e-sell-order-3/#e-sell-order-299)).
3. Make a Sales Order: only the unordered balance, with chosen alternatives ([E-SELL-ORDER-312](/kb/rules/e-sell-order-3/#e-sell-order-312) to [E-SELL-ORDER-314](/kb/rules/e-sell-order-3/#e-sell-order-314)); carry customer and team data ([E-SELL-ORDER-315](/kb/rules/e-sell-order-3/#e-sell-order-315)) and build the payment schedule if configured ([E-SELL-ORDER-316](/kb/rules/e-sell-order-3/#e-sell-order-316)).
4. If the party is not yet a customer, find or create one ([E-SELL-ORDER-318](/kb/rules/e-sell-order-3/#e-sell-order-318) to [E-SELL-ORDER-320](/kb/rules/e-sell-order-3/#e-sell-order-320)).
5. Or invoice the quotation directly at full quantity ([E-SELL-ORDER-317](/kb/rules/e-sell-order-3/#e-sell-order-317)).
6. Ordering feeds the quoted line's ordered quantity and status ([E-SELL-ORDER-323](/kb/rules/e-sell-order-3/#e-sell-order-323)), ([E-SELL-ORDER-344](/kb/rules/e-sell-order-3/#e-sell-order-344)), ([E-SELL-ORDER-345](/kb/rules/e-sell-order-3/#e-sell-order-345)). Over-ordering only warns ([E-SELL-ORDER-323](/kb/rules/e-sell-order-3/#e-sell-order-323)).

### Submitting and cancelling a sales order
1. Submit effects, in the order given by ([E-SELL-ORDER-347](/kb/rules/e-sell-order-3/#e-sell-order-347)): quotation quantities, credit check, reserved quantity, orphan delivery schedules, approval authority, projects, quotation status, blanket orders, inter company link, coupon use, optional reservation.
2. Cancel effects ([E-SELL-ORDER-353](/kb/rules/e-sell-order-3/#e-sell-order-353)): refuse if Closed or if draft invoices exist ([E-SELL-ORDER-352](/kb/rules/e-sell-order-3/#e-sell-order-352)), ([E-SELL-ORDER-355](/kb/rules/e-sell-order-3/#e-sell-order-355)); reverse quantities, delete schedules ([E-SELL-ORDER-354](/kb/rules/e-sell-order-3/#e-sell-order-354)), release reservations, unlink inter company order and coupon.
3. Edits after submission re-run selected checks ([E-SELL-ORDER-363](/kb/rules/e-sell-order-4/#e-sell-order-363)), ([E-SELL-ORDER-364](/kb/rules/e-sell-order-4/#e-sell-order-364)), ([E-SELL-ORDER-269](/kb/rules/e-sell-order-3/#e-sell-order-269)).

### Fulfilment documents made from a sales order

| Target | What is taken | Rules |
|---|---|---|
| Delivery Note | Undelivered quantity, optionally filtered by date or taken from reservations | ([E-SELL-ORDER-392](/kb/rules/e-sell-order-4/#e-sell-order-392) to [E-SELL-ORDER-395](/kb/rules/e-sell-order-4/#e-sell-order-395)), ([E-SELL-ORDER-390](/kb/rules/e-sell-order-4/#e-sell-order-390)), ([E-SELL-ORDER-391](/kb/rules/e-sell-order-4/#e-sell-order-391)) |
| Sales Invoice | Billable rows net of invoices and returns; unbilled subcontracting materials | ([E-SELL-ORDER-396](/kb/rules/e-sell-order-4/#e-sell-order-396) to [E-SELL-ORDER-405](/kb/rules/e-sell-order-4/#e-sell-order-405)) |
| Material Request | Remaining quantity, bundles by components | ([E-SELL-ORDER-386](/kb/rules/e-sell-order-4/#e-sell-order-386) to [E-SELL-ORDER-388](/kb/rules/e-sell-order-4/#e-sell-order-388)) |
| Raw material request | Exploded materials, submitted immediately | ([E-SELL-ORDER-419](/kb/rules/e-sell-order-4/#e-sell-order-419)) |
| Purchase Order | Per supplier, drafts | ([E-SELL-ORDER-409](/kb/rules/e-sell-order-4/#e-sell-order-409) to [E-SELL-ORDER-414](/kb/rules/e-sell-order-4/#e-sell-order-414)) |
| Pick List | Unpicked, warehouse delivered quantity | ([E-SELL-ORDER-421](/kb/rules/e-sell-order-4/#e-sell-order-421) to [E-SELL-ORDER-426](/kb/rules/e-sell-order-4/#e-sell-order-426)) |
| Work Order, Production Plan | Rows with a BOM still to produce | ([E-SELL-ORDER-416](/kb/rules/e-sell-order-4/#e-sell-order-416)), ([E-SELL-ORDER-417](/kb/rules/e-sell-order-4/#e-sell-order-417)), ([E-SELL-ORDER-428](/kb/rules/e-sell-order-4/#e-sell-order-428)), ([E-SELL-ORDER-427](/kb/rules/e-sell-order-4/#e-sell-order-427)) |
| Project, Maintenance Schedule, Maintenance Visit | Header or all rows | ([E-SELL-ORDER-389](/kb/rules/e-sell-order-4/#e-sell-order-389)), ([E-SELL-ORDER-406](/kb/rules/e-sell-order-4/#e-sell-order-406)), ([E-SELL-ORDER-407](/kb/rules/e-sell-order-4/#e-sell-order-407)) |
| Inter company Purchase Order | Shared mapper | ([E-SELL-ORDER-420](/kb/rules/e-sell-order-4/#e-sell-order-420)) |
| Subcontracting Inward Order | Quantity not yet subcontracted | ([E-SELL-ORDER-430](/kb/rules/e-sell-order-4/#e-sell-order-430)), ([E-SELL-ORDER-431](/kb/rules/e-sell-order-4/#e-sell-order-431)) |

### Stock reservation
Reservation is offered only when enabled ([E-SELL-ORDER-429](/kb/rules/e-sell-order-4/#e-sell-order-429)), ([E-SELL-ORDER-372](/kb/rules/e-sell-order-4/#e-sell-order-372)). Rows with an unreserved quantity are found ([E-SELL-ORDER-373](/kb/rules/e-sell-order-4/#e-sell-order-373)), ([E-SELL-ORDER-374](/kb/rules/e-sell-order-4/#e-sell-order-374)); reserving needs write permission on the order ([E-SELL-ORDER-375](/kb/rules/e-sell-order-4/#e-sell-order-375)) and follows ([E-SELL-ORDER-376](/kb/rules/e-sell-order-4/#e-sell-order-376)); unreserving is in ([E-SELL-ORDER-377](/kb/rules/e-sell-order-4/#e-sell-order-377)). The browser dialogs are in ([E-SELL-ORDER-194](/kb/rules/e-sell-order-2/#e-sell-order-194) to [E-SELL-ORDER-198](/kb/rules/e-sell-order-2/#e-sell-order-198)).

### Delivery schedules
Lines are read, created and capped at the row quantity ([E-SELL-ORDER-379](/kb/rules/e-sell-order-4/#e-sell-order-379)), ([E-SELL-ORDER-380](/kb/rules/e-sell-order-4/#e-sell-order-380)); the row date follows the earliest line ([E-SELL-ORDER-381](/kb/rules/e-sell-order-4/#e-sell-order-381)); lines are rescaled when a row changes ([E-SELL-ORDER-382](/kb/rules/e-sell-order-4/#e-sell-order-382)); orphans and cancelled orders are cleaned ([E-SELL-ORDER-351](/kb/rules/e-sell-order-3/#e-sell-order-351)), ([E-SELL-ORDER-354](/kb/rules/e-sell-order-3/#e-sell-order-354)). Client generation is in ([E-SELL-ORDER-199](/kb/rules/e-sell-order-2/#e-sell-order-199)), ([E-SELL-ORDER-200](/kb/rules/e-sell-order-2/#e-sell-order-200)).

### Proforma invoice
1. The order form learns whether the feature is on ([E-SELL-ORDER-267](/kb/rules/e-sell-order-3/#e-sell-order-267)), ([E-SELL-ORDER-325](/kb/rules/e-sell-order-3/#e-sell-order-325)), offers the rows with figures already issued ([E-SELL-ORDER-263](/kb/rules/e-sell-order-3/#e-sell-order-263)), ([E-SELL-ORDER-264](/kb/rules/e-sell-order-3/#e-sell-order-264)) and runs the dialog ([E-SELL-ORDER-222](/kb/rules/e-sell-order-2/#e-sell-order-222) to [E-SELL-ORDER-225](/kb/rules/e-sell-order-2/#e-sell-order-225)).
2. Creation inserts and submits in one call ([E-SELL-ORDER-265](/kb/rules/e-sell-order-3/#e-sell-order-265)).
3. Validation ([E-SELL-ORDER-249](/kb/rules/e-sell-order-3/#e-sell-order-249) to [E-SELL-ORDER-255](/kb/rules/e-sell-order-3/#e-sell-order-255)), then PDF generation at submission ([E-SELL-ORDER-256](/kb/rules/e-sell-order-3/#e-sell-order-256) to [E-SELL-ORDER-261](/kb/rules/e-sell-order-3/#e-sell-order-261)).
4. Email on request ([E-SELL-ORDER-262](/kb/rules/e-sell-order-3/#e-sell-order-262)), ([E-SELL-ORDER-266](/kb/rules/e-sell-order-3/#e-sell-order-266)), ([E-SELL-ORDER-288](/kb/rules/e-sell-order-3/#e-sell-order-288)).

### Installation note
Fill party data ([E-SELL-ORDER-074](/kb/rules/e-sell-order-1/#e-sell-order-074)), map income accounts ([E-SELL-ORDER-075](/kb/rules/e-sell-order-1/#e-sell-order-075)), check dates and references ([E-SELL-ORDER-076](/kb/rules/e-sell-order-1/#e-sell-order-076) to [E-SELL-ORDER-078](/kb/rules/e-sell-order-1/#e-sell-order-078)), check serials and ceiling on submit ([E-SELL-ORDER-079](/kb/rules/e-sell-order-1/#e-sell-order-079) to [E-SELL-ORDER-081](/kb/rules/e-sell-order-1/#e-sell-order-081)), ([E-SELL-ORDER-084](/kb/rules/e-sell-order-1/#e-sell-order-084)), write installed quantities back ([E-SELL-ORDER-082](/kb/rules/e-sell-order-1/#e-sell-order-082)), ([E-SELL-ORDER-083](/kb/rules/e-sell-order-1/#e-sell-order-083)).

## Calculations

| Calculation | Essence | Rules |
|---|---|---|
| Numeric conversion and rounding | Comma stripping, failure to zero, banker or commercial rounding | ([E-SELL-ORDER-001](/kb/rules/e-sell-order-1/#e-sell-order-001)) |
| Loyalty eligibility | Date window and group or territory trees | ([E-SELL-ORDER-036](/kb/rules/e-sell-order-1/#e-sell-order-036)), ([E-SELL-ORDER-277](/kb/rules/e-sell-order-3/#e-sell-order-277)) |
| Effective credit and overdue limits | Customer row, then group, then company | ([E-SELL-ORDER-042](/kb/rules/e-sell-order-1/#e-sell-order-042)), ([E-SELL-ORDER-052](/kb/rules/e-sell-order-1/#e-sell-order-052)) |
| Credit exposure | Ledger balance plus unbilled orders plus unbilled independent deliveries | ([E-SELL-ORDER-043](/kb/rules/e-sell-order-1/#e-sell-order-043) to [E-SELL-ORDER-048](/kb/rules/e-sell-order-1/#e-sell-order-048)) |
| Overdue amount | Open invoices against past due instalments | ([E-SELL-ORDER-053](/kb/rules/e-sell-order-1/#e-sell-order-053) to [E-SELL-ORDER-055](/kb/rules/e-sell-order-1/#e-sell-order-055)) |
| Customer overview figures | Sales, trend, backlog, unpaid, collection days, ageing | ([E-SELL-ORDER-058](/kb/rules/e-sell-order-1/#e-sell-order-058) to [E-SELL-ORDER-064](/kb/rules/e-sell-order-1/#e-sell-order-064)), ([E-SELL-ORDER-067](/kb/rules/e-sell-order-1/#e-sell-order-067) to [E-SELL-ORDER-070](/kb/rules/e-sell-order-1/#e-sell-order-070)) |
| Proforma row, total and share | Rate or amount by basis; share of order scales fixed discount and actual charges | ([E-SELL-ORDER-253](/kb/rules/e-sell-order-3/#e-sell-order-253)), ([E-SELL-ORDER-255](/kb/rules/e-sell-order-3/#e-sell-order-255)), ([E-SELL-ORDER-259](/kb/rules/e-sell-order-3/#e-sell-order-259) to [E-SELL-ORDER-261](/kb/rules/e-sell-order-3/#e-sell-order-261)) |
| Quotation ordered state | Row coverage with alternatives | ([E-SELL-ORDER-301](/kb/rules/e-sell-order-3/#e-sell-order-301)), ([E-SELL-ORDER-302](/kb/rules/e-sell-order-3/#e-sell-order-302)) |
| Order percentages | Drop ship delivered, picked, billed | ([E-SELL-ORDER-365](/kb/rules/e-sell-order-4/#e-sell-order-365) to [E-SELL-ORDER-368](/kb/rules/e-sell-order-4/#e-sell-order-368)) |
| Reserved and unreserved quantity | Bin refresh and per row residue | ([E-SELL-ORDER-362](/kb/rules/e-sell-order-4/#e-sell-order-362)), ([E-SELL-ORDER-374](/kb/rules/e-sell-order-4/#e-sell-order-374)) |
| Billing from orders | Headroom with over billing allowance, returns, pending quantity | ([E-SELL-ORDER-396](/kb/rules/e-sell-order-4/#e-sell-order-396) to [E-SELL-ORDER-402](/kb/rules/e-sell-order-4/#e-sell-order-402)), ([E-SELL-ORDER-432](/kb/rules/e-sell-order-4/#e-sell-order-432) to [E-SELL-ORDER-434](/kb/rules/e-sell-order-4/#e-sell-order-434)) |
| Purchase from orders | Quantity still to order per row and component | ([E-SELL-ORDER-410](/kb/rules/e-sell-order-4/#e-sell-order-410)), ([E-SELL-ORDER-411](/kb/rules/e-sell-order-4/#e-sell-order-411)), ([E-SELL-ORDER-216](/kb/rules/e-sell-order-2/#e-sell-order-216)) |
| Pick quantities | Unpicked stock and component surplus | ([E-SELL-ORDER-423](/kb/rules/e-sell-order-4/#e-sell-order-423)), ([E-SELL-ORDER-424](/kb/rules/e-sell-order-4/#e-sell-order-424)), ([E-SELL-ORDER-426](/kb/rules/e-sell-order-4/#e-sell-order-426)) |
| Bundle units | Conversion search and whole number test | ([E-SELL-ORDER-090](/kb/rules/e-sell-order-1/#e-sell-order-090)), ([E-SELL-ORDER-092](/kb/rules/e-sell-order-1/#e-sell-order-092)) |
| Installation progress | Capped installed against delivered | ([E-SELL-ORDER-083](/kb/rules/e-sell-order-1/#e-sell-order-083)), ([E-SELL-ORDER-084](/kb/rules/e-sell-order-1/#e-sell-order-084)) |
| Client side previews | Row availability, schedule splitting, subcontract quantity sync, proforma dialog | ([E-SELL-ORDER-182](/kb/rules/e-sell-order-2/#e-sell-order-182)), ([E-SELL-ORDER-200](/kb/rules/e-sell-order-2/#e-sell-order-200)), ([E-SELL-ORDER-203](/kb/rules/e-sell-order-2/#e-sell-order-203)), ([E-SELL-ORDER-224](/kb/rules/e-sell-order-2/#e-sell-order-224)) |

## Ledger postings

| Event | Ledger effect |
|---|---|
| Quotation, Sales Order, Proforma Invoice, Installation Note submit or cancel | No general or stock ledger entry is made by this package. |
| Sales Order submit, cancel, status change, item update | Reserved quantity on stock bins is recomputed, not posted as a ledger row ([E-SELL-ORDER-362](/kb/rules/e-sell-order-4/#e-sell-order-362)). |
| Sales Order reservation | Stock Reservation Entry records are created or cancelled by other services ([E-SELL-ORDER-376](/kb/rules/e-sell-order-4/#e-sell-order-376)), ([E-SELL-ORDER-377](/kb/rules/e-sell-order-4/#e-sell-order-377)). |

No rule of this package is of kind posting; postings happen in the delivery, invoice and payment documents.

## Validations by document

**Customer.** Leaf group ([E-SELL-ORDER-007](/kb/rules/e-sell-order-1/#e-sell-order-007)); lead and prospect reuse on insert ([E-SELL-ORDER-008](/kb/rules/e-sell-order-1/#e-sell-order-008)), ([E-SELL-ORDER-009](/kb/rules/e-sell-order-1/#e-sell-order-009)); party account rows and ledger currency ([E-SELL-ORDER-010](/kb/rules/e-sell-order-1/#e-sell-order-010) to [E-SELL-ORDER-012](/kb/rules/e-sell-order-1/#e-sell-order-012)); selling price list ([E-SELL-ORDER-013](/kb/rules/e-sell-order-1/#e-sell-order-013)); sales allocation total ([E-SELL-ORDER-015](/kb/rules/e-sell-order-1/#e-sell-order-015)); company bank account ([E-SELL-ORDER-018](/kb/rules/e-sell-order-1/#e-sell-order-018)); unique internal representation ([E-SELL-ORDER-019](/kb/rules/e-sell-order-1/#e-sell-order-019)); primary contact and address links ([E-SELL-ORDER-020](/kb/rules/e-sell-order-1/#e-sell-order-020)); portal role ([E-SELL-ORDER-022](/kb/rules/e-sell-order-1/#e-sell-order-022)); name against Customer Group ([E-SELL-ORDER-031](/kb/rules/e-sell-order-1/#e-sell-order-031)); one limit row per company and new limit not below exposure ([E-SELL-ORDER-032](/kb/rules/e-sell-order-1/#e-sell-order-032)), ([E-SELL-ORDER-033](/kb/rules/e-sell-order-1/#e-sell-order-033)); merge currency consistency ([E-SELL-ORDER-035](/kb/rules/e-sell-order-1/#e-sell-order-035)); company restrictions ([E-SELL-ORDER-275](/kb/rules/e-sell-order-3/#e-sell-order-275)).

**Credit, overdue and hold, applied to transactions.** Comparison and override ([E-SELL-ORDER-048](/kb/rules/e-sell-order-1/#e-sell-order-048) to [E-SELL-ORDER-051](/kb/rules/e-sell-order-1/#e-sell-order-051)); blocked customers ([E-SELL-ORDER-273](/kb/rules/e-sell-order-3/#e-sell-order-273)); when each document checks: Sales Order ([E-SELL-ORDER-268](/kb/rules/e-sell-order-3/#e-sell-order-268)), ([E-SELL-ORDER-357](/kb/rules/e-sell-order-3/#e-sell-order-357)), ([E-SELL-ORDER-269](/kb/rules/e-sell-order-3/#e-sell-order-269)), Sales Invoice ([E-SELL-ORDER-270](/kb/rules/e-sell-order-3/#e-sell-order-270)), Delivery Note ([E-SELL-ORDER-271](/kb/rules/e-sell-order-3/#e-sell-order-271)), Journal Entry ([E-SELL-ORDER-272](/kb/rules/e-sell-order-3/#e-sell-order-272)).

**Product Bundle.** Order of checks ([E-SELL-ORDER-085](/kb/rules/e-sell-order-1/#e-sell-order-085)); parent neither stock nor asset ([E-SELL-ORDER-086](/kb/rules/e-sell-order-1/#e-sell-order-086)); no nesting either way ([E-SELL-ORDER-087](/kb/rules/e-sell-order-1/#e-sell-order-087)), ([E-SELL-ORDER-088](/kb/rules/e-sell-order-1/#e-sell-order-088)); convertible units ([E-SELL-ORDER-089](/kb/rules/e-sell-order-1/#e-sell-order-089)); positive and whole quantities ([E-SELL-ORDER-091](/kb/rules/e-sell-order-1/#e-sell-order-091)), ([E-SELL-ORDER-092](/kb/rules/e-sell-order-1/#e-sell-order-092)); no deletion once used in submitted documents ([E-SELL-ORDER-093](/kb/rules/e-sell-order-1/#e-sell-order-093)).

**Installation Note.** ([E-SELL-ORDER-076](/kb/rules/e-sell-order-1/#e-sell-order-076) to [E-SELL-ORDER-081](/kb/rules/e-sell-order-1/#e-sell-order-081)), ([E-SELL-ORDER-084](/kb/rules/e-sell-order-1/#e-sell-order-084)).

**Proforma Invoice.** Feature switch ([E-SELL-ORDER-249](/kb/rules/e-sell-order-3/#e-sell-order-249)), ([E-SELL-ORDER-290](/kb/rules/e-sell-order-3/#e-sell-order-290)); submitted and readable order ([E-SELL-ORDER-250](/kb/rules/e-sell-order-3/#e-sell-order-250)); one line per order line ([E-SELL-ORDER-251](/kb/rules/e-sell-order-3/#e-sell-order-251)); values copied from the order ([E-SELL-ORDER-252](/kb/rules/e-sell-order-3/#e-sell-order-252)); positive quantity and amount ([E-SELL-ORDER-253](/kb/rules/e-sell-order-3/#e-sell-order-253)); no amendment ([E-SELL-ORDER-254](/kb/rules/e-sell-order-3/#e-sell-order-254)). The open quantity on the order is not enforced on the server; the dialog only warns ([E-SELL-ORDER-224](/kb/rules/e-sell-order-2/#e-sell-order-224)), ([E-SELL-ORDER-253](/kb/rules/e-sell-order-3/#e-sell-order-253)).

**Quotation.** Sequence ([E-SELL-ORDER-293](/kb/rules/e-sell-order-3/#e-sell-order-293)); coupon ([E-SELL-ORDER-294](/kb/rules/e-sell-order-3/#e-sell-order-294)); validity date ([E-SELL-ORDER-296](/kb/rules/e-sell-order-3/#e-sell-order-296)), ([E-SELL-ORDER-297](/kb/rules/e-sell-order-3/#e-sell-order-297)); disabled lead ([E-SELL-ORDER-298](/kb/rules/e-sell-order-3/#e-sell-order-298)); expiry on conversion ([E-SELL-ORDER-312](/kb/rules/e-sell-order-3/#e-sell-order-312)); missing data when auto creating a customer ([E-SELL-ORDER-320](/kb/rules/e-sell-order-3/#e-sell-order-320)); client party checks ([E-SELL-ORDER-243](/kb/rules/e-sell-order-3/#e-sell-order-243)).

**Sales Order.** Sequence ([E-SELL-ORDER-328](/kb/rules/e-sell-order-3/#e-sell-order-328)); subcontracting data ([E-SELL-ORDER-330](/kb/rules/e-sell-order-3/#e-sell-order-330)); purchase order date and number ([E-SELL-ORDER-334](/kb/rules/e-sell-order-3/#e-sell-order-334)), ([E-SELL-ORDER-335](/kb/rules/e-sell-order-3/#e-sell-order-335)); projected quantity ([E-SELL-ORDER-336](/kb/rules/e-sell-order-3/#e-sell-order-336)); warehouses ([E-SELL-ORDER-337](/kb/rules/e-sell-order-3/#e-sell-order-337)); order type warning ([E-SELL-ORDER-338](/kb/rules/e-sell-order-3/#e-sell-order-338)); delivery dates ([E-SELL-ORDER-339](/kb/rules/e-sell-order-3/#e-sell-order-339)); project customer ([E-SELL-ORDER-340](/kb/rules/e-sell-order-3/#e-sell-order-340)); quotation consistency and rate ([E-SELL-ORDER-341](/kb/rules/e-sell-order-3/#e-sell-order-341)), ([E-SELL-ORDER-342](/kb/rules/e-sell-order-3/#e-sell-order-342)); drop ship supplier ([E-SELL-ORDER-346](/kb/rules/e-sell-order-3/#e-sell-order-346)), ([E-SELL-ORDER-364](/kb/rules/e-sell-order-4/#e-sell-order-364)); coupon ([E-SELL-ORDER-349](/kb/rules/e-sell-order-3/#e-sell-order-349)), ([E-SELL-ORDER-348](/kb/rules/e-sell-order-3/#e-sell-order-348)); serial number delivery ([E-SELL-ORDER-371](/kb/rules/e-sell-order-4/#e-sell-order-371)); reservation flags ([E-SELL-ORDER-372](/kb/rules/e-sell-order-4/#e-sell-order-372)); Update Items blocking ([E-SELL-ORDER-326](/kb/rules/e-sell-order-3/#e-sell-order-326)).

**Actions.** Status requests ([E-SELL-ORDER-418](/kb/rules/e-sell-order-4/#e-sell-order-418)); delivery schedule totals ([E-SELL-ORDER-380](/kb/rules/e-sell-order-4/#e-sell-order-380)); bulk close and re-open ([E-SELL-ORDER-385](/kb/rules/e-sell-order-4/#e-sell-order-385)); raw material request and work orders ([E-SELL-ORDER-419](/kb/rules/e-sell-order-4/#e-sell-order-419)), ([E-SELL-ORDER-416](/kb/rules/e-sell-order-4/#e-sell-order-416)); subcontracting inward ([E-SELL-ORDER-430](/kb/rules/e-sell-order-4/#e-sell-order-430)).

**Browser only.** Delivery date mandatory on rows ([E-SELL-ORDER-212](/kb/rules/e-sell-order-2/#e-sell-order-212)); warehouse and picker restrictions ([E-SELL-ORDER-188](/kb/rules/e-sell-order-2/#e-sell-order-188)), ([E-SELL-ORDER-230](/kb/rules/e-sell-order-2/#e-sell-order-230)), ([E-SELL-ORDER-238](/kb/rules/e-sell-order-2/#e-sell-order-238)), ([E-SELL-ORDER-240](/kb/rules/e-sell-order-2/#e-sell-order-240)). These have no guaranteed server counterpart.

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| System Settings `rounding_method` | Rounding arithmetic | ([E-SELL-ORDER-001](/kb/rules/e-sell-order-1/#e-sell-order-001)) |
| `cust_master_name` | Customer naming and display name on rename | ([E-SELL-ORDER-004](/kb/rules/e-sell-order-1/#e-sell-order-004)), ([E-SELL-ORDER-035](/kb/rules/e-sell-order-1/#e-sell-order-035)), ([E-SELL-ORDER-232](/kb/rules/e-sell-order-2/#e-sell-order-232)) |
| CRM Settings `carry_forward_communication_and_comments` | History inheritance to customers and quotations | ([E-SELL-ORDER-030](/kb/rules/e-sell-order-1/#e-sell-order-030)), ([E-SELL-ORDER-295](/kb/rules/e-sell-order-3/#e-sell-order-295)) |
| CRM Settings `default_valid_till` | Days of default quotation validity | ([E-SELL-ORDER-296](/kb/rules/e-sell-order-3/#e-sell-order-296)) |
| System default `quotation_valid_till` | Browser default validity | ([E-SELL-ORDER-244](/kb/rules/e-sell-order-3/#e-sell-order-244)) |
| Accounts Settings `credit_controller` | Who may override and who receives requests | ([E-SELL-ORDER-049](/kb/rules/e-sell-order-1/#e-sell-order-049)), ([E-SELL-ORDER-050](/kb/rules/e-sell-order-1/#e-sell-order-050)) |
| Accounts Settings `enable_overdue_billing_threshold`, `role_allowed_to_bypass_overdue_billing` | Overdue billing block and exception | ([E-SELL-ORDER-051](/kb/rules/e-sell-order-1/#e-sell-order-051)) |
| Customer and group `bypass_credit_limit_check` | Moves the credit check from order to delivery and invoice | ([E-SELL-ORDER-042](/kb/rules/e-sell-order-1/#e-sell-order-042)), ([E-SELL-ORDER-268](/kb/rules/e-sell-order-3/#e-sell-order-268)), ([E-SELL-ORDER-270](/kb/rules/e-sell-order-3/#e-sell-order-270)), ([E-SELL-ORDER-271](/kb/rules/e-sell-order-3/#e-sell-order-271)) |
| Accounts Settings `over_billing_allowance` (item value first) | Billing headroom and payment actions | ([E-SELL-ORDER-398](/kb/rules/e-sell-order-4/#e-sell-order-398)), ([E-SELL-ORDER-433](/kb/rules/e-sell-order-4/#e-sell-order-433)), ([E-SELL-ORDER-210](/kb/rules/e-sell-order-2/#e-sell-order-210)) |
| Accounts Settings `automatically_fetch_payment_terms` | Payment schedule on mapped documents | ([E-SELL-ORDER-316](/kb/rules/e-sell-order-3/#e-sell-order-316)), ([E-SELL-ORDER-405](/kb/rules/e-sell-order-4/#e-sell-order-405)) |
| Item and Stock Settings `over_delivery_receipt_allowance` | Installation tolerance | ([E-SELL-ORDER-084](/kb/rules/e-sell-order-1/#e-sell-order-084)) |
| Stock Settings `enable_stock_reservation`, `auto_reserve_stock` | Reservation availability and default | ([E-SELL-ORDER-331](/kb/rules/e-sell-order-3/#e-sell-order-331)), ([E-SELL-ORDER-372](/kb/rules/e-sell-order-4/#e-sell-order-372)), ([E-SELL-ORDER-429](/kb/rules/e-sell-order-4/#e-sell-order-429)) |
| Stock Settings `over_picking_allowance` | Picking above ordered quantity | ([E-SELL-ORDER-367](/kb/rules/e-sell-order-4/#e-sell-order-367)) |
| Stock Settings `use_serial_batch_fields` | How reserved serials reach delivery rows | ([E-SELL-ORDER-390](/kb/rules/e-sell-order-4/#e-sell-order-390)) |
| UOM `must_be_whole_number` | Integer quantities | ([E-SELL-ORDER-092](/kb/rules/e-sell-order-1/#e-sell-order-092)), ([E-SELL-ORDER-293](/kb/rules/e-sell-order-3/#e-sell-order-293)) |
| Selling Settings `allow_zero_qty_in_quotation`, `allow_zero_qty_in_sales_order` | Unit price rows | ([E-SELL-ORDER-300](/kb/rules/e-sell-order-3/#e-sell-order-300)), ([E-SELL-ORDER-333](/kb/rules/e-sell-order-3/#e-sell-order-333)) |
| Selling Settings `allow_sales_order_creation_for_expired_quotation` | Ordering from expired quotations | ([E-SELL-ORDER-312](/kb/rules/e-sell-order-3/#e-sell-order-312)), ([E-SELL-ORDER-245](/kb/rules/e-sell-order-3/#e-sell-order-245)) |
| Selling Settings `allow_against_multiple_purchase_orders` | Duplicate customer order number warns only | ([E-SELL-ORDER-335](/kb/rules/e-sell-order-3/#e-sell-order-335)) |
| Selling Settings `maintain_same_sales_rate`, `maintain_same_rate_action`, `role_to_override_stop_action` | Holding the quoted rate | ([E-SELL-ORDER-342](/kb/rules/e-sell-order-3/#e-sell-order-342)) |
| Selling Settings `sales_update_frequency` | Project total refresh on each transaction | ([E-SELL-ORDER-356](/kb/rules/e-sell-order-3/#e-sell-order-356)) |
| Selling Settings `dont_reserve_sales_order_qty_on_sales_return` | Reserved quantity computation | ([E-SELL-ORDER-362](/kb/rules/e-sell-order-4/#e-sell-order-362)) |
| Selling Settings `enable_cutoff_date_on_bulk_delivery_note_creation` | Date prompt in bulk delivery | ([E-SELL-ORDER-384](/kb/rules/e-sell-order-4/#e-sell-order-384)), ([E-SELL-ORDER-220](/kb/rules/e-sell-order-2/#e-sell-order-220)) |
| Selling Settings `enable_proforma_invoice`, `default_proforma_print_format`, `proforma_email_template` | Proforma feature, print and mail | ([E-SELL-ORDER-249](/kb/rules/e-sell-order-3/#e-sell-order-249)), ([E-SELL-ORDER-262](/kb/rules/e-sell-order-3/#e-sell-order-262)), ([E-SELL-ORDER-265](/kb/rules/e-sell-order-3/#e-sell-order-265)), ([E-SELL-ORDER-290](/kb/rules/e-sell-order-3/#e-sell-order-290)) |
| Buying Settings `buying_price_list` | Rate of material request lines | ([E-SELL-ORDER-388](/kb/rules/e-sell-order-4/#e-sell-order-388)) |
| Manufacturing Settings `overproduction_percentage_for_sales_order` | Extra quantity offered for production | ([E-SELL-ORDER-428](/kb/rules/e-sell-order-4/#e-sell-order-428)) |

## Scheduled and background work

| Job | Behaviour | Rules |
|---|---|---|
| Daily quotation expiry | Submitted quotations past validity with no submitted order become Expired; opportunities recompute | ([E-SELL-ORDER-321](/kb/rules/e-sell-order-3/#e-sell-order-321)) |
| Auto Repeat copies | A quotation loses its validity date; order delivery dates are shifted | ([E-SELL-ORDER-309](/kb/rules/e-sell-order-3/#e-sell-order-309)), ([E-SELL-ORDER-370](/kb/rules/e-sell-order-4/#e-sell-order-370)) |

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `get_customer_group_details` | Copy group defaults and save | ([E-SELL-ORDER-016](/kb/rules/e-sell-order-1/#e-sell-order-016)), ([E-SELL-ORDER-279](/kb/rules/e-sell-order-3/#e-sell-order-279)) |
| `make_quotation`, `make_opportunity`, `make_payment_entry` (customer) | Unsaved drafts from a customer | ([E-SELL-ORDER-037](/kb/rules/e-sell-order-1/#e-sell-order-037) to [E-SELL-ORDER-040](/kb/rules/e-sell-order-1/#e-sell-order-040)), ([E-SELL-ORDER-280](/kb/rules/e-sell-order-3/#e-sell-order-280)), ([E-SELL-ORDER-287](/kb/rules/e-sell-order-3/#e-sell-order-287)) |
| `get_loyalty_programs` | Eligible programmes, no permission check of its own | ([E-SELL-ORDER-036](/kb/rules/e-sell-order-1/#e-sell-order-036)), ([E-SELL-ORDER-277](/kb/rules/e-sell-order-3/#e-sell-order-277)) |
| `get_customer_primary` | Contact and address search | ([E-SELL-ORDER-041](/kb/rules/e-sell-order-1/#e-sell-order-041)), ([E-SELL-ORDER-281](/kb/rules/e-sell-order-3/#e-sell-order-281)) |
| `send_emails` | Ask a credit controller for more credit | ([E-SELL-ORDER-050](/kb/rules/e-sell-order-1/#e-sell-order-050)) |
| `get_customer_overview` and overview helpers | Dashboard sections | ([E-SELL-ORDER-057](/kb/rules/e-sell-order-1/#e-sell-order-057)), ([E-SELL-ORDER-282](/kb/rules/e-sell-order-3/#e-sell-order-282)) |
| `get_customer_receivables`, `get_customer_transactions`, `get_customer_companies` | Dashboard data | ([E-SELL-ORDER-065](/kb/rules/e-sell-order-1/#e-sell-order-065)), ([E-SELL-ORDER-071](/kb/rules/e-sell-order-1/#e-sell-order-071)), ([E-SELL-ORDER-073](/kb/rules/e-sell-order-1/#e-sell-order-073)), ([E-SELL-ORDER-283](/kb/rules/e-sell-order-3/#e-sell-order-283) to [E-SELL-ORDER-285](/kb/rules/e-sell-order-3/#e-sell-order-285)) |
| `get_new_item_code` | Bundle parent search | ([E-SELL-ORDER-094](/kb/rules/e-sell-order-1/#e-sell-order-094)), ([E-SELL-ORDER-286](/kb/rules/e-sell-order-3/#e-sell-order-286)) |
| `get_sales_order_items`, `make_proforma_invoice`, `send_proforma_email` | Proforma dialog, creation and mail | ([E-SELL-ORDER-263](/kb/rules/e-sell-order-3/#e-sell-order-263)), ([E-SELL-ORDER-265](/kb/rules/e-sell-order-3/#e-sell-order-265)), ([E-SELL-ORDER-266](/kb/rules/e-sell-order-3/#e-sell-order-266)) |
| `declare_enquiry_lost` | Mark a quotation Lost | ([E-SELL-ORDER-305](/kb/rules/e-sell-order-3/#e-sell-order-305)) |
| `make_sales_order`, `make_sales_invoice` (quotation) | Conversion | ([E-SELL-ORDER-312](/kb/rules/e-sell-order-3/#e-sell-order-312) to [E-SELL-ORDER-320](/kb/rules/e-sell-order-3/#e-sell-order-320)) |
| `has_unreserved_stock`, `create_stock_reservation_entries`, `cancel_stock_reservation_entries`, `get_stock_reservation_status` | Reservation | ([E-SELL-ORDER-373](/kb/rules/e-sell-order-4/#e-sell-order-373)), ([E-SELL-ORDER-375](/kb/rules/e-sell-order-4/#e-sell-order-375)), ([E-SELL-ORDER-377](/kb/rules/e-sell-order-4/#e-sell-order-377)), ([E-SELL-ORDER-429](/kb/rules/e-sell-order-4/#e-sell-order-429)) |
| `get_delivery_schedule`, `create_delivery_schedule` | Schedule lines | ([E-SELL-ORDER-379](/kb/rules/e-sell-order-4/#e-sell-order-379) to [E-SELL-ORDER-381](/kb/rules/e-sell-order-4/#e-sell-order-381)) |
| `update_status`, `close_or_unclose_sales_orders` | Status changes | ([E-SELL-ORDER-418](/kb/rules/e-sell-order-4/#e-sell-order-418)), ([E-SELL-ORDER-359](/kb/rules/e-sell-order-3/#e-sell-order-359)), ([E-SELL-ORDER-385](/kb/rules/e-sell-order-4/#e-sell-order-385)) |
| `is_enable_cutoff_date_on_bulk_delivery_note_creation` | Reads the bulk delivery switch | ([E-SELL-ORDER-384](/kb/rules/e-sell-order-4/#e-sell-order-384)) |
| `make_delivery_note`, `make_sales_invoice`, `make_material_request`, `make_raw_material_request` | Fulfilment drafts and requests | ([E-SELL-ORDER-387](/kb/rules/e-sell-order-4/#e-sell-order-387)), ([E-SELL-ORDER-392](/kb/rules/e-sell-order-4/#e-sell-order-392)), ([E-SELL-ORDER-397](/kb/rules/e-sell-order-4/#e-sell-order-397)), ([E-SELL-ORDER-419](/kb/rules/e-sell-order-4/#e-sell-order-419)) |
| `make_purchase_order`, `make_inter_company_purchase_order`, `create_pick_list` | Procurement and picking | ([E-SELL-ORDER-409](/kb/rules/e-sell-order-4/#e-sell-order-409)), ([E-SELL-ORDER-420](/kb/rules/e-sell-order-4/#e-sell-order-420)), ([E-SELL-ORDER-421](/kb/rules/e-sell-order-4/#e-sell-order-421)) |
| `make_work_orders`, `make_production_plan`, `get_work_order_items` | Production | ([E-SELL-ORDER-416](/kb/rules/e-sell-order-4/#e-sell-order-416)), ([E-SELL-ORDER-417](/kb/rules/e-sell-order-4/#e-sell-order-417)), ([E-SELL-ORDER-428](/kb/rules/e-sell-order-4/#e-sell-order-428)) |
| `make_project`, `make_maintenance_schedule`, `make_maintenance_visit`, `make_subcontracting_inward_order` | Other drafts | ([E-SELL-ORDER-389](/kb/rules/e-sell-order-4/#e-sell-order-389)), ([E-SELL-ORDER-406](/kb/rules/e-sell-order-4/#e-sell-order-406)), ([E-SELL-ORDER-407](/kb/rules/e-sell-order-4/#e-sell-order-407)), ([E-SELL-ORDER-430](/kb/rules/e-sell-order-4/#e-sell-order-430)), ([E-SELL-ORDER-431](/kb/rules/e-sell-order-4/#e-sell-order-431)) |
| `get_events`, `get_potentially_billable_sales_orders` | Calendar and invoice search | ([E-SELL-ORDER-408](/kb/rules/e-sell-order-4/#e-sell-order-408)), ([E-SELL-ORDER-435](/kb/rules/e-sell-order-4/#e-sell-order-435)) |

## India-specific behaviour

No rule in this package is India specific, and none of the rules records GST or other statutory behaviour for these documents. Any India localisation that hooks into selling documents is described in the India packages.

## Reports

The package defines no report document type. It does provide report-like views.

| View | Question answered | Filters | Figures | Rules |
|---|---|---|---|---|
| Customer overview | Position, trend and pipeline of one customer | Company, period (four choices) | Net sales against prior year; monthly net sales and average; open quotations, order backlog, unpaid invoices | ([E-SELL-ORDER-056](/kb/rules/e-sell-order-1/#e-sell-order-056) to [E-SELL-ORDER-064](/kb/rules/e-sell-order-1/#e-sell-order-064)), ([E-SELL-ORDER-282](/kb/rules/e-sell-order-3/#e-sell-order-282)) |
| Receivables panel | What the customer owes | Company, today and 30 days earlier | Outstanding, overdue and change, days to pay, advances, credit, ageing buckets | ([E-SELL-ORDER-065](/kb/rules/e-sell-order-1/#e-sell-order-065) to [E-SELL-ORDER-070](/kb/rules/e-sell-order-1/#e-sell-order-070)), ([E-SELL-ORDER-283](/kb/rules/e-sell-order-3/#e-sell-order-283)) |
| Recent transactions | Latest invoices, orders and payments | Company, type, limit up to 100 | Amounts, status, outstanding | ([E-SELL-ORDER-071](/kb/rules/e-sell-order-1/#e-sell-order-071)), ([E-SELL-ORDER-072](/kb/rules/e-sell-order-1/#e-sell-order-072)), ([E-SELL-ORDER-284](/kb/rules/e-sell-order-3/#e-sell-order-284)) |
| Company list | Which companies dealt with the customer | None | Distinct companies of submitted records | ([E-SELL-ORDER-073](/kb/rules/e-sell-order-1/#e-sell-order-073)), ([E-SELL-ORDER-285](/kb/rules/e-sell-order-3/#e-sell-order-285)) |
| Customer form figures | Billing and unpaid by company | Customer | Fiscal year billing, unpaid or advance, loyalty points | ([E-SELL-ORDER-274](/kb/rules/e-sell-order-3/#e-sell-order-274)) |
| Indicators and calendar | State at a glance | List and calendar filters | Status colours and delivery dates | ([E-SELL-ORDER-219](/kb/rules/e-sell-order-2/#e-sell-order-219)), ([E-SELL-ORDER-221](/kb/rules/e-sell-order-2/#e-sell-order-221)), ([E-SELL-ORDER-235](/kb/rules/e-sell-order-2/#e-sell-order-235)), ([E-SELL-ORDER-239](/kb/rules/e-sell-order-2/#e-sell-order-239)), ([E-SELL-ORDER-248](/kb/rules/e-sell-order-3/#e-sell-order-248)), ([E-SELL-ORDER-291](/kb/rules/e-sell-order-3/#e-sell-order-291)), ([E-SELL-ORDER-369](/kb/rules/e-sell-order-4/#e-sell-order-369)), ([E-SELL-ORDER-408](/kb/rules/e-sell-order-4/#e-sell-order-408)) |

The browser form behaviour that supports these documents (menus, buttons, dialogs, defaults) is in ([E-SELL-ORDER-181](/kb/rules/e-sell-order-2/#e-sell-order-181) to [E-SELL-ORDER-248](/kb/rules/e-sell-order-3/#e-sell-order-248)). Portal lists, dashboards, links, print helpers and index definitions are in ([E-SELL-ORDER-276](/kb/rules/e-sell-order-3/#e-sell-order-276)), ([E-SELL-ORDER-308](/kb/rules/e-sell-order-3/#e-sell-order-308)), ([E-SELL-ORDER-310](/kb/rules/e-sell-order-3/#e-sell-order-310)), ([E-SELL-ORDER-311](/kb/rules/e-sell-order-3/#e-sell-order-311)), ([E-SELL-ORDER-383](/kb/rules/e-sell-order-4/#e-sell-order-383)), ([E-SELL-ORDER-436](/kb/rules/e-sell-order-4/#e-sell-order-436)), ([E-SELL-ORDER-437](/kb/rules/e-sell-order-4/#e-sell-order-437)). Flags prepared on load are in ([E-SELL-ORDER-002](/kb/rules/e-sell-order-1/#e-sell-order-002)), ([E-SELL-ORDER-324](/kb/rules/e-sell-order-3/#e-sell-order-324)), ([E-SELL-ORDER-434](/kb/rules/e-sell-order-4/#e-sell-order-434)). Shared helpers reused elsewhere are ([E-SELL-ORDER-278](/kb/rules/e-sell-order-3/#e-sell-order-278)), ([E-SELL-ORDER-322](/kb/rules/e-sell-order-3/#e-sell-order-322)), ([E-SELL-ORDER-415](/kb/rules/e-sell-order-4/#e-sell-order-415)). One helper has no known caller ([E-SELL-ORDER-343](/kb/rules/e-sell-order-3/#e-sell-order-343)).

## Porting notes

**Framework assumptions.** Document status moves from draft to submitted to cancelled, hooks run before and after each step, and mapped documents are unsaved drafts unless a rule says they are inserted ([E-SELL-ORDER-256](/kb/rules/e-sell-order-3/#e-sell-order-256)), ([E-SELL-ORDER-347](/kb/rules/e-sell-order-3/#e-sell-order-347)), ([E-SELL-ORDER-353](/kb/rules/e-sell-order-3/#e-sell-order-353)), ([E-SELL-ORDER-413](/kb/rules/e-sell-order-4/#e-sell-order-413)). Keep all submit and cancel effects in one transaction ([E-SELL-ORDER-082](/kb/rules/e-sell-order-1/#e-sell-order-082)), ([E-SELL-ORDER-347](/kb/rules/e-sell-order-3/#e-sell-order-347)).

**Concurrency hazards.** Customer name suffix allocation takes no lock ([E-SELL-ORDER-005](/kb/rules/e-sell-order-1/#e-sell-order-005)). The group change flag is request scoped ([E-SELL-ORDER-017](/kb/rules/e-sell-order-1/#e-sell-order-017)). Status changes use a modification time comparison; an explicit version number is safer ([E-SELL-ORDER-358](/kb/rules/e-sell-order-3/#e-sell-order-358)). Reserved quantity should be recomputed from sources rather than adjusted by deltas ([E-SELL-ORDER-362](/kb/rules/e-sell-order-4/#e-sell-order-362)). Lost status and reasons should be written atomically ([E-SELL-ORDER-305](/kb/rules/e-sell-order-3/#e-sell-order-305)). The inter company back reference needs both sides updated together ([E-SELL-ORDER-350](/kb/rules/e-sell-order-3/#e-sell-order-350)).

**Performance hot spots.** Credit exposure sums ledger, order and delivery data on every check ([E-SELL-ORDER-043](/kb/rules/e-sell-order-1/#e-sell-order-043) to [E-SELL-ORDER-047](/kb/rules/e-sell-order-1/#e-sell-order-047)). The overview runs the receivables report twice ([E-SELL-ORDER-283](/kb/rules/e-sell-order-3/#e-sell-order-283)). Collection days scans a year of invoices ([E-SELL-ORDER-067](/kb/rules/e-sell-order-1/#e-sell-order-067)).

**Fragile areas.** Expiry is not enforced on every route to an order ([E-SELL-ORDER-312](/kb/rules/e-sell-order-3/#e-sell-order-312)). Invoicing straight from a quotation does not track invoiced quantity ([E-SELL-ORDER-317](/kb/rules/e-sell-order-3/#e-sell-order-317)). Alternative grouping depends on row order ([E-SELL-ORDER-299](/kb/rules/e-sell-order-3/#e-sell-order-299)). Proforma quantities are not limited on the server ([E-SELL-ORDER-253](/kb/rules/e-sell-order-3/#e-sell-order-253)). Installation serial lists can carry over from a previous row ([E-SELL-ORDER-081](/kb/rules/e-sell-order-1/#e-sell-order-081)). Several actions check permission weakly or on a different object than one would expect ([E-SELL-ORDER-277](/kb/rules/e-sell-order-3/#e-sell-order-277)), ([E-SELL-ORDER-419](/kb/rules/e-sell-order-4/#e-sell-order-419)), ([E-SELL-ORDER-375](/kb/rules/e-sell-order-4/#e-sell-order-375)). The raw material and work order requests should be validated against the order on the server ([E-SELL-ORDER-416](/kb/rules/e-sell-order-4/#e-sell-order-416)). Purchase selection by item code can be ambiguous ([E-SELL-ORDER-409](/kb/rules/e-sell-order-4/#e-sell-order-409)). Delivery schedule dates and quantities are not validated beyond the total ([E-SELL-ORDER-380](/kb/rules/e-sell-order-4/#e-sell-order-380)). Never save the shaped order copy used to print a proforma ([E-SELL-ORDER-289](/kb/rules/e-sell-order-3/#e-sell-order-289)).

## Open questions

- Which measures the shared party service returns for each role ([E-SELL-ORDER-002](/kb/rules/e-sell-order-1/#e-sell-order-002)).
- What further prospect changes the Lead controller makes ([E-SELL-ORDER-028](/kb/rules/e-sell-order-1/#e-sell-order-028)).
- How ties among default contacts and addresses are broken ([E-SELL-ORDER-040](/kb/rules/e-sell-order-1/#e-sell-order-040)).
- The company restriction logic itself ([E-SELL-ORDER-275](/kb/rules/e-sell-order-3/#e-sell-order-275)).
- The Lead and Opportunity status tests in CRM ([E-SELL-ORDER-304](/kb/rules/e-sell-order-3/#e-sell-order-304)).
- External callers of the charge list and enquiry status helpers ([E-SELL-ORDER-308](/kb/rules/e-sell-order-3/#e-sell-order-308)), ([E-SELL-ORDER-343](/kb/rules/e-sell-order-3/#e-sell-order-343)).
- Whether a recurring quotation copy is validated after its date is cleared ([E-SELL-ORDER-309](/kb/rules/e-sell-order-3/#e-sell-order-309)).
- Behaviour of the PostgreSQL variant of the expiry statement ([E-SELL-ORDER-321](/kb/rules/e-sell-order-3/#e-sell-order-321)).
- The framework routine that computes the next schedule date ([E-SELL-ORDER-370](/kb/rules/e-sell-order-4/#e-sell-order-370)).
- Pick List and bulk creation callers of the order mappers belong to those documents ([E-SELL-ORDER-405](/kb/rules/e-sell-order-4/#e-sell-order-405)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-sell-order-1/) | E-SELL-ORDER-001 to E-SELL-ORDER-120 |
| [Part 2](/kb/rules/e-sell-order-2/) | E-SELL-ORDER-121 to E-SELL-ORDER-240 |
| [Part 3](/kb/rules/e-sell-order-3/) | E-SELL-ORDER-241 to E-SELL-ORDER-360 |
| [Part 4](/kb/rules/e-sell-order-4/) | E-SELL-ORDER-361 to E-SELL-ORDER-437 |
