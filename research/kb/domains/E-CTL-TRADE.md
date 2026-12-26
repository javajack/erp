# Trade controllers and linked document progress

## Purpose and scope

This chapter describes the shared buying, selling, return and status logic in ERPNext version 16 at commit `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`, reviewed on 26 December 2026. The package contains four Python modules and three browser scripts. The application hook inventory has no direct event, override, asset path or scheduled callback pointing into these files. The entry points here are inherited methods, calls by other controllers, exposed methods and browser events.

The package defines no document schemas, reports or test cases in its checklists. The entities below are consumers, links and records that the controllers read or change. The rule file gives the source window for each decision. All 233 required functions have rule evidence, so the disposition file is empty. No runtime or test results are inferred from reading the code.

Follow three quantities independently. A purchase line has accepted and rejected quantities in the transaction unit. Its stock movements use converted units. A prior order or receipt can use a third representation for measuring progress, such as an aggregate rounded only after summing. Keeping the original row link matters whenever a partial return can exhaust the posted balance through rounding. See E-CTL-TRADE-056, E-CTL-TRADE-061–E-CTL-TRADE-067, E-CTL-TRADE-091–E-CTL-TRADE-092 and E-CTL-TRADE-108–E-CTL-TRADE-121.

The second half of the rule set (E-CTL-TRADE-407 onwards) covers the services these controllers lean on: numeric rounding and precision, serial and batch bundles, stock posting guards, stock valuation, reservations, pricing, tax templates, currency quotes, advances, budgets and browser rounding.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| Supplier Quotation, Purchase Order | Offered and ordered purchases | Supplier, terms, unit prices, scheduled quantities | Supplier, Material Request, purchase details | Submitted, expired, stopped, ordered, on hold, closed, cancelled (E-CTL-TRADE-238, E-CTL-TRADE-240) |
| Purchase Receipt, Purchase Invoice | Acceptance, rejection and billing | Received, accepted and rejected units, factor, stock and valuation amounts | Order rows, receipt details, supplier, transit and rejection warehouses | Stock update, return, old subcontract flow, document status (E-CTL-TRADE-003, E-CTL-TRADE-052–E-CTL-TRADE-060) |
| Subcontracting Receipt | Finished goods with a separate return path | Acceptance, rejection, process loss and supplier location | Original receipt child and subcontracting order | Return from rejected location (E-CTL-TRADE-131–E-CTL-TRADE-132, E-CTL-TRADE-518) |
| Lead, Opportunity, Quotation | Potential customer and proposed sale | Party, quotation references, alternatives, ordered stock | Customer, quotation items and orders | Lost, converted, ordered, closed (E-CTL-TRADE-235–E-CTL-TRADE-237) |
| Sales Order, Delivery Note | Order commitment and physical fulfillment | Ordered, delivered, billed and returned quantities | Reservations, packed items, picks and invoice links | Skip delivery, advance request, return, hold and close (E-CTL-TRADE-188–E-CTL-TRADE-192, E-CTL-TRADE-239, E-CTL-TRADE-241) |
| Sales Invoice, POS Invoice | Customer billing and refunds | Stock flag, party currency, tenders, change | Delivery, original invoice, POS details, payment rows | Consolidated, POS, debit note, return (E-CTL-TRADE-122–E-CTL-TRADE-129, E-CTL-TRADE-156–E-CTL-TRADE-160) |
| Item, Item Default, Item Manufacturer, UOM | Product eligibility, company defaults and conversion | Stock and asset flags, unit factors, maker and part, limits | Item group, brand, supplier and company | Enabled, whole units, positive conversion (E-CTL-TRADE-004, E-CTL-TRADE-024, E-CTL-TRADE-033, E-CTL-TRADE-381, E-CTL-TRADE-386) |
| Product Bundle, Packed Item | Commercial product and physical components | Parent detail, component, stock units, incoming cost | Order packed detail, delivery or returned component | Enabled, delivered or reversed (E-CTL-TRADE-107, E-CTL-TRADE-141–E-CTL-TRADE-142, E-CTL-TRADE-186, E-CTL-TRADE-403–E-CTL-TRADE-404) |
| Serial and Batch Bundle, Serial and Batch Entry | Group of identified stock units | Serial, batch, quantity, location, direction and rate | Voucher and detail, Stock Ledger Entry | Draft, submitted, cancelled, rejected (E-CTL-TRADE-008–E-CTL-TRADE-017, E-CTL-TRADE-145–E-CTL-TRADE-155) |
| Stock Ledger Entry, Bin, Putaway Rule | Dated stock movements, current position and capacity | Signed quantity, value, queue, available space | Item and warehouse pair | Cancellation, direction, enabled rule (E-CTL-TRADE-071–E-CTL-TRADE-076, E-CTL-TRADE-387, E-CTL-TRADE-397) |
| Purchase Taxes and Charges, GL Entry | Valuation allocations and financial postings | Tax category, charge type, account, amount and currency | Company, item tax details, voucher | Deduction, allocation flags and reversal (E-CTL-TRADE-026–E-CTL-TRADE-027, E-CTL-TRADE-034–E-CTL-TRADE-048, E-CTL-TRADE-394–E-CTL-TRADE-396) |
| Asset, Asset Movement | Acquired asset and related movements | Location, quantity, acquisition values | Purchase header and row | Automatic, grouped, draft, submitted, cancelled (E-CTL-TRADE-028–E-CTL-TRADE-029, E-CTL-TRADE-082–E-CTL-TRADE-088) |
| Sales Team, Sales Person, Sales Partner | Commission and allocation recipients | Rate, share, incentives | Historical team sources and partner | Enabled, inherited or newly assigned (E-CTL-TRADE-174–E-CTL-TRADE-180) |
| Stock Reservation Entry, Pick List | Stock set aside and identified for delivery | Detail, warehouse, reserved, delivered, serials and batches | Order rows and packed rows | Submitted, partially used, delivered, closed (E-CTL-TRADE-212–E-CTL-TRADE-230, E-CTL-TRADE-247) |
| Material Request | Requested procurement, production or movement | Request type, ordered and received percentages | Order and receipt rows | Stopped, pending, partial or complete (E-CTL-TRADE-243, E-CTL-TRADE-279) |
| POS Opening Entry, POS Closing Entry, Transaction Deletion Record | Other users of the shared status map | Closing link and current status | Session or deletion workflow | Open, queued, failed, completed and cancellation as applicable (E-CTL-TRADE-244–E-CTL-TRADE-246) |
| Payment Schedule, Payment Request, Quality Inspection | Installments, requests and inspection links | Dates, amount, reference, sample size and inspection direction | Header and individual rows | Selected, saved, permitted and linked (E-CTL-TRADE-298, E-CTL-TRADE-308–E-CTL-TRADE-310, E-CTL-TRADE-367, E-CTL-TRADE-370–E-CTL-TRADE-371) |
| Item Price, Blanket Order | Stored prices and framework agreements | List, unit, party, batch, validity, agreed and ordered quantity | Item, party, order rows | Valid dates, submitted, stopped or closed rows (E-CTL-TRADE-450, E-CTL-TRADE-461, E-CTL-TRADE-478–E-CTL-TRADE-483) |
| Currency Exchange, Pegged Currencies | Stored and pegged quotes | Date, direction, rate, ratio | Price lists and documents | Stale cutoff, provider disabled (E-CTL-TRADE-466–E-CTL-TRADE-467) |
| Item Tax Template, Sales and Purchase Taxes and Charges Template | Reusable tax rates and charge rows | Effective date, rate band, category, accounts | Item, item group, party, company | Disabled, effective (E-CTL-TRADE-471–E-CTL-TRADE-474) |
| Payment Entry, Journal Entry | Advances to allocate | Party account, unallocated amount, exchange rate | Orders and invoices | Submitted, linked or unallocated (E-CTL-TRADE-468–E-CTL-TRADE-470) |
| Budget | Spending limits by dimension and account | Annual and monthly amounts, actions | Company, fiscal year, orders, requests, ledger | Submitted, Stop, Warn (E-CTL-TRADE-485–E-CTL-TRADE-491) |
| Item Standard Cost, Repost Item Valuation, Stock Closing Entry, Period Closing Voucher | Valuation boundaries and freezes | Effective date, status, closing date | Stock ledger | Queued, skipped, outdated (E-CTL-TRADE-419–E-CTL-TRADE-420, E-CTL-TRADE-503) |

