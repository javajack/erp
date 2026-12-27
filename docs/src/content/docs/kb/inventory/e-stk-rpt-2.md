---
title: "Stock reports (part 2)"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 9
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (7,455 lines of logic in 31 files). **303 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **25 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This package covers the second set of ERPNext stock reports: stock ageing, analytics, balance and ledger; warehouse and item balance views; projected quantity; and the comparison reports that find and repair disagreements between stock ledger, general ledger, batches, serial numbers and valuation. Most reports only read. Several also offer repair actions that queue reposting, cancel stale ledger rows, rewrite batch quantities or serial number status, or draft an Adjustment Entry.

Who may open each report is set by role lists ([E-STK-RPT-2-050](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-050), [E-STK-RPT-2-051](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-051)). Some definitions add a total row or run in the background ([E-STK-RPT-2-052](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-052)).

Five report definitions set `apply_user_permissions` ([E-STK-RPT-2-062](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-062)), and each names a reference document type ([E-STK-RPT-2-063](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-063)); what the framework does with either is outside this package.

## Entities

The package defines no document types of its own (the document type checklist is empty).

| Entity | Role in these reports |
|---|---|
| Stock Ledger Entry | Source of quantity, value, rate and queue history ([E-STK-RPT-2-043](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-043), [E-STK-RPT-2-102](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-102), [E-STK-RPT-2-197](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-197)) |
| Serial and Batch Bundle and its entries | Serial and batch detail of a ledger row ([E-STK-RPT-2-087](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-087), [E-STK-RPT-2-185](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-185), [E-STK-RPT-2-030](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-030)) |
| Stock Closing Entry and balance rows | Opening state for ageing and Stock Balance ([E-STK-RPT-2-077](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-077), [E-STK-RPT-2-135](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-135)) |
| Stock Reconciliation | Resets balances, revalues, records adjustments ([E-STK-RPT-2-086](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-086), [E-STK-RPT-2-140](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-140), [E-STK-RPT-2-285](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-285)) |
| Bin | Current quantities and reservations ([E-STK-RPT-2-252](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-252), [E-STK-RPT-2-287](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-287)) |
| GL Entry, Account | Account side of the value comparison ([E-STK-RPT-2-123](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-123)) |
| Repost Item Valuation | Created by repair actions and checked for pending work ([E-STK-RPT-2-280](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-280), [E-STK-RPT-2-060](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-060)) |
| Batch, Serial No | Stored quantity and status compared with the ledger ([E-STK-RPT-2-257](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-257), [E-STK-RPT-2-261](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-261)) |
| Item, Item Group, Brand, Warehouse, Company, User Permission | Filtering, trees and access ([E-STK-RPT-2-104](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-104), [E-STK-RPT-2-209](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-209), [E-STK-RPT-2-217](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-217)) |
| POS Invoice, Stock Reservation Entry, Item Reorder | Extra quantities and thresholds ([E-STK-RPT-2-244](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-244), [E-STK-RPT-2-149](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-149), [E-STK-RPT-2-245](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-245)) |

## Lifecycle and states

The reports have no lifecycle of their own. State changes happen only through repair actions.

| Object | Change | Rules |
|---|---|---|
| Ledger rows of cancelled vouchers | Active to cancelled, without reversing rows | [E-STK-RPT-2-224](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-224) |
| Their bundles | Cancelled by direct update and unlinked | [E-STK-RPT-2-225](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-225), [E-STK-RPT-2-226](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-226) |
| Repost Item Valuation | Created and submitted | [E-STK-RPT-2-125](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-125), [E-STK-RPT-2-126](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-126), [E-STK-RPT-2-227](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-227), [E-STK-RPT-2-249](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-249), [E-STK-RPT-2-060](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-060) |
| Stock Reconciliation | Draft Adjustment Entry saved | [E-STK-RPT-2-285](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-285) |
| Serial No | Status and warehouse rewritten from the last movement | [E-STK-RPT-2-263](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-263), [E-STK-RPT-2-266](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-266) |
| Batch | Stored quantity overwritten | [E-STK-RPT-2-297](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-297) |

