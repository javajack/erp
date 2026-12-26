---
title: "E-STK-RCPT-DLV: rules 427 to 546"
description: "Rule catalogue for Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection, part 5 of 9."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 9 for [Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection](/kb/inventory/e-stk-rcpt-dlv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rcpt-dlv-427"></a>

### E-STK-RCPT-DLV-427 · Unsubmitted inspection

`validation` · trigger `validate` · applies to Quality Inspection, Delivery Note, Purchase Receipt, Purchase Invoice, Sales Invoice, Subcontracting Receipt · confidence high

At submission for a required inspection without an exemption read its stored document status. Any value other than submitted invokes `action_if_quality_inspection_is_not_submitted`. Stop blocks the transaction, any other action raises an orange alert and continues. A submitted inspection bypasses this alert.

**Conditions**

- At submission for a required inspection without an exemption read its stored document status.

**Settings**

- Stock Settings `action_if_quality_inspection_is_not_submitted` chooses blocking or warning. The schema defaults `action_if_quality_inspection_is_not_submitted` to Stop.

**Refused when**

- When Stop is configured and the inspection is unsubmitted, identify the item and link to the inspection needing submission.

**Evidence** [quality_inspection.py L741–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L741-L753) `validate_qi_reference`; [stock_controller.py L2104–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2104-L2119) `StockController.validate_inspection`; [stock_controller.py L2132–2146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2132-L2146) `StockController.validate_qi_submission`; [stock_settings.json L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L132-L138) `<module>`

**Tests cited** `TestQualityInspection.test_qa_not_submit`

---

<a id="e-stk-rcpt-dlv-428"></a>

### E-STK-RCPT-DLV-428 · Unaccepted inspection

`validation` · trigger `validate` · applies to Quality Inspection, Delivery Note, Purchase Receipt, Purchase Invoice, Sales Invoice, Subcontracting Receipt · confidence high

At submission for a required inspection without an exemption, after the submission check read the inspection decision independently. Any value other than Accepted uses `action_if_quality_inspection_is_rejected`. Stop blocks submission, otherwise display an orange alert. Accepted results continue silently.

**Conditions**

- At submission for a required inspection without an exemption, after the submission check read the inspection decision independently.
- Stop blocks submission, otherwise display an orange alert.

**Settings**

- Stock Settings `action_if_quality_inspection_is_rejected` chooses blocking or warning. The schema defaults `action_if_quality_inspection_is_rejected` to Stop.

**Refused when**

- Under Stop, a decision other than Accepted blocks the row and identifies the inspection and item.

**Edge cases**

- Stop blocks submission, otherwise display an orange alert.

**Evidence** [quality_inspection.py L741–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L741-L753) `validate_qi_reference`; [stock_controller.py L2104–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2104-L2119) `StockController.validate_inspection`; [stock_controller.py L2147–2160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2147-L2160) `StockController.validate_qi_rejection`; [stock_settings.json L269–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L269-L275) `<module>`

**Tests cited** `TestQualityInspection.test_rejected_qi_validation`

---

<a id="e-stk-rcpt-dlv-429"></a>

### E-STK-RCPT-DLV-429 · Delivery Note · identity and lifecycle

`naming` · trigger `before_insert` · applies to Delivery Note · confidence high

Delivery Note is a standalone document that can be submitted. Its name comes from the series chosen in `naming_series`. Changes to records are tracked; which users have seen a record is tracked; records may be imported; automatic repetition is allowed. The record title is `customer_name`. Link searches also look at `status`, `customer`, `customer_name`, `territory`, `base_grand_total`. Its activity is also shown on the timeline of the record in `customer`. Lists are ordered by `creation` descending.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1478–1478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1478-L1478) `<module>`; [delivery_note.json L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L8-L8) `<module>`; [delivery_note.json L1473–1473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1473-L1473) `<module>`; [delivery_note.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L5-L5) `<module>`; [delivery_note.json L1479–1479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1479-L1479) `<module>`; [delivery_note.json L1574–1574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1574-L1574) `<module>`; [delivery_note.json L1575–1575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1575-L1575) `<module>`; [delivery_note.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L4-L4) `<module>`; [delivery_note.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L3-L3) `<module>`; [delivery_note.json L1573–1573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1573-L1573) `<module>`; [delivery_note.json L1567–1567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1567-L1567) `<module>`; [delivery_note.json L1572–1572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1572-L1572) `<module>`; [delivery_note.json L1569–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1569-L1569) `<module>`; [delivery_note.json L1570–1570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1570-L1570) `<module>`

---

<a id="e-stk-rcpt-dlv-430"></a>

### E-STK-RCPT-DLV-430 · Delivery Note · role grants for Stock User, Stock Manager, Sales User

`permission` · trigger `called-by:has_permission` · applies to Delivery Note · confidence high

At permission level 0, the Delivery Note definition grants `amend`, `cancel`, `create`, `delete`, `email`, `print`, `read`, `report`, `share`, `submit`, `write` to the following roles. The roles are Stock User, Stock Manager, Sales User.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1481–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1481-L1565) `<module>`

---

<a id="e-stk-rcpt-dlv-431"></a>

### E-STK-RCPT-DLV-431 · Delivery Note · role grants for Accounts User

`permission` · trigger `called-by:has_permission` · applies to Delivery Note · confidence high

At permission level 0, the Delivery Note definition grants `read`, `report` to the following roles. The roles are Accounts User.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1481–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1481-L1565) `<module>`

---

<a id="e-stk-rcpt-dlv-432"></a>

### E-STK-RCPT-DLV-432 · Delivery Note · role grants for Stock Manager

`permission` · trigger `called-by:has_permission` · applies to Delivery Note · confidence high

At permission level 1, the Delivery Note definition grants `read`, `write` to the following roles. The roles are Stock Manager.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1481–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1481-L1565) `<module>`

---

<a id="e-stk-rcpt-dlv-433"></a>

### E-STK-RCPT-DLV-433 · Delivery Note · role grants for Delivery User, Delivery Manager

`permission` · trigger `called-by:has_permission` · applies to Delivery Note · confidence high

At permission level 0, the Delivery Note definition grants `amend`, `cancel`, `create`, `delete`, `email`, `export`, `print`, `read`, `report`, `share`, `submit`, `write` to the following roles. The roles are Delivery User, Delivery Manager.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1481–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1481-L1565) `<module>`

---

<a id="e-stk-rcpt-dlv-434"></a>

### E-STK-RCPT-DLV-434 · Delivery Note · choices for naming_series

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note form lists these choices for `naming_series` in order, `MAT-DN-.YYYY.-`, `MAT-DN-RET-.YYYY.-`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L179–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L179-L190) `<module>`

---

<a id="e-stk-rcpt-dlv-435"></a>

### E-STK-RCPT-DLV-435 · Delivery Note · choices for apply_discount_on

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note form lists these choices for `apply_discount_on` in order, a blank choice, `Grand Total`, `Net Total`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L729–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L729-L736) `<module>`

---

<a id="e-stk-rcpt-dlv-436"></a>

### E-STK-RCPT-DLV-436 · Delivery Note · choices for status

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note form lists these choices for `status` in order, a blank choice, `Draft`, `To Bill`, `Partially Billed`, `Completed`, `Return`, `Return Issued`, `Cancelled`, `Closed`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1073–1090](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1073-L1090) `<module>`

---

<a id="e-stk-rcpt-dlv-437"></a>

