---
title: "Stock reports (part 2)"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 9
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (7,455 lines of logic in 31 files). **312 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Line-by-line re-read after those audits: **single pass**. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This package covers the second set of ERPNext stock reports: stock ageing, analytics, balance and ledger; warehouse and item balance views; projected quantity; and the comparison reports that find and repair disagreements between stock ledger, general ledger, batches, serial numbers and valuation. Most reports only read. Several also offer repair actions that queue reposting, cancel stale ledger rows, rewrite batch quantities or serial number status, or draft an Adjustment Entry.

Who may open each report is set by role lists ([E-STK-RPT-2-052](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-052), [E-STK-RPT-2-053](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-053)). Some definitions add a total row or run in the background ([E-STK-RPT-2-054](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-054)).

## Entities

The package defines no document types of its own (the document type checklist is empty).

| Entity | Role in these reports |
|---|---|
| Stock Ledger Entry | Source of quantity, value, rate and queue history ([E-STK-RPT-2-043](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-043), [E-STK-RPT-2-093](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-093), [E-STK-RPT-2-191](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-191)) |
| Serial and Batch Bundle and its entries | Serial and batch detail of a ledger row ([E-STK-RPT-2-078](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-078), [E-STK-RPT-2-179](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-179), [E-STK-RPT-2-267](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-267)) |
| Stock Closing Entry and balance rows | Opening state for ageing and Stock Balance ([E-STK-RPT-2-068](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-068), [E-STK-RPT-2-126](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-126)) |
| Stock Reconciliation | Resets balances, revalues, records adjustments ([E-STK-RPT-2-077](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-077), [E-STK-RPT-2-138](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-138), [E-STK-RPT-2-287](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-287)) |
| Bin | Current quantities and reservations ([E-STK-RPT-2-247](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-247), [E-STK-RPT-2-290](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-290)) |
| GL Entry, Account | Account side of the value comparison ([E-STK-RPT-2-113](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-113)) |
| Repost Item Valuation | Created by repair actions and checked for pending work ([E-STK-RPT-2-279](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-279), [E-STK-RPT-2-285](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-285)) |
| Batch, Serial No | Stored quantity and status compared with the ledger ([E-STK-RPT-2-252](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-252), [E-STK-RPT-2-258](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-258)) |
| Item, Item Group, Brand, Warehouse, Company, User Permission | Filtering, trees and access ([E-STK-RPT-2-095](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-095), [E-STK-RPT-2-203](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-203), [E-STK-RPT-2-211](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-211)) |
| POS Invoice, Stock Reservation Entry, Item Reorder | Extra quantities and thresholds ([E-STK-RPT-2-243](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-243), [E-STK-RPT-2-147](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-147), [E-STK-RPT-2-244](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-244)) |

## Lifecycle and states

The reports have no lifecycle of their own. State changes happen only through repair actions.

| Object | Change | Rules |
|---|---|---|
| Ledger rows of cancelled vouchers | Active to cancelled, without reversing rows | [E-STK-RPT-2-220](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-220) |
| Their bundles | Cancelled by direct update and unlinked | [E-STK-RPT-2-221](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-221), [E-STK-RPT-2-222](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-222) |
| Repost Item Valuation | Created and submitted | [E-STK-RPT-2-115](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-115), [E-STK-RPT-2-117](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-117), [E-STK-RPT-2-223](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-223), [E-STK-RPT-2-233](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-233), [E-STK-RPT-2-285](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-285) |
| Stock Reconciliation | Draft Adjustment Entry saved | [E-STK-RPT-2-287](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-287) |
| Serial No | Status and warehouse rewritten from the last movement | [E-STK-RPT-2-261](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-261), [E-STK-RPT-2-264](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-264) |
| Batch | Stored quantity overwritten | [E-STK-RPT-2-253](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-253) |

## Main flows