## Main flows

### Stock Ageing
1. Read the age ranges and filters ([E-STK-RPT-2-064](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-064), [E-STK-RPT-2-065](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-065)).
2. Load the closing state if allowed, then replay ledger entries ([E-STK-RPT-2-076](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-076) to [E-STK-RPT-2-080](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-080), [E-STK-RPT-2-102](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-102) to [E-STK-RPT-2-105](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-105)).
3. For each entry, add receipts to the age queue or consume it for issues ([E-STK-RPT-2-083](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-083) to [E-STK-RPT-2-101](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-101)).
   Before that, adjacent rows of one Adjustment Entry are netted by serial number and batch so that stock keeps its age ([E-STK-RPT-2-107](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-107), [E-STK-RPT-2-076](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-076)). Slot layouts and constants are in [E-STK-RPT-2-041](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-041) and [E-STK-RPT-2-042](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-042). The same computation also feeds Stock Balance ageing and the balance and age report ([E-STK-RPT-2-073](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-073)).
4. Re-price moving average and batch slots, then merge warehouses ([E-STK-RPT-2-073](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-073), [E-STK-RPT-2-074](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-074), [E-STK-RPT-2-081](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-081), [E-STK-RPT-2-082](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-082)).
5. Build rows, buckets and chart ([E-STK-RPT-2-066](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-066) to [E-STK-RPT-2-071](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-071)).

### Stock Balance
1. Check dates, choose closing balance and load opening rows ([E-STK-RPT-2-131](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-131), [E-STK-RPT-2-134](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-134) to [E-STK-RPT-2-136](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-136)).
2. Read and accumulate the ledger ([E-STK-RPT-2-137](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-137) to [E-STK-RPT-2-147](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-147), [E-STK-RPT-2-151](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-151) to [E-STK-RPT-2-157](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-157)).
3. Add ageing, variant and reservation figures, drop empty rows and add unit columns ([E-STK-RPT-2-164](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-164) to [E-STK-RPT-2-149](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-149), [E-STK-RPT-2-158](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-158) to [E-STK-RPT-2-165](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-165)).
4. The snapshot variant does the same from a synced copy ([E-STK-RPT-2-045](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-045) to [E-STK-RPT-2-180](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-180), [E-STK-RPT-2-048](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-048), [E-STK-RPT-2-053](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-053), [E-STK-RPT-2-166](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-166), [E-STK-RPT-2-166](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-166) to [E-STK-RPT-2-181](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-181)).

### Stock Ledger
1. Check dates, select items and apply warehouse permissions ([E-STK-RPT-2-182](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-182), [E-STK-RPT-2-200](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-200), [E-STK-RPT-2-208](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-208)).
2. Build one opening row: batch, dimension or plain ([E-STK-RPT-2-183](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-183), [E-STK-RPT-2-203](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-203) to [E-STK-RPT-2-207](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-207), [E-STK-RPT-2-212](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-212) to [E-STK-RPT-2-214](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-214)).
3. List ledger rows and maintain running figures ([E-STK-RPT-2-184](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-184) to [E-STK-RPT-2-193](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-193), [E-STK-RPT-2-197](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-197), [E-STK-RPT-2-198](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-198)).
4. Add included-unit columns ([E-STK-RPT-2-194](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-194), [E-STK-RPT-2-195](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-195)).

