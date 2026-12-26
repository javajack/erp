---
title: "E-STK-ITEM: rules 361 to 480"
description: "Rule catalogue for Items, item details lookup, prices, warehouses and stock settings, part 4 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 5 for [Items, item details lookup, prices, warehouses and stock settings](/kb/inventory/e-stk-item/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-item-361"></a>

### E-STK-ITEM-361 · Item Customer Detail fields: customer_name, customer_group, ref_code

`data-model` · trigger `validate` · applies to Item Customer Detail · confidence high

Item Customer Detail field definitions. The link field `customer_name` links to Customer. It is not mandatory. The link field `customer_group` links to Customer Group. It is not mandatory. The data field `ref_code` is defined. It is always mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_customer_detail.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_customer_detail/item_customer_detail.py#L8-L8) `<module>`; [item_customer_detail.json L15–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_customer_detail/item_customer_detail.json#L15-L52) `<module>`

---

<a id="e-stk-item-362"></a>

### E-STK-ITEM-362 · Item Default identity

`data-model` · trigger `validate` · applies to Item Default · confidence high

Item Default is a child table: its rows exist only inside a parent record. It has no submit step. The definition sets no naming rule, so naming is left to the controller or the framework default. Renaming is not enabled. Changes to records are tracked in a version history. New records can be created from a short quick-entry form. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_default.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.py#L8-L8) `<module>`; [item_default.json L259–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L259-L259) `<module>`; [item_default.json L272–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L272-L272) `<module>`; [item_default.json L267–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L267-L267) `<module>`; [item_default.json L269–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L269-L269) `<module>`; [item_default.json L270–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L270-L270) `<module>`

---

<a id="e-stk-item-363"></a>

### E-STK-ITEM-363 · Item Default fields: company, default_warehouse, default_price_list and related

`data-model` · trigger `validate` · applies to Item Default · confidence high

Item Default field definitions. The link field `company` links to Company. It is always mandatory. User-permission restrictions on the linked records are not applied to this field. The link field `default_warehouse` links to Warehouse. It is not mandatory. User-permission restrictions on the linked records are not applied to this field. The link field `default_price_list` links to Price List. It is not mandatory. The link field `buying_cost_center` links to Cost Center. It is not mandatory. User-permission restrictions on the linked records are not applied to this field. The link field `default_supplier` links to Supplier. It is not mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_default.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.py#L8-L8) `<module>`; [item_default.json L40–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L40-L57) `<module>`; [item_default.json L62–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L62-L70) `<module>`; [item_default.json L76–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L76-L91) `<module>`

---

<a id="e-stk-item-364"></a>

### E-STK-ITEM-364 · Item Default fields: expense_account, selling_cost_center, income_account and related

`data-model` · trigger `validate` · applies to Item Default · confidence high

Item Default field definitions. The link field `expense_account` links to Account. It is not mandatory. User-permission restrictions on the linked records are not applied to this field. The link field `selling_cost_center` links to Cost Center. It is not mandatory. The link field `income_account` links to Account. It is not mandatory. The link field `default_discount_account` links to Account. It is not mandatory. The link field `default_provisional_account` links to Account. It is not mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_default.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.py#L8-L8) `<module>`; [item_default.json L96–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L96-L104) `<module>`; [item_default.json L110–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L110-L117) `<module>`; [item_default.json L122–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L122-L142) `<module>`

---

<a id="e-stk-item-365"></a>

### E-STK-ITEM-365 · Item Default fields: deferred_expense_account, deferred_revenue_account, default_cogs_account and related

`data-model` · trigger `validate` · applies to Item Default · confidence high

Item Default field definitions. The link field `deferred_expense_account` links to Account. It is not mandatory. It is shown only when `enable_deferred_expense` of the parent record. User-permission restrictions on the linked records are not applied to this field. The link field `deferred_revenue_account` links to Account. It is not mandatory. It is shown only when `enable_deferred_revenue` of the parent record. The link field `default_cogs_account` links to Account. It is not mandatory. The link field `purchase_expense_account` links to Account. It is not mandatory. User-permission restrictions on the linked records are not applied to this field. The link field `purchase_expense_contra_account` links to Account. It is not mandatory. User-permission restrictions on the linked records are not applied to this field.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_default.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.py#L8-L8) `<module>`; [item_default.json L148–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L148-L166) `<module>`; [item_default.json L180–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L180-L204) `<module>`

---

<a id="e-stk-item-366"></a>

### E-STK-ITEM-366 · Item Default fields: expenses_added_to_stock_account, expenses_added_to_stock_contra_account, purchase_price_variance_account and related

`data-model` · trigger `validate` · applies to Item Default · confidence high

Item Default field definitions. The link field `expenses_added_to_stock_account` links to Account. It is not mandatory. User-permission restrictions on the linked records are not applied to this field. The link field `expenses_added_to_stock_contra_account` links to Account. It is not mandatory. User-permission restrictions on the linked records are not applied to this field. The link field `purchase_price_variance_account` links to Account. It is not mandatory. User-permission restrictions on the linked records are not applied to this field. The link field `manufacturing_variance_account` links to Account. It is not mandatory. User-permission restrictions on the linked records are not applied to this field. The link field `default_inventory_account` links to Account. It is not mandatory. User-permission restrictions on the linked records are not applied to this field.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_default.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.py#L8-L8) `<module>`; [item_default.json L205–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L205-L249) `<module>`

---

<a id="e-stk-item-367"></a>

### E-STK-ITEM-367 · Item Default fields: inventory_account_currency

`data-model` · trigger `validate` · applies to Item Default · confidence high

Item Default field definitions. The link field `inventory_account_currency` links to Currency. It is not mandatory. It is read-only on forms. Its value is copied from `account_currency` of the record selected in `default_inventory_account`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_default.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.py#L8-L8) `<module>`; [item_default.json L250–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L250-L257) `<module>`

---

<a id="e-stk-item-368"></a>

### E-STK-ITEM-368 · Item Lead Time identity

`naming` · trigger `validate` · applies to Item Lead Time · confidence high

Item Lead Time is a standalone record. It has no submit step. The definition names each record after the value of `item_code`. Users may rename a record. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_lead_time.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.py#L15-L15) `<module>`; [item_lead_time.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L4-L4) `<module>`; [item_lead_time.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L3-L3) `<module>`; [item_lead_time.json L252–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L252-L252) `<module>`; [item_lead_time.json L253–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L253-L253) `<module>`

---

<a id="e-stk-item-369"></a>

### E-STK-ITEM-369 · Item Lead Time role grants

`permission` · trigger `called-by:has_permission` · applies to Item Lead Time · confidence high

Item Lead Time permissions. At permission level 0, System Manager, Manufacturing Manager, Item Manager are each granted: read, write, create, delete, report, export, share, print, email. At permission level 0, Stock Manager, Manufacturing User are each granted: read, report, export, share, print, email. No other role is listed, and no operation beyond those named is granted to a listed role.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_lead_time.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.py#L15-L15) `<module>`; [item_lead_time.json L195–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L195-L250) `<module>`

---

<a id="e-stk-item-370"></a>

### E-STK-ITEM-370 · Item Lead Time fields: item_code, item_name, buffer_time and related

`data-model` · trigger `validate` · applies to Item Lead Time · confidence high

Item Lead Time field definitions. The link field `item_code` links to Item. It is not mandatory. Its value must be unique across records. The data field `item_name` is defined. It is not mandatory. It is read-only on forms. Its value is copied from `item_name` of the record selected in `item_code`. The integer field `buffer_time` is defined. It is not mandatory. Negative values are not accepted. The integer field `no_of_shift` is defined. It is not mandatory. Its default is `1`. Negative values are not accepted. The integer field `manufacturing_time_in_mins` is defined. It is not mandatory. Negative values are not accepted.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_lead_time.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.py#L15-L15) `<module>`; [item_lead_time.json L37–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L37-L43) `<module>`; [item_lead_time.json L48–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L48-L54) `<module>`; [item_lead_time.json L68–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L68-L75) `<module>`; [item_lead_time.json L81–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L81-L87) `<module>`; [item_lead_time.json L92–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L92-L98) `<module>`

---

<a id="e-stk-item-371"></a>

### E-STK-ITEM-371 · Item Lead Time fields: total_workstation_time, daily_yield, capacity_per_day and related

`data-model` · trigger `validate` · applies to Item Lead Time · confidence high

Item Lead Time field definitions. The integer field `total_workstation_time` is defined. It is not mandatory. The percentage field `daily_yield` is defined. It is not mandatory. Its default is `90`. Negative values are not accepted. The integer field `capacity_per_day` is defined. It is not mandatory. The integer field `no_of_units_produced` is defined. It is not mandatory. The integer field `purchase_time` is defined. It is not mandatory. Negative values are not accepted.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_lead_time.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.py#L15-L15) `<module>`; [item_lead_time.json L99–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L99-L133) `<module>`

---

<a id="e-stk-item-372"></a>

### E-STK-ITEM-372 · Item Lead Time fields: shift_time_in_hours, no_of_workstations, stock_uom

`data-model` · trigger `validate` · applies to Item Lead Time · confidence high

Item Lead Time field definitions. The integer field `shift_time_in_hours` is defined. It is not mandatory. Negative values are not accepted. The integer field `no_of_workstations` is defined. It is not mandatory. Negative values are not accepted. The link field `stock_uom` links to UOM. It is not mandatory. It is read-only on forms. Its value is copied from `stock_uom` of the record selected in `item_code`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_lead_time.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.py#L15-L15) `<module>`; [item_lead_time.json L134–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L134-L140) `<module>`; [item_lead_time.json L154–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L154-L160) `<module>`; [item_lead_time.json L166–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L166-L173) `<module>`

---

<a id="e-stk-item-373"></a>

### E-STK-ITEM-373 · Item Manufacturer identity

`data-model` · trigger `validate` · applies to Item Manufacturer · confidence high

Item Manufacturer is a standalone record. It has no submit step. The definition sets no naming rule, so naming is left to the controller or the framework default. Renaming is not enabled. Changes to records are tracked in a version history. New records can be created from a short quick-entry form. Records can be bulk imported. Records are titled by `item_code`. Lists sort by `creation` in `ASC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_manufacturer.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L12-L12) `<module>`; [item_manufacturer.json L116–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L116-L116) `<module>`; [item_manufacturer.json L111–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L111-L111) `<module>`; [item_manufacturer.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L3-L3) `<module>`; [item_manufacturer.json L115–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L115-L115) `<module>`; [item_manufacturer.json L112–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L112-L112) `<module>`; [item_manufacturer.json L113–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L113-L113) `<module>`

---

<a id="e-stk-item-374"></a>

### E-STK-ITEM-374 · Item Manufacturer role grants

`permission` · trigger `called-by:has_permission` · applies to Item Manufacturer · confidence high

Item Manufacturer permissions. At permission level 0, Stock User, Stock Manager, Item Manager are each granted: read, write, create, delete, report, export, share, print, email. No other role is listed, and no operation beyond those named is granted to a listed role.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_manufacturer.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L12-L12) `<module>`; [item_manufacturer.json L73–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L73-L110) `<module>`

---

<a id="e-stk-item-375"></a>

### E-STK-ITEM-375 · Item Manufacturer fields: manufacturer, manufacturer_part_no, item_code and related

`data-model` · trigger `validate` · applies to Item Manufacturer · confidence high

Item Manufacturer field definitions. The link field `manufacturer` links to Manufacturer. It is always mandatory. The data field `manufacturer_part_no` is defined. It is always mandatory. The link field `item_code` links to Item. It is always mandatory. The data field `item_name` is defined. It is not mandatory. It is read-only on forms. Its value is copied from `item_name` of the record selected in `item_code`. The small text field `description` is defined. It is not mandatory. It is read-only on forms. Its value is copied from `description` of the record selected in `item_code`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_manufacturer.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L12-L12) `<module>`; [item_manufacturer.json L18–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L18-L46) `<module>`; [item_manufacturer.json L51–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L51-L57) `<module>`

---

<a id="e-stk-item-376"></a>

### E-STK-ITEM-376 · Item Manufacturer fields: is_default

`data-model` · trigger `validate` · applies to Item Manufacturer · confidence high

Item Manufacturer field definitions. The check box field `is_default` is defined. It is not mandatory. Its default is `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_manufacturer.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L12-L12) `<module>`; [item_manufacturer.json L58–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L58-L64) `<module>`

---

<a id="e-stk-item-377"></a>

### E-STK-ITEM-377 · Item Price identity

`naming` · trigger `validate` · applies to Item Price · confidence high

Item Price is a standalone record. It has no submit step. The definition gives each record a random `hash` name. Renaming is not enabled. Changes to records are tracked in a version history. New records can be created from a short quick-entry form. Records can be bulk imported. Records are titled by `item_name`. Lists sort by `creation` in `ASC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_price.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L16-L16) `<module>`; [item_price.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L4-L4) `<module>`; [item_price.json L270–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L270-L270) `<module>`; [item_price.json L264–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L264-L264) `<module>`; [item_price.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L3-L3) `<module>`; [item_price.json L269–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L269-L269) `<module>`; [item_price.json L266–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L266-L266) `<module>`; [item_price.json L267–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L267-L267) `<module>`

---

<a id="e-stk-item-378"></a>

### E-STK-ITEM-378 · Item Price role grants

`permission` · trigger `called-by:has_permission` · applies to Item Price · confidence high

Item Price permissions. At permission level 0, Sales Master Manager, Purchase Master Manager are each granted: read, write, create, delete, report, export, import, share, print, email. No other role is listed, and no operation beyond those named is granted to a listed role.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_price.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L16-L16) `<module>`; [item_price.json L236–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L236-L263) `<module>`

---

<a id="e-stk-item-379"></a>

### E-STK-ITEM-379 · Item Price fields: item_code, uom, packing_unit and related

`data-model` · trigger `validate` · applies to Item Price · confidence high

Item Price field definitions. The link field `item_code` links to Item. It is always mandatory. The link field `uom` links to UOM. It is always mandatory. Its value is copied from `stock_uom` of the record selected in `item_code`, only while this field is empty. The integer field `packing_unit` is defined. It is not mandatory. Its default is `0`. The data field `item_name` is defined. It is not mandatory. It is read-only on forms. The link field `brand` links to Brand. It is not mandatory. It is read-only on forms. Its value is copied from `brand` of the record selected in `item_code`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_price.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L16-L16) `<module>`; [item_price.json L41–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L41-L70) `<module>`; [item_price.json L75–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L75-L90) `<module>`

---

<a id="e-stk-item-380"></a>

### E-STK-ITEM-380 · Item Price fields: item_description, price_list, customer and related

`data-model` · trigger `validate` · applies to Item Price · confidence high

Item Price field definitions. The rich text field `item_description` is defined. It is not mandatory. It is read-only on forms. The link field `price_list` links to Price List. It is always mandatory. The link field `customer` links to Customer. It is not mandatory. It is shown only when `selling` equals 1. The link field `supplier` links to Supplier. It is not mandatory. It is shown only when `buying` equals 1. The check box field `buying` is defined. It is not mandatory. Its default is `0`. It is read-only on forms.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_price.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L16-L16) `<module>`; [item_price.json L91–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L91-L96) `<module>`; [item_price.json L103–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L103-L128) `<module>`; [item_price.json L133–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L133-L139) `<module>`

---

<a id="e-stk-item-381"></a>

### E-STK-ITEM-381 · Item Price fields: selling, currency, price_list_rate and related

`data-model` · trigger `validate` · applies to Item Price · confidence high

Item Price field definitions. The check box field `selling` is defined. It is not mandatory. Its default is `0`. It is read-only on forms. The link field `currency` links to Currency. It is not mandatory. It is read-only on forms. Its value is copied from `currency` of the record selected in `price_list`. The currency field `price_list_rate` is expressed in the currency given by `currency`. It is always mandatory. The date field `valid_from` is defined. It is not mandatory. Its default is `Today`. The integer field `lead_time_days` is defined. It is not mandatory. Its default is `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_price.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L16-L16) `<module>`; [item_price.json L140–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L140-L146) `<module>`; [item_price.json L152–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L152-L160) `<module>`; [item_price.json L165–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L165-L176) `<module>`; [item_price.json L181–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L181-L192) `<module>`

