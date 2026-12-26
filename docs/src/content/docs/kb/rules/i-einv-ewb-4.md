---
title: "I-EINV-EWB: rules 362 to 490"
description: "Rule catalogue for E-invoice, e-way bill, GSTIN and PAN checks and the government API clients, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [E-invoice, e-way bill, GSTIN and PAN checks and the government API clients](/kb/india-gst/i-einv-ewb/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-einv-ewb-362"></a>

### I-EINV-EWB-362 · GST Settings fields from auto_reconciliation_days_section

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `auto_reconciliation_days_section` has type Section Break. It is visible when `enable_auto_reconciliation` is on. `inward_supply_period` has type Int. It defaults to `2`. It is visible when `enable_auto_reconciliation` is on. `reconcile_on_monday` has type Check. It defaults to `0`. `reconcile_on_friday` has type Check. It defaults to `1`.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L465–502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L465-L502) `<module>`

---

<a id="i-einv-ewb-363"></a>

### I-EINV-EWB-363 · GST Settings fields from reconcile_on_tuesday

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `reconcile_on_tuesday` has type Check. It defaults to `1`. `reconcile_on_saturday` has type Check. It defaults to `0`. `reconcile_on_wednesday` has type Check. It defaults to `0`. `reconcile_on_sunday` has type Check. It defaults to `0`.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L503–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L503-L526) `<module>`

---

<a id="i-einv-ewb-364"></a>

### I-EINV-EWB-364 · GST Settings fields from reconcile_on_thursday

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `reconcile_on_thursday` has type Check. It defaults to `0`. `enable_retry_einv_ewb_generation` has type Check. It defaults to `0`. It is visible when API access is active. `is_retry_einv_ewb_generation_pending` has type Check and is hidden. It defaults to `0`. `enable_sales_through_ecommerce_operators` has type Check. It defaults to `0`. The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L527–553](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L527-L553) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

---

<a id="i-einv-ewb-365"></a>

### I-EINV-EWB-365 · GST Settings fields from role_allowed_to_modify

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `role_allowed_to_modify` has type Link (Role). It is visible when `restrict_changes_after_gstr_1` is on. `restrict_changes_after_gstr_1` has type Check. It defaults to `0`. It is visible when API access is active. `enable_e_waybill_for_sc` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on. `enable_e_waybill_from_asset_movement` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on. The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L563–591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L563-L591) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

---

<a id="i-einv-ewb-366"></a>

### I-EINV-EWB-366 · GST Settings fields from fetch_e_invoice_details_from_gst_portal

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `fetch_e_invoice_details_from_gst_portal` has type Check. It defaults to `1`. It is visible when `enable_e_invoice` is on. `auto_cancel_e_waybill` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on. It is read-only when `enable_e_invoice` is on. `auto_cancel_e_invoice` has type Check. It defaults to `0`. It is visible when `enable_e_invoice` is on. `reason_for_e_waybill_cancellation` has type Select. Its choices are `Duplicate`, `Order Cancelled`, `Data Entry Mistake`. It defaults to `Data Entry Mistake`. It is visible when `enable_e_waybill` is on. It is required when `auto_cancel_e_waybill` is on. It is read-only when `enable_e_invoice` is on.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L592–626](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L592-L626) `<module>`

---

<a id="i-einv-ewb-367"></a>

### I-EINV-EWB-367 · GST Settings fields from reason_for_e_invoice_cancellation

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `reason_for_e_invoice_cancellation` has type Select. Its choices are `Duplicate`, `Order Cancelled`, `Data Entry Mistake`. It defaults to `Data Entry Mistake`. It is visible when `enable_e_invoice` is on. It is required when `auto_cancel_e_invoice` is on. `compare_unfiled_data` has type Check. It defaults to `1`. It is visible when API access is active and `enable_gstr_1_api` is on. `enable_gstr_1_api` has type Check. It defaults to `0`. It is visible when API access is active. `restrict_cancel_if_e_invoice_final` has type Check. It defaults to `0`. It is visible when `enable_e_invoice` is on. The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L627–659](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L627-L659) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

---

<a id="i-einv-ewb-368"></a>

### I-EINV-EWB-368 · GST Settings fields from e_invoice_reporting_time_limit_days

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `e_invoice_reporting_time_limit_days` has type Int. It defaults to `30`. It is visible when `enable_e_invoice` is on. `use_fallback_for_nic` has type Check. It defaults to `1`. It is visible when API access is active. `section_break_qtlk` has type Section Break. It is visible when API access is active and `enable_e_waybill` is on. `e_waybill_threshold_for_intrastate` has type Table (State-wise e-Waybill Threshold). The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch. Both the general threshold and the state table belong to this section.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L660–686](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L660-L686) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`; [gst_settings.json L43–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L43-L45) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-369"></a>

### I-EINV-EWB-369 · GST Settings fields from nil_exempt_e_invoice_treatment

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `nil_exempt_e_invoice_treatment` has type Select. Its choices are `Do Not Generate`, `Generate with Other Charges`, `Generate with Taxable Values`. It defaults to `Do Not Generate`. It is visible when `enable_e_invoice` is on.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L687–694](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L687-L694) `<module>`

---

<a id="i-einv-ewb-370"></a>

### I-EINV-EWB-370 · GSTIN identity

`data-model` · trigger `called-by:DocType` · applies to GSTIN · India-specific · confidence high

GSTIN is a standalone document without submission. Its name comes from `gstin`. It displays `gstin` as its title. The schema sets `in_create`, which the framework uses for records that users do not add by hand. Its default view is the list.

**Open questions**

- The effect of `in_create` is framework behaviour that was not traced.

**Evidence** [gstin.py L25–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L25-L25) `<module>`; [gstin.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.json#L1-L8) `<module>`; [gstin.json L100–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.json#L100-L142) `<module>`; [gstin.json L103–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.json#L103-L103) `<module>`; [gstin.json L5–5](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.json#L5-L5) `<module>`

---

<a id="i-einv-ewb-371"></a>

### I-EINV-EWB-371 · GSTIN access

`permission` · trigger `called-by:DocType` · applies to GSTIN · India-specific · confidence high

The GSTIN schema grants permissions by role. Users with the System Manager or Accounts Manager role receive the following rights — email, export, print, read, report, share. Users with the Accounts User role receive the following rights — export, read, report.

**Evidence** [gstin.py L25–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L25-L25) `<module>`; [gstin.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.json#L1-L8) `<module>`; [gstin.json L100–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.json#L100-L142) `<module>`

---

<a id="i-einv-ewb-372"></a>

### I-EINV-EWB-372 · GSTIN fields from `gstin`

`data-model` · trigger `called-by:DocType` · applies to GSTIN · India-specific · confidence high

These GSTIN fields are optional unless marked required. `gstin` has type Data and is required, unique. `legal_name` has type Data and is read-only. `trade_name` has type Data and is read-only. `status` has type Data.

**Evidence** [gstin.py L25–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L25-L25) `<module>`; [gstin.json L24–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.json#L24-L50) `<module>`

---

<a id="i-einv-ewb-373"></a>

### I-EINV-EWB-373 · GSTIN fields from registration_date

`data-model` · trigger `called-by:DocType` · applies to GSTIN · India-specific · confidence high

These GSTIN fields are optional unless marked required. `registration_date` has type Date. `cancelled_date` has type Date. `last_updated_on` has type Datetime. `is_blocked` has type Check. It defaults to `0`.

**Evidence** [gstin.py L25–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L25-L25) `<module>`; [gstin.json L51–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.json#L51-L79) `<module>`

---

<a id="i-einv-ewb-374"></a>

### I-EINV-EWB-374 · GSTIN fields from transporter_id_status

`data-model` · trigger `called-by:DocType` · applies to GSTIN · India-specific · confidence high

These GSTIN fields are optional unless marked required. `transporter_id_status` has type Data. `gstr_1_filed_upto` has type Date and is hidden. `last_pan_used_for_gstr` has type Data and is hidden.

**Evidence** [gstin.py L25–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L25-L25) `<module>`; [gstin.json L80–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.json#L80-L101) `<module>`

---

<a id="i-einv-ewb-375"></a>

### I-EINV-EWB-375 · GSTR Action identity

`data-model` · trigger `called-by:DocType` · applies to GSTR Action · India-specific · confidence high

GSTR Action is a child table without submission. The schema specifies no explicit name generator. The schema permits renaming.

**Evidence** [gstr_action.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_action/gstr_action.py#L8-L8) `<module>`; [gstr_action.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_action/gstr_action.json#L1-L8) `<module>`; [gstr_action.json L52–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_action/gstr_action.json#L52-L68) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-376"></a>

### I-EINV-EWB-376 · GSTR Action access

`permission` · trigger `called-by:DocType` · applies to GSTR Action · India-specific · confidence high

GSTR Action declares no separate role grants. It is defined as a child table.

**Evidence** [gstr_action.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_action/gstr_action.py#L8-L8) `<module>`; [gstr_action.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_action/gstr_action.json#L1-L8) `<module>`; [gstr_action.json L52–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_action/gstr_action.json#L52-L68) `<module>`

---

<a id="i-einv-ewb-377"></a>

### I-EINV-EWB-377 · GSTR Action fields from request_type

`data-model` · trigger `called-by:DocType` · applies to GSTR Action · India-specific · confidence high

These GSTR Action fields are optional unless marked required. `request_type` has type Data. `token` has type Data and is hidden. `status` has type Data. `creation_time` has type Datetime.

**Evidence** [gstr_action.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_action/gstr_action.py#L8-L8) `<module>`; [gstr_action.json L17–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_action/gstr_action.json#L17-L40) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-378"></a>

### I-EINV-EWB-378 · GSTR Action fields from integration_request

`data-model` · trigger `called-by:DocType` · applies to GSTR Action · India-specific · confidence high

These GSTR Action fields are optional unless marked required. `integration_request` has type Link (Integration Request) and is read-only. `request_id` has type Data and is hidden.

**Evidence** [gstr_action.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_action/gstr_action.py#L8-L8) `<module>`; [gstr_action.json L41–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_action/gstr_action.json#L41-L54) `<module>`

---

<a id="i-einv-ewb-379"></a>

### I-EINV-EWB-379 · PAN identity

`data-model` · trigger `called-by:DocType` · applies to PAN · India-specific · confidence high

PAN is a standalone document without submission. Its name comes from `pan`. The schema sets `in_create`, which the framework uses for records that users do not add by hand.

**Evidence** [pan.py L39–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.py#L39-L39) `<module>`; [pan.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.json#L1-L8) `<module>`; [pan.json L36–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.json#L36-L75) `<module>`; [pan.json L39–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.json#L39-L39) `<module>`

---

<a id="i-einv-ewb-380"></a>

### I-EINV-EWB-380 · PAN access

`permission` · trigger `called-by:DocType` · applies to PAN · India-specific · confidence high

The PAN schema grants permissions by role. Users with the System Manager role receive the following rights — delete, export, read, report, share. Users with the Accounts Manager or Accounts User role receive the following rights — export, read, report, share.

**Evidence** [pan.py L39–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.py#L39-L39) `<module>`; [pan.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.json#L1-L8) `<module>`; [pan.json L36–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.json#L36-L75) `<module>`

---

<a id="i-einv-ewb-381"></a>

### I-EINV-EWB-381 · PAN fields from pan

`data-model` · trigger `called-by:DocType` · applies to PAN · India-specific · confidence high

These PAN fields are optional unless marked required. `pan` has type Data and is required, unique. `pan_status` has type Data. `last_updated_on` has type Datetime.

**Evidence** [pan.py L39–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.py#L39-L39) `<module>`; [pan.json L14–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.json#L14-L33) `<module>`

---

<a id="i-einv-ewb-382"></a>

### I-EINV-EWB-382 · Turnover Record identity

`data-model` · trigger `called-by:DocType` · applies to Turnover Record · India-specific · confidence high

Turnover Record is a standalone document without submission. The naming series supplies its name. The schema permits renaming. It tracks changes. It displays `period_state` as its title. The schema allows bulk editing.

**Evidence** [turnover_record.py L16–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L16-L16) `<module>`; [turnover_record.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.json#L1-L8) `<module>`; [turnover_record.json L100–148](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.json#L100-L148) `<module>`

---

<a id="i-einv-ewb-383"></a>

### I-EINV-EWB-383 · Turnover Record access

`permission` · trigger `called-by:DocType` · applies to Turnover Record · India-specific · confidence high

The Turnover Record schema grants permissions by role. Users with the Accounts User role receive the following rights — create, read, report, write. Users with the Accounts Manager role receive the following rights — create, delete, email, export, print, read, report, share, write. Users with the Auditor role receive the following rights — email, export, print, read, report.

**Evidence** [turnover_record.py L16–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L16-L16) `<module>`; [turnover_record.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.json#L1-L8) `<module>`; [turnover_record.json L100–148](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.json#L100-L148) `<module>`

---

<a id="i-einv-ewb-384"></a>

### I-EINV-EWB-384 · Turnover Record fields from from_date

`data-model` · trigger `called-by:DocType` · applies to Turnover Record · India-specific · confidence high

These Turnover Record fields are optional unless marked required. `from_date` has type Date and is required. `to_date` has type Date and is required. `amount` has type Currency and is required, nonnegative. `company` has type Link (Company) and is required.

**Refused when**

- Negative turnover is refused because the currency amount must be nonnegative.

**Evidence** [turnover_record.py L16–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L16-L16) `<module>`; [turnover_record.json L24–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.json#L24-L60) `<module>`

**Tests cited** `TestTurnoverRecord.test_record_validations`

---

<a id="i-einv-ewb-385"></a>

### I-EINV-EWB-385 · Turnover Record fields from `gstin`

`data-model` · trigger `called-by:DocType` · applies to Turnover Record · India-specific · confidence high

These Turnover Record fields are optional unless marked required. `gstin` has type Autocomplete and is indexed. `gst_state` has type Autocomplete and is required, indexed. `period_state` has type Data and is read-only, hidden, excluded from copying. `naming_series` has type Select and is required, excluded from copying, set only once, excluded from printing. Its choices are `TRN-.YY.-`.

**Evidence** [turnover_record.py L16–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L16-L16) `<module>`; [turnover_record.json L61–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.json#L61-L93) `<module>`

---

<a id="i-einv-ewb-386"></a>

### I-EINV-EWB-386 · e-Invoice Log identity

`data-model` · trigger `called-by:DocType` · applies to e-Invoice Log · India-specific · confidence high

e-Invoice Log is a standalone document without submission. Its name comes from `irn`. It displays `reference_name` as its title. Sales Invoice and Purchase Invoice link to the log through `irn`. The schema sets `in_create`, which the framework uses for records that users do not add by hand.

**Evidence** [e_invoice_log.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.py#L8-L8) `<module>`; [e_invoice_log.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.json#L1-L8) `<module>`; [e_invoice_log.json L142–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.json#L142-L180) `<module>`; [e_invoice_log.json L138–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.json#L138-L147) `<module>`; [e_invoice_log.json L137–137](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.json#L137-L137) `<module>`

---

<a id="i-einv-ewb-387"></a>

### I-EINV-EWB-387 · e-Invoice Log access

`permission` · trigger `called-by:DocType` · applies to e-Invoice Log · India-specific · confidence high

The e-Invoice Log schema grants permissions by role. Users with the Accounts Manager or Accounts User role receive the following rights — delete, email, export, print, read, report, share.

**Evidence** [e_invoice_log.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.py#L8-L8) `<module>`; [e_invoice_log.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.json#L1-L8) `<module>`; [e_invoice_log.json L142–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.json#L142-L180) `<module>`

---

<a id="i-einv-ewb-388"></a>

### I-EINV-EWB-388 · e-Invoice Log fields from `irn`

`data-model` · trigger `called-by:DocType` · applies to e-Invoice Log · India-specific · confidence high

These e-Invoice Log fields are optional unless marked required. `irn` has type Data and is unique, read-only. `signed_invoice` has type Code and is read-only, hidden. `invoice_data` has type Code and is read-only. `signed_qr_code` has type Code and is read-only, hidden.

**Evidence** [e_invoice_log.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.py#L8-L8) `<module>`; [e_invoice_log.json L28–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.json#L28-L62) `<module>`

---

<a id="i-einv-ewb-389"></a>

### I-EINV-EWB-389 · e-Invoice Log fields from cancellation_details_section

`data-model` · trigger `called-by:DocType` · applies to e-Invoice Log · India-specific · confidence high

These e-Invoice Log fields are optional unless marked required. `cancellation_details_section` has type Section Break. It is visible when `is_cancelled` is on. `is_cancelled` has type Check and is read-only. It defaults to `0`. `cancel_reason_code` has type Data and is read-only. `cancel_remark` has type Data and is read-only.

**Evidence** [e_invoice_log.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.py#L8-L8) `<module>`; [e_invoice_log.json L63–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.json#L63-L92) `<module>`

---

<a id="i-einv-ewb-390"></a>

### I-EINV-EWB-390 · e-Invoice Log fields from cancelled_on

`data-model` · trigger `called-by:DocType` · applies to e-Invoice Log · India-specific · confidence high

These e-Invoice Log fields are optional unless marked required. `cancelled_on` has type Datetime and is read-only. `acknowledgement_number` has type Data and is read-only. `acknowledged_on` has type Datetime and is read-only. `is_generated_in_sandbox_mode` has type Check. It defaults to `0`.

**Evidence** [e_invoice_log.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.py#L8-L8) `<module>`; [e_invoice_log.json L93–117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.json#L93-L117) `<module>`

---

<a id="i-einv-ewb-391"></a>

### I-EINV-EWB-391 · e-Invoice Log fields from reference_doctype

`data-model` · trigger `called-by:DocType` · applies to e-Invoice Log · India-specific · confidence high

These e-Invoice Log fields are optional unless marked required. `reference_doctype` has type Link (`DocType`) and is read-only. `reference_name` has type Dynamic Link (reference_doctype) and is read-only, indexed.

**Evidence** [e_invoice_log.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.py#L8-L8) `<module>`; [e_invoice_log.json L118–135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.json#L118-L135) `<module>`

---

<a id="i-einv-ewb-392"></a>

### I-EINV-EWB-392 · e-Waybill Log identity

`data-model` · trigger `called-by:DocType` · applies to e-Waybill Log · India-specific · confidence high

e-Waybill Log is a standalone document without submission. Its name comes from `e_waybill_number`. The schema permits renaming. It tracks changes. It displays `reference_name` as its title. Sales Invoice links to the log through `ewaybill`. The schema sets `in_create`, which the framework uses for records that users do not add by hand.

**Evidence** [e_waybill_log.py L12–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.py#L12-L12) `<module>`; [e_waybill_log.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L1-L8) `<module>`; [e_waybill_log.json L176–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L176-L237) `<module>`; [e_waybill_log.json L176–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L176-L181) `<module>`; [e_waybill_log.json L175–175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L175-L175) `<module>`

---

<a id="i-einv-ewb-393"></a>

### I-EINV-EWB-393 · e-Waybill Log access

`permission` · trigger `called-by:DocType` · applies to e-Waybill Log · India-specific · confidence high

The e-Waybill Log schema grants permissions by role. Users with the Accounts Manager or Accounts User role receive the following rights — delete, email, export, print, read, report, share. Users with the Stock Manager or Stock User role receive the following rights on their own records — delete, email, export, print, read, report, share.

**Evidence** [e_waybill_log.py L12–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.py#L12-L12) `<module>`; [e_waybill_log.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L1-L8) `<module>`; [e_waybill_log.json L176–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L176-L237) `<module>`

---

<a id="i-einv-ewb-394"></a>

### I-EINV-EWB-394 · e-Waybill Log fields from e_waybill_number

`data-model` · trigger `called-by:DocType` · applies to e-Waybill Log · India-specific · confidence high

These e-Waybill Log fields are optional unless marked required. `e_waybill_number` has type Data and is unique, read-only. `valid_upto` has type Datetime and is read-only. `section_break1` has type Section Break. It is visible when `is_cancelled` is set. `is_cancelled` has type Check and is read-only. It defaults to `0`.

**Evidence** [e_waybill_log.py L12–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.py#L12-L12) `<module>`; [e_waybill_log.json L34–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L34-L64) `<module>`

---

<a id="i-einv-ewb-395"></a>

### I-EINV-EWB-395 · e-Waybill Log fields from cancel_reason_code

`data-model` · trigger `called-by:DocType` · applies to e-Waybill Log · India-specific · confidence high

These e-Waybill Log fields are optional unless marked required. `cancel_reason_code` has type Data and is read-only. `cancel_remark` has type Data and is read-only. `data` has type Code (JSON) and is read-only. `is_latest_data` has type Check and is read-only. It defaults to `0`.

**Evidence** [e_waybill_log.py L12–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.py#L12-L12) `<module>`; [e_waybill_log.json L69–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L69-L98) `<module>`

---

<a id="i-einv-ewb-396"></a>

### I-EINV-EWB-396 · e-Waybill Log fields from reference_doctype

`data-model` · trigger `called-by:DocType` · applies to e-Waybill Log · India-specific · confidence high

These e-Waybill Log fields are optional unless marked required. `reference_doctype` has type Link (`DocType`) and is read-only. `reference_name` has type Dynamic Link (reference_doctype) and is read-only, indexed. `created_on` has type Datetime and is read-only. `cancelled_on` has type Datetime and is read-only.

**Evidence** [e_waybill_log.py L12–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.py#L12-L12) `<module>`; [e_waybill_log.json L99–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L99-L129) `<module>`

---

<a id="i-einv-ewb-397"></a>

### I-EINV-EWB-397 · e-Waybill Log fields from is_generated_in_sandbox_mode

`data-model` · trigger `called-by:DocType` · applies to e-Waybill Log · India-specific · confidence high

These e-Waybill Log fields are optional unless marked required. `is_generated_in_sandbox_mode` has type Check and is read-only. It defaults to `0`. `extension_details_section` has type Section Break and is read-only. It is visible when `extension_scheduled` is set. `extension_scheduled` has type Check and is read-only. It defaults to `0`. `extension_remark` has type Data and is read-only.

**Evidence** [e_waybill_log.py L12–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.py#L12-L12) `<module>`; [e_waybill_log.json L130–160](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L130-L160) `<module>`

---

<a id="i-einv-ewb-398"></a>

### I-EINV-EWB-398 · e-Waybill Log fields from extension_reason_code

`data-model` · trigger `called-by:DocType` · applies to e-Waybill Log · India-specific · confidence high

These e-Waybill Log fields are optional unless marked required. `extension_reason_code` has type Data and is read-only. `extension_data` has type JSON and is read-only, hidden.

**Evidence** [e_waybill_log.py L12–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.py#L12-L12) `<module>`; [e_waybill_log.json L161–173](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L161-L173) `<module>`

---

<a id="i-einv-ewb-399"></a>

### I-EINV-EWB-399 · Renew returns sessions

`automation` · trigger `scheduler:every ten minutes` · applies to GST Credential · India-specific · confidence high

With active API outside sandbox the timer operates from hour 8 inclusive until hour 20 exclusive unless `keep_gst_login_till_api_access_ends` permits all hours. It selects distinct Returns registrations with tokens expiring at or after now but strictly within 60 minutes. The refresh helper still requires a future expiry. Authorization failure resets the matching token. Exceptions are logged per registration and the job commits per registration outside tests.

**Conditions**

- With active API outside sandbox the timer operates from hour 8 inclusive until hour 20 exclusive unless `keep_gst_login_till_api_access_ends` permits all hours.
- It selects distinct Returns registrations with tokens expiring at or after now but strictly within 60 minutes.
- The refresh helper still requires a future expiry.
- Exceptions are logged per registration and the job commits per registration outside tests.
- API access requires `enable_api` and either `api_secret` or site `ic_api_secret`.

**Steps**

1. With active API outside sandbox the timer operates from hour 8 inclusive until hour 20 exclusive unless `keep_gst_login_till_api_access_ends` permits all hours.
2. It selects distinct Returns registrations with tokens expiring at or after now but strictly within 60 minutes.
3. The refresh helper still requires a future expiry.
4. Authorization failure resets the matching token.
5. Exceptions are logged per registration and the job commits per registration outside tests.

**Settings**

- GST Settings — With active API outside sandbox the timer operates from hour 8 inclusive until hour 20 exclusive unless `keep_gst_login_till_api_access_ends` permits all hours.

**Edge cases**

- With active API outside sandbox the timer operates from hour 8 inclusive until hour 20 exclusive unless `keep_gst_login_till_api_access_ends` permits all hours.
- It selects distinct Returns registrations with tokens expiring at or after now but strictly within 60 minutes.

**Evidence** [taxpayer_base.py L192–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L192-L210) `TaxpayerAuthenticate.refresh_auth_token`; [taxpayer_base.py L282–292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L282-L292) `TaxpayerAuthenticate.get_auth_token`; [taxpayer_base.py L294–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L294-L312) `TaxpayerAuthenticate.reset_auth_token`; [gstr_utils.py L26–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L26-L26) `<module>`; [gstr_utils.py L63–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L63-L97) `<module>`; [hooks.py L510–512](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L510-L512) `<module>`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`

