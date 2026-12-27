---
title: "Inventory core (part 6: further requirements for stock ledger, valuation, reposting and closing)"
description: "Further requirements for the stock ledger, valuation, balances, reposting, comparison adjustments and stock closing."
sidebar:
  order: 15
---

This part completes the earlier parts for stock ledger, valuation, bins, reposting and stock closing. Requirement ids continue from INV-R-201. Terms and records are those of part 1; section numbers 4.24 onward continue part 4, and sections 10 and 11 add to part 5.

## 4. Requirements (continued)

### 4.24 Setup data and inventory account lookup

#### INV-R-201 Declared stock seed data
The product setup must provide the roles Stock Manager, Item Manager, Stock User and Quality Manager, the item group root All Item Groups and under it the leaf group Default ([E-STK-LEDGER-001](/kb/rules/e-stk-ledger-1/#e-stk-ledger-001)). The source declares this list, but no reader of the declaration was found; see Open questions.

#### INV-R-202 Warehouse to account map
When accounting needs the inventory account of many warehouses, the system must resolve them in warehouse tree order (parents before children), optionally for one company ([E-STK-LEDGER-002](/kb/rules/e-stk-ledger-1/#e-stk-ledger-002)).
- Each kept record holds warehouse name, resolved account, parent, company, group flag and account currency. A warehouse with no resolvable account is left out, without an error at this stage ([E-STK-LEDGER-002](/kb/rules/e-stk-ledger-1/#e-stk-ledger-002)).
- A child must be able to inherit the account already resolved for its parent, including an account the parent itself obtained from a fallback ([E-STK-LEDGER-002](/kb/rules/e-stk-ledger-1/#e-stk-ledger-002)).
- A company-scoped map is reused while it is populated; an unscoped call always rebuilds. A change to a warehouse or company account during the same request is not picked up (see Do not copy) ([E-STK-LEDGER-002](/kb/rules/e-stk-ledger-1/#e-stk-ledger-002)).

#### INV-R-203 Account inheritance and final fallback
For one warehouse the inventory account must be resolved in this order ([E-STK-LEDGER-003](/kb/rules/e-stk-ledger-1/#e-stk-ledger-003), [E-STK-LEDGER-004](/kb/rules/e-stk-ledger-1/#e-stk-ledger-004)).
1. The warehouse's own account ([E-STK-LEDGER-003](/kb/rules/e-stk-ledger-1/#e-stk-ledger-003)).
2. Inherited: when a populated warehouse map is supplied, only the immediate parent in that map; when no map is supplied or it is empty, the nearest same-company ancestor with a non-empty account, at any depth. Inheritance requires a parent ([E-STK-LEDGER-003](/kb/rules/e-stk-ledger-1/#e-stk-ledger-003)).
3. The company default inventory account ([E-STK-LEDGER-004](/kb/rules/e-stk-ledger-1/#e-stk-ledger-004)).
4. The single non-group account of type Stock of the company. It applies only when exactly one exists; zero or several give nothing. A disabled account is not excluded by this lookup ([E-STK-LEDGER-004](/kb/rules/e-stk-ledger-1/#e-stk-ledger-004)).

Refusal: when errors are requested (the default) and a non-group warehouse of a company still has no account, the operation must be refused asking for a warehouse or company inventory account. A group warehouse, a warehouse without a company and a non-raising lookup may return empty ([E-STK-LEDGER-004](/kb/rules/e-stk-ledger-1/#e-stk-ledger-004)). The case of a new warehouse is in INV-R-032.

### 4.25 Balance figures: how each one is maintained

These requirements add to INV-R-057 to INV-R-059.

#### INV-R-204 Production plan reservation
The plan-reserved figure of a pair must be refreshed from the open production plan demand of the pair, subassemblies included ([E-STK-LEDGER-010](/kb/rules/e-stk-ledger-1/#e-stk-ledger-010)).
- When the demand is absent and the stored figure is already zero or empty, nothing is written. Otherwise the demand, as a number, is stored and the projected quantity is recalculated and stored; either write can be suppressed by the caller. Each write updates the modification time ([E-STK-LEDGER-010](/kb/rules/e-stk-ledger-1/#e-stk-ledger-010)).
- A production plan refreshes the pairs of its material request rows and of its in-house subassembly rows that have a warehouse, creating a missing balance and locking it for update ([E-STK-LEDGER-010](/kb/rules/e-stk-ledger-1/#e-stk-ledger-010)).

#### INV-R-205 Production order reservation
A production order must refresh the balances of its required items that have a source warehouse, creating a missing balance ([E-STK-LEDGER-011](/kb/rules/e-stk-ledger-1/#e-stk-ledger-011)). Order of steps: store the production-order reservation as a number; refresh the plan reservation without recalculating projected quantity; then recalculate and store projected quantity once from the resulting commitments, updating the modification time ([E-STK-LEDGER-011](/kb/rules/e-stk-ledger-1/#e-stk-ledger-011)).

#### INV-R-206 Subcontract component reservation
The subcontract-reserved figure of a component and reserve warehouse must be the sum over qualifying orders of max(sum of required quantity minus sum of supplied quantity, 0), with empty quantities as zero. The shortfall is floored per order, not per row ([E-STK-LEDGER-012](/kb/rules/e-stk-ledger-1/#e-stk-ledger-012)).
- Qualifying: supplied-component rows matching component and reserve warehouse, on a submitted order that is below 100 percent received and not Closed ([E-STK-LEDGER-012](/kb/rules/e-stk-ledger-1/#e-stk-ledger-012)).
- The source is the subcontracting order by default. For the older purchase-order flow it is the purchase order's supplied rows, and the order must use that flow ([E-STK-LEDGER-012](/kb/rules/e-stk-ledger-1/#e-stk-ledger-012)).
- When quantity writing is on (the default) the figure and the recalculated projected quantity are stored with modification times ([E-STK-LEDGER-012](/kb/rules/e-stk-ledger-1/#e-stk-ledger-012)).
- Returned quantities are not read separately ([E-STK-LEDGER-012](/kb/rules/e-stk-ledger-1/#e-stk-ledger-012)). See Do not copy for the older flow.

#### INV-R-207 Physical reservation figure
When stock reservation records change (also on an item merge and on deletion of a company's transactions), the balance's physically reserved figure must be set to the sum over submitted reservations of the item and warehouse with delivered below reserved of: reserved minus delivered minus transferred minus consumed; zero when none qualifies ([E-STK-LEDGER-013](/kb/rules/e-stk-ledger-1/#e-stk-ledger-013)). The modification time is updated; projected quantity is not touched ([E-STK-LEDGER-013](/kb/rules/e-stk-ledger-1/#e-stk-ledger-013)).

#### INV-R-208 Incremental balance writes and changed fields only
- When a balance is changed incrementally for a Standard Cost item, the write must also set stock value = actual quantity x standard rate, using the latest submitted company cost effective through today (newest creation first on ties). A missing cost gives value zero. Other methods leave value out of the incremental write ([E-STK-LEDGER-017](/kb/rules/e-stk-ledger-1/#e-stk-ledger-017)).
- A balance update must compare each proposed figure with the stored one and write only the differences, writing nothing when there are none; a missing balance is created first. A write recalculates projected quantity, clears cached balance data and stamps the modification time, without running record events ([E-STK-LEDGER-026](/kb/rules/e-stk-ledger-1/#e-stk-ledger-026)).

#### INV-R-209 Serial count correction (repair tool)
A repair action may reconcile balances of serial-tracked items (optionally one item) with the serial register ([E-STK-LEDGER-027](/kb/rules/e-stk-ledger-1/#e-stk-ledger-027), [E-STK-LEDGER-028](/kb/rules/e-stk-ledger-1/#e-stk-ledger-028)).
1. For each balance of such an item, correction = number of serial records of that item and warehouse that are not cancelled (any status) minus the balance's actual quantity ([E-STK-LEDGER-027](/kb/rules/e-stk-ledger-1/#e-stk-ledger-027)).
2. Valuation rate and company are read from a non-cancelled ledger entry of the pair, ordered by posting date only. The incoming rate is that valuation rate only when the correction is positive and history exists, otherwise zero; the company is zero when there is no history ([E-STK-LEDGER-027](/kb/rules/e-stk-ledger-1/#e-stk-ledger-027)).
3. A record is inserted even for a zero correction: a manual stock reconciliation ledger record with today as transaction date, posting date and time defaulting to now, the stock unit and blank voucher, line, serial and batch references. Validation and link checks are bypassed ([E-STK-LEDGER-028](/kb/rules/e-stk-ledger-1/#e-stk-ledger-028)).
4. A revaluation of the pair from that posting instant is requested ([E-STK-LEDGER-028](/kb/rules/e-stk-ledger-1/#e-stk-ledger-028)).

Effects: the inserted record stays unsubmitted and the balance is not updated directly; nothing reverses it ([E-STK-LEDGER-028](/kb/rules/e-stk-ledger-1/#e-stk-ledger-028)). See Do not copy and Open questions.

### 4.26 Ledger entry validation

These requirements add to INV-R-048 to INV-R-053.

#### INV-R-210 Order of ledger entry validation
On submission of a ledger entry the system must combine posting date and time into the posting instant and then check, in this order: required fields, batch expiry, warehouse availability and company; then replace a missing posting time or the value 00:0 with midnight; resolve the fiscal year; check for a group warehouse; check the back-dating control; check later adjustment entries; validate dimension balances; validate serial dimensions ([E-STK-LEDGER-034](/kb/rules/e-stk-ledger-1/#e-stk-ledger-034)). None of the required field, batch expiry, warehouse, fiscal year, group warehouse or posting order steps is skipped for entries marked cancelled ([E-STK-LEDGER-034](/kb/rules/e-stk-ledger-1/#e-stk-ledger-034)).

#### INV-R-211 Required content and quantity
The system must refuse a ledger entry lacking, checked in this order and stopping at the first: warehouse, posting date, voucher type, voucher number, company; each refusal names the field ([E-STK-LEDGER-035](/kb/rules/e-stk-ledger-1/#e-stk-ledger-035)). It must then refuse a zero or missing quantity on any voucher type other than Stock Reconciliation ([E-STK-LEDGER-036](/kb/rules/e-stk-ledger-1/#e-stk-ledger-036)).

#### INV-R-212 Batch expiry at the ledger
For a batch stored on the ledger entry itself, the system must refuse the movement when the batch expiry is before the posting date, naming batch and item. No expiry, or posting on the expiry day, passes ([E-STK-LEDGER-037](/kb/rules/e-stk-ledger-1/#e-stk-ledger-037)).

| Exempt from this check | Rules |
| --- | --- |
| Voucher type Stock Entry | ([E-STK-LEDGER-037](/kb/rules/e-stk-ledger-1/#e-stk-ledger-037)) |
| Negative Purchase Receipt and Purchase Invoice movements | ([E-STK-LEDGER-037](/kb/rules/e-stk-ledger-1/#e-stk-ledger-037)) |
| Positive Delivery Note and Sales Invoice movements | ([E-STK-LEDGER-037](/kb/rules/e-stk-ledger-1/#e-stk-ledger-037)) |

Batches held in a linked bundle are not read by this check ([E-STK-LEDGER-037](/kb/rules/e-stk-ledger-1/#e-stk-ledger-037)); they are screened as in INV-R-089.

#### INV-R-213 Warehouse eligibility at the ledger
Every ledger entry must be refused when its warehouse is disabled (naming the warehouse) ([E-STK-LEDGER-161](/kb/rules/e-stk-ledger-2/#e-stk-ledger-161)), belongs to a company other than the entry's company (a warehouse without a company passes; an entry without a company fails against an owned warehouse) ([E-STK-LEDGER-159](/kb/rules/e-stk-ledger-2/#e-stk-ledger-159)), or is a group warehouse (asking for a leaf, naming the item when known) ([E-STK-LEDGER-160](/kb/rules/e-stk-ledger-2/#e-stk-ledger-160)).

#### INV-R-214 Fiscal year of an entry
The fiscal year must be resolved from posting date and company even when the entry already names one. Candidates are enabled years assigned to the company or to no company, company-assigned first, then latest start date first; the first whose range includes the posting date wins. An empty year is filled and a different supplied year is overwritten. When none covers the date the entry must be refused with the date and company ([E-STK-LEDGER-038](/kb/rules/e-stk-ledger-1/#e-stk-ledger-038)).

#### INV-R-215 Posting instant and default stock unit
- The posting instant is the posting date combined with the time; a time given as a duration keeps only its clock part (whole days are discarded). Missing values are not supplied by this step ([E-STK-LEDGER-170](/kb/rules/e-stk-ledger-2/#e-stk-ledger-170)).
- The default stock unit must be the configured one; when none is configured, the first existing of Nos, its system-language translation and its user-language translation, else none ([E-STK-LEDGER-171](/kb/rules/e-stk-ledger-2/#e-stk-ledger-171)).

#### INV-R-216 Tracking flags on live entries
For each non-cancelled ledger entry the system must compare the serial and batch flags carried with the item's current flags, separately, and write only those that differ ([E-STK-LEDGER-047](/kb/rules/e-stk-ledger-1/#e-stk-ledger-047)). The check runs at the end of bundle finalisation for active entries (INV-R-313) ([E-STK-LEDGER-397](/kb/rules/e-stk-ledger-4/#e-stk-ledger-397)).

### 4.27 Negative stock per stock dimension

#### INV-R-217 Current shortage in a checked dimension
For an active issue carrying dimensions that have the negative stock check enabled, the system must compute closing = available + movement, where available is the sum of matching movements through the posting instant inclusive (zero when none), matched on item, active status, warehouse, company and every populated checked dimension. The result is rounded at float precision (2 when unset) with the system rounding method. A negative result must be refused. Otherwise later balances are checked at once unless deferred ([E-STK-LEDGER-041](/kb/rules/e-stk-ledger-1/#e-stk-ledger-041)).

#### INV-R-218 Later dimension balances
The system must then walk strictly later movements of the same match, grouped by posting instant, voucher type and number and ordered by instant then earliest creation. Next balance = rounded(previous balance + group quantity); the first negative result must be refused ([E-STK-LEDGER-042](/kb/rules/e-stk-ledger-1/#e-stk-ledger-042)).
- A check run at once starts from the balance including the current movement. A deferred check, run after all of the voucher's entries are posted (unless the caller defers further), restarts from the posted sum through the instant without adding the movement again; it applies only to non-cancelled negative movements ([E-STK-LEDGER-042](/kb/rules/e-stk-ledger-1/#e-stk-ledger-042)).

The refusal must state the absolute shortfall, item, warehouse, each dimension and value, the posting date and time and the voucher ([E-STK-LEDGER-043](/kb/rules/e-stk-ledger-1/#e-stk-ledger-043)).

#### INV-R-219 Serial dimensions must match the receipt
For an active, negative movement of a serial item with configured dimensions, each serial (from the bundle, or from typed serial text split at commas and newlines, trimmed, blanks dropped, when the bundle gives none) must have the same dimension values as its latest receipt; unset values count as equal. For the first serial that differs, the issue must be refused listing every differing dimension with expected and actual value. Serials with no receipt found are not compared ([E-STK-LEDGER-044](/kb/rules/e-stk-ledger-1/#e-stk-ledger-044)).
The latest receipt is the newest positive, non-cancelled movement of the item at or before the entry instant (newest posting, then creation) that holds the serial, searched without warehouse or company filter ([E-STK-LEDGER-045](/kb/rules/e-stk-ledger-1/#e-stk-ledger-045)).

### 4.28 Stock enquiries and scanning

#### INV-R-220 Stock balance at a past instant
The enquiry must require read permission on the item; a missing date or time defaults to now; a dimension key that is not a configured dimension must be refused, and each supplied dimension filters the preceding entry ([E-STK-LEDGER-142](/kb/rules/e-stk-ledger-2/#e-stk-ledger-142)).
- The result is the quantity of the preceding ledger entry, or zero. With valuation requested it also returns the rate (quantity and rate both zero when there is no entry) ([E-STK-LEDGER-143](/kb/rules/e-stk-ledger-2/#e-stk-ledger-143)).
- With valuation and serials both requested it returns the serials held at the instant: movements of the pair through the instant in posting then creation order, each serial counted +1 on receipt and -1 otherwise, positive counts kept; stock reservations are ignored, serials on unconsolidated point-of-sale invoices (net of returns) excluded, the current warehouse of the serial not filtered and dimension filters not applied. The list is newline separated, empty when none, and absent when there is no ledger entry at all ([E-STK-LEDGER-143](/kb/rules/e-stk-ledger-2/#e-stk-ledger-143)).

#### INV-R-221 Current quantity enquiries
- One item: require read permission on the item and, when a warehouse is given, user permission on that warehouse (a blank or missing document is denied). Sum actual quantity over all warehouses, the given leaf, or a group with all its descendants; an empty sum stays empty rather than zero ([E-STK-LEDGER-144](/kb/rules/e-stk-ledger-2/#e-stk-ledger-144)).
- Many items: an empty request returns an empty result without a permission check; otherwise require item read permission and return totals per item and requested warehouse (group includes descendants), omitting combinations with no balance ([E-STK-LEDGER-145](/kb/rules/e-stk-ledger-2/#e-stk-ledger-145)).

#### INV-R-222 Historical stock value enquiry
Stock value at a date must be the sum of value differences of non-cancelled entries with posting date on or before it (default today; posting time ignored), optionally for one item and company and for a set of warehouses, where each group adds all its descendants and duplicates are removed. No warehouse, or an empty list, means all warehouses. The sum is zero when empty ([E-STK-LEDGER-139](/kb/rules/e-stk-ledger-2/#e-stk-ledger-139)).

#### INV-R-223 Scan resolution
A scanned text must be resolved by the first match of: item barcode (barcode, item, unit); serial number (serial, item, batch); batch (batch, item); enabled warehouse (warehouse only); else an empty result. A batch of a serial-tracked item must be refused, asking for a serial scan. Barcode, serial and batch lookups apply no disabled filter. Matches are cached ([E-STK-LEDGER-168](/kb/rules/e-stk-ledger-2/#e-stk-ledger-168)).
An item result must carry the item's batch and serial flags; when a transaction context is given, a default warehouse is added only when one can be selected ([E-STK-LEDGER-169](/kb/rules/e-stk-ledger-2/#e-stk-ledger-169)).

### 4.29 Incoming rate lookup for a new line

These requirements add to INV-R-060 and INV-R-067.

#### INV-R-224 Lookup order
The rate proposed for a movement must be found in this order.
1. Standard Cost: the latest submitted company cost effective through the posting date (today when no date), newest creation on ties, zero kept; this comes before any serial or batch pricing. A missing cost falls through to step 4 ([E-STK-LEDGER-151](/kb/rules/e-stk-ledger-2/#e-stk-ledger-151)).
2. Tracked pricing, unless the item is serial tracked with per-serial pricing off (which skips serial and batch) ([E-STK-LEDGER-151](/kb/rules/e-stk-ledger-2/#e-stk-ledger-151)) or tracked processing is suppressed. With a bundle: serial pricing, then batch pricing when allowed. Without a bundle: typed serial text, then a direct batch when allowed. The result is returned as is, with no general fallback and no missing-rate refusal. A bundle whose item passes neither tracking test goes on to step 3 ([E-STK-LEDGER-153](/kb/rules/e-stk-ledger-2/#e-stk-ledger-153)).
3. Ordinary pricing: the latest non-cancelled entry of the pair through the posting instant (instant then creation, excluding a referenced entry). FIFO and LIFO average the stored queue (INV-R-226); Moving Average uses the recorded rate. Zero is kept ([E-STK-LEDGER-154](/kb/rules/e-stk-ledger-2/#e-stk-ledger-154)).
4. Only when nothing is found: the general fallback chain of INV-R-067 ([E-STK-LEDGER-154](/kb/rules/e-stk-ledger-2/#e-stk-ledger-154)).

Without a posting date, step 3 searches before 1900-01-01 and finds nothing, and step 4 reads the latest entry with no time bound ([E-STK-LEDGER-154](/kb/rules/e-stk-ledger-2/#e-stk-ledger-154)).

#### INV-R-225 When batch pooling suppresses batch pricing
The batches considered are the named batch, replaced by the bundle's batches when there is a bundle. Batch pricing is skipped for Standard Cost always, and when the global pooled-valuation setting is on and no batch in the list is marked for individual valuation; one marked batch overrides the setting. The method is otherwise not considered, so the setting also suppresses unmarked FIFO and LIFO batches ([E-STK-LEDGER-152](/kb/rules/e-stk-ledger-2/#e-stk-ledger-152)).

#### INV-R-226 Rate from a queue
For a non-negative requested quantity the rate is total value over total quantity of all layers; for a negative quantity, the average of only the layers that a withdrawal of that absolute quantity would remove (LIFO for that method, FIFO otherwise; no outgoing rate and no return preference). Demand beyond the queue is added at the last consumed rate, so the average covers the whole demand. Near-zero tests apply before dividing, and a zero total quantity gives zero ([E-STK-LEDGER-157](/kb/rules/e-stk-ledger-2/#e-stk-ledger-157)).

#### INV-R-227 Typed serial list checks
Typed serial text must be trimmed, commas treated as line breaks, empty parts skipped and each part trimmed, keeping order. A repeated serial must be refused naming the first duplicate. When a non-zero quantity is given and the count differs from its absolute value, the list must be refused with the required count and item ([E-STK-LEDGER-158](/kb/rules/e-stk-ledger-2/#e-stk-ledger-158)).

#### INV-R-228 Rate of a cancellation without a stored rate
When a reversal needs a rate that was not supplied (outgoing rate when the negated quantity is negative, incoming rate when positive; the other rate is set to zero), it must be the absolute value of value difference over quantity of the newest entry, by creation, of the same item, voucher type, number and line, without filtering warehouse or cancellation; zero when there is no history or its quantity is zero ([E-STK-LEDGER-164](/kb/rules/e-stk-ledger-2/#e-stk-ledger-164)).

### 4.30 Revaluation requests: settings, execution and follow-up

These requirements add to INV-R-074 to INV-R-079.

#### INV-R-229 Parallel reposting settings
Saving the settings must switch parallel reposting off when item-based reposting is off. When parallel stays on and the worker count is empty or zero it must be set to 4; otherwise kept ([E-STK-LEDGER-029](/kb/rules/e-stk-ledger-1/#e-stk-ledger-029)).

#### INV-R-230 Converting voucher requests to item requests
An action, limited to users with write permission on the settings, must ([E-STK-LEDGER-031](/kb/rules/e-stk-ledger-1/#e-stk-ledger-031), [E-STK-LEDGER-032](/kb/rules/e-stk-ledger-1/#e-stk-ledger-032)):
1. Select all submitted voucher-based requests that are Queued or In Progress.
2. Read ledger rows by their voucher numbers alone (no cancellation or type filter) and keep the earliest posting date per item and warehouse.
3. Submit one request per pair: basis item and warehouse, status Queued, the warehouse's company, that date, time 00:00:01, negative stock allowed ([E-STK-LEDGER-032](/kb/rules/e-stk-ledger-1/#e-stk-ledger-032)).
4. Mark every selected original Skipped, even with no ledger match, switch item-based reposting on and notify the user ([E-STK-LEDGER-031](/kb/rules/e-stk-ledger-1/#e-stk-ledger-031)).

The switch and the status changes are direct writes: settings save checks do not run, so parallel settings are not normalised ([E-STK-LEDGER-031](/kb/rules/e-stk-ledger-1/#e-stk-ledger-031)). Without settings write permission the action must be refused ([E-STK-LEDGER-031](/kb/rules/e-stk-ledger-1/#e-stk-ledger-031)).

#### INV-R-231 Request input normalisation
A voucher-based request must have item and warehouse cleared; other bases keep them. Negative stock must always be allowed on a request, even when it was switched off on input ([E-STK-LEDGER-106](/kb/rules/e-stk-ledger-1/#e-stk-ledger-106)).

#### INV-R-232 No revaluation inside a closed stock closing
A request must be refused when its posting date is on or before the end of the latest submitted, completed, company-wide stock closing that ends by the last submitted period closing cutoff, linking the closing and date ([E-STK-LEDGER-102](/kb/rules/e-stk-ledger-1/#e-stk-ledger-102)). In the normal check order the period closing refusal fires first, so this one is not expected to be reached ([E-STK-LEDGER-102](/kb/rules/e-stk-ledger-1/#e-stk-ledger-102)).

#### INV-R-233 Conflict with closed downstream documents
The system must look for a non-cancelled ledger row of the company at or after the posting instant, matching a requested pair, whose date lies in an enabled accounting period of the company that closes its document type, excluding periods whose exempt role the user holds. The source voucher number is excluded whatever its type. Any one conflict is returned, in no defined order ([E-STK-LEDGER-104](/kb/rules/e-stk-ledger-1/#e-stk-ledger-104)).

#### INV-R-234 Accounting-only request de-duplication
A submitted, Queued, accounting-only voucher request with a parent reference, matching the voucher type and number, must be marked Skipped only when its parent request is Completed; otherwise it stays Queued ([E-STK-LEDGER-114](/kb/rules/e-stk-ledger-1/#e-stk-ledger-114)).

#### INV-R-235 Recalculating source rates before replay
For a flagged purchase receipt or purchase invoice the worker must, before rebuilding, recalculate each line's valuation rate from the source document (for an internal supplier the transfer's sales incoming rates are set first, in memory only) and save only the item line rates, not the voucher. This runs on the accounting-only path too and is repeated on every restart, as no progress marker records it ([E-STK-LEDGER-119](/kb/rules/e-stk-ledger-1/#e-stk-ledger-119)).

#### INV-R-236 What a request replays
A voucher-based request replays from its voucher type and number; otherwise from the item and warehouse list, using a saved list only when it has more than one row and else a single entry built from the request's pair and timing. Negative stock, landed cost and zero-rate flags are passed unchanged. Accounting-only requests do not replay stock ([E-STK-LEDGER-125](/kb/rules/e-stk-ledger-2/#e-stk-ledger-125)).

#### INV-R-237 Routing the accounting replay
No accounting is replayed when perpetual inventory is off for the company (an empty setting is off; a missing company means the default company) ([E-STK-LEDGER-126](/kb/rules/e-stk-ledger-2/#e-stk-ledger-126)).
- An accounting-only voucher request replays that one voucher directly with posting date and company ([E-STK-LEDGER-126](/kb/rules/e-stk-ledger-2/#e-stk-ledger-126)).
- Item and warehouse work that includes stock queues separate accounting requests when separate accounting reposting is enabled; all other work replays accounting directly ([E-STK-LEDGER-126](/kb/rules/e-stk-ledger-2/#e-stk-ledger-126)).

#### INV-R-238 Which vouchers have accounting replayed
Affected vouchers are the directly dependent ones followed by those recorded in the replay's progress data, without removing duplicates between the two lists ([E-STK-LEDGER-127](/kb/rules/e-stk-ledger-2/#e-stk-ledger-127)).
- The future-ledger search applies the item set and the warehouse set independently from the request posting instant. For a voucher request they come from the source document's item and packed rows (plus source and target warehouses for a stock entry) and its pairs; otherwise from the request's item list ([E-STK-LEDGER-127](/kb/rules/e-stk-ledger-2/#e-stk-ledger-127)).
- An upper bound is used only when perpetual inventory is on, the pair list is non-empty and every pair has a saved coverage end; it is the latest of those ends ([E-STK-LEDGER-127](/kb/rules/e-stk-ledger-2/#e-stk-ledger-127)).

#### INV-R-239 Child accounting requests
For each affected voucher that does not already have a submitted Queued accounting-only request under this parent, one must be submitted with company, voucher type and number, the accounting-only flag and the parent reference, ignoring permissions; its basis is the voucher, so posting date and time come from the voucher ([E-STK-LEDGER-137](/kb/rules/e-stk-ledger-2/#e-stk-ledger-137)).
- A failure for one voucher is collected and logged on the parent; the others and the parent continue ([E-STK-LEDGER-137](/kb/rules/e-stk-ledger-2/#e-stk-ledger-137)).
- Each child passes normal request validation, so closed periods and freezes make it fail ([E-STK-LEDGER-137](/kb/rules/e-stk-ledger-2/#e-stk-ledger-137)).
- Only an existing Queued child prevents creation; a resumed parent may queue a second child for a voucher whose child already ran or failed ([E-STK-LEDGER-137](/kb/rules/e-stk-ledger-2/#e-stk-ledger-137)). See Do not copy.

#### INV-R-240 Failure notification
When a request fails outside tests with a non-recoverable error and a default outgoing mail account is enabled, the system must mail all enabled users (not the administrator account) of the configured role, or Stock Manager when blank, linking the request and asking them to fix and restart. The error trace is not in the mail ([E-STK-LEDGER-128](/kb/rules/e-stk-ledger-2/#e-stk-ledger-128)).

#### INV-R-241 Restarting and manual dispatch
- Bulk restart must require write permission on the request type before reading anything, restart only Failed entries and skip the others; each restart rechecks the stored state and write permission on that request, and refuses otherwise. An error can stop the batch part way ([E-STK-LEDGER-113](/kb/rules/e-stk-ledger-1/#e-stk-ledger-113)).
- Manual site-wide dispatch must require write permission. When time limits are off or today is the exempt weekday it may run at any time; otherwise only inside the window, both ends included, wrapping overnight when start is after end, and always when start equals end. Outside it the call returns false and points to the settings. Inside, the parallel or serial dispatcher is started according to the setting and the call returns true even if no scheduled job matches ([E-STK-LEDGER-136](/kb/rules/e-stk-ledger-2/#e-stk-ledger-136)).

#### INV-R-242 Continuous parallel batches
Parallel entries must be dispatched as long-running jobs identified by the request, de-duplicated, with a timeout of 1800 seconds. With continuation on, the parallel dispatcher is queued again when a job ends, even on failure. Direct execution does not continue ([E-STK-LEDGER-131](/kb/rules/e-stk-ledger-2/#e-stk-ledger-131)).

#### INV-R-243 Retention of finished requests
Log clearing must delete only Completed or Skipped requests created strictly before now minus the retention days (the registered retention is 60; 90 only when none is given). In batches of 1000 it permanently deletes their attached files and linked comments, versions, to-dos, shares, view logs, follows and notifications, then the request rows, without running deletion hooks ([E-STK-LEDGER-094](/kb/rules/e-stk-ledger-1/#e-stk-ledger-094)).

#### INV-R-244 Guard on freezing dates with pending work
Setting a freeze must be refused while a submitted Queued or In Progress request is dated on or before the freeze date: for a company's accounts freeze (that company) when it changes and is set, and for the stock freeze (all companies) whenever set, telling the user to retry after processing. Stock closing uses the same test without refusing here ([E-STK-LEDGER-166](/kb/rules/e-stk-ledger-2/#e-stk-ledger-166)).

### 4.31 Ledger health audit

This audit adds to the settings entry for the weekly valuation audit.

#### INV-R-245 Audit scope and exclusions
The audit must use the current fiscal year (enabled, containing today, company-linked years first, then later start) and skip a company that has none. From the year start it checks each distinct company, item and warehouse with non-cancelled rows; quantity comparisons use float precision (3 when unset) and amounts use stock value precision ([E-STK-LEDGER-061](/kb/rules/e-stk-ledger-1/#e-stk-ledger-061)).
A pair must be skipped while a submitted Queued or In Progress request of the company covers it, either directly or through the rows of a voucher request that is not accounting-only. Failed requests do not suppress a pair ([E-STK-LEDGER-062](/kb/rules/e-stk-ledger-1/#e-stk-ledger-062)).

#### INV-R-246 Expected running figures
For each pair the audit must start running quantity and value from the latest active entry strictly before the start (zero when none) and walk active entries in posting then creation order ([E-STK-LEDGER-063](/kb/rules/e-stk-ledger-1/#e-stk-ledger-063)).
1. Add the entry's quantity and value difference (issues also get consumption rate = value change / quantity change).
2. A reconciliation entry with no direct batch, no bundle and no adjustment flag replaces the running quantity with the counted quantity of its line, or the recorded balance when that is empty. Its value change is still added.
3. Record: quantity gap = recorded minus expected; value gap = running value minus recorded stock value; rate gap = valuation rate minus recorded value divided by recorded quantity, empty when quantity or value per unit is zero ([E-STK-LEDGER-063](/kb/rules/e-stk-ledger-1/#e-stk-ledger-063)).

### 4.32 Expected valuation replay

The system must be able to recompute, from the ledger alone, what a pair should hold: quantity, value and rate after every entry. The weekly audit, the comparison adjustment (section 4.33) and point-in-time holdings use this replay. It does not change stored data.

#### INV-R-247 Replay reading and order
- Settings are read once per run. Requested pairs are read in groups of 100, through an optional end date inclusive; pairs are visited in request order, a pair without entries is skipped and the company of its first entry is used for the whole pair ([E-STK-LEDGER-185](/kb/rules/e-stk-ledger-2/#e-stk-ledger-185)).
- Only non-cancelled entries of the exact pair are read, whatever their document status, ordered by posting instant then creation, with identity, voucher, quantity, rate, value, tracking, adjustment and dimension fields ([E-STK-LEDGER-205](/kb/rules/e-stk-ledger-2/#e-stk-ledger-205)).
- Each pair starts from empty holdings unless the caller supplies some, even when an end date is given; there is no opening balance. Entries are valued one at a time and a caller may stop early; a single-pair call returns all entry and expected-value pairs, or an empty list ([E-STK-LEDGER-185](/kb/rules/e-stk-ledger-2/#e-stk-ledger-185)).
- Holdings at an instant are built by reading through the calendar date, keeping entries at or before the instant (inclusive), dropping the excluded voucher number whatever its type, and replaying the rest. The result is item, warehouse, holdings, the last kept ledger entry and valuation details using the first kept entry's company; a pair with nothing left is omitted ([E-STK-LEDGER-186](/kb/rules/e-stk-ledger-2/#e-stk-ledger-186)).

#### INV-R-248 Context loaded for a replay
The replay must load, for the pairs read: bundle lines (in groups of 1000 parents, ordered by parent and line, with serial, batch, quantity and incoming rate), direct and bundled batch names, and only those batches marked for individual valuation; reconciliation lines referenced by entries (quantity, rate, current rate, full-count switch); adjustment vouchers, their lines and the last ledger entry of each voucher, item and warehouse; item and company methods; purchase-return rates; and standard rates only for entries that resolve to Standard Cost. Missing batch identifiers are not added to the set ([E-STK-LEDGER-195](/kb/rules/e-stk-ledger-2/#e-stk-ledger-195), [E-STK-LEDGER-206](/kb/rules/e-stk-ledger-2/#e-stk-ledger-206), [E-STK-LEDGER-207](/kb/rules/e-stk-ledger-2/#e-stk-ledger-207), [E-STK-LEDGER-208](/kb/rules/e-stk-ledger-2/#e-stk-ledger-208)). A voucher of another type with a matching number is not an adjustment ([E-STK-LEDGER-207](/kb/rules/e-stk-ledger-2/#e-stk-ledger-207)).

#### INV-R-249 Tolerances, method and lot eligibility
- Quantity tolerance = 1 / 10^float precision (3 when unset or zero); value tolerance = 1 / 10^currency precision of the ledger stock value. Configured dimensions and the pooled-valuation setting are read once per run ([E-STK-LEDGER-194](/kb/rules/e-stk-ledger-2/#e-stk-ledger-194)).
- The valuation method of an item in a company is the item's, else the company's, else the stock settings', else FIFO; an empty value moves to the next ([E-STK-LEDGER-196](/kb/rules/e-stk-ledger-2/#e-stk-ledger-196)). This differs from INV-R-014 when a company has no method (see Do not copy).
- Serial items with per-serial pricing off pool everything. Batch valuation is also off for Moving Average with global pooled valuation on. Otherwise a batch is priced separately only when it is in the loaded individually valued set ([E-STK-LEDGER-197](/kb/rules/e-stk-ledger-2/#e-stk-ledger-197)).
- An entry is valued in the pool when the item is serial tracked with per-serial pricing off, or when it has no bundle, no typed serials and no individually valued direct batch. A pooled Moving Average entry has its balance recomputed as a whole; a pooled FIFO or LIFO entry takes its rate from the queue; other entries get neither treatment ([E-STK-LEDGER-200](/kb/rules/e-stk-ledger-2/#e-stk-ledger-200)).

#### INV-R-250 Which movements an entry is split into
An entry of an all-pooled item gives one movement of its absolute quantity at its incoming rate, replaced by the reconciliation line's rate when available for a reconciliation. Otherwise the first available representation is used: each bundle line (absolute quantity, rate, batch, serial); else one unit per typed serial (split at commas and newlines, trimmed, blanks dropped) at the incoming rate; else one movement of the absolute quantity with the direct batch ([E-STK-LEDGER-201](/kb/rules/e-stk-ledger-2/#e-stk-ledger-201)).

#### INV-R-251 Purchase return preferred rate in replay
Only FIFO and LIFO items outside all-pooled serial mode use a return preference, for negative entries of purchase receipt, purchase invoice and subcontracting receipt returns that name an original ([E-STK-LEDGER-202](/kb/rules/e-stk-ledger-2/#e-stk-ledger-202)).
1. Find the original line through the return line's link; the original is matched among non-cancelled positive entries of the original voucher type and number, same item and warehouse, in posting then creation order, keeping the first incoming rate ([E-STK-LEDGER-202](/kb/rules/e-stk-ledger-2/#e-stk-ledger-202), [E-STK-LEDGER-203](/kb/rules/e-stk-ledger-2/#e-stk-ledger-203)).
2. When the original line is known only its exact match counts, with no broader fallback; without a line link the voucher-level match is used. A rate of zero is a valid preference ([E-STK-LEDGER-203](/kb/rules/e-stk-ledger-2/#e-stk-ledger-203)).

#### INV-R-252 Order of valuing one entry
Each entry takes the first matching branch ([E-STK-LEDGER-187](/kb/rules/e-stk-ledger-2/#e-stk-ledger-187)).
1. Entry of an Adjustment Entry reconciliation: the adjustment replay (INV-R-261).
2. Else Standard Cost item: the standard cost replay (INV-R-260).
3. Else snapshot the carried value, the unrounded holding value and the entry's ledger rate, then: balance reset; else a zero-quantity entry flagged as adjustment changes no holdings and is labelled a write-off; else receipt when positive; else issue when negative; else holdings unchanged, labelled incoming rate.
4. Apply the closing rounding rules (INV-R-258) and publish (INV-R-259).

The entry's ledger rate is the absolute value of value change over movement, zero for a zero movement; it is stored before the entry is applied ([E-STK-LEDGER-180](/kb/rules/e-stk-ledger-2/#e-stk-ledger-180), [E-STK-LEDGER-438](/kb/rules/e-stk-ledger-4/#e-stk-ledger-438)).

#### INV-R-253 Balance reset
A reconciliation entry sets the balance outright only when it is not flagged as adjustment, has no direct batch and no dimension value. For a serial item with per-serial pricing off and without batches it does so even with a bundle or typed serials, except when it counts selected serials only (bundle present, line found and full count off). For every other item it must also have neither bundle nor typed serials; otherwise it is replayed as lot movements ([E-STK-LEDGER-437](/kb/rules/e-stk-ledger-4/#e-stk-ledger-437)).
- Quantity and rate come from the reconciliation line; a negative movement with bundle or serials uses the line's current rate; without a line, the entry's own balance quantity and rate. Missing values are zero ([E-STK-LEDGER-439](/kb/rules/e-stk-ledger-4/#e-stk-ledger-439)).
- Only the pool is replaced: a moving average takes the quantity and rate, a queue becomes one layer and remembers a non-zero rate. Batch and serial lots, including serials issued before receipt, stay and still count ([E-STK-LEDGER-439](/kb/rules/e-stk-ledger-4/#e-stk-ledger-439), [E-STK-LEDGER-504](/kb/rules/e-stk-ledger-4/#e-stk-ledger-504)).

#### INV-R-254 Routing and labels of movements
A movement naming a serial goes to the serial lot; else one with an individually valued batch goes to that batch lot; else to the pool. A receipt uses the movement's rate (label: incoming rate). An issued serial is labelled with its receipt rate, or fallback when not on hand; an issued batch is batch average, or fallback without positive quantity. A pool issue takes the purchase return rate when one exists, even zero (label: return rate), else is labelled with FIFO, LIFO or moving average when pool quantity was positive, else fallback. Distinct labels are joined once each in order of occurrence ([E-STK-LEDGER-440](/kb/rules/e-stk-ledger-4/#e-stk-ledger-440)).

#### INV-R-255 Pool arithmetic in replay
The holdings are one pool (queue for FIFO or LIFO, else moving average), batch quantities and values, and one receipt rate per held or prematurely issued serial. Total quantity = pool + batch quantities + held serials - short serials; total value = pool value + batch values + held rates - short rates ([E-STK-LEDGER-179](/kb/rules/e-stk-ledger-2/#e-stk-ledger-179)).

| Operation | Rule | Rules |
| --- | --- | --- |
| Average receipt | If stock goes from zero or below to zero or above, the rate is replaced; else weighted average (old quantity x old rate + received x rate) / new quantity when the result is positive; a remaining shortage keeps a non-zero old rate, else takes the receipt rate | ([E-STK-LEDGER-173](/kb/rules/e-stk-ledger-2/#e-stk-ledger-173)) |
| Average issue | Value = issued quantity x pool rate, any preferred rate ignored. Setting a balance replaces both; clearing zeroes quantity and keeps the rate | ([E-STK-LEDGER-174](/kb/rules/e-stk-ledger-2/#e-stk-ledger-174)) |
| Layer receipt | A tail that is not positive is netted and takes the new rate only if the result is positive (exactly filling a shortage leaves a zero layer at the old rate); else merge an equal tail rate or append. A non-zero rate is remembered | ([E-STK-LEDGER-176](/kb/rules/e-stk-ledger-2/#e-stk-ledger-176)) |
| Layer pick | The first layer in consumption order with exactly the preferred rate (zero counts); else newest for LIFO, oldest otherwise | ([E-STK-LEDGER-177](/kb/rules/e-stk-ledger-2/#e-stk-ledger-177)) |
| Layer issue | While demand is positive: seed an empty queue with a zero layer at the preferred or remembered rate; reduce or remove the picked layer (a negative layer increases demand); if layers run out append a negative layer at the preferred or last removed rate. Value = value before minus value after | ([E-STK-LEDGER-178](/kb/rules/e-stk-ledger-2/#e-stk-ledger-178)) |

#### INV-R-256 Unpriced issue and empty pool
- The estimate rate is the warehouse average (value / quantity) only when both are positive; else the first non-zero of the last valuation rate or pool rate; else the entry's ledger rate ([E-STK-LEDGER-180](/kb/rules/e-stk-ledger-2/#e-stk-ledger-180)).
- Before a pool issue, when quantity is not positive and no rate is remembered, zero units are first received at the preferred rate or that estimate, then the issue runs with the preferred rate ([E-STK-LEDGER-181](/kb/rules/e-stk-ledger-2/#e-stk-ledger-181)).

#### INV-R-257 Batch lots, serials, reset and write-off
- Batch: a missing lot starts at zero; a receipt adds units and incoming value; an issue uses the lot average when its starting quantity was positive, else the warehouse fallback; the whole lot is deleted when the remaining absolute quantity is below 1e-9 (exactly 1e-9 is kept) ([E-STK-LEDGER-182](/kb/rules/e-stk-ledger-2/#e-stk-ledger-182)).
- Serial: a receipt first cancels a short record of that serial without creating a holding, else stores its rate; an issue removes the holding, or records a short serial at the fallback rate and reports failure ([E-STK-LEDGER-183](/kb/rules/e-stk-ledger-2/#e-stk-ledger-183)).
- Full reset rebuilds the pool, clears batches, both serial maps and the carried value. Residual write-off clears the pool and keeps batches of absolute quantity at least 1e-9 and the serial maps. Neither clears the remembered rates ([E-STK-LEDGER-184](/kb/rules/e-stk-ledger-2/#e-stk-ledger-184)).

#### INV-R-258 Closing rounding after an ordinary entry
- When the absolute total quantity is strictly below the quantity tolerance: empty the pool (a moving average keeps its rate, a queue its last rate), drop batch lots below 1e-9, keep larger lots and serial maps, set carried value to zero. Append the write-off label when absolute (previous carried + raw value change) is at or above the value tolerance, unless the basis is already exactly that label. Value difference = minus the previous carried value ([E-STK-LEDGER-441](/kb/rules/e-stk-ledger-4/#e-stk-ledger-441)).
- Otherwise, a balance reset or a pooled Moving Average entry takes round(raw holding value); a moving average pool that alone holds the whole non-zero quantity then gets rate = carried / quantity. Every other entry takes round(previous carried + raw value after - raw value before), at currency precision; the pool rate is not adjusted ([E-STK-LEDGER-442](/kb/rules/e-stk-ledger-4/#e-stk-ledger-442)).

#### INV-R-259 Published result
The result holds total quantity, carried value, value difference (carried minus carried before), rate and basis label. A queue-rated entry with non-zero pool quantity equal to total quantity uses the unrounded pool value / pool quantity; else carried / total quantity when non-zero; at zero quantity the previous rate is kept. Queue value is summed layer by layer. Queue rating applies only to pooled FIFO or LIFO entries and adjustment resets ([E-STK-LEDGER-193](/kb/rules/e-stk-ledger-2/#e-stk-ledger-193)).

#### INV-R-260 Standard cost replay
The rate is the standard rate effective on the posting date: the latest submitted cost on or before it, later creation winning an equal date, zero without history ([E-STK-LEDGER-192](/kb/rules/e-stk-ledger-2/#e-stk-ledger-192), [E-STK-LEDGER-204](/kb/rules/e-stk-ledger-2/#e-stk-ledger-204)). New quantity = the reconciliation line's counted quantity (without a line, the entry's balance quantity) for a balance reset without bundle, else previous pool quantity + movement. Carried value = round(quantity x rate) and value difference = carried minus previous. Serial and batch identities are ignored and no write-off test applies ([E-STK-LEDGER-192](/kb/rules/e-stk-ledger-2/#e-stk-ledger-192)).

#### INV-R-261 Adjustment Entry replay
- All entries of one adjustment voucher for an item and warehouse except the last are accepted as recorded (carried value = the entry's stock value; its quantity, difference, value and rate published as counted out) without touching pool, lots or remembered rate ([E-STK-LEDGER-189](/kb/rules/e-stk-ledger-2/#e-stk-ledger-189)).
- At the last entry the opening carried value is its stock value minus its value difference; all holdings are cleared (the remembered rate is kept) and the voucher's lines for the pair are counted in, in line order, at the line's rate: one unit per serial (into the pool for Standard Cost or all-pooled items, else serial lots); else into the batch lot for an individually valued batch outside Standard Cost; else into the pool when the quantity is non-zero ([E-STK-LEDGER-189](/kb/rules/e-stk-ledger-2/#e-stk-ledger-189), [E-STK-LEDGER-190](/kb/rules/e-stk-ledger-2/#e-stk-ledger-190)).
- After each line: carried = round(raw value) for Standard Cost, else round(carried + raw value change). Finally a moving average pool holding the whole quantity is synchronised to the carried value. No write-off test applies ([E-STK-LEDGER-190](/kb/rules/e-stk-ledger-2/#e-stk-ledger-190)).

### 4.33 Comparison adjustment (Adjustment Entry)

An Adjustment Entry is a stock reconciliation that rebuilds a pair's ledger balance to the replayed figures. It is drafted from a comparison of replay and ledger.

#### INV-R-262 Plan only material differences
For each replayed pair take the last recorded quantity and value. When both absolute deviations from expected quantity and carried value are strictly below their tolerances, the pair is marked already correct and gets no lines. Otherwise lines are planned; pairs without history are omitted. Equality to a tolerance requires planning. Plan quantity = sum of line quantities; plan value = sum of quantity x rate ([E-STK-LEDGER-209](/kb/rules/e-stk-ledger-2/#e-stk-ledger-209)). An adjustment naming an already correct pair is refused ([E-STK-LEDGER-209](/kb/rules/e-stk-ledger-2/#e-stk-ledger-209), [E-STK-LEDGER-219](/kb/rules/e-stk-ledger-2/#e-stk-ledger-219)).

#### INV-R-263 Pairs that cannot be counted
A pair must be excluded, with a reason, when the replay holds a serial issued before receipt, any batch below minus the quantity tolerance, or a remaining negative pool layer. Layers are: Standard Cost, one layer of the pool quantity at the rate effective on the adjustment date; queue methods, the existing layers in order; else one average layer. Layers below tolerance in magnitude are dropped. A batch exactly at minus tolerance neither blocks nor gives a line; a negative pool layer at that magnitude blocks ([E-STK-LEDGER-210](/kb/rules/e-stk-ledger-2/#e-stk-ledger-210)).

#### INV-R-264 Building the count lines
1. Held serials are grouped by exact rate, rates ascending and names sorted, quantity = count. Then sorted batches at or above tolerance at lot value / quantity. Then pool layer allocations. When nothing remains, one zero-quantity, zero-rate line allows a count-out alone ([E-STK-LEDGER-211](/kb/rules/e-stk-ledger-2/#e-stk-ledger-211)).
2. Pooled stock takes identifiers only for serial items valued wholly in the pool or at Standard Cost (one unit per positive ledger serial) or for batches meeting the tolerance that are standard-priced or not separately valued; untracked items and individually priced serials have none. Serial items never fall back to batch labels. Labels come from ledger holdings at the instant excluding the voucher, bundled movements first by instant and creation, then unordered legacy ones. A serial item counts as pooled when per-serial pricing is off or its method is Standard Cost ([E-STK-LEDGER-212](/kb/rules/e-stk-ledger-2/#e-stk-ledger-212)).
3. For each layer, while at least the tolerance remains, take the first label for min(layer remainder, label remainder), discard labels below tolerance; one batch line per allocation, or one serial line per layer with quantity = number of names. Any remainder at least the tolerance is emitted without a label. A part-used label carries over ([E-STK-LEDGER-213](/kb/rules/e-stk-ledger-2/#e-stk-ledger-213)).

#### INV-R-265 Actual tracked holdings
Actual identities of a pair through an instant (inclusive) come from submitted non-cancelled bundle lines, excluding pick lists and point-of-sale invoices, in posting then creation order, plus active unbundled entries with a batch or serial text, excluding a given voucher number in both. Bundle lines add signed quantity to serial and batch and value to batch; legacy rows then add +1 or -1 per serial (-1 also for zero movement) and signed quantity and value per batch ([E-STK-LEDGER-214](/kb/rules/e-stk-ledger-2/#e-stk-ledger-214), [E-STK-LEDGER-215](/kb/rules/e-stk-ledger-2/#e-stk-ledger-215)).

#### INV-R-266 Drafting the adjustment
Plan the pairs at the combined posting instant and create a reconciliation with purpose Adjustment Entry, marked as coming from the comparison, at a fixed posting time and the given company. Expense account: the given one, else the company stock adjustment account, else a non-group Stock Adjustment account of the company; a missing cost center comes from the company. Only plans without a reason are appended, zero rate allowed for empty rates, serials newline joined. The document is inserted only when it has lines; the document and all plans are returned ([E-STK-LEDGER-216](/kb/rules/e-stk-ledger-2/#e-stk-ledger-216)). The report lists every pair without a plan or with a reason as not adjusted and returns no document name for an empty draft ([E-STK-LEDGER-216](/kb/rules/e-stk-ledger-2/#e-stk-ledger-216)).

#### INV-R-267 Submitted lines must equal the plan
- Plans are computed once per request at the document instant, excluding the document itself, grouped by item and warehouse; they are not recomputed if lines or time change in the same request, and a pair with all lines removed is not checked or reset ([E-STK-LEDGER-217](/kb/rules/e-stk-ledger-2/#e-stk-ledger-217)).
- A pair with no plan or with an exclusion reason must be refused, naming item, warehouse, instant and reason (or the absence of prior movements) ([E-STK-LEDGER-219](/kb/rules/e-stk-ledger-2/#e-stk-ledger-219)).
- Supplied and planned lines are keyed by batch, sorted serials and quantity rounded to 6 places, sorted by key then rate; line count, keys and rates at the first supplied line's valuation precision (system rounding method) must match, else refused with an instruction to regenerate. Only then are line amounts set ([E-STK-LEDGER-220](/kb/rules/e-stk-ledger-2/#e-stk-ledger-220)).
- Displayed differences: each quantity x rate rounded at amount precision; only the first line of a pair carries the ledger quantity, current amount and current rate (ledger value / non-zero quantity); others show zero; quantity and amount differences are rounded per line and the amount differences then summed ([E-STK-LEDGER-221](/kb/rules/e-stk-ledger-2/#e-stk-ledger-221)).
- A pair whose lines include both a batch line and a line without a batch fails at submission with an unhandled type error while sorting ([E-STK-LEDGER-220](/kb/rules/e-stk-ledger-2/#e-stk-ledger-220)).

#### INV-R-268 Reservation guard for adjustments
On submission and cancellation the net counted minus current units per pair is taken; pairs with magnitude above 1e-9 are checked against submitted reservations not Closed or Delivered with delivered below reserved, filtering item list and warehouse list independently (so cross combinations can match). Any group of reserved minus delivered, transferred and consumed blocks the action, even when zero, asking to remove the reservations ([E-STK-LEDGER-446](/kb/rules/e-stk-ledger-4/#e-stk-ledger-446)).

#### INV-R-269 Accounting validation of a reconciliation
With perpetual inventory an expense account is required and must not be of type Stock. For opening purpose, or when the company has no prior non-cancelled stock entry at all (any date), it must not be a profit and loss account. Posting additionally requires a cost center ([E-STK-LEDGER-230](/kb/rules/e-stk-ledger-2/#e-stk-ledger-230)). See INV-R-083.

#### INV-R-270 Submission: count out, then count in
For each pair in turn, then the next pair only after verification ([E-STK-LEDGER-222](/kb/rules/e-stk-ledger-2/#e-stk-ledger-222), [E-STK-LEDGER-223](/kb/rules/e-stk-ledger-2/#e-stk-ledger-223), [E-STK-LEDGER-224](/kb/rules/e-stk-ledger-2/#e-stk-ledger-224), [E-STK-LEDGER-225](/kb/rules/e-stk-ledger-2/#e-stk-ledger-225)).
1. Read lots and the latest non-cancelled ledger balance through the posting instant, excluding this voucher (newest creation on ties; zero without history) ([E-STK-LEDGER-223](/kb/rules/e-stk-ledger-2/#e-stk-ledger-223)).
2. Priming: bring serial quantities at or below -1e-9 to zero; an individually valued batch below 1e-9 units with value non-zero at 2 places, or quantity at or below -1e-9, to one unit; other batches at or below -1e-9 to zero. Individual treatment is disabled for Moving Average with pooled valuation (method from item, then company). Priming quantity = target - recorded; its total is posted as one zero-rate movement on the first line with the line identifier suffixed -primed. Priming is added to the labelled holdings per label and quantities of at least 1e-9 are kept; serial holdings are preferred over batch holdings, so for an item with both, primed batch quantities are not added to them ([E-STK-LEDGER-223](/kb/rules/e-stk-ledger-2/#e-stk-ledger-223), [E-STK-LEDGER-224](/kb/rules/e-stk-ledger-2/#e-stk-ledger-224)).
3. Offset an unlabelled shortage at or below -1e-9 with a zero-rate receipt; issue all positive labelled holdings together; issue the unlabelled balance of at least 1e-9 (unlabelled = ledger quantity + total priming - lot total) ([E-STK-LEDGER-225](/kb/rules/e-stk-ledger-2/#e-stk-ledger-225)).
4. Post every non-zero counted line at its rate, serials each as one unit, else the batch with the line quantity ([E-STK-LEDGER-225](/kb/rules/e-stk-ledger-2/#e-stk-ledger-225)).

Then batch quantities are updated once for the whole voucher from signed totals, accounting is posted and forward stock and accounting replay requested ([E-STK-LEDGER-222](/kb/rules/e-stk-ledger-2/#e-stk-ledger-222)).

#### INV-R-271 How each adjustment leg is posted
Every leg is active, flagged as adjustment, carries voucher date, time, company, stock unit and line identifier with suffix; an incoming rate only for receipts. A leg with lots gets an unsubmitted inward or outward bundle by sign (serial keys for serial items, else batch quantities); the bundle is written back to the line only on count-in, without changing its modification time. Each leg posts individually with negative stock allowed ([E-STK-LEDGER-226](/kb/rules/e-stk-ledger-2/#e-stk-ledger-226)).

#### INV-R-272 Verification of the rebuilt balance
The newest non-cancelled entry of the voucher for the pair (instant then creation) must match the sum of line quantities within 1e-6 and line amounts within 0.01 x (number of lines + 1); exceeding either strictly refuses the voucher, showing resulting and requested quantity and value ([E-STK-LEDGER-227](/kb/rules/e-stk-ledger-2/#e-stk-ledger-227)).

#### INV-R-273 Adjustment accounting
With perpetual inventory, the voucher's active entries (priming included) are grouped by line; for each entry whose warehouse resolves to an inventory account, debit it by the value difference rounded at debit precision and debit the document expense account by the negative. Expense account and cost center are the document's, never the line's; no opening flag. A company warehouse without account and a missing cost center are refused ([E-STK-LEDGER-231](/kb/rules/e-stk-ledger-2/#e-stk-ledger-231)). Cancellation reverses the voucher's entries, first cancelling any exchange gain or loss journal ([E-STK-LEDGER-231](/kb/rules/e-stk-ledger-2/#e-stk-ledger-231)).

With stock expense booking on, a second pair per non-opening group of a stock item is posted for the rounded sum of value differences: debit expenses-added-to-stock and credit its contra account (negative reverses), cost center group or company default, project group or voucher. The pair comes from item defaults, replaced as a whole by item group then brand defaults when the first account is blank, blank fields then from the company; a missing account is refused ([E-STK-LEDGER-514](/kb/rules/e-stk-ledger-5/#e-stk-ledger-514)).

#### INV-R-274 Total difference after replay
The header difference amount of an adjustment must be the rounded sum of value differences of its active ledger rows (zero when none), written without changing modification time. Line current quantity, amount and difference are not refreshed ([E-STK-LEDGER-229](/kb/rules/e-stk-ledger-2/#e-stk-ledger-229)). The same applies when replay refreshes the voucher ([E-STK-LEDGER-318](/kb/rules/e-stk-ledger-3/#e-stk-ledger-318)).

#### INV-R-275 Cancelling an adjustment
After the reservation check, the voucher's active movements are read in posting then creation order, reversed, marked cancelled and adjustment with their rates, line, tracking data, original posting date and time and bundle, and submitted together with negative stock allowed (only when non-empty). The ledger negates each quantity and recovers a missing rate (INV-R-228); batch quantities and reserved batch checks follow, then accounting cancellation and future replay. Ledger, general ledger, revaluation, bundle and standard cost records are exempt from linked-record cancellation handling ([E-STK-LEDGER-228](/kb/rules/e-stk-ledger-2/#e-stk-ledger-228)).

#### INV-R-276 What an adjustment protects and skips
- The latest adjustment date per item and warehouse is the last non-cancelled ledger row of an adjustment reconciliation by posting instant, optionally through an end date; no tie-break and no company filter ([E-STK-LEDGER-238](/kb/rules/e-stk-ledger-2/#e-stk-ledger-238)).
- The identifiers an entry touches are the union of bundle lines and typed serial and batch values, deduplicated and sorted; an entry with none is matched to later adjustments by warehouse only ([E-STK-LEDGER-516](/kb/rules/e-stk-ledger-5/#e-stk-ledger-516)).
- The check for later entries of the same serials or batches is skipped for the adjustment's own bundles, as for landed cost ([E-STK-LEDGER-515](/kb/rules/e-stk-ledger-5/#e-stk-ledger-515)).

### 4.34 Posting movements and replaying them

#### INV-R-277 Posting a set of ledger rows
For each row: skip a zero or missing quantity unless the voucher is a reconciliation; submit the entry with the later dimension check deferred and the posting instant rebuilt from date and time (a reconciliation also passes the previous balance quantity). For a stock item find or create the balance, read reserved units, value the voucher's entry and shift later quantities, then update the balance. For a non-stock item the ledger record is kept, a notice says it is ignored and processing continues ([E-STK-LEDGER-246](/kb/rules/e-stk-ledger-2/#e-stk-ledger-246)). The balance update re-reads actual quantity from the ledger when later entries exist or the row is a cancellation, recalculates projected quantity and, for Standard Cost, sets value = quantity x rate ([E-STK-LEDGER-246](/kb/rules/e-stk-ledger-2/#e-stk-ledger-246)).

#### INV-R-278 Deferred dimension checks per voucher
Submitted rows are collected per voucher type and number and checked for later dimension balances once all are posted, unless the caller defers further. A stock entry defers while posting source legs so the check runs after the target legs, and also runs it explicitly when there are no target legs. Cancelled, inward and dimensionless entries are skipped. The pending list must be run within the same request ([E-STK-LEDGER-247](/kb/rules/e-stk-ledger-3/#e-stk-ledger-247)).

#### INV-R-279 Valuing the current entry
For a non-zero movement or a reconciliation a missing posting date is today. Except on a landed cost cancellation the current entry is valued with pair, date, time, voucher, entry, creation, reservation and cancellation controls; later quantities are then shifted in every case, with the caller's negative stock choice ([E-STK-LEDGER-248](/kb/rules/e-stk-ledger-3/#e-stk-ledger-248)).

#### INV-R-280 Valuation run context and defaults
- Unless forced, negative stock follows the global or item allowance; a true override permits it and an explicit false does not forbid it ([E-STK-LEDGER-263](/kb/rules/e-stk-ledger-3/#e-stk-ledger-263), [E-STK-LEDGER-264](/kb/rules/e-stk-ledger-3/#e-stk-ledger-264), [E-STK-LEDGER-448](/kb/rules/e-stk-ledger-4/#e-stk-ledger-448)). Zero valuation and landed cost mode default off; a validated request replays with negative stock allowed ([E-STK-LEDGER-448](/kb/rules/e-stk-ledger-4/#e-stk-ledger-448)).
- Quantities use float precision (2 when unset) and values the ledger value precision ([E-STK-LEDGER-263](/kb/rules/e-stk-ledger-3/#e-stk-ledger-263)).
- Each item, including dependent ones, uses its own method (item, else company; stock setting then FIFO only without a company) and its own negative policy; serial items with per-serial pricing off skip tracked prices ([E-STK-LEDGER-264](/kb/rules/e-stk-ledger-3/#e-stk-ledger-264)).
- Running balances are not seeded for a cancellation or for a resumed request with saved cursors ([E-STK-LEDGER-263](/kb/rules/e-stk-ledger-3/#e-stk-ledger-263)).

#### INV-R-281 Reserved quantity used in the availability test
One reserved amount per pair is read per run: submitted reservations created by the run's starting posting instant, reserved minus delivered, transferred and consumed, zero when none; it is reused for later entries ([E-STK-LEDGER-265](/kb/rules/e-stk-ledger-3/#e-stk-ledger-265)). Availability = previous quantity + movement - reserved, rounded at float precision; for a negative reconciliation movement only the excess of reserved over the counted quantity (floored at zero) is protected. A strictly negative result records a shortage; only the running quantity advances and the entry is left unvalued and unwritten. The check runs for typed serials outside landed cost and whenever negative stock is not allowed ([E-STK-LEDGER-288](/kb/rules/e-stk-ledger-3/#e-stk-ledger-288), [E-STK-LEDGER-302](/kb/rules/e-stk-ledger-3/#e-stk-ledger-302)).

#### INV-R-282 Predecessor balance and history selection
Valuation and checks depend on these selections.
- A run for a current pair seeds balance, rate, value, previous value, queue and zero change from the latest active entry strictly before the anchor, locked, unless ledger work already exists; an earlier creation at the same instant also counts when a creation and entry identifier are known outside cancellation; missing figures are zero ([E-STK-LEDGER-266](/kb/rules/e-stk-ledger-3/#e-stk-ledger-266)).
- The general predecessor lookup takes one active row, newest instant then creation; it may exclude the current voucher (any type) instead of the creation tie-break; a miss gives an empty result ([E-STK-LEDGER-333](/kb/rules/e-stk-ledger-3/#e-stk-ledger-333)). A comparison defaults to strictly earlier; earlier-or-equal, later and later-or-equal are the only other operators, others refused; with no posting date the bound is 1900-01-01 00:00 ([E-STK-LEDGER-332](/kb/rules/e-stk-ledger-3/#e-stk-ledger-332)).
- The inclusive lookup returns the latest row through the instant, excluding only a named entry, so a later-created sibling can qualify; optional serial text matching ([E-STK-LEDGER-334](/kb/rules/e-stk-ledger-3/#e-stk-ledger-334)).
- Ranges filter by item and warehouse (lists or single), optional exact or whole-line serial match, order by instant then creation, with optional limit and lock; project filters only in report mode; a missing date means 1900-01-01 00:00 ([E-STK-LEDGER-335](/kb/rules/e-stk-ledger-3/#e-stk-ledger-335), [E-STK-LEDGER-336](/kb/rules/e-stk-ledger-3/#e-stk-ledger-336)).
- Cumulative value of earlier entries is the sum of value differences before the instant plus, at the instant, those created earlier when a creation is given and all of them otherwise, excluding the given line, else the given voucher number ([E-STK-LEDGER-362](/kb/rules/e-stk-ledger-3/#e-stk-ledger-362)); history bounded by creation uses strictly earlier instants plus earlier creations at the same instant, or the whole instant without creation ([E-STK-LEDGER-340](/kb/rules/e-stk-ledger-3/#e-stk-ledger-340)).

#### INV-R-283 Current time bucket and cancellation seeding
- All active entries of the pair at exactly the posting instant are read and locked in creation order, restricted to the current creation except on cancellation, with no voucher filter, so a cancellation reprocesses other active entries of that instant ([E-STK-LEDGER-284](/kb/rules/e-stk-ledger-3/#e-stk-ledger-284), [E-STK-LEDGER-331](/kb/rules/e-stk-ledger-3/#e-stk-ledger-331)). A supplied posting instant is used, else the stored one of the named entry, else date and time are combined ([E-STK-LEDGER-331](/kb/rules/e-stk-ledger-3/#e-stk-ledger-331)).
- On cancellation the previous balance is seeded first from the latest active entry strictly before the first returned row, or before the arguments when none is returned, unless the pair is already cached ([E-STK-LEDGER-284](/kb/rules/e-stk-ledger-3/#e-stk-ledger-284)).

#### INV-R-284 Forward replay queue
- Starting state: saved pair cursors and pending pairs if present, else the given pair with date, time, instant and creation; pending work sorted by posting instant; caches reset; unchanged-entry skipping only when requested ([E-STK-LEDGER-268](/kb/rules/e-stk-ledger-3/#e-stk-ledger-268)).
- Starting pairs are registered and their future entries queued. A pending pair is introduced when the queue is empty or its instant is no later than the queue head; pairs already included are skipped ([E-STK-LEDGER-269](/kb/rules/e-stk-ledger-3/#e-stk-ledger-269), [E-STK-LEDGER-277](/kb/rules/e-stk-ledger-3/#e-stk-ledger-277)). The earliest entry is taken; already processed or paused ones are skipped; attempts are counted before loading; rows no longer active are logged and skipped ([E-STK-LEDGER-269](/kb/rules/e-stk-ledger-3/#e-stk-ledger-269)).
- Candidate entries are read unlocked in posting then creation order; full rows are then read locked, active only, in windows of 500 names, with no backfill when rows are filtered out ([E-STK-LEDGER-278](/kb/rules/e-stk-ledger-3/#e-stk-ledger-278)).
- Resume cursors are kept per pair only while work remains; a pass reset clears queue, window and previous balances ([E-STK-LEDGER-281](/kb/rules/e-stk-ledger-3/#e-stk-ledger-281)).

#### INV-R-285 Paused pairs resume
For each pair the latest requested walk start is tracked. A new start earlier than a pause moves the resume instant and cursor back to it; queued entries strictly before the resume instant are skipped; on resuming, the predecessor is reloaded. A pair with cached state and no pause keeps it ([E-STK-LEDGER-271](/kb/rules/e-stk-ledger-3/#e-stk-ledger-271)).

#### INV-R-286 Dependent pairs
- For a manufacture or repack stock entry, follow all active positive entries of the voucher that carry a different dependency line; otherwise follow the given dependent line; for a subcontracting receipt add secondary outputs (receipt lines referencing that line, their active entries). This expansion runs only for an entry that names a dependent line. Only new pairs are queued; a new manufacturing dependency records its first instant for coverage ([E-STK-LEDGER-279](/kb/rules/e-stk-ledger-3/#e-stk-ledger-279), [E-STK-LEDGER-280](/kb/rules/e-stk-ledger-3/#e-stk-ledger-280)).
- The plain dependency lookup returns only active rows that have no further dependency ([E-STK-LEDGER-279](/kb/rules/e-stk-ledger-3/#e-stk-ledger-279), [E-STK-LEDGER-337](/kb/rules/e-stk-ledger-3/#e-stk-ledger-337)). Replay rows are read by name, active only, locked ([E-STK-LEDGER-337](/kb/rules/e-stk-ledger-3/#e-stk-ledger-337)).
- The next entry whose rate depends on a document is the first later active rate-recalculating delivery note, sales invoice, purchase receipt, purchase invoice or subcontracting receipt of the pair ([E-STK-LEDGER-338](/kb/rules/e-stk-ledger-3/#e-stk-ledger-338)).

#### INV-R-287 Work list, passes and checkpoints
- The work list is the supplied one; when empty, the request's saved list, else the voucher's ledger rows grouped by item and warehouse ordered by creation (cancelled ones included); no work means return ([E-STK-LEDGER-259](/kb/rules/e-stk-ledger-3/#e-stk-ledger-259)).
- The run starts at the saved index. Before each pass item, warehouse, posting date and posting time must be present; the first missing one is refused by name ([E-STK-LEDGER-252](/kb/rules/e-stk-ledger-3/#e-stk-ledger-252), [E-STK-LEDGER-258](/kb/rules/e-stk-ledger-3/#e-stk-ledger-258)).
- After each pass advance the index (to the end for a merged run), empty resume cursors, unite affected vouchers, replace coverage ends and hand them to the next pass, retire covered requests and checkpoint ([E-STK-LEDGER-252](/kb/rules/e-stk-ledger-3/#e-stk-ledger-252)). A saved index equal to the list length runs no pass ([E-STK-LEDGER-252](/kb/rules/e-stk-ledger-3/#e-stk-ledger-252)).
- A merged pass with stored pending pairs applies only to item-and-warehouse requests with more than one row (the stored key even if empty, else the rows after the first); other passes get an empty pending list ([E-STK-LEDGER-452](/kb/rules/e-stk-ledger-4/#e-stk-ledger-452)).

#### INV-R-288 Checkpoint storage
- Progress (affected vouchers as ordered tuples, resume cursors, coverage ends per pair, pending pairs, counts) is stored compressed in a private file attached to the request. Each save writes a new identifier into a spare file or a new one, never over the file currently referenced, and is flushed to disk before being referenced ([E-STK-LEDGER-256](/kb/rules/e-stk-ledger-3/#e-stk-ledger-256), [E-STK-LEDGER-257](/kb/rules/e-stk-ledger-3/#e-stk-ledger-257)).
- Restoring returns empty collections for missing members; affected vouchers keep their order and a save preserves other stored fields ([E-STK-LEDGER-260](/kb/rules/e-stk-ledger-3/#e-stk-ledger-260), [E-STK-LEDGER-262](/kb/rules/e-stk-ledger-3/#e-stk-ledger-262)).
- A referenced file that is missing or corrupt must be refused, asking to restart so accounting vouchers are not lost ([E-STK-LEDGER-261](/kb/rules/e-stk-ledger-3/#e-stk-ledger-261)).
- After saving counts (total = remaining + index), outside tests the run commits, discards prefetched rows whose locks were released and publishes progress; voucher counts are published after cleanup. Without a request document nothing is saved ([E-STK-LEDGER-282](/kb/rules/e-stk-ledger-3/#e-stk-ledger-282)).

#### INV-R-289 Balances written after replay
Every pair still in the running cache has its balance found or created and written with actual quantity, value and (only when known) rate, recalculating projected quantity; a pair paused is not written; a run started from a single entry writes only when no later entry exists ([E-STK-LEDGER-329](/kb/rules/e-stk-ledger-3/#e-stk-ledger-329)). A starting pair with no running balance and no active ledger row has an existing balance reset to zero quantity, value and rate; none is created ([E-STK-LEDGER-330](/kb/rules/e-stk-ledger-3/#e-stk-ledger-330)).

#### INV-R-290 Detecting later activity of other vouchers
Whether later entries exist is decided per voucher type and number from the voucher's pairs (cancelled originals included): active rows of other voucher numbers after the posting instant, or at it and created after the voucher's earliest entry (only strictly later when there is none). Unlocked answers may be cached and are discarded before and after posting; a locking check bypasses the cache ([E-STK-LEDGER-417](/kb/rules/e-stk-ledger-4/#e-stk-ledger-417)).

#### INV-R-291 Project material consumption after full replay
For every distinct project on stock entry, delivery note and sales invoice movements of the replayed vouchers (cancelled rows included in discovery), lock the project and store: consumption = minus the sum of value differences of its active movements of those types (material receipts excluded) plus additional and landed costs on submitted non-receipt stock entry lines of the project. Also store gross margin = billed - costing - purchase - consumed material, and percentage = margin / billed x 100 (zero without billing), without changing modification time. Only a full stock replay does this ([E-STK-LEDGER-403](/kb/rules/e-stk-ledger-4/#e-stk-ledger-403)).

#### INV-R-292 Requests that need the whole pair history
A full rebuild of a pair is a revaluation request dated 1900-01-01 and passes normal validation, so it is refused by a period closing, protected stock closing, accounts or stock freeze (without the exempt role) or a later voucher in a closed accounting period (perpetual inventory) ([E-STK-LEDGER-506](/kb/rules/e-stk-ledger-4/#e-stk-ledger-506)).

#### INV-R-293 Times used to mark values unsettled
The change times of unsettled requests for a pair are those of submitted Queued, In Progress or Failed requests, excluding accounting-only ones and a named one, matching directly or through voucher rows (cancelled included) ([E-STK-LEDGER-339](/kb/rules/e-stk-ledger-3/#e-stk-ledger-339)).

### 4.35 Writing the valuation of an entry

#### INV-R-294 Fields written and source propagation
Valuation writes incoming, outgoing and valuation rates, balance quantity, value, difference, queue and modification time only to a still-uncancelled row. A row that failed the availability check gets none of this. Source document rates are propagated during forward replay, for automatically created bundles, or for negative delivery note or sales invoice rows with a dependency ([E-STK-LEDGER-295](/kb/rules/e-stk-ledger-3/#e-stk-ledger-295), [E-STK-LEDGER-313](/kb/rules/e-stk-ledger-3/#e-stk-ledger-313)).

#### INV-R-295 When the rate is recalculated or cleared
Only during forward replay.
1. Clear first, and stop: every negative stock entry row; non-zero issue rates on non-return delivery note, sales invoice and subcontracting receipt rows (except Moving Average with tracking valuation skipped) ([E-STK-LEDGER-304](/kb/rules/e-stk-ledger-3/#e-stk-ledger-304)).
2. Else recalculate from the source when the row is flagged, for configured landed-cost receipts, a positive repack, a manufactured finished good (positive, Manufacture, finished line) or a request with rate recalculation naming the voucher; the result is the incoming rate for non-negative movement, else the outgoing rate ([E-STK-LEDGER-305](/kb/rules/e-stk-ledger-3/#e-stk-ledger-305)).
3. Else replace a non-zero Moving Average issue rate with the running rate when tracking pricing is disabled ([E-STK-LEDGER-305](/kb/rules/e-stk-ledger-3/#e-stk-ledger-305)).

#### INV-R-296 Production and supplier rates
For a stock entry recalculate the document amounts and read the line's valuation rate. A positive dependent subcontracting receipt row takes the rate of the first supplied-item calculation for its line: for returns outside Standard Cost zero for rejected returns, else the matching consumed identity rate, else the weighted original material rate; otherwise internal incoming pricing ([E-STK-LEDGER-310](/kb/rules/e-stk-ledger-3/#e-stk-ledger-310), [E-STK-LEDGER-468](/kb/rules/e-stk-ledger-4/#e-stk-ledger-468)). Manufactured finished good = positive Manufacture stock entry line marked finished; repack by purpose ([E-STK-LEDGER-364](/kb/rules/e-stk-ledger-3/#e-stk-ledger-364)).

#### INV-R-297 Legacy typed serials and direct batches
- Forward valuation of typed serials (after Standard Cost and bundle paths): a negative incoming rate is replaced by running valuation; positive units use it; other active movements use the serial provider (stored outgoing rate on cancellation). The average is updated only if units stay positive and value non-negative; a null rate on an entry with a line reference falls back unless zero is allowed. New rate = (old units x old rate + signed units x rate) / new units ([E-STK-LEDGER-297](/kb/rules/e-stk-ledger-3/#e-stk-ledger-297)).
- Direct individually valued batch: add movement to quantity; positive uses incoming rate, else the batch rate (fallback only for null; zero is valid); value + movement x rate; rate = value / quantity when non-zero, with near-zero cleanup. Moving Average with pooled valuation treats the batch as pooled ([E-STK-LEDGER-324](/kb/rules/e-stk-ledger-3/#e-stk-ledger-324)).

#### INV-R-298 Source rate propagation per document
Missing line reference or zero movement skips propagation. Outgoing rate = absolute value difference / absolute quantity, not rounded ([E-STK-LEDGER-313](/kb/rules/e-stk-ledger-3/#e-stk-ledger-313)).

| Movement | What is updated | Rules |
| --- | --- | --- |
| Reconciliation (forward replay only) | Lock the voucher; adjustment replaces only the header difference; else the line (or all lines): amount, current quantity, rate, amount and differences; header = rounded sum of all line differences | ([E-STK-LEDGER-318](/kb/rules/e-stk-ledger-3/#e-stk-ledger-318)) |
| Delivery note, sales invoice | Line incoming rate; for a packed component, the packed row matched by bundle, else warehouse | ([E-STK-LEDGER-315](/kb/rules/e-stk-ledger-3/#e-stk-ledger-315)) |
| Stock entry issue | Line basic rate, then amounts (INV-R-299) | ([E-STK-LEDGER-314](/kb/rules/e-stk-ledger-3/#e-stk-ledger-314)) |
| Negative purchase receipt or invoice | No item line: supplied row rate. Line: valuation rate changes only for an internal supplier or a return without original; a return gets the outgoing rate, any other internal receipt the outgoing rate plus landed cost per accepted stock unit (INV-R-068); subcontracted vouchers then recalculate and save all lines | ([E-STK-LEDGER-316](/kb/rules/e-stk-ledger-3/#e-stk-ledger-316), [E-STK-LEDGER-512](/kb/rules/e-stk-ledger-5/#e-stk-ledger-512)) |
| Subcontracting receipt | Line rate, else supplied row rate and amount = round(-quantity x rate); recalculate receipt, saving header and item lines | ([E-STK-LEDGER-317](/kb/rules/e-stk-ledger-3/#e-stk-ledger-317)) |
| Asset capitalization issue | Consumed stock row, then asset cost (INV-R-305) | ([E-STK-LEDGER-313](/kb/rules/e-stk-ledger-3/#e-stk-ledger-313), [E-STK-LEDGER-470](/kb/rules/e-stk-ledger-4/#e-stk-ledger-470)) |
For this update the supplier's internal mark on the header is enough; the represented company is not compared ([E-STK-LEDGER-316](/kb/rules/e-stk-ledger-3/#e-stk-ledger-316)), unlike the internal-transfer test that requires the supplier to represent the voucher's own company ([E-STK-LEDGER-360](/kb/rules/e-stk-ledger-3/#e-stk-ledger-360)).

#### INV-R-299 Stock entry amounts on replay
An outgoing line rate invalidates the voucher cache. During replay without a dependency the entry is locked and recalculated once (source basic rates kept, missing rates not raised), the header updated and the selected, target-only, manufacture or repack and (with additional costs) target rows saved. Completion is cached only with additional costs and a source on every target row ([E-STK-LEDGER-314](/kb/rules/e-stk-ledger-3/#e-stk-ledger-314)).

#### INV-R-300 When a reconciled quantity is trusted in replay
A serialised-path reconciliation without direct batch keeps the recorded balance quantity when either there is no non-zero predecessor, or an active negative movement exists for the same voucher line; otherwise it is not trusted ([E-STK-LEDGER-365](/kb/rules/e-stk-ledger-3/#e-stk-ledger-365)).

### 4.36 Stock entry costing

These steps run on an uncached stock entry amount refresh on replay and when the document is rated.

#### INV-R-301 Additional costs in company currency
Missing cost currency comes from the expense account or company; company currency rate is 1; a given foreign rate is kept, else looked up for the posting date. Company charge = round(round(charge at amount precision) x rate) at base precision. An unresolved account or an empty rate is refused (see Do not copy) ([E-STK-LEDGER-471](/kb/rules/e-stk-ledger-4/#e-stk-ledger-471)).

#### INV-R-302 Allocation of additional costs
Clear the cost list if no target row has an item; sum base charges into the header; reset line shares. Recipients: finished rows for Manufacture and Repack, else target rows; weights are basic amounts, or transfer quantities when those sum to zero (zero basis gives zero shares). Per expense account split amounts and base amounts separately in row order by cumulative weight at the first recipient's precision: share = round(round(account amount x cumulative weight) - previous rounded cumulative); round again after each addition ([E-STK-LEDGER-472](/kb/rules/e-stk-ledger-4/#e-stk-ledger-472)).

#### INV-R-303 Rates, amounts and totals of a stock entry
- Order: unfinished rows before finished, deducted outputs first, then own-cost outputs, then smaller nested secondary counts. Source and manual rows are skipped after recalculating the manual basic amount; a zero-unit secondary output gets zero. Outside Receive from Customer, a row that allows zero valuation and has a non-zero rate or is a finished item is set to zero, with a notice for previously non-zero rates. Only a falsy result where zero is not allowed and nothing was derived retries the valuation lookup in the target warehouse without error. Basic amount = transfer units x basic rate, rounded once ([E-STK-LEDGER-474](/kb/rules/e-stk-ledger-4/#e-stk-ledger-474)).
- Source rows keep basic rate; amount = transfer quantity x rate counts as consumed only without a target. For every non-zero quantity amount = basic + additional + landed (rounded), valuation rate = basic rate + (additional + landed) / quantity (not rounded). Difference = incoming total - outgoing total; total amount is empty for Manufacture and Repack ([E-STK-LEDGER-473](/kb/rules/e-stk-ledger-4/#e-stk-ledger-473)).
- On ledger replay this calculation runs only on an uncached stock entry amount refresh (dynamic pricing, or a forward issue without a dependent line); the same calculation also runs when the document is rated ([E-STK-LEDGER-474](/kb/rules/e-stk-ledger-4/#e-stk-ledger-474)).

#### INV-R-304 Cost of finished and secondary outputs
Automatic finished goods share: eligible units are the finished target-only units that are neither manual nor zero-permitted; base rate = max(consumed cost - own-cost and subassembly outputs - manual finished value, 0) / eligible units (zero for no units), with the floor on replay. With a bill of materials multiply by the percentage left after secondary allocations of referenced rows ([E-STK-LEDGER-475](/kb/rules/e-stk-ledger-4/#e-stk-ledger-475)).
- Manufacture with material consumption and consumption-entry costing both on and a work order uses the recorded consumption entries (sum of valuation rate x quantity); then a raw row without markers is refused, as is a second submitted manufacture entry for that order. With material consumption on but no such setting and order, and only if nothing was consumed, the cost is estimated from the bill of materials ([E-STK-LEDGER-475](/kb/rules/e-stk-ledger-4/#e-stk-ledger-475)).
- Percentage secondary: rate = basis x percentage / 100 / shared units of the rows sharing the link; basis = consumed cost less deducted outputs (consumption entries when both options apply and outgoing is zero), less manual finished value floored at zero, that last deduction only when the remaining basis is positive and there are automatic finished units ([E-STK-LEDGER-476](/kb/rules/e-stk-ledger-4/#e-stk-ledger-476)).
- A link to another bill of materials starts from its component cost: exploded units scaled by bills made (secondary per finished x completed / linked quantity), at consumed rates (zero if missing; per item divided by larger of consumed and required units), less directly linked own-cost rows and the proportional part of deeper secondary rows, floored at zero; zero linked quantity gives zero ([E-STK-LEDGER-476](/kb/rules/e-stk-ledger-4/#e-stk-ledger-476), [E-STK-LEDGER-477](/kb/rules/e-stk-ledger-4/#e-stk-ledger-477)).

#### INV-R-305 Asset cost follows consumed stock cost
Set the capitalisation stock row rate to absolute value change per unit; recompute row amounts and category totals at their precisions, then the total and target incoming rate. No write when the total change rounds to zero. A submitted target asset refuses the change, requiring cancellation of asset and capitalisation; else save, and only for a draft asset add the difference to its purchase and total cost ([E-STK-LEDGER-470](/kb/rules/e-stk-ledger-4/#e-stk-ledger-470)).

### 4.37 Subcontract and purchase cost recalculation

#### INV-R-306 Subcontract receipt recalculation
- Supplied cost = sum(consumed x rate) per finished line, stored on the item line and divided by received, else accepted, quantity. Returns take original return pricing for secondary and valuation rows; other Valuation Rate rows are refreshed (old rate kept on an empty lookup; a missing rate can stop the repost); own secondary amount = (received - process loss) x rate ([E-STK-LEDGER-478](/kb/rules/e-stk-ledger-4/#e-stk-ledger-478)).
- Secondary percentage rows on non-linked receipts: rate = ((material + additional + landed + service cost per unit) x finished received units - own secondary cost) x percentage / 100 / net units (received - loss), only with non-zero units, a bill match and an allocation; linked returns reuse the original percentages; missing ones are zero ([E-STK-LEDGER-479](/kb/rules/e-stk-ledger-4/#e-stk-ledger-479)).
- Ordinary rows: rate from material + service + additional + landed - secondary per unit; matched returns restore the original service cost (zero on rejected returns) and, on non-rejected ones with accepted units, the original secondary cost. For bill-of-materials rows units = accepted + rejected + loss and amount = basis x (100 - allocated) / 100, rate = amount / accepted units (rejected units when none are accepted), where basis = received units x rate or, with an original received-to-accepted ratio (outside rejected returns), accepted x ratio x (rate - additional cost per unit) + received units x additional cost per unit; others quantity = received - loss. Header sums accepted plus rejected units and amounts; header and all item lines are saved ([E-STK-LEDGER-480](/kb/rules/e-stk-ledger-4/#e-stk-ledger-480)).

#### INV-R-307 Returned supplied material price
Match the supplied row's finished line to its original receipt line and material. Outside Standard Cost, a flagged return from the original rejected warehouse takes zero; else the identity rate, else the consumed-unit-weighted original rate, else internal incoming pricing at the supplier warehouse. Standard Cost items always take that internal pricing, rejected returns included ([E-STK-LEDGER-468](/kb/rules/e-stk-ledger-4/#e-stk-ledger-468)). Identity rate: over supplied rows of the submitted original and the other submitted returns against it, ordered with non-positive quantities first, track units per original line, material, serial and batch; rate = sum(rate x weight) / weight at row rate precision, weight by returned bundle units or one per matching serial or batch; no matched weight gives no rate ([E-STK-LEDGER-469](/kb/rules/e-stk-ledger-4/#e-stk-ledger-469)).

#### INV-R-308 Purchase valuation recalculation: charges
- Only Valuation and Valuation and Total charges count (after discount, deductions negative). On Net Total charges are pooled per account; full-allocation Actual charges apply only to stock and asset items; quantity-based and allocation-enabled previous-row charges use per-item values; every other charge spreads over all coded items, and shares of non-stock, non-asset rows are not capitalised ([E-STK-LEDGER-482](/kb/rules/e-stk-ledger-4/#e-stk-ledger-482)).
- Each of the full-allocation and other spread charges is split by base net amount (quantity when those sum to zero; rejected quantity on zero accepted receipt rows when rejected valuation is on and it is not a same-company internal transfer, with the return exceptions), rounded per share, the last participating row taking the rounded remainder; a zero basis is skipped ([E-STK-LEDGER-483](/kb/rules/e-stk-ledger-4/#e-stk-ledger-483)).
- The On Net Total remainder goes by position: the row whose position equals the maximum line index takes what is left; earlier coded rows with quantity take net x rate / 100 x sign from their tax mapping (zero if missing, skip N/A), deducted before testing stock or asset; a skipped last position passes nothing back ([E-STK-LEDGER-485](/kb/rules/e-stk-ledger-4/#e-stk-ledger-485)).
- A non-zero sales incoming rate replaces the row's base net amount in this step with accepted units x that rate ([E-STK-LEDGER-485](/kb/rules/e-stk-ledger-4/#e-stk-ledger-485)).

#### INV-R-309 Purchase valuation denominator and supplied cost
- Units = accepted x factor rounded at stock precision, plus rejected (rounded separately) only for a stock-updating purchase invoice outside same-company transfer with both rejected valuation and rejected billing on. If zero, rounded rejected units, then accepted x factor unrounded. The rate is not rounded here ([E-STK-LEDGER-486](/kb/rules/e-stk-ledger-4/#e-stk-ledger-486)).
- Old-flow subcontracting: reprice supplied children of the line (stock materials; a positive retrieved rate replaces the child rate in memory), amount = units x rate rounded; supplied cost = sum, zero if none ([E-STK-LEDGER-487](/kb/rules/e-stk-ledger-4/#e-stk-ledger-487)).

#### INV-R-310 Internal purchase sales rates
For a flagged purchase recalculation from an internal supplier: a return takes the original purchase line's sales incoming rate; else the delivery packed item rate; else the linked delivery note or sales invoice line; else internal incoming pricing for the negated units in the source warehouse with no missing-rate error. All but the original return rate are multiplied by the conversion factor or one ([E-STK-LEDGER-481](/kb/rules/e-stk-ledger-4/#e-stk-ledger-481)).

#### INV-R-311 Buying-price unit factor in the fallback
When the missing-rate fallback uses a buying price in another unit and the item has no conversion row, use a direct positive global factor, else the reciprocal of the reverse, else two factors of one category with a common source, then a common target (ordered by both record names), the reciprocal and the paired ratios rounded at conversion value precision, else factor one; identical units give one ([E-STK-LEDGER-467](/kb/rules/e-stk-ledger-4/#e-stk-ledger-467)). Item-level lookup is INV-R-016.

### 4.38 Tracked movements and bundle pricing

#### INV-R-312 Creating and matching bundles at ledger submission
Serial items take priority. An active serial movement without bundle creates one; a batch-only one creates on positive movement of an auto-batch item or transit receipt, or negative with automatic outward bundles on; otherwise an existing bundle must match item, warehouse and voucher number, else refused. Transit applies to delivery note or sales invoice and uses the newest active negative row of the same voucher, line and item with a bundle ([E-STK-LEDGER-396](/kb/rules/e-stk-ledger-4/#e-stk-ledger-396)).

#### INV-R-313 Finalising bundle state
1. Check the stock freeze; then return for a test override or an adjustment without bundle. Landed cost goes straight to final validation ([E-STK-LEDGER-397](/kb/rules/e-stk-ledger-4/#e-stk-ledger-397)).
2. On unprotected cancellation mark voucher bundles and lines cancelled and cancel a linked submitted bundle. Protected: a sales invoice sharing a bundle with point-of-sale invoices or consolidated, and a stock entry sharing one with asset repair ([E-STK-LEDGER-397](/kb/rules/e-stk-ledger-4/#e-stk-ledger-397)).
3. A draft linked bundle: movement direction must match (positive inward, negative outward) and totals must be equal at total-quantity precision, else refused; then submit it. Unsubmitted bundle lines on an active row are refused ([E-STK-LEDGER-397](/kb/rules/e-stk-ledger-4/#e-stk-ledger-397)).
4. Serial status and warehouse updates are skipped for positive automatically created bundles or no serials; positive serial-and-batch movements write the batch onto the serials ([E-STK-LEDGER-397](/kb/rules/e-stk-ledger-4/#e-stk-ledger-397)).
5. Final checks: unknown item, template, non-stock item, missing bundle for a tracked item and a bundle on an untracked item are refused ([E-STK-LEDGER-397](/kb/rules/e-stk-ledger-4/#e-stk-ledger-397)); see INV-R-049.

#### INV-R-314 Links written and removed on the document line
- An automatic bundle writes the flag and bundle to the ledger and to the line (the rejected link for purchase receipt, invoice or subcontracting receipt on the rejected warehouse; the packed row when packed). Unless disabled, serials (comma separated) or a single batch are copied. For negative stock entry transfers basic rate = bundle average and valuation rate = that + (additional + landed cost) / transfer quantity ([E-STK-LEDGER-428](/kb/rules/e-stk-ledger-4/#e-stk-ledger-428)).
- On cancellation clear the line link (and rejected link where matched), in the voucher's own line table (supplied, consumed or item tables), flag all the voucher's bundles and lines cancelled and request their validation; this runs for every cancelled row outside the exemptions, tracked or not ([E-STK-LEDGER-430](/kb/rules/e-stk-ledger-4/#e-stk-ledger-430)). See Do not copy for packed items.

#### INV-R-315 Serial status, location and warranty on each movement
Serials come from the bundle, else typed text. A positive reconciliation uses the serial's newest active movement (no time cutoff); serials without history are left alone. Write company, warehouse (positive only) and customer (negative sales invoice or delivery note only). A Delivered serial with warranty days gets the period and expiry = posting date + days; without a period nothing changes; other statuses clear expiry and period. Skipped for submission exemptions, landed cost and positive automatic bundles ([E-STK-LEDGER-426](/kb/rules/e-stk-ledger-4/#e-stk-ledger-426)).
Status: positive into a warehouse is Active; else Inactive; negative is Delivered except purchase receipt and invoice; negative stock entries for Manufacture, Material Issue, Repack or consumption for manufacture are Consumed, Disassemble and Material Receipt Inactive; cancelling a negative reconciliation or consumption gives Inactive, and on cancellation without a warehouse a serial whose source is this voucher is forced Inactive ([E-STK-LEDGER-427](/kb/rules/e-stk-ledger-4/#e-stk-ledger-427)). This refines INV-R-096.

#### INV-R-316 Which batches are individually valued
An explicit non-empty individual list wins. Else Moving Average with pooled valuation pools all batches; else batches flagged for individual valuation are separate, the rest pooled. Positive movements take the bundle total; others compute per batch with closing, child and legacy history; without supplied data, batches are read from the bundle and summed in line order ([E-STK-LEDGER-408](/kb/rules/e-stk-ledger-4/#e-stk-ledger-408)). Tracked pricing of a bundle applies outside Standard Cost and serial pricing when tracking pricing is enabled and pooled valuation is off or a batch is individually valued ([E-STK-LEDGER-421](/kb/rules/e-stk-ledger-4/#e-stk-ledger-421)).

#### INV-R-317 Individually valued batch history and rate
- Seed from the closing snapshot (rows without dimension) when posting is after a protected closing day, resuming at next midnight; add submitted active inward and outward bundle lines of pair and batch, excluding pick lists and the current line or voucher, in bundle order with ties needing an earlier-created active ledger row ([E-STK-LEDGER-409](/kb/rules/e-stk-ledger-4/#e-stk-ledger-409)).
- Add legacy rows (grouped quantity and value, locked) only when a legacy history exists for the batch, respecting the closing limit and ledger order (without creation: before instant plus 1 ms) ([E-STK-LEDGER-410](/kb/rules/e-stk-ledger-4/#e-stk-ledger-410)).
- Rate = accumulated value / quantity when non-zero; else the latest eligible non-zero child's absolute rate, or zero. Movement value = rate x signed batch quantity; a zero movement substitutes available quantities (zero if none). Returned rate = absolute value / absolute quantity; warehouse value updates with near-zero cleanup ([E-STK-LEDGER-411](/kb/rules/e-stk-ledger-4/#e-stk-ledger-411)).

#### INV-R-318 Pooled batch pricing
- Pool history: the previous active pair row before the instant (queue decoded; 1 ms extension without creation); separate pool balances only for Moving Average with pooled valuation off ([E-STK-LEDGER-420](/kb/rules/e-stk-ledger-4/#e-stk-ledger-420)).
- Receipts take the bundle amount. Otherwise availability is legacy rows plus submitted active lines grouped by batch, excluding the current row and bundle and pick lists; with previous history and outside the separate pool balances above, legacy warehouse figures are added and then every availability key is overwritten with warehouse totals ([E-STK-LEDGER-421](/kb/rules/e-stk-ledger-4/#e-stk-ledger-421)).
- Per batch: balance value / units when both positive; else warehouse totals less separately valued batches when both positive; else whole warehouse quotient when both positive; else zero. Value = rate x signed quantity, pools updated, only named bundle lines written ([E-STK-LEDGER-412](/kb/rules/e-stk-ledger-4/#e-stk-ledger-412)).

#### INV-R-319 Serial rates from inward history
Positive movements take the bundle total. Otherwise serials are taken (in groups of 500) and matched to submitted non-cancelled inward lines, excluding a given voucher; the newest by instant then creation in this warehouse gives each rate (tie needs an active ledger row). Zero is known; only missing rates use legacy pricing. Rate = absolute total / movement quantity; a zero reconciliation gives zero ([E-STK-LEDGER-406](/kb/rules/e-stk-ledger-4/#e-stk-ledger-406)).
Legacy: outside Standard Cost, typed serials only without bundle and with serial valuation on; positive quantities use the bundle total; else, for a non-cancelled entry, an unmatched serial takes the same-company serial purchase rate (not during replay when the bypass setting is on), else the latest positive unbundled movement of item, warehouse and company at or before the instant containing it; missing ones add nothing; rate = absolute change per unit ([E-STK-LEDGER-407](/kb/rules/e-stk-ledger-4/#e-stk-ledger-407)).

#### INV-R-320 Dispatching bundle pricing on documents
- Only Inward or Outward bundles of other than installation notes, job cards, maintenance schedules and pick lists, for non-negative movements or negative returns outside reconciliation and capitalisation. A linked return (flag and original both set, on delivery notes, sales, purchase and point-of-sale invoices, purchase receipts and subcontracting receipts) uses original pricing; only Inward falls back to ordinary pricing when none is found ([E-STK-LEDGER-488](/kb/rules/e-stk-ledger-4/#e-stk-ledger-488)).
- A negative movement of a reconciliation or capitalisation, or a non-return, prices by children: serials if any child has one, else batches (last row wins a repeated number), seeded with previous warehouse state; empty input saves nothing ([E-STK-LEDGER-298](/kb/rules/e-stk-ledger-3/#e-stk-ledger-298), [E-STK-LEDGER-300](/kb/rules/e-stk-ledger-3/#e-stk-ledger-300)).
- A nonexistent bundle is skipped. A movement not priced by children saves incoming rates and recalculates quantity and amount; then carry the last child queue to the warehouse state and save header quantity, total and average (zero for zero units) without moving modification time ([E-STK-LEDGER-298](/kb/rules/e-stk-ledger-3/#e-stk-ledger-298)).

#### INV-R-321 Writing outward bundle rates and value
Per child compute rate and signed value; skip the write only when rate matches at currency precision and no queue exists; write rate, value and non-empty queue; header total and average (zero quantity gives zero) ([E-STK-LEDGER-301](/kb/rules/e-stk-ledger-3/#e-stk-ledger-301)). The bundle value applied to the ledger: start with bundle total; an inward transfer replaces it with the outward value (incoming rate per unit); a produced row then uses production rate x movement; add to value with near-zero cleanup; quantity grows by ledger movement at float precision even if children differ; rate = value / quantity unless rounded zero, then kept ([E-STK-LEDGER-299](/kb/rules/e-stk-ledger-3/#e-stk-ledger-299)).

#### INV-R-322 Produced bundle rates
For a positive Manufacture or Repack row with bundle valuation, children whose rate differs from the production rate take it (value = quantity x rate), in batches of 1000; header amounts and average recomputed (zero for net zero units) ([E-STK-LEDGER-307](/kb/rules/e-stk-ledger-3/#e-stk-ledger-307)).

#### INV-R-323 Outward batch checks on the document path
Skipped for serial items with per-serial valuation off. Child quantities and values are stored negative (serial at most 1), total used as movement; serial or batch pricing with child queues; available batch quantity is rounded at child precision (plus the child's quantity on a submitted bundle). Without negative stock permission a negative batch balance is refused naming batch, item, warehouse and quantity, except a reconciliation line whose absolute count equals the shortage ([E-STK-LEDGER-496](/kb/rules/e-stk-ledger-4/#e-stk-ledger-496)). See INV-R-091.

#### INV-R-324 Original rows for tracked returns
Resolve the original line through the voucher's link (packed parent on a sales miss); take submitted lines of active bundles of the original in bundle creation then line order, limited on purchase receipts, purchase invoices and subcontracting receipts to the current warehouse when it is an original accepted or rejected warehouse; for packed sales the matching delivered bundle's rows go last and win ([E-STK-LEDGER-489](/kb/rules/e-stk-ledger-4/#e-stk-ledger-489)). Without a subcontract line link, follow the returned supplied row to the original consumed rows (excluding the rejected warehouse); other tracked returns without bundle results read unbundled ledger rows: last rate per serial (value per unit on issues) and, as those rows carry no quantity, the last row's rate per batch; a batch price from bundle rows = sum(units x rate) / units from the last contributing bundle ([E-STK-LEDGER-490](/kb/rules/e-stk-ledger-4/#e-stk-ledger-490)). No return line gives no original prices ([E-STK-LEDGER-489](/kb/rules/e-stk-ledger-4/#e-stk-ledger-489)).

#### INV-R-325 Applying original rates to returns
Membership of serials and batches in the original is checked except during replay outside tests; a missing one is refused naming it and the original voucher. Rates are not written for serial items with per-serial pricing off. Serial rate, else batch rate; on replay a missing one takes the sorted key at the line's position. FIFO and LIFO pooled batch lines maintain a queue seeded from the previous one, using purchase-return matching; rate, value and queue are saved ([E-STK-LEDGER-491](/kb/rules/e-stk-ledger-4/#e-stk-ledger-491)). Outward returns without serials: individually valued batches with non-zero availability take the current absolute batch average (zero included), except Moving Average with pooled valuation ([E-STK-LEDGER-492](/kb/rules/e-stk-ledger-4/#e-stk-ledger-492)).

#### INV-R-326 Inward bundle price and lines
- Initial price: the linked line's valuation rate (sales documents incoming rate, point-of-sale rate; subcontracting receipt rate of supplied else item row); packed incoming rate when a sales line has none; for rejected purchase transit stock the sales incoming rate / factor ([E-STK-LEDGER-493](/kb/rules/e-stk-ledger-4/#e-stk-ledger-493)).
- Per line prefer the transfer identity rate, else original consumed identity rate (non-rejected supplied returns), else the row rate. Rejected units are zero on subcontracting receipt or when unvalued by settings, except transit. Skip unchanged lines; a packed fallback keeps an existing child rate; FIFO or LIFO unflagged batches extend the queue ([E-STK-LEDGER-494](/kb/rules/e-stk-ledger-4/#e-stk-ledger-494)).
- Transfer identity rate: outward bundles of the same line and item (submitted preferred), last rate per serial and batch, plus per-unit additional cost (stock entry, source needed), nothing (delivery or sales invoice, target needed) or landed charges (purchase, source needed, none for rejected or zero quantity); none when tracking pricing is disabled or for serial items with per-serial pricing off ([E-STK-LEDGER-495](/kb/rules/e-stk-ledger-4/#e-stk-ledger-495)).

### 4.39 Accounting details, scanning and request records

#### INV-R-327 Normalising accounting sides before comparison
For each expected row of a submitted voucher, in company, account and transaction currency independently: flip both signs when both sides are equal and negative; move a negative side to the other; with net posting on and both non-zero keep the difference on the larger side (tie clears both); then compare or repost ([E-STK-LEDGER-434](/kb/rules/e-stk-ledger-4/#e-stk-ledger-434)).

#### INV-R-328 Closed accounting period and request creation
A typed request is checked against enabled company accounting periods containing its posting date and closing its type; only a user holding the first matching period's exempt role passes; otherwise creation or cancellation of the movements is refused naming the period ([E-STK-LEDGER-398](/kb/rules/e-stk-ledger-4/#e-stk-ledger-398)).

#### INV-R-329 Revaluation request and settings defaults
- Status is read-only, starts Queued and allows In Progress, Completed, Skipped, Failed, Cancelled. Negative stock defaults on; landed cost, zero rate, recalculate rate, skip unchanged, scheduler-created, rebuild ledgers and accounting-only default off. Progress index, accounting index (0), counts and checkpoint file are system maintained. Amendment copies none of status, error log, scheduler flag, progress or file ([E-STK-LEDGER-379](/kb/rules/e-stk-ledger-4/#e-stk-ledger-379)).
- Changing the basis in the editor clears the fields of the other basis; choosing voucher type and number sets the company from the voucher, needing write permission ([E-STK-LEDGER-368](/kb/rules/e-stk-ledger-4/#e-stk-ledger-368)).
- Settings: item-based reposting on; parallel and separate accounting reposting off and shown only with item-based (saving forces only parallel off, INV-R-229); worker count 4; weekly repair and legacy serial-rate bypass off ([E-STK-LEDGER-389](/kb/rules/e-stk-ledger-4/#e-stk-ledger-389)).
- Ledger entry flags (cancelled, recalculate, serial, batch, adjustment, automatic bundle) default off; tracking flags come from the item ([E-STK-LEDGER-386](/kb/rules/e-stk-ledger-4/#e-stk-ledger-386)).

#### INV-R-330 Warehouse defaulting from a scan
With item context and overwrite requested: the context's set warehouse, else the first accessible default of item, item group, brand for the company, else the context warehouse, else the accessible company default. Without user warehouse restrictions any non-empty default is accessible. The context values are not permission checked ([E-STK-LEDGER-405](/kb/rules/e-stk-ledger-4/#e-stk-ledger-405)).

#### INV-R-331 Serial and batch data in closing snapshots
For a company closing, ageing layers come from a previous completed closing through the cutoff unless reuse is disabled; serial items are skipped; an undecodable or missing saved queue abandons reuse and replays history; queue, quantities, rate and batch dates are stored for non-serial pairs only ([E-STK-LEDGER-404](/kb/rules/e-stk-ledger-4/#e-stk-ledger-404)). See INV-R-081.

### 4.40 Closing balance construction

#### INV-R-332 Inputs and grouping of a closing
- Missing dimensions are added to the columns; ledger rows are filtered by inclusive posting dates and other filters and ordered by posting instant; batch-tracked rows are joined to bundle lines for batch, quantity and value ([E-STK-LEDGER-086](/kb/rules/e-stk-ledger-1/#e-stk-ledger-086)).
- Opening balances come from the previous closing (none gives empty), filtered on ordinary fields; the dimension key recognises only "unset"; batch mode needs a batch and no dimension ([E-STK-LEDGER-092](/kb/rules/e-stk-ledger-1/#e-stk-ledger-092)).
- A key is the field values; a new group takes child quantity, else movement, else the recorded balance, plus value change and item group, name and unit ([E-STK-LEDGER-090](/kb/rules/e-stk-ledger-1/#e-stk-ledger-090)). Later rows add child quantity or movement and the attributed value; a row without child quantity or movement but with a recorded balance replaces the quantity, for every key it contributes to ([E-STK-LEDGER-091](/kb/rules/e-stk-ledger-1/#e-stk-ledger-091)).
- Attribution: the plain item-warehouse pair takes a ledger row's value change once even when joined to several lines; other keys take the line change (even zero) else the ledger change ([E-STK-LEDGER-089](/kb/rules/e-stk-ledger-1/#e-stk-ledger-089)).

### 4.41 Production reservations and reconciliation line refresh

#### INV-R-333 Production order reservation quantity
For an item and source warehouse use submitted orders not Stopped, Completed or Closed whose target demand exceeds transferred or consumed units, excluding items made by an earlier operation of the same order (operation index below the input's operation row) ([E-STK-LEDGER-391](/kb/rules/e-stk-ledger-4/#e-stk-ledger-391)).
- Target = required units; when completion uses manufactured quantity and process loss is positive, required x (ordered + lost) / ordered, rounded up for whole-number stock units ([E-STK-LEDGER-391](/kb/rules/e-stk-ledger-4/#e-stk-ledger-391)).
- Reservation = sum of max(0, min(target - usage, target - subcontracted quantity)), where usage is transferred units when transfer is required, consumed units when it is skipped ([E-STK-LEDGER-391](/kb/rules/e-stk-ledger-4/#e-stk-ledger-391)).
- The optional plan-check path sums original requirements of submitted orders linked to a plan, ignoring status, prior operation and usage; a non-empty plan list restricts either path; an empty sum is zero ([E-STK-LEDGER-391](/kb/rules/e-stk-ledger-4/#e-stk-ledger-391)).

#### INV-R-334 Plan reservation net of production orders
Plan demand combines required materials of material request plan items and in-house subassemblies (finished goods warehouse) per submitted plan not Completed or Closed, and warehouse; no plan gives nothing ([E-STK-LEDGER-392](/kb/rules/e-stk-ledger-4/#e-stk-ledger-392)).
1. Per plan subtract submitted work order required inputs at matching non-blank source warehouses, flooring each remainder at zero.
2. Matched = total plan - total remaining; unmatched = min(total order requirements - matched, total remaining).
3. Warehouse contribution = remaining x (1 - unmatched / total remaining), summed; zero when total remaining is zero ([E-STK-LEDGER-392](/kb/rules/e-stk-ledger-4/#e-stk-ledger-392)).

#### INV-R-335 Current quantity and amount on a reconciliation line
During forward replay, outside adjustment vouchers:
- Current units: the absolute rounded total of the current bundle; else zero for a selected serial subset with a new bundle and full count off; else, from the line's active ledger anchor, the latest active pair row strictly earlier by instant and creation (zero when none); without an anchor the line keeps its quantity; rounded at current quantity precision ([E-STK-LEDGER-459](/kb/rules/e-stk-ledger-4/#e-stk-ledger-459)).
- Line without adjustment marker: amount difference = sum of its active value differences rounded; current amount = round(round(counted quantity x rate) - difference); current rate = current amount / current units (zero without units); quantity difference = counted - current. Modification time unchanged ([E-STK-LEDGER-457](/kb/rules/e-stk-ledger-4/#e-stk-ledger-457)).
- Line marked by an active adjustment movement: current quantity, rate and value come from the preceding position (or zeros), amount = current amount, quantity difference zero, amount difference = rounded adjustment change ([E-STK-LEDGER-458](/kb/rules/e-stk-ledger-4/#e-stk-ledger-458)).

## 10. Do not copy without a decision

These rows add to the list in part 5.

| What the code does | Why doubtful | Rules |
| --- | --- | --- |
| A scoped warehouse account map is not rebuilt within a request after a warehouse or company account changes; the unique-account inference accepts a disabled account | Stale or unusable accounts | ([E-STK-LEDGER-002](/kb/rules/e-stk-ledger-1/#e-stk-ledger-002), [E-STK-LEDGER-004](/kb/rules/e-stk-ledger-1/#e-stk-ledger-004)) |
| A stock entry linked to a purchase order updates old-flow supplied rows but refreshes the balance from the subcontracting order source | Old-flow demand disappears from the balance | ([E-STK-LEDGER-012](/kb/rules/e-stk-ledger-1/#e-stk-ledger-012)) |
| Serial count correction inserts an unsubmitted ledger record with validation bypassed, does not update the balance, orders history by date only and records even a zero difference | Half-posted data in the ledger | ([E-STK-LEDGER-027](/kb/rules/e-stk-ledger-1/#e-stk-ledger-027), [E-STK-LEDGER-028](/kb/rules/e-stk-ledger-1/#e-stk-ledger-028)) |
| Converting requests also skips requests already In Progress, writes settings and statuses directly and does not check whether the mode is already on | Work can be lost; save checks bypassed | ([E-STK-LEDGER-031](/kb/rules/e-stk-ledger-1/#e-stk-ledger-031)) |
| A missing posting time reaches the date combination before the midnight default and fails | Unclear error in place of a default | ([E-STK-LEDGER-034](/kb/rules/e-stk-ledger-1/#e-stk-ledger-034)) |
| Ledger-level expiry check ignores batches inside bundles | Expired stock passes this gate | ([E-STK-LEDGER-037](/kb/rules/e-stk-ledger-1/#e-stk-ledger-037)) |
| A balance enquiry locks serial records and ignores dimension filters for serials | Read with write locks; inconsistent result | ([E-STK-LEDGER-143](/kb/rules/e-stk-ledger-2/#e-stk-ledger-143)) |
| A child accounting request is queued again after its predecessor ran or failed | Duplicate accounting work | ([E-STK-LEDGER-137](/kb/rules/e-stk-ledger-2/#e-stk-ledger-137)) |
| Replay method falls back to stock settings and FIFO when the company has none, the standard cost helper and priming do not | Different methods for one item | ([E-STK-LEDGER-196](/kb/rules/e-stk-ledger-2/#e-stk-ledger-196), [E-STK-LEDGER-224](/kb/rules/e-stk-ledger-2/#e-stk-ledger-224)) |
| A serial counted by fractional layers can appear in more than one line; a batch key produced by priming is passed as a serial number; primed batch quantities are not added when serial balances exist | Wrong counts in adjustments | ([E-STK-LEDGER-213](/kb/rules/e-stk-ledger-2/#e-stk-ledger-213), [E-STK-LEDGER-223](/kb/rules/e-stk-ledger-2/#e-stk-ledger-223), [E-STK-LEDGER-226](/kb/rules/e-stk-ledger-2/#e-stk-ledger-226)) |
| Line comparison sorts a missing batch against a text batch and fails | Unhandled error | ([E-STK-LEDGER-220](/kb/rules/e-stk-ledger-2/#e-stk-ledger-220)) |
| Line current figures are not refreshed for an adjustment | Displayed figures disagree with the total | ([E-STK-LEDGER-229](/kb/rules/e-stk-ledger-2/#e-stk-ledger-229)) |
| The latest-adjustment lookup has no company condition or tie-break | Arbitrary voucher reported | ([E-STK-LEDGER-238](/kb/rules/e-stk-ledger-2/#e-stk-ledger-238)) |
| Reserved quantity is read once at the run's starting instant and reused | Later reservations or releases ignored | ([E-STK-LEDGER-265](/kb/rules/e-stk-ledger-3/#e-stk-ledger-265)) |
| Later-activity counts cached before insertion are reused for the same voucher | Stale answer | ([E-STK-LEDGER-417](/kb/rules/e-stk-ledger-4/#e-stk-ledger-417)) |
| Condition text is inserted into the range query unescaped; a predecessor lookup excluding the voucher with no number matches nothing | Injection risk and silent miss | ([E-STK-LEDGER-333](/kb/rules/e-stk-ledger-3/#e-stk-ledger-333), [E-STK-LEDGER-336](/kb/rules/e-stk-ledger-3/#e-stk-ledger-336)) |
| Missing-rate refusal for additional cost currency cannot fire because the lookup returns 1 | A foreign cost can be booked at rate 1 | ([E-STK-LEDGER-471](/kb/rules/e-stk-ledger-4/#e-stk-ledger-471)) |
| A return against an original external receipt leaves the line valuation rate unchanged | Line and ledger may disagree | ([E-STK-LEDGER-316](/kb/rules/e-stk-ledger-3/#e-stk-ledger-316)) |
| The On Net Total remainder is assigned by row position; a skipped last position loses it | Tax not capitalised | ([E-STK-LEDGER-485](/kb/rules/e-stk-ledger-4/#e-stk-ledger-485)) |
| A packed row is unlinked under a child type name that does not match the delivery note line type | Links may remain | ([E-STK-LEDGER-430](/kb/rules/e-stk-ledger-4/#e-stk-ledger-430)) |
| Point-of-sale returns have no original-row field; replay substitution of a missing return rate by position is not bounds checked | Undefined result or crash | ([E-STK-LEDGER-489](/kb/rules/e-stk-ledger-4/#e-stk-ledger-489), [E-STK-LEDGER-491](/kb/rules/e-stk-ledger-4/#e-stk-ledger-491)) |
| Default warehouses are filtered by user permission but the context warehouses are not | Access rule applied unevenly | ([E-STK-LEDGER-405](/kb/rules/e-stk-ledger-4/#e-stk-ledger-405)) |
| The full pair rebuild is refused by any period closing or freeze | Repair tool unusable in practice | ([E-STK-LEDGER-506](/kb/rules/e-stk-ledger-4/#e-stk-ledger-506)) |
| Valuation-rate refresh inside subcontract recalculation can stop a repost | Background failure from a lookup | ([E-STK-LEDGER-478](/kb/rules/e-stk-ledger-4/#e-stk-ledger-478)) |

## 11. Open questions

These add to the questions in part 5.

1. Are the declared stock roles and item groups applied at installation? No reader of the declaration was found ([E-STK-LEDGER-001](/kb/rules/e-stk-ledger-1/#e-stk-ledger-001)).
2. Is the posting instant filled on the manually inserted serial correction record, which is never validated ([E-STK-LEDGER-028](/kb/rules/e-stk-ledger-1/#e-stk-ledger-028))?
3. If one replacement request is refused during conversion, are the earlier ones rolled back ([E-STK-LEDGER-031](/kb/rules/e-stk-ledger-1/#e-stk-ledger-031))?
4. Which accounts and amounts does the accounting replay regenerate, and how are differing account currencies converted ([E-STK-LEDGER-126](/kb/rules/e-stk-ledger-2/#e-stk-ledger-126), [E-STK-LEDGER-231](/kb/rules/e-stk-ledger-2/#e-stk-ledger-231))?
5. Which exchange source supplies a missing rate for a foreign additional cost on a given date ([E-STK-LEDGER-471](/kb/rules/e-stk-ledger-4/#e-stk-ledger-471))?
6. What is priced for a positive quantity on the legacy serial or direct batch path when no bundle is supplied ([E-STK-LEDGER-407](/kb/rules/e-stk-ledger-4/#e-stk-ledger-407), [E-STK-LEDGER-408](/kb/rules/e-stk-ledger-4/#e-stk-ledger-408))?
7. What does bundle creation do with a batch key passed as a serial number ([E-STK-LEDGER-226](/kb/rules/e-stk-ledger-2/#e-stk-ledger-226))?
8. The batch reservation check and its availability steps have no caller ([E-STK-LEDGER-462](/kb/rules/e-stk-ledger-4/#e-stk-ledger-462), [E-STK-LEDGER-466](/kb/rules/e-stk-ledger-4/#e-stk-ledger-466)). Should the new product enforce such a check (compare INV-R-120)?
9. How does the ageing report carry individual dates between warehouses ([E-STK-LEDGER-404](/kb/rules/e-stk-ledger-4/#e-stk-ledger-404))?
10. Should the replay and the live ledger use the same valuation method fallback ([E-STK-LEDGER-196](/kb/rules/e-stk-ledger-2/#e-stk-ledger-196), and INV-R-014)?

## 12. Traceability

Test hints are suggested checks; where the rules name source tests, up to two are listed.

| Requirement | Rules | Test hint |
| --- | --- | --- |
| INV-R-201 | [E-STK-LEDGER-001](/kb/rules/e-stk-ledger-1/#e-stk-ledger-001) | A fresh installation has the four roles and the two item groups. |
| INV-R-202 | [E-STK-LEDGER-002](/kb/rules/e-stk-ledger-1/#e-stk-ledger-002) | A child with no account under a parent resolved by company default gets the same account. |
| INV-R-203 | [E-STK-LEDGER-003](/kb/rules/e-stk-ledger-1/#e-stk-ledger-003), [E-STK-LEDGER-004](/kb/rules/e-stk-ledger-1/#e-stk-ledger-004) | Two Stock accounts, no default, leaf warehouse without account: refused. |
| INV-R-204 | [E-STK-LEDGER-010](/kb/rules/e-stk-ledger-1/#e-stk-ledger-010) | Plan with no demand and a zero figure leaves the balance untouched. |
| INV-R-205 | [E-STK-LEDGER-011](/kb/rules/e-stk-ledger-1/#e-stk-ledger-011) | One projected write, after both reservations are current. |
| INV-R-206 | [E-STK-LEDGER-012](/kb/rules/e-stk-ledger-1/#e-stk-ledger-012) | Order A short 5 and order B over-supplied by 3 reserve 5, not 2. |
| INV-R-207 | [E-STK-LEDGER-013](/kb/rules/e-stk-ledger-1/#e-stk-ledger-013) | Reserve 10, deliver 4: figure 6 and projected unchanged. |
| INV-R-208 | [E-STK-LEDGER-017](/kb/rules/e-stk-ledger-1/#e-stk-ledger-017), [E-STK-LEDGER-026](/kb/rules/e-stk-ledger-1/#e-stk-ledger-026) | Writing the same figures again causes no write. |
| INV-R-209 | [E-STK-LEDGER-027](/kb/rules/e-stk-ledger-1/#e-stk-ledger-027), [E-STK-LEDGER-028](/kb/rules/e-stk-ledger-1/#e-stk-ledger-028) | Three serials in register, balance 2: a record of +1 and a revaluation request. |
| INV-R-210 | [E-STK-LEDGER-034](/kb/rules/e-stk-ledger-1/#e-stk-ledger-034) | An entry with a missing warehouse and an expired batch reports the warehouse field. |
| INV-R-211 | [E-STK-LEDGER-035](/kb/rules/e-stk-ledger-1/#e-stk-ledger-035), [E-STK-LEDGER-036](/kb/rules/e-stk-ledger-1/#e-stk-ledger-036) | A zero-quantity delivery entry is refused; a zero-quantity reconciliation entry is accepted. |
| INV-R-212 | [E-STK-LEDGER-037](/kb/rules/e-stk-ledger-1/#e-stk-ledger-037) | Issue of a batch that expired yesterday from a non-exempt voucher is refused. |
| INV-R-213 | [E-STK-LEDGER-161](/kb/rules/e-stk-ledger-2/#e-stk-ledger-161), [E-STK-LEDGER-159](/kb/rules/e-stk-ledger-2/#e-stk-ledger-159), [E-STK-LEDGER-160](/kb/rules/e-stk-ledger-2/#e-stk-ledger-160) | Post to a warehouse of another company; refused. |
| INV-R-214 | [E-STK-LEDGER-038](/kb/rules/e-stk-ledger-1/#e-stk-ledger-038) | A supplied year that does not win the ordering is replaced. |
| INV-R-215 | [E-STK-LEDGER-170](/kb/rules/e-stk-ledger-2/#e-stk-ledger-170), [E-STK-LEDGER-171](/kb/rules/e-stk-ledger-2/#e-stk-ledger-171) | A 25 hour duration becomes 01:00. |
| INV-R-216 | [E-STK-LEDGER-047](/kb/rules/e-stk-ledger-1/#e-stk-ledger-047), [E-STK-LEDGER-397](/kb/rules/e-stk-ledger-4/#e-stk-ledger-397) | Matching flags cause no write. |
| INV-R-217 | [E-STK-LEDGER-041](/kb/rules/e-stk-ledger-1/#e-stk-ledger-041) | 5 in project A, issue 6 for project A: refused although other projects hold stock. |
| INV-R-218 | [E-STK-LEDGER-042](/kb/rules/e-stk-ledger-1/#e-stk-ledger-042), [E-STK-LEDGER-043](/kb/rules/e-stk-ledger-1/#e-stk-ledger-043) | Back-date an issue that leaves a later voucher at -1 for the dimension: refused. |
| INV-R-219 | [E-STK-LEDGER-044](/kb/rules/e-stk-ledger-1/#e-stk-ledger-044), [E-STK-LEDGER-045](/kb/rules/e-stk-ledger-1/#e-stk-ledger-045) | Receive serial S for project A, issue it for project B: refused. |
| INV-R-220 | [E-STK-LEDGER-142](/kb/rules/e-stk-ledger-2/#e-stk-ledger-142), [E-STK-LEDGER-143](/kb/rules/e-stk-ledger-2/#e-stk-ledger-143) | An unknown dimension key is refused. |
| INV-R-221 | [E-STK-LEDGER-144](/kb/rules/e-stk-ledger-2/#e-stk-ledger-144), [E-STK-LEDGER-145](/kb/rules/e-stk-ledger-2/#e-stk-ledger-145) | A group warehouse returns the sum of its leaves. |
| INV-R-222 | [E-STK-LEDGER-139](/kb/rules/e-stk-ledger-2/#e-stk-ledger-139) | An entry dated today at a future time counts. |
| INV-R-223 | [E-STK-LEDGER-168](/kb/rules/e-stk-ledger-2/#e-stk-ledger-168), [E-STK-LEDGER-169](/kb/rules/e-stk-ledger-2/#e-stk-ledger-169) | Scan the batch of a serial item; refused. |
| INV-R-224 | [E-STK-LEDGER-151](/kb/rules/e-stk-ledger-2/#e-stk-ledger-151), [E-STK-LEDGER-153](/kb/rules/e-stk-ledger-2/#e-stk-ledger-153), [E-STK-LEDGER-154](/kb/rules/e-stk-ledger-2/#e-stk-ledger-154) | A Standard Cost item with a bundle gets the standard rate. |
| INV-R-225 | [E-STK-LEDGER-152](/kb/rules/e-stk-ledger-2/#e-stk-ledger-152) | Setting on, one of two batches marked: batch pricing used. |
| INV-R-226 | [E-STK-LEDGER-157](/kb/rules/e-stk-ledger-2/#e-stk-ledger-157) | Layers 5 at 10 and 5 at 20, quantity -5 under FIFO: rate 10. |
| INV-R-227 | [E-STK-LEDGER-158](/kb/rules/e-stk-ledger-2/#e-stk-ledger-158) | "A,B,A" is refused; two serials for quantity 3 are refused. |
| INV-R-228 | [E-STK-LEDGER-164](/kb/rules/e-stk-ledger-2/#e-stk-ledger-164) | Cancel an issue of 2 that removed value 30: rate 15. |
| INV-R-229 | [E-STK-LEDGER-029](/kb/rules/e-stk-ledger-1/#e-stk-ledger-029) | Turn item-based off: parallel is off after save. |
| INV-R-230 | [E-STK-LEDGER-031](/kb/rules/e-stk-ledger-1/#e-stk-ledger-031), [E-STK-LEDGER-032](/kb/rules/e-stk-ledger-1/#e-stk-ledger-032) | Two vouchers touching one pair on 1 and 5 May give one request from 1 May 00:00:01. |
| INV-R-231 | [E-STK-LEDGER-106](/kb/rules/e-stk-ledger-1/#e-stk-ledger-106) | A saved request always allows negative stock. |
| INV-R-232 | [E-STK-LEDGER-102](/kb/rules/e-stk-ledger-1/#e-stk-ledger-102) | Date on the closing end date is refused. |
| INV-R-233 | [E-STK-LEDGER-104](/kb/rules/e-stk-ledger-1/#e-stk-ledger-104) | A later delivery in a closed period is reported. |
| INV-R-234 | [E-STK-LEDGER-114](/kb/rules/e-stk-ledger-1/#e-stk-ledger-114) | Parent still In Progress: child stays Queued. |
| INV-R-235 | [E-STK-LEDGER-119](/kb/rules/e-stk-ledger-1/#e-stk-ledger-119) | Add landed cost after receipt: line rate changes before replay. |
| INV-R-236 | [E-STK-LEDGER-125](/kb/rules/e-stk-ledger-2/#e-stk-ledger-125) | A pair request with no saved list replays exactly its pair. |
| INV-R-237 | [E-STK-LEDGER-126](/kb/rules/e-stk-ledger-2/#e-stk-ledger-126) | Perpetual inventory off: no accounting replay. |
| INV-R-238 | [E-STK-LEDGER-127](/kb/rules/e-stk-ledger-2/#e-stk-ledger-127) | One pair without a coverage end: no upper bound. |
| INV-R-239 | [E-STK-LEDGER-137](/kb/rules/e-stk-ledger-2/#e-stk-ledger-137) | One voucher in a frozen period: it is logged, the others are queued. |
| INV-R-240 | [E-STK-LEDGER-128](/kb/rules/e-stk-ledger-2/#e-stk-ledger-128) | A timeout sends no mail. |
| INV-R-241 | [E-STK-LEDGER-113](/kb/rules/e-stk-ledger-1/#e-stk-ledger-113), [E-STK-LEDGER-136](/kb/rules/e-stk-ledger-2/#e-stk-ledger-136) | Window 22:00 to 06:00: dispatch at 23:00 allowed, at 12:00 refused. |
| INV-R-242 | [E-STK-LEDGER-131](/kb/rules/e-stk-ledger-2/#e-stk-ledger-131) | A failed job still triggers the next batch. |
| INV-R-243 | [E-STK-LEDGER-094](/kb/rules/e-stk-ledger-1/#e-stk-ledger-094) | A Failed request is never cleared. |
| INV-R-244 | [E-STK-LEDGER-166](/kb/rules/e-stk-ledger-2/#e-stk-ledger-166) | Freeze to 31 March with a queued request dated 30 March: refused. |
| INV-R-245 | [E-STK-LEDGER-061](/kb/rules/e-stk-ledger-1/#e-stk-ledger-061), [E-STK-LEDGER-062](/kb/rules/e-stk-ledger-1/#e-stk-ledger-062) | A pair with a queued request is not reported. |
| INV-R-246 | [E-STK-LEDGER-063](/kb/rules/e-stk-ledger-1/#e-stk-ledger-063) | A tampered balance quantity shows a non-zero quantity gap. |
| INV-R-247 | [E-STK-LEDGER-185](/kb/rules/e-stk-ledger-2/#e-stk-ledger-185), [E-STK-LEDGER-205](/kb/rules/e-stk-ledger-2/#e-stk-ledger-205), [E-STK-LEDGER-186](/kb/rules/e-stk-ledger-2/#e-stk-ledger-186) | A replay limited to a date still starts at the first entry of the pair. |
| INV-R-248 | [E-STK-LEDGER-195](/kb/rules/e-stk-ledger-2/#e-stk-ledger-195), [E-STK-LEDGER-206](/kb/rules/e-stk-ledger-2/#e-stk-ledger-206), [E-STK-LEDGER-207](/kb/rules/e-stk-ledger-2/#e-stk-ledger-207), [E-STK-LEDGER-208](/kb/rules/e-stk-ledger-2/#e-stk-ledger-208) | A reconciliation line lookup is needed only for entries that carry a line link. |
| INV-R-249 | [E-STK-LEDGER-194](/kb/rules/e-stk-ledger-2/#e-stk-ledger-194), [E-STK-LEDGER-196](/kb/rules/e-stk-ledger-2/#e-stk-ledger-196), [E-STK-LEDGER-197](/kb/rules/e-stk-ledger-2/#e-stk-ledger-197), [E-STK-LEDGER-200](/kb/rules/e-stk-ledger-2/#e-stk-ledger-200) | Float precision 0 is treated as 3. |
| INV-R-250 | [E-STK-LEDGER-201](/kb/rules/e-stk-ledger-2/#e-stk-ledger-201) | Two serials typed on one entry give two movements of one unit. |
| INV-R-251 | [E-STK-LEDGER-202](/kb/rules/e-stk-ledger-2/#e-stk-ledger-202), [E-STK-LEDGER-203](/kb/rules/e-stk-ledger-2/#e-stk-ledger-203) | A return from another warehouse than the receipt gets no preferred rate. |
| INV-R-252 | [E-STK-LEDGER-187](/kb/rules/e-stk-ledger-2/#e-stk-ledger-187), [E-STK-LEDGER-180](/kb/rules/e-stk-ledger-2/#e-stk-ledger-180), [E-STK-LEDGER-438](/kb/rules/e-stk-ledger-4/#e-stk-ledger-438) | A zero-quantity reconciliation that is not a reset leaves holdings unchanged. |
| INV-R-253 | [E-STK-LEDGER-437](/kb/rules/e-stk-ledger-4/#e-stk-ledger-437), [E-STK-LEDGER-439](/kb/rules/e-stk-ledger-4/#e-stk-ledger-439), [E-STK-LEDGER-504](/kb/rules/e-stk-ledger-4/#e-stk-ledger-504) | A count with no dimension and no bundle replaces the pool only. |
| INV-R-254 | [E-STK-LEDGER-440](/kb/rules/e-stk-ledger-4/#e-stk-ledger-440) | Issue of a serial never received is labelled fallback. |
| INV-R-255 | [E-STK-LEDGER-179](/kb/rules/e-stk-ledger-2/#e-stk-ledger-179), [E-STK-LEDGER-173](/kb/rules/e-stk-ledger-2/#e-stk-ledger-173), [E-STK-LEDGER-174](/kb/rules/e-stk-ledger-2/#e-stk-ledger-174), [E-STK-LEDGER-176](/kb/rules/e-stk-ledger-2/#e-stk-ledger-176), [E-STK-LEDGER-177](/kb/rules/e-stk-ledger-2/#e-stk-ledger-177), [E-STK-LEDGER-178](/kb/rules/e-stk-ledger-2/#e-stk-ledger-178) | Layers 5 at 10, receive -7 shortage then 7: one zero layer at the old rate. |
| INV-R-256 | [E-STK-LEDGER-180](/kb/rules/e-stk-ledger-2/#e-stk-ledger-180), [E-STK-LEDGER-181](/kb/rules/e-stk-ledger-2/#e-stk-ledger-181) | First-ever issue is priced from its own ledger rate. |
| INV-R-257 | [E-STK-LEDGER-182](/kb/rules/e-stk-ledger-2/#e-stk-ledger-182), [E-STK-LEDGER-183](/kb/rules/e-stk-ledger-2/#e-stk-ledger-183), [E-STK-LEDGER-184](/kb/rules/e-stk-ledger-2/#e-stk-ledger-184) | Issue a serial before receipt, then receive it: nothing held, nothing short. |
| INV-R-258 | [E-STK-LEDGER-441](/kb/rules/e-stk-ledger-4/#e-stk-ledger-441), [E-STK-LEDGER-442](/kb/rules/e-stk-ledger-4/#e-stk-ledger-442) | Emptying stock publishes value 0 exactly. |
| INV-R-259 | [E-STK-LEDGER-193](/kb/rules/e-stk-ledger-2/#e-stk-ledger-193) | Zero quantity keeps the previous rate. |
| INV-R-260 | [E-STK-LEDGER-192](/kb/rules/e-stk-ledger-2/#e-stk-ledger-192), [E-STK-LEDGER-204](/kb/rules/e-stk-ledger-2/#e-stk-ledger-204) | No effective cost gives value 0. |
| INV-R-261 | [E-STK-LEDGER-189](/kb/rules/e-stk-ledger-2/#e-stk-ledger-189), [E-STK-LEDGER-190](/kb/rules/e-stk-ledger-2/#e-stk-ledger-190) | Count-out entries leave the replayed pool unchanged until the last one. |
| INV-R-262 | [E-STK-LEDGER-209](/kb/rules/e-stk-ledger-2/#e-stk-ledger-209), [E-STK-LEDGER-219](/kb/rules/e-stk-ledger-2/#e-stk-ledger-219) | A difference of exactly 0.001 at precision 3 is planned. |
| INV-R-263 | [E-STK-LEDGER-210](/kb/rules/e-stk-ledger-2/#e-stk-ledger-210) | A batch at -5 excludes the pair. |
| INV-R-264 | [E-STK-LEDGER-211](/kb/rules/e-stk-ledger-2/#e-stk-ledger-211), [E-STK-LEDGER-212](/kb/rules/e-stk-ledger-2/#e-stk-ledger-212), [E-STK-LEDGER-213](/kb/rules/e-stk-ledger-2/#e-stk-ledger-213) | Two layers and one batch give two batch lines. |
| INV-R-265 | [E-STK-LEDGER-214](/kb/rules/e-stk-ledger-2/#e-stk-ledger-214), [E-STK-LEDGER-215](/kb/rules/e-stk-ledger-2/#e-stk-ledger-215) | A pick list bundle does not count. |
| INV-R-266 | [E-STK-LEDGER-216](/kb/rules/e-stk-ledger-2/#e-stk-ledger-216) | All pairs already correct: nothing is saved. |
| INV-R-267 | [E-STK-LEDGER-217](/kb/rules/e-stk-ledger-2/#e-stk-ledger-217), [E-STK-LEDGER-219](/kb/rules/e-stk-ledger-2/#e-stk-ledger-219), [E-STK-LEDGER-220](/kb/rules/e-stk-ledger-2/#e-stk-ledger-220), [E-STK-LEDGER-221](/kb/rules/e-stk-ledger-2/#e-stk-ledger-221) | Change one rate by a cent; refused. |
| INV-R-268 | [E-STK-LEDGER-446](/kb/rules/e-stk-ledger-4/#e-stk-ledger-446) | An open reservation on a changed item blocks the adjustment. |
| INV-R-269 | [E-STK-LEDGER-230](/kb/rules/e-stk-ledger-2/#e-stk-ledger-230) | First-ever company stock with a profit and loss account is refused. |
| INV-R-270 | [E-STK-LEDGER-222](/kb/rules/e-stk-ledger-2/#e-stk-ledger-222), [E-STK-LEDGER-223](/kb/rules/e-stk-ledger-2/#e-stk-ledger-223), [E-STK-LEDGER-224](/kb/rules/e-stk-ledger-2/#e-stk-ledger-224), [E-STK-LEDGER-225](/kb/rules/e-stk-ledger-2/#e-stk-ledger-225) | A pair with stock -2 is brought to zero before counting in. |
| INV-R-271 | [E-STK-LEDGER-226](/kb/rules/e-stk-ledger-2/#e-stk-ledger-226) | Count-out legs leave the line's bundle reference unchanged. |
| INV-R-272 | [E-STK-LEDGER-227](/kb/rules/e-stk-ledger-2/#e-stk-ledger-227) | Two lines allow a value gap of 0.03. |
| INV-R-273 | [E-STK-LEDGER-231](/kb/rules/e-stk-ledger-2/#e-stk-ledger-231), [E-STK-LEDGER-514](/kb/rules/e-stk-ledger-5/#e-stk-ledger-514) | A value increase of 50 debits inventory 50 and credits the expense account 50. |
| INV-R-274 | [E-STK-LEDGER-229](/kb/rules/e-stk-ledger-2/#e-stk-ledger-229), [E-STK-LEDGER-318](/kb/rules/e-stk-ledger-3/#e-stk-ledger-318) | After a replay changes a leg's value the header total follows. |
| INV-R-275 | [E-STK-LEDGER-228](/kb/rules/e-stk-ledger-2/#e-stk-ledger-228) | Cancel restores the original quantity and value. |
| INV-R-276 | [E-STK-LEDGER-238](/kb/rules/e-stk-ledger-2/#e-stk-ledger-238), [E-STK-LEDGER-516](/kb/rules/e-stk-ledger-5/#e-stk-ledger-516), [E-STK-LEDGER-515](/kb/rules/e-stk-ledger-5/#e-stk-ledger-515) | Adjustment bundles post although later entries use the serials. |
| INV-R-277 | [E-STK-LEDGER-246](/kb/rules/e-stk-ledger-2/#e-stk-ledger-246) | A zero-quantity receipt row writes nothing. |
| INV-R-278 | [E-STK-LEDGER-247](/kb/rules/e-stk-ledger-3/#e-stk-ledger-247) | A transfer within one dimension does not fail between its two legs. |
| INV-R-279 | [E-STK-LEDGER-248](/kb/rules/e-stk-ledger-3/#e-stk-ledger-248) | A landed cost cancellation shifts quantities without revaluing the cancelled row. |
| INV-R-280 | [E-STK-LEDGER-263](/kb/rules/e-stk-ledger-3/#e-stk-ledger-263), [E-STK-LEDGER-264](/kb/rules/e-stk-ledger-3/#e-stk-ledger-264), [E-STK-LEDGER-448](/kb/rules/e-stk-ledger-4/#e-stk-ledger-448) | A request with negative stock "off" still replays with it allowed. |
| INV-R-281 | [E-STK-LEDGER-265](/kb/rules/e-stk-ledger-3/#e-stk-ledger-265), [E-STK-LEDGER-302](/kb/rules/e-stk-ledger-3/#e-stk-ledger-302) | Balance 5, reserved 3, issue 3: shortage of 1. |
| INV-R-282 | [E-STK-LEDGER-266](/kb/rules/e-stk-ledger-3/#e-stk-ledger-266), [E-STK-LEDGER-333](/kb/rules/e-stk-ledger-3/#e-stk-ledger-333), [E-STK-LEDGER-332](/kb/rules/e-stk-ledger-3/#e-stk-ledger-332), [E-STK-LEDGER-334](/kb/rules/e-stk-ledger-3/#e-stk-ledger-334), [E-STK-LEDGER-335](/kb/rules/e-stk-ledger-3/#e-stk-ledger-335), [E-STK-LEDGER-336](/kb/rules/e-stk-ledger-3/#e-stk-ledger-336), [E-STK-LEDGER-362](/kb/rules/e-stk-ledger-3/#e-stk-ledger-362), [E-STK-LEDGER-340](/kb/rules/e-stk-ledger-3/#e-stk-ledger-340) | Two entries at one instant: the earlier created is the predecessor of the later. |
| INV-R-283 | [E-STK-LEDGER-284](/kb/rules/e-stk-ledger-3/#e-stk-ledger-284), [E-STK-LEDGER-331](/kb/rules/e-stk-ledger-3/#e-stk-ledger-331) | Cancel one of two same-instant receipts: the other is revalued. |
| INV-R-284 | [E-STK-LEDGER-268](/kb/rules/e-stk-ledger-3/#e-stk-ledger-268), [E-STK-LEDGER-269](/kb/rules/e-stk-ledger-3/#e-stk-ledger-269), [E-STK-LEDGER-277](/kb/rules/e-stk-ledger-3/#e-stk-ledger-277), [E-STK-LEDGER-278](/kb/rules/e-stk-ledger-3/#e-stk-ledger-278), [E-STK-LEDGER-281](/kb/rules/e-stk-ledger-3/#e-stk-ledger-281) | Pairs are processed in one time order, not pair by pair. |
| INV-R-285 | [E-STK-LEDGER-271](/kb/rules/e-stk-ledger-3/#e-stk-ledger-271) | A dependency arriving earlier than the pause point wakes the pair from that point. |
| INV-R-286 | [E-STK-LEDGER-279](/kb/rules/e-stk-ledger-3/#e-stk-ledger-279), [E-STK-LEDGER-280](/kb/rules/e-stk-ledger-3/#e-stk-ledger-280), [E-STK-LEDGER-337](/kb/rules/e-stk-ledger-3/#e-stk-ledger-337), [E-STK-LEDGER-338](/kb/rules/e-stk-ledger-3/#e-stk-ledger-338) | Repack output in another warehouse is revalued after its input. |
| INV-R-287 | [E-STK-LEDGER-259](/kb/rules/e-stk-ledger-3/#e-stk-ledger-259), [E-STK-LEDGER-252](/kb/rules/e-stk-ledger-3/#e-stk-ledger-252), [E-STK-LEDGER-258](/kb/rules/e-stk-ledger-3/#e-stk-ledger-258), [E-STK-LEDGER-452](/kb/rules/e-stk-ledger-4/#e-stk-ledger-452) | A crash after pair two resumes at pair three. |
| INV-R-288 | [E-STK-LEDGER-256](/kb/rules/e-stk-ledger-3/#e-stk-ledger-256), [E-STK-LEDGER-257](/kb/rules/e-stk-ledger-3/#e-stk-ledger-257), [E-STK-LEDGER-260](/kb/rules/e-stk-ledger-3/#e-stk-ledger-260), [E-STK-LEDGER-262](/kb/rules/e-stk-ledger-3/#e-stk-ledger-262), [E-STK-LEDGER-261](/kb/rules/e-stk-ledger-3/#e-stk-ledger-261), [E-STK-LEDGER-282](/kb/rules/e-stk-ledger-3/#e-stk-ledger-282) | A truncated checkpoint refuses resume. |
| INV-R-289 | [E-STK-LEDGER-329](/kb/rules/e-stk-ledger-3/#e-stk-ledger-329), [E-STK-LEDGER-330](/kb/rules/e-stk-ledger-3/#e-stk-ledger-330) | Cancel the only receipt: the balance shows zero. |
| INV-R-290 | [E-STK-LEDGER-417](/kb/rules/e-stk-ledger-4/#e-stk-ledger-417) | A later entry of the same voucher does not count. |
| INV-R-291 | [E-STK-LEDGER-403](/kb/rules/e-stk-ledger-4/#e-stk-ledger-403) | A backdated cheaper receipt lowers the project's consumption. |
| INV-R-292 | [E-STK-LEDGER-506](/kb/rules/e-stk-ledger-4/#e-stk-ledger-506) | A company with a submitted period closing cannot rebuild. |
| INV-R-293 | [E-STK-LEDGER-339](/kb/rules/e-stk-ledger-3/#e-stk-ledger-339) | A Failed request still counts. |
| INV-R-294 | [E-STK-LEDGER-295](/kb/rules/e-stk-ledger-3/#e-stk-ledger-295), [E-STK-LEDGER-313](/kb/rules/e-stk-ledger-3/#e-stk-ledger-313) | A concurrently cancelled row is not revived. |
| INV-R-295 | [E-STK-LEDGER-304](/kb/rules/e-stk-ledger-3/#e-stk-ledger-304), [E-STK-LEDGER-305](/kb/rules/e-stk-ledger-3/#e-stk-ledger-305) | A delivery replayed after a backdated receipt drops its old outgoing rate. |
| INV-R-296 | [E-STK-LEDGER-310](/kb/rules/e-stk-ledger-3/#e-stk-ledger-310), [E-STK-LEDGER-468](/kb/rules/e-stk-ledger-4/#e-stk-ledger-468), [E-STK-LEDGER-364](/kb/rules/e-stk-ledger-3/#e-stk-ledger-364) | A rejected supplier return is valued at zero. |
| INV-R-297 | [E-STK-LEDGER-297](/kb/rules/e-stk-ledger-3/#e-stk-ledger-297), [E-STK-LEDGER-324](/kb/rules/e-stk-ledger-3/#e-stk-ledger-324) | A batch priced at zero stays zero. |
| INV-R-298 | [E-STK-LEDGER-313](/kb/rules/e-stk-ledger-3/#e-stk-ledger-313), [E-STK-LEDGER-318](/kb/rules/e-stk-ledger-3/#e-stk-ledger-318), [E-STK-LEDGER-315](/kb/rules/e-stk-ledger-3/#e-stk-ledger-315), [E-STK-LEDGER-314](/kb/rules/e-stk-ledger-3/#e-stk-ledger-314), [E-STK-LEDGER-316](/kb/rules/e-stk-ledger-3/#e-stk-ledger-316), [E-STK-LEDGER-512](/kb/rules/e-stk-ledger-5/#e-stk-ledger-512), [E-STK-LEDGER-360](/kb/rules/e-stk-ledger-3/#e-stk-ledger-360), [E-STK-LEDGER-317](/kb/rules/e-stk-ledger-3/#e-stk-ledger-317), [E-STK-LEDGER-470](/kb/rules/e-stk-ledger-4/#e-stk-ledger-470) | Replay a transfer issue: the outgoing rate is the value change per unit, unrounded. |
| INV-R-299 | [E-STK-LEDGER-314](/kb/rules/e-stk-ledger-3/#e-stk-ledger-314) | A two-source repack is recalculated once when costs exist on every target. |
| INV-R-300 | [E-STK-LEDGER-365](/kb/rules/e-stk-ledger-3/#e-stk-ledger-365) | A count without its negative leg is replayed as movement. |
| INV-R-301 | [E-STK-LEDGER-471](/kb/rules/e-stk-ledger-4/#e-stk-ledger-471) | Charge 10.005 rounds before conversion. |
| INV-R-302 | [E-STK-LEDGER-472](/kb/rules/e-stk-ledger-4/#e-stk-ledger-472) | Shares of 100 over three equal rows are 33.33, 33.34, 33.33. |
| INV-R-303 | [E-STK-LEDGER-474](/kb/rules/e-stk-ledger-4/#e-stk-ledger-474), [E-STK-LEDGER-473](/kb/rules/e-stk-ledger-4/#e-stk-ledger-473) | A manual row keeps its zero rate. |
| INV-R-304 | [E-STK-LEDGER-475](/kb/rules/e-stk-ledger-4/#e-stk-ledger-475), [E-STK-LEDGER-476](/kb/rules/e-stk-ledger-4/#e-stk-ledger-476), [E-STK-LEDGER-477](/kb/rules/e-stk-ledger-4/#e-stk-ledger-477) | Consumed 1000, own by-product 200, 10 finished: rate 80. |
| INV-R-305 | [E-STK-LEDGER-470](/kb/rules/e-stk-ledger-4/#e-stk-ledger-470) | A cost change after the asset is submitted stops the repost. |
| INV-R-306 | [E-STK-LEDGER-478](/kb/rules/e-stk-ledger-4/#e-stk-ledger-478), [E-STK-LEDGER-479](/kb/rules/e-stk-ledger-4/#e-stk-ledger-479), [E-STK-LEDGER-480](/kb/rules/e-stk-ledger-4/#e-stk-ledger-480) | Allocation 10 percent leaves 90 percent of the basis on the main output. |
| INV-R-307 | [E-STK-LEDGER-468](/kb/rules/e-stk-ledger-4/#e-stk-ledger-468), [E-STK-LEDGER-469](/kb/rules/e-stk-ledger-4/#e-stk-ledger-469) | Return of the batch bought at 12 is priced at 12. |
| INV-R-308 | [E-STK-LEDGER-482](/kb/rules/e-stk-ledger-4/#e-stk-ledger-482), [E-STK-LEDGER-483](/kb/rules/e-stk-ledger-4/#e-stk-ledger-483), [E-STK-LEDGER-485](/kb/rules/e-stk-ledger-4/#e-stk-ledger-485) | Charge 100 over amounts 1, 1, 1 gives 33.33, 33.33, 33.34. |
| INV-R-309 | [E-STK-LEDGER-486](/kb/rules/e-stk-ledger-4/#e-stk-ledger-486), [E-STK-LEDGER-487](/kb/rules/e-stk-ledger-4/#e-stk-ledger-487) | See INV-R-070 for the rate formula. |
| INV-R-310 | [E-STK-LEDGER-481](/kb/rules/e-stk-ledger-4/#e-stk-ledger-481) | Factor 12: sales rate per stock unit times 12. |
| INV-R-311 | [E-STK-LEDGER-467](/kb/rules/e-stk-ledger-4/#e-stk-ledger-467) | No record at all: factor 1. |
| INV-R-312 | [E-STK-LEDGER-396](/kb/rules/e-stk-ledger-4/#e-stk-ledger-396) | A bundle of another voucher is refused. |
| INV-R-313 | [E-STK-LEDGER-397](/kb/rules/e-stk-ledger-4/#e-stk-ledger-397) | A bundle total 9.9 against ledger 10 is refused. |
| INV-R-314 | [E-STK-LEDGER-428](/kb/rules/e-stk-ledger-4/#e-stk-ledger-428), [E-STK-LEDGER-430](/kb/rules/e-stk-ledger-4/#e-stk-ledger-430) | Cancel a receipt: line bundle reference empties. |
| INV-R-315 | [E-STK-LEDGER-426](/kb/rules/e-stk-ledger-4/#e-stk-ledger-426), [E-STK-LEDGER-427](/kb/rules/e-stk-ledger-4/#e-stk-ledger-427) | Purchase return of a serial makes it Inactive. |
| INV-R-316 | [E-STK-LEDGER-408](/kb/rules/e-stk-ledger-4/#e-stk-ledger-408), [E-STK-LEDGER-421](/kb/rules/e-stk-ledger-4/#e-stk-ledger-421) | One flagged and one unflagged batch are priced differently. |
| INV-R-317 | [E-STK-LEDGER-409](/kb/rules/e-stk-ledger-4/#e-stk-ledger-409), [E-STK-LEDGER-410](/kb/rules/e-stk-ledger-4/#e-stk-ledger-410), [E-STK-LEDGER-411](/kb/rules/e-stk-ledger-4/#e-stk-ledger-411) | A drained batch is priced at its last known rate. |
| INV-R-318 | [E-STK-LEDGER-420](/kb/rules/e-stk-ledger-4/#e-stk-ledger-420), [E-STK-LEDGER-421](/kb/rules/e-stk-ledger-4/#e-stk-ledger-421), [E-STK-LEDGER-412](/kb/rules/e-stk-ledger-4/#e-stk-ledger-412) | A negative pool falls back to the warehouse rate. |
| INV-R-319 | [E-STK-LEDGER-406](/kb/rules/e-stk-ledger-4/#e-stk-ledger-406), [E-STK-LEDGER-407](/kb/rules/e-stk-ledger-4/#e-stk-ledger-407) | A serial received free is issued at zero. |
| INV-R-320 | [E-STK-LEDGER-488](/kb/rules/e-stk-ledger-4/#e-stk-ledger-488), [E-STK-LEDGER-298](/kb/rules/e-stk-ledger-3/#e-stk-ledger-298), [E-STK-LEDGER-300](/kb/rules/e-stk-ledger-3/#e-stk-ledger-300) | A missing bundle leaves no error (see Do not copy). |
| INV-R-321 | [E-STK-LEDGER-301](/kb/rules/e-stk-ledger-3/#e-stk-ledger-301), [E-STK-LEDGER-299](/kb/rules/e-stk-ledger-3/#e-stk-ledger-299) | Manufactured bundle value is production rate x quantity. |
| INV-R-322 | [E-STK-LEDGER-307](/kb/rules/e-stk-ledger-3/#e-stk-ledger-307) | Unchanged children are not rewritten. |
| INV-R-323 | [E-STK-LEDGER-496](/kb/rules/e-stk-ledger-4/#e-stk-ledger-496) | Issue 3 of a batch holding 2: refused. |
| INV-R-324 | [E-STK-LEDGER-489](/kb/rules/e-stk-ledger-4/#e-stk-ledger-489), [E-STK-LEDGER-490](/kb/rules/e-stk-ledger-4/#e-stk-ledger-490) | Returning two serials bought at different rates restores each rate. |
| INV-R-325 | [E-STK-LEDGER-491](/kb/rules/e-stk-ledger-4/#e-stk-ledger-491), [E-STK-LEDGER-492](/kb/rules/e-stk-ledger-4/#e-stk-ledger-492) | A batch not on the original is refused. |
| INV-R-326 | [E-STK-LEDGER-493](/kb/rules/e-stk-ledger-4/#e-stk-ledger-493), [E-STK-LEDGER-494](/kb/rules/e-stk-ledger-4/#e-stk-ledger-494), [E-STK-LEDGER-495](/kb/rules/e-stk-ledger-4/#e-stk-ledger-495) | Transfer with 2 per unit extra cost raises each serial by 2. |
| INV-R-327 | [E-STK-LEDGER-434](/kb/rules/e-stk-ledger-4/#e-stk-ledger-434) | Debit -5 becomes credit 5. |
| INV-R-328 | [E-STK-LEDGER-398](/kb/rules/e-stk-ledger-4/#e-stk-ledger-398) | Overlapping periods: the first decides. |
| INV-R-329 | [E-STK-LEDGER-379](/kb/rules/e-stk-ledger-4/#e-stk-ledger-379), [E-STK-LEDGER-368](/kb/rules/e-stk-ledger-4/#e-stk-ledger-368), [E-STK-LEDGER-389](/kb/rules/e-stk-ledger-4/#e-stk-ledger-389), [E-STK-LEDGER-386](/kb/rules/e-stk-ledger-4/#e-stk-ledger-386) | An amended request starts Queued. |
| INV-R-330 | [E-STK-LEDGER-405](/kb/rules/e-stk-ledger-4/#e-stk-ledger-405) | A restricted user skips an inaccessible item default. |
| INV-R-331 | [E-STK-LEDGER-404](/kb/rules/e-stk-ledger-4/#e-stk-ledger-404) | A damaged queue causes a full replay. |
| INV-R-332 | [E-STK-LEDGER-086](/kb/rules/e-stk-ledger-1/#e-stk-ledger-086), [E-STK-LEDGER-092](/kb/rules/e-stk-ledger-1/#e-stk-ledger-092), [E-STK-LEDGER-090](/kb/rules/e-stk-ledger-1/#e-stk-ledger-090), [E-STK-LEDGER-091](/kb/rules/e-stk-ledger-1/#e-stk-ledger-091), [E-STK-LEDGER-089](/kb/rules/e-stk-ledger-1/#e-stk-ledger-089) | A two-batch row adds its value once to the pair. |
| INV-R-333 | [E-STK-LEDGER-391](/kb/rules/e-stk-ledger-4/#e-stk-ledger-391) | Required 10, transferred 4, subcontracted 0: reserved 6. |
| INV-R-334 | [E-STK-LEDGER-392](/kb/rules/e-stk-ledger-4/#e-stk-ledger-392) | An order without a plan reduces the plan reservation proportionally. |
| INV-R-335 | [E-STK-LEDGER-459](/kb/rules/e-stk-ledger-4/#e-stk-ledger-459), [E-STK-LEDGER-457](/kb/rules/e-stk-ledger-4/#e-stk-ledger-457), [E-STK-LEDGER-458](/kb/rules/e-stk-ledger-4/#e-stk-ledger-458) | Count 10 at 5 with line value change 20 gives current amount 30. |