### E-STK-RCPT-DLV-437 · Delivery Note · Link fields from customer

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Link` field type to `customer`, `amended_from`, `company`, `return_against`, `shipping_address_name`, `contact_person`, `customer_address`, `company_address`, `currency`, `selling_price_list`, `price_list_currency`, `set_warehouse`. For `customer`, the linked document type is `Customer`. For `amended_from`, `return_against`, the linked document type is `Delivery Note`. For `company`, the linked document type is `Company`. For `shipping_address_name`, `customer_address`, `company_address`, the linked document type is `Address`. For `contact_person`, the linked document type is `Contact`. For `currency`, `price_list_currency`, the linked document type is `Currency`. For `selling_price_list`, the linked document type is `Price List`. For `set_warehouse`, the linked document type is `Warehouse`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L191–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L191-L202) `<module>`; [delivery_note.json L218–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L218-L245) `<module>`; [delivery_note.json L297–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L297-L307) `<module>`; [delivery_note.json L348–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L348-L354) `<module>`; [delivery_note.json L361–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L361-L367) `<module>`; [delivery_note.json L397–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L397-L404) `<module>`; [delivery_note.json L417–422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L417-L422) `<module>`; [delivery_note.json L437–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L437-L447) `<module>`; [delivery_note.json L463–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L463-L481) `<module>`; [delivery_note.json L499–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L499-L506) `<module>`

---

<a id="e-stk-rcpt-dlv-438"></a>

### E-STK-RCPT-DLV-438 · Delivery Note · Link fields from tax_category

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Link` field type to `tax_category`, `shipping_rule`, `taxes_and_charges`, `tc_name`, `transporter`, `driver`, `project`, `customer_group`, `territory`, `letter_head`, `select_print_heading`, `language`. For `tax_category`, the linked document type is `Tax Category`. For `shipping_rule`, the linked document type is `Shipping Rule`. For `taxes_and_charges`, the linked document type is `Sales Taxes and Charges Template`. For `tc_name`, the linked document type is `Terms and Conditions`. For `transporter`, the linked document type is `Supplier`. For `driver`, the linked document type is `Driver`. For `project`, the linked document type is `Project`. For `customer_group`, the linked document type is `Customer Group`. For `territory`, the linked document type is `Territory`. For `letter_head`, the linked document type is `Letter Head`. For `select_print_heading`, the linked document type is `Print Heading`. For `language`, the linked document type is `Language`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L639–645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L639-L645) `<module>`; [delivery_note.json L650–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L650-L657) `<module>`; [delivery_note.json L663–671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L663-L671) `<module>`; [delivery_note.json L863–871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L863-L871) `<module>`; [delivery_note.json L888–904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L888-L904) `<module>`; [delivery_note.json L967–974](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L967-L974) `<module>`; [delivery_note.json L992–1006](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L992-L1006) `<module>`; [delivery_note.json L1013–1044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1013-L1044) `<module>`

---

<a id="e-stk-rcpt-dlv-439"></a>

### E-STK-RCPT-DLV-439 · Delivery Note · Link fields from auto_repeat

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Link` field type to `auto_repeat`, `sales_partner`, `inter_company_reference`, `set_target_warehouse`, `represents_company`, `dispatch_address_name`, `cost_center`, `incoterm`, `delivery_trip`, `utm_medium`, `utm_source`, `utm_campaign`. For `auto_repeat`, the linked document type is `Auto Repeat`. For `sales_partner`, the linked document type is `Sales Partner`. For `inter_company_reference`, the linked document type is `Purchase Receipt`. For `set_target_warehouse`, the linked document type is `Warehouse`. For `represents_company`, the linked document type is `Company`. For `dispatch_address_name`, the linked document type is `Address`. For `cost_center`, the linked document type is `Cost Center`. For `incoterm`, the linked document type is `Incoterm`. For `delivery_trip`, the linked document type is `Delivery Trip`. For `utm_medium`, the linked document type is `UTM Medium`. For `utm_source`, the linked document type is `UTM Source`. For `utm_campaign`, the linked document type is `UTM Campaign`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1129–1137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1129-L1137) `<module>`; [delivery_note.json L1148–1158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1148-L1158) `<module>`; [delivery_note.json L1211–1217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1211-L1217) `<module>`; [delivery_note.json L1228–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1228-L1250) `<module>`; [delivery_note.json L1258–1264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1258-L1264) `<module>`; [delivery_note.json L1286–1291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1286-L1291) `<module>`; [delivery_note.json L1360–1365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1360-L1365) `<module>`; [delivery_note.json L1372–1386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1372-L1386) `<module>`; [delivery_note.json L1393–1410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1393-L1410) `<module>`

---

<a id="e-stk-rcpt-dlv-440"></a>

### E-STK-RCPT-DLV-440 · Delivery Note · Link fields from company_contact_person

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Link` field type to `company_contact_person`. For `company_contact_person`, the linked document type is `Contact`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1411–1417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1411-L1417) `<module>`

---

<a id="e-stk-rcpt-dlv-441"></a>

### E-STK-RCPT-DLV-441 · Delivery Note · Data fields from customer_name

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Data` field type to `customer_name`, `contact_email`, `tax_id`, `scan_barcode`, `base_in_words`, `in_words`, `lr_no`, `vehicle_no`, `transporter_name`, `driver_name`, `excise_page`, `named_place`. For `contact_email`, the field option is `Email`. For `scan_barcode`, the field option is `Barcode`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L203–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L203-L212) `<module>`; [delivery_note.json L382–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L382-L390) `<module>`; [delivery_note.json L405–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L405-L410) `<module>`; [delivery_note.json L519–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L519-L524) `<module>`; [delivery_note.json L797–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L797-L809) `<module>`; [delivery_note.json L850–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L850-L862) `<module>`; [delivery_note.json L905–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L905-L923) `<module>`; [delivery_note.json L930–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L930-L945) `<module>`; [delivery_note.json L1113–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1113-L1121) `<module>`; [delivery_note.json L1366–1371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1366-L1371) `<module>`

---

<a id="e-stk-rcpt-dlv-442"></a>

### E-STK-RCPT-DLV-442 · Delivery Note · Data fields from utm_content

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Data` field type to `utm_content`, `last_scanned_warehouse`, `title`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1387–1392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1387-L1392) `<module>`; [delivery_note.json L1418–1424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1418-L1424) `<module>`; [delivery_note.json L1462–1469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1462-L1469) `<module>`

---

<a id="e-stk-rcpt-dlv-443"></a>

### E-STK-RCPT-DLV-443 · Delivery Note · Date fields from posting_date

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Date` field type to `posting_date`, `po_date`, `lr_date`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L246–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L246-L259) `<module>`; [delivery_note.json L331–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L331-L340) `<module>`; [delivery_note.json L946–957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L946-L957) `<module>`

---

<a id="e-stk-rcpt-dlv-444"></a>

### E-STK-RCPT-DLV-444 · Delivery Note · Time fields from posting_time

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Time` field type to `posting_time`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L260–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L260-L271) `<module>`

---

<a id="e-stk-rcpt-dlv-445"></a>

### E-STK-RCPT-DLV-445 · Delivery Note · Check fields from set_posting_time

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Check` field type to `set_posting_time`, `is_return`, `issue_credit_note`, `ignore_pricing_rule`, `print_without_amount`, `group_same_items`, `is_internal_customer`, `disable_rounded_total`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L272–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L272-L296) `<module>`; [delivery_note.json L491–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L491-L498) `<module>`; [delivery_note.json L1049–1066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1049-L1066) `<module>`; [delivery_note.json L1203–1210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1203-L1210) `<module>`; [delivery_note.json L1251–1257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1251-L1257) `<module>`

---

<a id="e-stk-rcpt-dlv-446"></a>

### E-STK-RCPT-DLV-446 · Delivery Note · Small Text fields from po_no

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Small Text` field type to `po_no`, `contact_display`, `contact_mobile`. For `contact_mobile`, the field option is `Phone`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L314–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L314-L326) `<module>`; [delivery_note.json L368–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L368-L381) `<module>`

---

<a id="e-stk-rcpt-dlv-447"></a>

### E-STK-RCPT-DLV-447 · Delivery Note · Text Editor fields from shipping_address

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Text Editor` field type to `shipping_address`, `address_display`, `company_address_display`, `other_charges_calculation`, `terms`, `dispatch_address`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L355–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L355-L360) `<module>`; [delivery_note.json L411–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L411-L416) `<module>`; [delivery_note.json L423–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L423-L428) `<module>`; [delivery_note.json L686–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L686-L694) `<module>`; [delivery_note.json L872–878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L872-L878) `<module>`; [delivery_note.json L1265–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1265-L1272) `<module>`

---

<a id="e-stk-rcpt-dlv-448"></a>

### E-STK-RCPT-DLV-448 · Delivery Note · Float fields from conversion_rate

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Float` field type to `conversion_rate`, `plc_conversion_rate`, `total_qty`, `total_net_weight`, `additional_discount_percentage`, `commission_rate`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L448–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L448-L458) `<module>`; [delivery_note.json L482–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L482-L490) `<module>`; [delivery_note.json L578–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L578-L583) `<module>`; [delivery_note.json L623–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L623-L630) `<module>`; [delivery_note.json L749–754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L749-L754) `<module>`; [delivery_note.json L1166–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1166-L1175) `<module>`

---

<a id="e-stk-rcpt-dlv-449"></a>

