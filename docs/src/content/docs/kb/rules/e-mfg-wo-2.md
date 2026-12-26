---
title: "E-MFG-WO: rules 121 to 240"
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

Logs are limited to the card's workstation; with only a workstation type, to that type's enabled workstations, or to the type itself when there are none. Scheduled slots are read only from draft cards with zero logged minutes, and for an employee only from that employee's other draft cards, none being read when there are no such cards.

**Evidence** [workstation_type.py L99–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.py#L99-L104) `get_workstations`; [job_card.py L742–751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L742-L751) `JobCard.apply_workstation_filters`; [job_card.py L753–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L753-L757) `JobCard.apply_employee_filters`; [job_card.py L759–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L759-L765) `JobCard.apply_docstatus_filters`; [job_card.py L697–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L697-L698) `JobCard.get_time_logs`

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

The proposed start is checked for overlap and then moved to working time; both repeat until the working time step no longer moves it.

**Evidence** [job_card.py L808–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L808-L821) `JobCard.place_row_start`

---

<a id="e-mfg-wo-129"></a>

### E-MFG-WO-129 · Aligning to working hours and holidays

`calculation` · trigger `called-by:capacity planning` · applies to Job Card, Workstation, Manufacturing Settings · confidence high

Enabled working hour slots are sorted by start. For up to 366 days: skip holidays, then, if there are no slots or `allow_overtime` is on, stop with no slot limit; otherwise take the first slot ending after the proposed start, raising the start to the slot start, else move to the first slot of the next day.

**Evidence** [job_card.py L823–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L823-L838) `JobCard.align_start_to_working_time`; [job_card.py L840–847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L840-L847) `JobCard.move_start_into_working_slot`; [job_card.py L2666–2670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2666-L2670) `get_sorted_working_hours`

---

<a id="e-mfg-wo-130"></a>

### E-MFG-WO-130 · Holiday shifting

`calculation` · trigger `called-by:capacity planning` · applies to Job Card, Workstation · confidence high

A date on the workstation's holiday list moves forward to the next non-holiday, keeping the time of day, unless the workstation has no holiday list or `allow_production_on_holidays` is set.

**Evidence** [job_card.py L878–888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L878-L888) `JobCard.adjust_start_date_for_holiday`; [workstation.py L193–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L193-L204) `Workstation.validate_workstation_holiday`

---

<a id="e-mfg-wo-131"></a>

### E-MFG-WO-131 · Moving past a clashing log

`calculation` · trigger `called-by:capacity planning` · applies to Job Card, Workstation · confidence high

A card with only a workstation type is given the first enabled workstation of that type, by creation; when the type has none, planning is refused. While a clash remains, the start moves to the clashing log's end plus `mins_between_operations` and is checked again.

**Refused when**

- The workstation type has no enabled workstation.

**Evidence** [job_card.py L849–871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L849-L871) `JobCard.validate_overlap_for_workstation`; [manufacturing_settings.py L81–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L81-L84) `get_mins_between_operations`; [workstation_type.py L99–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.py#L99-L104) `get_workstations`

---

<a id="e-mfg-wo-132"></a>

### E-MFG-WO-132 · Booking a scheduled slot

`calculation` · trigger `called-by:capacity planning` · applies to Job Card, Job Card Scheduled Time · confidence high

Without working hours the planned end is start plus remaining minutes. Inside a slot, work ending by the slot end is booked fully; otherwise it is booked to the slot end and the booked minutes are subtracted. Each booking appends a scheduled row with from, to, zero completed quantity and the minutes.

**Evidence** [job_card.py L873–876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L873-L876) `JobCard.schedule_without_working_hours`; [job_card.py L890–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L890-L903) `JobCard.consume_working_hour_slot`; [job_card.py L993–1002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L993-L1002) `JobCard.update_time_logs`

---

<a id="e-mfg-wo-133"></a>

### E-MFG-WO-133 · Recording a time log from the planning call

`posting` · trigger `called-by:make_time_log` · applies to Job Card, Job Card Time Log · confidence high

With existing logs and a complete time, every open log gets that end, the given sub operation, and the completed quantity only on the row whose index matches the last log (0 otherwise). Otherwise, with a start time, new open logs with quantity 0 are added, one per listed employee or one without employee. A JSON text employee list is parsed.

**Evidence** [job_card.py L905–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L905-L938) `JobCard.add_time_log`; [job_card.py L2674–2685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2674-L2685) `make_time_log`

---

<a id="e-mfg-wo-134"></a>

### E-MFG-WO-134 · Sub operation status from time logs

`state` · trigger `validate` · applies to Job Card, Job Card Operation · confidence high

Logs are grouped by sub operation; the last log of a group decides Work In Progress (no minutes) or Complete, and On Hold cards show Pause. A row already Complete keeps its status. Completed time is the group's minutes divided by the number of distinct employees; completed quantity is replaced only when non-zero; process loss is the group's sum. Rows with no logs reset to Pending and zero.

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

Components are rebuilt from the work order's required items (form `for_quantity` edits and card creation call this). Nothing happens without a work order, or when semi-finished goods are not tracked and the order transfers against the Work Order or skips transfer. Old rows not matched by the order are removed only if nothing was transferred or consumed on them.

**Evidence** [job_card.py L1017–1019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1017-L1019) `JobCard.get_required_items`; [job_card.py L1021–1040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1021-L1040) `JobCard.set_required_items`; [job_card.js L1064–1071](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L1064-L1071) `<module>`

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

**Formula**

required_qty = max(share, transferred_qty)

**Evidence** [job_card.py L1064–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1064-L1095) `JobCard.set_required_item`

---

<a id="e-mfg-wo-139"></a>

### E-MFG-WO-139 · Card's share of a component

`calculation` · trigger `called-by:component calculation` · applies to Job Card, Work Order · confidence high

The share is the order requirement scaled to the running total of card quantities of the operation and rounded, less what sibling cards already hold, so rounding differences fall on later cards.

**Formula**

share = round(required_qty * (other cards' for_quantity + for_quantity) / operation_qty) - other cards' required_qty

**Evidence** [job_card.py L1097–1103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1097-L1103) `JobCard.get_required_qty`

---

<a id="e-mfg-wo-140"></a>

### E-MFG-WO-140 · Ownership of a material by a card

`calculation` · trigger `called-by:component and shortage checks` · applies to Job Card, Work Order Item · confidence high

A work order material belongs to a card when both have an operation row index and they are equal; if either lacks one, the operation names must match.

**Evidence** [job_card.py L1674–1677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1674-L1677) `JobCard.is_own_material`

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

**Evidence** [job_card.py L1123–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1123-L1143) `JobCard.validate_inspection`

---

<a id="e-mfg-wo-145"></a>

### E-MFG-WO-145 · Unsubmitted or rejected inspection

`validation` · trigger `submit` · applies to Job Card, Quality Inspection, Stock Settings · confidence high

For a required inspection: if it is not submitted, the card is refused when `action_if_quality_inspection_is_not_submitted` is Stop, else an orange alert is shown. If submitted and Rejected, it is refused when `action_if_quality_inspection_is_rejected` is Stop, else warned.

**Refused when**

- Inspection is not submitted.
- Inspection is rejected.

**Evidence** [job_card.py L1123–1185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1123-L1185) `JobCard.validate_inspection`

---

<a id="e-mfg-wo-146"></a>

### E-MFG-WO-146 · Material transfer required at submit

`validation` · trigger `submit` · applies to Job Card · confidence high

Unless semi-finished tracking with skipped transfer, a card without finished good that is not corrective and has components is refused when `transferred_qty` is below `for_quantity` or some material is short. The same check runs when a timer is started.

**Conditions**

- The skip transfer flag alone, without semi-finished tracking, does not bypass this check.

**Refused when**

- Materials are not fully transferred.

**Evidence** [job_card.py L1187–1197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1187-L1197) `JobCard.validate_transfer_qty`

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

**Refused when**

- No time logs.
- A log lacks From or To Time.

**Evidence** [job_card.py L1219–1234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1219-L1234) `JobCard.validate_time_logs_present`

---

<a id="e-mfg-wo-150"></a>

### E-MFG-WO-150 · Quantity reconciliation at submit

`validation` · trigger `submit` · applies to Job Card · confidence high

With a non-zero `for_quantity`, completed plus process loss plus pending must equal it at total completed precision, unless the excess is within the allowed overproduction.

**Refused when**

- Quantities do not add up to the quantity to manufacture.

**Formula**

total_completed_qty + process_loss_qty + pending_qty = for_quantity

**Evidence** [job_card.py L1236–1259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1236-L1259) `JobCard.validate_time_logs_present`

---

<a id="e-mfg-wo-151"></a>

### E-MFG-WO-151 · Overproduction hint in refusals

`report` · trigger `called-by:quantity refusals` · applies to Job Card · confidence high

When semi-finished goods are not tracked and a tolerance is set, quantity refusals add the largest completed quantity allowed for this cycle, net of what was already processed.

**Formula**

allowed = with_overproduction(processed_qty + for_quantity) - processed_qty

**Evidence** [job_card.py L1261–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1261-L1273) `JobCard.get_overproduction_hint`

---

<a id="e-mfg-wo-152"></a>

### E-MFG-WO-152 · Expected and actual dates

`calculation` · trigger `before_save` · applies to Job Card · confidence high

Without time logs the actual dates are cleared. Scheduled rows give expected start and end and `time_required`; time logs give actual start and end and `total_time_in_mins`. Start is the earliest and end the latest of all from and to times; if the last log is open the actual end is blank and minutes are not recomputed here. Log minutes count overlaps once.

**Evidence** [job_card.py L1275–1287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1275-L1287) `JobCard.set_expected_and_actual_time`; [job_card.py L1289–1310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1289-L1310) `JobCard.set_time_for_child_table`

---

<a id="e-mfg-wo-153"></a>

### E-MFG-WO-153 · Covered minutes of time logs

`calculation` · trigger `validate` · applies to Job Card · confidence high

Logs with a start and either an end or minutes become intervals (end from minutes if missing) and overlapping or touching intervals are merged; rows without a usable interval add their minutes directly.

**Evidence** [job_card.py L2621–2646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2621-L2646) `get_workstation_minutes`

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

**Evidence** [job_card.py L1329–1359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1329-L1359) `JobCard.update_work_order`; [job_card.py L1470–1485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1470-L1485) `JobCard.get_current_operation_data`; [stock_entry.py L3866–3866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3866-L3866) `StockEntry.update_work_order`

---

<a id="e-mfg-wo-156"></a>

### E-MFG-WO-156 · Semi-finished output totals

`posting` · trigger `called-by:set_manufactured_qty` · applies to Job Card, Work Order, Sales Order · confidence high

With an operation row, the row's `completed_qty` becomes the sum over submitted non-corrective cards of the larger of manufactured and completed quantity, rounded. If the card's finished good is the order's item, the order's `produced_qty` becomes the sum of manufactured quantities, the production plan is locked and re-validated, sales orders are updated and the order status recomputed.

**Evidence** [job_card.py L1361–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1361-L1380) `JobCard.update_semi_finished_good_details`; [job_card.py L2649–2654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2649-L2654) `get_semi_fg_completed_qty`; [job_card.py L1458–1468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1458-L1468) `JobCard.get_submitted_operation_job_cards`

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

`posting` · trigger `called-by:stock entry submit and cancel` · applies to Job Card, Stock Entry · confidence high

For transfer entries, each row's transferred quantity is the sum of submitted Material Transfer for Manufacture lines, returns counted negative. A net below 0 (at 6 decimals) is refused. Then it is stored and the card status updated.

**Refused when**

- More returned than transferred.

**Evidence** [job_card.py L1517–1546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1517-L1546) `JobCard.set_transferred_qty_in_job_card_item`; [job_card.py L1566–1582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1566-L1582) `JobCard.set_transferred_qty_in_job_card_item`; [job_card.py L1518–1546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1518-L1546) `JobCard.set_transferred_qty_in_job_card_item._get_job_card_items_transferred_qty`; [stock_entry.py L3860–3862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3860-L3862) `StockEntry.update_work_order`

---

<a id="e-mfg-wo-162"></a>

### E-MFG-WO-162 · Excess transfer block

`validation` · trigger `submit` · applies to Job Card, Stock Entry, Manufacturing Settings · confidence high

Unless `job_card_excess_transfer` is enabled, a row's net transferred quantity may not exceed its required quantity.

**Refused when**

- Cannot transfer more than the required quantity.

**Evidence** [job_card.py L1548–1564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1548-L1564) `JobCard.set_transferred_qty_in_job_card_item._validate_over_transfer`; [job_card.py L1567–1578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1567-L1578) `JobCard.set_transferred_qty_in_job_card_item`

---

<a id="e-mfg-wo-163"></a>

### E-MFG-WO-163 · Returns exceeding transfers

`validation` · trigger `submit` · applies to Job Card, Stock Entry · confidence high

When net transfers would be negative the user is told to cancel the return entries first.

**Refused when**

- More components were returned than transferred.

**Evidence** [job_card.py L1584–1590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1584-L1590) `JobCard.throw_components_already_returned`

---

<a id="e-mfg-wo-164"></a>

### E-MFG-WO-164 · Card level transferred quantity

`posting` · trigger `submit` · applies to Job Card, Stock Entry, Work Order · confidence high

`transferred_qty` is the sum of `fg_completed_qty` of submitted transfer entries for the card, returns negative, refused when below 0. It is stored, status recomputed, and when the order does not track semi-finished goods the order's transferred quantity is updated. Runs on card submit and cancel and on non-Manufacture stock entries.

**Refused when**

- Net transferred quantity is negative.

**Evidence** [job_card.py L1592–1629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1592-L1629) `JobCard.set_transferred_qty`

---

<a id="e-mfg-wo-165"></a>

### E-MFG-WO-165 · Detecting short materials

`validation` · trigger `submit` · applies to Job Card, Work Order · confidence high

A material short of the card's share also has to be short against its own editable required quantity (or have no card row) to count.

**Evidence** [job_card.py L1631–1639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1631-L1639) `JobCard.has_short_transferred_material`

---

<a id="e-mfg-wo-166"></a>

### E-MFG-WO-166 · Materials below the card's share

`calculation` · trigger `called-by:transfer check` · applies to Job Card, Work Order · confidence high

Without work order, quantity or operation quantity nothing is short. Otherwise each own material of the order is short when the card's transferred quantity is below its computed share at precision.

**Evidence** [job_card.py L1641–1672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1641-L1672) `JobCard.get_items_short_of_share`

---

<a id="e-mfg-wo-167"></a>

### E-MFG-WO-167 · Requested quantity of a card

`calculation` · trigger `called-by:Material Request` · applies to Job Card, Material Request · confidence high

Submitted, unstopped Material Requests of the card are summed per component row. `requested_qty` is the smallest requested-to-required ratio among rows needing material, times `for_quantity`, rounded; 0 without such rows.

**Formula**

requested_qty = min(requested / required_qty) * for_quantity

**Evidence** [job_card.py L1679–1692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1679-L1692) `JobCard.get_requested_qty_by_item`; [job_card.py L1718–1726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1718-L1726) `JobCard.set_requested_qty`; [material_request.py L570–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L570-L572) `MaterialRequest.update_requested_qty_in_job_card`

---

<a id="e-mfg-wo-168"></a>

### E-MFG-WO-168 · Request cannot exceed pending need

`validation` · trigger `submit` · applies to Material Request, Job Card · confidence high

Unless excess transfer is allowed, a submitted request (card row locked) may not exceed, per row, required quantity minus what is already requested, at precision.

**Refused when**

- The request exceeds the quantity still pending.

**Evidence** [job_card.py L1694–1716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1694-L1716) `JobCard.validate_incoming_material_demand`; [material_request.py L398–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L398-L401) `MaterialRequest.validate_pending_qty_in_job_card`

---

<a id="e-mfg-wo-169"></a>

### E-MFG-WO-169 · Work order transferred quantity from cards

`calculation` · trigger `submit` · applies to Job Card, Work Order · confidence high

When the order transfers against job cards and does not skip transfer, each operation's completed plus own and upstream process loss is converted to order units; the minimum becomes `material_transferred_for_manufacturing`, or 0 as soon as any operation has none. In other cases nothing is written.

**Open questions**

- The stored value is derived from operation completion rather than from stock entry quantities; whether that is intended was not established.

**Evidence** [job_card.py L1728–1749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1728-L1749) `JobCard.set_transferred_qty_in_work_order`; [work_order.py L4104–4130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4104-L4130) `get_upstream_process_loss`

---

<a id="e-mfg-wo-170"></a>

### E-MFG-WO-170 · Upstream process loss

`calculation` · trigger `called-by:card and order calculations` · applies to Work Order, Work Order Operation · confidence high

0 when semi-finished goods are tracked. Otherwise operations are grouped by sequence; loss accumulates the largest loss of each earlier group, later groups' loss capped at what remained above their completed quantity, where remaining is the previous group's lowest completed quantity.

**Evidence** [work_order.py L4104–4130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4104-L4130) `get_upstream_process_loss`

---

<a id="e-mfg-wo-171"></a>

### E-MFG-WO-171 · Base card status by document state

`state` · trigger `validate` · applies to Job Card · confidence high

Status starts from the document state: Open draft, Submitted, Cancelled. A submitted card with a finished good is Completed when manufactured plus process loss reaches the quantity to produce, else Work In Progress if something was transferred or transfer is skipped. A draft with time logs is Work In Progress.

**Evidence** [job_card.py L1751–1764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1751-L1764) `JobCard.set_status`

---

<a id="e-mfg-wo-172"></a>

### E-MFG-WO-172 · Material and completion status

`state` · trigger `validate` · applies to Job Card · confidence high

Without semi-finished tracking and not cancelled: with components, Material Transferred when all rows meet required, Partially Transferred when any has some; without components, Material Transferred when transferred covers `for_quantity`. Time logs then give Work In Progress, and a submitted card is Completed when completed plus loss reaches the quantity to produce or it has no components. Paused overrides with On Hold. Status is stored when requested and the workstation status refreshed.

**Evidence** [job_card.py L1766–1799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1766-L1799) `JobCard.set_status`

---

<a id="e-mfg-wo-173"></a>

### E-MFG-WO-173 · Quantity to produce

`calculation` · trigger `validate` · applies to Job Card · confidence high

The quantity a card must produce is `for_quantity` minus `pending_qty`, which is left to another card, rounded at total completed precision.

**Evidence** [job_card.py L1801–1803](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1801-L1803) `JobCard.get_qty_to_produce`

---

<a id="e-mfg-wo-174"></a>

### E-MFG-WO-174 · Quantities in messages

`naming` · trigger `called-by:messages` · applies to Job Card · confidence high

Messages show quantities rounded at total completed precision followed by the stock unit of the named item, else of the card.

**Evidence** [job_card.py L1805–1811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1805-L1811) `JobCard.get_qty_with_uom`

---

<a id="e-mfg-wo-175"></a>

### E-MFG-WO-175 · Resolving the operation row

`validation` · trigger `validate` · applies to Job Card, Work Order · confidence high

With work order and operation (a submitted card keeps its row id): a given row id must be among the order's rows of that operation; with none, a single row is taken, and a draft whose operation appears several times must choose.

**Refused when**

- The operation row does not belong to the work order.
- The operation appears several times; select the row.

**Evidence** [job_card.py L1821–1848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1821-L1848) `JobCard.set_operation_id`

---

<a id="e-mfg-wo-176"></a>

### E-MFG-WO-176 · Operation row index

`defaulting` · trigger `validate` · applies to Job Card · confidence high

The card's operation row index is copied from the work order operation row whenever a row id is set.

**Evidence** [job_card.py L1850–1853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1850-L1853) `JobCard.set_operation_row_id`

---

<a id="e-mfg-wo-177"></a>

### E-MFG-WO-177 · Pausing a job

`state` · trigger `whitelisted` · applies to Job Card · confidence high

Pausing needs write permission on the job card and a card that is still a draft, so a cancelled or submitted card is refused, and so is a card that is already paused. The paused flag (`is_paused`) is stored and the open time logs are closed at the given end time (default the current time) with a completed quantity of 0. The action is reached from the card and also through the workstation screen, whose allowed job card methods include `pause_job`.

**Refused when**

- The action is refused when the job card is already paused; the user is told the named card is already paused.
- The action is refused when the job card is cancelled (document status 2); the user is told a cancelled card cannot be processed.
- The action is refused when the job card is submitted (document status 1); the user is told a submitted card cannot be processed.

**Evidence** [job_card.py L1855–1871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1855-L1871) `JobCard.pause_job`; [job_card.py L2339–2344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2339-L2344) `JobCard.validate_docstatus`; [workstation.py L536–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L536-L552) `<module>`

---

<a id="e-mfg-wo-178"></a>

### E-MFG-WO-178 · Resuming a job

`state` · trigger `whitelisted` · applies to Job Card · confidence high

Needs write permission and a draft. It is refused when not paused or when a log is still open. The flag is cleared and new logs are opened from the given start time (default now) for the card's employees.

**Refused when**

- The card is not paused.
- A time log is still running.

**Evidence** [job_card.py L1873–1897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1873-L1897) `JobCard.resume_job`; [job_card.py L2450–2452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2450-L2452) `JobCard.has_open_time_log`

---

<a id="e-mfg-wo-179"></a>

### E-MFG-WO-179 · Only drafts accept timer actions

`validation` · trigger `whitelisted` · applies to Job Card · confidence high

Cancelled and submitted cards are refused for timer actions.

**Refused when**

- Cancelled card cannot be processed.
- Submitted card cannot be processed.

**Evidence** [job_card.py L2339–2344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2339-L2344) `JobCard.validate_docstatus`

---

<a id="e-mfg-wo-180"></a>

### E-MFG-WO-180 · Operation sequence: previous must be done

`validation` · trigger `validate` · applies to Job Card, Work Order · confidence high

Skipped for new or corrective cards or without work order and sequence. Current quantity is what submitted cards completed plus this card's. Without semi-finished tracking each earlier operation must have completed quantity; an unfinished one below the current quantity is refused; even a Completed one may not be below it.

**Refused when**

- An earlier operation has no completed quantity.
- An unfinished earlier operation is behind this one.
- Completed quantity exceeds that of a previous operation.

**Evidence** [job_card.py L1899–1953](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1899-L1953) `JobCard.validate_sequence_id`

---

<a id="e-mfg-wo-181"></a>

### E-MFG-WO-181 · Operation sequence with semi-finished goods

`validation` · trigger `validate` · applies to Job Card · confidence high

Every earlier operation needs a manufactured quantity, and the current quantity may not exceed it.

**Refused when**

- Submit the manufacturing entry of the earlier operation first.
- Completed quantity exceeds its manufactured quantity.

**Evidence** [job_card.py L2106–2133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2106-L2133) `JobCard.validate_previous_operation_manufactured_qty`; [job_card.py L1922–1925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1922-L1925) `JobCard.validate_sequence_id`

---

<a id="e-mfg-wo-182"></a>

### E-MFG-WO-182 · Manufactured quantity by operation

`calculation` · trigger `called-by:sequence checks` · applies to Job Card · confidence high

Manufactured quantity per operation row is summed over submitted non-corrective cards of the work order.

**Evidence** [job_card.py L1955–1970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1955-L1970) `JobCard.get_manufactured_qty_per_operation`

---

<a id="e-mfg-wo-183"></a>

### E-MFG-WO-183 · Previous operations

`data-model` · trigger `called-by:sequence checks` · applies to Job Card, Work Order Operation · confidence high

Earlier operations are submitted order rows with a smaller sequence, ordered by sequence and index. With semi-finished tracking their manufactured totals are attached and both quantities converted to this operation's units.

**Evidence** [job_card.py L2009–2032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2009-L2032) `JobCard.get_previous_operations`

---

<a id="e-mfg-wo-184"></a>

### E-MFG-WO-184 · Later operations block submit and cancel

`validation` · trigger `submit` · applies to Job Card, Work Order · confidence high

For non-corrective cards with sequence and row id, no later operation may have completed plus (without semi-finished tracking) lost more than this operation would have, after conversion and rounding. Checked on submit and on cancel.

**Refused when**

- A later operation used more than this operation would provide.

**Evidence** [job_card.py L1972–2007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1972-L2007) `JobCard.validate_later_operations`

---

<a id="e-mfg-wo-185"></a>

### E-MFG-WO-185 · Operation quantity including this card

`calculation` · trigger `called-by:sequence checks` · applies to Job Card · confidence high

Submitted non-corrective cards' completed total plus this card's completed quantity, rounded.

**Evidence** [job_card.py L2034–2042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2034-L2042) `JobCard.get_current_operation_completed_qty`

---

<a id="e-mfg-wo-186"></a>

### E-MFG-WO-186 · Maximum completable quantity

`calculation` · trigger `onload` · applies to Job Card · confidence high

None for corrective cards, without sequence or previous operations. Otherwise the smallest previous completed (manufactured, when tracked) quantity less this operation's use: completed including this card when tracked, else input used including losses. Can be negative.

**Formula**

used = submitted completed + submitted loss + this card's total_completed_qty

**Evidence** [job_card.py L2044–2060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2044-L2060) `JobCard.get_max_completable_qty`; [job_card.py L2062–2065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2062-L2065) `JobCard.get_operation_input_qty`

---

<a id="e-mfg-wo-187"></a>

### E-MFG-WO-187 · Input limited by previous operation

`validation` · trigger `submit` · applies to Job Card · confidence high

For sequenced, non-tracked, non-corrective cards: submitted completed and loss plus this card's completed and loss may not exceed the lowest previous completed quantity. If that previous operation is Completed and the excess is within this card's loss, the excess is deducted from the card's loss and `for_quantity`; otherwise submission is refused, suggesting a quantity.

**Refused when**

- Completed plus loss exceeds the previous operation's output.

**Formula**

excess = input + process_loss_qty - previous completed_qty

**Evidence** [job_card.py L2067–2104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2067-L2104) `JobCard.validate_input_from_previous_operations`

---

<a id="e-mfg-wo-188"></a>

### E-MFG-WO-188 · No changes after work order closes

`validation` · trigger `validate` · applies to Job Card, Work Order · confidence high

A card whose work order is Closed or Stopped cannot be saved; the same test feeds the form flag.

**Refused when**

- The work order is closed.

**Evidence** [job_card.py L2135–2137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2135-L2137) `JobCard.validate_work_order`; [job_card.py L2146–2153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2146-L2153) `JobCard.is_work_order_closed`

---

<a id="e-mfg-wo-189"></a>

### E-MFG-WO-189 · Employee list from time logs

`defaulting` · trigger `validate` · applies to Job Card · confidence high

The card's employee list is rebuilt on each validation as the distinct employees of its time logs, with completed quantity 0.

**Evidence** [job_card.py L2139–2144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2139-L2144) `JobCard.set_employees`

---

<a id="e-mfg-wo-190"></a>

### E-MFG-WO-190 · Setting a workstation status

`posting` · trigger `called-by:helpers` · applies to Job Card, Workstation · confidence high

The card's workstation status is set to the given value when a workstation exists.

**Evidence** [job_card.py L2155–2159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2155-L2159) `JobCard.update_status_in_workstation`

---

<a id="e-mfg-wo-191"></a>

### E-MFG-WO-191 · Workstation status from its cards

`state` · trigger `validate` · applies to Job Card, Workstation · confidence high

From draft, not Completed cards of the workstation (this card with its new status): Production if any is Work In Progress, else Idle if any is On Hold, else Off. Written only when changed, with a notification.

**Evidence** [job_card.py L2226–2245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2226-L2245) `JobCard.update_workstation_status`

---

<a id="e-mfg-wo-192"></a>

### E-MFG-WO-192 · Writing timer actions

`posting` · trigger `called-by:timer actions` · applies to Job Card, Job Card Time Log · confidence high

With no employee list and an end time, every open log with a start is closed with minutes, and quantity and loss when a quantity is supplied. Otherwise the per-employee routine runs. Totals are then recomputed (written directly if submitted) and the card saved.

**Evidence** [job_card.py L2161–2177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2161-L2177) `JobCard.add_time_logs`

---

<a id="e-mfg-wo-193"></a>

### E-MFG-WO-193 · Per employee log opening and closing

`posting` · trigger `called-by:timer actions` · applies to Job Card, Job Card Time Log · confidence high

With neither time but a quantity, the last log's quantity is replaced and status stored. With only a start, a log per employee (or one blank) is added and the card becomes Work In Progress. Otherwise each employee's open logs are closed with minutes and sub operation; the cycle's quantity and loss go only on the latest open log.

**Evidence** [job_card.py L2179–2217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2179-L2217) `JobCard.add_time_logs_for_employess`

---

<a id="e-mfg-wo-194"></a>

### E-MFG-WO-194 · Updating the latest log quantity

`posting` · trigger `called-by:completion` · applies to Job Card, Job Card Time Log · confidence high

The completed quantity of the last time log is overwritten and saved; nothing without logs.

**Evidence** [job_card.py L2219–2224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2219-L2224) `JobCard.update_latest_time_log_qty`

---

<a id="e-mfg-wo-195"></a>

### E-MFG-WO-195 · Starting a timer

`state` · trigger `whitelisted` · applies to Job Card · confidence high

Needs write permission, a draft, transferred materials and a card that is not paused. A single employee name is turned into a list. A second open log for the same employee is refused, then logs open at the given start (default now).

**Refused when**

- The card is paused.

**Evidence** [job_card.py L2247–2265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2247-L2265) `JobCard.start_timer`; [workstation.py L536–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L536-L552) `<module>`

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

---

<a id="e-mfg-wo-197"></a>

### E-MFG-WO-197 · Completing a job card: order of checks

`permission` · trigger `api:JobCard.complete_job_card` · applies to Job Card · confidence high

The completion action requires write permission on the Job Card. It then refuses cancelled or submitted cards, applies the raw material transfer check (`validate_transfer_qty`), refuses completion of a sub operation card that has no running time log, raises the card's For Quantity for the new cycle (`set_for_quantity`), and finally validates and books the quantities (`validate_complete_job_card_qty`). Each step runs only if the earlier ones did not refuse.

**Conditions**

- The workstation dashboard reaches this method through a generic update method that only allows a fixed list of job card actions and checks write permission

**Steps**

1. Check write permission.
2. Check the document status.
3. Check the raw material transfer.
4. Check for a running time log when sub operations exist.
5. Set the For Quantity of the cycle.
6. Validate and book the quantities.

**Porting notes**

- The method is a remotely callable document method, so its arguments arrive as untyped request values. The workstation dashboard converts a text `qty` to a number before calling it.

**Evidence** [job_card.py L2285–2298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2285-L2298) `JobCard.complete_job_card`

---

<a id="e-mfg-wo-198"></a>

### E-MFG-WO-198 · A cancelled or submitted job card cannot be processed

`validation` · trigger `called-by:JobCard.complete_job_card` · applies to Job Card · confidence high

Timer and completion actions are allowed only on a draft Job Card. A card with document status 2 (cancelled) is refused, and a card with document status 1 (submitted) is refused with its own message.

**Refused when**

- The job card is cancelled: the user is told a cancelled job card cannot be processed
- The job card is submitted: the user is told a submitted job card cannot be processed

**Porting notes**

- The same check guards the start, pause, resume and manual time log actions.

**Evidence** [job_card.py L2339–2344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2339-L2344) `JobCard.validate_docstatus`

---

<a id="e-mfg-wo-199"></a>

### E-MFG-WO-199 · Cycle For Quantity is added on top of the quantity already processed

`calculation` · trigger `called-by:JobCard.complete_job_card` · applies to Job Card · confidence high

The Qty to Manufacture entered in the completion dialog covers only the current cycle. If it is zero or missing, the card's For Quantity is left unchanged. Otherwise the new For Quantity is the quantity already processed plus the entered quantity, rounded to the field's precision. The processed quantity is the card's total completed quantity plus its process loss; when a sub operation is chosen it is that sub operation's completed quantity plus its process loss instead.

**Conditions**

- A nonzero cycle quantity was supplied

**Edge cases**

- When the chosen sub operation has processed less than the furthest sub operation, the For Quantity is not changed, because a lagging sub operation only works on quantity the card already took in.
- A sub operation name that matches no row of the card is treated as if no sub operation was chosen.

**Formula**

new for_quantity = round(processed + cycle for_quantity); processed = total_completed_qty + process_loss_qty, or the chosen sub operation's completed_qty + process_loss_qty

**Evidence** [job_card.py L2300–2313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2300-L2313) `JobCard.set_for_quantity`; [job_card.py L2315–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2315-L2316) `JobCard.get_sub_operation_processed_qty`; [job_card.py L2333–2337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2333-L2337) `JobCard.get_cycle_sub_operation`

**Tests cited** `TestJobCard.test_partial_sub_operation_cycles_keep_job_card_qty`, `TestJobCard.test_loss_of_lagging_sub_operation_does_not_grow_job_card_qty`, `TestJobCard.test_completion_keeps_process_loss_across_cycles`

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

**Evidence** [job_card.py L2346–2359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2346-L2359) `JobCard.validate_complete_job_card_qty`

**Tests cited** `TestJobCard.test_complete_job_card_qty_guards`, `TestJobCard.test_pending_qty_cannot_exceed_what_is_left`

---

<a id="e-mfg-wo-201"></a>

### E-MFG-WO-201 · Completed, pending and loss quantities must add up to the cycle quantity

`validation` · trigger `called-by:JobCard.validate_complete_job_card_qty` · applies to Job Card · confidence high

When a cycle For Quantity is supplied, the completed, pending and process loss quantities are each rounded to the precision of `total_completed_qty`, added, and compared with the rounded cycle quantity. A difference is refused unless it is an allowed overproduction. For the overproduction test the already processed quantity is added to both sides, and the loss considered is the card's existing process loss plus the cycle's loss. If no cycle For Quantity is supplied, this check is skipped.

**Conditions**

- A nonzero cycle For Quantity was supplied

**Refused when**

- The three quantities do not add up to the cycle quantity and the excess is not an allowed overproduction; the message lists all four quantities with the stock unit and, when overproduction is configured, adds how much may be completed

**Edge cases**

- The completion action of the workstation dashboard sends no cycle For Quantity, so this check does not apply to it.

**Formula**

required: round(qty) + round(pending_qty) + round(process_loss_qty) = round(for_quantity)

**Evidence** [job_card.py L2391–2422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2391-L2422) `JobCard.validate_completion_qty_split`; [job_card.py L2424–2428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2424-L2428) `JobCard.get_processed_qty`

**Tests cited** `TestJobCard.test_completion_past_qty_to_manufacture_is_blocked_without_overproduction`, `TestJobCard.test_overproduction_over_two_completion_cycles`

---

<a id="e-mfg-wo-202"></a>

### E-MFG-WO-202 · When a quantity above the card quantity counts as allowed overproduction

`validation` · trigger `called-by:JobCard.validate_completion_qty_split` · applies to Job Card · confidence high

An excess quantity is accepted as overproduction only if the card does not track semi finished goods, the cycle has no pending quantity, and there is no process loss. The accounted quantity, rounded to the precision of `total_completed_qty`, must be greater than the target quantity and not greater than the target plus the overproduction allowance. The allowance is the Overproduction Percentage For Work Order of Manufacturing Settings, read as zero when blank. The refusal hint states the largest completed quantity allowed for the cycle: target with allowance, less the already processed quantity.

**Conditions**

- No pending quantity and no process loss
- The job card does not track semi finished goods

**Settings**

- Manufacturing Settings `overproduction_percentage_for_work_order`: size of the allowance

**Formula**

allowed when round(target) &lt; round(accounted) &lt;= round(target + target * percentage / 100)

**Evidence** [job_card.py L398–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L398-L408) `JobCard.is_within_overproduction`; [job_card.py L389–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L389-L396) `JobCard.overproduction_percentage`; [job_card.py L1261–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1261-L1273) `JobCard.get_overproduction_hint`

**Tests cited** `TestJobCard.test_completion_within_overproduction_keeps_qty_to_manufacture`, `TestJobCard.test_completion_past_overproduction_is_blocked`, `TestJobCard.test_overproduction_is_blocked_with_pending_qty`, `TestJobCard.test_overproduction_is_blocked_with_process_loss`, `TestJobCard.test_overproduction_is_blocked_for_semi_finished_goods_job_card`

---

<a id="e-mfg-wo-203"></a>

### E-MFG-WO-203 · Booking the cycle: accumulate loss and recompute pending quantity

`calculation` · trigger `called-by:JobCard.validate_complete_job_card_qty` · applies to Job Card · confidence high

After the checks pass, the cycle's process loss is added to the card's Process Loss Qty (`process_loss_qty`) and the Pending Qty is recomputed. Without a sub operation, the pending quantity is simply the value entered for this cycle (zero when blank). With a sub operation, each sub operation's completed quantity is taken, the cycle's completed quantity is added to the chosen one, and the smallest of these is used: pending is For Quantity less that smallest value less the card's process loss, rounded to the precision of `pending_qty` and never below zero.

**Porting notes**

- A later validation of the card may recompute the process loss quantity; see the rule that owns `set_process_loss`.

**Formula**

pending_qty = max(round(for_quantity - min(completed per sub operation, chosen one plus cycle qty) - process_loss_qty), 0)

**Evidence** [job_card.py L2361–2362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2361-L2362) `JobCard.validate_complete_job_card_qty`; [job_card.py L2318–2331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2318-L2331) `JobCard.get_pending_qty_after_cycle`; [job_card.py L2333–2337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2333-L2337) `JobCard.get_cycle_sub_operation`

---

<a id="e-mfg-wo-204"></a>

### E-MFG-WO-204 · Booking the cycle quantity on time logs

`state` · trigger `called-by:JobCard.validate_complete_job_card_qty` · applies to Job Card · confidence medium

If an End Time is supplied and the card has an open time log, the open logs of the card's assigned employees are closed at that time with the cycle's completed quantity, process loss and sub operation. Otherwise no log is closed: the latest time log receives the completed quantity and the card is saved. In that second case, when an End Time was supplied and logs exist, the cycle quantity is added to the latest log's existing completed quantity and rounded to that field's precision; in all other cases the latest log's quantity is replaced by the entered quantity.

**Edge cases**

- With several open logs closed at once, only the latest open log receives the cycle quantity.
- If the card has no employees assigned, all open logs are closed and each receives the same completed quantity and process loss.
- The code also refreshes the Work Order if the card is already submitted, but this path cannot be reached because submitted cards are refused earlier.

**Open questions**

- The behaviour when neither a completed quantity nor an End Time is supplied was not established; the client dialog always sends a completed quantity.

**Evidence** [job_card.py L2364–2378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2364-L2378) `JobCard.validate_complete_job_card_qty`; [job_card.py L2442–2448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2442-L2448) `JobCard.get_completion_qty`; [job_card.py L2451–2452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2451-L2452) `JobCard.has_open_time_log`; [job_card.py L2161–2177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2161-L2177) `JobCard.add_time_logs`; [job_card.py L2179–2217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2179-L2217) `JobCard.add_time_logs_for_employess`; [job_card.py L2219–2224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2219-L2224) `JobCard.update_latest_time_log_qty`

**Tests cited** `TestJobCard.test_complete_job_card_without_end_time_keeps_earlier_cycles`, `TestJobCard.test_complete_job_card_without_end_time_with_two_operators`

---

<a id="e-mfg-wo-205"></a>

### E-MFG-WO-205 · Optional immediate submission and Manufacture entry after completion

`automation` · trigger `called-by:JobCard.validate_complete_job_card_qty` · applies to Job Card · confidence high

When the completion request asks for automatic submission (`auto_submit`), the Job Card is submitted right after the quantities are booked. If the card has no finished good, nothing more happens. If it has one, the semi finished goods Manufacture entry is created and submitted in the same request and the user is told the job card was completed.

**Porting notes**

- Submission of the card and creation of the Stock Entry belong to one request and should succeed or fail together.
- The workstation dashboard's completion action always asks for automatic submission.

**Evidence** [job_card.py L2380–2389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2380-L2389) `JobCard.validate_complete_job_card_qty`

---

<a id="e-mfg-wo-206"></a>

### E-MFG-WO-206 · A sub operation card needs a running time log to be completed with an End Time

`validation` · trigger `called-by:JobCard.complete_job_card` · applies to Job Card · confidence high

When an End Time is supplied and the Job Card has sub operations, at least one time log must have a From Time and no To Time. Otherwise completion is refused, because the quantity would land on the latest log, which may belong to another sub operation. Without an End Time or without sub operations the check is skipped.

**Refused when**

- The card has sub operations, an End Time is given and no time log is running; the user is told to start the job or add a time log with a From Time first

**Evidence** [job_card.py L2430–2440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2430-L2440) `JobCard.validate_sub_operation_has_open_time_log`

**Tests cited** `TestJobCard.test_sub_operation_completion_with_end_time_needs_open_time_log`

---

<a id="e-mfg-wo-207"></a>

### E-MFG-WO-207 · Manufacture entry for a semi finished good: guards and quantities

`integration` · trigger `api:JobCard.make_stock_entry_for_semi_fg_item` · applies to Job Card, Stock Entry · confidence high

Creating the Manufacture Stock Entry of a Job Card needs write permission on the card, create permission on Stock Entry, and a submitted card. The finished quantity of the entry is the card's quantity to produce (For Quantity less Pending Qty, rounded to the precision of `total_completed_qty`), less the Manufactured Qty, less the process loss already recorded by submitted Manufacture entries of this card. The entry's process loss is the card's process loss less that recorded loss, never below zero.

**Refused when**

- The job card is not submitted; the user is told to submit it before making its Manufacture entry

**Edge cases**

- This method does not itself refuse a zero or negative finished quantity; limits are left to the Stock Entry's own validation.

**Porting notes**

- The entry takes the card's skip transfer and backflush flags, work order, finished good, company, work in progress warehouse, target warehouse, semi finished good BOM and the Work Order's project.

**Formula**

finished qty = round(for_quantity - pending_qty) - manufactured_qty - recorded loss; entry loss = max(process_loss_qty - recorded loss, 0)

**Evidence** [job_card.py L2463–2488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2463-L2488) `JobCard.make_stock_entry_for_semi_fg_item`; [job_card.py L2657–2663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2657-L2663) `validate_job_card_submitted_for_manufacture`; [job_card.py L1801–1803](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1801-L1803) `JobCard.get_qty_to_produce`; [job_card.py L2454–2461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2454-L2461) `JobCard.get_consumed_process_loss`

**Tests cited** `TestJobCard.test_process_loss_booked_once_across_partial_entries`, `TestJobCard.test_semi_fg_produced_qty_across_split_job_cards`

---

<a id="e-mfg-wo-208"></a>

### E-MFG-WO-208 · Raw material rows of a job card Manufacture entry

`calculation` · trigger `called-by:JobCard.make_stock_entry_for_semi_fg_item` · applies to Job Card, Stock Entry · confidence high

The entry header uses the semi finished good BOM when one is set. Each raw material is taken from the work in progress warehouse, except that a card which skips material transfer and does not backflush from that warehouse uses the source warehouse on its own item row. The consumption basis is the BOM's `backflush_based_on`, else the Manufacturing Settings value. When the basis is not BOM and transfer is not skipped, the quantity is transferred less consumed and a negative result is refused; otherwise it is the required quantity times the entry's share of the card's For Quantity (at most 1), capped at required less consumed, and materials with nothing left are omitted.

**Settings**

- Manufacturing Settings `backflush_raw_materials_based_on`, overridden by the BOM's `backflush_based_on`

**Refused when**

- The consumed quantity of a material already exceeds the transferred quantity

**Edge cases**

- A card with a zero For Quantity uses a share of 1.
- Serial numbers and batches are picked from what was transferred when the basis is not BOM; when transfer is skipped, output of the previous operation is pulled in.

**Evidence** [stock_entry_type.py L87–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L87-L106) `ManufactureEntry.make_stock_entry`; [stock_entry_type.py L108–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L108-L119) `ManufactureEntry.prepare_source_warehouse`; [stock_entry_type.py L121–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L121-L169) `ManufactureEntry.add_raw_materials`; [stock_entry_type.py L171–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L171-L179) `ManufactureEntry.get_production_share`; [job_card.py L2472–2490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2472-L2490) `JobCard.make_stock_entry_for_semi_fg_item`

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

Any Manufacture entry for a Job Card requires the card to be submitted (document status 1). The check runs when the entry is created from the card and again when such an entry is itself submitted.

**Refused when**

- The job card is a draft or cancelled; the user is told to submit that job card before making its Manufacture entry

**Edge cases**

- On the Stock Entry side, corrective and subcontracted job cards are exempt, as is an update after submission.

**Evidence** [job_card.py L2657–2663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2657-L2663) `validate_job_card_submitted_for_manufacture`; [stock_entry.py L4777–4792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4777-L4792) `StockEntry.validate_job_card_pending_production`

---

<a id="e-mfg-wo-211"></a>

### E-MFG-WO-211 · On hand quantity map used for shortage detection

`calculation` · trigger `called-by:JobCard.get_material_shortages` · applies to Job Card · confidence high

To find material shortages, the system reads the actual quantity (`actual_qty`) from the stock balance record (Bin) for every combination of the item codes and source warehouses of the rows passed in. The result is keyed by item and warehouse, and a missing balance counts as zero later. With no rows, nothing is read and the result is empty.

**Evidence** [job_card.py L2515–2528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2515-L2528) `get_actual_qty_map`; [job_card.py L278–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L278-L287) `JobCard.get_material_shortages`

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

- The caller is the capacity overlap check of the job card, which counts the merged intervals.

**Evidence** [job_card.py L2609–2618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2609-L2618) `merge_time_logs_per_job_card`

**Tests cited** `TestJobCard.test_two_operators_on_one_card_take_one_workstation_slot`

---

<a id="e-mfg-wo-215"></a>

### E-MFG-WO-215 · Workstation minutes of a set of time logs count parallel work once

`calculation` · trigger `called-by:JobCard.set_time_for_child_table` · applies to Job Card · confidence high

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

**Evidence** [job_card.py L2621–2646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2621-L2646) `get_workstation_minutes`; [job_card.py L2861–2862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2861-L2862) `time_diff_in_minutes`; [job_card.py L1306–1309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1306-L1309) `JobCard.set_time_for_child_table`

**Tests cited** `TestJobCard.test_two_operators_on_one_job_charge_the_workstation_once`

---

<a id="e-mfg-wo-216"></a>

### E-MFG-WO-216 · Completed quantity of semi finished good cards includes subcontracted receipts

`calculation` · trigger `called-by:JobCard.update_work_order` · applies to Job Card, Work Order · confidence high

For work that tracks semi finished goods, the completed quantity of an operation is the sum over its job cards of the larger of Manufactured Qty and Total Completed Qty, rounded to the precision of the Work Order Operation field `completed_qty`. The reason is that a subcontracted job card records its output as manufactured quantity only.

**Conditions**

- The callers pass the submitted, non corrective job cards of the same work order operation

**Evidence** [job_card.py L2649–2654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2649-L2654) `get_semi_fg_completed_qty`; [job_card.py L1458–1468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1458-L1468) `JobCard.get_submitted_operation_job_cards`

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

**Evidence** [job_card.py L2673–2685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2673-L2685) `make_time_log`; [job_card.py L905–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L905-L938) `JobCard.add_time_log`

---

<a id="e-mfg-wo-218"></a>

### E-MFG-WO-218 · Work order operation rows offered for an operation name

`integration` · trigger `api:erpnext.manufacturing.doctype.job_card.job_card.get_operation_details` · applies to Job Card, Work Order · confidence high

When the operation of a Job Card changes, the client asks for the rows of the chosen Work Order that carry that operation. The caller needs read permission on the Work Order. The result lists each matching row's name and position; with no work order or no operation the result is empty. The client fills `operation_id` when exactly one row matches and asks the user to pick a row when there are several.

**Evidence** [job_card.py L2688–2697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2688-L2697) `get_operation_details`; [job_card.js L734–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L734-L776) `<module>`

---

<a id="e-mfg-wo-219"></a>

### E-MFG-WO-219 · Operation search of a job card is limited to the work order

`integration` · trigger `api:erpnext.manufacturing.doctype.job_card.job_card.get_operations` · applies to Job Card · confidence high

The operation field of a Job Card searches only the operations listed in the selected Work Order. Without a Work Order the user is asked to select one first and nothing is returned. With one, the caller needs read permission on it; the search matches the typed text anywhere in the operation name, returns distinct operations ordered by their row number, and is paged by the given start and page length.

**Evidence** [job_card.py L2700–2720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2700-L2720) `get_operations`

---

<a id="e-mfg-wo-220"></a>

### E-MFG-WO-220 · Material request from a job card

`integration` · trigger `api:erpnext.manufacturing.doctype.job_card.job_card.make_material_request` · applies to Job Card, Material Request · confidence high

A draft Material Request of type Material Transfer is mapped from a Job Card, carrying the card's name in `job_card` and each source row's name in `job_card_item`. The required quantity becomes the request quantity and the warehouse is the card's work in progress warehouse. A row is included only if its open quantity to request is above zero, unless Manufacturing Settings allows excess transfer on job cards.

**Conditions**

- The client shows the button for a saved, not cancelled card that needs material transfer and either still has material to request or allows excess transfer

**Settings**

- Manufacturing Settings `job_card_excess_transfer`: rows with nothing open are still offered

**Edge cases**

- The mapping does not itself check the document status of the job card.

**Evidence** [job_card.py L2723–2765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2723-L2765) `make_material_request`

**Tests cited** `TestJobCard.test_job_card_material_request_is_not_capped_with_excess_transfer`

---

<a id="e-mfg-wo-221"></a>

### E-MFG-WO-221 · Quantity proposed on each job card material request row

`calculation` · trigger `called-by:make_material_request` · applies to Job Card, Material Request · confidence high

For a normal request the proposed quantity starts as the row's required quantity. When the request is limited to shortages, only rows with a shortage are included and the proposed quantity is the shortage. In both cases, if the open quantity to request is above zero, the proposal is capped at that open quantity. If the open quantity is zero or less, which is possible only with excess transfer, the proposal is not capped.

**Formula**

qty = min(shortage or required_qty, open qty) when open qty &gt; 0

**Evidence** [job_card.py L2729–2734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2729-L2734) `make_material_request.update_item`; [job_card.py L2736–2739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2736-L2739) `make_material_request.can_request`; [job_card.py L2725–2727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2725-L2727) `make_material_request`; [job_card.py L2754–2758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2754-L2758) `make_material_request`

**Tests cited** `TestJobCard.test_job_card_material_request_prefills_only_pending_qty`, `TestJobCard.test_material_request_for_shortage_asks_only_missing_qty`, `TestJobCard.test_job_card_material_request_prefills_pending_qty_with_excess_transfer`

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

**Formula**

fg_completed_qty = max(for_quantity - transferred_qty, 0)

**Evidence** [job_card.py L2797–2819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2797-L2819) `make_stock_entry.set_missing_values`

**Tests cited** `TestJobCard.test_second_material_transfer_maps_only_pending_rows`

---

<a id="e-mfg-wo-225"></a>

### E-MFG-WO-225 · Rows of the job card material transfer entry

`calculation` · trigger `called-by:make_stock_entry` · applies to Job Card, Stock Entry · confidence high

A Job Card item becomes a transfer row only if its required quantity is above zero and, unless excess transfer on job cards is allowed, it is greater than the transferred quantity. The row moves from the item's source warehouse to the card's work in progress warehouse, with conversion factor 1 when none is set. Its quantity is required less transferred; if that is not positive, the full required quantity is proposed.

**Settings**

- Manufacturing Settings `job_card_excess_transfer`: fully transferred rows are offered again with their full required quantity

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

`report` · trigger `api:erpnext.manufacturing.doctype.job_card.job_card.get_job_details` · applies to Job Card · confidence high

The Job Card calendar shows one event per card that has at least one time log, spanning from its earliest From Time to its latest To Time. The list respects the caller's filters and record level permission conditions. The title joins the card name, work order and remarks that are present. The colour depends on status, with separate colours for Completed, Material Transferred, Partially Transferred and Work In Progress, and a default colour for all others.

**Edge cases**

- The requested start and end of the calendar window are accepted but not used to filter the events.
- Cards of any document status are included, subject to the filters.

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

`calculation` · trigger `called-by:make_stock_return_entry` · applies to Job Card, Stock Entry · confidence high

The return rows are the materials still available from this Job Card's transfers. For a return each row takes the whole available quantity, rounded up when the stock unit must be a whole number, with available batches or serial numbers, and rows that round to zero are skipped. Each row is linked back to the job card item with the same item code, or with the original item code for an alternative item.

**Edge cases**

- If the card lists the same item code twice, all return rows of that item point to the last such card row.

**Evidence** [job_card.py L2927–2935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2927-L2935) `make_stock_return_entry`; [stock_entry.py L5296–5348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5296-L5348) `StockEntry.add_transfered_raw_materials_in_items`

**Tests cited** `TestJobCard.test_return_components_within_job_card_transfer`

---

<a id="e-mfg-wo-230"></a>

### E-MFG-WO-230 · Creating a corrective job card

`automation` · trigger `api:erpnext.manufacturing.doctype.job_card.job_card.make_corrective_job_card` · applies to Job Card · confidence high

A new draft Job Card is copied from a source card, marked as corrective (`is_corrective_job_card`), linked back through `for_job_card`, and given the chosen corrective operation and the operation being corrected (`for_operation`). Completed, process loss and pending quantities are reset to zero, and time logs, employees, items and sub operations are cleared. Sub operations are then loaded from the corrective operation and required items are rebuilt from the Work Order.

**Conditions**

- The client offers the action on a submitted card that is not itself corrective and has no finished good

**Edge cases**

- The server method does not repeat those client conditions and performs no permission check of its own beyond what the document mapper applies.

**Evidence** [job_card.py L2945–2958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2945-L2958) `make_corrective_job_card.set_missing_values`; [job_card.py L2960–2975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2960-L2975) `make_corrective_job_card`; [job_card.py L410–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L410-L421) `JobCard.set_sub_operations`; [job_card.js L199–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L199-L202) `<module>`

**Tests cited** `TestJobCard.test_corrective_costing`, `TestJobCard.test_corrective_job_card_after_process_loss`

---

<a id="e-mfg-wo-231"></a>

### E-MFG-WO-231 · Job card timer list of a work order

`integration` · trigger `api:erpnext.manufacturing.doctype.job_card.timer.get_work_order_job_cards` · applies to Work Order, Job Card · confidence high

The Work Order form lists its job cards with timer controls. The caller needs read permission on the Work Order. The list is filtered to that order and, when search text is given, to cards whose name, operation, workstation or status contains it. The page starts at `start`, and the page length is forced between 1 and 100.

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

An open time log is a row of the card's time log table that has a From Time and no To Time. The open rows of all listed cards are read with their row number and start time and grouped by card.

**Evidence** [timer.py L132–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L132-L141) `get_open_time_logs`; [timer.py L156–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L156-L160) `group_by_parent`

---

<a id="e-mfg-wo-237"></a>

### E-MFG-WO-237 · Employees assigned to each listed card

`report` · trigger `called-by:attach_timer_summary` · applies to Job Card · confidence high

The employees shown on a timer row are those of the card's assigned employee table (`employee`), not those of its time logs. Rows without an employee are ignored and the names are listed in row order.

**Evidence** [timer.py L144–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L144-L153) `get_assigned_employees`

---

<a id="e-mfg-wo-238"></a>

### E-MFG-WO-238 · Grouping of child rows by their job card

`data-model` · trigger `called-by:get_open_time_logs` · applies to Job Card · confidence high

Child rows read for several job cards at once are grouped by their parent card, keeping the order in which they were returned. A card with no rows yields an empty list rather than an error.

**Evidence** [timer.py L156–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L156-L160) `group_by_parent`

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