## Lifecycle and states

A new amendment starts in Draft in the mapped status setter. An ordinary new document leaves the method immediately. Discard writes Cancelled when a status field exists. On a saved document an explicit requested status becomes an input to evaluation. A changed result may add a label comment, and persistence depends on the update flag. A caller that only asks for status receives a field mapping. E-CTL-TRADE-231–E-CTL-TRADE-234 specify these separate operations.

**Status priority matters.** The last matching entry in the source map wins. The table below is in evaluation order. Each first match terminates the search. These are the shared defaults. A document-specific status method can return additional fields.

| Document | Priority and boundaries | Rules |
|---|---|---|
| Lead and Opportunity | A lead prioritizes conversion, then quotation, opportunity and lost quotation. A closed opportunity stays closed. Ordered quotations can convert it and an active quotation outranks a lost one. Both can reopen after loss of links. | E-CTL-TRADE-235–E-CTL-TRADE-236 |
| Quotation and Supplier Quotation | Cancellation wins, then full and partial ordering. Customer alternatives count by group. Customer loss and supplier stoppage precede ordinary open or submitted states. A supplier quote expires only after its validity date. | E-CTL-TRADE-237–E-CTL-TRADE-238 |
| Sales Order | Preserve On Hold and then noncancelled Closed. After cancellation checks, completion outranks a payment request. Delivery may be skipped. Billing and delivery use at least 100 percent. Remaining submitted states indicate which work is outstanding. | E-CTL-TRADE-239 |
| Purchase Order | Keep noncancelled Closed, then On Hold. Cancellation outranks Delivered. Completion needs at least 100 percent received and exactly 100 billed. An initiated advance can outrank the pending states. Excess billing can fall through to Draft. | E-CTL-TRADE-240 |
| Delivery Note | Noncancelled closure and cancellation precede progress. An unbilled return takes priority over full return of the original. Completion needs exactly 100 percent billed. | E-CTL-TRADE-241 |
| Purchase Receipt | Closure and cancellation precede completion. Billing at least 100 percent suffices. An ordinary zero-total receipt can also complete unless fully returned. Return Issued precedes Return here. | E-CTL-TRADE-242 |
| Material Request | Among submitted active requests check partial ordering and partial receipt before completion. Purchase uses the received percentage for receipt. Customer Provided uses ordering. Transfer and issue have dedicated outcomes. Cancellation outranks Stopped. | E-CTL-TRADE-243 |
| POS and deletion records | A submitted opening follows its closing link. A closing preserves failure or queue state unless cancelled. A deletion record completes on submission and otherwise shows Draft. | E-CTL-TRADE-244–E-CTL-TRADE-246 |
| Pick List | Cancellation wins. Delivery follows delivery status. Other purposes require nonzero picked and positive transferred totals, then test every location for completion. | E-CTL-TRADE-247, E-CTL-TRADE-402 |

## Main flows

### Receive and value purchases

A Purchase Order replaces the buying load step, so it gets neither the backflush flag nor the draft terms display (E-CTL-TRADE-005–E-CTL-TRADE-006). A Request for Quotation does not run the buying validation (E-CTL-TRADE-002).

Buying setup exempts its price list fields from field permission levels (E-CTL-TRADE-001). Documents without stock or asset items move valuation tax categories to Total (E-CTL-TRADE-025), selected addresses are rendered (E-CTL-TRADE-032), rows must be purchasable items (E-CTL-TRADE-090) and price list currency and exchange rates are defaulted (E-CTL-TRADE-414).

1. Resolve terms and standalone debit prices before inherited validation. Fill supplier and party gaps, prefer the first applicable supplier default and preserve explicit contact choices. For a changed manufacturer only replace an unchanged invalid part number. See E-CTL-TRADE-002–E-CTL-TRADE-007 and E-CTL-TRADE-018–E-CTL-TRADE-024.
2. Check units, infer a missing received total, validate acceptance and rejection, and determine which stock can be routed through the selected warehouses. Stock-updating invoices cannot include an existing receipt. Check projected stock, duplicates, item life and putaway capacity (E-CTL-TRADE-055–E-CTL-TRADE-060, E-CTL-TRADE-381–E-CTL-TRADE-387).
3. For internal supply collect the delivery bundles, including component references. Deduct prior net batch consumption. Keep a transit package for an internal transfer without rejected stock. A split needs separate accepted and rejected packages, with mutually excluded serial numbers. Rebuild mismatched drafts after edits (E-CTL-TRADE-008–E-CTL-TRADE-017, E-CTL-TRADE-068–E-CTL-TRADE-070).
4. Choose valuation charges, spread amounts, apply the billed quantity basis and add applicable landed costs and adjustments. Internal receipt prices may come from a returned purchase, a packed component, a sales detail or the source warehouse (E-CTL-TRADE-036–E-CTL-TRADE-051, E-CTL-TRADE-390–E-CTL-TRADE-392).
5. Refresh order quantities, build movements in order, and submit the batch with the caller's negative-stock and landed-cost choices. When the calling voucher builds a financial map, the purchase-expense switch can add a matched pair (E-CTL-TRADE-072–E-CTL-TRADE-078, E-CTL-TRADE-393–E-CTL-TRADE-397).
6. On ordinary submission process eligible fixed assets before refreshing the last purchase rate. On cancellation run inherited cancellation first, recalculate the rate from remaining history and clean up linked assets. Returns skip these local submission and cancellation actions (E-CTL-TRADE-079–E-CTL-TRADE-088, E-CTL-TRADE-389).

### Sell, reserve and deliver