**Tests cited** `TestReturnsLogin.test_login_stays_active_through_the_day`, `TestReturnsLogin.test_failed_renew_asks_for_otp`, `TestReturnsLogin.test_no_renew_when_returns_api_cannot_run`, `TestReturnsLogin.test_failed_renew_keeps_a_new_login`

---

<a id="i-einv-ewb-400"></a>

### I-EINV-EWB-400 · Short asset movement number

`naming` · trigger `on_update` · applies to Asset Movement · India-specific · confidence high

When `enable_e_waybill_from_asset_movement` changes to enabled, naming setup skips any existing property override for autoname or `naming_rule` and any departure from the standard expression and ACC-ASM series with four-digit year and five sequence digits. Otherwise it sets a system naming override using ASM, two-digit year and five sequence digits separated by hyphens and alerts the user. Existing names stay unchanged.

**Conditions**

- When `enable_e_waybill_from_asset_movement` changes to enabled, naming setup skips any existing property override for autoname or `naming_rule` and any departure from the standard expression and ACC-ASM series with four-digit year and five sequence digits.
- Otherwise it sets a system naming override using ASM, two-digit year and five sequence digits separated by hyphens and alerts the user.

**Settings**

- GST Settings — When `enable_e_waybill_from_asset_movement` changes to enabled, naming setup skips any existing property override for autoname or `naming_rule` and any departure from the standard expression and ACC-ASM series with four-digit year and five sequence digits.

**Edge cases**

- When `enable_e_waybill_from_asset_movement` changes to enabled, naming setup skips any existing property override for autoname or `naming_rule` and any departure from the standard expression and ACC-ASM series with four-digit year and five sequence digits.
- Otherwise it sets a system naming override using ASM, two-digit year and five sequence digits separated by hyphens and alerts the user.
- Existing names stay unchanged.

**Evidence** [gst_settings.py L264–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L264-L269) `GSTSettings.update_custom_fields`; [asset_movement.py L14–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L14-L22) `<module>`; [asset_movement.py L94–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L94-L123) `<module>`

---

<a id="i-einv-ewb-401"></a>

### I-EINV-EWB-401 · Delivery of operation results

`automation` · trigger `called-by:log_and_process_e_invoice_generation` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

For a pending request the notifier uses ordinary messages and adds an updated document only once after applying field read permissions, including document information. Outside the pending response it uses realtime messages and sends the loaded, permission-filtered form and information after commit to the session user. Bulk mode suppresses individual messages and direct realtime form pushes. The deferred document path still issues a document update notification.

**Conditions**

- For a pending request the notifier uses ordinary messages and adds an updated document only once after applying field read permissions, including document information.
- Outside the pending response it uses realtime messages and sends the loaded, permission-filtered form and information after commit to the session user.

**Steps**

1. For a pending request the notifier uses ordinary messages and adds an updated document only once after applying field read permissions, including document information.
2. Outside the pending response it uses realtime messages and sends the loaded, permission-filtered form and information after commit to the session user.
3. Bulk mode suppresses individual messages and direct realtime form pushes.
4. The deferred document path still issues a document update notification.

**Evidence** [e_invoice.py L418–420](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L418-L420) `log_and_process_e_invoice_generation`; [e_waybill.py L326–334](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L326-L334) `_generate_e_waybill`; [__init__.py L195–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L195-L233) `<module>`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `<module>`

---

<a id="i-einv-ewb-402"></a>

### I-EINV-EWB-402 · Browser generation checks

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The base browser check resets its warning list and requires `enable_e_waybill`, company registration, GST scope and a populated HSN outside prefix 99 with quantity unequal to zero. It retains applicability messages on request. Generation additionally checks the selected document number unless a waybill exists. The API control requires both `enable_api` and `enable_e_waybill`. The check reads asset rows for Asset Movement and item rows otherwise, defaulting to an empty list. Only numeric zero fails the quantity test, so missing quantities and text zero can qualify. The default number is the document name. Without a waybill the browser checks length and format even after an applicability failure and retains number errors even when other messages are suppressed.

**Conditions**

- The base browser check resets its warning list and requires `enable_e_waybill`, company registration, GST scope and a populated HSN outside prefix 99 with quantity unequal to zero.
- It retains applicability messages on request.
- Generation additionally checks the selected document number unless a waybill exists.
- The API control requires both `enable_api` and `enable_e_waybill`.
- Missing registration or excluded scope makes the transaction ineligible and identifies the reason on request.
- The browser skips number validation when a waybill already exists. Applicability warnings are opt-in.

**Settings**

- GST Settings — The base browser check resets its warning list and requires `enable_e_waybill`, company registration, GST scope and a populated HSN outside prefix 99 with quantity unequal to zero.
- GST Settings — The API control requires both `enable_api` and `enable_e_waybill`.

**Refused when**

- Missing registration or excluded scope makes the transaction ineligible and identifies the reason on request.
- No qualifying goods prompts a service-only warning when requested.
- More than 16 characters prevents generation and produces a length warning.
- The browser rejects a number that does not begin with an ASCII letter or digit or contains characters other than ASCII letters, digits, hyphens and slashes.

**Edge cases**

- The base browser check resets its warning list and requires `enable_e_waybill`, company registration, GST scope and a populated HSN outside prefix 99 with quantity unequal to zero.