### Stock Ageing
1. Read the age ranges and filters ([E-STK-RPT-2-055](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-055), [E-STK-RPT-2-056](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-056)).
2. Load the closing state if allowed, then replay ledger entries ([E-STK-RPT-2-067](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-067) to [E-STK-RPT-2-071](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-071), [E-STK-RPT-2-093](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-093) to [E-STK-RPT-2-096](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-096)).
3. For each entry, add receipts to the age queue or consume it for issues ([E-STK-RPT-2-074](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-074) to [E-STK-RPT-2-092](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-092)).
4. Re-price moving average and batch slots, then merge warehouses ([E-STK-RPT-2-064](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-064), [E-STK-RPT-2-065](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-065), [E-STK-RPT-2-072](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-072), [E-STK-RPT-2-073](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-073)).
5. Build rows, buckets and chart ([E-STK-RPT-2-057](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-057) to [E-STK-RPT-2-062](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-062)).

### Stock Balance
1. Check dates, choose closing balance and load opening rows ([E-STK-RPT-2-122](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-122), [E-STK-RPT-2-125](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-125) to [E-STK-RPT-2-127](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-127)).
2. Read and accumulate the ledger ([E-STK-RPT-2-128](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-128) to [E-STK-RPT-2-145](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-145)).
3. Add ageing, variant and reservation figures, drop empty rows and add unit columns ([E-STK-RPT-2-146](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-146) to [E-STK-RPT-2-156](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-156)).
4. The snapshot variant does the same from a synced copy ([E-STK-RPT-2-047](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-047) to [E-STK-RPT-2-051](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-051), [E-STK-RPT-2-157](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-157) to [E-STK-RPT-2-175](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-175)).

### Stock Ledger
1. Check dates, select items and apply warehouse permissions ([E-STK-RPT-2-176](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-176), [E-STK-RPT-2-194](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-194), [E-STK-RPT-2-202](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-202)).
2. Build one opening row: batch, dimension or plain ([E-STK-RPT-2-177](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-177), [E-STK-RPT-2-197](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-197) to [E-STK-RPT-2-201](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-201), [E-STK-RPT-2-206](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-206) to [E-STK-RPT-2-208](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-208)).
3. List ledger rows and maintain running figures ([E-STK-RPT-2-178](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-178) to [E-STK-RPT-2-187](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-187), [E-STK-RPT-2-191](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-191), [E-STK-RPT-2-192](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-192)).
4. Add included-unit columns ([E-STK-RPT-2-188](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-188), [E-STK-RPT-2-189](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-189)).

### Repairing differences
1. A comparison report finds the rows ([E-STK-RPT-2-110](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-110), [E-STK-RPT-2-226](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-226) to [E-STK-RPT-2-231](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-231), [E-STK-RPT-2-237](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-237), [E-STK-RPT-2-275](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-275)).
2. The user ticks rows and confirms ([E-STK-RPT-2-006](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-006), [E-STK-RPT-2-023](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-023), [E-STK-RPT-2-025](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-025), [E-STK-RPT-2-033](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-033), [E-STK-RPT-2-218](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-218)).
3. The server method reposts, cancels, updates or drafts an adjustment ([E-STK-RPT-2-114](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-114) to [E-STK-RPT-2-121](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-121), [E-STK-RPT-2-217](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-217) to [E-STK-RPT-2-223](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-223), [E-STK-RPT-2-233](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-233), [E-STK-RPT-2-253](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-253), [E-STK-RPT-2-259](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-259) to [E-STK-RPT-2-268](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-268), [E-STK-RPT-2-280](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-280) to [E-STK-RPT-2-287](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-287)).

## Calculations

