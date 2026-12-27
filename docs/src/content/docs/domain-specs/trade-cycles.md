---
title: "Trade cycles: order documents, fulfilment, billing status and returns"
description: "Quotations, sales and purchase orders, supplier sourcing, fulfilment and billing progress, limits, returns, drop shipment, holds and credit checks."
sidebar:
  order: 40
---

&lt;!-- parts:start -->
:::note[This specification has 3 parts]
1. [Trade cycles: order documents, fulfilment, billing status and returns](/domain-specs/trade-cycles/): 105 requirements, TRD-R-001 to TRD-R-100
2. [Trade cycles: order documents, fulfilment, billing status and returns (part 2)](/domain-specs/trade-cycles-2/): 51 requirements, TRD-R-101 to TRD-R-151
3. [Trade cycles (part 3: further requirements for buying, selling, returns and status tracking controllers)](/domain-specs/trade-cycles-3/): 136 requirements, TRD-R-201 to TRD-R-336

Later parts were written after this page. Where this page says a topic is not specified, check the later parts first.
:::
&lt;!-- parts:end -->

## 1. Scope

This page specifies the order-level documents of order to cash and procure to pay: what they are, how their status is derived, how quantities and amounts are tracked between them, which limits refuse an action, how returns are built and checked, and how drop shipment works. Invoices, payments and their accounting are specified in the finance core (the documents under workflows); this page only states what an invoice does to the quantities and status of an order, delivery or receipt. Stock ledger posting and valuation belong to the inventory pages; this page states when an order-level action asks for a posting and what quantity it asks for.

The specification has two parts. Requirement ids are unique across them.

| Part | File | Covers | Requirement ids |
|---|---|---|---|
| 1 (this page) | trade-cycles.md | Quotations, orders, sourcing, fulfilment, billing status, limits, returns, drop shipment, holds and credit | TRD-R-001 onwards |
| 2 | trade-cycles-2.md | Item prices, pricing rules, promotions, coupons, loyalty, shipping charges, tax templates and tax rules, tax withholding | TRD-R-101 onwards |

How to read the citations: ids in round brackets are rule records in the knowledge base. All five rule packages behind this page have been re-read line by line against the code. The tag [India] marks an India-specific item. "Architecture-neutral requirement" marks an ordering, atomicity or concurrency property.

Not covered here: customer and supplier master maintenance except holds, credit limits and the checks an order makes on them; serial and batch allocation and valuation; budget checking; payment schedules, advances and journals; manufacturing, subcontracting production, projects and maintenance beyond the point where an order creates their documents; selling and buying reports except where a rule changes a document; browser-only form behaviour.

## 2. Concepts and records

A "row" is one item line of a document. "Stock unit" is the unit in which an item's stock is kept; a row may be entered in another unit and carries a conversion factor to the stock unit. "Submitted" means the document is final and counted by other documents; a draft is not counted unless a requirement says so.

| Record | What it represents | Key data | ERPNext name |
|---|---|---|---|
| Sales quotation | An offer to a customer or prospective customer | party type and party, transaction date, validity date, order type, rows, lost reasons | Quotation; fields quotation_to, party_name, valid_till, order_type |
| Sales order | A confirmed customer demand | customer, delivery dates, customer purchase order number and date, rows, sales team, progress percentages | Sales Order; fields delivery_date, po_no, po_date, per_delivered, per_billed, per_picked, skip_delivery_note |
| Delivery schedule line | One dated part of an order row | item, quantity, unit, date, warehouse, order row | Delivery Schedule Item |
| Proforma invoice | A non-accounting request for payment against an order | order, basis (quantity or amount), rows, attached file | Proforma Invoice; fields based_on, proforma_pdf |
| Delivery note | Goods shipped to a customer | rows linked to order rows, billing and return progress | Delivery Note |
| Installation record | Installation of delivered items | rows linked to delivery rows, serial numbers | Installation Note |
| Product bundle | A sales item that is shipped as its components | parent item, component quantities | Product Bundle; packed rows are Packed Item |
| Request for quotation | A request to several suppliers | supplier rows with send and reply state, item rows | Request for Quotation |
| Supplier quotation | A supplier offer | supplier, validity date, rows with ordered quantity | Supplier Quotation |
| Purchase order | A confirmed demand on a supplier | supplier, schedule dates, rows, received and billed progress | Purchase Order; fields schedule_date, per_received, per_billed |
| Goods receipt | Goods received, split into accepted and rejected | received, accepted and rejected quantity, warehouses | Purchase Receipt; fields received_qty, qty, rejected_qty |
| Return | A negative copy of a delivery, receipt or stock-moving invoice | link to the original, negative quantities | field is_return, return_against |
| Blanket agreement | A long-term quantity and rate agreement | party, items, quantity, rate, ordered quantity | Blanket Order |
| Supplier scorecard | A periodic supplier rating that can restrict buying | criteria, periods, standings, score | Supplier Scorecard, Standing, Period, Criteria, Variable |
| Customer credit limit | Exposure ceiling per company | limit, bypass at order, overdue threshold | Customer Credit Limit |
| Party item restriction | Items a party may trade | party or party group, basis, value | Party Specific Item |

~~~mermaid
flowchart LR
  Q[Sales quotation] --> SO[Sales order]
  Q --> SI[Sales invoice]
  SO --> DN[Delivery note]
  SO --> SI
  SO --> PF[Proforma invoice]
  SO --> PO[Purchase order]
  SO --> MR[Material request]
  DN --> IN[Installation record]
  DN --> SI
  DN --> DNR[Delivery return]
  MR --> RFQ[Request for quotation]
  RFQ --> SQ[Supplier quotation]
  SQ --> PO
  MR --> PO
  PO --> PR[Goods receipt]
  PO --> PI[Purchase invoice]
  PR --> PI
  PR --> PRR[Receipt return]
~~~

## 3. Lifecycles

