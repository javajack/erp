---
title: "Inventory core (part 11: further requirements for serial numbers, batches and serial-batch bundles)"
description: "Further requirements for bundle handling, serial and batch availability, bundle valuation, returns and entry surfaces."
sidebar:
  order: 17
---

This part completes the earlier parts for serial numbers, batches and serial-batch bundles. Requirement ids continue from INV-R-601. Terms and records are those of part 1; section numbers 4.100 onward continue the requirements of the earlier parts.

## 4. Requirements (continued)

### 4.100 Keeping bundle headers and entries consistent

#### INV-R-601 Header data is authoritative for entries
At the end of every bundle validation (except one of type Maintenance) and again before submission, each entry must carry the header's warehouse, posting instant, voucher type, voucher number, voucher line, direction and item. A value is written only when the entry's value is empty or different ([E-STK-SERIAL-198](/kb/rules/e-stk-serial-2/#e-stk-serial-198)). During validation, and when the warehouse is changed on the header, every entry with another warehouse must take the header warehouse; this step alone persists nothing ([E-STK-SERIAL-177](/kb/rules/e-stk-serial-2/#e-stk-serial-177)).

#### INV-R-602 Direction decides the sign
For an Outward bundle a positive entry quantity must be negated, for an Inward bundle a negative one must be negated; other combinations are kept. The entry is marked outward only for Outward ([E-STK-SERIAL-176](/kb/rules/e-stk-serial-2/#e-stk-serial-176)). This completes INV-R-102.

#### INV-R-603 Header totals
Total quantity, total amount and average rate must start at zero. Each entry's value difference is its quantity times its incoming rate (a missing rate is zero); quantities and values are summed signed and unrounded. Average rate = total amount / total quantity, and stays zero when total quantity is zero. Recalculating the header persists only the three header figures, not the entry values, and does not change the modification time ([E-STK-SERIAL-178](/kb/rules/e-stk-serial-2/#e-stk-serial-178)).

#### INV-R-604 Amendment starts clean
A bundle created as an amendment of another must have its cancelled and rejected markers reset and its voucher line reference removed ([E-STK-SERIAL-129](/kb/rules/e-stk-serial-2/#e-stk-serial-129)).

#### INV-R-605 Attaching a draft bundle to its voucher line
After the draft ownership check of INV-R-103, the system must ([E-STK-SERIAL-160](/kb/rules/e-stk-serial-2/#e-stk-serial-160)):
1. Clear the cancelled marker and set voucher type, number and line where missing or different (for a packed row the parent line).
2. When both a posting date and a posting time are supplied, set the posting instant (the source treats a zero time-span value as not supplied and keeps the old instant).
3. On a return of Delivery Note, Purchase Receipt, Sales Invoice or Purchase Invoice, record the original line reference on the header only; other return types get none.
4. Write the changes to the header and all entries without changing entry modification times.

It must then save the normalised total quantity; refresh rates only for a draft Inward bundle; resize draft entries only for a new return; save quantity and amount totals; and compare the total with the voucher line quantity, whatever the voucher status ([E-STK-SERIAL-161](/kb/rules/e-stk-serial-2/#e-stk-serial-161)). Draft Outward bundles are not repriced by this step ([E-STK-SERIAL-161](/kb/rules/e-stk-serial-2/#e-stk-serial-161)). This adds to INV-R-418.

#### INV-R-606 Which voucher quantity each link must match
For every voucher line the three links must be checked independently when populated: the ordinary link against the quantity, the current-stock link against the current quantity, and the rejected link against the rejected quantity. No caller option may skip these checks ([E-STK-SERIAL-318](/kb/rules/e-stk-serial-3/#e-stk-serial-318)).

### 4.101 Tracking processing with each ledger movement

#### INV-R-607 Order of tracking processing
When a ledger entry is submitted the system must check the stock freeze date first. Tracking is then skipped for an adjustment entry without a bundle (and in the source for a test override), and the tracking processor is skipped for landed cost submissions, which still run the final bundle check ([E-STK-SERIAL-060](/kb/rules/e-stk-serial-1/#e-stk-serial-060)). Otherwise serial tracking is processed first, also for items tracked by both; batch processing applies only to items without serial tracking. A cancelled entry removes the links before the remaining effects ([E-STK-SERIAL-060](/kb/rules/e-stk-serial-1/#e-stk-serial-060)).

#### INV-R-608 Which movements are transfers or transit
A live movement must be treated as a transfer only for stock entry purposes Material Transfer, Send to Subcontractor and Material Transfer for Manufacture. A live delivery note or sales invoice movement takes its transit source from the newest uncancelled negative movement with a bundle of the same voucher number, line and item; other types and cancellations have none ([E-STK-SERIAL-062](/kb/rules/e-stk-serial-1/#e-stk-serial-062)).

#### INV-R-609 Copying the bundle to the receiving leg
On a positive movement the system must use the transit source first (updating the voucher line too, unless packed); otherwise it validates the item's prerequisites and, for a positive material transfer, copies the bundle of the stock entry line, doing nothing when that line has none ([E-STK-SERIAL-063](/kb/rules/e-stk-serial-1/#e-stk-serial-063)).
- The copy is a draft with the same company, the destination warehouse and the new voucher identity; the line reference is cleared when the voucher type changes; rows are renumbered from 1; quantities and values are positive for Inward and negative for Outward ([E-STK-SERIAL-063](/kb/rules/e-stk-serial-1/#e-stk-serial-063)).
- Rates and totals are recalculated, the copy is submitted without permission and validation checks, later movements are checked (INV-R-105) and the new link is written to the ledger ([E-STK-SERIAL-063](/kb/rules/e-stk-serial-1/#e-stk-serial-063)).
- The receiving leg of a material transfer can be refused for a missing number series; the sales transit copy returns before that check ([E-STK-SERIAL-063](/kb/rules/e-stk-serial-1/#e-stk-serial-063)).
- When no source exists the movement stays without a bundle and is refused for a tracked item ([E-STK-SERIAL-063](/kb/rules/e-stk-serial-1/#e-stk-serial-063), [E-STK-SERIAL-300](/kb/rules/e-stk-serial-3/#e-stk-serial-300)).

#### INV-R-610 Valuation rate of an automated outward transfer
For a non-rejected negative material-transfer movement with an automatic bundle the line's basic rate must be the bundle average, and its valuation rate = basic rate + (additional cost + landed cost) / transfer quantity; the additional cost is zero without a stock entry line ([E-STK-SERIAL-070](/kb/rules/e-stk-serial-1/#e-stk-serial-070)). The divisor is unguarded in the source.

#### INV-R-611 Which line and link receive an automatic bundle
The voucher line table must be the voucher's item table, except: the supplied-item table for a dependent subcontracting receipt movement, the stock entry line table, the capitalization stock item table and the repair consumed item table ([E-STK-SERIAL-072](/kb/rules/e-stk-serial-1/#e-stk-serial-072)). A delivery note or sales invoice movement is packed only when its item differs from the line item and the line item is not a stock item. A movement is rejected only on purchase receipt, purchase invoice and subcontracting receipt, when its warehouse equals the line's rejected warehouse ([E-STK-SERIAL-072](/kb/rules/e-stk-serial-1/#e-stk-serial-072)).
- The ledger entry is marked as auto-bundled and linked. A rejected movement writes only the rejected link (no serial text, batch or rate); else a packed movement writes to an unlinked packed row of that parent line and item; else the ordinary link is written. Rejection takes priority over packing ([E-STK-SERIAL-069](/kb/rules/e-stk-serial-1/#e-stk-serial-069)).

#### INV-R-612 Draft bundles are submitted with the movement
A draft bundle linked to a live movement must be aligned to the movement's voucher line when that differs, checked against the actual quantity and submitted without separate voucher validation ([E-STK-SERIAL-076](/kb/rules/e-stk-serial-1/#e-stk-serial-076)). If any entry is still a draft afterwards, a movement that is not cancelled must be refused ([E-STK-SERIAL-076](/kb/rules/e-stk-serial-1/#e-stk-serial-076)). This applies only when the movement carries a bundle, serial or batch reference.

#### INV-R-613 Direction must match the movement
A positive movement requires an Inward bundle and a negative one an Outward bundle; a zero movement is not checked. Refusal names bundle, direction, quantity, item and voucher and states the direction expected ([E-STK-SERIAL-066](/kb/rules/e-stk-serial-1/#e-stk-serial-066)). See also INV-R-313.

#### INV-R-614 Batches held by other draft lines of the same voucher
When picking for a negative (or zero) movement, the system must subtract the batch quantities already held by draft Outward bundles of the same item linked on the ordinary and packed lines of the voucher, summed signed per batch and header warehouse. Serials in those drafts are not read by this step. Positive movements exclude nothing ([E-STK-SERIAL-065](/kb/rules/e-stk-serial-1/#e-stk-serial-065)). This adds to INV-R-416.

### 4.102 Checks on bundle and line content

#### INV-R-615 Failed batch lookup on serials
When a batch lookup for supplied serials fails, the system must refuse and say why: that the first serial belongs to another item, else that no batch was found, listing every serial without one ([E-STK-SERIAL-026](/kb/rules/e-stk-serial-1/#e-stk-serial-026)).

#### INV-R-616 Outward coverage must reach demand
After a newly made Outward bundle is saved or submitted, when both the requested quantity and the bundle total are non-zero, their absolute values rounded at total-quantity precision must be compared; demand above the bundle total refuses the action (rolling back the stored bundle) and states required and available quantity for item and warehouse. A surplus passes ([E-STK-SERIAL-108](/kb/rules/e-stk-serial-1/#e-stk-serial-108)). An empty selection does not reach this check, and re-picking an existing bundle does not run it ([E-STK-SERIAL-108](/kb/rules/e-stk-serial-1/#e-stk-serial-108)); see Do not copy.

#### INV-R-617 Draft outward serials must be in the warehouse
Outside submission, for a serialised Outward bundle with a named voucher other than a stock reconciliation, any listed serial whose master shows another warehouse must cause refusal, listing the serials as unavailable, issued or elsewhere. Status is not tested, and a serial with no master record is not reported ([E-STK-SERIAL-126](/kb/rules/e-stk-serial-2/#e-stk-serial-126)).

#### INV-R-618 Submitted bundle must point at an existing line
On a submitted Inward or Outward bundle with a voucher line reference, the system must require: for a point-of-sale invoice an existing invoice line; for other vouchers a ledger entry with that line reference, or for delivery note and sales invoice an existing packed row. Installation note, job card, maintenance schedule and pick list are exempt ([E-STK-SERIAL-127](/kb/rules/e-stk-serial-2/#e-stk-serial-127)). See Do not copy for how wide the ledger match is.

#### INV-R-619 Direct serial and batch text on lines
For item lines, and packed lines whose parent line and item match a current line, typed serials given together with a batch must belong to that batch whenever the serial has a warehouse; refusal names row, serial and batch. A serial without master or warehouse passes. Typed serial text must then be normalised to one serial per line on item and packed lines ([E-STK-SERIAL-315](/kb/rules/e-stk-serial-3/#e-stk-serial-315)). See INV-R-411.

#### INV-R-620 Blank batch links are filled from the serial master
For an item tracked by both, entries with a serial but no batch must take the batch recorded on the serial; existing batch values are kept and a missing match leaves the entry without batch ([E-STK-SERIAL-130](/kb/rules/e-stk-serial-2/#e-stk-serial-130)).

### 4.103 Creating, copying and re-picking bundles

#### INV-R-621 Inputs and defaults of bundle creation
Automatic bundle creation must take the caller's arguments, then overwrite the item's tracking flags, name, group, series, batch-creation flag and description from the item master (the item is required) ([E-STK-SERIAL-101](/kb/rules/e-stk-serial-1/#e-stk-serial-101)).
- Posting instant: as given; else date plus time when both are present; else now. The source treats a zero time-span value as absent, so the current instant then replaces the posting date ([E-STK-SERIAL-102](/kb/rules/e-stk-serial-1/#e-stk-serial-102)).
- Movement quantity: as given; else the quantity; else the total quantity (empty or zero counts as absent) ([E-STK-SERIAL-102](/kb/rules/e-stk-serial-1/#e-stk-serial-102)).
- "Use direct serial and batch fields" is set to off only when the caller did not supply it; a supplied value is kept ([E-STK-SERIAL-102](/kb/rules/e-stk-serial-1/#e-stk-serial-102)).

#### INV-R-622 Filters for automatic outward picking
Picking must pass item, warehouse, company, the absolute requested quantity (zero when none), the picking order of the stock setting and the posting instant as the expiry reference; exclusions of serials and already-held batches are passed only when present (for a point-of-sale invoice with held batches the invoice itself is also ignored). Reserved stock of the voucher line is requested only for delivery note, sales invoice and point-of-sale invoice ([E-STK-SERIAL-109](/kb/rules/e-stk-serial-1/#e-stk-serial-109)).

#### INV-R-623 What is picked when identifiers are missing
| Item tracking and input | Selection | Rules |
| --- | --- | --- |
| Serial and batch, exactly one batch, no serials | Serials of that batch; an expired batch is admitted only for a stock entry | ([E-STK-SERIAL-110](/kb/rules/e-stk-serial-1/#e-stk-serial-110)) |
| Serial, no serials (otherwise) | Serials from stock; for dual-tracked items on delivery note, sales invoice and point-of-sale invoice expired batches are excluded | ([E-STK-SERIAL-110](/kb/rules/e-stk-serial-1/#e-stk-serial-110)) |
| Batch only, no batches | Available batches and quantities as of the posting instant, when one is set | ([E-STK-SERIAL-110](/kb/rules/e-stk-serial-1/#e-stk-serial-110)) |
| Untracked, or identifiers already supplied | Left unchanged | ([E-STK-SERIAL-110](/kb/rules/e-stk-serial-1/#e-stk-serial-110)) |

A dual-tracked item with several supplied batches is picked without restriction to them (see Do not copy). When no serial is found but batches were supplied, entries are built from the batches without serials ([E-STK-SERIAL-110](/kb/rules/e-stk-serial-1/#e-stk-serial-110)).
- On the filtered serial query a requested quantity of zero, or one that truncates to zero, sets no limit ([E-STK-SERIAL-110](/kb/rules/e-stk-serial-1/#e-stk-serial-110)).

#### INV-R-624 Re-picking an existing bundle
To re-pick, the system must take the direction from the caller, clear the entries, apply supplied selections, run outward picking and rebuild. When nothing results nothing is saved and the stored entries remain. The shortage check of INV-R-616 is not run ([E-STK-SERIAL-107](/kb/rules/e-stk-serial-1/#e-stk-serial-107)). A stock entry does this for an outward row whose bundle total differs in magnitude from the row transfer quantity; picking then runs as of now, without sales reservation restrictions ([E-STK-SERIAL-107](/kb/rules/e-stk-serial-1/#e-stk-serial-107)).

#### INV-R-625 Preparing identifiers for an inward bundle
When the caller supplies batches for a batch item or serials for a serial item, the system must keep the selection and create nothing by this step, except missing serial records when direct fields are used. Otherwise it clears the batch, creates a batch for a batch item and generates serials for a serial item. Without serial tracking the batch (or none) is mapped to the absolute requested quantity; an untracked item gets one entry without identifiers ([E-STK-SERIAL-111](/kb/rules/e-stk-serial-1/#e-stk-serial-111)).

#### INV-R-626 Serial records for typed numbers
Inward, with a supplied selection and direct fields on, each typed serial without a record must be created: number as identity, bundle warehouse, company, item with name and description, status Active, and as batch the first batch of the selection. Existing records are left unchanged whatever their status or warehouse ([E-STK-SERIAL-112](/kb/rules/e-stk-serial-1/#e-stk-serial-112)). The source inserts in bulk without normal validation and without source document or date (see Do not copy).

#### INV-R-627 One entry per serial or batch
Serials take precedence over batches. Each serial gives one entry of +1 (Outward -1) carrying the serial's recorded batch for batch items, else the common batch. Without serials each batch gives one entry of its quantity rounded at entry precision, negated for Outward. A rate map per serial or batch supplies the rates when non-empty, else the common rate; a key missing from a non-empty map leaves the rate empty ([E-STK-SERIAL-114](/kb/rules/e-stk-serial-1/#e-stk-serial-114)).

#### INV-R-628 Batch of an incoming bundle
For rejected stock the system must reuse the batch of a submitted, live, accepted bundle of the same voucher and line when there is one. Otherwise, for a batch item only, it creates a batch for the item with the source document and a manufacture date equal to the posting date (from the posting instant when no date), ignoring the user's permissions ([E-STK-SERIAL-115](/kb/rules/e-stk-serial-1/#e-stk-serial-115)). Naming and expiry follow INV-R-086 and INV-R-087.

#### INV-R-629 Serials for one incoming batch
Only on an Inward bundle of a dual-tracked item with no serials and exactly one batch, the system must generate serials into that batch (INV-R-100). Their number is the whole part of the absolute movement quantity, not the batch map quantity. With serials present, no batch or several batches nothing is generated ([E-STK-SERIAL-106](/kb/rules/e-stk-serial-1/#e-stk-serial-106)).

#### INV-R-630 Copying a bundle for reuse
A copy of a bundle must be a draft with new identity and ownership, the caller's warehouse, direction, posting instant and return reference, and a blank voucher number; excluded serials are removed; entry quantities are unchanged until saving validates them. Voucher type and line of the source stay on the copy ([E-STK-SERIAL-103](/kb/rules/e-stk-serial-1/#e-stk-serial-103)). The source copies for: a purchase receipt line only when the bundle has several batches and no serials; a pick-list row without bundle and without direct fields (delivered quantities removed before saving); a stock reconciliation unless the line already has a current bundle and an unchanged selection; sample retention rows with a sample quantity and a bundle ([E-STK-SERIAL-103](/kb/rules/e-stk-serial-1/#e-stk-serial-103)). This adds to INV-R-420.

### 4.104 Availability: serials and batches at a point in time

#### INV-R-631 Is a serial in stock at an instant
A serial is in stock at an instant only when its count over uncancelled movements up to that instant is above zero: +1 for each appearance on a positive movement and -1 on any other, using the bundle of the movement, else its serial text. Counts may be negative on the way, so an outward row sorted before its inward row still cancels it. Excluded serials are removed ([E-STK-SERIAL-243](/kb/rules/e-stk-serial-3/#e-stk-serial-243)).
- Movements are read in posting then creation order, filtered by item and warehouse (single or list) through the cutoff inclusive; at the cutoff only earlier-created entries count when a creation is supplied. A named voucher line is excluded, else a named voucher ([E-STK-SERIAL-266](/kb/rules/e-stk-serial-3/#e-stk-serial-266)).
- Bundle serials are read from submitted entries of the referenced bundles, narrowed to the requested list only in checking mode ([E-STK-SERIAL-244](/kb/rules/e-stk-serial-3/#e-stk-serial-244)).
- Typed serial text is matched as complete lines only; long requested lists are searched in groups (bounded at 10000 bytes of pattern) where any group may match ([E-STK-SERIAL-267](/kb/rules/e-stk-serial-3/#e-stk-serial-267)). Text separated by commas or padded with spaces does not match this default search; a design that stores entries as rows removes the problem.

#### INV-R-632 Which names the serial lookup may return
After reservations (INV-R-637) the lookup must ([E-STK-SERIAL-238](/kb/rules/e-stk-serial-2/#e-stk-serial-238)):
1. Exclude serials held by unconsolidated point-of-sale invoices (not for stock-level requests) and the caller's ignored serials.
2. Return nothing when a batch filter leaves no eligible batch.
3. With a posting instant, a non-zero whole quantity and no serial filter, use the paged historical selection (INV-R-633).
4. Any other request with a posting instant is limited to serials in stock at that time minus exclusions, and returns nothing when there are none.
5. Without an instant, a checking request with a serial list is limited to the list minus exclusions (nothing when none remain); else exclusions are the only name filter (a supplied list is then ignored, see Do not copy), and only without exclusions does the list restrict.

#### INV-R-633 Historical selection order
The historical selection must return, in picking order, at most the requested whole number of serials that were in stock at the posting instant and also pass the current record filters (warehouse unless ignored, batch). A serial that was there then but has left the warehouse since is not offered unless warehouse is ignored; fewer are returned when stock is short ([E-STK-SERIAL-239](/kb/rules/e-stk-serial-2/#e-stk-serial-239)). The source pages through records (first page max(quantity, 500), then doubling) and locks every record it scans ([E-STK-SERIAL-241](/kb/rules/e-stk-serial-3/#e-stk-serial-241)); the result, not the paging, is the requirement.

#### INV-R-634 Batch eligibility for serial selection
When a batch filter is supplied and expired batches are not explicitly included, only batches with no expiry or expiry on or after the reference date must remain; the reference date is the expiry reference, else the posting date, else today. None left means no serials. Without a batch filter no expiry test is made here, and disabled batches are not tested ([E-STK-SERIAL-240](/kb/rules/e-stk-serial-2/#e-stk-serial-240)).

#### INV-R-635 Serial candidates offered to a user
The serial choice for a form must require warehouse selection rights (no separate item check) and may filter batches and use the posting date as expiry threshold; for a point-of-sale invoice reserved serials are excluded; names are returned sorted ([E-STK-SERIAL-039](/kb/rules/e-stk-serial-1/#e-stk-serial-039)). Candidates come from the current master records of the exact item and warehouse in creation order, limited to the quantity (one when empty), leaving out supplied names, with a missing batch expiry treated as never expiring; no historical stock test, lock or reservation check is applied, so the choice must be validated again at posting ([E-STK-SERIAL-041](/kb/rules/e-stk-serial-1/#e-stk-serial-041)).

#### INV-R-636 Batches ordered by expiry
The batch-by-expiry enquiry must require batch selection rights and a warehouse the user may see, and return all stocked batch rows of the item in that warehouse with their expiry, earliest first, undated last, ties in original order ([E-STK-SERIAL-022](/kb/rules/e-stk-serial-1/#e-stk-serial-022)).

#### INV-R-637 Recognising a voucher's own reservations
A voucher must be mapped to the references that own reservations only when its type is mapped, its number given and the record not cancelled ([E-STK-SERIAL-245](/kb/rules/e-stk-serial-3/#e-stk-serial-245)):

| Voucher | References | Rules |
| --- | --- | --- |
| Delivery note, sales invoice | Sales order line of the voucher line, plus packed-item rows of the same item under it | ([E-STK-SERIAL-245](/kb/rules/e-stk-serial-3/#e-stk-serial-245)) |
| Stock entry | Work order and subcontracting inward order | ([E-STK-SERIAL-245](/kb/rules/e-stk-serial-3/#e-stk-serial-245)) |
| Work order | Production plan and subcontracting inward order | ([E-STK-SERIAL-245](/kb/rules/e-stk-serial-3/#e-stk-serial-245)) |
| Pick list | Work order | ([E-STK-SERIAL-245](/kb/rules/e-stk-serial-3/#e-stk-serial-245)) |


#### INV-R-638 Outstanding and blocking serial reservations
Outstanding reserved serials of an item are those on submitted, not Closed serial-and-batch reservations where delivered is below reserved and the serial's entry is not fully delivered, optionally by warehouse, excluding ignored reservations ([E-STK-SERIAL-249](/kb/rules/e-stk-serial-3/#e-stk-serial-249)). When one serial must be explained, the system must name a submitted reservation for item, warehouse and serial that is not Delivered, Cancelled or Closed and whose serial quantity differs from its delivery, with its owning voucher ([E-STK-SERIAL-250](/kb/rules/e-stk-serial-3/#e-stk-serial-250)).

#### INV-R-639 Holds of unconsolidated point-of-sale sales
Serials on submitted, unconsolidated, non-return point-of-sale invoices of the item must be held, across warehouses and companies, from both bundles and typed text (ignored invoices left out), less serials returned against the same invoice lines; a serial with a positive remaining count stays held ([E-STK-SERIAL-246](/kb/rules/e-stk-serial-3/#e-stk-serial-246)).
- When none of the selected invoice rows has a bundle, the source stops before reading typed text, so those rows hold nothing ([E-STK-SERIAL-246](/kb/rules/e-stk-serial-3/#e-stk-serial-246)).
- Returns counted are submitted return invoices against the invoice, linked to the line (an ignored line left out), using their bundle serials and typed text only when a row has no bundle ([E-STK-SERIAL-247](/kb/rules/e-stk-serial-3/#e-stk-serial-247)).
- A direct enquiry used by the sales screen reads only typed serial text on submitted rows of the item and warehouse, subtracts returns occurrence by occurrence, ignores consolidation state, and requires invoice read and warehouse selection rights ([E-STK-SERIAL-040](/kb/rules/e-stk-serial-1/#e-stk-serial-040)). This disagrees with the rule above; see Do not copy.

#### INV-R-640 Holds of open pick lists
On a pick-list request, available batch quantity must be adjusted by the signed quantities of uncancelled Outward pick-list bundles (draft ones included) of lists not Completed, per batch and warehouse, optionally by company, item and warehouse; zero totals are omitted ([E-STK-SERIAL-262](/kb/rules/e-stk-serial-3/#e-stk-serial-262)). The list being edited is not excluded in the source, and no caller was found that asks for this (see Open questions).

#### INV-R-641 Internal batch quantity figure
The internal batch quantity read must take the caller's options, always order by the stock picking setting, build the posting instant from date and time only when no instant is given, and for one batch and warehouse return the sum of matching rows (zero when none), net of point-of-sale and reservation holds unless the caller opts out; a zero or negative balance is zero unless negatives are asked for. Without both it returns the rows themselves, across all applicable warehouses, without user restriction ([E-STK-SERIAL-253](/kb/rules/e-stk-serial-3/#e-stk-serial-253)).

#### INV-R-642 Picking against a sales order's reservations
When picking for a sales order that has reservations with undelivered quantity, the lookup must be restricted to the reserved batch and warehouse pairs, reading bundle and direct balances; without such reservations the caller's filters stay ([E-STK-SERIAL-254](/kb/rules/e-stk-serial-3/#e-stk-serial-254)). The source filters batches and warehouses as two independent lists (see Do not copy).
- After the stock, point-of-sale and reservation reads of this path the batch and warehouse filters are emptied, so a warehouse the caller passed is not applied to the later pick-list read or future-balance check ([E-STK-SERIAL-254](/kb/rules/e-stk-serial-3/#e-stk-serial-254)).

#### INV-R-643 Warehouse visibility and request routing
A selection request must be routed to the reservation-specific lookup when it carries a subcontracting inward line, else to serial availability (serial tracking first) or batch selection; an untracked item returns nothing ([E-STK-SERIAL-233](/kb/rules/e-stk-serial-2/#e-stk-serial-233)). A user restricted to some warehouses must get only rows of visible warehouses, and nothing when none is visible. For ordinary serial requests the quantity is kept in the query and rows filtered afterwards; for other requests all visible rows are read first and the quantity is then allocated over them; a zero quantity returns all rows ([E-STK-SERIAL-234](/kb/rules/e-stk-serial-2/#e-stk-serial-234)). Availability asked across warehouses is summed per batch ([E-STK-SERIAL-235](/kb/rules/e-stk-serial-2/#e-stk-serial-235)).

#### INV-R-644 Grouping automatic batch selections
Selections for one request must be collected per batch, or per batch and warehouse when asked, in first-seen order, summing quantities; a supplied posting date (with time) replaces the instant ([E-STK-SERIAL-029](/kb/rules/e-stk-serial-1/#e-stk-serial-029)).

### 4.105 Bundle valuation

#### INV-R-645 Choosing the pricing path
Pricing must apply only to Inward and Outward bundles, not on installation note, job card, maintenance schedule or pick list. A return marker with an original on the supplied document, or stored on a named delivery note, sales invoice, purchase invoice, purchase receipt, point-of-sale invoice or subcontracting receipt, selects return pricing; otherwise Outward uses issue pricing and Inward receipt pricing. A draft stock entry bundle that already names a voucher is not priced during validation ([E-STK-SERIAL-136](/kb/rules/e-stk-serial-2/#e-stk-serial-136)). Return pricing performs no negative batch check ([E-STK-SERIAL-136](/kb/rules/e-stk-serial-2/#e-stk-serial-136)). This completes INV-R-320.

#### INV-R-646 Input of issue pricing
Issue pricing must take posting instant, item, warehouse, company, bundle, serials, entries by batch, voucher type and line and the bundle creation time (voucher number only when submitted). Entries are normalised first (INV-R-102) and the total quantity is persisted even when rates are not; that total, negative for an issue, is the movement quantity ([E-STK-SERIAL-151](/kb/rules/e-stk-serial-2/#e-stk-serial-151)). A batch listed on several entries is represented by the last one only (see Do not copy).

#### INV-R-647 Outward serial and batch rates
A serialised item with per-serial valuation off must be skipped entirely. Otherwise serialised items take each serial's absolute incoming rate (zero when none) and others the batch valuation; row value = quantity x rate; rows are persisted only when saving is requested ([E-STK-SERIAL-152](/kb/rules/e-stk-serial-2/#e-stk-serial-152)).

#### INV-R-648 Movement rate of serials
The incoming rate of a serial movement must be the absolute value of value change divided by movement quantity; a zero-quantity reconciliation gives zero; a serial without a found rate gives zero ([E-STK-SERIAL-089](/kb/rules/e-stk-serial-1/#e-stk-serial-089)). Other zero quantities are unguarded in the source.

#### INV-R-649 Quantities and groups for batch valuation
Batch quantities are the supplied ones, else the signed sums of bundle entry quantities per batch ([E-STK-SERIAL-090](/kb/rules/e-stk-serial-1/#e-stk-serial-090), [E-STK-SERIAL-339](/kb/rules/e-stk-serial-3/#e-stk-serial-339)); where magnitudes are needed the absolute value of each signed sum is used, zero for an unknown batch ([E-STK-SERIAL-030](/kb/rules/e-stk-serial-1/#e-stk-serial-030)). Batches are then partitioned: an explicit individually valued list on the movement wins and the rest are pooled; else Moving Average with the pooled-valuation setting pools all; else batches flagged for individual valuation are separate and the rest pooled ([E-STK-SERIAL-091](/kb/rules/e-stk-serial-1/#e-stk-serial-091)).

#### INV-R-650 Earlier direct-batch history
When there are individually valued batches with legacy direct history, the system must add, for a movement that is not positive, the summed value change and quantity of uncancelled direct-batch rows of item and warehouse per batch, to the batch balances ([E-STK-SERIAL-047](/kb/rules/e-stk-serial-1/#e-stk-serial-047), [E-STK-SERIAL-048](/kb/rules/e-stk-serial-1/#e-stk-serial-048)). The current row is excluded, a protected closing date is an inclusive lower bound, rows at the same posting instant count only when created earlier (without a creation time: before the instant plus one millisecond), and no posting instant means no upper bound ([E-STK-SERIAL-047](/kb/rules/e-stk-serial-1/#e-stk-serial-047)). See INV-R-317.

#### INV-R-651 Previous warehouse state and queue
Unless the caller supplies the previous state (a replay does, and it is used as given even when empty), the system must lock the latest uncancelled movement of item and warehouse before the instant (ties by earlier creation; without creation before the instant plus one millisecond), excluding the current row and bundle, whatever its batch; copy its queue (empty when unreadable) and then merge direct and bundle balances ([E-STK-SERIAL-050](/kb/rules/e-stk-serial-1/#e-stk-serial-050)).

#### INV-R-652 Time boundary for ties among bundles
Earlier entries must include all earlier posting instants and equal instants only when the other parent has a live movement created strictly earlier than the current one. When no current creation can be resolved, entries strictly before the posting instant plus one millisecond are included ([E-STK-SERIAL-052](/kb/rules/e-stk-serial-1/#e-stk-serial-052)). The current creation is the movement's (looked up by bundle when needed); later-created siblings never qualify ([E-STK-SERIAL-052](/kb/rules/e-stk-serial-1/#e-stk-serial-052), [E-STK-SERIAL-087](/kb/rules/e-stk-serial-1/#e-stk-serial-087)). When the bundle itself asks for valuation, the source compares against the bundle's creation time, not the movement's ([E-STK-SERIAL-052](/kb/rules/e-stk-serial-1/#e-stk-serial-052); see Do not copy).

#### INV-R-653 Opening units and movements for a negative-balance check
To test later balances of batches, the system must take as opening units, per batch, the sum of submitted bundle entries and direct-batch rows strictly before the posting instant (empty without an instant) ([E-STK-SERIAL-205](/kb/rules/e-stk-serial-2/#e-stk-serial-205)); then direct movements of the same item and warehouse from submitted live rows without bundle ([E-STK-SERIAL-206](/kb/rules/e-stk-serial-2/#e-stk-serial-206)) and submitted live Inward or Outward bundle entries of the requested batches, pick lists excluded, from the instant inclusive ([E-STK-SERIAL-207](/kb/rules/e-stk-serial-2/#e-stk-serial-207)). Order must follow the ledger row's creation time where a live row exists, else the entry's ([E-STK-SERIAL-208](/kb/rules/e-stk-serial-2/#e-stk-serial-208)). Reads are locking by default ([E-STK-SERIAL-206](/kb/rules/e-stk-serial-2/#e-stk-serial-206), [E-STK-SERIAL-207](/kb/rules/e-stk-serial-2/#e-stk-serial-207)). These feed INV-R-091.

#### INV-R-654 Queue pricing of pooled batches on issue
For an item without serials under FIFO or LIFO, an entry of a pooled batch must be priced through the layer queue when that queue is non-empty: a negative quantity removes its magnitude and rate = absolute change of layer value / absolute quantity; a non-negative quantity appends a layer at the batch's absolute average rate. The queue is stored on the entry and carried forward. All other entries, and entries after the queue empties, take the batch average and store no queue ([E-STK-SERIAL-153](/kb/rules/e-stk-serial-2/#e-stk-serial-153)).
Layer removal ([E-STK-SERIAL-140](/kb/rules/e-stk-serial-2/#e-stk-serial-140)): FIFO takes the oldest and LIFO the newest layer; a purchase return (and for FIFO any removal with a positive outgoing rate) takes the first layer matching the outgoing rate after commercial rounding to 9 places, else the normal one. An empty queue is seeded with a zero layer. Whole layers are consumed while demand covers them, then one is reduced; uncovered demand leaves a negative layer at the outgoing rate, or the last consumed rate when that is zero. Remainders below 10 to the power -7 are zero ([E-STK-SERIAL-140](/kb/rules/e-stk-serial-2/#e-stk-serial-140)). See INV-R-064.

#### INV-R-655 Batch movement rate
The incoming rate of a batch movement must be the absolute value of value change / movement quantity; a missing or zero movement quantity is replaced by the unrounded sum of the available batch quantities, and if still zero the rate is zero ([E-STK-SERIAL-099](/kb/rules/e-stk-serial-1/#e-stk-serial-099), [E-STK-SERIAL-340](/kb/rules/e-stk-serial-3/#e-stk-serial-340)). That available-quantity map is filled only when the movement is not positive ([E-STK-SERIAL-340](/kb/rules/e-stk-serial-3/#e-stk-serial-340)).

#### INV-R-656 Writing pooled batch prices
Pooled batch pricing must write value change = rate x signed quantity and the absolute rate to the named entry, while the rate is being computed and whether or not saving was requested; direct legacy rows and unnamed allocations are not written ([E-STK-SERIAL-057](/kb/rules/e-stk-serial-1/#e-stk-serial-057)). Rows are keyed by batch, so a batch on several entries is written once (see Do not copy). See INV-R-318.

#### INV-R-657 Bulk persistence of rates
Rate changes must persist rate, value change and layer queue together for each named entry, with one timestamp and user; an entry without a queue stores an empty one. The source writes these in bulk by entry name ([E-STK-SERIAL-159](/kb/rules/e-stk-serial-2/#e-stk-serial-159)).
Architecture-neutral requirement: rate, value and queue of an entry must change atomically ([E-STK-SERIAL-159](/kb/rules/e-stk-serial-2/#e-stk-serial-159)).

#### INV-R-658 Rebuilding bundle amounts on replay
For a negative movement on replay, serial valuation applies when any serial is present, else batch valuation with the previous state; serials take the absolute resolved rate (zero if none), batches the queue or average of INV-R-654. Totals accumulate over all entries, also those whose write is skipped (rate equal at currency precision and no queue). Average = total amount / total quantity, zero for zero quantity. Modification times are kept; with no entries totals and rate are zero and nothing is written ([E-STK-SERIAL-305](/kb/rules/e-stk-serial-3/#e-stk-serial-305)).

#### INV-R-659 Base rate of an inward entry
The base rate of a receipt entry starts from the voucher line: valuation rate; incoming rate for sales invoice, delivery note and quotation; rate for point-of-sale invoice; zero without a line. A subcontracting receipt bundle without line reference is not priced; with one, its line table is the supplied-item table when the line is there, else the receipt item table. For any voucher type an empty or zero rate is then read from that line record. A sales delivery or invoice rate still null is read from the packed row (by parent line and item, then by row name), which marks the line as packed. A table lookup needs both a line reference and a voucher number ([E-STK-SERIAL-155](/kb/rules/e-stk-serial-2/#e-stk-serial-155)). This feeds INV-R-326; see Do not copy for the zero overwrite.

#### INV-R-660 Transfer value on the receiving side
For a positive movement flagged for rate recalculation on a stock entry, or on a delivery note or sales invoice whose line item and target warehouse match the movement, the incoming value must be the magnitude of the live negative movement of the same voucher line and item, plus the line's additional cost for a stock entry only; incoming rate = that value / quantity. Without an outward value the bundle amount is kept ([E-STK-SERIAL-306](/kb/rules/e-stk-serial-3/#e-stk-serial-306)). See INV-R-068.

#### INV-R-661 Posting the bundle value to the ledger
For a movement valued by bundle ([E-STK-SERIAL-308](/kb/rules/e-stk-serial-3/#e-stk-serial-308)):
1. Stock value = previous + movement value; magnitudes below 10 to the power -7 become zero.
2. Quantity = previous + the ledger movement at float precision (2 on replay when unset), even when the recomputed bundle quantity differs.
3. Rate = value / quantity when the rounded quantity is non-zero, else unchanged.
4. Round value at currency precision; zero when the rounded quantity is zero.
5. Value difference = new value - previous value; an adjustment entry whose difference rounds to zero takes the rounded gap between stock value and accumulated differences.
6. Clear the incoming rate on negative movements and write only to a row still live.

Effects: positive difference adds warehouse stock value, negative removes it, in company currency ([E-STK-SERIAL-308](/kb/rules/e-stk-serial-3/#e-stk-serial-308)). Cancellation is INV-R-664.

#### INV-R-662 Fallback warehouse price
When a serial or legacy path needs a fallback for a non-rejected line that does not allow zero rate, it must use the latest non-negative rate of item and warehouse through the posting instant (ties only for earlier creation), excluding this voucher, a zero included; else the item's valuation rate, then standard rate, then buying price per stock unit in company currency. Refuse, asking for a receipt, item price or explicit zero allowance, only when nothing is found under perpetual inventory with errors requested and zero not allowed; otherwise no rate results ([E-STK-SERIAL-301](/kb/rules/e-stk-serial-3/#e-stk-serial-301)). See INV-R-067.
The buying price is one buying price of item and currency (zero without one) divided by the unit factor: 1 for the same unit; else the item's or a same-unit template's conversion (item first); else a positive direct unit conversion, its reciprocal reverse, or two same-category conversions with a common source then common target, ordered by record name, inverse and paired results rounded at conversion precision; a falsy factor is 1 ([E-STK-SERIAL-302](/kb/rules/e-stk-serial-3/#e-stk-serial-302)). No date, supplier or list condition selects the price (see Do not copy).

#### INV-R-663 Company used for batch valuation
The company for batch valuation must be the supplied one, else the company of the source document when both source type and name exist and that type has a company, else the user's first default company, else the global default company ([E-STK-SERIAL-016](/kb/rules/e-stk-serial-1/#e-stk-serial-016)).

### 4.106 Cancellation

#### INV-R-664 Reversing a voucher's movements
When a set of movements is marked cancelled (first row decides), the system must validate the cancellation and mark the original rows, negate each quantity, and when the rate needed for the new sign is missing take it from the newest movement of the same item, voucher and line (absolute value change / absolute quantity, zero if none), clearing the opposite rate. Zero movements are skipped except for reconciliations. Batch totals are adjusted afterwards; a total that would fall below zero refuses the voucher, naming batch and quantity, except for a landed cost submission ([E-STK-SERIAL-303](/kb/rules/e-stk-serial-3/#e-stk-serial-303)). This adds to INV-R-079, INV-R-090 and INV-R-228.

#### INV-R-665 Link cleanup after cancelling a stock entry
After stock reversal, accounting cancellation and future replay are requested, cancellation of a stock entry must clear direct batch and ordinary bundle links on item, packed and supplied rows and mark each ordinary bundle and its entries cancelled; on item rows also mark and unlink the rejected bundle; a current-stock bundle link is only cleared. Batches are not deleted ([E-STK-SERIAL-328](/kb/rules/e-stk-serial-3/#e-stk-serial-328)). See INV-R-419.

### 4.107 Returns and history reuse

#### INV-R-666 Finding the original line
A return must locate the original line through the voucher line's link: sales invoice item, delivery line, purchase invoice item, purchase receipt item or subcontracting receipt item; a sales miss retries through the packed row's parent line. A missing subcontracting link leads to supplied-item pricing ([E-STK-SERIAL-143](/kb/rules/e-stk-serial-2/#e-stk-serial-143)).
- Without a voucher line reference the lookup returns nothing ([E-STK-SERIAL-143](/kb/rules/e-stk-serial-2/#e-stk-serial-143)).
- On other voucher types a link still missing after the fallbacks does not stop the lookup: original bundles are then searched with an empty line filter ([E-STK-SERIAL-143](/kb/rules/e-stk-serial-2/#e-stk-serial-143)). A point-of-sale invoice return is the exception: it has no mapped link, and the source filters the original voucher by the current line's own identifier, with no value when that line is missing; an empty bundle result still takes the unbundled price path ([E-STK-SERIAL-324](/kb/rules/e-stk-serial-3/#e-stk-serial-324)).

#### INV-R-667 Original prices
Original prices must come from submitted entries of live bundles of the original voucher for the item and original line, in bundle creation then entry order; on purchase receipt, purchase invoice and subcontracting receipt limited to the current warehouse when it is the original line's accepted or rejected warehouse; rows of the reversed packed bundle go last so they win. Only an empty result falls back to unbundled ledger rows (INV-R-669) ([E-STK-SERIAL-144](/kb/rules/e-stk-serial-2/#e-stk-serial-144)).
- The packed bundle reversed is the one delivered under the returned packed row's original packed item, matched by row name or parent line with this bundle ([E-STK-SERIAL-147](/kb/rules/e-stk-serial-2/#e-stk-serial-147)).

#### INV-R-668 Rate maps
A later entry of the same serial replaces its rate. Batch entries are grouped by bundle and batch, only the last bundle per batch used; rate = sum(quantity x rate) / sum(quantity) with signed quantities and missing values zero, unrounded; a single entry or a zero sum takes the last rate ([E-STK-SERIAL-146](/kb/rules/e-stk-serial-2/#e-stk-serial-146), [E-STK-SERIAL-337](/kb/rules/e-stk-serial-3/#e-stk-serial-337)).

#### INV-R-669 Legacy rows as price source
For tracked items without a bundle history, the system must read live unbundled rows of the original voucher, line and item (warehouse limited as above); rate = incoming rate, or for negative movements absolute value change / quantity; typed serials give one record each keeping the batch, a row without serial text gives one batch record when it has a batch, and a row with neither gives nothing ([E-STK-SERIAL-148](/kb/rules/e-stk-serial-2/#e-stk-serial-148)). The source sets no order, so a repeated identifier can take any rate (see Do not copy).

#### INV-R-670 Supplied material rates on a subcontracting return
A supplied material row of a subcontracting receipt return must be priced from the submitted bundle entries of the original receipt's supplied rows for the same raw material (followed through returned supplied row, its receipt line and the original line), ordered by supplied row then entry; returned lines in the original rejected warehouse are excluded. There is no ledger fallback ([E-STK-SERIAL-145](/kb/rules/e-stk-serial-2/#e-stk-serial-145)). See INV-R-307.

#### INV-R-671 The original bundle of a returned line
Only a return line with a negative quantity (negative rejected quantity for rejected rows) has an original bundle: that of the original sales invoice, delivery, purchase receipt, purchase invoice, point-of-sale or subcontracting receipt line; its rejected link for rejected rows or returns from the rejected warehouse, else the ordinary link ([E-STK-SERIAL-224](/kb/rules/e-stk-serial-2/#e-stk-serial-224)).

#### INV-R-672 History grouped for disassembly and subcontracting
The history read must use submitted, live Inward and Outward bundles in posting order with serial, batch, quantity, rate, item, warehouse, voucher, line, instant and direction. Name, item, warehouse, voucher, company and line filters apply to the header and other filters to the entries (the instant filter is an inclusive lower bound); only null filter values are skipped (zero is applied), and an empty list returns nothing ([E-STK-SERIAL-264](/kb/rules/e-stk-serial-3/#e-stk-serial-264)). It is grouped by item, warehouse and voucher (plus the subcontracted item where asked): serials are collected and the group quantity is the serial count, negative for Outward; batch quantities are summed per batch; no history gives an empty result ([E-STK-SERIAL-265](/kb/rules/e-stk-serial-3/#e-stk-serial-265)). See Do not copy for groups without serials.

### 4.108 Reconciliation: identities that do not move

#### INV-R-673 Unchanged identities are left out of the later-movement check
On a reconciliation, identities that the line does not change must not block it (INV-R-105). The skip sets are ([E-STK-SERIAL-167](/kb/rules/e-stk-serial-2/#e-stk-serial-167)):
1. With current typed serial text: serials present in both current and new.
2. Else with a typed batch and equal quantity: that batch, and under serial tracking the serials in both bundles.
3. Else with a current bundle ([E-STK-SERIAL-168](/kb/rules/e-stk-serial-2/#e-stk-serial-168)): for a serialised item the serials also in the replacement bundle; otherwise on cancellation every current batch, and on submission batches in both bundles, only for batch items that have a replacement bundle.

Without a line, or when none of the three cases applies, nothing is skipped. When all identities of one kind are skipped, the corresponding search does not run, except that a serialised item still searches later reconciliations ([E-STK-SERIAL-167](/kb/rules/e-stk-serial-2/#e-stk-serial-167)).
- When the line has only a current bundle, the replacement is a non-draft Inward bundle of the same line and voucher type; a cancelled one also qualifies and several are unordered ([E-STK-SERIAL-167](/kb/rules/e-stk-serial-2/#e-stk-serial-167), [E-STK-SERIAL-336](/kb/rules/e-stk-serial-3/#e-stk-serial-336)). The line data is read once per request ([E-STK-SERIAL-336](/kb/rules/e-stk-serial-3/#e-stk-serial-336)).

### 4.109 Batch and serial records created outside movements

#### INV-R-674 Company of a single new serial
A serial created individually from item and number must still have a company: taken from the user's permitted or default company when it exists, else the insert is refused for the missing mandatory field. Bypassing permissions does not bypass this ([E-STK-SERIAL-325](/kb/rules/e-stk-serial-3/#e-stk-serial-325)).

#### INV-R-675 Serial records from import
Import must trim names, drop blanks, duplicates and existing serials, require the right to create bundles when anything is new, and create the rest with item data and warranty days (zero when none), status Inactive, without warehouse, company or batch ([E-STK-SERIAL-218](/kb/rules/e-stk-serial-2/#e-stk-serial-218)). See Do not copy.

#### INV-R-676 Batch records from import
Import must drop blanks, duplicates and existing batches, require bundle create rights, and create the rest with item data and stock unit and individual valuation on ([E-STK-SERIAL-219](/kb/rules/e-stk-serial-2/#e-stk-serial-219)). Manufacture, expiry and valuation defaults of INV-R-087 and INV-R-088 are not applied by the source (see Do not copy).

#### INV-R-677 Import file
An import file must be a downloadable CSV the user can access; a missing file or another type is refused ([E-STK-SERIAL-214](/kb/rules/e-stk-serial-2/#e-stk-serial-214)). Missing serials are created before missing batches ([E-STK-SERIAL-214](/kb/rules/e-stk-serial-2/#e-stk-serial-214)). Columns are recognised by header ([E-STK-SERIAL-215](/kb/rules/e-stk-serial-2/#e-stk-serial-215)):

| Header | Row content | Result |
| --- | --- | --- |
| Serial No only | serial | one unit per serial |
| Serial No, Batch No | serial, batch, quantity | serial and batch rows |
| Batch No | batch, quantity | batch rows |

Rows with an empty first cell are skipped; unknown headers give nothing ([E-STK-SERIAL-215](/kb/rules/e-stk-serial-2/#e-stk-serial-215)).

#### INV-R-678 Typed serial input for a bundle
Typed text is split at commas and line breaks, trimmed, blanks dropped, one unit row per serial, creating missing records ([E-STK-SERIAL-216](/kb/rules/e-stk-serial-2/#e-stk-serial-216)). Replacing entries from input must use the file when given, else the typed text; serial rows replace all entries, else batch rows, else entries stay. The bundle is not saved by this step, but missing serial and batch records are already created ([E-STK-SERIAL-210](/kb/rules/e-stk-serial-2/#e-stk-serial-210)). The source offers it only on a draft Inward bundle with an item ([E-STK-SERIAL-210](/kb/rules/e-stk-serial-2/#e-stk-serial-210)).

#### INV-R-679 Expiry on the batch form
When item or manufacture date changes on the batch form and the item has expiry and shelf life, expiry is set to manufacture date plus shelf-life days, overwriting a typed expiry; with expiry but no shelf life, changing the item makes expiry mandatory ([E-STK-SERIAL-272](/kb/rules/e-stk-serial-3/#e-stk-serial-272)). This differs from the server rule of INV-R-087, which fills only a missing expiry; see Do not copy.

#### INV-R-680 Move or issue from a batch balance
From a batch's balance view, a user with stock entry create rights must be able to move the shown quantity: with a destination a Material Transfer, without one a Material Issue, submitted at once with a new outward bundle, today's date, the source warehouse's company, its cost center and stock adjustment account. The batch must be enabled ([E-STK-SERIAL-274](/kb/rules/e-stk-serial-3/#e-stk-serial-274)). The split action asks for a quantity (default the balance) and an optional new batch identifier, and is offered only for enabled, unexpired batches ([E-STK-SERIAL-275](/kb/rules/e-stk-serial-3/#e-stk-serial-275)); the split itself is INV-R-093.

### 4.110 Entering bundles by hand and through the selector

These rules describe entry surfaces whose behaviour changes stored data or refuses input. A new system may design the surface freely but must keep the outcomes, and must enforce every refusal on the server.

#### INV-R-681 No direct submission; inward creation only
A bundle must not be submitted by hand; it is submitted with its voucher. Creating identifiers from a bundle is offered only on a draft Inward bundle with an item ([E-STK-SERIAL-278](/kb/rules/e-stk-serial-3/#e-stk-serial-278)). On import: a file is required when file mode is chosen; a serial item needs a file or typed serials ([E-STK-SERIAL-279](/kb/rules/e-stk-serial-3/#e-stk-serial-279)). A serialised bundle row has a quantity of magnitude 1 ([E-STK-SERIAL-280](/kb/rules/e-stk-serial-3/#e-stk-serial-280)).

#### INV-R-682 Header of a bundle created from a line
Warehouse: explicit, else the rejected or ordinary line warehouse; a stock entry falls back to source then target. Voucher type, item, rejected flag and company come from the line and document; posting date and time default independently to today and now; no voucher number or line is set ([E-STK-SERIAL-227](/kb/rules/e-stk-serial-2/#e-stk-serial-227)).
Direction ([E-STK-SERIAL-229](/kb/rules/e-stk-serial-2/#e-stk-serial-229)): start from the line's; stock entry is Outward with a source warehouse else Inward; a missing direction is Outward, Inward for purchase receipt and purchase invoice; subcontracting receipt finished lines Inward, others Outward; reconciliation Inward; last, any return other than a stock entry is Inward, except Outward for purchase receipt, purchase invoice and subcontracting receipt items.

#### INV-R-683 Saving a selection as a new or replaced bundle
On create, when the first entry has a serial but no batch and the item tracks batches, one new batch is created (ignoring batch permissions) for all entries without one; entries take the bundle warehouse and a signed quantity, the entered quantity or one, positive for Inward; the bundle is saved even in no-save mode, which then writes its name to the line ([E-STK-SERIAL-228](/kb/rules/e-stk-serial-2/#e-stk-serial-228)).
On replace, require bundle write rights and refuse a submitted bundle; set the line reference and instant, clear and re-add entries with signed quantities, keep direction and item, create no default batch, and save without further permission checks ([E-STK-SERIAL-230](/kb/rules/e-stk-serial-2/#e-stk-serial-230)). Validation then puts every entry in the header warehouse ([E-STK-SERIAL-230](/kb/rules/e-stk-serial-2/#e-stk-serial-230)).

#### INV-R-684 Selector defaults
The selector must use the rejected link and warehouse for rejected stock, else the ordinary ones (the warehouse falling back to source for Outward and target otherwise); default demand is the absolute stock quantity, else transfer quantity, else quantity; rejected demand = absolute rejected quantity x conversion factor (or 1) at stock quantity precision; default order is the stock setting or FIFO ([E-STK-SERIAL-284](/kb/rules/e-stk-serial-3/#e-stk-serial-284)). Existing entries, or the original return's entries, are loaded as absolute quantities ([E-STK-SERIAL-299](/kb/rules/e-stk-serial-3/#e-stk-serial-299)). Without a bundle, and when demand is positive, typed serial text or batch on the line is loaded into the selector ([E-STK-SERIAL-285](/kb/rules/e-stk-serial-3/#e-stk-serial-285)); see Do not copy for the clearing of the line.
Picking is re-run when quantity, order or warehouse changes, with the posting instant, unless the loaded rows are still protected by unchanged inputs ([E-STK-SERIAL-291](/kb/rules/e-stk-serial-3/#e-stk-serial-291)). For batch rows, choices are searched at source, else target, else ordinary warehouse as of the posting instant; non-return purchase receipts and invoices and stock entries without source count as inward; expired batches are offered for reconciliation and for stock entry Material Receipt, Transfer and Issue; on an outward batch choice an empty quantity takes the available batch balance ([E-STK-SERIAL-292](/kb/rules/e-stk-serial-3/#e-stk-serial-292)).

#### INV-R-685 Manual ranges and manual creation
A range written start::end must expand inclusively, keeping the prefix before the number and padding to the width of the end text; input that does not parse is left as it is ([E-STK-SERIAL-288](/kb/rules/e-stk-serial-3/#e-stk-serial-288)). Submitting typed serials with an empty grid first creates the missing records (needs item selection and bundle create rights; text is required), loads them and submits again; only then is the warehouse checked, so the records remain when the second step fails ([E-STK-SERIAL-289](/kb/rules/e-stk-serial-3/#e-stk-serial-289); see Do not copy).

#### INV-R-686 Scanning
A scanned serial must be checked or created on the server, refused when already listed, and take its master batch for batch items ([E-STK-SERIAL-294](/kb/rules/e-stk-serial-3/#e-stk-serial-294)). A scanned batch adds one to its row, or a new row of one ([E-STK-SERIAL-295](/kb/rules/e-stk-serial-3/#e-stk-serial-295)). Serial scanning takes precedence over batch ([E-STK-SERIAL-294](/kb/rules/e-stk-serial-3/#e-stk-serial-294), [E-STK-SERIAL-295](/kb/rules/e-stk-serial-3/#e-stk-serial-295)).

#### INV-R-687 Selector submission
A selection must have at least one tracked identifier and a warehouse, and rejected stock must not use the item's accepted warehouse as rejected warehouse ([E-STK-SERIAL-296](/kb/rules/e-stk-serial-3/#e-stk-serial-296)). When the entry total (an empty quantity counted as one) differs from the line demand at 6 decimals, the user must confirm that the line quantity will change; then the bundle is saved, the line updated and the document saved ([E-STK-SERIAL-297](/kb/rules/e-stk-serial-3/#e-stk-serial-297)). The CSV layout follows tracking: serial; batch and quantity; or serial, batch and quantity; serial rows are preferred to batch rows from a file ([E-STK-SERIAL-290](/kb/rules/e-stk-serial-3/#e-stk-serial-290)).

### 4.111 Supporting calculations

#### INV-R-688 Numeric conversion and precision
This adds to INV-R-464. Integer conversion must try an integer first, then truncate a decimal conversion, giving zero (or a supplied default) on failure. A value is rounded only when a precision is given. A field's precision is its explicit precision, else for currency fields the currency precision, then the currency format, and for other fields the system float default, else 3 ([E-STK-SERIAL-309](/kb/rules/e-stk-serial-3/#e-stk-serial-309)).

#### INV-R-689 Batch deltas of a voucher
The batch change of a voucher must be the sum of signed entry quantities per batch over all its non-draft bundles, cancelled ones included; no bundles or no batch entries give nothing ([E-STK-SERIAL-120](/kb/rules/e-stk-serial-1/#e-stk-serial-120)). This is an input to the batch total of INV-R-090.

#### INV-R-690 Latest direct receipt of a serial
When a serial's rate must come from unbundled history, the system must read the newest (posting instant, then creation) uncancelled positive movement of item, company and warehouse at or before the cutoff, without bundle, whose serial text holds the exact serial as a whole line, and give its rate, quantity and value change ([E-STK-SERIAL-046](/kb/rules/e-stk-serial-1/#e-stk-serial-046)). Text separated otherwise than by lines is not matched ([E-STK-SERIAL-046](/kb/rules/e-stk-serial-1/#e-stk-serial-046)). This supports INV-R-109.

## 10. Do not copy without a decision

These rows add to the lists in parts 5 and 6.

| What the code does | Why doubtful | Rules |
| --- | --- | --- |
| Entry changes are written by bulk queries that skip row-level validation and events; rate updates and several record inserts do the same | Validation and audit bypassed | ([E-STK-SERIAL-159](/kb/rules/e-stk-serial-2/#e-stk-serial-159), [E-STK-SERIAL-112](/kb/rules/e-stk-serial-1/#e-stk-serial-112), [E-STK-SERIAL-218](/kb/rules/e-stk-serial-2/#e-stk-serial-218), [E-STK-SERIAL-219](/kb/rules/e-stk-serial-2/#e-stk-serial-219)) |
| Imported serials lack company, warehouse and batch; imported batches skip date and valuation defaults | Records that the normal path would refuse | ([E-STK-SERIAL-218](/kb/rules/e-stk-serial-2/#e-stk-serial-218), [E-STK-SERIAL-219](/kb/rules/e-stk-serial-2/#e-stk-serial-219)) |
| Typed serial creation gives every serial the first batch and records no source document | Wrong batch links | ([E-STK-SERIAL-112](/kb/rules/e-stk-serial-1/#e-stk-serial-112)) |
| Master records created while input is read, or before warehouse checks, stay when the operation fails | Orphan records | ([E-STK-SERIAL-210](/kb/rules/e-stk-serial-2/#e-stk-serial-210), [E-STK-SERIAL-289](/kb/rules/e-stk-serial-3/#e-stk-serial-289)) |
| A dual-tracked item with several supplied batches is picked without them | Ignores the request | ([E-STK-SERIAL-110](/kb/rules/e-stk-serial-1/#e-stk-serial-110)) |
| Coverage check is skipped on empty selection and on re-picking; an empty re-pick keeps old entries | Short bundles survive | ([E-STK-SERIAL-107](/kb/rules/e-stk-serial-1/#e-stk-serial-107), [E-STK-SERIAL-108](/kb/rules/e-stk-serial-1/#e-stk-serial-108)) |
| Line existence check matches any ledger row with that line reference, cancelled or of another voucher | Weak integrity | ([E-STK-SERIAL-127](/kb/rules/e-stk-serial-2/#e-stk-serial-127)) |
| Without row and references a manually entered inward rate is overwritten with zero | Data loss | ([E-STK-SERIAL-155](/kb/rules/e-stk-serial-2/#e-stk-serial-155)) |
| Batch listed on several entries: only the last is priced, returned or mapped | Wrong values | ([E-STK-SERIAL-151](/kb/rules/e-stk-serial-2/#e-stk-serial-151), [E-STK-SERIAL-057](/kb/rules/e-stk-serial-1/#e-stk-serial-057), [E-STK-SERIAL-146](/kb/rules/e-stk-serial-2/#e-stk-serial-146)) |
| Ties are compared with the bundle's creation time on one path and the ledger row's on others | Inconsistent order | ([E-STK-SERIAL-052](/kb/rules/e-stk-serial-1/#e-stk-serial-052)) |
| With exclusions present, a supplied serial list is ignored | Over-selection | ([E-STK-SERIAL-238](/kb/rules/e-stk-serial-2/#e-stk-serial-238)) |
| Historical selection locks every record it scans | Contention | ([E-STK-SERIAL-239](/kb/rules/e-stk-serial-2/#e-stk-serial-239)) |
| Two different point-of-sale hold calculations; the holds function stops early when no invoice row has a bundle, so typed serials hold nothing | Serials sold twice or blocked | ([E-STK-SERIAL-246](/kb/rules/e-stk-serial-3/#e-stk-serial-246), [E-STK-SERIAL-040](/kb/rules/e-stk-serial-1/#e-stk-serial-040)) |
| Candidate lists test neither disabled batches nor reservations, and expiry only with a date | Unusable choices offered | ([E-STK-SERIAL-041](/kb/rules/e-stk-serial-1/#e-stk-serial-041), [E-STK-SERIAL-240](/kb/rules/e-stk-serial-2/#e-stk-serial-240)) |
| Sales order restriction uses independent batch and warehouse lists and drops the caller's warehouse | Combinations never reserved are admitted | ([E-STK-SERIAL-254](/kb/rules/e-stk-serial-3/#e-stk-serial-254)) |
| Pick-list holds include the list being edited | Under-availability | ([E-STK-SERIAL-262](/kb/rules/e-stk-serial-3/#e-stk-serial-262)) |
| A batch line with unchanged quantity and new rate is skipped by the later-movement check | Later valuation unprotected | ([E-STK-SERIAL-167](/kb/rules/e-stk-serial-2/#e-stk-serial-167)) |
| Fallback buying price has no date, supplier, list or ordering | Arbitrary rate | ([E-STK-SERIAL-302](/kb/rules/e-stk-serial-3/#e-stk-serial-302)) |
| Legacy return rows are unordered | Arbitrary rate | ([E-STK-SERIAL-148](/kb/rules/e-stk-serial-2/#e-stk-serial-148)) |
| Grouped history without serials keeps only the first line's quantity on the representative row | Wrong quantity if read there | ([E-STK-SERIAL-265](/kb/rules/e-stk-serial-3/#e-stk-serial-265)) |
| Form overwrites a typed expiry; server does not | Two different rules | ([E-STK-SERIAL-272](/kb/rules/e-stk-serial-3/#e-stk-serial-272)) |
| Opening the selector clears typed serial or batch from the line before confirmation, loses a serial item's batch, loads a direct batch with quantity one | Data loss | ([E-STK-SERIAL-285](/kb/rules/e-stk-serial-3/#e-stk-serial-285)) |
| Choosing a batch on a dual-tracked outward row stores the whole batch balance as quantity | Quantity check fails or is wrong | ([E-STK-SERIAL-292](/kb/rules/e-stk-serial-3/#e-stk-serial-292)) |
| Scanning increments an empty quantity to a non-number; a reversed range errors or erases the text | Input defects | ([E-STK-SERIAL-295](/kb/rules/e-stk-serial-3/#e-stk-serial-295), [E-STK-SERIAL-288](/kb/rules/e-stk-serial-3/#e-stk-serial-288)) |
| Transfer valuation and serial rate divisions have no zero guard | Runtime failure | ([E-STK-SERIAL-070](/kb/rules/e-stk-serial-1/#e-stk-serial-070), [E-STK-SERIAL-089](/kb/rules/e-stk-serial-1/#e-stk-serial-089)) |

## 11. Open questions

These add to the questions in parts 5 and 6.

1. What happens when an automatic bundle targets a packed row and no unlinked packed row matches ([E-STK-SERIAL-069](/kb/rules/e-stk-serial-1/#e-stk-serial-069))?
2. Which warehouse do serials without a warehouse get in the draft outward location check ([E-STK-SERIAL-126](/kb/rules/e-stk-serial-2/#e-stk-serial-126))?
3. Does any caller ask for pick-list holds, and should open pick lists reduce availability by default ([E-STK-SERIAL-262](/kb/rules/e-stk-serial-3/#e-stk-serial-262))?
4. Is the original-bundle search with an empty line reference intended to match anything ([E-STK-SERIAL-143](/kb/rules/e-stk-serial-2/#e-stk-serial-143))?
5. Is the pricing path that receives warehouse state used at all? No caller passes it, so the related warehouse repricing and batch value update rules were recorded as out of scope.

## 12. Traceability

Test hints are suggested checks.

| Requirement | Rules | Test hint |
| --- | --- | --- |
| INV-R-601 | [E-STK-SERIAL-198](/kb/rules/e-stk-serial-2/#e-stk-serial-198), [E-STK-SERIAL-177](/kb/rules/e-stk-serial-2/#e-stk-serial-177) | Change the header warehouse of a draft bundle and save; all entries follow. |
| INV-R-602 | [E-STK-SERIAL-176](/kb/rules/e-stk-serial-2/#e-stk-serial-176) | Store quantity 5 on an Outward bundle; it becomes -5 and outward. |
| INV-R-603 | [E-STK-SERIAL-178](/kb/rules/e-stk-serial-2/#e-stk-serial-178) | Entries -2 at 10 and -3 at 20: quantity -5, amount -80, average 16. |
| INV-R-604 | [E-STK-SERIAL-129](/kb/rules/e-stk-serial-2/#e-stk-serial-129) | Amend a cancelled rejected bundle; both markers are off and no line is referenced. |
| INV-R-605 | [E-STK-SERIAL-160](/kb/rules/e-stk-serial-2/#e-stk-serial-160), [E-STK-SERIAL-161](/kb/rules/e-stk-serial-2/#e-stk-serial-161) | Attach a draft inward bundle to a return line; rates refresh and the original line reference is stored. |
| INV-R-606 | [E-STK-SERIAL-318](/kb/rules/e-stk-serial-3/#e-stk-serial-318) | A line with good ordinary and wrong rejected bundle is refused. |
| INV-R-607 | [E-STK-SERIAL-060](/kb/rules/e-stk-serial-1/#e-stk-serial-060) | A dual-tracked receipt runs the serial path once. |
| INV-R-608 | [E-STK-SERIAL-062](/kb/rules/e-stk-serial-1/#e-stk-serial-062) | A Material Issue is not a transfer. |
| INV-R-609 | [E-STK-SERIAL-063](/kb/rules/e-stk-serial-1/#e-stk-serial-063), [E-STK-SERIAL-300](/kb/rules/e-stk-serial-3/#e-stk-serial-300) | Transfer two serials; the receiving movement holds its own Inward bundle with the same serials. |
| INV-R-610 | [E-STK-SERIAL-070](/kb/rules/e-stk-serial-1/#e-stk-serial-070) | Average 10, costs 20, quantity 4: valuation rate 15. |
| INV-R-611 | [E-STK-SERIAL-072](/kb/rules/e-stk-serial-1/#e-stk-serial-072), [E-STK-SERIAL-069](/kb/rules/e-stk-serial-1/#e-stk-serial-069) | A rejected receipt movement sets only the rejected link. |
| INV-R-612 | [E-STK-SERIAL-076](/kb/rules/e-stk-serial-1/#e-stk-serial-076) | Submit a receipt with a draft bundle; the bundle becomes submitted in the same transaction. |
| INV-R-613 | [E-STK-SERIAL-066](/kb/rules/e-stk-serial-1/#e-stk-serial-066) | Link an Inward bundle to an issue; refused. |
| INV-R-614 | [E-STK-SERIAL-065](/kb/rules/e-stk-serial-1/#e-stk-serial-065) | Two issue lines of one voucher do not receive the same batch stock. |
| INV-R-615 | [E-STK-SERIAL-026](/kb/rules/e-stk-serial-1/#e-stk-serial-026) | Serials without batch are listed in the refusal. |
| INV-R-616 | [E-STK-SERIAL-108](/kb/rules/e-stk-serial-1/#e-stk-serial-108) | Demand 10, stock 8: refused and no bundle remains. |
| INV-R-617 | [E-STK-SERIAL-126](/kb/rules/e-stk-serial-2/#e-stk-serial-126) | Draft issue naming a serial of another warehouse is refused. |
| INV-R-618 | [E-STK-SERIAL-127](/kb/rules/e-stk-serial-2/#e-stk-serial-127) | A submitted bundle naming a non-existent line is refused. |
| INV-R-619 | [E-STK-SERIAL-315](/kb/rules/e-stk-serial-3/#e-stk-serial-315) | Type a serial of batch B1 with batch B2; refused. |
| INV-R-620 | [E-STK-SERIAL-130](/kb/rules/e-stk-serial-2/#e-stk-serial-130) | Submit serials only for a dual-tracked issue; each entry shows its batch. |
| INV-R-621 | [E-STK-SERIAL-101](/kb/rules/e-stk-serial-1/#e-stk-serial-101), [E-STK-SERIAL-102](/kb/rules/e-stk-serial-1/#e-stk-serial-102) | Create without any date; the posting instant is now. |
| INV-R-622 | [E-STK-SERIAL-109](/kb/rules/e-stk-serial-1/#e-stk-serial-109) | A delivery note pick receives its reservation context; a stock entry pick does not. |
| INV-R-623 | [E-STK-SERIAL-110](/kb/rules/e-stk-serial-1/#e-stk-serial-110) | Issue from one expired batch on a delivery note: nothing is picked. |
| INV-R-624 | [E-STK-SERIAL-107](/kb/rules/e-stk-serial-1/#e-stk-serial-107) | Change a transfer row quantity; its bundle is rebuilt. |
| INV-R-625 | [E-STK-SERIAL-111](/kb/rules/e-stk-serial-1/#e-stk-serial-111) | Receive with two typed serials; no new batch or serial numbers are generated. |
| INV-R-626 | [E-STK-SERIAL-112](/kb/rules/e-stk-serial-1/#e-stk-serial-112) | Receive an unknown serial; a record appears with the warehouse. |
| INV-R-627 | [E-STK-SERIAL-114](/kb/rules/e-stk-serial-1/#e-stk-serial-114) | Outward batch map B1: 2.5 gives one entry of -2.5. |
| INV-R-628 | [E-STK-SERIAL-115](/kb/rules/e-stk-serial-1/#e-stk-serial-115) | Accept 8 and reject 2 with submitted accepted bundle: one batch holds both. |
| INV-R-629 | [E-STK-SERIAL-106](/kb/rules/e-stk-serial-1/#e-stk-serial-106) | Receive 3 into one batch: three serials carry that batch. |
| INV-R-630 | [E-STK-SERIAL-103](/kb/rules/e-stk-serial-1/#e-stk-serial-103) | Copy with excluded serial S1: the copy lacks S1 and has no voucher number. |
| INV-R-631 | [E-STK-SERIAL-243](/kb/rules/e-stk-serial-3/#e-stk-serial-243), [E-STK-SERIAL-266](/kb/rules/e-stk-serial-3/#e-stk-serial-266), [E-STK-SERIAL-244](/kb/rules/e-stk-serial-3/#e-stk-serial-244), [E-STK-SERIAL-267](/kb/rules/e-stk-serial-3/#e-stk-serial-267) | Receive S, issue S, receive S: count 1. |
| INV-R-632 | [E-STK-SERIAL-238](/kb/rules/e-stk-serial-2/#e-stk-serial-238) | Request a back-dated pick: only serials present then are offered. |
| INV-R-633 | [E-STK-SERIAL-239](/kb/rules/e-stk-serial-2/#e-stk-serial-239) | Ask for 3 when 2 qualify: 2 are returned. |
| INV-R-634 | [E-STK-SERIAL-240](/kb/rules/e-stk-serial-2/#e-stk-serial-240) | Filter on an expired batch: empty result. |
| INV-R-635 | [E-STK-SERIAL-039](/kb/rules/e-stk-serial-1/#e-stk-serial-039), [E-STK-SERIAL-041](/kb/rules/e-stk-serial-1/#e-stk-serial-041) | A user without the warehouse is refused. |
| INV-R-636 | [E-STK-SERIAL-022](/kb/rules/e-stk-serial-1/#e-stk-serial-022) | Batches without expiry sort last. |
| INV-R-637 | [E-STK-SERIAL-245](/kb/rules/e-stk-serial-3/#e-stk-serial-245) | A delivery against its order may take the order's reserved serials. |
| INV-R-638 | [E-STK-SERIAL-249](/kb/rules/e-stk-serial-3/#e-stk-serial-249), [E-STK-SERIAL-250](/kb/rules/e-stk-serial-3/#e-stk-serial-250) | A fully delivered reservation does not hold the serial. |
| INV-R-639 | [E-STK-SERIAL-246](/kb/rules/e-stk-serial-3/#e-stk-serial-246), [E-STK-SERIAL-247](/kb/rules/e-stk-serial-3/#e-stk-serial-247), [E-STK-SERIAL-040](/kb/rules/e-stk-serial-1/#e-stk-serial-040) | Sell S1 on a point-of-sale invoice; it is not offered for another sale until returned. |
| INV-R-640 | [E-STK-SERIAL-262](/kb/rules/e-stk-serial-3/#e-stk-serial-262) | An open pick of 4 lowers the available quantity by 4. |
| INV-R-641 | [E-STK-SERIAL-253](/kb/rules/e-stk-serial-3/#e-stk-serial-253) | Balance -2 without negative consideration reads as 0. |
| INV-R-642 | [E-STK-SERIAL-254](/kb/rules/e-stk-serial-3/#e-stk-serial-254) | Order reserved batch B1: only B1 is offered. |
| INV-R-643 | [E-STK-SERIAL-233](/kb/rules/e-stk-serial-2/#e-stk-serial-233), [E-STK-SERIAL-234](/kb/rules/e-stk-serial-2/#e-stk-serial-234), [E-STK-SERIAL-235](/kb/rules/e-stk-serial-2/#e-stk-serial-235) | A user of warehouse A sees none of warehouse B's serials. |
| INV-R-644 | [E-STK-SERIAL-029](/kb/rules/e-stk-serial-1/#e-stk-serial-029) | Two rows of one batch give one total. |
| INV-R-645 | [E-STK-SERIAL-136](/kb/rules/e-stk-serial-2/#e-stk-serial-136) | A linked sales return is priced from the delivery. |
| INV-R-646 | [E-STK-SERIAL-151](/kb/rules/e-stk-serial-2/#e-stk-serial-151) | Price a draft issue; the header total is saved. |
| INV-R-647 | [E-STK-SERIAL-152](/kb/rules/e-stk-serial-2/#e-stk-serial-152) | Per-serial valuation off: entry rates unchanged. |
| INV-R-648 | [E-STK-SERIAL-089](/kb/rules/e-stk-serial-1/#e-stk-serial-089) | Value change -30, quantity -2: rate 15. |
| INV-R-649 | [E-STK-SERIAL-090](/kb/rules/e-stk-serial-1/#e-stk-serial-090), [E-STK-SERIAL-339](/kb/rules/e-stk-serial-3/#e-stk-serial-339), [E-STK-SERIAL-030](/kb/rules/e-stk-serial-1/#e-stk-serial-030), [E-STK-SERIAL-091](/kb/rules/e-stk-serial-1/#e-stk-serial-091) | Entries 3 and -1 of one batch give quantity 2. |
| INV-R-650 | [E-STK-SERIAL-047](/kb/rules/e-stk-serial-1/#e-stk-serial-047), [E-STK-SERIAL-048](/kb/rules/e-stk-serial-1/#e-stk-serial-048) | Legacy receipt 10 valued 100 plus a bundle receipt 10 valued 200 gives rate 15. |
| INV-R-651 | [E-STK-SERIAL-050](/kb/rules/e-stk-serial-1/#e-stk-serial-050) | The pool queue starts from the previous movement. |
| INV-R-652 | [E-STK-SERIAL-052](/kb/rules/e-stk-serial-1/#e-stk-serial-052), [E-STK-SERIAL-087](/kb/rules/e-stk-serial-1/#e-stk-serial-087) | Two receipts at one instant: only the earlier created is history for the later. |
| INV-R-653 | [E-STK-SERIAL-205](/kb/rules/e-stk-serial-2/#e-stk-serial-205), [E-STK-SERIAL-206](/kb/rules/e-stk-serial-2/#e-stk-serial-206), [E-STK-SERIAL-207](/kb/rules/e-stk-serial-2/#e-stk-serial-207), [E-STK-SERIAL-208](/kb/rules/e-stk-serial-2/#e-stk-serial-208) | A pick list bundle does not reduce the later balance. |
| INV-R-654 | [E-STK-SERIAL-153](/kb/rules/e-stk-serial-2/#e-stk-serial-153), [E-STK-SERIAL-140](/kb/rules/e-stk-serial-2/#e-stk-serial-140) | Queue 5 at 10, 5 at 20, FIFO issue 7: rate 12.857 unrounded. |
| INV-R-655 | [E-STK-SERIAL-099](/kb/rules/e-stk-serial-1/#e-stk-serial-099), [E-STK-SERIAL-340](/kb/rules/e-stk-serial-3/#e-stk-serial-340) | No quantity anywhere gives rate 0, not an error. |
| INV-R-656 | [E-STK-SERIAL-057](/kb/rules/e-stk-serial-1/#e-stk-serial-057) | A pooled batch entry shows rate and value after pricing. |
| INV-R-657 | [E-STK-SERIAL-159](/kb/rules/e-stk-serial-2/#e-stk-serial-159) | Reprice without a queue; the stored queue is empty. |
| INV-R-658 | [E-STK-SERIAL-305](/kb/rules/e-stk-serial-3/#e-stk-serial-305) | Replay with unchanged rate writes nothing but keeps totals. |
| INV-R-659 | [E-STK-SERIAL-155](/kb/rules/e-stk-serial-2/#e-stk-serial-155) | A delivery return line takes its line incoming rate. |
| INV-R-660 | [E-STK-SERIAL-306](/kb/rules/e-stk-serial-3/#e-stk-serial-306) | Issue value 100, extra 10, quantity 5: rate 22. |
| INV-R-661 | [E-STK-SERIAL-308](/kb/rules/e-stk-serial-3/#e-stk-serial-308) | Last issue empties stock: value exactly 0. |
| INV-R-662 | [E-STK-SERIAL-301](/kb/rules/e-stk-serial-3/#e-stk-serial-301), [E-STK-SERIAL-302](/kb/rules/e-stk-serial-3/#e-stk-serial-302) | Price 120 per box of 12, no other rate: fallback 10. |
| INV-R-663 | [E-STK-SERIAL-016](/kb/rules/e-stk-serial-1/#e-stk-serial-016) | A batch made from a receipt uses the receipt's company. |
| INV-R-664 | [E-STK-SERIAL-303](/kb/rules/e-stk-serial-3/#e-stk-serial-303) | Cancel a receipt whose batch stock was used: refused. |
| INV-R-665 | [E-STK-SERIAL-328](/kb/rules/e-stk-serial-3/#e-stk-serial-328) | Cancel a transfer; the lines have no bundle and the batch still exists. |
| INV-R-666 | [E-STK-SERIAL-143](/kb/rules/e-stk-serial-2/#e-stk-serial-143) | A packed component return resolves through its parent line. |
| INV-R-667 | [E-STK-SERIAL-144](/kb/rules/e-stk-serial-2/#e-stk-serial-144), [E-STK-SERIAL-147](/kb/rules/e-stk-serial-2/#e-stk-serial-147) | Return to the rejected warehouse uses only rejected entries. |
| INV-R-668 | [E-STK-SERIAL-146](/kb/rules/e-stk-serial-2/#e-stk-serial-146), [E-STK-SERIAL-337](/kb/rules/e-stk-serial-3/#e-stk-serial-337) | Batch entries 2 at 10 and 6 at 14: rate 13. |
| INV-R-669 | [E-STK-SERIAL-148](/kb/rules/e-stk-serial-2/#e-stk-serial-148) | A legacy issue of value -40 for 4 gives rate 10. |
| INV-R-670 | [E-STK-SERIAL-145](/kb/rules/e-stk-serial-2/#e-stk-serial-145) | Raw batch consumed at 12 returns at 12. |
| INV-R-671 | [E-STK-SERIAL-224](/kb/rules/e-stk-serial-2/#e-stk-serial-224) | A return from the rejected warehouse reads the original rejected bundle. |
| INV-R-672 | [E-STK-SERIAL-264](/kb/rules/e-stk-serial-3/#e-stk-serial-264), [E-STK-SERIAL-265](/kb/rules/e-stk-serial-3/#e-stk-serial-265) | Three serials issued give a group quantity of -3. |
| INV-R-673 | [E-STK-SERIAL-167](/kb/rules/e-stk-serial-2/#e-stk-serial-167), [E-STK-SERIAL-168](/kb/rules/e-stk-serial-2/#e-stk-serial-168), [E-STK-SERIAL-336](/kb/rules/e-stk-serial-3/#e-stk-serial-336) | Change only the rate of a batch line; the batch is treated as unchanged (see Do not copy). |
| INV-R-674 | [E-STK-SERIAL-325](/kb/rules/e-stk-serial-3/#e-stk-serial-325) | A user without any default company gets a refusal. |
| INV-R-675 | [E-STK-SERIAL-218](/kb/rules/e-stk-serial-2/#e-stk-serial-218) | Importing an existing serial creates nothing. |
| INV-R-676 | [E-STK-SERIAL-219](/kb/rules/e-stk-serial-2/#e-stk-serial-219) | Imported batch is individually valued. |
| INV-R-677 | [E-STK-SERIAL-214](/kb/rules/e-stk-serial-2/#e-stk-serial-214), [E-STK-SERIAL-215](/kb/rules/e-stk-serial-2/#e-stk-serial-215) | A text file with another type is refused. |
| INV-R-678 | [E-STK-SERIAL-216](/kb/rules/e-stk-serial-2/#e-stk-serial-216), [E-STK-SERIAL-210](/kb/rules/e-stk-serial-2/#e-stk-serial-210) | A file and typed text: the file wins. |
| INV-R-679 | [E-STK-SERIAL-272](/kb/rules/e-stk-serial-3/#e-stk-serial-272) | Change the manufacture date; expiry moves. |
| INV-R-680 | [E-STK-SERIAL-274](/kb/rules/e-stk-serial-3/#e-stk-serial-274), [E-STK-SERIAL-275](/kb/rules/e-stk-serial-3/#e-stk-serial-275) | Move without destination creates a Material Issue. |
| INV-R-681 | [E-STK-SERIAL-278](/kb/rules/e-stk-serial-3/#e-stk-serial-278), [E-STK-SERIAL-279](/kb/rules/e-stk-serial-3/#e-stk-serial-279), [E-STK-SERIAL-280](/kb/rules/e-stk-serial-3/#e-stk-serial-280) | Manual submit is refused. |
| INV-R-682 | [E-STK-SERIAL-227](/kb/rules/e-stk-serial-2/#e-stk-serial-227), [E-STK-SERIAL-229](/kb/rules/e-stk-serial-2/#e-stk-serial-229) | A delivery return creates an Inward bundle. |
| INV-R-683 | [E-STK-SERIAL-228](/kb/rules/e-stk-serial-2/#e-stk-serial-228), [E-STK-SERIAL-230](/kb/rules/e-stk-serial-2/#e-stk-serial-230) | Editing a submitted bundle is refused. |
| INV-R-684 | [E-STK-SERIAL-284](/kb/rules/e-stk-serial-3/#e-stk-serial-284), [E-STK-SERIAL-299](/kb/rules/e-stk-serial-3/#e-stk-serial-299), [E-STK-SERIAL-285](/kb/rules/e-stk-serial-3/#e-stk-serial-285), [E-STK-SERIAL-291](/kb/rules/e-stk-serial-3/#e-stk-serial-291), [E-STK-SERIAL-292](/kb/rules/e-stk-serial-3/#e-stk-serial-292) | Change quantity 5 to 8: the pick is refreshed. |
| INV-R-685 | [E-STK-SERIAL-288](/kb/rules/e-stk-serial-3/#e-stk-serial-288), [E-STK-SERIAL-289](/kb/rules/e-stk-serial-3/#e-stk-serial-289) | AB008::010 gives AB008, AB009, AB010. |
| INV-R-686 | [E-STK-SERIAL-294](/kb/rules/e-stk-serial-3/#e-stk-serial-294), [E-STK-SERIAL-295](/kb/rules/e-stk-serial-3/#e-stk-serial-295) | Scan a serial twice: refused. |
| INV-R-687 | [E-STK-SERIAL-296](/kb/rules/e-stk-serial-3/#e-stk-serial-296), [E-STK-SERIAL-297](/kb/rules/e-stk-serial-3/#e-stk-serial-297), [E-STK-SERIAL-290](/kb/rules/e-stk-serial-3/#e-stk-serial-290) | Select 9 for demand 10: confirmation, then line quantity 9. |
| INV-R-688 | [E-STK-SERIAL-309](/kb/rules/e-stk-serial-3/#e-stk-serial-309) | "1,234.7" as integer gives 1234. |
| INV-R-689 | [E-STK-SERIAL-120](/kb/rules/e-stk-serial-1/#e-stk-serial-120) | Two rows of batch B1, -3 and -2: delta -5. |
| INV-R-690 | [E-STK-SERIAL-046](/kb/rules/e-stk-serial-1/#e-stk-serial-046) | Serial S1 does not match a stored S10. |
