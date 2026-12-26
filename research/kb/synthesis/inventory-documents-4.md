---
title: "Stock documents (part 4)"
description: "Worked calculations, settings, architecture notes, India, research, open items and traceability."
sidebar:
  order: 33
---

## 5. Calculations in full

Each example follows the named rules. Amounts are in company currency.

### 5.1 Rounding methods

At 2 decimals, the value 2.345: legacy banker's rounds up to 2.35 (an exact half goes upward when precision is not zero), modern banker's gives 2.34 (nearest even), commercial gives 2.35. At 0 decimals, 2.5 gives 2 under legacy banker's and 3 under commercial. Legacy banker's is the default. (E-STK-ENTRY-001, E-STK-RCPT-DLV-396, E-STK-RCPT-DLV-397, E-STK-RCPT-DLV-398)

### 5.2 Valuation rate of receipt lines

Line A: 10 boxes, factor 12, base net 12,000. Line B: 100 units, base net 8,000. A 5% valuation tax on net total and 1,000 of landed cost allocated by amount.
1. Tax per line: A = 5% of 12,000 = 600. B is the last line and takes the remainder of the pool: 1,000 - 600 = 400. (E-STK-RCPT-DLV-421)
2. Landed cost by amount: A = 600, B = 400. (E-STK-RCPT-DLV-118)
3. A rate = (12,000 + 600 + 600) / 120 = 110. B rate = (8,000 + 400 + 400) / 100 = 88. (E-STK-RCPT-DLV-424)

### 5.3 Landed cost rounding residual

Charges 100 over three lines of equal basis. Charge per basis unit is 100 / 3; each share rounds to 33.33, total 99.99. The residual 0.01 has the sign of the charge, so it goes wholly to the last eligible line: 33.33, 33.33, 33.34. (E-STK-RCPT-DLV-118, E-STK-RCPT-DLV-137)

### 5.4 Output cost of a manufacture

Consumed cost 10,000. One by-product with its own cost 500. One by-product linked to a BOM line with 10% allocation, 50 units. Finished good 100 units.
1. Deducted outputs: 500. (E-STK-ENTRY-102)
2. Linked by-product: eligible cost 9,500; rate = 9,500 x 10% / 50 = 19; amount 950. (E-STK-ENTRY-090)
3. Residual 9,500; rate 9,500 / 100 = 95. (E-STK-ENTRY-100)
4. Finished percentage 100 - 10 = 90; finished rate 95 x 90% = 85.50; amount 8,550. (E-STK-ENTRY-099, E-STK-ENTRY-089)
Check: 500 + 950 + 8,550 = 10,000.

### 5.5 Cumulative disassembly

A source entry made 10 units using 25 whole units of a component (factor 1). Disassemble 3, then 3 more. First: share 0.3, floor(round(7.5)) = 7 at stock precision, so 7. Second: share 0.6, 15 less 7 already moved = 8. Total 15, which is 60% of 25. (E-STK-ENTRY-068, E-STK-ENTRY-069)

### 5.6 Putaway with whole boxes

Demand 10 boxes of 12 (120 units). Rule 1 (priority 1) has 50 free, rule 2 has 200 free.
1. Rule 1: min(120, 50) / 12 = 4.17, floored to 4 boxes = 48 units.
2. Rule 2: min(72, 200) / 12 = 6 boxes = 72 units.
The 48 + 72 = 120 check passes. Rejected quantity, if any, stays on the first line. (E-STK-PLAN-012, E-STK-PLAN-013)

### 5.7 Picking with whole boxes

Demand 30 units, factor 12. Location A holds 20, B holds 100.
1. A: 20 / 12 floors to 1 box (12 units); 8 units return to the list.
2. B: min(18, 100) / 12 floors to 1 box (12 units); 6 units still needed.
3. The next location offers less than one box and is dropped. The pick is 24 units; 6 stay unallocated. (E-STK-PLAN-118)

### 5.8 Over-delivery and over-billing

Order 100 units, allowance 5%. A cumulative delivery of 105.02 exceeds the allowance by 0.02 points and is refused; 105.01 exceeds it by 0.01 and passes, subject to floating-point representation. (E-STK-RCPT-DLV-1034)
Receipt line amount 1,000 billed 1,060: round(1,060 / 1,000 x 100 - 100, 2) = 6.00, above 5, refused without the over-bill role. (E-STK-RCPT-DLV-338)

### 5.9 Request and transit percentages

Request lines of 10 and 30, ordered 12 and 15: capped values 10 and 15, so 25 / 40 = 62.5%. (E-STK-PLAN-047)
Transit dispatch lines of 100 and 50, received 100 and 20: 120 / 150 = 80%. (E-STK-ENTRY-223)

### 5.10 Reconciliation difference

Current 10 at 52.00 (520), counted 8 at 55.00 (440). Quantity difference -2, amount difference -80. The account entry moves 80 from inventory to the difference account. (E-STK-PLAN-196, E-STK-PLAN-376)

### 5.11 Subcontract order cost and process loss

Line 10 units. BOM for 1 unit: materials 2 x 30 and 1 x 15, so material cost per unit 75. Service base amount 200 gives 20 per unit. Additional cost 5 per unit. Rate = 75 + 20 + 5 = 100; amount 1,000. (E-SUBCON-165, E-SUBCON-166, E-SUBCON-167)
Whole-unit loss at 3%: first receipt 50 gives round(1.5) = 2 under legacy banker's at zero precision (nearest even); the next 50 gives round(3.0) - round(1.5) = 1. Total loss 3. (E-SUBCON-189)

## 6. Settings

| Setting | Values and default | Effect |
|---|---|---|
| Rounding method (system) | legacy banker's (default), banker's, commercial | all rounding (E-STK-ENTRY-001, E-STK-RCPT-DLV-395) |
| Perpetual inventory (company) | on (default) / off | posting of stock accounts (E-STK-ENTRY-045, E-STK-ENTRY-064, E-STK-RCPT-DLV-405) |
| Item-wise inventory accounts (company) | off (default) | account per item instead of warehouse (E-STK-PLAN-377) |
| Provisional accounting for non-stock items | off (default) | provision entries for services (E-STK-RCPT-DLV-283) |
| Book stock expense entries | off (default) | extra expense pair (E-STK-ENTRY-143, E-STK-RCPT-DLV-305) |
| Allow negative stock; negative batch stock | off (default) | permits deficits (E-STK-ENTRY-079, E-STK-PLAN-394) |
| Stock frozen up to, frozen days, override role | dates and role | back-date lock (E-STK-ENTRY-417) |
| Use serial and batch fields | on (default) | entry style for tracking (E-STK-ENTRY-138) |
| Auto create outward tracking package | on (default) | picks tracking automatically (E-STK-ENTRY-117) |
| Batch-wise valuation off; serial-wise valuation (item) | off / on by default | batch and serial rating (E-STK-ENTRY-096) |
| Enable stock reservation | off (default) | reservations and related actions (E-STK-PLAN-220, E-STK-PLAN-279) |
| Allow partial reservation | on / off | cut or refuse short reservations (E-STK-PLAN-234, E-STK-PLAN-283) |
| Auto reserve for sales order on purchase | on / off | reserve from receipts (E-STK-PLAN-459) |
| Picking order | FIFO, LIFO, expiry | batch and serial selection (E-STK-PLAN-126, E-STK-PLAN-457) |
| Over-picking allowance | percent | pick ceiling (E-STK-PLAN-100) |
| Over delivery or receipt allowance; item override; override role | percent | over-delivery refusal (E-STK-RCPT-DLV-1034, E-STK-PLAN-415) |
| Over billing allowance; role | percent | over-billing refusal (E-STK-RCPT-DLV-338) |
| Negative rates for items | on / off | negative rate check (E-STK-RCPT-DLV-1034) |
| Keep same rate; action; override role | on / off; Stop (default) or Warn | rate agreement (E-STK-RCPT-DLV-284, E-STK-RCPT-DLV-948) |
| Order required (purchase, sales) | yes / no | receipts and deliveries need an order (E-STK-RCPT-DLV-285, E-STK-RCPT-DLV-187) |
| Repeat items allowed | off (default) | duplicate lines (E-STK-RCPT-DLV-1004, E-STK-PLAN-028) |
| Bill for rejected quantity | on (default) | rejects in billing (E-STK-RCPT-DLV-331) |
| Value rejected materials | off (default) | cost on rejects (E-STK-RCPT-DLV-418) |
| Landed cost from invoice rate | off (default) | quantity billing mode and repricing (E-STK-RCPT-DLV-336) |
| Inspection not submitted; rejected | Stop (default) or Warn | submission gate (E-STK-RCPT-DLV-427, E-STK-RCPT-DLV-428) |
| Inspection after purchase or delivery | off (default) | late inspection (E-STK-RCPT-DLV-425) |
| Sample retention warehouse | warehouse | retention transfer (E-STK-ENTRY-326) |
| Item-based reposting | on (default) | repost granularity (E-STK-RCPT-DLV-408, E-STK-PLAN-217) |
| Backflush basis (production) | BOM (default) or transferred | consumption lines (E-STK-ENTRY-175) |
| Consumption recorded separately; cost from consumption entries | off (default) | consumption flow and cost (E-STK-ENTRY-021, E-STK-ENTRY-094) |
| Component check against BOM | off (default) | quantity check (E-STK-ENTRY-080) |
| Over-production percentage; transfer extra percentage | percent | production ceilings (E-STK-ENTRY-055, E-STK-ENTRY-083) |
| Job card excess transfer | off (default) | skip card ceiling (E-STK-ENTRY-032, E-STK-PLAN-038) |
| Corrective cost in finished valuation | off (default) | adds corrective cost (E-STK-ENTRY-154, E-SUBCON-247) |
| Sub-assembly cost and by-products from nested BOMs | off (default) | nested costing (E-STK-ENTRY-194) |
| Make serial and batch from work order | off (default) | output identifiers (E-STK-ENTRY-018) |
| Alternative items (order and item) | both needed | substitution (E-STK-ENTRY-013) |
| Validate material transfer warehouses | off (default) | warehouse check (E-STK-ENTRY-084) |
| Request quantity allowance | percent | fulfilment ceiling (E-STK-PLAN-045, E-STK-PLAN-046) |
| Units with item conversion only | off (default) | unit restriction (E-STK-PLAN-418) |
| Edit stock quantity (stock, sales, purchase) | off (default) | rounding of stock quantity (E-STK-ENTRY-300, E-STK-PLAN-417) |
| Legacy budget controller | on / off | request budget check (E-STK-PLAN-382) |
| Immutable ledger | on / off | blocks deletion (E-STK-PLAN-439) |
| Automatic bundle item rates | off (default) | bundle price from parts (E-STK-RCPT-DLV-144) |
| Subcontract consumption basis; transfer allowance | BOM (default) or transfer; percent | material ceilings (E-STK-ENTRY-122, E-SUBCON-270) |
| Deliver overproduced quantity; deliver by-products | off (default) | inward delivery (E-SUBCON-145, E-SUBCON-146) |
| Auto create service receipt | on / off | purchase receipt from subcontract receipt (E-SUBCON-281) |
| Lock wait for stock balances | seconds, 600 | posting contention (E-STK-PLAN-407) |