### Repairing differences
1. A comparison report finds the rows ([E-STK-RPT-2-120](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-120), [E-STK-RPT-2-230](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-230) to [E-STK-RPT-2-235](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-235), [E-STK-RPT-2-239](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-239), [E-STK-RPT-2-276](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-276)).
2. The user ticks rows and starts the action; repost and cancel actions ask for confirmation, the GL-only repost does not, and the adjustment uses a dialog ([E-STK-RPT-2-006](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-006), [E-STK-RPT-2-023](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-023), [E-STK-RPT-2-025](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-025), [E-STK-RPT-2-033](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-033), [E-STK-RPT-2-020](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-020)).
3. The server method reposts, cancels, updates or drafts an adjustment ([E-STK-RPT-2-124](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-124) to [E-STK-RPT-2-130](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-130), [E-STK-RPT-2-020](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-020), [E-STK-RPT-2-248](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-248), [E-STK-RPT-2-223](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-223) to [E-STK-RPT-2-227](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-227), [E-STK-RPT-2-249](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-249), [E-STK-RPT-2-297](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-297), [E-STK-RPT-2-298](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-298), [E-STK-RPT-2-262](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-262) to [E-STK-RPT-2-270](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-270), [E-STK-RPT-2-059](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-059) to [E-STK-RPT-2-061](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-061), [E-STK-RPT-2-281](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-281) to [E-STK-RPT-2-285](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-285)).

## Calculations

| Calculation | Method | Rules |
|---|---|---|
| Average age | Quantity-weighted days to the To Date, 2 decimals | [E-STK-RPT-2-068](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-068), [E-STK-RPT-2-294](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-294) |
| Age buckets | First limit at or above the age, else last open bucket | [E-STK-RPT-2-069](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-069), [E-STK-RPT-2-070](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-070) |
| Queue consumption | FIFO from the head, LIFO from the tail; returns match equal unit value within 0.01 | [E-STK-RPT-2-094](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-094) to [E-STK-RPT-2-097](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-097) |
| Transfers keep age | Receipt takes back the slots issued by the same voucher | [E-STK-RPT-2-090](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-090), [E-STK-RPT-2-098](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-098) to [E-STK-RPT-2-100](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-100) |
| Period balances | Weekly, monthly, quarterly or yearly balances carried forward | [E-STK-RPT-2-109](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-109) to [E-STK-RPT-2-114](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-114) |
| Opening, in, out, balance | Before From Date is opening; reconciliation movement is the balance change | [E-STK-RPT-2-140](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-140) to [E-STK-RPT-2-142](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-142), [E-STK-RPT-2-300](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-300) |
| Pool rate | Latest valuation rate times quantity for pooled items, plus stranded value | [E-STK-RPT-2-143](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-143) to [E-STK-RPT-2-147](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-147) |
| Running ledger figures | Seeded from the opening row; separate totals for batch and dimensions | [E-STK-RPT-2-184](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-184), [E-STK-RPT-2-188](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-188) to [E-STK-RPT-2-190](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-190) |
| Stock against account value | Difference over 0.1 per voucher; vouchers only in the general ledger have no threshold | [E-STK-RPT-2-120](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-120) to [E-STK-RPT-2-123](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-123) |
| Invariant check | Expected running quantity and value and queue totals, compared at set precisions | [E-STK-RPT-2-230](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-230) to [E-STK-RPT-2-235](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-235) |
| Variance | First faulty row per item and warehouse, by valuation method | [E-STK-RPT-2-239](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-239) to [E-STK-RPT-2-242](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-242) |
| Expected valuation comparison | Ledger minus replayed expected figures, with a tolerance | [E-STK-RPT-2-044](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-044), [E-STK-RPT-2-250](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-250), [E-STK-RPT-2-272](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-272) to [E-STK-RPT-2-278](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-278) |
| Projected quantity | Bin projected less POS reservations; shortage against reorder level | [E-STK-RPT-2-244](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-244), [E-STK-RPT-2-245](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-245) |
| Unit conversion | Quantities divided and rates multiplied by the factor | [E-STK-RPT-2-159](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-159) to [E-STK-RPT-2-161](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-161), [E-STK-RPT-2-194](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-194), [E-STK-RPT-2-247](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-247) |
| Balance and age report | Opening, inward and outward per company, item and warehouse; reconciliation rows without a batch take the balance difference; groups rounded and all-zero groups dropped; then quantity columns | [E-STK-RPT-2-300](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-300) to [E-STK-RPT-2-039](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-039) |
| Warehouse tree balance | Child value added into parents | [E-STK-RPT-2-306](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-306), [E-STK-RPT-2-309](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-309) |