| Calculation | Method | Rules |
|---|---|---|
| Average age | Quantity-weighted days to the To Date, 2 decimals | [E-STK-RPT-2-059](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-059), [E-STK-RPT-2-301](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-301) |
| Age buckets | First limit at or above the age, else last open bucket | [E-STK-RPT-2-060](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-060), [E-STK-RPT-2-061](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-061) |
| Queue consumption | FIFO from the head, LIFO from the tail; returns match equal unit value within 0.01 | [E-STK-RPT-2-085](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-085) to [E-STK-RPT-2-088](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-088) |
| Transfers keep age | Receipt takes back the slots issued by the same voucher | [E-STK-RPT-2-081](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-081), [E-STK-RPT-2-089](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-089) to [E-STK-RPT-2-091](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-091) |
| Period balances | Weekly, monthly, quarterly or yearly balances carried forward | [E-STK-RPT-2-099](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-099) to [E-STK-RPT-2-104](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-104) |
| Opening, in, out, balance | Before From Date is opening; reconciliation movement is the balance change | [E-STK-RPT-2-138](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-138) to [E-STK-RPT-2-140](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-140), [E-STK-RPT-2-298](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-298) |
| Pool rate | Latest valuation rate times quantity for pooled items, plus stranded value | [E-STK-RPT-2-141](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-141) to [E-STK-RPT-2-145](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-145) |
| Running ledger figures | Seeded from the opening row; separate totals for batch and dimensions | [E-STK-RPT-2-178](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-178), [E-STK-RPT-2-182](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-182) to [E-STK-RPT-2-184](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-184) |
| Stock against account value | Difference over 0.1 per voucher; vouchers only in the general ledger have no threshold | [E-STK-RPT-2-110](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-110) to [E-STK-RPT-2-113](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-113) |
| Invariant check | Expected running quantity and value and queue totals, compared at set precisions | [E-STK-RPT-2-226](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-226) to [E-STK-RPT-2-231](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-231) |
| Variance | First faulty row per item and warehouse, by valuation method | [E-STK-RPT-2-237](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-237) to [E-STK-RPT-2-240](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-240) |
| Expected valuation comparison | Ledger minus replayed expected figures, with a tolerance | [E-STK-RPT-2-044](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-044), [E-STK-RPT-2-045](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-045), [E-STK-RPT-2-271](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-271) to [E-STK-RPT-2-277](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-277) |
| Projected quantity | Bin projected less POS reservations; shortage against reorder level | [E-STK-RPT-2-243](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-243), [E-STK-RPT-2-244](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-244) |
| Unit conversion | Quantities divided and rates multiplied by the factor | [E-STK-RPT-2-150](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-150) to [E-STK-RPT-2-152](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-152), [E-STK-RPT-2-188](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-188), [E-STK-RPT-2-246](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-246) |
| Warehouse tree balance | Child value added into parents | [E-STK-RPT-2-306](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-306), [E-STK-RPT-2-309](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-309) |

## Ledger postings

No report writes general ledger entries itself. Reposting documents created here are processed by other packages.

| Ledger | Effect | Undo | Rules |
|---|---|---|---|
| Stock | Active rows of a cancelled voucher are flagged cancelled; no amounts are written | None in this method | [E-STK-RPT-2-217](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-217), [E-STK-RPT-2-220](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-220) |
| Stock and general (indirect) | Repost Item Valuation records are submitted | Owned by the reposting package | [E-STK-RPT-2-114](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-114) to [E-STK-RPT-2-117](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-117), [E-STK-RPT-2-223](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-223), [E-STK-RPT-2-233](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-233), [E-STK-RPT-2-285](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-285) |
| Stock (indirect) | A draft Adjustment Entry is prepared; nothing posts until it is submitted | Delete or edit the draft | [E-STK-RPT-2-287](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-287) |

## Validations by document

The package has no documents; these are the checks on reports and methods.

