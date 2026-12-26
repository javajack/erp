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

### E-STK-ITEM-361 · Item Customer Detail fields beginning with customer_name

`data-model` · trigger `validate` · applies to Item Customer Detail · confidence high

The link field `customer_name` is optional and refers to Customer. The link field `customer_group` is optional and refers to Customer Group. The data field `ref_code` is required.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_customer_detail.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_customer_detail/item_customer_detail.py#L8-L8) `<module>`; [item_customer_detail.json L15–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_customer_detail/item_customer_detail.json#L15-L28) `<module>`; [item_customer_detail.json L29–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_customer_detail/item_customer_detail.json#L29-L37) `<module>`; [item_customer_detail.json L38–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_customer_detail/item_customer_detail.json#L38-L52) `<module>`

---

<a id="e-stk-item-362"></a>

### E-STK-ITEM-362 · Item Default identity

`data-model` · trigger `validate` · applies to Item Default · confidence high

The Item Default record is a child row and has no submission stage. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_default.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.py#L8-L8) `<module>`; [item_default.json L259–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L259-L259) `<module>`; [item_default.json L264–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L264-L264) `<module>`

---

<a id="e-stk-item-363"></a>

### E-STK-ITEM-363 · Item Default fields beginning with company

`data-model` · trigger `validate` · applies to Item Default · confidence high

The link field `company` is required and refers to Company. The link field `default_warehouse` is optional and refers to Warehouse. The link field `default_price_list` is optional and refers to Price List. The link field `buying_cost_center` is optional and refers to Cost Center. The link field `default_supplier` is optional and refers to Supplier.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_default.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.py#L8-L8) `<module>`; [item_default.json L40–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L40-L48) `<module>`; [item_default.json L49–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L49-L57) `<module>`; [item_default.json L62–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L62-L70) `<module>`; [item_default.json L76–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L76-L84) `<module>`; [item_default.json L85–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L85-L91) `<module>`

---

<a id="e-stk-item-364"></a>

### E-STK-ITEM-364 · Item Default fields beginning with expense_account

`data-model` · trigger `validate` · applies to Item Default · confidence high

The link field `expense_account` is optional and refers to Account. The link field `selling_cost_center` is optional and refers to Cost Center. The link field `income_account` is optional and refers to Account. The link field `default_discount_account` is optional and refers to Account. The link field `default_provisional_account` is optional and refers to Account.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_default.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.py#L8-L8) `<module>`; [item_default.json L96–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L96-L104) `<module>`; [item_default.json L110–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L110-L117) `<module>`; [item_default.json L122–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L122-L129) `<module>`; [item_default.json L130–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L130-L135) `<module>`; [item_default.json L136–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L136-L142) `<module>`

---

<a id="e-stk-item-365"></a>

### E-STK-ITEM-365 · Item Default fields beginning with deferred_expense_account

`data-model` · trigger `validate` · applies to Item Default · confidence high

The link field `deferred_expense_account` is optional and refers to Account. Display depends on `parent.enable_deferred_expense`. The link field `deferred_revenue_account` is optional and refers to Account. Display depends on `parent.enable_deferred_revenue`. The link field `default_cogs_account` is optional and refers to Account. The link field `purchase_expense_account` is optional and refers to Account. The link field `purchase_expense_contra_account` is optional and refers to Account.

**Conditions**

- The link field `deferred_expense_account` is optional and refers to Account. Display depends on `parent.enable_deferred_expense`.
- The link field `deferred_revenue_account` is optional and refers to Account. Display depends on `parent.enable_deferred_revenue`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_default.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.py#L8-L8) `<module>`; [item_default.json L148–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L148-L157) `<module>`; [item_default.json L158–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L158-L166) `<module>`; [item_default.json L180–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L180-L187) `<module>`; [item_default.json L188–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L188-L196) `<module>`; [item_default.json L197–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L197-L204) `<module>`

---

<a id="e-stk-item-366"></a>

### E-STK-ITEM-366 · Item Default fields beginning with expenses_added_to_stock_account

`data-model` · trigger `validate` · applies to Item Default · confidence high

The link field `expenses_added_to_stock_account` is optional and refers to Account. The link field `expenses_added_to_stock_contra_account` is optional and refers to Account. The link field `purchase_price_variance_account` is optional and refers to Account. The link field `manufacturing_variance_account` is optional and refers to Account. The link field `default_inventory_account` is optional and refers to Account.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_default.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.py#L8-L8) `<module>`; [item_default.json L205–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L205-L213) `<module>`; [item_default.json L214–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L214-L222) `<module>`; [item_default.json L223–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L223-L231) `<module>`; [item_default.json L232–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L232-L240) `<module>`; [item_default.json L241–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L241-L249) `<module>`

---

<a id="e-stk-item-367"></a>

### E-STK-ITEM-367 · Item Default fields beginning with inventory_account_currency

`data-model` · trigger `validate` · applies to Item Default · confidence high

The link field `inventory_account_currency` is optional and refers to Currency. Its metadata marks it as read-only. It fetches `default_inventory_account.account_currency`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_default.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.py#L8-L8) `<module>`; [item_default.json L250–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_default/item_default.json#L250-L257) `<module>`

---

<a id="e-stk-item-368"></a>

### E-STK-ITEM-368 · Item Lead Time identity

`data-model` · trigger `validate` · applies to Item Lead Time · confidence high

The Item Lead Time record is a standalone document and has no submission stage. The naming field is `item_code`. Metadata permits renaming.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_lead_time.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.py#L15-L15) `<module>`; [item_lead_time.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L4-L4) `<module>`; [item_lead_time.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L3-L3) `<module>`; [item_lead_time.json L192–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L192-L192) `<module>`

---

<a id="e-stk-item-369"></a>

### E-STK-ITEM-369 · Item Lead Time role grants

`permission` · trigger `called-by:has_permission` · applies to Item Lead Time · confidence high

For Item Lead Time, the configured grants for System Manager, Manufacturing Manager, Item Manager are create, delete, email, export, print, read, report, share, write at permission level 0. For Item Lead Time, the configured grants for Stock Manager, Manufacturing User are email, export, print, read, report, share at permission level 0.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_lead_time.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.py#L15-L15) `<module>`; [item_lead_time.json L195–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L195-L250) `<module>`

---

<a id="e-stk-item-370"></a>

### E-STK-ITEM-370 · Item Lead Time fields beginning with item_code

`data-model` · trigger `validate` · applies to Item Lead Time · confidence high

The link field `item_code` is optional and refers to Item. Its metadata marks it as unique. The data field `item_name` is optional. Its metadata marks it as read-only. It fetches `item_code.item_name`. The int field `buffer_time` is optional. Its metadata marks it as nonnegative. The int field `no_of_shift` is optional with default `1`. Its metadata marks it as nonnegative. The int field `manufacturing_time_in_mins` is optional. Its metadata marks it as nonnegative.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_lead_time.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.py#L15-L15) `<module>`; [item_lead_time.json L37–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L37-L43) `<module>`; [item_lead_time.json L48–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L48-L54) `<module>`; [item_lead_time.json L68–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L68-L75) `<module>`; [item_lead_time.json L81–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L81-L87) `<module>`; [item_lead_time.json L92–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L92-L98) `<module>`

---

<a id="e-stk-item-371"></a>

### E-STK-ITEM-371 · Item Lead Time fields beginning with total_workstation_time

`data-model` · trigger `validate` · applies to Item Lead Time · confidence high

The int field `total_workstation_time` is optional. The percent field `daily_yield` is optional with default `90`. Its metadata marks it as nonnegative. The int field `capacity_per_day` is optional. The int field `no_of_units_produced` is optional. The int field `purchase_time` is optional. Its metadata marks it as nonnegative.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_lead_time.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.py#L15-L15) `<module>`; [item_lead_time.json L99–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L99-L104) `<module>`; [item_lead_time.json L105–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L105-L112) `<module>`; [item_lead_time.json L113–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L113-L119) `<module>`; [item_lead_time.json L120–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L120-L125) `<module>`; [item_lead_time.json L126–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L126-L133) `<module>`

---

<a id="e-stk-item-372"></a>

### E-STK-ITEM-372 · Item Lead Time fields beginning with shift_time_in_hours

`data-model` · trigger `validate` · applies to Item Lead Time · confidence high

The int field `shift_time_in_hours` is optional. Its metadata marks it as nonnegative. The int field `no_of_workstations` is optional. Its metadata marks it as nonnegative. The link field `stock_uom` is optional and refers to UOM. Its metadata marks it as read-only. It fetches `item_code.stock_uom`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_lead_time.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.py#L15-L15) `<module>`; [item_lead_time.json L134–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L134-L140) `<module>`; [item_lead_time.json L154–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L154-L160) `<module>`; [item_lead_time.json L166–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_lead_time/item_lead_time.json#L166-L173) `<module>`

---

<a id="e-stk-item-373"></a>

### E-STK-ITEM-373 · Item Manufacturer identity

`data-model` · trigger `validate` · applies to Item Manufacturer · confidence high

The Item Manufacturer record is a standalone document and has no submission stage. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_manufacturer.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L12-L12) `<module>`; [item_manufacturer.json L71–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L71-L71) `<module>`

---

<a id="e-stk-item-374"></a>

### E-STK-ITEM-374 · Item Manufacturer role grants

`permission` · trigger `called-by:has_permission` · applies to Item Manufacturer · confidence high

For Item Manufacturer, the configured grants for Stock User, Stock Manager, Item Manager are create, delete, email, export, print, read, report, share, write at permission level 0.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_manufacturer.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L12-L12) `<module>`; [item_manufacturer.json L73–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L73-L110) `<module>`

---

<a id="e-stk-item-375"></a>

### E-STK-ITEM-375 · Item Manufacturer fields beginning with manufacturer

`data-model` · trigger `validate` · applies to Item Manufacturer · confidence high

The link field `manufacturer` is required and refers to Manufacturer. The data field `manufacturer_part_no` is required. The link field `item_code` is required and refers to Item. The data field `item_name` is optional. Its metadata marks it as read-only. It fetches `item_code.item_name`. The small text field `description` is optional. Its metadata marks it as read-only. It fetches `item_code.description`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_manufacturer.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L12-L12) `<module>`; [item_manufacturer.json L18–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L18-L25) `<module>`; [item_manufacturer.json L26–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L26-L32) `<module>`; [item_manufacturer.json L33–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L33-L39) `<module>`; [item_manufacturer.json L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L40-L46) `<module>`; [item_manufacturer.json L51–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L51-L57) `<module>`

---

<a id="e-stk-item-376"></a>

### E-STK-ITEM-376 · Item Manufacturer fields beginning with is_default

`data-model` · trigger `validate` · applies to Item Manufacturer · confidence high