## Ledger postings

No report writes general ledger entries itself. Reposting documents created here are processed by other packages.

| Ledger | Effect | Undo | Rules |
|---|---|---|---|
| Stock | Active rows of a cancelled voucher are flagged cancelled; no amounts are written | None in this method | [E-STK-RPT-2-248](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-248), [E-STK-RPT-2-224](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-224) |
| Stock and general (indirect) | Repost Item Valuation records are submitted | Owned by the reposting package | [E-STK-RPT-2-124](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-124) to [E-STK-RPT-2-126](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-126), [E-STK-RPT-2-227](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-227), [E-STK-RPT-2-249](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-249), [E-STK-RPT-2-060](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-060) |
| Stock (indirect) | A draft Adjustment Entry is prepared; nothing posts until it is submitted | Delete or edit the draft | [E-STK-RPT-2-285](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-285) |

## Validations by document

The package has no documents; these are the checks on reports and methods.

| Report or method | Refusal or requirement | Rules |
|---|---|---|
| Stock Analytics, Stock Balance, Stock Ledger | From Date not after To Date | [E-STK-RPT-2-106](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-106), [E-STK-RPT-2-131](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-131), [E-STK-RPT-2-182](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-182) |
| Value comparison | Perpetual inventory; an account filter needs mapped warehouses | [E-STK-RPT-2-119](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-119), [E-STK-RPT-2-122](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-122) |
| Value comparison data function | From Date not after As On Date | [E-STK-RPT-2-120](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-120) |
| Balance and age report | From Date and To Date present | [E-STK-RPT-2-292](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-292) |
| Invariant check | The server does not check that its item and warehouse filters are filled | [E-STK-RPT-2-228](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-228) |
| Value comparison buttons | At least one ticked row | [E-STK-RPT-2-008](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-008) |
| GL-only reposting | Accounts Manager, rows given, no closed period | [E-STK-RPT-2-126](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-126), [E-STK-RPT-2-127](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-127), [E-STK-RPT-2-128](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-128) |
| Snapshot Stock Balance | No ageing data; a completed sync | [E-STK-RPT-2-166](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-166) |
| Cancelled voucher report and repair | Date order, company, company permission, role, record permissions | [E-STK-RPT-2-215](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-215), [E-STK-RPT-2-216](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-216), [E-STK-RPT-2-248](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-248), [E-STK-RPT-2-223](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-223) |
| Balance and age report | Date order; item or warehouse filter on large ledgers (over 500000) | [E-STK-RPT-2-290](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-290) |
| Batch quantity update | Write permission on Batch | [E-STK-RPT-2-297](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-297) |
| Serial count and sync | Warehouse belongs to company; permission, existing warehouse and item | [E-STK-RPT-2-258](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-258), [E-STK-RPT-2-298](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-298) |
| Valuation comparison | Date order, company and permission | [E-STK-RPT-2-271](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-271) |
| Reposting and adjustment from comparison | Entries given, create or submit permission, POST | [E-STK-RPT-2-281](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-281), [E-STK-RPT-2-059](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-059), [E-STK-RPT-2-060](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-060), [E-STK-RPT-2-061](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-061) |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| `float_precision` | Rounding and zero tests; default 3 where unset in Stock Balance | [E-STK-RPT-2-066](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-066), [E-STK-RPT-2-069](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-069), [E-STK-RPT-2-132](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-132), [E-STK-RPT-2-023](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-023), [E-STK-RPT-2-300](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-300) |
| `float_precision` elsewhere | Balance and age report uses 3 when unset or zero; the batch running balance of the Stock Ledger reads an unset value as 0 and rounds to whole units | [E-STK-RPT-2-300](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-300), [E-STK-RPT-2-303](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-303), [E-STK-RPT-2-190](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-190) |
| `rounding_method` | Rounding method of the balance and age figures; an unknown value makes the report fail | [E-STK-RPT-2-303](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-303) |
| Stock valuation method (item, company, Stock Settings) | Chooses ageing re-pricing and which checks apply | [E-STK-RPT-2-081](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-081), [E-STK-RPT-2-089](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-089), [E-STK-RPT-2-232](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-232), [E-STK-RPT-2-025](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-025) |
| Batch `use_batchwise_valuation` and Stock Settings batch-wise switch | Per batch or pooled value | [E-STK-RPT-2-082](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-082), [E-STK-RPT-2-146](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-146) |
| `apply_strict_user_permissions` | Whether rows with an empty restricted field are kept | [E-STK-RPT-2-222](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-222) |
| Company `enable_perpetual_inventory` | Required by the value comparison | [E-STK-RPT-2-119](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-119) |
| `snapshot_report` on the Stock Balance definition | Off as shipped; enables the snapshot path | [E-STK-RPT-2-052](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-052), [E-STK-RPT-2-166](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-166) |
| `ignore_closing_balance` | Replays the whole ledger | [E-STK-RPT-2-077](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-077), [E-STK-RPT-2-135](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-135) |
| `show_dimension_wise_stock` | Keeps dimensions apart and skips closing balances | [E-STK-RPT-2-135](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-135), [E-STK-RPT-2-151](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-151), [E-STK-RPT-2-143](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-143) |
| `include_zero_stock_items` | Keeps rows with zero balance | [E-STK-RPT-2-164](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-164), [E-STK-RPT-2-164](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-164) |
| `segregate_serial_batch_bundle` | One ledger line per bundle line | [E-STK-RPT-2-016](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-016), [E-STK-RPT-2-185](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-185), [E-STK-RPT-2-187](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-187) |
| `valuation_field_type` | Currency or Float rate columns | [E-STK-RPT-2-158](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-158), [E-STK-RPT-2-196](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-196) |
| `show_incorrect_entries`, `include_disabled`, `show_disabled_items`, `show_disabled_warehouses` | Widen or narrow the listings | [E-STK-RPT-2-235](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-235), [E-STK-RPT-2-240](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-240), [E-STK-RPT-2-261](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-261), [E-STK-RPT-2-310](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-310) |
| `filter_total_zero_qty` | Hides items totalling exactly zero; on by default | [E-STK-RPT-2-295](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-295) |
| Fixed constants | Serial sync chunk size and the analytics opening key | [E-STK-RPT-2-251](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-251) |
| `show_adjusted_differences` | Shows differences already settled by an adjustment | [E-STK-RPT-2-274](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-274) |
| `include_uom`, `show_alt_uom_balance` | Extra unit columns | [E-STK-RPT-2-159](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-159) to [E-STK-RPT-2-161](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-161), [E-STK-RPT-2-194](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-194), [E-STK-RPT-2-247](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-247) |

