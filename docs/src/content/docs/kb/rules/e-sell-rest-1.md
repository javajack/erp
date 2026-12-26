---
title: "E-SELL-REST: rules 001 to 120"
description: "Rule catalogue for Remaining selling documents and reports, part 1 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 3 for [Remaining selling documents and reports](/kb/trade/e-sell-rest/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-sell-rest-001"></a>

### E-SELL-REST-001 · Delivery Schedule Item fields

`data-model` · trigger `called-by:document type definition` · applies to Delivery Schedule Item · confidence high

A Delivery Schedule Item record holds one dated delivery of an item. Its fields are the item (`item_code`, link to Item), quantity (`qty`, decimal), unit conversion factor (`conversion_factor`, decimal shown with precision 9), stock quantity (`stock_qty`, decimal), delivery date (`delivery_date`), source sales order (`sales_order`, link to Sales Order, indexed), source order line (`sales_order_item`, free text key, indexed), warehouse (`warehouse`, link to Warehouse), unit (`uom`, link to UOM) and stock unit (`stock_uom`, link to UOM). Every one of these data fields is read-only in the form, and none is marked mandatory or has a default. Quantity, delivery date and unit are the columns shown in list view.

**Porting notes**

- The definition declares no expression that hides, requires or fetches a value; all values are expected to be written by server code.