---

<a id="e-stk-item-382"></a>

### E-STK-ITEM-382 · Item Price fields: valid_upto, note, reference and related

`data-model` · trigger `validate` · applies to Item Price · confidence high

Item Price field definitions. The date field `valid_upto` is defined. It is not mandatory. The text field `note` is defined. It is not mandatory. The data field `reference` is defined. It is not mandatory. The link field `batch_no` links to Batch. It is not mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_price.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L16-L16) `<module>`; [item_price.json L197–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L197-L201) `<module>`; [item_price.json L206–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L206-L223) `<module>`

---

<a id="e-stk-item-383"></a>

### E-STK-ITEM-383 · Item Quality Inspection Parameter identity

`naming` · trigger `validate` · applies to Item Quality Inspection Parameter · confidence high

Item Quality Inspection Parameter is a child table: its rows exist only inside a parent record. It has no submit step. The definition gives each record a random `hash` name. Renaming is not enabled. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_quality_inspection_parameter.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.py#L8-L8) `<module>`; [item_quality_inspection_parameter.json L91–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L91-L91) `<module>`; [item_quality_inspection_parameter.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L3-L3) `<module>`; [item_quality_inspection_parameter.json L99–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L99-L99) `<module>`; [item_quality_inspection_parameter.json L100–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L100-L100) `<module>`

---

<a id="e-stk-item-384"></a>

### E-STK-ITEM-384 · Item Quality Inspection Parameter fields: specification, value, acceptance_formula and related

`data-model` · trigger `validate` · applies to Item Quality Inspection Parameter · confidence high

Item Quality Inspection Parameter field definitions. The link field `specification` links to Quality Inspection Parameter. It is always mandatory. The data field `value` is defined. It is not mandatory. It is shown only when (not `formula_based_criteria` and not `numeric`). The code field `acceptance_formula` holds an expression of type `PythonExpression`. It is not mandatory. It is shown only when the field `formula_based_criteria` has a value. The check box field `formula_based_criteria` is defined. It is not mandatory. Its default is `0`. The float field `min_value` is defined. It is not mandatory. It is shown only when (not `formula_based_criteria` and `numeric`).

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_quality_inspection_parameter.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.py#L8-L8) `<module>`; [item_quality_inspection_parameter.json L20–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L20-L40) `<module>`; [item_quality_inspection_parameter.json L45–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L45-L65) `<module>`

---

<a id="e-stk-item-385"></a>

### E-STK-ITEM-385 · Item Quality Inspection Parameter fields: max_value, numeric, parameter_group

`data-model` · trigger `validate` · applies to Item Quality Inspection Parameter · confidence high

Item Quality Inspection Parameter field definitions. The float field `max_value` is defined. It is not mandatory. It is shown only when (not `formula_based_criteria` and `numeric`). The check box field `numeric` is defined. It is not mandatory. Its default is `1`. The link field `parameter_group` links to Quality Inspection Parameter Group. It is not mandatory. It is read-only on forms. Its value is copied from `parameter_group` of the record selected in `specification`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_quality_inspection_parameter.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.py#L8-L8) `<module>`; [item_quality_inspection_parameter.json L66–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L66-L88) `<module>`

---

<a id="e-stk-item-386"></a>

### E-STK-ITEM-386 · Item Reorder identity

`naming` · trigger `validate` · applies to Item Reorder · confidence high

Item Reorder is a child table: its rows exist only inside a parent record. It has no submit step. The definition gives each record a random `hash` name. Renaming is not enabled. Users cannot create it directly from a list. Lists sort by `creation` in `ASC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_reorder.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.py#L10-L10) `<module>`; [item_reorder.json L65–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.json#L65-L65) `<module>`; [item_reorder.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.json#L4-L4) `<module>`; [item_reorder.json L64–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.json#L64-L64) `<module>`; [item_reorder.json L75–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.json#L75-L75) `<module>`; [item_reorder.json L76–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.json#L76-L76) `<module>`

---

<a id="e-stk-item-387"></a>

### E-STK-ITEM-387 · Item Reorder fields: warehouse_group, warehouse, warehouse_reorder_level and related

`data-model` · trigger `validate` · applies to Item Reorder · confidence high

Item Reorder field definitions. The link field `warehouse_group` links to Warehouse. It is not mandatory. User-permission restrictions on the linked records are not applied to this field. The link field `warehouse` links to Warehouse. It is always mandatory. User-permission restrictions on the linked records are not applied to this field. The float field `warehouse_reorder_level` is defined. It is not mandatory. Negative values are not accepted. The float field `warehouse_reorder_qty` is defined. It is not mandatory. Negative values are not accepted. The select field `material_request_type` offers `Purchase`, `Transfer`, `Material Issue`, `Manufacture`. It is always mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_reorder.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.py#L10-L10) `<module>`; [item_reorder.json L18–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.json#L18-L61) `<module>`

---

<a id="e-stk-item-388"></a>

### E-STK-ITEM-388 · Item Standard Cost identity

`naming` · trigger `validate` · applies to Item Standard Cost · confidence high

Item Standard Cost is a standalone record. It can be submitted and so follows the draft, submitted and cancelled lifecycle. The record name is generated from the chosen `naming_series` value. Renaming is not enabled. Changes to records are tracked in a version history. Records can be bulk imported. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_standard_cost.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L15-L15) `<module>`; [item_standard_cost.json L98–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L98-L98) `<module>`; [item_standard_cost.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L4-L4) `<module>`; [item_standard_cost.json L139–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L139-L139) `<module>`; [item_standard_cost.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L3-L3) `<module>`; [item_standard_cost.json L136–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L136-L136) `<module>`; [item_standard_cost.json L137–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L137-L137) `<module>`

---

<a id="e-stk-item-389"></a>

### E-STK-ITEM-389 · Item Standard Cost role grants

`permission` · trigger `called-by:has_permission` · applies to Item Standard Cost · confidence high

Item Standard Cost permissions. At permission level 0, Stock Manager, Accounts Manager are each granted: read, write, create, delete, submit, cancel, report, export, share, print, email. No other role is listed, and no operation beyond those named is granted to a listed role.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_standard_cost.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L15-L15) `<module>`; [item_standard_cost.json L106–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L106-L135) `<module>`

---

<a id="e-stk-item-390"></a>

### E-STK-ITEM-390 · Item Standard Cost fields: naming_series, item_code, company and related

`data-model` · trigger `validate` · applies to Item Standard Cost · confidence high

Item Standard Cost field definitions. The select field `naming_series` offers `ISC-.YYYY.-`. It is always mandatory. Its default is `ISC-.YYYY.-`. It can be set once and cannot be changed afterwards. The link field `item_code` links to Item. It is always mandatory. The link field `company` links to Company. It is always mandatory. The currency field `standard_rate` is expressed in the currency given by `Company:company:default_currency`. It is always mandatory. The date field `effective_date` is defined. It is always mandatory. Its default is `Today`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_standard_cost.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L15-L15) `<module>`; [item_standard_cost.json L22–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L22-L50) `<module>`; [item_standard_cost.json L55–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L55-L70) `<module>`

---

<a id="e-stk-item-391"></a>

### E-STK-ITEM-391 · Item Standard Cost fields: revaluation_entry, amended_from

`data-model` · trigger `validate` · applies to Item Standard Cost · confidence high

Item Standard Cost field definitions. The link field `revaluation_entry` links to Stock Reconciliation. It is not mandatory. It is read-only on forms. It is not carried over when the record is duplicated. The link field `amended_from` links to Item Standard Cost. It is not mandatory. It is read-only on forms. It is not carried over when the record is duplicated.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_standard_cost.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L15-L15) `<module>`; [item_standard_cost.json L76–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L76-L94) `<module>`

---

<a id="e-stk-item-392"></a>

### E-STK-ITEM-392 · Item Supplier identity

`data-model` · trigger `validate` · applies to Item Supplier · confidence high

Item Supplier is a child table: its rows exist only inside a parent record. It has no submit step. The definition sets no naming rule, so naming is left to the controller or the framework default. Renaming is not enabled. Changes to records are tracked in a version history. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_supplier.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_supplier/item_supplier.py#L8-L8) `<module>`; [item_supplier.json L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_supplier/item_supplier.json#L36-L36) `<module>`; [item_supplier.json L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_supplier/item_supplier.json#L48-L48) `<module>`; [item_supplier.json L45–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_supplier/item_supplier.json#L45-L45) `<module>`; [item_supplier.json L46–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_supplier/item_supplier.json#L46-L46) `<module>`

---

<a id="e-stk-item-393"></a>

### E-STK-ITEM-393 · Item Supplier fields: supplier, supplier_part_no

`data-model` · trigger `validate` · applies to Item Supplier · confidence high

Item Supplier field definitions. The link field `supplier` links to Supplier. It is always mandatory. The data field `supplier_part_no` is defined. It is not mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_supplier.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_supplier/item_supplier.py#L8-L8) `<module>`; [item_supplier.json L13–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_supplier/item_supplier.json#L13-L29) `<module>`

---

<a id="e-stk-item-394"></a>

### E-STK-ITEM-394 · Item Tax identity

`data-model` · trigger `validate` · applies to Item Tax · confidence high

Item Tax is a child table: its rows exist only inside a parent record. It has no submit step. The definition sets no naming rule, so naming is left to the controller or the framework default. Renaming is not enabled. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_tax.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_tax/item_tax.py#L8-L8) `<module>`; [item_tax.json L54–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_tax/item_tax.json#L54-L54) `<module>`; [item_tax.json L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_tax/item_tax.json#L62-L62) `<module>`; [item_tax.json L63–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_tax/item_tax.json#L63-L63) `<module>`

---

<a id="e-stk-item-395"></a>

### E-STK-ITEM-395 · Item Tax fields: item_tax_template, tax_category, valid_from and related

`data-model` · trigger `validate` · applies to Item Tax · confidence high

Item Tax field definitions. The link field `item_tax_template` links to Item Tax Template. It is always mandatory. The link field `tax_category` links to Tax Category. It is not mandatory. The date field `valid_from` is defined. It is not mandatory. The float field `maximum_net_rate` is defined. It is not mandatory. The float field `minimum_net_rate` is defined. It is not mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_tax.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_tax/item_tax.py#L8-L8) `<module>`; [item_tax.json L15–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_tax/item_tax.json#L15-L51) `<module>`

---

<a id="e-stk-item-396"></a>

### E-STK-ITEM-396 · Item Variant identity

`data-model` · trigger `validate` · applies to Item Variant · confidence high

Item Variant is a child table: its rows exist only inside a parent record. It has no submit step. The definition sets no naming rule, so naming is left to the controller or the framework default. Renaming is not enabled. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_variant.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant/item_variant.py#L8-L8) `<module>`; [item_variant.json L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant/item_variant.json#L29-L29) `<module>`; [item_variant.json L37–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant/item_variant.json#L37-L37) `<module>`; [item_variant.json L38–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant/item_variant.json#L38-L38) `<module>`

---

<a id="e-stk-item-397"></a>

### E-STK-ITEM-397 · Item Variant fields: item_attribute, item_attribute_value

`data-model` · trigger `validate` · applies to Item Variant · confidence high

Item Variant field definitions. The link field `item_attribute` links to Item Attribute. It is always mandatory. The data field `item_attribute_value` is defined. It is always mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_variant.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant/item_variant.py#L8-L8) `<module>`; [item_variant.json L13–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant/item_variant.json#L13-L27) `<module>`

---

<a id="e-stk-item-398"></a>

### E-STK-ITEM-398 · Item Variant Attribute identity

`data-model` · trigger `validate` · applies to Item Variant Attribute · confidence high

Item Variant Attribute is a child table: its rows exist only inside a parent record. It has no submit step. The definition sets no naming rule, so naming is left to the controller or the framework default. Renaming is not enabled. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_variant_attribute.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.py#L8-L8) `<module>`; [item_variant_attribute.json L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L87-L87) `<module>`; [item_variant_attribute.json L95–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L95-L95) `<module>`; [item_variant_attribute.json L96–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L96-L96) `<module>`

---

<a id="e-stk-item-399"></a>

### E-STK-ITEM-399 · Item Variant Attribute fields: variant_of, attribute, attribute_value and related

`data-model` · trigger `validate` · applies to Item Variant Attribute · confidence high

Item Variant Attribute field definitions. The link field `variant_of` links to Item. It is not mandatory. The link field `attribute` links to Item Attribute. It is always mandatory. The data field `attribute_value` is defined. It is not mandatory. The check box field `numeric_values` is defined. It is not mandatory. Its default is `0`. It is shown only when the field `has_variants` has a value. The section heading field `section_break_4` is defined. It is shown only when the field `numeric_values` has a value.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_variant_attribute.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.py#L8-L8) `<module>`; [item_variant_attribute.json L22–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L22-L37) `<module>`; [item_variant_attribute.json L42–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L42-L59) `<module>`

---

<a id="e-stk-item-400"></a>

### E-STK-ITEM-400 · Item Variant Attribute fields: from_range, increment, to_range and related

`data-model` · trigger `validate` · applies to Item Variant Attribute · confidence high

Item Variant Attribute field definitions. The float field `from_range` is defined. It is not mandatory. The float field `increment` is defined. It is not mandatory. The float field `to_range` is defined. It is not mandatory. The check box field `disabled` is defined. It is not mandatory. Its default is `0`. Its value is copied from `disabled` of the record selected in `attribute`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_variant_attribute.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.py#L8-L8) `<module>`; [item_variant_attribute.json L60–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L60-L69) `<module>`; [item_variant_attribute.json L74–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L74-L85) `<module>`

---

<a id="e-stk-item-401"></a>

### E-STK-ITEM-401 · Item Variant Settings identity

`data-model` · trigger `validate` · applies to Item Variant Settings · confidence high

Item Variant Settings is a single settings record; there is exactly one. It has no submit step. Renaming is not enabled. Changes to records are tracked in a version history. New records can be created from a short quick-entry form. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_variant_settings.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.py#L10-L10) `<module>`; [item_variant_settings.json L54–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.json#L54-L54) `<module>`; [item_variant_settings.json L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.json#L86-L86) `<module>`; [item_variant_settings.json L81–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.json#L81-L81) `<module>`; [item_variant_settings.json L83–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.json#L83-L83) `<module>`; [item_variant_settings.json L84–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.json#L84-L84) `<module>`

---

<a id="e-stk-item-402"></a>

### E-STK-ITEM-402 · Item Variant Settings role grants

`permission` · trigger `called-by:has_permission` · applies to Item Variant Settings · confidence high

Item Variant Settings permissions. At permission level 0, System Manager, Item Manager are each granted: read, write, create, share, print, email. No other role is listed, and no operation beyond those named is granted to a listed role.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_variant_settings.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.py#L10-L10) `<module>`; [item_variant_settings.json L61–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.json#L61-L80) `<module>`

---

<a id="e-stk-item-403"></a>

### E-STK-ITEM-403 · Item Variant Settings fields: do_not_update_variants, allow_rename_attribute_value, fields and related

`data-model` · trigger `validate` · applies to Item Variant Settings · confidence high

Item Variant Settings field definitions. The check box field `do_not_update_variants` is defined. It is not mandatory. Its default is `0`. The check box field `allow_rename_attribute_value` is defined. It is not mandatory. Its default is `0`. The table field `fields` holds child rows of Variant Field. It is not mandatory. The check box field `allow_different_uom` is defined. It is not mandatory. Its default is `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_variant_settings.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.py#L10-L10) `<module>`; [item_variant_settings.json L20–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.json#L20-L33) `<module>`; [item_variant_settings.json L39–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.json#L39-L50) `<module>`