## Scheduled and background work

No event wiring in the application points into these reports.

- Stock Balance can run as a prepared report in the background ([E-STK-RPT-2-052](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-052)).
- The serial number status sync is queued on the long queue ([E-STK-RPT-2-298](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-298), [E-STK-RPT-2-262](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-262)).
- Stock closing calls the ageing engine to store its state ([E-STK-RPT-2-075](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-075)).
- A code comment speaks of a weekly job that reposts purchase vouchers from the value comparison; no scheduled caller was found ([E-STK-RPT-2-125](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-125)).
- A data patch calls the value comparison per company and reposts the Subcontracting Receipts it returns ([E-STK-RPT-2-120](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-120)).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `create_reposting_entries` (value comparison) | Repost stock and GL for ticked vouchers | [E-STK-RPT-2-006](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-006), [E-STK-RPT-2-124](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-124), [E-STK-RPT-2-125](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-125) |
| `create_gl_reposting_entries` | Repost accounting entries only | [E-STK-RPT-2-007](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-007), [E-STK-RPT-2-126](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-126) to [E-STK-RPT-2-130](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-130) |
| `fix_uncancelled_entries` | Cancel ledger rows of cancelled vouchers | [E-STK-RPT-2-020](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-020), [E-STK-RPT-2-248](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-248), [E-STK-RPT-2-223](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-223) to [E-STK-RPT-2-227](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-227) |
| `create_reposting_entries` (invariant check) | Item and warehouse reposts | [E-STK-RPT-2-023](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-023), [E-STK-RPT-2-025](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-025), [E-STK-RPT-2-249](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-249) |
| `update_batch_qty` | Overwrite stored batch quantity | [E-STK-RPT-2-028](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-028), [E-STK-RPT-2-297](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-297) |
| `sync_serial_no_status` | Align serial numbers with the ledger | [E-STK-RPT-2-030](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-030), [E-STK-RPT-2-298](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-298), [E-STK-RPT-2-262](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-262) to [E-STK-RPT-2-270](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-270) |
| `get_repost_preview` | Show what a repost would do | [E-STK-RPT-2-034](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-034), [E-STK-RPT-2-059](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-059), [E-STK-RPT-2-281](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-281) to [E-STK-RPT-2-284](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-284) |
| `make_repost_entries` | Create the reposts | [E-STK-RPT-2-035](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-035), [E-STK-RPT-2-060](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-060) |
| `make_adjustment_entry` | Draft an Adjustment Entry | [E-STK-RPT-2-036](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-036), [E-STK-RPT-2-037](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-037), [E-STK-RPT-2-061](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-061), [E-STK-RPT-2-285](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-285) |

