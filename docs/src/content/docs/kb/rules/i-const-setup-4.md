---
title: "I-CONST-SETUP: rules 361 to 480"
description: "Rule catalogue for GST constants, custom fields, setup and shared utilities, part 4 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 5 for [GST constants, custom fields, setup and shared utilities](/kb/india-gst/i-const-setup/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-const-setup-361"></a>

### I-CONST-SETUP-361 · Sales Invoice · mode of transport

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `mode_of_transport` (Select) after `transporter_name`. Offer blank, Road, Air, Rail, Ship. Default the value to Road. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L2199–2199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2199-L2199) `<module>`; [custom_fields.py L1676–1688](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1676-L1688) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-362"></a>

### I-CONST-SETUP-362 · Sales Invoice · gst vehicle type

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `gst_vehicle_type` (Select) after `lr_date`. Offer Regular, Over Dimensional Cargo (ODC). Default the value to Regular. Display the field only when `mode_of_transport` is Road or Ship. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Display the field only when `mode_of_transport` is Road or Ship.

**Evidence** [custom_fields.py L2199–2199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2199-L2199) `<module>`; [custom_fields.py L1689–1702](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1689-L1702) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-363"></a>

### I-CONST-SETUP-363 · Sales Invoice · ewaybill

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `ewaybill` (Data) after `customer_name`. Display the field only when docstatus is 1 and either a waybill exists or `e_waybill_status` differs from Not Applicable. In the field metadata, make it read-only, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Display the field only when docstatus is 1 and either a waybill exists or `e_waybill_status` differs from Not Applicable.

**Evidence** [custom_fields.py L2199–2199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2199-L2199) `<module>`; [custom_fields.py L2163–2173](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2163-L2173) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-364"></a>

### I-CONST-SETUP-364 · Sales Invoice · e waybill status

`data-model` · trigger `called-by:create_custom_fields` · applies to Sales Invoice · India-specific · confidence high

On Sales Invoice, place `e_waybill_status` (Select) after `ewaybill`. Offer blank, Pending, Generated, Manually Generated, Auto-Retry, Cancelled, Manually Cancelled, Failed, Not Applicable. Display the field only when docstatus is 1 and no waybill exists. Lock the field only when a waybill exists. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and allow translation.

**Conditions**

- Display the field only when docstatus is 1 and no waybill exists.
- Lock the field only when a waybill exists.

**Evidence** [custom_fields.py L2199–2199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2199-L2199) `<module>`; [custom_fields.py L2175–2187](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2175-L2187) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-365"></a>

### I-CONST-SETUP-365 · Delivery Note · distance

`data-model` · trigger `called-by:create_custom_fields` · applies to Delivery Note · India-specific · confidence high

On Delivery Note, place `distance` (Int) after `vehicle_no`. Lock the field only when a waybill exists. In the field metadata, omit it from print, allow updates after submission and exclude it from copies. Enter kilometres with zero requesting portal distance where available.

**Conditions**

- Lock the field only when a waybill exists.

**Evidence** [custom_fields.py L2200–2200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2200-L2200) `<module>`; [custom_fields.py L1652–1662](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1652-L1662) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-366"></a>

### I-CONST-SETUP-366 · Delivery Note · gst transporter id

`data-model` · trigger `called-by:create_custom_fields` · applies to Delivery Note · India-specific · confidence high

On Delivery Note, place `gst_transporter_id` (Data) after `transporter`. Fetch `gst_transporter_id` from `transporter` only while empty. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Fetch `gst_transporter_id` from `transporter` only while empty.

**Evidence** [custom_fields.py L2200–2200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2200-L2200) `<module>`; [custom_fields.py L1663–1675](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1663-L1675) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-367"></a>

### I-CONST-SETUP-367 · Delivery Note · mode of transport

`data-model` · trigger `called-by:create_custom_fields` · applies to Delivery Note · India-specific · confidence high

On Delivery Note, place `mode_of_transport` (Select) after `transporter_name`. Offer blank, Road, Air, Rail, Ship. Default the value to Road. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L2200–2200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2200-L2200) `<module>`; [custom_fields.py L1676–1688](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1676-L1688) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-368"></a>

### I-CONST-SETUP-368 · Delivery Note · gst vehicle type

`data-model` · trigger `called-by:create_custom_fields` · applies to Delivery Note · India-specific · confidence high

On Delivery Note, place `gst_vehicle_type` (Select) after `lr_date`. Offer Regular, Over Dimensional Cargo (ODC). Default the value to Regular. Display the field only when `mode_of_transport` is Road or Ship. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Display the field only when `mode_of_transport` is Road or Ship.

**Evidence** [custom_fields.py L2200–2200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2200-L2200) `<module>`; [custom_fields.py L1689–1702](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1689-L1702) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-369"></a>

### I-CONST-SETUP-369 · Delivery Note · ewaybill

`data-model` · trigger `called-by:create_custom_fields` · applies to Delivery Note · India-specific · confidence high

On Delivery Note, place `ewaybill` (Data) after `customer_name`. Display the field only when docstatus is 1 and either a waybill exists or `e_waybill_status` differs from Not Applicable. In the field metadata, make it read-only, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Display the field only when docstatus is 1 and either a waybill exists or `e_waybill_status` differs from Not Applicable.

**Edge cases**

- This module lists `e_waybill_status` only among the Sales Invoice e-Waybill fields, so on this document the status is normally absent and the differs from Not Applicable test holds.

**Evidence** [custom_fields.py L2200–2200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2200-L2200) `<module>`; [custom_fields.py L2163–2173](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2163-L2173) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-370"></a>

### I-CONST-SETUP-370 · Purchase Invoice · transporter info

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `transporter_info` (Section Break) after `language`. Condition collapse on the transporter. In the field metadata, omit it from print and allow collapse.

**Evidence** [custom_fields.py L2201–2201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2201-L2201) `<module>`; [custom_fields.py L1706–1714](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1706-L1714) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-371"></a>

### I-CONST-SETUP-371 · Purchase Invoice · transporter

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `transporter` (Link for Supplier) after `transporter_info`. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission and exclude it from copies.

**Evidence** [custom_fields.py L2201–2201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2201-L2201) `<module>`; [custom_fields.py L1715–1725](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1715-L1725) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-372"></a>

### I-CONST-SETUP-372 · Purchase Invoice · driver

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `driver` (Link for Driver) after `gst_transporter_id`. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission and exclude it from copies.

**Evidence** [custom_fields.py L2201–2201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2201-L2201) `<module>`; [custom_fields.py L1726–1736](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1726-L1736) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-373"></a>

### I-CONST-SETUP-373 · Purchase Invoice · lr no

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `lr_no` (Data) after `driver`. Set the length to 30. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L2201–2201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2201-L2201) `<module>`; [custom_fields.py L1737–1748](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1737-L1748) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-374"></a>

### I-CONST-SETUP-374 · Purchase Invoice · vehicle no

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `vehicle_no` (Data) after `lr_no`. Set the length to 15. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L2201–2201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2201-L2201) `<module>`; [custom_fields.py L1749–1760](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1749-L1760) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-375"></a>

