---
title: "E-STK-REST: rules 121 to 159"
description: "Rule catalogue for Remaining stock documents, pages and helpers, part 2 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 2 for [Remaining stock documents, pages and helpers](/kb/inventory/e-stk-rest/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rest-121"></a>

### E-STK-REST-121 · Precision of quantity checks

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

The quantity checks compare at the `float_precision` of `System Settings`, or 3 decimals when it is unset or 0. The value, rate, lot value and outgoing value checks use a fixed tolerance of 1 (`ROUNDING_GAP`): a difference of 1 or more in absolute value is a problem.

**Settings**

- System Settings float_precision

**Evidence** [ledger_checks.py L25–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L25-L26) `get_precision`; [serial_batch.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L8-L12) `<module>`; [ledger_checks.py L58–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L58-L63) `check_value`

---

<a id="e-stk-rest-122"></a>

### E-STK-REST-122 · Quantity continuity check

`validation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

The quantity after a row must equal the previous row quantity after plus the row `actual_qty`, at the quantity precision; otherwise a `qty` problem records the expected and ledger quantities. A `Stock Reconciliation` row without a serial and batch bundle that is not an adjustment entry sets the quantity and is exempt.

**Evidence** [ledger_checks.py L39–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L39-L47) `check_qty`; [ledger_checks.py L50–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L50-L55) `is_quantity_reset`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-123"></a>

### E-STK-REST-123 · Value and rate consistency checks

`validation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Two money checks compare against the row `stock_value`: the previous stock value plus `stock_value_difference` (problem `value`), and `valuation_rate` times the quantity after (problem `rate`). Each records the expected and ledger values and is flagged only when the absolute difference is at least 1.

**Evidence** [ledger_checks.py L58–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L58-L63) `check_value`; [ledger_checks.py L66–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L66-L71) `check_rate`; [serial_batch.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L8-L12) `<module>`

**Tests cited** `TestValuationRateBreakdown.test_entry_that_does_not_add_up_is_flagged_and_repost_fixes_it`

---

<a id="e-stk-rest-124"></a>

### E-STK-REST-124 · Lot queue consistency check

`validation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

For items not valued by batch or serial number whose method is `FIFO` or `LIFO`, and only for a row without a bundle, the lots in `stock_queue` must add up to the quantity after (at the quantity precision) and to the stock value (difference below 1). Otherwise a `lots` problem records the lot quantity and lot value. Unreadable queue text counts as no lots.

**Evidence** [ledger_checks.py L74–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L74-L85) `check_lots`; [ledger_checks.py L88–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L88-L92) `read_lots`; [ledger_checks.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L9-L10) `<module>`; [serial_batch.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L8-L12) `<module>`

**Tests cited** `TestValuationRateBreakdown.test_lots_problem_reposts_from_where_it_started`

---

<a id="e-stk-rest-125"></a>

### E-STK-REST-125 · Outgoing rate check for moving average

`validation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

For items not valued by batch or serial number with method `Moving Average`, an outward row must take value equal to its quantity times the previous row `valuation_rate` (difference below 1). Otherwise an `outgoing_rate` problem records that expected rate and the actual rate, the absolute value change over quantity. Returns, quantity resets, adjustment entries and rows whose previous quantity is not above 0 are exempt.

**Evidence** [ledger_checks.py L95–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L95-L110) `check_outgoing_rate`; [serial_batch.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L8-L12) `<module>`

**Tests cited** `TestValuationRateBreakdown.test_moving_average_issue_at_the_wrong_rate_is_flagged`

---

<a id="e-stk-rest-126"></a>

### E-STK-REST-126 · Choosing where a repost should start

`state` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Only when there is no focus, the first entry of the window that has ledger problems gets `repost_from`, holding the ledger row name, posting date and time, and voucher type and number; no other entry gets it. When that entry is the first of the window and the preceding row already fails the rate or lot check, the start moves back to the oldest row of that unbroken run of failing rows.

**Evidence** [ledger_checks.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L113-L129) `set_repost_start`; [ledger_checks.py L132–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L132-L136) `has_state_problem`; [valuation_rate_breakdown.py L46–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L46-L55) `get_valuation_steps`

**Tests cited** `TestValuationRateBreakdown.test_lots_problem_reposts_from_where_it_started`

