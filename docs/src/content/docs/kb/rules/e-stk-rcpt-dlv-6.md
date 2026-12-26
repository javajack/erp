---
title: "E-STK-RCPT-DLV: rules 547 to 666"
description: "Rule catalogue for Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection, part 6 of 9."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 6 of 9 for [Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection](/kb/inventory/e-stk-rcpt-dlv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rcpt-dlv-547"></a>

### E-STK-RCPT-DLV-547 · Delivery Stop · Link fields from customer

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The Delivery Stop schema assigns the `Link` field type to `customer`, `address`, `delivery_note`, `contact`, `uom`. For `customer`, the linked document type is `Customer`. For `address`, the linked document type is `Address`. For `delivery_note`, the linked document type is `Delivery Note`. For `contact`, the linked document type is `Contact`. For `uom`, the linked document type is `UOM`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L34–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L34-L50) `<module>`; [delivery_stop.json L83–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L83-L92) `<module>`; [delivery_stop.json L108–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L108-L114) `<module>`; [delivery_stop.json L159–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L159-L166) `<module>`

---

<a id="e-stk-rcpt-dlv-548"></a>

### E-STK-RCPT-DLV-548 · Delivery Stop · Check fields from locked

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The Delivery Stop schema assigns the `Check` field type to `locked`, `visited`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L51–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L51-L57) `<module>`; [delivery_stop.json L68–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L68-L77) `<module>`

---

<a id="e-stk-rcpt-dlv-549"></a>

### E-STK-RCPT-DLV-549 · Delivery Stop · Small Text fields from customer_address

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The Delivery Stop schema assigns the `Small Text` field type to `customer_address`, `customer_contact`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L62–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L62-L67) `<module>`; [delivery_stop.json L125–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L125-L130) `<module>`

---

<a id="e-stk-rcpt-dlv-550"></a>

### E-STK-RCPT-DLV-550 · Delivery Stop · Currency fields from grand_total

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The Delivery Stop schema assigns the `Currency` field type to `grand_total`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L97–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L97-L102) `<module>`

---

<a id="e-stk-rcpt-dlv-551"></a>

### E-STK-RCPT-DLV-551 · Delivery Stop · Data fields from email_sent_to

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The Delivery Stop schema assigns the `Data` field type to `email_sent_to`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L115–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L115-L120) `<module>`

---

<a id="e-stk-rcpt-dlv-552"></a>

### E-STK-RCPT-DLV-552 · Delivery Stop · Float fields from distance

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The Delivery Stop schema assigns the `Float` field type to `distance`, `lat`, `lng`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L136–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L136-L142) `<module>`; [delivery_stop.json L149–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L149-L154) `<module>`; [delivery_stop.json L167–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L167-L172) `<module>`

---

<a id="e-stk-rcpt-dlv-553"></a>

### E-STK-RCPT-DLV-553 · Delivery Stop · Datetime fields from estimated_arrival

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The Delivery Stop schema assigns the `Datetime` field type to `estimated_arrival`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L143–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L143-L148) `<module>`

---

<a id="e-stk-rcpt-dlv-554"></a>

### E-STK-RCPT-DLV-554 · Delivery Stop · Text Editor fields from details

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The Delivery Stop schema assigns the `Text Editor` field type to `details`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L178–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L178-L182) `<module>`

---

<a id="e-stk-rcpt-dlv-555"></a>

### E-STK-RCPT-DLV-555 · Delivery Stop · reqd from address

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The field definition for Delivery Stop requires a value for `address`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L42–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L42-L50) `<module>`

---

<a id="e-stk-rcpt-dlv-556"></a>

### E-STK-RCPT-DLV-556 · Delivery Stop · read_only from customer_address

`data-model` · trigger `client` · applies to Delivery Stop · confidence high

The field definition for Delivery Stop marks these fields as read-only by default, `customer_address`, `delivery_note`, `grand_total`, `email_sent_to`, `customer_contact`, `distance`, `uom`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L62–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L62-L67) `<module>`; [delivery_stop.json L83–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L83-L92) `<module>`; [delivery_stop.json L97–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L97-L102) `<module>`; [delivery_stop.json L115–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L115-L120) `<module>`; [delivery_stop.json L125–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L125-L130) `<module>`; [delivery_stop.json L136–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L136-L142) `<module>`; [delivery_stop.json L159–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L159-L166) `<module>`

---

<a id="e-stk-rcpt-dlv-557"></a>

### E-STK-RCPT-DLV-557 · Delivery Stop · no_copy from visited

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The field definition for Delivery Stop excludes these fields from copying, `visited`, `delivery_note`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L68–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L68-L77) `<module>`; [delivery_stop.json L83–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L83-L92) `<module>`

---

<a id="e-stk-rcpt-dlv-558"></a>

### E-STK-RCPT-DLV-558 · Delivery Stop · hidden from lat

`data-model` · trigger `client` · applies to Delivery Stop · confidence high

The field definition for Delivery Stop hides these fields by default, `lat`, `lng`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L149–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L149-L154) `<module>`; [delivery_stop.json L167–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L167-L172) `<module>`

---

<a id="e-stk-rcpt-dlv-559"></a>

### E-STK-RCPT-DLV-559 · Delivery Stop · allow_on_submit from visited

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The field definition for Delivery Stop permits changes after submission to `visited`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L68–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L68-L77) `<module>`

---

<a id="e-stk-rcpt-dlv-560"></a>

### E-STK-RCPT-DLV-560 · Delivery Stop · declared decimal precision for distance

`data-model` · trigger `client` · applies to Delivery Stop · confidence high

The Delivery Stop definition sets the declared decimal precision `2` for `distance`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L136–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L136-L142) `<module>`

---

<a id="e-stk-rcpt-dlv-561"></a>

### E-STK-RCPT-DLV-561 · Delivery Stop · initial default for locked

`defaulting` · trigger `client` · applies to Delivery Stop · confidence high

The Delivery Stop definition sets the initial default `0` for `locked`, `visited`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L51–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L51-L57) `<module>`; [delivery_stop.json L68–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L68-L77) `<module>`

---

<a id="e-stk-rcpt-dlv-562"></a>

### E-STK-RCPT-DLV-562 · Delivery Stop · depends_on for visited

`data-model` · trigger `client` · applies to Delivery Stop · confidence high

On the Delivery Stop form, show `visited` when the field `docstatus` equals `1`. Otherwise the condition is not met.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L68–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L68-L77) `<module>`

---

<a id="e-stk-rcpt-dlv-563"></a>

### E-STK-RCPT-DLV-563 · Delivery Stop · depends_on for uom

`data-model` · trigger `client` · applies to Delivery Stop · confidence high

On the Delivery Stop form, show `uom` when the field `distance` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L159–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L159-L166) `<module>`

---

<a id="e-stk-rcpt-dlv-564"></a>

### E-STK-RCPT-DLV-564 · Delivery Trip · identity and lifecycle

`naming` · trigger `before_insert` · applies to Delivery Trip · confidence high