### I-CONST-SETUP-375 · Purchase Invoice · transporter col break

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `transporter_col_break` (Column Break) after `distance`.

**Evidence** [custom_fields.py L2201–2201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2201-L2201) `<module>`; [custom_fields.py L1761–1765](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1761-L1765) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-376"></a>

### I-CONST-SETUP-376 · Purchase Invoice · transporter name

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `transporter_name` (Small Text) after `transporter_col_break`. Fetch `supplier_name` from `transporter` only while empty. Clear any conditional lock. In the field metadata, make it read-only, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Fetch `supplier_name` from `transporter` only while empty.

**Evidence** [custom_fields.py L2201–2201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2201-L2201) `<module>`; [custom_fields.py L1766–1779](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1766-L1779) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-377"></a>

### I-CONST-SETUP-377 · Purchase Invoice · driver name

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `driver_name` (Small Text) after `mode_of_transport`. Fetch `full_name` from `driver` only while empty. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Fetch `full_name` from `driver` only while empty.

**Evidence** [custom_fields.py L2201–2201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2201-L2201) `<module>`; [custom_fields.py L1780–1792](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1780-L1792) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-378"></a>

### I-CONST-SETUP-378 · Purchase Invoice · lr date

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `lr_date` (Date) after `driver_name`. Default the value to Today. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission and exclude it from copies.

**Evidence** [custom_fields.py L2201–2201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2201-L2201) `<module>`; [custom_fields.py L1793–1803](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1793-L1803) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-379"></a>

### I-CONST-SETUP-379 · Purchase Invoice · distance

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `distance` (Int) after `vehicle_no`. Lock the field only when a waybill exists. In the field metadata, omit it from print, allow updates after submission and exclude it from copies. Enter kilometres with zero requesting portal distance where available.

**Conditions**

- Lock the field only when a waybill exists.

**Evidence** [custom_fields.py L2201–2201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2201-L2201) `<module>`; [custom_fields.py L1652–1662](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1652-L1662) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-380"></a>

### I-CONST-SETUP-380 · Purchase Invoice · gst transporter id

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `gst_transporter_id` (Data) after `transporter`. Fetch `gst_transporter_id` from `transporter` only while empty. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Fetch `gst_transporter_id` from `transporter` only while empty.

**Evidence** [custom_fields.py L2201–2201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2201-L2201) `<module>`; [custom_fields.py L1663–1675](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1663-L1675) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-381"></a>

### I-CONST-SETUP-381 · Purchase Invoice · mode of transport

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `mode_of_transport` (Select) after `transporter_name`. Offer blank, Road, Air, Rail, Ship. Default the value to Road. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L2201–2201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2201-L2201) `<module>`; [custom_fields.py L1676–1688](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1676-L1688) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-382"></a>

### I-CONST-SETUP-382 · Purchase Invoice · gst vehicle type

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `gst_vehicle_type` (Select) after `lr_date`. Offer Regular, Over Dimensional Cargo (ODC). Default the value to Regular. Display the field only when `mode_of_transport` is Road or Ship. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Display the field only when `mode_of_transport` is Road or Ship.

**Evidence** [custom_fields.py L2201–2201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2201-L2201) `<module>`; [custom_fields.py L1689–1702](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1689-L1702) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-383"></a>

### I-CONST-SETUP-383 · Purchase Invoice · ewaybill

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Invoice · India-specific · confidence high

On Purchase Invoice, place `ewaybill` (Data) after `supplier_name`. Display the field only when docstatus is 1 and either a waybill exists or `e_waybill_status` differs from Not Applicable. In the field metadata, make it read-only, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Display the field only when docstatus is 1 and either a waybill exists or `e_waybill_status` differs from Not Applicable.

**Edge cases**

- This module lists `e_waybill_status` only among the Sales Invoice e-Waybill fields, so on this document the status is normally absent and the differs from Not Applicable test holds.

**Evidence** [custom_fields.py L2201–2201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2201-L2201) `<module>`; [custom_fields.py L2163–2173](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2163-L2173) `<module>`; [custom_fields.py L2189–2189](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2189-L2189) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-384"></a>

### I-CONST-SETUP-384 · Purchase Receipt · transporter

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Receipt · India-specific · confidence high

On Purchase Receipt, place `transporter` (Link for Supplier) after `transporter_info`. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission and exclude it from copies.

**Evidence** [custom_fields.py L2202–2202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2202-L2202) `<module>`; [custom_fields.py L1808–1818](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1808-L1818) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-385"></a>

### I-CONST-SETUP-385 · Purchase Receipt · driver

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Receipt · India-specific · confidence high

On Purchase Receipt, place `driver` (Link for Driver) after `lr_date`. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission and exclude it from copies.

**Evidence** [custom_fields.py L2202–2202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2202-L2202) `<module>`; [custom_fields.py L1819–1829](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1819-L1829) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-386"></a>

### I-CONST-SETUP-386 · Purchase Receipt · vehicle no

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Receipt · India-specific · confidence high

On Purchase Receipt, place `vehicle_no` (Data) after `transporter_name`. Set the length to 15. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L2202–2202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2202-L2202) `<module>`; [custom_fields.py L1830–1841](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1830-L1841) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-387"></a>

### I-CONST-SETUP-387 · Purchase Receipt · driver name

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Receipt · India-specific · confidence high

On Purchase Receipt, place `driver_name` (Small Text) after `driver`. Fetch `full_name` from `driver` only while empty. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Fetch `full_name` from `driver` only while empty.

**Evidence** [custom_fields.py L2202–2202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2202-L2202) `<module>`; [custom_fields.py L1842–1854](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1842-L1854) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-388"></a>

### I-CONST-SETUP-388 · Purchase Receipt · distance

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Receipt · India-specific · confidence high

On Purchase Receipt, place `distance` (Int) after `vehicle_no`. Lock the field only when a waybill exists. In the field metadata, omit it from print, allow updates after submission and exclude it from copies. Enter kilometres with zero requesting portal distance where available.

**Conditions**

- Lock the field only when a waybill exists.

**Evidence** [custom_fields.py L2202–2202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2202-L2202) `<module>`; [custom_fields.py L1652–1662](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1652-L1662) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-389"></a>

### I-CONST-SETUP-389 · Purchase Receipt · gst transporter id

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Receipt · India-specific · confidence high

On Purchase Receipt, place `gst_transporter_id` (Data) after `transporter`. Fetch `gst_transporter_id` from `transporter` only while empty. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Fetch `gst_transporter_id` from `transporter` only while empty.

**Evidence** [custom_fields.py L2202–2202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2202-L2202) `<module>`; [custom_fields.py L1663–1675](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1663-L1675) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-390"></a>

### I-CONST-SETUP-390 · Purchase Receipt · mode of transport

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Receipt · India-specific · confidence high

On Purchase Receipt, place `mode_of_transport` (Select) after `transporter_name`. Offer blank, Road, Air, Rail, Ship. Default the value to Road. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L2202–2202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2202-L2202) `<module>`; [custom_fields.py L1676–1688](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1676-L1688) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-391"></a>

