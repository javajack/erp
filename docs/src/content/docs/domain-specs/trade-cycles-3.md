---
title: "Trade cycles (part 3: further requirements for buying, selling, returns and status tracking controllers)"
description: "Further requirements for validation, valuation, postings, entry-time behaviour, returns, budgets and serial and batch handling on trade documents."
sidebar:
  order: 42
---

This part completes the earlier parts (trade-cycles.md and trade-cycles-2.md) for buying, selling, returns and status tracking controllers. It uses their terms and record names; requirement ids continue from TRD-R-201.

## A. Buying validation and defaulting

### TRD-R-201 Order of buying validation
Purchase orders, supplier quotations, material requests, goods receipts and purchase invoices must run one shared buying validation; a request for quotation must run only the non-zero quantity and stock quantity steps. The order is: check the buying terms template and price standalone debit notes; run the general validation (which first fills missing values, sets internal transfer rates, computes taxes and totals and writes the total in words); fill a missing supplier name; check item eligibility, manufacturer part numbers and units; derive received quantity and then stock quantities; adjust tax categories and check valuation deductions; check warehouses and source warehouses; render addresses; check asset returns and recurrence dates; prepare internal transfer bundles. Default filling in the general step does not run for a change after submission. ([E-CTL-TRADE-002](/kb/rules/e-ctl-trade-1/#e-ctl-trade-002))

Goods receipts and purchase invoices must then run these steps. For an invoice, the duplicate receipt check runs here only when the invoice does not move stock. For receipts and stock-moving invoices: clear return warehouses, check the rejection location and quantities, run item and putaway capacity checks, validate subcontracting, create supplied-material rows (old subcontracting flow only) and load landed costs (both flows). For both document types, including invoices that move no stock: establish charge allocation, value the items, synchronise accepted serial and batch bundles and then set bundles, in that order. ([E-CTL-TRADE-003](/kb/rules/e-ctl-trade-1/#e-ctl-trade-003))

### TRD-R-202 Purchase party, supplier and price list defaults
Before validation of a purchase document the system must: take a supplier from item defaults when none is set and set the buying price list currency; when a supplier is present, read party details for the company, document type and the supplier, shipping, dispatch and billing addresses and contact, and write each returned value only where the field is empty (null) and the value is not null, so entered empty strings and zeros are kept; refresh contact details only when the contact changed and only those the client did not send; then fill missing item details on every row. The payment terms template is not looked up when the document ignores default payment terms. A user without permission on the supplier is refused unless permissions are bypassed. ([E-CTL-TRADE-021](/kb/rules/e-ctl-trade-1/#e-ctl-trade-021))

Where a document has a header supplier field that is empty, the system must scan rows in order and take the default supplier of the item for the company, else of the item's own item group for the company, stopping at the first hit. Parent groups and brand are not consulted. ([E-CTL-TRADE-024](/kb/rules/e-ctl-trade-1/#e-ctl-trade-024))

### TRD-R-203 Manufacturer part number on change
When a saved row's manufacturer changes to a different, non-empty value, the part number is unchanged, and the item does not already record the new manufacturer with that part number, the system must take the new manufacturer's part number for the item if one exists, and otherwise keep the current value. A document never saved keeps all entered part numbers. ([E-CTL-TRADE-004](/kb/rules/e-ctl-trade-1/#e-ctl-trade-004))

### TRD-R-204 Default terms on a draft
On loading a draft with a company and no terms text, the system must keep the chosen terms template or else take the company's default buying template (selling documents: default selling template), and render its text only when the template exists, is enabled and is marked for that side. Rendering needs read permission on the template. A template syntax or argument error, or a permission failure, leaves the terms empty with a warning; a template that accesses internal (double-underscore) attributes is refused and stops the load. On the buying side a disabled or selling-only default still has its name placed on the document with no text. Purchase orders do not run this buying step. ([E-CTL-TRADE-006](/kb/rules/e-ctl-trade-1/#e-ctl-trade-006), [E-CTL-TRADE-163](/kb/rules/e-ctl-trade-2/#e-ctl-trade-163))

Submitted delivery notes and sales invoices are told whether quality inspection after delivery is allowed (stock setting). ([E-CTL-TRADE-163](/kb/rules/e-ctl-trade-2/#e-ctl-trade-163))

### TRD-R-205 Selling validation order and selling defaults
Every selling transaction must be validated in this order: sales terms; general validation (which includes computing incoming costs, so that costs exist when the price floor is tested); customer; item eligibility; units; maximum discount (skipped only for debit notes and returns); price checks, stock quantities, purchase references, gross profit, income defaults and address text; price list geography, duplicate rows and target locations; reservation locations (sales invoice); recurrence dates and sample retention; serial and batch bundles, separately for item rows and packed rows. ([E-CTL-TRADE-164](/kb/rules/e-ctl-trade-2/#e-ctl-trade-164))

Selling default filling must run the general defaults first, then resolve lead or customer details, set the selling price list currency and fill missing item values, and finally fill an empty company contact person from the company's default sales contact. ([E-CTL-TRADE-169](/kb/rules/e-ctl-trade-2/#e-ctl-trade-169))

Party data precedence: an explicit customer wins. On an opportunity, origin Customer means customer and any other origin means lead; a quotation accepts only Customer or Lead. For a customer, party details are requested with document, company, posting date, addresses and contact; payment terms are requested only when the company changed; team data is dropped on documents with no sales team, and the partner commission rate is dropped when a partner is already set; only gaps are filled. For a lead, gaps are filled with the transaction date (before the posting date) as date context. Unless permissions are bypassed, the lookup is refused when the user cannot access the customer or lead, or the customer is not allowed for the company. ([E-CTL-TRADE-170](/kb/rules/e-ctl-trade-2/#e-ctl-trade-170))

### TRD-R-206 Totals in words
Where a document has a field for the total in words, the system must spell the absolute rounded total when rounding is enabled and the document has a rounded total field, else the absolute grand total; the base-currency text uses company currency and the other the document currency, so returns lose their sign. The document's own rounded-total switch applies when it has one, otherwise the global setting. On selling documents a missing amount counts as zero. ([E-CTL-TRADE-035](/kb/rules/e-ctl-trade-1/#e-ctl-trade-035), [E-CTL-TRADE-173](/kb/rules/e-ctl-trade-2/#e-ctl-trade-173))

### TRD-R-207 Subcontracting inputs on purchase documents
A subcontracted purchase document must refuse any row that also names a source (from) warehouse. ([E-CTL-TRADE-031](/kb/rules/e-ctl-trade-1/#e-ctl-trade-031))

In the old subcontracting flow, a subcontracted goods receipt or stock-moving purchase invoice must name the supplier warehouse; other document types do not require it. ([E-CTL-TRADE-052](/kb/rules/e-ctl-trade-1/#e-ctl-trade-052))

In the old flow every raw material row of a subcontracted purchase order must have a reserve warehouse; the refusal names the raw material. ([E-CTL-TRADE-054](/kb/rules/e-ctl-trade-1/#e-ctl-trade-054))

- The check runs before the raw material rows are rebuilt in the same validation, so newly created rows are first checked on the next validation. ([E-CTL-TRADE-054](/kb/rules/e-ctl-trade-1/#e-ctl-trade-054))

### TRD-R-208 Budget validation on buying documents
With the newer budget controller (legacy switch off), buying documents must be budget-checked as a whole, in any document status. With the legacy switch on, only submitted documents are checked, row by row, with the header's document type, company and posting date, using the schedule date for material requests and the transaction date otherwise. A purchase order is checked on submission after ordered quantities are refreshed and during item editing; a material request is checked on submission only when its purpose is Purchase and any submitted budget applies to material requests (that existence test is not limited to the company). ([E-CTL-TRADE-081](/kb/rules/e-ctl-trade-1/#e-ctl-trade-081))

### TRD-R-209 Exchange rate of a standalone debit note
When a standalone debit note is priced, the exchange divisor must be 1 if the currency (document currency, else the supplier's default currency) is absent or equals company currency, or if company currency is absent; otherwise it is the document conversion rate, or 1 when that is empty. ([E-CTL-TRADE-019](/kb/rules/e-ctl-trade-1/#e-ctl-trade-019))

## B. Valuation of purchased goods

### TRD-R-210 Which rows are valued and the valued quantity
Charge shares and valuation must be computed on every goods receipt and purchase invoice, including invoices that move no stock. A row without an item code, or with neither accepted nor rejected quantity, gets a zero valuation rate and consumes no tax. Only stock and fixed asset rows receive a computed item tax amount and a valuation rate; a coded non-stock row still consumes its share of net-total tax, is valued at zero and keeps any item tax amount it already held. ([E-CTL-TRADE-036](/kb/rules/e-ctl-trade-1/#e-ctl-trade-036), [E-CTL-TRADE-037](/kb/rules/e-ctl-trade-1/#e-ctl-trade-037), [E-CTL-TRADE-038](/kb/rules/e-ctl-trade-1/#e-ctl-trade-038))

Valued stock units = accepted quantity x conversion factor (rounded to stock quantity precision), plus rejected quantity x factor (rounded likewise) only on a stock-moving purchase invoice with rejected quantity, outside same-company internal supply, when both "bill for rejected quantity" and "value rejected material" are on. ([E-CTL-TRADE-041](/kb/rules/e-ctl-trade-1/#e-ctl-trade-041))

For division, fall back in order: valued units; then rejected quantity x factor (rounded); then accepted quantity x factor (unrounded). ([E-CTL-TRADE-037](/kb/rules/e-ctl-trade-1/#e-ctl-trade-037))

A zero conversion factor is replaced by the item unit factor or 1; other row numbers are rounded to their field precision before use. ([E-CTL-TRADE-037](/kb/rules/e-ctl-trade-1/#e-ctl-trade-037))

### TRD-R-211 Valuation rate formula
Valuation rate per stock unit = (net amount + item tax amount + landed cost amount + adjustment) / valued stock units, where the adjustment is the raw material supplied cost in the old subcontracting flow and otherwise the difference against the purchase invoice amount. The supplied material cost must also be stored on the row. The quotient is not rounded. A regional extension may then adjust the result ([India] the ineligible input tax adjustment in part 1, section 8). ([E-CTL-TRADE-038](/kb/rules/e-ctl-trade-1/#e-ctl-trade-038))

The net amount is the base net amount of the row, except: when an internal source cost rate is set, amount = accepted stock units (rounded) x source rate / conversion factor, using the rejected quantity on an internal receipt that accepts zero; when the amount is zero, rejection valuation is on and there is a rejected quantity, amount = rejected quantity x base net rate. ([E-CTL-TRADE-037](/kb/rules/e-ctl-trade-1/#e-ctl-trade-037))

### TRD-R-212 Value of rejected units
A row linked to a receipt or invoice line that came from a source warehouse qualifies for a rejected value in all cases; otherwise rejection valuation must be on, and an invoice must also bill rejected quantity, else the rejected value is zero. For internal transfers or rows with zero accepted quantity the rejected rate equals the row valuation rate; otherwise it is base net rate / conversion factor (1 when absent or zero). ([E-CTL-TRADE-040](/kb/rules/e-ctl-trade-1/#e-ctl-trade-040))

On a goods receipt (not same-company internal) with rejection valuation on, a row accepting nothing must be weighted by its rejected quantity when charges are allocated by quantity. On returns, rows linked to an original row that accepted some quantity or carried no item tax stay at zero; a return row with no original link is eligible. ([E-CTL-TRADE-047](/kb/rules/e-ctl-trade-1/#e-ctl-trade-047))

### TRD-R-213 Which taxes enter item cost
Only charges of category Valuation or Valuation and Total enter item cost; a deduction is negated. On-net-total charges are shared by account and rate; actual charges flagged to be allocated wholly to stock items are shared over stock and asset rows only; other charges without item-wise allocation are shared over all coded rows, and item-wise tax amounts are added for on-quantity charges and for previous-row charges flagged item-wise with a non-zero amount. ([E-CTL-TRADE-042](/kb/rules/e-ctl-trade-1/#e-ctl-trade-042), [E-CTL-TRADE-044](/kb/rules/e-ctl-trade-1/#e-ctl-trade-044))

The net-total tax share of a row = sum over tax accounts of basis x rate / 100 x sign, unrounded, where the rate is the row's own rate for that account (not-applicable skipped, missing = 0) and the basis is base net amount, or quantity x internal source rate when that rate is set. ([E-CTL-TRADE-043](/kb/rules/e-ctl-trade-1/#e-ctl-trade-043))

Only previous-row charges carry the item-wise flag. It is rewritten on every validation: a return linked to an original copies the flag of the original tax with the same type and account, else 1; other charge types get 0. ([E-CTL-TRADE-039](/kb/rules/e-ctl-trade-1/#e-ctl-trade-039))

### TRD-R-214 Sharing one charge across rows
A charge must be spread in proportion to signed base net amount, or to chargeable quantity when the amounts total zero. Rows with zero weight are skipped. Each share is charge x (row basis / total basis), rounded at the row's item-tax precision; the last participating row takes the rounded remainder. Shares accumulate per row without further rounding. A zero charge, no participants or a zero quantity total allocate nothing, and a restricted charge with no stock or asset row is not allocated. ([E-CTL-TRADE-046](/kb/rules/e-ctl-trade-1/#e-ctl-trade-046))

Where item-wise amounts already exist they must be read from the live calculation, else from the saved tax detail records; the last amount for a tax and row wins. ([E-CTL-TRADE-045](/kb/rules/e-ctl-trade-1/#e-ctl-trade-045))

### TRD-R-215 Rounding remainder of net-total tax
The system must precompute the total net-total tax and give each qualifying row its own computed share, reducing the balance; the row in the final row position takes whatever balance is left. Item tax amount = round(net-total share + allocated and item-wise charges, item-tax precision). Rows without an item code, or with neither accepted nor rejected quantity, get zero and consume no net tax. A non-stock, non-asset row is valued at zero even though it consumed a share. (The treatment of the last row is in "Do not copy without a decision".) ([E-CTL-TRADE-036](/kb/rules/e-ctl-trade-1/#e-ctl-trade-036))

### TRD-R-216 Capitalised amount per tax
The amount capitalised from each valuation tax with a non-zero signed amount must be: for item-wise taxes, the sum of shares on stock and asset rows; for actual charges not flagged to go wholly to stock, the stock and asset share of an allocation over all coded rows; otherwise the whole signed amount. The result is not rounded. ([E-CTL-TRADE-048](/kb/rules/e-ctl-trade-1/#e-ctl-trade-048))

### TRD-R-217 Purchase expense entry
With "book stock expense entries" on, a goods receipt or stock-moving purchase invoice must, for each stock item row, post: debit purchase expense, credit purchase expense contra, amount = round(valuation rate x signed accepted stock quantity) minus round(landed cost amount), both at base amount precision, the difference not rounded again; skip when zero. Returns give negative amounts in the same columns. Cancellation reverses the entry with the rest of the voucher accounting ([E-CTL-TRADE-444](/kb/rules/e-ctl-trade-4/#e-ctl-trade-444)). Rejected quantity is not part of it. Accounts are validated before the amount is tested. ([E-CTL-TRADE-034](/kb/rules/e-ctl-trade-1/#e-ctl-trade-034))

Both accounts are resolved for item and company: item defaults first; if the expense account is missing, the pair is replaced by item group and then brand defaults; each remaining gap is filled from the company. A still-missing account refuses the posting and names it. ([E-CTL-TRADE-033](/kb/rules/e-ctl-trade-1/#e-ctl-trade-033))

## C. Internal transfer receipts: serial, batch and quantity

### TRD-R-218 Copying tracking from the delivering document
During validation of a non-return goods receipt or stock-moving purchase invoice from an internal supplier, the system must copy serial and batch bundles from the delivery note (receipt) or sales invoice (invoice) rows and their packed rows referenced by each row, preferring the direct row reference to the packed one. Nothing is done when no referenced row is found. A row with no accepted bundle and a populated source bundle gets a new one; an existing accepted bundle is resized to the converted accepted quantity. A row with a source bundle also gets rejected-material handling. ([E-CTL-TRADE-008](/kb/rules/e-ctl-trade-1/#e-ctl-trade-008), [E-CTL-TRADE-012](/kb/rules/e-ctl-trade-1/#e-ctl-trade-012))

Package direction: for a same-company transfer (supplier represents the company) with no rejected stock quantity, the row keeps the package of the in-transit warehouse (an outward draft copy at the source warehouse); otherwise an inward draft copy is made at the accepted warehouse excluding rejected serials, and none for a zero stock quantity. Rejection counts only on a stock receipt whose rejected stock quantity does not round to zero. ([E-CTL-TRADE-010](/kb/rules/e-ctl-trade-1/#e-ctl-trade-010))

Batch quantity already taken out of transit by other receipts must be excluded: for rows with a source warehouse and delivery reference, sum the signed batch quantities (no serial) of other vouchers of this type for the same item, warehouse and delivery line; a negative net total counts as consumed. The receiving row's original purchase reference is used when present. ([E-CTL-TRADE-011](/kb/rules/e-ctl-trade-1/#e-ctl-trade-011))

### TRD-R-219 Rejected part of an internal receipt
Except on returns: a zero converted rejected quantity removes the rejection bundle. An existing selected rejection bundle is resized and kept if its warehouse matches. Otherwise, with a rejected warehouse, an inward draft copy is made from that bundle or the delivery, taking the rejected quantity from the end, excluding accepted serials (and, for a fresh selection, earlier batch consumption), marked as rejected; the old owned bundle is removed and the link replaced, left empty without a rejected warehouse. ([E-CTL-TRADE-013](/kb/rules/e-ctl-trade-1/#e-ctl-trade-013))

Serial exclusions between the two parts: accepted serials are read only from the accepted bundle; rejected serials only when rejected quantity is non-zero, from the rejection bundle or else the typed list split on commas and line breaks, trimmed, blanks discarded. ([E-CTL-TRADE-016](/kb/rules/e-ctl-trade-1/#e-ctl-trade-016))

### TRD-R-220 Keeping draft bundles in step
When the converted quantity of a saved row changes, a new quantity of zero must remove the row's bundle, whatever its entries; otherwise a bundle owned by the row with exactly one batch-only entry must take the new quantity, and other bundles are left unchanged. ([E-CTL-TRADE-015](/kb/rules/e-ctl-trade-1/#e-ctl-trade-015))

After valuation, every row with a draft accepted bundle on a non-return internal receipt must match the required warehouse and direction (outward at the source warehouse when the transit bundle is kept, else inward at the accepted warehouse). A mismatched bundle is rebuilt from the delivery package where found, else from itself, excluding earlier consumption, and the old one is deleted. Missing, submitted or cancelled bundles are skipped. ([E-CTL-TRADE-017](/kb/rules/e-ctl-trade-1/#e-ctl-trade-017))

### TRD-R-221 Tracking at posting time
A non-return internal transfer (outside cancellation) requires a target package unless it has rejected stock; all other cases keep the row bundle. For such a transfer, landed-cost processing reuses a submitted active bundle for the row and warehouse, else copies the row bundle (none if the row has no bundle) to the accepted warehouse. ([E-CTL-TRADE-068](/kb/rules/e-ctl-trade-1/#e-ctl-trade-068))

When an internal receipt has a rejected bundle, the stock leaving the source must be tracked as accepted plus rejected: reuse a submitted source bundle for the voucher, row and source warehouse, else create an outward copy from the rejection alone or combined with the accepted one at the source quantity. ([E-CTL-TRADE-069](/kb/rules/e-ctl-trade-1/#e-ctl-trade-069))

When an internal transfer is returned, the tracking going back into the source warehouse reuses a submitted source bundle, else copies the accepted one inward, or with rejection combines both at source quantity (rejection alone when there is no accepted bundle). ([E-CTL-TRADE-070](/kb/rules/e-ctl-trade-1/#e-ctl-trade-070))

### TRD-R-222 Internal rows that reference packed components
A purchase row that references a packed component of the delivery must take the incoming rate of that packed row. ([E-CTL-TRADE-009](/kb/rules/e-ctl-trade-1/#e-ctl-trade-009))

## D. Stock movements posted by receipts and stock-moving purchase invoices

### TRD-R-223 Quantities to post
Accepted stock units = accepted quantity x conversion factor, rounded to stock quantity precision. On an unbundled return the system must consult earlier movements: on cancellation reuse the negative movement already posted for the row (zero if none); otherwise (ordinary rounded conversion when there is no remainder record) add the signed unrounded quantity to what remains of the original, take all remaining units when that rounds to zero or less, else limit the negative quantity to the units available, and keep the remainder at stock precision. ([E-CTL-TRADE-061](/kb/rules/e-ctl-trade-1/#e-ctl-trade-061))

The remaining posted balance of an original row is the sum of its active movements (selected warehouse on receipts, otherwise all original, linked and earlier matching delivery warehouses), signed, rounded, never below zero, less the share of earlier matching rows of the same document. It needs an original row reference and an active original posting. ([E-CTL-TRADE-062](/kb/rules/e-ctl-trade-1/#e-ctl-trade-062))

The quantity leaving the source warehouse is the accepted stock quantity, plus rejected units only on internal receipts with rejected stock, as round((accepted + rejected) x factor); an accepted bundle without a rejected bundle excludes the rejected units. ([E-CTL-TRADE-067](/kb/rules/e-ctl-trade-1/#e-ctl-trade-067))

### TRD-R-224 Capping to what is still in transit
An internal stock receipt whose rows have no serial or batch package, referencing a delivery row (or a receipt row on returns), must be capped: receipts to min(quantity, remaining transit), returns to max(quantity, negative remaining return capacity); a zero, absent or negative limit leaves the quantity unchanged. Cancellation and reposting reuse the previously posted movement (negated), falling back to the computed quantity. ([E-CTL-TRADE-063](/kb/rules/e-ctl-trade-1/#e-ctl-trade-063))

Returnable transit quantity = minus the sum, at the source warehouse, of the original receipt row's negative movements and the positive movements of its other returns, rounded. ([E-CTL-TRADE-064](/kb/rules/e-ctl-trade-1/#e-ctl-trade-064))

Remaining transit for a partial receipt = the quantity of the first inward transit movement of the delivery row plus the signed source-warehouse movements of earlier submitted receipts (and their returns), rounded once; when the rounded total of all linked receipts including this row does not exceed that movement, this is the cap (applied only when strictly positive), otherwise no cap. Without such a movement there is no cap. ([E-CTL-TRADE-065](/kb/rules/e-ctl-trade-1/#e-ctl-trade-065))

"Original movement" means the earliest created movement for the voucher row and warehouse in the required direction, so later reversals do not replace it. ([E-CTL-TRADE-066](/kb/rules/e-ctl-trade-1/#e-ctl-trade-066))

### TRD-R-225 Order of stock movements
For each stock row with a non-zero source quantity, an accepted warehouse is required unless accepted stock units are zero. The system must post:

1. Source issue (first, on ordinary submission or return cancellation, when a source warehouse exists): minus the source units at the row rate, recalculated and dependent on this row. ([E-CTL-TRADE-072](/kb/rules/e-ctl-trade-1/#e-ctl-trade-072))
2. Accepted movement: signed accepted units, inward on receipt and outward on cancellation. Normal receipts use the valuation rate and ask for recalculation when there is a source warehouse or a subcontract with a bill or finished good; returns use the return bundle and recalculation, with outgoing value zero when serial-wise valuation is off, else the return rate. ([E-CTL-TRADE-073](/kb/rules/e-ctl-trade-1/#e-ctl-trade-073))
3. Rejected movement, for every stock row with non-zero rejected quantity, independent of the accepted one: converted rejected units to the rejected warehouse at the rejected value (outgoing on returns, incoming otherwise). A returned rejection is not limited to what the original posted and asks for no rate recalculation. ([E-CTL-TRADE-075](/kb/rules/e-ctl-trade-1/#e-ctl-trade-075))
4. Deferred source entry (ordinary cancellation or return submission, when a source exists), after the rejected movement; internal returns carry the return cost as incoming rate. ([E-CTL-TRADE-074](/kb/rules/e-ctl-trade-1/#e-ctl-trade-074))
5. Old-flow supplier warehouse consumption after all rows. ([E-CTL-TRADE-075](/kb/rules/e-ctl-trade-1/#e-ctl-trade-075))

The batch is submitted without forcing negative stock; batches and reservations are then updated and validated. ([E-CTL-TRADE-075](/kb/rules/e-ctl-trade-1/#e-ctl-trade-075))

Entries carry fiscal year, posting time, voucher, row, stock unit, company, project, dimensions and the cancellation flag; after non-zero movements the system reposts items with reserved stock, updates bins and checks future dimension balances. ([E-CTL-TRADE-076](/kb/rules/e-ctl-trade-1/#e-ctl-trade-076))

Architecture-neutral requirement: the order above must be preserved, and all movements of a voucher applied atomically. ([E-CTL-TRADE-072](/kb/rules/e-ctl-trade-1/#e-ctl-trade-072), [E-CTL-TRADE-074](/kb/rules/e-ctl-trade-1/#e-ctl-trade-074), [E-CTL-TRADE-076](/kb/rules/e-ctl-trade-1/#e-ctl-trade-076))

### TRD-R-226 Cancellation and dated-cost refusals on movements
The system must refuse a movement dated earlier than the latest effective Standard Cost revaluation (or its linked revaluation timestamp); at equal time, cancellation is refused only when the active original for this voucher row was created before that revaluation. ([E-CTL-TRADE-072](/kb/rules/e-ctl-trade-1/#e-ctl-trade-072), [E-CTL-TRADE-073](/kb/rules/e-ctl-trade-1/#e-ctl-trade-073), [E-CTL-TRADE-074](/kb/rules/e-ctl-trade-1/#e-ctl-trade-074), [E-CTL-TRADE-076](/kb/rules/e-ctl-trade-1/#e-ctl-trade-076))

On cancellation: a matching valuation repost in progress blocks; a queued one is skipped and cancelled; active entries are marked cancelled and negated movements are posted, recovering a missing outgoing rate (negative result) or incoming rate (positive result) from the newest entry for the voucher, row and item (zero when unavailable). Zero movements are skipped. ([E-CTL-TRADE-072](/kb/rules/e-ctl-trade-1/#e-ctl-trade-072), [E-CTL-TRADE-073](/kb/rules/e-ctl-trade-1/#e-ctl-trade-073), [E-CTL-TRADE-074](/kb/rules/e-ctl-trade-1/#e-ctl-trade-074), [E-CTL-TRADE-076](/kb/rules/e-ctl-trade-1/#e-ctl-trade-076))

### TRD-R-227 Capacity listing
For putaway capacity, every item row must report accepted quantity at the accepted warehouse, non-zero rejected stock units at the rejected warehouse and a negative movement at a source warehouse (without the transit cap). The check runs only when an enabled putaway rule exists; it nets by item and warehouse and refuses a net incoming quantity above free capacity. ([E-CTL-TRADE-071](/kb/rules/e-ctl-trade-1/#e-ctl-trade-071))

## E. Fixed assets on purchase

### TRD-R-228 Automatic asset creation
On submitting a stock-moving receipt or invoice (not a return) with fixed asset rows, items flagged for automatic creation with an asset naming series must get assets: one record for the whole row quantity for grouped assets, else one per unit of the purchase-unit quantity, fraction truncated and no stock-unit conversion (nothing for a non-positive count). A missing naming series on an automatic item is refused, naming the row. Items without automatic creation are flagged for manual creation. ([E-CTL-TRADE-082](/kb/rules/e-ctl-trade-1/#e-ctl-trade-082))

Each asset needs an asset location (refused otherwise). It is a Draft with depreciation off; purchase amount and net purchase amount = valuation rate x (conversion factor, or 1) x asset quantity; it carries item name, category, series, supplier, company, location, posting date and links to the document and row. ([E-CTL-TRADE-084](/kb/rules/e-ctl-trade-1/#e-ctl-trade-084))

Accounting dimensions absent on the asset are filled from the row, then the document, then the company; the asset is inserted without the ordinary save validation. ([E-CTL-TRADE-085](/kb/rules/e-ctl-trade-1/#e-ctl-trade-085))

The user is told what was created: counts above 5 as a number, otherwise with links. ([E-CTL-TRADE-083](/kb/rules/e-ctl-trade-1/#e-ctl-trade-083))

### TRD-R-229 Assets when a purchase is cancelled or returned
Cancelling a goods receipt or stock-moving invoice must delete the one asset movement that references it; a submitted movement cannot be deleted and blocks the cancellation. ([E-CTL-TRADE-086](/kb/rules/e-ctl-trade-1/#e-ctl-trade-086))

For each fixed asset item, assets linked to the purchase must be handled: when deletion is requested and the item creates assets automatically, their movements and the assets are deleted, and a submitted asset or movement blocks the cancellation. ([E-CTL-TRADE-087](/kb/rules/e-ctl-trade-1/#e-ctl-trade-087))

Otherwise, on cancellation (and only then), cancelled assets are skipped, drafts lose the document link and supplier, and requested deletion of a submitted asset blocks until it is cancelled. ([E-CTL-TRADE-088](/kb/rules/e-ctl-trade-1/#e-ctl-trade-088))

A purchase return against an original that has submitted assets must be refused until those assets are cancelled. For a receipt or stock-moving invoice where every fixed asset row references its original row, only assets with no row link are tested here; otherwise all submitted assets of the purchase. ([E-CTL-TRADE-028](/kb/rules/e-ctl-trade-1/#e-ctl-trade-028))

After that, per original row: retained quantity = original quantity - earlier submitted returns - current returns (absolute values). Linked assets (not cancelled) in excess of the retained quantity must be refused, naming item and counts; equality passes. Invoices that move no stock are skipped. ([E-CTL-TRADE-029](/kb/rules/e-ctl-trade-1/#e-ctl-trade-029))

## F. Progress quantities between purchase documents

### TRD-R-230 Source quantity and rounding for purchase progress
Ordered progress on material request and supplier quotation rows (and on sales order packed rows) must sum stock quantity when editing purchase stock quantities is off; when on, it must sum quantity x conversion factor and round to the target precision. For the sales order item update, the selling stock-quantity editing setting decides the rounding. A subcontracted order uses the source figure for rows without a finished good and the finished good quantity otherwise. ([E-CTL-TRADE-091](/kb/rules/e-ctl-trade-1/#e-ctl-trade-091))

Received progress on a material request must combine submitted receipts and stock-moving invoices for the request row before rounding once; the source row rounds when stock quantity editing is on or its stock unit is whole-number. A receipt return updating its original receipt row uses minus (received quantity x factor), also rounding for stock or asset items. ([E-CTL-TRADE-092](/kb/rules/e-ctl-trade-1/#e-ctl-trade-092))

## G. Returned quantities and tracking on returns

### TRD-R-231 Returned quantity of one original row
The returned totals of an original row must be the sums, over submitted returns against that original and row for the same party, of absolute transaction quantity, its own conversion, and stock quantity (no stock quantity on subcontracting receipts); supplier-side documents add rejected quantity, its conversion and (receipts) received stock quantity. ([E-CTL-TRADE-119](/kb/rules/e-ctl-trade-1/#e-ctl-trade-119))

When the point-of-sale invoice builds its credit note rows, the system must link the matching non-return sales invoice row, found by the original point-of-sale invoice and row; no match gives no link. ([E-CTL-TRADE-160](/kb/rules/e-ctl-trade-2/#e-ctl-trade-160))

### TRD-R-232 Serials and batches already returned
Previously returned serial numbers must be collected from submitted returns against the original row (typed lists only when there is no bundle, plus all serials in the collected bundles, duplicates kept); installation records remove them from the valid serials of a delivery row. ([E-CTL-TRADE-145](/kb/rules/e-ctl-trade-2/#e-ctl-trade-145))

Availability for a return is computed from submitted bundles of the original rows (and of packed rows and earlier returns that reference them): entries are keyed by original row, delivery and sales invoice signs reversed, quantity totalled per key and per serial, else batch, keeping the last incoming rate read. ([E-CTL-TRADE-148](/kb/rules/e-ctl-trade-2/#e-ctl-trade-148), [E-CTL-TRADE-149](/kb/rules/e-ctl-trade-2/#e-ctl-trade-149), [E-CTL-TRADE-150](/kb/rules/e-ctl-trade-2/#e-ctl-trade-150))

The key for an entry of a return bundle is the return row's link to the original row; packed rows are resolved through their packed reference and paired with the item code. ([E-CTL-TRADE-148](/kb/rules/e-ctl-trade-2/#e-ctl-trade-148))

For a rejected-warehouse return of receipts the accepted bundle of flagged return rows is used, otherwise the rejection bundle; rejected mode with no original rejected bundle returns nothing. ([E-CTL-TRADE-151](/kb/rules/e-ctl-trade-2/#e-ctl-trade-151))

When a return requires tracking and no serial or batch at all is found, the system must say that no selection is available. Individual balances are not checked by that test. ([E-CTL-TRADE-147](/kb/rules/e-ctl-trade-2/#e-ctl-trade-147))

### TRD-R-233 Draft bundle for a return row
The system must build a draft bundle for a return row at the row warehouse for its stock quantity (or quantity; rejected quantity x factor rounded), inward for sales, point-of-sale and delivery returns and outward otherwise; an internal customer forces outward at the target warehouse. A row with no selected quantity is refused. After saving, a non-zero outward bundle that covers less than the demand (both magnitudes rounded) is refused for lack of stock. ([E-CTL-TRADE-155](/kb/rules/e-ctl-trade-2/#e-ctl-trade-155))

## H. Sales costing, profit and order quantities

### TRD-R-234 Which sales documents get an incoming cost
On every save and submit, after missing values are set, the system must determine an incoming cost for stock rows (item rows and packed rows) of delivery notes, of sales invoices that move stock or are internal transfers, and of standalone point-of-sale returns (which therefore also need stock movement). Other items keep their rates. Only a sales invoice or delivery note of an internal customer that represents the billing company counts as internal here. ([E-CTL-TRADE-193](/kb/rules/e-ctl-trade-2/#e-ctl-trade-193))

### TRD-R-235 Invalidating a stale cost
In the current-valuation path (TRD-R-236), after the zero-cost exceptions, the system must compare with the previously saved version and reset a row's incoming cost to zero when item, warehouse, quantity, typed serial or batch, bundle serial list or bundle batch quantities changed; unchanged or unmatched rows are left alone. Quantity for comparison is the component quantity for a current packed row, else the first non-zero of stock, actual and row quantity; for the previously saved row that fallback order always applies. ([E-CTL-TRADE-195](/kb/rules/e-ctl-trade-2/#e-ctl-trade-195))

### TRD-R-236 Looking up current valuation
When there is no original transaction, or for untracked moving-average returns, the system must ask current stock valuation for the cost when the cost is missing, the document is new or submitted and not standalone, it is an internal transfer, or it is a linked moving-average return. Item, warehouse, posting (or transaction) date and time, tracking, company and voucher row are passed; the units passed are the selected quantity on returns and its negative otherwise, so both normally pass a negative quantity. A standalone request demands a rate and disables fallbacks; others may fall back. ([E-CTL-TRADE-196](/kb/rules/e-ctl-trade-2/#e-ctl-trade-196))

### TRD-R-237 Gross profit on orders and quotations
Sales orders and quotations only must hold per row: gross profit = round((rate / conversion factor (or 1) - valuation rate) x stock quantity, amount precision). Recalculate after item changes on a submitted non-subcontracted order and when a row is selected. Other documents keep prior values. ([E-CTL-TRADE-205](/kb/rules/e-ctl-trade-2/#e-ctl-trade-205))

### TRD-R-238 Delivery warehouse checks
The system must refuse, on item and packed rows, a target warehouse equal to the delivery warehouse, and warn once (without blocking) when a target is set for a customer outside internal supply. ([E-CTL-TRADE-209](/kb/rules/e-ctl-trade-2/#e-ctl-trade-209))

Outside returns, a company with a sample retention warehouse must refuse any item or packed row selling from it, naming row, item and warehouse. ([E-CTL-TRADE-211](/kb/rules/e-ctl-trade-2/#e-ctl-trade-211))

### TRD-R-239 Delivery against produced serial numbers
With stock reservation enabled, on a non-return delivery (or stock-moving sales invoice) row whose order row requires delivery of produced serials: submission must refuse when no serial is reserved for the order row, and refuse any delivered serial (from the bundle, or the typed list only when there is no bundle) that is not reserved for that row. Reserved serials are the distinct serials of submitted serial-and-batch reservations of the order row, with no filter on balance, warehouse or status. ([E-CTL-TRADE-212](/kb/rules/e-ctl-trade-2/#e-ctl-trade-212), [E-CTL-TRADE-213](/kb/rules/e-ctl-trade-2/#e-ctl-trade-213))

### TRD-R-240 Reservation rows and picked items
When delivery updates reservations, returns never update them; packed parent rows are excluded and component rows inherit the parent's order, using the order's packed row as the order detail. ([E-CTL-TRADE-214](/kb/rules/e-ctl-trade-2/#e-ctl-trade-214))

A delivery row from a pick list must deliver the picked item: a different populated picked item is refused, naming the pick list and both items. ([E-CTL-TRADE-220](/kb/rules/e-ctl-trade-2/#e-ctl-trade-220))

Delivery submission and cancellation (and stock-moving invoices) must refresh the status of each distinct pick list referenced. ([E-CTL-TRADE-222](/kb/rules/e-ctl-trade-2/#e-ctl-trade-222))

Pick entries already delivered must be removed from a pick before it is used again: delivered serials are removed; delivered batch quantities of non-serial entries are pooled and consumed across entries in order (new quantity = round(absolute quantity - min(remaining delivered, absolute quantity))), rows reaching zero are dropped. Delivered means submitted delivery, sales invoice and stock entry rows linked to the pick row and their submitted outward bundles, with no filter on returns or stock flags. ([E-CTL-TRADE-223](/kb/rules/e-ctl-trade-2/#e-ctl-trade-223))

### TRD-R-241 Learning the income account
When a coded sales or installation row uses an income account different from the company default, the system must record it as the item's default for the company if none exists (existing values win), processing rows in item code order. ([E-CTL-TRADE-224](/kb/rules/e-ctl-trade-2/#e-ctl-trade-224))

### TRD-R-242 Automatic outward serial and batch bundle
When the stock setting for automatic outward bundles is on, the item tracks serials or batches, the row does not use typed serial or batch fields, and the parent is not a return with packed rows, the system must prepare a draft bundle for the row: outward for a positive quantity on a draft or submitted parent, inward otherwise, stamped with posting date and time, earlier picks excluded. ([E-CTL-TRADE-225](/kb/rules/e-ctl-trade-2/#e-ctl-trade-225))

The bundle is linked to the row at once; the row incoming rate is set to the bundle average rate (rounded), except for serialised items with serial-wise valuation off; used serials and signed batch quantities are recorded so later rows do not take them again. ([E-CTL-TRADE-226](/kb/rules/e-ctl-trade-2/#e-ctl-trade-226))

### TRD-R-243 Restoring reservations on cancellation
On cancelling a delivery the system must, for each row (stock or row quantity): first release tracked units (serials, batches) that no other delivery holds; then release quantity reservations in order, the lesser of delivered units and remaining demand; then apply any remainder to matching tracked entries without protecting other holdings. ([E-CTL-TRADE-228](/kb/rules/e-ctl-trade-2/#e-ctl-trade-228))

Releasing tracked units: serials held by other deliveries are protected once each, and batch quantities they hold are protected as the lesser of held and delivered (snapped as below), free quantity being the delivered quantity minus the protected units; a free serial is released when at least one unit remains; a batch releases the minimum of free, matching and remaining quantity, snapping to the full balance when short by less than one quantity precision unit (9-place comparison). Reservation and entry delivered quantities are reduced by the snapped amount; demand and batch totals by the raw amount. ([E-CTL-TRADE-229](/kb/rules/e-ctl-trade-2/#e-ctl-trade-229))

The delivered tracking of a row is read from its bundle (serials, and absolute quantities per batch), else from typed serials and typed batch with the stock or row quantity. The same reading serves stock entries, subcontracting receipts and ledger cancellation. ([E-CTL-TRADE-230](/kb/rules/e-ctl-trade-2/#e-ctl-trade-230))

## I. Sales stock posting

### TRD-R-244 Expanded movements and order of posting
The system must expand delivery rows into stock movements: minus the quantity at the row warehouse and, when a target warehouse exists, plus the same at the target (returns reverse both signs); the putaway check nets these by item and warehouse. ([E-CTL-TRADE-199](/kb/rules/e-ctl-trade-2/#e-ctl-trade-199))

On posting, reservations are refreshed and missing packed bundles prepared; only stock items with non-zero expanded units post; a zero conversion factor is repaired from the item unit or 1. Order per row: source first on ordinary submission or return cancellation; target whenever present; source last on ordinary cancellation or return submission. Negative stock is allowed only when forwarded (default off) or permitted by stock setting or item; with item-level permission only, outflows that draw reserved stock are still checked. Each entry of a stock item is saved, revalued and its bin updated, then batch quantities and reserved batches are validated. A ledger rebuild runs the sequence twice (cancel, then submit) with negative stock allowed. ([E-CTL-TRADE-200](/kb/rules/e-ctl-trade-2/#e-ctl-trade-200))

The dated-cost and repost refusals, and cancellation handling, are those of the receipt movements (section D). ([E-CTL-TRADE-200](/kb/rules/e-ctl-trade-2/#e-ctl-trade-200))

### TRD-R-245 Source and target movement values
Source movement: quantity = minus the units, capped by the shared return rules for unbundled returns without target that are not packed rows (else rounded at ledger precision), valued at incoming cost; returns ask for recalculation; ordinary transfers with a target mark the row dependent. Outside internal transfers the row's tracking is kept. On internal transfers, submission starts with the row bundle (a submitted return copies it inward at source); when there is no bundle to start with, including on cancellation, tracking is recovered from the ledger. ([E-CTL-TRADE-201](/kb/rules/e-ctl-trade-2/#e-ctl-trade-201))

Target movement: units = quantity rounded at ledger precision. On ordinary submission it takes the incoming value with recalculation and an inward copy of any bundle; on returns it sets the outgoing value to incoming cost and depends on the source. Cancellation negates without these overrides. ([E-CTL-TRADE-202](/kb/rules/e-ctl-trade-2/#e-ctl-trade-202))

## J. Lead, opportunity and other statuses

### TRD-R-246 Lead and opportunity progress
A lead's status is, in this order: Converted (a customer links to it); Quotation (a submitted non-lost quotation for it); Opportunity (a non-lost opportunity); Lost Quotation (a submitted lost quotation); otherwise Opportunity, Quotation and Lost Quotation reset to Open and other values stay. No party type or opportunity submission filter applies. ([E-CTL-TRADE-235](/kb/rules/e-ctl-trade-2/#e-ctl-trade-235))

An opportunity that is Closed stays Closed; else Converted (a submitted quotation linked by header or row is Ordered or Partially Ordered); else Quotation (a linked submitted quotation not Lost, Cancelled or Expired); else Lost (submitted header-linked lost quotation, or already Lost); a stale Quotation resets to Open; else unchanged. ([E-CTL-TRADE-236](/kb/rules/e-ctl-trade-2/#e-ctl-trade-236))

### TRD-R-247 Statuses of other documents
| Document | Status rule |
|---|---|
| Point-of-sale opening | Cancelled; else, when submitted, Closed if a closing entry exists, else Open; else Draft ([E-CTL-TRADE-244](/kb/rules/e-ctl-trade-3/#e-ctl-trade-244)) |
| Point-of-sale closing | Cancelled wins; Failed and Queued are kept; else Submitted when submitted, else Draft ([E-CTL-TRADE-245](/kb/rules/e-ctl-trade-3/#e-ctl-trade-245)) |
| Deletion record | Completed when submitted, else Draft (also when cancelled) ([E-CTL-TRADE-246](/kb/rules/e-ctl-trade-3/#e-ctl-trade-246)) |
| Pick list | Cancelled wins. Delivery purpose: Completed when fully delivered, Partly Delivered when partly. Other purposes with picked and transferred totals: Completed when every location transferred at least its picked quantity, else Partially Transferred. Otherwise Open when submitted, else Draft ([E-CTL-TRADE-247](/kb/rules/e-ctl-trade-3/#e-ctl-trade-247)) |

## K. Entry-time behaviour on buying and selling documents

### TRD-R-248 How to read this section
These rules run while a user edits a document and change values that are then stored. The source applies them in the form, so a document created through another path may not get them. Design decision: the new system should apply the calculations and refusals of this section on the server for every entry path, because stored values must not depend on the client. ([E-CTL-TRADE-300](/kb/rules/e-ctl-trade-3/#e-ctl-trade-300), [E-CTL-TRADE-273](/kb/rules/e-ctl-trade-3/#e-ctl-trade-273))

### TRD-R-249 Manual rate
When a rate is typed, round rate, list rate, margin and both discount inputs. With a list price and no blanket agreement rate:

1. Adjusted price = list price plus fixed margin, or x (1 + margin percentage / 100), rounded at rate precision; a percentage discount becomes a rounded amount.
2. If the typed rate differs from adjusted price less discount: a rate above list becomes an Amount margin (typed rate stored as adjusted price) and discounts are cleared; otherwise margin and percentage are cleared, the adjusted price is the list price and discount = round(list - rate).
3. Equality keeps the existing adjustments.

Without a comparison, clear margin, adjusted price and discounts. Then update company-currency margin price (rate with margin rounded, converted, rounded again), gross profit, totals and price per stock unit. ([E-CTL-TRADE-300](/kb/rules/e-ctl-trade-3/#e-ctl-trade-300))

### TRD-R-250 Discount inputs
A price list change reapplies prices. Editing a discount percentage clears the amount and editing an amount clears the percentage; the list rate is then re-evaluated. On selling documents the header discount field is not handled by the row rule, and a coupon change zeroes the document discount amount and additional percentage without itself re-running pricing rules. ([E-CTL-TRADE-272](/kb/rules/e-ctl-trade-3/#e-ctl-trade-272), [E-CTL-TRADE-289](/kb/rules/e-ctl-trade-3/#e-ctl-trade-289))

An additional discount percentage needs a discount basis (refused otherwise): for a non-zero percentage first clear mapped item discount allocations and any existing amount and recompute; then, for any percentage including zero, set discount amount = round(selected total x percentage / 100). ([E-CTL-TRADE-303](/kb/rules/e-ctl-trade-3/#e-ctl-trade-303))

Changing a tax rate rebuilds item tax rates; editing tax amount or row reference recalculates; changing the discount basis clears mapped allocations unless the new basis is net total, then reapplies the percentage or recalculates; editing the discount amount zeroes allocations and, unless the percentage handler is active, clears the percentage. ([E-CTL-TRADE-302](/kb/rules/e-ctl-trade-3/#e-ctl-trade-302))

### TRD-R-251 Item tax by price
When a rate edit leaves a row with an item and a non-zero rate, the system must request the item tax template for company, base net rate, tax category, current template and posting, bill and transaction dates, and set what is returned, even when empty. ([E-CTL-TRADE-301](/kb/rules/e-ctl-trade-3/#e-ctl-trade-301))

### TRD-R-252 Received, accepted and rejected entry
On receipts and stock-moving purchase invoices, editing accepted quantity, and on any document editing rejected quantity, must round both inputs and set received quantity = round(accepted + rejected) and received stock quantity = round(factor) x round(received), each by the configured rounding. On a non-return a negative input draws a warning naming the item and field and the recalculation stops (later quantity handling still runs). ([E-CTL-TRADE-273](/kb/rules/e-ctl-trade-3/#e-ctl-trade-273))

### TRD-R-253 Choosing serial and batch packages
Choosing a package for a tracked row must mark it accepted or rejected, set its direction (purchase accepted: inward for a positive quantity, else outward; rejected: outward on returns, else inward; sales: outward for positive, else inward), disable typed tracking fields and set the row quantity from the package total: absolute total, negated on returns, divided by the conversion factor (1 when empty, then rounded at factor precision). The accepted and sales pickers may set the warehouse (purchase) or copy the average rate as incoming rate (sales); the rejected picker may set the rejected warehouse. ([E-CTL-TRADE-277](/kb/rules/e-ctl-trade-3/#e-ctl-trade-277), [E-CTL-TRADE-278](/kb/rules/e-ctl-trade-3/#e-ctl-trade-278), [E-CTL-TRADE-294](/kb/rules/e-ctl-trade-3/#e-ctl-trade-294))

### TRD-R-254 Linking pending material requests
On request, the system must match form rows, in order, to pending purchase request lines of the same item, in returned order, only for rows with no request line and positive remainders on both sides. Assigned units = min(row remainder, request remainder); stock units = assigned x factor. A row takes one request line; any remainder is appended as a copy without request links that may take a later line. No pending lines stops with a message; unmatched rows are unchanged. ([E-CTL-TRADE-279](/kb/rules/e-ctl-trade-3/#e-ctl-trade-279))

### TRD-R-255 Default bill and product bundle import
An item row whose bill of materials field is an empty string must take the active, default, submitted bill of the item, else of its template; an empty (null) field is not filled. ([E-CTL-TRADE-280](/kb/rules/e-ctl-trade-3/#e-ctl-trade-280))

Importing a product bundle into a draft needs an enabled bundle and a quantity (default 1); components are priced with the document's party, currency, price list, date and pricing-rule choice; a successful reply removes a blank first row and appends the components; a failure changes nothing. ([E-CTL-TRADE-281](/kb/rules/e-ctl-trade-3/#e-ctl-trade-281))

### TRD-R-256 Manufacturer part number check
Selecting a manufacturer fills the part number when the item records one. A typed part number must exist for that item and manufacturer, else the edit is refused; blank is accepted. The lookup needs item permission. ([E-CTL-TRADE-276](/kb/rules/e-ctl-trade-3/#e-ctl-trade-276))

### TRD-R-257 Supplier, customer and company changes
Selecting a supplier loads party details and then applies the price list; a company change requests the billing address (and shipping address unless a row is supplier-delivered) and the company letterhead. The address keeps an existing enabled company address, else takes an enabled company address with the billing (or shipping) primary flag, else any enabled company address; it is empty only when the company has none. Access to the company is required. ([E-CTL-TRADE-270](/kb/rules/e-ctl-trade-3/#e-ctl-trade-270))

On selling documents a company change sets the company address the same way (primary flag) and, when applicable, the company contact from the default sales contact (not during first load). ([E-CTL-TRADE-286](/kb/rules/e-ctl-trade-3/#e-ctl-trade-286))

Selecting a customer loads party details and reapplies the price list; changing the billing or shipping address reassesses taxes from those two addresses. ([E-CTL-TRADE-287](/kb/rules/e-ctl-trade-3/#e-ctl-trade-287))

Supplier changes and dispatch address changes on buying documents reassess taxes (dispatch address when supported, else supplier); shipping and billing address changes only refresh the displayed text; selecting a terms template loads its text. ([E-CTL-TRADE-271](/kb/rules/e-ctl-trade-3/#e-ctl-trade-271))

A new buying form defaults "disable rounded total" from the field default or else the system default. ([E-CTL-TRADE-266](/kb/rules/e-ctl-trade-3/#e-ctl-trade-266))

### TRD-R-258 Propagating warehouses, projects and cost centres
Buying: rows without a project take the header or edited project; a parent rejected warehouse fills the rows; changes to a tax row's category (valuation, total or both) or to its add/deduct choice recalculate totals; stock figures are fetched with item select permission and warehouse access. ([E-CTL-TRADE-274](/kb/rules/e-ctl-trade-3/#e-ctl-trade-274))

Selling: editing a warehouse on a standalone draft return clears the incoming rate; a changed warehouse refreshes stock figures and, for a non-packed row, sets the warehouse on its packed rows. ([E-CTL-TRADE-292](/kb/rules/e-ctl-trade-3/#e-ctl-trade-292))

Selling projects copy only to rows without one; a successfully returned project cost centre overwrites the cost centre of every row, including rows of other projects; project access is required. ([E-CTL-TRADE-296](/kb/rules/e-ctl-trade-3/#e-ctl-trade-296))

New rows inherit only missing warehouses from header defaults and take dimensions from the first row; on drafts, typed serial and batch entry is enabled by user default and disabling it clears serial, batch and rejected serial values. ([E-CTL-TRADE-299](/kb/rules/e-ctl-trade-3/#e-ctl-trade-299))

### TRD-R-259 Partner, commission and sales team entry
Changing the sales partner reapplies pricing rules and fills the partner's commission rate (zero when cleared) if the partner is still the same when the answer arrives; changing the price list reapplies it. Partner and sales person lookups need select access. ([E-CTL-TRADE-288](/kb/rules/e-ctl-trade-3/#e-ctl-trade-288))

Editing commission percentage (not on submitted documents) must clamp it to 0 to 100 with an error, else commission = round(eligible base net amount x percentage / 100); editing the total with a non-zero eligible amount sets percentage = rounded total x 100 / rounded basis. It is recalculated after every totals calculation on quotations, orders, delivery notes and invoices. ([E-CTL-TRADE-290](/kb/rules/e-ctl-trade-3/#e-ctl-trade-290))

Editing a team share (non-zero) sets allocation = round(eligible x share / 100) and incentive = round(allocation x rate / 100); choosing a person fills that person's rate (zero when cleared). ([E-CTL-TRADE-291](/kb/rules/e-ctl-trade-3/#e-ctl-trade-291))

### TRD-R-260 Withholding preview
Changing taxable amount or rate on a draft withholding line must set withheld amount = round(taxable x rate / 100), to whole units when the category rounds, else at field precision. ([E-CTL-TRADE-304](/kb/rules/e-ctl-trade-3/#e-ctl-trade-304))

### TRD-R-261 Repeating documents
Linking a document to a repeat rule must store the document as the rule's reference and needs write access to both the repeat rule and the document. ([E-CTL-TRADE-275](/kb/rules/e-ctl-trade-3/#e-ctl-trade-275), [E-CTL-TRADE-295](/kb/rules/e-ctl-trade-3/#e-ctl-trade-295))

### TRD-R-262 Rows eligible for quality inspection
Inspections are offered only for rows without one. Incoming: purchase invoices, purchase and subcontracting receipts; stock entry purposes Manufacture (finished rows only) and Material Receipt, Repack, Receive from Customer and Subcontracting Return rows with a target warehouse. Outgoing: Material Issue, Material Transfer, Material Transfer for Manufacture, Send to Subcontractor, Subcontracting Delivery and Disassemble rows with a source warehouse different from the target; other stock entry purposes do not qualify. Manufacture, Repack and Disassemble exclude secondary and by-product rows. Other documents default to outgoing. ([E-CTL-TRADE-298](/kb/rules/e-ctl-trade-3/#e-ctl-trade-298))

### TRD-R-263 New document defaults and return flag
Only a new document receives initial defaults: empty supported currency and price list currency take the user's currency, status becomes Draft and the subcontract flag 0; company effects run for a selected company outside amendments. Turning the return flag off clears the link to the original (the selling form only relabels warehouses and does not clear it). ([E-CTL-TRADE-307](/kb/rules/e-ctl-trade-3/#e-ctl-trade-307))

### TRD-R-264 Default taxes, terms and letterhead
For a new (local) record with no taxes that was not loaded by mapping, the default tax template and rows must be requested and applied, then totals recalculated; this is skipped for a linked return, when taxes have since been entered without a template, or when there is no template field. Any other new record with a company and items that is not point-of-sale only has its totals recalculated. ([E-CTL-TRADE-311](/kb/rules/e-ctl-trade-3/#e-ctl-trade-311))

On company change an empty terms template takes the company default (selling terms for quotation, order, delivery and sales invoice, else buying) and the company letterhead replaces any letterhead. ([E-CTL-TRADE-328](/kb/rules/e-ctl-trade-3/#e-ctl-trade-328))

Fetching a terms template replaces the terms. Fetching tax charges fills missing cost centres from the header; with a shipping rule and an existing tax table the rows are appended, otherwise the table is replaced and item tax rates rebuilt. ([E-CTL-TRADE-358](/kb/rules/e-ctl-trade-3/#e-ctl-trade-358))

### TRD-R-265 Barcode entry
A barcode typed on a row must set the resolved item code with quantity 1; a scan is handed to the barcode scanner service. The "has items" indicator looks at the first row only. ([E-CTL-TRADE-312](/kb/rules/e-ctl-trade-3/#e-ctl-trade-312))

### TRD-R-266 Selecting an item on a row
When an item code is set, weight, unit, factor, barcode and any mapped discount of the row are reset first. Company and, where the document has a customer field, the customer must be present (not required for purchase orders, purchase invoices or where the check is switched off); otherwise the edit is refused and the row removed. A valid row clears earlier pricing rules. ([E-CTL-TRADE-315](/kb/rules/e-ctl-trade-3/#e-ctl-trade-315))

The returned details are applied: typed tracking per user preference on drafts, tax rates, free items; for internal parties with valuation pricing enabled the valuation replaces list pricing; then conversion is refreshed without refetching prices, obsolete rule effects removed and cross-item rules propagated. ([E-CTL-TRADE-317](/kb/rules/e-ctl-trade-3/#e-ctl-trade-317))

### TRD-R-267 Price, margin and discount recalculation
On list rate or margin edits: base = list rate, or for an order or quotation with a blanket agreement rate, that rate x factor (or 1); margin = base x (1 + percentage / 100), or base plus the margin number for any other margin type, rounded at the margin-price precision; recompute a percentage discount on that price at discount precision; rate = margin price - discount, rounded. Rows without pricing support discount the list rate directly. Profit and totals are refreshed. Clearing the margin type zeroes the margin. ([E-CTL-TRADE-319](/kb/rules/e-ctl-trade-3/#e-ctl-trade-319))

A discount edit on a row without a list rate is zeroed. Changing the rounded-total switch recalculates totals. ([E-CTL-TRADE-334](/kb/rules/e-ctl-trade-3/#e-ctl-trade-334))

### TRD-R-268 Internal valuation price
For internal customers and suppliers with the accounts setting on, the row rate must be fetched from stock valuation for the posting or transaction date and time (source warehouse on purchase invoices and receipts, else the row warehouse), negative quantity only for a non-return internal customer, and rate = stock rate x conversion factor. Only the newest reply per row applies, and for internal customers not if the quantity changed. ([E-CTL-TRADE-320](/kb/rules/e-ctl-trade-3/#e-ctl-trade-320))

### TRD-R-269 Quantities, units and weight
Except on purchase receipt supplied-material rows, outside returns and when the row has a conversion factor (defaulted to 1 for no unit or the stock unit), typed serial numbers set the stock quantity to the number of non-empty lines (commas as line breaks, no trimming or de-duplication) and quantity = count / factor; a serial string also turns on typed tracking; with no item code an item lookup runs. ([E-CTL-TRADE-321](/kb/rules/e-ctl-trade-3/#e-ctl-trade-321))

Changing a unit requests the conversion factor: 1 for an absent item or the stock unit, else the item or template conversion, else the general conversion, 1 for an unresolved non-stock item; a missing conversion is an error and the factor becomes 0. A reply for a changed item or unit is ignored. A successful reply sets the factor, reapplies prices and requests internal valuation; the price per stock unit is refreshed at once from the current factor, without waiting for the reply. ([E-CTL-TRADE-339](/kb/rules/e-ctl-trade-3/#e-ctl-trade-339))

Stock quantity = round(rounded quantity x rounded factor); except on material requests, row weight = stock quantity x weight per unit, then net weight, then repricing. ([E-CTL-TRADE-340](/kb/rules/e-ctl-trade-3/#e-ctl-trade-340))

A quantity change on a mapped row only recalculates conversion and totals; otherwise it removes the previous rule, refreshes conversion, reapplies the price list, updates the stock-unit price, applies pricing rules and, for internal customers, fetches valuation. ([E-CTL-TRADE-342](/kb/rules/e-ctl-trade-3/#e-ctl-trade-342))

Editing stock quantity sets factor = round(stock quantity / quantity, factor precision) (1 when stock quantity is zero) without itself recomputing totals or the price per stock unit; where other edits refresh that price it is rate / factor, only for a non-zero rate. ([E-CTL-TRADE-343](/kb/rules/e-ctl-trade-3/#e-ctl-trade-343))

When a whole bundle quantity is rebuilt from stock units, keep the existing row quantity if converting it gives the requested stock quantity, else divide and round; negate on returns except stock entries. ([E-CTL-TRADE-376](/kb/rules/e-ctl-trade-4/#e-ctl-trade-376))

### TRD-R-270 Removing rows and shipping
Removing a row drops its mapped discount (clearing the header discount when none remains), then recalculates totals and net weight (sum of row weights) and reapplies the shipping rule. ([E-CTL-TRADE-345](/kb/rules/e-ctl-trade-3/#e-ctl-trade-345))

Selecting a shipping rule applies it and recalculates discounted totals; a failed application clears the rule; an empty rule does nothing. ([E-CTL-TRADE-335](/kb/rules/e-ctl-trade-3/#e-ctl-trade-335))

### TRD-R-271 Party currency and exchange rates
On company change (not mapped documents) the currency is the party's default currency, else the company currency; rates are 1 where the respective currency equals company currency. ([E-CTL-TRADE-327](/kb/rules/e-ctl-trade-3/#e-ctl-trade-327))

A currency change (or an unmapped load, inter-company reference or "transaction date rate" flag) on a foreign currency requests a quote at the transaction date before posting date; amounts are converted only on a real currency change and the rate is written only when different; company currency means rate 1. Contact selection loads contact details, and removal blanks them. ([E-CTL-TRADE-332](/kb/rules/e-ctl-trade-3/#e-ctl-trade-332))

Company currency forces parity; when list currency equals document currency the two rates are kept equal; a positive rate recalculates totals or reapplies the price list; rate editing is allowed only when stale rates are allowed. ([E-CTL-TRADE-333](/kb/rules/e-ctl-trade-3/#e-ctl-trade-333))

A change to a list currency other than company currency, outside a mapped-document load, requests a rate at the posting date (skipped when no posting date, so documents dated only by transaction date are not refreshed); in all other cases the list rate is set to 1 for company currency, or copied to the document rate when the currencies match and the list rate is populated and neither 1 nor equal to it; outside an active price request the price list is then reapplied keeping that conversion. ([E-CTL-TRADE-338](/kb/rules/e-ctl-trade-3/#e-ctl-trade-338))

A quote is requested "for selling" on quotation, sales order, delivery, sales and point-of-sale invoice, "for buying" on supplier quotation, purchase order, receipt and purchase invoice, and without direction otherwise. ([E-CTL-TRADE-337](/kb/rules/e-ctl-trade-3/#e-ctl-trade-337))

The list exchange rate is mandatory only when both price list and list currency are filled. ([E-CTL-TRADE-346](/kb/rules/e-ctl-trade-3/#e-ctl-trade-346))

When the document rate changes to a different non-zero rate, factor = old / new and the system must multiply amount margins, fixed item discounts, list rates (or rates), actual taxes and a non-percentage document discount, each rounded at its precision; percentages stay. ([E-CTL-TRADE-336](/kb/rules/e-ctl-trade-3/#e-ctl-trade-336))

### TRD-R-272 Dates and payment schedule
A date change remembers the shift (bill date, else posting date, else transaction date). A transaction date change refreshes rates and payment terms. A posting date change on a sales invoice with customer or purchase invoice with supplier requests a new due date, and only a returned date is set and refreshes rates and terms; other posting date changes refresh rates only. Pricing is re-applied when the exchange rate is unchanged. ([E-CTL-TRADE-329](/kb/rules/e-ctl-trade-3/#e-ctl-trade-329))

Editing a child discount date clears its discount rules and editing a child due date clears its day rules; a header due date is copied to a single schedule row, else (outside point of sale) clearing template and schedule needs confirmation. ([E-CTL-TRADE-330](/kb/rules/e-ctl-trade-3/#e-ctl-trade-330))

On date change the template is re-applied; without one, rows with a term are refreshed and manual due dates move by the same number of calendar days. ([E-CTL-TRADE-331](/kb/rules/e-ctl-trade-3/#e-ctl-trade-331))

A selected terms template (not a return, not a delivery note) rebuilds the schedule from posting or transaction date, bill date and rounded or grand totals; a party change that leaves no template clears the old schedule. ([E-CTL-TRADE-370](/kb/rules/e-ctl-trade-4/#e-ctl-trade-370))

Editing a term clears its derived day and discount fields and merges the fetched term details. ([E-CTL-TRADE-371](/kb/rules/e-ctl-trade-4/#e-ctl-trade-371))

When posting date is not manually set, differs from today and confirmation is enabled, the user must confirm resetting it to today; declining refuses the save. ([E-CTL-TRADE-323](/kb/rules/e-ctl-trade-3/#e-ctl-trade-323))

Advances may be loaded onto non-return documents. ([E-CTL-TRADE-365](/kb/rules/e-ctl-trade-4/#e-ctl-trade-365))

### TRD-R-273 Recurring fields
Recurrence may be enabled only on a saved document (else warned and reset). The recurrence id defaults to the document name; recipients are overwritten with owner and contact email; repeat day is the day of the posting date. ([E-CTL-TRADE-362](/kb/rules/e-ctl-trade-4/#e-ctl-trade-362))

For Monthly, Quarterly, Half-yearly or Yearly, the period end = start + 1, 3, 6 or 12 months - 1 day. ([E-CTL-TRADE-363](/kb/rules/e-ctl-trade-4/#e-ctl-trade-363))

### TRD-R-274 Service coverage dates
A service start date computes the end date: start (or transaction date) plus the item's number of months (the sales invoice month field there, the other one elsewhere), minus one day when positive. A stop date must lie from start to end inclusive; otherwise it is cleared and refused. ([E-CTL-TRADE-344](/kb/rules/e-ctl-trade-3/#e-ctl-trade-344))

### TRD-R-275 Defaults that follow header choices
For internal same-company documents that move stock, the company's in-transit warehouse is set as delivery target (sales) or source (purchase). ([E-CTL-TRADE-325](/kb/rules/e-ctl-trade-3/#e-ctl-trade-325))

A company change: on purchase orders, receipts and invoices without a shipping address and no supplier-delivered row, resolve the shipping address first (company required); sales and purchase invoices with a party fetch the receivable or payable account; then party currency, item tax mapping, default taxes, pricing, terms and letterhead run in sequence. Documents from inter-company or internal references skip the address request. None of the account or later steps run when the shipping address is missing and a row is supplier-delivered, or when the account request fails or returns nothing. ([E-CTL-TRADE-326](/kb/rules/e-ctl-trade-3/#e-ctl-trade-326))

A header default warehouse overwrites that warehouse on every row: the reservation default on supplied-material rows, the ordinary and target defaults on item and packed rows, and the source default on item rows; clearing the default leaves rows. ([E-CTL-TRADE-373](/kb/rules/e-ctl-trade-4/#e-ctl-trade-373))

A dimension value is copied to item rows whose field is empty. ([E-CTL-TRADE-375](/kb/rules/e-ctl-trade-4/#e-ctl-trade-375))

A selected batch sets list and actual rate to the batch price when a non-zero price exists, else prices are unchanged. ([E-CTL-TRADE-348](/kb/rules/e-ctl-trade-3/#e-ctl-trade-348))

### TRD-R-276 Pricing rules and promotions on the form
Setting "ignore pricing rules" removes free rows and every rule effect, recalculates and reapplies a configured discount; clearing it reapplies rules. ([E-CTL-TRADE-349](/kb/rules/e-ctl-trade-3/#e-ctl-trade-349)) Removing one rule from a row removes its effects (original rules used to find free items) and recalculates. ([E-CTL-TRADE-350](/kb/rules/e-ctl-trade-3/#e-ctl-trade-350))

Rules are applied to documents with coded items (never to requests for quotation; not while mapping), then gross profit and the percentage discount are refreshed. ([E-CTL-TRADE-351](/kb/rules/e-ctl-trade-3/#e-ctl-trade-351))

Price requests skip material requests and requests for quotation, clear the list exchange rate first unless told to keep it, need items or a price list and no request already running, and apply returned rows. ([E-CTL-TRADE-356](/kb/rules/e-ctl-trade-3/#e-ctl-trade-356))

Returned values: list rate and rate, then rule list, then the other fields, this pass running for a row only when the reply names no cross-item list or the list includes its item code; discount amount is not set when a percentage is given; list rate and percentage are rounded; rows that lose their rules get the price list reapplied or cleanup. ([E-CTL-TRADE-353](/kb/rules/e-ctl-trade-3/#e-ctl-trade-353))

Cross-item price promotions copy the truthy rule fields to the rows matching the rule's target list; other promotions copy only the rule names. ([E-CTL-TRADE-354](/kb/rules/e-ctl-trade-3/#e-ctl-trade-354))

Free items: append a row unless one with the same item and rules exists, which is updated; on point of sale the profile cost centre applies; accounts are then fetched. ([E-CTL-TRADE-355](/kb/rules/e-ctl-trade-3/#e-ctl-trade-355))

Obsolete promotions: a removal instruction deletes only free rows of that item whose rules are in the removed rule; otherwise cross-item matches have discounts, margin and rules cleared and list rates reapplied; otherwise the result merges into its row. ([E-CTL-TRADE-357](/kb/rules/e-ctl-trade-3/#e-ctl-trade-357))

### TRD-R-277 Item tax and tax category on the form
A tax category change (not during party updates) reassigns item tax templates by item, base net rate and current template for coded rows that already have an item tax template (not on linked returns), sets template and rates and adds missing tax accounts, then fetches the category's taxes. Item identifiers must be text; a template the user cannot access is refused. Template validity is judged on today, not on the document date. ([E-CTL-TRADE-359](/kb/rules/e-ctl-trade-3/#e-ctl-trade-359))

A change of tax rates refetches one rate map per distinct item template; only the latest reply applies, and totals are always recalculated. ([E-CTL-TRADE-360](/kb/rules/e-ctl-trade-3/#e-ctl-trade-360))

Choosing an item tax template loads its rate map and adds its tax rows; clearing it empties the map; both recalculate. ([E-CTL-TRADE-361](/kb/rules/e-ctl-trade-3/#e-ctl-trade-361))

### TRD-R-278 Profit preview in company currency
On orders and quotations the form previews gross profit = round((rate x exchange rate / factor - valuation rate) x stock quantity, profit precision), with a missing or zero exchange rate or unit factor counted as 1. This differs from the server figure of section H, which has no currency conversion. ([E-CTL-TRADE-364](/kb/rules/e-ctl-trade-4/#e-ctl-trade-364))

### TRD-R-279 Selecting a blanket agreement
Turning off "against blanket agreement" clears link and rate. A selected agreement on an order must be submitted, of the item and company, of the matching customer (selling) or supplier (purchasing), of the same currency (when one is supplied), valid on the date (when dated, bounds included), and have ordered quantity strictly below agreed quantity x (1 + side allowance / 100); else it is refused as incompatible. Its rate is set before the list rate is re-evaluated. ([E-CTL-TRADE-372](/kb/rules/e-ctl-trade-4/#e-ctl-trade-372))

### TRD-R-280 Payment requests and payments from a transaction
A payment request from a sales order or sales invoice is inward from the customer, otherwise outward to the supplier. ([E-CTL-TRADE-309](/kb/rules/e-ctl-trade-3/#e-ctl-trade-309)) When instalment selection is enabled and schedules exist, the user picks rows (all preselected, none editable; at least one required); schedules already covered by a live payment request (Draft, Requested, Initiated, Partially Paid, Payment Ordered, Paid) are excluded, and any payment entry that is not cancelled and references the document name suppresses the list; read permission on the document is required. ([E-CTL-TRADE-310](/kb/rules/e-ctl-trade-3/#e-ctl-trade-310))

A payment or journal entry made from an order or invoice with any discounted schedule row needs a reference date (not in journal-entry mode). ([E-CTL-TRADE-366](/kb/rules/e-ctl-trade-4/#e-ctl-trade-366))

### TRD-R-281 Creating inspections in bulk
Only rows that pass the inspection eligibility test and have no inspection are offered, with fixed item and quantity and required sample size; only checked rows are sent, with direction. With none eligible the user is told why. ([E-CTL-TRADE-367](/kb/rules/e-ctl-trade-4/#e-ctl-trade-367))

## L. Packages, putaway and bundle import

### TRD-R-282 Generic package selector
Direction: sales invoices and delivery notes outward on sale and inward on return; all other types inward, outward on return. The chosen location goes to the source warehouse for non-return material transfer (including for manufacture), send-to-subcontractor, issue and consumption-for-manufacture stock entries, to the target warehouse for other non-return stock entries, else to the row warehouse; the row quantity is rebuilt from the absolute package total (see quantity rules above). ([E-CTL-TRADE-377](/kb/rules/e-ctl-trade-4/#e-ctl-trade-377))

### TRD-R-283 Applying putaway rules
Applying putaway needs a company (refused otherwise) and rows; the returned allocation replaces all item rows and each new row runs quantity handling. A failure leaves the rows unchanged. ([E-CTL-TRADE-378](/kb/rules/e-ctl-trade-4/#e-ctl-trade-378))

### TRD-R-284 Component units on bundle import
Imported component quantity = bundle count x component quantity x component conversion factor, in component order, with missing unit factor 1, conversion rate 1 and the default currency for price lookup. ([E-CTL-TRADE-454](/kb/rules/e-ctl-trade-4/#e-ctl-trade-454))

## M. Returns: valuation, packages and mapping

### TRD-R-285 Reapplying original valuation charges on a return
On a linked receipt or stock-updating return where every row names its original row, each actual valuation charge must be matched to an unused original charge of the same account and description and set to minus round(returned base share / conversion rate, amount precision); unmatched charges stay. ([E-CTL-TRADE-390](/kb/rules/e-ctl-trade-4/#e-ctl-trade-390))

The returned share of an original charge is spread over the original rows (stock and assets only for charges wholly allocated to stock), and per row = allocation x returned units / carried units: with acceptance, returned accepted plus returned rejected (rejected only if billed) over valued stock units; with zero acceptance, returned rejected over rejected units. A rejected-warehouse return counts only its main quantity as rejection. Zero denominators are skipped. ([E-CTL-TRADE-391](/kb/rules/e-ctl-trade-4/#e-ctl-trade-391))

### TRD-R-286 Selecting rows that need return tracking
On a return, bundles must be prepared for ordinary rows first and then, on purchase invoice, receipt and subcontracting receipt, rejected quantities. A row contributes its original link when the item is tracked, quantity is non-zero, it is not a rejected-warehouse row, has no bundle and does not use typed fields. Packed rows add their parent links when the parent has no bundle, except legacy packed rows (typed values and no bundled original). A missing item is refused. ([E-CTL-TRADE-428](/kb/rules/e-ctl-trade-4/#e-ctl-trade-428))

### TRD-R-287 Persisting return picks
Ordinary pass: for each non-zero row outside rejected-warehouse mode, using the original row key (or parent and component for packed rows), take serials and batches from the shared availability pool so later rows do not reuse them, save the bundle and blank typed batch and serial; on sales invoices and delivery notes copy the bundle average as incoming rate. ([E-CTL-TRADE-429](/kb/rules/e-ctl-trade-4/#e-ctl-trade-429))

Rejected pass (receipts, purchase invoices, subcontracting receipts): flagged rejected-warehouse rows need a missing ordinary bundle and use stock quantity and main warehouse; others need a rejected warehouse, non-zero rejected stock quantity and no rejection bundle, and use rejection quantity and warehouse. An available record with zero total refuses the return, naming item and warehouse. ([E-CTL-TRADE-430](/kb/rules/e-ctl-trade-4/#e-ctl-trade-430))

### TRD-R-288 Values of a return bundle
Outward selections missing serials or batches are chosen by item, warehouse, absolute demand and the configured picking basis; inward ones keep supplied tracking, else create batches or serials. Entry rate: a dated standard cost wins, else the supplied per-serial or per-batch rate. One unit per serial or batch quantity rounded at entry precision, negative for outward. ([E-CTL-TRADE-431](/kb/rules/e-ctl-trade-4/#e-ctl-trade-431))

### TRD-R-289 Pairing packed rows of returns and deliveries
Packed delivery rows must be matched to the order's components by explicit packed-row link first, else the first remaining component with the same parent and code; unmatched rows are skipped. Returns resolve the link against the original delivery, ordinary deliveries against the order. ([E-CTL-TRADE-403](/kb/rules/e-ctl-trade-4/#e-ctl-trade-403))

For a bundle return, component rows of the original are grouped by the order packed row (or own name) and paired with each delivered location; each component ratio = packed quantity / source stock quantity, 0 when that is zero. ([E-CTL-TRADE-404](/kb/rules/e-ctl-trade-4/#e-ctl-trade-404))

### TRD-R-290 Return mapping order
Return creation must run the before-mapping step, require a submitted source, copy non-empty matching fields (except no-copy, table and system fields), fill blank links back to the source, apply explicit mappings and row index, fill linked defaults, map each qualifying child with its postprocessing, then postprocess the document, run the after-mapping step and mark it as mapped. ([E-CTL-TRADE-425](/kb/rules/e-ctl-trade-4/#e-ctl-trade-425))

## N. Stock cost lookup

### TRD-R-291 Choosing the rate provider
An incoming-rate lookup must: under Standard Cost, take the submitted item cost of the company effective on posting date (newest date then creation; with no record the lookup goes on to fallback pricing); otherwise prefer serial bundle, batch bundle, typed serials, typed batch. A serialised item without serial-wise valuation skips both serial and batch methods; batch valuation is suppressed under the pooling setting unless the batch has its own valuation. A tracked provider's rate is returned at once, even if zero. The valuation method is the item's, else the company's, else (no company) the stock setting or FIFO; with a company where neither has one, no method is chosen and the lookup goes straight to fallback unless a tracked provider applies. ([E-CTL-TRADE-398](/kb/rules/e-ctl-trade-4/#e-ctl-trade-398), [E-CTL-TRADE-400](/kb/rules/e-ctl-trade-4/#e-ctl-trade-400))

For untracked stock take the latest entry up to the posting time: moving average uses its valuation rate; FIFO and LIFO use the whole queue for non-negative requests, else consume from front (FIFO) or back (LIFO), pricing a shortage at the last rate; magnitudes under 0.0000001 are zero. Result = value / units (0 for zero units). ([E-CTL-TRADE-399](/kb/rules/e-ctl-trade-4/#e-ctl-trade-399))

### TRD-R-292 Fallback when no rate exists
When the lookup gives nothing: take the newest active non-negative rate of the item and warehouse up to the posting time, excluding the current voucher (zero accepted). With no entry and master prices allowed, take the first non-zero of item valuation rate, standard rate or a buying item price converted by its unit. Standalone sales returns forbid master prices and require a rate; other sales and standalone stock debit notes allow prices and do not refuse. A still unresolved rate is zero unless refusal is requested, zero valuation is not allowed and perpetual inventory is on, in which case it is refused. ([E-CTL-TRADE-400](/kb/rules/e-ctl-trade-4/#e-ctl-trade-400))

### TRD-R-293 Selecting an item through the service
Selecting a row's item on the server (the table named must be a child table, else refused) must reset weight, unit, factor, barcode and rules (and mapped discount, clearing the header discount when none remains) when a reset is requested, fetch item details, and, outside requests for quotation, apply rate and discounts, taxes, free items, internal pricing, conversion and totals; selling then computes profit. Missing or uncoded rows are skipped. ([E-CTL-TRADE-401](/kb/rules/e-ctl-trade-4/#e-ctl-trade-401))

### TRD-R-294 Unit conversion factor
Factor = 1 for no item or the stock unit; else the item (or template) conversion; else a positive direct conversion, then inverse, then via a common source, then a common target (inverse and common-unit results rounded at the conversion precision). In strict mode a stock item without a factor is refused; otherwise 1. ([E-CTL-TRADE-413](/kb/rules/e-ctl-trade-4/#e-ctl-trade-413))

### TRD-R-295 Exchange defaults on save
Using posting date else transaction date: a selected price list reloads its currency; list rate is 1 for company currency, else fetched only when currencies differ and the rate is missing or the list currency changed; a missing document currency copies the list currency and rate; company currency forces rate 1, else a missing rate is fetched; equal currencies copy the document rate to the list rate. ([E-CTL-TRADE-414](/kb/rules/e-ctl-trade-4/#e-ctl-trade-414))

### TRD-R-296 Numeric input, precision and rounding
Server conversion strips commas and turns invalid input into 0; rounding happens only when a precision is given, by the requested method, else the system setting, else legacy banker's rounding. Legacy: scale the signed value, round to 8 places, round to nearest integer with exact halves to even at zero precision and toward positive infinity otherwise. Modern banker's: scale the magnitude, round to 12 places, treat a distance from half strictly below epsilon (scaled magnitude x 2 to the power -52) as a tie when epsilon is below 0.5, ties to even. Commercial: add one binary spacing away from zero before rounding (for very large values, quantise the exact decimal value with half away from zero). An unknown method stops the operation. ([E-CTL-TRADE-407](/kb/rules/e-ctl-trade-4/#e-ctl-trade-407))

Precision per field: explicit precision, else for currency fields the currency precision or number format, else float precision or 3; no precision for other fields. ([E-CTL-TRADE-415](/kb/rules/e-ctl-trade-4/#e-ctl-trade-415))

The form parses grouped text and rounds by the same three method names, with two differences: its legacy method works on the magnitude (round to 8 places, even ties only at zero precision, else upward in magnitude) and its commercial method drops the added epsilon when it is 0.25 or more. ([E-CTL-TRADE-451](/kb/rules/e-ctl-trade-4/#e-ctl-trade-451), [E-CTL-TRADE-452](/kb/rules/e-ctl-trade-4/#e-ctl-trade-452))

Design decision: the new system must use one rounding method on client and server, because the two recorded implementations differ in detail. ([E-CTL-TRADE-407](/kb/rules/e-ctl-trade-4/#e-ctl-trade-407), [E-CTL-TRADE-452](/kb/rules/e-ctl-trade-4/#e-ctl-trade-452))

## O. Charges, subcontract materials and landed cost

### TRD-R-297 Landed cost by row
On receipts and stock-updating invoices, each row's landed cost must be the sum of applicable charges of submitted landed cost lines for that row (zero if none); an empty row cost centre takes the group's cost centre. ([E-CTL-TRADE-408](/kb/rules/e-ctl-trade-4/#e-ctl-trade-408))

### TRD-R-298 Supplied material cost and issue (old subcontracting)
Supplied cost of a finished row = sum over its supplied rows of round(consumed quantity x rate, amount precision). Stock materials flagged to reset are repriced from the supplier warehouse valuation at posting time; only a positive rate replaces the old; failure to find a rate refuses. ([E-CTL-TRADE-392](/kb/rules/e-ctl-trade-4/#e-ctl-trade-392))

Each supplied row must post minus consumed quantity at the supplier warehouse, linked to the finished row and project; incoming rate is the material rate on returns (with recalculation), else zero. Cancellation reverses it with the other movements of the voucher ([E-CTL-TRADE-076](/kb/rules/e-ctl-trade-1/#e-ctl-trade-076)). ([E-CTL-TRADE-393](/kb/rules/e-ctl-trade-4/#e-ctl-trade-393))

### TRD-R-299 Purchase expense entries: placement and currency
On submission the expense pair joins the ledger entries only when the conditions of section B hold; a receipt needs perpetual inventory with stock rows, provisional non-stock accounting or fixed assets. It is added after item and tax lines on receipts and after payment, write-off and rounding lines on invoices; paid or write-off invoices do not update outstanding. ([E-CTL-TRADE-394](/kb/rules/e-ctl-trade-4/#e-ctl-trade-394))

Each line takes accounting dimensions (item overrides), then its explicit fields. A foreign account amount = base / conversion rate rounded to 2 places; a missing rate for a foreign account is refused. Receipts also store document currency and rate on the line. ([E-CTL-TRADE-395](/kb/rules/e-ctl-trade-4/#e-ctl-trade-395))

Cancellation reverses the original active entries, swapping debit and credit in all currencies, subject to period, freeze and closing checks; with immutable ledger on, originals stay active and reversals are dated today, else both are marked cancelled. ([E-CTL-TRADE-396](/kb/rules/e-ctl-trade-4/#e-ctl-trade-396))

## P. Posting controls, bins, batches and periods

### TRD-R-300 Closed stock periods
A batch of stock entries dated on or before the end date of the latest completed company-wide stock closing that ends no later than the latest submitted period closing end must be refused until the period closing is cancelled. A posting also locks the company when a queued, running or completed closing reaches its date, and marks submitted completed closings ending on or after it Outdated. ([E-CTL-TRADE-419](/kb/rules/e-ctl-trade-4/#e-ctl-trade-419))

### TRD-R-301 Standard cost boundary and repost interlock
For each dated item of Standard Cost the boundary is the effective date (midnight) of the latest submitted standard cost, replaced by its revaluation timestamp; an earlier posting or cancellation (ties judged by creation order) is refused. Cancelling with a queued repost skips and cancels it; one in progress blocks. ([E-CTL-TRADE-420](/kb/rules/e-ctl-trade-4/#e-ctl-trade-420))

### TRD-R-302 Inventory dimensions on movements
Each movement must carry its dimensions: rejected-warehouse purchase rows copy the rejected-prefixed field; positive purchases and negative sales (reversed on returns) copy the ordinary field; the other side tries the source or target prefixed field first; an empty result may fall back to the parent and is then saved on the source row at submission. ([E-CTL-TRADE-421](/kb/rules/e-ctl-trade-4/#e-ctl-trade-421))

### TRD-R-303 Negative stock and future balances
Negative stock is allowed by explicit request, stock setting or item. Typed serials are still validated, and all entries when negative stock is not allowed: available = balance before + movement - submitted reservations not yet delivered, transferred or consumed; a negative rounded result records a shortage for that warehouse and stops that entry. ([E-CTL-TRADE-422](/kb/rules/e-ctl-trade-4/#e-ctl-trade-422))

Explicit permission skips future checks. With permission from settings only and global negative stock off, non-cancelled outflows with reserved stock are checked against reservations. Without permission, an outflow is refused when any active balance at or after the posting time of the item and warehouse on another voucher, or of its batch, is negative, or when the free balance after reservations is negative (rounded at float precision or 2). The refusal names item, date, place and shortage. ([E-CTL-TRADE-423](/kb/rules/e-ctl-trade-4/#e-ctl-trade-423))

Architecture-neutral requirement: these checks and the posting must be serialised per item and warehouse. ([E-CTL-TRADE-422](/kb/rules/e-ctl-trade-4/#e-ctl-trade-422), [E-CTL-TRADE-423](/kb/rules/e-ctl-trade-4/#e-ctl-trade-423))

### TRD-R-304 Reserved batches
With reservation enabled, a voucher with net outward batch quantities must be refused when the lowest batch balance from the later of now and posting time falls below the outstanding reservation of other vouchers (reservations of sales orders linked by every contributing row are exempt; purchases have no exemption); the refusal names batch, warehouse and reserving vouchers. ([E-CTL-TRADE-424](/kb/rules/e-ctl-trade-4/#e-ctl-trade-424))

### TRD-R-305 Batch quantities
After posting, each batch quantity must be adjusted by the voucher's rounded bundle total (added on submit, subtracted on cancel) under a lock; a negative result is refused (not during landed cost processing). This precedes the reserved batch check. ([E-CTL-TRADE-432](/kb/rules/e-ctl-trade-4/#e-ctl-trade-432))

### TRD-R-306 Ordered and subcontracting reservations in bins
Bin ordered quantity = sum of (ordered - received) x factor over submitted purchase order lines not Closed, Delivered or supplier-delivered, plus pending submitted subcontracting orders not Closed or Completed; only where ordered exceeds received; rounded per line only for whole stock units. ([E-CTL-TRADE-417](/kb/rules/e-ctl-trade-4/#e-ctl-trade-417))

For old-flow orders, the bin's subcontracting reservation = sum over submitted, not Closed orders below 100 percent received of max(required - supplied, 0) per order; projected = actual + ordered + indented + planned - reserved (ordinary, production, subcontract, production plan). ([E-CTL-TRADE-418](/kb/rules/e-ctl-trade-4/#e-ctl-trade-418))

### TRD-R-307 Transfer copy of a bundle
A copy is a draft at the requested warehouse and direction (default inward); entries are copied, listed serials excluded, batch exclusions consumed up to each batch allowance, and a non-serial bundle optionally limited to a magnitude from the front or back, renumbered. ([E-CTL-TRADE-409](/kb/rules/e-ctl-trade-4/#e-ctl-trade-409))

Outward copies are negated; warehouse, time, voucher and rates refreshed; the copy is saved draft or submitted, checking for future entries. For a non-serial requested total the last entry takes the remainder. ([E-CTL-TRADE-410](/kb/rules/e-ctl-trade-4/#e-ctl-trade-410))

### TRD-R-308 Attaching bundles to purchase rows
For accepted, current and rejected bundles of each row: refuse a bundle held by another draft voucher; set voucher type, name and row, timestamp and, on returns, the original row reference, on the bundle and its entries. ([E-CTL-TRADE-411](/kb/rules/e-ctl-trade-4/#e-ctl-trade-411))

Then normalise entries to magnitudes (serials at most 1), sign by direction, refresh the rates of draft inward bundles, store quantity, amount and average, and refuse a difference over 0.01 from the row quantity (ordinary invoice rows use stock quantity even when zero; ordinary receipt rows use stock quantity when non-zero, else entered quantity; rejection uses rejected quantity x factor or 1; other quantities as entered). Draft bundles of new returns are reset to the row quantity. ([E-CTL-TRADE-412](/kb/rules/e-ctl-trade-4/#e-ctl-trade-412))

### TRD-R-309 Order of stock work on sales documents
Submit (delivery note or stock-moving sales invoice), for item rows then packed rows: return bundles, legacy tracking; then standalone serial ownership, missing packed bundles, reservations, stock posting, produced serial validation. Delivery notes refresh pick lists first and post accounts after; invoices refresh picks after accounting and reposting. ([E-CTL-TRADE-442](/kb/rules/e-ctl-trade-4/#e-ctl-trade-442))

Cancel: a delivery note updates earlier documents and billing, restores reservations before reversing stock, cancels packing slips, refreshes picks, then reverses accounting. A stock-moving invoice reverses stock first, then asset depreciation and accounting, then restores reservations, requests reposts and refreshes picks. ([E-CTL-TRADE-443](/kb/rules/e-ctl-trade-4/#e-ctl-trade-443))

### TRD-R-310 Order of stock work on purchase documents
Submit: return bundles and legacy tracking before stock posting; a receipt then posts accounts, requests reposts, updates subcontract consumption and reserves stock. Cancel: progress and billing first, then stock, accounting and reposts; invoices delete auto-created batches after stock reversal; invoice subcontract consumption only for stock-moving old-flow invoices. ([E-CTL-TRADE-444](/kb/rules/e-ctl-trade-4/#e-ctl-trade-444))

### TRD-R-311 Cancelling deliveries: history and reconciliation
On a non-return cancellation, collect the distinct order rows of all supplied rows; only rows with order and row links are restored. ([E-CTL-TRADE-433](/kb/rules/e-ctl-trade-4/#e-ctl-trade-433)) Other submitted non-return deliveries (notes first, then invoices) supply quantity per row and warehouse, serials and batch totals, each shared bundle counted once on its last row. ([E-CTL-TRADE-434](/kb/rules/e-ctl-trade-4/#e-ctl-trade-434)) Reservations are taken in creation order; only serial-and-batch mode ones are tracked, all others pool by quantity. ([E-CTL-TRADE-435](/kb/rules/e-ctl-trade-4/#e-ctl-trade-435)) Afterwards, unless the first cancelled row is packed, excess delivered = round(remaining delivered - other deliveries) is removed from quantity reservations oldest first; tracked ones are left. ([E-CTL-TRADE-436](/kb/rules/e-ctl-trade-4/#e-ctl-trade-436))

### TRD-R-312 Packing: duplicate tracking and batch validity
When packed rows are missing bundles, serials and signed batch quantities already used by regular and packed rows must be excluded from new picks. ([E-CTL-TRADE-437](/kb/rules/e-ctl-trade-4/#e-ctl-trade-437))

For new outward packed batches on non-consolidated, non-return stock invoices and deliveries, refuse a disabled batch, then a batch expiring strictly before posting, naming row and batch. ([E-CTL-TRADE-438](/kb/rules/e-ctl-trade-4/#e-ctl-trade-438))

### TRD-R-313 Pick list after delivery
For each pick list: refresh delivered bundle quantities, update pick status, then the work order's picked quantity. ([E-CTL-TRADE-402](/kb/rules/e-ctl-trade-4/#e-ctl-trade-402))

Bundle locations of a pick are refreshed from submitted delivery and stock invoice packed rows, returns included: each location first gets its distinct matched serials, then the remaining net quantity in row order up to picked less assigned; delivery percentage (picked as reference, no snapping) and status are recomputed. ([E-CTL-TRADE-445](/kb/rules/e-ctl-trade-4/#e-ctl-trade-445))

## Q. Party change, loss records and terms

### TRD-R-314 Selecting pending requests to link
The item codes must be a list of text (a single text code is accepted as a list of one; else refused). Only permitted submitted Purchase material requests not Stopped and ordered below 99.99 percent are returned, lines ordered by item code with remaining = quantity - ordered. ([E-CTL-TRADE-453](/kb/rules/e-ctl-trade-4/#e-ctl-trade-453))

### TRD-R-315 Loading party details after a change
The party is the customer (or named party on quotations and opportunities) outside purchase orders, else the supplier. Date and company are required (the party is cleared otherwise; date only when taxes exist). A party change applies the party's default price list and requests a fallback tax template; the same party keeps the currency. ([E-CTL-TRADE-455](/kb/rules/e-ctl-trade-4/#e-ctl-trade-455))

The response sets the values, remembers withholding category and group, keeps only shipping-rule taxes when the previous template disappears, and applies the price list. ([E-CTL-TRADE-456](/kb/rules/e-ctl-trade-4/#e-ctl-trade-456))

Address tax category: party category, else point-of-sale profile; a category on the shipping address overrides when the setting chooses shipping address, else the billing one. Editing an address needs a party and a date (else cleared and refused) and select access for party lookups. ([E-CTL-TRADE-457](/kb/rules/e-ctl-trade-4/#e-ctl-trade-457))

The tax template is selected by party (lead first, then customer, supplier or quotation party), date, company, groups, category and addresses; customers, leads, prospects and deals get sales templates, others purchase templates; missing company, party or date is refused. ([E-CTL-TRADE-458](/kb/rules/e-ctl-trade-4/#e-ctl-trade-458))

### TRD-R-316 Saving a loss
An opportunity may be marked Lost only with no active quotation and at least one reason; reasons and competitors are replaced and the detail changed only when given. ([E-CTL-TRADE-459](/kb/rules/e-ctl-trade-4/#e-ctl-trade-459))

A quotation needs write access, submission, no partial or full order, and at least one reason from the reason master; reasons and competitors are appended to existing ones; opportunity and lead statuses are updated. ([E-CTL-TRADE-460](/kb/rules/e-ctl-trade-4/#e-ctl-trade-460))

### TRD-R-317 Invoice party account and due date
The party account is the party's, else the group's, else the company default receivable or payable account for that company; if its currency conflicts with existing ledger entries of the party, or it is missing while entries exist, take an account from those entries, else the company default for the party type. Missing party type or company, or lack of access, is refused. ([E-CTL-TRADE-463](/kb/rules/e-ctl-trade-4/#e-ctl-trade-463))

Due date: start from bill date or posting date; terms template of party, else group, else company; apply rows successively (invoice date plus days; month end plus days; month end plus months), each from the running date, keeping the later of previous and calculated. ([E-CTL-TRADE-464](/kb/rules/e-ctl-trade-4/#e-ctl-trade-464))

## R. Payment schedule, advances and exchange quotes

### TRD-R-318 Instalment amounts and dates
Template rows are processed in table order, copying description, portion, discount, payment mode and date bases. Payment amount = portion x total / 100 for each currency separately, unrounded; outstanding equals payment. Due date from bill or posting date: plus days; month end plus days; or month end after adding months. Discount date likewise from its own basis, cleared without a discount. A due date before the start is raised to the start. An unknown basis gives no due date, filled with the start only when the start is after today. Unreadable templates or inaccessible terms are refused. ([E-CTL-TRADE-465](/kb/rules/e-ctl-trade-4/#e-ctl-trade-465))

### TRD-R-319 Stored exchange quote
Identical currencies give 1. Otherwise take the newest stored quote of the requested direction on or before the date (strictly after date minus the stale days when stale rates are disallowed), requiring the buying or selling flag when a side is given; a matching direct record is used even when zero. Only with no direct record invert a non-zero reverse quote of the opposite side. With neither stored quote, disabled currency exchange gives 0 before any pegging or provider lookup. Unknown currencies or invalid dates are refused. ([E-CTL-TRADE-466](/kb/rules/e-ctl-trade-4/#e-ctl-trade-466))

### TRD-R-320 Pegged currencies and provider rates
With pegging on: two pegged currencies use target ratio / source ratio times the base-to-base quote when bases differ; a direct peg returns the ratio or its reciprocal. Otherwise use the date and pair cache; a miss requires a system user, calls the provider (default timeout 10 seconds), and caches a positive finite number for 21600 seconds, adjusted by peg ratios. Permission failures propagate; other failures ask for a manual rate and return 0. The direction of the direct-peg branches is doubtful (see do-not-copy). ([E-CTL-TRADE-467](/kb/rules/e-ctl-trade-4/#e-ctl-trade-467))

### TRD-R-321 Retrieving and allocating advances
Unless permissions are bypassed, read access to both payment and journal entries is required. Advances are cleared first and nothing is fetched for returns. The amount to cover is the base rounded or grand total less base write-off when the party account is in company currency, else transaction values; advances are allocated in result order, each the lesser of remaining and advance, with no zero floor. ([E-CTL-TRADE-468](/kb/rules/e-ctl-trade-4/#e-ctl-trade-468))

Journal advances come first (customer: debit account, sales orders, credits; supplier: credit account, purchase orders, debits), from submitted journals on the invoice and resolved party accounts, ordered by posting date, unreferenced ones included unless "only allocated payments", plus ones referencing linked orders. An invoice party account of another company is refused. ([E-CTL-TRADE-469](/kb/rules/e-ctl-trade-4/#e-ctl-trade-469))

Then submitted payments of the party (Receive or Pay), on the invoice, resolved or separate advance account: order-linked allocations first, then unallocated balances unless only allocated are wanted, ordered by posting date; source exchange rate for receipts, target for payments. ([E-CTL-TRADE-470](/kb/rules/e-ctl-trade-4/#e-ctl-trade-470))

## S. Pricing reset and item tax maps

### TRD-R-322 Resetting rule effects
On removing rules (rows with rules only, unknown rules skipped): price rules based on rate or discount reset both discounts and set rate to the supplied list rate or 0; margin rules zero the margin and clear its type; product rules that enforce free units mark the free item for removal; mixed or cross-item rules list the affected values. Then clear the row's rules, even if no referenced rule survived. ([E-CTL-TRADE-484](/kb/rules/e-ctl-trade-4/#e-ctl-trade-484))

### TRD-R-323 Item tax rate map
The map starts with account and rate of document taxes (except rows added by item templates) and is overlaid with the template accounts of the company, rate or not-applicable; later values win. A named template needs select access. ([E-CTL-TRADE-473](/kb/rules/e-ctl-trade-4/#e-ctl-trade-473))

## T. Inspections and purchase form data

### TRD-R-324 Selecting and creating inspections
Stock entry rows are returned unfiltered and unsupported types give none; receipts, subcontracting receipts and purchase invoices use the purchase inspection flag, deliveries and sales invoices the delivery flag; with inspection-after-transaction allowed, submitted documents offer all rows. One inspection is saved per selected row (user, company, direction, voucher, row, item, description, sample, first serial, batch). A numeric sample larger than the accepted quantity is refused. ([E-CTL-TRADE-476](/kb/rules/e-ctl-trade-4/#e-ctl-trade-476))

### TRD-R-325 Company filled on refresh
An empty company field is filled with the only known company (and hidden) or the last selected one; a filled company is never replaced. This default exists only in the form. Tracking fields are hidden when the user default is off. ([E-CTL-TRADE-500](/kb/rules/e-ctl-trade-5/#e-ctl-trade-500))

## U. Budget checking on purchases

### TRD-R-326 Matching budgets (current controller)
Using the transaction date (also for material requests) and its fiscal year, submitted company budgets containing the date are keyed by dimension, value and account, tree groups expanded to all descendants (a later duplicate replaces an earlier one). Rows are grouped by accounting dimension, project, cost centre and expense account. The accumulated monthly limit is the sum of distributions starting on or before the transaction date. ([E-CTL-TRADE-485](/kb/rules/e-ctl-trade-4/#e-ctl-trade-485))

Commitments are summed over the whole fiscal year: submitted not-closed purchase orders ((amount - billed) x exchange rate, 1 when empty) where amount exceeds billed, and submitted not-stopped purchase requests ((stock quantity - ordered) x item rate / factor) where quantity exceeds ordered. Actions are evaluated first with actual expense 0, then with ledger debit less credit. The current document counts only through these queries. ([E-CTL-TRADE-486](/kb/rules/e-ctl-trade-5/#e-ctl-trade-486))

### TRD-R-327 Applying actions (current controller)
Check purchase orders, requests and actuals (each where enabled), annual before accumulated monthly; cumulative checking compares their sum, monthly first. Excess = amount - limit rounded at budget precision; only a positive excess acts. A holder of the company exception role gets a warning; otherwise Warn warns, Stop refuses, others do nothing, naming dimension, account, limit and excess. ([E-CTL-TRADE-487](/kb/rules/e-ctl-trade-5/#e-ctl-trade-487))

### TRD-R-328 Legacy budget check
Skipped when no budgets exist, credit exceeds debit, or no budget covers the fiscal year. Missing account or expense account mirror each other; when either the account or the cost centre is missing on a coded row, both are replaced from item defaults, with unresolved values filled from item group then company defaults. Only expense-root accounts with project, cost centre or dimension qualify; budgets match account, date and the dimension or a tree ancestor. ([E-CTL-TRADE-488](/kb/rules/e-ctl-trade-5/#e-ctl-trade-488))

For non-zero budgets use request or order actions (else general), Stop or Warn only, annual then accumulated monthly; compare ledger actuals (monthly through month end) plus outstanding orders (orders) or orders and requests (requests); act on a positive rounded excess, reporting actual or projected excess; the exception role turns Stop into a warning. ([E-CTL-TRADE-489](/kb/rules/e-ctl-trade-5/#e-ctl-trade-489))

Outstanding commitments use submitted not-closed orders and not-stopped purchase requests matching account and dimension over the whole fiscal years, by order date or request schedule date, with no company predicate and no monthly cutoff. ([E-CTL-TRADE-490](/kb/rules/e-ctl-trade-5/#e-ctl-trade-490))

### TRD-R-329 Serialising blocking decisions
When any matched budget has a Stop action, the check must detect concurrent commitments: read budget versions in name order, lock them, abort with a retry request if a version changed, else increment each. Architecture-neutral requirement. ([E-CTL-TRADE-491](/kb/rules/e-ctl-trade-5/#e-ctl-trade-491))

## V. Serial and batch valuation

### TRD-R-330 Positive and history-based values
For positive requested units both providers use the bundle total; otherwise history. Unit cost = absolute value change / units; batch providers without units use available balances, else 0. ([E-CTL-TRADE-492](/kb/rules/e-ctl-trade-5/#e-ctl-trade-492))

History with a posting timestamp includes earlier entries and, at the same time, only bundles with an active ledger entry, created strictly before the current one when the current creation time is known (otherwise the active link suffices). ([E-CTL-TRADE-493](/kb/rules/e-ctl-trade-5/#e-ctl-trade-493))

Serials: latest submitted active inward rate per serial (excluding the current voucher), summed per occurrence including zero; only a missing rate falls back. ([E-CTL-TRADE-494](/kb/rules/e-ctl-trade-5/#e-ctl-trade-494)) Fallback (not on cancellation): the serial master's same-company purchase rate if non-zero (suppressible during reposting), else the latest active receipt ledger entry, up to the posting time, of the same company, item and warehouse that has no bundle and carries the serial; no match adds nothing. ([E-CTL-TRADE-495](/kb/rules/e-ctl-trade-5/#e-ctl-trade-495))

### TRD-R-331 Batch valuation
Batches are split into individually valued and pooled (moving average with pooling puts all in the pool; an explicit individual list wins). Individual history may be seeded from stock closing balances when posting is after the company's closing, starting the next day. ([E-CTL-TRADE-496](/kb/rules/e-ctl-trade-5/#e-ctl-trade-496))

Individual batch rate = total value / units of locked inward and outward bundle entries (not pick lists) plus direct ledger entries, excluding the current row; with zero units use the absolute value change per unit of the latest non-zero entry, else 0; add rate x signed units. ([E-CTL-TRADE-497](/kb/rules/e-ctl-trade-5/#e-ctl-trade-497))

Pooled batch rate: value / quantity when both positive; else warehouse balance less individual batches if both residuals are positive, else the original warehouse ratio, else 0; each draw updates the pool. ([E-CTL-TRADE-498](/kb/rules/e-ctl-trade-5/#e-ctl-trade-498), [E-CTL-TRADE-499](/kb/rules/e-ctl-trade-5/#e-ctl-trade-499))

Pooled history: the latest warehouse balance before the posting plus legacy and bundle batch sums with the same tie rules; only for a moving-average item with the pooling setting off is the history restricted to batches not flagged for individual valuation, using their own summed values and units. ([E-CTL-TRADE-499](/kb/rules/e-ctl-trade-5/#e-ctl-trade-499))

Architecture-neutral requirement: the history reads must be locked while valuing. ([E-CTL-TRADE-497](/kb/rules/e-ctl-trade-5/#e-ctl-trade-497), [E-CTL-TRADE-499](/kb/rules/e-ctl-trade-5/#e-ctl-trade-499))

## W. Revaluation, shared calculations and return lookups

### TRD-R-332 Revaluing submitted purchase rows
A repost may recalculate valuation rates only when based on a transaction that is a goods receipt or stock-moving purchase invoice (else refused); it refreshes internal transfer rates, recalculates and saves only the valuation rate, without document validation. ([E-CTL-TRADE-503](/kb/rules/e-ctl-trade-5/#e-ctl-trade-503))

Landed cost vouchers set the landed amount and rewrite item rows; a billing rate adjustment revalues a receipt, writes its items, recalculates its stock ledger rates and reposts later stock and accounts; reposting a subcontracted purchase rewrites item and supplied rows. Old-flow raw material rates are kept and subcontracting receipts are skipped by the landed cost route. ([E-CTL-TRADE-504](/kb/rules/e-ctl-trade-5/#e-ctl-trade-504))

### TRD-R-333 Shared stock-unit and transit value rules
Stock units = round(quantity x conversion factor, stock quantity precision) once; a missing factor gives 0 (no default of 1). ([E-CTL-TRADE-506](/kb/rules/e-ctl-trade-5/#e-ctl-trade-506))

Transit value = stock units x internal source rate / conversion factor, unrounded, used instead of base net amount when the rate is set. ([E-CTL-TRADE-507](/kb/rules/e-ctl-trade-5/#e-ctl-trade-507))

A valuation charge on item quantity always takes each row's share from the tax calculation; previous-row charges do so only when flagged item-wise with a non-zero amount; other charges are spread by the controller, and a zero total spreads nothing. ([E-CTL-TRADE-511](/kb/rules/e-ctl-trade-5/#e-ctl-trade-511))

### TRD-R-334 Assets already linked
Linked asset quantity per purchase row = sum of asset quantities of draft and submitted assets, one named asset optionally excluded; used by the return check and asset linking. ([E-CTL-TRADE-509](/kb/rules/e-ctl-trade-5/#e-ctl-trade-509))

### TRD-R-335 Original cost of a return and expiry
Purchase returns use the original cost as outgoing rate of accepted stock (zero when serial-wise valuation is disabled); internal returns also as incoming at source; subcontracting returns use it for finished rows (unless serial-wise valuation is disabled) and secondary rows; reposting looks it up by ledger row. In reposting, a moving-average item whose serial or batch valuation is skipped or absent uses the moving-average return rate first (the lookup follows only when that is zero on a delivery or sales invoice); otherwise a negative entry with serial and batch valuation skipped gets rate zero without a lookup. A positive reposted rate is written back to delivery and invoice rows that have a bundle. ([E-CTL-TRADE-517](/kb/rules/e-ctl-trade-5/#e-ctl-trade-517))

On subcontracting returns, a search of the main warehouse must use the original row's accepted warehouse, or its rejected warehouse for a rejected-warehouse row whose warehouse is that original rejected warehouse. ([E-CTL-TRADE-518](/kb/rules/e-ctl-trade-5/#e-ctl-trade-518))

A batch is expired only when the posting date is strictly after its expiry date; no expiry date means not expired. ([E-CTL-TRADE-519](/kb/rules/e-ctl-trade-5/#e-ctl-trade-519))

### TRD-R-336 Reserved warehouses of order rows
For order rows, the warehouses still holding reserved stock are those of submitted reservations with delivered below reserved, ordered by earliest reservation; transferred and consumed quantities and status are ignored. ([E-CTL-TRADE-520](/kb/rules/e-ctl-trade-5/#e-ctl-trade-520))

## Do not copy without a decision

| What the code does | Why doubtful | Rules |
|---|---|---|
| The row in the final row position takes the remaining net-total tax, ignoring its own rates and not-applicable marks; the remainder is lost if that row is a non-stock item or skipped | Arbitrary allocation by position | [E-CTL-TRADE-036](/kb/rules/e-ctl-trade-1/#e-ctl-trade-036) |
| Two tax rows on one account share one rate (the later one) in the valuation share, which is computed from rates and not from calculated tax | Cost can differ from the tax charged | [E-CTL-TRADE-043](/kb/rules/e-ctl-trade-1/#e-ctl-trade-043) |
| Valuation rate is not rounded and has no zero-divisor guard | Failure on a row whose quantities are all zero | [E-CTL-TRADE-038](/kb/rules/e-ctl-trade-1/#e-ctl-trade-038) |
| Capitalised tax amounts and row valuation can differ on documents mixing stock and non-stock rows | Ledger and stock value disagree | [E-CTL-TRADE-048](/kb/rules/e-ctl-trade-1/#e-ctl-trade-048), [E-CTL-TRADE-036](/kb/rules/e-ctl-trade-1/#e-ctl-trade-036), [E-CTL-TRADE-044](/kb/rules/e-ctl-trade-1/#e-ctl-trade-044) |
| A contra account set on the item is discarded when the item has no expense account | Configured value silently ignored | [E-CTL-TRADE-033](/kb/rules/e-ctl-trade-1/#e-ctl-trade-033) |
| Raw material reserve warehouses are checked before the rows are rebuilt | New rows escape the check until next save | [E-CTL-TRADE-054](/kb/rules/e-ctl-trade-1/#e-ctl-trade-054) |
| An empty set of asset rows satisfies the all-rows test; the asset count is compared with row quantity with no unit conversion, and value-only invoice returns also reduce the retained quantity | Wrong blocks or misses | [E-CTL-TRADE-028](/kb/rules/e-ctl-trade-1/#e-ctl-trade-028), [E-CTL-TRADE-029](/kb/rules/e-ctl-trade-1/#e-ctl-trade-029) |
| Ungrouped fractional quantities are truncated, and a zero count still reports success | Assets silently missing | [E-CTL-TRADE-082](/kb/rules/e-ctl-trade-1/#e-ctl-trade-082), [E-CTL-TRADE-083](/kb/rules/e-ctl-trade-1/#e-ctl-trade-083) |
| Detaching a draft asset leaves its row-level purchase link; asset deletion is selected by purchase and item only | Stale links; unrelated assets hit | [E-CTL-TRADE-087](/kb/rules/e-ctl-trade-1/#e-ctl-trade-087), [E-CTL-TRADE-088](/kb/rules/e-ctl-trade-1/#e-ctl-trade-088) |
| An internal rejected bundle is not built when the header rejected warehouse has not yet been applied; a replaced bundle that belonged to another row stays linked | Tracking missing on first save | [E-CTL-TRADE-013](/kb/rules/e-ctl-trade-1/#e-ctl-trade-013) |
| Rebuilt and replaced bundles are force deleted without permission or ownership checks; a zero-quantity inward row loses its bundle | Data loss | [E-CTL-TRADE-017](/kb/rules/e-ctl-trade-1/#e-ctl-trade-017) |
| Prior-serial collection in rejected mode reads a field it does not select | Returned rejected serials are offered again | [E-CTL-TRADE-145](/kb/rules/e-ctl-trade-2/#e-ctl-trade-145) |
| Returnability compares row quantities in transaction units with exact equality and counts over-returned and cancelled invoices as returnable | Wrong answer to the point of sale | [E-CTL-TRADE-159](/kb/rules/e-ctl-trade-2/#e-ctl-trade-159) |
| The direct-insert of assets and the legacy budget existence test bypass normal validation or company scope | Invalid assets; other companies switch checks on | [E-CTL-TRADE-085](/kb/rules/e-ctl-trade-1/#e-ctl-trade-085), [E-CTL-TRADE-081](/kb/rules/e-ctl-trade-1/#e-ctl-trade-081) |
| Return rows and ordinary sale rows both send a negative quantity to the valuation lookup when there is no original | Returns are valued as outgoing stock | [E-CTL-TRADE-196](/kb/rules/e-ctl-trade-2/#e-ctl-trade-196) |
| A packed row comparison reads warehouse stock as the old quantity | Cost cleared though nothing changed | [E-CTL-TRADE-195](/kb/rules/e-ctl-trade-2/#e-ctl-trade-195) |
| Produced-serial checks ignore reservation balance, warehouse and status | Already delivered or cancelled holdings satisfy the check | [E-CTL-TRADE-212](/kb/rules/e-ctl-trade-2/#e-ctl-trade-212), [E-CTL-TRADE-213](/kb/rules/e-ctl-trade-2/#e-ctl-trade-213) |
| A picked item check is skipped when the picked code is empty; delivered-pick removal does not exclude returns | Wrong item accepted; wrong remaining pick | [E-CTL-TRADE-220](/kb/rules/e-ctl-trade-2/#e-ctl-trade-220), [E-CTL-TRADE-223](/kb/rules/e-ctl-trade-2/#e-ctl-trade-223) |
| Lead and opportunity status ignore party type and draft state | A record of another party type with the same name changes status | [E-CTL-TRADE-235](/kb/rules/e-ctl-trade-2/#e-ctl-trade-235) |
| The client recalculation of all sales team rows reads the wrong object and never runs | Stale allocation and incentive previews | [E-CTL-TRADE-291](/kb/rules/e-ctl-trade-3/#e-ctl-trade-291) |
| A campaign change does not reprice because the handler and the field names differ | Stale prices | [E-CTL-TRADE-288](/kb/rules/e-ctl-trade-3/#e-ctl-trade-288) |
| An empty tax template reply is applied even if a newer edit superseded it | Template lost | [E-CTL-TRADE-301](/kb/rules/e-ctl-trade-3/#e-ctl-trade-301) |
| A project cost centre overwrites all rows, including rows with other projects | Wrong cost centre | [E-CTL-TRADE-296](/kb/rules/e-ctl-trade-3/#e-ctl-trade-296) |
| Negative accepted input aborts the recalculation but the common quantity handler still runs | Inconsistent quantities | [E-CTL-TRADE-273](/kb/rules/e-ctl-trade-3/#e-ctl-trade-273) |
| The divisor is defaulted before rounding in the package pickers, with no guard if it rounds to zero | Division by zero | [E-CTL-TRADE-277](/kb/rules/e-ctl-trade-3/#e-ctl-trade-277), [E-CTL-TRADE-278](/kb/rules/e-ctl-trade-3/#e-ctl-trade-278), [E-CTL-TRADE-294](/kb/rules/e-ctl-trade-3/#e-ctl-trade-294) |
| Blanket rate interpretation, free-row matching with type coercion, and a flat margin added when the margin type is empty | Silent wrong prices or missing free rows | [E-CTL-TRADE-319](/kb/rules/e-ctl-trade-3/#e-ctl-trade-319), [E-CTL-TRADE-355](/kb/rules/e-ctl-trade-3/#e-ctl-trade-355) |
| List exchange rate is blanked before the guards and stays blank when no request is made; currency-unchanged early exit also skips visibility updates | Missing rate on save | [E-CTL-TRADE-356](/kb/rules/e-ctl-trade-3/#e-ctl-trade-356), [E-CTL-TRADE-346](/kb/rules/e-ctl-trade-3/#e-ctl-trade-346) |
| Fetching a tax template with a shipping rule appends the rows again without rebuilding rates or totals | Duplicate taxes | [E-CTL-TRADE-358](/kb/rules/e-ctl-trade-3/#e-ctl-trade-358) |
| Template validity on tax category change uses today, not the document date | Back-dated documents get the wrong template | [E-CTL-TRADE-359](/kb/rules/e-ctl-trade-3/#e-ctl-trade-359) |
| A list currency change is skipped when only a transaction date exists | Stale list rate on orders | [E-CTL-TRADE-338](/kb/rules/e-ctl-trade-3/#e-ctl-trade-338) |
| Stock quantity and price-per-unit divisions have no zero guard; a zero rate keeps the old stock-unit price | Errors or stale values | [E-CTL-TRADE-343](/kb/rules/e-ctl-trade-3/#e-ctl-trade-343) |
| Recurrence recipients and repeat day are overwritten on every run of the handler | Manual edits lost | [E-CTL-TRADE-362](/kb/rules/e-ctl-trade-4/#e-ctl-trade-362) |
| Form profit preview and server profit differ by currency conversion and precision | Two figures for one field | [E-CTL-TRADE-364](/kb/rules/e-ctl-trade-4/#e-ctl-trade-364), [E-CTL-TRADE-205](/kb/rules/e-ctl-trade-2/#e-ctl-trade-205) |
| Any payment entry with the same reference name, of any type, hides all instalments | Instalments cannot be requested | [E-CTL-TRADE-310](/kb/rules/e-ctl-trade-3/#e-ctl-trade-310) |
| Internal valuation request uses a different allow-zero parameter name than the fallback reads, and the form refusal and fallback defaults are both on | Zero-rate allowance ignored | [E-CTL-TRADE-320](/kb/rules/e-ctl-trade-3/#e-ctl-trade-320) |
| Charge matching on returns uses account and description only | Wrong original charge can be matched | [E-CTL-TRADE-390](/kb/rules/e-ctl-trade-4/#e-ctl-trade-390) |
| A tracked rate of zero is returned with no fallback or missing-rate refusal; with no method anywhere the lookup skips to fallback | Silent zero cost | [E-CTL-TRADE-398](/kb/rules/e-ctl-trade-4/#e-ctl-trade-398) |
| The buying price fallback ignores validity dates and ordering; the return bundle may pick any available stock or create new batches | Arbitrary cost or tracking | [E-CTL-TRADE-400](/kb/rules/e-ctl-trade-4/#e-ctl-trade-400), [E-CTL-TRADE-431](/kb/rules/e-ctl-trade-4/#e-ctl-trade-431) |
| Batch quantity reset loops for ever on an all-zero bundle | Hang | [E-CTL-TRADE-412](/kb/rules/e-ctl-trade-4/#e-ctl-trade-412) |
| Every draft return bundle is rated without the builder incoming rate | Zero rate entries | [E-CTL-TRADE-431](/kb/rules/e-ctl-trade-4/#e-ctl-trade-431) |
| Server and browser rounding differ in detail and legacy rounding depends on precision | Penny differences | [E-CTL-TRADE-407](/kb/rules/e-ctl-trade-4/#e-ctl-trade-407), [E-CTL-TRADE-452](/kb/rules/e-ctl-trade-4/#e-ctl-trade-452) |
| Reconciliation after cancellation is skipped when the first cancelled row is packed | Excess delivered quantity kept | [E-CTL-TRADE-436](/kb/rules/e-ctl-trade-4/#e-ctl-trade-436) |
| The period freeze is skipped without both a period closing and a completed company-wide stock closing; reservation exemption covers only orders common to all contributing rows | Gaps in control; false refusals on mixed vouchers | [E-CTL-TRADE-419](/kb/rules/e-ctl-trade-4/#e-ctl-trade-419), [E-CTL-TRADE-424](/kb/rules/e-ctl-trade-4/#e-ctl-trade-424) |
| Successive payment terms compound the date rather than each counting from the invoice date | Due date later than intended | [E-CTL-TRADE-464](/kb/rules/e-ctl-trade-4/#e-ctl-trade-464) |
| The duplicated browser and server unit and party lookups take one row without explicit ordering | Non-deterministic result | [E-CTL-TRADE-413](/kb/rules/e-ctl-trade-4/#e-ctl-trade-413), [E-CTL-TRADE-463](/kb/rules/e-ctl-trade-4/#e-ctl-trade-463) |
| Direct-peg branches and the two-peg formula treat the ratio in opposite directions | One of the two gives the inverse rate | [E-CTL-TRADE-467](/kb/rules/e-ctl-trade-4/#e-ctl-trade-467) |
| Advance allocation has no zero floor; advance queries have no company filter or limit | Negative allocations | [E-CTL-TRADE-468](/kb/rules/e-ctl-trade-4/#e-ctl-trade-468), [E-CTL-TRADE-470](/kb/rules/e-ctl-trade-4/#e-ctl-trade-470) |
| Legacy commitment queries ignore company and the month cut-off; monthly end date leaks into later checks | Over or under blocking | [E-CTL-TRADE-489](/kb/rules/e-ctl-trade-5/#e-ctl-trade-489), [E-CTL-TRADE-490](/kb/rules/e-ctl-trade-5/#e-ctl-trade-490) |
| Zero serial units in a trade request divide by zero | Failure | [E-CTL-TRADE-492](/kb/rules/e-ctl-trade-5/#e-ctl-trade-492) |
| Repost recalculation saves only the valuation rate and tests only the internal flag | Row totals and tax amounts stale | [E-CTL-TRADE-503](/kb/rules/e-ctl-trade-5/#e-ctl-trade-503) |
| A missing conversion factor silently gives zero stock units; the transit divisor is not guarded | Lost quantity or failure | [E-CTL-TRADE-506](/kb/rules/e-ctl-trade-5/#e-ctl-trade-506), [E-CTL-TRADE-507](/kb/rules/e-ctl-trade-5/#e-ctl-trade-507) |
| Reserved warehouse lookup ignores transferred, consumed, status and item | Released stock still counted | [E-CTL-TRADE-520](/kb/rules/e-ctl-trade-5/#e-ctl-trade-520) |
| A missing posting date in the expiry test means today | Wrong expiry on back-dated returns | [E-CTL-TRADE-519](/kb/rules/e-ctl-trade-5/#e-ctl-trade-519) |

## Open questions

1. No caller was found for removing one shipping charge from a document ([E-CTL-TRADE-172](/kb/rules/e-ctl-trade-2/#e-ctl-trade-172)); whether that action is needed is open.
2. Whether any path other than the form applies the entry-time calculations of section K is not recorded in these rules ([E-CTL-TRADE-300](/kb/rules/e-ctl-trade-3/#e-ctl-trade-300), [E-CTL-TRADE-273](/kb/rules/e-ctl-trade-3/#e-ctl-trade-273)).
3. Whether a site adds a campaign field that would trigger repricing cannot be told ([E-CTL-TRADE-288](/kb/rules/e-ctl-trade-3/#e-ctl-trade-288), medium confidence).
4. Whether the startup trigger of the payment terms template ever fires was not confirmed ([E-CTL-TRADE-306](/kb/rules/e-ctl-trade-3/#e-ctl-trade-306)).
5. The intended orientation of a pegged exchange ratio cannot be told from the code ([E-CTL-TRADE-467](/kb/rules/e-ctl-trade-4/#e-ctl-trade-467)).
6. TRD-R-006 rounds stock quantity only when stock quantity editing is enabled, while the posting-level helper always rounds once ([E-CTL-TRADE-506](/kb/rules/e-ctl-trade-5/#e-ctl-trade-506), [E-CTL-TRADE-020](/kb/rules/e-ctl-trade-1/#e-ctl-trade-020)); one rule should be chosen.
7. Rules marked medium confidence that shape requirements here should be confirmed ([E-CTL-TRADE-288](/kb/rules/e-ctl-trade-3/#e-ctl-trade-288), [E-CTL-TRADE-374](/kb/rules/e-ctl-trade-4/#e-ctl-trade-374)).

## Traceability

| Requirement | Rules | Test hint |
|---|---|---|
| TRD-R-201 | [E-CTL-TRADE-002](/kb/rules/e-ctl-trade-1/#e-ctl-trade-002), [E-CTL-TRADE-003](/kb/rules/e-ctl-trade-1/#e-ctl-trade-003) | Invoice without stock movement still gets valuation computed |
| TRD-R-202 | [E-CTL-TRADE-021](/kb/rules/e-ctl-trade-1/#e-ctl-trade-021), [E-CTL-TRADE-024](/kb/rules/e-ctl-trade-1/#e-ctl-trade-024) | A typed zero is not overwritten by a party default |
| TRD-R-203 | [E-CTL-TRADE-004](/kb/rules/e-ctl-trade-1/#e-ctl-trade-004) | Change manufacturer on a saved row |
| TRD-R-204 | [E-CTL-TRADE-006](/kb/rules/e-ctl-trade-1/#e-ctl-trade-006), [E-CTL-TRADE-163](/kb/rules/e-ctl-trade-2/#e-ctl-trade-163) | Disabled default template gives a name and no text |
| TRD-R-205 | [E-CTL-TRADE-164](/kb/rules/e-ctl-trade-2/#e-ctl-trade-164), [E-CTL-TRADE-169](/kb/rules/e-ctl-trade-2/#e-ctl-trade-169), [E-CTL-TRADE-170](/kb/rules/e-ctl-trade-2/#e-ctl-trade-170) | Customer restricted from the company is refused |
| TRD-R-206 | [E-CTL-TRADE-035](/kb/rules/e-ctl-trade-1/#e-ctl-trade-035), [E-CTL-TRADE-173](/kb/rules/e-ctl-trade-2/#e-ctl-trade-173) | Return invoice words carry no sign |
| TRD-R-207 | [E-CTL-TRADE-031](/kb/rules/e-ctl-trade-1/#e-ctl-trade-031), [E-CTL-TRADE-052](/kb/rules/e-ctl-trade-1/#e-ctl-trade-052), [E-CTL-TRADE-054](/kb/rules/e-ctl-trade-1/#e-ctl-trade-054) | Subcontract row with a source warehouse refused |
| TRD-R-208 | [E-CTL-TRADE-081](/kb/rules/e-ctl-trade-1/#e-ctl-trade-081) | Draft purchase order under legacy controller is not checked |
| TRD-R-209 | [E-CTL-TRADE-019](/kb/rules/e-ctl-trade-1/#e-ctl-trade-019) | Supplier currency used when the document has none |
| TRD-R-210 | [E-CTL-TRADE-036](/kb/rules/e-ctl-trade-1/#e-ctl-trade-036), [E-CTL-TRADE-037](/kb/rules/e-ctl-trade-1/#e-ctl-trade-037), [E-CTL-TRADE-038](/kb/rules/e-ctl-trade-1/#e-ctl-trade-038), [E-CTL-TRADE-041](/kb/rules/e-ctl-trade-1/#e-ctl-trade-041) | Invoice with rejected 2 and both settings on divides by accepted plus rejected |
| TRD-R-211 | [E-CTL-TRADE-037](/kb/rules/e-ctl-trade-1/#e-ctl-trade-037), [E-CTL-TRADE-038](/kb/rules/e-ctl-trade-1/#e-ctl-trade-038) | Landed cost and item tax raise the unit cost |
| TRD-R-212 | [E-CTL-TRADE-040](/kb/rules/e-ctl-trade-1/#e-ctl-trade-040), [E-CTL-TRADE-047](/kb/rules/e-ctl-trade-1/#e-ctl-trade-047) | Receipt accepting 0 and rejecting 5 is weighted by 5 only with the setting on |
| TRD-R-213 | [E-CTL-TRADE-039](/kb/rules/e-ctl-trade-1/#e-ctl-trade-039), [E-CTL-TRADE-042](/kb/rules/e-ctl-trade-1/#e-ctl-trade-042), [E-CTL-TRADE-043](/kb/rules/e-ctl-trade-1/#e-ctl-trade-043), [E-CTL-TRADE-044](/kb/rules/e-ctl-trade-1/#e-ctl-trade-044) | Deducted valuation tax lowers cost |
| TRD-R-214 | [E-CTL-TRADE-045](/kb/rules/e-ctl-trade-1/#e-ctl-trade-045), [E-CTL-TRADE-046](/kb/rules/e-ctl-trade-1/#e-ctl-trade-046) | Three rows sharing 100 sum to exactly 100 |
| TRD-R-215 | [E-CTL-TRADE-036](/kb/rules/e-ctl-trade-1/#e-ctl-trade-036) | Sum of row shares equals the net-total tax when the last row is a stock row |
| TRD-R-216 | [E-CTL-TRADE-048](/kb/rules/e-ctl-trade-1/#e-ctl-trade-048) | Actual charge on a mixed document capitalises only the stock share |
| TRD-R-217 | [E-CTL-TRADE-033](/kb/rules/e-ctl-trade-1/#e-ctl-trade-033), [E-CTL-TRADE-034](/kb/rules/e-ctl-trade-1/#e-ctl-trade-034) | Expense 0 after landed cost posts nothing |
| TRD-R-218 | [E-CTL-TRADE-008](/kb/rules/e-ctl-trade-1/#e-ctl-trade-008), [E-CTL-TRADE-010](/kb/rules/e-ctl-trade-1/#e-ctl-trade-010), [E-CTL-TRADE-011](/kb/rules/e-ctl-trade-1/#e-ctl-trade-011), [E-CTL-TRADE-012](/kb/rules/e-ctl-trade-1/#e-ctl-trade-012) | Second receipt of the same delivery does not re-take consumed batches |
| TRD-R-219 | [E-CTL-TRADE-013](/kb/rules/e-ctl-trade-1/#e-ctl-trade-013), [E-CTL-TRADE-016](/kb/rules/e-ctl-trade-1/#e-ctl-trade-016) | Rejected serials never appear in the accepted bundle |
| TRD-R-220 | [E-CTL-TRADE-015](/kb/rules/e-ctl-trade-1/#e-ctl-trade-015), [E-CTL-TRADE-017](/kb/rules/e-ctl-trade-1/#e-ctl-trade-017) | Changing the accepted warehouse rebuilds the bundle |
| TRD-R-221 | [E-CTL-TRADE-068](/kb/rules/e-ctl-trade-1/#e-ctl-trade-068), [E-CTL-TRADE-069](/kb/rules/e-ctl-trade-1/#e-ctl-trade-069), [E-CTL-TRADE-070](/kb/rules/e-ctl-trade-1/#e-ctl-trade-070) | Internal receipt with rejects moves both serial sets out of transit |
| TRD-R-222 | [E-CTL-TRADE-009](/kb/rules/e-ctl-trade-1/#e-ctl-trade-009) | Component row carries the packed rate |
| TRD-R-223 | [E-CTL-TRADE-061](/kb/rules/e-ctl-trade-1/#e-ctl-trade-061), [E-CTL-TRADE-062](/kb/rules/e-ctl-trade-1/#e-ctl-trade-062), [E-CTL-TRADE-067](/kb/rules/e-ctl-trade-1/#e-ctl-trade-067) | Three partial returns sum exactly to the posted quantity |
| TRD-R-224 | [E-CTL-TRADE-063](/kb/rules/e-ctl-trade-1/#e-ctl-trade-063), [E-CTL-TRADE-064](/kb/rules/e-ctl-trade-1/#e-ctl-trade-064), [E-CTL-TRADE-065](/kb/rules/e-ctl-trade-1/#e-ctl-trade-065), [E-CTL-TRADE-066](/kb/rules/e-ctl-trade-1/#e-ctl-trade-066) | Over-receipt of a transit quantity is capped at what was shipped |
| TRD-R-225 | [E-CTL-TRADE-072](/kb/rules/e-ctl-trade-1/#e-ctl-trade-072), [E-CTL-TRADE-073](/kb/rules/e-ctl-trade-1/#e-ctl-trade-073), [E-CTL-TRADE-074](/kb/rules/e-ctl-trade-1/#e-ctl-trade-074), [E-CTL-TRADE-075](/kb/rules/e-ctl-trade-1/#e-ctl-trade-075), [E-CTL-TRADE-076](/kb/rules/e-ctl-trade-1/#e-ctl-trade-076) | Internal receipt: source issue precedes accepted inward |
| TRD-R-226 | [E-CTL-TRADE-072](/kb/rules/e-ctl-trade-1/#e-ctl-trade-072), [E-CTL-TRADE-073](/kb/rules/e-ctl-trade-1/#e-ctl-trade-073), [E-CTL-TRADE-074](/kb/rules/e-ctl-trade-1/#e-ctl-trade-074), [E-CTL-TRADE-076](/kb/rules/e-ctl-trade-1/#e-ctl-trade-076) | Cancel while a repost is running is refused |
| TRD-R-227 | [E-CTL-TRADE-071](/kb/rules/e-ctl-trade-1/#e-ctl-trade-071) | Transfer into a full location refused |
| TRD-R-228 | [E-CTL-TRADE-082](/kb/rules/e-ctl-trade-1/#e-ctl-trade-082), [E-CTL-TRADE-083](/kb/rules/e-ctl-trade-1/#e-ctl-trade-083), [E-CTL-TRADE-084](/kb/rules/e-ctl-trade-1/#e-ctl-trade-084), [E-CTL-TRADE-085](/kb/rules/e-ctl-trade-1/#e-ctl-trade-085) | Quantity 2.7 ungrouped gives 2 assets |
| TRD-R-229 | [E-CTL-TRADE-028](/kb/rules/e-ctl-trade-1/#e-ctl-trade-028), [E-CTL-TRADE-029](/kb/rules/e-ctl-trade-1/#e-ctl-trade-029), [E-CTL-TRADE-086](/kb/rules/e-ctl-trade-1/#e-ctl-trade-086), [E-CTL-TRADE-087](/kb/rules/e-ctl-trade-1/#e-ctl-trade-087), [E-CTL-TRADE-088](/kb/rules/e-ctl-trade-1/#e-ctl-trade-088) | Return 1 of 3 units with 3 draft assets refused |
| TRD-R-230 | [E-CTL-TRADE-091](/kb/rules/e-ctl-trade-1/#e-ctl-trade-091), [E-CTL-TRADE-092](/kb/rules/e-ctl-trade-1/#e-ctl-trade-092) | Unrounded and rounded sums of 3 x 0.3333 |
| TRD-R-231 | [E-CTL-TRADE-119](/kb/rules/e-ctl-trade-1/#e-ctl-trade-119), [E-CTL-TRADE-160](/kb/rules/e-ctl-trade-2/#e-ctl-trade-160) | Two returns of one row add up |
| TRD-R-232 | [E-CTL-TRADE-145](/kb/rules/e-ctl-trade-2/#e-ctl-trade-145), [E-CTL-TRADE-147](/kb/rules/e-ctl-trade-2/#e-ctl-trade-147), [E-CTL-TRADE-148](/kb/rules/e-ctl-trade-2/#e-ctl-trade-148), [E-CTL-TRADE-149](/kb/rules/e-ctl-trade-2/#e-ctl-trade-149), [E-CTL-TRADE-150](/kb/rules/e-ctl-trade-2/#e-ctl-trade-150), [E-CTL-TRADE-151](/kb/rules/e-ctl-trade-2/#e-ctl-trade-151) | Serial returned once is not available again |
| TRD-R-233 | [E-CTL-TRADE-155](/kb/rules/e-ctl-trade-2/#e-ctl-trade-155) | Outward shortfall refused |
| TRD-R-234 | [E-CTL-TRADE-193](/kb/rules/e-ctl-trade-2/#e-ctl-trade-193) | Service rows keep their rate |
| TRD-R-235 | [E-CTL-TRADE-195](/kb/rules/e-ctl-trade-2/#e-ctl-trade-195) | Changing the batch resets the cost |
| TRD-R-236 | [E-CTL-TRADE-196](/kb/rules/e-ctl-trade-2/#e-ctl-trade-196) | Standalone request without any valuation is refused by the lookup |
| TRD-R-237 | [E-CTL-TRADE-205](/kb/rules/e-ctl-trade-2/#e-ctl-trade-205) | Rate 120 per box of 12, valuation 8, 24 units: 48 |
| TRD-R-238 | [E-CTL-TRADE-209](/kb/rules/e-ctl-trade-2/#e-ctl-trade-209), [E-CTL-TRADE-211](/kb/rules/e-ctl-trade-2/#e-ctl-trade-211) | Sale from the retention warehouse refused |
| TRD-R-239 | [E-CTL-TRADE-212](/kb/rules/e-ctl-trade-2/#e-ctl-trade-212), [E-CTL-TRADE-213](/kb/rules/e-ctl-trade-2/#e-ctl-trade-213) | Unreserved serial refused and listed |
| TRD-R-240 | [E-CTL-TRADE-214](/kb/rules/e-ctl-trade-2/#e-ctl-trade-214), [E-CTL-TRADE-220](/kb/rules/e-ctl-trade-2/#e-ctl-trade-220), [E-CTL-TRADE-222](/kb/rules/e-ctl-trade-2/#e-ctl-trade-222), [E-CTL-TRADE-223](/kb/rules/e-ctl-trade-2/#e-ctl-trade-223) | Partly delivered batch leaves the difference on the pick |
| TRD-R-241 | [E-CTL-TRADE-224](/kb/rules/e-ctl-trade-2/#e-ctl-trade-224) | Second different account does not replace the first |
| TRD-R-242 | [E-CTL-TRADE-225](/kb/rules/e-ctl-trade-2/#e-ctl-trade-225), [E-CTL-TRADE-226](/kb/rules/e-ctl-trade-2/#e-ctl-trade-226) | Two rows of one serial item take different serials |
| TRD-R-243 | [E-CTL-TRADE-228](/kb/rules/e-ctl-trade-2/#e-ctl-trade-228), [E-CTL-TRADE-229](/kb/rules/e-ctl-trade-2/#e-ctl-trade-229), [E-CTL-TRADE-230](/kb/rules/e-ctl-trade-2/#e-ctl-trade-230) | Cancel one of two deliveries releases only its own serials |
| TRD-R-244 | [E-CTL-TRADE-199](/kb/rules/e-ctl-trade-2/#e-ctl-trade-199), [E-CTL-TRADE-200](/kb/rules/e-ctl-trade-2/#e-ctl-trade-200) | Return with target posts target first then source |
| TRD-R-245 | [E-CTL-TRADE-201](/kb/rules/e-ctl-trade-2/#e-ctl-trade-201), [E-CTL-TRADE-202](/kb/rules/e-ctl-trade-2/#e-ctl-trade-202) | Internal delivery: source out, target in at the same cost |
| TRD-R-246 | [E-CTL-TRADE-235](/kb/rules/e-ctl-trade-2/#e-ctl-trade-235), [E-CTL-TRADE-236](/kb/rules/e-ctl-trade-2/#e-ctl-trade-236) | Lead with customer and quotation is Converted |
| TRD-R-247 | [E-CTL-TRADE-244](/kb/rules/e-ctl-trade-3/#e-ctl-trade-244), [E-CTL-TRADE-245](/kb/rules/e-ctl-trade-3/#e-ctl-trade-245), [E-CTL-TRADE-246](/kb/rules/e-ctl-trade-3/#e-ctl-trade-246), [E-CTL-TRADE-247](/kb/rules/e-ctl-trade-3/#e-ctl-trade-247) | Failed closing stays Failed after submit |
| TRD-R-248 | [E-CTL-TRADE-273](/kb/rules/e-ctl-trade-3/#e-ctl-trade-273), [E-CTL-TRADE-300](/kb/rules/e-ctl-trade-3/#e-ctl-trade-300) | Same entry through an interface and an import gives the same values |
| TRD-R-249 | [E-CTL-TRADE-300](/kb/rules/e-ctl-trade-3/#e-ctl-trade-300) | List 100, typed 110: margin 10, no discount |
| TRD-R-250 | [E-CTL-TRADE-272](/kb/rules/e-ctl-trade-3/#e-ctl-trade-272), [E-CTL-TRADE-289](/kb/rules/e-ctl-trade-3/#e-ctl-trade-289), [E-CTL-TRADE-302](/kb/rules/e-ctl-trade-3/#e-ctl-trade-302), [E-CTL-TRADE-303](/kb/rules/e-ctl-trade-3/#e-ctl-trade-303) | Typing an amount clears the percentage |
| TRD-R-251 | [E-CTL-TRADE-301](/kb/rules/e-ctl-trade-3/#e-ctl-trade-301) | Rate crossing a band changes the template |
| TRD-R-252 | [E-CTL-TRADE-273](/kb/rules/e-ctl-trade-3/#e-ctl-trade-273) | Accepted 8 rejected 2 factor 5: received 10, stock 50 |
| TRD-R-253 | [E-CTL-TRADE-277](/kb/rules/e-ctl-trade-3/#e-ctl-trade-277), [E-CTL-TRADE-278](/kb/rules/e-ctl-trade-3/#e-ctl-trade-278), [E-CTL-TRADE-294](/kb/rules/e-ctl-trade-3/#e-ctl-trade-294) | 24 stock units, factor 12 gives quantity 2 |
| TRD-R-254 | [E-CTL-TRADE-279](/kb/rules/e-ctl-trade-3/#e-ctl-trade-279) | Row of 10 against lines of 6 and 4 splits in two |
| TRD-R-255 | [E-CTL-TRADE-280](/kb/rules/e-ctl-trade-3/#e-ctl-trade-280), [E-CTL-TRADE-281](/kb/rules/e-ctl-trade-3/#e-ctl-trade-281) | Variant without a bill uses the template bill |
| TRD-R-256 | [E-CTL-TRADE-276](/kb/rules/e-ctl-trade-3/#e-ctl-trade-276) | Unknown part number refused |
| TRD-R-257 | [E-CTL-TRADE-266](/kb/rules/e-ctl-trade-3/#e-ctl-trade-266), [E-CTL-TRADE-270](/kb/rules/e-ctl-trade-3/#e-ctl-trade-270), [E-CTL-TRADE-271](/kb/rules/e-ctl-trade-3/#e-ctl-trade-271), [E-CTL-TRADE-286](/kb/rules/e-ctl-trade-3/#e-ctl-trade-286), [E-CTL-TRADE-287](/kb/rules/e-ctl-trade-3/#e-ctl-trade-287) | Dispatch change reassesses tax template |
| TRD-R-258 | [E-CTL-TRADE-274](/kb/rules/e-ctl-trade-3/#e-ctl-trade-274), [E-CTL-TRADE-292](/kb/rules/e-ctl-trade-3/#e-ctl-trade-292), [E-CTL-TRADE-296](/kb/rules/e-ctl-trade-3/#e-ctl-trade-296), [E-CTL-TRADE-299](/kb/rules/e-ctl-trade-3/#e-ctl-trade-299) | Second project row gets its cost centre overwritten (see do-not-copy) |
| TRD-R-259 | [E-CTL-TRADE-288](/kb/rules/e-ctl-trade-3/#e-ctl-trade-288), [E-CTL-TRADE-290](/kb/rules/e-ctl-trade-3/#e-ctl-trade-290), [E-CTL-TRADE-291](/kb/rules/e-ctl-trade-3/#e-ctl-trade-291) | Percentage 120 becomes 100 with an error |
| TRD-R-260 | [E-CTL-TRADE-304](/kb/rules/e-ctl-trade-3/#e-ctl-trade-304) | 1005 at 1 percent, rounding category: 10 |
| TRD-R-261 | [E-CTL-TRADE-275](/kb/rules/e-ctl-trade-3/#e-ctl-trade-275), [E-CTL-TRADE-295](/kb/rules/e-ctl-trade-3/#e-ctl-trade-295) | No write access to target refused |
| TRD-R-262 | [E-CTL-TRADE-298](/kb/rules/e-ctl-trade-3/#e-ctl-trade-298) | Manufacture consumption row not eligible |
| TRD-R-263 | [E-CTL-TRADE-307](/kb/rules/e-ctl-trade-3/#e-ctl-trade-307) | Untick return clears the original link on buying |
| TRD-R-264 | [E-CTL-TRADE-311](/kb/rules/e-ctl-trade-3/#e-ctl-trade-311), [E-CTL-TRADE-328](/kb/rules/e-ctl-trade-3/#e-ctl-trade-328), [E-CTL-TRADE-358](/kb/rules/e-ctl-trade-3/#e-ctl-trade-358) | Fetching a template twice with a shipping rule duplicates rows (see do-not-copy) |
| TRD-R-265 | [E-CTL-TRADE-312](/kb/rules/e-ctl-trade-3/#e-ctl-trade-312) | Scan sets quantity 1 |
| TRD-R-266 | [E-CTL-TRADE-315](/kb/rules/e-ctl-trade-3/#e-ctl-trade-315), [E-CTL-TRADE-317](/kb/rules/e-ctl-trade-3/#e-ctl-trade-317) | Item on a sales order without customer refused |
| TRD-R-267 | [E-CTL-TRADE-319](/kb/rules/e-ctl-trade-3/#e-ctl-trade-319), [E-CTL-TRADE-334](/kb/rules/e-ctl-trade-3/#e-ctl-trade-334) | List 100, margin 10 percent, discount 5 percent: 104.50 |
| TRD-R-268 | [E-CTL-TRADE-320](/kb/rules/e-ctl-trade-3/#e-ctl-trade-320) | Stale reply ignored |
| TRD-R-269 | [E-CTL-TRADE-321](/kb/rules/e-ctl-trade-3/#e-ctl-trade-321), [E-CTL-TRADE-339](/kb/rules/e-ctl-trade-3/#e-ctl-trade-339), [E-CTL-TRADE-340](/kb/rules/e-ctl-trade-3/#e-ctl-trade-340), [E-CTL-TRADE-342](/kb/rules/e-ctl-trade-3/#e-ctl-trade-342), [E-CTL-TRADE-343](/kb/rules/e-ctl-trade-3/#e-ctl-trade-343), [E-CTL-TRADE-376](/kb/rules/e-ctl-trade-4/#e-ctl-trade-376) | 24.000 stock units at factor 12 keeps quantity 2 |
| TRD-R-270 | [E-CTL-TRADE-335](/kb/rules/e-ctl-trade-3/#e-ctl-trade-335), [E-CTL-TRADE-345](/kb/rules/e-ctl-trade-3/#e-ctl-trade-345) | Removing the last mapped row clears header discount |
| TRD-R-271 | [E-CTL-TRADE-327](/kb/rules/e-ctl-trade-3/#e-ctl-trade-327), [E-CTL-TRADE-332](/kb/rules/e-ctl-trade-3/#e-ctl-trade-332), [E-CTL-TRADE-333](/kb/rules/e-ctl-trade-3/#e-ctl-trade-333), [E-CTL-TRADE-336](/kb/rules/e-ctl-trade-3/#e-ctl-trade-336), [E-CTL-TRADE-337](/kb/rules/e-ctl-trade-3/#e-ctl-trade-337), [E-CTL-TRADE-338](/kb/rules/e-ctl-trade-3/#e-ctl-trade-338), [E-CTL-TRADE-346](/kb/rules/e-ctl-trade-3/#e-ctl-trade-346) | Rate 80 to 100: a 500 fixed amount becomes 400 |
| TRD-R-272 | [E-CTL-TRADE-323](/kb/rules/e-ctl-trade-3/#e-ctl-trade-323), [E-CTL-TRADE-329](/kb/rules/e-ctl-trade-3/#e-ctl-trade-329), [E-CTL-TRADE-330](/kb/rules/e-ctl-trade-3/#e-ctl-trade-330), [E-CTL-TRADE-331](/kb/rules/e-ctl-trade-3/#e-ctl-trade-331), [E-CTL-TRADE-365](/kb/rules/e-ctl-trade-4/#e-ctl-trade-365), [E-CTL-TRADE-370](/kb/rules/e-ctl-trade-4/#e-ctl-trade-370), [E-CTL-TRADE-371](/kb/rules/e-ctl-trade-4/#e-ctl-trade-371) | Manual due date moves 3 days with posting date |
| TRD-R-273 | [E-CTL-TRADE-362](/kb/rules/e-ctl-trade-4/#e-ctl-trade-362), [E-CTL-TRADE-363](/kb/rules/e-ctl-trade-4/#e-ctl-trade-363) | Quarterly from 1 April ends 30 June |
| TRD-R-274 | [E-CTL-TRADE-344](/kb/rules/e-ctl-trade-3/#e-ctl-trade-344) | Stop one day before start refused |
| TRD-R-275 | [E-CTL-TRADE-325](/kb/rules/e-ctl-trade-3/#e-ctl-trade-325), [E-CTL-TRADE-326](/kb/rules/e-ctl-trade-3/#e-ctl-trade-326), [E-CTL-TRADE-348](/kb/rules/e-ctl-trade-3/#e-ctl-trade-348), [E-CTL-TRADE-373](/kb/rules/e-ctl-trade-4/#e-ctl-trade-373), [E-CTL-TRADE-375](/kb/rules/e-ctl-trade-4/#e-ctl-trade-375) | Batch without price keeps the rate |
| TRD-R-276 | [E-CTL-TRADE-349](/kb/rules/e-ctl-trade-3/#e-ctl-trade-349), [E-CTL-TRADE-350](/kb/rules/e-ctl-trade-3/#e-ctl-trade-350), [E-CTL-TRADE-351](/kb/rules/e-ctl-trade-3/#e-ctl-trade-351), [E-CTL-TRADE-353](/kb/rules/e-ctl-trade-3/#e-ctl-trade-353), [E-CTL-TRADE-354](/kb/rules/e-ctl-trade-3/#e-ctl-trade-354), [E-CTL-TRADE-355](/kb/rules/e-ctl-trade-3/#e-ctl-trade-355), [E-CTL-TRADE-356](/kb/rules/e-ctl-trade-3/#e-ctl-trade-356), [E-CTL-TRADE-357](/kb/rules/e-ctl-trade-3/#e-ctl-trade-357) | Removing a rule removes its free row only |
| TRD-R-277 | [E-CTL-TRADE-359](/kb/rules/e-ctl-trade-3/#e-ctl-trade-359), [E-CTL-TRADE-360](/kb/rules/e-ctl-trade-3/#e-ctl-trade-360), [E-CTL-TRADE-361](/kb/rules/e-ctl-trade-3/#e-ctl-trade-361) | Two quick changes: only the last applies |
| TRD-R-278 | [E-CTL-TRADE-364](/kb/rules/e-ctl-trade-4/#e-ctl-trade-364) | Foreign order profit converted |
| TRD-R-279 | [E-CTL-TRADE-372](/kb/rules/e-ctl-trade-4/#e-ctl-trade-372) | Fully ordered agreement refused |
| TRD-R-280 | [E-CTL-TRADE-309](/kb/rules/e-ctl-trade-3/#e-ctl-trade-309), [E-CTL-TRADE-310](/kb/rules/e-ctl-trade-3/#e-ctl-trade-310), [E-CTL-TRADE-366](/kb/rules/e-ctl-trade-4/#e-ctl-trade-366) | Selected instalment already requested is not offered |
| TRD-R-281 | [E-CTL-TRADE-367](/kb/rules/e-ctl-trade-4/#e-ctl-trade-367) | Linked rows are not offered again |
| TRD-R-282 | [E-CTL-TRADE-377](/kb/rules/e-ctl-trade-4/#e-ctl-trade-377) | Delivery return selects inward |
| TRD-R-283 | [E-CTL-TRADE-378](/kb/rules/e-ctl-trade-4/#e-ctl-trade-378) | No company refused |
| TRD-R-284 | [E-CTL-TRADE-454](/kb/rules/e-ctl-trade-4/#e-ctl-trade-454) | 2 bundles of 3 boxes of 12 gives 72 |
| TRD-R-285 | [E-CTL-TRADE-390](/kb/rules/e-ctl-trade-4/#e-ctl-trade-390), [E-CTL-TRADE-391](/kb/rules/e-ctl-trade-4/#e-ctl-trade-391) | Return half the quantity returns half the freight |
| TRD-R-286 | [E-CTL-TRADE-428](/kb/rules/e-ctl-trade-4/#e-ctl-trade-428) | Row with typed serials is skipped |
| TRD-R-287 | [E-CTL-TRADE-429](/kb/rules/e-ctl-trade-4/#e-ctl-trade-429), [E-CTL-TRADE-430](/kb/rules/e-ctl-trade-4/#e-ctl-trade-430) | Two return rows do not take the same serial |
| TRD-R-288 | [E-CTL-TRADE-431](/kb/rules/e-ctl-trade-4/#e-ctl-trade-431) | Standard cost overrides the original rate |
| TRD-R-289 | [E-CTL-TRADE-403](/kb/rules/e-ctl-trade-4/#e-ctl-trade-403), [E-CTL-TRADE-404](/kb/rules/e-ctl-trade-4/#e-ctl-trade-404) | Return of half a bundle takes half of each component |
| TRD-R-290 | [E-CTL-TRADE-425](/kb/rules/e-ctl-trade-4/#e-ctl-trade-425) | Draft source refused |
| TRD-R-291 | [E-CTL-TRADE-398](/kb/rules/e-ctl-trade-4/#e-ctl-trade-398), [E-CTL-TRADE-399](/kb/rules/e-ctl-trade-4/#e-ctl-trade-399), [E-CTL-TRADE-400](/kb/rules/e-ctl-trade-4/#e-ctl-trade-400) | FIFO queue 5 at 10 and 5 at 12, request -7: 10.57 |
| TRD-R-292 | [E-CTL-TRADE-400](/kb/rules/e-ctl-trade-4/#e-ctl-trade-400) | Standalone return with no history refused |
| TRD-R-293 | [E-CTL-TRADE-401](/kb/rules/e-ctl-trade-4/#e-ctl-trade-401) | Unknown table refused |
| TRD-R-294 | [E-CTL-TRADE-413](/kb/rules/e-ctl-trade-4/#e-ctl-trade-413) | Inverse conversion used |
| TRD-R-295 | [E-CTL-TRADE-414](/kb/rules/e-ctl-trade-4/#e-ctl-trade-414) | Matching currencies share one rate |
| TRD-R-296 | [E-CTL-TRADE-407](/kb/rules/e-ctl-trade-4/#e-ctl-trade-407), [E-CTL-TRADE-415](/kb/rules/e-ctl-trade-4/#e-ctl-trade-415), [E-CTL-TRADE-451](/kb/rules/e-ctl-trade-4/#e-ctl-trade-451), [E-CTL-TRADE-452](/kb/rules/e-ctl-trade-4/#e-ctl-trade-452) | 2.5 at 0 places gives 2 under banker's and 3 under commercial |
| TRD-R-297 | [E-CTL-TRADE-408](/kb/rules/e-ctl-trade-4/#e-ctl-trade-408) | Two landed cost documents add up |
| TRD-R-298 | [E-CTL-TRADE-392](/kb/rules/e-ctl-trade-4/#e-ctl-trade-392), [E-CTL-TRADE-393](/kb/rules/e-ctl-trade-4/#e-ctl-trade-393) | Consumption at supplier warehouse on receipt |
| TRD-R-299 | [E-CTL-TRADE-394](/kb/rules/e-ctl-trade-4/#e-ctl-trade-394), [E-CTL-TRADE-395](/kb/rules/e-ctl-trade-4/#e-ctl-trade-395), [E-CTL-TRADE-396](/kb/rules/e-ctl-trade-4/#e-ctl-trade-396) | Immutable ledger reversal dated today |
| TRD-R-300 | [E-CTL-TRADE-419](/kb/rules/e-ctl-trade-4/#e-ctl-trade-419) | Posting on the closing date refused |
| TRD-R-301 | [E-CTL-TRADE-420](/kb/rules/e-ctl-trade-4/#e-ctl-trade-420) | Cancel before revaluation at the same time |
| TRD-R-302 | [E-CTL-TRADE-421](/kb/rules/e-ctl-trade-4/#e-ctl-trade-421) | Transfer carries the target dimension |
| TRD-R-303 | [E-CTL-TRADE-422](/kb/rules/e-ctl-trade-4/#e-ctl-trade-422), [E-CTL-TRADE-423](/kb/rules/e-ctl-trade-4/#e-ctl-trade-423) | Back-dated issue that breaks a later balance refused |
| TRD-R-304 | [E-CTL-TRADE-424](/kb/rules/e-ctl-trade-4/#e-ctl-trade-424) | Selling a reserved batch to another customer refused |
| TRD-R-305 | [E-CTL-TRADE-432](/kb/rules/e-ctl-trade-4/#e-ctl-trade-432) | Batch cannot go negative |
| TRD-R-306 | [E-CTL-TRADE-417](/kb/rules/e-ctl-trade-4/#e-ctl-trade-417), [E-CTL-TRADE-418](/kb/rules/e-ctl-trade-4/#e-ctl-trade-418) | Closed order leaves ordered quantity |
| TRD-R-307 | [E-CTL-TRADE-409](/kb/rules/e-ctl-trade-4/#e-ctl-trade-409), [E-CTL-TRADE-410](/kb/rules/e-ctl-trade-4/#e-ctl-trade-410) | Excluded consumed batches leave the remainder |
| TRD-R-308 | [E-CTL-TRADE-411](/kb/rules/e-ctl-trade-4/#e-ctl-trade-411), [E-CTL-TRADE-412](/kb/rules/e-ctl-trade-4/#e-ctl-trade-412) | Bundle of 9 for a row of 10 refused |
| TRD-R-309 | [E-CTL-TRADE-442](/kb/rules/e-ctl-trade-4/#e-ctl-trade-442), [E-CTL-TRADE-443](/kb/rules/e-ctl-trade-4/#e-ctl-trade-443) | Failure after reservation update rolls back |
| TRD-R-310 | [E-CTL-TRADE-444](/kb/rules/e-ctl-trade-4/#e-ctl-trade-444) | Cancel a receipt restores order progress |
| TRD-R-311 | [E-CTL-TRADE-433](/kb/rules/e-ctl-trade-4/#e-ctl-trade-433), [E-CTL-TRADE-434](/kb/rules/e-ctl-trade-4/#e-ctl-trade-434), [E-CTL-TRADE-435](/kb/rules/e-ctl-trade-4/#e-ctl-trade-435), [E-CTL-TRADE-436](/kb/rules/e-ctl-trade-4/#e-ctl-trade-436) | Excess removed oldest first |
| TRD-R-312 | [E-CTL-TRADE-437](/kb/rules/e-ctl-trade-4/#e-ctl-trade-437), [E-CTL-TRADE-438](/kb/rules/e-ctl-trade-4/#e-ctl-trade-438) | Batch expiring on posting date accepted |
| TRD-R-313 | [E-CTL-TRADE-402](/kb/rules/e-ctl-trade-4/#e-ctl-trade-402), [E-CTL-TRADE-445](/kb/rules/e-ctl-trade-4/#e-ctl-trade-445) | Return reduces the delivered pick quantity |
| TRD-R-314 | [E-CTL-TRADE-453](/kb/rules/e-ctl-trade-4/#e-ctl-trade-453) | Non-list input refused |
| TRD-R-315 | [E-CTL-TRADE-455](/kb/rules/e-ctl-trade-4/#e-ctl-trade-455), [E-CTL-TRADE-456](/kb/rules/e-ctl-trade-4/#e-ctl-trade-456), [E-CTL-TRADE-457](/kb/rules/e-ctl-trade-4/#e-ctl-trade-457), [E-CTL-TRADE-458](/kb/rules/e-ctl-trade-4/#e-ctl-trade-458) | Shipping address category wins when configured |
| TRD-R-316 | [E-CTL-TRADE-459](/kb/rules/e-ctl-trade-4/#e-ctl-trade-459), [E-CTL-TRADE-460](/kb/rules/e-ctl-trade-4/#e-ctl-trade-460) | Unlisted reason refused |
| TRD-R-317 | [E-CTL-TRADE-463](/kb/rules/e-ctl-trade-4/#e-ctl-trade-463), [E-CTL-TRADE-464](/kb/rules/e-ctl-trade-4/#e-ctl-trade-464) | Two successive 30-day terms give start plus 60 days |
| TRD-R-318 | [E-CTL-TRADE-465](/kb/rules/e-ctl-trade-4/#e-ctl-trade-465) | 30 percent of 1000.01 is 300.003 |
| TRD-R-319 | [E-CTL-TRADE-466](/kb/rules/e-ctl-trade-4/#e-ctl-trade-466) | Quote exactly stale-days old is rejected |
| TRD-R-320 | [E-CTL-TRADE-467](/kb/rules/e-ctl-trade-4/#e-ctl-trade-467) | Non-system user with no cached rate is refused |
| TRD-R-321 | [E-CTL-TRADE-468](/kb/rules/e-ctl-trade-4/#e-ctl-trade-468), [E-CTL-TRADE-469](/kb/rules/e-ctl-trade-4/#e-ctl-trade-469), [E-CTL-TRADE-470](/kb/rules/e-ctl-trade-4/#e-ctl-trade-470) | Journal advances are listed before payments |
| TRD-R-322 | [E-CTL-TRADE-484](/kb/rules/e-ctl-trade-4/#e-ctl-trade-484) | Deleted rule still clears the row link |
| TRD-R-323 | [E-CTL-TRADE-473](/kb/rules/e-ctl-trade-4/#e-ctl-trade-473) | Template rate overrides document rate |
| TRD-R-324 | [E-CTL-TRADE-476](/kb/rules/e-ctl-trade-4/#e-ctl-trade-476) | Sample 11 on quantity 10 refused |
| TRD-R-325 | [E-CTL-TRADE-500](/kb/rules/e-ctl-trade-5/#e-ctl-trade-500) | Single-company user gets it filled |
| TRD-R-326 | [E-CTL-TRADE-485](/kb/rules/e-ctl-trade-4/#e-ctl-trade-485), [E-CTL-TRADE-486](/kb/rules/e-ctl-trade-5/#e-ctl-trade-486) | Order pushes commitment over annual limit |
| TRD-R-327 | [E-CTL-TRADE-487](/kb/rules/e-ctl-trade-5/#e-ctl-trade-487) | Excess of 0.00 does not act |
| TRD-R-328 | [E-CTL-TRADE-488](/kb/rules/e-ctl-trade-5/#e-ctl-trade-488), [E-CTL-TRADE-489](/kb/rules/e-ctl-trade-5/#e-ctl-trade-489), [E-CTL-TRADE-490](/kb/rules/e-ctl-trade-5/#e-ctl-trade-490) | Month-end excess warns |
| TRD-R-329 | [E-CTL-TRADE-491](/kb/rules/e-ctl-trade-5/#e-ctl-trade-491) | Two orders each under budget cannot both pass |
| TRD-R-330 | [E-CTL-TRADE-492](/kb/rules/e-ctl-trade-5/#e-ctl-trade-492), [E-CTL-TRADE-493](/kb/rules/e-ctl-trade-5/#e-ctl-trade-493), [E-CTL-TRADE-494](/kb/rules/e-ctl-trade-5/#e-ctl-trade-494), [E-CTL-TRADE-495](/kb/rules/e-ctl-trade-5/#e-ctl-trade-495) | Serial bought at 0 is valued at 0 |
| TRD-R-331 | [E-CTL-TRADE-496](/kb/rules/e-ctl-trade-5/#e-ctl-trade-496), [E-CTL-TRADE-497](/kb/rules/e-ctl-trade-5/#e-ctl-trade-497), [E-CTL-TRADE-498](/kb/rules/e-ctl-trade-5/#e-ctl-trade-498), [E-CTL-TRADE-499](/kb/rules/e-ctl-trade-5/#e-ctl-trade-499) | Pooled batch after individual batches uses the residual |
| TRD-R-332 | [E-CTL-TRADE-503](/kb/rules/e-ctl-trade-5/#e-ctl-trade-503), [E-CTL-TRADE-504](/kb/rules/e-ctl-trade-5/#e-ctl-trade-504) | Repost of an invoice without stock refused |
| TRD-R-333 | [E-CTL-TRADE-506](/kb/rules/e-ctl-trade-5/#e-ctl-trade-506), [E-CTL-TRADE-507](/kb/rules/e-ctl-trade-5/#e-ctl-trade-507), [E-CTL-TRADE-511](/kb/rules/e-ctl-trade-5/#e-ctl-trade-511) | Factor missing gives zero units |
| TRD-R-334 | [E-CTL-TRADE-509](/kb/rules/e-ctl-trade-5/#e-ctl-trade-509) | Cancelled asset not counted |
| TRD-R-335 | [E-CTL-TRADE-517](/kb/rules/e-ctl-trade-5/#e-ctl-trade-517), [E-CTL-TRADE-518](/kb/rules/e-ctl-trade-5/#e-ctl-trade-518), [E-CTL-TRADE-519](/kb/rules/e-ctl-trade-5/#e-ctl-trade-519) | Posting on the expiry date is not expired |
| TRD-R-336 | [E-CTL-TRADE-520](/kb/rules/e-ctl-trade-5/#e-ctl-trade-520) | First reserved warehouse listed first |