**Evidence** [delivery_schedule_item.json L23–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/delivery_schedule_item/delivery_schedule_item.json#L23-L60) `<module>`; [delivery_schedule_item.json L61–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/delivery_schedule_item/delivery_schedule_item.json#L61-L105) `<module>`; [delivery_schedule_item.py L8–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/delivery_schedule_item/delivery_schedule_item.py#L8-L29) `DeliveryScheduleItem`

---

<a id="e-sell-rest-002"></a>

### E-SELL-REST-002 · Delivery Schedule Item is system-created and read-only for roles

`permission` · trigger `called-by:framework permission check` · applies to Delivery Schedule Item · confidence high

Delivery Schedule Item is a standalone document type (not a child table and not submittable) that users cannot create from the list view (`in_create` is set), although it may be renamed. System Manager, Sales Manager and Sales User each have read, report, export, print, email and share rights; no role in the definition has create, write or delete rights. The record title is the item code (`title_field`), and lists sort by creation, newest first.

**Evidence** [delivery_schedule_item.json L1–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/delivery_schedule_item/delivery_schedule_item.json#L1-L6) `<module>`; [delivery_schedule_item.json L107–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/delivery_schedule_item/delivery_schedule_item.json#L107-L150) `<module>`; [delivery_schedule_item.py L8–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/delivery_schedule_item/delivery_schedule_item.py#L8-L29) `DeliveryScheduleItem`

---

<a id="e-sell-rest-003"></a>

### E-SELL-REST-003 · Industry Type master

`data-model` · trigger `called-by:document type definition` · applies to Industry Type · confidence high

Industry Type is a setup master with a single field, the industry name (`industry`), which is mandatory and unique and also becomes the record identifier (`autoname` takes it from that field). Records can be bulk imported, renamed and created through the quick entry dialog, and the type is flagged so that its values are translated. It is neither submittable nor a tree.

**Evidence** [industry_type.json L1–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/industry_type/industry_type.json#L1-L33) `<module>`; [industry_type.json L62–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/industry_type/industry_type.json#L62-L68) `<module>`; [industry_type.py L8–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/industry_type/industry_type.py#L8-L20) `IndustryType`

---

<a id="e-sell-rest-004"></a>

### E-SELL-REST-004 · Industry Type permissions

`permission` · trigger `called-by:framework permission check` · applies to Industry Type · confidence high

Sales Manager and Sales Master Manager may create, read, write, share, print, email and report on Industry Type records. Sales User may only read, print, email and report. The definition grants delete to no role.

**Evidence** [industry_type.json L34–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/industry_type/industry_type.json#L34-L61) `<module>`; [industry_type.py L8–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/industry_type/industry_type.py#L8-L20) `IndustryType`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-005"></a>

### E-SELL-REST-005 · Party Specific Item fields

`data-model` · trigger `called-by:document type definition` · applies to Party Specific Item · confidence high

A Party Specific Item record restricts which items a party may be offered. It has four mandatory fields: the party type (`party_type`, one of Customer, Customer Group, Supplier or Supplier Group), the party (`party`, a link whose target document type is the chosen party type), the restriction basis (`restrict_based_on`, one of Item, Item Group or Brand) and the value (`based_on_value`, a link whose target document type is the chosen basis). There are no defaults, hidden fields or conditional expressions. The record title is the party (`title_field`), changes are tracked, and data import and bulk edit are allowed. The document type is neither submittable nor a tree.

**Edge cases**

- No naming rule is declared in the definition, so the record identifier is generated by the framework default.

**Evidence** [party_specific_item.json L1–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.json#L1-L9) `<module>`; [party_specific_item.json L11–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.json#L11-L54) `<module>`; [party_specific_item.json L76–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.json#L76-L84) `<module>`; [party_specific_item.py L16–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L16-L29) `PartySpecificItem`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-006"></a>

### E-SELL-REST-006 · Party Specific Item permissions

`permission` · trigger `called-by:framework permission check` · applies to Party Specific Item · confidence high

Only the System Manager role is granted rights on Party Specific Item in the definition: create, read, write, delete, share, export, print, email and report. Server code that needs the rules for other users therefore depends on either a permission-filtered list query or an explicit bypass, as described in the rules for the party rule queries.

**Evidence** [party_specific_item.json L63–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.json#L63-L75) `<module>`; [party_specific_item.py L16–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L16-L29) `PartySpecificItem`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-007"></a>

### E-SELL-REST-007 · SMS Center audience selection fields

`data-model` · trigger `called-by:document type definition` · applies to SMS Center · confidence high

SMS Center is a single (one record) tool document. The audience field `send_to` offers a blank value and the choices All Contact, All Customer Contact, All Supplier Contact, All Sales Partner Contact, All Lead (Open), All Employee (Active) and All Sales Person. Narrowing filters are shown only for the matching choice: `customer` for All Customer Contact, `supplier` for All Supplier Contact, `sales_partner` for All Sales Partner Contact, and both `department` and `branch` for All Employee (Active). None of these fields is mandatory or has a default.

**Evidence** [sms_center.json L23–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sms_center/sms_center.json#L23-L67) `<module>`; [sms_center.py L13–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sms_center/sms_center.py#L13-L41) `SMSCenter`

---

<a id="e-sell-rest-008"></a>

### E-SELL-REST-008 · SMS Center message, receiver list and buttons

`data-model` · trigger `called-by:document type definition` · applies to SMS Center · confidence high

The SMS Center message (`message`) is a mandatory long text field. The receiver list (`receiver_list`) is an editable code-style text field, and the character count (`total_characters`) and message count (`total_messages`) are read-only integers. Two buttons call server methods on the document: one builds the receiver list (`create_receiver_list`) and one sends the SMS (`send_sms`). The form carries help text saying that messages over 160 characters are split.

**Evidence** [sms_center.json L68–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sms_center/sms_center.json#L68-L108) `<module>`; [sms_center.py L13–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sms_center/sms_center.py#L13-L41) `SMSCenter`

---

<a id="e-sell-rest-009"></a>

### E-SELL-REST-009 · SMS Center document properties and permissions

`permission` · trigger `called-by:framework permission check` · applies to SMS Center · confidence high

SMS Center is a single record (`issingle`) whose definition is flagged read-only and copyable. Only System Manager has rights on it in the definition: create, read, write and share. Selling roles are not granted access by the definition.

**Evidence** [sms_center.json L109–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sms_center/sms_center.json#L109-L131) `<module>`; [sms_center.py L13–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sms_center/sms_center.py#L13-L41) `SMSCenter`

---

<a id="e-sell-rest-010"></a>

### E-SELL-REST-010 · Sales Partner Type master

`data-model` · trigger `called-by:document type definition` · applies to Sales Partner Type · confidence high

Sales Partner Type is a master with a single mandatory, unique field (`sales_partner_type`) that also serves as the record identifier. It supports quick entry and its values are flagged for translation. System Manager may create, read, write, delete, share, export, print, email and report; Sales Master Manager is granted only the select right, which allows picking a value in a link field. It is neither submittable nor a tree.

**Evidence** [sales_partner_type.json L1–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_partner_type/sales_partner_type.json#L1-L52) `<module>`; [sales_partner_type.py L8–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_partner_type/sales_partner_type.py#L8-L20) `SalesPartnerType`

---

<a id="e-sell-rest-011"></a>

### E-SELL-REST-011 · Sales Team child row: person, contact and contribution

`data-model` · trigger `called-by:document type definition` · applies to Sales Team · confidence high

Sales Team is a child table row that records one sales person's share in a parent document. The sales person (`sales_person`, link to Sales Person) is mandatory and indexed; the contact number (`contact_no`) is a hidden text field; the contribution percentage (`allocated_percentage`) is a decimal; and the contribution to net total (`allocated_amount`) is a read-only currency value expressed in the company default currency. All four fields may be changed after the parent document is submitted (`allow_on_submit`), and none declares a default or a fetch expression.

**Edge cases**

- The definition itself does not require the percentages of the rows to add up to any total; that check, if any, belongs to the parent document code.

**Evidence** [sales_team.json L17–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_team/sales_team.json#L17-L66) `<module>`; [sales_team.py L8–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_team/sales_team.py#L8-L29) `SalesTeam`

---

<a id="e-sell-rest-012"></a>

### E-SELL-REST-012 · Sales Team child row: commission and incentives

`data-model` · trigger `called-by:document type definition` · applies to Sales Team · confidence high

On each Sales Team row the commission rate (`commission_rate`) is read-only and is stored as a text value (field type Data), not as a number. The incentives amount (`incentives`) is an editable currency value in the company default currency. Both may be changed after the parent document is submitted.

**Porting notes**

- Because the commission rate is stored as text, any arithmetic on it must first convert it to a number; a port should use a numeric column.

**Evidence** [sales_team.json L67–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_team/sales_team.json#L67-L84) `<module>`; [sales_team.py L8–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_team/sales_team.py#L8-L29) `SalesTeam`

---

<a id="e-sell-rest-013"></a>

### E-SELL-REST-013 · Sales Team table properties

`data-model` · trigger `called-by:document type definition` · applies to Sales Team · confidence high

Sales Team is a child table (`istable`) with change tracking and quick entry enabled. It declares no role permissions of its own, so access follows the parent document.

**Evidence** [sales_team.json L86–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_team/sales_team.json#L86-L100) `<module>`; [sales_team.py L8–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_team/sales_team.py#L8-L29) `SalesTeam`

---

<a id="e-sell-rest-014"></a>

### E-SELL-REST-014 · Supplier Number At Customer child row

`data-model` · trigger `called-by:document type definition` · applies to Supplier Number At Customer · confidence medium

Supplier Number At Customer is a child table row holding the number under which one of our companies is registered as a supplier at a customer. It has two optional fields: the company (`company`, link to Company) and the supplier number (`supplier_number`, free text). Neither is unique or mandatory in the definition, and the table declares no permissions of its own. The child table may be renamed (`allow_rename`).

**Edge cases**

- The definition does not prevent two rows for the same company.

**Open questions**

- Which parent document embeds this table is not stated in these files.

**Evidence** [supplier_number_at_customer.json L13–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/supplier_number_at_customer/supplier_number_at_customer.json#L13-L42) `<module>`; [supplier_number_at_customer.py L8–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/supplier_number_at_customer/supplier_number_at_customer.py#L8-L24) `SupplierNumberAtCustomer`; [supplier_number_at_customer.json L1–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/supplier_number_at_customer/supplier_number_at_customer.json#L1-L6) `<module>`

---

<a id="e-sell-rest-015"></a>

### E-SELL-REST-015 · Selling Settings: customer naming and customer defaults

`defaulting` · trigger `called-by:document type definition` · applies to Selling Settings, Customer · confidence high

Selling Settings holds the site-wide customer defaults. Customer naming (`cust_master_name`) is a choice of Customer Name (the default), Naming Series or Auto Name. The default customer group (`customer_group`) links to Customer Group and offers only non-group nodes, the default territory (`territory`) links to Territory, and the default selling price list (`selling_price_list`) offers only price lists marked for selling. Apart from the naming choice none of these has a definition default, and none is mandatory.

**Evidence** [selling_settings.json L72–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L72-L104) `<module>`; [selling_settings.py L32–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L32-L75) `SellingSettings`

---

<a id="e-sell-rest-016"></a>

### E-SELL-REST-016 · Selling Settings: customer naming series controls

`data-model` · trigger `called-by:document type definition` · applies to Selling Settings · confidence high

Two helper fields support the Customer naming series: a button (`configure`) and a virtual, read-only text field (`naming_series_details`) that is not stored in the database. Both are hidden by definition and are revealed by the settings form script. A further HTML placeholder (`transaction_naming_html`) on the Document Naming tab holds a table of naming series for selling documents.

**Evidence** [selling_settings.json L418–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L418-L440) `<module>`; [selling_settings.py L32–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L32-L75) `SellingSettings`

---

<a id="e-sell-rest-017"></a>

### E-SELL-REST-017 · Selling Settings: order and delivery note requirements and sales data frequency

`data-model` · trigger `called-by:document type definition` · applies to Selling Settings, Sales Invoice, Delivery Note, Project, Company · confidence high

The settings `so_required` (is a Sales Order required before a Sales Invoice or Delivery Note) and `dn_required` (is a Delivery Note required before a Sales Invoice) each take No or Yes and declare no default. The setting `sales_update_frequency` states how often project progress and company sales figures are refreshed; it is mandatory, takes Monthly, Each Transaction or Daily, and defaults to Daily. Its help text says Daily refreshes nightly and Monthly on the first of each month.

**Edge cases**

- Neither requirement setting has a definition default, so it is blank until someone or some setup code sets it.

**Evidence** [selling_settings.json L109–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L109-L129) `<module>`; [selling_settings.py L32–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L32-L75) `SellingSettings`

---

<a id="e-sell-rest-018"></a>

### E-SELL-REST-018 · Selling Settings: keep the same rate across the sales cycle

`data-model` · trigger `called-by:document type definition` · applies to Selling Settings, Delivery Note, Sales Invoice · confidence high

The check `maintain_same_sales_rate` (default off) asks the system to warn or stop when an item rate is changed in a Delivery Note or Sales Invoice made from a Sales Order. When it is on, the action field `maintain_same_rate_action` is shown and mandatory; it takes Stop (the default) or Warn. A role that may override a stop (`role_to_override_stop_action`, link to Role) is shown only while the check is on and the action is Stop.

**Settings**

- Selling Settings `maintain_same_sales_rate`, `maintain_same_rate_action`, `role_to_override_stop_action`; enforcement is in transaction code outside this package.

**Evidence** [selling_settings.json L130–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L130-L137) `<module>`; [selling_settings.json L172–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L172-L187) `<module>`; [selling_settings.py L32–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L32-L75) `SellingSettings`

---

<a id="e-sell-rest-019"></a>

### E-SELL-REST-019 · Selling Settings: price and line entry controls

`data-model` · trigger `called-by:document type definition` · applies to Selling Settings, all selling transactions · confidence high

The following checks all default to off: `editable_price_list_rate` allows the price list rate to be edited in transactions; `allow_multiple_items` allows the same item to be added more than once in a transaction; `allow_against_multiple_purchase_orders` allows several Sales Orders against one customer purchase order; `validate_selling_price` blocks a selling price below the purchase or valuation rate; and `hide_tax_id` hides the customer tax identifier on sales transactions.

**Settings**

- These switches are read by transaction code outside this package except `hide_tax_id`, whose effect is applied when Selling Settings is saved.

**Evidence** [selling_settings.json L138–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L138-L171) `<module>`; [selling_settings.py L32–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L32-L75) `SellingSettings`

---

<a id="e-sell-rest-020"></a>

### E-SELL-REST-020 · Selling Settings: bundle pricing, discount accounting and negative rates

`data-model` · trigger `called-by:document type definition` · applies to Selling Settings, Sales Invoice, Product Bundle · confidence high

Three checks default to off. `editable_bundle_item_rates` makes the price of a product bundle be calculated from the rates of its packed child items and makes those child rates editable; its help text warns that a manually entered bundle rate is overwritten on save. `enable_discount_accounting` posts extra ledger entries for discounts to a separate discount account. `allow_negative_rates_for_items` permits negative item rates in sales transactions.

**Evidence** [selling_settings.json L205–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L205-L220) `<module>`; [selling_settings.json L235–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L235-L242) `<module>`; [selling_settings.py L32–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L32-L75) `SellingSettings`

---

<a id="e-sell-rest-021"></a>

### E-SELL-REST-021 · Selling Settings: quotation, return, delivery and costing switches

`data-model` · trigger `called-by:document type definition` · applies to Selling Settings, Quotation, Sales Order, Delivery Note · confidence high

The following checks default to off: `allow_sales_order_creation_for_expired_quotation` lets a Sales Order be made from a quotation past its validity date; `dont_reserve_sales_order_qty_on_sales_return` stops sales returns from reserving Sales Order stock again; `enable_cutoff_date_on_bulk_delivery_note_creation` offers a cut-off date when Delivery Notes are created in bulk from Sales Orders, after which only order lines with a delivery date on or before it are carried over; `set_zero_rate_for_expired_batch` sets the incoming rate to zero for stand-alone credit notes on an expired batch item; `fallback_to_default_price_list` takes prices from the default price list when the transaction price list has no item price.

**Edge cases**

- The help text of the cut-off switch speaks of the transaction date, but the code compares the delivery date of each order line (`delivery_date`).

**Evidence** [selling_settings.json L221–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L221-L234) `<module>`; [selling_settings.json L249–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L249-L255) `<module>`; [selling_settings.json L303–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L303-L322) `<module>`; [selling_settings.py L32–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L32-L75) `SellingSettings`; [sales_order.py L1550–1552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1550-L1552) `make_delivery_note`; [sales_order_list.js L106–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order_list.js#L106-L113) `<module>`

---

<a id="e-sell-rest-022"></a>

### E-SELL-REST-022 · Selling Settings: blanket order, zero quantity and subcontracting inward switches

`data-model` · trigger `called-by:document type definition` · applies to Selling Settings, Sales Order, Quotation, Blanket Order, Subcontracting Inward Order · confidence high

The blanket order allowance (`blanket_order_allowance`, decimal percentage, no default) is how far a party may be sold beyond the blanket order quantity. The checks `allow_zero_qty_in_sales_order` and `allow_zero_qty_in_quotation` (default off) permit lines with zero quantity, for example on rate contracts. `allow_delivery_of_overproduced_qty` (default off) lets the whole produced quantity be delivered against a Subcontracting Inward Order instead of only the ordered quantity, and `deliver_secondary_items` (default off) adds secondary items produced with a finished good to the Stock Entry that delivers it.

**Evidence** [selling_settings.json L243–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L243-L248) `<module>`; [selling_settings.json L261–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L261-L283) `<module>`; [selling_settings.json L342–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L342-L348) `<module>`; [selling_settings.py L32–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L32-L75) `SellingSettings`

---

<a id="e-sell-rest-023"></a>

### E-SELL-REST-023 · Selling Settings: commissions, UTM, legacy reactivity and proforma invoice

`data-model` · trigger `called-by:document type definition` · applies to Selling Settings, Proforma Invoice · confidence high

The checks `use_legacy_js_reactivity` (legacy client-side calculation), `enable_tracking_sales_commissions` (manage sales partner and sales team commissions), `enable_utm` (campaign tracking parameters on quotations, orders, invoices, leads and delivery notes) and `enable_proforma_invoice` (allow proforma invoices against a Sales Order) all default to off. Only when proforma invoices are enabled are the default proforma print format (`default_proforma_print_format`, link to Print Format) and the proforma email template (`proforma_email_template`, link to Email Template) shown; a blank template means the default text is sent.

**Evidence** [selling_settings.json L310–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L310-L315) `<module>`; [selling_settings.json L323–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L323-L341) `<module>`; [selling_settings.json L354–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L354-L376) `<module>`; [selling_settings.py L32–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L32-L75) `SellingSettings`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-024"></a>

### E-SELL-REST-024 · Selling Settings record properties and permissions

`permission` · trigger `called-by:framework permission check` · applies to Selling Settings · confidence high

Selling Settings is a single record (`issingle`) with change tracking turned on. System Manager and Sales Manager may each create, read, write, share, print and email it; no other role is granted access by the definition.

**Evidence** [selling_settings.json L441–478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L441-L478) `<module>`; [selling_settings.py L32–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L32-L75) `SellingSettings`

---

<a id="e-sell-rest-025"></a>

### E-SELL-REST-025 · Order document used to rank items per party type

`data-model` · trigger `called-by:module constant` · applies to Party Specific Item, Sales Order, Purchase Order · confidence high

Only two party types have an order history for item ranking and validation: a Customer uses Sales Order and a Supplier uses Purchase Order. Any party type missing from this mapping (including the group party types) is treated as not valid by the callers that consult it.

**Refused when**

- A call for a party type outside the mapping, or without a party, is refused with a message that a customer or supplier is required.

**Evidence** [party_specific_item.py L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L13-L13) `<module>`; [party_specific_item.py L192–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L192-L196) `validate_party`

---

<a id="e-sell-rest-026"></a>

### E-SELL-REST-026 · Documents and form sections affected by the UTM and commission switches

`data-model` · trigger `called-by:module constant` · applies to Selling Settings · confidence high

The UTM switch covers the document types Lead, Quotation, POS Invoice, POS Profile, Opportunity, Sales Order, Sales Invoice and Delivery Note (`UTM_DOCTYPES`). The commission switch covers two layout sections on each of four documents (`COMMISSION_SECTIONS`): Sales Invoice uses `commission_section` and `sales_team_section`; Sales Order and Delivery Note use `sales_team_section_break` and `section_break1`; POS Invoice uses `sales_team_section_break` and `section_break2`.

**Evidence** [selling_settings.py L13–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L13-L29) `<module>`

---

<a id="e-sell-rest-027"></a>

### E-SELL-REST-027 · Address And Contacts report: party link field map

`data-model` · trigger `report:Address And Contacts` · applies to Contact, Address · confidence high

The report defines which fields it reads for a contact and an address (`field_map`). Contacts contribute, in this order, `name`, `first_name`, `last_name`, `designation`, `phone`, `mobile_no`, `email_id` and `is_primary_contact`. Addresses contribute `name`, `address_line1`, `address_line2`, `pincode`, `city`, `state`, `country` and `is_primary_address`. The column order of the report follows this order.

**Evidence** [address_and_contacts.py L8–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/address_and_contacts/address_and_contacts.py#L8-L29) `<module>`

---

<a id="e-sell-rest-028"></a>

### E-SELL-REST-028 · Customers Without Any Sales Transactions: documents that count as sales

`data-model` · trigger `report:Customers Without Any Sales Transactions` · applies to Customer, Sales Invoice, Sales Order, Delivery Note, POS Invoice · confidence high

A customer is considered to have sales activity when it appears on any of Sales Invoice, Sales Order, Delivery Note or POS Invoice (`SALES_DOCTYPES`).

**Evidence** [customers_without_any_sales_transactions.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customers_without_any_sales_transactions/customers_without_any_sales_transactions.py#L10-L10) `<module>`

---

<a id="e-sell-rest-029"></a>

### E-SELL-REST-029 · Sales Order Analysis: fields summed when grouping

`data-model` · trigger `report:Sales Order Analysis` · applies to Sales Order · confidence medium

When rows of the Sales Order Analysis report are grouped, exactly these quantities and amounts are added up: `qty`, `delivered_qty`, `pending_qty`, `billed_qty`, `qty_to_bill`, `amount`, `delivered_qty_amount`, `billed_amount` and `pending_amount`. Other columns keep the value of the first row of the group; grouping by order additionally recalculates the delay (see [E-SELL-REST-201](/kb/rules/e-sell-rest-2/#e-sell-rest-201)).

**Evidence** [sales_order_analysis.py L200–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.py#L200-L210) `<module>`

---

<a id="e-sell-rest-030"></a>

### E-SELL-REST-030 · Sales Partner reports: allowed transaction types

`data-model` · trigger `report:Sales Partner Commission Summary` · applies to Sales Order, Sales Invoice, Delivery Note, POS Invoice · confidence high

The sales partner summary reports accept only Sales Order, Sales Invoice, Delivery Note or POS Invoice as the source document type (`SALES_TRANSACTION_DOCTYPES`).

**Evidence** [sales_partner_commission_summary.py L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.py#L13-L13) `<module>`

---

<a id="e-sell-rest-031"></a>

### E-SELL-REST-031 · Selling Settings form: customer naming series controls

`defaulting` · trigger `client` · applies to Selling Settings, Customer · confidence high

On form refresh and whenever the customer naming choice (`cust_master_name`) changes, the naming series text (`naming_series_details`) and the configure button (`configure`) are shown only when the choice is Naming Series. When shown, the current Customer series options are loaded into the text field. When the user switches away from Naming Series, the text field is cleared in the form. The configure button opens a naming series dialog for Customer and writes the returned options back into the text field.

**Evidence** [selling_settings.js L4–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.js#L4-L39) `<module>`

---

<a id="e-sell-rest-032"></a>

### E-SELL-REST-032 · Selling Settings form: naming table and price list rate default

`defaulting` · trigger `client` · applies to Selling Settings, Customer, Quotation, Sales Order, Sales Invoice, Delivery Note, Proforma Invoice · confidence high

The Document Naming tab lists the naming series of Customer, Quotation, Sales Order, Sales Invoice, Delivery Note and Proforma Invoice; Customer is left out unless customer naming is Naming Series. After the settings are saved, the browser session default for `editable_price_list_rate` is updated to the saved value so that open transaction forms follow it without a reload.

**Evidence** [selling_settings.js L41–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.js#L41-L61) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-033"></a>

### E-SELL-REST-033 · SMS message length and part count

`calculation` · trigger `client` · applies to SMS Center · confidence high

When the message is edited in the SMS Center form, the character count is set to the length of the message. The part count is 1 for up to 160 characters; above 160 it is the whole number of times 160 fits into the length, plus one more if there is a remainder. An empty message gives a part count of 0. This calculation is done by the form script in the browser.

**Edge cases**

- Characters are counted by browser string length; encodings that shorten the per-part limit are not considered.

**Formula**

total_messages = 0 if message is empty; else 1 if total_characters &lt;= 160; else ceil(total_characters / 160)

**Evidence** [sms_center.js L4–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sms_center/sms_center.js#L4-L17) `<module>`

---

<a id="e-sell-rest-034"></a>

### E-SELL-REST-034 · Party Specific Item form: party type change

`defaulting` · trigger `client` · applies to Party Specific Item · confidence medium

When the user changes the party type (`party_type`), the form removes any custom lookup filter previously set on the party field (`party`). The script does not clear a party value that is already filled in.

**Evidence** [party_specific_item.js L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.js#L4-L8) `<module>`

---

<a id="e-sell-rest-035"></a>

### E-SELL-REST-035 · Sales Funnel page: filters and defaults

`defaulting` · trigger `client` · applies to Lead, Opportunity, Quotation, Sales Order · confidence high

The Sales Funnel page has a mandatory company filter (default: the user's default company), a from date, a to date and a chart selector. The from date defaults to one month before today and the to date to today. The chart defaults to the sales funnel and can be switched to sales pipeline or to opportunities by UTM source, campaign or medium. A date that cannot be parsed is replaced by today, and clearing the company falls back to the user default company. Any change reloads the data.

**Edge cases**

- The Refresh button is wired both as the page primary action and with a separate click handler, so one click requests the data twice.

**Evidence** [sales_funnel.js L29–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/sales_funnel/sales_funnel.js#L29-L100) `<module>`

---

<a id="e-sell-rest-036"></a>

### E-SELL-REST-036 · Sales Funnel page: data loading and drawing

`report` · trigger `client` · applies to Lead, Opportunity, Quotation, Sales Order · confidence high

Loading is refused in the browser when no company is set. Each chart choice calls its own server method with `from_date`, `to_date` and `company`. If the server returns the marker value "empty", any chart is removed and a no-data notice is shown. Otherwise the funnel choice draws a funnel of stage title against an integer value, and every other choice draws a stacked bar chart with one stack segment per dataset and amounts formatted in the company currency.

**Refused when**

- No company is selected: the page asks the user to pick a company and loads nothing.

**Evidence** [sales_funnel.js L102–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/sales_funnel/sales_funnel.js#L102-L189) `<module>`

---

<a id="e-sell-rest-037"></a>

### E-SELL-REST-037 · Address And Contacts report filters

`report` · trigger `report:Address And Contacts` · applies to Customer, Supplier, Sales Partner, Lead · confidence high

The report requires a party type, chosen from blank, Customer, Supplier, Sales Partner or Lead. The optional party filter looks up records of the chosen party type, and using it before a party type is chosen is refused.

**Refused when**

- The party name filter is opened before a party type is selected.

**Evidence** [address_and_contacts.js L4–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/address_and_contacts/address_and_contacts.js#L4-L26) `<module>`

---

<a id="e-sell-rest-038"></a>

### E-SELL-REST-038 · Packing item stock, customer credit balance and unsold customer report filters

`report` · trigger `report:Available Stock for Packing Items` · applies to Product Bundle, Customer · confidence high

Available Stock for Packing Items offers no filters at all. Customer Credit Balance requires a company (default: the user default company) and has an optional customer. Customers Without Any Sales Transactions has a single optional company filter.

**Evidence** [available_stock_for_packing_items.js L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/available_stock_for_packing_items/available_stock_for_packing_items.js#L4-L6) `<module>`; [customer_credit_balance.js L4–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_credit_balance/customer_credit_balance.js#L4-L21) `<module>`; [customers_without_any_sales_transactions.js L4–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customers_without_any_sales_transactions/customers_without_any_sales_transactions.js#L4-L13) `<module>`

---

<a id="e-sell-rest-039"></a>

### E-SELL-REST-039 · Customer Acquisition and Loyalty report filters and display

`report` · trigger `report:Customer Acquisition and Loyalty` · applies to Customer, Sales Invoice · confidence high

The report requires a view type (Monthly, the default, or Territory Wise), a company (user default) and a from and to date that default to the start and end of the current fiscal year. Rows that the server marks with `bold` are shown in bold.

**Evidence** [customer_acquisition_and_loyalty.js L4–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_acquisition_and_loyalty/customer_acquisition_and_loyalty.js#L4-L44) `<module>`

---

<a id="e-sell-rest-040"></a>

### E-SELL-REST-040 · Customer-wise Item Price and Inactive Customers report filters

`report` · trigger `report:Customer-wise Item Price` · applies to Customer, Item, Sales Order, Sales Invoice · confidence high

Customer-wise Item Price requires a customer and has an optional item filter whose lookup is limited to sales items (`is_sales_item`). Inactive Customers takes a number of days since the last order (default 60) and the document type to look at, Sales Order (default) or Sales Invoice.

**Evidence** [customer_wise_item_price.js L4–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_wise_item_price/customer_wise_item_price.js#L4-L26) `<module>`; [inactive_customers.js L4–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/inactive_customers/inactive_customers.js#L4-L20) `<module>`

---

<a id="e-sell-rest-041"></a>

### E-SELL-REST-041 · Item-wise Sales History report filters and highlighting

`report` · trigger `report:Item-wise Sales History` · applies to Sales Order, Item, Customer · confidence high

The report requires a company (user default), a from date (default one month before today) and a to date (default today), with optional item group, item and customer filters. In the grid, a positive delivered quantity (`delivered_quantity`) or billed amount (`billed_amount`) is coloured green.

**Evidence** [item_wise_sales_history.js L4–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/item_wise_sales_history/item_wise_sales_history.js#L4-L61) `<module>`

---

<a id="e-sell-rest-042"></a>

### E-SELL-REST-042 · Lost Quotations report filters

`report` · trigger `report:Lost Quotations` · applies to Quotation · confidence high

The report has an optional company (user default), a mandatory time span (last week, month, quarter, six months or year, or this week, month, quarter or year; default This Year) and a mandatory grouping, Lost Reason (default) or Competitor.

**Evidence** [lost_quotations.js L4–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/lost_quotations/lost_quotations.js#L4-L39) `<module>`

---

<a id="e-sell-rest-043"></a>

### E-SELL-REST-043 · Payment Terms Status report filters

`report` · trigger `report:Payment Terms Status for Sales Order` · applies to Sales Order, Sales Invoice · confidence high

The report requires a company (user default), a start date (default one month before today) and an end date (default today). Optional filters are customer group, customer, item group, item, a from and to due date, a multi-select status (Overdue, Unpaid, Completed or Partly Paid) and a check to show only the immediately upcoming payment term (`only_immediate_upcoming_term`). The customer and item lookups call a server search that receives a disabled-equals-0 filter plus the currently selected customer group or item group.

**Evidence** [payment_terms_status_for_sales_order.js L4–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.js#L4-L112) `<module>`

---

<a id="e-sell-rest-044"></a>

### E-SELL-REST-044 · Payment Terms Status report cell formatting

`report` · trigger `report:Payment Terms Status for Sales Order` · applies to Sales Order, Sales Invoice · confidence high

The invoices cell is a comma-separated list; each invoice in it is formatted as its own value and the results are joined again. A positive paid amount (`paid_amount`) and a status of Completed are coloured green.

**Evidence** [payment_terms_status_for_sales_order.js L116–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/payment_terms_status_for_sales_order/payment_terms_status_for_sales_order.js#L116-L138) `<module>`

---

<a id="e-sell-rest-045"></a>

### E-SELL-REST-045 · Pending SO Items For Purchase Request report filters

`report` · trigger `report:Pending SO Items For Purchase Request` · applies to Sales Order, Material Request · confidence high

All filters are optional: company, customer, sales order (the lookup lists only submitted orders, `docstatus` 1), from date and to date. None has a default.

**Evidence** [pending_so_items_for_purchase_request.js L4–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/pending_so_items_for_purchase_request/pending_so_items_for_purchase_request.js#L4-L37) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-046"></a>

### E-SELL-REST-046 · Quotation Trends and Sales Order Trends report filters

`report` · trigger `report:Sales Order Trends` · applies to Quotation, Sales Order · confidence high

Both trend reports use one shared sales trend filter set (`sales_trends_filters`): company (user default), period (Monthly by default, Quarterly, Half-Yearly or Yearly), based on (Item by default, Item Group, Customer, Customer Group, Territory or Project), an optional group by (blank by default, Item or Customer), fiscal year (default the current one) and a multi-select of items (`item_code`). None is marked mandatory. Sales Order Trends adds one check, include closed orders (`include_closed_orders`), which is off by default.

**Open questions**

- The content of the shared trend filter set is defined outside this package.

**Evidence** [quotation_trends.js L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/quotation_trends/quotation_trends.js#L4-L4) `<module>`; [sales_order_trends.js L4–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_trends/sales_order_trends.js#L4-L14) `<module>`; [sales_trends_filters.js L4–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/sales_trends_filters.js#L4-L67) `<module>`

---

<a id="e-sell-rest-047"></a>

### E-SELL-REST-047 · Sales Analytics report filters and defaults

`report` · trigger `report:Sales Analytics` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Payment Entry · confidence high

The report requires a tree type (Customer Group, Customer by default, Item Group, Item, Territory, Order Type or Project), a source (`doc_type`: All, Quotation, Sales Order, Delivery Note, Sales Invoice by default, Sales Invoice (due) or Payment Entry), a measure (Value by default, or Quantity), a from and to date, a company (user default), a range (Weekly, Monthly by default, Quarterly or Yearly) and a chart curve mode (select by default, all, non-zeros or total). The dates default to the user's `sales_start_date` and `sales_end_date` defaults and, when those are unset, to the current fiscal year. An optional multi-select entity filter (`entity`) offers records of the effective tree type ([E-SELL-REST-048](/kb/rules/e-sell-rest-1/#e-sell-rest-048)); it is hidden when the tree type is Order Type, and no rows are asked of the lookup without a tree type. Changing the tree type or the source runs the entity reset and reloads the report. A check adds values of subsidiary companies (`show_aggregate_value_from_subsidiary_companies`).

**Evidence** [sales_analytics.js L23–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.js#L23-L143) `<module>`; [sales_analytics.js L6–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.js#L6-L22) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-sell-rest-048"></a>

### E-SELL-REST-048 · Sales Analytics entity filter and All mode

`report` · trigger `report:Sales Analytics` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice · confidence high

When the source is All, the report works with the Customer tree type regardless of the tree type selected. The entity multi-select offers records of the effective tree type and is hidden for Order Type. Changing the tree type or the source relabels the entity filter, empties its selection if the effective tree type changed, and reruns the report.

**Edge cases**

- The visibility condition of the entity filter looks at the selected tree type, not the effective one, so with source All and tree type Order Type the filter is hidden although the report works by customer.

**Evidence** [sales_analytics.js L6–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.js#L6-L22) `<module>`; [sales_analytics.js L39–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.js#L39-L54) `<module>`; [sales_analytics.js L70–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.js#L70-L73) `<module>`

---

<a id="e-sell-rest-049"></a>

### E-SELL-REST-049 · Sales Analytics chart row selection

`report` · trigger `report:Sales Analytics` · applies to Sales Order, Sales Invoice · confidence high

Ticking a row in the grid toggles that entity's series in the chart, but only when the row's document type attribute equals the selected tree type. The series values are taken from the row's period columns, skipping the leading descriptive columns (the first 4 for Customer, the first 5 for Item, otherwise the first 3) and also leaving out the last column. Ticking a row whose series is already charted removes it.

**Evidence** [sales_analytics.js L144–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.js#L144-L186) `<module>`

---

<a id="e-sell-rest-050"></a>

### E-SELL-REST-050 · Sales Order Analysis filters, grouping exclusivity and highlighting

`report` · trigger `report:Sales Order Analysis` · applies to Sales Order · confidence high

The report requires a company (global default), a from date (default one month before today) and a to date (default today); optional filters are a multi-select of submitted sales orders dated inside the chosen range, a warehouse, and a multi-select status (To Pay, To Bill, To Deliver, To Deliver and Bill, Completed or Closed). Changing either date empties the sales order selection. The checks `group_by_so` and `group_by_item` cannot both stay on: ticking one while the other is ticked clears the other. Positive delivered quantity and billed amount are green and a positive delay is red.

**Evidence** [sales_order_analysis.js L4–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.js#L4-L62) `<module>`; [sales_order_analysis.js L62–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_order_analysis/sales_order_analysis.js#L62-L132) `<module>`

---

<a id="e-sell-rest-051"></a>

### E-SELL-REST-051 · Sales Partner commission and transaction summary filters

`report` · trigger `report:Sales Partner Transaction Summary` · applies to Sales Order, Delivery Note, Sales Invoice, POS Invoice · confidence high

Both sales partner summaries require a company (user default) and offer sales partner, document type (Sales Order by default, Delivery Note, Sales Invoice or POS Invoice), from date (default one month before today), to date (default today), customer and territory. The transaction summary also filters by item group and brand and has a check to account for return entries (`account_for_return_entries`), which is on by default.

**Evidence** [sales_partner_commission_summary.js L4–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_commission_summary/sales_partner_commission_summary.js#L4-L51) `<module>`; [sales_partner_transaction_summary.js L4–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_transaction_summary/sales_partner_transaction_summary.js#L4-L69) `<module>`

---

<a id="e-sell-rest-052"></a>

### E-SELL-REST-052 · Sales Person commission and transaction summary filters

`report` · trigger `report:Sales Person-wise Transaction Summary` · applies to Sales Order, Delivery Note, Sales Invoice · confidence high

Both sales person summaries offer sales person, document type (`doc_type`: Sales Order by default, Delivery Note or Sales Invoice), from date (default start of the current fiscal year), to date (default today), company (user default), customer and territory. Company is mandatory only in the transaction summary, which also filters by item group and brand and has a check to show return entries (`show_return_entries`), off by default.

**Evidence** [sales_person_commission_summary.js L4–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_commission_summary/sales_person_commission_summary.js#L4-L50) `<module>`; [sales_person_wise_transaction_summary.js L4–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_wise_transaction_summary/sales_person_wise_transaction_summary.js#L4-L69) `<module>`

---

<a id="e-sell-rest-053"></a>

### E-SELL-REST-053 · Target variance report filters and variance colouring

`report` · trigger `report:Sales Person Target Variance Based On Item Group` · applies to Sales Partner, Sales Person, Territory · confidence high

The three target variance reports (by sales partner, sales person and territory) offer company (user default), fiscal year (default the current one), document type (Sales Order by default, Delivery Note or Sales Invoice; the sales partner variant also offers POS Invoice), period (Monthly by default, Quarterly, Half-Yearly or Yearly) and target basis (`target_on`: Quantity by default, or Amount). None of these filters is marked mandatory. In columns whose name contains "variance", negative values are red and positive values are green.

**Evidence** [sales_partner_target_variance_based_on_item_group.js L4–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/sales_partner_target_variance_based_on_item_group.js#L4-L59) `<module>`; [sales_person_target_variance_based_on_item_group.js L4–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_person_target_variance_based_on_item_group/sales_person_target_variance_based_on_item_group.js#L4-L59) `<module>`; [territory_target_variance_based_on_item_group.js L4–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/territory_target_variance_based_on_item_group/territory_target_variance_based_on_item_group.js#L4-L59) `<module>`

---

<a id="e-sell-rest-054"></a>

### E-SELL-REST-054 · Territory-wise Sales report filters

`report` · trigger `report:Territory-wise Sales` · applies to Territory · confidence high

The report has an optional transaction date range (`transaction_date`, default from one month before today to today) and an optional company with no default.

**Evidence** [territory_wise_sales.js L4–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/territory_wise_sales/territory_wise_sales.js#L4-L23) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-055"></a>

### E-SELL-REST-055 · No duplicate party item restriction

`validation` · trigger `validate` · applies to Party Specific Item · confidence high

Saving a Party Specific Item is refused when another record already has the same party type (`party_type`), party, restriction basis (`restrict_based_on`) and value (`based_on_value`). The record being saved is excluded from the search by its name, so re-saving it unchanged is allowed. The check is an exact match on the four values; a rule for a parent item group or for the party's group does not count as a duplicate.

**Refused when**

- A second record with identical party type, party, basis and value: the user is told the filter has already been applied for that party type.

**Porting notes**

- The check reads then writes without a database uniqueness constraint in this code, so two concurrent saves could both pass.

**Evidence** [party_specific_item.py L31–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L31-L43) `PartySpecificItem.validate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-056"></a>

### E-SELL-REST-056 · Allowed-items condition used by transaction checks and item search

`validation` · trigger `called-by:AccountsController.validate_party_specific_items; called-by:Opportunity.validate_party_specific_items; called-by:get_allowed_items_cond (item search)` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Opportunity, Purchase transactions · confidence high

For a given party type and party, the restriction condition is built from all rules that apply to the party, read with permission checks bypassed so that a user who cannot read Party Specific Item is still bound by it. When no rule applies, no condition is returned and callers treat every item as allowed. When rules exist, an item is allowed if at least one of them covers it.

**Steps**

1. Transaction validation takes the customer or supplier of the document; a quotation addressed to a Customer uses `party_name`; without a party nothing is checked.
2. It runs on every validation of an accounts-controller document and again when child items are updated on a submitted order.
3. Every row with an item code is checked, except that on a return made against an original document a row is checked only when its quantity is positive or its item differs from the item of the referenced original row.
4. An opportunity is checked only when it is raised from a Customer (`opportunity_from`); all its rows with an item code are checked.
5. The item search adds the condition as a name filter when its filters carry a customer or a supplier.

**Refused when**

- A transaction or opportunity row whose item is not covered by any rule of the party is refused, naming the row number, item and party.

**Evidence** [party_specific_item.py L46–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L46-L48) `get_allowed_items_condition`; [accounts_controller.py L2920–2948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2920-L2948) `AccountsController.validate_party_specific_items`; [opportunity.py L179–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L179-L197) `Opportunity.validate_party_specific_items`; [queries.py L361–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L361-L369) `get_allowed_items_cond`; [accounts_controller.py L2949–2970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2949-L2970) `AccountsController.get_rows_for_item_restrictions`; [accounts_controller.py L2972–2993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2972-L2993) `AccountsController.get_party`; [accounts_controller.py L364–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L364-L370) `AccountsController.validate`; [accounts_controller.py L5383–5385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5383-L5385) `<module>`; [queries.py L285–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L285-L295) `item_query`

**Tests cited** `TestPartySpecificItem.test_sales_user_cannot_bypass_rules_they_cannot_read`, `TestPartySpecificItem.test_opportunity_enforces_party_rules`

---

<a id="e-sell-rest-057"></a>

### E-SELL-REST-057 · Which restriction rules apply to a party

`calculation` · trigger `called-by:get_allowed_items_condition; called-by:get_party_specific_items` · applies to Party Specific Item, Customer, Supplier · confidence high

The rules of a party are its own rules (party type Customer or Supplier and party equal to it) plus the rules of its group type (Customer Group or Supplier Group) whose party is the party's own group or any ancestor of that group. The group is read from the party record; if the party has no group, no group rules apply. The list query is permission-filtered unless the caller asks to ignore permissions, and a second in-memory filter keeps only rows where the party matches the row's own party type, so that a party and a group with the same name are not confused.

**Edge cases**

- The permission-filtered variant refuses a user without read access to Party Specific Item (by default only System Manager has it); the transaction check bypasses this.

**Evidence** [party_specific_item.py L173–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L173-L189) `get_party_rules`

**Tests cited** `TestPartySpecificItem.test_party_group`

---

<a id="e-sell-rest-058"></a>

### E-SELL-REST-058 · Group ancestry for restriction rules

`calculation` · trigger `called-by:get_party_rules` · applies to Customer Group, Supplier Group · confidence high

The groups that count for a party's group are the group itself and all of its ancestors in the group tree, found with the nested set bounds: every node whose left bound is at or below and right bound at or above those of the group.

**Porting notes**

- Relies on a nested set tree (`lft`, `rgt`) being kept up to date.

**Evidence** [party_specific_item.py L51–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L51-L62) `get_group_ancestors`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-059"></a>

### E-SELL-REST-059 · Items covered by a set of restriction rules

`calculation` · trigger `called-by:get_allowed_items_condition` · applies to Item, Item Group, Brand · confidence high

Rule values are grouped by basis and combined with OR across all rules, party-level and group-level alike. An Item rule covers the named item and every variant of it (items whose `variant_of` is the named item). An Item Group rule covers items in the named group. A Brand rule covers items of the named brand; a missing brand or template is treated as an empty string and therefore matches nothing.

**Edge cases**

- Disabled items are not excluded by this condition.

**Evidence** [party_specific_item.py L65–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L65-L79) `get_rules_condition`

**Tests cited** `TestPartySpecificItem.test_template_item_rule_covers_variant`

---

<a id="e-sell-rest-060"></a>

### E-SELL-REST-060 · Item group restrictions include sub-groups

`calculation` · trigger `called-by:get_rules_condition` · applies to Item Group · confidence high

An item group named in a rule stands for that group and all its descendants in the item group tree, selected through the nested set bounds.

**Evidence** [party_specific_item.py L82–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L82-L92) `get_item_group_subtree_query`

**Tests cited** `TestPartySpecificItem.test_item_group_rule_covers_sub_groups`

---

<a id="e-sell-rest-061"></a>

### E-SELL-REST-061 · Party type and party check for party item requests

`permission` · trigger `called-by:get_frequently_ordered_items; called-by:party_item_query; called-by:get_party_specific_items` · applies to Customer, Supplier · confidence high

Each party item request first requires the party type to be Customer or Supplier and a party to be given, then requires read permission on that particular party record. The check returns the order document type used for history, Sales Order for a customer and Purchase Order for a supplier.

**Refused when**

- The party type is not Customer or Supplier, or no party is given: a message says a customer or supplier is required.
- The user lacks permission on the party record: the framework refuses with a permission error.

**Evidence** [party_specific_item.py L192–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L192-L196) `validate_party`; [party_specific_item.py L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L13-L13) `<module>`

---

<a id="e-sell-rest-062"></a>

### E-SELL-REST-062 · Frequently ordered items of a party

`report` · trigger `api:erpnext.selling.doctype.party_specific_item.party_specific_item.get_frequently_ordered_items; Items tab of Customer and Supplier, Frequently Bought list` · applies to Customer, Supplier, Item · confidence high

Returns up to 5 items the party has ordered most. The caller must pass the party check and also hold read permission on the order document type (Sales Order or Purchase Order). The history rows are joined with the item name and disabled flag from an item list limited to what the user may see; history rows whose item is not in that list are dropped. Each result carries the item code, order count, last order date, name, item name and disabled flag, in the history order. Disabled items are not filtered out, only flagged.

**Refused when**

- No read permission on the order document type refuses the request.

**Edge cases**

- The limit of 5 is applied before the item visibility filter, so fewer than 5 rows can be returned.
- Restriction rules of the party are not applied to this list.

**Evidence** [party_specific_item.py L96–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L96-L109) `get_frequently_ordered_items`

---

<a id="e-sell-rest-063"></a>

### E-SELL-REST-063 · Party item search ranked by order history

`report` · trigger `api:erpnext.selling.doctype.party_specific_item.party_specific_item.party_item_query; item field of the add-restriction dialog on the party Items tab` · applies to Customer, Supplier, Item · confidence medium

This link-field search takes the party type and party from the filters and runs the party check. It lists non-disabled items whose identifier or item name contains the typed text (no text filter when nothing is typed), ranked by the party's order history, and returns for each the item identifier, item name and a hint sentence about past orders.

**Edge cases**

- The restriction rules of the party are not applied by this search, so it offers items the party is not currently allowed, which is what is needed when picking an item to add as a restriction.
- The search itself does not require read access to the order document type; without it the history is empty and every item carries the never-ordered hint.

**Evidence** [party_specific_item.py L114–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L114-L130) `party_item_query`

---

<a id="e-sell-rest-064"></a>

### E-SELL-REST-064 · Paging items ordered first, then the rest

`calculation` · trigger `called-by:party_item_query` · applies to Item · confidence high

If the user may read the order document type, the party's full order history is loaded; otherwise the history is empty. Items in the history that pass the filters are fetched through a permission-filtered list and sorted into history order, and the requested window (`start` to `start + page_length`) is taken. If that window is short, it is filled with items that have no history (all matching items when there is no history), ordered by item name ascending, skipping `max(start - number of matching ordered items, 0)` of them. Each returned item gets its order count (0 if never ordered) and last order date (none if never ordered).

**Conditions**

- History is used only with read permission on Sales Order or Purchase Order.

**Formula**

skip = max(start - number of matching ordered items, 0); take = page_length - len(page)

**Evidence** [party_specific_item.py L199–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L199-L230) `get_items_ranked_by_orders`

---

<a id="e-sell-rest-065"></a>

### E-SELL-REST-065 · Order history per item for a party

`calculation` · trigger `called-by:get_frequently_ordered_items; called-by:get_items_ranked_by_orders` · applies to Sales Order, Purchase Order, Item · confidence high

History is aggregated over submitted (`docstatus` 1) orders of the party that the user may see, restricted to items the user may see. Per item code it counts the distinct orders and takes the latest transaction date. Rows are ordered by order count descending, then last order date descending, then item code ascending, and an optional limit is applied. Quantities and amounts play no part, and order status such as closed does not exclude an order.

**Evidence** [party_specific_item.py L233–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L233-L264) `get_order_history`

---

<a id="e-sell-rest-066"></a>

### E-SELL-REST-066 · Order history hint text

`report` · trigger `called-by:party_item_query` · applies to Customer, Supplier · confidence high

Each search result carries a sentence chosen by party type and order count. For a supplier the wording is about buying: never bought, bought once on a date, or bought a number of times with the last date. For a customer it is about ordering with the same three cases. Dates are shown in the user's date format.

**Evidence** [party_specific_item.py L267–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L267-L279) `get_order_hint`

---

<a id="e-sell-rest-067"></a>

### E-SELL-REST-067 · Listing the restriction rules shown on a party

`report` · trigger `api:erpnext.selling.doctype.party_specific_item.party_specific_item.get_party_specific_items; Items tab of Customer and Supplier, restriction list` · applies to Customer, Supplier, Party Specific Item · confidence high

Returns the restriction rules that apply to a customer or supplier, using the permission-filtered rule query. If the user may read items, Item rules get the item name (taken from a permission-filtered item list) and an item count of 1, and other rules get the number of items they cover (0 if none). Without item read permission only Item rules get the count of 1 and an empty name, and other rules get no count. The list is sorted with the party's own rules before group rules, then non-Item rules before Item rules, then by item name or value, case-insensitively. Own rules have their party type and party removed, so that only inherited group rules still carry them.

**Refused when**

- The party check fails: see the party type and party check rule.
- The user has no read permission on Party Specific Item: the rule query is refused by the framework.

**Evidence** [party_specific_item.py L134–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L134-L170) `get_party_specific_items`

---

<a id="e-sell-rest-068"></a>

### E-SELL-REST-068 · Item counts of brand and item group rules

`calculation` · trigger `called-by:get_party_specific_items` · applies to Item, Brand, Item Group · confidence high

For Brand and Item Group rules the number of covered items is counted over items that are not disabled and that the user may see. Brand counts group items by brand. Item group counts attribute each item to every listed group that is its own group or an ancestor of it, so sub-group items are included. A group or brand without items has no entry, and Item rules are not counted here.

**Evidence** [party_specific_item.py L282–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L282-L317) `count_rule_items`

---

<a id="e-sell-rest-069"></a>

### E-SELL-REST-069 · Selling Settings mirrors six values into global defaults

`defaulting` · trigger `validate` · applies to Selling Settings · confidence high

On every save of Selling Settings the values of `cust_master_name`, `customer_group`, `territory`, `maintain_same_sales_rate`, `editable_price_list_rate` and `selling_price_list` are written as system-wide default values under the same names. A missing value is written as an empty string, while numeric zero is kept as zero.

**Evidence** [selling_settings.py L82–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L82-L94) `SellingSettings.validate`

**Tests cited** `TestSellingSettings.test_defaults_populated`, `TestSellingSettings.test_boolean_check_value_is_stored_as_1`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-070"></a>

### E-SELL-REST-070 · Customer naming mode switches the naming series field

`defaulting` · trigger `validate` · applies to Selling Settings, Customer · confidence high

On every save of Selling Settings the Customer form is reconfigured. When customer naming is Naming Series, the `naming_series` field is shown and made mandatory, and customers with a blank series are updated directly in the database with the default series, which is the first non-empty series option; with no option configured they are left without a series. Otherwise the series field is hidden and not mandatory. The `customer_name` field is left unchanged in both cases because the name field is not to be hidden.

**Settings**

- Selling Settings `cust_master_name`

**Evidence** [selling_settings.py L96–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L96-L103) `SellingSettings.validate`; [naming.py L9–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/naming.py#L9-L38) `set_by_naming_series`; [naming.py L493–501](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L493-L501) `get_default_naming_series`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-071"></a>

### E-SELL-REST-071 · Commission and UTM sections are toggled only when the switch changes

`automation` · trigger `validate` · applies to Selling Settings · confidence high

When Selling Settings had a previous saved state and the value of `enable_tracking_sales_commissions` changed, the commission sections are hidden or shown to match. Independently, when `enable_utm` changed, the UTM sections are toggled the same way. With no previous state, or no change, layouts are left alone.

**Evidence** [selling_settings.py L107–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L107-L111) `SellingSettings.validate`; [selling_settings.py L82–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L82-L83) `SellingSettings.validate`

**Tests cited** `TestSellingSettings.test_unchanged_save_keeps_site_cache`

---

<a id="e-sell-rest-072"></a>

### E-SELL-REST-072 · Warning when price fallback and price auto-insert are both on

`validation` · trigger `validate` · applies to Selling Settings, Stock Settings · confidence high

When `fallback_to_default_price_list` is on, has just been changed, and Stock Settings `auto_insert_price_list_rate_if_missing` is also on, the user is warned that prices from the default price list may be inserted into the transaction price list. This is only a message; the save proceeds.

**Refused when**

- Not a refusal: a warning is shown when the two settings combine as described.

**Evidence** [selling_settings.py L113–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L113-L128) `SellingSettings.validate_fallback_to_default_price_list`; [selling_settings.py L105–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L105-L105) `SellingSettings.validate`

---

<a id="e-sell-rest-073"></a>

### E-SELL-REST-073 · Saving settings reapplies tax ID, bundle rate and discount account field properties

`automation` · trigger `on_update` · applies to Selling Settings · confidence high

After Selling Settings is saved, field properties are rewritten from the current values: tax ID visibility, editability of the packed item rate and the discount account fields. These are applied on every save whether or not a value changed.

**Evidence** [selling_settings.py L77–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L77-L80) `SellingSettings.on_update`

---

<a id="e-sell-rest-074"></a>

### E-SELL-REST-074 · Hiding the customer tax ID

`automation` · trigger `called-by:SellingSettings.on_update` · applies to Sales Order, Sales Invoice, Delivery Note, POS Invoice · confidence high

The `tax_id` field on Sales Order, Sales Invoice, Delivery Note and POS Invoice is set to hidden and print-hidden according to `hide_tax_id` (1 hides, 0 shows).

**Porting notes**

- Implemented by writing framework property setter records that override the field definition.

**Evidence** [selling_settings.py L130–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L130-L140) `SellingSettings.toggle_hide_tax_id`

---

<a id="e-sell-rest-075"></a>

### E-SELL-REST-075 · Editable rate of packed bundle items

`automation` · trigger `called-by:SellingSettings.on_update` · applies to Packed Item · confidence high

The `rate` field of Packed Item rows is made read-only when `editable_bundle_item_rates` is off and editable when it is on.

**Evidence** [selling_settings.py L142–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L142-L152) `SellingSettings.toggle_editable_rate_for_bundle_items`

---

<a id="e-sell-rest-076"></a>

### E-SELL-REST-076 · Discount account fields follow discount accounting

`automation` · trigger `called-by:SellingSettings.on_update` · applies to Sales Invoice · confidence high

The item field `discount_account` on Sales Invoice Item and the header field `additional_discount_account` on Sales Invoice are hidden when `enable_discount_accounting` is off and shown when on. When on, each is also mandatory whenever the row or document has a discount amount (`discount_amount`); when off, the mandatory condition is cleared.

**Evidence** [selling_settings.py L154–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L154-L209) `SellingSettings.toggle_discount_accounting_fields`

---

<a id="e-sell-rest-077"></a>

### E-SELL-REST-077 · Hiding or showing commission sections

`automation` · trigger `called-by:SellingSettings.validate; called-by:install routine` · applies to Sales Invoice, Sales Order, Delivery Note, POS Invoice · confidence high

Toggling sales commissions sets the hidden property of the two commission-related sections of Sales Invoice, Sales Order, Delivery Note and POS Invoice: hidden when the feature is off. The install routine calls it with the current setting, and a data patch fills in the property only where none exists yet.

**Evidence** [selling_settings.py L212–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L212-L219) `toggle_tracking_sales_commissions_section`; [selling_settings.py L24–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L24-L29) `<module>`; [install.py L415–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L415-L429) `toggle_hidden_fields`; [apply_selling_settings_section_toggles.py L19–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v16_0/apply_selling_settings_section_toggles.py#L19-L25) `_backfill_hidden`

---

<a id="e-sell-rest-078"></a>

### E-SELL-REST-078 · Hiding or showing campaign tracking sections

`automation` · trigger `called-by:SellingSettings.validate; called-by:install routine` · applies to Lead, Quotation, Opportunity, Sales Order, Sales Invoice, POS Invoice, POS Profile, Delivery Note · confidence high

Toggling UTM sets the hidden property of `utm_analytics_section` on each of the listed document types that actually has that field; document types without it are skipped. The section is hidden when `enable_utm` is off.

**Evidence** [selling_settings.py L222–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L222-L230) `toggle_utm_analytics_section`; [selling_settings.py L13–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.py#L13-L22) `<module>`; [install.py L428–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L428-L429) `toggle_hidden_fields`

---

<a id="e-sell-rest-079"></a>

### E-SELL-REST-079 · Building the SMS receiver list

`automation` · trigger `api:SMSCenter.create_receiver_list` · applies to SMS Center · confidence medium

The button does nothing when no audience (`send_to`) is selected. Otherwise it picks the query for the audience (the four contact audiences share one query; open leads, active employees and sales persons each have their own), runs it and replaces the receiver list with one line per result in the form name, a spaced hyphen, number. The lines are written in the order the database returns the results, each ended by a line break, with no sorting and no limit. The button only assigns the field on the document held by the form and saves nothing.

**Edge cases**

- The result replaces any receiver list typed by hand.
- No permission filter is applied to these queries beyond access to SMS Center itself.
- A sales person or lead with no name would make the text concatenation fail.
- Only a blank audience stops early; if the audience value is unset (null) rather than blank, no query is chosen and the call fails.
- Repeated numbers under different names are not removed, so two records sharing one mobile number produce two lines and therefore two sends.

**Evidence** [sms_center.py L43–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sms_center/sms_center.py#L43-L72) `SMSCenter.create_receiver_list`

---

<a id="e-sell-rest-080"></a>

### E-SELL-REST-080 · SMS audience: contacts

`calculation` · trigger `called-by:SMSCenter.create_receiver_list` · applies to Contact, Customer, Supplier, Sales Partner · confidence high

Contact audiences take contacts that have a mobile number and are not cancelled (`docstatus` not 2); the name is first name, a space and last name, with missing parts blank. All Contact includes every such contact, linked or not. The customer, supplier and sales partner audiences require a dynamic link of that type, to the selected record if one is chosen and otherwise to any non-empty record, and each contact name and number pair is listed once.

**Evidence** [sms_center.py L74–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sms_center/sms_center.py#L74-L115) `SMSCenter.get_contact_query_for_all_contacts`

**Tests cited** `TestSMSCenter.test_all_contact_includes_unlinked_and_dedupes_multi_link`

---

<a id="e-sell-rest-081"></a>

### E-SELL-REST-081 · SMS audience: open leads

`calculation` · trigger `called-by:SMSCenter.create_receiver_list` · applies to Lead · confidence high

The open lead audience is every lead with status Open, a non-empty mobile number and not cancelled, listed by lead name and mobile number.

**Evidence** [sms_center.py L117–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sms_center/sms_center.py#L117-L124) `SMSCenter.get_contact_query_for_all_open_leads`

**Tests cited** `TestSMSCenter.test_all_lead_open_query_selects_mobile_no`

---

<a id="e-sell-rest-082"></a>

### E-SELL-REST-082 · SMS audience: active employees

`calculation` · trigger `called-by:SMSCenter.create_receiver_list` · applies to Employee · confidence high

The employee audience is every Active, non-cancelled employee with a non-empty cell number, optionally narrowed to the selected department and branch (both apply when both are set), listed by employee name and cell number.

**Evidence** [sms_center.py L126–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sms_center/sms_center.py#L126-L144) `SMSCenter.get_contact_query_for_all_active_employee`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-083"></a>

### E-SELL-REST-083 · SMS audience: sales persons

`calculation` · trigger `called-by:SMSCenter.create_receiver_list` · applies to Sales Person, Employee · confidence high

The sales person audience lists enabled sales persons whose linked employee is Active and has a cell number, giving the sales person name and the employee cell number. Sales persons without a linked employee are excluded.

**Evidence** [sms_center.py L146–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sms_center/sms_center.py#L146-L162) `SMSCenter.get_contact_query_for_all_sales_person`

**Tests cited** `TestSMSCenter.test_all_sales_person_excludes_disabled_and_left`

---

<a id="e-sell-rest-084"></a>

### E-SELL-REST-084 · Extracting numbers from the receiver list

`calculation` · trigger `called-by:SMSCenter.send_sms` · applies to SMS Center · confidence high

Each line of the receiver list is split at the last spaced hyphen and the right-hand part is taken as the number, so hyphens inside names or numbers survive; a line without that separator is taken whole. Blank results are skipped and surrounding spaces removed. An empty receiver list shows a message and yields no numbers.

**Refused when**

- The receiver list is empty: the user is asked to create it first; this is a message, not an exception.

**Edge cases**

- Duplicate numbers are not removed.

**Evidence** [sms_center.py L164–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sms_center/sms_center.py#L164-L175) `SMSCenter.get_receiver_nos`

**Tests cited** `TestSMSCenter.test_receiver_nos_split_on_last_separator`

---

<a id="e-sell-rest-085"></a>

### E-SELL-REST-085 · Sending the SMS

`integration` · trigger `api:SMSCenter.send_sms` · applies to SMS Center · confidence high

The send action works on the message and receiver list as they stand on the form document sent with the request, so hand edits to the list are honoured and nothing needs to be saved first. Sending requires message text; without it a message is shown and nothing is sent. Otherwise the numbers are extracted from the receiver list and, if at least one exists, the framework SMS gateway function is called with the numbers, in list order and without removing duplicates, and the message converted to text. The action itself records nothing on the SMS Center document. The gateway function applies its own permission check and number clean-up (see [E-SELL-REST-244](/kb/rules/e-sell-rest-3/#e-sell-rest-244)).

**Refused when**

- No message text: the user is asked to enter a message; this is a message, not an exception, and nothing is sent.

**Edge cases**

- With a message but an empty receiver list only the empty-list message is shown and the gateway is not called.
- A receiver list that has text but yields no number sends nothing and shows no message.

**Porting notes**

- The gateway call is made synchronously from this method; delivery, gateway settings and logging live in the framework outside this repository code.

**Evidence** [sms_center.py L177–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sms_center/sms_center.py#L177-L185) `SMSCenter.send_sms`

---

<a id="e-sell-rest-086"></a>

### E-SELL-REST-086 · Sales funnel filter validation

`validation` · trigger `called-by:get_funnel_data; called-by:get_opp_by; called-by:get_pipeline_data` · applies to Lead, Opportunity · confidence high

When both dates are given and the from date is later than the to date, the request is refused; equal dates are accepted. A missing company is refused. A missing single date is not checked here.

**Refused when**

- From date is after to date.
- No company is selected.

**Evidence** [sales_funnel.py L12–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/sales_funnel/sales_funnel.py#L12-L17) `validate_filters`

**Tests cited** `TestSalesFunnel.test_funnel_single_day_range`

---

<a id="e-sell-rest-087"></a>

### E-SELL-REST-087 · Funnel stages: active leads and lead opportunities

`report` · trigger `api:erpnext.selling.page.sales_funnel.sales_funnel.get_funnel_data` · applies to Lead, Opportunity · confidence high

The funnel requires read permission on the company and valid filters. Active Leads is the number of leads of the company created within the date range, regardless of lead status. Opportunities is the number of opportunities of the company created within the range that were raised from a Lead. Both counts include only records the user may see.

**Refused when**

- No permission on the chosen company.

**Evidence** [sales_funnel.py L28–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/sales_funnel/sales_funnel.py#L28-L51) `get_funnel_data`

**Tests cited** `TestSalesFunnel.test_funnel_lead_and_opportunity_counts`, `TestSalesFunnel.test_funnel_counts_respect_user_permissions`, `TestSalesFunnel.test_funnel_filters_by_company`

---

<a id="e-sell-rest-088"></a>

### E-SELL-REST-088 · Funnel stage: quotations from leads

`report` · trigger `api:erpnext.selling.page.sales_funnel.sales_funnel.get_funnel_data` · applies to Quotation · confidence high

Quotations counts submitted quotations of the company created within the range, visible to the user, that are either addressed to a Lead (`quotation_to`) or linked to a visible opportunity that was raised from a Lead. The linked opportunity is not limited by date or company. With no candidate quotations the count is 0.

**Evidence** [sales_funnel.py L53–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/sales_funnel/sales_funnel.py#L53-L76) `get_funnel_data`

**Tests cited** `TestSalesFunnel.test_funnel_quotations_count`

---

<a id="e-sell-rest-089"></a>

### E-SELL-REST-089 · Funnel stage: converted customers and output

`report` · trigger `api:erpnext.selling.page.sales_funnel.sales_funnel.get_funnel_data` · applies to Customer, Lead · confidence high

Converted counts customers created within the range and visible to the user whose source lead (`lead_name`) belongs to the selected company. The result is the four stages in fixed order, Active Leads, Opportunities, Quotations and Converted, each with a title, a count and a fixed colour. The stages are counted independently; no stage is derived from the previous one.

**Evidence** [sales_funnel.py L78–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/sales_funnel/sales_funnel.py#L78-L102) `get_funnel_data`

**Tests cited** `TestSalesFunnel.test_funnel_converted_count`

---

<a id="e-sell-rest-090"></a>

### E-SELL-REST-090 · Opportunity amount in company currency

`calculation` · trigger `called-by:get_opp_by; called-by:get_pipeline_data` · applies to Opportunity · confidence high

The company-currency value of an opportunity is its amount times its conversion rate. If that product is zero (no amount or no rate), the stored company-currency amount (`base_opportunity_amount`) is used instead. No rounding is applied.

**Formula**

value = opportunity_amount * conversion_rate, or base_opportunity_amount when that is 0

**Evidence** [sales_funnel.py L20–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/sales_funnel/sales_funnel.py#L20-L24) `base_amount`

---

<a id="e-sell-rest-091"></a>

### E-SELL-REST-091 · Weighted opportunities by campaign dimension

`report` · trigger `api:erpnext.selling.page.sales_funnel.sales_funnel.get_opp_by_utm_source / get_opp_by_utm_campaign / get_opp_by_utm_medium` · applies to Opportunity · confidence medium

Each of the three methods groups opportunities by one field, `utm_source`, `utm_campaign` or `utm_medium`. It takes permission-filtered opportunities of the company with status Open, Quotation or Replied and transaction date within the range. Opportunities without a value in the grouping field are left out; each other one contributes its company-currency value times its probability divided by 100, summed per group value and sales stage.

**Edge cases**

- A blank sales stage next to named stages in the same group would make the sort of the grouping keys fail.
- Unlike the funnel counts, these methods make no separate permission check on the company; only the permission-filtered opportunity list limits what is seen.

**Formula**

weighted = value in company currency * probability / 100

**Evidence** [sales_funnel.py L105–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/sales_funnel/sales_funnel.py#L105-L107) `get_opp_by_utm_source`; [sales_funnel.py L110–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/sales_funnel/sales_funnel.py#L110-L112) `get_opp_by_utm_campaign`; [sales_funnel.py L115–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/sales_funnel/sales_funnel.py#L115-L117) `get_opp_by_utm_medium`; [sales_funnel.py L120–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/sales_funnel/sales_funnel.py#L120-L157) `get_opp_by`

---

<a id="e-sell-rest-092"></a>

### E-SELL-REST-092 · Pivot of weighted opportunities by group and stage

`report` · trigger `called-by:get_opp_by` · applies to Opportunity · confidence high

The output has one dataset per sales stage and one label per group value; a group with nothing in a stage gets 0. The order of the stage datasets is not fixed because the stages are collected in a set. If no opportunity matches the filters the marker "empty" is returned; if some match but none has the grouping field, empty datasets and labels are returned instead. Labels follow the sorted order of the group values.

**Evidence** [sales_funnel.py L141–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/sales_funnel/sales_funnel.py#L141-L171) `get_opp_by`; [sales_funnel.py L151–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/sales_funnel/sales_funnel.py#L151-L159) `get_opp_by`

---

<a id="e-sell-rest-093"></a>

### E-SELL-REST-093 · Sales pipeline by stage

`report` · trigger `api:erpnext.selling.page.sales_funnel.sales_funnel.get_pipeline_data` · applies to Opportunity · confidence high

After filter validation, permission-filtered opportunities of the company with status Open, Quotation or Replied and transaction date in the range are valued as company-currency value times probability divided by 100 and summed per sales stage. The result is one dataset named Total Amount with a label per stage in order of first appearance. With no matching opportunity the marker "empty" is returned.

**Edge cases**

- Opportunities without a sales stage are not left out; they form their own unnamed label.
- No separate company permission check is made, only the permission-filtered opportunity list.

**Formula**

total per stage = sum(value in company currency * probability / 100)

**Evidence** [sales_funnel.py L175–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/sales_funnel/sales_funnel.py#L175-L215) `get_pipeline_data`

**Tests cited** `TestSalesFunnel.test_pipeline_sums_repeated_stage`

---

<a id="e-sell-rest-094"></a>

### E-SELL-REST-094 · Address And Contacts columns

`report` · trigger `report:Address And Contacts` · applies to Customer, Supplier, Sales Partner, Lead, Address, Contact · confidence high

The columns are the party, the party's grouping value (`customer_group`, `supplier_group`, `partner_type` for a Sales Partner or `status` for a Lead), a hidden address link followed by address line 1, line 2, postal code, city, state, country and the primary address flag, then a hidden contact link followed by first name, last name, designation, phone, mobile number, email and the primary contact flag. When the party name column applies, it is inserted as the third column.

**Edge cases**

- Without a party type the column builder still runs and produces placeholder party columns while the report has no rows.

**Evidence** [address_and_contacts.py L37–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/address_and_contacts/address_and_contacts.py#L37-L69) `get_columns`; [address_and_contacts.py L175–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/address_and_contacts/address_and_contacts.py#L175-L185) `get_party_group`; [address_and_contacts.py L8–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/address_and_contacts/address_and_contacts.py#L8-L29) `<module>`

**Tests cited** `TestAddressAndContacts.test_lead_uses_its_own_name_field`

---

<a id="e-sell-rest-095"></a>

### E-SELL-REST-095 · When the party name column is shown

`report` · trigger `report:Address And Contacts` · applies to Customer, Supplier · confidence high

A separate party name column is added only for a Customer or Supplier whose naming setting is Naming Series or Auto Name: Selling Settings `cust_master_name` for customers and Buying Settings `supp_master_name` for suppliers. Sales Partners and Leads never get the column.

**Settings**

- Selling Settings `cust_master_name`; Buying Settings `supp_master_name`

**Evidence** [address_and_contacts.py L188–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/address_and_contacts/address_and_contacts.py#L188-L198) `should_add_party_name`

---

<a id="e-sell-rest-096"></a>

### E-SELL-REST-096 · Report data entry and empty party type

`report` · trigger `report:Address And Contacts` · applies to Customer, Supplier, Sales Partner, Lead · confidence high

The report reads the party type and optional party name from the filters, derives the grouping field for the party type and builds the rows. Without a party type no rows are returned.

**Evidence** [address_and_contacts.py L72–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/address_and_contacts/address_and_contacts.py#L72-L77) `get_data`; [address_and_contacts.py L80–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/address_and_contacts/address_and_contacts.py#L80-L87) `get_party_addresses_and_contact`

---

<a id="e-sell-rest-097"></a>

### E-SELL-REST-097 · One row per party, address and contact position

`report` · trigger `report:Address And Contacts` · applies to Address, Contact · confidence medium

Parties are taken from a permission-filtered list of the party type, limited to the chosen party when one is given, with the group field and the name field (`customer_name`, `supplier_name`, `partner_name` or `lead_name`). A party with neither address nor contact gets one row with blank address and contact cells. Otherwise the party gets as many rows as the larger of its address count and contact count; address and contact are paired only by position, and the shorter list is padded with blanks.

**Edge cases**

- Pairing an address with a contact on the same row does not mean they are related.

**Evidence** [address_and_contacts.py L89–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/address_and_contacts/address_and_contacts.py#L89-L141) `get_party_addresses_and_contact`; [address_and_contacts.py L164–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/address_and_contacts/address_and_contacts.py#L164-L172) `get_party_name_field`

---

<a id="e-sell-rest-098"></a>

### E-SELL-REST-098 · Addresses and contacts linked to the parties

`report` · trigger `called-by:get_party_addresses_and_contact` · applies to Address, Contact · confidence high

Addresses and contacts are fetched separately through permission-filtered lists, matched by their dynamic link rows (link document type equal to the party type and link name in the party list), and attached to each linked party. A record linked to several listed parties appears under each. The fields returned are those of the report field map.

**Edge cases**

- Because permission-filtered lists are used, a user without read access to Address or Contact is refused by the framework.

**Evidence** [address_and_contacts.py L144–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/address_and_contacts/address_and_contacts.py#L144-L157) `get_party_details`

---

<a id="e-sell-rest-099"></a>

### E-SELL-REST-099 · Packing stock report rows and totals

`report` · trigger `report:Available Stock for Packing Items` · applies to Product Bundle, Item, Warehouse · confidence high

For each bundle that can be assembled, the report lists one row per warehouse with the bundle item code, name, description, stock unit, warehouse and number of bundles. A bundle whose item record cannot be read back is skipped. After the last warehouse of a bundle a total row labelled Total is added, holding the sum of the bundle counts across warehouses.

**Edge cases**

- The total row is added inside the branch for a non-zero quantity; since only non-zero counts are kept, every listed bundle gets one.
- Bundles are listed in item code order, but the order of warehouses within a bundle follows an unordered set and is not fixed.

**Evidence** [available_stock_for_packing_items.py L14–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/available_stock_for_packing_items/available_stock_for_packing_items.py#L14-L45) `execute`

---

<a id="e-sell-rest-100"></a>

### E-SELL-REST-100 · Item details for packable bundles

`report` · trigger `called-by:execute` · applies to Item · confidence high

Item name, description and stock unit are read for the bundle item codes without a permission filter; with no codes nothing is queried.

**Evidence** [available_stock_for_packing_items.py L61–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/available_stock_for_packing_items/available_stock_for_packing_items.py#L61-L71) `get_item_details`

---

<a id="e-sell-rest-101"></a>

### E-SELL-REST-101 · Packable bundle quantity per warehouse

`calculation` · trigger `report:Available Stock for Packing Items` · applies to Product Bundle, Bin · confidence high

Only bundles that are not disabled are considered, restricted to bundle items the user's companies may use. Component quantities are converted to stock units and summed per bundle and component, so a repeated component counts its total. For every warehouse that has a bin for any listed component, the bundle count is the minimum over its components of projected quantity divided by quantity per bundle, where a component without a bin there counts as 0 and a component with zero quantity per bundle is ignored. The minimum is rounded to 9 decimals, floored to a whole number and raised to at least 0; only positive counts are kept.

**Edge cases**

- Components shared by several bundles are not allocated between them; each bundle is computed as if it had all the stock.

**Formula**

bundles = max(0, floor(round(min over components (projected_qty / stock-unit quantity per bundle), 9)))

**Evidence** [available_stock_for_packing_items.py L74–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/available_stock_for_packing_items/available_stock_for_packing_items.py#L74-L127) `get_item_warehouse_quantity_map`

**Tests cited** `TestAvailableStockForPackingItems.test_min_over_components_binds`, `TestAvailableStockForPackingItems.test_fractional_bundles_are_floored`, `TestAvailableStockForPackingItems.test_fractional_stock_not_lost_to_float_error`, `TestAvailableStockForPackingItems.test_repeated_component_uses_total_qty`, `TestAvailableStockForPackingItems.test_inactive_bundle_excluded`, `TestAvailableStockForPackingItems.test_negative_projected_drops_row`

---

<a id="e-sell-rest-102"></a>

### E-SELL-REST-102 · Component unit conversion for packing stock

`calculation` · trigger `called-by:get_item_warehouse_quantity_map` · applies to Product Bundle, Item · confidence high

A component row quantity is multiplied by the factor from the row unit to the item stock unit. The factor is 1 when the row has no unit or uses the stock unit. Otherwise it is taken from the unit conversion table of the item, preferred over that of its template item; failing that from the general unit-to-unit conversion factors; and it is 1 when neither gives a non-zero value.

**Evidence** [packed_item.py L429–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L429-L433) `get_component_conversion_factor`; [available_stock_for_packing_items.py L92–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/available_stock_for_packing_items/available_stock_for_packing_items.py#L92-L97) `get_item_warehouse_quantity_map`; [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`

**Tests cited** `TestAvailableStockForPackingItems.test_component_qty_is_converted_to_stock_uom`

---

<a id="e-sell-rest-103"></a>

### E-SELL-REST-103 · Company restriction on bundle and item lists

`permission` · trigger `called-by:reports that call get_allowed_masters_condition` · applies to Item, Customer, Supplier · confidence high

Items, customers and suppliers can be restricted to companies. The restriction condition applies only when the user has Company user permissions that are relevant to that master and at least one record of a restrictable master has a company list. It then admits a record that is not marked `restrict_to_companies` or that lists one of the user's allowed companies.

**Evidence** [company_restriction.py L83–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L83-L97) `get_allowed_masters_condition`; [company_restriction.py L110–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L110-L123) `get_restriction_criterion`; [company_restriction.py L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L69) `get_allowed_companies`; [available_stock_for_packing_items.py L89–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/available_stock_for_packing_items/available_stock_for_packing_items.py#L89-L90) `get_item_warehouse_quantity_map`

---

<a id="e-sell-rest-104"></a>

### E-SELL-REST-104 · Bins read for packing stock, limited to permitted warehouses

`permission` · trigger `called-by:get_item_warehouse_quantity_map` · applies to Bin, Warehouse · confidence high

Bins of the component items are read with their projected quantity. If the user has warehouse user permissions that apply to Bin, only those warehouses are included; an empty permission set means no restriction. Warehouses of all companies are otherwise included.

**Evidence** [available_stock_for_packing_items.py L130–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/available_stock_for_packing_items/available_stock_for_packing_items.py#L130-L141) `get_component_bins`; [available_stock_for_packing_items.py L144–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/available_stock_for_packing_items/available_stock_for_packing_items.py#L144-L148) `get_user_permitted_warehouses`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-105"></a>

### E-SELL-REST-105 · Customer acquisition report columns and view choice

`report` · trigger `report:Customer Acquisition and Loyalty` · applies to Customer, Sales Invoice · confidence high

A from date later than the to date is refused. The report shows new customers, repeat customers, their total, new customer revenue, repeat customer revenue and total revenue. View type Monthly groups by month; any other value groups by territory.

**Refused when**

- From date is after to date.

**Evidence** [customer_acquisition_and_loyalty.py L13–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_acquisition_and_loyalty/customer_acquisition_and_loyalty.py#L13-L57) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-sell-rest-106"></a>

### E-SELL-REST-106 · Classifying invoices into new and repeat customers

`calculation` · trigger `called-by:get_data_by_time; called-by:get_data_by_territory` · applies to Sales Invoice, Customer · confidence high

All submitted sales invoices dated up to the to date are read, ordered by posting date then name, with no lower date limit. A customer's acquisition is the month (or, in the territory view, the territory) and date of the first non-return invoice. An invoice dated before the from date is not counted. Otherwise it counts as new when its month or territory equals the acquisition key and the acquisition date is on or after the from date, and as repeat in every other case. Each customer adds 1 to the headcount once per key and class, only for non-return invoices; every invoice, returns included, adds its company-currency grand total (`base_grand_total`) to the revenue.

**Conditions**

- Companies and permitted customers narrow the invoices: see the scoping rules.

**Edge cases**

- A customer whose only invoices are returns is classed as repeat and contributes revenue without headcount.
- Grand totals of different company currencies would be added together if several companies are included.
- In the territory view every counted invoice of the customer in the acquisition territory counts as new when the acquisition date is within the range.
- In the territory view, invoices with no territory are classified but never shown because only existing territories are listed.
- Opening invoices are not excluded from either counts or revenue.

**Evidence** [customer_acquisition_and_loyalty.py L159–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_acquisition_and_loyalty/customer_acquisition_and_loyalty.py#L159-L211) `get_customer_stats`

**Tests cited** `TestCustomerAcquisitionAndLoyalty.test_new_vs_repeat_classification`, `TestCustomerAcquisitionAndLoyalty.test_credit_note_nets_revenue_without_counting`, `TestCustomerAcquisitionAndLoyalty.test_territory_tree_view_classification`

---

<a id="e-sell-rest-107"></a>

### E-SELL-REST-107 · Company and customer scope of the acquisition report

`permission` · trigger `called-by:get_customer_stats` · applies to Sales Invoice, Company, Customer · confidence high

The selected company is used when given; a user restricted to other companies is refused. With no company the user's permitted companies are used, or all companies when unrestricted. A user restricted to certain customers sees only their invoices. Restrictions are applied directly to the query because the report does not require read permission on Sales Invoice.

**Refused when**

- The user selects a company outside their company permissions.

**Evidence** [customer_acquisition_and_loyalty.py L214–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_acquisition_and_loyalty/customer_acquisition_and_loyalty.py#L214-L224) `get_companies`; [customer_acquisition_and_loyalty.py L227–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_acquisition_and_loyalty/customer_acquisition_and_loyalty.py#L227-L229) `get_permitted_customers`; [customer_acquisition_and_loyalty.py L170–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_acquisition_and_loyalty/customer_acquisition_and_loyalty.py#L170-L178) `get_customer_stats`

**Tests cited** `TestCustomerAcquisitionAndLoyalty.test_company_restricted_user`

---

<a id="e-sell-rest-108"></a>

### E-SELL-REST-108 · Reading restriction values from user permissions

`permission` · trigger `called-by:get_companies; called-by:get_permitted_customers` · applies to Company, Customer · confidence high

The permitted values of a master are the user permission entries for it that apply to all document types or specifically to Sales Invoice. No such entry means unrestricted.

**Evidence** [customer_acquisition_and_loyalty.py L232–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_acquisition_and_loyalty/customer_acquisition_and_loyalty.py#L232-L240) `get_permitted_values`

---

<a id="e-sell-rest-109"></a>

### E-SELL-REST-109 · Monthly view of customer acquisition

`report` · trigger `report:Customer Acquisition and Loyalty` · applies to Sales Invoice · confidence medium

One row is produced for every calendar month from the month of the from date to the month of the to date, including months without sales, which show zeros. Each row has the year, month name, new and repeat headcounts, their sum, both revenues and their sum.

**Edge cases**

- The first and last months are limited by the exact from and to dates through the invoice filtering, not extended to whole months.

**Evidence** [customer_acquisition_and_loyalty.py L60–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_acquisition_and_loyalty/customer_acquisition_and_loyalty.py#L60-L100) `get_data_by_time`

---

<a id="e-sell-rest-110"></a>

### E-SELL-REST-110 · Territory view of customer acquisition

`report` · trigger `report:Customer Acquisition and Loyalty` · applies to Territory, Sales Invoice · confidence high

Every territory is listed in tree order with its indent depth; root territories are bold. Each territory starts with its own figures, and then, processing the deepest first, every numeric figure is added into its parent, so a parent shows its own plus all descendants' figures. All territories are read without any permission filter, and the automatic total row of the grid is suppressed.

**Edge cases**

- Because headcounts are counted per territory, a customer invoiced in two child territories is counted twice in the parent.

**Evidence** [customer_acquisition_and_loyalty.py L103–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_acquisition_and_loyalty/customer_acquisition_and_loyalty.py#L103-L156) `get_data_by_territory`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-rest-111"></a>

### E-SELL-REST-111 · Customer credit balance rows

`report` · trigger `report:Customer Credit Balance` · applies to Customer, Company · confidence high

After a company permission check, each listed customer gets the credit limit, outstanding amount, credit balance (limit minus outstanding), the bypass-at-sales-order flag, frozen flag and disabled flag. When a customer bypasses the credit check at Sales Order, the sales order part of the outstanding counts only delivered and unbilled value. Customers whose resolved credit limit is zero are not shown.

**Settings**

- Selling Settings `cust_master_name` = Naming Series adds the customer name to each row.

**Refused when**

- The user lacks access to the company.

**Formula**

balance = credit_limit - outstanding

**Evidence** [customer_credit_balance.py L13–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_credit_balance/customer_credit_balance.py#L13-L60) `execute`; [trial_balance.py L51–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L51-L67) `validate_company_permission`

---

<a id="e-sell-rest-112"></a>

### E-SELL-REST-112 · Credit balance columns

`report` · trigger `report:Customer Credit Balance` · applies to Customer · confidence high

Columns are customer, credit limit, outstanding amount, credit balance, bypass credit check at Sales Order, is frozen and disabled. A customer name column is inserted second when customer naming is Naming Series.

**Evidence** [customer_credit_balance.py L63–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_credit_balance/customer_credit_balance.py#L63-L77) `get_columns`

---

<a id="e-sell-rest-113"></a>

### E-SELL-REST-113 · Which customers enter the credit balance report

`report` · trigger `called-by:execute` · applies to Customer, Customer Credit Limit · confidence high

The credit balance report builds its customer list by joining each Customer to that customer's own `Customer Credit Limit` row for the selected company, optionally restricted to one customer. When the company-wide `credit_limit` of the Company is zero or empty, only customers that have their own limit row for the company, or whose own `customer_group` has a limit greater than 0 for the company, are kept; limits set on a parent group are not considered here. When the company-wide limit is non-zero, every customer is listed. No user permission or company restriction is applied to the customer query, disabled and frozen customers are included, and no sort order is set.

**Edge cases**

- A customer whose own limit row holds 0 is still selected here, because the row exists; whether it is shown is decided afterwards from the resolved limit (see [E-SELL-REST-111](/kb/rules/e-sell-rest-1/#e-sell-rest-111)).
- The row in `Customer Credit Limit` counts only when its `parenttype` matches Customer (for own rows) or Customer Group (for group rows) and its `company` is the selected one.

**Evidence** [customer_credit_balance.py L80–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_credit_balance/customer_credit_balance.py#L80-L109) `get_details`

**Tests cited** `TestCustomerCreditBalance.test_get_details_lists_customer_with_group_level_limit`, `TestCustomerCreditBalance.test_get_details_lists_customer_with_company_wide_limit`, `TestCustomerCreditBalance.test_get_details_excludes_other_company_credit_limit`

---

<a id="e-sell-rest-114"></a>

### E-SELL-REST-114 · Resolving a customer credit limit

`calculation` · trigger `called-by:customer_credit_balance.execute` · applies to Customer, Customer Group, Company · confidence high

The limit is the customer's own limit for the company; if that is zero or absent, the customer group's limit for the company; if still zero, the company's default `credit_limit`. The bypass flag is true if the customer row sets it, or, when the group row is consulted, if the group row sets it.

**Edge cases**

- Only the immediate customer group is consulted, not its parent groups; a bypass flag on the customer row stays in force even when the limit itself comes from the group or company.

**Evidence** [customer.py L1072–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1072-L1101) `get_credit_limit_settings`; [customer_credit_balance.py L25–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_credit_balance/customer_credit_balance.py#L25-L31) `execute`

---

<a id="e-sell-rest-115"></a>

### E-SELL-REST-115 · Customer outstanding used by the credit balance

`calculation` · trigger `called-by:customer_credit_balance.execute` · applies to GL Entry, Sales Order, Delivery Note, Sales Invoice · confidence high

Outstanding is the sum of three parts. First, debit minus credit of non-cancelled general ledger entries of the customer in the company. Second, the unbilled part of submitted sales orders that are under 100 percent billed and not Closed: grand total times the unbilled percentage, or with bypass, only the share of each line delivered beyond what is billed, taken over orders with a positive net total and lines with a positive amount. Third, the unbilled and unreturned part of submitted delivery notes (not Closed or Stopped) whose lines are not tied to a sales order or sales invoice, prorated from net amounts to the grand total. For the third part, billed quantity comes from submitted invoice lines of the customer and company, where a return invoice counts only if `update_billed_amount_in_delivery_note` is set on it (a credit against a return delivery then lowers the billed quantity of the original delivery line). All amounts are in company currency.

**Conditions**

- Delivery notes count only with a positive net total (`base_net_total`), and only lines whose stock quantity exceeds the billed plus returned quantity.

**Steps**

1. Billed quantity per delivery line comes from submitted invoice lines of the customer and company, excluding return invoices unless they update the billed amount of the delivery note; a credit against a return delivery reduces the billed quantity of the original line.
2. In the bypass case an order line share is the delivered fraction minus the billed fraction, not below 0, and only lines with positive amount and delivered quantity of orders with positive net total count.

**Formula**

outstanding = ledger balance + unbilled sales orders + unbilled delivery notes

**Evidence** [customer.py L921–943](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L921-L943) `get_customer_outstanding`; [customer.py L978–1019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L978-L1019) `get_customer_outstanding`; [customer.py L1022–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1022-L1061) `get_sales_order_outstanding`; [customer_credit_balance.py L25–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_credit_balance/customer_credit_balance.py#L25-L31) `execute`; [customer.py L950–977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L950-L977) `get_customer_outstanding`

---

<a id="e-sell-rest-116"></a>

### E-SELL-REST-116 · Customer-wise item price requires a customer

`validation` · trigger `report:Customer-wise Item Price` · applies to Customer · confidence high

The report refuses to run without a customer; otherwise it returns item code, item name, selling rate, available stock and price list columns.

**Refused when**

- No customer is selected.

**Evidence** [customer_wise_item_price.py L15–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_wise_item_price/customer_wise_item_price.py#L15-L25) `execute`

**Tests cited** `TestCustomerWiseItemPrice.test_customer_filter_is_mandatory`

---

<a id="e-sell-rest-117"></a>

### E-SELL-REST-117 · Price lists consulted and rows of customer-wise item price

`report` · trigger `called-by:execute` · applies to Item, Price List · confidence high

The candidate price lists are, in this order, the selling price list resolved for the customer ([E-SELL-REST-121](/kb/rules/e-sell-rest-2/#e-sell-rest-121)) and, only when `fallback_to_default_price_list` is on in Selling Settings, the Selling Settings default `selling_price_list`. Blank entries and repeats are removed while the order is kept. Every item returned by the item query gets exactly one row with its code, name, selling rate, the price list reported for that rate and its available stock, which is left blank when the item has no stock bin. The fallback list is appended without checking that it is enabled.

**Settings**

- Selling Settings `fallback_to_default_price_list`, `selling_price_list`

**Edge cases**

- The selling rate is shown as stored on the Item Price; this report converts no currency and applies no rounding.
- With no candidate price list every item still gets a row (rate 0 and no price list, see [E-SELL-REST-118](/kb/rules/e-sell-rest-1/#e-sell-rest-118)).

**Open questions**

- Whether a disabled default price list is filtered elsewhere before its prices are read was not found: the price query shown does not test the price list's enabled flag.

**Evidence** [customer_wise_item_price.py L55–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_wise_item_price/customer_wise_item_price.py#L55-L79) `get_data`; [get_item_details.py L1542–1545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1542-L1545) `_get_item_price_query`

**Tests cited** `TestCustomerWiseItemPrice.test_falls_back_to_selling_settings_price_list`

---

<a id="e-sell-rest-118"></a>

### E-SELL-REST-118 · Selling rate resolution for a customer and item

`calculation` · trigger `called-by:get_data` · applies to Item Price · confidence high

For each item the report builds a pricing context from the customer, the item's stock unit (`stock_uom`) and today's date (`nowdate`), with no batch and no quantity. It goes through the candidate price lists in order and, for each, takes only the single top-ranked Item Price ([E-SELL-REST-119](/kb/rules/e-sell-rest-1/#e-sell-rest-119)). The first list whose top price has a non-zero `price_list_rate` supplies the rate. A list whose top-ranked price is zero is skipped even if a lower-ranked price in the same list is non-zero. If no list qualifies, the rate is 0 and the first candidate list is still shown, or no list when there are none.

**Conditions**

- At least one candidate price list exists for any lookup to run.

**Edge cases**

- The test is for non-zero, so a negative stored rate would be taken as the rate.
- No rounding is applied to the rate.

**Formula**

rate = first non-zero price_list_rate over the candidate lists, else 0

**Evidence** [customer_wise_item_price.py L82–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_wise_item_price/customer_wise_item_price.py#L82-L92) `get_item_selling_rate`; [get_item_details.py L1489–1496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1489-L1496) `get_item_price`

**Tests cited** `TestCustomerWiseItemPrice.test_selling_rate_and_available_stock_for_item`

---

<a id="e-sell-rest-119"></a>

### E-SELL-REST-119 · Item price selection conditions

`calculation` · trigger `called-by:get_item_selling_rate` · applies to Item Price · confidence high

An Item Price qualifies for the report when its item and price list match, its `uom` is blank or equals the item's stock unit, its `batch_no` is blank (the report passes no batch), it is for this customer or has neither a customer nor a supplier, and today lies between `valid_from` and `valid_upto`. A missing `valid_from` counts as 2000-01-01 and a missing `valid_upto` as 2500-12-31. Qualifying prices are ordered descending by customer (so a customer-specific price comes before a general one), then by batch, then by `valid_from`, then by `uom` (so a price naming the unit beats a blank one), and only the first is used.

**Steps**

1. Match item and price list.
2. Apply unit, batch, party and date-validity conditions.
3. Order by customer, batch, valid-from date and unit, all descending.
4. Keep one row.

**Edge cases**

- The packing unit (`packing_unit`) is read but no quantity multiple is checked, since the report has no quantity.

**Evidence** [get_item_details.py L1535–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1535-L1577) `_get_item_price_query`; [get_item_details.py L1575–1585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1575-L1585) `_order_item_prices`; [get_item_details.py L1479–1496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1479-L1496) `get_item_price`; [customer_wise_item_price.py L82–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_wise_item_price/customer_wise_item_price.py#L82-L92) `get_item_selling_rate`

**Tests cited** `TestCustomerWiseItemPrice.test_other_customers_special_price_is_not_shown`, `TestCustomerWiseItemPrice.test_expired_and_other_uom_prices_are_ignored`

---

<a id="e-sell-rest-120"></a>

### E-SELL-REST-120 · Available stock in customer-wise item price

`calculation` · trigger `called-by:get_data` · applies to Bin · confidence high

Available stock is the sum of actual quantity over all warehouse bins of the item, across all companies and without warehouse permission filtering; an item with no bin has no value.

**Evidence** [customer_wise_item_price.py L95–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/customer_wise_item_price/customer_wise_item_price.py#L95-L99) `get_item_stock_map`

---
