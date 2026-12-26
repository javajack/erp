---
title: "E-STK-REST: rules 121 to 154"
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

Quantity checks use the `float_precision` of `System Settings`, or 3 when unset. Money checks use a fixed tolerance of 1.

**Settings**

- System Settings float_precision

**Evidence** [ledger_checks.py L25–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L25-L26) `get_precision`

---

<a id="e-stk-rest-122"></a>

### E-STK-REST-122 · Quantity continuity check

`validation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

The quantity after a row must equal the previous quantity plus `actual_qty`, at the quantity precision. A stock reconciliation without a serial and batch bundle that is not an adjustment sets the quantity and is exempt.

**Evidence** [ledger_checks.py L39–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L39-L47) `check_qty`; [ledger_checks.py L50–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L50-L55) `is_quantity_reset`

---

<a id="e-stk-rest-123"></a>

### E-STK-REST-123 · Value and rate consistency checks

`validation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

The stock value must equal the previous value plus `stock_value_difference`, and the `valuation_rate` times quantity after must equal the stock value; each is flagged only when the difference is at least 1.

**Evidence** [ledger_checks.py L58–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L58-L63) `check_value`; [ledger_checks.py L66–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L66-L71) `check_rate`

---

<a id="e-stk-rest-124"></a>

### E-STK-REST-124 · Lot queue consistency check

`validation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

For pooled FIFO and LIFO items whose row has no bundle, the lots in `stock_queue` must total the row quantity and its stock value (value tolerance 1). Unreadable queue text counts as no lots.

**Evidence** [ledger_checks.py L74–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L74-L85) `check_lots`; [ledger_checks.py L88–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L88-L92) `read_lots`

---

<a id="e-stk-rest-125"></a>

### E-STK-REST-125 · Outgoing rate check for moving average

`validation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

For pooled Moving Average items, an outward row must take value at the previous `valuation_rate` (tolerance 1). Returns, quantity resets, adjustment entries and rows with no positive quantity before are exempt.

**Evidence** [ledger_checks.py L95–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L95-L110) `check_outgoing_rate`

---

<a id="e-stk-rest-126"></a>

### E-STK-REST-126 · Choosing where a repost should start

`state` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

The first entry with problems gets a `repost_from` pointing at its row. When it is the first of the window and the previous row already has a rate or lot problem, the start moves back to the beginning of that unbroken run of bad rows.

**Evidence** [ledger_checks.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L113-L129) `set_repost_start`; [ledger_checks.py L132–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L132-L136) `has_state_problem`

---

<a id="e-stk-rest-127"></a>

### E-STK-REST-127 · Walking back to the start of a broken run

`report` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Older uncancelled rows are read newest first in batches of 500 and examined until one is consistent; the oldest inconsistent row seen before it is the start. When a batch is short and all are bad, the oldest row is used.

