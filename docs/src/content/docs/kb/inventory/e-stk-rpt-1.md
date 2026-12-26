---
title: "Stock reports (part 1)"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 8
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (6,849 lines of logic in 70 files). **246 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Line-by-line re-read after those audits: **single pass**. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This package holds the first set of stock reports of ERPNext: batch and serial balances and traceability, ledger integrity checks, delay and trend analysis, cost of goods sold, replenishment, price and item lookups, landed cost and reservation listings. A report reads the stock ledger, documents and master data and returns rows, sometimes with a chart. It posts nothing. The single exception is the bundle repair action of one integrity report ([E-STK-RPT-1-115](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-115), [E-STK-RPT-1-116](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-116)).

Rules carry the ids used below. Who may open each report is set by role lists ([E-STK-RPT-1-044](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-044), [E-STK-RPT-1-045](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-045), [E-STK-RPT-1-046](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-046)).

## Entities

The package defines no document types of its own (the document type checklist is empty). The reports read these records, owned by other packages.

| Entity | What the reports take from it |
|---|---|
| Stock Ledger Entry | Signed quantity, running quantity and value, value difference, FIFO queue, batch and serial references, posting date-time, cancel flag ([E-STK-RPT-1-041](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-041)) |
| Serial and Batch Bundle and Serial and Batch Entry | Serial numbers, batches, quantities and rates behind a ledger row ([E-STK-RPT-1-049](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-049), [E-STK-RPT-1-120](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-120), [E-STK-RPT-1-208](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-208)) |
| Batch and Serial No | Expiry, warranty, stored quantity, source document ([E-STK-RPT-1-063](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-063), [E-STK-RPT-1-219](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-219)) |
| Bin | Current actual, projected, reserved, ordered and planned quantities ([E-STK-RPT-1-144](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-144), [E-STK-RPT-1-155](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-155), [E-STK-RPT-1-206](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-206)) |
| Item, Item Group, Warehouse | Filtering, tree expansion, valuation flags ([E-STK-RPT-1-077](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-077), [E-STK-RPT-1-145](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-145)) |
| Item Price and Price List | Current buying and selling prices ([E-STK-RPT-1-133](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-133), [E-STK-RPT-1-139](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-139), [E-STK-RPT-1-156](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-156)) |
| BOM, Product Bundle, Subcontracting BOM, Item Alternative | Component and parent relations ([E-STK-RPT-1-079](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-079), [E-STK-RPT-1-161](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-161) to [E-STK-RPT-1-170](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-170)) |
| GL Entry and Account | Account side of value checks and COGS vouchers ([E-STK-RPT-1-082](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-082), [E-STK-RPT-1-126](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-126)) |
| Stock Entry, Delivery Note, Sales Invoice, Sales Order, Purchase documents | Movement classification, delays, trends, rates ([E-STK-RPT-1-091](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-091), [E-STK-RPT-1-098](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-098), [E-STK-RPT-1-141](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-141), [E-STK-RPT-1-222](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-222)) |
| Stock Closing Entry, Stock Reservation Entry, Landed Cost Voucher | Closing balances, reservations, landed cost ([E-STK-RPT-1-070](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-070), [E-STK-RPT-1-205](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-205), [E-STK-RPT-1-185](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-185)) |

## Lifecycle and states

No report has a lifecycle. The states of source records that change what is read are these.

