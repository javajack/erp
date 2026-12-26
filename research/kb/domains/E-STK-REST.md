# E-STK-REST: Remaining stock documents, pages and helpers

Rule ids are E-STK-REST-nnn. A range means every rule between the two.

## Purpose and scope

This package holds the stock features that do not belong to a large document family. None of them keeps stock itself; they mostly read `Bin` and `Stock Ledger Entry`.

| Feature | What it is for | Rules |
|---|---|---|
| Quick Stock Balance | Look up quantity and value of one item in one warehouse on a date | E-STK-REST-001 to E-STK-REST-007, E-STK-REST-074 to E-STK-REST-078 |
| Stock Summary page | Bin quantities per item and warehouse, with quick move and add actions | E-STK-REST-008 to E-STK-REST-014, E-STK-REST-020, E-STK-REST-057 to E-STK-REST-065 |
| Warehouse Capacity Summary page | How full each putaway rule is | E-STK-REST-015 to E-STK-REST-017, E-STK-REST-066 to E-STK-REST-070 |
| Stock value charts | Value by item group and by warehouse | E-STK-REST-018, E-STK-REST-071 to E-STK-REST-073, E-STK-REST-156, E-STK-REST-157 |
| Stock levels on the Item form | The same item dashboard, for one saved stock item | E-STK-REST-155 |
| Valuation Rate Breakdown page | Explains, entry by entry, how a valuation rate came about | E-STK-REST-021 to E-STK-REST-056, E-STK-REST-084 to E-STK-REST-154 |
| Return valuation charges | Recomputes valuation charges on purchase returns | E-STK-REST-079 to E-STK-REST-083, E-STK-REST-159 |

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle | Rules |
|---|---|---|---|---|---|
| Quick Stock Balance | A single lookup form that is never saved by the user | `warehouse`, `item`, `date`, `item_barcode`, result `qty` and `value` | Item, Warehouse | Single record, not submittable; System Manager, Stock User and Stock Manager have create, read, write, delete and share | E-STK-REST-001 to E-STK-REST-004, E-STK-REST-007 |

It is the only document type defined here. Records from other areas that are read or created are `Bin`, `Stock Ledger Entry`, `Stock Entry`, `Putaway Rule`, `Warehouse`, `Item` and `Repost Item Valuation`.

## Lifecycle and states

No document of this package has a lifecycle. Derived states shown on the breakdown page are:

| State | Values | Rules |
|---|---|---|
| Kind of ledger entry | reconciliation, revaluation, in, out | E-STK-REST-099 |
| Repost status of an item and warehouse | pending, failed, none | E-STK-REST-103 |
| Recalculation of a changed entry | awaiting or recalculated | E-STK-REST-106, E-STK-REST-107 |
| Batch valuation kind | own, mixed, shared | E-STK-REST-150 |

## Main flows

### Quick balance lookup
1. The user picks warehouse and date, then an item or scans a barcode (E-STK-REST-005, E-STK-REST-006).
2. The server checks access and resolves the item; a barcode wins over the item (E-STK-REST-074, E-STK-REST-075).
3. It returns barcodes, quantity, value and image (E-STK-REST-076).

### Quick stock move or addition from the Stock Summary page
1. Buttons appear only for users who can write Stock Entry (E-STK-REST-012).
2. A dialog checks quantity and warehouses in the browser, or is skipped when the item disables quick entry (batch and serial items), in which case no quantity or rate is passed (E-STK-REST-012, E-STK-REST-013).
3. The server builds an unsaved one-row Stock Entry and checks create permission on it (E-STK-REST-057 to E-STK-REST-060).
4. The draft opens for the user to save; the dashboard list is not refreshed (E-STK-REST-014).