| Report or method | Refusal or requirement | Rules |
|---|---|---|
| Stock Analytics, Stock Balance, Stock Ledger | From Date not after To Date | [E-STK-RPT-2-097](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-097), [E-STK-RPT-2-122](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-122), [E-STK-RPT-2-176](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-176) |
| Value comparison | Perpetual inventory; an account filter needs mapped warehouses | [E-STK-RPT-2-109](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-109), [E-STK-RPT-2-112](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-112) |
| Value comparison buttons | At least one ticked row | [E-STK-RPT-2-008](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-008) |
| GL-only reposting | Accounts Manager, rows given, no closed period | [E-STK-RPT-2-116](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-116), [E-STK-RPT-2-118](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-118), [E-STK-RPT-2-119](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-119) |
| Snapshot Stock Balance | No ageing data; a completed sync | [E-STK-RPT-2-158](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-158) |
| Cancelled voucher report and repair | Date order, company, company permission, role, record permissions | [E-STK-RPT-2-209](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-209), [E-STK-RPT-2-210](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-210), [E-STK-RPT-2-217](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-217), [E-STK-RPT-2-219](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-219) |
| Balance and age report | Date order; item or warehouse filter on large ledgers (over 500000) | [E-STK-RPT-2-294](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-294) |
| Batch quantity update | Write permission on Batch | [E-STK-RPT-2-253](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-253) |
| Serial count and sync | Warehouse belongs to company; permission, existing warehouse and item | [E-STK-RPT-2-255](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-255), [E-STK-RPT-2-259](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-259) |
| Valuation comparison | Date order, company and permission | [E-STK-RPT-2-270](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-270) |
| Reposting and adjustment from comparison | Entries given, create or submit permission, POST | [E-STK-RPT-2-280](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-280), [E-STK-RPT-2-283](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-283), [E-STK-RPT-2-285](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-285), [E-STK-RPT-2-286](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-286) |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| `float_precision` | Rounding and zero tests; default 3 where unset in Stock Balance | [E-STK-RPT-2-057](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-057), [E-STK-RPT-2-060](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-060), [E-STK-RPT-2-123](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-123), [E-STK-RPT-2-230](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-230), [E-STK-RPT-2-298](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-298) |
| Stock valuation method (item, company, Stock Settings) | Chooses ageing re-pricing and which checks apply | [E-STK-RPT-2-072](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-072), [E-STK-RPT-2-080](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-080), [E-STK-RPT-2-228](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-228), [E-STK-RPT-2-239](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-239) |
| Batch `use_batchwise_valuation` and Stock Settings batch-wise switch | Per batch or pooled value | [E-STK-RPT-2-073](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-073), [E-STK-RPT-2-144](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-144) |
| `apply_strict_user_permissions` | Whether rows with an empty restricted field are kept | [E-STK-RPT-2-216](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-216) |
| Company `enable_perpetual_inventory` | Required by the value comparison | [E-STK-RPT-2-109](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-109) |
| `snapshot_report` on the Stock Balance definition | Off as shipped; enables the snapshot path | [E-STK-RPT-2-054](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-054), [E-STK-RPT-2-157](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-157) |
| `ignore_closing_balance` | Replays the whole ledger | [E-STK-RPT-2-068](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-068), [E-STK-RPT-2-126](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-126) |
| `show_dimension_wise_stock` | Keeps dimensions apart and skips closing balances | [E-STK-RPT-2-126](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-126), [E-STK-RPT-2-130](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-130), [E-STK-RPT-2-141](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-141) |
| `include_zero_stock_items` | Keeps rows with zero balance | [E-STK-RPT-2-146](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-146), [E-STK-RPT-2-148](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-148) |
| `segregate_serial_batch_bundle` | One ledger line per bundle line | [E-STK-RPT-2-016](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-016), [E-STK-RPT-2-179](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-179), [E-STK-RPT-2-181](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-181) |
| `valuation_field_type` | Currency or Float rate columns | [E-STK-RPT-2-149](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-149), [E-STK-RPT-2-190](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-190) |
| `show_incorrect_entries`, `include_disabled`, `show_disabled_items`, `show_disabled_warehouses` | Widen or narrow the listings | [E-STK-RPT-2-231](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-231), [E-STK-RPT-2-238](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-238), [E-STK-RPT-2-258](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-258), [E-STK-RPT-2-310](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-310) |
| `filter_total_zero_qty` | Hides items totalling exactly zero | [E-STK-RPT-2-302](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-302) |
| `show_adjusted_differences` | Shows differences already settled by an adjustment | [E-STK-RPT-2-273](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-273) |
| `include_uom`, `show_alt_uom_balance` | Extra unit columns | [E-STK-RPT-2-150](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-150) to [E-STK-RPT-2-152](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-152), [E-STK-RPT-2-188](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-188), [E-STK-RPT-2-246](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-246) |