---

<a id="e-stk-item-404"></a>

### E-STK-ITEM-404 · Item Website Specification identity

`data-model` · trigger `validate` · applies to Item Website Specification · confidence high

Item Website Specification is a child table: its rows exist only inside a parent record. It has no submit step. The definition sets no naming rule, so naming is left to the controller or the framework default. Renaming is not enabled. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_website_specification.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_website_specification/item_website_specification.py#L10-L10) `<module>`; [item_website_specification.json L31–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_website_specification/item_website_specification.json#L31-L31) `<module>`; [item_website_specification.json L39–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_website_specification/item_website_specification.json#L39-L39) `<module>`; [item_website_specification.json L40–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_website_specification/item_website_specification.json#L40-L40) `<module>`

---

<a id="e-stk-item-405"></a>

### E-STK-ITEM-405 · Item Website Specification fields: label, description

`data-model` · trigger `validate` · applies to Item Website Specification · confidence high

Item Website Specification field definitions. The data field `label` is defined. It is not mandatory. The rich text field `description` is defined. It is not mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_website_specification.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_website_specification/item_website_specification.py#L10-L10) `<module>`; [item_website_specification.json L13–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_website_specification/item_website_specification.json#L13-L28) `<module>`

---

<a id="e-stk-item-406"></a>

### E-STK-ITEM-406 · Manufacturer identity

`naming` · trigger `validate` · applies to Manufacturer · confidence high

Manufacturer is a standalone record. It has no submit step. The definition names each record after the value of `short_name`. Users may rename a record. Records can be bulk imported. Records are titled by `short_name`. Record search also looks at `short_name`, `full_name`. The record name appears in global search. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [manufacturer.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.py#L9-L9) `<module>`; [manufacturer.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L5-L5) `<module>`; [manufacturer.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L4-L4) `<module>`; [manufacturer.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L3-L3) `<module>`; [manufacturer.json L132–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L132-L132) `<module>`; [manufacturer.json L127–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L127-L127) `<module>`; [manufacturer.json L128–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L128-L128) `<module>`; [manufacturer.json L129–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L129-L129) `<module>`; [manufacturer.json L130–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L130-L130) `<module>`

---

<a id="e-stk-item-407"></a>

### E-STK-ITEM-407 · Manufacturer role grants

`permission` · trigger `called-by:has_permission` · applies to Manufacturer · confidence high

Manufacturer permissions. At permission level 0, Stock Manager is granted: read, write, create, delete, report, export, share, print, email. At permission level 0, Stock User is granted: read, report, export, share, print, email. At permission level 0, Accounts Manager, Accounts User are each granted: select. No other role is listed, and no operation beyond those named is granted to a listed role.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [manufacturer.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.py#L9-L9) `<module>`; [manufacturer.json L96–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L96-L126) `<module>`

---

<a id="e-stk-item-408"></a>

### E-STK-ITEM-408 · Manufacturer fields: short_name, full_name, website and related

`data-model` · trigger `validate` · applies to Manufacturer · confidence high

Manufacturer field definitions. The data field `short_name` is defined. It is always mandatory. Its value must be unique across records. The data field `full_name` is defined. It is not mandatory. The data field `website` is defined. It is not mandatory. The link field `country` links to Country. It is not mandatory. The image attachment field `logo` is defined. It is not mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [manufacturer.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.py#L9-L9) `<module>`; [manufacturer.json L26–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L26-L55) `<module>`

---

<a id="e-stk-item-409"></a>

### E-STK-ITEM-409 · Manufacturer fields: notes, address_contacts

`data-model` · trigger `validate` · applies to Manufacturer · confidence high

Manufacturer field definitions. The small text field `notes` is defined. It is not mandatory. The section heading field `address_contacts` is defined. It is shown only when the record has already been saved (not `__islocal`).

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [manufacturer.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.py#L9-L9) `<module>`; [manufacturer.json L56–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L56-L67) `<module>`

---

<a id="e-stk-item-410"></a>

### E-STK-ITEM-410 · Price List identity

`naming` · trigger `validate` · applies to Price List · confidence high

Price List is a standalone record. It has no submit step. The definition names each record after the value of `price_list_name`. Users may rename a record. Records can be bulk imported. Record search also looks at `currency`. The record name appears in global search. Record names are marked as translatable. At most 1 file attachment is allowed. Lists sort by `creation` in `ASC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [price_list.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L24-L24) `<module>`; [price_list.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L5-L5) `<module>`; [price_list.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L4-L4) `<module>`; [price_list.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L3-L3) `<module>`; [price_list.json L164–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L164-L164) `<module>`; [price_list.json L165–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L165-L165) `<module>`; [price_list.json L169–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L169-L169) `<module>`; [price_list.json L89–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L89-L89) `<module>`; [price_list.json L166–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L166-L166) `<module>`; [price_list.json L167–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L167-L167) `<module>`

---

<a id="e-stk-item-411"></a>

### E-STK-ITEM-411 · Price List role grants

`permission` · trigger `called-by:has_permission` · applies to Price List · confidence high

Price List permissions. At permission level 0, Sales User, Purchase User are each granted: read, report. At permission level 0, Sales Master Manager is granted: read, write, create, delete, report, export, import, share. At permission level 0, Purchase Master Manager is granted: read, write, create, delete, report, share. At permission level 0, Manufacturing User is granted: read. At permission level 0, Accounts Manager, Accounts User, Delivery Manager, Delivery User, Maintenance Manager, Maintenance User, Stock Manager, Website Manager are each granted: select. No other role is listed, and no operation beyond those named is granted to a listed role.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [price_list.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L24-L24) `<module>`; [price_list.json L96–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L96-L163) `<module>`

---

<a id="e-stk-item-412"></a>

### E-STK-ITEM-412 · Price List fields: enabled, price_list_name, currency and related

`data-model` · trigger `validate` · applies to Price List · confidence high

Price List field definitions. The check box field `enabled` is defined. It is not mandatory. Its default is `1`. The data field `price_list_name` is defined. It is always mandatory. Its value must be unique across records. It is not carried over when the record is duplicated. The link field `currency` links to Currency. It is always mandatory. The check box field `buying` is defined. It is not mandatory. Its default is `0`. The check box field `selling` is defined. It is not mandatory. Its default is `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [price_list.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L24-L24) `<module>`; [price_list.json L24–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L24-L29) `<module>`; [price_list.json L34–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L34-L68) `<module>`

---

<a id="e-stk-item-413"></a>

### E-STK-ITEM-413 · Price List fields: price_not_uom_dependent, countries

`data-model` · trigger `validate` · applies to Price List · confidence high

Price List field definitions. The check box field `price_not_uom_dependent` is defined. It is not mandatory. Its default is `0`. The table field `countries` holds child rows of Price List Country. It is not mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [price_list.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L24-L24) `<module>`; [price_list.json L69–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L69-L74) `<module>`; [price_list.json L79–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L79-L84) `<module>`

---

<a id="e-stk-item-414"></a>

### E-STK-ITEM-414 · Price List Country identity

`data-model` · trigger `validate` · applies to Price List Country · confidence high

Price List Country is a child table: its rows exist only inside a parent record. It has no submit step. The definition sets no naming rule, so naming is left to the controller or the framework default. Renaming is not enabled. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [price_list_country.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list_country/price_list_country.py#L8-L8) `<module>`; [price_list_country.json L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list_country/price_list_country.json#L20-L20) `<module>`; [price_list_country.json L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list_country/price_list_country.json#L28-L28) `<module>`; [price_list_country.json L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list_country/price_list_country.json#L29-L29) `<module>`

---

<a id="e-stk-item-415"></a>

### E-STK-ITEM-415 · Price List Country fields: country

`data-model` · trigger `validate` · applies to Price List Country · confidence high

Price List Country field definitions. The link field `country` links to Country. It is always mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [price_list_country.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list_country/price_list_country.py#L8-L8) `<module>`; [price_list_country.json L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list_country/price_list_country.json#L11-L18) `<module>`

---

<a id="e-stk-item-416"></a>

### E-STK-ITEM-416 · Stock Settings identity

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

Stock Settings is a single settings record; there is exactly one. It has no submit step. Renaming is not enabled. Changes to records are tracked in a version history. New records can be created from a short quick-entry form. Lists sort by `creation` in `ASC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L598–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L598-L598) `<module>`; [stock_settings.json L625–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L625-L625) `<module>`; [stock_settings.json L620–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L620-L620) `<module>`; [stock_settings.json L622–622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L622-L622) `<module>`; [stock_settings.json L623–623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L623-L623) `<module>`

---

<a id="e-stk-item-417"></a>

### E-STK-ITEM-417 · Stock Settings role grants

`permission` · trigger `called-by:has_permission` · applies to Stock Settings · confidence high

Stock Settings permissions. At permission level 0, Stock Manager is granted: read, write, create, share, print, email. At permission level 0, Sales User is granted: read. No other role is listed, and no operation beyond those named is granted to a listed role.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L605–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L605-L619) `<module>`

---

<a id="e-stk-item-418"></a>

### E-STK-ITEM-418 · Stock Settings fields: item_naming_by, item_group, stock_uom and related

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

Stock Settings field definitions. The select field `item_naming_by` offers `Item Code`, `Naming Series`. It is not mandatory. Its default is `Item Code`. The link field `item_group` links to Item Group. It is not mandatory. The link field `stock_uom` links to UOM. It is not mandatory. The select field `valuation_method` offers `FIFO`, `Moving Average`, `LIFO`, `Standard Cost`. It is not mandatory. The float field `over_delivery_receipt_allowance` is defined. It is not mandatory. Negative values are not accepted.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L91–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L91-L113) `<module>`; [stock_settings.json L118–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L118-L131) `<module>`

---

<a id="e-stk-item-419"></a>

### E-STK-ITEM-419 · Stock Settings fields: action_if_quality_inspection_is_not_submitted, show_barcode_field, clean_description_html and related

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

Stock Settings field definitions. The select field `action_if_quality_inspection_is_not_submitted` offers `Stop`, `Warn`. It is not mandatory. Its default is `Stop`. The check box field `show_barcode_field` is defined. It is not mandatory. Its default is `1`. The check box field `clean_description_html` is defined. It is not mandatory. Its default is `1`. The section heading field `section_break_7` is defined. It is shown only when the field `enable_serial_and_batch_no_for_item` has a value. The check box field `auto_insert_price_list_rate_if_missing` is defined. It is not mandatory. Its default is `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L132–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L132-L163) `<module>`

---

<a id="e-stk-item-420"></a>

### E-STK-ITEM-420 · Stock Settings fields: allow_negative_stock, auto_indent, reorder_email_notify and related

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

Stock Settings field definitions. The check box field `allow_negative_stock` is defined. It is not mandatory. Its default is `0`. The check box field `auto_indent` is defined. It is not mandatory. Its default is `0`. The check box field `reorder_email_notify` is defined. It is not mandatory. Its default is `0`. The date field `stock_frozen_upto` is defined. It is not mandatory. The integer field `stock_frozen_upto_days` is defined. It is not mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L164–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L164-L171) `<module>`; [stock_settings.json L177–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L177-L202) `<module>`

---

<a id="e-stk-item-421"></a>

### E-STK-ITEM-421 · Stock Settings fields: stock_auth_role, use_naming_series, naming_series_prefix and related

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

Stock Settings field definitions. The link field `stock_auth_role` links to Role. It is not mandatory. It is shown only when (`stock_frozen_upto` or `stock_frozen_upto_days`). The check box field `use_naming_series` is defined. It is not mandatory. Its default is `0`. The data field `naming_series_prefix` is defined. It is not mandatory. Its default is `BATCH-`. It is shown only when `use_naming_series` equals 1. The link field `role_allowed_to_create_edit_back_dated_transactions` links to Role. It is not mandatory. The check box field `disable_serial_no_and_batch_selector` is defined. It is not mandatory. Its default is `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L203–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L203-L231) `<module>`; [stock_settings.json L241–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L241-L247) `<module>`

---

<a id="e-stk-item-422"></a>

### E-STK-ITEM-422 · Stock Settings fields: role_allowed_to_over_deliver_receive, action_if_quality_inspection_is_rejected, mr_qty_allowance and related

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

Stock Settings field definitions. The link field `role_allowed_to_over_deliver_receive` links to Role. It is not mandatory. The select field `action_if_quality_inspection_is_rejected` offers `Stop`, `Warn`. It is not mandatory. Its default is `Stop`. The float field `mr_qty_allowance` is defined. It is not mandatory. Negative values are not accepted. The check box field `update_existing_price_list_rate` is defined. It is not mandatory. Its default is `0`. It is shown only when the field `auto_insert_price_list_rate_if_missing` has a value. The check box field `enable_stock_reservation` is defined. It is not mandatory. Its default is `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L248-L254) `<module>`; [stock_settings.json L269–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L269-L289) `<module>`; [stock_settings.json L329–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L329-L335) `<module>`

---

<a id="e-stk-item-423"></a>

### E-STK-ITEM-423 · Stock Settings fields: allow_partial_reservation, pick_serial_and_batch_based_on, auto_create_serial_and_batch_bundle_for_outward and related

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

Stock Settings field definitions. The check box field `allow_partial_reservation` is defined. It is not mandatory. Its default is `1`. It is shown only when `enable_stock_reservation`. The select field `pick_serial_and_batch_based_on` offers `FIFO`, `LIFO`, `Expiry`. It is mandatory only when `enable_serial_and_batch_no_for_item` and `auto_create_serial_and_batch_bundle_for_outward`. Its default is `FIFO`. It is shown only when `enable_serial_and_batch_no_for_item` and `auto_create_serial_and_batch_bundle_for_outward`. The check box field `auto_create_serial_and_batch_bundle_for_outward` is defined. It is not mandatory. Its default is `1`. It is shown only when the field `enable_serial_and_batch_no_for_item` has a value. The check box field `auto_reserve_serial_and_batch` is defined. It is not mandatory. Its default is `1`. It is shown only when `enable_stock_reservation`. The check box field `allow_to_edit_stock_uom_qty_for_sales` is defined. It is not mandatory. Its default is `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L340–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L340-L371) `<module>`; [stock_settings.json L382–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L382-L388) `<module>`

---

<a id="e-stk-item-424"></a>

### E-STK-ITEM-424 · Stock Settings fields: allow_to_edit_stock_uom_qty_for_purchase, allow_to_edit_stock_uom_qty_for_stock_entry, auto_reserve_stock_for_sales_order_on_purchase and related

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

Stock Settings field definitions. The check box field `allow_to_edit_stock_uom_qty_for_purchase` is defined. It is not mandatory. Its default is `0`. The check box field `allow_to_edit_stock_uom_qty_for_stock_entry` is defined. It is not mandatory. Its default is `0`. The check box field `auto_reserve_stock_for_sales_order_on_purchase` is defined. It is not mandatory. Its default is `0`. It is shown only when `enable_stock_reservation`. The check box field `use_serial_batch_fields` is defined. It is not mandatory. Its default is `1`. The check box field `do_not_update_serial_batch_on_creation_of_auto_bundle` is defined. It is not mandatory. Its default is `1`. It is shown only when the field `enable_serial_and_batch_no_for_item` has a value.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L389–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L389-L425) `<module>`

---

<a id="e-stk-item-425"></a>

### E-STK-ITEM-425 · Stock Settings fields: allow_internal_transfer_at_arms_length_price, do_not_use_batchwise_valuation, over_picking_allowance and related

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

Stock Settings field definitions. The check box field `allow_internal_transfer_at_arms_length_price` is defined. It is not mandatory. Its default is `0`. The check box field `do_not_use_batchwise_valuation` is defined. It is not mandatory. Its default is `0`. The percentage field `over_picking_allowance` is defined. It is not mandatory. Negative values are not accepted. The check box field `allow_existing_serial_no` is defined. It is not mandatory. Its default is `1`. The check box field `auto_reserve_stock` is defined. It is not mandatory. Its default is `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L426–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L426-L459) `<module>`

---

<a id="e-stk-item-426"></a>

### E-STK-ITEM-426 · Stock Settings fields: set_serial_and_batch_bundle_naming_based_on_naming_series, section_break_gnhq, allow_uom_with_conversion_rate_defined_in_item and related

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

Stock Settings field definitions. The check box field `set_serial_and_batch_bundle_naming_based_on_naming_series` is defined. It is not mandatory. Its default is `0`. It is shown only when the field `enable_serial_and_batch_no_for_item` has a value. The section heading field `section_break_gnhq` is defined. It is shown only when the field `enable_serial_and_batch_no_for_item` has a value. The check box field `allow_uom_with_conversion_rate_defined_in_item` is defined. It is not mandatory. Its default is `0`. The check box field `allow_to_make_quality_inspection_after_purchase_or_delivery` is defined. It is not mandatory. Its default is `0`. The select field `update_price_list_based_on` offers `Rate`, `Price List Rate`. It is mandatory only when `auto_insert_price_list_rate_if_missing`. Its default is `Rate`. It is shown only when `auto_insert_price_list_rate_if_missing`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L460–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L460-L479) `<module>`; [stock_settings.json L485–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L485-L499) `<module>`

---

<a id="e-stk-item-427"></a>

### E-STK-ITEM-427 · Stock Settings fields: validate_material_transfer_warehouses, allow_negative_stock_for_batch, enable_serial_and_batch_no_for_item and related

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

Stock Settings field definitions. The check box field `validate_material_transfer_warehouses` is defined. It is not mandatory. Its default is `0`. The check box field `allow_negative_stock_for_batch` is defined. It is not mandatory. Its default is `0`. The check box field `enable_serial_and_batch_no_for_item` is defined. It is not mandatory. Its default is `0`. The small text field `naming_series_details` is defined. It is not mandatory. It is virtual and not stored. It is read-only on forms. It is hidden on forms. The button field `configure` is defined. It is hidden on forms. The small text field `naming_series_preview` is defined. It is not mandatory. It is virtual and not stored. It is read-only on forms. It is hidden on forms. The button field `configure_series` is defined. It is hidden on forms.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L500–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L500-L519) `<module>`; [stock_settings.json L530–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L530-L537) `<module>`; [stock_settings.json L547–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L547-L552) `<module>`; [stock_settings.json L563–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L563-L576) `<module>`

