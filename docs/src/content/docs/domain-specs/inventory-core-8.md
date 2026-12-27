---
title: "Inventory core (part 8: further requirements for stock and subcontracting controllers)"
description: "Further requirements for inspections, serial and batch handling on documents, returns, stock accounting, reservations and subcontracting."
sidebar:
  order: 16
---

This part completes the earlier parts for stock and subcontracting controllers. Requirement ids continue from INV-R-401. Terms and records are those of part 1; section numbers 4.60 onward continue the requirements of the earlier parts. Where part 1 lists quality inspection and subcontracting rules as not specified, this part specifies those found in the stock control package.

## 4. Requirements (continued)

### 4.60 Quality inspection gate

#### INV-R-401 Which lines need a quality inspection
The system must decide per line whether a quality inspection is required. Returns are not checked. Sales invoices and purchase invoices are checked only when they update stock, a stock entry only when its own inspection flag is on, and document types not listed below are skipped. Every main line's inspection reference is validated before any exemption is applied ([E-CTL-STOCK-100](/kb/rules/e-ctl-stock-1/#e-ctl-stock-100)).

| Document | Line requires inspection when | Rules |
| --- | --- | --- |
| Purchase Receipt, Purchase Invoice, Subcontracting Receipt | the item's "inspection required before purchase" flag is on | ([E-CTL-STOCK-100](/kb/rules/e-ctl-stock-1/#e-ctl-stock-100)) |
| Sales Invoice, Delivery Note | the item's "inspection required before delivery" flag is on | ([E-CTL-STOCK-100](/kb/rules/e-ctl-stock-1/#e-ctl-stock-100)) |
| Stock Entry, Manufacture | the line is the finished item | ([E-CTL-STOCK-002](/kb/rules/e-ctl-stock-1/#e-ctl-stock-002)) |
| Stock Entry: Material Receipt, Repack, Receive from Customer, Subcontracting Return | the line has a target warehouse | ([E-CTL-STOCK-002](/kb/rules/e-ctl-stock-1/#e-ctl-stock-002)) |
| Stock Entry: Material Issue, Material Transfer, Material Transfer for Manufacture, Send to Subcontractor, Subcontracting Delivery, Disassemble | the line has a source warehouse different from the target warehouse | ([E-CTL-STOCK-002](/kb/rules/e-ctl-stock-1/#e-ctl-stock-002)) |
| Stock Entry, any other purpose | never | ([E-CTL-STOCK-002](/kb/rules/e-ctl-stock-1/#e-ctl-stock-002)) |

Exemption for secondary outputs: a line is exempt only when it carries a secondary item type or a valuation type. On a Subcontracting Receipt such a line is always exempt. On a Stock Entry it is exempt only for Manufacture, Repack and Disassemble, and then never requires inspection. Lines of other document types and unmarked lines get no exemption. The exemption wins over the item flag and the purpose test ([E-CTL-STOCK-001](/kb/rules/e-ctl-stock-1/#e-ctl-stock-001), [E-CTL-STOCK-002](/kb/rules/e-ctl-stock-1/#e-ctl-stock-002)).

#### INV-R-402 Enforcing a required inspection
For each required, non-exempt line the system must check presence, then submission, then acceptance. The last two checks apply only when the voucher is being submitted ([E-CTL-STOCK-101](/kb/rules/e-ctl-stock-1/#e-ctl-stock-101)).

| Check | Behaviour | Setting (default) | Rules |
| --- | --- | --- | --- |
| No inspection linked | Draft: warning naming item and row. Submit: refused | - | ([E-CTL-STOCK-102](/kb/rules/e-ctl-stock-1/#e-ctl-stock-102)) |
| Linked inspection not submitted | Refused under Stop, otherwise warning | Action if inspection is not submitted (Stop) | ([E-CTL-STOCK-103](/kb/rules/e-ctl-stock-1/#e-ctl-stock-103)) |
| Inspection status is not Accepted | Refused under Stop, otherwise warning | Action if inspection is rejected (Stop) | ([E-CTL-STOCK-104](/kb/rules/e-ctl-stock-1/#e-ctl-stock-104)) |

When the setting that allows inspection after purchase or delivery is on, Purchase Receipt, Purchase Invoice, Sales Invoice, Delivery Note and Subcontracting Receipt are not checked at this point. Stock Entry has no such bypass. The setting is off by default ([E-CTL-STOCK-101](/kb/rules/e-ctl-stock-1/#e-ctl-stock-101)).

#### INV-R-403 Creating inspections from a document
Creating inspections for several document lines must take a list of lines and, for each in order: refuse when the sample size is larger than the accepted quantity (equal passes; a missing number counts as zero; there is no lower bound), naming item, sample and accepted quantity ([E-CTL-STOCK-155](/kb/rules/e-ctl-stock-2/#e-ctl-stock-155)); otherwise save a draft Quality Inspection with company, inspection type, the current user as inspector, the document type and name, item, description, sample size, the first serial of the line, batch and line reference, and return the names in input order ([E-CTL-STOCK-156](/kb/rules/e-ctl-stock-2/#e-ctl-stock-156)).
- The user needs create permission on inspections; no submission happens here ([E-CTL-STOCK-156](/kb/rules/e-ctl-stock-2/#e-ctl-stock-156)).
- Architecture-neutral requirement: the whole request must succeed or fail together; rows are validated one at a time, so a later failure relies on rollback ([E-CTL-STOCK-155](/kb/rules/e-ctl-stock-2/#e-ctl-stock-155), [E-CTL-STOCK-156](/kb/rules/e-ctl-stock-2/#e-ctl-stock-156)).

#### INV-R-404 Inspection reference integrity
A linked inspection that exists must reference this document type and name and the line's item; otherwise refuse, naming the expected document or item. A missing link or record causes no mismatch here ([E-CTL-STOCK-381](/kb/rules/e-ctl-stock-4/#e-ctl-stock-381)).

#### INV-R-405 Creating inspections from the document view
Inspections created from a document have type Incoming for Purchase Receipt, Purchase Invoice, Subcontracting Receipt and stock entries with an incoming inspection purpose, else Outgoing. They are offered on a saved draft (or submitted document when later inspection is allowed) to users who may create inspections; invoices need stock update; lines already inspected are left out; on documents other than stock entries only lines whose item carries the matching inspection flag are offered; the sample size defaults to the line sample quantity ([E-CTL-STOCK-442](/kb/rules/e-ctl-stock-4/#e-ctl-stock-442)).
A stock entry offers this only when "inspection required" is on and it is a saved draft; the line test is the one of INV-R-401: secondary items are exempt on Manufacture, Repack and Disassemble, Manufacture needs a finished line, incoming purposes a target warehouse, outgoing purposes a source different from the target ([E-CTL-STOCK-443](/kb/rules/e-ctl-stock-4/#e-ctl-stock-443)).

### 4.61 Document validation and line values

#### INV-R-406 Source documents that are closed or on hold
The system must refuse the action when any line points to a source document whose status is Closed or On Hold. Only lines with a value in the reference field count, lines with a value in the exclusion field are left out, each blocked document is listed once in line order, and all are reported in one refusal. A missing source or another status passes ([E-CTL-STOCK-144](/kb/rules/e-ctl-stock-2/#e-ctl-stock-144)).

| Acting document | Source checked | When | Rules |
| --- | --- | --- | --- |
| Purchase Order | Material Request | validate, cancel | ([E-CTL-STOCK-144](/kb/rules/e-ctl-stock-2/#e-ctl-stock-144)) |
| Material Request | Sales Order | validate | ([E-CTL-STOCK-144](/kb/rules/e-ctl-stock-2/#e-ctl-stock-144)) |
| Sales Invoice, Delivery Note | Sales Order | validate, cancel; not for returns | ([E-CTL-STOCK-144](/kb/rules/e-ctl-stock-2/#e-ctl-stock-144)) |
| Purchase Receipt, Purchase Invoice | Purchase Order | validate, cancel; not for returns; invoice lines that name a purchase receipt excluded | ([E-CTL-STOCK-144](/kb/rules/e-ctl-stock-2/#e-ctl-stock-144)) |
| Subcontracting Receipt | Subcontracting Order | submit, cancel; not for returns | ([E-CTL-STOCK-144](/kb/rules/e-ctl-stock-2/#e-ctl-stock-144)) |

#### INV-R-407 Line values derived on trade documents
- The stock unit rate of each main line of Purchase Receipt, Purchase Invoice, Purchase Order, Sales Invoice, Sales Order, Delivery Note and Quotation must be line rate / conversion factor, an empty or zero factor counting as one, with no rounding ([E-CTL-STOCK-107](/kb/rules/e-ctl-stock-1/#e-ctl-stock-107)).
- A line whose item is customer provided must be marked as allowing zero valuation; its rate is not changed and marks on other lines are not cleared ([E-CTL-STOCK-106](/kb/rules/e-ctl-stock-1/#e-ctl-stock-106)).
- On a Sales Invoice, Delivery Note, Purchase Invoice or Purchase Receipt that is not an internal transfer, the target warehouse and from-warehouse links of the item lines must be cleared; the ordinary warehouse is kept ([E-CTL-STOCK-109](/kb/rules/e-ctl-stock-1/#e-ctl-stock-109)).
- A document counts as updating stock when it is not a point-of-sale invoice and either has no "update stock" switch or has it on. A point-of-sale invoice never counts ([E-CTL-STOCK-122](/kb/rules/e-ctl-stock-2/#e-ctl-stock-122)).

#### INV-R-408 Item master membership on a reconciliation
Validating a stock reconciliation must collect the item codes of all lines and refuse the document, listing every code with no item record. A document without lines passes. An adjustment entry (INV-R-266) is not checked by this step ([E-CTL-STOCK-009](/kb/rules/e-ctl-stock-1/#e-ctl-stock-009)).

#### INV-R-409 Subcontracting receipt validation order
Validation of a Subcontracting Receipt must run in this order ([E-CTL-STOCK-392](/kb/rules/e-ctl-stock-4/#e-ctl-stock-392)):
1. Reset supplied items and validate posting time.
2. Non-returns only: inspection, shared purchase order terms, additional cost currency, repeated order cost checks; then refuse a posting date later than today.
3. Shared subcontracting validation; whole-number unit check on accepted, received and rejected quantities of primary rows; default values.
4. A new document being saved or submitted regenerates secondary rows with recalculated rates and repeats accounting defaults and item checks.
5. Previous documents, return rules and return supplier warehouse; on submission also returned raw materials, secondary items, accepted and rejected warehouses.
6. Reset header warehouses from rows, read current stock, set supplied account, cost center and dimensions, check mandatory dimensions and putaway capacity.

### 4.62 Serial and batch checks on document lines

#### INV-R-410 Is an item tracked
Before any serial or batch work the system must refuse a line whose item code has no item record, naming the code. An item is tracked when its serial flag or its batch flag is set; lines of untracked items get no bundle work ([E-CTL-STOCK-044](/kb/rules/e-ctl-stock-1/#e-ctl-stock-044)). When typed serial and batch values are converted, the raw material code is taken before the item code and a line with neither is skipped ([E-CTL-STOCK-044](/kb/rules/e-ctl-stock-1/#e-ctl-stock-044)).

#### INV-R-411 Serial and batch consistency on a line
When an item line or a current packed line carries both serial numbers and a batch, every serial that currently has a warehouse must belong to that batch, else the line is refused naming the serial and the requested batch. A serial without record or without warehouse is not compared ([E-CTL-STOCK-018](/kb/rules/e-ctl-stock-1/#e-ctl-stock-018)).

#### INV-R-412 Recheck of replaced serials
On a transaction that is not an internal transfer and not a reconciliation, that has a main outward bundle for a serial item and a saved earlier version with lines, the system must compare each line with the first earlier line of the same position. When the bundle changed, the new bundle's serials must be re-validated: any serial whose current warehouse differs from the bundle warehouse stops the action with the list of unavailable serials. There is no separate status test. Unchanged and unmatched lines are skipped ([E-CTL-STOCK-006](/kb/rules/e-ctl-stock-1/#e-ctl-stock-006)).

#### INV-R-413 Recognising old packed deliveries
A packed line that carries serial or batch data must be treated as legacy data only when no source packed line with the same parent line and item code has a bundle. A line without direct serial or batch data is not legacy ([E-CTL-STOCK-043](/kb/rules/e-ctl-stock-1/#e-ctl-stock-043)).

### 4.63 Serial and batch bundles on documents

#### INV-R-414 Movement basis of a generated bundle
When the system builds a bundle from a document line it must take quantity, warehouse and direction as follows, then apply the overrides in the stated order ([E-CTL-STOCK-045](/kb/rules/e-ctl-stock-1/#e-ctl-stock-045), [E-CTL-STOCK-046](/kb/rules/e-ctl-stock-1/#e-ctl-stock-046)).
1. Start from the line quantity and warehouse. Packed lines are Outward (Inward on a return). Supplied lines use consumed quantity and supplier warehouse, Outward (Inward on a return). Other tables take their direction from the document rule. A line that has a stock quantity field uses it even when zero. On a Stock Entry the transfer quantity and the source warehouse, else the target warehouse, override both ([E-CTL-STOCK-045](/kb/rules/e-ctl-stock-1/#e-ctl-stock-045)).
2. Serials are the line's ordinary serials. Rejected stock uses the rejected serials, converted rejected quantity and rejected warehouse, Inward (Outward on returns). An internal Sales Invoice or Delivery Note return then forces Outward from the target, else ordinary, warehouse. Packed lines inherit a missing warehouse and always reference the parent line ([E-CTL-STOCK-046](/kb/rules/e-ctl-stock-1/#e-ctl-stock-046)).
3. The request holds final quantity, rejected flag, direction, warehouse, batch, one batch allocation of the full quantity when batched, and the parsed serials; absent lists stay empty ([E-CTL-STOCK-046](/kb/rules/e-ctl-stock-1/#e-ctl-stock-046)).

Rejected stock units = round(rejected quantity x conversion factor, bundle entry quantity precision); an absent factor is 1 and a present but empty factor gives 0 ([E-CTL-STOCK-039](/kb/rules/e-ctl-stock-1/#e-ctl-stock-039)).

#### INV-R-415 Storing a generated bundle
The system must create the bundle and write its name on the line, in the rejected link for a rejected pick and the ordinary link otherwise. When nothing can be picked, no bundle is made and the link is written empty without error. Otherwise the voucher number is blanked if the voucher is cancelled; the bundle is saved as draft when submission is suppressed, else submitted without voucher validation; then an outward bundle is checked: when the rounded demand exceeds the rounded bundle total the action is refused as insufficient stock, naming item and warehouse ([E-CTL-STOCK-047](/kb/rules/e-ctl-stock-1/#e-ctl-stock-047)).

#### INV-R-416 Picks already made in the same document
Within one document, automatic picking must not hand out the same stock twice.
- Prior use is the bundle entries that name a batch; for unbundled lines that name a batch, the packed quantity (packed lines) or stock quantity (others), rounded at bundle entry quantity precision and negated, at the line warehouse. Use is summed per batch and warehouse together from zero ([E-CTL-STOCK-028](/kb/rules/e-ctl-stock-1/#e-ctl-stock-028)).
- When a shared record of picks exists and the line names no serials, the builder receives the serials already taken for the item and the batch use. The new serials are added; batches are added only when the line named no batch. A line that names serials, or a call without a shared record, creates the bundle directly and updates nothing ([E-CTL-STOCK-030](/kb/rules/e-ctl-stock-1/#e-ctl-stock-030)).
- For a packed line picked this way the incoming rate is set from the new bundle's average, rounded at incoming rate precision, except for a serial item with per-serial valuation off, whose rate is kept. When nothing was picked the link stays empty and such a packed line without pooled serial valuation gets rate 0 ([E-CTL-STOCK-030](/kb/rules/e-ctl-stock-1/#e-ctl-stock-030)).

#### INV-R-417 Preparing bundles for a ledger preview
A stock ledger preview must visit the item lines and then the packed lines; for each populated table it first builds return bundles and then converts typed serial and batch values into bundles ([E-CTL-STOCK-149](/kb/rules/e-ctl-stock-2/#e-ctl-stock-149)).
The preview movement split is: a positive quantity is inward with outward zero; otherwise outward is the absolute quantity, and only for a negative movement an outgoing rate = value difference / signed quantity is derived. The preview reads the voucher's ledger rows without a cancellation filter ([E-CTL-STOCK-150](/kb/rules/e-ctl-stock-2/#e-ctl-stock-150)).

#### INV-R-418 Taking ownership of bundles already on lines
For each line of the chosen table (item lines by default) that has a main, current or rejected bundle, the system must apply the stored values with the ordinary, current and rejected quantity respectively ([E-CTL-STOCK-068](/kb/rules/e-ctl-stock-1/#e-ctl-stock-068)).
1. Refuse first when the bundle already belongs to a different existing draft voucher, naming it ([E-CTL-STOCK-068](/kb/rules/e-ctl-stock-1/#e-ctl-stock-068)).
2. Clear the cancelled marker and set voucher type, number and line (the parent line for a linked packed line); update the timestamp when posting date and time exist; on returns of Delivery Note, Purchase Receipt, Purchase Invoice and Sales Invoice set the original line reference on the bundle ([E-CTL-STOCK-068](/kb/rules/e-ctl-stock-1/#e-ctl-stock-068)).
3. Recalculate total quantity, refresh the incoming rate of draft inward bundles, reset the draft quantity on new returns, recompute quantity and amount ([E-CTL-STOCK-068](/kb/rules/e-ctl-stock-1/#e-ctl-stock-068)).
4. Refuse when the absolute bundle total and the absolute line quantity, both at the line field precision, differ by more than 0.01. The line quantity is transfer quantity on stock entry lines, consumed quantity on supplied lines and stock units on invoice lines ([E-CTL-STOCK-068](/kb/rules/e-ctl-stock-1/#e-ctl-stock-068)).

#### INV-R-419 Clearing bundles when a document is cancelled
On cancellation:
- Every item, packed and supplied line with a batch or a bundle must have both cleared, and the main bundle with its entries marked cancelled, including typed batches and hand-picked bundles. No batch record is deleted. A purchase invoice does this only when it updates stock ([E-CTL-STOCK-066](/kb/rules/e-ctl-stock-1/#e-ctl-stock-066)).
- A main line's rejected bundle and its entries are marked cancelled and the link cleared. For item, packed and supplied lines a current-bundle link is only cleared; that bundle is not marked cancelled by this step ([E-CTL-STOCK-067](/kb/rules/e-ctl-stock-1/#e-ctl-stock-067)).
- A cancelled voucher's ledger rows copy the populated serial and batch text of the line, overriding earlier values, for compatibility with old data ([E-CTL-STOCK-077](/kb/rules/e-ctl-stock-1/#e-ctl-stock-077)).

#### INV-R-420 Copying a bundle for a stock transfer
A transfer must receive a copy of the source bundle. The caller passes the source bundle, destination warehouse, voucher identity, status, company, inclusions, serial and batch exclusions, and optional requested and total quantities (both zero by default; trimming from the last entry off) ([E-CTL-STOCK-069](/kb/rules/e-ctl-stock-1/#e-ctl-stock-069)).
1. Header: draft copy, cancellation cleared, given or inherited company, destination warehouse, requested direction (Inward by default). Clear the line reference when the voucher type changes. Voucher number is blank for new or cancelled vouchers ([E-CTL-STOCK-169](/kb/rules/e-ctl-stock-2/#e-ctl-stock-169)).
2. Entries: append the second bundle if given; remove excluded serials; deduct excluded batch quantities; then, only for items without serial tracking and with a non-zero limit, trim to the limit; renumber from one; only without serial tracking and with a non-zero total, adjust to that total ([E-CTL-STOCK-170](/kb/rules/e-ctl-stock-2/#e-ctl-stock-170)).
3. Batch exclusion: per entry deduct the smaller of its absolute quantity and the remaining exclusion; keep only positive remainders, rounded at entry quantity precision ([E-CTL-STOCK-172](/kb/rules/e-ctl-stock-2/#e-ctl-stock-172)).
4. Limit: walk forward (backward when trimming from the last entry) until the balance is used up, taking min(absolute entry quantity, balance), rounding the balance at entry precision, and keep the original order. A shortage is not refused here ([E-CTL-STOCK-173](/kb/rules/e-ctl-stock-2/#e-ctl-stock-173)).
5. Finalise: absolute quantities and value changes, negated for Outward; copy warehouse, posting instant, voucher, line, direction and item to the entries; refresh the incoming rate (not for transaction types other than Inward or Outward, nor for installation notes, job cards, maintenance schedules and pick lists); recompute total quantity, amount and average rate (total amount / total quantity when non-zero); entry value change = signed quantity x incoming rate ([E-CTL-STOCK-171](/kb/rules/e-ctl-stock-2/#e-ctl-stock-171)).
6. Save as draft when submission is suppressed; else submit and check for conflicting later entries (same serials, or later reconciliations or batch movements), refusing with a request to deal with those first. This check is skipped for cancelled callers, landed cost and adjustment vouchers. The copy is saved or submitted with permission and validation checks bypassed ([E-CTL-STOCK-171](/kb/rules/e-ctl-stock-2/#e-ctl-stock-171)).

#### INV-R-421 Net picks per batch and warehouse
Picked quantity per batch and warehouse starts at zero and adds each entry's signed quantity; entries without a batch are ignored ([E-CTL-STOCK-189](/kb/rules/e-ctl-stock-2/#e-ctl-stock-189)).

#### INV-R-422 Direction of a bundle on other lines
For lines other than packed and supplied: start from the line direction. Stock Entry: Outward with a source warehouse, else Inward. Otherwise a missing direction is Outward, except Inward for Purchase Receipt and Purchase Invoice. Subcontracting Receipt: finished lines Inward, other child tables Outward. Stock Reconciliation: Inward. Last, a return other than a Stock Entry is Inward, except Outward for the two purchase documents and the subcontracting receipt item ([E-CTL-STOCK-380](/kb/rules/e-ctl-stock-4/#e-ctl-stock-380)).

### 4.64 Returns: identities, bundles and quantities

#### INV-R-423 Return bundles on submission
For a return the system must build return bundles from the item lines: ordinary quantities first, then rejected quantities for Purchase Invoice, Purchase Receipt and Subcontracting Receipt only. This runs on submission of Delivery Note and Sales Invoice (item and packed lines; invoice only when it updates stock), of point-of-sale invoice, purchase invoice that updates stock, purchase receipt and subcontracting receipt, before typed serial and batch values are converted, and in the ledger preview. Other documents do nothing ([E-CTL-STOCK-033](/kb/rules/e-ctl-stock-1/#e-ctl-stock-033)).

#### INV-R-424 Whether a returned line needs a rejected bundle
A return line marked as drawing from the rejected warehouse needs a new bundle exactly when it has no main bundle. Any other line needs a rejected bundle when it has a rejected warehouse, a non-zero rejected stock quantity and no rejected bundle ([E-CTL-STOCK-038](/kb/rules/e-ctl-stock-1/#e-ctl-stock-038)).

#### INV-R-425 Allocating returned serials and batches
The system must pick returned identifiers from what is still returnable on the original line, and deduct each pick so that two lines cannot take the same stock ([E-CTL-STOCK-035](/kb/rules/e-ctl-stock-1/#e-ctl-stock-035), [E-CTL-STOCK-037](/kb/rules/e-ctl-stock-1/#e-ctl-stock-037)).
- Rejected path: availability is the rejected quantity and warehouse, or the stock quantity and ordinary warehouse when the line draws from the rejected warehouse. A line without reference data is skipped. When reference data exists but the signed net quantity is zero or missing, refuse, naming item and warehouse ([E-CTL-STOCK-034](/kb/rules/e-ctl-stock-1/#e-ctl-stock-034)).
- The created bundle goes to the main link when drawing from the rejected warehouse (serial and batch text cleared), else to the rejected link (rejected serial and ordinary batch text cleared) ([E-CTL-STOCK-035](/kb/rules/e-ctl-stock-1/#e-ctl-stock-035)).
- Ordinary path: a line with availability data gets a bundle in the main link and typed batch and serial cleared; only Sales Invoice and Delivery Note lines then take the bundle average as incoming rate. Lines without availability data are left unchanged without refusal ([E-CTL-STOCK-037](/kb/rules/e-ctl-stock-1/#e-ctl-stock-037)).
- When nothing is picked the link is written empty, the typed values are still cleared and no error is raised at this step ([E-CTL-STOCK-035](/kb/rules/e-ctl-stock-1/#e-ctl-stock-035), [E-CTL-STOCK-037](/kb/rules/e-ctl-stock-1/#e-ctl-stock-037)).

#### INV-R-426 Stock quantity of a return line
The signed stock quantity of a selling or buying return line for a warehouse must be: on cancellation the quantity of the posted movement; otherwise the allocation from the remaining balance of the original line, and only when no such balance exists the line quantity x conversion factor rounded at stock quantity precision ([E-CTL-STOCK-070](/kb/rules/e-ctl-stock-1/#e-ctl-stock-070)).
The posted movement is one matching uncancelled ledger entry of the line and warehouse (negative for a purchase receipt or stock-updating purchase invoice, positive otherwise; no summing), normalised as quantity x 1 for a stock receipt and x -1 otherwise; on cancellation only line, warehouse, cancellation marker and direction are used, without ordering; no entry gives zero ([E-CTL-STOCK-075](/kb/rules/e-ctl-stock-1/#e-ctl-stock-075)).
Earlier lines of the same original line in the same warehouse scope are replayed against the balances before the current line, when they post stock (the selling side requires a stock item with non-zero stock quantity); a line that does not post only reduces the unrounded balance by quantity x conversion factor ([E-CTL-STOCK-074](/kb/rules/e-ctl-stock-1/#e-ctl-stock-074)).

#### INV-R-427 Return pool balances
Returnable balances per identity: each historical movement is negated only when its own voucher type is Sales Invoice or Delivery Note; added to the total and to the serial balance, else the batch balance; the latest incoming rate per identity is kept ([E-CTL-STOCK-408](/kb/rules/e-ctl-stock-4/#e-ctl-stock-408); point-of-sale invoice bundles are not inverted, see Do not copy).

#### INV-R-428 Picking returned serials and batches
- Serials (when the availability holds serials): absolute requested units (rejected converted at stock quantity precision); serials with non-zero balance, restricted to the warehouse for the purchasing types; when more than requested take the first n then sort, else take all without refusal; batch picking is then skipped ([E-CTL-STOCK-409](/kb/rules/e-ctl-stock-4/#e-ctl-stock-409)).
- Batches: demand = absolute stock units (rejected: rejected units x factor, rounded) ; in map order invert balances for internal customers, skip non-positive; for Purchase Receipt, Purchase Invoice and Subcontracting Receipt cap by warehouse availability through posting time (stock level mode: no expiry, disabled, point-of-sale or future checks). Take min(remaining, capped). A partial pick is not refused here; if the cap blocked everything, refuse naming the batch and warehouse ([E-CTL-STOCK-410](/kb/rules/e-ctl-stock-4/#e-ctl-stock-410)).
- Draft bundle: Inward for Sales Invoice, Delivery Note and point-of-sale invoice, else Outward; internal customers force outward from the target warehouse; refuse an empty or zero quantity; an outward bundle whose rounded absolute total falls short of the movement is refused for insufficient quantity; no entries means no bundle ([E-CTL-STOCK-411](/kb/rules/e-ctl-stock-4/#e-ctl-stock-411)).
- Afterwards remove picked serials and reduce batch balances (add for internal customers), rounded at entry precision ([E-CTL-STOCK-412](/kb/rules/e-ctl-stock-4/#e-ctl-stock-412)).

### 4.65 Billed percentage

#### INV-R-429 Billed percentage after a delivery return
- The billing comparison sums line amounts. For a Delivery Note it computes the returned value as round(returned stock units / factor (or one), line quantity precision) x rate, summed. Only when the returned value is strictly less than the total amount is each line reference replaced by amount - (returned quantity / factor) x rate ([E-CTL-STOCK-098](/kb/rules/e-ctl-stock-1/#e-ctl-stock-098)).
- For a Delivery Note return linked to an original, the return's own billed percentage must be computed as in INV-R-430 (with the optional settled quantity); otherwise line billed amounts are compared against the chosen reference. The completion adjustment applies, the target status is refreshed and an unchanged value is not written when modification updates are disabled ([E-CTL-STOCK-099](/kb/rules/e-ctl-stock-1/#e-ctl-stock-099)). Sales orders use their own version of this step ([E-CTL-STOCK-099](/kb/rules/e-ctl-stock-1/#e-ctl-stock-099)).

#### INV-R-430 Ordinary and returned billed percentage
- Without an explicit percentage: per child, contribution = min(|billed|, |reference|); percentage = round(100 x sum of contributions / sum of |reference|, 6); zero without a positive denominator; values from 99.999999 become 100. This rounding is ties-to-even whatever the system rounding method ([E-CTL-STOCK-382](/kb/rules/e-ctl-stock-4/#e-ctl-stock-382)).
- For a Delivery Note return with an original: take the settled quantities (fetched for the original only when not supplied) and reread the return's lines (missing credited or settled quantities are zero); if all amounts are zero use quantities and invoiced quantities; per line add |billed| and |amount| x settled quantity / |quantity| (zero quantity gives zero settlement), capped at |amount|; percentage = round(100 x sum / sum of |amount|, 6), zero on zero total, same completion threshold ([E-CTL-STOCK-383](/kb/rules/e-ctl-stock-4/#e-ctl-stock-383)).

### 4.66 Updates of source documents, orders and projects

#### INV-R-431 Blanket order consumption
For every blanket order referenced by the document (plus any passed by an edit), processed once each in sorted order under an update lock, the system must recompute ordered quantity: submitted Sales Orders for selling, otherwise submitted Purchase Orders; sum of stock quantity per item, except that a Stopped or Closed order counts delivered (sales) or received (purchase) quantity x conversion factor, empty as zero. The total is written on every blanket order line, zero when an item has none. No reference writes nothing ([E-CTL-STOCK-105](/kb/rules/e-ctl-stock-1/#e-ctl-stock-105)).
Architecture-neutral requirement: the locks must be taken in one deterministic order ([E-CTL-STOCK-105](/kb/rules/e-ctl-stock-1/#e-ctl-stock-105)).

#### INV-R-432 Project material cost and margin after a document
For every distinct non-empty project on the document header and item lines the system must, under a lock on the project, store: material cost = minus the sum of value differences of uncancelled movements of the project from Stock Entry (purpose other than Material Receipt, empty purpose included), Delivery Note and Sales Invoice, plus additional and landed costs of the project's lines on submitted non-receipt stock entries; gross margin = billed - costing - purchase - material cost; margin percentage of billed (zero when billing is zero). The modification time is not changed ([E-CTL-STOCK-126](/kb/rules/e-ctl-stock-2/#e-ctl-stock-126)). See INV-R-291 for the same figure refreshed by a replay.

#### INV-R-433 Order updates from a subcontracting receipt
For each linked Subcontracting Order: a cancelled order always blocks, a closed order blocks non-returns (returns are allowed). Then update ordered quantity, then subcontract reserved quantity, for the collected order lines: ordered quantities once per distinct stocked item and warehouse, reservations for supplied rows of those lines on material and reserve warehouse. Unlinked rows do not take part ([E-CTL-STOCK-287](/kb/rules/e-ctl-stock-3/#e-ctl-stock-287)). The two bin figures are recalculated per [E-CTL-STOCK-433](/kb/rules/e-ctl-stock-4/#e-ctl-stock-433) and [E-CTL-STOCK-434](/kb/rules/e-ctl-stock-4/#e-ctl-stock-434).

#### INV-R-434 Order status after subcontracting events
A Subcontracting Order refreshes its own status. A Subcontracting Receipt refreshes each distinct linked order, on submit and cancel without updating bins; a return against a Closed order passes status Closed so it stays closed, otherwise status is evaluated automatically ([E-CTL-STOCK-390](/kb/rules/e-ctl-stock-4/#e-ctl-stock-390)) ([E-CTL-STOCK-292](/kb/rules/e-ctl-stock-3/#e-ctl-stock-292)).

#### INV-R-435 Material request refresh from a subcontracting document
Each linked Material Request must have requested quantities refreshed for the collected lines; a Stopped or Cancelled request blocks submission only. For each distinct stocked item and warehouse of those lines the balance's requested figure is recomputed from submitted, not Stopped requests with stock units above ordered units: sum of differences for Purchase, Manufacture, Customer Provided, Material Transfer and Subcontracting, minus Material Issue, zero when none ([E-CTL-STOCK-298](/kb/rules/e-ctl-stock-3/#e-ctl-stock-298)).

#### INV-R-436 Subcontracting order status
Status priority on refresh: cancelled gives Cancelled; a submitted order past Draft (which first becomes Open) is Completed at receipt percentage 100 or more, Partially Received above zero, else by transfer progress ([E-CTL-STOCK-390](/kb/rules/e-ctl-stock-4/#e-ctl-stock-390)). Transfer progress: nothing supplied gives Open; any material supplied below required (rounded at supplied precision) gives Partial Material Transferred; else Material Transferred ([E-CTL-STOCK-391](/kb/rules/e-ctl-stock-4/#e-ctl-stock-391)).
- Leaving or refreshing away from Closed is refused when the purchase order is Closed or On Hold ([E-CTL-STOCK-390](/kb/rules/e-ctl-stock-4/#e-ctl-stock-390)).
- Persist changed statuses, release reservations on Closed, update requested quantities, and with bin updating (default; receipt submit and cancel turn it off) ordered, reserved and work order subcontracted quantities of linked job cards ([E-CTL-STOCK-390](/kb/rules/e-ctl-stock-4/#e-ctl-stock-390)).
- A return on a Closed order requests Closed ([E-CTL-STOCK-390](/kb/rules/e-ctl-stock-4/#e-ctl-stock-390)).
- Release on Closed: submitted reservations with delivered + transferred + consumed below reserved, oldest first; with transfer or consumption reduce reserved to that sum and child quantities to delivery, refreshing status, voucher, release and bin; cancel the rest without notification; releasing unused ones needs write permission on the order ([E-CTL-STOCK-390](/kb/rules/e-ctl-stock-4/#e-ctl-stock-390)).

#### INV-R-437 Ordered stock after a subcontracting receipt
For each distinct stocked item and warehouse: ordered = sum over submitted purchase order and subcontracting order lines with ordered units above received, excluding Closed orders, Delivered purchase orders, supplier-delivered lines (empty flag = no) and Completed subcontracting orders, of (ordered - received) x conversion factor, rounded per line only for whole-number units. Write ordered and projected quantity together only when the number changes. A cancelled order blocks, a closed one blocks non-returns ([E-CTL-STOCK-433](/kb/rules/e-ctl-stock-4/#e-ctl-stock-433)).

#### INV-R-438 Subcontract reservation after a receipt
For each selected supplied material and reserve warehouse: per submitted order not Closed and below 100 percent received, required - supplied (empty = zero); sum only positive balances; write the subcontract-reserved figure and then projected = actual + ordered + requested + planned - reserved - production - subcontract - plan reserved ([E-CTL-STOCK-434](/kb/rules/e-ctl-stock-4/#e-ctl-stock-434)). This is the computation of INV-R-206 triggered by receipts.

### 4.67 Internal transfer and bundle adjustment

#### INV-R-439 Dispatched quantity of an internal receipt
The received-against-dispatched check of an internal transfer (INV-R-119) must take net dispatched per dispatch line and item from the submitted Delivery Note (for a purchase receipt) or Sales Invoice (for a purchase invoice): sum of line quantity - returned stock units / conversion factor (empty factor is one). A sales invoice has no return contribution ([E-CTL-STOCK-117](/kb/rules/e-ctl-stock-1/#e-ctl-stock-117)).
For a Delivery Note with product bundles, each dispatched parent line is replaced by its packed components: pending = packed quantity x share of the parent not returned - component quantity received, with the parent stock quantity (else quantity) as denominator and zero when it is zero; unmatched packed lines are skipped; no rounding. The caller supplies no received quantity, so nothing is subtracted there ([E-CTL-STOCK-118](/kb/rules/e-ctl-stock-1/#e-ctl-stock-118); see Do not copy).

#### INV-R-440 Balancing the last bundle entry to a requested total
When a copied bundle is adjusted to a requested total, only the last entry must be set to absolute total - sum of absolute preceding quantities, with no floor and no rounding. The transfer then takes absolute values, so a negative residual changes the magnitude total. An empty entry list cannot be adjusted ([E-CTL-STOCK-183](/kb/rules/e-ctl-stock-2/#e-ctl-stock-183); see Do not copy).

### 4.68 Warehouse capacity

#### INV-R-441 Capacity check on receipt
When at least one enabled putaway rule exists, the system must refuse a document whose net receipt into an item and warehouse exceeds the free space of that pair's enabled rule ([E-CTL-STOCK-120](/kb/rules/e-ctl-stock-1/#e-ctl-stock-120)).
1. Net movement per item and non-empty warehouse, by document type:
   - Stock Entry: minus transfer units at the source, plus at the target.
   - Subcontracting Receipt: minus consumption at the supplier warehouse; plus accepted and rejected quantity x factor at their warehouses.
   - Buying lines: accepted and non-zero rejected quantity converted separately at stock quantity precision; minus accepted units at a populated source warehouse. For an internal-supplier (same company) purchase receipt or stock-updating invoice with non-zero rejection and no main bundle or with a rejected bundle, subtract the combined units converted once instead.
   - Sales lines: minus stock units at the source, plus at any target; an enabled product bundle parent is replaced by its packed lines matched on parent line and item, using packed quantity and packed (else parent) warehouse.
2. Round at stock capacity precision; only positive net pairs with a matching enabled rule (exact pair) are compared.
3. Free space = max(capacity - balance on the current date, 0). Equality passes.

Refusal names the received quantity, item, warehouse and free capacity and suggests reducing the quantity or changing the rule. A disabled rule is ignored ([E-CTL-STOCK-120](/kb/rules/e-ctl-stock-1/#e-ctl-stock-120)).

### 4.69 Accounting for stock on documents

#### INV-R-442 Item inventory account map of a document
The system must build one item-to-inventory-account map from the item, packed, supplied and stock-item tables of the document in that order, skipping empty ones, each resolved for the voucher company through the item account lookup, keyed by the line's raw material code when it has one, else its item code ([E-CTL-STOCK-184](/kb/rules/e-ctl-stock-2/#e-ctl-stock-184)). A later table overwrites an earlier entry for the same item. An item with no account at any level is absent, and no lines give an empty map ([E-CTL-STOCK-011](/kb/rules/e-ctl-stock-1/#e-ctl-stock-011)).

#### INV-R-443 Accounting precision, rows and dimensions
- The accounting precision used must be that of the debit-in-account-currency figure of the general ledger, unless a precision is already set for the request ([E-CTL-STOCK-058](/kb/rules/e-ctl-stock-1/#e-ctl-stock-058)).
- A reconciliation has no line accounts, so the system must produce one accounting line per stock ledger line key with the document's expense account and cost center, marked opening only when the purpose is Opening Stock ([E-CTL-STOCK-059](/kb/rules/e-ctl-stock-1/#e-ctl-stock-059)).
- For other documents the main lines receive the supplied default expense account and cost center only where the line field is empty; existing values are kept ([E-CTL-STOCK-060](/kb/rules/e-ctl-stock-1/#e-ctl-stock-060)).

#### INV-R-444 Building one general ledger leg
A stock accounting leg must hold account, cost center, debit, credit, contra account and remarks; project, voucher line, amounts in each account currency and posting date only when they have a value; then supplied dimensions, which override. Project defaults to the header; scalar accounting dimensions come from the header, a line value replacing it and explicit values replacing both; the account currency is resolved from the account ([E-CTL-STOCK-127](/kb/rules/e-ctl-stock-2/#e-ctl-stock-127)). Currency conversion of the leg is as in [E-CTL-STOCK-423](/kb/rules/e-ctl-stock-4/#e-ctl-stock-423).

#### INV-R-445 Cancelling accounting with exchange journals
When a document's accounting is cancelled outside a repost, submitted exchange gain or loss journals linked to it must first be cancelled, for Sales Invoice, Purchase Invoice, Payment Entry and Journal Entry only. Stock accounting cancellation then runs only when any general ledger entry exists for the voucher type and number, whatever its cancelled flag. Stock documents such as receipts and delivery notes get no journal cleanup ([E-CTL-STOCK-095](/kb/rules/e-ctl-stock-1/#e-ctl-stock-095)). The reversal itself is INV-R-084.

#### INV-R-446 Expense-added-to-stock account pair
The expense-added-to-stock account and its contra account for an item and company must be resolved as follows ([E-CTL-STOCK-185](/kb/rules/e-ctl-stock-2/#e-ctl-stock-185)).
1. Take both from the item's default row of the company.
2. If the expense account is empty, replace both with the item group row; if still empty, replace both with the brand row. The contra account alone never triggers this. Only the item's own group is read, not parent groups.
3. Fill each still-empty account from the company separately.
The lookup returns the pair even when incomplete; the caller decides whether to refuse ([E-CTL-STOCK-056](/kb/rules/e-ctl-stock-1/#e-ctl-stock-056)). This adds detail to INV-R-273.

#### INV-R-447 Accounting of accepted subcontracted goods
With perpetual inventory, for a receipt line with non-zero rate and accepted quantity and a resolved inventory account ([E-CTL-STOCK-395](/kb/rules/e-ctl-stock-4/#e-ctl-stock-395)):
1. Debit inventory with the signed stock value difference of the one active movement of the line and warehouse (contra item expense).
2. Credit item expense with the residual (difference - service cost).
3. Credit service expense (else item expense) with the service cost.
Service cost = round(service cost per unit x basis quantity, item amount precision). Basis: accepted + rejected + loss; for accepted linked returns with a matching original line of non-zero accepted units, accepted x original received / accepted.
The inventory account is the item-mode mapping or the warehouse account ([E-CTL-STOCK-014](/kb/rules/e-ctl-stock-1/#e-ctl-stock-014)); an unresolved account for a non-group company warehouse, or a missing item mapping, is refused. Item cost center and dimensions, project else header. Without an active movement the debit has no amount and the residual is minus the service cost. Landed cost entries follow. Cancellation per [E-CTL-STOCK-385](/kb/rules/e-ctl-stock-4/#e-ctl-stock-385).

#### INV-R-448 Value difference of a subcontracting receipt
With perpetual inventory, for a line with non-zero accepted rate and quantity and a resolved inventory account, loss = round(line amount - stock value change, item amount precision). When non-zero, debit the company stock adjustment account and credit item expense (signed). The account is read without refusing when unset. Without an active movement the subtraction fails. When no inventory account resolves, the warehouse is collected for a warning after the cost entries ([E-CTL-STOCK-396](/kb/rules/e-ctl-stock-4/#e-ctl-stock-396); see Do not copy).

#### INV-R-449 Accounting of supplied materials consumed
With perpetual inventory, for each finished line, every non-zero supplied amount (even without accepted output) must credit raw material inventory (item-mode) or the supplier warehouse inventory and debit material expense, else the finished line's expense, with the material then finished cost center, finished project else header, and finished dimensions. A missing account is refused ([E-CTL-STOCK-397](/kb/rules/e-ctl-stock-4/#e-ctl-stock-397)).

#### INV-R-450 Accounting of additional cost and landed cost on a receipt
With perpetual inventory:
- Additional cost: debit item expense with received quantity x additional cost per unit (only when the per-unit cost is non-zero, unrounded); credit every additional cost account with the base amount when it is non-zero or the account currency is foreign, else the row amount; header cost center or company default, no contra account ([E-CTL-STOCK-398](/kb/rules/e-ctl-stock-4/#e-ctl-stock-398)).
- Landed cost: when a line has landed cost with allocations and a non-zero allocated amount, credit the landed cost expense account and enter a negative credit on item expense, both against inventory; value is the base amount when non-zero or the account currency is foreign, else the amount, with the allocated amount as account-currency value. Allocation side uses the cost's dimensions (item as fallback), offset uses item dimensions. Inventory is resolved before amounts are checked ([E-CTL-STOCK-399](/kb/rules/e-ctl-stock-4/#e-ctl-stock-399)).

#### INV-R-451 Account currency and transaction currency of a stock leg
For each stock accounting leg with an account ([E-CTL-STOCK-423](/kb/rules/e-ctl-stock-4/#e-ctl-stock-423)):
- A missing currency comes from the account (company currency when the account has none). Except for Journal Entry, Period Closing Voucher, Payment Entry, Purchase Receipt, Purchase Invoice and Stock Entry it must be the company or voucher currency, else refused with the choices.
- Outside the first three of those types account balances use the explicit transaction rate or voucher conversion rate. A non-zero account amount given is kept; else company amounts are copied for company-currency accounts, or divided by the rate and rounded to 2 decimals. A foreign account without a rate is refused.
- Except for Purchase Invoice, Sales Invoice, Journal Entry and Payment Entry, set transaction currency and rate (absent rate = 1) and derive transaction amounts from account amounts when currencies match, else base / voucher rate, unrounded.

#### INV-R-452 Account map input
Inventory account resolution must accept either a document row or a plain mapping, resolving by item or warehouse from the same fields ([E-CTL-STOCK-413](/kb/rules/e-ctl-stock-4/#e-ctl-stock-413)).

#### INV-R-453 Accounts for expenses added to stock (refusal)
The pair of [E-CTL-STOCK-444](/kb/rules/e-ctl-stock-4/#e-ctl-stock-444) is resolved as in INV-R-446 (item defaults, else item group as a whole, else brand, chosen by the main account only; blanks then filled from the company) ([E-CTL-STOCK-444](/kb/rules/e-ctl-stock-4/#e-ctl-stock-444), [E-CTL-STOCK-185](/kb/rules/e-ctl-stock-2/#e-ctl-stock-185)). Posting must be refused when either account stays blank, telling the user to set the named field on the company or item defaults; nothing is booked for a zero amount or a non-stock item ([E-CTL-STOCK-444](/kb/rules/e-ctl-stock-4/#e-ctl-stock-444)).

### 4.70 Landed cost

#### INV-R-454 Collecting landed charges for a document
- Submitted landed cost lines that name the document are grouped by stock entry line (Stock Entry) or purchase receipt line (other documents); amount = sum of applicable charges, cost center = the maximum cost center in database order ([E-CTL-STOCK-079](/kb/rules/e-ctl-stock-1/#e-ctl-stock-079)).
- Every item line gets the matched total in memory, zero without a match; the caller persists it. A matched cost center is written at once only when the line has none and the matched value is populated ([E-CTL-STOCK-078](/kb/rules/e-ctl-stock-1/#e-ctl-stock-078)). The landed cost voucher runs this for each listed receipt and then recalculates subcontracting receipt amounts or the valuation rate of other receipts ([E-CTL-STOCK-078](/kb/rules/e-ctl-stock-1/#e-ctl-stock-078)).

#### INV-R-455 Which documents get landed cost accounting
Landed cost accounts must be allocated only when at least one main line has a non-zero landed amount (negative counts) and a submitted landed cost voucher lists this document among its receipts ([E-CTL-STOCK-080](/kb/rules/e-ctl-stock-1/#e-ctl-stock-080)).

#### INV-R-456 Splitting each landed charge over lines
For every landed cost line that references the document and every charge row of that voucher, the system must accumulate amount and base amount separately per account and accounting dimensions, and return them per item and receipt line, without rounding ([E-CTL-STOCK-082](/kb/rules/e-ctl-stock-1/#e-ctl-stock-082)).
- With a positive total weight: share = charge amount x item weight / total weight, in each currency.
- Otherwise: base amount = the item's full applicable charges; the other amount = applicable charges / charge exchange rate, a missing rate counting as one. Each charge row adds this full amount, so several charge rows multiply it ([E-CTL-STOCK-082](/kb/rules/e-ctl-stock-1/#e-ctl-stock-082); see Do not copy).

### 4.71 Subcontracting and supplied material costing

#### INV-R-457 Supplied material cost per finished line
For each finished line the supplied cost = sum over its supplied rows of round(consumption x effective rate, row amount precision), the sum not rounded again ([E-CTL-STOCK-291](/kb/rules/e-ctl-stock-3/#e-ctl-stock-291)).
- Only old purchase-order flow runs with rate reset on (default) and stocked material look up a new rate, at the supplier warehouse and posting instant, without company, voucher identity or zero permission; method from item, else stock settings, else FIFO; a missing rate uses the general fallback ([E-CTL-STOCK-388](/kb/rules/e-ctl-stock-4/#e-ctl-stock-388)) with the warehouse company deciding the perpetual test. Only a positive result replaces the rate ([E-CTL-STOCK-291](/kb/rules/e-ctl-stock-3/#e-ctl-stock-291)).
- New-flow rows and replays keep the stored rate; amounts are still rewritten. Refusal: no rate at all under perpetual inventory asks for a rate, stock or zero-valuation permission ([E-CTL-STOCK-291](/kb/rules/e-ctl-stock-3/#e-ctl-stock-291)).
- The sum becomes the line's supplied material cost and part of its valuation rate ([E-CTL-STOCK-291](/kb/rules/e-ctl-stock-3/#e-ctl-stock-291)).

#### INV-R-458 Additional cost per finished unit
For subcontracting orders and receipts the additional cost per unit of primary (unmarked) finished rows must be computed as follows ([E-CTL-STOCK-293](/kb/rules/e-ctl-stock-3/#e-ctl-stock-293), [E-CTL-STOCK-294](/kb/rules/e-ctl-stock-3/#e-ctl-stock-294), [E-CTL-STOCK-295](/kb/rules/e-ctl-stock-3/#e-ctl-stock-295)).
1. Total = sum of the cost rows' amounts (not base amounts; accounts must be in company currency).
2. Targeted rows add to their named finished line; a target outside the finished goods is refused naming the cost row ([E-CTL-STOCK-294](/kb/rules/e-ctl-stock-3/#e-ctl-stock-294)).
3. Residual = total - targeted, at total cost precision; spread only when non-zero.
4. Weights: costing quantity (accepted + rejected + process loss), or in Amount mode the row amount; on a receipt the amount less costing quantity x previous unit additional cost x bill cost allocation fraction (percentage / 100, one without a bill). A zero total weight is refused. The setting "distribute additional costs based on" picks Amount or quantity (default Qty) ([E-CTL-STOCK-295](/kb/rules/e-ctl-stock-3/#e-ctl-stock-295)).
5. Accumulate weights in row order: cumulative = round(cost x cumulative weight / total weight, precision), share = round(cumulative - previous cumulative, precision) ([E-CTL-STOCK-295](/kb/rules/e-ctl-stock-3/#e-ctl-stock-295)).
6. Unit cost = (targeted + share) / costing quantity, zero when that is zero, stored unrounded; marked rows are not rewritten ([E-CTL-STOCK-293](/kb/rules/e-ctl-stock-3/#e-ctl-stock-293)).
- On an order, Amount-mode row amounts are first reset to quantity x (material + service cost per unit); on a receipt in Amount mode with cost rows quantities and amounts are recalculated once before and once after the split; returns linked to an original are not spread by the normal receipt path ([E-CTL-STOCK-295](/kb/rules/e-ctl-stock-3/#e-ctl-stock-295)).

#### INV-R-459 Incoming rate for a supplied material
When no return rate or rejection override applies, the material rate must be chosen as follows ([E-CTL-STOCK-387](/kb/rules/e-ctl-stock-4/#e-ctl-stock-387)).
1. Standard Cost: latest submitted cost of item and company effective by the posting date or today.
2. Else serial bundle, batch bundle, then typed serial and typed batch (typed only without bundle), returning that result directly. Serial items with per-serial valuation off skip both. Batch pricing is skipped when global pooled valuation is on unless a referenced batch is individually valued. The bundle paths require the item to be tracked; typed paths do not test the flags.
3. Else the latest uncancelled ledger row at or before the instant (current voucher not excluded): FIFO or LIFO queue average (negative demand prices only the removed layers; zero on zero units), or the Moving Average rate.
4. Only when no rate exists, including a standard item with no cost in force, the general fallback.
Method: item, then company; without company, stock settings or FIFO ([E-CTL-STOCK-387](/kb/rules/e-ctl-stock-4/#e-ctl-stock-387)).

General fallback ([E-CTL-STOCK-388](/kb/rules/e-ctl-stock-4/#e-ctl-stock-388)): latest non-negative rate of item and warehouse from uncancelled prior movements (same voucher excluded; a zero counts; equal timestamps allowed without a creation boundary); else the first non-zero of item valuation rate, standard rate or buying price per stock unit in company currency (one unordered price row, divided by the unit factor); else zero. With perpetual inventory and zero not allowed this is refused naming item and voucher. The material request passes no zero allowance. These rules apply the lookup of INV-R-224 and INV-R-067 to supplied materials.

#### INV-R-460 Repricing secondary outputs and receipt values after a material rate change
When a supplied rate changed at its precision, secondary rows are priced first, then primary rows.
Secondary rows ([E-CTL-STOCK-424](/kb/rules/e-ctl-stock-4/#e-ctl-stock-424)):
- Linked returns take the original receipt's posted incoming rate. Otherwise Valuation Rate rows refresh at the row or header warehouse at posting time (kept when the lookup is empty or zero).
- Manual and Valuation Rate rows use received - process loss units and add quantity x rate to the own cost of their finished line.
- Other non-return secondary rows with non-zero net quantity, a bill output and a matching secondary line: rate = ((material + additional + landed + service cost per unit) x finished received units - own cost) x allocation percentage / 100 / net units; landed per unit divides by received or accepted units, zero without either. Amount = net units x rate. Linked returns reuse the original percentages (excluding Manual and Valuation Rate).
Primary rows ([E-CTL-STOCK-425](/kb/rules/e-ctl-stock-4/#e-ctl-stock-425)):
- Unit cost = material + service + additional + landed - secondary per unit. Linked returns restore the original service cost (zero on rejected returns) and, with accepted quantity, the original secondary unit cost; else own cost / received or accepted units.
- Bill rows: received = accepted + rejected + loss; extended cost = received x rate (accepted linked returns with original units: accepted x original received / original accepted x (rate - unit additional cost) + received x unit additional cost); amount = extended x (100 - allocated) / 100; rate = amount / accepted, else rejected (zero divisor unguarded).
- Without a bill: quantity = received - loss, amount = quantity x rate.
- Receipt totals sum accepted plus rejected and amounts over all rows. See INV-R-306, which describes the same arithmetic on replay.

### 4.72 Stock movements, sequencing and rounding

#### INV-R-461 Supplier material movements
Each supplied row must write a movement of the raw material at the supplier warehouse: quantity = -round(consumed quantity, supplied consumption precision), linked to its finished line, with that line's project or the header project. On returns the incoming rate is the material rate and recalculation is enabled; otherwise both are zero. Buying documents post these only in the old purchase-order flow. Cancellation negates them under [E-CTL-STOCK-384](/kb/rules/e-ctl-stock-4/#e-ctl-stock-384) ([E-CTL-STOCK-288](/kb/rules/e-ctl-stock-3/#e-ctl-stock-288)).

#### INV-R-462 Order of posting a subcontracting receipt
Posting a subcontracting receipt must first refresh order commitments, then write supplier consumption movements, then the finished goods movements, so that a replay revalues materials before the goods made from them. On cancellation the same rows are built and negated ([E-CTL-STOCK-289](/kb/rules/e-ctl-stock-3/#e-ctl-stock-289)).
- Accepted movement: stock items with a warehouse, quantity x conversion factor when non-zero, rate recalculation requested. Not a return: incoming rate = line rate rounded to 6 places when the rate field precision is 6 or less, else 9. Return: outgoing rate from the original ([E-CTL-STOCK-389](/kb/rules/e-ctl-stock-4/#e-ctl-stock-389)), none for serial items with per-serial valuation off. Negative stock and landed cost flags are off by default ([E-CTL-STOCK-289](/kb/rules/e-ctl-stock-3/#e-ctl-stock-289)).
- Rejected movement: separate movement to the rejected warehouse with the rejected bundle, quantity = rejected x factor, incoming rate zero (returns too), no recalculation; the accepted movement need not be non-zero. A line without an ordinary warehouse moves neither quantity; non-stock finished items move nothing while consumption is still posted ([E-CTL-STOCK-289](/kb/rules/e-ctl-stock-3/#e-ctl-stock-289), [E-CTL-STOCK-290](/kb/rules/e-ctl-stock-3/#e-ctl-stock-290)).

#### INV-R-463 Submit and cancel sequence of a subcontracting receipt
Submit ([E-CTL-STOCK-393](/kb/rules/e-ctl-stock-4/#e-ctl-stock-393)): refuse closed or on-hold orders; check bill required quantities; update previous documents; order status without bins; return bundles, then bundles from typed values (items, supplied); returned identity checks; reservations; stock posting; consumed quantities on orders; consumed batches (rows with positive consumption, not returns, no expiry test); accounting; future reposting; status; a purchase receipt when "auto create purchase receipt" is on; job cards and production plan.
Cancel ([E-CTL-STOCK-394](/kb/rules/e-ctl-stock-4/#e-ctl-stock-394)): exempt links from general ledger, stock ledger, repost, bundle and inspection records; refuse closed or on-hold orders; update previous documents; consumed quantities; order status; reverse stock; rebuild reservations; reverse accounting; repost; status; clear batch and bundle links of item and supplied rows and cancel those bundles; job cards and plan. A return leaves a Closed order closed.
Architecture-neutral requirement: each sequence must be one atomic unit ([E-CTL-STOCK-393](/kb/rules/e-ctl-stock-4/#e-ctl-stock-393), [E-CTL-STOCK-394](/kb/rules/e-ctl-stock-4/#e-ctl-stock-394)).

#### INV-R-464 Rounding algorithms and numeric input
This gives the algorithms behind INV-R-072.
- Numeric conversion: empty is zero; commas are removed from text; a failed conversion gives zero, except an invalid rounding method, which stops processing and is named. Without precision the value is kept. Method: explicit, else system setting, else legacy banker ([E-CTL-STOCK-420](/kb/rules/e-ctl-stock-4/#e-ctl-stock-420)).
- Legacy banker: scale by 10^precision, round the result to 8 decimals, take the nearest integer, exact halves to even at zero precision and toward positive infinity otherwise, unscale ([E-CTL-STOCK-420](/kb/rules/e-ctl-stock-4/#e-ctl-stock-420)).
- Banker: scale the absolute value and round to 12 decimals; zero stays zero; within tolerance 2^(log2(scaled) - 52) of a half (tolerance below one half) choose even, else nearest with ties to even; restore sign ([E-CTL-STOCK-421](/kb/rules/e-ctl-stock-4/#e-ctl-stock-421)).
- Commercial: zero stays zero; when floating spacing is at least a quarter of the rounding step, quantize the exact decimal form with halves away from zero; else add one spacing in the sign direction and round ([E-CTL-STOCK-422](/kb/rules/e-ctl-stock-4/#e-ctl-stock-422)).

### 4.73 Queuing revaluation

#### INV-R-465 Whether a voucher needs a background repost
When a voucher is not being force-reposted and no later ledger entry exists, the system must still queue a background repost if any item and warehouse pair has more than one uncancelled negative row in the voucher and at least one negative row of the voucher (any pair) has a layer queue other than the empty list; a missing queue value counts as a queue ([E-CTL-STOCK-153](/kb/rules/e-ctl-stock-2/#e-ctl-stock-153); see Do not copy).

#### INV-R-466 Knowing whether later movements exist
Where answers about later movements are cached per voucher, an absent voucher key means unknown and must be looked up; an existing voucher entry that is empty, or lacks the pair, means there are none ([E-CTL-STOCK-161](/kb/rules/e-ctl-stock-2/#e-ctl-stock-161)). Cache discard around posting is INV-R-290.

#### INV-R-467 Creating a revaluation request
- A request takes the given basis, else voucher basis when a voucher number is supplied, else item and warehouse basis. It copies voucher identity, item, warehouse, posting date and time, company, and the zero-rate, landed cost and skip-unchanged choices, and is saved and submitted without link and permission checks ([E-CTL-STOCK-165](/kb/rules/e-ctl-stock-2/#e-ctl-stock-165)). Other options of the caller, such as allow negative stock, are not copied; the history repost of a pair uses 1900-01-01 00:01 ([E-CTL-STOCK-165](/kb/rules/e-ctl-stock-2/#e-ctl-stock-165)).
- With item-based reposting on, one request per eligible item and warehouse pair must be submitted with posting date and time of the movement and zero-rate, landed cost and skip-unchanged options (all false by default), with no voucher type or number; the company is taken from the warehouse by request validation ([E-CTL-STOCK-167](/kb/rules/e-ctl-stock-2/#e-ctl-stock-167)).
- When item-based reposting is on, the repost is forced, no pair request was created and the voucher is submitted, one accounting-only voucher request must be submitted with company, posting date and time read from the voucher ([E-CTL-STOCK-168](/kb/rules/e-ctl-stock-2/#e-ctl-stock-168)).

### 4.74 Subcontracting documents: validation

#### INV-R-468 Cleaning and validating subcontracting documents
Subcontracting Order, Subcontracting Inward Order and Subcontracting Receipt must use their own validation path instead of the trade-document validation:
1. Remove from the service, item, supplied and received tables every row with neither item code nor main item code, renumbering from 1 ([E-CTL-STOCK-191](/kb/rules/e-ctl-stock-2/#e-ctl-stock-191), [E-CTL-STOCK-215](/kb/rules/e-ctl-stock-2/#e-ctl-stock-215)).
2. Set a missing or zero conversion factor of item rows to 1 ([E-CTL-STOCK-191](/kb/rules/e-ctl-stock-2/#e-ctl-stock-191), [E-CTL-STOCK-216](/kb/rules/e-ctl-stock-2/#e-ctl-stock-216)).
3. Check items; generate received materials (inward order) or supplied materials (others) ([E-CTL-STOCK-192](/kb/rules/e-ctl-stock-2/#e-ctl-stock-192)).
4. Check warehouse companies, then refresh raw material valuation ([E-CTL-STOCK-192](/kb/rules/e-ctl-stock-2/#e-ctl-stock-192)).

#### INV-R-469 Warehouses and cost accounts of subcontracting documents
- Every distinct non-empty warehouse in the header and all child tables must belong to the document company; a warehouse without a company passes ([E-CTL-STOCK-194](/kb/rules/e-ctl-stock-2/#e-ctl-stock-194)).
- Every additional cost row with an expense account must have an account in the company currency; refuse with row, account and company currency. Subcontracting orders check this always, receipts only when not a return ([E-CTL-STOCK-193](/kb/rules/e-ctl-stock-2/#e-ctl-stock-193)).

#### INV-R-470 Rejected warehouse on a receipt
- A line with a non-zero rejected quantity and no rejected warehouse takes the header rejected warehouse; with neither, it is refused by row and item. A line that has a destination keeps it ([E-CTL-STOCK-213](/kb/rules/e-ctl-stock-2/#e-ctl-stock-213)).
- A line with a rejected warehouse (even with zero rejected quantity) must not use it as its accepted warehouse ([E-CTL-STOCK-214](/kb/rules/e-ctl-stock-2/#e-ctl-stock-214)).

#### INV-R-471 Item and bill checks on subcontracting lines
Item rows of subcontracting documents must pass these checks. A secondary row is one with a secondary item type or valuation type.

| Check | Applies to | Refusal | Rules |
| --- | --- | --- | --- |
| Item maintains stock | Every main row, secondary included | Name row and item | ([E-CTL-STOCK-217](/kb/rules/e-ctl-stock-2/#e-ctl-stock-217)) |
| Item is flagged as subcontracted | Primary rows | Name row and item | ([E-CTL-STOCK-219](/kb/rules/e-ctl-stock-2/#e-ctl-stock-219)) |
| Bill of materials present | Primary rows; a bill on a secondary row is cleared, even if typed | Name row and item | ([E-CTL-STOCK-224](/kb/rules/e-ctl-stock-2/#e-ctl-stock-224)) |
| Bill is active and submitted, and is for the item or its template | Primary rows with a bill | Inactive or unsubmitted; wrong item | ([E-CTL-STOCK-223](/kb/rules/e-ctl-stock-2/#e-ctl-stock-223)) |
| Delivery warehouse differs from the customer warehouse | Inward order | Name item and row | ([E-CTL-STOCK-218](/kb/rules/e-ctl-stock-2/#e-ctl-stock-218)) |
| Order line reference present (purchase order line for a subcontracting order, sales order line for an inward order) | Primary rows, not receipts | Name row, item and reference type | ([E-CTL-STOCK-220](/kb/rules/e-ctl-stock-2/#e-ctl-stock-220)) |

#### INV-R-472 Ceiling against the underlying order
For each primary row outside a receipt that names an order line: ceiling = round((ordered quantity - subcontracted quantity) / subcontracting conversion factor, quantity precision of that order line), where ordered quantity is the purchase order line quantity or the sales order line stock quantity. A larger row quantity is refused naming row and item; equality passes. Rows naming the same order line are not added together. A missing order line counts as zero available; a zero factor is not guarded ([E-CTL-STOCK-221](/kb/rules/e-ctl-stock-2/#e-ctl-stock-221); see Do not copy).
For a primary row on a subcontracting order (not an inward order or receipt) amount = quantity x rate; other rows keep their amount at this step ([E-CTL-STOCK-222](/kb/rules/e-ctl-stock-2/#e-ctl-stock-222)).

#### INV-R-473 Pending subcontractable quantity
Pending per order line = quantity (purchase order line) or stock quantity (sales order line) - subcontracted quantity, over all lines without status filter and not floored ([E-CTL-STOCK-303](/kb/rules/e-ctl-stock-3/#e-ctl-stock-303)).

### 4.75 Supplied materials

#### INV-R-474 When supplied materials are rebuilt
- New documents, and purchase orders, subcontracting orders and inward orders, always clear the material table and rebuild it ([E-CTL-STOCK-226](/kb/rules/e-ctl-stock-2/#e-ctl-stock-226)).
- Otherwise an empty table stops the comparison; a populated table with no earlier snapshot signals a full rebuild. With history, only new lines, lines with a changed item code or received quantity, and removed lines are marked; other changes are ignored ([E-CTL-STOCK-226](/kb/rules/e-ctl-stock-2/#e-ctl-stock-226)).
- The backflush basis is the buying setting "backflush raw materials of subcontracting based on" (default BOM) only for subcontracting orders; other order types use "Material Transferred for Subcontract" ([E-CTL-STOCK-227](/kb/rules/e-ctl-stock-2/#e-ctl-stock-227)).
- Availability, original transfers, substitutions and the unsupplied batch totals start empty before every calculation ([E-CTL-STOCK-228](/kb/rules/e-ctl-stock-2/#e-ctl-stock-228)).

#### INV-R-475 Material sent to the supplier
- Pending finished quantity per item, order and bill = ordered - received over submitted order lines, not clamped at zero; used only when the backflush basis is not BOM, the document is not the order type itself and orders are linked ([E-CTL-STOCK-230](/kb/rules/e-ctl-stock-2/#e-ctl-stock-230)).
- Transfers are submitted stock entry lines for the linked orders with purpose Send to Subcontractor, or Material Transfer marked as return (negated quantity). They are ordered by posting date, time, creation and line ([E-CTL-STOCK-231](/kb/rules/e-ctl-stock-2/#e-ctl-stock-231)).
- A transfer line with an original item records a substitution; a later one for the same original item replaces an earlier one ([E-CTL-STOCK-232](/kb/rules/e-ctl-stock-2/#e-ctl-stock-232)).
- Availability is grouped by raw material, main item and order: the first line's details, serials and batch balances, summed signed quantity overall and per order line. Inward and outward bundles of these vouchers (submitted, not cancelled, entries not outward-flagged, ordered by bundle posting time) add serials and batch quantities; each serial group also replaces the first row quantity with the signed serial count ([E-CTL-STOCK-243](/kb/rules/e-ctl-stock-3/#e-ctl-stock-243); see Do not copy).

#### INV-R-476 Deducting what earlier receipts consumed
Earlier consumption must be deducted from supplier availability before new allocation.
1. Take the submitted supplied rows of submitted receipts linked to the same orders, returns included, ordered by posting date, time, creation and row. The key is raw material, main item and order. Use their bundle entries; without them rebuild from typed text: each serial counts -1 for positive consumption and +1 otherwise with the row batch; a batch without serials counts minus the consumed quantity ([E-CTL-STOCK-235](/kb/rules/e-ctl-stock-2/#e-ctl-stock-235)). Serial names match exactly, else ignoring case, else are kept as typed ([E-CTL-STOCK-235](/kb/rules/e-ctl-stock-2/#e-ctl-stock-235)).
2. Move serials first: remove a consumed serial, or append a restored one, on the first transfer in priority order that holds it (or originally sent it), and deduct from that transfer and batch ([E-CTL-STOCK-237](/kb/rules/e-ctl-stock-2/#e-ctl-stock-237)).
3. Unassigned quantity = consumed + signed quantities handled by serial or batch; a moved serial takes priority over batch ([E-CTL-STOCK-236](/kb/rules/e-ctl-stock-2/#e-ctl-stock-236)).
4. For every key and batch allocate first against transfers made for the same finished item, then other matching transfers, taking min(outstanding, max(available, 0)) ([E-CTL-STOCK-238](/kb/rules/e-ctl-stock-2/#e-ctl-stock-238)).
5. Any remainder, a net return included, is applied to the own transfer if it exists; positive batched remainders are also kept as unsupplied consumption ([E-CTL-STOCK-239](/kb/rules/e-ctl-stock-2/#e-ctl-stock-239)).
6. A deduction subtracts from overall availability and the named batch without a lower bound; negative deductions restore ([E-CTL-STOCK-240](/kb/rules/e-ctl-stock-2/#e-ctl-stock-240)).
7. Consumption = positive part of original transfer - remaining balance; give it to order lines in order, at most each line's positive sent quantity; negative line balances stay. Then round overall and batch balances at transfer quantity precision ([E-CTL-STOCK-242](/kb/rules/e-ctl-stock-3/#e-ctl-stock-242)).

#### INV-R-477 Rate of a supplied material line
On a Subcontracting Receipt validation every supplied row's rate must be recalculated; a row changes only when old and new differ at the rate precision, then takes the unrounded rate and amount = consumed quantity x rate. If any row changed, the receipt is re-totalled once: supplied amounts are recomputed and summed per finished row; a finished row with accepted quantity and a sum gets supplied cost = sum and cost per unit = sum / received quantity (accepted when received is zero) ([E-CTL-STOCK-195](/kb/rules/e-ctl-stock-2/#e-ctl-stock-195)). Output costing is [E-CTL-STOCK-424](/kb/rules/e-ctl-stock-4/#e-ctl-stock-424) and [E-CTL-STOCK-425](/kb/rules/e-ctl-stock-4/#e-ctl-stock-425).
Rate choice per row, in order ([E-CTL-STOCK-196](/kb/rules/e-ctl-stock-2/#e-ctl-stock-196)):
1. Return (not for Standard Cost material): rows of a finished row that returns rejected quantity to the original rejected warehouse get 0.
2. Else, still only on such a return, the rate the original receipt consumed, first by returned serials or batches, then by the quantity-weighted rate of the original finished row and material; a zero is used.
3. Else the incoming valuation rate ([E-CTL-STOCK-387](/kb/rules/e-ctl-stock-4/#e-ctl-stock-387), [E-CTL-STOCK-388](/kb/rules/e-ctl-stock-4/#e-ctl-stock-388)). The method comes from item, then company.

- Identity rate: match bundle serial and batch pairs weighted by absolute quantity, else typed serials case-insensitively, else the batch, weight one each; unmatched ignored; rate = round(sum(rate x weight) / sum(weight), rate precision); no weight gives no rate ([E-CTL-STOCK-197](/kb/rules/e-ctl-stock-2/#e-ctl-stock-197)).
- Original material rate: per original finished line and material, sum(rate x consumed) / sum(consumed) over rows with non-zero consumption; a zero sum is not guarded ([E-CTL-STOCK-199](/kb/rules/e-ctl-stock-2/#e-ctl-stock-199)).
- Incoming rate request: material, supplier warehouse, posting instant, voucher and line, company, bundle, batch, serials; quantity = consumed x 1 on returns, x -1 otherwise; no zero-rate allowance ([E-CTL-STOCK-198](/kb/rules/e-ctl-stock-2/#e-ctl-stock-198)).

#### INV-R-478 Tracking carried by transfers
While availability is built each transfer line adds tracking to its group: typed serials matched to stored names (appended without duplicates for a normal transfer, removed by a return), and the typed batch adds the signed line quantity. Bundle data is used only when the line has neither typed serial nor batch, looked up by material, main item, target warehouse and voucher; its serials apply once, and each batch adds (transfer) or subtracts (return) the absolute quantity and reduces the cached figure. A line with an original item records a substitution ([E-CTL-STOCK-244](/kb/rules/e-ctl-stock-3/#e-ctl-stock-244)).

#### INV-R-479 Snapshot and distribution of supplied quantities
- With no linked order nothing is loaded and all balances stay empty ([E-CTL-STOCK-245](/kb/rules/e-ctl-stock-3/#e-ctl-stock-245)).
- Availability is copied before receipt usage is deducted. The old purchase-order flow applies purchase receipt then purchase invoice usage, otherwise subcontracting receipt usage ([E-CTL-STOCK-245](/kb/rules/e-ctl-stock-3/#e-ctl-stock-245)).
- For each group take the positive part of sent - available and give it to order lines in order (at most each positive sent quantity); round the final overall and batch balances at transfer quantity precision and leave line remainders unrounded ([E-CTL-STOCK-245](/kb/rules/e-ctl-stock-3/#e-ctl-stock-245)).

#### INV-R-480 Keeping unchanged supplied rows
Before rebuilding: unchanged supplied rows are kept (all rows when material data exists without changes); returns that are kept are counted first (INV-R-492), and linked receipt returns use the original receipt materials first ([E-CTL-STOCK-272](/kb/rules/e-ctl-stock-3/#e-ctl-stock-272)). When changed lines exist, the working table is emptied, bundles of rows of changed lines are force-deleted and those rows dropped, rows of lines that no longer exist are skipped, and the survivors are appended with indices from one. Only item code and received quantity mark a line as changed ([E-CTL-STOCK-246](/kb/rules/e-ctl-stock-3/#e-ctl-stock-246), [E-CTL-STOCK-272](/kb/rules/e-ctl-stock-3/#e-ctl-stock-272)).

#### INV-R-481 Bill components of a finished line
- Components come from the bill's items, or its exploded items when the line asks: submitted rows, not supplier sourced, in index order, only when the bill is for the line item or its template. Per unit = component stock quantity / bill quantity. Ordinary rows use rate = base rate / conversion factor; exploded rows their stored rate. The source warehouse becomes the reserve warehouse. Ordinary rows with a job card are narrowed to the card's materials only when the bill is that of the card's work order ([E-CTL-STOCK-247](/kb/rules/e-ctl-stock-3/#e-ctl-stock-247)).
- A phantom component is replaced by the components of its own bill, recursively, each multiplied by the phantom's per-unit requirement ([E-CTL-STOCK-248](/kb/rules/e-ctl-stock-3/#e-ctl-stock-248)).
- Requirement = per unit x finished quantity (received quantity when non-zero, else quantity + rejected) x conversion factor. This applies on rebuild for the order type, bill backflushing and returns other than the linked receipt return ([E-CTL-STOCK-273](/kb/rules/e-ctl-stock-3/#e-ctl-stock-273)).

#### INV-R-482 Defaults on a generated material row
- Reserve warehouse on a subcontracting order (not inward): header reserve warehouse, else job card mapping, else finished item warehouse. Otherwise only a customer-provided material takes the customer warehouse when set ([E-CTL-STOCK-250](/kb/rules/e-ctl-stock-3/#e-ctl-stock-250)).
- A recorded substitution copies the whole transfer line over the bill row (code, units, quantity, rate, tracking, bundle, warehouses) after the defaults; the conversion factor is then reset from the finished line. Substitutions exist only under bill backflushing ([E-CTL-STOCK-251](/kb/rules/e-ctl-stock-3/#e-ctl-stock-251)).
- Stored required and consumed quantities are rounded separately at their own precisions; an omitted requirement is zero ([E-CTL-STOCK-267](/kb/rules/e-ctl-stock-3/#e-ctl-stock-267)).
- Inward order: add to the first row with the same finished line and material, round(previous required + quantity, precision), with the finished line's conversion factor and no rate ([E-CTL-STOCK-255](/kb/rules/e-ctl-stock-3/#e-ctl-stock-255)).
- Order documents (other than inward): new row linked to the finished line, generic quantity cleared, required rounded, amount = round(rounded required x unrounded rate, amount precision), then rate rounded ([E-CTL-STOCK-256](/kb/rules/e-ctl-stock-3/#e-ctl-stock-256)).
- Receipts and other non-order documents: clear generic quantity, round consumption and bill requirement, clear the bundle, copy the order link. A linked return identity for the material takes over (even with an empty list, removing the material); otherwise, with direct serial and batch fields on (default) and no reset flag, batches are filled ([E-CTL-STOCK-257](/kb/rules/e-ctl-stock-3/#e-ctl-stock-257)).

#### INV-R-483 Consumption in transfer-based backflushing
For backflushing from transferred material, each positive supplier balance matching the finished item and order gives the line:
share = costing quantity x remaining balance / pending finished quantity of that item, order and bill, where costing quantity = accepted + rejected + process loss (unrounded) ([E-CTL-STOCK-270](/kb/rules/e-ctl-stock-3/#e-ctl-stock-270), [E-CTL-STOCK-274](/kb/rules/e-ctl-stock-3/#e-ctl-stock-274)).
- The required quantity is the whole remaining balance; the share is rounded up to a whole number when serials remain or the unit must be whole; without a non-zero pending quantity the share is zero but the row is still added ([E-CTL-STOCK-270](/kb/rules/e-ctl-stock-3/#e-ctl-stock-270), [E-CTL-STOCK-274](/kb/rules/e-ctl-stock-3/#e-ctl-stock-274)).
- The balance falls by the share; afterwards the pending finished quantity falls by the costing quantity even when nothing qualified ([E-CTL-STOCK-274](/kb/rules/e-ctl-stock-3/#e-ctl-stock-274)).

#### INV-R-484 Choosing serials and batches from supplier stock
- Direct fields: a batch covering the remaining demand is used; a sole insufficient batch only for bill backflushing with zero consumption. Demand is taken into deficit and serials are the first n available (n = integer consumption), newline separated, unsorted, removed from availability ([E-CTL-STOCK-265](/kb/rules/e-ctl-stock-3/#e-ctl-stock-265), [E-CTL-STOCK-268](/kb/rules/e-ctl-stock-3/#e-ctl-stock-268)). The share sets consumed and required quantity equally with no rounding, with batch and order link ([E-CTL-STOCK-269](/kb/rules/e-ctl-stock-3/#e-ctl-stock-269)).
- When no single batch covers: each positive batch gets its own new row with consumed and required = the whole batch balance and the batch set to zero; a later covering batch is written on the original row and the step ends. If batches run out after a split, the original row is removed and uncovered demand disappears. With no split, the original row gets the demand as consumption and required 0; with no batch data, demand as consumption, the bill requirement (or demand) and serials ([E-CTL-STOCK-266](/kb/rules/e-ctl-stock-3/#e-ctl-stock-266); see Do not copy).
- Serial list from a transfer key without sorting keeps existing text when there are no candidates ([E-CTL-STOCK-268](/kb/rules/e-ctl-stock-3/#e-ctl-stock-268)).
- Without direct fields a draft receipt bundle is requested (serials before batches), signed quantity positive = Outward, else Inward ([E-CTL-STOCK-252](/kb/rules/e-ctl-stock-3/#e-ctl-stock-252)). Batches are taken in map order up to the remainder without requiring full cover ([E-CTL-STOCK-253](/kb/rules/e-ctl-stock-3/#e-ctl-stock-253)). Serials are the sorted prefix up to the integer quantity ([E-CTL-STOCK-254](/kb/rules/e-ctl-stock-3/#e-ctl-stock-254)).
- Automatic supplier serials (no return, serial-tracked, direct fields, no bundle or text): request serials at the supplier warehouse at posting time, excluding those on supplied rows and reserved or point-of-sale ones, in creation order, up to the integer demand; an empty result leaves the field ([E-CTL-STOCK-259](/kb/rules/e-ctl-stock-3/#e-ctl-stock-259)).
- Otherwise a batch-tracked row with no or insufficient batch takes batches oldest first: the first stays on the row, later ones are copies at the same rate; the first row amount is not recalculated, other rows of the receipt are not excluded, and a shortfall reduces the consumption silently ([E-CTL-STOCK-260](/kb/rules/e-ctl-stock-3/#e-ctl-stock-260); see Do not copy).

#### INV-R-485 Pricing and re-bundling of supplied rows
- On a subcontracting receipt: direct fields off creates a bundle for the consumed quantity and sets the incoming rate (no rate on returns); direct fields on with bill backflushing refreshes rates then picks tracking across the table (both skip returns); direct transfer mode does neither. A line split by linked return identities skips this step ([E-CTL-STOCK-258](/kb/rules/e-ctl-stock-3/#e-ctl-stock-258)).
- Provisional rate: incoming rate of the material at the supplier warehouse and posting instant with voucher, finished line and company, zero allowed, quantity = -consumption, with bundle or batch and serial when enabled; returns are untouched ([E-CTL-STOCK-264](/kb/rules/e-ctl-stock-3/#e-ctl-stock-264)).
- Supplied rows whose reference matches a finished line are repriced by the rate choice of INV-R-477; other documents and unmatched references are skipped ([E-CTL-STOCK-262](/kb/rules/e-ctl-stock-3/#e-ctl-stock-262)).
- A bundled supplied row on a receipt takes the bundle average as rate ([E-CTL-STOCK-275](/kb/rules/e-ctl-stock-3/#e-ctl-stock-275)).
- On an existing non-return receipt, an unchanged finished line whose supplied quantity no longer matches its bundle has that bundle rebuilt outward for the new consumption; only the first mismatched row per line per pass, compared without rounding, and an empty replacement is not saved ([E-CTL-STOCK-276](/kb/rules/e-ctl-stock-3/#e-ctl-stock-276)).
- Order of preparation: balances of transfers and returns, then rows are rebuilt and bundles repriced ([E-CTL-STOCK-278](/kb/rules/e-ctl-stock-3/#e-ctl-stock-278)); the gate is: choose table, detect changes, prepare rows, validate them. A purchase invoice that does not update stock is skipped ([E-CTL-STOCK-283](/kb/rules/e-ctl-stock-3/#e-ctl-stock-283)).

#### INV-R-486 Only what was supplied may be consumed
Under backflushing other than BOM (buying setting, which is read even for old-flow documents), a Purchase Invoice, Purchase Receipt or Subcontracting Receipt must validate, for each material, main item and order present in the original transfers (others skipped): batches from the direct field, and bundle batches only when transfers had batches, must all have been supplied; every serial in the bundle or typed text must have been transferred. Refusals list the unknown identifiers and the order. Quantities are not compared ([E-CTL-STOCK-279](/kb/rules/e-ctl-stock-3/#e-ctl-stock-279), [E-CTL-STOCK-280](/kb/rules/e-ctl-stock-3/#e-ctl-stock-280), [E-CTL-STOCK-281](/kb/rules/e-ctl-stock-3/#e-ctl-stock-281)).

#### INV-R-487 Availability of a supplied batch
A batch shortage is reported only when the supplier warehouse balance of the batch (negative batches included, any posting time, expiry judged today, with the disabled and expired restrictions of [E-CTL-STOCK-186](/kb/rules/e-ctl-stock-2/#e-ctl-stock-186)) is strictly below the required quantity; equality passes ([E-CTL-STOCK-261](/kb/rules/e-ctl-stock-3/#e-ctl-stock-261)).

#### INV-R-488 Supplied costs and consumption written back to orders
- When the material table is processed, a populated supplier warehouse must belong to the document company (refuse naming warehouse and company). Afterwards every main row's supplied material cost is reset to zero on Subcontracting Receipt, Purchase Receipt and Purchase Invoice, even without stock update ([E-CTL-STOCK-284](/kb/rules/e-ctl-stock-3/#e-ctl-stock-284)).
- Consumed per order line = round(sum of (sent - remaining), consumption precision) over transfer groups, zero for lines not represented; only changed quantities are written ([E-CTL-STOCK-285](/kb/rules/e-ctl-stock-3/#e-ctl-stock-285)).
- The refresh runs for Subcontracting Order (itself), Subcontracting Receipt and old-flow documents ([E-CTL-STOCK-286](/kb/rules/e-ctl-stock-3/#e-ctl-stock-286)).

#### INV-R-489 Tracking movements rebuilt from typed fields
With typed serials each serial is one entry with the row batch, -1 for positive consumption and +1 otherwise; without serials a batch gives one entry of minus the consumed quantity; without either, none ([E-CTL-STOCK-301](/kb/rules/e-ctl-stock-3/#e-ctl-stock-301)).

#### INV-R-490 Resetting the raw material table
A user may rebuild a receipt's supplied materials: the table is emptied and regenerated with a reset flag (the posting time is set to now unless fixed by the user; the document is saved on success). While the flag is set and direct serial and batch fields are on, batches are not allocated from supplier stock in the add step ([E-CTL-STOCK-445](/kb/rules/e-ctl-stock-4/#e-ctl-stock-445)).

#### INV-R-491 Current supplier warehouse stock on supplied rows
On a Purchase Receipt or Subcontracting Receipt with a supplier warehouse and supplied items, after checking that the warehouse belongs to the document company (warehouses without a company pass), each supplied row's current stock must be set to the present balance quantity of the material in that warehouse (0 when none), not the balance at the posting date and without rounding. It can be run on demand on a purchase receipt, or on a saved draft subcontracting receipt ([E-CTL-STOCK-296](/kb/rules/e-ctl-stock-3/#e-ctl-stock-296)).

### 4.76 Returns against a subcontracting receipt

#### INV-R-492 What can still be returned
- Prior returns are all submitted return receipts against the same original: received quantity per original line, and consumption per original line and material, with no exclusion of the current voucher ([E-CTL-STOCK-201](/kb/rules/e-ctl-stock-2/#e-ctl-stock-201)).
- Rows that are kept (not rebuilt) first add their absolute received quantity and supplied consumption to these totals ([E-CTL-STOCK-203](/kb/rules/e-ctl-stock-2/#e-ctl-stock-203)).
- Return identities: take original movements with non-positive quantity first; only negative movements create an identity (original line, material, serial, batch) keeping the first rate and serial name; later matched movements are subtracted; available = minus the sum ([E-CTL-STOCK-208](/kb/rules/e-ctl-stock-2/#e-ctl-stock-208)).

#### INV-R-493 Rebuilding a return line
For each material the original consumed for a returned finished line ([E-CTL-STOCK-202](/kb/rules/e-ctl-stock-2/#e-ctl-stock-202), [E-CTL-STOCK-205](/kb/rules/e-ctl-stock-2/#e-ctl-stock-205)):
1. Add the row's absolute received quantity to the finished quantity returned.
2. Share = min(returned / original received, 1) (1 when original is zero).
3. Target = round(original consumption x share, consumption precision); for serial items or whole-number units round up, capped at the original consumption.
4. Signed consumption = -max(round(target - already returned, precision), 0). A row is added only when non-zero, and the returned tally grows by its size.

Only a material for which the original line's bundles give return identities (even an empty list) is then split; any other material keeps its single row with the signed consumption ([E-CTL-STOCK-206](/kb/rules/e-ctl-stock-2/#e-ctl-stock-206), [E-CTL-STOCK-207](/kb/rules/e-ctl-stock-2/#e-ctl-stock-207), [E-CTL-STOCK-257](/kb/rules/e-ctl-stock-3/#e-ctl-stock-257)). For a split material, tracking is allocated over available identities in order: take = min(unfilled, available), skipping takes that round to zero or less; group by batch and rate; uncovered quantity gets no row ([E-CTL-STOCK-209](/kb/rules/e-ctl-stock-2/#e-ctl-stock-209)). The row is replaced by one row per batch and rate group (negative quantity at consumption precision, rate at rate precision, batch and serials as direct fields); the original row is removed even when no group exists ([E-CTL-STOCK-210](/kb/rules/e-ctl-stock-2/#e-ctl-stock-210)).

#### INV-R-494 Return limits at submission
- Quantity cap, at submission: per original line and material, previous returns + current absolute consumption - original consumption, rounded at consumption precision, must not be positive; unknown keys are skipped, equality passes. The refusal names the original receipt and material and asks to regenerate the materials ([E-CTL-STOCK-204](/kb/rules/e-ctl-stock-2/#e-ctl-stock-204)).
- Identity cap, after bundles are created and before reservation updates: deduct each bundle entry's absolute quantity from the available serial and batch combination; a negative rounded remainder is refused naming the identity and material. Keys without returnable groups are ignored; a known group with nothing left still refuses ([E-CTL-STOCK-211](/kb/rules/e-ctl-stock-2/#e-ctl-stock-211)).

### 4.77 Sending and returning materials to a subcontractor

#### INV-R-495 Serial membership at the supplier
On a normal transfer incoming serials are appended and de-duplicated in first-occurrence order; on a return every occurrence of each offered serial is removed ([E-CTL-STOCK-299](/kb/rules/e-ctl-stock-3/#e-ctl-stock-299)).

#### INV-R-496 Sending materials to the subcontractor
The system must create a draft stock entry from a submitted subcontracting order (or purchase order) with purpose Send to Subcontractor and the order link ([E-CTL-STOCK-304](/kb/rules/e-ctl-stock-3/#e-ctl-stock-304), [E-CTL-STOCK-305](/kb/rules/e-ctl-stock-3/#e-ctl-stock-305), [E-CTL-STOCK-308](/kb/rules/e-ctl-stock-3/#e-ctl-stock-308)).
- Refuse when no materials are selected or supplied, or no finished codes result ([E-CTL-STOCK-304](/kb/rules/e-ctl-stock-3/#e-ctl-stock-304)); the mapper refuses an order that is not submitted and needs read permission on it and create permission on stock entries ([E-CTL-STOCK-308](/kb/rules/e-ctl-stock-3/#e-ctl-stock-308)). Existing target lines are cleared ([E-CTL-STOCK-304](/kb/rules/e-ctl-stock-3/#e-ctl-stock-304)).
- Header: same-name fields of the order (supplier fields included), no child tables, not the opposite order link ([E-CTL-STOCK-308](/kb/rules/e-ctl-stock-3/#e-ctl-stock-308)).
- Pool: sum(required - total supplied) by material, and also by finished code unless the order is a subcontracting order under BOM backflushing (the buying default); negative contributions kept ([E-CTL-STOCK-305](/kb/rules/e-ctl-stock-3/#e-ctl-stock-305), [E-CTL-STOCK-309](/kb/rules/e-ctl-stock-3/#e-ctl-stock-309)).
- Quantity per row: an explicit non-zero quantity unchanged, else round(min(required - supplied, pool), quantity precision); skip non-positive; every accepted quantity is taken off the pool, even over it; explicit zero uses the default; the over-transfer allowance is not added; an entry with no lines is returned without message ([E-CTL-STOCK-306](/kb/rules/e-ctl-stock-3/#e-ctl-stock-306)).
- Line: names, description, rounded quantity, source warehouse else reserve warehouse, supplier warehouse as target, stock unit, factor one, transfer quantity rounded separately, bundle, finished code, alternative flag, order line link, serial and batch only when direct fields are on; missing unit from item, missing warehouses from header, company cost center ([E-CTL-STOCK-307](/kb/rules/e-ctl-stock-3/#e-ctl-stock-307)).

#### INV-R-497 Bringing materials back from the subcontractor
A return of supplied material must be a draft Material Transfer flagged as return, linked to the order with its own detail field (purchase order line or subcontracting supplied line), source company set ([E-CTL-STOCK-312](/kb/rules/e-ctl-stock-3/#e-ctl-stock-312), [E-CTL-STOCK-313](/kb/rules/e-ctl-stock-3/#e-ctl-stock-313)).
- Availability is computed for that order alone; an empty availability stops with a message that the materials have already been received. No permission check precedes the computation; the mapper then checks read permission ([E-CTL-STOCK-314](/kb/rules/e-ctl-stock-3/#e-ctl-stock-314)).
- Only positive material balances give lines, retained bundles cleared; with batch data only positive batch quantities are split by selected order lines, so a material with batches but none positive gives no line ([E-CTL-STOCK-313](/kb/rules/e-ctl-stock-3/#e-ctl-stock-313)).
- Split: matching order lines in balance order, take = round(min(remaining, line balance), transfer precision), skip non-positive, reduce balances, give the first integer-take serials, the last matching order line takes all that remains, even above its balance; without a match one unsplit row. Each batch call restarts the serial list ([E-CTL-STOCK-311](/kb/rules/e-ctl-stock-3/#e-ctl-stock-311)).
- Each line starts from the stored transfer row with warehouses swapped, factor one, batch, original basic rate, direct fields on and newline serials ([E-CTL-STOCK-310](/kb/rules/e-ctl-stock-3/#e-ctl-stock-310)).

#### INV-R-498 Dispatch within the bill allowance
Before inward dispatch checks, a Send to Subcontractor entry linked to an order under BOM backflushing must be limited per material (original item, else item) ([E-CTL-STOCK-429](/kb/rules/e-ctl-stock-4/#e-ctl-stock-429)):
1. Required = sum of the order's requirements; if zero, try the first alternative original when alternatives are allowed; then add the over-transfer allowance percentage (buying setting).
2. Already sent = submitted Send to Subcontractor transfers for the material or original and order (purchase line too for purchase orders), minus returned transfers for subcontracting orders only.
3. Compare net sent plus this entry's running quantity at float precision (3 when unset).
Refusals: no or zero requirement; excess (row, material, allowed units, order); unlisted material when no supplied line resolves and alternatives are disabled. A missing supplied line reference is then filled from the submitted order line by material and finished code ([E-CTL-STOCK-429](/kb/rules/e-ctl-stock-4/#e-ctl-stock-429)).

#### INV-R-499 Repairing transfer-based dispatch references
Under "Material Transferred for Subcontract", each row of a linked Send to Subcontractor entry must name a subcontracted output that exists on the order (else refused). When the row's supplied line maps to another output or is missing, the submitted line by order, material (original or current) and finished code is looked up and persisted, even if the result clears the link ([E-CTL-STOCK-430](/kb/rules/e-ctl-stock-4/#e-ctl-stock-430)).

#### INV-R-500 When transfers and returns are offered
These are entry-point conditions in the source (screen side only, not re-checked by the server); a new system must decide whether to enforce them.
- Transfer to supplier: submitted, not Closed subcontracting order with received percentage below 100 plus over-delivery receipt allowance and some material with required x (1 + over-transfer allowance) > supplied - returned. Old-flow purchase order: not Closed or On Hold, receivable, some required > supplied. The default quantity ignores the allowance, so such an entry can be empty ([E-CTL-STOCK-448](/kb/rules/e-ctl-stock-4/#e-ctl-stock-448)).
- Return of components: subcontracting order not Closed, for rows with total supplied above zero and different from consumed; old-flow order only at 100 percent received or Closed ([E-CTL-STOCK-449](/kb/rules/e-ctl-stock-4/#e-ctl-stock-449); the old-flow call appears unable to succeed, see Open questions).

#### INV-R-501 Filling a stock entry from a chosen order
A stock entry names either a purchase order or a subcontracting order, never both; choosing one clears the other and rebuilds the material lines from it, replacing existing lines (purchase order type when a purchase order is set) ([E-CTL-STOCK-450](/kb/rules/e-ctl-stock-4/#e-ctl-stock-450)).

### 4.78 Stock reservation usage

#### INV-R-502 Which movements update reservation usage
The system must update the used quantity of subcontracting-order reservations only for these documents ([E-CTL-STOCK-131](/kb/rules/e-ctl-stock-2/#e-ctl-stock-131)):

| Document | Condition | Rules |
| --- | --- | --- |
| Stock Entry, Material Transfer return flagged as reserved component return, linked to a reserving Subcontracting Order | Treated as Return of Components; processed | ([E-CTL-STOCK-131](/kb/rules/e-ctl-stock-2/#e-ctl-stock-131)) |
| Stock Entry, Subcontracting Delivery or Return of Components | Processed | ([E-CTL-STOCK-131](/kb/rules/e-ctl-stock-2/#e-ctl-stock-131)) |
| Stock Entry, Send to Subcontractor | Only when the order reserves stock (off by default) | ([E-CTL-STOCK-131](/kb/rules/e-ctl-stock-2/#e-ctl-stock-131)) |
| Subcontracting Receipt | Only when some supplied line's order has a submitted reservation not fully delivered, and not a return | ([E-CTL-STOCK-131](/kb/rules/e-ctl-stock-2/#e-ctl-stock-131)) |

Orders are examined one by one, reservations oldest first; the first non-empty result is enough, whatever its material or line. Selling documents use their own version that skips returns ([E-CTL-STOCK-131](/kb/rules/e-ctl-stock-2/#e-ctl-stock-131)).

#### INV-R-503 Consuming a reservation on submission
For each eligible line that has matching reservations the system must start with the transfer quantity (else consumed quantity) and apply reservations until the remainder is no longer positive ([E-CTL-STOCK-135](/kb/rules/e-ctl-stock-2/#e-ctl-stock-135)).
- Open quantity = reserved - delivered - transferred - consumed. A quantity reservation takes min(remainder, open quantity) on submit and is capped by existing usage otherwise ([E-CTL-STOCK-135](/kb/rules/e-ctl-stock-2/#e-ctl-stock-135)).
- Delivered serials and batches of the line are read once and shared by its reservations: serials from the main bundle, batches as summed absolute quantities; without a bundle the typed serials, and the typed batch with absolute stock quantity or quantity ([E-CTL-STOCK-133](/kb/rules/e-ctl-stock-2/#e-ctl-stock-133), [E-CTL-STOCK-135](/kb/rules/e-ctl-stock-2/#e-ctl-stock-135)).
- Serial reservation: each matching reserved serial (not yet delivered on submit; delivered otherwise) is marked delivered (1 on submit, 0 otherwise), counts one unit and is removed from the shared set. The remainder is tested only between reservations, so one reservation can take more serials than the line needs ([E-CTL-STOCK-133](/kb/rules/e-ctl-stock-2/#e-ctl-stock-133)).
- Batch reservation (not serial tracked): take = min(batch quantity left in the line, undelivered quantity on submit or delivered quantity otherwise); added on submit and subtracted otherwise at delivered precision; the line remainder does not cap a take within one reservation ([E-CTL-STOCK-134](/kb/rules/e-ctl-stock-2/#e-ctl-stock-134)).
- New usage = round(old usage +/- taken quantity, usage field precision); save even a zero change, then refresh the voucher totals, reservation status and bin in that order ([E-CTL-STOCK-135](/kb/rules/e-ctl-stock-2/#e-ctl-stock-135)). Status and balance writes follow [E-CTL-STOCK-431](/kb/rules/e-ctl-stock-4/#e-ctl-stock-431) and [E-CTL-STOCK-432](/kb/rules/e-ctl-stock-4/#e-ctl-stock-432).

#### INV-R-504 Replaying reservation usage on cancellation
Cancellation must not allocate incrementally. It rebuilds the affected usage field of the reservations from history ([E-CTL-STOCK-132](/kb/rules/e-ctl-stock-2/#e-ctl-stock-132), [E-CTL-STOCK-135](/kb/rules/e-ctl-stock-2/#e-ctl-stock-135)).
1. Index the document's lines by replay key (last per key; null key removed) and process each key ([E-CTL-STOCK-132](/kb/rules/e-ctl-stock-2/#e-ctl-stock-132)).
2. Group all historical usage; for this voucher recover serials and batch amounts from the current lines (main bundle, else typed values as above) ([E-CTL-STOCK-136](/kb/rules/e-ctl-stock-2/#e-ctl-stock-136), [E-CTL-STOCK-137](/kb/rules/e-ctl-stock-2/#e-ctl-stock-137)); for other, cancelled vouchers recover them from their cancelled outward bundle entries ([E-CTL-STOCK-138](/kb/rules/e-ctl-stock-2/#e-ctl-stock-138)).
3. Zero every usage field present, including the requested one, and every child delivered quantity ([E-CTL-STOCK-136](/kb/rules/e-ctl-stock-2/#e-ctl-stock-136)).
4. Create a submission event per usage and a cancellation event for each dated cancellation other than the one being undone; order by time, submissions first on a tie ([E-CTL-STOCK-177](/kb/rules/e-ctl-stock-2/#e-ctl-stock-177)).
5. On submission apply shares in reservation order to reservations matching the line restriction (none for all usage except component returns, so any reservation of the key) and created strictly before the usage ([E-CTL-STOCK-178](/kb/rules/e-ctl-stock-2/#e-ctl-stock-178)). On cancellation give back exactly the recorded shares ([E-CTL-STOCK-179](/kb/rules/e-ctl-stock-2/#e-ctl-stock-179)).
6. Share: a quantity reservation takes min(open, remaining usage); a serial reservation one per undelivered matching serial, which leaves the usage; a batch reservation min(undelivered child quantity, remaining batch usage). Remaining usage falls by the share. There is no floor, so an over-used entry gives a negative share ([E-CTL-STOCK-180](/kb/rules/e-ctl-stock-2/#e-ctl-stock-180); see Do not copy).
7. Usage from tracking fields is a set of serials plus the sum of absolute quantities per batch ([E-CTL-STOCK-176](/kb/rules/e-ctl-stock-2/#e-ctl-stock-176)).
8. Release only the shares of the voucher being cancelled; round child delivered and parent fields at their own precision: new = round(old + sign x share) ([E-CTL-STOCK-177](/kb/rules/e-ctl-stock-2/#e-ctl-stock-177), [E-CTL-STOCK-181](/kb/rules/e-ctl-stock-2/#e-ctl-stock-181)).
9. Persist child rows before parents, then refresh voucher totals, status and bin of each reservation ([E-CTL-STOCK-136](/kb/rules/e-ctl-stock-2/#e-ctl-stock-136)).

#### INV-R-505 Open quantity of a reservation
Open quantity = reserved - delivered - transferred - consumed, signed, with no floor or explicit rounding ([E-CTL-STOCK-182](/kb/rules/e-ctl-stock-2/#e-ctl-stock-182)).

#### INV-R-506 Reservation status
Status of a reservation, first match ([E-CTL-STOCK-431](/kb/rules/e-ctl-stock-4/#e-ctl-stock-431)): Cancelled; Draft when not submitted; with a transfer, transferred + consumed against reserved (both at reserved precision): Partially Used below, else Closed; without transfer: Delivered when delivered + consumed reaches reserved, else Partially Delivered for non-zero delivery, else Partially Used for non-zero consumption, else Reserved when reserved reaches the voucher quantity, else Partially Reserved.

#### INV-R-507 Reserved totals on the source line and the bin
- The reserved-stock figure of the source line (subcontracting supplied line, sales order item, work order item, production plan sub-assembly or material request plan item) = sum over matching submitted reservations of reserved - delivered - transferred - consumed. Inward order lines are not updated by this step ([E-CTL-STOCK-432](/kb/rules/e-ctl-stock-4/#e-ctl-stock-432)).
- The bin's reserved stock = sum of the same open quantity over submitted reservations of the item (and warehouse) with delivery below reserved, zero when none; the bin is created if missing and its modification time updated ([E-CTL-STOCK-432](/kb/rules/e-ctl-stock-4/#e-ctl-stock-432)). This complements INV-R-207.

#### INV-R-508 Submitting a customer-material reservation
Submitting a reservation against an inward order must require: order submitted; warehouse a leaf, enabled and of the company; whole quantity for whole-number units; mandatory quantities filled and non-zero; not amended. The stock reservation setting is not required and a quantity-based reservation is not checked against stock. A tracked item without bundle is picked automatically when auto-reserve is on, in the picking order setting; serial and batch reservations check each number and set reserved quantity to the sum of entries. Delivered, consumed and transferred start at zero; status is set and bin reserved stock refreshed ([E-CTL-STOCK-451](/kb/rules/e-ctl-stock-4/#e-ctl-stock-451)).
Further refusals: no serial available; a listed serial unavailable or reserved; a serial or batch selected twice; disabled batch; batch with nothing to reserve; quantity above available while partial reservation is off (otherwise cut to available); nothing left to reserve. A failure aborts the receipt submission ([E-CTL-STOCK-451](/kb/rules/e-ctl-stock-4/#e-ctl-stock-451)).

#### INV-R-509 Releasing a work order reservation in a preview
Before previewing a stock entry of purpose Material Transfer for Manufacture or Manufacture whose work order reserves stock, the preview must release that order's reservation as submission would, and roll the change back with the preview ([E-CTL-STOCK-440](/kb/rules/e-ctl-stock-4/#e-ctl-stock-440)).

#### INV-R-510 Releasing and restoring work order reservations on material returns
Release (when an inward order line has a shortage) ([E-CTL-STOCK-402](/kb/rules/e-ctl-stock-4/#e-ctl-stock-402)):
1. Lock submitted quantity-based work order reservations originating from this inward order line, newest first. Usage = delivered + transferred + consumed.
2. Per work order line unused = reserved total - max(required, total used).
3. Release = round(min(reserved - used, line unused, shortage), reserved precision); skip non-positive; deduct from both. Serial and batch reservations are never released or restored here.

Restore (cancelling a customer material return, after the later-reservation check) ([E-CTL-STOCK-403](/kb/rules/e-ctl-stock-4/#e-ctl-stock-403)): free quantity per inward line = reserved - delivered over submitted reservations not fully delivered; lock the work order reservations newest first; restoration = round(min(voucher quantity - reserved, free, remaining return), reserved precision), applied as a negative release.

Write ([E-CTL-STOCK-404](/kb/rules/e-ctl-stock-4/#e-ctl-stock-404)): reload under lock; reserved = round(max(old - signed release, delivered + transferred + consumed), precision); when lowering voucher quantity subtract the actual release (old - new) too; keep modification times; then refresh status, the work order line's reserved figure (open total: reserved - delivered - transferred - consumed), delivery on originating reservations and the bin, in that order.

### 4.79 Subcontracting inward (work done for a customer)

#### INV-R-511 Validation and submission order for inward processing
Stock entry validation for subcontracting inward must run, after the same-warehouse, order status, dispatch quantity and raw material checks: inward order checks, zero-valuation permission, warehouses, tracking membership, batch return balances, delivery checks, then customer material cost. A Closed or On Hold linked order is refused by type, name and status; Manufacture, Repack or Disassemble without separate material consumption needs a source warehouse row ([E-CTL-STOCK-315](/kb/rules/e-ctl-stock-3/#e-ctl-stock-315)).
- The inward order is kept only for Receive from Customer, Return Raw Material to Customer, Manufacture, Subcontracting Delivery, Subcontracting Return and Material Transfer for Manufacture ([E-CTL-STOCK-318](/kb/rules/e-ctl-stock-3/#e-ctl-stock-318)).
- Checks by purpose: receipt, return (raw material return and delivery return), transfer, manufacture; others none ([E-CTL-STOCK-319](/kb/rules/e-ctl-stock-3/#e-ctl-stock-319)).
- Submit: update finished, received and secondary order lines, create reservations, refresh status ([E-CTL-STOCK-316](/kb/rules/e-ctl-stock-3/#e-ctl-stock-316)).
- Cancel: update finished quantities, then check manufacture, delivery and receipt limits, then received and secondary lines, remove extra references, refresh status; atomic rollback is needed because quantities change before the checks ([E-CTL-STOCK-317](/kb/rules/e-ctl-stock-3/#e-ctl-stock-317)).

#### INV-R-512 Receiving customer material
For Receive from Customer against an inward order, after detail links are resolved, every row (extra materials included) must be a customer-provided item ([E-CTL-STOCK-320](/kb/rules/e-ctl-stock-3/#e-ctl-stock-320)); one order line may appear once ([E-CTL-STOCK-321](/kb/rules/e-ctl-stock-3/#e-ctl-stock-321)); a linked row's item must equal the order line's raw material (add a separate row for another) ([E-CTL-STOCK-322](/kb/rules/e-ctl-stock-3/#e-ctl-stock-322)); an additional unlinked material may appear once per finished order line ([E-CTL-STOCK-323](/kb/rules/e-ctl-stock-3/#e-ctl-stock-323)). Each refusal names the row and item.

#### INV-R-513 Additional and unlinked customer materials
- An extra material on a customer receipt must name the finished order line that will use it ([E-CTL-STOCK-324](/kb/rules/e-ctl-stock-3/#e-ctl-stock-324)).
- Unlinked rows take the submitted received line of the order with the same raw material and finished line, later matches winning and no ordering stated; the lookup is not limited to customer-provided lines; two extras resolving to one line are then refused as duplicates ([E-CTL-STOCK-325](/kb/rules/e-ctl-stock-3/#e-ctl-stock-325)).
- A row with no order line on submission adds a received line: next position, material, stock unit, target warehouse, quantity, customer cost rate, customer-provided and additional flags, finished line, zero consumption, work order and returned amounts, submitted without permission check and linked to the row ([E-CTL-STOCK-355](/kb/rules/e-ctl-stock-3/#e-ctl-stock-355)).

#### INV-R-514 Returns of customer material and finished goods
For Return Raw Material to Customer and Subcontracting Return each row must reference an order line: the received raw material code, else the finished code, must equal the row item; missing lines and changed items are refused (secondary-item lines therefore fail) ([E-CTL-STOCK-326](/kb/rules/e-ctl-stock-3/#e-ctl-stock-326)).

| Purpose | Limit, per order line, cumulative over rows, rounded at transfer precision, equality allowed | Rules |
| --- | --- | --- |
| Raw material return | prior returned + this entry &lt;= received - work order quantity | ([E-CTL-STOCK-327](/kb/rules/e-ctl-stock-3/#e-ctl-stock-327)) |
| Subcontracting return | this entry &lt;= delivered - already returned | ([E-CTL-STOCK-328](/kb/rules/e-ctl-stock-3/#e-ctl-stock-328)) |

A finished-good line reference on a raw material return fails with a system error ([E-CTL-STOCK-327](/kb/rules/e-ctl-stock-3/#e-ctl-stock-327); see Do not copy).

#### INV-R-515 Customer warehouse rules
- Receive from Customer, Return Raw Material to Customer and Material Transfer for Manufacture (customer-provided items only for the last): source, else target, must equal the order's customer warehouse; the message names the target role whenever a target exists ([E-CTL-STOCK-337](/kb/rules/e-ctl-stock-3/#e-ctl-stock-337)).
- A transfer for manufacture of a customer-provided item must be sourced from the customer warehouse ([E-CTL-STOCK-329](/kb/rules/e-ctl-stock-3/#e-ctl-stock-329)).

#### INV-R-516 Transfer of customer material to a work order
On Material Transfer for Manufacture, cumulative prior and current transfer of each customer item must not exceed the greater of required and reserved stock units of the submitted work order line (last occurrence per item), rounded at transfer precision, equality allowed. An item absent from the work order is refused ([E-CTL-STOCK-330](/kb/rules/e-ctl-stock-3/#e-ctl-stock-330)).

#### INV-R-517 Manufacturing under an inward order
- The first finished row's target warehouse must equal the work order's finished goods warehouse; with no finished row the step raises an error ([E-CTL-STOCK-331](/kb/rules/e-ctl-stock-3/#e-ctl-stock-331); see Do not copy).
- Work order with transfer skipped: a customer-provided ordinary component must be in the order's received materials and come from the customer warehouse ([E-CTL-STOCK-334](/kb/rules/e-ctl-stock-3/#e-ctl-stock-334)); current plus already consumed must not exceed received less returned ([E-CTL-STOCK-333](/kb/rules/e-ctl-stock-3/#e-ctl-stock-333)).
- Work order with transfer: cumulative consumption of a customer component must not exceed transferred quantity, and the component must be in the work order ([E-CTL-STOCK-335](/kb/rules/e-ctl-stock-3/#e-ctl-stock-335)).
- All limits round both sides at transfer precision and accept equality ([E-CTL-STOCK-333](/kb/rules/e-ctl-stock-3/#e-ctl-stock-333), [E-CTL-STOCK-335](/kb/rules/e-ctl-stock-3/#e-ctl-stock-335)).

#### INV-R-518 Valuation of customer-owned stock
- Receive from Customer: every row's valuation rate is zero, so stock is received at zero value; customer cost = round(basic rate + additional cost / transfer quantity, basic rate precision) is stored separately (zero quantity is not guarded). This overrides the ordinary rate calculation ([E-CTL-STOCK-347](/kb/rules/e-ctl-stock-3/#e-ctl-stock-347)).
- For Subcontracting Delivery, Subcontracting Return and Manufacture under an inward order, finished, secondary or valuation-marked rows with valuation rate exactly zero are allowed zero valuation; other rows keep their setting ([E-CTL-STOCK-336](/kb/rules/e-ctl-stock-3/#e-ctl-stock-336)).

#### INV-R-519 Reserved serials and batches
For raw material return, Subcontracting Delivery and Subcontracting Return, every serial and batch on a row (from all bundle entries, else typed text and direct batch) must be in the order line's submitted reservations: pending mode (entries whose quantity differs from delivery) except for Subcontracting Return, which uses delivered mode (delivery above zero). Refusals name row and identifiers; an empty list is not checked ([E-CTL-STOCK-338](/kb/rules/e-ctl-stock-3/#e-ctl-stock-338), [E-CTL-STOCK-339](/kb/rules/e-ctl-stock-3/#e-ctl-stock-339), [E-CTL-STOCK-342](/kb/rules/e-ctl-stock-3/#e-ctl-stock-342)). In pending mode batch quantity = quantity - delivered, otherwise the full quantity ([E-CTL-STOCK-342](/kb/rules/e-ctl-stock-3/#e-ctl-stock-342)).

#### INV-R-520 Batch cap on a subcontracting return
Amount still returnable per order line and batch = minus the sum of signed entry quantities of submitted deliveries and returns that have a bundle ([E-CTL-STOCK-341](/kb/rules/e-ctl-stock-3/#e-ctl-stock-341)). On a return, in row order each request (bundle sum per batch, else the whole transfer quantity of a direct batch row) is compared, rounded, with the remaining allowance rounded at transfer precision; the allowance is then reduced; missing allowances are zero; equality passes; refusal shows the remaining quantity ([E-CTL-STOCK-340](/kb/rules/e-ctl-stock-3/#e-ctl-stock-340)).

#### INV-R-521 Delivering to the subcontracting customer
- Save and submit run delivery availability checks; other actions (cancel) compare, for primary rows, returned against delivered and refuse when returned exceeds delivered, after delivered was already reduced ([E-CTL-STOCK-343](/kb/rules/e-ctl-stock-3/#e-ctl-stock-343)).
- Every row must name an inward order line ([E-CTL-STOCK-344](/kb/rules/e-ctl-stock-3/#e-ctl-stock-344)).
- Ceiling per line (submitted primary line preferred, else secondary): primary = (produced if "allow delivery of overproduced quantity" else min(produced, ordered)) - delivered; secondary = produced - delivered. Cumulative transfer quantity is compared rounded at transfer precision; only strict excess refuses. Returned quantities are not added back ([E-CTL-STOCK-345](/kb/rules/e-ctl-stock-3/#e-ctl-stock-345)).

#### INV-R-522 Totals updated on order lines
- Delivery increments delivered and return increments returned on finished or secondary lines (by row marking), signed by submit or cancel ([E-CTL-STOCK-353](/kb/rules/e-ctl-stock-3/#e-ctl-stock-353)).
- On received lines a customer receipt updates the received quantity and manufacture the consumed quantity; raw material return increments the returned quantity; other purposes change nothing on received lines ([E-CTL-STOCK-354](/kb/rules/e-ctl-stock-3/#e-ctl-stock-354), [E-CTL-STOCK-356](/kb/rules/e-ctl-stock-3/#e-ctl-stock-356), [E-CTL-STOCK-359](/kb/rules/e-ctl-stock-3/#e-ctl-stock-359)).
- A manufacture entry whose work order names an inward finished line refreshes that line with the sums of produced quantity and of process loss, kept separately, over all submitted work orders linked to it ([E-CTL-STOCK-352](/kb/rules/e-ctl-stock-3/#e-ctl-stock-352)).
- On update, a row reference that no longer exists in received, finished or secondary tables is cleared ([E-CTL-STOCK-365](/kb/rules/e-ctl-stock-4/#e-ctl-stock-365)).

#### INV-R-523 Weighted rate of customer materials
For a received line: on hand = received - returned - consumed. Receipt adds (cancel subtracts) the transfer quantity to on hand and received; new rate = round((old rate x on hand + customer cost x signed quantity) / new on hand) at the item's customer cost precision when the new on hand is positive, else zero. The last input per line wins. Cancellation does not restore the earlier average after intervening consumption ([E-CTL-STOCK-356](/kb/rules/e-ctl-stock-3/#e-ctl-stock-356)).
A line with neither required nor received quantity is deleted; otherwise quantity and rate are saved without changing modification time ([E-CTL-STOCK-357](/kb/rules/e-ctl-stock-3/#e-ctl-stock-357)).

#### INV-R-524 Consumption recorded by manufacturing
On submit (negated on cancel) input rows (not finished, not secondary) are grouped by item and warehouse (customer warehouse for customer materials, else source) and matched to submitted received lines of the order and finished line, item and warehouse filtered independently ([E-CTL-STOCK-358](/kb/rules/e-ctl-stock-3/#e-ctl-stock-358)).
- A warehouse line takes its own movement; a blank-warehouse line absorbs movements of its item with no own line (first one takes them all). Consumption = round(prior + movement, precision). A zero result deletes only additional non-customer lines ([E-CTL-STOCK-359](/kb/rules/e-ctl-stock-3/#e-ctl-stock-359)).
- A non-customer material matching no line adds an additional received line with zero requirement and the signed consumption, only when at least one received line was found ([E-CTL-STOCK-360](/kb/rules/e-ctl-stock-3/#e-ctl-stock-360)).
- A linked manufacture whose rows are all finished or secondary fails with a system error ([E-CTL-STOCK-358](/kb/rules/e-ctl-stock-3/#e-ctl-stock-358); see Do not copy).

#### INV-R-525 Secondary outputs on the inward order
Marked rows are grouped by item and target, signed by submit or cancel, rounded at produced quantity precision, and matched to order secondary lines of the work order's finished line (item and warehouse independently, no order filter) ([E-CTL-STOCK-361](/kb/rules/e-ctl-stock-3/#e-ctl-stock-361)). On a match, cancellation deletes the line when prior production minus the absolute change is exactly zero, else adds the change ([E-CTL-STOCK-362](/kb/rules/e-ctl-stock-4/#e-ctl-stock-362)). An unmatched pair creates a submitted secondary line with item, finished code, stock unit, warehouse, quantity and category, zero delivered ([E-CTL-STOCK-363](/kb/rules/e-ctl-stock-4/#e-ctl-stock-363)). When there are marked rows but no finished row, this step fails with a system error ([E-CTL-STOCK-363](/kb/rules/e-ctl-stock-4/#e-ctl-stock-363)).

#### INV-R-526 Cancellation limits
| Cancellation | Refused when | Rules |
| --- | --- | --- |
| Customer receipt | received - returned - row quantity &lt; work order quantity | ([E-CTL-STOCK-348](/kb/rules/e-ctl-stock-3/#e-ctl-stock-348)) |
| Manufacture | refreshed production of the finished line is below delivery | ([E-CTL-STOCK-349](/kb/rules/e-ctl-stock-3/#e-ctl-stock-349)) |
| Manufacture, secondary item | delivery > production - quantity of this entry (rounded) | ([E-CTL-STOCK-350](/kb/rules/e-ctl-stock-3/#e-ctl-stock-350)) |
| Manufacture, own material | billed - returned > max(required, consumed - this reversal), at consumption precision | ([E-CTL-STOCK-351](/kb/rules/e-ctl-stock-3/#e-ctl-stock-351)) |

Missing matching lines are skipped and equality passes. Before the stock reversal of a customer receipt, unused work order reservations are released and the inward order reservations reduced in place (they stay submitted and may include reservations of other receipts) ([E-CTL-STOCK-364](/kb/rules/e-ctl-stock-4/#e-ctl-stock-364)).

#### INV-R-527 Reserving received customer material
On submit of Receive from Customer, after the order lines are updated, the system must create and submit for each row a stock reservation for the inward order line: company, reserved and available quantity = transfer quantity, item, stock unit, target else source warehouse, tracking flags; quantity basis without a bundle, else serial and batch with a copy of each bundle entry. It runs with the user's permissions, has no reservation setting guard, applies the reservation submission checks ([E-CTL-STOCK-451](/kb/rules/e-ctl-stock-4/#e-ctl-stock-451)) and notifies the user ([E-CTL-STOCK-366](/kb/rules/e-ctl-stock-4/#e-ctl-stock-366)).

#### INV-R-528 Adjusting inward reservations on returns and cancellation
- Return Raw Material to Customer: on submit release unused work order reservations, then reduce inward reservations; on cancel check later reservations, restore inward reservations and then work order reservations ([E-CTL-STOCK-369](/kb/rules/e-ctl-stock-4/#e-ctl-stock-369)).
- Before restoring, a non-serial batch row is refused when a later work order reservation exists for the same order line and batch (a reservation without batch matches all listed batches), naming the work order to cancel ([E-CTL-STOCK-367](/kb/rules/e-ctl-stock-4/#e-ctl-stock-367)).
- Demand per order line = signed sum of transfer quantities ([E-CTL-STOCK-370](/kb/rules/e-ctl-stock-4/#e-ctl-stock-370)). For cancel of a customer receipt and for a raw material return, shortage = demand - (submitted not fully delivered reserved - delivered); only positive shortfalls release work order capacity, lowering voucher quantity only for Receive from Customer; unrounded, computed before this entry reduces inward reservations ([E-CTL-STOCK-371](/kb/rules/e-ctl-stock-4/#e-ctl-stock-371)).
- Serial reservations: set each matching child's delivered to one on release, zero on restore, and change the parent's reserved quantity by the child quantity; a serial held by several reservations is changed on each ([E-CTL-STOCK-373](/kb/rules/e-ctl-stock-4/#e-ctl-stock-373)).
- Batch reservations (no serials): release oldest first, restore newest first; per child take = min(capacity, bundle batch quantity not yet taken), capacity being undelivered (release) or delivered (restore); change child delivery and parent reserved; one bundle entry per batch is read ([E-CTL-STOCK-374](/kb/rules/e-ctl-stock-4/#e-ctl-stock-374); see Do not copy).
- Untracked: capacity = reserved - delivered on release, voucher quantity - reserved on restore, oldest first both ways, take = min(capacity, remaining); an uncovered remainder is not refused ([E-CTL-STOCK-375](/kb/rules/e-ctl-stock-4/#e-ctl-stock-375)).
- Persist by adding the signed change to reserved quantity (delivered unchanged), refresh status (reserved zero without transfer becomes Delivered) and bin, per [E-CTL-STOCK-431](/kb/rules/e-ctl-stock-4/#e-ctl-stock-431) and [E-CTL-STOCK-432](/kb/rules/e-ctl-stock-4/#e-ctl-stock-432) ([E-CTL-STOCK-376](/kb/rules/e-ctl-stock-4/#e-ctl-stock-376)).
- Refresh the inward order status when an order is linked ([E-CTL-STOCK-377](/kb/rules/e-ctl-stock-4/#e-ctl-stock-377)), per [E-CTL-STOCK-400](/kb/rules/e-ctl-stock-4/#e-ctl-stock-400) and [E-CTL-STOCK-401](/kb/rules/e-ctl-stock-4/#e-ctl-stock-401).
- A row's batch quantities are its bundle sums per batch (absolute), else the transfer quantity on the direct batch; a bundle that yields nothing does not fall back ([E-CTL-STOCK-378](/kb/rules/e-ctl-stock-4/#e-ctl-stock-378)).

#### INV-R-529 Stock entry lifecycle for inward processing
For stock entries linked to an inward order: validate after ordinary stock checks; on submit adjust return and usage reservations before posting stock, check future batches after, and run inward updates after accounting and reposting; on cancel release customer receipt reservations before stock reversal, reverse accounting and request reposting, then adjust returns and usage, clean tracking and run inward cancellation ([E-CTL-STOCK-405](/kb/rules/e-ctl-stock-4/#e-ctl-stock-405)).

#### INV-R-530 Inward order progress percentages
A refresh of an inward order must compute and store six percentages, each rounded to 2 decimals, before choosing a status ([E-CTL-STOCK-400](/kb/rules/e-ctl-stock-4/#e-ctl-stock-400)):

| Percentage | Ratio (x 100) |
| --- | --- |
| Raw material received | sum over customer-provided lines of min(received, required) / required |
| Customer material returned | returned / received (customer-provided lines) |
| Produced | produced / ordered (finished lines) |
| Process loss | process loss / produced |
| Delivered | delivered / ordered |
| Finished goods returned | returned / delivered |

Zero is used when the received, produced or delivered denominator (returns, loss) is zero; required and ordered denominators are not guarded. A Closed or On Hold sales order blocks leaving Closed before this refresh ([E-CTL-STOCK-400](/kb/rules/e-ctl-stock-4/#e-ctl-stock-400)).

#### INV-R-531 Inward order status
Without an explicit status: cancelled gives Cancelled; submitted takes the first match: Draft becomes Open; then returned at least 100 percent gives Returned; delivered at least 100 gives Delivered; produced at least 100 gives Produced; else Ongoing when any customer quantity was received, otherwise Open. Only a changed status is written. Leaving Closed is refused when the sales order is Closed or On Hold, naming it; a Closed inward order whose sales order is neither is given the computed status ([E-CTL-STOCK-401](/kb/rules/e-ctl-stock-4/#e-ctl-stock-401)).

## 10. Do not copy without a decision

These rows add to the lists in parts 5 and 6.

| What the code does | Why doubtful | Rules |
| --- | --- | --- |
| A required inspection check has no deferral for stock entries, and inspection creation saves rows one by one before a later row fails | Partial results without a transaction | ([E-CTL-STOCK-101](/kb/rules/e-ctl-stock-1/#e-ctl-stock-101), [E-CTL-STOCK-155](/kb/rules/e-ctl-stock-2/#e-ctl-stock-155)) |
| Tracking flags of an item are cached per voucher object within a request | A changed flag is not seen | ([E-CTL-STOCK-044](/kb/rules/e-ctl-stock-1/#e-ctl-stock-044)) |
| A packed line for which nothing can be picked gets an empty bundle link and incoming rate 0 without error | Silent zero valuation | ([E-CTL-STOCK-030](/kb/rules/e-ctl-stock-1/#e-ctl-stock-030), [E-CTL-STOCK-047](/kb/rules/e-ctl-stock-1/#e-ctl-stock-047)) |
| Return picks that find nothing still clear typed serial and batch values without error; serial picks may take fewer than requested | Lost data, partial returns | ([E-CTL-STOCK-035](/kb/rules/e-ctl-stock-1/#e-ctl-stock-035), [E-CTL-STOCK-037](/kb/rules/e-ctl-stock-1/#e-ctl-stock-037), [E-CTL-STOCK-409](/kb/rules/e-ctl-stock-4/#e-ctl-stock-409)) |
| Point-of-sale invoice bundles are not inverted in return balances; reservations do not reduce the batch return cap | Batch returns may skip stock or ignore reservations | ([E-CTL-STOCK-408](/kb/rules/e-ctl-stock-4/#e-ctl-stock-408), [E-CTL-STOCK-410](/kb/rules/e-ctl-stock-4/#e-ctl-stock-410)) |
| The landed charge fallback adds the full applicable charge once per charge row | Charges are multiplied | ([E-CTL-STOCK-082](/kb/rules/e-ctl-stock-1/#e-ctl-stock-082)) |
| Component receipts are never subtracted when product bundles are replaced by components | Wrong receivable quantity | ([E-CTL-STOCK-118](/kb/rules/e-ctl-stock-1/#e-ctl-stock-118)) |
| A missing layer queue counts as a queue in the background repost test; caller options such as negative stock are not copied to a created request | Unintended queuing, lost option | ([E-CTL-STOCK-153](/kb/rules/e-ctl-stock-2/#e-ctl-stock-153), [E-CTL-STOCK-165](/kb/rules/e-ctl-stock-2/#e-ctl-stock-165)) |
| A copied bundle balances the last entry with no floor, and an empty list fails | Negative residual changes totals | ([E-CTL-STOCK-183](/kb/rules/e-ctl-stock-2/#e-ctl-stock-183)) |
| Reservation allocation can take more serials or batch units than the line needs; replay has no floor and can give negative shares | Over-consumption | ([E-CTL-STOCK-133](/kb/rules/e-ctl-stock-2/#e-ctl-stock-133), [E-CTL-STOCK-134](/kb/rules/e-ctl-stock-2/#e-ctl-stock-134), [E-CTL-STOCK-180](/kb/rules/e-ctl-stock-2/#e-ctl-stock-180)) |
| The item-level contra account is discarded when the group or brand row supplies the main account | Configured account ignored | ([E-CTL-STOCK-185](/kb/rules/e-ctl-stock-2/#e-ctl-stock-185), [E-CTL-STOCK-444](/kb/rules/e-ctl-stock-4/#e-ctl-stock-444)) |
| A zero conversion factor in the subcontracting ceiling and a zero sum in the original material rate are not guarded; a bill row with no accepted or rejected units divides by zero | Crashes | ([E-CTL-STOCK-221](/kb/rules/e-ctl-stock-2/#e-ctl-stock-221), [E-CTL-STOCK-199](/kb/rules/e-ctl-stock-2/#e-ctl-stock-199), [E-CTL-STOCK-425](/kb/rules/e-ctl-stock-4/#e-ctl-stock-425)) |
| Serial bundle data replaces the first retained transfer row quantity; an already negative batch figure goes further negative | Wrong availability | ([E-CTL-STOCK-243](/kb/rules/e-ctl-stock-3/#e-ctl-stock-243), [E-CTL-STOCK-244](/kb/rules/e-ctl-stock-3/#e-ctl-stock-244)) |
| Automatic supplier batch splitting ignores the picking setting and other rows, leaves the first row amount stale and silently reduces consumption; uncovered demand disappears in the split and return paths | Materials under-consumed without notice | ([E-CTL-STOCK-209](/kb/rules/e-ctl-stock-2/#e-ctl-stock-209), [E-CTL-STOCK-260](/kb/rules/e-ctl-stock-3/#e-ctl-stock-260), [E-CTL-STOCK-266](/kb/rules/e-ctl-stock-3/#e-ctl-stock-266)) |
| A sole insufficient batch may be overdrawn when the requirement rounds to zero | Accidental condition | ([E-CTL-STOCK-265](/kb/rules/e-ctl-stock-3/#e-ctl-stock-265)) |
| An intended full-balance shortcut in proportional consumption never applies | Dead code; keep the proportional rule | ([E-CTL-STOCK-270](/kb/rules/e-ctl-stock-3/#e-ctl-stock-270)) |
| Phantom component expansion has no cycle check | Endless recursion | ([E-CTL-STOCK-248](/kb/rules/e-ctl-stock-3/#e-ctl-stock-248)) |
| Supplied quantity checks compare identities only, and are skipped by the global BOM setting even for old-flow documents | Weak control | ([E-CTL-STOCK-279](/kb/rules/e-ctl-stock-3/#e-ctl-stock-279), [E-CTL-STOCK-281](/kb/rules/e-ctl-stock-3/#e-ctl-stock-281)) |
| The receipt status refresh and the receipt cancel step rely on an order list filled earlier in the request | Order of calls matters | ([E-CTL-STOCK-292](/kb/rules/e-ctl-stock-3/#e-ctl-stock-292), [E-CTL-STOCK-394](/kb/rules/e-ctl-stock-4/#e-ctl-stock-394)) |
| Dispatch quantities iterate finished codes in no stable order, ignore the over-transfer allowance and can return an empty entry without message; the transfer button still offers it | Non-deterministic and confusing | ([E-CTL-STOCK-306](/kb/rules/e-ctl-stock-3/#e-ctl-stock-306), [E-CTL-STOCK-448](/kb/rules/e-ctl-stock-4/#e-ctl-stock-448)) |
| Return detail references take any of several matches; batch returns restart the serial list per batch | Non-deterministic serial assignment | ([E-CTL-STOCK-310](/kb/rules/e-ctl-stock-3/#e-ctl-stock-310), [E-CTL-STOCK-311](/kb/rules/e-ctl-stock-3/#e-ctl-stock-311)) |
| A material with batch data but no positive batch gives no return line although its balance is positive | Stock stays at supplier | ([E-CTL-STOCK-313](/kb/rules/e-ctl-stock-3/#e-ctl-stock-313)) |
| Old-flow purchase order return button omits required arguments | Appears unable to succeed | ([E-CTL-STOCK-449](/kb/rules/e-ctl-stock-4/#e-ctl-stock-449)) |
| Inward cancellation changes quantities before checking limits and compares returned with delivered after reducing delivered | Depends on rollback | ([E-CTL-STOCK-317](/kb/rules/e-ctl-stock-3/#e-ctl-stock-317), [E-CTL-STOCK-343](/kb/rules/e-ctl-stock-3/#e-ctl-stock-343)) |
| Extra customer materials resolve to unordered duplicates; new line position is the count of lines plus one | Arbitrary choice, collisions | ([E-CTL-STOCK-325](/kb/rules/e-ctl-stock-3/#e-ctl-stock-325), [E-CTL-STOCK-355](/kb/rules/e-ctl-stock-3/#e-ctl-stock-355)) |
| Secondary-item lines cannot be returned; a finished-line reference on a material return and an all-secondary manufacture raise system errors; the finished warehouse message fails to format | Errors in place of refusals | ([E-CTL-STOCK-326](/kb/rules/e-ctl-stock-3/#e-ctl-stock-326), [E-CTL-STOCK-327](/kb/rules/e-ctl-stock-3/#e-ctl-stock-327), [E-CTL-STOCK-331](/kb/rules/e-ctl-stock-3/#e-ctl-stock-331), [E-CTL-STOCK-358](/kb/rules/e-ctl-stock-3/#e-ctl-stock-358), [E-CTL-STOCK-363](/kb/rules/e-ctl-stock-4/#e-ctl-stock-363)) |
| Returned quantities are not added back to the delivery allowance; the secondary lookup has no empty check | Over-restrictive, can crash | ([E-CTL-STOCK-345](/kb/rules/e-ctl-stock-3/#e-ctl-stock-345)) |
| Customer cost divides by an unguarded transfer quantity; cancellation does not restore the earlier average | Crash, drift | ([E-CTL-STOCK-347](/kb/rules/e-ctl-stock-3/#e-ctl-stock-347), [E-CTL-STOCK-356](/kb/rules/e-ctl-stock-3/#e-ctl-stock-356)) |
| Serial reservations are changed on every reservation holding the serial; batch adjustment reads one bundle entry per batch; restoration can give back more than this return released; reservation rows are rewritten without lock | Wrong reserved figures | ([E-CTL-STOCK-373](/kb/rules/e-ctl-stock-4/#e-ctl-stock-373), [E-CTL-STOCK-374](/kb/rules/e-ctl-stock-4/#e-ctl-stock-374), [E-CTL-STOCK-375](/kb/rules/e-ctl-stock-4/#e-ctl-stock-375), [E-CTL-STOCK-376](/kb/rules/e-ctl-stock-4/#e-ctl-stock-376)) |
| Work order need is computed only from reservations on the short lines; serial and batch reservations are never released | Stale work order reservations | ([E-CTL-STOCK-402](/kb/rules/e-ctl-stock-4/#e-ctl-stock-402)) |
| Missing stock movement or unset stock adjustment account leads to failures or blank legs in receipt accounting | Unclear errors, unbalanced legs | ([E-CTL-STOCK-395](/kb/rules/e-ctl-stock-4/#e-ctl-stock-395), [E-CTL-STOCK-396](/kb/rules/e-ctl-stock-4/#e-ctl-stock-396)) |

## 11. Open questions

These add to the questions in parts 5 and 6.

1. How should typed serial, batch and queue valuation combine for supplied materials, given that the rule record leaves the engines open ([E-CTL-STOCK-387](/kb/rules/e-ctl-stock-4/#e-ctl-stock-387))? INV-R-109 to INV-R-111 describe them for stock movements.
2. Do the order types carry a destination warehouse field that the dispatch header mapping expects? None was found in their definitions ([E-CTL-STOCK-308](/kb/rules/e-ctl-stock-3/#e-ctl-stock-308)).
3. Should a customer be able to return delivered secondary items ([E-CTL-STOCK-326](/kb/rules/e-ctl-stock-3/#e-ctl-stock-326))?
4. Can a marked output carry only a valuation type, which would make creation of the order secondary line fail ([E-CTL-STOCK-363](/kb/rules/e-ctl-stock-4/#e-ctl-stock-363))?
5. Do batch returns against a point-of-sale invoice rely on another path to get positive balances ([E-CTL-STOCK-408](/kb/rules/e-ctl-stock-4/#e-ctl-stock-408))?
6. Does the old-flow purchase order return action fail at run time? It was read from code, not run ([E-CTL-STOCK-449](/kb/rules/e-ctl-stock-4/#e-ctl-stock-449)).
7. Should the offer conditions for transfers and returns, which only the screen applies, be enforced by the server ([E-CTL-STOCK-448](/kb/rules/e-ctl-stock-4/#e-ctl-stock-448), [E-CTL-STOCK-449](/kb/rules/e-ctl-stock-4/#e-ctl-stock-449))?
8. Should the inspection and subcontracting requirements of this part stay in the inventory core, or move to the documents and manufacturing pages? Part 1 lists them as out of scope.

## 12. Traceability

Test hints are suggested checks.

| Requirement | Rules | Test hint |
| --- | --- | --- |
| INV-R-401 | [E-CTL-STOCK-100](/kb/rules/e-ctl-stock-1/#e-ctl-stock-100), [E-CTL-STOCK-002](/kb/rules/e-ctl-stock-1/#e-ctl-stock-002), [E-CTL-STOCK-001](/kb/rules/e-ctl-stock-1/#e-ctl-stock-001) | Manufacture entry: only the finished item row asks for inspection. |
| INV-R-402 | [E-CTL-STOCK-101](/kb/rules/e-ctl-stock-1/#e-ctl-stock-101), [E-CTL-STOCK-102](/kb/rules/e-ctl-stock-1/#e-ctl-stock-102), [E-CTL-STOCK-103](/kb/rules/e-ctl-stock-1/#e-ctl-stock-103), [E-CTL-STOCK-104](/kb/rules/e-ctl-stock-1/#e-ctl-stock-104) | Submit a delivery with a rejected inspection under the warning setting: accepted with an alert. |
| INV-R-403 | [E-CTL-STOCK-155](/kb/rules/e-ctl-stock-2/#e-ctl-stock-155), [E-CTL-STOCK-156](/kb/rules/e-ctl-stock-2/#e-ctl-stock-156) | Three items with a sample of 6 against accepted 5 on the second: the request fails on the second. |
| INV-R-404 | [E-CTL-STOCK-381](/kb/rules/e-ctl-stock-4/#e-ctl-stock-381) | An inspection of another item is refused. |
| INV-R-405 | [E-CTL-STOCK-442](/kb/rules/e-ctl-stock-4/#e-ctl-stock-442), [E-CTL-STOCK-443](/kb/rules/e-ctl-stock-4/#e-ctl-stock-443) | Receipts create Incoming, deliveries Outgoing inspections. |
| INV-R-406 | [E-CTL-STOCK-144](/kb/rules/e-ctl-stock-2/#e-ctl-stock-144) | A receipt against one Closed and one On Hold order reports both in one refusal. |
| INV-R-407 | [E-CTL-STOCK-107](/kb/rules/e-ctl-stock-1/#e-ctl-stock-107), [E-CTL-STOCK-106](/kb/rules/e-ctl-stock-1/#e-ctl-stock-106), [E-CTL-STOCK-109](/kb/rules/e-ctl-stock-1/#e-ctl-stock-109), [E-CTL-STOCK-122](/kb/rules/e-ctl-stock-2/#e-ctl-stock-122) | Rate 24 with factor 12 gives a stock unit rate of 2. |
| INV-R-408 | [E-CTL-STOCK-009](/kb/rules/e-ctl-stock-1/#e-ctl-stock-009) | A line with an unknown item code is refused and listed. |
| INV-R-409 | [E-CTL-STOCK-392](/kb/rules/e-ctl-stock-4/#e-ctl-stock-392) | A receipt dated tomorrow is refused. |
| INV-R-410 | [E-CTL-STOCK-044](/kb/rules/e-ctl-stock-1/#e-ctl-stock-044) | An unknown item code is refused by name. |
| INV-R-411 | [E-CTL-STOCK-018](/kb/rules/e-ctl-stock-1/#e-ctl-stock-018) | A serial in stock under batch A on a line for batch B is refused. |
| INV-R-412 | [E-CTL-STOCK-006](/kb/rules/e-ctl-stock-1/#e-ctl-stock-006) | Replace the bundle of a saved line with one holding a serial from another warehouse: refused. |
| INV-R-413 | [E-CTL-STOCK-043](/kb/rules/e-ctl-stock-1/#e-ctl-stock-043) | No source packed line has a bundle but the current one carries serial text: treated as old data. |
| INV-R-414 | [E-CTL-STOCK-045](/kb/rules/e-ctl-stock-1/#e-ctl-stock-045), [E-CTL-STOCK-046](/kb/rules/e-ctl-stock-1/#e-ctl-stock-046), [E-CTL-STOCK-039](/kb/rules/e-ctl-stock-1/#e-ctl-stock-039) | A supplied line of a receipt is Outward from the supplier warehouse; on a return it is Inward. |
| INV-R-415 | [E-CTL-STOCK-047](/kb/rules/e-ctl-stock-1/#e-ctl-stock-047) | Picking 8 when only 5 exist on an outward line is refused as insufficient stock. |
| INV-R-416 | [E-CTL-STOCK-028](/kb/rules/e-ctl-stock-1/#e-ctl-stock-028), [E-CTL-STOCK-030](/kb/rules/e-ctl-stock-1/#e-ctl-stock-030) | Two packed lines of one batch item: the second pick excludes what the first took. |
| INV-R-417 | [E-CTL-STOCK-149](/kb/rules/e-ctl-stock-2/#e-ctl-stock-149), [E-CTL-STOCK-150](/kb/rules/e-ctl-stock-2/#e-ctl-stock-150) | A preview of a return builds return bundles before converting typed serials. |
| INV-R-418 | [E-CTL-STOCK-068](/kb/rules/e-ctl-stock-1/#e-ctl-stock-068) | Bundle total 9.98 against line 10 is refused. |
| INV-R-419 | [E-CTL-STOCK-066](/kb/rules/e-ctl-stock-1/#e-ctl-stock-066), [E-CTL-STOCK-067](/kb/rules/e-ctl-stock-1/#e-ctl-stock-067), [E-CTL-STOCK-077](/kb/rules/e-ctl-stock-1/#e-ctl-stock-077) | Cancel a receipt: batch number and bundle are cleared on the line and the Batch record remains. |
| INV-R-420 | [E-CTL-STOCK-069](/kb/rules/e-ctl-stock-1/#e-ctl-stock-069), [E-CTL-STOCK-169](/kb/rules/e-ctl-stock-2/#e-ctl-stock-169), [E-CTL-STOCK-170](/kb/rules/e-ctl-stock-2/#e-ctl-stock-170), [E-CTL-STOCK-172](/kb/rules/e-ctl-stock-2/#e-ctl-stock-172), [E-CTL-STOCK-173](/kb/rules/e-ctl-stock-2/#e-ctl-stock-173), [E-CTL-STOCK-171](/kb/rules/e-ctl-stock-2/#e-ctl-stock-171) | Copy of 10 units limited to 4 takes from the first entries. |
| INV-R-421 | [E-CTL-STOCK-189](/kb/rules/e-ctl-stock-2/#e-ctl-stock-189) | +5 and -2 for one batch in one warehouse give 3. |
| INV-R-422 | [E-CTL-STOCK-380](/kb/rules/e-ctl-stock-4/#e-ctl-stock-380) | A reconciliation line bundle is Inward. |
| INV-R-423 | [E-CTL-STOCK-033](/kb/rules/e-ctl-stock-1/#e-ctl-stock-033) | A purchase receipt return builds ordinary bundles first and then rejected ones. |
| INV-R-424 | [E-CTL-STOCK-038](/kb/rules/e-ctl-stock-1/#e-ctl-stock-038) | Return from the rejected warehouse with a main bundle already linked needs none. |
| INV-R-425 | [E-CTL-STOCK-035](/kb/rules/e-ctl-stock-1/#e-ctl-stock-035), [E-CTL-STOCK-037](/kb/rules/e-ctl-stock-1/#e-ctl-stock-037), [E-CTL-STOCK-034](/kb/rules/e-ctl-stock-1/#e-ctl-stock-034) | A rejected return whose original has no returnable stock in the warehouse is refused by item and warehouse. |
| INV-R-426 | [E-CTL-STOCK-070](/kb/rules/e-ctl-stock-1/#e-ctl-stock-070), [E-CTL-STOCK-075](/kb/rules/e-ctl-stock-1/#e-ctl-stock-075), [E-CTL-STOCK-074](/kb/rules/e-ctl-stock-1/#e-ctl-stock-074) | Cancel a return: the quantity posted earlier is reused. |
| INV-R-427 | [E-CTL-STOCK-408](/kb/rules/e-ctl-stock-4/#e-ctl-stock-408) | A delivery bundle of -5 gives a returnable balance of 5. |
| INV-R-428 | [E-CTL-STOCK-409](/kb/rules/e-ctl-stock-4/#e-ctl-stock-409), [E-CTL-STOCK-410](/kb/rules/e-ctl-stock-4/#e-ctl-stock-410), [E-CTL-STOCK-411](/kb/rules/e-ctl-stock-4/#e-ctl-stock-411), [E-CTL-STOCK-412](/kb/rules/e-ctl-stock-4/#e-ctl-stock-412) | Request 2 of 3 returnable serials: the first 2 are taken then sorted. |
| INV-R-429 | [E-CTL-STOCK-098](/kb/rules/e-ctl-stock-1/#e-ctl-stock-098), [E-CTL-STOCK-099](/kb/rules/e-ctl-stock-1/#e-ctl-stock-099) | Delivery of 10 at 5 with 4 returned: the line reference is 30. |
| INV-R-430 | [E-CTL-STOCK-382](/kb/rules/e-ctl-stock-4/#e-ctl-stock-382), [E-CTL-STOCK-383](/kb/rules/e-ctl-stock-4/#e-ctl-stock-383) | References 100 and 50, billed 120 and 0: 66.666667. |
| INV-R-431 | [E-CTL-STOCK-105](/kb/rules/e-ctl-stock-1/#e-ctl-stock-105) | A stopped purchase order of 10 with 4 received contributes 4. |
| INV-R-432 | [E-CTL-STOCK-126](/kb/rules/e-ctl-stock-2/#e-ctl-stock-126) | A material receipt on the project does not add to consumption. |
| INV-R-433 | [E-CTL-STOCK-287](/kb/rules/e-ctl-stock-3/#e-ctl-stock-287), [E-CTL-STOCK-433](/kb/rules/e-ctl-stock-4/#e-ctl-stock-433), [E-CTL-STOCK-434](/kb/rules/e-ctl-stock-4/#e-ctl-stock-434) | A receipt against a closed order is refused unless it is a return. |
| INV-R-434 | [E-CTL-STOCK-390](/kb/rules/e-ctl-stock-4/#e-ctl-stock-390), [E-CTL-STOCK-292](/kb/rules/e-ctl-stock-3/#e-ctl-stock-292) | A return does not reopen a closed order. |
| INV-R-435 | [E-CTL-STOCK-298](/kb/rules/e-ctl-stock-3/#e-ctl-stock-298) | A stopped request refuses submission. |
| INV-R-436 | [E-CTL-STOCK-390](/kb/rules/e-ctl-stock-4/#e-ctl-stock-390), [E-CTL-STOCK-391](/kb/rules/e-ctl-stock-4/#e-ctl-stock-391) | A fully received submitted order is Completed. |
| INV-R-437 | [E-CTL-STOCK-433](/kb/rules/e-ctl-stock-4/#e-ctl-stock-433) | Closed orders no longer count as ordered. |
| INV-R-438 | [E-CTL-STOCK-434](/kb/rules/e-ctl-stock-4/#e-ctl-stock-434) | Order A short 5 and order B over-supplied by 3 reserve 5. |
| INV-R-439 | [E-CTL-STOCK-117](/kb/rules/e-ctl-stock-1/#e-ctl-stock-117), [E-CTL-STOCK-118](/kb/rules/e-ctl-stock-1/#e-ctl-stock-118) | Dispatch 10 with 2 returned at factor 1: 8 is receivable. |
| INV-R-440 | [E-CTL-STOCK-183](/kb/rules/e-ctl-stock-2/#e-ctl-stock-183) | Requested 10, preceding 4 and 3: last entry becomes 3. |
| INV-R-441 | [E-CTL-STOCK-120](/kb/rules/e-ctl-stock-1/#e-ctl-stock-120) | Capacity 100, balance 90, net receipt 10 passes; 11 is refused. |
| INV-R-442 | [E-CTL-STOCK-184](/kb/rules/e-ctl-stock-2/#e-ctl-stock-184), [E-CTL-STOCK-011](/kb/rules/e-ctl-stock-1/#e-ctl-stock-011) | A supplied line overrides the account resolved for the same item on the item lines. |
| INV-R-443 | [E-CTL-STOCK-058](/kb/rules/e-ctl-stock-1/#e-ctl-stock-058), [E-CTL-STOCK-059](/kb/rules/e-ctl-stock-1/#e-ctl-stock-059), [E-CTL-STOCK-060](/kb/rules/e-ctl-stock-1/#e-ctl-stock-060) | A reconciliation produces one synthetic accounting row per ledger line with the document expense account. |
| INV-R-444 | [E-CTL-STOCK-127](/kb/rules/e-ctl-stock-2/#e-ctl-stock-127), [E-CTL-STOCK-423](/kb/rules/e-ctl-stock-4/#e-ctl-stock-423) | A leg without project takes the header project. |
| INV-R-445 | [E-CTL-STOCK-095](/kb/rules/e-ctl-stock-1/#e-ctl-stock-095) | Cancel a delivery note: no journal cleanup, its ledger entries are reversed. |
| INV-R-446 | [E-CTL-STOCK-185](/kb/rules/e-ctl-stock-2/#e-ctl-stock-185), [E-CTL-STOCK-056](/kb/rules/e-ctl-stock-1/#e-ctl-stock-056) | Item row gives only a contra account and the group row gives an expense account: the item contra is discarded. |
| INV-R-447 | [E-CTL-STOCK-395](/kb/rules/e-ctl-stock-4/#e-ctl-stock-395), [E-CTL-STOCK-014](/kb/rules/e-ctl-stock-1/#e-ctl-stock-014), [E-CTL-STOCK-385](/kb/rules/e-ctl-stock-4/#e-ctl-stock-385) | Stock change 1000 with service cost 100: debit inventory 1000, credit item expense 900 and service expense 100. |
| INV-R-448 | [E-CTL-STOCK-396](/kb/rules/e-ctl-stock-4/#e-ctl-stock-396) | Line amount 100, stock change 98: debit stock adjustment 2. |
| INV-R-449 | [E-CTL-STOCK-397](/kb/rules/e-ctl-stock-4/#e-ctl-stock-397) | Supplied 300 consumed: credit supplier warehouse inventory, debit material expense. |
| INV-R-450 | [E-CTL-STOCK-398](/kb/rules/e-ctl-stock-4/#e-ctl-stock-398), [E-CTL-STOCK-399](/kb/rules/e-ctl-stock-4/#e-ctl-stock-399) | Received 10 at 5 extra per unit: debit 50 to item expense, credit the cost account. |
| INV-R-451 | [E-CTL-STOCK-423](/kb/rules/e-ctl-stock-4/#e-ctl-stock-423) | Foreign account amount 1000 / 83 = 12.05. |
| INV-R-452 | [E-CTL-STOCK-413](/kb/rules/e-ctl-stock-4/#e-ctl-stock-413) | A plain row behaves like a document row. |
| INV-R-453 | [E-CTL-STOCK-444](/kb/rules/e-ctl-stock-4/#e-ctl-stock-444), [E-CTL-STOCK-185](/kb/rules/e-ctl-stock-2/#e-ctl-stock-185) | Contra account blank at every level and company: posting refused. |
| INV-R-454 | [E-CTL-STOCK-079](/kb/rules/e-ctl-stock-1/#e-ctl-stock-079), [E-CTL-STOCK-078](/kb/rules/e-ctl-stock-1/#e-ctl-stock-078) | Two charges of 30 and 20 on one receipt line give 50 and the larger cost center name. |
| INV-R-455 | [E-CTL-STOCK-080](/kb/rules/e-ctl-stock-1/#e-ctl-stock-080) | A line with a negative landed amount still qualifies. |
| INV-R-456 | [E-CTL-STOCK-082](/kb/rules/e-ctl-stock-1/#e-ctl-stock-082) | Charge 100, weights 3 and 1: shares 75 and 25. |
| INV-R-457 | [E-CTL-STOCK-291](/kb/rules/e-ctl-stock-3/#e-ctl-stock-291), [E-CTL-STOCK-388](/kb/rules/e-ctl-stock-4/#e-ctl-stock-388) | No rate and no fallback under perpetual inventory: refused. |
| INV-R-458 | [E-CTL-STOCK-293](/kb/rules/e-ctl-stock-3/#e-ctl-stock-293), [E-CTL-STOCK-294](/kb/rules/e-ctl-stock-3/#e-ctl-stock-294), [E-CTL-STOCK-295](/kb/rules/e-ctl-stock-3/#e-ctl-stock-295) | Total 100, targeted 40 on one row, 60 spread by quantity. |
| INV-R-459 | [E-CTL-STOCK-387](/kb/rules/e-ctl-stock-4/#e-ctl-stock-387), [E-CTL-STOCK-388](/kb/rules/e-ctl-stock-4/#e-ctl-stock-388) | Standard cost item with no cost in force falls back to the general rate. |
| INV-R-460 | [E-CTL-STOCK-424](/kb/rules/e-ctl-stock-4/#e-ctl-stock-424), [E-CTL-STOCK-425](/kb/rules/e-ctl-stock-4/#e-ctl-stock-425) | Allocation 10 percent: main output takes 90 percent of the extended cost. |
| INV-R-461 | [E-CTL-STOCK-384](/kb/rules/e-ctl-stock-4/#e-ctl-stock-384), [E-CTL-STOCK-288](/kb/rules/e-ctl-stock-3/#e-ctl-stock-288) | Consume 2.5: the supplier warehouse moves -2.5. |
| INV-R-462 | [E-CTL-STOCK-289](/kb/rules/e-ctl-stock-3/#e-ctl-stock-289), [E-CTL-STOCK-389](/kb/rules/e-ctl-stock-4/#e-ctl-stock-389), [E-CTL-STOCK-290](/kb/rules/e-ctl-stock-3/#e-ctl-stock-290) | A receipt of a finished item with a rejected quantity writes accepted and rejected movements. |
| INV-R-463 | [E-CTL-STOCK-393](/kb/rules/e-ctl-stock-4/#e-ctl-stock-393), [E-CTL-STOCK-394](/kb/rules/e-ctl-stock-4/#e-ctl-stock-394) | Cancel a receipt: its bundles are marked cancelled and line links cleared. |
| INV-R-464 | [E-CTL-STOCK-420](/kb/rules/e-ctl-stock-4/#e-ctl-stock-420), [E-CTL-STOCK-421](/kb/rules/e-ctl-stock-4/#e-ctl-stock-421), [E-CTL-STOCK-422](/kb/rules/e-ctl-stock-4/#e-ctl-stock-422) | 2.5 at zero places: banker gives 2, commercial gives 3. |
| INV-R-465 | [E-CTL-STOCK-153](/kb/rules/e-ctl-stock-2/#e-ctl-stock-153) | Two issue lines of one pair where one row has a layer queue: background repost. |
| INV-R-466 | [E-CTL-STOCK-161](/kb/rules/e-ctl-stock-2/#e-ctl-stock-161) | A cached voucher with no entry for a pair means no later movement. |
| INV-R-467 | [E-CTL-STOCK-165](/kb/rules/e-ctl-stock-2/#e-ctl-stock-165), [E-CTL-STOCK-167](/kb/rules/e-ctl-stock-2/#e-ctl-stock-167), [E-CTL-STOCK-168](/kb/rules/e-ctl-stock-2/#e-ctl-stock-168) | A history rebuild request is dated 1900-01-01 00:01. |
| INV-R-468 | [E-CTL-STOCK-191](/kb/rules/e-ctl-stock-2/#e-ctl-stock-191), [E-CTL-STOCK-215](/kb/rules/e-ctl-stock-2/#e-ctl-stock-215), [E-CTL-STOCK-216](/kb/rules/e-ctl-stock-2/#e-ctl-stock-216), [E-CTL-STOCK-192](/kb/rules/e-ctl-stock-2/#e-ctl-stock-192) | A row with neither item code nor main item code is removed and rows renumbered. |
| INV-R-469 | [E-CTL-STOCK-194](/kb/rules/e-ctl-stock-2/#e-ctl-stock-194), [E-CTL-STOCK-193](/kb/rules/e-ctl-stock-2/#e-ctl-stock-193) | An additional cost account in a foreign currency is refused by row. |
| INV-R-470 | [E-CTL-STOCK-213](/kb/rules/e-ctl-stock-2/#e-ctl-stock-213), [E-CTL-STOCK-214](/kb/rules/e-ctl-stock-2/#e-ctl-stock-214) | Rejected quantity with no rejected warehouse anywhere is refused. |
| INV-R-471 | [E-CTL-STOCK-217](/kb/rules/e-ctl-stock-2/#e-ctl-stock-217), [E-CTL-STOCK-219](/kb/rules/e-ctl-stock-2/#e-ctl-stock-219), [E-CTL-STOCK-224](/kb/rules/e-ctl-stock-2/#e-ctl-stock-224), [E-CTL-STOCK-223](/kb/rules/e-ctl-stock-2/#e-ctl-stock-223), [E-CTL-STOCK-218](/kb/rules/e-ctl-stock-2/#e-ctl-stock-218), [E-CTL-STOCK-220](/kb/rules/e-ctl-stock-2/#e-ctl-stock-220) | A primary line without a bill of materials is refused. |
| INV-R-472 | [E-CTL-STOCK-221](/kb/rules/e-ctl-stock-2/#e-ctl-stock-221), [E-CTL-STOCK-222](/kb/rules/e-ctl-stock-2/#e-ctl-stock-222) | Ordered 100, subcontracted 40, factor 2: ceiling 30. |
| INV-R-473 | [E-CTL-STOCK-303](/kb/rules/e-ctl-stock-3/#e-ctl-stock-303) | Row quantity 10 with 12 subcontracted gives -2. |
| INV-R-474 | [E-CTL-STOCK-226](/kb/rules/e-ctl-stock-2/#e-ctl-stock-226), [E-CTL-STOCK-227](/kb/rules/e-ctl-stock-2/#e-ctl-stock-227), [E-CTL-STOCK-228](/kb/rules/e-ctl-stock-2/#e-ctl-stock-228) | Changing only the warehouse of a saved line rebuilds nothing. |
| INV-R-475 | [E-CTL-STOCK-230](/kb/rules/e-ctl-stock-2/#e-ctl-stock-230), [E-CTL-STOCK-231](/kb/rules/e-ctl-stock-2/#e-ctl-stock-231), [E-CTL-STOCK-232](/kb/rules/e-ctl-stock-2/#e-ctl-stock-232), [E-CTL-STOCK-243](/kb/rules/e-ctl-stock-3/#e-ctl-stock-243) | A returned transfer of 4 reduces the availability by 4. |
| INV-R-476 | [E-CTL-STOCK-235](/kb/rules/e-ctl-stock-2/#e-ctl-stock-235), [E-CTL-STOCK-237](/kb/rules/e-ctl-stock-2/#e-ctl-stock-237), [E-CTL-STOCK-236](/kb/rules/e-ctl-stock-2/#e-ctl-stock-236), [E-CTL-STOCK-238](/kb/rules/e-ctl-stock-2/#e-ctl-stock-238), [E-CTL-STOCK-239](/kb/rules/e-ctl-stock-2/#e-ctl-stock-239), [E-CTL-STOCK-240](/kb/rules/e-ctl-stock-2/#e-ctl-stock-240), [E-CTL-STOCK-242](/kb/rules/e-ctl-stock-3/#e-ctl-stock-242) | An earlier receipt of 3 units with serials removes those serials from availability. |
| INV-R-477 | [E-CTL-STOCK-195](/kb/rules/e-ctl-stock-2/#e-ctl-stock-195), [E-CTL-STOCK-424](/kb/rules/e-ctl-stock-4/#e-ctl-stock-424), [E-CTL-STOCK-425](/kb/rules/e-ctl-stock-4/#e-ctl-stock-425), [E-CTL-STOCK-196](/kb/rules/e-ctl-stock-2/#e-ctl-stock-196), [E-CTL-STOCK-387](/kb/rules/e-ctl-stock-4/#e-ctl-stock-387), [E-CTL-STOCK-388](/kb/rules/e-ctl-stock-4/#e-ctl-stock-388), [E-CTL-STOCK-197](/kb/rules/e-ctl-stock-2/#e-ctl-stock-197), [E-CTL-STOCK-199](/kb/rules/e-ctl-stock-2/#e-ctl-stock-199), [E-CTL-STOCK-198](/kb/rules/e-ctl-stock-2/#e-ctl-stock-198) | A rejected-quantity return line of a FIFO material gets rate 0. |
| INV-R-478 | [E-CTL-STOCK-244](/kb/rules/e-ctl-stock-3/#e-ctl-stock-244) | A return transfer removes the serials it names. |
| INV-R-479 | [E-CTL-STOCK-245](/kb/rules/e-ctl-stock-3/#e-ctl-stock-245) | Without linked orders nothing is loaded. |
| INV-R-480 | [E-CTL-STOCK-272](/kb/rules/e-ctl-stock-3/#e-ctl-stock-272), [E-CTL-STOCK-246](/kb/rules/e-ctl-stock-3/#e-ctl-stock-246) | Editing only the bill of an unchanged receipt line does not regenerate its materials. |
| INV-R-481 | [E-CTL-STOCK-247](/kb/rules/e-ctl-stock-3/#e-ctl-stock-247), [E-CTL-STOCK-248](/kb/rules/e-ctl-stock-3/#e-ctl-stock-248), [E-CTL-STOCK-273](/kb/rules/e-ctl-stock-3/#e-ctl-stock-273) | Bill of 10 units with stock quantity 5 of a component: 0.5 per unit. |
| INV-R-482 | [E-CTL-STOCK-250](/kb/rules/e-ctl-stock-3/#e-ctl-stock-250), [E-CTL-STOCK-251](/kb/rules/e-ctl-stock-3/#e-ctl-stock-251), [E-CTL-STOCK-267](/kb/rules/e-ctl-stock-3/#e-ctl-stock-267), [E-CTL-STOCK-255](/kb/rules/e-ctl-stock-3/#e-ctl-stock-255), [E-CTL-STOCK-256](/kb/rules/e-ctl-stock-3/#e-ctl-stock-256), [E-CTL-STOCK-257](/kb/rules/e-ctl-stock-3/#e-ctl-stock-257) | A customer-provided component defaults to the customer warehouse. |
| INV-R-483 | [E-CTL-STOCK-270](/kb/rules/e-ctl-stock-3/#e-ctl-stock-270), [E-CTL-STOCK-274](/kb/rules/e-ctl-stock-3/#e-ctl-stock-274) | Costing quantity 4 of pending 10 with 25 left at supplier: 10. |
| INV-R-484 | [E-CTL-STOCK-265](/kb/rules/e-ctl-stock-3/#e-ctl-stock-265), [E-CTL-STOCK-268](/kb/rules/e-ctl-stock-3/#e-ctl-stock-268), [E-CTL-STOCK-269](/kb/rules/e-ctl-stock-3/#e-ctl-stock-269), [E-CTL-STOCK-266](/kb/rules/e-ctl-stock-3/#e-ctl-stock-266), [E-CTL-STOCK-252](/kb/rules/e-ctl-stock-3/#e-ctl-stock-252), [E-CTL-STOCK-253](/kb/rules/e-ctl-stock-3/#e-ctl-stock-253), [E-CTL-STOCK-254](/kb/rules/e-ctl-stock-3/#e-ctl-stock-254), [E-CTL-STOCK-259](/kb/rules/e-ctl-stock-3/#e-ctl-stock-259), [E-CTL-STOCK-260](/kb/rules/e-ctl-stock-3/#e-ctl-stock-260) | Demand 8, batches of 5 and 2: 7 allocated and the shortfall follows the rules. |
| INV-R-485 | [E-CTL-STOCK-258](/kb/rules/e-ctl-stock-3/#e-ctl-stock-258), [E-CTL-STOCK-264](/kb/rules/e-ctl-stock-3/#e-ctl-stock-264), [E-CTL-STOCK-262](/kb/rules/e-ctl-stock-3/#e-ctl-stock-262), [E-CTL-STOCK-275](/kb/rules/e-ctl-stock-3/#e-ctl-stock-275), [E-CTL-STOCK-276](/kb/rules/e-ctl-stock-3/#e-ctl-stock-276), [E-CTL-STOCK-278](/kb/rules/e-ctl-stock-3/#e-ctl-stock-278), [E-CTL-STOCK-283](/kb/rules/e-ctl-stock-3/#e-ctl-stock-283) | A receipt line with a bundle takes the bundle average as rate. |
| INV-R-486 | [E-CTL-STOCK-279](/kb/rules/e-ctl-stock-3/#e-ctl-stock-279), [E-CTL-STOCK-280](/kb/rules/e-ctl-stock-3/#e-ctl-stock-280), [E-CTL-STOCK-281](/kb/rules/e-ctl-stock-3/#e-ctl-stock-281) | A batch never sent against the order is refused. |
| INV-R-487 | [E-CTL-STOCK-186](/kb/rules/e-ctl-stock-2/#e-ctl-stock-186), [E-CTL-STOCK-261](/kb/rules/e-ctl-stock-3/#e-ctl-stock-261) | Balance equal to the requirement passes. |
| INV-R-488 | [E-CTL-STOCK-284](/kb/rules/e-ctl-stock-3/#e-ctl-stock-284), [E-CTL-STOCK-285](/kb/rules/e-ctl-stock-3/#e-ctl-stock-285), [E-CTL-STOCK-286](/kb/rules/e-ctl-stock-3/#e-ctl-stock-286) | Order line consumed = sum of sent minus left. |
| INV-R-489 | [E-CTL-STOCK-301](/kb/rules/e-ctl-stock-3/#e-ctl-stock-301) | Positive consumption of two serials gives two -1 entries. |
| INV-R-490 | [E-CTL-STOCK-445](/kb/rules/e-ctl-stock-4/#e-ctl-stock-445) | Reset on a receipt with direct fields: rows come back without batches. |
| INV-R-491 | [E-CTL-STOCK-296](/kb/rules/e-ctl-stock-3/#e-ctl-stock-296) | No balance record gives 0. |
| INV-R-492 | [E-CTL-STOCK-201](/kb/rules/e-ctl-stock-2/#e-ctl-stock-201), [E-CTL-STOCK-203](/kb/rules/e-ctl-stock-2/#e-ctl-stock-203), [E-CTL-STOCK-208](/kb/rules/e-ctl-stock-2/#e-ctl-stock-208) | Original consumed 10 on 5 received; 2 already returned. |
| INV-R-493 | [E-CTL-STOCK-202](/kb/rules/e-ctl-stock-2/#e-ctl-stock-202), [E-CTL-STOCK-205](/kb/rules/e-ctl-stock-2/#e-ctl-stock-205), [E-CTL-STOCK-209](/kb/rules/e-ctl-stock-2/#e-ctl-stock-209), [E-CTL-STOCK-210](/kb/rules/e-ctl-stock-2/#e-ctl-stock-210) | Original 10 consumed for 5 units; returning 1 unit takes back 2. |
| INV-R-494 | [E-CTL-STOCK-204](/kb/rules/e-ctl-stock-2/#e-ctl-stock-204), [E-CTL-STOCK-211](/kb/rules/e-ctl-stock-2/#e-ctl-stock-211) | Returning a serial that was already returned is refused. |
| INV-R-495 | [E-CTL-STOCK-299](/kb/rules/e-ctl-stock-3/#e-ctl-stock-299) | Returns remove every occurrence. |
| INV-R-496 | [E-CTL-STOCK-304](/kb/rules/e-ctl-stock-3/#e-ctl-stock-304), [E-CTL-STOCK-305](/kb/rules/e-ctl-stock-3/#e-ctl-stock-305), [E-CTL-STOCK-308](/kb/rules/e-ctl-stock-3/#e-ctl-stock-308), [E-CTL-STOCK-309](/kb/rules/e-ctl-stock-3/#e-ctl-stock-309), [E-CTL-STOCK-306](/kb/rules/e-ctl-stock-3/#e-ctl-stock-306), [E-CTL-STOCK-307](/kb/rules/e-ctl-stock-3/#e-ctl-stock-307) | A fully supplied requirement produces no line even if an over-transfer allowance remains. |
| INV-R-497 | [E-CTL-STOCK-312](/kb/rules/e-ctl-stock-3/#e-ctl-stock-312), [E-CTL-STOCK-313](/kb/rules/e-ctl-stock-3/#e-ctl-stock-313), [E-CTL-STOCK-314](/kb/rules/e-ctl-stock-3/#e-ctl-stock-314), [E-CTL-STOCK-311](/kb/rules/e-ctl-stock-3/#e-ctl-stock-311), [E-CTL-STOCK-310](/kb/rules/e-ctl-stock-3/#e-ctl-stock-310) | All material already received: refused. |
| INV-R-498 | [E-CTL-STOCK-429](/kb/rules/e-ctl-stock-4/#e-ctl-stock-429) | Requirement 100, allowance 10 percent, sent 105: 5 more passes, 6 is refused. |
| INV-R-499 | [E-CTL-STOCK-430](/kb/rules/e-ctl-stock-4/#e-ctl-stock-430) | A reference pointing to another finished item is replaced. |
| INV-R-500 | [E-CTL-STOCK-448](/kb/rules/e-ctl-stock-4/#e-ctl-stock-448), [E-CTL-STOCK-449](/kb/rules/e-ctl-stock-4/#e-ctl-stock-449) | Order line fully supplied but within allowance: transfer offered, yet produces no lines. |
| INV-R-501 | [E-CTL-STOCK-450](/kb/rules/e-ctl-stock-4/#e-ctl-stock-450) | Choosing a subcontracting order clears the purchase order. |
| INV-R-502 | [E-CTL-STOCK-131](/kb/rules/e-ctl-stock-2/#e-ctl-stock-131) | A subcontracting receipt that is a return leaves reservations untouched. |
| INV-R-503 | [E-CTL-STOCK-135](/kb/rules/e-ctl-stock-2/#e-ctl-stock-135), [E-CTL-STOCK-133](/kb/rules/e-ctl-stock-2/#e-ctl-stock-133), [E-CTL-STOCK-134](/kb/rules/e-ctl-stock-2/#e-ctl-stock-134), [E-CTL-STOCK-431](/kb/rules/e-ctl-stock-4/#e-ctl-stock-431), [E-CTL-STOCK-432](/kb/rules/e-ctl-stock-4/#e-ctl-stock-432) | Reserved 10, open 6, consume 8: a quantity reservation takes 6. |
| INV-R-504 | [E-CTL-STOCK-132](/kb/rules/e-ctl-stock-2/#e-ctl-stock-132), [E-CTL-STOCK-135](/kb/rules/e-ctl-stock-2/#e-ctl-stock-135), [E-CTL-STOCK-136](/kb/rules/e-ctl-stock-2/#e-ctl-stock-136), [E-CTL-STOCK-137](/kb/rules/e-ctl-stock-2/#e-ctl-stock-137), [E-CTL-STOCK-138](/kb/rules/e-ctl-stock-2/#e-ctl-stock-138), [E-CTL-STOCK-177](/kb/rules/e-ctl-stock-2/#e-ctl-stock-177), [E-CTL-STOCK-178](/kb/rules/e-ctl-stock-2/#e-ctl-stock-178), [E-CTL-STOCK-179](/kb/rules/e-ctl-stock-2/#e-ctl-stock-179), [E-CTL-STOCK-180](/kb/rules/e-ctl-stock-2/#e-ctl-stock-180), [E-CTL-STOCK-176](/kb/rules/e-ctl-stock-2/#e-ctl-stock-176), [E-CTL-STOCK-181](/kb/rules/e-ctl-stock-2/#e-ctl-stock-181) | Cancel the first of two consumptions: the second keeps its own share. |
| INV-R-505 | [E-CTL-STOCK-182](/kb/rules/e-ctl-stock-2/#e-ctl-stock-182) | Reserved 5, consumed 6: open is -1. |
| INV-R-506 | [E-CTL-STOCK-431](/kb/rules/e-ctl-stock-4/#e-ctl-stock-431) | Reserved 10, transferred 4: Partially Used; 10: Closed. |
| INV-R-507 | [E-CTL-STOCK-432](/kb/rules/e-ctl-stock-4/#e-ctl-stock-432) | Reservation totals 10 reserved, 4 delivered write 6 to the line. |
| INV-R-508 | [E-CTL-STOCK-451](/kb/rules/e-ctl-stock-4/#e-ctl-stock-451) | Fractional quantity for a whole-number unit is refused. |
| INV-R-509 | [E-CTL-STOCK-440](/kb/rules/e-ctl-stock-4/#e-ctl-stock-440) | A preview of a manufacture entry does not fail on its own order reservation. |
| INV-R-510 | [E-CTL-STOCK-402](/kb/rules/e-ctl-stock-4/#e-ctl-stock-402), [E-CTL-STOCK-403](/kb/rules/e-ctl-stock-4/#e-ctl-stock-403), [E-CTL-STOCK-404](/kb/rules/e-ctl-stock-4/#e-ctl-stock-404) | Reserved 10, required 6, shortage 3: release 3. |
| INV-R-511 | [E-CTL-STOCK-315](/kb/rules/e-ctl-stock-3/#e-ctl-stock-315), [E-CTL-STOCK-318](/kb/rules/e-ctl-stock-3/#e-ctl-stock-318), [E-CTL-STOCK-319](/kb/rules/e-ctl-stock-3/#e-ctl-stock-319), [E-CTL-STOCK-316](/kb/rules/e-ctl-stock-3/#e-ctl-stock-316), [E-CTL-STOCK-317](/kb/rules/e-ctl-stock-3/#e-ctl-stock-317) | A Closed order stops a Manufacture entry. |
| INV-R-512 | [E-CTL-STOCK-320](/kb/rules/e-ctl-stock-3/#e-ctl-stock-320), [E-CTL-STOCK-321](/kb/rules/e-ctl-stock-3/#e-ctl-stock-321), [E-CTL-STOCK-322](/kb/rules/e-ctl-stock-3/#e-ctl-stock-322), [E-CTL-STOCK-323](/kb/rules/e-ctl-stock-3/#e-ctl-stock-323) | The same order line twice on one receipt is refused. |
| INV-R-513 | [E-CTL-STOCK-324](/kb/rules/e-ctl-stock-3/#e-ctl-stock-324), [E-CTL-STOCK-325](/kb/rules/e-ctl-stock-3/#e-ctl-stock-325), [E-CTL-STOCK-355](/kb/rules/e-ctl-stock-3/#e-ctl-stock-355) | An extra material without finished reference is refused. |
| INV-R-514 | [E-CTL-STOCK-326](/kb/rules/e-ctl-stock-3/#e-ctl-stock-326), [E-CTL-STOCK-327](/kb/rules/e-ctl-stock-3/#e-ctl-stock-327), [E-CTL-STOCK-328](/kb/rules/e-ctl-stock-3/#e-ctl-stock-328) | Received 10, 4 on work orders, 5 returned: 2 more is refused. |
| INV-R-515 | [E-CTL-STOCK-337](/kb/rules/e-ctl-stock-3/#e-ctl-stock-337), [E-CTL-STOCK-329](/kb/rules/e-ctl-stock-3/#e-ctl-stock-329) | Receipt into a warehouse other than the customer warehouse is refused. |
| INV-R-516 | [E-CTL-STOCK-330](/kb/rules/e-ctl-stock-3/#e-ctl-stock-330) | Required 10, reserved 12: up to 12 may be transferred. |
| INV-R-517 | [E-CTL-STOCK-331](/kb/rules/e-ctl-stock-3/#e-ctl-stock-331), [E-CTL-STOCK-334](/kb/rules/e-ctl-stock-3/#e-ctl-stock-334), [E-CTL-STOCK-333](/kb/rules/e-ctl-stock-3/#e-ctl-stock-333), [E-CTL-STOCK-335](/kb/rules/e-ctl-stock-3/#e-ctl-stock-335) | Consumption above transferred material is refused. |
| INV-R-518 | [E-CTL-STOCK-347](/kb/rules/e-ctl-stock-3/#e-ctl-stock-347), [E-CTL-STOCK-336](/kb/rules/e-ctl-stock-3/#e-ctl-stock-336) | Receipt of customer material posts at zero value. |
| INV-R-519 | [E-CTL-STOCK-338](/kb/rules/e-ctl-stock-3/#e-ctl-stock-338), [E-CTL-STOCK-339](/kb/rules/e-ctl-stock-3/#e-ctl-stock-339), [E-CTL-STOCK-342](/kb/rules/e-ctl-stock-3/#e-ctl-stock-342) | Returning a serial that is not reserved on the order line is refused. |
| INV-R-520 | [E-CTL-STOCK-341](/kb/rules/e-ctl-stock-3/#e-ctl-stock-341), [E-CTL-STOCK-340](/kb/rules/e-ctl-stock-3/#e-ctl-stock-340) | Delivered 5 of a batch, returning 6 is refused. |
| INV-R-521 | [E-CTL-STOCK-343](/kb/rules/e-ctl-stock-3/#e-ctl-stock-343), [E-CTL-STOCK-344](/kb/rules/e-ctl-stock-3/#e-ctl-stock-344), [E-CTL-STOCK-345](/kb/rules/e-ctl-stock-3/#e-ctl-stock-345) | Ordered 10, produced 12, over-production delivery off: 10 may be delivered. |
| INV-R-522 | [E-CTL-STOCK-353](/kb/rules/e-ctl-stock-3/#e-ctl-stock-353), [E-CTL-STOCK-354](/kb/rules/e-ctl-stock-3/#e-ctl-stock-354), [E-CTL-STOCK-352](/kb/rules/e-ctl-stock-3/#e-ctl-stock-352), [E-CTL-STOCK-365](/kb/rules/e-ctl-stock-4/#e-ctl-stock-365) | Delivery of 3 raises delivered by 3; cancel lowers it. |
| INV-R-523 | [E-CTL-STOCK-356](/kb/rules/e-ctl-stock-3/#e-ctl-stock-356), [E-CTL-STOCK-357](/kb/rules/e-ctl-stock-3/#e-ctl-stock-357) | On hand 10 at 5, receive 10 at 7: rate 6. |
| INV-R-524 | [E-CTL-STOCK-358](/kb/rules/e-ctl-stock-3/#e-ctl-stock-358), [E-CTL-STOCK-359](/kb/rules/e-ctl-stock-3/#e-ctl-stock-359), [E-CTL-STOCK-360](/kb/rules/e-ctl-stock-3/#e-ctl-stock-360) | Additional non-customer material consumed adds a new received line. |
| INV-R-525 | [E-CTL-STOCK-361](/kb/rules/e-ctl-stock-3/#e-ctl-stock-361), [E-CTL-STOCK-362](/kb/rules/e-ctl-stock-4/#e-ctl-stock-362), [E-CTL-STOCK-363](/kb/rules/e-ctl-stock-4/#e-ctl-stock-363) | Cancel the only production of a by-product: the line is deleted. |
| INV-R-526 | [E-CTL-STOCK-348](/kb/rules/e-ctl-stock-3/#e-ctl-stock-348), [E-CTL-STOCK-349](/kb/rules/e-ctl-stock-3/#e-ctl-stock-349), [E-CTL-STOCK-350](/kb/rules/e-ctl-stock-3/#e-ctl-stock-350), [E-CTL-STOCK-351](/kb/rules/e-ctl-stock-3/#e-ctl-stock-351), [E-CTL-STOCK-364](/kb/rules/e-ctl-stock-4/#e-ctl-stock-364) | Cancel a customer receipt whose material is on a work order: refused. |
| INV-R-527 | [E-CTL-STOCK-451](/kb/rules/e-ctl-stock-4/#e-ctl-stock-451), [E-CTL-STOCK-366](/kb/rules/e-ctl-stock-4/#e-ctl-stock-366) | A receipt of 10 creates a submitted reservation of 10 for the order line. |
| INV-R-528 | [E-CTL-STOCK-369](/kb/rules/e-ctl-stock-4/#e-ctl-stock-369), [E-CTL-STOCK-367](/kb/rules/e-ctl-stock-4/#e-ctl-stock-367), [E-CTL-STOCK-370](/kb/rules/e-ctl-stock-4/#e-ctl-stock-370), [E-CTL-STOCK-371](/kb/rules/e-ctl-stock-4/#e-ctl-stock-371), [E-CTL-STOCK-373](/kb/rules/e-ctl-stock-4/#e-ctl-stock-373), [E-CTL-STOCK-374](/kb/rules/e-ctl-stock-4/#e-ctl-stock-374), [E-CTL-STOCK-375](/kb/rules/e-ctl-stock-4/#e-ctl-stock-375), [E-CTL-STOCK-431](/kb/rules/e-ctl-stock-4/#e-ctl-stock-431), [E-CTL-STOCK-432](/kb/rules/e-ctl-stock-4/#e-ctl-stock-432), [E-CTL-STOCK-376](/kb/rules/e-ctl-stock-4/#e-ctl-stock-376), [E-CTL-STOCK-377](/kb/rules/e-ctl-stock-4/#e-ctl-stock-377), [E-CTL-STOCK-400](/kb/rules/e-ctl-stock-4/#e-ctl-stock-400), [E-CTL-STOCK-401](/kb/rules/e-ctl-stock-4/#e-ctl-stock-401), [E-CTL-STOCK-378](/kb/rules/e-ctl-stock-4/#e-ctl-stock-378) | Release 3 from reservations: oldest first. |
| INV-R-529 | [E-CTL-STOCK-405](/kb/rules/e-ctl-stock-4/#e-ctl-stock-405) | Cancellation releases receipt reservations before the stock is reversed. |
| INV-R-530 | [E-CTL-STOCK-400](/kb/rules/e-ctl-stock-4/#e-ctl-stock-400) | Required 10, usable received 8: 80.00 percent. |
| INV-R-531 | [E-CTL-STOCK-401](/kb/rules/e-ctl-stock-4/#e-ctl-stock-401) | Returned 100 percent wins over Delivered. |
