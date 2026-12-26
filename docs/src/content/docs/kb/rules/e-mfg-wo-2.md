---
title: "E-MFG-WO: rules 121 to 249"
description: "Rule catalogue for Work orders and job cards, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Work orders and job cards](/kb/manufacturing/e-mfg-wo/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-mfg-wo-121"></a>

### E-MFG-WO-121 · Completed quantity from sub operations

`calculation` · trigger `validate` · applies to Job Card · confidence high

When a card has sub operations its total completed quantity is the smallest completed quantity among them.

**Formula**

total_completed_qty = min(sub_operations completed_qty)

**Evidence** [job_card.py L626–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L626-L632) `JobCard.set_total_completed_qty_from_sub_operations`

---

<a id="e-mfg-wo-122"></a>

### E-MFG-WO-122 · Capacity based overlap decision

`calculation` · trigger `called-by:overlap checks and scheduling` · applies to Job Card, Workstation · confidence high

Overlapping logs from time logs and schedules are ordered by end time. If they do not fill the workstation's capacity there is no clash. When the card has only a workstation type, the first free workstation of that type is assigned instead of reporting a clash; otherwise the earliest ending log is returned.

**Evidence** [job_card.py L634–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L634-L649) `JobCard.get_overlap_for`; [job_card.py L651–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L651-L655) `JobCard.get_overlapping_time_logs`; [job_card.py L790–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L790-L794) `JobCard.get_free_workstation`

---

<a id="e-mfg-wo-123"></a>

### E-MFG-WO-123 · Counting used workstation capacity

`calculation` · trigger `called-by:overlap checks` · applies to Job Card, Workstation · confidence high

Capacity is the workstation's `production_capacity`, 1 when unset or no workstation. With capacity 1 any overlapping log is a clash. Otherwise logs of the same card that overlap are merged, then packed by start time into parallel lanes, a log joining a lane whose end is not after its start; the capacity is full when lanes reach it.

**Evidence** [job_card.py L657–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L657-L661) `JobCard.get_production_capacity`; [job_card.py L663–671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L663-L671) `JobCard.has_overlap`; [job_card.py L673–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L673-L691) `JobCard.get_alloted_capacity`; [job_card.py L2609–2618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2609-L2618) `merge_time_logs_per_job_card`

---

<a id="e-mfg-wo-124"></a>

### E-MFG-WO-124 · Which logs are considered for overlap

`calculation` · trigger `called-by:overlap checks` · applies to Job Card, Job Card Time Log, Job Card Scheduled Time · confidence high

The window end is the log's To Time, or the far future sentinel for a running log when running logs are included, else its From Time. Matching logs start before that end and end after the log's start (open logs of draft cards too when included), exclude the row itself and its own card, ignore cancelled cards and are ordered by end time; an open end is treated as the sentinel. With remaining minutes given and end not after start, the end is extended by them.

**Evidence** [job_card.py L693–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L693-L712) `JobCard.get_time_logs`; [job_card.py L714–740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L714-L740) `JobCard.get_base_overlap_query`

---

<a id="e-mfg-wo-125"></a>

### E-MFG-WO-125 · Workstation and source filters for overlap

`calculation` · trigger `called-by:overlap checks` · applies to Job Card, Workstation · confidence high

Logs are limited to the card's workstation; with only a workstation type, to that type's enabled workstations, or to the type itself when there are none; with neither, no workstation filter applies. Scheduled slots are read only from draft cards with zero logged minutes, and for an employee only from that employee's other draft cards, none being read when there are no such cards.

**Edge cases**

- A card with neither workstation nor type is compared with overlapping logs on every workstation, with a capacity of one.