Every document moves Draft, Submitted, Cancelled. On top of that each carries a business status that the system derives from progress; users request only the states named below. Status is derived from a priority list: the first matching condition from the top wins ([E-CTL-TRADE-233](/kb/rules/e-ctl-trade-2/#e-ctl-trade-233), [E-CTL-TRADE-234](/kb/rules/e-ctl-trade-2/#e-ctl-trade-234)).

### 3.1 Sales quotation

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> Open: submit
  Open --> PartiallyOrdered: some quantity ordered
  Open --> Ordered: all quantity ordered
  PartiallyOrdered --> Ordered
  Open --> Lost: mark lost
  Open --> Expired: daily job
  Open --> Cancelled
  Draft --> [*]
~~~

| Transition | Trigger | Checks | Effects |
|---|---|---|---|
| Draft to Open | Submit | Approval authority on the company total ([E-SELL-ORDER-306](/kb/rules/e-sell-order-3/#e-sell-order-306)) | Linked opportunities and lead updated |
| Open to Partially Ordered or Ordered | Order submitted against it | Alternative groups reduced first ([E-SELL-ORDER-302](/kb/rules/e-sell-order-3/#e-sell-order-302)) | Status recomputed ([E-CTL-TRADE-237](/kb/rules/e-ctl-trade-2/#e-ctl-trade-237), [E-SELL-ORDER-301](/kb/rules/e-sell-order-3/#e-sell-order-301)) |
| Open to Lost | User with write permission | Nothing ordered; at least one listed reason ([E-SELL-ORDER-305](/kb/rules/e-sell-order-3/#e-sell-order-305)) | Reasons stored; opportunity and lead updated |
| Open to Expired | Daily job | Validity date before today, not Lost or Expired, no submitted order row ([E-SELL-ORDER-321](/kb/rules/e-sell-order-3/#e-sell-order-321)) | Status written directly |
| to Cancelled | Cancel | None stated here | Lost reasons removed; sources reopened ([E-SELL-ORDER-307](/kb/rules/e-sell-order-3/#e-sell-order-307)) |

### 3.2 Sales order

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> ToDeliverAndBill: submit
  ToDeliverAndBill --> ToDeliver: fully billed
  ToDeliverAndBill --> ToBill: fully delivered
  ToDeliver --> Completed
  ToBill --> Completed
  ToDeliverAndBill --> OnHold: hold
  OnHold --> ToDeliverAndBill: reopen
  ToDeliverAndBill --> Closed: close
  Closed --> ToDeliverAndBill: reopen
  ToDeliverAndBill --> Cancelled
~~~

| Priority | Status | Condition ([E-CTL-TRADE-239](/kb/rules/e-ctl-trade-2/#e-ctl-trade-239)) |
|---|---|---|
| 1 | On Hold | Stored status is On Hold |
| 2 | Closed | Stored status is Closed and the order is not cancelled |
| 3 | Cancelled | Order cancelled |
| 4 | Draft | Not submitted |
| 5 | Completed | Delivery complete and billing complete |
| 6 | To Pay | Advance payment requested |
| 7 | To Deliver | Billing complete, delivery not |
| 8 | To Bill | Delivery complete, billing not |
| 9 | To Deliver and Bill | Neither complete |

Delivery is complete at a delivered percentage of at least 100 or when the order skips delivery. Billing is complete at a billed percentage of at least 100 ([E-CTL-TRADE-239](/kb/rules/e-ctl-trade-2/#e-ctl-trade-239)).

### 3.3 Purchase order

~~~mermaid
stateDiagram-v2
  [*] --> Draft
  Draft --> ToReceiveAndBill: submit
  ToReceiveAndBill --> ToBill: fully received
  ToReceiveAndBill --> ToReceive: billed exactly 100
  ToBill --> Completed
  ToReceive --> Completed
  ToReceiveAndBill --> OnHold: hold
  OnHold --> ToReceiveAndBill: resume
  ToReceiveAndBill --> Closed: close
  Closed --> ToReceiveAndBill: reopen
  ToReceiveAndBill --> Delivered: drop shipment confirmed
  ToReceiveAndBill --> Cancelled
~~~

| Priority | Status | Condition; a requested state, when given, is applied first ([E-CTL-TRADE-240](/kb/rules/e-ctl-trade-2/#e-ctl-trade-240), [E-BUY-027](/kb/rules/e-buy-1/#e-buy-027)) |
|---|---|---|
| 1 | Closed | Stored status Closed and not cancelled |
| 2 | On Hold | Stored status On Hold |
| 3 | Cancelled | Order cancelled |
| 4 | Delivered | Stored status Delivered |
| 5 | Completed | Received at least 100 and billed exactly 100 |
| 6 | To Pay | Advance payment initiated |
| 7 | To Receive and Bill | Received below 100 and billed below 100 |
| 8 | To Receive | Received below 100 and billed exactly 100 |
| 9 | To Bill | Received at least 100 and billed below 100 |
| 10 | Draft | Nothing above matched, which includes billing above 100 without an initiated advance |

### 3.4 Delivery note, goods receipt, supplier quotation, material request

| Document | Status in priority order | Rules |
|---|---|---|
| Delivery note | Closed; Cancelled; Return (return with nothing billed); Return Issued (exactly 100 returned); Completed (exactly 100 billed); Partially Billed (between 0 and 100); To Bill (0); else Draft | [E-CTL-TRADE-241](/kb/rules/e-ctl-trade-2/#e-ctl-trade-241) |
| Goods receipt | Closed; Cancelled; Completed (billed at least 100, or zero total, not a return and not 100 returned); Return Issued (exactly 100 returned); Return (unbilled return); Partly Billed; To Bill; else Draft | [E-CTL-TRADE-242](/kb/rules/e-ctl-trade-3/#e-ctl-trade-242) |
| Supplier quotation | Cancelled; Ordered; Partially Ordered; Stopped; Expired (submitted, validity date before today); Submitted; Draft | [E-CTL-TRADE-238](/kb/rules/e-ctl-trade-2/#e-ctl-trade-238), [E-BUY-319](/kb/rules/e-buy-3/#e-buy-319) |
| Request for quotation | Draft; Submitted; Cancelled. Each supplier row separately has reply state Pending or Received | [E-BUY-226](/kb/rules/e-buy-2/#e-buy-226), [E-BUY-230](/kb/rules/e-buy-2/#e-buy-230), [E-BUY-240](/kb/rules/e-buy-2/#e-buy-240) |
| Material request | Partial ordering and receipt states are tested before completion; Cancelled outranks Stopped | [E-CTL-TRADE-243](/kb/rules/e-ctl-trade-3/#e-ctl-trade-243) |

### 3.5 Proforma invoice and installation record

| Document | Lifecycle | Rules |
|---|---|---|
| Proforma invoice | Draft; Issued on submission with a generated file; Cancelled, file kept. It cannot be amended | [E-SELL-ORDER-254](/kb/rules/e-sell-order-3/#e-sell-order-254), [E-SELL-ORDER-256](/kb/rules/e-sell-order-3/#e-sell-order-256) |
| Installation record | Draft on save; Submitted or Cancelled, each writing installed quantity back to delivery rows | [E-SELL-ORDER-082](/kb/rules/e-sell-order-1/#e-sell-order-082) |

## 4. Requirements

### 4.1 Rules shared by all order documents

### TRD-R-001 Status is derived, not typed
The system must derive each order document's business status from a priority list of conditions, take the first match, and keep the current value when nothing matches. It must add a history comment when the derived status changes (not for Cancelled, Partially Ordered, Ordered, Issued or Transferred) and persist the change only when the caller asks for persistence. A new amendment must start as Draft and a discarded draft must become Cancelled. A status outside the allowed list must be refused on documents that validate a list. ([E-CTL-TRADE-231](/kb/rules/e-ctl-trade-2/#e-ctl-trade-231), [E-CTL-TRADE-232](/kb/rules/e-ctl-trade-2/#e-ctl-trade-232), [E-CTL-TRADE-233](/kb/rules/e-ctl-trade-2/#e-ctl-trade-233), [E-CTL-TRADE-234](/kb/rules/e-ctl-trade-2/#e-ctl-trade-234))

### TRD-R-002 Progress percentage between linked documents
When a document is submitted or cancelled, the system must recompute the achieved quantity or amount on every referenced row from all submitted linked rows (including the current document on submission, excluding it otherwise), then the header percentage, then the header status. Rows without a link are ignored.

Calculation: percentage = sum over target rows of min(abs(actual), abs(reference)), divided by sum of abs(reference), times 100, rounded to 6 places with ties to even. It is 0 when the reference total is not positive. A value of at least 99.999999 becomes 100. The keyword is "Not" below 0.001, "Fully" from 99.999999 and "Partly" between. Over-fulfilment of one row therefore never offsets another. There is no filter on child row status. ([E-CTL-TRADE-248](/kb/rules/e-ctl-trade-3/#e-ctl-trade-248), [E-CTL-TRADE-251](/kb/rules/e-ctl-trade-3/#e-ctl-trade-251), [E-CTL-TRADE-259](/kb/rules/e-ctl-trade-3/#e-ctl-trade-259), [E-CTL-TRADE-260](/kb/rules/e-ctl-trade-3/#e-ctl-trade-260), [E-CTL-TRADE-261](/kb/rules/e-ctl-trade-3/#e-ctl-trade-261), [E-CTL-TRADE-262](/kb/rules/e-ctl-trade-3/#e-ctl-trade-262), [E-CTL-TRADE-263](/kb/rules/e-ctl-trade-3/#e-ctl-trade-263), [E-CTL-TRADE-264](/kb/rules/e-ctl-trade-3/#e-ctl-trade-264))

Architecture-neutral requirement: row aggregates, header percentages, status, blanket agreement totals and then limit validation must run in that order inside one transaction, so that a refused limit leaves nothing changed. ([E-CTL-TRADE-248](/kb/rules/e-ctl-trade-3/#e-ctl-trade-248))

### TRD-R-003 Billing progress against zero-value documents
When a delivery note, receipt or order has a zero base net total, billed progress must be computed from quantity: the smaller of total original quantity and total submitted billed quantity, divided by original quantity, rounded to 2 places, times 100 (0 when the original quantity is zero). It is refreshed on submission and cancellation of invoices that are not returns, for the delivery note or receipt first and then the order. ([E-CTL-TRADE-265](/kb/rules/e-ctl-trade-3/#e-ctl-trade-265))

### TRD-R-004 Sign of quantities and rates
Outside returns every row quantity must be zero or positive; on returns zero or negative. A negative rate must be refused on sales orders, sales invoices, delivery notes and buying documents unless the selling or buying setting that allows negative rates is on, independently of the quantity sign. ([E-CTL-TRADE-249](/kb/rules/e-ctl-trade-3/#e-ctl-trade-249), [E-CTL-TRADE-250](/kb/rules/e-ctl-trade-3/#e-ctl-trade-250), [E-BUY-056](/kb/rules/e-buy-1/#e-buy-056))

### TRD-R-005 Item eligibility and warehouses
On validation the system must refuse: a selling row whose item is not marked for sale; and on buying documents, a missing item master (a row with no item code counts as missing), an item past its end-of-life date (on or before today's date, not the document date) or disabled, a row whose item is not marked for purchase (or for subcontracting on the old subcontracting flow; material requests are not checked) and a stock row with a quantity and no warehouse unless the supplier delivers it. ([E-CTL-TRADE-090](/kb/rules/e-ctl-trade-1/#e-ctl-trade-090), [E-CTL-TRADE-210](/kb/rules/e-ctl-trade-2/#e-ctl-trade-210), [E-CTL-TRADE-386](/kb/rules/e-ctl-trade-4/#e-ctl-trade-386), [E-BUY-014](/kb/rules/e-buy-1/#e-buy-014), [E-BUY-015](/kb/rules/e-buy-1/#e-buy-015), [E-BUY-016](/kb/rules/e-buy-1/#e-buy-016))

### TRD-R-006 Units, conversion and whole quantities
Each row must have a usable unit and a non-zero conversion factor where it has an item (a selling row carrying a stock quantity needs the factor even without an item). Stock quantity = quantity x conversion factor, rounded to the stock quantity precision only when editing stock quantities is enabled for that side (buying rows also round for whole-number stock units). Units must be enabled; a quantity in a whole-number unit must have no fraction after rounding. When unit restriction is on, only the stock unit and units with a positive conversion on the item (or its variant template) may be used. ([E-CTL-TRADE-020](/kb/rules/e-ctl-trade-1/#e-ctl-trade-020), [E-CTL-TRADE-055](/kb/rules/e-ctl-trade-1/#e-ctl-trade-055), [E-CTL-TRADE-182](/kb/rules/e-ctl-trade-2/#e-ctl-trade-182), [E-CTL-TRADE-381](/kb/rules/e-ctl-trade-4/#e-ctl-trade-381), [E-BUY-028](/kb/rules/e-buy-1/#e-buy-028), [E-BUY-033](/kb/rules/e-buy-1/#e-buy-033), [E-BUY-315](/kb/rules/e-buy-3/#e-buy-315))

### TRD-R-007 Duplicate rows
Unless the side allows repeated items, the system must refuse repeated rows. Selling compares item, description and warehouse plus order, delivery and batch links for stock items, and item and description plus links for non-stock items (point-of-sale, consolidated and debit-note invoices are exempt). Buying compares item together with receipt, order, material request and supplier quotation references; warehouse alone does not make rows distinct. ([E-CTL-TRADE-207](/kb/rules/e-ctl-trade-2/#e-ctl-trade-207), [E-CTL-TRADE-208](/kb/rules/e-ctl-trade-2/#e-ctl-trade-208), [E-CTL-TRADE-385](/kb/rules/e-ctl-trade-4/#e-ctl-trade-385), [E-BUY-017](/kb/rules/e-buy-1/#e-buy-017))

### TRD-R-008 Zero-quantity rows
Quotations, sales orders, purchase orders, supplier quotations and requests for quotation may accept rows with no quantity only when the matching setting is on; such a document is marked as having unit-price rows. With the setting off, a mark already stored on a sales order or purchase order is kept and its zero-quantity rows are still accepted. A zero-quantity unit-price row is taken only once into any one target document, without looking at what earlier documents took, so it can be mapped again (an order can invoice such a row any number of times). ([E-SELL-ORDER-300](/kb/rules/e-sell-order-3/#e-sell-order-300), [E-SELL-ORDER-333](/kb/rules/e-sell-order-3/#e-sell-order-333), [E-BUY-024](/kb/rules/e-buy-1/#e-buy-024), [E-BUY-222](/kb/rules/e-buy-2/#e-buy-222), [E-BUY-313](/kb/rules/e-buy-3/#e-buy-313), [E-SELL-ORDER-314](/kb/rules/e-sell-order-3/#e-sell-order-314), [E-SELL-ORDER-397](/kb/rules/e-sell-order-4/#e-sell-order-397))

### TRD-R-009 Terms, address and recurrence checks
A selected terms template must be enabled and marked for the side in use. A recurrence start date must not be after its end date. Selected addresses are rendered into the document. ([E-CTL-TRADE-380](/kb/rules/e-ctl-trade-4/#e-ctl-trade-380), [E-CTL-TRADE-382](/kb/rules/e-ctl-trade-4/#e-ctl-trade-382), [E-CTL-TRADE-206](/kb/rules/e-ctl-trade-2/#e-ctl-trade-206), [E-CTL-TRADE-032](/kb/rules/e-ctl-trade-1/#e-ctl-trade-032))

### TRD-R-339 Value and quantity measures in header analyses
In sales and purchase analyses that read document headers, the value measure must be the company-currency net total, counted once per document. The quantity measure must be the stock quantity of the item rows: each row is counted with the party, group, territory or order type and period date of its document, and the rows are summed per period. ([E-SELL-REST-176](/kb/rules/e-sell-rest-2/#e-sell-rest-176), [E-SELL-REST-250](/kb/rules/e-sell-rest-3/#e-sell-rest-250))

### 4.2 Sales quotations

### TRD-R-010 Validity date
A new quotation without a validity date must get transaction date plus the configured number of days when that number is positive. A validity date earlier than the transaction date must be refused; the same day is allowed; an empty date is not checked and never expires. A later save must not refill a cleared date. ([E-SELL-ORDER-296](/kb/rules/e-sell-order-3/#e-sell-order-296), [E-SELL-ORDER-297](/kb/rules/e-sell-order-3/#e-sell-order-297), [E-SELL-ORDER-312](/kb/rules/e-sell-order-3/#e-sell-order-312))

### TRD-R-011 Quotation validation
A new quotation (not an amendment) to a disabled lead must be refused. Customer name must be rewritten from the party on each validation. A coupon must be checked against the customer behind the party; a lead or prospect with no customer has none. Product bundles must have their component rows built. ([E-SELL-ORDER-293](/kb/rules/e-sell-order-3/#e-sell-order-293), [E-SELL-ORDER-294](/kb/rules/e-sell-order-3/#e-sell-order-294), [E-SELL-ORDER-298](/kb/rules/e-sell-order-3/#e-sell-order-298), [E-SELL-ORDER-303](/kb/rules/e-sell-order-3/#e-sell-order-303))

- The coupon check must refuse a coupon that is not yet valid, has expired or has reached its maximum use, and a gift card of another customer or one quoted to a party with no customer. A quotation never counts a use. ([E-SELL-ORDER-294](/kb/rules/e-sell-order-3/#e-sell-order-294))

### TRD-R-012 Alternative rows
A row may be offered as an alternative to the non-alternative row that heads the unbroken run of alternative rows it belongs to. On conversion, rows outside groups are always taken; when rows are selected, group rows (main row or alternative) are taken only if selected, and with no selection every non-alternative row is taken. For status, each group is reduced to the rows that appear on a submitted order with the same item, or to the main row when none do. An alternative row that does not directly continue a group starts a set of its own, of which the first row is kept when none was ordered. ([E-SELL-ORDER-299](/kb/rules/e-sell-order-3/#e-sell-order-299), [E-SELL-ORDER-302](/kb/rules/e-sell-order-3/#e-sell-order-302), [E-SELL-ORDER-314](/kb/rules/e-sell-order-3/#e-sell-order-314))

### TRD-R-013 Ordered state of a quotation
A submitted quotation is Open while nothing is ordered (a Lost one stays Lost), Partially Ordered when something is ordered and any relevant row has ordered stock quantity below its stock quantity or none, and Ordered when every relevant row is covered. Ordering more than quoted counts as Ordered and is allowed with a warning only. Submitting or cancelling an order must update these quantities and the quotation status, and refuse when a referenced quotation is cancelled. Removing order rows must recompute them. ([E-CTL-TRADE-237](/kb/rules/e-ctl-trade-2/#e-ctl-trade-237), [E-SELL-ORDER-301](/kb/rules/e-sell-order-3/#e-sell-order-301), [E-SELL-ORDER-323](/kb/rules/e-sell-order-3/#e-sell-order-323), [E-SELL-ORDER-344](/kb/rules/e-sell-order-3/#e-sell-order-344), [E-SELL-ORDER-345](/kb/rules/e-sell-order-3/#e-sell-order-345), [E-CTL-TRADE-258](/kb/rules/e-ctl-trade-3/#e-ctl-trade-258))

- A zero-quantity unit-price row that was never ordered keeps the quotation Partially Ordered. ([E-SELL-ORDER-301](/kb/rules/e-sell-order-3/#e-sell-order-301))
- Order submission must set the linked opportunities to Converted and cancellation must return them to Quotation. ([E-SELL-ORDER-344](/kb/rules/e-sell-order-3/#e-sell-order-344))

### TRD-R-014 Lost and expired quotations
The system must let a user with write permission mark a submitted quotation Lost only while nothing is ordered, with at least one reason from the reason list, and optionally competitors and a note. A daily job must expire submitted quotations whose validity date has passed, except those already Lost or Expired or pointed to by a submitted sales order row. ([E-SELL-ORDER-305](/kb/rules/e-sell-order-3/#e-sell-order-305), [E-SELL-ORDER-321](/kb/rules/e-sell-order-3/#e-sell-order-321))

- The expiry job must also recompute the status of the affected opportunities. ([E-SELL-ORDER-321](/kb/rules/e-sell-order-3/#e-sell-order-321))
- Marking Lost must check, in this order, write permission, that the quotation is submitted, that nothing is ordered and that a reason is given; a reason not in the reason list is refused. The status, detailed reason, reasons and competitors are stored, the opportunities and lead updated, and a refusal at any point must leave nothing stored. ([E-SELL-ORDER-442](/kb/rules/e-sell-order-4/#e-sell-order-442), [E-SELL-ORDER-305](/kb/rules/e-sell-order-3/#e-sell-order-305))

### TRD-R-015 Convert a quotation into a sales order
The system must create an unsaved order from a submitted quotation with, per row, the stock quantity not yet ordered (never below zero) converted back to the entry unit, counting quantities already on the unsaved target. It must refuse an expired quotation (validity date before today or before the quotation date; the last valid day is accepted) unless the setting allows it. It copies the customer, sales team (from the customer when the order has none), referral partner (which becomes the sales partner, with that partner's commission rate) and blanket agreement links, and does not copy the payment terms template. When payment terms are fetched automatically (Accounts Settings), the mapped order builds its payment schedule at once. Nothing is reserved until the order is submitted. ([E-SELL-ORDER-312](/kb/rules/e-sell-order-3/#e-sell-order-312), [E-SELL-ORDER-313](/kb/rules/e-sell-order-3/#e-sell-order-313), [E-SELL-ORDER-314](/kb/rules/e-sell-order-3/#e-sell-order-314), [E-SELL-ORDER-315](/kb/rules/e-sell-order-3/#e-sell-order-315), [E-SELL-ORDER-316](/kb/rules/e-sell-order-3/#e-sell-order-316))

- Only rows with unordered quantity are taken, plus zero-quantity unit-price rows not already on the target. Taxes are copied from the quotation and taxes and totals are recalculated on the unsaved order. ([E-SELL-ORDER-313](/kb/rules/e-sell-order-3/#e-sell-order-313), [E-SELL-ORDER-314](/kb/rules/e-sell-order-3/#e-sell-order-314), [E-SELL-ORDER-315](/kb/rules/e-sell-order-3/#e-sell-order-315))

### TRD-R-016 Customer creation during conversion
When the quotation party is a lead or prospect without a customer, conversion must create the customer and report missing mandatory fields. ([E-SELL-ORDER-318](/kb/rules/e-sell-order-3/#e-sell-order-318), [E-SELL-ORDER-319](/kb/rules/e-sell-order-3/#e-sell-order-319), [E-SELL-ORDER-320](/kb/rules/e-sell-order-3/#e-sell-order-320))

### TRD-R-017 Invoice directly from a quotation
A submitted quotation that is not Lost and not expired (unless the setting of TRD-R-015 allows expired ones) may be turned into an unsaved sales invoice with all non-alternative rows at full quoted quantity. Already ordered or invoiced quantities are not subtracted (see section 10). ([E-SELL-ORDER-312](/kb/rules/e-sell-order-3/#e-sell-order-312), [E-SELL-ORDER-317](/kb/rules/e-sell-order-3/#e-sell-order-317))

- Alternative rows cannot be invoiced by this route, even by selecting them. ([E-SELL-ORDER-317](/kb/rules/e-sell-order-3/#e-sell-order-317))

### TRD-R-338 Period of the lost quotations report
The period of the lost quotations report must follow the calendar, not the fiscal year. This Week, Month, Quarter or Year covers the whole current one, including days after today; Last Week, Month, Quarter or Year covers the whole previous one. Last 6 months runs from the start of the quarter containing the day 6 months ago to the end of the quarter containing the day 3 months ago, so it excludes the current quarter. A value outside these gives no range and no report. ([E-SELL-REST-249](/kb/rules/e-sell-rest-3/#e-sell-rest-249))

### 4.3 Sales orders

### TRD-R-018 Order dates
For an order of type Sales that ships goods, the header delivery date is set to the latest row date, rows without a date inherit it, no row date may precede the order date (same day allowed), and an order with no delivery date is refused. When a customer purchase order date is given and delivery is not skipped, no expected delivery date may precede it. Both checks also run on changes after submission. ([E-SELL-ORDER-334](/kb/rules/e-sell-order-3/#e-sell-order-334), [E-SELL-ORDER-339](/kb/rules/e-sell-order-3/#e-sell-order-339), [E-SELL-ORDER-378](/kb/rules/e-sell-order-4/#e-sell-order-378))

### TRD-R-019 Customer purchase order number
The system must refuse, or only warn when several orders per customer purchase order are allowed, a second draft or submitted order of the same customer with the same purchase order number. Orders that skip delivery are not checked and cancelled orders are ignored. ([E-SELL-ORDER-335](/kb/rules/e-sell-order-3/#e-sell-order-335))

### TRD-R-020 Order validation
An order must refuse: a header project of another customer; a stock row (or bundle with a stock component) without source warehouse unless the supplier ships it; a drop-ship row without a supplier; fractional quantities in whole-number units. A row taken from a quotation must keep company, item, unit and conversion factor. A mismatch of order type with the quotation warns. ([E-SELL-ORDER-328](/kb/rules/e-sell-order-3/#e-sell-order-328), [E-SELL-ORDER-337](/kb/rules/e-sell-order-3/#e-sell-order-337), [E-SELL-ORDER-338](/kb/rules/e-sell-order-3/#e-sell-order-338), [E-SELL-ORDER-340](/kb/rules/e-sell-order-3/#e-sell-order-340), [E-SELL-ORDER-341](/kb/rules/e-sell-order-3/#e-sell-order-341), [E-SELL-ORDER-346](/kb/rules/e-sell-order-3/#e-sell-order-346))

### TRD-R-021 Rate consistency with the source document
When the same-rate setting is on, a row whose rate differs from its quotation row by at least 0.01 must be refused when the action is Stop and the user lacks the override role (with the role it passes silently), and warned about when the action is not Stop. With the lock on, downstream documents (purchase order from supplier quotation, receipt from order, purchase invoice from order or receipt, sales order from quotation, delivery from order or invoice, sales invoice from order or delivery) must copy the saved rate, list rate, discounts and margin from the first linked source and bypass pricing rules; returns and internal parties are exempt. On the buying side a purchase order that differs from the supplier quotation by at least 0.01 follows the same Stop or Warn action. ([E-SELL-ORDER-342](/kb/rules/e-sell-order-3/#e-sell-order-342), [E-CTL-TRADE-479](/kb/rules/e-ctl-trade-4/#e-ctl-trade-479), [E-BUY-035](/kb/rules/e-buy-1/#e-buy-035))

### TRD-R-022 Price floor and discount cap
Item maximum discount must be enforced on selling rows outside returns and debit notes, both as a percentage and, with a margin, as an amount; equality passes. When selling price validation is on, the net rate must not be below the last purchase rate converted to the selling unit, nor, for stock items and fixed bundles, below the valuation or incoming cost (quotations and orders use valuation rate, other documents incoming cost). Free rows, returns, debit notes and internal transfers are excluded (the cost floor also excludes internal customers). The checks repeat when items of a submitted order are changed. ([E-CTL-TRADE-181](/kb/rules/e-ctl-trade-2/#e-ctl-trade-181), [E-CTL-TRADE-183](/kb/rules/e-ctl-trade-2/#e-ctl-trade-183), [E-CTL-TRADE-184](/kb/rules/e-ctl-trade-2/#e-ctl-trade-184))

### TRD-R-023 Country restriction on the price list
If the price list is restricted to countries, the billing address country must be one of them (returns and documents without a billing address are not checked). ([E-CTL-TRADE-167](/kb/rules/e-ctl-trade-2/#e-ctl-trade-167))

### TRD-R-024 Submitting a sales order
Submission must, atomically and in this order, update quotation ordered quantities, check the customer credit limit, update reserved quantity, remove orphan delivery schedule lines, check approval authority, update projects, quotation status and blanket agreements, link an inter-company purchase order, count a coupon use and reserve stock when requested. A refusal at any step must roll the whole submission back. Architecture-neutral requirement. ([E-SELL-ORDER-347](/kb/rules/e-sell-order-3/#e-sell-order-347), [E-SELL-ORDER-348](/kb/rules/e-sell-order-3/#e-sell-order-348), [E-SELL-ORDER-350](/kb/rules/e-sell-order-3/#e-sell-order-350), [E-SELL-ORDER-351](/kb/rules/e-sell-order-3/#e-sell-order-351))

- The order's customer must pass the inter-company party check. On cancellation the link on a cancelled counterpart is blanked and a purchase order still pointing at this order is re-pointed to another submitted order with the same reference, or blanked when there is none; the cancelled order keeps its own reference for an amendment. ([E-SELL-ORDER-350](/kb/rules/e-sell-order-3/#e-sell-order-350))

### TRD-R-025 Coupon use
An order coupon must be inside its validity dates, not used up and, for a gift card, belong to the order customer. Submission adds one use and is refused at the maximum; cancellation subtracts one, never below zero. The coupon rules are in part 2. ([E-SELL-ORDER-348](/kb/rules/e-sell-order-3/#e-sell-order-348), [E-SELL-ORDER-349](/kb/rules/e-sell-order-3/#e-sell-order-349))

### TRD-R-026 Cancelling a sales order
A Closed order must be reopened first. Cancellation must be refused while a draft sales invoice refers to the order. It reverses quotation quantities, deletes delivery schedules, releases reserved quantity, cancels stock reservations, unlinks the inter-company order, returns the coupon use and updates projects, quotation status and blanket agreements. Cancelling the stock reservations requires write permission on the order, otherwise it is blocked. ([E-SELL-ORDER-352](/kb/rules/e-sell-order-3/#e-sell-order-352), [E-SELL-ORDER-353](/kb/rules/e-sell-order-3/#e-sell-order-353), [E-SELL-ORDER-354](/kb/rules/e-sell-order-3/#e-sell-order-354), [E-SELL-ORDER-355](/kb/rules/e-sell-order-3/#e-sell-order-355), [E-SELL-ORDER-377](/kb/rules/e-sell-order-4/#e-sell-order-377))

- Delivery schedules are also deleted when the order record itself is deleted. ([E-SELL-ORDER-354](/kb/rules/e-sell-order-3/#e-sell-order-354))

### TRD-R-027 Hold, close and reopen a sales order
With submit permission on a submitted order a user may set On Hold, Closed or Draft (meaning reopen and recompute); any other value is refused. The request must be refused when the document changed since it was loaded. Closing is refused while stock is reserved and closes subcontracting inward orders; leaving Closed rechecks blanket agreement room; reopening rechecks the credit limit. A bulk action may close or reopen several orders and aborts wholly on any refusal; ineligible orders are skipped (closing skips fully delivered and billed ones). ([E-SELL-ORDER-358](/kb/rules/e-sell-order-3/#e-sell-order-358), [E-SELL-ORDER-359](/kb/rules/e-sell-order-3/#e-sell-order-359), [E-SELL-ORDER-360](/kb/rules/e-sell-order-3/#e-sell-order-360), [E-SELL-ORDER-361](/kb/rules/e-sell-order-3/#e-sell-order-361), [E-SELL-ORDER-385](/kb/rules/e-sell-order-4/#e-sell-order-385), [E-SELL-ORDER-418](/kb/rules/e-sell-order-4/#e-sell-order-418))

- A bulk close must attempt only orders whose delivered or billed percentage is below 100, and each bulk change must go through the same status change as a single one, with the same reserved-stock, blanket room and credit checks. ([E-SELL-ORDER-450](/kb/rules/e-sell-order-4/#e-sell-order-450), [E-SELL-ORDER-385](/kb/rules/e-sell-order-4/#e-sell-order-385))

### TRD-R-028 Changing items after submission
Changing items of a submitted order must rerun selling validations (commission, purchase order, drop ship, supplier and delivery date checks, price floor, discount cap, duplicates), then credit limit and project totals, and recompute quotation quantities and overflow limits (a quantity above the quoted one is not refused; a cancelled quotation stops the change). The supplier of a row already purchased must not change. Items of a subcontracted order may be changed only while no submitted inward order refers to it. ([E-SELL-ORDER-326](/kb/rules/e-sell-order-3/#e-sell-order-326), [E-SELL-ORDER-344](/kb/rules/e-sell-order-3/#e-sell-order-344), [E-SELL-ORDER-363](/kb/rules/e-sell-order-3/#e-sell-order-363), [E-SELL-ORDER-364](/kb/rules/e-sell-order-3/#e-sell-order-364), [E-SELL-ORDER-269](/kb/rules/e-sell-order-3/#e-sell-order-269), [E-CTL-TRADE-181](/kb/rules/e-ctl-trade-2/#e-ctl-trade-181), [E-CTL-TRADE-183](/kb/rules/e-ctl-trade-2/#e-ctl-trade-183), [E-CTL-TRADE-184](/kb/rules/e-ctl-trade-2/#e-ctl-trade-184), [E-CTL-TRADE-207](/kb/rules/e-ctl-trade-2/#e-ctl-trade-207))

### TRD-R-029 Reserved quantity on the order side
After submit, cancel, status change or item change the system must recompute the reserved quantity of each affected stock item and warehouse (component rows for bundles, drop-ship rows excluded): sum over submitted orders that are not Closed or On Hold of stock quantity (component quantity for bundles) x max(ordered - delivered - returned, 0) / ordered, where, for a bundle component, ordered, delivered and returned are those of the parent order row, and returns are deducted only when the setting says returned units are not reserved again. ([E-SELL-ORDER-362](/kb/rules/e-sell-order-3/#e-sell-order-362), [E-CTL-TRADE-439](/kb/rules/e-ctl-trade-4/#e-ctl-trade-439))

### TRD-R-030 Delivery schedules
An order row may have dated delivery lines. Saving them needs write permission; the total must not exceed the row quantity; lines not sent are deleted (an empty list changes nothing); when at least one sent line has a date, the row takes the earliest date and the order is saved with its usual checks, otherwise the order is not saved. When Update Items changes the row quantity, unit or factor, lines are refilled from the earliest; lines left empty are deleted and an increase stays unscheduled. A recurring copy moves dates forward. ([E-SELL-ORDER-379](/kb/rules/e-sell-order-4/#e-sell-order-379), [E-SELL-ORDER-380](/kb/rules/e-sell-order-4/#e-sell-order-380), [E-SELL-ORDER-381](/kb/rules/e-sell-order-4/#e-sell-order-381), [E-SELL-ORDER-382](/kb/rules/e-sell-order-4/#e-sell-order-382), [E-SELL-ORDER-370](/kb/rules/e-sell-order-4/#e-sell-order-370), [E-SELL-REST-001](/kb/rules/e-sell-rest-1/#e-sell-rest-001), [E-SELL-REST-002](/kb/rules/e-sell-rest-1/#e-sell-rest-002))

- The row must belong to the order. Each line takes item, units, conversion factor (1 when empty) and warehouse from the row, with stock quantity = quantity x factor; the total is compared after rounding both sides at the row quantity precision, and a total below the row quantity is accepted. The server requires neither a date nor a positive quantity on a line. ([E-SELL-ORDER-380](/kb/rules/e-sell-order-4/#e-sell-order-380))

### TRD-R-340 Customer and item lookup for payment terms report filters
The customer and item choices offered as filters of the payment terms status report must respect the user's read permissions, match the typed text anywhere in the search field and be paged. A chosen customer group or item group limits the choices to records of its descendant groups; the chosen group itself is not included, so a group without children offers none of its own records (a behaviour to decide on before copying). A group filter is ignored only when it is an empty text; any other value that names no group, including a null, must fail the lookup. The search field name is sanitised, the start and page size are whole numbers, and an unknown document type returns an empty list. ([E-SELL-REST-147](/kb/rules/e-sell-rest-2/#e-sell-rest-147), [E-SELL-REST-248](/kb/rules/e-sell-rest-3/#e-sell-rest-248))

### 4.4 Credit limits and holds

### TRD-R-031 Customer hold
A customer on hold must block selling transactions while there is no release date or today is strictly before it; the release date itself is allowed. Quotations, consolidated documents and returns are not blocked. Clearing the hold clears the date. ([E-SELL-ORDER-003](/kb/rules/e-sell-order-1/#e-sell-order-003), [E-SELL-ORDER-273](/kb/rules/e-sell-order-3/#e-sell-order-273), [E-CTL-TRADE-190](/kb/rules/e-ctl-trade-2/#e-ctl-trade-190))

### TRD-R-032 Supplier hold
A supplier on hold must block a transaction when the hold type is All or matches the transaction, with no release date or today strictly before it; returns are not blocked. Purchase orders and invoices are blocked by the types All and Invoices; receipts, supplier quotations and requests for quotation by All; payments by All and Payments. A hold without type becomes All. ([E-BUY-254](/kb/rules/e-buy-3/#e-buy-254), [E-BUY-255](/kb/rules/e-buy-3/#e-buy-255), [E-BUY-224](/kb/rules/e-buy-2/#e-buy-224))

### TRD-R-033 Effective credit limit
The limit must be the customer's limit for the company; if zero or missing the customer group's; if still zero the company default. The order-bypass flag is true when the customer row or a consulted group row sets it. One row per company is allowed. When the limits of an existing record change, every nonzero limit must be at least the current exposure for its company (equality is accepted). ([E-SELL-ORDER-042](/kb/rules/e-sell-order-1/#e-sell-order-042), [E-SELL-ORDER-032](/kb/rules/e-sell-order-1/#e-sell-order-032), [E-SELL-ORDER-033](/kb/rules/e-sell-order-1/#e-sell-order-033))

### TRD-R-034 Credit exposure
Exposure = customer debit minus credit in the company ledger (not cancelled), plus the unbilled share of submitted, not Closed orders below 100 percent billed (base grand total x (100 - billed percentage) / 100), plus the unbilled and unreturned share of the lines with no order or invoice reference on submitted delivery notes (not Closed or Stopped, with a positive net total). When the customer bypasses the order check, the order term counts only delivered and unbilled value. ([E-SELL-ORDER-043](/kb/rules/e-sell-order-1/#e-sell-order-043), [E-SELL-ORDER-044](/kb/rules/e-sell-order-1/#e-sell-order-044), [E-SELL-ORDER-045](/kb/rules/e-sell-order-1/#e-sell-order-045), [E-SELL-ORDER-046](/kb/rules/e-sell-order-1/#e-sell-order-046), [E-SELL-ORDER-047](/kb/rules/e-sell-order-1/#e-sell-order-047))

- The delivery term is the sum over those lines of line net amount x (stock quantity - billed - returned) / stock quantity, in company currency, divided by the note's net total and multiplied by its grand total; only lines whose stock quantity exceeds billed plus returned count. ([E-SELL-ORDER-047](/kb/rules/e-sell-order-1/#e-sell-order-047))

### TRD-R-035 Enforcing the limit
A positive limit strictly below exposure (with a positive extra amount, their sum rounded at the limit precision) must block, except for a holder of the configured credit controller role (nobody overrides when none is configured). With no enabled user (Administrator excluded) holding that role (or Sales Master Manager when unset) the system blocks and refers to an administrator. The refusal shows exposure, limit and controller contacts and may offer an email to them (only to a user with email permission on the customer). ([E-SELL-ORDER-048](/kb/rules/e-sell-order-1/#e-sell-order-048), [E-SELL-ORDER-049](/kb/rules/e-sell-order-1/#e-sell-order-049), [E-SELL-ORDER-050](/kb/rules/e-sell-order-1/#e-sell-order-050))

### TRD-R-036 When credit is checked
The check must run: on order submission, on changes after submission and on reopening (skipped when the order bypass is set); on a non-return delivery note that is not fully billed and has rows without order or invoice reference (with bypass: rows without invoice reference, adding the draft's share as extra exposure); on a non-return, non-opening sales invoice when bypass is set or a row has no order or delivery reference; and after posting a journal entry for customers debited. ([E-SELL-ORDER-268](/kb/rules/e-sell-order-3/#e-sell-order-268), [E-SELL-ORDER-269](/kb/rules/e-sell-order-3/#e-sell-order-269), [E-SELL-ORDER-270](/kb/rules/e-sell-order-3/#e-sell-order-270), [E-SELL-ORDER-271](/kb/rules/e-sell-order-3/#e-sell-order-271), [E-SELL-ORDER-272](/kb/rules/e-sell-order-3/#e-sell-order-272), [E-SELL-ORDER-268](/kb/rules/e-sell-order-3/#e-sell-order-268))

The finance core states a credit check at invoice posting with a warn, approve or block action. The checks on orders and deliveries in this requirement are additional to it (see section 11).

- On a delivery note with the order bypass set, a note with a zero net total must add its whole base grand total as extra exposure at any document status; a draft note with a net total adds the share of its uninvoiced rows, which is not added again on submission. ([E-SELL-ORDER-271](/kb/rules/e-sell-order-3/#e-sell-order-271))

### TRD-R-037 Overdue billing threshold
When enabled, a submitted non-return, non-opening sales invoice must be refused when the customer's overdue amount is above the threshold of the customer or group row, unless the user holds the bypass role. Overdue = per invoice with positive outstanding, the past-due instalments not yet covered by payment, capped at outstanding; an invoice with no past-due instalment (including one without a schedule) counts its whole outstanding when its due date is before today. ([E-SELL-ORDER-051](/kb/rules/e-sell-order-1/#e-sell-order-051), [E-SELL-ORDER-052](/kb/rules/e-sell-order-1/#e-sell-order-052), [E-SELL-ORDER-053](/kb/rules/e-sell-order-1/#e-sell-order-053), [E-SELL-ORDER-054](/kb/rules/e-sell-order-1/#e-sell-order-054), [E-SELL-ORDER-055](/kb/rules/e-sell-order-1/#e-sell-order-055), [E-SELL-ORDER-270](/kb/rules/e-sell-order-3/#e-sell-order-270))

- The past-due amount is the sum of the company-currency amounts of the instalments with a due date strictly before today. The amount already paid is the invoice base grand total (not the rounded total) less the outstanding amount; overdue = min(max(past due - paid, 0), outstanding). ([E-SELL-ORDER-054](/kb/rules/e-sell-order-1/#e-sell-order-054), [E-SELL-ORDER-055](/kb/rules/e-sell-order-1/#e-sell-order-055))

### TRD-R-038 Item restrictions per party
If any restriction rule applies to a customer or supplier (own rules plus rules of its group and ancestor groups), every checked transaction row with an item code must be covered by at least one rule (item including variants, item group including descendants, or brand). Duplicate rules are refused. The check must bind users who cannot read the rules. ([E-SELL-REST-055](/kb/rules/e-sell-rest-1/#e-sell-rest-055), [E-SELL-REST-056](/kb/rules/e-sell-rest-1/#e-sell-rest-056), [E-SELL-REST-057](/kb/rules/e-sell-rest-1/#e-sell-rest-057), [E-SELL-REST-058](/kb/rules/e-sell-rest-1/#e-sell-rest-058), [E-SELL-REST-059](/kb/rules/e-sell-rest-1/#e-sell-rest-059), [E-SELL-REST-060](/kb/rules/e-sell-rest-1/#e-sell-rest-060))

- The check must also run when items of a submitted order are changed. On a return made against an original document a row is checked only when its quantity is positive or its item differs from the original row. A sales quotation or opportunity is checked only when it is addressed to a Customer. ([E-SELL-REST-056](/kb/rules/e-sell-rest-1/#e-sell-rest-056))
- Adding a restriction from a customer or supplier record needs create permission and removing one needs delete permission; a rule inherited from a group cannot be removed from the party. The item choice for a new item restriction offers only items that are not disabled. ([E-SELL-REST-245](/kb/rules/e-sell-rest-3/#e-sell-rest-245))

### TRD-R-341 Taking customer defaults from the customer group
The action that replaces a customer's defaults with those of its group must first clear the customer's account rows, credit limit rows, payment terms and default price list, then copy the group's account rows, credit rows (limit, overdue billing threshold and order bypass), payment terms and price list where present, and save with all customer checks. It saves even when the group supplies nothing, so the earlier values are then lost. The record is saved as it stands on the user's screen, including other unsaved edits, and a user without write access cannot complete the action. ([E-SELL-ORDER-016](/kb/rules/e-sell-order-1/#e-sell-order-016), [E-SELL-ORDER-439](/kb/rules/e-sell-order-4/#e-sell-order-439))

### 4.5 Documents made from a sales order

### TRD-R-039 Delivery from an order
The system must create an unsaved delivery from a submitted order with each row not supplier-delivered and still undelivered: ordered - delivered - already in the target. It may restrict by delivery dates or cut-off date (bulk creation returns nothing when nothing qualifies) and can instead take reserved quantities, oldest reservation first, with their warehouse and serial or batch numbers; rows without reservations are still mapped at their pending quantity. Quantities in other draft deliveries are not subtracted. ([E-SELL-ORDER-384](/kb/rules/e-sell-order-4/#e-sell-order-384), [E-SELL-ORDER-390](/kb/rules/e-sell-order-4/#e-sell-order-390), [E-SELL-ORDER-391](/kb/rules/e-sell-order-4/#e-sell-order-391), [E-SELL-ORDER-392](/kb/rules/e-sell-order-4/#e-sell-order-392), [E-SELL-ORDER-393](/kb/rules/e-sell-order-4/#e-sell-order-393), [E-SELL-ORDER-394](/kb/rules/e-sell-order-4/#e-sell-order-394), [E-SELL-ORDER-395](/kb/rules/e-sell-order-4/#e-sell-order-395))

- A zero-quantity unit-price row is taken with quantity zero when the target has no row for it. The cut-off date is inclusive and keeps rows without a delivery date; a list of delivery dates leaves them out. ([E-SELL-ORDER-392](/kb/rules/e-sell-order-4/#e-sell-order-392), [E-SELL-ORDER-393](/kb/rules/e-sell-order-4/#e-sell-order-393))
- With reserved quantities, each open reservation makes its own row (undelivered reserved quantity / conversion factor), not reduced by quantity already in the target and not limited by the row selection. ([E-SELL-ORDER-394](/kb/rules/e-sell-order-4/#e-sell-order-394))
- Taxes are copied again from the order and totals recalculated; bundle components are rebuilt and reserved serial or batch numbers are carried to them. ([E-SELL-ORDER-391](/kb/rules/e-sell-order-4/#e-sell-order-391), [E-SELL-ORDER-395](/kb/rules/e-sell-order-4/#e-sell-order-395))
- Bulk creation must drop On Hold and Closed orders, handle each order separately (a failure rolls back only that order and is logged as failed), save each result as a draft with validation and mandatory-field checks off, and save nothing for an order with no qualifying row (still logged as successful). ([E-SELL-ORDER-454](/kb/rules/e-sell-order-4/#e-sell-order-454))

### TRD-R-040 Invoice from an order: what is still billable
A row is offered for invoicing when it is a zero-quantity unit-price row not yet in the target, or has a pending quantity with billed amount below the row amount raised by the over-billing allowance (item first, else the accounts setting; a zero-amount row needs no headroom), or is fully billed in quantity while its billed amount is still below the row amount and the target has no row for it (no allowance for this case). Pending quantity = order quantity net of returns not covered by credit notes, less submitted billed quantity, less quantity already in the target, rounded and never below zero. Billable quantity = min(ordered, max(ordered - uncredited returns, delivered)), so it never exceeds the ordered quantity or drops below the delivered quantity. ([E-SELL-ORDER-396](/kb/rules/e-sell-order-4/#e-sell-order-396), [E-SELL-ORDER-397](/kb/rules/e-sell-order-4/#e-sell-order-397), [E-SELL-ORDER-398](/kb/rules/e-sell-order-4/#e-sell-order-398), [E-SELL-ORDER-399](/kb/rules/e-sell-order-4/#e-sell-order-399), [E-SELL-ORDER-400](/kb/rules/e-sell-order-4/#e-sell-order-400), [E-SELL-ORDER-401](/kb/rules/e-sell-order-4/#e-sell-order-401), [E-SELL-ORDER-433](/kb/rules/e-sell-order-4/#e-sell-order-433))

- Apart from unit-price rows, a row with zero ordered quantity is not taken. The headroom test is abs(billed amount) &lt; abs(row amount) x (1 + allowance / 100), the item allowance applying when non-zero. Returns reduce the billed quantity; a return counts as a credit note against returned quantity only when it also updates stock and the order billed amount. ([E-SELL-ORDER-397](/kb/rules/e-sell-order-4/#e-sell-order-397), [E-SELL-ORDER-398](/kb/rules/e-sell-order-4/#e-sell-order-398), [E-SELL-ORDER-399](/kb/rules/e-sell-order-4/#e-sell-order-399))

### TRD-R-041 Values on the mapped invoice
Each invoice row amount is order amount less billed amount (zero for a zero-amount row of an order with unit-price rows), after which the totals calculation derives the final amount from rate and quantity. The cost centre comes from the project and is replaced by the item or item group selling cost centre when one exists. Order payment terms are not copied; terms are fetched when the accounts setting says so. Lists of orders offered for invoicing must apply the same test as the mapper and exclude Closed and On Hold orders. ([E-SELL-ORDER-402](/kb/rules/e-sell-order-4/#e-sell-order-402), [E-SELL-ORDER-403](/kb/rules/e-sell-order-4/#e-sell-order-403), [E-SELL-ORDER-405](/kb/rules/e-sell-order-4/#e-sell-order-405), [E-SELL-ORDER-432](/kb/rules/e-sell-order-4/#e-sell-order-432), [E-SELL-ORDER-434](/kb/rules/e-sell-order-4/#e-sell-order-434), [E-SELL-ORDER-435](/kb/rules/e-sell-order-4/#e-sell-order-435), [E-SELL-ORDER-397](/kb/rules/e-sell-order-4/#e-sell-order-397), [E-SELL-ORDER-455](/kb/rules/e-sell-order-4/#e-sell-order-455))

- Company-currency amount is the row amount x the order exchange rate. The receivable account is the customer's for the company, else the customer group's, else the company default. A Shopping Cart order with loyalty points makes the invoice redeem exactly those points. ([E-SELL-ORDER-402](/kb/rules/e-sell-order-4/#e-sell-order-402), [E-SELL-ORDER-403](/kb/rules/e-sell-order-4/#e-sell-order-403))
- Bulk creation saves the draft with validation and mandatory-field checks off, even when no order row qualified. A paid payment request set to make an invoice maps the order without permission checks, allocates advances automatically, saves and submits it. ([E-SELL-ORDER-405](/kb/rules/e-sell-order-4/#e-sell-order-405))
- When automatic advance allocation is on, advances are pulled onto the mapped invoice (not onto returns), each up to the amount still to be allocated, without the payment and journal read permission test of the manual action. Bundle components are rebuilt and the order's serial or batch reservations carried to them. ([E-SELL-ORDER-456](/kb/rules/e-sell-order-4/#e-sell-order-456))

### TRD-R-042 Purchase orders from a sales order
For each selected row with quantity still to order (row quantity less the quotient of stock quantity on submitted purchase orders by the conversion factor, rounded at the quantity precision) the system must build one draft purchase order per chosen supplier. Component rows of bundles are ordered instead of the bundle. Sales prices, discounts, tax templates and pricing rules are not copied to ordinary rows (component rows copy the packed rate); the required date is the row delivery date but never before today; drop-ship lines bring the shipping address and customer contacts. Draft purchase orders are not deducted. ([E-SELL-ORDER-409](/kb/rules/e-sell-order-4/#e-sell-order-409), [E-SELL-ORDER-410](/kb/rules/e-sell-order-4/#e-sell-order-410), [E-SELL-ORDER-411](/kb/rules/e-sell-order-4/#e-sell-order-411), [E-SELL-ORDER-412](/kb/rules/e-sell-order-4/#e-sell-order-412), [E-SELL-ORDER-413](/kb/rules/e-sell-order-4/#e-sell-order-413), [E-SELL-ORDER-414](/kb/rules/e-sell-order-4/#e-sell-order-414), [E-SELL-ORDER-415](/kb/rules/e-sell-order-4/#e-sell-order-415))

- Each selected entry must match exactly one order row (by row, else by item), otherwise the request is refused; the user needs read permission on the order. A component row is ordered while its ordered quantity is below its quantity, under the supplier chosen for its parent row. ([E-SELL-ORDER-409](/kb/rules/e-sell-order-4/#e-sell-order-409), [E-SELL-ORDER-410](/kb/rules/e-sell-order-4/#e-sell-order-410))
- Each order takes the supplier's currency, buying exchange rate, default price list and payment terms template; the sales order's discounts, shipping rule, terms and payment schedule are not carried. An order with a supplier is saved as a draft at once, one without is left unsaved, and a failure for any supplier must leave none saved. ([E-SELL-ORDER-412](/kb/rules/e-sell-order-4/#e-sell-order-412), [E-SELL-ORDER-413](/kb/rules/e-sell-order-4/#e-sell-order-413))
- A line for a bundle component takes as required date the later of today and the delivery date of the order row of its bundle. ([E-SELL-ORDER-414](/kb/rules/e-sell-order-4/#e-sell-order-414))

### TRD-R-043 Material requests from a sales order
A submitted order must map to a material request for quantities not yet requested, with bundles requested through their components, and refuse when nothing remains. Rates come from the buying price list, not the order. A separate action explodes chosen finished goods into raw materials and immediately submits a purchase request for them (write permission on Sales Order is required; nothing is created when the calculation yields no material). ([E-SELL-ORDER-386](/kb/rules/e-sell-order-4/#e-sell-order-386), [E-SELL-ORDER-387](/kb/rules/e-sell-order-4/#e-sell-order-387), [E-SELL-ORDER-388](/kb/rules/e-sell-order-4/#e-sell-order-388), [E-SELL-ORDER-419](/kb/rules/e-sell-order-4/#e-sell-order-419))

- Quantity still to request = row quantity - requested quantity / conversion factor - delivered quantity when positive; for a component, component quantity - requested - parent delivered x component quantity / parent quantity (when positive). It is not rounded and drop-ship rows are not excluded. ([E-SELL-ORDER-451](/kb/rules/e-sell-order-4/#e-sell-order-451))
- A request line made from the order takes a rate of 0 when the price list has none; the price lookup may create or update an item price from the order rate, under the stock settings for that. ([E-SELL-ORDER-388](/kb/rules/e-sell-order-4/#e-sell-order-388))
- The raw-material calculation needs read permission on production plans, at least one line with an item and a planned quantity for each line with a bill of materials. Available stock (projected quantity, less safety stock when that option is chosen) reduces the need only when the option to ignore existing ordered quantity is ticked (a chosen safety stock is added to the need even when it is not ticked). The request lines are required on today plus the item lead time. ([E-SELL-ORDER-461](/kb/rules/e-sell-order-4/#e-sell-order-461), [E-SELL-ORDER-419](/kb/rules/e-sell-order-4/#e-sell-order-419))

### TRD-R-044 Pick lists
A pick list may be created from a submitted order without open reservations, for rows not fully delivered, not supplier-delivered, with stock quantity left to pick (stock quantity less picked less delivery without a pick list, the last counted only when positive); bundle components are picked instead of the parent. The order picked percentage is total picked over total stock quantity, and picking beyond the ordered quantity plus the over-picking allowance is refused (on the order totals, so one row may be over-picked while another is short). ([E-SELL-ORDER-367](/kb/rules/e-sell-order-3/#e-sell-order-367), [E-SELL-ORDER-421](/kb/rules/e-sell-order-4/#e-sell-order-421), [E-SELL-ORDER-422](/kb/rules/e-sell-order-4/#e-sell-order-422), [E-SELL-ORDER-423](/kb/rules/e-sell-order-4/#e-sell-order-423), [E-SELL-ORDER-424](/kb/rules/e-sell-order-4/#e-sell-order-424), [E-SELL-ORDER-425](/kb/rules/e-sell-order-4/#e-sell-order-425), [E-SELL-ORDER-426](/kb/rules/e-sell-order-4/#e-sell-order-426))

- Delivery without a pick list = delivered quantity x conversion factor less what submitted pick lists delivered (per line the smaller of delivered and picked). For bundle components it is computed from the parent's delivered share and is not floored at zero, and a negative balance of a component repeated under one row is deducted from the other rows of that component. ([E-SELL-ORDER-423](/kb/rules/e-sell-order-4/#e-sell-order-423), [E-SELL-ORDER-424](/kb/rules/e-sell-order-4/#e-sell-order-424), [E-SELL-ORDER-425](/kb/rules/e-sell-order-4/#e-sell-order-425), [E-SELL-ORDER-426](/kb/rules/e-sell-order-4/#e-sell-order-426))

### TRD-R-045 Stock reservation from an order
With reservation enabled, a user with write permission may reserve stock for order rows and bundle component rows (unreserved = quantity less delivered less reserved) and cancel reservations; a new non-subcontracted order is ticked for reservation when automatic reservation is on. Rows that require delivery by produced serial numbers need a serialised item with an active bill of materials and cannot also reserve existing stock. The same item on rows both with and without that option is refused. ([E-SELL-ORDER-331](/kb/rules/e-sell-order-3/#e-sell-order-331), [E-SELL-ORDER-371](/kb/rules/e-sell-order-4/#e-sell-order-371), [E-SELL-ORDER-372](/kb/rules/e-sell-order-4/#e-sell-order-372), [E-SELL-ORDER-373](/kb/rules/e-sell-order-4/#e-sell-order-373), [E-SELL-ORDER-374](/kb/rules/e-sell-order-4/#e-sell-order-374), [E-SELL-ORDER-375](/kb/rules/e-sell-order-4/#e-sell-order-375), [E-SELL-ORDER-376](/kb/rules/e-sell-order-4/#e-sell-order-376), [E-SELL-ORDER-377](/kb/rules/e-sell-order-4/#e-sell-order-377))

- With no rows selected, all order rows and all reservable component rows are reserved; a selection made only of components reserves no order row. Cancelling takes the listed reservations, or all open ones of the order when none are listed. ([E-SELL-ORDER-376](/kb/rules/e-sell-order-4/#e-sell-order-376), [E-SELL-ORDER-377](/kb/rules/e-sell-order-4/#e-sell-order-377))

### TRD-R-046 Delivering reserved stock
On submitting a delivery or stock-updating sales invoice (not a return), the system must record delivery on the open reservations of each order row and warehouse, serial or batch reservations first, then quantity reservations, oldest first, and update reservation status, bin and order figures. A selected warehouse outside the reserved warehouses must be refused, and a missing one is filled with the first reserved warehouse. Cancellation must restore the reservations from the remaining other deliveries. ([E-CTL-TRADE-166](/kb/rules/e-ctl-trade-2/#e-ctl-trade-166), [E-CTL-TRADE-215](/kb/rules/e-ctl-trade-2/#e-ctl-trade-215), [E-CTL-TRADE-216](/kb/rules/e-ctl-trade-2/#e-ctl-trade-216), [E-CTL-TRADE-217](/kb/rules/e-ctl-trade-2/#e-ctl-trade-217), [E-CTL-TRADE-218](/kb/rules/e-ctl-trade-2/#e-ctl-trade-218), [E-CTL-TRADE-219](/kb/rules/e-ctl-trade-2/#e-ctl-trade-219), [E-CTL-TRADE-227](/kb/rules/e-ctl-trade-2/#e-ctl-trade-227), [E-CTL-TRADE-440](/kb/rules/e-ctl-trade-4/#e-ctl-trade-440), [E-CTL-TRADE-441](/kb/rules/e-ctl-trade-4/#e-ctl-trade-441))

### TRD-R-047 Delivery and order status gates
A delivery or sales invoice that is not a return must be refused against an order that is Closed or On Hold; stock posting additionally refuses a cancelled order, and a closed order except on returns. A receipt or invoice is checked the same way against purchase orders (invoice rows that come from a receipt are excluded); purchase progress updates refuse a cancelled order even on returns. ([E-CTL-TRADE-191](/kb/rules/e-ctl-trade-2/#e-ctl-trade-191), [E-CTL-TRADE-192](/kb/rules/e-ctl-trade-2/#e-ctl-trade-192), [E-CTL-TRADE-388](/kb/rules/e-ctl-trade-4/#e-ctl-trade-388), [E-CTL-TRADE-077](/kb/rules/e-ctl-trade-1/#e-ctl-trade-077), [E-CTL-TRADE-078](/kb/rules/e-ctl-trade-1/#e-ctl-trade-078))

### TRD-R-048 Purchase order number on downstream documents
Delivery notes and sales invoices must collect the customer purchase order numbers of their source orders and documents as one comma-separated list without duplicates; on validation an existing value is left unchanged, and when a mapper creates the document the existing value is merged into the list. ([E-CTL-TRADE-203](/kb/rules/e-ctl-trade-2/#e-ctl-trade-203))

### TRD-R-049 Other documents from an order
From a submitted order the system may create a project, work orders (one draft per chosen line with its bill of materials), a production plan (order must be submitted, not Stopped or Closed, and have producible items; On Hold is not excluded), a maintenance schedule (only while none is submitted), maintenance visits (none is created when a submitted, fully completed visit already refers to the order; neither this nor the blocked schedule shows a message) and a subcontracting inward order (refused for a Closed or On Hold order or one fully subcontracted). ([E-SELL-ORDER-389](/kb/rules/e-sell-order-4/#e-sell-order-389), [E-SELL-ORDER-406](/kb/rules/e-sell-order-4/#e-sell-order-406), [E-SELL-ORDER-407](/kb/rules/e-sell-order-4/#e-sell-order-407), [E-SELL-ORDER-416](/kb/rules/e-sell-order-4/#e-sell-order-416), [E-SELL-ORDER-417](/kb/rules/e-sell-order-4/#e-sell-order-417), [E-SELL-ORDER-430](/kb/rules/e-sell-order-4/#e-sell-order-430), [E-SELL-ORDER-431](/kb/rules/e-sell-order-4/#e-sell-order-431))

- Work orders take company and project from the request, not the order, and warehouse and description from its lines. A line without a bill of materials or with an empty or zero quantity is refused; a negative quantity passes this step. ([E-SELL-ORDER-459](/kb/rules/e-sell-order-4/#e-sell-order-459))
- For each service line of a subcontracting inward order, available = order stock quantity - subcontracted (nothing available: skipped); finished quantity = available / (order stock quantity / order finished quantity), rounded at the quantity precision; service quantity = available x order quantity / order stock quantity; amount = quantity x rate. A service line without a finished good is refused. ([E-SELL-ORDER-430](/kb/rules/e-sell-order-4/#e-sell-order-430), [E-SELL-ORDER-431](/kb/rules/e-sell-order-4/#e-sell-order-431), [E-SELL-ORDER-463](/kb/rules/e-sell-order-4/#e-sell-order-463))

### TRD-R-337 Work order output counted against an order row
The output a submitted work order counts against a sales order row must be: for a Closed work order, the produced quantity only; otherwise the larger of the produced quantity and the planned quantity less process loss. Process loss is the larger of the recorded loss and planned quantity x the production plan line's loss percentage / 100 (percentage 0 without a plan line). The recorded loss is taken as zero when work orders are completed on manufactured quantity. ([E-SELL-ORDER-462](/kb/rules/e-sell-order-4/#e-sell-order-462))

### 4.6 Proforma invoices

### TRD-R-050 Proforma creation
With the feature on, a proforma may be saved, submitted or made from an order only for a submitted order the user can read. Each order row appears once; item, name and unit come from the order; quantity must be positive; in amount basis the amount must be positive and rate = amount / quantity, otherwise rate is the order rate and amount = quantity x rate. No limit against the open order quantity or amount is applied. It cannot be amended. ([E-SELL-ORDER-249](/kb/rules/e-sell-order-3/#e-sell-order-249), [E-SELL-ORDER-250](/kb/rules/e-sell-order-3/#e-sell-order-250), [E-SELL-ORDER-251](/kb/rules/e-sell-order-3/#e-sell-order-251), [E-SELL-ORDER-252](/kb/rules/e-sell-order-3/#e-sell-order-252), [E-SELL-ORDER-253](/kb/rules/e-sell-order-3/#e-sell-order-253), [E-SELL-ORDER-254](/kb/rules/e-sell-order-3/#e-sell-order-254), [E-SELL-ORDER-265](/kb/rules/e-sell-order-3/#e-sell-order-265), [E-SELL-ORDER-249](/kb/rules/e-sell-order-3/#e-sell-order-249))

### TRD-R-051 Proforma totals and file
On submission the system must recalculate totals on an unsaved copy of the order holding only the chosen rows at the proforma quantities and rates, clear pricing adjustments, scale fixed header discount (only when no header discount percentage is set) and fixed tax charges by the share of proforma row amounts over order total (1 when the order total is zero), refuse a negative total, and store a private file and the grand total. It must not post or reserve anything and must not save the order. ([E-SELL-ORDER-255](/kb/rules/e-sell-order-3/#e-sell-order-255), [E-SELL-ORDER-256](/kb/rules/e-sell-order-3/#e-sell-order-256), [E-SELL-ORDER-257](/kb/rules/e-sell-order-3/#e-sell-order-257), [E-SELL-ORDER-258](/kb/rules/e-sell-order-3/#e-sell-order-258), [E-SELL-ORDER-259](/kb/rules/e-sell-order-3/#e-sell-order-259), [E-SELL-ORDER-260](/kb/rules/e-sell-order-3/#e-sell-order-260), [E-SELL-ORDER-261](/kb/rules/e-sell-order-3/#e-sell-order-261), [E-SELL-ORDER-260](/kb/rules/e-sell-order-3/#e-sell-order-260))

- In the recalculated totals each line amount is the proforma row amount as entered (rounded at the amount precision), not rate x quantity; company-currency values use the order exchange rate. ([E-SELL-ORDER-261](/kb/rules/e-sell-order-3/#e-sell-order-261))

### TRD-R-052 Proforma sending and history
Sending needs email permission, a submitted proforma and its attached file; each send overwrites the sent time and recipients. Sending does not check the feature switch. The order screen shows, per order row, the quantity and amount already on issued proformas. ([E-SELL-ORDER-262](/kb/rules/e-sell-order-3/#e-sell-order-262), [E-SELL-ORDER-263](/kb/rules/e-sell-order-3/#e-sell-order-263), [E-SELL-ORDER-264](/kb/rules/e-sell-order-3/#e-sell-order-264), [E-SELL-ORDER-266](/kb/rules/e-sell-order-3/#e-sell-order-266))

### 4.7 Sales partner and sales team

### TRD-R-053 Commission
On orders, delivery notes and invoices (not quotations) the commission rate is the partner's when no rate is entered or the partner of a saved document changed without the rate changing, must lie from 0 to 100, and total commission = 0 without a sales partner, otherwise round(sum of base net amounts of rows that grant commission x rate / 100). After submission, commission and team amounts are not recalculated while an existing sales team table is unchanged, even if the partner or rate changed. ([E-CTL-TRADE-165](/kb/rules/e-ctl-trade-2/#e-ctl-trade-165), [E-CTL-TRADE-174](/kb/rules/e-ctl-trade-2/#e-ctl-trade-174), [E-CTL-TRADE-175](/kb/rules/e-ctl-trade-2/#e-ctl-trade-175))

### TRD-R-054 Sales team allocation
A non-empty sales team must total 100 percent with each share from 0 to 100 and no person twice. Allocation = round(eligible amount x share / 100); incentive = round(allocation x rate / 100). A disabled person is refused unless carried from a return, amendment or delivery source. The member rate is taken from the previous row, the original return source or the master, not from what was typed. ([E-CTL-TRADE-176](/kb/rules/e-ctl-trade-2/#e-ctl-trade-176), [E-CTL-TRADE-177](/kb/rules/e-ctl-trade-2/#e-ctl-trade-177), [E-CTL-TRADE-178](/kb/rules/e-ctl-trade-2/#e-ctl-trade-178), [E-CTL-TRADE-179](/kb/rules/e-ctl-trade-2/#e-ctl-trade-179), [E-CTL-TRADE-180](/kb/rules/e-ctl-trade-2/#e-ctl-trade-180))

### 4.8 Bundles and installation

### TRD-R-055 Product bundle definition
A bundle parent must be neither a stock item nor a fixed asset; components must not be the parent or another enabled bundle, nor may the parent be a component of another enabled bundle; quantities must be positive, whole in whole-number units, and units convertible; a bundle whose parent item is on a submitted sales, purchase, delivery, receipt, material request or stock document (quotations not counted) cannot be deleted. ([E-SELL-ORDER-085](/kb/rules/e-sell-order-1/#e-sell-order-085), [E-SELL-ORDER-086](/kb/rules/e-sell-order-1/#e-sell-order-086), [E-SELL-ORDER-087](/kb/rules/e-sell-order-1/#e-sell-order-087), [E-SELL-ORDER-088](/kb/rules/e-sell-order-1/#e-sell-order-088), [E-SELL-ORDER-089](/kb/rules/e-sell-order-1/#e-sell-order-089), [E-SELL-ORDER-090](/kb/rules/e-sell-order-1/#e-sell-order-090), [E-SELL-ORDER-091](/kb/rules/e-sell-order-1/#e-sell-order-091), [E-SELL-ORDER-092](/kb/rules/e-sell-order-1/#e-sell-order-092), [E-SELL-ORDER-093](/kb/rules/e-sell-order-1/#e-sell-order-093))

- There is at most one bundle per parent item, and a disabled unit is refused. A component unit is convertible when it is the stock unit, has a conversion on the item or its template, or has a global conversion. ([E-SELL-ORDER-085](/kb/rules/e-sell-order-1/#e-sell-order-085), [E-SELL-ORDER-089](/kb/rules/e-sell-order-1/#e-sell-order-089), [E-SELL-ORDER-092](/kb/rules/e-sell-order-1/#e-sell-order-092))

### TRD-R-056 Bundles move as components
For delivery and stock posting an enabled bundle row is replaced by its component rows, in the component warehouse or the row warehouse. Order reservations and demand follow the components. A bundle row without matching packed rows moves nothing. ([E-CTL-TRADE-186](/kb/rules/e-ctl-trade-2/#e-ctl-trade-186), [E-CTL-TRADE-187](/kb/rules/e-ctl-trade-2/#e-ctl-trade-187), [E-CTL-TRADE-185](/kb/rules/e-ctl-trade-2/#e-ctl-trade-185), [E-CTL-TRADE-439](/kb/rules/e-ctl-trade-4/#e-ctl-trade-439), [E-SELL-ORDER-376](/kb/rules/e-sell-order-4/#e-sell-order-376))

### TRD-R-057 Installation records
An installation row naming a delivery detail must name a submitted one belonging to the named delivery note, and customer, company and item must match the referenced delivery; the installation date must not be before the delivery date; serialised items need exactly the right count of distinct serials (the count applies to a non-zero quantity), within those of the delivery row when it lists any; serials on an unserialised item are refused. Installed quantity is recomputed on submit and cancel; delivery installed percentage follows TRD-R-002, with the same over-allowance rule against delivered less returned quantity (the returned quantity divided by the conversion factor) and no bypass role. ([E-SELL-ORDER-076](/kb/rules/e-sell-order-1/#e-sell-order-076), [E-SELL-ORDER-077](/kb/rules/e-sell-order-1/#e-sell-order-077), [E-SELL-ORDER-078](/kb/rules/e-sell-order-1/#e-sell-order-078), [E-SELL-ORDER-079](/kb/rules/e-sell-order-1/#e-sell-order-079), [E-SELL-ORDER-080](/kb/rules/e-sell-order-1/#e-sell-order-080), [E-SELL-ORDER-081](/kb/rules/e-sell-order-1/#e-sell-order-081), [E-SELL-ORDER-082](/kb/rules/e-sell-order-1/#e-sell-order-082), [E-SELL-ORDER-083](/kb/rules/e-sell-order-1/#e-sell-order-083), [E-SELL-ORDER-084](/kb/rules/e-sell-order-1/#e-sell-order-084))

- An installation record with no rows is refused. Serial checks run on submission, not on save: a serialised item needs serials, and each must exist and appear once. ([E-SELL-ORDER-077](/kb/rules/e-sell-order-1/#e-sell-order-077), [E-SELL-ORDER-079](/kb/rules/e-sell-order-1/#e-sell-order-079), [E-SELL-ORDER-080](/kb/rules/e-sell-order-1/#e-sell-order-080))
- When nothing is left to install on the delivery row, any positive installed quantity is refused. ([E-SELL-ORDER-084](/kb/rules/e-sell-order-1/#e-sell-order-084))
- A negative installed quantity is refused on submission and cancellation; zero is accepted. ([E-SELL-ORDER-441](/kb/rules/e-sell-order-4/#e-sell-order-441))

### 4.9 Sourcing: requests and supplier quotations

### TRD-R-058 Request for quotation validation
A request may list each supplier once, refuses a supplier under an All hold, disabled or frozen (a frozen one unless the user holds the role allowed for frozen entries), and refuses a supplier whose scorecard forbids requests (a warning-only flag warns). Rows need quantity unless zero quantity is allowed, whole units where required, and must match any material request on company, item and unit. ([E-BUY-222](/kb/rules/e-buy-2/#e-buy-222), [E-BUY-224](/kb/rules/e-buy-2/#e-buy-224), [E-BUY-225](/kb/rules/e-buy-2/#e-buy-225), [E-BUY-226](/kb/rules/e-buy-2/#e-buy-226), [E-BUY-229](/kb/rules/e-buy-2/#e-buy-229))

### TRD-R-059 Contacting suppliers
Submission must reset every supplier row to not sent and reply Pending and then email them. Rows with sending switched off or a missing (null) email are skipped and an empty email text is refused; a contact and, when safe, a portal user are created and linked (an existing user is linked only when it is a website user tied to no other party). Resending is allowed only for submitted requests with the portal entry enabled, by a user with write permission. When a row's supplier changes, a contact not changed with it is cleared together with the email (even a newly typed one); otherwise the email is cleared only if it was not changed. ([E-BUY-227](/kb/rules/e-buy-2/#e-buy-227), [E-BUY-228](/kb/rules/e-buy-2/#e-buy-228), [E-BUY-230](/kb/rules/e-buy-2/#e-buy-230), [E-BUY-233](/kb/rules/e-buy-2/#e-buy-233), [E-BUY-235](/kb/rules/e-buy-2/#e-buy-235), [E-BUY-236](/kb/rules/e-buy-2/#e-buy-236), [E-BUY-237](/kb/rules/e-buy-2/#e-buy-237), [E-BUY-238](/kb/rules/e-buy-2/#e-buy-238), [E-BUY-239](/kb/rules/e-buy-2/#e-buy-239), [E-BUY-241](/kb/rules/e-buy-2/#e-buy-241))

- Resending mails again every row with an email and sending on, already sent ones included, without resetting reply states; for a draft or cancelled request it does nothing. ([E-BUY-241](/kb/rules/e-buy-2/#e-buy-241))

### TRD-R-060 Supplier quotations from a request
A supplier quotation may be created from a submitted request, or by the supplier on the portal. A portal submission requires a portal user of an invited supplier, takes the line's item and other details from the stored request row (only quantity and rate come from the supplier for a line; the part number is read from Item Supplier), and is refused when a draft or submitted quotation by that supplier for the request already exists; the request row is locked while checking. ([E-BUY-243](/kb/rules/e-buy-3/#e-buy-243), [E-BUY-244](/kb/rules/e-buy-3/#e-buy-244), [E-BUY-245](/kb/rules/e-buy-3/#e-buy-245), [E-BUY-246](/kb/rules/e-buy-3/#e-buy-246), [E-BUY-247](/kb/rules/e-buy-3/#e-buy-247))

- A line that is not part of the request is refused. Submitted quantity is not compared with the requested quantity and a request row may be quoted more than once; a blank rate is filled from the price list. ([E-BUY-247](/kb/rules/e-buy-3/#e-buy-247))
- A currency or price list sent by the portal is accepted as given; the quotation is saved as a draft with pricing rules ignored. ([E-BUY-246](/kb/rules/e-buy-3/#e-buy-246))
- Creating from the request at the desk does not require the chosen supplier to be one invited, and choosing the same request twice adds its rows twice. ([E-BUY-243](/kb/rules/e-buy-3/#e-buy-243))

### TRD-R-061 Supplier quotation validation and reply state
The validity date must not precede the transaction date. On submit and cancel each referenced request's supplier row becomes Received only when every request item has at least one submitted quotation line from the supplier, otherwise Pending; quantities are ignored and a supplier not invited is refused. ([E-BUY-313](/kb/rules/e-buy-3/#e-buy-313), [E-BUY-314](/kb/rules/e-buy-3/#e-buy-314), [E-BUY-315](/kb/rules/e-buy-3/#e-buy-315), [E-BUY-317](/kb/rules/e-buy-3/#e-buy-317), [E-BUY-318](/kb/rules/e-buy-3/#e-buy-318), [E-BUY-321](/kb/rules/e-buy-3/#e-buy-321))

### TRD-R-062 Supplier quotation progress and expiry
Status follows section 3.4: ordered quantity (stock units) comes from submitted purchase order lines referencing the quotation line; a daily job expires submitted quotations past validity that are not Stopped and have no submitted order line. ([E-BUY-319](/kb/rules/e-buy-3/#e-buy-319), [E-BUY-320](/kb/rules/e-buy-3/#e-buy-320), [E-BUY-328](/kb/rules/e-buy-3/#e-buy-328), [E-CTL-TRADE-238](/kb/rules/e-ctl-trade-2/#e-ctl-trade-238))

### TRD-R-063 Ordering from a supplier quotation
A purchase order may be drafted only from a submitted quotation whose derived status is not Expired (a partly or fully ordered or Stopped quotation does not derive as Expired), with remaining quantity per line (quantity less the stock quantity on submitted purchase orders divided by the line factor, floor zero), keeping material request and sales order links and filling missing schedule dates from the request. A selling quotation may also be drafted from a supplier quotation using its sale-enabled items. ([E-BUY-021](/kb/rules/e-buy-1/#e-buy-021), [E-BUY-323](/kb/rules/e-buy-3/#e-buy-323), [E-BUY-324](/kb/rules/e-buy-3/#e-buy-324), [E-BUY-325](/kb/rules/e-buy-3/#e-buy-325), [E-BUY-327](/kb/rules/e-buy-3/#e-buy-327))

- A quoted line with zero quantity stays eligible however often it was ordered. The quotation's taxes replace those of the target. ([E-BUY-324](/kb/rules/e-buy-3/#e-buy-324))
- The selling quotation copies no items into a target that already has rows, and the server does not require the supplier quotation to be submitted. ([E-BUY-327](/kb/rules/e-buy-3/#e-buy-327))
- Bulk conversion must apply the same eligibility and line mapping to each selected supplier quotation, taking all eligible lines, and saves each draft with validation and mandatory-field checks off. ([E-BUY-439](/kb/rules/e-buy-4/#e-buy-439))

### 4.10 Supplier scorecard

### TRD-R-064 Scorecard set-up
Standing bands must not overlap and must chain from 0 to at least 100; criteria weights must total 100 (rounded to 2 places); formulas may use only declared variables, max and min, and must evaluate with test values of 0 and 1. ([E-BUY-329](/kb/rules/e-buy-3/#e-buy-329), [E-BUY-330](/kb/rules/e-buy-3/#e-buy-330), [E-BUY-331](/kb/rules/e-buy-3/#e-buy-331), [E-BUY-343](/kb/rules/e-buy-3/#e-buy-343), [E-BUY-344](/kb/rules/e-buy-3/#e-buy-344), [E-BUY-345](/kb/rules/e-buy-3/#e-buy-345), [E-BUY-346](/kb/rules/e-buy-3/#e-buy-346), [E-BUY-350](/kb/rules/e-buy-3/#e-buy-350), [E-BUY-357](/kb/rules/e-buy-3/#e-buy-357))

- Company set-up must create the standard variables and four standings, keeping existing records: Very Poor 0 to 30 (prevents requests and orders), Poor 30 to 50 (warns on both), Average 50 to 80 and Excellent 80 to 100 (no restriction). ([E-BUY-343](/kb/rules/e-buy-3/#e-buy-343))

### TRD-R-065 Evaluation periods
Periods are generated from the supplier's creation date, per week, month or year, only when they ended before today, without overlap with submitted periods, and are submitted at once; generating them needs write permission on the supplier. Each variable value is computed, each criterion score is the formula result clamped from 0 to its maximum score, and the period score is the sum of score x weight / maximum. ([E-BUY-341](/kb/rules/e-buy-3/#e-buy-341), [E-BUY-342](/kb/rules/e-buy-3/#e-buy-342), [E-BUY-347](/kb/rules/e-buy-3/#e-buy-347), [E-BUY-348](/kb/rules/e-buy-3/#e-buy-348), [E-BUY-351](/kb/rules/e-buy-3/#e-buy-351), [E-BUY-352](/kb/rules/e-buy-3/#e-buy-352), [E-BUY-353](/kb/rules/e-buy-3/#e-buy-353), [E-BUY-355](/kb/rules/e-buy-3/#e-buy-355), [E-BUY-356](/kb/rules/e-buy-3/#e-buy-356))

- A week ends six days after its start, a month on the last day of the start month (so the first may be short), a year the day before the same date a year later. After an overlapping candidate, generation resumes after the latest overlapping end date; cancelled or deleted periods are generated again. ([E-BUY-341](/kb/rules/e-buy-3/#e-buy-341), [E-BUY-342](/kb/rules/e-buy-3/#e-buy-342))
- A period copies each criterion's maximum score and formula at creation and its weight from the scorecard; values are computed at validation and again at submission. An end date before the start date is refused. ([E-BUY-347](/kb/rules/e-buy-3/#e-buy-347), [E-BUY-356](/kb/rules/e-buy-3/#e-buy-356))

### TRD-R-066 Total score and standing
Total score = round(100 x sum of weighted period scores / sum of weighted maxima, 1), 100 when the denominator is not positive, using a configurable weighting function of the period number (newest first, from 0). A score is in a band when at least its minimum and below its maximum; the top band includes its upper end. The matching standing sets status and the four switches (warn or prevent for requests and orders) on the supplier, and notifies on change. A daily job refreshes scorecards one by one, isolating failures; only a scorecard that gains a new period is recalculated. Deleting a scorecard clears the switches. ([E-BUY-332](/kb/rules/e-buy-3/#e-buy-332), [E-BUY-333](/kb/rules/e-buy-3/#e-buy-333), [E-BUY-334](/kb/rules/e-buy-3/#e-buy-334), [E-BUY-335](/kb/rules/e-buy-3/#e-buy-335), [E-BUY-336](/kb/rules/e-buy-3/#e-buy-336), [E-BUY-337](/kb/rules/e-buy-3/#e-buy-337), [E-BUY-339](/kb/rules/e-buy-3/#e-buy-339), [E-BUY-340](/kb/rules/e-buy-3/#e-buy-340), [E-BUY-354](/kb/rules/e-buy-3/#e-buy-354))

- Only submitted periods count. The default weighting is score x max(0, min(1, (12 - period number) / 12)), so periods numbered 12 or more weigh nothing. ([E-BUY-332](/kb/rules/e-buy-3/#e-buy-332))
- When several bands contain the score the last one in the table wins; when none does, the previous standing and switches are kept. ([E-BUY-333](/kb/rules/e-buy-3/#e-buy-333))

### 4.11 Purchase orders

### TRD-R-067 Schedule dates
The header schedule date is set to the earliest row date; blank rows inherit it; no scheduled date may precede the transaction date (equal allowed); if none exists anywhere the document is refused. Purchase orders and material requests apply this. ([E-CTL-TRADE-089](/kb/rules/e-ctl-trade-1/#e-ctl-trade-089), [E-BUY-031](/kb/rules/e-buy-1/#e-buy-031), [E-BUY-047](/kb/rules/e-buy-1/#e-buy-047))

- When a purchase order is mapped from a supplier quotation, rows linked to a material request row and lacking a date first take that row's schedule date; dates already given are kept. ([E-BUY-047](/kb/rules/e-buy-1/#e-buy-047))

### TRD-R-068 Purchase order validation
A purchase order must: run the shared buying validation; check supplier holds; respect the scorecard (prevent refuses only when a standing exists, warn shows it); refuse closed or held material requests; require a bill of materials and reserve warehouse in old-flow subcontracting and, in new-flow subcontracting, a subcontract-enabled finished good with a bill of materials (on the row or an active default one) and a non-zero finished quantity, whole where its unit demands. ([E-BUY-026](/kb/rules/e-buy-1/#e-buy-026), [E-BUY-029](/kb/rules/e-buy-1/#e-buy-029), [E-BUY-038](/kb/rules/e-buy-1/#e-buy-038), [E-BUY-039](/kb/rules/e-buy-1/#e-buy-039), [E-BUY-040](/kb/rules/e-buy-1/#e-buy-040), [E-BUY-018](/kb/rules/e-buy-1/#e-buy-018), [E-BUY-255](/kb/rules/e-buy-3/#e-buy-255))

- The refusal for Closed or On Hold material requests names each such request; it applies on validation and on cancellation. ([E-BUY-434](/kb/rules/e-buy-4/#e-buy-434))
- Validation must also resolve the payable currency and check the inter-company pairing. ([E-BUY-026](/kb/rules/e-buy-1/#e-buy-026), [E-BUY-030](/kb/rules/e-buy-1/#e-buy-030))

### TRD-R-069 Minimum order quantity
The summed stock quantity of each item across all rows must reach the item's minimum (compared after rounding, equality passes), else the order is refused. On a new order a warning is shown when the item has one stock increment, a non-zero minimum and a positive excess over it below that increment. ([E-BUY-036](/kb/rules/e-buy-1/#e-buy-036), [E-BUY-037](/kb/rules/e-buy-1/#e-buy-037))

### TRD-R-070 References must agree with their sources
Rows from a supplier quotation must match it on supplier, company, currency, project, item, unit and conversion factor; rows from a material request on company and project (and item unless subcontracted); returns skip unit checks. Ordering above a quotation quantity on a draft only warns. ([E-BUY-034](/kb/rules/e-buy-1/#e-buy-034), [E-BUY-046](/kb/rules/e-buy-1/#e-buy-046))

- The same warning is raised when items, quantities or unit factors of a submitted order are changed. ([E-BUY-046](/kb/rules/e-buy-1/#e-buy-046))

### TRD-R-071 Blanket agreements on buying
Linked rows must use a purchasing agreement of the same supplier and currency containing the item. Ordered quantity must not exceed contract quantity x (1 + allowance / 100) less previously ordered; the agreement is locked while checking and the order rate differing from the agreement rate only warns. A zero contract quantity sets no cap, and a row not ticked as against a blanket order has its agreement link and rate cleared. Closed or stopped orders count only received quantity. ([E-BUY-025](/kb/rules/e-buy-1/#e-buy-025), [E-BUY-043](/kb/rules/e-buy-1/#e-buy-043), [E-BUY-044](/kb/rules/e-buy-1/#e-buy-044), [E-BUY-045](/kb/rules/e-buy-1/#e-buy-045), [E-BUY-064](/kb/rules/e-buy-1/#e-buy-064))

### TRD-R-072 Blanket agreements on both sides
Submitted linked orders must update agreement ordered quantities by item under a lock taken in a fixed order, counting delivered or received quantity only for Stopped or Closed orders. Only a permitted, submitted agreement of matching type, party, company, item and currency may be chosen for a quotation or order. ([E-CTL-TRADE-450](/kb/rules/e-ctl-trade-4/#e-ctl-trade-450), [E-CTL-TRADE-461](/kb/rules/e-ctl-trade-4/#e-ctl-trade-461))

Architecture-neutral requirement: rows of several agreements must be locked in sorted order to avoid deadlock. ([E-CTL-TRADE-450](/kb/rules/e-ctl-trade-4/#e-ctl-trade-450), [E-BUY-043](/kb/rules/e-buy-1/#e-buy-043), [E-BUY-064](/kb/rules/e-buy-1/#e-buy-064))

### TRD-R-073 Submitting a purchase order
Submission must update source and planning quantities, recompute requested and ordered bin quantities and subcontracting reservations, check budgets and approval authority, refresh agreements, link an inter-company sales order, refuse on submission a Stopped or Cancelled material request, and optionally create a subcontracting order (new flow, automatic creation on; it is not submitted). ([E-BUY-052](/kb/rules/e-buy-1/#e-buy-052), [E-BUY-059](/kb/rules/e-buy-1/#e-buy-059), [E-BUY-061](/kb/rules/e-buy-1/#e-buy-061), [E-BUY-062](/kb/rules/e-buy-1/#e-buy-062), [E-BUY-063](/kb/rules/e-buy-1/#e-buy-063), [E-BUY-065](/kb/rules/e-buy-1/#e-buy-065), [E-BUY-066](/kb/rules/e-buy-1/#e-buy-066))

- For old-flow subcontracting, the reserved quantity of each supplied raw item and warehouse is the sum, over submitted orders not Closed and received below 100 percent, of max(required - supplied, 0). ([E-BUY-063](/kb/rules/e-buy-1/#e-buy-063))
- Automatic creation is refused when nothing is left to subcontract, and saves the subcontracting order only if the user may create one. ([E-BUY-066](/kb/rules/e-buy-1/#e-buy-066), [E-BUY-088](/kb/rules/e-buy-1/#e-buy-088))

### TRD-R-074 Cancelling a purchase order
Cancellation must reverse those quantities, clear supplier-delivered received quantities and the reciprocal inter-company links. A referenced material request on hold or closed refuses the cancellation. Ledger entries of other documents must not block it. ([E-BUY-053](/kb/rules/e-buy-1/#e-buy-053), [E-BUY-054](/kb/rules/e-buy-1/#e-buy-054), [E-BUY-060](/kb/rules/e-buy-1/#e-buy-060), [E-BUY-065](/kb/rules/e-buy-1/#e-buy-065))

### TRD-R-075 Material request progress and demand
Purchase order submit and cancel must write ordered quantity on each referenced request and quotation row from all submitted order lines (stock units; for a subcontracted request, a line with a finished good counts its finished quantity instead), then request percentage = 100 x sum(min(abs(ordered), abs(requested))) / sum(abs(requested)), 6 places, and request status. Requested bin quantity is the outstanding stock quantity of submitted, not Stopped requests (Material Issue balances are subtracted). ([E-BUY-020](/kb/rules/e-buy-1/#e-buy-020), [E-BUY-054](/kb/rules/e-buy-1/#e-buy-054), [E-BUY-055](/kb/rules/e-buy-1/#e-buy-055), [E-BUY-061](/kb/rules/e-buy-1/#e-buy-061))

### TRD-R-076 Hold, close and reopen a purchase order
Status changes need submit permission and a submitted order, and must be refused if the document changed since loading. The order form asks for a reason before holding and records it as a comment (the status action itself does not require one); closing closes linked new-flow subcontracting orders; leaving Closed rechecks blanket room; bulk close applies only to orders not yet fully received and billed. ([E-BUY-073](/kb/rules/e-buy-1/#e-buy-073), [E-BUY-074](/kb/rules/e-buy-1/#e-buy-074), [E-BUY-075](/kb/rules/e-buy-1/#e-buy-075), [E-BUY-076](/kb/rules/e-buy-1/#e-buy-076), [E-BUY-100](/kb/rules/e-buy-1/#e-buy-100))

- A single change accepts only Draft, Submitted, On Hold or Closed, applies even to a fully received and billed order, and refreshes delivery figures of sales orders linked through drop-ship rows (the bulk action does not). ([E-BUY-076](/kb/rules/e-buy-1/#e-buy-076))
- Bulk action needs write permission on purchase orders and submit permission on each one; it closes orders not Cancelled or Closed and reopens only Closed ones. A status change refreshes requested, ordered and old-flow reserved quantities; reopening does not reopen subcontracting orders. ([E-BUY-074](/kb/rules/e-buy-1/#e-buy-074), [E-BUY-075](/kb/rules/e-buy-1/#e-buy-075))

### TRD-R-077 Changing items of a submitted purchase order
The last-purchase rate, progress quantities and limits (including minimum order quantity and budget) must be recalculated after an item change. A subcontracted new-flow order cannot be changed once a subcontracting order that is not cancelled (a draft counts) exists. ([E-BUY-012](/kb/rules/e-buy-1/#e-buy-012), [E-BUY-050](/kb/rules/e-buy-1/#e-buy-050), [E-BUY-067](/kb/rules/e-buy-1/#e-buy-067), [E-CTL-ACC-257](/kb/rules/e-ctl-acc-3/#e-ctl-acc-257), [E-CTL-ACC-258](/kb/rules/e-ctl-acc-3/#e-ctl-acc-258))

### TRD-R-078 Last purchase rate
Unless disabled, after submit or cancel of a purchase order, receipt or invoice, and after an item change of a submitted purchase order (not returns, internal suppliers or free rows), the system must set each item's last purchase rate: from the newest other purchase when cancelling or when it is strictly later than this document, otherwise this line's company net rate per stock unit, and 0 when cancelling leaves no other purchase. A coded line that needs its own rate but has no conversion factor refuses the submission or item change. Orders are preferred over receipts over invoices on equal dates. ([E-BUY-010](/kb/rules/e-buy-1/#e-buy-010), [E-BUY-011](/kb/rules/e-buy-1/#e-buy-011), [E-BUY-012](/kb/rules/e-buy-1/#e-buy-012), [E-CTL-TRADE-079](/kb/rules/e-ctl-trade-1/#e-ctl-trade-079), [E-CTL-TRADE-080](/kb/rules/e-ctl-trade-1/#e-ctl-trade-080), [E-CTL-TRADE-389](/kb/rules/e-ctl-trade-4/#e-ctl-trade-389))

- When an item is on several rows, the later row's value is kept. ([E-BUY-012](/kb/rules/e-buy-1/#e-buy-012))

### TRD-R-079 Buying price defaults from history
The reprice-from-history action of a purchase order overwrites the price of every coded row from the last purchase other than this order (rate scaled by the row unit factor, divided by the exchange rate, discount carried) or, without history, from the item's cached last rate; rows with neither stay unchanged. ([E-BUY-048](/kb/rules/e-buy-1/#e-buy-048), [E-BUY-049](/kb/rules/e-buy-1/#e-buy-049))

- The margin is cleared, no rounding is applied, and the action runs even when last-rate maintenance is disabled. ([E-BUY-048](/kb/rules/e-buy-1/#e-buy-048))

### TRD-R-080 Supplier set-up checks
One account row per company with non-group, enabled accounts of that company whose currency agrees with existing entries and equals the billing currency or the company currency; group supplier groups refused; a default price list, when set, enabled for buying; a changed primary contact or address linked to the supplier. ([E-BUY-256](/kb/rules/e-buy-3/#e-buy-256), [E-BUY-262](/kb/rules/e-buy-3/#e-buy-262), [E-BUY-263](/kb/rules/e-buy-3/#e-buy-263), [E-BUY-264](/kb/rules/e-buy-3/#e-buy-264), [E-BUY-265](/kb/rules/e-buy-3/#e-buy-265), [E-BUY-266](/kb/rules/e-buy-3/#e-buy-266))

- The payable and advance accounts of one row must share a currency. The billing currency must equal the account currency or a reference company currency: that of the default company when one is set, else of the row company (the account currency check always uses the row company). ([E-BUY-438](/kb/rules/e-buy-4/#e-buy-438), [E-BUY-263](/kb/rules/e-buy-3/#e-buy-263), [E-BUY-264](/kb/rules/e-buy-3/#e-buy-264))
- A series is required when suppliers are named by series. ([E-BUY-262](/kb/rules/e-buy-3/#e-buy-262))

### 4.12 Receiving and billing purchases

### TRD-R-081 Received, accepted and rejected quantities
On receipts and stock-updating invoices: none of the three may be negative outside returns; accepted plus rejected must equal received after rounding; a zero received quantity is filled from the sum; rejected quantity needs a rejected warehouse (filled from the header when the row has none), and a rejected warehouse, when given, must differ from the accepted one. Converted quantities follow TRD-R-006, and accepted warehouse must differ from a source warehouse. ([E-CTL-TRADE-030](/kb/rules/e-ctl-trade-1/#e-ctl-trade-030), [E-CTL-TRADE-056](/kb/rules/e-ctl-trade-1/#e-ctl-trade-056), [E-CTL-TRADE-057](/kb/rules/e-ctl-trade-1/#e-ctl-trade-057), [E-CTL-TRADE-058](/kb/rules/e-ctl-trade-1/#e-ctl-trade-058), [E-CTL-TRADE-059](/kb/rules/e-ctl-trade-1/#e-ctl-trade-059), [E-CTL-TRADE-060](/kb/rules/e-ctl-trade-1/#e-ctl-trade-060), [E-CTL-TRADE-384](/kb/rules/e-ctl-trade-4/#e-ctl-trade-384), [E-CTL-TRADE-386](/kb/rules/e-ctl-trade-4/#e-ctl-trade-386))

### TRD-R-082 Order dates, repeats and capacity on receipt
Posting date must not precede any referenced order date. A stock-updating invoice must not repeat a receipt already made. When a putaway capacity rule exists, the net receipt must fit the free space. ([E-CTL-TRADE-007](/kb/rules/e-ctl-trade-1/#e-ctl-trade-007), [E-CTL-TRADE-383](/kb/rules/e-ctl-trade-4/#e-ctl-trade-383), [E-CTL-TRADE-387](/kb/rules/e-ctl-trade-4/#e-ctl-trade-387))

### TRD-R-083 Receipt and invoice from a purchase order
A submitted order maps to a receipt with rows still open (absolute received plus already mapped below ordered): pending = ordered - received - mapped, excluding supplier-delivered rows. It maps to an invoice with quantity = ordered - billed - already mapped (not below zero) and excludes returns unless they update order billing; a row billed in full quantity but below its amount is still mapped. The exchange rate is replaced by the posting-date rate when that setting is on and no row already comes from a receipt or invoice. Both return unsaved documents and need a submitted order. ([E-BUY-077](/kb/rules/e-buy-1/#e-buy-077), [E-BUY-078](/kb/rules/e-buy-1/#e-buy-078), [E-BUY-079](/kb/rules/e-buy-1/#e-buy-079), [E-BUY-080](/kb/rules/e-buy-1/#e-buy-080), [E-BUY-081](/kb/rules/e-buy-1/#e-buy-081), [E-BUY-082](/kb/rules/e-buy-1/#e-buy-082), [E-CTL-TRADE-023](/kb/rules/e-ctl-trade-1/#e-ctl-trade-023))

- A zero-quantity unit-price row maps only while absent from the target, at quantity zero; a short-billed row whose quantity is already covered also maps at quantity zero. The mapping itself does not refuse a Closed or On Hold order and does not copy the payment terms template to the invoice. ([E-BUY-077](/kb/rules/e-buy-1/#e-buy-077), [E-BUY-078](/kb/rules/e-buy-1/#e-buy-078), [E-BUY-080](/kb/rules/e-buy-1/#e-buy-080), [E-BUY-081](/kb/rules/e-buy-1/#e-buy-081))

### TRD-R-084 Portal and intercompany mapping
A supplier portal user may create an invoice from the order. A supplier that represents a company may produce the matching sales order, and the reverse, but not a mapping in a direction that already exists. Mapping the sales order is refused when no internal customer represents the purchasing company or, outside internal transfers, the price list does not serve both buying and selling. ([E-BUY-041](/kb/rules/e-buy-1/#e-buy-041), [E-BUY-083](/kb/rules/e-buy-1/#e-buy-083), [E-BUY-084](/kb/rules/e-buy-1/#e-buy-084), [E-BUY-085](/kb/rules/e-buy-1/#e-buy-085), [E-BUY-086](/kb/rules/e-buy-1/#e-buy-086))

- The portal invoice is refused unless the user is a portal user of the order's supplier; zero-quantity lines are removed and the rest saved as a draft. ([E-BUY-083](/kb/rules/e-buy-1/#e-buy-083))
- A purchase order with an inter-company reference is refused unless that sales order's company is represented by this supplier and its customer represents the purchasing company; without a reference, an internal supplier must list the purchasing company as allowed. ([E-BUY-041](/kb/rules/e-buy-1/#e-buy-041))

### TRD-R-085 Subcontracting hand-off
A purchase order for services may be turned into a subcontracting order for finished goods, only for quantities not yet subcontracted, with goods = available service quantity / (service per finished unit), rounded at the order quantity precision. ([E-BUY-022](/kb/rules/e-buy-1/#e-buy-022), [E-BUY-023](/kb/rules/e-buy-1/#e-buy-023), [E-BUY-087](/kb/rules/e-buy-1/#e-buy-087), [E-BUY-088](/kb/rules/e-buy-1/#e-buy-088), [E-BUY-089](/kb/rules/e-buy-1/#e-buy-089), [E-BUY-090](/kb/rules/e-buy-1/#e-buy-090), [E-BUY-091](/kb/rules/e-buy-1/#e-buy-091))

- Mapping fails unless the purchase order is submitted; a service line without a finished item is refused. ([E-BUY-089](/kb/rules/e-buy-1/#e-buy-089), [E-BUY-090](/kb/rules/e-buy-1/#e-buy-090))
- A fully subcontracted order is refused. The result is saved only when saving or submitting is requested and the user may create it; a failed submission leaves the draft with a comment. ([E-BUY-088](/kb/rules/e-buy-1/#e-buy-088))

### 4.13 Drop shipment

### TRD-R-086 Drop-ship rows
A row delivered by the supplier must name the supplier on save and update; it needs no warehouse, reserves no stock and is excluded from delivery and pick mapping. Purchase orders built for it carry the customer's delivery address. ([E-SELL-ORDER-346](/kb/rules/e-sell-order-3/#e-sell-order-346), [E-SELL-ORDER-337](/kb/rules/e-sell-order-3/#e-sell-order-337), [E-SELL-ORDER-362](/kb/rules/e-sell-order-3/#e-sell-order-362), [E-SELL-ORDER-392](/kb/rules/e-sell-order-4/#e-sell-order-392), [E-SELL-ORDER-412](/kb/rules/e-sell-order-4/#e-sell-order-412), [E-SELL-ORDER-422](/kb/rules/e-sell-order-4/#e-sell-order-422))

### TRD-R-087 Confirming direct delivery
On a submitted purchase order only supplier-delivered rows may have received quantity edited directly, by a user with write access to that field. Each change must be non-zero, not reduce below zero received nor exceed the unreceived quantity (exact exhaustion allowed). The order received percentage, status and linked sales delivery figures are then updated. ([E-BUY-068](/kb/rules/e-buy-1/#e-buy-068), [E-BUY-069](/kb/rules/e-buy-1/#e-buy-069), [E-BUY-070](/kb/rules/e-buy-1/#e-buy-070), [E-BUY-071](/kb/rules/e-buy-1/#e-buy-071), [E-BUY-101](/kb/rules/e-buy-1/#e-buy-101))

- An empty selection, a row that is not on the order and a user without write permission on the order are refused. ([E-BUY-067](/kb/rules/e-buy-1/#e-buy-067), [E-BUY-068](/kb/rules/e-buy-1/#e-buy-068))

### TRD-R-088 Sales delivery from purchases
The delivered quantity of a drop-ship order row is the total received stock quantity on submitted linked purchase lines divided by the sales conversion factor, rounded; delivered percentage (over all order rows, unchanged when their total quantity is zero) caps each row at its quantity, so over-delivery on one row cannot offset another. ([E-SELL-ORDER-365](/kb/rules/e-sell-order-3/#e-sell-order-365), [E-SELL-ORDER-366](/kb/rules/e-sell-order-3/#e-sell-order-366), [E-BUY-072](/kb/rules/e-buy-1/#e-buy-072))

### 4.14 Over-fulfilment limits

### TRD-R-089 Where limits apply
A limit must be checked only for submitted target rows where achieved exceeds reference, for quantity on stock items, bundle parents and subcontracted finished goods (installation on all items), and for amounts on any item. Quantity returns for installation reduce the reference. A warning-only configuration may instead warn on drafts. ([E-CTL-TRADE-252](/kb/rules/e-ctl-trade-3/#e-ctl-trade-252), [E-CTL-TRADE-253](/kb/rules/e-ctl-trade-3/#e-ctl-trade-253), [E-CTL-TRADE-254](/kb/rules/e-ctl-trade-3/#e-ctl-trade-254), [E-CTL-TRADE-258](/kb/rules/e-ctl-trade-3/#e-ctl-trade-258))

### TRD-R-090 Allowance and refusal
The allowance is the item's percentage when non-zero, else the global one: delivery or receipt allowance (stock setting) for quantities, over-billing allowance (accounts setting) for amounts. Overflow = (target - reference) / reference x 100. Refuse only when overflow exceeds the allowance by more than 0.01; maximum = reference x (100 + allowance) / 100. A holder of the configured quantity or billing bypass role gets a warning instead. Amount violations are exempt for internal customers on sales invoices and deliveries and internal suppliers on purchase invoices and receipts; quantity violations never are. A configuration without allowances refuses any excess above 0.01. ([E-CTL-TRADE-254](/kb/rules/e-ctl-trade-3/#e-ctl-trade-254), [E-CTL-TRADE-255](/kb/rules/e-ctl-trade-3/#e-ctl-trade-255), [E-CTL-TRADE-256](/kb/rules/e-ctl-trade-3/#e-ctl-trade-256), [E-CTL-TRADE-257](/kb/rules/e-ctl-trade-3/#e-ctl-trade-257))

### TRD-R-091 Over-ordering against material requests
Ordering beyond a material request follows the item's over-order allowance or the buying setting, with no bypass role; an excess more than 0.01 percentage points above the allowance is refused. ([E-BUY-057](/kb/rules/e-buy-1/#e-buy-057))

### TRD-R-092 Picking and installation allowances
Over-picking is limited by the over-picking allowance and over-installation by the item or global quantity allowance, without bypass. ([E-SELL-ORDER-367](/kb/rules/e-sell-order-3/#e-sell-order-367), [E-SELL-ORDER-084](/kb/rules/e-sell-order-1/#e-sell-order-084))

### 4.15 Returns

### TRD-R-093 Return header checks
A return that names an original must find it among documents of the same type and match the party (customer on sales invoices and delivery notes, supplier otherwise), and, for a submitted original of the same company, must not be earlier in date and time, must use the same currency and conversion rate. A sales invoice return may move stock only if the original did. A consolidated point-of-sale invoice cannot be returned. ([E-CTL-TRADE-093](/kb/rules/e-ctl-trade-1/#e-ctl-trade-093), [E-CTL-TRADE-096](/kb/rules/e-ctl-trade-1/#e-ctl-trade-096), [E-CTL-TRADE-097](/kb/rules/e-ctl-trade-1/#e-ctl-trade-097), [E-CTL-TRADE-098](/kb/rules/e-ctl-trade-1/#e-ctl-trade-098), [E-CTL-TRADE-099](/kb/rules/e-ctl-trade-1/#e-ctl-trade-099), [E-CTL-TRADE-100](/kb/rules/e-ctl-trade-1/#e-ctl-trade-100), [E-CTL-TRADE-101](/kb/rules/e-ctl-trade-1/#e-ctl-trade-101), [E-CTL-TRADE-122](/kb/rules/e-ctl-trade-2/#e-ctl-trade-122))

### TRD-R-094 Return rows
Return rows must have negative quantities (at least one must count), a warehouse when they move stock items, and, on a delivery return or a row explicitly linked to an original row, an item that exists in the original (an unlinked unmatched row on other documents only warns). A positive value in any checked column is refused. On a delivery note or sales invoice with a matched original price, the rate must not exceed the original price per stock unit converted to the return unit (not applied under moving-average valuation or to point-of-sale invoices). ([E-CTL-TRADE-103](/kb/rules/e-ctl-trade-1/#e-ctl-trade-103), [E-CTL-TRADE-104](/kb/rules/e-ctl-trade-1/#e-ctl-trade-104), [E-CTL-TRADE-105](/kb/rules/e-ctl-trade-1/#e-ctl-trade-105), [E-CTL-TRADE-106](/kb/rules/e-ctl-trade-1/#e-ctl-trade-106), [E-CTL-TRADE-112](/kb/rules/e-ctl-trade-1/#e-ctl-trade-112), [E-CTL-TRADE-514](/kb/rules/e-ctl-trade-5/#e-ctl-trade-514), [E-CTL-TRADE-515](/kb/rules/e-ctl-trade-5/#e-ctl-trade-515))

### TRD-R-095 Quantity still returnable
The system must total submitted earlier returns of the same type against the original, by item and original row, and refuse a return that takes accumulated absolute quantity above the original: per column quantity, received and rejected (rejected-warehouse returns compare against original rejected quantity); equality passes, and a zero row with nothing left is refused as already returned. Rows billed without stock compare in row units, with the original quantity in row units rounded down to the field precision. Delivery returns also check item-wide totals and bundle components. ([E-CTL-TRADE-102](/kb/rules/e-ctl-trade-1/#e-ctl-trade-102), [E-CTL-TRADE-107](/kb/rules/e-ctl-trade-1/#e-ctl-trade-107), [E-CTL-TRADE-108](/kb/rules/e-ctl-trade-1/#e-ctl-trade-108), [E-CTL-TRADE-109](/kb/rules/e-ctl-trade-1/#e-ctl-trade-109), [E-CTL-TRADE-110](/kb/rules/e-ctl-trade-1/#e-ctl-trade-110), [E-CTL-TRADE-111](/kb/rules/e-ctl-trade-1/#e-ctl-trade-111), [E-CTL-TRADE-113](/kb/rules/e-ctl-trade-1/#e-ctl-trade-113), [E-CTL-TRADE-114](/kb/rules/e-ctl-trade-1/#e-ctl-trade-114), [E-CTL-TRADE-115](/kb/rules/e-ctl-trade-1/#e-ctl-trade-115), [E-CTL-TRADE-116](/kb/rules/e-ctl-trade-1/#e-ctl-trade-116), [E-CTL-TRADE-117](/kb/rules/e-ctl-trade-1/#e-ctl-trade-117), [E-CTL-TRADE-512](/kb/rules/e-ctl-trade-5/#e-ctl-trade-512), [E-CTL-TRADE-513](/kb/rules/e-ctl-trade-5/#e-ctl-trade-513))

### TRD-R-096 Stock availability for purchase returns
For a stock-moving purchase return to a warehouse other than the original accepted or rejected ones, on untracked FIFO or LIFO items, the quantity available in that warehouse at the return rate (rounded to 9 places) must cover the return, else refuse. ([E-CTL-TRADE-094](/kb/rules/e-ctl-trade-1/#e-ctl-trade-094), [E-CTL-TRADE-095](/kb/rules/e-ctl-trade-1/#e-ctl-trade-095))

### TRD-R-097 Creating a return from the original
The system must create a return only from a submitted original the user can read, into a target they may create, with negative quantities of what remains (computed per side, converted into a usable unit, switching the row to stock units if the unit cannot express it), negated payment schedule amounts, pricing rules cleared and ignored, a link to the original and copies of links to orders and receipts. Rejected-quantity returns use the rejected warehouse and are refused when nothing remains. Charges typed Actual are negated and withholding settings are carried over. On invoice returns advances are removed and automatic allocation is off; on sales returns a configured company sales return warehouse replaces the row warehouse. ([E-CTL-TRADE-120](/kb/rules/e-ctl-trade-1/#e-ctl-trade-120), [E-CTL-TRADE-121](/kb/rules/e-ctl-trade-2/#e-ctl-trade-121), [E-CTL-TRADE-123](/kb/rules/e-ctl-trade-2/#e-ctl-trade-123), [E-CTL-TRADE-124](/kb/rules/e-ctl-trade-2/#e-ctl-trade-124), [E-CTL-TRADE-125](/kb/rules/e-ctl-trade-2/#e-ctl-trade-125), [E-CTL-TRADE-126](/kb/rules/e-ctl-trade-2/#e-ctl-trade-126), [E-CTL-TRADE-130](/kb/rules/e-ctl-trade-2/#e-ctl-trade-130), [E-CTL-TRADE-131](/kb/rules/e-ctl-trade-2/#e-ctl-trade-131), [E-CTL-TRADE-132](/kb/rules/e-ctl-trade-2/#e-ctl-trade-132), [E-CTL-TRADE-133](/kb/rules/e-ctl-trade-2/#e-ctl-trade-133), [E-CTL-TRADE-134](/kb/rules/e-ctl-trade-2/#e-ctl-trade-134), [E-CTL-TRADE-135](/kb/rules/e-ctl-trade-2/#e-ctl-trade-135))

### TRD-R-098 Serial and batch tracking on returns
Return rows must carry the original serials or batches; mapping removes serials already returned through the direct serial fields (those returned through bundles are not subtracted, and when none would remain the copied original list is kept); expiry and ownership rules apply (a standalone delivery note or stock-updating sales invoice return with a serial assigned to another customer is refused). Allocation itself belongs to inventory. ([E-CTL-TRADE-136](/kb/rules/e-ctl-trade-2/#e-ctl-trade-136), [E-CTL-TRADE-137](/kb/rules/e-ctl-trade-2/#e-ctl-trade-137), [E-CTL-TRADE-139](/kb/rules/e-ctl-trade-2/#e-ctl-trade-139), [E-CTL-TRADE-152](/kb/rules/e-ctl-trade-2/#e-ctl-trade-152), [E-CTL-TRADE-153](/kb/rules/e-ctl-trade-2/#e-ctl-trade-153), [E-CTL-TRADE-154](/kb/rules/e-ctl-trade-2/#e-ctl-trade-154), [E-CTL-TRADE-168](/kb/rules/e-ctl-trade-2/#e-ctl-trade-168))

### TRD-R-099 Valuation of returns
Stock returns must be valued from the original transaction, not the current price (except that a linked delivery or invoice return of an untracked Moving Average item first takes the current valuation); standalone stock-updating purchase invoice returns with a non-positive entered rate take the current valuation rate, and a standalone return of an expired batch may be set to zero cost by setting. Details belong to inventory valuation. ([E-CTL-TRADE-018](/kb/rules/e-ctl-trade-1/#e-ctl-trade-018), [E-CTL-TRADE-138](/kb/rules/e-ctl-trade-2/#e-ctl-trade-138), [E-CTL-TRADE-139](/kb/rules/e-ctl-trade-2/#e-ctl-trade-139), [E-CTL-TRADE-140](/kb/rules/e-ctl-trade-2/#e-ctl-trade-140), [E-CTL-TRADE-141](/kb/rules/e-ctl-trade-2/#e-ctl-trade-141), [E-CTL-TRADE-142](/kb/rules/e-ctl-trade-2/#e-ctl-trade-142), [E-CTL-TRADE-143](/kb/rules/e-ctl-trade-2/#e-ctl-trade-143), [E-CTL-TRADE-194](/kb/rules/e-ctl-trade-2/#e-ctl-trade-194), [E-CTL-TRADE-197](/kb/rules/e-ctl-trade-2/#e-ctl-trade-197), [E-CTL-TRADE-516](/kb/rules/e-ctl-trade-5/#e-ctl-trade-516))

### TRD-R-100 Refund rows and effect on orders
A sales or point-of-sale invoice return mapping must produce refund payment rows that negate each original tender net of change, allocating the change first to the cash row on the change account (then any row on that account, then any cash row). A purchase invoice return negates the paid amount and clears the payment terms and schedule. Returns update billed and delivered or received progress of the source documents and orders according to the update-billed flags, and are excluded from the order hold and closed gates. ([E-CTL-TRADE-127](/kb/rules/e-ctl-trade-2/#e-ctl-trade-127), [E-CTL-TRADE-128](/kb/rules/e-ctl-trade-2/#e-ctl-trade-128), [E-CTL-TRADE-129](/kb/rules/e-ctl-trade-2/#e-ctl-trade-129), [E-CTL-TRADE-191](/kb/rules/e-ctl-trade-2/#e-ctl-trade-191), [E-CTL-TRADE-077](/kb/rules/e-ctl-trade-1/#e-ctl-trade-077), [E-CTL-TRADE-248](/kb/rules/e-ctl-trade-3/#e-ctl-trade-248))

## 5. Calculations in full

Precisions below are assumed to be 3 places for quantities and 2 for money; in the system they are configurable per field.

### 5.1 Progress percentage

An order has two rows, 10 and 5 units. Delivered so far: 12 on the first, 0 on the second. The first row is capped at 10, so percentage = (10 + 0) / (10 + 5) x 100 = 66.666667 (6 places, ties to even). It is below 99.999999, so it stays; the keyword is Partly. The excess of 2 on the first row does not count toward the second ([E-CTL-TRADE-261](/kb/rules/e-ctl-trade-3/#e-ctl-trade-261), [E-CTL-TRADE-262](/kb/rules/e-ctl-trade-3/#e-ctl-trade-262)). If billing is 0 percent, the order status is To Deliver and Bill ([E-CTL-TRADE-239](/kb/rules/e-ctl-trade-2/#e-ctl-trade-239)).

### 5.2 Over-delivery allowance

Order row 100 units, allowance 5 percent. Cumulative delivery 105: overflow = (105 - 100) / 100 x 100 = 5.00, which does not exceed 5 by more than 0.01, so it is accepted. Cumulative delivery 105.02: overflow 5.02, which exceeds the allowance by 0.02, so it is refused; maximum allowed = 100 x (100 + 5) / 100 = 105 and the reduction required is 0.02 ([E-CTL-TRADE-256](/kb/rules/e-ctl-trade-3/#e-ctl-trade-256)). A user with the bypass role would get a warning instead ([E-CTL-TRADE-256](/kb/rules/e-ctl-trade-3/#e-ctl-trade-256), [E-CTL-TRADE-257](/kb/rules/e-ctl-trade-3/#e-ctl-trade-257)).

### 5.3 Credit exposure

Effective limit 500,000 ([E-SELL-ORDER-042](/kb/rules/e-sell-order-1/#e-sell-order-042)). Ledger balance 200,000. A submitted order of 150,000 is 30 percent billed: unbilled = 150,000 x (100 - 30) / 100 = 105,000. No unreferenced deliveries. A new order of 200,000 is submitted and now counts as a submitted order: exposure = 200,000 + 105,000 + 200,000 = 505,000 ([E-SELL-ORDER-043](/kb/rules/e-sell-order-1/#e-sell-order-043), [E-SELL-ORDER-044](/kb/rules/e-sell-order-1/#e-sell-order-044)). The limit is strictly below the exposure, so submission is refused unless the user is a credit controller ([E-SELL-ORDER-048](/kb/rules/e-sell-order-1/#e-sell-order-048), [E-SELL-ORDER-049](/kb/rules/e-sell-order-1/#e-sell-order-049)). With exposure exactly 500,000 it passes.

### 5.4 Return that cannot stay in its unit

The original row sold 2 boxes of 12 (24 stock units) at 600 per box. An earlier return took 5 stock units. Remaining = 24 - 5 = 19 stock units. In boxes 19 / 12 = 1.583 (3 places), which converts back to 18.996, not 19. The row therefore switches to stock units: quantity -19, factor 1, rate 600 / 12 = 50.00 ([E-CTL-TRADE-120](/kb/rules/e-ctl-trade-1/#e-ctl-trade-120), [E-CTL-TRADE-121](/kb/rules/e-ctl-trade-2/#e-ctl-trade-121)).

### 5.5 Received quantity at goods receipt

Accepted 90, rejected 10, factor 12.5, received left at zero. Received = round(90 + 10) = 100. Stock quantity = 90 x 12.5 = 1125. Received stock quantity = 100 x 12.5 = 1250. Accepted plus rejected equals received, so the check passes ([E-CTL-TRADE-056](/kb/rules/e-ctl-trade-1/#e-ctl-trade-056), [E-CTL-TRADE-058](/kb/rules/e-ctl-trade-1/#e-ctl-trade-058), [E-CTL-TRADE-060](/kb/rules/e-ctl-trade-1/#e-ctl-trade-060)).

### 5.6 Commission and incentives

Rows of 40,000 (commission granted) and 10,000 (not granted). Eligible amount 40,000. Partner rate 5 percent: commission 2,000 ([E-CTL-TRADE-175](/kb/rules/e-ctl-trade-2/#e-ctl-trade-175)). Sales team 60 and 40 percent: allocations 24,000 and 16,000. Member rates 2 and 3 percent: incentives 480 and 480 ([E-CTL-TRADE-176](/kb/rules/e-ctl-trade-2/#e-ctl-trade-176)).

### 5.7 Scorecard score

Two periods, newest first: period 0 scored 80, period 1 scored 60. Suppose the configured weighting is score x (12 - period number) / 12. Achieved = 80 + 55 = 135. Maximum = 100 + 91.6667 = 191.6667. Score = 100 x 135 / 191.6667 = 70.4 (one decimal) ([E-BUY-332](/kb/rules/e-buy-3/#e-buy-332)). With the installed standings, 70.4 is Average, which restricts nothing ([E-BUY-334](/kb/rules/e-buy-3/#e-buy-334), [E-BUY-343](/kb/rules/e-buy-3/#e-buy-343)).

### 5.8 Drop-ship delivery

Order rows A 10 and B 10, both supplier-delivered, sales factor 1. Purchases report 12 received against A and 5 against B. A counts 10, B counts 5: delivered = 15 / 20 = 75 percent ([E-SELL-ORDER-365](/kb/rules/e-sell-order-3/#e-sell-order-365), [E-BUY-072](/kb/rules/e-buy-1/#e-buy-072)). The purchase order side allows at most the ordered quantity per confirmation ([E-BUY-069](/kb/rules/e-buy-1/#e-buy-069)).

## 6. Settings

| Setting (neutral name) | Values and default | Effect | Rules |
|---|---|---|---|
| Allow negative rates (selling, buying) | on/off, off | Permits negative item rates | [E-CTL-TRADE-250](/kb/rules/e-ctl-trade-3/#e-ctl-trade-250), [E-SELL-REST-020](/kb/rules/e-sell-rest-1/#e-sell-rest-020) |
| Allow repeated items (selling, buying) | on/off, off | Drops the duplicate row refusal | [E-CTL-TRADE-207](/kb/rules/e-ctl-trade-2/#e-ctl-trade-207), [E-BUY-017](/kb/rules/e-buy-1/#e-buy-017), [E-SELL-REST-019](/kb/rules/e-sell-rest-1/#e-sell-rest-019) |
| Allow zero quantity (quotation, order, purchase order, supplier quotation, request) | on/off, off | Unit-price rows | [E-SELL-REST-022](/kb/rules/e-sell-rest-1/#e-sell-rest-022), [E-BUY-222](/kb/rules/e-buy-2/#e-buy-222), [E-BUY-313](/kb/rules/e-buy-3/#e-buy-313) |
| Allow sales order from expired quotation | on/off, off | Skips the expiry refusal | [E-SELL-ORDER-312](/kb/rules/e-sell-order-3/#e-sell-order-312), [E-SELL-REST-021](/kb/rules/e-sell-rest-1/#e-sell-rest-021) |
| Allow several orders per customer purchase order | on/off, off | Refusal becomes warning | [E-SELL-ORDER-335](/kb/rules/e-sell-order-3/#e-sell-order-335) |
| Quotation validity days | number | Default validity date | [E-SELL-ORDER-296](/kb/rules/e-sell-order-3/#e-sell-order-296) |
| Maintain same rate (selling, buying) | on/off, off; action Stop (default) or Warn; override role | Source-rate consistency | [E-SELL-REST-018](/kb/rules/e-sell-rest-1/#e-sell-rest-018), [E-SELL-ORDER-342](/kb/rules/e-sell-order-3/#e-sell-order-342), [E-BUY-035](/kb/rules/e-buy-1/#e-buy-035) |
| Validate selling price | on/off, off | Price floor | [E-CTL-TRADE-183](/kb/rules/e-ctl-trade-2/#e-ctl-trade-183), [E-CTL-TRADE-184](/kb/rules/e-ctl-trade-2/#e-ctl-trade-184) |
| Maximum discount per item | percentage on item | Discount cap | [E-CTL-TRADE-181](/kb/rules/e-ctl-trade-2/#e-ctl-trade-181) |
| Over-delivery or receipt allowance (stock and item) | percentage | Quantity limits | [E-CTL-TRADE-255](/kb/rules/e-ctl-trade-3/#e-ctl-trade-255), [E-CTL-TRADE-256](/kb/rules/e-ctl-trade-3/#e-ctl-trade-256) |
| Over-billing allowance (accounts and item) | percentage | Amount limits and billable rows | [E-CTL-TRADE-256](/kb/rules/e-ctl-trade-3/#e-ctl-trade-256), [E-SELL-ORDER-398](/kb/rules/e-sell-order-4/#e-sell-order-398) |
| Over-order allowance (buying and item) | decimal, no default | Material request limit | [E-BUY-057](/kb/rules/e-buy-1/#e-buy-057) |
| Over-picking allowance | percentage | Pick limit | [E-SELL-ORDER-367](/kb/rules/e-sell-order-3/#e-sell-order-367) |
| Blanket agreement allowance (selling, buying) | percentage; buying default 0, selling none | Agreement ceiling | [E-SELL-REST-022](/kb/rules/e-sell-rest-1/#e-sell-rest-022), [E-BUY-044](/kb/rules/e-buy-1/#e-buy-044) |
| Bypass roles for over-delivery, over-receipt and over-billing | role | Warning instead of refusal | [E-CTL-TRADE-256](/kb/rules/e-ctl-trade-3/#e-ctl-trade-256) |
| Credit controller role | role | Override of credit limit | [E-SELL-ORDER-049](/kb/rules/e-sell-order-1/#e-sell-order-049) |
| Credit limit, bypass at order | per customer or group and company; company default | Exposure ceiling and check points | [E-SELL-ORDER-042](/kb/rules/e-sell-order-1/#e-sell-order-042), [E-SELL-ORDER-268](/kb/rules/e-sell-order-3/#e-sell-order-268) |
| Overdue billing threshold, bypass role, enable switch | amount, role, on/off | Blocks invoicing of overdue customers | [E-SELL-ORDER-051](/kb/rules/e-sell-order-1/#e-sell-order-051), [E-SELL-ORDER-052](/kb/rules/e-sell-order-1/#e-sell-order-052) |
| Returned units not reserved again | on/off, off | Reserved quantity formula | [E-CTL-TRADE-439](/kb/rules/e-ctl-trade-4/#e-ctl-trade-439), [E-SELL-REST-021](/kb/rules/e-sell-rest-1/#e-sell-rest-021) |
| Zero cost for expired batch on standalone return | on/off, off | Return valuation | [E-CTL-TRADE-139](/kb/rules/e-ctl-trade-2/#e-ctl-trade-139), [E-SELL-REST-021](/kb/rules/e-sell-rest-1/#e-sell-rest-021) |
| Sales return warehouse | warehouse on company | Overrides return receiving location | [E-CTL-TRADE-134](/kb/rules/e-ctl-trade-2/#e-ctl-trade-134), [E-CTL-TRADE-135](/kb/rules/e-ctl-trade-2/#e-ctl-trade-135) |
| Enable stock reservation; reserve automatically | on/off | Reservation features | [E-SELL-ORDER-331](/kb/rules/e-sell-order-3/#e-sell-order-331), [E-SELL-ORDER-372](/kb/rules/e-sell-order-4/#e-sell-order-372) |
| Enable proforma invoices; print format; email template | off by default | Proforma feature | [E-SELL-REST-023](/kb/rules/e-sell-rest-1/#e-sell-rest-023), [E-SELL-ORDER-249](/kb/rules/e-sell-order-3/#e-sell-order-249) |
| Enable commission tracking | off by default | Shows commission sections | [E-SELL-REST-023](/kb/rules/e-sell-rest-1/#e-sell-rest-023) |
| Bulk delivery cut-off date | on/off, off | Date prompt for bulk delivery | [E-SELL-ORDER-384](/kb/rules/e-sell-order-4/#e-sell-order-384) |
| Sales order or delivery note required | No or Yes, no default | Declared here; enforcement belongs to invoicing | [E-SELL-REST-017](/kb/rules/e-sell-rest-1/#e-sell-rest-017) |
| Purchase order or receipt required | No or Yes | Declared here; enforcement belongs to invoicing | [E-BUY-109](/kb/rules/e-buy-1/#e-buy-109) |
| Disable last purchase rate | on/off, off | No last-rate updates or history rate refresh; the reprice-from-history action still runs | [E-BUY-012](/kb/rules/e-buy-1/#e-buy-012), [E-BUY-048](/kb/rules/e-buy-1/#e-buy-048), [E-BUY-110](/kb/rules/e-buy-1/#e-buy-110) |
| Use posting-date exchange rate | on/off, off | Replaces the mapped rate | [E-CTL-TRADE-023](/kb/rules/e-ctl-trade-1/#e-ctl-trade-023), [E-BUY-079](/kb/rules/e-buy-1/#e-buy-079) |
| Auto-create subcontracting order | on/off, off | On purchase order submit | [E-BUY-066](/kb/rules/e-buy-1/#e-buy-066) |
| Bill for rejected quantity; value rejected material | on (default) / off (default) | Billing and valuation of rejections | [E-BUY-109](/kb/rules/e-buy-1/#e-buy-109), [E-BUY-110](/kb/rules/e-buy-1/#e-buy-110), [E-BUY-003](/kb/rules/e-buy-1/#e-buy-003) |
| Supplier naming, customer naming | name, series, automatic; default name | Identifiers | [E-BUY-256](/kb/rules/e-buy-3/#e-buy-256), [E-SELL-REST-015](/kb/rules/e-sell-rest-1/#e-sell-rest-015) |
| Scorecard switches per standing | warn or prevent, requests and orders | Restricts sourcing | [E-BUY-333](/kb/rules/e-buy-3/#e-buy-333) |
| Allow unit restriction | on/off | Restricts units to item conversions | [E-CTL-TRADE-381](/kb/rules/e-ctl-trade-4/#e-ctl-trade-381) |

## 7. Architecture-neutral requirements

All items here are architecture-neutral requirements.

- Submitting or cancelling a document must apply its quantity, status, reservation, limit and link effects atomically; any refusal rolls back all ([E-SELL-ORDER-347](/kb/rules/e-sell-order-3/#e-sell-order-347), [E-CTL-TRADE-248](/kb/rules/e-ctl-trade-3/#e-ctl-trade-248)).
- Progress figures must be recomputed from the set of submitted linked rows, not incremented, so that repeating a computation gives the same result. Line removal must recount ([E-CTL-TRADE-259](/kb/rules/e-ctl-trade-3/#e-ctl-trade-259), [E-BUY-060](/kb/rules/e-buy-1/#e-buy-060), [E-SELL-ORDER-345](/kb/rules/e-sell-order-3/#e-sell-order-345)).
- Status changes requested by users must be refused if the document changed since it was read ([E-SELL-ORDER-358](/kb/rules/e-sell-order-3/#e-sell-order-358), [E-BUY-073](/kb/rules/e-buy-1/#e-buy-073)).
- Blanket agreements and supplier quotations from the portal must be locked while checked; several locks are taken in a fixed order ([E-CTL-TRADE-450](/kb/rules/e-ctl-trade-4/#e-ctl-trade-450), [E-BUY-043](/kb/rules/e-buy-1/#e-buy-043), [E-BUY-245](/kb/rules/e-buy-3/#e-buy-245)).
- Stock posting locks balance records in a fixed order before changing them ([E-CTL-TRADE-397](/kb/rules/e-ctl-trade-4/#e-ctl-trade-397)).
- Cancellation must not be blocked by ledger records of other documents, and ledger reversal follows voucher identity ([E-BUY-053](/kb/rules/e-buy-1/#e-buy-053), [E-SELL-ORDER-353](/kb/rules/e-sell-order-3/#e-sell-order-353)).
- Stock returns are valued from the original transaction, so later price changes must not alter a return ([E-CTL-TRADE-138](/kb/rules/e-ctl-trade-2/#e-ctl-trade-138), [E-CTL-TRADE-197](/kb/rules/e-ctl-trade-2/#e-ctl-trade-197)).
- Daily jobs (quotation expiry, scorecard refresh) must be safe to rerun, and one failing record must not stop the others ([E-SELL-ORDER-321](/kb/rules/e-sell-order-3/#e-sell-order-321), [E-BUY-328](/kb/rules/e-buy-3/#e-buy-328), [E-BUY-339](/kb/rules/e-buy-3/#e-buy-339)).
- Comments and history record status changes and direct-delivery edits ([E-CTL-TRADE-233](/kb/rules/e-ctl-trade-2/#e-ctl-trade-233), [E-BUY-070](/kb/rules/e-buy-1/#e-buy-070)).

## 8. India

- [India] When purchase input tax credit is ineligible on a row, the valuation rate of a stock row (with perpetual inventory) or fixed asset row is increased by the ineligible GST amounts divided by stock quantity (negated on returns), without rounding. It applies to Indian registered companies and not to opening entries, and is computed again before save and submit so it is added once. ([E-CTL-TRADE-501](/kb/rules/e-ctl-trade-5/#e-ctl-trade-501), [E-CTL-TRADE-502](/kb/rules/e-ctl-trade-5/#e-ctl-trade-502), [E-CTL-TRADE-508](/kb/rules/e-ctl-trade-5/#e-ctl-trade-508))
- [India] Electronic invoice registration covers invoices, credit notes and debit notes (claim 07-133); it belongs to the compliance pages.

No other India-specific order, return or drop-ship rule appears in the records read for this page.

## 9. What competing products do, and user pain points

- Microsoft's record-to-report guidance places order to cash and the supplier process upstream of accounting (claim 08-033, claim 08-034).
- Distribution tools track collections and outstanding, schemes and outlet exceptions, and return, claim and credit note records (claim 08-083, claim 08-084, claim 08-085).
- Sector tools handle returns through bill adjustment or credit note and supplier recoveries (claim 08-221, claim 08-222).
- Some users choose batches at billing, buy old goods at billing, or keep royalty calculation outside the product (claim 08-104, claim 08-105, claim 08-168).
- Subcontracting where the supplier processes buyer materials is a documented case (claim 08-099).

The research files hold no usable (confirmed or high-confidence) user complaint about order, fulfilment or return handling: the community complaint claims are of medium confidence and were not used.

## 10. Do not copy without a decision

| What the code does | Why doubtful | Rules |
|---|---|---|
| An invoice can be created from the same quotation repeatedly | No quantity already invoiced is subtracted | [E-SELL-ORDER-317](/kb/rules/e-sell-order-3/#e-sell-order-317) |
| Quotation expiry is checked only at the user entry point, not on conversion internals or order validation | Other paths can order from an expired quotation | [E-SELL-ORDER-312](/kb/rules/e-sell-order-3/#e-sell-order-312) |
| An Expired quotation can be recomputed back to Open | Expired is not a computed status | [E-SELL-ORDER-321](/kb/rules/e-sell-order-3/#e-sell-order-321) |
| Sales order On Hold status persists after cancellation | Cancelled order shows On Hold | [E-CTL-TRADE-239](/kb/rules/e-ctl-trade-2/#e-ctl-trade-239) |
| Purchase order billed above 100 percent without an initiated advance falls back to Draft; Completed needs exactly 100 billed | Wrong status on legitimate over-billing | [E-CTL-TRADE-240](/kb/rules/e-ctl-trade-2/#e-ctl-trade-240), [E-BUY-027](/kb/rules/e-buy-1/#e-buy-027) |
| Percentage rounding ignores the configured rounding method | Inconsistent rounding | [E-CTL-TRADE-261](/kb/rules/e-ctl-trade-3/#e-ctl-trade-261) |
| Return party check compares supplier for point-of-sale invoices, and they have no price ceiling | Customer mismatch passes | [E-CTL-TRADE-097](/kb/rules/e-ctl-trade-1/#e-ctl-trade-097), [E-CTL-TRADE-104](/kb/rules/e-ctl-trade-1/#e-ctl-trade-104) |
| An unmatched unlinked return row is price-checked against the previous row, or fails with a program error | Wrong comparison | [E-CTL-TRADE-103](/kb/rules/e-ctl-trade-1/#e-ctl-trade-103), [E-CTL-TRADE-104](/kb/rules/e-ctl-trade-1/#e-ctl-trade-104) |
| Only returns in the original warehouses are deducted from the remainder | Over-return possible | [E-CTL-TRADE-118](/kb/rules/e-ctl-trade-1/#e-ctl-trade-118), [E-CTL-TRADE-131](/kb/rules/e-ctl-trade-2/#e-ctl-trade-131) |
| Creating purchase orders from a sales order ignores draft purchase orders, so repeating creates duplicates | Duplicate purchasing | [E-SELL-ORDER-410](/kb/rules/e-sell-order-4/#e-sell-order-410) |
| Clearing the supplier of an already purchased row is not caught | Breaks the drop-ship link | [E-SELL-ORDER-364](/kb/rules/e-sell-order-3/#e-sell-order-364) |
| An increased row quantity is not added to the delivery schedule | Silent under-scheduling | [E-SELL-ORDER-382](/kb/rules/e-sell-order-4/#e-sell-order-382) |
| Proforma quantities are not limited to the open order | Over-requesting payment | [E-SELL-ORDER-253](/kb/rules/e-sell-order-3/#e-sell-order-253) |
| The old-flow bill of materials check on receipts never fires | Dead check | [E-CTL-TRADE-053](/kb/rules/e-ctl-trade-1/#e-ctl-trade-053) |
| The raw-material purchase request tests only type-level write permission on the sales order (create permission on the request is still needed to insert it) and submits at once | Weak authorisation | [E-SELL-ORDER-419](/kb/rules/e-sell-order-4/#e-sell-order-419) |
| Work orders from an order do not recheck status or pending quantity | Stale input accepted | [E-SELL-ORDER-416](/kb/rules/e-sell-order-4/#e-sell-order-416) |
| Server does not refuse a Stopped supplier quotation when ordering; purchase invoice from quotation has no checks | Client-only control | [E-BUY-323](/kb/rules/e-buy-3/#e-buy-323), [E-BUY-326](/kb/rules/e-buy-3/#e-buy-326) |
| Supplier quotation comparison with its material request checks nothing | Dead check | [E-BUY-316](/kb/rules/e-buy-3/#e-buy-316) |
| Last purchase rate is not filtered by company; same-date lines have no tie break | One company's price sets another's | [E-BUY-010](/kb/rules/e-buy-1/#e-buy-010) |
| Open-request remainder subtracts stock-unit quantity from row-unit quantity | Wrong remainder when factor differs | [E-BUY-020](/kb/rules/e-buy-1/#e-buy-020) |
| Status changes rely on a timestamp comparison | No lock between check and write | [E-SELL-ORDER-358](/kb/rules/e-sell-order-3/#e-sell-order-358), [E-BUY-073](/kb/rules/e-buy-1/#e-buy-073) |
| Reservation by serial is not capped by the row quantity still to deliver | Over-consumption of reservation | [E-CTL-TRADE-216](/kb/rules/e-ctl-trade-2/#e-ctl-trade-216), [E-CTL-TRADE-217](/kb/rules/e-ctl-trade-2/#e-ctl-trade-217) |
| A supplier quotation portal check applies only on the portal path | Other paths can duplicate | [E-BUY-245](/kb/rules/e-buy-3/#e-buy-245) |

Design decision: the new system should enforce the server-side checks listed as client-only above, because a client check can be bypassed. Each row otherwise needs a product decision.

## 11. Open questions

1. The finance core describes a credit check at invoice posting with warn, approve or block; these records check at order, delivery, invoice and journal and only block or override. The two need one policy.
2. The finance core's three-way match routes differences to an exception queue; the records here refuse over-billing beyond allowance. Which applies to order-linked invoices is open.
3. The opportunity status tests are now traced, in order of precedence Closed, Converted, Quotation, Lost, Open ([E-SELL-ORDER-304](/kb/rules/e-sell-order-3/#e-sell-order-304)); the lead status tests are not set out in the records read for this page.
4. Behaviour of the quotation expiry statement on PostgreSQL was not verified ([E-SELL-ORDER-321](/kb/rules/e-sell-order-3/#e-sell-order-321)).
5. Which additional validations run on purchase orders at the site is unknown (medium confidence, [E-BUY-026](/kb/rules/e-buy-1/#e-buy-026)); how budget and authorisation controllers are configured is unknown ([E-BUY-052](/kb/rules/e-buy-1/#e-buy-052)).
6. Whether a site adds the fields that would make supplier quotation comparisons work ([E-BUY-316](/kb/rules/e-buy-3/#e-buy-316), medium confidence).
7. Custom row price lists needed for repricing are not established ([E-CTL-TRADE-449](/kb/rules/e-ctl-trade-4/#e-ctl-trade-449)).
8. The party-item search does not apply party restrictions; this was recorded at medium confidence ([E-SELL-REST-063](/kb/rules/e-sell-rest-1/#e-sell-rest-063)).
9. Whether a later step replaces accepted-side serial numbers on a rejection-only return is not shown ([E-CTL-TRADE-132](/kb/rules/e-ctl-trade-2/#e-ctl-trade-132)).
10. What happens to a copied pick bundle left with no entries was not established ([E-CTL-TRADE-221](/kb/rules/e-ctl-trade-2/#e-ctl-trade-221)).

## 12. Traceability

| Requirement | Rules | Test hint |
|---|---|---|
| TRD-R-001 | [E-CTL-TRADE-231](/kb/rules/e-ctl-trade-2/#e-ctl-trade-231), [E-CTL-TRADE-232](/kb/rules/e-ctl-trade-2/#e-ctl-trade-232), [E-CTL-TRADE-233](/kb/rules/e-ctl-trade-2/#e-ctl-trade-233), [E-CTL-TRADE-234](/kb/rules/e-ctl-trade-2/#e-ctl-trade-234) | Change progress and read status; no status change keeps value |
| TRD-R-002 | [E-CTL-TRADE-248](/kb/rules/e-ctl-trade-3/#e-ctl-trade-248), [E-CTL-TRADE-251](/kb/rules/e-ctl-trade-3/#e-ctl-trade-251), [E-CTL-TRADE-259](/kb/rules/e-ctl-trade-3/#e-ctl-trade-259), [E-CTL-TRADE-260](/kb/rules/e-ctl-trade-3/#e-ctl-trade-260), [E-CTL-TRADE-261](/kb/rules/e-ctl-trade-3/#e-ctl-trade-261), [E-CTL-TRADE-262](/kb/rules/e-ctl-trade-3/#e-ctl-trade-262), [E-CTL-TRADE-263](/kb/rules/e-ctl-trade-3/#e-ctl-trade-263), [E-CTL-TRADE-264](/kb/rules/e-ctl-trade-3/#e-ctl-trade-264) | Over-deliver one of two rows; percentage does not offset |
| TRD-R-003 | [E-CTL-TRADE-265](/kb/rules/e-ctl-trade-3/#e-ctl-trade-265) | Bill a zero-total delivery by quantity |
| TRD-R-004 | [E-CTL-TRADE-249](/kb/rules/e-ctl-trade-3/#e-ctl-trade-249), [E-CTL-TRADE-250](/kb/rules/e-ctl-trade-3/#e-ctl-trade-250), [E-BUY-056](/kb/rules/e-buy-1/#e-buy-056) | Negative quantity outside return refused |
| TRD-R-005 | [E-CTL-TRADE-090](/kb/rules/e-ctl-trade-1/#e-ctl-trade-090), [E-CTL-TRADE-210](/kb/rules/e-ctl-trade-2/#e-ctl-trade-210), [E-CTL-TRADE-386](/kb/rules/e-ctl-trade-4/#e-ctl-trade-386), [E-BUY-014](/kb/rules/e-buy-1/#e-buy-014), [E-BUY-015](/kb/rules/e-buy-1/#e-buy-015), [E-BUY-016](/kb/rules/e-buy-1/#e-buy-016) | Disabled item and missing warehouse refused |
| TRD-R-006 | [E-CTL-TRADE-020](/kb/rules/e-ctl-trade-1/#e-ctl-trade-020), [E-CTL-TRADE-055](/kb/rules/e-ctl-trade-1/#e-ctl-trade-055), [E-CTL-TRADE-182](/kb/rules/e-ctl-trade-2/#e-ctl-trade-182), [E-CTL-TRADE-381](/kb/rules/e-ctl-trade-4/#e-ctl-trade-381), [E-BUY-028](/kb/rules/e-buy-1/#e-buy-028), [E-BUY-033](/kb/rules/e-buy-1/#e-buy-033), [E-BUY-315](/kb/rules/e-buy-3/#e-buy-315) | Fraction in a whole-number unit refused |
| TRD-R-007 | [E-CTL-TRADE-207](/kb/rules/e-ctl-trade-2/#e-ctl-trade-207), [E-CTL-TRADE-208](/kb/rules/e-ctl-trade-2/#e-ctl-trade-208), [E-CTL-TRADE-385](/kb/rules/e-ctl-trade-4/#e-ctl-trade-385), [E-BUY-017](/kb/rules/e-buy-1/#e-buy-017) | Two identical rows refused with setting off |
| TRD-R-008 | [E-SELL-ORDER-300](/kb/rules/e-sell-order-3/#e-sell-order-300), [E-SELL-ORDER-333](/kb/rules/e-sell-order-3/#e-sell-order-333), [E-BUY-024](/kb/rules/e-buy-1/#e-buy-024), [E-BUY-222](/kb/rules/e-buy-2/#e-buy-222), [E-BUY-313](/kb/rules/e-buy-3/#e-buy-313), [E-SELL-ORDER-314](/kb/rules/e-sell-order-3/#e-sell-order-314), [E-SELL-ORDER-397](/kb/rules/e-sell-order-4/#e-sell-order-397) | Zero-quantity row accepted only with setting on |
| TRD-R-009 | [E-CTL-TRADE-380](/kb/rules/e-ctl-trade-4/#e-ctl-trade-380), [E-CTL-TRADE-382](/kb/rules/e-ctl-trade-4/#e-ctl-trade-382), [E-CTL-TRADE-206](/kb/rules/e-ctl-trade-2/#e-ctl-trade-206), [E-CTL-TRADE-032](/kb/rules/e-ctl-trade-1/#e-ctl-trade-032) | Disabled terms template refused |
| TRD-R-010 | [E-SELL-ORDER-296](/kb/rules/e-sell-order-3/#e-sell-order-296), [E-SELL-ORDER-297](/kb/rules/e-sell-order-3/#e-sell-order-297) | Quotation gets default validity; earlier date refused |
| TRD-R-011 | [E-SELL-ORDER-293](/kb/rules/e-sell-order-3/#e-sell-order-293), [E-SELL-ORDER-294](/kb/rules/e-sell-order-3/#e-sell-order-294), [E-SELL-ORDER-298](/kb/rules/e-sell-order-3/#e-sell-order-298), [E-SELL-ORDER-303](/kb/rules/e-sell-order-3/#e-sell-order-303) | Disabled lead refused |
| TRD-R-012 | [E-SELL-ORDER-299](/kb/rules/e-sell-order-3/#e-sell-order-299), [E-SELL-ORDER-302](/kb/rules/e-sell-order-3/#e-sell-order-302), [E-SELL-ORDER-314](/kb/rules/e-sell-order-3/#e-sell-order-314) | Convert with alternative rows |
| TRD-R-013 | [E-CTL-TRADE-237](/kb/rules/e-ctl-trade-2/#e-ctl-trade-237), [E-SELL-ORDER-301](/kb/rules/e-sell-order-3/#e-sell-order-301), [E-SELL-ORDER-323](/kb/rules/e-sell-order-3/#e-sell-order-323), [E-SELL-ORDER-344](/kb/rules/e-sell-order-3/#e-sell-order-344), [E-SELL-ORDER-345](/kb/rules/e-sell-order-3/#e-sell-order-345), [E-CTL-TRADE-258](/kb/rules/e-ctl-trade-3/#e-ctl-trade-258) | Order part, then all, of a quotation |
| TRD-R-014 | [E-SELL-ORDER-305](/kb/rules/e-sell-order-3/#e-sell-order-305), [E-SELL-ORDER-321](/kb/rules/e-sell-order-3/#e-sell-order-321), [E-SELL-ORDER-442](/kb/rules/e-sell-order-4/#e-sell-order-442) | Mark Lost after ordering refused |
| TRD-R-015 | [E-SELL-ORDER-312](/kb/rules/e-sell-order-3/#e-sell-order-312), [E-SELL-ORDER-313](/kb/rules/e-sell-order-3/#e-sell-order-313), [E-SELL-ORDER-314](/kb/rules/e-sell-order-3/#e-sell-order-314), [E-SELL-ORDER-315](/kb/rules/e-sell-order-3/#e-sell-order-315), [E-SELL-ORDER-316](/kb/rules/e-sell-order-3/#e-sell-order-316) | Order from a quotation expired yesterday refused |
| TRD-R-016 | [E-SELL-ORDER-318](/kb/rules/e-sell-order-3/#e-sell-order-318), [E-SELL-ORDER-319](/kb/rules/e-sell-order-3/#e-sell-order-319), [E-SELL-ORDER-320](/kb/rules/e-sell-order-3/#e-sell-order-320) | Lead without customer creates one |
| TRD-R-017 | [E-SELL-ORDER-312](/kb/rules/e-sell-order-3/#e-sell-order-312), [E-SELL-ORDER-317](/kb/rules/e-sell-order-3/#e-sell-order-317) | Invoice a quotation twice (current behaviour) |
| TRD-R-018 | [E-SELL-ORDER-334](/kb/rules/e-sell-order-3/#e-sell-order-334), [E-SELL-ORDER-339](/kb/rules/e-sell-order-3/#e-sell-order-339), [E-SELL-ORDER-378](/kb/rules/e-sell-order-4/#e-sell-order-378) | Order without delivery date refused |
| TRD-R-019 | [E-SELL-ORDER-335](/kb/rules/e-sell-order-3/#e-sell-order-335) | Duplicate customer purchase order refused |
| TRD-R-020 | [E-SELL-ORDER-328](/kb/rules/e-sell-order-3/#e-sell-order-328), [E-SELL-ORDER-337](/kb/rules/e-sell-order-3/#e-sell-order-337), [E-SELL-ORDER-338](/kb/rules/e-sell-order-3/#e-sell-order-338), [E-SELL-ORDER-340](/kb/rules/e-sell-order-3/#e-sell-order-340), [E-SELL-ORDER-341](/kb/rules/e-sell-order-3/#e-sell-order-341), [E-SELL-ORDER-346](/kb/rules/e-sell-order-3/#e-sell-order-346) | Drop-ship row without supplier refused |
| TRD-R-021 | [E-SELL-ORDER-342](/kb/rules/e-sell-order-3/#e-sell-order-342), [E-CTL-TRADE-479](/kb/rules/e-ctl-trade-4/#e-ctl-trade-479), [E-BUY-035](/kb/rules/e-buy-1/#e-buy-035) | Change a rate by 0.01 with Stop action |
| TRD-R-022 | [E-CTL-TRADE-181](/kb/rules/e-ctl-trade-2/#e-ctl-trade-181), [E-CTL-TRADE-183](/kb/rules/e-ctl-trade-2/#e-ctl-trade-183), [E-CTL-TRADE-184](/kb/rules/e-ctl-trade-2/#e-ctl-trade-184) | Sell below cost with validation on |
| TRD-R-023 | [E-CTL-TRADE-167](/kb/rules/e-ctl-trade-2/#e-ctl-trade-167) | Billing country outside price list refused |
| TRD-R-024 | [E-SELL-ORDER-347](/kb/rules/e-sell-order-3/#e-sell-order-347), [E-SELL-ORDER-348](/kb/rules/e-sell-order-3/#e-sell-order-348), [E-SELL-ORDER-350](/kb/rules/e-sell-order-3/#e-sell-order-350), [E-SELL-ORDER-351](/kb/rules/e-sell-order-3/#e-sell-order-351) | Submission fails on credit leaves no changes |
| TRD-R-025 | [E-SELL-ORDER-348](/kb/rules/e-sell-order-3/#e-sell-order-348), [E-SELL-ORDER-349](/kb/rules/e-sell-order-3/#e-sell-order-349) | Coupon at maximum refused |
| TRD-R-026 | [E-SELL-ORDER-352](/kb/rules/e-sell-order-3/#e-sell-order-352), [E-SELL-ORDER-353](/kb/rules/e-sell-order-3/#e-sell-order-353), [E-SELL-ORDER-354](/kb/rules/e-sell-order-3/#e-sell-order-354), [E-SELL-ORDER-355](/kb/rules/e-sell-order-3/#e-sell-order-355), [E-SELL-ORDER-377](/kb/rules/e-sell-order-4/#e-sell-order-377) | Cancel with draft invoice refused |
| TRD-R-027 | [E-SELL-ORDER-358](/kb/rules/e-sell-order-3/#e-sell-order-358), [E-SELL-ORDER-359](/kb/rules/e-sell-order-3/#e-sell-order-359), [E-SELL-ORDER-360](/kb/rules/e-sell-order-3/#e-sell-order-360), [E-SELL-ORDER-361](/kb/rules/e-sell-order-3/#e-sell-order-361), [E-SELL-ORDER-385](/kb/rules/e-sell-order-4/#e-sell-order-385), [E-SELL-ORDER-418](/kb/rules/e-sell-order-4/#e-sell-order-418), [E-SELL-ORDER-450](/kb/rules/e-sell-order-4/#e-sell-order-450) | Close with reserved stock refused |
| TRD-R-028 | [E-SELL-ORDER-326](/kb/rules/e-sell-order-3/#e-sell-order-326), [E-SELL-ORDER-344](/kb/rules/e-sell-order-3/#e-sell-order-344), [E-SELL-ORDER-363](/kb/rules/e-sell-order-3/#e-sell-order-363), [E-SELL-ORDER-364](/kb/rules/e-sell-order-3/#e-sell-order-364), [E-SELL-ORDER-269](/kb/rules/e-sell-order-3/#e-sell-order-269), [E-CTL-TRADE-181](/kb/rules/e-ctl-trade-2/#e-ctl-trade-181), [E-CTL-TRADE-183](/kb/rules/e-ctl-trade-2/#e-ctl-trade-183), [E-CTL-TRADE-184](/kb/rules/e-ctl-trade-2/#e-ctl-trade-184), [E-CTL-TRADE-207](/kb/rules/e-ctl-trade-2/#e-ctl-trade-207) | Change supplier of purchased row refused |
| TRD-R-029 | [E-SELL-ORDER-362](/kb/rules/e-sell-order-3/#e-sell-order-362), [E-CTL-TRADE-439](/kb/rules/e-ctl-trade-4/#e-ctl-trade-439) | Reserved quantity after partial delivery |
| TRD-R-030 | [E-SELL-ORDER-379](/kb/rules/e-sell-order-4/#e-sell-order-379), [E-SELL-ORDER-380](/kb/rules/e-sell-order-4/#e-sell-order-380), [E-SELL-ORDER-381](/kb/rules/e-sell-order-4/#e-sell-order-381), [E-SELL-ORDER-382](/kb/rules/e-sell-order-4/#e-sell-order-382), [E-SELL-ORDER-370](/kb/rules/e-sell-order-4/#e-sell-order-370), [E-SELL-REST-001](/kb/rules/e-sell-rest-1/#e-sell-rest-001), [E-SELL-REST-002](/kb/rules/e-sell-rest-1/#e-sell-rest-002) | Schedule total above row quantity refused |
| TRD-R-031 | [E-SELL-ORDER-003](/kb/rules/e-sell-order-1/#e-sell-order-003), [E-SELL-ORDER-273](/kb/rules/e-sell-order-3/#e-sell-order-273), [E-CTL-TRADE-190](/kb/rules/e-ctl-trade-2/#e-ctl-trade-190) | Customer hold ends on release date |
| TRD-R-032 | [E-BUY-254](/kb/rules/e-buy-3/#e-buy-254), [E-BUY-255](/kb/rules/e-buy-3/#e-buy-255), [E-BUY-224](/kb/rules/e-buy-2/#e-buy-224) | Payment hold does not block receipts |
| TRD-R-033 | [E-SELL-ORDER-042](/kb/rules/e-sell-order-1/#e-sell-order-042), [E-SELL-ORDER-032](/kb/rules/e-sell-order-1/#e-sell-order-032), [E-SELL-ORDER-033](/kb/rules/e-sell-order-1/#e-sell-order-033) | Group limit used when customer has none |
| TRD-R-034 | [E-SELL-ORDER-043](/kb/rules/e-sell-order-1/#e-sell-order-043), [E-SELL-ORDER-044](/kb/rules/e-sell-order-1/#e-sell-order-044), [E-SELL-ORDER-045](/kb/rules/e-sell-order-1/#e-sell-order-045), [E-SELL-ORDER-046](/kb/rules/e-sell-order-1/#e-sell-order-046), [E-SELL-ORDER-047](/kb/rules/e-sell-order-1/#e-sell-order-047) | Partly billed order in exposure |
| TRD-R-035 | [E-SELL-ORDER-048](/kb/rules/e-sell-order-1/#e-sell-order-048), [E-SELL-ORDER-049](/kb/rules/e-sell-order-1/#e-sell-order-049), [E-SELL-ORDER-050](/kb/rules/e-sell-order-1/#e-sell-order-050) | Exposure equal to limit passes |
| TRD-R-036 | [E-SELL-ORDER-268](/kb/rules/e-sell-order-3/#e-sell-order-268), [E-SELL-ORDER-269](/kb/rules/e-sell-order-3/#e-sell-order-269), [E-SELL-ORDER-270](/kb/rules/e-sell-order-3/#e-sell-order-270), [E-SELL-ORDER-271](/kb/rules/e-sell-order-3/#e-sell-order-271), [E-SELL-ORDER-272](/kb/rules/e-sell-order-3/#e-sell-order-272), [E-SELL-ORDER-268](/kb/rules/e-sell-order-3/#e-sell-order-268) | Delivery without order reference checked |
| TRD-R-037 | [E-SELL-ORDER-051](/kb/rules/e-sell-order-1/#e-sell-order-051), [E-SELL-ORDER-052](/kb/rules/e-sell-order-1/#e-sell-order-052), [E-SELL-ORDER-053](/kb/rules/e-sell-order-1/#e-sell-order-053), [E-SELL-ORDER-054](/kb/rules/e-sell-order-1/#e-sell-order-054), [E-SELL-ORDER-055](/kb/rules/e-sell-order-1/#e-sell-order-055), [E-SELL-ORDER-270](/kb/rules/e-sell-order-3/#e-sell-order-270) | Past-due instalment blocks invoice |
| TRD-R-038 | [E-SELL-REST-055](/kb/rules/e-sell-rest-1/#e-sell-rest-055), [E-SELL-REST-056](/kb/rules/e-sell-rest-1/#e-sell-rest-056), [E-SELL-REST-057](/kb/rules/e-sell-rest-1/#e-sell-rest-057), [E-SELL-REST-058](/kb/rules/e-sell-rest-1/#e-sell-rest-058), [E-SELL-REST-059](/kb/rules/e-sell-rest-1/#e-sell-rest-059), [E-SELL-REST-060](/kb/rules/e-sell-rest-1/#e-sell-rest-060), [E-SELL-REST-245](/kb/rules/e-sell-rest-3/#e-sell-rest-245) | Item outside restriction refused |
| TRD-R-039 | [E-SELL-ORDER-384](/kb/rules/e-sell-order-4/#e-sell-order-384), [E-SELL-ORDER-390](/kb/rules/e-sell-order-4/#e-sell-order-390), [E-SELL-ORDER-391](/kb/rules/e-sell-order-4/#e-sell-order-391), [E-SELL-ORDER-392](/kb/rules/e-sell-order-4/#e-sell-order-392), [E-SELL-ORDER-393](/kb/rules/e-sell-order-4/#e-sell-order-393), [E-SELL-ORDER-394](/kb/rules/e-sell-order-4/#e-sell-order-394), [E-SELL-ORDER-395](/kb/rules/e-sell-order-4/#e-sell-order-395), [E-SELL-ORDER-454](/kb/rules/e-sell-order-4/#e-sell-order-454) | Map only undelivered quantity |
| TRD-R-040 | [E-SELL-ORDER-396](/kb/rules/e-sell-order-4/#e-sell-order-396), [E-SELL-ORDER-397](/kb/rules/e-sell-order-4/#e-sell-order-397), [E-SELL-ORDER-398](/kb/rules/e-sell-order-4/#e-sell-order-398), [E-SELL-ORDER-399](/kb/rules/e-sell-order-4/#e-sell-order-399), [E-SELL-ORDER-400](/kb/rules/e-sell-order-4/#e-sell-order-400), [E-SELL-ORDER-401](/kb/rules/e-sell-order-4/#e-sell-order-401), [E-SELL-ORDER-433](/kb/rules/e-sell-order-4/#e-sell-order-433) | Allowance leaves row billable |
| TRD-R-041 | [E-SELL-ORDER-402](/kb/rules/e-sell-order-4/#e-sell-order-402), [E-SELL-ORDER-403](/kb/rules/e-sell-order-4/#e-sell-order-403), [E-SELL-ORDER-405](/kb/rules/e-sell-order-4/#e-sell-order-405), [E-SELL-ORDER-432](/kb/rules/e-sell-order-4/#e-sell-order-432), [E-SELL-ORDER-434](/kb/rules/e-sell-order-4/#e-sell-order-434), [E-SELL-ORDER-435](/kb/rules/e-sell-order-4/#e-sell-order-435), [E-SELL-ORDER-456](/kb/rules/e-sell-order-4/#e-sell-order-456) | Mapped amount equals order less billed |
| TRD-R-042 | [E-SELL-ORDER-409](/kb/rules/e-sell-order-4/#e-sell-order-409), [E-SELL-ORDER-410](/kb/rules/e-sell-order-4/#e-sell-order-410), [E-SELL-ORDER-411](/kb/rules/e-sell-order-4/#e-sell-order-411), [E-SELL-ORDER-412](/kb/rules/e-sell-order-4/#e-sell-order-412), [E-SELL-ORDER-413](/kb/rules/e-sell-order-4/#e-sell-order-413), [E-SELL-ORDER-414](/kb/rules/e-sell-order-4/#e-sell-order-414), [E-SELL-ORDER-415](/kb/rules/e-sell-order-4/#e-sell-order-415) | Two suppliers give two draft orders |
| TRD-R-043 | [E-SELL-ORDER-386](/kb/rules/e-sell-order-4/#e-sell-order-386), [E-SELL-ORDER-387](/kb/rules/e-sell-order-4/#e-sell-order-387), [E-SELL-ORDER-388](/kb/rules/e-sell-order-4/#e-sell-order-388), [E-SELL-ORDER-419](/kb/rules/e-sell-order-4/#e-sell-order-419), [E-SELL-ORDER-451](/kb/rules/e-sell-order-4/#e-sell-order-451), [E-SELL-ORDER-461](/kb/rules/e-sell-order-4/#e-sell-order-461) | Request only unrequested quantity |
| TRD-R-044 | [E-SELL-ORDER-367](/kb/rules/e-sell-order-3/#e-sell-order-367), [E-SELL-ORDER-421](/kb/rules/e-sell-order-4/#e-sell-order-421), [E-SELL-ORDER-422](/kb/rules/e-sell-order-4/#e-sell-order-422), [E-SELL-ORDER-423](/kb/rules/e-sell-order-4/#e-sell-order-423), [E-SELL-ORDER-424](/kb/rules/e-sell-order-4/#e-sell-order-424), [E-SELL-ORDER-425](/kb/rules/e-sell-order-4/#e-sell-order-425), [E-SELL-ORDER-426](/kb/rules/e-sell-order-4/#e-sell-order-426) | Pick beyond allowance refused |
| TRD-R-045 | [E-SELL-ORDER-331](/kb/rules/e-sell-order-3/#e-sell-order-331), [E-SELL-ORDER-371](/kb/rules/e-sell-order-4/#e-sell-order-371), [E-SELL-ORDER-372](/kb/rules/e-sell-order-4/#e-sell-order-372), [E-SELL-ORDER-373](/kb/rules/e-sell-order-4/#e-sell-order-373), [E-SELL-ORDER-374](/kb/rules/e-sell-order-4/#e-sell-order-374), [E-SELL-ORDER-375](/kb/rules/e-sell-order-4/#e-sell-order-375), [E-SELL-ORDER-376](/kb/rules/e-sell-order-4/#e-sell-order-376), [E-SELL-ORDER-377](/kb/rules/e-sell-order-4/#e-sell-order-377) | Reserve without permission refused |
| TRD-R-046 | [E-CTL-TRADE-166](/kb/rules/e-ctl-trade-2/#e-ctl-trade-166), [E-CTL-TRADE-215](/kb/rules/e-ctl-trade-2/#e-ctl-trade-215), [E-CTL-TRADE-216](/kb/rules/e-ctl-trade-2/#e-ctl-trade-216), [E-CTL-TRADE-217](/kb/rules/e-ctl-trade-2/#e-ctl-trade-217), [E-CTL-TRADE-218](/kb/rules/e-ctl-trade-2/#e-ctl-trade-218), [E-CTL-TRADE-219](/kb/rules/e-ctl-trade-2/#e-ctl-trade-219), [E-CTL-TRADE-227](/kb/rules/e-ctl-trade-2/#e-ctl-trade-227), [E-CTL-TRADE-440](/kb/rules/e-ctl-trade-4/#e-ctl-trade-440), [E-CTL-TRADE-441](/kb/rules/e-ctl-trade-4/#e-ctl-trade-441) | Deliver from unreserved warehouse refused |
| TRD-R-047 | [E-CTL-TRADE-191](/kb/rules/e-ctl-trade-2/#e-ctl-trade-191), [E-CTL-TRADE-192](/kb/rules/e-ctl-trade-2/#e-ctl-trade-192), [E-CTL-TRADE-388](/kb/rules/e-ctl-trade-4/#e-ctl-trade-388), [E-CTL-TRADE-077](/kb/rules/e-ctl-trade-1/#e-ctl-trade-077), [E-CTL-TRADE-078](/kb/rules/e-ctl-trade-1/#e-ctl-trade-078) | Deliver against closed order refused |
| TRD-R-048 | [E-CTL-TRADE-203](/kb/rules/e-ctl-trade-2/#e-ctl-trade-203) | Numbers from two orders are merged once |
| TRD-R-049 | [E-SELL-ORDER-389](/kb/rules/e-sell-order-4/#e-sell-order-389), [E-SELL-ORDER-406](/kb/rules/e-sell-order-4/#e-sell-order-406), [E-SELL-ORDER-407](/kb/rules/e-sell-order-4/#e-sell-order-407), [E-SELL-ORDER-416](/kb/rules/e-sell-order-4/#e-sell-order-416), [E-SELL-ORDER-417](/kb/rules/e-sell-order-4/#e-sell-order-417), [E-SELL-ORDER-430](/kb/rules/e-sell-order-4/#e-sell-order-430), [E-SELL-ORDER-431](/kb/rules/e-sell-order-4/#e-sell-order-431), [E-SELL-ORDER-459](/kb/rules/e-sell-order-4/#e-sell-order-459), [E-SELL-ORDER-463](/kb/rules/e-sell-order-4/#e-sell-order-463) | Second maintenance schedule refused |
| TRD-R-050 | [E-SELL-ORDER-249](/kb/rules/e-sell-order-3/#e-sell-order-249), [E-SELL-ORDER-250](/kb/rules/e-sell-order-3/#e-sell-order-250), [E-SELL-ORDER-251](/kb/rules/e-sell-order-3/#e-sell-order-251), [E-SELL-ORDER-252](/kb/rules/e-sell-order-3/#e-sell-order-252), [E-SELL-ORDER-253](/kb/rules/e-sell-order-3/#e-sell-order-253), [E-SELL-ORDER-254](/kb/rules/e-sell-order-3/#e-sell-order-254), [E-SELL-ORDER-265](/kb/rules/e-sell-order-3/#e-sell-order-265), [E-SELL-ORDER-249](/kb/rules/e-sell-order-3/#e-sell-order-249) | Amount basis derives rate |
| TRD-R-051 | [E-SELL-ORDER-255](/kb/rules/e-sell-order-3/#e-sell-order-255), [E-SELL-ORDER-256](/kb/rules/e-sell-order-3/#e-sell-order-256), [E-SELL-ORDER-257](/kb/rules/e-sell-order-3/#e-sell-order-257), [E-SELL-ORDER-258](/kb/rules/e-sell-order-3/#e-sell-order-258), [E-SELL-ORDER-259](/kb/rules/e-sell-order-3/#e-sell-order-259), [E-SELL-ORDER-260](/kb/rules/e-sell-order-3/#e-sell-order-260), [E-SELL-ORDER-261](/kb/rules/e-sell-order-3/#e-sell-order-261), [E-SELL-ORDER-260](/kb/rules/e-sell-order-3/#e-sell-order-260) | Fixed discount scales by share |
| TRD-R-052 | [E-SELL-ORDER-262](/kb/rules/e-sell-order-3/#e-sell-order-262), [E-SELL-ORDER-263](/kb/rules/e-sell-order-3/#e-sell-order-263), [E-SELL-ORDER-264](/kb/rules/e-sell-order-3/#e-sell-order-264), [E-SELL-ORDER-266](/kb/rules/e-sell-order-3/#e-sell-order-266) | Resend overwrites sent time |
| TRD-R-053 | [E-CTL-TRADE-165](/kb/rules/e-ctl-trade-2/#e-ctl-trade-165), [E-CTL-TRADE-174](/kb/rules/e-ctl-trade-2/#e-ctl-trade-174), [E-CTL-TRADE-175](/kb/rules/e-ctl-trade-2/#e-ctl-trade-175) | Commission rate above 100 refused |
| TRD-R-054 | [E-CTL-TRADE-176](/kb/rules/e-ctl-trade-2/#e-ctl-trade-176), [E-CTL-TRADE-177](/kb/rules/e-ctl-trade-2/#e-ctl-trade-177), [E-CTL-TRADE-178](/kb/rules/e-ctl-trade-2/#e-ctl-trade-178), [E-CTL-TRADE-179](/kb/rules/e-ctl-trade-2/#e-ctl-trade-179), [E-CTL-TRADE-180](/kb/rules/e-ctl-trade-2/#e-ctl-trade-180) | Team total of 99 refused |
| TRD-R-055 | [E-SELL-ORDER-085](/kb/rules/e-sell-order-1/#e-sell-order-085), [E-SELL-ORDER-086](/kb/rules/e-sell-order-1/#e-sell-order-086), [E-SELL-ORDER-087](/kb/rules/e-sell-order-1/#e-sell-order-087), [E-SELL-ORDER-088](/kb/rules/e-sell-order-1/#e-sell-order-088), [E-SELL-ORDER-089](/kb/rules/e-sell-order-1/#e-sell-order-089), [E-SELL-ORDER-090](/kb/rules/e-sell-order-1/#e-sell-order-090), [E-SELL-ORDER-091](/kb/rules/e-sell-order-1/#e-sell-order-091), [E-SELL-ORDER-092](/kb/rules/e-sell-order-1/#e-sell-order-092), [E-SELL-ORDER-093](/kb/rules/e-sell-order-1/#e-sell-order-093) | Stock parent bundle refused |
| TRD-R-056 | [E-CTL-TRADE-186](/kb/rules/e-ctl-trade-2/#e-ctl-trade-186), [E-CTL-TRADE-187](/kb/rules/e-ctl-trade-2/#e-ctl-trade-187), [E-CTL-TRADE-185](/kb/rules/e-ctl-trade-2/#e-ctl-trade-185) | Bundle delivery moves components |
| TRD-R-057 | [E-SELL-ORDER-076](/kb/rules/e-sell-order-1/#e-sell-order-076), [E-SELL-ORDER-077](/kb/rules/e-sell-order-1/#e-sell-order-077), [E-SELL-ORDER-078](/kb/rules/e-sell-order-1/#e-sell-order-078), [E-SELL-ORDER-079](/kb/rules/e-sell-order-1/#e-sell-order-079), [E-SELL-ORDER-080](/kb/rules/e-sell-order-1/#e-sell-order-080), [E-SELL-ORDER-081](/kb/rules/e-sell-order-1/#e-sell-order-081), [E-SELL-ORDER-082](/kb/rules/e-sell-order-1/#e-sell-order-082), [E-SELL-ORDER-083](/kb/rules/e-sell-order-1/#e-sell-order-083), [E-SELL-ORDER-084](/kb/rules/e-sell-order-1/#e-sell-order-084), [E-SELL-ORDER-441](/kb/rules/e-sell-order-4/#e-sell-order-441) | Serial count mismatch refused |
| TRD-R-058 | [E-BUY-222](/kb/rules/e-buy-2/#e-buy-222), [E-BUY-224](/kb/rules/e-buy-2/#e-buy-224), [E-BUY-225](/kb/rules/e-buy-2/#e-buy-225), [E-BUY-226](/kb/rules/e-buy-2/#e-buy-226), [E-BUY-229](/kb/rules/e-buy-2/#e-buy-229) | Supplier with prevent flag refused |
| TRD-R-059 | [E-BUY-227](/kb/rules/e-buy-2/#e-buy-227), [E-BUY-228](/kb/rules/e-buy-2/#e-buy-228), [E-BUY-230](/kb/rules/e-buy-2/#e-buy-230), [E-BUY-233](/kb/rules/e-buy-2/#e-buy-233), [E-BUY-235](/kb/rules/e-buy-2/#e-buy-235), [E-BUY-236](/kb/rules/e-buy-2/#e-buy-236), [E-BUY-237](/kb/rules/e-buy-2/#e-buy-237), [E-BUY-238](/kb/rules/e-buy-2/#e-buy-238), [E-BUY-239](/kb/rules/e-buy-2/#e-buy-239), [E-BUY-241](/kb/rules/e-buy-2/#e-buy-241) | Reply state reset on submit |
| TRD-R-060 | [E-BUY-243](/kb/rules/e-buy-3/#e-buy-243), [E-BUY-244](/kb/rules/e-buy-3/#e-buy-244), [E-BUY-245](/kb/rules/e-buy-3/#e-buy-245), [E-BUY-246](/kb/rules/e-buy-3/#e-buy-246), [E-BUY-247](/kb/rules/e-buy-3/#e-buy-247) | Second portal quotation refused |
| TRD-R-061 | [E-BUY-313](/kb/rules/e-buy-3/#e-buy-313), [E-BUY-314](/kb/rules/e-buy-3/#e-buy-314), [E-BUY-315](/kb/rules/e-buy-3/#e-buy-315), [E-BUY-317](/kb/rules/e-buy-3/#e-buy-317), [E-BUY-318](/kb/rules/e-buy-3/#e-buy-318), [E-BUY-321](/kb/rules/e-buy-3/#e-buy-321) | Request Received only when all items quoted |
| TRD-R-062 | [E-BUY-319](/kb/rules/e-buy-3/#e-buy-319), [E-BUY-320](/kb/rules/e-buy-3/#e-buy-320), [E-BUY-328](/kb/rules/e-buy-3/#e-buy-328), [E-CTL-TRADE-238](/kb/rules/e-ctl-trade-2/#e-ctl-trade-238) | Daily expiry skips partly ordered quotations |
| TRD-R-063 | [E-BUY-021](/kb/rules/e-buy-1/#e-buy-021), [E-BUY-323](/kb/rules/e-buy-3/#e-buy-323), [E-BUY-324](/kb/rules/e-buy-3/#e-buy-324), [E-BUY-325](/kb/rules/e-buy-3/#e-buy-325), [E-BUY-327](/kb/rules/e-buy-3/#e-buy-327), [E-BUY-439](/kb/rules/e-buy-4/#e-buy-439) | Expired quotation cannot be ordered |
| TRD-R-064 | [E-BUY-329](/kb/rules/e-buy-3/#e-buy-329), [E-BUY-330](/kb/rules/e-buy-3/#e-buy-330), [E-BUY-331](/kb/rules/e-buy-3/#e-buy-331), [E-BUY-343](/kb/rules/e-buy-3/#e-buy-343), [E-BUY-344](/kb/rules/e-buy-3/#e-buy-344), [E-BUY-345](/kb/rules/e-buy-3/#e-buy-345), [E-BUY-346](/kb/rules/e-buy-3/#e-buy-346), [E-BUY-350](/kb/rules/e-buy-3/#e-buy-350), [E-BUY-357](/kb/rules/e-buy-3/#e-buy-357) | Overlapping standings refused |
| TRD-R-065 | [E-BUY-341](/kb/rules/e-buy-3/#e-buy-341), [E-BUY-342](/kb/rules/e-buy-3/#e-buy-342), [E-BUY-347](/kb/rules/e-buy-3/#e-buy-347), [E-BUY-348](/kb/rules/e-buy-3/#e-buy-348), [E-BUY-351](/kb/rules/e-buy-3/#e-buy-351), [E-BUY-352](/kb/rules/e-buy-3/#e-buy-352), [E-BUY-353](/kb/rules/e-buy-3/#e-buy-353), [E-BUY-355](/kb/rules/e-buy-3/#e-buy-355), [E-BUY-356](/kb/rules/e-buy-3/#e-buy-356) | Overlapping period skipped |
| TRD-R-066 | [E-BUY-332](/kb/rules/e-buy-3/#e-buy-332), [E-BUY-333](/kb/rules/e-buy-3/#e-buy-333), [E-BUY-334](/kb/rules/e-buy-3/#e-buy-334), [E-BUY-335](/kb/rules/e-buy-3/#e-buy-335), [E-BUY-336](/kb/rules/e-buy-3/#e-buy-336), [E-BUY-337](/kb/rules/e-buy-3/#e-buy-337), [E-BUY-339](/kb/rules/e-buy-3/#e-buy-339), [E-BUY-340](/kb/rules/e-buy-3/#e-buy-340), [E-BUY-354](/kb/rules/e-buy-3/#e-buy-354) | Score on a band boundary |
| TRD-R-067 | [E-CTL-TRADE-089](/kb/rules/e-ctl-trade-1/#e-ctl-trade-089), [E-BUY-031](/kb/rules/e-buy-1/#e-buy-031), [E-BUY-047](/kb/rules/e-buy-1/#e-buy-047) | No date anywhere refused |
| TRD-R-068 | [E-BUY-026](/kb/rules/e-buy-1/#e-buy-026), [E-BUY-029](/kb/rules/e-buy-1/#e-buy-029), [E-BUY-038](/kb/rules/e-buy-1/#e-buy-038), [E-BUY-039](/kb/rules/e-buy-1/#e-buy-039), [E-BUY-040](/kb/rules/e-buy-1/#e-buy-040), [E-BUY-018](/kb/rules/e-buy-1/#e-buy-018), [E-BUY-255](/kb/rules/e-buy-3/#e-buy-255), [E-BUY-434](/kb/rules/e-buy-4/#e-buy-434), [E-BUY-030](/kb/rules/e-buy-1/#e-buy-030) | Old-flow order without bill refused |
| TRD-R-069 | [E-BUY-036](/kb/rules/e-buy-1/#e-buy-036), [E-BUY-037](/kb/rules/e-buy-1/#e-buy-037) | Below minimum quantity refused |
| TRD-R-070 | [E-BUY-034](/kb/rules/e-buy-1/#e-buy-034), [E-BUY-046](/kb/rules/e-buy-1/#e-buy-046) | Company mismatch with source refused |
| TRD-R-071 | [E-BUY-025](/kb/rules/e-buy-1/#e-buy-025), [E-BUY-043](/kb/rules/e-buy-1/#e-buy-043), [E-BUY-044](/kb/rules/e-buy-1/#e-buy-044), [E-BUY-045](/kb/rules/e-buy-1/#e-buy-045), [E-BUY-064](/kb/rules/e-buy-1/#e-buy-064) | Order above agreement refused |
| TRD-R-072 | [E-CTL-TRADE-450](/kb/rules/e-ctl-trade-4/#e-ctl-trade-450), [E-CTL-TRADE-461](/kb/rules/e-ctl-trade-4/#e-ctl-trade-461), [E-BUY-043](/kb/rules/e-buy-1/#e-buy-043), [E-BUY-064](/kb/rules/e-buy-1/#e-buy-064) | Stopped order counts received only |
| TRD-R-073 | [E-BUY-052](/kb/rules/e-buy-1/#e-buy-052), [E-BUY-059](/kb/rules/e-buy-1/#e-buy-059), [E-BUY-061](/kb/rules/e-buy-1/#e-buy-061), [E-BUY-062](/kb/rules/e-buy-1/#e-buy-062), [E-BUY-063](/kb/rules/e-buy-1/#e-buy-063), [E-BUY-065](/kb/rules/e-buy-1/#e-buy-065), [E-BUY-066](/kb/rules/e-buy-1/#e-buy-066), [E-BUY-088](/kb/rules/e-buy-1/#e-buy-088) | Cancel after submit restores bin figures |
| TRD-R-074 | [E-BUY-053](/kb/rules/e-buy-1/#e-buy-053), [E-BUY-054](/kb/rules/e-buy-1/#e-buy-054), [E-BUY-060](/kb/rules/e-buy-1/#e-buy-060), [E-BUY-065](/kb/rules/e-buy-1/#e-buy-065) | Cancel clears intercompany link |
| TRD-R-075 | [E-BUY-020](/kb/rules/e-buy-1/#e-buy-020), [E-BUY-054](/kb/rules/e-buy-1/#e-buy-054), [E-BUY-055](/kb/rules/e-buy-1/#e-buy-055), [E-BUY-061](/kb/rules/e-buy-1/#e-buy-061) | Ordered percentage caps per line |
| TRD-R-076 | [E-BUY-073](/kb/rules/e-buy-1/#e-buy-073), [E-BUY-074](/kb/rules/e-buy-1/#e-buy-074), [E-BUY-075](/kb/rules/e-buy-1/#e-buy-075), [E-BUY-076](/kb/rules/e-buy-1/#e-buy-076), [E-BUY-100](/kb/rules/e-buy-1/#e-buy-100) | Close after document changed refused |
| TRD-R-077 | [E-BUY-012](/kb/rules/e-buy-1/#e-buy-012), [E-BUY-050](/kb/rules/e-buy-1/#e-buy-050), [E-BUY-067](/kb/rules/e-buy-1/#e-buy-067) | Item change updates last rate |
| TRD-R-078 | [E-BUY-010](/kb/rules/e-buy-1/#e-buy-010), [E-BUY-011](/kb/rules/e-buy-1/#e-buy-011), [E-BUY-012](/kb/rules/e-buy-1/#e-buy-012), [E-CTL-TRADE-079](/kb/rules/e-ctl-trade-1/#e-ctl-trade-079), [E-CTL-TRADE-080](/kb/rules/e-ctl-trade-1/#e-ctl-trade-080), [E-CTL-TRADE-389](/kb/rules/e-ctl-trade-4/#e-ctl-trade-389) | Cancel restores earlier rate |
| TRD-R-079 | [E-BUY-048](/kb/rules/e-buy-1/#e-buy-048), [E-BUY-049](/kb/rules/e-buy-1/#e-buy-049) | Row without history unchanged |
| TRD-R-080 | [E-BUY-256](/kb/rules/e-buy-3/#e-buy-256), [E-BUY-262](/kb/rules/e-buy-3/#e-buy-262), [E-BUY-263](/kb/rules/e-buy-3/#e-buy-263), [E-BUY-264](/kb/rules/e-buy-3/#e-buy-264), [E-BUY-265](/kb/rules/e-buy-3/#e-buy-265), [E-BUY-266](/kb/rules/e-buy-3/#e-buy-266), [E-BUY-438](/kb/rules/e-buy-4/#e-buy-438) | Two accounts for one company refused |
| TRD-R-081 | [E-CTL-TRADE-030](/kb/rules/e-ctl-trade-1/#e-ctl-trade-030), [E-CTL-TRADE-056](/kb/rules/e-ctl-trade-1/#e-ctl-trade-056), [E-CTL-TRADE-057](/kb/rules/e-ctl-trade-1/#e-ctl-trade-057), [E-CTL-TRADE-058](/kb/rules/e-ctl-trade-1/#e-ctl-trade-058), [E-CTL-TRADE-059](/kb/rules/e-ctl-trade-1/#e-ctl-trade-059), [E-CTL-TRADE-060](/kb/rules/e-ctl-trade-1/#e-ctl-trade-060), [E-CTL-TRADE-384](/kb/rules/e-ctl-trade-4/#e-ctl-trade-384), [E-CTL-TRADE-386](/kb/rules/e-ctl-trade-4/#e-ctl-trade-386) | Accepted plus rejected unequal refused |
| TRD-R-082 | [E-CTL-TRADE-007](/kb/rules/e-ctl-trade-1/#e-ctl-trade-007), [E-CTL-TRADE-383](/kb/rules/e-ctl-trade-4/#e-ctl-trade-383), [E-CTL-TRADE-387](/kb/rules/e-ctl-trade-4/#e-ctl-trade-387) | Posting before order date refused |
| TRD-R-083 | [E-BUY-077](/kb/rules/e-buy-1/#e-buy-077), [E-BUY-078](/kb/rules/e-buy-1/#e-buy-078), [E-BUY-079](/kb/rules/e-buy-1/#e-buy-079), [E-BUY-080](/kb/rules/e-buy-1/#e-buy-080), [E-BUY-081](/kb/rules/e-buy-1/#e-buy-081), [E-BUY-082](/kb/rules/e-buy-1/#e-buy-082), [E-CTL-TRADE-023](/kb/rules/e-ctl-trade-1/#e-ctl-trade-023) | Partial receipt maps remainder |
| TRD-R-084 | [E-BUY-041](/kb/rules/e-buy-1/#e-buy-041), [E-BUY-083](/kb/rules/e-buy-1/#e-buy-083), [E-BUY-084](/kb/rules/e-buy-1/#e-buy-084), [E-BUY-085](/kb/rules/e-buy-1/#e-buy-085), [E-BUY-086](/kb/rules/e-buy-1/#e-buy-086) | Reverse intercompany mapping refused |
| TRD-R-085 | [E-BUY-022](/kb/rules/e-buy-1/#e-buy-022), [E-BUY-023](/kb/rules/e-buy-1/#e-buy-023), [E-BUY-087](/kb/rules/e-buy-1/#e-buy-087), [E-BUY-088](/kb/rules/e-buy-1/#e-buy-088), [E-BUY-089](/kb/rules/e-buy-1/#e-buy-089), [E-BUY-090](/kb/rules/e-buy-1/#e-buy-090), [E-BUY-091](/kb/rules/e-buy-1/#e-buy-091) | Only unsubcontracted quantity carried |
| TRD-R-086 | [E-SELL-ORDER-346](/kb/rules/e-sell-order-3/#e-sell-order-346), [E-SELL-ORDER-337](/kb/rules/e-sell-order-3/#e-sell-order-337), [E-SELL-ORDER-362](/kb/rules/e-sell-order-3/#e-sell-order-362), [E-SELL-ORDER-392](/kb/rules/e-sell-order-4/#e-sell-order-392), [E-SELL-ORDER-412](/kb/rules/e-sell-order-4/#e-sell-order-412), [E-SELL-ORDER-422](/kb/rules/e-sell-order-4/#e-sell-order-422) | Drop-ship row not in delivery mapping |
| TRD-R-087 | [E-BUY-068](/kb/rules/e-buy-1/#e-buy-068), [E-BUY-069](/kb/rules/e-buy-1/#e-buy-069), [E-BUY-070](/kb/rules/e-buy-1/#e-buy-070), [E-BUY-071](/kb/rules/e-buy-1/#e-buy-071), [E-BUY-101](/kb/rules/e-buy-1/#e-buy-101), [E-BUY-067](/kb/rules/e-buy-1/#e-buy-067) | Reduce below delivered refused |
| TRD-R-088 | [E-SELL-ORDER-365](/kb/rules/e-sell-order-3/#e-sell-order-365), [E-SELL-ORDER-366](/kb/rules/e-sell-order-3/#e-sell-order-366), [E-BUY-072](/kb/rules/e-buy-1/#e-buy-072) | Over-delivery on one row does not offset |
| TRD-R-089 | [E-CTL-TRADE-252](/kb/rules/e-ctl-trade-3/#e-ctl-trade-252), [E-CTL-TRADE-253](/kb/rules/e-ctl-trade-3/#e-ctl-trade-253), [E-CTL-TRADE-254](/kb/rules/e-ctl-trade-3/#e-ctl-trade-254), [E-CTL-TRADE-258](/kb/rules/e-ctl-trade-3/#e-ctl-trade-258) | Draft row over allowance warns only |
| TRD-R-090 | [E-CTL-TRADE-254](/kb/rules/e-ctl-trade-3/#e-ctl-trade-254), [E-CTL-TRADE-255](/kb/rules/e-ctl-trade-3/#e-ctl-trade-255), [E-CTL-TRADE-256](/kb/rules/e-ctl-trade-3/#e-ctl-trade-256), [E-CTL-TRADE-257](/kb/rules/e-ctl-trade-3/#e-ctl-trade-257) | 105.02 of 100 at 5 percent refused |
| TRD-R-091 | [E-BUY-057](/kb/rules/e-buy-1/#e-buy-057) | Material request over order refused |
| TRD-R-092 | [E-SELL-ORDER-367](/kb/rules/e-sell-order-3/#e-sell-order-367), [E-SELL-ORDER-084](/kb/rules/e-sell-order-1/#e-sell-order-084) | Over-pick refused |
| TRD-R-093 | [E-CTL-TRADE-093](/kb/rules/e-ctl-trade-1/#e-ctl-trade-093), [E-CTL-TRADE-096](/kb/rules/e-ctl-trade-1/#e-ctl-trade-096), [E-CTL-TRADE-097](/kb/rules/e-ctl-trade-1/#e-ctl-trade-097), [E-CTL-TRADE-098](/kb/rules/e-ctl-trade-1/#e-ctl-trade-098), [E-CTL-TRADE-099](/kb/rules/e-ctl-trade-1/#e-ctl-trade-099), [E-CTL-TRADE-100](/kb/rules/e-ctl-trade-1/#e-ctl-trade-100), [E-CTL-TRADE-101](/kb/rules/e-ctl-trade-1/#e-ctl-trade-101), [E-CTL-TRADE-122](/kb/rules/e-ctl-trade-2/#e-ctl-trade-122) | Return dated before original refused |
| TRD-R-094 | [E-CTL-TRADE-103](/kb/rules/e-ctl-trade-1/#e-ctl-trade-103), [E-CTL-TRADE-104](/kb/rules/e-ctl-trade-1/#e-ctl-trade-104), [E-CTL-TRADE-105](/kb/rules/e-ctl-trade-1/#e-ctl-trade-105), [E-CTL-TRADE-106](/kb/rules/e-ctl-trade-1/#e-ctl-trade-106), [E-CTL-TRADE-112](/kb/rules/e-ctl-trade-1/#e-ctl-trade-112), [E-CTL-TRADE-514](/kb/rules/e-ctl-trade-5/#e-ctl-trade-514), [E-CTL-TRADE-515](/kb/rules/e-ctl-trade-5/#e-ctl-trade-515) | Positive return quantity refused |
| TRD-R-095 | [E-CTL-TRADE-102](/kb/rules/e-ctl-trade-1/#e-ctl-trade-102), [E-CTL-TRADE-107](/kb/rules/e-ctl-trade-1/#e-ctl-trade-107), [E-CTL-TRADE-108](/kb/rules/e-ctl-trade-1/#e-ctl-trade-108), [E-CTL-TRADE-109](/kb/rules/e-ctl-trade-1/#e-ctl-trade-109), [E-CTL-TRADE-110](/kb/rules/e-ctl-trade-1/#e-ctl-trade-110), [E-CTL-TRADE-111](/kb/rules/e-ctl-trade-1/#e-ctl-trade-111), [E-CTL-TRADE-113](/kb/rules/e-ctl-trade-1/#e-ctl-trade-113), [E-CTL-TRADE-114](/kb/rules/e-ctl-trade-1/#e-ctl-trade-114), [E-CTL-TRADE-115](/kb/rules/e-ctl-trade-1/#e-ctl-trade-115), [E-CTL-TRADE-116](/kb/rules/e-ctl-trade-1/#e-ctl-trade-116), [E-CTL-TRADE-117](/kb/rules/e-ctl-trade-1/#e-ctl-trade-117), [E-CTL-TRADE-512](/kb/rules/e-ctl-trade-5/#e-ctl-trade-512), [E-CTL-TRADE-513](/kb/rules/e-ctl-trade-5/#e-ctl-trade-513) | Second full return refused |
| TRD-R-096 | [E-CTL-TRADE-094](/kb/rules/e-ctl-trade-1/#e-ctl-trade-094), [E-CTL-TRADE-095](/kb/rules/e-ctl-trade-1/#e-ctl-trade-095) | Purchase return beyond stock at rate refused |
| TRD-R-097 | [E-CTL-TRADE-120](/kb/rules/e-ctl-trade-1/#e-ctl-trade-120), [E-CTL-TRADE-121](/kb/rules/e-ctl-trade-2/#e-ctl-trade-121), [E-CTL-TRADE-123](/kb/rules/e-ctl-trade-2/#e-ctl-trade-123), [E-CTL-TRADE-124](/kb/rules/e-ctl-trade-2/#e-ctl-trade-124), [E-CTL-TRADE-125](/kb/rules/e-ctl-trade-2/#e-ctl-trade-125), [E-CTL-TRADE-126](/kb/rules/e-ctl-trade-2/#e-ctl-trade-126), [E-CTL-TRADE-130](/kb/rules/e-ctl-trade-2/#e-ctl-trade-130), [E-CTL-TRADE-131](/kb/rules/e-ctl-trade-2/#e-ctl-trade-131), [E-CTL-TRADE-132](/kb/rules/e-ctl-trade-2/#e-ctl-trade-132), [E-CTL-TRADE-133](/kb/rules/e-ctl-trade-2/#e-ctl-trade-133), [E-CTL-TRADE-134](/kb/rules/e-ctl-trade-2/#e-ctl-trade-134), [E-CTL-TRADE-135](/kb/rules/e-ctl-trade-2/#e-ctl-trade-135) | Return of fully returned rejection refused |
| TRD-R-098 | [E-CTL-TRADE-136](/kb/rules/e-ctl-trade-2/#e-ctl-trade-136), [E-CTL-TRADE-137](/kb/rules/e-ctl-trade-2/#e-ctl-trade-137), [E-CTL-TRADE-139](/kb/rules/e-ctl-trade-2/#e-ctl-trade-139), [E-CTL-TRADE-152](/kb/rules/e-ctl-trade-2/#e-ctl-trade-152), [E-CTL-TRADE-153](/kb/rules/e-ctl-trade-2/#e-ctl-trade-153), [E-CTL-TRADE-154](/kb/rules/e-ctl-trade-2/#e-ctl-trade-154), [E-CTL-TRADE-168](/kb/rules/e-ctl-trade-2/#e-ctl-trade-168) | Returned serial not offered again |
| TRD-R-099 | [E-CTL-TRADE-018](/kb/rules/e-ctl-trade-1/#e-ctl-trade-018), [E-CTL-TRADE-138](/kb/rules/e-ctl-trade-2/#e-ctl-trade-138), [E-CTL-TRADE-139](/kb/rules/e-ctl-trade-2/#e-ctl-trade-139), [E-CTL-TRADE-140](/kb/rules/e-ctl-trade-2/#e-ctl-trade-140), [E-CTL-TRADE-141](/kb/rules/e-ctl-trade-2/#e-ctl-trade-141), [E-CTL-TRADE-142](/kb/rules/e-ctl-trade-2/#e-ctl-trade-142), [E-CTL-TRADE-143](/kb/rules/e-ctl-trade-2/#e-ctl-trade-143), [E-CTL-TRADE-194](/kb/rules/e-ctl-trade-2/#e-ctl-trade-194), [E-CTL-TRADE-197](/kb/rules/e-ctl-trade-2/#e-ctl-trade-197), [E-CTL-TRADE-516](/kb/rules/e-ctl-trade-5/#e-ctl-trade-516) | Return keeps original cost after price change |
| TRD-R-100 | [E-CTL-TRADE-127](/kb/rules/e-ctl-trade-2/#e-ctl-trade-127), [E-CTL-TRADE-128](/kb/rules/e-ctl-trade-2/#e-ctl-trade-128), [E-CTL-TRADE-129](/kb/rules/e-ctl-trade-2/#e-ctl-trade-129), [E-CTL-TRADE-191](/kb/rules/e-ctl-trade-2/#e-ctl-trade-191), [E-CTL-TRADE-077](/kb/rules/e-ctl-trade-1/#e-ctl-trade-077), [E-CTL-TRADE-248](/kb/rules/e-ctl-trade-3/#e-ctl-trade-248) | Cash refund allocated first |
| TRD-R-337 | [E-SELL-ORDER-462](/kb/rules/e-sell-order-4/#e-sell-order-462) | Closed work order counts produced quantity only |
| TRD-R-338 | [E-SELL-REST-249](/kb/rules/e-sell-rest-3/#e-sell-rest-249) | Last 6 months excludes the current quarter |
| TRD-R-339 | [E-SELL-REST-176](/kb/rules/e-sell-rest-2/#e-sell-rest-176), [E-SELL-REST-250](/kb/rules/e-sell-rest-3/#e-sell-rest-250) | Quantity analysis sums item rows |
| TRD-R-340 | [E-SELL-REST-147](/kb/rules/e-sell-rest-2/#e-sell-rest-147), [E-SELL-REST-248](/kb/rules/e-sell-rest-3/#e-sell-rest-248) | Unknown group filter fails |
| TRD-R-341 | [E-SELL-ORDER-016](/kb/rules/e-sell-order-1/#e-sell-order-016), [E-SELL-ORDER-439](/kb/rules/e-sell-order-4/#e-sell-order-439) | Group copy replaces credit limits |