1. Resolve customer or lead, tax template and company contact. Check the customer hold, unit and item status, discount, last purchase rate and eligible valuation floor. Apply stock unit conversion, order references, profit, addresses and company-specific income defaults (E-CTL-TRADE-161–E-CTL-TRADE-173, E-CTL-TRADE-181–E-CTL-TRADE-184, E-CTL-TRADE-190, E-CTL-TRADE-203–E-CTL-TRADE-211, E-CTL-TRADE-224).
2. Validate team eligibility and percentages. Preserve the rate for the same saved row and person before considering return history and master data. Later submitted edits recalculate partner and team amounts unless the team table is unchanged (E-CTL-TRADE-165, E-CTL-TRADE-174–E-CTL-TRADE-180).
3. Resolve reservation warehouses and any required produced serials. Duplicate eligible pick bundles after removing units already delivered. Populate missing component tracking after the order quantities are known (E-CTL-TRADE-166, E-CTL-TRADE-185, E-CTL-TRADE-212–E-CTL-TRADE-213, E-CTL-TRADE-220–E-CTL-TRADE-226).
4. Expand bundles into physical components. Assign cost from current stock or a linked return. Post source and optional target in the order required by submission, cancellation or return (E-CTL-TRADE-186–E-CTL-TRADE-202, E-CTL-TRADE-398–E-CTL-TRADE-400).
5. Consume tracked reservations before quantity reservations. Share serials and batches across the reservations for a row. A return skips this delivered-quantity mechanism. Cancellation restores only the cancelled delivery's share first, protecting stock still delivered elsewhere. Restore quantity allocations next, then any remaining matching tracking. Reconcile excess only for ordinary rows (E-CTL-TRADE-214–E-CTL-TRADE-219, E-CTL-TRADE-227–E-CTL-TRADE-230, E-CTL-TRADE-403).

### Construct and validate a return

1. Map a submitted original to the same type. Disallow a consolidated POS sales invoice. Select eligible rows and clear pricing rules, automatic advances and specified invoice links. Negate fixed taxes and discounts and map payments according to invoice type (E-CTL-TRADE-122–E-CTL-TRADE-130).
2. Subtract submitted return totals per original detail or purchase warehouse. If the remainder cannot round-trip through the original unit, switch the whole row to the stock unit and rescale its prices. A rejection-only return uses the original rejected location as its main warehouse. Remove spent rows in this mode (E-CTL-TRADE-116–E-CTL-TRADE-121, E-CTL-TRADE-131–E-CTL-TRADE-137).
3. For linked returns validate original existence and party. Only the matching-company, matching-party submitted branch tests timestamp, currency, exchange and sales stock compatibility. Validate detail and item-wide limits before consuming each row for later checks. A delivery component has its own cumulative limit (E-CTL-TRADE-093, E-CTL-TRADE-096–E-CTL-TRADE-115, E-CTL-TRADE-404).
4. Determine original cost and available serials or batches. Match packed delivery components separately when several delivered locations contribute. Subtract each selection before proceeding to the next row. A submitted purchase return from a different location must find enough eligible stock in that warehouse at the receipt rate (E-CTL-TRADE-094–E-CTL-TRADE-095, E-CTL-TRADE-138–E-CTL-TRADE-155).
5. Apply the normal document's stock posting path with signed return quantities. A return and cancellation of that return have opposite physical effects. Keep the original movement quantities when cancellation or reposting requires them (E-CTL-TRADE-061–E-CTL-TRADE-076, E-CTL-TRADE-200–E-CTL-TRADE-202).

### Update linked progress

1. Read each updater configuration independently. Use its source table, link and expression, optional second source, target detail and parent references. Include the current voucher on submission and exclude it otherwise. Write detail sums before parent progress (E-CTL-TRADE-248, E-CTL-TRADE-259–E-CTL-TRADE-260).
2. Collect distinct parent references unless the configuration directs the operation to a header link. Apply a provided billing percentage or compute capped progress, derive an optional keyword status and run the target's own status resolver against the changed values. Skip identical writes only when modification updates are disabled (E-CTL-TRADE-261–E-CTL-TRADE-265).
3. Refresh blanket orders. Check all applicable child signs and rates, then select linked overflow candidates. Billing returns may reduce the candidate set. Installation cancellation bypasses the capacity check. Apply item or global allowances, role exceptions and warnings (E-CTL-TRADE-249–E-CTL-TRADE-258).

### Browser edits

1. On load configure party searches, supported fields and default warehouses. Supplier, customer, company and project changes can trigger dependent address, account, tax and cost center changes. Draft purchase actions include splitting quantities against pending material requests and importing product bundles (E-CTL-TRADE-266–E-CTL-TRADE-297, E-CTL-TRADE-299, E-CTL-TRADE-305–E-CTL-TRADE-307, E-CTL-TRADE-325–E-CTL-TRADE-328).
2. Item selection runs on the server by default when legacy reactivity is off. The legacy path resets the prior unit and discounts, checks prerequisites and requests a fully contextual item lookup. Quantity edits deliberately preserve mapped prices. The document-wide mapping test inspects only the first item (E-CTL-TRADE-312–E-CTL-TRADE-320, E-CTL-TRADE-339–E-CTL-TRADE-343, E-CTL-TRADE-401).
3. Recompute discounts, currencies, price-list data, cross-item promotions, free items and tax maps using the event order in E-CTL-TRADE-300–E-CTL-TRADE-304, E-CTL-TRADE-332–E-CTL-TRADE-338 and E-CTL-TRADE-348–E-CTL-TRADE-361. A date-only rate refresh preserves fixed amounts. A currency switch can rescale them.
4. Date changes move manual due dates and refresh rates (E-CTL-TRADE-329–E-CTL-TRADE-331). Item removal adjusts mapped discounts and weight, and currency labels, columns and unit-price notices follow the document currency (E-CTL-TRADE-345–E-CTL-TRADE-347, E-CTL-TRADE-379). New local documents load default taxes (E-CTL-TRADE-311). Before saving, recalculate totals and conditionally confirm a posting date reset. The form can also create inspection and payment documents, update repeat references and apply putaway allocations (E-CTL-TRADE-308–E-CTL-TRADE-310, E-CTL-TRADE-321–E-CTL-TRADE-324, E-CTL-TRADE-362–E-CTL-TRADE-378).

### Prepare and check serial and batch bundles

1. On transfer receipts, copy the delivering bundle as a draft, keeping the in-transit package when there is no rejected stock and excluding rejected serials and batch quantity already received (E-CTL-TRADE-409–E-CTL-TRADE-410, E-CTL-TRADE-010).
2. At validation attach the bundles to the row, then normalize entry signs and compare bundle and row totals at row precision (E-CTL-TRADE-411–E-CTL-TRADE-412).
3. On a return, choose the rows that still need tracking, pick from the original's remaining serials and batches, and persist ordinary and rejected picks separately (E-CTL-TRADE-428–E-CTL-TRADE-431). Batch history expansion keeps the last quantity per batch (E-CTL-TRADE-427).
4. When packing sales bundles, exclude serials and batches already used and reject disabled or expired new batches (E-CTL-TRADE-437–E-CTL-TRADE-438).