Delivery Trip is a standalone document that can be submitted. Its name comes from the series chosen in `naming_series`. The record title is `driver_name`. Lists are ordered by `creation` descending.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L197–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L197-L197) `<module>`; [delivery_trip.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L6-L6) `<module>`; [delivery_trip.json L192–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L192-L192) `<module>`; [delivery_trip.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L3-L3) `<module>`; [delivery_trip.json L198–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L198-L198) `<module>`; [delivery_trip.json L265–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L265-L265) `<module>`; [delivery_trip.json L262–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L262-L262) `<module>`; [delivery_trip.json L263–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L263-L263) `<module>`

---

<a id="e-stk-rcpt-dlv-565"></a>

### E-STK-RCPT-DLV-565 · Delivery Trip · role grants for Fulfillment User, Stock User, Delivery User, Delivery Manager

`permission` · trigger `called-by:has_permission` · applies to Delivery Trip · confidence high

At permission level 0, the Delivery Trip definition grants `amend`, `cancel`, `create`, `delete`, `email`, `export`, `print`, `read`, `report`, `share`, `submit`, `write` to the following roles. The roles are Fulfillment User, Stock User, Delivery User, Delivery Manager.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L200–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L200-L261) `<module>`

---

<a id="e-stk-rcpt-dlv-566"></a>

### E-STK-RCPT-DLV-566 · Delivery Trip · choices for naming_series

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The Delivery Trip form lists these choices for `naming_series` in order, `MAT-DT-.YYYY.-`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L37–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L37-L42) `<module>`

---

<a id="e-stk-rcpt-dlv-567"></a>

### E-STK-RCPT-DLV-567 · Delivery Trip · choices for status

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The Delivery Trip form lists these choices for `status` in order, `Draft`, `Scheduled`, `In Transit`, `Completed`, `Cancelled`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L145–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L145-L154) `<module>`

---

<a id="e-stk-rcpt-dlv-568"></a>

### E-STK-RCPT-DLV-568 · Delivery Trip · Link fields from company

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The Delivery Trip schema assigns the `Link` field type to `company`, `driver`, `uom`, `vehicle`, `amended_from`, `driver_address`, `employee`. For `company`, the linked document type is `Company`. For `driver`, the linked document type is `Driver`. For `uom`, the linked document type is `UOM`. For `vehicle`, the linked document type is `Vehicle`. For `amended_from`, the linked document type is `Delivery Trip`. For `driver_address`, the linked document type is `Address`. For `employee`, the linked document type is `Employee`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L43–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L43-L49) `<module>`; [delivery_trip.json L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L67-L72) `<module>`; [delivery_trip.json L88–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L88-L95) `<module>`; [delivery_trip.json L100–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L100-L106) `<module>`; [delivery_trip.json L159–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L159-L175) `<module>`; [delivery_trip.json L182–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L182-L189) `<module>`

---

<a id="e-stk-rcpt-dlv-569"></a>

### E-STK-RCPT-DLV-569 · Delivery Trip · Check fields from email_notification_sent

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The Delivery Trip schema assigns the `Check` field type to `email_notification_sent`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L54-L61) `<module>`

---

<a id="e-stk-rcpt-dlv-570"></a>

### E-STK-RCPT-DLV-570 · Delivery Trip · Data fields from driver_name

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The Delivery Trip schema assigns the `Data` field type to `driver_name`, `driver_email`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L73–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L73-L80) `<module>`; [delivery_trip.json L176–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L176-L181) `<module>`

---

<a id="e-stk-rcpt-dlv-571"></a>

### E-STK-RCPT-DLV-571 · Delivery Trip · Float fields from total_distance

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The Delivery Trip schema assigns the `Float` field type to `total_distance`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L81–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L81-L87) `<module>`

---

<a id="e-stk-rcpt-dlv-572"></a>

### E-STK-RCPT-DLV-572 · Delivery Trip · Datetime fields from departure_time

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The Delivery Trip schema assigns the `Datetime` field type to `departure_time`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L107–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L107-L113) `<module>`

---

<a id="e-stk-rcpt-dlv-573"></a>

### E-STK-RCPT-DLV-573 · Delivery Trip · Table fields from delivery_stops

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The Delivery Trip schema assigns the `Table` field type to `delivery_stops`. For `delivery_stops`, the child document type is `Delivery Stop`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L119–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L119-L125) `<module>`

---

<a id="e-stk-rcpt-dlv-574"></a>

### E-STK-RCPT-DLV-574 · Delivery Trip · reqd from company

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The field definition for Delivery Trip requires a value for `company`, `vehicle`, `departure_time`, `delivery_stops`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L43–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L43-L49) `<module>`; [delivery_trip.json L100–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L100-L113) `<module>`; [delivery_trip.json L119–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L119-L125) `<module>`

---

<a id="e-stk-rcpt-dlv-575"></a>

### E-STK-RCPT-DLV-575 · Delivery Trip · read_only from email_notification_sent

`data-model` · trigger `client` · applies to Delivery Trip · confidence high

The field definition for Delivery Trip marks these fields as read-only by default, `email_notification_sent`, `driver_name`, `total_distance`, `uom`, `status`, `amended_from`, `driver_email`, `employee`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L54-L61) `<module>`; [delivery_trip.json L73–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L73-L95) `<module>`; [delivery_trip.json L145–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L145-L154) `<module>`; [delivery_trip.json L159–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L159-L167) `<module>`; [delivery_trip.json L176–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L176-L189) `<module>`

---

<a id="e-stk-rcpt-dlv-576"></a>

### E-STK-RCPT-DLV-576 · Delivery Trip · no_copy from status

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The field definition for Delivery Trip excludes these fields from copying, `status`, `amended_from`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L145–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L145-L154) `<module>`; [delivery_trip.json L159–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L159-L167) `<module>`

---

<a id="e-stk-rcpt-dlv-577"></a>

### E-STK-RCPT-DLV-577 · Delivery Trip · allow_on_submit from email_notification_sent

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The field definition for Delivery Trip permits changes after submission to `email_notification_sent`, `section_break_15`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L54-L61) `<module>`; [delivery_trip.json L140–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L140-L144) `<module>`

---

<a id="e-stk-rcpt-dlv-578"></a>

### E-STK-RCPT-DLV-578 · Delivery Trip · declared decimal precision for total_distance

`data-model` · trigger `client` · applies to Delivery Trip · confidence high

The Delivery Trip definition sets the declared decimal precision `2` for `total_distance`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L81–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L81-L87) `<module>`

---

<a id="e-stk-rcpt-dlv-579"></a>

### E-STK-RCPT-DLV-579 · Delivery Trip · initial default for email_notification_sent

`defaulting` · trigger `client` · applies to Delivery Trip · confidence high

The Delivery Trip definition sets the initial default `0` for `email_notification_sent`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L54-L61) `<module>`

---

<a id="e-stk-rcpt-dlv-580"></a>

### E-STK-RCPT-DLV-580 · Delivery Trip · linked defaults for driver_name

`defaulting` · trigger `client` · applies to Delivery Trip · confidence high