### I-CONST-SETUP-391 · Purchase Receipt · gst vehicle type

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Receipt · India-specific · confidence high

On Purchase Receipt, place `gst_vehicle_type` (Select) after `lr_date`. Offer Regular, Over Dimensional Cargo (ODC). Default the value to Regular. Display the field only when `mode_of_transport` is Road or Ship. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Display the field only when `mode_of_transport` is Road or Ship.

**Evidence** [custom_fields.py L2202–2202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2202-L2202) `<module>`; [custom_fields.py L1689–1702](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1689-L1702) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-392"></a>

### I-CONST-SETUP-392 · Purchase Receipt · ewaybill

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Receipt · India-specific · confidence high

On Purchase Receipt, place `ewaybill` (Data) after `supplier_name`. Display the field only when docstatus is 1 and either a waybill exists or `e_waybill_status` differs from Not Applicable. In the field metadata, make it read-only, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Display the field only when docstatus is 1 and either a waybill exists or `e_waybill_status` differs from Not Applicable.

**Edge cases**

- This module lists `e_waybill_status` only among the Sales Invoice e-Waybill fields, so on this document the status is normally absent and the differs from Not Applicable test holds.

**Evidence** [custom_fields.py L2202–2202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2202-L2202) `<module>`; [custom_fields.py L2163–2173](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2163-L2173) `<module>`; [custom_fields.py L2189–2189](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2189-L2189) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-393"></a>

### I-CONST-SETUP-393 · Stock Entry · section break addresses contact

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `section_break_addresses_contact` (Section Break) after `tab_break_ewaybill`. In the field metadata, hide the border, omit it from print and prevent collapse.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2015–2023](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2015-L2023) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-394"></a>

### I-CONST-SETUP-394 · Stock Entry · bill from address

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `bill_from_address` (Link for Address) after `section_break_addresses_contact`. In the field metadata, omit it from print.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2024–2031](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2024-L2031) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-395"></a>

### I-CONST-SETUP-395 · Stock Entry · bill from address display

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `bill_from_address_display` (Text Editor) after `bill_from_address`. In the field metadata, make it read-only, allow updates after submission and treat it as virtual.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2032–2040](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2032-L2040) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-396"></a>

### I-CONST-SETUP-396 · Stock Entry · bill from gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `bill_from_gstin` (Data) after `bill_from_address_display`. Fetch `gstin` from `bill_from_address`. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2041–2050](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2041-L2050) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-397"></a>

### I-CONST-SETUP-397 · Stock Entry · bill from gst category

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `bill_from_gst_category` (Data) after `bill_from_gstin`. Fetch `gst_category` from `bill_from_address` even over an existing value. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2051–2061](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2051-L2061) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-398"></a>

### I-CONST-SETUP-398 · Stock Entry · cb billing address

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `cb_billing_address` (Column Break) after `bill_from_gst_category`.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2062–2066](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2062-L2066) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-399"></a>

### I-CONST-SETUP-399 · Stock Entry · bill to address

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `bill_to_address` (Link for Address) after `cb_billing_address`. In the field metadata, omit it from print.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2067–2074](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2067-L2074) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-400"></a>

### I-CONST-SETUP-400 · Stock Entry · bill to address display

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `bill_to_address_display` (Text Editor) after `bill_to_address`. In the field metadata, make it read-only, allow updates after submission and treat it as virtual.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2075–2083](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2075-L2083) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-401"></a>

### I-CONST-SETUP-401 · Stock Entry · bill to gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `bill_to_gstin` (Data) after `bill_to_address_display`. Fetch `gstin` from `bill_to_address`. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2084–2093](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2084-L2093) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-402"></a>

### I-CONST-SETUP-402 · Stock Entry · bill to gst category

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `bill_to_gst_category` (Data) after `bill_to_gstin`. Fetch `gst_category` from `bill_to_address` even over an existing value. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2094–2104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2094-L2104) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-403"></a>

### I-CONST-SETUP-403 · Stock Entry · place of supply

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `place_of_supply` (Autocomplete) after `bill_to_gst_category`. Offer the sorted options from [I-CONST-SETUP-002](/kb/rules/i-const-setup-1/#i-const-setup-002). Clear automatic fetching. In the field metadata, clear the static read-only flag, omit it from print and disable translation. The form label is Destination of Supply.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2105–2115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2105-L2115) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-404"></a>

### I-CONST-SETUP-404 · Stock Entry · section break shipping address

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `section_break_shipping_address` (Section Break) after `place_of_supply`. In the field metadata, prevent collapse.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2116–2121](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2116-L2121) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-405"></a>

### I-CONST-SETUP-405 · Stock Entry · ship from address

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `ship_from_address` (Link for Address) after `section_break_shipping_address`. In the field metadata, omit it from print.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2122–2129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2122-L2129) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-406"></a>

### I-CONST-SETUP-406 · Stock Entry · ship from address display

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `ship_from_address_display` (Text Editor) after `ship_from_address`. In the field metadata, make it read-only, allow updates after submission and treat it as virtual.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2130–2138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2130-L2138) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-407"></a>

### I-CONST-SETUP-407 · Stock Entry · cb shipping address

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `cb_shipping_address` (Column Break) after `ship_from_address_display`.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2139–2143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2139-L2143) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-408"></a>

### I-CONST-SETUP-408 · Stock Entry · ship to address

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `ship_to_address` (Link for Address) after `cb_shipping_address`. In the field metadata, omit it from print.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2144–2151](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2144-L2151) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-409"></a>

### I-CONST-SETUP-409 · Stock Entry · ship to address display

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `ship_to_address_display` (Text Editor) after `ship_to_address`. In the field metadata, make it read-only, allow updates after submission and treat it as virtual.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2152–2160](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2152-L2160) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-410"></a>

### I-CONST-SETUP-410 · Stock Entry · transporter info

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `transporter_info` (Section Break) after `ship_to_address_display`. Condition collapse on the transporter. In the field metadata, omit it from print and allow collapse.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L1859–1867](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1859-L1867) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-411"></a>

### I-CONST-SETUP-411 · Stock Entry · transporter

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `transporter` (Link for Supplier) after `transporter_info`. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission and exclude it from copies.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L1868–1878](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1868-L1878) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-412"></a>

### I-CONST-SETUP-412 · Stock Entry · lr no

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `lr_no` (Data) after `gst_transporter_id`. Set the length to 30. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L1879–1890](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1879-L1890) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-413"></a>

### I-CONST-SETUP-413 · Stock Entry · vehicle no

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `vehicle_no` (Data) after `lr_no`. Set the length to 15. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L1891–1902](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1891-L1902) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-414"></a>

### I-CONST-SETUP-414 · Stock Entry · transporter col break

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `transporter_col_break` (Column Break) after `distance`.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L1903–1907](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1903-L1907) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-415"></a>

### I-CONST-SETUP-415 · Stock Entry · transporter name

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `transporter_name` (Small Text) after `transporter_col_break`. Fetch `supplier_name` from `transporter` only while empty. Clear any conditional lock. In the field metadata, make it read-only, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Fetch `supplier_name` from `transporter` only while empty.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L1908–1921](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1908-L1921) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-416"></a>

