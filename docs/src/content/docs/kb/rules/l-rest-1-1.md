---
title: "L-REST-1: rules 001 to 120"
description: "Rule catalogue for Loan security, collateral, origination, integrations and reports (part 1), part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Loan security, collateral, origination, integrations and reports (part 1)](/kb/lending/l-rest-1/). Source: `frappe/lending` at `f81a4491e1cb`.

<a id="l-rest-1-001"></a>

### L-REST-1-001 · Bulk Repayment Log: record kind and naming

`naming` · trigger `validate` · applies to Bulk Repayment Log · confidence high

Bulk Repayment Log: Records are named by the pattern `format: Bulk Repayment for {loan} at {timestamp}`; it is a standalone record; it has a draft, submitted and cancelled lifecycle. In addition, records may be renamed; users are not offered manual creation from lists and link fields. List colour states are Success Green and Failure Red.

**Evidence** [bulk_repayment_log.json L1–139](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/bulk_repayment_log/bulk_repayment_log.json#L1-L139) `<module>`; [bulk_repayment_log.py L8–28](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/bulk_repayment_log/bulk_repayment_log.py#L8-L28) `<module>`

---

<a id="l-rest-1-002"></a>

### L-REST-1-002 · Bulk Repayment Log: fields 1 of 2 (amended_from, loan, details, and more)

`data-model` · trigger `validate` · applies to Bulk Repayment Log · confidence high

Bulk Repayment Log has these fields: `amended_from` (link to `Bulk Repayment Log`; read only; not copied to duplicates), `loan` (link to `Loan`), `details` (long text), `status` (choice of blank, Success, Failure), `traceback` (long text), `timestamp` (date and time), `trace_id` (text), `failed_repayment` (text; shown when `status` is Failure).

**Evidence** [bulk_repayment_log.json L27–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/bulk_repayment_log/bulk_repayment_log.json#L27-L84) `<module>`; [bulk_repayment_log.py L8–28](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/bulk_repayment_log/bulk_repayment_log.py#L8-L28) `<module>`

---

<a id="l-rest-1-003"></a>

### L-REST-1-003 · Bulk Repayment Log: fields 2 of 2 (loan_disbursement)

`data-model` · trigger `validate` · applies to Bulk Repayment Log · confidence high

Bulk Repayment Log has these fields: `loan_disbursement` (link to `Loan Disbursement`).

**Evidence** [bulk_repayment_log.json L90–97](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/bulk_repayment_log/bulk_repayment_log.json#L90-L97) `<module>`; [bulk_repayment_log.py L8–28](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/bulk_repayment_log/bulk_repayment_log.py#L8-L28) `<module>`

---

<a id="l-rest-1-004"></a>

### L-REST-1-004 · Bulk Repayment Log: role permissions

`permission` · trigger `validate` · applies to Bulk Repayment Log · confidence high

Access to Bulk Repayment Log is granted by role: System Manager may read, write, create, delete, submit, report, export, share, print, email. A role that is not listed has no access through this table.

**Evidence** [bulk_repayment_log.json L110–124](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/bulk_repayment_log/bulk_repayment_log.json#L110-L124) `<module>`; [bulk_repayment_log.py L8–28](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/bulk_repayment_log/bulk_repayment_log.py#L8-L28) `<module>`

---

<a id="l-rest-1-005"></a>

### L-REST-1-005 · Co-Lender Schedule: record kind and naming

`naming` · trigger `validate` · applies to Co-Lender Schedule · confidence high

Co-Lender Schedule: Rows have no own naming rule; it is a child table stored inside a parent document; it cannot be submitted. In addition, changes are tracked; quick entry is allowed.

**Evidence** [co_lender_schedule.json L1–83](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/co_lender_schedule/co_lender_schedule.json#L1-L83) `<module>`; [co_lender_schedule.py L8–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/co_lender_schedule/co_lender_schedule.py#L8-L9) `<module>`

---

<a id="l-rest-1-006"></a>

### L-REST-1-006 · Co-Lender Schedule: fields (payment_date, number_of_days, principal_amount, and more)

`data-model` · trigger `validate` · applies to Co-Lender Schedule · confidence high

Co-Lender Schedule has these fields: `payment_date` (date), `number_of_days` (whole number), `principal_amount` (amount in the company default currency; read only; not copied to duplicates), `interest_amount` (amount in the company default currency; read only; not copied to duplicates), `total_payment` (amount in the company default currency; read only), `balance_loan_amount` (amount in the company default currency; read only; not copied to duplicates).

**Evidence** [co_lender_schedule.json L17–68](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/co_lender_schedule/co_lender_schedule.json#L17-L68) `<module>`; [co_lender_schedule.py L8–9](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/co_lender_schedule/co_lender_schedule.py#L8-L9) `<module>`

---

<a id="l-rest-1-007"></a>

### L-REST-1-007 · Collection Activity: record kind and naming

`naming` · trigger `validate` · applies to Collection Activity · confidence high

Collection Activity: Records get a random name; it is a child table stored inside a parent document; it cannot be submitted.

**Evidence** [collection_activity.json L1–79](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_activity/collection_activity.json#L1-L79) `<module>`; [collection_activity.py L8–33](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_activity/collection_activity.py#L8-L33) `<module>`

---

<a id="l-rest-1-008"></a>

### L-REST-1-008 · Collection Activity: fields (activity_type, channel, activity_date, and more)

`data-model` · trigger `validate` · applies to Collection Activity · confidence high

Collection Activity has these fields: `activity_type` (choice of Call, SMS, Email, WhatsApp, Field Visit, Legal Notice, System Dunning; mandatory), `channel` (choice of Email, SMS, WhatsApp, Phone, In Person), `activity_date` (date and time; mandatory), `agent` (link to `User`), `outcome` (choice of blank, Answered, No Response, Promise to Pay, Dispute Raised, Paid, Refused, Number Unreachable), `template_used` (link to `Email Template`), `notes` (short text).

**Evidence** [collection_activity.json L17–63](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_activity/collection_activity.json#L17-L63) `<module>`; [collection_activity.py L8–33](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_activity/collection_activity.py#L8-L33) `<module>`

---

<a id="l-rest-1-009"></a>

### L-REST-1-009 · Collection Case: record kind and naming

`naming` · trigger `validate` · applies to Collection Case · confidence high

Collection Case: Records are named by the pattern `format:CASE-{loan}-{YY}-{#####}`; it is a standalone record; it cannot be submitted. In addition, changes are tracked.

**Evidence** [collection_case.json L1–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case/collection_case.json#L1-L25) `<module>`; [collection_case.json L187–247](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case/collection_case.json#L187-L247) `<module>`; [collection_case.py L9–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case/collection_case.py#L9-L84) `<module>`

---

<a id="l-rest-1-010"></a>

### L-REST-1-010 · Collection Case: fields 1 of 3 (loan, applicant_type, applicant, and more)

`data-model` · trigger `validate` · applies to Collection Case · confidence high

Collection Case has these fields: `loan` (link to `Loan`; mandatory), `applicant_type` (choice of Customer, Employee; read only), `applicant` (link whose record type is taken from `applicant_type`; read only), `applicant_email` (e-mail address; read only), `company` (link to `Company`; mandatory), `branch` (link to `Branch`), `loan_product` (link to `Loan Product`), `bucket` (text; mandatory; read only).

**Evidence** [collection_case.json L37–98](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case/collection_case.json#L37-L98) `<module>`; [collection_case.py L9–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case/collection_case.py#L9-L84) `<module>`

---

<a id="l-rest-1-011"></a>

### L-REST-1-011 · Collection Case: fields 2 of 3 (classification_code, days_past_due, outstanding_amount, and more)

`data-model` · trigger `validate` · applies to Collection Case · confidence high

Collection Case has these fields: `classification_code` (link to `Loan Classification`; mandatory; read only), `days_past_due` (whole number; mandatory; read only), `outstanding_amount` (amount in the company default currency; read only), `status` (choice of Open, In Progress, Promise to Pay, Broken PTP, Hardship Requested, Resolved, Closed; mandatory; default Open).

**Evidence** [collection_case.json L99–132](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case/collection_case.json#L99-L132) `<module>`; [collection_case.py L9–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case/collection_case.py#L9-L84) `<module>`

---

<a id="l-rest-1-012"></a>

### L-REST-1-012 · Collection Case: fields 3 of 3 (assigned_agent, next_action_date, opened_on, and more)

`data-model` · trigger `validate` · applies to Collection Case · confidence high

Collection Case has these fields: `assigned_agent` (link to `User`), `next_action_date` (date), `opened_on` (date; mandatory; read only), `closed_on` (date; read only), `resolution_reason` (short text), `linked_restructure` (link to `Loan Restructure`; read only), `promise_to_pay` (child table of `Promise to Pay`), `activities` (child table of `Collection Activity`).

**Evidence** [collection_case.json L137–197](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case/collection_case.json#L137-L197) `<module>`; [collection_case.py L9–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case/collection_case.py#L9-L84) `<module>`

---

<a id="l-rest-1-013"></a>

### L-REST-1-013 · Collection Case: role permissions

`permission` · trigger `validate` · applies to Collection Case · confidence high

Access to Collection Case is granted by role: Loan Manager may read, write, create, delete, report, export, share, print, email; Loan Officer may read, write, create, report, export, share, print, email; Loan Processor may read, write, report, export, share, print, email. A role that is not listed has no access through this table.

**Evidence** [collection_case.json L207–241](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case/collection_case.json#L207-L241) `<module>`; [collection_case.py L9–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case/collection_case.py#L9-L84) `<module>`

---

<a id="l-rest-1-014"></a>

### L-REST-1-014 · Collection Case Log: record kind and naming

`naming` · trigger `validate` · applies to Collection Case Log · confidence high

Collection Case Log: Records get a random name; it is a standalone record; it cannot be submitted. In addition, users are not offered manual creation from lists and link fields; the form is read only.

**Evidence** [collection_case_log.json L1–127](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case_log/collection_case_log.json#L1-L127) `<module>`; [collection_case_log.py L8–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case_log/collection_case_log.py#L8-L35) `<module>`

---

<a id="l-rest-1-015"></a>

### L-REST-1-015 · Collection Case Log: fields (collection_case, loan, posting_date, and more)

`data-model` · trigger `validate` · applies to Collection Case Log · confidence high

Collection Case Log has these fields: `collection_case` (link to `Collection Case`; mandatory; read only), `loan` (link to `Loan`; mandatory; read only), `posting_date` (date; mandatory; read only), `from_bucket` (text; read only), `to_bucket` (text; mandatory; read only), `days_past_due` (whole number; mandatory; read only), `event` (choice of Case Opened, Bucket Escalated, Bucket De-escalated, Dunning Sent, Promise to Pay Captured, Promise to Pay Broken, Hardship Requested, Resolved; mandatory; read only), `process_collection_dunning` (link to `Process Collection Dunning`; read only).

**Evidence** [collection_case_log.json L21–90](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case_log/collection_case_log.json#L21-L90) `<module>`; [collection_case_log.py L8–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case_log/collection_case_log.py#L8-L35) `<module>`

---

<a id="l-rest-1-016"></a>

### L-REST-1-016 · Collection Case Log: role permissions

`permission` · trigger `validate` · applies to Collection Case Log · confidence high

Access to Collection Case Log is granted by role: Loan Manager may read, create, report, export, share, print, email; Loan Officer may read, report, export, print, email. A role that is not listed has no access through this table.

**Evidence** [collection_case_log.json L101–120](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case_log/collection_case_log.json#L101-L120) `<module>`; [collection_case_log.py L8–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case_log/collection_case_log.py#L8-L35) `<module>`

---

<a id="l-rest-1-017"></a>

### L-REST-1-017 · Dunning Rule: record kind and naming

`naming` · trigger `validate` · applies to Dunning Rule · confidence high

Dunning Rule: Records are named by the value of `rule_name`; it is a standalone record; it cannot be submitted. In addition, changes are tracked.

**Evidence** [dunning_rule.json L1–119](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/dunning_rule/dunning_rule.json#L1-L119) `<module>`; [dunning_rule.json L22–29](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/dunning_rule/dunning_rule.json#L22-L29) `<module>`; [dunning_rule.py L9–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/dunning_rule/dunning_rule.py#L9-L30) `<module>`

---

<a id="l-rest-1-018"></a>

### L-REST-1-018 · Dunning Rule: fields (rule_name, company, loan_product, and more)

`data-model` · trigger `validate` · applies to Dunning Rule · confidence high

Dunning Rule has these fields: `rule_name` (text; mandatory; unique), `company` (link to `Company`; mandatory), `loan_product` (link to `Loan Product`), `classification_code` (link to `Loan Classification`), `min_dpd` (whole number; mandatory), `max_dpd` (whole number; mandatory), `cadence_days` (whole number; mandatory; default 1), `disabled` (yes/no; default 0).

**Evidence** [dunning_rule.json L22–82](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/dunning_rule/dunning_rule.json#L22-L82) `<module>`; [dunning_rule.py L9–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/dunning_rule/dunning_rule.py#L9-L30) `<module>`

---

<a id="l-rest-1-019"></a>

### L-REST-1-019 · Dunning Rule: role permissions

`permission` · trigger `validate` · applies to Dunning Rule · confidence high

Access to Dunning Rule is granted by role: Loan Manager may read, write, create, delete, report, export, share, print, email; Loan Officer may read, report, export, print, email. A role that is not listed has no access through this table.

**Evidence** [dunning_rule.json L92–113](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/dunning_rule/dunning_rule.json#L92-L113) `<module>`; [dunning_rule.py L9–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/dunning_rule/dunning_rule.py#L9-L30) `<module>`

---

<a id="l-rest-1-020"></a>

### L-REST-1-020 · Lending Telemetry Milestone: record kind and naming

`naming` · trigger `validate` · applies to Lending Telemetry Milestone · confidence high

Lending Telemetry Milestone: Records are named by the value of `event`; it is a standalone record; it cannot be submitted. In addition, users are not offered manual creation from lists and link fields.

**Evidence** [lending_telemetry_milestone.json L1–50](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_telemetry_milestone/lending_telemetry_milestone.json#L1-L50) `<module>`; [lending_telemetry_milestone.json L14–21](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_telemetry_milestone/lending_telemetry_milestone.json#L14-L21) `<module>`; [lending_telemetry_milestone.py L7–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_telemetry_milestone/lending_telemetry_milestone.py#L7-L19) `<module>`

---

<a id="l-rest-1-021"></a>

### L-REST-1-021 · Lending Telemetry Milestone: fields (event)

`data-model` · trigger `validate` · applies to Lending Telemetry Milestone · confidence high

Lending Telemetry Milestone has these fields: `event` (text; mandatory; unique).

**Evidence** [lending_telemetry_milestone.json L14–21](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_telemetry_milestone/lending_telemetry_milestone.json#L14-L21) `<module>`; [lending_telemetry_milestone.py L7–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_telemetry_milestone/lending_telemetry_milestone.py#L7-L19) `<module>`

---

<a id="l-rest-1-022"></a>

### L-REST-1-022 · Lending Telemetry Milestone: role permissions

`permission` · trigger `validate` · applies to Lending Telemetry Milestone · confidence high

Access to Lending Telemetry Milestone is granted by role: System Manager may read, report, export, share, print, email. A role that is not listed has no access through this table.

**Evidence** [lending_telemetry_milestone.json L33–43](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_telemetry_milestone/lending_telemetry_milestone.json#L33-L43) `<module>`; [lending_telemetry_milestone.py L7–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/lending_telemetry_milestone/lending_telemetry_milestone.py#L7-L19) `<module>`

---

<a id="l-rest-1-023"></a>

### L-REST-1-023 · Loan Charge Reference: record kind and naming

`naming` · trigger `validate` · applies to Loan Charge Reference · confidence high

Loan Charge Reference: Rows have no own naming rule; it is a child table stored inside a parent document; it cannot be submitted. In addition, records may be renamed.

**Evidence** [loan_charge_reference.json L1–55](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_charge_reference/loan_charge_reference.json#L1-L55) `<module>`; [loan_charge_reference.py L8–26](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_charge_reference/loan_charge_reference.py#L8-L26) `<module>`

---

<a id="l-rest-1-024"></a>

### L-REST-1-024 · Loan Charge Reference: fields (sales_invoice, pending_charge_amount, allocated_amount, and more)

`data-model` · trigger `validate` · applies to Loan Charge Reference · confidence high

Loan Charge Reference has these fields: `sales_invoice` (link to `Sales Invoice`), `pending_charge_amount` (amount), `allocated_amount` (amount), `charge` (link to `Item`).

**Evidence** [loan_charge_reference.json L15–41](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_charge_reference/loan_charge_reference.json#L15-L41) `<module>`; [loan_charge_reference.py L8–26](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_charge_reference/loan_charge_reference.py#L8-L26) `<module>`

---

<a id="l-rest-1-025"></a>

### L-REST-1-025 · Loan Freeze Log: record kind and naming

`naming` · trigger `validate` · applies to Loan Freeze Log · confidence high

Loan Freeze Log: No naming rule is declared, so the framework default applies; it is a standalone record; it cannot be submitted. In addition, records may be renamed.

**Evidence** [loan_freeze_log.json L1–65](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_freeze_log/loan_freeze_log.json#L1-L65) `<module>`; [loan_freeze_log.py L8–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_freeze_log/loan_freeze_log.py#L8-L23) `<module>`

---

<a id="l-rest-1-026"></a>

### L-REST-1-026 · Loan Freeze Log: fields (loan, freeze_date, reason_for_freezing, and more)

`data-model` · trigger `validate` · applies to Loan Freeze Log · confidence high

Loan Freeze Log has these fields: `loan` (link to `Loan`), `freeze_date` (date), `reason_for_freezing` (short text), `unfreeze_date` (date).

**Evidence** [loan_freeze_log.json L14–39](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_freeze_log/loan_freeze_log.json#L14-L39) `<module>`; [loan_freeze_log.py L8–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_freeze_log/loan_freeze_log.py#L8-L23) `<module>`

---

<a id="l-rest-1-027"></a>

### L-REST-1-027 · Loan Freeze Log: role permissions

`permission` · trigger `validate` · applies to Loan Freeze Log · confidence high

Access to Loan Freeze Log is granted by role: System Manager may read, write, create, delete, report, export, share, print, email. A role that is not listed has no access through this table.

**Evidence** [loan_freeze_log.json L48–61](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_freeze_log/loan_freeze_log.json#L48-L61) `<module>`; [loan_freeze_log.py L8–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_freeze_log/loan_freeze_log.py#L8-L23) `<module>`

---

<a id="l-rest-1-028"></a>

### L-REST-1-028 · Loan IRAC Provisioning Configuration: record kind and naming

`naming` · trigger `validate` · applies to Loan IRAC Provisioning Configuration · confidence high

Loan IRAC Provisioning Configuration: Rows have no own naming rule; it is a child table stored inside a parent document; it cannot be submitted. In addition, records may be renamed.

**Evidence** [loan_irac_provisioning_configuration.json L1–61](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_irac_provisioning_configuration/loan_irac_provisioning_configuration.json#L1-L61) `<module>`; [loan_irac_provisioning_configuration.py L8–26](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_irac_provisioning_configuration/loan_irac_provisioning_configuration.py#L8-L26) `<module>`

---

<a id="l-rest-1-029"></a>

### L-REST-1-029 · Loan IRAC Provisioning Configuration: fields (provision_rate, classification_code, classification_name, and more)

`data-model` · trigger `validate` · applies to Loan IRAC Provisioning Configuration · confidence high

Loan IRAC Provisioning Configuration has these fields: `provision_rate` (percentage), `classification_code` (link to `Loan Classification`), `classification_name` (text; read only; copied from `classification_code.classification_name`), `security_type` (choice of Secured, Unsecured, Semi-Secured).

**Evidence** [loan_irac_provisioning_configuration.json L16–47](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_irac_provisioning_configuration/loan_irac_provisioning_configuration.json#L16-L47) `<module>`; [loan_irac_provisioning_configuration.py L8–26](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_irac_provisioning_configuration/loan_irac_provisioning_configuration.py#L8-L26) `<module>`

---

<a id="l-rest-1-030"></a>

### L-REST-1-030 · Loan Import Details: record kind and naming

`naming` · trigger `validate` · applies to Loan Import Details · confidence high

Loan Import Details: Rows have no own naming rule; it is a child table stored inside a parent document; it cannot be submitted. In addition, records may be renamed.

**Evidence** [loan_import_details.json L1–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_import_details/loan_import_details.json#L1-L25) `<module>`; [loan_import_details.json L96–156](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_import_details/loan_import_details.json#L96-L156) `<module>`; [loan_import_details.py L8–34](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_import_details/loan_import_details.py#L8-L34) `<module>`

---

<a id="l-rest-1-031"></a>

### L-REST-1-031 · Loan Import Details: fields 1 of 2 (loan_disbursement_id, opening_principal_outstanding, opening_interest_outstanding, and more)

`data-model` · trigger `validate` · applies to Loan Import Details · confidence high

Loan Import Details has these fields: `loan_disbursement_id` (text; mandatory when the parent has a `migration_date`, is flagged `is_imported` and its `status` is not Closed), `opening_principal_outstanding` (amount; may not be negative; default set to the literal Company:company:default_currency (a currency reference placed in the default); mandatory when the parent has a `migration_date`, is flagged `is_imported` and its `status` is not Closed), `opening_interest_outstanding` (amount; may not be negative; default set to the literal Company:company:default_currency (a currency reference placed in the default); mandatory when the parent has a `migration_date`, is flagged `is_imported` and its `status` is not Closed), `opening_penalty_outstanding` (amount; may not be negative; default set to the literal Company:company:default_currency (a currency reference placed in the default); mandatory when the parent has a `migration_date`, is flagged `is_imported` and its `status` is not Closed), `opening_additional_outstanding` (amount; may not be negative; default set to the literal Company:company:default_currency (a currency reference placed in the default); mandatory when the parent has a `migration_date`, is flagged `is_imported` and its `status` is not Closed), `opening_charge_outstanding` (amount; may not be negative; default set to the literal Company:company:default_currency (a currency reference placed in the default); mandatory when the parent has a `migration_date`, is flagged `is_imported` and its `status` is not Closed), `disbursement_date` (date; mandatory when the parent has a `migration_date`, is flagged `is_imported` and its `status` is not Closed), `disbursed_amount` (amount; may not be negative; default set to the literal Company:company:default_currency (a currency reference placed in the default); mandatory when the parent has a `migration_date`, is flagged `is_imported` and its `status` is not Closed).

**Evidence** [loan_import_details.json L24–99](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_import_details/loan_import_details.json#L24-L99) `<module>`; [loan_import_details.py L8–34](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_import_details/loan_import_details.py#L8-L34) `<module>`

---

<a id="l-rest-1-032"></a>

### L-REST-1-032 · Loan Import Details: fields 2 of 2 (repayment_method, repayment_frequency, repayment_periods, and more)

`data-model` · trigger `validate` · applies to Loan Import Details · confidence high

Loan Import Details has these fields: `repayment_method` (choice of blank, Repay Over Number of Periods, Repay Fixed Amount per Period; mandatory when the parent has a `migration_date`, is flagged `is_imported`, has `repayment_schedule_type` Line of Credit and its `status` is not Closed), `repayment_frequency` (choice of blank, Monthly, Daily, Weekly, Bi-Weekly, Quarterly, One Time; mandatory when the parent has a `migration_date`, is flagged `is_imported`, has `repayment_schedule_type` Line of Credit and its `status` is not Closed), `repayment_periods` (whole number; may not be negative; mandatory when the parent has a `migration_date`, is flagged `is_imported`, has `repayment_schedule_type` Line of Credit and its `status` is not Closed), `repayment_start_date` (date; mandatory when the parent has a `migration_date`, is flagged `is_imported`, has `repayment_schedule_type` Line of Credit and its `status` is not Closed).

**Evidence** [loan_import_details.json L100–138](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_import_details/loan_import_details.json#L100-L138) `<module>`; [loan_import_details.py L8–34](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_import_details/loan_import_details.py#L8-L34) `<module>`

---

<a id="l-rest-1-033"></a>

### L-REST-1-033 · Loan Limit Change Log: record kind and naming

`naming` · trigger `validate` · applies to Loan Limit Change Log · confidence high

Loan Limit Change Log: No naming rule is declared, so the framework default applies; it is a standalone record; it cannot be submitted. In addition, records may be renamed; users are not offered manual creation from lists and link fields.

**Evidence** [loan_limit_change_log.json L1–70](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_limit_change_log/loan_limit_change_log.json#L1-L70) `<module>`; [loan_limit_change_log.py L8–24](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_limit_change_log/loan_limit_change_log.py#L8-L24) `<module>`

---

<a id="l-rest-1-034"></a>

### L-REST-1-034 · Loan Limit Change Log: fields (loan, event, change_date, and more)

`data-model` · trigger `validate` · applies to Loan Limit Change Log · confidence high

Loan Limit Change Log has these fields: `loan` (link to `Loan`), `event` (choice of Loan Booking, Limit Renewal, Disbursement, Repayment), `change_date` (date), `value_change` (amount), `value_type` (choice of Maximum Limit Amount, Utilized Limit Amount, Available Limit Amount).

**Evidence** [loan_limit_change_log.json L15–43](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_limit_change_log/loan_limit_change_log.json#L15-L43) `<module>`; [loan_limit_change_log.py L8–24](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_limit_change_log/loan_limit_change_log.py#L8-L24) `<module>`

---

<a id="l-rest-1-035"></a>

### L-REST-1-035 · Loan Limit Change Log: role permissions

`permission` · trigger `validate` · applies to Loan Limit Change Log · confidence high

Access to Loan Limit Change Log is granted by role: System Manager may read, write, create, delete, report, export, share, print, email. A role that is not listed has no access through this table.

**Evidence** [loan_limit_change_log.json L53–66](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_limit_change_log/loan_limit_change_log.json#L53-L66) `<module>`; [loan_limit_change_log.py L8–24](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_limit_change_log/loan_limit_change_log.py#L8-L24) `<module>`

---

<a id="l-rest-1-036"></a>

### L-REST-1-036 · Loan Security: record kind and naming

`naming` · trigger `validate` · applies to Loan Security · confidence high

Loan Security: Records are named by the value of `loan_security_code`; it is a standalone record; it cannot be submitted. In addition, changes are tracked; records may be renamed; data import is allowed; searching also looks at `loan_security_code`.

**Evidence** [loan_security.json L1–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.json#L1-L25) `<module>`; [loan_security.json L129–189](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.json#L129-L189) `<module>`; [loan_security.json L55–61](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.json#L55-L61) `<module>`; [loan_security.json L55–61](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.json#L55-L61) `<module>`; [loan_security.py L15–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.py#L15-L46) `<module>`

---

<a id="l-rest-1-037"></a>

### L-REST-1-037 · Loan Security: fields 1 of 3 (loan_security_name, haircut, loan_security_type, and more)

`data-model` · trigger `validate` · applies to Loan Security · confidence high

Loan Security has these fields: `loan_security_name` (text; mandatory), `haircut` (percentage; copied from `loan_security_type.haircut` only when empty), `loan_security_type` (link to `Loan Security Type`; mandatory), `loan_security_code` (text; mandatory; unique), `disabled` (yes/no; default 0), `utilized_security_value` (amount in the company default currency; read only; shown when `original_security_value` has a value), `available_security_value` (amount in the company default currency; read only; shown when `original_security_value` has a value), `original_security_value` (amount in the company default currency).

**Evidence** [loan_security.json L29–89](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.json#L29-L89) `<module>`; [loan_security.py L15–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.py#L15-L46) `<module>`

---

<a id="l-rest-1-038"></a>

### L-REST-1-038 · Loan Security: fields 2 of 3 (loan_to_value_ratio, sell_ltv)

`data-model` · trigger `validate` · applies to Loan Security · confidence high

Loan Security has these fields: `loan_to_value_ratio` (percentage; copied from `loan_security_type.loan_to_value_ratio` only when empty), `sell_ltv` (percentage; copied from `loan_security_type.sell_ltv` only when empty).

**Evidence** [loan_security.json L90–103](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.json#L90-L103) `<module>`; [loan_security.py L15–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.py#L15-L46) `<module>`

---

<a id="l-rest-1-039"></a>

### L-REST-1-039 · Loan Security: fields 3 of 3 (is_mutual_fund, scheme_code, lock_in_days)

`data-model` · trigger `validate` · applies to Loan Security · confidence high

Loan Security has these fields, in a section shown only when `is_mutual_fund` has a value: `is_mutual_fund` (yes/no; read only; hidden; default 0; copied from `loan_security_type.is_mutual_fund`), `scheme_code` (text; unique), `lock_in_days` (whole number; may not be negative).

**Evidence** [loan_security.json L110–136](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.json#L110-L136) `<module>`; [loan_security.json L104–109](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.json#L104-L109) `<module>`; [loan_security.py L15–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.py#L15-L46) `<module>`

---

<a id="l-rest-1-040"></a>

### L-REST-1-040 · Loan Security: role permissions

`permission` · trigger `validate` · applies to Loan Security · confidence high

Access to Loan Security is granted by role: System Manager may read, write, create, delete, report, export, import, share, print, email; Loan Manager may read, write, create, delete, report, export, import, share, print, email; Loan Reporter may read, report, export, print, email. A role that is not listed has no access through this table.

**Evidence** [loan_security.json L146–181](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.json#L146-L181) `<module>`; [loan_security.py L15–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security/loan_security.py#L15-L46) `<module>`

---

<a id="l-rest-1-041"></a>

### L-REST-1-041 · Loan Security Assignment: record kind and naming

`naming` · trigger `validate` · applies to Loan Security Assignment · confidence high

Loan Security Assignment: Records are named by the pattern `LS-.{applicant}.-.#####`; it is a standalone record; it has a draft, submitted and cancelled lifecycle. In addition, changes are tracked; searching also looks at `applicant`.

**Evidence** [loan_security_assignment.json L1–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.json#L1-L25) `<module>`; [loan_security_assignment.json L200–260](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.json#L200-L260) `<module>`; [loan_security_assignment.json L44–54](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.json#L44-L54) `<module>`; [loan_security_assignment.py L29–178](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L29-L178) `<module>`

---

<a id="l-rest-1-042"></a>

### L-REST-1-042 · Loan Security Assignment: fields 1 of 3 (amended_from, applicant, total_security_value, and more)

`data-model` · trigger `validate` · applies to Loan Security Assignment · confidence high

Loan Security Assignment has these fields: `amended_from` (link to `Loan Security Assignment`; read only; not copied to duplicates), `applicant` (link whose record type is taken from `applicant_type`; mandatory; copied from `loan.applicant`), `total_security_value` (amount in the company default currency; read only), `maximum_loan_value` (amount in the company default currency; read only), `status` (choice of Pledge Requested, Unpledged, Pledged, Release Requested, Released, Repossessed, Cancelled; read only; default Pledge Requested; changeable after submission), `pledge_time` (date and time; read only; changeable after submission), `securities` (child table of `Pledge`; mandatory).

**Evidence** [loan_security_assignment.json L35–102](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.json#L35-L102) `<module>`; [loan_security_assignment.py L29–178](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L29-L178) `<module>`

---

<a id="l-rest-1-043"></a>

### L-REST-1-043 · Loan Security Assignment: fields 2 of 3 (company, applicant_type, reference_no, and more)

`data-model` · trigger `validate` · applies to Loan Security Assignment · confidence high

Loan Security Assignment has these fields: `company` (link to `Company`; mandatory), `applicant_type` (choice of Employee, Member, Customer; mandatory; copied from `loan.applicant_type`), `reference_no` (text; changeable after submission), `description` (text; changeable after submission).

**Evidence** [loan_security_assignment.json L112–148](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.json#L112-L148) `<module>`; [loan_security_assignment.py L29–178](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L29-L178) `<module>`

---

<a id="l-rest-1-044"></a>

### L-REST-1-044 · Loan Security Assignment: fields 3 of 3 (release_time, release_reference, loan, and more)

`data-model` · trigger `validate` · applies to Loan Security Assignment · confidence high

Loan Security Assignment has these fields: `release_time` (date and time; read only; changeable after submission), `release_reference` (text; read only; changeable after submission; shown when `release_reference` has a value), `loan` (link to `Loan`), `loan_application` (link to `Loan Application`), `lien_status` (choice of blank, OTP Sent, Marked; read only; changeable after submission; not copied to duplicates; shown when `lien_status` has a value), `lien_request_id` (text; read only; changeable after submission; not copied to duplicates; shown when `lien_request_id` has a value).

**Evidence** [loan_security_assignment.json L154–202](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.json#L154-L202) `<module>`; [loan_security_assignment.py L29–178](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L29-L178) `<module>`

---

<a id="l-rest-1-045"></a>

### L-REST-1-045 · Loan Security Assignment: role permissions

`permission` · trigger `validate` · applies to Loan Security Assignment · confidence high

Access to Loan Security Assignment is granted by role: System Manager may read, write, create, delete, submit, cancel, amend, report, export, share, print, email; Loan Manager may read, write, create, delete, submit, cancel, amend, report, export, share, print, email; Loan Reporter may read, report, export, print, email. A role that is not listed has no access through this table.

**Evidence** [loan_security_assignment.json L213–252](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.json#L213-L252) `<module>`; [loan_security_assignment.py L29–178](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L29-L178) `<module>`

---

<a id="l-rest-1-046"></a>

### L-REST-1-046 · Loan Security Deposit: record kind and naming

`naming` · trigger `validate` · applies to Loan Security Deposit · confidence high

Loan Security Deposit: No naming rule is declared, so the framework default applies; it is a standalone record; it has a draft, submitted and cancelled lifecycle. In addition, records may be renamed; users are not offered manual creation from lists and link fields.

**Evidence** [loan_security_deposit.json L1–143](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_deposit/loan_security_deposit.json#L1-L143) `<module>`; [loan_security_deposit.py L8–29](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_deposit/loan_security_deposit.py#L8-L29) `<module>`

---

<a id="l-rest-1-047"></a>

### L-REST-1-047 · Loan Security Deposit: fields 1 of 2 (loan, loan_disbursement, deposit_amount, and more)

`data-model` · trigger `validate` · applies to Loan Security Deposit · confidence high

Loan Security Deposit has these fields: `loan` (link to `Loan`; read only), `loan_disbursement` (link to `Loan Disbursement`; read only), `deposit_amount` (amount in the company default currency; read only), `allocated_amount` (amount in the company default currency; read only), `amended_from` (link to `Loan Security Deposit`; read only; not copied to duplicates), `deposit_date` (date), `allocated_date` (date), `refund_amount` (amount in the company default currency).

**Evidence** [loan_security_deposit.json L22–81](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_deposit/loan_security_deposit.json#L22-L81) `<module>`; [loan_security_deposit.py L8–29](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_deposit/loan_security_deposit.py#L8-L29) `<module>`

---

<a id="l-rest-1-048"></a>

### L-REST-1-048 · Loan Security Deposit: fields 2 of 2 (refund_date, available_amount)

`data-model` · trigger `validate` · applies to Loan Security Deposit · confidence high

Loan Security Deposit has these fields: `refund_date` (date), `available_amount` (amount in the company default currency).

**Evidence** [loan_security_deposit.json L82–92](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_deposit/loan_security_deposit.json#L82-L92) `<module>`; [loan_security_deposit.py L8–29](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_deposit/loan_security_deposit.py#L8-L29) `<module>`

---

<a id="l-rest-1-049"></a>

### L-REST-1-049 · Loan Security Deposit: role permissions

`permission` · trigger `validate` · applies to Loan Security Deposit · confidence high

Access to Loan Security Deposit is granted by role: System Manager may read, write, create, delete, submit, report, export, share, print, email; Loan Manager may read, write, create, delete, submit, report, export, share, print, email; Loan Reporter may read, report, export, print, email. A role that is not listed has no access through this table.

**Evidence** [loan_security_deposit.json L103–138](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_deposit/loan_security_deposit.json#L103-L138) `<module>`; [loan_security_deposit.py L8–29](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_deposit/loan_security_deposit.py#L8-L29) `<module>`

---

<a id="l-rest-1-050"></a>

### L-REST-1-050 · Loan Security Price: record kind and naming

`naming` · trigger `validate` · applies to Loan Security Price · confidence high

Loan Security Price: Records are named by the pattern `LM-LSP-.####`; it is a standalone record; it cannot be submitted. In addition, changes are tracked; quick entry is allowed; data import is allowed.

**Evidence** [loan_security_price.json L1–142](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.json#L1-L142) `<module>`; [loan_security_price.py L13–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.py#L13-L84) `<module>`

---

<a id="l-rest-1-051"></a>

### L-REST-1-051 · Loan Security Price: fields (loan_security, loan_security_price, valid_from, and more)

`data-model` · trigger `validate` · applies to Loan Security Price · confidence high

Loan Security Price has these fields: `loan_security` (link to `Loan Security`; mandatory), `loan_security_price` (amount in the company default currency; mandatory), `valid_from` (date and time; mandatory), `valid_upto` (date and time; mandatory), `loan_security_type` (link to `Loan Security Type`; read only; copied from `loan_security.loan_security_type`), `loan_security_name` (text; read only; copied from `loan_security.loan_security_name`), `price_update` (link to `Loan Security Price Update`; read only).

**Evidence** [loan_security_price.json L22–89](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.json#L22-L89) `<module>`; [loan_security_price.py L13–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.py#L13-L84) `<module>`

---

<a id="l-rest-1-052"></a>

### L-REST-1-052 · Loan Security Price: role permissions

`permission` · trigger `validate` · applies to Loan Security Price · confidence high

Access to Loan Security Price is granted by role: System Manager may read, write, create, delete, report, export, import, share, print, email; Loan Manager may read, write, create, delete, report, export, import, share, print, email; Loan Reporter may read, report, export, print, email. A role that is not listed has no access through this table.

**Evidence** [loan_security_price.json L99–134](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.json#L99-L134) `<module>`; [loan_security_price.py L13–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price/loan_security_price.py#L13-L84) `<module>`

---

<a id="l-rest-1-053"></a>

### L-REST-1-053 · Loan Security Price Update: record kind and naming

`naming` · trigger `validate` · applies to Loan Security Price Update · confidence high

Loan Security Price Update: Records are named by the pattern `LSPU-.#####`; it is a standalone record; it has a draft, submitted and cancelled lifecycle. In addition, changes are tracked; the title shown is `loan_security_type`.

**Evidence** [loan_security_price_update.json L1–134](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.json#L1-L134) `<module>`; [loan_security_price_update.json L19–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.json#L19-L27) `<module>`; [loan_security_price_update.py L19–168](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L19-L168) `<module>`

---

<a id="l-rest-1-054"></a>

### L-REST-1-054 · Loan Security Price Update: fields (loan_security_type, price_date, holiday_list, and more)

`data-model` · trigger `validate` · applies to Loan Security Price Update · confidence high

Loan Security Price Update has these fields: `loan_security_type` (link to `Loan Security Type`; mandatory), `price_date` (date; mandatory; default Today), `holiday_list` (link to `Holiday List`), `missing_count` (whole number; read only; not copied to duplicates), `items` (child table of `Loan Security Price Update Item`; mandatory), `amended_from` (link to `Loan Security Price Update`; read only; not copied to duplicates).

**Evidence** [loan_security_price_update.json L19–76](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.json#L19-L76) `<module>`; [loan_security_price_update.py L19–168](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L19-L168) `<module>`

---

<a id="l-rest-1-055"></a>

### L-REST-1-055 · Loan Security Price Update: role permissions

`permission` · trigger `validate` · applies to Loan Security Price Update · confidence high

Access to Loan Security Price Update is granted by role: System Manager may read, write, create, delete, submit, cancel, amend, report, export, share, print, email; Loan Manager may read, write, create, delete, submit, cancel, amend, report, export, share, print, email; Loan Reporter may read, report, export, print, email. A role that is not listed has no access through this table.

**Evidence** [loan_security_price_update.json L87–126](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.json#L87-L126) `<module>`; [loan_security_price_update.py L19–168](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update/loan_security_price_update.py#L19-L168) `<module>`

---

<a id="l-rest-1-056"></a>

### L-REST-1-056 · Loan Security Price Update Item: record kind and naming

`naming` · trigger `validate` · applies to Loan Security Price Update Item · confidence high

Loan Security Price Update Item: Rows have no own naming rule; it is a child table stored inside a parent document; it cannot be submitted.

**Evidence** [loan_security_price_update_item.json L1–77](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update_item/loan_security_price_update_item.json#L1-L77) `<module>`; [loan_security_price_update_item.py L7–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update_item/loan_security_price_update_item.py#L7-L27) `<module>`

---

<a id="l-rest-1-057"></a>

### L-REST-1-057 · Loan Security Price Update Item: fields (loan_security, loan_security_name, price, and more)

`data-model` · trigger `validate` · applies to Loan Security Price Update Item · confidence high

Loan Security Price Update Item has these fields: `loan_security` (link to `Loan Security`; mandatory), `loan_security_name` (text; read only; copied from `loan_security.loan_security_name`), `price` (amount; mandatory; may not be negative), `remarks` (text), `previous_price` (link to `Loan Security Price`; read only; not copied to duplicates), `previous_valid_upto` (date and time; read only; not copied to duplicates).

**Evidence** [loan_security_price_update_item.json L16–62](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update_item/loan_security_price_update_item.json#L16-L62) `<module>`; [loan_security_price_update_item.py L7–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_price_update_item/loan_security_price_update_item.py#L7-L27) `<module>`

---

<a id="l-rest-1-058"></a>

### L-REST-1-058 · Loan Security Release: record kind and naming

`naming` · trigger `validate` · applies to Loan Security Release · confidence high

Loan Security Release: Records are named by the pattern `LSU-.{applicant}.-.#####`; it is a standalone record; it has a draft, submitted and cancelled lifecycle. In addition, changes are tracked; quick entry is allowed; searching also looks at `applicant`.

**Evidence** [loan_security_release.json L1–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.json#L1-L25) `<module>`; [loan_security_release.json L147–207](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.json#L147-L207) `<module>`; [loan_security_release.json L31–41](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.json#L31-L41) `<module>`; [loan_security_release.py L23–172](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L23-L172) `<module>`

---

<a id="l-rest-1-059"></a>

### L-REST-1-059 · Loan Security Release: fields 1 of 2 (applicant, loan, status, and more)

`data-model` · trigger `validate` · applies to Loan Security Release · confidence high

Loan Security Release has these fields: `applicant` (link whose record type is taken from `applicant_type`; mandatory; copied from `loan.applicant`), `loan` (link to `Loan`), `status` (choice of Requested, Approved; default Requested; changeable after submission; protected at permission level 1; shown when the record is submitted (`docstatus` 1)), `unpledge_time` (date and time; read only), `amended_from` (link to `Loan Security Release`; read only; not copied to duplicates), `securities` (child table of `Unpledge`; mandatory), `company` (link to `Company`; mandatory), `applicant_type` (choice of Employee, Member, Customer; mandatory; copied from `loan.applicant_type`).

**Evidence** [loan_security_release.json L31–105](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.json#L31-L105) `<module>`; [loan_security_release.py L23–172](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L23-L172) `<module>`

---

<a id="l-rest-1-060"></a>

### L-REST-1-060 · Loan Security Release: fields 2 of 2 (reference_no, description)

`data-model` · trigger `validate` · applies to Loan Security Release · confidence high

Loan Security Release has these fields: `reference_no` (text; changeable after submission), `description` (text; changeable after submission).

**Evidence** [loan_security_release.json L112–127](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.json#L112-L127) `<module>`; [loan_security_release.py L23–172](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L23-L172) `<module>`

---

<a id="l-rest-1-061"></a>

### L-REST-1-061 · Loan Security Release: role permissions

`permission` · trigger `validate` · applies to Loan Security Release · confidence high

Access to Loan Security Release is granted by role: System Manager may read, write, create, delete, submit, cancel, amend, report, export, share, print, email; Loan Manager may read, write, create, delete, submit, cancel, amend, report, export, share, print, email; Loan Reporter may read, report, export, print, email; Loan Manager at permission level 1 may read, write, delete, report, export, share, print, email; Loan Reporter at permission level 1 may read, report, export, print, email. A role that is not listed has no access through this table. The `status` field is protected at permission level 1, so only Loan Manager may change it (Loan Reporter may read it); this is what gates the approval of a release.

**Evidence** [loan_security_release.json L138–198](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.json#L138-L198) `<module>`; [loan_security_release.json L54–63](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.json#L54-L63) `<module>`; [loan_security_release.py L23–172](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_release/loan_security_release.py#L23-L172) `<module>`

---

<a id="l-rest-1-062"></a>

### L-REST-1-062 · Loan Security Sale: record kind and naming

`naming` · trigger `validate` · applies to Loan Security Sale · confidence high

Loan Security Sale: Records are named by the pattern `LSS-.#####`; it is a standalone record; it has a draft, submitted and cancelled lifecycle. In addition, changes are tracked; the title shown is `loan`; searching also looks at `applicant`, `status`.

**Evidence** [loan_security_sale.json L1–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.json#L1-L25) `<module>`; [loan_security_sale.json L278–338](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.json#L278-L338) `<module>`; [loan_security_sale.json L43–52](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.json#L43-L52) `<module>`; [loan_security_sale.json L87–95](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.json#L87-L95) `<module>`; [loan_security_sale.json L111–121](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.json#L111-L121) `<module>`; [loan_security_sale.py L38–187](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L38-L187) `<module>`

---

<a id="l-rest-1-063"></a>

### L-REST-1-063 · Loan Security Sale: fields 1 of 5 (loan, loan_security_shortfall, reason, and more)

`data-model` · trigger `validate` · applies to Loan Security Sale · confidence high

Loan Security Sale has these fields: `loan` (link to `Loan`; mandatory), `loan_security_shortfall` (link to `Loan Security Shortfall`), `reason` (choice of Margin Call Not Cured, Loan Default, Borrower Request; mandatory), `posting_date` (date; mandatory; default Today), `applicant_type` (choice of Employee, Member, Customer; read only; copied from `loan.applicant_type`), `applicant` (link whose record type is taken from `applicant_type`; read only; copied from `loan.applicant`), `company` (link to `Company`; read only; copied from `loan.company`), `applicant_email` (e-mail address; read only).

**Evidence** [loan_security_sale.json L43–110](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.json#L43-L110) `<module>`; [loan_security_sale.py L38–187](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L38-L187) `<module>`

---

<a id="l-rest-1-064"></a>

### L-REST-1-064 · Loan Security Sale: fields 2 of 5 (status)

`data-model` · trigger `validate` · applies to Loan Security Sale · confidence high

Loan Security Sale has these fields: `status` (choice of Draft, Sold, Proceeds Applied, Cancelled; read only; default Draft; not copied to duplicates).

**Evidence** [loan_security_sale.json L111–121](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.json#L111-L121) `<module>`; [loan_security_sale.py L38–187](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L38-L187) `<module>`

---

<a id="l-rest-1-065"></a>

### L-REST-1-065 · Loan Security Sale: fields 3 of 5 (amount_to_recover, shortfall_amount, overdue_dues, and more)

`data-model` · trigger `validate` · applies to Loan Security Sale · confidence high

Loan Security Sale has these fields: `amount_to_recover` (amount in the company default currency; read only when `loan_security_shortfall` has a value), `shortfall_amount` (amount in the company default currency; read only; shown when `loan_security_shortfall` has a value), `overdue_dues` (amount in the company default currency; read only; shown when `loan_security_shortfall` has a value), `items` (child table of `Loan Security Sale Item`; mandatory).

**Evidence** [loan_security_sale.json L127–171](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.json#L127-L171) `<module>`; [loan_security_sale.py L38–187](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L38-L187) `<module>`

---

<a id="l-rest-1-066"></a>

### L-REST-1-066 · Loan Security Sale: fields 4 of 5 (gross_proceeds, redemption_reference, deductions, and more)

`data-model` · trigger `validate` · applies to Loan Security Sale · confidence high

Loan Security Sale has these fields: `gross_proceeds` (amount in the company default currency; read only), `redemption_reference` (text; read only; not copied to duplicates; shown when `redemption_reference` has a value), `deductions` (amount in the company default currency; may not be negative), `charges` (amount in the company default currency; may not be negative), `charge_voucher_type` (link to `DocType`; read only; hidden; not copied to duplicates), `charge_voucher` (link whose record type is taken from `charge_voucher_type`; read only; not copied to duplicates; shown when `charge_voucher` has a value), `net_proceeds` (amount in the company default currency; read only).

**Evidence** [loan_security_sale.json L177–234](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.json#L177-L234) `<module>`; [loan_security_sale.py L38–187](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L38-L187) `<module>`

---

<a id="l-rest-1-067"></a>

### L-REST-1-067 · Loan Security Sale: fields 5 of 5 (repayments, proceeds_date, surplus_amount, and more)

`data-model` · trigger `validate` · applies to Loan Security Sale · confidence high

Loan Security Sale has these fields: `repayments` (child table of `Loan Security Sale Repayment`; read only; not copied to duplicates), `proceeds_date` (date; read only; not copied to duplicates), `surplus_amount` (amount in the company default currency; read only; not copied to duplicates), `amended_from` (link to `Loan Security Sale`; read only; not copied to duplicates).

**Evidence** [loan_security_sale.json L244–279](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.json#L244-L279) `<module>`; [loan_security_sale.py L38–187](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L38-L187) `<module>`

---

<a id="l-rest-1-068"></a>

### L-REST-1-068 · Loan Security Sale: role permissions

`permission` · trigger `validate` · applies to Loan Security Sale · confidence high

Access to Loan Security Sale is granted by role: System Manager may read, write, create, delete, submit, cancel, amend, report, export, share, print, email; Loan Manager may read, write, create, delete, submit, cancel, amend, report, export, share, print, email; Loan Reporter may read, report, export, print, email. A role that is not listed has no access through this table.

**Evidence** [loan_security_sale.json L290–329](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.json#L290-L329) `<module>`; [loan_security_sale.py L38–187](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L38-L187) `<module>`

---

<a id="l-rest-1-069"></a>

### L-REST-1-069 · Loan Security Sale Item: record kind and naming

`naming` · trigger `validate` · applies to Loan Security Sale Item · confidence high

Loan Security Sale Item: Rows have no own naming rule; it is a child table stored inside a parent document; it cannot be submitted.

**Evidence** [loan_security_sale_item.json L1–116](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale_item/loan_security_sale_item.json#L1-L116) `<module>`; [loan_security_sale_item.py L7–31](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale_item/loan_security_sale_item.py#L7-L31) `<module>`

---

<a id="l-rest-1-070"></a>

### L-REST-1-070 · Loan Security Sale Item: fields 1 of 2 (loan_security, loan_security_name, is_mutual_fund, and more)

`data-model` · trigger `validate` · applies to Loan Security Sale Item · confidence high

Loan Security Sale Item has these fields: `loan_security` (link to `Loan Security`; mandatory), `loan_security_name` (text; read only; copied from `loan_security.loan_security_name`), `is_mutual_fund` (yes/no; read only; hidden; default 0; copied from `loan_security.is_mutual_fund`), `mutual_fund_holding` (link to `Mutual Fund Holding`; shown when `is_mutual_fund` has a value), `pledged_qty` (decimal number; read only), `qty` (decimal number; may not be negative), `expected_price` (amount; read only), `sold_qty` (decimal number; may not be negative).

**Evidence** [loan_security_sale_item.json L21–87](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale_item/loan_security_sale_item.json#L21-L87) `<module>`; [loan_security_sale_item.py L7–31](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale_item/loan_security_sale_item.py#L7-L31) `<module>`

---

<a id="l-rest-1-071"></a>

### L-REST-1-071 · Loan Security Sale Item: fields 2 of 2 (sale_price, proceeds)

`data-model` · trigger `validate` · applies to Loan Security Sale Item · confidence high

Loan Security Sale Item has these fields: `sale_price` (amount; may not be negative), `proceeds` (amount; read only).

**Evidence** [loan_security_sale_item.json L88–101](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale_item/loan_security_sale_item.json#L88-L101) `<module>`; [loan_security_sale_item.py L7–31](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale_item/loan_security_sale_item.py#L7-L31) `<module>`

---

<a id="l-rest-1-072"></a>

### L-REST-1-072 · Loan Security Sale Repayment: record kind and naming

`naming` · trigger `validate` · applies to Loan Security Sale Repayment · confidence high

Loan Security Sale Repayment: Rows have no own naming rule; it is a child table stored inside a parent document; it cannot be submitted.

**Evidence** [loan_security_sale_repayment.json L1–58](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale_repayment/loan_security_sale_repayment.json#L1-L58) `<module>`; [loan_security_sale_repayment.py L7–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale_repayment/loan_security_sale_repayment.py#L7-L25) `<module>`

---

<a id="l-rest-1-073"></a>

### L-REST-1-073 · Loan Security Sale Repayment: fields (loan_repayment, loan_disbursement, repayment_type, and more)

`data-model` · trigger `validate` · applies to Loan Security Sale Repayment · confidence high

Loan Security Sale Repayment has these fields: `loan_repayment` (link to `Loan Repayment`; read only), `loan_disbursement` (link to `Loan Disbursement`; read only), `repayment_type` (text; read only), `amount` (amount; read only).

**Evidence** [loan_security_sale_repayment.json L14–43](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale_repayment/loan_security_sale_repayment.json#L14-L43) `<module>`; [loan_security_sale_repayment.py L7–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale_repayment/loan_security_sale_repayment.py#L7-L25) `<module>`

---

<a id="l-rest-1-074"></a>

### L-REST-1-074 · Loan Security Shortfall: record kind and naming

`naming` · trigger `validate` · applies to Loan Security Shortfall · confidence high

Loan Security Shortfall: Records are named by the pattern `LM-LSS-.#####`; it is a standalone record; it cannot be submitted. In addition, changes are tracked; quick entry is allowed; users are not offered manual creation from lists and link fields.

**Evidence** [loan_security_shortfall.json L1–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.json#L1-L25) `<module>`; [loan_security_shortfall.json L180–240](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.json#L180-L240) `<module>`; [loan_security_shortfall.py L18–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L18-L46) `<module>`

---

<a id="l-rest-1-075"></a>

### L-REST-1-075 · Loan Security Shortfall: fields 1 of 3 (loan, loan_amount, security_value, and more)

`data-model` · trigger `validate` · applies to Loan Security Shortfall · confidence high

Loan Security Shortfall has these fields: `loan` (link to `Loan`; read only), `loan_amount` (amount in the company default currency; read only), `security_value` (amount in the company default currency; read only), `shortfall_amount` (amount in the company default currency; read only), `shortfall_time` (date and time; read only), `status` (choice of blank, Pending, Notified, Escalated, Sale Triggered, Completed; read only; default Pending), `process_loan_security_shortfall` (link to `Process Loan Security Shortfall`; read only), `shortfall_percentage` (percentage; read only).

**Evidence** [loan_security_shortfall.json L34–111](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.json#L34-L111) `<module>`; [loan_security_shortfall.py L18–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L18-L46) `<module>`

---

<a id="l-rest-1-076"></a>

### L-REST-1-076 · Loan Security Shortfall: fields 2 of 3 (notified_on, cure_by, reminded_on, and more)

`data-model` · trigger `validate` · applies to Loan Security Shortfall · confidence high

Loan Security Shortfall has these fields: `notified_on` (date and time; read only), `cure_by` (date; read only), `reminded_on` (date and time; read only), `cure_method` (choice of blank, Repayment, Additional Pledge, Price Recovery, Sale; read only), `missing_price` (yes/no; read only; default 0), `email_missing` (yes/no; read only; default 0), `applicant_email` (e-mail address; read only), `applicant_type` (choice of Employee, Member, Customer; copied from `loan.applicant_type`).

**Evidence** [loan_security_shortfall.json L117–180](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.json#L117-L180) `<module>`; [loan_security_shortfall.py L18–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L18-L46) `<module>`

---

<a id="l-rest-1-077"></a>

### L-REST-1-077 · Loan Security Shortfall: fields 3 of 3 (applicant)

`data-model` · trigger `validate` · applies to Loan Security Shortfall · confidence high

Loan Security Shortfall has these fields: `applicant` (link whose record type is taken from `applicant_type`; copied from `loan.applicant`).

**Evidence** [loan_security_shortfall.json L181–189](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.json#L181-L189) `<module>`; [loan_security_shortfall.py L18–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L18-L46) `<module>`

---

<a id="l-rest-1-078"></a>

### L-REST-1-078 · Loan Security Shortfall: role permissions

`permission` · trigger `validate` · applies to Loan Security Shortfall · confidence high

Access to Loan Security Shortfall is granted by role: System Manager may read, write, create, delete, report, export, share, print, email; Loan Manager may read, write, create, delete, report, export, share, print, email; Loan Reporter may read, report, export, print, email. A role that is not listed has no access through this table.

**Evidence** [loan_security_shortfall.json L200–233](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.json#L200-L233) `<module>`; [loan_security_shortfall.py L18–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L18-L46) `<module>`

---

<a id="l-rest-1-079"></a>

### L-REST-1-079 · Loan Security Type: record kind and naming

`naming` · trigger `validate` · applies to Loan Security Type · confidence high

Loan Security Type: Records are named by the value of `loan_security_type`; it is a standalone record; it cannot be submitted. In addition, changes are tracked; quick entry is allowed.

**Evidence** [loan_security_type.json L1–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_type/loan_security_type.json#L1-L25) `<module>`; [loan_security_type.json L97–157](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_type/loan_security_type.json#L97-L157) `<module>`; [loan_security_type.json L31–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_type/loan_security_type.json#L31-L38) `<module>`; [loan_security_type.py L13–37](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_type/loan_security_type.py#L13-L37) `<module>`

---

<a id="l-rest-1-080"></a>

### L-REST-1-080 · Loan Security Type: fields 1 of 2 (disabled, loan_security_type, haircut, and more)

`data-model` · trigger `validate` · applies to Loan Security Type · confidence high

Loan Security Type has these fields: `disabled` (yes/no; default 0), `loan_security_type` (text; mandatory; unique), `haircut` (percentage; default 0), `loan_to_value_ratio` (percentage), `sell_ltv` (percentage), `price_validity_days` (whole number; mandatory; may not be negative; default 1), `is_mutual_fund` (yes/no; default 0).

**Evidence** [loan_security_type.json L25–85](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_type/loan_security_type.json#L25-L85) `<module>`; [loan_security_type.py L13–37](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_type/loan_security_type.py#L13-L37) `<module>`

---

<a id="l-rest-1-081"></a>

### L-REST-1-081 · Loan Security Type: fields 2 of 2 (max_single_security_pct, max_exposure_per_security)

`data-model` · trigger `validate` · applies to Loan Security Type · confidence high

Loan Security Type has these fields: `max_single_security_pct` (percentage), `max_exposure_per_security` (amount; may not be negative).

**Evidence** [loan_security_type.json L92–108](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_type/loan_security_type.json#L92-L108) `<module>`; [loan_security_type.py L13–37](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_type/loan_security_type.py#L13-L37) `<module>`

---

<a id="l-rest-1-082"></a>

### L-REST-1-082 · Loan Security Type: role permissions

`permission` · trigger `validate` · applies to Loan Security Type · confidence high

Access to Loan Security Type is granted by role: System Manager may read, write, create, delete, report, export, share, print, email; Loan Manager may read, write, create, delete, report, export, share, print, email; Loan Reporter may read, report, export, print, email. A role that is not listed has no access through this table.

**Evidence** [loan_security_type.json L117–150](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_type/loan_security_type.json#L117-L150) `<module>`; [loan_security_type.py L13–37](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_type/loan_security_type.py#L13-L37) `<module>`

---

<a id="l-rest-1-083"></a>

### L-REST-1-083 · Loan Skipped Installment: record kind and naming

`naming` · trigger `validate` · applies to Loan Skipped Installment · confidence high

Loan Skipped Installment: Rows have no own naming rule; it is a child table stored inside a parent document; it cannot be submitted.

**Evidence** [loan_skipped_installment.json L1–61](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_skipped_installment/loan_skipped_installment.json#L1-L61) `<module>`; [loan_skipped_installment.py L7–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_skipped_installment/loan_skipped_installment.py#L7-L25) `<module>`

---

<a id="l-rest-1-084"></a>

### L-REST-1-084 · Loan Skipped Installment: fields (payment_date, principal_amount, interest_amount, and more)

`data-model` · trigger `validate` · applies to Loan Skipped Installment · confidence high

Loan Skipped Installment has these fields: `payment_date` (date; mandatory), `principal_amount` (amount; read only), `interest_amount` (amount; read only), `total_payment` (amount; read only).

**Evidence** [loan_skipped_installment.json L14–45](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_skipped_installment/loan_skipped_installment.json#L14-L45) `<module>`; [loan_skipped_installment.py L7–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_skipped_installment/loan_skipped_installment.py#L7-L25) `<module>`

---

<a id="l-rest-1-085"></a>

### L-REST-1-085 · Mutual Fund Holding: record kind and naming

`naming` · trigger `validate` · applies to Mutual Fund Holding · confidence high

Mutual Fund Holding: Records are named by the pattern `MFH-.YYYY.-.#####`; it is a standalone record; it cannot be submitted. In addition, changes are tracked; the title shown is `title`; searching also looks at `folio_number`, `applicant_name`, `loan_security`.

**Evidence** [mutual_fund_holding.json L1–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.json#L1-L25) `<module>`; [mutual_fund_holding.json L176–236](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.json#L176-L236) `<module>`; [mutual_fund_holding.json L33–39](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.json#L33-L39) `<module>`; [mutual_fund_holding.json L95–102](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.json#L95-L102) `<module>`; [mutual_fund_holding.json L57–62](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.json#L57-L62) `<module>`; [mutual_fund_holding.json L67–75](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.json#L67-L75) `<module>`; [mutual_fund_holding.py L18–131](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L18-L131) `<module>`

---

<a id="l-rest-1-086"></a>

### L-REST-1-086 · Mutual Fund Holding: fields 1 of 3 (title, applicant_type, applicant, and more)

`data-model` · trigger `validate` · applies to Mutual Fund Holding · confidence high

Mutual Fund Holding has these fields: `title` (text; read only; hidden), `applicant_type` (choice of Employee, Member, Customer; mandatory; default Customer), `applicant` (link whose record type is taken from `applicant_type`; mandatory), `applicant_name` (text; read only), `loan_security` (link to `Loan Security`; mandatory), `scheme_code` (text; read only; copied from `loan_security.scheme_code`), `lock_in_days` (whole number; read only; copied from `loan_security.lock_in_days`).

**Evidence** [mutual_fund_holding.json L33–89](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.json#L33-L89) `<module>`; [mutual_fund_holding.py L18–131](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L18-L131) `<module>`

---

<a id="l-rest-1-087"></a>

### L-REST-1-087 · Mutual Fund Holding: fields 2 of 3 (folio_number, holding_mode, holding_type, and more)

`data-model` · trigger `validate` · applies to Mutual Fund Holding · confidence high

Mutual Fund Holding has these fields: `folio_number` (text; mandatory), `holding_mode` (choice of blank, Demat, Statement of Account; mandatory), `holding_type` (choice of blank, Single, Joint, Anyone or Survivor, Minor; mandatory), `all_holders_signed` (yes/no; default 0; shown when `holding_type` is Joint or Anyone or Survivor), `units_held` (decimal number), `statement` (file attachment), `pledged_units` (decimal number; read only; computed and not stored), `status` (choice of Free, Partly Pledged, Pledged; read only; computed and not stored).

**Evidence** [mutual_fund_holding.json L95–165](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.json#L95-L165) `<module>`; [mutual_fund_holding.py L18–131](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L18-L131) `<module>`

---

<a id="l-rest-1-088"></a>

### L-REST-1-088 · Mutual Fund Holding: fields 3 of 3 (lots, fetched_on)

`data-model` · trigger `validate` · applies to Mutual Fund Holding · confidence high

Mutual Fund Holding has these fields: `lots` (child table of `Mutual Fund Holding Lot`), `fetched_on` (date and time; read only).

**Evidence** [mutual_fund_holding.json L171–183](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.json#L171-L183) `<module>`; [mutual_fund_holding.py L18–131](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L18-L131) `<module>`

---

<a id="l-rest-1-089"></a>

### L-REST-1-089 · Mutual Fund Holding: role permissions

`permission` · trigger `validate` · applies to Mutual Fund Holding · confidence high

Access to Mutual Fund Holding is granted by role: System Manager may read, write, create, delete, report, export, share, print, email; Loan Manager may read, write, create, delete, report, export, share, print, email; Loan Reporter may read, report, export, print, email. A role that is not listed has no access through this table.

**Evidence** [mutual_fund_holding.json L193–226](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.json#L193-L226) `<module>`; [mutual_fund_holding.py L18–131](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.py#L18-L131) `<module>`

---

<a id="l-rest-1-090"></a>

### L-REST-1-090 · Mutual Fund Holding Lot: record kind and naming

`naming` · trigger `validate` · applies to Mutual Fund Holding Lot · confidence high

Mutual Fund Holding Lot: Rows have no own naming rule; it is a child table stored inside a parent document; it cannot be submitted.

**Evidence** [mutual_fund_holding_lot.json L1–42](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding_lot/mutual_fund_holding_lot.json#L1-L42) `<module>`; [mutual_fund_holding_lot.py L7–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding_lot/mutual_fund_holding_lot.py#L7-L23) `<module>`

---

<a id="l-rest-1-091"></a>

### L-REST-1-091 · Mutual Fund Holding Lot: fields (purchase_date, units)

`data-model` · trigger `validate` · applies to Mutual Fund Holding Lot · confidence high

Mutual Fund Holding Lot has these fields: `purchase_date` (date; mandatory), `units` (decimal number; mandatory; may not be negative).

**Evidence** [mutual_fund_holding_lot.json L12–26](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding_lot/mutual_fund_holding_lot.json#L12-L26) `<module>`; [mutual_fund_holding_lot.py L7–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding_lot/mutual_fund_holding_lot.py#L7-L23) `<module>`

---

<a id="l-rest-1-092"></a>

### L-REST-1-092 · Pledge: record kind and naming

`naming` · trigger `validate` · applies to Pledge · confidence high

Pledge: Rows have no own naming rule; it is a child table stored inside a parent document; it cannot be submitted. In addition, changes are tracked; quick entry is allowed.

**Evidence** [pledge.json L1–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/pledge/pledge.json#L1-L25) `<module>`; [pledge.json L111–171](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/pledge/pledge.json#L111-L171) `<module>`; [pledge.py L9–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/pledge/pledge.py#L9-L38) `<module>`

---

<a id="l-rest-1-093"></a>

### L-REST-1-093 · Pledge: fields 1 of 3 (loan_security, loan_security_type, loan_security_code, and more)

`data-model` · trigger `validate` · applies to Pledge · confidence high

Pledge has these fields: `loan_security` (link to `Loan Security`; mandatory), `loan_security_type` (link to `Loan Security Type`; read only; copied from `loan_security.loan_security_type`), `loan_security_code` (text; copied from `loan_security.loan_security_code`), `qty` (decimal number; may not be negative), `loan_security_price` (amount in the company default currency), `haircut` (percentage; read only; copied from `loan_security.haircut`), `amount` (amount in the company default currency; read only), `post_haircut_amount` (amount in the company default currency; read only).

**Evidence** [pledge.json L28–90](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/pledge/pledge.json#L28-L90) `<module>`; [pledge.py L9–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/pledge/pledge.py#L9-L38) `<module>`

---

<a id="l-rest-1-094"></a>

### L-REST-1-094 · Pledge: fields 2 of 3 (loan_security_name, lien_reference)

`data-model` · trigger `validate` · applies to Pledge · confidence high

Pledge has these fields: `loan_security_name` (text; read only; copied from `loan_security.loan_security_name`), `lien_reference` (text; changeable after submission).

**Evidence** [pledge.json L91–105](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/pledge/pledge.json#L91-L105) `<module>`; [pledge.py L9–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/pledge/pledge.py#L9-L38) `<module>`

---

<a id="l-rest-1-095"></a>

### L-REST-1-095 · Pledge: fields 3 of 3 (is_mutual_fund, mutual_fund_holding, folio_number, and more)

`data-model` · trigger `validate` · applies to Pledge · confidence high

Pledge has these fields, in a section shown only when `is_mutual_fund` has a value: `is_mutual_fund` (yes/no; read only; hidden; default 0; copied from `loan_security.is_mutual_fund`), `mutual_fund_holding` (link to `Mutual Fund Holding`; changeable after submission), `folio_number` (text; read only; copied from `mutual_fund_holding.folio_number`; changeable after submission), `holding_mode` (text; read only; copied from `mutual_fund_holding.holding_mode`; changeable after submission), `purchase_date` (date; changeable after submission).

**Evidence** [pledge.json L112–156](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/pledge/pledge.json#L112-L156) `<module>`; [pledge.json L106–111](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/pledge/pledge.json#L106-L111) `<module>`; [pledge.py L9–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/pledge/pledge.py#L9-L38) `<module>`

---

<a id="l-rest-1-096"></a>

### L-REST-1-096 · Portal Secured Loan: record kind and naming

`naming` · trigger `validate` · applies to Portal Secured Loan · confidence high

Portal Secured Loan: Rows have no own naming rule; it is a child table stored inside a parent document; it cannot be submitted.

**Evidence** [portal_secured_loan.json L1–44](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/portal_secured_loan/portal_secured_loan.json#L1-L44) `<module>`; [portal_secured_loan.py L7–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/portal_secured_loan/portal_secured_loan.py#L7-L23) `<module>`

---

<a id="l-rest-1-097"></a>

### L-REST-1-097 · Portal Secured Loan: fields (collateral, loan_product)

`data-model` · trigger `validate` · applies to Portal Secured Loan · confidence high

Portal Secured Loan has these fields: `collateral` (choice of Mutual Funds, Shares, Gold, Vehicle; mandatory), `loan_product` (link to `Loan Product`; mandatory).

**Evidence** [portal_secured_loan.json L12–28](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/portal_secured_loan/portal_secured_loan.json#L12-L28) `<module>`; [portal_secured_loan.py L7–23](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/portal_secured_loan/portal_secured_loan.py#L7-L23) `<module>`

---

<a id="l-rest-1-098"></a>

### L-REST-1-098 · Prepayment Charges: record kind and naming

`naming` · trigger `validate` · applies to Prepayment Charges · confidence high

Prepayment Charges: Rows have no own naming rule; it is a child table stored inside a parent document; it cannot be submitted. In addition, records may be renamed.

**Evidence** [prepayment_charges.json L1–39](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/prepayment_charges/prepayment_charges.json#L1-L39) `<module>`; [prepayment_charges.py L8–24](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/prepayment_charges/prepayment_charges.py#L8-L24) `<module>`

---

<a id="l-rest-1-099"></a>

### L-REST-1-099 · Prepayment Charges: fields (charge, amount)

`data-model` · trigger `validate` · applies to Prepayment Charges · confidence high

Prepayment Charges has these fields: `charge` (link to `Item`), `amount` (amount).

**Evidence** [prepayment_charges.json L13–25](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/prepayment_charges/prepayment_charges.json#L13-L25) `<module>`; [prepayment_charges.py L8–24](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/prepayment_charges/prepayment_charges.py#L8-L24) `<module>`

---

<a id="l-rest-1-100"></a>

### L-REST-1-100 · Promise to Pay: record kind and naming

`naming` · trigger `validate` · applies to Promise to Pay · confidence high

Promise to Pay: Records get a random name; it is a child table stored inside a parent document; it cannot be submitted.

**Evidence** [promise_to_pay.json L1–71](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/promise_to_pay/promise_to_pay.json#L1-L71) `<module>`; [promise_to_pay.py L8–28](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/promise_to_pay/promise_to_pay.py#L8-L28) `<module>`

---

<a id="l-rest-1-101"></a>

### L-REST-1-101 · Promise to Pay: fields (promised_date, promised_amount, status, and more)

`data-model` · trigger `validate` · applies to Promise to Pay · confidence high

Promise to Pay has these fields: `promised_date` (date; mandatory), `promised_amount` (amount; mandatory), `status` (choice of Open, Kept, Broken, Partial; mandatory; default Open), `actual_paid_amount` (amount), `captured_by` (link to `User`), `remarks` (short text).

**Evidence** [promise_to_pay.json L16–55](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/promise_to_pay/promise_to_pay.json#L16-L55) `<module>`; [promise_to_pay.py L8–28](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/promise_to_pay/promise_to_pay.py#L8-L28) `<module>`

---

<a id="l-rest-1-102"></a>

### L-REST-1-102 · Proposed Pledge: record kind and naming

`naming` · trigger `validate` · applies to Proposed Pledge · confidence high

Proposed Pledge: Rows have no own naming rule; it is a child table stored inside a parent document; it cannot be submitted. In addition, changes are tracked; quick entry is allowed.

**Evidence** [proposed_pledge.json L1–100](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/proposed_pledge/proposed_pledge.json#L1-L100) `<module>`; [proposed_pledge.py L9–32](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/proposed_pledge/proposed_pledge.py#L9-L32) `<module>`

---

<a id="l-rest-1-103"></a>

### L-REST-1-103 · Proposed Pledge: fields 1 of 2 (loan_security_price, amount, haircut, and more)

`data-model` · trigger `validate` · applies to Proposed Pledge · confidence high

Proposed Pledge has these fields: `loan_security_price` (amount in the company default currency), `amount` (amount in the company default currency; read only), `haircut` (percentage; read only; copied from `loan_security.haircut`), `qty` (decimal number; may not be negative; copied from `loan_security_pledge.qty`), `loan_security` (link to `Loan Security`), `post_haircut_amount` (amount in the company default currency; read only), `loan_security_name` (text; read only; copied from `loan_security.loan_security_name`), `mutual_fund_holding` (link to `Mutual Fund Holding`; shown when `mutual_fund_holding` has a value).

**Evidence** [proposed_pledge.json L19–77](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/proposed_pledge/proposed_pledge.json#L19-L77) `<module>`; [proposed_pledge.py L9–32](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/proposed_pledge/proposed_pledge.py#L9-L32) `<module>`

---

<a id="l-rest-1-104"></a>

### L-REST-1-104 · Proposed Pledge: fields 2 of 2 (purchase_date)

`data-model` · trigger `validate` · applies to Proposed Pledge · confidence high

Proposed Pledge has these fields: `purchase_date` (date; shown when `mutual_fund_holding` has a value).

**Evidence** [proposed_pledge.json L78–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/proposed_pledge/proposed_pledge.json#L78-L84) `<module>`; [proposed_pledge.py L9–32](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/proposed_pledge/proposed_pledge.py#L9-L32) `<module>`

---

<a id="l-rest-1-105"></a>

### L-REST-1-105 · Sanctioned Loan Amount: record kind and naming

`naming` · trigger `validate` · applies to Sanctioned Loan Amount · confidence high

Sanctioned Loan Amount: Records are named by the pattern `LM-SLA-.####`; it is a standalone record; it cannot be submitted. In addition, changes are tracked.

**Evidence** [sanctioned_loan_amount.json L1–98](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/sanctioned_loan_amount/sanctioned_loan_amount.json#L1-L98) `<module>`; [sanctioned_loan_amount.py L10–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/sanctioned_loan_amount/sanctioned_loan_amount.py#L10-L35) `<module>`

---

<a id="l-rest-1-106"></a>

### L-REST-1-106 · Sanctioned Loan Amount: fields (applicant_type, applicant, company, and more)

`data-model` · trigger `validate` · applies to Sanctioned Loan Amount · confidence high

Sanctioned Loan Amount has these fields: `applicant_type` (choice of Employee, Member, Customer; mandatory), `applicant` (link whose record type is taken from `applicant_type`; mandatory), `company` (link to `Company`; mandatory), `sanctioned_amount_limit` (amount in the company default currency; mandatory).

**Evidence** [sanctioned_loan_amount.json L16–51](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/sanctioned_loan_amount/sanctioned_loan_amount.json#L16-L51) `<module>`; [sanctioned_loan_amount.py L10–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/sanctioned_loan_amount/sanctioned_loan_amount.py#L10-L35) `<module>`

---

<a id="l-rest-1-107"></a>

### L-REST-1-107 · Sanctioned Loan Amount: role permissions

`permission` · trigger `validate` · applies to Sanctioned Loan Amount · confidence high

Access to Sanctioned Loan Amount is granted by role: System Manager may read, write, create, delete, report, export, share, print, email; Loan Manager may read, write, create, delete, report, export, share, print, email; Loan Reporter may read, report, export, print, email. A role that is not listed has no access through this table.

**Evidence** [sanctioned_loan_amount.json L59–92](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/sanctioned_loan_amount/sanctioned_loan_amount.json#L59-L92) `<module>`; [sanctioned_loan_amount.py L10–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/sanctioned_loan_amount/sanctioned_loan_amount.py#L10-L35) `<module>`

---

<a id="l-rest-1-108"></a>

### L-REST-1-108 · Unpledge: record kind and naming

`naming` · trigger `validate` · applies to Unpledge · confidence high

Unpledge: Rows have no own naming rule; it is a child table stored inside a parent document; it cannot be submitted. In addition, changes are tracked; quick entry is allowed.

**Evidence** [unpledge.json L1–110](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/unpledge/unpledge.json#L1-L110) `<module>`; [unpledge.py L9–32](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/unpledge/unpledge.py#L9-L32) `<module>`

---

<a id="l-rest-1-109"></a>

### L-REST-1-109 · Unpledge: fields 1 of 2 (loan_security, loan_security_type, loan_security_code, and more)

`data-model` · trigger `validate` · applies to Unpledge · confidence high

Unpledge has these fields: `loan_security` (link to `Loan Security`; mandatory), `loan_security_type` (link to `Loan Security Type`; read only; copied from `loan_security.loan_security_type`), `loan_security_code` (text; copied from `loan_security.loan_security_code`), `qty` (decimal number; mandatory; may not be negative), `haircut` (percentage; read only; copied from `loan_security.haircut`), `loan_security_name` (text; read only; copied from `loan_security.loan_security_name`), `release_reference` (text; changeable after submission), `is_mutual_fund` (yes/no; read only; hidden; default 0; copied from `loan_security.is_mutual_fund`).

**Evidence** [unpledge.json L20–85](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/unpledge/unpledge.json#L20-L85) `<module>`; [unpledge.py L9–32](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/unpledge/unpledge.py#L9-L32) `<module>`

---

<a id="l-rest-1-110"></a>

### L-REST-1-110 · Unpledge: fields 2 of 2 (mutual_fund_holding)

`data-model` · trigger `validate` · applies to Unpledge · confidence high

Unpledge has these fields: `mutual_fund_holding` (link to `Mutual Fund Holding`; shown when `is_mutual_fund` has a value).

**Evidence** [unpledge.json L86–94](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/unpledge/unpledge.json#L86-L94) `<module>`; [unpledge.py L9–32](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/unpledge/unpledge.py#L9-L32) `<module>`

---

<a id="l-rest-1-111"></a>

### L-REST-1-111 · Mutual fund holding form offers only mutual fund securities

`defaulting` · trigger `client` · applies to Mutual Fund Holding · confidence high

On the Mutual Fund Holding form, the `loan_security` picker lists only loan securities flagged `is_mutual_fund`.

**Evidence** [mutual_fund_holding.js L4–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/collateral/doctype/mutual_fund_holding/mutual_fund_holding.js#L4-L8) `<module>`

---

<a id="l-rest-1-112"></a>

### L-REST-1-112 · Top pledged securities chart filter

`report` · trigger `client` · applies to Loan Security · confidence high

The Top 10 Pledged Loan Securities dashboard chart reads its data from the chart source method and offers one filter, `company`, defaulting to the company default of the user.

**Evidence** [top_10_pledged_loan_securities.js L3–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/dashboard_chart_source/top_10_pledged_loan_securities/top_10_pledged_loan_securities.js#L3-L14) `<module>`

---

<a id="l-rest-1-113"></a>

### L-REST-1-113 · Hardship restructure button on a collection case

`permission` · trigger `client` · applies to Collection Case, Loan Restructure · confidence high

A Hardship / Restructure action is offered on a Collection Case only when it has no `linked_restructure`, its `status` is neither Resolved nor Closed, and the user may create Loan Restructure records.

**Evidence** [collection_case.js L5–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case/collection_case.js#L5-L14) `<module>`

---

<a id="l-rest-1-114"></a>

### L-REST-1-114 · Launching a hardship restructure from a case

`integration` · trigger `client` · applies to Collection Case, Loan Restructure · confidence high

The action asks for a restructure type (mandatory; Normal Restructure by default, or Pre Payment or Advance Payment), calls the hardship launch method with the case name and that type, and reloads the case.

**Evidence** [collection_case.js L16–44](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case/collection_case.js#L16-L44) `<module>`

---

<a id="l-rest-1-115"></a>

### L-REST-1-115 · Collection case list colours

`report` · trigger `client` · applies to Collection Case · confidence high

The case list colours `status`: Open orange, In Progress blue, Promise to Pay yellow, Broken PTP red, Hardship Requested purple, Resolved green, Closed grey; clicking filters by that status.

**Evidence** [collection_case_list.js L4–16](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/collection_case/collection_case_list.js#L4-L16) `<module>`

---

<a id="l-rest-1-116"></a>

### L-REST-1-116 · Holding picker on security assignment rows

`defaulting` · trigger `client` · applies to Loan Security Assignment, Mutual Fund Holding · confidence high

For each pledge row, the `mutual_fund_holding` picker is limited to holdings of the same `applicant_type`, `applicant` and the row `loan_security`.

**Evidence** [loan_security_assignment.js L8–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.js#L8-L17) `<module>`

---

<a id="l-rest-1-117"></a>

### L-REST-1-117 · Release action on a security assignment

`state` · trigger `client` · applies to Loan Security Assignment · confidence high

When `status` is Release Requested, the form offers a Release action. It asks for an optional release reference, calls the release method with the assignment name and the reference, and reloads.

**Evidence** [loan_security_assignment.js L20–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.js#L20-L27) `<module>`; [loan_security_assignment.js L45–63](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.js#L45-L63) `<module>`

---

<a id="l-rest-1-118"></a>

### L-REST-1-118 · Pledge row amounts calculated in the browser

`calculation` · trigger `client` · applies to Loan Security Assignment, Pledge · confidence high

When quantity or price of a pledge row changes, the form sets the row `amount` to quantity times price, and `post_haircut_amount` to the amount less the haircut percentage, truncated to a whole number. It then sets `total_security_value` to the sum of row amounts and `maximum_loan_value` to the sum of post haircut amounts.

**Edge cases**

- The browser value is truncated; the server calculation is what is stored after validation.

**Formula**

amount = qty * loan_security_price; post_haircut_amount = int(amount - amount*haircut/100)

**Evidence** [loan_security_assignment.js L29–43](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.js#L29-L43) `<module>`; [loan_security_assignment.js L88–94](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.js#L88-L94) `<module>`

---

<a id="l-rest-1-119"></a>

### L-REST-1-119 · Price or value fetched when a security is chosen on a pledge row

`defaulting` · trigger `client` · applies to Pledge · confidence high

Choosing a security on a pledge row asks the server for its price or value: a returned quantity, if any, is set on the row, the returned value becomes `loan_security_price`, and the row and totals are recalculated.

**Evidence** [loan_security_assignment.js L66–86](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.js#L66-L86) `<module>`

---

<a id="l-rest-1-120"></a>

### L-REST-1-120 · When mutual fund buttons appear on an assignment

`permission` · trigger `client` · applies to Loan Security Assignment · confidence high

Mutual fund actions are offered only for a saved assignment that is still a draft, or submitted with `status` Pledge Requested, and only when a mutual fund registry is set up. Fetch Holdings is always offered then. Request Lien appears when a row is a mutual fund with `holding_mode` Statement of Account and `lien_status` is not Marked; Confirm Lien appears as well when `lien_status` is OTP Sent.

**Evidence** [loan_security_assignment.js L97–119](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.js#L97-L119) `<module>`

---