When fetching linked values on Delivery Trip, use these field mappings. Populate `driver_name` from `driver.full_name`. Populate `employee` from `driver.employee`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L73–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L73-L80) `<module>`; [delivery_trip.json L182–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L182-L189) `<module>`

---

<a id="e-stk-rcpt-dlv-581"></a>

### E-STK-RCPT-DLV-581 · Delivery Trip · linked defaults for driver_address

`defaulting` · trigger `client` · applies to Delivery Trip · confidence high

When fetching linked values on Delivery Trip, fill only empty destinations. Populate `driver_address` from `driver.address`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L168–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L168-L175) `<module>`

---

<a id="e-stk-rcpt-dlv-582"></a>

### E-STK-RCPT-DLV-582 · Delivery Trip · depends_on for uom

`data-model` · trigger `client` · applies to Delivery Trip · confidence high

On the Delivery Trip form, show `uom` when the field `total_distance` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L88–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L88-L95) `<module>`

---

<a id="e-stk-rcpt-dlv-583"></a>

### E-STK-RCPT-DLV-583 · Delivery Trip · depends_on for calculate_arrival_time

`data-model` · trigger `client` · applies to Delivery Trip · confidence high

On the Delivery Trip form, show `calculate_arrival_time`, `optimize_route` when the field `__islocal` is falsy. Otherwise the condition is not met.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L126–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L126-L139) `<module>`

---

<a id="e-stk-rcpt-dlv-584"></a>

### E-STK-RCPT-DLV-584 · Landed Cost Item · identity and lifecycle

`data-model` · trigger `before_insert` · applies to Landed Cost Item · confidence high

Landed Cost Item is a child table; its rows live only inside a parent document and it has no submission of its own. The definition gives no naming expression. Lists are ordered by `creation` descending.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L151–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L151-L151) `<module>`; [landed_cost_item.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L4-L4) `<module>`; [landed_cost_item.json L146–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L146-L146) `<module>`; [landed_cost_item.json L155–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L155-L155) `<module>`; [landed_cost_item.json L156–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L156-L156) `<module>`

---

<a id="e-stk-rcpt-dlv-585"></a>

### E-STK-RCPT-DLV-585 · Landed Cost Item · Link fields from item_code

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The Landed Cost Item schema assigns the `Link` field type to `item_code`, `cost_center`. For `item_code`, the linked document type is `Item`. For `cost_center`, the linked document type is `Cost Center`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L26–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L26-L35) `<module>`; [landed_cost_item.json L112–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L112-L117) `<module>`

---

<a id="e-stk-rcpt-dlv-586"></a>

### E-STK-RCPT-DLV-586 · Landed Cost Item · Text Editor fields from description

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The Landed Cost Item schema assigns the `Text Editor` field type to `description`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L36–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L36-L46) `<module>`

---

<a id="e-stk-rcpt-dlv-587"></a>

### E-STK-RCPT-DLV-587 · Landed Cost Item · choices for receipt_document_type

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The Landed Cost Item form lists these choices for `receipt_document_type` in order, `Purchase Invoice`, `Purchase Receipt`, `Stock Entry`, `Subcontracting Receipt`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L47–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L47-L55) `<module>`

---

<a id="e-stk-rcpt-dlv-588"></a>

### E-STK-RCPT-DLV-588 · Landed Cost Item · Dynamic Link fields from receipt_document

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The Landed Cost Item schema assigns the `Dynamic Link` field type to `receipt_document`. For `receipt_document`, the field holding the target type is `receipt_document_type`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L56–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L56-L65) `<module>`

---

<a id="e-stk-rcpt-dlv-589"></a>

### E-STK-RCPT-DLV-589 · Landed Cost Item · Float fields from qty

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The Landed Cost Item schema assigns the `Float` field type to `qty`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L70–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L70-L76) `<module>`

---

<a id="e-stk-rcpt-dlv-590"></a>

### E-STK-RCPT-DLV-590 · Landed Cost Item · Currency fields from rate

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The Landed Cost Item schema assigns the `Currency` field type to `rate`, `amount`, `applicable_charges`. For `rate`, `amount`, `applicable_charges`, the currency reference is `Company:company:default_currency`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L77–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L77-L102) `<module>`

---

<a id="e-stk-rcpt-dlv-591"></a>

### E-STK-RCPT-DLV-591 · Landed Cost Item · Data fields from purchase_receipt_item

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The Landed Cost Item schema assigns the `Data` field type to `purchase_receipt_item`, `stock_entry_item`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L103–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L103-L111) `<module>`; [landed_cost_item.json L136–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L136-L142) `<module>`

---

<a id="e-stk-rcpt-dlv-592"></a>

### E-STK-RCPT-DLV-592 · Landed Cost Item · Check fields from is_fixed_asset

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The Landed Cost Item schema assigns the `Check` field type to `is_fixed_asset`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L127–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L127-L135) `<module>`

---

<a id="e-stk-rcpt-dlv-593"></a>

### E-STK-RCPT-DLV-593 · Landed Cost Item · reqd from item_code

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The field definition for Landed Cost Item requires a value for `item_code`, `amount`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L26–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L26-L35) `<module>`; [landed_cost_item.json L84–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L84-L94) `<module>`

---

<a id="e-stk-rcpt-dlv-594"></a>

### E-STK-RCPT-DLV-594 · Landed Cost Item · read_only from item_code

`data-model` · trigger `client` · applies to Landed Cost Item · confidence high

The field definition for Landed Cost Item marks these fields as read-only by default, `item_code`, `description`, `receipt_document_type`, `receipt_document`, `qty`, `rate`, `amount`, `purchase_receipt_item`, `is_fixed_asset`, `stock_entry_item`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L26–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L26-L65) `<module>`; [landed_cost_item.json L70–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L70-L94) `<module>`; [landed_cost_item.json L103–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L103-L111) `<module>`; [landed_cost_item.json L127–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L127-L142) `<module>`

---

<a id="e-stk-rcpt-dlv-595"></a>

### E-STK-RCPT-DLV-595 · Landed Cost Item · no_copy from receipt_document_type

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The field definition for Landed Cost Item excludes these fields from copying, `receipt_document_type`, `receipt_document`, `purchase_receipt_item`, `stock_entry_item`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L47–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L47-L65) `<module>`; [landed_cost_item.json L103–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L103-L111) `<module>`; [landed_cost_item.json L136–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L136-L142) `<module>`

---

<a id="e-stk-rcpt-dlv-596"></a>

### E-STK-RCPT-DLV-596 · Landed Cost Item · hidden from purchase_receipt_item

`data-model` · trigger `client` · applies to Landed Cost Item · confidence high

The field definition for Landed Cost Item hides these fields by default, `purchase_receipt_item`, `is_fixed_asset`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L103–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L103-L111) `<module>`; [landed_cost_item.json L127–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L127-L135) `<module>`

---

<a id="e-stk-rcpt-dlv-597"></a>

### E-STK-RCPT-DLV-597 · Landed Cost Item · initial default for is_fixed_asset

`defaulting` · trigger `client` · applies to Landed Cost Item · confidence high