### E-STK-RCPT-DLV-449 · Delivery Note · Table fields from items

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Table` field type to `items`, `pricing_rules`, `packed_items`, `taxes`, `sales_team`, `item_wise_tax_details`. For `items`, the child document type is `Delivery Note Item`. For `pricing_rules`, the child document type is `Pricing Rule Detail`. For `packed_items`, the child document type is `Packed Item`. For `taxes`, the child document type is `Sales Taxes and Charges`. For `sales_team`, the child document type is `Sales Team`. For `item_wise_tax_details`, the child document type is `Item Wise Tax Detail`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L525–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L525-L534) `<module>`; [delivery_note.json L540–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L540-L546) `<module>`; [delivery_note.json L558–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L558-L567) `<module>`; [delivery_note.json L672–679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L672-L679) `<module>`; [delivery_note.json L1193–1202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1193-L1202) `<module>`; [delivery_note.json L1425–1433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1425-L1433) `<module>`

---

<a id="e-stk-rcpt-dlv-450"></a>

### E-STK-RCPT-DLV-450 · Delivery Note · Currency fields from base_total

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Currency` field type to `base_total`, `base_net_total`, `total`, `net_total`, `base_total_taxes_and_charges`, `total_taxes_and_charges`, `base_discount_amount`, `discount_amount`, `base_grand_total`, `base_rounding_adjustment`, `base_rounded_total`, `grand_total`. For `base_total`, `base_net_total`, `base_total_taxes_and_charges`, `base_discount_amount`, `base_grand_total`, `base_rounding_adjustment`, `base_rounded_total`, the currency reference is `Company:company:default_currency`. For `total`, `net_total`, `total_taxes_and_charges`, `discount_amount`, `grand_total`, the currency reference is `currency`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L584–603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L584-L603) `<module>`; [delivery_note.json L608–622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L608-L622) `<module>`; [delivery_note.json L699–710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L699-L710) `<module>`; [delivery_note.json L715–722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L715-L722) `<module>`; [delivery_note.json L737–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L737-L744) `<module>`; [delivery_note.json L755–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L755-L796) `<module>`; [delivery_note.json L815–826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L815-L826) `<module>`

---

<a id="e-stk-rcpt-dlv-451"></a>

### E-STK-RCPT-DLV-451 · Delivery Note · Currency fields from rounding_adjustment

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Currency` field type to `rounding_adjustment`, `rounded_total`, `total_commission`, `amount_eligible_for_commission`. For `rounding_adjustment`, `rounded_total`, the currency reference is `currency`. For `total_commission`, `amount_eligible_for_commission`, the currency reference is `Company:company:default_currency`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L827–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L827-L849) `<module>`; [delivery_note.json L1176–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1176-L1184) `<module>`; [delivery_note.json L1273–1279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1273-L1279) `<module>`

---

<a id="e-stk-rcpt-dlv-452"></a>

### E-STK-RCPT-DLV-452 · Delivery Note · Percent fields from per_billed

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Percent` field type to `per_billed`, `per_installed`, `per_returned`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L983–991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L983-L991) `<module>`; [delivery_note.json L1091–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1091-L1101) `<module>`; [delivery_note.json L1218–1227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1218-L1227) `<module>`

---

<a id="e-stk-rcpt-dlv-453"></a>