### I-CONST-SETUP-416 · Stock Entry · lr date

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `lr_date` (Date) after `mode_of_transport`. Default the value to Today. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission and exclude it from copies.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L1922–1932](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1922-L1932) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-417"></a>

### I-CONST-SETUP-417 · Stock Entry · distance

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `distance` (Int) after `vehicle_no`. Lock the field only when a waybill exists. In the field metadata, omit it from print, allow updates after submission and exclude it from copies. Enter kilometres with zero requesting portal distance where available.

**Conditions**

- Lock the field only when a waybill exists.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L1652–1662](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1652-L1662) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-418"></a>

### I-CONST-SETUP-418 · Stock Entry · gst transporter id

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `gst_transporter_id` (Data) after `transporter`. Fetch `gst_transporter_id` from `transporter` only while empty. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Fetch `gst_transporter_id` from `transporter` only while empty.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L1663–1675](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1663-L1675) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-419"></a>

### I-CONST-SETUP-419 · Stock Entry · mode of transport

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `mode_of_transport` (Select) after `transporter_name`. Offer blank, Road, Air, Rail, Ship. Default the value to Road. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L1676–1688](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1676-L1688) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-420"></a>

### I-CONST-SETUP-420 · Stock Entry · gst vehicle type

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `gst_vehicle_type` (Select) after `lr_date`. Offer Regular, Over Dimensional Cargo (ODC). Default the value to Regular. Display the field only when `mode_of_transport` is Road or Ship. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Display the field only when `mode_of_transport` is Road or Ship.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L1689–1702](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1689-L1702) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-421"></a>

### I-CONST-SETUP-421 · Stock Entry · ewaybill

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `ewaybill` (Data) after `asset_repair`. Display the field only when docstatus is 1 and either a waybill exists or `e_waybill_status` differs from Not Applicable. In the field metadata, make it read-only, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Display the field only when docstatus is 1 and either a waybill exists or `e_waybill_status` differs from Not Applicable.

**Edge cases**

- This module lists `e_waybill_status` only among the Sales Invoice e-Waybill fields, so on this document the status is normally absent and the differs from Not Applicable test holds.

**Evidence** [custom_fields.py L2203–2204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2203-L2204) `<module>`; [custom_fields.py L2163–2173](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2163-L2173) `<module>`; [custom_fields.py L2191–2191](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2191-L2191) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-422"></a>

### I-CONST-SETUP-422 · Subcontracting Receipt · transporter

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Receipt · India-specific · confidence high

On Subcontracting Receipt, place `transporter` (Link for Supplier) after `transporter_info`. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission and exclude it from copies.

**Evidence** [custom_fields.py L2208–2208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2208-L2208) `<module>`; [custom_fields.py L1937–1947](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1937-L1947) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-423"></a>

### I-CONST-SETUP-423 · Subcontracting Receipt · gst transporter id

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Receipt · India-specific · confidence high

On Subcontracting Receipt, place `gst_transporter_id` (Data) after `transporter_name`. Fetch `gst_transporter_id` from `transporter` only while empty. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Fetch `gst_transporter_id` from `transporter` only while empty.

**Evidence** [custom_fields.py L2208–2208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2208-L2208) `<module>`; [custom_fields.py L1948–1960](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1948-L1960) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-424"></a>

### I-CONST-SETUP-424 · Subcontracting Receipt · vehicle no

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Receipt · India-specific · confidence high

On Subcontracting Receipt, place `vehicle_no` (Data) after `gst_transporter_id`. Set the length to 15. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L2208–2208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2208-L2208) `<module>`; [custom_fields.py L1961–1972](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1961-L1972) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-425"></a>

### I-CONST-SETUP-425 · Subcontracting Receipt · distance

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Receipt · India-specific · confidence high

On Subcontracting Receipt, place `distance` (Int) after `vehicle_no`. Lock the field only when a waybill exists. In the field metadata, omit it from print, allow updates after submission and exclude it from copies. Enter kilometres with zero requesting portal distance where available.

**Conditions**

- Lock the field only when a waybill exists.

**Evidence** [custom_fields.py L2208–2208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2208-L2208) `<module>`; [custom_fields.py L1973–1983](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1973-L1983) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-426"></a>

### I-CONST-SETUP-426 · Subcontracting Receipt · mode of transport

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Receipt · India-specific · confidence high

On Subcontracting Receipt, place `mode_of_transport` (Select) after `lr_date`. Offer blank, Road, Air, Rail, Ship. Default the value to Road. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L2208–2208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2208-L2208) `<module>`; [custom_fields.py L1984–1996](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1984-L1996) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-427"></a>

### I-CONST-SETUP-427 · Subcontracting Receipt · gst vehicle type

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Receipt · India-specific · confidence high

On Subcontracting Receipt, place `gst_vehicle_type` (Select) after `lr_date`. Offer Regular, Over Dimensional Cargo (ODC). Default the value to Regular. Display the field only when `mode_of_transport` is Road or Ship. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Display the field only when `mode_of_transport` is Road or Ship.

**Evidence** [custom_fields.py L2208–2208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2208-L2208) `<module>`; [custom_fields.py L1997–2010](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1997-L2010) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-428"></a>

### I-CONST-SETUP-428 · Subcontracting Receipt · ewaybill

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Receipt · India-specific · confidence high

On Subcontracting Receipt, place `ewaybill` (Data) after `supplier_name`. Display the field only when docstatus is 1 and either a waybill exists or `e_waybill_status` differs from Not Applicable. In the field metadata, make it read-only, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Display the field only when docstatus is 1 and either a waybill exists or `e_waybill_status` differs from Not Applicable.

**Edge cases**

- This module lists `e_waybill_status` only among the Sales Invoice e-Waybill fields, so on this document the status is normally absent and the differs from Not Applicable test holds.

**Evidence** [custom_fields.py L2208–2208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2208-L2208) `<module>`; [custom_fields.py L2163–2173](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2163-L2173) `<module>`; [custom_fields.py L2189–2189](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2189-L2189) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-429"></a>

### I-CONST-SETUP-429 · Asset Movement · section break addresses contact

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `section_break_addresses_contact` (Section Break) after `tab_break_ewaybill`. In the field metadata, hide the border, omit it from print and prevent collapse.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2015–2023](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2015-L2023) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-430"></a>

### I-CONST-SETUP-430 · Asset Movement · bill from address

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `bill_from_address` (Link for Address) after `section_break_addresses_contact`. In the field metadata, omit it from print.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2024–2031](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2024-L2031) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-431"></a>

### I-CONST-SETUP-431 · Asset Movement · bill from address display

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `bill_from_address_display` (Text Editor) after `bill_from_address`. In the field metadata, make it read-only, allow updates after submission and treat it as virtual.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2032–2040](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2032-L2040) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-432"></a>

### I-CONST-SETUP-432 · Asset Movement · bill from gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `bill_from_gstin` (Data) after `bill_from_address_display`. Fetch `gstin` from `bill_from_address`. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2041–2050](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2041-L2050) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-433"></a>