**Evidence** [e_waybill.py L1397–1406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1397-L1406) `EWaybillData.validate_applicability`; [e_waybill_applicability.js L1–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L1-L94) `<module>`; [utils.js L748–758](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L748-L758) `<module>`; [utils.js L537–554](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L537-L554) `<module>`; [regex_constants.js L21–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/regex_constants.js#L21-L21) `<module>`

---

<a id="i-einv-ewb-403"></a>

### I-EINV-EWB-403 · Browser document switches

`validation` · trigger `client` · applies to Sales Invoice, Delivery Note, Purchase Invoice, Purchase Receipt, Subcontracting Receipt · India-specific · confidence high

Beyond base checks the browser requires `enable_e_waybill_from_dn` for delivery, `enable_e_waybill_from_pi` for purchase invoices, `enable_e_waybill_from_pr` for purchase receipts and `enable_e_waybill_for_sc` for subcontracting receipts, including for API access. Sales and delivery need customer address and purchases and subcontracting receipts need supplier address. Non-return purchase invoices prefer a populated `bill_no` over name. Purchase Receipt also fails when company and supplier registrations are equal.

**Conditions**

- Beyond base checks the browser requires `enable_e_waybill_from_dn` for delivery, `enable_e_waybill_from_pi` for purchase invoices, `enable_e_waybill_from_pr` for purchase receipts and `enable_e_waybill_for_sc` for subcontracting receipts, including for API access.
- A missing party address prevents generation and can display the missing field.

**Settings**

- GST Settings — Beyond base checks the browser requires `enable_e_waybill_from_dn` for delivery, `enable_e_waybill_from_pi` for purchase invoices, `enable_e_waybill_from_pr` for purchase receipts and `enable_e_waybill_for_sc` for subcontracting receipts, including for API access.

**Refused when**

- A missing party address prevents generation and can display the missing field.
- Equal company and supplier registrations also block Purchase Receipt with an optional warning.

**Porting notes**

- The per-document switches are browser checks; the server builder only tests `enable_e_waybill`, so a port must decide whether to enforce them on the server.

**Evidence** [e_waybill.py L1416–1422](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1416-L1422) `EWaybillData.validate_applicability`; [e_waybill_applicability.js L96–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L96-L201) `<module>`; [e_waybill_applicability.js L341–366](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L341-L366) `<module>`; [e_waybill.py L1390–1395](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1390-L1395) `EWaybillData.validate_settings`

---

<a id="i-einv-ewb-404"></a>

### I-EINV-EWB-404 · Stock movement browser checks

`validation` · trigger `client` · applies to Stock Entry · India-specific · confidence high

The form requires `enable_e_waybill`, `enable_e_waybill_for_sc` and purpose Material Transfer, Material Issue, Send to Subcontractor, Subcontracting Delivery or Return Raw Material to Customer. It checks for goods, requires bill-to registration on returns or bill-from otherwise and a bill-to address for generation. API access also needs the base API check. This override omits the base scope test. It uses the goods and generation number checks of [I-EINV-EWB-402](/kb/rules/i-einv-ewb-4/#i-einv-ewb-402). The API control checks the feature switches, the API switch and the permitted purpose. Applicability clears previous messages first. Equal registrations are permitted only for non-return Material Transfer or Material Issue. Opening status Yes always fails. The browser keeps the applicability and address warnings only on request.

**Conditions**

- The form requires `enable_e_waybill`, `enable_e_waybill_for_sc` and purpose Material Transfer, Material Issue, Send to Subcontractor, Subcontracting Delivery or Return Raw Material to Customer.
- It checks for goods, requires bill-to registration on returns or bill-from otherwise and a bill-to address for generation.
- An absent bill-to address prevents generation.
- Opening status must differ from Yes. Matching registrations require non-return Material Transfer or Material Issue.

**Settings**

- GST Settings — The form requires `enable_e_waybill`, `enable_e_waybill_for_sc` and purpose Material Transfer, Material Issue, Send to Subcontractor, Subcontracting Delivery or Return Raw Material to Customer.

**Refused when**

- Absent directional GSTIN identifies the missing registration on request.
- Equal billing registrations block returns and subcontracting purposes.
- Opening entries are ineligible and the browser explains the opening restriction.
- An absent bill-to address prevents generation.
- The server equality validator also rejects a matching party and company when no exception applies.

**Edge cases**

- It checks for goods, requires bill-to registration on returns or bill-from otherwise and a bill-to address for generation.

**Evidence** [e_waybill.py L1439–1440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1439-L1440) `EWaybillData.validate_applicability`; [e_waybill.py L1442–1454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1442-L1454) `EWaybillData.validate_same_gstin`; [e_waybill_applicability.js L202–276](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L202-L276) `<module>`; [utils.js L58–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L58-L72) `<module>`; [e_waybill_applicability.js L40–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L40-L94) `<module>`

---

<a id="i-einv-ewb-405"></a>

### I-EINV-EWB-405 · Asset movement browser checks

`validation` · trigger `client` · applies to Asset Movement · India-specific · confidence high

The form requires `enable_e_waybill` and `enable_e_waybill_from_asset_movement`, qualifying goods and a company registration. Receipt uses the bill-to registration and requires bill-from address for generation. Other purposes use the bill-from registration and require bill-to address. API access additionally needs the base API check. This override omits the base scope test. It uses the goods and generation number checks of [I-EINV-EWB-402](/kb/rules/i-einv-ewb-4/#i-einv-ewb-402). The API control checks the feature switches, the API switch. Disabled switches return before the applicability messages are cleared. Enabled checks reset the list and retain warnings on request. They impose neither an opening restriction nor a registration inequality test.

**Conditions**

- The form requires `enable_e_waybill` and `enable_e_waybill_from_asset_movement`, qualifying goods and a company registration.
- Receipt uses the bill-to registration and requires bill-from address for generation.
- Other purposes use the bill-from registration and require bill-to address.
- Missing directional GSTIN identifies the company-side address when warnings are requested.
- Missing opposite-side address prevents generation and can display that address requirement.

**Settings**

- GST Settings — The form requires `enable_e_waybill` and `enable_e_waybill_from_asset_movement`, qualifying goods and a company registration.

**Refused when**

- Missing directional GSTIN identifies the company-side address when warnings are requested.
- Missing opposite-side address prevents generation and can display that address requirement.

**Edge cases**

- When the switches are off the warning list is not initialised, so the number check that follows can fail if the document number is invalid.

**Evidence** [e_waybill.py L1416–1422](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1416-L1422) `EWaybillData.validate_applicability`; [e_waybill_applicability.js L278–339](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L278-L339) `<module>`; [e_waybill_applicability.js L40–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L40-L94) `<module>`; [e_waybill_applicability.js L65–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L65-L89) `<module>`

---

<a id="i-einv-ewb-406"></a>

### I-EINV-EWB-406 · Login diagnostics

`integration` · trigger `called-by:StandardEWaybillAPI._format_error_codes` · applies to e-Waybill API · India-specific · confidence high

The waybill client uses a static diagnostic table. Codes 100–104 flag invalid JSON, username, password and two client ID errors. Codes 105–110 flag invalid token, expired token, authentication failure with helpdesk advice, bad credentials, decryption failure and the client ID/secret pair. Codes 111–114 flag an unregistered GSTIN at the provider, a device belonging to another user, a missing OS header and an invalid OS value. Code 117 is disabled in Eway Bill 2 and 118 advises waiting five minutes. The formatter trims each code, uses the code itself for an unknown description and prefixes each entry with an HTML break. The client splits the nonempty code string at commas before formatting.

**Conditions**

- A standard waybill failure reaches formatting with error codes after provider and ignored-error checks.

**Evidence** [e_waybill.py L259–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L259-L267) `StandardEWaybillAPI._format_error_codes`; [e_waybill_errors.py L1–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill_errors.py#L1-L18) `<module>`; [e_waybill.py L233–244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L233-L244) `StandardEWaybillAPI.handle_error_response`; [e_waybill.py L251–257](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L251-L257) `StandardEWaybillAPI._extract_error_codes`

**Audit** round 1: inaccurate, then corrected

---

<a id="i-einv-ewb-407"></a>

### I-EINV-EWB-407 · Supply and identity diagnostics

`integration` · trigger `called-by:StandardEWaybillAPI._format_error_codes` · applies to e-Waybill API · India-specific · confidence high

Codes 201 through 207 concern supply, subtype, their compatibility, document type, document compatibility, invoice number and date respectively. Codes 208 through 215 identify sender then consignee registration, address, postal and state defects in that order. Codes 216 through 226 concern, in order, HSN, unit code, intrastate tax rate, interstate tax rate, transport mode, distance, transporter identifier, transaction document number, transaction date, vehicle number format, and both the transaction document number and the vehicle number being blank. Codes 227 through 236 indicate missing user GSTIN, user ID, sender name, sender place, recipient name, recipient place, items, total and local or interstate rates respectively. Codes 237 through 240 cover client credentials, token, action and issuance failure. The formatter trims codes, prefixes each code and description with an HTML break and echoes unknown codes as their own descriptions.

**Conditions**

- A standard waybill failure reaches formatting with error codes after provider and ignored-error checks.

**Evidence** [e_waybill.py L259–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L259-L267) `StandardEWaybillAPI._format_error_codes`; [e_waybill_errors.py L19–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill_errors.py#L19-L58) `<module>`; [e_waybill.py L233–244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L233-L244) `StandardEWaybillAPI.handle_error_response`

---

<a id="i-einv-ewb-408"></a>

### I-EINV-EWB-408 · Verification and tax diagnostics

`integration` · trigger `called-by:StandardEWaybillAPI._format_error_codes` · applies to e-Waybill API · India-specific · confidence high

Codes 242 through 250 flag officer state, inspection reference, actual vehicle, verification date, release date, verification time, release date, nonpositive actual value and release date respectively. Codes 251 through 256 mean unequal central and state rates or a defect in central, state, integrated, cess or fixed cess respectively. Code 278 indicates a carrier registration mismatch, 280 inactive status and 281 expiry before reassignment. Codes 282 and 283 convey four-digit HSN minimum below five crore and six digits from five crore respectively. The formatter trims codes, prefixes each code and description with an HTML break and echoes unknown codes as their own descriptions.

**Conditions**

- A standard waybill failure reaches formatting with error codes after provider and ignored-error checks.

**Evidence** [e_waybill.py L259–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L259-L267) `StandardEWaybillAPI._format_error_codes`; [e_waybill_errors.py L59–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill_errors.py#L59-L78) `<module>`; [e_waybill.py L233–244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L233-L244) `StandardEWaybillAPI.handle_error_response`

---

<a id="i-einv-ewb-409"></a>

### I-EINV-EWB-409 · Change and retrieval diagnostics

`integration` · trigger `called-by:StandardEWaybillAPI._format_error_codes` · applies to e-Waybill API · India-specific · confidence high

Codes 301 through 309 concern number, mode, missing vehicle, vehicle format, departure place, origin state, reason, remarks and vehicle change failure. Codes 311 through 313 cover late change, ownership or cancellation and failed vehicle verification. Codes 315 through 317 cover late, already verified or failed cancellation. Codes 320 through 322 describe destination state, place and consolidation. Lookup failures 325 through 331 concern general data, registration, classification, carrier, states, units and error codes. Codes 334, 336 and 337 concern user, carrier and classification retrieval, while 338 and 339 deny reassignment after Part B or without authority. The formatter trims codes, prefixes each code and description with an HTML break and echoes unknown codes as their own descriptions.

**Conditions**

- A standard waybill failure reaches formatting with error codes after provider and ignored-error checks.

**Evidence** [e_waybill.py L259–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L259-L267) `StandardEWaybillAPI._format_error_codes`; [e_waybill_errors.py L79–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill_errors.py#L79-L108) `<module>`; [e_waybill.py L233–244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L233-L244) `StandardEWaybillAPI.handle_error_response`

---

<a id="i-einv-ewb-410"></a>

### I-EINV-EWB-410 · Rejection and inspection diagnostics

`integration` · trigger `called-by:StandardEWaybillAPI._format_error_codes` · applies to e-Waybill API · India-specific · confidence high

Codes 341–348 explain why rejection fails, including the generator being barred from rejecting its own bill, unrelated caller, cancellation, invalid number, expiry, exceeding 72 hours from generation, validation failure and absent Part B. Codes 350–357 concern consolidation, state, RFID date, location, RFID number, vehicle format, bridge weight and bill retrieval. Codes 358–365 concern header versus payload GSTIN, user versus sender outward or recipient inward, vehicle type, transport document predating invoice, disabled intrastate movement and ordinary or consolidated verification. Code 366 permits retrieval of prior days only, 367–368 report officer login retrieval and transporter update failures, 369–370 require the header identity to match the carrier and differ from both parties, and 371–372 flag the supplier and consignee ship-to states respectively. The formatter trims each input code and prefixes each code-description pair with an HTML break, repeating unmapped codes as descriptions. The client splits the nonempty code string at commas before formatting.

**Conditions**

- A standard waybill failure reaches formatting with error codes after provider and ignored-error checks.

**Evidence** [e_waybill.py L259–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L259-L267) `StandardEWaybillAPI._format_error_codes`; [e_waybill_errors.py L109–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill_errors.py#L109-L139) `<module>`; [e_waybill.py L233–244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L233-L244) `StandardEWaybillAPI.handle_error_response`; [e_waybill.py L251–257](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L251-L257) `StandardEWaybillAPI._extract_error_codes`

**Audit** round 1: inaccurate, then corrected

---

<a id="i-einv-ewb-411"></a>

### I-EINV-EWB-411 · Cross-border and extension diagnostics

`integration` · trigger `called-by:StandardEWaybillAPI._format_error_codes` · applies to e-Waybill API · India-specific · confidence high

Codes 373 through 378 concern export destination state and postal code, import origin state and postal code, missing other description and interstate rates for SEZ. Codes 379 through 386 cover cancellation, inactivity, missing vehicle entry, the eight-hour window, extension failure, carrier authority, nonroad date and reason or remarks. Codes 387 through 392 cover missing consolidation, regeneration, missing or excessive remaining distance, an empty tripsheet and a cancelled tripsheet. Codes 393 through 396 indicate registration, missing nonroad document, numeric waybill and missing verification identifier defects. The formatter trims codes, prefixes each code and description with an HTML break and echoes unknown codes as their own descriptions.

**Conditions**

- A standard waybill failure reaches formatting with error codes after provider and ignored-error checks.

**Evidence** [e_waybill.py L259–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L259-L267) `StandardEWaybillAPI._format_error_codes`; [e_waybill_errors.py L140–163](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill_errors.py#L140-L163) `<module>`; [e_waybill.py L233–244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L233-L244) `StandardEWaybillAPI.handle_error_response`

---

<a id="i-einv-ewb-412"></a>

### I-EINV-EWB-412 · Multiple vehicle and search diagnostics

`integration` · trigger `called-by:StandardEWaybillAPI._format_error_codes` · applies to e-Waybill API · India-specific · confidence high

Codes 397 through 403 identify initiation failure, empty items, unit mismatch, excess quantity, detail insertion failure, nonpositive quantity and detail failure. Codes 405 through 413 cover absent active match, group number, old and new vehicle identifiers, old and new transport documents, missing initiation, conflicting Part B change and initial unit mismatch. Codes 415 through 425 concern officer data, date range, missing officer data, no results, search failure, a six-character search minimum, postal code, mobile number, vehicle lookup, PAN and inspection reference lookup. The formatter trims codes, prefixes each code and description with an HTML break and echoes unknown codes as their own descriptions.

**Conditions**

- A standard waybill failure reaches formatting with error codes after provider and ignored-error checks.

**Evidence** [e_waybill.py L259–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L259-L267) `StandardEWaybillAPI._format_error_codes`; [e_waybill_errors.py L164–190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill_errors.py#L164-L190) `<module>`; [e_waybill.py L233–244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L233-L244) `StandardEWaybillAPI.handle_error_response`

---

<a id="i-einv-ewb-413"></a>

### I-EINV-EWB-413 · Inspection and portal ownership diagnostics

`integration` · trigger `called-by:StandardEWaybillAPI._format_error_codes` · applies to e-Waybill API · India-specific · confidence high

Codes 426 through 435 cover missing release date or time, Part A save, release flag, Part B save, detention flag, existing Part A, malformed release, detention or availability flags and existing Part B. Codes 436 through 443 concern recipient and sender postal-state mismatches, latitude, longitude, inspection insertion, inspection type, detail insertion and invoice availability. Pairs 444 through 449 describe cross-portal cancellation, transport and Part B conflicts respectively, with the first code in each pair referring to the first NIC portal. Codes 450 and 451 require `URP` or SEZ on the export destination or import origin. Code 452 blocks consolidation of a bill from the second NIC portal. The formatter trims codes, prefixes each code and description with an HTML break and echoes unknown codes as their own descriptions.

**Conditions**

- A standard waybill failure reaches formatting with error codes after provider and ignored-error checks.

**Evidence** [e_waybill.py L259–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L259-L267) `StandardEWaybillAPI._format_error_codes`; [e_waybill_errors.py L191–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill_errors.py#L191-L217) `<module>`; [e_waybill.py L233–244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L233-L244) `StandardEWaybillAPI.handle_error_response`

---

<a id="i-einv-ewb-414"></a>

### I-EINV-EWB-414 · Duplicate and routing diagnostics

`integration` · trigger `called-by:StandardEWaybillAPI._format_error_codes` · applies to e-Waybill API · India-specific · confidence high

Codes 600 through 604 concern category, date syntax, file number, missing file number and an already issued document. Codes 607 through 610 cover missing dispatch, missing shipping, malformed shipping and malformed dispatch registrations. Codes 611 through 619 address document compatibility, transaction type, officer role, missing type, disallowed regular dispatch or shipping GSTIN, duplicate dispatch or shipping GSTIN and missing Part A carrier. Codes 620 through 624 address insufficient total, missing mode with vehicle or document, local integrated tax and interstate split tax. The formatter trims codes, prefixes each code and description with an HTML break and echoes unknown codes as their own descriptions.

**Conditions**

- A standard waybill failure reaches formatting with error codes after provider and ignored-error checks.

**Evidence** [e_waybill.py L259–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L259-L267) `StandardEWaybillAPI._format_error_codes`; [e_waybill_errors.py L218–240](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill_errors.py#L218-L240) `<module>`; [e_waybill.py L233–244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L233-L244) `StandardEWaybillAPI.handle_error_response`

---

<a id="i-einv-ewb-415"></a>

### I-EINV-EWB-415 · Amount and assignment diagnostics

`integration` · trigger `called-by:StandardEWaybillAPI._format_error_codes` · applies to e-Waybill API · India-specific · confidence high

Codes 627 through 633 mark negative total value, invoice total, integrated, central, state, cess and fixed cess respectively. Codes 634 through 638 concern oversize mode, carrier Part B conflict, Part B authority, extension conflict and missing mode. Codes 640 through 644 cover missing total invoice value, the bill-to or bill-from state required to be Other Country for outward or inward CKD/SKD/Lots supplies with an SEZ registration, and regular dispatch and destination state mismatches. Codes 645 through 652 address multiple-vehicle conflict or authority, `RFID` insertion, incompatible consolidation, carrier consolidation conflict or authority and two missing process dates. Codes 654 through 659 concern common enrolment restrictions on generation or transport, state jurisdiction, a four-day wait, rate limiting and required remarks. The formatter trims codes, prefixes each code and description with an HTML break and echoes unknown codes as their own descriptions.

**Conditions**

- A standard waybill failure reaches formatting with error codes after provider and ignored-error checks.

**Evidence** [e_waybill.py L259–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L259-L267) `StandardEWaybillAPI._format_error_codes`; [e_waybill_errors.py L241–271](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill_errors.py#L241-L271) `<module>`; [e_waybill.py L233–244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L233-L244) `StandardEWaybillAPI.handle_error_response`

---

<a id="i-einv-ewb-416"></a>

### I-EINV-EWB-416 · Officer workflow diagnostics

`integration` · trigger `called-by:StandardEWaybillAPI._format_error_codes` · applies to e-Waybill API · India-specific · confidence high

The formatter trims each code, shows code and description with a leading HTML break per entry and echoes unknown codes as descriptions. The client maps 670–673 to month, year, required user ID and officer dashboard errors. It maps 675 to EWB03 acknowledgement-date lookup, 676–677 to unavailable-bill lists by entry or closure date, 678–683 to unique number, EWB03 acknowledgement, closure reason, closure failure, nothing to close and watchlist retrieval. Code 685 reports a dashboard exception. The client splits the nonempty code string at commas before formatting.

**Conditions**

- A standard waybill failure reaches formatting with error codes after provider and ignored-error checks.

**Evidence** [e_waybill.py L259–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L259-L267) `StandardEWaybillAPI._format_error_codes`; [e_waybill_errors.py L272–285](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill_errors.py#L272-L285) `<module>`; [e_waybill.py L233–244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L233-L244) `StandardEWaybillAPI.handle_error_response`; [e_waybill.py L251–257](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L251-L257) `StandardEWaybillAPI._extract_error_codes`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-417"></a>

### I-EINV-EWB-417 · Movement restrictions returned by the portal

`integration` · trigger `called-by:StandardEWaybillAPI._format_error_codes` · applies to e-Waybill API · India-specific · confidence high

Codes 700 through 705 concern extension authority, direction, excessive distance, composition interstate movement, composition rates and transit type. Codes 706 through 714 cover three missing address lines, distance lookup, postal-state conflict, movement indicator, unnecessary transit type or address and composition invoice type. Codes 715 through 719 describe blocks for two months of unfiled returns on sender, recipient or carrier generation and user or carrier reassignment. Codes 720 through 722 concern mandatory IRN routing, a required distance when unavailable and a document dated after recipient deregistration. Code 724 requires goods. Codes 726 through 729 concern regular vehicle type on ships, missing ship transport identifiers, a 24-hour cancellation limit from Part B and missing ship document date. The formatter trims codes, prefixes each code and description with an HTML break and echoes unknown codes as their own descriptions.

**Conditions**

- A standard waybill failure reaches formatting with error codes after provider and ignored-error checks.

**Evidence** [e_waybill.py L259–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L259-L267) `StandardEWaybillAPI._format_error_codes`; [e_waybill_errors.py L286–313](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill_errors.py#L286-L313) `<module>`; [e_waybill.py L233–244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L233-L244) `StandardEWaybillAPI.handle_error_response`

---

<a id="i-einv-ewb-418"></a>

### I-EINV-EWB-418 · Gold and time-limit diagnostics

`integration` · trigger `called-by:StandardEWaybillAPI._format_error_codes` · applies to e-Waybill API · India-specific · confidence high

Codes 801 through 806 prohibit carrier identifier and name, transport number and date, vehicle number and type respectively on gold movements. Codes 807 through 812 concern required mode, interstate travel, mixed goods, reassignment, vehicle change and consolidation. Code 813 indicates simultaneous duplication. Codes 814 through 816 concern multiple vehicles and road mode for gold generation or extension. Codes 817 and 818 concern inactive multiple-vehicle movement and expired consolidation. Codes 819 through 821 report a document before the first day of July 2017, age beyond 180 days and extension beyond 360 days. Code 823 concerns the rail receipt identifier. These are returned diagnostics and do not create local eligibility checks. The formatter trims codes, prefixes each code and description with an HTML break and echoes unknown codes as their own descriptions.

**Conditions**

- A standard waybill failure reaches formatting with error codes after provider and ignored-error checks.

**Evidence** [e_waybill.py L259–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L259-L267) `StandardEWaybillAPI._format_error_codes`; [e_waybill_errors.py L314–336](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill_errors.py#L314-L336) `<module>`; [e_waybill.py L233–244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L233-L244) `StandardEWaybillAPI.handle_error_response`

---

<a id="i-einv-ewb-419"></a>

### I-EINV-EWB-419 · Manual transporter status check

`integration` · trigger `api:india_compliance.gst_india.doctype.gstin.gstin.GSTIN.update_transporter_id_status` · applies to GSTIN · India-specific · confidence high

The public document method supplies the record's GSTIN and document context and selects transporter status with the default non-strict policy. Imports skip refresh and no response leaves the document unchanged.

**Conditions**

- The public document method supplies the record's GSTIN and document context and selects transporter status with the default non-strict policy.
- Imports skip refresh and no response leaves the document unchanged.

**Edge cases**

- Imports skip refresh and no response leaves the document unchanged.

**Evidence** [gstin.py L42–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L42-L47) `GSTIN.update_transporter_id_status`; [gstin.py L76–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L76-L96) `create_or_update_gstin_status`

**Tests cited** `TestGSTIN.test_validate_gst_transporter_id`

---

<a id="i-einv-ewb-420"></a>

### I-EINV-EWB-420 · Persist the redacted API audit

`state` · trigger `called-by:BaseAPI._make_request` · applies to Integration Request, GSTR Action · India-specific · confidence high

The queue worker records URL, request identifier, headers, data, output, error and source document under the India Compliance API service. Falsy payload fields become blank, strings stay unchanged and other values use JSON indentation 4. A truthy error means Failed and otherwise Completed. The insert bypasses permissions and link validation. When `update_gstr_action` is set by taxpayer POST or PUT, the worker links GSTR Action by `request_id`.

**Conditions**

- A truthy error means Failed and otherwise Completed.
- When `update_gstr_action` is set by taxpayer POST or PUT, the worker links GSTR Action by `request_id`.

**Steps**

1. The queue worker records URL, request identifier, headers, data, output, error and source document under the India Compliance API service.
2. Falsy payload fields become blank, strings stay unchanged and other values use JSON indentation 4.
3. A truthy error means Failed and otherwise Completed.
4. The insert bypasses permissions and link validation.
5. When `update_gstr_action` is set by taxpayer POST or PUT, the worker links GSTR Action by `request_id`.

**Edge cases**

- Falsy payload fields become blank, strings stay unchanged and other values use JSON indentation 4.
- A truthy error means Failed and otherwise Completed.

**Porting notes**

- The update has no explicit guard against an empty request identifier.

**Evidence** [base.py L239–250](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L239-L250) `BaseAPI._make_request`; [taxpayer_base.py L397–399](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L397-L399) `TaxpayerBaseAPI.post`; [taxpayer_base.py L401–403](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L401-L403) `TaxpayerBaseAPI.put`; [api.py L4–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/api.py#L4-L54) `<module>`

**Tests cited** `TestEInvoice.test_generate_e_invoice_with_goods_item`

---

<a id="i-einv-ewb-421"></a>

### I-EINV-EWB-421 · Publish stale filing data

`state` · trigger `called-by:restrict_gstr_1_transaction_for` · applies to GST Return Log · India-specific · confidence high

When a filing change is permitted, the updater clears `is_latest_data` for the `GSTR1` log named by posting month and year and company registration. It publishes `is_not_latest_gstr1_data` with registration and period filters. When restriction is active and the comment condition is met, the comment includes document type, document link, action and current user. For a comment it loads the log or creates it from type, period and GSTIN. Resolving its company requires Company read permission and prefers a direct GSTIN match to the first linked address match, limited to one without explicit ordering.

**Conditions**

- When a filing change is permitted, the updater clears `is_latest_data` for the `GSTR1` log named by posting month and year and company registration.
- It publishes `is_not_latest_gstr1_data` with registration and period filters.
- When restriction is active and the comment condition is met, the comment includes document type, document link, action and current user.

**Steps**

1. When a filing change is permitted, the updater clears `is_latest_data` for the `GSTR1` log named by posting month and year and company registration.
2. It publishes `is_not_latest_gstr1_data` with registration and period filters.
3. When restriction is active and the comment condition is met, the comment includes document type, document link, action and current user.

**Refused when**

- Missing Company read permission blocks company resolution for a new log.

**Evidence** [gst_settings.py L650–674](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L650-L674) `restrict_gstr_1_transaction_for`; [gst_return_log.py L298–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L298-L318) `<module>`; [gst_return_log.py L383–397](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L383-L397) `<module>`; [__init__.py L274–296](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L274-L296) `<module>`

---

<a id="i-einv-ewb-423"></a>

### I-EINV-EWB-423 · Movement subtype numbering

`defaulting` · trigger `called-by:update_transaction` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

For Delivery Note, Stock Entry, Subcontracting Receipt and Asset Movement the input subtype supplies its numeric code. Values 1 through 6 represent supply, import, export, job work, own use and job work returns in order. Values 7 through 12 represent sales return, other, SKD/CKD, line sales, unknown recipient and exhibitions or fairs. Only Subcontracting Receipt among these skips the supplied description.

**Conditions**

- For Delivery Note, Stock Entry, Subcontracting Receipt and Asset Movement the input subtype supplies its numeric code.
- Only Subcontracting Receipt among these skips the supplied description.

**Steps**

1. For Delivery Note, Stock Entry, Subcontracting Receipt and Asset Movement the input subtype supplies its numeric code.
2. Values 1 through 6 represent supply, import, export, job work, own use and job work returns in order.
3. Values 7 through 12 represent sales return, other, SKD/CKD, line sales, unknown recipient and exhibitions or fairs.
4. Only Subcontracting Receipt among these skips the supplied description.

**Edge cases**

- Values 1 through 6 represent supply, import, export, job work, own use and job work returns in order.
- Only Subcontracting Receipt among these skips the supplied description.

**Evidence** [e_waybill.py L1173–1176](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1173-L1176) `update_transaction`; [e_waybill.py L98–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L98-L111) `<module>`

---

<a id="i-einv-ewb-424"></a>

### I-EINV-EWB-424 · Public classification suggestions

`integration` · trigger `api:india_compliance.gst_india.utils.get_hsn_code_list` · applies to GST HSN Code · India-specific · confidence high

The public list reader orders classifications by name and applies an integer limit defaulting to 20. It returns name as both label and value plus description. A supplied search matches a name prefix or any description substring. Only enabled validation with a nonempty allowed length set limits names to lengths 4, 6 or 8 at least `min_hsn_digits`. An empty allowed set skips length filtering here.

**Conditions**

- Only enabled validation with a nonempty allowed length set limits names to lengths 4, 6 or 8 at least `min_hsn_digits`.
- An empty allowed set skips length filtering here.

**Steps**

1. The public list reader orders classifications by name and applies an integer limit defaulting to 20.
2. It returns name as both label and value plus description.
3. A supplied search matches a name prefix or any description substring.
4. Only enabled validation with a nonempty allowed length set limits names to lengths 4, 6 or 8 at least `min_hsn_digits`.
5. An empty allowed set skips length filtering here.

**Settings**

- GST Settings — Only enabled validation with a nonempty allowed length set limits names to lengths 4, 6 or 8 at least `min_hsn_digits`.

**Edge cases**

- It returns name as both label and value plus description.
- An empty allowed set skips length filtering here.

**Evidence** [gst_hsn_code.py L115–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.py#L115-L119) `validate_hsn_code`; [__init__.py L632–665](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L632-L665) `<module>`; [__init__.py L1529–1529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1529-L1529) `<module>`

**Tests cited** `TestGSTHSNCode.test_get_hsn_code_list_by_description`, `TestGSTHSNCode.test_get_hsn_code_list_excludes_invalid_lengths`, `TestGSTHSNCode.test_get_hsn_code_list_respects_min_hsn_digits`

---

<a id="i-einv-ewb-425"></a>

### I-EINV-EWB-425 · Item grouping warning

`automation` · trigger `on_update_after_submit` · applies to Sales Invoice · India-specific · confidence high

Before the invoice status hook, a sales update that changes `group_same_items` while GST validation applies warns in orange when either IRN or waybill exists. The warning concerns a possible mismatch between printed lines and registered lines. It neither blocks saving nor schedules regeneration.

**Conditions**

- Before the invoice status hook, a sales update that changes `group_same_items` while GST validation applies warns in orange when either IRN or waybill exists.

**Steps**

1. Before the invoice status hook, a sales update that changes `group_same_items` while GST validation applies warns in orange when either IRN or waybill exists.
2. The warning concerns a possible mismatch between printed lines and registered lines.
3. It neither blocks saving nor schedules regeneration.

**Evidence** [e_invoice.py L671–684](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L671-L684) `set_e_invoice_status_after_submit`; [hooks.py L276–279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L276-L279) `<module>`; [sales_invoice.py L198–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L198-L210) `<module>`

**Tests cited** `TestEInvoice.test_invoice_update_after_submit`, `TestEWaybill.test_invoice_update_after_submit`

---

<a id="i-einv-ewb-426"></a>

### I-EINV-EWB-426 · Validate submitted address edits and reassess invoice status

`validation` · trigger `before_update_after_submit` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Before updating a submitted invoice subject to GST checks, copy the changed customer or supplier address GSTIN into the billing or supplier GSTIN respectively and its category into existing targets, defaulting to blank and Unregistered. If the scope flag exists compare scope even without an address edit, then stop if neither address nor supply place changed. Block changes with a linked waybill or IRN. Sales Invoice also invokes [I-EINV-EWB-117](/kb/rules/i-einv-ewb-1/#i-einv-ewb-117) for update, restricting dates through filing unless disabled or exempt and running freshness handling on allowed changes. Validate supply place, overseas eligibility, sales OIDAR restrictions, configured GSTIN status, category and accounts under [I-EINV-EWB-439](/kb/rules/i-einv-ewb-4/#i-einv-ewb-439) through [I-EINV-EWB-443](/kb/rules/i-einv-ewb-4/#i-einv-ewb-443). Separately after update, skip ignored GST checks, existing IRNs, cancelled invoice statuses or no relevant change, otherwise reassess and persist status, retaining Failed or Auto-Retry if reassessed as Pending.

**Conditions**

- The initial hook requires submitted status and applicable GST validation.
- Address and supply changes count only on existing fields. Scope comparison requires the scope flag.
- Sales Invoice alone checks the filing cutoff for this address edit.
- Reassessment requires a changed address or supply place, no IRN, applicable checks and neither Cancelled nor Manually Cancelled status.
- The later status write runs on the separate `on_update_after_submit` hook in [I-EINV-EWB-203](/kb/rules/i-einv-ewb-2/#i-einv-ewb-203).

**Steps**

1. Before updating a submitted invoice subject to GST checks, copy the changed customer or supplier address GSTIN into the billing or supplier GSTIN respectively and its category into existing targets, defaulting to blank and Unregistered.
2. If the scope flag exists compare scope even without an address edit, then stop if neither address nor supply place changed.
3. Block changes with a linked waybill or IRN.
4. Sales Invoice also invokes [I-EINV-EWB-117](/kb/rules/i-einv-ewb-1/#i-einv-ewb-117) for update, restricting dates through filing unless disabled or exempt and running freshness handling on allowed changes.
5. Validate supply place, overseas eligibility, sales OIDAR restrictions, configured GSTIN status, category and accounts under [I-EINV-EWB-439](/kb/rules/i-einv-ewb-4/#i-einv-ewb-439) through [I-EINV-EWB-443](/kb/rules/i-einv-ewb-4/#i-einv-ewb-443).
6. Separately after update, skip ignored GST checks, existing IRNs, cancelled invoice statuses or no relevant change, otherwise reassess and persist status, retaining Failed or Auto-Retry if reassessed as Pending.

**Settings**

- With `restrict_changes_after_gstr_1` enabled, Administrator and users holding `role_allowed_to_modify` bypass the cutoff. A populated registration invokes status validation only with `validate_gstin_status` enabled.

**Refused when**

- Moving into or out of GST scope requires cancellation and amendment.
- With an IRN or waybill already present the user must cancel it before changing party address or supply place.
- Protected sales changes through the filing cutoff report the date and refuse update.
- Invalid supply, category, registration or tax accounts can prevent the update under [I-EINV-EWB-440](/kb/rules/i-einv-ewb-4/#i-einv-ewb-440) through [I-EINV-EWB-443](/kb/rules/i-einv-ewb-4/#i-einv-ewb-443).

**Evidence** [e_invoice.py L671–684](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L671-L684) `set_e_invoice_status_after_submit`; [hooks.py L228–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L228-L231) `<module>`; [hooks.py L271–275](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L271-L275) `<module>`; [purchase_invoice.py L104–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L104-L105) `<module>`; [transaction.py L2129–2132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2129-L2132) `<module>`; [transaction.py L2160–2194](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2160-L2194) `<module>`; [transaction.py L2211–2225](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2211-L2225) `<module>`; [e_invoice.py L686–690](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L686-L690) `set_e_invoice_status_after_submit`; [transaction.py L2195–2208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2195-L2208) `<module>`; [transaction.py L679–686](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L679-L686) `<module>`; [transaction.py L1690–1695](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1690-L1695) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `<module>`; [transaction.py L2032–2034](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2032-L2034) `<module>`; [__init__.py L88–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L88-L93) `<module>`; [gst_settings.py L640–674](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L640-L674) `restrict_gstr_1_transaction_for`; [hooks.py L237–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L237-L237) `<module>`; [hooks.py L276–279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L276-L279) `<module>`

**Tests cited** `TestEInvoice.test_invoice_update_after_submit`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-427"></a>

### I-EINV-EWB-427 · Ordinary transport edit restrictions

`validation` · trigger `before_update_after_submit` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

After submission, the guard `validate_transporter_fields_after_submit` checks Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement and Subcontracting Receipt documents that are subject to GST validation. It acts only when one of the transporter, GST transporter ID, receipt number or date, vehicle number, distance, transport mode or vehicle type fields has changed. If a waybill is linked, the ordinary edit is refused and the user is directed to the portal-aware actions ([I-EINV-EWB-274](/kb/rules/i-einv-ewb-3/#i-einv-ewb-274) and [I-EINV-EWB-276](/kb/rules/i-einv-ewb-3/#i-einv-ewb-276)). Without a waybill, a populated GST transporter ID is trimmed and upper-cased, must then have 15 characters, and is stored without a check-digit test; an empty ID is left alone.

**Conditions**

- The document is submitted (status one) and not exempt from GST validation.
- Its type is one of the seven waybill types.
- At least one of the eight transport fields changed.

**Steps**

1. Return for a draft or cancelled document, an exempt document, an unsupported type or no transport change.
2. Refuse if a waybill exists.
3. Otherwise validate and normalise the GST transporter ID.

**Refused when**

- With a linked waybill, ordinary transport changes are refused.
- A populated GST transporter ID whose normalised length is not 15 is refused, including an ID made only of spaces.

**Edge cases**

- Skipping the check digit allows a transporter enrolment number that would fail it.

**Evidence** [transaction.py L2135–2157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2135-L2157) `<module>`; [__init__.py L43–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L43-L52) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `<module>`; [transaction.py L2032–2034](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2032-L2034) `<module>`; [__init__.py L88–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L88-L93) `<module>`; [transaction.py L1698–1704](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1698-L1704) `<module>`; [__init__.py L379–414](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L379-L414) `<module>`; [hooks.py L169–175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L169-L175) `<module>`; [hooks.py L189–195](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L189-L195) `<module>`; [hooks.py L228–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L228-L231) `<module>`; [hooks.py L258–261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L258-L261) `<module>`; [hooks.py L271–275](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L271-L275) `<module>`; [hooks.py L293–300](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L293-L300) `<module>`; [hooks.py L308–317](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L308-L317) `<module>`; [e_waybill.py L443–446](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L443-L446) `update_vehicle_info`; [e_waybill.py L568–571](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L568-L571) `update_transporter`

**Tests cited** `TestEWaybill.test_update_vehicle_info`, `TestEWaybill.test_update_transporter`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-428"></a>

### I-EINV-EWB-428 · Late shipping details

`validation` · trigger `before_update_after_submit` · applies to Sales Invoice · India-specific · confidence high

On an update after submission of a Sales Invoice that is subject to GST validation, a change to `port_code`, `shipping_bill_number` or `shipping_bill_date` runs the filed-period check for the update action. The update is refused when `restrict_changes_after_gstr_1` is on, a GSTR-1 filing date exists for the company GSTIN, the posting date is on or before it, and the user neither has the role in `role_allowed_to_modify` nor is Administrator. When the update is allowed, the GSTR-1 data for the posting date is marked as not the latest. With the restriction on, a comment is also added to the GST return log when the posting date is on or before the filed date; because a missing filed date is read as the current date, this also happens when no filing is recorded and the posting date is not in the future. An IRN alone does not block this edit.

**Conditions**

- If GST checks apply, changing `port_code`, `shipping_bill_number` or `shipping_bill_date` invokes the filed-period validator with the update action.

**Settings**

- GST Settings `restrict_changes_after_gstr_1` switches the refusal on; `role_allowed_to_modify` names the exempt role.

**Refused when**

- A protected filed period refuses the update and reports the filing cut-off date.

**Edge cases**

- Unchanged shipping details bypass the check.

**Evidence** [hooks.py L271–275](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L271-L275) `<module>`; [sales_invoice.py L188–195](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L188-L195) `<module>`; [transaction.py L679–686](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L679-L686) `<module>`; [gst_settings.py L640–674](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L640-L674) `restrict_gstr_1_transaction_for`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `<module>`; [transaction.py L2032–2034](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2032-L2034) `<module>`; [__init__.py L88–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L88-L93) `<module>`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

**Tests cited** `TestEInvoice.test_invoice_update_after_submit`

---

<a id="i-einv-ewb-431"></a>

### I-EINV-EWB-431 · Turnover currency precision

`calculation` · trigger `called-by:upsert_turnover_record` · applies to Turnover Record · India-specific · confidence high

The turnover writer prefers explicit field precision. The declared currency field has none, so a configured currency precision including zero wins. Otherwise use the number format precision, substituting a cached currency format only when enabled and available. No document currency is passed. The system rounding method follows [I-EINV-EWB-219](/kb/rules/i-einv-ewb-2/#i-einv-ewb-219) and [I-EINV-EWB-220](/kb/rules/i-einv-ewb-2/#i-einv-ewb-220), operating directly on the signed input here, so a legacy half tie at nonzero precision goes toward positive infinity. The default format comes from the current language, then system defaults, then a two-place fallback. The format table assigns zero to thousands-only formats, three to the three-decimal format, eight to the eight-decimal format and two to all its other formats.

**Conditions**

- Otherwise use the number format precision, substituting a cached currency format only when enabled and available.

**Steps**

1. The turnover writer prefers explicit field precision.
2. The declared currency field has none, so a configured currency precision including zero wins.
3. Otherwise use the number format precision, substituting a cached currency format only when enabled and available.
4. No document currency is passed.
5. The system rounding method follows [I-EINV-EWB-219](/kb/rules/i-einv-ewb-2/#i-einv-ewb-219) and [I-EINV-EWB-220](/kb/rules/i-einv-ewb-2/#i-einv-ewb-220), operating directly on the signed input here, so a legacy half tie at nonzero precision goes toward positive infinity.
6. The default format comes from the current language, then system defaults, then a two-place fallback.
7. The format table assigns zero to thousands-only formats, three to the three-decimal format, eight to the eight-decimal format and two to all its other formats.

**Settings**

- System settings choose currency precision, currency number formatting and rounding. Unset rounding uses legacy banker rounding.

**Refused when**

- An unknown rounding method raises a method error.
- An unlisted number format fails the direct format lookup.

**Formula**

Precision is the explicit field value, configured currency precision or format precision in that order.

**Evidence** [turnover_record.py L84–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L84-L85) `upsert_turnover_record`; [turnover_record.json L37–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.json#L37-L43) `<module>`; [meta.py L888–896](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L888-L896) `<module>`; [meta.py L940–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L967) `<module>`; [data.py L1410–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1410-L1413) `<module>`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `<module>`; [data.py L1242–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1279) `<module>`; [data.py L1282–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1337) `<module>`; [locale.py L5–12](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/locale.py#L5-L12) `<module>`; [locale.py L42–52](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/locale.py#L42-L52) `<module>`; [number_format.py L3–33](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/number_format.py#L3-L33) `<module>`

**Tests cited** `TestTurnoverRecord.test_upsert_updates_the_overlapping_record`

---

<a id="i-einv-ewb-432"></a>

### I-EINV-EWB-432 · Synchronize outward filing evidence

`state` · trigger `called-by:process_gstr_1_returns_info` · applies to GST Return Log, GSTIN · India-specific · confidence high

The history worker keeps the last GSTR1 entry per period and registration, preloads matching log names and acknowledgement numbers, and parses filing dates as day-month-year. It inserts a missing log with company, GSTIN, period, type, status, acknowledgement and date. It writes type, status, acknowledgement and date on an existing log only if the acknowledgement changed. Even unchanged entries count when advancing the GSTIN cutoff under [I-EINV-EWB-120](/kb/rules/i-einv-ewb-1/#i-einv-ewb-120) to the greatest Filed period ranked by year then month. Keys join return type, period and registration with hyphens. The preload takes all such names without list permission filtering or a page limit. Result order is immaterial to the name lookup. Inserts use normal document permissions.

**Conditions**

- An outward return entry exists in the queued history. Only Filed entries contribute to the cutoff.

**Steps**

1. The history worker keeps the last GSTR1 entry per period and registration, preloads matching log names and acknowledgement numbers, and parses filing dates as day-month-year.
2. It inserts a missing log with company, GSTIN, period, type, status, acknowledgement and date.
3. It writes type, status, acknowledgement and date on an existing log only if the acknowledgement changed.
4. Even unchanged entries count when advancing the GSTIN cutoff under [I-EINV-EWB-120](/kb/rules/i-einv-ewb-1/#i-einv-ewb-120) to the greatest Filed period ranked by year then month.
5. Keys join return type, period and registration with hyphens.
6. The preload takes all such names without list permission filtering or a page limit.
7. Result order is immaterial to the name lookup.
8. Inserts use normal document permissions.

**Refused when**

- An invalid filing date interrupts processing at date conversion.

**Evidence** [gstin_info.py L382–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L382-L391) `update_gstr_returns_info`; [gst_return_log.py L218–270](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L218-L270) `<module>`; [__init__.py L1491–1493](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1491-L1493) `<module>`; [gstin.py L57–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L57-L73) `update_gstr_1_filed_upto`; [__init__.py L1402–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1402-L1429) `<module>`; [qb_query.py L26–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L47) `<module>`; [qb_query.py L156–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L156-L181) `<module>`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `<module>`; [query.py L342–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L342-L345) `<module>`; [query.py L358–371](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L358-L371) `<module>`

---

<a id="i-einv-ewb-433"></a>

### I-EINV-EWB-433 · Synchronize filed summary returns

`state` · trigger `called-by:process_gstr_3b_returns_info` · applies to GST Return Log, GSTIN · India-specific · confidence high

After processing outward filings the history worker selects only Filed GSTR3B entries. For each, it loads the log by type, period and GSTIN or constructs a new one. It writes period, company, registration, return type, Filed status, acknowledgement and day-month-year filing date and saves ignoring permissions even on a repeated acknowledgement. Lookup names join return type, period and registration with hyphens. Entries are processed in source order.

**Conditions**

- After processing outward filings the history worker selects only Filed GSTR3B entries.
- For each, it loads the log by type, period and GSTIN or constructs a new one.

**Steps**

1. After processing outward filings the history worker selects only Filed GSTR3B entries.
2. For each, it loads the log by type, period and GSTIN or constructs a new one.
3. It writes period, company, registration, return type, Filed status, acknowledgement and day-month-year filing date and saves ignoring permissions even on a repeated acknowledgement.
4. Lookup names join return type, period and registration with hyphens.
5. Entries are processed in source order.

**Refused when**

- An invalid filing date interrupts processing at date conversion.

**Evidence** [gstin_info.py L382–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L382-L391) `update_gstr_returns_info`; [gst_return_log.py L218–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L218-L220) `<module>`; [gst_return_log.py L273–295](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L273-L295) `<module>`

---

<a id="i-einv-ewb-438"></a>

### I-EINV-EWB-438 · Invoice classification check on save

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

For eligible invoices the validator visits item rows even when the general HSN switch would skip its own check. It replaces missing classifications with empty strings and removes literal spaces in place. It collects row indices for missing codes and for lengths other than 4, 6 and 8. Submission appends the missing indices to the invalid group and raises a single error if nonempty. Otherwise it issues separate non-throwing notices for missing and wrong-length groups in that order.

**Conditions**

- Invoice eligibility passed and the party address check did not raise.
- The submit branch requires document status one.

**Steps**

1. For eligible invoices the validator visits item rows even when the general HSN switch would skip its own check.
2. It replaces missing classifications with empty strings and removes literal spaces in place.
3. It collects row indices for missing codes and for lengths other than 4, 6 and 8.
4. Submission appends the missing indices to the invalid group and raises a single error if nonempty.
5. Otherwise it issues separate non-throwing notices for missing and wrong-length groups in that order.

**Refused when**

- Submission reports all deficient rows and allowed HSN lengths.

**Evidence** [e_invoice.py L637–660](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L637-L660) `validate_fields_and_set_status_for_e_invoice`; [transaction.py L689–695](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L689-L695) `<module>`; [transaction.py L703–752](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L703-L752) `<module>`; [__init__.py L1528–1534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1528-L1534) `<module>`; [__init__.py L1529–1529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1529-L1529) `<module>`

---

<a id="i-einv-ewb-439"></a>

### I-EINV-EWB-439 · Recompute invoice scope for submitted edits

`validation` · trigger `before_update_after_submit` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Opening entries skip the edit hook. A company GSTIN is sufficient for the company check. Without it, require cached country India and a category other than Unregistered. On invoices a populated company GSTIN equal to the billing GSTIN on sales or supplier GSTIN on purchases takes scope out first. Otherwise an invoice referring to an original inherits exclusion only for the original user-marked reason. Without that link, a stale automatic reason or unset exclusion yields in-scope, otherwise retain user exclusion.

**Conditions**

- A company GSTIN is sufficient for the company check.
- Without it, require cached country India and a category other than Unregistered.
- Otherwise an invoice referring to an original inherits exclusion only for the original user-marked reason.
- Without that link, a stale automatic reason or unset exclusion yields in-scope, otherwise retain user exclusion.
- A submitted invoice reaches the applicable address or supply-place edit checks in [I-EINV-EWB-426](/kb/rules/i-einv-ewb-4/#i-einv-ewb-426).

**Steps**

1. Opening entries skip the edit hook.
2. A company GSTIN is sufficient for the company check.
3. Without it, require cached country India and a category other than Unregistered.
4. On invoices a populated company GSTIN equal to the billing GSTIN on sales or supplier GSTIN on purchases takes scope out first.
5. Otherwise an invoice referring to an original inherits exclusion only for the original user-marked reason.
6. Without that link, a stale automatic reason or unset exclusion yields in-scope, otherwise retain user exclusion.

**Refused when**

- If the existing scope flag differs from the recomputed result, cancellation and amendment are required.

**Evidence** [e_invoice.py L671–684](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L671-L684) `set_e_invoice_status_after_submit`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `<module>`; [transaction.py L2032–2034](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2032-L2034) `<module>`; [transaction.py L2056–2077](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2056-L2077) `<module>`; [transaction.py L975–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L975-L1017) `<module>`; [transaction.py L2160–2178](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2160-L2178) `<module>`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`; [__init__.py L1488–1489](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1488-L1489) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`

---

<a id="i-einv-ewb-440"></a>

### I-EINV-EWB-440 · Supply checks on submitted invoice edits

`validation` · trigger `before_update_after_submit` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

After the edit gate, require a listed state code and name joined by a hyphen. Sales with 96-Other Countries require Overseas. An Overseas sale with a domestic supply place requires an Indian shipping address. SEZ, Overseas purchases and Overseas sales with foreign supply require overseas transactions enabled. Sales also reject a billing identifier matching the OIDAR pattern in [I-EINV-EWB-441](/kb/rules/i-einv-ewb-4/#i-einv-ewb-441). With a populated party registration and status checks enabled apply [I-EINV-EWB-122](/kb/rules/i-einv-ewb-2/#i-einv-ewb-122) before category and account checks.

**Conditions**

- After the edit gate, require a listed state code and name joined by a hyphen.
- Sales with 96-Other Countries require Overseas.
- An Overseas sale with a domestic supply place requires an Indian shipping address.
- SEZ, Overseas purchases and Overseas sales with foreign supply require overseas transactions enabled.
- With a populated party registration and status checks enabled apply [I-EINV-EWB-122](/kb/rules/i-einv-ewb-2/#i-einv-ewb-122) before category and account checks.
- A submitted invoice reaches the applicable address or supply-place edit checks in [I-EINV-EWB-426](/kb/rules/i-einv-ewb-4/#i-einv-ewb-426).

**Steps**

1. After the edit gate, require a listed state code and name joined by a hyphen.
2. Sales with 96-Other Countries require Overseas.
3. An Overseas sale with a domestic supply place requires an Indian shipping address.
4. SEZ, Overseas purchases and Overseas sales with foreign supply require overseas transactions enabled.
5. Sales also reject a billing identifier matching the OIDAR pattern in [I-EINV-EWB-441](/kb/rules/i-einv-ewb-4/#i-einv-ewb-441).
6. With a populated party registration and status checks enabled apply [I-EINV-EWB-122](/kb/rules/i-einv-ewb-2/#i-einv-ewb-122) before category and account checks.

**Settings**

- GST Settings `enable_overseas_transactions` permits overseas treatment and `validate_gstin_status` enables the status check.

**Refused when**

- An unlisted place requires a valid selection.
- Foreign sales supply requires Overseas classification.
- Domestic supply on Overseas sales requires an Indian shipping address.
- Disabled overseas transactions block a qualifying category.
- An OIDAR billing registration is refused on sales.

**Evidence** [e_invoice.py L671–684](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L671-L684) `set_e_invoice_status_after_submit`; [transaction.py L2195–2208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2195-L2208) `<module>`; [transaction.py L579–625](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L579-L625) `<module>`; [__init__.py L1065–1074](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1065-L1074) `<module>`; [__init__.py L101–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L101-L140) `<module>`; [transaction.py L755–766](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L755-L766) `<module>`; [transaction.py L772–782](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L772-L782) `<module>`; [__init__.py L580–591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L580-L591) `<module>`; [__init__.py L604–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L604-L609) `<module>`; [transaction.py L1690–1695](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1690-L1695) `<module>`; [__init__.py L457–458](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L457-L458) `<module>`; [__init__.py L1488–1489](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1488-L1489) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`

---

<a id="i-einv-ewb-441"></a>

### I-EINV-EWB-441 · Registration patterns on invoice address changes

`validation` · trigger `before_update_after_submit` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Without a registration accept only Unregistered or Overseas. With one, reject Unregistered. Registered Regular, Registered Composition, SEZ, Deemed Export and Input Service Distributor accept two digits, five capitals, four digits, one capital, a nonzero digit or capital, one character chosen from Z, nonzero digits, A, B and D through J, and a final alphanumeric. They also accept government identifiers of two digits, four capitals, five digits, capital, digit, Z and digit. All patterns use ASCII digits and uppercase ASCII letters.

**Conditions**

- Without a registration accept only Unregistered or Overseas.
- With one, reject Unregistered.
- A submitted invoice reaches the applicable address or supply-place edit checks in [I-EINV-EWB-426](/kb/rules/i-einv-ewb-4/#i-einv-ewb-426).

**Steps**

1. For Tax Collector use the normal pattern with C in the penultimate position. For Tax Deductor allow the fifth capital to be a digit and require D in the penultimate position.
2. Overseas requires four digits, three capitals, five digits, NR and an alphanumeric, or the OIDAR variant beginning with two nines and replacing NR with OS.
3. UIN Holders use the Overseas four-digit prefix pattern with UN or ON in place of NR.

**Refused when**

- Missing registration with any other category requires a permitted category.
- A populated registration cannot be classified Unregistered.
- A failed pattern match reports a category and GSTIN mismatch. An unmapped category can fail at pattern access.

**Evidence** [e_invoice.py L671–684](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L671-L684) `set_e_invoice_status_after_submit`; [transaction.py L2195–2208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2195-L2208) `<module>`; [__init__.py L417–450](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L417-L450) `<module>`; [__init__.py L1449–1476](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1449-L1476) `<module>`

---

<a id="i-einv-ewb-442"></a>

### I-EINV-EWB-442 · Check accounts for changed invoice addresses

`validation` · trigger `before_update_after_submit` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Only tax rows with both a truthy tax amount and GST tax type participate. Use the first matching company settings row per account type, skipping absent sets. Sales accept Output, Sales Reverse Charge and Output Refund accounts. Purchases accept Input and Purchase Reverse Charge accounts. Compare each account head against all five GST components in those sets. With no participating rows skip account checks. After account selection check account membership, party equality, exclusion from GST, reverse charge and then the sales or purchase restrictions before geography. When a branch reports the first GST row, take the first participating index matching a standard, reverse-charge or refund component. The reverse-charge check uses only the first reverse-charge component index. A reported index can be absent.

**Conditions**

- Only tax rows with both a truthy tax amount and GST tax type participate.
- With no participating rows skip account checks.
- A submitted invoice reaches the applicable address or supply-place edit checks in [I-EINV-EWB-426](/kb/rules/i-einv-ewb-4/#i-einv-ewb-426).

**Steps**

1. Only tax rows with both a truthy tax amount and GST tax type participate.
2. Use the first matching company settings row per account type, skipping absent sets.
3. Sales accept Output, Sales Reverse Charge and Output Refund accounts.
4. Purchases accept Input and Purchase Reverse Charge accounts.
5. Compare each account head against all five GST components in those sets.
6. With no participating rows skip account checks.

**Refused when**

- Missing company prevents account lookup.
- An account outside the permitted sets is refused by row.
- The same nonempty party and company GSTIN disallow GST.
- Out-of-scope invoices cannot charge GST.
- A reverse-charge account requires reverse charge.
- SEZ and foreign sales without export tax cannot charge GST.
- Composition purchases cannot claim input GST.
- Purchases lacking supplier GSTIN require reverse charge to charge GST.

**Evidence** [e_invoice.py L671–684](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L671-L684) `set_e_invoice_status_after_submit`; [transaction.py L2195–2208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2195-L2208) `<module>`; [transaction.py L314–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L314-L353) `<module>`; [transaction.py L267–289](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L267-L289) `<module>`; [transaction.py L355–435](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L355-L435) `<module>`; [transaction.py L1183–1184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1183-L1184) `<module>`; [__init__.py L785–808](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L785-L808) `<module>`; [__init__.py L15–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L29) `<module>`; [__init__.py L580–591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L580-L591) `<module>`; [__init__.py L604–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L604-L609) `<module>`; [transaction.py L540–544](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L540-L544) `<module>`

---

<a id="i-einv-ewb-443"></a>

### I-EINV-EWB-443 · Validate tax geography and charge basis after address edits

`validation` · trigger `before_update_after_submit` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

For the rows in [I-EINV-EWB-442](/kb/rules/i-einv-ewb-4/#i-einv-ewb-442) a company address classified SEZ skips the geography check. Otherwise party SEZ or a supply prefix different from the source means interstate. Source is company GSTIN prefix for sales, 96 for Overseas purchases, the supplier address state for Unregistered purchases with that address, otherwise supplier or fallback company registration prefix. Interstate forbids central and state accounts. Intrastate forbids integrated accounts and requires the first configured central and state pair. Charge and item-template checks follow even for a company SEZ. Use the company address on sales and billing address on purchases. The first pair comes from the first available account set in the order in [I-EINV-EWB-442](/kb/rules/i-einv-ewb-4/#i-einv-ewb-442). Check each row’s charge basis before testing the final count of distinct references across all rows.

**Conditions**

- For the rows in [I-EINV-EWB-442](/kb/rules/i-einv-ewb-4/#i-einv-ewb-442) a company address classified SEZ skips the geography check.
- Otherwise party SEZ or a supply prefix different from the source means interstate.
- Source is company GSTIN prefix for sales, 96 for Overseas purchases, the supplier address state for Unregistered purchases with that address, otherwise supplier or fallback company registration prefix.
- Intrastate forbids integrated accounts and requires the first configured central and state pair.
- Charge and item-template checks follow even for a company SEZ.
- A submitted invoice reaches the applicable address or supply-place edit checks in [I-EINV-EWB-426](/kb/rules/i-einv-ewb-4/#i-einv-ewb-426).

**Steps**

1. Reject previous-row amount charges. Collect distinct previous-total references converted to float with invalid values becoming zero. Only one reference may be used.
2. A tax type containing `cess_non_advol` requires quantity or Actual. Other types cannot use quantity.
3. For each item with a template, read every detail tax type by template parent and issue an orange warning for each used account missing from it.

**Refused when**

- An interstate split account is refused by row.
- An intrastate integrated account is refused by row.
- An incomplete local pair is refused.
- Previous amount is invalid for GST.
- Different previous totals are refused.
- Quantity requires fixed cess.
- Fixed cess requires quantity or Actual.

**Evidence** [e_invoice.py L671–684](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L671-L684) `set_e_invoice_status_after_submit`; [transaction.py L2195–2208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2195-L2208) `<module>`; [transaction.py L314–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L314-L353) `<module>`; [transaction.py L303–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L303-L312) `<module>`; [transaction.py L437–544](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L437-L544) `<module>`; [transaction.py L628–676](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L628-L676) `<module>`; [transaction.py L267–289](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L267-L289) `<module>`; [__init__.py L860–865](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L860-L865) `<module>`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `<module>`

---

<a id="i-einv-ewb-444"></a>

### I-EINV-EWB-444 · When portal changes create a Version

`state` · trigger `called-by:Document.save_version` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Invoice and waybill writes request versioning. The framework skips it when tracking is off, for Version itself, when suppression is set, during installation or during patching without a previous image. It compares with the saved image or, on amendment without one, the original document. Without either image it needs an updater reference. Only useful version information results in an insert that bypasses permissions.

**Conditions**

- The framework skips it when tracking is off, for Version itself, when suppression is set, during installation or during patching without a previous image.
- It compares with the saved image or, on amendment without one, the original document.
- Without either image it needs an updater reference.
- Only useful version information results in an insert that bypasses permissions.

**Steps**

1. Invoice and waybill writes request versioning.
2. The framework skips it when tracking is off, for Version itself, when suppression is set, during installation or during patching without a previous image.
3. It compares with the saved image or, on amendment without one, the original document.
4. Without either image it needs an updater reference.
5. Only useful version information results in an insert that bypasses permissions.

**Evidence** [e_invoice.py L384–390](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L384-L390) `log_and_process_e_invoice_generation`; [e_waybill.py L339–351](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L339-L351) `log_and_process_e_waybill_generation`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`; [version.py L29–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/version/version.py#L29-L35) `<module>`

---

<a id="i-einv-ewb-447"></a>

### I-EINV-EWB-447 · Format extension comments

`state` · trigger `called-by:update_e_waybill_log_for_extention` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Both scheduling and completion identify the current user by full name. The helper visits the detail fields in insertion order and discards falsy values including zero. It translates and emphasizes each label and interpolates the value directly into HTML with a line break. It applies no value escaping at this step.

**Conditions**

- A document and nonempty details exist, with a result required only for completion.

**Steps**

1. Both scheduling and completion identify the current user by full name.
2. The helper visits the detail fields in insertion order and discards falsy values including zero.
3. It translates and emphasizes each label and interpolates the value directly into HTML with a line break.
4. It applies no value escaping at this step.

**Porting notes**

- Treat raw values in the generated HTML as untrusted.
- The extension comment builder places submitted values into HTML. Rendering and later sanitation can affect how that comment appears.

**Evidence** [e_waybill.py L1077–1140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1077-L1140) `update_e_waybill_log_for_extention`; [e_waybill.py L1077–1084](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1077-L1084) `update_e_waybill_log_for_extention`

---

<a id="i-einv-ewb-449"></a>

### I-EINV-EWB-449 · Inclusive extension interval

`validation` · trigger `called-by:EWaybillData.get_extend_validity_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

At execution, read expiry from loaded waybill information, treating null as the current local time. Allow execution from eight hours before expiry through eight hours after it, including both limits. Outside this interval stop before the transporter check.

**Conditions**

- The extension builder has a linked waybill and is executing an extension, including scheduled execution.
- Execution uses the linked waybill and the builder settings and type checks in [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303). The full validation order is in [I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308).

**Refused when**

- Outside the window the user is directed to scheduling.

**Evidence** [e_waybill.py L1340–1342](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1340-L1342) `EWaybillData.get_extend_validity_data`; [e_waybill.py L1491–1506](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1491-L1506) `EWaybillData.validate_if_e_waybill_can_be_extend`; [data.py L151–166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L151-L166) `<module>`

**Tests cited** `TestEWaybill.test_get_extend_validity_data`

---

<a id="i-einv-ewb-450"></a>

### I-EINV-EWB-450 · Transporter authority at execution

`permission` · trigger `called-by:EWaybillData.get_extend_validity_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

After the time check, reject an assigned transporter registration different from the company registration. An empty transporter ID or an exact company match permits the mode check to proceed.

**Conditions**

- The extension builder has a linked waybill and is executing an extension, including scheduled execution. The execution time is eligible.
- Execution uses the linked waybill and the builder settings and type checks in [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303). The full validation order is in [I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308).

**Refused when**

- A different assigned transporter must perform the extension.

**Evidence** [e_waybill.py L1340–1343](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1340-L1343) `EWaybillData.get_extend_validity_data`; [e_waybill.py L1508–1513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1508-L1513) `EWaybillData.validate_if_e_waybill_can_be_extend`

---

<a id="i-einv-ewb-451"></a>

### I-EINV-EWB-451 · Require extension transport details

`validation` · trigger `called-by:EWaybillData.get_extend_validity_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

An assigned carrier does not waive the mode requirement for extension. Road needs a vehicle, Ship needs both vehicle and receipt number and Rail or Air needs a receipt number. Other nonempty modes pass this check. The same strict check runs when scheduling.

**Conditions**

- Scheduling requires a linked bill. Execution also requires the time and transporter checks to pass.
- Execution uses the linked waybill and the builder settings and type checks in [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303). The full validation order is in [I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308).
- Scheduling runs this check after the source transport write and the linked-number check under [I-EINV-EWB-281](/kb/rules/i-einv-ewb-3/#i-einv-ewb-281).

**Refused when**

- Missing mode prompts for transport details.
- Road requires a vehicle number.
- Ship requires a vehicle and receipt number.
- Rail or Air requires a receipt number.

**Evidence** [e_waybill.py L1340–1344](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1340-L1344) `EWaybillData.get_extend_validity_data`; [transaction_data.py L194–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L194-L217) `<module>`; [e_waybill.py L706–712](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L706-L712) `validate_data_before_schedule`

---

<a id="i-einv-ewb-452"></a>

### I-EINV-EWB-452 · Erase transit choice for movement

`state` · trigger `called-by:EWaybillData.get_extend_validity_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Before validating distance, the extension validator replaces any transit type on the supplied values with an empty string for In Movement. This mutation also affects the values serialized during scheduling. Other statuses skip the clearing step.

**Conditions**

- Mode validation passed and the consignment status is In Movement.
- Execution uses the linked waybill and the builder settings and type checks in [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303). The full validation order is in [I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308).
- Scheduling runs this check after the source transport write and the linked-number check under [I-EINV-EWB-281](/kb/rules/i-einv-ewb-3/#i-einv-ewb-281).

**Evidence** [e_waybill.py L1343–1345](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1343-L1345) `EWaybillData.get_extend_validity_data`; [e_waybill.py L1526–1529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1526-L1529) `EWaybillData.validate_transit_type`; [e_waybill.py L706–712](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L706-L712) `validate_data_before_schedule`; [e_waybill.py L738–746](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L738-L746) `schedule_ewaybill_for_extension`; [e_waybill.py L1100–1109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1100-L1109) `update_e_waybill_log_for_extention`

---

<a id="i-einv-ewb-453"></a>

### I-EINV-EWB-453 · Require a transit choice

`validation` · trigger `called-by:EWaybillData.get_extend_validity_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

In Transit requires a truthy transit type during scheduling and execution. An unrecognized nonempty value passes this presence check but can fail the direct mapping during execution. Other statuses do not require a value here.

**Conditions**

- In Transit requires a truthy transit type during scheduling and execution.
- An unrecognized nonempty value passes this presence check but can fail the direct mapping during execution.
- Other statuses do not require a value here.
- Execution uses the linked waybill and the builder settings and type checks in [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303). The full validation order is in [I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308).
- Scheduling runs this check after the source transport write and the linked-number check under [I-EINV-EWB-281](/kb/rules/i-einv-ewb-3/#i-einv-ewb-281).

**Refused when**

- Missing transit type lists Road, Warehouse and Others as options.
- An unknown nonempty transit choice has no mapped code at execution.

**Evidence** [e_waybill.py L1343–1345](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1343-L1345) `EWaybillData.get_extend_validity_data`; [e_waybill.py L1526–1533](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1526-L1533) `EWaybillData.validate_transit_type`; [e_waybill.py L1358–1359](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1358-L1359) `EWaybillData.get_extend_validity_data`; [e_waybill.py L126–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L126-L127) `<module>`; [e_waybill.py L706–712](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L706-L712) `validate_data_before_schedule`

**Tests cited** `TestEWaybill.test_get_extend_validity_data`

---

<a id="i-einv-ewb-454"></a>

### I-EINV-EWB-454 · Test raw remaining distance

`validation` · trigger `called-by:EWaybillData.get_extend_validity_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Both scheduling and execution reject a falsy remaining distance before integer conversion. Numeric zero fails, while a nonempty string representing zero or a negative number passes this presence test.

**Conditions**

- The transit check has passed.
- Execution uses the linked waybill and the builder settings and type checks in [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303). The full validation order is in [I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308).
- Scheduling runs this check after the source transport write and the linked-number check under [I-EINV-EWB-281](/kb/rules/i-einv-ewb-3/#i-einv-ewb-281).

**Refused when**

- Missing or numeric zero remaining distance prompts for a value.

**Evidence** [e_waybill.py L1344–1346](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1344-L1346) `EWaybillData.get_extend_validity_data`; [e_waybill.py L1515–1517](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1515-L1517) `EWaybillData.validate_remaining_distance`; [e_waybill.py L706–712](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L706-L712) `validate_data_before_schedule`; [e_waybill.py L1354–1354](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1354-L1354) `EWaybillData.get_extend_validity_data`

**Tests cited** `TestEWaybill.test_get_extend_validity_data`

---

<a id="i-einv-ewb-455"></a>

### I-EINV-EWB-455 · Cap extension distance conditionally

`validation` · trigger `called-by:EWaybillData.get_extend_validity_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

When the original distance is truthy, compare remaining distance directly with it before integer conversion. Reject a larger value but accept equality. A zero or missing original distance skips the cap. No positive minimum is enforced here.

**Conditions**

- The remaining value must be truthy. The upper bound applies only for a truthy stored distance.
- Execution uses the linked waybill and the builder settings and type checks in [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303). The full validation order is in [I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308).
- Scheduling runs this check after the source transport write and the linked-number check under [I-EINV-EWB-281](/kb/rules/i-einv-ewb-3/#i-einv-ewb-281).

**Refused when**

- Missing or numeric zero remaining distance prompts for a value.
- An excess reports the original-distance limit.

**Edge cases**

- The entered value is compared with the stored distance before conversion, so a text value against a stored number raises a type error instead of the intended message.

**Porting notes**

- Convert the entered distance to a number before comparing it with the stored distance.

**Evidence** [e_waybill.py L1344–1346](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1344-L1346) `EWaybillData.get_extend_validity_data`; [e_waybill.py L1515–1524](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1515-L1524) `EWaybillData.validate_remaining_distance`; [e_waybill.py L706–712](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L706-L712) `validate_data_before_schedule`; [e_waybill.py L1354–1354](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1354-L1354) `EWaybillData.get_extend_validity_data`

**Tests cited** `TestEWaybill.test_get_extend_validity_data`

---

<a id="i-einv-ewb-456"></a>

### I-EINV-EWB-456 · Clean the current extension place

`integration` · trigger `called-by:EWaybillData.get_extend_validity_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

For the current place remove characters outside filter three in [I-EINV-EWB-231](/kb/rules/i-einv-ewb-2/#i-einv-ewb-231). Keep ASCII alphanumerics, spaces, at sign, hash, dash, slash, comma, ampersand, period, parentheses and asterisk. Return null if absent or shorter than three characters before or after filtering, otherwise take the first 50 characters.

**Conditions**

- The validated extension is being assembled without field error context.
- Execution uses the linked waybill and the builder settings and type checks in [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303). The full validation order is in [I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308).

**Evidence** [e_waybill.py L1348–1352](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1348-L1352) `EWaybillData.get_extend_validity_data`; [transaction_data.py L29–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L29-L33) `<module>`; [transaction_data.py L529–539](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L529-L539) `<module>`; [transaction_data.py L581–604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L581-L604) `<module>`

**Tests cited** `TestEWaybill.test_get_extend_validity_data`

---

<a id="i-einv-ewb-457"></a>

### I-EINV-EWB-457 · Preserve the extension state code

`integration` · trigger `called-by:EWaybillData.get_extend_validity_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Look up the current state name directly in the state table. Send its two-character code as text with any leading zero intact, even though the neighboring PIN is converted to an integer.

**Conditions**

- The extension has passed validation and is being mapped.
- Execution uses the linked waybill and the builder settings and type checks in [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303). The full validation order is in [I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308).

**Refused when**

- An absent or unmapped state name causes a lookup error.

**Evidence** [e_waybill.py L1351–1354](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1351-L1354) `EWaybillData.get_extend_validity_data`; [__init__.py L101–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L101-L140) `<module>`

**Tests cited** `TestEWaybill.test_get_extend_validity_data`

---

<a id="i-einv-ewb-458"></a>

### I-EINV-EWB-458 · Convert extension distances separately

`calculation` · trigger `called-by:EWaybillData.get_extend_validity_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

After the raw checks, convert remaining distance to an integer, falling back to truncation through floating point and then zero. Use this conversion for the request and for the document distance after the call. Waybill number and PIN use direct integer conversion without that fallback.

**Conditions**

- The execution checks pass. The document write follows the portal call.
- Execution uses the linked waybill and the builder settings and type checks in [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303). The full validation order is in [I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308).

**Steps**

1. After the raw checks, convert remaining distance to an integer, falling back to truncation through floating point and then zero.
2. Use this conversion for the request and for the document distance after the call.
3. Waybill number and PIN use direct integer conversion without that fallback.

**Refused when**

- An invalid direct bill or PIN conversion prevents dispatch.

**Formula**

The transmitted and stored distances are integer conversions of the supplied remaining distance.

**Evidence** [e_waybill.py L1340–1355](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1340-L1355) `EWaybillData.get_extend_validity_data`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [e_waybill.py L638–642](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L638-L642) `extend_validity`

**Tests cited** `TestEWaybill.test_get_extend_validity_data`

---

<a id="i-einv-ewb-459"></a>

### I-EINV-EWB-459 · Always send the extension transit field

`integration` · trigger `called-by:EWaybillData.get_extend_validity_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The builder includes a transit field even after movement clears the choice. It sends an empty string for a falsy type or maps Road, Warehouse and Others to R, W and O respectively. The status field independently maps In Movement and In Transit to M and T.

**Conditions**

- Transit validation has succeeded. An In Transit consignment must supply a choice.
- Execution uses the linked waybill and the builder settings and type checks in [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303). The full validation order is in [I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308).

**Refused when**

- Missing transit choice for In Transit prompts for the supported types.
- An unknown status or populated unmapped transit choice fails direct lookup.

**Evidence** [e_waybill.py L1357–1361](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1357-L1361) `EWaybillData.get_extend_validity_data`; [e_waybill.py L126–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L126-L127) `<module>`; [e_waybill.py L1526–1533](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1526-L1533) `EWaybillData.validate_transit_type`

**Tests cited** `TestEWaybill.test_get_extend_validity_data`

---

<a id="i-einv-ewb-460"></a>

### I-EINV-EWB-460 · Clean extension reasons and transit addresses

`integration` · trigger `called-by:EWaybillData.get_extend_validity_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Choose the truthy supplied remark or fall back to the reason before filtering. For In Transit also process all three address lines and override transport mode with In Transit. Apply filter three under [I-EINV-EWB-231](/kb/rules/i-einv-ewb-2/#i-einv-ewb-231) to each selected string, returning null without a field error if absent or shorter than three characters before or after filtering. Truncate each surviving value to 100 characters.

**Conditions**

- The request is being assembled. Only In Transit adds address lines and overrides the prepared mode.
- Execution uses the linked waybill and the builder settings and type checks in [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303). The full validation order is in [I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308).

**Steps**

1. Choose the truthy supplied remark or fall back to the reason before filtering.
2. For In Transit also process all three address lines and override transport mode with In Transit.
3. Apply filter three under [I-EINV-EWB-231](/kb/rules/i-einv-ewb-2/#i-einv-ewb-231) to each selected string, returning null without a field error if absent or shorter than three characters before or after filtering.
4. Truncate each surviving value to 100 characters.

**Evidence** [e_waybill.py L1360–1374](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1360-L1374) `EWaybillData.get_extend_validity_data`; [transaction_data.py L29–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L29-L33) `<module>`; [transaction_data.py L529–539](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L529-L539) `<module>`; [transaction_data.py L581–604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L581-L604) `<module>`

**Tests cited** `TestEWaybill.test_get_extend_validity_data`

---

<a id="i-einv-ewb-461"></a>

### I-EINV-EWB-461 · Retain extension payload blanks

`integration` · trigger `called-by:EWaybillData.get_extend_validity_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The builder returns the assembled extension mapping directly. Empty transit codes, null filtered text and other empty members remain in the payload passed to the extension action. It does not apply the generation cleanup in [I-EINV-EWB-232](/kb/rules/i-einv-ewb-2/#i-einv-ewb-232).

**Conditions**

- All extension checks, conversions and lookups have succeeded.
- Execution uses the linked waybill and the builder settings and type checks in [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303). The full validation order is in [I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308).

**Evidence** [e_waybill.py L1348–1374](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1348-L1374) `EWaybillData.get_extend_validity_data`; [e_waybill.py L638–639](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L638-L639) `extend_validity`; [e_waybill.py L127–128](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L127-L128) `EWaybillAPI.extend_validity`

**Tests cited** `TestEWaybill.test_get_extend_validity_data`

---

<a id="i-einv-ewb-462"></a>

### I-EINV-EWB-462 · Download the GSTN public certificate

`state` · trigger `called-by:TaxpayerAuthenticate.get_public_certificate, TaxpayerBaseAPI.handle_error_response` · applies to GST Settings · India-specific · confidence high

The static-resource client fetches `gstn_public_certificate` from the static path and compares the returned message text with the certificate stored in GST Settings. If they are equal the operation is refused; otherwise the new text is written straight to the settings document and returned. It is called when encryption finds no stored certificate or an expired one, and after a reply saying the public key is invalid. So an expired certificate that the server has not yet replaced stops the call.

**Settings**

- GST Settings `gstn_public_certificate` is both compared and overwritten.

**Refused when**

- The downloaded certificate equals the stored one: refused with the caller's message, or else one saying the certificate is already up to date.

**Evidence** [taxpayer_base.py L51–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L51-L62) `StaticResourcesAPI.get_gstn_public_certificate`; [taxpayer_base.py L268–280](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L268-L280) `TaxpayerAuthenticate.get_public_certificate`; [taxpayer_base.py L462–466](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L462-L466) `TaxpayerBaseAPI.handle_error_response`

---

<a id="i-einv-ewb-463"></a>

### I-EINV-EWB-463 · Returns client identity headers

`integration` · trigger `called-by:TaxpayerBaseAPI.setup` · applies to GST Credential · India-specific · confidence high

Creating a Returns client is refused in sandbox mode. Otherwise it loads the `Returns` credential of the company GSTIN without requiring a password and adds these headers: `gstin`, `state-cd` (the first two characters of the GSTIN), `username`, `txn` (a new 32-character request identifier) and `ip-usr` (the session IP stored at the last OTP login, which may be empty). It installs no NIC authentication strategy; login is handled by the token routing ([I-EINV-EWB-057](/kb/rules/i-einv-ewb-1/#i-einv-ewb-057)).

**Conditions**

- Sandbox mode is off.

**Settings**

- GST Settings `sandbox_mode` blocks the Returns client.

**Refused when**

- In sandbox mode the client is refused as unsupported.

**Evidence** [taxpayer_base.py L338–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L338-L353) `TaxpayerBaseAPI.setup`; [base.py L381–382](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L381-L382) `BaseAPI.generate_request_id`

---

<a id="i-einv-ewb-464"></a>

### I-EINV-EWB-464 · Retry after an invalid public key reuses the changed body

`integration` · trigger `called-by:BaseAPI._make_request` · applies to GST Credential · India-specific · confidence high

When a Returns reply is classified `invalid_public_key` and a different certificate is downloaded, the transport repeats the request with the same body object. Encryption had already replaced `app_key`, `otp` and `data` inside that object. On the repeat, `app_key` is rebuilt from the client's own key under the new certificate, but a submitted `otp` and `data` are encrypted a second time from their already encrypted values.

**Conditions**

- The reply's `error_type` is `invalid_public_key` after response processing.

**Porting notes**

- Re-implement the retry from the unencrypted body; the number of retries is not limited by the transport.

**Evidence** [base.py L168–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L168-L226) `BaseAPI._make_request`; [taxpayer_base.py L254–266](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L254-L266) `TaxpayerAuthenticate.encrypt_request`; [taxpayer_base.py L434–449](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L434-L449) `TaxpayerBaseAPI.encrypt_request`

---

<a id="i-einv-ewb-465"></a>

### I-EINV-EWB-465 · Request the filing (EVC) OTP

`integration` · trigger `api:india_compliance.gst_india.utils.gstr_utils.generate_evc_otp` · applies to GST Return Log, GST Credential · India-specific · confidence high

To request the one-time code used to file with EVC, the Returns client makes a GET to authenticate with action `EVCOTP` and the parameters `pan` and `form_type`. It goes through the authenticated routing, so the company `gstin` parameter is added and a missing or expired token starts an OTP login first. The endpoint requires GSTIN permission on GST Return Log and write permission on GSTR-1.

**Conditions**

- The user passes the GSTIN permission check and may write GSTR-1.

**Refused when**

- A user without write permission on GSTR-1 is refused.

**Evidence** [taxpayer_base.py L212–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L212-L217) `TaxpayerAuthenticate.initiate_otp_for_evc`; [taxpayer_base.py L393–395](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L393-L395) `TaxpayerBaseAPI.get`; [taxpayer_base.py L366–371](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L366-L371) `TaxpayerBaseAPI._request`; [gstr_utils.py L55–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L55-L60) `generate_evc_otp`

---

<a id="i-einv-ewb-466"></a>

### I-EINV-EWB-466 · Raise provider outage and limit errors

`validation` · trigger `called-by:BaseAPI.handle_error_response, StandardEInvoiceAPI.handle_error_response, StandardEWaybillAPI.handle_error_response` · applies to GST API clients · India-specific · confidence high

The client takes a list of error texts (the base client passes the reply message, the standard invoice client its formatted details and the standard waybill client the untrimmed error codes) and looks for known patterns inside each non-empty text. `GSPGSTDOWN`, `GSPERR300`, `Connection reset` and `No route to host` raise a provider server error; `GEN5005` raises a usage-limit error. The server patterns are tried first. This runs before any check for ignorable errors.

**Refused when**

- A text containing a server pattern is refused as the GSP/GST server being down.
- A text containing `GEN5005` is refused as the account limit being exceeded.

**Edge cases**

- The waybill client can pass no list at all when the reply has no error codes, which fails while iterating ([I-EINV-EWB-041](/kb/rules/i-einv-ewb-1/#i-einv-ewb-041)).

**Porting notes**

- Same behaviour as rule [I-EINV-EWB-012](/kb/rules/i-einv-ewb-1/#i-einv-ewb-012) of another chunk; keep one when merging.

**Evidence** [base.py L299–307](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L299-L307) `BaseAPI.handle_server_error`; [base.py L289–297](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L289-L297) `BaseAPI`; [base.py L279–279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L279-L279) `BaseAPI.handle_error_response`; [e_invoice.py L222–229](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L222-L229) `StandardEInvoiceAPI.handle_error_response`; [e_waybill.py L234–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L234-L237) `StandardEWaybillAPI.handle_error_response`

---

<a id="i-einv-ewb-467"></a>

### I-EINV-EWB-467 · Current financial year label for the login probe

`calculation` · trigger `called-by:TaxpayerBaseAPI.validate_auth_token` · applies to GST Credential · India-specific · confidence high

The login probe labels the financial year from today's date, not from any document date. For months January to March the label is the previous year, a hyphen and the last two digits of the current year; from April it is the current year, a hyphen and the last two digits of the next year.

**Formula**

month &lt; 4: (year - 1) - yy(year); else year - yy(year + 1)

**Evidence** [taxpayer_base.py L527–535](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L527-L535) `TaxpayerBaseAPI.get_fy`; [taxpayer_base.py L513–514](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L513-L514) `TaxpayerBaseAPI.validate_auth_token`

---

<a id="i-einv-ewb-468"></a>

### I-EINV-EWB-468 · Every GSTIN save recalculates the block flag and check time

`state` · trigger `before_save` · applies to GSTIN · India-specific · confidence high

Each save of a GSTIN record sets `is_blocked` by mapping its current value: B becomes 1 and anything else, including the already stored 1, becomes 0. So a later save that does not bring a fresh portal value unblocks the record. The same save stamps `last_updated_on` with the current time, whatever caused the save.

**Conditions**

- The record is saved through the document model; direct field writes skip this.

**Porting notes**

- Treat this as a defect to decide on: keep the stored flag when no new portal value is supplied.

**Evidence** [gstin.py L26–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L26-L32) `GSTIN.before_save`; [gstin.py L22–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L22-L22) `<module>`

---

<a id="i-einv-ewb-469"></a>

### I-EINV-EWB-469 · Taxpayer e-invoice client prerequisites

`validation` · trigger `called-by:EInvoiceAPI.setup (taxpayer e-invoice client, duplicate IRN lookup)` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

When the taxpayer e-invoice client is given a document, the document's `company_gstin` replaces any passed GSTIN and the audit log references the document. It then refuses sandbox mode, then refuses a missing company GSTIN, and otherwise performs the Returns client setup with that GSTIN, so it uses the `Returns` credential.

**Refused when**

- Sandbox mode: the taxpayer e-invoice API is refused as unsupported.
- No company GSTIN: refused as required.

**Evidence** [taxpayer_e_invoice.py L20–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_e_invoice.py#L20-L34) `EInvoiceAPI.setup`; [taxpayer_base.py L343–343](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L343-L343) `TaxpayerBaseAPI.setup`

---

<a id="i-einv-ewb-470"></a>

### I-EINV-EWB-470 · GSTR-1 client company GSTIN

`validation` · trigger `called-by:GSTR1API.setup` · applies to GST Return Log · India-specific · confidence high

A GSTR-1 client created from a document takes the company GSTIN from the document's `gstin` field, overriding any passed value, and logs its calls against that document. Without a document it uses the passed `company_gstin`. A missing GSTIN is refused before the Returns client setup, which then rejects sandbox mode.

**Refused when**

- No company GSTIN from either source: refused as required for the GSTR-1 API.

**Evidence** [taxpayer_returns.py L119–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L119-L130) `GSTR1API.setup`

---

<a id="i-einv-ewb-471"></a>

### I-EINV-EWB-471 · Explicit e-Waybill log refresh writes

`integration` · trigger `api:india_compliance.gst_india.doctype.e_waybill_log.e_waybill_log.fetch_latest_data` · applies to e-Waybill Log · India-specific · confidence high

The POST-only refresh action on an e-Waybill Log requires read permission on the log and print permission on the referenced document, loading both with their load hooks. It then fetches the e-waybill from the portal whatever `is_latest_data` says, rewrites `data`, `is_latest_data` and `valid_upto` on the log, and sends the updated log to the page.

**Refused when**

- A caller without log read permission or document print permission is refused.

**Evidence** [e_waybill_log.py L23–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.py#L23-L28) `fetch_latest_data`; [e_waybill.py L812–820](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L812-L820) `_fetch_e_waybill_data`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `load_doc`

---

<a id="i-einv-ewb-472"></a>

### I-EINV-EWB-472 · Queue the item tax overwrite

`permission` · trigger `api:india_compliance.gst_india.doctype.gst_hsn_code.gst_hsn_code.update_taxes_in_item_master` · applies to GST HSN Code, Item · India-specific · confidence high

The overwrite action requires write permission on Item. It queues the replacement job on the long queue with the supplied tax rows and HSN code and returns 1 at once; the client button, shown on saved records, asks for confirmation first. The queued job does the replacement ([I-EINV-EWB-084](/kb/rules/i-einv-ewb-1/#i-einv-ewb-084)).

**Refused when**

- A caller without Item write permission is refused.

**Evidence** [gst_hsn_code.py L20–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.py#L20-L25) `update_taxes_in_item_master`

---

<a id="i-einv-ewb-473"></a>

### I-EINV-EWB-473 · Dismiss the API offer only with settings write access

`permission` · trigger `api:india_compliance.gst_india.doctype.gst_settings.gst_settings.disable_api_promo` · applies to GST Settings · India-specific · confidence high

Dismissing the API offer sets the global flag `ic_api_promo_dismissed` to 1 only when the caller has write permission on GST Settings. Without it the call does nothing and raises no error.

**Evidence** [gst_settings.py L466–469](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L466-L469) `disable_api_promo`; [__init__.py L76–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/page/india_compliance_account/__init__.py#L76-L77) `_disable_api_promo`

---

<a id="i-einv-ewb-474"></a>

### I-EINV-EWB-474 · Queue the missing GST category repair

`automation` · trigger `api:india_compliance.gst_india.doctype.gst_settings.gst_settings.enqueue_update_gst_category` · applies to GST Settings, Address · India-specific · confidence high

The repair action requires write permission on GST Settings, queues the category repair ([I-EINV-EWB-112](/kb/rules/i-einv-ewb-1/#i-einv-ewb-112)) on the long queue with a timeout of 6000 and shows an alert that the update runs in the background.

**Refused when**

- A caller without write permission on GST Settings is refused.

**Evidence** [gst_settings.py L472–479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L472-L479) `enqueue_update_gst_category`

---

<a id="i-einv-ewb-475"></a>

### I-EINV-EWB-475 · Form lookup of registration status

`integration` · trigger `api:india_compliance.gst_india.doctype.gstin.gstin.get_gstin_status` · applies to GSTIN · India-specific · confidence high

The form lookup returns nothing without a GSTIN. It accepts the document as text or mapping and takes `transaction_date`, else `posting_date`, and the document status (0 when absent). Unless `force_update` is set or a refresh is due ([I-EINV-EWB-126](/kb/rules/i-einv-ewb-2/#i-einv-ewb-126)), it returns the stored GSTIN record, or nothing if there is none; it does not validate the status. Otherwise it refreshes immediately, raising lookup errors only when forced. No permission check is made.

**Conditions**

- A GSTIN is supplied.

**Evidence** [gstin.py L156–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L156-L181) `get_gstin_status`

---

<a id="i-einv-ewb-476"></a>

### I-EINV-EWB-476 · Bulk e-Invoice list action

`automation` · trigger `client (Sales Invoice list action) calling api:india_compliance.gst_india.utils.e_invoice.enqueue_bulk_e_invoice_generation` · applies to Sales Invoice · India-specific · confidence high

The Sales Invoice list offers bulk e-Invoice generation only when e-invoicing is enabled. Only submitted documents are sent: a mixed selection asks the user to continue without the others and a selection with none is refused. The launch checks only general Sales Invoice submit permission, so document-level permission and eligibility are checked per invoice in the worker. The user then gets links to the background job, API requests and error logs.

**Conditions**

- API access and `enable_e_invoice` are on.
- The selected documents are submitted.

**Steps**

1. Filter the selection by document status.
2. Queue the names.
3. Show the tracking links.

**Refused when**

- A selection with no submitted document is refused.

**Edge cases**

- The launch does not test existing IRNs or eligibility; those fail per invoice in the worker.

**Evidence** [sales_invoice_list.js L32–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice_list.js#L32-L37) `<module>`; [sales_invoice_list.js L167–183](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice_list.js#L167-L183) `validate_doc_status`; [sales_invoice_list.js L126–155](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice_list.js#L126-L155) `enqueue_bulk_generation`; [e_invoice.py L105–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L105-L109) `enqueue_bulk_e_invoice_generation`; [e_invoice.py L122–138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L122-L138) `generate_e_invoices`

---

<a id="i-einv-ewb-477"></a>

### I-EINV-EWB-477 · e-Invoice actions on the invoice form

`permission` · trigger `client (form refresh)` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

A Purchase Invoice shows e-Invoice actions only when it is a self-invoice or already holds an IRN. Generation actions appear only when the applicability start date is met and the document is not cancelled. A draft or ineligible invoice gets an applicability status explanation instead. A submitted eligible invoice without IRN offers Generate and Mark as Generated to users with submit permission. A log made in sandbox mode is labelled on the IRN field.

**Conditions**

- e-Invoicing is enabled, except for Mark as Cancelled.
- The posting date is on or after the applicable start date; a self-invoice also needs the purchase start date, except in sandbox mode.

**Settings**

- `e_invoice_applicable_from`, the selected company list, `e_invoice_from_pi_applicable_from` and `sandbox_mode`.

**Edge cases**

- The form also rejects an invoice number that breaks the GST pattern and, for a sale outside other countries, a missing billing GSTIN.
- A cancelled invoice with a cancellable IRN shows a headline prompting cancellation.

**Evidence** [e_invoice_actions.js L5–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L5-L45) `<module>`; [e_invoice_actions.js L53–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L53-L92) `add_e_invoice_generation_buttons`; [e_invoice_actions.js L406–429](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L406-L429) `is_valid_e_invoice_applicability_date`; [e_invoice_actions.js L360–374](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L360-L374) `is_e_invoice_applicable`; [e_invoice.py L544–550](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L544-L550) `is_rcm_self_invoice`

---

<a id="i-einv-ewb-478"></a>

### I-EINV-EWB-478 · Ask about the IRN before cancelling the invoice

`automation` · trigger `client (before_cancel on the form)` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Before a document with an IRN is cancelled from the form, the user is asked about the IRN. When the IRN is past its one day window or e-invoicing is off, a warning asks whether to continue and suggests a return or counter note instead. When automatic IRN cancellation is on, the cancel proceeds without a question. Otherwise the cancel dialog lets the user cancel the IRN first, cancel the invoice only, or back out.

**Conditions**

- The document holds an IRN.

**Steps**

1. Test the window and the enablement.
2. Warn, proceed or open the dialog.

**Settings**

- `auto_cancel_e_invoice`.

**Edge cases**

- Closing the dialog stops the invoice cancel.
- A failed portal cancel keeps the dialog open.
- Continuing past the warning leaves the IRN to be excluded by hand from the returns.
- Server-side cancellation is not subject to this prompt.

**Evidence** [e_waybill_actions.js L708–715](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L708-L715) `confirm_portal_cancellation`; [e_invoice_actions.js L118–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L118-L126) `confirm_irn_cancellation`; [e_invoice_actions.js L128–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L128-L156) `get_irn_not_cancellable_message`; [e_invoice_actions.js L165–188](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L165-L188) `show_cancel_e_invoice_dialog`; [e_invoice.py L423–429](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L423-L429) `cancel_e_invoice`

---

<a id="i-einv-ewb-479"></a>

### I-EINV-EWB-479 · Server generation does not require a submitted invoice

`validation` · trigger `api:india_compliance.gst_india.utils.e_invoice.generate_e_invoice` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence medium

The generation endpoint and its payload checks refuse only a document status above one, so a draft is not refused for being a draft. Submit permission is required, and eligibility, number, date and address checks still apply. The form and the bulk list action offer generation only for submitted documents, and the retry job selects only submitted ones.

**Conditions**

- The caller reaches the endpoint directly.

**Refused when**

- A document with status above one is refused as cancelled.

**Edge cases**

- On a draft the HSN check only warns and does not stop the payload.

**Porting notes**

- A port should require a submitted document before asking the portal for an IRN.

**Open questions**

- Whether drafts are meant to be accepted by the endpoint is not stated.

**Evidence** [transaction_data.py L261–266](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L261-L266) `GSTTransactionData.validate_transaction`; [e_invoice.py L145–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L145-L169) `generate_e_invoice`; [e_invoice.py L836–850](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L836-L850) `EInvoiceData.validate_transaction`; [transaction.py L716–741](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L716-L741) `_validate_hsn_codes`

---

<a id="i-einv-ewb-480"></a>

### I-EINV-EWB-480 · Election to report nil and exempt value as taxable

`calculation` · trigger `called-by:EInvoiceData.update_item_details, EInvoiceData.update_transaction_details` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The e-invoice builder reports non-taxable value as taxable only when the GST Settings field `nil_exempt_e_invoice_treatment` equals exactly Generate with Taxable Values. The other choices, Do Not Generate (the default) and Generate with Other Charges, leave the split between taxable and non-taxable value unchanged in the line and header calculations ([I-EINV-EWB-236](/kb/rules/i-einv-ewb-2/#i-einv-ewb-236) and [I-EINV-EWB-239](/kb/rules/i-einv-ewb-2/#i-einv-ewb-239)).

**Settings**

- GST Settings `nil_exempt_e_invoice_treatment`, default Do Not Generate.

**Evidence** [e_invoice.py L1246–1247](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1246-L1247) `EInvoiceData.generate_nil_exempt_as_taxable`; [gst_settings.json L687–693](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L687-L693) `<module>`; [e_invoice.py L852–855](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L852-L855) `EInvoiceData.update_item_details`; [e_invoice.py L904–909](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L904-L909) `EInvoiceData.update_transaction_details`

---

<a id="i-einv-ewb-481"></a>

### I-EINV-EWB-481 · Offline export writes to documents and is all or nothing

`state` · trigger `api:india_compliance.gst_india.utils.e_waybill.generate_e_waybill_json` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The offline JSON export is not read-only. When a non-empty `values` argument is given, the same transport values are written to every selected document, with a version entry, before that document payload is built. No error is caught per document, so the first document that fails permission or payload validation ends the call and no file is returned for any of them. Each payload is built by the waybill builder, so waybills must be enabled, the type supported, and a document that already has a waybill is refused; API access is not required.

**Conditions**

- The caller has submit permission on each document.

**Refused when**

- A document that already has a waybill is refused.
- Disabled waybills or an unsupported document type are refused.

**Edge cases**

- The transport values are written before the already-generated check runs for that document; the function itself issues no commit.
- Because the test is on the raw text, an empty object passed as text counts as supplied and overwrites the transport fields with blanks.

**Porting notes**

- Whether earlier writes are undone after a failure depends on the request transaction of the framework.

**Evidence** [e_waybill.py L87–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L87-L105) `generate_e_waybill_json`; [e_waybill.py L1155–1171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1155-L1171) `update_transaction`; [e_waybill.py L1260–1267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1260-L1267) `EWaybillData.__init__`; [e_waybill.py L1376–1385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1376-L1385) `EWaybillData.validate_transaction`; [e_waybill.py L1390–1395](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1390-L1395) `EWaybillData.validate_settings`; [e_waybill.py L1472–1478](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1472-L1478) `EWaybillData.validate_doctype_for_e_waybill`

---

<a id="i-einv-ewb-482"></a>

### I-EINV-EWB-482 · Which waybill actions the form offers

`permission` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

On refresh the form offers waybill actions by state. A cancelled document with a waybill gets Mark as Cancelled for users with cancel permission even without portal access. All other actions need the waybill API to count as usable for the form, meaning `enable_api` and `enable_e_waybill` are on and any switch of that document type is on. A cancelled document without `irn` whose waybill is still cancellable then also gets a portal Cancel. A submitted document without a waybill offers Generate and Mark as Generated to users with submit permission when applicable, plus Fetch if Generated when the API credentials are available. With a waybill but no credentials only Mark as Cancelled is offered. Otherwise vehicle and transporter updates need submit permission and unexpired validity, Extend Validity needs submit permission and is hidden more than eight hours past expiry, Print needs print permission on the log, Attach and Fetch Latest Data need write permission, and Cancel needs cancel permission within one day of creation.

**Conditions**

- Apart from the first Mark as Cancelled button, actions appear only when the API is usable for the form and it has no unsaved changes.
- Draft documents, inapplicable documents and documents marked Not Applicable only get an applicability explanation.
- No waybill actions are set up when `enable_e_waybill` is off.

**Settings**

- GST Settings `enable_e_waybill` and `enable_api`, plus `enable_e_waybill_from_pi`, `enable_e_waybill_from_pr`, `enable_e_waybill_from_dn`, `enable_e_waybill_for_sc` or `enable_e_waybill_from_asset_movement` for the document type, control these actions.

**Edge cases**

- Fetch Latest Data sends the force option; Attach sends the attach option.
- With `enable_api` off, a submitted document gets no Mark as Generated button even though the server method needs no portal access.

**Evidence** [e_waybill_actions.js L52–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L52-L143) `<module>`; [e_waybill_actions.js L145–225](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L145-L225) `<module>`; [e_waybill_actions.js L1285–1292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1285-L1292) `<module>`; [e_waybill_actions.js L1348–1371](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1348-L1371) `<module>`; [e_waybill_actions.js L1492–1498](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1492-L1498) `<module>`; [e_waybill.py L381–386](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L381-L386) `cancel_e_waybill`; [e_waybill_actions.js L18–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L18-L20) `<module>`; [e_waybill_applicability.js L91–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L91-L93) `<module>`; [e_waybill_applicability.js L140–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L140-L141) `<module>`; [e_waybill_applicability.js L171–172](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L171-L172) `<module>`; [e_waybill_applicability.js L197–198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L197-L198) `<module>`; [e_waybill_applicability.js L269–273](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L269-L273) `<module>`; [e_waybill_applicability.js L336–337](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L336-L337) `<module>`; [e_waybill_applicability.js L363–364](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L363-L364) `<module>`

---

<a id="i-einv-ewb-483"></a>

### I-EINV-EWB-483 · Generate dialog choices

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The Generate dialog calls server generation with the dialog values when API access is available and offers Download JSON as a second action; without it the main action downloads the offline JSON. The action is labelled as Part A only unless the details suffice: Road with a vehicle number, Air or Rail with a receipt number, or Ship with both. When the document fails the browser applicability test the main action is disabled with a message naming a missing party address or a party GSTIN equal to the company GSTIN. A Sales Invoice that needs an e-invoice but has no `irn` only shows a warning.

**Edge cases**

- Only the main action is disabled; the Download JSON action stays available.

**Evidence** [e_waybill_actions.js L239–325](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L239-L325) `<module>`; [e_waybill_actions.js L1404–1429](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1404-L1429) `<module>`; [e_waybill.py L163–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L163-L171) `generate_e_waybill`

---

<a id="i-einv-ewb-484"></a>

### I-EINV-EWB-484 · Changing transport details of a submitted waybill document

`automation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

On a submitted document with an updatable waybill, pressing Update compares the form with the saved transporter and vehicle fields. If any differ, the ordinary save is stopped and the portal update dialog opens for the affected parts. On confirmation, unsaved transport edits are first replaced with the saved values and other unsaved edits are saved. The vehicle update is sent before the transporter update, because the portal accepts vehicle details from the generator only while no transporter is assigned. When both are sent, the vehicle call asks for no data refresh and only the transporter call follows the user choice. The refresh choice defaults to `fetch_e_waybill_data`.

**Conditions**

- The document is submitted, has a waybill, the API is usable, validity has not passed and the user has submit permission.

**Steps**

1. Detect changed vehicle fields and transporter fields.
2. With both, show the vehicle page and then the transporter page.
3. Restore saved transport values and save remaining edits.
4. Call the vehicle update, then the transporter update.
5. Refresh the form.

**Refused when**

- The dialog requires a place of change, state and reason for a vehicle change, a vehicle number for Road or Ship, a receipt number for Rail, Air or Ship, a remark when the reason is Others, and a transporter ID on the transporter page.

**Edge cases**

- If the vehicle call succeeds and the transporter call fails, the vehicle change remains.
- The transporter ID is prefilled only when the saved one has 15 characters.

**Evidence** [e_waybill_actions.js L858–933](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L858-L933) `<module>`; [e_waybill_actions.js L960–970](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L960-L970) `<module>`; [e_waybill_actions.js L1000–1012](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1000-L1012) `<module>`; [e_waybill_actions.js L1032–1058](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1032-L1058) `<module>`; [e_waybill_actions.js L1515–1538](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1515-L1538) `<module>`; [e_waybill.py L443–446](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L443-L446) `update_vehicle_info`

---

<a id="i-einv-ewb-485"></a>

### I-EINV-EWB-485 · Extension dialog: extend now or schedule

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The extension dialog opens only when the loaded waybill has a validity time. Extend is enabled only when the current time is strictly between eight hours before and eight hours after that time; otherwise it is disabled and a Schedule action is offered. The scheduled time shown and sent is one hour after expiry, although the server job runs on its own daily timetable ([I-EINV-EWB-280](/kb/rules/i-einv-ewb-3/#i-einv-ewb-280)). Defaults are the destination address for current place, PIN and state, the document distance as remaining distance, consignment status In Movement, and the refresh choice from `fetch_e_waybill_data`. For In Transit the transit type is preset to Road for road mode and Others otherwise, and address lines are required.

**Conditions**

- A validity time is present in the loaded waybill information.

**Refused when**

- The dialog requires remaining distance, consignment status, current place, PIN, state and reason, plus a remark for reason Others.
- In Movement requires the mode, a vehicle number for Road and a receipt number for Rail, Air or Ship.

**Edge cases**

- An already scheduled extension shows a notice and refills the dialog from the stored data of the log.

**Evidence** [e_waybill_actions.js L1060–1066](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1060-L1066) `<module>`; [e_waybill_actions.js L1087–1139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1087-L1139) `<module>`; [e_waybill_actions.js L1144–1210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1144-L1210) `<module>`; [e_waybill_actions.js L1210–1246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1210-L1246) `<module>`; [e_waybill_actions.js L1339–1346](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1339-L1346) `<module>`; [e_waybill_actions.js L1445–1450](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1445-L1450) `<module>`; [e_waybill.py L615–626](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L615-L626) `extend_validity`; [e_waybill.py L715–722](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L715-L722) `schedule_ewaybill_for_extension`

---

<a id="i-einv-ewb-486"></a>

### I-EINV-EWB-486 · Confirmation before cancelling a document with a waybill

`validation` · trigger `client: before_cancel and cancelling workflow actions` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Before a document with a waybill and no `irn` is cancelled from the form or by a cancelling workflow action, the browser asks how to treat the waybill. If the API is not usable or one day has passed since creation, it warns that the waybill cannot be cancelled and asks whether to continue. If `auto_cancel_e_waybill` is on it proceeds without asking, leaving cancellation to the server automation. Otherwise it opens the cancel dialog, where the user may cancel on the portal first, choose to cancel the document only, or close the dialog, which stops the document cancellation. A failed portal call keeps the dialog open.

**Conditions**

- The document has a waybill. A document with an `irn` is handled by the e-invoice confirmation instead.

**Settings**

- GST Settings `auto_cancel_e_waybill` skips the question; `reason_for_e_waybill_cancellation` presets the reason, falling back to Data Entry Mistake.

**Refused when**

- A remark is required when the reason is Others.

**Evidence** [e_waybill_actions.js L708–783](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L708-L783) `<module>`; [e_waybill_actions.js L827–840](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L827-L840) `<module>`; [e_waybill_actions.js L1541–1562](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1541-L1562) `<module>`; [e_waybill.py L381–386](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L381-L386) `cancel_e_waybill`

---

<a id="i-einv-ewb-487"></a>

### I-EINV-EWB-487 · Manual and fetch dialogs

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Mark as Generated requires the waybill number, its date and time, and the validity end. Fetch if Generated sends a date that defaults to today to the server matching service. Mark as Cancelled requires the reason and a cancellation date and time that defaults to now.

**Edge cases**

- The validity end is mandatory only in the browser; the server method passes through whatever it receives.

**Evidence** [e_waybill_actions.js L625–697](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L625-L697) `<module>`; [e_waybill_actions.js L785–815](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L785-L815) `<module>`; [e_waybill.py L881–886](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L881-L886) `mark_e_waybill_as_generated`

---

<a id="i-einv-ewb-488"></a>

### I-EINV-EWB-488 · Sales Invoice list bulk waybill actions

`permission` · trigger `client` · applies to Sales Invoice · India-specific · confidence high

The Sales Invoice list adds bulk actions only for users with submit permission. With `enable_e_waybill` on it offers the offline JSON download, bulk transporter update and queued generation; bulk printing is offered to users who may print the waybill log, independently of that switch. Transporter update accepts draft and submitted selections, and the other three waybill actions accept only submitted ones. When some selected rows have another status the user is asked whether to continue without them, and when none qualifies the action is refused.

**Settings**

- GST Settings `enable_e_waybill` controls three of the four actions.

**Refused when**

- The action is refused when no selected document has an allowed status.
- The queued generation endpoint refuses when the API or waybills are disabled.

**Evidence** [sales_invoice_list.js L9–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice_list.js#L9-L38) `<module>`; [sales_invoice_list.js L40–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice_list.js#L40-L47) `<module>`; [sales_invoice_list.js L158–194](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice_list.js#L158-L194) `<module>`; [e_waybill.py L123–134](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L123-L134) `enqueue_bulk_e_waybill_generation`

---

<a id="i-einv-ewb-489"></a>

### I-EINV-EWB-489 · Queued bulk generation shares one time limit

`automation` · trigger `api:india_compliance.gst_india.utils.e_waybill.enqueue_bulk_e_waybill_generation; client list action` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Queuing bulk generation does not load or check any individual document: only type-level submit permission, API access and `enable_e_waybill` are tested, and document-level permission is checked later in the worker. One background job on the long queue serves the whole selection, and its time limit is the number of names times 240 seconds, so slow documents use up the allowance of the others.

**Refused when**

- The request is refused when API access is not enabled or `enable_e_waybill` is off.

**Edge cases**

- No test of document status or an existing waybill is made at queue time.

**Evidence** [e_waybill.py L128–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L128-L143) `enqueue_bulk_e_waybill_generation`; [e_waybill.py L152–155](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L152-L155) `generate_e_waybills`

---

<a id="i-einv-ewb-490"></a>

### I-EINV-EWB-490 · Missing address warning above threshold

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Purchase Receipt · India-specific · confidence high

After a save the browser warns that a party address is needed for a waybill when the address is missing, the document passes the browser applicability check and the absolute `base_grand_total` reaches the server threshold. Sales Invoice tests `customer_address` and stays silent for returns and debit notes. Purchase Invoice and Purchase Receipt test `supplier_address` and warn only for an Unregistered supplier or a return. The warning does not block the save.

**Conditions**

- The party address is empty.
- For purchases the supplier category is Unregistered or the document is a return.
- The threshold lookup returned a value that the absolute total reaches.

**Steps**

1. Skip when the address is present or the document type condition excludes it.
2. Run the browser applicability check.
3. Ask the server for the threshold and compare the absolute total, with equality counting.
4. Show the warning.

**Settings**

- The limit comes from the default or state-wise threshold in [I-EINV-EWB-337](/kb/rules/i-einv-ewb-3/#i-einv-ewb-337) to [I-EINV-EWB-339](/kb/rules/i-einv-ewb-3/#i-einv-ewb-339).

**Edge cases**

- A state exempt from intrastate waybills returns no value, which the browser treats as infinite, so no warning appears.

**Evidence** [e_waybill.py L2029–2033](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2029-L2033) `get_e_waybill_threshold`; [e_waybill_actions.js L1294–1314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1294-L1314) `<module>`; [sales_invoice.js L36–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice.js#L36-L53) `<module>`; [purchase_invoice.js L43–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L43-L59) `<module>`; [purchase_receipt.js L26–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_receipt.js#L26-L42) `<module>`

---