### E-STK-RCPT-DLV-453 · Delivery Note · Text fields from instructions

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Text` field type to `instructions`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1122–1128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1122-L1128) `<module>`

---

<a id="e-stk-rcpt-dlv-454"></a>

### E-STK-RCPT-DLV-454 · Delivery Note · reqd from naming_series

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The field definition for Delivery Note requires a value for `naming_series`, `customer`, `company`, `posting_date`, `posting_time`, `currency`, `conversion_rate`, `selling_price_list`, `price_list_currency`, `plc_conversion_rate`, `items`, `status`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L179–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L179-L202) `<module>`; [delivery_note.json L232–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L232-L271) `<module>`; [delivery_note.json L437–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L437-L458) `<module>`; [delivery_note.json L463–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L463-L490) `<module>`; [delivery_note.json L525–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L525-L534) `<module>`; [delivery_note.json L1073–1090](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1073-L1090) `<module>`

---

<a id="e-stk-rcpt-dlv-455"></a>

### E-STK-RCPT-DLV-455 · Delivery Note · read_only from customer_name

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The field definition for Delivery Note marks these fields as read-only by default, `customer_name`, `amended_from`, `is_return`, `return_against`, `shipping_address`, `contact_display`, `contact_mobile`, `contact_email`, `tax_id`, `address_display`, `company_address_display`, `price_list_currency`, `pricing_rules`, `total_qty`, `base_total`, `base_net_total`, `total`, `net_total`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L203–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L203-L212) `<module>`; [delivery_note.json L218–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L218-L231) `<module>`; [delivery_note.json L281–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L281-L289) `<module>`; [delivery_note.json L297–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L297-L307) `<module>`; [delivery_note.json L355–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L355-L360) `<module>`; [delivery_note.json L368–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L368-L390) `<module>`; [delivery_note.json L405–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L405-L416) `<module>`; [delivery_note.json L423–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L423-L428) `<module>`; [delivery_note.json L473–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L473-L481) `<module>`; [delivery_note.json L540–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L540-L546) `<module>`; [delivery_note.json L578–603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L578-L603) `<module>`; [delivery_note.json L608–622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L608-L622) `<module>`

---

<a id="e-stk-rcpt-dlv-456"></a>

### E-STK-RCPT-DLV-456 · Delivery Note · read_only from total_net_weight

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The field definition for Delivery Note marks these fields as read-only by default, `total_net_weight`, `other_charges_calculation`, `base_total_taxes_and_charges`, `total_taxes_and_charges`, `base_discount_amount`, `base_grand_total`, `base_rounding_adjustment`, `base_rounded_total`, `base_in_words`, `grand_total`, `rounding_adjustment`, `rounded_total`, `in_words`, `transporter_name`, `per_billed`, `language`, `status`, `per_installed`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L623–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L623-L630) `<module>`; [delivery_note.json L686–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L686-L694) `<module>`; [delivery_note.json L699–710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L699-L710) `<module>`; [delivery_note.json L715–722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L715-L722) `<module>`; [delivery_note.json L737–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L737-L744) `<module>`; [delivery_note.json L762–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L762-L809) `<module>`; [delivery_note.json L815–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L815-L862) `<module>`; [delivery_note.json L930–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L930-L937) `<module>`; [delivery_note.json L983–991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L983-L991) `<module>`; [delivery_note.json L1035–1044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1035-L1044) `<module>`; [delivery_note.json L1073–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1073-L1101) `<module>`

---

<a id="e-stk-rcpt-dlv-457"></a>

### E-STK-RCPT-DLV-457 · Delivery Note · read_only from auto_repeat

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The field definition for Delivery Note marks these fields as read-only by default, `auto_repeat`, `is_internal_customer`, `per_returned`, `represents_company`, `dispatch_address`, `amount_eligible_for_commission`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1129–1137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1129-L1137) `<module>`; [delivery_note.json L1203–1210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1203-L1210) `<module>`; [delivery_note.json L1218–1227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1218-L1227) `<module>`; [delivery_note.json L1241–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1241-L1250) `<module>`; [delivery_note.json L1265–1279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1265-L1279) `<module>`

---

<a id="e-stk-rcpt-dlv-458"></a>

### E-STK-RCPT-DLV-458 · Delivery Note · no_copy from naming_series

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The field definition for Delivery Note excludes these fields from copying, `naming_series`, `amended_from`, `posting_date`, `is_return`, `return_against`, `po_no`, `other_charges_calculation`, `base_rounding_adjustment`, `rounding_adjustment`, `driver`, `lr_no`, `vehicle_no`, `driver_name`, `lr_date`, `per_billed`, `select_print_heading`, `status`, `per_installed`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L179–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L179-L190) `<module>`; [delivery_note.json L218–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L218-L231) `<module>`; [delivery_note.json L246–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L246-L259) `<module>`; [delivery_note.json L281–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L281-L289) `<module>`; [delivery_note.json L297–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L297-L307) `<module>`; [delivery_note.json L314–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L314-L326) `<module>`; [delivery_note.json L686–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L686-L694) `<module>`; [delivery_note.json L774–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L774-L783) `<module>`; [delivery_note.json L827–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L827-L836) `<module>`; [delivery_note.json L897–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L897-L923) `<module>`; [delivery_note.json L938–957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L938-L957) `<module>`; [delivery_note.json L983–991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L983-L991) `<module>`; [delivery_note.json L1023–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1023-L1034) `<module>`; [delivery_note.json L1073–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1073-L1101) `<module>`

---

<a id="e-stk-rcpt-dlv-459"></a>

### E-STK-RCPT-DLV-459 · Delivery Note · no_copy from auto_repeat

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The field definition for Delivery Note excludes these fields from copying, `auto_repeat`, `per_returned`, `set_target_warehouse`, `delivery_trip`, `item_wise_tax_details`, `title`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1129–1137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1129-L1137) `<module>`; [delivery_note.json L1218–1240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1218-L1240) `<module>`; [delivery_note.json L1372–1379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1372-L1379) `<module>`; [delivery_note.json L1425–1433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1425-L1433) `<module>`; [delivery_note.json L1462–1469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1462-L1469) `<module>`

---

<a id="e-stk-rcpt-dlv-460"></a>

### E-STK-RCPT-DLV-460 · Delivery Note · hidden from contact_mobile

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The field definition for Delivery Note hides these fields by default, `contact_mobile`, `contact_email`, `customer_group`, `installation_status`, `excise_page`, `item_wise_tax_details`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L374–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L374-L390) `<module>`; [delivery_note.json L992–999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L992-L999) `<module>`; [delivery_note.json L1102–1108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1102-L1108) `<module>`; [delivery_note.json L1113–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1113-L1121) `<module>`; [delivery_note.json L1425–1433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1425-L1433) `<module>`

---

<a id="e-stk-rcpt-dlv-461"></a>

### E-STK-RCPT-DLV-461 · Delivery Note · allow_on_submit from po_no

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The field definition for Delivery Note permits changes after submission to `po_no`, `letter_head`, `select_print_heading`, `print_without_amount`, `group_same_items`, `sales_team`, `title`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L314–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L314-L326) `<module>`; [delivery_note.json L1013–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1013-L1034) `<module>`; [delivery_note.json L1049–1066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1049-L1066) `<module>`; [delivery_note.json L1193–1202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1193-L1202) `<module>`; [delivery_note.json L1462–1469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1462-L1469) `<module>`

---

<a id="e-stk-rcpt-dlv-462"></a>

### E-STK-RCPT-DLV-462 · Delivery Note · set_only_once from naming_series

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The field definition for Delivery Note permits initial assignment only for `naming_series`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L179–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L179-L190) `<module>`

---

<a id="e-stk-rcpt-dlv-463"></a>

### E-STK-RCPT-DLV-463 · Delivery Note · ignore_user_permissions from amended_from

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The field definition for Delivery Note marks these fields to ignore user permission filtering, `amended_from`, `set_target_warehouse`, `represents_company`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L218–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L218-L231) `<module>`; [delivery_note.json L1228–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1228-L1250) `<module>`

---

<a id="e-stk-rcpt-dlv-464"></a>

### E-STK-RCPT-DLV-464 · Delivery Note · is_virtual from last_scanned_warehouse

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The field definition for Delivery Note declares these fields virtual, `last_scanned_warehouse`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1418–1424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1418-L1424) `<module>`

---

<a id="e-stk-rcpt-dlv-465"></a>

### E-STK-RCPT-DLV-465 · Delivery Note · remember_last_selected_value from company

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The field definition for Delivery Note remembers the last selection for `company`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L232–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L232-L245) `<module>`

---

<a id="e-stk-rcpt-dlv-466"></a>

### E-STK-RCPT-DLV-466 · Delivery Note · permission level for ignore_pricing_rule

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The Delivery Note definition sets the permission level `1` for `ignore_pricing_rule`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L491–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L491-L498) `<module>`

---

<a id="e-stk-rcpt-dlv-467"></a>

### E-STK-RCPT-DLV-467 · Delivery Note · declared decimal precision for conversion_rate

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The Delivery Note definition sets the declared decimal precision `9` for `conversion_rate`, `plc_conversion_rate`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L448–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L448-L458) `<module>`; [delivery_note.json L482–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L482-L490) `<module>`

---

<a id="e-stk-rcpt-dlv-468"></a>

### E-STK-RCPT-DLV-468 · Delivery Note · initial default for posting_date

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

The Delivery Note definition sets the initial default `Today` for `posting_date`, `lr_date`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L246–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L246-L259) `<module>`; [delivery_note.json L946–957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L946-L957) `<module>`

---

<a id="e-stk-rcpt-dlv-469"></a>

### E-STK-RCPT-DLV-469 · Delivery Note · initial default for posting_time

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

The Delivery Note definition sets the initial default `Now` for `posting_time`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L260–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L260-L271) `<module>`

---

<a id="e-stk-rcpt-dlv-470"></a>

### E-STK-RCPT-DLV-470 · Delivery Note · initial default for set_posting_time

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

The Delivery Note definition sets the initial default `0` for `set_posting_time`, `is_return`, `issue_credit_note`, `ignore_pricing_rule`, `print_without_amount`, `group_same_items`, `is_internal_customer`, `disable_rounded_total`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L272–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L272-L296) `<module>`; [delivery_note.json L491–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L491-L498) `<module>`; [delivery_note.json L1049–1066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1049-L1066) `<module>`; [delivery_note.json L1203–1210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1203-L1210) `<module>`; [delivery_note.json L1251–1257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1251-L1257) `<module>`

---

<a id="e-stk-rcpt-dlv-471"></a>

### E-STK-RCPT-DLV-471 · Delivery Note · initial default for apply_discount_on

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

The Delivery Note definition sets the initial default `Grand Total` for `apply_discount_on`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L729–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L729-L736) `<module>`

---

<a id="e-stk-rcpt-dlv-472"></a>

### E-STK-RCPT-DLV-472 · Delivery Note · initial default for status

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

The Delivery Note definition sets the initial default `Draft` for `status`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1073–1090](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1073-L1090) `<module>`

---

<a id="e-stk-rcpt-dlv-473"></a>

### E-STK-RCPT-DLV-473 · Delivery Note · field length for base_in_words

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The Delivery Note definition sets the field length `240` for `base_in_words`, `in_words`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L797–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L797-L809) `<module>`; [delivery_note.json L850–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L850-L862) `<module>`

---

<a id="e-stk-rcpt-dlv-474"></a>

### E-STK-RCPT-DLV-474 · Delivery Note · linked defaults for customer_name

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

When fetching linked values on Delivery Note, use these field mappings. Populate `customer_name` from `customer.customer_name`. Populate `transporter_name` from `transporter.supplier_name`. Populate `driver_name` from `driver.full_name`. Populate `is_internal_customer` from `customer.is_internal_customer`. Populate `represents_company` from `customer.represents_company`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L203–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L203-L212) `<module>`; [delivery_note.json L930–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L930-L945) `<module>`; [delivery_note.json L1203–1210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1203-L1210) `<module>`; [delivery_note.json L1241–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1241-L1250) `<module>`

---

<a id="e-stk-rcpt-dlv-475"></a>

### E-STK-RCPT-DLV-475 · Delivery Note · linked defaults for language

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

When fetching linked values on Delivery Note, fill only empty destinations. Populate `language` from `customer.language`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1035–1044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1035-L1044) `<module>`

---

<a id="e-stk-rcpt-dlv-476"></a>

### E-STK-RCPT-DLV-476 · Delivery Note · depends_on for customer_name

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `customer_name`, `contact_info`, `customer_address` when the field `customer` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L203–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L203-L212) `<module>`; [delivery_note.json L341–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L341-L347) `<module>`; [delivery_note.json L397–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L397-L404) `<module>`

---

<a id="e-stk-rcpt-dlv-477"></a>

### E-STK-RCPT-DLV-477 · Delivery Note · depends_on for set_posting_time

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `set_posting_time` when the field `docstatus` equals `0`. Otherwise the condition is not met.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L272–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L272-L280) `<module>`

---

<a id="e-stk-rcpt-dlv-478"></a>

### E-STK-RCPT-DLV-478 · Delivery Note · depends_on for issue_credit_note

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `issue_credit_note`, `return_against` when the field `is_return` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L290–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L290-L307) `<module>`

---

<a id="e-stk-rcpt-dlv-479"></a>

### E-STK-RCPT-DLV-479 · Delivery Note · depends_on for packing_list

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `packing_list`, `packed_items` when the field `packed_items` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L547–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L547-L567) `<module>`

---

<a id="e-stk-rcpt-dlv-480"></a>

### E-STK-RCPT-DLV-480 · Delivery Note · depends_on for total_net_weight

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `total_net_weight` when the field `total_net_weight` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L623–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L623-L630) `<module>`

---

<a id="e-stk-rcpt-dlv-481"></a>

### E-STK-RCPT-DLV-481 · Delivery Note · depends_on for base_rounding_adjustment

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `base_rounding_adjustment`, `base_rounded_total`, `rounding_adjustment`, `rounded_total` when the field `disable_rounded_total` is falsy. Otherwise the condition is not met.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L774–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L774-L796) `<module>`; [delivery_note.json L827–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L827-L849) `<module>`

---

<a id="e-stk-rcpt-dlv-482"></a>

### E-STK-RCPT-DLV-482 · Delivery Note · depends_on for per_installed

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `per_installed`, `per_returned` when the field `__islocal` is falsy. Otherwise the condition is not met.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1091–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1091-L1101) `<module>`; [delivery_note.json L1218–1227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1218-L1227) `<module>`

---

<a id="e-stk-rcpt-dlv-483"></a>

### E-STK-RCPT-DLV-483 · Delivery Note · depends_on for set_target_warehouse

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `set_target_warehouse` when the field `is_internal_customer` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1228–1240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1228-L1240) `<module>`

---

<a id="e-stk-rcpt-dlv-484"></a>

### E-STK-RCPT-DLV-484 · Delivery Note · depends_on for disable_rounded_total

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `disable_rounded_total` when the field `grand_total` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1251–1257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1251-L1257) `<module>`

---

<a id="e-stk-rcpt-dlv-485"></a>

### E-STK-RCPT-DLV-485 · Delivery Note · depends_on for dispatch_address

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `dispatch_address` when the field `dispatch_address_name` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1265–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1265-L1272) `<module>`

---

<a id="e-stk-rcpt-dlv-486"></a>

### E-STK-RCPT-DLV-486 · Delivery Note · depends_on for named_place

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `named_place` when the field `incoterm` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1366–1371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1366-L1371) `<module>`

---

<a id="e-stk-rcpt-dlv-487"></a>

### E-STK-RCPT-DLV-487 · Delivery Note · depends_on for last_scanned_warehouse

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `last_scanned_warehouse` when the field `last_scanned_warehouse` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1418–1424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1418-L1424) `<module>`

---

<a id="e-stk-rcpt-dlv-488"></a>

### E-STK-RCPT-DLV-488 · Delivery Note · read_only_depends_on for currency

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, make read-only `currency` when the field `inter_company_reference` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L437–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L437-L447) `<module>`

---

<a id="e-stk-rcpt-dlv-489"></a>

### E-STK-RCPT-DLV-489 · Delivery Note · collapsible_depends_on for currency_and_price_list

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The Delivery Note definition attaches a collapsible-section expression to `currency_and_price_list`. The expression is true when the field `currency` is truthy and the field `currency` differs from `erpnext.get_currency(doc.company)`, and false otherwise. The framework uses it to decide how the section is first shown. That helper returns the company's `default_currency`, or the system default currency when the company record has none or no company is known.

**Open questions**

- How the framework applies a true or false collapsible-section expression is not part of these sources.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L429–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L429-L436) `<module>`; [utils.js L8–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L8-L13) `<module>`

---

<a id="e-stk-rcpt-dlv-490"></a>

### E-STK-RCPT-DLV-490 · Delivery Note · collapsible_depends_on for packing_list

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The Delivery Note definition attaches a collapsible-section expression to `packing_list`. The expression is true when the field `packed_items` is truthy, and false otherwise. The framework uses it to decide how the section is first shown.

**Open questions**

- How the framework applies a true or false collapsible-section expression is not part of these sources.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L547–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L547-L557) `<module>`

---

<a id="e-stk-rcpt-dlv-491"></a>

### E-STK-RCPT-DLV-491 · Delivery Note · collapsible_depends_on for transporter_info

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The Delivery Note definition attaches a collapsible-section expression to `transporter_info`. The expression is true when the field `transporter` is truthy, and false otherwise. The framework uses it to decide how the section is first shown.

**Open questions**

- How the framework applies a true or false collapsible-section expression is not part of these sources.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L879–887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L879-L887) `<module>`

---

<a id="e-stk-rcpt-dlv-492"></a>

### E-STK-RCPT-DLV-492 · Delivery Note · collapsible_depends_on for sales_team_section_break

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The Delivery Note definition attaches a collapsible-section expression to `sales_team_section_break`. The expression is true when the field `total_commission` is truthy, and false otherwise. The framework uses it to decide how the section is first shown.

**Open questions**

- How the framework applies a true or false collapsible-section expression is not part of these sources.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1138–1147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1138-L1147) `<module>`

---

<a id="e-stk-rcpt-dlv-493"></a>

### E-STK-RCPT-DLV-493 · Delivery Note · collapsible_depends_on for section_break1

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The Delivery Note definition attaches a collapsible-section expression to `section_break1`. The expression is true when the field `sales_team` is truthy, and false otherwise. The framework uses it to decide how the section is first shown.

**Open questions**

- How the framework applies a true or false collapsible-section expression is not part of these sources.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1185–1192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1185-L1192) `<module>`

---

<a id="e-stk-rcpt-dlv-494"></a>

### E-STK-RCPT-DLV-494 · Delivery Note Item · identity and lifecycle

`naming` · trigger `before_insert` · applies to Delivery Note Item · confidence high

Delivery Note Item is a child table; its rows live only inside a parent document and it has no submission of its own. Its name is a random hash. Lists are ordered by `creation` descending.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L972–972](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L972-L972) `<module>`; [delivery_note_item.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L6-L6) `<module>`; [delivery_note_item.json L967–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L967-L967) `<module>`; [delivery_note_item.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L4-L4) `<module>`; [delivery_note_item.json L973–973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L973-L973) `<module>`; [delivery_note_item.json L977–977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L977-L977) `<module>`; [delivery_note_item.json L978–978](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L978-L978) `<module>`

---

<a id="e-stk-rcpt-dlv-495"></a>

### E-STK-RCPT-DLV-495 · Delivery Note Item · Data fields from barcode

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Data` field type to `barcode`, `item_name`, `customer_item_code`, `so_detail`, `si_detail`, `dn_detail`, `pick_list_item`, `purchase_order_item`, `material_request_item`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L121–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L121-L126) `<module>`; [delivery_note_item.json L140–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L140-L150) `<module>`; [delivery_note_item.json L155–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L155-L162) `<module>`; [delivery_note_item.json L642–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L642-L665) `<module>`; [delivery_note_item.json L732–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L732-L741) `<module>`; [delivery_note_item.json L784–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L784-L793) `<module>`; [delivery_note_item.json L814–820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L814-L820) `<module>`; [delivery_note_item.json L835–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L835-L839) `<module>`