The following field requirements apply to Item Manufacturer. The check field `is_default` is optional with default `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_manufacturer.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L12-L12) `<module>`; [item_manufacturer.json L58–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.json#L58-L64) `<module>`

---

<a id="e-stk-item-377"></a>

### E-STK-ITEM-377 · Item Price identity

`data-model` · trigger `validate` · applies to Item Price · confidence high

The Item Price record is a standalone document and has no submission stage. The framework assigns a random key. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_price.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L16-L16) `<module>`; [item_price.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L4-L4) `<module>`; [item_price.json L233–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L233-L233) `<module>`

---

<a id="e-stk-item-378"></a>

### E-STK-ITEM-378 · Item Price role grants

`permission` · trigger `called-by:has_permission` · applies to Item Price · confidence high

For Item Price, the configured grants for Sales Master Manager, Purchase Master Manager are create, delete, email, export, import, print, read, report, share, write at permission level 0.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_price.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L16-L16) `<module>`; [item_price.json L236–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L236-L263) `<module>`

---

<a id="e-stk-item-379"></a>

### E-STK-ITEM-379 · Item Price fields beginning with item_code

`data-model` · trigger `validate` · applies to Item Price · confidence high

The link field `item_code` is required and refers to Item. The link field `uom` is required and refers to UOM. It fetches `item_code.stock_uom`. The int field `packing_unit` is optional with default `0`. The data field `item_name` is optional. Its metadata marks it as read-only. The link field `brand` is optional and refers to Brand. Its metadata marks it as read-only. It fetches `item_code.brand`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_price.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L16-L16) `<module>`; [item_price.json L41–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L41-L54) `<module>`; [item_price.json L55–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L55-L63) `<module>`; [item_price.json L64–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L64-L70) `<module>`; [item_price.json L75–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L75-L81) `<module>`; [item_price.json L82–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L82-L90) `<module>`

---

<a id="e-stk-item-380"></a>

### E-STK-ITEM-380 · Item Price fields beginning with item_description

`data-model` · trigger `validate` · applies to Item Price · confidence high

The text editor field `item_description` is optional. Its metadata marks it as read-only. The link field `price_list` is required and refers to Price List. The link field `customer` is optional and refers to Customer. Display depends on `doc.selling` equals 1. The link field `supplier` is optional and refers to Supplier. Display depends on `doc.buying` equals 1. The check field `buying` is optional with default `0`. Its metadata marks it as read-only.

**Conditions**

- The link field `customer` is optional and refers to Customer. Display depends on `doc.selling` equals 1.
- The link field `supplier` is optional and refers to Supplier. Display depends on `doc.buying` equals 1.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_price.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L16-L16) `<module>`; [item_price.json L91–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L91-L96) `<module>`; [item_price.json L103–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L103-L113) `<module>`; [item_price.json L114–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L114-L121) `<module>`; [item_price.json L122–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L122-L128) `<module>`; [item_price.json L133–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L133-L139) `<module>`

---

<a id="e-stk-item-381"></a>

### E-STK-ITEM-381 · Item Price fields beginning with selling

`data-model` · trigger `validate` · applies to Item Price · confidence high

The check field `selling` is optional with default `0`. Its metadata marks it as read-only. The link field `currency` is optional and refers to Currency. Its metadata marks it as read-only. It fetches `price_list.currency`. The currency field `price_list_rate` is required and uses `currency`. The date field `valid_from` is optional with default `Today`. The int field `lead_time_days` is optional with default `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_price.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L16-L16) `<module>`; [item_price.json L140–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L140-L146) `<module>`; [item_price.json L152–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L152-L160) `<module>`; [item_price.json L165–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L165-L176) `<module>`; [item_price.json L181–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L181-L186) `<module>`; [item_price.json L187–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L187-L192) `<module>`

---

<a id="e-stk-item-382"></a>

### E-STK-ITEM-382 · Item Price fields beginning with valid_upto

`data-model` · trigger `validate` · applies to Item Price · confidence high

The date field `valid_upto` is optional. The text field `note` is optional. The data field `reference` is optional. The link field `batch_no` is optional and refers to Batch.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_price.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.py#L16-L16) `<module>`; [item_price.json L197–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L197-L201) `<module>`; [item_price.json L206–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L206-L210) `<module>`; [item_price.json L211–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L211-L217) `<module>`; [item_price.json L218–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_price/item_price.json#L218-L223) `<module>`

---

<a id="e-stk-item-383"></a>

### E-STK-ITEM-383 · Item Quality Inspection Parameter identity

`data-model` · trigger `validate` · applies to Item Quality Inspection Parameter · confidence high

The Item Quality Inspection Parameter record is a child row and has no submission stage. The framework assigns a random key. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_quality_inspection_parameter.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.py#L8-L8) `<module>`; [item_quality_inspection_parameter.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L3-L3) `<module>`; [item_quality_inspection_parameter.json L91–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L91-L91) `<module>`; [item_quality_inspection_parameter.json L96–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L96-L96) `<module>`

---

<a id="e-stk-item-384"></a>

### E-STK-ITEM-384 · Item Quality Inspection Parameter fields beginning with specification

`data-model` · trigger `validate` · applies to Item Quality Inspection Parameter · confidence high

The link field `specification` is required and refers to Quality Inspection Parameter. The data field `value` is optional. Display depends on (not `doc.formula_based_criteria` and not `doc.numeric`). The code field `acceptance_formula` is optional and uses `PythonExpression`. Display depends on `formula_based_criteria`. The check field `formula_based_criteria` is optional with default `0`. The float field `min_value` is optional. Display depends on (not `doc.formula_based_criteria` and `doc.numeric`).

**Conditions**

- The data field `value` is optional. Display depends on (not `doc.formula_based_criteria` and not `doc.numeric`).
- The code field `acceptance_formula` is optional and uses `PythonExpression`. Display depends on `formula_based_criteria`.
- The float field `min_value` is optional. Display depends on (not `doc.formula_based_criteria` and `doc.numeric`).

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_quality_inspection_parameter.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.py#L8-L8) `<module>`; [item_quality_inspection_parameter.json L20–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L20-L31) `<module>`; [item_quality_inspection_parameter.json L32–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L32-L40) `<module>`; [item_quality_inspection_parameter.json L45–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L45-L52) `<module>`; [item_quality_inspection_parameter.json L53–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L53-L58) `<module>`; [item_quality_inspection_parameter.json L59–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L59-L65) `<module>`

---

<a id="e-stk-item-385"></a>

### E-STK-ITEM-385 · Item Quality Inspection Parameter fields beginning with max_value

`data-model` · trigger `validate` · applies to Item Quality Inspection Parameter · confidence high

The float field `max_value` is optional. Display depends on (not `doc.formula_based_criteria` and `doc.numeric`). The check field `numeric` is optional with default `1`. The link field `parameter_group` is optional and refers to Quality Inspection Parameter Group. Its metadata marks it as read-only. It fetches `specification.parameter_group`.

**Conditions**

- The float field `max_value` is optional. Display depends on (not `doc.formula_based_criteria` and `doc.numeric`).

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_quality_inspection_parameter.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.py#L8-L8) `<module>`; [item_quality_inspection_parameter.json L66–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L66-L72) `<module>`; [item_quality_inspection_parameter.json L73–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L73-L80) `<module>`; [item_quality_inspection_parameter.json L81–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_quality_inspection_parameter/item_quality_inspection_parameter.json#L81-L88) `<module>`

---

<a id="e-stk-item-386"></a>

### E-STK-ITEM-386 · Item Reorder identity

`data-model` · trigger `validate` · applies to Item Reorder · confidence high

The Item Reorder record is a child row and has no submission stage. The framework assigns a random key. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_reorder.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.py#L10-L10) `<module>`; [item_reorder.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.json#L4-L4) `<module>`; [item_reorder.json L65–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.json#L65-L65) `<module>`; [item_reorder.json L70–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.json#L70-L70) `<module>`

---

<a id="e-stk-item-387"></a>

### E-STK-ITEM-387 · Item Reorder fields beginning with warehouse_group

`data-model` · trigger `validate` · applies to Item Reorder · confidence high

The link field `warehouse_group` is optional and refers to Warehouse. The link field `warehouse` is required and refers to Warehouse. The float field `warehouse_reorder_level` is optional. Its metadata marks it as nonnegative. The float field `warehouse_reorder_qty` is optional. Its metadata marks it as nonnegative. The select field `material_request_type` is required and offers `Purchase`, `Transfer`, `Material Issue`, `Manufacture`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_reorder.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.py#L10-L10) `<module>`; [item_reorder.json L18–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.json#L18-L26) `<module>`; [item_reorder.json L27–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.json#L27-L36) `<module>`; [item_reorder.json L37–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.json#L37-L44) `<module>`; [item_reorder.json L45–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.json#L45-L52) `<module>`; [item_reorder.json L53–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_reorder/item_reorder.json#L53-L61) `<module>`

---

<a id="e-stk-item-388"></a>

### E-STK-ITEM-388 · Item Standard Cost identity

`data-model` · trigger `validate` · applies to Item Standard Cost · confidence high

The Item Standard Cost record is a standalone document and supports submission. The naming series determines the identifier. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_standard_cost.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L15-L15) `<module>`; [item_standard_cost.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L4-L4) `<module>`; [item_standard_cost.json L98–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L98-L98) `<module>`; [item_standard_cost.json L103–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L103-L103) `<module>`

---

<a id="e-stk-item-389"></a>

### E-STK-ITEM-389 · Item Standard Cost role grants

`permission` · trigger `called-by:has_permission` · applies to Item Standard Cost · confidence high

For Item Standard Cost, the configured grants for Stock Manager, Accounts Manager are cancel, create, delete, email, export, print, read, report, share, submit, write at permission level 0.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_standard_cost.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L15-L15) `<module>`; [item_standard_cost.json L106–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L106-L135) `<module>`

---

<a id="e-stk-item-390"></a>

### E-STK-ITEM-390 · Item Standard Cost fields beginning with naming_series

`data-model` · trigger `validate` · applies to Item Standard Cost · confidence high

The select field `naming_series` is required and offers `ISC-.YYYY.-` with default `ISC-.YYYY.-`. Its metadata marks it as set only once. The link field `item_code` is required and refers to Item. The link field `company` is required and refers to Company. The currency field `standard_rate` is required and uses `Company:company:default_currency`. The date field `effective_date` is required with default `Today`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_standard_cost.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L15-L15) `<module>`; [item_standard_cost.json L22–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L22-L30) `<module>`; [item_standard_cost.json L31–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L31-L40) `<module>`; [item_standard_cost.json L41–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L41-L50) `<module>`; [item_standard_cost.json L55–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L55-L62) `<module>`; [item_standard_cost.json L63–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L63-L70) `<module>`

---

<a id="e-stk-item-391"></a>

### E-STK-ITEM-391 · Item Standard Cost fields beginning with revaluation_entry

`data-model` · trigger `validate` · applies to Item Standard Cost · confidence high