## India-specific behaviour

None found in this package.

## Reports

| Report | Question answered | Filters and screen | Figures |
|---|---|---|---|
| Stock Ageing | How old is the stock | [E-STK-RPT-2-001](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-001), [E-STK-RPT-2-002](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-002), [E-STK-RPT-2-072](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-072) | [E-STK-RPT-2-064](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-064) to [E-STK-RPT-2-071](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-071) |
| Stock Analytics | Balance by period | [E-STK-RPT-2-003](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-003), [E-STK-RPT-2-004](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-004), [E-STK-RPT-2-115](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-115) to [E-STK-RPT-2-118](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-118) | [E-STK-RPT-2-106](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-106), [E-STK-RPT-2-108](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-108) to [E-STK-RPT-2-114](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-114) |
| Stock Balance | Opening, movement and closing by item and warehouse | [E-STK-RPT-2-009](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-009) to [E-STK-RPT-2-013](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-013), [E-STK-RPT-2-153](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-153) to [E-STK-RPT-2-156](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-156) | [E-STK-RPT-2-164](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-164) to [E-STK-RPT-2-149](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-149), [E-STK-RPT-2-158](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-158) to [E-STK-RPT-2-165](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-165) |
| Stock Ledger | Movement by movement history | [E-STK-RPT-2-014](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-014) to [E-STK-RPT-2-018](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-018), [E-STK-RPT-2-197](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-197) to [E-STK-RPT-2-200](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-200) | [E-STK-RPT-2-191](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-191) to [E-STK-RPT-2-196](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-196), [E-STK-RPT-2-201](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-201) |
| Stock and Account Value Comparison | Vouchers where stock and account disagree | [E-STK-RPT-2-005](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-005) to [E-STK-RPT-2-008](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-008) | [E-STK-RPT-2-120](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-120) to [E-STK-RPT-2-123](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-123) |
| Stock Ledger Entries of Cancelled Vouchers | Ledger rows left active | [E-STK-RPT-2-019](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-019), [E-STK-RPT-2-220](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-220), [E-STK-RPT-2-222](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-222) | [E-STK-RPT-2-020](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-020), [E-STK-RPT-2-219](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-219), [E-STK-RPT-2-221](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-221) |
| Stock Ledger Invariant Check | Where running figures break | [E-STK-RPT-2-021](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-021) to [E-STK-RPT-2-023](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-023), [E-STK-RPT-2-229](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-229) | [E-STK-RPT-2-228](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-228) to [E-STK-RPT-2-236](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-236) |
| Stock Ledger Variance | First fault per item and warehouse | [E-STK-RPT-2-024](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-024), [E-STK-RPT-2-025](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-025), [E-STK-RPT-2-240](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-240) | [E-STK-RPT-2-237](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-237) to [E-STK-RPT-2-242](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-242) |
| Stock Projected Qty | Projected quantity and shortage | [E-STK-RPT-2-026](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-026), [E-STK-RPT-2-252](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-252) to [E-STK-RPT-2-028](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-028) | [E-STK-RPT-2-243](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-243) to [E-STK-RPT-2-247](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-247) |
| Stock Qty vs Batch Qty | Stored batch quantity against ledger | [E-STK-RPT-2-027](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-027), [E-STK-RPT-2-028](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-028) | [E-STK-RPT-2-255](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-255) to [E-STK-RPT-2-257](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-257), [E-STK-RPT-2-028](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-028) |
| Stock Qty vs Serial No Count | Serial count against bin quantity | [E-STK-RPT-2-029](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-029), [E-STK-RPT-2-030](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-030) | [E-STK-RPT-2-258](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-258) to [E-STK-RPT-2-261](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-261) |
| Stock Valuation Comparison | Ledger figures against expected valuation | [E-STK-RPT-2-031](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-031), [E-STK-RPT-2-032](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-032), [E-STK-RPT-2-034](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-034) | [E-STK-RPT-2-271](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-271) to [E-STK-RPT-2-280](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-280) |
| Total Stock Summary | Quantity per item by warehouse or company | [E-STK-RPT-2-038](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-038) | [E-STK-RPT-2-286](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-286) to [E-STK-RPT-2-289](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-289) |
| Warehouse wise Item Balance Age and Value | Value, age and quantity per warehouse | [E-STK-RPT-2-039](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-039), [E-STK-RPT-2-290](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-290) to [E-STK-RPT-2-292](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-292), [E-STK-RPT-2-299](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-299) | [E-STK-RPT-2-038](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-038) to [E-STK-RPT-2-296](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-296), [E-STK-RPT-2-300](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-300) to [E-STK-RPT-2-039](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-039) |
| Warehouse Wise Stock Balance | Stock value on the warehouse tree | [E-STK-RPT-2-040](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-040) | [E-STK-RPT-2-305](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-305) to [E-STK-RPT-2-311](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-311) |