The Landed Cost Item definition sets the initial default `0` for `is_fixed_asset`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L127–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L127-L135) `<module>`

---

<a id="e-stk-rcpt-dlv-598"></a>

### E-STK-RCPT-DLV-598 · Landed Cost Item · linked defaults for is_fixed_asset

`defaulting` · trigger `client` · applies to Landed Cost Item · confidence high

When fetching linked values on Landed Cost Item, use these field mappings. Populate `is_fixed_asset` from `item_code.is_fixed_asset`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L127–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L127-L135) `<module>`

---

<a id="e-stk-rcpt-dlv-599"></a>

### E-STK-RCPT-DLV-599 · Landed Cost Item · read_only_depends_on for applicable_charges

`data-model` · trigger `client` · applies to Landed Cost Item · confidence high

On the Landed Cost Item form, make read-only `applicable_charges` when the parent field `distribute_charges_based_on` differs from `Distribute Manually`. Otherwise the condition is not met.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L95–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L95-L102) `<module>`

---

<a id="e-stk-rcpt-dlv-600"></a>

### E-STK-RCPT-DLV-600 · Landed Cost Purchase Receipt · identity and lifecycle

`data-model` · trigger `before_insert` · applies to Landed Cost Purchase Receipt · confidence high

Landed Cost Purchase Receipt is a child table; its rows live only inside a parent document and it has no submission of its own. The definition gives no naming expression. Lists are ordered by `creation` ascending.

**Evidence** [landed_cost_purchase_receipt.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.py#L8-L8) `<module>`; [landed_cost_purchase_receipt.json L72–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L72-L72) `<module>`; [landed_cost_purchase_receipt.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L4-L4) `<module>`; [landed_cost_purchase_receipt.json L67–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L67-L67) `<module>`; [landed_cost_purchase_receipt.json L76–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L76-L76) `<module>`; [landed_cost_purchase_receipt.json L77–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L77-L77) `<module>`

---

<a id="e-stk-rcpt-dlv-601"></a>

### E-STK-RCPT-DLV-601 · Landed Cost Purchase Receipt · choices for receipt_document_type

`data-model` · trigger `validate` · applies to Landed Cost Purchase Receipt · confidence high

The Landed Cost Purchase Receipt form lists these choices for `receipt_document_type` in order, a blank choice, `Purchase Invoice`, `Purchase Receipt`, `Stock Entry`, `Subcontracting Receipt`.

**Evidence** [landed_cost_purchase_receipt.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.py#L8-L8) `<module>`; [landed_cost_purchase_receipt.json L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L17-L24) `<module>`

---

<a id="e-stk-rcpt-dlv-602"></a>

### E-STK-RCPT-DLV-602 · Landed Cost Purchase Receipt · Dynamic Link fields from receipt_document

`data-model` · trigger `validate` · applies to Landed Cost Purchase Receipt · confidence high

The Landed Cost Purchase Receipt schema assigns the `Dynamic Link` field type to `receipt_document`. For `receipt_document`, the field holding the target type is `receipt_document_type`.

**Evidence** [landed_cost_purchase_receipt.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.py#L8-L8) `<module>`; [landed_cost_purchase_receipt.json L25–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L25-L36) `<module>`

---

<a id="e-stk-rcpt-dlv-603"></a>

### E-STK-RCPT-DLV-603 · Landed Cost Purchase Receipt · Link fields from supplier

`data-model` · trigger `validate` · applies to Landed Cost Purchase Receipt · confidence high

The Landed Cost Purchase Receipt schema assigns the `Link` field type to `supplier`. For `supplier`, the linked document type is `Supplier`.

**Evidence** [landed_cost_purchase_receipt.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.py#L8-L8) `<module>`; [landed_cost_purchase_receipt.json L37–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L37-L44) `<module>`

---

<a id="e-stk-rcpt-dlv-604"></a>

### E-STK-RCPT-DLV-604 · Landed Cost Purchase Receipt · Date fields from posting_date

`data-model` · trigger `validate` · applies to Landed Cost Purchase Receipt · confidence high

The Landed Cost Purchase Receipt schema assigns the `Date` field type to `posting_date`.

**Evidence** [landed_cost_purchase_receipt.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.py#L8-L8) `<module>`; [landed_cost_purchase_receipt.json L50–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L50-L55) `<module>`

---

<a id="e-stk-rcpt-dlv-605"></a>

### E-STK-RCPT-DLV-605 · Landed Cost Purchase Receipt · Currency fields from grand_total

`data-model` · trigger `validate` · applies to Landed Cost Purchase Receipt · confidence high

The Landed Cost Purchase Receipt schema assigns the `Currency` field type to `grand_total`. For `grand_total`, the currency reference is `Company:company:default_currency`.

**Evidence** [landed_cost_purchase_receipt.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.py#L8-L8) `<module>`; [landed_cost_purchase_receipt.json L56–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L56-L63) `<module>`

---

<a id="e-stk-rcpt-dlv-606"></a>

### E-STK-RCPT-DLV-606 · Landed Cost Purchase Receipt · reqd from receipt_document_type

`data-model` · trigger `validate` · applies to Landed Cost Purchase Receipt · confidence high

The field definition for Landed Cost Purchase Receipt requires a value for `receipt_document_type`, `receipt_document`.

**Evidence** [landed_cost_purchase_receipt.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.py#L8-L8) `<module>`; [landed_cost_purchase_receipt.json L17–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L17-L36) `<module>`

---

<a id="e-stk-rcpt-dlv-607"></a>

### E-STK-RCPT-DLV-607 · Landed Cost Purchase Receipt · read_only from supplier

`data-model` · trigger `client` · applies to Landed Cost Purchase Receipt · confidence high

The field definition for Landed Cost Purchase Receipt marks these fields as read-only by default, `supplier`, `posting_date`, `grand_total`.

**Evidence** [landed_cost_purchase_receipt.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.py#L8-L8) `<module>`; [landed_cost_purchase_receipt.json L37–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L37-L44) `<module>`; [landed_cost_purchase_receipt.json L50–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L50-L63) `<module>`

---

<a id="e-stk-rcpt-dlv-608"></a>

### E-STK-RCPT-DLV-608 · Landed Cost Taxes and Charges · identity and lifecycle

`data-model` · trigger `before_insert` · applies to Landed Cost Taxes and Charges · confidence high

Landed Cost Taxes and Charges is a child table; its rows live only inside a parent document and it has no submission of its own. The definition gives no naming expression. Lists are ordered by `creation` descending.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L175–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L175-L175) `<module>`; [landed_cost_taxes_and_charges.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L5-L5) `<module>`; [landed_cost_taxes_and_charges.json L170–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L170-L170) `<module>`; [landed_cost_taxes_and_charges.json L179–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L179-L179) `<module>`; [landed_cost_taxes_and_charges.json L180–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L180-L180) `<module>`

---

<a id="e-stk-rcpt-dlv-609"></a>

### E-STK-RCPT-DLV-609 · Landed Cost Taxes and Charges · Small Text fields from description

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The Landed Cost Taxes and Charges schema assigns the `Small Text` field type to `description`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L30–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L30-L36) `<module>`

---

<a id="e-stk-rcpt-dlv-610"></a>

### E-STK-RCPT-DLV-610 · Landed Cost Taxes and Charges · Currency fields from amount

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The Landed Cost Taxes and Charges schema assigns the `Currency` field type to `amount`, `base_amount`. For `amount`, the currency reference is `account_currency`. For `base_amount`, the currency reference is `Company:company:default_currency`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L42–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L42-L50) `<module>`; [landed_cost_taxes_and_charges.json L73–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L73-L79) `<module>`

---

<a id="e-stk-rcpt-dlv-611"></a>

### E-STK-RCPT-DLV-611 · Landed Cost Taxes and Charges · Link fields from expense_account

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The Landed Cost Taxes and Charges schema assigns the `Link` field type to `expense_account`, `account_currency`, `work_order`, `cost_center`, `project`. For `expense_account`, the linked document type is `Account`. For `account_currency`, the linked document type is `Currency`. For `work_order`, the linked document type is `Work Order`. For `cost_center`, the linked document type is `Cost Center`. For `project`, the linked document type is `Project`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L51–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L51-L66) `<module>`; [landed_cost_taxes_and_charges.json L128–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L128-L136) `<module>`; [landed_cost_taxes_and_charges.json L151–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L151-L156) `<module>`; [landed_cost_taxes_and_charges.json L161–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L161-L166) `<module>`

---

<a id="e-stk-rcpt-dlv-612"></a>

### E-STK-RCPT-DLV-612 · Landed Cost Taxes and Charges · Float fields from exchange_rate

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The Landed Cost Taxes and Charges schema assigns the `Float` field type to `exchange_rate`, `qty`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L67-L72) `<module>`; [landed_cost_taxes_and_charges.json L102–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L102-L110) `<module>`

---

<a id="e-stk-rcpt-dlv-613"></a>

### E-STK-RCPT-DLV-613 · Landed Cost Taxes and Charges · Check fields from has_corrective_cost

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The Landed Cost Taxes and Charges schema assigns the `Check` field type to `has_corrective_cost`, `has_operating_cost`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L80–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L80-L93) `<module>`

---

<a id="e-stk-rcpt-dlv-614"></a>

### E-STK-RCPT-DLV-614 · Landed Cost Taxes and Charges · Data fields from operation_id

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The Landed Cost Taxes and Charges schema assigns the `Data` field type to `operation_id`, `operating_component`, `item_row`, `subcontracting_order_cost`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L94–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L94-L101) `<module>`; [landed_cost_taxes_and_charges.json L111–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L111-L127) `<module>`; [landed_cost_taxes_and_charges.json L137–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L137-L145) `<module>`

---

<a id="e-stk-rcpt-dlv-615"></a>

### E-STK-RCPT-DLV-615 · Landed Cost Taxes and Charges · reqd from description

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The field definition for Landed Cost Taxes and Charges requires a value for `description`, `amount`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L30–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L30-L36) `<module>`; [landed_cost_taxes_and_charges.json L42–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L42-L50) `<module>`