## Scheduled and background work

No event wiring in the application points into these reports.

- Stock Balance can run as a prepared report in the background ([E-STK-RPT-2-054](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-054)).
- The serial number status sync is queued on the long queue ([E-STK-RPT-2-259](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-259), [E-STK-RPT-2-260](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-260)).
- Stock closing calls the ageing engine to store its state ([E-STK-RPT-2-066](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-066)).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `create_reposting_entries` (value comparison) | Repost stock and GL for ticked vouchers | [E-STK-RPT-2-006](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-006), [E-STK-RPT-2-114](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-114), [E-STK-RPT-2-115](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-115) |
| `create_gl_reposting_entries` | Repost accounting entries only | [E-STK-RPT-2-007](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-007), [E-STK-RPT-2-116](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-116) to [E-STK-RPT-2-121](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-121) |
| `fix_uncancelled_entries` | Cancel ledger rows of cancelled vouchers | [E-STK-RPT-2-020](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-020), [E-STK-RPT-2-217](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-217) to [E-STK-RPT-2-223](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-223) |
| `create_reposting_entries` (invariant check) | Item and warehouse reposts | [E-STK-RPT-2-023](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-023), [E-STK-RPT-2-025](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-025), [E-STK-RPT-2-233](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-233) |
| `update_batch_qty` | Overwrite stored batch quantity | [E-STK-RPT-2-028](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-028), [E-STK-RPT-2-253](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-253) |
| `sync_serial_no_status` | Align serial numbers with the ledger | [E-STK-RPT-2-030](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-030), [E-STK-RPT-2-259](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-259) to [E-STK-RPT-2-268](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-268) |
| `get_repost_preview` | Show what a repost would do | [E-STK-RPT-2-034](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-034), [E-STK-RPT-2-280](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-280) to [E-STK-RPT-2-284](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-284) |
| `make_repost_entries` | Create the reposts | [E-STK-RPT-2-035](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-035), [E-STK-RPT-2-285](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-285) |
| `make_adjustment_entry` | Draft an Adjustment Entry | [E-STK-RPT-2-036](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-036), [E-STK-RPT-2-037](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-037), [E-STK-RPT-2-286](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-286), [E-STK-RPT-2-287](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-287) |

## India-specific behaviour

None found in this package.

## Reports

