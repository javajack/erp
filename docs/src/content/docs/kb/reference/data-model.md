---
title: "Data model catalogue"
description: "Every entity in the digested applications, by kind, with the most referenced ones."
pagefind: true
---


Generated from the document type definitions at the pinned commits. 1175 entities. The full list with links and child tables is in `entities.jsonl`; field-level detail is regenerated locally into `../extracted/<source>/doctypes.jsonl` and described per package in `../domains/`.

## Entities by source and kind

| Source | Transactions | Masters and logs | Tree masters | Child tables | Settings | Total | Fields |
|---|---|---|---|---|---|---|---|
| erpnext | 77 | 159 | 14 | 254 | 31 | 535 | 10641 |
| hrms | 55 | 44 | 1 | 55 | 6 | 161 | 2242 |
| india-compliance | 4 | 10 | 0 | 13 | 5 | 32 | 667 |
| lending | 32 | 27 | 0 | 40 | 2 | 101 | 1465 |
| payments | 0 | 6 | 0 | 0 | 4 | 10 | 67 |
| frappe | 1 | 178 | 0 | 122 | 35 | 336 | 3817 |

## Most referenced entities

Number of other entities holding a link to each. These are the anchors of the model.

| Entity | Referenced by |
|---|---|
| Company | 248 |
| DocType | 166 |
| Account | 113 |
| Item | 106 |
| User | 92 |
| Cost Center | 89 |
| Currency | 88 |
| UOM | 79 |
| Warehouse | 78 |
| Employee | 74 |
| Project | 71 |
| Department | 60 |
| Customer | 47 |
| Supplier | 35 |
| Loan | 34 |
| Address | 32 |
| Letter Head | 31 |
| Role | 30 |
| Module Def | 30 |
| Item Group | 29 |
| Designation | 29 |
| Contact | 27 |
| BOM | 26 |
| Price List | 25 |
| Loan Product | 24 |
| Customer Group | 21 |
| Territory | 21 |
| Batch | 21 |
| Sales Order | 21 |
| Mode of Payment | 20 |
| Bank Account | 18 |
| Terms and Conditions | 18 |
| Asset | 18 |
| Serial and Batch Bundle | 18 |
| Print Heading | 17 |
| Tax Category | 17 |
| Brand | 17 |
| Country | 17 |
| Branch | 17 |
| Loan Disbursement | 17 |
| Language | 16 |
| Material Request | 16 |
| Finance Book | 15 |
| Sales Invoice | 15 |
| Email Template | 15 |
| Salary Component | 15 |
| Print Format | 13 |
| Holiday List | 13 |
| Auto Repeat | 12 |
| Payment Terms Template | 12 |
| Email Account | 12 |
| Purchase Order | 12 |
| Operation | 12 |
| Item Tax Template | 11 |
| Leave Type | 11 |
| Employee Grade | 11 |
| UTM Campaign | 10 |
| Sales Partner | 10 |
| Incoterm | 10 |
| Tax Withholding Category | 9 |

## Transactions (documents with a submit and cancel lifecycle)