---

<a id="e-stk-rcpt-dlv-616"></a>

### E-STK-RCPT-DLV-616 · Landed Cost Taxes and Charges · non_negative from qty

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The field definition for Landed Cost Taxes and Charges disallows negative input for `qty`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L102–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L102-L110) `<module>`

---

<a id="e-stk-rcpt-dlv-617"></a>

### E-STK-RCPT-DLV-617 · Landed Cost Taxes and Charges · read_only from account_currency

`data-model` · trigger `client` · applies to Landed Cost Taxes and Charges · confidence high

The field definition for Landed Cost Taxes and Charges marks these fields as read-only by default, `account_currency`, `base_amount`, `has_corrective_cost`, `has_operating_cost`, `operation_id`, `qty`, `operating_component`, `item_row`, `work_order`, `subcontracting_order_cost`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L60–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L60-L66) `<module>`; [landed_cost_taxes_and_charges.json L73–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L73-L145) `<module>`

---

<a id="e-stk-rcpt-dlv-618"></a>

### E-STK-RCPT-DLV-618 · Landed Cost Taxes and Charges · no_copy from operation_id

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The field definition for Landed Cost Taxes and Charges excludes these fields from copying, `operation_id`, `qty`, `operating_component`, `item_row`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L94–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L94-L127) `<module>`

---

<a id="e-stk-rcpt-dlv-619"></a>

### E-STK-RCPT-DLV-619 · Landed Cost Taxes and Charges · hidden from operation_id

`data-model` · trigger `client` · applies to Landed Cost Taxes and Charges · confidence high

The field definition for Landed Cost Taxes and Charges hides these fields by default, `operation_id`, `qty`, `operating_component`, `item_row`, `work_order`, `subcontracting_order_cost`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L94–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L94-L145) `<module>`

---

<a id="e-stk-rcpt-dlv-620"></a>

### E-STK-RCPT-DLV-620 · Landed Cost Taxes and Charges · declared decimal precision for exchange_rate

`data-model` · trigger `client` · applies to Landed Cost Taxes and Charges · confidence high

The Landed Cost Taxes and Charges definition sets the declared decimal precision `9` for `exchange_rate`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L67-L72) `<module>`

---

<a id="e-stk-rcpt-dlv-621"></a>

### E-STK-RCPT-DLV-621 · Landed Cost Taxes and Charges · initial default for has_corrective_cost

`defaulting` · trigger `client` · applies to Landed Cost Taxes and Charges · confidence high

The Landed Cost Taxes and Charges definition sets the initial default `0` for `has_corrective_cost`, `has_operating_cost`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L80–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L80-L93) `<module>`

---

<a id="e-stk-rcpt-dlv-622"></a>

### E-STK-RCPT-DLV-622 · Landed Cost Taxes and Charges · depends_on for expense_account

`data-model` · trigger `client` · applies to Landed Cost Taxes and Charges · confidence high

On the Landed Cost Taxes and Charges form, show `expense_account` when the parent company's perpetual inventory switch is enabled. Otherwise the condition is not met. The switch is the company's `enable_perpetual_inventory` as cached in the browser; when the company is missing or not cached the condition is false.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L51–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L51-L59) `<module>`; [utils.js L135–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L135-L142) `<module>`

---

<a id="e-stk-rcpt-dlv-623"></a>

### E-STK-RCPT-DLV-623 · Landed Cost Taxes and Charges · read_only_depends_on for amount

`data-model` · trigger `client` · applies to Landed Cost Taxes and Charges · confidence high

On the Landed Cost Taxes and Charges form, make read-only `amount` when the field `subcontracting_order_cost` is truthy. Otherwise the condition is not met.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L42–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L42-L50) `<module>`

---

<a id="e-stk-rcpt-dlv-624"></a>

### E-STK-RCPT-DLV-624 · Landed Cost Taxes and Charges · mandatory_depends_on for expense_account

`data-model` · trigger `client` · applies to Landed Cost Taxes and Charges · confidence high

