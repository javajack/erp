---
title: "Inventory core (part 2)"
description: "Requirements for items, units, variants, warehouses, prices and replenishment."
sidebar:
  order: 11
---

## 4. Requirements

Requirement ids run across the parts. This part covers the master data: items, units, variants, warehouses, prices, replenishment, inventory dimensions and company restriction.

### 4.1 Item master

#### INV-R-001 Item identity and naming
The system must give every item a unique code that is also its identity. Surrounding space is trimmed from the code in every naming mode ([E-STK-ITEM-032](/kb/rules/e-stk-item-1/#e-stk-item-032)).
- When the global naming mode is "Naming Series", a non-variant item takes the next number of its series and any typed code is overwritten. A variant keeps a supplied code and is given a generated code only when the code is empty ([E-STK-ITEM-032](/kb/rules/e-stk-item-1/#e-stk-item-032), [E-STK-ITEM-456](/kb/rules/e-stk-item-4/#e-stk-item-456)).
- An empty item name is filled from the code ([E-STK-ITEM-033](/kb/rules/e-stk-item-1/#e-stk-item-033)).

#### INV-R-002 Item validation order
The system must validate an item in this order and stop at the first refusal: units (check, description cleaning, stock unit row, conversion factors, removed units, item type, series); opening-stock checks for new items only; shelf life, default bill of materials, customer codes, tax rows, barcodes, reorder rows, bill-of-materials descriptions; variant checks; fixed asset, sample retention, unit conversion, default units, customer-supplied rules, item-group and company defaults; reorder and serial or batch switches, locked fields, bundle, per-serial valuation and valuation method, standard cost change and tax rate bounds ([E-STK-ITEM-033](/kb/rules/e-stk-item-1/#e-stk-item-033)).

#### INV-R-003 Item usage rules for transactions
The system must refuse to use an item on a transaction when its end-of-life date is today or earlier or it is disabled, checking the date first ([E-STK-ITEM-094](/kb/rules/e-stk-item-1/#e-stk-item-094)). A stock movement must also be refused for an item that does not maintain stock ([E-STK-ITEM-095](/kb/rules/e-stk-item-1/#e-stk-item-095)), for a cancelled item ([E-STK-ITEM-096](/kb/rules/e-stk-item-1/#e-stk-item-096)), for an unknown item and for a template that has variants ([E-STK-LEDGER-048](/kb/rules/e-stk-ledger-1/#e-stk-ledger-048)).
An item-detail lookup for a transaction line must additionally require a company, refuse a template and, for a subcontracted transaction other than a material request, apply the test of the flow in use: the old flow needs an item marked as subcontracted, the current flow a non-stock item ([E-STK-ITEM-207](/kb/rules/e-stk-item-2/#e-stk-item-207)).

#### INV-R-004 Customer-supplied items
A customer-supplied item must not be a purchase item and must have a zero valuation rate. Saving must otherwise be refused, and the default material request type of such an item must be set to "Customer Provided" ([E-STK-ITEM-035](/kb/rules/e-stk-item-1/#e-stk-item-035)).

#### INV-R-005 Fixed asset classification
The system must refuse a fixed asset item that maintains stock, a fixed asset item without an asset category, fixed classification of an item that has uncancelled stock ledger entries, and clearing the classification of an item that has a submitted asset ([E-STK-ITEM-042](/kb/rules/e-stk-item-1/#e-stk-item-042)).

#### INV-R-006 Serial and batch switches on the item
The system must enforce these rules on the tracking flags.

| Condition | Required behaviour | Rules |
| --- | --- | --- |
| Global serial and batch switch off | Serial or batch tracking cannot be newly switched on; flags already on may stay | ([E-STK-ITEM-091](/kb/rules/e-stk-item-1/#e-stk-item-091)) |
| Non-stock item that is not a fixed asset | Serial tracking is refused; batch tracking and automatic batch creation are cleared (on every non-stock item, fixed assets included) when that flag or the stock flag changed; on any item the serial series is cleared when serial tracking is off | ([E-STK-ITEM-050](/kb/rules/e-stk-item-1/#e-stk-item-050)) |
| Serial tracking being removed while a draft or submitted serial and batch bundle exists | Refused | ([E-STK-ITEM-089](/kb/rules/e-stk-item-1/#e-stk-item-089)) |
| Per-serial valuation being switched on while any serial number of the item exists | Refused | ([E-STK-ITEM-087](/kb/rules/e-stk-item-1/#e-stk-item-087)) |
| Sample retention on | Requires a company with a retention warehouse; retention is cleared when batch tracking is off, and the sample quantity is zeroed whenever retention is off | ([E-STK-ITEM-043](/kb/rules/e-stk-item-1/#e-stk-item-043)) |

#### INV-R-007 Per-serial valuation switched off
When per-serial valuation is switched off on a serial item that has uncancelled ledger entries, the system must set the item's valuation method to Moving Average. If the same save changes the method to FIFO, LIFO or Standard Cost, the save must be refused. An item whose switch was already off keeps its own method ([E-STK-ITEM-088](/kb/rules/e-stk-item-1/#e-stk-item-088)).

#### INV-R-008 Attributes locked by history
On an existing item the system must refuse a change to the serial flag, stock flag, customer-supplied flag, valuation method or batch flag when a linked transaction exists. A change of valuation method to Moving Average is exempt. An empty stored method is compared as the global default method, or FIFO ([E-STK-ITEM-084](/kb/rules/e-stk-item-1/#e-stk-item-084)).
A linked transaction is any uncancelled stock ledger entry; otherwise a submitted line in delivery note, point-of-sale invoice, purchase receipt, stock entry or reconciliation (and purchase invoice when the stock flag changes). When stock maintenance is being switched on it also includes sales orders, purchase orders, material requests, work orders, product bundles and submitted bills of material ([E-STK-ITEM-085](/kb/rules/e-stk-item-1/#e-stk-item-085)).

#### INV-R-009 Switching off stock maintenance
The system must refuse to switch off stock maintenance when no linked transaction is found but any stock balance of the item has a non-zero reserved, ordered, requested, planned or reserved-stock quantity, negative values included ([E-STK-ITEM-086](/kb/rules/e-stk-item-1/#e-stk-item-086)).

#### INV-R-010 Standard Cost cannot be entered or left after stock
The system must refuse a change of valuation method into or out of Standard Cost on an item with any uncancelled stock ledger entry ([E-STK-ITEM-083](/kb/rules/e-stk-item-1/#e-stk-item-083)).

#### INV-R-011 Structural checks on item tables
The system must refuse: a tax row whose maximum net rate is below its minimum ([E-STK-ITEM-046](/kb/rules/e-stk-item-1/#e-stk-item-046)); a repeated pair of tax template and tax category ([E-STK-ITEM-054](/kb/rules/e-stk-item-1/#e-stk-item-054)); a barcode already recorded on another item ([E-STK-ITEM-055](/kb/rules/e-stk-item-1/#e-stk-item-055)); a default bill of materials that belongs to neither the item nor its template ([E-STK-ITEM-052](/kb/rules/e-stk-item-1/#e-stk-item-052)); and a second reorder row for the same warehouse and request type, or a reorder level without a reorder quantity ([E-STK-ITEM-057](/kb/rules/e-stk-item-1/#e-stk-item-057)). A reorder warehouse must be the row's warehouse group or one of its descendants ([E-STK-ITEM-058](/kb/rules/e-stk-item-1/#e-stk-item-058)).
When barcode types are recorded, a barcode whose type is recognised by the check-digit library must pass that check; an EAN of 8 or 13 characters is treated as EAN8 or EAN13, and UPCA as UPC ([E-STK-ITEM-056](/kb/rules/e-stk-item-1/#e-stk-item-056)).
- A barcode type that is not one of the offered choices is cleared without refusing the barcode ([E-STK-ITEM-055](/kb/rules/e-stk-item-1/#e-stk-item-055)).

#### INV-R-012 Defaults by item, group and brand
An item with no default rows must receive them from its item group (default warehouse, price list, cost centers, supplier, expense and income account), or else one row from the system default warehouse and company when the warehouse belongs to that company ([E-STK-ITEM-070](/kb/rules/e-stk-item-1/#e-stk-item-070)). Every warehouse, cost center and account named in a default row must belong to the row's company, a record with no company passing ([E-STK-ITEM-108](/kb/rules/e-stk-item-1/#e-stk-item-108)); a default inventory account must be a non-group account of type Stock ([E-STK-ITEM-110](/kb/rules/e-stk-item-1/#e-stk-item-110)) and the purchase expense and expenses-added-to-stock accounts and their contra accounts must be in company currency ([E-STK-ITEM-109](/kb/rules/e-stk-item-1/#e-stk-item-109)).

#### INV-R-013 Deleting and merging items
Deleting an item must remove its stock balances and prices and delete the items that are variants of it ([E-STK-ITEM-060](/kb/rules/e-stk-item-1/#e-stk-item-060)). Merging one item into another must require all of: the target exists, neither is a template, and stock unit, stock flag, serial flag and batch flag are equal ([E-STK-ITEM-064](/kb/rules/e-stk-item-1/#e-stk-item-064)). It must be refused when both head an enabled product bundle ([E-STK-ITEM-065](/kb/rules/e-stk-item-1/#e-stk-item-065)), both have a lead time record ([E-STK-ITEM-066](/kb/rules/e-stk-item-1/#e-stk-item-066)), or one submitted reconciliation would then hold the surviving item twice for one warehouse ([E-STK-ITEM-063](/kb/rules/e-stk-item-1/#e-stk-item-063)). The whole rename must be one transaction.
- Effects: stock balances of the source are removed where the target already has one, all balances of the survivor are rebuilt, a revaluation is queued from 1900-01-01 for each warehouse that has ledger entries, and the last purchase rate is recomputed per stock unit in company currency or set to zero ([E-STK-ITEM-061](/kb/rules/e-stk-item-1/#e-stk-item-061), [E-STK-ITEM-062](/kb/rules/e-stk-item-1/#e-stk-item-062), [E-STK-ITEM-067](/kb/rules/e-stk-item-1/#e-stk-item-067), [E-STK-ITEM-068](/kb/rules/e-stk-item-1/#e-stk-item-068), [E-STK-ITEM-489](/kb/rules/e-stk-item-5/#e-stk-item-489)).

#### INV-R-014 Effective valuation method
The valuation method of an item must be the item's own method, otherwise the company's method when a company is known (even if empty), and only without a company the global setting and then FIFO ([E-STK-LEDGER-156](/kb/rules/e-stk-ledger-2/#e-stk-ledger-156), [E-STK-ITEM-031](/kb/rules/e-stk-item-1/#e-stk-item-031)).

### 4.2 Units of measure

#### INV-R-015 Stock unit and conversion rows
Every item must have a conversion row for its stock unit with factor 1. A unit may appear only once, and the stock unit's factor must be 1 ([E-STK-ITEM-045](/kb/rules/e-stk-item-1/#e-stk-item-045), [E-STK-ITEM-048](/kb/rules/e-stk-item-1/#e-stk-item-048)). A row with an empty or zero factor must be filled from the global conversion table, and every factor must then be greater than 0 ([E-STK-ITEM-079](/kb/rules/e-stk-item-1/#e-stk-item-079)). Disabled units must be refused ([E-STK-ITEM-078](/kb/rules/e-stk-item-1/#e-stk-item-078)). A unit used by any item price of the item cannot be removed ([E-STK-ITEM-049](/kb/rules/e-stk-item-1/#e-stk-item-049)). Changing the stock unit of an existing item clears its conversion rows so that new factors are defined ([E-STK-ITEM-045](/kb/rules/e-stk-item-1/#e-stk-item-045)).

#### INV-R-016 Global unit conversion lookup
The factor from a unit to the stock unit must be found in this order: 1 when equal; a positive direct record, unrounded; 1 divided by a positive reverse record, rounded to the precision of the conversion value field; a pair of positive records of one category sharing a source unit (value to the stock unit divided by value to the line unit); a pair sharing a target unit (value from the line unit divided by value from the stock unit); in each pair case the first by record name, rounded to the same precision. Otherwise there is no factor ([E-STK-ITEM-103](/kb/rules/e-stk-item-1/#e-stk-item-103), [E-STK-ITEM-104](/kb/rules/e-stk-item-1/#e-stk-item-104)).

#### INV-R-017 Item-level conversion on a transaction line
A line's factor must come from the item's unit rows, then the template's rows for a variant with the same stock unit (the item's own first), then the global table. A stock item with no factor must be refused; a non-stock item gets 1 ([E-STK-ITEM-265](/kb/rules/e-stk-item-3/#e-stk-item-265)). A line in the stock unit gets factor 1; otherwise a factor already on the line is kept. Stock quantity is quantity times factor rounded to the stock quantity precision ([E-STK-ITEM-230](/kb/rules/e-stk-item-2/#e-stk-item-230)).
- The allowed units of an item are its stock unit, the template's units when the stock units match, and its own units; only factors above zero count and the item's own factor wins ([E-STK-ITEM-105](/kb/rules/e-stk-item-1/#e-stk-item-105)).
- When the setting that restricts transaction units to the item's conversions is on, every line unit and the default sales and purchase units must be allowed ([E-STK-ITEM-080](/kb/rules/e-stk-item-1/#e-stk-item-080), [E-STK-ITEM-106](/kb/rules/e-stk-item-1/#e-stk-item-106)).
- When a line's unit equals its stock unit on selling and buying documents, a different factor must be replaced by 1 with a notice ([E-CTL-STOCK-007](/kb/rules/e-ctl-stock-1/#e-ctl-stock-007)).

#### INV-R-018 Stock unit change
The system must refuse a new stock unit when the one uncancelled ledger entry of the item that is inspected uses another unit, or when any balance with another unit holds a positive reserved, ordered, requested, planned or reserved-stock quantity; otherwise balances are rewritten to the new unit ([E-STK-ITEM-099](/kb/rules/e-stk-item-1/#e-stk-item-099)). Unless different variant units are allowed, the same check runs for every variant of a template, and a variant's stock unit must equal the template's ([E-STK-ITEM-078](/kb/rules/e-stk-item-1/#e-stk-item-078)).

### 4.3 Templates, variants and attributes

#### INV-R-019 Variant consistency
A variant must point at a template; on attribute-based templates each new or changed attribute must be listed on the template and enabled, and a non-empty value of a non-numeric attribute must be a defined one ([E-STK-ITEM-072](/kb/rules/e-stk-item-1/#e-stk-item-072), [E-STK-ITEM-073](/kb/rules/e-stk-item-1/#e-stk-item-073), [E-STK-ITEM-461](/kb/rules/e-stk-item-4/#e-stk-item-461)). On the Item Attribute basis, templates and variants must have a non-empty attribute list without repeats ([E-STK-ITEM-081](/kb/rules/e-stk-item-1/#e-stk-item-081)).

#### INV-R-020 Unique variant combination
Two variants of one template must not share the same attribute combination; blank values are dropped before comparing ([E-STK-ITEM-082](/kb/rules/e-stk-item-1/#e-stk-item-082), [E-STK-ITEM-459](/kb/rules/e-stk-item-4/#e-stk-item-459)).
- A variant left with no attribute after blank values are dropped is refused ([E-STK-ITEM-082](/kb/rules/e-stk-item-1/#e-stk-item-082), [E-STK-ITEM-459](/kb/rules/e-stk-item-4/#e-stk-item-459)).

#### INV-R-021 Numeric attributes
A non-empty numeric attribute value must parse as a number, lie inside the inclusive range and be a whole number of increments above the range start; the remainder is rounded to the longer of the decimal lengths of the value and the increment (trailing zeros removed), and a rounded remainder of 0 or of the increment passes ([E-STK-ITEM-460](/kb/rules/e-stk-item-4/#e-stk-item-460)). The range must have both ends, lower less than upper and a positive increment ([E-STK-ITEM-137](/kb/rules/e-stk-item-2/#e-stk-item-137)). Values and abbreviations must be unique ignoring case ([E-STK-ITEM-138](/kb/rules/e-stk-item-2/#e-stk-item-138)). Numeric mode cannot change once variants use the attribute ([E-STK-ITEM-136](/kb/rules/e-stk-item-2/#e-stk-item-136)).

#### INV-R-022 Protecting the template structure
The system must refuse: unticking the template flag while variants exist ([E-STK-ITEM-074](/kb/rules/e-stk-item-1/#e-stk-item-074)); removing an attribute that a variant uses ([E-STK-ITEM-075](/kb/rules/e-stk-item-1/#e-stk-item-075)); changing template status, template reference or attribute table after stock has moved ([E-STK-ITEM-076](/kb/rules/e-stk-item-1/#e-stk-item-076)); and changing the variant basis on a variant or a used template ([E-STK-ITEM-077](/kb/rules/e-stk-item-1/#e-stk-item-077)).

#### INV-R-023 Propagating template changes
Saving a template must copy its mandatory and configured fields to every variant, excluding identity, opening stock, valuation rate and website publication fields (on the Manufacturer basis also manufacturer and part number), replacing tables wholesale; up to 30 variants are updated in the request and more in a background job ([E-STK-ITEM-071](/kb/rules/e-stk-item-1/#e-stk-item-071), [E-STK-ITEM-457](/kb/rules/e-stk-item-4/#e-stk-item-457)).
- Nothing is copied when the variant-settings switch against updating variants is on, and a saved variant keeps its own units when different variant units are allowed ([E-STK-ITEM-071](/kb/rules/e-stk-item-1/#e-stk-item-071), [E-STK-ITEM-457](/kb/rules/e-stk-item-4/#e-stk-item-457)).
- A variant that fails validation stops the run, so later variants are not updated ([E-STK-ITEM-071](/kb/rules/e-stk-item-1/#e-stk-item-071)).

#### INV-R-024 Attribute edits
Renaming attribute values must update variants in one write so swaps work, and changed abbreviations must rename variants whose code is still the generated one, overwriting their item name too, even a customised one, when the generated name differs ([E-STK-ITEM-462](/kb/rules/e-stk-item-4/#e-stk-item-462), [E-STK-ITEM-463](/kb/rules/e-stk-item-4/#e-stk-item-463)). Removing a value that a variant uses, or changing a numeric range or increment so that a used value no longer fits, must be refused ([E-STK-ITEM-139](/kb/rules/e-stk-item-2/#e-stk-item-139)).

#### INV-R-025 Bulk variant generation
Bulk generation must require item create permission and at least one selected value, refuse 600 or more combinations, create the variants at once when there are fewer than 10 combinations and queue the job otherwise, skipping combinations that already exist ([E-STK-ITEM-465](/kb/rules/e-stk-item-4/#e-stk-item-465)). See section 10 about the limit.

#### INV-R-026 Alternative items
An alternative record requires the source item to allow alternatives (both items for a two-way record), two different items with the same stock flag, and no second record for the same ordered pair ([E-STK-ITEM-132](/kb/rules/e-stk-item-2/#e-stk-item-132), [E-STK-ITEM-133](/kb/rules/e-stk-item-2/#e-stk-item-133)). A stock entry that declares an original item must use an approved alternative ([E-STK-ITEM-134](/kb/rules/e-stk-item-2/#e-stk-item-134)).

### 4.4 Opening stock

#### INV-R-027 Opening stock on item creation
When a new stock item carries opening stock, the system must require a valuation rate (zero allowed) unless customer supplied, one non-group temporary account per destination company and, for serial items a serial series and for batch items automatic batch creation ([E-STK-ITEM-039](/kb/rules/e-stk-item-1/#e-stk-item-039), [E-STK-ITEM-040](/kb/rules/e-stk-item-1/#e-stk-item-040), [E-STK-ITEM-041](/kb/rules/e-stk-item-1/#e-stk-item-041)).
- Destination per item default row (or one default company): row warehouse, else company default warehouse, else the company warehouse named "Stores"; rows without one are skipped ([E-STK-ITEM-040](/kb/rules/e-stk-item-1/#e-stk-item-040)).
- Effect: one submitted reconciliation per destination with the full opening quantity ([E-STK-ITEM-040](/kb/rules/e-stk-item-1/#e-stk-item-040), [E-STK-ITEM-041](/kb/rules/e-stk-item-1/#e-stk-item-041), [E-STK-ITEM-117](/kb/rules/e-stk-item-1/#e-stk-item-117)). A serial quantity over 10000 is processed in a background job after commit ([E-STK-ITEM-038](/kb/rules/e-stk-item-1/#e-stk-item-038)).

#### INV-R-028 Manual opening stock
Manual opening stock must be allowed only for a stock item that is neither serial nor batch tracked and has no uncancelled ledger entry, with quantity above 0 and rate not negative, a warehouse of the company chosen as: given, item default, company default, company "Stores" ([E-STK-ITEM-113](/kb/rules/e-stk-item-1/#e-stk-item-113), [E-STK-ITEM-114](/kb/rules/e-stk-item-1/#e-stk-item-114), [E-STK-ITEM-115](/kb/rules/e-stk-item-1/#e-stk-item-115), [E-STK-ITEM-116](/kb/rules/e-stk-item-1/#e-stk-item-116), [E-STK-ITEM-117](/kb/rules/e-stk-item-1/#e-stk-item-117)).
- It is refused without write permission on the item, when no warehouse can be determined, or when the company has no non-group Temporary account ([E-STK-ITEM-113](/kb/rules/e-stk-item-1/#e-stk-item-113), [E-STK-ITEM-115](/kb/rules/e-stk-item-1/#e-stk-item-115), [E-STK-ITEM-116](/kb/rules/e-stk-item-1/#e-stk-item-116)).
- Effect: one Opening Stock reconciliation is created and submitted ([E-STK-ITEM-116](/kb/rules/e-stk-item-1/#e-stk-item-116), [E-STK-ITEM-117](/kb/rules/e-stk-item-1/#e-stk-item-117)).

### 4.5 Warehouses

#### INV-R-029 Warehouse naming and tree
A warehouse with a company must be named title, space, hyphen, space, company abbreviation, without doubling an existing suffix ([E-STK-ITEM-186](/kb/rules/e-stk-item-2/#e-stk-item-186)). The parent must be a group of an empty or equal company ([E-STK-ITEM-193](/kb/rules/e-stk-item-2/#e-stk-item-193)) and must not be the warehouse or its descendant ([E-STK-ITEM-514](/kb/rules/e-stk-item-5/#e-stk-item-514)). Selecting a group must mean itself and all descendants, disabled ones included ([E-STK-ITEM-201](/kb/rules/e-stk-item-2/#e-stk-item-201)).

#### INV-R-030 Warehouse changes
The system must apply these guards.

| Change | Refused when | Rules |
| --- | --- | --- |
| To group | Any ledger entry (cancelled included), any non-zero balance, or an item default uses it | ([E-STK-ITEM-190](/kb/rules/e-stk-item-2/#e-stk-item-190)) |
| To ledger (non-group) | It has children | ([E-STK-ITEM-190](/kb/rules/e-stk-item-2/#e-stk-item-190)) |
| Company | Any ledger entry, any balance row or any child | ([E-STK-ITEM-191](/kb/rules/e-stk-item-2/#e-stk-item-191)) |
| Customer (previously set) | Uncancelled ledger entry exists | ([E-STK-ITEM-192](/kb/rules/e-stk-item-2/#e-stk-item-192)) |
| Disable | Any balance has a non-zero actual quantity | ([E-STK-ITEM-194](/kb/rules/e-stk-item-2/#e-stk-item-194)) |
| Delete | Non-zero balance, any ledger entry, or children | ([E-STK-ITEM-197](/kb/rules/e-stk-item-2/#e-stk-item-197)) |

The explicit conversion action additionally requires write permission and refuses when any ledger entry exists ([E-STK-ITEM-198](/kb/rules/e-stk-item-2/#e-stk-item-198)).
- Deleting a warehouse also deletes its balance rows and empties it as default warehouse on item default rows ([E-STK-ITEM-197](/kb/rules/e-stk-item-2/#e-stk-item-197)).

#### INV-R-031 Transit warehouse
A default in-transit warehouse must be a non-group warehouse of type Transit in the same company ([E-STK-ITEM-195](/kb/rules/e-stk-item-2/#e-stk-item-195)). The Transit warehouse type must not be deletable ([E-STK-ITEM-278](/kb/rules/e-stk-item-3/#e-stk-item-278)).

#### INV-R-032 Warehouse inventory account
A warehouse's own account must be a non-group Stock account of the same company ([E-STK-ITEM-188](/kb/rules/e-stk-item-2/#e-stk-item-188)). The effective inventory account of a warehouse must be: own account; else the nearest same-company ancestor with one; else the company default inventory account; else the only non-group Stock account of the company ([E-STK-ITEM-189](/kb/rules/e-stk-item-2/#e-stk-item-189), [E-CTL-STOCK-014](/kb/rules/e-ctl-stock-1/#e-ctl-stock-014)). With perpetual inventory a new non-group warehouse that resolves to none must be refused ([E-STK-ITEM-189](/kb/rules/e-stk-item-2/#e-stk-item-189)). The user must be warned when the account of a warehouse with history is blank or changed ([E-STK-ITEM-196](/kb/rules/e-stk-item-2/#e-stk-item-196)).
- When the company keeps inventory accounts item-wise, this warehouse resolution is bypassed ([E-CTL-STOCK-014](/kb/rules/e-ctl-stock-1/#e-ctl-stock-014)).

### 4.6 Inventory dimensions

#### INV-R-033 Configurable dimensions
The system must let an administrator add stock dimensions (for example project or location attributes) that appear on transaction lines and ledger entries. Batch, Serial No, Warehouse, Item and child tables cannot be dimensions ([E-STK-ITEM-014](/kb/rules/e-stk-item-1/#e-stk-item-014)). Once used, only the parent-fetch field, direction, condition and negative stock check may change, and the dimension cannot be deleted while an uncancelled ledger entry carries a value ([E-STK-ITEM-017](/kb/rules/e-stk-item-1/#e-stk-item-017), [E-STK-ITEM-019](/kb/rules/e-stk-item-1/#e-stk-item-019)).

#### INV-R-034 Which dimension value is posted
For each movement the system must select dimensions that apply to the line type or to all types, filter by direction (on a submitted document Inward applies to positive and Outward to negative movements; in any other status, cancellation included, Inward to negative and Outward to positive; blank, Both and zero quantity pass) and by condition, then choose the line's source field or destination field according to the document type and movement sign; on a rejected warehouse the rejected field; an empty destination or origin field falling back to the source field; if still empty, the configured parent field. A rejected-warehouse movement on a purchase receipt or purchase invoice takes the rejected field even when it is empty, with no parent fallback ([E-STK-ITEM-026](/kb/rules/e-stk-item-1/#e-stk-item-026), [E-STK-ITEM-470](/kb/rules/e-stk-item-4/#e-stk-item-470), [E-STK-ITEM-471](/kb/rules/e-stk-item-4/#e-stk-item-471), [E-CTL-STOCK-086](/kb/rules/e-ctl-stock-1/#e-ctl-stock-086), [E-CTL-STOCK-087](/kb/rules/e-ctl-stock-1/#e-ctl-stock-087), [E-CTL-STOCK-088](/kb/rules/e-ctl-stock-1/#e-ctl-stock-088), [E-CTL-STOCK-414](/kb/rules/e-ctl-stock-4/#e-ctl-stock-414)).
- On a submitted document, a value taken from the parent is also saved into the line ([E-STK-ITEM-471](/kb/rules/e-stk-item-4/#e-stk-item-471), [E-CTL-STOCK-088](/kb/rules/e-ctl-stock-1/#e-ctl-stock-088)).

#### INV-R-035 Mandatory dimensions
A required or conditionally required dimension must be present on every stock line it applies to (service lines excluded), including rejected and internal-transfer fields where relevant; missing values must be refused naming row, field and dimension. Cancelled documents and invoices that do not update stock are not checked ([E-STK-ITEM-027](/kb/rules/e-stk-item-1/#e-stk-item-027), [E-STK-ITEM-469](/kb/rules/e-stk-item-4/#e-stk-item-469), [E-CTL-STOCK-083](/kb/rules/e-ctl-stock-1/#e-ctl-stock-083), [E-CTL-STOCK-084](/kb/rules/e-ctl-stock-1/#e-ctl-stock-084), [E-CTL-STOCK-085](/kb/rules/e-ctl-stock-1/#e-ctl-stock-085)).
- An unconditionally required source field is demanded on a stock entry line only when it has a source warehouse, on a subcontracting supplied line only when it has a reference name, and on a packed line only when it has a linked parent detail under a delivery note, sales invoice or point-of-sale invoice ([E-STK-ITEM-027](/kb/rules/e-stk-item-1/#e-stk-item-027), [E-CTL-STOCK-084](/kb/rules/e-ctl-stock-1/#e-ctl-stock-084)).

### 4.7 Company restriction and access

#### INV-R-036 Items restricted to companies
An item may be restricted to listed companies; restriction on requires at least one row. A user limited to some companies must see only unrestricted items or items allowing a permitted company, must not open others or documents that link them directly, and must not add or remove companies outside their own set ([E-STK-ITEM-001](/kb/rules/e-stk-item-1/#e-stk-item-001), [E-STK-ITEM-002](/kb/rules/e-stk-item-1/#e-stk-item-002), [E-STK-ITEM-007](/kb/rules/e-stk-item-1/#e-stk-item-007), [E-STK-ITEM-008](/kb/rules/e-stk-item-1/#e-stk-item-008), [E-STK-ITEM-009](/kb/rules/e-stk-item-1/#e-stk-item-009)). Warehouse access must honour user warehouse grants ([E-STK-ITEM-488](/kb/rules/e-stk-item-5/#e-stk-item-488)).
- Turning restriction off clears the company list ([E-STK-ITEM-008](/kb/rules/e-stk-item-1/#e-stk-item-008)).
- For any user, saving a document that has a company must be refused when an item, customer or supplier on it or on its child tables is restricted and not allowed for that company; some document types are exempt ([E-STK-ITEM-010](/kb/rules/e-stk-item-1/#e-stk-item-010), [E-STK-ITEM-011](/kb/rules/e-stk-item-1/#e-stk-item-011)).

### 4.8 Prices

#### INV-R-037 Price lists
A price list must apply to buying, selling or both; its currency cannot change while it has item prices; a list in use as a default cannot lose that side ([E-STK-ITEM-166](/kb/rules/e-stk-item-2/#e-stk-item-166), [E-STK-ITEM-167](/kb/rules/e-stk-item-2/#e-stk-item-167)). A customer default list must be a selling list and a supplier default a buying list ([E-STK-ITEM-172](/kb/rules/e-stk-item-2/#e-stk-item-172)). A selling list restricted to countries must refuse a customer address elsewhere on non-return documents ([E-STK-ITEM-173](/kb/rules/e-stk-item-2/#e-stk-item-173)). Missing or disabled lists must be refused ([E-STK-ITEM-171](/kb/rules/e-stk-item-2/#e-stk-item-171)).

#### INV-R-038 Item price records
A price must name an existing item, a unit the item converts, a valid date range (end not before start), an enabled list, a batch of the same item, and not a template ([E-STK-ITEM-144](/kb/rules/e-stk-item-2/#e-stk-item-144), [E-STK-ITEM-145](/kb/rules/e-stk-item-2/#e-stk-item-145), [E-STK-ITEM-146](/kb/rules/e-stk-item-2/#e-stk-item-146)). Two prices for the same item and list with the same unit, start date, customer, supplier, batch and packing quantity must be refused ([E-STK-ITEM-147](/kb/rules/e-stk-item-2/#e-stk-item-147)).
- The supplier is cleared on a price of a selling-only list and the customer on a price of a buying-only list ([E-STK-ITEM-145](/kb/rules/e-stk-item-2/#e-stk-item-145)).

#### INV-R-039 Price selection
The system must choose a price from rows of the item and list whose unit is blank or the requested one, batch blank or the requested one, party as follows (customer rows or unassigned for a customer; else supplier rows or unassigned; else unassigned), and, when a transaction date is given, date inside the validity; order: party-specific first, then batch, latest start, unit ([E-STK-ITEM-252](/kb/rules/e-stk-item-3/#e-stk-item-252)).
1. For a non-zero quantity, the first price with no packing quantity, or whose packing quantity divides the requested quantity, wins; when the line unit is not the stock unit, a fitting party-specific price in the stock unit (tested against the stock quantity) may replace a non-party choice. If rows exist but none fits, no price is returned and no fallback is tried; with a zero quantity, existing rows select nothing ([E-STK-ITEM-255](/kb/rules/e-stk-item-3/#e-stk-item-255)).
2. If no row matched: ignore parties if asked, then try the stock unit; these fallbacks skip the packing test ([E-STK-ITEM-257](/kb/rules/e-stk-item-3/#e-stk-item-257)).
3. A price in another unit is multiplied by the line factor unless the list is unit independent ([E-STK-ITEM-257](/kb/rules/e-stk-item-3/#e-stk-item-257)).
4. A variant without its own price uses the template's ([E-STK-ITEM-247](/kb/rules/e-stk-item-3/#e-stk-item-247)).
5. Convert with price list rate times list exchange rate divided by document rate; a missing list currency or rate must be refused ([E-STK-ITEM-248](/kb/rules/e-stk-item-3/#e-stk-item-248), [E-STK-ITEM-260](/kb/rules/e-stk-item-3/#e-stk-item-260), [E-STK-ITEM-271](/kb/rules/e-stk-item-3/#e-stk-item-271)).
6. On a buying transaction with a non-internal supplier, a found price that converts to zero is replaced by the latest purchase details, unless last purchase rate is disabled ([E-STK-ITEM-248](/kb/rules/e-stk-item-3/#e-stk-item-248)).

#### INV-R-040 Locked rates from source documents
When the same-rate setting applies to a mapped line (buying types follow the buying setting, others the selling setting, internal transfers and returns exempt) the system must copy rate, list rate (the source rate when its list rate is zero), discount and margin from the saved source line that the user may read, and apply no pricing rule ([E-STK-ITEM-212](/kb/rules/e-stk-item-2/#e-stk-item-212), [E-STK-ITEM-213](/kb/rules/e-stk-item-2/#e-stk-item-213), [E-STK-ITEM-214](/kb/rules/e-stk-item-2/#e-stk-item-214)).

#### INV-R-041 Automatic price maintenance
When automatic price insertion is on, the currencies match, the party is not internal and the user may write prices, a transaction with a non-zero rate must create a missing general price valid from the transaction date; when a price already exists it changes only with updating enabled and a non-zero, different value: a price valid on the date is overwritten and otherwise a new general one is inserted. The stored value is the chosen line value divided by the conversion factor ([E-STK-ITEM-249](/kb/rules/e-stk-item-3/#e-stk-item-249), [E-STK-ITEM-250](/kb/rules/e-stk-item-3/#e-stk-item-250), [E-STK-ITEM-251](/kb/rules/e-stk-item-3/#e-stk-item-251)).

#### INV-R-042 Line defaulting
Line defaults (warehouse, accounts, cost center, supplier) must be taken from item, then item group, then brand, in the order given for each field, with the company default as the fallback for warehouse, income and expense accounts and cost center; the document's set warehouse and the project's cost center come before the masters ([E-STK-ITEM-229](/kb/rules/e-stk-item-2/#e-stk-item-229), [E-STK-ITEM-232](/kb/rules/e-stk-item-2/#e-stk-item-232), [E-STK-ITEM-235](/kb/rules/e-stk-item-2/#e-stk-item-235), [E-STK-ITEM-243](/kb/rules/e-stk-item-3/#e-stk-item-243), [E-STK-ITEM-245](/kb/rules/e-stk-item-3/#e-stk-item-245), [E-STK-ITEM-246](/kb/rules/e-stk-item-3/#e-stk-item-246)). The default transaction unit is the sales unit on sales documents, the purchase unit on purchase documents (a material request only when its type is Purchase; a request for quotation is not one) and the stock unit otherwise, a unit already on the line being kept ([E-STK-ITEM-227](/kb/rules/e-stk-item-2/#e-stk-item-227)). Item tax templates are chosen from the item, then its item group chain, filtered by enabled state, company, tax category, validity date and net rate band ([E-STK-ITEM-237](/kb/rules/e-stk-item-2/#e-stk-item-237), [E-STK-ITEM-238](/kb/rules/e-stk-item-2/#e-stk-item-238), [E-STK-ITEM-239](/kb/rules/e-stk-item-2/#e-stk-item-239), [E-STK-ITEM-240](/kb/rules/e-stk-item-2/#e-stk-item-240)). Tax calculation itself belongs to the tax pages.
- On sales invoice and delivery note the cost of goods account of item, item group and brand, else the company default expense account, comes before any item-level expense account ([E-STK-ITEM-245](/kb/rules/e-stk-item-3/#e-stk-item-245)).
- For a stock item under perpetual inventory on a purchase receipt, or a purchase invoice that updates stock, the company fallback for the expense account is the stock-received-but-not-billed account ([E-STK-ITEM-232](/kb/rules/e-stk-item-2/#e-stk-item-232)).

### 4.9 Replenishment

#### INV-R-043 Reorder run
A daily job must, when automatic reorder is enabled, evaluate reorder rows of enabled, live stock items; variants without rows inherit the template's ([E-STK-ITEM-279](/kb/rules/e-stk-item-3/#e-stk-item-279), [E-STK-ITEM-280](/kb/rules/e-stk-item-3/#e-stk-item-280)). Template items themselves are never requested, and a row whose destination warehouse is disabled or unknown is skipped ([E-STK-ITEM-279](/kb/rules/e-stk-item-3/#e-stk-item-279), [E-STK-ITEM-282](/kb/rules/e-stk-item-3/#e-stk-item-282)). Projected quantity is read for the row's warehouse group (sum of descendants) or the destination warehouse; a missing figure is 0 ([E-STK-ITEM-281](/kb/rules/e-stk-item-3/#e-stk-item-281), [E-STK-ITEM-282](/kb/rules/e-stk-item-3/#e-stk-item-282)).
Trigger: the level or quantity is non-zero and projected is less than or equal to the level.
Requested quantity = reorder quantity, plus (level minus projected) when projected plus reorder quantity is still less than or equal to the level ([E-STK-ITEM-282](/kb/rules/e-stk-item-3/#e-stk-item-282)).

#### INV-R-044 Reorder documents and notices
One material request per request type and company must be created and submitted, a failure of one not stopping the others; purchase lines use the purchase unit and divide by its factor, rounding up only for whole-number units; schedule date is today plus lead time days ([E-STK-ITEM-283](/kb/rules/e-stk-item-3/#e-stk-item-283), [E-STK-ITEM-284](/kb/rules/e-stk-item-3/#e-stk-item-284)). Purchase and stock managers are mailed a summary when the notification setting is on, and system managers are mailed failures ([E-STK-ITEM-285](/kb/rules/e-stk-item-3/#e-stk-item-285), [E-STK-ITEM-286](/kb/rules/e-stk-item-3/#e-stk-item-286)). A save with reorder levels while automatic reorder is off must only warn ([E-STK-ITEM-090](/kb/rules/e-stk-item-1/#e-stk-item-090)).
- The purchase unit factor is read only from the item's own unit rows; without one it is 1 ([E-STK-ITEM-284](/kb/rules/e-stk-item-3/#e-stk-item-284)).

### 4.10 Numbering series and item search

#### INV-R-045 Series syntax
Item serial and batch series must have at most one run of placeholders, each separated by dots, braced fields that exist, allowed characters only, and a significant prefix before the number ([E-STK-ITEM-119](/kb/rules/e-stk-item-1/#e-stk-item-119), [E-STK-ITEM-120](/kb/rules/e-stk-item-1/#e-stk-item-120), [E-STK-ITEM-121](/kb/rules/e-stk-item-2/#e-stk-item-121), [E-STK-ITEM-122](/kb/rules/e-stk-item-2/#e-stk-item-122), [E-STK-ITEM-123](/kb/rules/e-stk-item-2/#e-stk-item-123)). A new item whose series prefix already exists must be warned, not refused ([E-STK-ITEM-051](/kb/rules/e-stk-item-1/#e-stk-item-051)).

#### INV-R-046 Standard cost records
A standard cost must be for a stock item valued at Standard Cost, with a positive rate, dated not after today and later than any other submitted cost; a first cost requires no stock activity yet; a later one cannot be dated before the latest movement ([E-STK-ITEM-149](/kb/rules/e-stk-item-2/#e-stk-item-149), [E-STK-ITEM-150](/kb/rules/e-stk-item-2/#e-stk-item-150), [E-STK-ITEM-151](/kb/rules/e-stk-item-2/#e-stk-item-151), [E-STK-ITEM-152](/kb/rules/e-stk-item-2/#e-stk-item-152)). Submission must revalue existing balances through a reconciliation at the latest posting time of that day (the current time if it has no movement), refusing negative balances ([E-STK-ITEM-153](/kb/rules/e-stk-item-2/#e-stk-item-153), [E-STK-ITEM-154](/kb/rules/e-stk-item-2/#e-stk-item-154), [E-STK-ITEM-155](/kb/rules/e-stk-item-2/#e-stk-item-155), [E-STK-ITEM-156](/kb/rules/e-stk-item-2/#e-stk-item-156)). Cancellation must be refused when movements other than the linked revaluation exist on or after the effective date and must reverse the revaluation ([E-STK-ITEM-158](/kb/rules/e-stk-item-2/#e-stk-item-158), [E-STK-ITEM-159](/kb/rules/e-stk-item-2/#e-stk-item-159)). A reconciliation that created the cost owns its cancellation: cancelling it cancels the cost unless other movements remain from the effective date ([E-STK-ITEM-157](/kb/rules/e-stk-item-2/#e-stk-item-157), [E-STK-ITEM-479](/kb/rules/e-stk-item-4/#e-stk-item-479)).