### I-CONST-SETUP-433 · Asset Movement · bill from gst category

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `bill_from_gst_category` (Data) after `bill_from_gstin`. Fetch `gst_category` from `bill_from_address` even over an existing value. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2051–2061](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2051-L2061) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-434"></a>

### I-CONST-SETUP-434 · Asset Movement · cb billing address

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `cb_billing_address` (Column Break) after `bill_from_gst_category`.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2062–2066](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2062-L2066) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-435"></a>

### I-CONST-SETUP-435 · Asset Movement · bill to address

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `bill_to_address` (Link for Address) after `cb_billing_address`. In the field metadata, omit it from print.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2067–2074](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2067-L2074) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-436"></a>

### I-CONST-SETUP-436 · Asset Movement · bill to address display

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `bill_to_address_display` (Text Editor) after `bill_to_address`. In the field metadata, make it read-only, allow updates after submission and treat it as virtual.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2075–2083](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2075-L2083) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-437"></a>

### I-CONST-SETUP-437 · Asset Movement · bill to gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `bill_to_gstin` (Data) after `bill_to_address_display`. Fetch `gstin` from `bill_to_address`. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2084–2093](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2084-L2093) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-438"></a>

### I-CONST-SETUP-438 · Asset Movement · bill to gst category

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `bill_to_gst_category` (Data) after `bill_to_gstin`. Fetch `gst_category` from `bill_to_address` even over an existing value. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2094–2104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2094-L2104) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-439"></a>

### I-CONST-SETUP-439 · Asset Movement · place of supply

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `place_of_supply` (Autocomplete) after `bill_to_gst_category`. Offer the sorted options from [I-CONST-SETUP-002](/kb/rules/i-const-setup-1/#i-const-setup-002). Clear automatic fetching. In the field metadata, clear the static read-only flag, omit it from print and disable translation. The form label is Destination of Supply.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2105–2115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2105-L2115) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-440"></a>

### I-CONST-SETUP-440 · Asset Movement · section break shipping address

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `section_break_shipping_address` (Section Break) after `place_of_supply`. In the field metadata, prevent collapse.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2116–2121](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2116-L2121) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-441"></a>

### I-CONST-SETUP-441 · Asset Movement · ship from address

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `ship_from_address` (Link for Address) after `section_break_shipping_address`. In the field metadata, omit it from print.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2122–2129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2122-L2129) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-442"></a>

### I-CONST-SETUP-442 · Asset Movement · ship from address display

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `ship_from_address_display` (Text Editor) after `ship_from_address`. In the field metadata, make it read-only, allow updates after submission and treat it as virtual.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2130–2138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2130-L2138) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-443"></a>

### I-CONST-SETUP-443 · Asset Movement · cb shipping address

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `cb_shipping_address` (Column Break) after `ship_from_address_display`.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2139–2143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2139-L2143) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-444"></a>

### I-CONST-SETUP-444 · Asset Movement · ship to address

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `ship_to_address` (Link for Address) after `cb_shipping_address`. In the field metadata, omit it from print.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2144–2151](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2144-L2151) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-445"></a>

### I-CONST-SETUP-445 · Asset Movement · ship to address display

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `ship_to_address_display` (Text Editor) after `ship_to_address`. In the field metadata, make it read-only, allow updates after submission and treat it as virtual.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2152–2160](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2152-L2160) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-446"></a>

### I-CONST-SETUP-446 · Asset Movement · transporter info

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `transporter_info` (Section Break) after `ship_to_address_display`. Condition collapse on the transporter. In the field metadata, omit it from print and allow collapse.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L1859–1867](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1859-L1867) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-447"></a>

### I-CONST-SETUP-447 · Asset Movement · transporter

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `transporter` (Link for Supplier) after `transporter_info`. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission and exclude it from copies.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L1868–1878](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1868-L1878) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-448"></a>

### I-CONST-SETUP-448 · Asset Movement · lr no

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `lr_no` (Data) after `gst_transporter_id`. Set the length to 30. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L1879–1890](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1879-L1890) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-449"></a>

### I-CONST-SETUP-449 · Asset Movement · vehicle no

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `vehicle_no` (Data) after `lr_no`. Set the length to 15. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L1891–1902](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1891-L1902) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-450"></a>

### I-CONST-SETUP-450 · Asset Movement · transporter col break

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `transporter_col_break` (Column Break) after `distance`.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L1903–1907](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1903-L1907) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-451"></a>

### I-CONST-SETUP-451 · Asset Movement · transporter name

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `transporter_name` (Small Text) after `transporter_col_break`. Fetch `supplier_name` from `transporter` only while empty. Clear any conditional lock. In the field metadata, make it read-only, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Fetch `supplier_name` from `transporter` only while empty.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L1908–1921](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1908-L1921) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-452"></a>

### I-CONST-SETUP-452 · Asset Movement · lr date

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `lr_date` (Date) after `mode_of_transport`. Default the value to Today. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission and exclude it from copies.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L1922–1932](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1922-L1932) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-453"></a>

### I-CONST-SETUP-453 · Asset Movement · distance

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `distance` (Int) after `vehicle_no`. Lock the field only when a waybill exists. In the field metadata, omit it from print, allow updates after submission and exclude it from copies. Enter kilometres with zero requesting portal distance where available.

**Conditions**

- Lock the field only when a waybill exists.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L1652–1662](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1652-L1662) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-454"></a>

### I-CONST-SETUP-454 · Asset Movement · gst transporter id

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `gst_transporter_id` (Data) after `transporter`. Fetch `gst_transporter_id` from `transporter` only while empty. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Fetch `gst_transporter_id` from `transporter` only while empty.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L1663–1675](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1663-L1675) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-455"></a>

### I-CONST-SETUP-455 · Asset Movement · mode of transport

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `mode_of_transport` (Select) after `transporter_name`. Offer blank, Road, Air, Rail, Ship. Default the value to Road. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L1676–1688](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1676-L1688) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-456"></a>

### I-CONST-SETUP-456 · Asset Movement · gst vehicle type

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `gst_vehicle_type` (Select) after `lr_date`. Offer Regular, Over Dimensional Cargo (ODC). Default the value to Regular. Display the field only when `mode_of_transport` is Road or Ship. Clear any conditional lock. In the field metadata, omit it from print, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Display the field only when `mode_of_transport` is Road or Ship.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L1689–1702](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1689-L1702) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-457"></a>

### I-CONST-SETUP-457 · Asset Movement · ewaybill

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `ewaybill` (Data) after `transaction_date`. Display the field only when docstatus is 1 and either a waybill exists or `e_waybill_status` differs from Not Applicable. In the field metadata, make it read-only, allow updates after submission, exclude it from copies and disable translation.

**Conditions**

- Display the field only when docstatus is 1 and either a waybill exists or `e_waybill_status` differs from Not Applicable.

**Edge cases**

- This module lists `e_waybill_status` only among the Sales Invoice e-Waybill fields, so on this document the status is normally absent and the differs from Not Applicable test holds.