Stock Balance and Stock Ledger share helpers for openings, warehouses and item groups ([E-STK-RPT-2-202](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-202), [E-STK-RPT-2-209](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-209) to [E-STK-RPT-2-211](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-211)).

## Porting notes

Framework assumptions:
- Warehouses and item groups are nested sets ([E-STK-RPT-2-209](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-209), [E-STK-RPT-2-211](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-211), [E-STK-RPT-2-308](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-308)).
- Permission handling differs by report. Some apply user permissions, some read everything ([E-STK-RPT-2-104](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-104), [E-STK-RPT-2-208](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-208), [E-STK-RPT-2-217](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-217), [E-STK-RPT-2-229](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-229), [E-STK-RPT-2-252](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-252), [E-STK-RPT-2-307](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-307)).
- Repair methods write directly, bypassing document events ([E-STK-RPT-2-224](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-224), [E-STK-RPT-2-226](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-226), [E-STK-RPT-2-263](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-263)).

Behaviour that looks like a defect. Confirm before reproducing it:
- The Stock Ageing chart sorts the returned rows, changing table order in item-level mode ([E-STK-RPT-2-071](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-071)).
- Stock Analytics drops the item restriction when a group or brand matches no item ([E-STK-RPT-2-115](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-115)). The balance and age report was noted to behave similarly for an unmatched item group ([E-STK-RPT-2-292](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-292)).
- Stock Analytics names half-yearly and other non-standard periods by the fiscal year end, so names can repeat ([E-STK-RPT-2-110](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-110)).
- Stock Balance variant lookup is never narrowed by item ([E-STK-RPT-2-162](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-162)).
- Value comparison has no threshold for vouchers found only in the general ledger ([E-STK-RPT-2-121](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-121)).
- The cancelled voucher repair checks permission voucher by voucher, so a refusal can follow earlier repairs in the same request; its message claims success even if all were skipped ([E-STK-RPT-2-248](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-248), [E-STK-RPT-2-223](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-223)).
- A reconciliation branch in the Stock Ledger can never run ([E-STK-RPT-2-191](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-191)).
- The valuation comparison screen and server use different default tolerances ([E-STK-RPT-2-278](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-278)).
- The Stock Balance converts every non-excluded row value to a number, so the row currency is overwritten with 0 ([E-STK-RPT-2-164](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-164)).
- The batch opening of the Stock Ledger counts a ledger row twice when it both names the batch and has a bundle line for it, and ignores several other narrowing filters ([E-STK-RPT-2-204](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-204)).
- The dimension-filtered opening does not move an Opening Stock reconciliation on the From Date into the opening, unlike the plain opening ([E-STK-RPT-2-212](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-212), [E-STK-RPT-2-206](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-206)).
- Valuation method fallback differs: a given company with an empty method gets no Stock Settings or FIFO fallback in ageing, and the variance report does not fall back at all ([E-STK-RPT-2-089](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-089), [E-STK-RPT-2-239](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-239), [E-STK-RPT-2-232](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-232)).
- The batch quantity comparison does not round, so floating point residue lists a batch ([E-STK-RPT-2-257](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-257)).
- The balance and age report limits rows by warehouse permissions for Stock Entry but rewrites its warehouse filter from those for Stock Ledger Entry, and can show permitted warehouses of other companies as columns ([E-STK-RPT-2-292](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-292), [E-STK-RPT-2-291](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-291)).
- An age range text with no valid part gives no limits instead of the default ([E-STK-RPT-2-065](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-065)).
- The batch update and serial sync methods check document type permission only, not the particular records or warehouse access ([E-STK-RPT-2-297](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-297), [E-STK-RPT-2-298](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-298)).
- Comparison server methods do not recheck that a selected entry still differs ([E-STK-RPT-2-281](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-281)).