On the Landed Cost Taxes and Charges form, require `expense_account` when the parent company's perpetual inventory switch is enabled. Otherwise the condition is not met. The switch is the company's `enable_perpetual_inventory` as cached in the browser; when the company is missing or not cached the condition is false.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L51–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L51-L59) `<module>`; [utils.js L135–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L135-L142) `<module>`

---

<a id="e-stk-rcpt-dlv-625"></a>

### E-STK-RCPT-DLV-625 · Landed Cost Vendor Invoice · identity and lifecycle

`data-model` · trigger `before_insert` · applies to Landed Cost Vendor Invoice · confidence high

Landed Cost Vendor Invoice is a child table; its rows live only inside a parent document and it has no submission of its own. The definition gives no naming expression. Records may be renamed. Lists are ordered by `creation` descending.

**Evidence** [landed_cost_vendor_invoice.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.py#L8-L8) `<module>`; [landed_cost_vendor_invoice.json L37–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.json#L37-L37) `<module>`; [landed_cost_vendor_invoice.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.json#L5-L5) `<module>`; [landed_cost_vendor_invoice.json L32–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.json#L32-L32) `<module>`; [landed_cost_vendor_invoice.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.json#L3-L3) `<module>`; [landed_cost_vendor_invoice.json L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.json#L41-L41) `<module>`; [landed_cost_vendor_invoice.json L42–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.json#L42-L42) `<module>`

---

<a id="e-stk-rcpt-dlv-626"></a>

### E-STK-RCPT-DLV-626 · Landed Cost Vendor Invoice · Link fields from vendor_invoice

`data-model` · trigger `validate` · applies to Landed Cost Vendor Invoice · confidence high

The Landed Cost Vendor Invoice schema assigns the `Link` field type to `vendor_invoice`. For `vendor_invoice`, the linked document type is `Purchase Invoice`.

**Evidence** [landed_cost_vendor_invoice.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.py#L8-L8) `<module>`; [landed_cost_vendor_invoice.json L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.json#L13-L20) `<module>`

---

<a id="e-stk-rcpt-dlv-627"></a>

### E-STK-RCPT-DLV-627 · Landed Cost Vendor Invoice · Currency fields from amount

`data-model` · trigger `validate` · applies to Landed Cost Vendor Invoice · confidence high

The Landed Cost Vendor Invoice schema assigns the `Currency` field type to `amount`. For `amount`, the currency reference is `Company:company:default_currency`.

**Evidence** [landed_cost_vendor_invoice.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.py#L8-L8) `<module>`; [landed_cost_vendor_invoice.json L21–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.json#L21-L28) `<module>`

---

<a id="e-stk-rcpt-dlv-628"></a>

### E-STK-RCPT-DLV-628 · Landed Cost Vendor Invoice · read_only from amount

`data-model` · trigger `client` · applies to Landed Cost Vendor Invoice · confidence high

The field definition for Landed Cost Vendor Invoice marks these fields as read-only by default, `amount`.

**Evidence** [landed_cost_vendor_invoice.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.py#L8-L8) `<module>`; [landed_cost_vendor_invoice.json L21–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.json#L21-L28) `<module>`

---

<a id="e-stk-rcpt-dlv-629"></a>

### E-STK-RCPT-DLV-629 · Landed Cost Voucher · identity and lifecycle

`naming` · trigger `before_insert` · applies to Landed Cost Voucher · confidence high

Landed Cost Voucher is a standalone document that can be submitted. Its name comes from the series chosen in `naming_series`. Lists are ordered by `creation` descending.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L171–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L171-L171) `<module>`; [landed_cost_voucher.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L6-L6) `<module>`; [landed_cost_voucher.json L166–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L166-L166) `<module>`; [landed_cost_voucher.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L3-L3) `<module>`; [landed_cost_voucher.json L172–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L172-L172) `<module>`; [landed_cost_voucher.json L191–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L191-L191) `<module>`; [landed_cost_voucher.json L192–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L192-L192) `<module>`

---

<a id="e-stk-rcpt-dlv-630"></a>

### E-STK-RCPT-DLV-630 · Landed Cost Voucher · role grants for Stock Manager

`permission` · trigger `called-by:has_permission` · applies to Landed Cost Voucher · confidence high

At permission level 0, the Landed Cost Voucher definition grants `amend`, `cancel`, `create`, `delete`, `export`, `read`, `report`, `share`, `submit`, `write` to the following roles. The roles are Stock Manager.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L174–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L174-L188) `<module>`

---

<a id="e-stk-rcpt-dlv-631"></a>

### E-STK-RCPT-DLV-631 · Landed Cost Voucher · choices for naming_series

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The Landed Cost Voucher form lists these choices for `naming_series` in order, `MAT-LCV-.YYYY.-`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L33–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L33-L42) `<module>`

---

<a id="e-stk-rcpt-dlv-632"></a>

### E-STK-RCPT-DLV-632 · Landed Cost Voucher · choices for distribute_charges_based_on

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The Landed Cost Voucher form lists these choices for `distribute_charges_based_on` in order, `Qty`, `Amount`, `Distribute Manually`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L106–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L106-L112) `<module>`

---

<a id="e-stk-rcpt-dlv-633"></a>

### E-STK-RCPT-DLV-633 · Landed Cost Voucher · Link fields from company

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The Landed Cost Voucher schema assigns the `Link` field type to `company`, `amended_from`. For `company`, the linked document type is `Company`. For `amended_from`, the linked document type is `Landed Cost Voucher`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L43–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L43-L52) `<module>`; [landed_cost_voucher.json L113–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L113-L121) `<module>`

---

<a id="e-stk-rcpt-dlv-634"></a>

### E-STK-RCPT-DLV-634 · Landed Cost Voucher · Table fields from purchase_receipts

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The Landed Cost Voucher schema assigns the `Table` field type to `purchase_receipts`, `items`, `taxes`, `vendor_invoices`. For `purchase_receipts`, the child document type is `Landed Cost Purchase Receipt`. For `items`, the child document type is `Landed Cost Item`. For `taxes`, the child document type is `Landed Cost Taxes and Charges`. For `vendor_invoices`, the child document type is `Landed Cost Vendor Invoice`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L53–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L53-L59) `<module>`; [landed_cost_voucher.json L70–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L70-L77) `<module>`; [landed_cost_voucher.json L83–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L83-L89) `<module>`; [landed_cost_voucher.json L147–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L147-L152) `<module>`

---

<a id="e-stk-rcpt-dlv-635"></a>

### E-STK-RCPT-DLV-635 · Landed Cost Voucher · Currency fields from total_taxes_and_charges

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The Landed Cost Voucher schema assigns the `Currency` field type to `total_taxes_and_charges`, `total_vendor_invoices_cost`. For `total_taxes_and_charges`, `total_vendor_invoices_cost`, the currency reference is `Company:company:default_currency`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L94–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L94-L101) `<module>`; [landed_cost_voucher.json L153–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L153-L161) `<module>`

---

<a id="e-stk-rcpt-dlv-636"></a>