### Valuation breakdown
1. Access check, then context, focus and a window of the newest 50 ledger rows (E-STK-REST-084, E-STK-REST-085, E-STK-REST-092 to E-STK-REST-096).
2. A first unfocused load starts at the last reset of stock (E-STK-REST-093).
3. Entries, lot changes, return rates, parts and backdating information are built (E-STK-REST-098 to E-STK-REST-102, E-STK-REST-106, E-STK-REST-134).
4. Unfocused views run ledger self-checks and suggest where a repost should start (E-STK-REST-120, E-STK-REST-126, E-STK-REST-127).
5. The browser asks separately for the make-up of serial or batch stock (E-STK-REST-026, E-STK-REST-088, E-STK-REST-135).
6. The user may load older entries (E-STK-REST-027) or queue a repost (E-STK-REST-029, E-STK-REST-087).

## Calculations

### Summaries, capacity and balances

| Figure | How | Rules |
|---|---|---|
| Pending and reserved totals on a summary row | pending = projected plus the three reserved quantities minus actual, not below zero | E-STK-REST-011 |
| Summary row values | Quantities rounded to the system float precision (to whole numbers when it is unset); valuation rate and open reserved stock unrounded | E-STK-REST-065 |
| Percent occupied | stock balance today / `stock_capacity` x 100, whole number; orange from 80 | E-STK-REST-017, E-STK-REST-070 |
| Quick balance quantity | Latest ledger quantity on or before the date, summed over leaf warehouses | E-STK-REST-077, E-STK-REST-078 |
| Quick balance value | Sum of ledger value changes up to the date, group warehouses with all descendants, no company filter | E-STK-REST-076 |
| Chart values | Bin `stock_value`, top 10; the warehouse chart drops non-positive bins before summing | E-STK-REST-072, E-STK-REST-073 |

### Return valuation charges
This runs when buying defaults are filled for a Purchase Receipt, or a purchase document that updates stock, on every validation except an update after submit, so a matched amount typed by the user is overwritten (E-STK-REST-079).

1. Only traced returns with actual valuation charges, where every row links to an original row (E-STK-REST-079).
2. Charges are paired with the original by account and description (E-STK-REST-080).
3. Returned quantities are collected per original row, accepted and rejected apart (E-STK-REST-081).
4. The original charge is spread over its rows by net amount, or by quantity when the net amounts add to zero; the same quantity fallback applies to every Actual valuation charge spread on a receipt or invoice, not only to returns (E-STK-REST-082, E-STK-REST-159), and the returned fraction of each is taken (E-STK-REST-083). Rejected quantity takes part only under the conditions of E-STK-REST-083 and E-STK-REST-159.
5. The new tax amount is negative, divided by the conversion rate and rounded (E-STK-REST-080).

### Valuation breakdown

| Topic | Summary | Rules |
|---|---|---|
| Valuation basis | Serial, batch or neither (one common stock); method from item, else company | E-STK-REST-089, E-STK-REST-090 |
| Entry figures | Before and after balances from consecutive ledger rows; rate of an issue is value change over quantity | E-STK-REST-097, E-STK-REST-098, E-STK-REST-100 |
| Return original rate | Quantity-weighted rate of the reversed document | E-STK-REST-101, E-STK-REST-102 |
| Focused view | Figures taken from the focused part only | E-STK-REST-091, E-STK-REST-104, E-STK-REST-105 |
| Backdating | Later-dated entries that existed, and earlier-dated changes that arrived afterwards | E-STK-REST-106 to E-STK-REST-110 |
| Replaying rates as entered | Moving average, FIFO and LIFO only, at most 2000 rows | E-STK-REST-022, E-STK-REST-111 to E-STK-REST-119 |
| Ledger checks | Quantity at float precision; value, rate, lots and outgoing rate with tolerance 1 | E-STK-REST-120 to E-STK-REST-125 |
| Old rows without bundles | Each serial number gets an equal share of the value; a focus matches a whole line of the serial text | E-STK-REST-096, E-STK-REST-128 to E-STK-REST-133 |
| Serial movements and mismatches | Rate held from receipt; a release at a different rate is recorded | E-STK-REST-136, E-STK-REST-139, E-STK-REST-140, E-STK-REST-144, E-STK-REST-145 |
| Batch balances | Opening totals then window movements | E-STK-REST-137, E-STK-REST-138, E-STK-REST-141, E-STK-REST-146, E-STK-REST-147 |
| Stock make-up and value gap | Group by rate or batch; gap under 1 ignored, else five largest causes | E-STK-REST-142, E-STK-REST-143, E-STK-REST-148 to E-STK-REST-154 |