**Evidence** [ledger_checks.py L139–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L139-L149) `find_run_start`; [ledger_checks.py L152–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L152-L177) `get_older_rows`; [ledger_checks.py L9–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/ledger_checks.py#L9-L10) `<module>`

---

<a id="e-stk-rest-128"></a>

### E-STK-REST-128 · Ledger rows without a serial and batch bundle

`data-model` · trigger `called-by:get_valuation_steps` · applies to Stock Ledger Entry · confidence high

An old-style row is one without `serial_and_batch_bundle` that names a `batch_no` or `serial_no` directly; its serial numbers are split from the text field.

**Evidence** [legacy.py L11–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L11-L12) `is_legacy`; [legacy.py L15–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L15-L16) `parse_serials`

---

<a id="e-stk-rest-129"></a>

### E-STK-REST-129 · Value of an old row is shared equally by its serial numbers

`calculation` · trigger `called-by:get_valuation_steps` · applies to Stock Ledger Entry · confidence high

Each serial number of an old row counts as plus 1 or minus 1 by the sign of `actual_qty` (minus when zero or negative), with an equal share of `stock_value_difference`. An old row with only a batch is one line with the full quantity and value.

**Evidence** [legacy.py L19–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L19-L30) `serial_moves`; [legacy.py L33–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L33-L52) `to_lines`; [legacy.py L72–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L72-L73) `window_lines`

---

<a id="e-stk-rest-130"></a>

### E-STK-REST-130 · Whether old-style data exists for a pair

`validation` · trigger `called-by:get_valuation_steps` · applies to Stock Ledger Entry · confidence high

Old rows are consulted only if the earliest created ledger row of the item and warehouse is old-style; otherwise old-style totals and lines are empty.

**Edge cases**

- The test looks at one first row only; it assumes the change to bundles never reverses.

**Evidence** [legacy.py L55–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L55-L69) `has_legacy_rows`

---

<a id="e-stk-rest-131"></a>

### E-STK-REST-131 · Selecting old rows up to an entry

`report` · trigger `called-by:get_valuation_steps` · applies to Stock Ledger Entry · confidence high

Old rows are uncancelled rows of the pair without a bundle, posted before the entry, or at the same posting time and created up to it (strictly before when the entry is excluded).

**Evidence** [legacy.py L76–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L76-L87) `legacy_condition`

---

<a id="e-stk-rest-132"></a>

### E-STK-REST-132 · Old-style totals per batch or serial number

`calculation` · trigger `called-by:get_valuation_steps` · applies to Stock Ledger Entry · confidence high

For batches, quantity, value and move count are summed per `batch_no`, limited to the requested names or to non-empty batches. For serial numbers they are accumulated from the split rows.

**Evidence** [legacy.py L102–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L102-L118) `get_totals`; [legacy.py L121–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L121-L135) `get_batch_totals`

---

<a id="e-stk-rest-133"></a>

### E-STK-REST-133 · Reading old serial rows

`report` · trigger `called-by:get_valuation_steps` · applies to Stock Ledger Entry · confidence high

Old rows with a serial list are read; when at most 50 serial numbers are wanted the database filters to them (an empty wanted set reads nothing), otherwise all rows are read and filtered afterwards.

**Evidence** [legacy.py L147–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L147-L163) `get_serial_rows`; [legacy.py L138–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L138-L144) `get_serial_lines`; [legacy.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/legacy.py#L8-L8) `<module>`

---

<a id="e-stk-rest-134"></a>

### E-STK-REST-134 · Parts attached to each entry

`report` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

For serial items a book of serial movements, and otherwise a book of batch balances, is built over the window; every entry receives its parts, serial parts get serial number labels and all parts get a flag telling whether their source document was a return.

**Evidence** [serial_batch.py L15–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L15-L33) `set_serial_batch_details`

---

<a id="e-stk-rest-135"></a>

### E-STK-REST-135 · Stock summary of a serial or batch item

`report` · trigger `called-by:get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

For serial items the held serial numbers up to the anchor entry are grouped by rate; for batch items the batch parts are listed. The gap between the ledger value and the parts is computed, and serial labels are filled for parts and gap causes.

**Evidence** [serial_batch.py L36–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L36-L47) `get_stock_summary`

---

<a id="e-stk-rest-136"></a>

### E-STK-REST-136 · Serial history used for the window

`report` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

With a focus the history of that serial alone is read; otherwise of all serial numbers moved in the window. Only movements of window rows become parts.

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

When the window bundles hold at most 500 distinct serial numbers their histories are read by name; beyond that a subquery is used and old-style serial lines are added for the serial numbers found, then sorted by posting time, creation and line.

**Evidence** [serial_batch.py L103–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L103-L122) `get_window_serial_history`; [serial_batch_bundle.py L37–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L37-L37) `<module>`

---

<a id="e-stk-rest-140"></a>

### E-STK-REST-140 · Reading the history of serial numbers

`report` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Serial numbers are read in batches, skipping empty values, from submitted uncancelled bundle entries of the item and warehouse joined to uncancelled ledger rows, up to the given row (same time: creation not later). Old-style lines are added and the result ordered by posting time, creation and line.

**Evidence** [serial_batch.py L125–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L125-L134) `get_serial_history`; [serial_batch.py L137–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L137-L138) `history_order`; [serial_batch.py L141–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L141-L160) `serial_history_query`

---

<a id="e-stk-rest-141"></a>

### E-STK-REST-141 · Running totals per batch or serial number

`calculation` · trigger `called-by:make_batch_book, get_serial_summary and get_batch_parts` · applies to Valuation Rate Breakdown page · confidence high

Totals of quantity, value and number of moves are summed from entries posted before the row and, at the same time, from entries whose ledger row was created up to it (strictly before when excluded), then old-style totals are added. Without a name list, groups below 0.000001 quantity and 0.005 value in a query result are dropped. An empty name list gives nothing.

**Edge cases**

- The zero filter is applied to each of the two queries separately, before the results are added.

**Evidence** [serial_batch.py L163–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L163-L187) `get_entry_totals`; [serial_batch.py L190–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L190-L207) `totals_queries`; [serial_batch.py L210–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L210-L217) `add_to_total`

---

<a id="e-stk-rest-142"></a>

### E-STK-REST-142 · Which serial numbers count as held

`calculation` · trigger `called-by:get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

A serial number with positive total quantity and a single move keeps its total value as its rate. Those with more moves are traced through history, as are up to 200 serial numbers with no quantity but value left (difference at least 0.005), largest value first; tracing replaces their rate with that of the held movement.

**Evidence** [serial_batch.py L220–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L220-L233) `get_serial_summary`; [serial_batch.py L251–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L251-L252) `is_different`; [serial_batch.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L8-L12) `<module>`

---

<a id="e-stk-rest-143"></a>

### E-STK-REST-143 · Grouping held serial numbers by rate

`report` · trigger `called-by:get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

Held serial numbers are grouped by rate rounded to 2 decimals, each group showing quantity, value and up to 10 numbers with a count of the rest, largest group first.

**Evidence** [serial_batch.py L236–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L236-L244) `group_serials`; [serial_batch.py L319–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L319-L325) `add_serial`; [serial_batch.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L8-L12) `<module>`

---

<a id="e-stk-rest-144"></a>

### E-STK-REST-144 · Tracking one serial number through movements

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

An inward movement records the serial as held at its rate (absolute value over quantity). An outward one releases it: an old-style line takes the held rate, a bundle line whose rate differs from the held rate by 0.005 or more is recorded as a mismatch. A movement in the window becomes a part carrying quantity and value before (1 and the held rate, or 0).

**Evidence** [serial_batch.py L262–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L262-L282) `SerialBook.add`; [serial_batch.py L247–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L247-L248) `unit_rate`; [serial_batch.py L256–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L256-L260) `SerialBook.__init__`; [serial_batch.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L8-L12) `<module>`; [serial_batch.py L251–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L251-L252) `is_different`

---

<a id="e-stk-rest-145"></a>

### E-STK-REST-145 · Recording and grouping rate mismatches and parts

`calculation` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

A mismatch is kept per ledger row with expected (first held) and actual rate, the serial numbers and an accumulated gap of expected minus actual. Parts of an entry are grouped by rounded rate, source voucher and source rate, and carry the source voucher type, number, date and rate.

**Evidence** [serial_batch.py L284–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L284-L298) `SerialBook.add_mismatch`; [serial_batch.py L304–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L304-L316) `add_serial_to_group`; [serial_batch.py L300–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L300-L301) `SerialBook.entry_parts`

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

Batches with zero quantity (6 decimals) and value below 0.005 are skipped. Batches without their own rate are merged into one shared group with a count; the others are listed by quantity, largest first, with the shared group last.

**Evidence** [serial_batch.py L374–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L374-L399) `get_batch_parts`; [serial_batch.py L8–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L8-L12) `<module>`; [serial_batch.py L251–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L251-L252) `is_different`

---

<a id="e-stk-rest-149"></a>

### E-STK-REST-149 · When all batches share one rate

`defaulting` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Batches share the item rate when the method is `Moving Average` and `do_not_use_batchwise_valuation` of `Stock Settings` is set.

**Settings**

- Stock Settings do_not_use_batchwise_valuation

**Evidence** [serial_batch.py L402–405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L402-L405) `uses_shared_batch_rate`

---

<a id="e-stk-rest-150"></a>

### E-STK-REST-150 · Classifying batch valuation of an item

`state` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

The kind is `shared` when batches share the item rate; otherwise from the distinct `use_batchwise_valuation` flags of the item batches: `own` when none is 0 (including no batches), `mixed` when both values occur, else `shared`.

**Evidence** [serial_batch.py L408–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L408-L424) `get_batch_valuation`

---

<a id="e-stk-rest-151"></a>

### E-STK-REST-151 · Batch labels and own-rate flags

`data-model` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

A batch keeps its own rate when `use_batchwise_valuation` is set and batches do not share the item rate. Its label is `batch_id`, else the record name.

**Evidence** [serial_batch.py L427–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L427-L445) `get_batches`

---

<a id="e-stk-rest-152"></a>

### E-STK-REST-152 · Gap between ledger value and parts

`calculation` · trigger `called-by:get_stock_breakdown` · applies to Valuation Rate Breakdown page · confidence high

The gap is the ledger stock value of the anchor row minus the sum of part values; below 1 it is ignored. Otherwise the largest 5 mismatches by absolute gap are reported as causes, with the number of further ones and the sum of all mismatch gaps as explained.

**Formula**

gap = ledger value - sum of part values

**Evidence** [serial_batch.py L448–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L448-L462) `get_stock_gap`

---

<a id="e-stk-rest-153"></a>

### E-STK-REST-153 · Serial number labels

`data-model` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

Shown serial numbers are labelled with the `serial_no` of the `Serial No` record, falling back to the record name.

**Evidence** [serial_batch.py L465–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L465-L476) `set_serial_labels`

---

<a id="e-stk-rest-154"></a>

### E-STK-REST-154 · Marking parts that came in on a return

`state` · trigger `called-by:get_valuation_steps` · applies to Valuation Rate Breakdown page · confidence high

A part is flagged as coming from a return when its source voucher is a Purchase Receipt, Purchase Invoice, Delivery Note or Sales Invoice with `is_return` set.

**Evidence** [serial_batch.py L479–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/page/valuation_rate_breakdown/serial_batch.py#L479-L489) `set_source_returns`

---