### E-STK-RCPT-DLV-636 · Landed Cost Voucher · Date fields from posting_date

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The Landed Cost Voucher schema assigns the `Date` field type to `posting_date`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L135–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L135-L141) `<module>`

---

<a id="e-stk-rcpt-dlv-637"></a>

### E-STK-RCPT-DLV-637 · Landed Cost Voucher · reqd from naming_series

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The field definition for Landed Cost Voucher requires a value for `naming_series`, `company`, `purchase_receipts`, `items`, `taxes`, `total_taxes_and_charges`, `distribute_charges_based_on`, `posting_date`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L33–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L33-L59) `<module>`; [landed_cost_voucher.json L70–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L70-L77) `<module>`; [landed_cost_voucher.json L83–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L83-L89) `<module>`; [landed_cost_voucher.json L94–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L94-L101) `<module>`; [landed_cost_voucher.json L106–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L106-L112) `<module>`; [landed_cost_voucher.json L135–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L135-L141) `<module>`

---

<a id="e-stk-rcpt-dlv-638"></a>

### E-STK-RCPT-DLV-638 · Landed Cost Voucher · read_only from total_taxes_and_charges

`data-model` · trigger `client` · applies to Landed Cost Voucher · confidence high

The field definition for Landed Cost Voucher marks these fields as read-only by default, `total_taxes_and_charges`, `amended_from`, `total_vendor_invoices_cost`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L94–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L94-L101) `<module>`; [landed_cost_voucher.json L113–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L113-L121) `<module>`; [landed_cost_voucher.json L153–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L153-L161) `<module>`

---

<a id="e-stk-rcpt-dlv-639"></a>

### E-STK-RCPT-DLV-639 · Landed Cost Voucher · no_copy from naming_series

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The field definition for Landed Cost Voucher excludes these fields from copying, `naming_series`, `items`, `amended_from`, `total_vendor_invoices_cost`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L33–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L33-L42) `<module>`; [landed_cost_voucher.json L70–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L70-L77) `<module>`; [landed_cost_voucher.json L113–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L113-L121) `<module>`; [landed_cost_voucher.json L153–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L153-L161) `<module>`

---

<a id="e-stk-rcpt-dlv-640"></a>

### E-STK-RCPT-DLV-640 · Landed Cost Voucher · set_only_once from naming_series

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The field definition for Landed Cost Voucher permits initial assignment only for `naming_series`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L33–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L33-L42) `<module>`

---

<a id="e-stk-rcpt-dlv-641"></a>

### E-STK-RCPT-DLV-641 · Landed Cost Voucher · remember_last_selected_value from company

`data-model` · trigger `client` · applies to Landed Cost Voucher · confidence high

The field definition for Landed Cost Voucher remembers the last selection for `company`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L43–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L43-L52) `<module>`

---

<a id="e-stk-rcpt-dlv-642"></a>

### E-STK-RCPT-DLV-642 · Landed Cost Voucher · initial default for posting_date

`defaulting` · trigger `client` · applies to Landed Cost Voucher · confidence high

The Landed Cost Voucher definition sets the initial default `Today` for `posting_date`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L135–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L135-L141) `<module>`

---

<a id="e-stk-rcpt-dlv-643"></a>

### E-STK-RCPT-DLV-643 · Packed Item · identity and lifecycle

`data-model` · trigger `before_insert` · applies to Packed Item · confidence high

Packed Item is a child table; its rows live only inside a parent document and it has no submission of its own. The definition gives no naming expression. Changes to records are tracked. Lists are ordered by `creation` descending.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L366–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L366-L366) `<module>`; [packed_item.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L4-L4) `<module>`; [packed_item.json L361–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L361-L361) `<module>`; [packed_item.json L373–373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L373-L373) `<module>`; [packed_item.json L370–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L370-L370) `<module>`; [packed_item.json L371–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L371-L371) `<module>`

---

<a id="e-stk-rcpt-dlv-644"></a>

### E-STK-RCPT-DLV-644 · Packed Item · Link fields from parent_item

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The Packed Item schema assigns the `Link` field type to `parent_item`, `item_code`, `warehouse`, `target_warehouse`, `batch_no`, `uom`, `serial_and_batch_bundle`. For `parent_item`, `item_code`, the linked document type is `Item`. For `warehouse`, `target_warehouse`, the linked document type is `Warehouse`. For `batch_no`, the linked document type is `Batch`. For `uom`, the linked document type is `UOM`. For `serial_and_batch_bundle`, the linked document type is `Serial and Batch Bundle`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L50–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L50-L69) `<module>`; [packed_item.json L96–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L96-L111) `<module>`; [packed_item.json L140–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L140-L145) `<module>`; [packed_item.json L174–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L174-L182) `<module>`; [packed_item.json L302–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L302-L310) `<module>`

---

<a id="e-stk-rcpt-dlv-645"></a>

### E-STK-RCPT-DLV-645 · Packed Item · Data fields from item_name

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The Packed Item schema assigns the `Data` field type to `item_name`, `prevdoc_doctype`, `parent_detail_docname`, `sales_order_packed_item`, `return_against_packed_item`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L70–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L70-L77) `<module>`; [packed_item.json L193–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L193-L233) `<module>`

---

<a id="e-stk-rcpt-dlv-646"></a>

### E-STK-RCPT-DLV-646 · Packed Item · Text Editor fields from description

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The Packed Item schema assigns the `Text Editor` field type to `description`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L82–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L82-L91) `<module>`

---

<a id="e-stk-rcpt-dlv-647"></a>

### E-STK-RCPT-DLV-647 · Packed Item · Float fields from qty

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The Packed Item schema assigns the `Float` field type to `qty`, `actual_qty`, `projected_qty`, `actual_batch_qty`, `conversion_factor`, `ordered_qty`, `picked_qty`, `packed_qty`, `received_qty`, `requested_qty`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L116–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L116-L124) `<module>`; [packed_item.json L150–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L150-L169) `<module>`; [packed_item.json L234–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L234-L242) `<module>`; [packed_item.json L251–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L251-L256) `<module>`; [packed_item.json L266–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L266-L301) `<module>`; [packed_item.json L339–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L339-L347) `<module>`

---

<a id="e-stk-rcpt-dlv-648"></a>

### E-STK-RCPT-DLV-648 · Packed Item · Text fields from serial_no

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The Packed Item schema assigns the `Text` field type to `serial_no`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L130–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L130-L135) `<module>`

---

<a id="e-stk-rcpt-dlv-649"></a>

### E-STK-RCPT-DLV-649 · Packed Item · Check fields from page_break

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The Packed Item schema assigns the `Check` field type to `page_break`, `use_serial_batch_fields`, `delivered_by_supplier`, `reserve_stock`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L183–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L183-L192) `<module>`; [packed_item.json L317–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L317-L322) `<module>`; [packed_item.json L332–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L332-L338) `<module>`; [packed_item.json L348–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L348-L357) `<module>`

---

<a id="e-stk-rcpt-dlv-650"></a>