### Guard and complete stock posting

1. Lock existing bins in name order before pre-save work (E-CTL-TRADE-397).
2. Apply closed-period rules, mark later stock closings outdated, apply the Standard Cost boundary and interlock with queued reposts (E-CTL-TRADE-419–E-CTL-TRADE-420).
3. Route inventory dimensions (E-CTL-TRADE-421). Test current negative stock against reservations, then future balances and reserved batches (E-CTL-TRADE-422–E-CTL-TRADE-424).
4. Write batch quantities after posting (E-CTL-TRADE-432) and refresh ordered and subcontract reservation balances in the bin (E-CTL-TRADE-417–E-CTL-TRADE-418).
5. Purchase and order-based sales documents run their submit and cancel work in a fixed order (E-CTL-TRADE-442–E-CTL-TRADE-444).
6. Reservation cancellation reads other deliveries, restores by tracking mode and removes excess (E-CTL-TRADE-433–E-CTL-TRADE-436). Then reservation status, bin and order reserved quantities, sales demand, pick locations and blanket commitments are refreshed (E-CTL-TRADE-439–E-CTL-TRADE-441, E-CTL-TRADE-445, E-CTL-TRADE-450).

### Price, tax and party services used by the forms

1. Selecting an item on the server computes price, inserts tax heads and free items, applies internal cost pricing and refreshes units and weight (E-CTL-TRADE-401, E-CTL-TRADE-446–E-CTL-TRADE-449).
2. A party change builds the request, applies the response, renders addresses and picks the tax category and template (E-CTL-TRADE-455–E-CTL-TRADE-458). The party account and due date are resolved separately (E-CTL-TRADE-463–E-CTL-TRADE-465).
3. A price request is authorized, the list currency and rate are determined, one Item Price is chosen, converted into the transaction currency and optionally written back (E-CTL-TRADE-477–E-CTL-TRADE-483). Mapped prices can be locked to the source row (E-CTL-TRADE-479). Cleanup of pricing rules resets only the recognized effects (E-CTL-TRADE-484).
4. Currency quotes come from stored records, then pegged ratios, then a cached or external provider (E-CTL-TRADE-466–E-CTL-TRADE-467).
5. Tax templates are validated and copied, the effective item tax template is resolved up the item group tree and its rate map built (E-CTL-TRADE-471–E-CTL-TRADE-474).
6. Advances: journal rows come first, then payment entries, and allocation walks them in order (E-CTL-TRADE-468–E-CTL-TRADE-470).
7. Other helpers: pending material request selection, bundle import unit conversion, batch listing, inspection creation, blanket order search, lost enquiry saving and valuation request authorization (E-CTL-TRADE-453–E-CTL-TRADE-454, E-CTL-TRADE-459–E-CTL-TRADE-462, E-CTL-TRADE-475–E-CTL-TRADE-476).

### Check budgets

1. With the current controller the whole document is checked, and with the legacy setting each submitted item row (E-CTL-TRADE-081).
2. Current check: match budgets by dimension and account, total ordered and requested commitments before and after actual expense, and compare individual then cumulative limits (E-CTL-TRADE-485–E-CTL-TRADE-487).
3. Legacy check: locate budgets for expense accounts and dimensions, apply annual and accumulated monthly thresholds including unfulfilled commitments (E-CTL-TRADE-488–E-CTL-TRADE-490).
4. Budgets with a Stop action are locked and version-stamped so competing decisions serialize (E-CTL-TRADE-491).


## Calculations

**Quantity and capacity.** The common purchase stock conversion rounds the signed product of quantity and unit factor at row stock precision for a movement. A source transfer can round the combined quantity once, while a billed rejection denominator adds separately rounded parts. An unbundled final return can take all remaining posted units even when the last converted fraction would round differently. For transit, a zero or unknown limit leaves the row quantity in use. The test for a real over-receipt compares cumulative raw units rounded once with delivered units (E-CTL-TRADE-041, E-CTL-TRADE-056, E-CTL-TRADE-061–E-CTL-TRADE-067).

**Cost and allocation.** Choose the amount in company currency. For a transfer multiply rounded stock units by the sales incoming rate and divide by the transaction factor. Add item valuation taxes and landed cost. Old subcontracting adds the sum of rounded consumed material amounts. Other flows add the invoice difference. Divide by valued stock units, using the rejected and accepted fallbacks in E-CTL-TRADE-037–E-CTL-TRADE-038. Rejected stock can have zero value, share row valuation or use the converted base net price (E-CTL-TRADE-040–E-CTL-TRADE-041, E-CTL-TRADE-392).

A deduction flips the sign of the discounted base tax. Separate net-total taxes, all-item charges, stock-only charges and already calculated item-wise shares. Allocate each proportional charge independently. Prefer base net amount weights and use chargeable quantities when their sum vanishes. Round each nonfinal share and put the remaining rounded balance on the last row having weight. The separate net-tax remainder uses the position implied by maximum item index. Capitalization discards ineligible shares where specified. Matching returned Actual charges use the fraction of the original carried units actually returned (E-CTL-TRADE-036, E-CTL-TRADE-039, E-CTL-TRADE-042–E-CTL-TRADE-048, E-CTL-TRADE-390–E-CTL-TRADE-391).

**Sales incentives and profit.** The commission basis sums eligible base net amounts. Multiply by the partner rate divided by 100. For each member round the allocation before multiplying by their own percentage to compute incentive. A nonempty team must total 100 at allocation precision. The browser and server differ on order and quotation profit. The browser first converts the sale price to company currency and rounds the result at gross profit precision. The server divides the entered price by unit factor and rounds profit at amount precision. Preserve the two paths until reconciled explicitly (E-CTL-TRADE-174–E-CTL-TRADE-180, E-CTL-TRADE-205, E-CTL-TRADE-290–E-CTL-TRADE-291, E-CTL-TRADE-364).

**Refunds.** Reduce original tender by cash change before negating payments. Start with cash on the change account, then any mode there, then another cash payment. Spread any remaining change across the other rows in original order. Round the net tender before translating it to company currency. A debit note instead negates both paid totals and removes its payment schedule (E-CTL-TRADE-127–E-CTL-TRADE-129).

**Completion and excess.** For each detail use the lesser absolute actual or absolute reference. Divide their sum by total absolute reference, multiply by 100 and round to six places. A zero denominator gives zero. Snap values of at least 99.999999 to 100. A keyword label counts values below 0.001 as no progress. Zero-value billing has a different path that rounds the quantity ratio to two places before percentage conversion. Strict limits tolerate 0.01 in absolute units. Percentage limits tolerate an additional 0.01 percentage points over allowance (E-CTL-TRADE-254–E-CTL-TRADE-265).

