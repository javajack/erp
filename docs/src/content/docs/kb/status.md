---
title: "Coverage and audit status"
description: "Per-package results of the mechanical checks and the independent audits."
sidebar:
  order: 3
pagefind: true
---


Generated from the verification and audit files. Rules in total: **14,494**. First audit: **544 of 898** sampled rules fully faithful. Second audit, after corrections, on rules not sampled before: **21 of 60**.

| Package | Area | Lines | Rules | Mechanical check | Audit 1 faithful | Audit 2 faithful | Behaviours missed in whole-function checks |
|---|---|---:|---:|---|---|---|---|
| [E-CTL-ACC](/kb/accounting/e-ctl-acc/) | Accounts controller and tax totals | 7387 | 464 | pass | 39 of 70 | 7 of 20 | 14 of 73 |
| [E-CTL-TRADE](/kb/trade/e-ctl-trade/) | Buying, selling, returns and status tracking controllers | 7002 | 499 | pass | 48 of 70 | not run | 9 of 78 (round 1) |
| [E-CTL-STOCK](/kb/inventory/e-ctl-stock/) | Stock and subcontracting controllers | 7462 | 435 | pass | 48 of 70 | not run | 7 of 72 (round 1) |
| [E-ACC-BUDGET](/kb/accounting/e-acc-budget/) | Budgets, subscriptions, dunning, statements and report templates | 7537 | 309 | fail | not run | not run | not run |
| [E-CTL-MISC](/kb/trade/e-ctl-misc/) | Link queries, trends, item variants and other shared controllers | 3303 | 0 | not run | not run | not run | not run |
| [E-ACC-GL](/kb/accounting/e-acc-gl/) | General ledger, payment ledger, party and deferred accounting | 6607 | 381 | pass | 40 of 70 | 7 of 20 | 6 of 57 |
| [E-ACC-STRUCT](/kb/accounting/e-acc-struct/) | Accounts, periods, cost centres, dimensions, closing and reposting | 6838 | 434 | pass | not run | not run | not run |
| [E-ACC-SINV](/kb/accounting/e-acc-sinv/) | Sales invoice and point of sale | 8542 | 814 | pass | 38 of 70 | not run | 9 of 86 (round 1) |
| [E-ACC-PINV-JE](/kb/accounting/e-acc-pinv-je/) | Purchase invoice, journal entry, revaluation and related | 7015 | 759 | pass | 40 of 70 | not run | 48 of 145 (round 1) |
| [E-ACC-PAY](/kb/accounting/e-acc-pay/) | Payments, reconciliation, payment requests and terms | 8739 | 537 | pass | 40 of 70 | not run | 16 of 115 (round 1) |
| [E-ACC-BANK](/kb/accounting/e-acc-bank/) | Banking, statement import and bank reconciliation | 6498 | 387 | pass | not run | not run | not run |
| [E-ACC-PRICE-TAX](/kb/accounting/e-acc-price-tax/) | Pricing rules, promotions, tax rules, tax templates and tax withholding | 6225 | 516 | pass | not run | not run | not run |
| [E-ACC-RPT-CORE-1](/kb/accounting/e-acc-rpt-core-1/) | Financial statements, ledgers and receivable or payable reports (part 1) | 7244 | 0 | not run | not run | not run | not run |
| [E-ACC-RPT-CORE-2](/kb/accounting/e-acc-rpt-core-2/) | Financial statements, ledgers and receivable or payable reports (part 2) | 5688 | 0 | not run | not run | not run | not run |
| [E-ACC-RPT-OTHER](/kb/accounting/e-acc-rpt-other/) | Registers, margin, tax and other accounting reports | 8713 | 0 | not run | not run | not run | not run |
| [E-ACC-REST](/kb/accounting/e-acc-rest/) | Remaining accounting documents and helpers | 1259 | 98 | fail | not run | not run | not run |
| [E-STK-LEDGER](/kb/inventory/e-stk-ledger/) | Stock ledger, valuation, bins, reposting and stock closing | 10742 | 496 | pass | 45 of 70 | not run | 29 of 104 (round 1) |
| [E-STK-SERIAL](/kb/inventory/e-stk-serial/) | Serial numbers, batches and serial-batch bundles | 8007 | 328 | pass | not run | not run | not run |
| [E-STK-ENTRY](/kb/inventory/e-stk-entry/) | Stock entry | 8379 | 421 | pass | not run | not run | not run |
| [E-STK-RCPT-DLV](/kb/inventory/e-stk-rcpt-dlv/) | Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection | 9010 | 1007 | pass | not run | not run | not run |
| [E-STK-ITEM](/kb/inventory/e-stk-item/) | Items, item details lookup, prices, warehouses and stock settings | 8985 | 505 | pass | not run | not run | not run |
| [E-STK-PLAN](/kb/inventory/e-stk-plan/) | Pick lists, reservation, reconciliation, material requests and putaway | 9423 | 421 | pass | not run | not run | not run |
| [E-STK-RPT-1](/kb/inventory/e-stk-rpt-1/) | Stock reports (part 1) | 6849 | 0 | not run | not run | not run | not run |
| [E-STK-RPT-2](/kb/inventory/e-stk-rpt-2/) | Stock reports (part 2) | 7455 | 0 | not run | not run | not run | not run |
| [E-STK-REST](/kb/inventory/e-stk-rest/) | Remaining stock documents, pages and helpers | 2266 | 0 | not run | not run | not run | not run |
| [E-MFG-WO](/kb/manufacturing/e-mfg-wo/) | Work orders and job cards | 8315 | 0 | not run | not run | not run | not run |
| [E-MFG-BOM-PLAN](/kb/manufacturing/e-mfg-bom-plan/) | Bills of material, production planning and scheduling | 10338 | 0 | not run | not run | not run | not run |
| [E-MFG-REST](/kb/manufacturing/e-mfg-rest/) | Remaining manufacturing documents and reports | 7845 | 0 | not run | not run | not run | not run |
| [E-SUBCON](/kb/inventory/e-subcon/) | Subcontracting | 4653 | 0 | not run | not run | not run | not run |
| [E-BUY](/kb/trade/e-buy/) | Buying | 7878 | 108 | fail | not run | not run | not run |
| [E-SELL-ORDER](/kb/trade/e-sell-order/) | Sales orders, quotations and related selling documents | 6397 | 94 | fail | not run | not run | not run |
| [E-SELL-REST](/kb/trade/e-sell-rest/) | Remaining selling documents and reports | 5830 | 0 | not run | not run | not run | not run |
| [E-ASSETS](/kb/assets-projects/e-assets/) | Fixed assets | 8737 | 276 | fail | not run | not run | not run |
| [E-PROJECTS](/kb/assets-projects/e-projects/) | Projects and timesheets | 6479 | 0 | not run | not run | not run | not run |
| [E-SETUP](/kb/setup-crm/e-setup/) | Company, masters, authorisation and setup | 8175 | 0 | not run | not run | not run | not run |
| [E-CRM](/kb/setup-crm/e-crm/) | CRM | 5744 | 0 | not run | not run | not run | not run |
| [E-SUPPORT-ETC](/kb/setup-crm/e-support-etc/) | Support, maintenance, quality and telephony | 5545 | 0 | not run | not run | not run | not run |
| [E-MISC](/kb/setup-crm/e-misc/) | Regional, utilities, integrations, portal and root modules | 10625 | 0 | not run | not run | not run | not run |
| [H-LEAVE](/kb/hr/h-leave/) | Leave management and holidays | 5860 | 398 | pass | not run | not run | not run |
| [H-ATTEND](/kb/hr/h-attend/) | Attendance, shifts, check-ins and overtime | 4584 | 347 | pass | not run | not run | not run |
| [H-CLAIMS-LIFECYCLE](/kb/hr/h-claims-lifecycle/) | Expense claims, advances, full and final settlement and employee lifecycle | 5803 | 614 | pass | not run | not run | not run |
| [H-HR-RPT](/kb/hr/h-hr-rpt/) | HR reports and pages | 5399 | 0 | not run | not run | not run | not run |
| [H-RECRUIT-PERF](/kb/hr/h-recruit-perf/) | Recruitment, appraisal, training and remaining HR documents | 4243 | 0 | not run | not run | not run | not run |
| [H-PAY-SLIP](/kb/payroll/h-pay-slip/) | Salary structures, components and salary slip calculation | 6041 | 382 | pass | 46 of 70 | 7 of 20 | 8 of 41 |
| [H-PAY-RUN-TAX](/kb/payroll/h-pay-run-tax/) | Payroll runs, income tax, benefits, gratuity and payroll reports | 6068 | 612 | pass | 42 of 70 | not run | 25 of 74 (round 1) |
| [H-REST](/kb/hr/h-rest/) | India payroll rules, APIs, setup and hooks | 3571 | 208 | pass | not run | not run | not run |
| [I-TXN](/kb/india-gst/i-txn/) | GST on transactions: validation, tax determination, ineligible credit and overrides | 7102 | 302 | pass | 45 of 64 | not run | 14 of 82 (round 1) |
| [I-EINV-EWB](/kb/india-gst/i-einv-ewb/) | E-invoice, e-way bill, GSTIN and PAN checks and the government API clients | 8112 | 461 | pass | 34 of 70 | not run | 23 of 95 (round 1) |
| [I-GSTR1](/kb/india-gst/i-gstr1/) | GSTR-1: data, sections, books mapping, filing and logs | 8264 | 275 | pass | 39 of 64 | not run | 16 of 71 (round 1) |
| [I-GSTR2-RECO](/kb/india-gst/i-gstr2-reco/) | Inward supplies, GSTR-2A and 2B, purchase reconciliation and invoice management | 7023 | 263 | pass | not run | not run | not run |
| [I-GSTR3B-ISD](/kb/india-gst/i-gstr3b-isd/) | GSTR-3B, input service distribution, ITC-04, bill of entry and return export | 7260 | 369 | pass | not run | not run | not run |
| [I-RPT](/kb/india-gst/i-rpt/) | GST reports | 4120 | 170 | fail | not run | not run | not run |
| [I-CONST-SETUP](/kb/india-gst/i-const-setup/) | GST constants, custom fields, setup and shared utilities | 7028 | 552 | fail | not run | not run | not run |
| [I-REST](/kb/india-gst/i-rest/) | Income tax, audit trail, VAT and remaining India compliance modules | 4412 | 252 | fail | not run | not run | not run |
| [F-MODEL](/kb/framework/f-model/) | Framework document model: lifecycle, naming, mapping, rename and delete | 11398 | 0 | not run | not run | not run | not run |
| [F-PERM-FLOW](/kb/framework/f-perm-flow/) | Framework permissions, workflow, numeric helpers, trees and recurrence | 9591 | 0 | not run | not run | not run | not run |
| [L-REPAY](/kb/lending/l-repay/) | Loan repayment, schedules and repayment reposting | 7077 | 0 | not run | not run | not run | not run |
| [L-LOAN](/kb/lending/l-loan/) | Loans, products, applications, disbursement and partners | 6709 | 0 | not run | not run | not run | not run |
| [L-ACCRUAL](/kb/lending/l-accrual/) | Interest accrual, demands, restructuring, write-off and classification | 6481 | 0 | not run | not run | not run | not run |
| [L-REST-1](/kb/lending/l-rest-1/) | Loan security, collateral, origination, integrations and reports (part 1) | 7363 | 0 | not run | not run | not run | not run |
| [L-REST-2](/kb/lending/l-rest-2/) | Loan security, collateral, origination, integrations and reports (part 2) | 5451 | 0 | not run | not run | not run | not run |
| [P-GATEWAYS](/kb/payments/p-gateways/) | Payment gateway integrations | 4754 | 0 | not run | not run | not run | not run |