Moving average replay: a receipt averages with the held stock unless the held or resulting quantity is not above zero; only a return changes the rate on the way out (E-STK-REST-116, E-STK-REST-117).

## Ledger postings

This package writes no stock or general ledger entries. The only state-changing actions are an unsaved Stock Entry draft (E-STK-REST-057) and the submission of a Repost Item Valuation (E-STK-REST-087), whose effects belong to the reposting area. The return charge recalculation changes tax amounts on the purchase document, which its own posting then uses (E-STK-REST-080).

## Validations by document

| Where | Check | Rules |
|---|---|---|
| Stock value chart services | A filter value that yields nothing to iterate is reported as an invalid chart filter | E-STK-REST-157 |
| Quick Stock Balance form | Warehouse and date before item | E-STK-REST-005 |
| Quick balance service | Read access, warehouse permissions, known barcode, item given | E-STK-REST-074, E-STK-REST-075 |
| Stock move dialog (browser only) | Positive quantity, not above available, source differs from target | E-STK-REST-013 |
| Stock Entry draft | Create permission on that document | E-STK-REST-060 |
| Stock summary service | Read access to Bin and Warehouse (else empty); allowed sort field and order | E-STK-REST-061, E-STK-REST-062 |
| Capacity service | Read access to Item; warehouse restrictions | E-STK-REST-066, E-STK-REST-069 |
| Breakdown services | Read access to ledger, item and warehouse; anchor and focus must match | E-STK-REST-085, E-STK-REST-091, E-STK-REST-094 |
| Repost from breakdown | Entry exists and is not cancelled; create permission | E-STK-REST-087 |

Page roles are in E-STK-REST-019.

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| System Settings `float_precision` | Rounding of summary quantities and of the quantity check (3 when unset) | E-STK-REST-065, E-STK-REST-121 |
| Stock Settings `do_not_use_batchwise_valuation` | With moving average, all batches share the item rate | E-STK-REST-149 |
| Stock Settings `valuation_method` | Fallback (then FIFO) when deciding batch sharing for an item without its own method; ignores the company method | E-STK-REST-151 |
| Item `use_serial_no_wise_valuation` | When off, a serial item is valued as one common stock, not per serial number or batch | E-STK-REST-089 |
| Buying Settings `set_valuation_rate_for_rejected_materials`, `bill_for_rejected_quantity_in_purchase_invoice` | Whether rejected quantity carries part of a returned charge | E-STK-REST-083, E-STK-REST-159 |
| Item `disable_quick_entry` flag on a summary row | Skips the quick dialog; set for batch or serial items | E-STK-REST-012, E-STK-REST-065 |

Fixed limits are in E-STK-REST-021 to E-STK-REST-023.

## Scheduled and background work

No scheduled job or background worker is described by any rule of this package. A repost queued from the breakdown is processed by the reposting area (E-STK-REST-087, E-STK-REST-103).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `item_dashboard.make_stock_entry` | Draft a one-row Stock Entry | E-STK-REST-057 to E-STK-REST-060 |
| `item_dashboard.get_data` | Stock summary rows, also for the Item form section | E-STK-REST-061 to E-STK-REST-065, E-STK-REST-155 |
| `warehouse_capacity_dashboard.get_data` | Capacity rows | E-STK-REST-066 to E-STK-REST-070 |
| `stock_value_by_item_group.get` | Chart data, through the framework chart cache | E-STK-REST-071, E-STK-REST-072, E-STK-REST-157 |
| `warehouse_wise_stock_value.get` | Chart data, through the framework chart cache | E-STK-REST-073, E-STK-REST-157 |
| `get_stock_item_details` | Quick balance | E-STK-REST-074 to E-STK-REST-078 |
| `get_valuation_steps` | Breakdown entries | E-STK-REST-084, E-STK-REST-086 |
| `get_stock_breakdown` | Serial or batch make-up | E-STK-REST-088, E-STK-REST-135 |
| `repost_from_entry` (POST only) | Queue a revaluation | E-STK-REST-087 |