---

<a id="e-stk-rest-127"></a>

### E-STK-REST-127 · Walking back to the start of a broken run

`report` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Older uncancelled rows are read newest first in batches of 500 and examined until one is consistent; the oldest inconsistent row seen before it is the start. When a batch is short and all are bad, the oldest row is used.

**Evidence** [ledger_checks.py L139–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L139-L149) `find_run_start`; [ledger_checks.py L152–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L152-L177) `get_older_rows`; [ledger_checks.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L9-L10) `<module>`

---

<a id="e-stk-rest-128"></a>

### E-STK-REST-128 · Ledger rows without a serial and batch bundle

`data-model` · trigger `called-by:get_valuation_steps and get_stock_breakdown` · applies to Stock Ledger Entry · confidence high

An old-style ledger row is one without `serial_and_batch_bundle` that names a `batch_no` or `serial_no` directly. Its serial numbers are obtained from the text field by treating commas as line breaks, splitting into lines, trimming each and dropping blanks.

**Evidence** [legacy.py L11–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L11-L12) `is_legacy`; [legacy.py L15–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L15-L16) `parse_serials`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

**Tests cited** `TestValuationRateBreakdown.test_legacy_serial_entries_are_part_of_the_history`

---

<a id="e-stk-rest-129"></a>

### E-STK-REST-129 · Value of an old row is shared equally by its serial numbers

`calculation` · trigger `called-by:get_valuation_steps and get_stock_breakdown` · applies to Stock Ledger Entry · confidence high

Each serial number of an old row counts as plus 1 when `actual_qty` is above 0 and minus 1 otherwise, with an equal share of `stock_value_difference` computed over all serial numbers of the row, even when only some are wanted. A row without serial numbers becomes one line, index 0, with its full quantity and value, and the wanted filter does not apply to it. Every line carries the voucher, posting date and time, creation, `batch_no` (empty as none) and a legacy mark; only old-style rows are turned into window lines.

**Evidence** [legacy.py L19–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L19-L30) `serial_moves`; [legacy.py L33–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L33-L52) `to_lines`; [legacy.py L72–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L72-L73) `window_lines`

**Tests cited** `TestValuationRateBreakdown.test_legacy_serial_entries_are_part_of_the_history`

---

<a id="e-stk-rest-130"></a>

### E-STK-REST-130 · Whether old-style data exists for a pair

`validation` · trigger `called-by:get_valuation_steps and get_stock_breakdown` · applies to Stock Ledger Entry · confidence high

Old-style history (totals and serial lines) is consulted only if a ledger row of the item and warehouse with the earliest `creation` time, cancelled rows included, is old-style; otherwise it is taken as empty. Window rows are still tested one by one.

**Edge cases**

- Only one first row is examined: if it has a bundle, or neither batch nor serial number, later old-style rows are ignored in the history.

**Evidence** [legacy.py L55–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L55-L69) `has_legacy_rows`

---

<a id="e-stk-rest-131"></a>

### E-STK-REST-131 · Selecting old rows up to an entry

`report` · trigger `called-by:get_valuation_steps and get_stock_breakdown` · applies to Stock Ledger Entry · confidence high

Old rows are uncancelled rows of the pair without a bundle, posted before the entry, or at the same posting time and created up to it (strictly before when the entry is excluded).

**Evidence** [legacy.py L76–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L76-L87) `legacy_condition`

---

<a id="e-stk-rest-132"></a>

### E-STK-REST-132 · Old-style totals per batch or serial number

`calculation` · trigger `called-by:get_valuation_steps and get_stock_breakdown` · applies to Stock Ledger Entry · confidence high

