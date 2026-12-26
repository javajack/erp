# E-SUBCON audit 3

Date: 2026-12-26. Independent read of the cited code; nothing under sources/ was run.

## Counts

Rules judged: 30

By verdict: {"faithful":27,"incomplete":2,"inaccurate":1}

By severity: {"none":27,"low":1,"medium":2}

Dispositions sampled: 0. Functions checked: 4; behaviours found missing: 1.

## High-severity findings

None.

## Pattern

The few errors are conditions that sit one level outside the sentence being written: a filter guard on a helper (271, exploded BOM), an enclosing form-state block above the cited range (096), and a sibling precondition in a cited helper (286). Field, account and formula details in the sample were accurate.

## All non-faithful rules

- E-SUBCON-096 (incomplete, low): The buttons are only built inside the docstatus == 1 block (subcontracting_inward_order.js line 117, outside the cited 133-160). The rule states only "when not Closed", so it would offer them on a draft. E-SUBCON-095 states the submitted condition only for Close/Re-open; the server mappings (E-SUBCON-139, 142) require docstatus 1.
- E-SUBCON-271 (inaccurate, medium): The job card restriction is applied only when materials are read from BOM Item lines: subcontracting_controller.py line 1099 requires doctype == "BOM Item". With include_exploded_items set, the exploded lines are not filtered by job card. The rule states the job card filter without that limit. Phantom expansion also does not pass the job card down (1105-1107).
- E-SUBCON-286 (incomplete, medium): validate_no_purchase_receipt_made (subcontracting_receipt.py 2000-2003) also refuses to make a Purchase Receipt unless the Subcontracting Receipt is submitted (docstatus 1). The rule and its errors omit this.