## 7. Architecture-neutral requirements

- Ordering: the submit and cancel step orders in STK-R-050, STK-R-051, STK-R-152 and STK-R-162 must be kept, because later steps read the results of earlier ones. (E-STK-ENTRY-027, E-STK-ENTRY-028, E-STK-RCPT-DLV-197, E-STK-RCPT-DLV-289)
- Atomicity: a submit or cancel must apply completely or not at all. Several checks run after writes and rely on rollback. (E-STK-ENTRY-027, E-STK-PLAN-072, E-SUBCON-204)
- Idempotency and partial processing: cumulative figures (disassembly shares, by-product quantities, process loss) must be computed from totals so that split processing adds up exactly. (E-STK-ENTRY-069, E-SUBCON-234, E-SUBCON-189)
- Concurrency: lock stock balances in a fixed order before posting; lock job card, work order and sales orders while checking ceilings. The capacity check and packing overlap check take no lock. (E-STK-PLAN-407, E-STK-PLAN-038, E-STK-PLAN-039, E-STK-PLAN-096, E-STK-PLAN-019, E-STK-RCPT-DLV-095)
- Large jobs: reconciliations over 100 rows run in the background with the document locked. (E-STK-PLAN-201, E-STK-PLAN-202)
- Back-dating and reposting: changes before existing movements must queue revaluation of the affected items and warehouses, and accounting must follow the revalued ledger. (E-STK-RCPT-DLV-408, E-STK-RCPT-DLV-936, E-STK-PLAN-217, E-STK-PLAN-198)
- Audit trail: cancellation writes reversal entries and marks originals cancelled, never edits quantities away; status changes are commented; packages are kept and marked cancelled. (E-STK-PLAN-190, E-STK-PLAN-411, E-STK-PLAN-391)

## 8. India

The five packages contain very little that is specific to India.
- [India] A helper offers an excise journal entry when the system country is India. It does not post anything. (E-STK-ENTRY-333)
- [India] Receipt accounting has a regional step that the India Compliance application replaces, for ineligible input tax credit. The behaviour is specified outside this page. (E-STK-RCPT-DLV-292, E-STK-RCPT-DLV-368)

Real-world practice from research [India]:
- Accounting standards allow standard cost or retail methods only when results approximate cost, and require a common cost formula for similar items (claim 15-125, claim 15-127, claim 15-128, claim 15-129).
- Job work is reported in ITC-04 tables covering returns from the same worker, another worker and supply from the worker's premises, with losses and wastes (claim 15-147, claim 15-148, claim 15-149).
- Expired goods have several routes: a bill of supply for composition returners, a commercial document for unregistered returners, a delivery challan with a manufacturer credit note, and ITC reversal when goods are destroyed (claim 15-142, claim 15-143, claim 15-218, claim 15-219, claim 15-144, claim 15-277).
- Food labels carry batch or lot numbers and dates; further non-retail labelling rules start on 1 July 2027 (claim 15-137, claim 15-138, claim 15-306, claim 15-308).
- Restricted medicines need prescriptions, restricted storage and retained copies (claim 15-246, claim 15-268, claim 15-272).

Product gaps: none of the rules in these packages covers e-way bills, ITC-04 data, the expired-goods return routes, food label fields or schedule drug controls. A user report asks for e-way bill generation on internal stock transfers (claim 15-296). Whether other packages cover these was not checked for this page.

## 9. What competing products do and user pain points

- ERPNext offers reservation as a dedicated record, automatic reservation from orders, two-stage transfer through a transit warehouse and separate accepted and rejected warehouses (claim 15-012, claim 15-013, claim 15-006, claim 15-018).
- ERPNext shares extra receipt cost by basic amount and supports freight, duty and insurance as landed charges (claim 15-007, claim 15-016).
- Returns keep a reference to the original, use negative quantities and the receipt rate (claim 15-234, claim 15-236).
- Picking by expiry is offered by ERPNext and Odoo (claim 15-015, claim 15-115).
- TallyPrime moves stock between godowns with a stock journal and supports job work both ways, including closing incomplete jobs (claim 15-036, claim 15-040, claim 15-233, claim 15-039).
- Odoo pairs a central delivery with a shop receipt and shows stock in transit (claim 15-243, claim 15-244).
- BUSY transfer reports can omit movements when voucher series are tagged wrongly (claim 15-156).
- Pain points: a count that ignores inventory dimensions reported false negative stock (claim 15-171); late price differences and zero-rate receipts distort cost (claim 15-198, claim 15-199); a user reported balances updating hours after the ledger entry (claim 15-291).

## 10. Do not copy without a decision

Each row states what the current behaviour does. Decide before reproducing it.

| Behaviour and why it is doubtful | Rules |
|---|---|
| Disassembly tracking from a source entry replaces selections already typed on a line, unlike the no-source path. | (E-STK-ENTRY-022, E-STK-ENTRY-025) |
| Loss check compares the sum of two rounded figures without rounding again, so float error can refuse a correct entry. | (E-STK-ENTRY-043) |
| The "other entries" production ceiling appears to refuse only when exactly one prior entry exists (adjacent placeholders), includes drafts and ignores the current quantity. | (E-STK-ENTRY-074) |
| Cleanup of linked draft receipts applies to a purpose that is no longer accepted. | (E-STK-ENTRY-035) |
| The job card output mismatch message reads a misspelled field; one finished-warehouse message uses a missing argument. | (E-STK-ENTRY-031, E-STK-ENTRY-373) |
| The outgoing line for a transit receipt is looked up by line id only, without checking it belongs to the named dispatch; pick and card line checks are similarly partial. | (E-STK-ENTRY-050, E-STK-ENTRY-213) |
| Source-entry checks for disassembly do not test that the source is submitted, cancelled or a Manufacture. | (E-STK-ENTRY-065, E-STK-ENTRY-445) |
| Disassembly compares each line with the whole expected quantity of its key, so two lines on one source line both pass. | (E-STK-ENTRY-071) |
| Availability refresh check can only fire on submitted documents and may include the entry's own movement. | (E-STK-ENTRY-079) |
| Automatic re-picking of a wrong-sized package ignores the posting instant and skips the shortage check; a failed pick keeps the wrong package. | (E-STK-ENTRY-116) |
| Over-dispatch control: substitutes accepted without original item are totalled separately; returns are not subtracted for purchase orders. | (E-STK-ENTRY-123) |
| On the legacy purchase order route the consumed-material cancellation check finds nothing, and reserved-for-subcontract quantities read the wrong order tables. | (E-STK-ENTRY-220, E-STK-ENTRY-453, E-STK-ENTRY-457) |
| Pool of earlier-operation output ignores expiry, other orders' consumption and direct batch fields. | (E-STK-ENTRY-259) |
| Batch-only sample retention can return a negative allowance; returned value is not rounded. | (E-STK-ENTRY-250) |
| Fallback valuation lookups use different exclusion rules (own records included in one path). | (E-STK-ENTRY-095, E-STK-ENTRY-097) |
| Zero operation capacity, zero quantity divisors and zero percentages are unguarded in cost and inward roll-ups. | (E-STK-ENTRY-179, E-STK-ENTRY-207, E-STK-ENTRY-320, E-STK-ENTRY-392) |
| Secondary rows of the root BOM are omitted on the nested route. | (E-STK-ENTRY-452) |
| Bill percentage is re-applied to a finished line of other purposes on every recalculation. | (E-STK-ENTRY-089) |
| Card production takes the whole unconsumed material remainder whatever quantity is made, and always uses the company adjustment account and cost center for materials. | (E-STK-ENTRY-275, E-STK-ENTRY-460) |
| Resizing and picking behaviour that depends on unordered database results (order-wide grouping of mixed units, dimension and warehouse order). | (E-STK-ENTRY-173, E-STK-ENTRY-158, E-STK-ENTRY-245) |
| Saving a job card inspection overwrites the job card link without checking it | (E-STK-RCPT-DLV-042) |
| A numeric template row without limits is accepted and evaluated | (E-STK-RCPT-DLV-024) |
| Readings are re-parsed with the saving user's number format, so the same text can mean different values | (E-STK-RCPT-DLV-055, E-STK-RCPT-DLV-1055) |
| The shipment form rounds goods value | (E-STK-RCPT-DLV-022) |
| A dispatch is marked notified whether or not a message was sent | (E-STK-RCPT-DLV-088) |
| A missing exchange rate is replaced by 1 | (E-STK-RCPT-DLV-114) |
| Manual landed cost distribution leaves a residual that is not stored | (E-STK-RCPT-DLV-120) |
| Packing case overlap checks only submitted slips and takes no lock | (E-STK-RCPT-DLV-095) |
| The vendor invoice claim check does not test eligibility | (E-STK-RCPT-DLV-127) |
| Trip checks are not repeated after submission | (E-STK-RCPT-DLV-063) |
| Over-delivery is checked after progress has been written | (E-STK-RCPT-DLV-1034) |
| Putaway on receipts does not exclude the source warehouse and drops unplaced quantity from saved lines | (E-STK-RCPT-DLV-276, E-STK-RCPT-DLV-277) |
| Redistribution of order-billed amount can exceed the line amount | (E-STK-RCPT-DLV-328) |
| The order-billed pool used for invoice differences is not reduced by other receipts | (E-STK-RCPT-DLV-344) |
| A wholly rejected line gets no landed cost, expense or residual postings | (E-STK-RCPT-DLV-310) |
| Provisional reversal ignores unit conversion | (E-STK-RCPT-DLV-370) |
| Bulk created drafts skip validation and mandatory checks | (E-STK-RCPT-DLV-1049) |
| Quantity-based billing percentage never refuses over-billing | (E-STK-RCPT-DLV-336) |
| Asset purchase value is rewritten on every ledger rebuild | (E-STK-RCPT-DLV-316) |
| The capitalised tax remainder goes to the last line even when it does not qualify | (E-STK-RCPT-DLV-421) |
| Valuation has no guard for a zero denominator | (E-STK-RCPT-DLV-424) |
| A warehouse used as rejected warehouse on any line is excluded from rate recalculation for all lines | (E-STK-RCPT-DLV-325) |
| Capacity checks use today's balance, not the posting date, and take no lock | (E-STK-PLAN-019, E-STK-PLAN-006) |
| Allocation drops unplaced quantity from the replaced table, leaving a draft with less quantity | (E-STK-PLAN-012, E-STK-PLAN-014) |
| Holds of a priority warehouse list ignore the list order | (E-STK-PLAN-120) |
| Availability check of a pick does not add rows drawing on the same stock and ignores reservations for unbatched stock | (E-STK-PLAN-081) |
| Restoring a submitted pick list that becomes empty does not work | (E-STK-PLAN-103) |
| The fully picked order test uses equality on a cached percentage | (E-STK-PLAN-080) |
| Allocated rows are not rechecked for stock or expiry in the same save | (E-STK-PLAN-080) |
| Batch candidates of items with serials are overwritten by serial counts; batch order is lost across warehouses | (E-STK-PLAN-124, E-STK-PLAN-126) |
| A missing BOM error is raised after other work orders were saved without validation | (E-STK-PLAN-072) |
| A work order selection above the maximum is left stored in the header | (E-STK-PLAN-310) |
| A reconciliation completeness test for standard cost uses present stock for back-dated documents | (E-STK-PLAN-164) |
| A removed or reordered tracking selection is ignored when rebuilding the current package | (E-STK-PLAN-169) |
| Reconciliation reservation check matches items and warehouses independently | (E-STK-PLAN-182, E-STK-PLAN-251) |
| Reservation is cancelled for Closed receipt-sourced entries without checking the source type | (E-STK-PLAN-224) |
| Transfer of a reservation sets status directly and can leave Reserved for a partly used source | (E-STK-PLAN-275) |
| A negative free quantity creates a negative reservation that then fails on submit | (E-STK-PLAN-269) |
| Reservation destination rows can lack a voucher type for subcontracting orders | (E-STK-PLAN-274) |
| Packed component reserved totals are written to a non-existent row | (E-STK-PLAN-236) |
| Ordered reservation quantity per order row is read once for repeated rows | (E-STK-PLAN-460) |
| Request duplicate detection ignores warehouse and date | (E-STK-PLAN-028) |
| Request queued submission saves the document before submit-only checks | (E-STK-PLAN-201) |
| Capacity occupancy divides by the capacity without a zero guard, and rules are read without a permission check | (E-STK-REST-070) |
| Mapping from a subcontracting order sets amount from the whole outstanding quantity, not the chosen or net quantity | (E-SUBCON-188) |
| A line with zero accepted and rejected quantity would divide by zero in the rate | (E-SUBCON-265) |
| A purchase receipt built from orders can receive negative lines | (E-SUBCON-290) |
| Recomputing a status can silently leave Closed | (E-SUBCON-132, E-SUBCON-172) |
| Some progress percentages have no zero guard | (E-SUBCON-131) |
| Where no inventory account results without a refusal, such as a row without a warehouse, finished goods postings are skipped with only a message | (E-SUBCON-277) |