**Numbers and precision.** Server conversion turns missing or invalid input into zero and rounds only when a precision is given, by the configured method (E-CTL-TRADE-407, E-CTL-TRADE-415). The browser uses its own parser and rounding variants (E-CTL-TRADE-451–E-CTL-TRADE-452). Return rows count stock units as quantity times factor, except unlinked delivery rows, and the stored sales value is rounded only when stock unit editing is on (E-CTL-TRADE-506, E-CTL-TRADE-512–E-CTL-TRADE-515). Transit value is the converted quantity times the transit rate divided by the factor, unrounded (E-CTL-TRADE-507). Unit conversion searches the item, its template, then general conversions (E-CTL-TRADE-413).

**Landed cost.** Each row takes the sum of applicable submitted Landed Cost Item charges for its detail (E-CTL-TRADE-408).

**Stock valuation.** Standard Cost uses the dated standard rate. Otherwise tracked bundles, serials and batches take priority over the untracked queue (E-CTL-TRADE-398). Untracked Moving Average uses the ledger rate and FIFO or LIFO walks the queue (E-CTL-TRADE-399). Missing values fall back to the latest ledger rate and then item masters or a buying price (E-CTL-TRADE-400). Serial and batch receipts use bundle totals. Outward serials are priced from their receipts, with a legacy recovery (E-CTL-TRADE-492–E-CTL-TRADE-495). Batches are split between individual valuation and a pool (E-CTL-TRADE-496–E-CTL-TRADE-499). Return rows take their original cost under the conditions in E-CTL-TRADE-516–E-CTL-TRADE-517, and a batch is expired only after its expiry date (E-CTL-TRADE-519).

**Sales item price.** A blanket rate or list price, plus margin, less discount, rounded at rate precision (E-CTL-TRADE-446, E-CTL-TRADE-448). An Item Price is chosen by party, batch, unit and date, with packing increments, and converted by list and document rates (E-CTL-TRADE-478, E-CTL-TRADE-480–E-CTL-TRADE-482).

**Availability and demand.** Ordered and subcontract reserved bin figures, sales reserved demand, reservation status and pick delivery percentages are derived as in E-CTL-TRADE-417–E-CTL-TRADE-418, E-CTL-TRADE-439–E-CTL-TRADE-441 and E-CTL-TRADE-445.


## Ledger postings

The table reads from the perspective of an ordinary submission. Stock rows denote physical direction. A source-free receipt or target-free delivery has just its applicable side. A row's transaction price can differ from its stock value.

| Ledger and event | Debit or destination | Credit or origin | Signed basis | Cancellation and return | Rules |
|---|---|---|---|---|---|
| Stock, purchase transit | Receiving flow | Source warehouse | Negative capped source units, outgoing row rate subject to recalculation | Return puts units back after acceptance and rejection. Cancellation changes ordering and negates prepared quantities. | E-CTL-TRADE-063–E-CTL-TRADE-070, E-CTL-TRADE-072, E-CTL-TRADE-074, E-CTL-TRADE-076 |
| Stock, accepted purchase | Accepted warehouse | Supplier or transfer flow | Accepted units at valuation rate | Return uses outgoing return cost or zero with pooled serial valuation. Recalculate on return. | E-CTL-TRADE-061, E-CTL-TRADE-073, E-CTL-TRADE-138 |
| Stock, rejection | Rejected warehouse | Receipt flow | Converted rejection at the applicable rejected value | Return sets outgoing instead of incoming value. Cancellation flips movement. | E-CTL-TRADE-040, E-CTL-TRADE-075–E-CTL-TRADE-076 |
| Stock, supplied materials | Consumption against finished detail | Supplier warehouse | Negative rounded consumption | Return supplies incoming material rate. Cancellation reverses the movement. | E-CTL-TRADE-392–E-CTL-TRADE-393 |
| Stock, sale | Optional customer warehouse | Delivery warehouse | Source uses negative movement, target uses positive ledger-rounded units | A return may cap source restoration against prior shipments. Cancellation reverses signs and switches order. | E-CTL-TRADE-199–E-CTL-TRADE-202 |
| General, optional purchase expense | Purchase expense account | Purchase expense contra account | Rounded valuation times stock quantity less separately rounded landed cost, in base currency. Skip zero. | Preserve signed return basis. Cancellation swaps original debit and credit in each currency. | E-CTL-TRADE-033–E-CTL-TRADE-034, E-CTL-TRADE-394–E-CTL-TRADE-396 |

The ledger service uses the first stock row to determine cancellation, negates prepared quantities and can recover a missing directional rate. Zero movements do not create trade stock entries. The GL reversal service reads active rows under lock. Immutable accounting preserves active originals and books active offsets dated on cancellation. Ordinary reversal marks the affected records cancelled. Payment rows created by return mapping and browser payment requests are document data. The actual posting services are outside this controller package (E-CTL-TRADE-076, E-CTL-TRADE-127–E-CTL-TRADE-129, E-CTL-TRADE-309–E-CTL-TRADE-310, E-CTL-TRADE-396).

Submitted purchase documents can also be revalued without validation by a Landed Cost Voucher, a billing rate adjustment or a stock repost. These rewrite item valuation and, where applicable, stock ledger rates and later postings (E-CTL-TRADE-503–E-CTL-TRADE-504).


## Validations by document

