---
title: "Glossary"
description: "Terms and abbreviations used in this specification."
sidebar:
  order: 4
---

## Platform terms

| Term | Meaning |
|---|---|
| Tenant | One customer account of the platform; holds one or more groups |
| Group | A set of legal entities under common ownership or management |
| Legal entity | A person in law that keeps books: proprietor, partnership, LLP, company, trust and so on |
| Registration | A tax or statutory identity held by an entity, for example a GSTIN with dated coverage. Key by registration and purpose, not state alone [review S5-55] |
| Branch | A place of business or internal unit of an entity |
| Kernel | Organisation model, configuration, documents, posting engine, ledger, open items and tax engine |
| Posting engine | Turns business events into balanced journal entries by versioned rules |
| Account role | Stable code saying what an account is for; rules refer to roles, not account names |
| Open item | An unsettled receivable or payable line that payments are matched against |
| Dimension | A tag on a journal line for analysis: branch, cost centre, project |
| Book | A parallel set of ledger entries for a purpose: statutory, tax, management |
| Rule pack | A versioned bundle of statutory or industry behaviour delivered as data |
| Decision table | A table of conditions and outcomes evaluated by the rules engine |
| Effective dating | Recording from when a value or rule applies, separately from when it was entered |
| Proposal | A document or action prepared by an agent or import, awaiting acceptance |
| Preview | A dry run that shows exactly what an operation would do without doing it |
| Idempotency key | A scoped key for retries of one unchanged request [review S5-56] |
| Source key | Stable source event identity across clients and retries. Similar bills can have different identities |
| Acknowledgement | Evidence from the issuer of the stage reached. Receipt alone need not mean final success |
| Operation registry | The single definition of every action, from which API, MCP tools and forms are generated |
| Autonomy level | How far an agent may act alone for a capability: from off through suggestion and proposal to action within grants [review S5-55] |
| Feed | A structured stream of values from an operational system |
| Clearing account | Temporary account reconciled by item. Fully settled items clear to zero while timing differences and disputes remain visible [review S5-55] |
| Tie-out | A reconciliation proving migrated or fed data agrees with its source |

## Accounting and finance

| Term | Meaning |
|---|---|
| CoA | Chart of accounts |
| GL | General ledger |
| AR / AP | Accounts receivable / accounts payable |
| TB | Trial balance |
| P&L | Statement of profit and loss |
| Accrual | Recognising income or expense when earned or incurred, not when cash moves |
| Contra | An account that offsets another, such as accumulated depreciation |
| Reversal | A new entry that cancels an earlier one; the platform never edits posted entries |
| WIP | Work in progress |
| PPE / CWIP | Property, plant and equipment / capital work in progress |
| ECL | Expected credit loss |
| AS / Ind AS | Accounting Standards / Indian Accounting Standards (converged with IFRS) |
| Schedule III | Format of company financial statements under the Companies Act |
| Consolidation | Combining entities' statements and eliminating dealings between them |

## India tax and law

| Term | Meaning |
|---|---|
| GST | Goods and services tax |
| CGST / SGST / UTGST / IGST | Central, state, union-territory and integrated GST components |
| GSTIN | GST identification number; one per registration |
| HSN / SAC | Classification codes for goods / services |
| ITC | Input tax credit |
| RCM | Reverse charge mechanism: the recipient pays the tax |
| IRP / IRN | Invoice registration portal / invoice reference number (e-invoicing) |
| EWB | E-way bill, a movement document for goods |
| GSTR-1, 3B, 2B, 9 | Outward supplies return, summary return, auto-drafted credit statement, annual return |
| IMS | Invoice management system on the GST portal |
| ISD | Input service distributor |
| AATO | Aggregate annual turnover |
| GSP / ASP | GST Suvidha provider / application service provider |
| TDS / TCS | Tax deducted at source / tax collected at source |
| PAN / TAN | Permanent account number / tax deduction account number |
| MCA / ROC | Ministry of Corporate Affairs / Registrar of Companies |
| LLP | Limited liability partnership |
| HUF | Hindu undivided family |
| MSME / Udyam | Micro, small and medium enterprise / its registration |
| PF / EPF, ESI | Provident fund, employees' state insurance |
| PT / LWF | Professional tax / labour welfare fund |
| DPDP | Digital Personal Data Protection Act 2023 |
| CERT-In | Indian Computer Emergency Response Team |
| UPI | Unified Payments Interface |
| CA | Chartered accountant |

## Technology

| Term | Meaning |
|---|---|
| API | Application programming interface |
| MCP | Model Context Protocol, a standard for giving AI clients tools and data |
| OAuth | A standard for delegated authorisation |
| Webhook | A signed call the platform makes to a subscriber when something happens |
| RLS | Row-level security in the database |
| Outbox | A pattern that records events in the same transaction as the data change |
