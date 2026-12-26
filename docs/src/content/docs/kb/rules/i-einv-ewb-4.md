---
title: "I-EINV-EWB: rules 361 to 461"
description: "Rule catalogue for E-invoice, e-way bill, GSTIN and PAN checks and the government API clients, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [E-invoice, e-way bill, GSTIN and PAN checks and the government API clients](/kb/india-gst/i-einv-ewb/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-einv-ewb-361"></a>

### I-EINV-EWB-361 · GST Settings fields from nic_public_key

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `nic_public_key` has type Code and is hidden. `enable_e_waybill_from_pr` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on. `enable_auto_reconciliation` has type Check. It defaults to `0`. `purchase_reconciliation_tab` has type Tab Break. It is visible when API access is active. The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch. The automatic reconciliation switch belongs to the purchase reconciliation tab.

**Conditions**

- `enable_e_waybill_from_pr` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on.
- `purchase_reconciliation_tab` has type Tab Break. It is visible when API access is active.
- The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch.

**Settings**

- `nic_public_key` has type Code and is hidden.
- `enable_e_waybill_from_pr` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on.
- `enable_auto_reconciliation` has type Check. It defaults to `0`.
- `purchase_reconciliation_tab` has type Tab Break. It is visible when API access is active.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L432–464](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L432-L464) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`; [gst_settings.json L77–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L77-L79) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-362"></a>

### I-EINV-EWB-362 · GST Settings fields from auto_reconciliation_days_section

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `auto_reconciliation_days_section` has type Section Break. It is visible when `enable_auto_reconciliation` is on. `inward_supply_period` has type Int. It defaults to `2`. It is visible when `enable_auto_reconciliation` is on. `reconcile_on_monday` has type Check. It defaults to `0`. `reconcile_on_friday` has type Check. It defaults to `1`.

**Conditions**

- `auto_reconciliation_days_section` has type Section Break. It is visible when `enable_auto_reconciliation` is on.
- `inward_supply_period` has type Int. It defaults to `2`. It is visible when `enable_auto_reconciliation` is on.

**Settings**

- `auto_reconciliation_days_section` has type Section Break. It is visible when `enable_auto_reconciliation` is on.
- `inward_supply_period` has type Int. It defaults to `2`. It is visible when `enable_auto_reconciliation` is on.
- `reconcile_on_monday` has type Check. It defaults to `0`.
- `reconcile_on_friday` has type Check. It defaults to `1`.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L465–502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L465-L502) `<module>`

---

<a id="i-einv-ewb-363"></a>

### I-EINV-EWB-363 · GST Settings fields from reconcile_on_tuesday

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `reconcile_on_tuesday` has type Check. It defaults to `1`. `reconcile_on_saturday` has type Check. It defaults to `0`. `reconcile_on_wednesday` has type Check. It defaults to `0`. `reconcile_on_sunday` has type Check. It defaults to `0`.

**Settings**

- `reconcile_on_tuesday` has type Check. It defaults to `1`.
- `reconcile_on_saturday` has type Check. It defaults to `0`.
- `reconcile_on_wednesday` has type Check. It defaults to `0`.
- `reconcile_on_sunday` has type Check. It defaults to `0`.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L503–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L503-L526) `<module>`

---

<a id="i-einv-ewb-364"></a>

### I-EINV-EWB-364 · GST Settings fields from reconcile_on_thursday

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `reconcile_on_thursday` has type Check. It defaults to `0`. `enable_retry_einv_ewb_generation` has type Check. It defaults to `0`. It is visible when API access is active. `is_retry_einv_ewb_generation_pending` has type Check and is hidden. It defaults to `0`. `enable_sales_through_ecommerce_operators` has type Check. It defaults to `0`. The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch.

**Conditions**

- `enable_retry_einv_ewb_generation` has type Check. It defaults to `0`. It is visible when API access is active.
- The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch.

**Settings**

- `reconcile_on_thursday` has type Check. It defaults to `0`.
- `enable_retry_einv_ewb_generation` has type Check. It defaults to `0`. It is visible when API access is active.
- `is_retry_einv_ewb_generation_pending` has type Check and is hidden. It defaults to `0`.
- `enable_sales_through_ecommerce_operators` has type Check. It defaults to `0`.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L527–553](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L527-L553) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

---

<a id="i-einv-ewb-365"></a>

### I-EINV-EWB-365 · GST Settings fields from role_allowed_to_modify

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `role_allowed_to_modify` has type Link (Role). It is visible when `restrict_changes_after_gstr_1` is on. `restrict_changes_after_gstr_1` has type Check. It defaults to `0`. It is visible when API access is active. `enable_e_waybill_for_sc` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on. `enable_e_waybill_from_asset_movement` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on. The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch.

**Conditions**

- `role_allowed_to_modify` has type Link (Role). It is visible when `restrict_changes_after_gstr_1` is on.
- `restrict_changes_after_gstr_1` has type Check. It defaults to `0`. It is visible when API access is active.
- `enable_e_waybill_for_sc` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on.
- `enable_e_waybill_from_asset_movement` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on.
- The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch.

**Settings**

- `role_allowed_to_modify` has type Link (Role). It is visible when `restrict_changes_after_gstr_1` is on.
- `restrict_changes_after_gstr_1` has type Check. It defaults to `0`. It is visible when API access is active.
- `enable_e_waybill_for_sc` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on.
- `enable_e_waybill_from_asset_movement` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L563–591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L563-L591) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

---

<a id="i-einv-ewb-366"></a>

### I-EINV-EWB-366 · GST Settings fields from fetch_e_invoice_details_from_gst_portal

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `fetch_e_invoice_details_from_gst_portal` has type Check. It defaults to `1`. It is visible when `enable_e_invoice` is on. `auto_cancel_e_waybill` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on. It is read-only when `enable_e_invoice` is on. `auto_cancel_e_invoice` has type Check. It defaults to `0`. It is visible when `enable_e_invoice` is on. `reason_for_e_waybill_cancellation` has type Select. Its choices are `Duplicate`, `Order Cancelled`, `Data Entry Mistake`. It defaults to `Data Entry Mistake`. It is visible when `enable_e_waybill` is on. It is required when `auto_cancel_e_waybill` is on. It is read-only when `enable_e_invoice` is on.

**Conditions**

- `fetch_e_invoice_details_from_gst_portal` has type Check. It defaults to `1`. It is visible when `enable_e_invoice` is on.
- `auto_cancel_e_waybill` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on. It is read-only when `enable_e_invoice` is on.
- `auto_cancel_e_invoice` has type Check. It defaults to `0`. It is visible when `enable_e_invoice` is on.
- `reason_for_e_waybill_cancellation` has type Select. Its choices are `Duplicate`, `Order Cancelled`, `Data Entry Mistake`. It defaults to `Data Entry Mistake`. It is visible when `enable_e_waybill` is on. It is required when `auto_cancel_e_waybill` is on. It is read-only when `enable_e_invoice` is on.

**Settings**

- `fetch_e_invoice_details_from_gst_portal` has type Check. It defaults to `1`. It is visible when `enable_e_invoice` is on.
- `auto_cancel_e_waybill` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on. It is read-only when `enable_e_invoice` is on.
- `auto_cancel_e_invoice` has type Check. It defaults to `0`. It is visible when `enable_e_invoice` is on.
- `reason_for_e_waybill_cancellation` has type Select. Its choices are `Duplicate`, `Order Cancelled`, `Data Entry Mistake`. It defaults to `Data Entry Mistake`. It is visible when `enable_e_waybill` is on. It is required when `auto_cancel_e_waybill` is on. It is read-only when `enable_e_invoice` is on.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L592–626](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L592-L626) `<module>`

---

<a id="i-einv-ewb-367"></a>

### I-EINV-EWB-367 · GST Settings fields from reason_for_e_invoice_cancellation

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `reason_for_e_invoice_cancellation` has type Select. Its choices are `Duplicate`, `Order Cancelled`, `Data Entry Mistake`. It defaults to `Data Entry Mistake`. It is visible when `enable_e_invoice` is on. It is required when `auto_cancel_e_invoice` is on. `compare_unfiled_data` has type Check. It defaults to `1`. It is visible when API access is active and `enable_gstr_1_api` is on. `enable_gstr_1_api` has type Check. It defaults to `0`. It is visible when API access is active. `restrict_cancel_if_e_invoice_final` has type Check. It defaults to `0`. It is visible when `enable_e_invoice` is on. The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch.

**Conditions**

- `reason_for_e_invoice_cancellation` has type Select. Its choices are `Duplicate`, `Order Cancelled`, `Data Entry Mistake`. It defaults to `Data Entry Mistake`. It is visible when `enable_e_invoice` is on. It is required when `auto_cancel_e_invoice` is on.
- `compare_unfiled_data` has type Check. It defaults to `1`. It is visible when API access is active and `enable_gstr_1_api` is on.
- `enable_gstr_1_api` has type Check. It defaults to `0`. It is visible when API access is active.
- `restrict_cancel_if_e_invoice_final` has type Check. It defaults to `0`. It is visible when `enable_e_invoice` is on.
- The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch.

**Settings**

- `reason_for_e_invoice_cancellation` has type Select. Its choices are `Duplicate`, `Order Cancelled`, `Data Entry Mistake`. It defaults to `Data Entry Mistake`. It is visible when `enable_e_invoice` is on. It is required when `auto_cancel_e_invoice` is on.
- `compare_unfiled_data` has type Check. It defaults to `1`. It is visible when API access is active and `enable_gstr_1_api` is on.
- `enable_gstr_1_api` has type Check. It defaults to `0`. It is visible when API access is active.
- `restrict_cancel_if_e_invoice_final` has type Check. It defaults to `0`. It is visible when `enable_e_invoice` is on.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L627–659](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L627-L659) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

---

<a id="i-einv-ewb-368"></a>

### I-EINV-EWB-368 · GST Settings fields from e_invoice_reporting_time_limit_days

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `e_invoice_reporting_time_limit_days` has type Int. It defaults to `30`. It is visible when `enable_e_invoice` is on. `use_fallback_for_nic` has type Check. It defaults to `1`. It is visible when API access is active. `section_break_qtlk` has type Section Break. It is visible when API access is active and `enable_e_waybill` is on. `e_waybill_threshold_for_intrastate` has type Table (State-wise e-Waybill Threshold). The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch. Both the general threshold and the state table belong to this section.

**Conditions**

- `e_invoice_reporting_time_limit_days` has type Int. It defaults to `30`. It is visible when `enable_e_invoice` is on.
- `use_fallback_for_nic` has type Check. It defaults to `1`. It is visible when API access is active.
- `section_break_qtlk` has type Section Break. It is visible when API access is active and `enable_e_waybill` is on.
- The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch.

**Settings**

- `e_invoice_reporting_time_limit_days` has type Int. It defaults to `30`. It is visible when `enable_e_invoice` is on.
- `use_fallback_for_nic` has type Check. It defaults to `1`. It is visible when API access is active.
- `section_break_qtlk` has type Section Break. It is visible when API access is active and `enable_e_waybill` is on.
- `e_waybill_threshold_for_intrastate` has type Table (State-wise e-Waybill Threshold).

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L660–686](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L660-L686) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`; [gst_settings.json L43–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L43-L45) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-369"></a>