The link field `revaluation_entry` is optional and refers to Stock Reconciliation. Its metadata marks it as read-only. The link field `amended_from` is optional and refers to Item Standard Cost. Its metadata marks it as read-only.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_standard_cost.py L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L15-L15) `<module>`; [item_standard_cost.json L76–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L76-L84) `<module>`; [item_standard_cost.json L85–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.json#L85-L94) `<module>`

---

<a id="e-stk-item-392"></a>

### E-STK-ITEM-392 · Item Supplier identity

`data-model` · trigger `validate` · applies to Item Supplier · confidence high

The Item Supplier record is a child row and has no submission stage. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_supplier.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_supplier/item_supplier.py#L8-L8) `<module>`; [item_supplier.json L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_supplier/item_supplier.json#L36-L36) `<module>`; [item_supplier.json L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_supplier/item_supplier.json#L41-L41) `<module>`

---

<a id="e-stk-item-393"></a>

### E-STK-ITEM-393 · Item Supplier fields beginning with supplier

`data-model` · trigger `validate` · applies to Item Supplier · confidence high

The link field `supplier` is required and refers to Supplier. The data field `supplier_part_no` is optional.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_supplier.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_supplier/item_supplier.py#L8-L8) `<module>`; [item_supplier.json L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_supplier/item_supplier.json#L13-L20) `<module>`; [item_supplier.json L21–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_supplier/item_supplier.json#L21-L29) `<module>`

---

<a id="e-stk-item-394"></a>

### E-STK-ITEM-394 · Item Tax identity

`data-model` · trigger `validate` · applies to Item Tax · confidence high

The Item Tax record is a child row and has no submission stage. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_tax.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_tax/item_tax.py#L8-L8) `<module>`; [item_tax.json L54–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_tax/item_tax.json#L54-L54) `<module>`; [item_tax.json L59–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_tax/item_tax.json#L59-L59) `<module>`

---

<a id="e-stk-item-395"></a>

### E-STK-ITEM-395 · Item Tax fields beginning with item_tax_template

`data-model` · trigger `validate` · applies to Item Tax · confidence high

The link field `item_tax_template` is required and refers to Item Tax Template. The link field `tax_category` is optional and refers to Tax Category. The date field `valid_from` is optional. The float field `maximum_net_rate` is optional. The float field `minimum_net_rate` is optional.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_tax.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_tax/item_tax.py#L8-L8) `<module>`; [item_tax.json L15–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_tax/item_tax.json#L15-L24) `<module>`; [item_tax.json L25–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_tax/item_tax.json#L25-L33) `<module>`; [item_tax.json L34–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_tax/item_tax.json#L34-L39) `<module>`; [item_tax.json L40–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_tax/item_tax.json#L40-L45) `<module>`; [item_tax.json L46–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_tax/item_tax.json#L46-L51) `<module>`

---

<a id="e-stk-item-396"></a>

### E-STK-ITEM-396 · Item Variant identity

`data-model` · trigger `validate` · applies to Item Variant · confidence high

The Item Variant record is a child row and has no submission stage. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_variant.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant/item_variant.py#L8-L8) `<module>`; [item_variant.json L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant/item_variant.json#L29-L29) `<module>`; [item_variant.json L34–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant/item_variant.json#L34-L34) `<module>`

---

<a id="e-stk-item-397"></a>

### E-STK-ITEM-397 · Item Variant fields beginning with item_attribute

`data-model` · trigger `validate` · applies to Item Variant · confidence high

The link field `item_attribute` is required and refers to Item Attribute. The data field `item_attribute_value` is required.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_variant.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant/item_variant.py#L8-L8) `<module>`; [item_variant.json L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant/item_variant.json#L13-L20) `<module>`; [item_variant.json L21–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant/item_variant.json#L21-L27) `<module>`

---

<a id="e-stk-item-398"></a>

### E-STK-ITEM-398 · Item Variant Attribute identity

`data-model` · trigger `validate` · applies to Item Variant Attribute · confidence high

The Item Variant Attribute record is a child row and has no submission stage. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_variant_attribute.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.py#L8-L8) `<module>`; [item_variant_attribute.json L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L87-L87) `<module>`; [item_variant_attribute.json L92–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L92-L92) `<module>`

---

<a id="e-stk-item-399"></a>

### E-STK-ITEM-399 · Item Variant Attribute fields beginning with variant_of

`data-model` · trigger `validate` · applies to Item Variant Attribute · confidence high

The link field `variant_of` is optional and refers to Item. The link field `attribute` is required and refers to Item Attribute. The data field `attribute_value` is optional. The check field `numeric_values` is optional with default `0`. Display depends on `has_variants`. The section break field `section_break_4` is optional. Display depends on `numeric_values`.

**Conditions**

- The check field `numeric_values` is optional with default `0`. Display depends on `has_variants`.
- The section break field `section_break_4` is optional. Display depends on `numeric_values`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_variant_attribute.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.py#L8-L8) `<module>`; [item_variant_attribute.json L22–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L22-L28) `<module>`; [item_variant_attribute.json L29–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L29-L37) `<module>`; [item_variant_attribute.json L42–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L42-L47) `<module>`; [item_variant_attribute.json L48–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L48-L54) `<module>`; [item_variant_attribute.json L55–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L55-L59) `<module>`

---

<a id="e-stk-item-400"></a>

### E-STK-ITEM-400 · Item Variant Attribute fields beginning with from_range

`data-model` · trigger `validate` · applies to Item Variant Attribute · confidence high

The float field `from_range` is optional. The float field `increment` is optional. The float field `to_range` is optional. The check field `disabled` is optional with default `0`. It fetches `attribute.disabled`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_variant_attribute.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.py#L8-L8) `<module>`; [item_variant_attribute.json L60–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L60-L64) `<module>`; [item_variant_attribute.json L65–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L65-L69) `<module>`; [item_variant_attribute.json L74–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L74-L78) `<module>`; [item_variant_attribute.json L79–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_attribute/item_variant_attribute.json#L79-L85) `<module>`

---

<a id="e-stk-item-401"></a>

### E-STK-ITEM-401 · Item Variant Settings identity

`data-model` · trigger `validate` · applies to Item Variant Settings · confidence high

The Item Variant Settings record is a singleton and has no submission stage. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_variant_settings.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.py#L10-L10) `<module>`; [item_variant_settings.json L54–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.json#L54-L54) `<module>`; [item_variant_settings.json L59–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.json#L59-L59) `<module>`

---

<a id="e-stk-item-402"></a>

### E-STK-ITEM-402 · Item Variant Settings role grants

`permission` · trigger `called-by:has_permission` · applies to Item Variant Settings · confidence high

For Item Variant Settings, the configured grants for System Manager, Item Manager are create, email, print, read, share, write at permission level 0.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_variant_settings.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.py#L10-L10) `<module>`; [item_variant_settings.json L61–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.json#L61-L80) `<module>`

---

<a id="e-stk-item-403"></a>

### E-STK-ITEM-403 · Item Variant Settings fields beginning with do_not_update_variants

`data-model` · trigger `validate` · applies to Item Variant Settings · confidence high

The check field `do_not_update_variants` is optional with default `0`. The check field `allow_rename_attribute_value` is optional with default `0`. The table field `fields` is optional and refers to Variant Field. The check field `allow_different_uom` is optional with default `0`.

**Settings**

- The check field `do_not_update_variants` is optional with default `0`.
- The check field `allow_rename_attribute_value` is optional with default `0`.
- The table field `fields` is optional and refers to Variant Field.
- The check field `allow_different_uom` is optional with default `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_variant_settings.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.py#L10-L10) `<module>`; [item_variant_settings.json L20–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.json#L20-L26) `<module>`; [item_variant_settings.json L27–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.json#L27-L33) `<module>`; [item_variant_settings.json L39–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.json#L39-L44) `<module>`; [item_variant_settings.json L45–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_variant_settings/item_variant_settings.json#L45-L50) `<module>`

---

<a id="e-stk-item-404"></a>

### E-STK-ITEM-404 · Item Website Specification identity

`data-model` · trigger `validate` · applies to Item Website Specification · confidence high

The Item Website Specification record is a child row and has no submission stage. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_website_specification.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_website_specification/item_website_specification.py#L10-L10) `<module>`; [item_website_specification.json L31–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_website_specification/item_website_specification.json#L31-L31) `<module>`; [item_website_specification.json L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_website_specification/item_website_specification.json#L36-L36) `<module>`

---

<a id="e-stk-item-405"></a>

### E-STK-ITEM-405 · Item Website Specification fields beginning with label

`data-model` · trigger `validate` · applies to Item Website Specification · confidence high

The data field `label` is optional. The text editor field `description` is optional.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [item_website_specification.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_website_specification/item_website_specification.py#L10-L10) `<module>`; [item_website_specification.json L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_website_specification/item_website_specification.json#L13-L20) `<module>`; [item_website_specification.json L21–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_website_specification/item_website_specification.json#L21-L28) `<module>`

---

<a id="e-stk-item-406"></a>

### E-STK-ITEM-406 · Manufacturer identity

`data-model` · trigger `validate` · applies to Manufacturer · confidence high

The Manufacturer record is a standalone document and has no submission stage. The naming field is `short_name`. Metadata permits renaming.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [manufacturer.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.py#L9-L9) `<module>`; [manufacturer.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L5-L5) `<module>`; [manufacturer.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L4-L4) `<module>`; [manufacturer.json L94–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L94-L94) `<module>`

---

<a id="e-stk-item-407"></a>

### E-STK-ITEM-407 · Manufacturer role grants

`permission` · trigger `called-by:has_permission` · applies to Manufacturer · confidence high

For Manufacturer, the configured grants for Stock Manager are create, delete, email, export, print, read, report, share, write at permission level 0. For Manufacturer, the configured grants for Stock User are email, export, print, read, report, share at permission level 0. For Manufacturer, the configured grants for Accounts Manager, Accounts User are select at permission level 0.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [manufacturer.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.py#L9-L9) `<module>`; [manufacturer.json L96–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L96-L126) `<module>`

---

<a id="e-stk-item-408"></a>

### E-STK-ITEM-408 · Manufacturer fields beginning with short_name

`data-model` · trigger `validate` · applies to Manufacturer · confidence high

The data field `short_name` is required. Its metadata marks it as unique. The data field `full_name` is optional. The data field `website` is optional. The link field `country` is optional and refers to Country. The attach image field `logo` is optional.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [manufacturer.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.py#L9-L9) `<module>`; [manufacturer.json L26–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L26-L33) `<module>`; [manufacturer.json L34–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L34-L39) `<module>`; [manufacturer.json L40–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L40-L44) `<module>`; [manufacturer.json L45–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L45-L50) `<module>`; [manufacturer.json L51–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L51-L55) `<module>`

---

<a id="e-stk-item-409"></a>

### E-STK-ITEM-409 · Manufacturer fields beginning with notes

`data-model` · trigger `validate` · applies to Manufacturer · confidence high

The small text field `notes` is optional. The section break field `address_contacts` is optional. Display depends on not `doc.__islocal`.

**Conditions**

- The section break field `address_contacts` is optional. Display depends on not `doc.__islocal`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [manufacturer.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.py#L9-L9) `<module>`; [manufacturer.json L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L56-L60) `<module>`; [manufacturer.json L61–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/manufacturer/manufacturer.json#L61-L67) `<module>`

---

<a id="e-stk-item-410"></a>

### E-STK-ITEM-410 · Price List identity

`data-model` · trigger `validate` · applies to Price List · confidence high

The Price List record is a standalone document and has no submission stage. The naming field is `price_list_name`. Metadata permits renaming.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [price_list.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L24-L24) `<module>`; [price_list.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L5-L5) `<module>`; [price_list.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L4-L4) `<module>`; [price_list.json L93–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L93-L93) `<module>`

---

<a id="e-stk-item-411"></a>

### E-STK-ITEM-411 · Price List role grants

`permission` · trigger `called-by:has_permission` · applies to Price List · confidence high

For Price List, the configured grants for Sales User, Purchase User are read, report at permission level 0. For Price List, the configured grants for Sales Master Manager are create, delete, export, import, read, report, share, write at permission level 0. For Price List, the configured grants for Purchase Master Manager are create, delete, read, report, share, write at permission level 0. For Price List, the configured grants for Manufacturing User are read at permission level 0. For Price List, the configured grants for Accounts Manager, Accounts User, Delivery Manager, Delivery User, Maintenance Manager, Maintenance User, Stock Manager, Website Manager are select at permission level 0.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [price_list.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L24-L24) `<module>`; [price_list.json L96–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L96-L163) `<module>`

---

<a id="e-stk-item-412"></a>

### E-STK-ITEM-412 · Price List fields beginning with enabled

`data-model` · trigger `validate` · applies to Price List · confidence high

The check field `enabled` is optional with default `1`. The data field `price_list_name` is required. Its metadata marks it as unique. The link field `currency` is required and refers to Currency. The check field `buying` is optional with default `0`. The check field `selling` is optional with default `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [price_list.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L24-L24) `<module>`; [price_list.json L24–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L24-L29) `<module>`; [price_list.json L34–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L34-L43) `<module>`; [price_list.json L44–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L44-L52) `<module>`; [price_list.json L53–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L53-L60) `<module>`; [price_list.json L61–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L61-L68) `<module>`

---

<a id="e-stk-item-413"></a>

### E-STK-ITEM-413 · Price List fields beginning with price_not_uom_dependent

`data-model` · trigger `validate` · applies to Price List · confidence high

The check field `price_not_uom_dependent` is optional with default `0`. The table field `countries` is optional and refers to Price List Country.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [price_list.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L24-L24) `<module>`; [price_list.json L69–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L69-L74) `<module>`; [price_list.json L79–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.json#L79-L84) `<module>`

---

<a id="e-stk-item-414"></a>

### E-STK-ITEM-414 · Price List Country identity

`data-model` · trigger `validate` · applies to Price List Country · confidence high

The Price List Country record is a child row and has no submission stage. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [price_list_country.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list_country/price_list_country.py#L8-L8) `<module>`; [price_list_country.json L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list_country/price_list_country.json#L20-L20) `<module>`; [price_list_country.json L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list_country/price_list_country.json#L25-L25) `<module>`

---

<a id="e-stk-item-415"></a>

### E-STK-ITEM-415 · Price List Country fields beginning with country

`data-model` · trigger `validate` · applies to Price List Country · confidence high

The following field requirements apply to Price List Country. The link field `country` is required and refers to Country.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [price_list_country.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list_country/price_list_country.py#L8-L8) `<module>`; [price_list_country.json L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list_country/price_list_country.json#L11-L18) `<module>`

---

<a id="e-stk-item-416"></a>

### E-STK-ITEM-416 · Stock Settings identity

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

The Stock Settings record is a singleton and has no submission stage. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L598–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L598-L598) `<module>`; [stock_settings.json L603–603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L603-L603) `<module>`

---

<a id="e-stk-item-417"></a>

### E-STK-ITEM-417 · Stock Settings role grants

`permission` · trigger `called-by:has_permission` · applies to Stock Settings · confidence high

For Stock Settings, the configured grants for Stock Manager are create, email, print, read, share, write at permission level 0. For Stock Settings, the configured grants for Sales User are read at permission level 0.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L605–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L605-L619) `<module>`

---

<a id="e-stk-item-418"></a>

### E-STK-ITEM-418 · Stock Settings fields beginning with item_naming_by

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

The select field `item_naming_by` is optional and offers `Item Code`, `Naming Series` with default `Item Code`. The link field `item_group` is optional and refers to Item Group. The link field `stock_uom` is optional and refers to UOM. The select field `valuation_method` is optional and offers `FIFO`, `Moving Average`, `LIFO`, `Standard Cost`. The float field `over_delivery_receipt_allowance` is optional. Its metadata marks it as nonnegative.

**Settings**

- The select field `item_naming_by` is optional and offers `Item Code`, `Naming Series` with default `Item Code`.
- The link field `item_group` is optional and refers to Item Group.
- The link field `stock_uom` is optional and refers to UOM.
- The select field `valuation_method` is optional and offers `FIFO`, `Moving Average`, `LIFO`, `Standard Cost`.
- The float field `over_delivery_receipt_allowance` is optional. Its metadata marks it as nonnegative.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L91–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L91-L98) `<module>`; [stock_settings.json L99–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L99-L106) `<module>`; [stock_settings.json L107–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L107-L113) `<module>`; [stock_settings.json L118–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L118-L124) `<module>`; [stock_settings.json L125–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L125-L131) `<module>`

---

<a id="e-stk-item-419"></a>

### E-STK-ITEM-419 · Stock Settings fields beginning with action_if_quality_inspection_is_not_submitted

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

The select field `action_if_quality_inspection_is_not_submitted` is optional and offers `Stop`, `Warn` with default `Stop`. The check field `show_barcode_field` is optional with default `1`. The check field `clean_description_html` is optional with default `1`. The section break field `section_break_7` is optional. Display depends on `enable_serial_and_batch_no_for_item`. The check field `auto_insert_price_list_rate_if_missing` is optional with default `0`.

**Conditions**

- The section break field `section_break_7` is optional. Display depends on `enable_serial_and_batch_no_for_item`.

**Settings**

- The select field `action_if_quality_inspection_is_not_submitted` is optional and offers `Stop`, `Warn` with default `Stop`.
- The check field `show_barcode_field` is optional with default `1`.
- The check field `clean_description_html` is optional with default `1`.
- The section break field `section_break_7` is optional. Display depends on `enable_serial_and_batch_no_for_item`.
- The check field `auto_insert_price_list_rate_if_missing` is optional with default `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L132-L138) `<module>`; [stock_settings.json L139–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L139-L144) `<module>`; [stock_settings.json L145–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L145-L150) `<module>`; [stock_settings.json L151–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L151-L156) `<module>`; [stock_settings.json L157–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L157-L163) `<module>`

---

<a id="e-stk-item-420"></a>

### E-STK-ITEM-420 · Stock Settings fields beginning with allow_negative_stock

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

The check field `allow_negative_stock` is optional with default `0`. The check field `auto_indent` is optional with default `0`. The check field `reorder_email_notify` is optional with default `0`. The date field `stock_frozen_upto` is optional. The int field `stock_frozen_upto_days` is optional.

**Settings**

- The check field `allow_negative_stock` is optional with default `0`.
- The check field `auto_indent` is optional with default `0`.
- The check field `reorder_email_notify` is optional with default `0`.
- The date field `stock_frozen_upto` is optional.
- The int field `stock_frozen_upto_days` is optional.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L164–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L164-L171) `<module>`; [stock_settings.json L177–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L177-L183) `<module>`; [stock_settings.json L184–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L184-L190) `<module>`; [stock_settings.json L191–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L191-L196) `<module>`; [stock_settings.json L197–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L197-L202) `<module>`

---

<a id="e-stk-item-421"></a>

### E-STK-ITEM-421 · Stock Settings fields beginning with stock_auth_role

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

The link field `stock_auth_role` is optional and refers to Role. Display depends on (`doc.stock_frozen_upto` or `doc.stock_frozen_upto_days`). The check field `use_naming_series` is optional with default `0`. The data field `naming_series_prefix` is optional with default `BATCH-`. Display depends on `doc.use_naming_series` equals 1. The link field `role_allowed_to_create_edit_back_dated_transactions` is optional and refers to Role. The check field `disable_serial_no_and_batch_selector` is optional with default `0`.

**Conditions**

- The link field `stock_auth_role` is optional and refers to Role. Display depends on (`doc.stock_frozen_upto` or `doc.stock_frozen_upto_days`).
- The data field `naming_series_prefix` is optional with default `BATCH-`. Display depends on `doc.use_naming_series` equals 1.

**Settings**

- The link field `stock_auth_role` is optional and refers to Role. Display depends on (`doc.stock_frozen_upto` or `doc.stock_frozen_upto_days`).
- The check field `use_naming_series` is optional with default `0`.
- The data field `naming_series_prefix` is optional with default `BATCH-`. Display depends on `doc.use_naming_series` equals 1.
- The link field `role_allowed_to_create_edit_back_dated_transactions` is optional and refers to Role.
- The check field `disable_serial_no_and_batch_selector` is optional with default `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L203–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L203-L210) `<module>`; [stock_settings.json L211–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L211-L217) `<module>`; [stock_settings.json L218–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L218-L224) `<module>`; [stock_settings.json L225–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L225-L231) `<module>`; [stock_settings.json L241–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L241-L247) `<module>`