- Cancelled ledger rows are ignored by the balance, serial and trace calculations ([E-STK-RPT-1-048](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-048), [E-STK-RPT-1-056](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-056), [E-STK-RPT-1-242](/kb/rules/e-stk-rpt-1-3/#e-stk-rpt-1-242)).
- Most document-based reports use submitted documents only. Product Bundle lookups in Item Where Used use document status 0 ([E-STK-RPT-1-165](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-165), [E-STK-RPT-1-166](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-166), [E-STK-RPT-1-167](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-167)).
- The bundle repair sets an unlinked submitted bundle to cancelled, and a cancelled bundle still used by the ledger back to submitted. Drafts and consistent bundles are not touched ([E-STK-RPT-1-115](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-115)). Status is written directly, without document events or ledger changes ([E-STK-RPT-1-116](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-116)).

## Main flows

### Batch balance (Available Batch Report)
1. Sum quantities of rows that name a batch directly, per batch, item and warehouse ([E-STK-RPT-1-048](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-048)).
2. Add the quantities carried in bundles ([E-STK-RPT-1-049](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-049)).
3. Apply company, item, batch, date, expiry and warehouse restrictions ([E-STK-RPT-1-051](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-051), [E-STK-RPT-1-052](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-052)).
4. Drop exact zero balances and return the columns ([E-STK-RPT-1-050](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-050), [E-STK-RPT-1-047](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-047)).

### Batch history (Batch-Wise Balance History)
1. Check the size guard and dates ([E-STK-RPT-1-037](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-037), [E-STK-RPT-1-067](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-067)).
2. Load the last completed stock closing before From Date, if any ([E-STK-RPT-1-070](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-070), [E-STK-RPT-1-071](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-071)).
3. Read direct and bundled movements after it ([E-STK-RPT-1-072](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-072), [E-STK-RPT-1-073](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-073), [E-STK-RPT-1-074](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-074)).
4. Accumulate opening, in, out and balance ([E-STK-RPT-1-075](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-075)).
5. Revalue pooled batches at the warehouse rate ([E-STK-RPT-1-076](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-076), [E-STK-RPT-1-077](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-077)).
6. Round, order and show ([E-STK-RPT-1-068](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-068), [E-STK-RPT-1-069](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-069)).

Stock Reconciliation reuses this run to list batches on hand ([E-STK-RPT-1-078](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-078)).

### Available Serial No
1. Validate dates, warn about pending reposting and select serial-tracked items ([E-STK-RPT-1-053](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-053), [E-STK-RPT-1-054](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-054), [E-STK-RPT-1-055](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-055)).
2. Read the ledger entries and build the opening row ([E-STK-RPT-1-056](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-056), [E-STK-RPT-1-057](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-057)).
3. Rebuild which serial numbers were in stock before the period ([E-STK-RPT-1-058](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-058)).
4. Walk the rows, computing in, out, rate and running serial balance ([E-STK-RPT-1-059](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-059), [E-STK-RPT-1-060](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-060), [E-STK-RPT-1-061](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-061)).

### Traceability
1. Require an item, batch or serial filter and choose whether serial numbers or batches are traced ([E-STK-RPT-1-215](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-215), [E-STK-RPT-1-216](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-216), [E-STK-RPT-1-217](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-217)).
2. Load starting records and split them by the Stock Entry that produced them ([E-STK-RPT-1-219](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-219) to [E-STK-RPT-1-224](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-224)).
3. Backward: expand consumed materials recursively, sharing quantity across sources ([E-STK-RPT-1-225](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-225) to [E-STK-RPT-1-231](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-231)).
4. Forward: follow outward movements, into manufactured items where the movement is a Manufacture or Repack ([E-STK-RPT-1-232](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-232) to [E-STK-RPT-1-239](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-239)).
5. Flatten the trees to indented rows ([E-STK-RPT-1-218](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-218), [E-STK-RPT-1-240](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-240), [E-STK-RPT-1-241](/kb/rules/e-stk-rpt-1-3/#e-stk-rpt-1-241)).

### Item Where Used
1. Require an item and read permission on it ([E-STK-RPT-1-159](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-159)).
2. Collect component uses and references ([E-STK-RPT-1-040](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-040), [E-STK-RPT-1-160](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-160) to [E-STK-RPT-1-170](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-170)).
3. Remove related items the user may not read, then hide empty optional columns ([E-STK-RPT-1-160](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-160), [E-STK-RPT-1-171](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-171), [E-STK-RPT-1-172](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-172), [E-STK-RPT-1-173](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-173)).

## Calculations

| Calculation | Method | Rules |
|---|---|---|
| Net batch quantity | Bundle quantities plus unbundled direct quantities; limited to permitted warehouses | [E-STK-RPT-1-064](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-064), [E-STK-RPT-1-065](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-065) |
| Days to expiry | Expiry date minus today, blank without expiry | [E-STK-RPT-1-066](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-066) |
| Pooled batch value | Balance quantity times latest warehouse valuation rate | [E-STK-RPT-1-076](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-076), [E-STK-RPT-1-077](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-077) |
| In/out rate | Value difference over quantity, rounded to system precision | [E-STK-RPT-1-059](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-059) |
| Delay days | Posting date minus promised date; line date or order header date | [E-STK-RPT-1-093](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-093), [E-STK-RPT-1-094](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-094), [E-STK-RPT-1-095](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-095) |
| Trends | Period buckets of 1, 3, 6 or 12 months summing stock quantity and company currency net amount | [E-STK-RPT-1-099](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-099) to [E-STK-RPT-1-101](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-101), [E-STK-RPT-1-202](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-202) |
| COGS by item group | Negated value differences of rows booked to the expense account, rolled up the tree | [E-STK-RPT-1-081](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-081) to [E-STK-RPT-1-089](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-089) |
| FIFO consistency | Running quantity and value against the stored queue; tolerances 0.001 and 0.1 | [E-STK-RPT-1-105](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-105), [E-STK-RPT-1-106](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-106), [E-STK-RPT-1-107](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-107) |
| Running balance check | Sum of movements, reset by reconciliations, against stored balance | [E-STK-RPT-1-110](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-110), [E-STK-RPT-1-111](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-111) |
| Serial valuation check | Per serial running quantity and value; zero quantity with value, or negative quantity, is wrong | [E-STK-RPT-1-121](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-121), [E-STK-RPT-1-122](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-122), [E-STK-RPT-1-123](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-123) |
| Account against stock value | Difference over 0.1 finds the start date; then each row's value is re-derived | [E-STK-RPT-1-125](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-125), [E-STK-RPT-1-126](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-126), [E-STK-RPT-1-129](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-129), [E-STK-RPT-1-130](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-130) |
| Negative batch | First balance below zero per warehouse and batch | [E-STK-RPT-1-189](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-189), [E-STK-RPT-1-190](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-190), [E-STK-RPT-1-191](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-191) |
| Buildable bundles | Smallest component balance over required quantity, rounded down | [E-STK-RPT-1-195](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-195), [E-STK-RPT-1-196](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-196), [E-STK-RPT-1-198](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-198), [E-STK-RPT-1-199](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-199) |
| Reorder level | Rounded daily outgoing times lead time plus safety stock | [E-STK-RPT-1-180](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-180), [E-STK-RPT-1-182](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-182), [E-STK-RPT-1-183](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-183) |
| Item price figures | Last purchase rate, BOM unit rate, quantity-weighted valuation rate | [E-STK-RPT-1-141](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-141), [E-STK-RPT-1-142](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-142), [E-STK-RPT-1-143](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-143) |
| Variant figures | Stock, planned, open orders and average list prices | [E-STK-RPT-1-150](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-150), [E-STK-RPT-1-151](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-151), [E-STK-RPT-1-154](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-154), [E-STK-RPT-1-155](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-155), [E-STK-RPT-1-156](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-156) |
| Free to reserve | Bin actual quantity minus reserved stock | [E-STK-RPT-1-043](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-043), [E-STK-RPT-1-206](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-206) |

## Ledger postings

| Ledger | Effect | Rules |
|---|---|---|
| Stock and general | None. No report creates or changes a ledger entry. | [E-STK-RPT-1-116](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-116) |
| Bundle status | Repair action writes document status on bundles and their entry rows only | [E-STK-RPT-1-115](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-115), [E-STK-RPT-1-116](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-116) |

## Validations by document

The package has no documents, so validations apply to report runs and callable methods.

| Report or method | Refusal or requirement | Rules |
|---|---|---|
| Batch-Wise Balance History | Narrowing filter on large ledgers; both dates, in order | [E-STK-RPT-1-037](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-037), [E-STK-RPT-1-067](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-067) |
| Available Serial No | From Date not after To Date | [E-STK-RPT-1-053](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-053) |
| Batch Item Expiry Status | Date order, filters and both dates present | [E-STK-RPT-1-062](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-062) |
| COGS By Item Group | Dates required and in order | [E-STK-RPT-1-081](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-081) |
| Delayed Item and Delayed Order | Date order | [E-STK-RPT-1-090](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-090), [E-STK-RPT-1-094](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-094) |
| Delivery Note and Purchase Receipt Trends | Required filters, fiscal year exists, Group By differs from Based On | [E-STK-RPT-1-097](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-097), [E-STK-RPT-1-200](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-200) |
| FIFO comparison | Date order; warehouse, item or item group required | [E-STK-RPT-1-103](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-103) |
| Bundle repair | POST only, write permission | [E-STK-RPT-1-115](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-115) |
| Serial Valuation check | Date order | [E-STK-RPT-1-117](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-117) |
| Stock Value check | Perpetual inventory and a stock account | [E-STK-RPT-1-124](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-124) |
| Item Price Stock | Read permission on Item Price | [E-STK-RPT-1-132](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-132) |
| Item Where Used | Read permission on the item | [E-STK-RPT-1-159](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-159) |
| Item Wise Consumption | Date order | [E-STK-RPT-1-174](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-174) |
| Reorder level | From Date not after To Date; ledger queries need both dates | [E-STK-RPT-1-180](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-180), [E-STK-RPT-1-184](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-184) |
| Landed Cost Report | Date order | [E-STK-RPT-1-185](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-185) |
| Reserved Stock | Company and both dates, in order | [E-STK-RPT-1-204](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-204) |
| Serial and Batch Summary | Date order | [E-STK-RPT-1-208](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-208) |
| Serial and batch pickers | Scope and read permission | [E-STK-RPT-1-212](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-212) |
| Traceability | At least one of item, batch, serial | [E-STK-RPT-1-215](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-215) |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Stock Settings `do_not_use_batchwise_valuation` | With Moving Average, pools batch value for non-serial items | [E-STK-RPT-1-076](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-076), [E-STK-RPT-1-077](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-077) |
| Item `use_serial_no_wise_valuation` | Off means a serial item is pooled; also selects FIFO queue checks | [E-STK-RPT-1-077](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-077), [E-STK-RPT-1-105](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-105) |
| Batch `use_batchwise_valuation` | Excludes the batch from the FIFO queue check | [E-STK-RPT-1-105](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-105), [E-STK-RPT-1-107](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-107) |
| System precision `float_precision` | Rounding of rates, balances and comparisons; fallbacks differ by report (0, 2 or 3) | [E-STK-RPT-1-059](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-059), [E-STK-RPT-1-068](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-068), [E-STK-RPT-1-109](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-109), [E-STK-RPT-1-180](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-180), [E-STK-RPT-1-189](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-189) |
| Default `currency_precision` or number format | Rounding in Item Prices | [E-STK-RPT-1-136](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-136), [E-STK-RPT-1-137](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-137) |
| Default `link_field_results_limit` | Size of multi-select suggestion lists, 10 if unset | [E-STK-RPT-1-005](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-005) |
| Accounts Settings `ignore_is_opening_check_for_reporting` | Which opening entries the COGS voucher query picks up | [E-STK-RPT-1-082](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-082) |
| Company `enable_perpetual_inventory` | Must be on for the stock value check | [E-STK-RPT-1-124](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-124) |
| Company `default_expense_account` | The COGS account | [E-STK-RPT-1-081](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-081) |
| Company `default_currency` | Currency of trends and variant report | [E-STK-RPT-1-100](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-100), [E-STK-RPT-1-157](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-157) |
| User permissions and Item company restrictions | Narrow many reports | [E-STK-RPT-1-063](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-063), [E-STK-RPT-1-064](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-064), [E-STK-RPT-1-080](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-080), [E-STK-RPT-1-155](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-155), [E-STK-RPT-1-160](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-160) |

## Scheduled and background work

None. No event wiring in the application points into these reports. Valuation reposting, which runs elsewhere, only triggers a warning ([E-STK-RPT-1-054](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-054)).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `fix_sabb_entries` | Repair selected bundle entries | [E-STK-RPT-1-018](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-018), [E-STK-RPT-1-115](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-115), [E-STK-RPT-1-116](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-116) |
| `get_voucher_type` | Voucher type choices for the summary | [E-STK-RPT-1-033](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-033), [E-STK-RPT-1-211](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-211) |
| `get_serial_nos` | Serial number picker | [E-STK-RPT-1-033](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-033), [E-STK-RPT-1-212](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-212), [E-STK-RPT-1-213](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-213) |
| `get_batch_nos` | Batch picker | [E-STK-RPT-1-033](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-033), [E-STK-RPT-1-212](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-212), [E-STK-RPT-1-214](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-214) |

The filter forms also call server helpers for inventory dimensions ([E-STK-RPT-1-004](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-004)) and the current fiscal year ([E-STK-RPT-1-006](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-006)).

## India-specific behaviour

None found in this package.

## Reports

### Batch, serial and traceability

| Report | Question answered | Filters and behaviour | Figures and columns |
|---|---|---|---|
| Available Batch Report | Balance per batch on a date | [E-STK-RPT-1-001](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-001), [E-STK-RPT-1-051](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-051), [E-STK-RPT-1-052](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-052) | [E-STK-RPT-1-047](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-047) to [E-STK-RPT-1-050](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-050) |
| Available Serial No | Which serial numbers are in stock and how they moved | [E-STK-RPT-1-002](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-002), [E-STK-RPT-1-004](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-004), [E-STK-RPT-1-056](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-056) | [E-STK-RPT-1-003](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-003), [E-STK-RPT-1-057](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-057) to [E-STK-RPT-1-061](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-061) |
| Batch Item Expiry Status | Which batches expire in a range | [E-STK-RPT-1-007](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-007), [E-STK-RPT-1-062](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-062) | [E-STK-RPT-1-063](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-063), [E-STK-RPT-1-064](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-064), [E-STK-RPT-1-066](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-066) |
| Batch-Wise Balance History | Opening, in, out and balance per batch | [E-STK-RPT-1-008](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-008), [E-STK-RPT-1-037](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-037), [E-STK-RPT-1-067](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-067) | [E-STK-RPT-1-009](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-009), [E-STK-RPT-1-068](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-068), [E-STK-RPT-1-069](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-069), [E-STK-RPT-1-075](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-075) |
| Incorrect Serial and Batch Bundle | Orphaned or wrongly cancelled bundles | [E-STK-RPT-1-018](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-018) | [E-STK-RPT-1-112](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-112), [E-STK-RPT-1-113](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-113), [E-STK-RPT-1-114](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-114) |
| Incorrect Serial No Valuation | Serial numbers whose value does not net out | [E-STK-RPT-1-019](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-019), [E-STK-RPT-1-117](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-117) to [E-STK-RPT-1-119](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-119) | [E-STK-RPT-1-120](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-120) to [E-STK-RPT-1-123](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-123) |
| Negative Batch Report | Where a batch ever went below zero (12 years back) | [E-STK-RPT-1-027](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-027), [E-STK-RPT-1-192](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-192), [E-STK-RPT-1-193](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-193) | [E-STK-RPT-1-189](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-189) to [E-STK-RPT-1-191](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-191) |
| Serial and Batch Summary | Bundle entries by voucher | [E-STK-RPT-1-033](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-033), [E-STK-RPT-1-208](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-208), [E-STK-RPT-1-209](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-209) | [E-STK-RPT-1-210](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-210) |
| Serial No and Batch Traceability | Where a batch or serial came from and went | [E-STK-RPT-1-034](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-034), [E-STK-RPT-1-215](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-215) | [E-STK-RPT-1-035](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-035), [E-STK-RPT-1-240](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-240), [E-STK-RPT-1-241](/kb/rules/e-stk-rpt-1-3/#e-stk-rpt-1-241) |
| Serial No Ledger | History of each serial number of an item | [E-STK-RPT-1-036](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-036), [E-STK-RPT-1-242](/kb/rules/e-stk-rpt-1-3/#e-stk-rpt-1-242) | [E-STK-RPT-1-042](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-042), [E-STK-RPT-1-243](/kb/rules/e-stk-rpt-1-3/#e-stk-rpt-1-243) to [E-STK-RPT-1-246](/kb/rules/e-stk-rpt-1-3/#e-stk-rpt-1-246) |

### Integrity checks

| Report | Question answered | Filters | Figures |
|---|---|---|---|
| FIFO Queue vs Qty After Transaction Comparison | First entry where the FIFO queue disagrees with balance | [E-STK-RPT-1-015](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-015), [E-STK-RPT-1-103](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-103), [E-STK-RPT-1-104](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-104) | [E-STK-RPT-1-016](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-016), [E-STK-RPT-1-041](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-041), [E-STK-RPT-1-105](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-105) to [E-STK-RPT-1-107](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-107) |
| Incorrect Balance Qty After Transaction | First entry with a wrong running quantity | [E-STK-RPT-1-017](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-017), [E-STK-RPT-1-108](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-108) | [E-STK-RPT-1-109](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-109) to [E-STK-RPT-1-111](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-111) |
| Incorrect Stock Value Report | Entries whose stock value breaks the running value of a stock account | [E-STK-RPT-1-020](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-020), [E-STK-RPT-1-124](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-124), [E-STK-RPT-1-125](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-125) | [E-STK-RPT-1-126](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-126) to [E-STK-RPT-1-130](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-130) |

### Sales, purchase and cost

| Report | Question answered | Filters | Figures |
|---|---|---|---|
| COGS By Item Group | Cost of goods sold per item group | [E-STK-RPT-1-011](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-011), [E-STK-RPT-1-081](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-081) | [E-STK-RPT-1-038](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-038), [E-STK-RPT-1-082](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-082) to [E-STK-RPT-1-089](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-089) |
| Delayed Item Report | Which delivered lines were late | [E-STK-RPT-1-012](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-012), [E-STK-RPT-1-091](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-091), [E-STK-RPT-1-092](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-092) | [E-STK-RPT-1-090](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-090), [E-STK-RPT-1-093](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-093) |
| Delayed Order Report | Which orders were delivered late | [E-STK-RPT-1-012](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-012), [E-STK-RPT-1-094](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-094) | [E-STK-RPT-1-095](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-095), [E-STK-RPT-1-096](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-096) |
| Delivery Note Trends | Deliveries by period | [E-STK-RPT-1-013](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-013), [E-STK-RPT-1-097](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-097), [E-STK-RPT-1-098](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-098) | [E-STK-RPT-1-099](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-099) to [E-STK-RPT-1-102](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-102) |
| Purchase Receipt Trends | Receipts by period | [E-STK-RPT-1-014](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-014), [E-STK-RPT-1-200](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-200), [E-STK-RPT-1-201](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-201) | [E-STK-RPT-1-202](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-202), [E-STK-RPT-1-203](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-203) |
| Landed Cost Report | Charges allocated to receipts | [E-STK-RPT-1-026](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-026), [E-STK-RPT-1-185](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-185) | [E-STK-RPT-1-186](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-186) to [E-STK-RPT-1-188](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-188) |

### Items, stock planning and reservations

| Report | Question answered | Filters | Figures |
|---|---|---|---|
| BOM Search | Which BOMs or bundles contain all chosen items | [E-STK-RPT-1-010](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-010), [E-STK-RPT-1-080](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-080) | [E-STK-RPT-1-079](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-079) |
| Item Balance (Simple) | Bin quantity of every item | none | [E-STK-RPT-1-131](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-131) |
| Item Price Stock | Current price beside stock | [E-STK-RPT-1-021](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-021), [E-STK-RPT-1-132](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-132) | [E-STK-RPT-1-133](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-133) to [E-STK-RPT-1-135](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-135) |
| Item Prices | All current prices and cost rates per item | [E-STK-RPT-1-021](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-021), [E-STK-RPT-1-138](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-138) | [E-STK-RPT-1-136](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-136) to [E-STK-RPT-1-143](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-143) |
| Item Shortage Report | Where projected quantity is negative | [E-STK-RPT-1-022](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-022), [E-STK-RPT-1-145](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-145) | [E-STK-RPT-1-144](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-144), [E-STK-RPT-1-146](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-146), [E-STK-RPT-1-147](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-147) |
| Items To Be Requested | Negative projected items needing a request | none | [E-STK-RPT-1-179](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-179) |
| Item Variant Details | Stock, orders and prices per variant | [E-STK-RPT-1-023](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-023), [E-STK-RPT-1-148](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-148), [E-STK-RPT-1-153](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-153) | [E-STK-RPT-1-149](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-149) to [E-STK-RPT-1-158](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-158) |
| Item Where Used | Where an item is used and what refers to it | [E-STK-RPT-1-021](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-021), [E-STK-RPT-1-159](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-159) | [E-STK-RPT-1-160](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-160) to [E-STK-RPT-1-173](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-173) |
| Item Wise Consumption | Consumed and delivered per item | [E-STK-RPT-1-024](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-024), [E-STK-RPT-1-174](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-174) | [E-STK-RPT-1-039](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-039), [E-STK-RPT-1-175](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-175) to [E-STK-RPT-1-178](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-178) |
| Itemwise Recommended Reorder Level | Suggested reorder level | [E-STK-RPT-1-025](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-025), [E-STK-RPT-1-181](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-181) | [E-STK-RPT-1-180](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-180) to [E-STK-RPT-1-184](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-184) |
| Product Bundle Balance | How many bundles stock can build | [E-STK-RPT-1-028](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-028), [E-STK-RPT-1-197](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-197) | [E-STK-RPT-1-029](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-029), [E-STK-RPT-1-194](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-194) to [E-STK-RPT-1-199](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-199) |
| Reserved Stock | Reservations and their delivery | [E-STK-RPT-1-030](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-030), [E-STK-RPT-1-031](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-031), [E-STK-RPT-1-204](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-204), [E-STK-RPT-1-205](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-205) | [E-STK-RPT-1-032](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-032), [E-STK-RPT-1-043](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-043), [E-STK-RPT-1-206](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-206), [E-STK-RPT-1-207](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-207) |

### Reports defined only by a report definition file

These have no logic of their own in the package. Apart from their access roles ([E-STK-RPT-1-044](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-044), [E-STK-RPT-1-045](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-045)) no rule covers them; the descriptions come from reading the definition files and are not verified by citations.

| Report | What it lists |
|---|---|
| Item-wise Price List Rate | Item Price records with price list, item, brand and rate, oldest modification first |
| Serial No Status | Serial No records with status, warehouse, item and reference document, by serial number descending |
| Serial No Warranty Expiry | Delivered serial numbers ordered by warranty expiry date |
| Serial No Service Contract Expiry | Delivered serial numbers with a service contract expiry date, earliest first |
| Material Requests for which Supplier Quotations are not created | Lines of submitted, not stopped Purchase requests with no submitted supplier quotation line |
| Requested Items To Be Transferred | Lines of submitted, not stopped transfer or issue requests where ordered quantity is below stock quantity, with the remainder |

## Porting notes

Framework assumptions:
- Trees (warehouses, item groups) are nested sets with left and right bounds ([E-STK-RPT-1-052](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-052), [E-STK-RPT-1-074](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-074), [E-STK-RPT-1-086](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-086)).
- Some queries respect record permissions and others do not; decide this per report ([E-STK-RPT-1-083](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-083), [E-STK-RPT-1-092](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-092), [E-STK-RPT-1-171](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-171), [E-STK-RPT-1-209](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-209)).
- Filter pickers and highlighting live only in the browser ([E-STK-RPT-1-001](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-001) to [E-STK-RPT-1-036](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-036)). Some filters are optional in the form although the server or its helpers need them ([E-STK-RPT-1-180](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-180), [E-STK-RPT-1-184](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-184)).
- The COGS filter form marks fields with a different property than other reports ([E-STK-RPT-1-011](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-011)).

Behaviour that looks like a defect. Confirm before reproducing it:
- After a stock closing, direct and bundled batch rows use different lower bounds, so the closing date may be counted twice for direct rows ([E-STK-RPT-1-072](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-072), [E-STK-RPT-1-073](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-073)).
- The COGS parent roll-up never removes finished sums from its stack, so intermediate totals on uneven trees can be wrong ([E-STK-RPT-1-088](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-088)).
- Both trend charts remove the total row only after cutting to 10 rows ([E-STK-RPT-1-102](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-102), [E-STK-RPT-1-203](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-203)).
- Serial and Batch pickers read only one matching bundle of the named vouchers ([E-STK-RPT-1-213](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-213), [E-STK-RPT-1-214](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-214)).
- The Serial and Batch Summary applies no record permission filtering to its rows ([E-STK-RPT-1-209](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-209)).
- A price flagged both buying and selling appears only as buying in Item Prices, but on both sides in Item Price Stock ([E-STK-RPT-1-134](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-134), [E-STK-RPT-1-139](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-139)).

Performance and concurrency:
- Batch-Wise Balance History refuses unfiltered runs on large ledgers ([E-STK-RPT-1-037](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-037)) and loads details of every item ([E-STK-RPT-1-069](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-069)).
- The negative batch report runs one ledger report per warehouse and batch pair ([E-STK-RPT-1-189](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-189)).
- The serial valuation and balance checks read the whole history ([E-STK-RPT-1-108](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-108), [E-STK-RPT-1-118](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-118)).
- The stock value search for a start date steps one day at a time ([E-STK-RPT-1-125](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-125)).
- Reports can read values that a pending reposting is still changing ([E-STK-RPT-1-054](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-054)).

## Open questions

- Behaviour of the batch picker with no item chosen ([E-STK-RPT-1-008](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-008)).
- Whether the COGS filters' mandatory flag is enforced by the form ([E-STK-RPT-1-011](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-011)).
- Whether a ledger row can carry both a batch number and a bundle, which would double count ([E-STK-RPT-1-049](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-049)).
- Whether counting the closing date twice for direct batch rows is intended ([E-STK-RPT-1-072](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-072)).
- How COGS rows match when the company has no default expense account ([E-STK-RPT-1-082](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-082)).
- Whether to reproduce the COGS roll-up or sum true subtrees ([E-STK-RPT-1-088](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-088)).
- The delay result for a missing order line or delivery date ([E-STK-RPT-1-093](/kb/rules/e-stk-rpt-1-1/#e-stk-rpt-1-093)).
- The full fallback order of the warehouse account helper ([E-STK-RPT-1-128](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-128)).
- The day count when a reorder report date is missing ([E-STK-RPT-1-180](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-180)).
- Batch components are looked up in the Serial No master while tracing serial numbers, then fall back to bundle history ([E-STK-RPT-1-228](/kb/rules/e-stk-rpt-1-2/#e-stk-rpt-1-228)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-stk-rpt-1-1/) | E-STK-RPT-1-001 to E-STK-RPT-1-120 |
| [Part 2](/kb/rules/e-stk-rpt-1-2/) | E-STK-RPT-1-121 to E-STK-RPT-1-240 |
| [Part 3](/kb/rules/e-stk-rpt-1-3/) | E-STK-RPT-1-241 to E-STK-RPT-1-246 |
