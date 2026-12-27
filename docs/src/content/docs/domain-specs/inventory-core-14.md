---
title: "Inventory core (part 14: further requirements for items, item details lookup, prices, warehouses and stock settings)"
description: "Further requirements for item side effects, variants, warehouses, price lists, the transaction line lookup, exchange rates and reconciliation support."
sidebar:
  order: 18
---

This part completes the earlier parts for items, item details lookup, prices, warehouses and stock settings. Requirement ids continue from INV-R-801. Terms and records are those of part 1; section numbers 4.130 onward continue the requirements of the earlier parts. The pricing-rule application steps in section 4.140 belong to this package although part 1 leaves the pricing rules themselves out of scope.

## 4. Requirements (continued)

### 4.130 Company restriction on documents

#### INV-R-801 Which documents are checked
The company restriction of INV-R-036 must be checked when any document is validated that has a filled link field named company pointing to a company. It must be skipped for records users cannot create by hand and for these types: Asset, Bank Transaction, Communication, Exchange Rate Revaluation, Landed Cost Voucher, POS Closing Entry, POS Invoice Merge Log, Payment Reconciliation, Process Payment Reconciliation, Repost Accounting Ledger, Repost Item Valuation, Repost Payment Ledger, Serial No, Serial and Batch Bundle and Unreconcile Payment ([E-STK-ITEM-010](/kb/rules/e-stk-item-1/#e-stk-item-010)). The distinct items, customers and suppliers referenced on the document and on every populated child table are collected, dynamic links only when their type names that master ([E-STK-ITEM-010](/kb/rules/e-stk-item-1/#e-stk-item-010)).

#### INV-R-802 Refusing an incompatible master
Of the referenced masters that are restricted to companies, every one without an allowed-company row for the document company must cause refusal, listing the names (sorted), master type and company. A restricted master with no rows is blocked for every company ([E-STK-ITEM-011](/kb/rules/e-stk-item-1/#e-stk-item-011)).

### 4.131 Inventory dimension definition

#### INV-R-803 Normalising a dimension
Saving a dimension must apply, after the usage check: for a global dimension, clear direction, child flag, document type and condition and set direction to Both (required flags are kept). A missing source or target field name is derived from the dimension name by replacing spaces and hyphens with underscores and lowercasing ([E-STK-ITEM-018](/kb/rules/e-stk-item-1/#e-stk-item-018)). The parent-fetch field may be empty; a global dimension may fetch only the reference document name, a child-table dimension only the returned parent fields, any other selection is refused ([E-STK-ITEM-015](/kb/rules/e-stk-item-1/#e-stk-item-015)).

#### INV-R-804 Whether a dimension is in use
A saved dimension with a ledger field counts as used when an uncancelled stock ledger entry has a value in its target field; without a target field name there is no result ([E-STK-ITEM-013](/kb/rules/e-stk-item-1/#e-stk-item-013)). INV-R-033 states what is then locked.

#### INV-R-805 Creating the dimension fields
Saving must create source and transfer fields on the chosen line type, or on every inventory line type for a global dimension, and one target field on the stock ledger and closing balance when definitions exist and no such field exists. Serial and batch bundle and entry, pick list item and maintenance visit purpose are excluded, and fields already standard are not added ([E-STK-ITEM-024](/kb/rules/e-stk-item-1/#e-stk-item-024)). Existing custom definitions are merged and unchanged ones skipped; new fields start at permission level zero; the schema of each affected type is then updated ([E-STK-ITEM-025](/kb/rules/e-stk-item-1/#e-stk-item-025)).
Architecture-neutral requirement: adding a dimension must extend ledger and snapshot storage as well as the lines ([E-STK-ITEM-024](/kb/rules/e-stk-item-1/#e-stk-item-024), [E-STK-ITEM-025](/kb/rules/e-stk-item-1/#e-stk-item-025)).

#### INV-R-806 Removing a dimension
Deleting a dimension must remove the source, to, from and rejected fields from the chosen type or all inventory types, and only the target field from the stock ledger and closing balance, bypassing permissions and deletion hooks ([E-STK-ITEM-020](/kb/rules/e-stk-item-1/#e-stk-item-020)). The source leaves the added section and column breaks behind ([E-STK-ITEM-020](/kb/rules/e-stk-item-1/#e-stk-item-020)). The restriction of INV-R-033 on deleting a used dimension applies.

### 4.132 Item master: stored side effects

#### INV-R-807 Description cleaning
When the cleaning setting is on and the description differs from the item name, the description must be replaced by its sanitised form; a warning is given only when an image disappears from a description that stays non-empty ([E-STK-ITEM-034](/kb/rules/e-stk-item-1/#e-stk-item-034)). Switching the setting on from off must queue a job after commit that sanitises every non-empty item description and writes only changed ones, without item validation ([E-STK-ITEM-180](/kb/rules/e-stk-item-2/#e-stk-item-180)).

#### INV-R-808 Shelf life
With batch tracking, expiry and automatic batch creation all on, a shelf life of zero or fewer whole days must be refused ([E-STK-ITEM-044](/kb/rules/e-stk-item-1/#e-stk-item-044)).

#### INV-R-809 What a variant takes from its template when loaded
All template tax rows must be appended to the item's tax rows even when it has some; template reorder rows (warehouse, level, quantity, request type, without the group) are copied only when the item has none ([E-STK-ITEM-047](/kb/rules/e-stk-item-1/#e-stk-item-047)). For row defaulting the rule is narrower: a variant borrows template tax rows only when it has no tax row of its own, and reorder rows only together with them and only when it has none; the borrowed rows are not saved ([E-STK-ITEM-225](/kb/rules/e-stk-item-2/#e-stk-item-225)). The two disagree; see Open questions.
Row defaulting reads the item, then the company default rows of item, item group and brand, resolves the warehouse, and reads the request type of a saved Material Request when the context lacks it ([E-STK-ITEM-225](/kb/rules/e-stk-item-2/#e-stk-item-225)).

#### INV-R-810 Derived copies of item data
- Customer reference codes must be stored on the item as a comma-joined list of distinct values, in no fixed order; no rows give empty text ([E-STK-ITEM-053](/kb/rules/e-stk-item-1/#e-stk-item-053)).
- On update of an existing item, the name, description and brand of every price record of the item must be overwritten after variant propagation, and cached valuation method cleared ([E-STK-ITEM-059](/kb/rules/e-stk-item-1/#e-stk-item-059)).
- When the description changes, it must also be written to draft and submitted bills of material headed by the item, and to every draft or submitted component and exploded row for the item in any bill of material, without re-validating them; cancelled rows keep the old text ([E-STK-ITEM-069](/kb/rules/e-stk-item-1/#e-stk-item-069)).

#### INV-R-811 Selling price seeded from the standard selling rate
After a new non-template item with a non-zero standard rate is inserted, the system must collect the companies of the item, item group and brand default rows (one unspecified company when none), take for each the first default price list in that order, keep it if it is a selling list, else use the selling settings list, else the list named Standard Selling, and create one price per distinct list ([E-STK-ITEM-036](/kb/rules/e-stk-item-1/#e-stk-item-036)).
- Price: the list currency (default currency if none), item code, stock unit, brand. When the default company currency differs, rate = standard rate / selling exchange rate (list currency to default currency, dated today), rounded at the price rate precision; a zero or missing rate creates nothing. In the default currency the rate is not rounded ([E-STK-ITEM-037](/kb/rules/e-stk-item-1/#e-stk-item-037)).
- The price passes normal validation and permissions; a refusal fails the item creation. A user who is not a system user is refused when an external rate must be fetched ([E-STK-ITEM-037](/kb/rules/e-stk-item-1/#e-stk-item-037)).

#### INV-R-812 Remembering an income account
When a selling document is validated, each line (in item code order) whose income account differs from the company default must record it as the item's company default: written only into an empty field of the first matching row, or as a new row; the item cache is cleared ([E-STK-ITEM-101](/kb/rules/e-stk-item-1/#e-stk-item-101)).

#### INV-R-813 Default row uniqueness
A table of default rows must hold each company at most once, counting two rows without company as duplicates; this is checked before other default checks ([E-STK-ITEM-507](/kb/rules/e-stk-item-5/#e-stk-item-507)).

#### INV-R-814 Form edits that change stored data
These are screen behaviour in the source; the outcomes must be decided for the new system.
| Action | Effect | Rules |
| --- | --- | --- |
| Change the stock unit | All unit conversion rows are removed | ([E-STK-ITEM-287](/kb/rules/e-stk-item-3/#e-stk-item-287)) |
| Choose a unit in a conversion row | Factor to stock unit filled only when the lookup returns a non-zero value | ([E-STK-ITEM-287](/kb/rules/e-stk-item-3/#e-stk-item-287)) |
| Switch a used item to Moving Average | Confirmation that back-dated entries repost earlier FIFO entries and that it cannot be undone | ([E-STK-ITEM-287](/kb/rules/e-stk-item-3/#e-stk-item-287)) |
| Untick company restriction | Allowed companies emptied | ([E-STK-ITEM-287](/kb/rules/e-stk-item-3/#e-stk-item-287)) |
| Untick maintain stock | Batch, automatic batch and serial flags cleared | ([E-STK-ITEM-288](/kb/rules/e-stk-item-3/#e-stk-item-288)) |
| Enter item code | Empty name filled | ([E-STK-ITEM-288](/kb/rules/e-stk-item-3/#e-stk-item-288)) |
| Select an attribute or tax type | Numeric range fields or tax rate copied into the row | ([E-STK-ITEM-288](/kb/rules/e-stk-item-3/#e-stk-item-288)) |
| Weight per unit without weight unit | Notice only | ([E-STK-ITEM-288](/kb/rules/e-stk-item-3/#e-stk-item-288)) |
| Tick or refresh fixed asset | Serial and batch flags cleared, maintain stock set to the opposite of fixed asset; asset series required only when automatic asset creation is on | ([E-STK-ITEM-293](/kb/rules/e-stk-item-3/#e-stk-item-293)) |

#### INV-R-815 Reorder row entry
A new reorder row must take the item's default material request type (Material Transfer becomes Transfer); clearing the group warehouse is refused, asking to select the warehouse first; the warehouse choice is limited to non-group warehouses ([E-STK-ITEM-294](/kb/rules/e-stk-item-3/#e-stk-item-294)). See Do not copy.

#### INV-R-816 Customer reference rows
A new customer row starts without group; choosing a customer copies the customer's group, which cannot then be edited; without a customer the group is free ([E-STK-ITEM-295](/kb/rules/e-stk-item-3/#e-stk-item-295)).

#### INV-R-817 Manufacturer part mappings
A mapping of item, manufacturer and part number must be unique; a repeat is refused ([E-STK-ITEM-141](/kb/rules/e-stk-item-2/#e-stk-item-141)).
When a default mapping is unticked or its item, manufacturer or part changes, or it is deleted, the item's manufacturer and part are cleared only if both still match the old pair. A current default writes manufacturer and part to the item and unsets the default flag on every other mapping of the item. Each item write requires item write access, also on an unchanged re-save ([E-STK-ITEM-142](/kb/rules/e-stk-item-2/#e-stk-item-142)).

#### INV-R-818 Part number follows a changed manufacturer on buying documents
On a previously saved buying document, a saved row whose manufacturer changed while the part number stayed, with no mapping for that item, new manufacturer and part, must take the new manufacturer's part number; when none is recorded the old number stays ([E-STK-ITEM-509](/kb/rules/e-stk-item-5/#e-stk-item-509)).

#### INV-R-819 Lead time capacity of an item
Workstation hours = whole shift hours x whole workstations x whole shifts. When hours and manufacturing minutes are both non-zero, units = hours / minutes x 60; units produced is that value truncated, and daily capacity = ceiling(yield percent x untruncated units / 100) ([E-STK-ITEM-140](/kb/rules/e-stk-item-2/#e-stk-item-140), [E-STK-ITEM-307](/kb/rules/e-stk-item-3/#e-stk-item-307)). When either is zero the server sets units to zero only if one of the four inputs changed and otherwise leaves units and capacity ([E-STK-ITEM-140](/kb/rules/e-stk-item-2/#e-stk-item-140)); the form shows zero units ([E-STK-ITEM-307](/kb/rules/e-stk-item-3/#e-stk-item-307)).

#### INV-R-820 Accounts for price and production variances
The purchase price variance account and the manufacturing variance account must each be the first non-empty value in the company defaults of item, item group, brand, else the company's default; none is refused, naming item and company ([E-STK-ITEM-161](/kb/rules/e-stk-item-2/#e-stk-item-161), [E-STK-ITEM-162](/kb/rules/e-stk-item-2/#e-stk-item-162)). The manufacturing account is needed only when a finished row has a non-zero variance ([E-STK-ITEM-162](/kb/rules/e-stk-item-2/#e-stk-item-162)).

### 4.133 Variants

#### INV-R-821 Which fields variants copy
The default copy list must hold the item fields in definition order, leaving out non-copy fields, layout fields, buttons and read-only fields, and series, code, name, website publication, standard rate, opening stock, image, description, template reference, valuation rate, barcodes, template flag and attributes ([E-STK-ITEM-164](/kb/rules/e-stk-item-2/#e-stk-item-164)). Adding barcodes, attributes, the template flag or the template reference to the list must be refused ([E-STK-ITEM-165](/kb/rules/e-stk-item-2/#e-stk-item-165)). See INV-R-023.

#### INV-R-822 Variant description
When description is not copied, a variant keeps its own (empty becomes empty text). When copied, for attribute-based templates it is the template description followed by one block per attribute with name and value, unless that whole text is already contained in the current description; manufacturer-based variants get no attribute lines ([E-STK-ITEM-458](/kb/rules/e-stk-item-4/#e-stk-item-458)).

#### INV-R-823 Manufacturer-based variant
Creation requires permission on the template. With a manufacturer, an existing variant of the template joined to that manufacturer and matching part (blank equals empty) must be reused. Otherwise template fields are copied, the code is template, manufacturer and optional part joined by spaced hyphens, numbered on collision, saved ignoring mandatory checks, and the item-manufacturer link saved when missing ([E-STK-ITEM-464](/kb/rules/e-stk-item-4/#e-stk-item-464)).

#### INV-R-824 Preparing one attribute variant
Requires item create permission and permission on the template. For each template attribute in order the supplied value (by translated name, else plain name) is taken, attributes without value skipped; template fields are copied, the template image assigned when asked, the code generated; the document is returned unsaved ([E-STK-ITEM-466](/kb/rules/e-stk-item-4/#e-stk-item-466)). If a variant with that combination exists, the user must be shown it and nothing created ([E-STK-ITEM-303](/kb/rules/e-stk-item-3/#e-stk-item-303)).

#### INV-R-825 Bulk variant choices
Disabled attributes and attributes without selection are ignored; the number of combinations is the product of the selected counts ([E-STK-ITEM-302](/kb/rules/e-stk-item-3/#e-stk-item-302)). Before creation, each discrete value must be one of the listed values and each numeric value a finite number within the inclusive bounds whose steps from the lower bound, with a positive increment, are within 0.000001 of a whole number; an invalid or typed but unselected value stops creation and is listed ([E-STK-ITEM-301](/kb/rules/e-stk-item-3/#e-stk-item-301)). The request carries selected values and the copy-image flag and is created or queued as in INV-R-025 ([E-STK-ITEM-302](/kb/rules/e-stk-item-3/#e-stk-item-302)).

#### INV-R-826 Switching an attribute to numeric
Ticking numeric values removes all listed values of the attribute; unticking does not bring them back ([E-STK-ITEM-306](/kb/rules/e-stk-item-3/#e-stk-item-306)).

### 4.134 Opening stock

#### INV-R-827 Tracked opening stock bundle
For opening stock of a serialised or batched item, the system must create an unsubmitted inward bundle for the reconciliation line with its warehouse, quantity, rate as average and the document's company and posting instant, and link it without changing modification time ([E-STK-ITEM-118](/kb/rules/e-stk-item-1/#e-stk-item-118)).

#### INV-R-828 Entering opening stock from the item
For a tracked item the user gets a new Opening Stock reconciliation with the item and, when the default company row has one, its warehouse. For an untracked item at least one default row with a company is required; the user picks company (warehouse fixed from its row), quantity (default item opening stock, else 1) and rate (default item valuation rate, else 0), and the entry is made under INV-R-028 ([E-STK-ITEM-298](/kb/rules/e-stk-item-3/#e-stk-item-298)).

### 4.135 Warehouses

#### INV-R-829 Tree maintenance on save
Every save of a warehouse must maintain its position in the tree from the parent field, ignoring position values sent by the client; moving a node under its own descendant is refused, and a non-group warehouse with non-cancelled children is refused ([E-STK-ITEM-468](/kb/rules/e-stk-item-4/#e-stk-item-468)). A node added at the root has no parent; the insert passes normal permission checks and validation ([E-STK-ITEM-200](/kb/rules/e-stk-item-2/#e-stk-item-200)).
Architecture-neutral requirement: the tree index must stay consistent with parent links ([E-STK-ITEM-468](/kb/rules/e-stk-item-4/#e-stk-item-468)).

#### INV-R-830 Warehouses of an inventory account
Looking up the warehouses of an account (optionally one company) must return the non-group warehouses whose effective account (INV-R-032) equals it; warehouses without a resolvable account are never returned, and an empty result is refused naming the account ([E-STK-ITEM-202](/kb/rules/e-stk-item-2/#e-stk-item-202)).

### 4.136 Price lists and price records

#### INV-R-831 Default price lists
Saving a selling list must fill an empty selling settings list; saving a buying list that is not also selling fills an empty buying settings list; an existing default is never replaced ([E-STK-ITEM-168](/kb/rules/e-stk-item-2/#e-stk-item-168)). Removing a list's defaults (checked in selling then buying settings) clears matching fields and saves the settings without permission checks ([E-STK-ITEM-170](/kb/rules/e-stk-item-2/#e-stk-item-170)).

#### INV-R-832 Fields derived on a price record
The reference of a price must be the customer when present, else the supplier, even if empty ([E-STK-ITEM-148](/kb/rules/e-stk-item-2/#e-stk-item-148)). Choosing a price list copies its buying, selling and currency; choosing an item copies name, description and stock unit; templates cannot be chosen and batches are limited to the item ([E-STK-ITEM-308](/kb/rules/e-stk-item-3/#e-stk-item-308)).

### 4.137 Transaction line lookup: context

#### INV-R-833 Completing the inputs
An empty price list must be filled from the selling list, else the buying list. An empty item code is found from the barcode when given (no match refuses; the serial is not tried), else from the serial number (unknown refuses) ([E-STK-ITEM-206](/kb/rules/e-stk-item-2/#e-stk-item-206)). The transaction type is then: a supplied buying or selling is kept; Opportunity, Quotation, Sales Order, Delivery Note and Sales Invoice are selling; Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice are buying; anything else is selling when a customer is given, else buying ([E-STK-ITEM-451](/kb/rules/e-stk-item-4/#e-stk-item-451)). Point-of-sale invoice is therefore buying without a customer ([E-STK-ITEM-451](/kb/rules/e-stk-item-4/#e-stk-item-451)).

#### INV-R-834 Order of the lookup
With a document, the transaction date is its transaction date else posting date (bill date copied for a purchase invoice). The lookup must then build basic details, select the tax template and serialise the tax map (selected, else context template), add party item codes, add the withholding category on sales and purchase invoices, add the valuation rate on sales orders and quotations, and add blanket order details ([E-STK-ITEM-208](/kb/rules/e-stk-item-2/#e-stk-item-208)). Prices, stock balances and pricing rules follow (INV-R-849, INV-R-850). Finally schedule and lead time dates = transaction date + lead time days when both exist, and framework fields are removed ([E-STK-ITEM-211](/kb/rules/e-stk-item-2/#e-stk-item-211)).

#### INV-R-835 Group, brand and company overlays
The item group and brand defaults are the first default row of each matching the company, or empty ([E-STK-ITEM-452](/kb/rules/e-stk-item-4/#e-stk-item-452)). The basic item data returned by the direct lookup is the item overlaid with every value of the company's default rows except the row name, later rows winning, empty values included ([E-STK-ITEM-100](/kb/rules/e-stk-item-1/#e-stk-item-100)).

### 4.138 Transaction line lookup: row values

#### INV-R-836 Initial row values
A new row must carry code, name, trimmed description and image, warehouse, accounts, cost center, tracking flags, batch, unit and stock unit, fixed asset flag, transaction date, blanket flag, default bill of materials and commission flag. Quantity and stock quantity start at the requested number, or 1.0 when zero or missing (negatives kept). All money fields and discount percentage start at zero; discount amount comes from the context. Minimum order quantity is returned only on Material Request, update stock only on sales and purchase invoices, supplier delivery only on sales orders and sales invoices, last purchase rate only on purchase orders. Weight comes from context else item; name, group, brand and stock unit are re-copied from the item ([E-STK-ITEM-228](/kb/rules/e-stk-item-2/#e-stk-item-228)).

#### INV-R-837 Fixed asset expense account
For a fixed asset item the account must be chosen before the normal chain: with capital work in progress accounting on the asset category, the category's work-in-progress account for the company, else the company's, else refuse (on sales documents too); otherwise only on Purchase Invoice, Purchase Receipt, Purchase Order and Material Request the category's fixed asset account; when empty, the normal expense selection applies ([E-STK-ITEM-226](/kb/rules/e-stk-item-2/#e-stk-item-226)).

#### INV-R-838 Service account, supplier, deferral and inventory account
A non-stock item with no expense account takes the company service expense account. A default supplier (item, group, brand) is set only when found. Deferral data is merged when the item has deferred revenue or expense ([E-STK-ITEM-229](/kb/rules/e-stk-item-2/#e-stk-item-229)).
The item-wise inventory account applies only when the company switch is on: context account, then item, group, brand default ([E-STK-ITEM-244](/kb/rules/e-stk-item-3/#e-stk-item-244)). No caller of this helper was found, so it adds nothing beyond INV-R-082.

#### INV-R-839 Deferred service period
A Sales Invoice uses the revenue flag, month count and account, every other document the expense ones. Start = given date else transaction date; end = start + months, minus one day when months are positive. The deferral account is looked up when the item has either flag: item, group, brand default, context, then the company default ([E-STK-ITEM-242](/kb/rules/e-stk-item-3/#e-stk-item-242)).

#### INV-R-840 Last purchase rate
Unless disabled by the buying setting, buying rows (Material Request, Supplier Quotation, Purchase Order, Receipt, Invoice) must get last purchase rate = base net rate per stock unit of the latest purchase (current document excluded), else the item's stored rate, x conversion factor / exchange rate (each 1 when zero or missing), unrounded; if both are zero the value is empty ([E-STK-ITEM-231](/kb/rules/e-stk-item-2/#e-stk-item-231)).
The requested-unit view of the latest purchase is: the newest of the newest Purchase Order, Receipt and Invoice lines by date (order over receipt over invoice on ties); each company-currency rate (price list, rate, net) x requested factor (or 1) / historic factor; document figures = those / requested exchange rate; discount = max(base list - base rate, 0) / exchange rate; unrounded; discount percentage unchanged; nothing when no purchase exists ([E-STK-ITEM-098](/kb/rules/e-stk-item-1/#e-stk-item-098)).

#### INV-R-841 Manufacturer, barcode and weight
A named manufacturer supplies the part number; without a mapping or part number both fields are cleared; with no manufacturer the item defaults are copied ([E-STK-ITEM-233](/kb/rules/e-stk-item-2/#e-stk-item-233)). The row barcode is set only when the item has exactly one. Total weight = weight per unit x stock quantity, unrounded ([E-STK-ITEM-234](/kb/rules/e-stk-item-2/#e-stk-item-234)).

#### INV-R-842 Party item codes and withholding
On selling with a customer the customer item code is cleared first; a quotation to a non-customer stops; else the first row for the customer, else the first row for the customer group provided it names no customer. On buying with a supplier the first row for that supplier gives the part number, else it is empty ([E-STK-ITEM-261](/kb/rules/e-stk-item-3/#e-stk-item-261)).
The withholding category on sales and purchase invoices is the item's selling or buying category, else the party's; it is written even when empty ([E-STK-ITEM-262](/kb/rules/e-stk-item-3/#e-stk-item-262)).

#### INV-R-843 Point of sale overrides
With a customer and a point-of-sale flag, the profile's income account, cost center, warehouse and expense account must replace the row values when set (the lookup forces overrides), and the warehouse's actual quantity including children is returned; the invoice setup fills only empty fields when validating ([E-STK-ITEM-263](/kb/rules/e-stk-item-3/#e-stk-item-263)). This replaces a fixed asset account chosen earlier.
- When a profile is already cached for the request and none is passed, a later row gets no overrides ([E-STK-ITEM-263](/kb/rules/e-stk-item-3/#e-stk-item-263)).

#### INV-R-844 Subcontracted, material request and blanket fields
- A subcontracted row takes the given bill of materials, else the default ([E-STK-ITEM-516](/kb/rules/e-stk-item-5/#e-stk-item-516)). The default bill is one active, default, submitted bill of the item (any company), else of its template ([E-STK-ITEM-272](/kb/rules/e-stk-item-3/#e-stk-item-272)).
- A Material Request row has rate = context rate when non-zero else list rate, amount = quantity x rate, unrounded ([E-STK-ITEM-517](/kb/rules/e-stk-item-5/#e-stk-item-517)).
- Blanket order search runs only on rows flagged against a blanket order; a match writes order and rate, no match clears the order and sets rate 0 ([E-STK-ITEM-520](/kb/rules/e-stk-item-5/#e-stk-item-520)).

#### INV-R-845 Selecting a blanket order
Candidates are submitted blanket orders of the company with a row for the item where ordered quantity &lt; the blanket row quantity x (1 + allowance / 100), strictly; allowance from the selling settings for sales order and quotation, else buying settings. Sales order and quotation use Selling orders of the customer (for a quotation derived from its party), purchase order uses Purchasing orders of the supplier; other documents have no type or party filter. Optional order name, currency and date within validity apply. The earliest end date, then name, wins ([E-STK-ITEM-276](/kb/rules/e-stk-item-3/#e-stk-item-276)).

### 4.139 Transaction line lookup: valuation and quantities

#### INV-R-846 Valuation rate shown on a line
A supplied group warehouse gives 0. A stock item takes the balance rate of item and warehouse (without a warehouse the first default one, if the user may access it); with no balance row the item's rate or 0; an existing balance of rate 0 gives 0. A non-stock item takes sum(base net amount) / sum(quantity x factor) over all submitted purchase invoice lines, else 0 ([E-STK-ITEM-274](/kb/rules/e-stk-item-3/#e-stk-item-274)).
For sales orders and quotations an item with an enabled product bundle is valued as the sum of component rate x component quantity x unit factor (1 when none), unrounded ([E-STK-ITEM-215](/kb/rules/e-stk-item-2/#e-stk-item-215)).

#### INV-R-847 Balances shown on a line
For a stock item: a Material Transfer request shows the source warehouse only, and zeros without permission on it; other rows with a warehouse sum it and its descendants and add a company total when the line type shows one; without warehouse nothing is added ([E-STK-ITEM-224](/kb/rules/e-stk-item-2/#e-stk-item-224)). The direct enquiry requires item select permission and permission on a supplied warehouse, sums projected, actual and reserved quantity (descendants when asked, zeros without warehouse) and, when a company is given, adds the company's actual total, which is empty when there are no balances ([E-STK-ITEM-267](/kb/rules/e-stk-item-3/#e-stk-item-267)).
The batch quantity on a line requires warehouse permission (even without batch) and batch select permission; it sums uncancelled bundle entries of enabled unexpired batches less point-of-sale and reservation holds, dropping non-positive results, so an expired batch shows zero ([E-STK-ITEM-268](/kb/rules/e-stk-item-3/#e-stk-item-268)).

#### INV-R-848 Stock quantity and packed quantities
A row's stock quantity is its quantity in the stock unit, else quantity x row factor, else x the item's factor for the unit (row unit, else sales unit, else stock unit), unrounded ([E-STK-ITEM-222](/kb/rules/e-stk-item-2/#e-stk-item-222)).
Packed rows are recomputed as saving would: component quantity per bundle unit x bundle row stock quantity, rounded at packed quantity precision, only for rows a rebuild would keep, using the ratio stored on a sales order packed row when the ordered quantity differs; the bundle row stock quantity is rounded when stock quantity editing for sales is on ([E-STK-ITEM-221](/kb/rules/e-stk-item-2/#e-stk-item-221)). The precision used for stock quantity in packing tests is that of the line's stock quantity field, else that of the price packing unit ([E-STK-ITEM-256](/kb/rules/e-stk-item-3/#e-stk-item-256)).

### 4.140 Transaction line lookup: prices and pricing rules

#### INV-R-849 List price on a lookup
Purchase Order, Receipt and Invoice price without the customer. A row locked to a source takes source pricing (INV-R-040). Otherwise the list rate is looked up; when zero or missing on a selling transaction and the fallback setting is on, the selling settings list is used with unit dependence cleared, its whole result replacing the first. Point-of-sale overrides apply afterwards, also to locked rows ([E-STK-ITEM-209](/kb/rules/e-stk-item-2/#e-stk-item-209)).

#### INV-R-850 After the price
Stock balances are added for stock items; each result value fills context keys that are absent, and a zero or missing context list rate is replaced; pricing rules then apply unless the row is locked ([E-STK-ITEM-210](/kb/rules/e-stk-item-2/#e-stk-item-210)).

#### INV-R-851 Single and bulk price reads
The single read returns name, price, unit, packing unit and party of matching prices in priority order (one unless more are asked). The bulk read ignores the requested unit, keeps blank or stock unit prices and returns the top one per item; items without price are absent. Neither checks permission ([E-STK-ITEM-253](/kb/rules/e-stk-item-3/#e-stk-item-253)).
The batch price is the price whose batch equals the context batch (party filter, then without parties), returned only when its unit equals the requested unit exactly and the first item is not free; otherwise 0; no exchange or unit conversion ([E-STK-ITEM-254](/kb/rules/e-stk-item-3/#e-stk-item-254)).

#### INV-R-852 Re-applying a price list
The request is validated, currency and exchange rate resolved once, and each row priced on its own copy. In document mode only existing row fields except name and document type are updated ([E-STK-ITEM-269](/kb/rules/e-stk-item-3/#e-stk-item-269)). Server documents re-apply on a conversion factor change, except Material Request; in the source that call passes the context under a keyword the function does not accept ([E-STK-ITEM-269](/kb/rules/e-stk-item-3/#e-stk-item-269)).
Per row: factor = row factor, else the item factor (default 1), stock quantity = quantity x factor unrounded. A locked row copies source rates and gets no pricing rules. With a price list but no list exchange rate, a row whose item or template has any price (even zero) is left unchanged; else it gets an empty result. Other rows take the list price (INV-R-039); a missing price leaves the value; rules then apply ([E-STK-ITEM-270](/kb/rules/e-stk-item-3/#e-stk-item-270)).

#### INV-R-853 Exchange rate of the transaction
A missing rate is 1 for company currency. Unless ignored, a rate of exactly 1 with a foreign currency is replaced by the dated rate (selling or buying side by document type), staying 1 when none. An empty or zero rate is refused. The rate is then rounded at its field precision ([E-STK-ITEM-259](/kb/rules/e-stk-item-3/#e-stk-item-259)).

#### INV-R-854 Preparing a row for pricing rules
No rules apply to a free item row or a Material Request row. With rules ignored or no item code, previously applied rules are reset only if the document exists and the row had rules. Otherwise group and brand are read from the item and party fields completed: selling reads customer group and territory (except a quotation to a non-customer) and clears supplier fields; buying reads supplier group and clears customer fields. An item without group is refused ([E-STK-ITEM-500](/kb/rules/e-stk-item-5/#e-stk-item-500)).

#### INV-R-855 Reusing and removing rules
On submission with a saved previous version, earlier rules must be reused when row (item, quantity, unit, factor, list rate, warehouse, rules) and header (company, currency, coupon, party, groups, territory, campaign, partner, price lists, dates) are unchanged; else rules are searched again, and in validation each dropped rule is reported ([E-STK-ITEM-501](/kb/rules/e-stk-item-5/#e-stk-item-501)).
A removed Rate rule refetches the list price (with the selling fallback); if none is found and any removed rule was coupon based, refuse asking for an item price, else keep the context list rate. Removed price rules clear discounts and margins and restore the list rate or zero; removed free-item rules flag the free item for removal when its quantity is enforced ([E-STK-ITEM-502](/kb/rules/e-stk-item-5/#e-stk-item-502)).

#### INV-R-856 Order of applying rules
Coupon rules not matching the context coupon and suggestion rules are skipped; validate-only rules change nothing. Product rules apply as met; over price rules: all rate rules, then margins, then discounts. When applying rules supply no margin, the margin is cleared ([E-STK-ITEM-503](/kb/rules/e-stk-item-5/#e-stk-item-503)).
A rate rule with the document currency and a non-zero rate replaces the list rate (x factor when its unit differs); every rate rule sets discount percentage 0 and clears a discount amount that came from the last purchase. Percentage margins apply in any currency, amount margins only in the same one; a later margin replaces unless multiple rules are allowed and a margin exists, in which case the margins are added, mixed types being combined as an amount (percentage margin = list rate x percent / 100) ([E-STK-ITEM-504](/kb/rules/e-stk-item-5/#e-stk-item-504)).
Discounts apply to the list rate plus margin: amounts add; a percentage converts on that base, first less accumulated discount when the rule applies on the discounted rate; percentage = total discount / margin-adjusted rate x 100; with a zero base each value goes to its own field; any non-zero flat-amount rule finally sets the percentage to 0. No intermediate rounding ([E-STK-ITEM-505](/kb/rules/e-stk-item-5/#e-stk-item-505)).

#### INV-R-857 Row tax map and desk refresh
The row tax map starts from the document tax rows not added by item templates (account to rate); the selected template's rows for accounts of the document company set or override, with not-applicable marked; a supplied template needs select permission on the public call ([E-STK-ITEM-241](/kb/rules/e-stk-item-3/#e-stk-item-241)). A rate change on a row with a non-zero rate re-selects its tax template, an empty answer clearing it ([E-STK-ITEM-518](/kb/rules/e-stk-item-5/#e-stk-item-518)). A template change fetches the map, adds missing tax rows and recalculates; clearing gives an empty map; editing tax rates or loading a tax template rebuilds the maps ([E-STK-ITEM-519](/kb/rules/e-stk-item-5/#e-stk-item-519)).

### 4.141 Transaction line lookup: serial and batch selection

#### INV-R-858 When the lookup selects identifiers
Automatic selection runs only when automatic outward bundles are on, there is no bundle, and direct fields are used or the type is point-of-sale invoice; then only for Delivery Note, POS Invoice or stock-updating Sales Invoice with a warehouse and positive stock quantity (rounded at its precision), reserved stock first ([E-STK-ITEM-216](/kb/rules/e-stk-item-2/#e-stk-item-216)).

#### INV-R-859 Batch selection
All available batches are read and, with a document, quantities taken by its rows deducted: items and current packed items of the picking warehouse or none, batch rows by stock quantity, bundle rows per entry; round, subtract, round at entry precision, drop non-positive ([E-STK-ITEM-220](/kb/rules/e-stk-item-2/#e-stk-item-220)). Only the first remaining batch in picking order is tested; it is chosen if it covers the quantity, else none, even if a later one would ([E-STK-ITEM-219](/kb/rules/e-stk-item-2/#e-stk-item-219)).
Balances come from bundle and legacy rows of enabled unexpired batches of the item in the context warehouse as of today, less point-of-sale and reservation holds, positive only, summed across warehouses; a sales order with reserved batches limits to them ([E-STK-ITEM-455](/kb/rules/e-stk-item-4/#e-stk-item-455)).
On a chosen batch, actual batch quantity is set to the requested quantity, and unless rate locked a non-zero batch price overwrites rate and list rate without conversion ([E-STK-ITEM-217](/kb/rules/e-stk-item-2/#e-stk-item-217)).

#### INV-R-860 Serial selection
Serial items without batches select only when no serials are given; serial-and-batch items do not select with direct fields on, else select when the text is empty or its count differs from the quantity. Selection is limited to the chosen batch, excludes serials on the document's rows, and writes at most the whole-number quantity; a shortage writes the shorter list and none writes empty text, without error ([E-STK-ITEM-218](/kb/rules/e-stk-item-2/#e-stk-item-218)). Used serials are those in the serial text of the named table, or of items and packed items ([E-STK-ITEM-223](/kb/rules/e-stk-item-2/#e-stk-item-223)).

#### INV-R-861 Reserved serials and order of picking
Reserved serials of the voucher (from submitted, not closed reservations with open delivery) that are in stock, not ignored and in the requested batches are picked first; a shortfall is filled from stock excluding every reserved serial, and without own reservations others' are excluded. A batch restriction removes expired batches; without one no expiry filter applies; the preferred reserved serials are not checked against point-of-sale holds ([E-STK-ITEM-453](/kb/rules/e-stk-item-4/#e-stk-item-453)).
Rows are locked, limited to the whole quantity (10000000 when zero), ordered by creation then name (LIFO descending; Expiry by batch expiry, else contract expiry, else last) ([E-STK-ITEM-454](/kb/rules/e-stk-item-4/#e-stk-item-454)). This completes INV-R-107.

### 4.142 Exchange rates and numeric precision

#### INV-R-862 Stored exchange quote
No quote for an absent currency; a non-text or unknown currency is refused; equal currencies give 1; an empty date for different currencies is refused. Stale records are excluded unless allowed (strictly newer than date less stale days). The newest record through the date for the exact pair and requested side wins (ties: not flagged for the opposite side, then name descending), even if zero; else the reciprocal of a non-zero reverse quote; else zero when the exchange service is disabled ([E-STK-ITEM-473](/kb/rules/e-stk-item-4/#e-stk-item-473)).

#### INV-R-863 Pegged currencies
When no stored quote exists, the service is enabled and pegging allowed: both pegged, rate = (1 / source ratio) x base rate x target ratio (base rate 1 for a common base, else the dated base rate; give up when missing); source pegged to target: source ratio; target pegged to source: its reciprocal; else go to the provider ([E-STK-ITEM-474](/kb/rules/e-stk-item-4/#e-stk-item-474)).

#### INV-R-864 Provider quote
Quotes are cached by date and pair; a needed lookup is refused to non-system users. Peg bases are substituted, the provider is called with a time limit (10 seconds default); a non-numeric, boolean, non-positive or non-finite answer (also from cache) is rejected; valid ones are cached 6 hours and adjusted by peg ratios. Permission errors propagate; other failures are logged, advise manual entry and return zero ([E-STK-ITEM-475](/kb/rules/e-stk-item-4/#e-stk-item-475)).

#### INV-R-865 Precision and coercion of numbers
A field's precision is its own, else for currency fields the configured currency precision then the number format (optionally the currency's), else float precision or 3 ([E-STK-ITEM-476](/kb/rules/e-stk-item-4/#e-stk-item-476)). Conversion removes commas and gives zero on null or failure; integers convert directly, else by truncation, else the default; rounding uses the explicit, system or legacy banker method and refuses unknown ones ([E-STK-ITEM-446](/kb/rules/e-stk-item-4/#e-stk-item-446)). See INV-R-464 and INV-R-688.

### 4.143 Standard cost and reconciliation

#### INV-R-866 Effective standard rate
The rate is that of the first submitted cost of item and company effective by the date (today if none), newest date then creation; no match gives none. A separate existence test counts any submitted cost regardless of date ([E-STK-ITEM-160](/kb/rules/e-stk-item-2/#e-stk-item-160)).

#### INV-R-867 Rate checks on a reconciliation
Not for adjustment entries or reconciliations generated by a standard cost. For rows of Standard Cost items ([E-STK-ITEM-477](/kb/rules/e-stk-item-4/#e-stk-item-477)):
1. Without any submitted cost, a row rate of zero or less is refused.
2. Non-zero rates are rounded at row precision and must agree within the item.
3. With a cost, when the rate differs from the one effective on the posting date, every warehouse of the company holding stock of the item must be on the document; missing ones are listed.

#### INV-R-868 Reconciliation creating a cost
Except for adjustment entries and reconciliations generated by a standard cost, before bundles and stock posting, for each item with Standard Cost and non-zero rate (once per item): when a cost exists and the effective rate equals the row rate after rounding, nothing happens; else a cost is created and submitted with the posting date and this reconciliation as origin, under the user's permissions ([E-STK-ITEM-478](/kb/rules/e-stk-item-4/#e-stk-item-478)). It precedes posting so a first cost passes the no-earlier-stock check; see INV-R-046.

#### INV-R-869 Cancelling a reconciliation
Cancellation must build one reversal per line, plus one more when old and new bundles both exist, negating the amount difference ([E-STK-ITEM-483](/kb/rules/e-stk-item-5/#e-stk-item-483)):
| Line kind | Reversal |
| --- | --- |
| Value adjustment | Zero movement, original quantity before and after, original rate and amount |
| Non-zero previous quantity with a previous bundle | Movement = minus that quantity, original quantity and rate restored, previous bundle |
| Otherwise | Movement = line quantity, closing quantity zero, line bundle and rate |

Rows post in reverse order with the explicit or stock setting negative stock allowance. Restored value = restored quantity x restored rate ([E-STK-ITEM-483](/kb/rules/e-stk-item-5/#e-stk-item-483)).
Effects: stock ledger restored; accounting per INV-R-084.

#### INV-R-870 Inventory account per reconciliation line
With item-wise accounts, the account and currency come from the first item, group or brand default of the company (items, packed, supplied and stock tables merged; raw material code preferred; mapped codes skipped); a missing one is refused. Otherwise the warehouse's effective account (row warehouse, else header); an unassigned company warehouse is refused ([E-STK-ITEM-484](/kb/rules/e-stk-item-5/#e-stk-item-484)).

#### INV-R-871 Expense added to stock on a reconciliation
When stock expense booking is on, per line: skip opening rows and rows without ledger entries; amount = sum of value differences rounded at debit precision; skip zero and non-stock. Resolve the pair as in INV-R-446; refuse a missing account. Debit expense added to stock with the signed amount and credit the contra, with row or company cost center and row or voucher project; reverse with the voucher ([E-STK-ITEM-486](/kb/rules/e-stk-item-5/#e-stk-item-486)).

### 4.144 Balance figures

#### INV-R-872 Creating a balance before rebuilding reservations
The balance of item and warehouse must be found or created (without permission checks, resolving a concurrent insert to the existing one), then updated in this order: subcontract reservation, physical reservation, production reservation ([E-STK-ITEM-494](/kb/rules/e-stk-item-5/#e-stk-item-494)).

#### INV-R-873 Sales reserved and planned quantities
These add to INV-R-058.
- Sales reserved: direct lines' stock quantity plus packed component quantity (component different from parent), each x max(0, ordered - delivered (- returned when the setting is on)) / ordered, unrounded; supplier-delivered lines excluded (a null flag counts as off, except that packed parents' delivered amounts need an explicit off, else the component is dropped), and lines delivered beyond order excluded; zero order quantity is unguarded ([E-STK-ITEM-490](/kb/rules/e-stk-item-5/#e-stk-item-490)).
- Planned: over submitted work orders not Stopped, Completed or Closed for item and finished warehouse, sum of positive (quantity - produced - process loss), process loss not deducted when completion is based on manufactured quantity ([E-STK-ITEM-493](/kb/rules/e-stk-item-5/#e-stk-item-493)).

### 4.145 Settings that change other settings, and search

#### INV-R-874 Stock settings coupling
Using direct serial and batch fields forces the selector off (switching the selector back on is refused with a notice); allowing negative stock asks for confirmation that valuation methods do not hold while stock is negative ([E-STK-ITEM-314](/kb/rules/e-stk-item-3/#e-stk-item-314)). Ticking automatic price insertion sets the update basis to price list rate when that rate is editable, else rate; choosing price list rate while it is not editable warns that prices will not update ([E-STK-ITEM-315](/kb/rules/e-stk-item-3/#e-stk-item-315)).

#### INV-R-875 Enabling the search index
Enabling the optional item search index must be refused when the server's database library is older than the minimum, naming both versions ([E-STK-ITEM-124](/kb/rules/e-stk-item-2/#e-stk-item-124)). The index itself is deployment detail and not specified.

## 10. Do not copy without a decision

These rows add to the lists in parts 5, 6 and 11.

| What the code does | Why doubtful | Rules |
| --- | --- | --- |
| Removing dimension fields leaves section and column breaks | Residue | ([E-STK-ITEM-020](/kb/rules/e-stk-item-1/#e-stk-item-020)) |
| The ledger field of a global dimension carries the label and condition of the last type processed | Wrong label | ([E-STK-ITEM-024](/kb/rules/e-stk-item-1/#e-stk-item-024)) |
| Item descriptions are written to bills, cleaned in bulk and income accounts added without validation or timestamps | Audit and checks bypassed | ([E-STK-ITEM-069](/kb/rules/e-stk-item-1/#e-stk-item-069), [E-STK-ITEM-180](/kb/rules/e-stk-item-2/#e-stk-item-180), [E-STK-ITEM-101](/kb/rules/e-stk-item-1/#e-stk-item-101)) |
| The price seeded from the standard rate is named by item and can fail item creation | Side effect blocks a master | ([E-STK-ITEM-037](/kb/rules/e-stk-item-1/#e-stk-item-037)) |
| Variant tax and reorder borrowing differs between two paths and mutates a cached record | Inconsistent | ([E-STK-ITEM-047](/kb/rules/e-stk-item-1/#e-stk-item-047), [E-STK-ITEM-225](/kb/rules/e-stk-item-2/#e-stk-item-225)) |
| A company default row overlays empty values onto item data | Data hidden | ([E-STK-ITEM-100](/kb/rules/e-stk-item-1/#e-stk-item-100)) |
| Deferral account looked up when either flag is set | Account on a side that is off | ([E-STK-ITEM-242](/kb/rules/e-stk-item-3/#e-stk-item-242)) |
| A customer group fallback stops at the first group row even if it names a customer | Code missed | ([E-STK-ITEM-261](/kb/rules/e-stk-item-3/#e-stk-item-261)) |
| Point-of-sale overrides depend on a request-cached profile; a second row without profile gets none | Order dependent | ([E-STK-ITEM-263](/kb/rules/e-stk-item-3/#e-stk-item-263)) |
| Point-of-sale invoice is treated as buying without a customer | Wrong side | ([E-STK-ITEM-451](/kb/rules/e-stk-item-4/#e-stk-item-451)) |
| Non-stock valuation averages all submitted purchase invoices of every company, returns included; bundle and default bill lookups skip permission or ordering | Wrong or arbitrary value | ([E-STK-ITEM-274](/kb/rules/e-stk-item-3/#e-stk-item-274), [E-STK-ITEM-215](/kb/rules/e-stk-item-2/#e-stk-item-215), [E-STK-ITEM-272](/kb/rules/e-stk-item-3/#e-stk-item-272)) |
| Picking warehouse is the context one while the guard tests the result one; only the first batch is tested; batch balance field gets the requested quantity | Misleading selection | ([E-STK-ITEM-216](/kb/rules/e-stk-item-2/#e-stk-item-216), [E-STK-ITEM-219](/kb/rules/e-stk-item-2/#e-stk-item-219), [E-STK-ITEM-217](/kb/rules/e-stk-item-2/#e-stk-item-217)) |
| Batch price is written without exchange conversion | Wrong currency | ([E-STK-ITEM-217](/kb/rules/e-stk-item-2/#e-stk-item-217), [E-STK-ITEM-254](/kb/rules/e-stk-item-3/#e-stk-item-254)) |
| Server price re-application passes an argument the function does not accept | Defect | ([E-STK-ITEM-269](/kb/rules/e-stk-item-3/#e-stk-item-269)) |
| A foreign exchange rate of 1 passes when no quote exists, while an empty rate is refused without lookup | Inconsistent | ([E-STK-ITEM-259](/kb/rules/e-stk-item-3/#e-stk-item-259)) |
| Historic factor and order quantity divisions are unguarded | Runtime failure | ([E-STK-ITEM-098](/kb/rules/e-stk-item-1/#e-stk-item-098), [E-STK-ITEM-490](/kb/rules/e-stk-item-5/#e-stk-item-490)) |
| Reorder form copies Customer Provided into a row whose choices exclude it | Invalid value | ([E-STK-ITEM-294](/kb/rules/e-stk-item-3/#e-stk-item-294)) |
| Refreshing a fixed asset form rewrites three flags | Silent change | ([E-STK-ITEM-293](/kb/rules/e-stk-item-3/#e-stk-item-293)) |
| Form and server differ on units when a capacity input is zero | Stale stored capacity | ([E-STK-ITEM-140](/kb/rules/e-stk-item-2/#e-stk-item-140), [E-STK-ITEM-307](/kb/rules/e-stk-item-3/#e-stk-item-307)) |

## 11. Open questions

These add to the questions in parts 5, 6 and 11.

1. Which variant borrowing rule applies, on load or at row defaulting ([E-STK-ITEM-047](/kb/rules/e-stk-item-1/#e-stk-item-047), [E-STK-ITEM-225](/kb/rules/e-stk-item-2/#e-stk-item-225))?
2. How does the blanket order query treat an unresolved customer ([E-STK-ITEM-276](/kb/rules/e-stk-item-3/#e-stk-item-276))?
3. Do price inserts made from the standard rate apply permission checks? The rule marks this as not re-read ([E-STK-ITEM-037](/kb/rules/e-stk-item-1/#e-stk-item-037)).
4. The item-wise inventory account helper has no caller ([E-STK-ITEM-244](/kb/rules/e-stk-item-3/#e-stk-item-244)). Is it needed?
5. Should pricing rules be part of this specification? Part 1 lists pricing rules as out of scope, but these application steps belong to this package ([E-STK-ITEM-500](/kb/rules/e-stk-item-5/#e-stk-item-500) to [E-STK-ITEM-505](/kb/rules/e-stk-item-5/#e-stk-item-505)); the rule search and free item calculation are outside them.

## 12. Traceability

Test hints are suggested checks.

| Requirement | Rules | Test hint |
| --- | --- | --- |
| INV-R-801 | [E-STK-ITEM-010](/kb/rules/e-stk-item-1/#e-stk-item-010) | A restricted item on a child row of a sales order of another company is checked. |
| INV-R-802 | [E-STK-ITEM-011](/kb/rules/e-stk-item-1/#e-stk-item-011) | Restricted item with no rows: refused everywhere. |
| INV-R-803 | [E-STK-ITEM-018](/kb/rules/e-stk-item-1/#e-stk-item-018), [E-STK-ITEM-015](/kb/rules/e-stk-item-1/#e-stk-item-015) | "Cost Project" yields field cost_project. |
| INV-R-804 | [E-STK-ITEM-013](/kb/rules/e-stk-item-1/#e-stk-item-013) | Only cancelled entries carry a value: not used. |
| INV-R-805 | [E-STK-ITEM-024](/kb/rules/e-stk-item-1/#e-stk-item-024), [E-STK-ITEM-025](/kb/rules/e-stk-item-1/#e-stk-item-025) | A global dimension appears on the ledger once. |
| INV-R-806 | [E-STK-ITEM-020](/kb/rules/e-stk-item-1/#e-stk-item-020) | After deletion the line types have no dimension field. |
| INV-R-807 | [E-STK-ITEM-034](/kb/rules/e-stk-item-1/#e-stk-item-034), [E-STK-ITEM-180](/kb/rules/e-stk-item-2/#e-stk-item-180) | Enable cleaning; a description with script content is cleaned by the job. |
| INV-R-808 | [E-STK-ITEM-044](/kb/rules/e-stk-item-1/#e-stk-item-044) | Shelf life 0.5 counts as 0 days: refused. |
| INV-R-809 | [E-STK-ITEM-047](/kb/rules/e-stk-item-1/#e-stk-item-047), [E-STK-ITEM-225](/kb/rules/e-stk-item-2/#e-stk-item-225) | A variant with its own tax row borrows none at defaulting. |
| INV-R-810 | [E-STK-ITEM-053](/kb/rules/e-stk-item-1/#e-stk-item-053), [E-STK-ITEM-059](/kb/rules/e-stk-item-1/#e-stk-item-059), [E-STK-ITEM-069](/kb/rules/e-stk-item-1/#e-stk-item-069) | Rename the description; a submitted bill line shows the new text. |
| INV-R-811 | [E-STK-ITEM-036](/kb/rules/e-stk-item-1/#e-stk-item-036), [E-STK-ITEM-037](/kb/rules/e-stk-item-1/#e-stk-item-037) | Standard rate 80, foreign list, exchange 80: price 1. |
| INV-R-812 | [E-STK-ITEM-101](/kb/rules/e-stk-item-1/#e-stk-item-101) | A filled default is not overwritten. |
| INV-R-813 | [E-STK-ITEM-507](/kb/rules/e-stk-item-5/#e-stk-item-507) | Two rows for one company: refused. |
| INV-R-814 | [E-STK-ITEM-287](/kb/rules/e-stk-item-3/#e-stk-item-287), [E-STK-ITEM-288](/kb/rules/e-stk-item-3/#e-stk-item-288), [E-STK-ITEM-293](/kb/rules/e-stk-item-3/#e-stk-item-293) | Change stock unit on the form; conversion rows are gone. |
| INV-R-815 | [E-STK-ITEM-294](/kb/rules/e-stk-item-3/#e-stk-item-294) | Default Material Transfer gives Transfer. |
| INV-R-816 | [E-STK-ITEM-295](/kb/rules/e-stk-item-3/#e-stk-item-295) | Edit the group of a chosen customer: restored. |
| INV-R-817 | [E-STK-ITEM-141](/kb/rules/e-stk-item-2/#e-stk-item-141), [E-STK-ITEM-142](/kb/rules/e-stk-item-2/#e-stk-item-142) | Two defaults for one item: only the last stays default. |
| INV-R-818 | [E-STK-ITEM-509](/kb/rules/e-stk-item-5/#e-stk-item-509) | Change manufacturer A to B on a row; B's part number appears. |
| INV-R-819 | [E-STK-ITEM-140](/kb/rules/e-stk-item-2/#e-stk-item-140), [E-STK-ITEM-307](/kb/rules/e-stk-item-3/#e-stk-item-307) | 8 hours, 2 stations, 1 shift, 7 minutes, yield 90: units 137, capacity 124. |
| INV-R-820 | [E-STK-ITEM-161](/kb/rules/e-stk-item-2/#e-stk-item-161), [E-STK-ITEM-162](/kb/rules/e-stk-item-2/#e-stk-item-162) | Item and company without account: posting refused. |
| INV-R-821 | [E-STK-ITEM-164](/kb/rules/e-stk-item-2/#e-stk-item-164), [E-STK-ITEM-165](/kb/rules/e-stk-item-2/#e-stk-item-165) | Add barcodes to the list: refused. |
| INV-R-822 | [E-STK-ITEM-458](/kb/rules/e-stk-item-4/#e-stk-item-458) | Variant Red/M shows both attribute lines once. |
| INV-R-823 | [E-STK-ITEM-464](/kb/rules/e-stk-item-4/#e-stk-item-464) | Request the same pair twice: one variant. |
| INV-R-824 | [E-STK-ITEM-466](/kb/rules/e-stk-item-4/#e-stk-item-466), [E-STK-ITEM-303](/kb/rules/e-stk-item-3/#e-stk-item-303) | Ask for an existing combination: link only. |
| INV-R-825 | [E-STK-ITEM-302](/kb/rules/e-stk-item-3/#e-stk-item-302), [E-STK-ITEM-301](/kb/rules/e-stk-item-3/#e-stk-item-301) | Bounds 0 to 10, step 0.5, value 2.3: stopped. |
| INV-R-826 | [E-STK-ITEM-306](/kb/rules/e-stk-item-3/#e-stk-item-306) | Tick then untick: the list is empty. |
| INV-R-827 | [E-STK-ITEM-118](/kb/rules/e-stk-item-1/#e-stk-item-118) | New batch item with opening stock has a bundle on the line. |
| INV-R-828 | [E-STK-ITEM-298](/kb/rules/e-stk-item-3/#e-stk-item-298) | No default row with a company: notice, nothing happens. |
| INV-R-829 | [E-STK-ITEM-468](/kb/rules/e-stk-item-4/#e-stk-item-468), [E-STK-ITEM-200](/kb/rules/e-stk-item-2/#e-stk-item-200) | Move a parent under its child: refused. |
| INV-R-830 | [E-STK-ITEM-202](/kb/rules/e-stk-item-2/#e-stk-item-202) | Account used by no warehouse: refused. |
| INV-R-831 | [E-STK-ITEM-168](/kb/rules/e-stk-item-2/#e-stk-item-168), [E-STK-ITEM-170](/kb/rules/e-stk-item-2/#e-stk-item-170) | A list that is both buying and selling fills only the selling default. |
| INV-R-832 | [E-STK-ITEM-148](/kb/rules/e-stk-item-2/#e-stk-item-148), [E-STK-ITEM-308](/kb/rules/e-stk-item-3/#e-stk-item-308) | A supplier price shows the supplier as reference. |
| INV-R-833 | [E-STK-ITEM-206](/kb/rules/e-stk-item-2/#e-stk-item-206), [E-STK-ITEM-451](/kb/rules/e-stk-item-4/#e-stk-item-451) | Unknown barcode with a valid serial: refused. |
| INV-R-834 | [E-STK-ITEM-208](/kb/rules/e-stk-item-2/#e-stk-item-208), [E-STK-ITEM-211](/kb/rules/e-stk-item-2/#e-stk-item-211) | Lead time 5 days from 1 May gives 6 May. |
| INV-R-835 | [E-STK-ITEM-452](/kb/rules/e-stk-item-4/#e-stk-item-452), [E-STK-ITEM-100](/kb/rules/e-stk-item-1/#e-stk-item-100) | An empty company value hides the item value. |
| INV-R-836 | [E-STK-ITEM-228](/kb/rules/e-stk-item-2/#e-stk-item-228) | Requested quantity 0 becomes 1. |
| INV-R-837 | [E-STK-ITEM-226](/kb/rules/e-stk-item-2/#e-stk-item-226) | CWIP on, no account anywhere: refused. |
| INV-R-838 | [E-STK-ITEM-229](/kb/rules/e-stk-item-2/#e-stk-item-229), [E-STK-ITEM-244](/kb/rules/e-stk-item-3/#e-stk-item-244) | A service item gets the service account. |
| INV-R-839 | [E-STK-ITEM-242](/kb/rules/e-stk-item-3/#e-stk-item-242) | Start 1 January, 12 months: end 31 December. |
| INV-R-840 | [E-STK-ITEM-231](/kb/rules/e-stk-item-2/#e-stk-item-231), [E-STK-ITEM-098](/kb/rules/e-stk-item-1/#e-stk-item-098) | Historic 120 per box of 12, request per piece: 10. |
| INV-R-841 | [E-STK-ITEM-233](/kb/rules/e-stk-item-2/#e-stk-item-233), [E-STK-ITEM-234](/kb/rules/e-stk-item-2/#e-stk-item-234) | Two barcodes leave the row barcode empty. |
| INV-R-842 | [E-STK-ITEM-261](/kb/rules/e-stk-item-3/#e-stk-item-261), [E-STK-ITEM-262](/kb/rules/e-stk-item-3/#e-stk-item-262) | A group row that also names another customer gives no code. |
| INV-R-843 | [E-STK-ITEM-263](/kb/rules/e-stk-item-3/#e-stk-item-263) | Profile warehouse replaces the item default. |
| INV-R-844 | [E-STK-ITEM-516](/kb/rules/e-stk-item-5/#e-stk-item-516), [E-STK-ITEM-272](/kb/rules/e-stk-item-3/#e-stk-item-272), [E-STK-ITEM-517](/kb/rules/e-stk-item-5/#e-stk-item-517), [E-STK-ITEM-520](/kb/rules/e-stk-item-5/#e-stk-item-520) | Flagged row with no order: rate 0. |
| INV-R-845 | [E-STK-ITEM-276](/kb/rules/e-stk-item-3/#e-stk-item-276) | Ordered exactly at the allowance: not offered. |
| INV-R-846 | [E-STK-ITEM-274](/kb/rules/e-stk-item-3/#e-stk-item-274), [E-STK-ITEM-215](/kb/rules/e-stk-item-2/#e-stk-item-215) | Bundle of 2 x rate 5 and 1 x rate 3: 13. |
| INV-R-847 | [E-STK-ITEM-224](/kb/rules/e-stk-item-2/#e-stk-item-224), [E-STK-ITEM-267](/kb/rules/e-stk-item-3/#e-stk-item-267), [E-STK-ITEM-268](/kb/rules/e-stk-item-3/#e-stk-item-268) | Warehouse not permitted: refused. |
| INV-R-848 | [E-STK-ITEM-222](/kb/rules/e-stk-item-2/#e-stk-item-222), [E-STK-ITEM-221](/kb/rules/e-stk-item-2/#e-stk-item-221), [E-STK-ITEM-256](/kb/rules/e-stk-item-3/#e-stk-item-256) | Bundle of 3 per parent, parent 2: packed 6. |
| INV-R-849 | [E-STK-ITEM-209](/kb/rules/e-stk-item-2/#e-stk-item-209) | No price in the customer list: default selling list is used. |
| INV-R-850 | [E-STK-ITEM-210](/kb/rules/e-stk-item-2/#e-stk-item-210) | A typed discount of 0 is kept. |
| INV-R-851 | [E-STK-ITEM-253](/kb/rules/e-stk-item-3/#e-stk-item-253), [E-STK-ITEM-254](/kb/rules/e-stk-item-3/#e-stk-item-254) | A blank-unit batch price is never returned. |
| INV-R-852 | [E-STK-ITEM-269](/kb/rules/e-stk-item-3/#e-stk-item-269), [E-STK-ITEM-270](/kb/rules/e-stk-item-3/#e-stk-item-270) | Missing list exchange rate with a price: row unchanged. |
| INV-R-853 | [E-STK-ITEM-259](/kb/rules/e-stk-item-3/#e-stk-item-259) | Foreign currency, no rate field, not looked up: refused. |
| INV-R-854 | [E-STK-ITEM-500](/kb/rules/e-stk-item-5/#e-stk-item-500) | Free item row gets no rule. |
| INV-R-855 | [E-STK-ITEM-501](/kb/rules/e-stk-item-5/#e-stk-item-501), [E-STK-ITEM-502](/kb/rules/e-stk-item-5/#e-stk-item-502) | Lower the quantity below a rule threshold: rate returns to list. |
| INV-R-856 | [E-STK-ITEM-503](/kb/rules/e-stk-item-5/#e-stk-item-503), [E-STK-ITEM-504](/kb/rules/e-stk-item-5/#e-stk-item-504), [E-STK-ITEM-505](/kb/rules/e-stk-item-5/#e-stk-item-505) | List 100, margin 10 percent, discount 10 percent: 11 off 110. |
| INV-R-857 | [E-STK-ITEM-241](/kb/rules/e-stk-item-3/#e-stk-item-241), [E-STK-ITEM-518](/kb/rules/e-stk-item-5/#e-stk-item-518), [E-STK-ITEM-519](/kb/rules/e-stk-item-5/#e-stk-item-519) | A template row of another company is ignored. |
| INV-R-858 | [E-STK-ITEM-216](/kb/rules/e-stk-item-2/#e-stk-item-216) | A return row selects nothing. |
| INV-R-859 | [E-STK-ITEM-220](/kb/rules/e-stk-item-2/#e-stk-item-220), [E-STK-ITEM-219](/kb/rules/e-stk-item-2/#e-stk-item-219), [E-STK-ITEM-455](/kb/rules/e-stk-item-4/#e-stk-item-455), [E-STK-ITEM-217](/kb/rules/e-stk-item-2/#e-stk-item-217) | First batch holds 3, second 10, need 5: none chosen. |
| INV-R-860 | [E-STK-ITEM-218](/kb/rules/e-stk-item-2/#e-stk-item-218), [E-STK-ITEM-223](/kb/rules/e-stk-item-2/#e-stk-item-223) | Need 3, 2 free: 2 written. |
| INV-R-861 | [E-STK-ITEM-453](/kb/rules/e-stk-item-4/#e-stk-item-453), [E-STK-ITEM-454](/kb/rules/e-stk-item-4/#e-stk-item-454) | Quantity 0.5 truncates to no limit. |
| INV-R-862 | [E-STK-ITEM-473](/kb/rules/e-stk-item-4/#e-stk-item-473) | Only a reverse quote 80: forward 0.0125. |
| INV-R-863 | [E-STK-ITEM-474](/kb/rules/e-stk-item-4/#e-stk-item-474) | Two currencies pegged to one base: ratio of ratios. |
| INV-R-864 | [E-STK-ITEM-475](/kb/rules/e-stk-item-4/#e-stk-item-475) | Provider returns 0: rate 0 with a message. |
| INV-R-865 | [E-STK-ITEM-476](/kb/rules/e-stk-item-4/#e-stk-item-476), [E-STK-ITEM-446](/kb/rules/e-stk-item-4/#e-stk-item-446) | Unknown rounding method: refused. |
| INV-R-866 | [E-STK-ITEM-160](/kb/rules/e-stk-item-2/#e-stk-item-160) | Only a future cost: exists, but no effective rate. |
| INV-R-867 | [E-STK-ITEM-477](/kb/rules/e-stk-item-4/#e-stk-item-477) | Change the rate for one of two stocked warehouses: refused. |
| INV-R-868 | [E-STK-ITEM-478](/kb/rules/e-stk-item-4/#e-stk-item-478) | Opening reconciliation at 50 creates a cost of 50. |
| INV-R-869 | [E-STK-ITEM-483](/kb/rules/e-stk-item-5/#e-stk-item-483) | Cancel a count of 8 over 10: balance 10 again. |
| INV-R-870 | [E-STK-ITEM-484](/kb/rules/e-stk-item-5/#e-stk-item-484) | No mapping anywhere: refused naming the item. |
| INV-R-871 | [E-STK-ITEM-486](/kb/rules/e-stk-item-5/#e-stk-item-486) | Gain of 50: debit expense added 50, credit contra 50. |
| INV-R-872 | [E-STK-ITEM-494](/kb/rules/e-stk-item-5/#e-stk-item-494) | Two concurrent rebuilds leave one balance. |
| INV-R-873 | [E-STK-ITEM-490](/kb/rules/e-stk-item-5/#e-stk-item-490), [E-STK-ITEM-493](/kb/rules/e-stk-item-5/#e-stk-item-493) | Order 10, delivered 4, returned 1 with the setting on: 5. |
| INV-R-874 | [E-STK-ITEM-314](/kb/rules/e-stk-item-3/#e-stk-item-314), [E-STK-ITEM-315](/kb/rules/e-stk-item-3/#e-stk-item-315) | Enable direct fields: selector disabled. |
| INV-R-875 | [E-STK-ITEM-124](/kb/rules/e-stk-item-2/#e-stk-item-124) | Old library: refused. |