---

<a id="e-stk-item-422"></a>

### E-STK-ITEM-422 · Stock Settings fields beginning with role_allowed_to_over_deliver_receive

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

The link field `role_allowed_to_over_deliver_receive` is optional and refers to Role. The select field `action_if_quality_inspection_is_rejected` is optional and offers `Stop`, `Warn` with default `Stop`. The float field `mr_qty_allowance` is optional. Its metadata marks it as nonnegative. The check field `update_existing_price_list_rate` is optional with default `0`. Display depends on `auto_insert_price_list_rate_if_missing`. The check field `enable_stock_reservation` is optional with default `0`.

**Conditions**

- The check field `update_existing_price_list_rate` is optional with default `0`. Display depends on `auto_insert_price_list_rate_if_missing`.

**Settings**

- The link field `role_allowed_to_over_deliver_receive` is optional and refers to Role.
- The select field `action_if_quality_inspection_is_rejected` is optional and offers `Stop`, `Warn` with default `Stop`.
- The float field `mr_qty_allowance` is optional. Its metadata marks it as nonnegative.
- The check field `update_existing_price_list_rate` is optional with default `0`. Display depends on `auto_insert_price_list_rate_if_missing`.
- The check field `enable_stock_reservation` is optional with default `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L248-L254) `<module>`; [stock_settings.json L269–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L269-L275) `<module>`; [stock_settings.json L276–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L276-L282) `<module>`; [stock_settings.json L283–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L283-L289) `<module>`; [stock_settings.json L329–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L329-L335) `<module>`

---

<a id="e-stk-item-423"></a>

### E-STK-ITEM-423 · Stock Settings fields beginning with allow_partial_reservation

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

The check field `allow_partial_reservation` is optional with default `1`. Display depends on `doc.enable_stock_reservation`. The select field `pick_serial_and_batch_based_on` is required when `doc.enable_serial_and_batch_no_for_item` and `doc.auto_create_serial_and_batch_bundle_for_outward` and offers `FIFO`, `LIFO`, `Expiry` with default `FIFO`. Display depends on `doc.enable_serial_and_batch_no_for_item` and `doc.auto_create_serial_and_batch_bundle_for_outward`. The check field `auto_create_serial_and_batch_bundle_for_outward` is optional with default `1`. Display depends on `enable_serial_and_batch_no_for_item`. The check field `auto_reserve_serial_and_batch` is optional with default `1`. Display depends on `doc.enable_stock_reservation`. The check field `allow_to_edit_stock_uom_qty_for_sales` is optional with default `0`.

**Conditions**

- The check field `allow_partial_reservation` is optional with default `1`. Display depends on `doc.enable_stock_reservation`.
- The select field `pick_serial_and_batch_based_on` is required when `doc.enable_serial_and_batch_no_for_item` and `doc.auto_create_serial_and_batch_bundle_for_outward` and offers `FIFO`, `LIFO`, `Expiry` with default `FIFO`. Display depends on `doc.enable_serial_and_batch_no_for_item` and `doc.auto_create_serial_and_batch_bundle_for_outward`.
- The check field `auto_create_serial_and_batch_bundle_for_outward` is optional with default `1`. Display depends on `enable_serial_and_batch_no_for_item`.
- The check field `auto_reserve_serial_and_batch` is optional with default `1`. Display depends on `doc.enable_stock_reservation`.

**Settings**

- The check field `allow_partial_reservation` is optional with default `1`. Display depends on `doc.enable_stock_reservation`.
- The select field `pick_serial_and_batch_based_on` is required when `doc.enable_serial_and_batch_no_for_item` and `doc.auto_create_serial_and_batch_bundle_for_outward` and offers `FIFO`, `LIFO`, `Expiry` with default `FIFO`. Display depends on `doc.enable_serial_and_batch_no_for_item` and `doc.auto_create_serial_and_batch_bundle_for_outward`.
- The check field `auto_create_serial_and_batch_bundle_for_outward` is optional with default `1`. Display depends on `enable_serial_and_batch_no_for_item`.
- The check field `auto_reserve_serial_and_batch` is optional with default `1`. Display depends on `doc.enable_stock_reservation`.
- The check field `allow_to_edit_stock_uom_qty_for_sales` is optional with default `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L340–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L340-L347) `<module>`; [stock_settings.json L348–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L348-L356) `<module>`; [stock_settings.json L357–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L357-L363) `<module>`; [stock_settings.json L364–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L364-L371) `<module>`; [stock_settings.json L382–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L382-L388) `<module>`

---

<a id="e-stk-item-424"></a>

### E-STK-ITEM-424 · Stock Settings fields beginning with allow_to_edit_stock_uom_qty_for_purchase

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

The check field `allow_to_edit_stock_uom_qty_for_purchase` is optional with default `0`. The check field `allow_to_edit_stock_uom_qty_for_stock_entry` is optional with default `0`. The check field `auto_reserve_stock_for_sales_order_on_purchase` is optional with default `0`. Display depends on `doc.enable_stock_reservation`. The check field `use_serial_batch_fields` is optional with default `1`. The check field `do_not_update_serial_batch_on_creation_of_auto_bundle` is optional with default `1`. Display depends on `enable_serial_and_batch_no_for_item`.

**Conditions**

- The check field `auto_reserve_stock_for_sales_order_on_purchase` is optional with default `0`. Display depends on `doc.enable_stock_reservation`.
- The check field `do_not_update_serial_batch_on_creation_of_auto_bundle` is optional with default `1`. Display depends on `enable_serial_and_batch_no_for_item`.

**Settings**

- The check field `allow_to_edit_stock_uom_qty_for_purchase` is optional with default `0`.
- The check field `allow_to_edit_stock_uom_qty_for_stock_entry` is optional with default `0`.
- The check field `auto_reserve_stock_for_sales_order_on_purchase` is optional with default `0`. Display depends on `doc.enable_stock_reservation`.
- The check field `use_serial_batch_fields` is optional with default `1`.
- The check field `do_not_update_serial_batch_on_creation_of_auto_bundle` is optional with default `1`. Display depends on `enable_serial_and_batch_no_for_item`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L389–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L389-L395) `<module>`; [stock_settings.json L396–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L396-L402) `<module>`; [stock_settings.json L403–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L403-L410) `<module>`; [stock_settings.json L411–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L411-L417) `<module>`; [stock_settings.json L418–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L418-L425) `<module>`

---

<a id="e-stk-item-425"></a>

### E-STK-ITEM-425 · Stock Settings fields beginning with allow_internal_transfer_at_arms_length_price

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