Performance and concurrency:
- Ageing streams the whole ledger; serial items may force a full replay ([E-STK-RPT-2-076](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-076), [E-STK-RPT-2-080](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-080)).
- The invariant and variance checks replay full histories per pair ([E-STK-RPT-2-229](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-229), [E-STK-RPT-2-239](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-239)).
- The large-ledger guard of the balance and age report counts all companies ([E-STK-RPT-2-290](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-290)).
- Figures can change while a repost is pending ([E-STK-RPT-2-182](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-182), [E-STK-RPT-2-280](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-280)).
- Snapshot data can be older than closing entries or dimensions ([E-STK-RPT-2-167](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-167), [E-STK-RPT-2-174](/kb/rules/e-stk-rpt-2-2/#e-stk-rpt-2-174)).
- The snapshot adds whole segment sums, so last digits can differ from the live report ([E-STK-RPT-2-053](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-053)).

## Open questions

- Whether the form enforces the `mandatory` property used by the invariant check filters ([E-STK-RPT-2-021](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-021)).
- How a filter that is both required and hidden behaves ([E-STK-RPT-2-038](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-038)).
- How adjustment plans are computed (another package) ([E-STK-RPT-2-285](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-285)).
- Whether the framework applies further user permissions to the warehouse list ([E-STK-RPT-2-307](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-307)).
- Whether something outside these sources runs the weekly repost job mentioned in a code comment ([E-STK-RPT-2-125](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-125)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-stk-rpt-2-1/) | E-STK-RPT-2-001 to E-STK-RPT-2-127 |
| [Part 2](/kb/rules/e-stk-rpt-2-2/) | E-STK-RPT-2-128 to E-STK-RPT-2-248 |
| [Part 3](/kb/rules/e-stk-rpt-2-3/) | E-STK-RPT-2-249 to E-STK-RPT-2-311 |