---

<a id="e-stk-rcpt-dlv-496"></a>

### E-STK-RCPT-DLV-496 · Delivery Note Item · Link fields from item_code

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Link` field type to `item_code`, `stock_uom`, `uom`, `weight_uom`, `warehouse`, `target_warehouse`, `quality_inspection`, `item_group`, `brand`, `expense_account`, `item_tax_template`, `cost_center`. For `item_code`, the linked document type is `Item`. For `stock_uom`, `uom`, `weight_uom`, the linked document type is `UOM`. For `warehouse`, `target_warehouse`, the linked document type is `Warehouse`. For `quality_inspection`, the linked document type is `Quality Inspection`. For `item_group`, the linked document type is `Item Group`. For `brand`, the linked document type is `Brand`. For `expense_account`, the linked document type is `Account`. For `item_tax_template`, the linked document type is `Item Tax Template`. For `cost_center`, the linked document type is `Cost Center`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L127–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L127-L139) `<module>`; [delivery_note_item.json L208–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L208-L221) `<module>`; [delivery_note_item.json L226–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L226-L233) `<module>`; [delivery_note_item.json L477–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L477-L482) `<module>`; [delivery_note_item.json L488–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L488-L519) `<module>`; [delivery_note_item.json L550–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L550-L573) `<module>`; [delivery_note_item.json L588–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L588-L613) `<module>`

---

<a id="e-stk-rcpt-dlv-497"></a>

### E-STK-RCPT-DLV-497 · Delivery Note Item · Link fields from against_sales_order

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Link` field type to `against_sales_order`, `against_sales_invoice`, `project`, `purchase_order`, `material_request`, `serial_and_batch_bundle`, `batch_no`, `against_pick_list`. For `against_sales_order`, the linked document type is `Sales Order`. For `against_sales_invoice`, the linked document type is `Sales Invoice`. For `project`, the linked document type is `Project`. For `purchase_order`, the linked document type is `Purchase Order`. For `material_request`, the linked document type is `Material Request`. For `serial_and_batch_bundle`, the linked document type is `Serial and Batch Bundle`. For `batch_no`, the linked document type is `Batch`. For `against_pick_list`, the linked document type is `Pick List`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L622–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L622-L641) `<module>`; [delivery_note_item.json L726–731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L726-L731) `<module>`; [delivery_note_item.json L801–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L801-L809) `<module>`; [delivery_note_item.json L829–834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L829-L834) `<module>`; [delivery_note_item.json L864–873](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L864-L873) `<module>`; [delivery_note_item.json L896–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L896-L903) `<module>`; [delivery_note_item.json L953–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L953-L962) `<module>`