### I-EINV-EWB-369 · GST Settings fields from nil_exempt_e_invoice_treatment

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `nil_exempt_e_invoice_treatment` has type Select. Its choices are `Do Not Generate`, `Generate with Other Charges`, `Generate with Taxable Values`. It defaults to `Do Not Generate`. It is visible when `enable_e_invoice` is on.

**Conditions**

- `nil_exempt_e_invoice_treatment` has type Select. Its choices are `Do Not Generate`, `Generate with Other Charges`, `Generate with Taxable Values`. It defaults to `Do Not Generate`. It is visible when `enable_e_invoice` is on.

**Settings**

- `nil_exempt_e_invoice_treatment` has type Select. Its choices are `Do Not Generate`, `Generate with Other Charges`, `Generate with Taxable Values`. It defaults to `Do Not Generate`. It is visible when `enable_e_invoice` is on.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L687–694](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L687-L694) `<module>`

---

<a id="i-einv-ewb-370"></a>

### I-EINV-EWB-370 · GSTIN identity

`data-model` · trigger `called-by:DocType` · applies to GSTIN · India-specific · confidence high

GSTIN is a standalone document without submission. Its name comes from `gstin`. It displays `gstin` as its title.

**Conditions**

- GSTIN is a standalone document without submission.

**Evidence** [gstin.py L25–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L25-L25) `<module>`; [gstin.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.json#L1-L8) `<module>`; [gstin.json L100–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.json#L100-L142) `<module>`

---

<a id="i-einv-ewb-371"></a>

### I-EINV-EWB-371 · GSTIN access

`permission` · trigger `called-by:DocType` · applies to GSTIN · India-specific · confidence high

The GSTIN schema grants permissions by role. Users with the System Manager or Accounts Manager role receive the following rights — email, export, print, read, report, share. Users with the Accounts User role receive the following rights — export, read, report.

**Conditions**

- Users with the System Manager or Accounts Manager role receive the following rights — email, export, print, read, report, share.
- Users with the Accounts User role receive the following rights — export, read, report.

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

**Conditions**

- GSTR Action is a child table without submission.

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

PAN is a standalone document without submission. Its name comes from `pan`.

**Conditions**

- PAN is a standalone document without submission.

**Evidence** [pan.py L39–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.py#L39-L39) `<module>`; [pan.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.json#L1-L8) `<module>`; [pan.json L36–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.json#L36-L75) `<module>`

---

<a id="i-einv-ewb-380"></a>

### I-EINV-EWB-380 · PAN access

`permission` · trigger `called-by:DocType` · applies to PAN · India-specific · confidence high

The PAN schema grants permissions by role. Users with the System Manager role receive the following rights — delete, export, read, report, share. Users with the Accounts Manager or Accounts User role receive the following rights — export, read, report, share.

**Conditions**

- Users with the System Manager role receive the following rights — delete, export, read, report, share.
- Users with the Accounts Manager or Accounts User role receive the following rights — export, read, report, share.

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

**Conditions**

- Turnover Record is a standalone document without submission.

**Evidence** [turnover_record.py L16–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L16-L16) `<module>`; [turnover_record.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.json#L1-L8) `<module>`; [turnover_record.json L100–148](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.json#L100-L148) `<module>`

---

<a id="i-einv-ewb-383"></a>

### I-EINV-EWB-383 · Turnover Record access

`permission` · trigger `called-by:DocType` · applies to Turnover Record · India-specific · confidence high

The Turnover Record schema grants permissions by role. Users with the Accounts User role receive the following rights — create, read, report, write. Users with the Accounts Manager role receive the following rights — create, delete, email, export, print, read, report, share, write. Users with the Auditor role receive the following rights — email, export, print, read, report.

**Conditions**

- Users with the Accounts User role receive the following rights — create, read, report, write.
- Users with the Accounts Manager role receive the following rights — create, delete, email, export, print, read, report, share, write.
- Users with the Auditor role receive the following rights — email, export, print, read, report.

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

e-Invoice Log is a standalone document without submission. Its name comes from `irn`. It displays `reference_name` as its title. Sales Invoice and Purchase Invoice link to the log through `irn`.

**Conditions**

- e-Invoice Log is a standalone document without submission.

**Evidence** [e_invoice_log.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.py#L8-L8) `<module>`; [e_invoice_log.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.json#L1-L8) `<module>`; [e_invoice_log.json L142–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.json#L142-L180) `<module>`; [e_invoice_log.json L138–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.json#L138-L147) `<module>`

---

<a id="i-einv-ewb-387"></a>

### I-EINV-EWB-387 · e-Invoice Log access

`permission` · trigger `called-by:DocType` · applies to e-Invoice Log · India-specific · confidence high

The e-Invoice Log schema grants permissions by role. Users with the Accounts Manager or Accounts User role receive the following rights — delete, email, export, print, read, report, share.

**Conditions**

- Users with the Accounts Manager or Accounts User role receive the following rights — delete, email, export, print, read, report, share.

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

**Conditions**

- `cancellation_details_section` has type Section Break. It is visible when `is_cancelled` is on.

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

e-Waybill Log is a standalone document without submission. Its name comes from `e_waybill_number`. The schema permits renaming. It tracks changes. It displays `reference_name` as its title. Sales Invoice links to the log through `ewaybill`.

**Conditions**

- e-Waybill Log is a standalone document without submission.

**Evidence** [e_waybill_log.py L12–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.py#L12-L12) `<module>`; [e_waybill_log.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L1-L8) `<module>`; [e_waybill_log.json L176–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L176-L237) `<module>`; [e_waybill_log.json L176–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L176-L181) `<module>`

---

<a id="i-einv-ewb-393"></a>

### I-EINV-EWB-393 · e-Waybill Log access

`permission` · trigger `called-by:DocType` · applies to e-Waybill Log · India-specific · confidence high

The e-Waybill Log schema grants permissions by role. Users with the Accounts Manager or Accounts User role receive the following rights — delete, email, export, print, read, report, share. Users with the Stock Manager or Stock User role receive the following rights on their own records — delete, email, export, print, read, report, share.

**Conditions**

- Users with the Accounts Manager or Accounts User role receive the following rights — delete, email, export, print, read, report, share.
- Users with the Stock Manager or Stock User role receive the following rights on their own records — delete, email, export, print, read, report, share.

**Evidence** [e_waybill_log.py L12–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.py#L12-L12) `<module>`; [e_waybill_log.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L1-L8) `<module>`; [e_waybill_log.json L176–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L176-L237) `<module>`

---

<a id="i-einv-ewb-394"></a>

### I-EINV-EWB-394 · e-Waybill Log fields from e_waybill_number

`data-model` · trigger `called-by:DocType` · applies to e-Waybill Log · India-specific · confidence high

These e-Waybill Log fields are optional unless marked required. `e_waybill_number` has type Data and is unique, read-only. `valid_upto` has type Datetime and is read-only. `section_break1` has type Section Break. It is visible when `is_cancelled` is set. `is_cancelled` has type Check and is read-only. It defaults to `0`.

**Conditions**

- `section_break1` has type Section Break. It is visible when `is_cancelled` is set.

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

**Conditions**

- `extension_details_section` has type Section Break and is read-only. It is visible when `extension_scheduled` is set.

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

Beyond base checks the browser requires `enable_e_waybill_from_dn` for delivery, `enable_e_waybill_from_pi` for purchase invoices, `enable_e_waybill_from_pr` for purchase receipts and `enable_e_waybill_for_sc` for subcontracting receipts, including for API access. Sales and delivery need customer address and purchases and subcontracting receipts need supplier address. Non-return purchase invoices prefer a populated `bill_no` over name.

**Conditions**

- Beyond base checks the browser requires `enable_e_waybill_from_dn` for delivery, `enable_e_waybill_from_pi` for purchase invoices, `enable_e_waybill_from_pr` for purchase receipts and `enable_e_waybill_for_sc` for subcontracting receipts, including for API access.
- A missing party address prevents generation and can display the missing field.

**Settings**

- GST Settings — Beyond base checks the browser requires `enable_e_waybill_from_dn` for delivery, `enable_e_waybill_from_pi` for purchase invoices, `enable_e_waybill_from_pr` for purchase receipts and `enable_e_waybill_for_sc` for subcontracting receipts, including for API access.

**Refused when**

- A missing party address prevents generation and can display the missing field.
- Equal company and supplier registrations also block Purchase Receipt with an optional warning.

**Evidence** [e_waybill.py L1416–1422](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1416-L1422) `EWaybillData.validate_applicability`; [e_waybill_applicability.js L96–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L96-L201) `<module>`; [e_waybill_applicability.js L341–366](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L341-L366) `<module>`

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

**Evidence** [e_waybill.py L1416–1422](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1416-L1422) `EWaybillData.validate_applicability`; [e_waybill_applicability.js L278–339](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L278-L339) `<module>`; [e_waybill_applicability.js L40–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L40-L94) `<module>`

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

Codes 201 through 207 concern supply, subtype, their compatibility, document type, document compatibility, invoice number and date respectively. Codes 208 through 215 identify sender then consignee registration, address, postal and state defects in that order. Codes 216 through 226 concern HSN, unit, local and interstate rates, mode, distance, carrier, transport number, date, vehicle format and both movement identifiers missing. Codes 227 through 236 indicate missing user GSTIN, user ID, sender name, sender place, recipient name, recipient place, items, total and local or interstate rates respectively. Codes 237 through 240 cover client credentials, token, action and issuance failure. The formatter trims codes, prefixes each code and description with an HTML break and echoes unknown codes as their own descriptions.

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

Codes 627 through 633 mark negative line total, invoice total, integrated, central, state, cess and fixed cess respectively. Codes 634 through 638 concern oversize mode, carrier Part B conflict, Part B authority, extension conflict and missing mode. Codes 640 through 644 cover missing total, outward and inward SEZ billing states and regular dispatch and destination state mismatches. Codes 645 through 652 address multiple-vehicle conflict or authority, `RFID` insertion, incompatible consolidation, carrier consolidation conflict or authority and two missing process dates. Codes 654 through 659 concern common enrolment restrictions on generation or transport, state jurisdiction, a four-day wait, rate limiting and required remarks. The formatter trims codes, prefixes each code and description with an HTML break and echoes unknown codes as their own descriptions.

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

<a id="i-einv-ewb-422"></a>

### I-EINV-EWB-422 · Duplicate buyer identification

`validation` · trigger `called-by:verify_e_invoice_details` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

For a duplicate invoice the verifier decodes the prior signed payload without signature verification. A buyer registration mismatch is described using the `billing_address_gstin` field label for sales or the `company_gstin` label for purchases. It includes the previous registration only on mismatch. The label comes from the document metadata for the billing destination mapped to its registration field.

**Conditions**

- For a duplicate invoice the verifier decodes the prior signed payload without signature verification.
- A buyer registration mismatch is described using the `billing_address_gstin` field label for sales or the `company_gstin` label for purchases.
- It includes the previous registration only on mismatch.

**Evidence** [e_invoice.py L341–351](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L341-L351) `verify_e_invoice_details`; [e_waybill.py L20–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L20-L32) `<module>`; [e_waybill.py L51–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L51-L58) `<module>`; [e_waybill.py L41–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L41-L49) `<module>`; [e_invoice.py L350–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L350-L353) `verify_e_invoice_details`

**Tests cited** `TestEInvoice.test_e_invoice_for_duplicate_irn`, `TestPurchaseInvoiceEInvoice.test_duplicate_irn_for_purchase_invoice`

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

On submitted Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement or Subcontracting Receipt subject to GST validation, check existing transporter, GST transporter ID, receipt number and date, vehicle number, distance, mode and vehicle type fields. Skip unchanged records. With no linked waybill, leave an absent transporter ID alone. Trim and uppercase a populated ID and store it only if it has 15 characters, without checking its checksum. With a linked waybill reject ordinary edits. Both portal actions require submit access. Vehicle update strips spaces from the vehicle number and writes transport details and requests versioning before the call, while carrier update calls the portal before writing local details and requesting versioning.

**Conditions**

- The ordinary edit guard requires status one, a supported type and at least one changed existing transport field.
- Opening entries and companies outside the registration test of [I-EINV-EWB-439](/kb/rules/i-einv-ewb-4/#i-einv-ewb-439) are skipped.
- The two portal actions load independently with submit permission.

**Steps**

1. On submitted Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement or Subcontracting Receipt subject to GST validation, check existing transporter, GST transporter ID, receipt number and date, vehicle number, distance, mode and vehicle type fields.
2. Skip unchanged records.
3. With no linked waybill, leave an absent transporter ID alone. Trim and uppercase a populated ID and store it only if it has 15 characters, without checking its checksum.
4. With a linked waybill reject ordinary edits.
5. Both portal actions require submit access.
6. Vehicle update strips spaces from the vehicle number and writes transport details and requests versioning before the call, while carrier update calls the portal before writing local details and requesting versioning.

**Refused when**

- If a waybill already exists, ordinary transport changes are blocked and the user is directed to the portal-aware vehicle or transporter action.
- Without a waybill a truthy ID of incorrect normalized length is refused, including an ID consisting entirely of spaces.
- A caller lacking submit permission cannot perform either portal update.

**Porting notes**

- Version requests are subject to the framework guards in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Evidence** [e_waybill.py L443–472](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L443-L472) `update_vehicle_info`; [e_waybill.py L568–576](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L568-L576) `update_transporter`; [transaction.py L2135–2157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2135-L2157) `<module>`; [__init__.py L43–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L43-L52) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `<module>`; [transaction.py L2032–2034](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2032-L2034) `<module>`; [__init__.py L88–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L88-L93) `<module>`; [transaction.py L1698–1704](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1698-L1704) `<module>`; [__init__.py L379–414](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L379-L414) `<module>`; [e_waybill.py L578–590](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L578-L590) `update_transporter`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [hooks.py L169–175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L169-L175) `<module>`; [hooks.py L189–195](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L189-L195) `<module>`; [hooks.py L228–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L228-L231) `<module>`; [hooks.py L258–261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L258-L261) `<module>`; [hooks.py L271–275](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L271-L275) `<module>`; [hooks.py L293–300](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L293-L300) `<module>`; [hooks.py L308–317](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L308-L317) `<module>`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`

**Tests cited** `TestEWaybill.test_update_vehicle_info`, `TestEWaybill.test_update_transporter`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-428"></a>

### I-EINV-EWB-428 · Late shipping details

`validation` · trigger `before_update_after_submit` · applies to Sales Invoice · India-specific · confidence high

If GST checks apply, changing `port_code`, `shipping_bill_number` or `shipping_bill_date` invokes the filed-period validator with the update action. Unchanged shipping details bypass it. This shipping-specific hook does not block an edit merely because an IRN exists.

**Conditions**

- If GST checks apply, changing `port_code`, `shipping_bill_number` or `shipping_bill_date` invokes the filed-period validator with the update action.

**Refused when**

- A protected filed period blocks the update and reports the filing cutoff.

**Edge cases**

- Unchanged shipping details bypass it.

**Evidence** [e_invoice.py L1228–1244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1228-L1244) `EInvoiceData.get_export_details`; [hooks.py L271–275](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L271-L275) `<module>`; [sales_invoice.py L188–195](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L188-L195) `<module>`; [transaction.py L679–686](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L679-L686) `<module>`; [gst_settings.py L640–674](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L640-L674) `restrict_gstr_1_transaction_for`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `<module>`; [transaction.py L2032–2034](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2032-L2034) `<module>`; [__init__.py L88–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L88-L93) `<module>`

**Tests cited** `TestEInvoice.test_invoice_update_after_submit`

---

<a id="i-einv-ewb-429"></a>

### I-EINV-EWB-429 · Repeat credential writes

`state` · trigger `called-by:StandardAuth._decrypt_session_key` · applies to NIC authentication · India-specific · confidence high

A standard login writes every truthy returned token and each supplied decrypted session key in Base64 with its new six-hour expiry, even on a repeat value. It selects the combined invoice and waybill credential by company GSTIN and username, then clears cached GST Settings. With neither value populated it performs neither operation.

**Conditions**

- A dictionary containing the token key selects login processing. A write requires a truthy token or encrypted session key.

**Steps**

1. A standard login writes every truthy returned token and each supplied decrypted session key in Base64 with its new six-hour expiry, even on a repeat value.
2. It selects the combined invoice and waybill credential by company GSTIN and username, then clears cached GST Settings.
3. With neither value populated it performs neither operation.

**Evidence** [auth.py L105–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L105-L115) `StandardAuth._decrypt_response`; [auth.py L117–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/auth.py#L117-L147) `StandardAuth._decrypt_session_key`

**Tests cited** `TestStandardAuth.test_auth_response_decryption`

---

<a id="i-einv-ewb-430"></a>

### I-EINV-EWB-430 · Preserve transaction context during refresh

`automation` · trigger `called-by:get_and_validate_gstin_status` · applies to GSTIN · India-specific · confidence high

When a registration needs refreshing, the short after-commit job receives both GSTIN and the original document. After a successful save the worker derives the callback date from transaction date, falling back to posting date. A missing date makes the non-strict validator return immediately.

**Conditions**

- A GSTIN is supplied and the backend refresh policy returns true.
- The callback requires a saved record and a date to validate.

**Steps**

1. When a registration needs refreshing, the short after-commit job receives both GSTIN and the original document.
2. After a successful save the worker derives the callback date from transaction date, falling back to posting date.
3. A missing date makes the non-strict validator return immediately.

**Evidence** [gstin.py L120–153](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L120-L153) `get_and_validate_gstin_status`; [gstin.py L103–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L103-L114) `create_or_update_gstin_status`; [gstin.py L184–186](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L184-L186) `validate_gstin_status`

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

<a id="i-einv-ewb-434"></a>

### I-EINV-EWB-434 · Default sandbox marker on manual linkage

`defaulting` · trigger `called-by:log_and_process_e_invoice_generation` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Invoice logging defaults the sandbox marker to false. Manual generation passes a success message and no sandbox argument, so its log receives false irrespective of account configuration.

**Conditions**

- The caller omits the sandbox argument, as in manual linkage.

**Evidence** [e_invoice.py L379–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L379-L379) `log_and_process_e_invoice_generation`; [e_invoice.py L399–412](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L399-L412) `log_and_process_e_invoice_generation`; [e_invoice.py L479–479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L479-L479) `<module>`; [e_invoice.py L480–494](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L480-L494) `mark_e_invoice_as_generated`

**Tests cited** `TestEInvoice.test_mark_e_invoice_as_generated`

---

<a id="i-einv-ewb-435"></a>

### I-EINV-EWB-435 · Decoded invoice absent

`state` · trigger `called-by:log_and_process_e_invoice_generation` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Without a truthy signed invoice the generation processor skips token decoding but still includes a null decoded invoice field in the log update. This can replace earlier decoded content on a reused log.

**Conditions**

- The generation result has no signed invoice or an empty one.

**Steps**

1. Without a truthy signed invoice the generation processor skips token decoding but still includes a null decoded invoice field in the log update.
2. This can replace earlier decoded content on a reused log.

**Evidence** [e_invoice.py L392–412](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L392-L412) `log_and_process_e_invoice_generation`; [e_invoice.py L518–530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L518-L530) `log_e_invoice`

**Tests cited** `TestEInvoice.test_mark_e_invoice_as_generated`

---

<a id="i-einv-ewb-436"></a>

### I-EINV-EWB-436 · Acknowledgement time interpretation

`state` · trigger `called-by:log_and_process_e_invoice_generation` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The generation log leaves absent acknowledgement time null. Otherwise it parses without a day-first preference and propagates malformed input. In the India system zone it removes zone information. Elsewhere it treats the parsed time as Indian local time, converts to the system zone and drops zone information.

**Conditions**

- A truthy acknowledgement time requires parsing. Only a different system zone needs conversion from Indian time.

**Steps**

1. The generation log leaves absent acknowledgement time null.
2. Otherwise it parses without a day-first preference and propagates malformed input.
3. In the India system zone it removes zone information.
4. Elsewhere it treats the parsed time as Indian local time, converts to the system zone and drops zone information.

**Refused when**

- An invalid timestamp raises the parser error rather than supplying a time.

**Evidence** [e_invoice.py L399–410](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L399-L410) `log_and_process_e_invoice_generation`; [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `<module>`; [__init__.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L6) `<module>`

**Tests cited** `TestEInvoice.test_mark_e_invoice_as_generated`

---

<a id="i-einv-ewb-437"></a>

### I-EINV-EWB-437 · Return invoice alert delivery

`integration` · trigger `called-by:log_and_process_e_invoice_generation` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

After any linked waybill processing the invoice processor returns the notification result. It requests a green alert using a truthy caller message or the default success text. Bulk mode suppresses the message. Document delivery still follows [I-EINV-EWB-401](/kb/rules/i-einv-ewb-4/#i-einv-ewb-401).

**Conditions**

- Processing reaches notification with or without a linked waybill.

**Steps**

1. After any linked waybill processing the invoice processor returns the notification result.
2. It requests a green alert using a truthy caller message or the default success text.
3. Bulk mode suppresses the message.
4. Document delivery still follows [I-EINV-EWB-401](/kb/rules/i-einv-ewb-4/#i-einv-ewb-401).

**Evidence** [e_invoice.py L414–420](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L414-L420) `log_and_process_e_invoice_generation`; [__init__.py L224–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L224-L233) `<module>`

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

<a id="i-einv-ewb-445"></a>

### I-EINV-EWB-445 · Extension log defaults

`defaulting` · trigger `called-by:update_e_waybill_log_for_extention` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The log helper starts in completion mode with no result, no scheduled time and fetching disabled. It does nothing without a document or nonempty values. Completion also needs a result, while scheduling can proceed without one.

**Conditions**

- The log helper starts in completion mode with no result, no scheduled time and fetching disabled.
- It does nothing without a document or nonempty values.
- Completion also needs a result, while scheduling can proceed without one.

**Evidence** [e_waybill.py L1077–1084](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1077-L1084) `update_e_waybill_log_for_extention`

---

<a id="i-einv-ewb-446"></a>

### I-EINV-EWB-446 · Choose the log key for extension

`state` · trigger `called-by:update_e_waybill_log_for_extention` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Completion looks up the log by explicit name equal to the current document waybill. Scheduling supplies the waybill number field instead. The logger consumes the name when present and otherwise uses the number, retaining that field for the update.

**Conditions**

- Document and values exist and either scheduling is selected or a completion result exists.

**Steps**

1. Completion looks up the log by explicit name equal to the current document waybill.
2. Scheduling supplies the waybill number field instead.
3. The logger consumes the name when present and otherwise uses the number, retaining that field for the update.

**Evidence** [e_waybill.py L1077–1084](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1077-L1084) `update_e_waybill_log_for_extention`; [e_waybill.py L1100–1131](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1100-L1131) `update_e_waybill_log_for_extention`; [e_waybill.py L1038–1053](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1038-L1053) `log_e_waybill`

**Tests cited** `TestEWaybill.test_schedule_e_waybill_for_extension`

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

<a id="i-einv-ewb-448"></a>

### I-EINV-EWB-448 · Forward extension fetch choice

`state` · trigger `called-by:update_e_waybill_log_for_extention` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Scheduling and completion both pass their comment and fetch flag to the common log processor. Scheduling requests no fetch. The execution endpoint requests one for scheduled execution or when the user selects refresh. A cancelled log independently triggers deferred maintenance.

**Conditions**

- The extension logger accepts the document and values and has either a schedule request or a completion result.

**Steps**

1. Scheduling and completion both pass their comment and fetch flag to the common log processor.
2. Scheduling requests no fetch.
3. The execution endpoint requests one for scheduled execution or when the user selects refresh.
4. A cancelled log independently triggers deferred maintenance.

**Evidence** [e_waybill.py L1077–1084](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1077-L1084) `update_e_waybill_log_for_extention`; [e_waybill.py L1142–1147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1142-L1147) `update_e_waybill_log_for_extention`; [e_waybill.py L1027–1035](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1027-L1035) `log_and_process_e_waybill`; [e_waybill.py L638–651](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L638-L651) `extend_validity`; [e_waybill.py L738–755](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L738-L755) `schedule_ewaybill_for_extension`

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