| Document or operation | Conditions and refusal | Rules |
|---|---|---|
| Buying and selling | Terms must be active for the correct side. Enforced units must belong to the permitted item or compatible template. Recurrence end cannot precede start. | E-CTL-TRADE-380–E-CTL-TRADE-382 |
| Purchase order and receipt | Posting cannot precede a linked order. Schedule cannot precede transaction. Closed or cancelled links have specific return exceptions. Legacy supply needs the relevant warehouses. The buying-side bill of material test never fires (E-CTL-TRADE-053), so only a Purchase Order enforces bills of material, in its own validation outside this package. | E-CTL-TRADE-007, E-CTL-TRADE-052–E-CTL-TRADE-054, E-CTL-TRADE-077–E-CTL-TRADE-078, E-CTL-TRADE-089, E-CTL-TRADE-388 |
| Receipt and purchase invoice | A stock invoice cannot also reference a receipt. Reconcile acceptance and rejection at received precision, separate locations, require stock locations where applicable, enforce capacity and item validity. Restrict duplicates and valuation-only deductions. | E-CTL-TRADE-026–E-CTL-TRADE-031, E-CTL-TRADE-055–E-CTL-TRADE-060, E-CTL-TRADE-383–E-CTL-TRADE-387 |
| Asset returns and cancellation | Submitted assets can block the entire return. Detail-linked assets still needed after a partial return cannot exceed what remains. Resolve draft and submitted links separately on cancellation. | E-CTL-TRADE-028–E-CTL-TRADE-029, E-CTL-TRADE-086–E-CTL-TRADE-088 |
| Sales order and quotation | Test sales eligibility, duplicates, permitted discounts, purchase and stock cost floors and geographic list suitability. Debits, returns and internal transfers have different exemptions. | E-CTL-TRADE-167, E-CTL-TRADE-181–E-CTL-TRADE-184, E-CTL-TRADE-207–E-CTL-TRADE-210 |
| Delivery and customer billing | Check active holds, retained samples, customer location, pick identity, reservation warehouse and produced serial membership. Standalone serial returns must match an assigned customer. | E-CTL-TRADE-166–E-CTL-TRADE-168, E-CTL-TRADE-190–E-CTL-TRADE-192, E-CTL-TRADE-209–E-CTL-TRADE-213, E-CTL-TRADE-220 |
| Linked return | Require the appropriate original, party, timestamp, currency, permitted stock flag, negative evidence and sufficient row, component and location capacity. A missing unlinked item can be a warning. | E-CTL-TRADE-093–E-CTL-TRADE-115, E-CTL-TRADE-147–E-CTL-TRADE-155 |
| Linked progress | Sign checks scan children before joining targets. Only eligible targets undergo allowance checks. Warnings for permitted overflow can be shown in draft without refusing submission. | E-CTL-TRADE-249–E-CTL-TRADE-258 |
| Form-only actions | Check manufacturer parts, prerequisites for item lookup, service stop bounds, blanket selection, tracking, posting date confirmation, recurrence, putaway and schedule selection before proceeding. | E-CTL-TRADE-276, E-CTL-TRADE-310, E-CTL-TRADE-315, E-CTL-TRADE-323, E-CTL-TRADE-344, E-CTL-TRADE-362, E-CTL-TRADE-368, E-CTL-TRADE-372, E-CTL-TRADE-378 |
| Stock posting | Refuses entries behind a stock closing, breaches of the Standard Cost boundary, current or future negative stock, and reserved batch shortfalls. | E-CTL-TRADE-419–E-CTL-TRADE-420, E-CTL-TRADE-422–E-CTL-TRADE-424 |
| Serial and batch bundles | Return rows need available tracking. Bundle totals must match row quantities and new outward batches must be enabled and unexpired. | E-CTL-TRADE-147, E-CTL-TRADE-412, E-CTL-TRADE-438 |
| Budgets | A positive excess stops or warns according to the action. A company exception approver is only warned. | E-CTL-TRADE-487, E-CTL-TRADE-489 |
| Pricing, currency and party requests | Require supported document types, access to the document and parties, and a matching price list side. | E-CTL-TRADE-462–E-CTL-TRADE-463, E-CTL-TRADE-468, E-CTL-TRADE-477 |
| Server item selection | The parent field must be a child table. | E-CTL-TRADE-401 |
| Reserved delivery | Order rows expose the warehouses still holding reserved stock, earliest first. | E-CTL-TRADE-520 |