| Report | Question answered | Filters and screen | Figures |
|---|---|---|---|
| Stock Ageing | How old is the stock | [E-STK-RPT-2-001](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-001), [E-STK-RPT-2-002](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-002), [E-STK-RPT-2-063](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-063) | [E-STK-RPT-2-055](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-055) to [E-STK-RPT-2-062](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-062) |
| Stock Analytics | Balance by period | [E-STK-RPT-2-003](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-003), [E-STK-RPT-2-004](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-004), [E-STK-RPT-2-105](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-105) to [E-STK-RPT-2-108](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-108) | [E-STK-RPT-2-097](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-097) to [E-STK-RPT-2-104](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-104) |
| Stock Balance | Opening, movement and closing by item and warehouse | [E-STK-RPT-2-009](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-009) to [E-STK-RPT-2-013](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-013), [E-STK-RPT-2-132](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-132) to [E-STK-RPT-2-135](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-135) | [E-STK-RPT-2-146](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-146) to [E-STK-RPT-2-156](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-156) |
| Stock Ledger | Movement by movement history | [E-STK-RPT-2-014](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-014) to [E-STK-RPT-2-018](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-018), [E-STK-RPT-2-191](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-191) to [E-STK-RPT-2-194](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-194) | [E-STK-RPT-2-185](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-185) to [E-STK-RPT-2-190](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-190), [E-STK-RPT-2-195](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-195) |
| Stock and Account Value Comparison | Vouchers where stock and account disagree | [E-STK-RPT-2-005](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-005) to [E-STK-RPT-2-008](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-008) | [E-STK-RPT-2-110](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-110) to [E-STK-RPT-2-113](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-113) |
| Stock Ledger Entries of Cancelled Vouchers | Ledger rows left active | [E-STK-RPT-2-019](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-019), [E-STK-RPT-2-214](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-214), [E-STK-RPT-2-216](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-216) | [E-STK-RPT-2-212](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-212), [E-STK-RPT-2-213](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-213), [E-STK-RPT-2-215](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-215) |
| Stock Ledger Invariant Check | Where running figures break | [E-STK-RPT-2-021](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-021) to [E-STK-RPT-2-023](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-023), [E-STK-RPT-2-225](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-225) | [E-STK-RPT-2-224](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-224) to [E-STK-RPT-2-232](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-232) |
| Stock Ledger Variance | First fault per item and warehouse | [E-STK-RPT-2-024](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-024), [E-STK-RPT-2-025](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-025), [E-STK-RPT-2-238](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-238), [E-STK-RPT-2-241](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-241) | [E-STK-RPT-2-235](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-235) to [E-STK-RPT-2-240](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-240) |
| Stock Projected Qty | Projected quantity and shortage | [E-STK-RPT-2-026](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-026), [E-STK-RPT-2-247](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-247) to [E-STK-RPT-2-249](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-249) | [E-STK-RPT-2-242](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-242) to [E-STK-RPT-2-246](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-246) |
| Stock Qty vs Batch Qty | Stored batch quantity against ledger | [E-STK-RPT-2-027](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-027), [E-STK-RPT-2-028](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-028) | [E-STK-RPT-2-250](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-250) to [E-STK-RPT-2-252](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-252), [E-STK-RPT-2-254](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-254) |
| Stock Qty vs Serial No Count | Serial count against bin quantity | [E-STK-RPT-2-029](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-029), [E-STK-RPT-2-030](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-030), [E-STK-RPT-2-269](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-269) | [E-STK-RPT-2-255](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-255) to [E-STK-RPT-2-258](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-258) |
| Stock Valuation Comparison | Ledger figures against expected valuation | [E-STK-RPT-2-031](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-031), [E-STK-RPT-2-032](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-032), [E-STK-RPT-2-288](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-288) | [E-STK-RPT-2-270](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-270) to [E-STK-RPT-2-279](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-279) |
| Total Stock Summary | Quantity per item by warehouse or company | [E-STK-RPT-2-038](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-038), [E-STK-RPT-2-293](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-293) | [E-STK-RPT-2-289](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-289) to [E-STK-RPT-2-292](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-292) |
| Warehouse wise Item Balance Age and Value | Value, age and quantity per warehouse | [E-STK-RPT-2-039](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-039), [E-STK-RPT-2-294](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-294) to [E-STK-RPT-2-297](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-297), [E-STK-RPT-2-304](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-304) | [E-STK-RPT-2-298](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-298) to [E-STK-RPT-2-303](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-303) |
| Warehouse Wise Stock Balance | Stock value on the warehouse tree | [E-STK-RPT-2-040](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-040), [E-STK-RPT-2-312](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-312) | [E-STK-RPT-2-305](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-305) to [E-STK-RPT-2-311](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-311) |

Stock Balance and Stock Ledger share helpers for openings, warehouses and item groups ([E-STK-RPT-2-196](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-196), [E-STK-RPT-2-203](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-203) to [E-STK-RPT-2-205](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-205)).

