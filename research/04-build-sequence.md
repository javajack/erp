---
type: research
title: ERP build sequence and day-one decisions
created: 2026-12-26
updated: 2026-12-26
agent: claude-code
repo: erp
status: draft
tags: [erp, architecture, india, accounting]
---

# 04 — Build sequence and day-one decisions

## 1. Dependency graph

```mermaid
flowchart TD
  A[Platform: identity, org model, document engine, audit trail, workflow] --> B[Masters: party, item, chart of accounts, tax]
  B --> C[Kernel: general ledger, stock ledger, posting engine, tax engine]
  C --> D1[Accounting and billing with GST]
  C --> D2[Inventory]
  D1 --> D3[Sales and purchase orders]
  D2 --> D3
  D1 --> G[E-invoice, e-way bill, GST returns, TDS]
  D3 --> G
  D3 --> M[Manufacturing and job work]
  D1 --> F[Fixed assets, closing, Schedule III statements]
  D1 --> P[HR and payroll with India statutory]
  D3 --> X[CRM, projects, service, portals, verticals]
  F --> R[Analytics and planning]
  M --> R
  P --> R
```

## 2. Phases

| Phase | Deliver | Outcome |
|---|---|---|
| 0 | Platform: tenants, companies, GSTIN and branch model, roles, document engine, numbering, audit trail, workflow, API | Nothing a customer can use, but everything later stands on it |
| 1 | Masters, general ledger, party ledger with bill-wise matching, GST tax engine, sales and purchase invoices, receipts and payments, bank reconciliation, core registers and trial balance | Accounting and GST billing. Replaces a basic accounting package |
| 2 | Stock ledger with valuation, warehouses, batch and serial, sales and purchase orders, goods receipt and delivery, e-invoice, e-way bill, GSTR-1 and 3B data, GSTR-2B reconciliation, TDS | Trading and distribution businesses can run fully |
| 3 | Fixed assets with dual depreciation, period close, Schedule III statements, cost centres and budgets, multi-company and inter-company, MSME payables tracking | Audit-ready finance for companies |
| 4 | BOM, production planning, work orders, subcontracting and job work, costing, quality | Manufacturing |
| 5 | Employee master, attendance, leave, payroll with PF, ESI, professional tax, salary TDS, gratuity and bonus | HR and payroll |
| 6 | CRM, projects, service, portals, vertical packs, analytics and planning | Breadth and differentiation |

Phases 0 to 2 are the product. Phases 3 to 6 can be reordered by target customer; a services firm would pull projects and payroll ahead of manufacturing.

## 3. Decisions that cannot be retrofitted

Make these in phase 0, because changing them later means rewriting the kernel or migrating every customer's data.

1. Multi-tenant, multi-company and multi-GSTIN from the first table.
2. Append-only ledgers with reversal as the only correction.
3. One posting engine as the sole writer to both ledgers, in one database transaction.
4. Perpetual inventory (stock and general ledger always in step).
5. Dimensions on every ledger line.
6. Effective dating on taxes, prices and statutory rules.
7. Tax stored on document lines, computed by a pluggable engine.
8. Exact decimal money, central rounding.
9. Document links as first-class data (each document knows what it came from and what was made from it).
10. Audit log on by design, with no off switch.
11. Idempotency keys on every external call and every posting.
12. Multi-currency fields on every monetary document, even if only rupees are used at first.
13. Data and backups hosted in India.

## 4. Open questions

These change the block list and the order. Recommendations are given so work can proceed without waiting.

| Question | Why it matters | Recommendation |
|---|---|---|
| Is the goal to build a product, extend an open-source ERP, or select and implement one for a business? | Build means all of file 01 to 04 applies. Extending ERPNext or Odoo means the kernel exists and the work is India depth and verticals. Selection means these files become an evaluation checklist | Decide this first |
| Which segment: micro and small (up to ₹5 crore), small and mid (₹5 to 250 crore), or larger? | Below ₹5 crore there is no e-invoicing and users want speed and simplicity. Above it, e-invoicing, TDS depth, multi-GSTIN and audit features become mandatory | If building: aim at ₹5 to 100 crore, where accounting-only packages run out and large ERPs are too heavy |
| Which business type first? | See the matrix at the end of file 01 | Trading and distribution: needs phases 0 to 2 only and is the largest group |
| Horizontal or vertical? | A vertical (pharma distribution, textile trading, jewellery) needs fewer blocks but deeper ones | Start horizontal kernel, pick one vertical for the first real customers |
| Cloud, on-premise, or both? | Affects offline tolerance, data residency and the integration layer | Cloud hosted in India, with offline-tolerant billing screens |

## 5. Reference systems worth studying

| System | Study it for |
|---|---|
| ERPNext (open source, built in India) | A readable implementation of the kernel described here: documents post general ledger and stock ledger entries on submit; a separate India compliance app carries GST |
| Odoo (open source) | Modular app structure and localisation packs per country |
| Tally Prime | What Indian accountants expect: voucher idiom, speed, statutory reports |
| Zoho Books, Busy, Marg | Indian SME feature depth and vertical packs |
| SAP S/4HANA | Single line-item journal, account determination, document flow |
| Oracle Fusion | Rule-based subledger accounting between events and ledger |
| Microsoft Dynamics 365 Business Central | Posting groups as a clean account-determination design |