The check field `allow_internal_transfer_at_arms_length_price` is optional with default `0`. The check field `do_not_use_batchwise_valuation` is optional with default `0`. The percent field `over_picking_allowance` is optional. Its metadata marks it as nonnegative. The check field `allow_existing_serial_no` is optional with default `1`. The check field `auto_reserve_stock` is optional with default `0`.

**Settings**

- The check field `allow_internal_transfer_at_arms_length_price` is optional with default `0`.
- The check field `do_not_use_batchwise_valuation` is optional with default `0`.
- The percent field `over_picking_allowance` is optional. Its metadata marks it as nonnegative.
- The check field `allow_existing_serial_no` is optional with default `1`.
- The check field `auto_reserve_stock` is optional with default `0`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L426–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L426-L432) `<module>`; [stock_settings.json L433–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L433-L439) `<module>`; [stock_settings.json L440–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L440-L446) `<module>`; [stock_settings.json L447–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L447-L452) `<module>`; [stock_settings.json L453–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L453-L459) `<module>`

---

<a id="e-stk-item-426"></a>

### E-STK-ITEM-426 · Stock Settings fields beginning with set_serial_and_batch_bundle_naming_based_on_naming_series

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

The check field `set_serial_and_batch_bundle_naming_based_on_naming_series` is optional with default `0`. Display depends on `enable_serial_and_batch_no_for_item`. The section break field `section_break_gnhq` is optional. Display depends on `enable_serial_and_batch_no_for_item`. The check field `allow_uom_with_conversion_rate_defined_in_item` is optional with default `0`. The check field `allow_to_make_quality_inspection_after_purchase_or_delivery` is optional with default `0`. The select field `update_price_list_based_on` is required when `doc.auto_insert_price_list_rate_if_missing` and offers `Rate`, `Price List Rate` with default `Rate`. Display depends on `doc.auto_insert_price_list_rate_if_missing`.

**Conditions**

- The check field `set_serial_and_batch_bundle_naming_based_on_naming_series` is optional with default `0`. Display depends on `enable_serial_and_batch_no_for_item`.
- The section break field `section_break_gnhq` is optional. Display depends on `enable_serial_and_batch_no_for_item`.
- The select field `update_price_list_based_on` is required when `doc.auto_insert_price_list_rate_if_missing` and offers `Rate`, `Price List Rate` with default `Rate`. Display depends on `doc.auto_insert_price_list_rate_if_missing`.

**Settings**

- The check field `set_serial_and_batch_bundle_naming_based_on_naming_series` is optional with default `0`. Display depends on `enable_serial_and_batch_no_for_item`.
- The section break field `section_break_gnhq` is optional. Display depends on `enable_serial_and_batch_no_for_item`.
- The check field `allow_uom_with_conversion_rate_defined_in_item` is optional with default `0`.
- The check field `allow_to_make_quality_inspection_after_purchase_or_delivery` is optional with default `0`.
- The select field `update_price_list_based_on` is required when `doc.auto_insert_price_list_rate_if_missing` and offers `Rate`, `Price List Rate` with default `Rate`. Display depends on `doc.auto_insert_price_list_rate_if_missing`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L460–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L460-L466) `<module>`; [stock_settings.json L467–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L467-L472) `<module>`; [stock_settings.json L473–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L473-L479) `<module>`; [stock_settings.json L485–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L485-L490) `<module>`; [stock_settings.json L491–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L491-L499) `<module>`

---

<a id="e-stk-item-427"></a>

### E-STK-ITEM-427 · Stock Settings fields beginning with validate_material_transfer_warehouses

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

The check field `validate_material_transfer_warehouses` is optional with default `0`. The check field `allow_negative_stock_for_batch` is optional with default `0`. The check field `enable_serial_and_batch_no_for_item` is optional with default `0`. The small text field `naming_series_details` is optional. Its metadata marks it as read-only, hidden. The small text field `naming_series_preview` is optional. Its metadata marks it as read-only, hidden.

**Settings**

- The check field `validate_material_transfer_warehouses` is optional with default `0`.
- The check field `allow_negative_stock_for_batch` is optional with default `0`.
- The check field `enable_serial_and_batch_no_for_item` is optional with default `0`.
- The small text field `naming_series_details` is optional. Its metadata marks it as read-only, hidden.
- The small text field `naming_series_preview` is optional. Its metadata marks it as read-only, hidden.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L500–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L500-L506) `<module>`; [stock_settings.json L507–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L507-L513) `<module>`; [stock_settings.json L514–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L514-L519) `<module>`; [stock_settings.json L530–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L530-L537) `<module>`; [stock_settings.json L563–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L563-L570) `<module>`

---

<a id="e-stk-item-428"></a>

### E-STK-ITEM-428 · Stock Settings fields beginning with auto_map_raw_materials_to_finished_goods

`data-model` · trigger `validate` · applies to Stock Settings · confidence high

The check field `auto_map_raw_materials_to_finished_goods` is optional with default `0`. Display depends on `enable_serial_and_batch_no_for_item`.

**Conditions**

- The check field `auto_map_raw_materials_to_finished_goods` is optional with default `0`. Display depends on `enable_serial_and_batch_no_for_item`.

**Settings**

- The check field `auto_map_raw_materials_to_finished_goods` is optional with default `0`. Display depends on `enable_serial_and_batch_no_for_item`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [stock_settings.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L19-L19) `<module>`; [stock_settings.json L585–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L585-L593) `<module>`

---

<a id="e-stk-item-429"></a>

### E-STK-ITEM-429 · UOM Category identity

`data-model` · trigger `validate` · applies to UOM Category · confidence high

