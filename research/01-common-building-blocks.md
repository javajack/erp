---
type: research
title: Common building blocks of an ERP
created: 2026-12-26
updated: 2026-12-26
agent: claude-code
repo: erp
status: draft
tags: [erp, architecture, india, accounting]
---

# 01 — Common building blocks of an ERP

## 1. What an ERP is, structurally

An ERP is three things sharing one database:

- **one set of masters** (who we deal with, what we sell and buy, how we are organised),
- **one flow of business documents** (order, delivery, invoice, payment) where each document is created from the previous one,
- **ledgers** that every document posts into (quantity in the stock ledger, money in the general ledger).

The value is the integration, not any single module. A standalone billing tool, inventory tool and accounting tool have the same features; the ERP removes the re-keying and reconciliation between them.

ERP has two historical roots. One is materials planning (MRP in the 1960s-70s, then MRP II; Gartner coined "ERP" in 1990 for the widened scope). The other is financial accounting (SAP's first product in 1973 was a real-time financial accounting system). ERP is what you get when the materials root and the money root are joined. This matters for the "what is the core" question in file 03.

## 2. The five layers

| Layer | Name | Contains | Changes how often |
|---|---|---|---|
| E | Insight and experience | Reports, dashboards, portals, mobile, planning | Constantly |
| D | Process modules | Sales, purchase, inventory, manufacturing, HR, projects, assets | Per business need |
| C | Kernel | General ledger, stock ledger, posting engine, tax engine, pricing engine | Rarely, and carefully |
| B | Master data | Organisation, parties, items, chart of accounts, tax masters | Slowly |
| A | Platform | Identity, permissions, document engine, workflow, audit trail, integration | Rarely |

Dependencies point downward only. A module in layer D may depend on anything in C, B or A; nothing in C may depend on D.

## 3. Layer A — Platform

| Block | What it does | Why it cannot be skipped |
|---|---|---|
| Identity and access | Login, roles, permissions down to company, branch and document level | Segregation of duties is an audit requirement, not a nicety |
| Organisation model | Tenant, company (legal entity), branch, warehouse, department, cost centre | Every transaction must know which legal and tax entity it belongs to |
| Document engine | Draft, submit, cancel, amend; numbering series; attachments; links from one document to the next | This is the shared machinery behind every voucher, order and invoice |
| Workflow and approvals | Maker-checker, amount-based approval chains, delegation | Controls over purchasing and payments |
| Audit trail | Who changed what and when, on every record; cannot be switched off | Legal requirement in many countries, including India |
| Period and lock control | Fiscal years, period open and close, back-date locks | Without it, closed books keep changing |
| Reporting and print engine | Query builder, financial report builder, PDF and print formats | Every module needs the same thing |
| Integration layer | REST API, webhooks, bulk import and export, background jobs with retry | Banks, tax portals, e-commerce, payment gateways |
| Customisation | Custom fields, forms, scripts, per-tenant settings | No two businesses run the same process |
| Localisation framework | Pluggable country packs: tax rules, formats, statutory reports, chart of accounts templates | Keeps country logic out of the kernel |
| Data tools | Opening balances, migration, archiving, backup | Go-live and long-term retention |

## 4. Layer B — Master data

| Master | Key content | Notes |
|---|---|---|
| Organisation | Companies, branches, warehouses, cost centres, projects | Decide multi-company on day one |
| Party | Customers, suppliers, employees, contacts, addresses, tax registrations, credit terms | One party can be both customer and supplier |
| Item | Goods and services, units and conversions, variants, batches, serials, item groups, tax category | The most-referenced master in the system |
| Price | Price lists, discounts, schemes, customer-specific rates, validity dates | |
| Chart of accounts | Account tree, account types, control accounts, opening balances | Template per country and entity type |
| Tax | Tax codes, rates with effective dates, tax categories, withholding categories | Rates change; date-effective from the start |
| Currency | Currencies, exchange rates by date and rate type | |
| Bank and payment | Bank accounts, payment terms, payment modes | |
| Production | Bills of material, routings, work centres | Manufacturing only |
| HR | Employee, grade, salary structure, holiday calendar, shifts | Payroll only |

## 5. Layer C — Kernel

| Block | What it does |
|---|---|
| General ledger | Append-only double-entry journal. Every line carries account, amount, party, dimensions, source document |
| Stock ledger | Append-only record of every quantity movement, with valuation (FIFO, moving average, or batch-wise) |
| Posting engine | Turns a submitted business document into ledger entries using account-determination rules. The only writer to the ledgers |
| Sub-ledgers | Receivables, payables, bank, fixed-asset register, payroll. Each reconciles to a control account in the general ledger |
| Open-item matching | Matches payments to invoices, advances to bills, credit notes to invoices |
| Tax engine | Decides which taxes apply to a document line, at what rate, and stores the result on the line |
| Pricing engine | Resolves price, discount and scheme for a line |
| Dimensions | Cost centre, project, branch and custom tags carried on every ledger line |
| Multi-currency | Transaction, company and reporting currency; realised and unrealised exchange differences |

## 6. Layer D — Process modules

Each module is a chain of documents. Listed as value streams:

| Value stream | Document chain | Posts to |
|---|---|---|
| Order to cash | Lead, quotation, sales order, delivery, sales invoice, receipt, return or credit note | Stock ledger, receivables, revenue, tax |
| Procure to pay | Requisition, RFQ, purchase order, goods receipt, purchase invoice (three-way match), payment, debit note | Stock ledger, payables, expense, tax |
| Inventory and warehouse | Transfers, reservations, reorder, cycle count, batch and serial tracking, bins, quality inspection | Stock ledger, stock adjustment accounts |
| Plan to produce | BOM, production plan (MRP), work order, material issue, job card, finished goods receipt, subcontracting | Stock ledger, work-in-progress, cost of production |
| Record to report | Journals, bank reconciliation, accruals, revaluation, period close, consolidation, financial statements, budgets | General ledger |
| Acquire to retire | Asset purchase, capitalisation, depreciation, transfer, disposal, maintenance | Asset register, general ledger |
| Hire to retire | Onboarding, attendance, leave, payroll run, expense claims, loans, full-and-final settlement | Payroll sub-ledger, general ledger |
| Project to profit | Project, tasks, timesheets, project billing, work-in-progress, revenue recognition | Receivables, revenue, cost |
| Service | Tickets, service contracts, warranty, field visits | Receivables when billable |
| Treasury | Cash position, bank integration, loans, cash forecast | Bank, general ledger |

Optional extensions sit on top of these: CRM, point of sale, e-commerce connectors, distribution management, transport, contracts, vendor and customer portals.

## 7. Layer E — Insight and experience

- Financial statements, registers, ageing, stock and margin reports
- Dashboards and KPIs, drill-down from a figure to the source document
- Planning and forecasting (demand, cash, budget versus actual)
- Portals for customers, vendors and employees; mobile apps
- Alerts, scheduled reports, natural-language query

## 8. Cross-cutting concerns

These are not modules. They are properties every block must have, and they are very expensive to add later.

- **Multi-company and inter-company** transactions, with elimination on consolidation
- **Multi-currency** on every monetary document
- **Dimensions** on every ledger line
- **Effective dating** for prices, taxes, salary structures and policies
- **Immutability**: posted entries are corrected by reversal, never by edit
- **Idempotent integration**: a retried API call must not create a second invoice or payment
- **Precision and rounding** rules for money and quantity, fixed centrally
- **Traceability**: from any ledger line back to its document, and from any document forward and backward through its chain

## 9. Localisation is a general block, and India is one instance of it

Every country needs: a tax engine configuration, statutory invoice formats, statutory returns, a chart of accounts template, payroll rules, bank file formats, and number, date and language formats. Many countries now also require invoices to be reported to or cleared by the tax authority as they are issued (Italy, Mexico, Brazil, Saudi Arabia, India). Once a country does that, tax compliance moves from the reporting layer into the transaction path. India is firmly in that group, which is why file 02 is long.

## 10. Which business needs which blocks

| Block | Trading | Manufacturing | Services | Retail | Distribution |
|---|---|---|---|---|---|
| Platform, masters, kernel | Required | Required | Required | Required | Required |
| Accounting and tax | Required | Required | Required | Required | Required |
| Sales and purchase | Required | Required | Sales only | Required | Required |
| Inventory | Required | Required | Rare | Required | Required |
| Manufacturing | No | Required | No | No | Light (kitting) |
| Projects and timesheets | No | Sometimes | Required | No | No |
| Point of sale | No | No | No | Required | Van sales |
| Fixed assets | Light | Required | Light | Light | Light |
| HR and payroll | By size | By size | Required | By size | By size |

The first two rows are required for every business type. That is the practical form of the answer in file 03.