## 11. Open questions

| Question | Rules |
|---|---|
| How serial and batch valuation behaves with incomplete history is delegated to the valuation engine (inventory-core). | (E-STK-ENTRY-096) |
| Whether the production ceiling over prior entries is meant to work with several entries. | (E-STK-ENTRY-074) |
| Whether availability refresh can be invoked on a submitted entry. | (E-STK-ENTRY-079) |
| What representative unit and warehouse an order-wide disassembly picks when source lines disagree. | (E-STK-ENTRY-173) |
| Whether root BOM secondaries are meant to be excluded on the nested route. | (E-STK-ENTRY-452) |
| Whether the purchase order route is meant to be protected against cancelling consumed dispatches. | (E-STK-ENTRY-457) |
| How the stock ledger reconciles future negative balances across dimensions and reservations during full replay. | (E-STK-ENTRY-140) |
| Which action sets the shipment row total that drives the goods value is not shown | (E-STK-RCPT-DLV-022) |
| Order of the two handlers that recompute the landed cost total after an amount change is framework-dependent | (E-STK-RCPT-DLV-140) |
| Constraints added by shared selling, reservation and capacity handlers on delivery were not established | (E-STK-RCPT-DLV-188, E-STK-RCPT-DLV-198) |
| How shared stock routines apportion serial and batch movements on back-dated receipts | (E-STK-RCPT-DLV-289) |
| Whether the caller-less receipt lookups and landed-amount predicate are used by other applications | (E-STK-RCPT-DLV-287, E-STK-RCPT-DLV-311) |
| Whether a line with accepted quantity, no accepted value and a valued rejection can leave a voucher unbalanced | (E-STK-RCPT-DLV-310) |
| Whether rate recalculation matches any ledger rows when lines have no rejected warehouse (empty-value handling) | (E-STK-RCPT-DLV-325) |
| What time the framework returns when a save-mode reconciliation row has no new package | (E-STK-PLAN-168) |
| Which historical valuation exceptions affect adjustment plan holdings | (E-STK-PLAN-154, E-STK-PLAN-397, E-STK-PLAN-398, E-STK-PLAN-399, E-STK-PLAN-400) |
| Whether an inventory dimension balance test and the refusal use the same field | (E-STK-PLAN-157) |
| Effect of requests under the service level agreement hook | (E-STK-PLAN-436) |
| Which budget limits the external controller applies to requests | (E-STK-PLAN-382) |
| Whether a draft pick list can reserve stock by direct call | (E-STK-PLAN-098) |
| Whether request level rollback removes work orders saved before an error | (E-STK-PLAN-072) |
| Fiscal year lookup details | (E-STK-PLAN-432) |
| Whether the crash on disabled items when mapping work orders occurs | (E-STK-PLAN-442) |
| Rendering of an empty excluded reservation name in serial availability | (E-STK-PLAN-250) |
| Batch quantity lookup passes no item code | (E-STK-PLAN-210) |
| Expiry reference date when none is passed | (E-STK-PLAN-287, E-STK-PLAN-445) |
| Answered: the return rate is read from a ledger entry of the returned receipt for the same item, limited to the original row when named and filtered by warehouse (0 if none). Still open: no explicit ordering among several matching entries. | (E-SUBCON-262) |
| Outcome for receipt rows without a purchase order when building the service receipt | (E-SUBCON-290) |
| Answered: for a production line with no matching customer material that has a required quantity, the whole call fails with an error | (E-SUBCON-135) |

E-STK-REST and E-SUBCON had one extraction pass, so their edge cases carry more risk than those of the other packages.

## 12. Traceability

Test hints are the names of existing tests recorded on the cited rules; a dash means none is recorded.