### E-STK-RCPT-DLV-650 · Packed Item · Currency fields from incoming_rate

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The Packed Item schema assigns the `Currency` field type to `incoming_rate`, `rate`. For `rate`, the currency reference is `currency`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L243–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L243-L250) `<module>`; [packed_item.json L257–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L257-L265) `<module>`

---

<a id="e-stk-rcpt-dlv-651"></a>

### E-STK-RCPT-DLV-651 · Packed Item · non_negative from packed_qty

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The field definition for Packed Item disallows negative input for `packed_qty`, `received_qty`, `requested_qty`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L281–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L281-L301) `<module>`; [packed_item.json L339–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L339-L347) `<module>`

---

<a id="e-stk-rcpt-dlv-652"></a>

### E-STK-RCPT-DLV-652 · Packed Item · read_only from parent_item

`data-model` · trigger `client` · applies to Packed Item · confidence high

The field definition for Packed Item marks these fields as read-only by default, `parent_item`, `item_code`, `item_name`, `qty`, `actual_qty`, `projected_qty`, `uom`, `page_break`, `prevdoc_doctype`, `parent_detail_docname`, `sales_order_packed_item`, `return_against_packed_item`, `actual_batch_qty`, `incoming_rate`, `rate`, `ordered_qty`, `picked_qty`, `packed_qty`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L50–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L50-L77) `<module>`; [packed_item.json L116–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L116-L124) `<module>`; [packed_item.json L150–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L150-L169) `<module>`; [packed_item.json L174–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L174-L250) `<module>`; [packed_item.json L257–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L257-L290) `<module>`

---

<a id="e-stk-rcpt-dlv-653"></a>

### E-STK-RCPT-DLV-653 · Packed Item · read_only from received_qty

`data-model` · trigger `client` · applies to Packed Item · confidence high

The field definition for Packed Item marks these fields as read-only by default, `received_qty`, `delivered_by_supplier`, `requested_qty`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L291–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L291-L301) `<module>`; [packed_item.json L332–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L332-L347) `<module>`

---

<a id="e-stk-rcpt-dlv-654"></a>

### E-STK-RCPT-DLV-654 · Packed Item · no_copy from actual_qty

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The field definition for Packed Item excludes these fields from copying, `actual_qty`, `projected_qty`, `parent_detail_docname`, `sales_order_packed_item`, `return_against_packed_item`, `actual_batch_qty`, `incoming_rate`, `ordered_qty`, `picked_qty`, `packed_qty`, `received_qty`, `serial_and_batch_bundle`, `reserve_stock`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L150–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L150-L169) `<module>`; [packed_item.json L203–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L203-L250) `<module>`; [packed_item.json L266–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L266-L310) `<module>`; [packed_item.json L348–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L348-L357) `<module>`

---

<a id="e-stk-rcpt-dlv-655"></a>

### E-STK-RCPT-DLV-655 · Packed Item · hidden from prevdoc_doctype

`data-model` · trigger `client` · applies to Packed Item · confidence high

The field definition for Packed Item hides these fields by default, `prevdoc_doctype`, `parent_detail_docname`, `sales_order_packed_item`, `return_against_packed_item`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L193–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L193-L233) `<module>`

---

<a id="e-stk-rcpt-dlv-656"></a>

### E-STK-RCPT-DLV-656 · Packed Item · allow_on_submit from actual_qty

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The field definition for Packed Item permits changes after submission to `actual_qty`, `projected_qty`, `page_break`, `ordered_qty`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L150–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L150-L169) `<module>`; [packed_item.json L183–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L183-L192) `<module>`; [packed_item.json L266–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L266-L273) `<module>`

---

<a id="e-stk-rcpt-dlv-657"></a>

### E-STK-RCPT-DLV-657 · Packed Item · declared decimal precision for conversion_factor

`data-model` · trigger `client` · applies to Packed Item · confidence high

The Packed Item definition sets the declared decimal precision `9` for `conversion_factor`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L251–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L251-L256) `<module>`

---

<a id="e-stk-rcpt-dlv-658"></a>

### E-STK-RCPT-DLV-658 · Packed Item · initial default for page_break

`defaulting` · trigger `client` · applies to Packed Item · confidence high

The Packed Item definition sets the initial default `0` for `page_break`, `packed_qty`, `received_qty`, `use_serial_batch_fields`, `delivered_by_supplier`, `requested_qty`, `reserve_stock`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L183–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L183-L192) `<module>`; [packed_item.json L281–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L281-L301) `<module>`; [packed_item.json L317–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L317-L322) `<module>`; [packed_item.json L332–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L332-L357) `<module>`

---

<a id="e-stk-rcpt-dlv-659"></a>

### E-STK-RCPT-DLV-659 · Packed Item · depends_on for section_break_9

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, show `section_break_9` when the parent type is neither Sales Order nor Quotation. Otherwise the condition is not met.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L125–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L125-L129) `<module>`

---

<a id="e-stk-rcpt-dlv-660"></a>

### E-STK-RCPT-DLV-660 · Packed Item · depends_on for serial_no

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, show `serial_no` when the field `use_serial_batch_fields` strictly equals `1`. Otherwise the condition is not met.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L130–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L130-L135) `<module>`

---

<a id="e-stk-rcpt-dlv-661"></a>

### E-STK-RCPT-DLV-661 · Packed Item · depends_on for actual_batch_qty

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, show `actual_batch_qty` when the field `batch_no` is truthy. Otherwise the condition is not met.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L234–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L234-L242) `<module>`

---

<a id="e-stk-rcpt-dlv-662"></a>

### E-STK-RCPT-DLV-662 · Packed Item · depends_on for packed_qty

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, show `packed_qty` when the field `packed_qty` is truthy. Otherwise the condition is not met.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L281–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L281-L290) `<module>`

---

<a id="e-stk-rcpt-dlv-663"></a>

### E-STK-RCPT-DLV-663 · Packed Item · depends_on for received_qty

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, show `received_qty` when the field `received_qty` is truthy. Otherwise the condition is not met.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L291–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L291-L301) `<module>`

---

<a id="e-stk-rcpt-dlv-664"></a>

### E-STK-RCPT-DLV-664 · Packed Item · depends_on for serial_and_batch_bundle

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, show `serial_and_batch_bundle`, `pick_serial_and_batch` when the field `use_serial_batch_fields` strictly equals `0` or the field `docstatus` strictly equals `1`. Otherwise the condition is not met.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L302–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L302-L316) `<module>`

---

<a id="e-stk-rcpt-dlv-665"></a>

### E-STK-RCPT-DLV-665 · Packed Item · depends_on for section_break_bgys

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, show `section_break_bgys` when the field `use_serial_batch_fields` strictly equals `1` and the parent type is neither Sales Order nor Quotation. Otherwise the condition is not met.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L323–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L323-L327) `<module>`

---

<a id="e-stk-rcpt-dlv-666"></a>

### E-STK-RCPT-DLV-666 · Packed Item · depends_on for reserve_stock

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, show `reserve_stock` when the parent field `reserve_stock` is truthy. Otherwise the condition is not met.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L348–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L348-L357) `<module>`

---