**Evidence** [workstation_type.py L99–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.py#L99-L104) `get_workstations`; [job_card.py L742–751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L742-L751) `JobCard.apply_workstation_filters`; [job_card.py L753–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L753-L757) `JobCard.apply_employee_filters`; [job_card.py L759–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L759-L765) `JobCard.apply_docstatus_filters`; [job_card.py L697–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L697-L698) `JobCard.get_time_logs`; [job_card.py L657–671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L657-L671) `JobCard`

---

<a id="e-mfg-wo-126"></a>

### E-MFG-WO-126 · Employee's other open cards

`data-model` · trigger `called-by:overlap checks` · applies to Job Card, Employee · confidence high

Open cards of an employee are other draft cards with a time log for that employee, limited to the given workstation when there is one.

**Evidence** [job_card.py L767–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L767-L788) `JobCard.get_open_job_cards`

---

<a id="e-mfg-wo-127"></a>

### E-MFG-WO-127 · Capacity planning loop

`calculation` · trigger `called-by:job card creation with capacity planning` · applies to Job Card, Work Order · confidence high

Scheduling starts with the required minutes of the card and repeats until none remain: find a start free of clashes and inside working hours; without working hours (or with overtime allowed) book the whole remainder at once; otherwise book up to the slot end and continue from there.

**Evidence** [job_card.py L796–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L796-L806) `JobCard.schedule_time_logs`; [work_order.py L4250–4251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4250-L4251) `<module>`

---

<a id="e-mfg-wo-128"></a>

### E-MFG-WO-128 · Finding a start time

`calculation` · trigger `called-by:capacity planning` · applies to Job Card, Workstation · confidence high

The planned start of a row is settled in passes. Each pass notes the current `planned_start_time`, runs the overlap check for the workstation, which may move the start, and then aligns the start to working time. The passes repeat until a whole pass leaves the start equal to the value noted before both steps, so a move made by the overlap check alone also causes another pass. The result of the last working time alignment (`align_start_to_working_time`, the end of the slot) is returned.

**Evidence** [job_card.py L808–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L808-L821) `JobCard.place_row_start`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-mfg-wo-129"></a>

### E-MFG-WO-129 · Aligning to working hours and holidays

`calculation` · trigger `called-by:capacity planning` · applies to Job Card, Workstation, Manufacturing Settings · confidence high

Enabled working hour slots are sorted by start. For up to 366 days: skip holidays, then, if there are no slots or `allow_overtime` is on, stop with no slot limit; otherwise take the first slot ending after the proposed start, raising the start to the slot start, else move to the first slot of the next day.

**Settings**

- Manufacturing Settings `allow_overtime` (off by default): books without working-hour limits

**Evidence** [job_card.py L823–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L823-L838) `JobCard.align_start_to_working_time`; [job_card.py L840–847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L840-L847) `JobCard.move_start_into_working_slot`; [job_card.py L2666–2670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2666-L2670) `get_sorted_working_hours`; [manufacturing_settings.json L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L54-L61) `<module>`

---

<a id="e-mfg-wo-130"></a>

### E-MFG-WO-130 · Holiday shifting

`calculation` · trigger `called-by:capacity planning` · applies to Job Card, Workstation · confidence high

A date on the workstation's holiday list moves forward to the next non-holiday, keeping the time of day, unless the workstation has no holiday list or `allow_production_on_holidays` is set.

**Settings**

- Manufacturing Settings `allow_production_on_holidays`

**Evidence** [job_card.py L878–888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L878-L888) `JobCard.adjust_start_date_for_holiday`; [workstation.py L193–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L193-L204) `Workstation.validate_workstation_holiday`

---

<a id="e-mfg-wo-131"></a>

### E-MFG-WO-131 · Moving past a clashing log

`calculation` · trigger `called-by:capacity planning` · applies to Job Card, Workstation · confidence high

A card with only a workstation type is given the first enabled workstation of that type, by creation; when the type has none, planning is refused. While a clash remains, the start moves to the clashing log's end plus `mins_between_operations` and is checked again.

**Settings**

- Manufacturing Settings `mins_between_operations` (field default 10): gap added after a clashing log

**Refused when**

- The workstation type has no enabled workstation.

**Edge cases**

- A card with neither workstation nor workstation type searches for enabled workstations that have no type and takes the first one created.

**Open questions**

- The fallback for a card with no workstation type is read from the filter on an empty type; whether such a card can reach planning was not established.

**Evidence** [job_card.py L849–871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L849-L871) `JobCard.validate_overlap_for_workstation`; [manufacturing_settings.py L81–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L81-L84) `get_mins_between_operations`; [workstation_type.py L99–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.py#L99-L104) `get_workstations`; [manufacturing_settings.json L82–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L82-L89) `<module>`

---

<a id="e-mfg-wo-132"></a>

### E-MFG-WO-132 · Booking a scheduled slot

`calculation` · trigger `called-by:capacity planning` · applies to Job Card, Job Card Scheduled Time · confidence high

Without working hours the planned end is start plus remaining minutes. Inside a slot, work ending by the slot end is booked fully; otherwise it is booked to the slot end and the booked minutes are subtracted. Each booking appends a scheduled row with from, to, zero completed quantity and the minutes.

**Evidence** [job_card.py L873–876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L873-L876) `JobCard.schedule_without_working_hours`; [job_card.py L890–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L890-L903) `JobCard.consume_working_hour_slot`; [job_card.py L993–1002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L993-L1002) `JobCard.update_time_logs`

---

<a id="e-mfg-wo-134"></a>

### E-MFG-WO-134 · Sub operation status from time logs

`state` · trigger `validate` · applies to Job Card, Job Card Operation · confidence high

Logs are grouped by sub operation; the last log of a group decides Work In Progress (no minutes) or Complete, and On Hold cards show Pause. A row already Complete keeps its status. Completed time is the group's minutes divided by the number of distinct employees; completed quantity is replaced only when non-zero; process loss is the group's sum. Rows with no logs reset to Pending and zero.

**Edge cases**

- Process loss is rounded to the field precision.
- Logs without an employee count as one employee in the divisor.

**Formula**

completed_time = sum(time_in_mins) / distinct employees

**Evidence** [job_card.py L940–991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L940-L991) `JobCard.update_sub_operation_status`

---

<a id="e-mfg-wo-135"></a>

### E-MFG-WO-135 · Keeping component rows in step

`defaulting` · trigger `validate` · applies to Job Card · confidence high

A new card sent without components is filled automatically; an existing card with components is rebuilt only when `for_quantity` changed.

**Evidence** [job_card.py L1004–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1004-L1015) `JobCard.reset_required_items`

---

<a id="e-mfg-wo-136"></a>

### E-MFG-WO-136 · Refreshing component rows on request

`defaulting` · trigger `whitelisted` · applies to Job Card, Work Order · confidence high

Components are rebuilt from the work order's required items; the form calls this when `for_quantity` is edited, and so do card creation from a work order (for semi-finished tracking, or transfer against Job Card without skipped transfer) and the making of a corrective card. Nothing happens without a work order, or when semi-finished goods are not tracked and the order transfers against the Work Order or skips transfer. Old rows not matched by the order are removed only if nothing was transferred or consumed on them.

**Evidence** [job_card.py L1017–1019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1017-L1019) `JobCard.get_required_items`; [job_card.py L1021–1040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1021-L1040) `JobCard.set_required_items`; [job_card.js L1064–1071](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L1064-L1071) `<module>`; [work_order.py L4240–4243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4240-L4243) `create_job_card`; [job_card.py L2955–2958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2955-L2958) `make_corrective_job_card.set_missing_values`

---

<a id="e-mfg-wo-137"></a>

### E-MFG-WO-137 · Quantities held by sibling cards

`calculation` · trigger `called-by:component calculation` · applies to Job Card · confidence high

Sibling cards are other non-cancelled, non-corrective cards of the same work order and operation row. Their summed `for_quantity` and summed required quantity per item are used.

**Evidence** [job_card.py L1042–1062](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1042-L1062) `JobCard.get_other_job_cards_qty`

---

<a id="e-mfg-wo-138"></a>

### E-MFG-WO-138 · Building one component row

`defaulting` · trigger `called-by:component calculation` · applies to Job Card, Work Order, Item · confidence high

An order without semi-finished tracking whose item has neither operation nor operation row is refused. Only the card's own materials are taken, except on corrective cards which take all. An existing row of the item gets the new quantity but never below what was transferred; a new row takes the card's source warehouse, else the order row's, with item stock unit, group, name and description.

**Refused when**

- A raw material has no operation.

**Edge cases**

- A material belongs to the card by equal operation row index when both sides have one, else by operation name ([E-MFG-WO-140](/kb/rules/e-mfg-wo-2/#e-mfg-wo-140)).

**Formula**

required_qty = max(share, transferred_qty)

**Evidence** [job_card.py L1064–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1064-L1095) `JobCard.set_required_item`; [job_card.py L1674–1677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1674-L1677) `JobCard`

---

<a id="e-mfg-wo-139"></a>

### E-MFG-WO-139 · Card's share of a component

`calculation` · trigger `called-by:component calculation` · applies to Job Card, Work Order · confidence high

The share is the order requirement scaled to the running total of card quantities of the operation and rounded, less what sibling cards already hold, so rounding differences fall on later cards.

**Edge cases**

- When the order lists the same item on several of the card's rows, the sibling quantity per item is subtracted from each row's share, and only the first row reuses an existing card row.
- The share can be negative when sibling cards hold more than the running total; an existing row is then held at its transferred quantity, a new row takes the negative value.

**Formula**

share = round(required_qty * (other cards' for_quantity + for_quantity) / operation_qty) - other cards' required_qty

**Evidence** [job_card.py L1097–1103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1097-L1103) `JobCard.get_required_qty`; [job_card.py L1054–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1054-L1061) `JobCard`; [job_card.py L1076–1079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1076-L1079) `JobCard`

---

<a id="e-mfg-wo-140"></a>

### E-MFG-WO-140 · Ownership of a material by a card

`calculation` · trigger `called-by:JobCard.get_items_short_of_share; called-by:JobCard.set_required_item; called-by:additional cost of a job card manufacture entry; called-by:subcontracting material selection for a job card` · applies to Job Card · confidence high

The system decides whether a material row of the Work Order or BOM belongs to a Job Card. When both the material row and the card have a nonzero operation row index (`operation_row_id`), the material belongs to the card only if the two integers are equal, whatever the operation names are. Otherwise it belongs to the card only if the two operation names (`operation`) are equal. Two empty operation names therefore also match.

**Edge cases**

- A corrective card is handled by the caller: component rows are built from all materials for it, while the short material check still applies this test.

**Evidence** [job_card.py L1674–1677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1674-L1677) `JobCard.is_own_material`; [job_card.py L1667–1668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1667-L1668) `JobCard.get_items_short_of_share`; [job_card.py L1072–1073](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1072-L1073) `JobCard.set_required_item`; [bom.py L2096–2099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2096-L2099) `_is_job_card_row`

**Tests cited** `TestJobCard.test_set_operation_id`

---

<a id="e-mfg-wo-141"></a>

### E-MFG-WO-141 · Derived values before save

`calculation` · trigger `before_save` · applies to Job Card · confidence high

Before saving, expected and actual dates and time required are recalculated, then process loss.

**Evidence** [job_card.py L1105–1107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1105-L1107) `JobCard.before_save`

---

<a id="e-mfg-wo-142"></a>

### E-MFG-WO-142 · Card submission sequence

`posting` · trigger `on_submit` · applies to Job Card · confidence high

Submitting checks inspection, material transfer, work order and time logs, and later operations, then updates the work order and the transferred quantity.

**Evidence** [job_card.py L1109–1115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1109-L1115) `JobCard.on_submit`

---

<a id="e-mfg-wo-143"></a>

### E-MFG-WO-143 · Card cancellation

`posting` · trigger `on_cancel` · applies to Job Card, Quality Inspection · confidence high

Cancelling ignores the link from Quality Inspection, refuses when later operations have used the quantity, then updates the work order and transferred quantity.

**Evidence** [job_card.py L1117–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1117-L1121) `JobCard.on_cancel`

---

<a id="e-mfg-wo-144"></a>

### E-MFG-WO-144 · Quality inspection required at submit

`validation` · trigger `submit` · applies to Job Card, Quality Inspection · confidence high

Inspection applies when both the BOM has `inspection_required` and the work order operation has `quality_inspection_required`. A card without an inspection is refused; the reference must match the card and produced item.

**Refused when**

- A quality inspection is required.

**Edge cases**

- The inspection reference must point to this card and carry the produced item's code; a reference to a record that does not exist passes this particular check.

**Evidence** [job_card.py L1123–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1123-L1143) `JobCard.validate_inspection`; [quality_inspection.py L741–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L741-L766) `validate_qi_reference`

---

<a id="e-mfg-wo-145"></a>

### E-MFG-WO-145 · Unsubmitted or rejected inspection

`validation` · trigger `submit` · applies to Job Card, Quality Inspection, Stock Settings · confidence high

For a required inspection: if it is not submitted, the card is refused when `action_if_quality_inspection_is_not_submitted` is Stop, else an orange alert is shown. If submitted and Rejected, it is refused when `action_if_quality_inspection_is_rejected` is Stop, else warned.

**Settings**

- Stock Settings `action_if_quality_inspection_is_not_submitted` and `action_if_quality_inspection_is_rejected`, each Stop (default) or Warn

**Refused when**

- Inspection is not submitted.
- Inspection is rejected.

**Edge cases**

- A cancelled inspection counts as not submitted.

**Evidence** [job_card.py L1123–1185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1123-L1185) `JobCard.validate_inspection`; [stock_settings.json L133–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L133-L137) `<module>`; [stock_settings.json L269–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L269-L274) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-146"></a>

### E-MFG-WO-146 · Material transfer required at submit

`validation` · trigger `submit` · applies to Job Card · confidence high

Unless semi-finished tracking with skipped transfer, a card without finished good that is not corrective and has components is refused when `transferred_qty` is below `for_quantity` or some material is short. A material is short when it is below both the card's share of the work order and the card row's required quantity, or below the share with no card row ([E-MFG-WO-165](/kb/rules/e-mfg-wo-2/#e-mfg-wo-165), [E-MFG-WO-166](/kb/rules/e-mfg-wo-2/#e-mfg-wo-166)). The same check runs when a timer is started and when a job is completed from the card.

**Conditions**

- The skip transfer flag alone, without semi-finished tracking, does not bypass this check.

**Refused when**

- Materials are not fully transferred.

**Evidence** [job_card.py L1187–1197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1187-L1197) `JobCard.validate_transfer_qty`; [job_card.py L1631–1672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1631-L1672) `JobCard`; [job_card.py L2247–2251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2247-L2251) `JobCard`; [job_card.py L2285–2291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2285-L2291) `JobCard`

---

<a id="e-mfg-wo-147"></a>

### E-MFG-WO-147 · Stopped work order and submit preconditions

`validation` · trigger `submit` · applies to Job Card, Work Order · confidence high

A card of a Stopped work order cannot be submitted. Otherwise the hold and time log checks follow.

**Refused when**

- The work order is stopped.

**Evidence** [job_card.py L1199–1208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1199-L1208) `JobCard.validate_job_card`

---

<a id="e-mfg-wo-148"></a>

### E-MFG-WO-148 · No submit while On Hold

`validation` · trigger `submit` · applies to Job Card · confidence high

A paused card must be resumed and completed before it can be submitted.

**Refused when**

- The card is on hold.

**Evidence** [job_card.py L1210–1217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1210-L1217) `JobCard.validate_not_on_hold`

---

<a id="e-mfg-wo-149"></a>

### E-MFG-WO-149 · Time logs needed at submit

`validation` · trigger `submit` · applies to Job Card, Manufacturing Settings · confidence high

Except for semi-finished subcontracted cards, at least one time log is required, and with `enforce_time_logs` every log needs From and To Time.

**Settings**

- Manufacturing Settings `enforce_time_logs` (off by default)

**Refused when**

- No time logs.
- A log lacks From or To Time.

**Evidence** [job_card.py L1219–1234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1219-L1234) `JobCard.validate_time_logs_present`; [manufacturing_settings.json L220–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L220-L225) `<module>`

---

<a id="e-mfg-wo-150"></a>

### E-MFG-WO-150 · Quantity reconciliation at submit

`validation` · trigger `submit` · applies to Job Card · confidence high

Except for semi-finished subcontracted cards, and with a non-zero `for_quantity`, completed plus process loss plus pending must equal it at total completed precision, unless the excess is within the allowed overproduction.

**Refused when**

- Quantities do not add up to the quantity to manufacture.

**Formula**

total_completed_qty + process_loss_qty + pending_qty = for_quantity

**Evidence** [job_card.py L1236–1259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1236-L1259) `JobCard.validate_time_logs_present`; [job_card.py L1219–1221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1219-L1221) `JobCard`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-151"></a>

### E-MFG-WO-151 · Overproduction hint in refusals

`report` · trigger `called-by:quantity refusals` · applies to Job Card · confidence high

When semi-finished goods are not tracked and a tolerance is set, quantity refusals add the largest completed quantity allowed for this cycle, net of what was already processed.

**Formula**

allowed = with_overproduction(processed_qty + for_quantity) - processed_qty

**Evidence** [job_card.py L1261–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1261-L1273) `JobCard.get_overproduction_hint`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-152"></a>

### E-MFG-WO-152 · Expected and actual dates

`calculation` · trigger `before_save` · applies to Job Card · confidence high

Without time logs the actual dates are cleared. Scheduled rows give expected start and end and `time_required`; time logs give actual start and end and `total_time_in_mins`. Start is the earliest and end the latest of all from and to times; if the last log is open the actual end is blank and minutes are not recomputed here. Log minutes count overlaps once.

**Evidence** [job_card.py L1275–1287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1275-L1287) `JobCard.set_expected_and_actual_time`; [job_card.py L1289–1310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1289-L1310) `JobCard.set_time_for_child_table`

---

<a id="e-mfg-wo-154"></a>

### E-MFG-WO-154 · Process loss of a card

`calculation` · trigger `before_save` · applies to Job Card · confidence high

Loss is left untouched while any sub operation is incomplete. Otherwise it is reset to 0 and, if the card had completed quantity or loss and `for_quantity` exceeds completed, set to the remainder after pending, not below 0.

**Formula**

process_loss_qty = max(for_quantity - total_completed_qty - pending_qty, 0)

**Evidence** [job_card.py L1312–1327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1312-L1327) `JobCard.set_process_loss`

---

<a id="e-mfg-wo-155"></a>

### E-MFG-WO-155 · Updating the work order from cards

`posting` · trigger `submit` · applies to Job Card, Work Order · confidence high

Runs on submit, cancel, later time changes and Manufacture entries. Without a work order, or for corrective cards while `add_corrective_operation_cost_in_finished_good_valuation` is off, nothing happens. Submitted non-corrective cards of the operation are summed (completed, minutes, loss, pending); with semi-finished tracking completed is the larger of manufactured and completed per card. Corrective cards update cost; others with an operation row are checked and update the row.

**Settings**

- Manufacturing Settings `add_corrective_operation_cost_in_finished_good_valuation` (off by default)

**Edge cases**

- A corrective card updates the order's cost even without an operation row.

**Evidence** [job_card.py L1329–1359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1329-L1359) `JobCard.update_work_order`; [job_card.py L1470–1485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1470-L1485) `JobCard.get_current_operation_data`; [stock_entry.py L3866–3866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3866-L3866) `StockEntry.update_work_order`; [manufacturing_settings.json L169–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L169-L174) `<module>`

---

<a id="e-mfg-wo-156"></a>

### E-MFG-WO-156 · Semi-finished output totals

`posting` · trigger `called-by:set_manufactured_qty` · applies to Job Card, Work Order, Sales Order · confidence high

With an operation row, the order is read and, if it belongs to a production plan, the plan row is locked first. The work order operation's `completed_qty` becomes the sum over submitted non-corrective cards of the larger of manufactured and completed quantity, rounded. If the card's finished good is the order's item, the order's `produced_qty` becomes the sum of manufactured quantities, the production plan is validated again with the order's process loss, sales orders are updated and the order status recomputed.

**Edge cases**

- This runs on every recalculation of a card's manufactured quantity, also for orders that do not track semi-finished goods.

**Evidence** [job_card.py L1361–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1361-L1380) `JobCard.update_semi_finished_good_details`; [job_card.py L2649–2654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2649-L2654) `get_semi_fg_completed_qty`; [job_card.py L1458–1468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1458-L1468) `JobCard.get_submitted_operation_job_cards`; [job_card.py L325–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L325-L350) `JobCard`

---

<a id="e-mfg-wo-157"></a>

### E-MFG-WO-157 · Corrective operation cost

`calculation` · trigger `submit` · applies to Job Card, Work Order · confidence high

The order's `corrective_operation_cost` is the sum over all its submitted corrective cards of minutes over 60 times hour rate, rounded; operating cost is recalculated and the submitted order saved.

**Formula**

cost = sum(total_time_in_mins / 60 * hour_rate)

**Evidence** [job_card.py L1382–1397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1382-L1397) `JobCard.update_corrective_in_work_order`

---

<a id="e-mfg-wo-158"></a>

### E-MFG-WO-158 · Cancel blocked by production already booked

`validation` · trigger `cancel` · applies to Job Card, Work Order · confidence high

Only on cancellation: the operation's remaining completed plus loss quantity, converted to order units, must not fall below the order's `produced_qty`.

**Refused when**

- Cancel the manufacturing entries of the work order first.

**Formula**

operation_total = (completed + loss) * order qty / operation_qty

**Evidence** [job_card.py L1399–1418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1399-L1418) `JobCard.validate_produced_quantity`

---

<a id="e-mfg-wo-159"></a>

### E-MFG-WO-159 · Writing results into the work order operation

`posting` · trigger `submit` · applies to Job Card, Work Order · confidence high

The matching operation row receives completed, loss and pending quantities, operation minutes and the earliest start and latest end of submitted non-corrective cards' logs. Operation status, operating cost and actual dates are recomputed; with semi-finished tracking also process loss and sales order quantities; then order status is set and the order saved even though submitted.

**Evidence** [job_card.py L1420–1456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1420-L1456) `JobCard.update_work_order_data`

---

<a id="e-mfg-wo-160"></a>

### E-MFG-WO-160 · Consumed quantity on card rows

`posting` · trigger `called-by:stock entry submit and cancel` · applies to Job Card, Stock Entry · confidence high

For Manufacture entries, each referenced component row's `consumed_qty` becomes the sum of `transfer_qty` over submitted Manufacture entry rows pointing at it.

**Evidence** [job_card.py L1487–1515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1487-L1515) `JobCard.set_consumed_qty_in_job_card_item`; [stock_entry.py L3864–3864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3864-L3864) `StockEntry.update_work_order`

---

<a id="e-mfg-wo-161"></a>

### E-MFG-WO-161 · Transferred quantity on card rows

`posting` · trigger `called-by:StockEntry.update_work_order (submit and cancel of a Stock Entry naming a job card, any purpose except Manufacture)` · applies to Job Card, Stock Entry · confidence high

When a Stock Entry that names a Job Card is submitted or cancelled and its purpose is not Manufacture, the system recomputes the transferred quantity (`transferred_qty`) of each Job Card Item row referenced by the entry (`job_card_item`). The value is the sum of the stock quantity (`transfer_qty`) of all submitted Material Transfer for Manufacture lines that reference that card row, with lines of return entries counted negative. A net value below zero after rounding to 6 decimals is refused. Otherwise the value, not rounded, is written to the card row, and after all rows are processed the card status is recomputed and stored.

**Conditions**

- The Stock Entry names a Job Card and its purpose is not Manufacture.
- Rows of the entry without a `job_card_item` are skipped.

**Steps**

1. Collect the card row ids of the entry.
2. Sum submitted transfer lines per card row, returns negative.
3. For each entry row with a card row id, refuse a negative net, check over transfer, and write the net value.
4. Recompute and store the card status.

**Settings**

- Manufacturing Settings `job_card_excess_transfer`: when off, the net value may not exceed the row required quantity.

**Refused when**

- More has been returned than transferred for a row (net below zero): the user is told to cancel the return entries of the named job card first.

**Edge cases**

- The sum is taken over all submitted entries for the card row and is not filtered by job card number.
- A card row with no submitted transfer line gets 0.
- The same recomputation runs on cancellation, so the cancelled entry no longer counts.

**Porting notes**

- The order of the calls matters: the card header quantity is recomputed first, then the rows, then the card status.

**Formula**

transferred_qty = sum(transfer_qty of submitted transfer lines) - sum(transfer_qty of submitted return lines)

**Evidence** [job_card.py L1518–1546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1518-L1546) `JobCard.set_transferred_qty_in_job_card_item._get_job_card_items_transferred_qty`; [job_card.py L1566–1582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1566-L1582) `JobCard.set_transferred_qty_in_job_card_item`; [job_card.py L1584–1590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1584-L1590) `JobCard.throw_components_already_returned`; [stock_entry.py L3858–3862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3858-L3862) `StockEntry.update_work_order`; [stock_entry.py L816–816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L816-L816) `StockEntry.on_submit`; [stock_entry.py L865–865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L865-L865) `StockEntry.on_cancel`

**Tests cited** `TestJobCard.test_cancel_transfer_after_components_returned`, `TestJobCard.test_return_components_within_job_card_transfer`

---

<a id="e-mfg-wo-162"></a>

### E-MFG-WO-162 · Excess transfer block

`validation` · trigger `called-by:JobCard.set_transferred_qty_in_job_card_item (submit and cancel of a Stock Entry naming a job card, purpose other than Manufacture)` · applies to Job Card, Stock Entry · confidence high

Unless the setting that allows excess transfer on job cards is on, the system refuses a Stock Entry submit or cancel that leaves the net transferred quantity of a Job Card Item row above that row's required quantity (`required_qty`). The comparison is strictly greater than, on unrounded numbers. The check runs for every entry row that references a card row, including return entries and cancellations.

**Conditions**

- Manufacturing Settings `job_card_excess_transfer` is off.
- The entry row references a card row.

**Settings**

- Manufacturing Settings `job_card_excess_transfer`: on skips this check.

**Refused when**

- The net transferred quantity of a row is above its required quantity: the user is told the row number, the required quantity with the item stock unit, the item and the job card (an over transfer error).

**Edge cases**

- Equality passes.
- No tolerance or precision is applied to the comparison.

**Evidence** [job_card.py L1548–1564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1548-L1564) `JobCard.set_transferred_qty_in_job_card_item._validate_over_transfer`; [job_card.py L1567–1578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1567-L1578) `JobCard.set_transferred_qty_in_job_card_item`

**Tests cited** `TestJobCard.test_job_card_excess_material_transfer_block`, `TestJobCard.test_job_card_excess_material_transfer`

---

<a id="e-mfg-wo-164"></a>

### E-MFG-WO-164 · Card level transferred quantity

`posting` · trigger `on_submit; on_cancel; called-by:StockEntry.update_work_order (purpose other than Manufacture)` · applies to Job Card · confidence high

The system recomputes the card level transferred quantity (`transferred_qty`) as the sum of the finished quantity (`fg_completed_qty`) of all submitted Material Transfer for Manufacture Stock Entries of the card, with return entries counted negative. With no such entry the value is 0. A net below zero after rounding to 6 decimals is refused. The value is written directly to the card without rounding and the card status is recomputed; the status is written to the database only when the caller asks (Stock Entry processing does, card submit and cancel do not). When the card has a Work Order that does not track semi finished goods, the Work Order transferred quantity is then updated from the job cards.

**Conditions**

- The Work Order part runs only when the card has a `work_order` whose `track_semi_finished_goods` is off.

**Refused when**

- The net transferred finished quantity is below zero: the user is told to cancel the return entries of the named job card first.

**Edge cases**

- A data patch also calls this recomputation with the status write switched on.

**Evidence** [job_card.py L1592–1629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1592-L1629) `JobCard.set_transferred_qty`; [job_card.py L1584–1590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1584-L1590) `JobCard.throw_components_already_returned`; [job_card.py L1109–1115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1109-L1115) `JobCard.on_submit`; [job_card.py L1117–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1117-L1121) `JobCard.on_cancel`; [stock_entry.py L3858–3862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3858-L3862) `StockEntry.update_work_order`

**Tests cited** `TestJobCard.test_cancel_transfer_after_components_returned`

---

<a id="e-mfg-wo-165"></a>

### E-MFG-WO-165 · Detecting short materials

`validation` · trigger `called-by:JobCard.validate_transfer_qty (card submit, timer start and job completion)` · applies to Job Card · confidence high

The system says a Job Card has short transferred material when at least one item meets both tests. First, the item is below the card's share of the Work Order (see [E-MFG-WO-166](/kb/rules/e-mfg-wo-2/#e-mfg-wo-166)). Second, the item either has no row on the card or has at least one card row whose transferred quantity is below its required quantity, both rounded to the precision of `transferred_qty`. So a user who lowers the editable required quantity on the card rows, and transfers it fully, is not reported as short for that item.

**Conditions**

- Several card rows of one item are short together if any one of them is short.

**Formula**

short = some item below the card share that has no card row or has a card row with transferred_qty below required_qty

**Evidence** [job_card.py L1631–1639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1631-L1639) `JobCard.has_short_transferred_material`; [job_card.py L1187–1197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1187-L1197) `JobCard.validate_transfer_qty`

**Tests cited** `TestJobCard.test_job_card_with_lowered_required_qty_can_be_submitted_after_its_transfer`

---

<a id="e-mfg-wo-166"></a>

### E-MFG-WO-166 · Materials below the card's share

`calculation` · trigger `called-by:JobCard.has_short_transferred_material` · applies to Job Card · confidence high

The system finds the materials of the card's operation that were transferred below the card's share of the Work Order. Nothing is short when the card has no Work Order, its For Quantity is zero, or the operation quantity is zero. The operation quantity is the operation row's output quantity (`output_qty`) when the Work Order tracks semi finished goods and it is nonzero, else the Work Order quantity. For each Work Order Item row that belongs to the card (see [E-MFG-WO-140](/kb/rules/e-mfg-wo-2/#e-mfg-wo-140)), the expected share is computed with the same formula as the card's component rows (see [E-MFG-WO-139](/kb/rules/e-mfg-wo-2/#e-mfg-wo-139)). The item is short when the transferred quantity on the card row of that item, rounded to the precision of `transferred_qty`, is below the rounded expected share.

**Conditions**

- `work_order` and a nonzero `for_quantity` are present.
- The operation quantity is nonzero.

**Edge cases**

- The card side is read as one value per item code, so when a card has two rows of an item only one of them is compared.
- An item with no card row counts as transferred 0.
- Other cards are the non cancelled, non corrective cards of the same Work Order and operation row.

**Formula**

expected = round(round(required_qty * (other cards for_quantity + for_quantity) / operation_qty) - other cards required_qty of the item)

**Evidence** [job_card.py L1641–1672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1641-L1672) `JobCard.get_items_short_of_share`; [job_card.py L1042–1062](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1042-L1062) `JobCard.get_other_job_cards_qty`; [job_card.py L1097–1103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1097-L1103) `JobCard.get_required_qty`; [job_card.py L423–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L423-L434) `JobCard.get_work_order_qty_details`; [work_order.py L4097–4101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4097-L4101) `get_operation_qty`

**Tests cited** `TestJobCard.test_split_job_cards_with_fractional_material_can_be_submitted_after_full_transfer`

---

<a id="e-mfg-wo-167"></a>

### E-MFG-WO-167 · Requested quantity of a card

`calculation` · trigger `called-by:MaterialRequest.update_requested_qty_in_job_card (submit, cancel and status change of a Material Request with a job card)` · applies to Job Card, Material Request · confidence high

When a Material Request that names a Job Card is submitted, cancelled or has its status changed, the card's requested quantity (`requested_qty`) is recomputed. The requested stock quantity (`stock_qty`) of each card row is summed over submitted Material Requests of the card whose status is not Stopped. Among card rows whose required quantity is above zero, the smallest ratio of requested to required is taken, multiplied by the card For Quantity, rounded to the precision of `requested_qty` and written directly to the card. With no row that needs material the value is 0.

**Edge cases**

- The ratio is not capped at 1, so when every row is over requested the value exceeds the For Quantity.
- Requests of any request type that name the card are counted.
- A row with no request has ratio 0, which makes the whole value 0.

**Formula**

requested_qty = round(min over rows(requested stock_qty / required_qty) * for_quantity)

**Evidence** [job_card.py L1679–1692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1679-L1692) `JobCard.get_requested_qty_by_item`; [job_card.py L1718–1726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1718-L1726) `JobCard.set_requested_qty`; [material_request.py L570–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L570-L572) `MaterialRequest.update_requested_qty_in_job_card`; [material_request.py L379–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L379-L382) `MaterialRequest.on_submit`; [material_request.py L428–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L428-L434) `MaterialRequest.update_status`; [material_request.py L461–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L461-L464) `MaterialRequest.on_cancel`

**Tests cited** `TestJobCard.test_material_request_updates_job_card_requested_qty`

---

<a id="e-mfg-wo-168"></a>

### E-MFG-WO-168 · Request cannot exceed pending need

`validation` · trigger `before_submit of a Material Request that names a job card` · applies to Job Card, Material Request · confidence high

Before a Material Request naming a Job Card is submitted, the card is loaded with a row lock and the request is checked. The check is skipped entirely when excess transfer on job cards is allowed. Otherwise the request's stock quantity is totalled per card row (`job_card_item`). For each card row that appears in the request, the pending quantity is the required quantity less the quantity already requested by submitted, not Stopped requests of the card. The request is refused when its total minus the pending quantity, rounded to the precision of `required_qty`, is above zero.

**Conditions**

- The request has a `job_card`.
- Manufacturing Settings `job_card_excess_transfer` is off.

**Settings**

- Manufacturing Settings `job_card_excess_transfer`: on skips the check.

**Refused when**

- A card row would be requested beyond its pending quantity: the user is told the pending quantity (never shown below zero), its stock unit, the item and the job card.

**Edge cases**

- Request rows that match no row of the card are not checked.

**Porting notes**

- The row lock on the Job Card serialises concurrent submissions so that two requests cannot both use the same pending quantity.

**Formula**

refuse when round(incoming stock_qty - (required_qty - already requested)) &gt; 0

**Evidence** [job_card.py L1694–1716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1694-L1716) `JobCard.validate_incoming_material_demand`; [job_card.py L1679–1692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1679-L1692) `JobCard.get_requested_qty_by_item`; [material_request.py L398–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L398-L401) `MaterialRequest.validate_pending_qty_in_job_card`; [material_request.py L393–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L393-L396) `MaterialRequest.before_submit`

**Tests cited** `TestJobCard.test_job_card_material_request_is_capped_at_required_qty`

---

<a id="e-mfg-wo-169"></a>

### E-MFG-WO-169 · Work order transferred quantity from cards

`calculation` · trigger `called-by:JobCard.set_transferred_qty (card submit and cancel, non Manufacture stock entry submit and cancel)` · applies to Job Card, Work Order · confidence high

When a Work Order does not track semi finished goods, transfers material against job cards and does not skip transfer, its transferred quantity for manufacturing (`material_transferred_for_manufacturing`) is derived from operation progress. For each operation, the completed quantity plus its process loss plus the upstream process loss is multiplied by the Work Order quantity, divided by the operation quantity (equal to the Work Order quantity for such orders) and rounded to the precision of the card field `total_completed_qty`. The smallest result over all operations is written. If any operation yields zero, or there are no operations, 0 is written. The upstream loss is the sum, over earlier sequence groups, of the largest process loss in each group, each capped at what the previous group completed less what that row completed.

**Conditions**

- `transfer_material_against` is Job Card and `skip_transfer` is off.
- Otherwise nothing is written to the Work Order.

**Steps**

1. Load the Work Order.
2. Compute each operation's value and stop at the first zero.
3. Write the minimum or 0 directly to the Work Order.

**Open questions**

- The stored value is derived from operation completion rather than from stock entry quantities; whether that is intended was not established.

**Formula**

operation value = round((completed_qty + process_loss_qty + upstream loss) * qty / operation qty); result = smallest operation value, or 0 if any operation value is 0

**Evidence** [job_card.py L1728–1749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1728-L1749) `JobCard.set_transferred_qty_in_work_order`; [work_order.py L4104–4130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4104-L4130) `get_upstream_process_loss`; [work_order.py L4097–4101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4097-L4101) `get_operation_qty`; [job_card.py L1626–1629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1626-L1629) `JobCard.set_transferred_qty`

**Tests cited** `TestJobCard.test_work_order_transferred_qty_with_multiple_job_cards`

---

<a id="e-mfg-wo-171"></a>

### E-MFG-WO-171 · Base card status by document state

`state` · trigger `called-by:JobCard.validate, validate_on_hold, set_manufactured_qty, set_transferred_qty, set_transferred_qty_in_job_card_item and add_time_logs_for_employess` · applies to Job Card · confidence medium

The Job Card status is first set from the document state: Open for a draft, Submitted for a submitted card, Cancelled for a cancelled card. A submitted card with a finished good then becomes Completed when manufactured quantity plus process loss, rounded to the precision of `total_completed_qty`, is at least the quantity to produce. Otherwise it becomes Work In Progress when something was transferred or material transfer is skipped, and stays Submitted when neither holds. A draft with any time log becomes Work In Progress. Later steps of the same routine (see [E-MFG-WO-172](/kb/rules/e-mfg-wo-2/#e-mfg-wo-172)) can override this value.

**Edge cases**

- A submitted card that tracks semi finished goods and has no finished good stays Submitted unless paused.
- On cancel the recomputation is run without asking for a database write, and it runs after the framework has already written the card, so the lines read here set Cancelled on the in-memory card only.

**Open questions**

- Whether the stored status of a cancelled card is set to Cancelled by some other means was not established; the cancel path read here computes it without writing it.

**Evidence** [job_card.py L1751–1764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1751-L1764) `JobCard.set_status`; [job_card.py L1117–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1117-L1121) `JobCard.on_cancel`; [job_card.py L1623–1624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1623-L1624) `JobCard.set_transferred_qty`; [document.py L1758–1759](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1758-L1759) `Document.run_before_save_methods`; [document.py L862–866](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L862-L866) `Document._save`

**Tests cited** `TestJobCard.test_job_card_statuses`

---

<a id="e-mfg-wo-172"></a>

### E-MFG-WO-172 · Material and completion status

`state` · trigger `called-by:JobCard.validate, validate_on_hold, set_manufactured_qty, set_transferred_qty, set_transferred_qty_in_job_card_item and add_time_logs_for_employess` · applies to Job Card · confidence high

After the base status (see [E-MFG-WO-171](/kb/rules/e-mfg-wo-2/#e-mfg-wo-171)), a card that does not track semi finished goods and is not cancelled is refined. With component rows, read from the stored card rows, it is Material Transferred when every row has transferred quantity at or above required, else Partially Transferred when any row has some, else unchanged. Without component rows it is Material Transferred when For Quantity is at or below Transferred Qty. Any time log then makes it Work In Progress. A submitted card becomes Completed when the quantity to produce is at or below total completed plus process loss (rounded), or when it has no component rows. For every card, a paused card is finally On Hold. The status is written to the database only when the caller asks, and when the card has a workstation the workstation status is recomputed on every run.

**Conditions**

- The material and completion steps run only when `track_semi_finished_goods` is off and `docstatus` is below 2.

**Steps**

1. Apply the material status.
2. Apply Work In Progress when time logs exist.
3. Apply Completed for a submitted card.
4. Apply On Hold when paused.
5. Store the status if asked.
6. Refresh the workstation status.

**Edge cases**

- The row comparisons are not rounded.
- A card without component rows and with zero For Quantity and zero Transferred Qty counts as Material Transferred.
- A submitted card without component rows is Completed regardless of quantities.

**Evidence** [job_card.py L1766–1799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1766-L1799) `JobCard.set_status`; [job_card.py L1801–1803](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1801-L1803) `JobCard.get_qty_to_produce`

**Tests cited** `TestJobCard.test_job_card_statuses`

---

<a id="e-mfg-wo-173"></a>

### E-MFG-WO-173 · Quantity to produce

`calculation` · trigger `called-by:JobCard.set_status; called-by:JobCard.make_stock_entry_for_semi_fg_item` · applies to Job Card · confidence high

The quantity a Job Card is expected to produce is its For Quantity (`for_quantity`) less its Pending Qty (`pending_qty`), which is left to another card. Missing values count as zero and the result is rounded to the precision of `total_completed_qty`. It drives the Completed status and the finished quantity of the semi finished goods Manufacture entry.

**Evidence** [job_card.py L1801–1803](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1801-L1803) `JobCard.get_qty_to_produce`; [job_card.py L1754–1759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1754-L1759) `JobCard.set_status`; [job_card.py L2473–2475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2473-L2475) `JobCard.make_stock_entry_for_semi_fg_item`

---

<a id="e-mfg-wo-174"></a>

### E-MFG-WO-174 · Quantities in messages

`naming` · trigger `called-by:messages` · applies to Job Card · confidence high

Messages show quantities rounded at total completed precision followed by the stock unit of the named item, else of the card.

**Evidence** [job_card.py L1805–1811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1805-L1811) `JobCard.get_qty_with_uom`

---

<a id="e-mfg-wo-175"></a>

### E-MFG-WO-175 · Resolving the operation row

`validation` · trigger `validate` · applies to Job Card · confidence high

On every validation the system resolves which Work Order Operation row (`operation_id`) a Job Card works on. Nothing happens without both a Work Order and an operation, or when a row id is already set on a submitted or cancelled card. The candidate rows are the Work Order's rows with that operation name. A row id given on a draft must be one of the candidates, if there are any. Without a row id, a single candidate is taken (for a submitted card too); several candidates on a draft force the user to choose; no candidate leaves the field empty.

**Conditions**

- `work_order` and `operation` are set.

**Refused when**

- A draft names a row id that is not among the Work Order rows of the operation: the user is told the operation does not belong to the work order.
- A draft has no row id and the operation appears several times in the work order: the user is asked to select the operation row.

**Edge cases**

- When the Work Order has no row at all for the operation name, a given row id is accepted without complaint.

**Evidence** [job_card.py L1821–1848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1821-L1848) `JobCard.set_operation_id`

**Tests cited** `TestJobCard.test_set_operation_id`

---

<a id="e-mfg-wo-176"></a>

### E-MFG-WO-176 · Operation row index

`defaulting` · trigger `validate` · applies to Job Card · confidence high

On every validation, when the Job Card has an operation row id (`operation_id`), its operation row index (`operation_row_id`) is copied from the position (`idx`) of that Work Order Operation row, so that materials are matched on the current row. Without a row id the index is left as it is.

**Edge cases**

- A row id that no longer exists empties the index.

**Evidence** [job_card.py L1850–1853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1850-L1853) `JobCard.set_operation_row_id`; [job_card.py L179–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L179-L180) `JobCard.validate`

---

<a id="e-mfg-wo-177"></a>

### E-MFG-WO-177 · Pausing a job

`state` · trigger `api:JobCard.pause_job` · applies to Job Card · confidence high

Pausing a Job Card needs write permission on it, a draft card and a card that is not already paused. The paused flag (`is_paused`) is written directly, then time logs are booked with the given end time (default now) and a completed quantity of 0 for the employees on the card (see [E-MFG-WO-192](/kb/rules/e-mfg-wo-2/#e-mfg-wo-192) and [E-MFG-WO-193](/kb/rules/e-mfg-wo-2/#e-mfg-wo-193)), and the card is saved with its normal validations. The pause does not stick when the card has no time logs or nothing left to make: validation then clears the flag again.

**Conditions**

- The caller has write permission.
- The card is a draft.
- The card is not already paused.

**Refused when**

- The card is already paused: the user is told the named card is already paused.
- The card is cancelled: the user is told a cancelled card cannot be processed.
- The card is submitted: the user is told a submitted card cannot be processed.

**Edge cases**

- The action is reached from the job card form, the workstation screen and the job card list on the work order.
- No raw material transfer check is made.
- Nothing left to make means total completed quantity plus process loss is not below For Quantity.

**Porting notes**

- The flag is written before the save; if the save is refused, both must roll back together.

**Evidence** [job_card.py L1855–1871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1855-L1871) `JobCard.pause_job`; [job_card.py L2339–2344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2339-L2344) `JobCard.validate_docstatus`; [job_card.py L307–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L307-L319) `JobCard.validate_on_hold`; [workstation.py L536–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L536-L543) `<module>`

**Tests cited** `TestJobCard.test_paused_job_card_is_released_once_all_qty_is_done`, `TestJobCard.test_job_card_timer_action_edge_cases`

---

<a id="e-mfg-wo-180"></a>

### E-MFG-WO-180 · Operation sequence: previous must be done

`validation` · trigger `validate (submitted card, or card with time logs or process loss); api:erpnext.manufacturing.doctype.job_card.job_card.make_time_log` · applies to Job Card · confidence high

For a Job Card of a Work Order that does not track semi finished goods, earlier operations must be far enough ahead. The current quantity is the total completed quantity of the submitted non corrective cards of the same operation row plus this card's total completed quantity. Every Work Order operation with a lower sequence number is then checked in sequence and row order. An operation with no completed quantity is refused, and so is one whose completed quantity is below the current quantity, whether or not its status is Completed (only the wording differs). The check is skipped for new cards, corrective cards and cards without a Work Order or sequence number.

**Conditions**

- The card is not new and not corrective.
- `work_order` and `sequence_id` are set.
- `track_semi_finished_goods` is off (the semi finished variant is [E-MFG-WO-181](/kb/rules/e-mfg-wo-2/#e-mfg-wo-181)).
- In validation it runs only when the card is submitted, has time logs, or has a nonzero process loss.

**Refused when**

- An earlier operation has no completed quantity: the user is told to complete it before this operation.
- An earlier operation that is not Completed is behind the current quantity: the user is told to complete it first.
- The current quantity exceeds the completed quantity of an earlier operation: the user is told both quantities and both operations.

**Edge cases**

- A draft card without time logs or loss can be saved and edited before earlier operations have progressed.
- Process loss is not part of the current quantity, and the comparisons are not rounded.

**Evidence** [job_card.py L1899–1953](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1899-L1953) `JobCard.validate_sequence_id`; [job_card.py L182–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L182-L185) `JobCard.validate`; [job_card.py L1470–1485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1470-L1485) `JobCard.get_current_operation_data`; [job_card.py L2680–2683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2680-L2683) `make_time_log`

**Tests cited** `TestJobCard.test_earlier_operation_cannot_be_undone_after_the_next_one`

---

<a id="e-mfg-wo-181"></a>

### E-MFG-WO-181 · Operation sequence with semi-finished goods

`validation` · trigger `called-by:JobCard.validate_sequence_id` · applies to Job Card · confidence high

For a Job Card that tracks semi finished goods, each operation with a lower sequence number must have manufactured output. Its manufactured quantity is the total over its submitted non corrective cards, converted to the current operation's units (see [E-MFG-WO-183](/kb/rules/e-mfg-wo-2/#e-mfg-wo-183)). A zero quantity is refused. A quantity below the current quantity of this operation (submitted cards' completed total plus this card's completed quantity) is also refused.

**Conditions**

- `track_semi_finished_goods` is on and the guards of [E-MFG-WO-180](/kb/rules/e-mfg-wo-2/#e-mfg-wo-180) are passed.

**Refused when**

- An earlier operation has no manufactured quantity: the user is told to submit its manufacturing entry before this operation.
- The current quantity exceeds the manufactured quantity of an earlier operation: the user is told both quantities and to submit the manufacturing entry of the earlier operation first.

**Evidence** [job_card.py L2106–2133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2106-L2133) `JobCard.validate_previous_operation_manufactured_qty`; [job_card.py L1906–1925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1906-L1925) `JobCard.validate_sequence_id`; [job_card.py L2025–2030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2025-L2030) `JobCard.get_previous_operations`

**Tests cited** `TestJobCard.test_semi_fg_sequence_needs_previous_operations_manufactured`

---

<a id="e-mfg-wo-182"></a>

### E-MFG-WO-182 · Manufactured quantity by operation

`calculation` · trigger `called-by:JobCard.get_previous_operations` · applies to Job Card · confidence high

To compare operations that track semi finished goods, the manufactured quantity (`manufactured_qty`) is summed per operation row over the submitted, non corrective Job Cards of the same Work Order, for the operation row ids asked for. An operation without such a card is absent and counts as zero.

**Evidence** [job_card.py L1955–1970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1955-L1970) `JobCard.get_manufactured_qty_per_operation`; [job_card.py L2025–2028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2025-L2028) `JobCard.get_previous_operations`

---

<a id="e-mfg-wo-183"></a>

### E-MFG-WO-183 · Previous operations

`data-model` · trigger `called-by:JobCard.validate_sequence_id, get_max_completable_qty and validate_input_from_previous_operations` · applies to Job Card · confidence high

The earlier operations of a Job Card are the submitted Work Order Operation rows of its Work Order with a lower sequence number, ordered by sequence number and then row position. When the card tracks semi finished goods, each row also gets the manufactured total of its job cards, and its completed and manufactured quantities are converted into the current operation's units. A row's operation quantity is its output quantity when nonzero, else the Work Order quantity. When that is nonzero and differs from the current operation quantity, each value is multiplied by the current operation quantity, divided by the row's operation quantity and rounded to the precision of `total_completed_qty`.

**Formula**

converted = round(value * current operation qty / row operation qty)

**Evidence** [job_card.py L2009–2032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2009-L2032) `JobCard.get_previous_operations`; [job_card.py L436–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L436-L445) `JobCard.convert_to_current_operation_qty`; [job_card.py L423–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L423-L434) `JobCard.get_work_order_qty_details`; [work_order.py L4097–4101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4097-L4101) `get_operation_qty`

---

<a id="e-mfg-wo-184"></a>

### E-MFG-WO-184 · Later operations block submit and cancel

`validation` · trigger `on_submit; on_cancel` · applies to Job Card · confidence high

On submit and on cancel of a Job Card, no operation with a higher sequence number may have used more than this operation would then provide. This operation's quantity is, for semi finished goods tracking, the sum over its submitted cards of the larger of manufactured and completed quantity, else the total completed quantity of its submitted non corrective cards; it is rounded to the precision of `total_completed_qty`. For each later Work Order operation the used quantity is its completed quantity, converted to this operation's units when semi finished goods are tracked, plus its process loss when they are not, rounded. A used quantity above this operation's quantity is refused. Corrective cards and cards without Work Order, sequence number or operation row id are not checked.

**Conditions**

- The card is not corrective and has `work_order`, `sequence_id` and `operation_id`.

**Refused when**

- A later operation has completed or lost more than this operation would have: the user is told both quantities and to cancel the later operation's job cards first.

**Edge cases**

- At submit this card already counts as submitted; at cancel it no longer counts.

**Evidence** [job_card.py L1972–2007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1972-L2007) `JobCard.validate_later_operations`; [job_card.py L1458–1468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1458-L1468) `JobCard.get_submitted_operation_job_cards`; [job_card.py L2649–2654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2649-L2654) `get_semi_fg_completed_qty`; [job_card.py L1109–1115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1109-L1115) `JobCard.on_submit`; [job_card.py L1117–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1117-L1121) `JobCard.on_cancel`

**Tests cited** `TestJobCard.test_earlier_operation_cannot_be_undone_after_the_next_one`

---

<a id="e-mfg-wo-185"></a>

### E-MFG-WO-185 · Operation quantity including this card

`calculation` · trigger `called-by:JobCard.get_max_completable_qty (semi finished goods tracking)` · applies to Job Card · confidence high

The completed quantity of an operation including the current card is the total completed quantity of the submitted, non corrective Job Cards of the same Work Order and operation row plus this card's total completed quantity, rounded to the precision of `total_completed_qty`.

**Evidence** [job_card.py L2034–2042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2034-L2042) `JobCard.get_current_operation_completed_qty`; [job_card.py L1470–1485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1470-L1485) `JobCard.get_current_operation_data`; [job_card.py L2055–2059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2055-L2059) `JobCard.get_max_completable_qty`

---

<a id="e-mfg-wo-186"></a>

### E-MFG-WO-186 · Maximum completable quantity

`calculation` · trigger `onload of a draft card` · applies to Job Card · confidence high

When a draft Job Card is opened, the system computes how much more it may complete given the operations before it. There is no limit for corrective cards, cards without Work Order or sequence number, or cards with no earlier operation. Otherwise the smallest completed quantity of the earlier operations (when semi finished goods are tracked, their manufactured quantity, after it has been converted into the units of the current operation as described in [E-MFG-WO-183](/kb/rules/e-mfg-wo-2/#e-mfg-wo-183), so that operations with different output quantities are compared in the same unit) is taken, less what this operation has used, rounded to the precision of `total_completed_qty`. With tracking, used is the submitted completed total plus this card's completed quantity; without it, used also includes the submitted cards' process loss. The completion dialog proposes no more than this value, floored at zero.

**Edge cases**

- The result can be negative; the form floors it at zero.
- This card's own process loss is not subtracted.

**Formula**

without tracking: max = min(previous completed_qty) - (submitted completed + submitted loss + this total_completed_qty)

**Evidence** [job_card.py L2044–2060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2044-L2060) `JobCard.get_max_completable_qty`; [job_card.py L2062–2065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2062-L2065) `JobCard.get_operation_input_qty`; [job_card.py L163–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L163-L164) `JobCard.onload`; [job_card.js L1157–1164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L1157-L1164) `<module>`

**Tests cited** `TestJobCard.test_max_completable_qty_excludes_process_loss_of_operation`, `TestJobCard.test_completion_qty_capped_by_previous_operation`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-mfg-wo-187"></a>

### E-MFG-WO-187 · Input limited by previous operation

`validation` · trigger `validate of a submitted card (at submit and update after submit)` · applies to Job Card · confidence high

For a sequenced Job Card that is not corrective and does not track semi finished goods, the quantity it takes in cannot exceed what the slowest earlier operation completed. The input is the submitted cards' completed quantity and process loss for this operation plus this card's completed quantity and process loss, rounded to the precision of `total_completed_qty`; the excess is the input less the smallest earlier completed quantity. Nothing happens when the excess is zero or less. When that earlier operation is Completed and the excess is at most this card's process loss, the excess is deducted from both the card's process loss and its For Quantity, each rounded to its own precision. Otherwise the card is refused.

**Conditions**

- `docstatus` is 1.
- `sequence_id` is set, the card is not corrective and `track_semi_finished_goods` is off.
- At least one earlier operation exists.

**Refused when**

- Completed quantity plus process loss exceeds the earlier operation's completed quantity and cannot be absorbed by the loss: the user is told the input, the earlier operation's quantity and to reduce For Quantity to the current For Quantity less the input plus that earlier quantity.

**Edge cases**

- When the earlier operation is still in progress, loss is never trimmed and the card is refused.

**Formula**

excess = round(submitted completed + submitted loss + total_completed_qty + process_loss_qty) - min(previous completed_qty)

**Evidence** [job_card.py L2067–2104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2067-L2104) `JobCard.validate_input_from_previous_operations`; [job_card.py L2062–2065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2062-L2065) `JobCard.get_operation_input_qty`; [job_card.py L197–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L197-L198) `JobCard.validate`

**Tests cited** `TestJobCard.test_job_card_input_limited_to_previous_operation_output`

---

<a id="e-mfg-wo-188"></a>

### E-MFG-WO-188 · No changes after work order closes

`validation` · trigger `validate; onload` · applies to Job Card · confidence high

A Job Card cannot be saved while its Work Order status is Closed or Stopped; because every timer, pause, completion and submit action saves the card, they are refused as well. The same test is passed to the form when the card is loaded, which then disables saving. A card without a Work Order is never treated as closed.

**Refused when**

- The Work Order is Closed or Stopped: the user is told the job card cannot be changed because the work order is closed.

**Evidence** [job_card.py L46–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L46-L46) `<module>`; [job_card.py L2135–2137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2135-L2137) `JobCard.validate_work_order`; [job_card.py L2146–2153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2146-L2153) `JobCard.is_work_order_closed`; [job_card.py L159–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L159-L159) `JobCard.onload`; [job_card.py L194–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L194-L194) `JobCard.validate`

**Tests cited** `TestJobCard.test_no_timer_action_when_work_order_closed_or_stopped`

---

<a id="e-mfg-wo-189"></a>

### E-MFG-WO-189 · Employee list from time logs

`defaulting` · trigger `validate` · applies to Job Card · confidence high

On every validation the employee list of the Job Card (`employee`) is emptied and rebuilt from its time logs, one entry per distinct employee in first appearance order, each with completed quantity 0. Time logs without an employee contribute one entry with no employee.

**Evidence** [job_card.py L2139–2144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2139-L2144) `JobCard.set_employees`; [job_card.py L195–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L195-L195) `JobCard.validate`

---

<a id="e-mfg-wo-190"></a>

### E-MFG-WO-190 · Setting a workstation status

`posting` · trigger `called-by:none found` · applies to Job Card, Workstation · confidence medium

A helper writes a given status directly to the card's workstation and does nothing when the card has no workstation. No caller of this helper was found in the applications searched; the workstation status that is actually maintained comes from [E-MFG-WO-191](/kb/rules/e-mfg-wo-2/#e-mfg-wo-191).

**Open questions**

- No caller was found; it may be kept for external code.

**Evidence** [job_card.py L2155–2159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2155-L2159) `JobCard.update_status_in_workstation`

---

<a id="e-mfg-wo-191"></a>

### E-MFG-WO-191 · Workstation status from its cards

`state` · trigger `called-by:JobCard.set_status (every status recomputation of a card with a workstation)` · applies to Job Card, Workstation · confidence high

The workstation status is recomputed from the draft Job Cards of that workstation whose status is not Completed. The statuses of the other cards are read from the database and the current card contributes its new in-memory status when it is a draft. The result is Production if any is Work In Progress, else Idle if any is On Hold, else Off. It is written directly, with a change notification, only when it differs from the current value.

**Edge cases**

- A manually set workstation status such as Problem, Maintenance or Setup is overwritten by this computation, because only Production, Idle or Off can result.
- A submitted or cancelled current card does not count.

**Evidence** [job_card.py L2226–2245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2226-L2245) `JobCard.update_workstation_status`; [job_card.py L1798–1799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1798-L1799) `JobCard.set_status`; [workstation.py L525–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L525-L533) `get_color_map`

**Tests cited** `TestJobCard.test_workstation_status_after_material_transfer_and_start`

---

<a id="e-mfg-wo-192"></a>

### E-MFG-WO-192 · Writing timer actions

`posting` · trigger `called-by:JobCard.pause_job, resume_job, start_timer and validate_complete_job_card_qty` · applies to Job Card · confidence high

All timer actions write time logs through one routine. When no employee is passed and an end time is given, every log that has a start and no end is closed at that time and its duration in minutes is computed. If a completed quantity is supplied (zero included), it and the process loss, rounded to the row precision (0 when absent), are written on each of those logs. Each such row is written directly. In all other cases the per employee routine runs ([E-MFG-WO-193](/kb/rules/e-mfg-wo-2/#e-mfg-wo-193)). Then the card totals are recomputed from the logs, written directly when the card is already submitted, and the card is saved, which runs all its validations.

**Edge cases**

- The sub operation chosen by the user is not recorded by the no employee path.

**Porting notes**

- Rows are written one by one before the card save; a refused save must roll all of them back.

**Evidence** [job_card.py L2161–2177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2161-L2177) `JobCard.add_time_logs`; [job_card.py L522–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L522-L538) `JobCard.validate_time_logs`

---

<a id="e-mfg-wo-193"></a>

### E-MFG-WO-193 · Per employee log opening and closing

`posting` · trigger `called-by:JobCard.add_time_logs` · applies to Job Card · confidence high

With neither a start nor an end time but a completed quantity, only the last log's quantity is replaced, the status is stored and nothing else happens here. Otherwise the employee list defaults to one blank employee, and the latest log without an end is remembered before anything is closed. With only a start time, one new log per employee is appended and the card status is written as Work In Progress; a supplied quantity (`qty`) is put on the new log. Otherwise each listed employee's logs without an end are closed at the end time with their duration and the chosen sub operation, and only the remembered latest open log receives the completed quantity and process loss. The status is recomputed after each employee and stored only in the closing case.

**Edge cases**

- If the remembered latest open log belongs to an employee who is not listed, the cycle quantity is written to no log.
- Open logs of employees who are not listed stay open.

**Evidence** [job_card.py L2179–2217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2179-L2217) `JobCard.add_time_logs_for_employess`

**Tests cited** `TestJobCard.test_cycle_qty_goes_on_open_time_log_with_backdated_log_after_it`, `TestJobCard.test_complete_job_card_without_end_time_with_two_operators`

---

<a id="e-mfg-wo-194"></a>

### E-MFG-WO-194 · Updating the latest log quantity

`posting` · trigger `called-by:JobCard.add_time_logs_for_employess` · applies to Job Card, Job Card Time Log · confidence high

When a quantity is booked without any start or end time, the completed quantity (`completed_qty`) of the last time log in row order is overwritten and written directly. The log's process loss and times are not changed. Without time logs nothing is written.

**Evidence** [job_card.py L2219–2224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2219-L2224) `JobCard.update_latest_time_log_qty`; [job_card.py L2180–2183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2180-L2183) `JobCard.add_time_logs_for_employess`

**Tests cited** `TestJobCard.test_completion_overwrites_existing_completed_qty_with_zero`

---

<a id="e-mfg-wo-195"></a>

### E-MFG-WO-195 · Starting a timer

`state` · trigger `whitelisted` · applies to Job Card · confidence high

Needs write permission, a draft, transferred materials and a card that is not paused. A single employee name is turned into a list. A second open log for the same employee is refused, then logs open at the given start (default now). A card that makes no finished good, is not corrective and has components is refused while its transferred quantity is below `for_quantity` or a row is short of transferred material; cards tracking semi-finished goods that skip transfer are exempt. The order list reaches this method through `update_job_card`, which permits only the four job actions.

**Refused when**

- The card is paused.
- An employee to be started already has an open time log (or, with no employee given, any log is open).
- Materials have not been moved to the card.

**Evidence** [job_card.py L2247–2265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2247-L2265) `JobCard.start_timer`; [workstation.py L536–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L536-L552) `<module>`; [job_card.py L2267–2282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2267-L2282) `JobCard.validate_not_already_started`; [job_card.py L1187–1197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1187-L1197) `JobCard.validate_transfer_qty`

---

<a id="e-mfg-wo-196"></a>

### E-MFG-WO-196 · Starting a job is refused while a matching time log is still open

`validation` · trigger `called-by:JobCard.start_timer` · applies to Job Card · confidence high

Before the timer is started, the system collects the employees of every time log that has a From Time (`from_time`) but no To Time (`to_time`). When employees are named in the start request, the start is refused only if one of them already has such an open log, so other employees may still join a running job. When no employee is named, any open log refuses the start.

**Conditions**

- The caller is the start action of the job card; a single employee passed as text is first turned into a list of one

**Refused when**

- The job card already has a running time log for one of the requested employees, or for anyone when no employee was requested; the message names the job card and the employees, using a generic word for an operator when the open log has no employee

**Edge cases**

- An open log without an employee does not block a request that names employees.

**Evidence** [job_card.py L2267–2282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2267-L2282) `JobCard.validate_not_already_started`; [job_card.py L2260–2265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2260-L2265) `JobCard.start_timer`

**Tests cited** `TestJobCard.test_repeated_start_is_refused`

---

<a id="e-mfg-wo-197"></a>

### E-MFG-WO-197 · Completing a job card: order of checks

`permission` · trigger `api:JobCard.complete_job_card` · applies to Job Card · confidence high

The completion action requires write permission on the Job Card. It then refuses cancelled or submitted cards, applies the raw material transfer check, refuses completion of a sub operation card that has an end time but no running time log, raises the card's For Quantity for the new cycle, and finally validates and books the quantities. The transfer check refuses a card without finished good that is not corrective, has component rows and either has Transferred Qty below For Quantity or short material ([E-MFG-WO-165](/kb/rules/e-mfg-wo-2/#e-mfg-wo-165)); cards that track semi finished goods and skip transfer are exempt. Each step runs only if the earlier ones did not refuse.

**Conditions**

- The workstation screen reaches this method through a generic update method that only allows a fixed list of job card actions and checks write permission.

**Steps**

1. Check write permission.
2. Check the document status.
3. Check the raw material transfer.
4. Check for a running time log when sub operations exist.
5. Set the For Quantity of the cycle.
6. Validate and book the quantities.

**Refused when**

- Raw materials that must be moved first have not been moved: the user is told to move them and which rows are still short (see [E-MFG-WO-146](/kb/rules/e-mfg-wo-2/#e-mfg-wo-146)).

**Porting notes**

- The method is a remotely callable document method, so its arguments arrive as untyped request values. The generic workstation update method converts a text `qty` to a number before calling it.

**Evidence** [job_card.py L2285–2298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2285-L2298) `JobCard.complete_job_card`; [job_card.py L1187–1197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1187-L1197) `JobCard.validate_transfer_qty`; [workstation.py L546–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L546-L567) `update_job_card`

---

<a id="e-mfg-wo-198"></a>

### E-MFG-WO-198 · A cancelled or submitted job card cannot be processed

`validation` · trigger `called-by:JobCard.start_timer, pause_job, resume_job, complete_job_card and make_time_log` · applies to Job Card · confidence high

Timer, manual time log and completion actions are allowed only on a draft Job Card. A card with document status 2 (cancelled) is refused, and a card with document status 1 (submitted) is refused with its own message.

**Refused when**

- The job card is cancelled: the user is told a cancelled job card cannot be processed
- The job card is submitted: the user is told a submitted job card cannot be processed

**Evidence** [job_card.py L2339–2344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2339-L2344) `JobCard.validate_docstatus`; [job_card.py L2680–2683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2680-L2683) `make_time_log`

**Tests cited** `TestJobCard.test_make_time_log_refuses_submitted_job_card`

---

<a id="e-mfg-wo-199"></a>

### E-MFG-WO-199 · Cycle For Quantity is added on top of the quantity already processed

`calculation` · trigger `called-by:JobCard.complete_job_card` · applies to Job Card · confidence high

The Qty to Manufacture entered in the completion dialog covers only the current cycle. If it is zero or missing, the card's For Quantity is left unchanged. Otherwise the new For Quantity is the quantity already processed plus the entered quantity, rounded to the field's precision. The processed quantity is the card's total completed quantity plus its process loss; when a sub operation is chosen it is that sub operation's completed quantity plus its process loss instead.

**Conditions**

- A nonzero cycle quantity was supplied.

**Edge cases**

- When the chosen sub operation has processed less than the furthest sub operation, the For Quantity is not changed, because a lagging sub operation only works on quantity the card already took in.
- A sub operation name that matches no row of the card is treated as if no sub operation was chosen.
- The new value is persisted by the later save of the same request; a changed For Quantity then rebuilds the component rows ([E-MFG-WO-135](/kb/rules/e-mfg-wo-2/#e-mfg-wo-135)) and is checked against the operation limit on update.

**Formula**

new for_quantity = round(processed + cycle for_quantity); processed = total_completed_qty + process_loss_qty, or the chosen sub operation's completed_qty + process_loss_qty

**Evidence** [job_card.py L2300–2313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2300-L2313) `JobCard.set_for_quantity`; [job_card.py L2315–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2315-L2316) `JobCard.get_sub_operation_processed_qty`; [job_card.py L2333–2337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2333-L2337) `JobCard.get_cycle_sub_operation`; [job_card.py L1004–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1004-L1015) `JobCard.reset_required_items`

**Tests cited** `TestJobCard.test_completion_qty_keeps_for_quantity_across_cycles`, `TestJobCard.test_loss_of_lagging_sub_operation_does_not_grow_job_card_qty`, `TestJobCard.test_partial_sub_operation_cycles_keep_job_card_qty`

---

<a id="e-mfg-wo-200"></a>

### E-MFG-WO-200 · Refusals on negative or excessive completion quantities

`validation` · trigger `called-by:JobCard.complete_job_card` · applies to Job Card · confidence high

Before booking a completion, the system refuses a negative completed quantity (`qty`), a negative pending quantity, a negative process loss quantity, and a pending quantity larger than the card's For Quantity. The For Quantity compared here is the one already raised for the current cycle. Missing values count as zero.

**Refused when**

- The completed quantity is below zero
- The pending quantity is below zero
- The process loss quantity is below zero
- The pending quantity is greater than the job card's For Quantity

**Edge cases**

- The comparison of pending quantity with For Quantity is not rounded.

**Evidence** [job_card.py L2346–2359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2346-L2359) `JobCard.validate_complete_job_card_qty`; [job_card.py L2296–2298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2296-L2298) `JobCard.complete_job_card`

**Tests cited** `TestJobCard.test_complete_job_card_qty_guards`

---

<a id="e-mfg-wo-201"></a>

### E-MFG-WO-201 · Completed, pending and loss quantities must add up to the cycle quantity

`validation` · trigger `called-by:JobCard.validate_complete_job_card_qty` · applies to Job Card · confidence high

When a cycle For Quantity is supplied, the completed, pending and process loss quantities are each rounded to the precision of `total_completed_qty`, added, and compared with the rounded cycle quantity. A difference is allowed only as overproduction: the card does not track semi finished goods, the cycle pending quantity is zero, the card's earlier process loss plus the cycle loss is zero, and the processed quantity plus the sum is above the processed quantity plus the cycle quantity but no more than that figure raised by the overproduction percentage (rounded). The processed quantity is that of the chosen sub operation, else the card's total completed quantity plus process loss. Without a cycle For Quantity the check is skipped.

**Conditions**

- A nonzero cycle For Quantity was supplied

**Settings**

- Manufacturing Settings `overproduction_percentage_for_work_order`: how far above the cycle total the completion may go.

**Refused when**

- The three quantities do not add up to the cycle quantity and the excess is not an allowed overproduction: the user is told all four quantities with the stock unit and, when an overproduction percentage is set and semi finished goods are not tracked, the largest completed quantity allowed.

**Edge cases**

- A shortfall (sum below the cycle quantity) is always refused.
- The workstation screen's completion action sends no cycle For Quantity, so this check does not apply to it.

**Formula**

allowed when round(for) &lt; round(sum) &lt;= round(for * (1 + percentage / 100)), with processed added to both

**Evidence** [job_card.py L2391–2422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2391-L2422) `JobCard.validate_completion_qty_split`; [job_card.py L2424–2428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2424-L2428) `JobCard.get_processed_qty`; [job_card.py L398–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L398-L408) `JobCard.is_within_overproduction`; [job_card.py L395–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L395-L396) `JobCard.get_qty_with_overproduction`; [job_card.py L390–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L390-L393) `JobCard.overproduction_percentage`; [job_card.py L1261–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1261-L1273) `JobCard.get_overproduction_hint`; [workstation.js L306–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L306-L310) `<module>`

**Tests cited** `TestJobCard.test_completion_qty_split_must_add_up`, `TestJobCard.test_completion_within_overproduction_keeps_qty_to_manufacture`, `TestJobCard.test_overproduction_is_blocked_with_pending_qty`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-203"></a>

### E-MFG-WO-203 · Booking the cycle: accumulate loss and recompute pending quantity

`calculation` · trigger `called-by:JobCard.validate_complete_job_card_qty` · applies to Job Card · confidence high

After the checks pass, the cycle's process loss is added to the card's Process Loss Qty (`process_loss_qty`) and the Pending Qty is replaced, not added to. Without a chosen sub operation the pending quantity is the value entered for this cycle, zero when blank. With one, the entered pending quantity is ignored: each sub operation's completed quantity is taken, the cycle's completed quantity is added to the chosen one, and pending is For Quantity less the smallest of these less the card's process loss, rounded to the precision of `pending_qty` and never below zero.

**Edge cases**

- The workstation screen sends no pending or loss value, so its completion without a sub operation sets the pending quantity to zero.
- Sub operation process loss is not counted in the smallest sub operation quantity.
- A later validation of the card may recompute the process loss quantity (see the rule on recomputing process loss before save).

**Formula**

pending_qty = max(round(for_quantity - min(completed per sub operation, chosen one plus cycle qty) - process_loss_qty), 0)

**Evidence** [job_card.py L2361–2362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2361-L2362) `JobCard.validate_complete_job_card_qty`; [job_card.py L2318–2331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2318-L2331) `JobCard.get_pending_qty_after_cycle`; [job_card.py L2333–2337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2333-L2337) `JobCard.get_cycle_sub_operation`; [workstation.js L306–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L306-L310) `<module>`

**Tests cited** `TestJobCard.test_completion_keeps_process_loss_across_cycles`, `TestJobCard.test_partial_sub_operation_cycles_keep_job_card_qty`

---

<a id="e-mfg-wo-204"></a>

### E-MFG-WO-204 · Booking the cycle quantity on time logs

`state` · trigger `called-by:JobCard.validate_complete_job_card_qty` · applies to Job Card · confidence medium

If an End Time is supplied and the card has an open time log, the logs are closed at that time with the cycle's completed quantity, process loss and sub operation, for the card's assigned employees. Otherwise no log is closed: the latest time log receives a completed quantity and the card is saved; the cycle's process loss is not written to any log. When an End Time was supplied and logs exist, the written quantity is the latest log's existing quantity plus the cycle quantity, rounded to that field's precision; otherwise it is the entered quantity, replacing the old one.

**Edge cases**

- With several open logs closed at once, only the latest open log receives the cycle quantity ([E-MFG-WO-193](/kb/rules/e-mfg-wo-2/#e-mfg-wo-193)).
- If the card has no employees assigned, all open logs are closed, each receives the same completed quantity and process loss, and the sub operation is not recorded.
- The code also refreshes the Work Order if the card is already submitted, but submitted cards are refused earlier.
- Without an End Time an open log stays open even though the latest log receives the quantity.

**Open questions**

- The behaviour when neither a completed quantity nor an End Time is supplied was not established; the client dialog always sends a completed quantity.

**Evidence** [job_card.py L2364–2378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2364-L2378) `JobCard.validate_complete_job_card_qty`; [job_card.py L2442–2448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2442-L2448) `JobCard.get_completion_qty`; [job_card.py L2451–2452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2451-L2452) `JobCard.has_open_time_log`; [job_card.py L2161–2177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2161-L2177) `JobCard.add_time_logs`; [job_card.py L2179–2217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2179-L2217) `JobCard.add_time_logs_for_employess`; [job_card.py L2219–2224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2219-L2224) `JobCard.update_latest_time_log_qty`

**Tests cited** `TestJobCard.test_completion_with_end_time_and_no_open_time_log`, `TestJobCard.test_second_completion_with_end_time_keeps_earlier_cycle_qty`, `TestJobCard.test_cycle_qty_goes_on_latest_time_log_when_operators_change`

---

<a id="e-mfg-wo-205"></a>

### E-MFG-WO-205 · Optional immediate submission and Manufacture entry after completion

`automation` · trigger `called-by:JobCard.validate_complete_job_card_qty` · applies to Job Card · confidence high

When the completion request asks for automatic submission (`auto_submit`), the Job Card is submitted right after the quantities are booked. If the card has no finished good, nothing more happens. If it has one, the semi finished goods Manufacture entry is created and submitted in the same request and the user is told the job card was completed.

**Porting notes**

- Submission of the card and creation of the Stock Entry belong to one request and should succeed or fail together.
- The workstation screen's completion action always asks for automatic submission.

**Evidence** [job_card.py L2380–2389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2380-L2389) `JobCard.validate_complete_job_card_qty`; [workstation.js L306–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L306-L310) `<module>`

---

<a id="e-mfg-wo-206"></a>

### E-MFG-WO-206 · A sub operation card needs a running time log to be completed with an End Time

`validation` · trigger `called-by:JobCard.complete_job_card` · applies to Job Card · confidence high

When an End Time is supplied and the Job Card has sub operations, at least one time log must have a From Time and no To Time. Otherwise completion is refused, because the quantity would land on the latest log, which may belong to another sub operation. Without an End Time or without sub operations the check is skipped.

**Refused when**

- The card has sub operations, an End Time is given and no time log is running; the user is told to start the job or add a time log with a From Time first

**Evidence** [job_card.py L2430–2440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2430-L2440) `JobCard.validate_sub_operation_has_open_time_log`; [job_card.py L2295–2298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2295-L2298) `JobCard.complete_job_card`

**Tests cited** `TestJobCard.test_sub_operation_completion_with_end_time_needs_open_time_log`

---

<a id="e-mfg-wo-207"></a>

### E-MFG-WO-207 · Manufacture entry for a semi finished good: guards and quantities

`integration` · trigger `api:JobCard.make_stock_entry_for_semi_fg_item (the Record Output button, or completion with automatic submission)` · applies to Job Card, Stock Entry · confidence high

Creating the Manufacture Stock Entry of a Job Card needs write permission on the card, create permission on Stock Entry, and a submitted card. The finished quantity of the entry is the card's quantity to produce (For Quantity less Pending Qty, rounded to the precision of `total_completed_qty`), less the Manufactured Qty, less the process loss already recorded by submitted Manufacture entries of this card. The entry's process loss is the card's process loss less that recorded loss, never below zero.

**Conditions**

- The caller has write permission on the card and create permission on Stock Entry.
- The card is submitted.
- The form offers the button only for a submitted card that tracks semi finished goods, is not subcontracted, skips material transfer or has transferred quantity above zero, and whose manufactured quantity plus process loss is below For Quantity less Pending Qty; the server does not check these.

**Refused when**

- The job card is not submitted; the user is told to submit it before making its Manufacture entry

**Edge cases**

- This method does not itself refuse a zero or negative finished quantity; limits are left to the Stock Entry's own validation.
- The recorded loss is the sum of `process_loss_qty` over submitted Manufacture entries of the card, 0 when there are none.
- The finished quantity is not rounded again after the two subtractions.

**Porting notes**

- The entry takes the card's skip transfer and backflush flags, work order, finished good, company, work in progress warehouse, target warehouse, semi finished good BOM and the Work Order's project.

**Formula**

finished qty = round(for_quantity - pending_qty) - manufactured_qty - recorded loss; entry loss = max(process_loss_qty - recorded loss, 0)

**Evidence** [job_card.py L2463–2488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2463-L2488) `JobCard.make_stock_entry_for_semi_fg_item`; [job_card.py L2657–2663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2657-L2663) `validate_job_card_submitted_for_manufacture`; [job_card.py L1801–1803](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1801-L1803) `JobCard.get_qty_to_produce`; [job_card.py L2454–2461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2454-L2461) `JobCard.get_consumed_process_loss`; [job_card.js L101–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L101-L119) `<module>`

**Tests cited** `TestJobCard.test_manufacture_entry_needs_a_submitted_job_card`

---

<a id="e-mfg-wo-208"></a>

### E-MFG-WO-208 · Raw material rows of a job card Manufacture entry

`calculation` · trigger `called-by:JobCard.make_stock_entry_for_semi_fg_item` · applies to Job Card, Stock Entry · confidence high

The entry header uses the semi finished good BOM when one is set. The raw materials are the card's item rows merged by item code: required quantities are added, but transferred and consumed quantities are those of the first row read. Each is taken from the work in progress warehouse, except that a card which skips material transfer and does not backflush from that warehouse uses the source warehouse on its own item row. The consumption basis is the BOM's `backflush_based_on`, else the Manufacturing Settings value. When the basis is not BOM and transfer is not skipped, the quantity is transferred less consumed and a negative result is refused; otherwise it is the required quantity times the entry's share of the card's For Quantity (at most 1), capped at required less consumed, and materials with nothing left are omitted.

**Settings**

- Manufacturing Settings `backflush_raw_materials_based_on`, overridden by the BOM's `backflush_based_on`

**Refused when**

- The consumed quantity of a material already exceeds the transferred quantity

**Edge cases**

- A card with a zero For Quantity uses a share of 1.
- When the basis is not BOM, serial numbers and batches are picked from what was transferred; when transfer is skipped, output of the previous operation is pulled in.
- A zero transferred less consumed quantity is not removed by this routine.

**Formula**

share = min(entry for_quantity / card for_quantity, 1); qty = min(required * share, max(required - consumed, 0)) or transferred - consumed

**Evidence** [stock_entry_type.py L87–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L87-L106) `ManufactureEntry.make_stock_entry`; [stock_entry_type.py L108–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L108-L119) `ManufactureEntry.prepare_source_warehouse`; [stock_entry_type.py L121–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L121-L169) `ManufactureEntry.add_raw_materials`; [stock_entry_type.py L171–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L171-L179) `ManufactureEntry.get_production_share`; [stock_entry_type.py L306–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L306-L332) `ManufactureEntry.get_items_from_job_card`; [job_card.py L2472–2490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2472-L2490) `JobCard.make_stock_entry_for_semi_fg_item`

---

<a id="e-mfg-wo-209"></a>

### E-MFG-WO-209 · Costs, secondary items and saving of the job card Manufacture entry

`integration` · trigger `called-by:JobCard.make_stock_entry_for_semi_fg_item` · applies to Job Card, Stock Entry · confidence high

Mandatory field checks are relaxed on the new entry. The Work Order's operating cost is recalculated in memory, and the entry's additional costs are rebuilt from the non stock items and the operations for this Job Card. Secondary items recorded on the card are added, and any secondary or valued row without a target warehouse gets the card's target warehouse. The entry is submitted when `auto_submit` is set and otherwise saved as a draft, the user is shown its link, and its data is returned.

**Steps**

1. Build the entry.
2. Recalculate the Work Order operating cost.
3. Rebuild additional costs against the Company's default operating cost account.
4. Add the job card's secondary items.
5. Fill missing target warehouses.
6. Submit or save.

**Porting notes**

- The recalculated Work Order cost is used for this entry only; the Work Order is not saved here.

**Evidence** [job_card.py L2490–2512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2490-L2512) `JobCard.make_stock_entry_for_semi_fg_item`; [bom.py L2036–2045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2036-L2045) `add_additional_cost`; [stock_entry.py L5062–5069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5062-L5069) `StockEntry.set_secondary_items_from_job_card`

**Tests cited** `TestJobCard.test_semi_fg_entry_adds_operating_cost_without_workstation_costs`, `TestJobCard.test_job_card_secondary_items_with_process_loss`

---

<a id="e-mfg-wo-210"></a>

### E-MFG-WO-210 · A Manufacture entry may only be booked for a submitted job card

`validation` · trigger `called-by:JobCard.make_stock_entry_for_semi_fg_item` · applies to Job Card, Stock Entry · confidence high

A Manufacture entry is created from a Job Card only when the card is submitted (document status 1); this applies to every card using that action. When a Manufacture entry naming a job card is itself submitted, the same requirement is checked again, but there corrective and subcontracted job cards are exempt, as is an update after submission.

**Refused when**

- The job card is a draft or cancelled; the user is told to submit that job card before making its Manufacture entry

**Edge cases**

- A draft Manufacture entry saved by hand is not checked for the card state until it is submitted.

**Evidence** [job_card.py L2657–2663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2657-L2663) `validate_job_card_submitted_for_manufacture`; [job_card.py L2465–2467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2465-L2467) `JobCard.make_stock_entry_for_semi_fg_item`; [stock_entry.py L4777–4792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4777-L4792) `StockEntry.validate_job_card_pending_production`

**Tests cited** `TestJobCard.test_manufacture_entry_needs_a_submitted_job_card`

---

<a id="e-mfg-wo-212"></a>

### E-MFG-WO-212 · Subcontracting purchase order from a job card

`integration` · trigger `api:erpnext.manufacturing.doctype.job_card.job_card.make_subcontracting_po` · applies to Job Card, Purchase Order · confidence high

A draft subcontracted Purchase Order is mapped from a Job Card. The finished good quantity still to order is For Quantity less Manufactured Qty less the quantity still to be received on the card's open purchase orders, rounded to the precision of `fg_item_qty`. The supplier warehouse is the card's work in progress warehouse. One line is added for the service item of the finished good's active Subcontracting BOM, linked to the card, its semi finished good BOM and its target warehouse.

**Conditions**

- The client offers the action only for a submitted subcontracted card whose For Quantity exceeds its Manufactured Qty; the server method itself does not check the document status

**Refused when**

- The quantity still to order is zero or negative: the user is told that purchase orders already cover the whole quantity of the job card

**Edge cases**

- A zero or missing service item quantity or finished good quantity on the Subcontracting BOM counts as 1; a missing conversion factor counts as 1.
- Both the unit and the stock unit of the order line are the service item unit of the Subcontracting BOM, and no supplier is filled in.
- The server method does not check the card status or that the card is subcontracted.

**Open questions**

- What happens when no active Subcontracting BOM exists for the finished good was not established; the lookup then returns an empty record.

**Formula**

fg_item_qty = round(for_quantity - manufactured_qty - qty to receive); service qty = fg_item_qty * service_item_qty / finished_good_qty

**Evidence** [job_card.py L2533–2562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2533-L2562) `make_subcontracting_po.set_missing_values`; [job_card.py L2564–2574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2564-L2574) `make_subcontracting_po`; [subcontracting_bom.py L214–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L214-L230) `get_subcontracting_boms_for_finished_goods`; [job_card.js L637–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L637-L641) `<module>`

**Tests cited** `TestWorkOrder.test_subcontracting_po_from_job_card_leaves_out_ordered_qty`, `TestWorkOrder.test_subcontracting_po_from_job_card_for_rejected_qty`

---

<a id="e-mfg-wo-213"></a>

### E-MFG-WO-213 · Quantity still to be received on subcontracting orders of a job card

`calculation` · trigger `called-by:make_subcontracting_po` · applies to Job Card, Purchase Order, Subcontracting Order · confidence high

The system takes all Purchase Order Item rows linked to the Job Card on orders that are draft or submitted and not Closed. For each row, the settled quantity is summed over submitted subcontracting order lines made from it: the ordered quantity when that subcontracting order is Closed, otherwise the received quantity. The quantity still to receive is the sum over rows of the finished good quantity less the settled quantity, with each row floored at zero.

**Edge cases**

- With no matching purchase order rows the result is zero.
- Draft purchase orders count, so a second order cannot be raised for quantity already on a draft.
- A closed subcontracting order counts its whole ordered quantity as settled, so what it did not deliver is no longer awaited and can be ordered again.

**Formula**

sum over purchase order rows of max(fg_item_qty - settled, 0)

**Evidence** [job_card.py L2577–2606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2577-L2606) `get_qty_to_receive`

**Tests cited** `TestWorkOrder.test_subcontracting_po_from_job_card_after_closing_po_short`, `TestWorkOrder.test_subcontracting_po_from_job_card_after_closing_sco_short`

---

<a id="e-mfg-wo-214"></a>

### E-MFG-WO-214 · Overlapping time logs of the same job card are merged for capacity checks

`calculation` · trigger `called-by:JobCard.get_overlap_for` · applies to Job Card · confidence high

Before counting how many workstation slots are taken, time logs are merged per job card. Logs without a card name are kept as they are. For each named card the logs are sorted by From Time, and a log that starts strictly before the previous merged log of the same card ends extends that log to the later To Time. Logs that only touch stay separate.

**Porting notes**

- The caller is the capacity overlap check of the job card, used when the workstation capacity is above 1 (see [E-MFG-WO-123](/kb/rules/e-mfg-wo-2/#e-mfg-wo-123), which covers the lane counting).

**Evidence** [job_card.py L2609–2618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2609-L2618) `merge_time_logs_per_job_card`; [job_card.py L663–671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L663-L671) `JobCard.has_overlap`

**Tests cited** `TestJobCard.test_two_operators_on_one_card_take_one_workstation_slot`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-215"></a>

### E-MFG-WO-215 · Workstation minutes of a set of time logs count parallel work once

`calculation` · trigger `called-by:JobCard.validate_time_logs, JobCard.set_time_for_child_table and the cost of poor quality report` · applies to Job Card · confidence high

Time spent on a workstation is the length of the union of the time log intervals, not the sum per operator. A log with a From Time and either a To Time or nonzero minutes becomes an interval; a missing To Time is replaced by From Time plus those minutes. Any other log contributes its minutes directly. Intervals that overlap or touch are merged, and the lengths of the merged intervals are added.

**Steps**

1. Turn each log into an interval or a loose number of minutes.
2. Sort the intervals by start.
3. Merge intervals whose start is not after the current end.
4. Add the merged lengths in minutes to the loose minutes.

**Edge cases**

- A running log with no minutes contributes nothing.

**Porting notes**

- The same function also feeds the cost of poor quality report.
- Callers round the result to the precision of the total time field.

**Evidence** [job_card.py L2621–2646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2621-L2646) `get_workstation_minutes`; [job_card.py L2861–2862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2861-L2862) `time_diff_in_minutes`; [job_card.py L1306–1309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1306-L1309) `JobCard.set_time_for_child_table`; [job_card.py L532–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L532-L534) `JobCard.validate_time_logs`

**Tests cited** `TestJobCard.test_two_operators_on_one_job_charge_the_workstation_once`

---

<a id="e-mfg-wo-216"></a>

### E-MFG-WO-216 · Completed quantity of semi finished good cards includes subcontracted receipts

`calculation` · trigger `called-by:JobCard.update_work_order, update_semi_finished_good_details and validate_later_operations` · applies to Job Card, Work Order · confidence high

For work that tracks semi finished goods, the completed quantity of an operation is the sum over its job cards of the larger of Manufactured Qty and Total Completed Qty, rounded to the precision of the Work Order Operation field `completed_qty`. The reason is that a subcontracted job card records its output as manufactured quantity only.

**Conditions**

- The callers pass the submitted, non corrective job cards of the same work order operation

**Evidence** [job_card.py L2649–2654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2649-L2654) `get_semi_fg_completed_qty`; [job_card.py L1458–1468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1458-L1468) `JobCard.get_submitted_operation_job_cards`; [job_card.py L1976–1977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1976-L1977) `JobCard.validate_later_operations`

**Tests cited** `TestJobCard.test_subcontracted_job_card_received_qty_counts_for_later_operations`

---

<a id="e-mfg-wo-217"></a>

### E-MFG-WO-217 · Adding a manual time log to a job card

`integration` · trigger `api:erpnext.manufacturing.doctype.job_card.job_card.make_time_log` · applies to Job Card · confidence high

A POST request adds a time log to the Job Card named by `job_card_id`; arguments may arrive as a JSON text. The caller needs write permission on the card, the card must be a draft, and the operation sequence check (`validate_sequence_id`) must pass. The log is added and the card is saved, so the usual time log validations such as overlaps and From and To order apply.

**Steps**

1. With a completion time and existing logs, every open log is closed at that time with the given sub operation; only the last row of the card receives the completed quantity and other open rows get zero.
2. Otherwise, with a start time, one new log with zero completed quantity is appended per listed employee, or a single log when no employee is listed.
3. With neither, no log is added.

**Edge cases**

- An employee list given as JSON text is parsed.
- If the last log row already has an end time, the completed quantity is stored on no row.
- A completion time sent when the card has no logs is ignored and the start time, if any, is used instead.

**Evidence** [job_card.py L2673–2685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2673-L2685) `make_time_log`; [job_card.py L905–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L905-L938) `JobCard.add_time_log`

---

<a id="e-mfg-wo-218"></a>

### E-MFG-WO-218 · Work order operation rows offered for an operation name

`integration` · trigger `api:erpnext.manufacturing.doctype.job_card.job_card.get_operation_details` · applies to Job Card, Work Order · confidence high

When the operation of a Job Card changes, the client clears the chosen row (`operation_id`) and, when both a work order and an operation are set, asks for the rows of that Work Order that carry the operation. The server first requires read permission on the named Work Order, before it tests that both a Work Order and an operation were given; when either is missing it returns nothing. The result lists each matching row's name and position, with no ordering set by the query. The client fills `operation_id` when exactly one row matches, asks the user to pick a row when there are several, and ignores a reply that arrives after the work order or operation has changed.

**Evidence** [job_card.py L2688–2697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2688-L2697) `get_operation_details`; [job_card.js L734–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L734-L776) `<module>`

**Tests cited** `TestJobCard.test_job_card_lookups_follow_work_order_user_permissions`

---

<a id="e-mfg-wo-219"></a>

### E-MFG-WO-219 · Operation search of a job card is limited to the work order

`integration` · trigger `api:erpnext.manufacturing.doctype.job_card.job_card.get_operations` · applies to Job Card · confidence high

The operation field of a Job Card searches only the operations listed in the selected Work Order. Without a Work Order in the filters the server shows a message asking to select one and returns an empty list; no error is raised and no permission is checked on that path. With one, the caller needs read permission on it; the search matches the typed text anywhere in the operation name, returns distinct operations ordered by their row number, and is paged by the given start and page length. The document type and search field arguments received do not change the query.

**Refused when**

- No Work Order in the filters: the user is asked to select a work order first and an empty list is returned.

**Evidence** [job_card.py L2700–2720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2700-L2720) `get_operations`

---

<a id="e-mfg-wo-220"></a>

### E-MFG-WO-220 · Material request from a job card

`integration` · trigger `api:erpnext.manufacturing.doctype.job_card.job_card.make_material_request` · applies to Job Card, Material Request · confidence high

A draft Material Request of type Material Transfer is mapped from a Job Card, carrying the card name in `job_card` and each source row name in `job_card_item`, with the warehouse of each row set to the card work in progress warehouse. The request quantity starts as the required quantity, or the shortage when limited to shortages, and is capped at the open quantity when that is positive ([E-MFG-WO-221](/kb/rules/e-mfg-wo-2/#e-mfg-wo-221)). A row is included only if its open quantity to request is above zero, unless Manufacturing Settings `job_card_excess_transfer` is on; in shortage mode ([E-MFG-WO-223](/kb/rules/e-mfg-wo-2/#e-mfg-wo-223)) rows without a shortage are left out in either case.

**Conditions**

- The client shows the button for a saved, not cancelled card that needs material transfer and either still has material to request or allows excess transfer

**Settings**

- Manufacturing Settings `job_card_excess_transfer`: rows with nothing open are still offered

**Edge cases**

- The mapping does not itself check the document status of the job card.

**Evidence** [job_card.py L2723–2765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2723-L2765) `make_material_request`; [job_card.py L2724–2750](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2724-L2750) `make_material_request`

**Tests cited** `TestJobCard.test_job_card_material_request_is_not_capped_with_excess_transfer`

---

<a id="e-mfg-wo-221"></a>

### E-MFG-WO-221 · Quantity proposed on each job card material request row

`calculation` · trigger `called-by:make_material_request` · applies to Job Card, Material Request · confidence high

For a normal request the proposed quantity starts as the row's required quantity. When the request is limited to shortages, only rows with a shortage are included and the proposed quantity is the shortage. In both cases, if the open quantity to request is above zero, the proposal is capped at that open quantity. If the open quantity is zero or less, which is possible only with excess transfer, the proposal is not capped.

**Formula**

qty = min(shortage or required_qty, open qty) when open qty &gt; 0

**Evidence** [job_card.py L2729–2734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2729-L2734) `make_material_request.update_item`; [job_card.py L2736–2739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2736-L2739) `make_material_request.can_request`; [job_card.py L2725–2727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2725-L2727) `make_material_request`; [job_card.py L2754–2758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2754-L2758) `make_material_request`

**Tests cited** `TestJobCard.test_job_card_material_request_prefills_only_pending_qty`, `TestJobCard.test_job_card_material_request_prefills_pending_qty_with_excess_transfer`

---

<a id="e-mfg-wo-222"></a>

### E-MFG-WO-222 · Open quantity to request per job card item

`calculation` · trigger `called-by:make_material_request` · applies to Job Card, Material Request · confidence high

The open quantity of each Job Card item is its required quantity less the stock quantity already requested for that row, rounded to the precision of `required_qty`. Requested quantity counts only submitted Material Requests of the card that are not Stopped. A row with no request counts as zero requested, and the result can be negative.

**Formula**

open = round(required_qty - requested stock_qty)

**Evidence** [job_card.py L2768–2775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2768-L2775) `get_pending_qty_to_request`; [job_card.py L1679–1692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1679-L1692) `JobCard.get_requested_qty_by_item`

**Tests cited** `TestJobCard.test_material_request_updates_job_card_requested_qty`

---

<a id="e-mfg-wo-223"></a>

### E-MFG-WO-223 · Shortage only mode of the job card material request

`calculation` · trigger `called-by:make_material_request` · applies to Job Card, Material Request · confidence high

A material request is limited to shortages only when the request arguments carry `only_shortage`. Then the shortage of each short row is taken from the card: rows that still need material and have a source warehouse are compared in order with the on hand quantity of that warehouse, earlier rows of the same item and warehouse consuming availability first. Otherwise the mode is off.

**Edge cases**

- When no row is short, the result is an empty set and the request contains no rows.

**Formula**

shortage = (required_qty - transferred_qty) - available, where available is the remaining on hand quantity floored at zero

**Evidence** [job_card.py L2778–2783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2778-L2783) `get_shortages_to_request`; [job_card.py L278–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L278-L300) `JobCard.get_material_shortages`; [job_card.py L274–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L274-L275) `JobCard.get_rows_to_move`

**Tests cited** `TestJobCard.test_material_shortages_list_only_short_raw_materials`

---

<a id="e-mfg-wo-224"></a>

### E-MFG-WO-224 · Material transfer entry from a job card: refusals and header

`integration` · trigger `api:erpnext.manufacturing.doctype.job_card.job_card.make_stock_entry` · applies to Job Card, Stock Entry · confidence high

A draft Stock Entry with purpose Material Transfer for Manufacture is mapped from a Job Card. The action is refused when the card has no raw material rows, when a card with a finished good has no target warehouse, or when the work in progress warehouse is missing on a card that either needs material transfer or backflushes from that warehouse. The entry is marked as BOM based, uses the semi finished good BOM when there is one, and its finished quantity is For Quantity less Transferred Qty, never below zero.

**Conditions**

- It is reached from the job card form and from the workstation dashboard

**Refused when**

- The job card has no raw materials to transfer
- The card has a finished good but no target warehouse
- The work in progress warehouse is not set although transfer is needed or backflush is from that warehouse

**Edge cases**

- The finished quantity first mapped from For Quantity is replaced by the never negative remainder.
- The server method does not check the card's document status.

**Formula**

fg_completed_qty = max(for_quantity - transferred_qty, 0)

**Evidence** [job_card.py L2797–2819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2797-L2819) `make_stock_entry.set_missing_values`; [job_card.py L2833–2858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2833-L2858) `make_stock_entry`; [job_card.js L1083–1088](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L1083-L1088) `<module>`; [workstation.js L404–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L404-L412) `<module>`

**Tests cited** `TestJobCard.test_second_material_transfer_maps_only_pending_rows`

---

<a id="e-mfg-wo-225"></a>

### E-MFG-WO-225 · Rows of the job card material transfer entry

`calculation` · trigger `called-by:make_stock_entry` · applies to Job Card, Stock Entry · confidence high

A Job Card item becomes a transfer row only if its required quantity is above zero and, unless excess transfer on job cards is allowed, it is greater than the transferred quantity. The row moves from the item's source warehouse to the card's work in progress warehouse, with conversion factor 1 when none is set. Its quantity is required less transferred; if that is not positive, the full required quantity is proposed.

**Settings**

- Manufacturing Settings `job_card_excess_transfer`: fully transferred rows are offered again with their full required quantity

**Edge cases**

- When no row passes the condition the entry is created without rows.
- Rows with a required quantity of zero are never offered, even with excess transfer.

**Formula**

qty = required_qty - transferred_qty if positive, else required_qty

**Evidence** [job_card.py L2788–2795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2788-L2795) `make_stock_entry.update_item`; [job_card.py L2833–2856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2833-L2856) `make_stock_entry`

---

<a id="e-mfg-wo-226"></a>

### E-MFG-WO-226 · Alternative item flag and previous operation serials on transfer rows

`defaulting` · trigger `called-by:make_stock_entry` · applies to Job Card, Stock Entry · confidence high

On each transfer row, alternative items are allowed only if both the Work Order and the Item have `allow_alternative_item` set. Serial numbers or batches produced by an earlier operation in the source warehouse are then assigned automatically, up to the row quantity; rows that already carry serial or batch data, have no source warehouse or have no positive quantity are left as they are.

**Edge cases**

- A shortfall in available serials or batches is left blank for the user to fill.

**Evidence** [job_card.py L2818–2831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2818-L2831) `make_stock_entry.set_missing_values`; [stock_entry.py L7370–7400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7370-L7400) `set_previous_operation_serial_batch`

**Tests cited** `TestJobCard.test_semi_fg_batch_auto_pull_on_manufacture`

---

<a id="e-mfg-wo-227"></a>

### E-MFG-WO-227 · Job card calendar events

`report` · trigger `api:erpnext.manufacturing.doctype.job_card.job_card.get_job_details` · applies to Job Card · confidence medium

The Job Card calendar shows one event per card that has at least one time log, spanning from the earliest From Time to the latest To Time among its logs; logs without a To Time are ignored for the end, so a card whose logs are all open has no end. The list respects the caller's filters and record level permission conditions. The title joins the card name and the work order, each when present, on separate lines. The code also means to add the remarks, but the query selects them without the name `remarks`, so the lookup by that name finds nothing and, by reading the code, remarks never appear. The colour depends on status, with separate colours for Completed, Material Transferred, Partially Transferred and Work In Progress, and a default colour for all others.

**Edge cases**

- The requested start and end of the calendar window are accepted but not used to filter the events, so matching cards of any date are returned.
- There is no document status condition, so cancelled cards appear, subject to the filters.

**Open questions**

- That remarks never reach the title follows from the unnamed query column and was not confirmed by running.

**Evidence** [job_card.py L2865–2911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2865-L2911) `get_job_details`

---

<a id="e-mfg-wo-228"></a>

### E-MFG-WO-228 · Returning unused components of a job card

`integration` · trigger `api:erpnext.manufacturing.doctype.job_card.job_card.make_stock_return_entry` · applies to Job Card, Stock Entry · confidence high

A return Stock Entry is built for a Job Card by a caller who has create permission on Stock Entry and read permission on the card. It is a BOM based return (`is_return`) with purpose Material Transfer for Manufacture, linked to the work order, the card and its company, using the semi finished good BOM or else the card's BOM, with finished quantity equal to the card's transferred quantity. It is returned unsaved.

**Conditions**

- The client offers the action on a draft card when some item has been transferred in excess of what was consumed

**Evidence** [job_card.py L2914–2929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2914-L2929) `make_stock_return_entry`; [job_card.js L266–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L266-L279) `<module>`

**Tests cited** `TestJobCard.test_return_components_from_draft_job_card`

---

<a id="e-mfg-wo-229"></a>

### E-MFG-WO-229 · Rows of a job card component return

`calculation` · trigger `called-by:make_stock_return_entry (job card)` · applies to Job Card, Stock Entry · confidence high

The return rows are built from the materials still in place from this Job Card's own transfers. Submitted Material Transfer for Manufacture lines of the card add quantity per item, warehouse and original item; return, consumption and manufacture lines that take from that warehouse deduct it. Each remaining quantity (in stock units) is returned whole, rounded up when the stock unit must be a whole number, and a row is skipped when the quantity rounds to zero. The row moves from the warehouse holding the material back to the source warehouse of the transfer. Each row is linked to the card item with the same item code, or with the original item code for an alternative item.

**Edge cases**

- If the card lists the same item code twice, all return rows of that item point to the last such card row.
- Only lines that have a source warehouse are read.
- A negative remaining quantity is not filtered out by the zero test.
- When nothing is available the entry is returned without rows and no message is raised.
- Batch and serial numbers still available are attached to the rows.

**Evidence** [job_card.py L2927–2935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2927-L2935) `make_stock_return_entry`; [stock_entry.py L5296–5348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5296-L5348) `StockEntry.add_transfered_raw_materials_in_items`; [stock_entry.py L6951–7003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6951-L7003) `get_available_materials`; [stock_entry.py L7086–7146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7086-L7146) `get_stock_entry_data`; [stock_entry.py L5479–5505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5479-L5505) `StockEntry.update_item_in_stock_entry_detail`

**Tests cited** `TestJobCard.test_return_components_within_job_card_transfer`

---

<a id="e-mfg-wo-230"></a>

### E-MFG-WO-230 · Creating a corrective job card

`automation` · trigger `api:erpnext.manufacturing.doctype.job_card.job_card.make_corrective_job_card` · applies to Job Card · confidence high

A new draft Job Card is copied from a source card, marked as corrective (`is_corrective_job_card`), linked back through `for_job_card`, and given the chosen corrective operation and the operation being corrected (`for_operation`). Completed, process loss and pending quantities are reset to zero, and time logs, employees, items and sub operations are cleared. Sub operations are then loaded from the corrective operation and required items are rebuilt from the Work Order.

**Conditions**

- The client offers the action on a submitted card that is not itself corrective and has no finished good

**Edge cases**

- The server method does not repeat those client conditions. The document mapper requires read permission on the source card and create permission for the new one.
- The mapper also copies the source card's other fields and child tables that are not marked as never copied, so scheduled time logs, operation row id and quantities such as For Quantity and Transferred Qty carry over; secondary items, status, quality inspection and the serial and batch bundle do not.
- Required items stay empty when the Work Order does not track semi finished goods and transfers against the Work Order or skips transfer ([E-MFG-WO-136](/kb/rules/e-mfg-wo-2/#e-mfg-wo-136)).

**Evidence** [job_card.py L2945–2958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2945-L2958) `make_corrective_job_card.set_missing_values`; [job_card.py L2960–2975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2960-L2975) `make_corrective_job_card`; [job_card.py L410–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L410-L421) `JobCard.set_sub_operations`; [job_card.js L199–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L199-L202) `<module>`; [mapper.py L92–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L102) `get_mapped_doc`; [job_card.py L1025–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1025-L1028) `JobCard.set_required_items`

**Tests cited** `TestJobCard.test_corrective_costing`, `TestJobCard.test_corrective_job_card_after_process_loss`

---

<a id="e-mfg-wo-231"></a>

### E-MFG-WO-231 · Job card timer list of a work order

`integration` · trigger `api:erpnext.manufacturing.doctype.job_card.timer.get_work_order_job_cards` · applies to Work Order, Job Card · confidence high

The Work Order form lists its job cards with timer controls. The caller needs read permission on the Work Order. The list is filtered to that order and, when search text is given, to cards whose name, operation, workstation or status contains it. The text is placed inside a contains pattern without escaping, so wildcard characters typed by the user act as wildcards. The page starts at `start` (default 0) and its length (`page_length`, default 20) is forced between 1 and 100; both are converted to whole numbers.

**Evidence** [timer.py L34–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L34-L45) `get_work_order_job_cards`; [timer.py L29–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L29-L31) `<module>`

**Tests cited** `TestJobCard.test_work_order_job_card_timers`

---

<a id="e-mfg-wo-232"></a>

### E-MFG-WO-232 · Timer row of a single job card

`integration` · trigger `api:erpnext.manufacturing.doctype.job_card.timer.get_job_card_timer` · applies to Job Card · confidence high

One job card's timer row can be fetched on its own, for example to refresh it after an action. The caller needs read permission on that Job Card. The row is built the same way as in the list.

**Edge cases**

- If the permission filtered query returns nothing, the method fails instead of returning an empty row.

**Evidence** [timer.py L48–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L48-L51) `get_job_card_timer`

---

<a id="e-mfg-wo-233"></a>

### E-MFG-WO-233 · Query and ordering of timer rows

`report` · trigger `called-by:get_work_order_job_cards` · applies to Job Card · confidence high

Timer rows are read with the user's record level permissions applied, with the given filters, optional alternative search filters, offset and limit. Cards with a sequence come first in ascending sequence, cards without a sequence (blank or zero) come last, and ties are ordered by creation time and then name. Each card is then enriched with its time log summary and turned into a row, showing an action only to users who may write it.

**Porting notes**

- The client relies on loaded pages being a prefix of this order to pick the next card to start.

**Evidence** [timer.py L54–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L54-L76) `get_timer_rows`; [timer.py L79–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L79-L81) `can_write`

**Tests cited** `TestJobCard.test_no_timer_action_for_read_only_user`

---

<a id="e-mfg-wo-234"></a>

### E-MFG-WO-234 · Data gathered for each timer row

`report` · trigger `called-by:get_timer_rows` · applies to Job Card · confidence high

For each listed card the system records whether it has time logs, the sum of their minutes, the start times of the open logs, whether the last log is open, the assigned employees, whether any item has transferred less than required, whether it has sub operations, and the status of its Work Order. A card without logs gets zero minutes. When there are no cards, nothing is queried.

**Conditions**

- The last log counts as open only when an open log has the same row number as the highest row number of the card's logs

**Porting notes**

- All lookups are batched over the listed card names instead of one query per card.

**Evidence** [timer.py L84–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L84-L113) `attach_timer_summary`

---

<a id="e-mfg-wo-235"></a>

### E-MFG-WO-235 · Logged minutes and last log position per card

`calculation` · trigger `called-by:attach_timer_summary` · applies to Job Card · confidence high

For each job card the time log rows of its `time_logs` table are summed by their minutes, a blank counting as zero, and the highest row number is kept. Cards without any log are absent from the result.

**Evidence** [timer.py L116–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L116-L129) `get_time_log_summary`; [timer.py L178–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L178-L179) `child_rows_criterion`

---

<a id="e-mfg-wo-236"></a>

### E-MFG-WO-236 · Open time logs per card

`report` · trigger `called-by:attach_timer_summary` · applies to Job Card · confidence high

An open time log is a row of the card's time log table that has a From Time and no To Time. The open rows of all listed cards are read with their row number and start time and grouped by card, keeping the order in which they were returned. A card without open rows yields an empty list.

**Evidence** [timer.py L132–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L132-L141) `get_open_time_logs`; [timer.py L156–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L156-L160) `group_by_parent`

---

<a id="e-mfg-wo-237"></a>

### E-MFG-WO-237 · Employees assigned to each listed card

`report` · trigger `called-by:attach_timer_summary` · applies to Job Card · confidence high

The employees shown on a timer row are those of the card's assigned employee table (`employee`), not those of its time logs. Rows without an employee are ignored and the names are listed in row order.

**Evidence** [timer.py L144–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L144-L153) `get_assigned_employees`

---

<a id="e-mfg-wo-239"></a>

### E-MFG-WO-239 · Cards that have pending transfer or sub operations

`report` · trigger `called-by:attach_timer_summary` · applies to Job Card · confidence high

A card is flagged when at least one row of a given child table belongs to it and meets an optional condition. It is used twice: for items whose transferred quantity, blank counting as zero, is below the required quantity, and for the existence of any sub operation.

**Evidence** [timer.py L163–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L163-L175) `get_parents_with_rows`; [timer.py L94–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L94-L97) `attach_timer_summary`

---

<a id="e-mfg-wo-240"></a>

### E-MFG-WO-240 · Work order status per listed card

`report` · trigger `called-by:attach_timer_summary` · applies to Job Card, Work Order · confidence high

The status of every distinct Work Order referenced by the listed cards is read once. Cards without a work order are left without a status, and if no card has one nothing is queried.

**Evidence** [timer.py L182–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L182-L190) `get_work_order_statuses`

---

<a id="e-mfg-wo-241"></a>

### E-MFG-WO-241 · Shape of a timer row

`report` · trigger `called-by:get_timer_rows` · applies to Job Card · confidence high

A timer row carries the card's name, status, document status, operation, workstation and For Quantity, plus elapsed seconds, whether it is running, the number of open logs, the assigned employees and the available timer action. The action is left empty for a user without write permission on the card.

**Evidence** [timer.py L199–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L199-L208) `JobCardTimer.as_list_row`; [timer.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L14-L14) `<module>`

---

<a id="e-mfg-wo-242"></a>

### E-MFG-WO-242 · Elapsed seconds and running flag of a timer row

`calculation` · trigger `called-by:JobCardTimer.as_list_row` · applies to Job Card · confidence high

Elapsed time is the logged minutes times 60 plus, for every open log, the seconds from its start until now, truncated to whole seconds. A card is shown as running when its last time log is open and it is not paused.

**Edge cases**

- Several operators working in parallel are each counted here, unlike the workstation time calculation, which counts overlapping work once.

**Formula**

elapsed = int(logged_minutes * 60 + sum(now - open start))

**Evidence** [timer.py L210–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L210-L213) `JobCardTimer.get_elapsed_seconds`; [timer.py L215–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L215-L216) `JobCardTimer.is_running`

---

<a id="e-mfg-wo-243"></a>

### E-MFG-WO-243 · When a timer row offers no action

`state` · trigger `called-by:JobCardTimer.as_list_row` · applies to Job Card · confidence high

No timer action is offered for a card that is not a draft, is subcontracted, belongs to a Closed or Stopped Work Order, has no remaining quantity, or is still waiting for materials. Quantity remains when For Quantity plus process loss is greater than the total completed quantity.

**Edge cases**

- The remaining quantity test adds the process loss to For Quantity, whereas the job card form compares For Quantity with completed quantity plus process loss.

**Open questions**

- Whether the difference from the form's remaining quantity test is intended was not established.

**Evidence** [timer.py L218–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L218-L225) `JobCardTimer.get_action`; [timer.py L234–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L234-L236) `JobCardTimer.has_remaining_qty`; [job_card.py L46–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L46-L46) `<module>`; [job_card.js L824–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L824-L828) `<module>`

**Tests cited** `TestJobCard.test_no_timer_action_when_work_order_closed_or_stopped`, `TestJobCard.test_job_card_timer_action_edge_cases`

---

<a id="e-mfg-wo-244"></a>

### E-MFG-WO-244 · Which timer action is offered: resume, start or pause

`state` · trigger `called-by:JobCardTimer.as_list_row` · applies to Job Card · confidence high

For an eligible card, a paused card offers resume. Otherwise start is offered if the card can be started. Failing that, pause is offered if the quantity yet to manufacture is above zero, and nothing is offered otherwise.

**Evidence** [timer.py L226–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L226-L232) `JobCardTimer.get_action`

**Tests cited** `TestJobCard.test_timer_action_follows_last_time_log`

---

<a id="e-mfg-wo-245"></a>

### E-MFG-WO-245 · Materials must be moved before a card can be timed

`validation` · trigger `called-by:JobCardTimer.get_action` · applies to Job Card · confidence high

Materials are treated as ready for a card that skips material transfer or is corrective. Any other card is ready only when no item row has transferred less than its required quantity.

**Evidence** [timer.py L238–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L238-L241) `JobCardTimer.materials_ready`; [timer.py L94–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L94-L96) `attach_timer_summary`

---

<a id="e-mfg-wo-246"></a>

### E-MFG-WO-246 · When a card can be started again

`state` · trigger `called-by:JobCardTimer.get_action` · applies to Job Card · confidence high

A card with no time log can always be started. A card with logs can be started again only if it has further cycles, meaning a pending quantity above zero or sub operations, and its last log is not open.

**Evidence** [timer.py L243–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L243-L247) `JobCardTimer.can_start`

---

<a id="e-mfg-wo-247"></a>

### E-MFG-WO-247 · Quantity yet to manufacture used by the timer

`calculation` · trigger `called-by:JobCardTimer.get_action` · applies to Job Card · confidence high

The quantity yet to manufacture is For Quantity less the processed quantity. Processed is the Manufactured Qty, or the Total Completed Qty when the manufactured quantity is zero or blank, plus the process loss.

**Formula**

for_quantity - ((manufactured_qty or total_completed_qty) + process_loss_qty)

**Evidence** [timer.py L249–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L249-L252) `JobCardTimer.qty_yet_to_manufacture`

---

<a id="e-mfg-wo-248"></a>

### E-MFG-WO-248 · Settings and derived values sent to the work order form

`data-model` · trigger `onload` · applies to Work Order · confidence high

When a Work Order is opened, the form receives these Manufacturing Settings: whether items and quantities may be edited, material consumption, the backflush basis, the work order overproduction percentage and the extra material transfer percentage. It also receives whether job cards can still be created, the target quantity of each operation, the process loss upstream of the finished good, and the Stock Settings flag for stock reservation. A `backflush_based_on` value on the BOM replaces the global backflush basis.

**Evidence** [work_order.py L208–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L208-L227) `WorkOrder.onload`

---

<a id="e-mfg-wo-249"></a>

### E-MFG-WO-249 · Target quantity of a work order

`calculation` · trigger `called-by:WorkOrder.get_status` · applies to Work Order · confidence high

The target quantity is the ordered quantity (`qty`). When the order is completed on the basis of Manufactured Qty, the recorded process loss quantity is added, so lost units must be made again.

**Formula**

target = qty + process_loss_qty when complete_work_order_based_on is Manufactured Qty, else qty

**Evidence** [work_order.py L229–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L229-L233) `WorkOrder.target_qty`

**Tests cited** `TestWorkOrder.test_work_order_completed_on_manufactured_qty_makes_lost_qty_again`

---