The UOM Category record is a standalone document and has no submission stage. The naming field is `category_name`. Metadata permits renaming.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [uom_category.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.py#L8-L8) `<module>`; [uom_category.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.json#L4-L4) `<module>`; [uom_category.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.json#L3-L3) `<module>`; [uom_category.json L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.json#L28-L28) `<module>`

---

<a id="e-stk-item-430"></a>

### E-STK-ITEM-430 · UOM Category role grants

`permission` · trigger `called-by:has_permission` · applies to UOM Category · confidence high

For UOM Category, the configured grants for Item Manager are create, delete, email, export, print, read, report, share, write at permission level 0. For UOM Category, the configured grants for Stock Manager, Stock User, Sales User, Sales Manager are email, export, print, read, report, share at permission level 0.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [uom_category.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.py#L8-L8) `<module>`; [uom_category.json L30–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.json#L30-L79) `<module>`

---

<a id="e-stk-item-431"></a>

### E-STK-ITEM-431 · UOM Category fields beginning with category_name

`data-model` · trigger `validate` · applies to UOM Category · confidence high

The data field `category_name` is required. Its metadata marks it as unique.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [uom_category.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.py#L8-L8) `<module>`; [uom_category.json L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_category/uom_category.json#L14-L21) `<module>`

---

<a id="e-stk-item-432"></a>

### E-STK-ITEM-432 · UOM Conversion Detail identity

`data-model` · trigger `validate` · applies to UOM Conversion Detail · confidence high

The UOM Conversion Detail record is a child row and has no submission stage. The framework assigns a random key. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [uom_conversion_detail.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_conversion_detail/uom_conversion_detail.py#L8-L8) `<module>`; [uom_conversion_detail.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_conversion_detail/uom_conversion_detail.json#L3-L3) `<module>`; [uom_conversion_detail.json L40–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_conversion_detail/uom_conversion_detail.json#L40-L40) `<module>`; [uom_conversion_detail.json L45–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_conversion_detail/uom_conversion_detail.json#L45-L45) `<module>`

---

<a id="e-stk-item-433"></a>

### E-STK-ITEM-433 · UOM Conversion Detail fields beginning with uom

`data-model` · trigger `validate` · applies to UOM Conversion Detail · confidence high

The link field `uom` is required and refers to UOM. The float field `conversion_factor` is optional. Its metadata marks it as nonnegative, at precision 9.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [uom_conversion_detail.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_conversion_detail/uom_conversion_detail.py#L8-L8) `<module>`; [uom_conversion_detail.json L14–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_conversion_detail/uom_conversion_detail.json#L14-L23) `<module>`; [uom_conversion_detail.json L24–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/uom_conversion_detail/uom_conversion_detail.json#L24-L33) `<module>`

---

<a id="e-stk-item-434"></a>

### E-STK-ITEM-434 · Variant Field identity

`data-model` · trigger `validate` · applies to Variant Field · confidence high

The Variant Field record is a child row and has no submission stage. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [variant_field.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/variant_field/variant_field.py#L8-L8) `<module>`; [variant_field.json L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/variant_field/variant_field.json#L19-L19) `<module>`; [variant_field.json L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/variant_field/variant_field.json#L24-L24) `<module>`

---

<a id="e-stk-item-435"></a>

### E-STK-ITEM-435 · Variant Field fields beginning with field_name

`data-model` · trigger `validate` · applies to Variant Field · confidence high

The following field requirements apply to Variant Field. The autocomplete field `field_name` is required.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [variant_field.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/variant_field/variant_field.py#L8-L8) `<module>`; [variant_field.json L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/variant_field/variant_field.json#L11-L17) `<module>`

---

<a id="e-stk-item-436"></a>

### E-STK-ITEM-436 · Warehouse identity

`data-model` · trigger `validate` · applies to Warehouse · confidence high

The Warehouse record belongs to a tree and has no submission stage. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L20-L20) `<module>`; [warehouse.json L297–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L297-L297) `<module>`; [warehouse.json L292–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L292-L292) `<module>`; [warehouse.json L298–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L298-L298) `<module>`

---

<a id="e-stk-item-437"></a>

### E-STK-ITEM-437 · Warehouse role grants

`permission` · trigger `called-by:has_permission` · applies to Warehouse · confidence high

For Warehouse, the configured grants for Item Manager are create, delete, email, export, import, print, read, report, share, write at permission level 0. For Warehouse, the configured grants for Stock User, Stock Manager, Sales User, Purchase User, Accounts User are email, print, read, report at permission level 0. For Warehouse, the configured grants for Manufacturing User are read at permission level 0. For Warehouse, the configured grants for Delivery Manager, Delivery User, HR Manager, Maintenance Manager, Maintenance User, Quality Manager, Website Manager are select at permission level 0.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L20-L20) `<module>`; [warehouse.json L300–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L300-L381) `<module>`

---

<a id="e-stk-item-438"></a>

### E-STK-ITEM-438 · Warehouse fields beginning with warehouse_name

`data-model` · trigger `validate` · applies to Warehouse · confidence high

The data field `warehouse_name` is required. The check field `is_group` is optional with default `0`. The link field `company` is required and refers to Company. Editing is locked when not `doc.__islocal`. The check field `disabled` is optional with default `0`. Its metadata marks it as hidden. The link field `account` is optional and refers to Account.

**Conditions**

- The link field `company` is required and refers to Company. Editing is locked when not `doc.__islocal`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L20-L20) `<module>`; [warehouse.json L55–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L55-L62) `<module>`; [warehouse.json L63–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L63-L71) `<module>`; [warehouse.json L72–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L72-L85) `<module>`; [warehouse.json L86–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L86-L92) `<module>`; [warehouse.json L97–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L97-L104) `<module>`

---

<a id="e-stk-item-439"></a>

### E-STK-ITEM-439 · Warehouse fields beginning with address_and_contact

`data-model` · trigger `validate` · applies to Warehouse · confidence high

The section break field `address_and_contact` is optional. Display depends on not `doc.__islocal`. The data field `email_id` is optional. Its metadata marks it as hidden. The data field `phone_no` is optional and uses `Phone`. The data field `mobile_no` is optional and uses `Phone`. The data field `address_line_1` is optional.

**Conditions**

- The section break field `address_and_contact` is optional. Display depends on not `doc.__islocal`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L20-L20) `<module>`; [warehouse.json L105–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L105-L110) `<module>`; [warehouse.json L131–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L131-L138) `<module>`; [warehouse.json L139–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L139-L146) `<module>`; [warehouse.json L147–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L147-L154) `<module>`; [warehouse.json L160–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L160-L166) `<module>`

---

<a id="e-stk-item-440"></a>

### E-STK-ITEM-440 · Warehouse fields beginning with address_line_2

`data-model` · trigger `validate` · applies to Warehouse · confidence high

The data field `address_line_2` is optional. The data field `city` is optional. The data field `state` is optional. The data field `pin` is optional. The link field `parent_warehouse` is optional and refers to Warehouse.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L20-L20) `<module>`; [warehouse.json L167–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L167-L173) `<module>`; [warehouse.json L174–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L174-L180) `<module>`; [warehouse.json L181–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L181-L187) `<module>`; [warehouse.json L188–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L188-L194) `<module>`; [warehouse.json L201–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L201-L210) `<module>`

---

<a id="e-stk-item-441"></a>

### E-STK-ITEM-441 · Warehouse fields beginning with lft

`data-model` · trigger `validate` · applies to Warehouse · confidence high

The int field `lft` is optional. Its metadata marks it as read-only, hidden. The int field `rgt` is optional. Its metadata marks it as read-only, hidden. The link field `old_parent` is optional and refers to Warehouse. Its metadata marks it as read-only, hidden. The link field `warehouse_type` is optional and refers to Warehouse Type. Display depends on (not `doc.is_group`). The link field `default_in_transit_warehouse` is optional and refers to Warehouse. Display depends on `doc.warehouse_type` differs from 'Transit'.

**Conditions**

- The link field `warehouse_type` is optional and refers to Warehouse Type. Display depends on (not `doc.is_group`).
- The link field `default_in_transit_warehouse` is optional and refers to Warehouse. Display depends on `doc.warehouse_type` differs from 'Transit'.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L20-L20) `<module>`; [warehouse.json L211–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L211-L217) `<module>`; [warehouse.json L218–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L218-L224) `<module>`; [warehouse.json L225–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L225-L233) `<module>`; [warehouse.json L234–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L234-L241) `<module>`; [warehouse.json L246–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L246-L253) `<module>`

---

<a id="e-stk-item-442"></a>

### E-STK-ITEM-442 · Warehouse fields beginning with is_rejected_warehouse

`data-model` · trigger `validate` · applies to Warehouse · confidence high

The check field `is_rejected_warehouse` is optional with default `0`. The link field `customer` is optional and refers to Customer. Display depends on not `doc.disabled`.

**Conditions**

- The link field `customer` is optional and refers to Customer. Display depends on not `doc.disabled`.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L20-L20) `<module>`; [warehouse.json L264–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L264-L270) `<module>`; [warehouse.json L271–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.json#L271-L279) `<module>`

---

<a id="e-stk-item-443"></a>

### E-STK-ITEM-443 · Warehouse Type identity

`data-model` · trigger `validate` · applies to Warehouse Type · confidence high

The Warehouse Type record is a standalone document and has no submission stage. The user supplies the identifier. No rename flag is enabled.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse_type.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse_type/warehouse_type.py#L10-L10) `<module>`; [warehouse_type.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse_type/warehouse_type.json#L3-L3) `<module>`; [warehouse_type.json L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse_type/warehouse_type.json#L23-L23) `<module>`

---

<a id="e-stk-item-444"></a>

### E-STK-ITEM-444 · Warehouse Type role grants

`permission` · trigger `called-by:has_permission` · applies to Warehouse Type · confidence high

For Warehouse Type, the configured grants for System Manager, Item Manager, Stock Manager are create, delete, email, export, print, read, report, share, write at permission level 0. For Warehouse Type, the configured grants for Sales User, Stock User, Purchase User, Accounts User, Manufacturing User are email, export, print, read, report, share at permission level 0.

**Porting notes**

- Apply the document metadata before controller-specific overrides.

**Evidence** [warehouse_type.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse_type/warehouse_type.py#L10-L10) `<module>`; [warehouse_type.json L25–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse_type/warehouse_type.json#L25-L107) `<module>`

---

<a id="e-stk-item-445"></a>

### E-STK-ITEM-445 · Warehouse Type fields beginning with description

`data-model` · trigger `validate` · applies to Warehouse Type · confidence high

The following field requirements apply to Warehouse Type. The small text field `description` is optional.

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

### E-STK-ITEM-449 · Pricing endpoint scope

`permission` · trigger `api:erpnext.stock.get_item_details.get_item_details` · applies to all transactions · confidence high

Reject types outside Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Material Request, BOM, Request for Quotation and Opportunity. Require transaction permission at record level for an existing string name, otherwise type level. Clear supplied direction. Require select permission on any existing customer and supplier before checking lists.

**Conditions**

- Reject types outside Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Material Request, BOM, Request for Quotation and Opportunity.
- Require transaction permission at record level for an existing string name, otherwise type level.
- Require select permission on any existing customer and supplier before checking lists.

**Steps**

1. Reject types outside Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Material Request, BOM, Request for Quotation and Opportunity.
2. Require transaction permission at record level for an existing string name, otherwise type level.
3. Clear supplied direction.
4. Require select permission on any existing customer and supplier before checking lists.

**Refused when**

- Reject types outside Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Material Request, BOM, Request for Quotation and Opportunity.
- Require transaction permission at record level for an existing string name, otherwise type level. If access is missing, deny the operation with a permission error.
- Require select permission on any existing customer and supplier before checking lists. If access is missing, deny the operation with a permission error.

**Edge cases**

- Require transaction permission at record level for an existing string name, otherwise type level.

**Evidence** [get_item_details.py L89–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L89-L101) `get_item_details`; [get_item_details.py L1998–2000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1998-L2000) `apply_price_list`; [get_item_details.py L1589–1592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1589-L1592) `get_batch_based_item_price`; [get_item_details.py L2212–2214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2212-L2214) `get_blanket_order_details`; [pricing_rule.py L17–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L17-L36) `<module>`; [pricing_rule.py L921–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L921-L937) `validate_pricing_context`; [pricing_rule.py L940–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L940-L944) `validate_pricing_parties`

---

<a id="e-stk-item-450"></a>

### E-STK-ITEM-450 · Context price list access

`permission` · trigger `api:erpnext.stock.get_item_details.get_item_details` · applies to all transactions · confidence high

Skip BOM. Prefer selling side if metadata includes a selling list, then buying if it has a buying list. Check all distinct nonempty explicit, selling and buying lists. Reject a missing side or a list lacking the required direction unless the corresponding customer or supplier is internal or the list and party match a readable submitted source of the same type for a return. The return exception requires a string source reference and return link metadata.

**Conditions**

- Skip BOM.
- Prefer selling side if metadata includes a selling list, then buying if it has a buying list.
- Reject a missing side or a list lacking the required direction unless the corresponding customer or supplier is internal or the list and party match a readable submitted source of the same type for a return.
- The return exception requires a string source reference and return link metadata.
- Check all distinct nonempty explicit, selling and buying lists.

**Steps**

1. Skip BOM.
2. Prefer selling side if metadata includes a selling list, then buying if it has a buying list.
3. Check all distinct nonempty explicit, selling and buying lists.
4. Reject a missing side or a list lacking the required direction unless the corresponding customer or supplier is internal or the list and party match a readable submitted source of the same type for a return.
5. The return exception requires a string source reference and return link metadata.

**Refused when**

- Reject a missing side or a list lacking the required direction unless the corresponding customer or supplier is internal or the list and party match a readable submitted source of the same type for a return.

**Edge cases**

- Reject a missing side or a list lacking the required direction unless the corresponding customer or supplier is internal or the list and party match a readable submitted source of the same type for a return.

**Evidence** [get_item_details.py L95–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L95-L96) `get_item_details`; [pricing_rule.py L947–963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L947-L963) `validate_pricing_price_lists`; [pricing_rule.py L966–979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L966-L979) `fits_price_list_side`; [pricing_rule.py L982–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L982-L1003) `is_return_against_price_list`

---

<a id="e-stk-item-451"></a>

### E-STK-ITEM-451 · Pricing direction

`defaulting` · trigger `called-by:_preprocess_ctx` · applies to all transactions · confidence high

Preserve a valid buying or selling direction. Use selling for Opportunity, Quotation, Sales Order, Delivery Note and Sales Invoice and buying for Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. For remaining types use selling with a customer, buying otherwise.

**Conditions**

- Use selling for Opportunity, Quotation, Sales Order, Delivery Note and Sales Invoice and buying for Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice.
- For remaining types use selling with a customer, buying otherwise.

**Steps**

1. Preserve a valid buying or selling direction.
2. Use selling for Opportunity, Quotation, Sales Order, Delivery Note and Sales Invoice and buying for Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice.
3. For remaining types use selling with a customer, buying otherwise.

**Edge cases**

- For remaining types use selling with a customer, buying otherwise.

**Evidence** [get_item_details.py L75–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L75-L84) `_preprocess_ctx`; [pricing_rule.py L1006–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L1006-L1022) `set_transaction_type`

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

### E-STK-ITEM-453 · Reserved serial priority

`state` · trigger `called-by:set_serial_nos_for_outward` · applies to all transactions · confidence high

For outward selection filter serials by item and supplied warehouse or nonnull warehouse if unspecified. Prioritize in-stock reservations for the voucher, using the sales order row for linked deliveries and sales invoices. Exclude caller-ignored serials and filter specified batches to unexpired or undated batches. Fill any integer shortfall recursively with reservation picking disabled and all current reserved numbers excluded. Exclude other voucher and point of sale reservations from general candidates.

**Conditions**

- For outward selection filter serials by item and supplied warehouse or nonnull warehouse if unspecified.
- Prioritize in-stock reservations for the voucher, using the sales order row for linked deliveries and sales invoices.
- Fill any integer shortfall recursively with reservation picking disabled and all current reserved numbers excluded.

**Steps**

1. For outward selection filter serials by item and supplied warehouse or nonnull warehouse if unspecified.
2. Prioritize in-stock reservations for the voucher, using the sales order row for linked deliveries and sales invoices.
3. Exclude caller-ignored serials and filter specified batches to unexpired or undated batches.
4. Fill any integer shortfall recursively with reservation picking disabled and all current reserved numbers excluded.
5. Exclude other voucher and point of sale reservations from general candidates.

**Edge cases**

- Fill any integer shortfall recursively with reservation picking disabled and all current reserved numbers excluded.

**Evidence** [get_item_details.py L393–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L393-L403) `set_serial_nos_for_outward`; [serial_no.py L315–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L315-L325) `get_serial_nos_for_outward`; [serial_and_batch_bundle.py L3140–3208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3140-L3208) `get_available_serial_nos`; [serial_and_batch_bundle.py L3267–3276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3267-L3276) `get_reserved_serial_nos_in_stock`; [serial_and_batch_bundle.py L3279–3290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3279-L3290) `set_batch_filter`; [serial_and_batch_bundle.py L3372–3386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3372-L3386) `get_non_expired_batches`

---

<a id="e-stk-item-454"></a>

### E-STK-ITEM-454 · Serial ordering

`integration` · trigger `called-by:set_serial_nos_for_outward` · applies to all transactions · confidence high

Lock matching serial rows for update, limiting to integer requested quantity or 10000000 when zero. Use ascending creation then name by default and both descending for LIFO. For Expiry sort by batch expiry falling back to maintenance expiry then 9999-12-31, followed by creation and name ascending.

**Conditions**

- Lock matching serial rows for update, limiting to integer requested quantity or 10000000 when zero.
- Use ascending creation then name by default and both descending for LIFO.
- For Expiry sort by batch expiry falling back to maintenance expiry then 9999-12-31, followed by creation and name ascending.

**Steps**

1. Lock matching serial rows for update, limiting to integer requested quantity or 10000000 when zero.
2. Use ascending creation then name by default and both descending for LIFO.
3. For Expiry sort by batch expiry falling back to maintenance expiry then 9999-12-31, followed by creation and name ascending.

**Edge cases**

- Lock matching serial rows for update, limiting to integer requested quantity or 10000000 when zero.

**Evidence** [get_item_details.py L393–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L393-L403) `set_serial_nos_for_outward`; [serial_and_batch_bundle.py L3298–3347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3298-L3347) `get_serial_nos_based_on_filters`; [serial_and_batch_bundle.py L3140–3149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3140-L3149) `get_available_serial_nos`

---

<a id="e-stk-item-455"></a>

### E-STK-ITEM-455 · Available batch accumulation

`calculation` · trigger `called-by:get_batch_no_covering_qty` · applies to all transactions · confidence medium

For linked orders use distinct reserved batches and warehouses with submitted reservations and delivered quantity below reserved line quantity when present. Merge available and ledger quantities by batch and warehouse, appending missing ledger rows. Add signed point of sale and reservation adjustments only to existing rows, rounding each addition at ledger actual quantity precision. In expiry mode sort earliest first with absent dates treated as 9999-12-31. Keep only positive rounded balances and for zero requested quantity return all, accumulating repeated batch keys in encounter order.

**Conditions**

- For linked orders use distinct reserved batches and warehouses with submitted reservations and delivered quantity below reserved line quantity when present.
- Add signed point of sale and reservation adjustments only to existing rows, rounding each addition at ledger actual quantity precision.
- Keep only positive rounded balances and for zero requested quantity return all, accumulating repeated batch keys in encounter order.
- Merge available and ledger quantities by batch and warehouse, appending missing ledger rows.
- In expiry mode sort earliest first with absent dates treated as 9999-12-31.

**Steps**

1. For linked orders use distinct reserved batches and warehouses with submitted reservations and delivered quantity below reserved line quantity when present.
2. Merge available and ledger quantities by batch and warehouse, appending missing ledger rows.
3. Add signed point of sale and reservation adjustments only to existing rows, rounding each addition at ledger actual quantity precision.
4. In expiry mode sort earliest first with absent dates treated as 9999-12-31.
5. Keep only positive rounded balances and for zero requested quantity return all, accumulating repeated batch keys in encounter order.

**Edge cases**

- Merge available and ledger quantities by batch and warehouse, appending missing ledger rows.
- In expiry mode sort earliest first with absent dates treated as 9999-12-31.
- Keep only positive rounded balances and for zero requested quantity return all, accumulating repeated batch keys in encounter order.

**Open questions**

- How do separate legacy and bundle ledger queries eliminate overlapping movements?

**Formula**

Updated balance = round(existing quantity + signed adjustment, ledger precision).

**Evidence** [get_item_details.py L419–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L419-L430) `get_batch_no_covering_qty`; [batch.py L519–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L519-L541) `get_available_batches`; [serial_and_batch_bundle.py L3847–3913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3847-L3913) `get_auto_batch_nos`; [serial_and_batch_bundle.py L3944–3960](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3944-L3960) `get_batches_to_be_considered`; [serial_and_batch_bundle.py L4021–4035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4021-L4035) `update_available_batches`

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

### E-STK-ITEM-457 · Copying variant values

`state` · trigger `on_update` · applies to Item · confidence high

Copy required fields and configured Variant Field names plus variant basis. Exclude series, code, name, website publication, opening stock, template and valuation rate and for manufacturer basis also manufacturer and part. For saved variants with Item Variant Settings `allow_different_uom` exclude stock, purchase and sales units and conversions. Skip equal values, assign scalar values and rebuild tables with deep copies clearing populated child names. Set template link.

**Conditions**

- Copy required fields and configured Variant Field names plus variant basis.
- Exclude series, code, name, website publication, opening stock, template and valuation rate and for manufacturer basis also manufacturer and part.
- For saved variants with Item Variant Settings `allow_different_uom` exclude stock, purchase and sales units and conversions.
- Skip equal values, assign scalar values and rebuild tables with deep copies clearing populated child names.

**Steps**

1. Copy required fields and configured Variant Field names plus variant basis.
2. Exclude series, code, name, website publication, opening stock, template and valuation rate and for manufacturer basis also manufacturer and part.
3. For saved variants with Item Variant Settings `allow_different_uom` exclude stock, purchase and sales units and conversions.
4. Skip equal values, assign scalar values and rebuild tables with deep copies clearing populated child names.
5. Set template link.

**Settings**

- For saved variants with Item Variant Settings `allow_different_uom` exclude stock, purchase and sales units and conversions.

**Evidence** [item.py L1919–1926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1919-L1926) `update_variants`; [item_variant.py L503–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L503-L515) `copy_attributes_to_variant`; [item_variant.py L518–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L518-L536) `get_fields_excluded_from_variant_copy`; [item_variant.py L539–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L539-L552) `copy_field_to_variant`

**Tests cited** `TestItem.test_copy_fields_from_template_to_variants`, `TestItemVariantSettings.test_template_save_keeps_variant_uom_when_different_uom_allowed`, `TestItemVariantSettings.test_template_save_keeps_variant_default_uoms_when_different_uom_allowed`

---

<a id="e-stk-item-458"></a>

### E-STK-ITEM-458 · Variant description

`state` · trigger `on_update` · applies to Item · confidence high

Without description selection preserve populated variant descriptions and normalize an empty one to empty text. With selection and attribute basis and populated attributes build template description or empty text followed by one HTML division per attribute containing name and value. Replace only if the constructed description is absent as a substring.

**Conditions**

- Without description selection preserve populated variant descriptions and normalize an empty one to empty text.
- Replace only if the constructed description is absent as a substring.
- With selection and attribute basis and populated attributes build template description or empty text followed by one HTML division per attribute containing name and value.

**Steps**

1. Without description selection preserve populated variant descriptions and normalize an empty one to empty text.
2. With selection and attribute basis and populated attributes build template description or empty text followed by one HTML division per attribute containing name and value.
3. Replace only if the constructed description is absent as a substring.

**Edge cases**

- Without description selection preserve populated variant descriptions and normalize an empty one to empty text.
- With selection and attribute basis and populated attributes build template description or empty text followed by one HTML division per attribute containing name and value.
- Replace only if the constructed description is absent as a substring.

**Evidence** [item.py L1919–1926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1919-L1926) `update_variants`; [item_variant.py L555–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L555-L569) `set_variant_description`

---

<a id="e-stk-item-459"></a>

### E-STK-ITEM-459 · Exact variant lookup

`validation` · trigger `validate` · applies to Item · confidence high

Require permission to read the template. After ignoring the image option for the presence test reject an empty attribute mapping. For each supplied attribute query distinct parent codes matching any provided value and belonging to the template. Intersect these sets and exclude the current item. Return the first candidate with equal attribute count and matching translated names and stringified values for every argument, otherwise none.

**Conditions**

- Require permission to read the template.
- After ignoring the image option for the presence test reject an empty attribute mapping.
- For each supplied attribute query distinct parent codes matching any provided value and belonging to the template.
- Return the first candidate with equal attribute count and matching translated names and stringified values for every argument, otherwise none.

**Steps**

1. Require permission to read the template.
2. After ignoring the image option for the presence test reject an empty attribute mapping.
3. For each supplied attribute query distinct parent codes matching any provided value and belonging to the template.
4. Intersect these sets and exclude the current item.
5. Return the first candidate with equal attribute count and matching translated names and stringified values for every argument, otherwise none.

**Refused when**

- Require permission to read the template. If access is missing, deny the operation with a permission error.
- After ignoring the image option for the presence test reject an empty attribute mapping.

**Edge cases**

- After ignoring the image option for the presence test reject an empty attribute mapping.
- Return the first candidate with equal attribute count and matching translated names and stringified values for every argument, otherwise none.

**Evidence** [item.py L1219–1233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1219-L1233) `Item.validate_variant_attributes`; [item_variant.py L30–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L30-L60) `get_variant`; [item_variant.py L342–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L342-L361) `find_variant`; [product.py L118–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L118-L174) `get_item_codes_by_attributes`

**Tests cited** `TestItem.test_edited_variant_is_checked_for_duplicates_and_range`

---

<a id="e-stk-item-460"></a>

### E-STK-ITEM-460 · Numeric variant increments

`validation` · trigger `validate` · applies to Item · confidence high

Use lowercase attribute keys with numeric ranges cached per template from numeric variant attribute rows. Skip falsy values. Reject values unparseable as numbers after comma removal. Reject zero increment. Round the offset remainder using the larger length of value and increment text after the last decimal point with trailing zeroes stripped. Reject values outside inclusive bounds or with rounded remainder other than zero or the increment, reporting range and step.

**Conditions**

- Skip falsy values.
- Reject values unparseable as numbers after comma removal.
- Reject zero increment.
- Round the offset remainder using the larger length of value and increment text after the last decimal point with trailing zeroes stripped.
- Reject values outside inclusive bounds or with rounded remainder other than zero or the increment, reporting range and step.
- Use lowercase attribute keys with numeric ranges cached per template from numeric variant attribute rows.

**Steps**

1. Use lowercase attribute keys with numeric ranges cached per template from numeric variant attribute rows.
2. Skip falsy values.
3. Reject values unparseable as numbers after comma removal.
4. Reject zero increment.
5. Round the offset remainder using the larger length of value and increment text after the last decimal point with trailing zeroes stripped.
6. Reject values outside inclusive bounds or with rounded remainder other than zero or the increment, reporting range and step.

**Refused when**

- Reject values unparseable as numbers after comma removal.
- Reject zero increment.
- Reject values outside inclusive bounds or with rounded remainder other than zero or the increment, reporting range and step.

**Edge cases**

- Skip falsy values.
- Reject zero increment.
- Reject values outside inclusive bounds or with rounded remainder other than zero or the increment, reporting range and step.

**Formula**

Remainder = round((value − lower bound) modulo increment, derived precision).

**Evidence** [item.py L1239–1243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1239-L1243) `Item.validate_variant_attributes`; [item_variant.py L118–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L118-L137) `validate_item_variant_attributes`; [item_variant.py L140–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L140-L174) `validate_is_incremental`; [item_variant.py L320–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L320-L339) `get_attribute_values`

**Tests cited** `TestItem.test_numeric_range_is_read_per_template`, `TestItem.test_numeric_attribute_refuses_text`, `TestItem.test_edited_variant_is_checked_for_duplicates_and_range`

---

<a id="e-stk-item-461"></a>

### E-STK-ITEM-461 · Discrete attribute edits

`validation` · trigger `validate` · applies to Item · confidence high

Cache discrete values by lowercase attribute. Accept listed values or variant-side checks with Item Variant Settings `allow_rename_attribute_value` active. Otherwise reject invalid variant values naming attribute and item. When editing the master reject removing any still-used value even with renames enabled, suggesting enabling renames only when off.

**Conditions**

- Accept listed values or variant-side checks with Item Variant Settings `allow_rename_attribute_value` active.
- Otherwise reject invalid variant values naming attribute and item.
- When editing the master reject removing any still-used value even with renames enabled, suggesting enabling renames only when off.

**Steps**

1. Cache discrete values by lowercase attribute.
2. Accept listed values or variant-side checks with Item Variant Settings `allow_rename_attribute_value` active.
3. Otherwise reject invalid variant values naming attribute and item.
4. When editing the master reject removing any still-used value even with renames enabled, suggesting enabling renames only when off.

**Settings**

- Accept listed values or variant-side checks with Item Variant Settings `allow_rename_attribute_value` active.

**Refused when**

- Otherwise reject invalid variant values naming attribute and item.
- When editing the master reject removing any still-used value even with renames enabled, suggesting enabling renames only when off.

**Edge cases**

- Otherwise reject invalid variant values naming attribute and item.

**Evidence** [item.py L1239–1243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1239-L1243) `Item.validate_variant_attributes`; [item_attribute.py L80–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L80-L91) `ItemAttribute.validate_exising_items`; [item_variant.py L289–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L289-L317) `validate_item_attribute_value`; [item_variant.py L320–339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L320-L339) `get_attribute_values`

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

For nonnumeric attributes compare previous abbreviations by child name and map affected current values to old abbreviations. Load distinct affected parents. Skip items without a template reference and skip custom codes that differ from the reconstructed former code. Rename when the newly generated code is populated and different, overwriting even customized display names when the generated name differs.

**Conditions**

- For nonnumeric attributes compare previous abbreviations by child name and map affected current values to old abbreviations.
- Skip nontemplates without a template reference and skip custom codes that differ from the reconstructed former code.
- Rename when the newly generated code is populated and different, overwriting even customized display names when the generated name differs.
- Skip items without a template reference and skip custom codes that differ from the reconstructed former code.

**Steps**

1. For nonnumeric attributes compare previous abbreviations by child name and map affected current values to old abbreviations.
2. Load distinct affected parents.
3. Skip nontemplates without a template reference and skip custom codes that differ from the reconstructed former code.
4. Rename when the newly generated code is populated and different, overwriting even customized display names when the generated name differs.

**Evidence** [item_attribute.py L49–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_attribute/item_attribute.py#L49-L53) `ItemAttribute.on_update`; [item_variant.py L224–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L224-L240) `get_attribute_abbr_renames`; [item_variant.py L243–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L243-L261) `update_variant_item_codes_for_abbr_renames`; [item_variant.py L264–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L264-L286) `rename_variant_item_code`

**Tests cited** `TestItem.test_rename_attribute_abbr_updates_variant_item_code`, `TestItem.test_rename_attribute_abbr_updates_variant_item_name_from_template_name`, `TestItemAttribute.test_abbr_change_keeps_custom_variant_code`

---

<a id="e-stk-item-464"></a>

### E-STK-ITEM-464 · Manufacturer combination

`state` · trigger `called-by:get_variant` · applies to Item · confidence high

Require template access. For manufacturer basis and supplied manufacturer reuse one variant joined to that manufacturer and matching part, equating null with blank. Otherwise copy template fields and build a code from template, manufacturer and optional part separated by spaced hyphens, numbering collisions. Save ignoring mandatory checks. If the item lacks that manufacturer link save one with part ignoring mandatory and permission checks.

**Conditions**

- Require template access.
- For manufacturer basis and supplied manufacturer reuse one variant joined to that manufacturer and matching part, equating null with blank.
- If the item lacks that manufacturer link save one with part ignoring mandatory and permission checks.
- Otherwise copy template fields and build a code from template, manufacturer and optional part separated by spaced hyphens, numbering collisions.

**Steps**

1. Require template access.
2. For manufacturer basis and supplied manufacturer reuse one variant joined to that manufacturer and matching part, equating null with blank.
3. Otherwise copy template fields and build a code from template, manufacturer and optional part separated by spaced hyphens, numbering collisions.
4. Save ignoring mandatory checks.
5. If the item lacks that manufacturer link save one with part ignoring mandatory and permission checks.

**Refused when**

- Require template access. If access is missing, deny the operation with a permission error.

**Edge cases**

- For manufacturer basis and supplied manufacturer reuse one variant joined to that manufacturer and matching part, equating null with blank.
- Otherwise copy template fields and build a code from template, manufacturer and optional part separated by spaced hyphens, numbering collisions.

**Evidence** [item.js L963–996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L963-L996) `<module>`; [item_variant.py L46–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L46-L51) `get_variant`; [item_variant.py L63–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L63-L96) `make_variant_based_on_manufacturer`; [item_variant.py L99–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L99-L115) `get_manufacturer_variant`

**Tests cited** `TestItem.test_manufacturer_variant_is_reused`

---

<a id="e-stk-item-465"></a>

### E-STK-ITEM-465 · Bulk generation limit

`automation` · trigger `called-by:enqueue_multiple_variant_creation` · applies to Item · confidence high

Require Item creation access. Discard empty selections and reject no remaining choices. Reject a product of choice counts at least 600 even though the advice specifies 500. Below 10 process immediately, otherwise enqueue with immediate execution in tests. Expand combinations in key order with later choices varying fastest, skip existing variants, optionally copy available template image, save and count created variants.

**Conditions**

- Require Item creation access.
- Discard empty selections and reject no remaining choices.
- Reject a product of choice counts at least 600 even though the advice specifies 500.
- Expand combinations in key order with later choices varying fastest, skip existing variants, optionally copy available template image, save and count created variants.
- Below 10 process immediately, otherwise enqueue with immediate execution in tests.

**Steps**

1. Require Item creation access.
2. Discard empty selections and reject no remaining choices.
3. Reject a product of choice counts at least 600 even though the advice specifies 500.
4. Below 10 process immediately, otherwise enqueue with immediate execution in tests.
5. Expand combinations in key order with later choices varying fastest, skip existing variants, optionally copy available template image, save and count created variants.

**Refused when**

- Require Item creation access. If access is missing, deny the operation with a permission error.
- Discard empty selections and reject no remaining choices.
- Reject a product of choice counts at least 600 even though the advice specifies 500.

**Edge cases**

- Discard empty selections and reject no remaining choices.
- Below 10 process immediately, otherwise enqueue with immediate execution in tests.

**Evidence** [item.js L1165–1193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L1165-L1193) `<module>`; [item_variant.py L396–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L396-L425) `enqueue_multiple_variant_creation`; [item_variant.py L428–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L428-L445) `create_multiple_variants`; [item_variant.py L466–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L466-L500) `generate_keyed_value_combinations`

---

<a id="e-stk-item-466"></a>

### E-STK-ITEM-466 · Prepare single variant

`state` · trigger `called-by:create_variant` · applies to Item · confidence high

Require Item creation permission. Require template read permission. Build an unsaved attribute variant in template row order using truthy values by translated then original key. Copy template fields, optionally assign available template image, generate code and return the document.

**Conditions**

- Require Item creation permission.
- Require template read permission.

**Steps**

1. Require Item creation permission.
2. Require template read permission.
3. Build an unsaved attribute variant in template row order using truthy values by translated then original key.
4. Copy template fields, optionally assign available template image, generate code and return the document.

**Refused when**

- Require Item creation permission. If access is missing, deny the operation with a permission error.
- Require template read permission. If access is missing, deny the operation with a permission error.

**Evidence** [item.js L1347–1360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.js#L1347-L1360) `<module>`; [item_variant.py L365–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/item_variant.py#L365-L393) `create_variant`

**Tests cited** `TestItem.test_make_item_variant`

---

<a id="e-stk-item-467"></a>

### E-STK-ITEM-467 · Item links

`report` · trigger `report:Item` · applies to Item · confidence high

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

### E-STK-ITEM-468 · Warehouse tree maintenance

`state` · trigger `on_update` · applies to Warehouse · confidence high

Pass updates to the nested set framework using `parent_warehouse` as the parent field. The explicit tree refresh invokes nested set maintenance for this document.

**Conditions**

- The explicit tree refresh invokes nested set maintenance for this document.

**Evidence** [warehouse.py L218–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L218-L219) `Warehouse.on_update`; [warehouse.py L221–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L221-L222) `Warehouse.update_nsm_model`; [warehouse.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L20-L20) `<module>`; [warehouse.py L52–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L52-L52) `<module>`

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

- Reject each remaining empty required field with row index, field label and dimension name.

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

### E-STK-ITEM-472 · Record and user access failures

`permission` · trigger `called-by:require_user_permission` · applies to all transactions · confidence high

For the warehouse user check, convert the name to text and evaluate the session user's permissions on the loaded document. For an ordinary record permission request check the named document with the requested permission, defaulting to read. Both checks fail on empty converted names or missing records and restore the earlier message log after testing. A failed required check suppresses traceback and returns a permission error.

**Conditions**

- For the warehouse user check, convert the name to text and evaluate the session user's permissions on the loaded document.
- For an ordinary record permission request check the named document with the requested permission, defaulting to read.
- Both checks fail on empty converted names or missing records and restore the earlier message log after testing.
- A failed required check suppresses traceback and returns a permission error.

**Steps**

1. For the warehouse user check, convert the name to text and evaluate the session user's permissions on the loaded document.
2. For an ordinary record permission request check the named document with the requested permission, defaulting to read.
3. Both checks fail on empty converted names or missing records and restore the earlier message log after testing.
4. A failed required check suppresses traceback and returns a permission error.

**Refused when**

- A failed required check suppresses traceback and returns a permission error.

**Edge cases**

- Both checks fail on empty converted names or missing records and restore the earlier message log after testing.
- A failed required check suppresses traceback and returns a permission error.

**Evidence** [get_item_details.py L95–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L95-L101) `get_item_details`; [__init__.py L216–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L216-L227) `_is_permitted`; [__init__.py L230–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L230-L232) `require_permission`; [__init__.py L235–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L235-L237) `require_user_permission`; [__init__.py L240–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L240-L253) `_is_within_user_permissions`; [__init__.py L256–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L256-L258) `_refuse`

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

- Skip a reconciliation generated `via_item_standard_cost` and rows without a code or outside Standard Cost valuation.
- Without any submitted cost for the item and company reject a nonpositive floating opening rate and request an initial rate for that row.
- For truthy rates round each to its row valuation precision and reject disagreements within the item, naming the row and company-wide requirement.
- For each such rate with an existing cost, compare as floats against the rate effective on the posting date.
- When different, reject omitted warehouses with nonzero actual quantity for this item and company, listing the missing warehouses and suggesting a direct cost change.

**Steps**

1. Skip a reconciliation generated `via_item_standard_cost` and rows without a code or outside Standard Cost valuation.
2. Without any submitted cost for the item and company reject a nonpositive floating opening rate and request an initial rate for that row.
3. For truthy rates round each to its row valuation precision and reject disagreements within the item, naming the row and company-wide requirement.
4. For each such rate with an existing cost, compare as floats against the rate effective on the posting date.
5. When different, reject omitted warehouses with nonzero actual quantity for this item and company, listing the missing warehouses and suggesting a direct cost change.

**Refused when**

- Without any submitted cost for the item and company reject a nonpositive floating opening rate and request an initial rate for that row.
- For truthy rates round each to its row valuation precision and reject disagreements within the item, naming the row and company-wide requirement.
- When different, reject omitted warehouses with nonzero actual quantity for this item and company, listing the missing warehouses and suggesting a direct cost change.

**Edge cases**

- Without any submitted cost for the item and company reject a nonpositive floating opening rate and request an initial rate for that row.
- When different, reject omitted warehouses with nonzero actual quantity for this item and company, listing the missing warehouses and suggesting a direct cost change.

**Evidence** [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`; [item_standard_cost.py L368–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L368-L377) `has_item_standard_cost`; [stock_reconciliation.py L299–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L299-L340) `StockReconciliation.validate_standard_cost_items`; [stock_reconciliation.py L342–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L342-L362) `StockReconciliation.validate_rate_change_covers_stocked_warehouses`; [stock_reconciliation.py L1625–1637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1625-L1637) `get_stocked_warehouses`; [stock_reconciliation.py L1640–1641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1640-L1641) `is_standard_cost_item`

**Tests cited** `TestItemStandardCost.test_opening_reconciliation_requires_rate`, `TestItemStandardCost.test_reconciliation_rate_change_must_cover_all_stocked_warehouses`

---

<a id="e-stk-item-478"></a>

### E-STK-ITEM-478 · Reconciliation as cost origin

`state` · trigger `on_submit` · applies to Item Standard Cost, Stock Reconciliation · confidence high

Before preparing tracking bundles or posting stock, skip creation for a reconciliation marked `via_item_standard_cost`. Otherwise skip rows without item code, with nonstandard valuation, with zero floating rate or whose item already generated a cost. If a submitted cost exists, skip equal effective and incoming rates after rounding both to the row valuation precision. Insert and submit a cost for the item and company with effective date equal to posting date, row valuation as standard rate and this reconciliation as revaluation link.

**Conditions**

- Before preparing tracking bundles or posting stock, skip creation for a reconciliation marked `via_item_standard_cost`.
- Otherwise skip rows without item code, with nonstandard valuation, with zero floating rate or whose item already generated a cost.
- If a submitted cost exists, skip equal effective and incoming rates after rounding both to the row valuation precision.
- Insert and submit a cost for the item and company with effective date equal to posting date, row valuation as standard rate and this reconciliation as revaluation link.

**Steps**

1. Before preparing tracking bundles or posting stock, skip creation for a reconciliation marked `via_item_standard_cost`.
2. Otherwise skip rows without item code, with nonstandard valuation, with zero floating rate or whose item already generated a cost.
3. If a submitted cost exists, skip equal effective and incoming rates after rounding both to the row valuation precision.
4. Insert and submit a cost for the item and company with effective date equal to posting date, row valuation as standard rate and this reconciliation as revaluation link.

**Edge cases**

- Otherwise skip rows without item code, with nonstandard valuation, with zero floating rate or whose item already generated a cost.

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

- For ordinary reconciliation cancellation check reserved stock, reverse stock and general ledger activity, repost later entries and clean up automatically generated batches before processing linked costs.
- Otherwise set `from_source_reconciliation` and cancel the cost without cancelling its source again.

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
