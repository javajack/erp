---
title: "Items, item details lookup, prices, warehouses and stock settings"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 6
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (8,985 lines of logic in 67 files). **505 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Line-by-line re-read after those audits: **in progress**. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This chapter follows ERPNext version 16 at commit `3eb2a9435466b6b12667f37d0ef8318ba4f0ca35`, reviewed on 26 December 2026. It covers the catalogue, warehouse hierarchy, transaction line lookup, price maintenance, inventory dimensions, replenishment and the effective standard cost of an item. A form can look up a price and also write an Item Price. A cost submission can create and submit a second document. Both observations matter when designing transaction boundaries.

The two item detail endpoints serve different purposes. [E-STK-ITEM-102](/kb/rules/e-stk-item-1/#e-stk-item-102) returns the item record with company defaults. [E-STK-ITEM-205](/kb/rules/e-stk-item-2/#e-stk-item-205) begins a transaction-specific calculation that can select taxes, allocate serial numbers and price a row. The callable methods table identifies both by module.

## Entities

Each reference in the last column covers identity, applicable role grants and field metadata. A child row belongs to its parent document. Only Item Standard Cost has a submission lifecycle in this package.

| Entity | What it represents | Key data | Relations | Lifecycle flags | Rules |
|---|---|---|---|---|---|
| Company Restriction | Company access grant | Company | Item, Customer or Supplier | Child | [E-STK-ITEM-318](/kb/rules/e-stk-item-3/#e-stk-item-318) through [E-STK-ITEM-319](/kb/rules/e-stk-item-3/#e-stk-item-319) |
| Customs Tariff Number | Trade classification | Tariff number, description | Item | Renamable | [E-STK-ITEM-320](/kb/rules/e-stk-item-3/#e-stk-item-320) through [E-STK-ITEM-322](/kb/rules/e-stk-item-3/#e-stk-item-322) |
| Inventory Dimension | Additional stock analysis axis | Reference, scope, direction, conditions | Transaction rows and ledger fields | Ordinary | [E-STK-ITEM-323](/kb/rules/e-stk-item-3/#e-stk-item-323) through [E-STK-ITEM-327](/kb/rules/e-stk-item-3/#e-stk-item-327) |
| Item | Product or service | Code, stock unit, flags, group | Template, defaults, prices, taxes | Renamable | [E-STK-ITEM-328](/kb/rules/e-stk-item-3/#e-stk-item-328) through [E-STK-ITEM-348](/kb/rules/e-stk-item-3/#e-stk-item-348) |
| Item Alternative | Substitution approval | Source, replacement, direction | Two items | Ordinary | [E-STK-ITEM-349](/kb/rules/e-stk-item-3/#e-stk-item-349) through [E-STK-ITEM-351](/kb/rules/e-stk-item-3/#e-stk-item-351) |
| Item Attribute | Variant property | Name, mode, bounds, increment | Value rows and variants | Renamable | [E-STK-ITEM-352](/kb/rules/e-stk-item-3/#e-stk-item-352) through [E-STK-ITEM-355](/kb/rules/e-stk-item-3/#e-stk-item-355) |
| Item Attribute Value | Discrete choice | Value, abbreviation | Item Attribute | Child | [E-STK-ITEM-356](/kb/rules/e-stk-item-3/#e-stk-item-356) through [E-STK-ITEM-357](/kb/rules/e-stk-item-3/#e-stk-item-357) |
| Item Barcode | Scannable identity | Unique barcode, format, unit | Item | Child | [E-STK-ITEM-358](/kb/rules/e-stk-item-3/#e-stk-item-358) through [E-STK-ITEM-359](/kb/rules/e-stk-item-3/#e-stk-item-359) |
| Item Customer Detail | Customer reference | Reference code | Customer or group and Item | Child | [E-STK-ITEM-360](/kb/rules/e-stk-item-3/#e-stk-item-360) through [E-STK-ITEM-361](/kb/rules/e-stk-item-4/#e-stk-item-361) |
| Item Default | Company defaults | Accounts, centers, supplier, warehouse | Item and Company | Child | [E-STK-ITEM-362](/kb/rules/e-stk-item-4/#e-stk-item-362) through [E-STK-ITEM-367](/kb/rules/e-stk-item-4/#e-stk-item-367) |
| Item Lead Time | Capacity and lead inputs | Times, yield, workstations | Unique Item link | Renamable | [E-STK-ITEM-368](/kb/rules/e-stk-item-4/#e-stk-item-368) through [E-STK-ITEM-372](/kb/rules/e-stk-item-4/#e-stk-item-372) |
| Item Manufacturer | Manufacturer part mapping | Part number, default flag | Item and Manufacturer | Ordinary | [E-STK-ITEM-373](/kb/rules/e-stk-item-4/#e-stk-item-373) through [E-STK-ITEM-376](/kb/rules/e-stk-item-4/#e-stk-item-376) |
| Item Price | Quoted rate | Rate, unit, pack, dates, currency | List, item, parties and batch | Ordinary | [E-STK-ITEM-377](/kb/rules/e-stk-item-4/#e-stk-item-377) through [E-STK-ITEM-382](/kb/rules/e-stk-item-4/#e-stk-item-382) |
| Item Quality Inspection Parameter | Inspection criterion | Specification, formula, limits | Quality Inspection Parameter and group | Child | [E-STK-ITEM-383](/kb/rules/e-stk-item-4/#e-stk-item-383) through [E-STK-ITEM-385](/kb/rules/e-stk-item-4/#e-stk-item-385) |
| Item Reorder | Replenishment instruction | Level, quantity, request type | Item and destination or group | Child | [E-STK-ITEM-386](/kb/rules/e-stk-item-4/#e-stk-item-386) through [E-STK-ITEM-387](/kb/rules/e-stk-item-4/#e-stk-item-387) |
| Item Standard Cost | Effective company valuation | Rate, effective date, series | Item, Company, reconciliation and amended record | Submittable | [E-STK-ITEM-388](/kb/rules/e-stk-item-4/#e-stk-item-388) through [E-STK-ITEM-391](/kb/rules/e-stk-item-4/#e-stk-item-391) |
| Item Supplier | Supplier reference | Part number | Supplier and Item | Child | [E-STK-ITEM-392](/kb/rules/e-stk-item-4/#e-stk-item-392) through [E-STK-ITEM-393](/kb/rules/e-stk-item-4/#e-stk-item-393) |
| Item Tax | Tax applicability | Start date, category, rate range | Item Tax Template | Child | [E-STK-ITEM-394](/kb/rules/e-stk-item-4/#e-stk-item-394) through [E-STK-ITEM-395](/kb/rules/e-stk-item-4/#e-stk-item-395) |
| Item Variant | Attribute pair | Attribute and value | Item Attribute | Child | [E-STK-ITEM-396](/kb/rules/e-stk-item-4/#e-stk-item-396) through [E-STK-ITEM-397](/kb/rules/e-stk-item-4/#e-stk-item-397) |
| Item Variant Attribute | Template or variant property | Value, numeric configuration, disabled flag | Attribute and template | Child | [E-STK-ITEM-398](/kb/rules/e-stk-item-4/#e-stk-item-398) through [E-STK-ITEM-400](/kb/rules/e-stk-item-4/#e-stk-item-400) |
| Item Variant Settings | Propagation policy | Unit and rename switches | Variant Field rows | Singleton | [E-STK-ITEM-401](/kb/rules/e-stk-item-4/#e-stk-item-401) through [E-STK-ITEM-403](/kb/rules/e-stk-item-4/#e-stk-item-403) |
| Item Website Specification | Web detail | Label and description | Parent specification table | Child | [E-STK-ITEM-404](/kb/rules/e-stk-item-4/#e-stk-item-404) through [E-STK-ITEM-405](/kb/rules/e-stk-item-4/#e-stk-item-405) |
| Manufacturer | Producer identity | Short name, country, website | Item Manufacturer and contacts | Renamable | [E-STK-ITEM-406](/kb/rules/e-stk-item-4/#e-stk-item-406) through [E-STK-ITEM-409](/kb/rules/e-stk-item-4/#e-stk-item-409) |
| Price List | Pricing scope | Currency, directions, unit policy | Prices and countries | Renamable | [E-STK-ITEM-410](/kb/rules/e-stk-item-4/#e-stk-item-410) through [E-STK-ITEM-413](/kb/rules/e-stk-item-4/#e-stk-item-413) |
| Price List Country | Geographic eligibility | Country | Price List | Child | [E-STK-ITEM-414](/kb/rules/e-stk-item-4/#e-stk-item-414) through [E-STK-ITEM-415](/kb/rules/e-stk-item-4/#e-stk-item-415) |
| Stock Settings | Site inventory policy | Naming, valuation, tracking, reservations | Company and item defaults | Singleton | [E-STK-ITEM-416](/kb/rules/e-stk-item-4/#e-stk-item-416) through [E-STK-ITEM-428](/kb/rules/e-stk-item-4/#e-stk-item-428) |
| UOM Category | Unit family | Category name | Conversion factors | Renamable | [E-STK-ITEM-429](/kb/rules/e-stk-item-4/#e-stk-item-429) through [E-STK-ITEM-431](/kb/rules/e-stk-item-4/#e-stk-item-431) |
| UOM Conversion Detail | Item unit ratio | Unit and factor | Item and UOM | Child | [E-STK-ITEM-432](/kb/rules/e-stk-item-4/#e-stk-item-432) through [E-STK-ITEM-433](/kb/rules/e-stk-item-4/#e-stk-item-433) |
| Variant Field | Copy selection | Field name | Item Variant Settings | Child | [E-STK-ITEM-434](/kb/rules/e-stk-item-4/#e-stk-item-434) through [E-STK-ITEM-435](/kb/rules/e-stk-item-4/#e-stk-item-435) |
| Warehouse | Stock location or group | Company, tree bounds, account, disabled flag | Parent, transit location and bins | Ordinary | [E-STK-ITEM-436](/kb/rules/e-stk-item-4/#e-stk-item-436) through [E-STK-ITEM-442](/kb/rules/e-stk-item-4/#e-stk-item-442) |
| Warehouse Type | Location classification | Name, description | Warehouse | Ordinary | [E-STK-ITEM-443](/kb/rules/e-stk-item-4/#e-stk-item-443) through [E-STK-ITEM-445](/kb/rules/e-stk-item-4/#e-stk-item-445) |

## Lifecycle and states

An Item starts with a code or a generated series number. The trimmed code becomes its key. Stock, purchase, sales, manufacturing inclusion, commission and per-serial valuation start enabled. The default end date is 31 December 2099. The item list labels expiry only after the date, while server validation rejects on the date itself. Disabled status takes precedence over expiry in the list ([E-STK-ITEM-032](/kb/rules/e-stk-item-1/#e-stk-item-032), [E-STK-ITEM-094](/kb/rules/e-stk-item-1/#e-stk-item-094), [E-STK-ITEM-304](/kb/rules/e-stk-item-3/#e-stk-item-304), [E-STK-ITEM-330](/kb/rules/e-stk-item-3/#e-stk-item-330) through [E-STK-ITEM-348](/kb/rules/e-stk-item-3/#e-stk-item-348)).

A template can produce variants but cannot itself be selected as a transaction line. Usage freezes several properties even if current quantity is zero. Distinguish uncancelled ledger activity from submitted source documents, open bins, draft tracking bundles and submitted assets. Each blocks different changes ([E-STK-ITEM-042](/kb/rules/e-stk-item-1/#e-stk-item-042), [E-STK-ITEM-072](/kb/rules/e-stk-item-1/#e-stk-item-072) through [E-STK-ITEM-089](/kb/rules/e-stk-item-1/#e-stk-item-089)). The browser adds locks and prompts before the server checks ([E-STK-ITEM-287](/kb/rules/e-stk-item-3/#e-stk-item-287) through [E-STK-ITEM-296](/kb/rules/e-stk-item-3/#e-stk-item-296)).

Warehouse is a nested set. A group contains other locations. A leaf can hold balances. Conversion, disablement, reassignment and deletion use different tests. In particular a cancelled ledger entry can still prevent structural changes. Deleting a warehouse removes empty bins and clears matching item defaults. Deleting an item directly deletes its bins and prices, then deletes variants through the document lifecycle ([E-STK-ITEM-060](/kb/rules/e-stk-item-1/#e-stk-item-060), [E-STK-ITEM-186](/kb/rules/e-stk-item-2/#e-stk-item-186) through [E-STK-ITEM-204](/kb/rules/e-stk-item-2/#e-stk-item-204), [E-STK-ITEM-468](/kb/rules/e-stk-item-4/#e-stk-item-468)).

Item Standard Cost moves from draft to submitted to cancelled. The amendment link is read-only and no separate amendment exception appears in the cost controller. Changing a rate uses a later effective date. The first rate requires no active movement. Later rates cannot predate the last movement. Cancellation checks activity starting at midnight, even when revaluation sorts later that day ([E-STK-ITEM-149](/kb/rules/e-stk-item-2/#e-stk-item-149) through [E-STK-ITEM-160](/kb/rules/e-stk-item-2/#e-stk-item-160), [E-STK-ITEM-388](/kb/rules/e-stk-item-4/#e-stk-item-388) through [E-STK-ITEM-391](/kb/rules/e-stk-item-4/#e-stk-item-391)).

## Main flows

### Authorize and enrich a transaction line

1. Apply the wildcard permission hooks for inherited master references and the specific Item, Customer and Supplier hooks for direct visibility. A lack of applicable company restrictions leaves the master visible under these hooks. Tree grants include descendants unless the grant hides them ([E-STK-ITEM-487](/kb/rules/e-stk-item-5/#e-stk-item-487)). The wildcard validation hook separately checks the actual transaction company against master grants, including child rows. Master validation clears unused grants and checks permission to change each membership. The transaction check is attached to validation. The cancellation test in [E-STK-ITEM-010](/kb/rules/e-stk-item-1/#e-stk-item-010) demonstrates cancellation after a later restriction change ([E-STK-ITEM-001](/kb/rules/e-stk-item-1/#e-stk-item-001) through [E-STK-ITEM-012](/kb/rules/e-stk-item-1/#e-stk-item-012)).
2. Authorize the pricing context, infer direction and resolve the item. Barcode takes precedence over serial number. Check company, expiry, template and subcontract eligibility. The portal exception requires an actual permission-bypassing Supplier Quotation document ([E-STK-ITEM-205](/kb/rules/e-stk-item-2/#e-stk-item-205) through [E-STK-ITEM-208](/kb/rules/e-stk-item-2/#e-stk-item-208), [E-STK-ITEM-449](/kb/rules/e-stk-item-4/#e-stk-item-449) through [E-STK-ITEM-451](/kb/rules/e-stk-item-4/#e-stk-item-451)).
3. Select company defaults. Respect the warehouse overwrite switch, apply permitted fallbacks, choose the transaction unit and compute stock quantity. Resolve asset or ordinary expense, cost center, supplier, manufacturer, barcode, service interval and weight. Check the final and input warehouses before returning, including restricted links and child rows ([E-STK-ITEM-472](/kb/rules/e-stk-item-4/#e-stk-item-472), [E-STK-ITEM-488](/kb/rules/e-stk-item-5/#e-stk-item-488)) ([E-STK-ITEM-225](/kb/rules/e-stk-item-2/#e-stk-item-225) through [E-STK-ITEM-235](/kb/rules/e-stk-item-2/#e-stk-item-235), [E-STK-ITEM-242](/kb/rules/e-stk-item-3/#e-stk-item-242) through [E-STK-ITEM-246](/kb/rules/e-stk-item-3/#e-stk-item-246), [E-STK-ITEM-452](/kb/rules/e-stk-item-4/#e-stk-item-452)).
4. Search item taxes before walking the group hierarchy. Filter by company, date and range, keep highest-priority ties per category and preserve a still-valid selection. Overlay template accounts on the document tax map. Resolve party codes, withholding and blanket orders ([E-STK-ITEM-236](/kb/rules/e-stk-item-2/#e-stk-item-236) through [E-STK-ITEM-241](/kb/rules/e-stk-item-3/#e-stk-item-241), [E-STK-ITEM-261](/kb/rules/e-stk-item-3/#e-stk-item-261), [E-STK-ITEM-262](/kb/rules/e-stk-item-3/#e-stk-item-262), [E-STK-ITEM-276](/kb/rules/e-stk-item-3/#e-stk-item-276)).
5. For a mapped nonreturn with a rate lock, use the stored source line only when the caller can read its parent. A lock preserves discount and margin and suppresses list pricing and pricing rules. Otherwise choose a list price, try the selling fallback if eligible and apply pricing rules. A return bypasses the lock. For Purchase Order, Purchase Receipt and Purchase Invoice temporarily remove the customer during list pricing. Restore the customer before processing point of sale defaults. For unlocked rows process product awards while traversing candidates, then apply rate changes, margins and finally discounts. A flat discount can clear the displayed percentage ([E-STK-ITEM-209](/kb/rules/e-stk-item-2/#e-stk-item-209) through [E-STK-ITEM-214](/kb/rules/e-stk-item-2/#e-stk-item-214), [E-STK-ITEM-500](/kb/rules/e-stk-item-5/#e-stk-item-500) through [E-STK-ITEM-505](/kb/rules/e-stk-item-5/#e-stk-item-505)).
6. Resolve point of sale overrides and stock balances, then consider outward assignment. The first remaining batch must cover the whole quantity. Reserve serial priority for the linked voucher and avoid reusing numbers already present. Finish dates, bill and request amounts and remove framework fields ([E-STK-ITEM-210](/kb/rules/e-stk-item-2/#e-stk-item-210) through [E-STK-ITEM-224](/kb/rules/e-stk-item-2/#e-stk-item-224), [E-STK-ITEM-263](/kb/rules/e-stk-item-3/#e-stk-item-263) through [E-STK-ITEM-268](/kb/rules/e-stk-item-3/#e-stk-item-268), [E-STK-ITEM-453](/kb/rules/e-stk-item-4/#e-stk-item-453) through [E-STK-ITEM-455](/kb/rules/e-stk-item-4/#e-stk-item-455)).

### Maintain a price

1. Verify list direction, currency, default holders and country. A dual-use list fills only the selling default automatically. Synchronize the list's own prices and evict cached details ([E-STK-ITEM-166](/kb/rules/e-stk-item-2/#e-stk-item-166) through [E-STK-ITEM-173](/kb/rules/e-stk-item-2/#e-stk-item-173)).
2. Verify item, unit, date interval, applicable parties and batch. Compare duplicate keys after clearing inapplicable parties. Changing only the end date cannot distinguish two otherwise identical prices ([E-STK-ITEM-144](/kb/rules/e-stk-item-2/#e-stk-item-144) through [E-STK-ITEM-148](/kb/rules/e-stk-item-2/#e-stk-item-148)).
3. Select party before general prices, then batch, start date and unit. A pack of twelve fits a request for twenty-four but fails for five, allowing an older unpacked price to win. An initial candidate set with no requested quantity produces no selection. Stock-unit fallback and ignored-party retries follow separate branches ([E-STK-ITEM-252](/kb/rules/e-stk-item-3/#e-stk-item-252) through [E-STK-ITEM-258](/kb/rules/e-stk-item-3/#e-stk-item-258)).
4. On eligible lookups compare the selected stock-unit rate with the candidate for automatic maintenance. Write a changed valid rate directly or insert a general price from the transaction date. A missing exchange rate can leave a row unchanged during whole-document pricing ([E-STK-ITEM-247](/kb/rules/e-stk-item-3/#e-stk-item-247) through [E-STK-ITEM-251](/kb/rules/e-stk-item-3/#e-stk-item-251), [E-STK-ITEM-269](/kb/rules/e-stk-item-3/#e-stk-item-269) through [E-STK-ITEM-271](/kb/rules/e-stk-item-3/#e-stk-item-271)).

### Create, merge or revalue an item

1. Validate the item and normalize conversions, tracking and company defaults. On insert create eligible selling prices, then process the full opening quantity separately for each resolved company destination. The manual action has stricter permission and quantity checks ([E-STK-ITEM-033](/kb/rules/e-stk-item-1/#e-stk-item-033) through [E-STK-ITEM-041](/kb/rules/e-stk-item-1/#e-stk-item-041), [E-STK-ITEM-113](/kb/rules/e-stk-item-1/#e-stk-item-113) through [E-STK-ITEM-118](/kb/rules/e-stk-item-1/#e-stk-item-118), [E-STK-ITEM-298](/kb/rules/e-stk-item-3/#e-stk-item-298)).
2. For variants check the exact combination and numeric grid, then copy fields and derive identifiers. A change of abbreviation preserves custom codes. Value swaps use a single conditional update ([E-STK-ITEM-071](/kb/rules/e-stk-item-1/#e-stk-item-071) through [E-STK-ITEM-082](/kb/rules/e-stk-item-1/#e-stk-item-082), [E-STK-ITEM-456](/kb/rules/e-stk-item-4/#e-stk-item-456) through [E-STK-ITEM-466](/kb/rules/e-stk-item-4/#e-stk-item-466)).
3. On merge reject incompatible properties or conflicting bundles and lead times. Remove only colliding source bins. After rename check duplicate reconciliations, realign lead time, refresh purchase rate and reconstruct demand and stock for the union of warehouses. Warehouses with ledger history get full repost requests. Other existing bins only need balance and demand reconstruction. A concurrent insert can be recovered at a savepoint ([E-STK-ITEM-061](/kb/rules/e-stk-item-1/#e-stk-item-061) through [E-STK-ITEM-068](/kb/rules/e-stk-item-1/#e-stk-item-068), [E-STK-ITEM-489](/kb/rules/e-stk-item-5/#e-stk-item-489) through [E-STK-ITEM-499](/kb/rules/e-stk-item-5/#e-stk-item-499)).
4. Before cost submission inspect nonzero warehouse balances, allowing quantities from a source reconciliation to correct negatives. Clear the cached rate before revaluation. Reuse a source reconciliation or create one across all affected warehouses. Cancel through the owner to avoid double reversal ([E-STK-ITEM-153](/kb/rules/e-stk-item-2/#e-stk-item-153) through [E-STK-ITEM-159](/kb/rules/e-stk-item-2/#e-stk-item-159)).

### Add an inventory dimension

1. Validate the reference and optional parent fetch. Global scope clears specific document settings and selects both directions. Create source, transfer and rejection links as appropriate and a target on ledger and closing balances ([E-STK-ITEM-013](/kb/rules/e-stk-item-1/#e-stk-item-013) through [E-STK-ITEM-025](/kb/rules/e-stk-item-1/#e-stk-item-025)).
2. Filter applicable dimensions by movement direction, status and safe field-based expressions. Determine required fields separately, including rejected and internal transfer quantities. Ignore cancellations, service rows and nonstock sales and purchase invoices when enforcing mandatory dimensions. On returns reverse the purchase and sales sign tests for choosing the transfer field. A successful parent fallback can write the dimension back to a submitted row ([E-STK-ITEM-469](/kb/rules/e-stk-item-4/#e-stk-item-469) through [E-STK-ITEM-471](/kb/rules/e-stk-item-4/#e-stk-item-471)). The browser discards stale parent lookup responses ([E-STK-ITEM-026](/kb/rules/e-stk-item-1/#e-stk-item-026) through [E-STK-ITEM-030](/kb/rules/e-stk-item-1/#e-stk-item-030)).
3. Once an uncancelled entry uses the target, only the limited edit set remains available. Otherwise deletion removes matching custom fields, layout references and property overrides ([E-STK-ITEM-017](/kb/rules/e-stk-item-1/#e-stk-item-017) through [E-STK-ITEM-020](/kb/rules/e-stk-item-1/#e-stk-item-020)).

### Replenish stock automatically

1. After setup, check the site switch and collect active stock items whose end date still permits ordering. A variant can inherit its template's reorder rows when it has none of its own ([E-STK-ITEM-279](/kb/rules/e-stk-item-3/#e-stk-item-279), [E-STK-ITEM-280](/kb/rules/e-stk-item-3/#e-stk-item-280)).
2. Sum projected stock into every ancestor. Check the configured group or destination against its threshold. For example, with a level of ten, projection of two and configured order of five, five more would leave the balance below the threshold. The request therefore includes five plus the shortfall of eight, giving thirteen ([E-STK-ITEM-281](/kb/rules/e-stk-item-3/#e-stk-item-281), [E-STK-ITEM-282](/kb/rules/e-stk-item-3/#e-stk-item-282)).
3. Group lines by company and purpose, convert purchase quantities and submit one Material Request per nonempty group. Notify recipients from the applicable company and role grants and report failures separately ([E-STK-ITEM-283](/kb/rules/e-stk-item-3/#e-stk-item-283) through [E-STK-ITEM-286](/kb/rules/e-stk-item-3/#e-stk-item-286)).

## Calculations

| Result | Computation and boundaries | Rules |
|---|---|---|
| Stock quantity | Default a missing or zero basic quantity to one. Multiply by the unit factor and round at child stock quantity precision. The whole-list routine instead uses the supplied floating quantity without that default. | [E-STK-ITEM-228](/kb/rules/e-stk-item-2/#e-stk-item-228), [E-STK-ITEM-230](/kb/rules/e-stk-item-2/#e-stk-item-230), [E-STK-ITEM-270](/kb/rules/e-stk-item-3/#e-stk-item-270) |
| Unit factor | Item precedes compatible template. Global search uses identity, direct, reciprocal, shared source then shared target. Intermediate pairs require positive values and equal category. | [E-STK-ITEM-103](/kb/rules/e-stk-item-1/#e-stk-item-103) through [E-STK-ITEM-106](/kb/rules/e-stk-item-1/#e-stk-item-106), [E-STK-ITEM-265](/kb/rules/e-stk-item-3/#e-stk-item-265) |
| Selling price | Divide initial standard selling rate by the selling exchange rate for a foreign list and round in list currency. Transaction pricing multiplies list price by list conversion and divides by transaction conversion. | [E-STK-ITEM-037](/kb/rules/e-stk-item-1/#e-stk-item-037), [E-STK-ITEM-248](/kb/rules/e-stk-item-3/#e-stk-item-248), [E-STK-ITEM-259](/kb/rules/e-stk-item-3/#e-stk-item-259) through [E-STK-ITEM-260](/kb/rules/e-stk-item-3/#e-stk-item-260) |
| Last purchase | Compare the latest eligible order, receipt and invoice by date with ties in that order. Scale base rates by requested divided by historic conversion factor. Divide by currency rate and floor the discount difference at zero. | [E-STK-ITEM-097](/kb/rules/e-stk-item-1/#e-stk-item-097) through [E-STK-ITEM-098](/kb/rules/e-stk-item-1/#e-stk-item-098), [E-STK-ITEM-231](/kb/rules/e-stk-item-2/#e-stk-item-231) |
| Production | Workstation hours equal hours per shift times shifts times stations. Multiply hours by sixty and divide by minutes per unit. Truncate displayed units but apply yield to the unrounded value and round capacity upward. | [E-STK-ITEM-140](/kb/rules/e-stk-item-2/#e-stk-item-140), [E-STK-ITEM-307](/kb/rules/e-stk-item-3/#e-stk-item-307) |
| Projected quantity | Add actual stock, pending orders, net requests and planned output. Deduct sales, production, subcontract and plan reservations. Keep physical reserved stock separate. | [E-STK-ITEM-490](/kb/rules/e-stk-item-5/#e-stk-item-490) through [E-STK-ITEM-499](/kb/rules/e-stk-item-5/#e-stk-item-499) |
| Margin and discount | Combine unlike margins by converting the percentage to an amount on the list price. A percentage discount can apply to the margin-adjusted rate less prior discounts. | [E-STK-ITEM-504](/kb/rules/e-stk-item-5/#e-stk-item-504), [E-STK-ITEM-505](/kb/rules/e-stk-item-5/#e-stk-item-505) |
| Replenishment | If projected stock is at or below level and configured quantity still leaves it at or below level, add the entire deficit to configured quantity. Divide by the purchase factor and round up for whole units. | [E-STK-ITEM-281](/kb/rules/e-stk-item-3/#e-stk-item-281) through [E-STK-ITEM-284](/kb/rules/e-stk-item-3/#e-stk-item-284) |
| Valuation | Sum component costs per bundle unit. A stock item uses a bin or fallback item rate. Nonstock uses total submitted purchase invoice base net amount divided by total stock quantity across companies. | [E-STK-ITEM-215](/kb/rules/e-stk-item-2/#e-stk-item-215), [E-STK-ITEM-274](/kb/rules/e-stk-item-3/#e-stk-item-274) |

Floating conversion removes commas and normally yields zero on invalid input. Precision-bearing calls use the configured rounding policy. In legacy mode an exact half at nonzero precision goes toward positive infinity, including negative values. Preserve the separate modern and commercial algorithms ([E-STK-ITEM-446](/kb/rules/e-stk-item-4/#e-stk-item-446) through [E-STK-ITEM-448](/kb/rules/e-stk-item-4/#e-stk-item-448)).

When the caller needs an exchange rate, try a direct quote, a reciprocal quote with the buying and selling sides exchanged, then eligible pegs and a cached or external provider rate. An expired direct quote can therefore change the selected price even when the item price itself is still valid. Conversion uses field precision before list-to-transaction arithmetic ([E-STK-ITEM-259](/kb/rules/e-stk-item-3/#e-stk-item-259) through [E-STK-ITEM-260](/kb/rules/e-stk-item-3/#e-stk-item-260), [E-STK-ITEM-473](/kb/rules/e-stk-item-4/#e-stk-item-473) through [E-STK-ITEM-476](/kb/rules/e-stk-item-4/#e-stk-item-476)).

## Ledger postings

These controllers submit or cancel Stock Reconciliation and resolve accounts. The reconciliation controller owns ledger entry construction. The package does not construct general ledger debit and credit lines directly.

| Event | Stock basis | Account input and reversal | Rules |
|---|---|---|---|
| Opening | Set warehouse quantity at the supplied valuation, expressly allowing zero when zero is entered. | Supply a company Temporary leaf as expense account. Item deletion has no corresponding reconciliation cancellation here. | [E-STK-ITEM-041](/kb/rules/e-stk-item-1/#e-stk-item-041), [E-STK-ITEM-116](/kb/rules/e-stk-item-1/#e-stk-item-116) through [E-STK-ITEM-118](/kb/rules/e-stk-item-1/#e-stk-item-118) |
| Standard cost change | Preserve nonzero warehouse quantities and replace unit valuation. Ten units at 100 become 1300 in value at 130. | The cost controller supplies no explicit debit or credit. Cancelling its own submitted reconciliation restores the prior valuation, 1000 in this example. | [E-STK-ITEM-155](/kb/rules/e-stk-item-2/#e-stk-item-155), [E-STK-ITEM-159](/kb/rules/e-stk-item-2/#e-stk-item-159) |
| Ordinary stock reconciliation | Untracked rows set a target balance. Tracking rows remove the old bundle at its old rate and bring in nonzero requested quantity at the new rate. | Cancellation reverses row order, negates the amount difference and distinguishes prior and replacement bundles. | [E-STK-ITEM-481](/kb/rules/e-stk-item-5/#e-stk-item-481) through [E-STK-ITEM-483](/kb/rules/e-stk-item-5/#e-stk-item-483) |
| General ledger | For each uncancelled stock entry round its signed value change to debit precision. | For gains debit inventory and credit the reconciliation difference account. For losses reverse those roles. The default difference account is the company stock adjustment account. Cancel by voucher when entries exist. | [E-STK-ITEM-480](/kb/rules/e-stk-item-4/#e-stk-item-480), [E-STK-ITEM-484](/kb/rules/e-stk-item-5/#e-stk-item-484) through [E-STK-ITEM-485](/kb/rules/e-stk-item-5/#e-stk-item-485) |
| Additional expense pair | For eligible nonopening rows sum stock value changes per detail and then round. | Debit expenses added to stock and credit its contra for a gain, reversing for losses. Reverse with the voucher. | [E-STK-ITEM-486](/kb/rules/e-stk-item-5/#e-stk-item-486) |
| Variance lookup | Choose purchase or manufacturing variance independently. | Item, group, brand then Company supply the account. The calling voucher determines the posting. | [E-STK-ITEM-161](/kb/rules/e-stk-item-2/#e-stk-item-161), [E-STK-ITEM-162](/kb/rules/e-stk-item-2/#e-stk-item-162) |

A reconciliation can also originate a standard cost. Before submitting, require a positive first rate, consistent rates for the same item and warehouse coverage for a changed rate. The reconciliation creates the linked cost before stock posting. Its cancellation removes linked costs created later only if other stock activity no longer depends on them. The flags on the two documents prevent recursive creation and cancellation ([E-STK-ITEM-477](/kb/rules/e-stk-item-4/#e-stk-item-477) through [E-STK-ITEM-479](/kb/rules/e-stk-item-4/#e-stk-item-479)).

## Validations by document

| Document | Checks | Rules |
|---|---|---|
| Item | Positive conversion factors, unit history, tracking prerequisites and series syntax, restrictions on asset and customer supply, barcode ownership, tax bands, company links and submitted use | [E-STK-ITEM-035](/kb/rules/e-stk-item-1/#e-stk-item-035) through [E-STK-ITEM-058](/kb/rules/e-stk-item-1/#e-stk-item-058), [E-STK-ITEM-078](/kb/rules/e-stk-item-1/#e-stk-item-078) through [E-STK-ITEM-091](/kb/rules/e-stk-item-1/#e-stk-item-091), [E-STK-ITEM-099](/kb/rules/e-stk-item-1/#e-stk-item-099), [E-STK-ITEM-108](/kb/rules/e-stk-item-1/#e-stk-item-108) through [E-STK-ITEM-110](/kb/rules/e-stk-item-1/#e-stk-item-110), [E-STK-ITEM-119](/kb/rules/e-stk-item-1/#e-stk-item-119) through [E-STK-ITEM-123](/kb/rules/e-stk-item-2/#e-stk-item-123) |
| Item Alternative | Directional approval, different items, stock compatibility and pair uniqueness | [E-STK-ITEM-132](/kb/rules/e-stk-item-2/#e-stk-item-132) through [E-STK-ITEM-135](/kb/rules/e-stk-item-2/#e-stk-item-135) |
| Item Attribute and Item Variant Settings | Numeric range and mode, duplicate values and abbreviations, dependent variants and unsafe copy fields | [E-STK-ITEM-136](/kb/rules/e-stk-item-2/#e-stk-item-136) through [E-STK-ITEM-139](/kb/rules/e-stk-item-2/#e-stk-item-139), [E-STK-ITEM-164](/kb/rules/e-stk-item-2/#e-stk-item-164) through [E-STK-ITEM-165](/kb/rules/e-stk-item-2/#e-stk-item-165) |
| Item Manufacturer and Item Lead Time | Unique part mapping and authorized default changes. Lead time inputs carry nonnegative metadata. | [E-STK-ITEM-140](/kb/rules/e-stk-item-2/#e-stk-item-140) through [E-STK-ITEM-143](/kb/rules/e-stk-item-2/#e-stk-item-143), [E-STK-ITEM-368](/kb/rules/e-stk-item-4/#e-stk-item-368) through [E-STK-ITEM-372](/kb/rules/e-stk-item-4/#e-stk-item-372) |
| Item Price and Price List | Price identity, date ordering, item and list eligibility, country, side and currency locks | [E-STK-ITEM-144](/kb/rules/e-stk-item-2/#e-stk-item-144) through [E-STK-ITEM-148](/kb/rules/e-stk-item-2/#e-stk-item-148), [E-STK-ITEM-166](/kb/rules/e-stk-item-2/#e-stk-item-166) through [E-STK-ITEM-173](/kb/rules/e-stk-item-2/#e-stk-item-173) |
| Stock Settings | Tracking dependencies, valuation locks, pending reposts, reservations and negative stock | [E-STK-ITEM-177](/kb/rules/e-stk-item-2/#e-stk-item-177) through [E-STK-ITEM-183](/kb/rules/e-stk-item-2/#e-stk-item-183) |
| Warehouse and Warehouse Type | Account coverage, parent, ownership, transit, open quantities and protected Transit classification | [E-STK-ITEM-188](/kb/rules/e-stk-item-2/#e-stk-item-188) through [E-STK-ITEM-198](/kb/rules/e-stk-item-2/#e-stk-item-198), [E-STK-ITEM-278](/kb/rules/e-stk-item-3/#e-stk-item-278) |
| Inventory Dimension and Item Standard Cost | Usage locks and field eligibility for dimensions, chronology, balances and ownership for rates | [E-STK-ITEM-013](/kb/rules/e-stk-item-1/#e-stk-item-013) through [E-STK-ITEM-020](/kb/rules/e-stk-item-1/#e-stk-item-020), [E-STK-ITEM-149](/kb/rules/e-stk-item-2/#e-stk-item-149) through [E-STK-ITEM-159](/kb/rules/e-stk-item-2/#e-stk-item-159) |

## Configuration switches

The table lists operational switches. The full Stock Settings field defaults, visibility and mandatory conditions appear in [E-STK-ITEM-418](/kb/rules/e-stk-item-4/#e-stk-item-418) through [E-STK-ITEM-428](/kb/rules/e-stk-item-4/#e-stk-item-428). Settings consumed by other controllers are listed there as metadata.

| Setting | Effect | Rules |
|---|---|---|
| Item naming | Item Code by default. Series mode generates ordinary codes and uses variant logic for variants. | [E-STK-ITEM-032](/kb/rules/e-stk-item-1/#e-stk-item-032), [E-STK-ITEM-174](/kb/rules/e-stk-item-2/#e-stk-item-174), [E-STK-ITEM-313](/kb/rules/e-stk-item-3/#e-stk-item-313) |
| Item Variant Settings | By default propagate edits, require matching units and disallow value renaming exceptions. | [E-STK-ITEM-071](/kb/rules/e-stk-item-1/#e-stk-item-071), [E-STK-ITEM-078](/kb/rules/e-stk-item-1/#e-stk-item-078), [E-STK-ITEM-403](/kb/rules/e-stk-item-4/#e-stk-item-403), [E-STK-ITEM-457](/kb/rules/e-stk-item-4/#e-stk-item-457), [E-STK-ITEM-461](/kb/rules/e-stk-item-4/#e-stk-item-461) |
| Company perpetual inventory and item inventory accounts | Require warehouse coverage on creation and gate item inventory overrides independently. | [E-STK-ITEM-189](/kb/rules/e-stk-item-2/#e-stk-item-189), [E-STK-ITEM-244](/kb/rules/e-stk-item-3/#e-stk-item-244) |
| Serial and batch activation | Off initially. Automatic outward bundles and explicit tracking fields default on, with FIFO selection. | [E-STK-ITEM-091](/kb/rules/e-stk-item-1/#e-stk-item-091), [E-STK-ITEM-178](/kb/rules/e-stk-item-2/#e-stk-item-178), [E-STK-ITEM-216](/kb/rules/e-stk-item-2/#e-stk-item-216), [E-STK-ITEM-314](/kb/rules/e-stk-item-3/#e-stk-item-314) |
| Stock quantity editing and unit restriction | Editing starts off for each transaction family. Enabling sets factor precision to nine. Restricting units separately enforces item conversions. | [E-STK-ITEM-080](/kb/rules/e-stk-item-1/#e-stk-item-080), [E-STK-ITEM-106](/kb/rules/e-stk-item-1/#e-stk-item-106), [E-STK-ITEM-184](/kb/rules/e-stk-item-2/#e-stk-item-184) |
| Stock reservation and negative stock | Both start off. Enabling either conflicts with the other outside tests. | [E-STK-ITEM-182](/kb/rules/e-stk-item-2/#e-stk-item-182) |
| Automatic replenishment and email | Both start off. Mail depends on successful requests and recipient eligibility. | [E-STK-ITEM-279](/kb/rules/e-stk-item-3/#e-stk-item-279) through [E-STK-ITEM-286](/kb/rules/e-stk-item-3/#e-stk-item-286) |
| Auto price insertion and replacement | Both start off. Default basis is Rate. The form can switch basis when list rates are editable. | [E-STK-ITEM-183](/kb/rules/e-stk-item-2/#e-stk-item-183), [E-STK-ITEM-249](/kb/rules/e-stk-item-3/#e-stk-item-249) through [E-STK-ITEM-251](/kb/rules/e-stk-item-3/#e-stk-item-251), [E-STK-ITEM-315](/kb/rules/e-stk-item-3/#e-stk-item-315) |
| Buying and Selling Settings | Control mapped source locks, history suppression and selling fallback. | [E-STK-ITEM-209](/kb/rules/e-stk-item-2/#e-stk-item-209), [E-STK-ITEM-213](/kb/rules/e-stk-item-2/#e-stk-item-213), [E-STK-ITEM-231](/kb/rules/e-stk-item-2/#e-stk-item-231), [E-STK-ITEM-248](/kb/rules/e-stk-item-3/#e-stk-item-248) |
| Barcode visibility and HTML cleaning | Both default on. The former changes transaction metadata and the latter can rewrite existing descriptions. | [E-STK-ITEM-034](/kb/rules/e-stk-item-1/#e-stk-item-034), [E-STK-ITEM-176](/kb/rules/e-stk-item-2/#e-stk-item-176), [E-STK-ITEM-180](/kb/rules/e-stk-item-2/#e-stk-item-180) |
| Accounts Settings `book_stock_expense_gl_entries` | Enable the extra expense and contra pair for nonopening revaluation. | [E-STK-ITEM-486](/kb/rules/e-stk-item-5/#e-stk-item-486) |
| Accounts Settings `allow_stale`, `stale_days` | With stale rates disabled the oldest acceptable quote must be strictly later than the cutoff. | [E-STK-ITEM-473](/kb/rules/e-stk-item-4/#e-stk-item-473) |
| Currency Exchange Settings `disabled` and Accounts Settings `allow_pegged_currencies_exchange_rates` | The former stops fallback after stored quotes. The latter permits peg calculations before a provider request. | [E-STK-ITEM-473](/kb/rules/e-stk-item-4/#e-stk-item-473) through [E-STK-ITEM-475](/kb/rules/e-stk-item-4/#e-stk-item-475) |
| System Settings `rounding_method`, `use_number_format_from_currency` | Select the rounding method and the source of fallback currency precision. | [E-STK-ITEM-446](/kb/rules/e-stk-item-4/#e-stk-item-446) through [E-STK-ITEM-448](/kb/rules/e-stk-item-4/#e-stk-item-448), [E-STK-ITEM-476](/kb/rules/e-stk-item-4/#e-stk-item-476) |
| System Settings `apply_strict_user_permissions` | Check empty links as well as populated ones for the warehouse access test. | [E-STK-ITEM-488](/kb/rules/e-stk-item-5/#e-stk-item-488) |
| Selling Settings `dont_reserve_sales_order_qty_on_sales_return` | Deduct returned units when rebuilding outstanding sales demand. | [E-STK-ITEM-490](/kb/rules/e-stk-item-5/#e-stk-item-490) |
| Global Defaults item search | Requires opt-in and SQLite 3.34.0 or later. | [E-STK-ITEM-124](/kb/rules/e-stk-item-2/#e-stk-item-124) through [E-STK-ITEM-131](/kb/rules/e-stk-item-2/#e-stk-item-131) |
| Stock freeze cutoff and valuation | Pending jobs block freezing. Existing ledger activity can prevent global valuation changes. | [E-STK-ITEM-179](/kb/rules/e-stk-item-2/#e-stk-item-179), [E-STK-ITEM-181](/kb/rules/e-stk-item-2/#e-stk-item-181) |

## Scheduled and background work

The daily maintenance hook calls `erpnext.stock.reorder_item.reorder_item`. It needs a company and fiscal year. Eligible variants without levels inherit template thresholds but retain their own item details. Group projected quantities include descendants. Create and submit one request per company and request type and use the latest line schedule for its header. Notify eligible purchasing and stock managers by company and send failures separately to system managers ([E-STK-ITEM-279](/kb/rules/e-stk-item-3/#e-stk-item-279) through [E-STK-ITEM-286](/kb/rules/e-stk-item-3/#e-stk-item-286)).

Item update and rename hooks maintain the registered SQLite item search index. A failed write triggers an attempted index drop so callers can resume ordinary scanning. A search returning no candidates differs from a search declining to answer. Hosts must agree on index contents ([E-STK-ITEM-124](/kb/rules/e-stk-item-2/#e-stk-item-124) through [E-STK-ITEM-131](/kb/rules/e-stk-item-2/#e-stk-item-131)).

Serialized opening above 10000 and propagation to more than 30 existing variants enqueue after commit with timeout 600. Description cleanup also queues after commit. Bulk variant creation runs immediately below ten combinations, queues through 599 and rejects 600 or more despite a lower advisory maximum ([E-STK-ITEM-038](/kb/rules/e-stk-item-1/#e-stk-item-038), [E-STK-ITEM-071](/kb/rules/e-stk-item-1/#e-stk-item-071), [E-STK-ITEM-180](/kb/rules/e-stk-item-2/#e-stk-item-180), [E-STK-ITEM-465](/kb/rules/e-stk-item-4/#e-stk-item-465)).

## Callable methods

All names below are relative to `erpnext.stock`. The listed rule is the entry point. Internal lookups may omit authorization, so expose only the public boundary.

| Method | Purpose | Rules |
|---|---|---|
| `doctype.company_restriction.company_restriction.company_query` | Company picker | [E-STK-ITEM-012](/kb/rules/e-stk-item-1/#e-stk-item-012) |
| `doctype.inventory_dimension.inventory_dimension.get_inventory_documents` | Inventory document selector | [E-STK-ITEM-021](/kb/rules/e-stk-item-1/#e-stk-item-021) |
| `doctype.inventory_dimension.inventory_dimension.get_inventory_dimensions` | Dimension catalogue | [E-STK-ITEM-028](/kb/rules/e-stk-item-1/#e-stk-item-028) |
| `doctype.inventory_dimension.inventory_dimension.delete_dimension` | Delete dimension | [E-STK-ITEM-019](/kb/rules/e-stk-item-1/#e-stk-item-019) |
| `doctype.inventory_dimension.inventory_dimension.get_parent_fields` | Parent field choices | [E-STK-ITEM-016](/kb/rules/e-stk-item-1/#e-stk-item-016) |
| `doctype.item.item.get_item_details` | Full item endpoint | [E-STK-ITEM-102](/kb/rules/e-stk-item-1/#e-stk-item-102) |
| `doctype.item.item.get_uom_conv_factor` | Direct conversion | [E-STK-ITEM-103](/kb/rules/e-stk-item-1/#e-stk-item-103), [E-STK-ITEM-104](/kb/rules/e-stk-item-1/#e-stk-item-104) |
| `doctype.item.item.get_item_attribute` | Attribute suggestions | [E-STK-ITEM-107](/kb/rules/e-stk-item-1/#e-stk-item-107) |
| `doctype.item.item.get_asset_naming_series` | Asset numbering lookup | [E-STK-ITEM-111](/kb/rules/e-stk-item-1/#e-stk-item-111) |
| `doctype.item.item.get_item_prices` | Price tab | [E-STK-ITEM-112](/kb/rules/e-stk-item-1/#e-stk-item-112) |
| `doctype.item.item.make_opening_stock_entry` | Manual opening eligibility | [E-STK-ITEM-113](/kb/rules/e-stk-item-1/#e-stk-item-113), [E-STK-ITEM-114](/kb/rules/e-stk-item-1/#e-stk-item-114), [E-STK-ITEM-116](/kb/rules/e-stk-item-1/#e-stk-item-116) |
| `doctype.item_alternative.item_alternative.get_alternative_items` | Substitute picker | [E-STK-ITEM-135](/kb/rules/e-stk-item-2/#e-stk-item-135) |
| `doctype.item_manufacturer.item_manufacturer.get_item_manufacturer_part_no` | Part lookup | [E-STK-ITEM-143](/kb/rules/e-stk-item-2/#e-stk-item-143) |
| `doctype.item_standard_cost.item_standard_cost.get_standard_cost_items` | Cost item picker | [E-STK-ITEM-163](/kb/rules/e-stk-item-2/#e-stk-item-163) |
| `doctype.stock_settings.stock_settings.get_enable_stock_uom_editing` | Editing flags | [E-STK-ITEM-185](/kb/rules/e-stk-item-2/#e-stk-item-185) |
| `doctype.warehouse.warehouse.get_children` | Tree children | [E-STK-ITEM-199](/kb/rules/e-stk-item-2/#e-stk-item-199) |
| `doctype.warehouse.warehouse.add_node` | Tree insertion | [E-STK-ITEM-200](/kb/rules/e-stk-item-2/#e-stk-item-200) |
| `doctype.warehouse.warehouse.convert_to_group_or_ledger` | Conversion command | [E-STK-ITEM-198](/kb/rules/e-stk-item-2/#e-stk-item-198) |
| `doctype.warehouse.warehouse.get_warehouses_for_reorder` | Reorder picker | [E-STK-ITEM-204](/kb/rules/e-stk-item-2/#e-stk-item-204) |
| `get_item_details.get_item_details` | Transaction lookup boundary | [E-STK-ITEM-205](/kb/rules/e-stk-item-2/#e-stk-item-205), [E-STK-ITEM-449](/kb/rules/e-stk-item-4/#e-stk-item-449), [E-STK-ITEM-450](/kb/rules/e-stk-item-4/#e-stk-item-450), [E-STK-ITEM-472](/kb/rules/e-stk-item-4/#e-stk-item-472), [E-STK-ITEM-488](/kb/rules/e-stk-item-5/#e-stk-item-488) |
| `get_item_details.get_item_tax_info` | Bulk tax lookup | [E-STK-ITEM-236](/kb/rules/e-stk-item-2/#e-stk-item-236) |
| `get_item_details.get_item_tax_template` | Tax hierarchy | [E-STK-ITEM-237](/kb/rules/e-stk-item-2/#e-stk-item-237) |
| `get_item_details.get_item_tax_map` | Tax account map | [E-STK-ITEM-241](/kb/rules/e-stk-item-3/#e-stk-item-241) |
| `get_item_details.calculate_service_end_date` | Deferred service interval | [E-STK-ITEM-242](/kb/rules/e-stk-item-3/#e-stk-item-242) |
| `get_item_details.get_batch_based_item_price` | Exact batch pricing | [E-STK-ITEM-254](/kb/rules/e-stk-item-3/#e-stk-item-254), [E-STK-ITEM-449](/kb/rules/e-stk-item-4/#e-stk-item-449) |
| `get_item_details.get_pos_profile` | Profile lookup | [E-STK-ITEM-264](/kb/rules/e-stk-item-3/#e-stk-item-264) |
| `get_item_details.get_conversion_factor` | Unit conversion endpoint | [E-STK-ITEM-265](/kb/rules/e-stk-item-3/#e-stk-item-265) |
| `get_item_details.get_projected_qty` | Projected quantity | [E-STK-ITEM-266](/kb/rules/e-stk-item-3/#e-stk-item-266) |
| `get_item_details.get_bin_details` | Bin snapshot | [E-STK-ITEM-267](/kb/rules/e-stk-item-3/#e-stk-item-267) |
| `get_item_details.get_batch_qty` | Batch balance | [E-STK-ITEM-268](/kb/rules/e-stk-item-3/#e-stk-item-268) |
| `get_item_details.apply_price_list` | Apply list to document | [E-STK-ITEM-269](/kb/rules/e-stk-item-3/#e-stk-item-269), [E-STK-ITEM-449](/kb/rules/e-stk-item-4/#e-stk-item-449) |
| `get_item_details.get_default_bom` | Default bill | [E-STK-ITEM-272](/kb/rules/e-stk-item-3/#e-stk-item-272) |
| `get_item_details.get_valuation_rate` | Valuation access | [E-STK-ITEM-273](/kb/rules/e-stk-item-3/#e-stk-item-273) |
| `get_item_details.get_serial_no` | Serial compatibility endpoint | [E-STK-ITEM-275](/kb/rules/e-stk-item-3/#e-stk-item-275) |
| `get_item_details.get_blanket_order_details` | Blanket order selection | [E-STK-ITEM-276](/kb/rules/e-stk-item-3/#e-stk-item-276), [E-STK-ITEM-449](/kb/rules/e-stk-item-4/#e-stk-item-449) |

## India-specific behaviour

No package branch selects India by country or applies a local statutory rate. A customs tariff link, party withholding categories and price list country restrictions are general mechanisms ([E-STK-ITEM-173](/kb/rules/e-stk-item-2/#e-stk-item-173), [E-STK-ITEM-262](/kb/rules/e-stk-item-3/#e-stk-item-262), [E-STK-ITEM-320](/kb/rules/e-stk-item-3/#e-stk-item-320) through [E-STK-ITEM-322](/kb/rules/e-stk-item-3/#e-stk-item-322)).

## Reports

The Item dashboard answers how often stock moved. Its heatmap filters by item and uncancelled entries strictly newer than the date one year before database today. The date key is a Unix timestamp and the value is the count of ledger rows on that date. It has no upper date cutoff ([E-STK-ITEM-093](/kb/rules/e-stk-item-1/#e-stk-item-093), [E-STK-ITEM-467](/kb/rules/e-stk-item-4/#e-stk-item-467)).

The embedded price view answers which prices have not ended. It returns up to ten permitted rows by list and signals overflow. It shows direction, customer or supplier, currency-formatted rate, unit and end date. Future starts are possible ([E-STK-ITEM-112](/kb/rules/e-stk-item-1/#e-stk-item-112), [E-STK-ITEM-297](/kb/rules/e-stk-item-3/#e-stk-item-297)). Stock Balance, Stock Ledger, Stock Projected Qty, Item Variant Details and General Ledger are navigation targets. Their report computations live outside this package ([E-STK-ITEM-291](/kb/rules/e-stk-item-3/#e-stk-item-291), [E-STK-ITEM-292](/kb/rules/e-stk-item-3/#e-stk-item-292), [E-STK-ITEM-304](/kb/rules/e-stk-item-3/#e-stk-item-304), [E-STK-ITEM-316](/kb/rules/e-stk-item-3/#e-stk-item-316)).

## Porting notes

- Keep previous document snapshots through validation. Several checks distinguish an unchanged legacy value from a newly enabled one. Preserve the order of validation, insert, update, submission, cancellation and post-commit callbacks.
- Maintain atomicity across direct child writes, generated custom fields, nested set changes and generated reconciliations. The merge temporarily changes a global negative-stock switch without a local guaranteed restoration path. Replenishment catches exceptions per group without an explicit group rollback ([E-STK-ITEM-068](/kb/rules/e-stk-item-1/#e-stk-item-068), [E-STK-ITEM-283](/kb/rules/e-stk-item-3/#e-stk-item-283)).
- Preserve microsecond posting order and creation tie breaks. The rate chronology and duplicate queries do not themselves serialize simultaneous inserts. Serial selection explicitly requests row locks ([E-STK-ITEM-156](/kb/rules/e-stk-item-2/#e-stk-item-156), [E-STK-ITEM-454](/kb/rules/e-stk-item-4/#e-stk-item-454)).
- Separate request caches, document caches, boot data, price-list hash entries and the on-disk search index. Keep the second boot eviction after commit. Candidate search must still recheck database matches and fall back at 25000 results ([E-STK-ITEM-130](/kb/rules/e-stk-item-2/#e-stk-item-130), [E-STK-ITEM-175](/kb/rules/e-stk-item-2/#e-stk-item-175)).
- Treat tree bounds and metadata as data dependencies. Direct bin sums, group sums, company sums and permitted user lists have different scopes. A nonempty warehouse filter with no valid names leaves no first interval. Materialize an acyclic parent map before replenishment ([E-STK-ITEM-201](/kb/rules/e-stk-item-2/#e-stk-item-201) through [E-STK-ITEM-203](/kb/rules/e-stk-item-2/#e-stk-item-203), [E-STK-ITEM-267](/kb/rules/e-stk-item-3/#e-stk-item-267), [E-STK-ITEM-281](/kb/rules/e-stk-item-3/#e-stk-item-281)).
- Preserve compatibility quirks when comparing outputs. Document-mode list application stores currency as a one-element tuple. The serial compatibility endpoint echoes the supplied collection. The point of sale request flag can suppress local profile initialization ([E-STK-ITEM-263](/kb/rules/e-stk-item-3/#e-stk-item-263), [E-STK-ITEM-269](/kb/rules/e-stk-item-3/#e-stk-item-269), [E-STK-ITEM-275](/kb/rules/e-stk-item-3/#e-stk-item-275)).

## Open questions

- How does the external repost routine recover after a partially completed bin rebuild, especially if the temporary stock setting has already changed ([E-STK-ITEM-068](/kb/rules/e-stk-item-1/#e-stk-item-068))?
- How do the separate legacy and tracking bundle ledger queries avoid overlapping movements before batch aggregation ([E-STK-ITEM-455](/kb/rules/e-stk-item-4/#e-stk-item-455))?
- Which voucher-specific conditions determine the full candidate list and free item quantities inside the external pricing engine ([E-STK-ITEM-210](/kb/rules/e-stk-item-2/#e-stk-item-210), [E-STK-ITEM-270](/kb/rules/e-stk-item-3/#e-stk-item-270), [E-STK-ITEM-503](/kb/rules/e-stk-item-5/#e-stk-item-503))?

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-stk-item-1/) | E-STK-ITEM-001 to E-STK-ITEM-120 |
| [Part 2](/kb/rules/e-stk-item-2/) | E-STK-ITEM-121 to E-STK-ITEM-240 |
| [Part 3](/kb/rules/e-stk-item-3/) | E-STK-ITEM-241 to E-STK-ITEM-360 |
| [Part 4](/kb/rules/e-stk-item-4/) | E-STK-ITEM-361 to E-STK-ITEM-480 |
| [Part 5](/kb/rules/e-stk-item-5/) | E-STK-ITEM-481 to E-STK-ITEM-505 |
