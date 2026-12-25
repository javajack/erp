---
title: "Master data"
description: "Parties, accounts, billing catalogue, banks and the sharing of masters across entities."
sidebar:
  order: 8
---

Master data is what transactions refer to. Getting its shape right is what keeps the transaction screens short and the rules simple.

## Sharing model

Each master record is owned at one level and **extended** at lower levels.

| Master | Owned at | Extended per entity with | Extended per branch with |
|---|---|---|---|
| Party | Tenant | Control account, credit limit, payment terms, withholding profile, opening balance | Price list, salesperson |
| Account | Chart of accounts (shared by entities that choose the same chart) | Active flag, opening balance | Active flag |
| Catalogue item | Tenant | Income and expense category mapping, tax class override | Price |
| Bank or cash account | Legal entity | | Owning branch |
| Dimension value | Tenant or entity | Active flag, validity | Active flag |
| Tax registration | Legal entity | | Coverage links |

One party record for a supplier that deals with three group companies means one place for its PAN, GSTINs and bank details, and three small extensions for terms and balances.

## Party

A party is any person or organisation the business transacts with. Roles are flags on one record: customer, supplier, employee, bank, lender, investor, director or partner, government authority.

| Group of fields | Contents |
|---|---|
| Identity | Legal name, trade name, constitution, PAN, date of incorporation or birth |
| Tax registrations | Any number of GSTINs each with state, registration kind and validity; overseas tax number; unregistered flag |
| Addresses | Billing, shipping and place-of-supply addresses with state codes; one party may have many |
| Contacts | People, emails, phones, messaging consent |
| Banking | Bank accounts with verification status, UPI handles, virtual account assigned for collections |
| Commercial | Payment terms, credit limit and days, price list, currency, salesperson, party group |
| Withholding | Categories that apply, PAN status, lower-deduction certificates with validity and limit, declarations received |
| Classification | Micro, small or medium enterprise status with registration number and date; related-party flag and relationship; resident or non-resident |
| Compliance signals | Registration status at the tax portal, return-filing regularity, last verified date |
| Links | Network link if the party is also a tenant on the platform |

Verification is built in: PAN and GSTIN formats and checksums, optional lookup against the official verification services, duplicate detection on PAN, GSTIN, bank account and name similarity, and a history of every change with who made it.

## Accounts

An account has: code, name, parent, **type** (asset, liability, equity, income, expense), **sub-type** (bank, cash, receivable control, payable control, tax, fixed asset, accumulated depreciation, inventory, revenue, direct expense, indirect expense, and so on), normal balance, currency restriction, flags (control account, tax account, reconcilable, postable), required dimensions, statutory-statement mapping and validity dates.

The sub-type and **role tags** are what rules use. A posting rule asks for "the output CGST account for this registration", not for account 2310. Role tags let a tenant rename and renumber freely without breaking any rule.

Templates, statutory mappings and industry variants are in [Chart of accounts](/core/chart-of-accounts/).

## Billing catalogue

Invoices need lines; lines need a description, a tax classification and a price. The platform keeps a light **catalogue** for this and deliberately stops short of inventory.

| Field | Purpose |
|---|---|
| Name, description, unit | What prints on the document |
| Kind | Goods or service |
| Classification code | HSN for goods, SAC for services; validated against the official list by the country pack |
| Tax class | Drives tax determination; rate is looked up by date, never stored on the item |
| Income category, expense category | Drive account determination |
| Default price, price lists | Optional |
| External reference | The item's key in the POS, inventory or e-commerce system that owns stock |

Stock quantities, batches, serials, bins, bills of material and valuation remain in the operational system. Their accounting effect arrives through the [external sub-ledger interface](/core/external-subledgers/).

## Banks, cash and payment instruments

| Record | Fields |
|---|---|
| Bank account | Bank, branch, account number, IFSC, type (current, cash credit, overdraft, savings, escrow), currency, ledger account, owning branch, authorised signatories, limits, feed connection |
| Cash account | Location, custodian, ledger account, float limit, count schedule |
| Clearing accounts | Card, UPI, wallet, aggregator and payment-gateway settlements in transit, one per provider per branch as needed |
| Cheque books and instruments | Series, issued, cleared, cancelled, post-dated cheques received and given |
| Payment methods | Mapping of each tender type to a ledger account and a settlement expectation (who pays, after how many days, net of what fees) |

## Other masters

| Master | Used for |
|---|---|
| Payment terms | Due dates, instalments, early-payment discount |
| Income and expense categories | The business vocabulary that account determination maps to accounts |
| Asset categories | Depreciation method and life per layer |
| Withholding categories | Stable internal codes for kinds of payment, mapped by the country pack to the legal provision in force on the date |
| Employee | Minimal record for payroll accounting, claims and advances; full HR data stays in the payroll system |
| Loan and facility | Lender, limit, rate, schedule, security |
| Document templates | Print and e-mail layouts per document type, branch and language |

## Data quality rules

| Rule | Behaviour |
|---|---|
| Mandatory by context | A B2B invoice needs the buyer's registration; a cash sale to a consumer does not |
| Validate at entry | Formats, checksums, state code consistency between registration and address |
| Verify asynchronously | Portal lookups run in the background and raise a task if they disagree |
| Never block history | Deactivating a master hides it from new documents and leaves old documents intact |
| Merge with lineage | Duplicate parties can be merged; documents keep pointing to the survivor and the merge is reversible for a period |

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| MAS-01 | Tenant-level masters with entity and branch extensions | P0 |
| MAS-02 | Single party record with multiple roles, registrations, addresses and bank accounts | P0 |
| MAS-03 | Format, checksum and official-lookup verification with change history | P0 |
| MAS-04 | Account role tags and sub-types used by all rules | P0 |
| MAS-05 | Billing catalogue with classification code and tax class, no stock | P0 |
| MAS-06 | Bank, cash, clearing accounts and payment-method mapping | P0 |
| MAS-07 | Stable internal withholding categories mapped to legal provisions by date | P0 |
| MAS-08 | Duplicate detection and reversible merge | P1 |
