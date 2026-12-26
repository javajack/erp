# Stock ledger, valuation, bins, reposting and closing

**E-STK-LEDGER · Independent audit · 26 December 2026 · Round 1**

Of 70 sampled rules, **25 need correction**, including **15 high-severity findings**. The most consequential omissions affect how far a backdated change propagates, which rate a movement uses and what gets written when a balance disappears.

## Results

| Rule verdict | High | Medium | Low | None | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| faithful | 0 | 0 | 0 | 45 | 45 |
| incomplete | 13 | 8 | 0 | 0 | 21 |
| inaccurate | 2 | 2 | 0 | 0 | 4 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |
| Total | 15 | 10 | 0 | 45 | 70 |

The sample has zero dispositions, so there are zero agreements and zero disagreements. The six function reviews are separate from the verdict counts. The [line-by-line audit records](E-STK-LEDGER.audit.jsonl) give the evidence, corrections and behaviour inventories.

## Recurring errors

- **A helper can change the result.** Rule 038 omits the replacement of an invalid supplied fiscal year. Rule 329 omits a reset that can clear an existing bin. Rule 318 misses the document total and current row values refreshed alongside the detail difference.
- **The order of checks matters.** Rule 311 overlooks the earlier supplied-material branch. Rule 342 omits when a batch result of zero takes precedence over bundle valuation. Rule 115 omits the completed-reference test for skipping accounting work.
- **The prose sometimes omits the point at which rounding changes state.** Rule 422 describes floating conversion while omitting the forced zero value at rounded zero units. The replay rules also leave out the raw queue rate used when the entire balance is in the queue.
- **Some gaps overlap.** Rules 025 and 394 cover complementary parts of the same planned-quantity calculation. Read together they supply the key conditions. The counts measure individual records and do not imply 15 independent defects in ERPNext.

## Function coverage

| Function | Compared rule suffixes | Behaviours | Missing |
| --- | --- | ---: | ---: |
| `validate_reserved_batch_nos` | 358 | 13 | 4 |
| `repost_future_sle` | 251, 252 | 28 | 9 |
| `get_sle_against_current_voucher` | 331, 346 | 13 | 2 |
| `get_incoming_rate` | 149, 150 | 12 | 2 |
| `StockClosing.get_stock_closing_balance` | 092 | 11 | 3 |
| `value_ledger_entry` | 187, 188 | 27 | 9 |
| **Total** | | **104** | **29** |

Each numbered item in a function note and each missing-list entry counts once. Closely related fields in one operation are grouped. Missing means absent from the assigned rules. Other package rules may cover the same behaviour.

One reservation detail deserves attention. In `stock_ledger.py` 3618–3635 the validator subtracts reserved units from automatic availability. The provider already applies negative reservation quantities (`doctype/serial_and_batch_bundle/serial_and_batch_bundle.py` 3779–3797 and 3863–3890). For example, with ten eligible units and six reserved, absent other adjustments, availability can be four. The validator then computes a two-unit shortfall. This is a static reading of the two steps.

## High-severity findings

### E-STK-LEDGER-025 · Remaining production

**incomplete · high**

