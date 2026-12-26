---
title: "Inventory core (part 4)"
description: "Requirements for serial numbers, batches, bundles and transaction stock controls."
sidebar:
  order: 13
---

## 4. Requirements (continued): serial numbers, batches and transaction controls

### 4.19 Batches

#### INV-R-086 Batch identity
A batch must belong to one stock item with batch tracking, have a unique identifier that is never copied, and keep its item fixed ([E-STK-SERIAL-001](/kb/rules/e-stk-serial-1/#e-stk-serial-001), [E-STK-SERIAL-015](/kb/rules/e-stk-serial-1/#e-stk-serial-015)). Without a supplied identifier the item must allow automatic batch creation ([E-STK-SERIAL-011](/kb/rules/e-stk-serial-1/#e-stk-serial-011)). Names come from the item series, else the global series when enabled (prefix BATCH- by default, five digits), else the first seven characters of a random hash in upper case, retried until unused ([E-STK-SERIAL-012](/kb/rules/e-stk-serial-1/#e-stk-serial-012), [E-STK-SERIAL-013](/kb/rules/e-stk-serial-1/#e-stk-serial-013)).

#### INV-R-087 Batch dates
A missing manufacture date must be taken from the source document's posting date or today; an item with expiry must derive a missing expiry as manufacture date plus shelf life days and refuse if it still has none; expiry must not precede manufacture (equal is allowed) ([E-STK-SERIAL-018](/kb/rules/e-stk-serial-1/#e-stk-serial-018), [E-STK-SERIAL-019](/kb/rules/e-stk-serial-1/#e-stk-serial-019)).

#### INV-R-088 Batch valuation policy is fixed at creation
A new batch must be valued individually unless the method is Moving Average and pooled valuation is switched on; existing batches do not change ([E-STK-SERIAL-017](/kb/rules/e-stk-serial-1/#e-stk-serial-017)).

#### INV-R-089 Disabled and expired batches
On non-consolidated documents (sales and purchase invoices only when they update stock), a disabled batch, or a batch expired strictly before the posting date, must be refused; disabled is checked first and expiry on the posting date passes ([E-CTL-STOCK-019](/kb/rules/e-ctl-stock-1/#e-ctl-stock-019), [E-CTL-STOCK-021](/kb/rules/e-ctl-stock-1/#e-ctl-stock-021)). A batch typed on a line with positive quantity is checked in either direction, returns included ([E-CTL-STOCK-020](/kb/rules/e-ctl-stock-1/#e-ctl-stock-020)). Outward bundles are screened except on returns ([E-CTL-STOCK-022](/kb/rules/e-ctl-stock-1/#e-ctl-stock-022), [E-CTL-STOCK-188](/kb/rules/e-ctl-stock-2/#e-ctl-stock-188)). Material Issue and Material Transfer stock entries skip the expiry check only ([E-CTL-STOCK-020](/kb/rules/e-ctl-stock-1/#e-ctl-stock-020), [E-STK-SERIAL-316](/kb/rules/e-stk-serial-3/#e-stk-serial-316), [E-STK-SERIAL-317](/kb/rules/e-stk-serial-3/#e-stk-serial-317)).
- A subcontracting receipt also checks its supplied rows at submission, for disabled batches only ([E-CTL-STOCK-022](/kb/rules/e-ctl-stock-1/#e-ctl-stock-022)).

#### INV-R-090 Batch total quantity
The system must keep a total quantity per batch, changed under a row lock by the voucher's signed batch quantities rounded at batch quantity precision, reversed on cancellation. A negative result must be refused except for landed cost revaluation; negative-stock switches do not override this check ([E-STK-SERIAL-121](/kb/rules/e-stk-serial-2/#e-stk-serial-121), [E-STK-LEDGER-447](/kb/rules/e-stk-ledger-4/#e-stk-ledger-447), [E-CTL-STOCK-089](/kb/rules/e-ctl-stock-1/#e-ctl-stock-089)). A recount on demand must set it to the sum of current stock levels, ignoring reservations ([E-STK-SERIAL-020](/kb/rules/e-stk-serial-1/#e-stk-serial-020)).

#### INV-R-091 Batch availability over time
An outward batch movement, unless permitted by the batch's own flag or the global batch switch, must be refused if any running balance at or after its posting instant would be negative at entry quantity precision, even if later receipts recover it ([E-STK-SERIAL-201](/kb/rules/e-stk-serial-2/#e-stk-serial-201), [E-STK-SERIAL-203](/kb/rules/e-stk-serial-2/#e-stk-serial-203), [E-STK-SERIAL-204](/kb/rules/e-stk-serial-2/#e-stk-serial-204), [E-CTL-STOCK-049](/kb/rules/e-ctl-stock-1/#e-ctl-stock-049)). On submission of stock entries and reconciliations the check must run after all of the voucher's own movements are posted ([E-STK-SERIAL-334](/kb/rules/e-stk-serial-3/#e-stk-serial-334)).

#### INV-R-092 Valuation-time batch deficit
When pricing an issue of a batch item without serials, each entry's available quantity before the posting time, plus its own signed quantity when submitted, must not be negative unless negative stock is allowed; the only exception is an outward reconciliation whose counted quantity equals the deficit ([E-STK-SERIAL-154](/kb/rules/e-stk-serial-2/#e-stk-serial-154)).

#### INV-R-093 Splitting a batch
A split must create the destination batch (copying dates, supplier and valuation switch, though new-batch rules can reset the switch) and submit a repack of the same item and warehouse moving the quantity; insufficient stock must refuse it ([E-STK-SERIAL-023](/kb/rules/e-stk-serial-1/#e-stk-serial-023), [E-STK-SERIAL-024](/kb/rules/e-stk-serial-1/#e-stk-serial-024), [E-STK-SERIAL-025](/kb/rules/e-stk-serial-1/#e-stk-serial-025)). The destination takes the remaining consumed cost ([E-STK-SERIAL-326](/kb/rules/e-stk-serial-3/#e-stk-serial-326), [E-STK-SERIAL-327](/kb/rules/e-stk-serial-3/#e-stk-serial-327)).
- Without a new batch identifier, a split of an item with automatic batch creation off is refused ([E-STK-SERIAL-023](/kb/rules/e-stk-serial-1/#e-stk-serial-023)).

### 4.20 Serial numbers

#### INV-R-094 Serial identity
A serial number is a unique record with a required item and a company fixed at creation; it holds warehouse, batch, customer, status, maintenance status, incoming rate and warranty ([E-STK-SERIAL-003](/kb/rules/e-stk-serial-1/#e-stk-serial-003), [E-STK-SERIAL-004](/kb/rules/e-stk-serial-1/#e-stk-serial-004)).

#### INV-R-095 Stock-managed serial fields
A serial's item, warehouse, batch, status, company, customer and purchase rate must change only through stock movements, and a warehouse cannot be set by hand on a new serial ([E-STK-SERIAL-031](/kb/rules/e-stk-serial-1/#e-stk-serial-031), [E-STK-SERIAL-032](/kb/rules/e-stk-serial-1/#e-stk-serial-032)). A serial used by uncancelled stock ledger text must not be deletable ([E-STK-SERIAL-035](/kb/rules/e-stk-serial-1/#e-stk-serial-035)).

#### INV-R-096 Serial status
Status must be derived from movements: a positive movement into a warehouse makes it Active; otherwise Inactive, Delivered for negative non-purchase movements, Consumed for stock entry Manufacture, Material Issue, Repack and consumption for manufacture, Inactive for Disassemble and Material Receipt issues and for purchase returns; cancellation of a negative reconciliation or consumption issue resets it to Inactive, as does cancellation of the voucher that first created it when the serial is left with no warehouse ([E-STK-SERIAL-058](/kb/rules/e-stk-serial-1/#e-stk-serial-058), [E-STK-SERIAL-059](/kb/rules/e-stk-serial-1/#e-stk-serial-059)).

#### INV-R-097 Ownership, warranty and coverage
Each movement must update company, warehouse (only when positive) and customer (only on negative sales invoice or delivery). When the status becomes Delivered and the item has a warranty period, expiry = posting date + days (without a period it is left unchanged); other statuses clear it ([E-STK-SERIAL-078](/kb/rules/e-stk-serial-1/#e-stk-serial-078), [E-STK-SERIAL-079](/kb/rules/e-stk-serial-1/#e-stk-serial-079)). Maintenance status must be derived from warranty and contract dates (current warranty before current contract, current cover before expired, an expired contract before an expired warranty; cleared when both dates are absent), today counting as covered, and be refreshed daily once a date has passed ([E-STK-SERIAL-033](/kb/rules/e-stk-serial-1/#e-stk-serial-033), [E-STK-SERIAL-034](/kb/rules/e-stk-serial-1/#e-stk-serial-034)).

#### INV-R-098 Reconciliation recovery of serials
For positive reconciliation movements the serial status and location must be taken from its latest live movement, not only the current one ([E-STK-SERIAL-077](/kb/rules/e-stk-serial-1/#e-stk-serial-077), [E-STK-SERIAL-080](/kb/rules/e-stk-serial-1/#e-stk-serial-080)).
- Automatically created positive movements of serial items do not update serial status or location ([E-STK-SERIAL-077](/kb/rules/e-stk-serial-1/#e-stk-serial-077)).

#### INV-R-099 Source document of a serial or batch
The first incoming bundle must record its voucher as the source of its serials and batches (only if empty), and cancellation must clear a matching source only ([E-STK-SERIAL-199](/kb/rules/e-stk-serial-2/#e-stk-serial-199), [E-STK-SERIAL-202](/kb/rules/e-stk-serial-2/#e-stk-serial-202)).

#### INV-R-100 Serial number generation
Serials must be generated from the item's serial series (refused without one), in a contiguous block of the integer part of the quantity, with the counter locked and advanced atomically; a collision must refuse the whole operation and not advance the counter ([E-STK-SERIAL-116](/kb/rules/e-stk-serial-1/#e-stk-serial-116), [E-STK-SERIAL-117](/kb/rules/e-stk-serial-1/#e-stk-serial-117), [E-STK-SERIAL-118](/kb/rules/e-stk-serial-1/#e-stk-serial-118), [E-STK-SERIAL-322](/kb/rules/e-stk-serial-3/#e-stk-serial-322)). The series expansion supports date, fiscal year, company and document field parts ([E-STK-SERIAL-320](/kb/rules/e-stk-serial-3/#e-stk-serial-320), [E-STK-SERIAL-342](/kb/rules/e-stk-serial-3/#e-stk-serial-342)).

### 4.21 Serial and batch bundles

A bundle lists which serials and batches a single movement of one voucher line carries. It is inward or outward and has draft, submitted and cancelled states.

#### INV-R-101 Bundle prerequisites and content
A bundle requires the global tracking switch and an item with tracking ([E-STK-SERIAL-125](/kb/rules/e-stk-serial-2/#e-stk-serial-125), [E-STK-SERIAL-180](/kb/rules/e-stk-serial-2/#e-stk-serial-180)). Each entry needs a serial when the item is serial tracked and a batch when batch tracked; batch-only entries need a quantity (except inward reconciliation). Identifiers must belong to the item, a serial's batch must match on outward bundles, and serials (or batches on unserialized rows) must not repeat ([E-STK-SERIAL-181](/kb/rules/e-stk-serial-2/#e-stk-serial-181), [E-STK-SERIAL-182](/kb/rules/e-stk-serial-2/#e-stk-serial-182), [E-STK-SERIAL-183](/kb/rules/e-stk-serial-2/#e-stk-serial-183), [E-STK-SERIAL-184](/kb/rules/e-stk-serial-2/#e-stk-serial-184), [E-STK-SERIAL-185](/kb/rules/e-stk-serial-2/#e-stk-serial-185)).

#### INV-R-102 Quantities and signs
A serial entry counts at most 1; other entries take their magnitude; outward bundles store negative quantities and values; the total is the unrounded sum ([E-STK-SERIAL-149](/kb/rules/e-stk-serial-2/#e-stk-serial-149)). The total must match the voucher line quantity in stock units within 0.01 and the ledger quantity exactly at total quantity precision ([E-STK-SERIAL-170](/kb/rules/e-stk-serial-2/#e-stk-serial-170), [E-STK-SERIAL-171](/kb/rules/e-stk-serial-2/#e-stk-serial-171), [E-STK-SERIAL-067](/kb/rules/e-stk-serial-1/#e-stk-serial-067)).

#### INV-R-103 Submission preconditions
Submission must require a voucher number and, when the voucher is already submitted, a ledger entry linking it; all entries submitted; returned identifiers and quantities valid. The ledger-link requirement does not apply when voucher validation is bypassed, or for installation notes, job cards, maintenance schedules, pick lists and point-of-sale invoices. At submission the voucher must exist and, unless bypassed, be submitted ([E-STK-SERIAL-195](/kb/rules/e-stk-serial-2/#e-stk-serial-195), [E-STK-SERIAL-196](/kb/rules/e-stk-serial-2/#e-stk-serial-196), [E-STK-SERIAL-197](/kb/rules/e-stk-serial-2/#e-stk-serial-197), [E-STK-SERIAL-163](/kb/rules/e-stk-serial-2/#e-stk-serial-163)). A bundle owned by another draft voucher or already posted must not be reused ([E-STK-SERIAL-162](/kb/rules/e-stk-serial-2/#e-stk-serial-162), [E-STK-SERIAL-312](/kb/rules/e-stk-serial-3/#e-stk-serial-312), [E-CTL-STOCK-010](/kb/rules/e-ctl-stock-1/#e-ctl-stock-010)), and its company, and for an outward bundle outside internal transfers its warehouse, must match the voucher line; at posting it must match the item, warehouse and voucher number of the ledger entry ([E-STK-SERIAL-073](/kb/rules/e-stk-serial-1/#e-stk-serial-073), [E-STK-SERIAL-313](/kb/rules/e-stk-serial-3/#e-stk-serial-313), [E-STK-SERIAL-314](/kb/rules/e-stk-serial-3/#e-stk-serial-314), [E-CTL-STOCK-004](/kb/rules/e-ctl-stock-1/#e-ctl-stock-004), [E-CTL-STOCK-005](/kb/rules/e-ctl-stock-1/#e-ctl-stock-005)).

#### INV-R-104 Serial availability
An outward serial must be available in the warehouse, not reserved by another document and not held by another point of sale invoice ([E-STK-SERIAL-131](/kb/rules/e-stk-serial-2/#e-stk-serial-131)). A serial already in stock must not be received again ([E-STK-SERIAL-132](/kb/rules/e-stk-serial-2/#e-stk-serial-132)); duplicates across bundles of one line must be refused ([E-STK-SERIAL-134](/kb/rules/e-stk-serial-2/#e-stk-serial-134)). When the reuse setting is off, a serial issued before must not be received again on a purchase receipt, purchase invoice or stock entry, except for transfer purposes and serials issued on the same voucher ([E-STK-SERIAL-128](/kb/rules/e-stk-serial-2/#e-stk-serial-128)). Delivered serials must not be received as manufacturing or repack output ([E-STK-SERIAL-133](/kb/rules/e-stk-serial-2/#e-stk-serial-133)).

#### INV-R-105 Protect later movements
A back-dated or cancelled movement must be refused when later submitted bundles use the same serials (for serial items, any later reconciliation in the warehouse also counts), or for batch-only items later reconciliations use the same batches in the warehouse; landed cost processing and adjustment-entry reconciliations are exempt ([E-STK-SERIAL-164](/kb/rules/e-stk-serial-2/#e-stk-serial-164), [E-STK-SERIAL-165](/kb/rules/e-stk-serial-2/#e-stk-serial-165), [E-STK-SERIAL-166](/kb/rules/e-stk-serial-2/#e-stk-serial-166)). Cancellation must also verify current batch balances are not negative ([E-STK-SERIAL-200](/kb/rules/e-stk-serial-2/#e-stk-serial-200)).

#### INV-R-106 Automatic bundles at posting
A tracked movement without a bundle must get one when it can: serial items always attempt it; batch items on receipts when automatic batch creation is on or a transit package exists, and on issues when automatic outward bundles are enabled. Missing prerequisites must be refused with every remedy listed ([E-STK-SERIAL-061](/kb/rules/e-stk-serial-1/#e-stk-serial-061), [E-STK-SERIAL-068](/kb/rules/e-stk-serial-1/#e-stk-serial-068), [E-STK-LEDGER-429](/kb/rules/e-stk-ledger-4/#e-stk-ledger-429)). Transfers copy the outward bundle ([E-STK-SERIAL-064](/kb/rules/e-stk-serial-1/#e-stk-serial-064), [E-STK-LEDGER-429](/kb/rules/e-stk-ledger-4/#e-stk-ledger-429)).

#### INV-R-107 Automatic picking order
Picking must follow the stock setting FIFO, LIFO or Expiry: serials by creation (LIFO newest first; Expiry by batch expiry, then contract expiry), batches by batch creation or expiry, locked while picking ([E-STK-SERIAL-236](/kb/rules/e-stk-serial-2/#e-stk-serial-236), [E-STK-SERIAL-241](/kb/rules/e-stk-serial-3/#e-stk-serial-241), [E-STK-SERIAL-256](/kb/rules/e-stk-serial-3/#e-stk-serial-256), [E-STK-SERIAL-260](/kb/rules/e-stk-serial-3/#e-stk-serial-260), [E-STK-SERIAL-261](/kb/rules/e-stk-serial-3/#e-stk-serial-261)). Disabled and expired batches are excluded from bundled balances ([E-STK-SERIAL-260](/kb/rules/e-stk-serial-3/#e-stk-serial-260)).
Available stock must subtract unconsolidated point of sale invoices, submitted reservations and (on pick list requests) open pick lists ([E-STK-SERIAL-251](/kb/rules/e-stk-serial-3/#e-stk-serial-251), [E-STK-SERIAL-252](/kb/rules/e-stk-serial-3/#e-stk-serial-252), [E-STK-SERIAL-255](/kb/rules/e-stk-serial-3/#e-stk-serial-255), [E-STK-SERIAL-262](/kb/rules/e-stk-serial-3/#e-stk-serial-262)). When reserved picking applies (delivery notes, sales and point-of-sale invoices), reserved serials of the current document are picked first and explicitly asking for a serial reserved for another document is refused; others' reservations are excluded ([E-STK-SERIAL-237](/kb/rules/e-stk-serial-2/#e-stk-serial-237), [E-STK-SERIAL-248](/kb/rules/e-stk-serial-3/#e-stk-serial-248)). Back-dated picks must be limited to quantities still available later ([E-STK-SERIAL-258](/kb/rules/e-stk-serial-3/#e-stk-serial-258)), and allocation across batches may be partial ([E-STK-SERIAL-259](/kb/rules/e-stk-serial-3/#e-stk-serial-259)).

#### INV-R-108 Cancellation and deletion of bundles
Cancelling a movement must remove the ledger link and mark the voucher's bundles cancelled, except bundles shared with a consolidated point of sale invoice or an asset repair ([E-STK-SERIAL-074](/kb/rules/e-stk-serial-1/#e-stk-serial-074), [E-STK-SERIAL-075](/kb/rules/e-stk-serial-1/#e-stk-serial-075), [E-STK-SERIAL-191](/kb/rules/e-stk-serial-2/#e-stk-serial-191)). A bundle attached to a line of a submitted voucher cannot be cancelled until the voucher is cancelled, point-of-sale invoices excepted ([E-STK-SERIAL-209](/kb/rules/e-stk-serial-2/#e-stk-serial-209)).

### 4.22 Serial and batch valuation

#### INV-R-109 Per-identity costing
Serial items with per-serial valuation must issue each serial at the latest incoming rate recorded for it in that warehouse (an explicit zero kept); a serial with none takes a legacy source and else zero ([E-STK-SERIAL-085](/kb/rules/e-stk-serial-1/#e-stk-serial-085), [E-STK-SERIAL-086](/kb/rules/e-stk-serial-1/#e-stk-serial-086), [E-STK-SERIAL-044](/kb/rules/e-stk-serial-1/#e-stk-serial-044), [E-STK-SERIAL-045](/kb/rules/e-stk-serial-1/#e-stk-serial-045)). Serial items with per-serial valuation off are valued at the item level ([E-STK-SERIAL-304](/kb/rules/e-stk-serial-3/#e-stk-serial-304), [E-STK-LEDGER-509](/kb/rules/e-stk-ledger-5/#e-stk-ledger-509)).

#### INV-R-110 Individually valued batches
The issue rate of such a batch is its accumulated value divided by its accumulated quantity at the posting point, or the last rate when its quantity is exactly zero ([E-STK-SERIAL-092](/kb/rules/e-stk-serial-1/#e-stk-serial-092), [E-STK-SERIAL-095](/kb/rules/e-stk-serial-1/#e-stk-serial-095), [E-STK-SERIAL-096](/kb/rules/e-stk-serial-1/#e-stk-serial-096), [E-STK-SERIAL-097](/kb/rules/e-stk-serial-1/#e-stk-serial-097)). A completed stock closing may seed the history ([E-STK-SERIAL-093](/kb/rules/e-stk-serial-1/#e-stk-serial-093), [E-STK-SERIAL-094](/kb/rules/e-stk-serial-1/#e-stk-serial-094)).

#### INV-R-111 Pooled batches
A batch without individual valuation is priced from a pool. In the ordinary case the rate is the warehouse residual (stock value less individually valued batches, divided by quantity less their quantity) when both parts are positive, else warehouse value over quantity when both are positive, else zero. Under Moving Average with the pooled-valuation setting off, each such batch instead keeps its own running pool and uses that fallback rate only when its quantity or value is not positive ([E-STK-SERIAL-049](/kb/rules/e-stk-serial-1/#e-stk-serial-049), [E-STK-SERIAL-053](/kb/rules/e-stk-serial-1/#e-stk-serial-053), [E-STK-SERIAL-054](/kb/rules/e-stk-serial-1/#e-stk-serial-054), [E-STK-SERIAL-055](/kb/rules/e-stk-serial-1/#e-stk-serial-055), [E-STK-SERIAL-056](/kb/rules/e-stk-serial-1/#e-stk-serial-056)). Under FIFO or LIFO pooled batches share one layer queue ([E-STK-SERIAL-139](/kb/rules/e-stk-serial-2/#e-stk-serial-139), [E-STK-SERIAL-158](/kb/rules/e-stk-serial-2/#e-stk-serial-158), [E-STK-LEDGER-363](/kb/rules/e-stk-ledger-3/#e-stk-ledger-363)).

#### INV-R-112 Inward bundle rates
Receipt entries take the line's rate, a transfer's source rate (plus allocated extra cost per unit) or the original consumption rate for subcontract returns; unvalued rejected entries take zero; Standard Cost overrides all; a packed line's existing non-zero entry rate is kept ([E-STK-SERIAL-113](/kb/rules/e-stk-serial-1/#e-stk-serial-113), [E-STK-SERIAL-157](/kb/rules/e-stk-serial-2/#e-stk-serial-157), [E-STK-SERIAL-172](/kb/rules/e-stk-serial-2/#e-stk-serial-172), [E-STK-SERIAL-173](/kb/rules/e-stk-serial-2/#e-stk-serial-173), [E-STK-SERIAL-174](/kb/rules/e-stk-serial-2/#e-stk-serial-174), [E-STK-SERIAL-175](/kb/rules/e-stk-serial-2/#e-stk-serial-175)).

#### INV-R-113 Return bundles
Returned entries must take the original entry's rate (or the current batch average for outward batch returns of individually valued batches), and every returned identifier must have been on the original ([E-STK-SERIAL-137](/kb/rules/e-stk-serial-2/#e-stk-serial-137), [E-STK-SERIAL-138](/kb/rules/e-stk-serial-2/#e-stk-serial-138), [E-STK-SERIAL-141](/kb/rules/e-stk-serial-2/#e-stk-serial-141), [E-STK-SERIAL-142](/kb/rules/e-stk-serial-2/#e-stk-serial-142), [E-STK-SERIAL-186](/kb/rules/e-stk-serial-2/#e-stk-serial-186), [E-STK-SERIAL-187](/kb/rules/e-stk-serial-2/#e-stk-serial-187)). A sales return of a batch item without serials must not exceed the delivered quantity less earlier returns ([E-STK-SERIAL-188](/kb/rules/e-stk-serial-2/#e-stk-serial-188), [E-STK-SERIAL-189](/kb/rules/e-stk-serial-2/#e-stk-serial-189)).

#### INV-R-114 Production bundles
On manufacture and repack outputs the same residual rule as ledger outputs applies, rewriting entry rates and totals ([E-STK-SERIAL-307](/kb/rules/e-stk-serial-3/#e-stk-serial-307)). Work-order finished batches may be allocated from remaining batch targets ([E-STK-SERIAL-100](/kb/rules/e-stk-serial-1/#e-stk-serial-100), [E-STK-SERIAL-338](/kb/rules/e-stk-serial-3/#e-stk-serial-338)).

### 4.23 Transaction-level stock controls

#### INV-R-115 Warehouse validity
Every warehouse on a line must be enabled, belong to the document company (or have none) and not be a group ([E-CTL-STOCK-097](/kb/rules/e-ctl-stock-1/#e-ctl-stock-097)).

#### INV-R-116 Validation order for trade documents
Selling and buying documents (subcontracting documents excluded) must check bundle reuse (drafts only), inspection (non-returns only), bundle warehouse, serial and batch, serial text, customer-supplied items, conversion factors, unit rates, internal transfer and mandatory dimensions in that order ([E-CTL-STOCK-003](/kb/rules/e-ctl-stock-1/#e-ctl-stock-003)). Inspection rules belong to the inventory-documents page.

#### INV-R-117 Serial text and legacy fields
Typed serial text must be split at commas and newlines, trimmed and emptied of blanks ([E-CTL-STOCK-023](/kb/rules/e-ctl-stock-1/#e-ctl-stock-023), [E-STK-SERIAL-335](/kb/rules/e-stk-serial-3/#e-stk-serial-335)). Rows carrying typed serial or batch values must be converted to bundles at submission and checked against an existing bundle, a mismatch being refused except during landed cost processing ([E-CTL-STOCK-024](/kb/rules/e-ctl-stock-1/#e-ctl-stock-024), [E-CTL-STOCK-025](/kb/rules/e-ctl-stock-1/#e-ctl-stock-025), [E-CTL-STOCK-026](/kb/rules/e-ctl-stock-1/#e-ctl-stock-026), [E-CTL-STOCK-048](/kb/rules/e-ctl-stock-1/#e-ctl-stock-048)).

#### INV-R-118 Bin locking
Before processing a submission or cancellation that affects stock, the system must lock the existing balance records of every item and warehouse pair of the document in a deterministic order ([E-CTL-STOCK-121](/kb/rules/e-ctl-stock-2/#e-ctl-stock-121), [E-CTL-STOCK-123](/kb/rules/e-ctl-stock-2/#e-ctl-stock-123), [E-STK-LEDGER-148](/kb/rules/e-stk-ledger-2/#e-stk-ledger-148)).

#### INV-R-119 Internal transfer controls
An internal transfer between the same company must use a target warehouse on dispatch and a source on receipt, company currency, no packed items on the invoice, receipt not before dispatch, and received quantity not above dispatched plus the over-receipt allowance ([E-CTL-STOCK-108](/kb/rules/e-ctl-stock-1/#e-ctl-stock-108), [E-CTL-STOCK-110](/kb/rules/e-ctl-stock-1/#e-ctl-stock-110), [E-CTL-STOCK-111](/kb/rules/e-ctl-stock-1/#e-ctl-stock-111), [E-CTL-STOCK-112](/kb/rules/e-ctl-stock-1/#e-ctl-stock-112), [E-CTL-STOCK-113](/kb/rules/e-ctl-stock-1/#e-ctl-stock-113), [E-CTL-STOCK-114](/kb/rules/e-ctl-stock-1/#e-ctl-stock-114), [E-CTL-STOCK-115](/kb/rules/e-ctl-stock-1/#e-ctl-stock-115), [E-CTL-STOCK-119](/kb/rules/e-ctl-stock-1/#e-ctl-stock-119)). When transfer warehouse validation is switched on, a material transfer with identical source and target warehouses requires a differing inventory dimension ([E-CTL-STOCK-428](/kb/rules/e-ctl-stock-4/#e-ctl-stock-428)).

#### INV-R-120 Reservation protection of batches
When reservation is enabled, an outward batch movement on a delivery note, sales invoice, stock entry, reconciliation, purchase receipt or purchase invoice that would leave the lowest quantity of a batch, from the later of now and its posting time, below the quantity reserved for other documents must be refused; the voucher's own reservations and those of the order all its consuming lines refer to are exempt ([E-CTL-STOCK-090](/kb/rules/e-ctl-stock-1/#e-ctl-stock-090), [E-CTL-STOCK-091](/kb/rules/e-ctl-stock-1/#e-ctl-stock-091), [E-CTL-STOCK-092](/kb/rules/e-ctl-stock-1/#e-ctl-stock-092), [E-CTL-STOCK-093](/kb/rules/e-ctl-stock-1/#e-ctl-stock-093), [E-CTL-STOCK-186](/kb/rules/e-ctl-stock-2/#e-ctl-stock-186)). The reservation lifecycle belongs to the inventory-documents page.