Old-style totals are returned only when old data exists for the item and warehouse ([E-STK-REST-130](/kb/rules/e-stk-rest-2/#e-stk-rest-130)). For batches, quantity, value and number of rows are summed per `batch_no` over the selected old rows ([E-STK-REST-131](/kb/rules/e-stk-rest-2/#e-stk-rest-131)), limited to the requested names, or to non-empty batch numbers when no names are given. For serial numbers, the split moves of the old serial rows are accumulated per serial number into quantity, value and move count.

**Evidence** [legacy.py L102–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L102-L118) `get_totals`; [legacy.py L121–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L121-L135) `get_batch_totals`

**Tests cited** `TestValuationRateBreakdown.test_legacy_batch_entries_are_part_of_the_history`

---

<a id="e-stk-rest-133"></a>

### E-STK-REST-133 · Reading old serial rows

`report` · trigger `called-by:get_valuation_steps and get_stock_breakdown` · applies to Stock Ledger Entry · confidence high

Old serial lines and serial totals read the selected old rows that have a non-empty serial text. When at most 50 serial numbers are wanted, the database query keeps only rows with a whole line equal to one of them, and an empty wanted set reads nothing; with more, or with no wanted set, all such rows are read and filtered afterwards. Serial lines are produced only when old data exists for the pair.

**Porting notes**

- The database filter matches line-separated values only, while the splitter also accepts commas, so a comma-separated old value is missed when 50 or fewer serial numbers are filtered in the query.

**Evidence** [legacy.py L147–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L147-L163) `get_serial_rows`; [legacy.py L138–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L138-L144) `get_serial_lines`; [legacy.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L8-L8) `<module>`; [legacy.py L90–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L90-L92) `has_serial`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-stk-rest-134"></a>

### E-STK-REST-134 · Parts attached to each entry

`report` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Only for items valued by batch or serial number and a non-empty window, a book of serial movements (serial items) or of batch balances (other such items) is built and every entry receives its `parts`. Serial number labels are added for serial items, and every part then gets the flag that tells whether its source document was a return ([E-STK-REST-154](/kb/rules/e-stk-rest-2/#e-stk-rest-154)), which is false for batch parts since they name no source.

**Evidence** [serial_batch.py L15–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L15-L33) `set_serial_batch_details`; [valuation_rate_breakdown.py L47–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/valuation_rate_breakdown.py#L47-L48) `get_valuation_steps`; [serial_batch.py L479–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L479-L489) `set_source_returns`

---

<a id="e-stk-rest-135"></a>

### E-STK-REST-135 · Stock summary of a serial or batch item

`report` · trigger `called-by:get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

For serial items the held serial numbers up to the anchor entry are grouped by rate; for batch items the batch parts are listed. The gap between the ledger value and the parts is computed, and serial labels are filled for parts and gap causes.

**Evidence** [serial_batch.py L36–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L36-L47) `get_stock_summary`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-136"></a>

### E-STK-REST-136 · Serial history used for the window

`report` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

With a focus, the history of that serial number alone is read up to the last window row; without one, the history of the serial numbers moved in the window ([E-STK-REST-139](/kb/rules/e-stk-rest-2/#e-stk-rest-139)). All history rows are fed through the serial book so that held rates carry forward, but only rows belonging to the window produce parts.

**Evidence** [serial_batch.py L50–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L50-L61) `make_serial_book`

---

<a id="e-stk-rest-137"></a>

### E-STK-REST-137 · Opening batch balances of the window

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Each batch moved in the window starts from its total quantity and value of all movements before the first window row, excluding that row; window movements are then applied in order.

**Evidence** [serial_batch.py L64–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L64-L73) `make_batch_book`

---

<a id="e-stk-rest-138"></a>

### E-STK-REST-138 · Order and sources of window movements

`report` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Movements come from the entries of submitted, uncancelled bundles of window rows together with old-style rows, ordered by the row position and then the line index.

**Evidence** [serial_batch.py L76–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L76-L79) `get_window_lines`; [serial_batch.py L82–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L82-L100) `get_bundle_lines`

---

<a id="e-stk-rest-139"></a>

### E-STK-REST-139 · Large serial histories

`report` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

When no window row has a bundle, only the serial numbers of the old-style window lines are traced. Otherwise one more than 500 distinct serial numbers at most of the window bundles are read; when there are at most 500, their histories are read by name together with those old-style serial numbers. Beyond 500 a subquery selects the bundle history instead, restricted again to the item and warehouse of the ledger rows, and old-style lines are added for the serial numbers found and the old-style window ones; the result is sorted by posting time, creation and line.

**Evidence** [serial_batch.py L103–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L103-L122) `get_window_serial_history`; [serial_batch_bundle.py L37–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L37-L37) `<module>`

---

<a id="e-stk-rest-140"></a>

### E-STK-REST-140 · Reading the history of serial numbers

`report` · trigger `called-by:get_valuation_steps and get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

The given serial numbers, de-duplicated, blanks dropped and sorted, are read in batches of 500 from submitted, uncancelled bundle entries of the item and warehouse joined to uncancelled ledger rows, up to the given row (at the same posting time only rows created no later than it). Old-style serial lines are added when at least one serial number is given, and the result is ordered by posting time, creation and line.

**Evidence** [serial_batch.py L125–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L125-L134) `get_serial_history`; [serial_batch.py L137–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L137-L138) `history_order`; [serial_batch.py L141–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L141-L160) `serial_history_query`; [serial_batch_bundle.py L37–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L37-L37) `<module>`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-stk-rest-141"></a>

### E-STK-REST-141 · Running totals per batch or serial number

`calculation` · trigger `called-by:make_batch_book, get_serial_summary and get_batch_parts` · applies to Valuation Rate Breakdown page · confidence high

Totals of quantity, value and number of moves per batch or serial number come from two bundle queries: entries posted before the given row, and entries at the same posting time whose uncancelled ledger row was created up to it (strictly before when the row is excluded), both over submitted, uncancelled entries of the item and warehouse. Old-style totals are then added. Without a name list, a query drops a group only if both its absolute quantity is below 0.000001 and its absolute value below 0.005. Parts with an empty key are ignored, and an empty name list gives no totals at all.

**Edge cases**

- The zero filter is applied to each of the two queries separately, before the results are added, and not to the old-style totals.

**Evidence** [serial_batch.py L163–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L163-L187) `get_entry_totals`; [serial_batch.py L190–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L190-L207) `totals_queries`; [serial_batch.py L210–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L210-L217) `add_to_total`

---

<a id="e-stk-rest-142"></a>

### E-STK-REST-142 · Which serial numbers count as held

`calculation` · trigger `called-by:get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

From the totals up to the anchor entry, a serial number with positive quantity and exactly one move is held at its total value as rate. Serial numbers with positive quantity and more moves, and up to 200 serial numbers with quantity 0 or less but a value of at least 0.005 left (largest absolute value first), are traced movement by movement; each of them that the trace ends holding is listed at the rate of its last inward movement. The rate mismatches reported with the summary come only from this trace.

**Evidence** [serial_batch.py L220–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L220-L233) `get_serial_summary`; [serial_batch.py L251–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L251-L252) `is_different`; [serial_batch.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L8-L12) `<module>`

**Tests cited** `TestValuationRateBreakdown.test_serial_that_left_at_a_different_value_explains_the_gap`

---

<a id="e-stk-rest-143"></a>

### E-STK-REST-143 · Grouping held serial numbers by rate

`report` · trigger `called-by:get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

Held serial numbers are grouped by rate rounded to 2 decimals. Each group counts one unit per serial number, sums their individual rates into its value, shows the rate of the first serial number that opened it, lists up to 10 numbers and counts the rest. Groups are ordered by quantity, largest first.

**Evidence** [serial_batch.py L236–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L236-L244) `group_serials`; [serial_batch.py L319–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L319-L325) `add_serial`; [serial_batch.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L8-L12) `<module>`

---

<a id="e-stk-rest-144"></a>

### E-STK-REST-144 · Tracking one serial number through movements

`calculation` · trigger `called-by:get_valuation_steps and get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

A movement without a serial number is ignored. A movement with positive quantity makes the serial number held at its rate (absolute value over quantity), replacing any earlier holding. Any other movement releases it: an old-style line then takes the held rate, and a bundle line whose rate differs from the held rate by 0.005 or more is recorded as a mismatch. A movement in the window (and, under a focus, of that serial number) joins a part of its ledger row; the part takes its quantity and value before from the first movement that opens it: 1 and the held rate, or 0 and 0.

**Evidence** [serial_batch.py L262–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L262-L282) `SerialBook.add`; [serial_batch.py L247–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L247-L248) `unit_rate`; [serial_batch.py L256–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L256-L260) `SerialBook.__init__`; [serial_batch.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L8-L12) `<module>`; [serial_batch.py L251–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L251-L252) `is_different`

**Tests cited** `TestValuationRateBreakdown.test_serial_filter_follows_one_serial_number`, `TestValuationRateBreakdown.test_serial_issue_goes_out_at_the_rate_the_serial_came_in_at`

---

<a id="e-stk-rest-145"></a>

### E-STK-REST-145 · Recording and grouping rate mismatches and parts

`calculation` · trigger `called-by:get_valuation_steps and get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

A mismatch is kept per ledger row with the voucher, the expected (held) and actual rate of its first mismatching serial number, the serial numbers and a gap summing expected minus actual over them. The parts of a ledger row are grouped by the rate rounded to 2 decimals, the source voucher and the source rate rounded to 2 decimals. A group carries the source voucher type, number, date and rate, sums the signed movement quantities, adds quantity times rate to its value, and lists up to 10 serial numbers with a count of the rest.

**Evidence** [serial_batch.py L284–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L284-L298) `SerialBook.add_mismatch`; [serial_batch.py L304–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L304-L316) `add_serial_to_group`; [serial_batch.py L300–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L300-L301) `SerialBook.entry_parts`; [serial_batch.py L319–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L319-L325) `add_serial`; [serial_batch.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L8-L12) `<module>`

---

<a id="e-stk-rest-146"></a>

### E-STK-REST-146 · Batch balance through window movements

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Each batch movement adds quantity and value to the batch running balance; a part per entry and batch records balance before the first movement of that entry, the summed quantity and value, the batch id and whether the batch has its own rate. Lines without batch are ignored, and under a focus only that batch gets parts.

**Evidence** [serial_batch.py L335–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L335-L345) `BatchBook.add`; [serial_batch.py L347–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L347-L362) `BatchBook.add_part`; [serial_batch.py L329–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L329-L333) `BatchBook.__init__`

---

<a id="e-stk-rest-147"></a>

### E-STK-REST-147 · After figures of a batch part

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

A batch part rate is absolute value over quantity (0 without quantity) and its after quantity and value are the before figures plus its movement.

**Evidence** [serial_batch.py L364–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L364-L371) `BatchBook.entry_parts`

---

<a id="e-stk-rest-148"></a>

### E-STK-REST-148 · Batch parts in the stock summary

`report` · trigger `called-by:get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

The batch parts come from the totals up to and including the anchor entry. A batch is skipped when its quantity rounds to zero at 6 decimals and its value is below 0.005 in absolute value. Batches without their own rate, including names with no `Batch` record, are merged into one shared group that carries a count, quantity and value; the others are listed with batch number and label, ordered by quantity, largest first, and the shared group comes last. Each part rate is the absolute value over quantity, 0 without quantity.

**Evidence** [serial_batch.py L374–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L374-L399) `get_batch_parts`; [serial_batch.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L8-L12) `<module>`; [serial_batch.py L251–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L251-L252) `is_different`

**Tests cited** `TestValuationRateBreakdown.test_batch_stock_is_shown_batch_by_batch`

---

<a id="e-stk-rest-149"></a>

### E-STK-REST-149 · When all batches share one rate

`defaulting` · trigger `called-by:get_valuation_steps and get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

Batches share the item rate when the method is `Moving Average` and `do_not_use_batchwise_valuation` of `Stock Settings` is set.

**Settings**

- Stock Settings do_not_use_batchwise_valuation

**Evidence** [serial_batch.py L402–405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L402-L405) `uses_shared_batch_rate`

**Audit** round 3 (after the re-read): faithful, then corrected

---

<a id="e-stk-rest-150"></a>

### E-STK-REST-150 · Classifying batch valuation of an item

`state` · trigger `called-by:get_valuation_steps and get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

The kind is `shared` when batches share the item rate; otherwise from the distinct `use_batchwise_valuation` flags of the item batches: `own` when none is 0 (including no batches), `mixed` when both values occur, else `shared`.

**Evidence** [serial_batch.py L408–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L408-L424) `get_batch_valuation`

**Tests cited** `TestValuationRateBreakdown.test_batch_valuation_says_whether_batches_share_a_value`

---

<a id="e-stk-rest-151"></a>

### E-STK-REST-151 · Batch labels and own-rate flags

`data-model` · trigger `called-by:get_valuation_steps and get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

Batch details are read for the requested batch numbers only. A batch is labelled with its `batch_id`, else its record name, and keeps its own rate when `use_batchwise_valuation` is set and batches do not share the item rate. The method used to decide sharing is looked up without a company: the item `valuation_method`, else the one in `Stock Settings`, else `FIFO`, which can differ from the company-level method that the rest of the page uses.

**Settings**

- Stock Settings valuation_method: used when the item has none.

**Evidence** [serial_batch.py L427–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L427-L445) `get_batches`; [utils.py L579–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L579-L589) `get_valuation_method`

---

<a id="e-stk-rest-152"></a>

### E-STK-REST-152 · Gap between ledger value and parts

`calculation` · trigger `called-by:get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

The gap is the ledger `stock_value` of the anchor row minus the sum of the part values; when its absolute value is below 1 no gap is reported. Otherwise the report holds the ledger value, the parts value, the gap, the 5 mismatches with the largest absolute gap as causes, the number of further mismatches, and as explained amount the sum of all mismatch gaps. Batch items have no mismatches, so they show no causes and an explained amount of 0.

**Formula**

gap = ledger value - sum of part values

**Evidence** [serial_batch.py L448–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L448-L462) `get_stock_gap`; [serial_batch.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L8-L12) `<module>`; [serial_batch.py L36–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L36-L47) `get_stock_summary`

**Tests cited** `TestValuationRateBreakdown.test_serial_that_left_at_a_different_value_explains_the_gap`, `TestValuationRateBreakdown.test_rounding_sized_gap_is_not_flagged`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rest-153"></a>

### E-STK-REST-153 · Serial number labels

`data-model` · trigger `called-by:set_serial_batch_details and get_stock_summary` · applies to Valuation Rate Breakdown page · confidence high

For serial items, the serial numbers listed in entry parts, in stock parts and in the causes of a value gap are labelled with the `serial_no` of the `Serial No` record, falling back to the record name. The records are read without a permission check, and nothing is read when no serial number is listed.

**Evidence** [serial_batch.py L465–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L465-L476) `set_serial_labels`; [serial_batch.py L44–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L44-L45) `get_stock_summary`

---

<a id="e-stk-rest-154"></a>

### E-STK-REST-154 · Marking parts that came in on a return

`state` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

A part is flagged as coming from a return (`source_is_return`) when its source voucher is a Purchase Receipt, Purchase Invoice, Delivery Note or Sales Invoice with `is_return` set. A part without a source voucher is flagged false, and other voucher types, including Subcontracting Receipt, are never looked up.

**Evidence** [serial_batch.py L479–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L479-L489) `set_source_returns`; [serial_batch.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L8-L12) `<module>`

---

<a id="e-stk-rest-155"></a>

### E-STK-REST-155 · Stock levels section on the Item form

`report` · trigger `client` · applies to Item · confidence high

The Item form draws the item stock dashboard in its stock levels section only for a saved item with `is_stock_item` set; a new or non-stock item gets none. It asks `get_data` of the item dashboard for that item alone, 20 rows at a time, with no warehouse or item group filter. The rows, More button, bars and Move and Add actions are the same component as on the Stock Summary page, sorted by projected quantity ascending.

**Evidence** [item.js L685–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L685-L702) `<module>`; [item_dashboard.js L8–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard/item_dashboard.js#L8-L17) `<module>`

---

<a id="e-stk-rest-156"></a>

### E-STK-REST-156 · Chart source records of the Stock module

`data-model` · trigger `client` · applies to Dashboard Chart Source · confidence high

The module ships two `Dashboard Chart Source` records, `Stock Value by Item Group` and `Warehouse wise Stock Value`, both declared as not time series (`timeseries` 0). The `source_name` of the warehouse record is stored with a trailing space, unlike its record name.

**Evidence** [stock_value_by_item_group.json L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard_chart_source/stock_value_by_item_group/stock_value_by_item_group.json#L1-L13) `<module>`; [warehouse_wise_stock_value.json L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard_chart_source/warehouse_wise_stock_value/warehouse_wise_stock_value.json#L1-L13) `<module>`; [stock_value_by_item_group.js L3–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard_chart_source/stock_value_by_item_group/stock_value_by_item_group.js#L3-L15) `<module>`; [warehouse_wise_stock_value.js L3–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard_chart_source/warehouse_wise_stock_value/warehouse_wise_stock_value.js#L3-L14) `<module>`

---

<a id="e-stk-rest-157"></a>

### E-STK-REST-157 · Framework cache wrapper around the two stock chart sources

`integration` · trigger `api:erpnext.stock.dashboard_chart_source.stock_value_by_item_group.stock_value_by_item_group.get; api:erpnext.stock.dashboard_chart_source.warehouse_wise_stock_value.warehouse_wise_stock_value.get` · applies to Dashboard Chart · confidence high

Both stock chart sources are wrapped by the framework chart cache. When `no_cache` is passed, the source is called with only the chart and `no_cache`, so any `filters` sent by the caller are dropped. Otherwise, unless `refresh` is truthy, a cached result stored under `chart-data:` plus the chart name is returned when one exists; the key holds neither the filters nor the user. When no cached result exists or a refresh is asked, the source is run with the given filters and an asynchronous update of the chart `last_synced_on` is queued unless the site is read-only.

**Refused when**

- A source that fails because a filter value yields nothing to iterate is reported as an invalid chart filter value.

**Porting notes**

- A cache keyed only by chart name would hand one user the permission-filtered figures of another; key any cache by user and filters.

**Open questions**

- The wrapper and result builder read the cache but the cited code never writes it; whether anything stores a value under that key was not established.

**Evidence** [dashboard.py L14–36](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dashboard.py#L14-L36) `cache_source`; [dashboard.py L39–78](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/dashboard.py#L39-L78) `generate_and_cache_results`; [stock_value_by_item_group.py L12–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard_chart_source/stock_value_by_item_group/stock_value_by_item_group.py#L12-L15) `get`; [warehouse_wise_stock_value.py L11–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/dashboard_chart_source/warehouse_wise_stock_value/warehouse_wise_stock_value.py#L11-L14) `get`

---

<a id="e-stk-rest-159"></a>

### E-STK-REST-159 · Quantity basis of an Actual charge spread when rows have no net amount

`calculation` · trigger `called-by:BuyingController._spread_charge_over_items, reached from update_valuation_rate, get_capitalized_valuation_tax and ReturnChargesService.get_returned_base_share` · applies to Purchase Receipt, Purchase Invoice · confidence high

Every spread of an Actual valuation charge by net amount uses row quantities instead when the `base_net_amount` of the rows being spread over adds up to 0. This covers the item charge on a receipt or invoice (`distribute_actual_tax_amount`), the capitalised amount for the general ledger (`get_capitalized_valuation_tax`) and the original rows during a returned-charge calculation ([E-STK-REST-082](/kb/rules/e-stk-rest-1/#e-stk-rest-082)). Each row is weighted by its `qty`. For a `Purchase Receipt` that is not an internal transfer, and only when `set_valuation_rate_for_rejected_materials` is on, a row with zero `qty` is weighted by its `rejected_qty` instead. When the document being spread is itself a return, such a row stays at zero weight if its original receipt row (`purchase_receipt_item`) accepted quantity or carried no `item_tax_amount`.

**Conditions**

- The `base_net_amount` of the rows being spread over adds up to 0.
- The `rejected_qty` weighting applies only to a `Purchase Receipt` that is not an internal transfer, with `set_valuation_rate_for_rejected_materials` on.

**Settings**

- Buying Settings set_valuation_rate_for_rejected_materials: lets rejected-only receipt rows take part of a charge.

**Edge cases**

- A `Purchase Invoice`, or a receipt that is an internal transfer, weights every row by `qty` only.

**Evidence** [buying_controller.py L1149–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1149-L1166) `BuyingController.get_chargeable_qty`; [buying_controller.py L1168–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1168-L1175) `BuyingController.get_uncharged_receipt_rows`; [return_charges.py L62–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/services/return_charges.py#L62-L63) `ReturnChargesService.get_returned_base_share`; [buying_controller.py L1128–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1128-L1135) `BuyingController._spread_charge_over_items`; [buying_controller.py L1078–1097](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1078-L1097) `BuyingController.distribute_actual_tax_amount`; [buying_controller.py L1176–1204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1176-L1204) `BuyingController.get_capitalized_valuation_tax`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---