**Evidence** [custom_fields.py L2209–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2209-L2210) `<module>`; [custom_fields.py L2163–2173](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2163-L2173) `<module>`; [custom_fields.py L2193–2196](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2193-L2196) `<module>`; [custom_fields.py L2198–2214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2214) `<module>`

---

<a id="i-const-setup-458"></a>

### I-CONST-SETUP-458 · Propagate a changed registration

`state` · trigger `client` · applies to Address, Company, Customer, Supplier · India-specific · confidence high

After save read `docs_with_previous_gstin` from the last response. If present show links grouped by type, `previous_gstin` and the proposed GSTIN and category. Only on confirmation call `update_docs_with_previous_gstin` with those groups, category and registration or empty text.

**Conditions**

- No supplied groups or no consent means no propagation.

**Evidence** [party.js L3–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/party.js#L3-L40) `<module>`; [address.js L1–7](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/address.js#L1-L7) `<module>`; [company.js L1–7](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/company.js#L1-L7) `<module>`; [customer.js L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/customer.js#L1-L8) `<module>`; [supplier.js L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/supplier.js#L1-L8) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-459"></a>

### I-CONST-SETUP-459 · Registration input

`validation` · trigger `client` · applies to Address, Company, Customer, Supplier · India-specific · confidence high

On GSTIN change ignore empty input or raw length below 15. Reject longer values. At exactly 15 trim and uppercase, require one of the formats in [I-CONST-SETUP-030](/kb/rules/i-const-setup-1/#i-const-setup-030) or [I-CONST-SETUP-031](/kb/rules/i-const-setup-1/#i-const-setup-031) and compute [I-CONST-SETUP-028](/kb/rules/i-const-setup-1/#i-const-setup-028) from right to left starting with factor two on the penultimate character. Write and refresh the returned value, then check duplicates via [I-CONST-SETUP-081](/kb/rules/i-const-setup-1/#i-const-setup-081) only for a valid length and supported boot party type. With a PAN control assign and refresh only a matching PAN slice under [I-CONST-SETUP-034](/kb/rules/i-const-setup-1/#i-const-setup-034) and infer type under [I-CONST-SETUP-461](/kb/rules/i-const-setup-4/#i-const-setup-461).

**Conditions**

- An invalid format or check digit yields no value after a red warning.

**Refused when**

- More than 15 characters stops input with a length error.
- Invalid exact-length input warns of an invalid registration. Slicing the resulting undefined value can fail when a PAN control exists.

**Evidence** [party.js L42–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/party.js#L42-L75) `<module>`; [party.js L1–1](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/party.js#L1-L1) `<module>`; [utils.js L417–441](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L417-L441) `<module>`; [utils.js L838–865](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L838-L865) `<module>`; [regex_constants.js L3–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/regex_constants.js#L3-L18) `<module>`; [utils.js L115–133](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L115-L133) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-460"></a>

### I-CONST-SETUP-460 · Disabled import warning

`validation` · trigger `client` · applies to Address, Company, Customer, Supplier · India-specific · confidence high

After save show an orange reminder to enable overseas transactions for a party whose category belongs to the boot import categories Overseas or SEZ. Do not reverse the save.

**Conditions**

- Only when `enable_overseas_transactions` is off and the category matches.

**Settings**

- GST Settings `enable_overseas_transactions` suppresses the warning.
- GST Settings disables overseas transactions by default.

**Evidence** [party.js L95–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/party.js#L95-L123) `<module>`; [__init__.py L92–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L92-L92) `<module>`; [gst_settings.json L279–285](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L279-L285) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-461"></a>

### I-CONST-SETUP-461 · PAN and party type

`defaulting` · trigger `client` · applies to Company, Customer, Supplier · India-specific · confidence high

Ignore empty PAN or raw lengths under 10. Otherwise trim, uppercase, require length 10 and the pattern of [I-CONST-SETUP-034](/kb/rules/i-const-setup-1/#i-const-setup-034), write back, refresh and check duplicates for boot party types. After valid direct or extracted PAN assign `customer_type` or `supplier_type` from the fourth character, F for Partnership, C for Company and Individual otherwise. Company itself has no type assignment.

**Conditions**

- Only Customer and Supplier receive type inference.

**Refused when**

- Wrong trimmed length prompts a ten-character PAN.
- Wrong letter or digit structure raises a PAN format error.

**Evidence** [party.js L78–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/party.js#L78-L93) `<module>`; [party.js L158–166](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/party.js#L158-L166) `<module>`; [company.js L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/company.js#L1-L8) `<module>`; [customer.js L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/customer.js#L1-L8) `<module>`; [supplier.js L1–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/supplier.js#L1-L9) `<module>`; [utils.js L401–415](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L401-L415) `<module>`; [utils.js L120–133](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L120-L133) `<module>`; [regex_constants.js L22–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/regex_constants.js#L22-L22) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-462"></a>

### I-CONST-SETUP-462 · Registration suggestions

`defaulting` · trigger `client` · applies to Address, Company, Customer, Supplier · India-specific · confidence high

On refresh skip new records and names already processed by the form. Remember the name even before checking for a GSTIN autocomplete control. For that control disable option validation and set suggestions from [I-CONST-SETUP-020](/kb/rules/i-const-setup-1/#i-const-setup-020) for the current name and type without excluding distributors, falling back to an empty list.

**Conditions**

- Non-autocomplete controls get no suggestions.

**Evidence** [party.js L114–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/party.js#L114-L123) `<module>`; [party.js L137–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/party.js#L137-L145) `<module>`; [utils.js L135–157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L135-L157) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-463"></a>

### I-CONST-SETUP-463 · Registration status

`integration` · trigger `client` · applies to Address, Company, Customer, Supplier · India-specific · confidence high

On refresh and registration edits clear status for missing or non-15-character values. Otherwise request `get_gstin_status` with the identifier, type, name, status and posting date falling back to transaction date, initially without forcing. Show Active green, Cancelled red, missing response or Not Available grey and other statuses orange with sync time if known. Add at most one forced-refresh action when API and credentials are available outside sandbox and autofill or status validation is enabled.

**Conditions**

- Only a valid length starts lookup. Manual refresh requires the additional settings.

**Settings**

- GST Settings `enable_api` requires `api_secret` or `ic_api_enabled_from_conf`, `sandbox_mode` off and `autofill_party_info` or `validate_gstin_status` for refreshing.

**Evidence** [party.js L114–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/party.js#L114-L123) `<module>`; [utils.js L211–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L211-L231) `<module>`; [utils.js L292–344](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L292-L344) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`; [utils.js L827–836](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L827-L836) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-464"></a>

### I-CONST-SETUP-464 · Browser category guess

`defaulting` · trigger `client` · applies to Address, Customer, Supplier · India-specific · confidence high

On registration change with no GSTIN assign Overseas for a specified non-Indian country and Unregistered otherwise. For present values use the grammars in [I-CONST-SETUP-030](/kb/rules/i-const-setup-1/#i-const-setup-030) and [I-CONST-SETUP-031](/kb/rules/i-const-setup-1/#i-const-setup-031) and try Tax Deductor, Tax Collector, Registered Regular, UIN Holders, OIDAR then Overseas. Both last matches assign Overseas. No matching pattern yields undefined and no prior category is preserved.

**Conditions**

- Company does not register this category handler.

**Evidence** [party.js L147–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/party.js#L147-L156) `<module>`; [address.js L1–7](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/address.js#L1-L7) `<module>`; [customer.js L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/customer.js#L1-L8) `<module>`; [supplier.js L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/supplier.js#L1-L8) `<module>`; [utils.js L442–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L442-L454) `<module>`; [regex_constants.js L3–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/regex_constants.js#L3-L16) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-465"></a>

### I-CONST-SETUP-465 · Address state and party defaults

`defaulting` · trigger `client` · applies to Address · India-specific · confidence high

On refresh and country edits offer boot India states only for India, otherwise an empty list. Country changes stop if blank, set Overseas for other countries or retrigger GSTIN for India. On refresh of a new address without GSTIN use only the first link if its type belongs to boot GST parties. Use a clean persisted local record or request gstin and `gst_category` from storage when absent, unsaved or new. If obtained set both fields in that order, replacing false values with empty strings.

**Conditions**

- No link, unsupported first link, existing GSTIN or failed fallback leaves defaults untouched.

**Evidence** [address.js L9–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/address.js#L9-L50) `<module>`; [utils.js L360–369](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L360-L369) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-466"></a>

### I-CONST-SETUP-466 · Quick address revision

`state` · trigger `client` · applies to Address · India-specific · confidence high

Refresh adds an update action that temporarily substitutes a quick-entry form with no dynamic links. Load the stored address, open quick entry with current registration prefilled and restore the original form class. Reload the source form after the parent update.

**Conditions**

- The replacement lasts until the fetch callback runs.

**Porting notes**

- Failed fetch can leave the shared class replaced.

**Evidence** [address.js L23–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/address.js#L23-L23) `<module>`; [address.js L53–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/address.js#L53-L79) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-467"></a>

### I-CONST-SETUP-467 · Transporter registration

`validation` · trigger `client` · applies to Supplier · India-specific · confidence high

For a transporter changing GSTIN with at least 15 characters and no transporter ID, default `gst_transporter_id` to that GSTIN. Validate ID changes only at length 15. With production API and status validation enabled use an existing GSTIN record first, otherwise use the transporter service for prefix 88 or failed checksum and the registration service otherwise. Stop on no result. If registration is inactive and transporter status missing, try the transporter service. Warn in orange only if neither status is Active.

**Conditions**

- Never overwrite a populated ID. Validation is advisory.

**Settings**

- GST Settings `validate_gstin_status` requires API access and `sandbox_mode` off.

**Evidence** [supplier.js L11–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/supplier.js#L11-L27) `<module>`; [utils.js L281–290](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L281-L290) `<module>`; [gstin.py L252–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L252-L318) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-468"></a>

### I-CONST-SETUP-468 · Company account and printing choices

`defaulting` · trigger `client` · applies to Company · India-specific · confidence high

Use company account queries with Expense root for customs expense, Liability for customs payable and no added root for GST expense. Accept free print labels in both grids. Suggest account number, bank, branch, IFSC and UPI for bank details, or MSME number and type, LLPIN and LUT number for registration. Replace the default template handler with a call to `make_default_tax_templates` using company name and `default_gst_rate`, acknowledging completion.

**Conditions**

- The replacement action only runs for India.

**Evidence** [company.js L10–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/company.js#L10-L49) `<module>`; [company.py L386–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L386-L391) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-469"></a>

### I-CONST-SETUP-469 · Naming warning

`naming` · trigger `client` · applies to Document Naming Rule, Document Naming Settings · India-specific · confidence high

On `document_type` or `transaction_type` change clear the headline. Prefer `transaction_type` then `document_type`. Show a blue 16-character series reminder with help for Sales Invoice always and for Purchase Invoice, Delivery Note or Purchase Receipt only with the respective switch enabled. Other types remain clear.

**Conditions**

- No general waybill switch is checked.

**Settings**

- GST Settings `enable_e_waybill_from_pi`, `enable_e_waybill_from_dn` and `enable_e_waybill_from_pr` control their respective types.

**Evidence** [document_naming_rule.js L1–5](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/document_naming_rule.js#L1-L5) `<module>`; [document_naming_settings.js L1–5](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/document_naming_settings.js#L1-L5) `<module>`; [utils.js L807–825](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L807-L825) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-470"></a>

### I-CONST-SETUP-470 · HSN search and tax rows

`defaulting` · trigger `client` · applies to Item · India-specific · confidence high

On load with a field and validation enabled filter names by a pattern of `min_hsn_digits` single-character wildcards followed by any suffix. On a nonempty HSN change only if taxes are absent or empty, fetch GST HSN Code and append one Item Tax per tax in order, copying `item_tax_template`, `tax_category` and `valid_from` and refreshing per row. Do not clear existing rows.

**Conditions**

- Existing taxes block the fetch, not the field query.

**Settings**

- GST Settings `validate_hsn_code` enables the minimum-length filter.

**Evidence** [item.js L1–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/item.js#L1-L19) `<module>`; [utils.js L456–466](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L456-L466) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-471"></a>

### I-CONST-SETUP-471 · Template account candidates

`integration` · trigger `client` · applies to Item Tax Template · India-specific · confidence high

Cache one shared request per company on the form, evicting and rethrowing failures. Require template read access. Using [I-CONST-SETUP-047](/kb/rules/i-const-setup-1/#i-const-setup-047) without missing-role errors, collect all accounts in Output, Sales Reverse Charge, Output Refund, Input then Purchase Reverse Charge order. Classify central and state as intrastate and integrated as interstate. Negate sales reverse charge and output refunds, plus purchase reverse charge only when a Purchase Taxes and Charges lookup for template parent type and any such account returns Add for `add_deduct_tax`. Missing accounts are truthy candidates absent from existing `tax_type` values.

**Conditions**

- Missing response yields no missing list. No explicit tie order decides the purchase row.

**Refused when**

- Template read denial prevents candidate retrieval. A rejected request is removed so later calls can retry.

**Evidence** [item_tax_template.js L68–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/item_tax_template.js#L68-L94) `<module>`; [item_tax_template.py L69–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item_tax_template.py#L69-L109) `<module>`; [transaction.py L267–289](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L267-L289) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-472"></a>

### I-CONST-SETUP-472 · Template rate distribution

`calculation` · trigger `client` · applies to Item Tax Template · India-specific · confidence high

On `gst_rate` change skip strictly null. For each tax row concurrently compute zero for a false rate, otherwise negate the rate for negative accounts per [I-CONST-SETUP-471](/kb/rules/i-const-setup-4/#i-const-setup-471), halve for intrastate or keep full for interstate in that priority. Missing lookup or unclassified account yields null and leaves the existing row unchanged. Refresh taxes after all computations.

**Conditions**

- Zero overrides even unclassified rows.

**Formula**

Assigned `tax_rate` = signed `gst_rate` divided by two for intrastate or by one for interstate without rounding.

**Evidence** [item_tax_template.js L1–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/item_tax_template.js#L1-L18) `<module>`; [item_tax_template.js L52–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/item_tax_template.js#L52-L65) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-473"></a>

### I-CONST-SETUP-473 · Fill missing accounts

`state` · trigger `client` · applies to Item Tax Template · India-specific · confidence high

On refresh skip Non-GST and local new templates, otherwise show an orange banner listing missing accounts if any. The fetch action itself has no such exclusions. Only when missing accounts exist remove rows lacking `tax_type`, append each missing account with its computed rate under [I-CONST-SETUP-472](/kb/rules/i-const-setup-4/#i-const-setup-472) including null, then refresh taxes.

**Conditions**

- A complete template retains even blank rows.

**Evidence** [item_tax_template.js L20–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/item_tax_template.js#L20-L49) `<module>`; [item_tax_template.js L68–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/item_tax_template.js#L68-L76) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-474"></a>

### I-CONST-SETUP-474 · Company registration choices

`defaulting` · trigger `client` · applies to Journal Entry, Expense Claim · India-specific · confidence high

On Journal Entry load request options for drafts and submitted records allowing `company_gstin` changes. Set a default only for new records on load and always on company change. Expense Claim passes the company event directly to the shared handler. With company set use [I-CONST-SETUP-020](/kb/rules/i-const-setup-1/#i-const-setup-020), retaining valid choices and otherwise choosing the only option or blank when the value argument is truthy.

**Conditions**

- Without company do nothing. Option refresh alone preserves existing text.

**Evidence** [journal_entry.js L1–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/journal_entry.js#L1-L22) `<module>`; [expense_claim.js L1–3](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/expense_claim.js#L1-L3) `<module>`; [utils.js L135–157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L135-L157) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-475"></a>

### I-CONST-SETUP-475 · Require registration for GST accounts

`validation` · trigger `client` · applies to Journal Entry, Expense Claim · India-specific · confidence high

On Journal Entry Account edits or `accounts_remove` inspect account in accounts. On Expense Taxes and Charges `account_head` or `accounts_head_remove` inspect `account_head` in taxes. Cache [I-CONST-SETUP-052](/kb/rules/i-const-setup-1/#i-const-setup-052) results until missing or company changes. Require `company_gstin` exactly when any inspected account matches, refreshing only when requiredness changes.

**Conditions**

- No company yields no options object and membership testing may fail.

**Refused when**

- A matching GST account makes a blank company registration invalid on the form.

**Open questions**

- The Expense Claim handler is named `accounts_head_remove` although the rows it inspects are in taxes; removal events are named after the table field, so this handler may never fire on row removal.

**Evidence** [journal_entry.js L24–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/journal_entry.js#L24-L51) `<module>`; [expense_claim.js L5–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/expense_claim.js#L5-L12) `<module>`; [utils.js L195–205](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L195-L205) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-476"></a>

### I-CONST-SETUP-476 · Payment address selection

`defaulting` · trigger `client` · applies to Payment Entry · India-specific · confidence high

Filter customer address searches by the party link type and name. On company change fetch one enabled linked Company address ordered by primary flag descending and assign the returned name or null to `company_address`.

**Conditions**

- The address chooser requires a party.

**Refused when**

- Opening the customer chooser without a party prompts selection first.

**Evidence** [payment_entry.js L11–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/payment_entry.js#L11-L54) `<module>`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-477"></a>

### I-CONST-SETUP-477 · Customer payment details

`state` · trigger `client` · applies to Payment Entry · India-specific · confidence high

On party or customer address change require a selected Customer and no update already in progress, then wait for AJAX and send company, type, customer, address, billing GSTIN, category and company GSTIN. Party changes first select the enabled primary-first customer address, fetch its registration when available and return the address before recalculated details. Address edits request GST details directly. A supplied `company_gstin` suffices for the company check. Without it the cached company must be in India and its category must differ from Unregistered, or no GST details are returned. After that check the helper can fetch `gst_category` and the registration from Customer by a nonempty string party name when no address is available and computes supply destination by [I-CONST-SETUP-044](/kb/rules/i-const-setup-1/#i-const-setup-044). Apply a returned response under a recursion flag, restricting submitted updates to `gst_category`, `place_of_supply`, `billing_address_gstin` and `supplier_gstin`.

**Conditions**

- No response leaves the form unchanged. The payment path returns before tax template selection.

**Evidence** [payment_entry.js L47–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/payment_entry.js#L47-L53) `<module>`; [payment_entry.js L131–150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/payment_entry.js#L131-L150) `<module>`; [transaction.js L18–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L18-L18) `<module>`; [transaction.js L197–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L197-L216) `<module>`; [payment_entry.py L119–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L119-L142) `<module>`; [transaction.py L860–906](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L860-L906) `<module>`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `<module>`; [transaction.py L1020–1033](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1020-L1033) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-478"></a>

### I-CONST-SETUP-478 · Unreconciled invoice icons

`automation` · trigger `client` · applies to Payment Entry · India-specific · confidence high

Refresh uses the onload `reconciliation_status_dict`. When an outstanding-documents handler exists wrap it in both event registries, run it first and only for Supplier after AJAX map an array response by `voucher_no` to `reconciliation_status`, later rows winning. On a Purchase Invoice reference change fetch that invoice’s status and target just that name. Append one warning per matching Purchase Invoice grid reference only for Unreconciled and leave existing icons intact.

**Conditions**

- Skip nonarray outstanding responses, absent status maps and duplicate icons.

**Evidence** [payment_entry.js L30–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/payment_entry.js#L30-L32) `<module>`; [payment_entry.js L56–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/payment_entry.js#L56-L129) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-479"></a>

### I-CONST-SETUP-479 · Claim period input

`defaulting` · trigger `client` · applies to Purchase Invoice · India-specific · confidence high

Query `get_itc_period_options` using `company_gstin` and `posting_date`, permit values outside suggestions and display the raw value without its badge. On a dated draft posting change preserve Deferred. Otherwise replace a differing claim period by the posting month as MMYYYY and show a blue seven-second alert.

**Conditions**

- Skip missing dates, non-drafts, Deferred and unchanged periods.

**Evidence** [purchase_invoice.js L22–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L22-L41) `<module>`; [utils.js L477–510](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L477-L510) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-480"></a>

### I-CONST-SETUP-480 · Import line HSN requirement

`validation` · trigger `client` · applies to Purchase Invoice · India-specific · confidence high

On category, item code and HSN edits, inspect every item for Overseas or SEZ invoices of a company in the boot registered Indian list. Ignore unnamed lines. No quantity or document status gate applies. Refuse a named line without an HSN code.

**Conditions**

- Other companies and categories bypass the check.

**Refused when**

- Any named item without `gst_hsn_code` blocks the change with a category-specific HSN requirement.

**Evidence** [purchase_invoice.js L25–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L25-L28) `<module>`; [purchase_invoice.js L125–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L125-L139) `<module>`; [purchase_invoice.js L158–179](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L158-L179) `<module>`; [utils.js L717–721](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L717-L721) `<module>`; [__init__.py L92–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L92-L92) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---