Two easily missed points. A submitted automatic asset or asset movement still blocks purchase cancellation despite forced deletion (E-CTL-TRADE-086–E-CTL-TRADE-087). The return party check compares customers only on Sales Invoice and Delivery Note, so a POS Invoice return compares the supplier field and does not test the customer (E-CTL-TRADE-097), and it also skips the price ceiling (E-CTL-TRADE-104).

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Buying Settings — `backflush_raw_materials_of_subcontract_based_on` | Supplies the load flag. A BOM basis prevents editing consumption on receipt and invoice forms. | E-CTL-TRADE-005, E-CTL-TRADE-269 |
| Buying Settings — `use_transaction_date_exchange_rate` | Enables replacing a mapped exchange rate when no receipt or invoice links intervene. | E-CTL-TRADE-023, E-CTL-TRADE-332 |
| Buying Settings — `set_valuation_rate_for_rejected_materials`, `bill_for_rejected_quantity_in_purchase_invoice` | Control rejected value, billing denominator and fallback charge weights. | E-CTL-TRADE-037, E-CTL-TRADE-040–E-CTL-TRADE-041, E-CTL-TRADE-047 |
| Buying Settings — `disable_last_purchase_rate` | Suppresses last price updates. | E-CTL-TRADE-389 |
| Buying Settings and Selling Settings — `allow_multiple_items`, `allow_negative_rates_for_items` | Each side controls its own duplicate and negative price checks. | E-CTL-TRADE-207–E-CTL-TRADE-208, E-CTL-TRADE-250, E-CTL-TRADE-385 |
| Selling Settings — `validate_selling_price`, `editable_bundle_item_rates` | Activate price floors and determine whether to check bundles at this stage. | E-CTL-TRADE-183–E-CTL-TRADE-184 |
| Selling Settings — `set_zero_rate_for_expired_batch` | Allows expired standalone returns to enter stock at zero. | E-CTL-TRADE-139, E-CTL-TRADE-194 |
| Stock Settings — `allow_to_make_quality_inspection_after_purchase_or_delivery` | Supplies the submitted inspection control. | E-CTL-TRADE-005, E-CTL-TRADE-163, E-CTL-TRADE-308 |
| Stock Settings — `allow_to_edit_stock_uom_qty_for_purchase`, `allow_to_edit_stock_uom_qty_for_sales` | Affect editability, converted precision and progress or return quantities. | E-CTL-TRADE-056, E-CTL-TRADE-091–E-CTL-TRADE-092, E-CTL-TRADE-110, E-CTL-TRADE-182, E-CTL-TRADE-299 |
| Stock Settings — `allow_uom_with_conversion_rate_defined_in_item` | Restricts row units to supported conversions. | E-CTL-TRADE-381 |
| Stock Settings — `allow_internal_transfer_at_arms_length_price` | Allows the price to differ from transfer cost. | E-CTL-TRADE-049, E-CTL-TRADE-198 |
| Stock Settings — `auto_create_serial_and_batch_bundle_for_outward`, `enable_stock_reservation` | Permit automatic tracking and enforce produced serial reservations respectively. | E-CTL-TRADE-212–E-CTL-TRADE-213, E-CTL-TRADE-225 |
| Stock Settings — `do_not_use_batchwise_valuation`, Item — `use_serial_no_wise_valuation`, Batch — `use_batchwise_valuation` | Determine when stock may be valued as a pool. | E-CTL-TRADE-398–E-CTL-TRADE-400 |
| Stock Settings or Item — `over_delivery_receipt_allowance`, Accounts Settings or Item — `over_billing_allowance` | A nonzero item allowance precedes the global percentage. Configuration can change the quantity fields. | E-CTL-TRADE-255 |
| Stock Settings — `role_allowed_to_over_deliver_receive`, Accounts Settings — `role_allowed_to_over_bill` | Replace eligible overflow errors with role warnings. | E-CTL-TRADE-256–E-CTL-TRADE-257 |
| Accounts Settings — `book_stock_expense_gl_entries`, `enable_immutable_ledger` | Enable the optional expense pair and select reversal method respectively. | E-CTL-TRADE-034, E-CTL-TRADE-396 |
| Accounts Settings — `use_legacy_budget_controller` | Selects submitted row expense checks or whole-document validation. | E-CTL-TRADE-081 |
| Accounts Settings — `fetch_valuation_rate_for_internal_transaction` | Enables asynchronous internal rate lookup. | E-CTL-TRADE-320 |
| Accounts Settings — `fetch_payment_schedule_in_payment_request`, `confirm_before_resetting_posting_date` | Offer installment selection and confirm date resets. | E-CTL-TRADE-310, E-CTL-TRADE-323 |
| Company — `default_buying_terms`, `default_selling_terms`, `default_letter_head`, `default_sales_contact` | Supply missing terms and company identity defaults. | E-CTL-TRADE-006, E-CTL-TRADE-163, E-CTL-TRADE-169, E-CTL-TRADE-286, E-CTL-TRADE-328 |
| Company — `default_warehouse_for_sales_return`, `default_in_transit_warehouse`, `sample_retention_warehouse` | Route returns, default internal locations and prohibit sample sales. | E-CTL-TRADE-125, E-CTL-TRADE-130, E-CTL-TRADE-134–E-CTL-TRADE-135, E-CTL-TRADE-211, E-CTL-TRADE-325 |
| Company — `default_income_account`, `purchase_expense_account`, `purchase_expense_contra_account`, `enable_provisional_accounting_for_non_stock_items` | Govern item account learning, expense fallbacks and receipt accounting. | E-CTL-TRADE-033, E-CTL-TRADE-224, E-CTL-TRADE-394 |
| Item — `auto_create_assets`, `is_grouped_asset`, `asset_naming_series`, `max_discount` | Determine asset creation, grouping and naming or maximum sale discount. | E-CTL-TRADE-082–E-CTL-TRADE-084, E-CTL-TRADE-181 |
| UOM — `must_be_whole_number`, Tax Withholding Category — `round_off_tax_amount` | Constrain quantity representation and withholding precision. | E-CTL-TRADE-092, E-CTL-TRADE-120, E-CTL-TRADE-304 |
| System and user defaults — `disable_rounded_total`, `editable_price_list_rate`, `use_serial_batch_fields`, `allow_stale` | Control total wording, price editing, direct tracking and exchange rate editing. | E-CTL-TRADE-035, E-CTL-TRADE-173, E-CTL-TRADE-266, E-CTL-TRADE-285, E-CTL-TRADE-299, E-CTL-TRADE-333 |
| Boot and form flags — `use_legacy_js_reactivity`, `disable_serial_no_and_batch_selector`, `sms_gateway_enabled`, `make_payment_via_journal_entry` | Select item lookup path, automatic tracking dialog, SMS action and payment mapper. | E-CTL-TRADE-313–E-CTL-TRADE-318, E-CTL-TRADE-366 |
| Stock Settings or Item — `allow_negative_stock` | Permits negative stock during valuation and posting. | E-CTL-TRADE-422 |
| Selling Settings — `dont_reserve_sales_order_qty_on_sales_return` | Returned units reduce sales demand in the bin. | E-CTL-TRADE-439 |
| Selling Settings — `blanket_order_allowance`, Buying Settings — `blanket_order_allowance` | Allowed excess over the blanket quantity for each side. | E-CTL-TRADE-372 |
| Stock Settings — `pick_serial_and_batch_based_on` | Outward selection order for return bundles. | E-CTL-TRADE-431 |
| Stock Reposting Settings — `do_not_fetch_incoming_rate_from_serial_no` | Suppresses serial master rates during reposting. | E-CTL-TRADE-495 |
| Accounts Settings — `add_taxes_from_item_tax_template` | Inserts missing tax heads from item templates. | E-CTL-TRADE-447, E-CTL-TRADE-474 |
| Accounts Settings — `determine_address_tax_category_from` | Chooses the address that overrides the tax category. | E-CTL-TRADE-457 |
| Accounts Settings — `allow_stale`, `stale_days`, `allow_pegged_currencies_exchange_rates`, Currency Exchange Settings — `disabled` | Control quote age, pegging and external lookup. | E-CTL-TRADE-466–E-CTL-TRADE-467 |
| Accounts Settings — `only_include_allocated_payments` | Limits advances to those linked to orders. | E-CTL-TRADE-469–E-CTL-TRADE-470 |
| Buying Settings — `maintain_same_rate`, Selling Settings — `maintain_same_sales_rate` | Lock mapped prices to source rows. | E-CTL-TRADE-479 |
| Stock Settings — `auto_insert_price_list_rate_if_missing`, `update_existing_price_list_rate`, `update_price_list_based_on` | Write item prices back and choose the rate written. | E-CTL-TRADE-483 |
| Company — `exception_budget_approver_role` | Holders are warned instead of stopped. | E-CTL-TRADE-487 |
| User default — `enable_serial_and_batch_no_for_item` | Zero or unset hides tracking fields. | E-CTL-TRADE-500 |
| Tax row — `allocate_by_item_wise_tax` | Shares previous-row valuation charges by item-wise tax. | E-CTL-TRADE-039, E-CTL-TRADE-511 |
| System Settings — `rounding_method`, `float_precision`, `currency_precision` | Set rounding method and missing precision. | E-CTL-TRADE-407, E-CTL-TRADE-415, E-CTL-TRADE-451–E-CTL-TRADE-452 |
| Site — `bin_lock_wait_timeout`, `currency_exchange_request_timeout` | Replace lock and provider timeouts. | E-CTL-TRADE-397, E-CTL-TRADE-467 |

## Scheduled and background work

There is no package scheduler or queue producer in the checked wiring. A background Repost Item Valuation can recalculate and write purchase valuation rates, and reposting recreates sales stock entries as a cancellation then a submission (E-CTL-TRADE-200, E-CTL-TRADE-503–E-CTL-TRADE-504). Queued and Failed are recognized POS closing states (E-CTL-TRADE-245). The browser updates Auto Repeat links on request and calculates recurring dates (E-CTL-TRADE-275, E-CTL-TRADE-295, E-CTL-TRADE-362–E-CTL-TRADE-363). These handlers do not themselves create the next occurrence. The serial-entry delay and asynchronous tax and price requests run in the browser (E-CTL-TRADE-320–E-CTL-TRADE-321, E-CTL-TRADE-360).

## Callable methods

The four exposed methods below are the package's whitelisted methods. The first three live in `erpnext.controllers.sales_and_purchase_return`. The fourth is a document method in `erpnext.controllers.selling_controller`.

| Method | Purpose | Rules |
|---|---|---|
| `get_payment_data` | Resolve the parent from a payment row. For an authorized sales or POS invoice return mode and amount. No payment parent yields an empty list. | E-CTL-TRADE-156 |
| `get_invoice_item_returned_qty` | Authorize the specified invoice and return the supplied customer's detail aggregate only for submitted originals. | E-CTL-TRADE-119, E-CTL-TRADE-157–E-CTL-TRADE-158 |
| `is_invoice_returnable` | Authorize first. Exclude drafts and returns, then test whether any original quantity differs from its returned sum. This test does not explicitly reject cancellation. | E-CTL-TRADE-157, E-CTL-TRADE-159 |
| `SellingController.process_item_selection` | Select by child table and index, optionally reset item fields, process fetched values and update eligible gross profit. | E-CTL-TRADE-204–E-CTL-TRADE-205, E-CTL-TRADE-401 |