## Porting notes

Framework assumptions:
- Warehouses and item groups are nested sets ([E-STK-RPT-2-203](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-203), [E-STK-RPT-2-205](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-205), [E-STK-RPT-2-308](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-308)).
- Permission handling differs by report. Some apply user permissions, some read everything ([E-STK-RPT-2-095](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-095), [E-STK-RPT-2-202](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-202), [E-STK-RPT-2-211](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-211), [E-STK-RPT-2-225](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-225), [E-STK-RPT-2-247](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-247), [E-STK-RPT-2-307](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-307)).
- Repair methods write directly, bypassing document events ([E-STK-RPT-2-220](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-220), [E-STK-RPT-2-222](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-222), [E-STK-RPT-2-261](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-261)).

Behaviour that looks like a defect. Confirm before reproducing it:
- The Stock Ageing chart sorts the returned rows, changing table order in item-level mode ([E-STK-RPT-2-062](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-062)).
- Stock Analytics drops the item restriction when a group or brand matches no item ([E-STK-RPT-2-105](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-105)). The balance and age report was noted to behave similarly for an unmatched item group ([E-STK-RPT-2-297](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-297)).
- Stock Analytics names half-yearly and other non-standard periods by the fiscal year end, so names can repeat ([E-STK-RPT-2-100](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-100)).
- Stock Balance variant lookup is never narrowed by item ([E-STK-RPT-2-153](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-153)).
- Value comparison has no threshold for vouchers found only in the general ledger ([E-STK-RPT-2-111](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-111)).
- The cancelled voucher repair checks permission voucher by voucher, so a refusal can follow earlier repairs in the same request; its message claims success even if all were skipped ([E-STK-RPT-2-217](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-217), [E-STK-RPT-2-219](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-219)).
- A reconciliation branch in the Stock Ledger can never run ([E-STK-RPT-2-185](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-185)).
- The valuation comparison screen and server use different default tolerances ([E-STK-RPT-2-277](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-277)).
- Comparison server methods do not recheck that a selected entry still differs ([E-STK-RPT-2-280](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-280)).

Performance and concurrency:
- Ageing streams the whole ledger; serial items may force a full replay ([E-STK-RPT-2-067](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-067), [E-STK-RPT-2-071](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-071)).
- The invariant and variance checks replay full histories per pair ([E-STK-RPT-2-225](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-225), [E-STK-RPT-2-237](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-237)).
- The large-ledger guard of the balance and age report counts all companies ([E-STK-RPT-2-294](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-294)).
- Figures can change while a repost is pending ([E-STK-RPT-2-176](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-176), [E-STK-RPT-2-279](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-279)).
- Snapshot data can be older than closing entries or dimensions ([E-STK-RPT-2-160](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-160), [E-STK-RPT-2-167](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-167)).

## Open questions

- Whether the form enforces the `mandatory` property used by the invariant check filters ([E-STK-RPT-2-021](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-021)).
- How a filter that is both required and hidden behaves ([E-STK-RPT-2-038](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-038)).
- Result of converting the currency text in Stock Balance rows ([E-STK-RPT-2-148](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-148)).
- How the framework chooses the snapshot entry point ([E-STK-RPT-2-157](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-157)).
- How adjustment plans are computed (another package) ([E-STK-RPT-2-287](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-287)).
- Whether the framework applies further user permissions to the warehouse list ([E-STK-RPT-2-307](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-307)).
- A code comment refers to a weekly auto-repost job for the value comparison; the chunk notes record that no caller was found apart from an old patch.

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-stk-rpt-2-1/) | E-STK-RPT-2-001 to E-STK-RPT-2-120 |
| [Part 2](/kb/rules/e-stk-rpt-2-2/) | E-STK-RPT-2-121 to E-STK-RPT-2-240 |
| [Part 3](/kb/rules/e-stk-rpt-2-3/) | E-STK-RPT-2-241 to E-STK-RPT-2-312 |
