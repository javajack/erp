---
title: "Inventory core (part 3)"
description: "Requirements for the stock ledger, balances, valuation, reposting, closing and stock accounting."
sidebar:
  order: 12
---

## 4. Requirements (continued): stock ledger, balances and valuation

### 4.11 Ledger entries

#### INV-R-047 Only documents move stock
Stock must change only through ledger entries written by a source document. A single entry must not be cancellable on its own; cancellation starts at the source document ([E-STK-LEDGER-050](/kb/rules/e-stk-ledger-1/#e-stk-ledger-050)).

#### INV-R-048 Content of a movement
Each movement must carry item, warehouse, posting date and time, fiscal year, voucher type, number and line, stock unit, company, project, signed quantity, incoming rate, and a cancelled marker ([E-CTL-STOCK-076](/kb/rules/e-ctl-stock-1/#e-ctl-stock-076), [E-CTL-STOCK-446](/kb/rules/e-ctl-stock-4/#e-ctl-stock-446)). The default quantity is the stock quantity, negated when the document is cancelled ([E-CTL-STOCK-076](/kb/rules/e-ctl-stock-1/#e-ctl-stock-076)).
Effects of posting a set of movements: check closed periods and standard cost dates, mark closing snapshots outdated, write each entry (zero-quantity rows skipped except reconciliations), revalue and update the balance for stock items, then update batch totals ([E-CTL-STOCK-446](/kb/rules/e-ctl-stock-4/#e-ctl-stock-446), [E-CTL-STOCK-384](/kb/rules/e-ctl-stock-4/#e-ctl-stock-384)).
- A posting that would make a batch balance negative is refused, except one from a landed cost voucher ([E-CTL-STOCK-446](/kb/rules/e-ctl-stock-4/#e-ctl-stock-446)).
- After the entries are written, future balances are checked per inventory dimension ([E-CTL-STOCK-384](/kb/rules/e-ctl-stock-4/#e-ctl-stock-384)).

#### INV-R-049 Entry acceptance
A live entry must be refused for a missing item, a template, a non-stock item, a tracked item without a serial and batch bundle and an untracked item with one ([E-STK-LEDGER-048](/kb/rules/e-stk-ledger-1/#e-stk-ledger-048), [E-STK-LEDGER-049](/kb/rules/e-stk-ledger-1/#e-stk-ledger-049), [E-STK-SERIAL-300](/kb/rules/e-stk-serial-3/#e-stk-serial-300)).

#### INV-R-050 Freeze and back-dating controls
The system must enforce, at entry submission:

| Control | Refusal | Rules |
| --- | --- | --- |
| Freeze date | Posting date on or before it, unless the user holds the stock authorization role; with no role configured nobody passes | ([E-STK-LEDGER-052](/kb/rules/e-stk-ledger-1/#e-stk-ledger-052)) |
| Freeze age in days | Posting date plus the days is today or earlier, unless the role is held; 0 disables | ([E-STK-LEDGER-053](/kb/rules/e-stk-ledger-1/#e-stk-ledger-053)) |
| Back-dating role | When a role is configured and has users, others may not post earlier than the latest submitted posting of the same item and warehouse; equal or later passes | ([E-STK-LEDGER-039](/kb/rules/e-stk-ledger-1/#e-stk-ledger-039)) |
| Accounting period | The stock reversal date may not fall on or before the company's accounts frozen-till date, for users without the exception role and for Administrator | ([E-CTL-STOCK-386](/kb/rules/e-ctl-stock-4/#e-ctl-stock-386)) |

Cancellation rows are also subject to the freeze date ([E-STK-LEDGER-052](/kb/rules/e-stk-ledger-1/#e-stk-ledger-052)).

#### INV-R-051 Closed stock periods
When a submitted period closing voucher exists and a completed company-wide stock closing ends on or before it, any movement dated on or before that stock closing end must be refused, cancellations included ([E-STK-LEDGER-066](/kb/rules/e-stk-ledger-1/#e-stk-ledger-066), [E-STK-LEDGER-240](/kb/rules/e-stk-ledger-2/#e-stk-ledger-240), [E-CTL-STOCK-435](/kb/rules/e-ctl-stock-4/#e-ctl-stock-435)).

#### INV-R-052 Standard cost boundary
For a Standard Cost item a movement earlier than the latest submitted cost instant must be refused. At exactly that instant a new posting is allowed; a cancellation is refused only when the revaluation has a creation time and the original entry was created before it. The revaluation document itself is exempt ([E-STK-LEDGER-242](/kb/rules/e-stk-ledger-2/#e-stk-ledger-242), [E-STK-LEDGER-243](/kb/rules/e-stk-ledger-2/#e-stk-ledger-243), [E-CTL-STOCK-426](/kb/rules/e-ctl-stock-4/#e-ctl-stock-426)).

#### INV-R-053 Later adjustment entries protect earlier history
Where a submitted adjustment reconciliation is dated after a movement of the same item (same warehouse, or matching serial or batch), the movement and its cancellation must be refused; for a cancellation an adjustment at the same instant created later also counts ([E-STK-LEDGER-236](/kb/rules/e-stk-ledger-2/#e-stk-ledger-236), [E-STK-LEDGER-237](/kb/rules/e-stk-ledger-2/#e-stk-ledger-237)).

### 4.12 Negative stock

#### INV-R-054 Permission for negative stock
Negative stock is permitted when the global switch is on or the item's own switch is on ([E-STK-LEDGER-359](/kb/rules/e-stk-ledger-3/#e-stk-ledger-359)).

#### INV-R-055 Availability at posting
For every movement when negative stock is not allowed, and for movements with typed serial numbers outside landed cost processing, previous quantity plus movement minus reserved stock must be zero or more at float precision. A failing movement must be recorded as a shortage and left unvalued, and after the run all shortages must be raised together, rolling the run back ([E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288), [E-STK-LEDGER-327](/kb/rules/e-stk-ledger-3/#e-stk-ledger-327), [E-STK-LEDGER-328](/kb/rules/e-stk-ledger-3/#e-stk-ledger-328)).

#### INV-R-056 Future balances
When negative stock is not allowed, a back-dated issue or reconciliation must be refused if any later balance of the item and warehouse from its posting instant would be negative (only the first negative balance is rounded, at float precision, default 2, and tested), and likewise the running balance of a named batch. Where reserved stock exists and the global switch is off, an issue (and, without any negative stock permission, a reconciliation) must not leave the current balance less reserved stock negative, also when only the item's own switch permits negative stock ([E-STK-LEDGER-353](/kb/rules/e-stk-ledger-3/#e-stk-ledger-353), [E-STK-LEDGER-354](/kb/rules/e-stk-ledger-3/#e-stk-ledger-354), [E-STK-LEDGER-355](/kb/rules/e-stk-ledger-3/#e-stk-ledger-355), [E-STK-LEDGER-356](/kb/rules/e-stk-ledger-3/#e-stk-ledger-356)).

### 4.13 Stock balances (bins)

#### INV-R-057 One balance per item and warehouse
The system must keep exactly one balance record per item and warehouse, created safely under concurrency ([E-STK-LEDGER-014](/kb/rules/e-stk-ledger-1/#e-stk-ledger-014), [E-STK-LEDGER-147](/kb/rules/e-stk-ledger-2/#e-stk-ledger-147)). Its quantity, rate and value must be those of the latest uncancelled ledger entry by posting instant then creation, or zero ([E-STK-LEDGER-006](/kb/rules/e-stk-ledger-1/#e-stk-ledger-006), [E-STK-LEDGER-007](/kb/rules/e-stk-ledger-1/#e-stk-ledger-007)). For Standard Cost the value is quantity times today's standard rate, and zero when no rate is effective ([E-STK-LEDGER-007](/kb/rules/e-stk-ledger-1/#e-stk-ledger-007), [E-STK-LEDGER-390](/kb/rules/e-stk-ledger-4/#e-stk-ledger-390)).

#### INV-R-058 Commitments
The balance must hold planned, requested, ordered, sales-reserved, production-reserved, subcontract-reserved and plan-reserved quantities derived from open documents as follows ([E-STK-LEDGER-008](/kb/rules/e-stk-ledger-1/#e-stk-ledger-008)).

| Figure | Definition | Rules |
| --- | --- | --- |
| Sales reserved | Submitted orders not On Hold or Closed, excluding supplier-delivered lines: stock or component quantity times outstanding share (ordered less delivered, optionally less returned, floored at 0) | ([E-STK-LEDGER-020](/kb/rules/e-stk-ledger-1/#e-stk-ledger-020)) |
| Requested | Submitted, not Stopped requests: stock less ordered quantity where positive, inward types added, Material Issue subtracted | ([E-STK-LEDGER-021](/kb/rules/e-stk-ledger-1/#e-stk-ledger-021)) |
| Ordered | Outstanding submitted purchase orders (not Closed or Delivered, not supplier delivered) plus subcontracting orders (not Closed or Completed), converted by factor, rounded only for whole-number units | ([E-STK-LEDGER-022](/kb/rules/e-stk-ledger-1/#e-stk-ledger-022), [E-STK-LEDGER-023](/kb/rules/e-stk-ledger-1/#e-stk-ledger-023), [E-STK-LEDGER-024](/kb/rules/e-stk-ledger-1/#e-stk-ledger-024)) |
| Planned | Submitted work orders not Stopped, Completed or Closed: positive (quantity less produced less process loss, the loss not deducted when completion is based on manufactured quantity) | ([E-STK-LEDGER-025](/kb/rules/e-stk-ledger-1/#e-stk-ledger-025)) |

- A recalculation rebuilds the subcontract-reserved figure from subcontracting orders only ([E-STK-LEDGER-008](/kb/rules/e-stk-ledger-1/#e-stk-ledger-008)).

#### INV-R-059 Projected quantity
Projected = actual + ordered + requested + planned - sales reserved - production reserved - subcontract reserved - plan reserved, without rounding. Physical stock reservations are not part of it ([E-STK-LEDGER-009](/kb/rules/e-stk-ledger-1/#e-stk-ledger-009), [E-STK-LEDGER-015](/kb/rules/e-stk-ledger-1/#e-stk-ledger-015), [E-STK-ITEM-499](/kb/rules/e-stk-item-5/#e-stk-item-499)).

### 4.14 Valuation

#### INV-R-060 Valuation methods and priority
Every movement must be valued by exactly one path, in this priority: Standard Cost; serial and batch bundle (unless per-serial valuation is disabled for a serial item); typed serial or batch (legacy, on replay); reconciliation balance assertion; Moving Average; FIFO or LIFO ([E-STK-LEDGER-290](/kb/rules/e-stk-ledger-3/#e-stk-ledger-290), [E-STK-LEDGER-291](/kb/rules/e-stk-ledger-3/#e-stk-ledger-291), [E-STK-LEDGER-292](/kb/rules/e-stk-ledger-3/#e-stk-ledger-292), [E-STK-LEDGER-509](/kb/rules/e-stk-ledger-5/#e-stk-ledger-509)).

#### INV-R-061 Standard Cost valuation
The rate must be the latest submitted cost of item and company effective on or before the posting date (ties by newest creation). No cost must be refused; a zero rate is valid. New quantity is previous plus movement, or the counted quantity for an unbundled reconciliation that is not an adjustment; value = quantity times rate ([E-STK-LEDGER-286](/kb/rules/e-stk-ledger-3/#e-stk-ledger-286), [E-STK-LEDGER-287](/kb/rules/e-stk-ledger-3/#e-stk-ledger-287), [E-STK-LEDGER-390](/kb/rules/e-stk-ledger-4/#e-stk-ledger-390)).

#### INV-R-062 Moving Average
When the resulting quantity is zero or more: a receipt into zero or negative stock sets the rate to the incoming rate; otherwise receipt rate = (old quantity x old rate + quantity x incoming rate) / new quantity. An issue with an outgoing rate takes max(old quantity x old rate + quantity x outgoing rate, 0) / new quantity, or the outgoing rate when the stock is used up; without one the old rate stays. Value = new quantity x rate; when the rounded quantity is non-zero the rate is then currency-rounded value divided by that quantity ([E-STK-LEDGER-320](/kb/rules/e-stk-ledger-3/#e-stk-ledger-320), [E-STK-LEDGER-292](/kb/rules/e-stk-ledger-3/#e-stk-ledger-292)).

#### INV-R-063 Moving Average shortage
With a negative resulting quantity the system must use a supplied outgoing rate when the previous quantity was zero or more; a receipt with no rate takes the incoming rate; if still none and the line does not permit zero, the fallback rate is used. A receipt that still leaves a shortage keeps the existing non-zero rate ([E-STK-LEDGER-321](/kb/rules/e-stk-ledger-3/#e-stk-ledger-321)).

#### INV-R-064 FIFO and LIFO layers
The system must keep an ordered list of (quantity, rate) layers. A receipt adds to the newest layer at an exactly equal rate; appends a new layer when the newest has positive quantity; otherwise nets against the newest and takes the new rate only if the result is positive ([E-STK-LEDGER-056](/kb/rules/e-stk-ledger-1/#e-stk-ledger-056), [E-STK-LEDGER-322](/kb/rules/e-stk-ledger-3/#e-stk-ledger-322)).
An issue consumes FIFO from the oldest layer, LIFO from the newest. A purchase return (and, for FIFO, any issue with a positive outgoing rate) takes the first layer whose rate equals the outgoing rate after commercial rounding to 9 places, FIFO oldest first, LIFO newest first; LIFO matches only for purchase returns; with no match the normal order applies ([E-STK-LEDGER-057](/kb/rules/e-stk-ledger-1/#e-stk-ledger-057), [E-STK-LEDGER-058](/kb/rules/e-stk-ledger-1/#e-stk-ledger-058)).
- A movement counts as a purchase return here only for a return purchase invoice, purchase receipt or subcontracting receipt, and only when tracking valuation is not skipped ([E-STK-LEDGER-322](/kb/rules/e-stk-ledger-3/#e-stk-ledger-322)).
A shortage becomes a negative layer at the outgoing rate, or at the last consumed rate. Differences below 10 to the power -7 count as zero ([E-STK-LEDGER-059](/kb/rules/e-stk-ledger-1/#e-stk-ledger-059), [E-STK-LEDGER-054](/kb/rules/e-stk-ledger-1/#e-stk-ledger-054)).

#### INV-R-065 Value change of a queue
Value change = layer value after minus layer value before; rate = layer value / layer quantity when the quantity rounded to float precision is non-zero; an emptied queue keeps one zero-quantity layer at the incoming, outgoing or running rate in that order ([E-STK-LEDGER-323](/kb/rules/e-stk-ledger-3/#e-stk-ledger-323)).

#### INV-R-066 Finalising a movement
The stock value must be rounded at currency precision and forced to zero when the rounded quantity is zero. The incoming rate is zero on issues. Value difference = rounded new value - previous value. Each entry stores quantity after, rate, value, difference and layers ([E-STK-LEDGER-293](/kb/rules/e-stk-ledger-3/#e-stk-ledger-293)). An adjustment whose difference rounds to zero must instead take the rounded value minus the sum of earlier differences ([E-STK-LEDGER-294](/kb/rules/e-stk-ledger-3/#e-stk-ledger-294)).

#### INV-R-067 Fallback rate when none is known
When a rate is needed and missing: the batch average from direct batch history for a batch-valued batch; else the bundle's valuation; else the latest non-negative rate of the item and warehouse strictly before the entry (a zero counts), excluding the current voucher; else the item's valuation rate, standard rate or buying price per stock unit, ignoring zeros. The operation is refused only when nothing is found, zero is not allowed, errors are requested and perpetual inventory is on ([E-STK-LEDGER-341](/kb/rules/e-stk-ledger-3/#e-stk-ledger-341), [E-STK-LEDGER-342](/kb/rules/e-stk-ledger-3/#e-stk-ledger-342), [E-STK-LEDGER-343](/kb/rules/e-stk-ledger-3/#e-stk-ledger-343), [E-STK-LEDGER-344](/kb/rules/e-stk-ledger-3/#e-stk-ledger-344), [E-STK-LEDGER-345](/kb/rules/e-stk-ledger-3/#e-stk-ledger-345), [E-STK-LEDGER-511](/kb/rules/e-stk-ledger-5/#e-stk-ledger-511)).
- A fallback lookup made during replay passes no batch and no bundle, so only ledger history and the item-level values apply ([E-STK-LEDGER-511](/kb/rules/e-stk-ledger-5/#e-stk-ledger-511)).
Zero valuation is permitted only by the line flag on stock entry, purchase invoice, sales invoice, delivery note and purchase receipt ([E-STK-LEDGER-325](/kb/rules/e-stk-ledger-3/#e-stk-ledger-325)). On save and submit of those five document types and of a stock reconciliation, a stock-item line without the zero flag whose valuation rate is zero, or whose incoming rate is zero while the document updates stock, must raise a non-blocking warning ([E-CTL-STOCK-008](/kb/rules/e-ctl-stock-1/#e-ctl-stock-008)).

#### INV-R-068 Rates derived from source documents
On replay the system must refresh the rate from the source document (the transfer, production and internal-purchase replacements also apply when the voucher is first processed): transfers take the outgoing value (plus stock entry additional cost) divided by incoming quantity; internal purchase transfers use the transfer rate ([E-STK-LEDGER-289](/kb/rules/e-stk-ledger-3/#e-stk-ledger-289), [E-STK-LEDGER-306](/kb/rules/e-stk-ledger-3/#e-stk-ledger-306), [E-STK-LEDGER-512](/kb/rules/e-stk-ledger-5/#e-stk-ledger-512), [E-STK-LEDGER-361](/kb/rules/e-stk-ledger-3/#e-stk-ledger-361)).
- The new valuation rate of a line on an internal receipt that is not a return is the ledger outgoing rate plus landed cost per accepted stock unit ([E-STK-LEDGER-512](/kb/rules/e-stk-ledger-5/#e-stk-ledger-512)).

#### INV-R-069 Production output residual
For a manufacture or repack the chosen finished output (largest amount that disallows zero) must receive max(consumed value + additional costs + landed costs - other outputs, 0) / quantity, keeping the stated rate when any output is manually priced or nothing was consumed ([E-STK-LEDGER-308](/kb/rules/e-stk-ledger-3/#e-stk-ledger-308), [E-STK-LEDGER-309](/kb/rules/e-stk-ledger-3/#e-stk-ledger-309)).
- When a residual recipient exists and no output is manually priced, each other output is rated at its own amount divided by its quantity ([E-STK-LEDGER-308](/kb/rules/e-stk-ledger-3/#e-stk-ledger-308)).

#### INV-R-070 Purchase receipt stock-unit rate
The valuation rate of a purchase line must be (net amount + item tax + landed cost + invoice amount difference) / valued stock units in company currency; an old-flow subcontract line replaces the difference with supplied material cost. A line with neither accepted nor rejected quantity has rate zero ([E-STK-LEDGER-484](/kb/rules/e-stk-ledger-4/#e-stk-ledger-484)). Rejected purchase quantity is valued only when the rejected-value setting is on (on a purchase invoice, billing of rejected quantity must be on too), except that rejected stock on a line with a source warehouse is always valued; rejected subcontracting quantity is never valued ([E-STK-LEDGER-312](/kb/rules/e-stk-ledger-3/#e-stk-ledger-312), [E-STK-SERIAL-156](/kb/rules/e-stk-serial-2/#e-stk-serial-156)).
- A line of an item that is neither a stock item nor an asset has rate zero, and a line with a sales incoming rate is valued from that rate instead of the net amount ([E-STK-LEDGER-484](/kb/rules/e-stk-ledger-4/#e-stk-ledger-484)).

#### INV-R-071 Returns
Returns must be priced from the original movement: purchase returns at the original incoming rate, sales returns at the original outgoing value per unit ([E-STK-LEDGER-414](/kb/rules/e-stk-ledger-4/#e-stk-ledger-414), [E-CTL-STOCK-389](/kb/rules/e-ctl-stock-4/#e-ctl-stock-389)). As an exception, returns of Moving Average items without tracking pricing use the running rate when recalculated ([E-STK-LEDGER-311](/kb/rules/e-stk-ledger-3/#e-stk-ledger-311)). A standalone sales return of a batch expired before the posting date is valued at zero when the selling setting is on ([E-STK-LEDGER-415](/kb/rules/e-stk-ledger-4/#e-stk-ledger-415)). Packed component returns use the quantity-weighted delivered rate ([E-STK-LEDGER-416](/kb/rules/e-stk-ledger-4/#e-stk-ledger-416)). The stock quantity a return line posts is limited by what remains posted for the original line, and the return that uses up the line takes the whole remainder ([E-CTL-STOCK-071](/kb/rules/e-ctl-stock-1/#e-ctl-stock-071), [E-CTL-STOCK-073](/kb/rules/e-ctl-stock-1/#e-ctl-stock-073)).

#### INV-R-072 Rounding
Rounding must use the configured method: legacy banker (default), banker or commercial (half away from zero). An unknown method stops processing. Value uses the currency precision of the ledger value field; quantities use float precision (default 3 generally; 2 in the negative-stock checks) ([E-STK-LEDGER-354](/kb/rules/e-stk-ledger-3/#e-stk-ledger-354), [E-STK-LEDGER-422](/kb/rules/e-stk-ledger-4/#e-stk-ledger-422), [E-STK-LEDGER-423](/kb/rules/e-stk-ledger-4/#e-stk-ledger-423), [E-STK-LEDGER-424](/kb/rules/e-stk-ledger-4/#e-stk-ledger-424), [E-STK-LEDGER-425](/kb/rules/e-stk-ledger-4/#e-stk-ledger-425), [E-STK-LEDGER-507](/kb/rules/e-stk-ledger-4/#e-stk-ledger-507), [E-STK-ITEM-447](/kb/rules/e-stk-item-4/#e-stk-item-447), [E-STK-ITEM-448](/kb/rules/e-stk-item-4/#e-stk-item-448)).

### 4.15 Back-dating and reposting

#### INV-R-073 Effect of a back-dated movement
When later entries exist, the system must shift their running quantity by the movement (or by the reconciliation difference), stopping before the next limiting reconciliation, and shift value; for Standard Cost value is quantity times standard rate; for untracked FIFO/LIFO with a value shift the layers collapse to a single layer ([E-STK-LEDGER-346](/kb/rules/e-stk-ledger-3/#e-stk-ledger-346), [E-STK-LEDGER-347](/kb/rules/e-stk-ledger-3/#e-stk-ledger-347), [E-STK-LEDGER-348](/kb/rules/e-stk-ledger-3/#e-stk-ledger-348), [E-STK-LEDGER-349](/kb/rules/e-stk-ledger-3/#e-stk-ledger-349), [E-STK-LEDGER-350](/kb/rules/e-stk-ledger-3/#e-stk-ledger-350), [E-STK-LEDGER-351](/kb/rules/e-stk-ledger-3/#e-stk-ledger-351), [E-STK-LEDGER-352](/kb/rules/e-stk-ledger-3/#e-stk-ledger-352)). The system must then queue a revaluation per item and warehouse, or per voucher, when later entries exist, when the queue logic requires it, or on cancellation of a voucher with ledger history ([E-STK-LEDGER-418](/kb/rules/e-stk-ledger-4/#e-stk-ledger-418), [E-STK-LEDGER-419](/kb/rules/e-stk-ledger-4/#e-stk-ledger-419), [E-CTL-STOCK-124](/kb/rules/e-ctl-stock-2/#e-ctl-stock-124), [E-CTL-STOCK-125](/kb/rules/e-ctl-stock-2/#e-ctl-stock-125)). Standard Cost pairs without a later reconciliation need no revaluation ([E-CTL-STOCK-166](/kb/rules/e-ctl-stock-2/#e-ctl-stock-166)).
- In item mode, a forced repost of a submitted voucher that yields no item revaluation creates an accounting repost instead ([E-CTL-STOCK-125](/kb/rules/e-ctl-stock-2/#e-ctl-stock-125)).

#### INV-R-074 Revaluation request validation
A request must require a posting date (time defaults to now); restrict accounting-only to document basis and refuse it for a GL Entry source; require stock-updating invoices (except for accounting-only); allow rate recalculation only for purchase receipts and stock-updating purchase invoices; refuse dates inside closed periods, stock closings, closed accounting periods, account freeze and stock freeze (the last three let holders of the configured role through), and dates for which later vouchers fall in closed accounting periods; and must run these checks in the order of [E-STK-LEDGER-095](/kb/rules/e-stk-ledger-1/#e-stk-ledger-095) ([E-STK-LEDGER-096](/kb/rules/e-stk-ledger-1/#e-stk-ledger-096), [E-STK-LEDGER-097](/kb/rules/e-stk-ledger-1/#e-stk-ledger-097), [E-STK-LEDGER-098](/kb/rules/e-stk-ledger-1/#e-stk-ledger-098), [E-STK-LEDGER-099](/kb/rules/e-stk-ledger-1/#e-stk-ledger-099), [E-STK-LEDGER-101](/kb/rules/e-stk-ledger-1/#e-stk-ledger-101), [E-STK-LEDGER-102](/kb/rules/e-stk-ledger-1/#e-stk-ledger-102), [E-STK-LEDGER-398](/kb/rules/e-stk-ledger-4/#e-stk-ledger-398), [E-STK-LEDGER-103](/kb/rules/e-stk-ledger-1/#e-stk-ledger-103), [E-STK-LEDGER-105](/kb/rules/e-stk-ledger-1/#e-stk-ledger-105), [E-STK-LEDGER-503](/kb/rules/e-stk-ledger-4/#e-stk-ledger-503)). Rebuilding ledger entries from a document is refused for serial or batch items ([E-STK-LEDGER-100](/kb/rules/e-stk-ledger-1/#e-stk-ledger-100)).

#### INV-R-075 Revaluation queue and scheduling
Requests must have a status (Queued, In Progress, Completed, Failed, Skipped, Cancelled) and run oldest posting instant first ([E-STK-LEDGER-108](/kb/rules/e-stk-ledger-1/#e-stk-ledger-108), [E-STK-LEDGER-134](/kb/rules/e-stk-ledger-2/#e-stk-ledger-134)). A request cannot be cancelled while Queued or In Progress ([E-STK-LEDGER-111](/kb/rules/e-stk-ledger-1/#e-stk-ledger-111)). Parallel mode runs every 15 minutes, never two jobs for one item at once; serial mode runs hourly; an optional time window applies ([E-STK-LEDGER-129](/kb/rules/e-stk-ledger-2/#e-stk-ledger-129), [E-STK-LEDGER-132](/kb/rules/e-stk-ledger-2/#e-stk-ledger-132), [E-STK-LEDGER-135](/kb/rules/e-stk-ledger-2/#e-stk-ledger-135)).
Covered later requests must be marked Skipped, and compatible queued requests of one company may be merged (up to 500) when parallel mode is off ([E-STK-LEDGER-115](/kb/rules/e-stk-ledger-1/#e-stk-ledger-115), [E-STK-LEDGER-116](/kb/rules/e-stk-ledger-1/#e-stk-ledger-116), [E-STK-LEDGER-117](/kb/rules/e-stk-ledger-1/#e-stk-ledger-117), [E-STK-LEDGER-118](/kb/rules/e-stk-ledger-1/#e-stk-ledger-118), [E-STK-LEDGER-253](/kb/rules/e-stk-ledger-3/#e-stk-ledger-253)).

#### INV-R-076 Resumable, failure-tolerant replay
Replay must checkpoint its progress (every 2000 entries and after each pair) so it can resume; a timeout or deadlock keeps the request In Progress and other errors mark it Failed, after rollback; a Failed request may be restarted by a user with write access, clearing saved progress ([E-STK-LEDGER-124](/kb/rules/e-stk-ledger-2/#e-stk-ledger-124), [E-STK-LEDGER-112](/kb/rules/e-stk-ledger-1/#e-stk-ledger-112), [E-STK-LEDGER-255](/kb/rules/e-stk-ledger-3/#e-stk-ledger-255), [E-STK-LEDGER-270](/kb/rules/e-stk-ledger-3/#e-stk-ledger-270), [E-STK-LEDGER-252](/kb/rules/e-stk-ledger-3/#e-stk-ledger-252)).

#### INV-R-077 Skip unchanged entries
When requested, replay must stop for a pair once, after the start point, a balance reset is reached, or an entry's quantity, value, rate and layers equal the saved ones with no pending shift (this equality is never applied to typed serial numbers or individually valued tracked items); it resumes at the next entry flagged for rate recalculation on a delivery note, sales invoice, purchase receipt, purchase invoice or subcontracting receipt ([E-STK-LEDGER-272](/kb/rules/e-stk-ledger-3/#e-stk-ledger-272), [E-STK-LEDGER-273](/kb/rules/e-stk-ledger-3/#e-stk-ledger-273), [E-STK-LEDGER-274](/kb/rules/e-stk-ledger-3/#e-stk-ledger-274), [E-STK-LEDGER-275](/kb/rules/e-stk-ledger-3/#e-stk-ledger-275), [E-STK-LEDGER-276](/kb/rules/e-stk-ledger-3/#e-stk-ledger-276)).

#### INV-R-078 Accounting after replay
For every affected voucher (those with entries on the request's items or warehouses from its posting instant, plus recorded dependent vouchers), the system must regenerate accounting when stored entries are missing or differ by account count, account, or debit or credit at precision (2 by default), with perpetual inventory on ([E-STK-LEDGER-296](/kb/rules/e-stk-ledger-3/#e-stk-ledger-296), [E-STK-LEDGER-399](/kb/rules/e-stk-ledger-4/#e-stk-ledger-399), [E-STK-LEDGER-400](/kb/rules/e-stk-ledger-4/#e-stk-ledger-400), [E-STK-LEDGER-401](/kb/rules/e-stk-ledger-4/#e-stk-ledger-401), [E-STK-LEDGER-402](/kb/rules/e-stk-ledger-4/#e-stk-ledger-402), [E-STK-LEDGER-127](/kb/rules/e-stk-ledger-2/#e-stk-ledger-127)). How the difference is corrected is an open decision (see section 10).
- In the source system (not to be copied without that decision), regeneration deletes the voucher's general and payment ledger entries and writes the expected rows, or only deletes them when none are expected; vouchers no longer submitted are left alone ([E-STK-LEDGER-401](/kb/rules/e-stk-ledger-4/#e-stk-ledger-401), [E-STK-LEDGER-402](/kb/rules/e-stk-ledger-4/#e-stk-ledger-402)).

#### INV-R-079 Cancellation around revaluation
Cancelling a voucher must be refused while its revaluation is In Progress; a Queued one is skipped and cancelled ([E-STK-LEDGER-249](/kb/rules/e-stk-ledger-3/#e-stk-ledger-249), [E-CTL-STOCK-427](/kb/rules/e-ctl-stock-4/#e-ctl-stock-427)). Reversal entries negate the originals, recovering a missing rate from the latest entry of the same item and voucher line ([E-STK-LEDGER-245](/kb/rules/e-stk-ledger-2/#e-stk-ledger-245)).

### 4.16 Stock closing

#### INV-R-080 Closing lifecycle
A closing must have an end date not after today and after every earlier submitted closing; its start is the day after the previous end, or the first ledger date ([E-STK-LEDGER-069](/kb/rules/e-stk-ledger-1/#e-stk-ledger-069), [E-STK-LEDGER-070](/kb/rules/e-stk-ledger-1/#e-stk-ledger-070), [E-STK-LEDGER-071](/kb/rules/e-stk-ledger-1/#e-stk-ledger-071)). Generation requires submitted status and no pending revaluation up to the end; it runs in the background and ends Completed, Outdated (concurrent changes) or Failed ([E-STK-LEDGER-076](/kb/rules/e-stk-ledger-1/#e-stk-ledger-076), [E-STK-LEDGER-077](/kb/rules/e-stk-ledger-1/#e-stk-ledger-077), [E-STK-LEDGER-078](/kb/rules/e-stk-ledger-1/#e-stk-ledger-078), [E-STK-LEDGER-080](/kb/rules/e-stk-ledger-1/#e-stk-ledger-080), [E-STK-LEDGER-081](/kb/rules/e-stk-ledger-1/#e-stk-ledger-081)).
Cancellation and regeneration must be refused when a later closing exists or a period closing voucher covers the end; cancellation deletes its balances ([E-STK-LEDGER-072](/kb/rules/e-stk-ledger-1/#e-stk-ledger-072), [E-STK-LEDGER-073](/kb/rules/e-stk-ledger-1/#e-stk-ledger-073), [E-STK-LEDGER-074](/kb/rules/e-stk-ledger-1/#e-stk-ledger-074), [E-STK-LEDGER-075](/kb/rules/e-stk-ledger-1/#e-stk-ledger-075), [E-STK-LEDGER-079](/kb/rules/e-stk-ledger-1/#e-stk-ledger-079)).
- A closing whose range overlaps a submitted closing must be refused ([E-STK-LEDGER-071](/kb/rules/e-stk-ledger-1/#e-stk-ledger-071)).
- Regeneration deletes the existing balances first; a pending revaluation up to the end refuses both submission and regeneration ([E-STK-LEDGER-078](/kb/rules/e-stk-ledger-1/#e-stk-ledger-078), [E-STK-LEDGER-079](/kb/rules/e-stk-ledger-1/#e-stk-ledger-079)).

#### INV-R-081 Closing snapshot content and use
Snapshots must store quantity, value and rate per item, warehouse and dimension (with ageing layers for plain pairs) and skip rows where both the rounded quantity and the value are zero ([E-STK-LEDGER-082](/kb/rules/e-stk-ledger-1/#e-stk-ledger-082), [E-STK-LEDGER-083](/kb/rules/e-stk-ledger-1/#e-stk-ledger-083)). Reports and valuation may start from the latest completed closing that ends before the requested date and add later movements ([E-STK-LEDGER-085](/kb/rules/e-stk-ledger-1/#e-stk-ledger-085), [E-STK-SERIAL-093](/kb/rules/e-stk-serial-1/#e-stk-serial-093), [E-STK-SERIAL-094](/kb/rules/e-stk-serial-1/#e-stk-serial-094)). New postings on or before a completed closing must mark it Outdated ([E-STK-LEDGER-067](/kb/rules/e-stk-ledger-1/#e-stk-ledger-067), [E-STK-LEDGER-241](/kb/rules/e-stk-ledger-2/#e-stk-ledger-241)).

### 4.17 Accounting for stock

#### INV-R-082 Perpetual inventory postings
When perpetual inventory is on, each voucher line with stock movements must debit the inventory account by the value difference rounded to the accounting precision and credit the offset (the target warehouse's account for a transfer, else the line's expense account) by the same amount ([E-CTL-STOCK-017](/kb/rules/e-ctl-stock-1/#e-ctl-stock-017), [E-CTL-STOCK-051](/kb/rules/e-ctl-stock-1/#e-ctl-stock-051)). Negative amounts move to the other side ([E-CTL-STOCK-053](/kb/rules/e-ctl-stock-1/#e-ctl-stock-053)). Internal-transfer residuals strictly above one unit of precision go to the company default expense account ([E-CTL-STOCK-052](/kb/rules/e-ctl-stock-1/#e-ctl-stock-052)).
- The inventory account comes from the item defaults (item, group, brand) when item-wise accounts are on, else from the warehouse ([E-CTL-STOCK-013](/kb/rules/e-ctl-stock-1/#e-ctl-stock-013), [E-CTL-STOCK-014](/kb/rules/e-ctl-stock-1/#e-ctl-stock-014), [E-CTL-STOCK-015](/kb/rules/e-ctl-stock-1/#e-ctl-stock-015), [E-CTL-STOCK-184](/kb/rules/e-ctl-stock-2/#e-ctl-stock-184)).
- An expense account is required per line; outside purchase receipts, reconciliation, stock entry, subcontracting receipt and purchase invoice it must be a profit and loss account, and profit and loss accounts need a cost center ([E-CTL-STOCK-063](/kb/rules/e-ctl-stock-1/#e-ctl-stock-063), [E-CTL-STOCK-064](/kb/rules/e-ctl-stock-1/#e-ctl-stock-064), [E-CTL-STOCK-065](/kb/rules/e-ctl-stock-1/#e-ctl-stock-065)).
- When stock expense booking is on, the summed value change is also booked to the expense-added-to-stock pair, skipping zero and service lines and opening lines; this applies to the voucher types that opt in (stock entry and reconciliation), and a missing expense or contra account is refused ([E-CTL-STOCK-053](/kb/rules/e-ctl-stock-1/#e-ctl-stock-053), [E-CTL-STOCK-054](/kb/rules/e-ctl-stock-1/#e-ctl-stock-054), [E-CTL-STOCK-055](/kb/rules/e-ctl-stock-1/#e-ctl-stock-055), [E-CTL-STOCK-056](/kb/rules/e-ctl-stock-1/#e-ctl-stock-056), [E-CTL-STOCK-057](/kb/rules/e-ctl-stock-1/#e-ctl-stock-057)).
- A missing inventory account must block posting ([E-CTL-STOCK-013](/kb/rules/e-ctl-stock-1/#e-ctl-stock-013), [E-CTL-STOCK-053](/kb/rules/e-ctl-stock-1/#e-ctl-stock-053)).

#### INV-R-083 Reconciliation accounting
With perpetual inventory, a reconciliation must use an expense account that is not a Stock account; opening stock or a company without ledger history requires a balance sheet account ([E-STK-ITEM-480](/kb/rules/e-stk-item-4/#e-stk-item-480), [E-STK-ITEM-485](/kb/rules/e-stk-item-5/#e-stk-item-485)).
- A blank difference account and cost center are filled from the company's stock adjustment account and cost center, and a missing cost center is refused ([E-STK-ITEM-480](/kb/rules/e-stk-item-4/#e-stk-item-480), [E-STK-ITEM-485](/kb/rules/e-stk-item-5/#e-stk-item-485)).

#### INV-R-084 Reversal of stock accounting
Cancellation must post equal and opposite entries, dated on the cancellation day under an immutable ledger setting, else flag the originals cancelled ([E-CTL-STOCK-016](/kb/rules/e-ctl-stock-1/#e-ctl-stock-016), [E-CTL-STOCK-385](/kb/rules/e-ctl-stock-4/#e-ctl-stock-385)).

### 4.18 Reconciliation as a valuation tool

#### INV-R-085 Reconciliation targets
A reconciliation must assert quantity and rate per item and warehouse: blank values are filled from the balance at the posting instant; unchanged rows are skipped; non-zero quantity without rate is refused unless zero is allowed; a document with no change is refused ([E-STK-ITEM-481](/kb/rules/e-stk-item-5/#e-stk-item-481)). Tracked items are restated as an issue of current stock at the old rate (when there is an existing bundle) and a receipt of the counted stock (when not zero) ([E-STK-ITEM-482](/kb/rules/e-stk-item-5/#e-stk-item-482)). A tracking bundle on an untracked item is refused ([E-STK-ITEM-481](/kb/rules/e-stk-item-5/#e-stk-item-481)). The full document lifecycle belongs to the inventory-documents page.