---

<a id="e-stk-rcpt-dlv-498"></a>

### E-STK-RCPT-DLV-498 · Delivery Note Item · Text Editor fields from description

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Text Editor` field type to `description`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L169–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L169-L177) `<module>`

---

<a id="e-stk-rcpt-dlv-499"></a>

### E-STK-RCPT-DLV-499 · Delivery Note Item · Attach fields from image

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Attach` field type to `image`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L178–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L178-L184) `<module>`

---

<a id="e-stk-rcpt-dlv-500"></a>

### E-STK-RCPT-DLV-500 · Delivery Note Item · Float fields from qty

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Float` field type to `qty`, `conversion_factor`, `stock_qty`, `margin_rate_or_amount`, `discount_percentage`, `weight_per_unit`, `total_weight`, `actual_qty`, `actual_batch_qty`, `installed_qty`, `returned_qty`, `received_qty`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L197–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L197-L207) `<module>`; [delivery_note_item.json L234–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L234-L252) `<module>`; [delivery_note_item.json L296–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L296-L302) `<module>`; [delivery_note_item.json L316–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L316-L326) `<module>`; [delivery_note_item.json L461–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L461-L471) `<module>`; [delivery_note_item.json L525–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L525-L549) `<module>`; [delivery_note_item.json L666–677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L666-L677) `<module>`; [delivery_note_item.json L750–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L750-L757) `<module>`; [delivery_note_item.json L844–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L844-L853) `<module>`

---

<a id="e-stk-rcpt-dlv-501"></a>

### E-STK-RCPT-DLV-501 · Delivery Note Item · Float fields from packed_qty

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Float` field type to `packed_qty`, `company_total_stock`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L854–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L854-L863) `<module>`; [delivery_note_item.json L936–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L936-L944) `<module>`

---

<a id="e-stk-rcpt-dlv-502"></a>

### E-STK-RCPT-DLV-502 · Delivery Note Item · Currency fields from price_list_rate

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Currency` field type to `price_list_rate`, `base_price_list_rate`, `rate_with_margin`, `discount_amount`, `base_rate_with_margin`, `rate`, `amount`, `base_rate`, `base_amount`, `net_rate`, `net_amount`, `base_net_rate`. For `price_list_rate`, `rate_with_margin`, `discount_amount`, `rate`, `amount`, `net_rate`, `net_amount`, the currency reference is `currency`. For `base_price_list_rate`, `base_rate_with_margin`, `base_rate`, `base_amount`, `base_net_rate`, the currency reference is `Company:company:default_currency`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L257–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L257-L280) `<module>`; [delivery_note_item.json L303–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L303-L311) `<module>`; [delivery_note_item.json L327–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L327-L342) `<module>`; [delivery_note_item.json L347–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L347-L370) `<module>`; [delivery_note_item.json L375–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L375-L398) `<module>`; [delivery_note_item.json L419–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L419-L434) `<module>`; [delivery_note_item.json L439–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L439-L446) `<module>`

---

<a id="e-stk-rcpt-dlv-503"></a>

### E-STK-RCPT-DLV-503 · Delivery Note Item · Currency fields from base_net_amount

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Currency` field type to `base_net_amount`, `billed_amt`, `incoming_rate`, `stock_uom_rate`, `distributed_discount_amount`, `mapped_additional_discount_amount`. For `base_net_amount`, `incoming_rate`, the currency reference is `Company:company:default_currency`. For `billed_amt`, `stock_uom_rate`, `distributed_discount_amount`, `mapped_additional_discount_amount`, the currency reference is `currency`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L447–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L447-L454) `<module>`; [delivery_note_item.json L678–686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L678-L686) `<module>`; [delivery_note_item.json L758–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L758-L775) `<module>`; [delivery_note_item.json L919–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L919-L935) `<module>`

---

<a id="e-stk-rcpt-dlv-504"></a>

### E-STK-RCPT-DLV-504 · Delivery Note Item · choices for margin_type

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item form lists these choices for `margin_type` in order, a blank choice, `Percentage`, `Amount`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L288–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L288-L295) `<module>`

---

<a id="e-stk-rcpt-dlv-505"></a>

### E-STK-RCPT-DLV-505 · Delivery Note Item · Small Text fields from pricing_rules

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Small Text` field type to `pricing_rules`, `item_tax_rate`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L399–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L399-L406) `<module>`; [delivery_note_item.json L574–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L574-L583) `<module>`

---

<a id="e-stk-rcpt-dlv-506"></a>

### E-STK-RCPT-DLV-506 · Delivery Note Item · Check fields from is_free_item

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Check` field type to `is_free_item`, `allow_zero_valuation_rate`, `page_break`, `grant_commission`, `has_item_scanned`, `use_serial_batch_fields`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L407–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L407-L414) `<module>`; [delivery_note_item.json L614–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L614-L621) `<module>`; [delivery_note_item.json L687–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L687-L696) `<module>`; [delivery_note_item.json L776–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L776-L783) `<module>`; [delivery_note_item.json L821–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L821-L828) `<module>`; [delivery_note_item.json L904–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L904-L909) `<module>`

---

<a id="e-stk-rcpt-dlv-507"></a>