The server item selection method also reaches the pricing, tax and unit services in E-CTL-TRADE-446–E-CTL-TRADE-449. The form services in E-CTL-TRADE-453–E-CTL-TRADE-483 are request handlers that the browser scripts call; several of them live outside this package, and their rules give the authorization each applies.

Useful internal integration points include `make_return_doc` (E-CTL-TRADE-122–E-CTL-TRADE-137), `validate_return` (E-CTL-TRADE-093–E-CTL-TRADE-115), `get_rate_for_return` (E-CTL-TRADE-138–E-CTL-TRADE-143, E-CTL-TRADE-518), the controllers' `update_stock_ledger` methods (E-CTL-TRADE-072–E-CTL-TRADE-076, E-CTL-TRADE-200–E-CTL-TRADE-202), and `StatusUpdater.update_prevdoc_status` (E-CTL-TRADE-248–E-CTL-TRADE-265). Calling a helper alone does not imply that every document event ran first.

## India-specific behaviour

The seven core files do not themselves branch on India, and the purchase valuation extension is empty by default (E-CTL-TRADE-038, E-CTL-TRADE-508). The India Compliance application replaces that extension. For an Indian registered company, outside opening entries, ineligible CGST, SGST, IGST and cess amounts on a row are added to the valuation rate of stock items under perpetual inventory and of fixed asset rows. The amount per unit is the sum of absolute taxes divided by stock units, negated on returns and not rounded (E-CTL-TRADE-501). The same application recomputes valuation before save and before submit on receipts and purchase invoices, starting from fresh row amounts so the tax is not added twice (E-CTL-TRADE-502). The return mapper carries withholding fields, including `apply_tds`, and the browser previews withholding (E-CTL-TRADE-126, E-CTL-TRADE-133, E-CTL-TRADE-135, E-CTL-TRADE-304). These operations do not establish a country-specific tax formula.

## Porting notes

- Preserve the distinction between a loaded old document, current draft data and direct database updates. Asset creation bypasses ordinary validation. Some tracking updates explicitly bypass permissions. Do not widen those exceptions to the invoice query endpoints (E-CTL-TRADE-014–E-CTL-TRADE-017, E-CTL-TRADE-085, E-CTL-TRADE-156–E-CTL-TRADE-159).
- Use an atomic boundary for prior-document updates and later refusals. The stock controller locks existing bins by ascending name before applicable submission and cancellation. Missing bins receive no such lock. The MariaDB timeout can be configured. The aggregate queries for prior returns, reservations and asset counts do not themselves lock every contributing record (E-CTL-TRADE-029, E-CTL-TRADE-095, E-CTL-TRADE-215, E-CTL-TRADE-248, E-CTL-TRADE-260, E-CTL-TRADE-397).
- Preserve ordering of tax rows, stock movements, reservation consumption and cancellation. Shared pick lists and repeated links need deterministic handling. Historical invoice and return lookups, per-row cached item reads and repeated parent updates are hot paths. Bundle handling and tax refresh already batch some lookups (E-CTL-TRADE-011, E-CTL-TRADE-044–E-CTL-TRADE-046, E-CTL-TRADE-150–E-CTL-TRADE-154, E-CTL-TRADE-215–E-CTL-TRADE-230, E-CTL-TRADE-264, E-CTL-TRADE-360).
- Reproduce the database precision of each field. Keep raw and stored quantities distinct. Preserve the floor after six-place noise reduction, commercial rate matching at nine places, and the strict reservation tolerance after nine-place rounding (E-CTL-TRADE-095, E-CTL-TRADE-111, E-CTL-TRADE-217, E-CTL-TRADE-229). Status expressions use restricted access to the document, dates and selected lookups. Configuration supplies SQL expressions and must be trusted (E-CTL-TRADE-234, E-CTL-TRADE-259–E-CTL-TRADE-260).
- Keep browser request sequencing explicit. The partner and salesperson handlers ignore stale responses. Unit changes check both item and unit. Internal valuation and tax map requests track request identity. The common selector accepts callback parameters that its implementation does not forward (E-CTL-TRADE-288, E-CTL-TRADE-291, E-CTL-TRADE-318, E-CTL-TRADE-320, E-CTL-TRADE-339, E-CTL-TRADE-360, E-CTL-TRADE-377).
- Preserve observed edge cases for compatibility review. Rejected-history selection filters for positive rejection but reads ordinary bundle IDs. POS rate lookup and POS mapping use different detail identifiers. Purchase order billing above 100 can miss the completion test. The common browser list-price condition uses a comma expression. These cases merit dedicated regression fixtures (E-CTL-TRADE-135, E-CTL-TRADE-138, E-CTL-TRADE-145–E-CTL-TRADE-146, E-CTL-TRADE-240, E-CTL-TRADE-319).
- Asset metadata helpers count draft and submitted assets and can exclude one named asset (E-CTL-TRADE-509). Expense account fallbacks replace both accounts based only on the expense account (E-CTL-TRADE-033). Return price and tracking maps are collected without converting received or rejected quantities (E-CTL-TRADE-514–E-CTL-TRADE-515).
- Field copying and hook order in the return mapper affect which values survive (E-CTL-TRADE-425).
- Budget serialization, batch quantity writes and several valuation reads use row locks, while others, such as the PostgreSQL fallback rate read, do not (E-CTL-TRADE-432, E-CTL-TRADE-491, E-CTL-TRADE-497, E-CTL-TRADE-499).
- Browser and server rounding differ, as does the parsing of blank input (E-CTL-TRADE-407, E-CTL-TRADE-451–E-CTL-TRADE-452).

## Open questions

1. Which further serial and batch restrictions does the inherited assignment service enforce after purchase valuation and package synchronization? The package-specific gates and ordering are covered in E-CTL-TRADE-003 and E-CTL-TRADE-008–E-CTL-TRADE-017.
2. Which limits and override policies do the external budget controllers apply after the selection and date handling in E-CTL-TRADE-081?
3. How do the specialized serial and batch valuation providers price mixed historical lots after the selection logic in E-CTL-TRADE-398? The untracked queue and missing-price alternatives are covered in E-CTL-TRADE-399–E-CTL-TRADE-400.
4. On a rejection-only return, does a later step replace the accepted-side serial numbers with the rejected ones (E-CTL-TRADE-132)?
5. No caller was found for the helpers in E-CTL-TRADE-172, E-CTL-TRADE-188 and E-CTL-TRADE-189, and no form reaches the base coupon handler (E-CTL-TRADE-374) or obviously declares a `campaign` field (E-CTL-TRADE-288).
6. What does bundle validation do when a copied pick bundle has no entries left (E-CTL-TRADE-221)?
7. The payment terms startup trigger tests a form-level `docstatus` that was not found to be assigned, so it may never fire (E-CTL-TRADE-306).
8. Does a deployed system supply a row-level price list field (E-CTL-TRADE-449)? Is the orientation of the direct-peg exchange branches intended (E-CTL-TRADE-467)?
9. The bill of material check on buying rows compares a row with item names and never fires; whether this is intended cannot be told from the code (E-CTL-TRADE-053).
