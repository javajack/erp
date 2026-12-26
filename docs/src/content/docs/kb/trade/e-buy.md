---
title: "Buying"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 3
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (7,878 lines of logic in 85 files). **432 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **26 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


Rule ids below are written without repeating the prose of the rule; open `research/kb/rules/E-BUY.jsonl` for the exact conditions, boundaries and citations.

## Purpose and scope

The package covers the buying side of trade: the supplier record, requests for quotation, supplier quotations, purchase orders, supplier scorecards, the buying settings, the supplier overview page, the buying reports and a set of helpers shared by purchase documents (last purchase rate, item row checks, outstanding material requests).

Purchase receipts and purchase invoices belong to other packages; they appear here only where buying logic reads them or maps to them. No rule in this package is India-specific, and no document in it writes general, stock or payment ledger entries itself ([E-BUY-053](/kb/rules/e-buy-1/#e-buy-053) only excludes some ledger records from link checks on cancel). Purchase orders change stock bin balances (ordered, requested, subcontract reserved) and progress figures on other documents.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle | Rules |
|---|---|---|---|---|---|
| Buying Settings | Single record of buying configuration | naming, rate control, zero quantity, rejected value, subcontracting switches | read throughout | single | [E-BUY-109](/kb/rules/e-buy-1/#e-buy-109)..113 |
| Customer Number At Supplier | Child row: our customer number with a supplier, per company | `company`, `customer_number` | child of Supplier | none | [E-BUY-114](/kb/rules/e-buy-1/#e-buy-114), 115 |
| Purchase Order | Commitment to buy | supplier, company, currency, items, taxes, status, `per_received`, `per_billed` | Material Request, Supplier Quotation, Blanket Order, Sales Order, receipts, invoices, subcontracting | submittable | [E-BUY-116](/kb/rules/e-buy-1/#e-buy-116)..125 |
| Purchase Order Item | Order line | item, qty, unit, `conversion_factor`, `stock_qty`, rate, schedule date, warehouse, source links | child of Purchase Order | follows parent | [E-BUY-126](/kb/rules/e-buy-2/#e-buy-126)..133 |
| Purchase Order Item Supplied | Raw material to give a subcontractor (older flow) | finished item, raw item, required, supplied, consumed, returned | child of Purchase Order | follows parent | [E-BUY-134](/kb/rules/e-buy-2/#e-buy-134), 135 |
| Purchase Receipt Item Supplied | Raw material consumed at receipt | finished item, raw item, batch and quantity data, order | child of Purchase Receipt (other package) | follows parent | [E-BUY-136](/kb/rules/e-buy-2/#e-buy-136), 137 |
| Request for Quotation | Invitation to suppliers to quote | company, date, items, suppliers, message, email options | Material Request, Opportunity, Supplier Quotation | submittable | [E-BUY-138](/kb/rules/e-buy-2/#e-buy-138)..141 |
| Request for Quotation Item | Requested line | item, qty, units, warehouse, request links | child | follows parent | [E-BUY-142](/kb/rules/e-buy-2/#e-buy-142)..144 |
| Request for Quotation Supplier | Invited supplier | contact, email, `send_email`, `email_sent`, `quote_status` | child | follows parent | [E-BUY-145](/kb/rules/e-buy-2/#e-buy-145), 146 |
| Supplier | Party bought from | name, group, currency, account rows, holds, scorecard switches, portal users, company restrictions, internal flag | accounts, contacts, addresses | not submittable; disabled, on hold, frozen | [E-BUY-147](/kb/rules/e-buy-2/#e-buy-147)..153 |
| Supplier Quotation | A supplier's offer | supplier, validity date, currency, items, taxes, status | Request for Quotation, Material Request, Purchase Order, Quotation | submittable; can expire | [E-BUY-154](/kb/rules/e-buy-2/#e-buy-154)..161 |
| Supplier Quotation Item | Quoted line | qty, rate, units, lead time, request links, `ordered_qty` context | child | follows parent | [E-BUY-162](/kb/rules/e-buy-2/#e-buy-162)..167 |
| Supplier Scorecard | Rolling performance rating of one supplier (one per supplier) | weighting function, criteria, standings, score, status | Supplier | not submittable | [E-BUY-168](/kb/rules/e-buy-2/#e-buy-168)..170 |
| Supplier Scorecard Criteria | Master formula with weight and maximum score | `formula`, `max_score`, `weight` | uses variables | master | [E-BUY-171](/kb/rules/e-buy-2/#e-buy-171)..173 |
| Supplier Scorecard Period | Evaluation of one time slice | supplier, dates, criteria scores, variable values, total score | Supplier Scorecard | submittable | [E-BUY-174](/kb/rules/e-buy-2/#e-buy-174)..176 |
| Supplier Scorecard Scoring Criteria | Criterion row on a scorecard or period | criteria, weight, maximum, formula, score | child | follows parent | [E-BUY-177](/kb/rules/e-buy-2/#e-buy-177), 178 |
| Supplier Scorecard Scoring Standing | Score band row on a scorecard | standing, colour, minimum and maximum grade, restriction and notify switches | child | follows parent | [E-BUY-179](/kb/rules/e-buy-2/#e-buy-179), 180 |
| Supplier Scorecard Scoring Variable | Variable value row on a period | label, parameter name, function path, value | child | follows parent | [E-BUY-181](/kb/rules/e-buy-2/#e-buy-181), 182 |
| Supplier Scorecard Standing | Master standing band | name, colour, grades, switches | copied into scorecards | master | [E-BUY-183](/kb/rules/e-buy-2/#e-buy-183)..185 |
| Supplier Scorecard Variable | Master measure that formulas can use | label, `param_name`, `path` | code function | master | [E-BUY-186](/kb/rules/e-buy-2/#e-buy-186)..188 |

Purchase Order also gets a composite index on item and warehouse through its item table ([E-BUY-094](/kb/rules/e-buy-1/#e-buy-094)).

## Lifecycle and states

**Purchase Order.** Draft, submitted, cancelled, with a derived business status ([E-BUY-027](/kb/rules/e-buy-1/#e-buy-027)). Precedence for an existing order: a requested status is applied first; Closed is preserved unless cancelled; then On Hold, Cancelled, Delivered; then, for submitted orders, Completed, To Pay (advance initiated), To Receive and Bill, To Receive, To Bill; otherwise Draft. New amendments start as Draft. A submitted order that matches none of these conditions (for example billed above 100 percent with no initiated advance) also derives Draft. Users drive Hold, Resume, Close and Reopen ([E-BUY-075](/kb/rules/e-buy-1/#e-buy-075), 076, 100); the status change refreshes bin quantities and agreements ([E-BUY-073](/kb/rules/e-buy-1/#e-buy-073), 074). Progress indicators are [E-BUY-107](/kb/rules/e-buy-1/#e-buy-107).

**Request for Quotation.** Draft while unsubmitted ([E-BUY-226](/kb/rules/e-buy-2/#e-buy-226)), Submitted on submit, Cancelled on cancel ([E-BUY-230](/kb/rules/e-buy-2/#e-buy-230)). Each supplier row has an email-sent flag and a quote status Pending or Received ([E-BUY-240](/kb/rules/e-buy-2/#e-buy-240), 321).

**Supplier Quotation.** Draft, Submitted, Partially Ordered, Ordered, Stopped, Cancelled, Expired ([E-BUY-314](/kb/rules/e-buy-3/#e-buy-314), 319, 320). Daily expiry is [E-BUY-328](/kb/rules/e-buy-3/#e-buy-328); list colours [E-BUY-205](/kb/rules/e-buy-2/#e-buy-205).

**Supplier.** Disabled, On Hold (hold type All, Invoices or Payments, with release date), Frozen ([E-BUY-201](/kb/rules/e-buy-2/#e-buy-201), 254, 255).

**Scorecard.** The status is the name of the standing band that holds the score ([E-BUY-333](/kb/rules/e-buy-3/#e-buy-333), 334). Periods are created already submitted ([E-BUY-341](/kb/rules/e-buy-3/#e-buy-341)).

## Main flows

### Request to quotation to order

1. Open demand is pulled from material requests, or from the requests related to a supplier ([E-BUY-196](/kb/rules/e-buy-2/#e-buy-196), 249). Suppliers are added by group or tag ([E-BUY-197](/kb/rules/e-buy-2/#e-buy-197)).
2. The request is validated ([E-BUY-222](/kb/rules/e-buy-2/#e-buy-222)..229) and submitted, which mails the suppliers ([E-BUY-230](/kb/rules/e-buy-2/#e-buy-230), 233..239). A supplier without a usable user account gets a portal user and contact ([E-BUY-235](/kb/rules/e-buy-2/#e-buy-235)..237). Emails can be previewed ([E-BUY-232](/kb/rules/e-buy-2/#e-buy-232)) and resent ([E-BUY-241](/kb/rules/e-buy-2/#e-buy-241)).
3. A supplier quotes on the portal ([E-BUY-244](/kb/rules/e-buy-3/#e-buy-244)..247; one live quotation per request and supplier) or a user maps the request to a quotation ([E-BUY-195](/kb/rules/e-buy-2/#e-buy-195), 243).
4. The quotation is validated and submitted; request quote status updates ([E-BUY-313](/kb/rules/e-buy-3/#e-buy-313)..321).
5. Quotations are compared (report) and a purchase order is drafted from a quotation ([E-BUY-323](/kb/rules/e-buy-3/#e-buy-323)..325). A selling quotation can be made from it ([E-BUY-327](/kb/rules/e-buy-3/#e-buy-327)). Selected quotations can also be converted to orders in bulk; those orders are inserted with validation switched off ([E-BUY-439](/kb/rules/e-buy-4/#e-buy-439)). The quotation connections panel is [E-BUY-441](/kb/rules/e-buy-4/#e-buy-441). Making a purchase invoice from it is deprecated and neither fills defaults nor recalculates ([E-BUY-326](/kb/rules/e-buy-3/#e-buy-326), 440).

### Purchase order

1. Sources: material requests and supplier quotations ([E-BUY-104](/kb/rules/e-buy-1/#e-buy-104)), outstanding request assignment ([E-BUY-019](/kb/rules/e-buy-1/#e-buy-019)..021, 431), repricing from history ([E-BUY-048](/kb/rules/e-buy-1/#e-buy-048), 049).
2. Draft validation, in order ([E-BUY-026](/kb/rules/e-buy-1/#e-buy-026); closed or held material requests block validation and cancellation, [E-BUY-434](/kb/rules/e-buy-4/#e-buy-434)): shared buying checks, status, supplier and date checks, item row checks ([E-BUY-013](/kb/rules/e-buy-1/#e-buy-013)..017), previous prices, material request hold/closed gate ([E-BUY-018](/kb/rules/e-buy-1/#e-buy-018)), then the specific checks listed under Validations.
3. Submit ([E-BUY-052](/kb/rules/e-buy-1/#e-buy-052)): update source documents, requested and ordered bins, budgets, subcontract reservations, authorisation, blanket agreements, the intercompany link and optional automatic subcontracting ([E-BUY-054](/kb/rules/e-buy-1/#e-buy-054)..066).
4. After submit: receive ([E-BUY-077](/kb/rules/e-buy-1/#e-buy-077)..079), bill ([E-BUY-080](/kb/rules/e-buy-1/#e-buy-080)..083), pay ([E-BUY-103](/kb/rules/e-buy-1/#e-buy-103)), record direct supplier delivery ([E-BUY-067](/kb/rules/e-buy-1/#e-buy-067)..072, 101), edit items where permitted ([E-BUY-050](/kb/rules/e-buy-1/#e-buy-050), 100), close or hold.
5. Cancel ([E-BUY-053](/kb/rules/e-buy-1/#e-buy-053)) reverses the commitments, clears direct-delivery quantities and repairs counterpart references ([E-BUY-065](/kb/rules/e-buy-1/#e-buy-065)).

### Intercompany and subcontracting

- Internal sales order from a purchase order: [E-BUY-041](/kb/rules/e-buy-1/#e-buy-041), 084..086.
- Newer subcontracting flow: the order buys a service and names the finished good ([E-BUY-022](/kb/rules/e-buy-1/#e-buy-022), 023, 039, 040, 051, 098, 099); a Subcontracting Order is mapped from it ([E-BUY-087](/kb/rules/e-buy-1/#e-buy-087)..091).
- Older flow: bill of materials and supplied-material rows on the order ([E-BUY-038](/kb/rules/e-buy-1/#e-buy-038), 063, 097).

### Supplier scorecard

1. Company setup seeds variables and four standings: Very Poor 0 to 30 (blocks requests and orders), Poor 30 to 50 (warns), Average 50 to 80, Excellent 80 to 100 ([E-BUY-343](/kb/rules/e-buy-3/#e-buy-343)).
2. A new scorecard preloads standings and criteria weights ([E-BUY-206](/kb/rules/e-buy-2/#e-buy-206), 207, 346, 357, 443).
3. Saving validates bands and weights and computes score and standing ([E-BUY-329](/kb/rules/e-buy-3/#e-buy-329)..334).
4. After saving, and daily, completed periods are generated, evaluated and submitted ([E-BUY-335](/kb/rules/e-buy-3/#e-buy-335), 339..342, 347..356).
5. The standing writes restriction switches to the supplier and may notify ([E-BUY-333](/kb/rules/e-buy-3/#e-buy-333), 336); deletion lifts them ([E-BUY-337](/kb/rules/e-buy-3/#e-buy-337)).

## Calculations

### Shared helpers

- Number coercion and rounding: [E-BUY-009](/kb/rules/e-buy-1/#e-buy-009).
- Last purchase: newest of order, receipt and invoice, order preferred on equal dates ([E-BUY-010](/kb/rules/e-buy-1/#e-buy-010)); prices normalised to the requested unit and exchange rate ([E-BUY-011](/kb/rules/e-buy-1/#e-buy-011)); item `last_purchase_rate` maintenance ([E-BUY-012](/kb/rules/e-buy-1/#e-buy-012)).
- Bin figures copied to rows: [E-BUY-013](/kb/rules/e-buy-1/#e-buy-013). Outstanding request quantities: [E-BUY-020](/kb/rules/e-buy-1/#e-buy-020), 021.
- Rejected quantity value: [E-BUY-006](/kb/rules/e-buy-1/#e-buy-006)..008.

### Purchase order

- Stock quantity = quantity times conversion factor, rounded only in the cases of [E-BUY-028](/kb/rules/e-buy-1/#e-buy-028). Whole-number units: [E-BUY-033](/kb/rules/e-buy-1/#e-buy-033).
- Service and finished-good quantities are kept in ratio ([E-BUY-023](/kb/rules/e-buy-1/#e-buy-023)).
- Price warnings and controls: quoted rate (difference of at least 0.01, [E-BUY-035](/kb/rules/e-buy-1/#e-buy-035)), minimum order quantity ([E-BUY-036](/kb/rules/e-buy-1/#e-buy-036)), small excess ([E-BUY-037](/kb/rules/e-buy-1/#e-buy-037)), blanket capacity and rate ([E-BUY-044](/kb/rules/e-buy-1/#e-buy-044), 045), excess over quotation ([E-BUY-046](/kb/rules/e-buy-1/#e-buy-046)).
- Source commitments and request progress: [E-BUY-054](/kb/rules/e-buy-1/#e-buy-054), 055, 059, 060.
- Bins: requested ([E-BUY-061](/kb/rules/e-buy-1/#e-buy-061)), ordered ([E-BUY-062](/kb/rules/e-buy-1/#e-buy-062)), legacy reservation ([E-BUY-063](/kb/rules/e-buy-1/#e-buy-063)). Blanket consumption: [E-BUY-064](/kb/rules/e-buy-1/#e-buy-064).
- `per_received` caps each row at its ordered quantity and has no explicit precision ([E-BUY-071](/kb/rules/e-buy-1/#e-buy-071)). Sales delivery figures: [E-BUY-072](/kb/rules/e-buy-1/#e-buy-072).
- Mapping balances: receipt ([E-BUY-078](/kb/rules/e-buy-1/#e-buy-078)), invoice ([E-BUY-080](/kb/rules/e-buy-1/#e-buy-080), 081), internal sales ([E-BUY-086](/kb/rules/e-buy-1/#e-buy-086)), subcontracting ([E-BUY-090](/kb/rules/e-buy-1/#e-buy-090)).
- Defaults: payable currency ([E-BUY-030](/kb/rules/e-buy-1/#e-buy-030)), required date ([E-BUY-031](/kb/rules/e-buy-1/#e-buy-031)), history price display ([E-BUY-032](/kb/rules/e-buy-1/#e-buy-032)), clearing of unused blanket links ([E-BUY-025](/kb/rules/e-buy-1/#e-buy-025)), schedule date from the material request ([E-BUY-047](/kb/rules/e-buy-1/#e-buy-047)), exchange rate on mapped documents ([E-BUY-079](/kb/rules/e-buy-1/#e-buy-079)).

### Scorecard score

- Each criterion formula has its variables replaced by two-decimal values, is evaluated with only `max` and `min`, and is limited to 0..maximum ([E-BUY-352](/kb/rules/e-buy-3/#e-buy-352), 355).
- Period score = sum of score times weight divided by maximum ([E-BUY-353](/kb/rules/e-buy-3/#e-buy-353)).
- Overall score = sum of weighted period scores divided by the sum of weighted maxima, times 100, one decimal; 100 when there is nothing to weigh ([E-BUY-332](/kb/rules/e-buy-3/#e-buy-332), 354).
- Period end dates per week, month and year: [E-BUY-342](/kb/rules/e-buy-3/#e-buy-342).

| Variable | Measure | Rule |
|---|---|---|
| Total working days | calendar days | [E-BUY-360](/kb/rules/e-buy-3/#e-buy-360) |
| Total item days, days late | schedule-to-end days times quantity | [E-BUY-361](/kb/rules/e-buy-3/#e-buy-361), 365 |
| Shipment cost: total, delayed, on time | company-currency amounts | [E-BUY-362](/kb/rules/e-buy-3/#e-buy-362)..364 |
| Shipments: on time, late, total, receipt lines | line counts | [E-BUY-366](/kb/rules/e-buy-3/#e-buy-366)..369 |
| Received, rejected, accepted amount and quantity | receipt lines in the period | [E-BUY-370](/kb/rules/e-buy-3/#e-buy-370)..375 |
| Ordered and invoiced quantity | document totals | [E-BUY-376](/kb/rules/e-buy-4/#e-buy-376), 377 |
| Requests, request lines, quotations, quotation lines, response days | sourcing activity | [E-BUY-378](/kb/rules/e-buy-4/#e-buy-378)..382 |

None of these measures filters by company.

### Supplier overview

Period ranges ([E-BUY-284](/kb/rules/e-buy-3/#e-buy-284)); net purchases and change against the prior year ([E-BUY-288](/kb/rules/e-buy-3/#e-buy-288), 289); monthly purchased and paid ([E-BUY-290](/kb/rules/e-buy-3/#e-buy-290)..292); delivery performance and on-time rate ([E-BUY-293](/kb/rules/e-buy-3/#e-buy-293)..295); pipeline tiles ([E-BUY-296](/kb/rules/e-buy-3/#e-buy-296)..302); payables, ageing, days to pay, advances and currency conversion ([E-BUY-303](/kb/rules/e-buy-3/#e-buy-303)..308, 311); recent transactions ([E-BUY-309](/kb/rules/e-buy-3/#e-buy-309), 310); companies with dealings ([E-BUY-312](/kb/rules/e-buy-3/#e-buy-312)).

## Ledger postings

| Effect | Where it happens | Reversal | Rules |
|---|---|---|---|
| General, stock and payment ledgers | none written by this package | not applicable | [E-BUY-053](/kb/rules/e-buy-1/#e-buy-053) |
| Stock bin: requested quantity | order submit, cancel, status change | recomputed from live documents | [E-BUY-061](/kb/rules/e-buy-1/#e-buy-061) |
| Stock bin: ordered quantity | same | recomputed | [E-BUY-062](/kb/rules/e-buy-1/#e-buy-062) |
| Stock bin: reserved for subcontracting (older flow) | same | recomputed | [E-BUY-063](/kb/rules/e-buy-1/#e-buy-063) |
| Source document ordered quantities | submit, cancel | recomputed excluding the cancelled order | [E-BUY-054](/kb/rules/e-buy-1/#e-buy-054), 055, 059, 060 |
| Blanket Order consumption | submit, cancel, state change | recomputed | [E-BUY-064](/kb/rules/e-buy-1/#e-buy-064) |

Rejected-goods valuation rules ([E-BUY-007](/kb/rules/e-buy-1/#e-buy-007), 008) decide what other packages post.

## Validations by document

| Document | Check | Rules |
|---|---|---|
| Buying Settings | derived switches forced or cleared | [E-BUY-001](/kb/rules/e-buy-1/#e-buy-001)..004 |
| All buying transactions | warehouse required, item end of life and disabled, duplicate rows, hold or closed source | [E-BUY-014](/kb/rules/e-buy-1/#e-buy-014)..018 |
| All buying transactions | quantity and rate signs; over-order allowance | [E-BUY-056](/kb/rules/e-buy-1/#e-buy-056), 057 |
| Purchase Order | scorecard block or warning | [E-BUY-029](/kb/rules/e-buy-1/#e-buy-029) |
| Purchase Order | linked material request Closed or On Hold (also on cancel) | [E-BUY-434](/kb/rules/e-buy-4/#e-buy-434) |
| Purchase Order | whole units; origin consistency; quoted rate | [E-BUY-033](/kb/rules/e-buy-1/#e-buy-033)..035 |
| Purchase Order | minimum quantity; blanket identity and capacity | [E-BUY-036](/kb/rules/e-buy-1/#e-buy-036), 043, 044 |
| Purchase Order | subcontracting prerequisites; intercompany pairing | [E-BUY-038](/kb/rules/e-buy-1/#e-buy-038)..041 |
| Purchase Order | header warehouse reconciliation and recheck of write permission | [E-BUY-042](/kb/rules/e-buy-1/#e-buy-042) |
| Purchase Order | modification conflict on status change | [E-BUY-073](/kb/rules/e-buy-1/#e-buy-073) |
| Purchase Order (direct delivery) | permission, row choice, quantity bounds | [E-BUY-067](/kb/rules/e-buy-1/#e-buy-067)..069 |
| Request for Quotation | unique suppliers, holds, disabled or frozen, scorecard block, lines, source consistency | [E-BUY-224](/kb/rules/e-buy-2/#e-buy-224)..226, 229 |
| Request for Quotation (portal) | portal user, listed supplier, one quotation, rows of this request | [E-BUY-244](/kb/rules/e-buy-3/#e-buy-244), 245, 247 |
| Supplier Quotation | status set, whole units, validity date | [E-BUY-314](/kb/rules/e-buy-3/#e-buy-314), 315, 317 |
| Supplier Quotation | material request comparison that currently checks nothing | [E-BUY-316](/kb/rules/e-buy-3/#e-buy-316) |
| Supplier | account rows and currencies, leaf group, contact and address ownership, one internal supplier per company, merge currency | [E-BUY-262](/kb/rules/e-buy-3/#e-buy-262)..266, 268, 270, 438 |
| Supplier Scorecard | bands do not overlap and reach 100; weights total 100 | [E-BUY-330](/kb/rules/e-buy-3/#e-buy-330), 331 |
| Supplier Scorecard Criteria | only defined variables; evaluates with zero and one | [E-BUY-344](/kb/rules/e-buy-3/#e-buy-344), 345 |
| Supplier Scorecard Period | dates, overlap, weights | [E-BUY-347](/kb/rules/e-buy-3/#e-buy-347)..350 |
| Supplier Scorecard Variable | path points to existing code | [E-BUY-359](/kb/rules/e-buy-3/#e-buy-359) |
| Reports | filter checks | [E-BUY-383](/kb/rules/e-buy-4/#e-buy-383), 398, 406, 410 |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Buying Settings `supp_master_name` | supplier naming: by name, series or automatic | [E-BUY-002](/kb/rules/e-buy-1/#e-buy-002), 005, 200, 256, 262, 270 |
| Buying Settings `supplier_group`, `buying_price_list` | global defaults; price list fallback | [E-BUY-001](/kb/rules/e-buy-1/#e-buy-001), 243, 246 |
| `maintain_same_rate`, `maintain_same_rate_action`, `role_to_override_stop_action` | rate must match quotation: stop or warn; override role | [E-BUY-004](/kb/rules/e-buy-1/#e-buy-004), 035 |
| `bill_for_rejected_quantity_in_purchase_invoice`, `set_valuation_rate_for_rejected_materials` | billing and valuing rejected goods | [E-BUY-003](/kb/rules/e-buy-1/#e-buy-003), 007, 008 |
| `set_landed_cost_based_on_purchase_invoice_rate` | forced off when same rate is enforced | [E-BUY-004](/kb/rules/e-buy-1/#e-buy-004) |
| `allow_multiple_items` | repeated item rows allowed | [E-BUY-017](/kb/rules/e-buy-1/#e-buy-017) |
| `disable_last_purchase_rate` | stops rate maintenance and display refresh | [E-BUY-012](/kb/rules/e-buy-1/#e-buy-012), 032 |
| `allow_zero_qty_in_purchase_order`, `..._request_for_quotation`, `..._supplier_quotation` | unit-price lines with no quantity | [E-BUY-024](/kb/rules/e-buy-1/#e-buy-024), 222, 313 |
| `blanket_order_allowance` | expands agreement capacity | [E-BUY-044](/kb/rules/e-buy-1/#e-buy-044) |
| `over_order_allowance` (item value takes priority) | ordering above the requested quantity | [E-BUY-057](/kb/rules/e-buy-1/#e-buy-057) |
| `allow_negative_rates_for_items` | permits negative rates | [E-BUY-056](/kb/rules/e-buy-1/#e-buy-056) |
| `use_transaction_date_exchange_rate` | exchange rate by posting date on mapped documents | [E-BUY-079](/kb/rules/e-buy-1/#e-buy-079) |
| `auto_create_subcontracting_order` | creates the subcontracting order on submit | [E-BUY-066](/kb/rules/e-buy-1/#e-buy-066) |
| `fixed_email` | sender of request emails | [E-BUY-239](/kb/rules/e-buy-2/#e-buy-239) |
| Other declared fields (`po_required`, `pr_required`, backflush, over-transfer, pay button, project update, auto receipt) | declared here, acted on elsewhere | [E-BUY-109](/kb/rules/e-buy-1/#e-buy-109)..111 |
| Stock Settings `allow_to_edit_stock_uom_qty_for_purchase` / `..._sales` | rounding of stock quantities | [E-BUY-028](/kb/rules/e-buy-1/#e-buy-028), 054, 059 |
| Stock Settings `auto_reserve_stock` | stock reservation on subcontracting order | [E-BUY-091](/kb/rules/e-buy-1/#e-buy-091) |
| Accounts Settings `use_legacy_budget_controller` | line-level budget checks | [E-BUY-052](/kb/rules/e-buy-1/#e-buy-052) |
| System Settings `rounding_method`, default `float_precision` | rounding behaviour | [E-BUY-009](/kb/rules/e-buy-1/#e-buy-009), 412, 424 |
| Default `enable_common_party_accounting` | offers linking a supplier to a customer | [E-BUY-200](/kb/rules/e-buy-2/#e-buy-200) |
| Supplier `prevent_pos`, `prevent_rfqs`, `warn_pos`, `warn_rfqs`, `on_hold` | blocks and warnings | [E-BUY-029](/kb/rules/e-buy-1/#e-buy-029), 225, 255, 333 |
| Request `send_attached_files`, `send_document_print`, `email_template` | email content | [E-BUY-223](/kb/rules/e-buy-2/#e-buy-223), 238, 239 |
| Portal Menu Item for requests | portal link and resend permission | [E-BUY-234](/kb/rules/e-buy-2/#e-buy-234), 241 |

## Scheduled and background work

| Job | When | What | Rule |
|---|---|---|---|
| Expire supplier quotations | daily maintenance | bulk status update without document hooks | [E-BUY-328](/kb/rules/e-buy-3/#e-buy-328) |
| Refresh scorecards | daily maintenance | per scorecard with savepoint and error log | [E-BUY-339](/kb/rules/e-buy-3/#e-buy-339), 340 |

Related automatic work on save or submit: [E-BUY-066](/kb/rules/e-buy-1/#e-buy-066), 257..259, 269, 335.

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `get_linked_material_requests` | outstanding request lines for items | [E-BUY-019](/kb/rules/e-buy-1/#e-buy-019), 020 |
| `PurchaseOrder.get_last_purchase_rate` | reprice from history | [E-BUY-048](/kb/rules/e-buy-1/#e-buy-048), 049 |
| `update_dropship_received_qty` | record direct delivery | [E-BUY-067](/kb/rules/e-buy-1/#e-buy-067)..070 |
| `update_status`, `close_or_unclose_purchase_orders` | status changes | [E-BUY-075](/kb/rules/e-buy-1/#e-buy-075), 076 |
| `make_purchase_receipt` | map receipt | [E-BUY-077](/kb/rules/e-buy-1/#e-buy-077)..079 |
| `make_purchase_invoice`, `make_purchase_invoice_from_portal` (order) | map invoice | [E-BUY-080](/kb/rules/e-buy-1/#e-buy-080)..083 |
| `make_inter_company_sales_order` | counterpart sales order | [E-BUY-084](/kb/rules/e-buy-1/#e-buy-084)..086 |
| `make_subcontracting_order` | subcontracting order | [E-BUY-087](/kb/rules/e-buy-1/#e-buy-087)..091 |
| `get_supplier_email_preview`, `send_supplier_emails`, `get_pdf` | request email and PDF | [E-BUY-232](/kb/rules/e-buy-2/#e-buy-232), 241, 248 |
| `make_supplier_quotation_from_rfq`, `create_supplier_quotation` | quotation from request, desk and portal | [E-BUY-243](/kb/rules/e-buy-3/#e-buy-243)..247 |
| `get_item_from_material_requests_based_on_supplier`, `get_supplier_tag`, `get_rfq_containing_supplier` | pickers | [E-BUY-249](/kb/rules/e-buy-3/#e-buy-249)..251 |
| `set_default_supplier` write path | direct row update, no document events | [E-BUY-446](/kb/rules/e-buy-4/#e-buy-446) |
| `get_supplier_group_details`, `get_supplier_primary` | supplier defaults and pickers | [E-BUY-267](/kb/rules/e-buy-3/#e-buy-267), 271 |
| `get_supplier_overview`, `get_supplier_payables`, `get_supplier_transactions`, `get_supplier_companies` | overview page | [E-BUY-274](/kb/rules/e-buy-3/#e-buy-274), 275, 283, 303, 309, 312 |
| `make_purchase_order`, `make_purchase_invoice`, `make_quotation` (supplier quotation) | mappings | [E-BUY-323](/kb/rules/e-buy-3/#e-buy-323)..327 |
| `get_criteria_list`, `get_scoring_standing`, `get_standings_list` | scorecard form loading | [E-BUY-346](/kb/rules/e-buy-3/#e-buy-346), 357, 206, 443 |
| `set_default_supplier` | item default supplier from comparison | [E-BUY-429](/kb/rules/e-buy-4/#e-buy-429) |

Permissions on documents: [E-BUY-113](/kb/rules/e-buy-1/#e-buy-113), 125, 141, 153, 161, 170, 173, 176, 185, 188. Extra checks: [E-BUY-253](/kb/rules/e-buy-3/#e-buy-253), 260, 261, 285..287, 341, 435.

## User interface behaviour

These exist only, or partly, in the browser and must be reproduced by a new client: Buying Settings ([E-BUY-005](/kb/rules/e-buy-1/#e-buy-005)); order form and list ([E-BUY-095](/kb/rules/e-buy-1/#e-buy-095)..108); request form ([E-BUY-189](/kb/rules/e-buy-2/#e-buy-189)..197, 433); supplier form and list ([E-BUY-198](/kb/rules/e-buy-2/#e-buy-198)..201, 432); quotation form and list ([E-BUY-202](/kb/rules/e-buy-2/#e-buy-202)..205); scorecard forms ([E-BUY-206](/kb/rules/e-buy-2/#e-buy-206)..208). Portal and dashboard pages: [E-BUY-092](/kb/rules/e-buy-1/#e-buy-092), 093, 242, 250, 252, 272, 322, 338.

Other naming and definition rules: [E-BUY-124](/kb/rules/e-buy-2/#e-buy-124), 133, 140, 144, 152, 160, 167, 169, 172, 175, 184, 187, 231, 256.

Supplier record automation: primary contact and address creation ([E-BUY-257](/kb/rules/e-buy-3/#e-buy-257), 258), portal users and role ([E-BUY-259](/kb/rules/e-buy-3/#e-buy-259)..261), group defaults, which drop advance accounts ([E-BUY-267](/kb/rules/e-buy-3/#e-buy-267)), deletion cleanup ([E-BUY-269](/kb/rules/e-buy-3/#e-buy-269)).

## India-specific behaviour

None found in this package.

## Reports

| Report | Question it answers | Filters | Columns and figures | Rules |
|---|---|---|---|---|
| Item-wise Purchase History | What was bought, from whom, at what price | company (with its subsidiaries), date range, item group, item, supplier | one row per submitted order line: quantity, company-currency rate and amount, received, billed converted to company currency; bar chart of the top 30 items by amount | [E-BUY-209](/kb/rules/e-buy-2/#e-buy-209), 383..387 |
| Procurement Tracker | Where each requirement stands | company, cost center, project, dates, include completed | unordered request rows, then order lines with estimated cost (share of request amount), actual cost (invoiced, else order amount, 0 if closed), expected and actual delivery | [E-BUY-210](/kb/rules/e-buy-2/#e-buy-210), 388..396 |
| Purchase Analytics | Trend of purchases by supplier, supplier group, item or item group | tree type, basis document, value or quantity, period, dates, company, subsidiaries | period columns from the shared Sales Analytics engine, run once; figures per [E-SELL-REST-170](/kb/rules/e-sell-rest-2/#e-sell-rest-170)..194; dates checked first | [E-BUY-211](/kb/rules/e-buy-2/#e-buy-211), 212, 444 |
| Purchase Order Analysis | What is pending to receive and bill | company, dates, project, orders, status, group by order or item | quantity, received, pending, billed, to bill, amounts and received value; donut of billed against to bill | [E-BUY-213](/kb/rules/e-buy-2/#e-buy-213), 397..405 |
| Purchase Order Trends | Purchases per period | company, period, fiscal year, basis, grouping, items, include closed | stock quantity and company-currency net amount per period; line chart | [E-BUY-214](/kb/rules/e-buy-2/#e-buy-214), 406..408 |
| Requested Items to Order and Receive | Which requested items still need ordering or receipt | company, dates, request, item, group by request | stock quantity, ordered, received, to receive (stock minus received), to order (stock minus ordered); stacked chart of at most 30 items | [E-BUY-215](/kb/rules/e-buy-2/#e-buy-215), 409..414 |
| Subcontract Order Summary | Materials and progress per subcontract order | company, dates, order type, order | order lines joined with supplied materials: required, supplied, returned, consumed | [E-BUY-216](/kb/rules/e-buy-2/#e-buy-216), 415..417 |
| Subcontracted Item To Be Received | Finished goods still due | order type, supplier, dates | required, received, pending | [E-BUY-217](/kb/rules/e-buy-2/#e-buy-217), 418, 419 |
| Subcontracted Raw Materials To Be Transferred | Materials still to send | order type, supplier, dates | net transferred (supplied minus returned) against required | [E-BUY-218](/kb/rules/e-buy-2/#e-buy-218), 420, 421 |
| Supplier Quotation Comparison | Who quoted best | company, dates, item, suppliers, quotations, request, grouping, status, order status, include expired | price, price per stock unit in both currencies, cheapest flag, validity colouring, single-item chart | [E-BUY-219](/kb/rules/e-buy-2/#e-buy-219)..221, 422..428, 430 |

## Porting notes

- The framework supplies the draft, submitted and cancelled lifecycle, event order, transactions, permission filtering and naming series. All must be rebuilt.
- Derived figures (bins, ordered quantities, percentages, blanket consumption) are recomputed from source documents and not incremented. Keep that property so cancel and amend stay correct.
- Concurrency: blanket agreements are locked in sorted order ([E-BUY-043](/kb/rules/e-buy-1/#e-buy-043), 044, 064); portal quotations lock the request row ([E-BUY-245](/kb/rules/e-buy-3/#e-buy-245)). The status conflict check does not lock ([E-BUY-073](/kb/rules/e-buy-1/#e-buy-073)); scorecard period overlap is checked without locks ([E-BUY-348](/kb/rules/e-buy-3/#e-buy-348)).
- Several reports read without record-level permission filtering (procurement tracker, requested items, the two subcontracting reports).
- Formulas and variable paths in scorecards are evaluated or imported by name. Replace with a restricted expression evaluator and an explicit function registry ([E-BUY-345](/kb/rules/e-buy-3/#e-buy-345), 351, 355).
- Stored values that depend on the user's language (request quote status) should become fixed codes ([E-BUY-240](/kb/rules/e-buy-2/#e-buy-240), 321).
- Scorecard validation writes the supplier switches before the scorecard is stored, and deletion lifts them before link checks; both need one transaction ([E-BUY-333](/kb/rules/e-buy-3/#e-buy-333), 337).
- Direct database writes that skip document events: [E-BUY-012](/kb/rules/e-buy-1/#e-buy-012), 328, 446.
- Behaviour noted per rule:
  - [E-BUY-010](/kb/rules/e-buy-1/#e-buy-010): The result is cached for the duration of a request, so repeated lookups with the same arguments do not see later changes.
  - [E-BUY-012](/kb/rules/e-buy-1/#e-buy-012): Later duplicate lines can overwrite earlier ones.
  - [E-BUY-020](/kb/rules/e-buy-1/#e-buy-020): One query is run per input code.
  - [E-BUY-021](/kb/rules/e-buy-1/#e-buy-021): Rounding once at the end avoids accumulating errors when parts of a row are ordered separately.
  - [E-BUY-070](/kb/rules/e-buy-1/#e-buy-070): No comparison with client-reported current quantity or explicit submitted-state guard appears here.
  - [E-BUY-073](/kb/rules/e-buy-1/#e-buy-073): Subtraction depends on database timestamp coercion and does not lock the row.
  - [E-BUY-431](/kb/rules/e-buy-4/#e-buy-431): The clone copies even identity fields before specific overrides.
  - [E-BUY-245](/kb/rules/e-buy-3/#e-buy-245): The lock serialises concurrent portal submissions; keep an equivalent.
  - [E-BUY-245](/kb/rules/e-buy-3/#e-buy-245): This check is made on the portal path; no such check was seen on the desk mapping.
  - [E-BUY-264](/kb/rules/e-buy-3/#e-buy-264): The refusal text refers to customer billing currency even for suppliers.
  - [E-BUY-083](/kb/rules/e-buy-1/#e-buy-083): The authorisation check runs after mapping; check before doing work in a port.
  - [E-BUY-283](/kb/rules/e-buy-3/#e-buy-283): A failure inside a section does not fail the request; it is written to the error log with a title naming the section.
  - [E-BUY-287](/kb/rules/e-buy-3/#e-buy-287): The row filtering is supplied by the framework query builder; a port must apply the same record-level restriction inside aggregates.
  - [E-BUY-290](/kb/rules/e-buy-3/#e-buy-290): The payment entry query goes through the same permission-filtered helper, so entries the user cannot see are left out.
  - [E-BUY-316](/kb/rules/e-buy-3/#e-buy-316): A port must decide whether to keep the current behaviour (no check) or to implement the intended comparison.
  - [E-BUY-321](/kb/rules/e-buy-3/#e-buy-321): The stored status is the translation of the word in the language of the acting user, and the write is repeated inside the loop over request items.
  - [E-BUY-328](/kb/rules/e-buy-3/#e-buy-328): Document hooks, comments and the modification timestamp handling of normal saves are not involved.
  - [E-BUY-332](/kb/rules/e-buy-3/#e-buy-332): The default `weighting_function` defined on the document gives linearly falling weight to older periods; every period is loaded as a full document.
  - [E-BUY-348](/kb/rules/e-buy-3/#e-buy-348): The check reads without locking, so concurrent submissions are not serialised by this code.
  - [E-BUY-351](/kb/rules/e-buy-3/#e-buy-351): The dotted form lets sites plug in their own code. A port needs an explicit registry instead of import by name.
  - [E-BUY-385](/kb/rules/e-buy-4/#e-buy-385): Both master tables are read in full on every run, a cost that grows with the number of records.
  - [E-BUY-415](/kb/rules/e-buy-4/#e-buy-415): The order type taken from the filter is used as the document type and table name without a server-side check of allowed values.

## Open questions

- [E-BUY-026](/kb/rules/e-buy-1/#e-buy-026): Which additional inherited controller or installed app validations run at this site?
- [E-BUY-038](/kb/rules/e-buy-1/#e-buy-038): How do site-specific BOM explosion and backflush choices affect generated legacy rows?
- [E-BUY-052](/kb/rules/e-buy-1/#e-buy-052): What limits and approval combinations are installed in the external budget and authorization controllers?
- [E-BUY-079](/kb/rules/e-buy-1/#e-buy-079): Which exchange quote providers and tax templates will the target site configure?
- [E-BUY-082](/kb/rules/e-buy-1/#e-buy-082): How does the external invoice controller distribute each advance and schedule remainder?
- [E-BUY-230](/kb/rules/e-buy-2/#e-buy-230): Whether the reset of email and quote status on rows that are not mailed is stored depends on the framework submit order.
- [E-BUY-243](/kb/rules/e-buy-3/#e-buy-243): Which company currency the lookup without a company returns on a multi-company site.
- [E-BUY-240](/kb/rules/e-buy-2/#e-buy-240): No caller of this method was found in the source; the quotation controller has its own method of the same name that drives status on submit and cancel.
- [E-BUY-261](/kb/rules/e-buy-3/#e-buy-261): No caller of this helper was found in the source; validation uses the shared portal role function.
- [E-BUY-291](/kb/rules/e-buy-3/#e-buy-291): That only the lines of this supplier (not other lines of the same entry) are returned depends on how the framework joins the child table for both filter and selected fields; the code relies on it.
- [E-BUY-316](/kb/rules/e-buy-3/#e-buy-316): Whether a site adds custom fields with the two looked-up names cannot be established from the code.
- [E-BUY-346](/kb/rules/e-buy-3/#e-buy-346): Whether the framework list query applies a default row limit is not shown by this code.
- [E-BUY-427](/kb/rules/e-buy-4/#e-buy-427): Whether a currency without a symbol makes the comparison chart fail depends on how the record was stored.
- The column calculations of Purchase Analytics are owned by another package ([E-SELL-REST-170](/kb/rules/e-sell-rest-2/#e-sell-rest-170)..194).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-buy-1/) | E-BUY-001 to E-BUY-121 |
| [Part 2](/kb/rules/e-buy-2/) | E-BUY-122 to E-BUY-241 |
| [Part 3](/kb/rules/e-buy-3/) | E-BUY-242 to E-BUY-370 |
| [Part 4](/kb/rules/e-buy-4/) | E-BUY-371 to E-BUY-446 |