### E-STK-RCPT-DLV-507 · Delivery Note Item · Text fields from serial_no

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Text` field type to `serial_no`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L890–895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L890-L895) `<module>`

---

<a id="e-stk-rcpt-dlv-508"></a>

### E-STK-RCPT-DLV-508 · Delivery Note Item · reqd from item_code

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item requires a value for `item_code`, `item_name`, `qty`, `stock_uom`, `uom`, `conversion_factor`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L127–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L127-L150) `<module>`; [delivery_note_item.json L197–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L197-L221) `<module>`; [delivery_note_item.json L226–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L226-L243) `<module>`

---

<a id="e-stk-rcpt-dlv-509"></a>

### E-STK-RCPT-DLV-509 · Delivery Note Item · non_negative from packed_qty

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item disallows negative input for `packed_qty`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L854–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L854-L863) `<module>`

---

<a id="e-stk-rcpt-dlv-510"></a>

### E-STK-RCPT-DLV-510 · Delivery Note Item · read_only from customer_item_code

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item marks these fields as read-only by default, `customer_item_code`, `stock_uom`, `conversion_factor`, `stock_qty`, `price_list_rate`, `base_price_list_rate`, `rate_with_margin`, `base_rate_with_margin`, `amount`, `base_rate`, `base_amount`, `pricing_rules`, `is_free_item`, `net_rate`, `net_amount`, `base_net_rate`, `base_net_amount`, `total_weight`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L155–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L155-L162) `<module>`; [delivery_note_item.json L208–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L208-L221) `<module>`; [delivery_note_item.json L234–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L234-L252) `<module>`; [delivery_note_item.json L257–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L257-L280) `<module>`; [delivery_note_item.json L303–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L303-L311) `<module>`; [delivery_note_item.json L334–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L334-L342) `<module>`; [delivery_note_item.json L359–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L359-L370) `<module>`; [delivery_note_item.json L375–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L375-L414) `<module>`; [delivery_note_item.json L419–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L419-L434) `<module>`; [delivery_note_item.json L439–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L439-L454) `<module>`; [delivery_note_item.json L466–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L466-L471) `<module>`

---

<a id="e-stk-rcpt-dlv-511"></a>

### E-STK-RCPT-DLV-511 · Delivery Note Item · read_only from actual_qty

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item marks these fields as read-only by default, `actual_qty`, `actual_batch_qty`, `item_group`, `brand`, `item_tax_rate`, `against_sales_order`, `against_sales_invoice`, `so_detail`, `si_detail`, `installed_qty`, `billed_amt`, `dn_detail`, `returned_qty`, `incoming_rate`, `stock_uom_rate`, `grant_commission`, `pick_list_item`, `purchase_order`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L525–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L525-L583) `<module>`; [delivery_note_item.json L622–686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L622-L686) `<module>`; [delivery_note_item.json L732–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L732-L741) `<module>`; [delivery_note_item.json L750–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L750-L793) `<module>`; [delivery_note_item.json L801–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L801-L809) `<module>`

---

<a id="e-stk-rcpt-dlv-512"></a>

### E-STK-RCPT-DLV-512 · Delivery Note Item · read_only from purchase_order_item

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item marks these fields as read-only by default, `purchase_order_item`, `has_item_scanned`, `received_qty`, `packed_qty`, `mapped_additional_discount_amount`, `company_total_stock`, `against_pick_list`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L814–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L814-L828) `<module>`; [delivery_note_item.json L844–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L844-L863) `<module>`; [delivery_note_item.json L925–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L925-L944) `<module>`; [delivery_note_item.json L953–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L953-L962) `<module>`

---

<a id="e-stk-rcpt-dlv-513"></a>

### E-STK-RCPT-DLV-513 · Delivery Note Item · no_copy from stock_qty

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item excludes these fields from copying, `stock_qty`, `target_warehouse`, `quality_inspection`, `actual_qty`, `actual_batch_qty`, `expense_account`, `cost_center`, `allow_zero_valuation_rate`, `against_sales_order`, `against_sales_invoice`, `so_detail`, `si_detail`, `installed_qty`, `billed_amt`, `dn_detail`, `returned_qty`, `incoming_rate`, `stock_uom_rate`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L244–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L244-L252) `<module>`; [delivery_note_item.json L500–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L500-L519) `<module>`; [delivery_note_item.json L525–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L525-L549) `<module>`; [delivery_note_item.json L588–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L588-L596) `<module>`; [delivery_note_item.json L604–686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L604-L686) `<module>`; [delivery_note_item.json L732–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L732-L741) `<module>`; [delivery_note_item.json L750–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L750-L775) `<module>`

---

<a id="e-stk-rcpt-dlv-514"></a>

### E-STK-RCPT-DLV-514 · Delivery Note Item · no_copy from pick_list_item

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item excludes these fields from copying, `pick_list_item`, `received_qty`, `packed_qty`, `serial_and_batch_bundle`, `company_total_stock`, `against_pick_list`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L784–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L784-L793) `<module>`; [delivery_note_item.json L844–873](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L844-L873) `<module>`; [delivery_note_item.json L936–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L936-L944) `<module>`; [delivery_note_item.json L953–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L953-L962) `<module>`

---

<a id="e-stk-rcpt-dlv-515"></a>

### E-STK-RCPT-DLV-515 · Delivery Note Item · hidden from customer_item_code

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item hides these fields by default, `customer_item_code`, `image`, `pricing_rules`, `target_warehouse`, `item_group`, `brand`, `item_tax_rate`, `so_detail`, `si_detail`, `dn_detail`, `pick_list_item`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L155–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L155-L162) `<module>`; [delivery_note_item.json L178–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L178-L184) `<module>`; [delivery_note_item.json L399–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L399-L406) `<module>`; [delivery_note_item.json L500–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L500-L510) `<module>`; [delivery_note_item.json L550–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L550-L583) `<module>`; [delivery_note_item.json L642–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L642-L665) `<module>`; [delivery_note_item.json L732–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L732-L741) `<module>`; [delivery_note_item.json L784–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L784-L793) `<module>`

---

<a id="e-stk-rcpt-dlv-516"></a>

### E-STK-RCPT-DLV-516 · Delivery Note Item · allow_on_submit from actual_qty

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item permits changes after submission to `actual_qty`, `actual_batch_qty`, `page_break`, `company_total_stock`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L525–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L525-L549) `<module>`; [delivery_note_item.json L687–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L687-L696) `<module>`; [delivery_note_item.json L936–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L936-L944) `<module>`

---

<a id="e-stk-rcpt-dlv-517"></a>

### E-STK-RCPT-DLV-517 · Delivery Note Item · ignore_user_permissions from target_warehouse

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item marks these fields to ignore user permission filtering, `target_warehouse`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L500–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L500-L510) `<module>`

---

<a id="e-stk-rcpt-dlv-518"></a>

### E-STK-RCPT-DLV-518 · Delivery Note Item · declared decimal precision for conversion_factor

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

The Delivery Note Item definition sets the declared decimal precision `9` for `conversion_factor`, `mapped_additional_discount_amount`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L234–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L234-L243) `<module>`; [delivery_note_item.json L925–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L925-L935) `<module>`

---

<a id="e-stk-rcpt-dlv-519"></a>

### E-STK-RCPT-DLV-519 · Delivery Note Item · initial default for is_free_item

`defaulting` · trigger `client` · applies to Delivery Note Item · confidence high

The Delivery Note Item definition sets the initial default `0` for `is_free_item`, `allow_zero_valuation_rate`, `page_break`, `grant_commission`, `has_item_scanned`, `packed_qty`, `use_serial_batch_fields`, `mapped_additional_discount_amount`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L407–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L407-L414) `<module>`; [delivery_note_item.json L614–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L614-L621) `<module>`; [delivery_note_item.json L687–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L687-L696) `<module>`; [delivery_note_item.json L776–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L776-L783) `<module>`; [delivery_note_item.json L821–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L821-L828) `<module>`; [delivery_note_item.json L854–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L854-L863) `<module>`; [delivery_note_item.json L904–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L904-L909) `<module>`; [delivery_note_item.json L925–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L925-L935) `<module>`

---

<a id="e-stk-rcpt-dlv-520"></a>

### E-STK-RCPT-DLV-520 · Delivery Note Item · initial default for cost_center

`defaulting` · trigger `client` · applies to Delivery Note Item · confidence high

The Delivery Note Item definition sets the initial default `:Company` for `cost_center`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L604–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L604-L613) `<module>`

---

<a id="e-stk-rcpt-dlv-521"></a>

### E-STK-RCPT-DLV-521 · Delivery Note Item · linked defaults for image

`defaulting` · trigger `client` · applies to Delivery Note Item · confidence high

When fetching linked values on Delivery Note Item, use these field mappings. Populate `image` from `item_code.image`. Populate `grant_commission` from `item_code.grant_commission`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L178–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L178-L184) `<module>`; [delivery_note_item.json L776–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L776-L783) `<module>`

---

<a id="e-stk-rcpt-dlv-522"></a>

### E-STK-RCPT-DLV-522 · Delivery Note Item · depends_on for stock_uom

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `stock_uom`, `conversion_factor`, `stock_qty` when the field `uom` differs from `stock_uom`. Otherwise the condition is not met.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L208–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L208-L221) `<module>`; [delivery_note_item.json L234–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L234-L252) `<module>`

---

<a id="e-stk-rcpt-dlv-523"></a>

### E-STK-RCPT-DLV-523 · Delivery Note Item · depends_on for margin_type

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `margin_type`, `discount_percentage`, `discount_amount` when the field `price_list_rate` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L288–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L288-L295) `<module>`; [delivery_note_item.json L316–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L316-L333) `<module>`

---

<a id="e-stk-rcpt-dlv-524"></a>

### E-STK-RCPT-DLV-524 · Delivery Note Item · depends_on for margin_rate_or_amount

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `margin_rate_or_amount` when the field `margin_type` is truthy and the field `price_list_rate` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L296–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L296-L302) `<module>`

---

<a id="e-stk-rcpt-dlv-525"></a>

### E-STK-RCPT-DLV-525 · Delivery Note Item · depends_on for rate_with_margin

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `rate_with_margin`, `base_rate_with_margin` when the field `margin_type` is truthy and the field `price_list_rate` is truthy and the field `margin_rate_or_amount` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L303–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L303-L311) `<module>`; [delivery_note_item.json L334–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L334-L342) `<module>`

---

<a id="e-stk-rcpt-dlv-526"></a>

### E-STK-RCPT-DLV-526 · Delivery Note Item · depends_on for target_warehouse

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `target_warehouse` when the parent field `is_internal_customer` is truthy or the field `target_warehouse` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L500–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L500-L510) `<module>`

---

<a id="e-stk-rcpt-dlv-527"></a>

### E-STK-RCPT-DLV-527 · Delivery Note Item · depends_on for quality_inspection

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `quality_inspection` when the field `__islocal` is falsy. Otherwise the condition is not met.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L511–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L511-L519) `<module>`

---

<a id="e-stk-rcpt-dlv-528"></a>

### E-STK-RCPT-DLV-528 · Delivery Note Item · depends_on for actual_batch_qty

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `actual_batch_qty` when the field `batch_no` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L538–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L538-L549) `<module>`

---

<a id="e-stk-rcpt-dlv-529"></a>

### E-STK-RCPT-DLV-529 · Delivery Note Item · depends_on for returned_qty

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `returned_qty` when the field `returned_qty` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L750–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L750-L757) `<module>`

---

<a id="e-stk-rcpt-dlv-530"></a>

### E-STK-RCPT-DLV-530 · Delivery Note Item · depends_on for stock_uom_rate

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `stock_uom_rate` when the field `uom` differs from `stock_uom`. Otherwise the condition is not met.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L767–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L767-L775) `<module>`

---

<a id="e-stk-rcpt-dlv-531"></a>

### E-STK-RCPT-DLV-531 · Delivery Note Item · depends_on for internal_transfer_section

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `internal_transfer_section` when the parent field `is_internal_customer` equals `1`. Otherwise the condition is not met.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L794–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L794-L800) `<module>`

---

<a id="e-stk-rcpt-dlv-532"></a>

### E-STK-RCPT-DLV-532 · Delivery Note Item · depends_on for has_item_scanned

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `has_item_scanned` when the field `barcode` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L821–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L821-L828) `<module>`

---

<a id="e-stk-rcpt-dlv-533"></a>

### E-STK-RCPT-DLV-533 · Delivery Note Item · depends_on for received_qty

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `received_qty` when the parent field `is_internal_customer` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L844–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L844-L853) `<module>`

---

<a id="e-stk-rcpt-dlv-534"></a>

### E-STK-RCPT-DLV-534 · Delivery Note Item · depends_on for packed_qty

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `packed_qty` when the field `packed_qty` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L854–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L854-L863) `<module>`

---

<a id="e-stk-rcpt-dlv-535"></a>

### E-STK-RCPT-DLV-535 · Delivery Note Item · depends_on for serial_and_batch_bundle

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `serial_and_batch_bundle`, `pick_serial_and_batch` when the field `use_serial_batch_fields` strictly equals `0` or the field `docstatus` strictly equals `1`. Otherwise the condition is not met.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L864–879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L864-L879) `<module>`

---

<a id="e-stk-rcpt-dlv-536"></a>

### E-STK-RCPT-DLV-536 · Delivery Note Item · depends_on for serial_no

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `serial_no`, `batch_no`, `section_break_qyjv` when the field `use_serial_batch_fields` strictly equals `1`. Otherwise the condition is not met.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L890–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L890-L903) `<module>`; [delivery_note_item.json L910–914](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L910-L914) `<module>`

---

<a id="e-stk-rcpt-dlv-537"></a>

### E-STK-RCPT-DLV-537 · Delivery Note Item · collapsible_depends_on for discount_and_margin

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

The Delivery Note Item definition attaches a collapsible-section expression to `discount_and_margin`. The expression is true when the field `margin_type` is truthy or the field `discount_amount` is truthy or the field `distributed_discount_amount` is truthy, and false otherwise. The framework uses it to decide how the section is first shown.

**Open questions**

- How the framework applies a true or false collapsible-section expression is not part of these sources.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L281–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L281-L287) `<module>`

---

<a id="e-stk-rcpt-dlv-538"></a>

### E-STK-RCPT-DLV-538 · Delivery Settings · identity and lifecycle

`data-model` · trigger `before_insert` · applies to Delivery Settings · confidence high

Delivery Settings is a single settings record; it cannot be submitted. The definition gives no naming expression. Changes to records are tracked; quick entry is enabled. Lists are ordered by `creation` descending.

**Evidence** [delivery_settings.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L9-L9) `<module>`; [delivery_settings.json L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L61-L61) `<module>`; [delivery_settings.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L4-L4) `<module>`; [delivery_settings.json L56–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L56-L56) `<module>`; [delivery_settings.json L80–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L80-L80) `<module>`; [delivery_settings.json L75–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L75-L75) `<module>`; [delivery_settings.json L77–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L77-L77) `<module>`; [delivery_settings.json L78–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L78-L78) `<module>`

---

<a id="e-stk-rcpt-dlv-539"></a>

### E-STK-RCPT-DLV-539 · Delivery Settings · role grants for Delivery Manager

`permission` · trigger `called-by:has_permission` · applies to Delivery Settings · confidence high

At permission level 0, the Delivery Settings definition grants `create`, `delete`, `email`, `print`, `read`, `share`, `write` to the following roles. The roles are Delivery Manager.

**Evidence** [delivery_settings.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L9-L9) `<module>`; [delivery_settings.json L63–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L63-L74) `<module>`

---

<a id="e-stk-rcpt-dlv-540"></a>

### E-STK-RCPT-DLV-540 · Delivery Settings · Link fields from dispatch_template

`data-model` · trigger `validate` · applies to Delivery Settings · confidence high

The Delivery Settings schema assigns the `Link` field type to `dispatch_template`, `dispatch_attachment`. For `dispatch_template`, the linked document type is `Email Template`. For `dispatch_attachment`, the linked document type is `Print Format`.

**Evidence** [delivery_settings.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L9-L9) `<module>`; [delivery_settings.json L21–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L21-L34) `<module>`

---

<a id="e-stk-rcpt-dlv-541"></a>

### E-STK-RCPT-DLV-541 · Delivery Settings · Check fields from send_with_attachment

`data-model` · trigger `validate` · applies to Delivery Settings · confidence high

The Delivery Settings schema assigns the `Check` field type to `send_with_attachment`.

**Evidence** [delivery_settings.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L9-L9) `<module>`; [delivery_settings.json L35–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L35-L40) `<module>`

---

<a id="e-stk-rcpt-dlv-542"></a>

### E-STK-RCPT-DLV-542 · Delivery Settings · Int fields from stop_delay

`data-model` · trigger `validate` · applies to Delivery Settings · confidence high

The Delivery Settings schema assigns the `Int` field type to `stop_delay`.

**Evidence** [delivery_settings.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L9-L9) `<module>`; [delivery_settings.json L45–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L45-L51) `<module>`

---

<a id="e-stk-rcpt-dlv-543"></a>

### E-STK-RCPT-DLV-543 · Delivery Settings · non_negative from stop_delay

`data-model` · trigger `validate` · applies to Delivery Settings · confidence high

The field definition for Delivery Settings disallows negative input for `stop_delay`.

**Evidence** [delivery_settings.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L9-L9) `<module>`; [delivery_settings.json L45–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L45-L51) `<module>`

---

<a id="e-stk-rcpt-dlv-544"></a>

### E-STK-RCPT-DLV-544 · Delivery Settings · initial default for send_with_attachment

`defaulting` · trigger `client` · applies to Delivery Settings · confidence high

The Delivery Settings definition sets the initial default `0` for `send_with_attachment`.

**Evidence** [delivery_settings.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L9-L9) `<module>`; [delivery_settings.json L35–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L35-L40) `<module>`

---

<a id="e-stk-rcpt-dlv-545"></a>

### E-STK-RCPT-DLV-545 · Delivery Settings · depends_on for dispatch_attachment

`data-model` · trigger `client` · applies to Delivery Settings · confidence high

On the Delivery Settings form, show `dispatch_attachment` when the field `send_with_attachment` is truthy. Otherwise the condition is not met.

**Evidence** [delivery_settings.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L9-L9) `<module>`; [delivery_settings.json L27–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L27-L34) `<module>`

---

<a id="e-stk-rcpt-dlv-546"></a>

### E-STK-RCPT-DLV-546 · Delivery Stop · identity and lifecycle

`data-model` · trigger `before_insert` · applies to Delivery Stop · confidence high

Delivery Stop is a child table; its rows live only inside a parent document and it has no submission of its own. The definition gives no naming expression. Changes to records are tracked; quick entry is enabled. Lists are ordered by `creation` descending.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L189–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L189-L189) `<module>`; [delivery_stop.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L4-L4) `<module>`; [delivery_stop.json L184–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L184-L184) `<module>`; [delivery_stop.json L196–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L196-L196) `<module>`; [delivery_stop.json L192–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L192-L192) `<module>`; [delivery_stop.json L193–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L193-L193) `<module>`; [delivery_stop.json L194–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L194-L194) `<module>`

---