[stock_balance.py](../../../sources/erpnext/erpnext/stock/stock_balance.py#L258) 258–276

262 delegates the loss deduction. Work Order 3978–3979 makes it zero for Manufactured Qty. The term “counted process loss” leaves this stock-affecting switch unspecified. Rule 394 supplies the exception separately.

**Corrected rule**

For submitted work orders for this item and finished-goods warehouse outside Stopped, Completed and Closed, subtract production and, unless completion is based on Manufactured Qty, process loss from target. Sum positive remainders and return a float or zero.

### E-STK-LEDGER-063 · Rebuild audit expectations

**incomplete · high**

[stock_ledger_audit.py](../../../sources/erpnext/erpnext/stock/stock_ledger_audit.py#L99) 99–117, 119–131 · [stock_ledger_invariant_check.py](../../../sources/erpnext/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L55) 55–101

Audit 115–117 return the first failed row. Invariant Check 60–70 and 100–101 use the item’s valuation method in company context, batch pricing and precisions to add queue tests. The stated gaps alone miss a corrupt queue even when running totals agree (114–155).

**Corrected rule**

Seed the active pair from its latest pre-start balance or zero and accumulate active movements and value changes from the start in ascending posting time and creation order, reversing that order for the opening lookup. For nonadjustment reconciliations without batch or bundle replace units from detail or recorded balance if null. Compute signed issue cost per unit and recorded versus expected quantity, cumulative versus recorded value and recorded versus implied rate gaps. Outside Moving Average, exclude bundled, serialized and separately valued batch rows from queue checks. Compare queue quantity and value and, for consecutive queue rows, change in currency-rounded queue values against ledger change. Return the first row whose quantity gaps fail at float precision (default three), value gaps fail at stock-value precision or absolute rate gap times absolute units reaches a currency step. A missing or zero implied rate leaves the rate gap unset.

### E-STK-LEDGER-095 · Order request validation

**inaccurate · high**

[repost_item_valuation.py](../../../sources/erpnext/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L108) 108–122, 358–359

110–112 check the source type before deriving company. The accounting-only validator rejects GL Entry at 135–146. The later reset always enables negative stock (361–366), which “resets fields” misses. The freeze checks at 333–359 include role exceptions. See 148–209, 211–269, 286–319 and 374–390 for supporting checks and defaults.

**Corrected rule**

Use the current time only for a null time and require the posting date. Clear accounting-only mode outside Transaction and reject accounting-only GL Entry before checking write access and deriving company. Outside accounting-only mode require stock updates on purchase and sales invoices. Limit rate recalculation to Transaction requests for purchase receipts or stock-updating purchase invoices. Check period and stock closing dates inclusively and validate applicable accounting periods. For perpetual inventory outside accounting-only work, reject nonexempt closed-period exposure on active affected pairs from the posting instant inclusive, excluding the named voucher when given. Prepare status without writing, defaulting to Queued. Clear item and warehouse for Transaction and always enable negative stock. Enforce inclusive account and stock freeze dates and stock age limits, allowing the respective role exceptions and warning on an account override (333–359 and stock_ledger_entry.py 453–479). Disable recreation outside Transaction and reject recreation for serial or batch items, including items on active submitted bundles.

### E-STK-LEDGER-115 · Skip covered later work

**incomplete · high**

[repost_item_valuation.py](../../../sources/erpnext/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L477) 477–502, 504–505, 507–508, 447–467, 469–475 · [stock_ledger.py](../../../sources/erpnext/erpnext/stock/stock_ledger.py#L578) 578–581

477–508 and Stock Ledger 578–581 support the pair cutoff. The separately cited accounting branch at 447–475 only skips submitted queued accounting-only transactions for this voucher with a set reference whose request is Completed. Omitting the reference check risks skipping needed accounting work.

**Corrected rule**

For accounting-only work, skip submitted Queued accounting-only Transaction requests for the same voucher type and number only when a reference exists and its request is Completed, then return. Otherwise only Item and Warehouse work skips other submitted Queued same-pair requests strictly later in posting time and created by the run start or now if unset. A truthy coverage end additionally requires skipping unchanged entries enabled and posting strictly before that end.

### E-STK-LEDGER-311 · Price return movements

**incomplete · high**

[stock_ledger.py](../../../sources/erpnext/erpnext/stock/stock_ledger.py#L2153) 2153–2202, 2268–2290

2153 follows the prior branch at 2150–2151. Positive Subcontracting Receipt rows with a dependent detail use supplied-item pricing first (2241–2253). Applying the general return rule there can change the material value.

**Corrected rule**

First price positive dependent Subcontracting Receipt rows from the supplied item. For remaining returns of Purchase Receipts, Purchase Invoices, Delivery Notes, Sales Invoices and Subcontracting Receipts, Moving Average with skipped or absent tracking uses running rate, then the previous rate strictly before posting excluding the voucher, then fallback only for null. Delivery Notes and Sales Invoices retry a falsy result with return pricing. Outside this average path use zero for skipped-tracking issues and return pricing otherwise. Write a positive bundled sales return rate to the voucher detail’s incoming rate.

### E-STK-LEDGER-318 · Refresh reconciliation difference

**incomplete · high**

[stock_ledger.py](../../../sources/erpnext/erpnext/stock/stock_ledger.py#L2426) 2426–2433

2427–2433 delegate more than a detail difference. stock_reconciliation.py 1448–1461 and 1463–1489 also refresh row amounts and current quantities and rates, persist a rounded document total and handle adjustment documents separately.

**Corrected rule**

Lock the reconciliation and pass its detail identifier to the ledger refresh. Adjustment documents use their dedicated routine. Otherwise refresh the selected row or all rows if the identifier is null, including ordinary current quantity, rate, amounts and differences, then save the rounded sum of all row differences without advancing modification time.

### E-STK-LEDGER-329 · Refresh bins after valuation

**incomplete · high**

[stock_ledger.py](../../../sources/erpnext/erpnext/stock/stock_ledger.py#L2697) 2697–2707, 2709–2723

2697–2723 describe both write paths but the last call does more than check. At 2725–2740 it can overwrite an existing original bin’s quantity, value and rate with zeros. The unqualified rate-preservation condition misses this reset.

**Corrected rule**

Directly write actual quantity and value to the resolved bin and include a non-null rate. For every cached pair write float values through the projection updater with the same rate guard. If both original keys exist, that pair was absent from the cache and no active ledger entry remains, reset an existing bin’s quantity, value and rate to zero through the projection updater.

### E-STK-LEDGER-342 · Try bundle valuation

**incomplete · high**

[stock_ledger.py](../../../sources/erpnext/erpnext/stock/stock_ledger.py#L3050) 3050–3091, 3093–3113

3067–3091 implement a material precedence rule described only as an earlier lookup. A batch setting gates an aggregate over active rows with conditional voucher and time exclusions. Even a zero result wins over the bundle at 3094–3113.

**Corrected rule**

Default company from the warehouse. For a warehouse and batch enabled for batchwise valuation, divide summed value changes by summed signed units for active matching rows. If a voucher number is supplied exclude that type-number combination. With a timestamp include earlier rows and equal-time rows only before the supplied creation, or all ties without creation (3041–3047). Return any non-null result. Otherwise, with warehouse and bundle, return batch-provider pricing for negative absolute bundle quantity at the bundle’s own timestamp. The provider substitutes summed availability for zero movement and returns zero if still zero, otherwise absolute value change per unit (serial_batch_bundle.py 1143–1157).

### E-STK-LEDGER-351 · Find the next reconciliation

**incomplete · high**

[stock_ledger.py](../../../sources/erpnext/erpnext/stock/stock_ledger.py#L3357) 3357–3370, 3373–3412, 3415–3416

3409–3410 invoke a second filter whose definition matters for the cutoff. At 3419–3450 only ordinary unbatched resets or reconciliations covering a current batch directly or in a warehouse bundle qualify.

**Corrected rule**

Find the first active reconciliation of the pair with another voucher number ordered by posting time and creation. Use strict tuple order with creation, otherwise inclusive time. Force the index and lock on MariaDB. If that first row is batch-marked, repeat allowing rows with neither batch tracking nor batch number, plus rows matching any current direct or bundled batch directly or via a reconciliation child in the warehouse. The second search can yield no cutoff.

### E-STK-LEDGER-385 · Define movement records

**incomplete · high**

[stock_ledger_entry.py](../../../sources/erpnext/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L43) 43–85 · [stock_ledger_entry.json](../../../sources/erpnext/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L3) 3–151, 152–281, 302–362

The basic types match controller 43–85 and JSON 3–269. JSON 271–276 and 303–343 also define cancellation, recalculation, tracking, adjustment and automatic-bundle flags and defaults. Losing the adjustment marker can turn a movement into an asserted balance (Stock Ledger 1629–1643).

**Corrected rule**

Use hash naming, copying, bulk edit and hidden toolbar. Store item, warehouse, posting date, time and instant, company, fiscal year, project, dynamic voucher and detail, dependency, serial, batch, bundle, stock unit, float movement and balance, company-currency rates and values and a read-only queue hidden in print. Default cancellation, recalculation, tracking, adjustment and automatic-bundle checks to zero. Fetch tracking flags from Item. Hide cancellation from reports, keep recalculation read-only and uncopied and condition the automatic flag display on the bundle. Schema fields lack mandatory and submission flags. Controller validation separately requires key fields and movement outside reconciliation (319–326).

### E-STK-LEDGER-394 · Count losses toward production

**incomplete · high**

[stock_balance.py](../../../sources/erpnext/erpnext/stock/stock_balance.py#L258) 258–276 · [work_order.py](../../../sources/erpnext/erpnext/manufacturing/doctype/work_order/work_order.py#L3978) 3978–3979

Work Order 3978–3979 supports the loss formula. Stock Balance 267–271 also restricts the sum to positive remainders for eligible orders. “In all other cases” leaves the status, pair and positive remainder filters out. Rule 025 supplies those limits separately.

**Corrected rule**

Include only submitted work orders for the production item and finished-goods warehouse outside Stopped, Completed and Closed. Deduct production from target and deduct process loss unless the completion basis is Manufactured Qty. Sum only positive balances and convert to a float or zero.

### E-STK-LEDGER-397 · Finalize bundle state

**inaccurate · high**

[stock_ledger_entry.py](../../../sources/erpnext/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L309) 309–317 · [serial_batch_bundle.py](../../../sources/erpnext/erpnext/stock/serial_batch_bundle.py#L90) 90–95, 518–553, 555–561, 563–583, 585–593

Entry 298–317 bypass bundle processing for landed cost but still invoke final validation. Bundle 542–553 call serial helpers, yet 598–612 skip status writes for positive auto-created bundles or absent serials and use latest history for positive reconciliations. The blanket update claim is false. 487–516 also change voucher-wide cancellation flags. See 273–310 for quantity validation.

**Corrected rule**

After the stock freeze check, return for the test bypass or an adjustment without a bundle. Landed-cost rows skip processing and proceed directly to final validation. For other rows process tracking, delink on cancellation and flag voucher bundles and children cancelled except protected POS-linked or consolidated sales and Asset Repair stock entries. With tracking present, align a draft bundle’s supplied detail, check nonzero movement direction and quantity at bundle precision, submit ignoring voucher validation and reject remaining draft children on active entries. Skip serial status and warehouse writes on positive auto-created bundles or absent serials. Ordinary serial updates set company, sales-issue customer or none, and delivery warranty details where configured, clearing warranty for other statuses (617–650). Positive reconciliations use each serial’s latest active history. Assign batches on positive dual-tracked movements. Cancel linked submitted bundles on cancellation subject to the same protections. Final validation skips cancelled entries. For active entries synchronize tracking flags, reject templates and nonstock items and require a bundle exactly when tracked (328–366).

### E-STK-LEDGER-407 · Price missing legacy serials

**incomplete · high**

[utils.py](../../../sources/erpnext/erpnext/stock/utils.py#L484) 484–494 · [serial_batch_bundle.py](../../../sources/erpnext/erpnext/stock/serial_batch_bundle.py#L796) 796–807 · [deprecated_serial_batch.py](../../../sources/erpnext/erpnext/stock/deprecated_serial_batch.py#L46) 46–58, 66–103, 105–130

Utils 484–494 require nonblank serial text, no bundle and enabled serial valuation. Bundle 785–807 bypasses serial lookup entirely on positive quantities and treats only missing or null rates as unmatched. Deprecated 73–101 also derive a missing posting instant. These gates are absent.

**Corrected rule**

On the direct path outside Standard Cost with serial text, no bundle and serial pricing enabled, copy quantity and parse serials. Positive quantities use the bundle total lookup. Otherwise accumulate known rates including zero. For serials with null or missing rates on uncancelled rows, prefer a truthy same-company purchase rate from the lowercased lookup unless both repost and the do_not_fetch_incoming_rate_from_serial_no setting apply. If that purchase rate is unavailable or bypassed on an active row, use the latest active positive whole-line match with a null bundle for item, company and warehouse through the supplied or combined posting instant, breaking ties by newest creation. Add the running per-serial rates and ignore misses. Return the absolute value change per unit, with a zero result for a zero-unit reconciliation (883–887).

### E-STK-LEDGER-421 · Build pooled batch totals

**incomplete · high**

[utils.py](../../../sources/erpnext/erpnext/stock/utils.py#L468) 468–482 · [serial_batch_bundle.py](../../../sources/erpnext/erpnext/stock/serial_batch_bundle.py#L957) 957–959 · [deprecated_serial_batch.py](../../../sources/erpnext/erpnext/stock/deprecated_serial_batch.py#L318) 318–384, 440–531

Utils 443–482 and Bundle 940–959 gate this path by tracking, settings and movement sign. Deprecated 367–384, 512–531 and 538–546 tie separate pools to a specific Stock Settings switch. The final warehouse overwrite covers every availability key, including zero balances. 210–248 also write back eligible child rates and value changes. The fallback tests are at 250–290. Bundle 1160–1175 normally groups children without their names.

**Corrected rule**

When neither Standard Cost nor the preceding serial branch applies, enter bundled batch pricing for batch-tracked items with tracking valuation enabled if the global disable switch is off or a selected batch is marked for batchwise valuation. Copy requested units to movement and use bundle amount for receipts. For nonpositive movements with pooled batches, lock and group active matching legacy and submitted inward or outward child rows. Exclude the named row from legacy history and the current bundle and Pick Lists from child history. Use earlier postings and earlier creation ties, resolving child ties by active ledger creation and adding a millisecond to the strict bound if no creation exists. Accumulate availability. Only Moving Average with do_not_use_batchwise_valuation off sums separate unflagged batch values and units. Otherwise legacy nonzero balances use prior warehouse figures and the child pass overwrites every availability key from prior history when present. Use value per unit only with positive value and units, otherwise try the warehouse net of separately priced batches, then the full warehouse, requiring positive value and units, then zero. Apply signed changes. Write the change and absolute rate only for a bundle child with a name. The default grouped lookup supplies no name.

### E-STK-LEDGER-422 · Convert and round ledger numbers

**incomplete · high**

[stock_ledger.py](../../../sources/erpnext/erpnext/stock/stock_ledger.py#L1664) 1664–1679 · [data.py](../../../sources/frappe/frappe/utils/data.py#L1148) 1148–1163, 1242–1260

Data 1148–1163 and 1242–1260 support conversion and exception handling. Stock Ledger 1665–1679 also zeroes value at rounded zero units, clears incoming rate on issues, computes the change and advances the stored baseline. None of those ledger effects appears in the rule.

**Corrected rule**

Convert null to zero, strip string commas, and round at supplied integer precision using explicit, system or legacy banker choice in order. Propagate invalid methods and zero other conversion failures. Round stock value at currency precision, force it to zero when units round to zero at float precision, clear incoming rate for negative movement, calculate the change from prior value and advance that baseline. Assign rounded units, valuation rate, value and serialized queue to the entry.

## Scope and method

I reviewed the 70 sampled records from the 425-rule population against local ERPNext revision `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35` and the cited local Frappe helpers at `1e59ebb8121933131de8bea83d58e8e6c80ac43b`. I read each cited range, checked surrounding branches and followed calls that determine the result. I compared the six complete functions with their assigned records in [the package rules](../rules/E-STK-LEDGER.jsonl). No application code was executed or imported.

A rule can cite the right operation and still omit a condition needed to implement it. I treated those gaps as incomplete and reserved inaccurate for conflicting claims, including structured fields. I read the absolute value in rule 164 as applying to the entire quotient. High severity reflects a risk to money, stock or compliance. Medium covers narrower cases. The findings concern the knowledge base and do not establish runtime failures.