| Requirement | Rules | Test hint |
|---|---|---|
| STK-R-001 | (E-STK-ENTRY-001) | - |
| STK-R-002 | (E-STK-ENTRY-038, E-STK-ENTRY-039, E-STK-ENTRY-339) | stock entry qty; conversion factor change |
| STK-R-003 | (E-STK-ENTRY-082, E-STK-ENTRY-003) | ceil qty ignores float noise |
| STK-R-004 | (E-STK-ENTRY-034, E-STK-ENTRY-047, E-STK-ENTRY-049, E-STK-ENTRY-077) | warehouse company validation; warehouse of other company is not priced |
| STK-R-005 | (E-STK-ENTRY-270, E-STK-ENTRY-271, E-STK-ENTRY-272) | stock entry type non standard; stock entry type is standard |
| STK-R-006 | (E-STK-ENTRY-016, E-STK-ENTRY-017, E-STK-ENTRY-075, E-STK-ENTRY-014, E-STK-ENTRY-015, E-STK-ENTRY-352, E-STK-ENTRY-343, E-STK-ENTRY-344) | stock entry refuses work order of other company; stock entry refuses pick list row of other pick list |
| STK-R-007 | (E-STK-ENTRY-424, E-STK-ENTRY-425, E-STK-ENTRY-426) | - |
| STK-R-008 | (E-STK-ENTRY-152, E-STK-ENTRY-052, E-STK-ENTRY-053, E-STK-ENTRY-033, E-STK-ENTRY-021, E-STK-ENTRY-056, E-STK-ENTRY-057, E-STK-ENTRY-032, E-STK-ENTRY-031) | work order; independent manufacture entry |
| STK-R-009 | (E-STK-ENTRY-128, E-STK-ENTRY-127) | - |
| STK-R-010 | (E-STK-ENTRY-051, E-STK-ENTRY-050, E-STK-ENTRY-075, E-STK-ENTRY-222, E-STK-ENTRY-223) | add to transit non transit target warehouse validation; stock in from transit must take the sent item from transit |
| STK-R-011 | (E-STK-ENTRY-233, E-STK-ENTRY-398, E-STK-ENTRY-399) | end transit qty with inexact uom conversion; end transit after a partial receipt in an inexact uom |
| STK-R-012 | (E-STK-ENTRY-048, E-STK-ENTRY-129, E-STK-ENTRY-126) | manufacture refuses an output that is neither finished good nor secondary |
| STK-R-013 | (E-STK-ENTRY-131, E-STK-ENTRY-132, E-STK-ENTRY-020, E-STK-ENTRY-044) | manufacture splits cost over finished good rows; independent manufacture entry |
| STK-R-014 | (E-STK-ENTRY-043, E-STK-ENTRY-187, E-STK-ENTRY-185) | process loss percentage resyncs from qty; process loss qty derived from percentage when qty blank |
| STK-R-015 | (E-STK-ENTRY-238) | - |
| STK-R-016 | (E-STK-ENTRY-055, E-STK-ENTRY-073, E-STK-ENTRY-074) | duplicate entry for work order |
| STK-R-017 | (E-STK-ENTRY-186) | - |
| STK-R-018 | (E-STK-ENTRY-153, E-STK-ENTRY-154) | - |
| STK-R-019 | (E-STK-ENTRY-155, E-STK-ENTRY-360, E-STK-ENTRY-361, E-STK-ENTRY-362, E-STK-ENTRY-363, E-STK-ENTRY-364, E-STK-ENTRY-156) | work order; work order manufacture with material consumption |
| STK-R-020 | (E-STK-ENTRY-062, E-STK-ENTRY-063, E-STK-ENTRY-193, E-STK-ENTRY-243, E-STK-ENTRY-244, E-STK-ENTRY-245) | - |
| STK-R-021 | (E-STK-ENTRY-207, E-STK-ENTRY-209, E-STK-ENTRY-083, E-STK-ENTRY-080, E-STK-ENTRY-081) | material transfer for manufacture qty precision; validation as per bom with continuous raw material consumption |
| STK-R-022 | (E-STK-ENTRY-058, E-STK-ENTRY-443, E-STK-ENTRY-059, E-STK-ENTRY-060) | - |
| STK-R-023 | (E-STK-ENTRY-061) | - |
| STK-R-024 | (E-STK-ENTRY-275, E-STK-ENTRY-199, E-STK-ENTRY-276) | job card record output picks transferred serial nos; job card record output picks transferred batches |
| STK-R-025 | (E-STK-ENTRY-201, E-STK-ENTRY-202, E-STK-ENTRY-203, E-STK-ENTRY-255, E-STK-ENTRY-256, E-STK-ENTRY-257, E-STK-ENTRY-204, E-STK-ENTRY-205, E-STK-ENTRY-181, E-STK-ENTRY-183, E-STK-ENTRY-277, E-STK-ENTRY-279, E-STK-ENTRY-278) | material transfer for manufacture qty precision; tracked consumption deducts matching attribution bucket |
| STK-R-026 | (E-STK-ENTRY-259, E-STK-ENTRY-276, E-STK-ENTRY-278) | job card record output picks transferred serial nos; job card record output picks transferred batches |
| STK-R-027 | (E-STK-ENTRY-194, E-STK-ENTRY-452, E-STK-ENTRY-196, E-STK-ENTRY-197, E-STK-ENTRY-198) | manufacture entry with valuation rate secondary item; manufacture entry with same item secondary types |
| STK-R-028 | (E-STK-ENTRY-358, E-STK-ENTRY-280, E-STK-ENTRY-359) | job card record output picks transferred serial nos; job card record output picks transferred batches |
| STK-R-029 | (E-STK-ENTRY-067, E-STK-ENTRY-170, E-STK-ENTRY-065, E-STK-ENTRY-076, E-STK-ENTRY-445, E-STK-ENTRY-173) | - |
| STK-R-030 | (E-STK-ENTRY-068, E-STK-ENTRY-069) | disassembly returns each consumed batch once; disassembly skips batch left with rounding residue |
| STK-R-031 | (E-STK-ENTRY-066, E-STK-ENTRY-444, E-STK-ENTRY-070, E-STK-ENTRY-071, E-STK-ENTRY-072) | disassemble blocks finished good qty tampering; bom disassembly refuses component qty not in the bom |
| STK-R-032 | (E-STK-ENTRY-023, E-STK-ENTRY-024, E-STK-ENTRY-026, E-STK-ENTRY-357) | disassembly returns each consumed batch once; disassembly skips batch left with rounding residue |
| STK-R-033 | (E-STK-ENTRY-086, E-STK-ENTRY-087) | stock entry amount; manufacture takes manually rated finished good value out of cost |
| STK-R-034 | (E-STK-ENTRY-095, E-STK-ENTRY-097, E-STK-ENTRY-447, E-STK-ENTRY-448, E-STK-ENTRY-449) | mapped customer provided item without rate; repack output takes the consumed value |
| STK-R-035 | (E-STK-ENTRY-094, E-STK-ENTRY-106, E-STK-ENTRY-107, E-STK-ENTRY-108) | manufacture does not fall back to bom cost for free raw material; manufacture with zero valued consumption entry |
| STK-R-036 | (E-STK-ENTRY-092, E-STK-ENTRY-093, E-STK-ENTRY-091, E-STK-ENTRY-442) | repost values costed out row as of posting date; valuation rate lookup without voucher no |
| STK-R-037 | (E-STK-ENTRY-102, E-STK-ENTRY-105, E-STK-ENTRY-090, E-STK-ENTRY-103, E-STK-ENTRY-104, E-STK-ENTRY-100, E-STK-ENTRY-108, E-STK-ENTRY-098, E-STK-ENTRY-099, E-STK-ENTRY-089) | manufacture balances secondary item added without a bom; repack allocates cost to secondary item |
| STK-R-038 | (E-STK-ENTRY-375) | - |
| STK-R-039 | (E-STK-ENTRY-113, E-STK-ENTRY-114) | repack output keeps its landed cost; stock entry amount |
| STK-R-040 | (E-STK-ENTRY-409, E-STK-ENTRY-410, E-STK-ENTRY-411, E-STK-ENTRY-412) | - |
| STK-R-041 | (E-STK-ENTRY-109, E-STK-ENTRY-110, E-STK-ENTRY-111, E-STK-ENTRY-112, E-STK-ENTRY-064) | additional cost distribution manufacture; additional cost distribution manufacture zero valued items |
| STK-R-042 | (E-STK-ENTRY-178, E-STK-ENTRY-406, E-STK-ENTRY-179, E-STK-ENTRY-405, E-STK-ENTRY-241, E-STK-ENTRY-239, E-STK-ENTRY-240, E-STK-ENTRY-407, E-STK-ENTRY-408) | - |
| STK-R-043 | (E-STK-ENTRY-116, E-STK-ENTRY-117, E-STK-ENTRY-353, E-STK-ENTRY-354, E-STK-ENTRY-042, E-STK-ENTRY-338, E-STK-ENTRY-345, E-STK-ENTRY-137, E-STK-ENTRY-341, E-STK-ENTRY-214, E-STK-ENTRY-356, E-STK-ENTRY-346) | serial batch bundle type of transaction; auto picked batches differ across rows |
| STK-R-044 | (E-STK-ENTRY-018) | - |
| STK-R-045 | (E-STK-ENTRY-262, E-STK-ENTRY-265, E-STK-ENTRY-266, E-STK-ENTRY-267, E-STK-ENTRY-268, E-STK-ENTRY-269, E-STK-ENTRY-312, E-STK-ENTRY-313) | - |
| STK-R-046 | (E-STK-ENTRY-216, E-STK-ENTRY-215, E-STK-ENTRY-217, E-STK-ENTRY-224) | quality check for secondary item; quality inspection across stock entry purposes |
| STK-R-047 | (E-STK-ENTRY-398) | second end transit maps only the serial and batch still in transit; auto picked transfer batches keep their rates |
| STK-R-048 | (E-STK-ENTRY-399) | - |
| STK-R-049 | (E-STK-ENTRY-250, E-STK-ENTRY-230, E-STK-ENTRY-231) | sample retention stock entry; validate sample quantity raises when company has no retention warehouse |
| STK-R-050 | (E-STK-ENTRY-027) | add to transit entry; work order |
| STK-R-051 | (E-STK-ENTRY-036, E-STK-ENTRY-037, E-STK-ENTRY-028, E-STK-ENTRY-035) | serial cancel; add to transit entry |
| STK-R-052 | (E-STK-ENTRY-133, E-STK-ENTRY-134, E-STK-ENTRY-135, E-STK-ENTRY-136, E-STK-ENTRY-139, E-STK-ENTRY-140) | auto picked repack values finished good at consumed cost; additional cost follows auto picked transfer rows |
| STK-R-053 | (E-STK-ENTRY-419, E-STK-ENTRY-420, E-STK-ENTRY-421, E-STK-ENTRY-418) | material transfer on half cent moves no value; batch transfer on half cent moves no value |
| STK-R-054 | (E-STK-ENTRY-141, E-STK-ENTRY-045, E-STK-ENTRY-046, E-STK-ENTRY-450, E-STK-ENTRY-142, E-STK-ENTRY-143, E-STK-ENTRY-144, E-STK-ENTRY-149, E-STK-ENTRY-145, E-STK-ENTRY-147, E-STK-ENTRY-146, E-STK-ENTRY-451, E-STK-ENTRY-402, E-STK-ENTRY-150, E-STK-ENTRY-148) | periodic accounting entries; material receipt gl entry |
| STK-R-055 | (E-STK-ENTRY-413, E-STK-ENTRY-415, E-STK-ENTRY-417, E-STK-ENTRY-414, E-STK-ENTRY-416) | freeze stocks; serial cancel |
| STK-R-056 | (E-STK-ENTRY-347, E-STK-ENTRY-400, E-STK-ENTRY-401) | reposting for depedent warehouse; half cent transfer moves no value after target warehouse repost |
| STK-R-057 | (E-STK-ENTRY-348) | - |
| STK-R-058 | (E-STK-ENTRY-351) | submit locks bins before validate |
| STK-R-059 | (E-STK-ENTRY-006, E-STK-ENTRY-228, E-STK-ENTRY-213, E-STK-ENTRY-212, E-STK-ENTRY-350, E-STK-ENTRY-225) | add to transit entry |
| STK-R-060 | (E-STK-ENTRY-122, E-STK-ENTRY-123, E-STK-ENTRY-125, E-STK-ENTRY-253) | - |
| STK-R-061 | (E-STK-ENTRY-221, E-STK-ENTRY-453, E-STK-ENTRY-227) | - |
| STK-R-062 | (E-STK-ENTRY-218, E-STK-ENTRY-160, E-STK-ENTRY-454, E-STK-ENTRY-219, E-STK-ENTRY-220, E-STK-ENTRY-457) | - |
| STK-R-063 | (E-STK-ENTRY-158, E-STK-ENTRY-159, E-STK-ENTRY-161, E-STK-ENTRY-163, E-STK-ENTRY-369) | - |
| STK-R-064 | (E-STK-ENTRY-394, E-STK-ENTRY-395, E-STK-ENTRY-397) | - |
| STK-R-065 | (E-STK-ENTRY-157, E-STK-ENTRY-365, E-STK-ENTRY-366, E-STK-ENTRY-367, E-STK-ENTRY-162) | - |
| STK-R-066 | (E-STK-ENTRY-370, E-STK-ENTRY-376, E-STK-ENTRY-383, E-STK-ENTRY-384, E-STK-ENTRY-388) | - |
| STK-R-067 | (E-STK-ENTRY-376, E-STK-ENTRY-371, E-STK-ENTRY-372, E-STK-ENTRY-373, E-STK-ENTRY-374) | - |
| STK-R-068 | (E-STK-ENTRY-379, E-STK-ENTRY-371, E-STK-ENTRY-378, E-STK-ENTRY-377, E-STK-ENTRY-118, E-STK-ENTRY-119, E-STK-ENTRY-120) | - |
| STK-R-069 | (E-STK-ENTRY-380, E-STK-ENTRY-385, E-STK-ENTRY-386, E-STK-ENTRY-387, E-STK-ENTRY-392, E-STK-ENTRY-393, E-STK-ENTRY-381, E-STK-ENTRY-382) | - |
| STK-R-070 | (E-STK-ENTRY-389, E-STK-ENTRY-439, E-STK-ENTRY-391, E-STK-ENTRY-440, E-STK-ENTRY-390) | - |
| STK-R-071 | (E-STK-ENTRY-011, E-STK-ENTRY-342, E-STK-ENTRY-133) | - |
| STK-R-072 | (E-STK-ENTRY-079) | - |
| STK-R-073 | (E-STK-ENTRY-084) | - |
| STK-R-074 | (E-STK-ENTRY-164, E-STK-ENTRY-247) | stock entry item details; conversion factor change |
| STK-R-075 | (E-STK-ENTRY-177, E-STK-ENTRY-258, E-STK-ENTRY-284, E-STK-ENTRY-246) | get items sets default warehouse on finished good; get items receives finished good in work order warehouse |
| STK-R-100 | (E-STK-RCPT-DLV-023, E-STK-RCPT-DLV-024, E-STK-RCPT-DLV-025, E-STK-RCPT-DLV-058) | valid rows are saved; rows that can never pass are rejected |
| STK-R-101 | (E-STK-RCPT-DLV-045, E-STK-RCPT-DLV-047, E-STK-RCPT-DLV-048, E-STK-RCPT-DLV-046, E-STK-RCPT-DLV-055, E-STK-RCPT-DLV-044) | non numeric reading; non numeric reading in formula based criteria |
| STK-R-102 | (E-STK-RCPT-DLV-036, E-STK-RCPT-DLV-030, E-STK-RCPT-DLV-039, E-STK-RCPT-DLV-041, E-STK-RCPT-DLV-043, E-STK-RCPT-DLV-034, E-STK-RCPT-DLV-033, E-STK-RCPT-DLV-042, E-STK-RCPT-DLV-027, E-STK-RCPT-DLV-040, E-STK-RCPT-DLV-056) | qa submit requires sample size; status follows cancellation |
| STK-R-103 | (E-STK-RCPT-DLV-035) | - |
| STK-R-104 | (E-STK-RCPT-DLV-425, E-STK-RCPT-DLV-426, E-STK-RCPT-DLV-427, E-STK-RCPT-DLV-428) | qa for delivery; secondary keys do not skip purchase receipt qi |
| STK-R-110 | (E-STK-RCPT-DLV-001, E-STK-RCPT-DLV-003, E-STK-RCPT-DLV-004, E-STK-RCPT-DLV-005, E-STK-RCPT-DLV-021, E-STK-RCPT-DLV-006, E-STK-RCPT-DLV-007, E-STK-RCPT-DLV-018, E-STK-RCPT-DLV-008, E-STK-RCPT-DLV-009, E-STK-RCPT-DLV-010, E-STK-RCPT-DLV-022, E-STK-RCPT-DLV-002, E-STK-RCPT-DLV-014) | parcel count and dimensions are validated; get total weight |
| STK-R-115 | (E-STK-RCPT-DLV-069, E-STK-RCPT-DLV-068, E-STK-RCPT-DLV-065, E-STK-RCPT-DLV-063, E-STK-RCPT-DLV-066, E-STK-RCPT-DLV-067, E-STK-RCPT-DLV-059) | delivery note stays on one trip; delivery note of another company is refused |
| STK-R-116 | (E-STK-RCPT-DLV-070, E-STK-RCPT-DLV-072, E-STK-RCPT-DLV-073, E-STK-RCPT-DLV-071, E-STK-RCPT-DLV-074, E-STK-RCPT-DLV-186) | delivery trip status draft; delivery trip status scheduled |
| STK-R-117 | (E-STK-RCPT-DLV-075, E-STK-RCPT-DLV-077, E-STK-RCPT-DLV-087, E-STK-RCPT-DLV-078, E-STK-RCPT-DLV-079, E-STK-RCPT-DLV-083, E-STK-RCPT-DLV-088) | unoptimized route list without locks; unoptimized route list with locks |
| STK-R-120 | (E-STK-RCPT-DLV-093, E-STK-RCPT-DLV-096, E-STK-RCPT-DLV-097, E-STK-RCPT-DLV-098, E-STK-RCPT-DLV-092, E-STK-RCPT-DLV-095, E-STK-RCPT-DLV-100) | item qty must be greater than zero; item requires a source reference |
| STK-R-121 | (E-STK-RCPT-DLV-090, E-STK-RCPT-DLV-199, E-STK-RCPT-DLV-091, E-STK-RCPT-DLV-205) | packing slip; slip cannot be cancelled after delivery note submit |
| STK-R-130 | (E-STK-RCPT-DLV-104, E-STK-RCPT-DLV-108, E-STK-RCPT-DLV-109, E-STK-RCPT-DLV-110, E-STK-RCPT-DLV-111, E-STK-RCPT-DLV-107, E-STK-RCPT-DLV-135, E-STK-RCPT-DLV-112, E-STK-RCPT-DLV-113, E-STK-RCPT-DLV-115, E-STK-RCPT-DLV-116) | lcv validates company; landed cost voucher against purchase invoice |
| STK-R-131 | (E-STK-RCPT-DLV-114, E-STK-RCPT-DLV-117, E-STK-RCPT-DLV-141, E-STK-RCPT-DLV-118, E-STK-RCPT-DLV-137, E-STK-RCPT-DLV-121, E-STK-RCPT-DLV-122, E-STK-RCPT-DLV-119, E-STK-RCPT-DLV-120, E-STK-RCPT-DLV-140) | multi currency lcv; landed cost uses discounted purchase values |
| STK-R-132 | (E-STK-RCPT-DLV-138, E-STK-RCPT-DLV-106, E-STK-RCPT-DLV-127, E-STK-RCPT-DLV-126) | get vendor invoices runs; vendor invoice claims add up and are capped |
| STK-R-133 | (E-STK-RCPT-DLV-124, E-STK-RCPT-DLV-130, E-STK-RCPT-DLV-128, E-STK-RCPT-DLV-131, E-STK-RCPT-DLV-129, E-STK-RCPT-DLV-125) | landed cost voucher; cancelling the voucher nets each dimension to zero |
| STK-R-140 | (E-STK-RCPT-DLV-144, E-STK-RCPT-DLV-160, E-STK-RCPT-DLV-159, E-STK-RCPT-DLV-158, E-STK-RCPT-DLV-164, E-STK-RCPT-DLV-145, E-STK-RCPT-DLV-149, E-STK-RCPT-DLV-150, E-STK-RCPT-DLV-152, E-STK-RCPT-DLV-168, E-STK-RCPT-DLV-171, E-STK-RCPT-DLV-155, E-STK-RCPT-DLV-169, E-STK-RCPT-DLV-170, E-STK-RCPT-DLV-153) | adding bundle item; return keeps bundle rate of original |
| STK-R-141 | (E-STK-RCPT-DLV-175, E-STK-RCPT-DLV-176, E-STK-RCPT-DLV-178) | bundle rate from components is per row uom; bundle item cumulative price |
| STK-R-150 | (E-STK-RCPT-DLV-188, E-STK-RCPT-DLV-193, E-STK-RCPT-DLV-191, E-STK-RCPT-DLV-187, E-STK-RCPT-DLV-192, E-STK-RCPT-DLV-194, E-STK-RCPT-DLV-195, E-STK-RCPT-DLV-199) | sales order reference validation; return allowed when sales order required |
| STK-R-151 | (E-STK-RCPT-DLV-200) | credit limit with sales order bypass |
| STK-R-152 | (E-STK-RCPT-DLV-197, E-STK-RCPT-DLV-198, E-STK-RCPT-DLV-179, E-STK-RCPT-DLV-180, E-STK-RCPT-DLV-181, E-STK-RCPT-DLV-182, E-STK-RCPT-DLV-202) | delivery note gl entry packing item; delivery of bundled items to target warehouse |
| STK-R-153 | (E-STK-RCPT-DLV-204, E-STK-RCPT-DLV-203, E-STK-RCPT-DLV-205) | cancel reverses a qty posted below ledger precision; packing slip |
| STK-R-154 | (E-STK-RCPT-DLV-206, E-STK-RCPT-DLV-270) | closed delivery note; dn is completed when unbilled item is returned |
| STK-R-155 | (E-STK-RCPT-DLV-207, E-STK-RCPT-DLV-230, E-STK-RCPT-DLV-232, E-STK-RCPT-DLV-233, E-STK-RCPT-DLV-235, E-STK-RCPT-DLV-228, E-STK-RCPT-DLV-216, E-STK-RCPT-DLV-236, E-STK-RCPT-DLV-238, E-STK-RCPT-DLV-239) | dn billing status case1; dn billing status case2 |
| STK-R-156 | (E-STK-RCPT-DLV-208, E-STK-RCPT-DLV-210, E-STK-RCPT-DLV-211, E-STK-RCPT-DLV-214, E-STK-RCPT-DLV-215, E-STK-RCPT-DLV-217, E-STK-RCPT-DLV-220, E-STK-RCPT-DLV-221, E-STK-RCPT-DLV-225, E-STK-RCPT-DLV-222, E-STK-RCPT-DLV-224, E-STK-RCPT-DLV-227, E-STK-RCPT-DLV-226, E-STK-RCPT-DLV-231, E-STK-RCPT-DLV-237, E-STK-RCPT-DLV-229, E-STK-RCPT-DLV-213) | credit note for a return in another unit; returns share invoiced qty on one credit note |
| STK-R-157 | (E-STK-RCPT-DLV-241, E-STK-RCPT-DLV-251, E-STK-RCPT-DLV-252, E-STK-RCPT-DLV-259, E-STK-RCPT-DLV-262, E-STK-RCPT-DLV-271) | make sales invoice from dn for returned qty; make sales invoice from dn with returned qty duplicate items |
| STK-R-160 | (E-STK-RCPT-DLV-278, E-STK-RCPT-DLV-280, E-STK-RCPT-DLV-1001, E-STK-RCPT-DLV-1002, E-STK-RCPT-DLV-1003, E-STK-RCPT-DLV-1004, E-STK-RCPT-DLV-281, E-STK-RCPT-DLV-284, E-STK-RCPT-DLV-285, E-STK-RCPT-DLV-286, E-STK-RCPT-DLV-279, E-STK-RCPT-DLV-953, E-STK-RCPT-DLV-954, E-STK-RCPT-DLV-295) | purchase receipt received qty; received stock qty set on first save without received qty |
| STK-R-161 | (E-STK-RCPT-DLV-317, E-STK-RCPT-DLV-1011, E-STK-RCPT-DLV-393) | closed purchase receipt; status mapping |
| STK-R-162 | (E-STK-RCPT-DLV-288, E-STK-RCPT-DLV-289, E-STK-RCPT-DLV-290, E-STK-RCPT-DLV-291, E-STK-RCPT-DLV-203, E-STK-RCPT-DLV-951, E-STK-RCPT-DLV-949, E-STK-RCPT-DLV-950) | pr billing status; status mapping |
| STK-R-163 | (E-STK-RCPT-DLV-272, E-STK-RCPT-DLV-273, E-STK-RCPT-DLV-274, E-STK-RCPT-DLV-275, E-STK-RCPT-DLV-287) | purchase receipt received qty; receipt progress with another conversion factor |
| STK-R-165 | (E-STK-RCPT-DLV-424, E-STK-RCPT-DLV-418, E-STK-RCPT-DLV-293, E-STK-RCPT-DLV-941) | landed cost keeps what internal pr took out of transit; valuation rate for rejected materials |
| STK-R-166 | (E-STK-RCPT-DLV-421, E-STK-RCPT-DLV-312, E-STK-RCPT-DLV-422, E-STK-RCPT-DLV-423, E-STK-RCPT-DLV-313) | deduct valuation tax on net total for multiple items; valuation tax distribution with non stock item |
| STK-R-167 | (E-STK-RCPT-DLV-420, E-STK-RCPT-DLV-971, E-STK-RCPT-DLV-311) | landed cost keeps what internal pr took out of transit; charge row dimension reaches gl entry |
| STK-R-168 | (E-STK-RCPT-DLV-341, E-STK-RCPT-DLV-342, E-STK-RCPT-DLV-343, E-STK-RCPT-DLV-346, E-STK-RCPT-DLV-347, E-STK-RCPT-DLV-348, E-STK-RCPT-DLV-344, E-STK-RCPT-DLV-345, E-STK-RCPT-DLV-351, E-STK-RCPT-DLV-352, E-STK-RCPT-DLV-325, E-STK-RCPT-DLV-335, E-STK-RCPT-DLV-349, E-STK-RCPT-DLV-326) | per billed by qty when landed cost follows invoice rate; non updating debit note kept out of qty billing |
| STK-R-170 | (E-STK-RCPT-DLV-318, E-STK-RCPT-DLV-333, E-STK-RCPT-DLV-334, E-STK-RCPT-DLV-328, E-STK-RCPT-DLV-329, E-STK-RCPT-DLV-330) | pr billing status; pr billing status for po invoice across multiple receipts |
| STK-R-171 | (E-STK-RCPT-DLV-336, E-STK-RCPT-DLV-331, E-STK-RCPT-DLV-337, E-STK-RCPT-DLV-338, E-STK-RCPT-DLV-339, E-STK-RCPT-DLV-340, E-STK-RCPT-DLV-335) | per billed by qty when landed cost follows invoice rate; po invoice split over receipts nets their returns |
| STK-R-172 | (E-STK-RCPT-DLV-399, E-STK-RCPT-DLV-400) | return settled when sales order is also billed with update stock; return settled again when sibling delivery is submitted |
| STK-R-175 | (E-STK-RCPT-DLV-410, E-STK-RCPT-DLV-411, E-STK-RCPT-DLV-412, E-STK-RCPT-DLV-413, E-STK-RCPT-DLV-414, E-STK-RCPT-DLV-415, E-STK-RCPT-DLV-353, E-STK-RCPT-DLV-363, E-STK-RCPT-DLV-382) | cancel reverses a qty posted below ledger precision; last return of parts of a receipt takes back what is left |
| STK-R-176 | (E-STK-RCPT-DLV-416, E-STK-RCPT-DLV-417, E-STK-RCPT-DLV-419) | internal transfer pr rejected qty leaves in transit warehouse; internal transfer pr with every unit rejected |
| STK-R-177 | (E-STK-RCPT-DLV-402, E-STK-RCPT-DLV-403, E-STK-RCPT-DLV-942, E-STK-RCPT-DLV-404) | delivery of bundled items to target warehouse; internal transfer carries the batch into transit |
| STK-R-178 | (E-STK-RCPT-DLV-408, E-STK-RCPT-DLV-936, E-STK-RCPT-DLV-937, E-STK-RCPT-DLV-939, E-STK-RCPT-DLV-940, E-STK-RCPT-DLV-938) | non stock receipt in closed period can be cancelled; stock receipt cancel still queues voucher repost |
| STK-R-180 | (E-STK-RCPT-DLV-406, E-STK-RCPT-DLV-407) | delivery note gl entry packing item; delivery note with cost center |
| STK-R-181 | (E-STK-RCPT-DLV-297, E-STK-RCPT-DLV-296, E-STK-RCPT-DLV-299, E-STK-RCPT-DLV-300, E-STK-RCPT-DLV-302, E-STK-RCPT-DLV-301, E-STK-RCPT-DLV-303, E-STK-RCPT-DLV-304, E-STK-RCPT-DLV-305, E-STK-RCPT-DLV-306, E-STK-RCPT-DLV-307, E-STK-RCPT-DLV-308, E-STK-RCPT-DLV-298, E-STK-RCPT-DLV-310, E-STK-RCPT-DLV-314, E-STK-RCPT-DLV-315, E-STK-RCPT-DLV-309, E-STK-RCPT-DLV-316, E-STK-RCPT-DLV-327) | zero rate purchase into negative stock posts gl; purchase receipt gl entries for asset item |
| STK-R-182 | (E-STK-RCPT-DLV-296, E-STK-RCPT-DLV-370, E-STK-RCPT-DLV-371, E-STK-RCPT-DLV-384, E-STK-RCPT-DLV-385, E-STK-RCPT-DLV-372, E-STK-RCPT-DLV-373, E-STK-RCPT-DLV-374, E-STK-RCPT-DLV-375, E-STK-RCPT-DLV-376, E-STK-RCPT-DLV-378, E-STK-RCPT-DLV-381, E-STK-RCPT-DLV-383) | purchase receipt provisional accounting; invoice repost replaces legacy receipt owned provisional reversal |
| STK-R-183 | (E-STK-RCPT-DLV-976, E-STK-RCPT-DLV-977, E-STK-RCPT-DLV-978, E-STK-RCPT-DLV-979) | - |
| STK-R-184 | (E-STK-RCPT-DLV-409) | - |
| STK-R-190 | (E-STK-RCPT-DLV-947, E-STK-RCPT-DLV-948) | sales order reference validation; maintain same rate for inter company customer |
| STK-R-191 | (E-STK-RCPT-DLV-1034) | - |
| STK-R-192 | (E-STK-RCPT-DLV-1035, E-STK-RCPT-DLV-1038, E-STK-RCPT-DLV-1041, E-STK-RCPT-DLV-1043, E-STK-RCPT-DLV-1046, E-STK-RCPT-DLV-1039, E-STK-RCPT-DLV-1042, E-STK-RCPT-DLV-1044) | - |
| STK-R-193 | (E-STK-RCPT-DLV-1036, E-STK-RCPT-DLV-1037, E-STK-RCPT-DLV-1040, E-STK-RCPT-DLV-1045) | - |
| STK-R-194 | (E-STK-RCPT-DLV-989, E-STK-RCPT-DLV-990, E-STK-RCPT-DLV-991, E-STK-RCPT-DLV-992, E-STK-RCPT-DLV-993, E-STK-RCPT-DLV-994, E-STK-RCPT-DLV-995, E-STK-RCPT-DLV-996, E-STK-RCPT-DLV-988) | delivery note internal transfer serial no status; packed row on batch fields rejects an expired batch |
| STK-R-195 | (E-STK-RCPT-DLV-997, E-STK-RCPT-DLV-998, E-STK-RCPT-DLV-999, E-STK-RCPT-DLV-1000, E-STK-RCPT-DLV-969) | non internal transfer delivery note; internal transfer receipt cannot be posted before delivery |
| STK-R-196 | (E-STK-RCPT-DLV-955, E-STK-RCPT-DLV-956, E-STK-RCPT-DLV-959, E-STK-RCPT-DLV-960) | credit limit with sales order bypass; customer outstanding uses delivery base net amount |
| STK-R-197 | (E-STK-RCPT-DLV-1005, E-STK-RCPT-DLV-1006, E-STK-RCPT-DLV-1007) | - |
| STK-R-198 | (E-STK-RCPT-DLV-276, E-STK-RCPT-DLV-277, E-STK-RCPT-DLV-974, E-STK-RCPT-DLV-975) | - |
| STK-R-185 | (E-STK-RCPT-DLV-319, E-STK-RCPT-DLV-320, E-STK-RCPT-DLV-321, E-STK-RCPT-DLV-322) | - |
| STK-R-186 | (E-STK-RCPT-DLV-961, E-STK-RCPT-DLV-962, E-STK-RCPT-DLV-963, E-STK-RCPT-DLV-965) | auto asset creation; assets bought in a purchase uom carry the full value |
| STK-R-187 | (E-STK-RCPT-DLV-356, E-STK-RCPT-DLV-966, E-STK-RCPT-DLV-967, E-STK-RCPT-DLV-981, E-STK-RCPT-DLV-982, E-STK-RCPT-DLV-984, E-STK-RCPT-DLV-985, E-STK-RCPT-DLV-986, E-STK-RCPT-DLV-358, E-STK-RCPT-DLV-360) | make purchase invoice from pr for returned qty; make purchase invoice from pr with returned qty duplicate items |
| STK-R-188 | (E-STK-RCPT-DLV-389, E-STK-RCPT-DLV-1009, E-STK-RCPT-DLV-1012, E-STK-RCPT-DLV-1013, E-STK-RCPT-DLV-1014, E-STK-RCPT-DLV-1017, E-STK-RCPT-DLV-1022, E-STK-RCPT-DLV-1049, E-STK-RCPT-DLV-392, E-STK-RCPT-DLV-1051, E-STK-RCPT-DLV-1020, E-STK-RCPT-DLV-1025, E-STK-RCPT-DLV-1055, E-STK-RCPT-DLV-1053) | stored reading stays submittable in another number format; doc update published for reference on submit |
| STK-R-173 | (E-STK-RCPT-DLV-394, E-STK-RCPT-DLV-395, E-STK-RCPT-DLV-396, E-STK-RCPT-DLV-397, E-STK-RCPT-DLV-398) | - |
| STK-R-174 | (E-STK-RCPT-DLV-980) | - |
| STK-R-200 | (E-STK-PLAN-001, E-STK-PLAN-002, E-STK-PLAN-005, E-STK-PLAN-004) | putaway rule needs an enabled ledger warehouse and a stock item; putaway rule can be disabled when stock exceeds its capacity |
| STK-R-201 | (E-STK-PLAN-003, E-STK-PLAN-006) | putaway rule capacity is set before it is checked; putaway rules multi uom |
| STK-R-202 | (E-STK-PLAN-008) | putaway rule on stock entry material transfer; putaway rule on stock entry material receipt |
| STK-R-203 | (E-STK-PLAN-009, E-STK-PLAN-010, E-STK-PLAN-011, E-STK-PLAN-012, E-STK-PLAN-013, E-STK-PLAN-014, E-STK-PLAN-015, E-STK-PLAN-016, E-STK-PLAN-017, E-STK-PLAN-018) | submit is refused for a shortfall below stock precision; submit is refused for a shortfall below row precision |
| STK-R-204 | (E-STK-PLAN-019, E-STK-PLAN-448, E-STK-PLAN-183) | validate over receipt in warehouse; sales return over capacity is refused |
| STK-R-210 | (E-STK-PLAN-023, E-STK-PLAN-028, E-STK-PLAN-428, E-STK-PLAN-413, E-STK-PLAN-430, E-STK-PLAN-417, E-STK-PLAN-025, E-STK-PLAN-305, E-STK-PLAN-432, E-STK-PLAN-433, E-STK-PLAN-434, E-STK-PLAN-436, E-STK-PLAN-431, E-STK-PLAN-035, E-STK-PLAN-036, E-STK-PLAN-418, E-STK-PLAN-388, E-STK-PLAN-395, E-STK-PLAN-396, E-STK-PLAN-033, E-STK-PLAN-419, E-STK-PLAN-024) | whole number stock qty must not be fractional; item change on sales order row is blocked |
| STK-R-211 | (E-STK-PLAN-027, E-STK-PLAN-037, E-STK-PLAN-411, E-STK-PLAN-043, E-STK-PLAN-041, E-STK-PLAN-438, E-STK-PLAN-439, E-STK-PLAN-298, E-STK-PLAN-306) | mr changes from stopped to pending after reopen; mr changes from pending to cancelled after cancel |
| STK-R-212 | (E-STK-PLAN-040, E-STK-PLAN-050, E-STK-PLAN-022, E-STK-PLAN-412, E-STK-PLAN-051, E-STK-PLAN-416, E-STK-PLAN-048, E-STK-PLAN-049, E-STK-PLAN-382) | requested qty multi uom; subcontracting request is counted in indented qty |
| STK-R-213 | (E-STK-PLAN-038, E-STK-PLAN-039, E-STK-PLAN-381, E-STK-PLAN-414, E-STK-PLAN-415, E-STK-PLAN-413) | material request qty over sales order limit |
| STK-R-214 | (E-STK-PLAN-053, E-STK-PLAN-052, E-STK-PLAN-044, E-STK-PLAN-045, E-STK-PLAN-046, E-STK-PLAN-047) | completed qty for transfer; completed qty for issue |
| STK-R-215 | (E-STK-PLAN-052, E-STK-PLAN-055, E-STK-PLAN-056, E-STK-PLAN-060, E-STK-PLAN-061, E-STK-PLAN-062, E-STK-PLAN-303, E-STK-PLAN-071, E-STK-PLAN-072, E-STK-PLAN-442, E-STK-PLAN-073, E-STK-PLAN-032, E-STK-PLAN-313) | mappers skip ordered rows and stopped requests; multi uom for purchase |
| STK-R-220 | (E-STK-PLAN-078, E-STK-PLAN-079, E-STK-PLAN-088, E-STK-PLAN-105, E-STK-PLAN-081, E-STK-PLAN-083, E-STK-PLAN-084, E-STK-PLAN-080, E-STK-PLAN-082, E-STK-PLAN-087, E-STK-PLAN-039, E-STK-PLAN-388) | whole number qty must not be fractional; row stock qty is derived on the server |
| STK-R-221 | (E-STK-PLAN-085, E-STK-PLAN-086, E-STK-PLAN-089, E-STK-PLAN-075, E-STK-PLAN-096, E-STK-PLAN-097, E-STK-PLAN-412, E-STK-PLAN-091, E-STK-PLAN-090, E-STK-PLAN-093, E-STK-PLAN-129) | manual rows without picked qty are checked on submit; validate picked qty with manual option |
| STK-R-222 | (E-STK-PLAN-094, E-STK-PLAN-095, E-STK-PLAN-112, E-STK-PLAN-409, E-STK-PLAN-096, E-STK-PLAN-383, E-STK-PLAN-100) | over transferred row keeps pick list open for pending rows; pick list status |
| STK-R-223 | (E-STK-PLAN-102, E-STK-PLAN-104, E-STK-PLAN-444, E-STK-PLAN-119, E-STK-PLAN-124, E-STK-PLAN-125, E-STK-PLAN-126, E-STK-PLAN-127, E-STK-PLAN-445, E-STK-PLAN-457, E-STK-PLAN-113, E-STK-PLAN-114, E-STK-PLAN-115, E-STK-PLAN-116, E-STK-PLAN-117, E-STK-PLAN-122, E-STK-PLAN-123, E-STK-PLAN-120, E-STK-PLAN-121, E-STK-PLAN-118, E-STK-PLAN-103, E-STK-PLAN-443) | delivery pick prefers the order warehouse and skips transit; work order pick uses serials reserved for it |
| STK-R-224 | (E-STK-PLAN-107, E-STK-PLAN-108, E-STK-PLAN-109, E-STK-PLAN-110, E-STK-PLAN-111) | bundle picked qty converts component uom; bundle delivery keeps order qty after component uom change |
| STK-R-225 | (E-STK-PLAN-135, E-STK-PLAN-137, E-STK-PLAN-138, E-STK-PLAN-140, E-STK-PLAN-152, E-STK-PLAN-410, E-STK-PLAN-146, E-STK-PLAN-149, E-STK-PLAN-447, E-STK-PLAN-098) | multiple dn creation; no delivery note when less than one bundle is picked |
| STK-R-226 | (E-STK-PLAN-076, E-STK-PLAN-309, E-STK-PLAN-308, E-STK-PLAN-310, E-STK-PLAN-311, E-STK-PLAN-315, E-STK-PLAN-425) | stock reservation from pick list |
| STK-R-240 | (E-STK-PLAN-153, E-STK-PLAN-171, E-STK-PLAN-386, E-STK-PLAN-380, E-STK-PLAN-179, E-STK-PLAN-181, E-STK-PLAN-165, E-STK-PLAN-372, E-STK-PLAN-373, E-STK-PLAN-193, E-STK-PLAN-194, E-STK-PLAN-157, E-STK-PLAN-183) | row qty is rounded to its precision; negative row qty is rejected before rounding |
| STK-R-241 | (E-STK-PLAN-209, E-STK-PLAN-210, E-STK-PLAN-452, E-STK-PLAN-401, E-STK-PLAN-451) | zero qty batch row requires bundle when warehouse has stock; serial batch fields reconciliation counts reserved serial nos |
| STK-R-242 | (E-STK-PLAN-166, E-STK-PLAN-162, E-STK-PLAN-167, E-STK-PLAN-170, E-STK-PLAN-168, E-STK-PLAN-169, E-STK-PLAN-172, E-STK-PLAN-173, E-STK-PLAN-374, E-STK-PLAN-375, E-STK-PLAN-156) | zero rate kept on a row with a selected batch bundle; form filled zero rate takes the bundle rate |
| STK-R-243 | (E-STK-PLAN-174, E-STK-PLAN-175, E-STK-PLAN-177, E-STK-PLAN-178, E-STK-PLAN-180, E-STK-PLAN-196) | blank rate on a bundle row keeps the draft difference; selected serial no out of stock has zero current qty |
| STK-R-244 | (E-STK-PLAN-163, E-STK-PLAN-164, E-STK-PLAN-159, E-STK-PLAN-160, E-STK-PLAN-390) | - |
| STK-R-245 | (E-STK-PLAN-184, E-STK-PLAN-185, E-STK-PLAN-189, E-STK-PLAN-450, E-STK-PLAN-188, E-STK-PLAN-187, E-STK-PLAN-186, E-STK-PLAN-158, E-STK-PLAN-190, E-STK-PLAN-161, E-STK-PLAN-191, E-STK-PLAN-182, E-STK-PLAN-218, E-STK-PLAN-391) | stock reco for serialized item; stock reco for batch item |
| STK-R-246 | (E-STK-PLAN-393, E-STK-PLAN-394) | backdated reconciliation cannot take batch qty a later entry used |
| STK-R-247 | (E-STK-PLAN-376, E-STK-PLAN-192, E-STK-PLAN-377, E-STK-PLAN-378, E-STK-PLAN-379, E-STK-PLAN-453, E-STK-PLAN-197, E-STK-PLAN-198, E-STK-PLAN-199, E-STK-PLAN-408, E-STK-PLAN-217) | difference amount synced with gl after repost non serialized; difference amount synced with gl after repost batched |
| STK-R-248 | (E-STK-PLAN-154, E-STK-PLAN-397, E-STK-PLAN-398, E-STK-PLAN-399, E-STK-PLAN-400, E-STK-PLAN-155, E-STK-PLAN-214, E-STK-PLAN-215, E-STK-PLAN-216) | - |
| STK-R-249 | (E-STK-PLAN-201, E-STK-PLAN-202, E-STK-PLAN-320) | queued submit saves the current version |
| STK-R-260 | (E-STK-PLAN-219, E-STK-PLAN-220, E-STK-PLAN-221, E-STK-PLAN-223, E-STK-PLAN-236, E-STK-PLAN-237, E-STK-PLAN-238, E-STK-PLAN-224, E-STK-PLAN-225, E-STK-PLAN-240) | direct entry is checked against its voucher; update status |
| STK-R-261 | (E-STK-PLAN-248, E-STK-PLAN-241, E-STK-PLAN-243, E-STK-PLAN-244, E-STK-PLAN-245, E-STK-PLAN-256, E-STK-PLAN-242) | get available qty to reserve; cant consume reserved stock |
| STK-R-262 | (E-STK-PLAN-232, E-STK-PLAN-233, E-STK-PLAN-250, E-STK-PLAN-234, E-STK-PLAN-249, E-STK-PLAN-457, E-STK-PLAN-235) | auto reserve serial and batch; second delivery from reserved serials skips delivered ones |
| STK-R-263 | (E-STK-PLAN-239) | update status; reservation summed with float noise across batches is reserved |
| STK-R-264 | (E-STK-PLAN-279, E-STK-PLAN-280, E-STK-PLAN-281, E-STK-PLAN-253, E-STK-PLAN-252, E-STK-PLAN-282, E-STK-PLAN-283, E-STK-PLAN-265, E-STK-PLAN-460, E-STK-PLAN-284, E-STK-PLAN-285, E-STK-PLAN-287) | validate stock reservation settings; stock reservation against sales order |
| STK-R-265 | (E-STK-PLAN-269, E-STK-PLAN-270, E-STK-PLAN-271, E-STK-PLAN-278) | stock reservation from pick list for product bundle; bundle component picked from two warehouses is reserved |
| STK-R-266 | (E-STK-PLAN-272, E-STK-PLAN-273, E-STK-PLAN-276, E-STK-PLAN-275, E-STK-PLAN-274) | stock reservation against production plan |
| STK-R-267 | (E-STK-PLAN-290, E-STK-PLAN-291, E-STK-PLAN-292, E-STK-PLAN-263, E-STK-PLAN-264, E-STK-PLAN-458, E-STK-PLAN-226, E-STK-PLAN-230, E-STK-PLAN-227, E-STK-PLAN-228, E-STK-PLAN-229, E-STK-PLAN-246, E-STK-PLAN-288, E-STK-PLAN-268, E-STK-PLAN-251, E-STK-PLAN-252, E-STK-PLAN-255, E-STK-PLAN-256, E-STK-PLAN-261, E-STK-PLAN-266, E-STK-PLAN-259) | batch delivery is counted once across reservations of a row; cancel gives back the qty reservation a later batch delivery filled |
| STK-R-268 | (E-STK-PLAN-323, E-STK-PLAN-325, E-STK-PLAN-328, E-STK-PLAN-329, E-STK-PLAN-462) | - |
| STK-R-269 | (E-STK-PLAN-407, E-STK-PLAN-457, E-STK-PLAN-445, E-STK-PLAN-404, E-STK-PLAN-412) | subcontracting requested qty from sales order; mr pick list qty validation |
| STK-R-300 | (E-STK-REST-005, E-STK-REST-006, E-STK-REST-075, E-STK-REST-077, E-STK-REST-078, E-STK-REST-007) | - |
| STK-R-301 | (E-STK-REST-062, E-STK-REST-065, E-STK-REST-011, E-STK-REST-013) | - |
| STK-R-302 | (E-STK-REST-070) | - |
| STK-R-303 | (E-STK-REST-079, E-STK-REST-080, E-STK-REST-082, E-STK-REST-081, E-STK-REST-083) | - |
| STK-R-304 | (E-STK-REST-087) | - |
| STK-R-310 | (E-STK-REST-091, E-STK-REST-094, E-STK-REST-026) | - |
| STK-R-311 | (E-STK-REST-097, E-STK-REST-098, E-STK-REST-099, E-STK-REST-100, E-STK-REST-102, E-STK-REST-090, E-STK-REST-039, E-STK-REST-040, E-STK-REST-046, E-STK-REST-056) | - |
| STK-R-312 | (E-STK-REST-103, E-STK-REST-106, E-STK-REST-108, E-STK-REST-110, E-STK-REST-107, E-STK-REST-111, E-STK-REST-113, E-STK-REST-114, E-STK-REST-116, E-STK-REST-117, E-STK-REST-118, E-STK-REST-119) | - |
| STK-R-313 | (E-STK-REST-121, E-STK-REST-120, E-STK-REST-122, E-STK-REST-123, E-STK-REST-124, E-STK-REST-125, E-STK-REST-126) | - |
| STK-R-314 | (E-STK-REST-104, E-STK-REST-105, E-STK-REST-129, E-STK-REST-130, E-STK-REST-132, E-STK-REST-137, E-STK-REST-141, E-STK-REST-142, E-STK-REST-144, E-STK-REST-145, E-STK-REST-146, E-STK-REST-147, E-STK-REST-150, E-STK-REST-152, E-STK-REST-154) | - |
| STK-R-400 | (E-SUBCON-107, E-SUBCON-108, E-SUBCON-109, E-SUBCON-110, E-SUBCON-111, E-SUBCON-112, E-SUBCON-114, E-SUBCON-099) | - |
| STK-R-401 | (E-SUBCON-118, E-SUBCON-119, E-SUBCON-059, E-SUBCON-060, E-SUBCON-062, E-SUBCON-091, E-SUBCON-092) | - |
| STK-R-405 | (E-SUBCON-155, E-SUBCON-158, E-SUBCON-160, E-SUBCON-161, E-SUBCON-157, E-SUBCON-162, E-SUBCON-156) | - |
| STK-R-406 | (E-SUBCON-159, E-SUBCON-164, E-SUBCON-165, E-SUBCON-166, E-SUBCON-163, E-SUBCON-167) | - |
| STK-R-407 | (E-SUBCON-175, E-SUBCON-176, E-SUBCON-172, E-SUBCON-174, E-SUBCON-173, E-SUBCON-168, E-SUBCON-169, E-SUBCON-179, E-SUBCON-180, E-SUBCON-181, E-SUBCON-182, E-SUBCON-183, E-SUBCON-177, E-SUBCON-185, E-SUBCON-171, E-SUBCON-065, E-SUBCON-066, E-SUBCON-070, E-SUBCON-071, E-SUBCON-072, E-SUBCON-073) | - |
| STK-R-410 | (E-SUBCON-201, E-SUBCON-292, E-SUBCON-293, E-SUBCON-198, E-SUBCON-199, E-SUBCON-204, E-SUBCON-207, E-SUBCON-209, E-SUBCON-215, E-SUBCON-269, E-SUBCON-202, E-SUBCON-203, E-SUBCON-268, E-SUBCON-270, E-SUBCON-271, E-SUBCON-082, E-SUBCON-083) | receipt refuses orders in different currencies; receipt refuses orders with different taxes |
| STK-R-412 | (E-SUBCON-217, E-SUBCON-187, E-SUBCON-188, E-SUBCON-189, E-SUBCON-085, E-SUBCON-086, E-SUBCON-087, E-SUBCON-208, E-SUBCON-220, E-SUBCON-221, E-SUBCON-088, E-SUBCON-089, E-SUBCON-090) | - |
| STK-R-413 | (E-SUBCON-222, E-SUBCON-239, E-SUBCON-234, E-SUBCON-233, E-SUBCON-236, E-SUBCON-232, E-SUBCON-237, E-SUBCON-229, E-SUBCON-238, E-SUBCON-224, E-SUBCON-225, E-SUBCON-226, E-SUBCON-315, E-SUBCON-228, E-SUBCON-230, E-SUBCON-231, E-SUBCON-261, E-SUBCON-262) | partial returns add up to the received secondary qty; fractional secondary qty in whole number uom |
| STK-R-414 | (E-SUBCON-242, E-SUBCON-258, E-SUBCON-241, E-SUBCON-243, E-SUBCON-257, E-SUBCON-244, E-SUBCON-245, E-SUBCON-246, E-SUBCON-247, E-SUBCON-248, E-SUBCON-249, E-SUBCON-250, E-SUBCON-251, E-SUBCON-252, E-SUBCON-253, E-SUBCON-254, E-SUBCON-255, E-SUBCON-256) | amount based split uses the qty saved; resave keeps amount based split with a co product |
| STK-R-415 | (E-SUBCON-259, E-SUBCON-260, E-SUBCON-264, E-SUBCON-265, E-SUBCON-263, E-SUBCON-266, E-SUBCON-267) | available qty for consumption; value short of the receipt amount is a stock adjustment loss |
| STK-R-417 | (E-SUBCON-204, E-SUBCON-207, E-SUBCON-200, E-SUBCON-205, E-SUBCON-206) | - |
| STK-R-418 | (E-SUBCON-274, E-SUBCON-275, E-SUBCON-276, E-SUBCON-278, E-SUBCON-279, E-SUBCON-280, E-SUBCON-277) | subcontracting receipt gl entry; subcontracting receipt no gl entry |
| STK-R-419 | (E-SUBCON-273, E-SUBCON-272, E-SUBCON-078) | full return with secondary items marks the receipt returned; full return of receipt with process loss marks it returned |
| STK-R-420 | (E-SUBCON-285, E-SUBCON-286, E-SUBCON-292, E-SUBCON-287, E-SUBCON-289, E-SUBCON-290, E-SUBCON-281, E-SUBCON-291, E-SUBCON-214, E-SUBCON-195) | purchase receipt only once from submitted receipt; receipt refuses orders in different currencies |
| STK-R-430 | (E-SUBCON-122, E-SUBCON-124, E-SUBCON-125, E-SUBCON-126, E-SUBCON-093, E-SUBCON-121, E-SUBCON-127, E-SUBCON-091, E-SUBCON-128) | - |
| STK-R-431 | (E-SUBCON-130, E-SUBCON-133, E-SUBCON-131, E-SUBCON-132, E-SUBCON-153, E-SUBCON-095, E-SUBCON-096, E-SUBCON-097) | - |
| STK-R-432 | (E-SUBCON-135, E-SUBCON-136, E-SUBCON-137, E-SUBCON-134, E-SUBCON-140, E-SUBCON-141, E-SUBCON-143, E-SUBCON-145, E-SUBCON-146, E-SUBCON-148) | - |
