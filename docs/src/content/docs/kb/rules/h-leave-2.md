---
title: "H-LEAVE: rules 121 to 240"
description: "Rule catalogue for Leave management and holidays, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Leave management and holidays](/kb/hr/h-leave/). Source: `frappe/hrms` at `e1cfb4c16c63`.

<a id="h-leave-121"></a>

### H-LEAVE-121 · Mobile decision notification

`automation` · trigger `on_update` · applies to Leave Application · confidence high

Only when status changes to Approved or Rejected, resolve session user name and employee user from cache. Unless sender equals recipient, insert a linked PWA Notification ignoring permissions to the employee user naming the decision and actor.

**Conditions**

- Only when status changes to Approved or Rejected, resolve session user name and employee user from cache.
- Unless sender equals recipient, insert a linked PWA Notification ignoring permissions to the employee user naming the decision and actor.

**Steps**

1. Only when status changes to Approved or Rejected, resolve session user name and employee user from cache.
2. Unless sender equals recipient, insert a linked PWA Notification ignoring permissions to the employee user naming the decision and actor.

**Evidence** [leave_application.py L102–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L102-L104) `LeaveApplication.on_update`; [pwa_notifications.py L10–31](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L10-L31) `PWANotificationsMixin.notify_approval_status`; [pwa_notifications.py L52–58](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L52-L58) `<module>`; [pwa_notifications.py L69–73](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/mixins/pwa_notifications.py#L69-L73) `<module>`

---

<a id="h-leave-122"></a>

### H-LEAVE-122 · Submission gate

`state` · trigger `on_submit` · applies to Leave Application · confidence high

Reject Open or Cancelled status and require an approval or rejection decision. Then recheck future carry, process attendance, attempt employee notification if HR Settings `send_leave_notification` is enabled and request ledger creation.

**Conditions**

- Reject Open or Cancelled status and require an approval or rejection decision.
- Then recheck future carry, process attendance, attempt employee notification if HR Settings `send_leave_notification` is enabled and request ledger creation.

**Steps**

1. Reject Open or Cancelled status and require an approval or rejection decision.
2. Then recheck future carry, process attendance, attempt employee notification if HR Settings `send_leave_notification` is enabled and request ledger creation.

**Settings**

- Then recheck future carry, process attendance, attempt employee notification if HR Settings `send_leave_notification` is enabled and request ledger creation.

**Refused when**

- Reject Open or Cancelled status and require an approval or rejection decision.

**Porting notes**

- Related rules are [H-LEAVE-094](/kb/rules/h-leave-1/#h-leave-094), [H-LEAVE-130](/kb/rules/h-leave-2/#h-leave-130), [H-LEAVE-127](/kb/rules/h-leave-2/#h-leave-127), [H-LEAVE-134](/kb/rules/h-leave-2/#h-leave-134), [H-LEAVE-123](/kb/rules/h-leave-2/#h-leave-123).

**Evidence** [leave_application.py L106–117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L106-L117) `LeaveApplication.on_submit`

**Tests cited** `TestLeaveApplication.test_current_leave_on_submit`, `TestLeaveApplication.test_creation_of_leave_ledger_entry_on_submit`

---

<a id="h-leave-123"></a>

### H-LEAVE-123 · Backdated offset

`posting` · trigger `on_submit` · applies to Leave Application · confidence high

After ordinary posting look up the first submitted allocation end covering `posting_date` or today inclusively for employee and type without explicit order. If absent return before reload. If end precedes today and Leave Type disallows carry, post positive `total_leave_days` on that end as noncarry without checking expiry existence or approval again. Reload whenever an allocation was found.

**Conditions**

- After ordinary posting look up the first submitted allocation end covering `posting_date` or today inclusively for employee and type without explicit order.
- If absent return before reload.
- If end precedes today and Leave Type disallows carry, post positive `total_leave_days` on that end as noncarry without checking expiry existence or approval again.

**Steps**

1. After ordinary posting look up the first submitted allocation end covering `posting_date` or today inclusively for employee and type without explicit order.
2. If absent return before reload.
3. If end precedes today and Leave Type disallows carry, post positive `total_leave_days` on that end as noncarry without checking expiry existence or approval again.
4. Reload whenever an allocation was found.

**Settings**

- If end precedes today and Leave Type disallows carry, post positive `total_leave_days` on that end as noncarry without checking expiry existence or approval again.

**Edge cases**

- After ordinary posting look up the first submitted allocation end covering `posting_date` or today inclusively for employee and type without explicit order.
- If absent return before reload.
- If end precedes today and Leave Type disallows carry, post positive `total_leave_days` on that end as noncarry without checking expiry existence or approval again.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Positive application days | Cancel the linked posting. |

**Evidence** [leave_application.py L117–131](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L117-L131) `LeaveApplication.on_submit`; [leave_application.py L268–282](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L268-L282) `LeaveApplication.get_leave_allocation`

**Tests cited** `TestLeaveApplication.test_backdated_application_after_expiry`

---

<a id="h-leave-124"></a>

### H-LEAVE-124 · Cancellation status

`state` · trigger `before_cancel / on_discard` · applies to Leave Application · confidence high

Before cancellation set status to Cancelled in memory. Discard writes Cancelled directly to storage.

**Conditions**

- Before cancellation set status to Cancelled in memory.

**Steps**

1. Before cancellation set status to Cancelled in memory.
2. Discard writes Cancelled directly to storage.

**Evidence** [leave_application.py L133–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L133-L134) `LeaveApplication.before_cancel`; [leave_application.py L136–137](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L136-L137) `LeaveApplication.on_discard`

**Tests cited** `TestLeaveApplication.test_status_on_discard`

---

<a id="h-leave-125"></a>

### H-LEAVE-125 · Cancellation sequence

`state` · trigger `on_cancel` · applies to Leave Application · confidence high

Request ledger deletion, notify the employee only when HR Settings `send_leave_notification` is enabled, then cancel attendance and publish refreshes.

**Conditions**

- Request ledger deletion, notify the employee only when HR Settings `send_leave_notification` is enabled, then cancel attendance and publish refreshes.

**Settings**

- Request ledger deletion, notify the employee only when HR Settings `send_leave_notification` is enabled, then cancel attendance and publish refreshes.

**Porting notes**

- Related rules are [H-LEAVE-134](/kb/rules/h-leave-2/#h-leave-134), [H-LEAVE-127](/kb/rules/h-leave-2/#h-leave-127), [H-LEAVE-133](/kb/rules/h-leave-2/#h-leave-133), [H-LEAVE-126](/kb/rules/h-leave-2/#h-leave-126).

**Evidence** [leave_application.py L139–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L139-L146) `LeaveApplication.on_cancel`

**Tests cited** `TestLeaveApplication.test_creation_of_leave_ledger_entry_on_submit`

---

<a id="h-leave-126"></a>

### H-LEAVE-126 · Refresh leave resources

`automation` · trigger `on_update / on_cancel / after_delete` · applies to Leave Application · confidence high

On update, cancellation and after deletion publish after-commit resource refresh events for `hrms:my_leaves` targeting the cached employee user or session fallback, then `hrms:team_leaves` targeting the session user.

**Conditions**

- On update, cancellation and after deletion publish after-commit resource refresh events for `hrms:my_leaves` targeting the cached employee user or session fallback, then `hrms:team_leaves` targeting the session user.

**Edge cases**

- On update, cancellation and after deletion publish after-commit resource refresh events for `hrms:my_leaves` targeting the cached employee user or session fallback, then `hrms:team_leaves` targeting the session user.

**Evidence** [leave_application.py L151–154](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L151-L154) `LeaveApplication.publish_update`; [leave_application.py L148–149](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L148-L149) `LeaveApplication.after_delete`; [leave_application.py L102–104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L102-L104) `LeaveApplication.on_update`; [leave_application.py L144–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L144-L146) `LeaveApplication.on_cancel`; [__init__.py L9–15](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/__init__.py#L9-L15) `refetch_resource`

---

<a id="h-leave-127"></a>

### H-LEAVE-127 · Employee decision email

`automation` · trigger `on_submit / on_cancel` · applies to Leave Application · confidence high

On submission or cancellation with HR Settings `send_leave_notification` enabled, choose the first available employee `prefered_email`, `user_id`, `company_email` or `personal_email`. Skip without a recipient. Reload the application as template context and warn then stop if `leave_status_notification_template` is missing. Otherwise render subject and response_ and pass them with employee recipient mode to email delivery.

**Conditions**

- On submission or cancellation with HR Settings `send_leave_notification` enabled, choose the first available employee `prefered_email`, `user_id`, `company_email` or `personal_email`.
- Skip without a recipient.
- Reload the application as template context and warn then stop if `leave_status_notification_template` is missing.
- Otherwise render subject and response_ and pass them with employee recipient mode to email delivery.

**Steps**

1. On submission or cancellation with HR Settings `send_leave_notification` enabled, choose the first available employee `prefered_email`, `user_id`, `company_email` or `personal_email`.
2. Skip without a recipient.
3. Reload the application as template context and warn then stop if `leave_status_notification_template` is missing.
4. Otherwise render subject and response_ and pass them with employee recipient mode to email delivery.

**Settings**

- On submission or cancellation with HR Settings `send_leave_notification` enabled, choose the first available employee `prefered_email`, `user_id`, `company_email` or `personal_email`.

**Edge cases**

- Skip without a recipient.
- Reload the application as template context and warn then stop if `leave_status_notification_template` is missing.
- Otherwise render subject and response_ and pass them with employee recipient mode to email delivery.

**Porting notes**

- Related rules are [H-LEAVE-129](/kb/rules/h-leave-2/#h-leave-129).

**Evidence** [leave_application.py L686–712](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L686-L712) `LeaveApplication.notify_employee`; [__init__.py L49–62](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/__init__.py#L49-L62) `get_employee_email`; [leave_application.py L113–115](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L113-L115) `LeaveApplication.on_submit`; [leave_application.py L141–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L141-L143) `LeaveApplication.on_cancel`

---

<a id="h-leave-128"></a>

### H-LEAVE-128 · Approver email

`automation` · trigger `on_update` · applies to Leave Application · confidence high

On Open draft update with HR Settings `send_leave_notification` enabled and `leave_approver` present, load stored application data. If `leave_approval_notification_template` is missing, request configuration and stop. Otherwise render subject and response_ and pass them to email delivery for the approver.

**Conditions**

- On Open draft update with HR Settings `send_leave_notification` enabled and `leave_approver` present, load stored application data.
- If `leave_approval_notification_template` is missing, request configuration and stop.
- Otherwise render subject and response_ and pass them to email delivery for the approver.

**Steps**

1. On Open draft update with HR Settings `send_leave_notification` enabled and `leave_approver` present, load stored application data.
2. If `leave_approval_notification_template` is missing, request configuration and stop.
3. Otherwise render subject and response_ and pass them to email delivery for the approver.

**Settings**

- On Open draft update with HR Settings `send_leave_notification` enabled and `leave_approver` present, load stored application data.

**Edge cases**

- If `leave_approval_notification_template` is missing, request configuration and stop.
- Otherwise render subject and response_ and pass them to email delivery for the approver.

**Porting notes**

- Related rules are [H-LEAVE-129](/kb/rules/h-leave-2/#h-leave-129).

**Evidence** [leave_application.py L714–737](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L714-L737) `LeaveApplication.notify_leave_approver`; [leave_application.py L96–100](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L96-L100) `LeaveApplication.on_update`

---

<a id="h-leave-129"></a>

### H-LEAVE-129 · Email dispatch

`integration` · trigger `called-by:notify_employee / notify_leave_approver` · applies to Leave Application · confidence high

Send only for truthy integer `follow_via_email`. For a single nonemployee recipient use User email or original contact, leaving lists and employee addresses unchanged. Resolve session user email and full name, send from that email with supplied subject and message, show recipient on success and silently swallow `OutgoingEmailError`.

**Conditions**

- Send only for truthy integer `follow_via_email`.
- Resolve session user email and full name, send from that email with supplied subject and message, show recipient on success and silently swallow `OutgoingEmailError`.

**Steps**

1. Send only for truthy integer `follow_via_email`.
2. For a single nonemployee recipient use User email or original contact, leaving lists and employee addresses unchanged.
3. Resolve session user email and full name, send from that email with supplied subject and message, show recipient on success and silently swallow `OutgoingEmailError`.

**Settings**

- Delivery requires a truthy integer `follow_via_email` on the application.

**Edge cases**

- For a single nonemployee recipient use User email or original contact, leaving lists and employee addresses unchanged.

**Evidence** [leave_application.py L739–761](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L739-L761) `LeaveApplication.notify`

---

<a id="h-leave-130"></a>

### H-LEAVE-130 · Attendance calendar sweep

`state` · trigger `on_submit` · applies to Leave Application · confidence high

Only for Approved status, collect employee holiday dates if Leave Type excludes holidays. For every date inclusively formatted as year-month-day look up a noncancelled attendance by employee and date. On excluded holidays, ignore permissions on any existing record, cancel it if submitted and force delete it, then skip creation. For all other dates create or update attendance.

**Conditions**

- Only for Approved status, collect employee holiday dates if Leave Type excludes holidays.
- On excluded holidays, ignore permissions on any existing record, cancel it if submitted and force delete it, then skip creation.

**Steps**

1. Only for Approved status, collect employee holiday dates if Leave Type excludes holidays.
2. For every date inclusively formatted as year-month-day look up a noncancelled attendance by employee and date.
3. On excluded holidays, ignore permissions on any existing record, cancel it if submitted and force delete it, then skip creation.
4. For all other dates create or update attendance.

**Settings**

- Only for Approved status, collect employee holiday dates if Leave Type excludes holidays.

**Porting notes**

- Related rules are [H-LEAVE-252](/kb/rules/h-leave-3/#h-leave-252), [H-LEAVE-131](/kb/rules/h-leave-2/#h-leave-131), [H-LEAVE-132](/kb/rules/h-leave-2/#h-leave-132).

**Evidence** [leave_application.py L284–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L284-L315) `LeaveApplication.update_attendance`; [supplier_scorecard.py L214–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L214-L216) `daterange`

**Tests cited** `TestLeaveApplication.test_attendance_for_include_holidays`, `TestLeaveApplication.test_attendance_update_for_exclude_holidays`

---

<a id="h-leave-131"></a>

### H-LEAVE-131 · Rewrite attendance

`state` · trigger `on_submit` · applies to Leave Application · confidence high

On an included day of an Approved application, for an existing attendance set Half Day exactly when the populated half day date matches, otherwise On Leave. Directly store status, leave type and application link. Set `half_day_status` to Present for half days and null otherwise, and `modify_half_day_status` to one only when converting Absent to Half Day, zero otherwise.

**Conditions**

- The application is Approved and the date survives holiday exclusion.
- A noncancelled attendance exists for this employee and date.

**Steps**

1. For an existing attendance set Half Day exactly when the populated half day date matches, otherwise On Leave.
2. Directly store status, leave type and application link.
3. Set `half_day_status` to Present for half days and null otherwise, and `modify_half_day_status` to one only when converting Absent to Half Day, zero otherwise.

**Edge cases**

- For an existing attendance set Half Day exactly when the populated half day date matches, otherwise On Leave.
- Set `half_day_status` to Present for half days and null otherwise, and `modify_half_day_status` to one only when converting Absent to Half Day, zero otherwise.

**Evidence** [leave_application.py L317–335](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L317-L335) `LeaveApplication.create_or_update_attendance`; [leave_application.py L284–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L284-L315) `LeaveApplication.update_attendance`

**Tests cited** `TestLeaveApplication.test_overwrite_attendance`, `TestLeaveApplication.test_overwrite_half_day_attendance`, `TestLeaveApplication.test_modifying_attendance_when_half_day_exists_from_checkins`, `TestLeaveApplication.test_modifying_attendance_from_absent_to_half_day`, `TestLeaveApplication.test_half_day_status_for_two_half_leaves`

---

<a id="h-leave-132"></a>

### H-LEAVE-132 · Create attendance

`state` · trigger `on_submit` · applies to Leave Application · confidence high

On an included day of an Approved application, if no attendance exists on an included day, create it with employee, name, date, company, leave type and application. A matching populated half day date sets Half Day with Present remainder and modification flag one, otherwise use On Leave with null remainder and zero. Suppress validation, insert ignoring permissions and submit.

**Conditions**

- The application is Approved and the date survives holiday exclusion.
- No noncancelled attendance exists for this employee and date.

**Steps**

1. If no attendance exists on an included day, create it with employee, name, date, company, leave type and application.
2. A matching populated half day date sets Half Day with Present remainder and modification flag one, otherwise use On Leave with null remainder and zero.
3. Suppress validation, insert ignoring permissions and submit.

**Edge cases**

- If no attendance exists on an included day, create it with employee, name, date, company, leave type and application.
- A matching populated half day date sets Half Day with Present remainder and modification flag one, otherwise use On Leave with null remainder and zero.

**Evidence** [leave_application.py L317–320](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L317-L320) `LeaveApplication.create_or_update_attendance`; [leave_application.py L336–350](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L336-L350) `LeaveApplication.create_or_update_attendance`; [leave_application.py L284–315](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L284-L315) `LeaveApplication.update_attendance`

**Tests cited** `TestLeaveApplication.test_attendance_for_include_holidays`, `TestLeaveApplication.test_attendance_update_for_exclude_holidays`, `TestLeaveApplication.test_overwrite_attendance`

---

<a id="h-leave-133"></a>

### H-LEAVE-133 · Cancel attendance by interval

`state` · trigger `on_cancel` · applies to Leave Application · confidence high

Only for cancelled application document status, directly set document status to cancelled on every employee attendance below cancelled status within both dates inclusive marked On Leave or Half Day. No application link or type match is required and prior statuses are not restored.

**Conditions**

- Only for cancelled application document status, directly set document status to cancelled on every employee attendance below cancelled status within both dates inclusive marked On Leave or Half Day.
- No application link or type match is required and prior statuses are not restored.

**Steps**

1. Only for cancelled application document status, directly set document status to cancelled on every employee attendance below cancelled status within both dates inclusive marked On Leave or Half Day.
2. No application link or type match is required and prior statuses are not restored.

**Edge cases**

- No application link or type match is required and prior statuses are not restored.

**Porting notes**

- The cancellation query can change records associated with other applications. It does not run each attendance document’s cancellation lifecycle.

**Evidence** [leave_application.py L352–366](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L352-L366) `LeaveApplication.cancel_attendance`

---

<a id="h-leave-134"></a>

### H-LEAVE-134 · Select application posting path

`posting` · trigger `on_submit / on_cancel` · applies to Leave Application · confidence high

Skip submission postings unless Approved. For submission or cancellation, get carry expiry and unpaid flag. Prioritize a carry expiry split, otherwise split differing endpoint allocations when required. Otherwise use negative total days across the application with unpaid flag and employee holiday list at start via the last registered hook, defaulting to empty and requesting exceptions outside patches. Pass the submit choice through to creation or deletion.

**Conditions**

- Skip submission postings unless Approved.
- Prioritize a carry expiry split, otherwise split differing endpoint allocations when required.
- Otherwise use negative total days across the application with unpaid flag and employee holiday list at start via the last registered hook, defaulting to empty and requesting exceptions outside patches.

**Steps**

1. Skip submission postings unless Approved.
2. For submission or cancellation, get carry expiry and unpaid flag.
3. Prioritize a carry expiry split, otherwise split differing endpoint allocations when required.
4. Otherwise use negative total days across the application with unpaid flag and employee holiday list at start via the last registered hook, defaulting to empty and requesting exceptions outside patches.
5. Pass the submit choice through to creation or deletion.

**Edge cases**

- Prioritize a carry expiry split, otherwise split differing endpoint allocations when required.
- Otherwise use negative total days across the application with unpaid flag and employee holiday list at start via the last registered hook, defaulting to empty and requesting exceptions outside patches.

**Porting notes**

- Related rules are [H-LEAVE-138](/kb/rules/h-leave-2/#h-leave-138), [H-LEAVE-137](/kb/rules/h-leave-2/#h-leave-137), [H-LEAVE-092](/kb/rules/h-leave-1/#h-leave-092), [H-LEAVE-136](/kb/rules/h-leave-2/#h-leave-136), [H-LEAVE-240](/kb/rules/h-leave-2/#h-leave-240), [H-LEAVE-045](/kb/rules/h-leave-1/#h-leave-045).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Negative total days | Cancel the linked posting. |

**Evidence** [leave_application.py L763–792](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L763-L792) `LeaveApplication.create_leave_ledger_entry`; [employee.py L427–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L427-L431) `get_holiday_list_for_employee`

**Tests cited** `TestLeaveApplication.test_creation_of_leave_ledger_entry_on_submit`

---

<a id="h-leave-135"></a>

### H-LEAVE-135 · Gap between grants

`validation` · trigger `on_submit` · applies to Leave Application · confidence high

On submission requiring separate entries with both allocations present, refuse unless the first end plus one day equals the second start, identifying the nonadjacent grants. Cancellation bypasses this check.

**Conditions**

- The application is Approved for submission or the caller is cancelling.
- There is no carry expiry split and the endpoint allocations require separate entries.
- On submission requiring separate entries with both allocations present, refuse unless the first end plus one day equals the second start, identifying the nonadjacent grants.

**Refused when**

- On submission requiring separate entries with both allocations present, refuse unless the first end plus one day equals the second start, identifying the nonadjacent grants.

**Evidence** [leave_application.py L806–822](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L806-L822) `LeaveApplication.create_separate_ledger_entries`; [leave_application.py L763–792](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L763-L792) `LeaveApplication.create_leave_ledger_entry`

---

<a id="h-leave-136"></a>

### H-LEAVE-136 · Post across grants

`posting` · trigger `on_submit / on_cancel` · applies to Leave Application · confidence high

When splitting at a grant boundary, end the first segment at the start-side allocation end or one day before the end-side allocation starts if the first allocation is missing. Begin the second next day. Recount each segment using original half day inputs. For each nonzero result in order, send negative days, segment dates, unpaid flag and calendar at segment start or empty to creation or deletion, suppressing missing calendar exceptions in patches.

**Conditions**

- The application is Approved for submission or the caller is cancelling.
- There is no carry expiry split and the endpoint allocations require separate entries.
- When splitting at a grant boundary, end the first segment at the start-side allocation end or one day before the end-side allocation starts if the first allocation is missing.
- For each nonzero result in order, send negative days, segment dates, unpaid flag and calendar at segment start or empty to creation or deletion, suppressing missing calendar exceptions in patches.

**Steps**

1. When splitting at a grant boundary, end the first segment at the start-side allocation end or one day before the end-side allocation starts if the first allocation is missing.
2. Begin the second next day.
3. Recount each segment using original half day inputs.
4. For each nonzero result in order, send negative days, segment dates, unpaid flag and calendar at segment start or empty to creation or deletion, suppressing missing calendar exceptions in patches.

**Edge cases**

- When splitting at a grant boundary, end the first segment at the start-side allocation end or one day before the end-side allocation starts if the first allocation is missing.
- For each nonzero result in order, send negative days, segment dates, unpaid flag and calendar at segment start or empty to creation or deletion, suppressing missing calendar exceptions in patches.

**Porting notes**

- Related rules are [H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097), [H-LEAVE-240](/kb/rules/h-leave-2/#h-leave-240).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Negative chargeable days per segment | Cancel the linked posting. |

**Evidence** [leave_application.py L824–878](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L824-L878) `LeaveApplication.create_separate_ledger_entries`; [leave_application.py L763–792](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L763-L792) `LeaveApplication.create_leave_ledger_entry`

**Tests cited** `TestLeaveApplication.test_separate_leave_ledger_entry_for_boundary_applications`

---

<a id="h-leave-137"></a>

### H-LEAVE-137 · Post across carry expiry

`posting` · trigger `on_submit / on_cancel` · applies to Leave Application · confidence high

Recount start through expiry inclusive and, only if expiry differs from application end, next day through end, using original half day inputs. For each nonzero segment send negative days, dates, unpaid flag and calendar at segment start or empty to creation or deletion. Request calendar exceptions except in patches.

**Conditions**

- The application is Approved for submission or the caller is cancelling.
- A carry expiry falls in the application interval.
- Recount start through expiry inclusive and, only if expiry differs from application end, next day through end, using original half day inputs.
- For each nonzero segment send negative days, dates, unpaid flag and calendar at segment start or empty to creation or deletion.
- Request calendar exceptions except in patches.

**Steps**

1. Recount start through expiry inclusive and, only if expiry differs from application end, next day through end, using original half day inputs.
2. For each nonzero segment send negative days, dates, unpaid flag and calendar at segment start or empty to creation or deletion.
3. Request calendar exceptions except in patches.

**Edge cases**

- For each nonzero segment send negative days, dates, unpaid flag and calendar at segment start or empty to creation or deletion.

**Porting notes**

- Related rules are [H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097), [H-LEAVE-240](/kb/rules/h-leave-2/#h-leave-240).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Negative segment days | Cancel the linked posting. |

**Evidence** [leave_application.py L880–918](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L880-L918) `LeaveApplication.create_ledger_entry_for_intermediate_allocation_expiry`; [leave_application.py L763–792](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L763-L792) `LeaveApplication.create_leave_ledger_entry`

**Tests cited** `TestLeaveApplication.test_ledger_entry_creation_on_intermediate_allocation_expiry`

---

<a id="h-leave-138"></a>

### H-LEAVE-138 · Find carry expiry

`integration` · trigger `called-by:create_leave_ledger_entry / get_leave_balance_on` · applies to Leave Application · confidence high

Return one submitted carry allocation ledger end between supplied dates inclusive for the employee and type. Do not filter expiry status or specify ordering. Return empty string if absent.

**Conditions**

- Return empty string if absent.

**Steps**

1. Return one submitted carry allocation ledger end between supplied dates inclusive for the employee and type.
2. Do not filter expiry status or specify ordering.
3. Return empty string if absent.

**Edge cases**

- Return empty string if absent.

**Evidence** [leave_application.py L954–973](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L954-L973) `get_allocation_expiry_for_cf_leaves`

**Tests cited** `TestLeaveApplication.test_leave_details_with_application_across_cf_expiry`

---

<a id="h-leave-139"></a>

### H-LEAVE-139 · Allocation ledger membership

`integration` · trigger `called-by:get_leave_details / get_leave_balance_on` · applies to Leave Application · confidence high

Left join ledger transaction name independently to allocation and adjustment names. Include submitted nonexpired paid allocation or adjustment rows for the employee starting by the date, restricted to type if supplied. Noncarry rows must end on or after the date. For carry rows require ledger end inside either parent interval, either parent start by the date and either parent end on or after it. These three alternatives are independent.

**Conditions**

- Include submitted nonexpired paid allocation or adjustment rows for the employee starting by the date, restricted to type if supplied.
- Noncarry rows must end on or after the date.
- For carry rows require ledger end inside either parent interval, either parent start by the date and either parent end on or after it.

**Steps**

1. Left join ledger transaction name independently to allocation and adjustment names.
2. Include submitted nonexpired paid allocation or adjustment rows for the employee starting by the date, restricted to type if supplied.
3. Noncarry rows must end on or after the date.
4. For carry rows require ledger end inside either parent interval, either parent start by the date and either parent end on or after it.
5. These three alternatives are independent.

**Evidence** [leave_application.py L1107–1166](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1107-L1166) `get_leave_allocation_records`

**Tests cited** `TestLeaveApplication.test_get_leave_allocation_records`, `TestLeaveApplication.test_filtered_old_cf_entries_in_get_leave_allocation_records`

---

<a id="h-leave-140"></a>

### H-LEAVE-140 · Group grants

`calculation` · trigger `called-by:get_leave_details / get_leave_balance_on` · applies to Leave Application · confidence high

Group qualifying rows by employee and type. For each type retain minimum start, maximum end, employee and type, sum carry days as unused and noncarry days as new, and add floating values for total. Return an empty mapping if none.

**Conditions**

- For each type retain minimum start, maximum end, employee and type, sum carry days as unused and noncarry days as new, and add floating values for total.
- Return an empty mapping if none.

**Steps**

1. Group qualifying rows by employee and type.
2. For each type retain minimum start, maximum end, employee and type, sum carry days as unused and noncarry days as new, and add floating values for total.
3. Return an empty mapping if none.

**Edge cases**

- Return an empty mapping if none.

**Formula**

`total_leaves_allocated` = floating `cf_leaves` + floating `new_leaves`

**Evidence** [leave_application.py L1113–1132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1113-L1132) `get_leave_allocation_records`; [leave_application.py L1162–1183](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1162-L1183) `get_leave_allocation_records`

**Tests cited** `TestLeaveApplication.test_get_leave_allocation_records`, `TestLeaveApplication.test_filtered_old_cf_entries_in_get_leave_allocation_records`

---

<a id="h-leave-141"></a>

### H-LEAVE-141 · Balance horizons

`calculation` · trigger `api:hrms.hr.doctype.leave_application.leave_application.get_leave_balance_on` · applies to Leave Application · confidence high

Check leave access and default missing `to_date` to today. Fetch allocation by employee, date and type or use an empty record. End usage at allocation end only with a record and truthy integer `consider_all_leaves_in_the_allocation_period`, otherwise at query date. Look up carry expiry from allocation start through `to_date`, then signed usage and manual expiry from allocation start through the usage horizon. Compute remaining amounts and return both only for `for_consumption`, otherwise just `leave_balance`. An absent allocation still proceeds to the usage queries with missing allocation bounds.

**Conditions**

- Check leave access and default missing `to_date` to today.
- End usage at allocation end only with a record and truthy integer `consider_all_leaves_in_the_allocation_period`, otherwise at query date.
- Compute remaining amounts and return both only for `for_consumption`, otherwise just `leave_balance`.

**Steps**

1. Check leave access and default missing `to_date` to today.
2. Fetch allocation by employee, date and type or use an empty record.
3. End usage at allocation end only with a record and truthy integer `consider_all_leaves_in_the_allocation_period`, otherwise at query date.
4. Look up carry expiry from allocation start through `to_date`, then signed usage and manual expiry from allocation start through the usage horizon.
5. Compute remaining amounts and return both only for `for_consumption`, otherwise just `leave_balance`.
6. An absent allocation still proceeds to the usage queries with missing allocation bounds.

**Edge cases**

- Check leave access and default missing `to_date` to today.
- Fetch allocation by employee, date and type or use an empty record.
- End usage at allocation end only with a record and truthy integer `consider_all_leaves_in_the_allocation_period`, otherwise at query date.
- Compute remaining amounts and return both only for `for_consumption`, otherwise just `leave_balance`.
- An absent allocation still proceeds to the usage queries with missing allocation bounds.

**Porting notes**

- Related rules are [H-LEAVE-115](/kb/rules/h-leave-1/#h-leave-115), [H-LEAVE-139](/kb/rules/h-leave-2/#h-leave-139), [H-LEAVE-140](/kb/rules/h-leave-2/#h-leave-140), [H-LEAVE-138](/kb/rules/h-leave-2/#h-leave-138), [H-LEAVE-143](/kb/rules/h-leave-2/#h-leave-143), [H-LEAVE-144](/kb/rules/h-leave-2/#h-leave-144), [H-LEAVE-145](/kb/rules/h-leave-2/#h-leave-145), [H-LEAVE-142](/kb/rules/h-leave-2/#h-leave-142), [H-LEAVE-147](/kb/rules/h-leave-2/#h-leave-147), [H-LEAVE-148](/kb/rules/h-leave-2/#h-leave-148).

**Formula**

result = remaining balance using usage horizon and separate expiry horizon

**Evidence** [leave_application.py L1056–1104](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1056-L1104) `get_leave_balance_on`

**Tests cited** `TestLeaveAdjustment.test_back_dated_leave_adjustment`, `TestLeaveApplication.test_leave_balance_near_allocaton_expiry`, `TestLeaveApplication.test_leave_application_creation_after_expiry`, `TestLeaveApplication.test_leave_balance_when_allocation_is_expired_manually`, `TestLeaveApplication.test_backdated_application_after_expiry`

---

<a id="h-leave-142"></a>

### H-LEAVE-142 · Early ordinary expiry

`calculation` · trigger `called-by:get_leave_balance_on` · applies to Leave Application · confidence high

Find submitted expired noncarry allocation ledger rows for employee and type starting at or after the lower bound and ending strictly before the usage horizon. Take the first signed value without explicit ordering, or zero if absent.

**Conditions**

- Find submitted expired noncarry allocation ledger rows for employee and type starting at or after the lower bound and ending strictly before the usage horizon.
- Take the first signed value without explicit ordering, or zero if absent.

**Steps**

1. Find submitted expired noncarry allocation ledger rows for employee and type starting at or after the lower bound and ending strictly before the usage horizon.
2. Take the first signed value without explicit ordering, or zero if absent.

**Edge cases**

- Take the first signed value without explicit ordering, or zero if absent.

**Formula**

manual expiry = first qualifying leaves or zero

**Evidence** [leave_application.py L1251–1269](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1251-L1269) `get_manually_expired_leaves`

**Tests cited** `TestLeaveApplication.test_leave_balance_when_allocation_is_expired_manually`, `TestLeaveApplication.test_backdated_application_after_expiry`

---

<a id="h-leave-143"></a>

### H-LEAVE-143 · Usage row selection

`integration` · trigger `called-by:get_leaves_for_period` · applies to Leave Application · confidence high

Retrieve submitted ledger rows for employee and type with negative days or expiry flag and either endpoint within the range or strict enclosure. Include dates, signed days, transaction identifiers, holiday list and carry and expiry flags. No explicit sort or limit applies.

**Conditions**

- Retrieve submitted ledger rows for employee and type with negative days or expiry flag and either endpoint within the range or strict enclosure.
- No explicit sort or limit applies.

**Steps**

1. Retrieve submitted ledger rows for employee and type with negative days or expiry flag and either endpoint within the range or strict enclosure.
2. Include dates, signed days, transaction identifiers, holiday list and carry and expiry flags.
3. No explicit sort or limit applies.

**Edge cases**

- Retrieve submitted ledger rows for employee and type with negative days or expiry flag and either endpoint within the range or strict enclosure.
- No explicit sort or limit applies.

**Evidence** [leave_application.py L1352–1380](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1352-L1380) `get_leave_entries`

---

<a id="h-leave-144"></a>

### H-LEAVE-144 · Stored usage

`calculation` · trigger `called-by:get_leave_balance_on / get_leave_details / get_new_and_cf_leaves_taken / expire_carried_forward_allocation / set_leave_balance` · applies to Leave Application · confidence high

Start signed days at zero. For wholly contained rows including endpoints add stored encashments and applications. Include contained expired allocation amounts only when `skip_expired_leaves` is false, default true. Other transaction types contribute nothing.

**Conditions**

- Include contained expired allocation amounts only when `skip_expired_leaves` is false, default true.

**Steps**

1. Start signed days at zero.
2. For wholly contained rows including endpoints add stored encashments and applications.
3. Include contained expired allocation amounts only when `skip_expired_leaves` is false, default true.
4. Other transaction types contribute nothing.

**Edge cases**

- Start signed days at zero.

**Formula**

usage = stored contributions + partial application contributions

**Evidence** [leave_application.py L1290–1320](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1290-L1320) `get_leaves_for_period`; [leave_application.py L1349–1349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1349-L1349) `get_leaves_for_period`

**Tests cited** `TestLeaveApplication.test_leave_details_with_expired_cf_leaves`, `TestLeaveEncashment.test_unused_leaves_after_leave_encashment_for_carry_forwarding_leave_type`, `TestLeaveEncashment.test_leave_expiry_after_leave_encashment_for_non_carry_forwarding_leave_type`

---

<a id="h-leave-145"></a>

### H-LEAVE-145 · Partial usage

`calculation` · trigger `called-by:get_leave_balance_on / get_leave_details / get_balance_details / get_new_and_cf_leaves_taken / expire_carried_forward_allocation / LeaveEncashment.set_leave_balance` · applies to Leave Application · confidence high

For applications extending beyond either boundary clip to the intersection. If signed days have a fractional part, enable half day and retrieve the original half day date by transaction name, otherwise use no half day. Subtract recomputed chargeable days with the stored holiday list argument from the signed accumulator. The recount omits an application access reference and the list argument is unused by [H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097).

**Conditions**

- If signed days have a fractional part, enable half day and retrieve the original half day date by transaction name, otherwise use no half day.
- Subtract recomputed chargeable days with the stored holiday list argument from the signed accumulator.

**Steps**

1. For applications extending beyond either boundary clip to the intersection.
2. If signed days have a fractional part, enable half day and retrieve the original half day date by transaction name, otherwise use no half day.
3. Subtract recomputed chargeable days with the stored holiday list argument from the signed accumulator.
4. The recount omits an application access reference and the list argument is unused by [H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097).

**Edge cases**

- If signed days have a fractional part, enable half day and retrieve the original half day date by transaction name, otherwise use no half day.
- The recount omits an application access reference and the list argument is unused by [H-LEAVE-097](/kb/rules/h-leave-1/#h-leave-097).

**Formula**

contribution = −chargeable days on intersection

**Evidence** [leave_application.py L1316–1349](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1316-L1349) `get_leaves_for_period`

**Tests cited** `TestLeaveApplication.test_leave_details_with_application_across_cf_expiry`, `TestLeaveApplication.test_leave_details_with_application_across_cf_expiry_2`

---

<a id="h-leave-146"></a>

### H-LEAVE-146 · Consume carry first

`calculation` · trigger `called-by:get_remaining_leaves` · applies to Leave Application · confidence high

Compute signed usage from allocation start through carry expiry and separately from next day through allocation end. If absolute first usage exceeds unused days, deduct excess from second usage and replace first usage with negative unused days. Return new usage then carry usage.

**Conditions**

- If absolute first usage exceeds unused days, deduct excess from second usage and replace first usage with negative unused days.

**Steps**

1. Compute signed usage from allocation start through carry expiry and separately from next day through allocation end.
2. If absolute first usage exceeds unused days, deduct excess from second usage and replace first usage with negative unused days.
3. Return new usage then carry usage.

**Edge cases**

- If absolute first usage exceeds unused days, deduct excess from second usage and replace first usage with negative unused days.

**Porting notes**

- Related rules are [H-LEAVE-143](/kb/rules/h-leave-2/#h-leave-143), [H-LEAVE-144](/kb/rules/h-leave-2/#h-leave-144), [H-LEAVE-145](/kb/rules/h-leave-2/#h-leave-145).

**Formula**

excess = max(absolute early usage − `unused_leaves`, zero)

**Evidence** [leave_application.py L1272–1287](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1272-L1287) `get_new_and_cf_leaves_taken`

**Tests cited** `TestLeaveApplication.test_leave_details_with_expired_cf_leaves`, `TestLeaveApplication.test_leave_details_with_application_across_cf_expiry`, `TestLeaveApplication.test_leave_details_with_application_across_cf_expiry_2`

---

<a id="h-leave-147"></a>

### H-LEAVE-147 · Split balance

`calculation` · trigger `called-by:get_leave_balance_on` · applies to Leave Application · confidence high

When carry expiry and unused days are both truthy, use split usage. After expiry set both carry components to zero. Otherwise add signed early usage to floating unused days and cap only positive consumable carry at inclusive days to expiry. Add each carry component separately to floating new days plus signed new usage and manual expiry.

**Conditions**

- When carry expiry and unused days are both truthy, use split usage.
- After expiry set both carry components to zero.
- Otherwise add signed early usage to floating unused days and cap only positive consumable carry at inclusive days to expiry.

**Steps**

1. When carry expiry and unused days are both truthy, use split usage.
2. After expiry set both carry components to zero.
3. Otherwise add signed early usage to floating unused days and cap only positive consumable carry at inclusive days to expiry.
4. Add each carry component separately to floating new days plus signed new usage and manual expiry.

**Edge cases**

- After expiry set both carry components to zero.
- Otherwise add signed early usage to floating unused days and cap only positive consumable carry at inclusive days to expiry.

**Porting notes**

- Related rules are [H-LEAVE-146](/kb/rules/h-leave-2/#h-leave-146).

**Formula**

display = new + new usage + carry + manual expiry. Preliminary consumption substitutes capped carry.

**Evidence** [leave_application.py L1218–1240](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1218-L1240) `get_remaining_leaves`; [leave_application.py L1210–1216](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1210-L1216) `get_remaining_leaves._get_remaining_leaves`

**Tests cited** `TestLeaveApplication.test_leave_details_with_expired_cf_leaves`, `TestLeaveApplication.test_leave_details_with_application_across_cf_expiry`, `TestLeaveApplication.test_leave_details_with_application_across_cf_expiry_2`, `TestLeaveApplication.test_leave_details_with_application_after_cf_expiry`

---

<a id="h-leave-148"></a>

### H-LEAVE-148 · Final consumption cap

`calculation` · trigger `called-by:get_leave_balance_on` · applies to Leave Application · confidence high

Without both carry inputs use floating total plus signed usage and manual expiry for both balances. In either branch cap positive preliminary consumption at inclusive days from query date to allocation end. Leave zero and negative values unchanged and return displayed and consumable balances separately.

**Conditions**

- Without both carry inputs use floating total plus signed usage and manual expiry for both balances.

**Steps**

1. Without both carry inputs use floating total plus signed usage and manual expiry for both balances.
2. In either branch cap positive preliminary consumption at inclusive days from query date to allocation end.
3. Leave zero and negative values unchanged and return displayed and consumable balances separately.

**Edge cases**

- Without both carry inputs use floating total plus signed usage and manual expiry for both balances.
- Leave zero and negative values unchanged and return displayed and consumable balances separately.

**Formula**

consumption = min(positive preliminary balance, end − date + 1), otherwise preliminary balance

**Evidence** [leave_application.py L1241–1248](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1241-L1248) `get_remaining_leaves`; [leave_application.py L1210–1216](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1210-L1216) `get_remaining_leaves._get_remaining_leaves`

**Tests cited** `TestLeaveApplication.test_leave_balance_near_allocaton_expiry`, `TestLeaveApplication.test_leave_balance_when_allocation_is_expired_manually`

---

<a id="h-leave-149"></a>

### H-LEAVE-149 · Pending days

`calculation` · trigger `called-by:get_leave_details` · applies to Leave Application · confidence high

Sum full `total_leave_days` for Open applications of employee and type with either endpoint in the inclusive interval. Do not filter document status or clip days. A strictly enclosing application is missed. Return zero for a falsy sum.

**Conditions**

- Sum full `total_leave_days` for Open applications of employee and type with either endpoint in the inclusive interval.

**Steps**

1. Sum full `total_leave_days` for Open applications of employee and type with either endpoint in the inclusive interval.
2. Do not filter document status or clip days.
3. A strictly enclosing application is missed.
4. Return zero for a falsy sum.

**Edge cases**

- Return zero for a falsy sum.

**Formula**

pending = sum of matching totals

**Evidence** [leave_application.py L1186–1199](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1186-L1199) `get_leaves_pending_approval_for_period`

**Tests cited** `TestLeaveApplication.test_get_leave_details_for_dashboard`

---

<a id="h-leave-150"></a>

### H-LEAVE-150 · Approved days in a window

`calculation` · trigger `called-by:validate_against_leave_applications` · applies to Leave Application · confidence high

Select submitted Approved employee applications overlapping inclusively including enclosure, filtering type only when provided. Add stored totals for contained applications. For partial matches clip both bounds and add chargeable days using the supplied type and no half day arguments. Start at zero. If the type filter is absent, the partial recount receives that absent type rather than the row’s type.

**Conditions**

- Select submitted Approved employee applications overlapping inclusively including enclosure, filtering type only when provided.
- For partial matches clip both bounds and add chargeable days using the supplied type and no half day arguments.

**Steps**

1. Select submitted Approved employee applications overlapping inclusively including enclosure, filtering type only when provided.
2. Add stored totals for contained applications.
3. For partial matches clip both bounds and add chargeable days using the supplied type and no half day arguments.
4. Start at zero.
5. If the type filter is absent, the partial recount receives that absent type rather than the row’s type.

**Edge cases**

- For partial matches clip both bounds and add chargeable days using the supplied type and no half day arguments.
- Start at zero.
- If the type filter is absent, the partial recount receives that absent type rather than the row’s type.

**Formula**

approved = contained totals + recomputed partial days

**Evidence** [leave_application.py L1522–1564](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1522-L1564) `get_approved_leaves_for_period`

**Tests cited** `TestLeaveAllocation.test_validation_against_leave_application_after_submit`

---

<a id="h-leave-151"></a>

### H-LEAVE-151 · Balance breakdown

`report` · trigger `api:hrms.hr.doctype.leave_application.leave_application.get_leave_details` · applies to Leave Application · confidence high

After access checking get allocations on the requested date. For each type use allocation end and full-period balance unless `for_salary_slip` selects requested date and disables full-period usage. From allocation start to that endpoint negate signed usage for taken and compute pending separately. Subtract remaining and taken from allocated for expiry. Return total, positive expiry or zero, taken, pending and remaining rounded independently at integer System Settings `float_precision` or 2.

**Conditions**

- After access checking get allocations on the requested date.
- For each type use allocation end and full-period balance unless `for_salary_slip` selects requested date and disables full-period usage.

**Steps**

1. After access checking get allocations on the requested date.
2. For each type use allocation end and full-period balance unless `for_salary_slip` selects requested date and disables full-period usage.
3. From allocation start to that endpoint negate signed usage for taken and compute pending separately.
4. Subtract remaining and taken from allocated for expiry.
5. Return total, positive expiry or zero, taken, pending and remaining rounded independently at integer System Settings `float_precision` or 2.

**Settings**

- Return total, positive expiry or zero, taken, pending and remaining rounded independently at integer System Settings `float_precision` or 2.

**Edge cases**

- Return total, positive expiry or zero, taken, pending and remaining rounded independently at integer System Settings `float_precision` or 2.

**Porting notes**

- Related rules are [H-LEAVE-115](/kb/rules/h-leave-1/#h-leave-115), [H-LEAVE-141](/kb/rules/h-leave-2/#h-leave-141), [H-LEAVE-149](/kb/rules/h-leave-2/#h-leave-149).

**Formula**

expired = max(total − remaining − taken, zero)

**Evidence** [leave_application.py L1009–1043](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1009-L1043) `get_leave_details`

**Tests cited** `TestLeaveApplication.test_get_leave_details_for_dashboard`, `TestLeaveApplication.test_leave_details_with_expired_cf_leaves`, `TestLeaveApplication.test_leave_details_with_application_across_cf_expiry`

---

<a id="h-leave-152"></a>

### H-LEAVE-152 · Dashboard choices

`integration` · trigger `api:hrms.hr.doctype.leave_application.leave_application.get_leave_details` · applies to Leave Application · confidence high

Return the per-type allocation mapping with the employee’s resolved approver and a permission-filtered list of unpaid Leave Type names.

**Conditions**

- Return the per-type allocation mapping with the employee’s resolved approver and a permission-filtered list of unpaid Leave Type names.

**Settings**

- Return the per-type allocation mapping with the employee’s resolved approver and a permission-filtered list of unpaid Leave Type names.

**Evidence** [leave_application.py L1045–1052](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1045-L1052) `get_leave_details`

**Tests cited** `TestLeaveApplication.test_get_leave_details_for_dashboard`

---

<a id="h-leave-153"></a>

### H-LEAVE-153 · Calendar composition

`report` · trigger `api:hrms.hr.doctype.leave_application.leave_application.get_events` · applies to Leave Application · confidence high

Decode filters as JSON even though the argument defaults to null. Resolve employee and company by session user or use blank employee and Global Defaults `default_company`. For Employee role first add department leave, then for everyone add filtered leave, blocks and holidays in that order.

**Steps**

1. Decode filters as JSON even though the argument defaults to null.
2. Resolve employee and company by session user or use blank employee and Global Defaults `default_company`.
3. For Employee role first add department leave, then for everyone add filtered leave, blocks and holidays in that order.

**Porting notes**

- Absent or malformed serialized filters can fail decoding.
- Related rules are [H-LEAVE-154](/kb/rules/h-leave-2/#h-leave-154), [H-LEAVE-155](/kb/rules/h-leave-2/#h-leave-155), [H-LEAVE-156](/kb/rules/h-leave-2/#h-leave-156), [H-LEAVE-157](/kb/rules/h-leave-2/#h-leave-157).

**Evidence** [leave_application.py L1403–1427](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1403-L1427) `get_events`

**Tests cited** `TestLeaveApplication.test_calendar_shows_other_employees_leaves_only_to_permitted_users`, `TestLeaveApplication.test_calendar_applies_list_view_filters`

---

<a id="h-leave-154"></a>

### H-LEAVE-154 · Department calendar

`permission` · trigger `called-by:get_events` · applies to Leave Application · confidence high

Only with a department, list visible employee names in the same department and company. Add leave restricted to those names and bypass leave permissions only per integer HR Settings `show_leaves_of_all_department_members_in_calendar`, default off.

**Conditions**

- Only with a department, list visible employee names in the same department and company.
- Add leave restricted to those names and bypass leave permissions only per integer HR Settings `show_leaves_of_all_department_members_in_calendar`, default off.

**Steps**

1. Only with a department, list visible employee names in the same department and company.
2. Add leave restricted to those names and bypass leave permissions only per integer HR Settings `show_leaves_of_all_department_members_in_calendar`, default off.

**Settings**

- Add leave restricted to those names and bypass leave permissions only per integer HR Settings `show_leaves_of_all_department_members_in_calendar`, default off.

**Evidence** [leave_application.py L1430–1439](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1430-L1439) `add_department_leaves`; [hr_settings.json L97–102](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L97-L102) `<module>`

**Tests cited** `TestLeaveApplication.test_calendar_shows_other_employees_leaves_only_to_permitted_users`

---

<a id="h-leave-155"></a>

### H-LEAVE-155 · Calendar application events

`report` · trigger `called-by:get_events / add_department_leaves` · applies to Leave Application · confidence high

Extend supplied filters or a fresh list with inclusive overlap, Approved or Open status and document status below two. Query visible applications unless permission bypass requested. Emit unique whole event objects with name, dates, color, document status, type and all-day flag, replacing employee name and leave type fields with a combined title.

**Conditions**

- Extend supplied filters or a fresh list with inclusive overlap, Approved or Open status and document status below two.
- Query visible applications unless permission bypass requested.
- Emit unique whole event objects with name, dates, color, document status, type and all-day flag, replacing employee name and leave type fields with a combined title.

**Steps**

1. Extend supplied filters or a fresh list with inclusive overlap, Approved or Open status and document status below two.
2. Query visible applications unless permission bypass requested.
3. Emit unique whole event objects with name, dates, color, document status, type and all-day flag, replacing employee name and leave type fields with a combined title.

**Evidence** [leave_application.py L1442–1474](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1442-L1474) `add_leaves`

**Tests cited** `TestLeaveApplication.test_calendar_shows_other_employees_leaves_only_to_permitted_users`, `TestLeaveApplication.test_calendar_applies_list_view_filters`

---

<a id="h-leave-156"></a>

### H-LEAVE-156 · Calendar block events

`report` · trigger `called-by:get_events` · applies to Leave Application · confidence high

For all applicable lists ignoring exemptions and type restrictions, append one all-day block per returned row on its date. Use reason in title and an underscore followed by a counter starting at zero as name.

**Conditions**

- For all applicable lists ignoring exemptions and type restrictions, append one all-day block per returned row on its date.

**Steps**

1. For all applicable lists ignoring exemptions and type restrictions, append one all-day block per returned row on its date.
2. Use reason in title and an underscore followed by a counter starting at zero as name.

**Edge cases**

- Use reason in title and an underscore followed by a counter starting at zero as name.

**Evidence** [leave_application.py L1477–1492](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1477-L1492) `add_block_dates`

---

<a id="h-leave-157"></a>

### H-LEAVE-157 · Calendar holidays

`report` · trigger `called-by:get_events` · applies to Leave Application · confidence high

Retrieve employee holidays for the range with missing list errors suppressed. Append each as an all-day Holiday using its name, date at both ends and string description in the title.

**Conditions**

- Retrieve employee holidays for the range with missing list errors suppressed.

**Steps**

1. Retrieve employee holidays for the range with missing list errors suppressed.
2. Append each as an all-day Holiday using its name, date at both ends and string description in the title.

**Edge cases**

- Retrieve employee holidays for the range with missing list errors suppressed.

**Porting notes**

- Related rules are [H-LEAVE-252](/kb/rules/h-leave-3/#h-leave-252).

**Evidence** [leave_application.py L1495–1508](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1495-L1508) `add_holidays`

---

<a id="h-leave-158"></a>

### H-LEAVE-158 · Application date index

`data-model` · trigger `on_doctype_update` · applies to Leave Application · confidence high

On schema update index employee, start and end in that order for Leave Application.

**Conditions**

- On schema update index employee, start and end in that order for Leave Application.

**Evidence** [leave_application.py L1586–1587](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.py#L1586-L1587) `on_doctype_update`

---

<a id="h-leave-159"></a>

### H-LEAVE-159 · Application form startup

`defaulting` · trigger `client` · applies to Leave Application · confidence high

Use employee search and department approver query scoped to employee and document type. Ignore ledger in cascade cancellation, default missing posting date to today and make approver required on successful truthy draft lookup. Refresh adds ledger navigation, recalculates new records, prompts local nonemployees to save or authorized clean persisted workflow-free drafts to submit, fills missing employee from current employee if available, builds draft dashboard and sets buttons. Button visibility and destination filters follow [H-LEAVE-390](/kb/rules/h-leave-4/#h-leave-390).

**Conditions**

- Ignore ledger in cascade cancellation, default missing posting date to today and make approver required on successful truthy draft lookup.
- Refresh adds ledger navigation, recalculates new records, prompts local nonemployees to save or authorized clean persisted workflow-free drafts to submit, fills missing employee from current employee if available, builds draft dashboard and sets buttons.

**Steps**

1. Use employee search and department approver query scoped to employee and document type.
2. Ignore ledger in cascade cancellation, default missing posting date to today and make approver required on successful truthy draft lookup.
3. Refresh adds ledger navigation, recalculates new records, prompts local nonemployees to save or authorized clean persisted workflow-free drafts to submit, fills missing employee from current employee if available, builds draft dashboard and sets buttons.
4. Button visibility and destination filters follow [H-LEAVE-390](/kb/rules/h-leave-4/#h-leave-390).

**Edge cases**

- Ignore ledger in cascade cancellation, default missing posting date to today and make approver required on successful truthy draft lookup.
- Refresh adds ledger navigation, recalculates new records, prompts local nonemployees to save or authorized clean persisted workflow-free drafts to submit, fills missing employee from current employee if available, builds draft dashboard and sets buttons.

**Evidence** [leave_application.js L4–38](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L4-L38) `<module>`; [leave_application.js L92–126](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L92-L126) `<module>`

---

<a id="h-leave-160"></a>

### H-LEAVE-160 · Dashboard and type filter

`defaulting` · trigger `client` · applies to Leave Application · confidence high

On employee, endpoint or posting change refresh the dashboard when employee exists. Request details synchronously at start or posting date with existing application name or null. Replace the custom dashboard and restrict type names to allocated keys plus unpaid names. Employee changes also fetch balance and approver, while type and posting changes fetch balance.

**Conditions**

- On employee, endpoint or posting change refresh the dashboard when employee exists.
- Request details synchronously at start or posting date with existing application name or null.
- Employee changes also fetch balance and approver, while type and posting changes fetch balance.

**Steps**

1. On employee, endpoint or posting change refresh the dashboard when employee exists.
2. Request details synchronously at start or posting date with existing application name or null.
3. Replace the custom dashboard and restrict type names to allocated keys plus unpaid names.
4. Employee changes also fetch balance and approver, while type and posting changes fetch balance.

**Evidence** [leave_application.js L49–90](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L49-L90) `<module>`; [leave_application.js L128–142](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L128-L142) `<module>`; [leave_application.js L157–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L157-L169) `<module>`; [leave_application.js L298–301](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L298-L301) `<module>`

---

<a id="h-leave-161"></a>

### H-LEAVE-161 · Browser day corrections

`defaulting` · trigger `client` · applies to Leave Application · confidence high

With both dates and reversed order copy the changed date to the other endpoint and alert. Endpoint edits clear the half date and constrain its picker to populated bounds if half day, then recount. Switching half day on copies equal endpoints or resets the picker, switching off clears the date. Recount on flag or half date edit. Validation repeats equal-date fill or clears for numeric zero and toggles date requirement by integer flag.

**Conditions**

- With both dates and reversed order copy the changed date to the other endpoint and alert.
- Endpoint edits clear the half date and constrain its picker to populated bounds if half day, then recount.
- Switching half day on copies equal endpoints or resets the picker, switching off clears the date.
- Recount on flag or half date edit.

**Steps**

1. With both dates and reversed order copy the changed date to the other endpoint and alert.
2. Endpoint edits clear the half date and constrain its picker to populated bounds if half day, then recount.
3. Switching half day on copies equal endpoints or resets the picker, switching off clears the date.
4. Recount on flag or half date edit.
5. Validation repeats equal-date fill or clears for numeric zero and toggles date requirement by integer flag.

**Edge cases**

- Validation repeats equal-date fill or clears for numeric zero and toggles date requirement by integer flag.

**Evidence** [leave_application.js L40–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L40-L47) `<module>`; [leave_application.js L144–204](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L144-L204) `<module>`

---

<a id="h-leave-162"></a>

### H-LEAVE-162 · Browser quantity refresh

`calculation` · trigger `client` · applies to Leave Application · confidence high

With employee, type and dates request day count using half inputs and existing name or null. Only a truthy result replaces total and triggers balance refresh. Balance refresh requires the same inputs and draft status, asks for full allocation usage with both dates and existing name or null, and stores a successful truthy balance or string zero.

**Conditions**

- With employee, type and dates request day count using half inputs and existing name or null.
- Only a truthy result replaces total and triggers balance refresh.
- Balance refresh requires the same inputs and draft status, asks for full allocation usage with both dates and existing name or null, and stores a successful truthy balance or string zero.

**Steps**

1. With employee, type and dates request day count using half inputs and existing name or null.
2. Only a truthy result replaces total and triggers balance refresh.
3. Balance refresh requires the same inputs and draft status, asks for full allocation usage with both dates and existing name or null, and stores a successful truthy balance or string zero.

**Edge cases**

- Balance refresh requires the same inputs and draft status, asks for full allocation usage with both dates and existing name or null, and stores a successful truthy balance or string zero.

**Formula**

displayed days = returned count when truthy, otherwise previous days

**Evidence** [leave_application.js L206–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L206-L257) `<module>`

---

<a id="h-leave-163"></a>

### H-LEAVE-163 · Browser approval controls

`defaulting` · trigger `client` · applies to Leave Application · confidence high

On employee change with an employee request approver with existing name or null, applying only a truthy result. Populate full name on nonempty approver change. For clean workflow-free drafts where current employee matches and loaded self approval restriction is enabled (absent defaults off), lock status, set Save as primary and hide form messages.

**Conditions**

- On employee change with an employee request approver with existing name or null, applying only a truthy result.
- Populate full name on nonempty approver change.
- For clean workflow-free drafts where current employee matches and loaded self approval restriction is enabled (absent defaults off), lock status, set Save as primary and hide form messages.

**Steps**

1. On employee change with an employee request approver with existing name or null, applying only a truthy result.
2. Populate full name on nonempty approver change.
3. For clean workflow-free drafts where current employee matches and loaded self approval restriction is enabled (absent defaults off), lock status, set Save as primary and hide form messages.

**Settings**

- For clean workflow-free drafts where current employee matches and loaded self approval restriction is enabled (absent defaults off), lock status, set Save as primary and hide form messages.

**Edge cases**

- Populate full name on nonempty approver change.
- For clean workflow-free drafts where current employee matches and loaded self approval restriction is enabled (absent defaults off), lock status, set Save as primary and hide form messages.

**Evidence** [leave_application.js L128–138](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L128-L138) `<module>`; [leave_application.js L259–297](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application.js#L259-L297) `<module>`

---

<a id="h-leave-164"></a>

### H-LEAVE-164 · Application views

`report` · trigger `client` · applies to Leave Application · confidence high

Use monthly calendar events with start, end, name, title and color mapping and fixed document status mapping of one. In lists show unsubmitted Approved or Rejected as red Draft while filtering by actual status. Use green Approved, orange Open, red Rejected, Draft and Cancelled, and blue Submitted.

**Conditions**

- Use monthly calendar events with start, end, name, title and color mapping and fixed document status mapping of one.
- In lists show unsubmitted Approved or Rejected as red Draft while filtering by actual status.
- Use green Approved, orange Open, red Rejected, Draft and Cancelled, and blue Submitted.

**Steps**

1. Use monthly calendar events with start, end, name, title and color mapping and fixed document status mapping of one.
2. In lists show unsubmitted Approved or Rejected as red Draft while filtering by actual status.
3. Use green Approved, orange Open, red Rejected, Draft and Cancelled, and blue Submitted.

**Evidence** [leave_application_calendar.js L1–21](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application_calendar.js#L1-L21) `<module>`; [leave_application_list.js L1–24](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_application/leave_application_list.js#L1-L24) `<module>`

---

<a id="h-leave-165"></a>

### H-LEAVE-165 · Assignment effective dates

`defaulting` · trigger `validate` · applies to Leave Policy Assignment · confidence high

Before overlap and carry warnings, copy both linked period dates for Leave Period. For Joining Date replace start with employee joining date and, only if missing, set end to the last day of the month twelve months later. Other bases retain supplied dates.

**Conditions**

- Before overlap and carry warnings, copy both linked period dates for Leave Period.
- For Joining Date replace start with employee joining date and, only if missing, set end to the last day of the month twelve months later.

**Steps**

1. Before overlap and carry warnings, copy both linked period dates for Leave Period.
2. For Joining Date replace start with employee joining date and, only if missing, set end to the last day of the month twelve months later.
3. Other bases retain supplied dates.

**Edge cases**

- For Joining Date replace start with employee joining date and, only if missing, set end to the last day of the month twelve months later.

**Evidence** [leave_policy_assignment.py L31–34](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L31-L34) `LeavePolicyAssignment.validate`; [leave_policy_assignment.py L39–47](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L39-L47) `LeavePolicyAssignment.set_dates`

**Tests cited** `TestLeavePolicyAssignment.test_half_yearly_earned_leave_schedule_based_on_joining_date`

---

<a id="h-leave-166"></a>

### H-LEAVE-166 · Policy assignment conflict

`validation` · trigger `validate` · applies to Leave Policy Assignment · confidence high

Reject another submitted assignment for the employee intersecting inclusively, regardless of policy, when its policy lookup returns a value. Identify that policy, employee and proposed bounds.

**Conditions**

- Reject another submitted assignment for the employee intersecting inclusively, regardless of policy, when its policy lookup returns a value.

**Refused when**

- Refuse an overlapping submitted assignment for this employee when its policy is found. Identify the employee, policy and proposed interval.

**Evidence** [leave_policy_assignment.py L49–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L49-L71) `LeavePolicyAssignment.validate_policy_assignment_overlap`

---

<a id="h-leave-167"></a>

### H-LEAVE-167 · Ineligible policy carry

`validation` · trigger `validate` · applies to Leave Policy Assignment · confidence high

Only if assignment carry is requested, inspect policy rows and warn separately with a link for each Leave Type that disables carry. Continue despite warnings.

**Conditions**

- Only if assignment carry is requested, inspect policy rows and warn separately with a link for each Leave Type that disables carry.

**Settings**

- Only if assignment carry is requested, inspect policy rows and warn separately with a link for each Leave Type that disables carry.

**Evidence** [leave_policy_assignment.py L73–86](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L73-L86) `LeavePolicyAssignment.warn_about_carry_forwarding`

---

<a id="h-leave-168"></a>

### H-LEAVE-168 · Policy type snapshot

`integration` · trigger `called-by:warn_about_carry_forwarding / grant_leave_alloc_for_employee` · applies to Leave Policy Assignment · confidence high

Read every Leave Type without filters and index first occurrence by name with unpaid, earned, compensatory and carry flags, allocation day, expiry days, frequency and rounding.

**Conditions**

- Read every Leave Type without filters and index first occurrence by name with unpaid, earned, compensatory and carry flags, allocation day, expiry days, frequency and rounding.

**Settings**

- Read every Leave Type without filters and index first occurrence by name with unpaid, earned, compensatory and carry flags, allocation day, expiry days, frequency and rounding.

**Edge cases**

- Read every Leave Type without filters and index first occurrence by name with unpaid, earned, compensatory and carry flags, allocation day, expiry days, frequency and rounding.

**Evidence** [leave_policy_assignment.py L569–587](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L569-L587) `get_leave_type_details`

---

<a id="h-leave-169"></a>

### H-LEAVE-169 · Grant once per assignment

`state` · trigger `on_submit` · applies to Leave Policy Assignment · confidence high

On submit refuse a truthy `leaves_allocated` as already granted. Otherwise read types, policy and employee joining date. For every policy row except unpaid types request allocation and map type to returned name and new days, including skipped results. Set `leaves_allocated` to one even for an empty map and return it from the grant routine.

**Conditions**

- On submit refuse a truthy `leaves_allocated` as already granted.
- Otherwise read types, policy and employee joining date.
- For every policy row except unpaid types request allocation and map type to returned name and new days, including skipped results.

**Steps**

1. On submit refuse a truthy `leaves_allocated` as already granted.
2. Otherwise read types, policy and employee joining date.
3. For every policy row except unpaid types request allocation and map type to returned name and new days, including skipped results.
4. Set `leaves_allocated` to one even for an empty map and return it from the grant routine.

**Refused when**

- On submit refuse a truthy `leaves_allocated` as already granted.

**Edge cases**

- Otherwise read types, policy and employee joining date.
- Set `leaves_allocated` to one even for an empty map and return it from the grant routine.

**Porting notes**

- Related rules are [H-LEAVE-170](/kb/rules/h-leave-2/#h-leave-170), [H-LEAVE-171](/kb/rules/h-leave-2/#h-leave-171).

**Evidence** [leave_policy_assignment.py L36–37](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L36-L37) `LeavePolicyAssignment.on_submit`; [leave_policy_assignment.py L88–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L88-L112) `LeavePolicyAssignment.grant_leave_alloc_for_employee`

**Tests cited** `TestLeavePolicyAssignment.test_grant_leaves`, `TestLeavePolicyAssignment.test_allow_to_grant_all_leave_after_cancellation_of_every_leave_allocation`, `TestLeavePolicyAssignment.test_skip_zero_allocation_leaves`

---

<a id="h-leave-170"></a>

### H-LEAVE-170 · Zero policy grant

`state` · trigger `on_submit` · applies to Leave Policy Assignment · confidence high

Disable requested carry for an ineligible type and calculate initial days. Build a schedule only for earned types. When days equal zero for a nonearned type, insert a linked skip comment naming the type ignoring permissions and return null name and zero without creating an allocation.

**Conditions**

- Build a schedule only for earned types.
- When days equal zero for a nonearned type, insert a linked skip comment naming the type ignoring permissions and return null name and zero without creating an allocation.

**Steps**

1. Disable requested carry for an ineligible type and calculate initial days.
2. Build a schedule only for earned types.
3. When days equal zero for a nonearned type, insert a linked skip comment naming the type ignoring permissions and return null name and zero without creating an allocation.

**Edge cases**

- When days equal zero for a nonearned type, insert a linked skip comment naming the type ignoring permissions and return null name and zero without creating an allocation.

**Porting notes**

- Related rules are [H-LEAVE-172](/kb/rules/h-leave-2/#h-leave-172), [H-LEAVE-178](/kb/rules/h-leave-2/#h-leave-178).

**Evidence** [leave_policy_assignment.py L114–143](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L114-L143) `LeavePolicyAssignment.create_leave_allocation`

**Tests cited** `TestLeavePolicyAssignment.test_skip_zero_allocation_leaves`, `TestLeaveAllocation.test_absence_of_earned_leave_schedule_for_non_earned_leave_types`

---

<a id="h-leave-171"></a>

### H-LEAVE-171 · Persist policy grant

`state` · trigger `on_submit` · applies to Leave Policy Assignment · confidence high

For a retained row create an employee and type allocation over effective dates with computed new days, assignment and policy links, carry flag and schedule. Set `leave_period` only for the literal basis Leave Policy, otherwise blank. Save ignoring permissions then submit and return name and initial days.

**Conditions**

- For a retained row create an employee and type allocation over effective dates with computed new days, assignment and policy links, carry flag and schedule.
- Set `leave_period` only for the literal basis Leave Policy, otherwise blank.

**Steps**

1. For a retained row create an employee and type allocation over effective dates with computed new days, assignment and policy links, carry flag and schedule.
2. Set `leave_period` only for the literal basis Leave Policy, otherwise blank.
3. Save ignoring permissions then submit and return name and initial days.

**Edge cases**

- Set `leave_period` only for the literal basis Leave Policy, otherwise blank.

**Porting notes**

- The basis comparison differs from the period selection value.

**Evidence** [leave_policy_assignment.py L145–160](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L145-L160) `LeavePolicyAssignment.create_leave_allocation`

**Tests cited** `TestLeavePolicyAssignment.test_grant_leaves`, `TestLeavePolicyAssignment.test_half_yearly_earned_leave_schedule_based_on_joining_date`

---

<a id="h-leave-172"></a>

### H-LEAVE-172 · Initial entitlement

`calculation` · trigger `called-by:create_leave_allocation` · applies to Leave Policy Assignment · confidence high

Use `current_date` flag or today. Compensatory starts at zero. For earned leave strictly before effective end use elapsed periods, otherwise including earned leave on or after end use ordinary joining proration. Cap above annual entitlement except yearly earned leave and round to `new_leaves_allocated` precision, explicit field precision or integer default `float_precision` or 3.

**Conditions**

- For earned leave strictly before effective end use elapsed periods, otherwise including earned leave on or after end use ordinary joining proration.
- Cap above annual entitlement except yearly earned leave and round to `new_leaves_allocated` precision, explicit field precision or integer default `float_precision` or 3.

**Steps**

1. Use `current_date` flag or today.
2. Compensatory starts at zero.
3. For earned leave strictly before effective end use elapsed periods, otherwise including earned leave on or after end use ordinary joining proration.
4. Cap above annual entitlement except yearly earned leave and round to `new_leaves_allocated` precision, explicit field precision or integer default `float_precision` or 3.

**Edge cases**

- Compensatory starts at zero.
- For earned leave strictly before effective end use elapsed periods, otherwise including earned leave on or after end use ordinary joining proration.

**Porting notes**

- Related rules are [H-LEAVE-173](/kb/rules/h-leave-2/#h-leave-173), [H-LEAVE-174](/kb/rules/h-leave-2/#h-leave-174).

**Formula**

initial = field-rounded capped calculated days

**Evidence** [leave_policy_assignment.py L162–190](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L162-L190) `LeavePolicyAssignment.get_new_leaves`; [meta.py L940–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L954) `get_field_precision`

**Tests cited** `TestLeavePolicyAssignment.test_pro_rated_leave_allocation`, `TestLeavePolicyAssignment.test_earned_leave_allocation_if_leave_policy_assignment_submitted_after_period`, `TestLeaveAllocation.test_schedule_for_yearly_earned_leave_is_exempted_from_annual_allocation`

---

<a id="h-leave-173"></a>

### H-LEAVE-173 · Joining proration

`calculation` · trigger `called-by:get_new_leaves / get_monthly_earned_leave` · applies to Leave Policy Assignment · confidence high

Return input unchanged if falsy or joining by period start. Otherwise multiply by inclusive days from joining to end divided by inclusive full period days. For earned calls round at cached integer System Settings `float_precision` with no fallback beyond integer coercion. For others use system rounding at zero places under [H-LEAVE-001](/kb/rules/h-leave-1/#h-leave-001). Joining after end can give zero or negative results. There is no guard against a zero denominator when the end is the day before the start.

**Conditions**

- Return input unchanged if falsy or joining by period start.
- Otherwise multiply by inclusive days from joining to end divided by inclusive full period days.
- For earned calls round at cached integer System Settings `float_precision` with no fallback beyond integer coercion.
- Joining after end can give zero or negative results.

**Steps**

1. Return input unchanged if falsy or joining by period start.
2. Otherwise multiply by inclusive days from joining to end divided by inclusive full period days.
3. For earned calls round at cached integer System Settings `float_precision` with no fallback beyond integer coercion.
4. For others use system rounding at zero places under [H-LEAVE-001](/kb/rules/h-leave-1/#h-leave-001).
5. Joining after end can give zero or negative results.
6. There is no guard against a zero denominator when the end is the day before the start.

**Settings**

- For earned calls round at cached integer System Settings `float_precision` with no fallback beyond integer coercion.

**Edge cases**

- Return input unchanged if falsy or joining by period start.
- Otherwise multiply by inclusive days from joining to end divided by inclusive full period days.
- For earned calls round at cached integer System Settings `float_precision` with no fallback beyond integer coercion.
- For others use system rounding at zero places under [H-LEAVE-001](/kb/rules/h-leave-1/#h-leave-001).
- Joining after end can give zero or negative results.
- There is no guard against a zero denominator when the end is the day before the start.

**Formula**

days = leaves × (end − joining + 1) / (end − start + 1)

**Evidence** [leave_policy_assignment.py L480–494](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L480-L494) `calculate_pro_rated_leaves`

**Tests cited** `TestLeavePolicyAssignment.test_pro_rated_leave_allocation`, `TestLeavePolicyAssignment.test_pro_rated_leave_allocation_for_custom_date_range`, `TestLeaveAllocation.test_backdated_pro_rated_allocation`

---

<a id="h-leave-174"></a>

### H-LEAVE-174 · Elapsed service window

`calculation` · trigger `called-by:get_new_leaves` · applies to Leave Policy Assignment · confidence high

Determine current period eligibility from joining, allocation day, frequency and effective start. Limit `current_date` override or today to effective end and move the counting start to joining if later than effective start. Compute elapsed periods and calculate earned days only for a positive count, otherwise return zero.

**Conditions**

- Limit `current_date` override or today to effective end and move the counting start to joining if later than effective start.
- Compute elapsed periods and calculate earned days only for a positive count, otherwise return zero.

**Steps**

1. Determine current period eligibility from joining, allocation day, frequency and effective start.
2. Limit `current_date` override or today to effective end and move the counting start to joining if later than effective start.
3. Compute elapsed periods and calculate earned days only for a positive count, otherwise return zero.

**Edge cases**

- Compute elapsed periods and calculate earned days only for a positive count, otherwise return zero.

**Porting notes**

- Related rules are [H-LEAVE-175](/kb/rules/h-leave-2/#h-leave-175), [H-LEAVE-176](/kb/rules/h-leave-2/#h-leave-176), [H-LEAVE-177](/kb/rules/h-leave-2/#h-leave-177).

**Formula**

start = later of effective start and joining. End = earlier of current date and effective end.

**Evidence** [leave_policy_assignment.py L192–210](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L192-L210) `LeavePolicyAssignment.get_leaves_for_passed_period`; [leave_policy_assignment.py L212–221](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L212-L221) `LeavePolicyAssignment.get_current_and_from_date`

**Tests cited** `TestLeavePolicyAssignment.test_get_leaves_for_passed_months`, `TestLeaveAllocation.test_no_pro_rated_leaves_allocated_before_effective_date`

---

<a id="h-leave-175"></a>

### H-LEAVE-175 · Count earning periods

`calculation` · trigger `called-by:get_leaves_for_passed_period` · applies to Leave Policy Assignment · confidence high

For Monthly, Quarterly, Half-Yearly and Yearly use respectively 12, 4, 2 and 1 periods a year of 1, 3, 6 and 12 months. With an anchor, supplied only for half years here, index each date by complete months since effective start floor-divided by period months. Otherwise index by year times periods per year plus zero-based month floor-divided by period months. Subtract starting index from current, add one if current period qualifies and floor at zero in the caller.

**Conditions**

- With an anchor, supplied only for half years here, index each date by complete months since effective start floor-divided by period months.
- Otherwise index by year times periods per year plus zero-based month floor-divided by period months.
- Subtract starting index from current, add one if current period qualifies and floor at zero in the caller.

**Steps**

1. For Monthly, Quarterly, Half-Yearly and Yearly use respectively 12, 4, 2 and 1 periods a year of 1, 3, 6 and 12 months.
2. With an anchor, supplied only for half years here, index each date by complete months since effective start floor-divided by period months.
3. Otherwise index by year times periods per year plus zero-based month floor-divided by period months.
4. Subtract starting index from current, add one if current period qualifies and floor at zero in the caller.

**Edge cases**

- Otherwise index by year times periods per year plus zero-based month floor-divided by period months.
- Subtract starting index from current, add one if current period qualifies and floor at zero in the caller.

**Formula**

count = max(0, current index − starting index + inclusion flag)

**Evidence** [leave_policy_assignment.py L223–242](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L223-L242) `LeavePolicyAssignment.get_periods_passed`; [leave_policy_assignment.py L419–438](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L419-L438) `calculate_periods_passed`

**Tests cited** `TestLeavePolicyAssignment.test_get_leaves_for_passed_months`, `TestLeavePolicyAssignment.test_earned_leave_allocation_for_leave_period_spanning_two_years`, `TestLeavePolicyAssignment.test_half_yearly_earned_leave_schedule_based_on_joining_date`

---

<a id="h-leave-176"></a>

### H-LEAVE-176 · Current period eligibility

`calculation` · trigger `called-by:get_leaves_for_passed_period` · applies to Leave Policy Assignment · confidence high

At `current_date` override or today include the selected month, quarter, half year or year for First Day if at or past its start and Last Day only on its exact end. Use effective-start-relative half years when supplied, calendar semesters otherwise. For monthly Date of Joining compare day number at least joining day without short-month fallback. Unknown frequency yields null.

**Conditions**

- At `current_date` override or today include the selected month, quarter, half year or year for First Day if at or past its start and Last Day only on its exact end.
- Use effective-start-relative half years when supplied, calendar semesters otherwise.
- For monthly Date of Joining compare day number at least joining day without short-month fallback.

**Steps**

1. At `current_date` override or today include the selected month, quarter, half year or year for First Day if at or past its start and Last Day only on its exact end.
2. Use effective-start-relative half years when supplied, calendar semesters otherwise.
3. For monthly Date of Joining compare day number at least joining day without short-month fallback.
4. Unknown frequency yields null.

**Edge cases**

- Use effective-start-relative half years when supplied, calendar semesters otherwise.
- For monthly Date of Joining compare day number at least joining day without short-month fallback.

**Formula**

include = applicable allocation day condition

**Evidence** [leave_policy_assignment.py L441–477](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L441-L477) `is_earned_leave_applicable_for_current_period`

**Tests cited** `TestLeaveAllocation.test_allocate_on_first_day`, `TestLeaveAllocation.test_allocate_on_last_day`, `TestLeaveAllocation.test_allocate_on_date_of_joining`, `TestLeavePolicyAssignment.test_half_yearly_earned_leave_schedule_based_on_joining_date_mid_month_first_day`, `TestLeavePolicyAssignment.test_half_yearly_earned_leave_schedule_based_on_joining_date_mid_month_last_day`

---

<a id="h-leave-177"></a>

### H-LEAVE-177 · Accrue elapsed instalments

`calculation` · trigger `called-by:get_leaves_for_passed_period` · applies to Leave Policy Assignment · confidence high

Compute one regular instalment without proration. Use month end of `current_date` override or today if including current period, previous month end otherwise, even for longer frequencies. If joining is between effective start and that cutoff inclusive, replace one regular instalment with the prorated amount for the joining subperiod using the effective anchor. Otherwise multiply the regular amount by all elapsed periods.

**Conditions**

- Compute one regular instalment without proration.
- Use month end of `current_date` override or today if including current period, previous month end otherwise, even for longer frequencies.
- If joining is between effective start and that cutoff inclusive, replace one regular instalment with the prorated amount for the joining subperiod using the effective anchor.
- Otherwise multiply the regular amount by all elapsed periods.

**Steps**

1. Compute one regular instalment without proration.
2. Use month end of `current_date` override or today if including current period, previous month end otherwise, even for longer frequencies.
3. If joining is between effective start and that cutoff inclusive, replace one regular instalment with the prorated amount for the joining subperiod using the effective anchor.
4. Otherwise multiply the regular amount by all elapsed periods.

**Edge cases**

- Compute one regular instalment without proration.
- Use month end of `current_date` override or today if including current period, previous month end otherwise, even for longer frequencies.
- Otherwise multiply the regular amount by all elapsed periods.

**Porting notes**

- Related rules are [H-LEAVE-197](/kb/rules/h-leave-2/#h-leave-197), [H-LEAVE-199](/kb/rules/h-leave-2/#h-leave-199).

**Formula**

days = regular × `periods_passed` + (joining instalment − regular when applicable)

**Evidence** [leave_policy_assignment.py L244–280](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L244-L280) `LeavePolicyAssignment.calculate_leaves_for_passed_period`; [leave_policy_assignment.py L406–416](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L406-L416) `get_pro_rata_period_end_date`

**Tests cited** `TestLeaveAllocation.test_backdated_pro_rated_allocation`, `TestLeaveAllocation.test_quarterly_leaves_allocated_pro_rated`, `TestLeaveAllocation.test_half_yearly_leaves_allocated_pro_rated`, `TestLeaveAllocation.test_yearly_leaves_allocated_pro_rated`

---

<a id="h-leave-178"></a>

### H-LEAVE-178 · Schedule initialization

`calculation` · trigger `called-by:create_leave_allocation` · applies to Leave Policy Assignment · confidence high

Use `current_date` override or today, effective dates and a regular unprorated instalment. Determine the first expected allocation date from start, frequency, allocation day, joining and effective anchor. Step monthly, quarterly, half-yearly or yearly by 1, 3, 6 or 12 months. Only for joining-based half years ending at least twelve months after start set a row limit of complete months floor-divided by step plus one. Zero means unlimited.

**Conditions**

- Only for joining-based half years ending at least twelve months after start set a row limit of complete months floor-divided by step plus one.

**Steps**

1. Use `current_date` override or today, effective dates and a regular unprorated instalment.
2. Determine the first expected allocation date from start, frequency, allocation day, joining and effective anchor.
3. Step monthly, quarterly, half-yearly or yearly by 1, 3, 6 or 12 months.
4. Only for joining-based half years ending at least twelve months after start set a row limit of complete months floor-divided by step plus one.
5. Zero means unlimited.

**Edge cases**

- Zero means unlimited.

**Porting notes**

- Related rules are [H-LEAVE-197](/kb/rules/h-leave-2/#h-leave-197), [H-LEAVE-201](/kb/rules/h-leave-2/#h-leave-201).

**Formula**

limit = floor(complete months / months per step) + 1 when applicable

**Evidence** [leave_policy_assignment.py L282–319](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L282-L319) `LeavePolicyAssignment.get_earned_leave_schedule`

**Tests cited** `TestLeaveAllocation.test_schedule_for_monthly_earned_leave_allocated_on_first_day`, `TestLeaveAllocation.test_schedule_for_quaterly_earned_leave_allocated_on_first_day`, `TestLeaveAllocation.test_schedule_for_half_yearly_earned_leave_allocated_on_first_day`, `TestLeaveAllocation.test_schedule_for_yearly_earned_leave_allocated_on_first_day`, `TestLeavePolicyAssignment.test_half_yearly_earned_leave_schedule_based_on_joining_date`

---

<a id="h-leave-179"></a>

### H-LEAVE-179 · Schedule opening row

`state` · trigger `on_submit` · applies to Leave Policy Assignment · confidence high

Initialize the lower date bound to effective start. If initial days are nonzero, append a row dated today using the date override when supplied, marked allocated and attempted via Leave Policy Assignment. Count this row and shift the lower bound to the end of today’s subperiod anchored at effective start.

**Conditions**

- If initial days are nonzero, append a row dated today using the date override when supplied, marked allocated and attempted via Leave Policy Assignment.

**Steps**

1. Initialize the lower date bound to effective start.
2. If initial days are nonzero, append a row dated today using the date override when supplied, marked allocated and attempted via Leave Policy Assignment.
3. Count this row and shift the lower bound to the end of today’s subperiod anchored at effective start.

**Edge cases**

- If initial days are nonzero, append a row dated today using the date override when supplied, marked allocated and attempted via Leave Policy Assignment.

**Evidence** [leave_policy_assignment.py L292–295](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L292-L295) `LeavePolicyAssignment.get_earned_leave_schedule`; [leave_policy_assignment.py L320–338](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L320-L338) `LeavePolicyAssignment.get_earned_leave_schedule`

**Tests cited** `TestLeaveAllocation.test_schedule_when_doj_is_in_the_middle_of_leave_period`, `TestLeaveAllocation.test_schedule_when_assignment_is_based_on_doj`, `TestLeaveAllocation.test_schedule_when_leave_policy_is_assigned_in_middle_of_the_period_allocated_on_first_day`

---

<a id="h-leave-180"></a>

### H-LEAVE-180 · Schedule iteration

`state` · trigger `on_submit` · applies to Leave Policy Assignment · confidence high

While expected date is at most effective end, append a regular instalment only at or after the lower bound. Mark dates strictly before today attempted and allocated by Leave Policy Assignment, others unattempted and unallocated with null origin. Increment count on append and stop if a positive limit is reached. Otherwise advance the expected date by the step months and recompute its allocation day with original joining and anchor.

**Conditions**

- While expected date is at most effective end, append a regular instalment only at or after the lower bound.
- Mark dates strictly before today attempted and allocated by Leave Policy Assignment, others unattempted and unallocated with null origin.
- Increment count on append and stop if a positive limit is reached.
- Otherwise advance the expected date by the step months and recompute its allocation day with original joining and anchor.

**Steps**

1. While expected date is at most effective end, append a regular instalment only at or after the lower bound.
2. Mark dates strictly before today attempted and allocated by Leave Policy Assignment, others unattempted and unallocated with null origin.
3. Increment count on append and stop if a positive limit is reached.
4. Otherwise advance the expected date by the step months and recompute its allocation day with original joining and anchor.

**Edge cases**

- Otherwise advance the expected date by the step months and recompute its allocation day with original joining and anchor.

**Evidence** [leave_policy_assignment.py L339–359](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L339-L359) `LeavePolicyAssignment.get_earned_leave_schedule`

**Tests cited** `TestLeaveAllocation.test_schedule_for_monthly_earned_leave_allocated_on_first_day`, `TestLeaveAllocation.test_schedule_for_monthly_earned_leave_allocated_on_last_day`, `TestLeaveAllocation.test_schedule_for_monthly_earned_leave_allocated_on_doj`, `TestLeaveAllocation.test_schedule_for_quaterly_earned_leave_allocated_on_first_day`, `TestLeaveAllocation.test_schedule_for_quaterly_earned_leave_allocated_on_last_day`, `TestLeaveAllocation.test_schedule_for_half_yearly_earned_leave_allocated_on_first_day`

---

<a id="h-leave-181"></a>

### H-LEAVE-181 · First instalment replacement

`state` · trigger `on_submit` · applies to Leave Policy Assignment · confidence high

If effective start precedes joining, overwrite the first schedule quantity with the prorated joining subperiod amount, even for an already allocated row. Then cap only for truthy annual entitlement and nonyearly frequency. Return the schedule.

**Conditions**

- If effective start precedes joining, overwrite the first schedule quantity with the prorated joining subperiod amount, even for an already allocated row.
- Then cap only for truthy annual entitlement and nonyearly frequency.

**Steps**

1. If effective start precedes joining, overwrite the first schedule quantity with the prorated joining subperiod amount, even for an already allocated row.
2. Then cap only for truthy annual entitlement and nonyearly frequency.
3. Return the schedule.

**Porting notes**

- An empty schedule has no first row for this write.
- Related rules are [H-LEAVE-182](/kb/rules/h-leave-2/#h-leave-182).

**Evidence** [leave_policy_assignment.py L360–379](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L360-L379) `LeavePolicyAssignment.get_earned_leave_schedule`

**Tests cited** `TestLeaveAllocation.test_schedule_when_doj_is_in_the_middle_of_leave_period`, `TestLeaveAllocation.test_schedule_does_not_exceed_annual_allocation_when_rounded_up`, `TestLeaveAllocation.test_schedule_for_yearly_earned_leave_is_exempted_from_annual_allocation`

---

<a id="h-leave-182"></a>

### H-LEAVE-182 · Trim scheduled credits

`calculation` · trigger `called-by:get_earned_leave_schedule` · applies to Leave Policy Assignment · confidence high

Use `new_leaves_allocated` field precision for annual allowance, row comparisons, remaining quota and running total. Walk in order. For unallocated rows stop entirely if rounded remaining quota is nonpositive, otherwise reduce days to remaining quota only when rounded row days exceed it. Keep allocated rows unchanged. Add each rounded retained amount to the running total and round again before appending.

**Conditions**

- For unallocated rows stop entirely if rounded remaining quota is nonpositive, otherwise reduce days to remaining quota only when rounded row days exceed it.
- Add each rounded retained amount to the running total and round again before appending.

**Steps**

1. Use `new_leaves_allocated` field precision for annual allowance, row comparisons, remaining quota and running total.
2. Walk in order.
3. For unallocated rows stop entirely if rounded remaining quota is nonpositive, otherwise reduce days to remaining quota only when rounded row days exceed it.
4. Keep allocated rows unchanged.
5. Add each rounded retained amount to the running total and round again before appending.

**Edge cases**

- For unallocated rows stop entirely if rounded remaining quota is nonpositive, otherwise reduce days to remaining quota only when rounded row days exceed it.
- Keep allocated rows unchanged.

**Formula**

remaining = round(rounded annual − running total). Next total = round(running total + round(row days)).

**Evidence** [leave_policy_assignment.py L382–403](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L382-L403) `cap_schedule_to_annual_allocation`

**Tests cited** `TestLeaveAllocation.test_schedule_does_not_exceed_annual_allocation_when_rounded_up`, `TestLeaveAllocation.test_existing_schedule_completes_without_quota_failure`

---

<a id="h-leave-183"></a>

### H-LEAVE-183 · Create assignment draft

`state` · trigger `api:hrms.hr.doctype.leave_policy_assignment.leave_policy_assignment.create_assignment` · applies to Leave Policy Assignment · confidence high

POST creates and saves an assignment without submitting. Set employee, policy and carry from inputs, convert falsy basis and period to null and parse both dates with null fallback. Falsy parser inputs resolve to today before that fallback. Return the document.

**Conditions**

- POST creates and saves an assignment without submitting.
- Set employee, policy and carry from inputs, convert falsy basis and period to null and parse both dates with null fallback.
- Falsy parser inputs resolve to today before that fallback.

**Steps**

1. POST creates and saves an assignment without submitting.
2. Set employee, policy and carry from inputs, convert falsy basis and period to null and parse both dates with null fallback.
3. Falsy parser inputs resolve to today before that fallback.
4. Return the document.

**Edge cases**

- POST creates and saves an assignment without submitting.
- Set employee, policy and carry from inputs, convert falsy basis and period to null and parse both dates with null fallback.
- Falsy parser inputs resolve to today before that fallback.

**Evidence** [leave_policy_assignment.py L535–546](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L535-L546) `create_assignment`; [data.py L119–135](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L135) `getdate`

**Tests cited** `TestLeavePolicyAssignment.test_skip_zero_allocation_leaves`, `TestLeavePolicyAssignment.test_half_yearly_earned_leave_schedule_based_on_joining_date`

---

<a id="h-leave-184"></a>

### H-LEAVE-184 · Submit multiple assignments

`automation` · trigger `api:hrms.hr.doctype.leave_policy_assignment.leave_policy_assignment.create_assignment_for_multiple_employees` · applies to Leave Policy Assignment · confidence high

On POST decode string employee lists and data as JSON. For each employee create a savepoint then save and submit an assignment. On exception roll back that employee, log an assignment error referencing the employee, record failure and continue. If any failed clear messages and show a minimizable red list of employee links and filtered error log. Return successful names in input order.

**Conditions**

- On POST decode string employee lists and data as JSON.
- For each employee create a savepoint then save and submit an assignment.
- On exception roll back that employee, log an assignment error referencing the employee, record failure and continue.
- If any failed clear messages and show a minimizable red list of employee links and filtered error log.

**Steps**

1. On POST decode string employee lists and data as JSON.
2. For each employee create a savepoint then save and submit an assignment.
3. On exception roll back that employee, log an assignment error referencing the employee, record failure and continue.
4. If any failed clear messages and show a minimizable red list of employee links and filtered error log.
5. Return successful names in input order.

**Evidence** [leave_policy_assignment.py L497–532](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L497-L532) `create_assignment_for_multiple_employees`; [leave_policy_assignment.py L549–566](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.py#L549-L566) `show_assignment_submission_status`

**Tests cited** `TestLeavePolicyAssignment.test_pro_rated_leave_allocation`, `TestLeavePolicyAssignment.test_pro_rated_leave_allocation_for_custom_date_range`

---

<a id="h-leave-185"></a>

### H-LEAVE-185 · Policy assignment form

`defaulting` · trigger `client` · applies to Leave Policy Assignment · confidence high

On load ignore ledger cascade cancellation and restrict policies to submitted and periods to active within company. On basis or populated period change load linked period dates for period basis or employee joining date plus twelve months for joining basis with employee, then refresh. Clearing basis blanks both dates. List bulk action opens Leave Control Panel.

**Conditions**

- On load ignore ledger cascade cancellation and restrict policies to submitted and periods to active within company.
- On basis or populated period change load linked period dates for period basis or employee joining date plus twelve months for joining basis with employee, then refresh.

**Steps**

1. On load ignore ledger cascade cancellation and restrict policies to submitted and periods to active within company.
2. On basis or populated period change load linked period dates for period basis or employee joining date plus twelve months for joining basis with employee, then refresh.
3. Clearing basis blanks both dates.
4. List bulk action opens Leave Control Panel.

**Formula**

joining end = joining date + 12 months

**Evidence** [leave_policy_assignment.js L1–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment.js#L1-L72) `<module>`; [leave_policy_assignment_list.js L1–7](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_policy_assignment/leave_policy_assignment_list.js#L1-L7) `<module>`

---

<a id="h-leave-186"></a>

### H-LEAVE-186 · Control panel dispatch

`validation` · trigger `api:hrms.hr.doctype.leave_control_panel.leave_control_panel.LeaveControlPanel.allocate_leave` · applies to Leave Control Panel · confidence high

For POST require `leave_period` for period dates, only `to_date` for joining dates or both endpoints otherwise. Additionally require `leave_policy` in policy mode or `leave_type` and `no_of_days` otherwise. Validate fields, dates and employees, then invoke policy assignment or direct grants accordingly.

**Conditions**

- For POST require `leave_period` for period dates, only `to_date` for joining dates or both endpoints otherwise.
- Additionally require `leave_policy` in policy mode or `leave_type` and `no_of_days` otherwise.

**Edge cases**

- For POST require `leave_period` for period dates, only `to_date` for joining dates or both endpoints otherwise.
- Additionally require `leave_policy` in policy mode or `leave_type` and `no_of_days` otherwise.

**Porting notes**

- Related rules are [H-LEAVE-187](/kb/rules/h-leave-2/#h-leave-187), [H-LEAVE-189](/kb/rules/h-leave-2/#h-leave-189), [H-LEAVE-190](/kb/rules/h-leave-2/#h-leave-190).

**Evidence** [leave_control_panel.py L15–28](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L15-L28) `LeaveControlPanel.validate_fields`; [leave_control_panel.py L30–35](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L30-L35) `LeaveControlPanel.allocate_leave`

**Tests cited** `TestLeaveControlPanel.test_allocation_based_on_leave_type`, `TestLeaveControlPanel.test_allocation_based_on_leave_policy_assignment`, `TestLeaveControlPanel.test_allocation_based_on_joining_date`

---

<a id="h-leave-187"></a>

### H-LEAVE-187 · Bulk prerequisites

`validation` · trigger `called-by:validate_fields` · applies to Leave Control Panel · confidence high

Reject the first falsy required field by label, including numeric zero. If both named dates are populated reject end before start, identifying both fields and child row where applicable. Finally reject an empty selection and request at least one employee.

**Conditions**

- Reject the first falsy required field by label, including numeric zero.
- If both named dates are populated reject end before start, identifying both fields and child row where applicable.
- Finally reject an empty selection and request at least one employee.

**Refused when**

- Reject the first falsy required field by label, including numeric zero.
- If both named dates are populated reject end before start, identifying both fields and child row where applicable.
- Finally reject an empty selection and request at least one employee.

**Edge cases**

- Reject the first falsy required field by label, including numeric zero.
- Finally reject an empty selection and request at least one employee.

**Evidence** [utils.py L979–991](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L979-L991) `validate_bulk_tool_fields`; [document.py L2272–2296](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2296) `<module>`

---

<a id="h-leave-188"></a>

### H-LEAVE-188 · Control panel interval

`defaulting` · trigger `called-by:get_employees / create_leave_allocations / create_leave_policy_assignments` · applies to Leave Control Panel · confidence high

For Joining Date return a missing start and supplied end. For Leave Period with a link return both stored bounds. Otherwise use the entered dates.

**Conditions**

- For Joining Date return a missing start and supplied end.
- For Leave Period with a link return both stored bounds.
- Otherwise use the entered dates.

**Steps**

1. For Joining Date return a missing start and supplied end.
2. For Leave Period with a link return both stored bounds.
3. Otherwise use the entered dates.

**Edge cases**

- For Joining Date return a missing start and supplied end.
- Otherwise use the entered dates.

**Evidence** [leave_control_panel.py L114–120](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L114-L120) `LeaveControlPanel.get_from_to_date`

**Tests cited** `TestLeaveControlPanel.test_allocation_based_on_joining_date`

---

<a id="h-leave-189"></a>

### H-LEAVE-189 · Batch direct awards

`automation` · trigger `called-by:allocate_leave` · applies to Leave Control Panel · confidence high

For each selected employee set a savepoint, create an allocation with panel type, resolved start or joining date, resolved end, integer carry and floating days, insert and submit. Collect document link and employee on success. On exception roll back to that savepoint, log against the allocation and record employee failure. Clear messages and publish `completed_bulk_leave_allocation` with both lists to the session user after commit.

**Conditions**

- For each selected employee set a savepoint, create an allocation with panel type, resolved start or joining date, resolved end, integer carry and floating days, insert and submit.
- Collect document link and employee on success.
- On exception roll back to that savepoint, log against the allocation and record employee failure.
- Clear messages and publish `completed_bulk_leave_allocation` with both lists to the session user after commit.

**Steps**

1. For each selected employee set a savepoint, create an allocation with panel type, resolved start or joining date, resolved end, integer carry and floating days, insert and submit.
2. Collect document link and employee on success.
3. On exception roll back to that savepoint, log against the allocation and record employee failure.
4. Clear messages and publish `completed_bulk_leave_allocation` with both lists to the session user after commit.

**Porting notes**

- The handler assumes the allocation object exists even if creation failed.

**Evidence** [leave_control_panel.py L37–71](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L37-L71) `LeaveControlPanel.create_leave_allocations`

**Tests cited** `TestLeaveControlPanel.test_allocation_based_on_leave_type`, `TestLeaveControlPanel.test_allocation_based_on_joining_date`

---

<a id="h-leave-190"></a>

### H-LEAVE-190 · Batch policy awards

`automation` · trigger `called-by:allocate_leave` · applies to Leave Control Panel · confidence high

Use null basis for Custom Range, otherwise panel basis. For each employee create a savepoint, save and submit assignment with policy, period, carry, resolved start or joining date and resolved end. Collect employee and link, or on error roll back that savepoint, log on assignment and collect failed employee. Clear messages and publish `completed_bulk_leave_policy_assignment` with both lists to the session user after commit.

**Conditions**

- Use null basis for Custom Range, otherwise panel basis.
- For each employee create a savepoint, save and submit assignment with policy, period, carry, resolved start or joining date and resolved end.
- Collect employee and link, or on error roll back that savepoint, log on assignment and collect failed employee.
- Clear messages and publish `completed_bulk_leave_policy_assignment` with both lists to the session user after commit.

**Steps**

1. Use null basis for Custom Range, otherwise panel basis.
2. For each employee create a savepoint, save and submit assignment with policy, period, carry, resolved start or joining date and resolved end.
3. Collect employee and link, or on error roll back that savepoint, log on assignment and collect failed employee.
4. Clear messages and publish `completed_bulk_leave_policy_assignment` with both lists to the session user after commit.

**Edge cases**

- Use null basis for Custom Range, otherwise panel basis.

**Evidence** [leave_control_panel.py L73–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L73-L112) `LeaveControlPanel.create_leave_policy_assignments`

**Tests cited** `TestLeaveControlPanel.test_allocation_based_on_leave_policy_assignment`

---

<a id="h-leave-191"></a>

### H-LEAVE-191 · Bulk candidates

`integration` · trigger `api:hrms.hr.doctype.leave_control_panel.leave_control_panel.LeaveControlPanel.get_employees` · applies to Leave Control Panel · confidence high

Require an end and either a start or Joining Date, otherwise return an empty list. List visible Active employees using advanced filters plus equality for populated company, employment type, branch, department, designation and employee grade mapped to grade. Retrieve name, employee, display name, company, department and joining date. Remove employees with matching grants, returning empty if none.

**Conditions**

- Require an end and either a start or Joining Date, otherwise return an empty list.
- Remove employees with matching grants, returning empty if none.

**Steps**

1. Require an end and either a start or Joining Date, otherwise return an empty list.
2. List visible Active employees using advanced filters plus equality for populated company, employment type, branch, department, designation and employee grade mapped to grade.
3. Retrieve name, employee, display name, company, department and joining date.
4. Remove employees with matching grants, returning empty if none.

**Edge cases**

- Require an end and either a start or Joining Date, otherwise return an empty list.
- Remove employees with matching grants, returning empty if none.

**Porting notes**

- Related rules are [H-LEAVE-188](/kb/rules/h-leave-2/#h-leave-188), [H-LEAVE-192](/kb/rules/h-leave-2/#h-leave-192).

**Evidence** [leave_control_panel.py L123–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L123-L134) `LeaveControlPanel.get_employees`; [leave_control_panel.py L186–203](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L186-L203) `LeaveControlPanel.get_filters`

**Tests cited** `TestLeaveControlPanel.test_get_employees`

---

<a id="h-leave-192"></a>

### H-LEAVE-192 · Exclude allocated candidates

`integration` · trigger `called-by:get_employees` · applies to Leave Control Panel · confidence high

Join submitted grants to candidate employees and select distinct employee names when either grant endpoint lies inside the interval or grant covers both bounds. Substitute each joining date for start in joining mode. In policy mode with policy restrict to its detail types, in direct mode with type restrict to it, otherwise use every type. Remove matches preserving original candidate order.

**Conditions**

- Join submitted grants to candidate employees and select distinct employee names when either grant endpoint lies inside the interval or grant covers both bounds.
- In policy mode with policy restrict to its detail types, in direct mode with type restrict to it, otherwise use every type.

**Steps**

1. Join submitted grants to candidate employees and select distinct employee names when either grant endpoint lies inside the interval or grant covers both bounds.
2. Substitute each joining date for start in joining mode.
3. In policy mode with policy restrict to its detail types, in direct mode with type restrict to it, otherwise use every type.
4. Remove matches preserving original candidate order.

**Edge cases**

- In policy mode with policy restrict to its detail types, in direct mode with type restrict to it, otherwise use every type.

**Evidence** [leave_control_panel.py L136–172](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L136-L172) `LeaveControlPanel.get_employees_without_allocations`

**Tests cited** `TestLeaveControlPanel.test_get_employees`

---

<a id="h-leave-193"></a>

### H-LEAVE-193 · Latest period choice

`defaulting` · trigger `api:hrms.hr.doctype.leave_control_panel.leave_control_panel.LeaveControlPanel.get_latest_leave_period` · applies to Leave Control Panel · confidence high

Return one active period name ordered by descending start date for the panel company or the session user’s first default company, falling back to Global Defaults `default_company`. There is no today filter.

**Conditions**

- There is no today filter.

**Steps**

1. Return one active period name ordered by descending start date for the panel company or the session user’s first default company, falling back to Global Defaults `default_company`.
2. There is no today filter.

**Edge cases**

- There is no today filter.

**Evidence** [leave_control_panel.py L175–184](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.py#L175-L184) `LeaveControlPanel.get_latest_leave_period`; [__init__.py L13–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L13-L26) `get_default_company`

---

<a id="h-leave-194"></a>

### H-LEAVE-194 · Panel setup

`defaulting` · trigger `client` · applies to Leave Control Panel · confidence high

Set employee filters and restrict policies to submitted and periods to active. When latest period lookup resolves, select period mode and that period, start today, clear end and type, set days zero, carry and policy mode on, retain preset policy or null and company. Refresh disables ordinary saving, retrieves employees, activates bulk action and subscribes to both completion events.

**Conditions**

- When latest period lookup resolves, select period mode and that period, start today, clear end and type, set days zero, carry and policy mode on, retain preset policy or null and company.

**Steps**

1. Set employee filters and restrict policies to submitted and periods to active.
2. When latest period lookup resolves, select period mode and that period, start today, clear end and type, set days zero, carry and policy mode on, retain preset policy or null and company.
3. Refresh disables ordinary saving, retrieves employees, activates bulk action and subscribes to both completion events.

**Edge cases**

- When latest period lookup resolves, select period mode and that period, start today, clear end and type, set days zero, carry and policy mode on, retain preset policy or null and company.

**Evidence** [leave_control_panel.js L4–26](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.js#L4-L26) `<module>`; [leave_control_panel.js L116–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.js#L116-L134) `<module>`; [leave_control_panel.js L180–195](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.js#L180-L195) `<module>`

---

<a id="h-leave-195"></a>

### H-LEAVE-195 · Panel candidate refresh

`defaulting` · trigger `client` · applies to Leave Control Panel · confidence high

Refresh candidates on company, employment type, branch, department, designation, grade, date mode, either date, period, policy mode, type or policy changes. Constrain departments to a populated company. On mode or period change in period mode clear both dates without a link or copy returned dates only if mode and link still match. Send advanced filters or empty list and display noneditable employee, name, company and department.

**Conditions**

- Refresh candidates on company, employment type, branch, department, designation, grade, date mode, either date, period, policy mode, type or policy changes.
- On mode or period change in period mode clear both dates without a link or copy returned dates only if mode and link still match.

**Steps**

1. Refresh candidates on company, employment type, branch, department, designation, grade, date mode, either date, period, policy mode, type or policy changes.
2. Constrain departments to a populated company.
3. On mode or period change in period mode clear both dates without a link or copy returned dates only if mode and link still match.
4. Send advanced filters or empty list and display noneditable employee, name, company and department.

**Edge cases**

- On mode or period change in period mode clear both dates without a link or copy returned dates only if mode and link still match.
- Send advanced filters or empty list and display noneditable employee, name, company and department.

**Evidence** [leave_control_panel.js L28–114](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.js#L28-L114) `<module>`; [leave_control_panel.js L136–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.js#L136-L178) `<module>`

---

<a id="h-leave-196"></a>

### H-LEAVE-196 · Confirm bulk action

`automation` · trigger `client` · applies to Leave Control Panel · confidence high

Collect employee identifiers at checked row indexes, run mandatory checks and request confirmation with count. On confirmation freeze during allocation. Skip refresh for a truthy failed result without success, otherwise refresh.

**Conditions**

- Collect employee identifiers at checked row indexes, run mandatory checks and request confirmation with count.
- On confirmation freeze during allocation.
- Skip refresh for a truthy failed result without success, otherwise refresh.

**Steps**

1. Collect employee identifiers at checked row indexes, run mandatory checks and request confirmation with count.
2. On confirmation freeze during allocation.
3. Skip refresh for a truthy failed result without success, otherwise refresh.

**Edge cases**

- Skip refresh for a truthy failed result without success, otherwise refresh.

**Porting notes**

- The callback expects a result object but the batch handlers publish events without returning one.

**Evidence** [leave_control_panel.js L197–233](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_control_panel/leave_control_panel.js#L197-L233) `<module>`

---

<a id="h-leave-197"></a>

### H-LEAVE-197 · Periodic earned amount

`calculation` · trigger `api:hrms.hr.utils.get_monthly_earned_leave` · applies to Leave Allocation, Earned Leave Schedule · confidence high

For falsy annual days return zero. Otherwise divide floating days by 1 yearly, 2 half-yearly, 4 quarterly or 12 monthly. With `pro_rated` true by default, derive current subperiod from `current_date` override or today only if both endpoints are missing. Apply earned joining proration with the chosen dates then increment rounding. Without proration still apply increment rounding. Supplying only one endpoint bypasses automatic interval selection. An unrecognized frequency with nonzero annual days fails the divisor lookup.

**Conditions**

- Otherwise divide floating days by 1 yearly, 2 half-yearly, 4 quarterly or 12 monthly.
- With `pro_rated` true by default, derive current subperiod from `current_date` override or today only if both endpoints are missing.
- Apply earned joining proration with the chosen dates then increment rounding.
- Without proration still apply increment rounding.

**Steps**

1. For falsy annual days return zero.
2. Otherwise divide floating days by 1 yearly, 2 half-yearly, 4 quarterly or 12 monthly.
3. With `pro_rated` true by default, derive current subperiod from `current_date` override or today only if both endpoints are missing.
4. Apply earned joining proration with the chosen dates then increment rounding.
5. Without proration still apply increment rounding.
6. Supplying only one endpoint bypasses automatic interval selection. An unrecognized frequency with nonzero annual days fails the divisor lookup.

**Edge cases**

- For falsy annual days return zero.
- Otherwise divide floating days by 1 yearly, 2 half-yearly, 4 quarterly or 12 monthly.
- With `pro_rated` true by default, derive current subperiod from `current_date` override or today only if both endpoints are missing.
- Without proration still apply increment rounding.
- Supplying only one endpoint bypasses automatic interval selection. An unrecognized frequency with nonzero annual days fails the divisor lookup.

**Porting notes**

- Related rules are [H-LEAVE-173](/kb/rules/h-leave-2/#h-leave-173), [H-LEAVE-198](/kb/rules/h-leave-2/#h-leave-198), [H-LEAVE-199](/kb/rules/h-leave-2/#h-leave-199).

**Formula**

raw instalment = `annual_leaves` / frequency divisor. Apply joining proration when requested, then increment rounding.

**Evidence** [utils.py L532–557](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L532-L557) `get_monthly_earned_leave`

**Tests cited** `TestLeaveAllocation.test_monthly_credit_not_rounded`, `TestLeaveAllocation.test_pro_rated_allocation_via_scheduler`, `TestLeaveAllocation.test_quarterly_leaves_allocated_pro_rated`, `TestLeaveAllocation.test_half_yearly_leaves_allocated_pro_rated`, `TestLeaveAllocation.test_yearly_leaves_allocated_pro_rated`

---

<a id="h-leave-198"></a>

### H-LEAVE-198 · Instalment rounding

`calculation` · trigger `called-by:get_monthly_earned_leave` · applies to Leave Allocation, Earned Leave Schedule · confidence high

Leave a falsy rounding option unrounded. Exact strings 0.25 and 0.5 select quarter and half day increments. For any other truthy value including numeric fractions use a whole day. Multiply by the reciprocal increment, round to nearest integer with ties to even and divide by the same factor.

**Conditions**

- For any other truthy value including numeric fractions use a whole day.
- Multiply by the reciprocal increment, round to nearest integer with ties to even and divide by the same factor.

**Steps**

1. Leave a falsy rounding option unrounded.
2. Exact strings 0.25 and 0.5 select quarter and half day increments.
3. For any other truthy value including numeric fractions use a whole day.
4. Multiply by the reciprocal increment, round to nearest integer with ties to even and divide by the same factor.

**Formula**

days = round(`earned_leaves` × factor) / factor

**Evidence** [utils.py L572–583](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L572-L583) `round_earned_leaves`

**Tests cited** `TestLeaveAllocation.test_schedule_does_not_exceed_annual_allocation_when_rounded_up`, `TestLeaveAllocation.test_monthly_credit_not_rounded`

---

<a id="h-leave-199"></a>

### H-LEAVE-199 · Calendar earning intervals

`calculation` · trigger `called-by:get_monthly_earned_leave / get_earned_leave_schedule / calculate_leaves_for_passed_period` · applies to Leave Allocation, Earned Leave Schedule · confidence high

Return first and last date of the containing month, quarter or year for those frequencies. Half-Yearly with effective start uses anchored periods, otherwise use year start through year end shifted back six months for months through June and year start plus six months through year end otherwise. Unknown frequency returns null.

**Conditions**

- Half-Yearly with effective start uses anchored periods, otherwise use year start through year end shifted back six months for months through June and year start plus six months through year end otherwise.

**Steps**

1. Return first and last date of the containing month, quarter or year for those frequencies.
2. Half-Yearly with effective start uses anchored periods, otherwise use year start through year end shifted back six months for months through June and year start plus six months through year end otherwise.
3. Unknown frequency returns null.

**Edge cases**

- Half-Yearly with effective start uses anchored periods, otherwise use year start through year end shifted back six months for months through June and year start plus six months through year end otherwise.

**Formula**

calendar half = months one through six or remaining months

**Evidence** [utils.py L560–569](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L560-L569) `get_sub_period_start_and_end`; [utils.py L1097–1101](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1097-L1101) `get_semester_start`; [utils.py L1104–1108](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1104-L1108) `get_semester_end`

**Tests cited** `TestLeaveAllocation.test_schedule_for_quaterly_earned_leave_allocated_on_last_day`, `TestLeaveAllocation.test_schedule_for_half_yearly_earned_leave_allocated_on_last_day`, `TestLeaveAllocation.test_schedule_for_yearly_earned_leave_allocated_on_last_day`

---

<a id="h-leave-200"></a>

### H-LEAVE-200 · Anchored half years

`calculation` · trigger `called-by:get_sub_period_start_and_end / get_expected_allocation_date_for_period / calculate_periods_passed` · applies to Leave Allocation, Earned Leave Schedule · confidence high

Parse effective start and target. Compute month offset and decrement if target day number is smaller than anchor day unless target is month end. Floor-divide by six, multiply by six and add that many months to anchor. End one day before six months after computed start.

**Conditions**

- Compute month offset and decrement if target day number is smaller than anchor day unless target is month end.
- End one day before six months after computed start.

**Steps**

1. Parse effective start and target.
2. Compute month offset and decrement if target day number is smaller than anchor day unless target is month end.
3. Floor-divide by six, multiply by six and add that many months to anchor.
4. End one day before six months after computed start.

**Formula**

offset = 12 × year difference + month difference − applicable correction

**Evidence** [utils.py L1111–1117](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1111-L1117) `get_complete_month_count`; [utils.py L1120–1130](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L1120-L1130) `get_half_year_periods`

**Tests cited** `TestLeavePolicyAssignment.test_half_yearly_earned_leave_schedule_based_on_leave_period`, `TestLeavePolicyAssignment.test_half_yearly_earned_leave_schedule_based_on_joining_date`, `TestLeavePolicyAssignment.test_half_yearly_earned_leave_schedule_based_on_joining_date_mid_month_first_day`, `TestLeavePolicyAssignment.test_half_yearly_earned_leave_schedule_based_on_joining_date_mid_month_last_day`

---

<a id="h-leave-201"></a>

### H-LEAVE-201 · Expected credit day

`calculation` · trigger `called-by:allocate_earned_leaves / get_earned_leave_schedule` · applies to Leave Allocation, Earned Leave Schedule · confidence high

Select first or last day of the containing month, quarter, half year or year. For half years use anchored periods with effective start, calendar semesters otherwise. Monthly Date of Joining replaces year and month on the joining date, falling back to target month end on invalid day or missing attribute. Unsupported keys have no default.

**Conditions**

- For half years use anchored periods with effective start, calendar semesters otherwise.
- Monthly Date of Joining replaces year and month on the joining date, falling back to target month end on invalid day or missing attribute.
- Unsupported keys have no default.

**Steps**

1. Select first or last day of the containing month, quarter, half year or year.
2. For half years use anchored periods with effective start, calendar semesters otherwise.
3. Monthly Date of Joining replaces year and month on the joining date, falling back to target month end on invalid day or missing attribute.
4. Unsupported keys have no default.

**Edge cases**

- For half years use anchored periods with effective start, calendar semesters otherwise.
- Monthly Date of Joining replaces year and month on the joining date, falling back to target month end on invalid day or missing attribute.
- Unsupported keys have no default.

**Formula**

expected day = selected period boundary or monthly joining anniversary

**Evidence** [utils.py L642–674](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L642-L674) `get_expected_allocation_date_for_period`

**Tests cited** `TestLeaveAllocation.test_schedule_when_doj_is_end_of_big_month`, `TestLeaveAllocation.test_allocate_on_first_day`, `TestLeaveAllocation.test_allocate_on_last_day`, `TestLeaveAllocation.test_allocate_on_date_of_joining`, `TestLeaveAllocation.test_quarterly_earned_leaves_allocated_by_the_scheduler`, `TestLeaveAllocation.test_half_yearly_earned_leaves_allocated_by_the_scheduler`

---

<a id="h-leave-202"></a>

### H-LEAVE-202 · Eligible earned allocations

`integration` · trigger `called-by:allocate_earned_leaves` · applies to Leave Allocation, Earned Leave Schedule · confidence high

For every earned Leave Type read name, maximum, frequency, rounding and allocation day. Select submitted allocations of that type covering the date inclusively with nonnull policy and assignment and joined employee status unequal to Left. Left join schedule and group by allocation name, returning identifiers, dates, policy links and schedule row count or an empty list.

**Conditions**

- Select submitted allocations of that type covering the date inclusively with nonnull policy and assignment and joined employee status unequal to Left.

**Steps**

1. For every earned Leave Type read name, maximum, frequency, rounding and allocation day.
2. Select submitted allocations of that type covering the date inclusively with nonnull policy and assignment and joined employee status unequal to Left.
3. Left join schedule and group by allocation name, returning identifiers, dates, policy links and schedule row count or an empty list.

**Settings**

- For every earned Leave Type read name, maximum, frequency, rounding and allocation day.

**Edge cases**

- Left join schedule and group by allocation name, returning identifiers, dates, policy links and schedule row count or an empty list.

**Evidence** [utils.py L586–617](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L586-L617) `get_leave_allocations`; [utils.py L620–631](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L620-L631) `get_earned_leaves`

**Tests cited** `TestLeaveAllocation.test_earned_leave_allocation`, `TestLeaveAllocation.test_allocating_earned_leave_when_schedule_doesnt_exist`

---

<a id="h-leave-203"></a>

### H-LEAVE-203 · Choose daily instalments

`automation` · trigger `scheduler:daily_long` · applies to Leave Allocation, Earned Leave Schedule · confidence high

For each eligible grant use `current_date` override or today. With schedule rows fetch one unattempted row for parent and that exact date, defaulting to absent date and quantity. Otherwise fetch joining date, calculate expected day without effective anchor and calculate the prorated instalment using policy annual days, frequency and rounding. Both paths read annual quota by policy and type. Skip missing dates or any unequal to today without catch-up. The unscheduled path reads annual entitlement again during calculation. The scheduled path has no separate allocation flag filter.

**Conditions**

- For each eligible grant use `current_date` override or today.
- With schedule rows fetch one unattempted row for parent and that exact date, defaulting to absent date and quantity.
- Otherwise fetch joining date, calculate expected day without effective anchor and calculate the prorated instalment using policy annual days, frequency and rounding.
- Skip missing dates or any unequal to today without catch-up.

**Steps**

1. For each eligible grant use `current_date` override or today.
2. With schedule rows fetch one unattempted row for parent and that exact date, defaulting to absent date and quantity.
3. Otherwise fetch joining date, calculate expected day without effective anchor and calculate the prorated instalment using policy annual days, frequency and rounding.
4. Both paths read annual quota by policy and type.
5. Skip missing dates or any unequal to today without catch-up.
6. The unscheduled path reads annual entitlement again during calculation. The scheduled path has no separate allocation flag filter.

**Edge cases**

- With schedule rows fetch one unattempted row for parent and that exact date, defaulting to absent date and quantity.
- Otherwise fetch joining date, calculate expected day without effective anchor and calculate the prorated instalment using policy annual days, frequency and rounding.
- Skip missing dates or any unequal to today without catch-up.
- The unscheduled path reads annual entitlement again during calculation. The scheduled path has no separate allocation flag filter.

**Porting notes**

- Related rules are [H-LEAVE-202](/kb/rules/h-leave-2/#h-leave-202), [H-LEAVE-201](/kb/rules/h-leave-2/#h-leave-201), [H-LEAVE-197](/kb/rules/h-leave-2/#h-leave-197).

**Evidence** [utils.py L382–408](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L382-L408) `allocate_earned_leaves`; [utils.py L420–425](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L420-L425) `get_upcoming_earned_leave_from_schedule`; [utils.py L428–433](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L428-L433) `get_annual_allocation_from_policy`; [utils.py L436–444](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L436-L444) `calculate_upcoming_earned_leave`; [hooks.py L279–282](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L279-L282) `<module>`

**Tests cited** `TestLeaveAllocation.test_earned_leave_allocation`, `TestLeaveAllocation.test_pro_rated_allocation_via_scheduler`, `TestLeaveAllocation.test_quarterly_earned_leaves_allocated_by_the_scheduler`, `TestLeaveAllocation.test_half_yearly_earned_leaves_allocated_by_the_scheduler`, `TestLeaveAllocation.test_yearly_leaves_allocated_by_scheduler`, `TestLeaveAllocation.test_allocating_earned_leave_when_schedule_doesnt_exist`

---

<a id="h-leave-204"></a>

### H-LEAVE-204 · Process due credits

`automation` · trigger `scheduler:daily_long` · applies to Leave Allocation, Earned Leave Schedule · confidence high

Only for a matching date attempt the earned update. Catch exceptions from that update per allocation, log failure and collect its name. After all loops send one email if any failed. Earlier selection errors lie outside the handler.

**Conditions**

- Only for a matching date attempt the earned update.
- After all loops send one email if any failed.

**Steps**

1. Only for a matching date attempt the earned update.
2. Catch exceptions from that update per allocation, log failure and collect its name.
3. After all loops send one email if any failed.
4. Earlier selection errors lie outside the handler.

**Porting notes**

- No explicit per-allocation savepoint surrounds these writes.
- Related rules are [H-LEAVE-205](/kb/rules/h-leave-2/#h-leave-205), [H-LEAVE-206](/kb/rules/h-leave-2/#h-leave-206), [H-LEAVE-207](/kb/rules/h-leave-2/#h-leave-207), [H-LEAVE-208](/kb/rules/h-leave-2/#h-leave-208), [H-LEAVE-209](/kb/rules/h-leave-2/#h-leave-209), [H-LEAVE-210](/kb/rules/h-leave-2/#h-leave-210).

**Evidence** [utils.py L407–417](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L407-L417) `allocate_earned_leaves`; [hooks.py L279–282](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L279-L282) `<module>`

**Tests cited** `TestLeaveAllocation.test_error_logging_failed_allocations`, `TestLeaveAllocation.test_send_email_for_failed_allocations`

---

<a id="h-leave-205"></a>

### H-LEAVE-205 · Remaining policy quota

`calculation` · trigger `called-by:allocate_earned_leaves / retry_failed_allocations` · applies to Leave Allocation, Earned Leave Schedule · confidence high

Reload the grant and round annual entitlement at total field precision. Only for positive nonyearly credits, subtract existing noncarry ledger count from rounded annual quantity, floor at zero and limit the credit to this remainder. Yearly and nonpositive inputs bypass this cap.

**Conditions**

- The scheduler has a credit due today or a manual retry selected a previously failed schedule date.
- Only for positive nonyearly credits, subtract existing noncarry ledger count from rounded annual quantity, floor at zero and limit the credit to this remainder.

**Steps**

1. Reload the grant and round annual entitlement at total field precision.
2. Only for positive nonyearly credits, subtract existing noncarry ledger count from rounded annual quantity, floor at zero and limit the credit to this remainder.
3. Yearly and nonpositive inputs bypass this cap.

**Edge cases**

- Only for positive nonyearly credits, subtract existing noncarry ledger count from rounded annual quantity, floor at zero and limit the credit to this remainder.

**Porting notes**

- Related rules are [H-LEAVE-074](/kb/rules/h-leave-1/#h-leave-074), [H-LEAVE-383](/kb/rules/h-leave-4/#h-leave-383).

**Formula**

allowed = min(request, max(rounded annual − existing count, 0))

**Evidence** [utils.py L447–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L447-L456) `update_previous_leave_allocation`; [leave_allocation.py L435–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L435-L456) `LeaveAllocation.retry_failed_allocations`; [utils.py L407–417](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L407-L417) `allocate_earned_leaves`

**Tests cited** `TestLeaveAllocation.test_overallocation_when_annual_allocation_is_not_divisible`, `TestLeaveAllocation.test_overallocation_without_earned_leave_schedule`, `TestLeaveAllocation.test_existing_schedule_completes_without_quota_failure`, `TestLeaveAllocation.test_legacy_allocation_without_schedule_completes_without_quota_failure`, `TestLeaveAllocation.test_retry_failed_allocation_credits_remaining_annual_quota`

---

<a id="h-leave-206"></a>

### H-LEAVE-206 · Remaining type quota

`validation` · trigger `called-by:allocate_earned_leaves / LeaveAllocation.retry_failed_allocations` · applies to Leave Allocation, Earned Leave Schedule · confidence high

For a still positive credit and truthy type maximum subtract current total from maximum. If room is nonpositive reject the allocation and direct raising the limit and retrying. Otherwise trim excess to remaining room. Zero credits skip even a full ceiling.

**Conditions**

- The scheduler has a credit due today or a manual retry selected a previously failed schedule date.
- If room is nonpositive reject the allocation and direct raising the limit and retrying.
- Otherwise trim excess to remaining room.
- Zero credits skip even a full ceiling.

**Refused when**

- If a positive earned credit faces a configured maximum with no remaining capacity, refuse the credit and instruct the user to raise the ceiling and retry.

**Edge cases**

- Otherwise trim excess to remaining room.
- Zero credits skip even a full ceiling.

**Formula**

room = `max_leaves_allowed` − `total_leaves_allocated`

**Evidence** [utils.py L458–469](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L458-L469) `update_previous_leave_allocation`; [leave_allocation.py L435–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L435-L456) `LeaveAllocation.retry_failed_allocations`; [utils.py L407–417](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L407-L417) `allocate_earned_leaves`

**Tests cited** `TestLeaveAllocation.test_overallocation`, `TestLeaveAllocation.test_overallocation_with_carry_forwarding`, `TestLeaveAllocation.test_exceed_newly_allocated_leaves`

---

<a id="h-leave-207"></a>

### H-LEAVE-207 · Incremental posting

`posting` · trigger `called-by:allocate_earned_leaves / LeaveAllocation.retry_failed_allocations` · applies to Leave Allocation, Earned Leave Schedule · confidence high

Only for nonzero earned days increase stored total without modifying timestamp and post that increment. The shared additional posting routine sets in-memory new days to the signed increment, start to its effective date and unused to zero, then posts noncarry days through the original end. It does not itself persist those temporary fields.

**Conditions**

- The scheduler has a credit due today or a manual retry selected a previously failed schedule date.
- Only for nonzero earned days increase stored total without modifying timestamp and post that increment.

**Steps**

1. Only for nonzero earned days increase stored total without modifying timestamp and post that increment.
2. The shared additional posting routine sets in-memory new days to the signed increment, start to its effective date and unused to zero, then posts noncarry days through the original end.
3. It does not itself persist those temporary fields.

**Edge cases**

- Only for nonzero earned days increase stored total without modifying timestamp and post that increment.
- The shared additional posting routine sets in-memory new days to the signed increment, start to its effective date and unused to zero, then posts noncarry days through the original end.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Signed increment days | Removal follows the allocation transaction. |

**Evidence** [utils.py L471–477](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L471-L477) `update_previous_leave_allocation`; [utils.py L634–639](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L634-L639) `create_additional_leave_ledger_entry`; [leave_allocation.py L321–327](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L321-L327) `LeaveAllocation.create_leave_ledger_entry`; [leave_allocation.py L435–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L435-L456) `LeaveAllocation.retry_failed_allocations`; [utils.py L407–417](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L407-L417) `allocate_earned_leaves`

**Tests cited** `TestLeaveAllocation.test_earned_leave_allocation`, `TestLeaveAllocation.test_retry_failed_allocation_credits_remaining_annual_quota`, `TestLeaveAllocation.test_allocate_leaves_manually`

---

<a id="h-leave-208"></a>

### H-LEAVE-208 · Complete schedule rows

`state` · trigger `called-by:allocate_earned_leaves / LeaveAllocation.retry_failed_allocations` · applies to Leave Allocation, Earned Leave Schedule · confidence high

Even for zero credited days update all schedule rows matching allocation parent and effective date. Mark allocated and attempted, set origin to supplied value or Scheduler by default, replace quantity with actual credit, clear failure flag and blank failure reason.

**Conditions**

- The scheduler has a credit due today or a manual retry selected a previously failed schedule date.
- Mark allocated and attempted, set origin to supplied value or Scheduler by default, replace quantity with actual credit, clear failure flag and blank failure reason.

**Steps**

1. Even for zero credited days update all schedule rows matching allocation parent and effective date.
2. Mark allocated and attempted, set origin to supplied value or Scheduler by default, replace quantity with actual credit, clear failure flag and blank failure reason.

**Edge cases**

- Even for zero credited days update all schedule rows matching allocation parent and effective date.

**Evidence** [utils.py L447–449](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L447-L449) `update_previous_leave_allocation`; [utils.py L479–492](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L479-L492) `update_previous_leave_allocation`; [leave_allocation.py L435–456](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_allocation/leave_allocation.py#L435-L456) `LeaveAllocation.retry_failed_allocations`; [utils.py L407–417](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L407-L417) `allocate_earned_leaves`

**Tests cited** `TestLeaveAllocation.test_existing_schedule_completes_without_quota_failure`, `TestLeaveAllocation.test_retry_failed_allocation_credits_remaining_annual_quota`, `TestLeaveAllocation.test_retry_failed_allocations`, `TestLeaveAllocation.test_exceed_newly_allocated_leaves`

---

<a id="h-leave-209"></a>

### H-LEAVE-209 · Record credit failure

`state` · trigger `called-by:allocate_earned_leaves` · applies to Leave Allocation, Earned Leave Schedule · confidence high

Log the exception for Leave Allocation. For all rows of that allocation on parsed `current_date` or today set attempted and failed and store a reason based on the error log method with a log referral. Leave other flags unchanged.

**Conditions**

- For all rows of that allocation on parsed `current_date` or today set attempted and failed and store a reason based on the error log method with a log referral.

**Steps**

1. Log the exception for Leave Allocation.
2. For all rows of that allocation on parsed `current_date` or today set attempted and failed and store a reason based on the error log method with a log referral.
3. Leave other flags unchanged.

**Edge cases**

- Leave other flags unchanged.

**Evidence** [utils.py L495–505](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L495-L505) `log_allocation_error`

**Tests cited** `TestLeaveAllocation.test_error_logging_failed_allocations`

---

<a id="h-leave-210"></a>

### H-LEAVE-210 · Notify failed credits

`automation` · trigger `called-by:allocate_earned_leaves` · applies to Leave Allocation, Earned Leave Schedule · confidence high

Collect distinct enabled User parent names from HR Manager role rows with User parent type. Send to these recipients with links to failed allocations and error log, without a separate empty recipient check.

**Conditions**

- Collect distinct enabled User parent names from HR Manager role rows with User parent type.
- Send to these recipients with links to failed allocations and error log, without a separate empty recipient check.

**Steps**

1. Collect distinct enabled User parent names from HR Manager role rows with User parent type.
2. Send to these recipients with links to failed allocations and error log, without a separate empty recipient check.

**Edge cases**

- Send to these recipients with links to failed allocations and error log, without a separate empty recipient check.

**Evidence** [utils.py L508–528](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L508-L528) `send_email_for_failed_allocations`

**Tests cited** `TestLeaveAllocation.test_send_email_for_failed_allocations`

---

<a id="h-leave-211"></a>

### H-LEAVE-211 · Automatic encashment candidates

`automation` · trigger `scheduler:daily_long` · applies to Leave Encashment · confidence high

Only with HR Settings `auto_leave_encashment` enabled, default off, collect all Leave Type names permitting encashment. Fetch every matching allocation ending yesterday with employee, period, type, end, total and new days regardless of status or prior drafts. Pass the list to draft creation.

**Conditions**

- Only with HR Settings `auto_leave_encashment` enabled, default off, collect all Leave Type names permitting encashment.
- Fetch every matching allocation ending yesterday with employee, period, type, end, total and new days regardless of status or prior drafts.

**Steps**

1. Only with HR Settings `auto_leave_encashment` enabled, default off, collect all Leave Type names permitting encashment.
2. Fetch every matching allocation ending yesterday with employee, period, type, end, total and new days regardless of status or prior drafts.
3. Pass the list to draft creation.

**Settings**

- Only with HR Settings `auto_leave_encashment` enabled, default off, collect all Leave Type names permitting encashment.

**Porting notes**

- Related rules are [H-LEAVE-212](/kb/rules/h-leave-2/#h-leave-212).

**Evidence** [utils.py L355–379](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/utils.py#L355-L379) `generate_leave_encashment`; [hooks.py L279–282](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L279-L282) `<module>`; [hr_settings.json L103–109](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/hr_settings/hr_settings.json#L103-L109) `<module>`

---

<a id="h-leave-212"></a>

### H-LEAVE-212 · Expiry drafts

`state` · trigger `called-by:generate_leave_encashment` · applies to Leave Encashment · confidence high

For each supplied allocation skip missing employee or end and cases without a submitted employee salary assignment starting by allocation end, latest start first limited to one. Otherwise insert an encashment draft ignoring permissions with period, employee, type and end as encashment date. Do not submit.

**Conditions**

- For each supplied allocation skip missing employee or end and cases without a submitted employee salary assignment starting by allocation end, latest start first limited to one.
- Otherwise insert an encashment draft ignoring permissions with period, employee, type and end as encashment date.

**Steps**

1. For each supplied allocation skip missing employee or end and cases without a submitted employee salary assignment starting by allocation end, latest start first limited to one.
2. Otherwise insert an encashment draft ignoring permissions with period, employee, type and end as encashment date.
3. Do not submit.

**Edge cases**

- For each supplied allocation skip missing employee or end and cases without a submitted employee salary assignment starting by allocation end, latest start first limited to one.
- Otherwise insert an encashment draft ignoring permissions with period, employee, type and end as encashment date.

**Evidence** [leave_encashment.py L338–352](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L338-L352) `create_leave_encashment`; [salary_structure_assignment.py L554–571](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L554-L571) `get_assigned_salary_structure`

---

<a id="h-leave-213"></a>

### H-LEAVE-213 · Encashment validation order

`defaulting` · trigger `validate` · applies to Leave Encashment · confidence high

Fill name, check activity and default missing `encashment_date` to today. Calculate leave details and set status. Unless `pay_via_payment_entry` is enabled, resolve the salary structure again.

**Conditions**

- Fill name, check activity and default missing `encashment_date` to today.
- Unless `pay_via_payment_entry` is enabled, resolve the salary structure again.

**Steps**

1. Fill name, check activity and default missing `encashment_date` to today.
2. Calculate leave details and set status.
3. Unless `pay_via_payment_entry` is enabled, resolve the salary structure again.

**Settings**

- Unless `pay_via_payment_entry` is enabled, resolve the salary structure again.

**Edge cases**

- Fill name, check activity and default missing `encashment_date` to today.

**Porting notes**

- Related rules are [H-LEAVE-254](/kb/rules/h-leave-3/#h-leave-254), [H-LEAVE-275](/kb/rules/h-leave-3/#h-leave-275), [H-LEAVE-214](/kb/rules/h-leave-2/#h-leave-214), [H-LEAVE-226](/kb/rules/h-leave-2/#h-leave-226), [H-LEAVE-215](/kb/rules/h-leave-2/#h-leave-215).

**Evidence** [leave_encashment.py L22–30](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L22-L30) `LeaveEncashment.validate`

---

<a id="h-leave-214"></a>

### H-LEAVE-214 · Encashment preview

`integration` · trigger `api:hrms.hr.doctype.leave_encashment.leave_encashment.LeaveEncashment.get_leave_details_for_encashment` · applies to Leave Encashment · confidence high

Populate balance and allocation first, then actual encashable days, chosen days and finally the amount on the calling document.

**Conditions**

- Populate balance and allocation first, then actual encashable days, chosen days and finally the amount on the calling document.

**Porting notes**

- Related rules are [H-LEAVE-216](/kb/rules/h-leave-2/#h-leave-216), [H-LEAVE-217](/kb/rules/h-leave-2/#h-leave-217), [H-LEAVE-218](/kb/rules/h-leave-2/#h-leave-218), [H-LEAVE-219](/kb/rules/h-leave-2/#h-leave-219), [H-LEAVE-220](/kb/rules/h-leave-2/#h-leave-220).

**Evidence** [leave_encashment.py L79–83](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L79-L83) `LeaveEncashment.get_leave_details_for_encashment`

**Tests cited** `TestLeaveEncashment.test_leave_balance_value_and_amount`

---

<a id="h-leave-215"></a>

### H-LEAVE-215 · Structure at encashment

`validation` · trigger `called-by:set_encashment_amount / validate` · applies to Leave Encashment · confidence high

When amount calculation lacks a cached structure attribute, look up the latest submitted employee salary assignment starting by encashment date, descending by start with limit one. Missing employee or date yields no result. Reject if unresolved, identifying employee and date. A cached attribute bypasses the amount routine’s lookup even if empty.

**Conditions**

- When amount calculation lacks a cached structure attribute, look up the latest submitted employee salary assignment starting by encashment date, descending by start with limit one.
- Missing employee or date yields no result.
- Reject if unresolved, identifying employee and date.

**Refused when**

- Refuse an unresolved salary structure and identify the employee and effective date that require a salary assignment.

**Edge cases**

- Missing employee or date yields no result.
- A cached attribute bypasses the amount routine’s lookup even if empty.

**Evidence** [leave_encashment.py L32–39](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L32-L39) `LeaveEncashment.set_salary_structure`; [salary_structure_assignment.py L554–571](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L554-L571) `get_assigned_salary_structure`; [leave_encashment.py L180–182](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L180-L182) `LeaveEncashment.set_encashment_amount`

**Tests cited** `TestLeaveEncashment.test_leave_encashment_based_on_salary_structure_assignment`

---

<a id="h-leave-216"></a>

### H-LEAVE-216 · Balance for sale

`calculation` · trigger `called-by:get_leave_details_for_encashment` · applies to Leave Encashment · confidence high

Find the first submitted employee and type grant covering `encashment_date` or today inclusively without explicit order. If missing, refuse for absent allocation naming employee and type. Otherwise link it and subtract transferred-out days from total then add signed usage from grant start through encashment date.

**Conditions**

- Find the first submitted employee and type grant covering `encashment_date` or today inclusively without explicit order.
- If missing, refuse for absent allocation naming employee and type.
- Otherwise link it and subtract transferred-out days from total then add signed usage from grant start through encashment date.

**Steps**

1. Find the first submitted employee and type grant covering `encashment_date` or today inclusively without explicit order.
2. If missing, refuse for absent allocation naming employee and type.
3. Otherwise link it and subtract transferred-out days from total then add signed usage from grant start through encashment date.

**Refused when**

- Refuse a cash-out without a submitted allocation covering the chosen date and identify the employee and leave type.

**Edge cases**

- Find the first submitted employee and type grant covering `encashment_date` or today inclusively without explicit order.
- If missing, refuse for absent allocation naming employee and type.
- Otherwise link it and subtract transferred-out days from total then add signed usage from grant start through encashment date.

**Porting notes**

- Related rules are [H-LEAVE-143](/kb/rules/h-leave-2/#h-leave-143), [H-LEAVE-144](/kb/rules/h-leave-2/#h-leave-144), [H-LEAVE-145](/kb/rules/h-leave-2/#h-leave-145).

**Formula**

`leave_balance` = `total_leaves_allocated` − `carry_forwarded_leaves_count` + signed usage

**Evidence** [leave_encashment.py L136–153](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L136-L153) `LeaveEncashment.set_leave_balance`; [leave_encashment.py L227–248](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L227-L248) `LeaveEncashment.get_leave_allocation`

**Tests cited** `TestLeaveEncashment.test_leave_balance_value_and_amount`, `TestLeaveEncashment.test_unused_leaves_after_leave_encashment_for_carry_forwarding_leave_type`

---

<a id="h-leave-217"></a>

### H-LEAVE-217 · Type eligibility for sale

`validation` · trigger `called-by:get_leave_details_for_encashment` · applies to Leave Encashment · confidence high

Read cached Leave Type permission, protected quantity and maximum. Reject a type without `allow_encashment` as ineligible. Initialize `actual_encashable_days` to the balance otherwise.

**Conditions**

- Reject a type without `allow_encashment` as ineligible.
- Initialize `actual_encashable_days` to the balance otherwise.

**Settings**

- Read cached Leave Type permission, protected quantity and maximum.

**Refused when**

- Reject a type without `allow_encashment` as ineligible.

**Edge cases**

- Reject a type without `allow_encashment` as ineligible.
- Initialize `actual_encashable_days` to the balance otherwise.

**Evidence** [leave_encashment.py L85–91](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L85-L91) `LeaveEncashment.get_encashment_settings`; [leave_encashment.py L93–99](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L93-L99) `LeaveEncashment.set_actual_encashable_days`

---

<a id="h-leave-218"></a>

### H-LEAVE-218 · Protected and maximum days

`calculation` · trigger `called-by:get_leave_details_for_encashment` · applies to Leave Encashment · confidence high

Start with the balance. For truthy `non_encashable_leaves` subtract them with a floor of zero and display the exclusion. Then if `max_encashable_leaves` is truthy take the smaller of this ceiling and the current quantity and announce the limit even if unchanged. Both notices link the type.

**Conditions**

- Start with the balance.
- For truthy `non_encashable_leaves` subtract them with a floor of zero and display the exclusion.
- Then if `max_encashable_leaves` is truthy take the smaller of this ceiling and the current quantity and announce the limit even if unchanged.

**Steps**

1. Start with the balance.
2. For truthy `non_encashable_leaves` subtract them with a floor of zero and display the exclusion.
3. Then if `max_encashable_leaves` is truthy take the smaller of this ceiling and the current quantity and announce the limit even if unchanged.
4. Both notices link the type.

**Settings**

- For truthy `non_encashable_leaves` subtract them with a floor of zero and display the exclusion.
- Then if `max_encashable_leaves` is truthy take the smaller of this ceiling and the current quantity and announce the limit even if unchanged.
- Both notices link the type.

**Edge cases**

- For truthy `non_encashable_leaves` subtract them with a floor of zero and display the exclusion.
- Then if `max_encashable_leaves` is truthy take the smaller of this ceiling and the current quantity and announce the limit even if unchanged.

**Formula**

available = balance subject first to protected days and then to ceiling

**Evidence** [leave_encashment.py L98–121](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L98-L121) `LeaveEncashment.set_actual_encashable_days`

**Tests cited** `TestLeaveEncashment.test_non_encashable_leaves_setting`, `TestLeaveEncashment.test_max_encashable_leaves_setting`, `TestLeaveEncashment.test_max_encashable_leaves_and_non_encashable_leaves_setting`

---

<a id="h-leave-219"></a>

### H-LEAVE-219 · Requested sale quantity

`validation` · trigger `called-by:get_leave_details_for_encashment` · applies to Leave Encashment · confidence high

Default a falsy request including zero to all actual encashable days. Reject a greater request and report the available limit. There is no lower bound here.

**Conditions**

- Reject a greater request and report the available limit.
- There is no lower bound here.

**Refused when**

- Refuse a request above the actual encashable days and show the available limit.

**Edge cases**

- Default a falsy request including zero to all actual encashable days.
- There is no lower bound here.

**Porting notes**

- Preserve the separate nonnegative field constraint in [H-LEAVE-352](/kb/rules/h-leave-3/#h-leave-352).

**Evidence** [leave_encashment.py L123–134](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L123-L134) `LeaveEncashment.set_encashment_days`

**Tests cited** `TestLeaveEncashment.test_leave_balance_value_and_amount`

---

<a id="h-leave-220"></a>

### H-LEAVE-220 · Encashment valuation

`calculation` · trigger `called-by:get_leave_details_for_encashment` · applies to Leave Encashment · confidence high

Resolve salary structure if its attribute is absent. Read `leave_encashment_amount_per_day` for the employee and structure from a submitted assignment starting by the encashment date, latest start first. If falsy try the structure rate then zero. Multiply by chosen days only for a positive rate, otherwise set zero without additional rounding.

**Conditions**

- Resolve salary structure if its attribute is absent.
- If falsy try the structure rate then zero.
- Multiply by chosen days only for a positive rate, otherwise set zero without additional rounding.

**Steps**

1. Resolve salary structure if its attribute is absent.
2. Read `leave_encashment_amount_per_day` for the employee and structure from a submitted assignment starting by the encashment date, latest start first.
3. If falsy try the structure rate then zero.
4. Multiply by chosen days only for a positive rate, otherwise set zero without additional rounding.

**Edge cases**

- Resolve salary structure if its attribute is absent.
- If falsy try the structure rate then zero.
- Multiply by chosen days only for a positive rate, otherwise set zero without additional rounding.

**Porting notes**

- Related rules are [H-LEAVE-215](/kb/rules/h-leave-2/#h-leave-215).

**Formula**

`encashment_amount` = `encashment_days` × positive daily rate, else zero

**Evidence** [leave_encashment.py L180–205](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L180-L205) `LeaveEncashment.set_encashment_amount`

**Tests cited** `TestLeaveEncashment.test_leave_balance_value_and_amount`, `TestLeaveEncashment.test_leave_encashment_based_on_salary_structure_assignment`

---

<a id="h-leave-221"></a>

### H-LEAVE-221 · Positive payout

`validation` · trigger `before_submit` · applies to Leave Encashment · confidence high

Before submission reject a missing, zero or negative amount and require a valid positive payout.

**Conditions**

- Before submission reject a missing, zero or negative amount and require a valid positive payout.

**Refused when**

- Before submission reject a missing, zero or negative amount and require a valid positive payout.

**Edge cases**

- Before submission reject a missing, zero or negative amount and require a valid positive payout.

**Evidence** [leave_encashment.py L41–43](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L41-L43) `LeaveEncashment.before_submit`

---

<a id="h-leave-222"></a>

### H-LEAVE-222 · Settlement routing

`state` · trigger `on_submit` · applies to Leave Encashment · confidence high

On submit fill a missing grant link from the covering allocation. If `pay_via_payment_entry` create accounting entries, otherwise additional salary. Then read and increment `total_leaves_encashed` on the linked grant by chosen days and post leave movements.

**Conditions**

- On submit fill a missing grant link from the covering allocation.
- If `pay_via_payment_entry` create accounting entries, otherwise additional salary.
- Then read and increment `total_leaves_encashed` on the linked grant by chosen days and post leave movements.

**Steps**

1. On submit fill a missing grant link from the covering allocation.
2. If `pay_via_payment_entry` create accounting entries, otherwise additional salary.
3. Then read and increment `total_leaves_encashed` on the linked grant by chosen days and post leave movements.

**Edge cases**

- On submit fill a missing grant link from the covering allocation.
- If `pay_via_payment_entry` create accounting entries, otherwise additional salary.

**Porting notes**

- The counter write is separate from the read.
- Related rules are [H-LEAVE-229](/kb/rules/h-leave-2/#h-leave-229), [H-LEAVE-223](/kb/rules/h-leave-2/#h-leave-223), [H-LEAVE-224](/kb/rules/h-leave-2/#h-leave-224).

**Evidence** [leave_encashment.py L45–55](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L45-L55) `LeaveEncashment.on_submit`; [leave_encashment.py L171–178](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L171-L178) `LeaveEncashment.set_encashed_leaves_in_allocation`

**Tests cited** `TestLeaveEncashment.test_leave_balance_value_and_amount`, `TestLeaveEncashment.test_creation_of_leave_ledger_entry_on_submit`, `TestLeaveEncashment.test_status_of_leave_encashment_after_payment_via_payment_entry_and_fnf`

---

<a id="h-leave-223"></a>

### H-LEAVE-223 · Payroll settlement

`state` · trigger `on_submit` · applies to Leave Encashment · confidence high

When payment entry mode is off, prepare Additional Salary with employee, employee company and encashment currency. Reject a missing `earning_component` and request configuration on Leave Type. Submit with that component, encashment date as payroll date, encashment amount, overwrite disabled and source document type and name. This routine does not assign a backlink.

**Conditions**

- When payment entry mode is off, prepare Additional Salary with employee, employee company and encashment currency.
- Reject a missing `earning_component` and request configuration on Leave Type.
- Submit with that component, encashment date as payroll date, encashment amount, overwrite disabled and source document type and name.

**Steps**

1. When payment entry mode is off, prepare Additional Salary with employee, employee company and encashment currency.
2. Reject a missing `earning_component` and request configuration on Leave Type.
3. Submit with that component, encashment date as payroll date, encashment amount, overwrite disabled and source document type and name.
4. This routine does not assign a backlink.

**Settings**

- Reject a missing `earning_component` and request configuration on Leave Type.
- Submit with that component, encashment date as payroll date, encashment amount, overwrite disabled and source document type and name.

**Refused when**

- Reject a missing `earning_component` and request configuration on Leave Type.

**Edge cases**

- Reject a missing `earning_component` and request configuration on Leave Type.

**Evidence** [leave_encashment.py L155–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L155-L169) `LeaveEncashment.create_additional_salary`; [leave_encashment.py L49–52](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L49-L52) `LeaveEncashment.on_submit`

**Tests cited** `TestLeaveEncashment.test_leave_balance_value_and_amount`, `TestLeaveEncashment.test_status_of_leave_encashment_after_payment_via_salary_slip`

---

<a id="h-leave-224"></a>

### H-LEAVE-224 · Cash-out leave movements

`posting` · trigger `on_submit / on_cancel` · applies to Leave Encashment · confidence high

Post negative `encashment_days` on `encashment_date` as noncarry. If a covering allocation exists ending before today and Leave Type disallows carry, also post positive chosen days at that end without testing for an expiry row. In cancellation mode route both calls to deletion.

**Conditions**

- Post negative `encashment_days` on `encashment_date` as noncarry.
- If a covering allocation exists ending before today and Leave Type disallows carry, also post positive chosen days at that end without testing for an expiry row.

**Steps**

1. Post negative `encashment_days` on `encashment_date` as noncarry.
2. If a covering allocation exists ending before today and Leave Type disallows carry, also post positive chosen days at that end without testing for an expiry row.
3. In cancellation mode route both calls to deletion.

**Settings**

- If a covering allocation exists ending before today and Leave Type disallows carry, also post positive chosen days at that end without testing for an expiry row.

**Edge cases**

- Post negative `encashment_days` on `encashment_date` as noncarry.
- If a covering allocation exists ending before today and Leave Type disallows carry, also post positive chosen days at that end without testing for an expiry row.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| leave | Employee entitlement consumed or expired | Employee entitlement granted or restored | Negative sold days and conditional positive offset | Cancel the linked posting. |

**Evidence** [leave_encashment.py L250–271](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L250-L271) `LeaveEncashment.create_leave_ledger_entry`

**Tests cited** `TestLeaveEncashment.test_creation_of_leave_ledger_entry_on_submit`, `TestLeaveEncashment.test_unused_leaves_after_leave_encashment_for_carry_forwarding_leave_type`, `TestLeaveEncashment.test_leave_expiry_after_leave_encashment_for_non_carry_forwarding_leave_type`

---

<a id="h-leave-225"></a>

### H-LEAVE-225 · Reverse encashment

`state` · trigger `on_cancel` · applies to Leave Encashment · confidence high

Cancel linked Additional Salary if present and blank its link. For a linked grant subtract chosen days from stored encashed days without flooring. Reverse general ledger only in payment entry mode and request leave ledger deletion. Ignore links to GL Entry, Payment Ledger Entry and Advance Payment Ledger Entry and persist refreshed status. Without an additional salary link the controller does not search by reference to cancel payroll.

**Conditions**

- Cancel linked Additional Salary if present and blank its link.
- For a linked grant subtract chosen days from stored encashed days without flooring.
- Reverse general ledger only in payment entry mode and request leave ledger deletion.

**Steps**

1. Cancel linked Additional Salary if present and blank its link.
2. For a linked grant subtract chosen days from stored encashed days without flooring.
3. Reverse general ledger only in payment entry mode and request leave ledger deletion.
4. Ignore links to GL Entry, Payment Ledger Entry and Advance Payment Ledger Entry and persist refreshed status.
5. Without an additional salary link the controller does not search by reference to cancel payroll.

**Edge cases**

- For a linked grant subtract chosen days from stored encashed days without flooring.
- Without an additional salary link the controller does not search by reference to cancel payroll.

**Evidence** [leave_encashment.py L57–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L57-L76) `LeaveEncashment.on_cancel`

**Tests cited** `TestLeaveEncashment.test_creation_of_leave_ledger_entry_on_submit`

---

<a id="h-leave-226"></a>

### H-LEAVE-226 · Encashment payment state

`state` · trigger `validate / on_cancel / on_discard` · applies to Leave Encashment · confidence high

Document status zero maps to Draft, two to Cancelled. For submitted records use Unpaid if floating amount exceeds `paid_amount` rounded at its field precision, otherwise Paid. Other states yield null. With update true persist and notify, otherwise set in memory. Discard directly writes Cancelled.

**Conditions**

- For submitted records use Unpaid if floating amount exceeds `paid_amount` rounded at its field precision, otherwise Paid.
- With update true persist and notify, otherwise set in memory.

**Steps**

1. Document status zero maps to Draft, two to Cancelled.
2. For submitted records use Unpaid if floating amount exceeds `paid_amount` rounded at its field precision, otherwise Paid.
3. Other states yield null.
4. With update true persist and notify, otherwise set in memory.
5. Discard directly writes Cancelled.

**Edge cases**

- Document status zero maps to Draft, two to Cancelled.
- For submitted records use Unpaid if floating amount exceeds `paid_amount` rounded at its field precision, otherwise Paid.
- With update true persist and notify, otherwise set in memory.

**Porting notes**

- Related rules are [H-LEAVE-383](/kb/rules/h-leave-4/#h-leave-383).

**Evidence** [leave_encashment.py L207–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L207-L225) `LeaveEncashment.set_status`; [leave_encashment.py L334–335](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L334-L335) `LeaveEncashment.on_discard`

**Tests cited** `TestLeaveEncashment.test_status_of_leave_encashment_after_payment_via_salary_slip`, `TestLeaveEncashment.test_status_of_leave_encashment_after_payment_via_payment_entry_and_fnf`, `TestLeaveEncashment.test_status_on_discard`

---

<a id="h-leave-227"></a>

### H-LEAVE-227 · Salary slip settlement feedback

`state` · trigger `Salary Slip on_submit / on_cancel` · applies to Leave Encashment · confidence high

On salary slip submission or cancellation select submitted Additional Salary rows for this employee with payroll dates inside the slip inclusive and references to Leave Encashment or Gratuity. Only for rows whose names occur in slip earnings, directly set referenced status Paid for submitted slips and Unpaid otherwise. No matching rows cause no writes.

**Conditions**

- On salary slip submission or cancellation select submitted Additional Salary rows for this employee with payroll dates inside the slip inclusive and references to Leave Encashment or Gratuity.
- Only for rows whose names occur in slip earnings, directly set referenced status Paid for submitted slips and Unpaid otherwise.
- No matching rows cause no writes.

**Steps**

1. On salary slip submission or cancellation select submitted Additional Salary rows for this employee with payroll dates inside the slip inclusive and references to Leave Encashment or Gratuity.
2. Only for rows whose names occur in slip earnings, directly set referenced status Paid for submitted slips and Unpaid otherwise.
3. No matching rows cause no writes.

**Edge cases**

- Only for rows whose names occur in slip earnings, directly set referenced status Paid for submitted slips and Unpaid otherwise.
- No matching rows cause no writes.

**Evidence** [leave_encashment.py L163–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L163-L169) `LeaveEncashment.create_additional_salary`; [salary_slip.py L209–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L209-L234) `<module>`; [salary_slip.py L246–249](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L246-L249) `<module>`

**Tests cited** `TestLeaveEncashment.test_status_of_leave_encashment_after_payment_via_salary_slip`

---

<a id="h-leave-228"></a>

### H-LEAVE-228 · Advance payment reconciliation

`calculation` · trigger `called-by:update_voucher_outstanding` · applies to Leave Encashment · confidence high

Take the absolute sum of amounts on undelinked Advance Payment Ledger Entry rows matching company and against voucher type and number, default zero. Refuse a floating paid total above encashment amount as overpayment. Otherwise persist `paid_amount` then persist refreshed status and notify.

**Conditions**

- Take the absolute sum of amounts on undelinked Advance Payment Ledger Entry rows matching company and against voucher type and number, default zero.
- Otherwise persist `paid_amount` then persist refreshed status and notify.

**Steps**

1. Take the absolute sum of amounts on undelinked Advance Payment Ledger Entry rows matching company and against voucher type and number, default zero.
2. Refuse a floating paid total above encashment amount as overpayment.
3. Otherwise persist `paid_amount` then persist refreshed status and notify.

**Refused when**

- Refuse a floating paid total above encashment amount as overpayment.

**Edge cases**

- Take the absolute sum of amounts on undelinked Advance Payment Ledger Entry rows matching company and against voucher type and number, default zero.
- Otherwise persist `paid_amount` then persist refreshed status and notify.

**Porting notes**

- Related rules are [H-LEAVE-226](/kb/rules/h-leave-2/#h-leave-226).

**Formula**

paid = absolute value of signed sum

**Evidence** [leave_encashment.py L273–291](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L273-L291) `LeaveEncashment.set_total_advance_paid`

**Tests cited** `TestLeaveEncashment.test_status_of_leave_encashment_after_payment_via_payment_entry_and_fnf`

---

<a id="h-leave-229"></a>

### H-LEAVE-229 · Expense and employee liability

`posting` · trigger `on_submit / on_cancel` · applies to Leave Encashment · confidence high

In payment entry mode build the payable credit first against the expense account with Employee party and encashment as against voucher, then debit expense against payable. Use document cost center and the same full amount in both company and account currency fields for each side. Send this pair to general ledger with cancel true only for reversal.

**Conditions**

- In payment entry mode build the payable credit first against the expense account with Employee party and encashment as against voucher, then debit expense against payable.
- Use document cost center and the same full amount in both company and account currency fields for each side.
- Send this pair to general ledger with cancel true only for reversal.

**Steps**

1. In payment entry mode build the payable credit first against the expense account with Employee party and encashment as against voucher, then debit expense against payable.
2. Use document cost center and the same full amount in both company and account currency fields for each side.
3. Send this pair to general ledger with cancel true only for reversal.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Encashment expense | Employee payable | Full payout in company and account fields | Swap debit and credit on cancellation. |

**Evidence** [leave_encashment.py L49–50](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L49-L50) `LeaveEncashment.on_submit`; [leave_encashment.py L71–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L71-L72) `LeaveEncashment.on_cancel`; [leave_encashment.py L293–295](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L293-L295) `LeaveEncashment.create_gl_entries`; [leave_encashment.py L297–332](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L297-L332) `LeaveEncashment.get_gl_entries`

**Tests cited** `TestLeaveEncashment.test_status_of_leave_encashment_after_payment_via_payment_entry_and_fnf`

---

<a id="h-leave-230"></a>

### H-LEAVE-230 · Payout accounting context

`validation` · trigger `called-by:get_gl_entries` · applies to Leave Encashment · confidence high

Build both rows with company, posting date, fiscal year, voucher type and name, remarks or remark, default nonopening, project, regional and application fields and scalar dimensions before row overrides. Reject multiple fiscal years on that date and ask for company scoping. Reject account currency outside company and populated document currencies, identifying valid choices. Reject foreign account currency without a conversion rate even with supplied account amounts. Only missing account-side amounts on nonzero base values would be copied for domestic or divided by rate and rounded to two places for foreign accounts.

**Conditions**

- Build both rows with company, posting date, fiscal year, voucher type and name, remarks or remark, default nonopening, project, regional and application fields and scalar dimensions before row overrides.
- Reject multiple fiscal years on that date and ask for company scoping.
- Reject account currency outside company and populated document currencies, identifying valid choices.
- Reject foreign account currency without a conversion rate even with supplied account amounts.
- Only missing account-side amounts on nonzero base values would be copied for domestic or divided by rate and rounded to two places for foreign accounts.

**Refused when**

- Reject multiple fiscal years on that date and ask for company scoping.
- Reject account currency outside company and populated document currencies, identifying valid choices.
- Reject foreign account currency without a conversion rate even with supplied account amounts.

**Edge cases**

- Reject foreign account currency without a conversion rate even with supplied account amounts.
- Only missing account-side amounts on nonzero base values would be copied for domestic or divided by rate and rounded to two places for foreign accounts.

**Porting notes**

- The supplied amounts are already present on both sides of each currency mapping. Applying the fallback conversion again would change the posting.

**Evidence** [leave_encashment.py L297–332](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L297-L332) `LeaveEncashment.get_gl_entries`; [accounts_controller.py L1688–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1688-L1766) `AccountsController.get_gl_dict`; [accounts_controller.py L1862–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1862-L1872) `AccountsController.validate_account_currency`; [accounts_controller.py L4096–4117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4096-L4117) `set_balance_in_account_currency`

---

<a id="h-leave-231"></a>

### H-LEAVE-231 · Transaction currency for payout

`calculation` · trigger `called-by:get_gl_entries` · applies to Leave Encashment · confidence high

Set transaction currency to document currency or company currency and exchange rate to supplied transaction rate or `conversion_rate` with missing default one. If account currency equals document currency, use each corresponding account amount. Otherwise divide each base side by document `conversion_rate` with missing default one and float conversion without precision. Fill absent against voucher references from the document if present.

**Conditions**

- Set transaction currency to document currency or company currency and exchange rate to supplied transaction rate or `conversion_rate` with missing default one.
- If account currency equals document currency, use each corresponding account amount.
- Otherwise divide each base side by document `conversion_rate` with missing default one and float conversion without precision.
- Fill absent against voucher references from the document if present.

**Steps**

1. Set transaction currency to document currency or company currency and exchange rate to supplied transaction rate or `conversion_rate` with missing default one.
2. If account currency equals document currency, use each corresponding account amount.
3. Otherwise divide each base side by document `conversion_rate` with missing default one and float conversion without precision.
4. Fill absent against voucher references from the document if present.

**Edge cases**

- Set transaction currency to document currency or company currency and exchange rate to supplied transaction rate or `conversion_rate` with missing default one.
- Otherwise divide each base side by document `conversion_rate` with missing default one and float conversion without precision.
- Fill absent against voucher references from the document if present.

**Formula**

transaction side = account side for matching currency, otherwise base side / `conversion_rate`

**Evidence** [leave_encashment.py L297–332](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L297-L332) `LeaveEncashment.get_gl_entries`; [accounts_controller.py L1768–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1768-L1790) `AccountsController.get_gl_dict`; [accounts_controller.py L1821–1825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1821-L1825) `AccountsController.get_value_in_transaction_currency`

**Tests cited** `TestLeaveEncashment.test_status_of_leave_encashment_after_payment_via_payment_entry_and_fnf`

---

<a id="h-leave-232"></a>

### H-LEAVE-232 · Accounting handoff

`integration` · trigger `called-by:create_gl_entries` · applies to Leave Encashment · confidence medium

With a nonempty batch outside cancellation check budget unless Accounts Settings `use_legacy_budget_controller` is enabled, add dimension offsets, check accounting period and disabled accounts and process with merging enabled. Skip an empty processed result. Reject a single remaining row as an invalid account combination. For multiple rows request payment ledger creation then save entries with outstanding updates enabled and advance adjustment and repost off. Cancellation routes the supplied batch directly to reversal.

**Conditions**

- With a nonempty batch outside cancellation check budget unless Accounts Settings `use_legacy_budget_controller` is enabled, add dimension offsets, check accounting period and disabled accounts and process with merging enabled.
- Skip an empty processed result.
- Reject a single remaining row as an invalid account combination.
- For multiple rows request payment ledger creation then save entries with outstanding updates enabled and advance adjustment and repost off.

**Steps**

1. With a nonempty batch outside cancellation check budget unless Accounts Settings `use_legacy_budget_controller` is enabled, add dimension offsets, check accounting period and disabled accounts and process with merging enabled.
2. Skip an empty processed result.
3. Reject a single remaining row as an invalid account combination.
4. For multiple rows request payment ledger creation then save entries with outstanding updates enabled and advance adjustment and repost off.
5. Cancellation routes the supplied batch directly to reversal.

**Settings**

- Enabling Accounts Settings `use_legacy_budget_controller` skips the initial budget check in this path.

**Refused when**

- Reject a single remaining row as an invalid account combination.

**Edge cases**

- With a nonempty batch outside cancellation check budget unless Accounts Settings `use_legacy_budget_controller` is enabled, add dimension offsets, check accounting period and disabled accounts and process with merging enabled.
- Skip an empty processed result.

**Open questions**

- Which site-specific budget, dimension, merge and payment ledger adjustments affect the final stored entries?

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Derived by the payment ledger service from the processed journal | Derived by the payment ledger service from the processed journal | The service receives the processed accounting entries with outstanding updates enabled. | The cancellation path delegates the batch to reversal under H-LEAVE-233. |

**Evidence** [leave_encashment.py L293–295](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L293-L295) `LeaveEncashment.create_gl_entries`; [general_ledger.py L30–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L70) `make_gl_entries`

**Tests cited** `TestLeaveEncashment.test_status_of_leave_encashment_after_payment_via_payment_entry_and_fnf`

---

<a id="h-leave-233"></a>

### H-LEAVE-233 · Accounting cancellation

`posting` · trigger `on_cancel` · applies to Leave Encashment · confidence high

On payment-mode cancellation use supplied entries, reverse payment ledger with outstanding updates, validate accounting period, freezing and closing. In mutable mode flag original voucher entries cancelled when names are missing, otherwise flag named active entries. For each copy clear name, swap debit and credit in company, account and transaction currencies and identify the cancelled voucher in remarks. Mark reversal cancelled except under immutable accounting where originals remain and active reversals use today. Insert only if a company or account side is nonzero.

**Conditions**

- On payment-mode cancellation use supplied entries, reverse payment ledger with outstanding updates, validate accounting period, freezing and closing.
- In mutable mode flag original voucher entries cancelled when names are missing, otherwise flag named active entries.
- For each copy clear name, swap debit and credit in company, account and transaction currencies and identify the cancelled voucher in remarks.
- Mark reversal cancelled except under immutable accounting where originals remain and active reversals use today.
- Insert only if a company or account side is nonzero.

**Steps**

1. On payment-mode cancellation use supplied entries, reverse payment ledger with outstanding updates, validate accounting period, freezing and closing.
2. In mutable mode flag original voucher entries cancelled when names are missing, otherwise flag named active entries.
3. For each copy clear name, swap debit and credit in company, account and transaction currencies and identify the cancelled voucher in remarks.
4. Mark reversal cancelled except under immutable accounting where originals remain and active reversals use today.
5. Insert only if a company or account side is nonzero.

**Edge cases**

- In mutable mode flag original voucher entries cancelled when names are missing, otherwise flag named active entries.
- Insert only if a company or account side is nonzero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Employee payable | Encashment expense | Full payout in company and account fields | These are the reversal sides. Keep the originals active in immutable mode and mark the originals cancelled in mutable mode. |
| payment | Reversal of the original payment ledger credit | Reversal of the original payment ledger debit | The payment ledger service receives the supplied entries for cancellation. | Request reversal with outstanding updates enabled. |

**Evidence** [leave_encashment.py L293–295](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L293-L295) `LeaveEncashment.create_gl_entries`; [leave_encashment.py L71–72](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.py#L71-L72) `LeaveEncashment.on_cancel`; [general_ledger.py L728–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L776) `make_reverse_gl_entries`; [general_ledger.py L803–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L803-L846) `make_reverse_gl_entries`

---

<a id="h-leave-234"></a>

### H-LEAVE-234 · Encashment form filters

`defaulting` · trigger `client` · applies to Leave Encashment · confidence high

Ignore ledger cascade cancellation and initialize dimension filters. Limit types to encashable and periods to active. Warn without employee but still filter Payable accounts by company and company or populated document currency. Company changes update dimensions and, only with company and missing period, fill one active company period containing encashment date or today if found. Button visibility and destination filters follow [H-LEAVE-390](/kb/rules/h-leave-4/#h-leave-390).

**Conditions**

- Warn without employee but still filter Payable accounts by company and company or populated document currency.
- Company changes update dimensions and, only with company and missing period, fill one active company period containing encashment date or today if found.

**Steps**

1. Ignore ledger cascade cancellation and initialize dimension filters.
2. Limit types to encashable and periods to active.
3. Warn without employee but still filter Payable accounts by company and company or populated document currency.
4. Company changes update dimensions and, only with company and missing period, fill one active company period containing encashment date or today if found.
5. Button visibility and destination filters follow [H-LEAVE-390](/kb/rules/h-leave-4/#h-leave-390).

**Edge cases**

- Warn without employee but still filter Payable accounts by company and company or populated document currency.
- Company changes update dimensions and, only with company and missing period, fill one active company period containing encashment date or today if found.

**Evidence** [leave_encashment.js L6–46](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.js#L6-L46) `<module>`; [leave_encashment.js L77–98](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.js#L77-L98) `<module>`

---

<a id="h-leave-235"></a>

### H-LEAVE-235 · Encashment form recalculation

`defaulting` · trigger `client` · applies to Leave Encashment · confidence high

For a nonempty employee selection request currency then details. Refuse currency lookup without employee read access. If latest submitted employee assignment by descending start has no currency require a salary assignment. On a truthy result fill currency and refresh fields. Details refresh also on type or date change, zeroing actual and chosen days before requesting server details only for drafts with employee and type, then refreshing fields.

**Conditions**

- Refuse currency lookup without employee read access.
- If latest submitted employee assignment by descending start has no currency require a salary assignment.
- On a truthy result fill currency and refresh fields.
- Details refresh also on type or date change, zeroing actual and chosen days before requesting server details only for drafts with employee and type, then refreshing fields.

**Steps**

1. For a nonempty employee selection request currency then details.
2. Refuse currency lookup without employee read access.
3. If latest submitted employee assignment by descending start has no currency require a salary assignment.
4. On a truthy result fill currency and refresh fields.
5. Details refresh also on type or date change, zeroing actual and chosen days before requesting server details only for drafts with employee and type, then refreshing fields.

**Refused when**

- Refuse currency lookup without employee read access.
- If latest submitted employee assignment by descending start has no currency require a salary assignment.

**Edge cases**

- For a nonempty employee selection request currency then details.
- Refuse currency lookup without employee read access.
- If latest submitted employee assignment by descending start has no currency require a salary assignment.
- Details refresh also on type or date change, zeroing actual and chosen days before requesting server details only for drafts with employee and type, then refreshing fields.

**Evidence** [leave_encashment.js L69–76](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.js#L69-L76) `<module>`; [leave_encashment.js L99–132](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.js#L99-L132) `<module>`; [salary_structure_assignment.py L591–605](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_structure_assignment/salary_structure_assignment.py#L591-L605) `get_employee_currency`

---

<a id="h-leave-236"></a>

### H-LEAVE-236 · Payment action access

`integration` · trigger `client` · applies to Leave Encashment · confidence high

Refresh offers ledger navigation and a save prompt for local nonemployees. Offer payment only when submitted in payment entry mode and status differs from Paid. Request an employee payment by document type and name and open the first synchronized result. Refuse without document read permission. If no bank or cash account is resolved and a payment mode field exists, request a mode or company default. If no account and no mode field exists require a company default.

**Conditions**

- Offer payment only when submitted in payment entry mode and status differs from Paid.
- Refuse without document read permission.
- If no bank or cash account is resolved and a payment mode field exists, request a mode or company default.
- If no account and no mode field exists require a company default.

**Steps**

1. Refresh offers ledger navigation and a save prompt for local nonemployees.
2. Offer payment only when submitted in payment entry mode and status differs from Paid.
3. Request an employee payment by document type and name and open the first synchronized result.
4. Refuse without document read permission.
5. If no bank or cash account is resolved and a payment mode field exists, request a mode or company default.
6. If no account and no mode field exists require a company default.

**Refused when**

- Refuse without document read permission.
- If no bank or cash account is resolved and a payment mode field exists, request a mode or company default.
- If no account and no mode field exists require a company default.

**Edge cases**

- Refuse without document read permission.
- If no bank or cash account is resolved and a payment mode field exists, request a mode or company default.
- If no account and no mode field exists require a company default.

**Evidence** [leave_encashment.js L47–68](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.js#L47-L68) `<module>`; [leave_encashment.js L134–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.js#L134-L146) `<module>`; [employee_payment_entry.py L77–112](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L77-L112) `get_payment_entry_for_employee`

**Tests cited** `TestLeaveEncashment.test_status_of_leave_encashment_after_payment_via_payment_entry_and_fnf`

---

<a id="h-leave-237"></a>

### H-LEAVE-237 · Payment draft values

`calculation` · trigger `client` · applies to Leave Encashment · confidence medium

Build a Pay entry dated today from bank to payable with account currencies, company, cost center, payment mode, Employee party, contacts and letterhead. Reference the encashment for its total and allocate the full signed outstanding after subtracting paid amount as floats. Fill party and reference details and fetch current exchange rate. Initially receive absolute outstanding and pay the same for matching currencies or multiply by document `conversion_rate` default one otherwise. With both accounts run Payment Entry rate and amount setters before returning without submission.

**Conditions**

- Build a Pay entry dated today from bank to payable with account currencies, company, cost center, payment mode, Employee party, contacts and letterhead.
- Reference the encashment for its total and allocate the full signed outstanding after subtracting paid amount as floats.
- Initially receive absolute outstanding and pay the same for matching currencies or multiply by document `conversion_rate` default one otherwise.
- With both accounts run Payment Entry rate and amount setters before returning without submission.

**Steps**

1. Build a Pay entry dated today from bank to payable with account currencies, company, cost center, payment mode, Employee party, contacts and letterhead.
2. Reference the encashment for its total and allocate the full signed outstanding after subtracting paid amount as floats.
3. Fill party and reference details and fetch current exchange rate.
4. Initially receive absolute outstanding and pay the same for matching currencies or multiply by document `conversion_rate` default one otherwise.
5. With both accounts run Payment Entry rate and amount setters before returning without submission.

**Edge cases**

- Initially receive absolute outstanding and pay the same for matching currencies or multiply by document `conversion_rate` default one otherwise.
- With both accounts run Payment Entry rate and amount setters before returning without submission.

**Open questions**

- How do installed payment defaults and exchange-rate providers change the final draft?

**Formula**

outstanding = `encashment_amount` − `paid_amount`

**Evidence** [leave_encashment.js L134–146](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/leave_encashment/leave_encashment.js#L134-L146) `<module>`; [employee_payment_entry.py L114–169](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L114-L169) `get_payment_entry_for_employee`; [employee_payment_entry.py L172–180](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L172-L180) `get_party_account`; [employee_payment_entry.py L204–206](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L204-L206) `get_grand_total_and_outstanding_amount`; [employee_payment_entry.py L218–245](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/overrides/employee_payment_entry.py#L218-L245) `get_paid_amount_and_received_amount`

**Tests cited** `TestLeaveEncashment.test_status_of_leave_encashment_after_payment_via_payment_entry_and_fnf`

---

<a id="h-leave-238"></a>

### H-LEAVE-238 · Calendar assignment index

`integration` · trigger `called-by:get_holiday_list_for_employee / get_assigned_holiday_list / get_holiday_list_ranges_for_employees` · applies to Holiday List Assignment, Holiday List · confidence high

Remove falsy targets and return an empty map if none. Retrieve submitted assignments for those target names without a target category filter, ordered by target then ascending start. Group target, list and start rows by target.

**Conditions**

- Remove falsy targets and return an empty map if none.
- Retrieve submitted assignments for those target names without a target category filter, ordered by target then ascending start.

**Steps**

1. Remove falsy targets and return an empty map if none.
2. Retrieve submitted assignments for those target names without a target category filter, ordered by target then ascending start.
3. Group target, list and start rows by target.

**Edge cases**

- Remove falsy targets and return an empty map if none.
- Retrieve submitted assignments for those target names without a target category filter, ordered by target then ascending start.

**Evidence** [holiday_list.py L237–257](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L237-L257) `get_holiday_list_assignments`

**Tests cited** `IntegrationTestHolidayListAssignment.test_fetch_correct_holiday_list_assignment`, `IntegrationTestHolidayListAssignment.test_default_to_company_holiday_list_assignment`

---

<a id="h-leave-239"></a>

### H-LEAVE-239 · Calendar priority

`integration` · trigger `called-by:get_holiday_list_for_employee / fill_uncovered_dates_with_assigned_holiday_list` · applies to Holiday List Assignment, Holiday List · confidence high

Take the last assignment starting by the requested date for employee, then for company if none. If neither has begun use the first employee assignment, then first company assignment, otherwise null. This fallback prioritizes the employee even if company starts sooner. The direct target lookup in [H-LEAVE-242](/kb/rules/h-leave-3/#h-leave-242) skips both fallback phases.

**Conditions**

- Take the last assignment starting by the requested date for employee, then for company if none.
- If neither has begun use the first employee assignment, then first company assignment, otherwise null.
- This fallback prioritizes the employee even if company starts sooner.

**Steps**

1. Take the last assignment starting by the requested date for employee, then for company if none.
2. If neither has begun use the first employee assignment, then first company assignment, otherwise null.
3. This fallback prioritizes the employee even if company starts sooner.
4. The direct target lookup in [H-LEAVE-242](/kb/rules/h-leave-3/#h-leave-242) skips both fallback phases.

**Edge cases**

- If neither has begun use the first employee assignment, then first company assignment, otherwise null.
- This fallback prioritizes the employee even if company starts sooner.
- The direct target lookup in [H-LEAVE-242](/kb/rules/h-leave-3/#h-leave-242) skips both fallback phases.

**Evidence** [holiday_list.py L218–234](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L218-L234) `resolve_holiday_list_assignment`

**Tests cited** `IntegrationTestHolidayListAssignment.test_fetch_correct_holiday_list_assignment`, `IntegrationTestHolidayListAssignment.test_default_to_company_holiday_list_assignment`, `IntegrationTestHolidayListAssignment.test_dates_before_first_assignment_fall_back_to_earliest_assignment`

---

<a id="h-leave-240"></a>

### H-LEAVE-240 · Employee calendar hook

`integration` · trigger `called-by:employee_holiday_list` · applies to Holiday List Assignment, Holiday List · confidence high

For `employee_holiday_list` parse `as_on` defaulting to today, read employee company and resolve their combined assignments. Return list name or, with `as_dict`, list and assignment start. Missing assignment invokes the missing-calendar error by default, or returns null when `raise_exception` is false.

**Conditions**

- Return list name or, with `as_dict`, list and assignment start.
- Missing assignment invokes the missing-calendar error by default, or returns null when `raise_exception` is false.

**Steps**

1. For `employee_holiday_list` parse `as_on` defaulting to today, read employee company and resolve their combined assignments.
2. Return list name or, with `as_dict`, list and assignment start.
3. Missing assignment invokes the missing-calendar error by default, or returns null when `raise_exception` is false.

**Edge cases**

- Missing assignment invokes the missing-calendar error by default, or returns null when `raise_exception` is false.

**Porting notes**

- Related rules are [H-LEAVE-238](/kb/rules/h-leave-2/#h-leave-238), [H-LEAVE-239](/kb/rules/h-leave-2/#h-leave-239), [H-LEAVE-241](/kb/rules/h-leave-3/#h-leave-241).

**Evidence** [holiday_list.py L260–278](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/utils/holiday_list.py#L260-L278) `get_holiday_list_for_employee`; [hooks.py L416–416](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L416-L416) `<module>`; [data.py L119–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L132) `getdate`

**Tests cited** `IntegrationTestHolidayListAssignment.test_fetch_correct_holiday_list_assignment`, `IntegrationTestHolidayListAssignment.test_default_to_company_holiday_list_assignment`, `IntegrationTestHolidayListAssignment.test_dates_before_first_assignment_fall_back_to_earliest_assignment`

---