## India-specific behaviour

None.

## Reports (pages and charts)

| View | Question answered | Filters | Columns or content | Rules |
|---|---|---|---|---|
| Stock Summary | Where is stock and what is reserved or expected | warehouse, item, item group (sortable by the quantity fields) | Quantity bars per item and warehouse, 20 rows per load | E-STK-REST-008 to E-STK-REST-011, E-STK-REST-063, E-STK-REST-064 |
| Warehouse Capacity Summary | How full are warehouses | company, warehouse, item, parent warehouse | Warehouse, item, capacity, balance, bar, percent; 10 per page | E-STK-REST-016, E-STK-REST-067, E-STK-REST-068 |
| Stock Value by Item Group | Which groups hold the most value | company (mandatory in the form) | Top groups by value | E-STK-REST-018, E-STK-REST-072 |
| Warehouse wise Stock Value | Which warehouses hold the most value | optional company | Top 10 warehouses | E-STK-REST-073 |
| Valuation Rate Breakdown | Why is the rate what it is | item, warehouse, batch, serial number | Headline, figures, timeline, stock make-up, notices | E-STK-REST-024 to E-STK-REST-055 |

On the breakdown page, the wording of explanations depends on the method and the movement (E-STK-REST-031 to E-STK-REST-048); return rate notes, batch and serial parts, value gaps and backdating notices are in E-STK-REST-049 to E-STK-REST-055. Numbers are formatted as in E-STK-REST-056.

## Porting notes

- Capacity rows are sorted only inside the fetched page; sort before paging to get a true ranking (E-STK-REST-067).
- The chart cache key holds neither filters nor user, so a cached result, if anything writes one, would be shared (E-STK-REST-157).
- After More, a name click or Refresh appends rows instead of redrawing, and stock bar scales are not comparable between pages (E-STK-REST-009, E-STK-REST-011, E-STK-REST-016).
- Batch sharing is decided with a method looked up without the company, which can differ from the one the rest of the page uses (E-STK-REST-151).
- The zero-balance filter on serial and batch totals is applied to each of two queries before they are added (E-STK-REST-141).
- The Warehouse wise Stock Value source record stores its source name with a trailing space (E-STK-REST-156).
- When the quick balance browser code sets the item from the response, the item handler runs again only if the value changed; a port must not turn this into a loop (E-STK-REST-006).
- The capacity service reads putaway rules without checking permission on them (E-STK-REST-070).
- The draft service does not repeat the move dialog checks; only the later Stock Entry validations apply, some of them setting-dependent (E-STK-REST-013, E-STK-REST-059).
- The breakdown replays the ledger with its own copy of moving average and queue rules (E-STK-REST-116 to E-STK-REST-118); a port must keep it consistent with the real valuation engine.
- It relies on `creation` and `modified` timestamps to work out what existed when (E-STK-REST-107, E-STK-REST-110, E-STK-REST-113).
- Old rows without bundles are consulted only if the earliest created row of the pair is old style (E-STK-REST-130).
- Long histories are the performance risk; note the fixed limits (E-STK-REST-022, E-STK-REST-023, E-STK-REST-139).

## Open questions

- Whether sorting capacity rows only within a page is intended is not stated (E-STK-REST-067).
- A zero `stock_capacity` would divide by zero in the capacity dashboard; whether the Putaway Rule prevents it was not checked (E-STK-REST-070).
- Mixed old and bundled data in an unusual order was not examined (E-STK-REST-130).
- The blank-space default of `item_description` has no visible purpose (E-STK-REST-003).
- Whether anything writes the chart cache that the wrapper reads was not established (E-STK-REST-157).
- An empty `upto` for a batch or serial item in the stock breakdown is not guarded (E-STK-REST-088).
- The rounding method of the capacity percentage is a framework system setting (E-STK-REST-070).