---

<a id="e-stk-item-428"></a>

### E-STK-ITEM-428 · Stock Settings fields: auto_map_raw_materials_to_finished_goods

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

Stock Settings field definitions. The check box field `auto_map_raw_materials_to_finished_goods` is defined. It is not mandatory. Its default is `0`. It is shown only when the field `enable_serial_and_batch_no_for_item` has a value.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L585–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L585-L593) `<module>`

---

<a id="e-stk-item-429"></a>

### E-STK-ITEM-429 · UOM Category identity

`naming` · trigger `validate` · applies to UOM Category · confidence high

UOM Category is a standalone record. It has no submit step. The definition names each record after the value of `category_name`. Users may rename a record. New records can be created from a short quick-entry form. Record names are marked as translatable. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [uom_category.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.py#L8-L8) `<module>`; [uom_category.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.json#L4-L4) `<module>`; [uom_category.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.json#L3-L3) `<module>`; [uom_category.json L80–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.json#L80-L80) `<module>`; [uom_category.json L85–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.json#L85-L85) `<module>`; [uom_category.json L82–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.json#L82-L82) `<module>`; [uom_category.json L83–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.json#L83-L83) `<module>`

---

<a id="e-stk-item-430"></a>

### E-STK-ITEM-430 · UOM Category role grants

`permission` · trigger `called-by:has_permission` · applies to UOM Category · confidence high

UOM Category permissions. At permission level 0, Item Manager is granted: read, write, create, delete, report, export, share, print, email. At permission level 0, Stock Manager, Stock User, Sales User, Sales Manager are each granted: read, report, export, share, print, email. No other role is listed, and no operation beyond those named is granted to a listed role.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [uom_category.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.py#L8-L8) `<module>`; [uom_category.json L30–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.json#L30-L79) `<module>`

---

<a id="e-stk-item-431"></a>

### E-STK-ITEM-431 · UOM Category fields: category_name

`data-model` · trigger `validate` · applies to UOM Category · confidence high

UOM Category field definitions. The data field `category_name` is defined. It is always mandatory. Its value must be unique across records.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [uom_category.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.py#L8-L8) `<module>`; [uom_category.json L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.json#L14-L21) `<module>`

---

<a id="e-stk-item-432"></a>

### E-STK-ITEM-432 · UOM Conversion Detail identity

`naming` · trigger `validate` · applies to UOM Conversion Detail · confidence high

UOM Conversion Detail is a child table: its rows exist only inside a parent record. It has no submit step. The definition gives each record a random `hash` name. Renaming is not enabled. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [uom_conversion_detail.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_conversion_detail/uom_conversion_detail.py#L8-L8) `<module>`; [uom_conversion_detail.json L40–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_conversion_detail/uom_conversion_detail.json#L40-L40) `<module>`; [uom_conversion_detail.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_conversion_detail/uom_conversion_detail.json#L3-L3) `<module>`; [uom_conversion_detail.json L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_conversion_detail/uom_conversion_detail.json#L49-L49) `<module>`; [uom_conversion_detail.json L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_conversion_detail/uom_conversion_detail.json#L50-L50) `<module>`

---

<a id="e-stk-item-433"></a>

### E-STK-ITEM-433 · UOM Conversion Detail fields: uom, conversion_factor

`data-model` · trigger `validate` · applies to UOM Conversion Detail · confidence high

UOM Conversion Detail field definitions. The link field `uom` links to UOM. It is always mandatory. The float field `conversion_factor` is defined. It is not mandatory. Negative values are not accepted. It is kept with a precision of 9 decimal places.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [uom_conversion_detail.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_conversion_detail/uom_conversion_detail.py#L8-L8) `<module>`; [uom_conversion_detail.json L14–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_conversion_detail/uom_conversion_detail.json#L14-L33) `<module>`

---

<a id="e-stk-item-434"></a>

### E-STK-ITEM-434 · Variant Field identity

`data-model` · trigger `validate` · applies to Variant Field · confidence high

Variant Field is a child table: its rows exist only inside a parent record. It has no submit step. The definition sets no naming rule, so naming is left to the controller or the framework default. Renaming is not enabled. Changes to records are tracked in a version history. New records can be created from a short quick-entry form. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [variant_field.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/variant_field/variant_field.py#L8-L8) `<module>`; [variant_field.json L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/variant_field/variant_field.json#L19-L19) `<module>`; [variant_field.json L31–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/variant_field/variant_field.json#L31-L31) `<module>`; [variant_field.json L27–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/variant_field/variant_field.json#L27-L27) `<module>`; [variant_field.json L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/variant_field/variant_field.json#L28-L28) `<module>`; [variant_field.json L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/variant_field/variant_field.json#L29-L29) `<module>`

---

<a id="e-stk-item-435"></a>

### E-STK-ITEM-435 · Variant Field fields: field_name

`data-model` · trigger `validate` · applies to Variant Field · confidence high

Variant Field field definitions. The autocomplete field `field_name` is defined. It is always mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [variant_field.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/variant_field/variant_field.py#L8-L8) `<module>`; [variant_field.json L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/variant_field/variant_field.json#L11-L17) `<module>`

---

<a id="e-stk-item-436"></a>

### E-STK-ITEM-436 · Warehouse identity

`data-model` · trigger `validate` · applies to Warehouse · confidence high

Warehouse is a tree of records. Each node points to its parent through `parent_warehouse`. It has no submit step. The definition sets no naming rule, so naming is left to the controller or the framework default. The controller also defines its own `autoname` method, which takes part in naming; see [E-STK-ITEM-186](/kb/rules/e-stk-item-2/#e-stk-item-186). Renaming is not enabled. Changes to records are tracked in a version history. Records can be bulk imported. The record name appears in global search. The default list view is the `Tree` view. Lists sort by `creation` in `DESC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L20-L20) `<module>`; [warehouse.json L292–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L292-L292) `<module>`; [warehouse.json L298–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L298-L298) `<module>`; [warehouse.py L54–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L54-L54) `Warehouse.autoname`; [warehouse.json L387–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L387-L387) `<module>`; [warehouse.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L3-L3) `<module>`; [warehouse.json L383–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L383-L383) `<module>`; [warehouse.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L5-L5) `<module>`; [warehouse.json L384–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L384-L384) `<module>`; [warehouse.json L385–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L385-L385) `<module>`

---

<a id="e-stk-item-437"></a>

### E-STK-ITEM-437 · Warehouse role grants

`permission` · trigger `called-by:has_permission` · applies to Warehouse · confidence high

Warehouse permissions. At permission level 0, Item Manager is granted: read, write, create, delete, report, export, import, share, print, email. At permission level 0, Stock User, Stock Manager, Sales User, Purchase User, Accounts User are each granted: read, report, print, email. At permission level 0, Manufacturing User is granted: read. At permission level 0, Delivery Manager, Delivery User, HR Manager, Maintenance Manager, Maintenance User, Quality Manager, Website Manager are each granted: select. No other role is listed, and no operation beyond those named is granted to a listed role.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L20-L20) `<module>`; [warehouse.json L300–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L300-L381) `<module>`

---

<a id="e-stk-item-438"></a>

### E-STK-ITEM-438 · Warehouse fields: warehouse_name, is_group, company and related

`data-model` · trigger `validate` · applies to Warehouse · confidence high

Warehouse field definitions. The data field `warehouse_name` is defined. It is always mandatory. The check box field `is_group` is defined. It is not mandatory. Its default is `0`. The link field `company` links to Company. It is always mandatory. It becomes read-only when the record has already been saved (not `__islocal`). The form pre-fills the value the user chose last time. The check box field `disabled` is defined. It is not mandatory. Its default is `0`. It is hidden on forms. The link field `account` links to Account. It is not mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L20-L20) `<module>`; [warehouse.json L55–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L55-L92) `<module>`; [warehouse.json L97–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L97-L104) `<module>`

---

<a id="e-stk-item-439"></a>

### E-STK-ITEM-439 · Warehouse fields: address_and_contact, email_id, phone_no and related

`data-model` · trigger `validate` · applies to Warehouse · confidence high

Warehouse field definitions. The section heading field `address_and_contact` is defined. It is shown only when the record has already been saved (not `__islocal`). The data field `email_id` is defined. It is not mandatory. It is hidden on forms. The data field `phone_no` is formatted as `Phone`. It is not mandatory. The data field `mobile_no` is formatted as `Phone`. It is not mandatory. The data field `address_line_1` is defined. It is not mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L20-L20) `<module>`; [warehouse.json L105–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L105-L110) `<module>`; [warehouse.json L131–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L131-L154) `<module>`; [warehouse.json L160–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L160-L166) `<module>`

---

<a id="e-stk-item-440"></a>

### E-STK-ITEM-440 · Warehouse fields: address_line_2, city, state and related

`data-model` · trigger `validate` · applies to Warehouse · confidence high

Warehouse field definitions. The data field `address_line_2` is defined. It is not mandatory. The data field `city` is defined. It is not mandatory. The data field `state` is defined. It is not mandatory. The data field `pin` is defined. It is not mandatory. The link field `parent_warehouse` links to Warehouse. It is not mandatory. User-permission restrictions on the linked records are not applied to this field.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L20-L20) `<module>`; [warehouse.json L167–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L167-L194) `<module>`; [warehouse.json L201–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L201-L210) `<module>`

---

<a id="e-stk-item-441"></a>

### E-STK-ITEM-441 · Warehouse fields: lft, rgt, old_parent and related

`data-model` · trigger `validate` · applies to Warehouse · confidence high

Warehouse field definitions. The integer field `lft` is defined. It is not mandatory. It is read-only on forms. It is hidden on forms. The integer field `rgt` is defined. It is not mandatory. It is read-only on forms. It is hidden on forms. The link field `old_parent` links to Warehouse. It is not mandatory. It is read-only on forms. It is hidden on forms. User-permission restrictions on the linked records are not applied to this field. The link field `warehouse_type` links to Warehouse Type. It is not mandatory. It is shown only when (not `is_group`). The link field `default_in_transit_warehouse` links to Warehouse. It is not mandatory. It is shown only when `warehouse_type` differs from 'Transit'. User-permission restrictions on the linked records are not applied to this field.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L20-L20) `<module>`; [warehouse.json L211–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L211-L241) `<module>`; [warehouse.json L246–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L246-L253) `<module>`

---

<a id="e-stk-item-442"></a>

### E-STK-ITEM-442 · Warehouse fields: is_rejected_warehouse, customer

`data-model` · trigger `validate` · applies to Warehouse · confidence high

Warehouse field definitions. The check box field `is_rejected_warehouse` is defined. It is not mandatory. Its default is `0`. The link field `customer` links to Customer. It is not mandatory. It is shown only when not `disabled`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L20-L20) `<module>`; [warehouse.json L264–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L264-L279) `<module>`

---

<a id="e-stk-item-443"></a>

### E-STK-ITEM-443 · Warehouse Type identity

`naming` · trigger `validate` · applies to Warehouse Type · confidence high

Warehouse Type is a standalone record. It has no submit step. The user types the record name (`Prompt` naming). Renaming is not enabled. Changes to records are tracked in a version history. New records can be created from a short quick-entry form. Lists sort by `creation` in `ASC` order by default.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse_type.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse_type/warehouse_type.py#L10-L10) `<module>`; [warehouse_type.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse_type/warehouse_type.json#L3-L3) `<module>`; [warehouse_type.json L112–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse_type/warehouse_type.json#L112-L112) `<module>`; [warehouse_type.json L108–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse_type/warehouse_type.json#L108-L108) `<module>`; [warehouse_type.json L109–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse_type/warehouse_type.json#L109-L109) `<module>`; [warehouse_type.json L110–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse_type/warehouse_type.json#L110-L110) `<module>`

---

<a id="e-stk-item-444"></a>

### E-STK-ITEM-444 · Warehouse Type role grants

`permission` · trigger `called-by:has_permission` · applies to Warehouse Type · confidence high

Warehouse Type permissions. At permission level 0, System Manager, Item Manager, Stock Manager are each granted: read, write, create, delete, report, export, share, print, email. At permission level 0, Sales User, Stock User, Purchase User, Accounts User, Manufacturing User are each granted: read, report, export, share, print, email. No other role is listed, and no operation beyond those named is granted to a listed role.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse_type.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse_type/warehouse_type.py#L10-L10) `<module>`; [warehouse_type.json L25–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse_type/warehouse_type.json#L25-L107) `<module>`

---

<a id="e-stk-item-445"></a>

### E-STK-ITEM-445 · Warehouse Type fields: description

`data-model` · trigger `validate` · applies to Warehouse Type · confidence high

Warehouse Type field definitions. The small text field `description` is defined. It is not mandatory.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse_type.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse_type/warehouse_type.py#L10-L10) `<module>`; [warehouse_type.json L12–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse_type/warehouse_type.json#L12-L16) `<module>`

---

<a id="e-stk-item-446"></a>

### E-STK-ITEM-446 · Numeric coercion

`calculation` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

For floating conversion remove commas from text, parse as floating point and return zero on null or conversion failure. Round only when precision is specified. For integer coercion try direct integer conversion then truncate a floating conversion and use the supplied default or zero on failure. Choose explicit method then System Settings `rounding_method` then legacy banker's rounding. Reject unrecognized rounding methods even inside numeric conversion.

**Conditions**

- For floating conversion remove commas from text, parse as floating point and return zero on null or conversion failure.
- Round only when precision is specified.
- For integer coercion try direct integer conversion then truncate a floating conversion and use the supplied default or zero on failure.
- Choose explicit method then System Settings `rounding_method` then legacy banker's rounding.
- Reject unrecognized rounding methods even inside numeric conversion.

**Steps**

1. For floating conversion remove commas from text, parse as floating point and return zero on null or conversion failure.
2. Round only when precision is specified.
3. For integer coercion try direct integer conversion then truncate a floating conversion and use the supplied default or zero on failure.
4. Choose explicit method then System Settings `rounding_method` then legacy banker's rounding.
5. Reject unrecognized rounding methods even inside numeric conversion.

**Settings**

- Choose explicit method then System Settings `rounding_method` then legacy banker's rounding.

**Refused when**

- Reject unrecognized rounding methods even inside numeric conversion.

**Edge cases**

- For floating conversion remove commas from text, parse as floating point and return zero on null or conversion failure.
- For integer coercion try direct integer conversion then truncate a floating conversion and use the supplied default or zero on failure.

**Formula**

Rounded value = selected rounding procedure applied with integer precision.

**Evidence** [get_item_details.py L761–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L761-L764) `get_basic_details`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

---

<a id="e-stk-item-447"></a>

### E-STK-ITEM-447 · Banker rounding variants

`calculation` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

For legacy rounding scale by ten to the precision and round to eight decimal places. At exact half use nearest even integer for zero precision and floor plus one otherwise. Round other values to nearest integer then undo scaling. For modern rounding scale magnitude and round to 12 places, returning zero for zero scaled value. Treat a distance from half strictly below epsilon as a tie when epsilon is below half. Round ties to even, otherwise use ordinary nearest-even rounding, undo scaling and restore sign.

**Conditions**

- For legacy rounding scale by ten to the precision and round to eight decimal places.
- At exact half use nearest even integer for zero precision and floor plus one otherwise.
- For modern rounding scale magnitude and round to 12 places, returning zero for zero scaled value.
- Treat a distance from half strictly below epsilon as a tie when epsilon is below half.
- Round ties to even, otherwise use ordinary nearest-even rounding, undo scaling and restore sign.

**Steps**

1. For legacy rounding scale by ten to the precision and round to eight decimal places.
2. At exact half use nearest even integer for zero precision and floor plus one otherwise.
3. Round other values to nearest integer then undo scaling.
4. For modern rounding scale magnitude and round to 12 places, returning zero for zero scaled value.
5. Treat a distance from half strictly below epsilon as a tie when epsilon is below half.
6. Round ties to even, otherwise use ordinary nearest-even rounding, undo scaling and restore sign.

**Edge cases**

- At exact half use nearest even integer for zero precision and floor plus one otherwise.
- For modern rounding scale magnitude and round to 12 places, returning zero for zero scaled value.
- Round ties to even, otherwise use ordinary nearest-even rounding, undo scaling and restore sign.

**Formula**

Epsilon = two raised to (binary logarithm of scaled magnitude − 52).

**Evidence** [get_item_details.py L761–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L761-L764) `get_basic_details`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

---

<a id="e-stk-item-448"></a>

### E-STK-ITEM-448 · Commercial rounding

`calculation` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

Return zero unchanged. Calculate floating spacing at the absolute input. For a finite input with spacing at least a quarter rounding step, quantize the exact decimal representation of the float using half away from zero and convert back to float. Otherwise shift by one spacing away from zero then apply nearest-even rounding at target precision.

**Conditions**

- For a finite input with spacing at least a quarter rounding step, quantize the exact decimal representation of the float using half away from zero and convert back to float.
- Otherwise shift by one spacing away from zero then apply nearest-even rounding at target precision.

**Steps**

1. Return zero unchanged.
2. Calculate floating spacing at the absolute input.
3. For a finite input with spacing at least a quarter rounding step, quantize the exact decimal representation of the float using half away from zero and convert back to float.
4. Otherwise shift by one spacing away from zero then apply nearest-even rounding at target precision.

**Edge cases**

- Return zero unchanged.
- For a finite input with spacing at least a quarter rounding step, quantize the exact decimal representation of the float using half away from zero and convert back to float.
- Otherwise shift by one spacing away from zero then apply nearest-even rounding at target precision.

**Formula**

Step = ten raised to negative precision.

**Evidence** [get_item_details.py L761–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L761-L764) `get_basic_details`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`

---

<a id="e-stk-item-449"></a>

### E-STK-ITEM-449 · A pricing context must name an allowed transaction type and permitted parties

`permission` · trigger `api:erpnext.stock.get_item_details.get_item_details` · applies to all transactions · confidence high

The context validation refuses any `doctype` other than Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Material Request, BOM, Request for Quotation or Opportunity. The caller needs permission on that type: on the specific record when `name` is text naming an existing one, otherwise on the type. It clears any supplied `transaction_type`, then requires `select` permission on the named customer and supplier when those records exist.

**Conditions**

- Party permission is checked only for a filled party that exists.

**Refused when**

- A transaction type outside the list is refused as invalid with a permission error.
- A caller without permission on the transaction is refused.
- A caller without select permission on the named customer or supplier is refused.

**Evidence** [get_item_details.py L95–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L95-L95) `get_item_details`; [pricing_rule.py L17–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L17-L36) `<module>`; [pricing_rule.py L921–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L921-L937) `validate_pricing_context`; [pricing_rule.py L940–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L940-L944) `validate_pricing_parties`

---

<a id="e-stk-item-450"></a>

### E-STK-ITEM-450 · A pricing context may only name price lists that fit the side of the transaction

`permission` · trigger `api:erpnext.stock.get_item_details.get_item_details` · applies to all transactions · confidence high

For every distinct non-empty value among `price_list`, `selling_price_list` and `buying_price_list` in the context, the transaction type must have a price list side (selling if its form has `selling_price_list`, otherwise buying if it has `buying_price_list`) and the list must fit that side. A list fits when its side flag is set, when it is the list of the submitted document being returned, or when the customer (selling) or supplier (buying) is internal.

**Conditions**

- BOM contexts are not checked.
- The return exception needs `is_return`, a text `return_against`, a transaction type with that field, a submitted source with the same price list and party on this side, and read permission on the source.

**Refused when**

- The lookup is refused with a permission error saying the price list cannot be used in that transaction type, both when the type has no side and when the list does not fit it.

**Evidence** [pricing_rule.py L947–963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L947-L963) `validate_pricing_price_lists`; [pricing_rule.py L966–979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L966-L979) `fits_price_list_side`; [pricing_rule.py L982–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L982-L1003) `is_return_against_price_list`; [get_item_details.py L95–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L95-L96) `get_item_details`

---

<a id="e-stk-item-451"></a>

### E-STK-ITEM-451 · The transaction type is derived from the transaction kind, then from the party

`defaulting` · trigger `called-by:_preprocess_ctx` · applies to all transactions · confidence high

A `transaction_type` already equal to buying or selling is kept. Otherwise Opportunity, Quotation, Sales Order, Delivery Note and Sales Invoice are selling, and Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice are buying. Any other type is selling when a customer is given and buying otherwise.

**Edge cases**

- POS Invoice is not in the selling list, so without a customer it is treated as buying.

**Evidence** [get_item_details.py L84–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L84-L84) `_preprocess_ctx`; [pricing_rule.py L1006–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L1006-L1022) `set_transaction_type`

---

<a id="e-stk-item-452"></a>

### E-STK-ITEM-452 · Group and brand overlays

`defaulting` · trigger `called-by:get_basic_details` · applies to all transactions · confidence high

From the cached item load the immediate group and any assigned brand. For each return the first default row matching company with private properties and name removed. Without a match or brand use an empty mapping.

**Conditions**

- For each return the first default row matching company with private properties and name removed.
- Without a match or brand use an empty mapping.

**Steps**

1. From the cached item load the immediate group and any assigned brand.
2. For each return the first default row matching company with private properties and name removed.
3. Without a match or brand use an empty mapping.

**Edge cases**

- Without a match or brand use an empty mapping.

**Evidence** [get_item_details.py L629–639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L629-L639) `get_basic_details`; [brand.py L34–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.py#L34-L45) `get_brand_defaults`; [item_group.py L90–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L90-L100) `get_item_group_defaults`

---

<a id="e-stk-item-453"></a>

### E-STK-ITEM-453 · Outward serial selection takes serials reserved for the voucher first

`state` · trigger `called-by:set_serial_nos_for_outward` · applies to all transactions · confidence high

Serials reserved by submitted, not closed, partly undelivered Stock Reservation Entries for the item and warehouse are matched to the voucher: a Delivery Note or Sales Invoice with an order row uses that row; other types derive references from the saved voucher. Matching serials that are still in the warehouse and allowed batches are picked first, and any shortfall is filled from stock that excludes every reserved serial. When the voucher has no reservation of its own, serials reserved for others are excluded.

**Conditions**

- Reserved serials are picked first only because the lookup sets `pick_reserved_items`.

**Steps**

1. Read reserved serials in bundle entry order.
2. Pick the voucher reservations that are in stock, not ignored and in the requested batches.
3. If the integer quantity is met, return them; otherwise call the selection again for the remainder with reservation picking off.
4. In the general selection, exclude reservations of other vouchers, serials on POS invoices not yet consolidated, and ignored serials.

**Edge cases**

- When a batch restriction is given, expired batches are removed (a batch is usable through its expiry date, measured today without a posting date); if none remain, nothing is picked.
- Without a batch restriction this path applies no expiry filter.
- The preferred reserved serials are not checked against POS invoices.

**Evidence** [serial_and_batch_bundle.py L3140–3208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3140-L3208) `get_available_serial_nos`; [serial_and_batch_bundle.py L3629–3663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3629-L3663) `get_reserved_serial_nos_for_sre`; [serial_and_batch_bundle.py L3592–3610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3592-L3610) `get_reserved_serial_nos_for_voucher`; [serial_and_batch_bundle.py L3442–3504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3442-L3504) `get_reserved_voucher_details`; [get_item_details.py L393–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L393-L403) `set_serial_nos_for_outward`

---

<a id="e-stk-item-454"></a>

### E-STK-ITEM-454 · Order and locking of the serial numbers picked

`integration` · trigger `called-by:set_serial_nos_for_outward` · applies to all transactions · confidence high

The serial rows are read with a row lock, at most the integer requested quantity (10000000 when it is zero). By default they are ordered by creation then name, ascending; with LIFO both are descending. With Expiry they are ordered by batch expiry date, else the warranty maintenance expiry date `amc_expiry_date`, else 9999-12-31, then by creation and name.

**Settings**

- Stock Settings `pick_serial_and_batch_based_on` chooses the order.

**Edge cases**

- A fractional quantity is truncated, and a truncated value of zero removes the practical limit.

**Porting notes**

- The locks are held until the surrounding transaction ends.

**Evidence** [serial_and_batch_bundle.py L3298–3347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3298-L3347) `get_serial_nos_based_on_filters`; [serial_and_batch_bundle.py L3145–3149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3145-L3149) `get_available_serial_nos`; [get_item_details.py L344–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L344-L344) `update_stock`

---

<a id="e-stk-item-455"></a>

### E-STK-ITEM-455 · Which batch balances are considered when choosing a batch

`calculation` · trigger `called-by:get_batch_no_covering_qty` · applies to all transactions · confidence high

The available balance per batch is built from uncancelled ledger movements of bundle entries and of the older `batch_no` column, for enabled and unexpired batches of the item in the context warehouse. POS invoice and reservation quantities are subtracted only from batches already present, rounded at the ledger `actual_qty` precision. Only positive balances are kept, and balances of the same batch across warehouses are added together.

**Conditions**

- No posting date is passed, so there is no time cut-off and expiry is measured from today.
- For a Delivery Note or Sales Invoice linked to a Sales Order with reserved batches, only those batches and warehouses are considered.

**Steps**

1. Read bundle and legacy ledger balances grouped by batch and warehouse.
2. Merge the two, appending batches seen only in the legacy data at the end.
3. Subtract POS invoice and Stock Reservation Entry quantities.
4. With Expiry picking, sort by expiry date with no date treated as 9999-12-31; with LIFO the bundle query orders by batch creation descending, otherwise ascending.
5. Keep positive balances and sum them per batch in that order.

**Edge cases**

- Disabled batches are excluded from the bundle ledger query; the legacy query shown does not filter on it.

**Formula**

balance = round(balance + signed adjustment, ledger quantity precision)

**Evidence** [serial_and_batch_bundle.py L3847–3913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3847-L3913) `get_auto_batch_nos`; [serial_and_batch_bundle.py L4038–4106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4038-L4106) `get_available_batches`; [serial_and_batch_bundle.py L4388–4421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4388-L4421) `get_stock_ledgers_batches`; [serial_and_batch_bundle.py L4021–4035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4021-L4035) `update_available_batches`; [serial_and_batch_bundle.py L3944–3960](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3944-L3960) `get_batches_to_be_considered`; [batch.py L519–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L519-L541) `get_available_batches`; [get_item_details.py L419–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L419-L430) `get_batch_no_covering_qty`

---

<a id="e-stk-item-456"></a>

### E-STK-ITEM-456 · Generated variant identifiers

`naming` · trigger `autoname` · applies to Item · confidence high

Preserve an existing code. In attribute order look up attribute and matching text value by left join, allowing numeric attributes without value matches. Skip missing matches. Use numeric value text or first discrete abbreviation, honoring supplied abbreviation overrides for historical reconstruction. If any exist append hyphen-separated tokens with a leading hyphen to template code and display name separately.

**Conditions**

- In attribute order look up attribute and matching text value by left join, allowing numeric attributes without value matches.
- Skip missing matches.
- Use numeric value text or first discrete abbreviation, honoring supplied abbreviation overrides for historical reconstruction.
- If any exist append hyphen-separated tokens with a leading hyphen to template code and display name separately.

**Steps**

1. Preserve an existing code.
2. In attribute order look up attribute and matching text value by left join, allowing numeric attributes without value matches.
3. Skip missing matches.
4. Use numeric value text or first discrete abbreviation, honoring supplied abbreviation overrides for historical reconstruction.
5. If any exist append hyphen-separated tokens with a leading hyphen to template code and display name separately.

**Edge cases**

- Skip missing matches.

**Evidence** [item.py L173–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L173-L186) `Item.autoname`; [item_variant.py L572–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L572-L579) `make_variant_item_code`; [item_variant.py L582–584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L582-L584) `get_variant_code`; [item_variant.py L587–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L587-L602) `get_variant_abbreviations`; [item_variant.py L605–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L605-L621) `get_attribute_abbreviation`

**Tests cited** `TestItem.test_rename_attribute_abbr_updates_variant_item_code`, `TestItem.test_rename_attribute_abbr_updates_variant_item_name_from_template_name`

---

<a id="e-stk-item-457"></a>

### E-STK-ITEM-457 · Which template fields are copied to a variant

`automation` · trigger `on_update of a template (update_variants); also variant creation` · applies to Item · confidence high

A template field is copied when it is mandatory or listed in Variant Field (`variant_based_on` always counts as listed) and is not excluded. Always excluded: `naming_series`, `item_code`, `item_name`, `published_in_website`, `opening_stock`, `variant_of`, `valuation_rate`; on the Manufacturer basis also `manufacturer` and `manufacturer_part_no`; for an already saved variant with Item Variant Settings `allow_different_uom` on also `stock_uom`, `uoms`, `sales_uom` and `purchase_uom`. A field equal on both is skipped; a scalar is overwritten; a table is emptied and refilled with copies of the template rows without their names. `variant_of` is then set to the template.

**Settings**

- Item Variant Settings `allow_different_uom` keeps a saved variant's own units.
- Variant Field records choose the optional fields.

**Edge cases**

- A copied table replaces the variant's own rows entirely, and an empty template value overwrites a filled variant value.

**Evidence** [item.py L1919–1926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1919-L1926) `update_variants`; [item_variant.py L503–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L503-L515) `copy_attributes_to_variant`; [item_variant.py L518–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L518-L536) `get_fields_excluded_from_variant_copy`; [item_variant.py L539–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L539-L552) `copy_field_to_variant`

**Tests cited** `TestItem.test_copy_fields_from_template_to_variants`, `TestItemVariantSettings.test_template_save_keeps_variant_uom_when_different_uom_allowed`, `TestItemVariantSettings.test_template_save_keeps_variant_default_uoms_when_different_uom_allowed`

---

<a id="e-stk-item-458"></a>

### E-STK-ITEM-458 · Variant description built from template and attributes

`defaulting` · trigger `on_update of a template (update_variants); also variant creation` · applies to Item · confidence high

If `description` is not among the copied fields, a variant keeps its description, an empty one becoming empty text. If it is copied and the basis is Item Attribute and the variant has attribute rows, the description becomes the template description (or empty text) followed by one HTML division per attribute with its name and value, unless that whole text is already contained in the variant's current description.

**Edge cases**

- On the Manufacturer basis no attribute lines are added.
- When description is copied, the field copy first replaces the variant's own text with the template's.

**Evidence** [item.py L1919–1926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1919-L1926) `update_variants`; [item_variant.py L555–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L555-L569) `set_variant_description`

---

<a id="e-stk-item-459"></a>

### E-STK-ITEM-459 · Finding an existing variant with the same attributes

`validation` · trigger `validate (Item.validate_variant_attributes through get_variant); also variant creation` · applies to Item · confidence high

The lookup requires read permission on the template and at least one attribute. For each attribute it collects the variants of the template having a row with that attribute and value, intersects the sets and removes the current item. The first candidate whose number of attribute rows equals the number of supplied attributes, and whose rows match every translated attribute name and text value, is returned; otherwise none.

**Refused when**

- Refused when the user may not read the template.
- Refused when no attribute is supplied (the image option does not count as one).

**Evidence** [item.py L1219–1233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1219-L1233) `Item.validate_variant_attributes`; [item_variant.py L30–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L30-L60) `get_variant`; [item_variant.py L342–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L342-L361) `find_variant`; [product.py L118–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L118-L174) `get_item_codes_by_attributes`

**Tests cited** `TestItem.test_edited_variant_is_checked_for_duplicates_and_range`

---

<a id="e-stk-item-460"></a>

### E-STK-ITEM-460 · Numeric attribute values must fit the range and increment

`validation` · trigger `validate (validate_item_variant_attributes)` · applies to Item · confidence high

For attributes the template marks numeric, a non-empty value must parse as a number after removing commas, lie within the inclusive `from_range` to `to_range`, and be a whole number of increments above `from_range`. The remainder is rounded to the larger of the lengths, for the value and the increment, of the text after the last decimal point with trailing zeros removed (the whole text when there is no point); a rounded remainder of 0 or of the increment passes.

**Conditions**

- Empty or zero values passed as non-text are skipped.

**Refused when**

- Refused when the value is not a number.
- Refused when the increment is 0.
- Refused when the value is outside the range or off the increment; range and step are given.

**Porting notes**

- Numeric settings are cached per template and attribute names are matched in lower case.

**Formula**

remainder = round((value - from_range) mod increment, precision)

**Evidence** [item.py L1239–1243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1239-L1243) `Item.validate_variant_attributes`; [item_variant.py L118–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L118-L137) `validate_item_variant_attributes`; [item_variant.py L140–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L140-L174) `validate_is_incremental`; [item_variant.py L320–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L320-L339) `get_attribute_values`

**Tests cited** `TestItem.test_numeric_range_is_read_per_template`, `TestItem.test_numeric_attribute_refuses_text`, `TestItem.test_edited_variant_is_checked_for_duplicates_and_range`

---

<a id="e-stk-item-461"></a>

### E-STK-ITEM-461 · Discrete attribute values on a variant

`validation` · trigger `validate (validate_item_variant_attributes); Item Attribute update (validate_exising_items)` · applies to Item, Item Attribute · confidence high

A non-empty value of a non-numeric attribute must be exactly one of the values defined for that attribute (attribute name matched in lower case). When Item Variant Settings `allow_rename_attribute_value` is on, any value is accepted by this check. New or changed rows are still subject to the existence check of [E-STK-ITEM-073](/kb/rules/e-stk-item-1/#e-stk-item-073). When the attribute master is edited instead, removing a value that a variant still uses is refused even if renaming is allowed; the setting then only changes the message.

**Settings**

- Item Variant Settings `allow_rename_attribute_value`.

**Refused when**

- Refused when the value is not defined for the attribute and renaming is not allowed.
- Refused when editing the attribute removes a value still assigned to a variant; when renaming is off the message also suggests enabling it.

**Evidence** [item.py L1239–1243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1239-L1243) `Item.validate_variant_attributes`; [item_variant.py L289–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L289-L303) `validate_item_attribute_value`; [item_variant.py L320–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L320-L339) `get_attribute_values`; [item_variant.py L118–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L118-L137) `validate_item_variant_attributes`; [item_variant.py L304–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L304-L317) `validate_item_attribute_value`; [item_attribute.py L80–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L80-L91) `ItemAttribute.validate_exising_items`

**Tests cited** `TestItemAttribute.test_used_value_cannot_be_removed_when_rename_allowed`

---

<a id="e-stk-item-462"></a>

### E-STK-ITEM-462 · Simultaneous value renames

`state` · trigger `on_update` · applies to Item Attribute · confidence high

For nonnumeric attributes with previous state match rows by child name and map changed old values to new values. Update matching attribute rows on items with nonempty template in a single conditional write so swaps preserve both directions. Reset the cached attribute values only for nonempty changes.

**Conditions**

- For nonnumeric attributes with previous state match rows by child name and map changed old values to new values.
- Reset the cached attribute values only for nonempty changes.
- Update matching attribute rows on items with nonempty template in a single conditional write so swaps preserve both directions.

**Steps**

1. For nonnumeric attributes with previous state match rows by child name and map changed old values to new values.
2. Update matching attribute rows on items with nonempty template in a single conditional write so swaps preserve both directions.
3. Reset the cached attribute values only for nonempty changes.

**Evidence** [item_attribute.py L49–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L49-L53) `ItemAttribute.on_update`; [item_variant.py L177–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L177-L193) `get_attribute_value_renames`; [item_variant.py L196–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L196-L221) `update_variant_attribute_values`

**Tests cited** `TestItem.test_rename_attribute_value_updates_variants`, `TestItem.test_swapped_attribute_value_renames_update_variants`

---

<a id="e-stk-item-463"></a>

### E-STK-ITEM-463 · Abbreviation renames

`state` · trigger `on_update` · applies to Item Attribute · confidence high

For a non-numeric attribute, abbreviation changes are found by comparing rows with the previous save by row name, keyed by the current value. Every item having one of those values is loaded; a variant whose code still matches the former generated code gets a newly generated code and is renamed when that code is non-empty and different. After a rename the item name is also overwritten if the generated name differs, even if it had been customised. Generated codes and names are the template code or name followed by the hyphen-joined abbreviations of the variant's attributes, a numeric attribute contributing its value.

**Conditions**

- Only variants (items with `variant_of`) are renamed.
- An item whose code differs from the code rebuilt with the former abbreviations is considered custom and left alone.

**Steps**

1. For nonnumeric attributes compare previous abbreviations by child name and map affected current values to old abbreviations.
2. Load distinct affected parents.
3. Skip nontemplates without a template reference and skip custom codes that differ from the reconstructed former code.
4. Rename when the newly generated code is populated and different, overwriting even customized display names when the generated name differs.

**Evidence** [item_attribute.py L49–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L49-L53) `ItemAttribute.on_update`; [item_variant.py L224–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L224-L240) `get_attribute_abbr_renames`; [item_variant.py L243–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L243-L261) `update_variant_item_codes_for_abbr_renames`; [item_variant.py L264–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L264-L286) `rename_variant_item_code`; [item_variant.py L572–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L572-L579) `make_variant_item_code`; [item_variant.py L587–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L587-L602) `get_variant_abbreviations`

**Tests cited** `TestItem.test_rename_attribute_abbr_updates_variant_item_code`, `TestItem.test_rename_attribute_abbr_updates_variant_item_name_from_template_name`, `TestItemAttribute.test_abbr_change_keeps_custom_variant_code`

---

<a id="e-stk-item-464"></a>

### E-STK-ITEM-464 · Manufacturer combination

`state` · trigger `called-by:get_variant` · applies to Item · confidence high

The server requires permission on the template item. For manufacturer basis and supplied manufacturer reuse one variant joined to that manufacturer and matching part, equating null with blank. Otherwise copy template fields and build a code from template, manufacturer and optional part separated by spaced hyphens, numbering collisions. Save ignoring mandatory checks. If the item lacks that manufacturer link save one with part ignoring mandatory and permission checks.

**Refused when**

- The request is refused with a permission error when the user has no access to the template item.

**Evidence** [item.js L963–996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L963-L996) `<module>`; [item_variant.py L46–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L46-L51) `get_variant`; [item_variant.py L63–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L63-L96) `make_variant_based_on_manufacturer`; [item_variant.py L99–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L99-L115) `get_manufacturer_variant`

**Tests cited** `TestItem.test_manufacturer_variant_is_reused`

---

<a id="e-stk-item-465"></a>

### E-STK-ITEM-465 · Bulk generation limit

`automation` · trigger `called-by:enqueue_multiple_variant_creation` · applies to Item · confidence high

Bulk variant generation requires permission to create Item. Attributes with no selected values are discarded, and the request is refused when none remain. It is also refused when the product of the value counts is 600 or more, although the message speaks of 500. Below 10 combinations the variants are created immediately and the count is returned; otherwise the work is queued (run immediately in tests) and the reply is `queued`. Combinations are expanded in attribute key order with later attributes varying fastest; each combination that has no existing variant is created, given the template image if requested and present, saved and counted.

**Refused when**

- A user without Item create permission is refused.
- A request with no selected values is refused with a message to select at least one attribute value.
- A request of 600 or more combinations is refused with a message not to create more than 500 items at a time.

**Evidence** [item.js L1165–1193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L1165-L1193) `<module>`; [item_variant.py L396–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L396-L425) `enqueue_multiple_variant_creation`; [item_variant.py L428–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L428-L445) `create_multiple_variants`; [item_variant.py L466–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L466-L500) `generate_keyed_value_combinations`

---

<a id="e-stk-item-466"></a>

### E-STK-ITEM-466 · Prepare single variant

`state` · trigger `called-by:create_variant` · applies to Item · confidence high

Preparing a single attribute variant requires permission to create Item and permission on the template item. The server builds an unsaved variant based on item attributes: for each template attribute row in order it takes the supplied value found by the translated attribute name, otherwise by the plain name, and skips attributes with no truthy value. It copies the template fields, assigns the template image when requested and present, generates the item code and returns the document.

**Refused when**

- A user without Item create permission is refused.
- A user without access to the template item is refused.

**Evidence** [item.js L1347–1360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L1347-L1360) `<module>`; [item_variant.py L365–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L365-L393) `create_variant`

**Tests cited** `TestItem.test_make_item_variant`

---

<a id="e-stk-item-467"></a>

### E-STK-ITEM-467 · Item links

`report` · trigger `client (Item form dashboard)` · applies to Item · confidence high

Enable the stock movement heatmap with Stock Ledger drilldown. Link documents by `item_code` except Work Order by `production_item`, Product Bundle by `new_item_code` and BOM and Batch by item. Group bills, bundles and alternatives, prices and rules, selling, buying, manufacturing, traceability, stock movements, lead time and standard cost in the dashboard.

**Conditions**

- Link documents by `item_code` except Work Order by `production_item`, Product Bundle by `new_item_code` and BOM and Batch by item.
- Enable the stock movement heatmap with Stock Ledger drilldown.

**Steps**

1. Enable the stock movement heatmap with Stock Ledger drilldown.
2. Link documents by `item_code` except Work Order by `production_item`, Product Bundle by `new_item_code` and BOM and Batch by item.
3. Group bills, bundles and alternatives, prices and rules, selling, buying, manufacturing, traceability, stock movements, lead time and standard cost in the dashboard.

**Evidence** [item_dashboard.py L4–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_dashboard.py#L4-L38) `get_data`

---

<a id="e-stk-item-468"></a>

### E-STK-ITEM-468 · Saving a warehouse maintains its position in the warehouse tree

`state` · trigger `on_update` · applies to Warehouse · confidence high

After a warehouse is saved, the tree routine runs with `parent_warehouse` as the parent field. It first restores the stored left and right numbers (discarding values sent by the client), then inserts a node that has no numbers, or moves a node whose parent differs from `old_parent`, and records the current parent in `old_parent`. It then refuses the save if the warehouse is not a group but has child records that are not cancelled.

**Conditions**

- Runs on every insert and update of a warehouse.

**Refused when**

- Saving is refused if a new or moved node would be placed under its own descendant.
- Saving is refused if a non-group warehouse has children.

**Evidence** [warehouse.py L218–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L218-L219) `Warehouse.on_update`; [warehouse.py L52–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L52-L52) `<module>`; [nestedset.py L300–302](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L300-L302) `NestedSet.on_update`; [nestedset.py L41–65](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L41-L65) `update_nsm`; [nestedset.py L68–77](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L68-L77) `restore_nsm_fields`; [nestedset.py L245–248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L245-L248) `validate_loop`; [nestedset.py L404–409](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L404-L409) `NestedSet.validate_ledger`

**Tests cited** `TestWarehouse.test_warehouse_hierarchy`

---

<a id="e-stk-item-469"></a>

### E-STK-ITEM-469 · Required dimensions on voucher rows

`validation` · trigger `validate` · applies to Inventory Dimension, Stock Ledger Entry · confidence high

Skip document status at least 2 and Sales Invoice or Purchase Invoice without stock update (`update_stock`). For each populated items, packed items and supplied items table, use the first row type to load the mandatory dimensions and metadata. Skip rows with an item code whose cached item is nonstock, but include rows lacking a code. Apply [E-STK-ITEM-027](/kb/rules/e-stk-item-1/#e-stk-item-027) to each dimension and skip absent metadata fields, populated values and conditions evaluating false with row and parent in scope. Reject each remaining empty required field with row index, field label and dimension name.

**Conditions**

- Skip document status at least 2 and Sales Invoice or Purchase Invoice without stock update (`update_stock`).
- For each populated items, packed items and supplied items table, use the first row type to load the mandatory dimensions and metadata.
- Skip rows with an item code whose cached item is nonstock, but include rows lacking a code.
- Apply [E-STK-ITEM-027](/kb/rules/e-stk-item-1/#e-stk-item-027) to each dimension and skip absent metadata fields, populated values and conditions evaluating false with row and parent in scope.
- Reject each remaining empty required field with row index, field label and dimension name.

**Steps**

1. Skip document status at least 2 and Sales Invoice or Purchase Invoice without stock update (`update_stock`).
2. For each populated items, packed items and supplied items table, use the first row type to load the mandatory dimensions and metadata.
3. Skip rows with an item code whose cached item is nonstock, but include rows lacking a code.
4. Apply [E-STK-ITEM-027](/kb/rules/e-stk-item-1/#e-stk-item-027) to each dimension and skip absent metadata fields, populated values and conditions evaluating false with row and parent in scope.
5. Reject each remaining empty required field with row index, field label and dimension name.

**Refused when**

- The save is refused when a required or conditionally required dimension field is empty on a row that is not a service item; the message names the row, the field label and the dimension.

**Edge cases**

- Apply [E-STK-ITEM-027](/kb/rules/e-stk-item-1/#e-stk-item-027) to each dimension and skip absent metadata fields, populated values and conditions evaluating false with row and parent in scope.
- Reject each remaining empty required field with row index, field label and dimension name.

**Evidence** [inventory_dimension.py L450–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L450-L458) `get_mandatory_inventory_dimensions`; [inventory_dimension.py L461–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L461-L475) `get_mandatory_dimension_fields`; [stock_controller.py L158–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L158-L159) `StockController.validate`; [stock_controller.py L1706–1716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1706-L1716) `StockController.validate_inventory_dimension_mandatory`; [stock_controller.py L1718–1729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1718-L1729) `StockController.validate_mandatory_dimensions_in_table`; [stock_controller.py L1731–1733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1731-L1733) `StockController.is_service_item_row`; [stock_controller.py L1735–1749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1735-L1749) `StockController.validate_mandatory_dimension_row`; [stock_reconciliation.py L109–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L109-L113) `StockReconciliation.validate`

**Tests cited** `TestInventoryDimension.test_check_mandatory_dimensions`, `TestInventoryDimension.test_mandatory_dimension_skipped_on_invoice_without_update_stock`, `TestInventoryDimension.test_check_mandatory_depends_on_backend`

---

<a id="e-stk-item-470"></a>

### E-STK-ITEM-470 · Dimension by movement side

`integration` · trigger `called-by:update_inventory_dimensions` · applies to Inventory Dimension, Stock Ledger Entry · confidence high

Use the embedded item row when populated and apply [E-STK-ITEM-026](/kb/rules/e-stk-item-1/#e-stk-item-026) with parent context. On Purchase Invoice and Purchase Receipt at a specified rejected warehouse take the rejected field and stop for this dimension. Otherwise use the source field for positive purchases or negative sales, reversing both signs on returns. Purchases here are Purchase Invoice and Purchase Receipt and sales are Sales Invoice and Delivery Note. Stock Entry uses the source for either nonzero sign except that positive movement into the target warehouse takes the destination field without doubling its prefix and stops. For the opposite sides and zero quantity use the origin field on purchases or destination on sales and Stock Entry, falling back to the source if empty. Other documents copy a populated source only.

**Conditions**

- Use the embedded item row when populated and apply [E-STK-ITEM-026](/kb/rules/e-stk-item-1/#e-stk-item-026) with parent context.
- On Purchase Invoice and Purchase Receipt at a specified rejected warehouse take the rejected field and stop for this dimension.
- Otherwise use the source field for positive purchases or negative sales, reversing both signs on returns.
- Stock Entry uses the source for either nonzero sign except that positive movement into the target warehouse takes the destination field without doubling its prefix and stops.
- For the opposite sides and zero quantity use the origin field on purchases or destination on sales and Stock Entry, falling back to the source if empty.
- Other documents copy a populated source only.

**Steps**

1. Use the embedded item row when populated and apply [E-STK-ITEM-026](/kb/rules/e-stk-item-1/#e-stk-item-026) with parent context.
2. On Purchase Invoice and Purchase Receipt at a specified rejected warehouse take the rejected field and stop for this dimension.
3. Otherwise use the source field for positive purchases or negative sales, reversing both signs on returns.
4. Purchases here are Purchase Invoice and Purchase Receipt and sales are Sales Invoice and Delivery Note.
5. Stock Entry uses the source for either nonzero sign except that positive movement into the target warehouse takes the destination field without doubling its prefix and stops.
6. For the opposite sides and zero quantity use the origin field on purchases or destination on sales and Stock Entry, falling back to the source if empty.
7. Other documents copy a populated source only.

**Edge cases**

- Otherwise use the source field for positive purchases or negative sales, reversing both signs on returns.
- For the opposite sides and zero quantity use the origin field on purchases or destination on sales and Stock Entry, falling back to the source if empty.

**Evidence** [inventory_dimension.py L375–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L375-L398) `get_evaluated_inventory_dimension`; [stock_controller.py L1751–1816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1751-L1816) `StockController.update_inventory_dimensions`; [inventory_dimension.py L417–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L417-L429) `get_document_wise_inventory_dimensions`

**Tests cited** `TestInventoryDimension.test_inter_transfer_return_against_inventory_dimension`

---

<a id="e-stk-item-471"></a>

### E-STK-ITEM-471 · Parent dimension fallback

`state` · trigger `called-by:update_inventory_dimensions` · applies to Inventory Dimension, Stock Ledger Entry · confidence high

For a still-empty target with a configured parent fetch, take that parent field. If empty, find the first parent metadata field whose options equal the fetch identifier and use its populated value. Only when this fallback produces a value on a submitted document write the result back directly to the row source.

**Conditions**

- For a still-empty target with a configured parent fetch, take that parent field.
- If empty, find the first parent metadata field whose options equal the fetch identifier and use its populated value.
- Only when this fallback produces a value on a submitted document write the result back directly to the row source.

**Steps**

1. For a still-empty target with a configured parent fetch, take that parent field.
2. If empty, find the first parent metadata field whose options equal the fetch identifier and use its populated value.
3. Only when this fallback produces a value on a submitted document write the result back directly to the row source.

**Edge cases**

- For a still-empty target with a configured parent fetch, take that parent field.
- If empty, find the first parent metadata field whose options equal the fetch identifier and use its populated value.
- Only when this fallback produces a value on a submitted document write the result back directly to the row source.

**Evidence** [inventory_dimension.py L417–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L417-L429) `get_document_wise_inventory_dimensions`; [stock_controller.py L1815–1836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1815-L1836) `StockController.update_inventory_dimensions`; [stock_controller.py L1751–1759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1751-L1759) `StockController.update_inventory_dimensions`

---

<a id="e-stk-item-472"></a>

### E-STK-ITEM-472 · How record and warehouse permission failures are refused

`permission` · trigger `called-by:require_user_permission` · applies to all transactions · confidence high

The warehouse user-permission check converts the name to text, loads the warehouse and evaluates the user permissions of the session user against it. The record permission check used elsewhere tests the requested permission (read by default) on the named record. In both, an empty name, a missing record or a failed test refuses the request with a permission error without a traceback, and any messages produced while testing are discarded.

**Conditions**

- Used by the public item lookup for filled warehouses.

**Refused when**

- The request is refused with a permission error when the user may not use the warehouse.

**Edge cases**

- See [E-STK-ITEM-488](/kb/rules/e-stk-item-5/#e-stk-item-488) for what the user-permission test compares.

**Evidence** [get_item_details.py L97–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L97-L99) `get_item_details`; [__init__.py L235–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L235-L237) `require_user_permission`; [__init__.py L240–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L240-L253) `_is_within_user_permissions`; [__init__.py L256–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L256-L258) `_refuse`; [__init__.py L216–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L216-L227) `_is_permitted`; [__init__.py L230–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L230-L232) `require_permission`

---

<a id="e-stk-item-473"></a>

### E-STK-ITEM-473 · Stored currency quotes

`calculation` · trigger `called-by:get_exchange_rate` · applies to all transactions · confidence high

Return no quote for an absent currency. Reject either supplied currency if it is not text or lacks a Currency record and identify it. Equal currencies yield one. Reject an empty parsed transaction date for different currencies. Unless Accounts Settings permits stale rates through `allow_stale`, require records strictly newer than transaction date less `stale_days`. Search the exact pair through the transaction date inclusively, requiring the requested buying or selling flag when specified. Take one by descending date, then ascending opposite flag for a specified side, then descending name. Return even a zero direct quote. Otherwise swap currencies and sides, using the reciprocal of a nonzero reverse quote. Without either result, disabled Currency Exchange Settings returns zero.

**Conditions**

- Return no quote for an absent currency.
- Reject either supplied currency if it is not text or lacks a Currency record and identify it.
- Reject an empty parsed transaction date for different currencies.
- Unless Accounts Settings permits stale rates through `allow_stale`, require records strictly newer than transaction date less `stale_days`.
- Search the exact pair through the transaction date inclusively, requiring the requested buying or selling flag when specified.
- Take one by descending date, then ascending opposite flag for a specified side, then descending name.
- Without either result, disabled Currency Exchange Settings returns zero.
- Otherwise swap currencies and sides, using the reciprocal of a nonzero reverse quote.

**Steps**

1. Return no quote for an absent currency.
2. Reject either supplied currency if it is not text or lacks a Currency record and identify it.
3. Equal currencies yield one.
4. Reject an empty parsed transaction date for different currencies.
5. Unless Accounts Settings permits stale rates through `allow_stale`, require records strictly newer than transaction date less `stale_days`.
6. Search the exact pair through the transaction date inclusively, requiring the requested buying or selling flag when specified.
7. Take one by descending date, then ascending opposite flag for a specified side, then descending name.
8. Return even a zero direct quote.
9. Otherwise swap currencies and sides, using the reciprocal of a nonzero reverse quote.
10. Without either result, disabled Currency Exchange Settings returns zero.

**Settings**

- Unless Accounts Settings permits stale rates through `allow_stale`, require records strictly newer than transaction date less `stale_days`.
- Without either result, disabled Currency Exchange Settings returns zero.

**Refused when**

- Reject either supplied currency if it is not text or lacks a Currency record and identify it.
- Reject an empty parsed transaction date for different currencies.

**Edge cases**

- Return no quote for an absent currency.
- Reject an empty parsed transaction date for different currencies.
- Return even a zero direct quote.
- Otherwise swap currencies and sides, using the reciprocal of a nonzero reverse quote.
- Without either result, disabled Currency Exchange Settings returns zero.

**Formula**

Reverse conversion equals one divided by the stored opposite rate.

**Evidence** [get_item_details.py L1732–1734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1732-L1734) `validate_conversion_rate`; [get_item_details.py L2110–2112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2110-L2112) `get_price_list_currency_and_exchange_rate`; [utils.py L66–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L66-L97) `get_stored_exchange_rate`; [utils.py L100–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L100-L137) `get_exchange_rate`

---

<a id="e-stk-item-474"></a>

### E-STK-ITEM-474 · Pegged currency quotes

`calculation` · trigger `called-by:get_exchange_rate` · applies to all transactions · confidence high

After stored quotes fail and external exchange is enabled, Accounts Settings `allow_pegged_currencies_exchange_rates` enables a map of Pegged Currency Details under Pegged Currencies keyed by source. With both currencies pegged divide target ratio by source ratio for a common base. For different bases include the dated base exchange rate looked up without a side, abandoning this calculation when missing. When only source is pegged directly to target return source ratio, and when only target is pegged directly to source return its reciprocal. Continue to provider lookup without a truthy result.

**Conditions**

- After stored quotes fail and external exchange is enabled, Accounts Settings `allow_pegged_currencies_exchange_rates` enables a map of Pegged Currency Details under Pegged Currencies keyed by source.
- With both currencies pegged divide target ratio by source ratio for a common base.
- For different bases include the dated base exchange rate looked up without a side, abandoning this calculation when missing.
- When only source is pegged directly to target return source ratio, and when only target is pegged directly to source return its reciprocal.
- Continue to provider lookup without a truthy result.

**Steps**

1. After stored quotes fail and external exchange is enabled, Accounts Settings `allow_pegged_currencies_exchange_rates` enables a map of Pegged Currency Details under Pegged Currencies keyed by source.
2. With both currencies pegged divide target ratio by source ratio for a common base.
3. For different bases include the dated base exchange rate looked up without a side, abandoning this calculation when missing.
4. When only source is pegged directly to target return source ratio, and when only target is pegged directly to source return its reciprocal.
5. Continue to provider lookup without a truthy result.

**Settings**

- After stored quotes fail and external exchange is enabled, Accounts Settings `allow_pegged_currencies_exchange_rates` enables a map of Pegged Currency Details under Pegged Currencies keyed by source.

**Edge cases**

- For different bases include the dated base exchange rate looked up without a side, abandoning this calculation when missing.

**Formula**

For two pegs multiply the reciprocal of source ratio by the base conversion and by target ratio, using one for a common base.

**Evidence** [get_item_details.py L1732–1734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1732-L1734) `validate_conversion_rate`; [get_item_details.py L2110–2112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2110-L2112) `get_price_list_currency_and_exchange_rate`; [utils.py L18–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L18-L32) `get_pegged_currencies`; [utils.py L35–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L35-L63) `get_pegged_rate`; [utils.py L136–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L136-L145) `get_exchange_rate`; [utils.py L141–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L141-L144) `get_exchange_rate`

---

<a id="e-stk-item-475"></a>

### E-STK-ITEM-475 · Provider quote handling

`integration` · trigger `called-by:get_exchange_rate` · applies to all transactions · confidence high

Check the cache by date and original currency pair. If a lookup is required, deny external access to nonsystem users. Substitute peg bases when present and format the endpoint with escaped parameters and query values with raw parameters. Fetch with configured `currency_exchange_request_timeout` or 10 seconds and follow configured result keys in order. A boolean provider response fails numeric validation. Reject a nonpositive or nonfinite numeric response before caching it for 21600 seconds. Also reject any nonpositive or nonfinite cached quote before adjustment. With pegs enabled multiply by the target ratio and divide by the source ratio where applicable. Propagate permission errors. Log other failures, advise manual rate entry for the pair and date and return zero.

**Conditions**

- If a lookup is required, deny external access to nonsystem users.
- Substitute peg bases when present and format the endpoint with escaped parameters and query values with raw parameters.
- A boolean provider response fails numeric validation.
- Reject a nonpositive or nonfinite numeric response before caching it for 21600 seconds.
- Also reject any nonpositive or nonfinite cached quote before adjustment.
- With pegs enabled multiply by the target ratio and divide by the source ratio where applicable.
- Propagate permission errors.
- Log other failures, advise manual rate entry for the pair and date and return zero.
- Fetch with configured `currency_exchange_request_timeout` or 10 seconds and follow configured result keys in order.

**Steps**

1. Check the cache by date and original currency pair.
2. If a lookup is required, deny external access to nonsystem users.
3. Substitute peg bases when present and format the endpoint with escaped parameters and query values with raw parameters.
4. Fetch with configured `currency_exchange_request_timeout` or 10 seconds and follow configured result keys in order.
5. A boolean provider response fails numeric validation.
6. Reject a nonpositive or nonfinite numeric response before caching it for 21600 seconds.
7. Also reject any nonpositive or nonfinite cached quote before adjustment.
8. With pegs enabled multiply by the target ratio and divide by the source ratio where applicable.
9. Propagate permission errors.
10. Log other failures, advise manual rate entry for the pair and date and return zero.

**Refused when**

- If a lookup is required, deny external access to nonsystem users.
- A boolean provider response fails numeric validation.
- Reject a nonpositive or nonfinite numeric response before caching it for 21600 seconds.
- Also reject any nonpositive or nonfinite cached quote before adjustment.
- Propagate permission errors.

**Edge cases**

- Reject a nonpositive or nonfinite numeric response before caching it for 21600 seconds.
- Also reject any nonpositive or nonfinite cached quote before adjustment.
- Log other failures, advise manual rate entry for the pair and date and return zero.

**Evidence** [get_item_details.py L1732–1734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1732-L1734) `validate_conversion_rate`; [get_item_details.py L2110–2112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2110-L2112) `get_price_list_currency_and_exchange_rate`; [utils.py L146–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L146-L210) `get_exchange_rate`; [utils.py L213–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L213-L218) `format_ces_api`

---

<a id="e-stk-item-476"></a>

### E-STK-ITEM-476 · Conversion field precision

`calculation` · trigger `called-by:get_field_precision` · applies to all transactions · confidence high

Use a truthy field precision converted to integer. For a Currency field use configured currency precision if nonnull, otherwise the number format precision. When `use_number_format_from_currency` is enabled prefer the available currency format over the system format. For other fields use integer `float_precision` or 3 when falsy.

**Conditions**

- For a Currency field use configured currency precision if nonnull, otherwise the number format precision.
- When `use_number_format_from_currency` is enabled prefer the available currency format over the system format.
- For other fields use integer `float_precision` or 3 when falsy.

**Steps**

1. Use a truthy field precision converted to integer.
2. For a Currency field use configured currency precision if nonnull, otherwise the number format precision.
3. When `use_number_format_from_currency` is enabled prefer the available currency format over the system format.
4. For other fields use integer `float_precision` or 3 when falsy.

**Edge cases**

- For a Currency field use configured currency precision if nonnull, otherwise the number format precision.
- For other fields use integer `float_precision` or 3 when falsy.

**Formula**

The rounding scale is the selected number of decimal places.

**Evidence** [get_item_details.py L1742–1744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1742-L1744) `validate_conversion_rate`; [get_item_details.py L1762–1764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1762-L1764) `validate_price_list_conversion_rate`; [meta.py L940–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L954) `get_field_precision`; [meta.py L957–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L957-L967) `get_precision_from_currency_format`

---

<a id="e-stk-item-477"></a>

### E-STK-ITEM-477 · Reconciliation standard rate scope

`validation` · trigger `validate` · applies to Item Standard Cost, Stock Reconciliation · confidence high

Skip a reconciliation generated `via_item_standard_cost` and rows without a code or outside Standard Cost valuation. Without any submitted cost for the item and company reject a nonpositive floating opening rate and request an initial rate for that row. For truthy rates round each to its row valuation precision and reject disagreements within the item, naming the row and company-wide requirement. For each such rate with an existing cost, compare as floats against the rate effective on the posting date. When different, reject omitted warehouses with nonzero actual quantity for this item and company, listing the missing warehouses and suggesting a direct cost change.

**Conditions**

- Stock Reconciliation validation; not run for the Adjustment Entry purpose.

**Steps**

1. Skip a reconciliation generated `via_item_standard_cost` and rows without a code or outside Standard Cost valuation.
2. Without any submitted cost for the item and company reject a nonpositive floating opening rate and request an initial rate for that row.
3. For truthy rates round each to its row valuation precision and reject disagreements within the item, naming the row and company-wide requirement.
4. For each such rate with an existing cost, compare as floats against the rate effective on the posting date.
5. When different, reject omitted warehouses with nonzero actual quantity for this item and company, listing the missing warehouses and suggesting a direct cost change.

**Refused when**

- Refused when an item without any submitted standard cost has a row rate of zero or less.
- Refused when rows of one item carry different rounded rates.
- Refused when a rate change omits a warehouse of the company that holds stock of the item.

**Edge cases**

- Without any submitted cost for the item and company reject a nonpositive floating opening rate and request an initial rate for that row.
- When different, reject omitted warehouses with nonzero actual quantity for this item and company, listing the missing warehouses and suggesting a direct cost change.

**Evidence** [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`; [item_standard_cost.py L368–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L368-L377) `has_item_standard_cost`; [stock_reconciliation.py L299–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L299-L340) `StockReconciliation.validate_standard_cost_items`; [stock_reconciliation.py L342–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L342-L362) `StockReconciliation.validate_rate_change_covers_stocked_warehouses`; [stock_reconciliation.py L1625–1637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1625-L1637) `get_stocked_warehouses`; [stock_reconciliation.py L1640–1641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1640-L1641) `is_standard_cost_item`; [stock_reconciliation.py L81–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L81-L85) `StockReconciliation.validate`

**Tests cited** `TestItemStandardCost.test_opening_reconciliation_requires_rate`, `TestItemStandardCost.test_reconciliation_rate_change_must_cover_all_stocked_warehouses`

---

<a id="e-stk-item-478"></a>

### E-STK-ITEM-478 · Reconciliation as cost origin

`state` · trigger `on_submit` · applies to Item Standard Cost, Stock Reconciliation · confidence high

Before preparing tracking bundles or posting stock, skip creation for a reconciliation marked `via_item_standard_cost`. Otherwise skip rows without item code, with nonstandard valuation, with zero floating rate or whose item already generated a cost. If a submitted cost exists, skip equal effective and incoming rates after rounding both to the row valuation precision. Insert and submit a cost for the item and company with effective date equal to posting date, row valuation as standard rate and this reconciliation as revaluation link.

**Conditions**

- Not run for the Adjustment Entry purpose.

**Steps**

1. Before preparing tracking bundles or posting stock, skip creation for a reconciliation marked `via_item_standard_cost`.
2. Otherwise skip rows without item code, with nonstandard valuation, with zero floating rate or whose item already generated a cost.
3. If a submitted cost exists, skip equal effective and incoming rates after rounding both to the row valuation precision.
4. Insert and submit a cost for the item and company with effective date equal to posting date, row valuation as standard rate and this reconciliation as revaluation link.

**Edge cases**

- The cost is inserted and submitted with the submitting user's own permissions.
- It is created before the reconciliation posts its ledger entries, so a first cost passes the no-earlier-stock check.
- If a cost exists but none is effective on the posting date, the comparison treats the current rate as empty and tries to create a new cost, which the date rules may refuse ([E-STK-ITEM-150](/kb/rules/e-stk-item-2/#e-stk-item-150)).

**Evidence** [item_standard_cost.py L139–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L139-L150) `ItemStandardCost.on_submit`; [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`; [item_standard_cost.py L368–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L368-L377) `has_item_standard_cost`; [stock_reconciliation.py L159–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L159-L165) `StockReconciliation.on_submit`; [stock_reconciliation.py L175–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L175-L206) `StockReconciliation.set_standard_cost_from_reconciliation`

**Tests cited** `TestItemStandardCost.test_stock_reconciliation_rate_change_creates_standard_cost`, `TestItemStandardCost.test_stock_reconciliation_qty_change_allowed`, `TestItemStandardCost.test_opening_reconciliation_creates_standard_cost`, `TestItemStandardCost.test_opening_reconciliation_points_standard_cost_to_itself`

---

<a id="e-stk-item-479"></a>

### E-STK-ITEM-479 · Reconciliation as cancellation owner

`state` · trigger `on_cancel` · applies to Item Standard Cost, Stock Reconciliation · confidence high

For ordinary reconciliation cancellation check reserved stock, reverse stock and general ledger activity, repost later entries and clean up automatically generated batches before processing linked costs. Skip cost cleanup for a reversal marked `via_item_standard_cost`. Find all submitted costs linked to this reconciliation created strictly after it. Leave a cost intact if any uncancelled movement for that item and company remains from midnight on the effective date onward, excluding the linked voucher. Otherwise set `from_source_reconciliation` and cancel the cost without cancelling its source again.

**Conditions**

- For ordinary reconciliation cancellation check reserved stock, reverse stock and general ledger activity, repost later entries and clean up automatically generated batches before processing linked costs.
- Skip cost cleanup for a reversal marked `via_item_standard_cost`.
- Find all submitted costs linked to this reconciliation created strictly after it.
- Leave a cost intact if any uncancelled movement for that item and company remains from midnight on the effective date onward, excluding the linked voucher.
- Otherwise set `from_source_reconciliation` and cancel the cost without cancelling its source again.

**Steps**

1. For ordinary reconciliation cancellation check reserved stock, reverse stock and general ledger activity, repost later entries and clean up automatically generated batches before processing linked costs.
2. Skip cost cleanup for a reversal marked `via_item_standard_cost`.
3. Find all submitted costs linked to this reconciliation created strictly after it.
4. Leave a cost intact if any uncancelled movement for that item and company remains from midnight on the effective date onward, excluding the linked voucher.
5. Otherwise set `from_source_reconciliation` and cancel the cost without cancelling its source again.

**Edge cases**

- A cost left intact because of later stock movement stays submitted although its reconciliation is cancelled.

**Evidence** [item_standard_cost.py L211–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L211-L227) `ItemStandardCost.on_cancel`; [stock_reconciliation.py L208–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L208-L233) `StockReconciliation.cancel_created_item_standard_cost`; [stock_reconciliation.py L235–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L235-L257) `StockReconciliation.on_cancel`; [item_standard_cost.py L170–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L170-L194) `ItemStandardCost.has_stock_activity_on_or_after_effective_date`

**Tests cited** `TestItemStandardCost.test_opening_reconciliation_cancel_cancels_standard_cost`, `TestItemStandardCost.test_rate_change_reconciliation_cancel_reverts_standard_cost`

---

<a id="e-stk-item-480"></a>

### E-STK-ITEM-480 · Reconciliation difference account

`validation` · trigger `validate` · applies to Item Standard Cost, Stock Reconciliation · confidence high

Fill a missing difference account and cost center independently from company stock adjustment account and cost center. Skip expense validation outside perpetual inventory. With perpetual inventory reject an absent expense account and request it. Reject a Stock account as the difference account. For Opening Stock or when the company has no uncancelled stock ledger entry reject a profit and loss difference account and require a balance sheet account.

**Conditions**

- Skip expense validation outside perpetual inventory.
- With perpetual inventory reject an absent expense account and request it.
- Reject a Stock account as the difference account.
- For Opening Stock or when the company has no uncancelled stock ledger entry reject a profit and loss difference account and require a balance sheet account.
- Fill a missing difference account and cost center independently from company stock adjustment account and cost center.

**Steps**

1. Fill a missing difference account and cost center independently from company stock adjustment account and cost center.
2. Skip expense validation outside perpetual inventory.
3. With perpetual inventory reject an absent expense account and request it.
4. Reject a Stock account as the difference account.
5. For Opening Stock or when the company has no uncancelled stock ledger entry reject a profit and loss difference account and require a balance sheet account.

**Refused when**

- With perpetual inventory reject an absent expense account and request it.
- Reject a Stock account as the difference account.
- For Opening Stock or when the company has no uncancelled stock ledger entry reject a profit and loss difference account and require a balance sheet account.

**Edge cases**

- Fill a missing difference account and cost center independently from company stock adjustment account and cost center.
- With perpetual inventory reject an absent expense account and request it.
- For Opening Stock or when the company has no uncancelled stock ledger entry reject a profit and loss difference account and require a balance sheet account.

**Evidence** [item_standard_cost.py L229–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L229-L260) `ItemStandardCost.create_revaluation_entry`; [item.py L2127–2158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2127-L2158) `create_opening_stock_reconciliation`; [stock_reconciliation.py L85–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L85-L94) `StockReconciliation.validate`; [stock_reconciliation.py L1338–1359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1338-L1359) `StockReconciliation.validate_expense_account`

---
