---
title: "Coverage and audit status"
description: "Per-package results of the mechanical checks and the independent audits."
sidebar:
  order: 3
pagefind: true
---


Generated from the verification and audit files. Rules in total: **25,772**. Audit after the line-by-line re-read (43 core packages, a fresh random sample of 30 rules each): **1157 of 1290** sampled rules fully faithful, 3 high-severity findings; in whole-function checks **35 of 1302** behaviours had no rule. Earlier audits of the first-pass rules: **544 of 898** fully faithful, then **21 of 60** after corrections on rules not sampled before.

Packages marked **done** under line-by-line re-read were re-read in full against the code and revised after audits 1 and 2, so those two columns describe their rules before that revision. Audit 3 describes them after it; its findings were then checked against the code and corrected, and the count of rules changed is shown. **single pass** means the rules were written once, chunk by chunk, with no separate re-read. **not planned** means first-pass rules with a refreshed chapter only. The audits used different auditing models (see the method page), so compare the columns with care.

| Package | Area | Lines | Rules | Mechanical check | Line-by-line re-read | Audit 1 faithful | Audit 2 faithful | Audit 3 faithful (after re-read) | Behaviours missed in whole-function checks |
|---|---|---:|---:|---|---|---|---|---|---|
| [E-CTL-ACC](/kb/accounting/e-ctl-acc/) | Accounts controller and tax totals | 7387 | 479 | pass | done | 39 of 70 | 7 of 20 | 26 of 30, 19 rules then corrected | 1 of 33 (after re-read) |
| [E-CTL-TRADE](/kb/trade/e-ctl-trade/) | Buying, selling, returns and status tracking controllers | 7002 | 513 | pass | done | 48 of 70 | not run | not run | 9 of 78 (round 1) |
| [E-CTL-STOCK](/kb/inventory/e-ctl-stock/) | Stock and subcontracting controllers | 7462 | 444 | pass | done | 48 of 70 | not run | not run | 7 of 72 (round 1) |
| [E-ACC-BUDGET](/kb/accounting/e-acc-budget/) | Budgets, subscriptions, dunning, statements and report templates | 7537 | 382 | pass | done | not run | not run | 28 of 30, 12 rules then corrected | 1 of 25 (after re-read) |
| [E-CTL-MISC](/kb/trade/e-ctl-misc/) | Link queries, trends, item variants and other shared controllers | 3303 | 172 | pass | done | not run | not run | 27 of 30, 4 rules then corrected | 0 of 19 (after re-read) |
| [E-ACC-GL](/kb/accounting/e-acc-gl/) | General ledger, payment ledger, party and deferred accounting | 6607 | 483 | pass | done | 40 of 70 | 7 of 20 | 26 of 30, 10 rules then corrected | 0 of 38 (after re-read) |
| [E-ACC-STRUCT](/kb/accounting/e-acc-struct/) | Accounts, periods, cost centres, dimensions, closing and reposting | 6838 | 456 | pass | done | not run | not run | not run | not run |
| [E-ACC-SINV](/kb/accounting/e-acc-sinv/) | Sales invoice and point of sale | 8542 | 900 | pass | done | 38 of 70 | not run | 26 of 30, 34 rules then corrected | 0 of 38 (after re-read) |
| [E-ACC-PINV-JE](/kb/accounting/e-acc-pinv-je/) | Purchase invoice, journal entry, revaluation and related | 7015 | 755 | pass | done | 40 of 70 | not run | 26 of 30, 66 rules then corrected | 1 of 34 (after re-read) |
| [E-ACC-PAY](/kb/accounting/e-acc-pay/) | Payments, reconciliation, payment requests and terms | 8739 | 544 | pass | done | 40 of 70 | not run | 26 of 30, 7 rules then corrected | 1 of 34 (after re-read) |
| [E-ACC-BANK](/kb/accounting/e-acc-bank/) | Banking, statement import and bank reconciliation | 6498 | 430 | pass | done | not run | not run | not run | not run |
| [E-ACC-PRICE-TAX](/kb/accounting/e-acc-price-tax/) | Pricing rules, promotions, tax rules, tax templates and tax withholding | 6225 | 523 | pass | done | not run | not run | not run | not run |
| [E-ACC-RPT-CORE-1](/kb/accounting/e-acc-rpt-core-1/) | Financial statements, ledgers and receivable or payable reports (part 1) | 7244 | 312 | pass | done | not run | not run | 27 of 30, 12 rules then corrected | 5 of 29 (after re-read) |
| [E-ACC-RPT-CORE-2](/kb/accounting/e-acc-rpt-core-2/) | Financial statements, ledgers and receivable or payable reports (part 2) | 5688 | 213 | pass | done | not run | not run | 29 of 30, 15 rules then corrected | 1 of 24 (after re-read) |
| [E-ACC-RPT-OTHER](/kb/accounting/e-acc-rpt-other/) | Registers, margin, tax and other accounting reports | 8713 | 277 | pass | done | not run | not run | 28 of 30, 11 rules then corrected | 1 of 32 (after re-read) |
| [E-ACC-REST](/kb/accounting/e-acc-rest/) | Remaining accounting documents and helpers | 1259 | 120 | pass | done | not run | not run | 29 of 30, 3 rules then corrected | 0 of 29 (after re-read) |
| [E-STK-LEDGER](/kb/inventory/e-stk-ledger/) | Stock ledger, valuation, bins, reposting and stock closing | 10742 | 488 | pass | done | 45 of 70 | not run | 26 of 30, 52 rules then corrected | 0 of 27 (after re-read) |
| [E-STK-SERIAL](/kb/inventory/e-stk-serial/) | Serial numbers, batches and serial-batch bundles | 8007 | 343 | pass | done | not run | not run | not run | not run |
| [E-STK-ENTRY](/kb/inventory/e-stk-entry/) | Stock entry | 8379 | 456 | pass | done | not run | not run | 26 of 30, 10 rules then corrected | 0 of 24 (after re-read) |
| [E-STK-RCPT-DLV](/kb/inventory/e-stk-rcpt-dlv/) | Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection | 9010 | 1053 | pass | done | not run | not run | not run | not run |
| [E-STK-ITEM](/kb/inventory/e-stk-item/) | Items, item details lookup, prices, warehouses and stock settings | 8985 | 521 | pass | done | not run | not run | not run | not run |
| [E-STK-PLAN](/kb/inventory/e-stk-plan/) | Pick lists, reservation, reconciliation, material requests and putaway | 9423 | 459 | pass | done | not run | not run | not run | not run |
| [E-STK-RPT-1](/kb/inventory/e-stk-rpt-1/) | Stock reports (part 1) | 6849 | 250 | pass | done | not run | not run | 24 of 30, 11 rules then corrected | 1 of 23 (after re-read) |
| [E-STK-RPT-2](/kb/inventory/e-stk-rpt-2/) | Stock reports (part 2) | 7455 | 303 | pass | done | not run | not run | 25 of 30, 7 rules then corrected | 3 of 43 (after re-read) |
| [E-STK-REST](/kb/inventory/e-stk-rest/) | Remaining stock documents, pages and helpers | 2266 | 158 | pass | done | not run | not run | 23 of 30, 34 rules then corrected | 0 of 37 (after re-read) |
| [E-MFG-WO](/kb/manufacturing/e-mfg-wo/) | Work orders and job cards | 8315 | 470 | pass | done | not run | not run | 23 of 30, 8 rules then corrected | 0 of 30 (after re-read) |
| [E-MFG-BOM-PLAN](/kb/manufacturing/e-mfg-bom-plan/) | Bills of material, production planning and scheduling | 10338 | 647 | pass | done | not run | not run | 27 of 30, 5 rules then corrected | 0 of 50 (after re-read) |
| [E-MFG-REST](/kb/manufacturing/e-mfg-rest/) | Remaining manufacturing documents and reports | 7845 | 395 | pass | done | not run | not run | 29 of 30, 2 rules then corrected | 0 of 17 (after re-read) |
| [E-SUBCON](/kb/inventory/e-subcon/) | Subcontracting | 4653 | 309 | pass | done | not run | not run | 27 of 30, 9 rules then corrected | 1 of 19 (after re-read) |
| [E-BUY](/kb/trade/e-buy/) | Buying | 7878 | 432 | pass | done | not run | not run | 26 of 30, 15 rules then corrected | 0 of 22 (after re-read) |
| [E-SELL-ORDER](/kb/trade/e-sell-order/) | Sales orders, quotations and related selling documents | 6397 | 455 | pass | done | not run | not run | 26 of 30, 15 rules then corrected | 2 of 27 (after re-read) |
| [E-SELL-REST](/kb/trade/e-sell-rest/) | Remaining selling documents and reports | 5830 | 248 | pass | done | not run | not run | 28 of 30, 6 rules then corrected | 0 of 28 (after re-read) |
| [E-ASSETS](/kb/assets-projects/e-assets/) | Fixed assets | 8737 | 429 | pass | done | not run | not run | 30 of 30, 146 rules then corrected | 1 of 23 (after re-read) |
| [E-PROJECTS](/kb/assets-projects/e-projects/) | Projects and timesheets | 6479 | 344 | pass | done | not run | not run | 28 of 30, 10 rules then corrected | 0 of 23 (after re-read) |
| [E-SETUP](/kb/setup-crm/e-setup/) | Company, masters, authorisation and setup | 8175 | 499 | pass | done | not run | not run | 29 of 30, 2 rules then corrected | 0 of 25 (after re-read) |
| [E-CRM](/kb/setup-crm/e-crm/) | CRM | 5744 | 450 | pass | done | not run | not run | 25 of 30, 43 rules then corrected | 0 of 24 (after re-read) |
| [E-SUPPORT-ETC](/kb/setup-crm/e-support-etc/) | Support, maintenance, quality and telephony | 5545 | 364 | pass | done | not run | not run | 28 of 30, 13 rules then corrected | 3 of 34 (after re-read) |
| [E-MISC](/kb/setup-crm/e-misc/) | Regional, utilities, integrations, portal and root modules | 10625 | 615 | pass | done | not run | not run | 25 of 30, 21 rules then corrected | 2 of 31 (after re-read) |
| [H-LEAVE](/kb/hr/h-leave/) | Leave management and holidays | 5860 | 404 | pass | done | not run | not run | not run | not run |
| [H-ATTEND](/kb/hr/h-attend/) | Attendance, shifts, check-ins and overtime | 4584 | 359 | pass | done | not run | not run | not run | not run |
| [H-CLAIMS-LIFECYCLE](/kb/hr/h-claims-lifecycle/) | Expense claims, advances, full and final settlement and employee lifecycle | 5803 | 630 | pass | done | not run | not run | not run | not run |
| [H-HR-RPT](/kb/hr/h-hr-rpt/) | HR reports and pages | 5399 | 207 | pass | done | not run | not run | 27 of 30, 6 rules then corrected | 1 of 36 (after re-read) |
| [H-RECRUIT-PERF](/kb/hr/h-recruit-perf/) | Recruitment, appraisal, training and remaining HR documents | 4243 | 464 | pass | done | not run | not run | 28 of 30, 3 rules then corrected | 0 of 25 (after re-read) |
| [H-PAY-SLIP](/kb/payroll/h-pay-slip/) | Salary structures, components and salary slip calculation | 6041 | 381 | pass | done | 46 of 70 | 7 of 20 | 29 of 30, 47 rules then corrected | 1 of 28 (after re-read) |
| [H-PAY-RUN-TAX](/kb/payroll/h-pay-run-tax/) | Payroll runs, income tax, benefits, gratuity and payroll reports | 6068 | 619 | pass | done | 42 of 70 | not run | 29 of 30, 9 rules then corrected | 0 of 34 (after re-read) |
| [H-REST](/kb/hr/h-rest/) | India payroll rules, APIs, setup and hooks | 3571 | 219 | pass | done | not run | not run | not run | not run |
| [I-TXN](/kb/india-gst/i-txn/) | GST on transactions: validation, tax determination, ineligible credit and overrides | 7102 | 331 | pass | done | 45 of 64 | not run | 27 of 30, 13 rules then corrected | 1 of 27 (after re-read) |
| [I-EINV-EWB](/kb/india-gst/i-einv-ewb/) | E-invoice, e-way bill, GSTIN and PAN checks and the government API clients | 8112 | 469 | pass | done | 34 of 70 | not run | 26 of 30, 15 rules then corrected | 1 of 39 (after re-read) |
| [I-GSTR1](/kb/india-gst/i-gstr1/) | GSTR-1: data, sections, books mapping, filing and logs | 8264 | 308 | pass | done | 39 of 64 | not run | 29 of 30, 1 rules then corrected | 0 of 43 (after re-read) |
| [I-GSTR2-RECO](/kb/india-gst/i-gstr2-reco/) | Inward supplies, GSTR-2A and 2B, purchase reconciliation and invoice management | 7023 | 286 | pass | done | not run | not run | not run | not run |
| [I-GSTR3B-ISD](/kb/india-gst/i-gstr3b-isd/) | GSTR-3B, input service distribution, ITC-04, bill of entry and return export | 7260 | 394 | pass | done | not run | not run | 25 of 30, 18 rules then corrected | 1 of 31 (after re-read) |
| [I-RPT](/kb/india-gst/i-rpt/) | GST reports | 4120 | 180 | pass | done | not run | not run | 28 of 30, 6 rules then corrected | 0 of 27 (after re-read) |
| [I-CONST-SETUP](/kb/india-gst/i-const-setup/) | GST constants, custom fields, setup and shared utilities | 7028 | 555 | pass | done | not run | not run | 29 of 30, 1 rules then corrected | 0 of 21 (after re-read) |
| [I-REST](/kb/india-gst/i-rest/) | Income tax, audit trail, VAT and remaining India compliance modules | 4412 | 261 | pass | done | not run | not run | 28 of 30, 7 rules then corrected | 0 of 37 (after re-read) |
| [F-MODEL](/kb/framework/f-model/) | Framework document model: lifecycle, naming, mapping, rename and delete | 11398 | 468 | pass | done | not run | not run | 25 of 30, 15 rules then corrected | 1 of 51 (after re-read) |
| [F-PERM-FLOW](/kb/framework/f-perm-flow/) | Framework permissions, workflow, numeric helpers, trees and recurrence | 9591 | 571 | pass | done | not run | not run | 27 of 30, 23 rules then corrected | 3 of 31 (after re-read) |
| [L-REPAY](/kb/lending/l-repay/) | Loan repayment, schedules and repayment reposting | 7077 | 315 | pass | single pass | not run | not run | not run | not run |
| [L-LOAN](/kb/lending/l-loan/) | Loans, products, applications, disbursement and partners | 6709 | 348 | pass | single pass | not run | not run | not run | not run |
| [L-ACCRUAL](/kb/lending/l-accrual/) | Interest accrual, demands, restructuring, write-off and classification | 6481 | 396 | pass | single pass | not run | not run | not run | not run |
| [L-REST-1](/kb/lending/l-rest-1/) | Loan security, collateral, origination, integrations and reports (part 1) | 7363 | 413 | pass | single pass | not run | not run | not run | not run |
| [L-REST-2](/kb/lending/l-rest-2/) | Loan security, collateral, origination, integrations and reports (part 2) | 5451 | 236 | pass | single pass | not run | not run | not run | not run |
| [P-GATEWAYS](/kb/payments/p-gateways/) | Payment gateway integrations | 4754 | 267 | pass | done | not run | not run | 27 of 30, 6 rules then corrected | 2 of 30 (after re-read) |