| Source | Entity | Module | Fields | Child tables | Package |
|---|---|---|---|---|---|
| erpnext | Bank Guarantee | Accounts | 30 | 0 |  |
| erpnext | Bank Transaction | Accounts | 37 | 1 |  |
| erpnext | Budget | Accounts | 41 | 1 |  |
| erpnext | Cashier Closing | Accounts | 12 | 1 |  |
| erpnext | Cost Center Allocation | Accounts | 7 | 1 |  |
| erpnext | Dunning | Accounts | 55 | 1 |  |
| erpnext | Exchange Rate Revaluation | Accounts | 13 | 1 |  |
| erpnext | Invoice Discounting | Accounts | 22 | 1 |  |
| erpnext | Journal Entry | Accounts | 74 | 2 |  |
| erpnext | Payment Entry | Accounts | 92 | 4 |  |
| erpnext | Payment Order | Accounts | 12 | 1 |  |
| erpnext | Payment Request | Accounts | 60 | 2 |  |
| erpnext | Period Closing Voucher | Accounts | 12 | 0 |  |
| erpnext | POS Closing Entry | Accounts | 31 | 4 |  |
| erpnext | POS Invoice | Accounts | 185 | 10 |  |
| erpnext | POS Invoice Merge Log | Accounts | 15 | 1 |  |
| erpnext | POS Opening Entry | Accounts | 16 | 1 |  |
| erpnext | Process Deferred Accounting | Accounts | 8 | 0 |  |
| erpnext | Process Payment Reconciliation | Accounts | 20 | 0 |  |
| erpnext | Process Period Closing Voucher | Accounts | 9 | 1 |  |
| erpnext | Process Subscription | Accounts | 3 | 0 |  |
| erpnext | Purchase Invoice | Accounts | 200 | 8 |  |
| erpnext | Repost Accounting Ledger | Accounts | 12 | 1 |  |
| erpnext | Repost Payment Ledger | Accounts | 12 | 1 |  |
| erpnext | Sales Invoice | Accounts | 233 | 11 |  |
| erpnext | Share Transfer | Accounts | 26 | 0 |  |
| erpnext | Unreconcile Payment | Accounts | 6 | 1 |  |
| erpnext | Asset | Assets | 77 | 1 |  |
| erpnext | Asset Capitalization | Assets | 39 | 3 |  |
| erpnext | Asset Depreciation Schedule | Assets | 25 | 1 |  |
| erpnext | Asset Maintenance Log | Assets | 23 | 0 |  |
| erpnext | Asset Movement | Assets | 11 | 1 |  |
| erpnext | Asset Repair | Assets | 38 | 2 |  |
| erpnext | Asset Shift Allocation | Assets | 10 | 1 |  |
| erpnext | Asset Value Adjustment | Assets | 17 | 0 |  |
| erpnext | Purchase Order | Buying | 158 | 6 |  |
| erpnext | Request for Quotation | Buying | 42 | 2 |  |
| erpnext | Supplier Quotation | Buying | 111 | 4 |  |
| erpnext | Supplier Scorecard Period | Buying | 12 | 2 |  |
| erpnext | Contract | CRM | 32 | 1 |  |
| erpnext | Maintenance Schedule | Maintenance | 24 | 2 |  |
| erpnext | Maintenance Visit | Maintenance | 32 | 1 |  |
| erpnext | Blanket Order | Manufacturing | 26 | 1 |  |
| erpnext | BOM | Manufacturing | 96 | 4 |  |
| erpnext | BOM Creator | Manufacturing | 44 | 3 |  |
| erpnext | BOM Update Log | Manufacturing | 11 | 1 |  |
| erpnext | Job Card | Manufacturing | 90 | 5 |  |
| erpnext | Production Plan | Manufacturing | 60 | 7 |  |
| erpnext | Sales Forecast | Manufacturing | 20 | 1 |  |
| erpnext | Work Order | Manufacturing | 91 | 3 |  |
| erpnext | Project Update | Projects | 9 | 1 |  |
| erpnext | Timesheet | Projects | 37 | 1 |  |
| erpnext | Installation Note | Selling | 23 | 1 |  |
| erpnext | Proforma Invoice | Selling | 29 | 1 |  |
| erpnext | Quotation | Selling | 130 | 8 |  |
| erpnext | Sales Order | Selling | 172 | 7 |  |
| erpnext | Transaction Deletion Record | Setup | 19 | 3 |  |
| erpnext | Delivery Note | Stock | 164 | 6 |  |
| erpnext | Delivery Trip | Stock | 23 | 1 |  |
| erpnext | Item Standard Cost | Stock | 9 | 0 |  |
| erpnext | Landed Cost Voucher | Stock | 20 | 4 |  |
| erpnext | Material Request | Stock | 40 | 1 |  |
| erpnext | Packing Slip | Stock | 22 | 1 |  |
| erpnext | Pick List | Stock | 35 | 1 |  |
| erpnext | Purchase Receipt | Stock | 149 | 5 |  |
| erpnext | Quality Inspection | Stock | 30 | 1 |  |
| erpnext | Repost Item Valuation | Stock | 33 | 0 |  |
| erpnext | Serial and Batch Bundle | Stock | 30 | 1 |  |
| erpnext | Shipment | Stock | 56 | 2 |  |
| erpnext | Stock Closing Entry | Stock | 7 | 0 |  |
| erpnext | Stock Entry | Stock | 87 | 2 |  |
| erpnext | Stock Reconciliation | Stock | 25 | 1 |  |
| erpnext | Stock Reservation Entry | Stock | 34 | 1 |  |
| erpnext | Subcontracting Inward Order | Subcontracting | 31 | 4 |  |
| erpnext | Subcontracting Order | Subcontracting | 58 | 4 |  |
| erpnext | Subcontracting Receipt | Subcontracting | 80 | 3 |  |
| erpnext | Telephony Call Type | Telephony | 2 | 0 |  |
| hrms | Appraisal | HR | 36 | 3 |  |
| hrms | Asset Request | HR | 16 | 0 |  |
| hrms | Attendance | HR | 28 | 0 |  |
| hrms | Attendance Request | HR | 16 | 0 |  |
| hrms | Bank Details Change Request | HR | 17 | 0 |  |
| hrms | Compensatory Leave Request | HR | 14 | 0 |  |
| hrms | Employee Advance | HR | 29 | 0 |  |
| hrms | Employee Grievance | HR | 26 | 0 |  |
| hrms | Employee Onboarding | HR | 21 | 1 |  |
| hrms | Employee Performance Feedback | HR | 21 | 1 |  |
| hrms | Employee Promotion | HR | 36 | 2 |  |
| hrms | Employee Referral | HR | 26 | 0 |  |
| hrms | Employee Separation | HR | 18 | 1 |  |
| hrms | Employee Transfer | HR | 13 | 1 |  |
| hrms | Exit Interview | HR | 26 | 1 |  |
| hrms | Expense Claim | HR | 59 | 3 |  |
| hrms | Full and Final Statement | HR | 24 | 2 |  |
| hrms | Holiday List Assignment | HR | 12 | 0 |  |
| hrms | Interview | HR | 23 | 1 |  |
| hrms | Interview Feedback | HR | 13 | 1 |  |
| hrms | Job Offer | HR | 62 | 3 |  |
| hrms | Leave Adjustment | HR | 20 | 0 |  |
| hrms | Leave Allocation | HR | 28 | 1 |  |
| hrms | Leave Application | HR | 29 | 0 |  |
| hrms | Leave Encashment | HR | 31 | 0 |  |
| hrms | Leave Ledger Entry | HR | 15 | 0 |  |
| hrms | Leave Policy | HR | 5 | 1 |  |
| hrms | Leave Policy Assignment | HR | 12 | 0 |  |
| hrms | Overtime Slip | HR | 18 | 1 |  |
| hrms | Shift Assignment | HR | 17 | 0 |  |
| hrms | Shift Request | HR | 11 | 0 |  |
| hrms | Shift Schedule | HR | 6 | 1 |  |
| hrms | Staffing Plan | HR | 11 | 1 |  |
| hrms | Training Event | HR | 26 | 1 |  |
| hrms | Training Feedback | HR | 11 | 0 |  |
| hrms | Training Result | HR | 5 | 1 |  |
| hrms | Travel Request | HR | 31 | 2 |  |
| hrms | Vehicle Log | HR | 21 | 1 |  |
| hrms | Additional Salary | Payroll | 23 | 0 |  |
| hrms | Arrear | Payroll | 16 | 1 |  |
| hrms | Employee Benefit Application | Payroll | 19 | 1 |  |
| hrms | Employee Benefit Claim | Payroll | 16 | 0 |  |
| hrms | Employee Incentive | Payroll | 13 | 0 |  |
| hrms | Employee Other Income | Payroll | 11 | 0 |  |
| hrms | Employee Tax Exemption Declaration | Payroll | 14 | 1 |  |
| hrms | Employee Tax Exemption Proof Submission | Payroll | 18 | 1 |  |
| hrms | Gratuity | Payroll | 23 | 0 |  |
| hrms | Income Tax Slab | Payroll | 16 | 2 |  |
| hrms | Payroll Correction | Payroll | 21 | 1 |  |
| hrms | Payroll Entry | Payroll | 45 | 1 |  |
| hrms | Retention Bonus | Payroll | 14 | 0 |  |
| hrms | Salary Slip | Payroll | 99 | 4 |  |
| hrms | Salary Structure | Payroll | 31 | 2 |  |
| hrms | Salary Structure Assignment | Payroll | 32 | 2 |  |
| hrms | Salary Withholding | Payroll | 21 | 1 |  |
| india-compliance | Bill of Entry | GST India | 45 | 2 |  |
| india-compliance | ISD Distribution Invoice | GST India | 65 | 2 |  |
| india-compliance | ISD Recipient Invoice | GST India | 65 | 2 |  |
| india-compliance | C-Form | VAT India | 13 | 1 |  |
| lending | Bulk Repayment Log | Loan Management | 12 | 0 |  |
| lending | Loan | Loan Management | 94 | 2 |  |
| lending | Loan Accrual Repost | Loan Management | 7 | 1 |  |
| lending | Loan Adjustment | Loan Management | 10 | 1 |  |
| lending | Loan Application | Loan Management | 57 | 3 |  |
| lending | Loan Balance Adjustment | Loan Management | 19 | 0 |  |
| lending | Loan Demand | Loan Management | 42 | 0 |  |
| lending | Loan Disbursement | Loan Management | 50 | 1 |  |
| lending | Loan Installment Skip Request | Loan Management | 20 | 1 |  |
| lending | Loan Interest Accrual | Loan Management | 40 | 0 |  |
| lending | Loan Refund | Loan Management | 18 | 0 |  |
| lending | Loan Repayment | Loan Management | 73 | 3 |  |
| lending | Loan Repayment Repost | Loan Management | 16 | 2 |  |
| lending | Loan Repayment Schedule | Loan Management | 51 | 2 |  |
| lending | Loan Restructure | Loan Management | 74 | 2 |  |
| lending | Loan Security Assignment | Loan Management | 24 | 1 |  |
| lending | Loan Security Deposit | Loan Management | 10 | 0 |  |
| lending | Loan Security Price Update | Loan Management | 8 | 1 |  |
| lending | Loan Security Release | Loan Management | 15 | 1 |  |
| lending | Loan Security Sale | Loan Management | 32 | 2 |  |
| lending | Loan Transfer | Loan Management | 11 | 1 |  |
| lending | Loan Write Off | Loan Management | 18 | 0 |  |
| lending | Process Collection Dunning | Loan Management | 5 | 0 |  |
| lending | Process Loan Accounting | Loan Management | 12 | 1 |  |
| lending | Process Loan Classification | Loan Management | 8 | 0 |  |
| lending | Process Loan Demand | Loan Management | 6 | 0 |  |
| lending | Process Loan Interest Accrual | Loan Management | 7 | 0 |  |
| lending | Process Loan Restructure Limit | Loan Management | 2 | 0 |  |
| lending | Process Loan Security Shortfall | Loan Management | 4 | 0 |  |
| lending | Credit Bureau Report | Loan Origination | 16 | 0 |  |
| lending | Loan Decision | Loan Origination | 23 | 0 |  |
| lending | Loan Lead | Loan Origination | 45 | 0 |  |
